/* SMA 200 백테스트 엔진([SMA200-ENG] SMB) 검사 — node tests/sma200_test.cjs [--full]  (run_regression.py 가 자동 실행)
   · src/index.html 의 SMB · MBT 를 그대로 꺼내 씀 (관리자 화면 /sma200/ 과 같은 코드) · 비교 기준 = 투자전략 시뮬레이터 엔진(scripts/stratsim_fit.cjs 가 꺼낸 ssRunSma)
   · ① 시뮬레이터와 같게: 무작위 손잡이 조합(선택지 전부) × 무작위 기간(자료 첫날 1971-02-05~) — 끝 금액 차이 0 · 날마다 평가금 = 시뮬레이터 보유(dd) × 종가 · 최대 낙폭 같음
   · ② 실전(1주 단위 · 수수료 = 체결 금액 × 수수료율 · SEC · 분배금 원천징수)·시뮬 방식 × 양도세(선입선출·이동평균) × 이자세 — 거래 기록만으로 따로 다시 계산:
        날마다 현금·주식 · 매수·매도 금액 · 분배금 · 현금 이자 · 연도별 원화 손익(결제일 환율·결제일 연도) · 세액 · 납부일(다음 해 5/1 — 휴장이면 다음 첫 거래일) · 납부액(그날 환율) · 끝날 정리 값 · 평가금
        + 규칙: 실전은 소수 주 없음 · 현금 음수 없음 · 보유하기로 한 날은 1주 값보다 적은 현금만 남음
        + 분배금(2026-12-06 — 자동매매 실행기 원장과 같게): 분배락일 아침 보유 × 분배금 × 0.85 센트 아래 버림 → 35거래일(실행기 달력 = 사이트 [MUHAN] nyHolidays 로 따로 셈) 뒤 장 전에 현금 ·
          분배락 기록(dx) · 끝날 안 들어온 것(divPend · 전부 팔면에 더함) · 일부는 divLag 0(예전 방식 — 프로그램 기준 계산 대조용)으로
   · ③ 자료: 실제 일봉 달력(빠진 날 0 · 달력 밖 날 0) · 프리셋 첫 시작 가능일 = 쓰는 지표가 모두 나온 첫날(따로 계산)
   · ④ 도우미: clean(선택지 밖 → 프리셋) · stats(연평균·낙폭 식) · bh(그냥 보유 세전·세후 따로 계산) · plan(매월 첫 거래일 · 끝 20거래일 전) · one = run + stats + bh
   · ⑥ SOXL 화면(/soxl-sma160/ 'SOXL SMA 160' · 원본 SXCFG): 자료 · 기본값(= 시뮬레이터 라이브러리 'SOXL SMA 160' 손잡이) · 첫 시작 가능일 · SOXL·SOXX 를 더해도 TQQQ 쪽 결과 그대로 · ②·⑤ 를 SOXL 자료로 한 번 더
   · ⑨ SPXL 화면(/spxl-sma200/ 'SPXL SMA 200' · 원본 SPCFG · 2026-12-05): 기본값(= 시뮬레이터 라이브러리 #47) · 종목 칸 · 첫 시작 가능일 · 설명서 숫자 · ②·⑤ 를 SPXL 자료로
   · ⑩ 3종 SMA 백테스트([SMA3-ENG] SMB3 · 2026-12-06): 엔진 o.tax.due 연결부(SMB·SMBB — 없으면 예전과 같음 · 있으면 그 세액) · 계좌 하나 = 그 엔진 그대로 · 따로 = 계좌 합 ·
        합산 신고(그해 합계 차익 − 250만 × 22% · 이익 비율 몫 · 고정점) · 끝날 합산 세금 따로 다시 셈 · 화면 손잡이 = 각 화면 base() · 설명서 숫자(2026-12-04 까지)
   · ⑪ 국내 결제일(SMB.krTab · 2026-12-07 — 한국 증권사(토스증권) 기준): 미국 거래일 → 미국 결제일(T+1 · 2024-05-28 전 T+2 · 2017-09-05 전 T+3 · 은행 휴일 건너뜀) → 다음 첫 한국 영업일(매매기준율 고시일)
        = 시험의 독립 계산(따로 꺼낸 달력 · 하루씩 걸어 찾음)과 모든 거래일에서 같음 · 토스증권 안내 날짜 · 해마다 '12월 마지막 한국 영업일 전 미국 결제일'까지가 그해 · 자료 밖(끝 뒤·첫날 앞) ·
        ②·⑧ 독립 검산의 절반은 국내 결제일 기준으로(엔진 = krTab · 검산 = 독립 계산) · 화면·설명서 숫자는 국내 결제일 기준
   · ⑧ 바닥 분할매수 덧붙이기([SMA200-BOT] SMBB · SOXL 화면 SXCFG.bot · 2026-12-01): 끄면 SMB.run·one 과 모든 값이 같음 · 시뮬 방식 = 주 전략 계좌 + 따로 든 SOXL 계산 · 실전·세금 검산(②)에 바닥 분할매수 거래까지 · 산 날 규칙 · 도우미(낙폭 · 선행 PER 이어 붙이기 · 그날 전 값)
   실패가 있으면 'FAIL …' 줄과 종료 코드 1 */
'use strict';
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');
const src = fs.readFileSync(path.join(ROOT, 'src', 'index.html'), 'utf8');
const a0 = src.indexOf('var SMB = (function'), b0 = src.indexOf("if (typeof module !== 'undefined') module.exports = SMB;", a0);
if (a0 < 0 || b0 < 0) throw new Error('SMB 없음');
const SMB = new Function(src.slice(a0, b0) + '\nreturn SMB;')();
/* [SMA200-BOT] 바닥 분할매수 덧붙이기 엔진 SMBB (2026-12-01) — SMB 를 받아 씀 */
const a1 = src.indexOf('var SMBB = (function'), b1 = src.indexOf("if (typeof module !== 'undefined') module.exports = SMBB;", a1);
if (a1 < 0 || b1 < 0) throw new Error('SMBB 없음');
const SMBB = new Function('SMB', src.slice(a1, b1) + '\nreturn SMBB;')(SMB);
/* [SMA3-ENG] 3종 SMA 백테스트 계산 SMB3 (2026-12-06) — SMB · SMBB 를 받아 씀 */
const a3 = src.indexOf('var SMB3 = (function'), b3 = src.indexOf("if (typeof module !== 'undefined') module.exports = SMB3;", a3);
if (a3 < 0 || b3 < 0) throw new Error('SMB3 없음');
const SMB3 = new Function('SMB', 'SMBB', src.slice(a3, b3) + '\nreturn SMB3;')(SMB, SMBB);
const mA = src.indexOf('window.MBT = (function () {'), endM = "okOpen: okOpen, withOpen: withOpen, preOpen: preOpen, OPX: OPX };\n})();", mB = src.indexOf(endM, mA);
if (mA < 0 || mB < 0) throw new Error('MBT 없음');
const win = { mdLoad: n => Promise.resolve(JSON.parse(fs.readFileSync(path.join(ROOT, 'data', n), 'utf8'))) };
new Function('window', src.slice(mA, mB + endM.length))(win);
const MBT = win.MBT, FULL = process.argv.includes('--full');
/* 실행기 달력(분배금 들어오는 날) — 사이트 [MUHAN] nyHolidays(오늘의 주문 화면 달력 · 자동매매 src/time.js 와 같은 규칙)를 그대로 꺼내 셈 → 엔진 안 사본(SMB.payDate)과 따로 */
const hA = src.indexOf('  function nyHolidays(y) {'), hB = src.indexOf('return (NYHOL[y] = o);\n  }', hA);
if (hA < 0 || hB < 0) throw new Error('[MUHAN] nyHolidays 없음');
const nyHolidaysT = new Function('var NYHOL = {};\n' + src.slice(hA, hB) + 'return (NYHOL[y] = o);\n  }\nreturn nyHolidays;')();
const tdayT = s2 => { const w = new Date(s2 + 'T12:00:00Z').getUTCDay(); return w !== 0 && w !== 6 && !nyHolidaysT(+s2.slice(0, 4))[s2]; };
const addTdT = (s2, n) => { let t = new Date(s2 + 'T12:00:00Z'); for (let i = 0; i < n; i++) { do t = new Date(t.getTime() + 864e5); while (!tdayT(t.toISOString().slice(0, 10))); } return t.toISOString().slice(0, 10); };
const F = require(path.join(ROOT, 'scripts', 'stratsim_fit.cjs')); const M = F.M, DS = M.DS;
let ok = 0, bad = 0, simDates = null, runsX = 0;
function check(name, cond, info) { if (cond) ok++; else { bad++; if (bad < 40) console.log('FAIL ' + name + (info !== undefined ? ' — ' + (typeof info === 'string' ? info : JSON.stringify(info)).slice(0, 400) : '')); } }
let seed = 20261021; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const pick = a => a[Math.floor(rnd() * a.length)];

(async () => {
  /* ── ① 시뮬레이터와 같게 ── */
  const Dsim = SMB.fromCsv(fs.readFileSync(path.join(ROOT, 'data', 'stratsim', 'prices.csv'), 'utf8'));
  check('시뮬레이터 자료 달력 = 시뮬레이터', Dsim.d.length === DS.days.length && Dsim.d.every((x, i) => x === DS.days[i].date));
  check('시뮬레이터 자료 종목 = SMB.SIM = 시뮬레이터 SS_ASSETS (SOXL·SOXX 2026-11-05 · TECL·XLK 2026-11-27 · ROM·IVV·VOO 2026-12-04 · USD 2026-12-05 맨 뒤 추가)', JSON.stringify(Object.keys(Dsim.px).sort()) === JSON.stringify(SMB.SIM.slice().sort()) && JSON.stringify(SMB.ASSETS) === JSON.stringify(SMB.SIM) &&
    JSON.stringify(SMB.ASSETS) === JSON.stringify(M.SS_ASSETS) && JSON.stringify(SMB.EXT) === '["soxl","soxx","tecl","xlk","rom","ivv","voo","usd"]' && SMB.ASSETS.slice(-8).join() === 'soxl,soxx,tecl,xlk,rom,ivv,voo,usd' && SMB.ASSETS.slice(0, 7).join() === 'tqqq,qqq,spy,qld,sso,spxl,sqqq', [Object.keys(Dsim.px), SMB.ASSETS, M.SS_ASSETS]);
  {   /* SOXL·SOXX 열: 1994-05-04(필라델피아 반도체 지수 첫날)부터 값 · XLK: 1971-02-05(자료 첫날 — 상장 전 재현) · 그 전은 0 · 빈 날 없음
       TECL: XLK 재현을 이어 붙여 자료 첫날부터(2026-11-27 파마-프렌치 업종 재료 — XLK 식 오차가 이어 붙이기 한도 5% 안 · 처음엔 1998-12-22 부터) */
    const f = k => Dsim.px[k].findIndex(v => v > 0), F0 = { soxl: ['1994-05-04'], soxx: ['1994-05-04'], tecl: [Dsim.d[0]], xlk: [Dsim.d[0]], rom: [Dsim.d[0]], ivv: [Dsim.d[0]], voo: [Dsim.d[0]], usd: ['1994-05-04'] };
    check('시뮬레이터 자료 SOXL·SOXX·USD 1994-05-04 · TECL·XLK·ROM·IVV·VOO 자료 첫날부터 · 그 뒤 빈 날 없음', Object.keys(F0).every(k => F0[k].indexOf(Dsim.d[f(k)]) >= 0 && Dsim.px[k].slice(f(k)).every(v => v > 0)) && Dsim.d[0] === '1971-02-05', Object.keys(F0).map(k => Dsim.d[f(k)]));
  }
  for (const k of SMB.SIM) check('시뮬레이터 자료 가격 ' + k, Dsim.px[k].every((v, i) => v === DS.days[i][k] || (Number.isNaN(v) && Number.isNaN(DS.days[i][k]))));
  const NP = FULL ? 3000 : 700;
  let wF = 0, wE = 0, wD = 0, n1 = 0;
  for (let t = 0; t < NP; t++) {
    const p = {}; for (const k in SMB.OPTS) p[k] = rnd() < 0.5 ? SMB.PRESET[k] : pick(SMB.OPTS[k])[0];
    if (t % 5 === 0) Object.assign(p, SMB.PRESET);
    const a = Math.floor(rnd() * (Dsim.d.length - 300)), b = Math.min(Dsim.d.length - 1, a + 20 + Math.floor(rnd() * (rnd() < 0.3 ? 20000 : 3000)));
    const cp = M.ssCleanParams('sma', p);
    const r = M.ssRunSma(Object.assign({ initial: 100000, monthly: 0, raise: 0, rate: M.ssRate9(cp), dd: true, ed: Dsim.d[a], xd: Dsim.d[b] }, M.ssOptsSma(cp)));
    const x = SMB.run(Dsim, p, { from: a, to: b, capital: 100000, mode: 'sim', tax: null, intTax: 0 });
    const v = r.points[r.points.length - 1].value;
    wF = Math.max(wF, Math.abs(v - x.final) / Math.abs(v));
    wD = Math.max(wD, Math.abs(M.ssDailyDDMulti(r.dd).pct + SMB.mdd(x.eq)));
    if (r.dd.length !== x.eq.length) { check('날 수 같음', false, [Dsim.d[a], Dsim.d[b]]); continue; }
    for (let i = 0; i < r.dd.length; i++) { const c = r.dd[i], row = DS.days[a + i]; let vv = c.cash || 0; for (const k in c.h) vv += c.h[k] * row[k]; wE = Math.max(wE, Math.abs(vv - x.eq[i]) / Math.max(1, Math.abs(vv))); }
    /* 거래 횟수: 시뮬레이터 기록의 전량 매도(EXIT · BG-GTFO 중 현금이 된 날) = 엔진 nSell
       (시뮬레이터는 '팔았을 때' 자산을 사는 날도 EXIT 로 적지만 그날은 매수라서 뺀다) */
    const ns = r.log.filter(l => (l.action === 'EXIT' || l.action === 'BG-GTFO') && l.held === 'cash').length;
    if (ns !== x.nSell) check('전량 매도 횟수 = 시뮬레이터', false, [ns, x.nSell, Dsim.d[a], Dsim.d[b], p]);
    n1++;
  }
  check('시뮬레이터와 같게: 끝 금액 차이 0 (' + n1 + '번)', wF === 0, wF);
  check('시뮬레이터와 같게: 날마다 평가금 (상대 1e-12 이내)', wE < 1e-12, wE);
  check('시뮬레이터와 같게: 최대 낙폭 (1e-12 이내)', wD < 1e-12, wD);

  /* ── ③ 실제 일봉 자료 ── */
  const J = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'etfcagr.json'), 'utf8')), X = {};
  for (const k of ['tqqq', 'qqq', 'spy', 'qld', 'sso', 'spxl']) X[k] = MBT.fromCagr(J.series[k.toUpperCase()]);
  const D = SMB.fromSeries(X), N = D.d.length, Fx = await MBT.fxData(), fx = MBT.fxFor(D.d, Fx);
  /* ── 국내 결제일(2026-12-07 · SMB.krTab) 독립 계산 — 엔진과 다른 길: 시험이 따로 꺼낸 [MUHAN] 달력(tdayT) · 날짜를 하루씩 걸어 고시일 집합에서 찾음 ── */
  const dStr = n => new Date(n * 864e5).toISOString().slice(0, 10), FXS = new Map(Fx.d.map((n, i) => [dStr(n), Fx.v[i]])), FX0 = dStr(Fx.d[0]), FX1 = dStr(Fx.d[Fx.d.length - 1]);
  const dAdd = (s2, n) => new Date(Date.parse(s2 + 'T12:00:00Z') + n * 864e5).toISOString().slice(0, 10), dWd = s2 => new Date(s2 + 'T12:00:00Z').getUTCDay();
  const bankT = s2 => { const md = s2.slice(5), w = dWd(s2), dd = +s2.slice(8); return (s2.slice(5, 7) === '10' && w === 1 && dd >= 8 && dd <= 14) || (md === '11-11' && w >= 1 && w <= 5) || (md === '11-12' && w === 1); };
  const usSetT = s2 => { let n = s2 < '2017-09-05' ? 3 : s2 < '2024-05-28' ? 2 : 1, t = s2; while (n > 0) { t = dAdd(t, 1); if (tdayT(t) && !bankT(t)) n--; } return t; };
  const krOneT = s2 => { const u = usSetT(s2); let k = u, got = null;
    if (u >= FX0 && u < FX1) for (let i = 0; i < 14 && !got; i++) { k = dAdd(k, 1); if (FXS.has(k)) got = k; }   /* 14일 안에 고시일이 없으면 자료 구멍 → 평일 규칙 */
    if (!got) { k = u; do k = dAdd(k, 1); while (dWd(k) === 0 || dWd(k) === 6 || k.slice(5) === '01-01' || k.slice(5) === '12-25'); }
    let fb = Fx.v[0]; if (!got && u >= FX0) { let t = k; for (let i = 0; i < 20000 && !FXS.has(t); i++) t = dAdd(t, -1); fb = FXS.has(t) ? FXS.get(t) : Fx.v[0]; }   /* 그날까지의 마지막 값 */
    return { u, k: got || k, fx: got ? FXS.get(got) : fb }; };
  const KRC = new Map();
  const krOf = D2 => { let x = KRC.get(D2); if (!x) { const r = D2.d.map(krOneT); x = { eng: SMB.krTab(D2.d, Fx.d, Fx.v), ref: { y: r.map(z => +z.k.slice(0, 4)), fx: r.map(z => z.fx), k: r.map(z => z.k), u: r.map(z => z.u) } }; KRC.set(D2, x); } return x; };
  let NKR = 0, NMOVED = 0;   /* 국내 결제일 기준으로 검산한 번 수 · 그 가운데 귀속 해가 미국 결제일 기준과 달라진 매도 수 */
  check('실제 일봉: 상장 뒤 빠진 날 0', D.gaps.length === 0, D.gaps.slice(0, 5));
  check('실제 일봉: 달력 밖 날 0', D.extra.length === 0, D.extra.slice(0, 5));
  check('실제 일봉: SQQQ 없음(0)', D.px.sqqq.every(v => v === 0));
  check('실제 일봉: 끝 = 모든 종목의 가장 이른 끝', D.d[N - 1] === Object.values(D.ends).sort()[0], [D.d[N - 1], D.ends]);
  {
    const fv = SMB.firstValid(D, SMB.PRESET), K = SMB.knobs(SMB.PRESET), s200 = SMB.sma(D.px.qqq, 200), t200 = SMB.sma(D.px.tqqq, 200), r9 = SMB.rsi(D.px.qqq, 9), r7 = SMB.rsi(D.px.qqq, 7);
    let e = -1; for (let i = 0; i < N; i++) if (s200[i] != null && t200[i] != null && r9[i] != null && r7[i] != null && D.px.tqqq[i] > 0 && D.px.qqq[i] > 0) { e = i; break; }
    check('프리셋 첫 시작 가능일 = 지표가 모두 나온 첫날', fv === e && K.bga === 'tqqq', [D.d[fv], D.d[e]]);
  }

  /* ── ② 실전·세금 독립 검산 — recheck(자료, 환율, 횟수, 손잡이 만들기, 이름 앞글자) · TQQQ 자료(여기) · SOXL 자료(⑥) ── */
  const recheck = (D, fx, NR, gen, tag, XB) => {   /* XB = { run(D, p, o) · bot(D) → o.bot · n(지나간 단계 수) } — 바닥 분할매수(SMBB) 검산 (⑧) */
  const N = D.d.length;
  let KRr = null;   /* 홀수 번째(t % 2 === 1)는 국내 결제일 기준(2026-12-07): 엔진엔 SMB.krTab(krOf(D).eng) · 검산은 시험의 독립 계산(krOf(D).ref) */
  const sIdx = i => i + (D.d[i] < '2024-05-28' ? 2 : 1);
  const yrUS = i => { const j = sIdx(i); return j < N ? +D.d[j].slice(0, 4) : null; };
  const yr = i => { if (KRr) return KRr.y[i]; const j = sIdx(i); if (j < N) return +D.d[j].slice(0, 4); const t = new Date(D.d[N - 1] + 'T12:00:00Z'); let m = j - (N - 1); while (m > 0) { t.setUTCDate(t.getUTCDate() + 1); if (t.getUTCDay() % 6) m--; } return t.getUTCFullYear(); };
  const fxA = i => KRr ? KRr.fx[i] : fx[Math.min(N - 1, sIdx(i))];
  let runs = 0, wPer = 0, wG = 0, wLiq = 0, wDiv = 0, wInt = 0, wEq = 0, nTaxSell = 0, nPaid = 0, nDiv = 0, nBase = 0, nEx = 0, nPend = 0;
  for (let t = 0; t < NR; t++) {
    const p = gen(t);
    const fv = SMB.firstValid(D, p); if (fv < 0 || fv > N - 320) continue;
    const a = fv + Math.floor(rnd() * (N - fv - 300)), b = Math.min(N - 1, a + 60 + Math.floor(rnd() * 5000));
    const mode = rnd() < 0.75 ? 'real' : 'sim', fee = pick([0, 0.0002, 0.001, 0.0025, 0.005]), method = pick(['fifo', 'avg']), intTax = pick([0, 0.154]);
    const o = { from: a, to: b, capital: pick([3000, 20000, 100000, 1e6]), mode, fee, sec: 0.0000206, divTax: 0.15, intTax, tax: { fx: i => fx[i], method }, rows: true };
    KRr = t % 2 === 1 ? krOf(D).ref : null; if (KRr) { o.tax.kr = krOf(D).eng; NKR++; }
    const lag0 = t % 7 === 3;   /* 일부는 예전 방식(divLag 0 — 분배락일 장 마감 뒤 바로 · 버림 없음 · 프로그램 core.simulate 대조 시험이 씀) */
    if (lag0) o.divLag = 0;
    if (XB) o.bot = XB.bot(D);
    const R = XB ? XB.run(D, p, o) : SMB.run(D, p, o), K = R.K, sec = mode === 'real' ? o.sec : 0;
    if (XB && R.bot) XB.n += R.bot.n;
    runs++;
    let cash = o.capital; const sh = {}; SMB.ASSETS.forEach(k => sh[k] = 0);
    const lots = {}, pool = {}, gain = {}, dq = []; let divSum = 0, intSum = 0, pm = D.d[a].slice(0, 7), ext = 0;
    for (const r of R.rows) {
      const i = r.i, mr = K.rate / 12 * (1 - intTax);
      if (i > a) { const mo = D.d[i].slice(0, 7); if (mo !== pm && cash > 0) { const it = cash * mr; cash += it; intSum += it; if (Math.abs(it - r.int) > 1e-6 * Math.max(1, it)) check('이자', false, [D.d[i], it, r.int]); } pm = mo; }
      const sh0 = Object.assign({}, sh);
      /* 분배금 — 들어올 날(분배락 35거래일 뒤 · 그 날짜 또는 뒤 첫 거래일)이 된 것을 장 열기 전에 현금으로 (그날 판단·매수에 씀) */
      let dcIn = 0;
      for (let j = 0; j < dq.length; j++) if (dq[j].pay <= D.d[i]) { dcIn += dq[j].amt; dq.splice(j--, 1); }
      cash += dcIn;
      const doSell = s => {
        if (mode === 'real' && Math.abs(s.q - Math.round(s.q)) > 1e-9) check('실전인데 소수 주 매도', false, [D.d[i], s.q]);
        const v = s.q * D.px[s.k][i], net = v * (1 - fee - sec);
        if (Math.abs(net - s.net) > 1e-6 * Math.max(1, net)) check('매도 금액', false, [D.d[i], net, s.net]);
        cash += net; sh[s.k] -= s.q;
        const w = net * fxA(i); let base = 0;
        if (method === 'avg') { const P = pool[s.k] || { q: 0, c: 0 }; base = P.q > 0 ? P.c * Math.min(1, s.q / P.q) : 0; P.c -= base; P.q -= s.q; if (P.q <= 1e-12) { P.q = 0; P.c = 0; } pool[s.k] = P; }
        else { const Lq = lots[s.k] || []; let need = s.q; while (need > 1e-12 && Lq.length) { const z = Lq[0], tk = Math.min(need, z[0]); base += tk * z[1]; z[0] -= tk; need -= tk; if (z[0] <= 1e-12) Lq.shift(); } if (need > 1e-6) check('없는 주식 매도', false, D.d[i]); }
        const y = yr(i); gain[y] = (gain[y] || 0) + w - base; if (KRr && yrUS(i) != null && yrUS(i) !== y) NMOVED++;
      };
      r.s.filter(s => !s.tax && !s.bot).forEach(doSell);   /* 엔진 순서: 신호 매도 → 양도세(모자라면 보유 매도 → 납부) → 매수 → 바닥 분할매수(판 뒤 삼) → 분배금 */
      r.s.filter(s => s.tax).forEach(s => { doSell(s); nTaxSell++; });
      const pd = R.taxes.filter(T => T.paid === D.d[i] && T.tax > 0).reduce((s2, T) => s2 + T.tax / fx[i], 0);
      if (Math.abs(pd - r.tax) > 1e-6 * Math.max(1, pd)) check('세금 납부액 = 원화 세액 ÷ 그날 환율', false, [D.d[i], pd, r.tax]);
      if (pd > 0) nPaid++;
      const pay = Math.min(pd, Math.max(0, cash)); ext += pd - pay; cash -= pay;
      const doBuy = bx => {
        const pr = D.px[bx.k][i];
        if (mode === 'real') { if (Math.abs(bx.q - Math.round(bx.q)) > 1e-9) check('실전인데 소수 주 매수', false, [D.d[i], bx.q]); const sp = bx.q * pr * (1 + fee); if (Math.abs(sp - bx.spend) > 1e-6 * sp) check('매수 금액', false, D.d[i]); if (sp > cash + 1e-6) check('현금보다 많이 삼', false, [D.d[i], sp, cash]); cash -= sp; }
        else { if (Math.abs(bx.spend * (1 - fee) / pr - bx.q) > 1e-9 * Math.max(1, bx.q)) check('시뮬 매수 주수', false, D.d[i]); cash -= bx.spend; }
        sh[bx.k] += bx.q;
        if (method === 'avg') { const P = pool[bx.k] || { q: 0, c: 0 }; P.q += bx.q; P.c += bx.spend * fxA(i); pool[bx.k] = P; } else (lots[bx.k] = lots[bx.k] || []).push([bx.q, bx.spend * fxA(i) / bx.q]);
      };
      r.b.filter(bx => !bx.bot).forEach(doBuy);
      { const bp0 = (r.rb || []).reduce((t, x) => t + x.s.net, 0);   /* 시뮬 방식은 '남은 현금 = 0' 대입(바닥 분할매수 판 돈을 기다리는 날은 그 돈만 남김) */
        if (mode === 'sim' && r.b.some(bx => !bx.bot) && Math.abs(cash - bp0) < 1e-6 * Math.max(1, bp0)) cash = bp0; }
      r.b.filter(bx => bx.bot).forEach(doBuy);   /* 바닥 분할매수: 전 거래일에 판 돈으로 오늘 종가에 삼 → 그 뒤 오늘 단계의 SPY 를 팜(다음 거래일에 삼) */
      { let pend = 0;   /* 한 단계 금액 = 비율 × (그때 시장 밖 종목 평가금 + 남은 현금 − 다음 날 살 판 돈) — 이미 산 바닥 SOXL 은 빼고 (2026-12-01 03:49 사용자 결정) */
        r.s.filter(sx => sx.bot).forEach(sx => {
          const st = (r.bot || []).find(t => t.s === sx);
          if (o.bot && st) { const w0 = o.bot.tr * (sh[K.out] * D.px[K.out][i] + cash - pend); if (Math.abs(st.want - w0) > 1e-9 * Math.max(1, w0)) check('바닥 분할매수 한 단계 금액 = 비율 × (시장 밖 종목 + 남은 현금)', false, [D.d[i], st.want, w0]); else nBase++; }
          doSell(sx); pend += sx.net; }); }
      if (r.bp > 0 && r.cash < r.bp - 1e-6) check('바닥 분할매수 판 돈은 다음 거래일까지 현금으로 남음', false, [D.d[i], r.cash, r.bp]);
      /* 분배락 — 그날 아침 보유 × 분배금 × (1 − 15%) 센트 아래 버림 → 35거래일(실행기 달력) 뒤 · divLag 0 = 예전(그날 장 마감 뒤 바로 · 버림 없음) */
      let dc = 0; const exT = [];
      if (mode === 'real' && i > a) for (const k of SMB.ASSETS) { const dv = D.dv[k][i]; if (dv > 0 && sh0[k] > 0) {
        if (lag0) dc += sh0[k] * dv * 0.85;
        else { const amt = Math.floor(sh0[k] * dv * (1 - 0.15) * 100 + 1e-7) / 100; if (amt > 0) { const e = { k, q: sh0[k], amt, pay: addTdT(D.d[i], 35) }; dq.push(e); exT.push(e); } } } }
      cash += dc; dc += dcIn; divSum += dc; if (dc > 0) nDiv++;
      if (Math.abs(dc - r.div) > 1e-6 * Math.max(1, dc)) check('분배금', false, [D.d[i], dc, r.div]);
      { const ga = (r.dx || []).map(x => [x.k, x.q, x.amt, x.ex, x.pay, x.pi === -1 ? '-' : D.d[x.pi]]), wa = exT.map(x => { const j = D.d.findIndex(dd => dd >= x.pay); return [x.k, x.q, x.amt, D.d[i], x.pay, j < 0 ? '-' : D.d[j]]; });
        if (JSON.stringify(ga) !== JSON.stringify(wa)) check('분배락 기록(종목 · 주식 수 · 센트 버린 금액 · 들어올 날)', false, [D.d[i], ga, wa]); else nEx += exT.length; }
      if (Math.abs(cash - r.cash) > 1e-6 * Math.max(1, Math.abs(r.cash)) + 1e-6) { check('현금', false, [D.d[i], cash, r.cash]); cash = r.cash; }
      if (r.cash < -1e-6) check('현금 음수 없음', false, [D.d[i], r.cash]);
      for (const k of SMB.ASSETS) if (Math.abs(sh[k] - r.sh[k]) > 1e-9 * Math.max(1, sh[k])) { check('주식 수', false, [D.d[i], k, sh[k], r.sh[k]]); sh[k] = r.sh[k]; }
      let v = 0; for (const k of SMB.ASSETS) if (sh[k] > 0) v += sh[k] * D.px[k][i]; v += cash;
      wEq = Math.max(wEq, Math.abs(v - ext - r.eq) / Math.max(1, Math.abs(v)));
      if (mode === 'real' && r.tgt !== 'cash' && r.ease === 0 && r.b.some(bx => !bx.bot) && !r.bot && !r.rb && !(r.bp > 0) && r.cash - (lag0 ? r.div : 0) > D.px[r.tgt][i] * (1 + fee) + 1e-6) check('보유하기로 한 날은 1주 값보다 적은 현금만', false, [D.d[i], r.cash, D.px[r.tgt][i]]);
    }
    /* 화면의 '전량 매도 N번'(세금 아닌 매도가 있는 날 수) = 엔진 nSell · 그런 날은 신호 종목이 아니라 보유 전부를 팖 */
    const sellDays = R.rows.filter(r => r.s.some(s => !s.tax && !s.bot));
    if (sellDays.length !== R.nSell) check('매도한 날 수 = nSell', false, [sellDays.length, R.nSell]);
    for (const r of sellDays) for (const s of r.s.filter(s => !s.tax && !s.bot)) { const j = R.rows.indexOf(r), before = j > 0 ? R.rows[j - 1].sh[s.k] : 0; if (Math.abs(s.q - before) > 1e-9 * Math.max(1, before)) check('신호 매도 = 그 종목 전량', false, [D.d[r.i], s.k, s.q, before]); }
    /* 보유 구간 표 맞춤: 끝 평가금 − 원금 = 구간 손익 합 + 분배금 + 이자 − 낸 양도세 */
    { let pl = 0; R.periods.forEach(q => { pl += (q.open ? q.net + q.val : q.net) - q.spend; });
      const rs = R.final - o.capital - (pl + R.divs + R.intr - R.taxPaid); wPer = Math.max(wPer, Math.abs(rs) / Math.max(1, Math.abs(R.final)));
      const op = R.periods.filter(q => q.open).map(q => q.k).sort(), hd = SMB.ASSETS.filter(k => R.sh[k] > 0).sort();
      if (JSON.stringify(op) !== JSON.stringify(hd)) check('보유 중 구간 = 끝날 들고 있는 종목(종목마다 하나)', false, [D.d[a], op, hd]);
      for (const q of R.periods) if (!q.open && !(q.to >= q.from)) check('구간 끝 ≥ 시작', false, q); }
    for (const y in gain) wG = Math.max(wG, Math.abs(gain[y] - (R.gain[y] || 0)) / Math.max(1, Math.abs(gain[y])));
    for (const T of R.taxes) {
      const exp = Math.max(0, (gain[T.y] || 0) - SMB.DED) * SMB.RATE;
      if (Math.abs(exp - T.tax) > 1e-3) check('세액 = 22% × (손익 − 250만 원)', false, [T.y, exp, T.tax]);
      if (T.paid && T.paid !== '-') { if (T.paid < (T.y + 1) + '-05-01') check('5/1 전 납부 없음', false, T); const pi = D.d.indexOf(T.paid); if (pi > a && D.d[pi - 1] >= (T.y + 1) + '-05-01') check('5/1(휴장이면 다음 거래일)에 납부', false, T); }
    }
    const ly = yr(b); let unreal = 0, hv = 0;
    for (const k of SMB.ASSETS) if (sh[k] > 0) { const v = sh[k] * D.px[k][b]; hv += v; const bs = method === 'avg' ? (pool[k] ? pool[k].c : 0) : (lots[k] || []).reduce((s2, z) => s2 + z[0] * z[1], 0); unreal += v * (1 - fee - sec) * fxA(b) - bs; }
    const unp = R.taxes.filter(T => T.paid == null && T.y !== ly && T.tax > 0).reduce((s2, T) => s2 + T.tax, 0);
    const pendT = dq.reduce((s2, x) => s2 + x.amt, 0);   /* 끝날까지 안 들어온 분배금 — 평가금 밖 · 전부 팔면엔 더함 */
    if (Math.abs(pendT - R.divPend) > 1e-9) check('끝날 안 들어온 분배금(divPend)', false, [pendT, R.divPend]); else if (pendT > 0) nPend++;
    const liq = cash + hv * (1 - fee - sec) - R.taxExt - (unp + Math.max(0, (gain[ly] || 0) + unreal - SMB.DED) * SMB.RATE) / fx[b] + pendT;
    wLiq = Math.max(wLiq, Math.abs(liq - R.liq) / Math.max(1, Math.abs(R.liq)));
    wDiv = Math.max(wDiv, Math.abs(divSum - R.divs) / Math.max(1, R.divs)); wInt = Math.max(wInt, Math.abs(intSum - R.intr) / Math.max(1, R.intr));
    const due = R.taxes.filter(T => T.paid == null && T.tax > 0).reduce((s2, T) => s2 + T.tax / fx[b], 0);
    if (Math.abs(due - R.taxDue) > 1e-6 * Math.max(1, due)) check('미납 양도세', false, [due, R.taxDue]);
  }
  check(tag + '실전·세금: 연도별 원화 손익 (' + runs + '번)', wG < 1e-12, wG);
  check(tag + '실전·세금: 끝날 정리 값', wLiq < 1e-9, wLiq);
  check(tag + '보유 구간 손익 합 + 분배금 + 이자 − 양도세 = 끝 평가금 − 원금', wPer < 1e-9, wPer);
  check(tag + '실전·세금: 분배금 합', wDiv < 1e-9, wDiv);
  check(tag + '실전·세금: 이자 합', wInt < 1e-8, wInt);
  check(tag + '실전·세금: 날마다 평가금', wEq < 1e-9, wEq);
  check(tag + '검산이 실제로 세금 납부·세금 내려 판 날·분배금을 지나감', nPaid > 20 && nTaxSell > 3 && nDiv > 20, [nPaid, nTaxSell, nDiv]);
  check(tag + '분배락 기록이 따로 셈(35거래일 뒤 · 센트 버림)과 같음 · 끝날 안 들어온 분배금을 지나감 (' + nEx + '건 · 끝날 미지급 ' + nPend + '번)', nEx > 50 && nPend > 0, [nEx, nPend]);
  if (XB) check(tag + '한 단계 금액 = 비율 × (시장 밖 종목 평가금 + 남은 현금 − 다음 날 살 판 돈) — 이미 산 바닥 SOXL 은 기준에서 뺌 (' + nBase + '단계)', nBase > 50, nBase);
  return runs;
  };
  const runs = recheck(D, fx, FULL ? 1200 : 250, t => {
    const p = {}; for (const k in SMB.OPTS) p[k] = rnd() < 0.6 ? SMB.PRESET[k] : pick(SMB.OPTS[k])[0];
    for (const k of ['sig', 'ul', 'out', 'bga']) if (['sqqq', 'soxl', 'soxx', 'tecl', 'xlk', 'rom', 'ivv', 'voo', 'usd'].indexOf(p[k]) >= 0) p[k] = SMB.PRESET[k];   /* TQQQ 쪽 실제 일봉 자료(D)에 없는 종목 */
    if (t % 4 === 0) Object.assign(p, SMB.PRESET);
    return p;
  }, '');
  const sIdx = i => i + (D.d[i] < '2024-05-28' ? 2 : 1);

  /* ── ④ 도우미 ── */
  {   /* 라이브러리 'TQQQ SMA 200'(2026-11-29 전 이름 'SMA 200') (src/stratsim/30-library.js) = 이 화면 기본값(실전 — 자동매매 프로그램 고정 규칙) + 거래 비용 0.25% · 양도세 22% · 원천징수 15%
         (2026-11-28 사용자 결정 — 예전엔 SMB.PRESET(현금·4%·완충 0·15일 · 이 화면 기본값의 바탕)과 같았음. SMB.PRESET 은 예전 값 그대로 — 저장값 옮기기가 씀)
       · 선택지 = 시뮬레이터 편집 창(SS_PSMA) — 시뮬레이터에만 있는 세금 손잡이(tax · wht)는 이 엔진에선 run 의 tax · divTax 로 */
    const lib = fs.readFileSync(path.join(ROOT, 'src', 'stratsim', '30-library.js'), 'utf8'), i0 = lib.indexOf("name: 'TQQQ SMA 200'"), m = i0 < 0 ? null : /preset:\s*\{\s*type:\s*'sma',\s*params:\s*(\{[^}]*\})/.exec(lib.slice(i0, i0 + 4000));
    const lp = m ? new Function('return ' + m[1])() : null;
    /* 비용 = 이 화면 기본 수수료(DEF_FEE — 2026-12-04 사용자 결정 0.1% · 예전 0.25%) */
    const dfm = /\bDEF_FEE = ([0-9.]+)/.exec(src), DEF_FEE = dfm ? +dfm[1] : NaN;
    check('관리자 SMA 백테스트 화면 기본 수수료 = 0.1% (2026-12-04 수수료 기본값 통일)', DEF_FEE === 0.1, dfm && dfm[0]);
    const want = Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8', cost: String(DEF_FEE), tax: '22', wht: '15' });
    const sj = o => JSON.stringify(Object.keys(o).sort().map(k => [k, o[k]]));
    check('라이브러리 SMA 200 = 이 화면 기본값(실전) + 비용(이 화면 기본 수수료 0.1%) · 양도세 22% · 원천징수 15%', !!lp && sj(lp) === sj(want), [lp, want]);
    const bi = src.indexOf('function base(mode) {'), bs = bi < 0 ? '' : src.slice(bi, bi + 1500);
    const dv = k => { const r = new RegExp('\\b' + k + " = '([^']*)'").exec(src); return r ? r[1] : null; };
    check('이 화면 기본값(실전) 손잡이 = 라이브러리 SMA 200 (팔았을 때 · 이자 · 나눠 사기 · 팔 때 완충)', bi > 0 && /SMB\.PRESET/.test(bs) && dv('DEF_OUT') === 'spy' && dv('DEF_CR') === '0' && dv('DEF_DAYS') === '5' && dv('DEF_XB') === '0.8', [dv('DEF_OUT'), dv('DEF_CR'), dv('DEF_DAYS'), dv('DEF_XB')]);
    const sp = {}; (M.SS_PSMA || []).forEach(q => { sp[q.k] = (q.opts || []).map(o => String(o[0])); });
    const same = Object.keys(SMB.OPTS).every(k => sp[k] && JSON.stringify(sp[k]) === JSON.stringify(SMB.OPTS[k].map(o => String(o[0]))));
    const TAXK = ['tax', 'wht'];
    check('선택지 = 시뮬레이터 편집 창 (세금 손잡이 tax · wht 는 시뮬레이터에만)', Object.keys(sp).length > 0 && same && Object.keys(sp).every(k => SMB.OPTS[k] || TAXK.includes(k)) && TAXK.every(k => sp[k]), Object.keys(sp));
  }
  check('clean: 선택지 밖 → 프리셋', SMB.clean({ win: '123', sig: 'xx', bg: '0', cr: '20' }).win === '200' && SMB.clean({ sig: 'xx' }).sig === 'qqq' && SMB.clean({ bg: '0' }).bg === '0' && SMB.clean({ cr: '20' }).cr === '20');
  {
    const a = SMB.firstValid(D, SMB.PRESET), b = N - 1, o = { capital: 100000, mode: 'real', fee: 0.0025, sec: 0.0000206, divTax: 0.15, intTax: 0.154, tax: { fx: i => fx[i], method: 'fifo' } };
    const R = SMB.run(D, SMB.PRESET, Object.assign({ from: a, to: b }, o)), st = SMB.stats(R), days = SMB.dnum(D.d[b]) - SMB.dnum(D.d[a]);
    check('stats: 연평균 식', Math.abs(st.cagr - (Math.pow(R.final / 100000, 365.25 / days) - 1)) < 1e-15 && st.days === days);
    let pk = -Infinity, m = 0; R.eq.forEach(v => { pk = Math.max(pk, v); m = Math.min(m, v / pk - 1); });
    check('stats: 최대 낙폭 식', st.mdd === m);
    /* 그냥 보유(실전): 분배금(15% 뗀 뒤)을 전략 계좌와 같은 날(분배락 35거래일 뒤 — 실행기 달력) 종가로 다시 삼 — 세전은 수수료 없이, 세후는 다시 살 때 수수료 · 취득가에 더함(그날 결제일 환율)
       · 끝날까지 안 들어온 것: 세전 평가금엔 없음 · 세후(끝날 팔고 받을 돈)엔 더함 · divLag 0 = 예전(분배락일 종가) */
    const bhT = (bA, bB, lag0) => {
      const P = D.px.tqqq, f0 = fx[Math.min(N - 1, sIdx(bA))], f1 = fx[Math.min(N - 1, sIdx(bB))], Q = [];
      let qg = 100000 / P[bA], qn = 100000 / 1.0025 / P[bA], basis = 100000 * f0, nEv = 0, pend = 0;
      for (let i = bA + 1; i <= bB; i++) {
        const dv = D.dv.tqqq[i];
        if (lag0) { if (dv > 0) { nEv++; const c = qn * dv * 0.85; qn += c / (P[i] * 1.0025); basis += c * fx[Math.min(N - 1, sIdx(i))]; qg *= 1 + dv * 0.85 / P[i]; } continue; }
        if (dv > 0) { nEv++; Q.push({ pay: addTdT(D.d[i], 35), c: qg * dv * 0.85, cn: qn * dv * 0.85 }); }
        for (let j = 0; j < Q.length; j++) if (Q[j].pay <= D.d[i]) { const x = Q[j]; qg += x.c / P[i]; qn += x.cn / (P[i] * 1.0025); basis += x.cn * fx[Math.min(N - 1, sIdx(i))]; Q.splice(j--, 1); }
      }
      Q.forEach(x => { pend += x.cn; });
      const pr = qn * P[bB] * (1 - 0.0025 - 0.0000206), tx = 0.22 * Math.max(0, pr * f1 - basis - 2500000) / fx[bB];
      return { fin: qg * P[bB], net: pr - tx + pend, nEv, pend, up: qg * P[bB] > 100000 * P[bB] / P[bA] };
    };
    const h = SMB.bh(D, 'tqqq', a, b, 100000, o), P = D.px.tqqq, p0 = P[a], p1 = P[b], hT = bhT(a, b, false);
    check('bh(실전): 분배금을 35거래일 뒤 종가로 다시 사기 · 세후 = 수수료·SEC·양도세 뺀 값', hT.nEv > 5 && Math.abs(h.fin / hT.fin - 1) < 1e-12 && Math.abs(h.netFin / hT.net - 1) < 1e-12 && hT.up, [hT.nEv, h.fin, hT.fin, h.netFin, hT.net]);
    { /* 끝날 직전 분배락(아직 안 들어옴) · 예전 방식(divLag 0) */
      const exs = []; for (let i = a + 400; i < b - 60; i++) if (D.dv.tqqq[i] > 0) exs.push(i);
      let nOk = 0, nP = 0;
      for (const e of exs.slice(0, 12)) for (const bb of [e + 3, e + 34, e + 40]) {
        const h2 = SMB.bh(D, 'tqqq', a, bb, 100000, o), t2 = bhT(a, bb, false), h3 = SMB.bh(D, 'tqqq', a, bb, 100000, Object.assign({ divLag: 0 }, o)), t3 = bhT(a, bb, true);
        if (Math.abs(h2.fin / t2.fin - 1) < 1e-12 && Math.abs(h2.netFin / t2.net - 1) < 1e-12 && Math.abs(h2.pend - t2.pend) < 1e-9 && Math.abs(h3.fin / t3.fin - 1) < 1e-12 && Math.abs(h3.netFin / t3.net - 1) < 1e-12) nOk++;
        else check('bh 끝날 직전 분배락', false, [D.d[e], D.d[bb], h2.fin, t2.fin, h2.netFin, t2.net, h2.pend, t2.pend, h3.netFin, t3.net]);
        if (t2.pend > 0) nP++;
      }
      check('bh: 끝날까지 안 들어온 분배금(세전 밖 · 세후 더함) · 예전 방식(divLag 0) 그대로 (' + nOk + '번 · 미지급 ' + nP + '번)', nOk === 36 && nP >= 12, [nOk, nP]);
    }
    const hs = SMB.bh(D, 'tqqq', a, b, 100000, Object.assign({}, o, { mode: 'sim', tax: null }));
    check('bh(시뮬 방식): 분배금 없이 가격 비율', Math.abs(hs.fin - 100000 * p1 / p0) < 1e-6 && Math.abs(hs.netFin - 100000 * 0.9975 / p0 * p1 * 0.9975) < 1e-6);
    const one = SMB.one(D, SMB.PRESET, o, a, b);
    check('one = run + stats + bh', one.cagr === st.cagr && one.mdd === st.mdd && one.liq === st.cagrLiq && one.bh === h.cagr && one.bhN === h.net && one.d === D.d[a], one);
    const pl = SMB.plan(D, a, b, 20), months = new Set(pl.first.map(s => D.d[s].slice(0, 7)));
    check('plan: 매월 첫 거래일 · 끝 20거래일 전까지 · 빠짐·겹침 없음', pl.first.every(s => s === a || D.d[s - 1].slice(0, 7) !== D.d[s].slice(0, 7)) && months.size === pl.first.length &&
      pl.n === b - 20 - a + 1 && new Set(pl.first.concat(pl.rest)).size === pl.n && Math.max(...pl.first, ...pl.rest) === b - 20);
    check('plan: 매월 표본만', SMB.plan(D, a, b, 20, true).rest.length === 0);
    /* 세금 없음 · 수수료 0 이면 끝날 정리 = 평가금 */
    const R0 = SMB.run(D, SMB.PRESET, { from: a, to: b, capital: 100000, mode: 'real', fee: 0, sec: 0, divTax: 0.15, intTax: 0, tax: null });
    check('세금·수수료 없으면 정리 값 = 평가금', Math.abs(R0.liq - R0.final) < 1e-6 && R0.taxPaid === 0 && R0.taxDue === 0);
  }
  /* ── ⑤ 실전이 시뮬레이터와 같은 날 사고파는지 · 하루 늦게(lag) · RSI 상장 전 0 ── */
  {   /* RSI: 앞쪽 0 은 건너뜀 → 0 을 붙인 계열의 RSI = 원래 계열의 RSI 를 그만큼 민 것 (시뮬레이터 자료처럼 0 이 없으면 예전 식과 같음) */
    const v = Dsim.px.qqq.slice(0, 400), z = [0, 0, 0].concat(v), r0 = SMB.rsi(v, 14), rz = SMB.rsi(z, 14);
    check('RSI: 상장 전 0 을 오름으로 세지 않음', rz.slice(0, 17).every(x => x == null) && r0.every((x, i) => x === rz[i + 3]));
    const t = D.px.tqqq, s0 = t.findIndex(x => x > 0), rt = SMB.rsi(t, 30);
    check('RSI: 실제 TQQQ 는 상장 뒤 30일째부터', rt[s0 + 29] == null && rt[s0 + 30] != null, [D.d[s0]]);
  }
  {   /* 실전(1주 단위 · 분배금 · 잔돈 다시 사기 · 양도세 1주 올림) vs 시뮬 방식 — 같은 자료로 날마다 신호·목표·나눠 사기 남은 횟수 · 시뮬레이터가 산 날(sb) · 판 날(ss) 이 같아야 함
         · 원금: 아주 작음($150 · 1주도 못 사는 회차가 생김) ~ 아주 큼 · 수수료 0 ~ 0.25% · lag 0/1 · 결제 대기 2일 이상을 자주
         · 양도세를 넣는 경우는 분배금을 뺀 자료(D0)로 — 분배금만큼 실전 현금이 많아 '세금 낼 현금이 모자란가'가 달라지는 것은 금액 차이라서 */
    simDates = (D, fx, NT, PRE, gen, tag) => {
    const N = D.d.length, D0 = Object.assign({}, D, { dv: null, _ind: D._ind });
    let nT = 0, nTop = 0, nSet = 0, nTax = 0, nSmall = 0, nNoBuy = 0;
    const cases = [[Object.assign({}, PRE, { settle: '3' }), 0, 1e10, 0, false, true], [Object.assign({}, PRE, { settle: '5' }), 0, 1e10, 0, false, true], [Object.assign({}, PRE), 1, 1e10, 0, false, true]];
    for (let t = 0; t < NT; t++) {
      const p = gen(t);
      cases.push([p, rnd() < 0.5 ? 1 : 0, pick([150, 3000, 1e5, 1e7, 1e10]), pick([0, 0.001, 0.0025]), rnd() < 0.35, false]);
    }
    for (const [p, lag, cap, fee, withTax, full] of cases) {
      const DD = withTax ? D0 : D, fv = SMB.firstValid(DD, p, lag); if (fv < 0 || fv > N - 120) continue;
      const a = full ? fv : fv + Math.floor(rnd() * (N - fv - 100)), b = full ? N - 1 : Math.min(N - 1, a + 60 + Math.floor(rnd() * 4000));
      const base = { from: a, to: b, capital: cap, fee, sec: 0, intTax: 0, tax: withTax ? { fx: i => fx[i], method: pick(['fifo', 'avg']) } : null, rows: true, lag };
      const Rs = SMB.run(DD, p, Object.assign({ mode: 'sim' }, base)), Rr = SMB.run(DD, p, Object.assign({ mode: 'real', divTax: 0.15, sec: 0.0000206 }, base));
      nT++; if (+p.settle >= 2) nSet++; if (withTax) nTax++; if (cap <= 3000) nSmall++;
      for (let j = 0; j < Rs.rows.length; j++) {
        const x = Rs.rows[j], y = Rr.rows[j];
        if (y.b.some(q => q.top)) nTop++;
        if (j && y.sb && !y.b.length) nNoBuy++;
        if (j && !withTax && (x.sb !== x.b.length > 0 || x.ss !== x.s.length > 0)) { check(tag + '시뮬 방식: 산 날·판 날 표시 = 실제 매매', false, [D.d[x.i], p]); break; }
        if (j && (x.st !== y.st || x.tgt !== y.tgt || x.ease !== y.ease || x.bg !== y.bg || !!x.sb !== !!y.sb || !!x.ss !== !!y.ss)) {
          check(tag + '실전 = 시뮬 방식과 같은 날 사고팖', false, [D.d[x.i], lag, cap, fee, withTax, p, [x.st, y.st, x.tgt, y.tgt, x.ease, y.ease, x.sb, y.sb, x.ss, y.ss]]); break;
        }
        if (y.b.some(q => q.top) && (y.sb || SMB.ASSETS.some(k => k !== y.tgt && y.sh[k] > 0))) { check(tag + '잔돈 매수는 목표 종목만 들고 있을 때 · 결정한 매수와 같은 날 아님', false, [D.d[y.i], p]); break; }
      }
    }
    check(tag + '실전 = 시뮬 방식 날짜 (' + nT + '번 · 결제 대기 2일 이상 ' + nSet + ' · 양도세 ' + nTax + ' · 작은 원금 ' + nSmall + ' · 잔돈 매수 ' + nTop + '일 · 1주도 못 산 회차 ' + nNoBuy + '일)',
      nT > 100 && nSet > 30 && nTax > 30 && nSmall > 30 && nTop > 100 && nNoBuy > 10, [nT, nSet, nTax, nSmall, nTop, nNoBuy]);
    };
    simDates(D, fx, FULL ? 800 : 200, SMB.PRESET, t => {
      const p = {}; for (const k in SMB.OPTS) p[k] = rnd() < 0.5 ? SMB.PRESET[k] : pick(SMB.OPTS[k])[0];
      for (const k of ['sig', 'ul', 'out', 'bga']) if (['sqqq', 'soxl', 'soxx', 'tecl', 'xlk', 'rom', 'ivv', 'voo', 'usd'].indexOf(p[k]) >= 0) p[k] = SMB.PRESET[k];   /* TQQQ 쪽 실제 일봉 자료(D)에 없는 종목 */
      if (t % 3 === 0) p.settle = pick(['2', '3', '4', '5']);
      return p;
    }, '');
    /* 검토에서 나온 두 경우 그대로 */
    { const p = { sig: 'tqqq', win: '110', ul: 'qld', eb: '10', xb: '8', cb: '3', cs: '2', settle: '2', ohw: '4', oh: '45', coolw: '2', cool: '65', out: 'qqq', cr: '7.5', din: '11', dout: '126', bga: 'spy', bg: '50', bgw: '130' };
      const a = D.d.indexOf('2015-02-02'), o = { from: a, to: N - 1, capital: 1e5, fee: 0.0025, sec: 0.0000206, divTax: 0.15, intTax: 0, tax: { fx: i => fx[i], method: 'fifo' }, rows: true };
      /* 2017년 양도세 낸 날(2026-10-22 전: 2018-05-31 · 지금: 납부일 5/1 → 2018-05-01) 다음 거래일에 QLD 매도 */
      const R = SMB.run(D, p, Object.assign({ mode: 'real' }, o)), T17 = R.taxes.find(T => T.y === 2017), i = T17 ? D.d.indexOf(T17.paid) : -1, r = R.rows.find(x => x.i === i + 1);
      check('세금 낸 날 남은 잔돈이 나눠 사기·매도를 막지 않음(' + (r ? D.d[r.i] : '?') + ' QLD 매도)', a > 0 && i > 0 && T17.paid === '2018-05-01' && r && r.s.some(s => s.k === 'qld' && !s.tax), r && r.s); }
    { const p = { sig: 'qqq', win: '220', ul: 'qld', eb: '1.5', xb: '15', cs: '10', settle: '0', ohw: '15', oh: '50', coolw: '17', cool: '75', out: 'spxl', cr: '1', din: '63', dout: '10', bga: 'qld', bg: '15', bgw: '40' };
      const a = D.d.indexOf('2023-06-26'), o = { from: a, to: N - 1, capital: 150, fee: 0, intTax: 0, tax: null, rows: true, lag: 1 };
      const Rs = SMB.run(D, p, Object.assign({ mode: 'sim' }, o)), Rr = SMB.run(D, p, Object.assign({ mode: 'real', divTax: 0.15 }, o));
      const bad2 = Rr.rows.filter((y, j) => y.b.some(q => q.top) && Rs.rows[j].ease !== y.ease);
      check('아무것도 못 든 채 목표가 바뀌면 잔돈 매수가 아니라 나눠 사기로', a > 0 && Rr.rows.every((y, j) => y.ease === Rs.rows[j].ease && !!y.sb === !!Rs.rows[j].sb) && !bad2.length); }
  }
  {   /* 하루 늦게(lag 1) = 신호 종목을 하루 민 계열로 같은 날 판단(lag 0) — 시뮬레이터 자료의 빈 칸(SQQQ)에 '하루 민 QQQ'(첫날 0)를 넣어 비교 */
    const Dz = { d: Dsim.d, px: Object.assign({}, Dsim.px), dv: null, kind: 'sim' };
    Dz.px.sqqq = Dsim.px.qqq.map((v, i) => (i ? Dsim.px.qqq[i - 1] : 0));
    let nL = 0, wL = 0;
    for (let t = 0; t < (FULL ? 400 : 120); t++) {
      const p = {}; for (const k in SMB.OPTS) p[k] = rnd() < 0.5 ? SMB.PRESET[k] : pick(SMB.OPTS[k])[0];
      for (const k of ['ul', 'out']) if (p[k] === 'sqqq') p[k] = SMB.PRESET[k];
      const p1 = Object.assign({}, p, { sig: 'qqq', bga: 'qqq' }), p0 = Object.assign({}, p, { sig: 'sqqq', bga: 'sqqq' });
      const fv = Math.max(SMB.firstValid(Dz, p1, 1), SMB.firstValid(Dz, p0, 0)); if (fv < 0) continue;
      const a = fv + Math.floor(rnd() * (Dz.d.length - fv - 300)), b = Math.min(Dz.d.length - 1, a + 20 + Math.floor(rnd() * 8000));
      const R1 = SMB.run(Dz, p1, { from: a, to: b, capital: 1e5, mode: 'sim', lag: 1 }), R0 = SMB.run(Dz, p0, { from: a, to: b, capital: 1e5, mode: 'sim', lag: 0 });
      nL++; wL = Math.max(wL, Math.abs(R1.final - R0.final) / R0.final); if (R1.nSell !== R0.nSell) check('하루 늦게: 매도 횟수', false, [Dz.d[a], Dz.d[b], p]);
    }
    check('하루 늦게 = 하루 민 신호로 같은 날 (' + nL + '번 · 끝 금액 차이 0)', nL > 60 && wL === 0, wL);
    const f0 = SMB.firstValid(D, SMB.PRESET), f1 = SMB.firstValid(D, SMB.PRESET, 1);
    check('하루 늦게: 첫 시작 가능일 = 하루 뒤', f1 === f0 + 1, [D.d[f0], D.d[f1]]);
  }
  /* ── ⑥ SOXL 자료 — 관리자 'SOXL SMA 160 백테스트'(/soxl-sma160/ · src/index.html SXCFG · 2026-11-05 이름 SOXL SMA 200 → 160 · 기본값 = 탐색 후보 C) ──
       · 화면 설정(SXCFG)을 원본에서 그대로 꺼내 씀 → 종목·기본값을 바꾸면 여기서도 그대로 검사
       · 자료(SOXL·SOXX·SPY·QQQ 실제 일봉) · 기본값 첫 시작 가능일 · SOXL·SOXX 를 더해도 TQQQ 쪽 결과 그대로 · 실전·세금 독립 검산(②) · 실전 = 시뮬 방식 날짜(⑤) */
  const ia = src.indexOf('var SXCFG = '), SX = ia < 0 ? null : new Function('return ' + src.slice(ia + 12, src.indexOf('};', ia) + 1))();
  /* 'SOXL SMA 160' 손잡이 (사용자 결정 2026-11-05 — 탐색 후보 C) — 여기 따로 적어 원본(SXCFG.def · 라이브러리 #45)과 대조 */
  const C160 = { sig: 'soxl', win: '160', ul: 'soxl', eb: '5', xb: '0.8', cb: '5', cs: '5', settle: '1', ohw: '14', oh: '75', coolw: '7', cool: '60', out: 'spy', cr: '0', din: '10', dout: '0', bga: 'soxl', bgw: '250', bg: '75' };
  const sortJ = o => JSON.stringify(Object.keys(o).sort().map(k => [k, o[k]]));
  check('SXCFG 를 원본에서 꺼냄 (종목 · 기본값 = SOXL SMA 160 · 저장 판 2 · 이름)', !!SX && SX.id === 'sx' && sortJ(SX.def) === sortJ(C160) && SX.pv === 2 && SX.nm === 'SOXL SMA 160' && SX.page === 'page-soxl160' &&
    SX.csv === 'soxl-sma160-backtest' && JSON.stringify(SX.modes) === '["real","pre","sim"]' && /^SOXL SMA 160 백테스트 /.test(SX.title), SX);
  {   /* 투자전략 시뮬레이터 라이브러리 'SOXL SMA 160' 프리셋 = 이 화면 기본값 (손잡이 전부 · 비용만 시뮬레이터 0.02%) · 시뮬레이터 선택지 안의 값 */
    const vm = require('vm'), lc = { console, Math, Date, JSON, Number, String, Array, Object, Boolean, RegExp, Error, Map, Set, parseFloat, parseInt, isFinite, Infinity, NaN,
      document: { getElementById() { return null; }, addEventListener() {}, querySelector() { return null; }, querySelectorAll() { return []; } }, window: { addEventListener() {} } };
    vm.createContext(lc); vm.runInContext(fs.readFileSync(path.join(ROOT, 'src', 'stratsim', '30-library.js'), 'utf8') + ';globalThis.__L = SS_LIBRARY;', lc);
    const L = lc.__L.filter(e => e.name === 'SOXL SMA 160'), pr = L[0] && L[0].preset, pp = pr ? Object.assign({}, pr.params) : {};
    const cost = pp.cost, tx2 = pp.tax, wh2 = pp.wht; delete pp.cost; delete pp.tax; delete pp.wht;
    const pe = Object.assign({}, pr ? pr.params : {}); delete pe.tax; delete pe.wht;
    check("라이브러리 'SOXL SMA 160' 프리셋 = SOXL 화면 기본값 (손잡이 전부 · 비용 0.1%(2026-12-04 · 예전 0.25%) · 양도세 22% · 원천징수 15% — 2026-11-28 · 번호 하나뿐 · 선택지 안)", L.length === 1 && pr.type === 'sma' && cost === '0.1' && tx2 === '22' && wh2 === '15' && sortJ(pp) === sortJ(C160) &&
      lc.__L.filter(e => e.n === L[0].n).length === 1 && sortJ(SMB.clean(pe)) === sortJ(Object.assign({}, SMB.PRESET, pe)), [L.length, pr]);
  }
  if (SX) {
    const PX = Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8' }, SX.def), TKX = SX.tk;
    /* 시장 밖 종목 자료 = IVV (2026-12-01 사용자 요청 — 자동매매와 같은 종목 · SXCFG.src: 엔진 열쇠 'spy' 자리에 IVV 일봉 · 화면 getData 와 같은 이름 규칙) */
    const srcX = k => (SX.src && SX.src[k]) || k.toUpperCase();
    check("SOXL 화면 시장 밖 자료 = IVV (SXCFG.src = { spy: 'IVV' } · 다른 종목은 이름 그대로 · IVV 일봉 있음)", JSON.stringify(SX.src) === '{"spy":"IVV"}' && srcX('spy') === 'IVV' && srcX('soxl') === 'SOXL' && !!J.series.IVV && J.series.IVV.c.length > 5000, SX.src);
    check('SOXL 화면 종목은 모두 엔진이 받는 값 · 실제 일봉 있음', ['sig', 'ul', 'out', 'bga'].every(k => TKX[k].every(v => SMB.XOPTS[k].some(o => o[0] === v) && (v === 'cash' || SX.real.indexOf(v) >= 0 && J.series[srcX(v)]))), TKX);
    check('clean: SOXL·SOXX 받음 · 빈 칸은 base · 시뮬레이터 선택지(OPTS)에도 있음(2026-11-05)', SMB.clean({ ul: 'soxl', sig: 'soxx' }).ul === 'soxl' && SMB.clean({}, PX).bga === 'soxl' && SMB.clean({ ul: 'xx' }, PX).ul === 'soxl' &&
      SMB.clean({ ul: 'xx' }).ul === 'tqqq' && SMB.OPTS.ul.some(o => o[0] === 'soxl') && SMB.XOPTS === SMB.OPTS);
    const XS = {}; for (const k of SX.real) XS[k] = MBT.fromCagr(J.series[srcX(k)]);
    const DX = SMB.fromSeries(XS), NX = DX.d.length, fxX = MBT.fxFor(DX.d, Fx);
    {   /* 엔진 'spy' 칸 = IVV 종가·분배금 (SPY 가 아님) */
      const iv = MBT.fromCagr(J.series.IVV), sp = MBT.fromCagr(J.series.SPY), at = d => { const i = DX.d.indexOf(d); return i < 0 ? null : DX.px.spy[i]; };
      const ds = ['2011-03-07', '2020-03-23', DX.d[NX - 1]], okI = ds.every(d => at(d) === iv.c[iv.d.indexOf(d)] && at(d) !== sp.c[sp.d.indexOf(d)]);
      check("SOXL 자료 'spy' 칸 = IVV 종가 (SPY 종가와 다름)", okI, ds.map(d => [d, at(d), iv.c[iv.d.indexOf(d)], sp.c[sp.d.indexOf(d)]]));
    }
    check('SOXL 자료: 상장 뒤 빠진 날 0 · 달력 밖 날 0', DX.gaps.length === 0 && DX.extra.length === 0, [DX.gaps.slice(0, 5), DX.extra.slice(0, 5)]);
    check('SOXL 자료: 끝 = 모든 종목의 가장 이른 끝 · TQQQ 쪽 종목 0', DX.d[NX - 1] === Object.values(DX.ends).sort()[0] && ['tqqq', 'qld', 'sso', 'spxl', 'sqqq'].every(k => DX.px[k].every(v => v === 0)), DX.ends);
    {
      const fv = SMB.firstValid(DX, PX), s160 = SMB.sma(DX.px.soxl, 160), b250 = SMB.sma(DX.px.soxl, 250), r14 = SMB.rsi(DX.px.soxl, 14), r7 = SMB.rsi(DX.px.soxl, 7);
      let e = -1; for (let i = 0; i < NX; i++) if (s160[i] != null && b250[i] != null && r14[i] != null && r7[i] != null && DX.px.soxl[i] > 0 && DX.px.spy[i] > 0) { e = i; break; }
      const lst = DX.px.soxl.findIndex(v => v > 0);
      check('SOXL 기본값 첫 시작 가능일 = 지표가 모두 나온 첫날 (2011-03-07 = SOXL 상장 2010-03-11 부터 250번째 거래일 — 설명서 글과 같음)', fv === e && DX.d[fv] === '2011-03-07' && DX.d[lst] === '2010-03-11' && fv - lst === 249 &&
        SMB.knobs(PX).bga === 'soxl' && SMB.knobs(PX).sig === 'soxl' && SMB.knobs(PX).bgw === 250, [DX.d[fv], DX.d[e], fv - lst]);
      /* 설명서 글(#g-soxl160)의 첫날 = 엔진 첫날 */
      check('SOXL 설명서 첫날 = 2011년 3월 7일', src.indexOf('모든 지표가 처음 갖춰지는 2011년 3월 7일부터') > 0 && src.indexOf('SOXL 상장 2010년 3월 11일부터 250번째 거래일') > 0);
    }
    {   /* 자료에 SOXL·SOXX 칸이 있어도(늘 0) TQQQ 쪽 결과 그대로 — 칸을 지운 자료와 끝 금액·날마다 평가금·정리 값·세금이 같음 */
      const strip = Q => { const px = Object.assign({}, Q.px), dv = Q.dv ? Object.assign({}, Q.dv) : null; for (const k of SMB.EXT) { delete px[k]; if (dv) delete dv[k]; } return { d: Q.d, px, dv }; };
      const Dn = strip(D), P0 = Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8' });
      let same = 0, tried = 0;
      for (const [pp, mode] of [[P0, 'real'], [SMB.PRESET, 'real'], [Object.assign({}, P0, { out: 'qld', bga: 'spy', settle: '3' }), 'real'], [P0, 'sim']]) {
        const a = SMB.firstValid(D, pp), o = { from: a, to: N - 1, capital: 1e5, mode, fee: 0.0025, sec: 0.0000206, divTax: 0.15, intTax: 0.154, tax: { fx: i => fx[i], method: 'fifo' }, rows: true };
        const R1 = SMB.run(D, pp, o), R2 = SMB.run(Dn, pp, o); tried++;
        if (R1.final === R2.final && R1.liq === R2.liq && R1.taxPaid === R2.taxPaid && R1.eq.every((v, i) => v === R2.eq[i]) && R1.nSell === R2.nSell) same++;
      }
      check('SOXL·SOXX·TECL·XLK 칸이 있어도 TQQQ 쪽 결과 그대로 (' + tried + '가지)', same === tried, [same, tried]);
      /* SOXL 설정도 자료에 다른 종목이 더 있어도 같은 날 같은 값 (TQQQ 쪽 실제 일봉을 함께 넣은 큰 자료와 비교 — 달력이 같은 기본값 첫날 ~) */
      const XA = Object.assign({}, X, XS), DA = SMB.fromSeries(XA), a1 = SMB.firstValid(DX, PX), a2 = DA.d.indexOf(DX.d[a1]);
      const fxA2 = MBT.fxFor(DA.d, Fx), oX = { capital: 1e5, mode: 'real', fee: 0.0025, sec: 0.0000206, divTax: 0.15, intTax: 0.154, rows: false };
      const RX = SMB.run(DX, PX, Object.assign({ from: a1, to: NX - 1, tax: { fx: i => fxX[i], method: 'fifo' } }, oX)), RA = SMB.run(DA, PX, Object.assign({ from: a2, to: DA.d.length - 1, tax: { fx: i => fxA2[i], method: 'fifo' } }, oX));
      check('SOXL 설정: 자료에 다른 종목을 더해도 같은 값', DX.d.slice(a1).join() === DA.d.slice(a2).join() && RX.final === RA.final && RX.eq.every((v, i) => v === RA.eq[i]) && RX.liq === RA.liq, [RX.final, RA.final]);
    }
    const genX = (mix, every) => t => {
      const p = {}; for (const k in SMB.OPTS) p[k] = rnd() < mix ? PX[k] : TKX[k] ? pick(TKX[k]) : pick(SMB.OPTS[k])[0];
      if (every === 4 && t % 4 === 0) Object.assign(p, PX);
      if (every === 3 && t % 3 === 0) p.settle = pick(['2', '3', '4', '5']);
      return p;
    };
    runsX = recheck(DX, fxX, FULL ? 1200 : 250, genX(0.6, 4), 'SOXL ');
    simDates(DX, fxX, FULL ? 800 : 200, PX, genX(0.5, 3), 'SOXL ');
    /* ── ⑧ 바닥 분할매수 덧붙이기 (SMBB · [SMA200-BOT] · 2026-12-01 — SOXL 화면 SXCFG.bot) ──
         · 끄면(o.bot 없음 · 단계 없음 · 시장 밖이 현금·사는 종목) SMB.run · SMB.one 과 모든 값이 같음 — 무작위 손잡이 × 기간 × 자료(시뮬레이터 · TQQQ 실제 · SOXL 실제) × 방식 × 세금 × 하루 늦게
         · 시뮬 방식 = '주 전략 계좌(SMB.run 날마다 수익률) + 따로 든 SOXL'로 따로 계산한 값 (단계마다 주 전략 계좌(시장 밖 종목 + 남은 현금) × 비율 · 수수료 두 번 · 다 사면 합침 · 사다 다시 다 팔면 같이 팜 · 버블이면 같이 팜)
         · 실전·세금 독립 검산(②)에 바닥 분할매수 거래(판 SPY · 산 SOXL)까지 — 현금·주식·양도세·분배금·보유 구간 손익
         · 규칙: 산 날은 시장 밖·버블 아님·선행 PER ≤ 상한·낙폭 ≤ 그 단계(그날 판단에 쓰는 날의 값) · 단계는 1부터 차례로 · 판 금액 = (시장 밖 종목 평가금 + 남은 현금 − 다음 날 살 판 돈) × 비율 이하(1주 단위 내림 · 이미 산 바닥 SOXL 은 기준에서 뺌)
           · 시장 밖인 동안 바닥 분할매수 몫은 신호 매도로 안 팜 · 목표가 바뀌면 합침/같이 팜 · 몫 ≤ 보유
         · 도우미: 낙폭(252거래일 고점 · 상장 전 null) · 선행 PER 이어 붙이기(섹터 기록 끝까지 + 그 뒤 사이트 계산 pe_ntm) · 그날 전까지 나온 값(10일 넘게 묵으면 null) */
    {
      check('SOXL 화면 바닥 분할매수 기본값 (켬 · SOXX 낙폭 34/38/43/49/55/63% — 2026-12-01 14:41 사용자 결정 · IVV+남은 현금 10% · 선행 PER 18)', !!SX.bot && SX.bot.on === true && SX.bot.lv === '34,38,43,49,55,63' && SX.bot.tr === '10' && SX.bot.pe === '18', SX.bot);
      /* 도우미 */
      const ref = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'semis', 'sox_fwd_ref.json'), 'utf8')), sq = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'semis', 'soxq_pe.json'), 'utf8'));
      const PR = SMBB.peRows(ref, sq), rEnd = ref.r[ref.r.length - 1][0], ci = sq.c.indexOf('pe_ntm');
      const want = ref.r.filter(x => x[1] > 0).map(x => [x[0], +x[1]]).concat(sq.r.filter(x => x[0] > rEnd && x[ci] > 0).map(x => [x[0], +x[ci]]));
      check('선행 PER 이어 붙이기: 섹터 기록 끝까지 그대로 + 그 뒤 사이트 계산 pe_ntm · 날짜 순 · 값 > 0', ci > 0 && PR.refEnd === rEnd && JSON.stringify(PR.rows) === JSON.stringify(want) &&
        PR.rows.every((x, i) => x[1] > 0 && (i === 0 || x[0] > PR.rows[i - 1][0])) && PR.end > rEnd && PR.rows[0][0] < '2002-02-01', [PR.refEnd, PR.end, PR.rows.length]);
      const Dt = { d: ['2026-01-02', '2026-01-05', '2026-01-06', '2026-01-20', '2026-01-21'] }, pa = SMBB.peArr(Dt, [['2026-01-05', 10], ['2026-01-06', 11], ['2026-01-20', 12]], 10);
      check('선행 PER: 그날 전까지 나온 값만(그날 값은 안 씀) · 10일 넘게 묵으면 없음', JSON.stringify(pa) === JSON.stringify([null, null, 10, null, 12]), pa);
      const ddX = SMBB.ddArr(DX, 'soxx', 252); let ddBad = 0;
      for (let t = 0; t < 400; t++) { const i = Math.floor(rnd() * NX), p0 = DX.px.soxx[i]; let h = 0; for (let j = Math.max(0, i - 251); j <= i; j++) h = Math.max(h, DX.px.soxx[j]); const e = p0 > 0 ? p0 / h - 1 : null; if (e !== ddX[i]) ddBad++; }
      check('낙폭 = 그날 종가 ÷ 그날까지 252거래일 최고 − 1 · 상장 전 null', ddBad === 0 && ddX[0] === null && ddX.some(v => v != null && v < -0.4), ddBad);
      /* a) 끄면 SMB 와 같음 */
      const sets = [[Dsim, null, 'sim'], [D, fx, 'real'], [DX, fxX, 'real']];
      let nSame = 0, nTry = 0, nOne = 0;
      for (let t = 0; t < (FULL ? 600 : 180); t++) {
        const [DD, ff, kind] = sets[t % 3], B0 = DD === DX ? PX : SMB.PRESET;
        const p = {}; for (const k in SMB.OPTS) p[k] = rnd() < 0.5 ? B0[k] : pick(SMB.OPTS[k])[0];
        for (const k of ['sig', 'ul', 'out', 'bga']) if (p[k] !== 'cash' && !(DD.px[p[k]] && DD.px[p[k]].some(v => v > 0))) p[k] = B0[k];
        if (t % 4 === 3) p.out = pick(['cash', p.ul]);
        const fv = SMB.firstValid(DD, p, 1); if (fv < 0 || fv > DD.d.length - 80) continue;
        const a = fv + Math.floor(rnd() * (DD.d.length - fv - 60)), b = Math.min(DD.d.length - 1, a + 20 + Math.floor(rnd() * 4000));
        const mode = kind === 'sim' ? 'sim' : rnd() < 0.8 ? 'real' : 'sim';
        const o = { from: a, to: b, capital: pick([3000, 1e5, 1e6]), mode, fee: pick([0, 0.001, 0.0025]), sec: 0.0000206, divTax: 0.15, intTax: pick([0, 0.154]), tax: ff && rnd() < 0.7 ? { fx: i => ff[i], method: pick(['fifo', 'avg']) } : null, rows: true, lag: rnd() < 0.3 ? 1 : 0 };
        const R1 = SMB.run(DD, p, o), o2 = Object.assign({}, o), off = t % 4;
        if (off === 1) o2.bot = null; else if (off === 2) o2.bot = { lv: [], tr: 0.1, cap: 99 };
        else if (off === 3) o2.bot = { lv: [-0.01, -0.5], tr: 0.2, cap: 1e9, dd: new Array(DD.d.length).fill(-0.9), pe: new Array(DD.d.length).fill(1) };   /* 시장 밖이 현금·사는 종목 → 안 씀 */
        nTry++; if (JSON.stringify(SMBB.run(DD, p, o2)) === JSON.stringify(R1)) nSame++; else if (nTry - nSame <= 3) check('끄면 SMB.run 과 같음', false, [kind, DD.d[a], DD.d[b], p, mode, off]);
        if (t % 6 === 0) { const x = Object.assign({}, o2); delete x.rows; nOne++; if (JSON.stringify(SMB.one(DD, p, x, a, b)) !== JSON.stringify(SMBB.one(DD, p, x, a, b))) check('끄면 SMB.one 과 같음', false, [kind, DD.d[a]]); }
      }
      check('바닥 분할매수를 끄면(o.bot 없음 · 단계 없음 · 시장 밖이 현금·사는 종목) SMB.run · SMB.one 과 모든 값이 같음 (' + nTry + '번 · one ' + nOne + '번)', nSame === nTry && nTry > 150, [nSame, nTry]);
      /* b) 시뮬 방식 = 주 전략 계좌 + 따로 든 SOXL */
      const ddS = SMBB.ddArr(Dsim, 'soxx', 252), peS = SMBB.peArr(Dsim, PR.rows, 10), fS = SMB.firstValid(Dsim, PX, 0);
      let wS = 0, nS = 0, nStep = 0, nIn = 0, nAb = 0, nBub = 0, nRel = 0, nNext = 0;
      for (let t = 0; t < (FULL ? 400 : 120); t++) {
        const lv = [[34, 38, 43, 49, 55, 63], [20, 30, 40], [10, 15, 20, 25, 30, 35, 40], [40, 50], [5]][t % 5].map(x => -x / 100), tr = pick([0.05, 0.1, 0.2, 0.5]), cap = pick([18, 25, 1e9]);
        const pp = t % 7 === 0 ? Object.assign({}, PX, { bg: pick(['30', '40']) }) : PX;   /* 버블 보험이 자주 걸리는 설정도 */
        const a = fS + Math.floor(rnd() * (Dsim.d.length - fS - 300)), b = Math.min(Dsim.d.length - 1, a + 250 + Math.floor(rnd() * 8000)), fee = pick([0, 0.001, 0.0025]);
        const o = { from: a, to: b, capital: 1e5, mode: 'sim', fee, tax: null, intTax: 0, rows: true };
        const R0 = SMB.run(Dsim, pp, o), R = SMBB.run(Dsim, pp, Object.assign({}, o, { bot: { lv, tr, cap, dd: ddS, pe: peS } })), K = R0.K, sl = Dsim.px[K.ul];
        let VB = R0.eq[0], VS = 0, PD = 0, hold = false, k = 0, touched = false; const eq = [VB];   /* PD = SPY 판 돈(다음 거래일 SOXL 몫 · 현금) */
        for (let j = 1; j < R0.rows.length; j++) {
          const r = R0.rows[j], m = r.i; VB *= R0.rows[j].eq / R0.rows[j - 1].eq; if (hold) VS *= sl[m] / sl[m - 1];
          const w = r.sh[K.ul] * sl[m] / r.eq, out = r.tgt === K.out && w < 1e-12 && r.bg === 'normal' && r.sh[K.out] > 0 && !r.b.some(x => x.k === K.out);   /* 시장 밖 종목을 들고 있는 날만(판 날 현금뿐이면 다음 날) · 주 전략이 그날 시장 밖 종목을 회차로 산 날은 다음 거래일에(2026-12-01 같은 날 같은 종목을 사고팔지 않게) */
          if (PD > 0 && r.tgt !== K.out) { VB += PD; PD = 0; nRel++; }   /* 목표가 바뀐 날: 판 돈은 주 전략 현금(그날 주 전략은 SPY 를 판 현금뿐 — 결제 대기로 다음 날부터 삼) */
          if (hold) {
            if (r.tgt === 'cash') { VB += VS * (1 - fee); VS = 0; hold = false; touched = false; nBub++; }
            else { if (w > 0) touched = true;
              if (w >= 1 - 1e-9) { VB += VS; VS = 0; hold = false; touched = false; nIn++; }
              else if (touched && w < 1e-12) { VB += VS * (1 - fee) * (r.b.some(x => x.k === K.out) ? 1 - fee : 1); VS = 0; hold = false; touched = false; nAb++; } }   /* 같이 판 돈은 주 전략 현금과 같이 다시 삼(그날 샀으면 그 수수료까지) */
          }
          if (PD > 0) { VS += PD * (1 - fee); PD = 0; hold = true; nNext++; }   /* 전 거래일에 판 돈으로 오늘 종가에 SOXL */
          if (r.tgt !== K.out) k = 0;
          if (out && k < lv.length && ddS[m] != null && peS[m] != null && peS[m] <= cap) while (k < lv.length && ddS[m] <= lv[k]) { const amt = VB * tr; VB -= amt;   /* 기준 = 주 전략 계좌(시장 밖 종목 + 남은 현금)만 — 이미 산 SOXL(VS) · 다음 날 살 판 돈(PD) 빼고 (2026-12-01 03:49 사용자 결정) */ PD += amt * (1 - fee); k++; nStep++; }
          eq.push(VB + VS + PD);
        }
        nS++; for (let j = 0; j < eq.length; j++) wS = Math.max(wS, Math.abs(eq[j] - R.eq[j]) / eq[j]);
      }
      check('시뮬 방식: 바닥 분할매수(SPY 그날 종가 매도 → 다음 거래일 종가 SOXL) = 주 전략 계좌 + 판 돈 + 따로 든 SOXL 계산 (' + nS + '번 · 단계 ' + nStep + ' · 다음 날 산 날 ' + nNext + ' · 판 돈이 주 전략으로 ' + nRel + ' · 합침 ' + nIn + ' · 사다 다시 팜 ' + nAb + ' · 버블 ' + nBub + ')',
        wS < 1e-9 && nStep > 100 && nNext > 50 && nIn > 20, [wS, nStep, nNext, nRel, nIn, nAb, nBub]);
      /* c) 실전·세금 독립 검산 (②) — 바닥 분할매수 거래까지 */
      const peX = SMBB.peArr(DX, PR.rows, 10);
      const ext = { n: 0, run: (DD, p, o) => SMBB.run(DD, p, o),
        bot: () => ({ lv: pick([[34, 38, 43, 49, 55, 63], [10, 20, 30, 40], [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]]).map(x => -x / 100), tr: pick([0.05, 0.1, 0.3]), cap: pick([18, 30, 1e9]), dd: ddX, pe: peX }) };
      recheck(DX, fxX, FULL ? 600 : 160, genX(0.7, 4), 'SOXL 바닥 분할매수 ', ext);
      check('실전 검산이 바닥 분할매수를 실제로 지나감 (' + ext.n + '단계)', ext.n > 150, ext.n);
      /* d) 규칙 */
      const fvX = SMB.firstValid(DX, PX, 1); let nst = 0, nEp = 0, nMg = 0; const bad = [];
      for (let t = 0; t < (FULL ? 160 : 50); t++) {
        const a = t === 0 ? fvX : fvX + Math.floor(rnd() * (NX - fvX - 100)), lag = t > 0 && rnd() < 0.3 ? 1 : 0;
        const bo = { lv: t % 2 ? [-0.34, -0.38, -0.43, -0.49, -0.55, -0.63] : [-0.15, -0.2, -0.25, -0.3, -0.35, -0.4], tr: pick([0.1, 0.25]), cap: pick([18, 1e9]), dd: ddX, pe: peX };
        const R = SMBB.run(DX, PX, { from: a, to: NX - 1, capital: pick([1e4, 1e5, 1e6]), mode: 'real', fee: 0.0025, sec: 0.0000206, divTax: 0.15, intTax: 0.154, tax: { fx: i => fxX[i], method: pick(['fifo', 'avg']) }, rows: true, lag, bot: bo }), K = R.K;
        R.rows.forEach((r, j) => {
          const g = r.g == null ? r.i : r.g, pr = j > 0 ? R.rows[j - 1] : null;
          if (r.bs > r.sh[K.ul] + 1e-9) bad.push(['몫 > 보유', DX.d[r.i]]);
          if (pr && pr.bs > 0 && r.tgt === K.out && r.s.some(s => s.k === K.ul && !s.bot && !s.tax)) bad.push(['시장 밖인데 몫을 신호 매도', DX.d[r.i]]);
          if (r.bm) { nMg++; if (!(pr && r.tgt !== K.out && pr.tgt === K.out && r.bs === 0 && (r.tgt === K.ul) === (r.bm.how === 'in') && r.bm.steps.length > 0)) bad.push(['합침', DX.d[r.i]]); }
          for (const s of r.bot || []) {
            nst++;
            const pO = DX.px[K.out][r.i], sv = s.s ? s.s.amt : 0;
            if (!(r.tgt === K.out && r.bg === 'normal' && r.st === 'out' && pr && pr.sh[K.out] > 0 && !r.b.some(x => x.k === K.out && !x.bot) && s.pe === bo.pe[g] && s.pe <= bo.cap && s.dd === bo.dd[g] && s.dd <= s.lv && s.lv === bo.lv[s.n - 1])) bad.push(['조건', DX.d[r.i], s.n, s.dd, s.pe]);
            if (!s.s || !(sv <= s.want + 1e-6 && (sv > s.want - pO - 1e-6 || r.sh[K.out] === 0))) bad.push(['판 금액', DX.d[r.i], sv, s.want]);
            const nx = R.rows[j + 1];   /* 판 돈 → 다음 거래일 종가에 삼(그날 목표가 바뀌었으면 주 전략 현금) · 끝날에 판 것은 아직 */
            if (!nx) { if (s.bi != null || s.b) bad.push(['끝날 판 것', DX.d[r.i]]); }
            else if (s.rel != null) { if (!(s.rel === nx.i && nx.tgt !== K.out && !s.b && nx.br && nx.br.indexOf(s) >= 0)) bad.push(['판 돈 주 전략으로', DX.d[r.i]]); }
            else if (!(s.bi === nx.i && nx.rb && nx.rb.indexOf(s) >= 0 && (s.b ? s.b.k === K.ul && s.b.bot && s.b.q >= 1 && s.b.spend <= s.s.net + 1e-6 && nx.b.indexOf(s.b) >= 0 : nx.tax > 0))) bad.push(['산 날 · 산 금액', DX.d[r.i], s.bi, s.b && s.b.q]);
            if (r.bp < s.s.net - 1e-6) bad.push(['판 돈 현금으로 남김', DX.d[r.i]]);
          }
        });
        for (const c of R.bot.log) { nEp++; if (!(c.steps.length > 0 && c.steps.every((s, i) => i === 0 || s.n > c.steps[i - 1].n) && c.from === c.steps[0].i && (c.how === 'open') === (c.to == null))) bad.push(['단계 차례', DX.d[c.from]]); }
      }
      check('바닥 분할매수 규칙 (단계 ' + nst + ' · 하락장 ' + nEp + ' · 합침 ' + nMg + ')', !bad.length && nst > 100 && nMg > 10, bad.slice(0, 5));
    }
  }
  /* ── ⑨ SPXL 자료 — 관리자 'SPXL SMA 200 백테스트'(/spxl-sma200/ · src/index.html SPCFG · 2026-12-05 사용자 요청 — 자동매매 셋째 전략 후보 L1) ──
       · 화면 설정(SPCFG)을 원본에서 그대로 꺼내 씀 · 기본값 = 시뮬레이터 라이브러리 #47 'SPXL SMA 200' 손잡이 · 종목 칸 · 첫 시작 가능일 = 설명서 글
       · 설명서의 실제 일봉 숫자(2026-12-04 까지: 첫 매수일 · 판 까닭별 횟수 · 버블 보험 켜진 횟수·날 비율) · 실전·세금 독립 검산(②) · 실전 = 시뮬 방식 날짜(⑤) */
  let runsP = 0;
  const ip = src.indexOf('var SPCFG = '), SPX = ip < 0 ? null : new Function('return ' + src.slice(ip + 12, src.indexOf('};', ip) + 1))();
  /* 'SPXL SMA 200' 손잡이 (사용자 결정 2026-12-05 — 탐색 L1 · 설정 키 qqq,200,spxl,1.4,10,10,10,5,19,70,5,80,cash,15,30,qqq,30,300) — 여기 따로 적어 원본(SPCFG.def · 라이브러리 #47)과 대조 */
  const C200S = { sig: 'qqq', win: '200', ul: 'spxl', eb: '1.4', xb: '10', cb: '10', cs: '10', settle: '5', ohw: '19', oh: '70', coolw: '5', cool: '80', out: 'cash', cr: '0', din: '15', dout: '30', bga: 'qqq', bgw: '300', bg: '30' };
  check('SPCFG 를 원본에서 꺼냄 (기본값 = SPXL SMA 200 · 저장 판 1 · 이름 · 주소 · 자료 칸 3가지 · 바닥 분할매수·자료 바꾸기·예전 저장값 옮기기 없음)', !!SPX && SPX.id === 'sp' && sortJ(SPX.def) === sortJ(C200S) && SPX.pv === 1 &&
    SPX.nm === 'SPXL SMA 200' && SPX.page === 'page-spxl200' && SPX.render === 'spRender' && SPX.debug === 'SPdebug' && SPX.csv === 'spxl-sma200-backtest' && JSON.stringify(SPX.modes) === '["real","pre","sim"]' &&
    /^SPXL SMA 200 백테스트 /.test(SPX.title) && !SPX.bot && !SPX.src && SPX.mig === false && JSON.stringify(SPX.need) === '["qqq","spxl"]', SPX);
  {   /* 투자전략 시뮬레이터 라이브러리 'SPXL SMA 200'(#47) 프리셋 = 이 화면 기본값 (손잡이 전부 · 비용 0.1% · 양도세 22% · 원천징수 15%) · 시뮬레이터 선택지 안의 값 */
    const vm = require('vm'), lc = { console, Math, Date, JSON, Number, String, Array, Object, Boolean, RegExp, Error, Map, Set, parseFloat, parseInt, isFinite, Infinity, NaN,
      document: { getElementById() { return null; }, addEventListener() {}, querySelector() { return null; }, querySelectorAll() { return []; } }, window: { addEventListener() {} } };
    vm.createContext(lc); vm.runInContext(fs.readFileSync(path.join(ROOT, 'src', 'stratsim', '30-library.js'), 'utf8') + ';globalThis.__L = SS_LIBRARY;', lc);
    const L = lc.__L.filter(e => e.name === 'SPXL SMA 200'), pr = L[0] && L[0].preset, pp = pr ? Object.assign({}, pr.params) : {};
    const cost = pp.cost, tx2 = pp.tax, wh2 = pp.wht; delete pp.cost; delete pp.tax; delete pp.wht;
    const pe = Object.assign({}, pr ? pr.params : {}); delete pe.tax; delete pe.wht;
    check("라이브러리 'SPXL SMA 200'(#47) 프리셋 = SPXL 화면 기본값 (손잡이 전부 · 비용 0.1% · 양도세 22% · 원천징수 15% · 번호 하나뿐 · 선택지 안)", L.length === 1 && L[0].n === 47 && pr.type === 'sma' && cost === '0.1' && tx2 === '22' && wh2 === '15' &&
      !!SPX && sortJ(pp) === sortJ(SPX.def) && lc.__L.filter(e => e.n === 47).length === 1 && sortJ(SMB.clean(pe)) === sortJ(Object.assign({}, SMB.PRESET, pe)), [L.length, pr]);
  }
  if (SPX) {
    const PS = Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8' }, SPX.def), TKS = SPX.tk;
    check('SPXL 화면 종목은 모두 엔진이 받는 값 · 실제 일봉 있음 · 시뮬레이터 자료에도 있음 (신호 QQQ·SPY·QLD·SPXL · 사는 종목 SPXL·SSO · 시장 밖 현금·SPY·QQQ·SSO · 버블 QQQ·SPY·SPXL)',
      ['sig', 'ul', 'out', 'bga'].every(k => TKS[k].every(v => SMB.XOPTS[k].some(o => o[0] === v) && (v === 'cash' || SPX.real.indexOf(v) >= 0 && SPX.sim.indexOf(v) >= 0 && J.series[v.toUpperCase()] && Dsim.px[v]))) &&
      JSON.stringify(TKS) === '{"sig":["qqq","spy","qld","spxl"],"ul":["spxl","sso"],"out":["cash","spy","qqq","sso"],"bga":["qqq","spy","spxl"]}' && ['sig', 'ul', 'out', 'bga'].every(k => TKS[k].indexOf(C200S[k]) >= 0), TKS);
    const XP = {}; for (const k of SPX.real) XP[k] = MBT.fromCagr(J.series[k.toUpperCase()]);
    const DP = SMB.fromSeries(XP), NP = DP.d.length, fxP = MBT.fxFor(DP.d, Fx);
    check('SPXL 자료: 상장 뒤 빠진 날 0 · 달력 밖 날 0 · 끝 = 모든 종목의 가장 이른 끝', DP.gaps.length === 0 && DP.extra.length === 0 && DP.d[NP - 1] === Object.values(DP.ends).sort()[0], [DP.gaps.slice(0, 5), DP.extra.slice(0, 5), DP.ends]);
    const fv = SMB.firstValid(DP, PS), s200 = SMB.sma(DP.px.qqq, 200), b300 = SMB.sma(DP.px.qqq, 300), r19 = SMB.rsi(DP.px.qqq, 19), r5 = SMB.rsi(DP.px.qqq, 5);
    let e = -1; for (let i = 0; i < NP; i++) if (s200[i] != null && b300[i] != null && r19[i] != null && r5[i] != null && DP.px.qqq[i] > 0 && DP.px.spxl[i] > 0) { e = i; break; }
    const lst = DP.px.spxl.findIndex(v => v > 0);
    check('SPXL 기본값 첫 시작 가능일 = 지표가 모두 나온 첫날 = SPXL 상장 첫날 2008-11-05 (QQQ 200·300일 평균 · RSI 는 QQQ 상장 1999-03 부터 이미 나옴) = 설명서 글', fv === e && fv === lst && DP.d[fv] === '2008-11-05' &&
      src.indexOf('모든 지표가 처음 갖춰지는 2008년 11월 5일부터') > 0 && src.indexOf('2009년 6월 23일에 처음 사요') > 0, [DP.d[fv], DP.d[e], DP.d[lst]]);
    {   /* 설명서 글의 실제 일봉 숫자 — 2026-12-04 까지 기본값 실전(수수료 0.1% · 선입선출 · 이자세)으로 셈 (자료가 늘어도 이 기간은 그대로) */
      const to = DP.d.indexOf('2026-12-04'), R = SMB.run(DP, PS, { from: fv, to, capital: 1e5, mode: 'real', fee: 0.001, sec: 0.0000206, divTax: 0.15, intTax: 0.154, tax: { fx: i => fxP[i], method: 'fifo', kr: krOf(DP).eng }, rows: true });
      const why = {}; R.periods.filter(p => p.why !== 'open').forEach(p => { why[p.why] = (why[p.why] || 0) + 1; });   /* 'open' = 끝날까지 들고 있는 구간 */
      const hot = R.periods.filter(p => p.why === 'hot').map(p => DP.d[p.to].slice(0, 7)).join(), bel = R.periods.filter(p => p.why === 'below').map(p => DP.d[p.to]).join();
      let on = 0, st = 0, pv = false, nd = 0; for (let i = fv; i <= to; i++) { const b = b300[i] && DP.px.qqq[i] / b300[i] - 1 >= 0.3; nd++; if (b) on++; if (b && !pv) st++; pv = b; }
      let pk = -1, pi = 0, mdd = 0, ma = 0, mb = 0; R.eq.forEach((v, j) => { if (v > pk) { pk = v; pi = j; } if (v / pk - 1 < mdd) { mdd = v / pk - 1; ma = pi; mb = j; } });
      check('SPXL 설명서 숫자 (2026-12-04 까지 — 첫 매수 2009-06-23 · 판 16번 = 과열 7 · 평균 아래 1(2022-05-05) · 버블 8 · 버블 보험 10번 켜짐 · 켜진 날 약 0.8% · 최대 낙폭 2011-04-29 → 2011-10-03 −56.9% — 국내 결제일 기준(2026-12-07 · 예전 미국 결제일 기준 −54.7%: 2009-12-28 매도가 T+3 결제 12/31 → 국내 결제 2010-01-04 라 2010년 귀속 → 2011-05 납부))', to > 0 && DP.d[R.periods[0].from] === '2009-06-23' && R.nSell === 16 &&
        JSON.stringify(why) === '{"bubble":8,"hot":7,"below":1}' && hot === '2010-11,2012-03,2017-02,2017-05,2018-01,2020-01,2026-05' && bel === '2022-05-05' && st === 10 && Math.round(on / nd * 1000) === 8 &&
        DP.d[fv + ma] === '2011-04-29' && DP.d[fv + mb] === '2011-10-03' && (mdd * 100).toFixed(1) === '-56.9' &&
        ['SPXL을 판 16번 중 과열', '7번(2010-11 · 2012-03 · 2017-02 · 2017-05 · 2018-01 · 2020-01 · 2026-05)', '200일 평균 −10% 아래가 1번(2022-05-05)', '버블 보험이 8번', '버블 보험(QQQ가 300일 평균 +30% 이상)은 10번 켜졌고 켜져 있던 날은 약 0.8%뿐', '2011년 4~10월 −56.9%'].every(t => src.indexOf(t) > 0),
        [DP.d[R.periods[0].from], R.nSell, why, hot, bel, st, on, nd, DP.d[fv + ma], DP.d[fv + mb], mdd]);
    }
    const genP = (mix, every) => t => {
      const p = {}; for (const k in SMB.OPTS) p[k] = rnd() < mix ? PS[k] : TKS[k] ? pick(TKS[k]) : pick(SMB.OPTS[k])[0];
      if (every === 4 && t % 4 === 0) Object.assign(p, PS);
      if (every === 3 && t % 3 === 0) p.settle = pick(['2', '3', '4', '5']);
      return p;
    };
    runsP = recheck(DP, fxP, FULL ? 1200 : 250, genP(0.6, 4), 'SPXL ');
    simDates(DP, fxP, FULL ? 800 : 200, PS, genP(0.5, 3), 'SPXL ');
  }
  /* ── ⑩ 3종 SMA 백테스트 ([SMA3-ENG] SMB3 · 2026-12-06 사용자 요청 — TQQQ SMA 200 · SOXL SMA 160 · SPXL SMA 200 비율 나눠 · 양도세 합산 신고) ──
       · 엔진 연결부 o.tax.due(해, 차익) — SMB·SMBB 둘 다: 없으면 지금까지와 같음(①~⑨ 가 그대로 확인) · 있으면 그해 목록 세액 = 그 값 · 납부·평가금이 그 값으로 움직임
       · 화면 손잡이 = 각 화면 S2PAGE base()(원본 글자로 확인) + 화면 def · SOXL 'spy' 자리 IVV · 바닥 분할매수 = SXCFG.bot
       · 계좌 하나 = 그 엔진 그대로(평가금·끝날 값 모두) · 따로 = 계좌마다 엔진 그대로의 합 · 합산: 끝난 해마다 세액 = (합계 차익 − 250만) × 22% · 몫 = 이익 비율 · 계좌 목록 세액 = 몫 · 고정점(그 몫으로 다시 돌려도 같음)
       · 끝날 합산 값(아직 안 낸 양도세 · 끝날 전부 팔면)을 계좌 결과로 따로 다시 셈 · 무작위 비율·기간·조건 · 설명서 숫자(2026-12-04 까지) */
  {
    /* 화면 base() = S2PAGE base()(원본 글자 — 바뀌면 3종 화면 base 도 같이 고칠 것) */
    const bA = src.indexOf('  function base(mode) {\n    var p = {}, k; for (k in SMB.PRESET) p[k] = SMB.PRESET[k];'), bB = src.indexOf('\n', src.indexOf('for (k in C.def) p[k] = C.def[k];', bA));
    const s2base = bA < 0 ? '' : src.slice(bA, bB), s3A = src.indexOf('  function base(C) { var p = {}, k; for (k in SMB.PRESET) p[k] = SMB.PRESET[k];');
    check("3종 화면 base(C) = S2PAGE base() (라이브러리 SMA 200 프리셋 + out 'spy' · cr '0' · din·dout '5' · xb '0.8' + 화면 def)", /p\.out = DEF_OUT; p\.cr = DEF_CR; p\.din = DEF_DAYS; p\.dout = DEF_DAYS; p\.xb = DEF_XB;/.test(s2base) &&
      /var SET_V = 5, DEF_OUT = 'spy', DEF_CR = '0', DEF_DAYS = '5', DEF_XB = '0.8';/.test(src) && s3A > 0 && src.indexOf("p.out = 'spy'; p.cr = '0'; p.din = '5'; p.dout = '5'; p.xb = '0.8'; for (k in C.def) p[k] = C.def[k]; return p; }", s3A) > s3A, s2base.slice(0, 200));
    const i2 = src.indexOf('var SXCFG = ');   /* 3종 화면은 S2CFG · SXCFG · SPCFG 를 그대로 씀 */
    check('3종 화면 = S2CFG·SXCFG·SPCFG 를 그대로 · SOXL 자료 바꾸기(C.src)·바닥 분할매수(SXCFG.bot) 그대로', i2 > 0 && /\{ id: 't', nm: 'TQQQ SMA 200', ul: 'TQQQ', C: S2CFG,/.test(src) && /\{ id: 'x', nm: 'SOXL SMA 160', ul: 'SOXL', C: SXCFG,/.test(src) &&
      /\{ id: 'p', nm: 'SPXL SMA 200', ul: 'SPXL', C: SPCFG,/.test(src) && /s\.src = s\.C\.src \|\| \{\}/.test(src) && /var b = SXCFG\.bot;/.test(src));
    const base3 = def => Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8' }, def);
    const ref = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'semis', 'sox_fwd_ref.json'), 'utf8')), sq = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'semis', 'soxq_pe.json'), 'utf8')), PR = SMBB.peRows(ref, sq);
    const STs = [{ nm: 'TQQQ', p: base3({}), src: {} }, { nm: 'SOXL', p: base3(SX.def), src: SX.src || {}, bot: SX.bot }, { nm: 'SPXL', p: base3(SPX.def), src: {} }];
    for (const s of STs) {
      let u = SMB.used(SMB.knobs(s.p)); if (s.bot && u.indexOf('soxx') < 0) u = u.concat(['soxx']);
      const Y = {}; u.forEach(k => { Y[k] = MBT.fromCagr(J.series[(s.src[k] || k).toUpperCase()]); });
      s.D = SMB.fromSeries(Y); s.fx = MBT.fxFor(s.D.d, Fx); s.kr = krOf(s.D).eng; s.fv = SMB.firstValid(s.D, s.p);   /* kr = 국내 결제일 기준(화면과 같게 · 2026-12-07) */
      if (s.bot) s.bo = { lv: s.bot.lv.split(',').map(x => -Math.abs(+x) / 100), tr: +s.bot.tr / 100, cap: +s.bot.pe, dd: SMBB.ddArr(s.D, 'soxx', 252), pe: SMBB.peArr(s.D, PR.rows, 10) };
    }
    check('3종 자료: 첫 시작 가능일 TQQQ 2010-11-24 · SOXL 2011-03-07 · SPXL 2008-11-05 (각 화면 설명서와 같음)', STs.map(s => s.D.d[s.fv]).join() === '2010-11-24,2011-03-07,2008-11-05', STs.map(s => s.D.d[s.fv]));
    const eng = (s, o) => s.bo ? SMBB.run(s.D, s.p, Object.assign({ bot: s.bo }, o)) : SMB.run(s.D, s.p, o);
    const optOf = (s, a, b, cap, x) => Object.assign({ from: a, to: b, capital: cap, mode: 'real', fee: 0.001, sec: 0.0000206, divTax: 0.15, intTax: 0.154, tax: { fx: i => s.fx[i], method: 'fifo', kr: s.kr } }, x || {});
    {   /* a) 연결부: due 가 정한 세액 그대로 (SMB · SMBB) — 끝난 해 목록 · 낸 양도세 합 · 0 이면 안 냄 */
      let okD = 0, nD = 0;
      for (const s of STs) for (const val of [0, 1234567, 98765432]) {
        const a = s.fv, b = s.D.d.length - 1, R = eng(s, optOf(s, a, b, 1e5, { tax: { fx: i => s.fx[i], method: 'fifo', kr: s.kr, due: () => val } })), R0 = eng(s, optOf(s, a, b, 1e5));
        const done = R.taxes.filter(t => !t.partial), paidUsd = done.filter(t => t.paid && t.paid !== '-').reduce((x, t) => x + t.usd, 0);
        nD++; if (done.length === R0.taxes.filter(t => !t.partial).length && done.length > 5 && done.every(t => t.tax === val) && Math.abs(paidUsd - R.taxPaid) < 1e-6 && (val > 0 ? R.taxPaid > 0 : R.taxPaid === 0) &&
          R.taxes.filter(t => t.partial).every(t => t.tax === Math.max(0, t.gain - SMB.DED) * SMB.RATE)) okD++;
      }
      check('엔진 연결부 o.tax.due: 끝난 해 세액 = 그 값 · 낸 양도세 = 그 값들(그날 환율) · 0 이면 안 냄 · 마지막(안 끝난) 해는 그대로 (TQQQ·SOXL(SMBB)·SPXL × 3가지)', okD === nD && nD === 9, [okD, nD]);
      /* due 가 엔진 계산과 같은 값을 주면 = 없을 때와 모든 값이 같음 */
      let okS = 0;
      for (const s of STs) { const a = s.fv, b = s.D.d.length - 1, R0 = eng(s, optOf(s, a, b, 1e5, { rows: true })), R1 = eng(s, optOf(s, a, b, 1e5, { rows: true, tax: { fx: i => s.fx[i], method: 'fifo', kr: s.kr, due: (y, g) => Math.max(0, g - SMB.DED) * SMB.RATE } }));
        if (R0.final === R1.final && R0.liq === R1.liq && R0.taxPaid === R1.taxPaid && R0.eq.every((v, t) => v === R1.eq[t]) && R0.nSell === R1.nSell) okS++; }
      check('엔진 연결부: 엔진과 같은 세액을 주면 없을 때와 모든 값이 같음 (세 전략)', okS === 3, okS);
    }
    const d0 = '2011-03-07', d1 = STs.map(s => s.D.d[s.D.d.length - 1]).sort()[0];
    const mk = (w, a0, a1, cap) => { const t = w.reduce((x, y) => x + y, 0), act = w.map((x, i) => x > 0 ? i : -1).filter(i => i >= 0), last = act[act.length - 1]; let left = cap;
      return STs.map((s, i) => { if (!(w[i] > 0)) return null; const c = i === last ? left : cap * w[i] / t; if (i !== last) left -= c; return { D: s.D, p: s.p, cap: c, from: s.D.d.indexOf(a0), to: s.D.d.indexOf(a1), fx: s.fx, kr: s.kr, bot: s.bo }; }); };
    const O = (x) => Object.assign({ mode: 'real', lag: 0, fee: 0.001, sec: 0.0000206, divTax: 0.15, intTax: 0.154, tax: 'fifo', joint: true }, x || {});
    {   /* b) 계좌 하나 = 그 엔진 그대로 · c) 따로 = 계좌 합 */
      let ok1 = 0;
      for (let i = 0; i < 3; i++) { const w = [0, 0, 0]; w[i] = 1; const s = STs[i], C1 = SMB3.run(mk(w, d0, d1, 1e5), O()), R = eng(s, optOf(s, s.D.d.indexOf(d0), s.D.d.indexOf(d1), 1e5));
        if (C1.final === R.final && C1.liq === R.liq && C1.taxDue === R.taxDue && C1.taxPaid === R.taxPaid && C1.eq.every((v, t) => v === R.eq[t]) && !C1.joint && C1.it === 0) ok1++; }
      check('3종: 계좌 하나 = 그 엔진 그대로 (평가금 날마다 · 끝날 전부 팔면 · 아직 안 낸 양도세 · 합산 = 따로)', ok1 === 3, ok1);
      const Cs = SMB3.run(mk([1, 2, 3], d0, d1, 123456), O({ joint: false })), Rs = Cs.act.map((a, j) => eng(STs[[0, 1, 2][j]], optOf(STs[j], a.from, a.to, a.cap)));
      check('3종 따로: 합계 = 계좌마다 엔진 결과의 합 (평가금 · 끝날 · 양도세 · 원금 정확히 나눔)', Math.abs(Cs.cap - 123456) < 1e-9 && Cs.eq.every((v, t) => Math.abs(v - Rs.reduce((x, R) => x + R.eq[t], 0)) < 1e-6) &&
        Math.abs(Cs.liq - Rs.reduce((x, R) => x + R.liq, 0)) < 1e-6 && Math.abs(Cs.taxDue - Rs.reduce((x, R) => x + R.taxDue, 0)) < 1e-6 && Cs.act.map(a => a.cap).join() === [123456 / 6, 123456 * 2 / 6, 123456 - 123456 / 6 - 123456 * 2 / 6].join(), [Cs.final, Cs.act.map(a => a.cap)]);
    }
    /* d) 합산 신고 — 몫 · 고정점 · 끝날 합산 값 (무작위 비율·기간·조건) */
    const jointOk = (C, method, lag) => {
      const bad = [], DED = SMB.DED, RATE = SMB.RATE;
      for (const [y, a] of Object.entries(C.A)) {
        const T = Math.max(0, a.g.reduce((x, z) => x + z, 0) - DED) * RATE, P = a.g.reduce((x, z) => x + Math.max(0, z), 0);
        if (Math.abs(a.tax - T) > 1e-6 || Math.abs(a.sh.reduce((x, z) => x + z, 0) - T) > 1e-6 * Math.max(1, T)) bad.push(['합', y]);
        a.g.forEach((g, j) => { if (Math.abs(a.sh[j] - (P > 0 ? T * Math.max(0, g) / P : 0)) > 1e-6 * Math.max(1, T)) bad.push(['몫', y, j]); });
        C.acc.forEach((R, j) => { const t = R.taxes.find(x => x.y === +y && !x.partial); if (!t || t.tax !== a.sh[j] || (R.gain[y] || 0) !== a.g[j]) bad.push(['계좌', y, j]); });
      }
      /* 고정점: 그 몫으로 다시 돌려도 같음 */
      C.act.forEach((a, j) => { const R2 = SMB3.one(a, { mode: 'real', lag, fee: 0.001, sec: 0.0000206, divTax: 0.15, intTax: 0.154, tax: method }, (y, g) => C.A[y] ? C.A[y].sh[j] : Math.max(0, g - DED) * RATE); if (R2.final !== C.acc[j].final || R2.taxPaid !== C.acc[j].taxPaid) bad.push(['고정점', j]); });
      /* 끝날 합산 값 — 계좌 결과로 따로 */
      const a0 = C.act[0], f1 = a0.fx[a0.to], ly = C.ly, gl = C.acc.map(R => R.gain[ly] || 0);
      const unp = C.acc.reduce((x, R) => x + R.taxes.filter(t => t.paid == null && t.y !== ly && t.tax > 0).reduce((s, t) => s + t.tax, 0), 0);
      const due = (unp + Math.max(0, gl.reduce((x, z) => x + z, 0) - DED) * RATE) / f1;
      const hold = C.acc.reduce((x, R, j) => { const D = C.act[j].D; let v = 0; for (const k of SMB.ASSETS) if (R.sh[k] > 0) v += R.sh[k] * D.px[k][C.act[j].to] * (1 - 0.001 - 0.0000206); return x + R.cash - R.taxExt + v + R.divPend; }, 0);   /* 끝날까지 안 들어온 분배금도(엔진 liq 와 같은 정의 · 2026-12-06) */
      const fin = Math.max(0, C.acc.reduce((x, R, j) => x + gl[j] + R.unrealKrw, 0) - DED) * RATE, liq = hold - (unp + fin) / f1;
      if (Math.abs(C.taxDue - due) > 1e-6 * Math.max(1, due) || Math.abs(C.liq - liq) > 1e-6 * C.final || ly == null) bad.push(['끝날', C.taxDue, due, C.liq, liq]);
      return bad;
    };
    {
      const C = SMB3.run(mk([1, 1, 1], d0, d1, 1e5), O());
      const b1 = jointOk(C, 'fifo', 0);
      check('3종 합산 신고 기본(1:1:1 · 전체): 해마다 세액 = (합계 차익 − 250만) × 22% · 몫 = 이익 비율 · 계좌 세액 = 몫 · 고정점 · 끝날 합산 값 (' + Object.keys(C.A).length + '해 · 되풀이 ' + C.it + '번)', !b1.length && C.joint && C.it >= 2 && C.it <= Object.keys(C.A).length + 3, b1.slice(0, 4));
      let nR = 0, nBad = 0, maxIt = 0;
      for (let t = 0; t < (FULL ? 40 : 12); t++) {
        const w = [0, 1, 2].map(() => pick([0, 0.5, 1, 2, 3])); if (!w.some(x => x > 0)) w[t % 3] = 1;
        const act = w.map((x, i) => x > 0 ? i : -1).filter(i => i >= 0), st = act.map(i => STs[i].D.d[STs[i].fv]).sort().pop();
        const cal = STs[act[0]].D.d, ia = cal.indexOf(st), ib = cal.indexOf(d1), a = ia + Math.floor(rnd() * Math.max(1, ib - ia - 400)), b = Math.min(ib, a + 300 + Math.floor(rnd() * 4000));
        const lag = rnd() < 0.3 ? 1 : 0, A = mk(w, cal[a], cal[b], pick([3e4, 1e5, 2e6, 5e7]));
        if (lag) A.forEach(x => { if (x && x.from < SMB.firstValid(x.D, x.p, 1)) x.from = SMB.firstValid(x.D, x.p, 1); });
        const meth = pick(['fifo', 'avg']); let C2; try { C2 = SMB3.run(A, O({ lag, tax: meth })); } catch (e) { nBad++; if (nBad < 3) check('3종 합산 무작위 예외 ' + w, false, String(e)); continue; }
        if (C2.joint) { const bb = jointOk(C2, meth, lag); if (bb.length) { nBad++; if (nBad < 3) check('3종 합산 무작위 ' + w + ' ' + cal[a] + '~' + cal[b], false, bb.slice(0, 3)); } maxIt = Math.max(maxIt, C2.it); }
        else if (C2.act.length > 1) nBad++;
        nR++;
      }
      check('3종 합산 신고 무작위 비율·기간·하루 늦게·선입선출/이동평균 (' + nR + '번 · 되풀이 최대 ' + maxIt + '번)', nBad === 0 && nR >= (FULL ? 30 : 9), [nR, nBad]);
      /* 따로 신고였다면(sepC) = 따로 모드와 같은 값 */
      const Cs = SMB3.run(mk([1, 1, 1], d0, d1, 1e5), O({ joint: false }));
      check('3종: 합산 결과의 \'따로 신고였다면\' = 따로 모드 결과', !!C.sepC && C.sepC.final === Cs.final && C.sepC.liq === Cs.liq && C.sepC.eq.every((v, t) => v === Cs.eq[t]), [C.sepC && C.sepC.final, Cs.final]);
    }
    {   /* e) 설명서 숫자 — 2026-12-04 까지 기본 설정(1:1:1 · $100,000 · 실전 · 0.1% · 선입선출 · 합산 · 이자세 · 바닥 분할매수) */
      const e1 = '2026-12-04', C = SMB3.run(mk([1, 1, 1], d0, e1, 1e5), O()), st = SMB.stats(C), ss = SMB.stats(C.sepC), dates = STs[0].D.d.slice(STs[0].D.d.indexOf(d0), STs[0].D.d.indexOf(e1) + 1);
      let pk = 0, pi = 0, m = 0, ma = 0, mb = 0; C.eq.forEach((v, t) => { if (v > pk) { pk = v; pi = t; } if (v / pk - 1 < m) { m = v / pk - 1; ma = pi; mb = t; } });
      const al = [0, 1, 2].map(i => { const w = [0, 0, 0]; w[i] = 1; const x = SMB.stats(SMB3.run(mk(w, d0, e1, 1e5), O())); return (x.cagr * 100).toFixed(2) + '/' + (x.mdd * 100).toFixed(2); });
      const cr = [[0, 1], [0, 2], [1, 2]].map(([x, y]) => SMB3.corr(C.acc[x].eq, C.acc[y].eq).toFixed(2)), wEnd = C.acc.map(R => (R.final / C.final * 100).toFixed(1));
      const a22 = C.A[2022], a20 = C.A[2020], man = v => { const e = Math.floor(Math.abs(v) / 1e8), r = Math.round((Math.abs(v) % 1e8) / 1e4); return (v < 0 ? '−' : '') + (e ? e + '억' + (r ? ' ' + r.toLocaleString('en-US') + '만' : '') : r.toLocaleString('en-US') + '만'); };
      const got = { cagr: (st.cagr * 100).toFixed(2), mdd: (m * 100).toFixed(2), mddAt: dates[ma] + '~' + dates[mb], al: al.join(' '), sep: (ss.cagr * 100).toFixed(2), gain: Math.round(C.final - C.sepC.final), cr: cr.join(' '), wEnd: wEnd.join(' '), it: C.it,
        y22: a22.g.map(man).join(' ') + ' | ' + man(a22.tot) + ' | ' + a22.tax + ' | ' + man(a22.sep), y20: man(a20.tot) + ' | ' + man(a20.tax) + ' | ' + a20.sh.map(man).join(' ') };
      /* 2026-12-06: 분배금을 실행기처럼 분배락 35거래일 뒤에 넣으며 다시 셈(예전 분배락일: 40.30 · −49.52(2020-02-19~03-23) · 39.34/−47.01 43.22/−59.43 36.10/−53.81 · 따로 40.13 · $376,000) */
      /* 2026-12-07: 국내 결제일 기준(SMB.krTab)으로 다시 셈 (예전 미국 결제일 기준: 40.26 · −49.71 · 39.31/−47.13 43.19/−59.58 36.02/−53.81 · 따로 40.10 · $375,000 · 30.9 47.4 21.7 · 7번) */
      const want = { cagr: '40.18', mdd: '-49.78', mddAt: '2018-03-12~2018-12-24', al: '39.25/-47.16 43.03/-59.61 36.01/-53.81', sep: '39.99', cr: '0.66 0.73 0.57', wEnd: '31.0 47.2 21.9', it: 8,
        y22: '−4억 7,547만 1억 1,341만 3억 4,886만 | −1,319만 | 0 | 1억 60만', y20: '19억 7,015만 | 4억 3,288만 | 2억 1,111만 3,893만 1억 8,284만' };
      const txt = ['합계 연 40.18% · 최대 낙폭 −49.78%(2018년 3~12월 · 2020년 2~3월 코로나 때도 −49.61%)', 'TQQQ SMA 200 연 39.25% · MDD −47.16%, SOXL SMA 160 43.03% · −59.61%, SPXL SMA 200 36.01% · −53.81%', 'TQQQ–SOXL 0.66 · TQQQ–SPXL 0.73 · SOXL–SPXL 0.57',
        '연 39.99%로, 합산 신고가 최종 평가금을 약 $422,000 늘렸어요', '끝 비중 TQQQ 31.0% · SOXL 47.2% · SPXL 21.9%', 'TQQQ 계좌 −4억 7,547만 원 · SOXL 계좌 +1억 1,341만 원 · SPXL 계좌 +3억 4,886만 원 → 합계 −1,319만 원이라 <b>세금 0원</b>',
        '합해 1억 60만 원을 냈어요', '합계 +19억 7,015만 원 → 세액 4억 3,288만 원을 TQQQ 2억 1,111만 · SOXL 3,893만 · SPXL 1억 8,284만 원으로 나눠 냄', '(기본 설정 8번 · 계산 1초 안팎)'];
      check('3종 설명서 숫자 (2026-12-04 까지 기본 설정 — 합계 · 원금 전부였다면 · 상관 · 따로 신고 · 끝 비중 · 2022·2020 양도세 예 · 되풀이 횟수)', JSON.stringify(Object.assign({}, got, { gain: undefined })) === JSON.stringify(want) && Math.round(got.gain / 1000) === 422 &&
        txt.every(t => src.indexOf(t) > 0), [got, txt.filter(t => src.indexOf(t) < 0)]);
    }
  }
  /* ── ⑦ 투자전략 시뮬레이터 세금 (2026-11-28 — 양도세 22% · 분배금 미국 원천징수 15% 선택 · SMA 추세 · 그냥 보유) ──
       · 양도세: 시뮬레이터 엔진(ssRunSma) = 이 엔진 시뮬 방식 + 양도세(선입선출) — 분배금 자료를 끄면 끝 금액·낸 세금·세후 청산이 같아야 함(무작위 손잡이 × 기간)
       · 원천징수: 늘 들고 있는 설정 = 그냥 보유 — 끝 금액 = 원금 × 가격 비 × 누적 배수 · 그냥 보유 선(ssRun9) · 요약(ssRun9 r.bhTax)과 같음
       · 그냥 보유 요약은 선과 같은 길: 적립(달 중간 진입 · 상장 전) 원가 = 가격을 1로 바꾼 같은 선의 끝 값 · 중간에 뺀 돈은 그해 판 이익(손 계산)
       · 분배금 원가(양도세): 엔진 장부(묶음 나눔)와 그냥 보유 요약(원가 더함) 두 계산이 같은 세후 청산
       · 분배금 자료(divs.csv) = 가격 자료(수정주가)의 분배락일 수정 계수 변화(1 − 분배금 ÷ 전날 종가) */
  let taxN = 0;
  {
    const TX = M.DS, keepDiv = TX.divY, fxS = i => M.ssFx(i);
    check('세금 자료 읽음 (분배금 · 원/달러)', !!keepDiv && !!TX.fx && Object.keys(keepDiv).length >= 9 && TX.fx.length === Dsim.d.length, [keepDiv && Object.keys(keepDiv), TX.fx && TX.fx.length]);
    TX.divY = null;   /* 분배금을 끈 채 — 이 엔진 시뮬 방식엔 분배금이 없음 */
    let wF = 0, wT = 0, wL = 0, nTaxRow = 0, badTaxRow = 0;
    const NT = FULL ? 800 : 250;
    for (let t = 0; t < NT; t++) {
      const p = {}; for (const k in SMB.OPTS) p[k] = rnd() < 0.5 ? SMB.PRESET[k] : pick(SMB.OPTS[k])[0];
      if (t % 4 === 0) Object.assign(p, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8', cost: '0.25' });
      const a = Math.floor(rnd() * (Dsim.d.length - 600)), b = Math.min(Dsim.d.length - 1, a + 300 + Math.floor(rnd() * (rnd() < 0.3 ? 15000 : 4000)));
      const cp = M.ssCleanParams('sma', Object.assign({}, p, { tax: '22', wht: '0' }));
      const r = M.ssRunSma(Object.assign({ initial: 100000, monthly: 0, raise: 0, rate: M.ssRate9(cp), dd: true, ed: Dsim.d[a], xd: Dsim.d[b] }, M.ssOptsSma(cp)));
      const x = SMB.run(Dsim, p, { from: a, to: b, capital: 100000, mode: 'sim', tax: { fx: fxS, method: 'fifo' }, intTax: 0 });
      const v = r.points[r.points.length - 1].value, rel = (u, w) => Math.abs(u - w) / Math.max(1, Math.abs(w));
      wF = Math.max(wF, rel(v, x.final)); wT = Math.max(wT, rel(r.tax.paid, x.taxPaid)); wL = Math.max(wL, rel(r.tax.liq, x.liq));
      if (rel(v, x.final) > 1e-9 && wF === rel(v, x.final)) check('양도세 대조 한 건', false, [Dsim.d[a], Dsim.d[b], p, v, x.final]);
      /* 기록의 TAX 행 = 지금 든 것 그대로(다 팔렸으면 현금) — 종목별 보유 기간·다음 행 '무엇 → 무엇' 이 세금 낸 날에 바뀌지 않게 */
      for (let i = 1; i < r.log.length; i++) if (r.log[i].action === 'TAX') { nTaxRow++; if (r.log[i].held !== (r.log[i].shares > 0 ? r.log[i - 1].held : 'cash')) badTaxRow++; }
      taxN++;
    }
    check('시뮬레이터 양도세 = 이 엔진 시뮬 방식 + 양도세: 끝 금액 (상대 1e-9 · ' + NT + '번)', wF < 1e-9, wF);
    check('시뮬레이터 양도세 = 이 엔진: 낸 양도세 · 끝 날 세후 청산', wT < 1e-9 && wL < 1e-9, [wT, wL]);
    check('기록의 TAX 행 = 지금 든 것 (' + nTaxRow + '행)', nTaxRow > 50 && badTaxRow === 0, [nTaxRow, badTaxRow]);
    TX.divY = keepDiv;
    /* 원천징수 — 늘 들고 있는 SMA(신호 QQQ 10일선 · 50% 넘게 아래일 때만 팖 · 과열·식음·버블 끔 · 비용 0) = 그냥 보유 */
    const ALW = { sig: 'qqq', win: '10', ul: 'tqqq', cr: '0', eb: '0', xb: '50', oh: '0', cool: '0', ohw: '9', coolw: '7', cb: '0', cs: '0', settle: '0', out: 'cash', din: '0', dout: '0', bg: '0', bga: 'tqqq', bgw: '200', cost: '0' };
    const smA = SMB.sma(Dsim.px.qqq, 10);
    let okW = 0, okL = 0, nW = 0, wA = 0, wB = 0, wC = 0;
    for (const [d0, d1, ul] of [['2011-03-01', '2026-11-27', 'tqqq'], ['2000-01-03', '2026-11-27', 'qqq'], ['1995-01-03', '2026-11-27', 'spy'], ['2015-06-01', '2025-12-31', 'soxl'], ['2010-06-01', '2026-11-27', 'tecl']]) {
      let a = Dsim.d.findIndex(x => x >= d0); while (a > 0 && !(Dsim.px.qqq[a] > smA[a])) a++;   /* 첫날 '보유' 인 날로 */
      const b = Dsim.d.lastIndexOf(d1 <= Dsim.d[Dsim.d.length - 1] ? d1 : Dsim.d[Dsim.d.length - 1]);
      const P = Dsim.px[ul] || M.DS.days.map(x => x[ul]), WF = M.ssWhtFactor(ul, 0.15);
      const cp = M.ssCleanParams('sma', Object.assign({}, ALW, { ul, bga: ul, tax: '22', wht: '15' }));
      const r = M.ssRunSma(Object.assign({ initial: 100000, monthly: 0, raise: 0, rate: 0, dd: true, ed: Dsim.d[a], xd: Dsim.d[b] }, M.ssOptsSma(cp)));
      const v = r.points[r.points.length - 1].value, want = 100000 * M.DS.days[b][ul] / M.DS.days[a][ul] * (WF ? WF[b] / WF[a] : 1);
      const sold = r.log.some(l => l.action === 'EXIT' || l.action === 'TAX');
      nW++;
      const r9 = M.ssRun9({ initial: 100000, monthly: 0, raise: 0, rate: 0, qi0: 0, qi1: 1, ed: Dsim.d[a], xd: Dsim.d[b], rows: M.ssExactRows('quarterly', Dsim.d[a], Dsim.d[b]), bhWht: 0.15, bhTax: { key: ul, tax: 0.22 } });
      const bh = r9.bh[ul], bv = bh[bh.length - 1].value, s2 = { end: r9.bhTax.end, wht: r9.bhTax.wht, liq: r9.bhTax.end - r9.bhTax.due };
      const rel = (u, w2) => Math.abs(u - w2) / Math.max(1, Math.abs(w2));
      wA = Math.max(wA, rel(v, want)); wB = Math.max(wB, rel(bv, want)); wC = Math.max(wC, rel(s2.end, want));
      if (!sold && rel(v, want) < 1e-9 && rel(bv, want) < 1e-9 && rel(s2.end, want) < 1e-9) okW++;
      /* 분배금 원가: 엔진 장부(묶음 나눔) 세후 청산 = 그냥 보유 요약(원가 더함) — 같은 원천징수 · 같은 원가 · 비용 0 */
      if (!sold && rel(r.tax.liq, s2.liq) < 1e-9 && rel(r.tax.whtPaid, s2.wht) < 1e-9 && r.tax.whtPaid > 0) okL++;
      else check('분배금 원가 대조 ' + ul, false, [r.tax.liq, s2.liq, r.tax.whtPaid, s2.wht, sold]);
    }
    check('원천징수: 늘 보유 SMA = 원금 × 가격 비 × 누적 배수 = 그냥 보유 선 = 그냥 보유 요약 (TQQQ·QQQ·SPY·SOXL·TECL)', okW === nW, [okW, nW, wA, wB, wC]);
    check('분배금 원가: 엔진 장부 세후 청산 = 그냥 보유 요약 · 원천징수 금액 같음', okL === nW, [okL, nW]);
    /* 원천징수가 없으면(끔 · 자료 없음) 예전과 같은 값 — 그냥 보유 선 · SMA */
    {
      const q = M.ssExactRows('quarterly', '2010-03-31', '2025-12-31');
      const b0 = M.ssRun9({ initial: 10000, monthly: 500, raise: 0, rate: 0.04, qi0: 0, qi1: 1, ed: '2010-03-31', xd: '2025-12-31', rows: q }).bh.tqqq;
      const b1 = M.ssRun9({ initial: 10000, monthly: 500, raise: 0, rate: 0.04, qi0: 0, qi1: 1, ed: '2010-03-31', xd: '2025-12-31', rows: q, bhWht: 0 }).bh.tqqq;
      const b2 = M.ssRun9({ initial: 10000, monthly: 500, raise: 0, rate: 0.04, qi0: 0, qi1: 1, ed: '2010-03-31', xd: '2025-12-31', rows: q, bhWht: 0.15 }).bh.tqqq;
      check('그냥 보유: 원천징수 끔 = 예전 값(한 글자도 같음) · 켬 = 조금 작음', JSON.stringify(b0) === JSON.stringify(b1) && b2[b2.length - 1].value < b0[b0.length - 1].value && b2[b2.length - 1].value > b0[b0.length - 1].value * 0.98, [b0[b0.length - 1].value, b2[b2.length - 1].value]);
    }
    /* 중간에 뺀 돈(실제 거래내역)도 판 것 — 늘 보유 SMA · 비용 0 · 분배금 끔: 판 이익(원화) − 250만 원 × 22% 를 이듬해 5월 첫 거래일에 냄 (손 계산과 같음) */
    {
      TX.divY = null;
      const a = Dsim.d.indexOf('2016-03-01') >= 0 ? Dsim.d.indexOf('2016-03-01') : Dsim.d.findIndex(x => x >= '2016-03-01');
      let a2 = a; while (!(Dsim.px.qqq[a2] > smA[a2])) a2++;
      const t = Dsim.d.findIndex(x => x >= '2017-07-03'), b = Dsim.d.findIndex(x => x >= '2018-12-31');
      const sched = { byDate: new Map([[Dsim.d[t], -60000]]), byMonth: new Map(), list: [{ date: Dsim.d[t], amount: -60000 }] };
      const cp = M.ssCleanParams('sma', Object.assign({}, ALW, { ul: 'qqq', bga: 'qqq', tax: '22', wht: '0' }));
      const r = M.ssRunSma(Object.assign({ initial: 100000, monthly: 0, raise: 0, rate: 0, dd: true, ed: Dsim.d[a2], xd: Dsim.d[b], sched }, M.ssOptsSma(cp)));
      const st = i => i + (Dsim.d[i] < '2024-05-28' ? 2 : 1), P = i => M.DS.days[i].qqq;
      const sh0 = 100000 / P(a2), unit = 100000 * fxS(st(a2)) / sh0, q = 60000 / P(t), gain = 60000 * fxS(st(t)) - q * unit;
      const yT = +Dsim.d[st(t)].slice(0, 4), pay = Dsim.d.findIndex(x => x >= (yT + 1) + '-05-01'), want = Math.max(0, gain - 2500000) * 0.22 / fxS(pay);
      const tl = r.log.filter(l => l.action === 'TAX');
      check('중간에 뺀 돈의 양도세 = 손 계산 (판 이익 − 250만 원 × 22% · 이듬해 5월 첫 거래일)', r.tax && Math.abs(r.tax.paid - want) < 1e-6 * want && tl.length === 1 && tl[0].date === Dsim.d[pay] && want > 1000, [r.tax && r.tax.paid, want, tl.map(l => l.date), Dsim.d[pay]]);
      TX.divY = keepDiv;
    }
    /* 팔 것이 없어 못 낸 양도세(빚 · taxExt): 평가금 = −빚 · 낙폭 자료의 현금도 −빚 · 기록의 주식 평가금은 0(빚을 주식에서 빼지 않음) · TAX 행은 지금 든 것(현금) */
    {
      TX.divY = null;
      let a = Dsim.d.findIndex(x => x >= '2016-03-01'); while (!(Dsim.px.qqq[a] > smA[a])) a++;
      const t = Dsim.d.findIndex(x => x >= '2017-07-03'), b = Dsim.d.findIndex(x => x >= '2019-12-31');
      const sched = { byDate: new Map([[Dsim.d[t], -1e8]]), byMonth: new Map(), list: [{ date: Dsim.d[t], amount: -1e8 }] };
      const cp = M.ssCleanParams('sma', Object.assign({}, ALW, { ul: 'qqq', bga: 'qqq', tax: '22', wht: '0' }));
      const r = M.ssRunSma(Object.assign({ initial: 100000, monthly: 0, raise: 0, rate: 0, dd: true, ed: Dsim.d[a], xd: Dsim.d[b], sched }, M.ssOptsSma(cp)));
      const ext = r.tax && r.tax.ext, end = r.log[r.log.length - 1], tl = r.log.filter(l => l.action === 'TAX'), ld = r.dd[r.dd.length - 1];
      check('못 낸 양도세(빚): 평가금 = −빚 · 낙폭 자료 현금 = −빚 · 주식 평가금 0 · TAX 행 = 현금', ext > 1000 && Math.abs(r.points[r.points.length - 1].value + ext) < 1e-6 && Math.abs(ld.cash + ext) < 1e-6
        && Math.abs(end.stockVal) < 1e-9 && tl.length === 1 && tl[0].held === 'cash' && Math.abs(tl[0].stockVal) < 1e-9, [ext, r.points[r.points.length - 1].value, ld, end.stockVal, tl.map(l => [l.held, l.stockVal])]);
      TX.divY = keepDiv;
    }
    /* 그냥 보유 요약 = 선과 같은 길 (2026-11-28 검토 결함 — 예전 요약은 따로 날마다 셈: 달 중간 진입의 그달 적립 · 상장 전 원금이 선과 달랐음)
         · 환율 고정(자료 끔 → 1,300원) · 분배금 끔: 원가 = 선에 들어간 달러 = 그 종목 가격을 1로 바꾼 같은 선의 끝 값
           → 낼 양도세 = max(0, (끝 값 − 들어간 달러) × 1,300 − 250만) × 22% ÷ 1,300  (적립 · 달 중간 진입 · 상장 전 · 실제 거래내역 날짜) */
    {
      const keepFx = TX.fx, keepDivB = TX.divY, SAVE = {};
      for (const k of ['days', 'rows', 'idx', 'q', 'm', 'w', 'y', 'mIn', 'nfci', 'smaD', 'smaM', 'rsiD', 'rsiM', 'whtF', 'divY', 'fx']) SAVE[k] = M.DS[k];
      const cases = [['tqqq', '2010-03-15', '2025-11-20', 500, 0.03, null], ['spy', '1995-02-14', '2026-11-27', 300, 0, null], ['soxl', '1990-05-10', '2000-03-10', 200, 0, null],
        ['qqq', '2001-07-17', '2019-08-14', 1000, 0.05, null], ['tecl', '2009-01-02', '2024-06-12', 0, 0, [['2012-02-15', 5000], ['2015-11-03', 7000], ['2020-03-23', 20000], ['2024-06-12', 3000]]]];
      const runB = (key, d0, d1, mo, ra, lst) => {
        const sched = lst ? { byDate: new Map(lst), byMonth: new Map(), list: lst.map(([date, amount]) => ({ date, amount })) } : undefined;
        return M.ssRun9({ initial: 10000, monthly: mo, raise: ra, rate: 0, qi0: 0, qi1: 1, ed: d0, xd: d1, rows: M.ssExactRows('quarterly', d0, d1), sched, bhTax: { key, tax: 0.22 } });
      };
      let okP = 0, wP = 0;
      const real = cases.map(([key, d0, d1, mo, ra, lst]) => { M.DS.fx = null; M.DS.divY = null; return runB(key, d0, d1, mo, ra, lst); });
      const unit = {};
      cases.forEach(([key, d0, d1, mo, ra, lst], ci) => {
        M.ssInitData(SAVE.days.map(d => { const c = Object.assign({}, d); if (c[key] > 0) c[key] = 1; return c; }), null);
        M.DS.fx = null; M.DS.divY = null;
        const rc = runB(key, d0, d1, mo, ra, lst), cb = rc.bh[key];
        unit[ci] = cb[cb.length - 1].value;
      });
      Object.assign(M.DS, SAVE);
      cases.forEach(([key, d0, d1], ci) => {
        const r = real[ci], b = r.bh[key], V = b[b.length - 1].value, C = unit[ci];
        const want = Math.max(0, (V - C) * 1300 - 2500000) * 0.22 / 1300, got = r.bhTax && r.bhTax.due;
        const e = Math.abs(got - want) / Math.max(1, want); wP = Math.max(wP, e);
        if (e < 1e-9 && r.bhTax.end === V && want > 0) okP++; else check('그냥 보유 요약 길 ' + key + ' ' + d0, false, [got, want, V, C]);
      });
      check('그냥 보유 요약 = 선과 같은 길: 원가 = 가격 1 선의 끝 값 (적립·달 중간 진입·상장 전 SOXL·실제 거래내역 날짜 · ' + cases.length + '가지)', okP === cases.length, [okP, wP]);
      /* 넣은 돈: 그냥 보유 선에 실제로 들어간 달러(가격 1 선의 끝 값) = SMA 엔진 넣은 돈 = 9sig 넣은 돈 — 가격이 늘 있는 종목 (2026-11-28 · 예전엔 달 중간 진입이면 그냥 보유·9sig 만 한 달 치 더) */
      let okU = 0, nU = 0;
      cases.forEach(([key, d0, d1, mo, ra, lst], ci) => {
        if (key === 'soxl') return;
        nU++;
        const sched = lst ? { byDate: new Map(lst), byMonth: new Map(), list: lst.map(([date, amount]) => ({ date, amount })) } : undefined;
        const rs = M.ssRunSma(Object.assign({ initial: 10000, monthly: mo, raise: ra, rate: 0, ed: d0, xd: d1, sched }, M.ssOptsSma(M.ssCleanParams('sma', {}))));
        if (Math.abs(unit[ci] - rs.contributed) < 1e-6 && Math.abs(real[ci].contributed - rs.contributed) < 1e-6) okU++;
        else check('넣은 돈 ' + key + ' ' + d0, false, [unit[ci], rs.contributed, real[ci].contributed]);
      });
      check('넣은 돈: 그냥 보유 선에 들어간 달러 = SMA = 9sig (' + nU + '가지 · 달 중간 진입 포함)', okU === nU && nU === 4, [okU, nU]);
      check('그냥 보유 요약 시험 뒤 자료 되돌림', M.DS.days === SAVE.days && M.DS.fx === keepFx && M.DS.divY === keepDivB && M.DS.idx.size === Dsim.d.length);
    }
    /* 그냥 보유 · 적립 + 분배금 + 원천징수 + 양도세 = 늘 보유 SMA(실제 거래내역 날짜 적립 · 비용 0) — 엔진 장부(선입선출 · 묶음 나눔)와 같은 세후 청산 */
    {
      const lst = [['2012-02-15', 5000], ['2013-05-06', 3000], ['2016-11-09', 8000], ['2020-03-23', 20000], ['2022-10-13', 6000]];
      const sched = { byDate: new Map(lst), byMonth: new Map(), list: lst.map(([date, amount]) => ({ date, amount })) };
      let a = Dsim.d.findIndex(x => x >= '2011-03-01'); while (!(Dsim.px.qqq[a] > smA[a])) a++;
      const b = Dsim.d.lastIndexOf('2026-11-27') >= 0 ? Dsim.d.lastIndexOf('2026-11-27') : Dsim.d.length - 1;
      let okS = 0;
      for (const ul of ['tqqq', 'qqq', 'spy']) {
        const cp = M.ssCleanParams('sma', Object.assign({}, ALW, { ul, bga: ul, tax: '22', wht: '15' }));
        const r = M.ssRunSma(Object.assign({ initial: 100000, monthly: 0, raise: 0, rate: 0, dd: true, ed: Dsim.d[a], xd: Dsim.d[b], sched }, M.ssOptsSma(cp)));
        const r9 = M.ssRun9({ initial: 100000, monthly: 0, raise: 0, rate: 0, qi0: 0, qi1: 1, ed: Dsim.d[a], xd: Dsim.d[b], rows: M.ssExactRows('quarterly', Dsim.d[a], Dsim.d[b]), sched, bhWht: 0.15, bhTax: { key: ul, tax: 0.22 } });
        const v = r.points[r.points.length - 1].value, sold = r.log.some(l => l.action === 'EXIT' || l.action === 'TAX'), rel = (u, w2) => Math.abs(u - w2) / Math.max(1, Math.abs(w2));
        const t9 = r9.bhTax, liq9 = t9.end - t9.due;
        if (!sold && rel(v, t9.end) < 1e-9 && rel(r.tax.liq, liq9) < 1e-9 && rel(r.tax.whtPaid, t9.wht) < 1e-9 && t9.due > 0) okS++;
        else check('적립 + 세금 대조 ' + ul, false, [v, t9.end, r.tax.liq, liq9, r.tax.whtPaid, t9.wht, sold]);
      }
      check('그냥 보유 · 적립 + 분배금 원천징수 + 양도세 = 늘 보유 SMA 엔진 장부 (끝 값 · 세후 청산 · 원천징수 · TQQQ·QQQ·SPY)', okS === 3, okS);
    }
    /* 그냥 보유 · 중간에 뺀 돈 = 평균 단가로 판 것 · 그해 이익과 끝 해 이익을 따로 공제 (손 계산 · 분배금 끔 · 실제 환율) */
    {
      TX.divY = null;
      const a = Dsim.d.findIndex(x => x >= '2016-03-01'), t = Dsim.d.findIndex(x => x >= '2017-07-03'), b = Dsim.d.findIndex(x => x >= '2018-12-31');
      const sched = { byDate: new Map([[Dsim.d[t], -60000]]), byMonth: new Map(), list: [{ date: Dsim.d[t], amount: -60000 }] };
      const r9 = M.ssRun9({ initial: 100000, monthly: 0, raise: 0, rate: 0, qi0: 0, qi1: 1, ed: Dsim.d[a], xd: Dsim.d[b], rows: M.ssExactRows('quarterly', Dsim.d[a], Dsim.d[b]), sched, bhTax: { key: 'qqq', tax: 0.22 } });
      const st = i => Math.min(Dsim.d.length - 1, i + (Dsim.d[i] < '2024-05-28' ? 2 : 1)), P = i => M.DS.days[i].qqq;
      const n0 = 100000 / P(a), b0 = 100000 * fxS(st(a)), v = n0 * P(t), f = 60000 / v, realT = f * (v * fxS(st(t)) - b0), b1 = b0 * (1 - f), n1 = n0 - 60000 / P(t);
      const V = n1 * P(b), yT = +Dsim.d[st(t)].slice(0, 4), yB = +Dsim.d[st(b)].slice(0, 4);
      const dueK = (yT !== yB ? Math.max(0, realT - 2500000) * 0.22 + Math.max(0, V * fxS(st(b)) - b1 - 2500000) * 0.22 : Math.max(0, realT + V * fxS(st(b)) - b1 - 2500000) * 0.22);
      const want = dueK / fxS(b), got = r9.bhTax.due;
      check('그냥 보유 · 중간에 뺀 돈 = 손 계산 (평균 단가 · 해마다 공제 · ' + yT + '·' + yB + ')', yT !== yB && Math.abs(got - want) < 1e-9 * want && Math.abs(r9.bhTax.end - V) < 1e-9 * V && realT > 2500000, [got, want, r9.bhTax.end, V, realT]);
      TX.divY = keepDiv;
    }
    /* 적립 + 세금: 숫자가 이상하지 않음(NaN·음수 없음 · 세금 켬 ≤ 끔 · 세후 청산 ≤ 끝 금액) */
    {
      const cp0 = M.ssCleanParams('sma', Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8', cost: '0.25' }));
      const go = (tax, wht) => { const c = Object.assign({}, cp0, { tax, wht }); return M.ssRunSma(Object.assign({ initial: 10000, monthly: 500, raise: 0.03, rate: 0, dd: true, ed: '1995-01-03', xd: '2026-11-27' }, M.ssOptsSma(c))); };
      const r0 = go('0', '0'), r1 = go('22', '15'), f0 = r0.points[r0.points.length - 1].value, f1 = r1.points[r1.points.length - 1].value;
      check('적립 + 세금: 켬 < 끔 · 세후 청산 ≤ 끝 금액 · 낸 양도세 > 0 · 값이 모두 수', f1 < f0 && r1.tax.liq <= f1 + 1e-6 && r1.tax.paid > 0 && r1.points.every(pt => Number.isFinite(pt.value) && pt.value > 0) && r1.log.some(l => l.action === 'TAX'), [f0, f1, r1.tax]);
    }
    /* 분배금 자료 = 가격 자료의 분배락일 수정 계수 변화 — 상장 뒤 실제 일봉(data/etfcagr.json · 분할만 반영)로 확인 */
    {
      const J = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'etfcagr.json'), 'utf8')).series;
      const day = (x) => new Date(x * 864e5).toISOString().slice(0, 10);
      let nn = 0, bb = 0;
      const rows = fs.readFileSync(path.join(ROOT, 'data', 'stratsim', 'divs.csv'), 'utf8').split('\n').slice(1).filter(Boolean);
      for (const ln of rows) {
        const [d8, k, dvs, pcs] = ln.split(','), d = d8.slice(0, 4) + '-' + d8.slice(4, 6) + '-' + d8.slice(6, 8), S2 = J[k.toUpperCase()];
        const i = Dsim.d.indexOf(d); if (i < 1 || !S2) continue;
        let x = S2.d0; const m = {}; for (let j = 0; j < S2.c.length; j++) { if (j) x += S2.dd[j - 1]; m[day(x)] = S2.c[j]; }
        const dp = Dsim.d[i - 1]; if (!m[d] || !m[dp]) continue;
        const pk = M.DS.days[i][k], pk0 = M.DS.days[i - 1][k]; if (!(pk > 0 && pk0 > 0)) continue;
        const yy = 1 - (pk0 / m[dp]) / (pk / m[d]), y = +dvs / +pcs; nn++;
        /* 대조 일봉(etfcagr.json)은 소수 넷째 자리까지라, 분할을 거꾸로 반영해 1달러 아래가 된 옛 가격(ROM 2009년 $0.31 등)은 반올림만으로 계수 변화가 1e-4 ÷ 가격까지 흔들림 — 그만큼 더 봐줌 (2026-12-04) */
        if (Math.abs(yy - y) > Math.max(2e-4, 0.05 * y) + 1e-4 / Math.min(m[d], m[dp])) { bb++; if (bb < 4) check('분배금 ' + k + ' ' + d, false, [y, yy]); }
        if (nn >= 600) break;
      }
      check('분배금 자료 = 수정주가의 분배락일 계수 변화 (5% 안 · ' + nn + '건)', nn >= 300 && bb === 0, [nn, bb]);
      /* 원천징수 몫 g(ssDivShare) = 그날 평가금 중 분배금 몫 — 실제 종가(분할만 반영)로 따로 셈: 분배금 × (1 − 분배금 ÷ 전날 종가) ÷ 그날 종가 (0.1% 안) */
      let ng = 0, wg = 0;
      for (const ln of rows) {
        const [d8, k, dvs, pcs] = ln.split(','), d = d8.slice(0, 4) + '-' + d8.slice(4, 6) + '-' + d8.slice(6, 8), S2 = J[k.toUpperCase()], i = M.DS.idx.get(d);
        if (i == null || !S2) continue;
        let x = S2.d0; const m = {}; for (let j = 0; j < S2.c.length; j++) { if (j) x += S2.dd[j - 1]; m[day(x)] = S2.c[j]; }
        if (!m[d]) continue;
        const y = +dvs / +pcs, truth = +dvs * (1 - y) / m[d];
        wg = Math.max(wg, Math.abs(M.ssDivShare(k, i) / truth - 1)); ng++;
      }
      check('원천징수 몫 = 실제 종가로 셈한 그날 분배금 몫 (0.1% 안 · ' + ng + '건)', ng >= 300 && wg < 1e-3, [ng, wg]);
    }
  }
  /* ── ⑪ 국내 결제일 (SMB.krTab · 2026-12-07 사용자 요청 '한국 증권사(토스증권) 기준으로') ── */
  {
    const same = (a, b) => ['y', 'fx', 'k', 'u'].every(f => a[f].length === b[f].length && a[f].every((v, i) => v === b[f][i]));
    const first = (a, b) => { for (let i = 0; i < a.k.length; i++) if (a.k[i] !== b.k[i] || a.fx[i] !== b.fx[i] || a.u[i] !== b.u[i] || a.y[i] !== b.y[i]) return [i, a.u[i], a.k[i], a.fx[i], b.u[i], b.k[i], b.fx[i]]; return null; };
    const kD = krOf(D), kS = krOf(Dsim);
    check('국내 결제일: 엔진(krTab) = 독립 계산 — 실제 일봉 달력 모든 날 (' + D.d.length + '일 · 미국 결제일 · 국내 결제일 · 환율 · 귀속 해)', same(kD.eng, kD.ref), first(kD.eng, kD.ref));
    check('국내 결제일: 엔진 = 독립 계산 — 시뮬레이터 달력 1971~ (' + Dsim.d.length + '일 · 환율 자료 첫날(1990-01-03) 앞은 평일 규칙 · 첫 환율)', same(kS.eng, kS.ref) && kS.eng.fx[0] === Fx.v[0] && kS.eng.y[0] === 1971, first(kS.eng, kS.ref));
    const strD = Fx.d.map(dStr), kStr = SMB.krTab(D.d, strD, Fx.v);
    check('국내 결제일: 고시일을 문자열로 줘도 일수로 줘도 같음(프로그램은 문자열 · 화면은 일수)', same(kStr, kD.eng));
    const K1 = a => SMB.krTab(a, Fx.d, Fx.v), kk = a => K1(a).k.join(), yy = a => K1(a).y.join();
    /* 토스증권 안내: 2025년 귀속 = 결제일 12/31 · 판매일 12/29 까지 / 2026-07 공제율 공지: 7/29 장(한국시간 7/30 오전 8:50 까지) 매도 → 7/31 결제 · 그 뒤는 8월
       금감원 2026-07 유의사항 예: 7/27 체결 → 7/29 결제 · 7/31 체결 → 8/4 결제 · 5/29 체결 → 6/2 결제 / 2026-05 RIA: 5/27 장까지 → 5/29 결제 */
    check('국내 결제일: 토스증권·금감원 안내 날짜 그대로', kk(['2025-12-26', '2025-12-29', '2025-12-30', '2025-12-31']) === '2025-12-30,2025-12-31,2026-01-02,2026-01-05' && yy(['2025-12-29', '2025-12-30']) === '2025,2026' &&
      kk(['2026-07-27', '2026-07-29', '2026-07-30', '2026-07-31']) === '2026-07-29,2026-07-31,2026-08-03,2026-08-04' && kk(['2026-05-27', '2026-05-28', '2026-05-29']) === '2026-05-29,2026-06-01,2026-06-02' &&
      kk(['2024-12-27', '2024-12-30', '2024-12-31']) === '2024-12-31,2025-01-02,2025-01-03', [kk(['2025-12-26', '2025-12-29', '2025-12-30', '2025-12-31']), kk(['2026-07-27', '2026-07-29', '2026-07-30', '2026-07-31']), kk(['2026-05-27', '2026-05-28', '2026-05-29']), kk(['2024-12-27', '2024-12-30', '2024-12-31'])]);
    /* 결제 주기(체결일 기준 2017-09-05 부터 T+2 · 2024-05-28 부터 T+1) · 은행 휴일(콜럼버스 데이 2025-10-13 · 재향군인의 날 2025-11-11 화) · 한국 연휴(2025 추석 10/3~10/9) */
    const uu = a => K1(a).u.join();
    check('국내 결제일: 미국 결제 주기 T+3 → T+2 → T+1 · 은행 휴일 건너뜀 · 한국 연휴 뒤 첫 영업일', uu(['2009-12-28', '2011-12-27', '2017-09-01', '2017-09-05', '2024-05-24', '2024-05-28']) === '2009-12-31,2011-12-30,2017-09-07,2017-09-07,2024-05-29,2024-05-29' &&
      kk(['2009-12-28', '2011-12-27']) === '2010-01-04,2012-01-02' && yy(['2009-12-28', '2011-12-27']) === '2010,2012' &&
      uu(['2025-10-10', '2025-11-10']) === '2025-10-14,2025-11-12' && kk(['2025-10-10', '2025-11-10']) === '2025-10-15,2025-11-13' && uu(['2025-10-02']) === '2025-10-03' && kk(['2025-10-02']) === '2025-10-10' &&
      SMB.bankOnly('2025-10-13') && SMB.bankOnly('2025-11-11') && SMB.bankOnly('2029-11-12') && !SMB.bankOnly('2028-11-10') && !SMB.bankOnly('2025-10-06') && SMB.usSettle('2026-12-30') === '2026-12-31',
      [uu(['2009-12-28', '2011-12-27', '2017-09-01', '2017-09-05', '2024-05-24', '2024-05-28']), kk(['2009-12-28', '2011-12-27']), uu(['2025-10-10', '2025-11-10']), kk(['2025-10-10', '2025-11-10']), kk(['2025-10-02'])]);
    /* 해마다(자료 안): 12월 마지막 한국 영업일 L(= 그해 마지막 고시일) 앞에 미국 결제가 끝나는 마지막 매도일까지 그해 · 다음 거래일 매도는 다음 해 — 따로 셈 */
    { let okY = 0, nY = 0; const bad2 = [];
      for (let y = 2008; y <= +FX1.slice(0, 4) - 1; y++) {
        const L = strD.filter(x => x.slice(0, 4) === String(y)).pop(); let cut = null;
        for (let t = y + '-12-15'; t <= y + '-12-31'; t = dAdd(t, 1)) if (tdayT(t) && usSetT(t) < L) cut = t;
        let nx = cut; do nx = dAdd(nx, 1); while (!tdayT(nx));
        const r = K1([cut, nx]); nY++; if (r.y[0] === y && r.y[1] === y + 1 && r.k[0] <= L && r.k[1] > y + '-12-31') okY++; else bad2.push([y, L, cut, nx, r.k]);
      }
      check('국내 결제일: 해마다 12월 마지막 한국 영업일 전에 미국 결제가 끝나는 매도까지 그해 · 다음 거래일 매도는 다음 해 (2008~ ' + nY + '해)', okY === nY && nY >= 18, bad2.slice(0, 3)); }
    /* 자료 끝 뒤(아직 고시 전)는 평일 규칙 — 앞으로 10년 '그해 마지막 매도일'(자료가 늘어도 같은 날짜) */
    const fut = { 2026: '12-29', 2027: '12-29', 2028: '12-27', 2029: '12-27', 2030: '12-27', 2031: '12-29', 2032: '12-29', 2033: '12-28', 2034: '12-27', 2035: '12-27' };
    check('국내 결제일: 앞으로 10년 그해 귀속 마지막 매도일(2026 12/29 · 2028 12/27 · 2030 12/27 …) · 그 다음 거래일은 다음 해', Object.keys(fut).every(y => { const c = y + '-' + fut[y]; let nx = c; do nx = dAdd(nx, 1); while (!tdayT(nx)); const r = K1([c, nx]); return r.y[0] === +y && r.y[1] === +y + 1; }),
      Object.keys(fut).map(y => K1([y + '-' + fut[y]]).k[0]));
    /* 자료 구멍(첫 고시일이 14일 넘게 뒤) → 평일 규칙 · 환율은 그날까지의 마지막 값 — 연말에 자료가 빠져도 귀속 해가 넘어가지 않음 */
    { const hk = ['2026-12-01', '2026-12-28', '2027-02-01'], hc = [1300, 1310, 1320], r = SMB.krTab(['2026-12-29', '2026-12-30', '2027-01-28'], hk, hc), rn = SMB.krTab(['2026-12-29', '2026-12-30', '2027-01-28'], hk.map(SMB.dnum), hc);
      check('국내 결제일: 자료 구멍(14일 넘게 고시 없음)은 평일 규칙으로 · 환율은 그날까지의 마지막 값 · 14일 안이면 자료 그대로', r.k.join() === '2026-12-31,2027-01-04,2027-02-01' && r.y.join() === '2026,2027,2027' && r.fx.join() === '1310,1310,1320' && rn.k.join() === r.k.join() && rn.fx.join() === r.fx.join(), [r.k, r.y, r.fx]); }
    /* 해 마감 기록의 차익 = 그해 끝까지의 차익 — 그해 귀속 마지막 날에 바닥 분할매수 매도가 있어도(해 마감 뒤에 팜) 세액에 들어감
       (예전: 2022-11 시작 SOXL SMA 160 은 2022-12-27 바닥 매도 차익이 2022년 세액에서 빠졌음) · SOXL 화면 기본값 + 바닥 분할매수 · 시작일 3거래일마다 */
    { const SXc = (() => { const i = src.indexOf('var SXCFG = '); return new Function('return ' + src.slice(i + 12, src.indexOf('};', i) + 1))(); })();
      const pX = Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8' }, SXc.def), sr = SXc.src || {}, Y2 = {};
      SMB.used(SMB.knobs(pX)).concat(['soxx']).filter((k, i, a) => a.indexOf(k) === i).forEach(k => { Y2[k] = MBT.fromCagr(J.series[(sr[k] || k).toUpperCase()]); });
      const D2 = SMB.fromSeries(Y2), fx2 = MBT.fxFor(D2.d, Fx), kr2 = krOf(D2).eng, fv2 = SMB.firstValid(D2, pX), PR2 = SMBB.peRows(JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'semis', 'sox_fwd_ref.json'), 'utf8')), JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'semis', 'soxq_pe.json'), 'utf8')));
      const bo2 = { lv: SXc.bot.lv.split(',').map(x => -Math.abs(+x) / 100), tr: +SXc.bot.tr / 100, cap: +SXc.bot.pe, dd: SMBB.ddArr(D2, 'soxx', 252), pe: SMBB.peArr(D2, PR2.rows, 10) };
      let nRun = 0, nHit = 0, nBad2 = 0; const to2 = D2.d.indexOf('2026-12-04'), ex = [];
      for (let s2 = fv2; s2 < to2 - 60; s2 += (FULL ? 3 : 9)) {
        const R2 = SMBB.run(D2, pX, { from: s2, to: to2, capital: 1e5, mode: 'real', fee: 0.001, sec: 0.0000206, divTax: 0.15, intTax: 0.154, tax: { fx: i => fx2[i], method: 'fifo', kr: kr2 }, rows: true, bot: bo2 }); nRun++;
        for (const r of R2.rows) if ((r.s || []).some(x => x.bot) && r.i < to2 && kr2.y[r.i + 1] !== kr2.y[r.i]) nHit++;
        for (const T2 of R2.taxes) if (!T2.partial && (Math.abs(T2.gain - (R2.gain[T2.y] || 0)) > 1e-6 || Math.abs(T2.tax - Math.max(0, (R2.gain[T2.y] || 0) - SMB.DED) * SMB.RATE) > 1e-6)) { nBad2++; if (ex.length < 3) ex.push([D2.d[s2], T2.y, T2.gain, R2.gain[T2.y]]); }
      }
      const s22 = D2.d.indexOf('2022-11-11'), R22 = SMBB.run(D2, pX, { from: s22, to: to2, capital: 1e5, mode: 'real', fee: 0.001, sec: 0.0000206, divTax: 0.15, intTax: 0.154, tax: { fx: i => fx2[i], method: 'fifo', kr: kr2 }, rows: true, bot: bo2 });
      const d27 = R22.rows.find(r => D2.d[r.i] === '2022-12-27'), t22 = R22.taxes.find(t => t.y === 2022);
      check('해 마감 세액 = 그해 끝까지의 차익(그해 귀속 마지막 날의 바닥 분할매수 매도 포함) — SOXL 기본값 시작일 ' + nRun + '곳 · 마지막 날 바닥 매도 ' + nHit + '번 · 2022-11-11 시작: 2022-12-27 바닥 매도 차익이 2022년 세액에', nBad2 === 0 && nRun > 100 &&
        !!d27 && (d27.s || []).some(x => x.bot) && kr2.y[d27.i] === 2022 && kr2.y[d27.i + 1] === 2023 && !!t22 && t22.gain === R22.gain[2022] && t22.gain !== 0, [nBad2, ex, t22 && t22.gain, R22.gain[2022]]); }
    let thrown = false; try { SMB.krTab(D.d, [], []); } catch (e) { thrown = true; }
    check('국내 결제일: 환율 자료가 없으면 오류(조용히 틀린 값을 내지 않음)', thrown);
    check('국내 결제일: ②·⑧ 독립 검산이 국내 결제일 기준으로 돈 번 수 · 귀속 해가 미국 결제일 기준과 달라진 매도를 지나감', NKR >= 300 && NMOVED > 0, [NKR, NMOVED]);
    /* kr 를 넣으면 달라지고(환율 날짜) · 안 넣으면 예전 값 그대로 — 기본값 한 번 */
    { const a = SMB.firstValid(D, SMB.PRESET), o0 = { from: a, to: N - 1, capital: 1e5, mode: 'real', fee: 0.001, sec: 0.0000206, divTax: 0.15, intTax: 0, rows: false };
      const R0 = SMB.run(D, SMB.PRESET, Object.assign({ tax: { fx: i => fx[i], method: 'fifo' } }, o0)), R1 = SMB.run(D, SMB.PRESET, Object.assign({ tax: { fx: i => fx[i], method: 'fifo', kr: kD.eng } }, o0)), R2 = SMB.run(D, SMB.PRESET, Object.assign({ tax: { fx: i => fx[i], method: 'fifo', kr: null } }, o0));
      check('국내 결제일: kr 없음(null) = 예전 값 그대로 · kr 을 넣으면 낸 양도세가 달라짐(환율 날짜 · 귀속 해)', R0.final === R2.final && R0.taxPaid === R2.taxPaid && R1.taxPaid !== R0.taxPaid && R1.nSell === R0.nSell && Math.abs(R1.final / R0.final - 1) < 0.02, [R0.final, R1.final, R0.taxPaid, R1.taxPaid]); }
    /* 화면: 자료에 kr 을 붙여 엔진에 넘김 · 설명서 글 */
    check('국내 결제일: 화면(TQQQ·SOXL·SPXL · 3종)이 자료에 krTab 을 붙여 엔진에 넘김', src.indexOf('if (D.kr === undefined) D.kr = G.F ? SMB.krTab(D.d, G.F.d, G.F.v) : null;') > 0 && src.indexOf("method: S.tax, kr: D.kr } : null;") > 0 &&
      src.indexOf('D.kr = g.F ? SMB.krTab(D.d, g.F.d, g.F.v) : null;') > 0 && src.indexOf("kr: S.tax !== 'none' ? D.kr : null, bot: bo }") > 0 && src.indexOf('method: o.tax, kr: a.kr || null }') > 0);
  }
  console.log((bad ? 'FAIL ' : '') + 'sma200_test: ' + ok + '개 통과 · ' + bad + '개 실패 (시뮬레이터 대조 ' + n1 + '번 · 실전·세금 검산 TQQQ ' + runs + '번 · SOXL ' + runsX + '번 · SPXL ' + runsP + '번 · 시뮬레이터 세금 대조 ' + taxN + '번)');
  process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL 예외 ' + (e && e.stack || e)); process.exit(1); });
