#!/usr/bin/env node
/* [FC-ENGINE] 4대보험 요율(연도별 표 INS_Y)·간이세액 — 정수(분수) 계산과 대조 (node tests/ins_test.cjs · 회귀 테스트가 부름)
   · 2026-12-23: ① 300만원 × 0.9% 가 소수 오차로 26,999.999… → 26,990원으로 버려지던 것(천원 단위 월급 11,701칸 중 510칸이 10원씩 적음) ② 새해 요율이 저절로 바뀌는지 */
const fs = require('fs'), path = require('path'), vm = require('vm');
const s = fs.readFileSync(path.join(__dirname, '..', 'src', 'index.html'), 'utf8');
const i = s.indexOf('var FC = (function'), j = s.indexOf('\n})();', i) + 6;
const c = { console }; vm.createContext(c); vm.runInContext(s.slice(i, j) + ';globalThis.FC = FC;', c);
const FC = c.FC; let n = 0, bad = 0;
const ok = (v, m, x) => { n++; if (!v) { bad++; console.log('FAIL', m, x === undefined ? '' : JSON.stringify(x)); } };
const f10 = (num, den) => Number(num / (den * 10n)) * 10;      // 10원 미만 버림 (정확한 정수 계산)
for (const [ymd, P, L, capLo, capHi] of [['2026-01', 475n, 9448n, 400000, 6370000], ['2026-12', 475n, 9448n, 410000, 6590000], ['2027-01', 500n, 9994n, 410000, 6590000]]) {
  let miss = [];
  for (let m = 300000; m <= 12e6; m += 1000) {
    const base = Math.min(Math.max(m, capLo), capHi), h = f10(BigInt(m) * 3595n, 100000n);
    const w = [f10(BigInt(base) * P, 10000n), h, f10(BigInt(h) * L, 71900n), f10(BigInt(m) * 9n, 1000n)], y = FC.insurance(m, ymd);
    if ([y.pension, y.health, y.ltc, y.employ].join() !== w.join()) miss.push([m, y, w]);
  }
  ok(!miss.length, ymd + ' 월급 30만~1,200만원 천원마다 4대보험 = 정수 계산', [miss.length, miss[0]]);
}
const a = FC.salary({ annual: 5e7, nontax: 2e5, family: 1, kids: 0, ratio: 100, ymd: '2026-12' });
ok(a.net === 3571586 && a.ins.total === 385400, '연봉 5,000만원 2026년 = 설명글의 예시(월 3,571,586원)', a);
const b = FC.salary({ annual: 5e7, nontax: 2e5, family: 1, kids: 0, ratio: 100, ymd: '2027-01' });
ok(b.ins.pension === 198300 && b.ins.ltc === 19820 && b.net === 3560576, '2027년 1월 = 국민연금 5% · 장기요양 13.90%', b);
ok(FC.insRates('2027-01').y === 2027 && FC.insRates('2026-12').y === 2026 && FC.insRates('2040-01').y === Math.max(...Object.keys(FC.INS_Y).map(Number)), '표에 없는 뒤 해 = 마지막 해');
const now = new Date(Date.now() + 9 * 36e5).toISOString().slice(0, 7), y0 = +now.slice(0, 4);
ok(JSON.stringify(FC.insurance(3e6)) === JSON.stringify(FC.insurance(3e6, now)), '날짜를 안 주면 오늘(한국 시간) 요율');
if (!FC.INS_Y[y0]) console.log('경고: ' + y0 + '년 요율이 INS_Y 표에 없음 — 새 요율을 넣어야 함');
if (FC.INS_Y[y0] && FC.INS_Y[y0].capY < y0) console.log('경고: ' + y0 + '년 건강보험료 상·하한 고시가 아직 반영되지 않음(INS_Y ' + y0 + ' 줄의 hMin·hMax·hMaxSelf·capY)');
console.log('ins_test: 검사 ' + n + '개 · 실패 ' + bad + '개');
process.exit(bad ? 1 : 0);
