// Worker D1 읽기 줄이기 (2026-12-01 Cloudflare 'D1 하루 읽기 한도 90%' 경고) — node tests/worker_cache_prefix_test.mjs (run_regression.py 가 부름)
//  · cache 접두어 정리(한국 수집기 /kr/jobs 5분마다 · /kr/status · 03시 ETF 보관본)가 LIKE(대소문자 안 가림 → 기본 키 색인 못 탐 → 표 전체 훑음) 대신
//    접두어 범위(k >= 'kr_agent:' AND k < 'kr_agent;')로 기본 키 색인을 타고, LIKE 와 똑같은 줄만 지우는지
//  · 디코딩 뉴스 삭제: schema.sql 이 news·news_feed·news_kv 표를 지움 · /news · /news/status → 410 · 예전 1분 cron 이 남아 와도 아무것도 안 함(D1 안 건드림)
//  · 진짜 SQLite(node:sqlite)에 worker/schema.sql 전체 → Worker fetch·scheduled 그대로
import fs from 'fs';
import os from 'os';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';
const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));

let DatabaseSync;
try {
  const ew = process.emitWarning; process.emitWarning = (w, ...a) => (/SQLite/.test(String(w)) ? undefined : ew.call(process, w, ...a));
  ({ DatabaseSync } = await import('node:sqlite').finally(() => { process.emitWarning = ew; }));
} catch (e) {
  console.log('worker_cache_prefix_test: node:sqlite 없음 (Node 22.13+ 필요 · 지금 ' + process.version + ')');
  process.exit(1);
}
const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cachep-'));
for (const f of fs.readdirSync(path.join(ROOT, 'worker', 'src'))) if (f.endsWith('.js')) fs.copyFileSync(path.join(ROOT, 'worker', 'src', f), path.join(dir, f));
fs.writeFileSync(path.join(dir, 'package.json'), '{"type":"module"}');
const worker = (await import(pathToFileURL(path.join(dir, 'index.js')).href)).default;
const SRC = fs.readFileSync(path.join(ROOT, 'worker', 'src', 'index.js'), 'utf8');

const db = new DatabaseSync(':memory:');
// 예전 뉴스 표가 있던 D1 을 흉내 → schema.sql 이 지우는지
db.exec("CREATE TABLE news (id TEXT PRIMARY KEY, st INTEGER); CREATE TABLE news_feed (k TEXT PRIMARY KEY); CREATE TABLE news_kv (k TEXT PRIMARY KEY, v TEXT, t INTEGER); INSERT INTO news VALUES ('a', 3)");
db.exec(fs.readFileSync(path.join(ROOT, 'worker', 'schema.sql'), 'utf8'));
const plain = (r) => (r ? { ...r } : null);
function stmt(sql, args) {
  const ex = () => {
    const s = db.prepare(sql);
    if (/^\s*(SELECT|WITH)\b/i.test(sql)) return { results: s.all(...args).map(plain), meta: {} };
    const r = s.run(...args); return { results: [], meta: { changes: Number(r.changes), last_row_id: Number(r.lastInsertRowid) } };
  };
  return { bind: (...a) => stmt(sql, a), first: async () => plain(db.prepare(sql).get(...args)), all: async () => ex(), run: async () => ex(), _ex: ex, sql, args };
}
const LOG = [];
const DB = { prepare: (sql) => { LOG.push(sql); return stmt(sql, []); }, batch: async (list) => { db.exec('BEGIN'); try { const o = list.map((s) => s._ex()); db.exec('COMMIT'); return o; } catch (e) { db.exec('ROLLBACK'); throw e; } } };
const SITE = 'https://d-capitalism.com';
const env = { DB, SALT: 't', ALLOWED_ORIGINS: SITE };
let fails = 0, oks = 0;
const ok = (c, m, i) => { if (c) oks++; else { fails++; console.log('FAIL', m, JSON.stringify(i)); } };

// 1) 뉴스 표 삭제 · 다른 표는 그대로
const tabs = db.prepare("SELECT name FROM sqlite_master WHERE type = 'table'").all().map((r) => r.name);
ok(!tabs.some((t) => /^news/.test(t)), 'schema.sql 이 뉴스 표 3개를 지움', tabs);
ok(['cache', 'kr', 'kr_lease', 'visits', 'daily', 'hb', 'grp', 'users', 'board_post'].every((t) => tabs.includes(t)), '다른 표는 그대로', tabs);

// 2) 접두어 범위 = LIKE 와 같은 줄 · 기본 키 색인
const now = Math.floor(Date.UTC(2026, 11, 1, 18, 0) / 1000);
const rows = [['kr_agent:pc1', now - 20 * 86400], ['kr_agent:pc2', now - 60], ['kr_agent:', now - 20 * 86400], ['kr_agentx', now - 20 * 86400], ['kr_agent;', now - 20 * 86400], ['KR_AGENT:up', now - 20 * 86400],
  ['etf:QQQ', now - 8 * 86400], ['etf:SPY', now - 3600], ['etfx', now - 30 * 86400], ['apt:11650:202611', now - 30 * 86400], ['fear', now - 30 * 86400], ['dispatch', now - 30 * 86400]];
const fill = () => { db.exec('DELETE FROM cache'); for (const [k, t] of rows) db.prepare('INSERT INTO cache (k, t, v) VALUES (?, ?, ?)').run(k, t, '{}'); };
const left = () => db.prepare('SELECT k FROM cache ORDER BY k').all().map((r) => r.k);
for (const [pre, cut, re] of [['kr_agent:', now - 14 * 86400, /DELETE FROM cache WHERE k >= 'kr_agent:' AND k < 'kr_agent;' AND t < \?/], ['etf:', now - 7 * 86400, /DELETE FROM cache WHERE k >= 'etf:' AND k < 'etf;' AND t < \?/]]) {
  const m = SRC.match(re);
  ok(!!m, pre + ' 정리 문장이 접두어 범위로 되어 있음', pre);
  if (!m) continue;
  fill(); db.exec("PRAGMA case_sensitive_like = OFF"); db.prepare("DELETE FROM cache WHERE k LIKE ? AND t < ?").run(pre + '%', cut); const want = left();
  fill(); db.prepare(m[0]).run(cut); const got = left();
  // LIKE 는 대소문자를 안 가려 'KR_AGENT:up' 도 지움 — 실제 키는 'kr_agent:' + [\w-] 로만 만들어져 대문자 접두어가 없음 → 그 한 줄만 빼고 같아야 함
  const diff = want.filter((k) => !got.includes(k)).concat(got.filter((k) => !want.includes(k)));
  ok(diff.every((k) => k === 'KR_AGENT:up'), pre + ' 접두어 범위가 LIKE 와 같은 줄을 지움(대문자 키만 다름 — 실제로 없는 키)', { want, got });
  ok(!got.includes(pre + (pre === 'etf:' ? 'QQQ' : 'pc1')) && got.includes(pre + (pre === 'etf:' ? 'SPY' : 'pc2')), pre + ' 오래된 것만 지우고 최근 것은 남김', got);
  const plan = db.prepare('EXPLAIN QUERY PLAN ' + m[0]).all().map((r) => r.detail).join(' | ');
  ok(/SEARCH cache USING .*(INDEX|PRIMARY KEY)/.test(plan) && !/SCAN cache/.test(plan), pre + ' 기본 키 색인을 탐(표 전체를 훑지 않음)', plan);
}
ok(!/FROM cache WHERE k LIKE/.test(SRC), 'Worker 에 cache 를 LIKE 로 훑는 문장이 남지 않음');
const planLike = db.prepare("EXPLAIN QUERY PLAN DELETE FROM cache WHERE k LIKE 'kr_agent:%' AND t < 1").all().map((r) => r.detail).join(' | ');
ok(/SCAN cache/.test(planLike), '(대조) 예전 LIKE 는 표 전체를 훑음', planLike);

// 3) /kr/status — 접두어 범위로 수집기 목록
fill();
let r = await worker.fetch(new Request('https://w.workers.dev/kr/status'), env, {});
let j = await r.json();
ok(r.status === 200 && JSON.stringify(j.agents.map((a) => a.id).sort()) === '["","pc1","pc2"]', '/kr/status 수집기 목록 = kr_agent: 로 시작하는 줄만', j.agents);

// 3b) 한국 수집기 일감(2026-12-23) — 실패한 주소를 4분마다 다시 두드리지 않음(1시간) · 받은 것은 3시간 · 처음 것은 바로
{
  const sql = SRC.match(/SELECT u FROM kr WHERE \(t IS NULL[^']*LIMIT 40/), bind = SRC.match(/\.bind\(now - KR_TTL, now - KR_RETRY\)\.all\(\)/);
  const val = (k) => { const m = SRC.match(new RegExp(k + ' = ([\\d *]+)')); return m ? m[1].split('*').reduce((a, x) => a * +x, 1) : NaN; };
  const TTL = val('KR_TTL'), RT = val('KR_RETRY');
  ok(!!sql && !!bind && TTL === 10800 && RT === 3600, '한국 수집기 일감 문장·간격', { TTL, RT });
  db.exec('DELETE FROM kr');
  [['new', null, null], ['ok1h', now - 3600, 200], ['ok4h', now - 4 * 3600, 200], ['bad5m', now - 300, 0], ['bad2h', now - 7200, 0], ['bad403', now - 1800, 403]]
    .forEach(([u, t, st]) => db.prepare('INSERT INTO kr (u, want, t, st) VALUES (?, ?, ?, ?)').run(u, now, t, st));
  const got = sql ? db.prepare(sql[0]).all(now - TTL, now - RT).map((x) => x.u).sort() : [];
  ok(JSON.stringify(got) === '["bad2h","new","ok4h"]', '한국 수집기 일감: 처음 · 3시간 지난 것 · 실패 뒤 1시간 지난 것만', got);
  db.exec('DELETE FROM kr');
}

// 4) /news → 410 · 예전 1분 cron → D1 안 건드림 · 15분 cron 03시 ETF 정리
for (const p of ['/news', '/news/status', '/news?after=1']) {
  r = await worker.fetch(new Request('https://w.workers.dev' + p, { headers: { Origin: SITE } }), env, {});
  ok(r.status === 410, p + ' → 410 (기능 삭제)', r.status);
}
LOG.length = 0;
const waits = [];
const ctx = { waitUntil: (p) => waits.push(p) };
await worker.scheduled({ cron: '* * * * *', scheduledTime: Date.UTC(2026, 11, 1, 18, 7) }, env, ctx); await Promise.all(waits);
ok(LOG.length === 0 && waits.length === 0, '예전 1분 cron 이 와도 아무것도 안 함', LOG);
fill(); waits.length = 0; LOG.length = 0;
const t03 = Date.UTC(2026, 11, 1, 18, 0);   // 03:00 KST
const realNow = Date.now; Date.now = () => t03;
try { await worker.scheduled({ cron: '*/15 * * * *', scheduledTime: t03 }, env, ctx); await Promise.allSettled(waits); } finally { Date.now = realNow; }
const g = left();
ok(!g.includes('etf:QQQ') && g.includes('etf:SPY') && g.includes('etfx') && g.includes('apt:11650:202611'), '03시 cron: 7일 넘은 etf: 만 지움', g);
ok(LOG.some((s) => /k >= 'etf:' AND k < 'etf;'/.test(s)) && !LOG.some((s) => /LIKE/.test(s)), '03시 cron 문장에 LIKE 없음', LOG);
const wr = fs.readFileSync(path.join(ROOT, 'worker', 'wrangler.template.toml'), 'utf8');
ok(/crons = \["\*\/15 \* \* \* \*"\]/.test(wr) && !/^\[ai\]/m.test(wr), 'wrangler: 15분 cron 하나 · Workers AI 연결 없음', wr.match(/crons.*$/m));
ok(!fs.existsSync(path.join(ROOT, 'worker', 'src', 'news.js')) && !/news\.js/.test(SRC), 'news.js 없음 · index.js 가 부르지 않음');

console.log(`worker_cache_prefix_test: ${oks}개 통과 · ${fails}개 실패`);
process.exit(fails ? 1 : 0);
