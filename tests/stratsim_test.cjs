#!/usr/bin/env node
/* [STRATSIM] 투자전략 시뮬레이터 계산 회귀 검사 — node tests/stratsim_test.cjs
   · 화면 계산 코드(src/stratsim/*.js)를 그대로 불러와(scripts/stratsim_fit.cjs 와 같은 방법) 고정 구간 5가지의 기준값과 대조
     (기준값 = 원본 Strategies Simulator 와 무작위 3,800번·화면 12가지 대조를 마친 엔진으로 2026-10-20 에 계산 — 구간이 고정이라 새 자료가 붙어도 그대로.
      2026-10-21: 원본도 틀리던 것을 고쳐 다시 계산 — 연평균: 적립을 월말이 아니라 엔진이 실제로 산 날(달이 바뀐 첫 거래일 —
      9sig·그냥 보유·SMA 모두, 현금 복리만 달마다 이자 뒤 더하므로 월말) · 끝 값이 나온 점 날짜 · 주 단위 화면의 진입 전 적립 /
      끝 금액: 리밸런스 시점을 옮긴 9sig 의 마지막 행이 달 중간이면 그달 이미 들어온 적립도 넣음(예전엔 빠짐). 낙폭은 그대로 /
      2026-10-21: 상장 전 구간을 사이트의 다른 백테스트와 같은 재현 식(data/stratsim/prelist.csv · scripts/stratsim_prelist.py)으로 바꿔 다시 계산 —
      엔진은 그대로, 자료만 바뀜. 이때부터 기준값은 고정 자료 tests/fixtures/stratsim-prices-2026-10-21.csv.gz 로 계산
      (상장 전 구간이 재현 식 갱신으로 바뀌거나 야후가 지난 값을 고쳐도 기준값은 그대로 — 엔진이 바뀌었을 때만 실패) /
      2026-11-28: 9sig 매주·매년 행을 분기 번호·정확한 날짜 같은 규칙으로 — 매주 = 진입일~청산일 그대로(예전 진입 이하 마지막 주말 ~ 청산 이상 첫 주말) ·
      매년 = 기념일 이하 마지막 거래일(예전 기념일 이하 마지막 월말) → '1953–1999 · 매년·매주'의 그림 첫날(1953-03-27 → 03-31)·매주 g1 다시 계산
      (매년 g0 은 3월 31일 진입이라 두 규칙이 같아 그대로 · 나머지 4구간은 매 분기·매달이라 그대로))
   · 연평균(돈 가중 CAGR): 답을 아는 흐름으로 IRR(50년 넘는 기간 포함) · 적립 흐름 = 엔진이 실제로 넣은 돈(무작위 화면 조건 60가지 —
     행마다 넣은 돈 누계 + 그냥 보유 주수로 돈의 날짜·가격까지) · 실제 거래내역의 달 중간 마지막 행 · 정확한 청산일의 SMA 끝 값 ·
     시각이 붙은 날짜 · 아주 작은 값의 IRR 부호 · 자료 첫해~최신(50년 넘음) 적립식 연평균
   · 과최적화 탐색기 자료(data/stratsim/fit-*.json): 탭·행 수가 후보와 같고, 무작위 행의 맞춘 구간 지표를 다시 계산하면 저장된 값과 같음
     · 계산 조건(2026-11-28): SMA = 거래 비용 0.1% · 양도세 22% · 원천징수 15%(세금이 결과를 실제로 줄임 · 보유 대비 = 세금 켠 그냥 보유 · 세금 자료 해시) · 9sig = 세금 없음
   · 전략 라이브러리 코드 전략(2026-10-21 고친 것): 어느 날 들어온 돈도 사라지지 않음(특히 파는 날) · #1 Faber 는 달의 마지막
     거래일에만 판단(주 단위 화면에서도 같은 거래) · #18 은 주의 마지막 거래일에만 · #26 중심선 = 마지막 W 거래일로 직접 계산한 값
   실패하면 'FAIL …' 줄과 종료 코드 1 */
'use strict';
const path = require('path'), fs = require('fs');
const F = require(path.join(__dirname, '..', 'scripts', 'stratsim_fit.cjs'));
const M = F.M, S = M.S;
// 기준값은 고정 자료(tests/fixtures — 2026-10-21 의 data/stratsim/prices.csv)로 계산: 상장 전 구간이 재현 식 갱신으로 조금씩 바뀌거나
// 야후가 지난 값을 고쳐도 엔진(화면 계산 코드)이 그대로면 같은 숫자가 나와야 함 (탐색기 자료 검사·나머지 검사는 지금 자료로)
const MG = F.loadEngine(require('zlib').gunzipSync(fs.readFileSync(path.join(__dirname, 'fixtures', 'stratsim-prices-2026-10-21.csv.gz'))).toString('utf8')), SG = MG.S;
const GOLD = [
  {"name":"기본 2010–2025 · 전략 없음","e":228,"x":291,"i":333,"m":500,"a":"0","cfgs":[],"labels":[65,"2009-12-31","2025-12-31"],"met":{"bh":[40.1201215621,81.6151278303,6170336.94583,"2021-11-19","2022-12-28"],"invested":[4.07280249347,0,153114.16388,null,null]}},
  {"name":"9sig·SMA 기본","e":228,"x":291,"i":333,"m":500,"a":"0","cfgs":[["9sig",{}],["sma",{}]],"labels":[65,"2009-12-31","2025-12-31"],"met":{"bh":[40.1201215621,81.6151278303,6170336.94583,"2021-11-19","2022-12-28"],"invested":[4.07280249347,0,153114.16388,null,null],"g0":[38.8929343333,59.6666174775,5448728.44246,"2021-11-19","2022-12-28"],"g1":[44.8592252037,46.2753711365,9920177.74862,"2018-08-29","2019-08-05"]}},
  {"name":"거치식 $100K 2000–2020","e":188,"x":271,"i":500,"m":0,"a":"0","cfgs":[["9sig",{}],["sma",{}],["9sig",{"per":"monthly","g":"3"}]],"labels":[253,"1999-12-31","2020-12-31"],"met":{"bh":[-8.43487329168,99.9790131127,15712.7981753,"2000-03-27","2009-03-09"],"invested":[4.07374795299,0,231313.351046,null,null],"g0":[-6.72541239078,99.9482022111,23172.2391388,"2000-03-27","2009-03-09"],"g1":[13.634273148,79.4460576392,1464907.11344,"2000-04-03","2003-03-31"],"g2":[-7.69328407717,99.9531816085,18613.4942624,"2000-03-27","2009-03-09"]}},
  {"name":"적립 $1000 +5% 1990–2015","e":148,"x":251,"i":333,"m":1000,"a":"5","cfgs":[["9sig",{"park":"qqq","dep":"50","rp":"50"}],["sma",{"sig":"spy","win":"100","eb":"2","xb":"2","cb":"3","cs":"3","settle":"2","oh":"70","cool":"50","out":"qqq","din":"5","dout":"10","bg":"0"}]],"labels":[105,"1989-12-29","2015-12-31"],"met":{"bh":[11.7395656475,99.9324687531,3031945.82709,"2000-03-27","2002-10-09"],"invested":[4.07341312019,0,1041994.61333,null,null],"g0":[12.5435577811,99.0430457009,3371284.64729,"2000-03-27","2002-10-09"],"g1":[14.1941817143,87.6109355113,4436305.389,"2000-02-24","2008-11-20"]}},
  {"name":"1953–1999 · 매년·매주","e":1,"x":187,"i":300,"m":100,"a":"0","cfgs":[["9sig",{"per":"yearly","g":"30","cash":"30","bp":"100","tc":"target"}],["9sig",{"per":"weekly","g":"1","ul":"qld","cost":"0.1"}],["bh",{"ul":"spy"}],["invested",{"r":"300"}]],"labels":[2441,"1953-03-31","1999-12-31"],"met":{"bh":[24.0581983668,95.6988393952,283834758.536,"1972-04-18","1974-10-03"],"invested":[4.07389214884,0,204793.870698,null,null],"g0":[23.2484085012,95.7086903361,212034368.972,"1972-04-18","1974-10-03"],"g1":[18.075231167,86.2257591343,32055965.8535,"1973-01-11","1974-10-03"],"g2":[12.8450801671,43.9598827551,4615381.63529,"1973-01-11","1974-10-03"],"g3":[9.38018658215,0,1285249.89721,null,null]}}
];
let n = 0, bad = 0;
const fail = (m) => { bad++; console.log('FAIL ' + m); };
const close = (a, b, tol) => (a == null || b == null ? a === b : Math.abs(a - b) <= tol * Math.max(1, Math.abs(a), Math.abs(b)));
// 저장된 표와 다시 계산한 값 견줌: 분배락일마다(분기 1번) 야후 수정주가의 과거 전체가 새 배율로 다시 매겨지며 천만분의 1쯤 반올림 차이가 생기고,
// 1971년부터 3배로 굴린 끝 금액에서는 십만분의 1까지 커짐(2026-12-16~23 검사 실패의 원인 — 계산은 같음) → 상대 오차 3e-5 또는 마지막 자리 하나까지 같은 값
const lastPlace = (v) => { const m = String(v).match(/\.(\d+)$/); return m ? Math.pow(10, -m[1].length) : 0; };
const sameTbl = (v, r) => (typeof v === 'number' && typeof r === 'number' ? Math.abs(v - r) <= Math.max(3e-5 * Math.abs(r), 1.01 * Math.max(lastPlace(v), lastPlace(r))) : v === r);
for (const g of GOLD) {
  // 기준값은 거래 비용 기본값이 0.02% 이던 때 계산 — 2026-12-04 기본값이 0.1% 로 바뀌어(사용자 결정 · 엔진은 그대로) 9sig·SMA 는 비용을 적지 않은 조건도 0.02% 로 고정
  SG.saved = g.cfgs.map(([t, p], k) => ({ id: 'g' + k, type: t, name: t + k, params: MG.ssCleanParams(t, Object.assign(MG.ssDefaults(t), t === '9sig' || t === 'sma' ? { cost: '0.02' } : {}, p)), color: '#ffffff', hidden: false }));
  SG.e = g.e; SG.x = g.x; SG.iPos = g.i; SG.mPos = MG.ssMonthlyToPos(g.m); SG.raise = g.a; SG.ed = ''; SG.xd = ''; SG.editing = null; SG.panel = null; SG.infl = false; SG.log = false; SG.tx = null;
  MG.ssRender();
  const R = MG.R;
  n++;
  if (R.labels.length !== g.labels[0] || R.labels[0] !== g.labels[1] || R.labels[R.labels.length - 1] !== g.labels[2]) fail(g.name + ': 라벨 ' + [R.labels.length, R.labels[0], R.labels[R.labels.length - 1]] + ' ≠ ' + g.labels);
  for (const [k, want] of Object.entries(g.met)) {
    const v = R.metrics[k === 'bh' || k === 'invested' ? k : 'cfg:' + k];
    n++;
    if (!v) { fail(g.name + ' ' + k + ': 결과 없음'); continue; }
    const got = [v.cagr, v.maxDD, v.end, v.ddPeak, v.ddTrough];
    if (!close(got[0], want[0], 1e-7) || !close(got[1], want[1], 1e-7) || !close(got[2], want[2], 1e-7) || got[3] !== want[3] || got[4] !== want[4])
      fail(g.name + ' ' + k + ': ' + JSON.stringify(got) + ' ≠ ' + JSON.stringify(want));
  }
}
// 과최적화 탐색기 자료
const seed = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'scripts', 'stratsim_fit_seed.json'), 'utf8'));
for (const kind of ['9sig', 'sma']) {
  const file = path.join(__dirname, '..', 'data', 'stratsim', 'fit-' + kind + '.json');
  let D;
  try { D = JSON.parse(fs.readFileSync(file, 'utf8')); } catch (e) { fail(kind + ': fit 자료 읽기 실패 ' + e.message); continue; }
  const sd = seed[kind];
  n++;
  if (D.tabs.length !== sd.tabs.length) { fail(kind + ': 탭 ' + D.tabs.length + ' ≠ ' + sd.tabs.length); continue; }
  D.tabs.forEach((t, i) => {
    n++;
    if (t.key !== sd.tabs[i].key || t.rows.length !== sd.tabs[i].rows.length) fail(kind + ' ' + t.key + ': 행 ' + t.rows.length + ' ≠ ' + sd.tabs[i].rows.length);
    // 끝 금액 0 이하 = SMA 세금 빚이 남은 돈보다 많음(2026-11-28) — 그때 연평균 −100% · 낙폭 100% · 샤프·소르티노·쏠림·강건성 없음
    for (const r of t.rows) if (!Number.isFinite(r[0]) || r[0] === 0 || !Number.isFinite(r[1]) || !(r[2] >= 0 && r[2] <= 100) || r[8] == null
      || (r[0] < 0 && (r[1] !== -100 || r[2] !== 100 || r[3] !== null || r[4] !== null || r[6] !== null || r[10] !== null))) { fail(kind + ' ' + t.key + ': 이상한 행 ' + JSON.stringify(r.slice(0, 11))); break; }
  });
  // 무작위 행 2개(탭마다 다르게)를 다시 계산
  for (const ti of [0, 3]) {
    const t = D.tabs[ti], r = t.rows[Math.floor(t.rows.length / 3)];
    const p = Object.assign({}, D.fixed);
    D.keys.forEach((k, j) => { p[k] = String(r[D.cols.length + j]); });
    const st = F.staticMetrics(kind, M.ssCleanParams(kind, p), t.e, t.from);
    n++;
    const same = st.every((v, j) => sameTbl(v, r[j]));
    if (!same) fail(kind + ' ' + t.key + ': 다시 계산한 맞춘 구간 지표가 다름 ' + JSON.stringify(st) + ' ≠ ' + JSON.stringify(r.slice(0, st.length)));
  }
}
// 탐색기 계산 조건 (2026-11-28 사용자 결정): SMA = 현금 이자 0% · 거래 비용(수수료·슬리피지) 0.1% · 양도세 22% · 분배금 원천징수 15%
//  · 9sig = 현금 이자 4% · 0.1%(2026-12-04 수수료 기본값 통일 · 예전 0.02%) · 세금 없음(9sig 엔진에 세금 계산 없음) — 후보 자료와 저장된 표가 같은 조건
{
  const want = { sma: { cr: '0', cost: '0.1', tax: '22', wht: '15' }, '9sig': { cr: '4', cost: '0.1' } };
  const rd = (kind) => { try { return JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', 'stratsim', 'fit-' + kind + '.json'), 'utf8')); } catch (e) { return null; } };
  for (const kind of ['9sig', 'sma']) {
    n++;
    if (JSON.stringify(seed[kind].fixed) !== JSON.stringify(want[kind])) fail(kind + ' 탐색기 계산 조건(후보 자료 fixed) ' + JSON.stringify(seed[kind].fixed) + ' ≠ ' + JSON.stringify(want[kind]));
    const D = rd(kind);
    n++;
    if (!D || JSON.stringify(D.fixed) !== JSON.stringify(want[kind])) fail(kind + ' 탐색기 표의 계산 조건 ' + JSON.stringify(D && D.fixed) + ' 이 후보와 다름 — 표를 다시 계산해야 함');
  }
  // 세금 자료를 읽었고(없으면 엔진이 원천징수 없이 · 환율 1,300원으로 셈) 세금이 결과를 실제로 바꿈 · '보유 대비' = 같은 세금을 켠 그냥 보유
  n++;
  if (!M.DS.divY || !M.DS.fx) fail('탐색기: 분배금(divs.csv)·환율(usdkrw.json) 자료를 읽지 못함');
  const D = rd('sma');
  for (const ti of [0, 2, 4]) {
    const t = D.tabs[ti], r = t.rows[0], p = Object.assign({}, D.fixed);
    D.keys.forEach((k, j) => { p[k] = String(r[D.cols.length + j]); });
    const q = M.ssCleanParams('sma', p), on = F.run('sma', q, t.e, F.X_FIT).s, of = F.run('sma', Object.assign({}, q, { tax: '0', wht: '0' }), t.e, F.X_FIT).s;
    n++;
    if (!sameTbl(Math.round(on.end), r[0]) || !(on.end < of.end * 0.9)) fail('탐색기 SMA ' + t.key + ': 세금 켠 끝 금액 ' + Math.round(on.end) + '(표 ' + r[0] + ') · 끈 것 ' + Math.round(of.end) + ' — 세금이 결과를 충분히 줄이지 않음');
    const bhOn = F.run('bh', { ul: q.ul, tax: '22', wht: '15' }, t.e, F.X_FIT).s.cagr, bhOff = F.run('bh', { ul: q.ul }, t.e, F.X_FIT).s.cagr;
    n++;
    if (!(bhOn < bhOff)) fail('탐색기: 그냥 보유 ' + q.ul + ' ' + t.key + ' 원천징수 뗀 연평균 ' + bhOn + ' 이 안 뗀 것 ' + bhOff + ' 보다 작지 않음');
    n++;
    if (r[D.cols.indexOf('vsbh')] !== +(on.cagr - bhOn).toFixed(1)) fail('탐색기 SMA ' + t.key + ' 보유 대비 ' + r[D.cols.indexOf('vsbh')] + ' ≠ 연평균 − 세금 켠 그냥 보유 ' + (on.cagr - bhOn).toFixed(1));
  }
  // 세금 빚으로 끝 금액이 0 아래인 행 · 끝은 0 위지만 한때 0 아래로 내려가 샤프가 없는 행을 하나씩 다시 계산 — 저장된 값과 같음
  for (const [nm, pick] of [['끝 금액 0 아래', (r) => r[0] < 0], ['한때 0 아래', (r) => r[0] > 0 && r[3] === null]]) {
    let hit = null;
    for (const t of D.tabs) { const r = t.rows.find(pick); if (r) { hit = [t, r]; break; } }
    n++;
    // '한때 0 아래'(끝은 0 위)는 2026-12-04 돈을 시작 $100,000 한 번으로 바꾼 뒤 지금 표에 없음 — 있으면 검사 · '끝 금액 0 아래'는 늘 있어야 함
    if (!hit) { if (nm !== '한때 0 아래') fail('탐색기 SMA: ' + nm + ' 행이 없음 (세금 빚 처리 검사를 못 함)'); continue; }
    const [t, r] = hit, p = Object.assign({}, D.fixed);
    D.keys.forEach((k, j) => { p[k] = String(r[D.cols.length + j]); });
    const st = F.staticMetrics('sma', M.ssCleanParams('sma', p), t.e, t.from);
    n++;
    if (!st.every((v, j) => sameTbl(v, r[j]))) fail('탐색기 SMA ' + t.key + ' ' + nm + ' 행 다시 계산이 다름 ' + JSON.stringify(st) + ' ≠ ' + JSON.stringify(r.slice(0, st.length)));
  }
  // 평가액이 0 아래(못 낸 양도세 빚이 남은 돈보다 많음)일 때 — 연평균 −100% · 낙폭 100% (예전: 연평균 0% · 그날을 건너뛰어 낙폭이 작게)
  //  · 빚이 없는데 0 인 날(그 종목 가격이 아직 없음)은 예전처럼 건너뜀 — 가짜 100% 낙폭이 생기지 않게
  n++;
  if (M.ssCagrMW(10000, 500, '0', '2000-01-03', '2010-01-04', 10, -5, 70000, null, 'day', true) !== -100 || M.ssCagrMW(10000, 500, '0', '2000-01-03', '2010-01-04', 10, 0, 70000, null, 'day', true) !== 0)
    fail('연평균: 끝 평가액 −5 → −100% · 0 → 0% 이어야 함');
  const days = M.DS.days, dAt = (d) => days.find((x) => x.date >= d).date;
  const ddA = M.ssDailyDDMulti([{ date: dAt('2015-01-02'), h: { tqqq: 100 }, cash: 0 }, { date: dAt('2015-06-01'), h: { tqqq: 1 }, cash: -1e6 }, { date: dAt('2015-12-01'), h: { tqqq: 1 }, cash: -1e6 }]);
  const ddB = M.ssDailyDDMulti([{ date: dAt('1990-01-02'), h: { spy: 100 }, cash: 0 }, { date: dAt('1990-02-01'), h: { soxl: 100 }, cash: 0 }, { date: dAt('1990-03-01'), h: { soxl: 100 }, cash: -5 }, { date: dAt('1990-04-02'), h: { spy: 100 }, cash: 0 }]);
  const spyOnly = M.ssDailyDDMulti([{ date: dAt('1990-01-02'), h: { spy: 100 }, cash: 0 }, { date: dAt('1990-02-01'), h: { spy: 0 }, cash: 0 }, { date: dAt('1990-04-02'), h: { spy: 100 }, cash: 0 }]);
  n++;
  if (ddA.pct !== 1 || days.find((x) => x.date === dAt('1990-02-01')).soxl > 0 || ddB.pct >= 0.5 || Math.abs(ddB.pct - spyOnly.pct) > 1e-12)
    fail('낙폭: 빚으로 0 아래 = 100% (' + ddA.pct + ') · 가격 없는 날 건너뜀 ' + ddB.pct + ' = ' + spyOnly.pct);
  // 해시: 세금을 켠 종류만 세금 자료가 들어감 · 맞춘 구간 안 분배금·환율이 바뀌면 바뀌고, 뒤에 새 날짜가 붙으면 그대로
  const T = M.DS.taxRaw, dv0 = T.divs, fx0 = T.fx, h0 = F.taxDataHash();
  T.divs = dv0.concat([{ date: '2026-06-01', k: 'tqqq', y: 0.01 }]); const hA = F.taxDataHash();
  T.divs = dv0.map((e, i) => (i === 0 ? Object.assign({}, e, { y: e.y * 1.01 }) : e)); const hB = F.taxDataHash();
  T.divs = dv0; T.fx = { d: fx0.d.concat(['2026-11-30']), c: fx0.c.concat([1500]) }; const hC = F.taxDataHash();
  T.fx = { d: fx0.d, c: fx0.c.map((v, i) => (i === 100 ? v + 1 : v)) }; const hD = F.taxDataHash();
  T.fx = fx0;
  n++;
  if (hA !== h0 || hB === h0 || hC !== h0 || hD === h0 || F.taxDataHash() !== h0) fail('탐색기 세금 자료 해시: 뒤에 붙음 ' + (hA === h0) + ' · 지난 분배금 고침 ' + (hB !== h0) + ' · 환율 뒤에 붙음 ' + (hC === h0) + ' · 지난 환율 고침 ' + (hD !== h0));
  // 낙폭 최소 탭의 세후 하한(cagrMinNet · 2026-11-29 사용자 결정): 세금을 켠 SMA 만 · 원래 하한보다 낮음 · 저장된 표에도 같은 값 · 후보 해시에는 안 들어감
  for (const kind of ['sma', '9sig']) {
    const Dk = rd(kind), tax = M.ssTaxOn(seed[kind].fixed);
    seed[kind].tabs.forEach((t, i) => {
      if (t.goal !== 'dd') return;
      const net = t.cagrMinNet, sv = Dk && Dk.tabs[i] ? Dk.tabs[i].cagrMinNet : undefined;
      n++;
      if (tax ? !(net > 0 && net < t.cagrMin && sv === net) : (net != null || sv != null)) fail(kind + ' ' + t.key + ' 세후 하한 이상: 후보 ' + net + ' · 표 ' + sv + ' · 원래 ' + t.cagrMin);
    });
  }
  n++;
  if (JSON.stringify(seed.sma.tabs.filter((t) => t.goal === 'dd').map((t) => [t.cagrMin, t.cagrMinNet])) !== '[[60,48],[30,22],[18,13]]') fail('SMA 낙폭 최소 탭 하한 ' + JSON.stringify(seed.sma.tabs.filter((t) => t.goal === 'dd').map((t) => [t.cagrMin, t.cagrMinNet])) + ' ≠ 세전 60·30·18 → 세후 50·24·14');
  n++;
  if (F.seedHashOf(seed.sma) !== F.seedHashOf(JSON.parse(JSON.stringify(seed.sma, (k, v) => (k === 'cagrMinNet' ? undefined : v))))) fail('후보 해시에 세후 하한이 들어감 — 하한만 바꿔도 표 전체를 다시 계산하게 됨');
  n++;
  if (!/-tax[0-9a-f]{16}$/.test(F.kindHash(seed.sma.fixed)) || /-tax/.test(F.kindHash(seed['9sig'].fixed))) fail('탐색기 해시: SMA(세금 켬)에만 세금 자료가 들어가야 함 ' + F.kindHash(seed.sma.fixed) + ' · ' + F.kindHash(seed['9sig'].fixed));
}
// 전략 라이브러리 코드 전략 — 고친 버그가 되살아나지 않게
{
  const vm = require('vm');
  const lctx = { console, Math, Date, JSON, Number, String, Array, Object, Boolean, RegExp, Error, Map, Set, parseFloat, parseInt, isFinite, Infinity, NaN,
    document: { getElementById() { return null; }, addEventListener() {}, querySelector() { return null; }, querySelectorAll() { return []; } }, window: { addEventListener() {} } };
  vm.createContext(lctx);
  vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'src', 'stratsim', '30-library.js'), 'utf8') + ';globalThis.__L = { lib: SS_LIBRARY };', lctx);
  // ⓪ 프리셋 전략(앱 기본 SMA 200 · SOXL SMA 160 · TECL SMA 250 · 9sig · 과최적화 후보 …)의 손잡이가 모두 시뮬레이터 선택지 안 — 밖이면 '써 보기'에서 말없이 기본값으로 바뀜 · 번호 겹침 없음
  {
    const all = lctx.__L.lib, pre = all.filter((e) => e.preset);
    for (const e of pre) {
      const c = M.ssCleanParams(e.preset.type, e.preset.params), bad = Object.keys(e.preset.params).filter((k) => c[k] !== String(e.preset.params[k]));
      n++;
      if (bad.length) fail('라이브러리 #' + e.n + ' ' + e.name + ': 선택지 밖 손잡이 ' + bad.map((k) => k + '=' + e.preset.params[k] + '→' + c[k]).join(', '));
    }
    const ns = all.map((e) => e.n);
    n++;
    if (new Set(ns).size !== ns.length) fail('라이브러리 번호가 겹침: ' + ns.filter((v, i) => ns.indexOf(v) !== i).join());
    const sx = all.filter((e) => e.name === 'SOXL SMA 160');
    n++;
    if (sx.length !== 1 || !sx[0].preset || sx[0].preset.params.ul !== 'soxl' || sx[0].preset.params.sig !== 'soxl' || sx[0].preset.params.win !== '160') fail("라이브러리 'SOXL SMA 160' 프리셋 없음·이상: " + JSON.stringify(sx));
    // TECL 판 (2026-11-28 — TECL 설정 탐색 후보 A · 프로젝트 문서 'TECL-SMA-최적설정-탐색' 의 손잡이 그대로
    //  · 같은 날 사용자 결정: 거래 비용 0.02 → 0.25% · 양도세 22% · 원천징수 15% 켬 · 2026-12-04 수수료 기본값 통일: 0.25 → 0.1%)
    const tx = all.filter((e) => e.name === 'TECL SMA 250'), TXP = { sig: 'xlk', win: '250', ul: 'tecl', cr: '0', eb: '0', xb: '3', oh: '90', cool: '60', ohw: '7', coolw: '14', cb: '0', cs: '10', settle: '2', out: 'cash', din: '0', dout: '15', bg: '75', bga: 'tecl', bgw: '250', cost: '0.1', tax: '22', wht: '15' };
    n++;
    if (tx.length !== 1 || !tx[0].preset || tx[0].preset.type !== 'sma' || JSON.stringify(tx[0].preset.params) !== JSON.stringify(TXP)) fail("라이브러리 'TECL SMA 250' 프리셋 없음·이상: " + JSON.stringify(tx));
    // SPXL 판 (2026-12-05 사용자 결정 — 셋째 전략 후보 L1 · 프로젝트 문서 '셋째-전략-후보군별-탐색' 의 설정 키 그대로 · #47 · 직접 고름)
    const sp = all.filter((e) => e.name === 'SPXL SMA 200'), SPP = { sig: 'qqq', win: '200', ul: 'spxl', cr: '0', eb: '1.4', xb: '10', oh: '70', cool: '80', ohw: '19', coolw: '5', cb: '10', cs: '10', settle: '5', out: 'cash', din: '15', dout: '30', bg: '30', bga: 'qqq', bgw: '300', cost: '0.1', tax: '22', wht: '15' };
    n++;
    if (sp.length !== 1 || sp[0].n !== 47 || sp[0].tag !== 'picked' || !sp[0].preset || sp[0].preset.type !== 'sma' || JSON.stringify(sp[0].preset.params) !== JSON.stringify(SPP)) fail("라이브러리 'SPXL SMA 200' 프리셋 없음·이상: " + JSON.stringify(sp));
    n++;
    if (all.findIndex((e) => e.n === 47) !== all.findIndex((e) => e.n === 46) + 1) fail("라이브러리 'SPXL SMA 200'(#47)은 'TECL SMA 250'(#46) 바로 뒤(첫 쪽)");
    // 관리자 전용 (2026-12-09 사용자 결정): #43 TQQQ SMA 200 · #45 SOXL SMA 160 · #46 TECL SMA 250 · #47 SPXL SMA 200 만 adm —
    //  관리자 아님(window.dcAdmin 없음·ok() false·확인 중)이면 목록·검색·써 보기에 없음 · 관리자면 있음(차례 그대로)
    n++;
    const adm = all.filter((e) => e.adm).map((e) => e.n + ' ' + e.name).join(' · ');
    if (adm !== '43 TQQQ SMA 200 · 45 SOXL SMA 160 · 46 TECL SMA 250 · 47 SPXL SMA 200') fail('라이브러리 관리자 전용(adm) 목록 이상: ' + adm);
    const vis = (st, q) => {
      lctx.window.dcAdmin = st === undefined ? undefined : { ok: () => st === true, state: () => st, when() {} };
      vm.runInContext('SLU.q = ' + JSON.stringify(q || '') + ';', lctx);
      return vm.runInContext('slFiltered().map((e) => e.n)', lctx);
    };
    const tried = [];
    lctx.ssAddFromLibrary = (a) => { tried.push(a.n); return 'id' + a.n; };
    for (const [st, q, want, lab] of [[undefined, '', false, 'dcAdmin 없음'], [false, '', false, '관리자 아님'], [null, '', false, '확인 중'], [true, '', true, '관리자'],
      [false, 'SMA 160', false, '관리자 아님 · 검색'], [true, 'SMA 160', true, '관리자 · 검색']]) {
      const got = vis(st, q), has = [43, 45, 46, 47].filter((k) => got.includes(k));
      n++;
      if (want ? (q ? !got.includes(45) : has.length !== 4 || got.indexOf(47) !== got.indexOf(46) + 1) : has.length) fail('라이브러리 관리자 전용 보이기 이상(' + lab + '): ' + JSON.stringify(got.slice(0, 12)));
      if (!q) { n++; if (!want && got.length !== all.length - 4) fail('라이브러리 관리자 아님 목록 수 ' + got.length + ' (전체 ' + all.length + ' − 4)'); }
    }
    vis(false, '');
    vm.runInContext('slTry(SS_LIBRARY.find((e) => e.n === 45)); slTry(SS_LIBRARY.find((e) => e.n === 42));', lctx);
    vis(true, '');
    vm.runInContext('slTry(SS_LIBRARY.find((e) => e.n === 45));', lctx);
    n++;
    if (tried.join() !== '42,45') fail('관리자 전용 써 보기: 관리자 아니면 #45 안 들어가고 #42 는 들어가야 · 관리자면 #45 들어가야 — ' + tried.join());
    lctx.window.dcAdmin = undefined; vm.runInContext("SLU.q = '';", lctx);
    // 과최적화 탐색기 1위 프리셋 (2026-11-29 사용자 결정): SMA #33~38 = SMA 탐색기 표와 같은 조건(현금 이자·거래 비용·양도세·원천징수) ·
    //  9sig #27~32 = 9sig 탐색기와 같은 조건 · 같은 설정이 탐색기 표에 있으면 써 보기 숫자 = 표 (연평균 소수 넷째 자리까지)
    const FD = { sma: JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', 'stratsim', 'fit-sma.json'), 'utf8')), '9sig': JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', 'stratsim', 'fit-9sig.json'), 'utf8')) };
    const ovf = all.filter((e) => e.tag === 'overfit' && e.preset);
    n++;
    if (ovf.filter((e) => e.preset.type === 'sma').map((e) => e.n).join() !== '33,34,35,36,37,38' || ovf.filter((e) => e.preset.type === '9sig').map((e) => e.n).join() !== '27,28,29,30,31,32') fail('라이브러리 과최적화 프리셋 번호 이상: ' + ovf.map((e) => e.n + e.preset.type).join());
    let same = 0;
    for (const e of ovf) {
      const D = FD[e.preset.type], fx = D.fixed, pp = e.preset.params;
      const cond = ['cr', 'cost', 'tax', 'wht'].filter((k) => String(pp[k] == null ? '' : pp[k]) !== String(fx[k] == null ? '' : fx[k]));
      n++;
      if (cond.length) fail('라이브러리 #' + e.n + ' 조건이 탐색기 표와 다름: ' + cond.map((k) => k + ' ' + pp[k] + ' ≠ ' + fx[k]).join(', '));
      const from = (e.name.match(/(\d{4})–2025$/) || [])[1], era = from === '1953' ? '1971' : from;
      for (const t of D.tabs.filter((x) => x.from === era)) {
        const r = t.rows.find((row) => D.keys.every((k, j) => String(row[D.cols.length + j]) === String(pp[k])));
        if (!r) continue;
        const got = F.run(e.preset.type, M.ssCleanParams(e.preset.type, Object.assign(M.ssDefaults(e.preset.type), pp)), t.e, F.X_FIT).s;
        n++; same++;
        if (!sameTbl(+got.cagr.toFixed(4), r[D.cols.indexOf('cagr')]) || !sameTbl(Math.round(got.end), r[0])) fail('라이브러리 #' + e.n + ' 써 보기 숫자가 탐색기 ' + t.key + ' 표와 다름: ' + got.cagr.toFixed(4) + ' · ' + Math.round(got.end) + ' ≠ ' + r[D.cols.indexOf('cagr')] + ' · ' + r[0]);
        break;
      }
    }
    n++;
    if (same < 10) fail('라이브러리 과최적화 프리셋 중 탐색기 표에서 같은 설정을 찾은 것이 ' + same + '개뿐 (10개 이상이어야)');
  }
  const LIB = lctx.__L.lib.filter((e) => e.code);
  const DSd = M.DS.days, ND = DSd.length;
  const data = { dates: DSd.map((d) => d.date), nfci: Array.from(M.DS.nfci) };
  for (const k of ['tqqq', 'qqq', 'spy', 'qld', 'sso', 'spxl', 'sqqq']) data[k] = DSd.map((d) => d[k]);
  const at = new Map(data.dates.map((d, i) => [d, i]));
  const firstAt = (d) => data.dates.findIndex((x) => x >= d);
  const monthly = (s, e) => { const c = {}; let lm = data.dates[s].slice(0, 7); for (let i = s + 1; i <= e; i++) { const m = data.dates[i].slice(0, 7); if (m !== lm) { lm = m; c[data.dates[i]] = 1000; } } return c; };
  const run = (e, s, x, weekly, contributions, extra) => {
    const mod = (0, eval)('(' + e.code + ')');
    const p = { initial: 10000, contributions, monthly: 1000, annualRaise: 0, startIdx: s, endIdx: x, entryDate: data.dates[s], exitDate: data.dates[x], weeklyDisplay: weekly };
    for (const sp of mod.params || []) if (sp && sp.id) p[sp.id] = sp.default;
    const r = mod.run(data, Object.assign(p, extra || {}));
    return { log: Array.isArray(r) ? r : r.log, cost: (p.tradeCost || 0) / 100 };
  };
  const isTrade = (a) => !/^(hold|contribution|start|end)\b/.test(String(a)) && String(a) !== 'hold';
  // ① 들어온 돈이 사라지지 않음: 거래한 날에 X 를 더 넣으면 그날 평가액이 X 만큼(거래 비용만큼 덜) 커짐
  const X = 777;
  for (const e of LIB) {
    for (const [d0, d1, weekly] of [['1999-06-01', '2009-12-31', false], ['2018-01-02', '2024-06-28', true]]) {
      const s = firstAt(d0), x = firstAt(d1), c = monthly(s, x), A = run(e, s, x, weekly, c);
      for (const r of A.log.filter((q) => isTrade(q.action) && q.date !== data.dates[s] && q.date !== data.dates[x]).slice(0, 8)) {
        const c2 = Object.assign({}, c); c2[r.date] = (c2[r.date] || 0) + X;
        const rb = run(e, s, x, weekly, c2).log.find((q) => q.date === r.date);
        const dv = rb ? rb.value - r.value : NaN, tol = 1e-6 * Math.max(1, r.value);
        n++;
        if (!(dv >= X * (1 - 2 * A.cost) - tol && dv <= X + tol)) fail('라이브러리 #' + e.n + ': ' + r.date + ' ' + String(r.action).slice(0, 16) + ' 날 들어온 ' + X + ' 가 평가액에 ' + (Number.isFinite(dv) ? dv.toFixed(2) : dv) + ' 만 반영');
      }
    }
  }
  // ② #1 은 달의 마지막 거래일에만 판단 — 주 단위·달 단위 화면에서 거래가 같음 · ③ #18 은 주의 마지막 거래일에만
  const wk = (d) => Math.floor((Date.parse(d) / 864e5 + 3) / 7);
  const e1 = LIB.find((e) => e.n === 1), e18 = LIB.find((e) => e.n === 18);
  for (const [d0, d1] of [['2016-01-04', '2023-08-16'], ['1987-03-02', '1992-11-11'], ['2019-02-01', '2026-01-14']]) {
    const s = firstAt(d0), x = firstAt(d1), c = monthly(s, x);
    const tw = run(e1, s, x, true, c).log.filter((q) => isTrade(q.action)), tm = run(e1, s, x, false, c).log.filter((q) => isTrade(q.action));
    n++;
    if (tw.map((q) => q.date + q.action).join() !== tm.map((q) => q.date + q.action).join()) fail('라이브러리 #1: 주 단위 화면의 거래가 달 단위와 다름 ' + d0);
    for (const q of tm) { const i = at.get(q.date); n++; if (!(i + 1 < ND && data.dates[i + 1].slice(0, 7) !== q.date.slice(0, 7))) fail('라이브러리 #1: 달의 마지막 거래일이 아닌 ' + q.date + ' 에 거래'); }
    for (const q of run(e18, s, x, true, c).log.filter((q) => isTrade(q.action))) { const i = at.get(q.date); n++; if (!(i + 1 < ND && wk(data.dates[i + 1]) !== wk(q.date))) fail('라이브러리 #18: 주의 마지막 거래일이 아닌 ' + q.date + ' 에 거래'); }
  }
  // ④ #26 중심선 = 마지막 W 거래일(양수 가격)로 직접 계산한 중앙값·평균 — 창 밖 첫날 가격과 같은 값이 창 안에 있는 시작일 포함
  const e26 = LIB.find((e) => e.n === 26), med = (a) => { const b = a.slice().sort((u, v) => u - v), m = b.length; return m % 2 ? b[(m - 1) / 2] : (b[m / 2 - 1] + b[m / 2]) / 2; };
  for (const [d0, W, stat] of [['2012-06-01', 250, 'median'], ['1999-03-15', 250, 'median'], ['2020-04-01', 100, 'sma'], ['1975-01-02', 40, 'median']]) {
    let s = firstAt(d0);
    for (let t = 0; t < 400; t++, s++) { const v = data.tqqq[s - W]; let dup = false; for (let j = s - W + 1; j <= s; j++) if (data.tqqq[j] === v) { dup = true; break; } if (dup) break; }
    const x = Math.min(ND - 1, s + 260), log = run(e26, s, x, false, {}, { window: W, stat, asset: 'tqqq' }).log;
    let wrong = 0;
    for (const r of log) { const i = at.get(r.date), v = []; for (let j = Math.max(0, i - W + 1); j <= i; j++) if (data.tqqq[j] > 0) v.push(data.tqqq[j]); const want = stat === 'median' ? med(v) : v.reduce((a, b) => a + b, 0) / v.length; if (Math.abs(r.medianPrice - want) > 1e-9 * Math.max(1, want)) wrong++; }
    n++;
    if (wrong) fail('라이브러리 #26: 중심선이 마지막 ' + W + '거래일로 직접 계산한 값과 ' + wrong + '줄 다름 (' + data.dates[s] + ' 시작)');
  }
}
// 연평균(돈 가중 CAGR · 2026-10-21 고친 것) — ① IRR: 답을 아는 흐름으로 (50년 넘는 기간 포함, 예전엔 풀지 못해 대략식으로 떨어짐)
// ② 연평균에 쓰는 적립 흐름 = 엔진이 실제로 넣은 돈 (9sig·그냥 보유·현금 복리 = 월말 · SMA·사용자 코드 = 달이 바뀐 첫 거래일)
// ③ 정확한 청산일(분기 중간)의 SMA 끝 값 = 그날 값 ④ 자료 첫해~최신(50년 넘음) 적립식 연평균이 따로 푼 값과 같음
{
  let seed = 20261021;
  const rnd = () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const pick = (a) => a[Math.floor(rnd() * a.length)];
  // ① 흐름을 만들고 정한 연이율 r* 로 끝 값을 정하면 IRR 은 정확히 r* (넣기만 하고 끝에 한 번 받으므로 답이 하나)
  for (let k = 0; k < 400; k++) {
    const T = k < 40 ? 50 + rnd() * 30 : 0.3 + rnd() * 79.7, rs = -0.6 + rnd() * 1.8;
    const ini = pick([0, 100, 10000, 1e6]), mon = ini === 0 ? pick([50, 1000, 5000]) : pick([0, 0, 50, 1000, 5000]), ra = pick([0, 0.03, 0.1]);
    const flows = [{ t: 0, cf: -ini }];
    for (let m = 1; m / 12 <= T; m++) flows.push({ t: m / 12, cf: -mon * Math.pow(1 + ra, Math.floor((m - 1) / 12)) });
    let V = 0;
    for (const f of flows) V -= f.cf * Math.pow(1 + rs, T - f.t);
    if (!(V > 0) || !Number.isFinite(V)) continue;
    const got = M.ssIrr(flows.concat([{ t: T, cf: V }]));
    n++;
    if (got == null || Math.abs(got - rs * 100) > 1e-7 * Math.max(1, Math.abs(rs * 100))) fail('IRR: ' + T.toFixed(2) + '년 · 시작 ' + ini + ' · 매달 ' + mon + ' · 답 ' + (rs * 100).toFixed(6) + '% → ' + got);
  }
  // ② 무작위 화면 조건 — 엔진 기록의 '넣은 돈 누계' = 시작 금액 + 연평균 계산에 쓰는 적립 흐름의 그날까지 합
  const Q = M.DS.q, days = M.DS.days;
  for (let k = 0; k < 60; k++) {
    const e = 1 + Math.floor(rnd() * (Q.length - 6)), x = Math.min(Q.length - 1, e + 1 + Math.floor(rnd() * (k % 3 === 0 ? 12 : 200)));
    let ed = '', xd = '';
    if (k % 4 === 1) {   // 정확한 날짜(분기 중간)
      const a = M.DS.idx.get(Q[e - 1][0]), b = M.DS.idx.get(Q[x][0]);
      if (b - a > 40) { ed = days[a + 1 + Math.floor(rnd() * 20)].date; xd = days[b - 1 - Math.floor(rnd() * 20)].date; }
    }
    const per = pick(['quarterly', 'quarterly', 'monthly', 'weekly', 'yearly']);
    S.saved = [
      { id: 'n', type: '9sig', params: M.ssCleanParams('9sig', Object.assign(M.ssDefaults('9sig'), { per, rp: pick(['0', '0', '50']), dep: pick(['0', '50']), park: pick(['cash', 'qqq']) })) },
      { id: 's', type: 'sma', params: M.ssCleanParams('sma', Object.assign(M.ssDefaults('sma'), { sig: pick(['qqq', 'spy']), win: pick(['100', '200']), din: pick(['0', '5']) })) },
      { id: 'b', type: 'bh', params: M.ssCleanParams('bh', { ul: pick(['tqqq', 'spy', 'qld']) }) },
      { id: 'v', type: 'invested', params: M.ssCleanParams('invested', { r: pick(['0', '300', '600']) }) },
    ].map((c) => Object.assign(c, { name: c.id, color: '#ffffff', hidden: false }));
    const mon = pick([0, 100, 500, 1000, 2500]);
    S.e = e; S.x = x; S.iPos = pick([0, 200, 333, 600]); S.mPos = M.ssMonthlyToPos(mon); S.raise = pick(['0', '3', '10']); S.ed = ed; S.xd = xd; S.editing = null; S.panel = null; S.infl = false; S.log = false; S.tx = null;
    if (S.iPos === 0 && mon === 0) S.iPos = 333;
    M.ssRender();
    const R = M.R, c = R.ctx;
    if (!R.labels.length) continue;
    const flowsTo = (d0, d1, mode, fin) => M.ssFlows(c.initial, c.monthly, c.raise, d0, d1, null, mode, fin);
    const sumTo = (d0, d1, mode, fin) => { let s = 0; for (const f of flowsTo(d0, d1, mode, fin)) if (f.t > 0) s -= f.cf; return c.initial + s; };
    for (const id of ['n', 's', 'b', 'v']) {
      const sim = R.cfgSim[id], log = sim && sim.log;
      if (!log || !log.length) continue;
      const mode = id === 's' ? 'day' : id === 'v' ? 'r9base' : 'r9', d0 = mode === 'day' ? c.entryDate : log[0].date;
      let bad1 = null;
      log.forEach((r, i) => { if (bad1 || r.invested == null) return; const want = r.invested, got = sumTo(d0, r.date, mode, i === log.length - 1); if (Math.abs(got - want) > 1e-6 * Math.max(1, Math.abs(want))) bad1 = r.date + ' 엔진 ' + want.toFixed(2) + ' · 흐름 ' + got.toFixed(2); });
      n++;
      if (bad1) fail('적립 흐름 ≠ 엔진 (' + id + ' ' + per + ' ' + Q[e][0] + '~' + Q[x][0] + (ed ? ' 정확한 날짜 ' + ed + '~' + xd : '') + '): ' + bad1);
    }
    // 돈의 날짜까지: 그냥 보유는 적립 날짜의 가격으로 삼 → 행마다 주수 = 시작 금액/첫날 가격 + Σ 적립/그 돈 날짜의 가격 ('r9' 흐름의 날짜로)
    { const bs = R.cfgSim.b, key = M.SS_COL[S.saved[2].params.ul] ? S.saved[2].params.ul : 'tqqq', pts = bs && bs.bh && bs.bh[key];
      if (pts && pts.length) {
        const pxOf = (d) => M.DS.days[M.DS.idx.get(d)][key];
        let bad2 = null;
        pts.forEach((pt, i) => { if (bad2) return; let sh = 0; for (const f of flowsTo(pts[0].date, pt.date, 'r9', i === pts.length - 1)) { const p0 = pxOf(f.d); if (p0 > 0) sh += -f.cf / p0; } if (Math.abs(sh - pt.shares) > 1e-9 * Math.max(1, pt.shares)) bad2 = pt.date + ' 주수 ' + pt.shares + ' ≠ ' + sh; });
        n++;
        if (bad2) fail('그냥 보유 적립 날짜·가격 ≠ r9 흐름 (' + key + ' ' + per + (ed ? ' ' + ed + '~' + xd : '') + '): ' + bad2);
      } }
    // 사용자 코드 전략이 받는 적립(달이 바뀐 첫 거래일) = daily 흐름
    const co = M.ssContribObj(c.monthly, c.raise, c.entryDate, c.exitDate, null), fl = M.ssFlows(c.initial, c.monthly, c.raise, c.entryDate, c.exitDate, null, true).filter((f) => f.t > 0);
    const t0 = Date.parse(c.entryDate + 'T00:00:00Z'), ks = Object.keys(co).sort();
    n++;
    if (ks.length !== fl.length || ks.some((d, i) => Math.abs((Date.parse(d + 'T00:00:00Z') - t0) / M.SS_YEAR_MS - fl[i].t) > 1e-12 || Math.abs(co[d] + fl[i].cf) > 1e-9)) fail('코드 전략 적립(contributions)이 daily 흐름과 다름 ' + c.entryDate + '~' + c.exitDate);
    // ③ SMA 끝 값 = 엔진의 청산일 값
    const sl = R.cfgSim.s && R.cfgSim.s.log, ms = R.metrics['cfg:s'];
    if (sl && sl.length && ms) { n++; const lt = sl[sl.length - 1]; if (Math.abs(ms.end - lt.total) > 1e-6 * Math.max(1, lt.total)) fail('SMA 끝 값 ' + ms.end + ' ≠ 청산일(' + lt.date + ') 값 ' + lt.total + (xd ? ' · 청산 ' + xd : '')); }
  }
  // ⑤ 실제 거래내역 + 마지막 행이 달 중간(정확한 청산일 · 주 단위 · 리밸런스 시점 옮김): 그 날까지의 입금이 엔진에 모두 들어감
  //    (예전엔 그달 월말 행이 청산일 뒤라 입금이 빠졌는데 연평균은 셈) — 9sig 넣은 돈 누계 · 그냥 보유 끝 값을 직접 계산과 대조
  for (let k = 0; k < 40; k++) {
    const a = M.DS.idx.get(Q[1 + Math.floor(rnd() * (Q.length - 30))][0]), b = Math.min(days.length - 2, a + 60 + Math.floor(rnd() * 900));
    const d0 = days[a].date, d1 = days[b].date, list = [];
    for (let i = a + 1; i <= Math.min(days.length - 1, b + 40); i++) if (rnd() < 0.06) list.push({ date: days[i].date, amount: Math.round(100 + rnd() * 5000) * (rnd() < 0.1 ? -0.3 : 1) });
    const sch = { byDate: new Map(), byMonth: new Map(), list: list.slice(), priceDateByMonth: new Map() };
    for (const r of list) { sch.byDate.set(r.date, (sch.byDate.get(r.date) || 0) + r.amount); sch.byMonth.set(r.date.slice(0, 7), (sch.byMonth.get(r.date.slice(0, 7)) || 0) + r.amount); }
    const per = pick(['quarterly', 'weekly', 'monthly', 'yearly']), mode = pick(['exact', 'shift', 'plain']);
    let rows = null;
    if (mode === 'exact') rows = M.ssExactRows(per, d0, d1);
    if (mode === 'shift') rows = M.ssShiftRows(per, 5 + Math.floor(rnd() * 40), d0, d1);
    if (rows && rows.length < 2) rows = null;
    const qi0 = Q.findIndex((r) => r[0] >= d0), qi1 = Math.max(qi0 + 1, Q.findIndex((r) => r[0] >= d1));
    const o = Object.assign({ initial: 10000, monthly: 0, raise: 0, rate: 0.04, qi0, qi1, period: per, rows, sched: sch }, mode === 'plain' ? {} : { ed: d0, xd: d1 }, M.ssOpts9(M.ssDefaults('9sig')));
    if (mode === 'plain') { o.qi0 = Math.max(0, qi0 - 1); }
    const r = M.ssRun9(o);
    if (!r.log.length) continue;
    const s0 = r.log[0].date, sL = r.log[r.log.length - 1].date;
    let want = 10000;
    const seen = new Set();
    for (const x of list) if (x.date > s0 && x.date <= sL && !seen.has(x.date)) { seen.add(x.date); want += sch.byDate.get(x.date); }
    const last = r.log[r.log.length - 1];
    n++;
    if (Math.abs(last.invested - want) > 1e-6 * Math.max(1, want)) fail('거래내역 9sig(' + per + ' ' + mode + ' ' + s0 + '~' + sL + '): 넣은 돈 ' + last.invested + ' ≠ 그날까지 입금 ' + want);
    // 그냥 보유 TQQQ: 시작에 전부 사고 입금일마다 그날 가격으로 삼 → 끝 값 = 주수 × 끝날 가격
    const bh = r.bh.tqqq, px = (d) => days[M.DS.idx.get(d)].tqqq;
    let sh = 10000 / px(s0);
    for (const d of seen) sh += sch.byDate.get(d) / px(d);
    const bv = bh[bh.length - 1].value, bw = sh * px(bh[bh.length - 1].date);
    n++;
    if (Math.abs(bv - bw) > 1e-6 * Math.max(1, bw)) fail('거래내역 그냥 보유(' + per + ' ' + mode + '): 끝 값 ' + bv + ' ≠ 직접 계산 ' + bw);
  }
  // ⑥ 사용자 코드가 시각이 붙은 날짜로 기록해도 적립 흐름이 같음 · ⑦ 아주 작은 값(−99.8%/년, 60년)도 IRR 부호를 바르게
  {
    const d0 = '1999-12-31', d1 = '2014-12-31', f1 = M.ssFlows(10000, 1000, 0.05, d0, d1, null, true), f2 = M.ssFlows(10000, 1000, 0.05, d0, d1 + 'T00:00:00.000Z', null, true);
    n++;
    if (f1.length !== f2.length || f1.length < 170) fail('시각이 붙은 날짜의 daily 흐름 ' + f2.length + ' ≠ ' + f1.length);
    const rs = -0.9982, T = 60, got = M.ssIrr([{ t: 0, cf: -100 }, { t: T, cf: 100 * Math.pow(1 + rs, T) }]);
    n++;
    if (got == null || Math.abs(got - rs * 100) > 1e-6) fail('아주 작은 값 IRR ' + got + ' ≠ ' + rs * 100);
  }
  // ④ 자료 첫해(1971 · 2026-10-21 전엔 1953)~최신, 시작 $10K + 매달 $1,000: 그냥 보유 연평균 = 흐름을 따로 풀어 구한 값 (예전: 50년 넘는 기간을 풀지 못해 대략식 ≈ 8%)
  S.saved = []; S.e = 1; S.x = Q.length - 1; S.iPos = M.ssInitialToPos(10000); S.mPos = M.ssMonthlyToPos(1000); S.raise = '0'; S.ed = ''; S.xd = ''; S.tx = null;
  M.ssRender();
  {
    const c = M.R.ctx, fv = M.R.base.bh.tqqq[M.R.base.bh.tqqq.length - 1].value, fl = M.ssFlows(c.initial, c.monthly, c.raise, c.d0, c.d1, null).concat([{ t: c.years, cf: fv }]);
    let lo = -0.5, hi = 2;
    const g = (r) => fl.reduce((s, f) => s + f.cf * Math.exp(Math.log1p(r) * (c.years - f.t)), 0);
    for (let i = 0; i < 300; i++) { const mid = (lo + hi) / 2; if (g(lo) * g(mid) > 0) lo = mid; else hi = mid; }
    const want = (lo + hi) / 2 * 100, got = M.R.metrics.bh.cagr;
    n++;
    if (!(c.years > 50) || Math.abs(got - want) > 1e-6) fail('자료 첫해~최신 그냥 보유 연평균 ' + got + ' ≠ 따로 푼 값 ' + want + ' (' + c.years.toFixed(1) + '년)');
  }
}
// ⑧ 9sig 기간 행 규칙 (2026-11-28 — 분기 번호·정확한 날짜 같은 규칙)
{
  let seed = 20261128;
  const rnd = () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const DS = M.DS, Q = DS.q, W = DS.w, dts = (rows) => rows.map((r) => r[0]);
  // 매주(분기 번호): 진입일 = 직전 분기말 그대로 · 사이 = 그 사이 주 마지막 거래일 · 끝 = 청산 분기말 그대로 (예전: 앞뒤 주말 행으로 넓힘)
  for (const [a, b] of [['2013-09-30', '2016-12-30'], ['2009-12-31', '2025-12-31'], ['1999-06-30', '2001-03-30']]) {
    const qi0 = Q.findIndex((r) => r[0] === a), qi1 = Q.findIndex((r) => r[0] === b);
    const r = M.ssRun9(Object.assign({ initial: 10000, monthly: 0, raise: 0, rate: 0.04, qi0, qi1, period: 'weekly', noBH: true }, M.ssOpts9(M.ssDefaults('9sig'))));
    const got = r.log.map((l) => l.date), want = [a, ...W.filter((w) => w[0] > a && w[0] < b).map((w) => w[0]), b];
    n++;
    if (JSON.stringify(got) !== JSON.stringify(want)) fail('매주 행 ' + a + '~' + b + ': ' + got.slice(0, 3) + ' … ' + got.slice(-2) + ' (' + got.length + ') ≠ ' + want.slice(0, 3) + ' … ' + want.slice(-2) + ' (' + want.length + ')');
  }
  // 매년: 진입일이 달의 마지막 거래일이면 해마다 같은 달 마지막 거래일(예전 2014-05-30 처럼 한 달 일찍 X) · 달 중간 진입이면 같은 날 이하 마지막 거래일 ·
  //       2/29 → 해마다 2월 마지막 거래일 · 마지막 기념일 뒤 청산일 = 평가만 · 기념일 행이 청산일이면 리밸런스로 끝
  const AN = [
    ['2013-06-28', '2016-12-30', ['2013-06-28', '2014-06-30', '2015-06-30', '2016-06-30', '2016-12-30'], 4],
    ['1989-12-29', '1993-06-30', ['1989-12-29', '1990-12-31', '1991-12-31', '1992-12-31', '1993-06-30'], 4],
    ['2016-02-29', '2019-03-29', ['2016-02-29', '2017-02-28', '2018-02-28', '2019-02-28', '2019-03-29'], 4],
    ['2013-06-28', '2015-06-26', ['2013-06-28', '2014-06-30', '2015-06-26'], 2],
    ['2013-06-28', '2015-06-30', ['2013-06-28', '2014-06-30', '2015-06-30'], -1],
    ['2015-03-11', '2018-05-15', ['2015-03-11', '2016-03-11', '2017-03-10', '2018-03-09', '2018-05-15'], 4],
    ['2009-12-31', '2016-12-30', ['2009-12-31', '2010-12-31', '2011-12-30', '2012-12-31', '2013-12-31', '2014-12-31', '2015-12-31', '2016-12-30'], -1],
  ];
  for (const [a, b, want, snap] of AN) {
    const r = M.ssAnnivRows(a, b);
    n++;
    if (JSON.stringify(dts(r.rows)) !== JSON.stringify(want) || r.snapAt !== snap) fail('매년 행 ' + a + '~' + b + ': ' + JSON.stringify(dts(r.rows)) + ' snap ' + r.snapAt + ' ≠ ' + JSON.stringify(want) + ' snap ' + snap);
  }
  { // 다음 기념일이 자료 끝 뒤(아직 안 옴): 마지막 날은 기념일 행이 아니라 평가만 — 달 중간 진입 · 월말 진입(그해 같은 달이 아직 안 끝남) 둘 다
    const L = DS.days.length - 1, me = (() => { for (let i = L - 1; i > 0; i--) if (DS.days[i].date.slice(0, 7) !== DS.days[i + 1].date.slice(0, 7)) return i; return 1; })();
    for (const a0 of [DS.days[me - 25].date, DS.days[me].date]) {
      const r0 = M.ssAnnivRows(a0, DS.days[L].date);
      n++;
      if (r0.rows.length !== 2 || r0.snapAt !== 1) fail('매년(' + a0 + '~): 아직 안 온 기념일을 행으로 넣음 ' + JSON.stringify(dts(r0.rows)) + ' snap ' + r0.snapAt);
    }
    { // 월말 진입 1년 뒤 같은 달이 지금 자료의 덜 끝난 달이면(예: 2025-11-28 진입 · 자료 2026-11-27 까지) 그 달 마지막 날을 기념일로 넣지 않음
      const lm = DS.days[L].date.slice(0, 7), pm = String(+lm.slice(0, 4) - 1) + lm.slice(4);
      let k0 = -1;
      for (let i = 0; i < L; i++) if (DS.days[i].date.slice(0, 7) === pm && DS.days[i + 1].date.slice(0, 7) !== pm) { k0 = i; break; }
      if (k0 >= 0 && DS.days[L].date.slice(0, 7) === lm) {
        const r1 = M.ssAnnivRows(DS.days[k0].date, DS.days[L].date);
        n++;
        if (r1.rows.length !== 2 || r1.snapAt !== 1) fail('매년(월말 ' + DS.days[k0].date + '~): 덜 끝난 같은 달의 마지막 날을 기념일로 넣음 ' + JSON.stringify(dts(r1.rows)));
      }
    }
    const a = DS.days[L - 120].date, r = M.ssAnnivRows(a, DS.days[L].date);
    n++;
    if (r.rows.length !== 2 || r.snapAt !== 1) fail('매년: 아직 안 온 기념일을 행으로 넣음 ' + JSON.stringify(dts(r.rows)) + ' snap ' + r.snapAt);
    const o = Object.assign({ initial: 10000, monthly: 0, raise: 0, rate: 0.04, qi0: 0, qi1: 1, ed: a, xd: DS.days[L].date, period: 'yearly', noBH: true }, M.ssOpts9(M.ssDefaults('9sig')));
    const lg = M.ssRun9(o).log;
    n++;
    if (!lg.length || lg[lg.length - 1].act.k !== 'SNAPSHOT') fail('매년: 마지막 기념일 뒤 청산일이 평가만이 아님 ' + (lg.length ? lg[lg.length - 1].act.k : '기록 없음'));
  }
  // 같은 기간을 분기 번호로 고르든 정확한 날짜(같은 날)로 고르든 화면 숫자가 모두 같음 — 매주·매달·매 분기·매년 · 리밸런스 시점 옮김 포함
  const CF = [['9sig', {}], ['9sig', { per: 'monthly' }], ['9sig', { per: 'weekly' }], ['9sig', { per: 'yearly' }], ['9sig', { per: 'weekly', rp: '40' }], ['9sig', { per: 'yearly', rp: '50' }], ['9sig', { per: 'yearly', park: 'qqq', cost: '0.1' }], ['sma', {}], ['bh', {}], ['invested', {}]];
  const pick = () => { const e = 1 + Math.floor(rnd() * (Q.length - 3)); return [e, Math.min(Q.length - 1, e + 1 + Math.floor(rnd() * (rnd() < 0.4 ? 30 : Q.length - e)))]; };
  const shot = (e, x, ed, xd, i, m) => {
    S.saved = CF.map(([t, p], k) => ({ id: 'q' + k, type: t, name: t + k, params: M.ssCleanParams(t, Object.assign(M.ssDefaults(t), p)), color: '#ffffff', hidden: false }));
    Object.assign(S, { e, x, ed, xd, iPos: i, mPos: M.ssMonthlyToPos(m), raise: '0', editing: null, panel: null, infl: false, log: false, tx: null });
    M.ssRender();
    return JSON.stringify([M.R.labels, M.R.metrics]);
  };
  for (let k = 0; k < 24; k++) {
    let [e, x] = pick();
    if (k === 0) { e = Q.findIndex((r) => r[0] === '2013-09-30') + 1; x = Q.findIndex((r) => r[0] === '2016-12-30'); }
    if (k === 1) { e = Q.findIndex((r) => r[0] === '2010-03-31'); x = Q.length - 1; }
    if (e >= x) continue;
    const i = [333, 500][k % 2], m = [500, 0, 1000][k % 3];
    n++;
    if (shot(e, x, '', '', i, m) !== shot(e, x, Q[e - 1][0], Q[x][0], i, m)) fail('분기 번호 ↔ 정확한 날짜(같은 날 ' + Q[e - 1][0] + '~' + Q[x][0] + ') 화면 숫자가 다름');
  }
}
// 넣은 돈 = 모든 계산이 같은 날 같은 돈 (2026-11-28 — 예전엔 달 중간 진입이면 9sig·그냥 보유·현금 복리만 첫 달 월말에 한 번 더 넣어
//   SMA 보다 한 달 치 많았음: 3-31 과 4-1 에 연달아) — 무작위 진입·청산(달 중간 포함) × 9sig 주기 4가지 × 인상률:
//   ssRun9 넣은 돈 = ssRunSma 넣은 돈 = 연평균(돈 가중) 흐름 합(r9 · r9base · day) · 공식 일정의 달 = 날짜의 달
{
  const Dd = M.DS.days.map((d) => d.date), cpS = M.ssCleanParams('sma', {});
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  let nC = 0, badC = 0, mid = 0, ex = null;
  for (let t = 0; t < 160; t++) {
    const ia = 200 + Math.floor(rnd() * (Dd.length - 900)), ib = Math.min(Dd.length - 1, ia + 30 + Math.floor(rnd() * 6000));
    const a = Dd[ia], b = Dd[ib], mo = [100, 500, 1234.5][t % 3], ra = [0, 0.03, 0.1][t % 3], per = ['quarterly', 'monthly', 'weekly', 'yearly'][t % 4];
    if (Dd[ia + 1] && Dd[ia + 1].slice(0, 7) === a.slice(0, 7)) mid++;
    const r9 = M.ssRun9(Object.assign({ initial: 10000, monthly: mo, raise: ra, rate: 0, qi0: 0, qi1: 1, ed: a, xd: b, period: per }, M.ssOpts9(Object.assign(M.ssDefaults('9sig'), { per }))));
    const rs = M.ssRunSma(Object.assign({ initial: 10000, monthly: mo, raise: ra, rate: 0, ed: a, xd: b }, M.ssOptsSma(cpS)));
    const sc = M.ssSchedule(mo, ra, a, b), fl = (mode) => -M.ssFlows(10000, mo, ra, a, b, sc, mode).reduce((x, f) => x + f.cf, 0);
    const v = [r9.contributed, rs.contributed, fl('r9'), fl('r9base'), fl('day'), r9.log[r9.log.length - 1].invested];
    const months = [...sc.byMonth.keys()].join(), dmon = [...new Set(sc.list.map((x) => x.date.slice(0, 7)))].join();
    nC++;
    if (!(v.every((x) => Math.abs(x - v[1]) < 1e-6) && months === dmon && r9.log[0].date === a && r9.log[r9.log.length - 1].date === b)) { badC++; if (!ex) ex = { a, b, per, v }; }
  }
  n++;
  if (badC || mid < 100) fail('넣은 돈: 9sig = SMA = 연평균 흐름 (' + nC + '번 · 달 중간 진입 ' + mid + '번) — 다름 ' + badC + '번 ' + JSON.stringify(ex));
  // 손 계산: 2015-01-02(달 첫 거래일) 진입 ~ 2015-12-31, 매달 500 → 2~12월 11번 = 1만 + 5,500 (예전 9sig 는 1월 말까지 12번 = 16,000)
  const h9 = M.ssRun9(Object.assign({ initial: 10000, monthly: 500, raise: 0, rate: 0, qi0: 0, qi1: 1, ed: '2015-01-02', xd: '2015-12-31', period: 'quarterly' }, M.ssOpts9(M.ssDefaults('9sig'))));
  n++;
  if (h9.contributed !== 15500) fail('넣은 돈 손 계산 2015-01-02 ~ 2015-12-31 = 15,500: ' + h9.contributed);
}
// 세금 (2026-11-28 — 양도세 22% · 분배금 미국 원천징수 15% 선택 · SMA 추세 · 그냥 보유 · 엔진 대조는 tests/sma200_test.cjs ⑦)
{
  const vm = require('vm'), lx = { console, Math, Date, JSON, Number, String, Array, Object, Boolean, RegExp, Error, Map, Set, parseFloat, parseInt, isFinite, Infinity, NaN,
    document: { getElementById() { return null; }, addEventListener() {}, querySelector() { return null; }, querySelectorAll() { return []; } }, window: { addEventListener() {} } };
  vm.createContext(lx);
  vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'src', 'stratsim', '30-library.js'), 'utf8') + ';globalThis.__L = { lib: SS_LIBRARY };', lx);
  const lib = lx.__L.lib, on = lib.filter((e) => e.preset && e.preset.params && (+e.preset.params.tax > 0 || +e.preset.params.wht > 0)).map((e) => e.name).sort();
  n++;
  // 2026-11-29: SMA 과최적화 탐색기 1위 프리셋 6개(#33~38)도 켬 — 탐색기 표와 같은 조건(0.1% · 22 · 15 — 위 '과최적화 탐색기 1위 프리셋' 검사)
  //  2026-12-05: SPXL SMA 200(#47)도 켬
  const ON = ['SMA · 최고 수익 1953–2025', 'SMA · 최고 수익 1990–2025', 'SMA · 최고 수익 2010–2025', 'SMA · 최저 낙폭 1953–2025', 'SMA · 최저 낙폭 1990–2025', 'SMA · 최저 낙폭 2010–2025', 'SOXL SMA 160', 'SPXL SMA 200', 'TECL SMA 250', 'TQQQ SMA 200'];
  if (JSON.stringify(on) !== JSON.stringify(ON)) fail('라이브러리 세금 켠 전략 = TQQQ SMA 200 · SOXL SMA 160 · SPXL SMA 200 · TECL SMA 250 · SMA 과최적화 1위 6개만: ' + JSON.stringify(on));
  for (const nm of ['TQQQ SMA 200', 'SOXL SMA 160', 'SPXL SMA 200', 'TECL SMA 250']) {
    const e = lib.find((x) => x.name === nm), pp = e && e.preset.params;
    n++;
    if (!pp || pp.tax !== '22' || pp.wht !== '15' || pp.cost !== '0.1') fail("라이브러리 '" + nm + "' 세금·비용: " + JSON.stringify(pp));
  }
  const d0 = M.ssDefaults('sma'), b0 = M.ssDefaults('bh');
  n++;
  if (d0.tax !== '0' || d0.wht !== '0' || b0.tax !== '0' || b0.wht !== '0') fail('새 전략·그냥 보유 기본값은 세금 끔: ' + JSON.stringify([d0, b0]));
  // 분배금 자료를 새로 받으면 원천징수 배수도 새로 (캐시가 예전 자료 값을 남기지 않음)
  {
    const raw = M.DS.taxRaw, f1 = M.ssWhtFactor('qqq', 0.15), a1 = f1 && f1[f1.length - 1];
    M.ssSetTaxData(raw.divs.map((e) => Object.assign({}, e, { y: e.y / 2 })), raw.fx);
    const f2 = M.ssWhtFactor('qqq', 0.15), a2 = f2 && f2[f2.length - 1];
    M.ssSetTaxData(raw.divs, raw.fx);
    const f3 = M.ssWhtFactor('qqq', 0.15), a3 = f3 && f3[f3.length - 1];
    n++;
    if (!(a1 > 0.5 && a1 < 1 && a2 > a1 && a2 < 1 && a3 === a1)) fail('분배금 자료를 바꾸면 원천징수 배수도 새로: ' + JSON.stringify([a1, a2, a3]));
  }
  // 저장 전략이 세금을 켜면 그냥 보유 기본 선도 같은 세금(보이는 것만) · 화면 숫자에 세금 요약
  const p43 = M.ssCleanParams('sma', lib.find((x) => x.name === 'TQQQ SMA 200').preset.params);
  S.saved = [{ id: 't1', type: 'sma', name: 'TQQQ SMA 200', params: p43, color: '#ffffff', hidden: false }];
  S.e = M.DS.q.findIndex((r) => r[0] >= '2010-12-31'); S.x = M.DS.q.length - 1; S.iPos = M.ssInitialToPos(100000); S.mPos = M.ssMonthlyToPos(0); S.raise = '0'; S.ed = ''; S.xd = ''; S.editing = null; S.panel = null; S.infl = false; S.tx = null;
  const bd = M.ssBaseDefaults('bh');
  n++;
  if (bd.tax !== '22' || bd.wht !== '15') fail('그냥 보유 기본 선 = 저장 전략 세금: ' + JSON.stringify(bd));
  M.ssRender();
  const mt = M.R.metrics['cfg:t1'], mb = M.R.metrics.bh, lb = (M.R.datasets.find((d) => d._key === 'bh') || {}).label || '';
  n++;
  if (!mt || !mt.tax || !(mt.tax.paid > 0) || !(mt.tax.whtPaid > 0) || !(mt.tax.liq > 0 && mt.tax.liq <= mt.end * 1.0001) || mt.tax.hold) fail('SMA 200 세금 요약: ' + JSON.stringify(mt && mt.tax));
  n++;
  if (!mb || !mb.tax || !mb.tax.hold || !(mb.tax.due > 0) || !(mb.tax.whtPaid > 0) || Math.abs(mb.tax.liq - (mb.end - mb.tax.due)) > 1e-6 || !/세금/.test(lb)) fail('그냥 보유 세금 요약·선 이름: ' + JSON.stringify([mb && mb.tax, lb]));
  // 그냥 보유 세금 칸 = 기본 선을 그린 같은 실행(ssRun9 r.bhTax) — 선과 다른 길로 따로 세지 않음
  n++;
  if (!M.R.base.bhTax || M.R.base.bhTax.key !== 'tqqq' || mb.tax.due !== M.R.base.bhTax.due || mb.tax.whtPaid !== M.R.base.bhTax.wht
    || Math.abs(M.R.base.bhTax.end - M.R.base.bh.tqqq[M.R.base.bh.tqqq.length - 1].value) > 1e-9) fail('그냥 보유 세금 칸 = 기본 선 실행: ' + JSON.stringify([mb.tax, M.R.base.bhTax]));
  // 공유 링크: 그냥 보유 창이 열려 있으면 그 창의 세금(bx) · 닫혀 있으면 없음 · 받는 쪽은 bx 또는 받은 저장 전략을 따른 표준값
  {
    const keepB = S.base.bh, keepP = S.panel;
    S.panel = 'bh'; S.base.bh = { ul: 'spy', tax: '0', wht: '15' };
    const o1 = M.ssShareState();
    S.panel = null;
    const o2 = M.ssShareState();
    n++;
    if (!o1.bx || o1.bx.tax !== '0' || o1.bx.wht !== '15' || o2.bx) fail('공유 링크 bx: ' + JSON.stringify([o1.bx, o2.bx]));
    S.base.bh = { ul: 'spy', tax: '0', wht: '0' }; M.ssApplySharedBhTax({ bx: { tax: '0', wht: '15' } });
    const r1 = Object.assign({}, S.base.bh);
    S.base.bh = { ul: 'spy', tax: '0', wht: '0' }; M.ssApplySharedBhTax({});
    const r2 = Object.assign({}, S.base.bh);
    S.base.bh = { ul: 'spy', tax: '0', wht: '0' }; M.ssApplySharedBhTax({ bx: { tax: '99', wht: 'x' } });
    const r3 = Object.assign({}, S.base.bh);
    n++;
    if (r1.tax !== '0' || r1.wht !== '15' || r1.ul !== 'spy' || r2.tax !== '22' || r2.wht !== '15' || r3.tax !== '22' || r3.wht !== '15')
      fail('공유 링크 받기 — bx · 저장 전략 따름 · 이상한 값은 표준값: ' + JSON.stringify([r1, r2, r3]));
    S.base.bh = keepB; S.panel = keepP;
  }
  // 저장한 그냥 보유(세금 켬)의 세금 칸 = 그 선을 그린 같은 실행
  {
    const keepS = S.saved;
    S.saved = [{ id: 'tb', type: 'bh', name: 'SPY', params: M.ssCleanParams('bh', { ul: 'spy', tax: '22', wht: '15' }), color: '#dddddd', hidden: false }];
    M.ssRender();
    const mq = M.R.metrics['cfg:tb'];
    n++;
    if (!mq || !mq.tax || !mq.tax.hold || !(mq.tax.due > 0) || !(mq.tax.whtPaid > 0) || Math.abs(mq.tax.liq - (mq.end - mq.tax.due)) > 1e-6 * mq.end) fail('저장한 그냥 보유 세금 칸: ' + JSON.stringify(mq && mq.tax));
    S.saved = keepS; M.ssRender();
  }
  S.saved[0].hidden = true;
  n++;
  if (M.ssBaseDefaults('bh').tax !== '0') fail('숨긴 저장 전략은 그냥 보유 기본 선 세금에 안 들어감');
  M.ssRender();
  n++;
  if (M.R.metrics.bh.tax || /세금/.test((M.R.datasets.find((d) => d._key === 'bh') || {}).label || '')) fail('세금 켠 전략을 숨기면 그냥 보유 기본 선은 세금 없음');
  // 세금 끈 같은 SMA 와 비교: 켜면 끝 금액이 작고 TAX 기록이 생김
  S.saved = [{ id: 't2', type: 'sma', name: 'a', params: Object.assign({}, p43, { tax: '0', wht: '0' }), color: '#ffffff', hidden: false }, { id: 't3', type: 'sma', name: 'b', params: p43, color: '#eeeeee', hidden: false }];
  M.ssRender();
  const ma = M.R.metrics['cfg:t2'], mbb = M.R.metrics['cfg:t3'];
  n++;
  if (!(ma && mbb && mbb.end < ma.end && !ma.tax && M.R.cfgSim.t3.log.some((l) => l.action === 'TAX'))) fail('세금 켬 < 끔 · 양도세 기록: ' + JSON.stringify([ma && ma.end, mbb && mbb.end]));
  S.saved = [];
}
console.log('stratsim_test: 검사 ' + n + '개 · 실패 ' + bad + '개');
process.exit(bad ? 1 : 0);
