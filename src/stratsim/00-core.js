/* ── [STRATSIM] 투자전략 시뮬레이터 · 00 기초 ──────────────────────────────
   자료 읽기 · 기간(주·월·분기·연) 묶음 · 이동평균/RSI · 금액·날짜 서식 · 슬라이더 눈금
   · 돈 가중 수익률(IRR) · 일별 최대 낙폭.  (빌드가 src/stratsim/*.js 를 한 IIFE 로 묶음)
   계산 규칙은 원본 Strategies Simulator(tqqq.networthcast.com)와 같게 맞춤 — 코드는 새로 씀 */

// 종목 열 순서: 행 = [날짜, tqqq, qqq, spy, qld, sso, spxl, sqqq, soxl, soxx, tecl, xlk, rom, ivv, voo, usd]
//   SOXL(반도체 지수 3배)·SOXX(반도체 지수 1배)는 2026-11-05 맨 뒤에 추가 — 앞 7종목의 순서·계산은 그대로(쓰지 않는 종목은 보유 0)
//   SOXL·SOXX 자료는 1994-05-04(필라델피아 반도체 지수 첫날)부터 · 그 전은 0(자료 없음)
//   TECL(기술주 섹터 지수 3배)·XLK(Technology Select Sector Index 1배)는 2026-11-27 맨 뒤에 추가 — 앞 9종목 그대로
//   XLK 상장(1998-12-22) 전 = 미국 IT·전자 장비 업종 총수익(파마-프렌치 BusEq × 0.94 · ETF 차트 비교 재현 식 · 2026-11-27 저녁 — 처음엔 나스닥 100) 1971-02-05 부터
//   · TECL = 그 XLK 재현 × 3(이어 붙이기 한도 안) 이라 TECL 도 1971-02-05 부터 (처음엔 1998-12-22 부터)
//   ROM(미국 기술주 지수 2배)·IVV·VOO(S&P 500 1배)는 2026-12-04 맨 뒤에 추가 — 앞 11종목 그대로 · 셋 다 1971-02-05 부터
//   (상장 전 = ROM ← IYW × 2 · IVV ← SPY · VOO ← S&P 500 배당 재투자 — ETF 차트 비교 재현 식 · ROM 상장 2007-02-01 · IVV 2000-05-19 · VOO 2010-09-09)
//   USD(다우존스 미국 반도체 지수 2배)는 2026-12-05 맨 뒤에 추가 — 앞 14종목 그대로 · 상장 2007-02-01 · 상장 전 = SOXX × 1.9 재현(← 필라델피아 반도체 지수)
//   이라 SOXL·SOXX 처럼 1994-05-04 부터(그 전 0 = 자료 없음) · 기초 지수가 달라(시가총액 가중 — 엔비디아 비중 큼) 재현 오차가 연 ±15%p 로 큼
const SS_ASSETS = ['tqqq', 'qqq', 'spy', 'qld', 'sso', 'spxl', 'sqqq', 'soxl', 'soxx', 'tecl', 'xlk', 'rom', 'ivv', 'voo', 'usd'];
const SS_COL = { tqqq: 1, qqq: 2, spy: 3, qld: 4, sso: 5, spxl: 6, sqqq: 7, soxl: 8, soxx: 9, tecl: 10, xlk: 11, rom: 12, ivv: 13, voo: 14, usd: 15 };
const SS_KEY_OF = ['date', 'tqqq', 'qqq', 'spy', 'qld', 'sso', 'spxl', 'sqqq', 'soxl', 'soxx', 'tecl', 'xlk', 'rom', 'ivv', 'voo', 'usd'];
// 레버리지 종목의 기초(비레버리지) 짝 — 버블 보험 기본 측정 종목
const SS_UNLEV = { tqqq: 'qqq', qld: 'qqq', sso: 'spy', spxl: 'spy', qqq: 'qqq', spy: 'spy', sqqq: 'qqq', soxl: 'soxx', soxx: 'soxx', tecl: 'xlk', xlk: 'xlk', rom: 'xlk', ivv: 'ivv', voo: 'voo', usd: 'soxx' };   // ROM 의 1배 짝은 이 자료에 없어 가장 가까운 기술주 1배 XLK · USD 도 같은 이유로 반도체 1배 SOXX
const SS_PERIOD_DAYS = { weekly: 5, monthly: 21, quarterly: 63, yearly: 252 };

// 전체 자료 (initData 가 채움)
const DS = {
  days: null,      // [{date, tqqq, qqq, spy, qld, sso, spxl, sqqq, soxl, soxx, tecl, xlk, rom, ivv, voo, usd}]
  rows: null,      // 같은 날들을 행 모양으로
  idx: null,       // Map 날짜 → days 위치
  q: null, m: null, w: null, y: null,  // 기간 마지막 거래일 행
  mIn: null,       // 기간 이름 → [기간 i 에 속한 월 행 위치들]
  nfci: null,      // 거래일마다 NFCI (발표 7일 뒤부터) — 없으면 NaN
  smaD: {}, smaM: {}, rsiD: {}, rsiM: {},
  taxRaw: null,    // 받은 세금 자료 { divs, fx } (ssSetTaxData)
  divY: null,      // 종목 → 날짜 위치마다 분배금 ÷ 전날 종가 (상장 뒤 실제 분배금 · 없으면 null)
  fx: null,        // 날짜 위치마다 원/달러 (없으면 null → ssFx 가 1,300원)
  whtF: {},        // '종목|원천징수율' → 날짜 위치마다 누적 원천징수 배수 (그냥 보유 선 · ssWhtFactor)
};

const ssDash = (d8) => d8.slice(0, 4) + '-' + d8.slice(4, 6) + '-' + d8.slice(6, 8);

// data/stratsim/prices.csv (날짜,qqq,tqqq,spy,qld,sso,spxl,sqqq,soxl,soxx,tecl,xlk,rom,ivv,voo,usd) → days
// tqqq 칸이 빈 날은 뺌 · 다른 종목 빈칸·읽을 수 없는 값은 0 (7·9·11·14열 예전 파일이면 없는 열은 0)
const SS_CSV_REST = ['spy', 'qld', 'sso', 'spxl', 'sqqq', 'soxl', 'soxx', 'tecl', 'xlk', 'rom', 'ivv', 'voo', 'usd'];   // 4~16번째 칸
function ssParsePrices(text) {
  const out = [];
  for (const ln of String(text).split(/\r?\n/)) {
    const c0 = ln.charCodeAt(0);
    if (!(c0 >= 48 && c0 <= 57)) continue;                     // 머리줄·빈 줄
    const c = ln.split(',');
    if (c[2] == null || c[2] === '') continue;
    const row = { date: ssDash(c[0]), qqq: parseFloat(c[1]), tqqq: parseFloat(c[2]) };
    SS_CSV_REST.forEach((k, j) => { row[k] = parseFloat(c[3 + j]) || 0; });
    out.push(row);
  }
  return out;
}

function ssParseNfci(text) {
  const out = [];
  for (const ln of String(text).split(/\r?\n/)) {
    if (!ln || ln.charCodeAt(0) < 48 || ln.charCodeAt(0) > 57) continue;
    const c = ln.split(',');
    out.push([ssDash(c[0]), parseFloat(c[1])]);
  }
  return out;
}

const ssRowOf = (d) => SS_KEY_OF.map((k) => d[k]);   // [날짜, tqqq, qqq, spy, qld, sso, spxl, sqqq, soxl, soxx, tecl, xlk, rom, ivv, voo, usd]

// 같은 기간(키)의 마지막 거래일만 남김 — 날짜 순서 그대로
function ssLastPer(days, keyOf) {
  const out = [];
  let prev = null;
  for (const d of days) {
    const k = keyOf(d.date);
    if (k === prev) out[out.length - 1] = ssRowOf(d);
    else { out.push(ssRowOf(d)); prev = k; }
  }
  return out;
}
const ssKeyM = (s) => s.slice(0, 7);
const ssKeyQ = (s) => s.slice(0, 5) + Math.ceil(+s.slice(5, 7) / 3);
const ssKeyY = (s) => s.slice(0, 4);
// 그 날이 속한 주(월요일 시작)의 월요일 날짜
function ssMonday(s) {
  const t = new Date(s + 'T00:00:00Z');
  const wd = t.getUTCDay();
  t.setUTCDate(t.getUTCDate() - (wd === 0 ? 6 : wd - 1));
  return t.toISOString().slice(0, 10);
}
// 그 주의 마지막 거래일인가 (다음 거래일이 다른 주면)
const ssWeekLast = (d, next) => !next || ssMonday(d) !== ssMonday(next);

// 기간 행 i 마다 그 기간에 들어오는 월 행 위치 (이전 기간 끝 < 월 ≤ 이 기간 끝)
function ssMonthsWithin(prows) {
  const mm = DS.m, out = new Array(prows.length);
  out[0] = [];
  let j = 0;
  while (j < mm.length && mm[j][0] <= prows[0][0]) j++;
  for (let i = 1; i < prows.length; i++) {
    const lst = [];
    while (j < mm.length && mm[j][0] <= prows[i][0]) lst.push(j++);
    out[i] = lst;
  }
  return out;
}

// NFCI: 관측일 + 7일(달력)부터 쓸 수 있고 다음 발표까지 유지
function ssAlignNfci(days, weekly) {
  const WEEK_MS = 7 * 86400000;
  const usable = weekly.map((w) => ({ from: new Date(Date.parse(w[0] + 'T00:00:00Z') + WEEK_MS).toISOString().slice(0, 10), val: w[1] }));
  let next = 0, latest = NaN;
  return days.map((day) => {
    for (; next < usable.length && usable[next].from <= day.date; next++) latest = usable[next].val;
    return latest;
  });
}

// ── 세금 자료 (2026-11-28 — 양도세 22% · 분배금 미국 원천징수 15% 선택) ──
// 분배금: data/stratsim/divs.csv (날짜,종목,주당 분배금,전날 종가 — 야후 상장 뒤 실제 분배금 · scripts/update_stratsim.py)
//   → DS.divY[종목] = 날짜 위치마다 '분배금 ÷ 전날 종가'(없으면 0). 가격 자료가 야후 수정주가(분배금 재투자)라 원천징수 몫만 따로 뺌
//   · 상장 전 재현 구간은 분배금 기록이 없음(사용자 결정 2026-11-28 — 상장 뒤 실제 분배금만)
// 원/달러: data/usdkrw.json (한국은행 매매기준율 · 1990-01-03 ~) → DS.fx[날짜 위치] = 그날 또는 그 전 마지막 값 · 첫 값 전 날 = 첫 값
//   (SMA 200 백테스트 엔진 SMB·자동매매 프로그램과 같은 규칙)
function ssParseDivs(text) {
  const out = [];
  for (const ln of String(text || '').split(/\r?\n/)) {
    const c0 = ln.charCodeAt(0);
    if (!(c0 >= 48 && c0 <= 57)) continue;
    const c = ln.split(','), dv = parseFloat(c[2]), pc = parseFloat(c[3]);
    if (!c[1] || !(dv > 0) || !(pc > 0)) continue;
    out.push({ date: ssDash(c[0]), k: c[1].trim().toLowerCase(), y: dv / pc });
  }
  return out;
}
function ssParseFx(j) {
  if (!j || !Array.isArray(j.c) || !Array.isArray(j.dd) || !Number.isFinite(+j.d0)) return null;
  const n = j.c.length, d = new Array(n);
  let x = +j.d0;
  for (let i = 0; i < n; i++) { if (i) x += j.dd[i - 1]; d[i] = new Date(x * 864e5).toISOString().slice(0, 10); }
  return { d, c: j.c.map(Number) };
}
// 받은 세금 자료를 지금 달력(DS.days)에 맞춤 — 자료를 다시 읽으면(ssInitData) 다시 맞춤
function ssSetTaxData(divs, fx) {
  DS.taxRaw = { divs: divs || null, fx: fx || null };
  ssAlignTax();
}
function ssAlignTax() {
  const R = DS.taxRaw;
  DS.divY = null; DS.fx = null; DS.whtF = {};   // 원천징수 배수 캐시도 새 분배금 자료로 다시
  if (!R || !DS.days) return;
  const N = DS.days.length;
  if (R.divs && R.divs.length) {
    DS.divY = {};
    for (const e of R.divs) {
      const i = DS.idx.get(e.date);
      if (i == null || SS_COL[e.k] == null) continue;   // 달력에 없는 날(휴장 차이) · 모르는 종목은 건너뜀
      (DS.divY[e.k] = DS.divY[e.k] || new Float64Array(N))[i] += e.y;
    }
  }
  if (R.fx && R.fx.d.length) {
    const F = R.fx, out = new Float64Array(N);
    let k = 0;
    for (let i = 0; i < N; i++) { const d = DS.days[i].date; while (k + 1 < F.d.length && F.d[k + 1] <= d) k++; out[i] = F.c[k]; }
    DS.fx = out;
  }
}
// 원/달러 — 자료가 없으면(받지 못함) 1,300원으로 셈하고 화면이 알림(DS.fx 없음)
const SS_FX_FALLBACK = 1300;
const ssFx = (i) => (DS.fx ? DS.fx[Math.max(0, Math.min(DS.fx.length - 1, i))] : SS_FX_FALLBACK);

function ssInitData(days, nfciWeekly) {
  DS.days = days;
  DS.rows = days.map(ssRowOf);
  DS.idx = new Map(days.map((d, i) => [d.date, i]));
  DS.q = ssLastPer(days, ssKeyQ);
  DS.m = ssLastPer(days, ssKeyM);
  DS.w = ssLastPer(days, ssMonday);
  DS.y = ssLastPer(days, ssKeyY);
  DS.mIn = { weekly: ssMonthsWithin(DS.w), monthly: ssMonthsWithin(DS.m), quarterly: ssMonthsWithin(DS.q), yearly: ssMonthsWithin(DS.y) };
  DS.nfci = nfciWeekly && nfciWeekly.length ? ssAlignNfci(days, nfciWeekly) : days.map(() => NaN);
  DS.smaD = {}; DS.smaM = {}; DS.rsiD = {}; DS.rsiM = {};
  DS.whtF = {};
  ssAlignTax();
}
const ssPeriodRows = (name) => (name === 'weekly' ? DS.w : name === 'monthly' ? DS.m : name === 'yearly' ? DS.y : name === 'quarterly' ? DS.q : null);

// 리밸런스 시점(%): 진입일 행 + (진입 + max(1,offset)) 거래일부터 기간 거래일 수 간격 (청산일 넘으면 멈춤)
function ssShiftRows(period, offset, entryDate, exitDate) {
  if (!DS.days) return [];
  const e = DS.idx.get(entryDate);
  if (e == null) return [];
  const step = SS_PERIOD_DAYS[period] || 63;
  const out = [DS.rows[e]];
  for (let k = e + Math.max(1, offset); k < DS.days.length; k += step) {
    if (exitDate && DS.days[k].date > exitDate) break;
    out.push(DS.rows[k]);
  }
  return out;
}
// 9sig 매주·매달·매 분기 행 = 진입일 행 + 그 사이 기간 끝(주·달·분기 마지막 거래일) 행 + 청산일 행
//   (2026-11-28 — 분기 번호로 고른 기간도 같은 규칙: ssRun9 가 rows 없이 불리면 이것으로 만듦)
function ssExactRows(period, entryDate, exitDate) {
  if (!DS.days) return [];
  const e = DS.idx.get(entryDate), x = DS.idx.get(exitDate);
  if (e == null || x == null || e >= x) return [];
  const src = ssPeriodRows(period) || DS.q;
  const out = [DS.rows[e]];
  for (const r of src) if (r[0] > entryDate && r[0] < exitDate) out.push(r);
  out.push(DS.rows[x]);
  return out;
}

// 9sig 매년 행 (2026-11-28 · 분기 번호·정확한 날짜 같은 규칙)
//   진입일 행 + 1년마다 기념일 행 + 청산일이 마지막 기념일 행 뒤면 청산일 행('현재 평가' = snapAt — 리밸런스 안 함)
//   기념일 = 진입일이 그달 마지막 거래일이면(분기 경계는 늘 그럼) 해마다 같은 달의 마지막 거래일,
//            아니면 같은 달·날(그달에 없는 날은 그달 마지막 날) 이하 마지막 거래일
//   · 그해 기념일이 자료에서 아직 오지 않았으면(같은 달이 덜 끝남 · 그 날이 자료 끝 뒤) 넣지 않음 · 기념일 행이 청산일이면 그 날 리밸런스로 끝
//   (예전 분기 번호 = 기념일 이하 마지막 '월말' 행 — 1989-12-29 진입이면 해마다 11월 말처럼 한 달 일찍 · 예전 정확한 날짜 = 달력 연말 행)
function ssAnnivRows(d0, d1) {
  const out = { rows: [], snapAt: -1 };
  if (!DS.days || !d0 || !d1) return out;
  const a = DS.idx.get(d0), b = DS.idx.get(d1), N = DS.days.length;
  if (a == null || b == null || a >= b) return out;
  const rows = [DS.rows[a]], p2 = (v) => String(v).padStart(2, '0'), ym = (s) => s.slice(0, 7);
  const y0 = +d0.slice(0, 4), m0 = +d0.slice(5, 7), dd = +d0.slice(8, 10);
  const monthEnd = ym(DS.days[a + 1].date) !== ym(d0);   // a < b 라 다음 거래일이 있음
  let j = a;
  for (let k = 1; ; k++) {
    const y = y0 + k, mm = String(y).padStart(4, '0') + '-' + p2(m0);
    let i = j;
    if (monthEnd) {
      while (i + 1 < N && ym(DS.days[i + 1].date) <= mm) i++;
      if (i + 1 >= N) break;                          // 그달이 자료에서 아직 안 끝남
      if (ym(DS.days[i].date) !== mm) continue;       // (그달 거래일이 없는 자료 — 없음)
    } else {
      const ann = mm + '-' + p2(Math.min(dd, new Date(Date.UTC(y, m0, 0)).getUTCDate()));
      while (i + 1 < N && DS.days[i + 1].date <= ann) i++;
      if (i + 1 >= N && DS.days[i].date < ann) break; // 그 날이 자료 끝 뒤 — 아직 안 옴
    }
    if (i > b) break;                                 // 청산일 뒤
    if (i === j) continue;                            // (1년 넘게 거래일이 없는 자료 — 없음)
    rows.push(DS.rows[i]); j = i;
    if (i === b) break;
  }
  if (j < b) { rows.push(DS.rows[b]); out.snapAt = rows.length - 1; }
  out.rows = rows;
  return out;
}
// 월말 행(DS.m) 중 날짜가 (after, upto] 인 위치 [lo, hi) — 이분 탐색 (어떤 행 목록에서도 '앞 행 뒤 ~ 이 행까지의 달')
function ssMonthSpan(after, upto) {
  const m = DS.m;
  const firstAfter = (d) => { let lo = 0, hi = m.length; while (lo < hi) { const mid = (lo + hi) >> 1; if (m[mid][0] <= d) lo = mid + 1; else hi = mid; } return lo; };
  return [firstAfter(after), firstAfter(upto)];
}

// 이동평균: 창 안 값이 모두 양수일 때만 (아니면 null)
function ssSma(vals, w) {
  const out = new Array(vals.length);
  let sum = 0, n = 0;
  for (let i = 0; i < vals.length; i++) {
    if (vals[i] > 0) { sum += vals[i]; n++; }
    if (i >= w && vals[i - w] > 0) { sum -= vals[i - w]; n--; }
    out[i] = n === w ? sum / w : null;
  }
  return out;
}
// 와일더 RSI (첫 값 = 1..w 차이 단순 평균, 그다음 지수 평활)
//   · 앞쪽 0(자료 없음 — SOXL·SOXX 1994-05 전)은 건너뛰고 첫 가격부터 셈 (2026-11-05 · 0 이 이어지는 구간을 'RSI 100 과열'로 읽지 않게
//     — 앞 7종목은 1971년부터 0 이 없어 예전과 같은 값 · SMA 200 백테스트 엔진 SMB.rsi 와 같은 식)
function ssRsi(vals, w) {
  const out = new Array(vals.length).fill(null);
  let s = 0;
  while (s < vals.length && !(vals[s] > 0)) s++;
  if (vals.length - s < w + 1) return out;
  let up = 0, dn = 0;
  for (let i = s + 1; i <= s + w; i++) { const d = vals[i] - vals[i - 1]; if (d > 0) up += d; else dn -= d; }
  up /= w; dn /= w;
  out[s + w] = dn === 0 ? 100 : 100 - 100 / (1 + up / dn);
  for (let i = s + w + 1; i < vals.length; i++) {
    const d = vals[i] - vals[i - 1];
    up = (up * (w - 1) + (d > 0 ? d : 0)) / w;
    dn = (dn * (w - 1) + (d < 0 ? -d : 0)) / w;
    out[i] = dn === 0 ? 100 : 100 - 100 / (1 + up / dn);
  }
  return out;
}
// 지표는 처음 쓸 때 계산해 둠 · 월 = 월말 거래일 값
function ssInd(kind, asset, w, monthly) {
  const store = kind === 'sma' ? (monthly ? DS.smaM : DS.smaD) : (monthly ? DS.rsiM : DS.rsiD);
  const key = asset + '_' + w;
  if (key in store) return store[key];
  if (!SS_COL[asset] || !(w > 0)) return (store[key] = null);
  if (monthly) {
    const dser = ssInd(kind, asset, w, false);
    return (store[key] = DS.m.map(r => { const i = DS.idx.get(r[0]); return i != null ? dser[i] : null; }));
  }
  const vals = DS.days.map(d => d[asset]);
  return (store[key] = kind === 'sma' ? ssSma(vals, w) : ssRsi(vals, w));
}

// ── 서식 ───────────────────────────────────────────────────────────────
// 금액: $10.00K · $1.234M · $256.4B (네 자리 유효)
const SS_MONEY_UNITS = [[1e12, 'T'], [1e9, 'B'], [1e6, 'M'], [1e3, 'K']];
function ssMoney(n) {
  const a = Math.abs(n), unit = SS_MONEY_UNITS.find((u) => a >= u[0]);
  let body;
  if (!unit) body = String(Math.round(a));
  else { const v = a / unit[0]; body = v.toFixed(v >= 100 ? 1 : v >= 10 ? 2 : 3) + unit[1]; }   // 네 자리 유효
  return (n < 0 ? '-$' : '$') + body;
}
// 축·짧은 금액: 끝 0 지움 ($10.00K → $10K)
function ssMoneyAxis(n) { return ssMoney(n).replace(/\.0+([KMBT])$/, '$1').replace(/(\.\d*?)0+([KMBT])$/, '$1$2'); }
// 3자리 유효 + K/M/B (기호 없음) — 히트맵 칸
function ssShort3(n) {
  if (!Number.isFinite(n) || n === 0) return '0';
  const a = Math.abs(n);
  let v = n, u = '';
  if (a >= 1e9) { v = n / 1e9; u = 'B'; } else if (a >= 1e6) { v = n / 1e6; u = 'M'; } else if (a >= 1e3) { v = n / 1e3; u = 'K'; }
  const av = Math.abs(v);
  return (av >= 100 ? v.toFixed(0) : av >= 10 ? v.toFixed(1) : v.toFixed(2)) + u;
}
// 최대 낙폭(0~100): −59.7% · 90% 넘으면 소수 4자리
const ssDD = (p) => (p > 0 ? '−' + p.toFixed(p > 90 ? 4 : 1) + '%' : '0.0%');
const ssPct = (v, d) => (v >= 0 ? '+' : '') + v.toFixed(d == null ? 1 : d) + '%';
// 날짜: 2023.2.12 · 분기: 1999년 1분기 · 표: 26.10.01
function ssDate(s) {
  if (!s || s.length < 10) return ssMonthLabel(s);
  return s.slice(0, 4) + '.' + (+s.slice(5, 7)) + '.' + (+s.slice(8, 10));
}
function ssMonthLabel(s) { return s && s.length >= 7 ? s.slice(0, 4) + '.' + (+s.slice(5, 7)) : (s || ''); }
const ssQLabel = (s) => s.slice(0, 4) + '년 ' + Math.ceil(+s.slice(5, 7) / 3) + '분기';
const ssLogDate = (s) => (s && s.length >= 10 ? s.slice(2, 4) + '.' + s.slice(5, 7) + '.' + s.slice(8, 10) : (s || ''));
function ssDDRange(a, b) {
  if (!a || !b) return '';
  const x = ssDate(a), y = ssDate(b);
  return x === y ? x : x + '–' + y;
}
const SS_HTML_ENT = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' };
const ssEsc = (s) => (s == null ? '' : String(s)).replace(/[&<>"]/g, (ch) => SS_HTML_ENT[ch]);

// ── 슬라이더 눈금 (위치 0~1000) ───────────────────────────────────────
// 초기 투자금: $100 ~ $1억 로그 눈금 + 금액대별 반올림
function ssPosToInitial(s) {
  if (s <= 0) return 0;
  const raw = Math.pow(10, 2 + (s / 1000) * 6);
  const unit = raw < 1e4 ? 100 : raw < 1e5 ? 1e3 : raw < 1e6 ? 1e4 : raw < 1e7 ? 1e5 : 1e6;
  return Math.round(raw / unit) * unit;
}
function ssInitialToPos(v) { return v <= 0 ? 0 : Math.round(((Math.log10(Math.max(v, 100)) - 2) / 6) * 1000); }
// 매달 적립: $50 ~ $100만 로그 눈금
const SS_M_LO = Math.log10(50), SS_M_SPAN = Math.log10(1e6) - Math.log10(50);
function ssPosToMonthly(s) {
  if (!Number.isFinite(s) || s <= 0) return 0;
  const raw = Math.pow(10, SS_M_LO + ((Math.min(s, 1000) - 1) / 999) * SS_M_SPAN);
  const unit = raw < 1500 ? 50 : raw < 1e4 ? 100 : raw < 1e5 ? 1000 : 10000;
  return Math.min(1e6, Math.round(raw / unit) * unit);
}
function ssMonthlyToPos(v) {
  if (!Number.isFinite(v) || v <= 0) return 0;
  const t = (Math.log10(Math.min(v, 1e6)) - SS_M_LO) / SS_M_SPAN;
  return Math.round(Math.max(1, Math.min(1000, 1 + t * 999)));
}
// 현금 이자율: 제곱 눈금 0~100%, 0.5% 단위
function ssPosToRate(s) {
  if (s <= 0) return 0;
  const t = Math.max(0, Math.min(1, s / 1000));
  return Math.round(t * t * 200) / 2;
}
function ssRateToPos(r) { return r <= 0 ? 0 : Math.round(Math.sqrt(Math.max(0, Math.min(100, r)) / 100) * 1000); }

// ── 수익률·낙폭 ──────────────────────────────────────────────────────
// 돈 가중 연수익률(IRR, %) — 이분법. 흐름 [{t(년), cf}] (넣은 돈 −, 마지막 평가액 +)
// 끝 시점 가치 Σ cf·(1+r)^(T−t) 가 0 이 되는 r — 현재가치(÷(1+r)^t)와 0 의 위치는 같지만 지수가 0 이상이라
// 50년 넘는 기간에도 넘치지 않음 (현재가치로 풀면 r≈−100% 끝에서 무한대가 나와 풀지 못하고 대략식으로 떨어졌음)
function ssIrr(flows) {
  if (!flows || flows.length < 2 || !flows.some((f) => f.cf > 0) || !flows.some((f) => f.cf < 0)) return null;
  let T = 0;
  for (const f of flows) if (f.t > T) T = f.t;
  const fv = (rate) => { let s = 0; for (const f of flows) s += f.cf * Math.pow(1 + rate, T - f.t); return s; };
  // 구간 [a, b] 를 반씩 줄임 — 연 −99.9999% ~ +100,000% (단 (1+b)^T 가 1e300 을 넘지 않게), 폭 1e−13 까지
  let a = -0.999999, b = Math.min(1000, Math.pow(10, 300 / Math.max(T, 1)) - 1), pa = fv(a);
  const pb = fv(b);
  if (pa === 0) return a * 100;
  if (pb === 0) return b * 100;
  // 부호는 곱이 아니라 직접 비교 (아주 작은 두 값의 곱은 0 으로 떨어져 부호가 틀림)
  if (!(Number.isFinite(pa) && Number.isFinite(pb)) || (pa > 0) === (pb > 0)) return null;
  for (let left = 200; left > 0 && b - a > 1e-13; left--) {
    const c = (a + b) / 2, pc = fv(c);
    if (!Number.isFinite(pc)) return null;
    if (pc === 0) return c * 100;
    if ((pc > 0) === (pa > 0)) { a = c; pa = pc; } else b = c;
  }
  return (a + b) / 2 * 100;
}
const SS_YEAR_MS = 365.25 * 86400000;
// d 이하 마지막 거래일 ('YYYY-MM-DD' 뒤에 붙은 시각 등은 무시) — 없으면 null
function ssDayOnOrBefore(d) {
  if (!d || !DS.days || !DS.days.length) return null;
  const s = String(d).slice(0, 10);
  if (DS.idx.has(s)) return s;
  let lo = 0, hi = DS.days.length - 1, at = null;
  while (lo <= hi) { const m = (lo + hi) >> 1; if (DS.days[m].date <= s) { at = DS.days[m].date; lo = m + 1; } else hi = m - 1; }
  return at;
}
// 넣은 돈의 흐름 [{t(년), cf, d(그 돈의 날짜)}] — 시작 −initial(d0) + 계산 엔진이 d1 의 값에 실제로 넣은 적립을 그 돈의 날짜로
// 적립 일정: 실제 거래내역(sched.list)이 있으면 그 날짜, 없으면 공식 ssSchedule(d0 뒤 달이 바뀐 첫 거래일 · 금액 = 매달 × (1+인상률)^(그해 − d0 해))
// mode — 어느 계산의 값인지 (d0 = 그 계산이 시작 금액을 넣은 날로 넘길 것):
//  'day'    SMA·사용자 코드(날마다 걷는 계산): 일정 날짜에 바로 들어감 → d0 < 날짜 ≤ d1 인 것 모두
//  'r9'     9sig·그냥 보유(ssRun9): 그달 월말 행을 처리할 때 넣되 가격은 일정 날짜 — 그달 일정 날짜가 거래일이 아니면(실제 거래내역 안전장치) 월말에 그달 금액
//           (공식 일정은 byMonth 도 일정 날짜와 같은 달만 — 달 중간 진입의 첫 달은 넣지 않음 · 2026-11-28 SMA 와 같은 돈)
//           → 그달 월말 ≤ d1 인 달 것 · final(그 계산의 마지막 행)이면 d1 이 달 중간이어도 그달 d1 까지의 일정 날짜 것도(ssRun9 tailDays)
//  'r9base' 현금 복리 선(같은 엔진의 base): 달마다 이자를 먼저 붙이고 그달 돈을 더함 = 그달 월말에 넣은 것 → 날짜는 월말(마지막 행의 덜 찬 달은 d1)
//  (예전 호출의 true = 'day')
function ssFlows(initial, monthly, raise, d0, d1, sched, mode, final) {
  const t0 = Date.parse(d0 + 'T00:00:00Z'), tOf = (d) => (Date.parse(String(d).slice(0, 10) + 'T00:00:00Z') - t0) / SS_YEAR_MS;
  const flows = [{ t: 0, cf: -initial, d: String(d0) }], add = (d, a) => flows.push({ t: tOf(d), cf: -a, d: String(d).slice(0, 10) });
  const m = mode === true ? 'day' : mode || 'r9';
  // 공식 일정은 거래일 사이로 만들어야 함 — 사용자 코드가 기록한 날짜가 거래일 모양이 아니어도(시각 붙음 등) 그 날 이하 마지막 거래일로
  const s = sched && sched.list ? sched : monthly > 0 ? ssSchedule(monthly, raise, d0, ssDayOnOrBefore(d1) || d1) : null;
  if (!s) return flows;
  if (m === 'day') {
    for (const r of s.list) if (r.date > d0 && r.date <= d1 && r.amount) add(r.date, r.amount);
    return flows;
  }
  const base = m === 'r9base', d1s = String(d1).slice(0, 10), byMk = new Map();
  for (const r of s.list) if (DS.idx.has(r.date)) { const mk = r.date.slice(0, 7); if (!byMk.has(mk)) byMk.set(mk, new Set()); byMk.get(mk).add(r.date); }
  for (const row of DS.m || []) {
    const me = row[0];
    if (me <= d0) continue;
    const mk = me.slice(0, 7), days = byMk.has(mk) ? [...byMk.get(mk)].sort() : null;
    if (me <= d1s) {
      if (days) { for (const d of days) { const a = s.byDate.get(d) || 0; if (a) add(base ? me : d, a); } }
      else { const a = s.byMonth.get(mk) || 0; if (a) add(me, a); }
      continue;
    }
    // 그달 월말이 d1 뒤 = d1 이 그달 중간: 마지막 행이면 그달 d1 까지의 일정 날짜 것만 (그 뒤 달은 없음)
    if (final !== false && days && mk === d1s.slice(0, 7)) for (const d of days) if (d <= d1s && d > d0) { const a = s.byDate.get(d) || 0; if (a) add(base ? d1s : d, a); }
    break;
  }
  return flows;
}
// 돈 가중 CAGR(%) — 못 풀면 (평가액/넣은 돈)^(1/년) − 1 · mode·final 은 ssFlows 와 같음
//  · 끝 평가액이 0 아래(SMA 세금: 팔 것이 없어 못 낸 양도세 빚이 남은 돈보다 많음 — 2026-11-28)면 −100%(넣은 돈을 모두 잃고 빚까지) — 예전엔 0% 로 보였음
function ssCagrMW(initial, monthly, raise, d0, d1, years, finalV, contributed, sched, mode, final) {
  if (!(years > 0)) return 0;
  if (finalV < 0) return -100;
  if (!(finalV > 0)) return 0;
  const flows = ssFlows(initial, monthly, raise, d0, d1, sched, mode, final);
  flows.push({ t: years, cf: finalV });
  const r = ssIrr(flows);
  if (r != null && Number.isFinite(r)) return r;
  const tc = contributed > 0 ? contributed : initial;
  return tc > 0 ? (Math.pow(finalV / tc, 1 / years) - 1) * 100 : 0;
}
// 최대 낙폭 추적: 값을 차례로 넣으면 '그때까지의 최고점 대비 가장 깊은 하락'(0~1)과 그 최고점·바닥의 표시를 기억
function ssPeakTracker() {
  let top = -Infinity, topAt = null;
  const worst = { pct: 0, from: null, to: null };
  return {
    worst,
    push(v, at) {
      if (v > top) { top = v; topAt = at; return; }
      if (top > 0) { const fall = Math.min(1, (top - v) / top); if (fall > worst.pct) { worst.pct = fall; worst.from = topAt; worst.to = at; } }   // 0 아래(빚)로 내려가도 낙폭은 100% 까지
    },
  };
}
// 기준점(ctrl: 날짜순, 그 날부터 다음 기준점 전까지 보유가 그대로) 의 첫날~마지막 날 사이 거래일마다 fn(그날 가격 행, 적용되는 기준점)
function ssEachHeldDay(ctrl, fn) {
  const first = ctrl[0].date, last = ctrl[ctrl.length - 1].date;
  let k = 0;
  for (const row of DS.days) {
    if (row.date < first) continue;
    if (row.date > last) return;
    while (k + 1 < ctrl.length && ctrl[k + 1].date <= row.date) k++;
    fn(row, ctrl[k]);
  }
}
// 일별 최대 낙폭 — 기준점[{date, shares, cash}] 사이엔 보유가 그대로, 매일 종가로 다시 평가
function ssDailyDD(ctrl, key) {
  const t = ssPeakTracker();
  if (ctrl && ctrl.length && DS.days) ssEachHeldDay(ctrl, (row, c) => {
    const px = row[key];
    if (!(px > 0)) return;
    const v = c.shares * px + c.cash;
    if (Number.isFinite(v) && v > 0) t.push(v, row.date);
  });
  return { pct: t.worst.pct, peakDate: t.worst.from, troughDate: t.worst.to };
}
// 여러 종목을 함께 들고 있을 때 — 기준점 [{date, h:{종목:주수}, cash}]
function ssDailyDDMulti(ctrl) {
  const t = ssPeakTracker();
  if (ctrl && ctrl.length && DS.days) ssEachHeldDay(ctrl, (row, c) => {
    const v = ssHeldValue(row, c);
    if (v != null) t.push(v, row.date);
  });
  return { pct: t.worst.pct, peakDate: t.worst.from, troughDate: t.worst.to };
}
// 기준점 c 를 그날 종가로 평가 — 낙폭·탐색기 지표가 쓰는 값 (못 쓰는 날은 null)
//  · 0 보다 크면 그대로 (예전과 같음 — 가격이 빠진 종목은 빼고 셈)
//  · 0 이하는 SMA 세금 빚(c.cash < 0 = 현금 − 못 낸 양도세)이 남은 돈보다 많은 날만 — 들고 있는 종목이 모두 그날 가격이 있을 때 (2026-11-28)
//    (빚이 없는데 0 인 날 = 가격이 빠진 날이라 예전처럼 건너뜀 — 가짜 100% 낙폭이 생기지 않게)
function ssHeldValue(row, c) {
  let v = c.cash || 0, miss = false;
  for (const k in (c.h || {})) { const q = c.h[k]; if (!(q > 0)) continue; const px = row[k]; if (px > 0) v += q * px; else miss = true; }
  if (!Number.isFinite(v)) return null;
  if (v > 0) return v;
  return (c.cash || 0) < 0 && !miss ? v : null;
}
// 값 시리즈의 최대 낙폭 (dates 가 있으면 고점·저점 날짜)
function ssSeriesDD(vals, dates) {
  const res = { pct: 0, peakIdx: -1, troughIdx: -1, peakDate: null, troughDate: null };
  if (!vals || vals.length < 2) return res;
  const t = ssPeakTracker();
  vals.forEach((v, i) => { if (Number.isFinite(v)) t.push(v, i); });
  res.pct = t.worst.pct;
  if (t.worst.from !== null) { res.peakIdx = t.worst.from; res.troughIdx = t.worst.to; }
  if (dates) { res.peakDate = dates[res.peakIdx] || null; res.troughDate = dates[res.troughIdx] || null; }
  return res;
}
// 사용자 전략 로그 → 일별 낙폭 기준점 (모든 행에 held·cash·shares 가 있어야)
function ssCustomCtrl(log) {
  if (!log || !log.length) return null;
  const num = (v) => typeof v === 'number' && Number.isFinite(v);
  const ctrl = new Array(log.length);
  for (let i = 0; i < log.length; i++) {
    const row = log[i];
    if (!row || typeof row.date !== 'string' || !num(row.cash)) return null;
    const asset = typeof row.held === 'string' ? row.held.toLowerCase() : '';
    if (asset === '') return null;
    const hold = {};
    if (asset !== 'cash') {
      if (!SS_COL[asset] || !num(row.shares)) return null;
      hold[asset] = row.shares;
    }
    ctrl[i] = { date: row.date, cash: row.cash, h: hold };
  }
  return ctrl;
}
// 실제 계좌 평가액의 낙폭 — 입출금은 빼고 (시간 가중 지수)
function ssFlowAdjDD(points, flows) {
  const res = { pct: 0, peakDate: null, troughDate: null };
  if (!points || points.length < 2) return res;
  const fl = flows || [];
  let fi = 0;
  while (fi < fl.length && fl[fi].date <= points[0].date) fi++;
  let idx = 1, peak = 1, pd = points[0].date;
  for (let i = 1; i < points.length; i++) {
    let f = 0;
    while (fi < fl.length && fl[fi].date <= points[i].date) f += fl[fi++].amount;
    const pv = points[i - 1].value;
    if (pv > 0 && isFinite(points[i].value)) idx *= Math.max(0, (points[i].value - f) / pv);
    if (idx > peak) { peak = idx; pd = points[i].date; }
    const dd = peak > 0 ? 1 - idx / peak : 0;
    if (dd > res.pct) { res.pct = dd; res.peakDate = pd; res.troughDate = points[i].date; }
  }
  return res;
}
// 오늘 들고 있는 것을 전 거래일 종가로 다시 계산 (전일 대비 배지)
function ssRepriceYesterday(hold, cash) {
  if (!DS.days || DS.days.length < 2) return null;
  const y = DS.days[DS.days.length - 2];
  let v = typeof cash === 'number' && isFinite(cash) ? cash : 0;
  for (const k of Object.keys(hold || {})) {
    if (!(hold[k] > 0)) continue;
    if (!(y[k] > 0)) return null;
    v += hold[k] * y[k];
  }
  return v;
}
function ssDayChange(today, yday) {
  if (typeof today !== 'number' || !isFinite(today) || today <= 0) return null;
  if (typeof yday !== 'number' || !isFinite(yday) || yday <= 0) return null;
  return { pct: (today - yday) / yday * 100, abs: today - yday };
}
