#!/usr/bin/env python3
"""디코딩 자본주의 회귀 테스트 (Playwright · Chromium)

검사 항목
  1. 모든 주소(홈 + routes.json 68개 + 영어 페이지)를 16개 화면 폭에서 열어
     가로 넘침(문서 폭 > 화면 폭)과 화면 밖으로 잘리는 요소(가로 스크롤 상자 안은 제외)를 찾음
  2. 콘솔 오류·페이지 스크립트 오류 0 (로컬에서 막히는 외부 Worker 호출의 CORS·네트워크 오류는 제외)
  3. 메뉴 항목 수(홈 + 도구 수) · 검색 결과 · 허브 카드 수(같은 그룹 도구 수)
  5. 나의 직업 수명 — 776개 직업·21분야 데이터·모델 방향·연구 순서·검색·순위·주소·공유
  4. 무한매수법 — 라오어 카페 원문 예시 숫자로 계산 엔진 검사, 기록 화면 그리기, 가이드북(23장 · 용어 31개 · 자동 숫자 · 장 열기 · 3-6 실제 일봉 백테스트 표)
     · 버전 V1.0~V3.0 엔진(tests/muhan_ver_test.js — 원문 주문표·LABU 2021·TQQQ 소진 횟수·V4 동등성·양도세) · 백테스트 화면(실행·보기 전환·표·상장 전)
     · 기록 화면 버전별 시작·기록·직접 입력 분할·화면 안 백테스트
     · 72루틴 시작일별 연평균 수익률·최대 낙폭 분포(tests/r72dist_test.js — [T72-DIST] R72D 순수 함수 · 카드 계산과 같음 · 문서 숫자 대조 · 나눠 실행)
  6. ETF 차트 비교 — 보기 2가지(시장가·기준가) · 기간(1M·3M·6M·YTD·1Y·MAX·기간설정) 기준일 · MAX = 가장 늦게 상장한 ETF 첫 거래일 ·
     기준 가격(1M~1Y·YTD = 기준일 종가 · MAX·기간설정 = 시작일 시가 · 끝 = 끝날 종가) · 국내 ETF 는 실제 거래 가격(수정주가 역산 아님) ·
     수익률·세금·재투자 수수료·CAGR·연환산·최대 낙폭·변동성 계산 · 표의 기준·끝 가격 · 표 정렬 · 수수료 입력 · 검색 · 최대 10개 · 국내·미국 지수 ·
     원화 환산 · 주소(#e=…) 복원 · 묶음 버튼 · 자료 없음 표시 · 영어판
     (로컬 검사는 Worker /etf 와 국내 분배 이력 묶음을 합성 자료로 대신해 숫자까지 맞춰 봄 — 네이버 수정주가의 반올림·조정 오차까지 넣어 역산하면 틀리게 만듦)
  7. --etf-audit (배포된 사이트 · 매일 Actions) — ETF 차트 비교 화면의 기준·끝 가격을 독립 출처의 실제 가격(네이버 일별 시세 · 야후 일봉)과 맞춰 봄
  8. 투자전략 시뮬레이터 — 계산 기준값(tests/stratsim_test.cjs · 고정 구간) · 라이브러리 써 보기(격리 Worker) · 분석 표 · 공유 링크 복원 ·
     9sig/SMA 과최적화 탐색기(탭·행 수 · '열기' 링크 숫자 일치) · TQQQ 장중 흐름
  9. 관리자 'TQQQ SMA 200 백테스트'(/tqqq-sma200/ · 2026-11-29 전 /sma200/) — 엔진(tests/sma200_test.cjs: 시뮬레이터와 끝 금액 차이 0 · 실전·양도세 독립 검산) ·
     화면(기본값 = 라이브러리 SMA 200 · 접는 설정 묶음 · 그래프 휠 확대 · 화면 숫자 = 엔진 · 표·CSV · '상장 전 포함' · 검증용 자료 = 투자전략 시뮬레이터) · 잠김(관리자 아니면 빈 화면)
     + 관리자 'SOXL SMA 160 백테스트'(/soxl-sma160/ · 같은 화면 코드 · 2026-11-05 'SOXL SMA 200'에서 이름·기본값 바꿈) — 기본값('SOXL SMA 160' = 시뮬레이터 라이브러리 #45) · 종목 칸 · 자료 칸(실전·상장 전 포함·검증용) ·
       화면 숫자 = 엔진 · 표·CSV · 하루 늦게 · 상장 전 포함(1995년 시작) · 설명서 · 저장 키가 TQQQ 화면과 따로(sx-set) · 예전 판 저장값 옮기기(pv 2)
     + 관리자 'SPXL SMA 200 백테스트'(/spxl-sma200/ · 같은 화면 코드 · 2026-12-05 셋째 전략 후보 L1) — 기본값('SPXL SMA 200' = 시뮬레이터 라이브러리 #47) · 종목 칸 · 첫날 2008-11-05 · 첫 매수 2009-06-23 ·
       화면 숫자 = 엔진 · 표·CSV · 하루 늦게 · 상장 전 포함 · 검증용 자료 = 시뮬레이터 · 설명서 · 저장 키 따로(sp-set) · 판이 다른 저장값(pv 1)
     + 관리자 '3종 SMA 백테스트'(/sma3-backtest/ · 2026-12-06) — 기본 1:1:1 · 첫날 2011-03-07 · 화면 결과 = Node 에서 따로 꾸린 계산(기본 · 2:0:1 · 따로 신고 · 바닥 분할매수 끔·하루 늦게·이동평균) ·
       칸·표·상관·그래프·CSV · 틀린 비율·저장값 → 기본값 · 상장 전 포함 · 설명서 · 넘침
 10. '72루틴 백테스트'(/72-backtest/ · 2026-12-06 공개) — 설정 = 프로그램 cfg72 · 화면 숫자 = 따로 돌린 MHV(프로그램과 같은 방식) · 표·CSV · 분포 · 상장 전 포함 · 체결 가정

사용법
  pip install playwright && python -m playwright install chromium
  python tests/run_regression.py              # 저장소 루트를 임시 서버로 띄워 검사
  python tests/run_regression.py --base https://d-capitalism.com/   # 배포된 사이트 검사
  python tests/run_regression.py --quick      # 화면 폭 4개만
  python tests/run_regression.py --base https://d-capitalism.com/ --etf-audit   # ETF 차트 비교 실제 가격 점검만
실패가 하나라도 있으면 종료 코드 1
"""
import re, argparse, hashlib, html, functools, http.server, json, os, shutil, socketserver, subprocess, sys, tempfile, threading, time, urllib.error, urllib.parse, urllib.request

from playwright.sync_api import sync_playwright
from playwright.sync_api import Browser as _PWBrowser

# [MEMORIAL] 사이트 공통 추모 팝업(assets/memorial/buffett.js · 2026-12-02 ~ 12-08 한국 시간)이 다른 검사의 누름·화면 밖 요소 검사를 가리지 않게
#   모든 검사 브라우저에서 끔(window.__dcNoMemorial) — 팝업 자체는 memorial_check 가 원래 함수(_NEW_CTX0)로 연 브라우저에서 켜고 확인
_NEW_CTX0 = _PWBrowser.new_context
# [RAWDATA] 로컬 검사(저장소 파일을 띄운 서버)에서는 화면이 GitHub main 의 최신 자료(raw.githubusercontent)를 받지 않고 이 저장소 파일을 받게 함
#   화면의 자료 받기(loadFile)는 같은 도메인 data/ 가 오래됐거나 못 받으면 raw.githubusercontent 의 main 최신 커밋을 씀
#   → 검사가 도는 20~30분 사이 자료 봇이 main 에 새 자료를 올리면 화면은 새 자료, 검사는 checkout 한 파일로 비교해 어긋남
#     (2026-12-30 03:01 UTC: 반도체 가격현황 화면 02:42 자료 vs 저장소 12-29 18:16 자료 → '화면이 받은 자료 ≠ data/semiprice.json')
#   검사하는 커밋 그대로를 보게 해서 결과가 그 시각 main 의 자료에 따라 달라지지 않게 함 (배포 사이트 검사 --base 에서는 그대로 둠)
LOCAL_DATA = None                     # 로컬 검사일 때 main() 이 저장소 data/ 경로를 넣음
RAW_DATA_RE = re.compile(r'^https://raw\.githubusercontent\.com/ETFMD/d-capitalism/main/data/([^?#]+)')
def _raw_from_local(route):
    m = RAW_DATA_RE.match(route.request.url)
    f = os.path.realpath(os.path.join(LOCAL_DATA, urllib.parse.unquote(m.group(1)))) if m else None
    hd = {'Access-Control-Allow-Origin': '*', 'Cache-Control': 'no-cache'}
    if not f or not f.startswith(os.path.realpath(LOCAL_DATA) + os.sep) or not os.path.isfile(f):
        return route.fulfill(status=404, headers=hd, body='')
    return route.fulfill(status=200, headers=hd, content_type='application/json', path=f)
def _new_ctx_no_memorial(self, *a, **k):
    c = _NEW_CTX0(self, *a, **k)
    c.add_init_script('window.__dcNoMemorial = 1;')
    if LOCAL_DATA:
        c.route(RAW_DATA_RE, _raw_from_local)
    return c
_PWBrowser.new_context = _new_ctx_no_memorial

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIDTHS = [320, 360, 375, 390, 412, 414, 430, 480, 600, 768, 820, 1024, 1280, 1366, 1440, 1920]
QUICK = [320, 390, 768, 1440]

# 광고·방문 분석 서버 (검사 브라우저에서 요청을 막음 — 애드센스 무효 트래픽·통계 오염 방지)
TRACK_RE = re.compile(r'^https?://([^/?#]*\.)?(googlesyndication\.com|doubleclick\.net|google-analytics\.com|googletagmanager\.com'
                      r'|googleadservices\.com|adtrafficquality\.google|fundingchoicesmessages\.google\.com|adservice\.google\.[a-z.]+'
                      r'|clarity\.ms|wcs\.naver\.(?:net|com))(:\d+)?([/?#]|$)', re.I)
# 이름에 이런 낱말이 든 서버로 나가는 요청이 TRACK_RE 에 안 걸리면 실패 → 사이트가 새 광고·분석 도구를 붙였을 때 놓치지 않게
TRACK_HINT = ('syndication', 'doubleclick', 'analytics', 'tagmanager', 'adservice', 'adtraffic', 'clarity', 'wcs.naver', 'fundingchoices')

OVERFLOW_JS = """() => {
  const vw = document.documentElement.clientWidth, out = [];
  const clipped = el => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
    const o = getComputedStyle(p).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden' || o === 'clip') return true; } return false; };
  for (const el of document.body.querySelectorAll('*')) {
    const r = el.getBoundingClientRect(); if (r.width === 0 || r.height === 0) continue;
    if (r.right <= vw + 1 && r.left >= -1) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    if (el.closest('[hidden],[aria-hidden="true"]')) continue;
    if (clipped(el)) continue;
    out.push((el.id ? '#' + el.id : el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/).slice(0, 2).join('.') : ''))
             + ' [' + Math.round(r.left) + '~' + Math.round(r.right) + ']');
    if (out.length >= 5) break;
  }
  return { sw: document.documentElement.scrollWidth, vw, out };
}"""

MUHAN_JS = """async () => {
  const E = window.MHE, R = [];
  const eq = (name, got, exp) => { const ok = JSON.stringify(got) === JSON.stringify(exp); R.push({ name, ok, got: ok ? undefined : got, exp: ok ? undefined : exp }); };
  const r2 = x => Math.round(x * 100) / 100;
  const S = o => Object.assign({ ticker: 'TQQQ', splits: 40, totalCapital: 20000, lowerLocLines: 8, lowerLocShares: 1 }, o);
  const pq = l => l.map(o => [o.label.replace(/\\s/g, ''), o.method, o.price, o.quantity]);
  const L = ps => ps.map(p => ['', 'LOC', p, 1]);
  if (!E) return [{ name: 'MHE 없음', ok: false }];
  // 카페 79263 (일반모드)
  eq('별% 4종', [E.starPercent('TQQQ', 20, 4), E.starPercent('TQQQ', 40, 4), r2(E.starPercent('SOXL', 20, 8.6)), r2(E.starPercent('SOXL', 40, 8.6))], [9, 12, 2.8, 11.4]);
  eq('별지점 38.30→39.37', E.priceAt(38.30, E.starPercent('SOXL', 20, 8.6)), 39.37);
  eq('1회매수금 19522/39', E.compute(S({}), [{ date: '2026-03-16', type: 'full_buy', price: 47.8, quantity: 10 }]).buyAmount, 500.56);
  eq('처음매수 617.89', pq(E.orders({ phase: '처음매수', buyAmount: 617.89 }, S({}), undefined, 45.93)), [['★처음매수', 'LOC', 51.44, 12]].concat(L([47.53, 44.13, 41.19, 38.61, 36.34, 34.32, 32.52])));
  eq('전반전 539.23', pq(E.orders({ phase: '전반전', buyAmount: 539.23, buyPoint: 78.11, avgPrice: 69.75, isFirstHalf: true, totalQuantity: 0 }, S({}), undefined, 75)), [['★별지점', 'LOC', 78.11, 3], ['평단가', 'LOC', 69.75, 4]].concat(L([67.40, 59.91, 53.92, 49.02, 44.93, 41.47, 38.51])));
  eq('후반전 568.50', pq(E.orders({ phase: '후반전', buyAmount: 568.50, buyPoint: 59.54, avgPrice: 66, isFirstHalf: false, totalQuantity: 0 }, S({}), undefined, 58)), [['★별지점', 'LOC', 59.54, 9]].concat(L([56.85, 51.68, 47.37, 43.73, 40.60, 37.90, 35.53, 33.44])));
  eq('매도 141주', pq(E.orders({ phase: '후반전', buyAmount: 0, buyPoint: 0, totalQuantity: 141, sellPoint: 59.55, limitSellPrice: 75.76 }, S({}), undefined, 58)), [['★쿼터매도', 'LOC', 59.55, 35], ['15%지정가', '지정가', 75.76, 106]]);
  // 카페 79264 (리버스모드)
  eq('리버스 쿼터매수 544.47', pq(E.orders({ phase: '소진모드', remainingCapital: 544.47 * 4, totalQuantity: 220 }, S({}), { starPrice: 48.62, isFirstDay: false }, 47)), [['★리버스매도', 'LOC', 48.62, 11], ['★쿼터매수', 'LOC', 48.61, 11]].concat(L([45.37, 41.88, 38.89, 36.29, 34.02, 32.02, 30.24, 28.65])));
  const sq = (n, q) => E.orders({ phase: '소진모드', remainingCapital: 0, totalQuantity: q }, S({ splits: n }), { starPrice: 50, isFirstDay: true }, 47)[0].quantity;
  eq('리버스 첫날 MOC 수량', [sq(40, 200), sq(40, 190), sq(40, 181), sq(40, 172), sq(20, 200), sq(20, 198)], [10, 9, 9, 8, 20, 19]);
  eq('쿼터매수 1주 불가 → MOC', pq(E.orders({ phase: '소진모드', remainingCapital: 100, totalQuantity: 200 }, S({}), { starPrice: 50, isFirstDay: false }, 47)), [['MOC매도', 'MOC', 0, 10]]);
  const t1 = E.nextT(39.5, 'reverse_sell', 40), t2 = E.nextT(t1, 'reverse_quarter_buy', 40);
  eq('T값 규칙', [E.nextT(7, 'full_buy', 40), E.nextT(7, 'half_buy', 40), r2(E.nextT(7, 'quarter_sell', 40)), E.nextT(8, 'limit_sell_buy_full', 40), E.nextT(8, 'limit_sell_buy_half', 40), Math.round(t1 * 1e6) / 1e6, Math.round(t2 * 1e6) / 1e6], [8, 7.5, 5.25, 3, 2.5, 37.525, 38.14375]);
  eq('단계 경계 40분할', [19.99, 20, 39, 39.01].map(t => E.compute(S({}), [], { tValue: t, avgPrice: 50, totalQuantity: 10 }).phase), ['전반전', '후반전', '후반전', '소진모드']);
  // 카페 53077 (큰수 매수)
  const st53 = { phase: '전반전', buyAmount: 1000, buyPoint: 41.34, avgPrice: 39.71, isFirstHalf: true, totalQuantity: 0 };
  eq('큰수 33.33 → 30주', pq(E.orders(st53, S({ bigNumPercent: 11.1 }), undefined, 30)), [['★큰수', 'LOC', 33.33, 30]].concat(L([32.25, 31.25, 30.3, 29.41, 28.57, 27.77, 27.02])));
  eq('큰수 34.48 → 29주', pq(E.orders(st53, S({ bigNumPercent: 14.9333 }), undefined, 30)).slice(0, 3), [['★큰수', 'LOC', 34.48, 29]].concat(L([33.33, 32.25])));
  // 모의 계산 (가이드북 3-1) — 리버스 진입·복귀가 일어나는지
  const G = window.mhGuideFill;
  if (G) {
    const P = G.simPaths(), sim = (k, n) => E.simulate(S({ splits: n }), P[k]);
    const d20 = sim('down', 20), v20 = sim('v', 20), v40 = sim('v', 40);
    eq('모의: 꾸준한 하락 20분할 소진일·리버스', [d20.exhaustDay, d20.reverse, d20.revDays > 0], [20, true, true]);
    eq('모의: V자 20분할 소진→복귀→회차 종료', [v20.exhaustDay > 0, v20.backs > 0, v20.endDay > 0], [true, true, true]);
    eq('모의: V자 40분할 소진 없이 종료', [v40.exhaustDay, v40.endDay > 0, v40.pnlPct > 0], [0, true, true]);
  } else R.push({ name: 'mhGuideFill 없음', ok: false });
  // 고가 체결 (3-6 백테스트) — 지정가만 장중 체결되면 ¾ 매도·¼ 남김(T×0.25), 같은 날 LOC 매수도 되면 '지정가+매수'
  const base = [50, 50, 49, 48];                                  // 처음매수 → 매수 2번 (평단 약 49)
  // ① 큰수(전날 종가 +5%)보다 높고 별지점보다 낮게 마감 → 매수·쿼터매도 없이 지정가만: ¾ 매도·¼ 남김
  const SB = S({ splits: 20, targetProfit: 15, bigNumPercent: 5 });
  const f1 = E.compute(SB, E.simulate(SB, base).txs);
  const c1 = Math.round((f1.starPrice - 0.5) * 100) / 100, b1 = E.simulate(SB, base.concat([c1]), base.concat([60])), l1 = b1.txs[b1.txs.length - 1];
  eq('고가 체결: 지정가만 → ¾ 매도·¼ 남김', [c1 > base[3] * 1.05, l1.type, l1.quantity, l1.price, E.compute(SB, b1.txs).totalQuantity],
     [true, 'limit_sell', f1.totalQuantity - Math.max(1, Math.floor(f1.totalQuantity / 4)), f1.limitSellPrice, Math.max(1, Math.floor(f1.totalQuantity / 4))]);
  // ② 별지점 이상 마감 + 고가가 지정가에 닿음 → 쿼터매도 + 지정가 → 보유 0 · 회차 종료
  const b4 = E.simulate(SB, base.concat([Math.round((f1.starPrice + 0.5) * 100) / 100]), base.concat([60]));
  eq('고가 체결: 쿼터매도 + 지정가 → 회차 종료', [b4.endDay, E.compute(SB, b4.txs).totalQuantity], [4, 0]);
  // ③ 고가가 지정가에 닿은 뒤 급락해 LOC 매수도 체결 → '지정가+매수' (T×0.25+1/0.5)
  const b2 = E.simulate(S({ splits: 20, targetProfit: 15 }), base.concat([47]), base.concat([60])), l2 = b2.txs[b2.txs.length - 1];
  eq('고가 체결: 지정가 + 종가 매수', [l2.type.indexOf('limit_sell_buy') === 0, l2.sellPrice, l2.sellQuantity > 0, l2.quantity > 0], [true, f1.limitSellPrice, true, true]);
  const b3 = E.simulate(S({ splits: 20, targetProfit: 15 }), base.concat([52]));
  eq('고가 없으면 종가로 판단 (지정가 미체결)', b3.txs.some(t => t.type === 'limit_sell'), false);
  // 여러 회차 백테스트: 매일 평가금 = 엔진 compute 결과와 일치
  const px = [], hx = []; for (let i = 0; i < 400; i++) { const p = 50 * Math.exp(0.35 * Math.sin(i / 23) + i / 900) ; px.push(Math.round(p * 100) / 100); hx.push(Math.round(p * 1.02 * 100) / 100); }
  const bt = E.backtest(S({ splits: 20 }), px, 20000, hx), c0 = bt.cycles[0];
  const s0 = E.simulate(S({ splits: 20, totalCapital: 20000 }), px.map(x => x * 50 / px[0]), hx.map(x => x * 50 / px[0]));
  const v0 = E.compute(S({ splits: 20, totalCapital: 20000 }), s0.txs);
  eq('백테스트: 회차 여러 번 · 첫 회차 평가금 일치', [bt.cycles.length > 2, Math.abs(bt.eq[c0.days] - v0.remainingCapital) < 0.01, bt.eq.filter(v => v == null).length], [true, true, 0]);
  return R;
}"""

MUHANBT_JS = """async () => {
  const W = ms => new Promise(r => setTimeout(r, ms)), R = [], ok = (name, c, info) => R.push({ name, ok: !!c, info });
  const res = () => window.MBTdebug && MBTdebug.R();
  for (let i = 0; i < 240 && !(res() && (!res().pre || res().pre.err)); i++) await W(250);
  const r = res(); if (!r) return [{ name: '백테스트 결과 없음 (60초)', ok: false, info: document.getElementById('mb-res') && document.getElementById('mb-res').innerText.slice(0, 200) }];
  ok('주소(#v=2.2&t=TQQQ…)로 조건 복원·자동 실행', r.S.ver === '2.2' && r.tk === 'TQQQ' && r.S.splits === 40 && r.S.target === 10, JSON.stringify([r.S.ver, r.tk, r.S.splits, r.S.target]));
  // 실행 기록: 실행만으로는 남지 않고 [📌 실행 기록에 저장]을 누른 것만 (같은 결과는 한 번만)
  const H = () => JSON.parse(localStorage.getItem('mbt-history') || '[]'), sb = () => document.getElementById('mb-save');
  const nA = H().length, sb0 = sb();
  ok('실행해도 실행 기록 자동 저장 안 함 · 저장 단추', nA === 0 && sb0 && !sb0.disabled && /실행 기록에 저장/.test(sb0.textContent), nA + ' ' + (sb0 && sb0.textContent));
  sb0.click(); await W(80); sb() && sb().click(); await W(80);
  ok('저장 단추 → 1건 저장 · 저장됨 표시 · 다시 눌러도 그대로', H().length === nA + 1 && sb().disabled && /저장됨/.test(sb().textContent) && H()[0].S.ver === '2.2' && document.querySelectorAll('#mb-hist .mb-hi').length === nA + 1, H().length + ' ' + sb().textContent);
  ok('핵심 숫자 6칸 · 버전 6개', document.querySelectorAll('#mb-res .mb-k').length === 6 && document.querySelectorAll('#mb-set .mb-ver').length === 6);
  ok('세금·수수료 포함 보기만 수수료·세금 계산 (미포함 보기는 0)', r.sn.fees > 0 && r.sg.fees === 0 && r.sg.tax === 0 && r.net.taxes.length > 0 && !r.gross.taxes.length, JSON.stringify([r.sn.fees, r.sg.fees, r.sn.tax]));
  ok('연도별 표', document.querySelectorAll('#mb-tb tbody tr').length >= 5);
  ok('상장 전: 재현을 붙였으면 오차 카드, 아니면 안내', (r.pre && r.pre.err && document.querySelector('.mb-pre')) || (!r.pre && /상장 전/.test(r.note || '')), r.pre ? JSON.stringify(r.pre.err) : r.note);
  const k0 = document.querySelector('#mb-res .mb-kpi').innerText;
  document.querySelector('#mb-res [data-view="gross"]').click(); await W(100);
  ok('보기 전환(미포함)', document.querySelector('#mb-res .mb-kpi').innerText !== k0);
  document.querySelector('#mb-res [data-tab="cycle"]').click(); await W(100);
  const nc = document.querySelectorAll('#mb-tb tbody tr').length;
  document.querySelector('#mb-res [data-tab="day"]').click(); await W(100);
  ok('사이클별·일자별 표', nc === r.gross.cycles.length && document.querySelectorAll('#mb-tb tbody tr').length === 50, nc + ' / ' + r.gross.cycles.length);
  document.querySelector('#mb-set [data-ver="1.0"]').click(); await W(50);
  document.querySelector('#mb-set [data-tk="SOXL"]').click(); await W(50);
  document.getElementById('mb-pre').checked = false; document.getElementById('mb-pre').dispatchEvent(new Event('change', { bubbles: true }));
  document.querySelector('#mb-set [data-act="run"]').click();
  for (let i = 0; i < 120 && !(res() && res().S.ver === '1.0' && res().tk === 'SOXL'); i++) await W(250);
  const r2 = res();
  ok('V1.0 SOXL 다시 실행 · 기본값(40분할·10%·큰수 15%) · 주소 갱신', r2.S.ver === '1.0' && r2.S.splits === 40 && r2.S.target === 10 && r2.S.big === 15 && /v=1\\.0/.test(location.hash) && /t=SOXL/.test(location.hash), location.hash);
  ok('다시 실행해도 자동 저장 안 함 · 저장 단추 다시 켜짐', H().length === nA + 1 && sb() && !sb().disabled, H().length);
  sb().click(); await W(80);
  ok('두 번째 결과 저장 → 2건 (새 것이 위) · 기록마다 무한매수법 시작 단추', H().length === nA + 2 && H()[0].S.ver === '1.0' && H()[0].tk === 'SOXL' && document.querySelectorAll('#mb-hist [data-hgo]').length === nA + 2, H().map(x => x.S.ver + x.tk).join(','));
  document.querySelector('#mb-hist [data-hdel="0"]').click(); await W(80);
  ok('지금 결과의 기록을 지우면 저장 단추가 다시 켜짐', H().length === nA + 1 && !sb().disabled, H().length);
  document.querySelector('#mb-set [data-ver="3.0"]').click(); await W(50);
  const rb = document.getElementById('mb-rebase');
  ok('V3.0: 손실이 커지면 1회 매수금 다시 정하기 (원문에 없음 표시 · 기본 꺼짐)', rb && !rb.checked && /원문에 없음/.test(rb.parentElement.textContent));
  if (rb) { rb.checked = true; document.querySelector('#mb-set [data-act="run"]').click(); }
  for (let i = 0; i < 120 && !(res() && res().S.ver === '3.0'); i++) await W(250);
  const r3 = res();
  ok('V3.0 다시 정하기 켬 → 계산 설정·주소(rb=1)', r3 && r3.S.ver === '3.0' && r3.S.rebase === true && r3.cfg.rebase === true && /rb=1/.test(location.hash), location.hash);
  ok('실제 자료 기본값: 계산 알림(1주 못 삼·액면 병합·밖에서 낸 세금) 없음', r3 && !r3.net.nob && !r3.net.rs && !r3.net.taxExt && r3.net.rows.every(x => x.cash > -1e-9), r3 && JSON.stringify([r3.net.nob, r3.net.rs, r3.net.taxExt]));
  return R;
}"""

MUHANV_JS = """async () => {
  const W = ms => new Promise(r => setTimeout(r, ms)), R = [], ok = (name, c, info) => R.push({ name, ok: !!c, info }), $ = q => document.querySelector(q);
  const click = q => { const e = $(q); if (!e) throw new Error('없음 ' + q); e.click(); }, fill = (q, v) => { const e = $(q); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); };
  try {
    ok('설정: 버전 6개 (V1.0~V4.0) · 50~100분할 단추 없음', document.querySelectorAll('[data-act="su-ver"]').length === 6 && !document.querySelector('[data-act="su-splits"][data-v="50"]'));
    ok('새 세션 기본 종목 SOXL (목표 20%)', MH.setup.ticker === 'SOXL' && !MH.setup.custom && MH.setup.target === '20' && $('[data-act="su-ticker"][data-v="SOXL"]').classList.contains('mh-btn-sel'), JSON.stringify([MH.setup.ticker, MH.setup.target]));
    fill('[data-in="su:cap"]', '20000'); fill('[data-in="su:target"]', '75');
    ok('목표 수익률 50% 초과(75%)도 시작하기 켜짐 (백테스트 범위 0.5~100%)', !$('[data-act="su-start"]').disabled, $('[data-in="su:target"]').getAttribute('max'));
    fill('[data-in="su:target"]', '100.5');
    ok('목표 수익률 100% 초과는 시작하기 꺼짐', $('[data-act="su-start"]').disabled);
    fill('[data-in="su:target"]', '20'); fill('[data-in="su:cap"]', '');
    click('[data-act="su-ver"][data-v="2.2"]'); await W(50);
    ok('V2.2 SOXL 기본값 (40분할 · R 12 · 큰수 15)', MH.setup.splits === 40 && MH.setup.target === '12' && MH.setup.big === '15', JSON.stringify(MH.setup));
    fill('[data-in="su:cap"]', '20000'); click('[data-act="su-start"]'); await W(300);
    let D = MHdebug.curD();
    ok('V2.2 세션 시작 → 처음 매수 주문', D.old && D.ver === '2.2' && D.st.phase === '처음매수' && (D.close == null || D.orders.some(o => o.tag === 'first')), D.st.phase + ' ' + D.orders.length);
    if (D.close != null) {
      click('[data-act="rec-open"]'); await W(200);
      ok('기록 시트 (주문표 줄마다 체결 체크)', MH.sheet && MH.sheet.kind === 'vrec' && MH.sheet.rows.length > 0);
      click('#mh-vr-save'); await W(200); D = MHdebug.curD();
      ok('기록 저장 → 오늘 기록 ✓', D.txs.length === 1 && D.recorded);
    }
    for (let i = 0; i < 80 && !/총수익률|받지 못/.test(($('#mh-bt') || {}).innerText || ''); i++) await W(250);
    ok('화면 안 백테스트 (V2.2 · 기간 단추 · 자세히 링크)', /총수익률/.test($('#mh-bt').innerText) && document.querySelectorAll('#mh-bt [data-act="bt-per"]').length === 5 && /muhan-backtest\\/#v=2\\.2/.test($('#mh-bt a').getAttribute('href')), ($('#mh-bt') || {}).innerText);
    {  // 카드 그래프: 총자산·그냥 보유 선 · 끝값 = 카드 숫자 · 보기(포함/미포함)를 바꾸면 선도 바뀜 · 수수료 0.25%
      const ln = () => [...document.querySelectorAll('#mh-bt .mh-bt-ch polyline')].map(p => p.getAttribute('points'));
      const r0 = Object.values(MHdebug.bt.cache).filter(x => x && x.st === 'ok' && x.ch)[0], l0 = ln();
      const endOk = r0 && Math.abs(r0.ch[MHdebug.bt.view === 'net' ? 'net' : 'gross'].slice(-1)[0] - (MHdebug.bt.view === 'net' ? r0.net : r0.gross).final) < 1e-6 && r0.ch.d.length === r0.ch.net.length && r0.ch.d[0] === r0.from;
      ok('카드 그래프 (총자산·그냥 보유 2선 · 끝값 = 최종 자산 · 날짜 수 = 자료)', l0.length === 2 && l0.every(p => p.split(' ').length >= 2) && endOk && /수수료 0\\.25%/.test($('#mh-bt').innerText), l0.length + ' ' + endOk);
      const vb = $('#mh-bt [data-act="bt-view"]:not(.mh-btn-sel)'); vb.click(); await W(150); const l1 = ln();
      ok('카드 그래프: 포함/미포함 보기 전환 → 총자산 선 바뀜 · 그냥 보유 그대로', l1.length === 2 && l1[1] !== l0[1] && l1[0] === l0[0]);
      $('#mh-bt [data-act="bt-view"]:not(.mh-btn-sel)').click(); await W(100);
      /* 보기를 바꾼 뒤 카드가 다시 그려질 때까지(바쁜 시험 PC 에선 0.1초가 모자람 — 2026-10-20) 가리키기를 되풀이 · 끝내 값이 안 나오면 아래에서 실패 */
      for (let i = 0; i < 40; i++) { const svg = $('#mh-bt .mh-bt-ch svg'), rc = svg.getBoundingClientRect();
        svg.dispatchEvent(new PointerEvent('pointermove', { bubbles: true, clientX: rc.left + rc.width / 2, clientY: rc.top + 20 })); await W(50);
        if (/^\\d{4}-\\d{2}-\\d{2} · \\$/.test($('#mh-bt .mh-bt-hv').textContent)) break; }
      ok('카드 그래프: 가리키면 그날 값', /^\\d{4}-\\d{2}-\\d{2} · \\$/.test($('#mh-bt .mh-bt-hv').textContent) && $('#mh-bt .mh-bt-cur').getAttribute('visibility') === 'visible', $('#mh-bt .mh-bt-hv').textContent);
    }
    {  // ⋮ 메뉴 글자 크기: 끌면 옆 %도 바로 · 화면 확대
      MH.menu = true; MHdebug.render(); const sl = $('.mh-menu [data-in="font"]');
      sl.value = '1.3'; sl.dispatchEvent(new Event('input', { bubbles: true })); await W(30);
      const t1 = $('#mh-font-v').textContent, z1 = document.getElementById('mh-root').style.zoom;
      sl.value = '1.15'; sl.dispatchEvent(new Event('input', { bubbles: true })); await W(30);
      const t2 = $('#mh-font-v').textContent;
      sl.value = '1'; sl.dispatchEvent(new Event('input', { bubbles: true })); await W(30);
      ok('글자 크기: 슬라이더를 옮기면 % 표시가 바로 바뀜 (130% · 115% · 100%)', t1 === '130%' && t2 === '115%' && $('#mh-font-v').textContent === '100%' && z1 === '1.3' && localStorage.getItem('muhan4-fontScale') === '1', [t1, t2, z1].join(' '));
      MH.menu = false; MHdebug.render();
    }
    MH.menu = true; MHdebug.render(); click('.mh-menu [data-act="ses-add"]'); await W(100);
    fill('[data-in="su:spc"]', '25'); fill('[data-in="su:cap"]', '20000'); click('[data-act="su-start"]'); await W(300);
    D = MHdebug.curD();
    ok('V4.0 분할 직접 입력 25 → 비추천 표시 · 주문표', !D.old && D.s.splits === 25 && /비추천/.test($('.mh-top').innerText) && (D.close == null || D.orders.length > 0), D.s.splits);
  } catch (e) { ok('기록 화면 흐름 오류', false, String(e && e.message)); }
  return R;
}"""

# 무한매수법 기록 화면 — 무한매수법 백테스트와 같은 세부 규칙·세금·수수료 (시작 화면·⋮ 메뉴·주문표·RSI 대기·재시작·카드 계산 조건)
MUHANOPT_JS = """async () => {
  const W = ms => new Promise(r => setTimeout(r, ms)), R = [], ok = (name, c, info) => R.push({ name, ok: !!c, info }), $ = q => document.querySelector(q), $$ = q => [...document.querySelectorAll(q)];
  const click = q => { const e = $(q); if (!e) throw new Error('없음 ' + q); e.click(); }, fill = (q, v) => { const e = $(q); if (!e) throw new Error('없음 ' + q); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); };
  const st = () => MHdebug.store, ses = () => st().sessions.filter(x => x.id === st().activeSessionId)[0];
  const cf0 = window.confirm; window.confirm = () => true;
  try {
    // ① 시작 화면 세부 규칙 — 버전마다 백테스트와 같은 칸
    const has = a => !!$('[data-act="' + a + '"]');
    const kinds = {};
    for (const v of ['1.0', '2.1', '2.2', '3.0', '4.0']) {
      click('[data-act="su-ver"][data-v="' + v + '"]'); await W(40); if (!MH.setup.more) { click('[data-act="su-more"]'); await W(40); }
      kinds[v] = { ao: !!$('[data-in="su:avgOff"]'), money: has('su-money'), restart: has('su-restart'), rebase: has('su-rebase'), ideal: has('su-ideal'), tround: has('su-tround'), nobig: has('su-nobig'), fee: has('su-fee'), tax: has('su-tax'), divs: has('su-divs') };
    }
    const want = { '1.0': [1,1,1,0,1,0,0], '2.1': [1,1,1,0,1,0,0], '2.2': [0,1,1,0,1,1,0], '3.0': [0,0,1,1,1,1,0], '4.0': [0,0,0,0,0,0,1] };
    const badK = Object.keys(want).filter(v => { const k = kinds[v], w = want[v]; return [k.ao, k.money, k.restart, k.rebase, k.ideal, k.tround, k.nobig].map(Number).join() !== w.join() || !k.fee || !k.tax || !k.divs; });
    ok('시작 화면 세부 규칙 칸 = 백테스트와 같음 (평단 괴리율 V1.0~V2.1 · 단리 V1.0~V2.2 · RSI V1.0~V3.0 · 다시 정하기 V3.0 · 정액 V1~V3 · T 반올림 V2.2/V3.0 · 큰수 미사용 V4.0 · 세금·수수료 모두)', badK.length === 0, JSON.stringify(kinds));
    // ② V2.1 + 모든 선택으로 시작 → 세션 설정 · 계산 설정(vcfg) · 카드 조건(btOpts)
    click('[data-act="su-ver"][data-v="2.1"]'); await W(40); if (!MH.setup.more) { click('[data-act="su-more"]'); await W(40); }
    fill('[data-in="su:avgOff"]', '-1.5'); click('[data-act="su-money"][data-v="simple"]'); await W(20); click('[data-act="su-restart"][data-v="rsi"]'); await W(20); click('[data-act="su-ideal"][data-v="1"]'); await W(20);
    click('[data-act="su-fee"][data-v="0.1"]'); await W(20); click('[data-act="su-method"][data-v="avg"]'); await W(20); click('[data-act="su-harv"][data-v="1"]'); await W(20); click('[data-act="su-divs"][data-v="0"]'); await W(20);
    fill('[data-in="su:avgOff"]', '25'); const disA = $('[data-act="su-start"]').disabled; fill('[data-in="su:avgOff"]', '-1.5');
    fill('[data-in="su:cap"]', '20000');
    const sum = ($('.mh-sumore') || {}).innerText || '';
    { const w = $('.mh-sumore'), h = w && w.querySelector(':scope > button.mh-acc-h[data-act="su-more"]'), t = h && h.querySelector('.inc-sec-t'), v = h && h.querySelector('.inc-sec-v'), a = h && h.querySelector('.acc-arrow');
      const bar = t && getComputedStyle(t, '::before');   /* 2026-10-24 사용자 지정: 종합소득세 계산기와 같은 공통 아코디언 모양 */
      ok('세부 규칙 접기 단추 = 공통 아코디언 모양 (왼쪽 파란 막대 · 요약(기본값과 다르면 파란색) · 둥근 ▼ · 펼침 = is-open·aria-expanded·▲)', !!(h && t && v && a && w.classList.contains('mh-acc') && w.classList.contains('is-open') && h.getAttribute('aria-expanded') === 'true'
        && bar.width === '3px' && bar.backgroundColor === 'rgb(49, 130, 246)' && getComputedStyle(a).borderRadius === '50%' && v.classList.contains('on')
        && getComputedStyle(a).transform !== 'none' && w.querySelector('.mh-acc-in [data-act="su-fee"]')), h && h.outerHTML.slice(0, 160)); }
    ok('세부 규칙 요약 (기본값과 다른 것) · 범위 밖 평단 괴리율이면 시작하기 꺼짐', disA && /평단 괴리 −1\\.5%/.test(sum) && /단리/.test(sum) && /RSI 60 이하/.test(sum) && /정액/.test(sum) && /수수료 0\\.1%/.test(sum) && /이동평균/.test(sum) && /연말 절세/.test(sum) && /분배금 끔/.test(sum), sum.slice(0, 200));
    click('[data-act="su-start"]'); await W(300);
    /* 시작한 세션(SOXL)의 시세 받기가 다 끝난 뒤 — 시작 화면에선 시세를 받지 않음 · 주문표(정액) 확인 · 뒤늦은 응답이 ④ 합성 시세를 덮지 않게 */
    for (let i = 0; i < 120 && !(MH.market.SOXL && MH.market.SOXL.prices.length && !MH.loading); i++) await W(250); await W(2500);
    for (let i = 0; i < 40 && MH.loading; i++) await W(250);
    MHdebug.render(); await W(50);
    let s = ses().settings, c = MHdebug.vcfg(s), o = MHdebug.btOpts(s);
    ok('시작 → 세션 설정에 세부 규칙·세금·수수료 저장', s.version === '2.1' && s.avgOff === -1.5 && s.money === 'simple' && s.restart === 'rsi' && s.ideal === true && s.btFee === 0.1 && s.btMethod === 'avg' && s.btHarvest === true && s.btDivs === false && s.btTax !== false && s.cycleNo === 1 && s.base === 20000, JSON.stringify(s));
    ok('계산 설정(vcfg)·카드 조건(btOpts) = 백테스트 cfgOf 와 같은 값', c.avgOff === -1.5 && c.money === 'simple' && c.restart === 'rsi' && c.ideal === true && !c.rebase && o.fee === 0.1 && o.tax && o.method === 'avg' && o.harvest && !o.divs, JSON.stringify([c, o]));
    let D = MHdebug.curD();
    ok('시작한 세션 시세 받음 (주문표 기준 전날 종가)', D.close != null, [!!MH.market.SOXL, MH.loading]);
    if (D.close != null) {
      const fr = D.orders.filter(x => x.tag === 'first')[0];
      ok('정액(소수 주) 주문표 — 처음 매수 = (처음 원금 ÷ 분할) ÷ 주문가 · 하방 LOC 없음 · 설명', fr && Math.abs(fr.quantity - (20000 / 40) / fr.price) < 1e-9 && fr.quantity % 1 !== 0 && D.orders.length === 1 && /정액 주문\\(소수 주\\)/.test(($$('.mh-card').filter(x => /오늘의 주문/.test(x.innerText))[0] || {}).innerText || ''), fr && [fr.quantity, fr.price]);
      click('[data-act="rec-open"]'); await W(200);
      const step = $('[data-in^="vr:"][data-in$=":fq"]'); ok('기록 시트: 정액이면 수량 소수 입력 (step any)', MH.sheet && MH.sheet.ideal && (!step || step.getAttribute('step') === 'any'), step && step.getAttribute('step'));
      MH.sheet = null; MHdebug.render();
    }
    // ③ ⋮ 메뉴 — 같은 선택을 시작한 뒤에도 바꿈
    MH.menu = true; MHdebug.render(); await W(50);
    const mt = ($('.mh-menu') || {}).innerText || '';
    ok('⋮ 메뉴에 세부 규칙·세금·수수료', ['평단 LOC 괴리율', '1회 매수금', '새 사이클 시작', '주문 수량', '백테스트 카드', '양도소득세', '연말 절세', '분배금 받기'].every(k => mt.includes(k)) && !mt.includes('T값 반올림') && !mt.includes('다시 정하기'), mt.slice(0, 120));
    click('.mh-menu [data-act="m-money"][data-v="compound"]'); await W(60); MH.menu = true; MHdebug.render();
    click('.mh-menu [data-act="m-ideal"][data-v="0"]'); await W(60); MH.menu = true; MHdebug.render();
    fill('#mh-m-avgoff', '2'); click('.mh-menu [data-act="ap-avgoff"]'); await W(60); MH.menu = true; MHdebug.render();
    click('.mh-menu [data-act="tg-bttax"]'); await W(60); MH.menu = true; MHdebug.render();
    fill('#mh-m-btfee', '0.33'); click('.mh-menu [data-act="ap-btfee"]'); await W(60); MH.menu = true; MHdebug.render();
    s = ses().settings; o = MHdebug.btOpts(s);
    ok('⋮ 메뉴로 바꾸기 (복리 · 1주 · 평단 괴리 +2% · 양도세 빼기 · 수수료 0.33%)', s.money == null && s.ideal == null && s.avgOff === 2 && o.tax === false && o.fee === 0.33 && !o.harvest && o.method === 'fifo', JSON.stringify(s));
    const a0 = $('.mh-menu a[href*="muhan-backtest/#"]'), href = a0 ? a0.getAttribute('href') : '';
    ok('⋮ 메뉴 \\'이 설정으로 백테스트\\' 주소에 세부 규칙·세금·수수료', /ao=2(&|$)/.test(href) && /r=rsi/.test(href) && !/m=simple/.test(href) && !/id=1/.test(href) && /fe=0\\.33/.test(href) && /tx=0/.test(href) && /dv=0/.test(href), href);
    click('.mh-menu [data-act="m-money"][data-v="simple"]'); await W(60);
    MH.menu = true; MHdebug.render(); fill('#mh-m-cap', '25000'); click('.mh-menu [data-act="ap-cap"]'); await W(60);
    s = ses().settings; let C = MHdebug.vCompute(s, [], null);
    ok('원금 바꾸기(추가 입금) → 단리 기준 처음 원금도 같은 만큼 · 1회 = 처음 원금 ÷ 분할', s.totalCapital === 25000 && s.base === 25000 && Math.abs(C.buyAmount - 25000 / 40) < 0.01, JSON.stringify([s.totalCapital, s.base, C.buyAmount]));
    MH.menu = false; MHdebug.render();
    // ④ 새 사이클 RSI 60 이하 — 첫 사이클은 바로 · 다음 사이클부터 와일더 RSI(14) > 60 이면 대기 (합성 시세로 두 경우 모두)
    const mk0 = MH.market.SOXL;
    const synth = up => { const L = []; let d = new Date(Date.UTC(2026, 0, 2)), x = 50;
      for (let i = 0; i < 120; i++) { while (d.getUTCDay() % 6 === 0) d.setUTCDate(d.getUTCDate() + 1); x = x * (up ? 1.01 : 0.99); L.push({ date: d.toISOString().slice(0, 10), close: Math.round(x * 100) / 100 }); d.setUTCDate(d.getUTCDate() + 1); }
      return { ticker: 'SOXL', long: L, prices: L.slice(-25).map(z => ({ date: z.date, close: z.close, dayHigh: z.close })), quote: null }; };
    const gate = async (up, no) => { MH.market.SOXL = synth(up); ses().settings = Object.assign({}, ses().settings, { cycleNo: no }); ses().transactions = []; MHdebug.render(); await W(60);
      const D2 = MHdebug.curD(); return { wait: !!(D2.gate && D2.gate.wait), first: !!(D2.gate && D2.gate.first), rsi: D2.gate && D2.gate.rsi, rows: D2.orders.length, card: !!$('#mh-rsi-wait'), okc: !!$('#mh-rsi-ok') }; };
    const g1 = await gate(true, 2), g2 = await gate(false, 2), g3 = await gate(true, 1);
    ok('RSI 대기: 2번째 사이클 · RSI 100 → 주문 없음 · 대기 카드', g1.wait && g1.rsi === 100 && g1.rows === 0 && g1.card && !g1.okc, JSON.stringify(g1));
    ok('RSI 대기: 2번째 사이클 · RSI 0 → 첫 매수 · 충족 안내', !g2.wait && g2.rsi === 0 && g2.rows > 0 && !g2.card && g2.okc, JSON.stringify(g2));
    ok('RSI 대기: 첫 사이클은 RSI 100 이어도 바로 시작 (백테스트와 같음)', g3.first && !g3.wait && g3.rows > 0 && !g3.card, JSON.stringify(g3));
    await gate(true, 2); click('[data-act="rec-open"]'); await W(200);
    ok('RSI 대기 중 기록 시트: 주문표 줄 없음 · 안내 · 직접 추가 가능', MH.sheet && MH.sheet.wait && MH.sheet.rows.length === 0 && /RSI 대기/.test(($('.mh-sheet') || document.body).innerText) && !!$('[data-act="vr-xadd"]'), MH.sheet && JSON.stringify([MH.sheet.wait, MH.sheet.rows.length]));
    MH.sheet = null; MH.market.SOXL = mk0; ses().settings = Object.assign({}, ses().settings, { cycleNo: 1 }); MHdebug.render();
    // ⑤ 재시작: 사이클 번호 · V3.0 반복리 완충 바닥 → '다시 정하기' 켬(새 원금) / 끔(경고) · 단리 1회 매수금 그대로
    const endTx = [{ id: 't1', date: '2026-01-05T12:00:00', close: 50, fills: [{ side: 'B', p: 50, q: 100, tag: 'first', m: 'LOC' }] }, { id: 't2', date: '2026-01-06T12:00:00', close: 40, fills: [{ side: 'S', p: 40, q: 100, tag: 'tp', m: 'LMT' }] }];
    const v3 = rb => { ses().settings = { ticker: 'TQQQ', splits: 20, totalCapital: 20000, base: 20000, cum0: 0, max0: 4000, targetProfit: 15, bigNumPercent: 15, lowerLocShares: 1, lowerLocLines: 8, version: '3.0', exhaust: 'official', rebase: rb || undefined, cycleNo: 1 };
      ses().transactions = JSON.parse(JSON.stringify(endTx)); ses().archivedCycles = []; MH.notice = null; MHdebug.render(); };
    v3(true); const ph = MHdebug.curD().st.phase; MHdebug.restart(19000); let s3 = ses().settings, n3 = MH.notice;
    ok('V3.0 다시 정하기 켬: 현금 19,000 < 원금 + 최대 누적 ÷ 2(22,000) → 새 원금 19,000 · 누적 0 · 사이클 2', ph === '종료' && s3.base === 19000 && s3.cum0 === 0 && s3.max0 === 0 && s3.totalCapital === 19000 && s3.cycleNo === 2 && n3 && /다시 정함/.test(n3.title) && ses().archivedCycles.length === 1, JSON.stringify([ph, s3, n3]));
    v3(false); MHdebug.restart(19000); s3 = ses().settings; n3 = MH.notice;
    ok('V3.0 다시 정하기 끔: 원금·최대 누적 그대로(누적 −1,000) · 완충 바닥 경고', s3.base === 20000 && s3.cum0 === -1000 && s3.max0 === 4000 && n3 && n3.warn && /완충/.test(n3.title), JSON.stringify([s3, n3]));
    ses().settings = { ticker: 'TQQQ', splits: 40, totalCapital: 20000, base: 20000, targetProfit: 10, bigNumPercent: 15, partPct: 5, capPct: 5, lowerLocShares: 1, lowerLocLines: 8, version: '2.1', exhaust: 'official', money: 'simple', cycleNo: 1 };
    ses().transactions = JSON.parse(JSON.stringify(endTx)).map(t => Object.assign(t, { fills: t.fills.map(f => Object.assign(f, f.side === 'S' ? { p: 60 } : {})) })); ses().archivedCycles = []; MHdebug.render();
    MHdebug.restart(21000); let s2 = ses().settings; C = MHdebug.vCompute(s2, [], null);
    ok('단리 재시작(복리 원금 21,000): 1회 = 처음 원금 20,000 ÷ 40 그대로 · 사이클 2', s2.totalCapital === 21000 && s2.base === 20000 && Math.abs(C.buyAmount - 500) < 1e-9 && s2.cycleNo === 2, JSON.stringify([s2, C.buyAmount]));
    s2.money = undefined; C = MHdebug.vCompute(s2, [], null);
    ok('복리면 1회 = 지금 원금 21,000 ÷ 40', Math.abs(C.buyAmount - 525) < 1e-9, C.buyAmount);
  } catch (e) { ok('세부 규칙 흐름 오류', false, String(e && e.message)); }
  window.confirm = cf0;
  return R;
}"""

ETF_JS = """async (local) => {
  const R = [], ok = (name, c, info) => R.push({ name, ok: !!c, info }), W = ms => new Promise(r => setTimeout(r, ms));
  const S = window.ECXdebug && ECXdebug.S, X = window.ECX, $ = id => document.getElementById(id);
  if (!S || !X || !S.L) return { R: [{ name: 'ECX·ECXdebug·목록 없음', ok: false }], m: {}, S1y: 0, maxS: 0, late: false, ix: {} };
  const done = async () => { for (let i = 0; i < 450; i++) { if (!Object.keys(S.pend).length && !Object.keys(S.distP).length && !Object.keys(S.exP).length && !Object.keys(S.pgP).length && (!S.fx || S.fxd) && S.sel.every(s => !S.data[s.k + s.c] || ECXdebug.prepOf(s))) return; await W(100); } };
  const keys = () => S.sel.map(s => s.k + s.c), last = () => S.last, click = q => document.querySelector(q).click();
  const type = async q => { const i = $('ecx-q'); i.focus(); i.value = q; i.dispatchEvent(new Event('input', { bubbles: true })); await W(60); };
  const enter = async () => { $('ecx-q').dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true })); await W(80); };
  const per = async p => { click('#ecx-per [data-per="' + p + '"]'); await W(60); };
  const mode = async m => { click('#ecx-mode [data-m="' + m + '"]'); await W(60); };
  const rets = () => { const o = {}; last().list.forEach(x => { const t = x.st; o[S.sel[x.i].k + S.sel[x.i].c] = { ret: t.ret, cagr: t.cagr, ann: t.ann, tax: t.tax, fee: t.fee, n: t.n, nk: t.nk, na: t.na, nf: t.nf,
    mdd: t.mdd, vol: t.vol, p0: t.p0, pE: t.pE, pDay: t.pDay, pKind: t.pKind, endDay: t.endDay, xb: t.xb, xe: t.xe, open: t.open }; }); return o; };
  // 표 '기준 가격 → 끝 가격' 칸 = 계산에 쓴 날짜·시가/종가·가격 (정렬 안 한 표는 고른 순서대로) → 틀린 칸 목록
  const P2 = x => Math.round(x * 100) / 100, num2 = t => +t.replace(/,/g, '');
  const cellBad = () => last().list.filter(o => { const tr = [...document.querySelectorAll('#ecx-stats tr')][o.i], c = tr && tr.cells[6], st = o.st;
    const m = c && /^(\\d{4})[.-](\\d\\d)[.-](\\d\\d) (시가|종가|open|close) [$₩]?([\\d,]+(?:\\.\\d+)?)원?→ (\\d{4})[.-](\\d\\d)[.-](\\d\\d) (종가|close) [$₩]?([\\d,]+(?:\\.\\d+)?)/.exec(c.textContent);
    return !m || m[1] + '-' + m[2] + '-' + m[3] !== X.ymdOf(st.pDay) || /시가|open/.test(m[4]) !== (st.pKind === 'o') || Math.abs(num2(m[5]) - P2(st.p0)) > 1e-9
      || m[6] + '-' + m[7] + '-' + m[8] !== X.ymdOf(st.endDay) || Math.abs(num2(m[10]) - P2(st.pE)) > 1e-9; }).map(o => { const tr = [...document.querySelectorAll('#ecx-stats tr')][o.i]; return tr && tr.cells[6] ? tr.cells[6].textContent.slice(0, 90) : o.i; });
  const isK = o => S.sel[o.i].k === 'K';
  await done();
  // 1. 처음 화면: 기본 4개 · MAX · 시장가
  const rows = () => [...document.querySelectorAll('#ecx-stats tr')];
  ok('처음: 기본 4개 · MAX(기간 단추도 MAX 만 켜짐) · 시장가(버튼 2개 중 시장가) · 주소', JSON.stringify(keys()) === '["K069500","K360750","USPY","UQQQ"]' && S.per === 'MAX' && [...document.querySelectorAll('#ecx-per .chart-tab.active')].map(b => b.dataset.per).join() === 'MAX' && S.mode === 'px' && location.hash === '#e=K069500,K360750,USPY,UQQQ&p=MAX' && document.querySelectorAll('#ecx-mode button').length === 2 && document.querySelector('#ecx-mode button.on').dataset.m === 'px', [keys(), S.per, S.mode, location.hash]);
  ok('처음: 표 4줄 × 7칸(기간 수익률·CAGR·연환산·최대 낙폭·변동성) · 범례 4 · 차트 선 4(굵기 1)', rows().length === 4 && rows().every(r => r.cells.length === 7 && /%/.test(r.cells[1].textContent)) && document.querySelectorAll('#ecx-head th').length === 7 && document.querySelectorAll('#ecx-leg span').length === 4 && S.chart && S.chart.data.datasets.length === 4 && S.chart.data.datasets.every(d => d.borderWidth === 1), rows().map(r => r.textContent.slice(0, 50)));
  ok('기간설정 날짜 칸은 처음에 숨김 · 재투자 수수료 칸은 시장가에서 숨김', getComputedStyle($('ecx-custom')).display === 'none' && $('ecx-fees').hidden && getComputedStyle($('ecx-fees')).display === 'none', '');
  ok('상장 전 백테스트: 처음부터 켜짐(체크) · 주소에 bt 없음', $('ecx-bt').checked && S.bt === true && !/&bt=/.test(location.hash), [$('ecx-bt').checked, S.bt, location.hash]);
  // 아래는 실제 가격 시나리오(상장일·실제 거래 가격 기준) → 백테스트를 끄고 확인 (백테스트는 따로 BT_JS 에서)
  $('ecx-bt').click(); await W(80); await done();
  ok('백테스트 끄기 → 주소 &bt=0', S.bt === false && /&bt=0/.test(location.hash), location.hash);
  await per('1Y'); await done();   /* 아래 실제 가격 시나리오는 1Y 기준 */
  let r = last(); const E = Math.max(...r.list.map(o => o.s.d[o.s.d.length - 1]));
  ok('1Y: E = 가장 최근 거래일 · S = 그 12개월 전', r.w.E === E && r.w.S === X.addMonths(E, -12), [X.ymdOf(r.w.S), X.ymdOf(r.w.E)]);
  const infos = () => rows().map(tr => (tr.querySelector('.ecx-info') || {}).textContent || '');
  const M = { px: rets() }, iPx = infos(); await mode('nav'); M.nav = rets(); const hNav = location.hash, fNav = !$('ecx-fees').hidden, iNav = infos(); await mode('px');
  ok('보기 2가지: 시장가 < 기준가(분배 있는 종목, 없으면 같음) · 주소 m=nav · 시장가(기본)는 주소에 m 없음 · 수수료 칸은 기준가에서만', Object.keys(M.px).every(k => M.nav[k].n === 0 ? Math.abs(M.nav[k].ret - M.px[k].ret) < 1e-12 : M.px[k].ret < M.nav[k].ret) && /&m=nav/.test(hNav) && !/&m=/.test(location.hash) && fNav && $('ecx-fees').hidden, [hNav, location.hash, M.px, M.nav]);
  ok('시장가: 세금·수수료 0 · 기준가: 세금·재투자 수수료 > 0 (분배 있는 종목)', Object.keys(M.px).every(k => M.px[k].tax === 0 && M.px[k].fee === 0 && (M.nav[k].n === 0 || (M.nav[k].tax > 0 && M.nav[k].fee > 0))), '');
  const kr = /과세표준 (운용사 공개 \\d+회|공개 \\d+\\/\\d+회)|taxable base (published ×\\d+|\\d+\\/\\d+ published)/, avg = /나머지는 공개 회차 평균 비율|rest at the published average ratio/, nOf = i => M.px[keys()[i]].n;
  ok('표 이름 아래 — 시장가: 분배 n회 제외 · 기준가: 재투자 회차·과세표준 공개 회차(모르는 회차는 평균 비율 표시)·미국 배당세 15.4%·원금 대비 세금·재투자 수수료', iPx.every((t, i) => nOf(i) === 0 ? t === '' : /^분배 \\d+회 제외$|^\\d+ distributions? excluded$/.test(t)) && [0, 1].every(i => nOf(i) === 0 || (kr.test(iNav[i]) && avg.test(iNav[i]) === (M.nav[keys()[i]].na > 0))) && [2, 3].every(i => nOf(i) === 0 || /배당세 15\\.4%|15\\.4% dividend tax/.test(iNav[i])) && iNav.every((t, i) => nOf(i) === 0 ? t === '' : /원금 대비 세금 (\\d+\\.\\d\\d%|0\\.01% 미만) · 재투자 수수료 (\\d+\\.\\d\\d%|0\\.01% 미만)$|tax (\\d+\\.\\d\\d%|under 0\\.01%) · reinvestment fees (\\d+\\.\\d\\d%|under 0\\.01%) of principal$/.test(t)), [iPx, iNav]);
  const pts = r.pts; ok('차트: 같은 날짜 축 · 끝 = 표 수익률', pts.y.every(y => y.length === pts.x.length) && r.list.every((o, k) => { const y = pts.y[k]; return Math.abs(y[y.length - 1] - Math.round(o.st.ret * 1e4) / 100) < 0.011; }), '');
  ok('1Y: 기준 = 기준일(그날 또는 그 전 마지막 거래일) 종가 · 끝 = 마지막 거래일 종가 · 시장가 수익률 = 끝 가격 ÷ 기준 가격 − 1', r.list.every(o => !o.st.open && o.st.pKind === 'c' && o.st.pDay === o.st.baseDay && o.st.baseDay <= r.w.S && o.st.endDay === o.s.d[o.s.d.length - 1] && Math.abs(o.st.ret - (o.st.pE / o.st.p0 - 1)) < 1e-12), r.list.map(o => [X.ymdOf(o.st.pDay), o.st.pKind, o.st.p0, o.st.pE]));
  ok('국내 ETF 기준·끝 가격 = 실제 거래 가격으로 확인됨(수정주가 역산 아님)', r.list.filter(isK).every(o => o.st.xb && o.st.xe), r.list.filter(isK).map(o => [S.sel[o.i].c, o.st.xb, o.st.xe]));
  ok('표: 머리 "기준 가격 → 끝 가격" · 칸 = 계산에 쓴 날짜·종가·가격', /기준 가격 → 끝 가격|Start → end price/.test(document.querySelectorAll('#ecx-head th')[6].textContent) && cellBad().length === 0, cellBad());
  const S1y = r.w.S;
  // 2. 정렬: 표 머리 → 내림차순 → 오름차순 · 값 없는 줄은 맨 뒤
  const col = k => rows().map(tr => { const t = tr.cells[1 + ['ret', 'cagr', 'ann', 'mdd', 'vol'].indexOf(k)]; return t ? t.textContent : ''; });
  const num = t => t === '—' ? null : parseFloat(t.replace('−', '-').replace('+', ''));
  click('#ecx-head [data-sort="ret"]'); await W(60); const d1 = col('ret').map(num);
  click('#ecx-head [data-sort="ret"]'); await W(60); const a1 = col('ret').map(num);
  ok('정렬: 기간 수익률 내림차순 → 오름차순', d1.every((v, i) => i === 0 || v <= d1[i - 1]) && a1.every((v, i) => i === 0 || v >= a1[i - 1]) && document.querySelector('#ecx-head [data-sort="ret"]').textContent.indexOf('▲') > 0, [d1, a1]);
  click('#ecx-head [data-sort="mdd"]'); await W(60); const m1 = col('mdd').map(num);
  ok('정렬: 다른 머리 누르면 그 칸 내림차순', m1.every((v, i) => i === 0 || v <= m1[i - 1]), m1);
  S.sort = null; ECXdebug.render();
  // 3. 재투자 수수료 바꾸기 (기준가) → 국내 ETF 만 바뀜 · 주소 fk · 시장가는 수수료와 무관
  await mode('nav'); const before = rets(); const fk = $('ecx-fk'); fk.value = '0.5'; fk.dispatchEvent(new Event('input', { bubbles: true })); await W(400);
  const after = rets(); await mode('px'); const pxAfter = rets(); const hFee = location.hash;
  ok('기준가: 국내 재투자 수수료 0.5% → 국내 ETF 수익률 낮아짐 · 미국은 그대로 · 주소 fk=0.5 · 시장가는 그대로', (nOf(0) === 0 || after.K069500.ret < before.K069500.ret) && Math.abs(after.USPY.ret - before.USPY.ret) < 1e-12 && /&fk=0.5/.test(hFee) && Math.abs(pxAfter.K069500.ret - M.px.K069500.ret) < 1e-12, [before.K069500.ret, after.K069500.ret, hFee]);
  await mode('nav'); fk.value = '0.015'; fk.dispatchEvent(new Event('input', { bubbles: true })); await W(400); fk.blur(); await mode('px');
  // 4. 검색 · 추가 · 최대 10개
  await type('spy'); const sug = [...document.querySelectorAll('#ecx-sug li[data-key]')].map(l => l.dataset.key);
  ok('검색 spy → 첫 줄 SPY', sug[0] === 'USPY', sug.slice(0, 3));
  await enter(); ok('이미 고른 ETF → 안내 · 그대로 4개', /이미|Already/.test(($('ecx-toast') || {}).textContent || '') && S.sel.length === 4, '');
  await type('0167A0'); await enter(); await done();
  ok('종목코드 0167A0 → 추가 (5개) · 검색칸 비움', keys().length === 5 && keys()[4] === 'K0167A0' && $('ecx-q').value === '', keys());
  $('ecx-toast').textContent = '-'; await enter();
  ok('빈 검색칸에서 Enter → 지난 제안이 다시 추가되지 않음', keys().length === 5 && $('ecx-toast').textContent === '-', [keys(), $('ecx-toast').textContent]);
  ['UVOO', 'UIVV', 'UQQQM', 'UDIA', 'USCHD'].forEach(k => ECXdebug.add(k)); await done();
  ok('10개까지 추가 · 색 10가지 모두 다름', S.sel.length === 10 && new Set(S.sel.map(s => s.color)).size === 10 && $('ecx-count').textContent.trim() === '10 / 10', [S.sel.length, $('ecx-count').textContent]);
  await type('iwm'); await enter();
  ok('11번째 → 최대 10개 안내 · 그대로 10개', /최대 10개|Up to 10/.test($('ecx-toast').textContent) && S.sel.length === 10, $('ecx-toast').textContent);
  $('ecx-q').value = ''; $('ecx-q').dispatchEvent(new Event('input', { bubbles: true })); $('ecx-q').blur();
  ['UVOO', 'UIVV', 'UQQQM', 'UDIA', 'USCHD'].forEach(k => ECXdebug.remove(k));
  // 4b. 지수: 시장 단추 '지수' · 검색 · 추가 · 칩·표 표시 · 시장가 = 기준가 · 주소
  const idxN = S.L.filter(x => x.k === 'I');
  ok('지수 12개(국내 3 · 미국 9) 목록에 들어 있음 · 소개 문구 숫자', idxN.length === 12 && idxN.filter(x => x.rg === 'K').length === 3 && $('ecx-nidx').textContent === '12', idxN.map(x => x.key));
  click('.ecx-mk button[data-mk="I"]'); await type('코스피');
  const sugI = [...document.querySelectorAll('#ecx-sug li[data-key]')].map(l => l.dataset.key);
  ok('지수 단추 + "코스피" → 지수만 · 첫 줄 코스피', sugI.length > 0 && sugI.every(k => k[0] === 'I') && sugI[0] === 'IKOSPI', sugI);
  await enter(); click('.ecx-mk button[data-mk="all"]'); $('ecx-q').value = ''; $('ecx-q').blur(); ECXdebug.add('ISPX'); await done();
  const idxRows = () => rows().filter(tr => /가격 지수|price index/.test(tr.textContent));
  ok('지수 2개 추가 → 7개 · 칩 배지 "지수" · 표: 가격 지수·배당 미포함 · 자료 시작(상장 아님) · 주소', JSON.stringify(keys().slice(-2)) === '["IKOSPI","ISPX"]' && keys().length === 7 && document.querySelectorAll('#ecx-sel .ecx-mkb.I').length === 2 && idxRows().length === 2 && idxRows().every(tr => /자료 시작|Data from/.test(tr.cells[6].textContent) && !/상장|listing/.test(tr.cells[6].textContent)) && /,IKOSPI,ISPX&/.test(location.hash), [keys(), location.hash]);
  const IX = { px: rets() }; await mode('nav'); IX.nav = rets(); await mode('px');
  ok('지수: 시장가 = 기준가 · 세금·수수료 0 · 분배 0', ['IKOSPI', 'ISPX'].every(k => IX.px[k] && IX.nav[k] && Math.abs(IX.px[k].ret - IX.nav[k].ret) < 1e-12 && IX.nav[k].tax === 0 && IX.nav[k].fee === 0 && IX.nav[k].n === 0), [IX.px.IKOSPI, IX.nav.ISPX]);
  ok('지수 있을 때 차트 아래 설명: 직접 살 수 없는 기준 지표 · 가격 지수 배당 미포함', /직접 살 수 없는 기준 지표|benchmarks you cannot buy/.test($('ecx-range').textContent), $('ecx-range').textContent.slice(-200));
  ECXdebug.remove('IKOSPI'); ECXdebug.remove('ISPX');
  // 5. MAX = 고른 ETF 중 가장 늦게 상장한 ETF 의 첫 거래일
  await per('MAX'); r = last(); const firsts = r.list.map(o => o.s.d[0]), maxS = r.w.S;
  ok('MAX: 기준일 = 가장 늦게 상장한 ETF 첫 거래일 · 모두 그날(또는 그 뒤 첫 거래일) 시가부터', maxS === Math.max(...firsts) && r.list.length === 5 && r.list.every(o => !o.st.late && o.st.open && o.st.baseDay >= maxS && o.st.baseDay - maxS < 7 && (o.st.pKind === 'o' ? o.st.pDay === o.st.baseDay : o.st.pDay < o.st.baseDay)), [X.ymdOf(maxS), firsts.map(X.ymdOf), r.list.map(o => [X.ymdOf(o.st.pDay), o.st.pKind])]);
  ok('MAX: 차트는 기준일 반나절 앞(시가) 0% 에서 출발 · 표 칸 = 시가·가격', r.list.every((o, k) => { const t = r.pts.x.indexOf(o.st.x0); return o.st.x0 === o.st.baseDay - 0.5 && t >= 0 && r.pts.y[k][t] === 0 && (t === 0 || r.pts.y[k][t - 1] == null); }) && r.pts.x[0] === Math.min(...r.list.map(o => o.st.x0)) && cellBad().length === 0, cellBad());
  ok('MAX: 설명에 가장 늦게 상장한 ETF·첫 거래일', /가장 늦게 상장한|most recently listed/.test($('ecx-range').textContent) && $('ecx-range').textContent.indexOf(X.ymdOf(maxS).replace(/-/g, '.')) >= 0, $('ecx-range').textContent.slice(0, 160));
  // 6. 1M·3M·6M·YTD·1Y
  for (const [p, n] of [['1M', 1], ['3M', 3], ['6M', 6]]) { await per(p); r = last(); ok(p + ': S = E 의 ' + n + '개월 전 · 버튼 표시', r.w.S === X.addMonths(r.w.E, -n) && document.querySelector('#ecx-per .chart-tab.active').dataset.per === p, X.ymdOf(r.w.S)); }
  await per('YTD'); r = last(); const y0 = new Date(r.w.E * 864e5).getUTCFullYear() - 1;
  ok('YTD: S = 지난해 12월 31일 · 기준 = 그날 또는 그 전 마지막 거래일 종가', X.ymdOf(r.w.S) === y0 + '-12-31' && r.list.filter(o => !o.st.late).every(o => X.ymdOf(o.st.baseDay).slice(0, 4) === String(y0) && o.st.pKind === 'c' && o.st.pDay === o.st.baseDay), X.ymdOf(r.w.S));
  ok('YTD: 1년 미만 → CAGR 없음(—) · 연환산 있음', r.list.every(o => o.st.cagr === null && o.st.ann !== null), '');
  await per('1Y'); r = last(); const late = r.list.some(o => o.st.late);
  ok('1Y: 기간 시작 뒤 상장한 ETF 는 상장일 시가부터(표에 기간 중 상장) · 나머지는 기준일 종가', r.list.every(o => o.st.late === (o.s.d[0] > r.w.S) && (o.st.late ? o.st.pKind === 'o' && o.st.pDay === o.s.d[0] : o.st.pKind === 'c')) && (!late || /기간 중 상장|Listed in period/.test($('ecx-stats').textContent)) && cellBad().length === 0, cellBad());
  // 7. 기간설정
  await per('C'); ok('기간설정 → 날짜 칸 보임 · 지금 범위로 채움', getComputedStyle($('ecx-custom')).display !== 'none' && $('ecx-from').value === X.ymdOf(last().w.S), [$('ecx-from').value, $('ecx-to').value]);
  const f = X.ymdOf(X.addMonths(last().w.E, -5)), t = X.ymdOf(X.addMonths(last().w.E, -1));
  $('ecx-from').value = f; $('ecx-to').value = t; click('#ecx-apply'); await W(60); r = last();
  await done(); r = last();
  ok('기간설정 적용 → 기준(시작일 또는 그 뒤 첫 거래일 시가)·끝(끝날 또는 그 전 종가) · 주소', X.ymdOf(r.w.S) === f && X.ymdOf(r.w.E) === t && r.list.every(o => o.st.open && o.st.pKind === 'o' && o.st.baseDay >= r.w.S && o.st.endDay <= r.w.E) && location.hash.indexOf('&p=C' + f.replace(/-/g, '') + '-' + t.replace(/-/g, '')) > 0, [X.ymdOf(r.w.S), X.ymdOf(r.w.E), location.hash]);
  $('ecx-from').value = t; $('ecx-to').value = f; click('#ecx-apply'); await W(60);
  ok('기간설정: 시작 ≥ 끝 → 안내 · 이전 범위 유지', /앞이어야|must be before/.test($('ecx-err').textContent) && X.ymdOf(last().w.S) === f, $('ecx-err').textContent);
  await per('1Y');
  // 8. 빼기 · 원화 환산
  click('#ecx-sel [data-del="K0167A0"]'); await W(60);
  ok('빼기 → 4개', S.sel.length === 4 && keys().indexOf('K0167A0') < 0, keys());
  const b1 = rets(); click('#ecx-fx'); await done(); await W(60); const b2 = rets();
  const fxOf = () => { const it = S.sel.find(s => s.c === 'SPY'), s = ECXdebug.prepOf(it), o = ECXdebug.optOf(it, s), w = last().w, x = last().list.find(o => S.sel[o.i].c === 'SPY'); if (!o.fx || !x) return false;
    const bi = X.idxLE(s.d, w.S), ei = X.idxLE(s.d, w.E), v = X.valueSeries(s, bi, ei, S.mode, { fee: S.feeU / 100 }); return Math.abs(x.st.ret - (v.v[v.v.length - 1] * o.fx[ei] / o.fx[bi] - 1)) < 1e-12; };
  let fxOk = fxOf(); await mode('nav'); fxOk = fxOk && fxOf(); await mode('px');
  ok('원화 환산: 미국 ETF 가치 × 그날 원/달러 ÷ 시작일 원/달러 · 국내는 그대로 · 주소 fx=1', fxOk && Math.abs(b2.K069500.ret - b1.K069500.ret) < 1e-12 && Math.abs(b2.USPY.ret - b1.USPY.ret) > 1e-9 && /&fx=1/.test(location.hash), [b1.USPY.ret, b2.USPY.ret]);
  click('#ecx-fx'); await W(60);
  // 9. 묶음 버튼 · 검색 순서 · 목록
  const pb = [...document.querySelectorAll('#ecx-presets button[data-p]')];
  ok('자주 비교하는 조합 9개', pb.length === 9, pb.length);
  const ip = pb.find(b => /국내·미국 대표 지수|Major indices/.test(b.textContent)); if (ip) { ip.click(); await done(); }
  ok('묶음 "국내·미국 대표 지수" → 지수 6개', JSON.stringify(keys()) === '["IKOSPI","IKOSDAQ","ISPX","ICOMP","INDX","IDJI"]' && last().list.length === 6, keys());
  const kp = pb.find(b => /코스피 vs S&P500|KOSPI vs S&P 500/.test(b.textContent)); if (kp) { kp.click(); await done(); }
  ok('묶음 "코스피 vs S&P500" → 3개', JSON.stringify(keys()) === '["K069500","K360750","USPY"]', keys());
  const top = (q, mk, n) => X.search(S.L, q, mk || 'all', n || 30).map(x => x.k + x.c);
  ok('검색: 티커·코드 정확히 먼저 · 한글 별칭 · 띄어 쓴 낱말', top('SPY')[0] === 'USPY' && top('069500')[0] === 'K069500' && top('슈드')[0] === 'USCHD' && top('kodex 200')[0] === 'K069500' && top('나스닥 3배').indexOf('UTQQQ') >= 0, [top('SPY')[0], top('슈드')[0], top('나스닥 3배').slice(0, 3)]);
  const sp = top('s&p500', 'all', 6); ok('검색 "s&p500": 국내·미국이 함께', sp.some(k => k[0] === 'K') && sp.some(k => k[0] === 'U'), sp);
  ok('검색: 지수 이름·별칭이 먼저 (코스피·S&P500·나스닥·나스닥 100·다우)', top('코스피')[0] === 'IKOSPI' && top('S&P500')[0] === 'ISPX' && top('나스닥')[0] === 'ICOMP' && top('나스닥 100')[0] === 'INDX' && top('다우')[0] === 'IDJI' && top('코스피', 'U').indexOf('IKOSPI') < 0, [top('코스피')[0], top('S&P500')[0], top('나스닥')[0]]);
  ok('목록: 국내 1,000개 이상 · 미국 3,000개 이상', S.L.filter(x => x.k === 'K').length > 1000 && S.L.filter(x => x.k === 'U').length > 3000, '');
  // 10. 기간설정(시가 기준) 주소로 열기 — 국내 ETF 3 · 미국 1 · 지수 1 (야후에 빠진 기준·끝날은 네이버 일별 시세 한 쪽으로 채워 실제 가격 확인)
  S.sort = null; location.hash = '#e=K069500,K360750,K498400,USPY,IKOSPI&p=C20260509-20260909&bt=0'; await W(200); await done(); r = last();
  const C = rets(), KC = r.list.filter(isK);
  ok('주소로 기간설정 열기 → 5개 · 시작일(또는 그 뒤 첫 거래일) 시가 → 끝날(또는 그 전 마지막 거래일) 종가', keys().join() === 'K069500,K360750,K498400,USPY,IKOSPI' && S.per === 'C' && r.list.length === 5 && r.list.every(o => o.st.open && o.st.pKind === 'o' && o.st.pDay === o.st.baseDay && o.st.baseDay >= r.w.S && o.st.endDay <= r.w.E), [keys(), S.per, r.list.map(o => [X.ymdOf(o.st.pDay), o.st.pKind, X.ymdOf(o.st.endDay)])]);
  ok('기간설정: 국내 ETF 기준·끝 가격 모두 실제 거래 가격으로 확인 · 표 칸 = 계산 가격 · 시장가 수익률 = 끝 ÷ 기준 − 1', KC.length === 3 && KC.every(o => o.st.xb && o.st.xe) && cellBad().length === 0 && r.list.every(o => Math.abs(o.st.ret - (o.st.pE / o.st.p0 - 1)) < 1e-12), [KC.map(o => [S.sel[o.i].c, o.st.xb, o.st.xe]), cellBad()]);
  // 11. 사용자가 찾은 사례(2026-10): 분배가 잦은 국내 ETF + 코스피 · MAX → 둘 다 그 ETF 상장일 시가 → 마지막 거래일 종가
  location.hash = '#e=K498400,IKOSPI&p=MAX&bt=0'; await W(200); await done(); r = last();
  const XM = rets(), tt = S.chart && S.chart.options.plugins.tooltip.callbacks.title, x0 = r.w.S - 0.5;
  ok('MAX(분배 잦은 국내 ETF + 코스피): 둘 다 상장일 시가 → 마지막 거래일 종가 · 실제 가격 확인 · 표 칸 = 계산 가격', r.list.length === 2 && r.list.every(o => o.st.pKind === 'o' && o.st.pDay === r.w.S && o.st.endDay === o.s.d[o.s.d.length - 1] && Math.abs(o.st.ret - (o.st.pE / o.st.p0 - 1)) < 1e-12) && r.list[0].st.xb && r.list[0].st.xe && cellBad().length === 0, [r.list.map(o => [X.ymdOf(o.st.pDay), o.st.pKind, o.st.p0, o.st.pE, o.st.xb, o.st.xe]), cellBad()]);
  ok('MAX 차트: 상장일 반나절 앞 0% 에서 출발 · 툴팁 "… 시가"', r.pts.x[0] === x0 && r.pts.y.every(y => y[0] === 0) && !!tt && /시가|open/.test(tt([{ parsed: { x: x0 } }])) && !/시가|open/.test(tt([{ parsed: { x: r.w.S } }])), [r.pts.x[0], x0, tt && tt([{ parsed: { x: x0 } }])]);
  // 12. 실제 가격이 어디에도 없는 날(야후 빈 날 + 일별 시세 자료 시작 전)이 기준일 → 근사로 두고 표 가격 앞 ≈ · 기간 설명에 종목·날 수(같은 날을 두 번 세지 않음)
  //     같은 쪽의 다음 빈 날(2010-06-17)은 'first=' 답 뒤에 다시 받아 실제 가격으로 · 같은 날을 다시 묻지 않음
  if (local) {   // 합성 자료의 '야후 빈 날 + 일별 시세 자료 전' 날 (실제 자료에는 이 날이 정상이라 로컬에서만)
  location.hash = '#e=K069500&p=C20100615-20100630&bt=0'; await W(200); await done(); r = last();
  const o12 = r.list[0], n12 = (() => { let c = 0; if (o12) for (let t = o12.st.bi; t <= o12.st.ei; t++) if (!o12.s.xc[t]) c++; return c; })(), rg12 = $('ecx-range').textContent, c12 = rows()[0] && rows()[0].cells[6] ? rows()[0].cells[6].textContent : '';
  ok('실제 가격이 없는 기준일 → 근사 · 표 "2010.06.15 시가 ≈…" · 끝 가격은 실제(≈ 없음) · 설명 "근사한 날 … KODEX 200 1일"', !!o12 && n12 === 1 && !o12.st.xb && o12.st.xe && o12.st.pKind === 'o' && /^2010\\.06\\.15 시가 ≈[\\d,]+원→ 2010\\.06\\.30 종가 [\\d,]+원/.test(c12) && /근사한 날|approximated/.test(rg12) && /KODEX 200 1일/.test(rg12), [n12, c12, rg12.slice(-170)]);
  }
  return { R, m: M, S1y, maxS, late, ix: IX, c: C, xm: XM };
}"""

# ── ETF 차트 비교: 로컬 검사용 합성 자료 (Worker /etf · 국내 분배 이력 묶음 data/etfdist 대신) ──
#   실제 시가·종가·분배금이 정해져 있어 두 가지 보기(시장가·기준가)의 기대값을 여기서 직접 계산해 화면 숫자와 맞춰 봄
#   · 국내는 2025-10-03~09·2026-10-09 휴장(실제 달력과 같게)
#   · 국내 ETF 실제 가격 = 호가 단위(2,000원 이상 5원) 정수 · 네이버 수정주가(m=k) = 실제 가격 × 분배 조정 비율을 정수로 반올림하고
#     조정 오차(±0.05%)까지 넣음 → 수정주가 ÷ 구간 비율로 되살리면 틀린 가격이 나옴 (2026-10 사용자가 찾은 오류를 그대로 재현)
#     화면은 실제 거래 가격(m=kr 야후 일봉 · 빠진 날은 m=kp 네이버 일별 시세 한 쪽)을 써야 숫자가 맞음
#   · 야후(m=kr)에 빠진 날 ETF_YGAP: 1Y 기준일(K069500 2025-10-02 종가) · 기간설정 기준일(K360750 2026-05-11 시가)·끝날(K498400 2026-09-09 종가)
#     → 화면이 보고 있는 기간 안의 빈 날만 m=kp 로 받아 채워야 함 · 2010-06-15 는 일별 시세에도 없는 날(ETF_KPFIRST) → 근사로 두고 설명에 날 수 표시
#       같은 쪽의 2010-06-17(일별 시세 자료 첫날 뒤)은 'first=' 답을 받은 뒤 다시 받아 실제 가격으로 채워야 함
#   · K069500: 4회마다 과세표준 비공개(→ 같은 ETF 공개 회차 평균 비율로 계산) · K360750: 과세표준 = 분배금
#     K498400: 21거래일마다 큰 분배(전날 종가의 1.2%, 과세표준 10% · 5회마다 비공개) · 미국: 배당 15.4%
import datetime as _dt, math as _math
ETF_END = _dt.date(2026, 10, 9)
ETF_FIRST = {'K069500': _dt.date(2002, 10, 14), 'K360750': _dt.date(2020, 8, 7), 'USPY': _dt.date(1993, 1, 29),
             'UQQQ': _dt.date(1999, 3, 10), 'K0167A0': _dt.date(2026, 3, 17), 'K498400': _dt.date(2024, 12, 3)}
ETF_DIV = {'K069500': (30, 63, 0.006), 'K360750': (30, 63, 0.006), 'USPY': (30, 63, 0.006), 'UQQQ': (30, 63, 0.006),
           'K498400': (8, 21, 0.012)}   # (첫 분배락 거래일 번호, 간격(거래일), 분배금 ÷ 전날 종가)
ETF_KR_OFF = {_dt.date(2025, 10, d) for d in range(3, 10)} | {_dt.date(2026, 10, 9)}
ETF_NODATA = {'UNODATA'}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bt_synth   # noqa: E402  상장 전 백테스트 합성 식·금리·환율 + 파이썬 기준 기대값
ETF_FIRST.update(bt_synth.BT_FIRST); ETF_FIRST.update(bt_synth.CAL_FIRST); ETF_FIRST.update(bt_synth.DEP_FIRST)   # 백테스트 대상·후보 상장일 · 국내(코스피)·미국(^GSPC·^SP500TR) 달력 시작 · 후보 종목
ETF_FEE = {'K': 0.015 / 100, 'U': 0.25 / 100}
ETF_YGAP = {'K069500': {_dt.date(2010, 6, 15), _dt.date(2010, 6, 17), _dt.date(2025, 10, 2)}, 'K360750': {_dt.date(2026, 5, 11)}, 'K498400': {_dt.date(2026, 9, 9)}}
ETF_LOG = []   # 화면이 부른 실제 가격 주소 (m, 코드, 날짜, 화면이 추정한 쪽, 실제 쪽)
ETF_KPFIRST = {'K069500': '20100616'}   # 네이버 일별 시세 자료 첫날 (실제 069500 은 2003-04-04 부터) → 그 전 야후 빈 날(2010-06-15)은 실제 가격이 어디에도 없음
KR_ETF = re.compile(r'^K[0-9][0-9A-Z]{5}$')
_EP = _dt.date(1970, 1, 1)


def _seed(key):
    return sum(ord(c) * (i + 1) for i, c in enumerate(key))


def _tick(x):
    """국내 ETF 호가 단위 (2,000원 이상 5원 · 미만 1원)"""
    t = 5 if x >= 2000 else 1
    return int(_math.floor(x / t + 0.5)) * t


def _px(key, x):
    return _tick(x) if KR_ETF.match(key) else round(x, 2 if key[0] == 'K' else 4)   # 국내 ETF 정수 · 국내 지수 소수 2자리 · 미국 4자리


def etf_series(key):
    """key = 'K069500' · 'USPY' · 'KKOSPI'(국내 지수) … → (날짜 목록, 실제 종가 목록) · 목록에 없는 종목도 이름으로 정해지는 합성 값"""
    seed = _seed(key)
    d0 = ETF_FIRST.get(key) or _dt.date(2004 + seed % 16, 1 + seed % 12, 1 + seed % 27)
    days, d = [], d0
    while d <= ETF_END:
        if d.weekday() < 5 and not (key[0] == 'K' and d in ETF_KR_OFF):
            days.append(d)
        d += _dt.timedelta(1)
    a, b, c = 0.00015 + (seed % 7) * 0.00004, 0.06 + (seed % 5) * 0.02, 35 + (seed % 11) * 4
    k = 100.0 if key[0] == 'K' else 1.0
    out = [_px(key, 100 * k * _math.exp(a * t + b * _math.sin(t / c + seed))) for t in range(len(days))]
    if key == 'U^SP500TR':     # 미국 후보의 큰 하루 변화(30% 튀었다 돌아옴)는 정리하지 않음 — 화면·파이썬 모두 그대로 쓰는지 (USSO 백테스트)
        out[500] = _px(key, out[500] * 1.3)
    if key == 'K005930':       # 국내 후보의 자료 오류: 2003 튀었다 돌아옴(+55%) · 2007 가격제한폭(±15%) 밖 끊김(+40%) — 화면 btClean·파이썬 clean_dep 이 함께 정리하는지 (K091160 백테스트)
        out[1820] = _px(key, out[1820] * 1.55)
        out[2860:] = [_px(key, x * 1.4) for x in out[2860:]]
    return days, out


def etf_opens(key, raw):
    """실제 시가 — 전날 종가에서 ±0.4% 안쪽으로 출발 (상장일 시가는 그날 종가보다 약 1% 낮게)"""
    seed = _seed(key)
    return [_px(key, (raw[t - 1] if t else raw[0] * 0.99) * (1 + 0.004 * _math.sin(t * 1.7 + seed))) for t in range(len(raw))]


def etf_dists(key, raw):
    """[(분배락일 인덱스, 분배금, 주당 과세표준|None)]"""
    if key not in ETF_DIV: return []
    i0, step, rate = ETF_DIV[key]
    out = []
    for n, i in enumerate(range(i0, len(raw), step)):
        amt = round(raw[i - 1] * rate, 0 if key[0] == 'K' else 4)
        tax = (None if key[0] == 'U' else amt if key == 'K360750' else (None if n % 5 == 4 else round(amt * 0.1, 1)) if key == 'K498400'
               else (None if n % 4 == 3 else round(amt * 0.8, 1)))
        out.append((i, amt, tax))
    return out


def etf_factors(raw, dv):
    """분배 조정 비율 (그날 뒤의 분배락마다 × (1 − 분배금 ÷ 분배락 전날 종가)) — 마지막 분배락 뒤 = 1"""
    f, out, j = 1.0, [1.0] * len(raw), len(dv) - 1
    for t in range(len(raw) - 1, -1, -1):
        while j >= 0 and dv[j][0] > t: f *= 1 - dv[j][1] / raw[dv[j][0] - 1]; j -= 1
        out[t] = f
    return out


def etf_body(key):
    days, raw = etf_series(key)
    op, dv = etf_opens(key, raw), etf_dists(key, raw)
    f = etf_factors(raw, dv)
    if key[0] == 'K':   # 네이버 siseJson 모양 — 국내 ETF 는 수정주가(정수 반올림 + 조정 오차, 마지막 분배락 뒤는 실제 가격 그대로) · 지수는 그대로
        if KR_ETF.match(key):
            seed = _seed(key)
            adj = lambda t, x: x if f[t] == 1 else int(_math.floor(x * f[t] * (1 + 0.0005 * _math.sin(t * 0.37 + seed)) + 0.5))
            ac, ao = [adj(t, x) for t, x in enumerate(raw)], [adj(t, x) for t, x in enumerate(op)]
        else:
            ac, ao = raw, op
        return '[["날짜", "시가", "고가", "저가", "종가", "거래량", "외국인소진율"],\n' + ',\n'.join(
            '["%s", %s, %s, %s, %s, 1000, 0.0]' % (d.strftime('%Y%m%d'), o, max(o, c), min(o, c), c) for d, o, c in zip(days, ao, ac)) + ']'
    ts = [(d - _EP).days * 86400 + 48600 for d in days]   # 뉴욕 09:30 = UTC 13:30, gmtoffset −4시간
    ev = {str(ts[i]): {'amount': amt, 'date': ts[i]} for i, amt, tax in dv}
    return json.dumps({'chart': {'result': [{'meta': {'currency': 'USD', 'symbol': key[1:], 'gmtoffset': -14400}, 'timestamp': ts,
                       'events': {'dividends': ev}, 'indicators': {'quote': [{'open': op, 'close': raw}],
                       'adjclose': [{'adjclose': [round(x * f[t], 6) for t, x in enumerate(raw)]}]}}], 'error': None}})


def etf_exact(key):
    """국내 ETF 실제 거래 가격 줄 [(YYYYMMDD, 시가, 종가)] — Worker m=kr(야후)·m=kp(네이버 일별 시세)가 주는 값"""
    days, raw = etf_series(key)
    return [(d.strftime('%Y%m%d'), o, c) for d, o, c in zip(days, etf_opens(key, raw), raw)]


def etf_shard(i):
    """국내 분배 이력 묶음 i (화면과 같은 묶음 번호 = 글자 코드 합 % 8)"""
    e = {}
    for key in sorted(k for k in ETF_FIRST if KR_ETF.match(k)):
        c = key[1:]
        if sum(ord(x) for x in c) % 8 != i: continue
        days, raw = etf_series(key)
        e[c] = {'r': [[int(days[j].strftime('%Y%m%d')), amt, tax, raw[j - 1]] for j, amt, tax in etf_dists(key, raw)],
                'z': [int(days[-1].strftime('%Y%m%d')), raw[-1]]}
    return json.dumps({'updated': _dt.datetime.now(_dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'e': e})


def etf_route(route):
    q = urllib.parse.parse_qs(urllib.parse.urlparse(route.request.url).query)
    g1 = lambda k: (q.get(k) or [''])[0]
    m, s = g1('m'), g1('s')
    hd = {'Access-Control-Allow-Origin': '*', 'Content-Type': 'text/plain; charset=utf-8'}
    nf = lambda: route.fulfill(status=404, headers=hd, body='{"error":"not found"}')
    if m in ('k', 'u'):   # 일봉 원문 (지수: KKOSPI · U^GSPC)
        key = m.upper() + s
        return nf() if not s or key in ETF_NODATA else route.fulfill(status=200, headers=hd, body=etf_body(key))
    key = 'K' + s
    if m not in ('kr', 'kp') or not KR_ETF.match(key):
        return route.fulfill(status=400, headers=hd, body='{"error":"bad symbol"}')
    rows = etf_exact(key)
    if m == 'kr':   # 야후 일봉의 실제 시가·종가 — 빠진 날(ETF_YGAP)이 있음
        ETF_LOG.append(('kr', s, '', '', ''))
        gap = {d.strftime('%Y%m%d') for d in ETF_YGAP.get(key, ())}
        return route.fulfill(status=200, headers=hd, body='\n'.join('%s,%s,%s' % r for r in rows if r[0] not in gap))
    d, n = g1('d'), len(rows)   # m=kp: 그 날짜가 든 네이버 일별 시세 한 쪽(60거래일 · 1쪽 = 가장 최근) — Worker 가 쪽을 맞춰 찾은 결과
    if key in ETF_KPFIRST and d < ETF_KPFIRST[key]:   # 일별 시세 자료가 시작하기 전 날 → Worker 와 같은 200 "first=자료 첫날"
        ETF_LOG.append(('kp', s, d, g1('g'), 'first'))
        return route.fulfill(status=200, headers=hd, body='first=' + ETF_KPFIRST[key])
    t = max([i for i, r in enumerate(rows) if r[0] <= d] or [-1])
    if t < 0 or rows[t][0] != d:
        ETF_LOG.append(('kp', s, d, g1('g'), '')); return nf()
    g = (n - 1 - t) // 60 + 1
    ETF_LOG.append(('kp', s, d, g1('g'), str(g)))
    page = [r for r in rows[max(0, n - g * 60): n - (g - 1) * 60][::-1] if r[0] >= ETF_KPFIRST.get(key, '')]   # 일별 시세 자료 첫날 전 줄은 없음
    return route.fulfill(status=200, headers=hd, body='\n'.join('%s,%s,%s' % r for r in page))


BT_SYN = None


def etf_bt_route(route):
    """data/etfbt/<0~15>.json 식 묶음 · data/etfbt/r/<키>.json 금리·환율·S&P TR 앞부분 — 로컬 합성 (bt_synth)"""
    global BT_SYN
    if BT_SYN is None:
        BT_SYN = bt_synth.Synth(etf_series, etf_body)
    u = urllib.parse.urlparse(route.request.url).path
    m = re.search(r'/etfbt/(\d+)\.json$', u)
    if m:
        return route.fulfill(status=200, headers={'Content-Type': 'application/json'}, body=bt_synth.shard_body(int(m.group(1))))
    m = re.search(r'/etfbt/r/([A-Za-z0-9_]+\.json)$', u)
    body = BT_SYN.file(m.group(1)) if m else None
    return route.fulfill(status=200 if body else 404, headers={'Content-Type': 'application/json'}, body=body or '{}')


def etf_dist_route(route):
    m = re.search(r'/etfdist/(\d)\.json', route.request.url)
    route.fulfill(status=200, headers={'Content-Type': 'application/json'}, body=etf_shard(int(m.group(1))) if m else '{}')


BT_LIVE_GROUPS = (('K498400', 'K441680', 'K472150'),   # 국내 커버드콜(분배 습관 · 지수 식) — 앞에서부터
                  ('K360750', 'K379800', 'K133690'),   # 국내 상장 해외 지수
                  ('UTQQQ', 'USOXL', 'UUPRO'))          # 미국 레버리지(금리 차입 식 · 체인)


def bt_live_pick(base):
    """배포 검사에 쓸 세 종목 — 묶음마다 하나씩, '셋 다 MAX(가장 늦은 백테스트 시작) 뒤에 상장'(= 셋 다 기간 안에 상장 전 백테스트가 보임)인 첫 조합
    · 2026-12-06: 예전엔 K498400·K360750·UTQQQ 로 고정 → 11-27 재현 식 다시 맞춤(f4800fc05)에서 K498400 백테스트 시작이 1996 → 2019-09-23
      (D:O2919P 체인 오차 5.17% > 5% 한도)으로 늦어져 UTQQQ(2010 상장)가 기간 안 백테스트 0일 → 그 뒤 실사이트 회귀가 늘 실패하던 것
    · 식(data/etfbt — 매주 다시 맞춤)을 실사이트에서 읽어 고름 · 돌려줌: (종목 3개, 바꾼 까닭 글 또는 '')"""
    E = {}
    for i in range(16):
        try:
            E.update(json.loads(urllib.request.urlopen(urllib.request.Request(base + 'data/etfbt/%d.json' % i, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8')).get('e') or {})
        except Exception:
            pass
    def se(k):
        v = E.get(k[0] + ':' + k[1:]) or {}
        return (v['st'], v['s']) if isinstance(v.get('st'), int) and isinstance(v.get('s'), int) and v['st'] < v['s'] else None
    first = [g[0] for g in BT_LIVE_GROUPS]
    for combo in __import__('itertools').product(*BT_LIVE_GROUPS):
        xs = [se(k) for k in combo]
        if all(xs) and max(x[0] for x in xs) + 30 < min(x[1] for x in xs):
            if list(combo) == first:
                return first, ''
            day = lambda n: (_EP + _dt.timedelta(n)).isoformat()
            why = ' · '.join('%s 백테스트 %s~ 상장 %s' % (k, day(se(k)[0]), day(se(k)[1])) if se(k) else '%s 식 없음' % k for k in first)
            return list(combo), why
    return first, '맞는 조합 없음(식 자료를 읽지 못했거나 모두 바뀜)'


def bt_check(fail, b, local, want_live=None):
    """백테스트 화면 값 점검 — 로컬: 파이썬 기준 구현(scripts/etf_bt_fit.bt_levels + btJoin 규칙)과 날짜·가격·가상 분배까지 · 배포: 모양·문구·켜고 끄기"""
    F = lambda m: fail('etf-backtest', m)
    S_, rows, ds = b.get('s') or {}, b.get('rows') or [], b.get('ds') or []
    if not S_ or not rows:
        return F('화면 값 없음: %s' % json.dumps(b, ensure_ascii=False)[:300])
    want = ['K133690', 'K122630', 'UTQQQ', 'USSO', 'K091160', 'UQYLD', 'K289480', 'UVGT'] if local else (want_live or ['K498400', 'K360750', 'UTQQQ'])   # 배포: 셋 다 MAX(가장 늦은 백테스트 시작) 뒤에 상장(bt_live_pick)
    for k in want:
        s = S_.get(k)
        if not s or not s['bt'] or s['list'] is None or s['first'] >= s['list']:
            F('%s 백테스트 없음 또는 시작일이 상장일 뒤: %s' % (k, s and {x: s[x] for x in ('bt', 'list', 'first', 'n')})); continue
        if s['d'][s['bt']] != s['list']:
            F('%s 백테스트 마지막 다음 날 ≠ 상장일 (%s · %s)' % (k, s['d'][s['bt']], s['list']))
    # 표: 이름 아래 백테스트 줄(방법·검증 오차·색) · 기준 칸 '백테스트' · 차트 점선(상장일 전)·세로선 · 설명
    for o in rows:
        if o['key'] in want:
            if not re.search(r'(백테스트|Backtest): .+ · ((예상 오차 연 ±|expected error ±)\d+\.\d|상장 후 자료가 짧아)', o['info']) or not re.search(r'ecx-bt [gmb]$', o['cls']):
                F('%s 표 백테스트 줄 이상: %s · %s' % (o['key'], o['info'][:120], o['cls']))
            if o['bt'] <= 0 or o['list'] is None:
                F('%s 기간 안 백테스트 날 수 %s · 상장일 %s' % (o['key'], o['bt'], o['list']))
            if o['pDay'] < o['list'] and not re.search(r'^\d{4}[.-]\d\d[.-]\d\d (백테스트|backtest)', o['cell']):
                F('%s 기준 칸에 백테스트 표시 없음: %s' % (o['key'], o['cell'][:80]))
            if not re.search(r'(상장|Listed) \d{4}[.-]\d\d[.-]\d\d · ((백테스트|backtest from) \d{4}|<em>|기간 중|backtest starts)', o['cell']):
                F('%s 기준 칸 아래 상장·백테스트 시작 표시 없음: %s' % (o['key'], o['cell'][-80:]))
    lab = {o['key']: o for o in rows}
    for d_ in ds:
        o = next((x for x in rows if x['key'] in want and x['list'] == d_['lx']), None)
        if d_['lx'] is not None and (not d_['dash'] or d_['dash'][0] != [4, 3] or d_['dash'][1] is not None):
            F('차트 점선 구간 이상(상장일 전 점선 · 뒤 실선): %s' % d_)
    if sum(1 for d_ in ds if d_['lx'] is not None) < len(want):
        F('차트 상장일 세로선(lx) 수 %d (기대 %d 이상)' % (sum(1 for d_ in ds if d_['lx'] is not None), len(want)))
    if not re.search(r'(점선|Dashed) = (상장 전 백테스트|pre-listing backtest)', b.get('note', '')):
        F('기간 설명에 점선·백테스트 설명 없음: %s' % b.get('note', '')[-200:])
    firsts = [S_[k]['first'] for k in S_ if S_[k]]
    if b.get('w') and firsts and b['w']['S'] != max(firsts):
        F('MAX 기준일 %s ≠ 백테스트 포함 가장 늦은 시작 %s' % (b['w']['S'], max(firsts)))
    off = b.get('off') or {}
    if not off or '&bt=0' not in off.get('hash', '') or any(x != 0 for x in off.get('bt', [1])) or off.get('dashed') != 0:
        F('백테스트 끄기 → 실제 기간만·주소 bt=0·점선 없음 이 아님: %s' % off)
    elif off.get('w') != max(x for x in off.get('firsts', [0]) if x is not None):
        F('끈 뒤 MAX 기준일 %s ≠ 가장 늦은 상장일 %s' % (off.get('w'), off.get('firsts')))
    if not b.get('back') or '&bt=' in b['back'].get('hash', '') or b['back'].get('w') != (b.get('w') or {}).get('S'):
        F('다시 켜기 → 처음과 같은 MAX·주소 bt 없음 이 아님: %s' % b.get('back'))
    pz = b.get('parse') or {}
    if pz.get('bt') is not False or pz.get('box') is not False or pz.get('any') is not False or '&bt=0' not in pz.get('hash', ''):
        F('주소 &bt=0 으로 열기 → 백테스트 꺼짐(체크 해제·점선 없음)이 아님: %s' % pz)
    if not local:
        return
    # ── 로컬: 숫자까지 ──
    if 'IWM' not in b.get('note', '') or not re.search(r'백테스트 재료를 불러오지 못해|Backtest data unavailable', b.get('note', '')):
        F('재료 없는 식(UIWM) → 실제 기간만 + 경고 문구 없음: %s' % b.get('note', '')[-200:])
    if (S_.get('UIWM') or {}).get('bt'):
        F('재료 없는 UIWM 에 백테스트가 붙음')
    syn = BT_SYN or bt_synth.Synth(etf_series, etf_body)
    try:
        exp = bt_synth.expected(syn)
    except Exception as ex:
        return F('파이썬 기대값 계산 실패: %r' % ex)
    R = bt_synth.recipes()
    for k in want:
        key = k[0] + ':' + k[1:]
        e, s = exp.get(key), S_.get(k)
        if not e or not s or not s['bt']:
            F('%s 기대값·화면 값 없음' % k); continue
        if s['bt'] != e['iS'] or s['d'][:e['iS']] != e['d'][:e['iS']]:
            F('%s 백테스트 날짜 다름: 화면 %d일(%s~) · 기대 %d일(%s~)' % (k, s['bt'], s['d'][0], e['iS'], e['d'][0])); continue
        days, raw = etf_series(k)
        P, ex_ = bt_synth.joined_prices(e, R[key], raw[0])
        worst = max(abs(a / b_ - 1) for a, b_ in zip(s['p'][:e['iS']], P))
        print('    %s 백테스트 %d일 (%s~) · 가격 최대 상대 차 %.1e · 가상 분배 %d회' % (k, e['iS'], (_EP + _dt.timedelta(e['d'][0])).isoformat(), worst, len(s.get('dv') or [])), flush=True)
        if worst > 1e-9:
            F('%s 백테스트 가격(분배 뺀 시장가) 최대 상대 차 %.2e (기대 1e-9 이하)' % (k, worst))
        if s['p'][e['iS']] != raw[0]:
            F('%s 상장 첫날 가격 %s ≠ 실제 %s' % (k, s['p'][e['iS']], raw[0]))
        prof = R[key].get('dv')
        dvs = s.get('dv') or []
        if prof:
            want_ex = [e['d'][i] for i in ex_][:len(dvs)]
            if [x[0] for x in dvs] != want_ex or not dvs:
                F('%s 가상 분배 날짜 다름: 화면 %s · 기대 %s' % (k, [x[0] for x in dvs][:5], want_ex[:5]))
            else:
                dl = prof['y'] / prof['f']; tx = (prof.get('tx', 1) * 0.154) if k[0] == 'K' else 0.154
                bad = [x for x in dvs if abs(x[2] - dl * P[x[1] - 1]) > 1e-9 * max(1, x[2]) or abs(x[3] - x[2] * tx) > 1e-9 * max(1, x[3])]
                if bad:
                    F('%s 가상 분배금·세금 다름: %s' % (k, bad[:3]))
        elif dvs:
            F('%s 분배 습관이 없는데 가상 분배가 있음' % k)
    # 체인: TQQQ 백테스트는 QLD 백테스트를 이어 붙여 QQQ 상장일(합성 1999-03-10) 뒤 첫 거래일 무렵까지
    if S_.get('UTQQQ') and S_['UTQQQ']['first'] >= (bt_synth.BT_FIRST['UQLD'] - _EP).days:
        F('체인 안 됨: TQQQ 백테스트 시작 %s 가 QLD 상장일(%s) 뒤' % (S_['UTQQQ']['first'], bt_synth.BT_FIRST['UQLD']))
    # 한국거래소 옵션 지수 체인: TIGER 200커버드콜(K289480) 백테스트는 지수 식의 재현을 이어 붙여 지수 기준일(합성 2013-01-02) 전까지
    if S_.get('K289480') and S_['K289480']['first'] >= (bt_synth.KRX_FROM - _EP).days:
        F('체인 안 됨: K289480 백테스트 시작 %s 가 한국거래소 옵션 지수 기준일(%s) 뒤' % (S_['K289480']['first'], bt_synth.KRX_FROM))
    # 방법 문구: 환 노출 · 콜 매도 · 배수
    want_lab = {'K133690': r'SPY×원/달러 · 예상 오차 연 ±3\.4%p$', 'K122630': r'KODEX 200 0\.90배 \+ 위클리 콜 매도\(커버 33% · 1\.0% OTM\) · 예상 오차 연 ±5\.2%p$',
                'UTQQQ': r'QLD 1\.5배 · 예상 오차 연 ±1\.1%p \(이어 붙인 앞 구간 ±2\.0%p\)$', 'USSO': r'S&P 500 TR 2\.0배 · 예상 오차 연 ±2\.1%p$',
                'UQYLD': r'^백테스트: NASDAQ-100 BuyWrite V2\(BXNT\) · 예상 오차 연 ±1\.8%p$',
                'K289480': r'^백테스트: 코스피 200 커버드콜 ATM 지수 · 예상 오차 연 ±1\.4%p \(이어 붙인 앞 구간 ±4\.4%p\)$',
                'UVGT': r'^백테스트: 미국 IT·전자 장비 업종 총수익\(파마-프렌치\) 1\.1배 · 예상 오차 연 ±5\.0%p$'}
    for k, pat in want_lab.items():
        if not re.search(pat, (lab.get(k) or {}).get('info', '')):
            F('%s 방법 문구 %r 없음: %s' % (k, pat, (lab.get(k) or {}).get('info', '')[:140]))
    # 색 = 예상 오차(이어 붙인 앞 구간이 더 크면 그것) 연 3% 미만 초록 g · 8% 미만 노랑 m · 그 밖 빨강 b
    want_cls = {'K133690': 'm', 'K122630': 'm', 'UTQQQ': 'g', 'USSO': 'g', 'UQYLD': 'g', 'K289480': 'm', 'UVGT': 'm'}
    # 파마-프렌치 업종(P:): 미국 달력 첫날(합성 1985-01-02)부터 · 재료 파일이 대상 마지막 날 전에 끝나도(늦게 갱신) 상장 전 구간은 그대로
    if S_.get('UVGT') and S_['UVGT']['first'] != (bt_synth.CAL_FIRST['U^GSPC'] - _EP).days:
        F('UVGT 백테스트 시작 %s ≠ 미국 달력 첫날 %s (파마-프렌치 업종 재료)' % (S_['UVGT']['first'], bt_synth.CAL_FIRST['U^GSPC']))
    for k, c in want_cls.items():
        if not (lab.get(k) or {}).get('cls', '').endswith('ecx-bt ' + c):
            F('%s 오차 색 %r 아님: %s' % (k, c, (lab.get(k) or {}).get('cls')))


def bt_data_check(fail):
    """저장소의 백테스트 식 묶음(data/etfbt) 점검 — 지수 식 이름에 지수 회사 이름(Cboe) 없음 · 한국거래소 옵션 지수(D:)·모의 커버드콜(Z:) 이름은
    '한글|영문'(영문에 한글 없음) · 식이 쓰는 옵션 전략 지수(C:·D:·Z:)·파마-프렌치 업종(P:)은 화면이 받을 파일(data/etfbt/r/<키>.json)이 있음 · 쓰지 않는 파일은 없음
    · P: 파일은 화면 달력 첫날(1980-01-02) 전부터 · 1926년 값은 넣지 않음(크기)"""
    F = lambda m: fail('etf-backtest', m)
    d = os.path.join(ROOT, 'data', 'etfbt')
    used, bad = set(), []
    for i in range(16):
        try:
            e = json.load(open(os.path.join(d, '%d.json' % i), encoding='utf-8'))['e']
        except Exception as ex:
            F('식 묶음 %d 읽기 실패: %r' % (i, ex)); continue
        for k, r in e.items():
            for t in r.get('m') or []:
                if t[0][:2] in ('C:', 'D:', 'Z:', 'P:'):
                    used.add(t[0])
                nm = t[5] if len(t) > 5 else ''
                if t[0][:2] not in ('K:', 'U:') and re.search('cboe', nm, re.I):     # 지수 이름만 (Cboe Global Markets 주식 'CBOE' 같은 보유 종목은 그대로)
                    bad.append('%s 이름에 Cboe: %s' % (k, nm))
                if t[0][:2] in ('D:', 'Z:', 'P:'):
                    en = nm.split('|')[1] if '|' in nm else ''
                    if not en or re.search(r'[가-힣]', en):
                        bad.append('%s 의 %s 영문 이름 없음: %s' % (k, t[0], nm))
    for x in bad[:5]:
        F('식 이름 점검: ' + x)
    have = {f[:-5].replace('_', ':', 1) for f in os.listdir(os.path.join(d, 'r')) if re.match(r'^[CDZP]_[A-Za-z0-9]+\.json$', f)}
    if used - have:
        F('식이 쓰는 옵션 전략 지수·업종 지수 파일 없음: %s' % sorted(used - have)[:5])
    if have - used:
        F('쓰지 않는 옵션 전략 지수·업종 지수 파일 남음: %s' % sorted(have - used)[:5])
    d80 = (_dt.date(1980, 1, 2) - _dt.date(1970, 1, 1)).days
    for k in sorted(k for k in have & used if k.startswith('P:')):
        try:
            j = json.load(open(os.path.join(d, 'r', k.replace(':', '_') + '.json'), encoding='utf-8'))
            if not (d80 - 70 <= j['d0'] < d80) or len(j['a']) != len(j['dd']) + 1 or min(j['dd']) <= 0 or min(j['a']) <= 0:
                F('%s 파일 이상: 첫날 %s · 값 %d · 날 간격 %d' % (k, (_dt.date(1970, 1, 1) + _dt.timedelta(j['d0'])).isoformat(), len(j['a']), len(j['dd'])))
        except Exception as ex:
            F('%s 파일 읽기 실패: %r' % (k, ex))



def bot_etfcagr_check(fail):
    """시세 수집기(scripts/update_market_data.py) data/etfcagr.json — 무한매수법 백테스트의 TQQQ·SOXL 일봉
    · 종가가 확정되지 않은 오늘 일봉(정규장 끝 + 15분 전 = 장중 값)은 넣지 않음 · 16:15 ET 뒤엔 바로 확정 일봉을 받음
    · 확인할 때 TQQQ 하나만 먼저 받아 보고 같으면 나머지 종목은 받지 않음 · 한 종목이라도 뒤처졌거나 값이 바뀌면 모두 다시 받음
    (가짜 야후 응답과 바꿔 끼운 시각으로 — 네트워크 안 씀)"""
    import importlib.util, tempfile, contextlib, io, datetime as dt
    F = lambda m: fail('muhan-backtest', '시세 수집기 etfcagr: ' + m)
    spec = importlib.util.spec_from_file_location('umd_check', os.path.join(ROOT, 'scripts', 'update_market_data.py'))
    M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
    at = lambda y, mo, d, h, mi: dt.datetime(y, mo, d, h, mi, tzinfo=M.NY).timestamp()      # 뉴욕 시각 → 유닉스 초
    days, x = [], dt.date(2025, 9, 1)
    while x <= dt.date(2026, 10, 12):                                                          # 평일 일봉 (마지막 = 10-12 월)
        if x.weekday() < 5:
            days.append(x)
        x += dt.timedelta(days=1)
    reg = {'start': at(2026, 10, 12, 9, 30), 'end': at(2026, 10, 12, 16, 0)}
    st, calls = {'close': 150.0, 'down': ()}, []
    def chart(sym, q):
        calls.append(sym)
        if sym in st['down']:
            raise RuntimeError('야후 오류(시험)')
        ts = [int(dt.datetime(d.year, d.month, d.day, 9, 30, tzinfo=M.NY).timestamp()) for d in days]
        c = [100 + i * 0.1 for i in range(len(days))]; c[-1] = st['close']
        op = [v * 0.995 for v in c]; op[5] = c[5] * 1.5; op[6] = c[6] * 1.012; op[7] = None; op[8] = c[8] * 0.986   # 시가: 범위 밖 0.5% 넘음 → 0 · 조금 위 → 고가로 · 없음 → 0 · 조금 아래 → 저가로
        return {'meta': {'currentTradingPeriod': {'regular': reg}}, 'timestamp': ts,
                'indicators': {'quote': [{'close': c, 'high': [v * 1.01 for v in c], 'low': [v * 0.99 for v in c], 'open': op}]},
                'events': {'dividends': {'a': {'date': ts[-30], 'amount': 0.05}}}}
    M.yahoo_chart = chart
    M.ETFCAGR = os.path.join(tempfile.mkdtemp(), 'etfcagr.json')
    def run(when, close=None, down=()):
        calls.clear(); st['down'] = down
        if close is not None:
            st['close'] = close
        t = at(*when); M.utc_now = lambda: dt.datetime.fromtimestamp(t, dt.timezone.utc).replace(tzinfo=None)
        with contextlib.redirect_stdout(io.StringIO()):
            M.build_etfcagr()
        return json.load(open(M.ETFCAGR, encoding='utf-8'))
    last = lambda s: dt.date.fromordinal(719163 + s['d0'] + sum(s['dd'])).isoformat()
    n = len(M.ETF_CAGR)
    def same(name, ok, info):
        if not ok:
            F('%s — %s' % (name, info))
    j = run((2026, 10, 12, 9, 45))                                   # 처음(파일 없음) · 장중 → 모두 받고 오늘 일봉은 뺌
    same('처음 장중 수집', len(calls) == n and all(last(j['series'][k]) == '2026-10-09' for k in M.ETF_CAGR) and j['series']['TQQQ'].get('h'),
         '받은 %d회 · TQQQ 마지막 %s' % (len(calls), last(j['series']['TQQQ'])))
    run((2026, 10, 12, 13, 0)); same('장중·6시간 안 → 확인 안 함', calls == [], calls)
    j2 = run((2026, 10, 12, 16, 5))                                  # 6시간 지남 · 마감 15분 전(종가 미확정) → TQQQ 만 확인, 그대로
    same('마감 직후(16:05) → TQQQ 하나만 확인·그대로', calls == ['TQQQ'] and j2 == j, calls)
    j = run((2026, 10, 12, 16, 20))                                  # 16:15 뒤 → 확정 일봉 생김 → 모두 받음 (TQQQ 는 한 번만)
    same('16:20 → 확정 일봉 받기', calls == ['TQQQ'] + [k for k in M.ETF_CAGR if k != 'TQQQ'] and all(last(j['series'][k]) == '2026-10-12' for k in M.ETF_CAGR)
         and j['series']['SOXL']['c'][-1] == 150.0, '받은 %s · TQQQ 마지막 %s' % (calls, last(j['series']['TQQQ'])))
    run((2026, 10, 12, 16, 35), close=151.0); same('확정 뒤 15분 → 확인 안 함', calls == [], calls)
    j = run((2026, 10, 12, 22, 30))                                  # 6시간 뒤 → 정정된 종가(151) → 모두 다시 받음
    same('6시간 뒤 정정 반영', len(calls) == n and j['series']['UPRO']['c'][-1] == 151.0, calls)
    j2 = run((2026, 10, 13, 10, 0)); same('다음 날 장중 · 새 일봉 없음 → TQQQ 하나만', calls == ['TQQQ'] and j2 == j, calls)
    run((2026, 10, 17, 17, 0)); same('토요일 · 6시간 안 아님 → TQQQ 하나만', calls == ['TQQQ'], calls)
    j['updated'] = '2026-10-12T19:46:00Z'                                             # 예전 수집기가 장중(15:46)에 넣은 일봉 (모든 종목)
    for k in M.ETF_CAGR:
        j['series'][k]['c'][-1] = 149.0
    json.dump(j, open(M.ETFCAGR, 'w', encoding='utf-8'))
    j = run((2026, 10, 12, 16, 20)); same('장중에 저장된 값 → 16:15 뒤 확정값으로', len(calls) == n and all(j['series'][k]['c'][-1] == 151.0 for k in M.ETF_CAGR), calls)
    j['series']['SOXL'] = dict(j['series']['SOXL'], dd=j['series']['SOXL']['dd'][:-1], c=j['series']['SOXL']['c'][:-1], h=j['series']['SOXL']['h'][:-1], l=j['series']['SOXL']['l'][:-1])
    j['updated'] = '2026-10-12T21:00:00Z'; json.dump(j, open(M.ETFCAGR, 'w', encoding='utf-8'))
    j = run((2026, 10, 13, 4, 0), down=('SPY',))                     # SOXL 하루 뒤처짐 → TQQQ 가 같아도 모두 다시 · SPY 실패는 직전값 유지
    same('뒤처진 종목 → 모두 다시 받기', len(calls) == n and last(j['series']['SOXL']) == '2026-10-12' and last(j['series']['SPY']) == '2026-10-12', calls)
    T = j['series']['TQQQ'] if 'TQQQ' in j['series'] else {}
    want = [round((100 + i * 0.1) * 0.995, 4) for i in range(5)] + [0, round((100 + 6 * 0.1) * 1.01, 4), 0, round((100 + 8 * 0.1) * 0.99, 4), round((100 + 9 * 0.1) * 0.995, 4)]
    same('시가 o (TQQQ·SOXL 만 · 종가와 같은 길이 · 저가~고가 밖 0.5% 넘으면 0 · 조금 벗어나면 안으로 · 없으면 0)',
         T.get('o') is not None and len(T['o']) == len(T['c']) and T['o'][:10] == want and j['series']['SOXL'].get('o') and len(j['series']['SOXL']['o']) == len(j['series']['SOXL']['c'])
         and all('o' not in j['series'][k] for k in M.ETF_CAGR if k not in M.ETFCAGR_HIGH), (T.get('o') or [])[:10])
    del j['series']['SOXL']['o']; j['updated'] = '2026-10-13T08:30:00Z'; json.dump(j, open(M.ETFCAGR, 'w', encoding='utf-8'))
    j = run((2026, 10, 13, 5, 0))                                    # 30분 전 갱신이지만 시가(o)가 없는 예전 형식 → 모두 다시 받아 채움
    same('시가 없는 예전 형식 → 바로 모두 다시 받기', len(calls) == n and j['series']['SOXL'].get('o'), calls)
    ops = M.open_session_start({'meta': {'currentTradingPeriod': {'regular': reg}}}, at(2026, 10, 12, 16, 14)), M.open_session_start({'meta': {'currentTradingPeriod': {'regular': reg}}}, at(2026, 10, 12, 16, 16)), M.open_session_start({}, at(2026, 10, 12, 11, 0))
    same('정규장 끝 + 15분 경계', ops == (reg['start'], None, None), ops)

    # 장 마감 뒤 정상 저장한 일봉이 다음 수집 때 null 또는 짧은 응답으로 사라지는 경우
    from unittest.mock import patch
    def broken(sym, q):
        data = chart(sym, q)
        if sym == 'TQQQ':
            data['indicators']['quote'][0]['close'][-1] = None
        elif sym == 'SOXL':
            data['timestamp'].pop()
        elif sym == 'SPY':
            data['indicators']['quote'][0]['close'][-3] = None
        elif sym == 'QQQ' and calls.count(sym) == 1:
            data['indicators']['quote'][0]['close'][-1] = None
        return data
    with patch.object(M, 'yahoo_chart', broken), patch.object(M.time, 'sleep'):
        damaged = run((2026, 10, 13, 12, 0), close=153.0)
    for k in ('TQQQ', 'SOXL', 'SPY'):
        same(k + ' 누락 재시도 후 기존 일봉 보존', calls.count(k) == 2 and damaged['series'][k] == j['series'][k], calls)
    same('재수집 성공 시 정정 반영', calls.count('QQQ') == 2 and damaged['series']['QQQ']['c'][-1] == 153.0, calls)
    days.append(dt.date(2026, 10, 13))
    partial = run((2026, 10, 13, 18, 30), down=('TQQQ',))
    same('확인 종목 실패 시 직전값 보존', last(partial['series']['TQQQ']) == '2026-10-12', calls)
    healed = run((2026, 10, 13, 18, 45))
    same('확인 종목만 뒤처져도 6시간을 기다리지 않음', all(last(healed['series'][k]) == '2026-10-13' for k in M.ETF_CAGR), calls)


# 배포 사이트: 모의 커버드콜(Z:)을 쓰는 ETF 백테스트 — 화면이 읽은 식(S.btS)과 받은 재료(S.dep)를 그대로 돌려줌
BTZ_JS = """async (n) => {
  const W = ms => new Promise(r => setTimeout(r, ms)), S = window.ECXdebug && ECXdebug.S;
  if (!S) return { none: true };
  const busy = () => Object.keys(S.pend).length || Object.keys(S.distP).length || Object.keys(S.exP).length || Object.keys(S.pgP).length || Object.keys(S.btP).length || Object.keys(S.depP).length;
  for (let i = 0; i < 900; i++) { if (S.ready && S.sel.length === n && !busy() && S.sel.every(s => !S.data[s.k + s.c] || ECXdebug.prepOf(s))) { await W(80); if (!busy()) break; } await W(100); }
  const sh = k => { let s = 0; for (let i = 0; i < k.length; i++) s += k.charCodeAt(i); return s % 16; };
  const rcOf = k => (S.btS[sh(k)] || {})[k] || null;
  ${ROW_OF}
  return { s: S.sel.map(it => {
      const s = ECXdebug.prepOf(it), key = it.k + ':' + it.c, rc = rcOf(key);
      const tr = rowOf(S, it), b = tr && tr.querySelector('.ecx-bt'), need = [];
      const walk = (r, depth) => r.m.forEach(t => { need.push(t[0]); const c0 = t[0].charAt(0), fr = rcOf(t[0]);
        if (depth <= 3 && (c0 === 'K' || c0 === 'U' || c0 === 'D') && fr && fr.ec != null && fr.ec <= 0.05) walk(fr, depth + 1); });
      if (rc) walk(rc, 1);
      return { key, first: s ? s.d[0] : null, bt: s ? (s.bt || 0) : 0, info: b ? b.textContent : '', cls: b ? b.className : '',
               rc: rc ? { st: rc.st, x: rc.x, xc: rc.xc, names: rc.m.map(t => [t[5] || '', !!t[6]]) } : null, need }; }),
    dep: Object.keys(S.dep), depErr: Object.keys(S.depErr), btErr: Object.keys(S.btErr) };
}""".replace('${ROW_OF}', bt_synth.ROW_OF_JS)


def bt_zsim_live(page, base, fail, errs, ignorable):
    """배포 사이트 점검 — 모의 커버드콜(Z:)을 직접 쓰거나 Z 를 쓰는 한국거래소 지수 식을 이어 붙이는 국내 ETF(저장소 식에서 최대 3개)
    · 백테스트 시작일(화면이 재료로 계산) = 식의 st(파이썬) · 재료 받기 오류 없음 · 이어 붙인 식이 쓰는 Z·D 파일을 실제로 받음
    · 방법 문구: 한국어판 = 지수 이름 한글 · 영어판 = 영문 · 예상 오차(앞 구간 포함)·색이 식 값과 같음 — 기대값은 화면이 읽은 식에서(배포 시차에도 맞게)"""
    F = lambda m: fail('etf-backtest', m)
    d = os.path.join(ROOT, 'data', 'etfbt')
    R = {}
    for i in range(16):
        R.update(json.load(open(os.path.join(d, '%d.json' % i), encoding='utf-8'))['e'])
    zd = {k for k, r in R.items() if k.startswith('D:') and any(t[0].startswith('Z:') for t in r['m']) and r.get('ec') is not None and r['ec'] <= 0.05}
    picks = sorted((k for k, r in R.items() if k.startswith('K:') and any(t[0].startswith('Z:') or t[0] in zd for t in r['m'])), key=lambda k: (R[k]['st'], k))[:3]
    if not picks:
        return F('모의 커버드콜(Z:)을 쓰는 국내 ETF 식이 저장소에 없음')
    hash_ = '#e=%s&p=MAX' % ','.join('K' + k[2:] for k in picks)
    ep = _dt.date(1970, 1, 1)
    for lang, pre in (('ko', ''), ('en', 'en/')):
        errs.clear()
        page.goto('about:blank'); page.goto(base + pre + 'etf-compare/' + hash_, wait_until='load')
        try:
            z = page.evaluate(BTZ_JS, len(picks))
        except Exception as ex:
            F('[%s] 모의 커버드콜 점검 실행 실패: %r' % (lang, ex)); continue
        if z.get('none'):
            F('[%s] ECXdebug 없음' % lang); continue
        if z['depErr'] or z['btErr']:
            F('[%s] 백테스트 재료·식 받기 실패: %s · %s' % (lang, z['depErr'][:5], z['btErr'][:5]))
        used_z = False
        for o in z['s']:
            rc = o['rc']
            if not rc:
                F('[%s] %s 화면이 백테스트 식을 못 읽음' % (lang, o['key'])); continue
            if not o['bt'] or o['first'] != rc['st']:
                F('[%s] %s 백테스트 시작 %s ≠ 식 %s (백테스트 %d일)' % (lang, o['key'], o['first'] and (ep + _dt.timedelta(o['first'])).isoformat(),
                                                              (ep + _dt.timedelta(rc['st'])).isoformat(), o['bt']))
            zk = [k for k in o['need'] if k[:2] in ('Z:', 'D:')]
            used_z = used_z or any(k.startswith('Z:') for k in zk)
            miss = [k for k in zk if k not in z['dep']]
            if miss:
                F('[%s] %s 이어 붙인 식의 옵션 지수·모의 파일을 받지 않음: %s' % (lang, o['key'], miss[:5]))
            x, xc = rc['x'], rc.get('xc')
            if x is None:
                F('[%s] %s 식에 예상 오차가 없음' % (lang, o['key'])); continue
            shown = xc if (xc is not None and xc > x * 1.05 + 0.0005) else None
            names = [nm.split('|')[1 if lang == 'en' else 0] for nm, cc in rc['names'] if '|' in nm and not cc]   # 옵션 지수·모의('한글|영문') 이름
            want = ('Backtest: ' if lang == 'en' else '백테스트: ', ('expected error ±%.1fpp/yr' if lang == 'en' else '예상 오차 연 ±%.1f%%p') % (100 * x))
            tail = (' (chained earlier part ±%.1fpp)' if lang == 'en' else ' (이어 붙인 앞 구간 ±%.1f%%p)') % (100 * shown) if shown else ''
            if not o['info'].startswith(want[0]) or (want[1] + tail) not in o['info'] or not o['info'].endswith(want[1] + tail) \
                    or any(nm not in o['info'] for nm in names):
                F('[%s] %s 방법 문구가 식과 다름: %s (기대 이름 %s · %s%s)' % (lang, o['key'], o['info'][:160], names, want[1], tail))
            w_ = max(x, shown or 0)
            if not o['cls'].endswith('ecx-bt ' + ('g' if w_ < 0.03 else 'm' if w_ < 0.08 else 'b')):
                F('[%s] %s 오차 색 %s (예상 오차 %.4f)' % (lang, o['key'], o['cls'], w_))
            if lang == 'en' and any(re.search(r'[가-힣]', nm) for nm in names):
                F('[en] %s 지수 이름에 한글: %s' % (o['key'], names))
        if not used_z:
            F('[%s] 고른 ETF(%s)의 식이 모의 커버드콜 파일(Z:)을 쓰지 않음 — 화면 식: %s' % (lang, ','.join(picks), [o['need'] for o in z['s']]))
        for t in [t for t, u in errs if not ignorable(t, u)][:3]:
            F('[%s] 모의 커버드콜 점검 콘솔 오류: %s' % (lang, t[:200]))
    print('    모의 커버드콜 실사이트 점검: %s' % ', '.join('%s(%s~)' % (k[2:], (ep + _dt.timedelta(R[k]['st'])).isoformat()) for k in picks), flush=True)


def bt_ff_live(page, base, fail, errs, ignorable):
    """배포 사이트 점검 — 파마-프렌치 업종(P:)을 쓰는 미국 ETF 식(XLK 가 있으면 XLK + 시작이 가장 이른 것 · 최대 2개)
    · 백테스트 시작일(화면이 재료로 계산) = 식의 st · 재료 받기 오류 없음 · P_*.json 을 실제로 받음 · 한국어판 이름 한글 · 영어판 영문 · 예상 오차·색 = 식 값
    · 어느 식도 P: 를 쓰지 않으면 실패 (자료실 받기가 멈췄거나 갱신이 6달 넘게 늦어 후보에서 빠진 것 — etf_bt_fit.py P_LAG_MAX)"""
    F = lambda m: fail('etf-backtest', m)
    d = os.path.join(ROOT, 'data', 'etfbt')
    R = {}
    for i in range(16):
        R.update(json.load(open(os.path.join(d, '%d.json' % i), encoding='utf-8'))['e'])
    use = sorted((k for k, r in R.items() if k.startswith('U:') and any(t[0].startswith('P:') for t in r['m'])), key=lambda k: (R[k]['st'], k))
    if not use:
        return F('파마-프렌치 업종(P:)을 쓰는 미국 ETF 식이 저장소에 없음 (자료실 받기·갱신 지연 확인)')
    picks = (['U:XLK'] if 'U:XLK' in use else []) + [k for k in use if k != 'U:XLK'][:2 - (1 if 'U:XLK' in use else 0)]
    hash_ = '#e=%s&p=MAX' % ','.join('U' + k[2:] for k in picks)
    ep = _dt.date(1970, 1, 1)
    for lang, pre in (('ko', ''), ('en', 'en/')):
        errs.clear()
        page.goto('about:blank'); page.goto(base + pre + 'etf-compare/' + hash_, wait_until='load')
        try:
            z = page.evaluate(BTZ_JS, len(picks))
        except Exception as ex:
            F('[%s] 업종 지수 점검 실행 실패: %r' % (lang, ex)); continue
        if z.get('none'):
            F('[%s] ECXdebug 없음' % lang); continue
        if z['depErr'] or z['btErr']:
            F('[%s] 백테스트 재료·식 받기 실패: %s · %s' % (lang, z['depErr'][:5], z['btErr'][:5]))
        for o in z['s']:
            rc = o['rc']
            if not rc:
                F('[%s] %s 화면이 백테스트 식을 못 읽음' % (lang, o['key'])); continue
            if not o['bt'] or o['first'] != rc['st']:
                F('[%s] %s 백테스트 시작 %s ≠ 식 %s (백테스트 %d일)' % (lang, o['key'], o['first'] and (ep + _dt.timedelta(o['first'])).isoformat(),
                                                              (ep + _dt.timedelta(rc['st'])).isoformat(), o['bt']))
            pk = [k for k in o['need'] if k.startswith('P:')]
            if not pk or any(k not in z['dep'] for k in pk):
                F('[%s] %s 업종 지수 파일을 받지 않음: 필요 %s · 받은 것 %s' % (lang, o['key'], pk, [k for k in z['dep'] if k.startswith('P:')]))
            names = [nm.split('|')[1 if lang == 'en' else 0] for nm, cc in rc['names'] if '|' in nm and not cc]
            if not names or any(nm not in o['info'] for nm in names):
                F('[%s] %s 방법 문구에 업종 지수 이름 없음: %s (기대 %s)' % (lang, o['key'], o['info'][:160], names))
            if lang == 'en' and (any(re.search(r'[가-힣]', nm) for nm in names) or re.search(r'[가-힣]', o['info'])):
                F('[en] %s 방법 문구에 한글: %s' % (o['key'], o['info'][:160]))
            x, xc = rc['x'], rc.get('xc')
            shown = xc if (xc is not None and x is not None and xc > x * 1.05 + 0.0005) else None
            w_ = max(x or 0, shown or 0)
            if not o['cls'].endswith('ecx-bt ' + ('g' if w_ < 0.03 else 'm' if w_ < 0.08 else 'b')):
                F('[%s] %s 오차 색 %s (예상 오차 %.4f)' % (lang, o['key'], o['cls'], w_))
        for t in [t for t, u in errs if not ignorable(t, u)][:3]:
            F('[%s] 업종 지수 점검 콘솔 오류: %s' % (lang, t[:200]))
    print('    파마-프렌치 업종 실사이트 점검: %s' % ', '.join('%s(%s~ · %s)' % (k[2:], (ep + _dt.timedelta(R[k]['st'])).isoformat(),
                                                                  '+'.join(t[0] for t in R[k]['m'])) for k in picks), flush=True)


def etf_expect(keys, S, mode, E=None, open_=False):
    """기대값 {종목: {ret, tax, fee, n, nk, na, nf, span, mdd, vol, p0, pE, pDay, pKind, endDay}} — 화면 stats·valueSeries 와 같은 규칙을 따로 구현
       S·E: 1970-01-01 기준 일수 (E 없으면 마지막 거래일)
       open_=False (1M·3M·6M·1Y·YTD): 기준 = S 이하 마지막 거래일 종가 (S 뒤에 상장했으면 상장일 시가)
       open_=True  (MAX·기간설정)    : 기준 = S 이상 첫 거래일 시가 · 끝 = E 이하 마지막 거래일 종가
       mode: px 시장가(실제 가격 변화만, 세금·수수료 없음) · nav 기준가(분배금에서 세금을 떼고 재투자 수수료를 뺀 만큼 분배락 전날 종가 − 분배금에 재투자,
             국내 과세표준 × 15.4% · 미국 배당 × 15.4% · 처음 매수·마지막 매도 수수료 없음)"""
    out = {}
    for k in keys:
        days, raw = etf_series(k)
        op = etf_opens(k, raw)
        dn = [(d - _EP).days for d in days]
        ei = max(i for i, x in enumerate(dn) if x <= (dn[-1] if E is None else E))
        if open_:
            bi, ob = min(i for i, x in enumerate(dn) if x >= S), True
        else:
            le = [i for i, x in enumerate(dn) if x <= S]
            bi, ob = (le[-1], False) if le else (0, True)
        p0 = op[bi] if ob else raw[bi]
        alld = etf_dists(k, raw)
        dv = [(i, a, t) for i, a, t in alld if bi < i <= ei]
        known = [(a, t) for i, a, t in alld if t is not None]
        ratio = sum(t for a, t in known) / sum(a for a, t in known) if known else None
        o = {'n': len(dv), 'nk': 0, 'na': 0, 'nf': 0, 'tax': 0.0, 'fee': 0.0, 'span': dn[ei] - dn[bi] + (1 if ob else 0),
             'p0': p0, 'pE': raw[ei], 'pDay': dn[bi], 'pKind': 'o' if ob else 'c', 'endDay': dn[ei]}
        if k[0] == 'K':
            for i, a, t in dv:
                o['nk' if t is not None else 'na' if ratio is not None else 'nf'] += 1
        fee, u, j, v = ETF_FEE[k[0]], 1 / p0, 0, []
        for t in range(bi, ei + 1):
            while j < len(dv) and dv[j][0] == t:
                i, a, tx = dv[j]; j += 1
                if mode == 'nav':
                    x = raw[i - 1] - a
                    tax = a * 0.154 if k[0] == 'U' else (tx if tx is not None else a * (ratio if ratio is not None else 1.0)) * 0.154
                    cash = u * (a - tax); buy = cash / (1 + fee)
                    o['tax'] += u * tax; o['fee'] += cash - buy
                    u += buy / x
            v.append(u * raw[t] if mode == 'nav' else raw[t] / p0)
        pk, mdd, cnt, sm, sq = 1.0, 0.0, 0, 0.0, 0.0
        for t, x in enumerate(v):
            pk = max(pk, x); mdd = min(mdd, x / pk - 1)
            if t > 0:
                r = _math.log(x / v[t - 1]); cnt += 1; sm += r; sq += r * r
        o['ret'], o['mdd'] = v[-1] - 1, mdd
        o['vol'] = _math.sqrt(max(0.0, (sq - sm * sm / cnt) / (cnt - 1))) * _math.sqrt(252) if cnt >= 5 else None
        out[k] = o
    return out


def etf_cmp(fail, where, got, exp, fields=('ret', 'tax', 'fee', 'mdd', 'vol', 'p0', 'pE', 'pDay', 'pKind', 'endDay')):
    """화면 값(got)과 기대값(exp) 비교 · 수익률·CAGR·연환산·분배 횟수까지"""
    for f in fields:
        g, e = got.get(f), exp.get(f)
        if isinstance(e, str) or e is None or g is None:
            if g != e: fail('etf-compare', '%s %s: 화면 %s · 기대 %s' % (where, f, g, e))
        elif abs(g - e) > 1e-9 * max(1.0, abs(e)):
            fail('etf-compare', '%s %s: 화면 %.10f · 기대 %.10f' % (where, f, g, e))
    if [got.get('n'), got.get('nk'), got.get('na'), got.get('nf')] != [exp['n'], exp['nk'], exp['na'], exp['nf']]:
        fail('etf-compare', '%s 분배 횟수(전체·공개·평균·전액) 화면 %s · 기대 %s' % (where, [got.get('n'), got.get('nk'), got.get('na'), got.get('nf')], [exp['n'], exp['nk'], exp['na'], exp['nf']]))
    cg = (1 + exp['ret']) ** (365.25 / exp['span']) - 1 if exp['span'] >= 365 else None
    an = exp['ret'] * 365.25 / exp['span']
    if (got.get('cagr') is None) != (cg is None) or (cg is not None and abs(got['cagr'] - cg) > 1e-9) or got.get('ann') is None or abs(got['ann'] - an) > 1e-9:
        fail('etf-compare', '%s CAGR·연환산: 화면 %s · %s · 기대 %s · %s' % (where, got.get('cagr'), got.get('ann'), cg, an))


# ── ETF 차트 비교 실제 가격 점검 (--etf-audit · 배포된 사이트) ──
#   화면이 표에 보여 주고 계산에 쓴 기준·끝 가격을 독립 출처와 맞춰 봄: 국내 ETF·지수 = 네이버 일별 시세(m.stock) · 미국 = 야후 일봉
#   (화면은 국내 ETF 실제 가격을 야후 일봉(Worker m=kr)으로, 빠진 날만 네이버 일별 시세(m=kp)로 받음 → 출처가 달라도 같아야 함)
#   (조합, {종목: (기준 날짜, 시가 o·종가 c)} 정답) — 2024-12-03 = KODEX 200타겟위클리커버드콜(498400) 상장일
ETF_AUDIT = [('#e=K498400,IKOSPI&p=MAX&bt=0', {'K498400': ('2024-12-03', 'o'), 'IKOSPI': ('2024-12-03', 'o')}),   # 실제 가격 점검이라 상장 전 백테스트는 끔
             ('#e=K069500,K360750,K498400,USPY,ISPX&p=1Y&bt=0', None),
             ('#e=K069500,K498400,IKOSPI,USPY&p=C20250102-20250630&bt=0', None)]
ETF_AUDIT_JS = """() => { const S = window.ECXdebug && ECXdebug.S, R = S && S.last, X = window.ECX; if (!R || !R.list) return null;
  const tr = [...document.querySelectorAll('#ecx-stats tr')];
  return { per: S.per, mode: S.mode, err: R.err || null, n: S.sel.length, rows: R.list.map(o => { const it = S.sel[o.i], x = S.by[it.k + it.c] || {}, st = o.st;
    return { key: it.k + it.c, k: it.k, c: it.c, sym: x.sym || '', rg: x.rg || it.k, pDay: X.ymdOf(st.pDay), pKind: st.pKind, p0: st.p0, endDay: X.ymdOf(st.endDay), pE: st.pE,
             xb: st.xb, xe: st.xe, ret: st.ret, cell: tr[o.i] && tr[o.i].cells[6] ? tr[o.i].cells[6].textContent : '' }; }) }; }"""


def http_text(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'}), timeout=30) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception:
            if i == tries - 1: raise
            time.sleep(2 + i * 3)


class Actual:
    """독립 출처의 실제 가격 {YYYYMMDD: (시가, 종가)} — 국내 ETF: m.stock api/stock · 국내 지수: api/index · 미국: 야후 일봉"""
    def __init__(self):
        self.c = {}

    def kr(self, kind, sym, ymd):
        m = self.c.setdefault((kind, sym), {'rows': {}, 'g': 0, 'end': False})
        f = lambda v: float(str(v).replace(',', '')) if v not in (None, '') else None
        while ymd not in m['rows'] and not m['end'] and m['g'] < 60 and (not m['rows'] or min(m['rows']) > ymd):   # 1쪽 = 가장 최근 → 그 날짜가 나올 때까지 옛날 쪽으로
            m['g'] += 1
            a = json.loads(http_text('https://m.stock.naver.com/api/%s/%s/price?pageSize=60&page=%d' % (kind, sym, m['g'])))
            if not a: m['end'] = True; break
            for x in a:
                m['rows'][str(x.get('localTradedAt', '')).replace('-', '')] = (f(x.get('openPrice')), f(x.get('closePrice')))
        return m['rows'].get(ymd)

    def us(self, sym, ymd):
        if sym not in self.c:
            try:
                now = int(time.time())
                j = json.loads(http_text('https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=%d&period2=%d&interval=1d&includePrePost=false'
                                         % (urllib.parse.quote(sym), now - 3 * 366 * 86400, now + 86400)))
                r = j['chart']['result'][0]; off = r['meta'].get('gmtoffset') or 0; q = r['indicators']['quote'][0]
                self.c[sym] = {time.strftime('%Y%m%d', time.gmtime(t + off)): (o, c) for t, o, c in zip(r['timestamp'], q['open'], q['close']) if c}
            except Exception as e:
                print('  ! 야후 %s 받기 실패 (미국 가격 대조 건너뜀): %s' % (sym, str(e)[:80]), flush=True)
                self.c[sym] = None
        return 'skip' if self.c[sym] is None else self.c[sym].get(ymd)


KCMP_SYMS = {'simulator': ('kodex', '498400.KS'), 'sol': ('sol', '0167B0.KS'), 'tiger': ('tiger', '0104N0.KS'),
             'tigerdiv': ('tigerdiv', '472150.KS'), 'tigersemi': ('tigersemi', '0177R0.KS')}


def admin_page(ctx, attach):
    """관리자 전용 화면(자산 속도·SMA 백테스트들 — 72루틴 둘은 2026-12-06 공개) 검사용 탭 — 시작 스크립트로 window.__dcAdminTest = 1 → [ADMIN] 화면 잠금만 풂 (계정·서버는 건드리지 않음)"""
    pg = ctx.new_page()
    pg.add_init_script('window.__dcAdminTest = 1;')
    attach(pg)
    return pg


def admin_lock_check(page, base, fail, routes):
    """로그인하지 않은 방문자: 관리자 전용 화면은 잠김 안내만 · 시작 함수(자료 받기·계정 동기화)를 부르지 않음 · 홈·허브·하단 사이트맵·sitemap.xml 에 링크 없음"""
    adm = [r for r in routes if r.get('admin')]
    if not adm:
        fail('admin', 'routes.json 에 관리자 전용 화면("admin": true)이 없음'); return
    page.goto(base + 'robots.txt'); page.evaluate("() => { localStorage.removeItem('dc_auth'); }")
    for r in adm:
        page.goto(base + r['path'] + '/', wait_until='load'); page.wait_for_timeout(1200)
        x = page.evaluate("""(id) => { const pg = document.getElementById(id), lk = pg && pg.querySelector(':scope > .adm-lock');
            return { pg: !!pg, lock: !!lk && getComputedStyle(lk).display !== 'none', txt: lk ? lk.innerText : '',
                     vis: pg ? [...pg.children].filter(c => c !== lk && getComputedStyle(c).display !== 'none').length : -1, ok: pg && pg.classList.contains('adm-ok'),
                     as: !!(window.ASPEED && ASPEED.state().ready), t7: (document.getElementById('t7-root') || { innerHTML: '' }).innerHTML.length,
                     s2: (document.getElementById('s2-root') || { innerHTML: '' }).innerHTML.length + (window.S2debug && S2debug.last() ? 1 : 0)
                         + (document.getElementById('tb-root') || { innerHTML: '' }).innerHTML.length + (window.TBdebug && TBdebug.last() ? 1 : 0)
                         + (document.getElementById('sx-root') || { innerHTML: '' }).innerHTML.length + (window.SXdebug && SXdebug.last() ? 1 : 0)
                         + (document.getElementById('sp-root') || { innerHTML: '' }).innerHTML.length + (window.SPdebug && SPdebug.last() ? 1 : 0)
                         + (document.getElementById('s3-root') || { innerHTML: '' }).innerHTML.length + (window.S3debug && S3debug.last() ? 1 : 0),
                     robots: (document.querySelector('meta[name=robots]') || {}).content || '' }; }""", 'page-' + r['tab'])
        if not x['pg'] or not x['lock'] or x['vis'] or x['ok'] or '관리자 전용' not in x['txt']:
            fail(r['path'], '관리자 전용 화면이 잠기지 않음: %s' % x)
        if x['as'] or x['t7'] or x['s2']:
            fail(r['path'], '잠긴 화면인데 시작 함수가 돌았음: %s' % x)
        if 'noindex' not in x['robots']:
            fail(r['path'], '관리자 전용 화면에 noindex 없음')
    page.goto(base, wait_until='load'); page.wait_for_timeout(300)
    hrefs = page.evaluate("() => [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'))")
    bad = [h for h in hrefs for r in adm if h.rstrip('/').split('/')[-1] == r['path'] and 'learn' not in h]
    if bad:
        fail('', '홈에 관리자 전용 화면 링크: %s' % bad[:3])
    try:
        sm = urllib.request.urlopen(urllib.request.Request(base + 'sitemap.xml', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8')
        for r in adm:
            if '/' + r['path'] + '/</loc>' in sm:
                fail('sitemap', '관리자 전용 화면이 sitemap.xml 에 있음: ' + r['path'])
    except Exception as e:
        fail('sitemap', 'sitemap.xml 을 읽지 못함: %s' % e)



def t72_public_check(page, base, fail, routes):
    """72루틴(/72/) · 72루틴 백테스트(/72-backtest/) — 2026-12-06 관리자 전용 → 공개(투자전략 자료실 · VR 5.0 백테스트 바로 아래)
    · routes.json: "admin" 없음 · vr-backtest 바로 뒤 72 → 72-backtest 순서
    · 로그인하지 않은 방문자: 잠금 안내 없이 화면이 바로 시작(기록 화면 #t7-root 그려짐 · 백테스트 결과 나옴) · noindex 없음
    · 계정 메뉴 '관리자 기능' 목록(dcAdmin.LINKS)에 없음 · 투자 허브 · sitemap.xml 에 두 주소가 있음
    · Worker: 72루틴 계정 기록(r72)이 관리자 전용 키(ADMIN_UDATA)에 없음 — 모든 회원 저장"""
    by = [r['path'] for r in routes]
    rr = {r['path']: r for r in routes}
    if any(rr.get(x, {}).get('admin') for x in ('72', '72-backtest')) or not ('vr-backtest' in by and by[by.index('vr-backtest') + 1:by.index('vr-backtest') + 3] == ['72', '72-backtest']):
        fail('72', 'routes.json: 72·72-backtest 가 공개(관리자 아님)로 VR 5.0 백테스트 바로 뒤에 있지 않음')
    au = open(os.path.join(ROOT, 'worker', 'src', 'auth.js'), encoding='utf-8').read()
    m = re.search(r"ADMIN_UDATA = \[([^\]]*)\]", au)
    if not m or 'r72' in m.group(1):
        fail('worker', '72루틴 계정 기록(r72)이 아직 관리자 전용(ADMIN_UDATA)')
    page.goto(base + 'robots.txt'); page.evaluate("() => { localStorage.removeItem('dc_auth'); Object.keys(localStorage).filter(k => /^(r72-|tb-)/.test(k)).forEach(k => localStorage.removeItem(k)); }")
    page.goto(base + '72/', wait_until='load')
    try:
        page.wait_for_function("() => (document.getElementById('t7-root') || { innerHTML: '' }).innerHTML.length > 200", timeout=20000)
    except Exception:
        pass
    x = page.evaluate("""() => { const pg = document.getElementById('page-t72');
        return { pg: !!pg, act: !!pg && pg.classList.contains('active'), lock: !!document.querySelector('#page-t72 .adm-lock'), t7: (document.getElementById('t7-root') || { innerHTML: '' }).innerHTML.length,
                 vis: !!pg && getComputedStyle(document.getElementById('t7-root')).display !== 'none', robots: (document.querySelector('meta[name=robots]') || {}).content || '',
                 menu: !!document.querySelector('#grp-invest-drop #drop-t72.active'), adm: window.dcAdmin ? dcAdmin.LINKS.map(l => l[0]).concat(dcAdmin.PAGES) : null }; }""")
    if not x['pg'] or not x['act'] or x['lock'] or x['t7'] < 200 or not x['vis'] or x['robots']:
        fail('72', '로그인 없이 72루틴 화면이 바로 열리지 않음(잠금·noindex·빈 화면): %s' % {k: x[k] for k in ('pg', 'act', 'lock', 't7', 'vis', 'robots')})
    if not x['menu']:
        fail('72', '72루틴 페이지에서 투자 메뉴의 72루틴 버튼이 선택돼 있지 않음')
    if x['adm'] is None or any(('72' in a and 'sma' not in a) for a in x['adm']):
        fail('72', "계정 메뉴 '관리자 기능'·잠금 목록에 72루틴이 남아 있음: %s" % x['adm'])
    page.goto(base + '72-backtest/', wait_until='load')
    try:
        page.wait_for_function("() => window.TBdebug && TBdebug.last() && document.querySelector('#tb-kv')", timeout=60000)
        y = page.evaluate("""() => ({ lock: !!document.querySelector('#page-t72bt .adm-lock'), h1: [...document.querySelectorAll('#page-t72bt h1')].map(h => h.textContent.trim()),
                 guide: !!document.getElementById('g-t72bt-h'), robots: (document.querySelector('meta[name=robots]') || {}).content || '', menu: !!document.querySelector('#grp-invest-drop #drop-t72bt.active') })""")
        if y['lock'] or y['robots'] or y['h1'] != ['72루틴 백테스트'] or not y['guide'] or not y['menu']:
            fail('72-backtest', '공개 72루틴 백테스트 화면 이상(잠금·noindex·제목·설명글·메뉴): %s' % y)
    except Exception:
        fail('72-backtest', '로그인 없이 72루틴 백테스트 결과가 나오지 않음 (60초)')
    hub = [r for r in routes if r.get('hub') and r['group'] == 'invest']
    if hub:
        page.goto(base + hub[0]['path'] + '/', wait_until='load'); page.wait_for_timeout(300)
        hs = page.evaluate("() => [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href').replace(/^\\//, ''))")
        if '72/' not in hs or '72-backtest/' not in hs:
            fail(hub[0]['path'], '투자 허브에 72루틴·72루틴 백테스트 링크가 없음')
    try:
        sm = urllib.request.urlopen(urllib.request.Request(base + 'sitemap.xml', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8')
        for pth in ('72', '72-backtest'):
            if '/' + pth + '/</loc>' not in sm:
                fail('sitemap', 'sitemap.xml 에 공개된 ' + pth + '/ 가 없음')
    except Exception as e:
        fail('sitemap', 'sitemap.xml 을 읽지 못함: %s' % e)

ADS_TAG = 'pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8051182229751523'
STATIC_PAGES = ('about/', 'terms/', 'privacy/', 'disclaimer/')
AUTOSUM_OF = {'mcap': 'mcap', 'fx': 'fx', 'aptrank': 'apt', 'earn': 'earn', 'rates': 'rates', 'semis': 'semis', 'usidx': 'usidx', 'fedind': 'fedind', 'crash': 'crash', 'levdecay': 'levdecay', 'semiprice': 'semiprice'}   # 탭 → [AUTOSUM:키] (자료 화면 자동 요약 · scripts/data_facts.py)
HUB_GUIDE = ('me', 'pay', 'realty', 'capital')                              # 단계 해설 [HUB-GUIDE] 을 넣은 허브(영역)


def social_cfg():
    """routes.json "social" — 하단 공식 SNS 바로가기 [SNS-LINKS] 기준 주소"""
    return json.load(open(os.path.join(ROOT, 'scripts', 'routes.json'), encoding='utf-8')).get('social', [])


def raw_body(raw):
    return re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->', '', raw, flags=re.S)


def earn_summary_ok(block, data):
    """실적 비수기에도 실제 확정 일정과 최근 발표가 빠지거나 중복되면 실패한다."""
    if not block or not data or any(len(data.get(m) or []) < 50 for m in ('kr', 'us')):
        return False
    today = _dt.date.fromisoformat(data['today'])
    upcoming, recent = {}, []
    for mk in ('kr', 'us'):
        for company in data[mk]:
            name = (company.get('ko') if mk == 'us' else None) or company['n']
            rank = company.get('r') or 999
            nx, ls = company.get('nx') or {}, company.get('ls') or {}
            if nx.get('d') and nx.get('k') in ('conf', 'ir'):
                day = _dt.date.fromisoformat(nx['d'])
                if 0 <= (day - today).days <= 14:
                    upcoming.setdefault(day, {'kr': [], 'us': []})[mk].append((rank, name))
            if ls.get('d') and isinstance(ls.get('sp'), (float, int)):
                day = _dt.date.fromisoformat(ls['d'])
                if 0 <= (today - day).days <= 14:
                    recent.append((day, mk, rank, name, ls['sp']))

    def label(day):
        return f"{day.month}.{day.day}({'월화수목금토일'[day.weekday()]})"

    expected = []
    for day, groups in sorted(upcoming.items()):
        expected.append([label(day)] + [', '.join(name for _, name in sorted(groups[mk], key=lambda x: x[0])) or '—' for mk in ('kr', 'us')])
    recent.sort(key=lambda x: (-x[0].toordinal(), x[1], x[2]))
    for day, _, _, name, sp in recent[:20]:
        value = round(sp / 100 * 100, 1)
        expected.append([label(day), name, ('+' if value > 0 and round(sp, 1) else '') + f'{value or 0:.1f}%'.replace('-', '−')])

    actual = []
    for body in re.findall(r'<tbody>(.*?)</tbody>', block, re.S):
        for row in re.findall(r'<tr>(.*?)</tr>', body, re.S):
            actual.append([html.unescape(cell.split('<br')[0]).strip() for cell in re.findall(r'<td\b[^>]*>(.*?)</td>', row, re.S)])
    return (actual == expected and ('확정해 알린 발표 일정이 없습니다' in block) == (not upcoming)
            and len(re.findall(r'<li>', block)) == (3 if recent else 1)
            and '발표일이 확정된 기업은' in block and 'data/earnings.json' in block)


def seo_raw_check(path, raw, fail, route, earn_data=None):
    """[ADSENSE·SEO] 처음 받은 HTML(스크립트 실행 전 · 검색엔진·애드센스 심사가 보는 그대로)
    · 애드센스 스크립트: 관리자 잠금 화면·routes.json "noads"(회원 게시판)에는 없고 나머지에는 있음
    · robots: 관리자 = noindex, nofollow · "noindex" = noindex, follow · 그 밖에는 없음
    · 제목(h1) 정확히 1개(관리자 잠금 화면 제외) · 공유 이미지(og:image) · 채우지 않은 {{…}} 없음
    · 자료 화면 자동 요약 [AUTOSUM] · 허브 단계 해설 [HUB-GUIDE] 이 비지 않았는지
    route: routes.json 항목(도구 화면) 또는 None(홈·영어판·투자 공부·서재·독립 페이지)"""
    r = route or {}
    adm, noads, noidx = bool(r.get('admin')), bool(r.get('noads')), bool(r.get('noindex'))
    has = ADS_TAG in raw
    if (adm or noads) and has:
        fail(path, '광고를 넣지 않기로 한 화면(관리자 잠금·회원 게시판)에 애드센스 스크립트가 있음')
    if not (adm or noads) and not has:
        fail(path, '애드센스 스크립트 없음')
    m = re.search(r'<meta name="robots" content="([^"]*)">', raw)
    rob, want = (m.group(1) if m else ''), ('noindex, nofollow' if adm else 'noindex, follow' if noidx else '')
    if rob != want:
        fail(path, 'robots %r (기대 %r)' % (rob, want))
    body = raw_body(raw)
    n = len(re.findall(r'<h1\b', body))
    if not adm and n != 1:
        fail(path, '처음 받은 HTML 의 제목(h1) %d개 (기대 1개 — 검색엔진이 보는 제목)' % n)
    og = re.search(r'<meta property="og:image" content="https://d-capitalism\.com/assets/og/([a-z0-9-]+)\.png\?v=([0-9a-f]{8})">', raw)
    if not og:
        fail(path, '공유 미리보기 이미지(og:image)가 없거나 assets/og/<이름>.png?v=<해시> 형식이 아님 (해시가 없으면 카카오톡이 옛 이미지를 계속 씀)')
    else:   # 이 페이지 자기 그림 · ?v= = 지금 이미지 파일 내용 해시 (scripts/make_og_images.js)
        pth = path.strip('/')
        pth = pth[3:] if pth.startswith('en/') else ('' if pth == 'en' else pth)
        name = ('learn-' + pth.split('/', 1)[1]) if pth.startswith('learn/') else (pth or 'home')
        if pth in STATIC_PAGES or pth.rstrip('/') in [x.strip('/') for x in STATIC_PAGES] or not os.path.exists(os.path.join(ROOT, 'assets', 'og', name + '.png')):
            name = 'home'
        f = os.path.join(ROOT, 'assets', 'og', name + '.png')
        if og.group(1) != name:
            fail(path, '공유 이미지가 이 페이지 그림이 아님: %s (기대 %s)' % (og.group(1), name))
        elif os.path.exists(f) and hashlib.sha256(open(f, 'rb').read()).hexdigest()[:8] != og.group(2):
            fail(path, '공유 이미지 ?v= 해시가 지금 파일과 다름 (%s) — 빌드를 다시 해야 함' % og.group(2))
    if re.search(r'\{\{[a-zA-Z0-9_.]+\}\}', body):
        fail(path, '채우지 않은 자동 값 {{…}} 이 HTML 에 남음')
    soc = social_cfg()   # [SNS-LINKS] 모든 페이지 하단: routes.json 순서·주소 그대로 · 새 창 · rel=me
    if soc:
        nav = re.findall(r'<nav class="sns-links"[^>]*>(.*?)</nav>', raw, re.S)
        got = re.findall(r'<a href="([^"]+)" target="_blank" rel="noopener me" data-sns="([a-z]+)"', nav[0]) if len(nav) == 1 else []
        if [(x['url'], x['id']) for x in soc] != [(html.unescape(u), i) for u, i in got]:
            fail(path, '하단 SNS 바로가기가 routes.json "social" 과 다름 (줄 %d개 · 링크 %s)' % (len(nav), got))
        objs = []
        def walk(o):
            if isinstance(o, list):
                for x in o: walk(x)
            elif isinstance(o, dict):
                objs.append(o); walk(o.get('@graph', []))
        for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
            try: walk(json.loads(x))
            except ValueError: pass
        ours = [o['publisher'] for o in objs if isinstance(o.get('publisher'), dict) and o['publisher'].get('name') in ('디코딩 자본주의', 'Decoding Capitalism')]
        if any(p_.get('sameAs') != [x['url'] for x in soc] for p_ in ours):
            fail(path, '구조화 데이터(사이트 publisher)의 sameAs 가 공식 SNS 주소와 다름')
    key = AUTOSUM_OF.get(r.get('tab'))
    if key and not path.startswith('en/'):
        b = re.search(r'<!--AUTOSUM:%s-->(.*?)<!--/AUTOSUM-->' % key, raw, re.S)
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b.group(1))) if b else ''
        rows = len(re.findall(r'<tr>', b.group(1))) if b else 0
        enough = earn_summary_ok(b.group(1) if b else '', earn_data) if key == 'earn' else len(t) >= 600 and rows >= 4
        if not enough or not re.search(r'\d{4}년 \d{1,2}월 \d{1,2}일', t) or re.search(r'NaN|None|undefined|Infinity', t):
            fail(path, '자동 요약 [AUTOSUM:%s] 이 비었거나 이상함 (글자 %d · 표 %d줄)' % (key, len(t), rows))
    if r.get('hub') and r.get('group') in HUB_GUIDE:
        b = re.search(r'<section class="guide hub-guide"[^>]*>(.*?)</section>', raw, re.S)
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b.group(1))) if b else ''
        if len(t) < 1200 or (b and b.group(1).count('class="g-faq"') < 4):
            fail(path, '허브 단계 해설 [HUB-GUIDE] 이 없거나 짧음 (%d자)' % len(t))


def static_pages_check(page, base, fail, widths, routes, local):
    """[ADSENSE·SEO] 독립 페이지(소개·약관·개인정보·면책) — 광고·h1·og:image(빌드가 채움) · 넘침 · 소개 페이지 항목·도구 목록(빌드가 채움)
    · 투자 공부 글쓴이 → 소개 #operator · sitemap.xml: 독립 페이지 있음 · noindex 화면(회원 게시판)·관리자 화면 없음"""
    for p in STATIC_PAGES:
        resp = page.goto(base + p, wait_until='load', timeout=60000)
        raw = resp.text() if resp else ''
        if not raw:
            fail(p, '페이지를 열지 못함'); continue
        seo_raw_check(p, raw, fail, None)
        if not re.search(r'<!--OG-->\s*<meta property="og:type"', raw):
            fail(p, '공유 미리보기 블록(<!--OG-->)이 빌드로 채워지지 않음')
        for w in widths:
            page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(80)
            o = page.evaluate(OVERFLOW_JS)
            if o['sw'] > o['vw'] + 1 or o['out']:
                fail(p, '%dpx 가로 넘침·화면 밖 요소 (문서 %dpx) %s' % (w, o['sw'], o['out'][:3]))
        page.set_viewport_size({'width': 1440, 'height': 900})
        if p == 'about/':
            a = page.evaluate("""() => ({ ids: ['operator', 'areas', 'data', 'method', 'policy', 'ads', 'report'].filter(i => !document.getElementById(i)),
                li: document.querySelectorAll('ul.amap > li').length, links: document.querySelectorAll('ul.amap a[href^="/"]').length,
                rows: document.querySelectorAll('#data ~ .tbl tbody tr').length, txt: document.querySelector('main').innerText.length,
                sug: !!document.querySelector('a[href="/suggest/"]'), cp: document.body.innerText.includes('쿠팡 파트너스') })""")
            if a['ids'] or a['li'] < 8 or a['links'] < 60 or a['rows'] < 8 or a['txt'] < 3500 or not a['sug'] or not a['cp']:
                fail(p, '소개 페이지 항목 이상 (빠진 절·도구 목록·출처 표·광고/제휴 안내): %s' % a)
            want = len([r for r in routes if not r.get('admin') and not r.get('hub')])
            hubs = ['/' + r['path'] + '/' for r in routes if r.get('hub')]
            got = page.evaluate("(hubs) => new Set([...document.querySelectorAll('ul.amap a[href^=\"/\"]')].map(a => a.getAttribute('href')).filter(h => !h.startsWith('/learn/') && h !== '/books/' && !hubs.includes(h))).size", hubs)
            idx = len([r for r in routes if r['tab'] in IDX_KEYS])
            if got + idx != want:
                fail(p, '소개 페이지 도구 목록 %d개 + 지수 %d개 (routes.json 공개 도구 %d개) — 빌드의 [ABOUTMAP] 이 메뉴와 어긋남' % (got, idx, want))
    for p in ('fx/', 'about/', 'learn/', 'books/', 'en/compound/'):   # 하단 SNS 바로가기: 4개 모두 보이고 화면 안 · 휴대폰 폭에서도
        for w in (320, 1440):
            page.set_viewport_size({'width': w, 'height': 900}); page.goto(base + p, wait_until='load'); page.wait_for_timeout(150)
            r = page.evaluate("""() => { const a = [...document.querySelectorAll('.sns-links a')];
                return { n: a.length, vis: a.filter(x => { const b = x.getBoundingClientRect(); return x.offsetParent && b.width > 40 && b.left >= 0 && b.right <= innerWidth; }).length,
                         txt: a.map(x => x.innerText.trim()).join(',') }; }""")
            if r['n'] != len(social_cfg()) or r['vis'] != r['n'] or not all(r['txt'].split(',')):
                fail(p, '%dpx 하단 SNS 바로가기 이상: %s' % (w, r))
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(base + 'learn/', wait_until='load'); page.wait_for_timeout(150)
    if not page.evaluate("() => !!document.querySelector('a[href=\"/about/#operator\"]')"):
        fail('learn/', "글쓴이(운영자) 링크가 소개 페이지 '운영자'(#operator)로 가지 않음")
    try:
        sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read() if local else http_text(base + 'sitemap.xml')
    except Exception as e:
        fail('sitemap', 'sitemap.xml 을 읽지 못함: %s' % e); return
    for p in STATIC_PAGES:
        if '/' + p + '</loc>' not in sm:
            fail('sitemap', '독립 페이지가 sitemap.xml 에 없음: ' + p)
    for r in routes:
        if (r.get('noindex') or r.get('admin')) and '/' + r['path'] + '/</loc>' in sm:
            fail('sitemap', 'noindex 화면이 sitemap.xml 에 있음: ' + r['path'])


def visit_hit_check(br, fail):
    """[VISIT-HIT] 방문자 수를 네이버 애널리틱스와 같은 페이지·기준으로 세는지 — 실제 도메인 주소를 저장소 파일로 흉내(실사이트·Worker 에 요청하지 않음)
    · 도구 페이지·투자 공부 글: POST /hit {id: 32자리 번호} 한 번 · 다시 열면(같은 날) 안 보냄 · 맨 위 숫자는 그 답으로 그림
    · 번호는 실시간 접속 번호(dc_live_id)와 같음 · 소개 페이지(네이버 스크립트 없음)는 세지 않음"""
    SITE = 'https://d-capitalism.com/'
    EPX = 'https://visit-test.example.workers.dev'
    ctx = br.new_context(viewport={'width': 1280, 'height': 900}, locale='ko-KR')
    ctx.route(TRACK_RE, lambda route: route.fulfill(status=200, content_type='application/javascript', body=''))
    hits, lives = [], []
    def site(route):
        u = urllib.parse.urlparse(route.request.url).path
        if u == '/data/counter.json':
            return route.fulfill(status=200, content_type='application/json', body=json.dumps({'endpoint': EPX}))
        f = os.path.join(ROOT, u.lstrip('/'))
        if u.endswith('/'):
            f = os.path.join(f, 'index.html')
        if not os.path.isfile(f):
            return route.fulfill(status=404, body='')
        ct = 'text/html; charset=utf-8' if f.endswith('.html') else 'application/javascript' if f.endswith('.js') else 'text/css' if f.endswith('.css') else 'application/json' if f.endswith('.json') else None
        route.fulfill(status=200, body=open(f, 'rb').read(), **({'content_type': ct} if ct else {}))
    ctx.route(re.compile(r'^https://d-capitalism\.com/.*'), site)
    def ep(route):
        q = route.request
        body = q.post_data or ''
        if q.url.endswith('/hit'):
            hits.append(body)
        elif q.url.endswith('/live'):
            lives.append(body)
        route.fulfill(status=200, headers={'Access-Control-Allow-Origin': 'https://d-capitalism.com'}, content_type='application/json',
                      body=json.dumps({'day': '2026-10-20', 'today': 7, 'yesterday': 31, 'total': 165, 'max': 33, 'maxDay': '2026-10-14', 'live': 2}))
    ctx.route(re.compile(r'^https://visit-test\.example\.workers\.dev/.*'), ep)
    pg = ctx.new_page()
    pg.goto(SITE + 'fx/', wait_until='load'); pg.wait_for_timeout(1500)
    st = pg.evaluate("() => ({ id: localStorage.getItem('dc_live_id'), day: localStorage.getItem('etfmd-visit-day'), today: (document.getElementById('visit-today') || {}).textContent, total: (document.getElementById('visit-total') || {}).textContent })")
    if len(hits) != 1 or not re.fullmatch(r'\{"id":"[a-f0-9]{32}"\}', hits[0] if hits else '') or json.loads(hits[0])['id'] != st['id']:
        fail('visits', '도구 페이지: /hit 을 브라우저 번호(dc_live_id)로 한 번 보내야 함 — 보낸 것 %s · 번호 %s' % (hits, st['id']))
    if st['today'] != '7' or st['total'] != '165':
        fail('visits', '맨 위 방문자 수가 /hit 답으로 그려지지 않음: %s' % st)
    if not any(st['id'] and st['id'] in x for x in lives):
        fail('visits', '실시간 접속(/live)이 같은 브라우저 번호를 쓰지 않음: %s' % lives[:2])
    n0 = len(hits)
    pg.goto(SITE + 'loan/', wait_until='load'); pg.wait_for_timeout(800)
    pg.goto(SITE + 'learn/compound-interest/', wait_until='load'); pg.wait_for_timeout(800)
    if len(hits) != n0:
        fail('visits', '같은 날 다른 페이지를 열어도 다시 세면 안 됨 (/hit %d번 더)' % (len(hits) - n0))
    pg.evaluate("() => localStorage.removeItem('etfmd-visit-day')")
    pg.goto(SITE + 'learn/compound-interest/', wait_until='load'); pg.wait_for_timeout(1000)
    if len(hits) != n0 + 1:
        fail('visits', '투자 공부 글(네이버 애널리틱스가 있는 페이지)에서도 세야 함: /hit %d번' % (len(hits) - n0))
    pg.evaluate("() => localStorage.removeItem('etfmd-visit-day')")
    n1 = len(hits)
    pg.goto(SITE + 'about/', wait_until='load'); pg.wait_for_timeout(800)
    if len(hits) != n1:
        fail('visits', '소개 페이지(네이버 애널리틱스 없음)에서는 세지 않아야 함')
    ctx.close()


def ssr_h1_check(br, page, base, fail):
    """무한매수법·VR: 처음 HTML 의 제목(h1 · [SSR-H1])이 JS 가 그린 뒤에는 숨고 보이는 h1 은 하나 · JS 를 끄면 그 제목이 보임"""
    for p, root in (('muhan/', 'mh-root'), ('vr/', 'vr-root')):
        page.goto(base + p, wait_until='load'); page.wait_for_timeout(1500)
        r = page.evaluate("""(id) => { const s = document.querySelector('.ssr-h1'), root = document.getElementById(id);
            const vis = [...document.querySelectorAll('h1')].filter(h => { const b = h.getBoundingClientRect(); return h.offsetParent && b.width > 2 && b.height > 2; });
            return { root: root ? root.childElementCount : -1, ssr: s ? getComputedStyle(s).display : 'missing', vis: vis.length, txt: vis.map(h => h.textContent.trim()).join(' | ') }; }""", root)
        if r['root'] < 1 or r['ssr'] != 'none' or r['vis'] != 1:
            fail(p, '그린 뒤 제목(h1): 숨긴 정적 제목 %s · 보이는 h1 %d개(기대 1) · 화면 %d — %s' % (r['ssr'], r['vis'], r['root'], r['txt'][:80]))
    ctx = br.new_context(viewport={'width': 1440, 'height': 900}, locale='ko-KR', java_script_enabled=False)
    ctx.route(TRACK_RE, lambda route: route.fulfill(status=200, content_type='application/javascript', body=''))
    pg = ctx.new_page()
    for p in ('muhan/', 'vr/'):
        pg.goto(base + p, wait_until='load')
        if not pg.locator('.ssr-h1').is_visible():
            fail(p, '자바스크립트를 끈 화면에서 정적 제목(h1)이 보이지 않음')
    ctx.close()


AS10 = "() => { localStorage.setItem('as.cfg2', JSON.stringify({ sel: ['^KS11', 'SPY', 'APT-seoul', 'APT-gangnam', 'GC=F', 'SI=F', 'BTC-USD', 'ETH-USD', 'M2', 'CPI'] })); }"


def want_frames(fps, sec):
    """자산 속도 영상 장 수 = 앞 0.6초 + 정한 초 + 끝 2.5초 (makeVideo 와 같은 식)"""
    return int(round(fps * 0.6)) + max(2, int(round(sec * fps))) + int(round(fps * 2.5))


def aspeed_check(page, base, fail, local):
    """/asset-speed/ — 처음 기본 = 코스피·S&P 500 + 바로 더하기 단추 · (10개 자산 저장값으로) 거치식 결과 = 그때 샀더라면(WIF.calc)과 같은 값 · 적립식 넣은 돈 · 정한 초 동안 재생 · 검색
    · 배포 사이트에서는 검색한 종목(Worker 일봉)을 실제로 더해 계산되는지까지"""
    page.set_viewport_size({'width': 1280, 'height': 900})
    page.goto(base + 'robots.txt'); page.evaluate("() => { localStorage.removeItem('as.cfg2'); localStorage.removeItem('as.bgm'); }")
    page.goto(base + 'asset-speed/', wait_until='load')
    try:
        page.wait_for_function("window.ASPEED && ASPEED.state().sim", timeout=20000)
        d0 = page.evaluate("() => { const s = ASPEED.state().sim; return { sel: ASPEED.state().sel, qa: document.querySelectorAll('#as-qa button').length, bgm: document.getElementById('as-bgm').checked, sec: s.o.sec, months: s.e0 - s.s0 }; }")
        if d0['sel'] != ['^KS11', 'SPY'] or d0['qa'] < 8 or not d0['bgm'] or d0['sec'] != 20 or d0['months'] != 240:   # 그리는 시간 20초 · 시작 20년 전 (사용자 지정 2026-10-20)
            fail('asset-speed', '처음 기본값 이상 (기대: 코스피·S&P 500 · 바로 더하기 · 배경음악 켬 · 20초 · 20년 전): %s' % d0)
    except Exception:
        fail('asset-speed', '시뮬레이터가 계산되지 않음 (처음 기본값)'); return
    page.evaluate(AS10)
    page.goto(base + 'asset-speed/', wait_until='load')
    try:
        page.wait_for_function("window.ASPEED && ASPEED.state().sim", timeout=20000)
    except Exception:
        fail('asset-speed', '시뮬레이터가 계산되지 않음'); return
    r = page.evaluate("""() => { const S = ASPEED.state(), sim = S.sim, W = S.W, bad = [];
        if (sim.err) return { err: sim.err };
        sim.list.forEach(x => { const a = W.assets.find(z => z.id === x.key); if (!a || a.yearly) return;
          const c = WIF.calc(a, W.fx, { start: sim.s0, amount: sim.o.amt, mode: 'lump', div: sim.o.div, krw: true });
          const p = c.pts && c.pts.find(q => q[0] === sim.e0);
          if (!p || Math.abs(p[1] / x.final - 1) > 1e-9) bad.push(x.key + ' ' + x.final + ' vs ' + (p && p[1])); });
        return { n: sim.list.length, keys: sim.list.map(x => x.key), N: sim.N, bad, macro: sim.list.filter(x => x.key === 'M2' || x.key === 'CPI').length,
                 rows: document.querySelectorAll('#as-tbody tr').length, rank: document.querySelectorAll('#as-rank li').length }; }""")
    if r.get('err'): fail('asset-speed', '계산 오류: ' + r['err']); return
    if r['n'] != 10 or r['macro'] != 2: fail('asset-speed', '기본 자산 %d개 (기대 10, M2·물가 %d)' % (r['n'], r['macro']))
    if r['N'] < 24: fail('asset-speed', '비교 기간 %d개월 (너무 짧음)' % r['N'])
    if r['bad']: fail('asset-speed', '거치식 결과가 그때 샀더라면 계산과 다름: %s' % r['bad'][:3])
    if r['rows'] != r['n'] or r['rank'] != r['n']: fail('asset-speed', '결과표 %d줄 · 순위 %d줄 (기대 %d)' % (r['rows'], r['rank'], r['n']))
    d = page.evaluate("""async () => { document.querySelector('#as-mode [data-v="dca"]').click(); await new Promise(r => setTimeout(r, 200));
        const sim = ASPEED.state().sim; return { mode: sim.o.mode, inv: sim.inv[sim.N - 1], want: sim.o.amt * sim.N, err: sim.err }; }""")
    if d['err'] or d['mode'] != 'dca' or abs(d['inv'] - d['want']) > 0.5: fail('asset-speed', '적립식 넣은 돈 이상: %s' % d)
    a = page.evaluate("""async () => { const sec = document.getElementById('as-sec'); sec.value = '2'; sec.dispatchEvent(new Event('input', { bubbles: true }));
        await new Promise(r => setTimeout(r, 500)); document.getElementById('as-reset').click();
        await new Promise(r => setTimeout(r, 1000)); const mid = ASPEED.state().t;
        await new Promise(r => setTimeout(r, 1700)); const S = ASPEED.state();
        return { mid, end: S.t, playing: S.playing, date: document.getElementById('as-date').textContent }; }""")
    if not (0.25 < a['mid'] < 0.8) or a['end'] != 1 or a['playing']: fail('asset-speed', '2초 재생 진행 이상: %s' % a)
    page.fill('#as-q', '삼성')
    page.wait_for_timeout(1500)
    names = page.evaluate("[...document.querySelectorAll('#as-res button')].map(b => b.innerText)")
    if not any('삼성전자' in n for n in names): fail('asset-speed', '검색 "삼성" 결과에 삼성전자 없음: %s' % names[:5])
    # 2026-12-06: 개별 종목 전체(data/stock_list.json — 코스피·코스닥 주식 · 국내 ETN · 미국 주식·ETN) · 짧은 티커 정확히 먼저
    #   (예전엔 실적 캘린더 약 220종목만이라 알테오젠·SOFI 가 안 나왔고, 맞는 것 400개에서 멈춰 'V'·'O' 같은 짧은 티커가 빠졌음)
    try:
        SL = json.load(open(os.path.join(ROOT, 'data', 'stock_list.json'), encoding='utf-8'))
        if not (len(SL.get('kr') or []) >= 2000 and len(SL.get('us') or []) >= 4000 and len(SL.get('etn') or []) >= 100
                and all(re.fullmatch(r'[0-9][0-9A-Z]{5}', x[0]) and x[2] in ('P', 'Q') for x in SL['kr'])
                and all(re.fullmatch(r'[A-Z][A-Z0-9-]{0,9}', x[0]) and x[2] in ('S', 'N') for x in SL['us'])):
            fail('asset-speed', 'data/stock_list.json 모양·개수 이상: 국내 %d · ETN %d · 미국 %d' % (len(SL.get('kr') or []), len(SL.get('etn') or []), len(SL.get('us') or [])))
    except Exception as e:
        fail('asset-speed', 'data/stock_list.json 을 읽지 못함: %s' % e)
    for q, key, tag in (('알테오젠', 'k:196170', '코스닥 주식'), ('에코프로비엠', 'k:247540', '코스닥 주식'), ('SOFI', 'u:SOFI', '미국 주식'), ('O', 'u:O', '미국 주식'),
                        ('V', 'u:V', '미국 주식'), ('엔씨소프트', 'k:036570', '국내 주식'), ('레버리지 WTI', None, '국내 ETN'), ('QQQM', 'u:QQQM', '미국 ETF'), ('KODEX 200', 'k:069500', '국내 ETF')):
        page.fill('#as-q', q); page.wait_for_timeout(700)
        top = page.evaluate("() => { const it = (document.getElementById('as-res')._items || [])[0]; return it ? { key: it.key || (it.k + ':' + it.s), t: it.t, n: it.n } : null; }")
        if not top or (key and top['key'] != key) or (tag and top['t'] != tag):
            fail('asset-speed', '검색 "%s" 첫 결과 이상: %s (기대 %s · %s)' % (q, top, key, tag))
    page.fill('#as-q', '')
    if not local:   # 배포 사이트: 검색 종목을 Worker 에서 받아 더하기 (KODEX 200)
        page.fill('#as-q', '069500'); page.wait_for_timeout(1500)
        page.evaluate("""() => { const box = document.getElementById('as-res'), i = box._items.findIndex(x => x.s === '069500'); if (i >= 0) document.querySelector('#as-res button[data-i="' + i + '"]').click(); }""")
        try:
            page.wait_for_function("ASPEED.state().sim && ASPEED.state().sim.list.some(x => x.key === 'k:069500')", timeout=30000)
        except Exception:
            fail('asset-speed', '검색한 KODEX 200(069500) 시세를 불러와 더하지 못함')
        # 검색한 미국 ETF(QQQM · 긴 영문 이름) → 영상 그래프 선 끝 이름·순위·제목 = 티커 (사용자 지정 2026-10-24)
        page.fill('#as-q', 'QQQM'); page.wait_for_timeout(1500)
        page.evaluate("""() => { const box = document.getElementById('as-res'), i = box._items.findIndex(x => x.k === 'u' && x.s === 'QQQM'); if (i >= 0) document.querySelector('#as-res button[data-i="' + i + '"]').click(); }""")
        try:
            page.wait_for_function("ASPEED.state().sim && ASPEED.state().sim.list.some(x => x.key === 'u:QQQM')", timeout=30000)
            v = page.evaluate("() => { const vm = ASPEED.videoMaker('v'); vm.frame(1, 0); const r = { names: vm.names, title: ASPEED.name('u:QQQM') }; vm.done(); return r; }")
            if 'QQQM' not in v['names'] or any('Invesco' in x for x in v['names']) or v['title'] != 'QQQM':
                fail('asset-speed', '영상 그래프에서 미국 ETF 가 티커로 안 나옴: %s' % v)
        except Exception:
            fail('asset-speed', '검색한 미국 ETF(QQQM) 시세를 불러와 더하지 못함')
        # 검색한 개별 종목(2026-12-06 종목 목록) — 코스닥 알테오젠 · 미국 SOFI 를 Worker 에서 받아 더하기
        #   (기본 10개 + KODEX 200 + QQQM = 최대 12개라, 앞의 두 검색 종목을 칩 ✕ 로 빼고 더함 — 안 빼면 '최대 12개' 알림으로 안 더해짐)
        page.evaluate("() => ['k:069500', 'u:QQQM'].forEach(k => { const b = document.querySelector('#as-chips [data-rm=\"' + k + '\"]'); if (b) b.click(); })")
        page.wait_for_timeout(300)
        for q, key in (('알테오젠', 'k:196170'), ('SOFI', 'u:SOFI')):
            page.fill('#as-q', q); page.wait_for_timeout(1500)
            page.evaluate("(key) => { const box = document.getElementById('as-res'), i = (box._items || []).findIndex(x => (x.key || (x.k + ':' + x.s)) === key); if (i >= 0) document.querySelector('#as-res button[data-i=\"' + i + '\"]').click(); }", key)
            try:
                page.wait_for_function("(key) => ASPEED.state().sim && ASPEED.state().sim.list.some(x => x.key === key)", arg=key, timeout=30000)
            except Exception:
                fail('asset-speed', '검색한 개별 종목 %s(%s) 시세를 불러와 더하지 못함' % (q, key))
    # 영상용 이름(ASPEED.name = tagName): 미국 ETF(ETF 목록 · 분류 '미국 ETF'·'미국 상장')는 이름 길이와 상관없이 티커 · 미국 주식 우리말 이름·미국 지수·기본 자산·국내 종목은 그대로
    nm = page.evaluate("""() => { const S = ASPEED.state(), M = { 'u:QQQM': ['Invesco NASDAQ 100 ETF', '미국 ETF'], 'u:VTI': ['Vanguard', '미국 상장'], 'u:AAPL': ['애플', '미국 주식'],
          'u:^GSPC': ['S&P 500 지수', '미국 지수'], 'k:069500': ['KODEX 200', '국내 ETF'] }, had = {};
        for (const k in M) { had[k] = S.built[k + '|meta']; S.built[k + '|meta'] = { name: M[k][0], tag: M[k][1] }; }
        const r = Object.fromEntries(Object.keys(M).concat(['SPY', 'QQQ']).map(k => [k, ASPEED.name(k)]));
        for (const k in M) { if (had[k]) S.built[k + '|meta'] = had[k]; else delete S.built[k + '|meta']; }
        return r; }""")
    want_nm = {'u:QQQM': 'QQQM', 'u:VTI': 'VTI', 'u:AAPL': '애플', 'u:^GSPC': 'S&P 500 지수', 'k:069500': 'KODEX 200', 'SPY': 'S&P 500', 'QQQ': '나스닥 100'}
    if nm != want_nm:
        fail('asset-speed', '영상용 이름(미국 ETF = 티커) 이상: %s (기대 %s)' % (nm, want_nm))
    aspeed2_check(page, base, fail, local)
    page.evaluate("() => { try { localStorage.removeItem('as.cfg2'); } catch (e) {} }")


def aspeed2_check(page, base, fail, local):
    """자산 속도 2차 — 검색 목록 불투명 · 매일 적립(영업일 수 × 금액) · 상장 전 가상 데이터 · 전체보기 · MP4(16:9) 내려받기"""
    page.set_viewport_size({'width': 1280, 'height': 900})
    page.goto(base + 'robots.txt'); page.evaluate(AS10)
    page.goto(base + 'asset-speed/', wait_until='load')
    try:
        page.wait_for_function("window.ASPEED && ASPEED.state().sim && !ASPEED.state().sim.err", timeout=30000)
    except Exception:
        fail('asset-speed', '(2차) 시뮬레이터가 계산되지 않음'); return
    page.fill('#as-q', 'QQQ'); page.wait_for_timeout(1200)
    r = page.evaluate("() => { const b = document.getElementById('as-res'), cs = getComputedStyle(b); return { bg: cs.backgroundColor, hidden: b.hidden, n: b.querySelectorAll('button').length }; }")
    if r['hidden'] or not r['n'] or 'rgba' in r['bg'] or r['bg'] == 'transparent':
        fail('asset-speed', '검색 목록이 불투명하지 않거나 보이지 않음: %s' % r)
    page.keyboard.press('Escape'); page.fill('#as-q', '')
    # 매일 적립: 넣은 돈 = 금액 × 영업일 수 · 매달과 연평균이 크게 다르지 않음
    page.click('#as-mode [data-v="dca"]'); page.wait_for_timeout(300)
    mon = page.evaluate("() => { const s = ASPEED.state().sim; return s.err ? {} : Object.fromEntries(s.list.map(x => [x.key, x.cagr])); }")
    if page.evaluate("() => document.getElementById('as-freq-f').hidden"): fail('asset-speed', '적립식인데 적립 주기(매달·매일)가 보이지 않음')
    page.click('#as-freq [data-v="d"]')
    try:
        page.wait_for_function("ASPEED.state().sim && ASPEED.state().sim.o.daily && !ASPEED.state().busy", timeout=120000)
    except Exception:
        fail('asset-speed', '매일 적립 계산이 끝나지 않음'); return
    d = page.evaluate("""() => { const s = ASPEED.state().sim; if (s.err) return { err: s.err };
        let wd = 0; for (let g = s.G0; g <= s.G1; g++) { const w = new Date(g * 864e5).getUTCDay(); if (w > 0 && w < 6) wd++; }
        return { amt: s.o.amt, days: s.days, wd, inv: s.inv[s.N - 1], lost: s.lost, n: s.list.length, cagr: Object.fromEntries(s.list.map(x => [x.key, x.cagr])),
                 lab: document.getElementById('as-amt-l').textContent }; }""")
    if d.get('err'): fail('asset-speed', '매일 적립 오류: ' + d['err'])
    else:
        if d['amt'] != 50000 or '매일' not in d['lab']: fail('asset-speed', '매일 적립 기본 금액·이름 이상: %s' % {k: d[k] for k in ('amt', 'lab')})
        if d['days'] != d['wd'] or abs(d['inv'] - d['amt'] * d['days']) > 1: fail('asset-speed', '매일 적립 넣은 돈 ≠ 금액 × 영업일 수: %s' % {k: d[k] for k in ('amt', 'days', 'wd', 'inv')})
        if d['lost'] or d['n'] != 10: fail('asset-speed', '매일 적립에서 빠진 자산: %s (자산 %d개)' % (d['lost'], d['n']))
        if not local:   # 실제 시세: 매일·매달 적립 연평균 차이가 작아야 (같은 자산·비슷한 기간)
            far = ['%s %.3f/%.3f' % (k, v, mon[k]) for k, v in d['cagr'].items() if v is not None and mon.get(k) is not None and abs(v - mon[k]) > 0.03]
            if far: fail('asset-speed', '매일·매달 적립 연평균 차이가 큼: %s' % far)
    page.click('#as-mode [data-v="lump"]'); page.wait_for_timeout(300)
    # 상장 전 가상 데이터: 비트코인·이더리움·금·은·아파트가 앞으로 이어지고, 실제 구간은 그대로
    page.check('#as-pre')
    try:
        page.wait_for_function("ASPEED.state().sim && ASPEED.state().sim.o.pre && !ASPEED.state().busy", timeout=180000)
    except Exception:
        fail('asset-speed', '상장 전 가상 데이터 계산이 끝나지 않음'); return
    r = page.evaluate("""() => { const out = {};
        ['APT-seoul', 'APT-gangnam', 'GC=F', 'SI=F', 'BTC-USD', 'ETH-USD'].forEach(k => { const a = ASPEED.mseries(k, true, false), b = ASPEED.mseries(k, true, true);
          if (!a || !b) { out[k] = null; return; } const R = b.real - b.start;
          out[k] = { pre: R, same: a.v.length === b.v.length - R && a.v.every((v, i) => v === b.v[R + i]), jump: R > 0 ? b.v[R] / b.v[R - 1] : 1 }; });
        return out; }""")
    for k, v in r.items():
        if not v or v['pre'] < 6 or not v['same'] or not 0.6 < v['jump'] < 1.7:
            fail('asset-speed', '상장 전 가상 데이터 이상 %s: %s' % (k, v))
    page.click('#as-start-q [data-ago="max"]'); page.wait_for_timeout(1500)
    page.wait_for_function("ASPEED.state().sim && !ASPEED.state().busy", timeout=120000)
    r = page.evaluate("() => { const s = ASPEED.state().sim; return { err: s.err, s0: s.s0, pre: s.list.filter(x => x.preTo).length, dash: !!(ASPEED.state().chart && ASPEED.state().chart.data.datasets.some(d => d.segment)) }; }")
    if r['err'] or r['s0'] != 2015 * 12 + 7 or not r['pre'] or not r['dash']:
        fail('asset-speed', "상장 전 포함 '가장 처음부터' 이상 (기대: 이더리움 Coin Metrics 2015.08부터 · 점선): %s" % r)
    page.uncheck('#as-pre'); page.wait_for_timeout(300)
    # 전체보기
    page.click('#as-full'); page.wait_for_timeout(700)
    r = page.evaluate("() => { const ov = document.getElementById('as-ov'), c = document.getElementById('as-chart'); return { ov: !!ov, inside: !!ov && ov.contains(c), h: c.clientHeight }; }")
    if not r['ov'] or not r['inside'] or r['h'] < 300: fail('asset-speed', '전체보기 창 이상: %s' % r)
    page.keyboard.press('Escape'); page.wait_for_timeout(500)
    if page.evaluate("() => !!document.getElementById('as-ov') || !document.getElementById('page-aspeed').contains(document.getElementById('as-chart'))"):
        fail('asset-speed', '전체보기를 닫아도 그래프가 제자리로 돌아오지 않음')
    # 세로 축이 한 장에 크게 튀지 않음 (예전: 눈금 단위로 2억 → 5억) · 긴 이름은 두 줄
    ys = page.evaluate("() => { const vm = ASPEED.videoMaker('h'), M = Math.round(ASPEED.state().sim.o.sec * 30), out = []; for (let i = 0; i <= M + 75; i++) { vm.frame(Math.min(1, i / (M - 1)), i ? 1 / 30 : 0); out.push(vm.ymax()); } vm.done(); return out; }")   # 실제 영상과 같은 장 수
    jm = max(abs(ys[i] / ys[i - 1] - 1) for i in range(1, len(ys)))
    if jm > 0.10: fail('asset-speed', '영상 세로 축이 한 장에 %.1f%% 바뀜 (부드럽게 줄고 늘어야 함 · 미리 보기 0.8초 + 0.35초 완화면 한 장 10%% 안)' % (jm * 100))
    # 영상 가장자리 여백: 16:9 가장자리 5% · 9:16 좌우 64·위 128·아래 220 — 그 밖은 배경색뿐
    # · 9:16 은 그래프가 위에 크게(칸 높이 600 이상) · 순위는 그래프 아래 · 순위 오른쪽 끝 920 안(쇼츠 오른쪽 단추 줄에 금액이 덜 가리게) (사용자 결정 2026-10-24) · 선 끝 이름은 그래프 칸 안 · 순위는 9:16 도 8줄(5위 이상 늘 보임)
    # · 마지막 장면은 배경음악 출처 줄(긴 출처)까지 넣고 같은 검사
    # · 그래프 선 끝 이름도 5개 이상 · 기간·조건 줄: '과거 수익률은 미래를 보장하지 않음' 이 잘리지 않고 들어감 · 점선 안내는 실제 상장 전 가상 구간이 있을 때만
    for kind in ('h', 'v'):
        r = page.evaluate("""(k) => { const out = []; for (const frac of [0.45, 1]) { const vm = ASPEED.videoMaker(k, frac === 1 ? '♪ Adventures of Flying Jack — Alexander Nakarada (incompetech.com) · CC BY 4.0' : ''), S = vm.safe, W = vm.cv.width, H = vm.cv.height, M = Math.round(ASPEED.state().sim.o.sec * 30), n = Math.round((18 + M + 75) * frac);
              for (let i = 0; i < n; i++) vm.frame(i < 18 ? 0 : Math.min(1, (i - 18) / (M - 1)), i ? 1 / 30 : 0);
              const d = vm.ctx.getImageData(0, 0, W, H).data, bg = vm.bg.match(/[0-9a-f]{2}/gi).map(h => parseInt(h, 16)); let bad = 0;
              for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { if (x >= S.x0 && x < S.x1 && y >= S.y0 && y < S.y1) continue; const o = (y * W + x) * 4; if (d[o] !== bg[0] || d[o + 1] !== bg[1] || d[o + 2] !== bg[2]) bad++; }
              const lb = vm.labels(); out.push({ frac, box: vm.box, bad, lbad: lb.lab.filter(b => b[0] < -0.5 || b[1] > lb.h + 0.5).length, S, n: lb.lab.length, ranks: vm.ranks, assets: ASPEED.state().sim.list.length, meta: vm.meta, pre: ASPEED.state().sim.list.some(x => x.preTo), credit: vm.credit, cpx: vm.creditPx }); vm.done(); } return out; }""", kind)
        for x in r:
            mt = ' / '.join(x['meta'])
            if '과거 수익률은 미래를 보장하지 않음' not in mt or '세금·수수료 제외' not in mt:   # 잘리면(…) 여기서 걸림
                fail('asset-speed', '영상 %s 기간·조건 줄에 경고 문구가 없거나 잘림: %s' % (kind, mt))
            if ('점선 = 상장 전 가상' in mt) != bool(x['pre']):
                fail('asset-speed', '영상 %s 점선 안내가 실제 상장 전 구간 유무(%s)와 다름: %s' % (kind, x['pre'], mt))
            if x['frac'] == 1 and (not x['credit'] or x['cpx'] < 14):   # 배경음악 출처 줄 (긴 출처도 글자 14px 이상으로 여백 안)
                fail('asset-speed', '영상 %s 배경음악 출처 줄 이상: %s %spx' % (kind, x['credit'], x['cpx']))
            if x['ranks'] < min(5, x['assets']):
                fail('asset-speed', '영상 %s 순위가 %d위까지만 보임 (자산 %d개 · 5위 이상 보여야 함)' % (kind, x['ranks'], x['assets']))
            if x['n'] < min(5, x['assets']):
                fail('asset-speed', '영상 %s 그래프 선 끝 이름이 %d개만 보임 (자산 %d개 · 5개 이상 보여야 함)' % (kind, x['n'], x['assets']))
            if kind == 'v':
                b = x['box']; rk, chb = b['rank'], b['chart']
                if not (chb['y'] + chb['h'] <= rk['y'] and chb['h'] >= 600 and chb['w'] >= 950):
                    fail('asset-speed', '영상 9:16 그래프가 위에 크게 있지 않음 (순위 위 · 높이 600 이상 · 폭 950 이상): 그래프 %s · 순위 %s' % (chb, rk))
                if not (rk['x'] + rk['w'] <= 920 and rk['y'] + rk['h'] <= 1700):
                    fail('asset-speed', '영상 9:16 순위 칸이 쇼츠 UI 쪽으로 너무 나감 (오른쪽 920 · 아래 1700 안): %s' % rk)
            if x['bad'] or x['lbad']:
                fail('asset-speed', '영상 %s 안전 여백 이상 (장면 %d%%): 안전 영역 밖 그림 %d점 · 칸 밖 이름 %d개 · 안전 영역 %s' % (kind, x['frac'] * 100, x['bad'], x['lbad'], x['S']))
        sf = r[0]['S']
        want = {'h': (96, 60, 1824, 1020), 'v': (64, 128, 1016, 1700)}[kind]
        if (sf['x0'], sf['y0'], sf['x1'], sf['y1']) != want:
            fail('asset-speed', '영상 %s 안전 영역이 바뀜: %s (기대 %s)' % (kind, sf, want))
    # MP4 16:9 (2초 · 이 브라우저에 H.264 인코더가 없으면 내장 인코더) — 파일이 H.264 MP4 이고 프레임 수가 맞는지
    page.evaluate("() => { const s = document.getElementById('as-sec'); s.value = '2'; s.dispatchEvent(new Event('input', { bubbles: true })); }"); page.wait_for_timeout(600)
    try:
        with page.expect_download(timeout=300000) as dl:
            page.click('#as-vid-h')
        path = dl.value.path(); data = open(path, 'rb').read()
        info = page.evaluate("() => ASPEED.state().vlast")
        want = int(round(30 * 0.6)) + 60 + int(round(30 * 2.5))
        if not info or (b'Opus' not in data and b'mp4a' not in data) or info.get('audio') not in ('aac', 'opus'):
            fail('asset-speed', 'MP4 에 배경음악(AAC·Opus) 없음: %s' % (info and info.get('audio')))
        if data[4:8] != b'ftyp' or b'avc1' not in data or not info or info.get('frames') != want or len(data) < 50000:
            fail('asset-speed', 'MP4 16:9 이상: %d바이트 · ftyp=%s · avc1=%s · %s (기대 프레임 %d)' % (len(data), data[4:8], b'avc1' in data, info and {k: info.get(k) for k in ('frames', 'how', 'codec')}, want))
        if not dl.value.suggested_filename.endswith('1920x1080_' + dl.value.suggested_filename[-12:-4] + '.mp4'):
            fail('asset-speed', 'MP4 파일 이름 이상: ' + dl.value.suggested_filename)
    except Exception as e:
        fail('asset-speed', 'MP4 16:9 내려받기 실패: %s' % str(e)[:160])
    # 배경음악(assets/bgm · scripts/fetch_bgm.py): 무료 곡 목록(CC0·CC BY 4.0 · 출처 문구 · 파일) · 곡 처음부터 그대로(편집 없음) · 끝 1.2초만 줄임
    #  · 영상에 쓴 곡 = 출처 줄 · 다음 영상은 다른 곡 · 물가 선은 흰색(밝은 테마는 거의 검정)
    try:
        r = page.evaluate("""async () => { const B = ASPEED.bgm, L = await B.load(), bad = [];
            for (const t of L) {
              if (!['CC0', 'CC BY 4.0'].includes(t.lic) || !t.credit || t.credit.indexOf(t.t) < 0 || (t.lic !== 'CC0' && t.credit.indexOf('Creative Commons') < 0)) bad.push('라이선스·출처 ' + t.id);
              const st = await new Promise(res => { const q = new XMLHttpRequest(); q.open('HEAD', 'assets/bgm/' + t.f); q.onload = () => res([q.status, +q.getResponseHeader('content-length')]); q.onerror = () => res([0, 0]); q.send(); });
              if (st[0] !== 200 || !(st[1] > 100000)) bad.push('파일 ' + t.f + ' ' + st); }
            const t = L.find(x => x.d >= 30 && x.full <= 1), D = 12.1, SR = 48000, src = await B.decode(t), out = await B.render(t, D), a = src.getChannelData(0), b = out.getChannelData(0);
            let diff = 0, tail = 0, mid = 0;
            for (let i = Math.round(0.05 * SR); i < Math.round((D - 1.3) * SR); i++) diff = Math.max(diff, Math.abs(a[i] - b[i]));
            for (let i = b.length - Math.round(0.01 * SR); i < b.length; i++) tail = Math.max(tail, Math.abs(b[i]));
            for (let i = SR; i < 3 * SR; i++) mid = Math.max(mid, Math.abs(b[i]));
            const v = ASPEED.state().vlast || {}, ds = ASPEED.state().chart.data.datasets.find(d => d.label === '물가');
            return { n: L.length, bad, id: t.id, diff, tail, mid, len: out.length / SR, used: v.bgm && v.bgm.id, usedT: v.bgm && v.bgm.t, credit: v.credit, next: B.next() && B.next().id,
                     cpi: ds && ds.borderColor, light: document.documentElement.getAttribute('data-theme') === 'light' }; }""")
        if r['n'] < 30 or r['bad']: fail('asset-speed', '배경음악 목록 이상: %d곡 · %s' % (r['n'], r['bad'][:5]))
        if r['diff'] > 1e-6 or abs(r['len'] - 12.1) > 1 / 48000 or r['tail'] > r['mid'] * 0.02 + 1e-4 or r['mid'] < 0.05:
            fail('asset-speed', '배경음악이 곡 처음부터 그대로가 아니거나 끝이 줄지 않음: %s' % {k: r[k] for k in ('id', 'diff', 'len', 'tail', 'mid')})
        if not r['used'] or not r['credit'] or r['usedT'] not in r['credit'] or r['next'] == r['used']:
            fail('asset-speed', '영상 배경음악 기록 이상 (쓴 곡·출처 줄·다음 곡): %s' % {k: r[k] for k in ('used', 'credit', 'next')})
        if r['cpi'] != ('#191f28' if r['light'] else '#ffffff'):
            fail('asset-speed', '물가 선 색이 흰색(밝은 테마는 #191f28)이 아님: %s' % r['cpi'])
    except Exception as e:
        fail('asset-speed', '배경음악 검사 실패: %s' % str(e)[:160])
    sns_ui_check(page, fail)
    # (SNS 검사 뒤 — 아래 시험이 마지막 영상 기록(vlast)을 바꾸므로) 인코더가 도중에 실패할 때 (2026-11-17 PC 크롬 'Encoding error.'로 영상을 못 만들던 것) — 기본 인코더 → 소프트웨어 H.264 → 내장 인코더 · 소리 인코더 실패 → 다음 후보 → 소리 없이
    #  · 만드는 동안 취소 단추가 그대로 있어(진행 문구만 바뀜) 누르면 바로 멈춤
    VJS = """async (t) => { const r = await ASPEED.video(t.k, t.o); const v = ASPEED.state().vlast || {};
        return { ok: !!r, how: v.how, audio: v.audio, frames: v.frames, size: r && r.blob ? r.blob.size : 0, tries: (v.tries || []).map(x => x.s + ':' + x.e), err: v.err || null,
                 st: document.getElementById('as-vstat').innerText.replace(/\\s+/g, ' ') }; }"""
    for name, k, o, want in (('기본 인코더 실패', 'h', {'failV': 1, 'bgm': False}, lambda x: x['how'] in ('webcodecs-sw', 'wasm')),
                             ('기본·소프트웨어 인코더 모두 실패', 'v', {'failV': 2, 'bgm': False}, lambda x: x['how'] == 'wasm'),
                             ('소리 인코더 모두 실패', 'h', {'failA': ['aac', 'opus']}, lambda x: x['audio'] == 'efail' and '소리 인코더 오류' in x['st'] and len(x['tries']) >= 1)):
        dls = []
        def on_dl(d, dls=dls): dls.append(d)
        page.on('download', on_dl)
        try:
            x = page.evaluate(VJS, {'k': k, 'o': o})   # 만들기가 끝날 때까지 기다림 (실패하면 바로 돌아옴 — 내려받기를 5분씩 기다리지 않게)
            page.wait_for_timeout(300)
            data = open(dls[-1].path(), 'rb').read() if x['ok'] and dls else b''
            note = not any(t.startswith('영상') for t in x['tries']) or '인코더 오류로' in x['st']   # 다른 방법으로 만들었으면 상태 줄에 알림
            if not x['ok'] or x['err'] or x['frames'] != want_frames(30, 2) or data[4:8] != b'ftyp' or b'avc1' not in data or len(data) < 50000 or not want(x) or not note:
                fail('asset-speed', '영상 %s → 다른 방법으로 만들지 못함: %s · %d바이트' % (name, {kk: x[kk] for kk in ('ok', 'how', 'audio', 'frames', 'tries', 'err')}, len(data)))
        except Exception as e:
            fail('asset-speed', '영상 %s 시험 실패: %s' % (name, str(e)[:160]))
        page.remove_listener('download', on_dl)
    try:
        page.evaluate("() => { const s = document.getElementById('as-sec'); s.value = '20'; s.dispatchEvent(new Event('input', { bubbles: true })); }"); page.wait_for_timeout(600)
        page.click('#as-vid-h')
        page.wait_for_function("() => /만드는 중 [1-9]/.test(document.getElementById('as-vstat').innerText)", timeout=60000)
        page.click('#as-vx', timeout=5000)
        page.wait_for_function("() => !ASPEED.state().vbusy", timeout=30000)
        x = page.evaluate("() => [document.getElementById('as-vstat').innerText, document.getElementById('as-vid-h').disabled, document.getElementById('as-vid-v').disabled]")
        if '취소' not in x[0] or x[1] or x[2]:
            fail('asset-speed', '영상 만들기 취소 이상: %s' % x)
    except Exception as e:
        fail('asset-speed', '영상 만들기 중 취소 단추를 누를 수 없음: %s' % str(e)[:160])
    page.evaluate("() => { const s = document.getElementById('as-sec'); s.value = '2'; s.dispatchEvent(new Event('input', { bubbles: true })); }"); page.wait_for_timeout(600)


S2_INDEP_JS = """async ([mode, fee, tax, itax, lag]) => { const L = S2debug.last(), D = L.D, cap = S2debug.S().cap;
    const FXi = tax === 'none' ? null : await MBT.fxData();   /* 국내 결제일 기준(2026-12-07): 화면의 D.kr 을 쓰지 않고 환율 자료로 따로 다시 꾸림 */
    const o = { from: L.from, to: L.to, capital: cap, mode, fee: fee / 100, sec: mode === 'real' ? 0.0000206 : 0, divTax: mode === 'real' ? 0.15 : 0, intTax: itax ? 0.154 : 0,
                tax: tax === 'none' ? null : { fx: i => D.fx[i], method: tax, kr: SMB.krTab(D.d, FXi.d, FXi.v) }, rows: true, lag: lag };
    const R = SMB.run(D, S2debug.S().p, o), st = SMB.stats(R), h = SMB.bh(D, R.K.ul, L.from, L.to, cap, o);
    const kv = {}; document.querySelectorAll('#s2-kv > div').forEach(e => { const s = e.querySelectorAll('small'); kv[s[0].innerText] = { b: e.querySelector('b').innerText, sub: s[1] ? s[1].innerText : '' }; });
    const usd = x => (x < 0 ? '−$' : '$') + Math.abs(x).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    const pct = x => (x > 0 ? '+' : x < 0 ? '−' : '') + Math.abs(x * 100).toFixed(2) + '%';
    const exp = { '최종 평가금': usd(R.final), '기간 총 수익률': pct(R.final / cap - 1), '연평균(CAGR)': pct(st.cagr), '최대 낙폭(MDD)': pct(st.mdd), '끝날 전부 팔면': usd(R.liq),
                  [{ tqqq: 'TQQQ', qqq: 'QQQ', spy: 'SPY', qld: 'QLD', sso: 'SSO', spxl: 'SPXL', sqqq: 'SQQQ' }[R.K.ul] + ' 그냥 보유']: pct(h.cagr), '낸 수수료·세금': usd(R.fees + R.taxPaid) };
    if (tax !== 'none') exp['아직 안 낸 양도세'] = usd(R.taxDue);
    const diff = Object.keys(exp).filter(k => !kv[k] || kv[k].b !== exp[k]).map(k => [k, kv[k] && kv[k].b, exp[k]]);
    const same = L.R.final === R.final && L.R.liq === R.liq && L.R.eq.length === R.eq.length && L.R.eq.every((v, i) => v === R.eq[i]);
    const nB = R.rows.filter(r => r.b.length).length, sub = kv['보유 기간'] ? kv['보유 기간'].sub : '';
    return { diff, same, cnt: sub.indexOf('매수 ' + nB + '일 · 전량 매도 ' + R.nSell + '번') >= 0, fin: R.final, from: D.d[L.from], to: D.d[L.to], n: R.eq.length, mdd: st.mdd }; }"""

S2_SIM_JS = r"""/* 투자전략 시뮬레이터 엔진(scripts/stratsim_fit.cjs)으로 SMA 200 프리셋 — 끝 금액·최대 낙폭 */
const F = require(process.argv[1]), M = F.M, [ed, xd, cap, pj] = process.argv.slice(2), p = JSON.parse(pj), cp = M.ssCleanParams('sma', p);
const r = M.ssRunSma(Object.assign({ initial: +cap, monthly: 0, raise: 0, rate: M.ssRate9(cp), dd: true, ed, xd }, M.ssOptsSma(cp)));
console.log(JSON.stringify({ fin: r.points[r.points.length - 1].value, mdd: -M.ssDailyDDMulti(r.dd).pct, first: r.points[0].date, last: r.points[r.points.length - 1].date, n: r.dd.length }));"""


def sma200_check(page, base, fail, local):
    """/tqqq-sma200/ 관리자 'TQQQ SMA 200 백테스트'(2026-11-29 전 이름 'SMA 200' · 주소 /sma200/ — 예전 주소는 404.html 이 새 주소로) — 처음 기본값 = 시뮬레이터 라이브러리 SMA 200 프리셋 + 팔았을 때 SPY · 이자 0%(2026-10-22) · 실전(실제 일봉·1주 단위·수수료 0.25%·선입선출 양도세·이자세)
    · 화면 9칸 = 따로 돌린 엔진(SMB) · 그래프·표(연도별·보유 구간별·일자별 쪽 넘김)·CSV · 조건 바꿔 다시 계산 = 엔진 · 빈 칸 → 기본값
    · 설정은 접는 묶음 6개(처음엔 모두 접힘 · 모두 펼치기) · 그래프 휠 확대(chartjs-plugin-zoom) · 단추는 계산·기본값 (실전)만('상장 전 포함' 단추는 뺌 — 자료 칸에서 고르면 같은 조건 + 상장 전 재현)
    · 맨 아래 규칙 설명서(기본 설정 기준 · 양도세 5월 1일) · 예전 기본값(현금 · 4%) 그대로였던 저장값은 한 번 새 기본값으로 · 직접 바꾼 값은 그대로
    · 자료 칸 '검증용' = 투자전략 시뮬레이터 SMA 200 끝 금액·최대 낙폭(로컬: 저장소 자료로 Node 시뮬레이터 엔진과 대조)
    (엔진 자체의 시뮬레이터 대조 수천 번·세금 독립 검산은 tests/sma200_test.cjs)"""
    page.set_viewport_size({'width': 1280, 'height': 900})
    page.goto(base + 'robots.txt'); page.evaluate("() => { ['s2-set', 's2-scale', 's2-open'].forEach(k => localStorage.removeItem(k)); }")
    page.goto(base + 'tqqq-sma200/', wait_until='load')
    ready = "() => window.S2debug && S2debug.last() && S2debug.last() !== window.__s2p && document.querySelector('#s2-kv')"
    def wait_new():
        page.wait_for_function(ready, timeout=60000); page.evaluate("() => { window.__s2p = S2debug.last(); }"); page.wait_for_timeout(100)
    try:
        wait_new()
    except Exception:
        fail('sma200', 'TQQQ SMA 200 백테스트 결과가 나오지 않음 (60초)'); return
    try:
        d = page.evaluate("""() => { const S = S2debug.S(), ui = {}; document.querySelectorAll('#s2-root select[data-k]').forEach(e => ui[e.dataset.k] = e.value);
            const pre = Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8' }); delete pre.cost;
            return { ok: JSON.stringify(Object.keys(ui).sort().map(k => [k, ui[k]])) === JSON.stringify(Object.keys(pre).sort().map(k => [k, pre[k]])),
                     v: [document.getElementById('s2-cap').value, document.getElementById('s2-mode').value, document.getElementById('s2-fee').value, document.getElementById('s2-tax').value, document.getElementById('s2-itax').value,
                         [...document.querySelectorAll('#s2-per button.on')].map(b => b.dataset.p).join()] }; }""")
        if not d['ok'] or d['v'] != ['100000', 'real', '0.1', 'fifo', 'on', 'all']:
            fail('sma200', '처음 기본값 이상 (기대: 라이브러리 SMA 200 조건 + 팔 때 평균보다 0.8%% 아래 · 팔았을 때 SPY · 이자 0%% · 나눠 사기 5 · 5거래일 · 원금 100000 · 실전 · 0.1%% · 선입선출 · 이자세 · 전체): %s' % d)
        u = page.evaluate("""() => ({ secs: [...document.querySelectorAll('#s2-set details.s2-sec')].map(x => x.dataset.sec + (x.open ? '+' : '')).join(),
            btn: [...document.querySelectorAll('#s2-set .s2-btn')].map(x => x.innerText).join('|'), modes: [...document.querySelectorAll('#s2-mode option')].map(o => o.value).join() })""")
        if u != {'secs': 'sig,rsi,out,ease,bub,cost', 'btn': '계산|기본값 (실전)', 'modes': 'real,pre,sim'}:
            fail('sma200', '설정 묶음·단추·자료 칸 이상 (기대: 접힌 묶음 6개 · 계산|기본값 (실전) · real,pre,sim): %s' % u)
        # 맨 아래 규칙 설명서 — 기본 설정과 같은 값 · 양도세 5월 1일
        g = page.evaluate("() => { const e = document.getElementById('g-sma200'); if (!e) return null; const r = e.getBoundingClientRect(), x = document.getElementById('s2-root').getBoundingClientRect(); return { t: e.innerText, below: r.top >= x.bottom - 1, vis: r.height > 200 }; }")
        need = ['SMA 200 백테스트 규칙 설명서', '$100,000', '2010년 11월 24일', 'QQQ 200일 이동평균', '9일 RSI 90 이상', '7일 RSI 80 미만', 'SPY · 현금 이자 연 0%', 'TQQQ를 살 때 5거래일 · SPY로 옮길 때 5거래일', '1/5, 1/4, 1/3, 1/2, 1/1', '40% 이상', '수수료 0.1%', '5월 1일', '250만 원', '팔 때 완충 0.8%', '0.8% 넘게']
        if not g or not g['below'] or not g['vis'] or [w for w in need if w not in g['t']] or '15거래일' in g['t']:
            fail('sma200', '규칙 설명서가 없거나 화면 아래가 아니거나 기본 설정 값이 빠짐(또는 예전 15거래일이 남음): %s' % (g and {'below': g['below'], 'vis': g['vis'], 'miss': [w for w in need if w not in g['t']], 'old15': '15거래일' in g['t']}))
        page.click('#s2-set [data-secall="1"]'); page.wait_for_timeout(100)   # 아래에서 조건을 바꾸려고 모두 펼침
        page.wait_for_function("() => window.Chart && Chart.getChart('s2-c')", timeout=30000)
        z = page.evaluate("() => { const c = Chart.getChart('s2-c'); return !!(window.ChartZoom && c.options.plugins.zoom && c.options.plugins.zoom.zoom.wheel.enabled && c.options.plugins.zoom.pan.enabled); }")
        if not z: fail('sma200', '그래프 휠 확대(chartjs-plugin-zoom)가 켜지지 않음 — assets/vendor 를 받지 못했거나 설정이 빠짐')
        r = page.evaluate(S2_INDEP_JS, ['real', 0.1, 'fifo', True, 0])
        if r['diff'] or not r['same'] or not r['cnt']:
            fail('sma200', '실전 기본 결과가 따로 돌린 엔진과 다름: %s' % {k: r[k] for k in ('diff', 'same', 'cnt', 'from', 'to')})
        fin0 = r['fin']
        c = page.evaluate("""() => { const ch = Chart.getChart('s2-c'), R = S2debug.last().R; return ch ? [ch.data.labels.length === R.eq.length, ch.data.datasets[4].data.filter(v => v != null).length === R.rows.filter(r => r.b.length).length,
            ch.data.datasets[5].data.filter(v => v != null).length === R.nSell] : null; }""")
        if not c or not all(c): fail('sma200', '그래프 점 수·매수·매도 표시가 엔진과 다름: %s' % c)
        # 표: 연도별(마지막 연말 = 최종) · 보유 구간별(구간 수) · 일자별(50줄 · 2쪽 첫날 · 마지막 쪽 총자산 = 최종)
        t = page.evaluate("""() => { const L = S2debug.last(), R = L.R, D = L.D, usd = x => (x < 0 ? '−$' : '$') + Math.abs(x).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
            const out = {}; let tr = [...document.querySelectorAll('#s2-tb tbody tr')];
            out.year = tr.length === new Set(R.rows.map(r => D.d[r.i].slice(0, 4))).size && tr[tr.length - 1].children[1].innerText === usd(R.final);
            document.querySelector('#s2-tab button[data-v=per]').click(); tr = [...document.querySelectorAll('#s2-tb tbody tr')]; out.per = tr.length === R.periods.length;
            let pl = 0; R.periods.forEach(p => { pl += (p.open ? p.net + p.val : p.net) - p.spend; }); out.perSum = Math.abs(R.final - R.cap - (pl + R.divs + R.intr - R.taxPaid)) < 1e-6 * R.final;
            document.querySelector('#s2-tab button[data-v=day]').click(); tr = [...document.querySelectorAll('#s2-day tbody tr')]; out.day1 = tr.length === Math.min(50, R.rows.length) && tr[0].children[0].innerText === D.d[R.rows[0].i];
            const nx = document.querySelector('#s2-tb .s2-pager .dv-pg[data-pg="2"]'); if (nx) { nx.click(); out.day2 = document.querySelector('#s2-day tbody tr').children[0].innerText === D.d[R.rows[50].i]; }
            const lp = Math.ceil(R.rows.length / 50), lb = document.querySelector('#s2-tb .s2-pager .dv-pg[data-pg="' + lp + '"]'); if (lb) lb.click();
            tr = [...document.querySelectorAll('#s2-day tbody tr')]; out.dayEnd = tr[tr.length - 1].children[0].innerText === D.d[L.to] && tr[tr.length - 1].children[12].innerText === usd(R.final);
            out.bad = [...document.querySelectorAll('#s2-root td, #s2-kv b')].map(e => e.innerText).filter(x => /undefined|NaN|Infinity/.test(x)).slice(0, 3);
            document.querySelector('#s2-tab button[data-v=year]').click(); return out; }""")
        if not all(t[k] for k in ('year', 'per', 'perSum', 'day1', 'dayEnd')) or t.get('day2') is False or t['bad']:
            fail('sma200', '표(연도별·보유 구간별·일자별) 이상: %s' % t)
        with page.expect_download(timeout=15000) as dl:
            page.click('#s2-csv')
        raw = open(dl.value.path(), 'rb').read().decode('utf-8')
        lines = raw.lstrip('﻿').split('\r\n')
        cv = page.evaluate("() => { const L = S2debug.last(); return [L.R.rows.length, L.R.final.toFixed(2)]; }")
        if not raw.startswith('﻿') or len(lines) != cv[0] + 1 or not lines[-1].endswith(',' + cv[1]) or re.search(r'undefined|NaN', raw):
            fail('sma200', 'CSV 이상: %d줄(기대 %d) · 끝 %s' % (len(lines), cv[0] + 1, lines[-1][-30:]))
        # 조건 바꿔 다시 계산 (빈 수수료 칸 → 기본 0.1 · 대기 종목 QQQ · 150일 · 이동평균 · 이자세 끔)
        page.select_option('#s2-k-win', '150'); page.select_option('#s2-k-out', 'qqq'); page.select_option('#s2-k-cs', '2')
        page.select_option('#s2-tax', 'avg'); page.select_option('#s2-itax', 'off'); page.fill('#s2-fee', '')
        page.click('#s2-run'); wait_new()
        r = page.evaluate(S2_INDEP_JS, ['real', 0.1, 'avg', False, 0])
        q = page.evaluate("() => [document.getElementById('s2-fee').value, S2debug.S().p.win, S2debug.S().p.out, S2debug.last().R.K.out]")
        if r['diff'] or not r['same'] or q != ['0.1', '150', 'qqq', 'qqq']:
            fail('sma200', '조건을 바꾼 결과가 엔진과 다름: %s · %s' % ({k: r[k] for k in ('diff', 'same')}, q))
        # 신호 → 체결 '다음 거래일 종가'(하루 늦게): 바꾸면 바로 다시 계산 · 시작 가능일 하루 뒤 · 결과 = 엔진(lag 1)
        fv0 = page.evaluate("() => S2debug.last().fv")
        page.select_option('#s2-lag', '1'); wait_new()
        r = page.evaluate(S2_INDEP_JS, ['real', 0.1, 'avg', False, 1])
        q = page.evaluate("() => [S2debug.S().lag, S2debug.last().o.lag, S2debug.last().fv, [...document.querySelectorAll('#s2-tb thead th, #s2-day thead th')].map(t => t.innerText).join('|')]")
        if r['diff'] or not r['same'] or q[0] != 1 or q[1] != 1 or q[2] != fv0 + 1:
            fail('sma200', "'하루 늦게' 결과가 엔진(lag 1)과 다르거나 시작 가능일이 하루 뒤가 아님: %s · %s" % ({k: r[k] for k in ('diff', 'same')}, q[:3]))
        page.select_option('#s2-lag', '0'); wait_new()
        # 상장 전 포함 — 단추는 뺐고(2026-10-22) 자료 칸에서 고름: 기본값 뒤 자료 칸만 바꾸면 기본값과 같은 조건 · 자료만 상장 전 재현 + 실제 일봉 (로컬은 Worker 대신 합성 자료라 시작일만 확인)
        page.click('#s2-def'); wait_new()
        page.select_option('#s2-mode', 'pre'); page.wait_for_function(ready, timeout=120000); page.evaluate("() => { window.__s2p = S2debug.last(); }"); page.wait_for_timeout(100)
        q = page.evaluate("() => { const L = S2debug.last(), S = S2debug.S(); return { mode: S.mode, fee: S.fee, tax: S.tax, itax: S.itax, lag: S.lag, same: JSON.stringify(S.p) === JSON.stringify(Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8' })), from: L.D.d[L.from], noPre: L.D.noPre }; }")
        if q['mode'] != 'pre' or q['fee'] != 0.1 or q['tax'] != 'fifo' or q['itax'] != 'on' or q['lag'] != 0 or not q['same'] or (not local and (q['noPre'] or q['from'] >= '2000-01-01')):
            fail('sma200', "자료 칸 '상장 전 포함' 이상 (기대: 기본값과 같은 조건 · 상장 전 재현으로 2000년 전 시작): %s" % q)
        page.click('#s2-def'); wait_new()
        # 검증용 자료(투자전략 시뮬레이터 자료 · 소수 주) + 수수료 0.02% · 세금 없음 = 투자전략 시뮬레이터
        page.select_option('#s2-mode', 'sim'); wait_new()
        page.fill('#s2-fee', '0.02'); page.select_option('#s2-tax', 'none'); page.select_option('#s2-itax', 'off'); page.click('#s2-run'); wait_new()
        q = page.evaluate("""() => { const L = S2debug.last(), S = S2debug.S(); return { from: L.D.d[L.from], to: L.D.d[L.to], fin: L.R.final, mdd: L.st.mdd, n: L.R.eq.length, p: S.p,
            ui: [S.mode, S.fee, S.tax, S.itax, [...document.querySelectorAll('#s2-k-ul option')].some(o => o.value === 'sqqq' && o.disabled)] }; }""")
        if q['ui'] != ['sim', 0.02, 'none', 'off', False]:
            fail('sma200', "검증용 자료 설정 이상 (기대: 시뮬 방식 · 0.02% · 세금 미포함 · SQQQ 선택 가능): %s" % q['ui'])
        if local and shutil.which('node'):
            pr = subprocess.run(['node', '-e', S2_SIM_JS, os.path.join(ROOT, 'scripts', 'stratsim_fit.cjs'), q['from'], q['to'], '100000', json.dumps(q['p'])], capture_output=True, text=True, timeout=120)
            try:
                sm = json.loads(pr.stdout.strip().splitlines()[-1])
                if sm['first'] != q['from'] or sm['last'] != q['to'] or sm['n'] != q['n'] or abs(sm['fin'] - q['fin']) > 1e-9 * sm['fin'] or abs(sm['mdd'] - q['mdd']) > 1e-12:
                    fail('sma200', "검증용 자료 결과가 투자전략 시뮬레이터와 다름: 화면 %s · 시뮬레이터 %s" % ({k: q[k] for k in ('from', 'to', 'fin', 'mdd')}, sm))
            except Exception as e:
                fail('sma200', '시뮬레이터 엔진 대조 실패: %s %s' % (e, (pr.stderr or pr.stdout)[-200:]))
        # 기본값 (실전) 단추 → 처음 결과
        page.click('#s2-def'); wait_new()
        if abs(page.evaluate("() => S2debug.last().R.final") - fin0) > 1e-9:
            fail('sma200', "'기본값 (실전)' 단추 뒤 결과가 처음과 다름")
        # 분포 상자(표본 단계부터 숫자) · 좁은 화면 넘침
        page.wait_for_function("() => document.querySelectorAll('#s2-dbox .r7d-k').length >= 6", timeout=60000)
        bx = page.evaluate("() => { const b = document.getElementById('s2-dbox'); return /undefined|NaN/.test(b.innerText) ? b.innerText.slice(0, 200) : ''; }")
        if bx: fail('sma200', '시작일별 분포 상자에 이상한 값: %s' % bx)
        for w in (360, 768):
            page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(250)
            ov = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            if ov > 0: fail('sma200', '%dpx 에서 가로 넘침 %dpx' % (w, ov))
        page.set_viewport_size({'width': 1280, 'height': 900})
        # 예전 저장값: 예전 기본값(현금 · 4% · 판 표시 없음) 그대로였으면 한 번 새 기본값(SPY · 0%) · 직접 바꾼 값(QQQ · 2%)은 그대로 · 판 2에 저장된 현금 · 4%도 그대로
        #   나눠 사기: 판 3 전 저장값이 예전 기본값(15 · 15) 그대로면 한 번 5 · 5 · 직접 바꾼 값(10 · 15)과 판 3에 저장된 15 · 15는 그대로 (2026-10-25)
        #   팔 때 완충: 판 4 전 저장값이 예전 기본값(0%) 그대로면 한 번 0.8% · 직접 바꾼 값(1.5%)과 판 4에 저장된 0%는 그대로 (2026-10-27)
        mig = []
        for old, want in (({'sig': 'qqq', 'out': 'cash', 'cr': '4', 'win': '150'}, ['spy', '0', '150', '5', '5', '0.8']), ({'out': 'qqq', 'cr': '2'}, ['qqq', '2', '200', '5', '5', '0.8']),
                          ({'v': 2, 'out': 'cash', 'cr': '4'}, ['cash', '4', '200', '5', '5', '0.8']), ({'v': 2, 'out': 'spy', 'cr': '0', 'din': '10', 'dout': '15'}, ['spy', '0', '200', '10', '15', '0.8']),
                          ({'v': 3, 'out': 'spy', 'cr': '0', 'din': '15', 'dout': '15'}, ['spy', '0', '200', '15', '15', '0.8']), ({'v': 3, 'out': 'spy', 'cr': '0', 'din': '5', 'dout': '5', 'xb': '1.5'}, ['spy', '0', '200', '5', '5', '1.5']),
                          ({'v': 4, 'out': 'spy', 'cr': '0', 'din': '5', 'dout': '5', 'xb': '0'}, ['spy', '0', '200', '5', '5', '0'])):
            v = old.pop('v', None); j = {'mode': 'real', 'p': old}
            if v: j['v'] = v
            page.evaluate("(j) => localStorage.setItem('s2-set', JSON.stringify(j))", j)
            page.goto(base + 'tqqq-sma200/', wait_until='load')
            page.wait_for_function(ready, timeout=60000); page.evaluate("() => { window.__s2p = S2debug.last(); }")
            got = page.evaluate("() => { const S = S2debug.S(); return [S.p.out, S.p.cr, S.p.win, S.p.din, S.p.dout, S.p.xb, S.v, JSON.parse(localStorage.getItem('s2-set')).v]; }")
            if got[:6] != want or got[6] != 5 or got[7] != 5: mig.append([j, got])
        #   수수료: 판 5 전 저장값이 예전 기본값(0.25%) 그대로면 한 번 0.1% · 직접 바꾼 값(0.3%)과 판 5에 저장된 0.25%는 그대로 · 수수료 없는 저장값은 기본 0.1% (2026-12-04)
        for j, wf in (({'v': 4, 'mode': 'real', 'fee': 0.25}, 0.1), ({'v': 4, 'mode': 'real', 'fee': 0.3}, 0.3), ({'v': 5, 'mode': 'real', 'fee': 0.25}, 0.25), ({'mode': 'real', 'fee': 0.25}, 0.1), ({'v': 4, 'mode': 'real'}, 0.1)):
            page.evaluate("(j) => localStorage.setItem('s2-set', JSON.stringify(j))", j)
            page.goto(base + 'tqqq-sma200/', wait_until='load')
            page.wait_for_function(ready, timeout=60000); page.evaluate("() => { window.__s2p = S2debug.last(); }")
            got = page.evaluate("() => [S2debug.S().fee, document.getElementById('s2-fee').value, S2debug.last().o.fee]")
            if got[0] != wf or got[1] != str(wf) or abs(got[2] - wf / 100) > 1e-12: mig.append([j, got])
        if mig: fail('sma200', '예전 저장값 옮기기 이상 (기대: 예전 기본값만 SPY · 0%% / 5 · 5거래일 / 팔 때 0.8%% / 수수료 0.1%% · 저장값 판 5): %s' % mig)
        page.evaluate("() => { ['s2-set', 's2-scale', 's2-open'].forEach(k => localStorage.removeItem(k)); }")
    except Exception as e:
        fail('sma200', 'TQQQ SMA 200 백테스트 검사 실패: %s' % str(e)[:200])



# 'SOXL SMA 160' 손잡이 (사용자 결정 2026-11-05 — 탐색 후보 C · 화면 SXCFG.def · 시뮬레이터 라이브러리 #45 와 같음) — 검사에 따로 적어 원본과 대조
SX_C160 = "{ sig: 'soxl', win: '160', ul: 'soxl', eb: '5', xb: '0.8', cb: '5', cs: '5', settle: '1', ohw: '14', oh: '75', coolw: '7', cool: '60', out: 'spy', cr: '0', din: '10', dout: '0', bga: 'soxl', bgw: '250', bg: '75' }"
SX_INDEP_JS = S2_INDEP_JS.replace('S2debug', 'SXdebug').replace('#s2-kv', '#sx-kv').replace("sqqq: 'SQQQ' }", "sqqq: 'SQQQ', soxl: 'SOXL', soxx: 'SOXX' }") \
    .replace("const R = SMB.run(D, SXdebug.S().p, o),", "const BO = SXdebug.bot(), R = BO ? SMBB.run(D, SXdebug.S().p, Object.assign({}, o, { bot: BO })) : SMB.run(D, SXdebug.S().p, o),")
assert 'SMBB.run(D, SXdebug.S().p' in SX_INDEP_JS
# 바닥 분할매수(2026-12-01 · SXCFG.bot · [SMA200-BOT] SMBB) — 화면 기본값 · 엔진에 준 설정(낙폭 · 선행 PER)을 자료 파일로 따로 만들어 대조 · 같은 조건 '바닥 분할매수 없이' = SMB.run · 표 · 켜고 끄기 · 틀린 칸 · 같은 날 같은 종목을 사고팔지 않음
SX_BOT_JS = """async () => { const L = SXdebug.last(), S = SXdebug.S(), D = L.D, BO = L.bo, R = L.R, out = {};
    const f = p => fetch('data/' + p, { cache: 'no-cache' }).then(r => r.json()), ref = await f('semis/sox_fwd_ref.json'), sq = await f('semis/soxq_pe.json');
    const P = SMBB.peRows(ref, sq), pe = SMBB.peArr(D, P.rows, 10), dd = SMBB.ddArr(D, 'soxx', 252);
    out.set = JSON.stringify(S.bot) === JSON.stringify({ on: true, lv: '34,38,43,49,55,63', tr: '10', pe: '18' }) && [...['lv', 'tr', 'pe']].map(k => document.getElementById('sx-bot-' + k).value).join('|') === '34,38,43,49,55,63|10|18' && document.getElementById('sx-bot-on').value === 'on';
    out.opt = !!BO && JSON.stringify(BO.lv) === JSON.stringify([-0.34, -0.38, -0.43, -0.49, -0.55, -0.63]) && BO.tr === 0.1 && BO.cap === 18 && BO.dd.length === D.d.length && BO.dd.every((v, i) => v === dd[i]) && BO.pe.every((v, i) => v === pe[i]);
    const o = Object.assign({ from: L.from, to: L.to, rows: true }, SXdebug.opts(D)), R0 = SMB.run(D, S.p, o), s0 = SMB.stats(R0);
    out.base = !!L.R0 && L.R0.final === R0.final && L.R0.eq.every((v, i) => v === R0.eq[i]);
    const kv = {}; document.querySelectorAll('#sx-kv > div').forEach(e => { const sm = e.querySelectorAll('small'); kv[sm[0].innerText] = { b: e.querySelector('b').innerText, sub: sm[1] ? sm[1].innerText : '' }; });
    const pct = x => (x > 0 ? '+' : x < 0 ? '−' : '') + Math.abs(x * 100).toFixed(2) + '%';
    out.kv = !!kv['바닥 분할매수 없이'] && kv['바닥 분할매수 없이'].b === pct(s0.cagr) && kv['바닥 분할매수 없이'].sub.indexOf('MDD ' + pct(s0.mdd)) >= 0 && !!kv['바닥 분할매수'] && kv['바닥 분할매수'].b === R.bot.n + '번';
    out.n = R.bot.n; out.eps = R.bot.log.map(c => D.d[c.from] + ':' + c.steps.length + ':' + c.how);
    /* 산 날 규칙: 그날 종가에 시장 밖 종목('spy' 칸 = IVV)을 팔고 → 다음 거래일 종가에 SOXL (그 사이 신호가 바뀌면 판 돈은 주 전략 현금 · 마지막 날 판 것은 아직) */
    /* 같은 날 같은 종목을 사고팔지 않음(2026-12-01 — 자동매매 프로그램에 넣으며): 단계 날엔 주 전략이 IVV 를 사지 않음 */
    out.rule = R.rows.every((r, j) => !r.bot || r.bot.every(t => r.tgt === 'spy' && !r.b.some(x => x.k === 'spy' && !x.bot) && t.pe <= 18 && t.pe === pe[r.i] && t.dd === dd[r.i] && t.dd <= t.lv && t.s.k === 'spy' && t.s.bot &&
      (t.b ? t.b.k === 'soxl' && t.b.bot && !!R.rows[j + 1] && t.bi === R.rows[j + 1].i && (R.rows[j + 1].rb || []).indexOf(t) >= 0 : t.rel != null || j === R.rows.length - 1)));
    out.next = R.rows.filter(r => r.rb).length > 0 && R.rows.every((r, j) => !r.rb || r.rb.every(t => !!R.rows[j - 1] && t.i === R.rows[j - 1].i));
    /* 한 단계 금액 = 10% × (그때 시장 밖 종목 평가금 + 남은 현금) — 이미 산 바닥 SOXL · 다음 날 살 판 돈은 뺌 (2026-12-01 03:49 사용자 결정)
       그날 끝 상태에서 거꾸로: 판 직전 주식 = 끝 주식 + 이 단계부터 판 주 · 판 직전 (현금 − 판 돈) = 끝 현금 − 분배금 − 그날 판 돈 전부 */
    out.amt = R.rows.every(r => !r.bot || r.bot.every((t, k) => { const net = r.bot.reduce((a, x) => a + x.s.net, 0), q = r.bot.slice(k).reduce((a, x) => a + x.s.q, 0),
      w0 = 0.1 * ((r.sh.spy + q) * D.px.spy[r.i] + r.cash - r.div - net); return Math.abs(t.want - w0) < 1e-6 * w0 && t.s.q * D.px.spy[r.i] <= t.want + 1e-6; }));
    /* 시장 밖 종목 자료 = IVV (자동매매와 같은 종목 · 2026-12-01) — 엔진 'spy' 칸이 IVV 종가 · SPY 종가와 다름 */
    { const j = await window.mdLoad('etfcagr.json'), iv = MBT.fromCagr(j.series.IVV), sp = MBT.fromCagr(j.series.SPY), at = (X, i) => X.c[X.d.indexOf(D.d[i])];
      out.ivv = [L.from, Math.floor((L.from + L.to) / 2), L.to].every(i => D.px.spy[i] === at(iv, i) && D.px.spy[i] !== at(sp, i)) && document.querySelector('#sx-k-out option[value=spy]').innerText === 'IVV'; }
    document.querySelector('#sx-tab button[data-v=bot]').click(); const tr = [...document.querySelectorAll('#sx-bott tbody tr')]; out.tab = tr.length === R.bot.n && R.bot.n > 0;
    out.txt = R.bot.n > 0 && document.querySelector('#sx-bott').innerText.indexOf('선행 PER') >= 0;
    const ch = Chart.getChart('sx-c'), ds = ch.data.datasets; out.chart = ds.length === 8 && ds[6].label === '바닥 분할매수 없이' && ds[6].data.length === R0.eq.length && ds[7].label === '바닥 분할매수' && ds[7].data.filter(v => v != null).length === R.rows.filter(r => r.bot || r.rb).length;   /* 판 날 · 산 날 */
    document.querySelector('#sx-tab button[data-v=year]').click();
    out.bad = [...document.querySelectorAll('#sx-root td, #sx-kv b, #sx-kv small')].map(e => e.innerText).filter(x => /undefined|NaN|Infinity/.test(x)).slice(0, 3);
    return out; }"""


def soxl160_check(page, base, fail, local):
    """/soxl-sma160/ 관리자 'SOXL SMA 160 백테스트' (2026-11-05 — 처음 'SOXL SMA 200' · 같은 날 기본값 = 탐색 후보 C · 이름 SOXL SMA 160) — 'SMA 200 백테스트'와 같은 화면 코드(S2PAGE · SXCFG)
    · 처음 기본값 = 'SOXL SMA 160'(SX_C160 · 시뮬레이터 라이브러리 #45 와 같은 손잡이): 신호 SOXL 160일 · +5% · −0.8% · 확인 5/5 · 결제 1 · RSI(14) 75 · RSI(7) 60 · 시장 밖 IVV(엔진 'spy' 칸 · 2026-12-01 자동매매와 같게 — 검증용 자료만 SPY) · 0% · 나눠 사기 10/0 · 버블 SOXL 250일 +75% · 0.25% · 선입선출 · 이자세
    · 종목 칸(SOXL·SOXX·QQQ·IVV) · 자료 칸 실전·상장 전 포함·시뮬레이터 검증용(로컬: Node 시뮬레이터 엔진과 대조) · 첫 시작 가능일 2011-03-07 = 설명서
    · 화면 9칸 = 따로 돌린 엔진 · 그래프·표·CSV · 조건 바꿔 다시 계산 · 하루 늦게 · 상장 전 포함(배포: 재현으로 1996년 전 시작) · 기본값 단추 · 분포(이름 · 경고 문구) · 넘침
    · 저장 키 sx-set 따로 — TQQQ 화면 저장값(s2-set)을 건드리지 않음 · 판 2(pv) — 예전 판(SOXL SMA 200 시절) 저장 손잡이는 새 기본값으로 · 예전 주소 /soxl-sma200/ → 404.html 이 새 주소로(배포)
    · 바닥 분할매수(2026-12-01 · SXCFG.bot · [SMA200-BOT] SMBB — 기본 켬 · SOX 선행 PER ≤ 18 · SOXX 252거래일 고점 대비 −34/−38/−43/−49/−55/−63%(같은 날 14:41 — 예전 −37/−40/−44/−49/−55/−63%) · IVV+남은 현금의 10%씩 · 그날 IVV 매도 → 다음 거래일 SOXL · 자동매매 프로그램도 같은 규칙):
      엔진에 준 설정 = 자료 파일로 따로 만든 것 · '바닥 분할매수 없이' 칸·회색 선 = SMB.run · 표 '바닥 분할매수' 탭 · 산 날 규칙 · 끄면 SMB.run 과 같음 · 다시 켜면 처음 결과 · 틀린 칸 → 기본값 · 바꾼 칸 계산
      (시뮬레이터 대조는 끄고 — 투자전략 시뮬레이터에는 없는 규칙 · 엔진 독립 검산은 tests/sma200_test.cjs ⑧)
    (엔진 SOXL 자료 독립 검산·실전=시뮬 날짜·TQQQ 결과 그대로·라이브러리 프리셋 = 화면 기본값은 tests/sma200_test.cjs ⑥)"""
    page.set_viewport_size({'width': 1280, 'height': 900})
    page.goto(base + 'robots.txt')
    # 예전 주소 /soxl-sma200/ → 404.html(routes.json "moved")이 새 주소로 — 만든 404.html 의 스크립트를 가짜 location 으로 돌려 봄 · 배포: 실제로 열어 봄
    try:
        t404 = open(os.path.join(ROOT, '404.html'), encoding='utf-8').read()
        js = re.search(r'<script>(.*?)</script>', t404, re.S).group(1)
        mv = page.evaluate("""([js]) => { const out = [], f = new Function('location', js);
            for (const p of ['/soxl-sma200/', '/soxl-sma200', '/sma200/', '/sma200', '/no-such-page/', '/']) f({ pathname: p, search: '?a=1', hash: '#h', replace: u => out.push(u) }); return out; }""", [js])
        if mv != ['https://d-capitalism.com/soxl-sma160/?a=1#h'] * 2 + ['https://d-capitalism.com/tqqq-sma200/?a=1#h'] * 2 + ['https://d-capitalism.com/'] * 2:
            fail('soxl-sma160', '404.html 예전 주소 옮기기 이상: %s' % mv)
        if not local:
            page.goto(base + 'soxl-sma200/', wait_until='load')
            page.wait_for_url(base + 'soxl-sma160/', timeout=20000)
            page.goto(base + 'sma200/', wait_until='load')   # 2026-11-29 'SMA 200' → 'TQQQ SMA 200' (/tqqq-sma200/)
            page.wait_for_url(base + 'tqqq-sma200/', timeout=20000)
    except Exception as e:
        fail('soxl-sma160', '예전 주소 /soxl-sma200/ · /sma200/ 이 새 주소로 옮겨지지 않음: %s · %s' % (page.url, str(e)[:120]))
    page.goto(base + 'robots.txt')   # 처음 여는 화면처럼: 이 화면 저장값을 비우고 TQQQ 화면 저장값(s2-set)을 하나 넣어 둠 → 끝에서 그대로인지 봄
    page.evaluate("() => { ['sx-set', 'sx-scale', 'sx-open'].forEach(k => localStorage.removeItem(k)); localStorage.setItem('s2-set', '{\"v\":4,\"mode\":\"real\",\"p\":{\"win\":\"150\"}}'); }")
    page.goto(base + 'soxl-sma160/', wait_until='load')
    ready = "() => window.SXdebug && SXdebug.last() && SXdebug.last() !== window.__sxp && document.querySelector('#sx-kv')"
    def wait_new(ms=60000):
        page.wait_for_function(ready, timeout=ms); page.evaluate("() => { window.__sxp = SXdebug.last(); }"); page.wait_for_timeout(100)
    try:
        wait_new()
    except Exception:
        fail('soxl-sma160', 'SOXL SMA 160 백테스트 결과가 나오지 않음 (60초)'); return
    try:
        d = page.evaluate("""() => { const S = SXdebug.S(), ui = {}, L = SXdebug.last(); document.querySelectorAll('#sx-root select[data-k]').forEach(e => ui[e.dataset.k] = e.value);
            const pre = Object.assign({}, SMB.PRESET, """ + SX_C160 + """); delete pre.cost;
            const op = k => [...document.querySelectorAll('#sx-k-' + k + ' option')].map(o => o.value + (o.disabled ? '!' : '')).join();
            return { ok: JSON.stringify(Object.keys(ui).sort().map(k => [k, ui[k]])) === JSON.stringify(Object.keys(pre).sort().map(k => [k, pre[k]])),
                     v: [document.getElementById('sx-cap').value, document.getElementById('sx-mode').value, document.getElementById('sx-fee').value, document.getElementById('sx-tax').value, document.getElementById('sx-itax').value,
                         [...document.querySelectorAll('#sx-per button.on')].map(b => b.dataset.p).join()],
                     tk: [op('sig'), op('ul'), op('out'), op('bga')], fv: L.D.d[L.fv], from: L.D.d[L.from], K: [L.R.K.sig, L.R.K.ul, L.R.K.bga, L.R.K.out],
                     title: document.querySelector('#sx-set h3').innerText, s2: !!document.getElementById('s2-root'), pv: S.pv }; }""")
        if not d['ok'] or d['v'] != ['100000', 'real', '0.1', 'fifo', 'on', 'all'] or d['K'] != ['soxl', 'soxl', 'soxl', 'spy'] or d['fv'] != '2011-03-07' or d['from'] != '2011-03-07' or not d['title'].startswith('SOXL SMA 160 백테스트') or d['s2'] or d['pv'] != 2:
            fail('soxl-sma160', "처음 기본값 이상 (기대: 'SOXL SMA 160' 손잡이 · 신호·사는 종목·버블 SOXL · 시장 밖 SPY · 첫날 2011-03-07 · 판 2): %s" % d)
        if d['tk'] != ['soxl,soxx,qqq,spy', 'soxl,soxx', 'cash,spy,qqq,soxx', 'soxl,soxx,qqq,spy']:
            fail('soxl-sma160', '종목 칸 선택지 이상 (기대: 신호 SOXL·SOXX·QQQ·SPY · 사는 종목 SOXL·SOXX · 시장 밖 현금·SPY·QQQ·SOXX · 버블 SOXL·SOXX·QQQ·SPY): %s' % d['tk'])
        u = page.evaluate("""() => ({ secs: [...document.querySelectorAll('#sx-set details.s2-sec')].map(x => x.dataset.sec + (x.open ? '+' : '')).join(),
            btn: [...document.querySelectorAll('#sx-set .s2-btn')].map(x => x.innerText).join('|'), modes: [...document.querySelectorAll('#sx-mode option')].map(o => o.value).join() })""")
        if u != {'secs': 'sig,rsi,out,ease,bub,bot,cost', 'btn': '계산|기본값 (실전)', 'modes': 'real,pre,sim'}:
            fail('soxl-sma160', '설정 묶음·단추·자료 칸 이상 (기대: 접힌 묶음 7개(바닥 분할매수 포함) · 계산|기본값 (실전) · real,pre,sim): %s' % u)
        g = page.evaluate("() => { const e = document.getElementById('g-soxl160'); if (!e) return null; const r = e.getBoundingClientRect(), x = document.getElementById('sx-root').getBoundingClientRect(); return { t: e.textContent.replace(/\\s+/g, ' '), below: r.top >= x.bottom - 1, vis: r.height > 200 }; }")   # 접힌 질문 답까지
        need = ['SOXL SMA 160 백테스트 규칙 설명서', '$100,000', '2011년 3월 7일', 'SOXL 160일 이동평균', '14일 RSI 75 이상', '7일 RSI 60 미만', 'IVV · 현금 이자 연 0%', 'SOXL을 살 때 10거래일 · IVV로 옮길 때 한 번에', '자동매매 프로그램과 같은 종목', 'SPY가 아니라 IVV인 건',
                '1/10, 1/9, 1/8', 'SOXL 250일 이동평균보다 75% 이상', '수수료 0.1%', '5월 1일', '250만 원', '살 때 완충 5%', '팔 때 완충 0.8%', '0.8% 넘게', '5거래일 이어진 날', 'ICE Semiconductor Index']
        if not g or not g['below'] or not g['vis'] or [w for w in need if w not in g['t']] or 'TQQQ를 살 때' in g['t'] or 'SOXX 200일' in g['t'] or 'SOXL SMA 200' in g['t']:
            fail('soxl-sma160', '규칙 설명서가 없거나 화면 아래가 아니거나 기본 설정 값이 빠짐: %s' % (g and {'below': g['below'], 'vis': g['vis'], 'miss': [w for w in need if w not in g['t']]}))
        page.click('#sx-set [data-secall="1"]'); page.wait_for_timeout(100)
        page.wait_for_function("() => window.Chart && Chart.getChart('sx-c')", timeout=30000)
        z = page.evaluate("() => { const c = Chart.getChart('sx-c'); return !!(window.ChartZoom && c.options.plugins.zoom && c.options.plugins.zoom.zoom.wheel.enabled && c.options.plugins.zoom.pan.enabled); }")
        if not z: fail('soxl-sma160', '그래프 휠 확대(chartjs-plugin-zoom)가 켜지지 않음')
        r = page.evaluate(SX_INDEP_JS, ['real', 0.1, 'fifo', True, 0])
        if r['diff'] or not r['same'] or not r['cnt']:
            fail('soxl-sma160', '실전 기본 결과가 따로 돌린 엔진과 다름: %s' % {k: r[k] for k in ('diff', 'same', 'cnt', 'from', 'to')})
        fin0 = r['fin']
        b = page.evaluate(SX_BOT_JS)
        if not all(b[k] for k in ('set', 'opt', 'base', 'kv', 'rule', 'next', 'amt', 'ivv', 'tab', 'txt', 'chart')) or b['bad'] or not b['n']:
            fail('soxl-sma160', '바닥 분할매수 이상 (기대: 기본 켬 · 34/38/43/49/55/63%% · 10%% · PER 18 · 엔진 설정 = 자료로 따로 만든 것 · 바닥 분할매수 없이 = SMB.run · 단계 날 주 전략 IVV 매수 없음 · 표·그래프 · 그날 IVV 매도 → 다음 거래일 SOXL · 한 단계 = 10%% × (IVV + 남은 현금) · 시장 밖 자료 IVV): %s' % b)
        # 끄면 바닥 분할매수 없이(SMB.run)와 같고 표에 바닥 분할매수 탭이 없음 → 다시 켜면 처음 결과
        page.select_option('#sx-bot-on', 'off'); wait_new()
        q = page.evaluate("""() => { const L = SXdebug.last(); return { bo: !!L.bo, r0: !!L.R0, bot: !!L.R.bot, tab: !!document.querySelector('#sx-tab button[data-v=bot]'), kv: !!document.evaluate("//small[text()='바닥 분할매수 없이']", document, null, 9, null).singleNodeValue, on: SXdebug.S().bot.on }; }""")
        r = page.evaluate(SX_INDEP_JS, ['real', 0.1, 'fifo', True, 0])
        if any(q[k] for k in ('bo', 'r0', 'bot', 'tab', 'kv', 'on')) or r['diff'] or not r['same']:
            fail('soxl-sma160', '바닥 분할매수를 끈 결과가 바닥 분할매수 없이(SMB.run)와 다름: %s · %s' % (q, {k: r[k] for k in ('diff', 'same')}))
        page.select_option('#sx-bot-on', 'on'); wait_new()
        if abs(page.evaluate("() => SXdebug.last().R.final") - fin0) > 1e-9:
            fail('soxl-sma160', '바닥 분할매수를 다시 켠 결과가 처음과 다름')
        # 틀린 칸 → 기본값 · 바꾼 칸 → 그 값으로 계산 (산 날마다 낙폭 ≤ 단계 · PER ≤ 상한)
        page.fill('#sx-bot-lv', 'abc'); page.fill('#sx-bot-tr', '0'); page.fill('#sx-bot-pe', ''); page.click('#sx-run'); wait_new()
        q = page.evaluate("() => [SXdebug.S().bot, ['lv', 'tr', 'pe'].map(k => document.getElementById('sx-bot-' + k).value).join('|'), SXdebug.last().R.final]")
        if q[0] != {'on': True, 'lv': '34,38,43,49,55,63', 'tr': '10', 'pe': '18'} or q[1] != '34,38,43,49,55,63|10|18' or abs(q[2] - fin0) > 1e-9:
            fail('soxl-sma160', '바닥 분할매수 틀린 칸이 기본값으로 돌아가지 않음: %s' % q)
        page.fill('#sx-bot-lv', '-35, 30 30'); page.fill('#sx-bot-tr', '5'); page.fill('#sx-bot-pe', '25'); page.click('#sx-run'); wait_new()
        q = page.evaluate("""() => { const L = SXdebug.last(), R = L.R, S = SXdebug.S(); return { bot: S.bot, ui: ['lv', 'tr', 'pe'].map(k => document.getElementById('sx-bot-' + k).value).join('|'), bo: L.bo && [L.bo.lv, L.bo.tr, L.bo.cap],
            ok: R.rows.every(r => !r.bot || r.bot.every(t => t.pe <= 25 && t.dd <= t.lv && (t.lv === -0.3 || t.lv === -0.35))), n: R.bot && R.bot.n, sum: document.querySelector('#sx-set details[data-sec=bot] summary').innerText }; }""")
        if q['bot'] != {'on': True, 'lv': '30,35', 'tr': '5', 'pe': '25'} or q['ui'] != '30,35|5|25' or q['bo'] != [[-0.3, -0.35], 0.05, 25] or not q['ok'] or not q['n'] or 'SOXX 52주 고점 대비 −30/−35% · IVV+남은 현금의 5%씩 · 선행 PER 25 이하' not in q['sum']:
            fail('soxl-sma160', '바닥 분할매수 칸을 바꾼 계산 이상: %s' % q)
        page.click('#sx-def'); wait_new()
        c = page.evaluate("""() => { const ch = Chart.getChart('sx-c'), R = SXdebug.last().R, ds = ch && ch.data.datasets.map(x => x.label); return ch ? [ch.data.labels.length === R.eq.length, ch.data.datasets[4].data.filter(v => v != null).length === R.rows.filter(r => r.b.some(b => !b.bot)).length,
            ch.data.datasets[5].data.filter(v => v != null).length === R.nSell, ds[0] === 'SOXL 종가' && ds[1] === '160일 평균' && ds[3] === 'SOXL 그냥 보유'] : null; }""")
        if not c or not all(c): fail('soxl-sma160', '그래프 점 수·매수·매도 표시·이름이 엔진과 다름: %s' % c)
        t = page.evaluate("""() => { const L = SXdebug.last(), R = L.R, D = L.D, usd = x => (x < 0 ? '−$' : '$') + Math.abs(x).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
            const out = {}; let tr = [...document.querySelectorAll('#sx-tb tbody tr')];
            out.year = tr.length === new Set(R.rows.map(r => D.d[r.i].slice(0, 4))).size && tr[tr.length - 1].children[1].innerText === usd(R.final);
            document.querySelector('#sx-tab button[data-v=per]').click(); tr = [...document.querySelectorAll('#sx-tb tbody tr')]; out.per = tr.length === R.periods.length;
            let pl = 0; R.periods.forEach(p => { pl += (p.open ? p.net + p.val : p.net) - p.spend; }); out.perSum = Math.abs(R.final - R.cap - (pl + R.divs + R.intr - R.taxPaid)) < 1e-6 * R.final;
            out.names = tr.every(x => ['SOXL', 'IVV'].indexOf(x.children[1].innerText) >= 0) && tr.some(x => x.children[1].innerText === 'IVV');
            document.querySelector('#sx-tab button[data-v=day]').click(); tr = [...document.querySelectorAll('#sx-day tbody tr')]; out.day1 = tr.length === Math.min(50, R.rows.length) && tr[0].children[0].innerText === D.d[R.rows[0].i];
            out.head = [...document.querySelectorAll('#sx-day thead th')].map(x => x.innerText)[3] === 'SOXL 종가';
            const nx = document.querySelector('#sx-tb .s2-pager .dv-pg[data-pg="2"]'); if (nx) { nx.click(); out.day2 = document.querySelector('#sx-day tbody tr').children[0].innerText === D.d[R.rows[50].i]; }
            const lp = Math.ceil(R.rows.length / 50), lb = document.querySelector('#sx-tb .s2-pager .dv-pg[data-pg="' + lp + '"]'); if (lb) lb.click();
            tr = [...document.querySelectorAll('#sx-day tbody tr')]; out.dayEnd = tr[tr.length - 1].children[0].innerText === D.d[L.to] && tr[tr.length - 1].children[12].innerText === usd(R.final);
            out.bad = [...document.querySelectorAll('#sx-root td, #sx-kv b')].map(e => e.innerText).filter(x => /undefined|NaN|Infinity/.test(x)).slice(0, 3);
            document.querySelector('#sx-tab button[data-v=year]').click(); return out; }""")
        if not all(t[k] for k in ('year', 'per', 'perSum', 'names', 'day1', 'head', 'dayEnd')) or t.get('day2') is False or t['bad']:
            fail('soxl-sma160', '표(연도별·보유 구간별·일자별) 이상: %s' % t)
        with page.expect_download(timeout=15000) as dl:
            page.click('#sx-csv')
        raw = open(dl.value.path(), 'rb').read().decode('utf-8')
        lines = raw.lstrip('﻿').split('\r\n')
        cv = page.evaluate("() => { const L = SXdebug.last(); return [L.R.rows.length, L.R.final.toFixed(2), L.D.d[L.from], L.D.d[L.to]]; }")
        if not raw.startswith('﻿') or len(lines) != cv[0] + 1 or not lines[-1].endswith(',' + cv[1]) or re.search(r'undefined|NaN', raw) or \
                dl.value.suggested_filename != 'soxl-sma160-backtest-%s_%s.csv' % (cv[2], cv[3]) or 'SOXL 종가' not in lines[0]:
            fail('soxl-sma160', 'CSV 이상: %d줄(기대 %d) · 이름 %s · 끝 %s' % (len(lines), cv[0] + 1, dl.value.suggested_filename, lines[-1][-30:]))
        page.select_option('#sx-k-win', '150'); page.select_option('#sx-k-out', 'qqq'); page.select_option('#sx-k-cs', '2')
        page.select_option('#sx-tax', 'avg'); page.select_option('#sx-itax', 'off'); page.fill('#sx-fee', '')
        page.click('#sx-run'); wait_new()
        r = page.evaluate(SX_INDEP_JS, ['real', 0.1, 'avg', False, 0])
        q = page.evaluate("() => [document.getElementById('sx-fee').value, SXdebug.S().p.win, SXdebug.S().p.out, SXdebug.last().R.K.out, SXdebug.last().R.K.ul]")
        if r['diff'] or not r['same'] or q != ['0.1', '150', 'qqq', 'qqq', 'soxl']:
            fail('soxl-sma160', '조건을 바꾼 결과가 엔진과 다름: %s · %s' % ({k: r[k] for k in ('diff', 'same')}, q))
        fv0 = page.evaluate("() => SXdebug.last().fv")
        page.select_option('#sx-lag', '1'); wait_new()
        r = page.evaluate(SX_INDEP_JS, ['real', 0.1, 'avg', False, 1])
        q = page.evaluate("() => [SXdebug.S().lag, SXdebug.last().o.lag, SXdebug.last().fv]")
        if r['diff'] or not r['same'] or q[0] != 1 or q[1] != 1 or q[2] != fv0 + 1:
            fail('soxl-sma160', "'하루 늦게' 결과가 엔진(lag 1)과 다르거나 시작 가능일이 하루 뒤가 아님: %s · %s" % ({k: r[k] for k in ('diff', 'same')}, q))
        page.select_option('#sx-lag', '0'); wait_new()
        page.click('#sx-def'); wait_new()
        page.select_option('#sx-mode', 'pre'); wait_new(180000)
        q = page.evaluate("""() => { const L = SXdebug.last(), S = SXdebug.S(); return { mode: S.mode, fee: S.fee, tax: S.tax, itax: S.itax, lag: S.lag,
            same: JSON.stringify(S.p) === JSON.stringify(Object.assign({}, SMB.PRESET, """ + SX_C160 + """)), from: L.D.d[L.from], noPre: L.D.noPre,
            lst: L.D.lst && L.D.lst.soxl != null ? L.D.d[L.D.lst.soxl] : null, ivv: L.D.lst && L.D.lst.spy != null ? L.D.d[L.D.lst.spy] : null,
            spy0: L.D.d[L.D.px.spy.findIndex(v => v > 0)], nm: document.querySelector('#sx-k-out option[value=spy]').innerText }; }""")
        if q['mode'] != 'pre' or q['fee'] != 0.1 or q['tax'] != 'fifo' or q['itax'] != 'on' or q['lag'] != 0 or not q['same'] or q['nm'] != 'IVV' or \
                (not local and (q['noPre'] or q['from'] >= '1996-01-01' or q['lst'] != '2010-03-11' or q['ivv'] != '2000-05-19' or q['spy0'] >= '1996-01-01')):
            fail('soxl-sma160', "자료 칸 '상장 전 포함' 이상 (기대: 기본값과 같은 조건 · 상장 전 재현으로 1996년 전 시작 · SOXL 상장 2010-03-11 · 시장 밖 IVV(상장 2000-05-19 · 그 전은 재현)): %s" % q)
        page.click('#sx-def'); wait_new()
        # 검증용 자료(투자전략 시뮬레이터 자료 · 2026-11-05 SOXL·SOXX 열) + 수수료 0.02% · 세금 없음 = 투자전략 시뮬레이터 SMA(같은 손잡이)
        page.select_option('#sx-mode', 'sim'); wait_new()
        page.select_option('#sx-bot-on', 'off'); wait_new()   # 투자전략 시뮬레이터에는 바닥 분할매수가 없음 — 끄고 대조
        page.fill('#sx-fee', '0.02'); page.select_option('#sx-tax', 'none'); page.select_option('#sx-itax', 'off'); page.click('#sx-run'); wait_new()
        q = page.evaluate("""() => { const L = SXdebug.last(), S = SXdebug.S(); return { from: L.D.d[L.from], to: L.D.d[L.to], fin: L.R.final, mdd: L.st.mdd, n: L.R.eq.length, p: S.p, ul: L.R.K.ul,
            ui: [S.mode, S.fee, S.tax, S.itax], nm: document.querySelector('#sx-k-out option[value=spy]').innerText }; }""")
        if q['ui'] != ['sim', 0.02, 'none', 'off'] or q['ul'] != 'soxl' or q['from'] != '1995-04-28' or q['nm'] != 'SPY':   # 검증용은 시뮬레이터 자료(prices.csv SPY) 그대로 → 이름도 SPY   # 시뮬레이터 자료는 상장 전 재현 포함(SOXL·SOXX 1994-05-04 ~) → 버블 250일 평균까지 나온 1995-04-28 부터
            fail('soxl-sma160', "검증용 자료 설정 이상 (기대: 시뮬 방식 · 0.02%% · 세금 미포함 · SOXL · 첫날 1995-04-28): %s" % {k: q[k] for k in ('ui', 'ul', 'from')})
        if local and shutil.which('node'):
            pr = subprocess.run(['node', '-e', S2_SIM_JS, os.path.join(ROOT, 'scripts', 'stratsim_fit.cjs'), q['from'], q['to'], '100000', json.dumps(q['p'])], capture_output=True, text=True, timeout=120)
            try:
                sm = json.loads(pr.stdout.strip().splitlines()[-1])
                if sm['first'] != q['from'] or sm['last'] != q['to'] or sm['n'] != q['n'] or abs(sm['fin'] - q['fin']) > 1e-9 * sm['fin'] or abs(sm['mdd'] - q['mdd']) > 1e-12:
                    fail('soxl-sma160', "검증용 자료 결과가 투자전략 시뮬레이터와 다름: 화면 %s · 시뮬레이터 %s" % ({k: q[k] for k in ('from', 'to', 'fin', 'mdd')}, sm))
            except Exception as e:
                fail('soxl-sma160', '시뮬레이터 엔진 대조 실패: %s %s' % (e, (pr.stderr or pr.stdout)[-200:]))
        page.click('#sx-def'); wait_new()
        if abs(page.evaluate("() => SXdebug.last().R.final") - fin0) > 1e-9 or page.evaluate("() => SXdebug.S().mode") != 'real':
            fail('soxl-sma160', "'기본값 (실전)' 단추 뒤 결과가 처음과 다름")
        page.wait_for_function("() => document.querySelectorAll('#sx-dbox .r7d-k').length >= 6", timeout=60000)
        bx = page.evaluate("""() => { const b = document.getElementById('sx-dbox'), t = b.innerText; return /undefined|NaN/.test(t) ? t.slice(0, 200) : t.indexOf('SOXL 그냥 보유') < 0 ? 'SOXL 그냥 보유 칸 없음'
            : t.indexOf('SOXL SMA 160 이 더 높았던 시작일') < 0 || t.indexOf('SMA 200 이') >= 0 ? '이름 칸 이상' : t.indexOf('⚠ 160일 · 살 때 +5% · RSI 75/60 · 버블 75%') < 0 || t.indexOf('RSI 90/80') >= 0 ? '경고 문구 이상' : ''; }""")
        if bx: fail('soxl-sma160', '시작일별 분포 상자에 이상한 값: %s' % bx)
        for w in (360, 768):
            page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(250)
            ov = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            if ov > 0: fail('soxl-sma160', '%dpx 에서 가로 넘침 %dpx' % (w, ov))
        page.set_viewport_size({'width': 1280, 'height': 900})
        ls = page.evaluate("() => [localStorage.getItem('s2-set'), JSON.parse(localStorage.getItem('sx-set') || 'null')]")
        if ls[0] != '{"v":4,"mode":"real","p":{"win":"150"}}' or not ls[1] or ls[1].get('v') != 5 or ls[1].get('pv') != 2 or ls[1]['p'].get('ul') != 'soxl' or ls[1].get('bot') != {'on': True, 'lv': '34,38,43,49,55,63', 'tr': '10', 'pe': '18'} or ls[1].get('bv') != 2:
            fail('soxl-sma160', '저장값이 TQQQ 화면과 섞임 (기대: s2-set 그대로 · sx-set 따로 · 판 5 · 기본값 판 2): %s' % ls)
        # 저장값: 이 화면에 없는 종목(TQQQ)·없는 자료 칸(xx)이 들어 있으면 기본값으로 (지금 판 2 저장값 — 손잡이는 그대로 씀)
        page.evaluate("() => localStorage.setItem('sx-set', JSON.stringify({ v: 4, pv: 2, mode: 'xx', p: { ul: 'tqqq', sig: 'qqq', bga: 'tqqq', out: 'sqqq', win: '180' } }))")
        page.goto(base + 'soxl-sma160/', wait_until='load'); wait_new()
        q = page.evaluate("() => { const S = SXdebug.S(); return [S.mode, S.p.ul, S.p.sig, S.p.bga, S.p.out, S.p.win, S.p.eb, S.pv, S.bot.on]; }")
        if q != ['real', 'soxl', 'qqq', 'soxl', 'spy', '180', '5', 2, True]:
            fail('soxl-sma160', '저장값 바로잡기 이상 (기대: real · soxl · qqq · soxl · spy · 180 · 빈 손잡이는 기본값 5 · 판 2): %s' % q)
        # 예전 판 저장값('SOXL SMA 200' 시절 — pv 없음 · SOXX 200일 기본값 그대로 또는 고친 값) → 손잡이는 모두 새 기본값 · 기간·원금·체결·수수료·세금은 그대로 · 다시 저장하면 판 2
        page.evaluate("""() => localStorage.setItem('sx-set', JSON.stringify({ v: 4, per: '5', from: '', to: '', cap: 50000, mode: 'real', lag: 1, fee: 0.1, tax: 'avg', itax: 'off',
            p: Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8', sig: 'soxx', ul: 'soxl', bga: 'soxl', win: '210' }) }))""")
        page.goto(base + 'soxl-sma160/', wait_until='load'); wait_new()
        q = page.evaluate("""() => { const S = SXdebug.S(), want = Object.assign({}, SMB.PRESET, """ + SX_C160 + """), st = JSON.parse(localStorage.getItem('sx-set') || 'null');
            return { p: JSON.stringify(S.p) === JSON.stringify(want), keep: [S.per, S.cap, S.mode, S.lag, S.fee, S.tax, S.itax], pv: S.pv, st: st && st.pv === 2 && st.p.sig === 'soxl' && st.p.win === '160', K: SXdebug.last().R.K.sig + SXdebug.last().R.K.win }; }""")
        if not q['p'] or q['keep'] != ['5', 50000, 'real', 1, 0.1, 'avg', 'off'] or q['pv'] != 2 or not q['st'] or q['K'] != 'soxl160':
            fail('soxl-sma160', "예전 판 저장값 옮기기 이상 (기대: 손잡이 = 'SOXL SMA 160' · 기간 5년·원금 50000·하루 늦게·0.1%%·이동평균·이자세 끔 그대로 · 판 2 로 저장): %s" % q)
        # 바닥 분할매수 기본값 판(bv 2 — 2026-12-01 단계 −34/−38/−43/−49/−55/−63%): 그 전 저장값 중 예전 기본 단계(37,40,44,49,55,63) 그대로였던 것만 한 번 새 기본 단계로 · 직접 바꾼 단계·비율·PER·끔은 그대로 · 다시 저장하면 bv 2
        for sv, want in ((("{ on: true, lv: '37,40,44,49,55,63', tr: '10', pe: '18' }", None), {'on': True, 'lv': '34,38,43,49,55,63', 'tr': '10', 'pe': '18'}),
                         (("{ on: false, lv: '37,40,44,49,55,63', tr: '12', pe: '20' }", None), {'on': False, 'lv': '34,38,43,49,55,63', 'tr': '12', 'pe': '20'}),
                         (("{ on: true, lv: '30,35', tr: '10', pe: '18' }", None), {'on': True, 'lv': '30,35', 'tr': '10', 'pe': '18'}),
                         (("{ on: true, lv: '37,40,44,49,55,63', tr: '10', pe: '18' }", 2), {'on': True, 'lv': '37,40,44,49,55,63', 'tr': '10', 'pe': '18'})):
            page.evaluate("() => localStorage.setItem('sx-set', JSON.stringify(Object.assign({ v: 4, pv: 2, mode: 'real', bot: %s }, %s)))" % (sv[0], '{ bv: %d }' % sv[1] if sv[1] else '{}'))
            page.goto(base + 'soxl-sma160/', wait_until='load'); wait_new()
            q = page.evaluate("() => { const st = JSON.parse(localStorage.getItem('sx-set') || 'null'); return [SXdebug.S().bot, SXdebug.S().bv, document.getElementById('sx-bot-lv').value]; }")
            if q[0] != want or q[1] != 2 or q[2] != want['lv']:
                fail('soxl-sma160', '바닥 분할매수 예전 저장값 옮기기 이상 (저장 %s · 기대 %s): %s' % (sv, want, q))
        page.evaluate("() => { ['sx-set', 'sx-scale', 'sx-open', 's2-set'].forEach(k => localStorage.removeItem(k)); }")
    except Exception as e:
        fail('soxl-sma160', 'SOXL SMA 160 백테스트 검사 실패: %s' % str(e)[:200])

# 'SPXL SMA 200' 손잡이 (사용자 결정 2026-12-05 — 자동매매 셋째 전략 후보 L1 · 화면 SPCFG.def · 시뮬레이터 라이브러리 #47 과 같음) — 검사에 따로 적어 원본과 대조
SP_C200 = "{ sig: 'qqq', win: '200', ul: 'spxl', eb: '1.4', xb: '10', cb: '10', cs: '10', settle: '5', ohw: '19', oh: '70', coolw: '5', cool: '80', out: 'cash', cr: '0', din: '15', dout: '30', bga: 'qqq', bgw: '300', bg: '30' }"
SP_INDEP_JS = S2_INDEP_JS.replace('S2debug', 'SPdebug').replace('#s2-kv', '#sp-kv')
assert 'SMB.run(D, SPdebug.S().p, o)' in SP_INDEP_JS and '#sp-kv' in SP_INDEP_JS


def spxl200_check(page, base, fail, local):
    """/spxl-sma200/ 관리자 'SPXL SMA 200 백테스트' (2026-12-05 사용자 요청 — 자동매매 셋째 전략 후보 L1 · 'TQQQ SMA 200'·'SOXL SMA 160'과 같은 화면 코드(S2PAGE · SPCFG))
    · 처음 기본값 = 'SPXL SMA 200'(SP_C200 · 시뮬레이터 라이브러리 #47 과 같은 손잡이): 신호 QQQ 200일 · +1.4% · −10% · 확인 10/10 · 결제 5 · RSI(19) 70 · RSI(5) 80 · 시장 밖 현금 · 0% · 나눠 사기 15/30 · 버블 QQQ 300일 +30% · 0.1% · 선입선출 · 이자세
    · 종목 칸(신호 QQQ·SPY·QLD·SPXL · 사는 종목 SPXL·SSO · 시장 밖 현금·SPY·QQQ·SSO · 버블 QQQ·SPY·SPXL) · 자료 칸 실전·상장 전 포함·시뮬레이터 검증용(로컬: Node 시뮬레이터 엔진과 대조)
    · 첫 시작 가능일 2008-11-05(SPXL 상장 첫날) = 설명서 · 첫 매수 2009-06-23 = 설명서 · 화면 9칸 = 따로 돌린 엔진 · 그래프·표·CSV · 조건 바꿔 다시 계산 · 하루 늦게 · 상장 전 포함(배포: 재현으로 1990년 전 시작)
    · 기본값 단추 · 분포(이름 · 경고 문구) · 넘침 · 저장 키 sp-set 따로(TQQQ s2-set · SOXL sx-set 을 건드리지 않음) · 판 1(pv) — 판이 다른 저장 손잡이는 새 기본값으로 · 바닥 분할매수 묶음 없음
    (엔진 SPXL 자료 독립 검산·실전=시뮬 날짜·라이브러리 프리셋 = 화면 기본값·설명서 숫자는 tests/sma200_test.cjs ⑨)"""
    page.set_viewport_size({'width': 1280, 'height': 900})
    page.goto(base + 'robots.txt')   # 처음 여는 화면처럼: 이 화면 저장값을 비우고 TQQQ·SOXL 화면 저장값을 하나씩 넣어 둠 → 끝에서 그대로인지 봄
    page.evaluate("() => { ['sp-set', 'sp-scale', 'sp-open'].forEach(k => localStorage.removeItem(k)); localStorage.setItem('s2-set', '{\"v\":4,\"mode\":\"real\",\"p\":{\"win\":\"150\"}}'); localStorage.setItem('sx-set', '{\"v\":5,\"pv\":2,\"mode\":\"real\",\"p\":{\"win\":\"170\"}}'); }")
    page.goto(base + 'spxl-sma200/', wait_until='load')
    ready = "() => window.SPdebug && SPdebug.last() && SPdebug.last() !== window.__spp && document.querySelector('#sp-kv')"
    def wait_new(ms=60000):
        page.wait_for_function(ready, timeout=ms); page.evaluate("() => { window.__spp = SPdebug.last(); }"); page.wait_for_timeout(100)
    try:
        wait_new()
    except Exception:
        fail('spxl-sma200', 'SPXL SMA 200 백테스트 결과가 나오지 않음 (60초)'); return
    try:
        d = page.evaluate("""() => { const S = SPdebug.S(), ui = {}, L = SPdebug.last(); document.querySelectorAll('#sp-root select[data-k]').forEach(e => ui[e.dataset.k] = e.value);
            const pre = Object.assign({}, SMB.PRESET, """ + SP_C200 + """); delete pre.cost;
            const op = k => [...document.querySelectorAll('#sp-k-' + k + ' option')].map(o => o.value + (o.disabled ? '!' : '')).join();
            return { ok: JSON.stringify(Object.keys(ui).sort().map(k => [k, ui[k]])) === JSON.stringify(Object.keys(pre).sort().map(k => [k, pre[k]])),
                     v: [document.getElementById('sp-cap').value, document.getElementById('sp-mode').value, document.getElementById('sp-fee').value, document.getElementById('sp-tax').value, document.getElementById('sp-itax').value,
                         [...document.querySelectorAll('#sp-per button.on')].map(b => b.dataset.p).join()],
                     tk: [op('sig'), op('ul'), op('out'), op('bga')], fv: L.D.d[L.fv], from: L.D.d[L.from], K: [L.R.K.sig, L.R.K.ul, L.R.K.bga, L.R.K.out, L.R.K.win, L.R.K.bgw],
                     buy0: L.R.periods.length ? L.D.d[L.R.periods[0].from] : null,
                     title: document.querySelector('#sp-set h3').innerText, other: !!document.getElementById('s2-root') || !!document.getElementById('sx-root'), pv: S.pv, bot: !!S.bot }; }""")
        if not d['ok'] or d['v'] != ['100000', 'real', '0.1', 'fifo', 'on', 'all'] or d['K'] != ['qqq', 'spxl', 'qqq', 'cash', 200, 300] or d['fv'] != '2008-11-05' or d['from'] != '2008-11-05' or \
                d['buy0'] != '2009-06-23' or not d['title'].startswith('SPXL SMA 200 백테스트') or d['other'] or d['pv'] != 1 or d['bot']:
            fail('spxl-sma200', "처음 기본값 이상 (기대: 'SPXL SMA 200' 손잡이 · 신호·버블 QQQ · 사는 종목 SPXL · 시장 밖 현금 · 첫날 2008-11-05 · 첫 매수 2009-06-23 · 판 1 · 바닥 분할매수 없음): %s" % d)
        if d['tk'] != ['qqq,spy,qld,spxl', 'spxl,sso', 'cash,spy,qqq,sso', 'qqq,spy,spxl']:
            fail('spxl-sma200', '종목 칸 선택지 이상 (기대: 신호 QQQ·SPY·QLD·SPXL · 사는 종목 SPXL·SSO · 시장 밖 현금·SPY·QQQ·SSO · 버블 QQQ·SPY·SPXL): %s' % d['tk'])
        u = page.evaluate("""() => ({ secs: [...document.querySelectorAll('#sp-set details.s2-sec')].map(x => x.dataset.sec + (x.open ? '+' : '')).join(),
            btn: [...document.querySelectorAll('#sp-set .s2-btn')].map(x => x.innerText).join('|'), modes: [...document.querySelectorAll('#sp-mode option')].map(o => o.value).join() })""")
        if u != {'secs': 'sig,rsi,out,ease,bub,cost', 'btn': '계산|기본값 (실전)', 'modes': 'real,pre,sim'}:
            fail('spxl-sma200', '설정 묶음·단추·자료 칸 이상 (기대: 접힌 묶음 6개 · 계산|기본값 (실전) · real,pre,sim): %s' % u)
        g = page.evaluate("() => { const e = document.getElementById('g-spxl200'); if (!e) return null; const r = e.getBoundingClientRect(), x = document.getElementById('sp-root').getBoundingClientRect(); return { t: e.textContent.replace(/\\s+/g, ' '), below: r.top >= x.bottom - 1, vis: r.height > 200 }; }")   # 접힌 질문 답까지
        need = ['SPXL SMA 200 백테스트 규칙 설명서', '$100,000', '2008년 11월 5일', '2009년 6월 23일에 처음 사요', 'QQQ 200일 이동평균', '19일 RSI 70 이상', '5일 RSI 80 미만', '현금 · 현금 이자 연 0%', 'SPXL을 살 때 15거래일',
                '1/15, 1/14, 1/13', 'QQQ 300일 이동평균보다 30% 이상', '수수료 0.1%', '종가 × 1.001', '5월 1일', '250만 원', '살 때 완충 1.4%', '팔 때 완충 10%', '10% 넘게', '10거래일 이어진 날', '거래 뒤 5거래일 대기',
                "투자전략 시뮬레이터 'SPXL SMA 200'과 같음", 'SSO(S&P 500 2배) × 1.5배', '나스닥100 지수']
        if not g or not g['below'] or not g['vis'] or [w for w in need if w not in g['t']] or 'TQQQ를 살 때' in g['t'] or 'SOXL을 살 때' in g['t'] or '1.0025' in g['t']:
            fail('spxl-sma200', '규칙 설명서가 없거나 화면 아래가 아니거나 기본 설정 값이 빠짐: %s' % (g and {'below': g['below'], 'vis': g['vis'], 'miss': [w for w in need if w not in g['t']]}))
        page.click('#sp-set [data-secall="1"]'); page.wait_for_timeout(100)
        page.wait_for_function("() => window.Chart && Chart.getChart('sp-c')", timeout=30000)
        z = page.evaluate("() => { const c = Chart.getChart('sp-c'); return !!(window.ChartZoom && c.options.plugins.zoom && c.options.plugins.zoom.zoom.wheel.enabled && c.options.plugins.zoom.pan.enabled); }")
        if not z: fail('spxl-sma200', '그래프 휠 확대(chartjs-plugin-zoom)가 켜지지 않음')
        r = page.evaluate(SP_INDEP_JS, ['real', 0.1, 'fifo', True, 0])
        if r['diff'] or not r['same'] or not r['cnt']:
            fail('spxl-sma200', '실전 기본 결과가 따로 돌린 엔진과 다름: %s' % {k: r[k] for k in ('diff', 'same', 'cnt', 'from', 'to')})
        fin0 = r['fin']
        c = page.evaluate("""() => { const ch = Chart.getChart('sp-c'), R = SPdebug.last().R, ds = ch && ch.data.datasets.map(x => x.label); return ch ? [ch.data.labels.length === R.eq.length, ch.data.datasets[4].data.filter(v => v != null).length === R.rows.filter(r => r.b.length).length,
            ch.data.datasets[5].data.filter(v => v != null).length === R.nSell, ds[0] === 'QQQ 종가' && ds[1] === '200일 평균' && ds[3] === 'SPXL 그냥 보유'] : null; }""")
        if not c or not all(c): fail('spxl-sma200', '그래프 점 수·매수·매도 표시·이름이 엔진과 다름: %s' % c)
        t = page.evaluate("""() => { const L = SPdebug.last(), R = L.R, D = L.D, usd = x => (x < 0 ? '−$' : '$') + Math.abs(x).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
            const out = {}; let tr = [...document.querySelectorAll('#sp-tb tbody tr')];
            out.year = tr.length === new Set(R.rows.map(r => D.d[r.i].slice(0, 4))).size && tr[tr.length - 1].children[1].innerText === usd(R.final);
            document.querySelector('#sp-tab button[data-v=per]').click(); tr = [...document.querySelectorAll('#sp-tb tbody tr')]; out.per = tr.length === R.periods.length;
            let pl = 0; R.periods.forEach(p => { pl += (p.open ? p.net + p.val : p.net) - p.spend; }); out.perSum = Math.abs(R.final - R.cap - (pl + R.divs + R.intr - R.taxPaid)) < 1e-6 * R.final;
            out.names = tr.length > 0 && tr.every(x => x.children[1].innerText === 'SPXL');
            document.querySelector('#sp-tab button[data-v=day]').click(); tr = [...document.querySelectorAll('#sp-day tbody tr')]; out.day1 = tr.length === Math.min(50, R.rows.length) && tr[0].children[0].innerText === D.d[R.rows[0].i];
            out.head = [...document.querySelectorAll('#sp-day thead th')].map(x => x.innerText).indexOf('QQQ 종가') >= 0;
            const nx = document.querySelector('#sp-tb .s2-pager .dv-pg[data-pg="2"]'); if (nx) { nx.click(); out.day2 = document.querySelector('#sp-day tbody tr').children[0].innerText === D.d[R.rows[50].i]; }
            const lp = Math.ceil(R.rows.length / 50), lb = document.querySelector('#sp-tb .s2-pager .dv-pg[data-pg="' + lp + '"]'); if (lb) lb.click();
            tr = [...document.querySelectorAll('#sp-day tbody tr')]; out.dayEnd = tr[tr.length - 1].children[0].innerText === D.d[L.to] && tr[tr.length - 1].children[12].innerText === usd(R.final);
            out.bad = [...document.querySelectorAll('#sp-root td, #sp-kv b')].map(e => e.innerText).filter(x => /undefined|NaN|Infinity/.test(x)).slice(0, 3);
            document.querySelector('#sp-tab button[data-v=year]').click(); return out; }""")
        if not all(t[k] for k in ('year', 'per', 'perSum', 'names', 'day1', 'head', 'dayEnd')) or t.get('day2') is False or t['bad']:
            fail('spxl-sma200', '표(연도별·보유 구간별·일자별) 이상: %s' % t)
        with page.expect_download(timeout=15000) as dl:
            page.click('#sp-csv')
        raw = open(dl.value.path(), 'rb').read().decode('utf-8')
        lines = raw.lstrip('﻿').split('\r\n')
        cv = page.evaluate("() => { const L = SPdebug.last(); return [L.R.rows.length, L.R.final.toFixed(2), L.D.d[L.from], L.D.d[L.to]]; }")
        if not raw.startswith('﻿') or len(lines) != cv[0] + 1 or not lines[-1].endswith(',' + cv[1]) or re.search(r'undefined|NaN', raw) or \
                dl.value.suggested_filename != 'spxl-sma200-backtest-%s_%s.csv' % (cv[2], cv[3]) or 'QQQ 종가' not in lines[0]:
            fail('spxl-sma200', 'CSV 이상: %d줄(기대 %d) · 이름 %s · 끝 %s' % (len(lines), cv[0] + 1, dl.value.suggested_filename, lines[-1][-30:]))
        page.select_option('#sp-k-win', '180'); page.select_option('#sp-k-out', 'spy'); page.select_option('#sp-k-cs', '5')
        page.select_option('#sp-tax', 'avg'); page.select_option('#sp-itax', 'off'); page.fill('#sp-fee', '')
        page.click('#sp-run'); wait_new()
        r = page.evaluate(SP_INDEP_JS, ['real', 0.1, 'avg', False, 0])
        q = page.evaluate("() => [document.getElementById('sp-fee').value, SPdebug.S().p.win, SPdebug.S().p.out, SPdebug.last().R.K.out, SPdebug.last().R.K.ul, SPdebug.last().R.K.cs]")
        if r['diff'] or not r['same'] or q != ['0.1', '180', 'spy', 'spy', 'spxl', 5]:
            fail('spxl-sma200', '조건을 바꾼 결과가 엔진과 다름: %s · %s' % ({k: r[k] for k in ('diff', 'same')}, q))
        fv0 = page.evaluate("() => SPdebug.last().fv")
        page.select_option('#sp-lag', '1'); wait_new()
        r = page.evaluate(SP_INDEP_JS, ['real', 0.1, 'avg', False, 1])
        q = page.evaluate("() => [SPdebug.S().lag, SPdebug.last().o.lag, SPdebug.last().fv]")
        if r['diff'] or not r['same'] or q[0] != 1 or q[1] != 1 or q[2] != fv0 + 1:
            fail('spxl-sma200', "'하루 늦게' 결과가 엔진(lag 1)과 다르거나 시작 가능일이 하루 뒤가 아님: %s · %s" % ({k: r[k] for k in ('diff', 'same')}, q))
        page.select_option('#sp-lag', '0'); wait_new()
        page.click('#sp-def'); wait_new()
        page.select_option('#sp-mode', 'pre'); wait_new(180000)
        q = page.evaluate("""() => { const L = SPdebug.last(), S = SPdebug.S(); return { mode: S.mode, fee: S.fee, tax: S.tax, itax: S.itax, lag: S.lag,
            same: JSON.stringify(S.p) === JSON.stringify(Object.assign({}, SMB.PRESET, """ + SP_C200 + """)), from: L.D.d[L.from], noPre: L.D.noPre,
            spxl: L.D.lst && L.D.lst.spxl != null ? L.D.d[L.D.lst.spxl] : null, qqq: L.D.lst && L.D.lst.qqq != null ? L.D.d[L.D.lst.qqq] : null }; }""")
        if q['mode'] != 'pre' or q['fee'] != 0.1 or q['tax'] != 'fifo' or q['itax'] != 'on' or q['lag'] != 0 or not q['same'] or \
                (not local and (q['noPre'] or q['from'] >= '1990-01-01' or q['spxl'] != '2008-11-05' or q['qqq'] != '1999-03-10')):
            fail('spxl-sma200', "자료 칸 '상장 전 포함' 이상 (기대: 기본값과 같은 조건 · 상장 전 재현으로 1990년 전 시작 · SPXL 상장 2008-11-05 · QQQ 상장 1999-03-10): %s" % q)
        page.click('#sp-def'); wait_new()
        # 검증용 자료(투자전략 시뮬레이터 자료) + 수수료 0.02% · 세금 없음 = 투자전략 시뮬레이터 SMA(같은 손잡이 = 라이브러리 'SPXL SMA 200')
        page.select_option('#sp-mode', 'sim'); wait_new()
        page.fill('#sp-fee', '0.02'); page.select_option('#sp-tax', 'none'); page.select_option('#sp-itax', 'off'); page.click('#sp-run'); wait_new()
        q = page.evaluate("""() => { const L = SPdebug.last(), S = SPdebug.S(); return { from: L.D.d[L.from], to: L.D.d[L.to], fin: L.R.final, mdd: L.st.mdd, n: L.R.eq.length, p: S.p, ul: L.R.K.ul,
            ui: [S.mode, S.fee, S.tax, S.itax], fv: L.D.d[L.fv] }; }""")
        if q['ui'] != ['sim', 0.02, 'none', 'off'] or q['ul'] != 'spxl' or q['from'] != q['fv'] or q['from'] >= '1990-01-01':
            fail('spxl-sma200', "검증용 자료 설정 이상 (기대: 시뮬 방식 · 0.02%% · 세금 미포함 · SPXL · 시뮬레이터 자료 첫 시작 가능일부터(상장 전 재현 포함 — 1990년 전)): %s" % {k: q[k] for k in ('ui', 'ul', 'from', 'fv')})
        if local and shutil.which('node'):
            pr = subprocess.run(['node', '-e', S2_SIM_JS, os.path.join(ROOT, 'scripts', 'stratsim_fit.cjs'), q['from'], q['to'], '100000', json.dumps(q['p'])], capture_output=True, text=True, timeout=120)
            try:
                sm = json.loads(pr.stdout.strip().splitlines()[-1])
                if sm['first'] != q['from'] or sm['last'] != q['to'] or sm['n'] != q['n'] or abs(sm['fin'] - q['fin']) > 1e-9 * sm['fin'] or abs(sm['mdd'] - q['mdd']) > 1e-12:
                    fail('spxl-sma200', "검증용 자료 결과가 투자전략 시뮬레이터와 다름: 화면 %s · 시뮬레이터 %s" % ({k: q[k] for k in ('from', 'to', 'fin', 'mdd')}, sm))
            except Exception as e:
                fail('spxl-sma200', '시뮬레이터 엔진 대조 실패: %s %s' % (e, (pr.stderr or pr.stdout)[-200:]))
        page.click('#sp-def'); wait_new()
        if abs(page.evaluate("() => SPdebug.last().R.final") - fin0) > 1e-9 or page.evaluate("() => SPdebug.S().mode") != 'real':
            fail('spxl-sma200', "'기본값 (실전)' 단추 뒤 결과가 처음과 다름")
        page.wait_for_function("() => document.querySelectorAll('#sp-dbox .r7d-k').length >= 6", timeout=60000)
        bx = page.evaluate("""() => { const b = document.getElementById('sp-dbox'), t = b.innerText; return /undefined|NaN/.test(t) ? t.slice(0, 200) : t.indexOf('SPXL 그냥 보유') < 0 ? 'SPXL 그냥 보유 칸 없음'
            : t.indexOf('SPXL SMA 200 이 더 높았던 시작일') < 0 || t.indexOf('SOXL SMA 160 이') >= 0 ? '이름 칸 이상' : t.indexOf('⚠ 200일 · 살 때 +1.4% · 팔 때 −10%') < 0 || t.indexOf('RSI 90/80') >= 0 ? '경고 문구 이상' : ''; }""")
        if bx: fail('spxl-sma200', '시작일별 분포 상자에 이상한 값: %s' % bx)
        for w in (360, 768):
            page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(250)
            ov = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            if ov > 0: fail('spxl-sma200', '%dpx 에서 가로 넘침 %dpx' % (w, ov))
        page.set_viewport_size({'width': 1280, 'height': 900})
        ls = page.evaluate("() => [localStorage.getItem('s2-set'), localStorage.getItem('sx-set'), JSON.parse(localStorage.getItem('sp-set') || 'null')]")
        if ls[0] != '{"v":4,"mode":"real","p":{"win":"150"}}' or ls[1] != '{"v":5,"pv":2,"mode":"real","p":{"win":"170"}}' or not ls[2] or ls[2].get('v') != 5 or ls[2].get('pv') != 1 or ls[2]['p'].get('ul') != 'spxl' or 'bot' in ls[2]:
            fail('spxl-sma200', '저장값이 TQQQ·SOXL 화면과 섞임 (기대: s2-set · sx-set 그대로 · sp-set 따로 · 판 5 · 기본값 판 1 · 바닥 분할매수 없음): %s' % ls)
        # 저장값: 이 화면에 없는 종목(TQQQ·SOXL·SQQQ)·없는 자료 칸(xx)이 들어 있으면 기본값으로 (지금 판 1 저장값 — 손잡이는 그대로 씀)
        page.evaluate("() => localStorage.setItem('sp-set', JSON.stringify({ v: 5, pv: 1, mode: 'xx', p: { ul: 'tqqq', sig: 'soxl', bga: 'tqqq', out: 'sqqq', win: '180' } }))")
        page.goto(base + 'spxl-sma200/', wait_until='load'); wait_new()
        q = page.evaluate("() => { const S = SPdebug.S(); return [S.mode, S.p.ul, S.p.sig, S.p.bga, S.p.out, S.p.win, S.p.eb, S.pv]; }")
        if q != ['real', 'spxl', 'qqq', 'qqq', 'cash', '180', '1.4', 1]:
            fail('spxl-sma200', '저장값 바로잡기 이상 (기대: real · spxl · qqq · qqq · cash · 180 · 빈 손잡이는 기본값 1.4 · 판 1): %s' % q)
        # 판이 다른 저장값(pv 없음) → 손잡이는 모두 기본값 · 기간·원금·체결·수수료·세금은 그대로 · 다시 저장하면 판 1
        page.evaluate("""() => localStorage.setItem('sp-set', JSON.stringify({ v: 5, per: '5', from: '', to: '', cap: 50000, mode: 'real', lag: 1, fee: 0.25, tax: 'avg', itax: 'off',
            p: Object.assign({}, SMB.PRESET, """ + SP_C200 + """, { win: '210', eb: '3' }) }))""")
        page.goto(base + 'spxl-sma200/', wait_until='load'); wait_new()
        q = page.evaluate("""() => { const S = SPdebug.S(), want = Object.assign({}, SMB.PRESET, """ + SP_C200 + """), st = JSON.parse(localStorage.getItem('sp-set') || 'null');
            return { p: JSON.stringify(S.p) === JSON.stringify(want), keep: [S.per, S.cap, S.mode, S.lag, S.fee, S.tax, S.itax], pv: S.pv, st: st && st.pv === 1 && st.p.win === '200' && st.p.eb === '1.4', K: SPdebug.last().R.K.sig + SPdebug.last().R.K.win }; }""")
        if not q['p'] or q['keep'] != ['5', 50000, 'real', 1, 0.25, 'avg', 'off'] or q['pv'] != 1 or not q['st'] or q['K'] != 'qqq200':
            fail('spxl-sma200', "판이 다른 저장값 옮기기 이상 (기대: 손잡이 = 'SPXL SMA 200' · 기간 5년·원금 50000·하루 늦게·0.25%%·이동평균·이자세 끔 그대로 · 판 1 로 저장): %s" % q)
        page.evaluate("() => { ['sp-set', 'sp-scale', 'sp-open', 's2-set', 'sx-set'].forEach(k => localStorage.removeItem(k)); }")
    except Exception as e:
        fail('spxl-sma200', 'SPXL SMA 200 백테스트 검사 실패: %s' % str(e)[:200])

SMA3_NODE_JS = r"""/* 3종 SMA 백테스트를 화면과 따로 — 원본 src/index.html 의 SMB·SMBB·SMB3·화면 설정 + data/ 파일로 계좌를 직접 꾸려 계산 (화면의 자료 조립·비율·IVV·바닥 분할매수 대조) */
const fs = require('fs'), path = require('path'), [ROOT, d0, d1, wj, oj] = process.argv.slice(1), W = JSON.parse(wj), OP = JSON.parse(oj);
const src = fs.readFileSync(path.join(ROOT, 'src', 'index.html'), 'utf8'), cut = (a, b) => { const i = src.indexOf(a), j = src.indexOf(b, i); return src.slice(i, j); };
const SMB = new Function(cut('var SMB = (function', "if (typeof module !== 'undefined') module.exports = SMB;") + '\nreturn SMB;')();
const SMBB = new Function('SMB', cut('var SMBB = (function', "if (typeof module !== 'undefined') module.exports = SMBB;") + '\nreturn SMBB;')(SMB);
const SMB3 = new Function('SMB', 'SMBB', cut('var SMB3 = (function', "if (typeof module !== 'undefined') module.exports = SMB3;") + '\nreturn SMB3;')(SMB, SMBB);
const mA = src.indexOf('window.MBT = (function () {'), endM = "okOpen: okOpen, withOpen: withOpen, preOpen: preOpen, OPX: OPX };\n})();", mB = src.indexOf(endM, mA);
const win = { mdLoad: n => Promise.resolve(JSON.parse(fs.readFileSync(path.join(ROOT, 'data', n), 'utf8'))) };
new Function('window', src.slice(mA, mB + endM.length))(win);
const MBT = win.MBT, cfg = nm => { const i = src.indexOf('var ' + nm + ' = '); return new Function('T7', 'only7', 'SMB', 'return ' + src.slice(i + nm.length + 7, src.indexOf('};', i) + 1))(null, () => [], SMB); };
(async () => {
  const J = await win.mdLoad('etfcagr.json'), Fx = await MBT.fxData(), SX = cfg('SXCFG'), SP = cfg('SPCFG');
  const base = def => Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8' }, def);
  const PR = SMBB.peRows(await win.mdLoad('semis/sox_fwd_ref.json'), await win.mdLoad('semis/soxq_pe.json'));
  const ST = [{ p: base({}), src: {} }, { p: base(SX.def), src: SX.src, bot: OP.bot ? SX.bot : null }, { p: base(SP.def), src: {} }];
  const tw = W.reduce((a, b) => a + b, 0), act = W.map((x, i) => x > 0 ? i : -1).filter(i => i >= 0), last = act[act.length - 1]; let left = OP.cap;
  const A = ST.map((s, i) => {
    if (!(W[i] > 0)) return null;
    let u = SMB.used(SMB.knobs(s.p)); if (s.bot && u.indexOf('soxx') < 0) u = u.concat(['soxx']);
    const Y = {}; u.forEach(k => { Y[k] = MBT.fromCagr(J.series[(s.src[k] || k).toUpperCase()]); });
    const D = SMB.fromSeries(Y), fx = MBT.fxFor(D.d, Fx), c = i === last ? left : OP.cap * W[i] / tw; if (i !== last) left -= c;
    const bo = s.bot ? { lv: s.bot.lv.split(',').map(x => -Math.abs(+x) / 100), tr: +s.bot.tr / 100, cap: +s.bot.pe, dd: SMBB.ddArr(D, 'soxx', 252), pe: SMBB.peArr(D, PR.rows, 10) } : null;
    return { D, p: s.p, cap: c, from: D.d.indexOf(d0), to: D.d.indexOf(d1), fx: OP.tax ? fx : null, kr: OP.tax ? SMB.krTab(D.d, Fx.d, Fx.v) : null, bot: bo, fv: D.d[SMB.firstValid(D, s.p, OP.lag)] };   /* kr = 국내 결제일 기준(2026-12-07) */
  });
  const C = SMB3.run(A, { mode: 'real', lag: OP.lag, fee: OP.fee / 100, sec: 0.0000206, divTax: 0.15, intTax: OP.itax ? 0.154 : 0, tax: OP.tax || null, joint: OP.joint }), st = SMB.stats(C);
  console.log(JSON.stringify({ fin: C.final, mdd: st.mdd, liq: C.liq, due: C.taxDue, paid: C.taxPaid, it: C.it, acc: C.acc.map(R => R.final), caps: C.act.map(a => a.cap), n: C.n,
    start: A.filter(Boolean).map(a => a.fv).sort().pop(), sep: C.sepC ? C.sepC.final : null }));
})();"""


def sma3_check(page, base, fail, local):
    """/sma3-backtest/ 관리자 '3종 SMA 백테스트' (2026-12-06 사용자 요청 — TQQQ SMA 200 · SOXL SMA 160 · SPXL SMA 200 을 비율대로 나눠 각자 굴린 합 · 양도세 합산 신고)
    · 처음 기본값: 비율 1 : 1 : 1 · 전체 · $100,000 · 실전 · 같은 날 · 0.1% · 선입선출 · 합산 · 이자세 · SOXL 바닥 분할매수 켬 · 첫날 2011-03-07(세 전략 중 가장 늦은 첫 시작 가능일)
    · 로컬: 화면 결과 = 원본 엔진·자료로 Node 에서 따로 꾸려 계산한 값(합계 평가금·MDD·끝날 전부 팔면·아직 안 낸 양도세·낸 양도세·계좌별 최종·원금 나눔·되풀이 횟수) — 기본 · 비율 2:0:1 · 따로 신고 · 바닥 분할매수 끔 · 하루 늦게
    · 칸·표(전략별 · 연도별 · 양도세)·상관·그래프(합계 + 계좌)·CSV · 기간 단추 · 틀린 비율 → 1:1:1 · 기본값 단추 · 저장값(s3-set) · 상장 전 포함(배포: 2011년 전 시작) · 설명서 · 넘침
    (엔진 연결부·합산 신고 몫·고정점·끝날 합산 값·설명서 숫자는 tests/sma200_test.cjs ⑩)"""
    page.set_viewport_size({'width': 1280, 'height': 900})
    page.goto(base + 'robots.txt'); page.evaluate("() => { ['s3-set', 's3-scale', 's3-open'].forEach(k => localStorage.removeItem(k)); }")
    page.goto(base + 'sma3-backtest/', wait_until='load')
    # 새 결과 = 마지막으로 시작한 계산이 끝남(계산을 시작하면 '자료를 받는 중…' → 끝나면 바뀜 · 앞선 계산 결과를 읽지 않게)
    ready = "() => window.S3debug && S3debug.last() && S3debug.last() !== window.__s3p && document.querySelector('#s3-kv') && document.getElementById('s3-msg').textContent !== '자료를 받는 중…'"
    def sel(i, v, ms=90000):   # 고르기 칸(접힌 묶음 안에 있어도) 값 바꾸고 change → 계산
        page.evaluate("([i, v]) => { const e = document.getElementById(i); e.value = v; e.dispatchEvent(new Event('change', { bubbles: true })); }", [i, v]); wait_new(ms)
    def setw(w):   # 비율 3칸을 이벤트 없이 한꺼번에 바꾸고 '계산' (칸마다 계산이 따로 돌지 않게)
        page.evaluate("(w) => w.forEach((x, i) => { document.getElementById('s3-w' + i).value = x; })", w); page.click('#s3-run'); wait_new()
    def wait_new(ms=90000):
        page.wait_for_function(ready, timeout=ms); page.evaluate("() => { window.__s3p = S3debug.last(); }"); page.wait_for_timeout(100)
    try:
        wait_new()
    except Exception:
        fail('sma3-backtest', '3종 SMA 백테스트 결과가 나오지 않음 (90초)'); return
    def node(w, op):
        L = page.evaluate("() => { const L = S3debug.last(); return [L.dates[0], L.dates[L.dates.length - 1]]; }")
        pr = subprocess.run(['node', '-e', SMA3_NODE_JS, ROOT, L[0], L[1], json.dumps(w), json.dumps(op)], capture_output=True, text=True, timeout=180)
        return json.loads(pr.stdout.strip().splitlines()[-1]) if pr.returncode == 0 and pr.stdout.strip() else {'err': (pr.stderr or '')[-300:]}
    def page_res():
        return page.evaluate("""() => { const L = S3debug.last(), C = L.C; return { fin: C.final, mdd: L.st.mdd, liq: C.liq, due: C.taxDue, paid: C.taxPaid, it: C.it, acc: C.acc.map(R => R.final), caps: C.act.map(a => a.cap), n: C.n,
            start: L.dates[0], sep: C.sepC ? C.sepC.final : null }; }""")
    def same(a, b):
        if 'err' in b: return False
        num = lambda x, y: (x is None and y is None) or (x is not None and y is not None and abs(x - y) <= 1e-9 * max(1, abs(y)))
        return all(num(a[k], b[k]) for k in ('fin', 'mdd', 'liq', 'due', 'paid', 'sep')) and a['it'] == b['it'] and a['n'] == b['n'] and a['start'] == b['start'] and \
            len(a['acc']) == len(b['acc']) and all(num(x, y) for x, y in zip(a['acc'], b['acc'])) and all(num(x, y) for x, y in zip(a['caps'], b['caps']))
    try:
        d = page.evaluate("""() => { const S = S3debug.S(), L = S3debug.last(), v = id => document.getElementById(id).value;
            return { S: [S.w.join(), S.per, S.cap, S.mode, S.lag, S.fee, S.tax, S.joint, S.itax, S.bot, S.v], ui: [v('s3-w0'), v('s3-w1'), v('s3-w2'), v('s3-cap'), v('s3-mode'), v('s3-lag'), v('s3-fee'), v('s3-tax'), v('s3-joint'), v('s3-itax'), v('s3-bot')],
                     pc: [0, 1, 2].map(i => document.getElementById('s3-wp' + i).innerText).join(), from: L.dates[0], per: [...document.querySelectorAll('#s3-per button.on')].map(b => b.dataset.p).join(),
                     secs: [...document.querySelectorAll('#s3-set details.s2-sec')].map(x => x.dataset.sec).join(), btn: [...document.querySelectorAll('#s3-set .s2-btn')].map(x => x.innerText).join('|'),
                     title: document.querySelector('#s3-set h3').innerText, bot: !!L.A[1].bot, src: S3debug.ST[1].src.spy, other: !!document.getElementById('s2-root') || !!document.getElementById('sx-root') || !!document.getElementById('sp-root'),
                     p: S3debug.ST.map(s => JSON.stringify(s.p)), want: [S2CFG, SXCFG, SPCFG].map(C => JSON.stringify(Object.assign({}, SMB.PRESET, { out: 'spy', cr: '0', din: '5', dout: '5', xb: '0.8' }, C.def))) }; }""")
        if d['S'] != ['1,1,1', 'all', 100000, 'real', 0, 0.1, 'fifo', 'on', 'on', 'on', 1] or d['ui'] != ['1', '1', '1', '100000', 'real', '0', '0.1', 'fifo', 'on', 'on', 'on'] or d['pc'] != '33.3%,33.3%,33.3%' or \
                d['from'] != '2011-03-07' or d['per'] != 'all' or d['secs'] != 'rule,bot,cost' or d['btn'] != '1 : 1 : 1|계산|기본값 (실전)' or not d['title'].startswith('3종 SMA 백테스트') or not d['bot'] or d['src'] != 'IVV' or d['other'] or d['p'] != d['want']:
            fail('sma3-backtest', '처음 기본값 이상 (기대: 1:1:1 · 전체 · $100,000 · 실전 · 0.1% · 선입선출 · 합산 · 이자세 · 바닥 분할매수 켬 · 첫날 2011-03-07 · 손잡이 = 각 화면 기본값 · SOXL spy = IVV): %s' % {k: d[k] for k in d if k not in ('p', 'want')})
        k = page.evaluate("""() => { const L = S3debug.last(), C = L.C, st = L.st, kv = {}; document.querySelectorAll('#s3-kv > div').forEach(e => kv[e.querySelector('small').innerText] = e.querySelector('b').innerText);
            const usd = x => (x < 0 ? '−$' : '$') + Math.abs(x).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }), pct = x => (x > 0 ? '+' : x < 0 ? '−' : '') + Math.abs(x * 100).toFixed(2) + '%';
            const exp = { '최종 평가금': usd(C.final), '연평균(CAGR)': pct(st.cagr), '최대 낙폭(MDD)': pct(st.mdd), '끝날 전부 팔면': usd(C.liq), '낸 수수료·세금': usd(C.fees + C.taxPaid), '아직 안 낸 양도세': usd(C.taxDue), '따로 신고였다면': pct(L.stSep.cagr) };
            const acc = [...document.querySelectorAll('#s3-acc tbody tr')].map(r => [...r.children].map(c => c.innerText));
            return { diff: Object.keys(exp).filter(x => kv[x] !== exp[x]).map(x => [x, kv[x], exp[x]]), nAcc: acc.length, accFin: acc.slice(0, 3).map(r => r[3]).join() === C.acc.map(R => usd(R.final)).join() && acc[3][3] === usd(C.final),
                     corr: (document.getElementById('s3-corr') || { innerText: '' }).innerText, bad: [...document.querySelectorAll('#s3-root td, #s3-kv b, #s3-kv small')].map(e => e.innerText).filter(x => /undefined|NaN|Infinity/.test(x)).slice(0, 3),
                     sumCap: Math.abs(C.act.reduce((s, a) => s + a.cap, 0) - 100000) < 1e-6, eqSum: C.eq.every((v, t) => Math.abs(v - C.acc.reduce((s, R) => s + R.eq[t], 0)) < 1e-6) }; }""")
        if k['diff'] or k['nAcc'] != 4 or not k['accFin'] or 'TQQQ–SOXL' not in k['corr'] or k['bad'] or not k['sumCap'] or not k['eqSum']:
            fail('sma3-backtest', '합계 칸·전략별 표·상관 이상: %s' % k)
        if local and shutil.which('node'):
            got, want = page_res(), node([1, 1, 1], {'cap': 100000, 'lag': 0, 'fee': 0.1, 'tax': 'fifo', 'joint': True, 'itax': True, 'bot': True})
            if not same(got, want):
                fail('sma3-backtest', '기본 결과가 Node 에서 따로 꾸린 계산과 다름: 화면 %s · Node %s' % (got, want))
        page.wait_for_function("() => window.Chart && Chart.getChart('s3-c')", timeout=30000)
        c = page.evaluate("() => { const ch = Chart.getChart('s3-c'), C = S3debug.last().C; return [ch.data.labels.length === C.n, ch.data.datasets[0].label === '합계' && ch.data.datasets[0].data === C.eq, ch.data.datasets.length === 1 + C.acc.length + (C.sepC ? 1 : 0), !!(window.ChartZoom && ch.options.plugins.zoom)]; }")
        if not all(c): fail('sma3-backtest', '그래프 이상(점 수 · 합계 · 계좌 선 · 휠 확대): %s' % c)
        t = page.evaluate("""() => { const L = S3debug.last(), C = L.C, usd = x => (x < 0 ? '−$' : '$') + Math.abs(x).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }), out = {};
            let tr = [...document.querySelectorAll('#s3-year tbody tr')]; out.year = tr.length === new Set(L.dates.map(d => d.slice(0, 4))).size && tr[tr.length - 1].children[1].innerText === usd(C.final) && tr[0].children[0].innerText === L.dates[0].slice(0, 4);
            document.querySelector('#s3-tab button[data-v=tax]').click(); tr = [...document.querySelectorAll('#s3-taxt tbody tr')];
            out.tax = tr.length === Object.keys(C.A).length + 1 && tr[tr.length - 1].children[0].innerText.indexOf('아직 안 끝남') > 0 && [...document.querySelectorAll('#s3-taxt thead th')].length === 1 + 3 + 2 + 3 + 1 + 1;
            const r22 = tr.find(x => x.children[0].innerText === '2022'); out.y22 = !!r22 && r22.children[5].innerText === '0원';
            document.querySelector('#s3-tab button[data-v=year]').click(); out.bad = [...document.querySelectorAll('#s3-tb td')].map(e => e.innerText).filter(x => /undefined|NaN|Infinity/.test(x)).slice(0, 3); return out; }""")
        if not t['year'] or not t['tax'] or not t['y22'] or t['bad']:
            fail('sma3-backtest', '표(연도별 · 양도세) 이상: %s' % t)
        with page.expect_download(timeout=15000) as dl:
            page.click('#s3-csv')
        raw = open(dl.value.path(), 'rb').read().decode('utf-8')
        lines = raw.lstrip('﻿').split('\r\n')
        cv = page.evaluate("() => { const L = S3debug.last(); return [L.C.n, L.C.final.toFixed(2), L.dates[0], L.dates[L.dates.length - 1]]; }")
        if not raw.startswith('﻿') or len(lines) != cv[0] + 1 or lines[0] != '날짜,합계 평가금,TQQQ SMA 200 계좌,SOXL SMA 160 계좌,SPXL SMA 200 계좌' or lines[-1].split(',')[1] != cv[1] or \
                dl.value.suggested_filename != 'sma3-backtest-%s_%s.csv' % (cv[2], cv[3]) or re.search(r'undefined|NaN', raw):
            fail('sma3-backtest', 'CSV 이상: %d줄(기대 %d) · 이름 %s · 머리 %s' % (len(lines), cv[0] + 1, dl.value.suggested_filename, lines[0]))
        fin0 = page.evaluate("() => S3debug.last().C.final"); sep0 = page.evaluate("() => S3debug.last().C.sepC.final")
        # 비율 2 : 0 : 1 — SOXL 빼면 TQQQ 첫날(2010-11-24)부터 · 원금 2/3 · 1/3
        setw(['2', '0', '1'])
        q = page.evaluate("() => { const L = S3debug.last(), C = L.C; return [L.dates[0], C.act.length, C.act.map(a => a.cap.toFixed(2)).join(), [...document.querySelectorAll('#s3-acc tbody tr')].length, [0, 1, 2].map(i => document.getElementById('s3-wp' + i).innerText).join(), S3debug.S().w.join()]; }")
        if q != ['2010-11-24', 2, '66666.67,33333.33', 3, '66.7%,0.0%,33.3%', '2,0,1']:
            fail('sma3-backtest', '비율 2:0:1 이상 (기대: 2010-11-24 시작 · 계좌 2개 $66,666.67 · $33,333.33 · 표 2줄 + 합계): %s' % q)
        if local and shutil.which('node'):
            got, want = page_res(), node([2, 0, 1], {'cap': 100000, 'lag': 0, 'fee': 0.1, 'tax': 'fifo', 'joint': True, 'itax': True, 'bot': True})
            if not same(got, want): fail('sma3-backtest', '비율 2:0:1 결과가 Node 계산과 다름: 화면 %s · Node %s' % (got, want))
        # 틀린 비율(모두 0) → 1:1:1 로 계산 + 안내
        setw(['0', '0', '0'])
        q = page.evaluate("() => [S3debug.S().w.join(), document.getElementById('s3-w0').value, S3debug.last().C.act.length, S3debug.last().C.final]")
        if q[0] != '1,1,1' or q[1] != '1' or q[2] != 3 or abs(q[3] - fin0) > 1e-9:
            fail('sma3-backtest', '비율이 모두 0이면 1:1:1 로 계산해야 함: %s' % q)
        # 따로 신고 = 기본 결과의 '따로 신고였다면'
        sel('s3-joint', 'off')
        q = page.evaluate("() => { const C = S3debug.last().C; return [C.final, C.joint, !!C.sepC, [...document.querySelectorAll('#s3-kv small')].some(e => e.innerText === '따로 신고였다면'), S3debug.S().joint]; }")
        if abs(q[0] - sep0) > 1e-9 or q[1] or q[2] or q[3] or q[4] != 'off':
            fail('sma3-backtest', "'전략마다 따로' 결과가 기본 결과의 '따로 신고였다면'과 다름: %s · 기대 %s" % (q, sep0))
        if local and shutil.which('node'):
            got, want = page_res(), node([1, 1, 1], {'cap': 100000, 'lag': 0, 'fee': 0.1, 'tax': 'fifo', 'joint': False, 'itax': True, 'bot': True})
            if not same(got, want): fail('sma3-backtest', '따로 신고 결과가 Node 계산과 다름: 화면 %s · Node %s' % (got, want))
        sel('s3-joint', 'on')
        # 바닥 분할매수 끔 · 하루 늦게 · 이동평균
        sel('s3-bot', 'off')
        sel('s3-lag', '1')
        sel('s3-tax', 'avg')
        q = page.evaluate("() => { const L = S3debug.last(); return [!!L.A[1].bot, L.dates[0], L.o.lag, L.o.tax, L.C.final !== " + repr(fin0) + "]; }")
        if q != [False, '2011-03-08', 1, 'avg', True]:
            fail('sma3-backtest', '바닥 분할매수 끔 · 하루 늦게(첫날 하루 뒤) · 이동평균 이상: %s' % q)
        if local and shutil.which('node'):
            got, want = page_res(), node([1, 1, 1], {'cap': 100000, 'lag': 1, 'fee': 0.1, 'tax': 'avg', 'joint': True, 'itax': True, 'bot': False})
            if not same(got, want): fail('sma3-backtest', '바닥 분할매수 끔·하루 늦게·이동평균 결과가 Node 계산과 다름: 화면 %s · Node %s' % (got, want))
        # 기간 5년 단추 → 끝날에서 5년 · 기본값 단추 → 처음 결과
        page.click('#s3-per button[data-p="5"]'); wait_new()
        q = page.evaluate("() => { const L = S3debug.last(); return [S3debug.S().per, L.dates[0], L.dates[L.dates.length - 1]]; }")
        import datetime as _dt
        s5 = (_dt.datetime.fromisoformat(q[2]) - _dt.timedelta(days=5 * 365.25)).date()   # 화면: 끝날 − 5 × 365.25일 → 그날 또는 그 뒤 첫 거래일
        if q[0] != '5' or not (s5.isoformat() <= q[1] <= (s5 + _dt.timedelta(days=5)).isoformat()):
            fail('sma3-backtest', '기간 5년 단추 이상: %s (기대 시작 %s 무렵)' % (q, s5))
        page.click('#s3-def'); wait_new()
        q = page.evaluate("() => [S3debug.last().C.final, S3debug.S().w.join(), S3debug.S().per, S3debug.S().bot, S3debug.S().lag, S3debug.S().tax]")
        if abs(q[0] - fin0) > 1e-9 or q[1:] != ['1,1,1', 'all', 'on', 0, 'fifo']:
            fail('sma3-backtest', "'기본값 (실전)' 단추 뒤 결과가 처음과 다름: %s" % q)
        # 상장 전 포함 — 배포 사이트: 재현으로 2011년 전 시작 · 재현을 못 받은 종목 없음
        sel('s3-mode', 'pre', 180000)
        q = page.evaluate("() => { const L = S3debug.last(); return { mode: S3debug.S().mode, from: L.dates[0], pre: L.pre, msg: document.getElementById('s3-msg').innerText }; }")
        if q['mode'] != 'pre' or (not local and (q['from'] >= '2011-01-01' or '재현을 받지 못해' in q['msg'] or not q['pre'])):
            fail('sma3-backtest', "자료 칸 '상장 전 포함' 이상 (기대: 재현으로 2011년 전 시작): %s" % q)
        page.click('#s3-def'); wait_new()
        g = page.evaluate("() => { const e = document.getElementById('g-sma3'); if (!e) return null; const r = e.getBoundingClientRect(), x = document.getElementById('s3-root').getBoundingClientRect(); return { t: e.textContent.replace(/\\s+/g, ' '), below: r.top >= x.bottom - 1, vis: r.height > 200 }; }")
        need = ['3종 SMA 백테스트 설명서', '1 : 1 : 1', '$100,000', '2011년 3월 7일', '리밸런싱 없음', '250만 원 공제 한 번', '이익이 난 계좌들 이익 합', '5월 1일', '각 화면의 기본값', '되풀이', '따로 신고였다면', '원금 전부였다면']
        if not g or not g['below'] or not g['vis'] or [w for w in need if w not in g['t']]:
            fail('sma3-backtest', '설명서가 없거나 화면 아래가 아니거나 내용이 빠짐: %s' % (g and {'below': g['below'], 'vis': g['vis'], 'miss': [w for w in need if w not in g['t']]}))
        for w in (360, 768):
            page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(250)
            ov = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            if ov > 0: fail('sma3-backtest', '%dpx 에서 가로 넘침 %dpx' % (w, ov))
        page.set_viewport_size({'width': 1280, 'height': 900})
        st = page.evaluate("() => JSON.parse(localStorage.getItem('s3-set') || 'null')")
        if not st or st.get('v') != 1 or st.get('w') != [1, 1, 1] or st.get('joint') != 'on':
            fail('sma3-backtest', '저장값(s3-set) 이상: %s' % st)
        # 저장값 바로잡기: 틀린 비율·자료 칸·세금 칸 → 기본값
        page.evaluate("() => localStorage.setItem('s3-set', JSON.stringify({ v: 1, w: [0, 0, 0], mode: 'sim', tax: 'xx', joint: 'maybe', bot: 1, per: 'rnd', cap: 5, fee: 9 }))")
        page.goto(base + 'sma3-backtest/', wait_until='load'); wait_new()
        q = page.evaluate("() => { const S = S3debug.S(); return [S.w.join(), S.mode, S.tax, S.joint, S.bot, S.per, S.cap, S.fee]; }")
        if q != ['1,1,1', 'real', 'fifo', 'on', 'on', 'all', 100000, 0.1]:
            fail('sma3-backtest', '틀린 저장값이 기본값으로 돌아가지 않음: %s' % q)
        page.evaluate("() => { ['s3-set', 's3-scale', 's3-open'].forEach(k => localStorage.removeItem(k)); }")
    except Exception as e:
        fail('sma3-backtest', '3종 SMA 백테스트 검사 실패: %s' % str(e)[:300])

T72BT_INDEP_JS = """() => { const L = TBdebug.last(), S = TBdebug.S(), D = L.D, cap = S.cap;
    /* 프로그램 cfg72 그대로 (aisma-auto 1cf3df4 src/ui/public/app.js — 2026-11-29 프로그램에서 72루틴을 빼며 지움) + 화면에서 고른 1회 매수금·새 사이클 */
    const c = MHV.defaults('1.0', 'SOXL'); Object.assign(c, { splits: 72, target: 52.5, big: 13, avgOff: 0, exhaust: 'recover', ideal: false, lines: 0, shares: 1, tround: 'r2', restart: S.rs === 'rsi' ? 'rsi' : 'next' });
    if (S.money === 'part') { c.money = 'part'; c.mix = S.mix / 100; } else c.money = 'compound';
    const R = MHV.run(c, D, Object.assign({}, L.o, { from: L.from, to: L.to, capital: cap }));
    const days = R72D.dnum(D.d[L.to]) - R72D.dnum(D.d[L.from - 1]), cg = R72D.cagr(cap, R.final, days), md = R72D.dd(R.eq, 0, R.eq.length - 1);
    const kv = {}; document.querySelectorAll('#tb-kv > div').forEach(e => kv[e.querySelector('small').innerText] = e.querySelector('b').innerText);
    const pct = x => (x > 0 ? '+' : x < 0 ? '−' : '') + Math.abs(x * 100).toFixed(2) + '%', usd = x => (x < 0 ? '−$' : '$') + Math.abs(x).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    const exp = { '최종 평가금': usd(R.final), '연평균(CAGR)': pct(cg), '최대 낙폭(MDD)': pct(md), '사이클': R.cycles.length + '번' };
    return { diff: Object.keys(exp).filter(k => kv[k] !== exp[k]).map(k => [k, kv[k], exp[k]]), same: R.eq.length === L.R.eq.length && R.eq.every((x, i) => x === L.R.eq[i]),
             from: D.d[L.from], to: D.d[L.to], fin: R.final }; }"""


def t72bt_check(page, base, fail, local):
    """/72-backtest/ '72루틴 백테스트'(2026-12-06 관리자 전용 → 공개) — 72루틴 자동매매 프로그램 백테스트 탭과 같은 양식
    · 처음: 실전(SOXL 실제 일봉) · 전체 기간 · 원금 100000 · 복리 · 다음 날 · 기존 계산 · 0.1%(2026-12-04 · 예전 0.25%) · 선입선출 · 분배금 · 접는 묶음 3개 · 그래프 휠 확대
    · 화면 숫자(최종·연평균·MDD·사이클) = 프로그램 cfg72 로 따로 돌린 MHV(날마다 총자산 같음) · 표(사이클별 = 엔진 사이클 수 · 일자별 50줄) · CSV · 분포 상자
    · 일부분 복리·RSI 새 사이클로 바꿔도 = 따로 돌린 MHV · '상장 전 포함' = 기본값과 같은 조건 + 재현(배포: 2010 전 시작)"""
    page.set_viewport_size({'width': 1280, 'height': 900})
    page.goto(base + 'robots.txt'); page.evaluate("() => { ['tb-set', 'tb-scale', 'tb-open'].forEach(k => localStorage.removeItem(k)); }")
    page.goto(base + '72-backtest/', wait_until='load')
    ready = "() => window.TBdebug && TBdebug.last() && TBdebug.last() !== window.__tbp && document.querySelector('#tb-kv')"
    def wait_new(t=60000):
        page.wait_for_function(ready, timeout=t); page.evaluate("() => { window.__tbp = TBdebug.last(); }"); page.wait_for_timeout(100)
    try:
        wait_new()
    except Exception:
        fail('t72bt', '72루틴 백테스트 결과가 나오지 않음 (60초)'); return
    try:
        d = page.evaluate("""() => { const S = TBdebug.S(); return { v: [S.mode, S.per, S.cap, S.money, S.rs, S.fl, S.rj, S.fee, S.tax, S.hv, S.dv].join(),
            secs: [...document.querySelectorAll('#tb-set details.s2-sec')].map(x => x.dataset.sec + (x.open ? '+' : '')).join(), btn: [...document.querySelectorAll('#tb-set .s2-btn')].map(x => x.innerText).join('|'),
            first: TBdebug.last().D.d[TBdebug.last().from] }; }""")
        if d['v'] != 'real,all,100000,compound,next,none,none,0.1,fifo,off,on' or d['secs'] != 'rule,fill,cost' or d['btn'] != '계산|기본값 (실전)|상장 전 포함' or d['first'] != '2010-03-12':
            fail('t72bt', '처음 기본값·모양 이상: %s' % d)
        r = page.evaluate(T72BT_INDEP_JS)
        if r['diff'] or not r['same']:
            fail('t72bt', '화면 숫자가 프로그램 방식으로 따로 돌린 MHV 와 다름: %s' % r)
        page.wait_for_function("() => window.Chart && Chart.getChart('tb-c')", timeout=30000)
        z = page.evaluate("() => { const c = Chart.getChart('tb-c'); return !!(window.ChartZoom && c.options.plugins.zoom && c.options.plugins.zoom.zoom.wheel.enabled); }")
        if not z: fail('t72bt', '그래프 휠 확대가 켜지지 않음')
        t = page.evaluate("""() => { const R = TBdebug.last().R, out = {}; document.querySelector('#tb-tab button[data-v=cycle]').click(); out.cyc = document.querySelectorAll('#tb-tb tbody tr').length === R.cycles.length;
            document.querySelector('#tb-tab button[data-v=day]').click(); out.day = document.querySelectorAll('#tb-day tbody tr').length === Math.min(50, R.rows.length);
            out.bad = [...document.querySelectorAll('#tb-root td, #tb-kv b')].map(e => e.innerText).filter(x => /undefined|NaN|Infinity/.test(x)).slice(0, 3);
            document.querySelector('#tb-tab button[data-v=year]').click(); out.year = document.querySelectorAll('#tb-tb tbody tr').length > 10; return out; }""")
        if not (t['cyc'] and t['day'] and t['year']) or t['bad']: fail('t72bt', '표 이상: %s' % t)
        with page.expect_download(timeout=15000) as dl:
            page.click('#tb-csv')
        raw = open(dl.value.path(), 'rb').read().decode('utf-8'); lines = raw.lstrip('\ufeff').split('\r\n')
        n = page.evaluate("() => TBdebug.last().R.rows.length")
        if not raw.startswith('\ufeff') or len(lines) != n + 1 or re.search(r'undefined|NaN', raw): fail('t72bt', 'CSV 이상: %d줄(기대 %d)' % (len(lines), n + 1))
        page.wait_for_function("() => document.querySelectorAll('#tb-r7d .r7d-k').length >= 4", timeout=60000)
        # 일부분 복리 50% · RSI 새 사이클 · 이동평균 → 따로 돌린 MHV 와 같음
        page.click('#tb-set [data-secall="1"]'); page.wait_for_timeout(100)
        page.select_option('#tb-money', 'part'); page.select_option('#tb-rs', 'rsi'); page.select_option('#tb-tax', 'avg'); page.click('#tb-run'); wait_new()
        r = page.evaluate(T72BT_INDEP_JS)
        q = page.evaluate("() => [TBdebug.last().cfg.money, TBdebug.last().cfg.mix, TBdebug.last().cfg.restart, TBdebug.last().o.tax && TBdebug.last().o.tax.method]")
        if r['diff'] or not r['same'] or q != ['part', 0.5, 'rsi', 'avg']: fail('t72bt', '조건을 바꾼 결과가 따로 돌린 MHV 와 다름: %s · %s' % (r, q))
        # 상장 전 포함 단추
        page.click('#tb-pre'); wait_new(120000)
        q = page.evaluate("() => { const L = TBdebug.last(), S = TBdebug.S(); return { mode: S.mode, money: S.money, rs: S.rs, tax: S.tax, fee: S.fee, from: L.D.d[L.from], L: L.D.L || 0 }; }")
        if q['mode'] != 'pre' or q['money'] != 'compound' or q['rs'] != 'next' or q['tax'] != 'fifo' or q['fee'] != 0.1 or (not local and (q['L'] <= 0 or q['from'] >= '2010-01-01')):
            fail('t72bt', "'상장 전 포함' 단추 이상: %s" % q)
        else:
            r = page.evaluate(T72BT_INDEP_JS)
            if r['diff'] or not r['same']: fail('t72bt', '상장 전 포함 결과가 따로 돌린 MHV 와 다름: %s' % r)
        for w in (360, 768):
            page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(250)
            ov = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            if ov > 0: fail('t72bt', '%dpx 에서 가로 넘침 %dpx' % (w, ov))
        page.set_viewport_size({'width': 1280, 'height': 900})
        # 수수료 기본값 판(fv 2 — 2026-12-04 · 0.25% → 0.1%): 그 전 저장값 중 예전 기본값(0.25%) 그대로였던 것만 한 번 0.1% · 직접 바꾼 값(0.3%)·판 2 에 저장된 0.25% 는 그대로 · 다시 저장하면 fv 2
        mig = []
        for j, wf in (({'mode': 'real', 'fee': 0.25}, 0.1), ({'mode': 'real', 'fee': 0.3}, 0.3), ({'mode': 'real', 'fee': 0.25, 'fv': 2}, 0.25)):
            page.evaluate("(j) => localStorage.setItem('tb-set', JSON.stringify(j))", j)
            page.goto(base + '72-backtest/', wait_until='load'); wait_new()
            got = page.evaluate("() => [TBdebug.S().fee, document.getElementById('tb-fee').value, TBdebug.S().fv]")
            if got[0] != wf or got[1] != str(wf) or got[2] != 2: mig.append([j, got])
        if mig: fail('t72bt', '예전 저장값 수수료 옮기기 이상 (기대: 예전 기본 0.25%% 만 0.1%% · fv 2): %s' % mig)
        page.evaluate("() => { ['tb-set', 'tb-scale', 'tb-open'].forEach(k => localStorage.removeItem(k)); }")
    except Exception as e:
        fail('t72bt', '72루틴 백테스트 검사 실패: %s' % str(e)[:200])


SNS_RE = re.compile(r'^https://[^/]+\.workers\.dev/sns/')


def sns_ui_check(page, fail):
    """[SNS] 자산 속도의 SNS 자동 게시(관리자 · worker/src/sns.js) 화면 — 이 검사 안에서만 가짜 Worker 응답(실제 SNS·Worker 에는 요청하지 않음):
    연결 상태 4곳 · 안내에 콜백 주소 · 9:16 영상 → SNS 마다 글(메인 홈 링크 · 과거 수익률 경고 · 유튜브 제목 100자·#shorts · 스레드 500자·주제 태그 1개)
    · 소리가 Opus 면 유튜브만 · 올리기(작업 → 조각 → 시작 → 단계) → 게시됨 링크 · 같은 영상을 다시 올리면 조각 없이 '이미 올린 영상'"""
    S = {'calls': [], 'have': set(), 'post': {}}
    plan = {'yt': ['up', 'done'], 'ig': ['wait', 'done'], 'th': ['done'], 'fb': ['wait', 'done']}

    def h(route):
        q = route.request; path = urllib.parse.urlparse(q.url).path
        hd = {'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type, Authorization', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', 'Content-Type': 'application/json'}
        if q.method == 'OPTIONS': return route.fulfill(status=204, headers=hd)
        buf = q.post_data_buffer or b''
        b = json.loads(buf) if buf and '/sns/part/' not in path else {}
        S['calls'].append((path, b or len(buf), q.headers.get('authorization')))
        J = lambda o: route.fulfill(status=200, headers=hd, body=json.dumps(o))
        if path == '/sns/status':
            return J({'key': True, 'kv': True, 'worker': 'W', 'meta': {'deauth': 'W/sns/meta/deauth', 'del': 'W/sns/meta/delete'},
                      'p': {p: {'ready': True, 'conn': True, 'name': '디코딩 자본주의', 'cb': 'W/sns/cb/' + p} for p in ('yt', 'ig', 'th', 'fb')}})
        if path == '/sns/job':
            S['size'] = b.get('size'); n = -(-b['size'] // (24 << 20))
            return J({'id': b['id'], 'part': 24 << 20, 'parts': n, 'have': ''.join('1' if k in S['have'] else '0' for k in range(n)), 'posts': []})
        m = re.match(r'^/sns/part/\w+/(\d+)$', path)
        if m: S['have'].add(int(m.group(1))); return J({'ok': True})
        p = b.get('p'); key = (b.get('job'), p)
        if path == '/sns/pub':
            if S['post'].get(key) == ['done']: return J({'p': p, 'st': 'done', 'url': 'https://example.com/' + p, 'dup': True})
            S['post'][key] = list(plan[p])
        if path in ('/sns/pub', '/sns/step'):
            seq = S['post'][key]; st = seq.pop(0) if len(seq) > 1 else seq[0]
            return J({'p': p, 'st': st, 'url': 'https://example.com/' + p if st == 'done' else None})
        return route.fulfill(status=404, headers=hd, body='{}')
    page.route(SNS_RE, h)
    try:
        page.evaluate("() => { window.__snsGet = dcAuth.get; dcAuth.get = () => ({ token: 'regression' }); return ASPEED.sns.load(); }")
        page.wait_for_function("document.querySelectorAll('#as-sns-acc .as-sns-a').length === 4", timeout=15000)
        r = page.evaluate("""() => { const v = ASPEED.state().vlast, g = document.getElementById('as-sns-guide').textContent, out = { blob: !!(v && v.blob), go0: document.getElementById('as-sns-go').disabled,
              cb: ['yt', 'ig', 'th', 'fb'].every(p => g.indexOf('W/sns/cb/' + p) >= 0) && g.indexOf('W/sns/meta/delete') >= 0,
              gmiss: ['YouTube Data API v3', '데이터 액세스', '프로덕션', 'instagram_business_content_publish', 'Instagram 테스터', 'pages_manage_posts', '사용자 액세스 토큰',
                      'threads_content_publish', 'Threads 테스터', 'IG_APP_ID', 'IG_APP_SECRET', 'FB_APP_ID', 'FB_APP_SECRET', 'FB_CONFIG_ID', 'TH_APP_ID', 'TH_APP_SECRET'].filter(k => g.indexOf(k) < 0),
              gsec: document.querySelectorAll('#as-sns-guide details.as-sns-g').length, gok: (g.match(/✓ 연결됨/g) || []).length };
            if (!out.blob) return out;
            ASPEED.sns.video(Object.assign({}, v, { w: 1080, h: 1920, audio: 'opus' }));
            out.opus = [...document.querySelectorAll('[data-sns-use]')].filter(c => !c.disabled).map(c => c.dataset.snsUse);
            ASPEED.sns.video(Object.assign({}, v, { w: 1080, h: 1920, audio: 'aac' }));
            out.aac = [...document.querySelectorAll('[data-sns-use]')].filter(c => !c.disabled && c.checked).map(c => c.dataset.snsUse);
            const cs = [...document.querySelectorAll('[data-sns-use]')], ch = () => cs.forEach(c => c.dispatchEvent(new Event('change', { bubbles: true })));
            out.go1 = document.getElementById('as-sns-go').disabled; cs.forEach(c => { c.checked = false; }); ch();
            out.go2 = document.getElementById('as-sns-go').disabled; cs.forEach(c => { c.checked = true; }); ch();
            out.title = document.querySelector('[data-sns-t="yt"]').value;
            out.tx = Object.fromEntries([...document.querySelectorAll('[data-sns-x]')].map(c => [c.dataset.snsX, c.value])); return out; }""")
        if not r['blob']: fail('asset-speed', 'SNS 자동 게시 검사: 앞에서 만든 영상이 없음'); return
        if not r['go0']: fail('asset-speed', 'SNS 자동 게시: 9:16 영상이 없는데 올리기 단추가 켜져 있음 (16:9 영상은 올리지 않음)')
        if not r['cb']: fail('asset-speed', "SNS 자동 게시 '처음 한 번' 안내에 콜백·삭제 주소가 없음")
        if r['gmiss'] or r['gsec'] != 5 or r['gok'] != 4:   # SNS 별 접기 4칸 + GitHub 1칸 · 연결 상태 표시(가짜 응답 = 4곳 모두 연결)
            fail('asset-speed', "SNS '처음 한 번' 안내 이상: 빠진 항목 %s · 접기 칸 %d개(기대 5) · '✓ 연결됨' %d개(기대 4)" % (r['gmiss'], r['gsec'], r['gok']))
        if r['opus'] != ['yt']: fail('asset-speed', 'SNS 자동 게시: 소리가 Opus 인 영상은 유튜브만 골라져야 함 (인스타·스레드·페이스북은 AAC 만): %s' % r['opus'])
        if r['aac'] != ['yt', 'ig', 'th', 'fb']: fail('asset-speed', 'SNS 자동 게시: 연결된 4곳이 골라지지 않음: %s' % r['aac'])
        if r['go1'] or not r['go2']: fail('asset-speed', 'SNS 올리기 단추: 고른 곳이 있으면 켜지고 모두 끄면 꺼져야 함 (켜짐 %s · 모두 끔 %s)' % (not r['go1'], not r['go2']))
        if len(r['title']) > 100 or '#shorts' not in r['title']: fail('asset-speed', 'SNS 유튜브 제목 이상 (100자 · #shorts): %s' % r['title'])
        for p, t in r['tx'].items():
            if '과거 수익률은 미래를 보장하지 않' not in t or '→' not in t or 'undefined' in t or 'NaN' in t:
                fail('asset-speed', 'SNS %s 글 이상 (결과 숫자·경고): %s' % (p, t[:120]))
            if p != 'ig' and 'https://d-capitalism.com/' not in t: fail('asset-speed', 'SNS %s 글에 메인 홈 링크 없음' % p)
        if len(r['tx']['th']) > 500 or r['tx']['th'].count('#') != 1: fail('asset-speed', 'SNS 스레드 글 (500자 · 주제 태그 1개) 이상: %d자 · # %d개' % (len(r['tx']['th']), r['tx']['th'].count('#')))
        size = page.evaluate("() => ASPEED.sns.state().vid.blob.size")
        for n in (1, 2):
            S['calls'].clear()
            page.once('dialog', lambda d: d.accept())
            page.evaluate("() => { document.getElementById('as-sns-st').textContent = ''; }")   # 앞 결과 글이 남아 바로 끝난 것으로 보지 않게
            page.click('#as-sns-go')
            try:
                page.wait_for_function("/모두|실패|못했/.test(document.getElementById('as-sns-st').textContent) && !/중…?$/.test(document.getElementById('as-sns-st').textContent)", timeout=60000)
            except Exception:
                fail('asset-speed', 'SNS 올리기 %d번째가 끝나지 않음: %s' % (n, page.inner_text('#as-sns-st'))); break
            st, rows = page.inner_text('#as-sns-st'), page.inner_text('#as-sns-prog')
            parts = [c for c in S['calls'] if c[0].startswith('/sns/part/')]
            pubs = sorted(c[1]['p'] for c in S['calls'] if c[0] == '/sns/pub')
            if '4곳 모두' not in st or rows.count('보기') != 4 or pubs != ['fb', 'ig', 'th', 'yt'] or any(not (c[2] or '').startswith('Bearer ') for c in S['calls']):
                fail('asset-speed', 'SNS 올리기 %d번째 결과 이상: %s / %s / 시작 %s' % (n, st, rows.replace('\n', ' '), pubs))
            if n == 1 and (len(parts) != -(-size // (24 << 20)) or sum(c[1] for c in parts) != size):
                fail('asset-speed', 'SNS 영상 조각 올리기 이상: %s (영상 %d바이트)' % ([c[1] for c in parts], size))
            if n == 2 and (parts or rows.count('이미 올린 영상') != 4):
                fail('asset-speed', '같은 영상을 다시 올렸는데 조각을 다시 보내거나 이미 올린 영상 표시가 없음: 조각 %d · %s' % (len(parts), rows.replace('\n', ' ')))
    except Exception as e:
        fail('asset-speed', 'SNS 자동 게시 화면 검사 실패: %s' % str(e)[:200])
    finally:
        try: page.unroute(SNS_RE, h)
        except Exception: pass
        try: page.evaluate("() => { if (window.__snsGet) dcAuth.get = window.__snsGet; }")
        except Exception: pass


def kcmp_check(page, base, fail, local):
    """커버드콜 시뮬레이터 '코스피 대비 수익률 비교' — ETF 가격이 실제 거래 종가(분배금 미반영)인지
    · compare.json basis:'raw' · 상장일·마지막 종가 = 네이버 일별 시세(독립 출처) · 화면: 분배금 포함 > 주가(분배금 제외)"""
    try:
        j = json.load(open(os.path.join(ROOT, 'data', 'compare.json'), encoding='utf-8')) if local else json.loads(http_text(base + 'data/compare.json'))
    except Exception as e:
        fail('kcmp', 'compare.json 읽기 실패: %s' % e); return
    if j.get('basis') != 'raw':
        fail('kcmp', "compare.json basis 가 'raw' 아님 (수정주가 자료일 수 있음): %s" % j.get('basis'))
    A = Actual()
    for tab, (path, sym) in KCMP_SYMS.items():
        ser = (j.get('series') or {}).get(sym) or []
        if len(ser) < 5: fail(path, 'compare.json %s 일봉 부족' % sym); continue
        # 장중(한국 시간 16시 전)의 오늘 값은 아직 확정 종가가 아님 — 시세 봇(15분마다)과 네이버 현재가가 몇 분 차이로 달라 '수정주가 의심'으로
        # 잘못 실패하던 것(2026-10-20 장중 5건) → 그때는 전 거래일 종가로 대조 (마감 뒤에는 오늘 종가 그대로)
        kst = time.gmtime(time.time() + 9 * 3600)
        last = ser[-1]
        if time.strftime('%Y%m%d', time.gmtime(last[0] * 86400)) == time.strftime('%Y%m%d', kst) and kst.tm_hour < 16:
            last = ser[-2]
        for d, c in (ser[0], last):
            ymd = time.strftime('%Y%m%d', time.gmtime(d * 86400))
            try:
                act = A.kr('stock', sym.split('.')[0], ymd)
            except Exception as e:
                print('  ! 네이버 일별 시세 %s 받기 실패 (대조 건너뜀): %s' % (sym, str(e)[:80]), flush=True); break
            if act and act[1] and abs(c / act[1] - 1) > 0.005:
                fail(path, '%s %s 종가 %s ≠ 실제 거래 종가 %s (수정주가 의심)' % (sym, ymd, c, act[1]))
        page.goto(base + path + '/', wait_until='load'); page.wait_for_timeout(800)
        r = page.evaluate("""async (k) => { for (let i = 0; i < 40 && !(document.getElementById((k === 'simulator' ? '' : k + '-') + 'kcmp-ret-etf') || {}).textContent.match(/\\d/); i++) await new Promise(r => setTimeout(r, 250));
            const g = id => (document.getElementById((k === 'simulator' ? '' : k + '-') + 'kcmp-' + id) || {}).textContent || '';
            const v = () => parseFloat(g('ret-etf').replace(/[^\\d.+-]/g, ''));
            window.kcmpSetPeriod(k, 'MAX'); window.kcmpSetMode(k, false); const p = v(); window.kcmpSetMode(k, true); const t = v(); window.kcmpSetMode(k, false);
            return { p, t, note: g('note') }; }""", tab)
        if not (r['t'] > r['p'] + 1): fail(path, '코스피 비교: 분배금 포함(%s%%)이 주가 기준(%s%%)보다 1%%p 이상 높지 않음 — 분배금이 반영되지 않았거나 수정주가' % (r['t'], r['p']))
        if '분배금 제외' not in r['note']: fail(path, '코스피 비교 설명에 "분배금 제외" 없음')


def day_open(day, kr, now=None):
    """day('2026-12-22')가 그 시장의 오늘이고 아직 확정 종가가 아닌가 — 한국 16시(KST)·미국 16시 20분(ET) 전"""
    from zoneinfo import ZoneInfo
    import datetime as _dt
    t = (now or _dt.datetime.now(_dt.timezone.utc)).astimezone(ZoneInfo('Asia/Seoul' if kr else 'America/New_York'))
    return day == t.strftime('%Y-%m-%d') and (t.hour, t.minute) < ((16, 0) if kr else (16, 20))


def etf_audit(page, base, fail):
    """배포된 /etf-compare/ — 기준·끝 가격이 실제 거래 가격과 같은지 · 날짜·시가/종가 규칙 · 수익률 = 끝 ÷ 기준 − 1 · 표 칸 표시"""
    A, n = Actual(), 0
    ready = ("() => window.ECXdebug && ECXdebug.S.ready && ECXdebug.S.sel.length && !Object.keys(ECXdebug.S.pend).length && !Object.keys(ECXdebug.S.distP).length"
             " && !Object.keys(ECXdebug.S.exP).length && !Object.keys(ECXdebug.S.pgP).length && ECXdebug.S.last && ECXdebug.S.last.list")
    for h, want in ETF_AUDIT:
        x = None
        for tryn in range(2):   # 원본 일시 오류 대비 한 번 더
            page.goto('about:blank'); page.goto(base + 'etf-compare/' + h, wait_until='load', timeout=60000)
            try:
                page.wait_for_function(ready, timeout=60000); page.wait_for_timeout(500)
                x = page.evaluate(ETF_AUDIT_JS)
            except Exception as e:
                x = None; print('  ! %s 준비 안 됨 (%s)' % (h, str(e)[:80]), flush=True)
            if x and x['n'] == len(x['rows']) and all(r['k'] != 'K' or (r['xb'] and r['xe']) for r in x['rows']): break
            page.wait_for_timeout(20000)
        where = 'etf-audit ' + h
        if not x or x.get('err') or x['n'] != len(x['rows']):
            fail(where, '표를 그리지 못함: %s' % (x and {k: x[k] for k in ('err', 'n')})); continue
        for r in x['rows']:
            tag = '%s %s' % (r['key'], h.split('&p=')[1])
            if want and r['key'] in want and (r['pDay'], r['pKind']) != want[r['key']]:
                fail(where, '%s 기준 %s %s (기대 %s %s)' % (r['key'], r['pDay'], r['pKind'], *want[r['key']]))
            if abs(r['ret'] - (r['pE'] / r['p0'] - 1)) > 1e-12:
                fail(where, '%s 시장가 수익률 %.8f ≠ 끝 ÷ 기준 − 1 (%.8f)' % (r['key'], r['ret'], r['pE'] / r['p0'] - 1))
            if r['k'] == 'K' and not (r['xb'] and r['xe']):
                fail(where, '%s 기준·끝 가격을 실제 거래 가격으로 확인하지 못함 (xb %s · xe %s) — 수정주가 역산 근사로 계산됨' % (r['key'], r['xb'], r['xe']))
            d0, d1 = r['pDay'].replace('-', ''), r['endDay'].replace('-', '')
            if r['k'] == 'K' or (r['k'] == 'I' and r['rg'] == 'K'):
                kind, sym, tol = ('stock', r['c'], 1e-9) if r['k'] == 'K' else ('index', r['sym'], 0.005)
                try:
                    a0, a1 = A.kr(kind, sym, d0), A.kr(kind, sym, d1)
                except Exception as e:
                    print('  ! 네이버 일별 시세 %s 받기 실패 (대조 건너뜀): %s' % (sym, str(e)[:80]), flush=True); continue
            else:   # 미국 ETF·지수: 야후 일봉 (소수 가격 → 상대 오차 1e-6)
                sym, tol = (r['sym'] if r['k'] == 'I' else r['c']), 1e-6 * max(r['p0'], r['pE'])
                a0, a1 = A.us(sym, d0), A.us(sym, d1)
                if a0 == 'skip' or a1 == 'skip': continue
            if not a0 or not a1:
                fail(where, '%s 독립 출처에 %s · %s 가격 없음' % (tag, r['pDay'], r['endDay'])); continue
            e0 = a0[0] if r['pKind'] == 'o' else a0[1]
            if e0 is None or abs(r['p0'] - e0) > tol:
                fail(where, '%s 기준 %s %s 가격: 화면 %s · 실제 %s' % (tag, r['pDay'], '시가' if r['pKind'] == 'o' else '종가', r['p0'], e0))
            # 예약(20:50 KST)이 GitHub 쪽에서 몇 시간 늦으면 미국 장중에 돌아, 화면과 대조 자료를 받은 몇 초 사이 오늘 가격이 움직임(2026-12-22 726.35 ↔ 726.36 등 30일 중 12번 거짓 실패)
            # → 아직 끝나지 않은 오늘 가격은 1% 안이면 같은 것으로 봄 · 기준 가격과 확정된 끝 가격은 그대로 정확히 대조
            live = day_open(r['endDay'], r['k'] == 'K' or (r['k'] == 'I' and r['rg'] == 'K'))
            if abs(r['pE'] - a1[1]) > (max(tol, 0.01 * a1[1]) if live else tol):
                fail(where, '%s 끝 %s 종가: 화면 %s · 실제 %s' % (tag, r['endDay'], r['pE'], a1[1]))
            if not re.match(r'^%s (시가|종가) [₩$]?[\d,.]+원?→ %s 종가' % (re.escape(r['pDay'].replace('-', '.')), re.escape(r['endDay'].replace('-', '.'))), r['cell']):
                fail(where, '%s 표 칸 표시 이상: %s' % (tag, r['cell'][:90]))
            n += 1
            print('  %s %s %s %s → %s %s · 대조함%s' % (tag, r['pDay'], '시가' if r['pKind'] == 'o' else '종가', r['p0'], r['endDay'], r['pE'], '(장중 — 오늘 가격은 1% 안)' if live else ''), flush=True)
    return n


BK_IMG_ALL = "[...document.images].every(i => i.complete)"
BK_IMG_RETRY = """() => { const bad = [...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src'));
  bad.forEach(i => { const s = i.getAttribute('src'); i.src = s + (s.includes('?') ? '&' : '?') + 'retry=1'; });
  return bad.map(i => i.getAttribute('src')); }"""


BK_NET = []   # 표지 요청 실패·HTTP 오류 기록 (다시 불러올 때 원인을 함께 알림)


def bk_net_watch(page):
    def rf(q):
        if '/books/cover/' in q.url: BK_NET.append('%s %s' % (q.url.split('/books/cover/')[1][:40], q.failure))
    def rs(r):
        if '/books/cover/' in r.url and r.status >= 400: BK_NET.append('%s HTTP %d' % (r.url.split('/books/cover/')[1][:40], r.status))
    page.on('requestfailed', rf); page.on('response', rs)


def bk_img_settle(page, timeout):
    """자본가 서재 표지: 늦게 불러오기(lazy)를 풀고 모두 받을 때까지 기다림 → 안 열린 그림은 한 번만 다시 불러옴
    (실사이트에서 네트워크가 한 번 끊겨 생기는 거짓 실패 방지 — 2026-10-20 learn/cagr-start-point 1건. 파일이 정말 깨졌으면 다시 불러와도 0 이라 그대로 실패)
    → 다시 불러온 그림 주소 목록(알림용)"""
    page.evaluate("() => { document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); return true; }")
    try: page.wait_for_function(BK_IMG_ALL, timeout=timeout)
    except Exception: pass   # 아래 그림 크기 검사가 실패로 알림
    again = page.evaluate(BK_IMG_RETRY)
    if again:
        try: page.wait_for_function(BK_IMG_ALL, timeout=10000)
        except Exception: pass
        print('    알림: 처음에 안 열린 그림 %d개를 한 번 다시 불러옴 — %s · 원인 %s' % (len(again), ', '.join(again[:3]), '; '.join(BK_NET[-4:]) or '기록 없음'), flush=True)
    return again


def books_check(page, base, fail, local):
    """[BOOKS] 자본가 서재 /books/ (scripts/build_books.py · content/books/books.json)
    · 단계·책 수가 자료와 같음 · 표 줄 = 책 카드 · 책마다 저자·출판사·한줄평·이어 하기 · 단계 바로 가기가 실제 칸으로
    · 구매 링크: 쿠팡 단축 주소만 · rel=sponsored nofollow noopener · 하나라도 있으면 맨 위(첫 단계보다 앞)에 경제적 이해관계 문구 / 없으면 문구·단추 없음
    · '최저가' 표현 없음 · 애드센스·canonical·구조화 데이터(ItemList 책 수) · 사이트 안 링크가 실제 파일(로컬)
    · 투자 공부 글의 '이 글과 함께 읽으면 좋은 책' → 실제 책 칸 · 하단 사이트맵·홈에 자본가 서재 링크
    · 책 표지(scripts/fetch_book_covers.py → books/cover · content/books/covers.json): 단계마다 표지 책장(책 수 = 자료) · 카드 표지 · 글 아래 작은 표지가
      실제로 열림(그림 크기 > 0) · 주소 = 그 책 파일 · alt 에 책 제목 · 보이는 크기(PC 카드 140px↑ · 책장 100px↑ / 320px 폭 카드 90px↑ · 책장 75px↑)
      · 표지 목록에 없는 책은 실패가 아니라 알림(표지 갱신 Actions 가 받아 오는 사이) — 목록에 있는데 그림이 안 열리면 실패
      · 표지를 누르면 구매 링크(링크 있는 책만) — 단추와 같은 형식·rel"""
    src = json.load(open(os.path.join(ROOT, 'content', 'books', 'books.json'), encoding='utf-8'))
    n_st, n_bk, n_cp = len(src['stages']), len(src['books']), sum(1 for b in src['books'] if b.get('cp'))
    cvp = os.path.join(ROOT, 'content', 'books', 'covers.json')
    cvl = json.load(open(cvp, encoding='utf-8')).get('covers', {}) if os.path.isfile(cvp) else {}
    has_cv = {b['id'] for b in src['books'] if b['id'] in cvl and os.path.isfile(os.path.join(ROOT, 'books', 'cover', b['id'] + '.webp'))}
    titles = {b['id']: b['title'] for b in src['books']}
    page.set_viewport_size({'width': 1280, 'height': 900})
    bk_net_watch(page)
    page.goto(base + 'books/', wait_until='load'); page.wait_for_timeout(300)
    bk_img_settle(page, 20000)
    r = page.evaluate("""() => {
      const q = s => [...document.querySelectorAll(s)], first = document.querySelector('.bk-stage'), disc = document.getElementById('bk-disc');
      const ld = q('script[type="application/ld+json"]').map(s => { try { return JSON.parse(s.textContent); } catch (e) { return 'ERR'; } }).flat();
      const il = (ld.find(x => x && x['@type'] === 'CollectionPage') || {}).mainEntity || {};
      return { h1: (document.querySelector('h1') || {}).textContent || '', stages: q('.bk-stage').length, cards: q('.bk-card').length, rows: q('.bk-tbl tbody tr').length,
        empty: q('.bk-card').filter(c => !c.querySelector('h3').textContent.trim() || !c.querySelector('.bk-by').textContent.trim() || c.querySelector('.bk-line').textContent.trim().length < 20 || c.querySelector('.bk-use').textContent.trim().length < 20).map(c => c.id),
        steps: q('.bk-steps a').map(a => a.getAttribute('href')).filter(h => !document.querySelector(h)), nsteps: q('.bk-steps a').length,
        rowlinks: q('.bk-tbl a.bk-row').map(a => a.getAttribute('href')).filter(h => !document.querySelector(h)),
        buys: q('a[href*="coupang"]').map(a => [a.getAttribute('href'), a.getAttribute('rel'), a.getAttribute('target'), a.className]),
        shelf: q('.bk-stage').map(s => s.querySelectorAll('.bk-shelf li').length),
        simgs: q('.bk-shelf a').map(a => { const i = a.querySelector('img'); return [a.getAttribute('href').slice(3), i ? i.getAttribute('src') : null, i ? i.naturalWidth : 0, i ? i.alt : '', i ? Math.round(i.getBoundingClientRect().width) : 0]; }),
        cimgs: q('.bk-card').map(c => { const i = c.querySelector('.bk-cover img'); return [c.id.slice(2), i ? i.getAttribute('src') : null, i ? i.naturalWidth : 0, i ? i.alt : '', i ? Math.round(i.getBoundingClientRect().width) : 0, !!c.querySelector('.bk-rk')]; }),
        disc: disc ? { t: disc.textContent, before: !!first && !!(disc.compareDocumentPosition(first) & Node.DOCUMENT_POSITION_FOLLOWING), vis: !!disc.offsetParent } : null,
        cheap: /최저가/.test(document.body.innerText), ads: !!document.querySelector('script[src*="adsbygoogle.js?client=ca-pub-8051182229751523"]'),
        canon: (document.querySelector('link[rel=canonical]') || {}).href || '', types: ld.map(x => x && x['@type']), items: (il.itemListElement || []).length,
        links: q('a[href^="/"]').map(a => a.getAttribute('href').split('#')[0]) };
    }""")
    if '자본가 서재' not in r['h1']: fail('books/', '제목(h1) 이상: ' + r['h1'][:40])
    if r['stages'] != n_st or r['cards'] != n_bk or r['rows'] != n_bk: fail('books/', '단계 %d·책 카드 %d·표 줄 %d (자료 %d단계 %d권)' % (r['stages'], r['cards'], r['rows'], n_st, n_bk))
    if r['empty']: fail('books/', '저자·한줄평·이어 하기가 비었거나 너무 짧은 책: %s' % r['empty'][:5])
    if r['nsteps'] != n_st or r['steps'] or r['rowlinks']: fail('books/', '단계 바로 가기·표 링크가 없는 칸을 가리킴: %s %s' % (r['steps'], r['rowlinks'][:3]))
    n_cvl = sum(1 for b in src['books'] if b.get('cp') and b['id'] in has_cv)
    nb = sum(1 for b in r['buys'] if b[3] == 'bk-buy'); nc = sum(1 for b in r['buys'] if b[3] == 'bk-cvl')
    if nb != n_cp or nc != n_cvl or len(r['buys']) != n_cp + n_cvl:
        fail('books/', '구매 링크: 단추 %d·표지 %d·전체 %d개 (자료의 링크 %d개 · 표지 있는 것 %d개)' % (nb, nc, len(r['buys']), n_cp, n_cvl))
    bad = [b for b in r['buys'] if not re.match(r'^https://link\.coupang\.com/a/[A-Za-z0-9]+$', b[0] or '') or b[1] != 'sponsored nofollow noopener' or b[2] != '_blank']
    if bad: fail('books/', '구매 링크 형식·rel 이상: %s' % bad[:3])
    if n_cp and not (r['disc'] and r['disc']['before'] and r['disc']['vis'] and '쿠팡 파트너스' in r['disc']['t'] and '수수료' in r['disc']['t']):
        fail('books/', '구매 링크가 있는데 맨 위에 경제적 이해관계 문구가 없음(공정위 지침 — 제목 또는 첫 부분): %s' % r['disc'])
    if not n_cp and r['disc']: fail('books/', '구매 링크가 없는데 제휴 문구가 보임')
    # 책 표지
    want_n = [sum(1 for b in src['books'] if b['stage'] == s['id']) for s in src['stages']]
    if r['shelf'] != want_n: fail('books/', '단계별 표지 책장 권수 %s (자료 %s)' % (r['shelf'], want_n))
    for kind, rows, minw in (('책장', r['simgs'], 100), ('카드', r['cimgs'], 140)):
        for x in rows:
            bid, s_, nw, alt, w = x[:5]
            if bid in has_cv:
                if not (s_ or '').startswith('/books/cover/%s.webp?v=' % bid) or nw <= 0 or titles.get(bid, '?') not in alt or w < minw:
                    fail('books/', '%s 표지 이상 %s: 주소 %s · 그림 너비 %s · alt %r · 보이는 너비 %dpx(%dpx 이상)' % (kind, bid, s_, nw, alt[:30], w, minw))
            elif s_:
                fail('books/', '%s: 표지 목록에 없는 책 %s 에 그림 %s' % (kind, bid, s_))
        if kind == '카드' and any(x[0] in has_cv and not x[5] for x in rows): fail('books/', '카드 표지에 순위 표시가 없음')
    miss = [b['id'] for b in src['books'] if b['id'] not in has_cv]
    if miss: print('    알림: 표지가 아직 없는 책 %d권(순위 숫자 상자로 대신) — %s' % (len(miss), ', '.join(miss[:6])), flush=True)
    if r['cheap']: fail('books/', "'최저가' 표현이 있음 (도서정가제 — 확인할 수 없는 표현)")
    if not r['ads'] or not r['canon'].endswith('/books/') or 'CollectionPage' not in r['types'] or 'BreadcrumbList' not in r['types'] or r['items'] != n_bk:
        fail('books/', '애드센스·canonical·구조화 데이터 이상: ads %s · %s · %s · 목록 %d' % (r['ads'], r['canon'], r['types'], r['items']))
    if local:
        for h in sorted(set(r['links'])):
            f = os.path.join(ROOT, h.strip('/'), 'index.html') if h.endswith('/') else os.path.join(ROOT, h.lstrip('/'))
            if h != '/' and not os.path.isfile(f): fail('books/', '깨진 링크 ' + h)
    for w in (320, 390):   # 휴대폰 폭: 넘침 없음 (표는 가로 스크롤 상자 안) · 표지가 너무 작아지지 않음
        page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(150)
        o = page.evaluate(OVERFLOW_JS)
        if o['sw'] > o['vw'] + 1 or o['out']: fail('books/', '%dpx 넘침 %s' % (w, o['out'][:3]))
        sz = page.evaluate("[Math.min(...[...document.querySelectorAll('.bk-shelf img')].map(i => i.getBoundingClientRect().width), 999), "
                           "Math.min(...[...document.querySelectorAll('.bk-cover img')].map(i => i.getBoundingClientRect().width), 999)]")
        if has_cv and (sz[0] < 75 or sz[1] < 90): fail('books/', '%dpx 폭에서 표지가 너무 작음: 책장 %.0fpx · 카드 %.0fpx (75·90px 이상)' % (w, sz[0], sz[1]))
    page.set_viewport_size({'width': 1280, 'height': 900})
    # 투자 공부 글 → 책 칸
    ids = {b['id'] for b in src['books']}
    rel = sorted({a for b in src['books'] for a in b.get('learn', [])})
    for slug in rel[:4]:
        page.goto(base + 'learn/' + slug + '/', wait_until='load'); page.wait_for_timeout(100)
        hs = page.evaluate("[...document.querySelectorAll('a[href^=\"/books/#b-\"]')].map(a => a.getAttribute('href').slice(10))")
        want = [b['id'] for b in src['books'] if slug in b.get('learn', [])][:4]
        if hs != want or any(h not in ids for h in hs): fail('learn/' + slug, "'이 글과 함께 읽으면 좋은 책' 이상: %s (기대 %s)" % (hs, want))
        bk_img_settle(page, 15000)
        th = page.evaluate("[...document.querySelectorAll('a[href^=\"/books/#b-\"]')].map(a => { const i = a.querySelector('img'); return [a.getAttribute('href').slice(10), i ? i.naturalWidth : -1]; })")
        badt = [x for x in th if (x[0] in has_cv) != (x[1] > 0)]
        if badt: fail('learn/' + slug, "'함께 읽으면 좋은 책' 작은 표지 이상(-1 = 그림 없음 · 0 = 안 열림): %s" % badt)
    page.goto(base + 'learn/', wait_until='load'); page.wait_for_timeout(100)
    if not page.evaluate("!!document.querySelector('.box a[href=\"/books/\"]')"): fail('learn/', '투자 공부 목록에 자본가 서재 안내가 없음')
    page.goto(base + 'compound/', wait_until='load'); page.wait_for_timeout(200)
    t = page.evaluate("(document.querySelector('.sf-map .sf-learn') || {}).innerText || ''")
    if '자본가 서재' not in t: fail('compound/', '하단 사이트맵 투자 공부 열에 자본가 서재가 없음')
    page.goto(base, wait_until='load'); page.wait_for_timeout(200)
    if not page.evaluate("!!document.querySelector('.learn-home a[href=\"books/\"]')"): fail('', '홈 투자 공부 칸에 자본가 서재 링크가 없음')
    print('    자본가 서재: %d단계 · %d권 · 표지 %d권 · 구매 링크 %d개' % (n_st, n_bk, len(has_cv), n_cp), flush=True)


BOARD_OV_JS = OVERFLOW_JS


def board_check(ctx, base, fail, local, attach):
    """[COMMUNITY] 건의 게시판 /suggest/ — 실제 Worker 코드(worker/src/*.js)를 node:sqlite 로 띄운 가짜 서버(tests/worker_board_test.mjs --serve)에
    이 검사 탭의 workers.dev 요청을 모두 보냄 → 실제 회원 자료·게시판·방문자 수는 건드리지 않음 (실사이트 검사도 같음)
    · 손님 목록 · 회원 글쓰기(바로 전 화면 미리 고름·임시 저장·검사 문구·HTML 글자 그대로·주소 링크·기기 정보) · 댓글 · 공감(다른 회원) · 비밀글 · 관리자(상태·운영자 답변·답변 대기)
    · 휴대폰 폭에서 목록·글·글쓰기 화면 넘침 없음 · 실사이트는 먼저 진짜 Worker 로 목록이 열리는지(D1 표 배포 확인)"""
    if not shutil.which('node'):
        fail('suggest', 'node 가 없어 건의 게시판 화면 검사를 못 함'); return
    if not local:   # 진짜 Worker(배포본)로 손님 목록이 열리는지 — 읽기만
        pg = ctx.new_page(); errs0 = []
        pg.on('pageerror', lambda e: errs0.append(str(e)))
        try:
            pg.goto(base + 'suggest/', wait_until='load', timeout=60000)
            pg.wait_for_function("document.querySelector('#sg-items .sg-list, #sg-root .sg-empty b') && !document.querySelector('#sg-items .sg-loading')", timeout=30000)
            t = pg.evaluate("document.getElementById('sg-root').innerText")
            if '불러오지 못했습니다' in t: fail('suggest', '실제 Worker 로 게시판 목록을 불러오지 못함: ' + t[:120])
            if errs0: fail('suggest', '스크립트 오류(실제 Worker): ' + errs0[0][:160])
        except Exception as e:
            fail('suggest', '실제 Worker 목록 확인 오류: ' + str(e)[:160])
        finally:
            pg.close()
    origin = re.match(r'^(https?://[^/]+)', base).group(1)
    node = subprocess.Popen(['node', os.path.join(ROOT, 'tests', 'worker_board_test.mjs'), '--serve', '0', origin], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        line = node.stdout.readline()
        if not line.startswith('{'):
            fail('suggest', '게시판 가짜 서버를 못 띄움 (node:sqlite — Node 22.13+ 필요): ' + (line + node.stderr.read(300))[:200]); return
        info = json.loads(line); npt = info['port']; TK = info['tokens']
        calls = []

        def wk(route):
            q = route.request
            path = re.sub(r'^https?://[^/]+', '', q.url)
            h = {k: v for k, v in q.headers.items() if k.lower() in ('origin', 'authorization', 'content-type', 'user-agent')}
            body = q.post_data_buffer if q.method not in ('GET', 'HEAD', 'OPTIONS') else None
            rq = urllib.request.Request('http://127.0.0.1:%d' % npt + path, data=body, method=q.method, headers=h)
            try:
                r = urllib.request.urlopen(rq, timeout=20); st, hd, bd = r.status, dict(r.headers), r.read()
            except urllib.error.HTTPError as e:
                st, hd, bd = e.code, dict(e.headers), e.read()
            calls.append((q.method, path.split('?')[0], st))
            route.fulfill(status=st, headers=hd, body=bd)
        for o in ctx.pages:   # 같은 출처의 다른 탭(무한매수법·VR 기록 화면 등)은 dc_auth 바뀜(storage 이벤트)에 반응해 진짜 Worker 에 가짜 토큰을 보내고 401 → 로그아웃시킴 → 비워 둠 (72루틴 검사와 같은 이유)
            try: o.goto('about:blank')
            except Exception: pass
        pg = ctx.new_page(); perr = []
        pg.on('pageerror', lambda e: perr.append(str(e)))
        pg.on('console', lambda m: perr.append(m.text) if m.type == 'error' and not m.text.startswith('Failed to load resource') else None)   # 손님 비밀글 403 처럼 일부러 받는 오류 응답의 브라우저 알림은 뺌(응답 코드는 calls 로 따로 확인)
        pg.route(re.compile(r'^https://[^/]*workers\.dev/.*'), wk)

        def login(who, uid, nick, admin=False):
            pg.evaluate("a => localStorage.setItem('dc_auth', JSON.stringify({ token: a[0], exp: 4102444800, user: { id: a[1], nick: a[2], admin: a[3] } }))", [TK[who], uid, nick, admin])

        step = ['시작']

        def ready(sel, ms=30000):
            step[0] = '%s 기다림 (%s)' % (sel, pg.url.replace(base, '/'))
            pg.wait_for_selector(sel, timeout=ms)
            pg.wait_for_timeout(200)

        def wide(where):
            for w in (320, 390):
                pg.set_viewport_size({'width': w, 'height': 900}); pg.wait_for_timeout(150)
                r = pg.evaluate(BOARD_OV_JS)
                if r['sw'] > r['vw'] + 1 or r['out']: fail('suggest', '%s %dpx 넘침 (문서 %d) %s' % (where, w, r['sw'], r['out'][:3]))
            pg.set_viewport_size({'width': 1280, 'height': 900})
        pg.set_viewport_size({'width': 1280, 'height': 900})
        pg.goto(base + 'suggest/', wait_until='load'); pg.evaluate("() => { localStorage.removeItem('dc_auth'); localStorage.removeItem('dc_sg_draft'); }")
        # ── 손님 목록
        pg.goto(base + 'suggest/', wait_until='load'); ready('#sg-items .sg-empty')
        g = pg.evaluate("""() => ({ empty: document.querySelector('#sg-items .sg-empty').innerText, write: document.getElementById('sg-write').innerText,
            stats: document.querySelectorAll('#sg-stats .sg-stat').length, cats: document.querySelectorAll('#sg-cats .sg-chip').length,
            nav: [...document.querySelectorAll('#mainNav > .tab-group')].map(x => x.id).slice(-2).join(','), drop: !!document.querySelector('#grp-community-drop #drop-suggest'),
            act: document.getElementById('grp-community-btn').classList.contains('has-active'), save: !!document.getElementById('dca-save') })""")
        if '아직 올라온 글이 없습니다' not in g['empty']: fail('suggest', '빈 목록 안내 이상: ' + g['empty'][:60])
        if g['write'].strip() != '로그인하고 글쓰기': fail('suggest', '손님 글쓰기 단추 글자 이상: ' + g['write'])
        if g['stats'] != 4 or g['cats'] != 4: fail('suggest', '처리 상태 %d개·분류 %d개 (기대 4·4 — 손님은 내 글 없음)' % (g['stats'], g['cats']))
        if g['nav'] != 'grp-passive,grp-community' or not g['drop'] or not g['act']: fail('suggest', "상단 메뉴 '커뮤니티'(불로소득 바로 뒤 · 건의 게시판 · 선택 표시) 이상: %s" % g)
        if g['save']: fail('suggest', "게시판에 '내 저장함에 저장' 단추가 붙음")
        wide('손님 목록')
        # ── 회원 5(홍길동): 글쓰기 — 바로 전 화면(연봉 계산기) 미리 고름 · 검사 문구 · 임시 저장
        login('a', 5, '홍길동')
        pg.goto(base + 'suggest/?w=new', wait_until='load', referer=base + 'salary/'); ready('#sg-wform')
        if pg.evaluate("document.getElementById('sg-page').value") != 'salary': fail('suggest', "글쓰기 '관련 화면'에 바로 전 화면(salary)이 미리 골라지지 않음: %r" % pg.evaluate("document.getElementById('sg-page').value"))
        wide('글쓰기')
        pg.click('#sg-wsend'); pg.wait_for_timeout(200)
        if '분류를 골라' not in pg.evaluate("document.getElementById('sg-wmsg').innerText"): fail('suggest', '분류 없이 올리기 → 안내가 없음')
        TITLE = '<img src=x onerror=window.__xss=1>연봉 계산기 0원'
        pg.click('[data-wcat="bug"]'); pg.fill('#sg-title', TITLE); pg.fill('#sg-body', '연봉 5,000만원을 넣으면\n실수령액이 0원입니다. https://d-capitalism.com/salary/ 참고')
        pg.wait_for_timeout(500)
        d = pg.evaluate("JSON.parse(localStorage.getItem('dc_sg_draft') || 'null')")
        if not d or d.get('title') != TITLE or d.get('cat') != 'bug': fail('suggest', '쓰던 글 임시 저장이 안 됨: %r' % d)
        pg.reload(wait_until='load'); ready('#sg-wform')
        if pg.evaluate("document.getElementById('sg-title').value") != TITLE: fail('suggest', '새로 고친 뒤 쓰던 글이 돌아오지 않음')
        pg.click('#sg-wsend'); pg.wait_for_function("/[?&]p=\\d+/.test(location.search) && document.querySelector('#sg-pv')", timeout=20000); pg.wait_for_timeout(300)
        v = pg.evaluate("""() => ({ url: location.search, ttl: document.querySelector('.sg-v-ttl').textContent, img: document.querySelectorAll('#sg-pv img').length, xss: !!window.__xss,
            a: [...document.querySelectorAll('#sg-pv .sg-body a')].map(a => [a.getAttribute('href'), a.rel, a.target]), info: !!document.querySelector('#sg-pv .sg-info'),
            page: (document.querySelector('.sg-v-meta a') || {}).textContent || '', vote: document.getElementById('sg-vote').disabled, draft: localStorage.getItem('dc_sg_draft') })""")
        if v['ttl'] != TITLE or v['img'] or v['xss']: fail('suggest', '제목의 HTML 이 글자 그대로가 아님(스크립트 끼워 넣기 위험): %r' % v)
        if v['a'] != [['https://d-capitalism.com/salary/', 'nofollow ugc noopener noreferrer', '_blank']]: fail('suggest', '본문 주소 링크 이상: %r' % v['a'])
        if not v['info'] or '연봉' not in v['page'] or not v['vote'] or v['draft']: fail('suggest', '글 보기(기기 정보·관련 화면·내 글 공감 막음·임시 저장 지움) 이상: %r' % v)
        pid = re.search(r'p=(\d+)', v['url']).group(1)
        pg.fill('#sg-cbody', '크롬에서도 같습니다'); pg.click('#sg-csend')
        pg.wait_for_function("document.querySelectorAll('.sg-cmt').length === 1", timeout=20000)
        wide('글 보기')
        pg.click('[data-act="list"]'); ready('#sg-items .sg-item')
        L = pg.evaluate("""() => ({ n: document.querySelectorAll('#sg-items .sg-item').length, t: document.querySelector('#sg-items .sg-item').innerText,
            open: document.querySelector('[data-st="open"] b').textContent, mine: !!document.querySelector('[data-mine]'), w: document.getElementById('sg-write').innerText.trim() })""")
        if L['n'] != 1 or '[1]' not in L['t'] or '내 글' not in L['t'] or '홍*동' not in L['t'] or L['open'] != '1' or not L['mine'] or L['w'] != '글쓰기':
            fail('suggest', '회원 목록 이상(댓글 수·내 글·가린 닉네임·접수 1): %r' % L)
        wide('회원 목록')
        # ── 회원 6(김철수): 공감 · 비밀글
        login('b', 6, '김철수')
        pg.goto(base + 'suggest/?p=' + pid, wait_until='load'); ready('#sg-vote')
        if pg.evaluate("!!document.querySelector('#sg-pv .sg-info')"): fail('suggest', '다른 회원에게 기기 정보가 보임')
        pg.click('#sg-vote'); pg.wait_for_timeout(1200)
        pg.reload(wait_until='load'); ready('#sg-vote')
        r = pg.evaluate("[document.getElementById('sg-vote').getAttribute('aria-pressed'), document.getElementById('sg-vn').textContent]")
        if r != ['true', '1']: fail('suggest', '공감 누른 뒤 다시 열면 공감 1·눌림 표시 기대: %r' % r)
        pg.goto(base + 'suggest/?w=new', wait_until='load'); ready('#sg-wform')
        pg.click('[data-wcat="etc"]'); pg.fill('#sg-title', '내 계정 기록 문의'); pg.fill('#sg-body', '비밀 내용입니다 12345'); pg.check('#sg-secret')
        pg.click('#sg-wsend'); pg.wait_for_function("document.querySelector('#sg-pv')", timeout=20000)
        sid = re.search(r'p=(\d+)', pg.evaluate('location.search')).group(1)
        # ── 손님: 비밀글은 목록에서 제목 숨김 · 열면 안내
        pg.evaluate("localStorage.removeItem('dc_auth')")
        pg.goto(base + 'suggest/', wait_until='load'); ready('#sg-items .sg-item')
        t = pg.evaluate("document.getElementById('sg-items').innerText")
        if '비밀글입니다' not in t or '내 계정 기록 문의' in t: fail('suggest', '손님 목록에 비밀글 제목이 보임')
        pg.goto(base + 'suggest/?p=' + sid, wait_until='load'); ready('#sg-root .sg-empty b')
        if '글쓴이와 운영자만' not in pg.evaluate("document.querySelector('#sg-root .sg-empty b').textContent"): fail('suggest', '손님이 비밀글을 열 때 안내 이상')
        # ── 관리자: 처리 상태 · 운영자 답변 · 답변 대기
        login('admin', 2, '현경흠', True)
        pg.goto(base + 'suggest/?p=' + pid, wait_until='load'); ready('#sg-st')
        pg.evaluate("() => { const s = document.getElementById('sg-st'); s.value = 'done'; s.dispatchEvent(new Event('change', { bubbles: true })); }")
        pg.wait_for_function("document.querySelector('#sg-pv .sg-tag.s-done')", timeout=20000)
        pg.fill('#sg-cbody', '확인했습니다. 고쳐서 반영했어요.'); pg.click('#sg-csend')
        pg.wait_for_function("document.querySelectorAll('.sg-cmt.admin').length === 1", timeout=20000)
        a = pg.evaluate("""() => ({ tag: document.querySelector('.sg-cmt.admin .sg-tag.staff').textContent, nick: document.querySelector('.sg-v-meta').innerText })""")
        if a['tag'] != '운영자 답변' or '홍길동' not in a['nick'] or '회원 5' not in a['nick']: fail('suggest', '관리자 글 보기(운영자 답변·전체 닉네임·회원 번호) 이상: %r' % a)
        pg.click('[data-act="list"]'); ready('#sg-items .sg-item')
        a = pg.evaluate("""() => ({ wait: (document.querySelector('[data-wait] em') || {}).textContent, done: document.querySelector('[data-st="done"] b').textContent,
            ans: document.getElementById('sg-items').innerText.includes('운영자 답변') })""")
        if a != {'wait': '1', 'done': '1', 'ans': True}: fail('suggest', '관리자 목록(답변 대기 1 = 비밀글 · 완료 1 · 운영자 답변 표시) 이상: %r' % a)
        if perr: fail('suggest', '게시판 화면 스크립트 오류: ' + perr[0][:160])
        bad = [c for c in calls if c[2] >= 400 and not (c[0] == 'GET' and c[1] == '/board/' + sid and c[2] == 403)]
        if bad: fail('suggest', '게시판 서버 오류 응답(손님 비밀글 403 말고): %r' % bad[:4])
        print('    건의 게시판: %s' % ' → '.join('%s %s %d' % c for c in calls if c[1].startswith('/board'))[:300], flush=True)
    except Exception as e:
        try:
            now = pg.evaluate("(document.getElementById('sg-root') || document.body).innerText.slice(0, 160)")
        except Exception:
            now = '?'
        fail('suggest', '건의 게시판 화면 검사 오류 — %s: %s · 화면: %s · 요청: %s' % (step[0] if 'step' in dir() else '?', str(e).splitlines()[0][:120], now.replace('\n', ' '), calls[-4:] if 'calls' in dir() else []))
    finally:
        try:
            pg.evaluate("() => { localStorage.removeItem('dc_auth'); localStorage.removeItem('dc_sg_draft'); }"); pg.close()
        except Exception:
            pass
        node.terminate()


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


MHZ_K = "const zf = cv.currentCSSZoom > 0 ? cv.currentCSSZoom : r.width / cv.offsetWidth;"   # 화면 px ÷ CSS px — 정확한 배율 먼저(offsetWidth 는 정수 반올림)
MHZ_TIP = """(cv) => { const c = Chart.getChart(cv), r = cv.getBoundingClientRect(), a = c.tooltip.getActiveElements(); """ + MHZ_K + """ return a.length ? Math.abs(r.left + a[0].element.x * zf - window.__mx) : null; }"""
MHZ_GEO = """(cv) => { const c = Chart.getChart(cv), r = cv.getBoundingClientRect(); """ + MHZ_K + """ return { L: r.left + c.chartArea.left * zf, R: r.left + c.chartArea.right * zf, T: r.top + c.chartArea.top * zf, B: r.top + c.chartArea.bottom * zf, n: c.data.labels.length }; }"""
MHZ_DATE = """([cv, px]) => { const c = Chart.getChart(cv), r = cv.getBoundingClientRect(); """ + MHZ_K + """ const i = Math.round(c.scales.x.getValueForPixel((px - r.left) / zf)); return c.data.labels[Math.max(0, Math.min(c.data.labels.length - 1, i))]; }"""


def mh_zoom_check(pg, base, path, fail):
    """무한매수법 기록·72루틴 화면 '글자 크기'(뿌리 요소 CSS zoom) 130% 에서 마우스 정확도 (2026-10-19 — 툴팁 최대 118px·크게 보기 307px 어긋남 · ⋮ 메뉴가 단추에서 떨어져 뜸 · 크게 보기 휠 중심·끌어 고르기 어긋남)
       그래프 툴팁 점 = 마우스 아래(브라우저가 받은 좌표로 견줌) · ⋮ 메뉴 = 단추 바로 아래 · 72루틴 크게 보기: 툴팁 · 휠 확대·축소(여러 자리·이어서) 뒤 마우스 아래 날짜 그대로 · 끌어 고른 구간 = 끈 자리의 날짜 · 고르기 상자 = 마우스 자리 (크게 보기 마우스 자리는 정수 px — 2026-10-21)"""
    where, t72 = ('t72' if path.startswith('72') else 'muhan'), path.startswith('72')
    keys = ['r72-store', 'r72-fontScale'] if t72 else ['muhan4-store', 'muhan4-fontScale']
    vp0 = pg.viewport_size; pg.set_viewport_size({'width': 1280, 'height': 900})   # 마우스를 쓰는 PC 폭 — 앞 검사가 바꿔 둔 폭(휴대폰 430 등)과 무관하게 · 끝나면 되돌림
    pg.goto(base + path, wait_until='load'); pg.evaluate("(ks) => ks.forEach(k => localStorage.removeItem(k))", keys)
    pg.goto('about:blank'); pg.goto(base + path, wait_until='load'); pg.wait_for_timeout(1500)
    pg.evaluate("(t72) => { window.__D = t72 ? window.T72debug : window.MHdebug; window.__M = __D.MH; document.addEventListener('mousemove', e => { window.__mx = e.clientX; }, true); }", t72)
    try:
        def start(cap):
            if pg.locator('[data-in="su:cap"]').count():
                pg.fill('[data-in="su:cap"]', cap); pg.wait_for_timeout(100); pg.click('[data-act="su-start"]')
        start('20000')
        pg.wait_for_function("() => __M.market && Object.values(__M.market).some(m => m && m.prices && m.prices.length) && !__M.loading", timeout=90000)
        pg.wait_for_function("() => { const c = document.querySelector('canvas[data-chart=close]'); return c && Chart.getChart(c); }", timeout=60000)
        pg.evaluate("() => { __M.menu = true; __D.render(); }"); pg.wait_for_timeout(100)   # 세션 탭(⋮)은 세션 2개부터
        pg.click('.mh-menu [data-act="ses-add"]'); pg.wait_for_timeout(300); start('10000'); pg.wait_for_timeout(2500)
        pg.evaluate("() => { __M.menu = false; __M.fontScale = 1.3; __D.render(); }"); pg.wait_for_timeout(800)
        if pg.evaluate("() => document.querySelector('#mh-root, #t7-root').style.zoom") != '1.3':
            fail(where, '글자 크기 130% 가 뿌리 요소 zoom 으로 걸리지 않음 — 이 검사의 전제가 바뀜'); return

        def tips(sel, name):
            cv = pg.locator(sel).first; cv.evaluate("e => e.scrollIntoView({ block: 'center' })"); pg.wait_for_timeout(200)   # 화면 가운데로 — 아래 가장자리의 떠 있는 단추에 가리지 않게
            h = cv.element_handle(); g = pg.evaluate(MHZ_GEO, h); y = (g['T'] + g['B']) / 2; step = (g['R'] - g['L']) / max(1, g['n'] - 1); gaps = []
            for f in (0.05, 0.5, 0.95):
                x = g['L'] + (g['R'] - g['L']) * f
                if not pg.evaluate("([cv, x, y]) => document.elementFromPoint(x, y) === cv", [h, x, y]):
                    fail(where, '글자 크기 130%%: %s 의 %d%% 지점이 다른 요소에 가려짐 — 검사 자리 확인 필요' % (name, f * 100)); gaps.append(-1); continue
                pg.mouse.move(x, y); pg.wait_for_timeout(80); gaps.append(pg.evaluate(MHZ_TIP, h))
            pg.mouse.move(2, 2)
            if -1 in gaps: return h, g, y
            if not all(v is not None and v <= step / 2 + 0.05 for v in gaps):
                fail(where, '글자 크기 130%%: %s 툴팁 점이 마우스 아래가 아님 (차이 %s px · 한 칸 %.2f px)' % (name, [None if v is None else round(v, 2) for v in gaps], step))
            return h, g, y
        tips('canvas[data-chart=close]', '종가 그래프')
        sm = pg.locator('[data-act="ses-menu"]').first; sm.scroll_into_view_if_needed(); bb = sm.bounding_box(); sm.click(); pg.wait_for_timeout(200)
        pb = pg.locator('.mh-pop').bounding_box(); bot = bb['y'] + bb['height']
        if not pb or not (bot - 1 <= pb['y'] <= bot + 10) or abs(pb['x'] - bb['x']) > 2:
            fail(where, '글자 크기 130%%: ⋮ 세션 메뉴가 단추 바로 아래가 아님 (단추 아래 %.1f · 왼쪽 %.1f → 메뉴 %s)' % (bot, bb['x'], pb and (round(pb['y'], 1), round(pb['x'], 1))))
        pg.click('.mh-overlay'); pg.wait_for_timeout(150)
        if t72:
            ob = pg.locator('[data-act="btz-open"]').first; ob.scroll_into_view_if_needed(); ob.click()
            pg.wait_for_function("() => { const c = document.querySelector('canvas[data-chart=btz]'); return c && Chart.getChart(c); }", timeout=60000); pg.wait_for_timeout(500)
            h, g, y = tips('canvas[data-chart=btz]', '크게 보기 그래프')
            # 마우스 자리는 정수 px — 실제 마우스·휠 사건의 clientX 는 정수라(브라우저가 반올림) 소수 자리로 재면 눈금 사이 절반에서 어느 날인지 갈림
            # 휠: 여러 자리에서 확대·축소를 이어서 — 마우스 아래 날이 그대로 (구간이 자료 끝에 닿은 경우는 맞출 수 없어 뺌 · 2026-10-21 예전 코드는 0.05·0.2 자리에서 2~4주 어긋남)
            y = round(y)
            for fr, dy in ((0.05, -400), (0.2, -400), (0.8, -400), (0.5, 250), (0.33, -300), (0.93, 150)):
                if dy == -400:   # 전체에서 새로 확대 (나머지는 앞 상태에서 이어서 확대·축소)
                    pg.evaluate("() => { const b = document.querySelector('[data-act=\"btz-per\"][data-v=\"0\"]'); if (b) b.click(); }"); pg.wait_for_timeout(400)
                h = pg.locator('canvas[data-chart=btz]').first.element_handle(); g = pg.evaluate(MHZ_GEO, h)
                x = round(g['L'] + (g['R'] - g['L']) * fr); pg.mouse.move(x, y); pg.wait_for_timeout(60)
                d0 = pg.evaluate(MHZ_DATE, [h, x]); pg.mouse.wheel(0, dy); pg.wait_for_timeout(500)
                d1 = pg.evaluate(MHZ_DATE, [pg.locator('canvas[data-chart=btz]').first.element_handle(), x])
                st = pg.evaluate("() => { const B = T72debug.btz; return [B.a, B.b, B.W ? B.W.d.length : 0]; }")
                if d0 != d1 and not (st[0] <= 0 or st[1] >= st[2] - 1):
                    fail(where, '글자 크기 130%%: 크게 보기 휠 %s 뒤 마우스 아래 날짜가 바뀜 (%d%% 자리 %s → %s)' % ('확대' if dy < 0 else '축소', fr * 100, d0, d1))
            pg.evaluate("() => { const b = document.querySelector('[data-act=\"btz-per\"][data-v=\"0\"]'); if (b) b.click(); }"); pg.wait_for_timeout(500)
            h = pg.locator('canvas[data-chart=btz]').first.element_handle(); g = pg.evaluate(MHZ_GEO, h)
            x0, x1 = round(g['L'] + (g['R'] - g['L']) * 0.3), round(g['L'] + (g['R'] - g['L']) * 0.7)
            want = [pg.evaluate(MHZ_DATE, [h, x0]), pg.evaluate(MHZ_DATE, [h, x1])]
            pg.mouse.move(x0, y); pg.mouse.down()
            for i in range(1, 11):
                pg.mouse.move(x0 + (x1 - x0) * i / 10, y); pg.wait_for_timeout(15)
            sb = pg.locator('.mh-btz-sel').bounding_box(); pg.mouse.up(); pg.wait_for_timeout(600)
            got = pg.evaluate("(cv) => { const c = Chart.getChart(cv); return [c.data.labels[0], c.data.labels[c.data.labels.length - 1]]; }", pg.locator('canvas[data-chart=btz]').first.element_handle())
            if got != want or not sb or abs(sb['x'] - x0) > 2 or abs(sb['x'] + sb['width'] - x1) > 2:
                fail(where, '글자 크기 130%%: 크게 보기 끌어 고르기 어긋남 (끈 자리 %s → 고른 구간 %s · 상자 %s · 마우스 %s)' % (want, got, sb and [round(sb['x'], 1), round(sb['x'] + sb['width'], 1)], [round(x0, 1), round(x1, 1)]))
    finally:
        pg.evaluate("(ks) => { try { if (window.__M) { __M.fontScale = 1; __M.sheet = null; } } catch (e) {} ks.forEach(k => localStorage.removeItem(k)); }", keys)
        pg.goto('about:blank')
        if vp0: pg.set_viewport_size(vp0)


APR_JS = """async () => {
  const W = ms => new Promise(r => setTimeout(r, ms)), $ = q => document.querySelector(q), R = [], ok = (name, c, info) => R.push({ name, ok: !!c, info });
  for (let i = 0; i < 160 && !(window.APdebug && APdebug.S.rows && document.querySelector('#ap-body tr.dv-row')); i++) await W(250);
  if (!window.APdebug || !APdebug.S.rows) return [{ name: '자료를 불러오지 못함', ok: false }];
  const S = APdebug.S, all = S.rows, N = all.length, PER = 50;
  const ord = a => a.slice().sort((x, y) => y.p - x.p || (y.d < x.d ? -1 : y.d > x.d ? 1 : 0)).slice(0, PER).map(r => r.k);   // 실거래가순 첫 쪽 (같은 금액은 최근 계약 먼저)
  const want = (lo, hi, sido, q) => { q = (q || '').toLowerCase().replace(/\\s+/g, ''); return all.filter(r => (lo == null || r.p >= lo) && (hi == null || r.p <= hi) && (!sido || r.sido === sido) && (!q || r.s.indexOf(q) >= 0)); };
  const shown = () => [...document.querySelectorAll('#ap-body tr.dv-row')].map(t => t.getAttribute('data-k'));
  const cnt = () => { const m = /\\/\\s*([\\d,]+)단지/.exec(($('#ap-pager .dv-pg-info') || {}).textContent || ''); return m ? +m[1].replace(/,/g, '') : shown().length; };
  const note = () => $('#ap-pr-note').hidden ? '' : $('#ap-pr-txt').textContent;
  const put = async (a, b, how) => { $('#ap-pmin').value = a; $('#ap-pmax').value = b; $(how === 'input' ? '#ap-pmin' : '#ap-pmax').dispatchEvent(new Event(how || 'change', { bubbles: true })); await W(how === 'input' ? 600 : 120); };
  const same = (lo, hi, sido, q) => { const w = want(lo, hi, sido, q), s = shown(), o = ord(w); return { ok: cnt() === w.length && s.length === Math.min(PER, w.length) && s.join() === o.join(), n: cnt(), w: w.length, first: s.slice(0, 3), wfirst: o.slice(0, 3) }; };
  const fmt = n => n.toLocaleString('ko-KR');
  try {
    $('#ap-search').value = ''; $('#ap-search').dispatchEvent(new Event('input', { bubbles: true })); await W(250);
    const c0 = $('#ap-chips .dv-chip[data-sido=""]'); if (c0) { c0.click(); await W(80); }
    const so = $('#page-aptrank .ap-sort [data-sort="price"]'); if (so) { so.click(); await W(80); }
    let x = await put('5', '10'); x = same(50000, 100000);
    ok('직접 입력 5억~10억 → 그 사이 단지만 · 단지 수 · 첫 쪽 순서 = 자료', x.ok && /5억원 ~ 10억원/.test(note()) && note().indexOf('전국 ' + fmt(x.w) + '개 단지') >= 0, [x, note()]);
    ok('표의 모든 줄 실거래가가 구간 안 · 순위는 전국 순위 그대로', APdebug.list().slice(0, PER).every(r => r.p >= 50000 && r.p <= 100000) && APdebug.list()[0].rank === all.filter(r => r.p > APdebug.list()[0].p).length + 1, APdebug.list()[0] && [APdebug.list()[0].p, APdebug.list()[0].rank]);
    await put('10', '5'); x = same(50000, 100000);
    ok('최소가 최대보다 크면 바꿔 적용 · 안내', x.ok && /바꿔 적용/.test(note()), [x, note()]);
    await put('', '3'); x = same(null, 30000); ok('최대만 3억 → 3억원 이하', x.ok && /3억원 이하/.test(note()), [x, note()]);
    await put('30', ''); x = same(300000, null); ok('최소만 30억 → 30억원 이상', x.ok && /30억원 이상/.test(note()), [x, note()]);
    await put('3.5', '3.5'); x = same(35000, 35000); ok('소수 3.5억 = 3억 5,000만원 정확히', x.ok && /3억 5,000만원 ~ 3억 5,000만원/.test(note()), [x, note()]);
    await put('7', '8', 'input'); x = same(70000, 80000); ok('치는 동안(input)도 잠시 뒤 적용', x.ok, x);
    const pre = $('.ap-pr-pre .dv-chip[data-pmin="15"]'); pre.click(); await W(120); x = same(150000, 300000);
    ok('빠른 단추 15~30억 → 칸에 15·30 · 단추 켜짐 · 결과', x.ok && $('#ap-pmin').value === '15' && $('#ap-pmax').value === '30' && pre.classList.contains('active'), [x, $('#ap-pmin').value, $('#ap-pmax').value]);
    pre.click(); await W(120);
    ok('같은 단추를 한 번 더 → 지움(전체)', $('#ap-pmin').value === '' && $('#ap-pmax').value === '' && cnt() === N && $('#ap-pr-note').hidden && !pre.classList.contains('active'), [cnt(), N]);
    await put('5', '10');
    const se = $('#ap-chips .dv-chip[data-sido="서울"]'), ws = want(50000, 100000, '서울');
    ok('지역 칩 숫자 = 가격 구간 안의 단지 수', se && +se.querySelector('small').textContent.replace(/,/g, '') === ws.length, se && [se.textContent, ws.length]);
    se.click(); await W(120); x = same(50000, 100000, '서울'); ok('가격 구간 + 지역(서울) 함께', x.ok, x);
    $('#ap-search').value = '래미안'; $('#ap-search').dispatchEvent(new Event('input', { bubbles: true })); await W(300);
    x = same(50000, 100000, '서울', '래미안'); ok('가격 구간 + 지역 + 검색(래미안) 함께', x.ok, x);
    $('#ap-search').value = ''; $('#ap-search').dispatchEvent(new Event('input', { bubbles: true })); await W(250);
    $('#ap-chips .dv-chip[data-sido=""]').click(); await W(80);
    $('#page-aptrank .ap-sort [data-sort="pyeong"]').click(); await W(120);
    const L = APdebug.list(); ok('정렬(평당가순)을 바꿔도 구간 유지', cnt() === want(50000, 100000).length && L.every(r => r.p >= 50000 && r.p <= 100000) && L.every((r, i) => !i || L[i - 1].py >= r.py), cnt());
    $('#page-aptrank .ap-sort [data-sort="price"]').click(); await W(80);
    await put('1000', ''); ok('맞는 단지가 없으면 안내', !shown().length && /조건에 맞는 아파트가 없습니다/.test($('#ap-body').textContent) && $('#ap-pager').hidden, $('#ap-body').textContent.slice(0, 80));
    $('#ap-pr-x').click(); await W(120);
    const se2 = $('#ap-chips .dv-chip[data-sido="서울"]');
    ok('[가격 구간 지우기] → 칸 비움 · 안내 숨김 · 전체 · 지역 칩 숫자 원래대로', $('#ap-pmin').value === '' && $('#ap-pmax').value === '' && $('#ap-pr-note').hidden && cnt() === N && +se2.querySelector('small').textContent.replace(/,/g, '') === all.filter(r => r.sido === '서울').length, [cnt(), N]);
  } catch (e) { ok('검사 중 오류', false, String(e).slice(0, 200)); }
  return R;
}"""


def apt_range_check(page, base, fail):
    """국내 나의 아파트 시세 순위 — 가격 구간(최소~최대 억 원) 필터 (2026-10-20): 화면 결과 = 자료(APdebug.S.rows)로 따로 거른 결과 · 휴대폰 폭 넘침 없음"""
    page.set_viewport_size({'width': 1280, 'height': 900})
    page.goto(base + 'apt-rank/', wait_until='load')
    for t in page.evaluate(APR_JS):
        if not t['ok']:
            fail('apt-rank', '가격 구간 %s%s' % (t['name'], (' — ' + str(t.get('info'))[:300]) if t.get('info') else ''))
    page.set_viewport_size({'width': 360, 'height': 780}); page.wait_for_timeout(300)
    page.evaluate("() => { const a = document.getElementById('ap-pmin'), b = document.getElementById('ap-pmax'); a.value = '12.5'; b.value = '30'; b.dispatchEvent(new Event('change', { bubbles: true })); }")
    page.wait_for_timeout(300)
    w = page.evaluate("""() => { const m = document.querySelector('#page-aptrank .dv-card').getBoundingClientRect(), bad = [...document.querySelectorAll('#page-aptrank .ap-pr *, #ap-pr-note *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > m.right + 1 || r.left < m.left - 1); }).map(e => e.id || e.className || e.tagName).slice(0, 4);
        return { sw: document.documentElement.scrollWidth, iw: innerWidth, bad }; }""")
    if w['sw'] > w['iw'] or w['bad']:
        fail('apt-rank', '가격 구간: 휴대폰(360px)에서 칸·안내가 카드 밖으로 넘침 %s' % w)
    page.evaluate("() => { const x = document.getElementById('ap-pr-x'); if (x) x.click(); }")
    page.set_viewport_size({'width': 1440, 'height': 900})


KAKAO_STUB = """(() => {   /* 카카오 SDK 대역: 실제 카카오 서버에 보내지 않고 보낼 내용만 기록 */
  window.__ksent = []; window.__kup = 0;
  window.Kakao = { isInitialized: () => true, init: () => {},
    Share: { sendDefault: o => { window.__ksent.push(JSON.parse(JSON.stringify(o))); },
             uploadImage: () => { window.__kup++; return Promise.resolve({ infos: { original: { url: 'https://k.kakaocdn.net/dn/share-test.png' } } }); } } };
})();"""

SH_ETF_READY = ("() => window.ECXdebug && ECXdebug.S.ready && ECXdebug.S.sel.length && !Object.keys(ECXdebug.S.pend).length"
                " && !Object.keys(ECXdebug.S.distP).length && !Object.keys(ECXdebug.S.exP).length && !Object.keys(ECXdebug.S.pgP).length"
                " && !Object.keys(ECXdebug.S.btP).length && !Object.keys(ECXdebug.S.depP).length && (!ECXdebug.S.fx || ECXdebug.S.fxd)"
                " && !!(window.dcShareSpec && dcShareSpec['etf-compare'] && dcShareSpec['etf-compare'].big)")
SH_ETF_STATE = """() => { const S = ECXdebug.S, c = window.shareCard && shareCard.spec();
  return { sel: S.sel.map(s => s.k + s.c), per: S.per, fx: !!S.fx, mode: S.mode, feeK: S.feeK, hash: location.hash, search: location.search, path: location.pathname,
           notice: !!document.getElementById('dsh-notice'), spec: c && { key: c.key, chip: c.chip, title: c.title, label: c.label, big: c.big, sub: c.sub, rows: c.rows } }; }"""


def share_ctx(br, base, local, prov=None):
    """공유 검사용 브라우저 묶음: 카카오 SDK 대역(보낸 내용 기록) · 로컬이면 실제 도메인을 저장소 파일로 + 가짜 Worker(로그인·저장함·ETF 합성 일봉 · 나머지 Worker 길은 빈 답)
    돌려줌: (ctx, SITE, saves{번호: 저장}, gets[읽은 번호])"""
    SITE = 'https://d-capitalism.com/' if local else base
    EPX = 'https://share-test.example.workers.dev'
    ctx = br.new_context(viewport={'width': 1280, 'height': 900}, locale='ko-KR')
    ctx.route(TRACK_RE, lambda route: route.fulfill(status=200, content_type='application/javascript', body=''))
    ctx.add_init_script(KAKAO_STUB)
    saves, gets = {}, []
    if local:
        def site(route):
            u = urllib.parse.urlparse(route.request.url).path
            if u == '/data/counter.json':
                return route.fulfill(status=200, content_type='application/json', body=json.dumps({'endpoint': EPX}))
            f = os.path.join(ROOT, urllib.parse.unquote(u).lstrip('/'))
            if u.endswith('/'):
                f = os.path.join(f, 'index.html')
            if not os.path.isfile(f):
                return route.fulfill(status=404, body='')
            ct = {'.html': 'text/html; charset=utf-8', '.js': 'application/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2'}.get(os.path.splitext(f)[1])
            route.fulfill(status=200, body=open(f, 'rb').read(), **({'content_type': ct} if ct else {}))
        ctx.route(re.compile(r'^https://d-capitalism\.com/.*'), site)
        def ep(route):
            q = route.request
            pu = urllib.parse.urlparse(q.url)
            if pu.path == '/etf':
                return etf_route(route)
            hd = {'Access-Control-Allow-Origin': 'https://d-capitalism.com', 'Access-Control-Allow-Methods': 'GET,POST,PUT,DELETE,OPTIONS',
                  'Access-Control-Allow-Headers': 'Content-Type,Authorization', 'Content-Type': 'application/json'}
            if q.method == 'OPTIONS':
                return route.fulfill(status=204, headers=hd, body='')
            body = {}
            if pu.path == '/auth/config':
                body = {'providers': prov or {'kakao': {'client_id': 'share-test'}}, 'kakao_js': 'share-test'}
            elif pu.path == '/auth/me':
                body = {'user': {'id': 1, 'nick': '검사'}}
            elif pu.path == '/saves' and q.method == 'POST':
                d = json.loads(q.post_data or '{}'); n = 7 + len(saves)
                saves[n] = {'id': n, 'page': d.get('page'), 'title': d.get('title'), 'data': d.get('data')}
                body = {'ok': True, 'id': n}
            elif re.fullmatch(r'/saves/\d+', pu.path):
                n = int(pu.path.rsplit('/', 1)[1]); gets.append(n)
                if n not in saves:
                    return route.fulfill(status=404, headers=hd, body='{"error":"not found"}')
                body = {'save': saves[n]}
            route.fulfill(status=200, headers=hd, body=json.dumps(body))
        ctx.route(re.compile(r'^https://share-test\.example\.workers\.dev/.*'), ep)
        ctx.route(re.compile(r'.*/data/etfdist/\d\.json.*'), etf_dist_route)
        ctx.route(re.compile(r'.*/data/etfbt/.*\.json.*'), etf_bt_route)
        ctx.route(re.compile(r'.*allorigins\.win/.*'), lambda r: r.fulfill(status=200, headers={'Access-Control-Allow-Origin': '*'}, body=''))
    return ctx, SITE, saves, gets


def login_prov_check(br, base, local, fail):
    """[AUTH] 로그인 창 수단 — 네이버 로그인 잠정 숨김(2026-12-11 사용자 요청 · 서버 /auth/config 에 네이버가 켜져 있어도 화면엔 카카오·구글만)
    로컬: 가짜 Worker 가 카카오·네이버·구글을 모두 알려 줌 · 배포: 실제 Worker 설정 그대로 · 건의 게시판 안내 글에도 '네이버' 로그인 없음"""
    F = lambda m: fail('login-prov', m)
    ctx, SITE, _, _ = share_ctx(br, base, local, prov={'kakao': {'client_id': 'share-test'}, 'naver': {'client_id': 'naver-test'}, 'google': {'client_id': 'google-test'}})
    try:
        pg = ctx.new_page(); perr = []
        pg.on('pageerror', lambda e: perr.append(str(e)[:200]))
        pg.goto(SITE + 'compound/', wait_until='load')
        got = None
        for _ in range(40):
            got = pg.evaluate("() => { if (!window.dcAuth) return null; window.dcAuth.open(); const b = [...document.querySelectorAll('#dc-login [data-prov]')]; return b.length ? b.map(x => [x.dataset.prov, x.textContent.trim()]) : null; }")
            if got:
                break
            pg.wait_for_timeout(250)
        if not got:
            F('로그인 창이 열리지 않음(수단 단추 없음)')
        else:
            ps = [g[0] for g in got]
            if 'naver' in ps or any('네이버' in g[1] for g in got) or 'kakao' not in ps or (local and ps != ['kakao', 'google']):
                F('로그인 창 수단 %s — 네이버는 숨기고 카카오·구글만이어야 함' % got)
            vis = pg.evaluate("() => [...document.querySelectorAll('.dcl-naver')].filter(x => x.offsetParent).length")
            if vis:
                F('네이버 로그인 단추가 화면에 %d개 보임' % vis)
        pg.goto(SITE + 'suggest/', wait_until='load')
        h = pg.content()
        if '카카오·네이버' in h or '네이버·구글' in h:
            F('건의 게시판 안내 글에 네이버 로그인이 남아 있음')
        if '카카오·구글 간편 로그인 회원만' not in h:
            F('건의 게시판 FAQ 로그인 안내(카카오·구글)가 없음')
        for e in perr[:2]:
            F('페이지 오류: ' + e)
    finally:
        ctx.close()


def share_hash_check(br, base, local, fail):
    """[SHARE] 공유 링크·내 저장함이 주소 # 의 화면 상태(ETF 차트 비교 #e=…&p=… 등)까지 담는지 (2026-10-20 — 전에는 기본값으로 열림)
    · ETF 차트 비교 결과 카드(dcShareSpec) = 화면 표의 수익률 · 카카오톡 공유의 [결과 보기] 링크 = …/?s=입력값&hs=화면상태 (카카오가 # 뒤를 버려도 열리게)
    · 그 링크로 열면 머리 [SHARE-ARRIVE] 가 ?hs= 를 # 로 → 같은 ETF·기간·보기·수수료·결과 카드 + '공유받은 계산 결과' 안내
    · 내 저장함: 저장 자료에 h(화면 상태) · ?load=번호 로 열면 한 번 다시 열어(hz=1) 그 상태로 · 화면이 # 를 고쳐 써도 되풀이 없음 · h 없는 예전 저장도 그대로
    로컬: 실제 도메인을 저장소 파일로 흉내 + 가짜 Worker(로그인·저장함·ETF 합성 일봉) · 배포: ?hs= 링크로 여는 것과 카카오 링크만 (저장함은 실제 계정이 필요해 로컬에서만)"""
    ctx, SITE, saves, gets = share_ctx(br, base, local)
    F = lambda m: fail('share-state', m)
    perr = []
    def newpage():
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: perr.append(str(e)[:200]))
        pg.on('dialog', lambda d: d.accept('ETF 비교 저장 검사') if d.type == 'prompt' else d.accept())
        return pg
    def etf_wait(pg, what):
        try:
            pg.wait_for_function(SH_ETF_READY, timeout=60000)
            return pg.evaluate(SH_ETF_STATE)
        except Exception as ex:
            F('%s: ETF 차트 비교 결과가 준비되지 않음 (%s)' % (what, str(ex)[:160])); return None
    def kakao_send(pg, what):
        """공유 버튼 → 창(카드 미리보기·카카오에 카드 올리기 끝날 때까지) → 카카오톡 공유 → 보낸 내용"""
        pg.click('.dsh-fab')
        try:
            pg.wait_for_function("() => window.__kup > 0", timeout=20000)
        except Exception:
            F('%s: 공유 창을 열어도 결과 카드를 카카오에 올리지 않음' % what)
        pg.wait_for_timeout(400)
        pg.click('#dsh-pop [data-a="kakao"]')
        pg.wait_for_timeout(200)
        s = pg.evaluate("() => window.__ksent.slice(-1)[0] || null")
        pg.keyboard.press('Escape')
        if not s:
            F('%s: 카카오톡 공유를 눌러도 보낸 것이 없음' % what)
        return s
    def link_of(s):
        return ((s or {}).get('content') or {}).get('link', {}).get('webUrl', '')
    def hs_of(u):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
        return (q.get('hs') or [''])[0], (q.get('s') or [''])[0]

    # ① ETF 차트 비교: 기본과 다른 상태(종목 3개·1년·원화 환산·기준가·국내 수수료 0.02%)
    H0 = 'e=K069500,USPY,UQQQ&p=1Y&fx=1&m=nav&fk=0.02'
    pg = newpage()
    pg.goto(SITE + 'etf-compare/#' + H0, wait_until='load')
    a = etf_wait(pg, '① 상태 주소로 열기')
    if a:
        if a['hash'] != '#' + H0:
            F('① 화면이 주소 # 를 다르게 고쳐 씀: %s (기대 #%s)' % (a['hash'], H0))
        c = a['spec'] or {}
        if c.get('key') != 'etf-compare' or c.get('chip') != 'ETF 차트 비교':
            F('① 결과 카드가 ETF 차트 비교 카드가 아님: %s' % c)
        else:
            if not c.get('title', '').count(' vs ') == 2:
                F('① 카드 제목에 고른 ETF 3개가 없음: %s' % c.get('title'))
            lab = c.get('label', '')
            if '1년' not in lab and '1Y' not in lab:
                F('① 카드 설명에 기간(1년)이 없음: %s' % lab)
            if '기준가' not in lab or '원화 환산' not in lab:
                F('① 카드 설명에 보기(기준가)·원화 환산이 없음: %s' % lab)
            rows = c.get('rows') or []
            if len(rows) != 3:
                F('① 카드 줄이 ETF 3개가 아님: %s' % rows)
            else:
                nums = [float(re.match(r'[+\-−]?[\d,.]+', r[1].replace('−', '-')).group(0).replace(',', '')) for r in rows]
                if nums != sorted(nums, reverse=True):
                    F('① 카드 줄이 수익률 높은 순이 아님: %s' % rows)
                if not c.get('big') or c['big'] != rows[0][1].split(' · ')[0]:
                    F('① 카드 큰 숫자 ≠ 최고 수익률 줄: %s · %s' % (c.get('big'), rows[0]))
                if rows[0][0] not in (c.get('sub') or ''):
                    F('① 카드 아래 설명에 최고 ETF 이름이 없음: %s' % c.get('sub'))
            # 카드 숫자 = 화면 표 숫자 (표의 이름·기간 수익률 칸)
            tbl = pg.evaluate("""() => [...document.querySelectorAll('#page-etfcmp table tbody tr')].map(tr => tr.innerText.replace(/\\s+/g, ' ').trim()).filter(Boolean)""")
            for r in rows:
                if not any(r[0] in t and r[1].split(' · ')[0] in t for t in tbl):
                    F('① 카드 줄(%s %s)이 화면 표에 없음: %s' % (r[0], r[1], tbl[:4])); break
        s = kakao_send(pg, '① 카카오톡 공유')
        u = link_of(s)
        hs, sv = hs_of(u)
        if not u.startswith(SITE + 'etf-compare/?') or hs != H0:
            F('① 카카오 [결과 보기] 링크에 화면 상태(hs=)가 없거나 다름: %s' % u[:200])
        if s:
            btn = [b for b in s.get('buttons') or [] if b.get('title') == '결과 보기']
            if not btn or btn[0]['link']['webUrl'] != u:
                F('① 카카오 [결과 보기] 버튼이 없거나 링크가 다름: %s' % s.get('buttons'))
            ct = s.get('content') or {}
            if ct.get('imageUrl') != 'https://k.kakaocdn.net/dn/share-test.png' or ct.get('imageWidth') != 1080 or ct.get('imageHeight') != 1350:
                F('① 카카오 메시지 이미지가 결과 카드가 아님: %s %sx%s' % (ct.get('imageUrl'), ct.get('imageWidth'), ct.get('imageHeight')))
            if c.get('big') and c['big'] not in ct.get('title', ''):
                F('① 카카오 메시지 제목에 결과 숫자가 없음: %s' % ct.get('title'))
            if '#' in u:
                F('① 링크에 # 가 남음(카카오가 버릴 수 있음): %s' % u[:200])
        # ② 받은 사람: 그 링크(# 없음)로 열기 → 같은 상태·같은 카드·안내
        if u:
            pg2 = newpage()
            pg2.goto(u, wait_until='load')
            b = etf_wait(pg2, '② 받은 링크로 열기')
            if b:
                if b['hash'] != '#' + H0 or 'hs=' in b['search'] or 's=' in b['search']:
                    F('② 받은 링크로 연 주소가 상태 # 로 바뀌지 않음: %s%s' % (b['search'], b['hash']))
                if b['sel'] != ['K069500', 'USPY', 'UQQQ'] or b['per'] != '1Y' or not b['fx'] or b['mode'] != 'nav' or abs(b['feeK'] - 0.02) > 1e-12:
                    F('② 받은 쪽 화면 상태가 보낸 쪽과 다름: %s' % {k: b[k] for k in ('sel', 'per', 'fx', 'mode', 'feeK')})
                if not b['notice']:
                    F('② 공유받은 결과 안내가 없음')
                if (b['spec'] or {}) != c:
                    F('② 받은 쪽 결과 카드가 보낸 쪽과 다름: %s ≠ %s' % ((b['spec'] or {}).get('big'), c.get('big')))
            pg2.close()
        # ②-1 카카오가 # 를 지키는 경우(# 와 ?hs= 둘 다) · 잘못된 hs(= 없음)는 무시하고 원래 # 그대로
        pg3 = newpage()
        pg3.goto(SITE + 'etf-compare/?hs=' + urllib.parse.quote('e=USPY&p=MAX') + '#' + H0, wait_until='load')
        b = etf_wait(pg3, '②-1 # 와 hs 함께')
        if b and (b['sel'] != ['USPY'] or b['per'] != 'MAX'):
            F('②-1 hs= 가 # 보다 먼저여야 함: %s %s' % (b['sel'], b['per']))
        pg3.goto(SITE + 'etf-compare/?hs=garbage#' + H0, wait_until='load')
        b = etf_wait(pg3, '②-1 잘못된 hs')
        if b and (b['sel'] != ['K069500', 'USPY', 'UQQQ'] or 'hs=' in b['search']):
            F('②-1 잘못된 hs= 가 원래 # 를 망치거나 주소에 남음: %s %s' % (b['sel'], b['search']))
        pg3.close()
        # ③ 내 저장함 (로컬만): 저장 → 다른 상태로 바꾼 뒤 ?load=번호 로 열기
        if local:
            pg.evaluate("() => localStorage.setItem('dc_auth', JSON.stringify({ token: 'share.test', exp: Math.floor(Date.now() / 1000) + 3600, user: { id: 1, nick: '검사' } }))")
            pg.goto(SITE + 'etf-compare/#' + H0, wait_until='load')
            etf_wait(pg, '③ 저장 전')
            try:
                pg.wait_for_selector('#dca-save', timeout=15000)
                pg.click('#dca-save')
                pg.wait_for_function("() => /내 저장함에 저장/.test((document.getElementById('dca-toast') || {}).textContent || '')", timeout=10000)
            except Exception as ex:
                F('③ 저장 버튼으로 저장하지 못함: %s' % str(ex)[:160])
            sv1 = saves.get(7)
            if not sv1 or sv1['page'] != 'etf-compare' or (sv1['data'] or {}).get('h') != H0:
                F('③ 저장 자료에 화면 상태(h)가 없음: %s' % json.dumps(sv1, ensure_ascii=False)[:300])
            else:
                pg.goto(SITE + 'etf-compare/#e=K360750&p=MAX', wait_until='load')   # 다른 상태로 바꿔 둠 (그대로 남아 있어 통과하는 일이 없게)
                etf_wait(pg, '③ 다른 상태')
                del gets[:]
                pg.goto(SITE + 'etf-compare/?load=7', wait_until='load')
                pg.wait_for_function("() => /불러옴/.test((document.getElementById('dca-toast') || {}).textContent || '')", timeout=30000)
                b = etf_wait(pg, '③ 내 저장함에서 열기')
                pg.wait_for_timeout(2500)
                if b:
                    b = pg.evaluate(SH_ETF_STATE)
                    if b['sel'] != ['K069500', 'USPY', 'UQQQ'] or b['per'] != '1Y' or not b['fx'] or b['mode'] != 'nav' or abs(b['feeK'] - 0.02) > 1e-12:
                        F('③ 내 저장함에서 연 화면이 저장한 상태가 아님: %s' % {k: b[k] for k in ('sel', 'per', 'fx', 'mode', 'feeK')})
                    if b['search'] or b['hash'] != '#' + H0:
                        F('③ 불러온 뒤 주소 정리 안 됨: %s%s' % (b['search'], b['hash']))
                    if b['notice']:
                        F('③ 내 저장함에서 열었는데 \'공유받은 결과\' 안내가 뜸')
                    if (b['spec'] or {}) != c:
                        F('③ 내 저장함에서 연 결과 카드가 저장할 때와 다름: %s ≠ %s' % ((b['spec'] or {}).get('big'), c.get('big')))
                if gets != [7, 7]:
                    F('③ 저장 자료를 두 번(처음 · 상태 주소로 다시 연 뒤) 읽어야 함: %s' % gets)
                # ③-1 화면이 # 를 고쳐 쓰는 저장(소문자) → 한 번만 다시 열고 멈춤 · 상태는 맞게
                saves[8] = {'id': 8, 'page': 'etf-compare', 'title': '소문자', 'data': {'v': {}, 'g': {}, 'u': {}, 'h': 'e=k069500,uspy&p=1y&m=nav'}}
                del gets[:]
                pg.goto(SITE + 'etf-compare/?load=8', wait_until='load')
                pg.wait_for_function("() => /불러옴/.test((document.getElementById('dca-toast') || {}).textContent || '')", timeout=30000)
                b = etf_wait(pg, '③-1 고쳐 쓰는 #')
                pg.wait_for_timeout(2500)
                if b and (b['sel'] != ['K069500', 'USPY'] or b['per'] != '1Y' or b['mode'] != 'nav'):
                    F('③-1 고쳐 쓰는 # 저장의 상태가 다름: %s' % {k: b[k] for k in ('sel', 'per', 'mode')})
                if gets != [8, 8]:
                    F('③-1 다시 열기가 한 번에서 멈추지 않음(또는 안 함): %s' % gets)
                # ③-2 예전 저장(h 없음): 다시 열지 않고 입력값만
                saves[9] = {'id': 9, 'page': 'etf-compare', 'title': '예전', 'data': {'v': {}, 'g': {}, 'u': {}}}
                del gets[:]
                pg.goto(SITE + 'etf-compare/?load=9', wait_until='load')
                pg.wait_for_function("() => /불러옴/.test((document.getElementById('dca-toast') || {}).textContent || '')", timeout=30000)
                pg.wait_for_timeout(1500)
                if gets != [9] or 'load=' in pg.url:
                    F('③-2 h 없는 예전 저장을 다시 열거나 주소를 정리하지 않음: %s %s' % (gets, pg.url))
    pg.close()
    # ④ 다른 # 상태 화면도 같은 방법으로 (직업 수명 #job=)
    if os.path.isdir(os.path.join(ROOT, 'job-life')):
        pg = newpage()
        pg.goto(SITE + 'job-life/#job=' + urllib.parse.quote('간호사'), wait_until='load'); pg.wait_for_timeout(2500)
        s = kakao_send(pg, '④ 직업 수명 공유') if pg.locator('.dsh-fab').count() else None
        hs, _ = hs_of(link_of(s))
        if hs != 'job=' + urllib.parse.quote('간호사'):
            F('④ 직업 수명 공유 링크에 #job= 상태가 없음: %s' % link_of(s)[:200])
        else:
            pg.goto(link_of(s), wait_until='load'); pg.wait_for_timeout(2500)
            j = pg.evaluate("() => ({ q: (document.getElementById('jl-q') || {}).value, res: !(document.getElementById('jl-res') || { hidden: true }).hidden, hash: decodeURIComponent(location.hash), n: !!document.getElementById('dsh-notice') })")
            if j['q'] != '간호사' or not j['res'] or j['hash'] != '#job=간호사' or not j['n']:
                F('④ 받은 직업 수명 링크가 그 직업으로 열리지 않음: %s' % j)
        pg.close()
    for e in perr[:3]:
        F('페이지 오류: ' + e)
    ctx.close()


SHARE_PERTURB = r"""() => {   /* 화면 설정 바꾸기: 켜진 버튼이 하나인 선택 묶음 3개까지 다른 버튼 · 숫자 입력칸 2개까지 1.37배 */
  const pg = document.querySelector('.app-page.active'), done = [];
  const skip = e => e.closest('.dsh-pop, .dsh-fab, .dsh-notice, nav, header, footer, table, .learn-rel, .site-search, [data-share-skip], #dc-auth, .crumbs, details:not([open])');
  const on = b => b.classList.contains('active') || b.classList.contains('on') || b.getAttribute('aria-pressed') === 'true' || b.getAttribute('aria-selected') === 'true';
  const m = new Map();
  pg.querySelectorAll('button, [role=tab]').forEach(b => { if (b.classList.contains('unit-btn') || skip(b) || !b.offsetParent || b.disabled) return; const p = b.parentElement; if (!m.has(p)) m.set(p, []); m.get(p).push(b); });
  let n = 0;
  m.forEach((bs, p) => { if (n >= 3 || bs.length < 2) return; if (bs.filter(on).length !== 1) return;
    const t = bs.filter(b => !on(b) && !/전체 보기|초기화|지우기|삭제|×|✕|닫기|갱신|↺/.test(b.textContent))[0]; if (!t) return;
    t.click(); n++; done.push((p.id || p.className) + ' → ' + t.textContent.trim().slice(0, 14)); });
  let k = 0;
  pg.querySelectorAll('input[id]').forEach(e => { if (k >= 2 || skip(e) || !e.offsetParent || e.readOnly || e.disabled || (e.type !== 'text' && e.type !== 'number')) return;
    const v = parseFloat(String(e.value).replace(/,/g, '')); if (!isFinite(v) || v <= 0) return;
    e.value = String(Math.round(v * 1.37 * 100) / 100); e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); k++; done.push(e.id); });
  if (window.fcRender) try { fcRender(); } catch (er) {}
  return done;
}"""
SHARE_SNAP = r"""() => { const d = dcState.snapshot(false), sp = window.shareCard && shareCard.spec(), pg = document.querySelector('.app-page.active'), act = [];
  Object.keys(d.v || {}).forEach(k => { if (typeof d.v[k] === 'string') d.v[k] = d.v[k].replace(/,/g, '').trim(); });
  /* 켜진 버튼 목록을 dcState 와 따로 셈 (담기·되살리기 장치가 통째로 빠져도 잡히게) */
  pg.querySelectorAll('button.active, button.on, button[aria-pressed="true"], [role=tab][aria-selected="true"]').forEach(b => {
    if (!b.offsetParent || b.closest('.dsh-pop, .dsh-fab, .dsh-notice, nav, header, footer, table, #dc-auth, .crumbs')) return;
    const id = [...b.attributes].filter(x => /^data-/.test(x.name)).map(x => x.name + '=' + x.value).join(',') || b.textContent.trim().slice(0, 20);
    act.push((b.parentElement.id || b.parentElement.className) + ' > ' + id); });
  return { d: d, hash: dcState.hash(), act: act.sort(), card: sp ? { key: sp.key, title: sp.title, big: sp.big, label: sp.label, sub: sp.sub } : null, notice: !!document.getElementById('dsh-notice') }; }"""


def share_all_check(br, base, local, fail):
    """[SHARE] 모든 화면 공유 (2026-10-20 — '같은 문제가 있는 기능 전부'): 설정을 바꾼 뒤 카카오톡 공유 링크로 열면 같은 설정·같은 결과 카드
    · 버튼 묶음 2(기간 탭·통화 단위·정렬·지역 칩·세금 방식 등 .mode-btn 밖) · 화면별 고리 d.x(해외주식 종목 줄·ETF CAGR 종목·달력 고른 날·쪽)
    · 목록 검색어(data-share-keep) · 새 카드(환율·공포탐욕·가치 속도·ETF CAGR·시가총액·분배 달력·아파트 순위·실적발표·백테스트 2·국내 지수 3)
    · ETF 차트 비교 로그 눈금(lg=1 · 축·눈금·확대 되돌리기·링크) · 내 저장함이 버튼 묶음 2 를 담고 되살림"""
    ctx, SITE, saves, gets = share_ctx(br, base, local)
    F = lambda m: fail('share-all', m)
    perr = []
    def newpage():
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: perr.append(str(e)[:200]))
        pg.on('dialog', lambda d: d.accept('검사 저장') if d.type == 'prompt' else d.accept())
        return pg
    def send(pg):
        pg.click('.dsh-fab'); pg.wait_for_timeout(700)
        pg.click('#dsh-pop [data-a="kakao"]'); pg.wait_for_timeout(200)
        s = pg.evaluate("() => window.__ksent.slice(-1)[0] || null")
        pg.keyboard.press('Escape')
        return ((s or {}).get('content') or {}).get('link', {}).get('webUrl', '')
    def cmp(name, a, b, card=True, big=True):
        bad = []
        for k in ('v', 'g', 'u', 't'):
            A, B = a['d'].get(k) or {}, b['d'].get(k) or {}
            bad += ['%s.%s %r→%r' % (k, x, A.get(x), B.get(x)) for x in sorted(set(A) | set(B)) if A.get(x) != B.get(x)]
        if json.dumps(a['d'].get('x'), sort_keys=True) != json.dumps(b['d'].get('x'), sort_keys=True):
            bad.append('x %s→%s' % (json.dumps(a['d'].get('x'), ensure_ascii=False)[:120], json.dumps(b['d'].get('x'), ensure_ascii=False)[:120]))
        if a['hash'] != b['hash']:
            bad.append('# %s→%s' % (a['hash'], b['hash']))
        if a['act'] != b['act']:
            bad.append('켜진 버튼 %s → %s' % (sorted(set(a['act']) - set(b['act']))[:3], sorted(set(b['act']) - set(a['act']))[:3]))
        if card:
            ca, cb = a['card'] or {}, b['card'] or {}
            if not ca.get('big'):
                bad.append('보낸 쪽 결과 카드 없음')
            elif ca.get('title') != cb.get('title') or (big and ca.get('big') != cb.get('big')) or (not big and (ca.get('sub') or '').split(' (')[0] != (cb.get('sub') or '').split(' (')[0]):
                bad.append('카드 %s|%s|%s → %s|%s|%s' % (ca.get('title'), ca.get('big'), (ca.get('sub') or '')[:20], cb.get('title'), cb.get('big'), (cb.get('sub') or '')[:20]))
        if not b['notice']:
            bad.append('공유받은 결과 안내 없음')
        for m in bad[:4]:
            F('%s: 공유 링크로 연 화면이 다름 — %s' % (name, m))
    def trip(path, prep, name, wait=3000, wait2=None, card=True, big=True, need_change=True):
        """열기 → prep(설정 바꾸기) → 카카오 링크 → 새 창으로 열기 → 같은지"""
        pg = newpage()
        try:
            pg.goto(SITE + path, wait_until='load'); pg.wait_for_timeout(wait)
            did = prep(pg)
            pg.wait_for_timeout(1500)
            a = pg.evaluate(SHARE_SNAP)
            u = send(pg)
            q = urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
            if need_change and not q.get('s') and not q.get('hs'):
                F('%s: 설정을 바꿨는데 공유 링크에 설정값(s=·hs=)이 없음 (%s · %s)' % (name, u[:120], did))
            pg2 = newpage()
            pg2.goto(u, wait_until='load'); pg2.wait_for_timeout(wait2 or wait + 2000)
            b = pg2.evaluate(SHARE_SNAP)
            cmp(name, a, b, card, big)
            pg2.close()
            return a, b
        except Exception as ex:
            F('%s: 검사 실행 실패 %s' % (name, str(ex)[:160]))
        finally:
            pg.close()
    # ① 일반 화면: 아무 선택 묶음·숫자 칸이나 바꿔도 그대로 (환율 단위·차트 탭·세금 방식·지수 기간 탭 등)
    for path in ('fx/', 'kodex/', 'dividend-calculator/', 'compound/', 'nasdaq/'):
        trip(path, lambda pg: pg.evaluate(SHARE_PERTURB), path, big=path != 'nasdaq/')   # 지수 화면은 현재 지수를 바깥에서 받아 두 번 연 값이 다를 수 있음
    # 국내 지수 3개: 결과 카드(전에는 없었음)
    for path in ('kospi/', 'kospi200/', 'kosdaq/'):
        pg = newpage(); pg.goto(SITE + path, wait_until='load'); pg.wait_for_timeout(3000)
        c = pg.evaluate("() => { const s = shareCard.spec(); return s && [s.big, s.label]; }")
        if not c or '%' not in c[0] or 'CAGR' not in (c[1] or ''):
            F('%s: 연평균 성장률 결과 카드가 없음 %s' % (path, c))
        pg.close()
    # ② 해외주식 양도세: 종목 줄(id 없는 칸) — 줄 추가·값까지
    def ost(pg):
        pg.click('#ost-add'); pg.wait_for_timeout(200)
        return pg.evaluate("""() => { const r = [...document.querySelectorAll('#ost-rows .ost-row')].pop(), v = { buy: '5,000', buyfx: '1,350', sell: '7,500', sellfx: '1,420', fee: '7' };
          r.querySelector('.ost-name').value = 'TSLA'; Object.keys(v).forEach(k => { const e = r.querySelector('[data-k="' + k + '"]'); e.value = v[k]; e.dispatchEvent(new Event('input', { bubbles: true })); }); fcRender(); return document.querySelectorAll('#ost-rows .ost-row').length; }""")
    r = trip('stocktax/', ost, '해외주식 양도세 종목 줄')
    if r and (not isinstance(r[1]['d'].get('x'), list) or len(r[1]['d']['x']) < 2 or r[1]['d']['x'][-1][0] != 'TSLA'):
        F('해외주식 양도세: 받은 쪽 종목 줄이 다름 %s' % json.dumps(r[1]['d'].get('x'), ensure_ascii=False)[:200])
    # ③ ETF CAGR: 고른 종목(칩 — 꺼짐 표시가 class off 라 화면별 고리) · 기간설정 날짜 · 분배금 포함
    def ec(pg):
        pg.wait_for_function("() => window.dcShareSpec && dcShareSpec.etfcagr && dcShareSpec.etfcagr()", timeout=30000)
        pg.evaluate("() => { ecToggle('QLD'); ecToggle('TQQQ'); ecSetMode(true); document.getElementById('ec-from').value = '2015-01-02'; document.getElementById('ec-to').value = '2024-12-31'; ecSetPeriod('CUSTOM'); }")
        return 'ec'
    r = trip('etfcagr/', ec, 'ETF CAGR 고른 종목·기간설정', wait=2500)
    if r:
        x = r[1]['d'].get('x') or {}
        if 'QLD' in (x.get('on') or ['QLD']) or x.get('p') != 'CUSTOM' or not x.get('tot'):
            F('ETF CAGR: 받은 쪽 종목·기간·분배금 포함이 다름 %s' % json.dumps(x)[:200])
        if '기간설정' not in (r[1]['card'] or {}).get('label', '') or '분배금 재투자' not in (r[1]['card'] or {}).get('label', ''):
            F('ETF CAGR: 카드 설명에 기간설정·분배금 재투자가 없음 %s' % (r[1]['card'] or {}).get('label'))
    # ④ 목록 화면: 칩·정렬·검색어·고른 날·쪽
    def mc(pg):
        pg.wait_for_function("() => document.querySelectorAll('#mc-chips .mc-chip').length > 2", timeout=20000)
        pg.click('#mc-chips .mc-chip[data-cty="United States"]'); pg.click('#page-mcap .mc-sort .chart-tab[data-sort="up"]')
        pg.fill('#mc-search', 'a'); return 'mc'
    r = trip('marketcap/', mc, '시가총액 나라·정렬·검색')
    if r and (r[1]['card'] or {}).get('title', '').find('미국 시가총액 상승률 순 · “a”') < 0:
        F('시가총액: 카드 제목에 나라·정렬·검색어가 없음 %s' % (r[1]['card'] or {}).get('title'))
    def dv(pg):
        pg.wait_for_function("() => document.querySelectorAll('#dv-chips .dv-chip').length > 2 && document.querySelector('#dv-cal .dv-day[data-day]')", timeout=20000)
        pg.click('#page-etfdiv .dv-sort .chart-tab[data-sort="ttm"]')
        pg.locator('#dv-chips .dv-chip').nth(1).click()
        # 고른 운용사의 일정이 있는 날을 고름 — 달력 표시(공시·분배락·기준일·지급 수)는 모든 운용사를 세고 결과 카드·표는 고른 운용사만이라,
        #   표시가 있어도 그 운용사 일정이 없는 날은 카드가 없음 · 이번 달에 없으면(달 초) 지난달로 (2026-12-05: 12월 초 KODEX 일정이 없어 고치기 전 origin/main 에서도 늘 실패 · 넘긴 달도 공유 링크(m)에 담김)
        return pg.evaluate("""async () => { const sleep = (ms) => new Promise((r) => setTimeout(r, ms)), at = (d) => document.querySelector('#dv-cal .dv-day[data-day="' + d + '"]');
          for (let k = 0; k < 4; k++) {
            if (k) { document.getElementById('dv-prev').click(); await sleep(300); }
            const ds = [...document.querySelectorAll('#dv-cal .dv-day[data-day]')].filter((b) => !b.classList.contains('out') && b.querySelector('.dv-ev')).map((b) => b.getAttribute('data-day'));
            for (const d of ds) { at(d).click(); await sleep(150); if (window.shareCard && shareCard.spec()) return d; at(d).click(); await sleep(100); }
          }
          return null; }""")
    r = trip('dividend-calendar/', dv, '분배 달력 정렬·운용사·고른 날')
    if r and not (r[1]['d'].get('x') or {}).get('d'):
        F('분배 달력: 받은 쪽에 달력에서 고른 날이 없음 %s' % r[1]['d'].get('x'))
    def ap(pg):
        pg.wait_for_function("() => document.querySelectorAll('#ap-chips .dv-chip').length > 2", timeout=20000)
        pg.click('#ap-chips .dv-chip[data-sido="서울"]'); pg.click('#page-aptrank .ap-sort .chart-tab[data-sort="pyeong"]')
        pg.fill('#ap-pmin', '10'); pg.dispatch_event('#ap-pmin', 'change'); pg.fill('#ap-search', '래미안'); pg.wait_for_timeout(500); return 'ap'
    r = trip('apt-rank/', ap, '아파트 순위 지역·정렬·가격·검색')
    if r and (r[1]['card'] or {}).get('title') != '서울 아파트 시세 순위 · 10억원 이상 · “래미안”':
        F('아파트 순위: 카드 제목에 지역·가격 구간·검색어가 없음 %s' % (r[1]['card'] or {}).get('title'))
    def er(pg):
        pg.wait_for_function("() => window.ERdebug && ERdebug.S.d && document.querySelector('#er-cal .er-day[data-d]')", timeout=20000)
        pg.locator('#page-earn .er-mk .chart-tab[data-mk="us"]').first.click(); pg.click('#page-earn .er-sort .er-chip[data-sort="cap"]')
        return pg.evaluate("() => { const d = [...document.querySelectorAll('#er-cal .er-day[data-d]')].filter(b => b.querySelector('.er-ev'))[0]; if (d) d.click(); return d && d.getAttribute('data-d'); }")
    r = trip('earnings-calendar/', er, '실적발표 시장·정렬·고른 날')
    if r and not (r[1]['d'].get('x') or {}).get('sel'):
        F('실적발표: 받은 쪽에 달력에서 고른 날이 없음 %s' % r[1]['d'].get('x'))
    def co(pg):
        pg.wait_for_function("() => window.ERdebug && ERdebug.S.d", timeout=20000)
        return pg.evaluate("() => { const k = ERdebug.listRows()[0].r.key; ERdebug.openCo(k, true); return k; }")
    r = trip('earnings-calendar/', co, '실적발표 기업 상세(#co=)')
    if r and not (r[1]['card'] or {}).get('title', '').endswith('실적발표'):
        F('실적발표 기업 상세: 받은 쪽 카드가 그 기업이 아님 %s' % r[1]['card'])
    # ⑤ 백테스트 2: 실행 → 결과 카드 · 링크로 열면 같은 결과 (#v= · #ty=)
    for path, nm in (('muhan-backtest/', '무한매수법 백테스트'), ('vr-backtest/', 'VR 백테스트')):
        def bt(pg):
            pg.wait_for_selector('.mb-run:not([disabled])', timeout=30000); pg.click('.mb-run')
            pg.wait_for_function("() => { const s = shareCard.spec(); return s && s.big; }", timeout=90000); return 'run'
        trip(path, bt, nm, wait=2500, wait2=25000)
    # ⑥ 새 카드: 공포탐욕(바깥 자료) · 가치 속도 — 자료를 받았을 때만 카드
    for path, key in (('fear/', 'fear'), ('moneyspeed/', 'moneyspeed')):
        pg = newpage(); pg.goto(SITE + path, wait_until='load'); pg.wait_for_timeout(6000)
        c = pg.evaluate("(k) => { const f = window.dcShareSpec && dcShareSpec[k]; const o = typeof f === 'function' ? f() : f; return { has: typeof f === 'function', o: o && { big: o.big, rows: (o.rows || []).length } }; }", key)
        if not c['has']:
            F('%s: 결과 카드 함수가 없음' % path)
        elif key == 'moneyspeed' and not (c['o'] and '%' in c['o']['big'] and c['o']['rows'] >= 3):
            F('%s: 가치 속도 카드가 비었음 %s' % (path, c))
        pg.close()
    # ⑦ ETF 차트 비교 로그 눈금: 축·눈금·끄고 켜기·주소·링크·확대 되돌리기
    pg = newpage()
    try:
        pg.goto(SITE + 'etf-compare/#e=K069500,USPY,UQQQ&p=MAX&lg=1', wait_until='load')
        pg.wait_for_function(SH_ETF_READY, timeout=60000)
        Y = "() => { const y = ECXdebug.S.chart.scales.y; return { type: y.type, min: y.min, max: y.max, ticks: y.ticks.map(t => t.label), box: document.getElementById('ecx-log').checked, hash: location.hash, data: ECXdebug.S.chart.data.datasets.every(d => d.data.every(p => p.y == null || p.y > 0)) }; }"
        a = pg.evaluate(Y)
        if a['type'] != 'logarithmic' or not a['box'] or not (a['min'] > 0) or len(a['ticks']) < 2 or not all(t.endswith('%') for t in a['ticks']) or not a['data']:
            F('ETF 로그 눈금: 축·눈금·점이 이상함 %s' % json.dumps(a, ensure_ascii=False)[:300])
        if '0%' not in a['ticks']:
            F('ETF 로그 눈금: 0% 눈금(출발선)이 없음 %s' % a['ticks'])
        tip = pg.evaluate("() => { const c = ECXdebug.S.chart, ds = c.data.datasets[0], i = ds.data.findIndex(p => p.y != null && Math.abs(p.y - 100) > 1); const t = c.options.plugins.tooltip.callbacks.label.call(c.tooltip, { parsed: { x: ds.data[i].x, y: ds.data[i].y }, dataset: ds }); return { t: t, y: ds.data[i].y }; }")
        exp = tip['y'] - 100
        if ('%+.2f' % exp).replace('-', '−').lstrip('+') not in tip['t'].replace('+', ''):
            F('ETF 로그 눈금: 풍선 수익률이 점(100 = 0%%)과 다름 %s (기대 %.2f%%)' % (tip['t'], exp))
        box = pg.locator('#ecx-chart').bounding_box()
        pg.mouse.move(box['x'] + box['width'] * 0.7, box['y'] + box['height'] / 2)
        for _ in range(4):
            pg.mouse.wheel(0, -300); pg.wait_for_timeout(100)
        pg.wait_for_timeout(400)
        z = pg.evaluate(Y)
        if z['type'] != 'logarithmic' or not (z['min'] > 0) or not (z['max'] / z['min'] < a['max'] / a['min']):
            F('ETF 로그 눈금: 확대해도 세로 범위가 좁아지지 않음 %s → %s' % ([a['min'], a['max']], [z['min'], z['max']]))
        pg.locator('#page-etfcmp .zp-reset').first.click(); pg.wait_for_timeout(300)
        rz = pg.evaluate(Y)
        if abs(rz['min'] - a['min']) > 1e-9 * a['max'] or abs(rz['max'] - a['max']) > 1e-9 * a['max']:
            F('ETF 로그 눈금: 전체 보기로 되돌려도 처음 범위가 아님 %s → %s' % ([a['min'], a['max']], [rz['min'], rz['max']]))
        pg.click('#ecx-log'); pg.wait_for_timeout(500)
        b = pg.evaluate(Y)
        if b['type'] != 'linear' or 'lg=1' in b['hash']:
            F('ETF 로그 눈금: 끄면 보통 눈금·주소에서 lg 빠져야 함 %s %s' % (b['type'], b['hash']))
        pg.click('#ecx-log'); pg.wait_for_timeout(500)
        u = send(pg)
        hs = (urllib.parse.parse_qs(urllib.parse.urlparse(u).query).get('hs') or [''])[0]
        if 'lg=1' not in hs:
            F('ETF 로그 눈금: 공유 링크에 lg=1 이 없음 %s' % u[:200])
        pg2 = newpage(); pg2.goto(u, wait_until='load'); pg2.wait_for_function(SH_ETF_READY, timeout=60000)
        c = pg2.evaluate(Y)
        if c['type'] != 'logarithmic' or not c['box']:
            F('ETF 로그 눈금: 받은 링크로 열면 로그 눈금이 아님 %s' % c['type'])
        pg2.close()
    except Exception as ex:
        F('ETF 로그 눈금 검사 실행: %s' % str(ex)[:200])
    pg.close()
    # ⑧ 내 저장함: 버튼 묶음 2(세금 방식 탭)·차트 탭까지 저장하고 되살림 (로컬만 — 가짜 Worker)
    if local:
        pg = newpage()
        try:
            pg.goto(SITE + 'kodex/', wait_until='load')
            pg.evaluate("() => localStorage.setItem('dc_auth', JSON.stringify({ token: 'share.test', exp: Math.floor(Date.now() / 1000) + 3600, user: { id: 1, nick: '검사' } }))")
            pg.goto(SITE + 'kodex/', wait_until='load'); pg.wait_for_timeout(2500)
            pg.evaluate("() => { const t = [...document.querySelectorAll('#page-simulator .tax-mode-tab')].find(b => !b.classList.contains('active')); t.click(); const c = [...document.querySelectorAll('#page-simulator .chart-tabs .chart-tab')].find(b => /월간/.test(b.textContent)); if (c) c.click(); }")
            pg.wait_for_timeout(500)
            a = pg.evaluate(SHARE_SNAP)
            pg.wait_for_selector('#dca-save', timeout=15000); pg.click('#dca-save')
            pg.wait_for_function("() => /내 저장함에 저장/.test((document.getElementById('dca-toast') || {}).textContent || '')", timeout=10000)
            n = max(saves) if saves else None
            if not n or not (saves[n]['data'] or {}).get('t'):
                F('내 저장함: 저장 자료에 버튼 묶음 2(t)가 없음 %s' % json.dumps(saves.get(n), ensure_ascii=False)[:200])
            else:
                pg.goto(SITE + 'kodex/', wait_until='load'); pg.wait_for_timeout(1500)
                pg.goto(SITE + 'kodex/?load=%d' % n, wait_until='load')
                pg.wait_for_function("() => /불러옴/.test((document.getElementById('dca-toast') || {}).textContent || '')", timeout=20000)
                pg.wait_for_timeout(3500)
                b = pg.evaluate(SHARE_SNAP)
                for k in sorted(set(a['d']['t']) | set(b['d']['t'])):
                    if a['d']['t'].get(k) != b['d']['t'].get(k):
                        F('내 저장함: 불러온 버튼 묶음이 다름 %s %r→%r' % (k, a['d']['t'].get(k), b['d']['t'].get(k)))
                if (a['card'] or {}).get('big') != (b['card'] or {}).get('big'):
                    F('내 저장함: 불러온 결과가 다름 %s → %s' % ((a['card'] or {}).get('big'), (b['card'] or {}).get('big')))
        except Exception as ex:
            F('내 저장함(버튼 묶음 2) 검사 실행: %s' % str(ex)[:200])
        pg.close()
    for e in perr[:3]:
        F('페이지 오류: ' + e)
    ctx.close()


# 같은 가격 자료(화면이 받은 prices.csv 글)로 Node 시뮬레이터 엔진(scripts/stratsim_fit.cjs)이 낸 '9sig·SMA 기본'(2010 1분기~2025 4분기) 숫자
SS_NODE_GOLD_JS = r"""const F = require(process.argv[1]), M = F.M, S = M.S;
S.saved = [['9sig', {}], ['sma', {}]].map(([t, p], k) => ({ id: 'g' + k, type: t, name: t + k, params: M.ssCleanParams(t, Object.assign(M.ssDefaults(t), p)), color: '#ffffff', hidden: false }));
const Q = M.DS.q; S.e = Q.findIndex((r) => r[0] === '2010-03-31'); S.x = Q.findIndex((r) => r[0] === '2025-12-31'); S.iPos = 333; S.mPos = M.ssMonthlyToPos(500); S.raise = '0'; S.ed = ''; S.xd = ''; S.editing = null; S.panel = null; S.infl = false; S.log = false; S.tx = null;
M.ssRender(); const m = M.R.metrics;
console.log(JSON.stringify({ n: M.R.labels.length, bh: [m.bh.cagr, m.bh.maxDD], cfg: [[m['cfg:g0'].cagr, m['cfg:g0'].maxDD], [m['cfg:g1'].cagr, m['cfg:g1'].maxDD]] }));"""

SS_NODE_SOXL_JS = r"""const F = require(process.argv[1]), M = F.M, S = M.S, SC = JSON.parse(process.argv[2]);
S.saved = SC.map((c, k) => ({ id: 'g' + k, type: c.t, name: c.n, params: M.ssCleanParams(c.t, Object.assign(M.ssDefaults(c.t), c.p)), color: '#ffffff', hidden: false }));
const Q = M.DS.q; S.e = Q.findIndex((r) => r[0] === '2010-03-31'); S.x = Q.findIndex((r) => r[0] === '2025-12-31'); S.iPos = 333; S.mPos = M.ssMonthlyToPos(500); S.raise = '0'; S.ed = ''; S.xd = ''; S.editing = null; S.panel = null; S.infl = false; S.log = false; S.tx = null;
M.ssRender(); const m = M.R.metrics, P = (M.SS_PDEF || {});
console.log(JSON.stringify({ n: M.R.labels.length, cfg: SC.map((c, k) => [m['cfg:g' + k].cagr, m['cfg:g' + k].maxDD]),
  opts: ['ul', 'sig', 'out', 'bga'].map(k => (P['sma.' + k] ? P['sma.' + k].opts.map(o => o[0]).slice(-8).join() : '')) }));"""

SS_GOLD_JS = """() => { const m = SSM.R.metrics; return { ready: SSM.ready(), n: SSM.R.labels.length, l0: SSM.R.labels[0], l1: SSM.R.labels[SSM.R.labels.length - 1],
  bh: [m.bh.cagr, m.bh.maxDD], inv: [m.invested.cagr], cfg: SSM.S.saved.map(c => { const x = m['cfg:' + c.id] || {}; return [c.type, x.cagr, x.maxDD, !!x.pending, x.error || null]; }) }; }"""


def stratsim_check(br, base, fail, ignorable):
    """[STRATSIM] 투자전략 시뮬레이터(/strategy-simulator/) · 9sig/SMA 과최적화 탐색기 · TQQQ 장중 흐름
    · 고정 구간(2010 1분기~2025 4분기) 9sig·SMA 기본 숫자 = 화면이 받은 같은 가격 자료로 돌린 Node 시뮬레이터 엔진 값(화면 코드가 Node 계산과 같은지 —
      상장 전 구간이 재현 식 갱신으로 조금 바뀌어도 그대로 맞음 · 엔진 자체의 고정 기준값은 tests/stratsim_test.cjs 가 고정 자료로 확인)
    · 전략 라이브러리 47개 · 써 보기(사용자 코드 전략은 격리 Worker 에서 계산 끝) · 분석 표 열림 · 분석 표 풍선 연평균 = 본 화면 연평균 · 로그 단추
    · 링크 복사 → 새 창 같은 숫자
    · 탐색기: 탭 6개 · 첫 탭 행 수 · '열기' 링크로 연 시뮬레이터(청산 2025 4분기)가 표의 연평균과 같음 · 장중 흐름 그려짐"""
    import base64
    ctx = br.new_context(viewport={'width': 1400, 'height': 900})
    try:
        ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=base.rstrip('/'))
    except Exception:
        pass
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(('스크립트 오류 ' + str(e)[:200], '')))
    pg.on('console', lambda m: errs.append((m.text, m.location.get('url', '') if m.location else '')) if m.type == 'error' else None)
    tok = lambda o: 'j' + base64.urlsafe_b64encode(json.dumps(o, ensure_ascii=False).encode()).decode().rstrip('=')
    try:
        # 1) 고정 구간 기준값 (tests/stratsim_test.cjs '9sig·SMA 기본') — 주소는 q0 없는 예전(1953 기준 분기 번호 e=228·x=291) 링크: 자료가 1971 부터로 바뀐 뒤에도 같은 분기(2010 1분기~2025 4분기)로 읽는지
        st = {'v': 1, 'i': 333, 'm': 500, 'a': '0', 'r': 4, 'e': 228, 'x': 291, 'hd': [], 'sc': [{'t': '9sig', 'n': '9sig', 'p': {}, 'c': '#e879f9'}, {'t': 'sma', 'n': 'SMA', 'p': {}, 'c': '#f59e0b'}]}
        pg.goto(base + 'strategy-simulator/#ss=' + tok(st), wait_until='load'); pg.wait_for_timeout(3500)
        g = pg.evaluate(SS_GOLD_JS)
        want = None
        try:
            txt = pg.evaluate("() => fetch('data/stratsim/prices.csv', { cache: 'no-store' }).then(r => r.text())")
            tf = os.path.join(tempfile.gettempdir(), 'ss_gold_prices_%d.csv' % os.getpid())
            with open(tf, 'w', encoding='utf-8') as f:
                f.write(txt)
            pr = subprocess.run(['node', '-e', SS_NODE_GOLD_JS, os.path.join(ROOT, 'scripts', 'stratsim_fit.cjs')], capture_output=True, text=True, timeout=180,
                                env=dict(os.environ, STRATSIM_PRICES=tf))
            os.remove(tf)
            want = json.loads(pr.stdout.strip().splitlines()[-1])
        except Exception as e:
            fail('strategy-simulator', 'Node 엔진 대조값 계산 실패: %s' % str(e)[:200])
        if want:
            ok = g['ready'] and g['n'] == 65 == want['n'] and g['l0'] == '2009-12-31' and g['l1'] == '2025-12-31' \
                and abs(g['bh'][0] - want['bh'][0]) < 1e-6 and abs(g['bh'][1] - want['bh'][1]) < 1e-6 and abs(g['bh'][0] - 40.12) < 0.5 \
                and len(g['cfg']) == 2 and abs(g['cfg'][0][1] - want['cfg'][0][0]) < 1e-6 and abs(g['cfg'][1][1] - want['cfg'][1][0]) < 1e-3
            if not ok:
                fail('strategy-simulator', '고정 구간 숫자가 Node 엔진과 다름: 화면 %s · Node %s' % (json.dumps(g, ensure_ascii=False)[:240], json.dumps(want)[:200]))
        # 1-0) SOXL·SOXX (2026-11-05 추가) · TECL·XLK (2026-11-27 추가) · ROM·IVV·VOO (2026-12-04 추가) · USD (2026-12-05 추가): SMA(사는 종목 SOXL·TECL·ROM·IVV·USD · 신호 SOXX·XLK·IVV·USD)·9sig(SOXL·TECL·VOO·USD) 숫자
        #      = 같은 가격 자료로 돌린 Node 엔진 · 자료 첫날(SOXL·SOXX·USD 1994-05-04 · TECL·XLK·ROM·IVV·VOO 1971-02-05) · 선택지 끝 = soxl·soxx·tecl·xlk·rom·ivv·voo·usd
        try:
            SC = [{'t': 'sma', 'n': 'SOXL SMA', 'p': {'ul': 'soxl', 'sig': 'soxx', 'bga': 'soxl'}, 'c': '#f59e0b'}, {'t': '9sig', 'n': '9sig SOXL', 'p': {'ul': 'soxl'}, 'c': '#e879f9'},
                  {'t': 'sma', 'n': 'TECL SMA', 'p': {'ul': 'tecl', 'sig': 'xlk', 'bga': 'tecl'}, 'c': '#c2185b'}, {'t': '9sig', 'n': '9sig TECL', 'p': {'ul': 'tecl'}, 'c': '#5c6bc0'},
                  {'t': 'sma', 'n': 'ROM SMA', 'p': {'ul': 'rom', 'sig': 'xlk', 'bga': 'rom'}, 'c': '#d84315'}, {'t': 'sma', 'n': 'IVV SMA', 'p': {'ul': 'ivv', 'sig': 'ivv', 'bga': 'ivv', 'out': 'voo'}, 'c': '#558b2f'},
                  {'t': '9sig', 'n': '9sig VOO', 'p': {'ul': 'voo', 'park': 'ivv'}, 'c': '#00838f'},
                  {'t': 'sma', 'n': 'USD SMA', 'p': {'ul': 'usd', 'sig': 'usd', 'bga': 'usd', 'out': 'soxx'}, 'c': '#e53935'}, {'t': '9sig', 'n': '9sig USD', 'p': {'ul': 'usd', 'park': 'soxx'}, 'c': '#6d4c41'}]
            pg.goto(base + 'strategy-simulator/#ss=' + tok(dict(st, sc=SC)), wait_until='load'); pg.wait_for_timeout(3500)
            gs = pg.evaluate("""() => { const m = SSM.R.metrics, d = SSM.DS.days, f = k => d.findIndex(r => r[k] > 0);
                return { ready: SSM.ready(), n: SSM.R.labels.length, cfg: SSM.S.saved.map(c => { const x = m['cfg:' + c.id] || {}; return [c.params.ul, x.cagr, x.maxDD, x.error || null]; }),
                         first: ['soxl', 'soxx', 'tecl', 'xlk', 'rom', 'ivv', 'voo', 'usd'].map(k => d[f(k)] && d[f(k)].date), last: ['soxl', 'soxx', 'tecl', 'xlk', 'rom', 'ivv', 'voo', 'usd'].map(k => d[d.length - 1][k] > 0) }; }""")
            txs = pg.evaluate("() => fetch('data/stratsim/prices.csv', { cache: 'no-store' }).then(r => r.text())")
            tf = os.path.join(tempfile.gettempdir(), 'ss_soxl_prices_%d.csv' % os.getpid())
            with open(tf, 'w', encoding='utf-8') as f:
                f.write(txs)
            pr = subprocess.run(['node', '-e', SS_NODE_SOXL_JS, os.path.join(ROOT, 'scripts', 'stratsim_fit.cjs'), json.dumps(SC)], capture_output=True, text=True, timeout=180,
                                env=dict(os.environ, STRATSIM_PRICES=tf))
            os.remove(tf)
            ws = json.loads(pr.stdout.strip().splitlines()[-1])
            okS = gs['ready'] and gs['n'] == ws['n'] == 65 and all(c[0] == sc['p']['ul'] and c[3] is None and abs(c[1] - w[0]) < 1e-6 and abs(c[2] - w[1]) < 1e-6 for c, w, sc in zip(gs['cfg'], ws['cfg'], SC)) \
                and len(gs['cfg']) == len(ws['cfg']) == 9 and gs['first'] == ['1994-05-04', '1994-05-04'] + ['1971-02-05'] * 5 + ['1994-05-04'] and gs['last'] == [True] * 8 and ws['opts'] == ['soxl,soxx,tecl,xlk,rom,ivv,voo,usd'] * 4
            if not okS:
                fail('strategy-simulator', 'SOXL·SOXX·TECL·XLK·ROM·IVV·VOO·USD 전략 숫자·자료·선택지 이상: 화면 %s · Node %s' % (json.dumps(gs, ensure_ascii=False)[:300], json.dumps(ws)[:240]))
        except Exception as e:
            fail('strategy-simulator', 'SOXL·SOXX·TECL·XLK·ROM·IVV·VOO·USD 검사 실패: %s' % str(e)[:200])
        # 1-0b) 기본값 (2026-12-04 사용자 결정): 돈 = 시작 $100,000 · 매달 $0 · 9sig·SMA 거래 비용 0.1%
        #       · 예전 기본 돈($10,000 + 매달 $500 · dv 없음)으로 저장된 브라우저 상태 → 새 기본 · dv 2 로 저장된 같은 값은 그대로(직접 고른 것)
        #       · 판 1 링크(v 1)의 기본 9sig·SMA 선은 비용을 적지 않았으면 예전 기본 0.02% (보낸 화면 그대로) · 판 2 링크는 새 기본 0.1%
        try:
            DEFJS = """() => ({ i: SSM.S.iPos, m: SSM.S.mPos, di: document.getElementById('ss-dinit').textContent, dm: document.getElementById('ss-dmon').textContent,
              c9: SSM.S.base['9sig'].cost, cs: SSM.S.base.sma.cost, g9: SSM.S.base['9sig'].g, h: location.hash })"""
            pd = ctx.new_page()
            pd.goto(base + 'strategy-simulator/', wait_until='load')
            pd.evaluate("() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dc_ss_')) localStorage.removeItem(k); }")
            res = {}
            for nm, ls in (('new', None), ('old', {'i': 333, 'm': 500, 'a': '0'}), ('kept', {'i': 333, 'm': 500, 'a': '0', 'dv': 2})):
                pd.evaluate("(o) => { if (o) localStorage.setItem('dc_ss_state_v1', JSON.stringify(o)); else localStorage.removeItem('dc_ss_state_v1'); }", ls)
                pd.goto(base + 'strategy-simulator/', wait_until='load'); pd.wait_for_function('() => window.SSM && SSM.ready()', timeout=60000); pd.wait_for_timeout(600)
                res[nm] = pd.evaluate(DEFJS)
            pd.evaluate("() => localStorage.removeItem('dc_ss_state_v1')")
            for nm, v in (('v1', 1), ('v2', 2)):
                pd.goto(base + 'strategy-simulator/#ss=' + tok({'v': v, 'i': 500, 'm': 0, 'a': '0', 'r': 4, 'e': 156, 'x': 219, 'q0': '1971-03-31', 'hd': [], 'b9': {'g': '12'}}), wait_until='load')
                pd.wait_for_function('() => window.SSM && SSM.ready()', timeout=60000); pd.wait_for_timeout(600)
                res[nm] = pd.evaluate(DEFJS)
            pd.close()
            okd = (res['new']['i'] == 500 and res['new']['m'] == 0 and res['new']['di'] == '$100.0K' and res['new']['dm'] == '$0' and res['new']['c9'] == '0.1' and res['new']['cs'] == '0.1'
                   and res['old']['i'] == 500 and res['old']['m'] == 0 and res['kept']['i'] == 333 and res['kept']['dm'] == '$500'
                   and res['v1']['c9'] == '0.02' and res['v1']['cs'] == '0.02' and res['v1']['g9'] == '12' and res['v2']['c9'] == '0.1' and res['v2']['cs'] == '0.1' and res['v2']['g9'] == '12')
            if not okd:
                fail('strategy-simulator', '기본값($100,000 · 매달 $0 · 비용 0.1%)·예전 저장값 옮기기·판 1 링크 비용 이상: %s' % json.dumps(res, ensure_ascii=False)[:600])
        except Exception as e:
            fail('strategy-simulator', '기본값 검사 실패: %s' % str(e)[:200])
        pg.goto(base + 'strategy-simulator/#ss=' + tok(st), wait_until='load'); pg.wait_for_timeout(3500)
        # 1-1) 정확한 날짜 달력: 연도·월 고르기 목록(사이트 공통 [CSEL] — <body> 끝에 뜸)을 눌러도 달력이 닫히지 않고 그 달로 바뀜 → 날짜 고르기 (2026-10-24 고침)
        for side, yv, mv in (('e', '2016', '8'), ('x', '2022', '5')):
            pg.click('#ss-pick-' + side); pg.wait_for_timeout(300)
            pg.click('.ss-dcal button.ss-dcy'); pg.wait_for_timeout(250)
            pg.click('.cs-menu.open .cs-opt[data-v="%s"]' % yv); pg.wait_for_timeout(250)
            ok1 = pg.evaluate("() => !!document.querySelector('.ss-dcal')")
            if ok1:
                pg.click('.ss-dcal button.ss-dcm'); pg.wait_for_timeout(250)
                pg.click('.cs-menu.open .cs-opt[data-v="%s"]' % mv); pg.wait_for_timeout(250)
            dc = pg.evaluate("() => { const p = document.querySelector('.ss-dcal'); if (!p) return null; const d = p.querySelector('.ss-dcd:not([disabled])'); return { y: p.querySelector('select.ss-dcy').value, m: p.querySelector('select.ss-dcm').value, yl: p.querySelector('button.ss-dcy').innerText, d: d && d.dataset.date }; }")
            want_ym = '%s-%02d' % (yv, int(mv) + 1)
            if not ok1 or not dc or dc['y'] != yv or dc['m'] != mv or yv not in dc['yl'] or not dc['d'] or not dc['d'].startswith(want_ym):
                fail('strategy-simulator', '날짜 달력(%s): 연도·월 목록에서 고르면 달력이 닫히거나 그 달로 안 바뀜: %s' % (side, dc)); pg.keyboard.press('Escape'); break
            pg.click('.ss-dcal .ss-dcd:not([disabled])'); pg.wait_for_timeout(1500)
            got = pg.evaluate("(s) => [s === 'e' ? SSM.S.ed : SSM.S.xd, !!document.querySelector('.ss-dcal')]", side)
            if got[0] != dc['d'] or got[1]:
                fail('strategy-simulator', '날짜 달력(%s): 고른 날짜가 들어가지 않음: %s (기대 %s)' % (side, got, dc['d']))
        # 1-2) 마우스 휠 확대·축소: 그림 영역 위 휠 = 기간 확대(세로축도 보이는 기간에) · [전체 보기] 보임 · Shift+휠 = 이동 · 더블클릭 = 전체 · 전체에서 더 줄이면 페이지 스크롤
        pg.evaluate("() => scrollTo(0, 0)"); pg.wait_for_timeout(200)
        zs = lambda: pg.evaluate("() => { const c = SSM.chart; return { n: c.data.labels.length, x0: c.scales.x.min, x1: c.scales.x.max, ymax: c.scales.y.max, btn: !document.getElementById('ss-zoom').hidden, sy: scrollY }; }")
        z0 = zs()
        pt = pg.evaluate("() => { const c = SSM.chart, r = c.canvas.getBoundingClientRect(), a = c.chartArea; return { x: r.left + a.left + (a.right - a.left) * 0.3, y: r.top + (a.top + a.bottom) / 2 }; }")
        pg.mouse.move(pt['x'], pt['y'])
        for _ in range(5): pg.mouse.wheel(0, -100); pg.wait_for_timeout(60)
        z1 = zs()
        pg.keyboard.down('Shift')
        for _ in range(2): pg.mouse.wheel(0, 100); pg.wait_for_timeout(60)
        pg.keyboard.up('Shift')
        z2 = zs()
        pg.mouse.dblclick(pt['x'], pt['y']); pg.wait_for_timeout(200)
        z3 = zs()
        for _ in range(2): pg.mouse.wheel(0, 100); pg.wait_for_timeout(120)
        z4 = zs()
        if not (z0['x0'] == 0 and z0['x1'] == z0['n'] - 1 and not z0['btn']
                and z1['x1'] - z1['x0'] < (z0['n'] - 1) * 0.6 and z1['btn'] and z1['ymax'] < z0['ymax']
                and z2['x0'] > z1['x0'] and z2['x1'] - z2['x0'] == z1['x1'] - z1['x0']
                and z3['x0'] == 0 and z3['x1'] == z3['n'] - 1 and not z3['btn'] and z4['sy'] > 0):
            fail('strategy-simulator', '휠 확대·축소 이상: 처음 %s · 확대 %s · Shift 이동 %s · 더블클릭 %s · 전체에서 줄이기 %s' % (z0, z1, z2, z3, z4))
        # 1-3) 기간 슬라이더 = 거래일 단위 (2026-11-28 — 예전엔 분기 단위): 손잡이를 끌면 분기말이 아닌 날로도 옮겨짐 · 손잡이 ←→ = 그 손잡이 하루 ·
        #      Shift+→ = 63거래일 · 분기 경계(진입 2015-12-31)에 놓으면 예전 분기 번호(ed 없음 · 숫자도 분기 번호로 넣은 화면과 같음) ·
        #      청산 End = 분기 번호(최신을 따라감) · 진입이 청산과 같은 분기여도 청산이 다음 분기로 밀리지 않음 · 달력으로 고른 분기말 = 분기 번호 ·
        #      ◀ = 분기 번호 하나씩 · 손잡이 위치·라벨 = 계산(R.ctx — 45-period.js ssPeriodDates 가 ssRender 와 같은 규칙인지)
        try:
            pg.goto(base + 'strategy-simulator/#ss=' + tok(st), wait_until='load'); pg.wait_for_function('() => window.SSM && SSM.ready()', timeout=60000); pg.wait_for_timeout(1500)
            SLS = """() => { const S = SSM.S, R = SSM.R, D = SSM.DS, t = [...document.querySelectorAll('#ss-range .ss-th')];
              return { e: S.e, x: S.x, ed: S.ed, xd: S.xd, en: R.ctx.entryDate, ex: R.ctx.exitDate, ei: D.idx.get(R.ctx.entryDate), xi: D.idx.get(R.ctx.exitDate),
                ae: +t[0].getAttribute('aria-valuenow'), ax: +t[1].getAttribute('aria-valuenow'), de: document.getElementById('ss-de').textContent, dx: document.getElementById('ss-dx').textContent, qmax: D.q.length - 1 }; }"""
            sl = lambda: pg.evaluate(SLS)
            days = pg.evaluate("() => SSM.DS.days.map(d => d.date)")
            qd = pg.evaluate("() => SSM.DS.q.map(r => r[0])")
            qset = set(qd)
            fmt = lambda d: '%d.%d.%d' % (int(d[:4]), int(d[5:7]), int(d[8:]))
            bad = []
            pg.evaluate("() => document.getElementById('ss-range').scrollIntoView({ block: 'center' })"); pg.wait_for_timeout(200)
            th = pg.locator('#ss-range .ss-th')
            bb = th.nth(0).bounding_box()
            cx, cy = bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2
            pg.mouse.move(cx, cy); pg.mouse.down()
            seen = []
            for k in range(1, 31):
                pg.mouse.move(cx + k, cy); pg.wait_for_timeout(25)
                seen.append(pg.evaluate("() => +document.querySelector('#ss-range .ss-th').getAttribute('aria-valuenow')"))
            pg.mouse.up(); pg.wait_for_timeout(300)
            a = sl(); dd = [days[i] for i in seen]
            if not (len(set(dd)) >= 8 and any(d not in qset for d in dd) and len(set(dd)) > len(set(d[:4] + str((int(d[5:7]) - 1) // 3) for d in dd))):
                bad.append('끌기가 거래일 단위가 아님 %s' % dd[:10])
            if not (a['ae'] == a['ei'] and a['ax'] == a['xi'] and a['de'] == fmt(a['en']) and a['dx'] == fmt(a['ex']) and a['ex'] == '2025-12-31' and a['xd'] == ''
                    and ((a['en'] in qset and a['ed'] == '') or (a['en'] not in qset and a['ed'] == a['en']))):
                bad.append('끌기 뒤 손잡이·라벨·계산이 다름 %s' % {k: a[k] for k in ('e', 'x', 'ed', 'xd', 'en', 'ex', 'ae', 'ei', 'de')})
            th.nth(0).focus(); i0 = sl()['ae']
            pg.keyboard.press('ArrowRight'); r1 = sl(); pg.keyboard.press('ArrowLeft'); r2 = sl(); pg.keyboard.press('Shift+ArrowRight'); r3 = sl()
            if not (r1['ae'] == r1['ei'] == i0 + 1 and r2['ei'] == i0 and r3['ei'] == i0 + 63 and r3['ex'] == '2025-12-31'):
                bad.append('손잡이 키(→ 하루 · ← 하루 · Shift+→ 63거래일) 이상 %s' % [i0, r1['ei'], r2['ei'], r3['ei'], r3['ex']])
            k15 = days.index('2015-12-31')
            pg.evaluate("(d) => { SSM.S.ed = d; SSM.render(); }", days[k15 - 3]); th.nth(0).focus()
            for _ in range(3): pg.keyboard.press('ArrowRight')
            r4 = sl()
            m1 = pg.evaluate("() => JSON.stringify(SSM.R.metrics)")
            m2 = pg.evaluate("(e) => { SSM.S.e = e; SSM.S.ed = ''; SSM.render(); return JSON.stringify(SSM.R.metrics); }", qd.index('2015-12-31') + 1)
            if not (r4['en'] == '2015-12-31' and r4['ed'] == '' and r4['e'] == qd.index('2015-12-31') + 1 and m1 == m2):
                bad.append('분기 경계(2015-12-31)가 분기 번호로 안 적히거나 숫자가 다름 %s' % {k: r4[k] for k in ('e', 'ed', 'en')})
            th.nth(1).focus(); pg.keyboard.press('End'); r5 = sl()
            pg.keyboard.press('ArrowLeft'); r6 = sl(); pg.keyboard.press('ArrowRight'); r7 = sl()
            if not (r5['ex'] == days[-1] and r5['xd'] == '' and r5['x'] == r5['qmax'] and r6['ex'] == days[-2] and (r6['xd'] == days[-2] or days[-2] in qset)
                    and r7['xd'] == '' and r7['x'] == r7['qmax'] and r7['en'] == '2015-12-31'):
                bad.append('청산 끝(최신 따라감)·하루 앞 이상 %s' % [{k: r[k] for k in ('x', 'xd', 'ex')} for r in (r5, r6, r7)])
            kx, kn = qd.index('2025-12-31'), days.index('2025-11-03')
            pg.evaluate("([x, d]) => { const S = SSM.S; S.x = x; S.xd = ''; S.e = x - 4; S.ed = d; SSM.render(); }", [kx, days[kn - 2]]); th.nth(0).focus()
            for _ in range(2): pg.keyboard.press('ArrowRight')
            r8 = sl()
            if not (r8['en'] == '2025-11-03' and r8['ex'] == '2025-12-31' and r8['xd'] == ''):
                bad.append('진입이 청산과 같은 분기일 때 청산이 밀림 %s' % {k: r8[k] for k in ('e', 'x', 'ed', 'xd', 'en', 'ex')})
            pg.click('#ss-pick-e'); pg.wait_for_timeout(300)
            pg.evaluate("() => { const p = document.querySelector('.ss-dcal'); p.querySelector('select.ss-dcy').value = '2025'; const m = p.querySelector('select.ss-dcm'); m.value = '5'; m.dispatchEvent(new Event('change', { bubbles: true })); }")
            pg.click('.ss-dcal .ss-dcd[data-date="2025-06-30"]'); pg.wait_for_timeout(300); r9 = sl()
            if not (r9['en'] == '2025-06-30' and r9['ed'] == '' and r9['e'] == qd.index('2025-06-30') + 1 and r9['ex'] == '2025-12-31'):
                bad.append('달력으로 고른 분기말이 분기 번호로 안 적힘 %s' % {k: r9[k] for k in ('e', 'ed', 'en', 'ex')})
            pg.click('#ss-play-l'); pg.wait_for_timeout(250); pg.click('#ss-play-l'); pg.wait_for_timeout(250); r10 = sl()
            if not (r10['e'] == r9['e'] - 1 and r10['x'] == r9['x'] - 1 and r10['ed'] == '' and r10['xd'] == ''):
                bad.append('◀ 한 걸음이 분기 번호 하나가 아님 %s' % [r9['e'], r9['x'], r10['e'], r10['x']])
            for b in bad:
                fail('strategy-simulator', '기간 슬라이더(거래일 단위): ' + b)
        except Exception as e:
            fail('strategy-simulator', '기간 슬라이더 검사 실패: %s' % str(e)[:200])
        # 2) 라이브러리 · 써 보기 (사용자 코드 전략)
        pg.evaluate("() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dc_ss_')) localStorage.removeItem(k); }")
        pg.goto(base + 'strategy-simulator/', wait_until='load'); pg.wait_for_timeout(2500)
        pg.click('#ss-libbtn'); pg.wait_for_timeout(1200)
        lib = pg.evaluate("() => ({ cards: document.querySelectorAll('.ss-lib-card').length, tries: [...document.querySelectorAll('.ss-lib-try')].map(b => +b.dataset.try) })")
        if lib['cards'] < 1 or not lib['tries']:
            fail('strategy-simulator', '전략 라이브러리 카드·써 보기 없음: %s' % lib)
        else:
            pg.click('.ss-lib-try[data-try="%d"]' % lib['tries'][-1]); pg.wait_for_timeout(5000)
            c = pg.evaluate(SS_GOLD_JS)['cfg']
            if len(c) != 1 or c[0][3] or c[0][4] or c[0][1] is None:
                fail('strategy-simulator', '라이브러리 써 보기 결과 이상: %s' % c)
        # 2-1) 관리자 전용 라이브러리 (2026-12-09 사용자 결정): #43 TQQQ SMA 200 · #45 SOXL SMA 160 · #46 TECL SMA 250 · #47 SPXL SMA 200 —
        #      관리자 아님 = 카드·검색·개수 칸·주소 #add-N 어디에도 없음 / 관리자(검사용 탭 __dcAdminTest — [ADMIN] 잠금만 풂) = 첫 쪽 9sig 바로 뒤 차례대로 · 검색 · #add-45 로 담김
        try:
            ADM = [43, 45, 46, 47]
            LJ = "() => ({ cards: [...document.querySelectorAll('.ss-lib-card')].map(c => +c.dataset.n), cnt: (document.querySelector('.ss-lib-cnt') || {}).textContent || '', badge: [...document.querySelectorAll('.ss-lib-card .ss-lib-adm')].map(b => +b.closest('.ss-lib-card').dataset.n) })"
            tot = {}
            for adm in (False, True):
                lp = ctx.new_page()
                if adm:
                    lp.add_init_script('window.__dcAdminTest = 1;')
                lp.goto(base + 'strategy-simulator/', wait_until='load'); lp.wait_for_function('() => window.SSM && SSM.ready()', timeout=60000)
                lp.evaluate("() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dc_ss_')) localStorage.removeItem(k); }")
                lp.click('#ss-libbtn'); lp.wait_for_timeout(1000)
                a = lp.evaluate(LJ)
                lp.fill('.ss-lib-q', 'SMA 160'); lp.wait_for_timeout(300); b = lp.evaluate(LJ)
                lp.fill('.ss-lib-q', 'SPXL'); lp.wait_for_timeout(300); c2 = lp.evaluate(LJ)
                lp.goto(base + 'strategy-simulator/#add-45', wait_until='load'); lp.wait_for_function('() => window.SSM && SSM.ready()', timeout=60000); lp.wait_for_timeout(1500)
                sv = lp.evaluate("() => SSM.S.saved.map(c => c.name)")
                m = re.match(r'(\d+)/(\d+)', a['cnt'])
                tot[adm] = int(m.group(2)) if m else -1
                if adm:
                    if a['cards'][:5] != [42] + ADM or a['badge'] != ADM or 45 not in b['cards'] or 47 not in c2['cards'] or 'SOXL SMA 160' not in sv:
                        fail('strategy-simulator', '관리자 전용 라이브러리(관리자): 첫 쪽 %s · \'관리자만\' 표시 %s · 검색 SMA 160 %s · SPXL %s · #add-45 %s · 개수 %r' % (a['cards'], a['badge'], b['cards'], c2['cards'], sv, a['cnt']))
                elif any(k in a['cards'] + b['cards'] + c2['cards'] for k in ADM) or 'SOXL SMA 160' in sv:   # sv: 같은 브라우저의 앞 단계가 담은 전략이 남아 있을 수 있어 이름으로
                    fail('strategy-simulator', '관리자 전용 라이브러리가 관리자 아닌 방문자에게 보임: 첫 쪽 %s · 검색 SMA 160 %s · SPXL %s · #add-45 %s · 개수 %r' % (a['cards'], b['cards'], c2['cards'], sv, a['cnt']))
                lp.evaluate("() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dc_ss_')) localStorage.removeItem(k); }")
                lp.close()
            if tot.get(True, -1) < 40 or tot.get(False) != tot.get(True) - len(ADM):
                fail('strategy-simulator', '라이브러리 개수 칸: 관리자 아님 %s · 관리자 %s (관리자 아님 = 관리자 − 4 여야)' % (tot.get(False), tot.get(True)))
        except Exception as e:
            fail('strategy-simulator', '관리자 전용 라이브러리 검사 실패: %s' % str(e)[:200])
        # 2-2) 손가락(휴대폰 · 2026-12-09 건의 게시판 버그 신고 '아이폰에서 날짜가 22년도 또는 09년도로만 됨'):
        #      손잡이 옆 채운 막대를 잡고 끌어도 가까운 손잡이 하나만 움직임(예전: 둘이 같이 — 청산이 끝이면 진입이 꼼짝 안 함) · 막대 아래쪽 끝을 눌러도 손잡이 ·
        #      청산 가까이 → 청산만 · 먼 곳 누르기 = 가까운 손잡이가 그리로 · 날짜 글자 누르기 = 달력 · 손잡이 24px · 안내 한 줄 보임
        try:
            mctx = br.new_context(viewport={'width': 360, 'height': 640}, device_scale_factor=3, is_mobile=True, has_touch=True, locale='ko-KR')
            mctx.route(TRACK_RE, lambda r: r.fulfill(status=200, content_type='application/javascript', body=''))
            mctx.add_init_script('window.__dcNoMemorial = true;')
            mp = mctx.new_page()
            cdp = mctx.new_cdp_session(mp)
            MS = "() => ({ ei: +document.querySelectorAll('#ss-range .ss-th')[0].getAttribute('aria-valuenow'), xi: +document.querySelectorAll('#ss-range .ss-th')[1].getAttribute('aria-valuenow'), ed: SSM.S.ed, xd: SSM.S.xd, de: document.getElementById('ss-de').textContent, dx: document.getElementById('ss-dx').textContent })"
            def mfresh():   # 저장된 화면 상태를 지우고 기본(진입 2009-12-31 · 청산 최신)으로 다시 엶
                mp.evaluate("() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dc_ss_')) localStorage.removeItem(k); }")
                mp.goto(base + 'strategy-simulator/', wait_until='load'); mp.wait_for_function('() => window.SSM && SSM.ready()', timeout=60000)
                mp.evaluate("() => { document.getElementById('ss-range').scrollIntoView({ block: 'center' }); }"); mp.wait_for_timeout(300)
                return mp.evaluate(MS)
            def mbox(sel): return mp.evaluate("s => { const r = document.querySelector(s).getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }", sel)
            def mt(t, x, y): cdp.send('Input.dispatchTouchEvent', {'type': t, 'touchPoints': [] if t == 'touchEnd' else [{'x': x, 'y': y}]})
            def mdrag(x0, y0, x1):
                mt('touchStart', x0, y0)
                for i in range(1, 9):
                    mt('touchMove', x0 + (x1 - x0) * i / 8, y0); mp.wait_for_timeout(25)
                mt('touchEnd', x1, y0); mp.wait_for_timeout(500)
                return mp.evaluate(MS)
            mp.goto(base + 'strategy-simulator/', wait_until='load'); mp.wait_for_function('() => window.SSM && SSM.ready()', timeout=60000)
            s0 = mfresh(); te, rg = mbox('#ss-range .ss-th[data-h="e"]'), mbox('#ss-range')
            cx, cy = te[0] + te[2] / 2, te[1] + te[3] / 2
            mbad = []
            if te[2] < 23 or rg[3] < 40:
                mbad.append('손가락 화면 손잡이·막대가 작음 손잡이 %.0fpx · 막대 높이 %.0fpx' % (te[2], rg[3]))
            r0 = mdrag(cx + 10, cy, cx + 10)   # 손잡이 가까이를 톡 누르기만 = 그대로(누르는 순간 손잡이가 튀지 않음)
            if r0 != s0:
                mbad.append('진입 손잡이 바로 옆을 누르기만 했는데 날짜가 바뀜 %s → %s' % (s0, r0))
            mfresh(); r1 = mdrag(cx + 14, cy, cx + 54)
            if not (r1['ei'] > s0['ei'] and r1['xi'] == s0['xi']):
                mbad.append('진입 손잡이 옆(채운 막대)을 잡고 오른쪽으로 끌었는데 진입만 움직이지 않음 %s → %s' % (s0, r1))
            mfresh(); r2 = mdrag(cx, rg[1] + rg[3] - 3, cx + 40)
            if not (r2['ei'] > s0['ei'] and r2['xi'] == s0['xi']):
                mbad.append('막대 아래쪽 끝을 눌러 끌었는데 진입이 안 움직임 %s' % r2)
            mfresh(); r3 = mdrag(rg[0] + rg[2] * 0.92, cy, rg[0] + rg[2] * 0.8)
            if not (r3['xi'] < s0['xi'] and r3['ei'] == s0['ei']):
                mbad.append('청산 가까이를 잡고 왼쪽으로 끌었는데 청산만 움직이지 않음 %s' % r3)
            mfresh(); r4 = mdrag(rg[0] + rg[2] * 0.15, cy, rg[0] + rg[2] * 0.15)
            if not (r4['ei'] < s0['ei'] and r4['xi'] == s0['xi']):
                mbad.append('먼 곳(왼쪽 15%%)을 눌렀는데 진입 손잡이가 그리로 안 옴 %s' % r4)
            mfresh(); mp.tap('#ss-de'); mp.wait_for_timeout(400)
            c1 = mp.evaluate("() => !!document.querySelector('.ss-dcal') && document.getElementById('ss-pick-e').classList.contains('open')")
            mp.tap('#ss-de'); mp.wait_for_timeout(400)
            c2 = mp.evaluate("() => !document.querySelector('.ss-dcal')")
            hint = mp.evaluate("() => { const h = document.getElementById('ss-phint'); return !!h && getComputedStyle(h).display !== 'none' && h.getBoundingClientRect().height > 10; }")
            if not (c1 and c2):
                mbad.append('날짜 글자를 눌러 달력 열기·닫기 이상 열림 %s · 다시 눌러 닫힘 %s' % (c1, c2))
            if not hint:
                mbad.append('손가락 화면 안내 한 줄(.ss-phint)이 안 보임')
            for b in mbad:
                fail('strategy-simulator', '휴대폰 기간 슬라이더: ' + b)
            mp.evaluate("() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dc_ss_')) localStorage.removeItem(k); }")
            mctx.close()
        except Exception as e:
            fail('strategy-simulator', '휴대폰 기간 슬라이더 검사 실패: %s' % str(e)[:200])
        # 3) 분석 표
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        pg.click('#ss-an-open'); pg.wait_for_timeout(6000)
        an = pg.evaluate("() => ({ open: SSM.S.an.open, cells: document.querySelectorAll('[data-an-cell], .ss-an-cell, .ssa-cell').length })")
        if not an['open']:
            fail('strategy-simulator', '분석 표가 열리지 않음: %s' % an)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        # 3-1) 분석 표 칸 풍선의 기간 연평균(전략·비교) = 같은 구간으로 맞춘 본 화면 '연평균 수익률' · 로그 단추 = 본 차트 로그와 같은 설정
        try:
            sa = {'v': 1, 'i': 333, 'm': 500, 'a': '0', 'r': 4, 'e': 228, 'x': 291, 'hd': [], 'sc': [{'t': 'sma', 'n': 'SMA', 'p': {}, 'c': '#f59e0b'}], 'am': 1, 'as': 'cfg:0', 'ab': 'compounded'}
            pg.evaluate("() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dc_ss_')) localStorage.removeItem(k); }")   # 앞 단계에서 저장한 전략이 섞이지 않게
            pa = ctx.new_page()
            pa.goto(base + 'strategy-simulator/#ss=' + tok(sa), wait_until='load')
            pa.wait_for_function("() => window.SSM && SSM.ready() && window.SSAN && document.querySelector('#ss-an-grid td[data-v]') && !SSAN.busy()", timeout=90000)
            pa.wait_for_timeout(300)
            cell = pa.query_selector('#ss-an-grid td[data-yp="2000:20"]')
            cell.scroll_into_view_if_needed(); cell.hover(); pa.wait_for_timeout(200)
            tt = pa.inner_text('#ss-an-tip')
            m1, m2 = re.search(r'연평균 ([+−-]?[\d.]+)%', tt), re.search(r'\(연 ([+−-]?[\d.]+)%\)', tt)
            pa.mouse.move(3, 3); pa.click('#ss-an-log'); pa.wait_for_timeout(400)
            cell.hover(); pa.wait_for_timeout(200)
            lg = pa.evaluate("() => ({ s: SSM.S.log, main: document.getElementById('ss-log').getAttribute('aria-pressed'), cap: !!document.querySelector('#ss-an-tip .ss-an-mlg') })")
            mm = pa.evaluate("""() => { const Q = SSM.DS.q, last = (y) => { let k = -1; Q.forEach((r, i) => { if (+r[0].slice(0, 4) === y) k = i; }); return k; };
              const S = SSM.S, k = S.an.strategy; S.an.open = false; document.getElementById('ss-an').hidden = true; S.e = last(1999) + 1; S.x = last(2019); SSM.render(); const M = SSM.R.metrics;
              return { st: M[k] ? M[k].cagr : NaN, bl: M.invested.cagr, d0: SSM.R.ctx.entryDate, d1: SSM.R.ctx.exitDate }; }""")
            pa.close()
            got = [float(m.group(1).replace('−', '-')) if m else None for m in (m1, m2)]
            if None in got or abs(round(mm['st'], 2) - got[0]) > 0.0051 or abs(round(mm['bl'], 2) - got[1]) > 0.0051:
                fail('strategy-simulator', '분석 표 풍선 연평균 %s 이 본 화면(%s~%s) %.4f / %.4f 와 다름' % (got, mm['d0'], mm['d1'], mm['st'], mm['bl']))
            if not (lg['s'] and lg['main'] == 'true' and lg['cap']):
                fail('strategy-simulator', '분석 창 로그 단추 이상: %s' % lg)
        except Exception as ex:
            fail('strategy-simulator', '분석 표 연평균·로그 검사 오류: %s' % str(ex)[:200])
        # 4) 링크 복사 → 새 창
        pg.click('#ss-share'); pg.wait_for_timeout(700)
        url = pg.evaluate("() => navigator.clipboard.readText().catch(() => '')")
        if '#ss=' not in (url or ''):
            fail('strategy-simulator', '링크 복사 결과 이상: %s' % (url or '')[:120])
        else:
            a1 = pg.evaluate(SS_GOLD_JS)
            p2 = ctx.new_page()
            p2.goto(base + 'strategy-simulator/' + url[url.index('#'):], wait_until='load'); p2.wait_for_timeout(6000)
            a2 = p2.evaluate(SS_GOLD_JS)
            if json.dumps(a1['cfg']) != json.dumps(a2['cfg']) or a1['bh'] != a2['bh']:
                fail('strategy-simulator', '공유 링크로 연 화면 숫자가 다름: %s / %s' % (a1['cfg'], a2['cfg']))
            p2.close()
        # 5) 과최적화 탐색기
        for path, n0 in (('9sig-overfit/', 168), ('sma-overfit/', 1512)):
            pg.goto(base + path, wait_until='load'); pg.wait_for_timeout(2500)
            t = pg.evaluate("() => ({ tabs: document.querySelectorAll('.ssf-tab').length, rows: document.querySelectorAll('#ssf-tbl tbody tr').length, "
                            "href: (document.querySelector('#ssf-tbl tbody tr a.ssf-go') || {}).getAttribute ? document.querySelector('#ssf-tbl tbody tr a.ssf-go').getAttribute('href') : '', "
                            "cagr: (document.querySelector('#ssf-tbl tbody tr td:nth-child(3)') || {}).innerText })")
            if t['tabs'] != 6 or t['rows'] != n0:
                fail(path, '탭 %d개 · 첫 탭 %d행 (기대 6 · %d)' % (t['tabs'], t['rows'], n0))
                continue
            o = json.loads(base64.urlsafe_b64decode(t['href'].split('#ss=j')[1] + '=='))
            # 계산 조건 (2026-11-28 사용자 결정): SMA = 거래 비용 0.1% · 양도세 22% · 분배금 원천징수 15% — 열기 링크와 표 위 조건 줄이 같은 값 · 9sig = 세금 없음
            cond = pg.evaluate("() => (document.getElementById('ssf-cond') || {}).innerText || ''")
            lp = (o.get('sc') or [{}])[0].get('p') or {}
            if path == 'sma-overfit/':
                if (lp.get('cost'), lp.get('tax'), lp.get('wht')) != ('0.1', '22', '15') or not all(x in cond for x in ('0.1%', '양도세 22%', '원천징수 15%')):
                    fail(path, "계산 조건이 '거래 비용 0.1% · 양도세 22% · 원천징수 15%' 가 아님 — 열기 링크 %s · 조건 줄 %r" % ({k: lp.get(k) for k in ('cost', 'tax', 'wht')}, cond))
            elif '세금 없음' not in cond or lp.get('tax') not in (None, '0') or lp.get('cost') != '0.1' or '거래 비용(수수료·슬리피지) 0.1%' not in cond:
                fail(path, '계산 조건 줄·링크 이상 (기대: 거래 비용 0.1% · 세금 없음 — 2026-12-04): %r · %s · %s' % (cond, lp.get('tax'), lp.get('cost')))
            # 넣은 돈 (2026-12-04 사용자 결정): 열기 링크 = 판 2 · 시작 $100,000(슬라이더 500) · 매달 $0
            if (o.get('v'), o.get('i'), o.get('m')) != (2, 500, 0):
                fail(path, '열기 링크의 돈·판이 시작 $100,000 · 매달 $0 · 판 2 가 아님: %s' % ({k: o.get(k) for k in ('v', 'i', 'm')}))
            # 낙폭 최소 탭 아래 글 = 세후 하한(cagrMinNet · 2026-11-29 사용자 결정)과 그 하한을 넘는 개수 — 받은 표 자료로 셈
            if path == 'sma-overfit/':
                dd = pg.evaluate("""async () => { const D = await (await fetch('data/stratsim/fit-sma.json', { cache: 'no-cache' })).json();
                  const ci = D.cols.indexOf('cagr'), out = [];
                  for (const t of D.tabs.filter((x) => x.goal === 'dd')) {
                    document.querySelector('.ssf-tab[data-k="' + t.key + '"]').click(); await new Promise((r) => setTimeout(r, 300));
                    out.push({ key: t.key, net: t.cagrMinNet, ok: t.rows.filter((r) => r[ci] >= t.cagrMinNet).length, foot: (document.querySelector('.ssf-foot') || {}).innerText || '' });
                  }
                  document.querySelector('.ssf-tab').click(); return out; }""")
                for x in dd:
                    if x['net'] is None or ('세후 연평균 %s%%' % x['net']) not in x['foot'] or ('넘는 것은 %d개' % x['ok']) not in x['foot']:
                        fail(path, '낙폭 최소 %s 아래 글이 세후 하한 %s%%·%s개와 다름: %r' % (x['key'], x['net'], x['ok'], x['foot'][:160]))
            # 끝 = 2025-12-31 (맞춘 구간 끝) — 분기 번호는 링크의 q0(자료 첫 분기말)부터 셈 · q0 없으면 예전 1953-03-31 기준
            qk = lambda d: int(d[:4]) * 4 + (int(d[5:7]) - 1) // 3
            o['x'] = qk('2025-12-31') - qk(o.get('q0') or '1953-03-31')
            # 앞 단계(라이브러리 써 보기)가 이 브라우저에 저장한 전략이 목록 앞에 남지 않게 — 링크로 받은 전략만 보이도록
            pg.evaluate("() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dc_ss_')) localStorage.removeItem(k); }")
            p3 = ctx.new_page()
            p3.goto(base + 'strategy-simulator/#ss=' + tok(o), wait_until='load'); p3.wait_for_timeout(4000)
            c3 = p3.evaluate(SS_GOLD_JS)['cfg']
            p3.close()
            if not c3 or ('+%.1f%%' % c3[0][1]) != t['cagr']:
                fail(path, "'열기'로 연 시뮬레이터 연평균 %s 가 표(%s)와 다름" % (c3[0][1] if c3 else None, t['cagr']))
        # 6) 장중 흐름
        pg.goto(base + 'tqqq-intraday/', wait_until='load'); pg.wait_for_timeout(4000)
        ii = pg.evaluate("() => { const r = document.getElementById('ssi-app'); return r ? { svg: r.querySelectorAll('svg path, svg polyline').length, txt: r.innerText.length } : null; }")
        if not ii or ii['svg'] < 5:
            fail('tqqq-intraday', '장중 흐름이 그려지지 않음: %s' % ii)
    except Exception as ex:
        fail('strategy-simulator', '화면 검사 실행 오류: %s' % str(ex)[:300])
    for t, u in errs:
        if not ignorable(t, u):
            fail('strategy-simulator', '콘솔 오류: ' + t[:200])
            break
    ctx.close()


MEM_STATE = """() => { const o = document.getElementById('dc-memorial'); if (!o) return null;
  const b = o.querySelector('.dcmem-box'), r = b.getBoundingClientRect(), img = o.querySelector('img'), act = o.querySelector('.dcmem-act').getBoundingClientRect();
  return { txt: b.innerText, img: img && img.complete ? img.naturalWidth : -1, inBox: b.contains(document.activeElement), lock: document.documentElement.style.overflow,
    box: [r.left, r.top, r.right, r.bottom], act: [act.top, act.bottom], vw: document.documentElement.clientWidth, vh: innerHeight,
    sw: document.documentElement.scrollWidth, bsw: b.scrollWidth, bcw: b.clientWidth, links: [...o.querySelectorAll('.dcmem-src a')].map(a => a.href),
    rib: o.querySelectorAll('.dcmem-rb').length, fl: !!o.querySelector('.dcmem-fl'), role: b.getAttribute('role'), modal: b.getAttribute('aria-modal') }; }"""


def memorial_check(br, base, fail, en_path, learn_path):
    """[MEMORIAL] 워런 버핏 추모 팝업(assets/memorial/buffett.js) — 2026-12-02 ~ 12-08(한국 시간) 1주일 (시계를 그 기간으로 고정해 언제 돌려도 같은 결과)
    · 기간 안: 홈·도구·영어판·투자 공부 글·자본가 서재에서 뜸 · 그림(600px)·근조 리본·국화·글·출처 링크 · 포커스가 팝업 안 · 스크롤 잠금
    · 화면 폭 4개(320×568 · 390×844 · 768×1024 · 1440×900): 가로 넘침 없이 팝업이 화면 안, 버튼 줄이 보임
    · 닫아도 새로고침·새로 들어오면 다시 뜸(2026-12-02 17:43 사용자) · 같은 탭에서 사이트 안 다른 페이지로 옮김·뒤로 가기 → 안 뜸
    · Esc · 바깥 누름 · 닫기 → 닫히고 잠금 풀림 · Tab 이 팝업 밖으로 안 나감
    · '오늘 하루 보지 않기' → 그날 자정(한국 시간)까지 새로고침·새 탭에서도 안 뜨고 다음 날 다시 뜸
    · 기간 밖(12-01 23:59 · 12-09 00:00) → 안 뜸 · 12-08 23:59 → 뜸 · 다른 검사 브라우저(__dcNoMemorial) → 안 뜸
    · 팝업 스크립트·그림 요청 오류 없음"""
    import datetime as dt
    KST = dt.timezone(dt.timedelta(hours=9))
    at = lambda d, h=17, mi=0: dt.datetime(2026, 12, d, h, mi, tzinfo=KST)
    probs = []
    def setnow(c, t):   # Date.now 만 고정 — Playwright clock 은 performance 까지 바꿔 새로고침·뒤로 가기 구분(navigation 항목)이 사라짐
        c.add_init_script('Date.now = () => %d;' % int(t.timestamp() * 1000))   # 나중에 더한 것이 이김
    def mk(t, w=1440, h=900, patched=False):
        c = (br.new_context if patched else (lambda **k: _NEW_CTX0(br, **k)))(viewport={'width': w, 'height': h}, locale='ko-KR')
        c.route(TRACK_RE, lambda r: r.fulfill(status=200, content_type='application/javascript', body=''))
        setnow(c, t)
        def watch(pg):
            pg.on('pageerror', lambda e: probs.append('스크립트 오류: %s' % e) if 'memorial' in (getattr(e, 'stack', '') or '') else None)
            pg.on('response', lambda r: probs.append('HTTP %d %s' % (r.status, r.url)) if '/assets/memorial/' in r.url and r.status >= 400 else None)
        c.on('page', watch)
        return c
    def opened(pg, path):   # 주소로 바로 들어옴(새 접속 · referrer 없음)
        pg.goto(base + path, wait_until='load')
        return settle(pg)
    def inside(pg, path):   # 사이트 안 링크로 옮김(같은 사이트 referrer)
        with pg.expect_navigation(wait_until='load'):
            pg.evaluate("p => { location.href = new URL(p, document.baseURI).href; }", path)
        return settle(pg)
    def reloaded(pg):
        pg.reload(wait_until='load')
        return settle(pg)
    def shut(pg):
        pg.click('.dcmem-ok'); pg.wait_for_timeout(80)
    def settle(pg):
        try: pg.wait_for_function("() => { const i = document.querySelector('#dc-memorial img'); return document.readyState === 'complete' && (!i || i.complete); }", timeout=8000)
        except Exception: pass
        pg.wait_for_timeout(150)
        return pg.evaluate(MEM_STATE)
    try:
        # 1) 기간 안 · 화면 폭 4개 — 모양·글·출처·포커스·넘침
        for w, h in ((320, 568), (390, 844), (768, 1024), (1440, 900)):
            c = mk(at(2), w, h); pg = c.new_page(); s = opened(pg, '')
            if not s: fail('memorial', '%dpx: 기간 안(12-02 17:00)인데 홈에서 추모 팝업이 안 뜸' % w); c.close(); continue
            need = ['워런 버핏을 추모합니다', '1930. 8. 30 – 2026. 12. 1', '미국 현지시간 · 향년 96세', '버크셔 해서웨이', '19.9%', '10.4%', '삼가 고인의 명복을 빕니다', '오늘 하루 보지 않기', '닫기']
            miss = [x for x in need if x not in s['txt']]
            if miss: fail('memorial', '%dpx: 팝업 글에 없음 %s' % (w, miss))
            if s['img'] != 600: fail('memorial', '%dpx: 추모 그림이 안 불러와짐 (naturalWidth %s)' % (w, s['img']))
            if s['rib'] != 2 or not s['fl']: fail('memorial', '%dpx: 근조 리본 2개·국화 그림이 없음 (%s · %s)' % (w, s['rib'], s['fl']))
            if s['role'] != 'dialog' or s['modal'] != 'true' or not s['inBox']: fail('memorial', '%dpx: 대화상자 표시·포커스 이상 (role %s · aria-modal %s · 포커스 안 %s)' % (w, s['role'], s['modal'], s['inBox']))
            if s['lock'] != 'hidden': fail('memorial', '%dpx: 팝업이 열렸는데 뒤 화면 스크롤이 잠기지 않음' % w)
            L, T, R, B = s['box']
            if L < 0 or T < 0 or R > s['vw'] + 0.5 or B > s['vh'] + 0.5 or s['sw'] > s['vw'] + 1 or s['bsw'] > s['bcw'] + 1:
                fail('memorial', '%dpx: 팝업이 화면 밖으로 나가거나 가로로 넘침 (상자 %s · 화면 %d×%d · 문서 폭 %d · 상자 안 폭 %d/%d)' % (w, [round(x) for x in s['box']], s['vw'], s['vh'], s['sw'], s['bsw'], s['bcw']))
            if s['act'][1] > s['vh'] + 0.5 or s['act'][0] < T:
                fail('memorial', '%dpx: 닫기 버튼 줄이 화면에 안 보임 (%s · 화면 높이 %d)' % (w, [round(x) for x in s['act']], s['vh']))
            for want in ('berkshirehathaway.com/dec0126.pdf', 'flickr.com/photos/9887729@N03/4395161160', 'creativecommons.org/licenses/by/2.0'):
                if not any(want in u for u in s['links']): fail('memorial', '%dpx: 출처 링크 없음 %s' % (w, want))
            if w == 390:   # Tab 이 팝업 밖으로 안 나감 (처음 포커스는 상자 자체 → 첫 키가 Shift+Tab 이어도 안쪽)
                outside = []
                for k, key in enumerate(['Shift+Tab'] + ['Tab'] * 7 + ['Shift+Tab'] * 3):
                    pg.keyboard.press(key)
                    if not pg.evaluate("document.getElementById('dc-memorial').contains(document.activeElement)"): outside.append(k)
                if outside: fail('memorial', 'Tab 으로 팝업 밖에 포커스가 감 (%s번째)' % outside)
            if w == 1440:  # 닫아도 새로고침 → 다시 뜸 · 사이트 안 다른 페이지·뒤로 가기 → 안 뜸 · 새로 들어옴 → 뜸
                shut(pg)
                if not reloaded(pg): fail('memorial', '닫은 뒤 새로고침했는데 추모 팝업이 다시 안 뜸')
                else:
                    shut(pg)
                    if inside(pg, 'loan/'): fail('memorial', '같은 탭에서 사이트 안 다른 페이지(링크)로 옮겼는데 추모 팝업이 또 뜸')
                    if not reloaded(pg): fail('memorial', '사이트 안 링크로 온 페이지(같은 사이트 referrer)에서 새로고침했는데 추모 팝업이 안 뜸')
                    else: shut(pg)
                    pg.go_back(wait_until='load')
                    if settle(pg): fail('memorial', '뒤로 가기로 돌아왔는데 추모 팝업이 또 뜸')
                    if not reloaded(pg): fail('memorial', '사이트 안을 옮겨 다닌 뒤 새로고침했는데 추모 팝업이 안 뜸')
                    else:
                        shut(pg)
                        if not opened(pg, 'fx/'): fail('memorial', '같은 탭이라도 주소로 새로 들어왔는데 추모 팝업이 안 뜸')
            c.close()
        # 2) 닫기 3가지 — Esc · 바깥 누름 · 닫기 버튼 (잠금 풀림 · '오늘 하루' 기록 안 함)
        for how in ('Esc', '바깥', '닫기'):
            c = mk(at(3, 10), 390, 844); pg = c.new_page()
            if not opened(pg, 'loan/'): fail('memorial', '%s 검사: 도구 페이지(loan/)에서 팝업이 안 뜸' % how); c.close(); continue
            if how == 'Esc': pg.keyboard.press('Escape')
            elif how == '바깥': pg.mouse.click(6, 6)
            else: pg.click('.dcmem-ok')
            pg.wait_for_timeout(100)
            r = pg.evaluate("() => ({ open: !!document.getElementById('dc-memorial'), lock: document.documentElement.style.overflow, hide: localStorage.getItem('dc-mem-buffett-hide') })")
            if r['open'] or r['lock'] == 'hidden' or r['hide']: fail('memorial', '%s 로 닫기 이상: %s' % (how, r))
            elif not reloaded(pg): fail('memorial', '%s 로 닫은 뒤 새로고침했는데 다시 안 뜸' % how)
            c.close()
        # 3) 오늘 하루 보지 않기 → 새 탭에서도 그날 자정(한국 시간)까지 안 뜸 · 다음 날 다시 뜸
        c = mk(at(4, 23, 30), 1440, 900); pg = c.new_page()
        if not opened(pg, ''): fail('memorial', "'오늘 하루' 검사: 팝업이 안 뜸")
        else:
            pg.click('.dcmem-today'); pg.wait_for_timeout(100)
            hide = pg.evaluate("+localStorage.getItem('dc-mem-buffett-hide')")
            want = int(dt.datetime(2026, 12, 5, 0, 0, tzinfo=KST).timestamp() * 1000)
            if hide != want: fail('memorial', "'오늘 하루 보지 않기' 기록 %s ≠ 그날 자정(한국 시간) %d" % (hide, want))
            if reloaded(pg): fail('memorial', "'오늘 하루 보지 않기' 뒤 새로고침했는데 또 뜸")
            if opened(c.new_page(), 'fx/'): fail('memorial', "'오늘 하루 보지 않기' 뒤 같은 날 새 탭에서 또 뜸")
            setnow(c, at(5, 0, 1))
            if not opened(c.new_page(), 'fx/'): fail('memorial', "'오늘 하루 보지 않기' 다음 날(12-05 00:01)에 다시 안 뜸")
        c.close()
        # 4) 기간 경계
        for t, want, name in ((at(1, 23, 59), False, '12-01 23:59'), (at(2, 0, 0), True, '12-02 00:00'), (at(8, 23, 59), True, '12-08 23:59'), (at(9, 0, 0), False, '12-09 00:00')):
            c = mk(t); got = bool(opened(c.new_page(), ''))
            if got != want: fail('memorial', '%s(한국 시간): 팝업 %s (기대 %s)' % (name, '뜸' if got else '안 뜸', '뜸' if want else '안 뜸'))
            c.close()
        # 5) 영어판 · 투자 공부 글 · 자본가 서재
        for path, en in ((en_path, True), (learn_path, False), ('books/', False)):
            if not path: continue
            c = mk(at(6), 390, 844); s = opened(c.new_page(), path)
            if not s: fail(path, '추모 팝업이 안 뜸')
            elif s['img'] != 600: fail(path, '추모 그림이 안 불러와짐 (%s)' % s['img'])
            elif en and ('Remembering Warren Buffett' not in s['txt'] or 'Dec 1, 2026' not in s['txt'] or re.search('[가-힣]', s['txt'])):
                fail(path, '영어판 추모 팝업 글 이상(영문·날짜·한글 섞임): ' + s['txt'][:160])
            c.close()
        # 6) 다른 검사 브라우저(br.new_context = __dcNoMemorial)에서는 안 뜸
        c = mk(at(2), patched=True)
        if opened(c.new_page(), ''): fail('memorial', '다른 검사용 브라우저(__dcNoMemorial)에서도 팝업이 떠 다른 검사를 가림')
        c.close()
    except Exception as e:
        fail('memorial', '검사 중 예외: %s' % str(e)[:300])
    for p in sorted(set(probs))[:5]:
        fail('memorial', p)


def serve(root):
    handler = functools.partial(Quiet, directory=root)
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 0), handler)
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, 'http://127.0.0.1:%d/' % httpd.server_address[1]


def earn_data_check(fail, d, where='earn'):
    """data/earnings.json 형식·내용 (로컬은 저장소 파일, 배포는 사이트가 받은 자료)"""
    import datetime as _dt
    kr, usall = d.get('kr') or [], d.get('us') or []
    us = [r for r in usall if not r.get('x')]          # 미국 TOP 100 (x = TOP 100 밖 SOX 종목)
    sox = (d.get('sox') or {}).get('s') or []
    if not 20 <= len(sox) <= 40: fail(where, '필라델피아 반도체(SOX) 구성 종목 수 이상: %d' % len(sox))
    flagged = sorted(r['s'] for r in usall if r.get('sox'))
    if flagged != sorted(sox): fail(where, 'SOX 표시 종목이 구성 목록과 다름: 빠짐 %s · 더 있음 %s' % (sorted(set(sox) - set(flagged))[:8], sorted(set(flagged) - set(sox))[:8]))
    if any(r.get('x') and not r.get('sox') for r in usall): fail(where, 'TOP 100 밖인데 SOX 도 아닌 미국 종목이 섞임')
    if any(r.get('x') and r.get('r') is not None for r in usall): fail(where, 'TOP 100 밖 종목에 순위가 붙음')
    # 시가총액 = 확정 종가 × 주식 수 · 종가 날짜가 있고 최근
    try: upd = _dt.datetime.fromisoformat(d['updated'].replace('Z', '+00:00')).date()
    except Exception: upd = None
    for mk, rows_, key, tol in (('kr', kr, 'c', 1.0), ('us', usall, 's', None)):
        bad = [r[key] for r in rows_ if r.get('sh') and r.get('p') and abs(r['m'] - r['sh'] * r['p']) > (tol if tol else r['m'] * 0.002)]
        if bad: fail(where, '%s 시가총액 ≠ 종가 × 주식 수: %s' % (mk, bad[:6]))
        nosh = [r[key] for r in rows_ if not r.get('sh')]
        if len(nosh) > 3: fail(where, '%s 주식 수 없는 종목 %d개: %s' % (mk, len(nosh), nosh[:6]))
        old = [r[key] for r in rows_ if not r.get('pd') or (upd and (upd - _dt.date.fromisoformat(r['pd'])).days > 6)]
        if len(old) > 3: fail(where, '%s 종가 날짜 없음·오래됨 %d개: %s' % (mk, len(old), old[:6]))
    if len(kr) < 90 or len(us) < 90: fail(where, '기업 수 부족: 국내 %d · 미국 %d (각 90 이상)' % (len(kr), len(us)))
    try:
        age = (_dt.datetime.now(_dt.timezone.utc) - _dt.datetime.fromisoformat(d['updated'].replace('Z', '+00:00'))).total_seconds() / 3600
        if age > 80: fail(where, '자료가 %.0f시간 묵음 (updated %s) — Actions 갱신 확인' % (age, d['updated']))
    except Exception as ex: fail(where, 'updated 형식 오류: %r' % ex)
    for mk, rows, key in (('kr', kr, 'c'), ('us', us, 's')):
        ks = [r.get(key) for r in rows]
        if len(set(ks)) != len(ks): fail(where, '%s 중복 종목' % mk)
        if [r.get('r') for r in rows] != list(range(1, len(rows) + 1)): fail(where, '%s 순위가 1부터 차례가 아님' % mk)
        if any(not (r.get('m') or 0) > 0 for r in rows): fail(where, '%s 시가총액 없는 종목' % mk)
        caps = [r['m'] for r in rows]
        if caps != sorted(caps, reverse=True): fail(where, '%s 시가총액 순서가 아님' % mk)
        bad_d = [r[key] for r in rows if r.get('nx') and not re.match(r'^\d{4}-\d\d-\d\d$', r['nx'].get('d') or '')]
        if bad_d: fail(where, '%s 다음 발표일 형식 오류: %s' % (mk, bad_d[:5]))
        no_nx = [r[key] for r in rows if not r.get('nx')]
        if len(no_nx) > len(rows) * 0.15: fail(where, '%s 다음 발표일 없는 종목이 너무 많음 %d개: %s' % (mk, len(no_nx), no_nx[:8]))
        no_k = [r[key] for r in rows if not (r.get('k') or {})]
        if len(no_k) > len(rows) * 0.1: fail(where, '%s 핵심 지표 없는 종목 %d개: %s' % (mk, len(no_k), no_k[:8]))
        no_per = [r[key] for r in rows if not any((r.get('per') or {}).get(x) for x in 'tbf')]
        if len(no_per) > len(rows) * 0.15: fail(where, '%s PER 이 하나도 없는 종목 %d개: %s' % (mk, len(no_per), no_per[:8]))
        for r in rows:
            for x in 'tbf':
                v = (r.get('per') or {}).get(x)
                if v is not None and not (0 < v < 5000): fail(where, '%s %s PER(%s) 범위 밖 %s' % (mk, r[key], x, v))
    for r in kr:
        if re.search(r'(\d?우[A-C]?)$', r['n']) or not r['c'].endswith('0'): fail(where, '국내 목록에 우선주: %s %s' % (r['c'], r['n']))
        e, p_, v = (r.get('eps') or {}), r.get('p'), (r.get('per') or {})
        for x in 'tbf':   # 국내 PER = 주가 ÷ EPS (화면 숫자와 자료가 같은 식인지)
            if e.get(x) and e[x] > 0 and p_ and v.get(x) is not None and abs(v[x] - round(p_ / e[x], 2)) > 0.011:
                fail(where, '국내 %s PER(%s) %s ≠ 주가 %s ÷ EPS %s' % (r['c'], x, v[x], p_, e[x]))
    return len(kr), len(us)


RATES_JS = """async () => {
  const W = ms => new Promise(r => setTimeout(r, ms)), R = [], ok = (n, c, i) => R.push({ name: n, ok: !!c, info: i }), $ = q => document.querySelector(q), $$ = q => [...document.querySelectorAll(q)];
  for (let i = 0; i < 80 && !(window.WRdebug && WRdebug.S.d && WRdebug.S.chart); i++) await W(100);
  const S = WRdebug.S, C = S.C, d = S.d;
  if (!S.d) { ok('자료를 불러오지 못함', false); return R; }
  ok('주요국 카드 7개(한국·미국·유로존·일본·중국·대만·영국) · 숫자', $$('#wr-kpis .wr-kpi').length === 7 && $$('#wr-kpis .wr-kpi-v').every(e => /\\d%/.test(e.textContent)), $$('#wr-kpis .wr-kpi-v').map(e => e.textContent));
  ok('미국 카드 = 목표 범위(하단~상단)', /~/.test($('[data-kpi="US"] .wr-kpi-v').textContent), $('[data-kpi="US"] .wr-kpi-v').textContent);
  ok('처음 차트 = 6개 나라 · 20년', S.chart.data.datasets.length === 6 && Math.abs(S.chart.scales.x.max - S.chart.scales.x.min - 7305) < 3, [S.chart.data.datasets.length, S.chart.scales.x.max - S.chart.scales.x.min]);
  /* 기간 비교 표 = 금리 흐름(valAt) */
  const rg = WRdebug.range(), rows = $$('#wr-cmp tr');
  const kr0 = WRdebug.valAt(C.KR.s, rg.x0), kr1 = WRdebug.valAt(C.KR.s, rg.x1 < C.KR.last ? rg.x1 : C.KR.last);
  ok('기간 비교 표: 나라마다 한 줄 · 한국 시작·끝 금리 = 자료', rows.length === 6 && rows[0].cells[1].textContent.startsWith(kr0.toFixed(2)) && rows[0].cells[2].textContent.startsWith(kr1.toFixed(2)), [rows.length, rows[0] && rows[0].innerText, kr0, kr1]);
  ok('한미 금리 차 줄', /한미 금리 차/.test($('#wr-gap').textContent) && /%p/.test($('#wr-gap').textContent), $('#wr-gap').textContent);
  /* 기간 단추 · 날짜 칸 */
  $('#wr-per [data-per="1Y"]').click(); await W(80);
  ok('1년 단추 → 365일', Math.abs(S.chart.scales.x.max - S.chart.scales.x.min - 365) <= 1 && $('#wr-per [data-per="1Y"]').classList.contains('active'), S.chart.scales.x.max - S.chart.scales.x.min);
  $('#wr-per [data-per="ALL"]').click(); await W(80);
  const allMin = Math.min(...S.sel.map(k => Date.parse(C[k].from) / 864e5));
  ok('전체 → 고른 나라 가장 이른 기록부터', Math.abs(S.chart.scales.x.min - allMin) < 1, [S.chart.scales.x.min, allMin]);
  const d0 = $('#wr-d0'), d1 = $('#wr-d1'); d0.value = '2008-01-01'; d1.value = '2010-12-31'; d1.dispatchEvent(new Event('change', { bubbles: true })); await W(80);
  ok('날짜 칸 → 그 기간 · 기간 단추 꺼짐', WRdebug.range().x0 === '2008-01-01' && WRdebug.range().x1 === '2010-12-31' && !$('#wr-per .chart-tab.active'), WRdebug.range());
  const us08 = $$('#wr-cmp tr').find(r => /미국/.test(r.cells[0].textContent));
  ok('2008~2010 미국 기간 변화 = 4.25% → 0.25% (−4.00%p)', us08 && us08.cells[1].textContent.startsWith('4.25%') && us08.cells[2].textContent.startsWith('0.25%') && /−4\\.00%p/.test(us08.cells[3].textContent), us08 && us08.innerText);
  /* 나라 더하기·빼기 */
  const add = $('#wr-add'); add.value = 'GB'; add.dispatchEvent(new Event('change', { bubbles: true })); await W(80);
  ok('나라 더하기(영국) → 7개 · 칩·표 줄', S.sel.includes('GB') && S.chart.data.datasets.length === 7 && $$('#wr-chips .wr-chip').length === 7 && $$('#wr-cmp tr').length === 7, S.sel);
  add.value = 'DE'; add.dispatchEvent(new Event('change', { bubbles: true })); await W(80);
  const de = $$('#wr-cmp tr').find(r => /독일/.test(r.cells[0].textContent));
  ok('유로 가입으로 끝난 나라(독일): 2008~2010 에는 자료 없음 표시 · 선 없음', C.DE.end && C.DE.last <= '1999-01-01' && de && /자료가 없습니다/.test(de.innerText) && S.chart.data.datasets.find(x => x._k === 'DE').data.length === 0, de && de.innerText);
  $('#wr-per [data-per="ALL"]').click(); await W(80);
  const deL = S.chart.data.datasets.find(x => x._k === 'DE').data;
  ok('전체 기간: 독일 선은 1998.12.31 에서 끝남', deL.length > 10 && deL[deL.length - 1].x === Date.parse('1998-12-31') / 864e5, deL.slice(-1));
  $('#wr-chips [data-rm="DE"]').click(); $('#wr-chips [data-rm="GB"]').click(); await W(80);
  ok('빼기 → 6개', S.sel.length === 6 && S.chart.data.datasets.length === 6, S.sel);
  /* 휠 확대 · 더블클릭 */
  $('#wr-per [data-per="20Y"]').click(); await W(80);
  const cv = $('#wr-chart'), ca = S.chart.chartArea, rc = cv.getBoundingClientRect(), cx = rc.left + (ca.left + ca.right) / 2, cy = rc.top + (ca.top + ca.bottom) / 2;
  const span0 = S.chart.scales.x.max - S.chart.scales.x.min;
  for (let i = 0; i < 4; i++) cv.dispatchEvent(new WheelEvent('wheel', { deltaY: -100, clientX: cx, clientY: cy, bubbles: true, cancelable: true }));
  await W(80);
  const span1 = S.chart.scales.x.max - S.chart.scales.x.min;
  ok('휠 → 기간 확대 · [전체 기간으로] 보임', span1 < span0 * 0.7 && !$('#wr-zreset').hidden, [span0, span1]);
  cv.dispatchEvent(new MouseEvent('dblclick', { bubbles: true })); await W(80);
  ok('더블클릭 → 고른 기간(20년)', Math.abs(S.chart.scales.x.max - S.chart.scales.x.min - span0) < 2 && $('#wr-zreset').hidden);
  /* 일정 · 최근 결정 */
  const nx = $$('#wr-next tr');
  /* 첫 줄은 날짜가 정해진 발표(D-일·오늘) 또는 '○월 중 추정'(날짜 공개 안 한 곳 — 그달 15일 자리에 섬 · 12-11 처럼 대만 12월이 맨 앞일 수 있음) */
  ok('다가오는 발표 줄 · 날짜 오름차순 · D-일', nx.length >= 5 && /D-\\d+|오늘|월 중\\s*추정/.test(nx[0].innerText) && nx.some(r => /D-\\d+|오늘/.test(r.innerText)), nx.slice(0, 3).map(r => r.innerText));
  $('#wr-upf [data-upf="all"]').click(); await W(60);
  ok('전체 나라 일정 ≥ 주요국 일정', $$('#wr-next tr').length >= nx.length, [$$('#wr-next tr').length, nx.length]);
  $('#wr-upf [data-upf="main"]').click(); await W(60);
  /* 결정 기록 */
  ok('결정 기록 처음 = 한국 40줄 · 회의 요약', $('#wr-hc').value === 'KR' && $$('#wr-hist tr').length === 40 && /회의 \\d+번/.test($('#wr-hsum').textContent), $('#wr-hsum').textContent);
  const kev = C.KR.ev.slice().reverse()[0], first = $$('#wr-hist tr')[0];
  ok('첫 줄 = 가장 최근 결정(날짜·금리)', first.cells[0].textContent.startsWith(kev[0].slice(0, 4) + '.' + (+kev[0].slice(5, 7)) + '.' + (+kev[0].slice(8, 10))) && first.cells[2].textContent.includes(kev[1].toFixed(2)), [first.innerText, kev]);
  $('#wr-hf [data-hf="chg"]').click(); await W(60);
  ok('바뀐 것만 → 동결 없음', $$('#wr-hist tr').every(r => !/동결/.test(r.cells[1].textContent)), $$('#wr-hist tr').slice(0, 3).map(r => r.innerText));
  $('#wr-hf [data-hf="all"]').click(); $('#wr-hmore').click(); await W(60);
  ok('더 보기 → 80줄', $$('#wr-hist tr').length === 80);
  $('[data-kpi="US"]').click(); await W(120);
  ok('미국 카드 → 미국 결정 기록 · 범위 표기', $('#wr-hc').value === 'US' && /~/.test($$('#wr-hist tr')[0].cells[2].textContent), $$('#wr-hist tr')[0].innerText);
  const hc = $('#wr-hc'); hc.value = 'SE'; hc.dispatchEvent(new Event('change', { bubbles: true })); await W(60);
  ok('회의 일정 없는 나라(스웨덴) → 바뀐 날만 · 안내', /바뀐 날/.test($('#wr-hsum').textContent) && $$('#wr-hist tr').every(r => !/동결/.test(r.cells[1].textContent)), $('#wr-hsum').textContent.slice(0, 120));
  /* 결과 대기 · 보는 사람 '오늘' 기준 일정 */
  const pb = WRdebug.badge(['2026-01-01', 1, 1, 'p']).replace(/<[^>]+>/g, '');   /* 보이는 글자만 (설명 title 에는 '동결' 낱말이 있음) */
  ok('결과 대기 표시(동결로 쓰지 않음)', /결과 대기/.test(pb) && !/동결/.test(pb), pb);
  const td = WRdebug.TD(), fk = { nx: [{ d: '2000-01-01' }, { d: td }, { m: '2000-01' }, { d: '2999-01-01' }] };
  ok('지난 일정은 빼고 오늘 일정은 남김(한국 시간 오늘 기준)', JSON.stringify(WRdebug.nxOf(fk)) === JSON.stringify([{ d: td }, { d: '2999-01-01' }]) && td >= d.today, WRdebug.nxOf(fk));
  /* 공유 상태 */
  const X = window.dcStateX && window.dcStateX['world-rates'];
  X.set({ sel: ['KR', 'US'], per: '5Y', d0: '', d1: '', hc: 'JP', hf: 'chg', upf: 'all' }); await W(80);
  const g = X.get();
  ok('공유 상태 되살리기(나라·기간·결정 기록·보기)', S.chart.data.datasets.length === 2 && g.per === '5Y' && $('#wr-hc').value === 'JP' && g.hf === 'chg' && g.upf === 'all', g);
  X.set(X.def); await W(80);
  ok('기본값으로 되돌리기', S.sel.join() === 'KR,US,XM,JP,CN,TW' && S.per === '20Y' && S.hc === 'KR');
  return R;
}"""


SEMIS_JS = """async () => {
  const W = ms => new Promise(r => setTimeout(r, ms)), R = [], ok = (n, c, i) => R.push({ name: n, ok: !!c, info: i }), $ = q => document.querySelector(q), $$ = q => [...document.querySelectorAll(q)];
  const D = window.SMdebug; if (!D) { ok('SMdebug 없음', false); return R; }
  const S = D.S;
  for (let i = 0; i < 150 && !(S.sum && S.F.soxx && Object.keys(S.ch).length >= 10); i++) await W(100);
  if (!S.sum || !S.F.soxx) { ok('자료를 불러오지 못함', false, $('#sm-meta').textContent); return R; }
  D.liveOff(); await W(300);   /* 실시간 시세는 끄고(저장 자료 = 기대값) 아래에서 가짜 시세로 따로 확인 */
  const num1 = v => v.toLocaleString('ko-KR', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  /* 위 카드 4개 = summary.json */
  const tb = $$('#sm-tabs .sm-tab');
  ok('보기 카드 4개 · 처음 = SOXX 구성 종목 실적', tb.length === 4 && tb[0].classList.contains('on') && S.v === 'soxx-fin', S.v);
  ok('카드 숫자 = summary (시가총액·선행 PER)', tb[0].querySelector('[data-tv]').textContent.startsWith(D.kunit(S.sum.soxx.mcap)) && tb[2].querySelector('[data-tv]').textContent.includes(num1(S.sum.soxx.pe_ntm)) && tb[3].querySelector('[data-tv]').textContent.includes(num1(S.sum.soxq.pe_ntm)), tb.map(t => t.querySelector('[data-tv]').textContent));
  ok('자료 기준 줄(종가·EPS 기준일·환율)', /확정 종가/.test($('#sm-meta').textContent) && /EPS/.test($('#sm-meta').textContent) && /원/.test($('#sm-meta').textContent), $('#sm-meta').textContent);
  /* 구성 종목 표 */
  const F = S.F.soxx, rows = () => $$('#sm-ov-b tr[data-sym]');
  ok('표 30줄 = 자료 · 비중 큰 순', rows().length === F.comp.length && F.comp.length === 30 && rows()[0].dataset.sym === F.comp.slice().sort((a, b) => (b.weight || 0) - (a.weight || 0))[0].sym, rows().length);
  const wsum = F.comp.reduce((a, c) => a + (c.weight || 0), 0);
  ok('비중 합 ≈ 100%', Math.abs(wsum - 100) < 0.2, wsum);
  const r0 = rows()[0], c0 = F.comp.find(c => c.sym === r0.dataset.sym);
  ok('첫 줄 값 = 자료(후행·선행 PER·비중)', r0.cells[4].textContent === D.fmt('pe_ttm', c0.pe_ttm) && r0.cells[6].textContent.startsWith(D.fmt('pe_ntm', c0.pe_ntm)) && r0.cells[2].textContent === D.fmt('weight', c0.weight), [r0.cells[2].textContent, r0.cells[4].textContent, r0.cells[6].textContent]);
  const tot = F.comp.reduce((a, c) => a + (c.mcap_usd || 0), 0), low = F.comp.filter(c => c.pe_ntm > 0).sort((a, b) => a.pe_ntm - b.pe_ntm)[0];
  ok('설명: 시가총액 합계 · 최저 선행 PER 종목', $('#sm-lead').textContent.includes(D.kunit(tot) + ' 달러') && $('#sm-lead').textContent.includes(low.ko) && !!$('#sm-ov-b td.sm-low'), $('#sm-lead').textContent.slice(0, 160));
  $('#sm-ov thead button[data-k="pe_ntm"]').click(); await W(60);
  let v = rows().map(r => F.comp.find(c => c.sym === r.dataset.sym).pe_ntm), nn = v.filter(x => x != null);
  ok('정렬: 선행 PER 큰 순 · 빈 값은 끝', nn.every((x, i) => !i || nn[i - 1] >= x) && v.slice(nn.length).every(x => x == null) && $('#sm-ov thead button[data-k="pe_ntm"]').parentNode.getAttribute('aria-sort') === 'descending', v.slice(0, 5));
  $('#sm-ov thead button[data-k="pe_ntm"]').click(); await W(60);
  v = rows().map(r => F.comp.find(c => c.sym === r.dataset.sym).pe_ntm); nn = v.filter(x => x != null);
  ok('다시 누르면 작은 순', nn.every((x, i) => !i || nn[i - 1] <= x), v.slice(0, 5));
  $('#sm-ov thead button[data-k="weight"]').click(); await W(60);
  const q = $('#sm-q'); q.value = 'nvd'; q.dispatchEvent(new Event('input', { bubbles: true })); await W(60);
  ok('찾기 nvd → 엔비디아 한 줄', rows().length === 1 && rows()[0].dataset.sym === 'NVDA', rows().map(r => r.dataset.sym));
  q.value = ''; q.dispatchEvent(new Event('input', { bubbles: true })); await W(60);
  const seg = $$('#sm-segs .sm-chip')[2], sg = seg && seg.dataset.seg;
  seg.click(); await W(60);
  ok('분야 단추 → 그 분야만', rows().length === F.comp.filter(c => c.seg === sg).length && rows().length > 0 && rows().every(r => F.comp.find(c => c.sym === r.dataset.sym).seg === sg), [sg, rows().length]);
  $('#sm-segs [data-seg=""]').click(); await W(60);
  /* 기업 상세 */
  rows().find(r => r.dataset.sym === 'MU').click(); await W(300);
  const qmu = F.q.MU, amu = F.a.MU;
  ok('행 누르면 상세 = 마이크론 · 선택칸 · 주소 #co=MU', /마이크론/.test($('#sm-dname').textContent) && $('#sm-co').value === 'MU' && /co=MU/.test(location.hash) && rows().find(r => r.dataset.sym === 'MU').classList.contains('sel'), [$('#sm-dname').textContent, location.hash]);
  ok('타일 12개 · 차트 14칸(자료 없는 칸은 안내)', $$('#sm-tiles .sm-tile').length === 12 && $$('#sm-mcs .sm-mbox').length === 14 && $$('#sm-mcs .sm-mbox').every(b => b.querySelector('canvas') || /공시 자료가 없습니다/.test(b.textContent)), $$('#sm-mcs canvas').length);
  ok('분기 표 줄 = 자료 · 첫 줄 = 최근 분기 매출', $$('#sm-pd-b tr').length === qmu.length && $('#sm-pd-b tr').cells[2].textContent.startsWith(D.kunit(qmu[qmu.length - 1].rev)), [$$('#sm-pd-b tr').length, qmu.length]);
  const chRev = S.ch.m_rev;
  ok('매출 차트 = 분기 자료(막대·적자 빨강 규칙)', chRev && chRev.config.type === 'bar' && chRev.data.labels.length === qmu.length && chRev.data.datasets[0].data[qmu.length - 1] === qmu[qmu.length - 1].rev, chRev && chRev.data.labels.length);
  $('#sm-per [data-p="a"]').click(); await W(300);
  ok('연간 → 표·차트·머리글 · 주소 p=a', $$('#sm-pd-b tr').length === amu.length && $('#sm-pd-h0').textContent === '회계연도' && S.ch.m_rev.data.labels.length === amu.length && /p=a/.test(location.hash), [$$('#sm-pd-b tr').length, amu.length]);
  $('#sm-per [data-p="q"]').click(); await W(200);
  const amd = (F.q.AMD || []).find(r => r.end === '2012-06-30');
  ok('시가총액 단위 오류 바로잡힘(AMD 2012-06)', !amd || (amd.mcap > 1e9 && amd.mcap < 1e11), amd && amd.mcap);
  const sel = $('#sm-co'); sel.value = 'NVDA'; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(250);
  ok('선택칸으로 기업 바꾸기', /엔비디아/.test($('#sm-dname').textContent) && /co=NVDA/.test(location.hash), location.hash);
  /* 실적 반영 표시 — 가짜 상태(반영 대기 1 · 새 실적 1 · 오래된 반영 1)로 안내 상자·표 표시·상세 안내 */
  {
    const keepF = S.F.soxx, keepS = JSON.stringify(S.sum.soxx), sy = keepF.comp.map(c => c.sym).filter(x => x !== 'NVDA'), dd = S.sum.soxx.date;
    const md0 = JSON.parse(JSON.stringify(keepF.d)), r1 = [sy[2], dd, dd.slice(0, 7), 1.23, 'press'], r0 = [sy[3], '2000-01-03', '1999-12', 0.5, 'sec'];
    md0.stale = [[sy[1], dd]]; md0.rep = [r1, r0];
    S.sum.soxx.stale = md0.stale; S.sum.soxx.rep = md0.rep; S.F.soxx = D.finPrep(md0); D.go(true); await W(200);
    const bx = $('#sm-stale'), fl = sym => { const r = rows().find(x => x.dataset.sym === sym); return r ? [...r.querySelectorAll('.sm-flag')].map(f => f.textContent).join(',') : '?'; };
    ok('실적 안내 상자: 반영 대기 · 새 실적(14일 안만)', !bx.hidden && /반영 대기/.test(bx.textContent) && bx.textContent.includes(sy[1]) && /새 실적 반영/.test(bx.textContent) && bx.textContent.includes(sy[2]) && bx.textContent.includes('EPS 1.23달러') && !bx.textContent.includes(sy[3] + '(') && !bx.classList.contains('ok'), bx.textContent.slice(0, 200));
    ok('표 표시: 반영 대기 · 새 실적 · 오래된 반영은 표시 없음', fl(sy[1]) === '반영 대기' && fl(sy[2]) === '새 실적' && fl(sy[3]) === '', [fl(sy[1]), fl(sy[2]), fl(sy[3])]);
    sel.value = sy[2]; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(250);
    ok('상세: 새 실적 · 회사 발표 자료 안내', /새 실적/.test($('#sm-dmeta').textContent) && /EPS 1[.]23달러/.test($('#sm-dmeta').textContent) && /회사 실적 발표 자료/.test($('#sm-dmeta').textContent), $('#sm-dmeta').textContent.slice(-160));
    sel.value = sy[1]; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(250);
    ok('상세: 반영 대기 안내', /반영 대기/.test($('#sm-dmeta').textContent) && /이전 EPS/.test($('#sm-dmeta').textContent), $('#sm-dmeta').textContent.slice(-120));
    S.sum.soxx.stale = []; S.sum.soxx.rep = [r1]; D.go(true); await W(120);
    ok('반영 대기 없이 새 실적만 → 초록 상자', !bx.hidden && bx.classList.contains('ok') && !/반영 대기/.test(bx.textContent), bx.className);
    S.sum.soxx.rep = [r0]; D.go(true); await W(120);
    ok('둘 다 없으면(14일 지난 반영만) 상자 숨김', bx.hidden, bx.textContent.slice(0, 80));
    /* 보유 바구니 자동 갱신(지수 정기 변경 · 2026-12-01) — 기업 표에 아직 없는 새 종목 안내 · 보유 내역 날짜 칸 */
    S.sum.soxx.hnew = [['NEWX', 1.5]]; S.sum.soxx.hold = '2026-12-18'; S.sum.soxx.hfrom = '2026-12-21'; D.go(true); await W(120);
    const hs = document.querySelector('[data-sm-hold="soxx"]');
    ok('구성 종목 변경 안내(새 종목 · 비중 · 적용일) · 보유 내역 날짜 칸', !bx.hidden && !bx.classList.contains('ok') && /구성 종목 변경/.test(bx.textContent) && /NEWX[(]1[.]50%[)]/.test(bx.textContent) && /2026년 12월 21일부터/.test(bx.textContent) && !!hs && hs.textContent === '2026년 12월 18일', [bx.textContent.slice(0, 200), hs && hs.textContent]);
    S.sum.soxx.hnew = []; S.sum.soxx.hseen = '2000-01-03'; D.go(true); await W(120);
    ok('보유 내역 확인이 열흘 넘게 멈춤 → 안내', !bx.hidden && /보유 내역 확인 멈춤/.test(bx.textContent) && /2000년 1월 3일/.test(bx.textContent), bx.textContent.slice(0, 200));
    S.F.soxx = keepF; S.sum.soxx = JSON.parse(keepS); sel.value = 'NVDA'; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(250);
    const sup = Object.keys(keepF.q).map(k => (keepF.q[k] || []).filter(r => r.supp).map(r => [k, r.end])).flat();
    if (sup.length) {   /* 실제 자료에 '발표' 줄이 있으면 분기 표에 '발표' 표시 */
      const [ks, ke] = sup[0]; sel.value = ks; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(250);
      const tr = $$('#sm-pd-b tr').find(r => r.cells[1] && r.cells[1].textContent.includes(ke.slice(0, 4)) && /발표/.test(r.cells[0].textContent));
      ok('분기 표: 정식 공시 전 줄 = 발표 표시', !!tr, [ks, ke]);
      sel.value = 'NVDA'; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(250);
    }
  }
  /* SOXQ 구성 종목 */
  $('#sm-tabs [data-v="soxq-fin"]').click();
  for (let i = 0; i < 100 && !S.F.soxq; i++) await W(100);
  await W(300);
  ok('SOXQ 구성 종목: 30줄 · 머리글 SOXQ 비중 · 주소', S.F.soxq && rows().length === 30 && $('#sm-wh').textContent === 'SOXQ 비중' && /v=soxq-fin/.test(location.hash) && !$('[data-etf="soxq"]').hidden && $('[data-etf="soxx"]').hidden, location.hash);
  ok('SOXQ 상세는 SOXQ 첫 종목(따로 기억)', $('#sm-co').value === S.F.soxq.comp[0].sym, $('#sm-co').value);
  /* PER 추이 */
  $('#sm-tabs [data-v="soxx-pe"]').click();
  for (let i = 0; i < 100 && !(S.P.soxx && S.ch.pe && S.ch.ref); i++) await W(100);
  await W(200);
  const P = S.P.soxx, last = P.date.length - 1, sm = S.sum.soxx;
  ok('PER: 마지막 날·값 = summary', P.date[last] === sm.date && ['pe_ttm', 'pe_mix', 'pe_ntm'].every(k => P.k[k][last] === sm[k]), [P.date[last], sm.date]);
  ok('요약 카드 3개 · 역대 위치·최저·최고 = summary', $$('#sm-stats .sm-stat').length === 3 && ['pe_ttm', 'pe_mix', 'pe_ntm'].every(k => Math.abs(P.st[k].pct - sm[k + '_p']) < 0.051 && P.st[k].min === sm[k + '_lo'] && P.st[k].max === sm[k + '_hi']), ['pe_ttm', 'pe_mix', 'pe_ntm'].map(k => [P.st[k].pct, sm[k + '_p'], P.st[k].min, sm[k + '_lo']]));
  ok('첫날 2013-08-15 · 차트 3선 · 전체 기간', P.date[0] === '2013-08-15' && S.ch.pe.data.datasets.length === 3 && S.ch.pe.scales.x.min === P.x[0] && S.ch.pe.scales.x.max === P.x[last], [S.ch.pe.scales.x.min, P.x[0]]);
  ok('바닥 표시 5개(SOXX 는 상장선 없음) · 마우스 올리기 전부터 그려짐', S.ch.pe.$sm.marks.length === 5 && S.ch.pe.$sm.drawn >= 1 && S.ch.ref.$sm.drawn >= 1, [S.ch.pe.$sm.marks.map(m => m[1]), S.ch.pe.$sm.drawn]);
  $('#sm-rng [data-r="5"]').click(); await W(150);
  const st5 = (+P.date[last].slice(0, 4) - 5) + P.date[last].slice(4), i5 = P.date.findIndex(d => d >= st5);
  ok('5년 → 그날부터 · 가격·비중 차트도 · 주소 r=5', S.ch.pe.scales.x.min === P.x[i5] && S.ch.px.scales.x.min === P.x[i5] && S.ch.cov.scales.x.min === P.x[i5] && /r=5/.test(location.hash), [S.ch.pe.scales.x.min, P.x[i5]]);
  $('#sm-lines [data-line="pe_ttm"]').click(); $('#sm-lines [data-line="pe_mix"]').click(); await W(120);
  ok('선 끄기 → 1선', S.ch.pe.data.datasets.length === 1);
  $('#sm-lines [data-line="pe_ntm"]').click(); await W(80);
  ok('마지막 선은 끌 수 없음', S.ch.pe.data.datasets.length === 1 && S.on.pe_ntm);
  $('#sm-lines [data-line="pe_ttm"]').click(); $('#sm-lines [data-line="pe_mix"]').click(); $('#sm-rng [data-r="all"]').click(); await W(150);
  const cv = $('#sm-pe-c'); cv.scrollIntoView({ block: 'center' }); await W(100);
  const ca = S.ch.pe.chartArea, rc = cv.getBoundingClientRect();
  cv.dispatchEvent(new PointerEvent('pointermove', { clientX: rc.left + (ca.left + ca.right) / 2, clientY: rc.top + (ca.top + ca.bottom) / 2, bubbles: true, pointerType: 'mouse' })); await W(60);
  const tip = $('#sm-pe-box .sm-tip');
  ok('차트 설명창: 날짜·SOXX 가격·3선·계산 비중', tip.style.display === 'block' && /년 .*월 .*일 · SOXX .*달러/.test(tip.textContent) && (tip.textContent.match(/배/g) || []).length >= 3 && /계산 비중/.test(tip.textContent), tip.textContent.slice(0, 160));
  cv.dispatchEvent(new PointerEvent('pointerleave', { bubbles: true, pointerType: 'mouse' })); await W(40);
  ok('설명창 닫힘', tip.style.display === 'none');
  ok('참고 차트 = 로그 눈금 · 2002년부터', S.ch.ref.options.scales.y.type === 'logarithmic' && S.ch.ref.scales.x.min === Date.parse('2002-01-11') / 864e5, S.ch.ref.scales.x.min);
  /* 휠 확대·축소 · Shift 휠·끌어 옮기기 · 두 번 누르기 · [고른 기간으로] · 기간 단추로 풀기 (2026-11-22) */
  {
    const PF = 'sm', HX = '$sm';
    const zc = ch => [ch.scales.x.min, ch.scales.x.max], zbt = () => $('#' + PF + '-pe-box .sm-zr');
    const wh = (el, dy, x, y, o) => { const ev = new WheelEvent('wheel', Object.assign({ deltaY: dy, clientX: x, clientY: y, bubbles: true, cancelable: true }, o || {})); el.dispatchEvent(ev); return ev.defaultPrevented; };
    cv.scrollIntoView({ block: 'center' }); await W(100);
    const zr = cv.getBoundingClientRect(), za = S.ch.pe.chartArea, zx = zr.left + za.left + (za.right - za.left) * 0.3, zy = zr.top + (za.top + za.bottom) / 2;
    const s0 = zc(S.ch.pe), y0 = S.ch.pe.scales.y.max, at = S.ch.pe.scales.x.getValueForPixel(zx - zr.left), fr = v => (at - v[0]) / (v[1] - v[0]);
    ok('휠: 다 보이는데 줄이기 → 막지 않음(페이지 스크롤) · 단추 숨김', wh(cv, 100, zx, zy) === false && zbt().hidden);
    let pv = 0; for (let i = 0; i < 4; i++) pv += wh(cv, -100, zx, zy) ? 1 : 0; await W(150);
    const s1 = zc(S.ch.pe);
    ok('휠 확대: 구간 줄어듦 · 마우스 자리 날짜 그대로 · 가격·비중 차트 같은 구간 · 세로축 = 보이는 구간 · [고른 기간으로] 보임', pv === 4 && s1[1] - s1[0] < (s0[1] - s0[0]) * 0.6 && Math.abs(fr(s1) - fr(s0)) < 0.03 && zc(S.ch.px).join() === s1.join() && zc(S.ch.cov).join() === s1.join() && S.ch.pe.scales.y.max <= y0 && !zbt().hidden, [s0, s1, fr(s0), fr(s1), y0, S.ch.pe.scales.y.max]);
    wh(cv, 200, zx, zy, { shiftKey: true }); await W(150);
    const s2 = zc(S.ch.pe);
    ok('Shift+휠: 같은 폭으로 뒤 날짜로 옮김', s2[0] > s1[0] && Math.abs((s2[1] - s2[0]) - (s1[1] - s1[0])) <= 8, [s1, s2]);
    cv.dispatchEvent(new PointerEvent('pointerdown', { clientX: zx, clientY: zy, button: 0, pointerId: 7, bubbles: true, cancelable: true, pointerType: 'mouse' }));
    cv.dispatchEvent(new PointerEvent('pointermove', { clientX: zx + 120, clientY: zy, pointerId: 7, bubbles: true, pointerType: 'mouse' }));
    cv.dispatchEvent(new PointerEvent('pointerup', { clientX: zx + 120, clientY: zy, pointerId: 7, bubbles: true, pointerType: 'mouse' })); await W(150);
    const s3 = zc(S.ch.pe);
    ok('마우스로 오른쪽으로 끌기 → 앞 날짜로 · 폭 그대로', s3[0] < s2[0] && Math.abs((s3[1] - s3[0]) - (s2[1] - s2[0])) <= 8, [s2, s3]);
    const pc = $('#' + PF + '-px-c'), pr = pc.getBoundingClientRect(), pa = S.ch.px.chartArea;
    for (let i = 0; i < 40; i++) wh(pc, -400, pr.left + (pa.left + pa.right) / 2, pr.top + (pa.top + pa.bottom) / 2); await W(200);
    const s4 = zc(S.ch.pe), n4 = S.ch.pe.data.datasets[0].data.length, lb = S.ch.pe.scales.x.ticks.map(t => t.label);
    ok('가격 차트에서 휠 → 세 차트 함께 · 가장 좁게 약 15거래일 · 눈금 월.일', zc(S.ch.px).join() === s4.join() && zc(S.ch.cov).join() === s4.join() && n4 >= 12 && n4 <= 30 && lb.length >= 2 && lb.every(l => /^(\\d{1,2}\\.\\d{1,2}|\\d{4})$/.test(l)), [n4, lb]);
    cv.dispatchEvent(new PointerEvent('pointermove', { clientX: zr.left + (za.left + za.right) / 2, clientY: zy, bubbles: true, pointerType: 'mouse' })); await W(60);
    const tp = $('#' + PF + '-pe-box .sm-tip');
    ok('확대한 채 설명창 = 보이는 구간 안 날짜', tp.style.display === 'block' && S.ch.pe[HX].hx >= s4[0] && S.ch.pe[HX].hx <= s4[1], [S.ch.pe[HX].hx, s4]);
    cv.dispatchEvent(new PointerEvent('pointerleave', { bubbles: true, pointerType: 'mouse' })); await W(40);
    cv.dispatchEvent(new MouseEvent('dblclick', { bubbles: true })); await W(150);
    ok('두 번 누르기 → 고른 기간(전체) · 단추 숨김', zc(S.ch.pe).join() === s0.join() && zc(S.ch.cov).join() === s0.join() && zbt().hidden, zc(S.ch.pe));
    for (let i = 0; i < 3; i++) wh(cv, -100, zx, zy); await W(150);
    zbt().click(); await W(150);
    ok('[고른 기간으로] 누르기 → 원래대로', zc(S.ch.pe).join() === s0.join() && zbt().hidden, zc(S.ch.pe));
    for (let i = 0; i < 3; i++) wh(cv, -100, zx, zy); await W(150);
    $('#' + PF + '-rng [data-r="3"]').click(); await W(150);
    const st3 = (+P.date[last].slice(0, 4) - 3) + P.date[last].slice(4), i3 = P.date.findIndex(d => d >= st3);
    ok('기간 단추 → 확대 풀리고 그 기간', S.ch.pe.scales.x.min === P.x[i3] && S.ch.pe.scales.x.max === P.x[last] && zbt().hidden, [S.ch.pe.scales.x.min, P.x[i3]]);
    for (let i = 0; i < 3; i++) wh(cv, -100, zx, zy); await W(150);
    ok('3년 안에서 확대 → 바깥 끝 = 3년', S.ch.pe.scales.x.min >= P.x[i3] && S.ch.pe.scales.x.max - S.ch.pe.scales.x.min < P.x[last] - P.x[i3], zc(S.ch.pe));
    $('#' + PF + '-rng [data-r="all"]').click(); await W(150);
    ok('전체로 돌아옴', zc(S.ch.pe).join() === s0.join() && zbt().hidden);
  }
  { const rcv = $('#sm-ref-c'); rcv.scrollIntoView({ block: 'center' }); await W(100);
    const rr = rcv.getBoundingClientRect(), ra = S.ch.ref.chartArea, r0 = [S.ch.ref.scales.x.min, S.ch.ref.scales.x.max], ry0 = S.ch.ref.scales.y.max;
    for (let i = 0; i < 5; i++) rcv.dispatchEvent(new WheelEvent('wheel', { deltaY: -100, clientX: rr.left + ra.right - 20, clientY: rr.top + (ra.top + ra.bottom) / 2, bubbles: true, cancelable: true })); await W(150);
    const r1 = [S.ch.ref.scales.x.min, S.ch.ref.scales.x.max];
    ok('참고 차트 휠 확대 · 세로축(로그) = 보이는 구간 · 눈금 2개 이상 · 일별 차트는 그대로', r1[1] - r1[0] < (r0[1] - r0[0]) * 0.6 && S.ch.ref.scales.y.max <= ry0 && S.ch.ref.scales.y.ticks.length >= 2 && !$('#sm-ref-box .sm-zr').hidden && S.ch.pe.scales.x.min === P.x[0] && $('#sm-pe-box .sm-zr').hidden, [r0, r1, S.ch.ref.scales.y.ticks.map(t => t.value)]);
    rcv.dispatchEvent(new MouseEvent('dblclick', { bubbles: true })); await W(150);
    ok('참고 차트 두 번 누르기 → 2002년부터', S.ch.ref.scales.x.min === r0[0] && S.ch.ref.scales.x.max === r0[1] && $('#sm-ref-box .sm-zr').hidden, [S.ch.ref.scales.x.min, r0]);
    cv.scrollIntoView({ block: 'center' }); await W(80); }
  /* 기준일 뒤(스크립트가 그날까지 발표된 실적으로 다시 계산) 표시 — 가짜로 하루 더한 자료로 */
  const raw = await (await fetch('data/semis/soxx_pe.json', { cache: 'no-cache' })).json();
  const lr = raw.r[raw.r.length - 1].slice(), nd = new Date(Date.parse(lr[0]) + 3 * 864e5).toISOString().slice(0, 10);
  lr[0] = nd; lr[2] = +(lr[2] * 1.01).toFixed(2); raw.r.push(lr); raw.asof = nd;
  const keep = S.P.soxx; S.P.soxx = D.pePrep(raw); D.go(true); await W(200);
  const fzN = $('#sm-pe-fz').textContent, n0 = raw.r.filter(r => r[0] > raw.frozen).length;
  ok('기준일 뒤 거래일 안내 · 차트 음영', new RegExp(n0 + '거래일').test(fzN) && S.ch.pe.$sm.fz === Date.parse(raw.frozen) / 864e5, fzN.slice(-80));
  const rc2 = cv.getBoundingClientRect(), ca2 = S.ch.pe.chartArea, xr = S.ch.pe.scales.x.getPixelForValue(S.ch.pe.scales.x.max);
  cv.dispatchEvent(new PointerEvent('pointermove', { clientX: rc2.left + xr, clientY: rc2.top + (ca2.top + ca2.bottom) / 2, bubbles: true, pointerType: 'mouse' })); await W(60);
  ok('기준일 뒤 날짜 설명창: 그날까지 발표된 실적으로 계산 안내', /자동 계산/.test(tip.textContent) && /발표된 실적/.test(tip.textContent), tip.textContent.slice(-60));
  S.P.soxx = keep; D.go(true); await W(150);
  /* SOXQ PER */
  $('#sm-tabs [data-v="soxq-pe"]').click();
  for (let i = 0; i < 100 && !(S.P.soxq && S.ch.pe && S.v === 'soxq-pe' && S.ch.pe.$sm.marks.length === 6); i++) await W(100);
  const PQ = S.P.soxq, li = PQ.date.indexOf('2021-06-11');
  ok('SOXQ: 상장선 · 상장 전 가격 없음 · 상장일부터 가격', S.ch.pe.$sm.marks.some(m => m[1] === 'SOXQ 상장') && PQ.k.soxq[0] == null && li > 0 && PQ.k.soxq[li] != null && PQ.k.soxq[li - 1] == null, [li, PQ.k.soxq[li]]);
  ok('SOXQ 마지막 값 = summary', ['pe_ttm', 'pe_mix', 'pe_ntm'].every(k => PQ.k[k][PQ.date.length - 1] === S.sum.soxq[k]));
  /* 실시간 반영 — 가짜 시세(모든 종목 +10% · 다음 거래일)로 지수 PER·기업 표·카드·차트 끝 점 */
  const r_ = D.lvRatio;
  ok('실시간 비율: 다음 거래일 = 지금 ÷ 마지막 종가 · 같은 날 = 1 · 액면분할 날 = 전일 종가 기준 · 이상값 버림', r_({ rp: 110, pc: 100, d: '2026-11-09' }, 100, '2026-11-06') === 1.1 && r_({ rp: 110, pc: 100, d: '2026-11-06' }, 100, '2026-11-06') === 1
    && Math.abs(r_({ rp: 11, pc: 10, d: '2026-11-09' }, 100, '2026-11-06') - 1.1) < 1e-12 && r_({ rp: 300, pc: 100, d: '2026-11-09' }, 100, '2026-11-06') === null && r_(null, 100, '2026-11-06') === null && r_({ rp: 0, d: '2026-11-09' }, 100, '2026-11-06') === null, '');
  const LS = S.sum.soxq.live, nx = new Date(Date.parse(LS.d) + 3 * 864e5).toISOString().slice(0, 10), t0 = Math.floor(Date.now() / 1000) - 60, fq = {}, pxOf = {};
  ['soxx', 'soxq'].forEach(e => { S.sum[e].live.syms.forEach(c => { pxOf[c[0]] = c[2]; }); S.sum[e].live.pos.forEach(p => { pxOf[p[0]] = p[2]; }); });
  pxOf.SOXX = S.sum.soxx.px; pxOf.SOXQ = S.sum.soxq.px;
  const refD = {};   /* 종목마다 자료에 있는 마지막 가격 날짜(표 pxd · 없으면 표 기준일) — 같은 거래일 시세 검사용(2026-12-06 · 지수 분석과 같은 방식) */
  ['soxx', 'soxq'].forEach(e => { const F = S.F[e]; ((F && F.comp0) || []).forEach(c => { const d = c.pxd || (F.d && F.d.asof); if (d && (!refD[c.sym] || d < refD[c.sym])) refD[c.sym] = d; }); });
  ok('실시간 종목 목록 = 두 ETF 종목 + SOXX·SOXQ·환율 · Worker 한도 45 안', D.lvSyms().length === Object.keys(pxOf).length + 1 && D.lvSyms().length <= 45 && D.lvSyms().includes('KRW=X'), D.lvSyms().length);
  Object.keys(pxOf).forEach(k => { fq[k] = { rp: +(pxOf[k] * 1.1).toFixed(4), rt: t0, d: nx, pc: pxOf[k] }; }); fq['KRW=X'] = { rp: 1500, rt: t0, d: nx, pc: 1490 };
  D.applyQuotes(fq); await W(300);
  const LQ = S.L.soxq, PQ2 = S.P.soxq, n2 = PQ2.date.length;
  ok('실시간: SOXQ PER = 마지막 PER × 1.1 · 카드·설명·요약 카드에 실시간 표시', LQ && LQ.on && Math.abs(LQ.R - 1.1) < 1e-6 && ['pe_ttm', 'pe_mix', 'pe_ntm'].every(k => Math.abs(LQ[k] - S.sum.soxq[k] * 1.1) < 0.00501)
    && /실시간/.test($('#sm-meta').textContent) && /실시간/.test($('#sm-tabs [data-v="soxq-pe"]').textContent) && $('#sm-pe-lead').textContent.includes(num1(LQ.pe_ntm)) && $$('#sm-stats .sm-lvb').length === 3, [LQ, $('#sm-meta').textContent.slice(0, 80)]);
  const dl = S.ch.pe.data.datasets[0].data;
  ok('실시간: 차트 끝에 점 하나 더(다음 거래일 · 값 = 실시간) · 가격 차트도', dl.length === n2 + 1 && dl[n2].x === Date.parse(nx) / 864e5 && dl[n2].y === LQ.pe_ttm && S.ch.px.data.datasets[0].data[n2].y === LQ.px && Math.abs(LQ.px - S.sum.soxq.px * 1.1) < 1e-3, dl.slice(-2));
  ok('실시간: 역대 위치 = 저장된 날 중 실시간 값보다 낮은 비율', Math.abs(LQ.pe_ntm_p - PQ2.k.pe_ntm.filter(v => v != null && v < LQ.pe_ntm).length / PQ2.k.pe_ntm.filter(v => v != null).length * 100) < 1e-9, LQ.pe_ntm_p);
  const cvq = $('#sm-pe-c'); cvq.scrollIntoView({ block: 'center' }); await W(80);
  const rq = cvq.getBoundingClientRect(), aq = S.ch.pe.chartArea;
  cvq.dispatchEvent(new PointerEvent('pointermove', { clientX: rq.left + aq.right - 2, clientY: rq.top + (aq.top + aq.bottom) / 2, bubbles: true, pointerType: 'mouse' })); await W(60);
  ok('실시간 점 설명창(오른쪽 끝)', /실시간/.test($('#sm-pe-box .sm-tip').textContent) && $('#sm-pe-box .sm-tip').textContent.includes(num1(LQ.pe_ttm)), $('#sm-pe-box .sm-tip').textContent.slice(0, 120));
  cvq.dispatchEvent(new PointerEvent('pointerleave', { bubbles: true, pointerType: 'mouse' }));
  { const zcv = $('#sm-pe-c'); zcv.scrollIntoView({ block: 'center' }); await W(80); const rq2 = zcv.getBoundingClientRect(), aq2 = S.ch.pe.chartArea;
    for (let i = 0; i < 4; i++) zcv.dispatchEvent(new WheelEvent('wheel', { deltaY: -100, clientX: rq2.left + aq2.left + 10, clientY: rq2.top + (aq2.top + aq2.bottom) / 2, bubbles: true, cancelable: true })); await W(150);
    const lvz = S.ch.pe.$o.live, lvl = S.ch.pe.data.datasets[0].data.length; zcv.dispatchEvent(new MouseEvent('dblclick', { bubbles: true })); await W(150);
    ok('확대해 끝이 안 보이면 실시간 점 표시 안 함 · 풀면 다시', lvz === false && lvl < n2 && S.ch.pe.$o.live === true && S.ch.pe.data.datasets[0].data.length === n2 + 1, [lvz, lvl, S.ch.pe.$o.live]); }
  $('#sm-tabs [data-v="soxq-fin"]').click(); await W(400);
  const FQ = S.F.soxq, w0 = FQ.comp0.map(c => c.weight || 0), w1 = FQ.comp.map(c => c.weight || 0), fr0 = rows()[0], fc0 = FQ.comp.find(c => c.sym === fr0.dataset.sym), fb0 = FQ.comp0.find(c => c.sym === fr0.dataset.sym);
  ok('실시간: 기업 표 30종목 = 가격·PER·시가총액 × 1.1 · 비중은 그대로(모두 같은 비율) · 합계', FQ.lon === 30 && Math.abs(FQ.tot / FQ.comp0.reduce((a, c) => a + (c.mcap_usd || 0), 0) - 1.1) < 1e-5 && w0.every((w, i) => Math.abs(w - w1[i]) < 1e-4 + w * 0.01 / (FQ.comp0[i].px || 1))   /* 표 가격은 소수 둘째 자리 반올림 — 값이 싼 종목(예: 분할 뒤 KLAC 138.395 → 138.40)일수록 비율 오차가 큼 */
    && Math.abs(parseFloat(fr0.cells[4].textContent.replace(/,/g, '')) - fb0.pe_ttm * 1.1) <= (fb0.pe_ttm * 1.1 >= 100 ? 0.501 : 0.0501) && Math.abs(fc0.px - fb0.px * 1.1) < 1e-3 && /실시간/.test($('#sm-lead').textContent) && /1,500\\.00/.test($('#sm-fx').textContent), [FQ.lon, fr0.cells[4].textContent, FQ.tot / FQ.comp0.reduce((a, c) => a + (c.mcap_usd || 0), 0), Math.max(...w0.map((w, i) => Math.abs(w - w1[i]))), fb0.sym, fb0.pe_ttm, fb0.px, fc0.px, $('#sm-lead').textContent.slice(0, 40), $('#sm-fx').textContent]);
  ok('실시간: 상세 주가 = 실시간 표시', /실시간/.test($('#sm-dmeta').textContent), $('#sm-dmeta').textContent.slice(-60));
  const sq = {}; Object.keys(fq).forEach(k => { sq[k] = Object.assign({}, fq[k], { d: refD[k] && refD[k] < LS.d ? refD[k] : LS.d }); });
  D.applyQuotes(sq); await W(300);
  ok('같은 거래일 시세(이미 확정 종가에 있음) → 바꾸지 않음', !S.L.soxq.on && S.L.soxq.pe_ntm === S.sum.soxq.pe_ntm && S.F.soxq.lon === 0 && !/실시간/.test($('#sm-tabs [data-v="soxq-pe"]').textContent), S.L.soxq);
  D.liveOff(); await W(300);
  ok('실시간 끄기 → 저장 자료 그대로', !S.L.soxq && rows()[0].cells[4].textContent === D.fmt('pe_ttm', S.F.soxq.comp0.find(c => c.sym === rows()[0].dataset.sym).pe_ttm), rows()[0].cells[4].textContent);
  /* 공유 상태 · 주소 */
  const X = window.dcStateX['semiconductor-index'];
  X.set({ v: 'soxq-fin', co: { soxx: '', soxq: 'AMD' }, p: 'a', sk: 'roe', sd: 1, seg: '', rng: '3', on: [1, 0, 1] });
  for (let i = 0; i < 50 && !(S.v === 'soxq-fin' && $$('#sm-ov-b tr[data-sym]').length); i++) await W(100);
  await W(200);
  const g = X.get();
  ok('공유 상태 되살리기(보기·기업·연간·정렬)', S.v === 'soxq-fin' && $('#sm-co').value === 'AMD' && $('#sm-pd-h0').textContent === '회계연도' && g.sk === 'roe' && g.sd === 1 && g.rng === '3' && g.on.join() === '1,0,1' && $('#sm-ov thead button[data-k="roe"]').parentNode.getAttribute('aria-sort') === 'ascending', g);
  X.set(X.def); await W(300);
  ok('기본값으로 되돌리기 · 주소 # 비움', S.v === 'soxx-fin' && S.p === 'q' && S.sk === 'weight' && !/(v|co|p|r)=/.test(location.hash), [S.v, location.hash]);
  /* 다크·라이트 바꿔도 차트 다시 그림 */
  const th0 = document.documentElement.getAttribute('data-theme');
  document.documentElement.setAttribute('data-theme', th0 === 'light' ? 'dark' : 'light'); await W(250);
  ok('테마 바꾸면 차트 다시 그림', Object.keys(S.ch).filter(k => k.startsWith('m_')).length >= 10);
  document.documentElement.setAttribute('data-theme', th0); await W(200);
  return R;
}"""


USIDX_JS = """async () => {
  const W = ms => new Promise(r => setTimeout(r, ms)), R = [], ok = (n, c, i) => R.push({ name: n, ok: !!c, info: i }), $ = q => document.querySelector(q), $$ = q => [...document.querySelectorAll(q)];
  const D = window.UXdebug; if (!D) { ok('UXdebug 없음', false); return R; }
  const S = D.S, mcn = () => Object.keys(S.ch).filter(k => k.startsWith('m_')).length;
  for (let i = 0; i < 200 && !(S.sum && S.F.ndx && mcn() >= 10); i++) await W(100);
  if (!S.sum || !S.F.ndx) { ok('자료를 불러오지 못함', false, $('#ux-meta').textContent); return R; }
  D.liveOff(); await W(300);   /* 실시간 시세는 끄고(저장 자료 = 기대값) 아래에서 가짜 시세로 따로 확인 */
  const num1 = v => v.toLocaleString('ko-KR', { minimumFractionDigits: 1, maximumFractionDigits: 1 }), nm = c => c.ko || c.name || c.sym;
  /* 위 카드 4개 = summary.json */
  const tb = $$('#ux-tabs .sm-tab'), tv = i => tb[i].querySelector('[data-tv]').textContent;
  ok('보기 카드 4개 · 처음 = 나스닥 100 구성 종목 실적', tb.length === 4 && tb[0].classList.contains('on') && S.v === 'ndx-fin', S.v);
  ok('카드 숫자 = summary (시가총액·선행 PER)', tv(0).startsWith(D.kunit(S.sum.ndx.mcap)) && tv(1).startsWith(D.kunit(S.sum.spx.mcap)) && tv(2).includes(num1(S.sum.ndx.pe_ntm)) && tv(3).includes(num1(S.sum.spx.pe_ntm)), tb.map((t, i) => tv(i)));
  ok('자료 기준 줄(종가·보유 내역·환율)', /확정 종가/.test($('#ux-meta').textContent) && /보유 내역/.test($('#ux-meta').textContent) && /원/.test($('#ux-meta').textContent), $('#ux-meta').textContent);
  /* 구성 종목 표 */
  const F = S.F.ndx, rows = () => $$('#ux-ov-b tr[data-sym]');
  ok('표 줄 수 = 자료(95~110) · 비중 큰 순', rows().length === F.comp.length && F.comp.length >= 95 && F.comp.length <= 110 && rows()[0].dataset.sym === F.comp.slice().sort((a, b) => (b.weight || 0) - (a.weight || 0))[0].sym, rows().length);
  const wsum = F.comp.reduce((a, c) => a + (c.weight || 0), 0);
  ok('비중 합 ≈ 100%', Math.abs(wsum - 100) < 1, wsum);
  const r0 = rows()[0], c0 = F.comp.find(c => c.sym === r0.dataset.sym);
  ok('첫 줄 값 = 자료(비중·후행·선행·회계 PER)', r0.cells[2].textContent === D.fmt('weight', c0.weight) && r0.cells[4].textContent === D.fmt('pe_ttm', c0.pe_ttm) && r0.cells[6].textContent.startsWith(D.fmt('pe_ntm', c0.pe_ntm)) && r0.cells[7].textContent === D.fmt('pe_gaap', c0.pe_gaap), [r0.cells[2].textContent, r0.cells[4].textContent, r0.cells[6].textContent, r0.cells[7].textContent]);
  const tot = F.comp.reduce((a, c) => a + (c.dup ? 0 : (c.mcap_usd || 0)), 0), low = F.comp.filter(c => c.pe_ntm > 0 && c.pe_ttm > 0).sort((a, b) => a.pe_ntm - b.pe_ntm)[0];
  ok('설명: 시가총액 합계(두 번째 클래스 제외) · 최저 선행 PER 종목(흑자만)', $('#ux-lead').textContent.includes(D.kunit(tot) + ' 달러') && $('#ux-lead').textContent.includes(nm(low)) && !!$('#ux-ov-b td.sm-low') && Math.abs(tot - S.sum.ndx.mcap) / S.sum.ndx.mcap < 1e-6, [$('#ux-lead').textContent.slice(0, 160), tot, S.sum.ndx.mcap]);
  $('#ux-ov thead button[data-k="pe_ntm"]').click(); await W(60);
  let v = rows().map(r => F.comp.find(c => c.sym === r.dataset.sym).pe_ntm), nn = v.filter(x => x != null);
  ok('정렬: 선행 PER 큰 순 · 빈 값은 끝', nn.every((x, i) => !i || nn[i - 1] >= x) && v.slice(nn.length).every(x => x == null) && $('#ux-ov thead button[data-k="pe_ntm"]').parentNode.getAttribute('aria-sort') === 'descending', v.slice(0, 5));
  $('#ux-ov thead button[data-k="pe_ntm"]').click(); await W(60);
  v = rows().map(r => F.comp.find(c => c.sym === r.dataset.sym).pe_ntm); nn = v.filter(x => x != null);
  ok('다시 누르면 작은 순', nn.every((x, i) => !i || nn[i - 1] <= x), v.slice(0, 5));
  $('#ux-ov thead button[data-k="weight"]').click(); await W(60);
  const q = $('#ux-q'); q.value = 'nvd'; q.dispatchEvent(new Event('input', { bubbles: true })); await W(60);
  ok('찾기 nvd → 엔비디아 포함 · 모두 nvd 가 들어간 종목', rows().some(r => r.dataset.sym === 'NVDA') && rows().every(r => /nvd/i.test(r.dataset.sym + ' ' + r.cells[1].textContent + ' ' + (F.comp.find(c => c.sym === r.dataset.sym).name || ''))), rows().map(r => r.dataset.sym));
  q.value = ''; q.dispatchEvent(new Event('input', { bubbles: true })); await W(60);
  const seg = $$('#ux-segs .sm-chip')[2], sg = seg && seg.dataset.seg;
  seg.click(); await W(60);
  ok('업종 단추 → 그 업종만', rows().length === F.comp.filter(c => c.seg === sg).length && rows().length > 0 && rows().every(r => F.comp.find(c => c.sym === r.dataset.sym).seg === sg), [sg, rows().length]);
  $('#ux-segs [data-seg=""]').click(); await W(60);
  /* 기업 상세 */
  rows().find(r => r.dataset.sym === 'AAPL').click();
  for (let i = 0; i < 100 && !(S.D.AAPL && S.ch.m_rev && S.ch.m_rev.data.labels.length === S.D.AAPL.q.length); i++) await W(100);
  const qa = S.D.AAPL.q, aa = S.D.AAPL.a;
  ok('행 누르면 상세 = 애플 · 선택칸 · 주소 #co=AAPL', /애플/.test($('#ux-dname').textContent) && $('#ux-co').value === 'AAPL' && /co=AAPL/.test(location.hash) && rows().find(r => r.dataset.sym === 'AAPL').classList.contains('sel'), [$('#ux-dname').textContent, location.hash]);
  ok('타일 12개 · 차트 14칸(자료 없는 칸은 안내)', $$('#ux-tiles .sm-tile').length === 12 && $$('#ux-mcs .sm-mbox').length === 14 && $$('#ux-mcs .sm-mbox').every(b => b.querySelector('canvas') || /공시 자료가 없습니다/.test(b.textContent)), $$('#ux-mcs canvas').length);
  ok('분기 표 줄 = 자료(60개 넘음) · 첫 줄 = 최근 분기 매출', qa.length >= 60 && $$('#ux-pd-b tr').length === qa.length && $('#ux-pd-b tr').cells[2].textContent.startsWith(D.kunit(qa[qa.length - 1].rev)), [$$('#ux-pd-b tr').length, qa.length]);
  const chRev = S.ch.m_rev;
  ok('매출 차트 = 분기 자료(막대)', chRev && chRev.config.type === 'bar' && chRev.data.labels.length === qa.length && chRev.data.datasets[0].data[qa.length - 1] === qa[qa.length - 1].rev, chRev && chRev.data.labels.length);
  const pl = qa[qa.length - 1];
  ok('기간 표 PER = 분기 말 종가 ÷ 4개 분기 회계 EPS (회계 PER 과 같은 크기)', pl.per > 5 && pl.per < 200 && F.comp.find(c => c.sym === 'AAPL').pe_gaap > 0 && Math.abs(Math.log(F.comp.find(c => c.sym === 'AAPL').pe_gaap / pl.per)) < Math.log(2), [pl.per, F.comp.find(c => c.sym === 'AAPL').pe_gaap]);
  $('#ux-per [data-p="a"]').click(); await W(300);
  ok('연간 → 표·차트·머리글 · 주소 p=a', $$('#ux-pd-b tr').length === aa.length && $('#ux-pd-h0').textContent === '회계연도' && S.ch.m_rev.data.labels.length === aa.length && /p=a/.test(location.hash), [$$('#ux-pd-b tr').length, aa.length]);
  $('#ux-per [data-p="q"]').click(); await W(200);
  const sel = $('#ux-co'); sel.value = 'NVDA'; sel.dispatchEvent(new Event('change', { bubbles: true }));
  for (let i = 0; i < 60 && !(S.D.NVDA && /엔비디아/.test($('#ux-dname').textContent)); i++) await W(100);
  ok('선택칸으로 기업 바꾸기', /엔비디아/.test($('#ux-dname').textContent) && /co=NVDA/.test(location.hash), location.hash);
  /* S&P 500 구성 종목 */
  $('#ux-tabs [data-v="spx-fin"]').click();
  for (let i = 0; i < 150 && !(S.F.spx && rows().length > 400); i++) await W(100);
  await W(300);
  const FS = S.F.spx;
  ok('S&P 500 구성 종목: 480~520줄 · 머리글 SPY 비중 · 주소', FS && rows().length === FS.comp.length && FS.comp.length >= 480 && FS.comp.length <= 520 && $('#ux-wh').textContent === 'SPY 비중' && /v=spx-fin/.test(location.hash), [rows().length, location.hash]);
  ok('S&P 500 상세는 SPY 첫 종목(따로 기억)', $('#ux-co').value === FS.comp[0].sym, $('#ux-co').value);
  const brk = FS.comp.find(c => c.sym === 'BRK-B'), mcd = FS.comp.find(c => c.sym === 'MCD');
  ok('버크셔 B·맥도날드 시가총액 크기(클래스·주식 수 단위)', brk && brk.mcap_usd > 3e11 && brk.mcap_usd < 3e12 && mcd && mcd.mcap_usd > 5e10 && mcd.mcap_usd < 1e12, [brk && brk.mcap_usd, mcd && mcd.mcap_usd]);
  rows().find(r => r.dataset.sym === 'MCD').click();
  for (let i = 0; i < 100 && !(S.D.MCD && S.ch.m_mcap); i++) await W(100);
  const mq = S.D.MCD.q.filter(r => r.mcap);
  ok('맥도날드 상세: 기간 말 시가총액이 지금과 같은 크기(가중평균 주식 수 단위 오류 바로잡힘)', mq.length > 40 && mq[mq.length - 1].mcap > mcd.mcap_usd * 0.4 && mq[mq.length - 1].mcap < mcd.mcap_usd * 2.5, mq.length && mq[mq.length - 1].mcap);
  /* PER 추이 */
  $('#ux-tabs [data-v="ndx-pe"]').click();
  for (let i = 0; i < 150 && !(S.P.ndx && S.ch.pe && S.ch.px && S.ch.cov); i++) await W(100);
  await W(200);
  const P = S.P.ndx, last = P.date.length - 1, sm = S.sum.ndx;
  ok('PER: 마지막 날·값 = summary', P.date[last] === sm.date && ['pe_ttm', 'pe_mix', 'pe_ntm'].every(k => P.k[k][last] === sm[k]) && P.k.qqq[last] === sm.px, [P.date[last], sm.date]);
  ok('요약 카드 3개 · 역대 위치·최저·최고 = summary', $$('#ux-stats .sm-stat').length === 3 && ['pe_ttm', 'pe_mix', 'pe_ntm'].every(k => Math.abs(P.st[k].pct - sm[k + '_p']) < 0.051 && P.st[k].min === sm[k + '_lo'] && P.st[k].max === sm[k + '_hi']), ['pe_ttm', 'pe_mix', 'pe_ntm'].map(k => [P.st[k].pct, sm[k + '_p'], P.st[k].min, sm[k + '_lo']]));
  ok('2012년 1월부터 · 차트 3선 · 전체 기간', P.date[0] <= '2012-01-31' && S.ch.pe.data.datasets.length === 3 && S.ch.pe.scales.x.min === P.x[0] && S.ch.pe.scales.x.max === P.x[last], [P.date[0], S.ch.pe.scales.x.min, P.x[0]]);
  ok('바닥 표시 5개 · 마우스 올리기 전부터 그려짐', S.ch.pe.$ux.marks.length === 5 && S.ch.pe.$ux.drawn >= 1 && S.ch.px.$ux.drawn >= 1 && S.ch.cov.$ux.drawn >= 1, [S.ch.pe.$ux.marks.map(m => m[1]), S.ch.pe.$ux.drawn]);
  ok('조정 EPS 기준 값 안내 = summary.adj', /조정 EPS 기준/.test($('#ux-pe-adj').textContent) && $('#ux-pe-adj').textContent.includes(num1(sm.adj.pe_ntm)), $('#ux-pe-adj').textContent.slice(0, 160));
  $('#ux-rng [data-r="5"]').click(); await W(150);
  const st5 = (+P.date[last].slice(0, 4) - 5) + P.date[last].slice(4), i5 = P.date.findIndex(d => d >= st5);
  ok('5년 → 그날부터 · 가격·비중 차트도 · 주소 r=5', S.ch.pe.scales.x.min === P.x[i5] && S.ch.px.scales.x.min === P.x[i5] && S.ch.cov.scales.x.min === P.x[i5] && /r=5/.test(location.hash), [S.ch.pe.scales.x.min, P.x[i5]]);
  $('#ux-lines [data-line="pe_ttm"]').click(); $('#ux-lines [data-line="pe_mix"]').click(); await W(120);
  ok('선 끄기 → 1선', S.ch.pe.data.datasets.length === 1);
  $('#ux-lines [data-line="pe_ntm"]').click(); await W(80);
  ok('마지막 선은 끌 수 없음', S.ch.pe.data.datasets.length === 1 && S.on.pe_ntm);
  $('#ux-lines [data-line="pe_ttm"]').click(); $('#ux-lines [data-line="pe_mix"]').click(); $('#ux-rng [data-r="all"]').click(); await W(150);
  const cv = $('#ux-pe-c'); cv.scrollIntoView({ block: 'center' }); await W(100);
  const ca = S.ch.pe.chartArea, rc = cv.getBoundingClientRect();
  cv.dispatchEvent(new PointerEvent('pointermove', { clientX: rc.left + (ca.left + ca.right) / 2, clientY: rc.top + (ca.top + ca.bottom) / 2, bubbles: true, pointerType: 'mouse' })); await W(60);
  const tip = $('#ux-pe-box .sm-tip');
  ok('차트 설명창: 날짜·QQQ 가격·3선·계산 비중', tip.style.display === 'block' && /년 .*월 .*일/.test(tip.textContent) && /QQQ/.test(tip.textContent) && (tip.textContent.match(/배/g) || []).length >= 3 && /계산 비중/.test(tip.textContent), tip.textContent.slice(0, 160));
  cv.dispatchEvent(new PointerEvent('pointerleave', { bubbles: true, pointerType: 'mouse' })); await W(40);
  ok('설명창 닫힘', tip.style.display === 'none');
  /* 휠 확대·축소 · Shift 휠·끌어 옮기기 · 두 번 누르기 · [고른 기간으로] · 기간 단추로 풀기 (2026-11-22) */
  {
    const PF = 'ux', HX = '$ux';
    const zc = ch => [ch.scales.x.min, ch.scales.x.max], zbt = () => $('#' + PF + '-pe-box .sm-zr');
    const wh = (el, dy, x, y, o) => { const ev = new WheelEvent('wheel', Object.assign({ deltaY: dy, clientX: x, clientY: y, bubbles: true, cancelable: true }, o || {})); el.dispatchEvent(ev); return ev.defaultPrevented; };
    cv.scrollIntoView({ block: 'center' }); await W(100);
    const zr = cv.getBoundingClientRect(), za = S.ch.pe.chartArea, zx = zr.left + za.left + (za.right - za.left) * 0.3, zy = zr.top + (za.top + za.bottom) / 2;
    const s0 = zc(S.ch.pe), y0 = S.ch.pe.scales.y.max, at = S.ch.pe.scales.x.getValueForPixel(zx - zr.left), fr = v => (at - v[0]) / (v[1] - v[0]);
    ok('휠: 다 보이는데 줄이기 → 막지 않음(페이지 스크롤) · 단추 숨김', wh(cv, 100, zx, zy) === false && zbt().hidden);
    let pv = 0; for (let i = 0; i < 4; i++) pv += wh(cv, -100, zx, zy) ? 1 : 0; await W(150);
    const s1 = zc(S.ch.pe);
    ok('휠 확대: 구간 줄어듦 · 마우스 자리 날짜 그대로 · 가격·비중 차트 같은 구간 · 세로축 = 보이는 구간 · [고른 기간으로] 보임', pv === 4 && s1[1] - s1[0] < (s0[1] - s0[0]) * 0.6 && Math.abs(fr(s1) - fr(s0)) < 0.03 && zc(S.ch.px).join() === s1.join() && zc(S.ch.cov).join() === s1.join() && S.ch.pe.scales.y.max <= y0 && !zbt().hidden, [s0, s1, fr(s0), fr(s1), y0, S.ch.pe.scales.y.max]);
    wh(cv, 200, zx, zy, { shiftKey: true }); await W(150);
    const s2 = zc(S.ch.pe);
    ok('Shift+휠: 같은 폭으로 뒤 날짜로 옮김', s2[0] > s1[0] && Math.abs((s2[1] - s2[0]) - (s1[1] - s1[0])) <= 8, [s1, s2]);
    cv.dispatchEvent(new PointerEvent('pointerdown', { clientX: zx, clientY: zy, button: 0, pointerId: 7, bubbles: true, cancelable: true, pointerType: 'mouse' }));
    cv.dispatchEvent(new PointerEvent('pointermove', { clientX: zx + 120, clientY: zy, pointerId: 7, bubbles: true, pointerType: 'mouse' }));
    cv.dispatchEvent(new PointerEvent('pointerup', { clientX: zx + 120, clientY: zy, pointerId: 7, bubbles: true, pointerType: 'mouse' })); await W(150);
    const s3 = zc(S.ch.pe);
    ok('마우스로 오른쪽으로 끌기 → 앞 날짜로 · 폭 그대로', s3[0] < s2[0] && Math.abs((s3[1] - s3[0]) - (s2[1] - s2[0])) <= 8, [s2, s3]);
    const pc = $('#' + PF + '-px-c'), pr = pc.getBoundingClientRect(), pa = S.ch.px.chartArea;
    for (let i = 0; i < 40; i++) wh(pc, -400, pr.left + (pa.left + pa.right) / 2, pr.top + (pa.top + pa.bottom) / 2); await W(200);
    const s4 = zc(S.ch.pe), n4 = S.ch.pe.data.datasets[0].data.length, lb = S.ch.pe.scales.x.ticks.map(t => t.label);
    ok('가격 차트에서 휠 → 세 차트 함께 · 가장 좁게 약 15거래일 · 눈금 월.일', zc(S.ch.px).join() === s4.join() && zc(S.ch.cov).join() === s4.join() && n4 >= 12 && n4 <= 30 && lb.length >= 2 && lb.every(l => /^(\\d{1,2}\\.\\d{1,2}|\\d{4})$/.test(l)), [n4, lb]);
    cv.dispatchEvent(new PointerEvent('pointermove', { clientX: zr.left + (za.left + za.right) / 2, clientY: zy, bubbles: true, pointerType: 'mouse' })); await W(60);
    const tp = $('#' + PF + '-pe-box .sm-tip');
    ok('확대한 채 설명창 = 보이는 구간 안 날짜', tp.style.display === 'block' && S.ch.pe[HX].hx >= s4[0] && S.ch.pe[HX].hx <= s4[1], [S.ch.pe[HX].hx, s4]);
    cv.dispatchEvent(new PointerEvent('pointerleave', { bubbles: true, pointerType: 'mouse' })); await W(40);
    cv.dispatchEvent(new MouseEvent('dblclick', { bubbles: true })); await W(150);
    ok('두 번 누르기 → 고른 기간(전체) · 단추 숨김', zc(S.ch.pe).join() === s0.join() && zc(S.ch.cov).join() === s0.join() && zbt().hidden, zc(S.ch.pe));
    for (let i = 0; i < 3; i++) wh(cv, -100, zx, zy); await W(150);
    zbt().click(); await W(150);
    ok('[고른 기간으로] 누르기 → 원래대로', zc(S.ch.pe).join() === s0.join() && zbt().hidden, zc(S.ch.pe));
    for (let i = 0; i < 3; i++) wh(cv, -100, zx, zy); await W(150);
    $('#' + PF + '-rng [data-r="3"]').click(); await W(150);
    const st3 = (+P.date[last].slice(0, 4) - 3) + P.date[last].slice(4), i3 = P.date.findIndex(d => d >= st3);
    ok('기간 단추 → 확대 풀리고 그 기간', S.ch.pe.scales.x.min === P.x[i3] && S.ch.pe.scales.x.max === P.x[last] && zbt().hidden, [S.ch.pe.scales.x.min, P.x[i3]]);
    for (let i = 0; i < 3; i++) wh(cv, -100, zx, zy); await W(150);
    ok('3년 안에서 확대 → 바깥 끝 = 3년', S.ch.pe.scales.x.min >= P.x[i3] && S.ch.pe.scales.x.max - S.ch.pe.scales.x.min < P.x[last] - P.x[i3], zc(S.ch.pe));
    $('#' + PF + '-rng [data-r="all"]').click(); await W(150);
    ok('전체로 돌아옴', zc(S.ch.pe).join() === s0.join() && zbt().hidden);
  }
  /* S&P 500 PER */
  $('#ux-tabs [data-v="spx-pe"]').click();
  for (let i = 0; i < 150 && !(S.P.spx && S.v === 'spx-pe' && S.ch.pe); i++) await W(100);
  await W(200);
  const PS = S.P.spx;
  ok('S&P 500 PER 마지막 값 = summary · SPY 가격', ['pe_ttm', 'pe_mix', 'pe_ntm'].every(k => PS.k[k][PS.date.length - 1] === S.sum.spx[k]) && PS.k.spy[PS.date.length - 1] === S.sum.spx.px);
  /* 실시간 반영 — 가짜 시세(모든 종목 +10% · 다음 거래일)로 지수 PER·기업 표·카드·차트 끝 점 */
  const r_ = D.lvRatio;
  ok('실시간 비율: 다음 거래일 = 지금 ÷ 마지막 종가 · 같은 날 = 1 · 액면분할 날 = 전일 종가 기준 · 이상값 버림', r_({ rp: 110, pc: 100, d: '2026-11-09' }, 100, '2026-11-06') === 1.1 && r_({ rp: 110, pc: 100, d: '2026-11-06' }, 100, '2026-11-06') === 1
    && Math.abs(r_({ rp: 11, pc: 10, d: '2026-11-09' }, 100, '2026-11-06') - 1.1) < 1e-12 && r_({ rp: 300, pc: 100, d: '2026-11-09' }, 100, '2026-11-06') === null && r_(null, 100, '2026-11-06') === null && r_({ rp: 0, d: '2026-11-09' }, 100, '2026-11-06') === null, '');
  const LS = S.sum.spx.live, nx = new Date(Date.parse(LS.d) + 3 * 864e5).toISOString().slice(0, 10), t0 = Math.floor(Date.now() / 1000) - 60, fq = {}, pxOf = {};
  ['ndx', 'spx'].forEach(e => { S.sum[e].live.syms.forEach(c => { if (c[2]) pxOf[c[0]] = c[2]; }); S.sum[e].live.pos.forEach(p => { pxOf[p[0]] = p[2]; }); });
  pxOf.QQQ = S.sum.ndx.px; pxOf.SPY = S.sum.spx.px;
  /* 기업 표 종목은 표 가격 × 1.1 (2026-12-06 — 바구니 가격(소수 4자리 원값)과 표 가격(2자리)이 반올림만큼 달라 '표 = × 1.1' 을 1e-3 안으로 못 맞추던 것)
     · 바구니 쪽 비율은 1.1 ± 0.00002 라 지수 PER 검사(± 0.0001)에 그대로 들어감 */
  const refD = {};   /* 종목마다 자료에 있는 마지막 가격 날짜(표 pxd) — 같은 거래일 시세 검사용 */
  ['ndx', 'spx'].forEach(e => { ((S.F[e] && S.F[e].comp0) || []).forEach(c => { if (c.px > 0 && c.pxd) { pxOf[c.sym] = c.px; if (!refD[c.sym] || c.pxd < refD[c.sym]) refD[c.sym] = c.pxd; } }); });
  const ls = D.lvSyms();
  ok('실시간 종목 목록 = 두 바구니 종목 + QQQ·SPY·환율 · Worker 한도 600 안', ls.length <= 600 && ls.includes('KRW=X') && ls.includes('QQQ') && ls.includes('SPY') && Object.keys(pxOf).every(k => ls.includes(k)), [ls.length, Object.keys(pxOf).filter(k => !ls.includes(k)).slice(0, 5)]);
  Object.keys(pxOf).forEach(k => { fq[k] = { rp: +(pxOf[k] * 1.1).toFixed(4), rt: t0, d: nx, pc: pxOf[k] }; }); fq['KRW=X'] = { rp: 1500, rt: t0, d: nx, pc: 1490 };
  D.applyQuotes(fq); await W(400);
  const LQ = S.L.spx, n2 = PS.date.length;
  ok('실시간: S&P 500 PER = 마지막 PER × 1.1 · 카드·설명·요약 카드에 실시간 표시', LQ && LQ.on && Math.abs(LQ.R - 1.1) < 1e-4 && ['pe_ttm', 'pe_mix', 'pe_ntm'].every(k => Math.abs(LQ[k] - S.sum.spx[k] * 1.1) < 0.011)
    && /실시간/.test($('#ux-meta').textContent) && /실시간/.test($('#ux-tabs [data-v="spx-pe"]').textContent) && $('#ux-pe-lead').textContent.includes(num1(LQ.pe_ntm)) && $$('#ux-stats .sm-lvb').length === 3, [LQ && LQ.R, $('#ux-meta').textContent.slice(0, 80)]);
  const dl = S.ch.pe.data.datasets[0].data;
  ok('실시간: 차트 끝에 점 하나 더(다음 거래일 · 값 = 실시간) · 가격 차트도', dl.length === n2 + 1 && dl[n2].x === Date.parse(nx) / 864e5 && dl[n2].y === LQ.pe_ttm && S.ch.px.data.datasets[0].data[n2].y === LQ.px && Math.abs(LQ.px - S.sum.spx.px * 1.1) < 1e-3, dl.slice(-2));
  ok('실시간: 역대 위치 = 저장된 날 중 실시간 값보다 낮은 비율', Math.abs(LQ.pe_ntm_p - PS.k.pe_ntm.filter(v => v != null && v < LQ.pe_ntm).length / PS.k.pe_ntm.filter(v => v != null).length * 100) < 1e-9, LQ.pe_ntm_p);
  { const zcv = $('#ux-pe-c'); zcv.scrollIntoView({ block: 'center' }); await W(80); const rq2 = zcv.getBoundingClientRect(), aq2 = S.ch.pe.chartArea;
    for (let i = 0; i < 4; i++) zcv.dispatchEvent(new WheelEvent('wheel', { deltaY: -100, clientX: rq2.left + aq2.left + 10, clientY: rq2.top + (aq2.top + aq2.bottom) / 2, bubbles: true, cancelable: true })); await W(150);
    const lvz = S.ch.pe.$o.live, lvl = S.ch.pe.data.datasets[0].data.length; zcv.dispatchEvent(new MouseEvent('dblclick', { bubbles: true })); await W(150);
    ok('확대해 끝이 안 보이면 실시간 점 표시 안 함 · 풀면 다시', lvz === false && lvl < n2 && S.ch.pe.$o.live === true && S.ch.pe.data.datasets[0].data.length === n2 + 1, [lvz, lvl, S.ch.pe.$o.live]); }
  ok('실시간: 카드 시가총액 = 합계 × 1.1', Math.abs(S.L.ndx.mcap / S.sum.ndx.mcap - 1.1) < 0.01 && /실시간/.test($('#ux-tabs [data-v="ndx-fin"]').textContent), S.L.ndx.mcap / S.sum.ndx.mcap);
  $('#ux-tabs [data-v="spx-fin"]').click(); await W(500);
  const FQ = S.F.spx, has = c => c.px > 0 && c.pxd, nlv = FQ.comp0.filter(has).length, fr0 = rows()[0], fc0 = FQ.comp.find(c => c.sym === fr0.dataset.sym), fb0 = FQ.comp0.find(c => c.sym === fr0.dataset.sym);
  const tot0 = FQ.comp0.reduce((a, c) => a + (c.dup ? 0 : (c.mcap_usd || 0) * (has(c) ? 1.1 : 1)), 0);
  ok('실시간: 기업 표 = 가격·PER·시가총액 × 1.1 · 합계 · 원화(실시간 환율)', FQ.lon === nlv && Math.abs(FQ.tot / tot0 - 1) < 1e-6 && Math.abs(fc0.px - fb0.px * 1.1) < 1e-3 && Math.abs(parseFloat(fr0.cells[4].textContent.replace(/,/g, '')) - fb0.pe_ttm * 1.1) <= (fb0.pe_ttm * 1.1 >= 100 ? 0.501 : 0.0501) && /실시간/.test($('#ux-lead').textContent) && /1,500\\.00/.test($('#ux-fx').textContent), [FQ.lon, nlv, fr0.cells[4].textContent]);
  const w1 = FQ.comp.reduce((a, c) => a + (c.weight || 0), 0);
  ok('실시간: 비중 다시 계산해도 합 그대로', Math.abs(w1 - FQ.comp0.reduce((a, c) => a + (c.weight || 0), 0)) < 1e-6, w1);
  ok('실시간: 상세 주가 = 실시간 표시', /실시간|종가 ·/.test($('#ux-dmeta').textContent), $('#ux-dmeta').textContent.slice(-80));
  /* 같은 거래일 시세 = 종목마다 자료에 이미 있는 그날(표 가격 날짜가 바구니 날짜보다 이른 종목은 그 날짜 — 그 종목엔 바구니 날짜 시세가 '새 값'이 맞음) */
  const sq = {}; Object.keys(fq).forEach(k => { sq[k] = Object.assign({}, fq[k], { d: refD[k] && refD[k] < LS.d ? refD[k] : LS.d }); });
  D.applyQuotes(sq); await W(300);
  ok('같은 거래일 시세(이미 확정 종가에 있음) → 바꾸지 않음', !S.L.spx.on && S.L.spx.pe_ntm === S.sum.spx.pe_ntm && S.F.spx.lon === 0 && !/실시간/.test($('#ux-tabs [data-v="spx-pe"]').textContent), S.L.spx);
  D.liveOff(); await W(300);
  ok('실시간 끄기 → 저장 자료 그대로', !S.L.spx && rows()[0].cells[4].textContent === D.fmt('pe_ttm', S.F.spx.comp0.find(c => c.sym === rows()[0].dataset.sym).pe_ttm), rows()[0].cells[4].textContent);
  /* 공유 상태 · 주소 */
  const X = window.dcStateX['nasdaq100-sp500-index'];
  X.set({ v: 'spx-fin', co: { ndx: '', spx: 'MSFT' }, p: 'a', sk: 'roe', sd: 1, seg: '', rng: '3', on: [1, 0, 1] });
  for (let i = 0; i < 80 && !(S.v === 'spx-fin' && S.D.MSFT && $('#ux-pd-h0').textContent === '회계연도'); i++) await W(100);
  await W(200);
  const g = X.get();
  ok('공유 상태 되살리기(보기·기업·연간·정렬)', S.v === 'spx-fin' && $('#ux-co').value === 'MSFT' && $('#ux-pd-h0').textContent === '회계연도' && g.sk === 'roe' && g.sd === 1 && g.rng === '3' && g.on.join() === '1,0,1' && $('#ux-ov thead button[data-k="roe"]').parentNode.getAttribute('aria-sort') === 'ascending', g);
  X.set(X.def); await W(400);
  ok('기본값으로 되돌리기 · 주소 # 비움', S.v === 'ndx-fin' && S.p === 'q' && S.sk === 'weight' && !/(v|co|p|r)=/.test(location.hash), [S.v, location.hash]);
  /* 다크·라이트 바꿔도 차트 다시 그림 */
  for (let i = 0; i < 60 && mcn() < 10; i++) await W(100);
  const th0 = document.documentElement.getAttribute('data-theme');
  document.documentElement.setAttribute('data-theme', th0 === 'light' ? 'dark' : 'light'); await W(300);
  ok('테마 바꾸면 차트 다시 그림', mcn() >= 10, mcn());
  document.documentElement.setAttribute('data-theme', th0); await W(200);
  return R;
}"""


def rates_check(page, base, fail, errs, ignorable):
    """[RATES] 전세계 금리 (/world-rates/) — 화면 흐름 RATES_JS · 휴대폰 넘침 · 콘솔 오류"""
    errs.clear()
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(base + 'world-rates/', wait_until='load'); page.wait_for_timeout(800)
    for t in page.evaluate(RATES_JS):
        if not t['ok']:
            fail('rates', '%s%s' % (t['name'], (' — ' + str(t.get('info'))[:300]) if t.get('info') else ''))
    page.set_viewport_size({'width': 360, 'height': 800}); page.wait_for_timeout(300)
    r = page.evaluate("() => [document.documentElement.scrollWidth, innerWidth, document.querySelectorAll('#wr-kpis .wr-kpi').length]")
    if r[0] > r[1] + 1:
        fail('rates', '휴대폰(360)에서 가로 넘침 %s' % r)
    for t in [t for t, u in errs if not ignorable(t, u)][:3]:
        fail('rates', '콘솔 오류: ' + t[:200])
    page.set_viewport_size({'width': 1440, 'height': 900})


FEDIND_JS = """async (mock) => {
  const W = ms => new Promise(r => setTimeout(r, ms)), R = [], ok = (n, c, i) => R.push({ name: n, ok: !!c, info: i }), $ = q => document.querySelector(q), $$ = q => [...document.querySelectorAll(q)];
  for (let i = 0; i < 100 && !(window.FIdebug && FIdebug.S.d && FIdebug.S.ch); i++) await W(100);
  const F = FIdebug, S = F.S, d = S.d;
  if (!d) { ok('자료를 불러오지 못함', false); return { R }; }
  for (let i = 0; i < 100 && !S.liveAt && S.liveErr === 0; i++) await W(100);   /* 실시간 선물(배포: Worker /q · 로컬: 가짜 응답) */
  const out = { R, live: S.liveAt > 0, rowsLive: F.futRows().filter(r => r.live).length };
  const pn = F.pathNow();
  out.path = pn ? { rows: pn.rows.map(r => [r.ym, r.p]), meets: pn.meets, effr: pn.effr, lo: pn.lo, hi: pn.hi, P: pn.P.map(x => ({ d: x.d, mid: x.mid, o: x.o.map(o => [o.mid, o.p]) })) } : null;
  out.kpis = $$('#fi-kpis .fi-kpi').map(e => e.innerText);
  out.cards = $$('#fi-grid .fi-ind').map(e => [e.getAttribute('data-ind'), e.querySelector('.fi-ind-v').childNodes[0].textContent, (e.querySelector('.fi-sig') || {}).className || '', e.innerText]);
  out.pathRows = $$('#fi-path-t tr').map(r => r.innerText);
  out.sepCells = $$('#fi-sep-t tbody tr').map(r => [...r.cells].map(c => (c.querySelector('b') || c).textContent.trim()));
  out.seph = $$('#fi-seph tr').map(r => [...r.cells].map(c => c.textContent.trim()));
  out.cal = $$('#fi-cal tr').map(r => [r.cells[0].textContent, r.cells[1].querySelector('b') ? r.cells[1].querySelector('b').textContent : '']);
  out.dots = S.dch ? S.dch.data.datasets[0].data.length : -1;
  out.trOut = $('#fi-tr-out') ? $('#fi-tr-out').innerText : '';
  /* 큰 차트 */
  const ds = k => S.ch.data.datasets.find(x => x._k === k);
  const pc = d.ind.pcec.s, last = pc[pc.length - 1];
  ok('처음 차트 = 근원 PCE · 기준금리(범위 위·아래) · 2% 선 · 예상치(연준 중앙값·나우캐스트·선물 경로·점도표 금리)', S.sel === 'pcec' && ds('main') && ds('pol') && ds('pol2') && ds('ref') && ds('sep') && ds('pfut') && ds('psep'),
     S.ch.data.datasets.map(x => x._k));
  const m = ds('main').data, ml = m[m.length - 1];
  ok('차트 마지막 점 = 자료 마지막 달 값', ml.x === Date.parse(last[0] + '-01') / 864e5 && Math.abs(ml.y - last[1]) < 1e-9, [ml, last]);
  ok('2% 목표 선', ds('ref').data.every(p => p.y === 2));
  const sepD = ds('sep').data, P = d.sep, yi = P.cols.indexOf(String(new Date(sepD[0].x * 864e5).getUTCFullYear()));
  ok('연준 전망 점 = SEP 근원 PCE 중앙값 · 중심 경향 막대', yi >= 0 && sepD[0].y === P.v.pcec.md[yi] && sepD[0].lo === P.v.pcec.ct[yi][0] && sepD[0].hi === P.v.pcec.ct[yi][1], [sepD[0], P.v.pcec]);
  const T = d.tgt[d.tgt.length - 1], pol = ds('pol').data, pol2 = ds('pol2').data;
  ok('기준금리 선 끝 = 지금 목표 범위', pol[pol.length - 1].y === T[2] && pol2[pol2.length - 1].y === T[1], [pol.slice(-1), T]);
  const x10 = S.ch.scales.x.min;
  ok('10년 기간(시작 = 마지막 자료 − 10년)', Math.abs(x10 - (Date.parse(last[0] + '-01') / 864e5 - 3653)) <= 1, x10);
  $('#fi-per [data-per="ALL"]').click(); await W(60);
  ok('전체 → 첫 자료부터', S.ch.scales.x.min === Date.parse(pc[0][0] + '-01') / 864e5, S.ch.scales.x.min);
  $('#fi-per [data-per="1Y"]').click(); await W(60);
  ok('1년 → 예상치(내년 말까지) 포함 · 시작 = 마지막 − 1년', Math.abs(S.ch.scales.x.min - (Date.parse(last[0] + '-01') / 864e5 - 365)) <= 1 && S.ch.scales.x.max > Date.parse(last[0] + '-01') / 864e5 + 30, [S.ch.scales.x.min, S.ch.scales.x.max]);
  $('#fi-fc').click(); await W(60);
  ok('예상치 끄기 → 예상 점·선 없음 · 끝 = 마지막 자료', !ds('sep') && !ds('nc') && !ds('pfut') && S.ch.scales.x.max === Date.parse(last[0] + '-01') / 864e5, S.ch.data.datasets.map(x => x._k));
  $('#fi-fc').click(); $('#fi-ovl').click(); await W(60);
  ok('기준금리 끄기 → 기준금리 선 없음', !ds('pol') && !ds('pfut'), S.ch.data.datasets.map(x => x._k));
  $('#fi-ovl').click(); await W(60);
  const sel = $('#fi-sel'); sel.value = 'nfp'; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(80);
  const nf = d.ind.nfp.s, nl = nf[nf.length - 1];
  ok('비농업 일자리: 막대 · 만 명(천 명 ÷ 10) · 기준금리는 오른쪽 축', ds('main').type === 'bar' && Math.abs(ds('main').data[ds('main').data.length - 1].y - nl[1] / 10) < 1e-9 && ds('pol').yAxisID === 'y2' && S.ch.options.scales.y2.display, [ds('main').type, ds('pol').yAxisID]);
  $('#fi-alt-c').click(); await W(80);
  const a3 = d.ind.nfp.a3;
  ok('3개월 평균 켜기 → 보조 선 = a3', ds('alt') && Math.abs(ds('alt').data[ds('alt').data.length - 1].y - a3[a3.length - 1][1] / 10) < 1e-9);
  sel.value = 'jolts'; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(80); $('#fi-alt-c').click(); await W(80);
  const vu = d.ind.jolts.vu;
  ok('구인 건수 → 실업자 1명당 구인(배) 로 바꿔 보기 · 1배 선', Math.abs(ds('main').data[ds('main').data.length - 1].y - vu[vu.length - 1][1]) < 1e-9 && ds('ref').data[0].y === 1, ds('main').data.slice(-1));
  sel.value = 'cpi'; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(80);
  ok('CPI: 기준선 2.4%(2% 목표와 맞는 CPI) · 나우캐스트 점(아직 발표 안 된 달)', ds('ref').data[0].y === 2.4 && (!ds('nc') || ds('nc').data.length >= 2), ds('nc') && ds('nc').data);
  sel.value = 'pcec'; sel.dispatchEvent(new Event('change', { bubbles: true })); $('#fi-per [data-per="10Y"]').click(); await W(80);
  /* 손가락 값 */
  const cv = $('#fi-chart'), rc = cv.getBoundingClientRect(), a = S.ch.chartArea;
  cv.dispatchEvent(new MouseEvent('mousemove', { clientX: rc.left + a.left + (a.right - a.left) * 0.5, clientY: rc.top + a.top + 30, bubbles: true })); await W(60);
  ok('차트 위 손가락 값(근원 PCE · 기준금리)', $('#fi-tip').style.display === 'block' && /근원 PCE/.test($('#fi-tip').innerText) && /기준금리/.test($('#fi-tip').innerText), $('#fi-tip').innerText);
  cv.dispatchEvent(new MouseEvent('mouseleave', { bubbles: true }));
  /* 카드 누르기 → 차트 */
  $('[data-ind="unrate"]').click(); await W(80);
  ok('실업률 카드 누르기 → 차트가 실업률 · 기준선 = 연준 장기 실업률', S.sel === 'unrate' && ds('ref').data[0].y === P.v.unrate.md[P.cols.indexOf('LR')] && $('#fi-sel').value === 'unrate', [S.sel, ds('ref').data[0]]);
  $('#fi-grp [data-grp="job"]').click(); await W(60);
  ok('고용 묶음 → 고용 카드 5개', $$('#fi-grid .fi-ind').length === 5 && $$('#fi-grid .fi-ind').every(e => ['unrate', 'nfp', 'claims', 'jolts', 'sahm'].includes(e.getAttribute('data-ind'))), $$('#fi-grid .fi-ind').map(e => e.getAttribute('data-ind')));
  $('#fi-grp [data-grp="all"]').click(); await W(60);
  /* 테일러 준칙 — 값 바꾸기 */
  const rs = $('#fi-tr-rs'); rs.value = '1'; rs.dispatchEvent(new Event('input', { bubbles: true })); await W(60);
  out.trOut1 = $('#fi-tr-out').innerText;
  $('#fi-tr-r').value = 'bal'; $('#fi-tr-r').dispatchEvent(new Event('change', { bubbles: true })); await W(60);
  out.trOutBal = $('#fi-tr-out').innerText;
  $('#fi-tr-reset').click(); await W(60);
  ok('테일러 기본값으로 → 처음 값', $('#fi-tr-out').innerText === out.trOut && rs.value === '', [$('#fi-tr-out').innerText.slice(0, 80)]);
  /* 공유 상태 */
  const X = window.dcStateX && window.dcStateX['fed-indicators'];
  X.set({ sel: 'gdp', per: '5Y', grp: 'gro', ovl: 0, alt: 0, fc: 1, ti: 'cpic', tr: 'bal', rs: '0.8', us: '4.4' }); await W(80);
  const g = X.get();
  ok('공유 링크·내 저장함 상태 왕복', g.sel === 'gdp' && g.per === '5Y' && g.grp === 'gro' && !g.ovl && g.ti === 'cpic' && g.tr === 'bal' && g.rs === '0.8' && S.sel === 'gdp' && !ds('pol') && $$('#fi-grid .fi-ind').length === 1, g);
  X.set(X.def); await W(80);
  ok('기본값으로 되돌리기', S.sel === 'pcec' && S.per === '10Y' && S.ovl === 1 && $$('#fi-grid .fi-ind').length === 14, X.get());
  /* 미국 서머타임 → 한국 시간 */
  const k = ms => new Date(ms + 9 * 3600e3).toISOString().slice(0, 16);
  ok('미국 동부 → 한국 시간 (서머타임 시작·끝 주변)', k(F.et2ms('2027-03-12', 8, 30)) === '2027-03-12T22:30' && k(F.et2ms('2027-03-15', 8, 30)) === '2027-03-15T21:30'
     && k(F.et2ms('2026-10-30', 14, 0)) === '2026-10-31T03:00' && k(F.et2ms('2026-11-02', 14, 0)) === '2026-11-03T04:00' && k(F.et2ms('2027-01-05', 10, 0)) === '2027-01-06T00:00',
     [k(F.et2ms('2027-03-12', 8, 30)), k(F.et2ms('2027-03-15', 8, 30)), k(F.et2ms('2026-10-30', 14, 0)), k(F.et2ms('2026-11-02', 14, 0))]);
  const txt = $('#page-fedind').innerText;
  ok('화면에 NaN·undefined·null·Infinity 없음', !/NaN|undefined|null|Infinity/.test(txt), (txt.match(/.{0,30}(NaN|undefined|null|Infinity).{0,30}/) || [''])[0]);
  ok('설명글 · 자주 묻는 질문 8개 · 자동 요약', $$('#page-fedind .guide .g-faq').length === 8 && !!$('#asum-fedind') && $('#asum-fedind').innerText.length > 600, [$$('#page-fedind .guide .g-faq').length]);
  out.trDef = F.trDefaults();
  /* 경로 계산 합성 예: 앞에서 풀기(이른 날 회의가 잇달아)·달 마지막 날 회의·선물이 끊긴 달 — 지금 일정만으로는 안 쓰이는 길까지 */
  const mk = (a, n, f) => { const r = []; for (let i = 0; i < n; i++) { const y = +a.slice(0, 4), mo = +a.slice(5, 7) - 1 + i; r.push({ ym: (y + Math.floor(mo / 12)) + '-' + ('0' + (mo % 12 + 1)).slice(-2), p: f(i) }); } return r; };
  out.syn = [
    { rows: mk('2027-02', 6, i => 96.10 - 0.11 * i - (i % 2) * 0.013), meets: ['2027-03-03', '2027-04-02', '2027-05-30'], effr: 3.90 },
    { rows: mk('2027-01', 5, i => 96.00 - 0.07 * i), meets: ['2027-01-31', '2027-03-18', '2027-04-30'], effr: 3.95 },
    { rows: mk('2027-01', 4, i => 95.80 + 0.05 * i), meets: ['2027-01-27', '2027-02-10', '2027-03-24', '2027-06-16'], effr: 4.12 },
    { rows: mk('2026-12', 13, i => 96.11 - 0.03 * i * i / 4), meets: ['2026-12-09', '2027-01-27', '2027-03-17', '2027-04-28', '2027-06-09', '2027-07-28', '2027-09-15', '2027-10-27', '2027-11-17'], effr: 3.89 }
  ].map(sc => ({ rows: sc.rows.map(r => [r.ym, r.p]), meets: sc.meets, effr: sc.effr, got: F.pathCalc(sc.rows, sc.meets, sc.effr, '0000').map(x => [x.d, x.post, x.how]) }));
  return out;
}"""


def _fi_path(rows, meets, effr):
    """[FEDIND] 시장 예상 경로 — 화면(pathCalc)과 따로 짠 같은 방식 (CME 고정점 · 앞·뒤 풀기 중 오차 덜 커지는 쪽)"""
    import calendar as _cal
    R = {ym: 100 - p for ym, p in rows}
    ymadd = lambda m, k: '%04d-%02d' % (int(m[:4]) + (int(m[5:7]) - 1 + k) // 12, (int(m[5:7]) - 1 + k) % 12 + 1)
    M = sorted(d for d in meets if d[:7] in R)
    has = {d[:7] for d in M}
    X = []
    for d in M:
        ym = d[:7]; N = _cal.monthrange(int(ym[:4]), int(ym[5:]))[1]; a = int(d[8:]); nx, pv = ymadd(ym, 1), ymadd(ym, -1)
        X.append(dict(d=d, ym=ym, N=N, a=a, b=N - a, A=R[ym], postA=R[nx] if nx not in has and nx in R else None, preA=R[pv] if pv not in has and pv in R else None))
    INF = 1e9
    for i, x in enumerate(X):
        if x['preA'] is not None: pr, ep = x['preA'], 1
        elif i == 0: pr, ep = effr, 0.5
        elif X[i - 1]['ym'] == ymadd(x['ym'], -1) and X[i - 1]['pf'] is not None: pr, ep = X[i - 1]['pf'], X[i - 1]['ef']
        else: pr, ep = None, INF
        x['prf'] = pr
        if x['postA'] is not None: x['pf'], x['ef'] = x['postA'], 1
        elif pr is not None and x['b'] > 0: x['pf'], x['ef'] = (x['A'] * x['N'] - pr * x['a']) / x['b'], x['N'] / x['b'] + x['a'] / x['b'] * ep
        else: x['pf'], x['ef'] = None, INF
    for i in range(len(X) - 1, -1, -1):
        x = X[i]; y = X[i + 1] if i + 1 < len(X) else None
        if x['postA'] is not None: x['pb'], x['eb'] = x['postA'], 1
        elif y and y['ym'] == ymadd(x['ym'], 1) and y['qb'] is not None: x['pb'], x['eb'] = y['qb'], y['eq']
        else: x['pb'], x['eb'] = None, INF
        if x['preA'] is not None: x['qb'], x['eq'] = x['preA'], 1
        elif x['pb'] is not None: x['qb'], x['eq'] = (x['A'] * x['N'] - x['pb'] * x['b']) / x['a'], x['N'] / x['a'] + x['b'] / x['a'] * x['eb']
        else: x['qb'], x['eq'] = None, INF
    out = []
    for x in X:
        post = x['pf'] if x['ef'] <= x['eb'] else x['pb']
        if post is None:
            break
        out.append((x['d'], post))
    return out


def fedind_check(page, base, fail, errs, ignorable, local):
    """[FEDIND] 연준 금리 결정 지표 (/fed-indicators/) — 카드·차트·선물 경로 확률(따로 계산과 비교)·점도표·SEP·테일러 준칙(따로 계산)·한국 시간(서머타임)
    · 발표 일정 · 공유 상태 · 실시간 선물(배포 = Worker /q · 로컬 = 가짜 시세) · 휴대폰 넘침 · 콘솔 오류 · 자료 신선도(배포)"""
    import datetime as _dt
    from zoneinfo import ZoneInfo as _Z
    errs.clear()
    d = json.load(open(os.path.join(ROOT, 'data', 'fedind.json'), encoding='utf-8')) if local else json.loads(http_text(base + 'data/fedind.json'))
    bump = {}
    if local:   # 실시간 경로: Worker /q 대신 가짜 시세(자료 값 + 0.01 · 첫 달만 −0.02) — 화면이 실시간 값으로 다시 계산하는지
        for i, r in enumerate(d['fut']['rows']):
            bump[r[1]] = round(r[2] + (-0.02 if i == 0 else 0.01), 4)
        def h(route):
            s = urllib.parse.parse_qs(urllib.parse.urlparse(route.request.url).query).get('s', [''])[0]
            if s in bump:
                route.fulfill(status=200, headers={'Access-Control-Allow-Origin': '*', 'Content-Type': 'application/json'}, body=json.dumps({'s': s, 'p': bump[s], 't': int(time.time()), 'ses': 'reg'}))
            else:
                route.fulfill(status=404, headers={'Access-Control-Allow-Origin': '*'}, body='{}')
        page.route(re.compile(r'.*/q\?s=.*'), h)
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(base + 'fed-indicators/', wait_until='load'); page.wait_for_timeout(600)
    o = page.evaluate(FEDIND_JS, bool(local))
    for t in o['R']:
        if not t['ok']:
            fail('fedind', '%s%s' % (t['name'], (' — ' + str(t.get('info'))[:300]) if t.get('info') else ''))
    if 'path' not in o:
        return
    # 실시간 선물
    if not o['live'] or o['rowsLive'] < len(d['fut']['rows']) - 1:
        fail('fedind', '실시간 선물 시세를 받지 못함 (live %s · %d/%d)' % (o['live'], o['rowsLive'], len(d['fut']['rows'])))
    decisions = [m for m in d['meet'] if m.get('note') != '통화정책 전략 회의']
    P = o['path']
    if local and P and abs(P['rows'][0][1] - bump[d['fut']['rows'][0][1]]) > 1e-9:
        fail('fedind', '화면 계산이 실시간(가짜) 시세가 아닌 자료 값을 씀 %s' % P['rows'][:2])
    # 시장 예상 경로 = 따로 계산
    if not P or not P['P']:
        fail('fedind', '시장 예상 경로가 비었음')
    else:
        T = d['tgt'][-1]; mid0 = (T[1] + T[2]) / 2; spread = P['effr'] - mid0
        mine = _fi_path(P['rows'], P['meets'], P['effr'])
        nyd = _dt.datetime.now(_Z('America/New_York'))
        want_m = [m['d'] for m in decisions if m['d'] > nyd.date().isoformat() or (m['d'] == nyd.date().isoformat() and nyd.hour < 14)]
        if P['meets'] != want_m:
            fail('fedind', '경로 계산에 쓴 회의 목록 ≠ 앞으로 금리 결정(미국 동부 14시 전 포함) %s / %s' % (P['meets'][:3], want_m[:3]))
        got = [(x['d'], x['mid']) for x in P['P']]
        exp = [(dd, post - spread) for dd, post in mine if dd in [g[0] for g in got]]
        if len(got) < 6 or [g[0] for g in got] != [e[0] for e in exp] or any(abs(g[1] - e[1]) > 1e-9 for g, e in zip(got, exp)):
            fail('fedind', '시장 예상 경로 ≠ 따로 계산 %s / %s' % (got[:4], exp[:4]))
        for x in P['P']:
            s_ = sum(q[1] for q in x['o'])
            m_ = sum(q[0] * q[1] for q in x['o'])
            if abs(s_ - 1) > 1e-9 or abs(m_ - x['mid']) > 0.0013 or any(abs((q[0] - mid0) / 0.25 - round((q[0] - mid0) / 0.25)) > 1e-9 for q in x['o']):
                fail('fedind', '%s 확률 합·기댓값·범위 단위 이상 %s mid %.4f' % (x['d'], x['o'], x['mid'])); break
        hows = set()
        for sc in o.get('syn', []):
            exp = _fi_path(sc['rows'], sc['meets'], sc['effr'])
            got = [(g[0], g[1]) for g in sc['got']]; hows |= {g[2] for g in sc['got']}
            if [g[0] for g in got] != [e[0] for e in exp] or any(abs(g[1] - e[1]) > 1e-9 for g, e in zip(got, exp)):
                fail('fedind', '경로 계산(합성 예 %s) ≠ 따로 계산 %s / %s' % (sc['meets'][:2], got[:3], exp[:3])); break
        if o.get('syn') and not {'fwd', 'back', 'next'} <= hows:
            fail('fedind', '합성 예가 앞에서·뒤에서·다음 달 고정 풀기를 모두 거치지 않음 %s' % hows)
        if not re.search(r'\d+%', o['pathRows'][0]) or len(o['pathRows']) != len(P['P']):
            fail('fedind', '회의별 확률 표 줄 수·확률 %s' % o['pathRows'][:2])
    # 위 카드: 기준금리 · 다음 FOMC(한국 시간)
    T = d['tgt'][-1]
    if not o['kpis'] or ('%.2f~%.2f%%' % (T[1], T[2])) not in o['kpis'][0]:
        fail('fedind', '기준금리 카드 ≠ 자료 %s / %s' % (o['kpis'][:1], T))
    now = _dt.datetime.now(_dt.timezone.utc)
    nxt = next((m for m in decisions if _dt.datetime(*map(int, m['d'].split('-')), 14, tzinfo=_Z('America/New_York')) > now - _dt.timedelta(hours=1)), None)
    if nxt:
        kt = _dt.datetime(*map(int, nxt['d'].split('-')), 14, tzinfo=_Z('America/New_York')).astimezone(_Z('Asia/Seoul'))
        want = '%d월 %d일(%s) %02d:%02d' % (kt.month, kt.day, '월화수목금토일'[kt.weekday()], kt.hour, kt.minute)
        if len(o['kpis']) < 2 or want not in o['kpis'][1]:
            fail('fedind', '다음 FOMC 한국 시간 ≠ %s (%s)' % (want, o['kpis'][1:2]))
    # 지표 카드 값 = 자료 마지막 값
    cards = {c[0]: c for c in o['cards']}
    if len(cards) != 14:
        fail('fedind', '지표 카드 %d개 (기대 14)' % len(cards))
    for k, fmt in (('pcec', lambda v: '%.1f%%' % v), ('unrate', lambda v: '%.1f%%' % v), ('nfp', lambda v: ('+' if v > 0 else '−' if v < 0 else '') + '%.1f만 명' % abs(v / 10)), ('gdp', lambda v: ('−' if v < 0 else '') + '%.1f%%' % abs(v))):
        v = d['ind'][k]['s'][-1][1]
        if k in cards and cards[k][1].strip() != fmt(v):
            fail('fedind', '%s 카드 값 %r ≠ 자료 %r' % (k, cards[k][1], fmt(v)))
    pv = d['ind']['pcec']['s'][-1][1]
    want_sig = 'fi-sig-hawk' if pv - 2 > 0.5 else 'fi-sig-dove' if pv - 2 < -0.5 else 'fi-sig-neu'
    if 'pcec' in cards and want_sig not in cards['pcec'][2]:
        fail('fedind', '근원 PCE 신호 %s ≠ 기대 %s (값 %.2f)' % (cards['pcec'][2], want_sig, pv))
    # 점도표 · SEP 표
    S = d['sep']
    if o['dots'] != sum(sum(r) for r in S['dots']['n']):
        fail('fedind', '점도표 점 수 %d ≠ 자료 %d' % (o['dots'], sum(sum(r) for r in S['dots']['n'])))
    ff = o['sepCells'][0] if o['sepCells'] else []
    want = ['%.1f' % v if v is not None else '—' for v in S['v']['ff']['md']]
    if ff[1:] != want:
        fail('fedind', 'SEP 표 기준금리 줄 %s ≠ 자료 %s' % (ff, want))
    if len(o['seph']) != min(8, len(d['seph'])) or o['seph'][0][0] != '%d.%d.%d' % tuple(map(int, d['seph'][-1]['d'].split('-'))):
        fail('fedind', '지난 점도표 표 %s' % o['seph'][:1])
    # 테일러 준칙 = 따로 계산 (기본: r* = 장기 기준금리 − 2 · u* = 장기 실업률 · 근원 PCE · 테일러 1993)
    LR = S['cols'].index('LR'); rs = round((S['v']['ff']['md'][LR] - 2) * 100) / 100; us = S['v']['unrate']['md'][LR]
    pi = dict(map(tuple, d['ind']['pcec']['s'])); u = dict(map(tuple, d['ind']['unrate']['s']))
    m_ = max(k for k in pi if k in u)
    for txt, r_, b_ in ((o['trOut'], rs, 1), (o['trOut1'], 1.0, 1), (o['trOutBal'], 1.0, 2)):
        rule = r_ + pi[m_] + 0.5 * (pi[m_] - 2) + b_ * (us - u[m_])
        mm = re.search(r'규칙 금리.*?\n?.*?(−?\d+\.\d\d)%', txt, re.S)
        if not mm or abs(float(mm.group(1).replace('−', '-')) - round(rule, 2)) > 0.0051:
            fail('fedind', '테일러 규칙 금리 %s ≠ 따로 계산 %.2f (r*=%s · ×%d)' % (mm and mm.group(1), rule, r_, b_))
    # 발표 일정: 시간 순 · 다음 FOMC 줄
    if not o['cal'] or not any('FOMC' in c[1] for c in o['cal']):
        fail('fedind', '발표 일정에 FOMC 없음 %s' % o['cal'][:3])
    # 휴대폰
    for w in (360, 390):
        page.set_viewport_size({'width': w, 'height': 800}); page.wait_for_timeout(300)
        r = page.evaluate("() => [document.documentElement.scrollWidth, innerWidth, getComputedStyle(document.querySelector('#fi-cal tr')).display, getComputedStyle(document.querySelector('#fi-path-t tr')).display]")
        if r[0] > r[1] + 1:
            fail('fedind', '휴대폰(%d)에서 가로 넘침 %s' % (w, r))
        if r[2] != 'grid' or r[3] != 'grid':
            fail('fedind', '휴대폰(%d) 발표 일정·확률 표가 카드 줄이 아님 %s' % (w, r))
    page.set_viewport_size({'width': 1440, 'height': 900})
    for t in [t for t, u_ in errs if not ignorable(t, u_)][:3]:
        fail('fedind', '콘솔 오류: ' + t[:200])
    if local:
        page.unroute(re.compile(r'.*/q\?s=.*'))
    else:   # 자료 신선도: 하루 한 번은 반드시 다시 씀(선물 6시간 규칙) → 36시간 넘으면 갱신 멈춤
        age = (now - _dt.datetime.fromisoformat(d['updated'].replace('Z', '+00:00'))).total_seconds() / 3600
        if age > 36:
            fail('fedind', '연준 지표 자료가 %.0f시간 동안 갱신되지 않음 (update-fedind 워크플로 확인)' % age)


CRASH_JS = """async () => {
  const W = ms => new Promise(r => setTimeout(r, ms));
  for (let i = 0; i < 150 && !(window.CRdebug && CRdebug.S.d && CRdebug.S.px[CRdebug.S.k]); i++) await W(100);
  const S = window.CRdebug && CRdebug.S;
  if (!S || !S.d) return { err: '자료를 불러오지 못함' };
  for (let i = 0; i < 120 && !S.liveAt; i++) await W(100);
  const txt = el => el ? el.innerText.replace(/\\s+/g, ' ').trim() : null;
  const o = { liveAt: S.liveAt, live: Object.keys(S.live), kpi: {}, cnt: [], idx: {}, xev: [], tags: [] };
  document.querySelectorAll('.cr-kpi').forEach(b => { o.kpi[b.getAttribute('data-k')] = { v: txt(b.querySelector('.cr-kpi-v')), chip: txt(b.querySelector('.cr-chip')), on: b.classList.contains('on') }; });
  document.querySelectorAll('#cr-cnt [data-ck]').forEach(b => o.cnt.push([b.getAttribute('data-ck'), b.getAttribute('data-cb'), b.textContent.trim()]));
  const canvasInk = () => { const c = document.getElementById('cr-chart'), g = c.getContext('2d'), d = g.getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 64) if (d[i] > 0) n++; return n; };
  for (const k of S.d.order) {
    document.querySelector('#cr-idx [data-k="' + k + '"]').click();
    for (let i = 0; i < 150 && !S.px[k]; i++) await W(100);
    await W(150);
    const rows = [...document.querySelectorAll('#cr-list tr.cr-row')].map(r => ({ n: +r.getAttribute('data-n'), ev: txt(r.children[1].querySelector('b')), d: r.children[2].firstChild.textContent.trim(),
      mdd: txt(r.children[3]), dur: txt(r.children[4]), rec: txt(r.children[5]), peh: txt(r.children[6]), pet: txt(r.children[7]) }));
    const x = { rows, ink: canvasInk(), geo: !!S.geo, sum: txt(document.getElementById('cr-sum')), corrN: document.querySelectorAll('#cr-corr tr').length, src: txt(document.getElementById('cr-src')) };
    // 가장 세부 구간이 많은 폭락 열기 → 사유·세부 구간·참고 자료
    const many = S.d.idx[k].cr.reduce((a, c) => (c.legs ? c.legs.length : 0) > (a && a.legs ? a.legs.length : 0) ? c : a, S.d.idx[k].cr[0]);
    const row = document.querySelector('#cr-list tr.cr-row[data-n="' + many.n + '"]'); row.click(); await W(120);
    const det = document.querySelector('#cr-list tr.cr-det');
    x.det = { n: many.n, why: det && det.querySelector('.cr-why') ? det.querySelector('.cr-why').textContent : null, auto: !!(det && det.querySelector('.cr-auto')),
              legs: det ? det.querySelectorAll('.cr-legs tr').length : -1, links: det ? det.querySelectorAll('.cr-links a').length : -1, facts: det ? txt(det.querySelector('.cr-facts')) : null };
    det.querySelector('[data-zoom]').click(); await W(150);
    x.win = S.win ? S.win.slice() : null; x.unzoom = !document.getElementById('cr-unzoom').hidden; x.inkZoom = canvasInk();
    // 차트 손가락 값(확대한 화면 — 한 칸이 하루보다 짧게): 그 폭락의 저점 날 위치
    if (S.geo) {
      const cv = document.getElementById('cr-chart'), rc = cv.getBoundingClientRect(), day = Math.round(Date.parse(many.t[0]) / 864e5);
      cv.dispatchEvent(new MouseEvent('mousemove', { clientX: rc.left + S.geo.X(day), clientY: rc.top + S.geo.T + 30, bubbles: true }));
      await W(50);
      x.tip = txt(document.getElementById('cr-tip')); x.tipDay = many.t[0]; x.dpp = (S.geo.t1 - S.geo.t0) / (S.geo.W - S.geo.L - S.geo.R);
    }
    document.getElementById('cr-unzoom').click(); await W(80);
    x.winAfter = S.win;
    o.idx[k] = x;
  }
  // 구간 거르기·정렬 (다우)
  document.querySelector('#cr-idx [data-k="dji"]').click(); await W(300);
  document.querySelector('#cr-bk [data-b="c40"]').click(); await W(80);
  o.c40 = [...document.querySelectorAll('#cr-list tr.cr-row')].map(r => +r.getAttribute('data-n'));
  document.querySelector('#cr-bk [data-b="all"]').click(); await W(50);
  const sel = document.getElementById('cr-sort'); sel.value = 'mdd'; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(80);
  o.byMdd = [...document.querySelectorAll('#cr-list tr.cr-row')].map(r => +r.getAttribute('data-n'));
  sel.value = 'rec'; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(80);
  o.byRec = [...document.querySelectorAll('#cr-list tr.cr-row')].map(r => +r.getAttribute('data-n'));
  sel.value = 'time'; sel.dispatchEvent(new Event('change', { bubbles: true })); await W(50);
  // 횟수 표 숫자 → 그 지수·구간
  document.querySelector('#cr-cnt [data-ck="spx"][data-cb="c50"]').click(); await W(300);
  o.cntClick = { k: S.k, b: S.b, rows: [...document.querySelectorAll('#cr-list tr.cr-row')].map(r => +r.getAttribute('data-n')) };
  // 같은 사건 표 · 원인별
  document.querySelectorAll('#cr-x tbody tr').forEach(tr => o.xev.push([...tr.children].map(td => txt(td))));
  const xc = document.querySelector('#cr-x [data-xk="ixic"]');
  if (xc) { const xk = xc.getAttribute('data-xk'), xn = +xc.getAttribute('data-xn'); xc.click(); await W(300); o.xClick = [xk, xn, S.k, S.open]; }
  document.querySelectorAll('#cr-tags .cr-tg').forEach(t => o.tags.push(txt(t.querySelector('.cr-tg-h'))));
  // 공유 상태
  const X = window.dcStateX && window.dcStateX['market-crashes'];
  X.set({ k: 'sox', r: '10', so: 'new', b: 'c30', lg: 0, o: 4 }); await W(300);
  o.st = X.get(); o.stRows = [...document.querySelectorAll('#cr-list tr.cr-row')].map(r => +r.getAttribute('data-n')); o.stLog = document.getElementById('cr-log').checked; o.stDet = !!document.querySelector('#cr-list tr.cr-det');
  X.set({ k: 'zzz', r: '7', so: 'x', b: 'c99', lg: 1, o: -2 }); await W(200);
  o.st2 = X.get();
  X.set(X.def); await W(200);
  return o;
}"""


def crash_check(page, base, fail, errs, ignorable, local):
    """[CRASH] 미국과 한국 증시의 대폭락 (/market-crashes/) — 카드(지금 낙폭 · 실시간: 로컬 가짜 시세 / 배포 Worker /qs) · 횟수 표 = 자료 · 지수마다 목록 줄 = 자료(날짜·낙폭·기간·회복·PER 칸)
    · 차트 그림·손가락 값 = 일별 파일 · 사유·세부 구간·참고 자료 · 확대/전체 · 구간 거르기·정렬 · 같은 사건 표 · 원인별 횟수 · 공유 상태 · 휴대폰(360·390) 넘침·카드 줄 · 콘솔 · 배포 신선도"""
    import datetime as _dt
    errs.clear()
    rd = (lambda p: json.load(open(os.path.join(ROOT, 'data', p), encoding='utf-8'))) if local else (lambda p: json.loads(http_text(base + 'data/' + p)))
    d = rd('crash.json')
    O = d['order']
    px = {}
    for k in O:
        o = rd('crash/%s.json' % k)
        cur, rows = _dt.date.fromisoformat(o['s']), []
        for i, (g, v) in enumerate(zip(o['d'], o['v'])):
            cur = cur + _dt.timedelta(days=g) if i else cur
            rows.append((cur.isoformat(), v))
        px[k] = rows
    from decimal import Decimal as _D, ROUND_HALF_UP as _HU
    def pc(v, nd=1):   # 화면 pct(): JS toFixed(가운데면 절댓값이 큰 쪽) — 파이썬 반올림(짝수 쪽)과 다름
        if v is None:
            return '—'
        s = str(abs(_D(v)).quantize(_D(1).scaleb(-nd), rounding=_HU))
        return ('−' if v < 0 and float(s) != 0 else '+' if v > 0 and float(s) != 0 else '') + s + '%'
    def dur(n):
        if n < 60:
            return f'{n}일'
        m = int(n / 30.4375 + 0.5); y, mm = divmod(m, 12)
        return ((f'{y}년' if y else '') + (' ' if y and mm else '') + (f'{mm}개월' if mm else ''))
    SYM = {'kospi': '^KS11', 'spx': '^GSPC', 'ixic': '^IXIC', 'sox': '^SOX', 'dji': '^DJI'}
    fake = {}
    if local:   # 가짜 실시간: 코스피 = 다음 날 · 자료 마지막 × 0.9 / S&P 500 = 자료와 같은 날(쓰지 않아야) / 나스닥 = 없음 / 반도체 = 최고가 위 / 다우 = 다음 날 × 0.95
        nx = lambda s: (_dt.date.fromisoformat(s) + _dt.timedelta(days=1)).isoformat()
        I = d['idx']
        fake = {'^KS11': {'rp': round(I['kospi']['last'][1] * 0.9, 2), 'd': nx(I['kospi']['last'][0])}, '^GSPC': {'rp': round(I['spx']['last'][1] * 1.3, 2), 'd': I['spx']['last'][0]},
                '^IXIC': None, '^SOX': {'rp': round(I['sox']['now']['ath'][1] * 1.01, 2), 'd': nx(I['sox']['last'][0])}, '^DJI': {'rp': round(I['dji']['last'][1] * 0.95, 2), 'd': nx(I['dji']['last'][0])}}
        def h(route):
            route.fulfill(status=200, headers={'Access-Control-Allow-Origin': '*', 'Content-Type': 'application/json'}, body=json.dumps({'at': int(time.time()), 'q': fake}))
        page.route(re.compile(r'.*/qs\?s=.*'), h)
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(base + 'market-crashes/', wait_until='load'); page.wait_for_timeout(500)
    o = page.evaluate(CRASH_JS)
    if o.get('err'):
        fail('crash', o['err']); return
    I = d['idx']
    # 실시간
    if not o['liveAt'] or len(o['live']) < (4 if local else 4):
        fail('crash', '실시간 지금 값(Worker /qs)을 받지 못함 %s' % o['live'])
    for k in O:
        v = I[k]; ath = v['now']['ath'][1]
        q = fake.get(SYM[k]) if local else None
        if local:
            use = q and q['d'] > v['last'][0]
            val = q['rp'] if use else v['last'][1]
            want = 0.0 if val >= ath else (val / ath - 1) * 100
        else:
            want = None
        got = o['kpi'].get(k, {}).get('v') or ''
        if want is not None and not got.startswith(pc(want)):
            fail('crash', '%s 카드 지금 낙폭 %s ≠ %s (실시간 %s)' % (v['name'], got, pc(want), q))
        last = v['cr'][-1]
        chip = o['kpi'][k]['chip'] or ''
        if last.get('on') and last.get('dn') and not chip.startswith('폭락 진행 중'):
            fail('crash', '%s 진행 중 폭락인데 카드 표시 %s' % (v['name'], chip))
        if not last.get('on') and chip.startswith('폭락'):
            fail('crash', '%s 진행 중 폭락이 없는데 카드 표시 %s' % (v['name'], chip))
    if local and not o['kpi']['sox']['chip'].startswith(('폭락 진행 중', '고점 회복 중', '최고가 근처')):
        fail('crash', '반도체 카드(가짜 실시간 = 최고가 위) 표시 %s' % o['kpi']['sox'])
    # 횟수 표
    want = [[k, b, str(I[k]['cnt'][b])] for k in O for b in ('c10', 'c20', 'c30', 'c40', 'c50')]
    if o['cnt'] != want:
        fail('crash', '횟수 표 ≠ 자료 %s / %s' % (o['cnt'][:6], want[:6]))
    # 지수마다 목록
    for k in O:
        v, x = I[k], o['idx'][k]
        P = dict(px[k])
        if [r['n'] for r in x['rows']] != [c['n'] for c in v['cr']]:
            fail('crash', '%s 목록 줄 ≠ 자료 %s' % (v['name'], [r['n'] for r in x['rows']])); continue
        for r, c in zip(x['rows'], v['cr']):
            nm = (d['ev'].get(c.get('ev')) or {}).get('name') or '사유 정리 전 (자동 감지)'
            exp_d = c['h'][0].replace('-', '.') + ' → ' + c['t'][0].replace('-', '.')
            if not r['ev'].endswith(nm) or r['d'] != exp_d or r['mdd'] != pc(c['mdd']) or r['dur'] != dur(c['dd']):
                fail('crash', '%s #%d 줄 ≠ 자료 %s / %s %s %s %s' % (v['name'], c['n'], r, nm, exp_d, pc(c['mdd']), dur(c['dd']))); break
            if c.get('rec'):
                if not r['rec'].startswith(c['rec'].replace('-', '.')) or ('고점부터 ' + dur(c['rt'])) not in r['rec']:
                    fail('crash', '%s #%d 고점 회복 칸 %s' % (v['name'], c['n'], r['rec'])); break
            elif not r['rec'].startswith('아직'):
                fail('crash', '%s #%d 진행 중 회복 칸 %s' % (v['name'], c['n'], r['rec'])); break
            for w, cell in (('h', r['peh']), ('t', r['pet'])):
                p = (c.get('pe') or {}).get(w)
                if not p:
                    exp = '자료 없음'
                else:
                    exp = ''
                    if p.get('t') is not None or p.get('f') is not None:
                        exp = ('%.1f' % p['t'] if p.get('t') is not None else '—') + ' · ' + ('%.1f' % p['f'] if p.get('f') is not None else '—')
                        if p.get('f') is not None and p.get('ft'):
                            exp += ' 선행 ' + {'r': '실제', 'm': '실제+예상', 'c': '당시 예상'}[p['ft']]
                    else:
                        exp = '자료 없음'
                    if p.get('ref'):
                        exp += ' S&P 500 참고 %.1f' % p['ref']['t'] + (' · %.1f' % p['ref']['f'] if p['ref'].get('f') is not None else '')
                if (cell or '').replace(' ', '') != exp.replace(' ', ''):
                    fail('crash', '%s #%d %s PER 칸 %s ≠ %s' % (v['name'], c['n'], '고점' if w == 'h' else '저점', cell, exp)); break
        if not x['geo'] or x['ink'] < 300:
            fail('crash', '%s 차트가 그려지지 않음 (ink %s)' % (v['name'], x['ink']))
        if x['corrN'] != max(1, len(v['corr'])):
            fail('crash', '%s 조정 목록 줄 %d ≠ %d' % (v['name'], x['corrN'], len(v['corr'])))
        if v['src'] not in (x['src'] or '') and v['src'].replace('&', '&') not in (x['src'] or ''):
            fail('crash', '%s 자료 출처 글 %s' % (v['name'], (x['src'] or '')[:80]))
        # 손가락 값 = 일별 종가
        if x.get('tip') is not None:   # 손가락 값 = 그 날짜의 일별 종가 · 날짜는 가리킨 곳에서 한 칸(화면 1px = dpp 일) 안
            mm = re.match(r'^(\d{4})\.(\d{2})\.(\d{2}) ', x['tip'])
            td_ = '%s-%s-%s' % mm.groups() if mm else None
            far = abs((_dt.date.fromisoformat(td_) - _dt.date.fromisoformat(x['tipDay'])).days) if td_ else 1e9
            if not td_ or td_ not in P or ('{:,.2f}'.format(P[td_])) not in x['tip'] or far > x['dpp'] + 2:
                fail('crash', '%s 차트 손가락 값 %s · 가리킨 날 %s (1px = %.1f일)' % (v['name'], x['tip'][:80], x['tipDay'], x.get('dpp') or 0))
            elif ('최고가 대비 ' + pc((P[td_] / max(r_[1] for r_ in px[k] if r_[0] <= td_) - 1) * 100)) not in x['tip']:   # 아래 칸 낙폭 = 그날까지 최고 종가 대비
                fail('crash', '%s 차트 손가락 낙폭 %s ≠ 그날까지 최고가 대비' % (v['name'], x['tip'][:80]))
        else:
            fail('crash', '%s 차트 손가락 값이 나오지 않음' % v['name'])
        # 사유·세부 구간·참고 자료
        c = v['cr'][x['det']['n'] - 1]; e = d['ev'].get(c.get('ev'))
        if e and x['det']['why'] != e['why']:
            fail('crash', '%s #%d 사유 글 ≠ 자료' % (v['name'], c['n']))
        if not e and not x['det']['auto']:
            fail('crash', '%s #%d 사유 없는 폭락 안내 없음' % (v['name'], c['n']))
        if x['det']['legs'] != len(c.get('legs') or []) or (e and x['det']['links'] != len(e['src'])):
            fail('crash', '%s #%d 세부 구간 %d/%d · 참고 자료 %d' % (v['name'], c['n'], x['det']['legs'], len(c.get('legs') or []), x['det']['links']))
        if pc(c['mdd'], 2) not in (x['det']['facts'] or '') or ('{:,.2f}'.format(c['t'][1])) not in (x['det']['facts'] or ''):
            fail('crash', '%s #%d 상세 숫자 %s' % (v['name'], c['n'], (x['det']['facts'] or '')[:120]))
        # 확대
        a = _dt.date.fromisoformat(c['h'][0]).toordinal() - 719163
        cc = (_dt.date.fromisoformat(c['rec']).toordinal() - 719163) if c.get('rec') else (_dt.date.fromisoformat(px[k][-1][0]).toordinal() - 719163)
        m = max(30, _math.floor((cc - a) * 0.15 + 0.5))   # 화면: Math.max(30, Math.round((c − a) × 0.15))
        if not x['win'] or abs(x['win'][0] - (a - m)) > 1 or abs(x['win'][1] - (cc + m)) > 1 or not x['unzoom'] or x['winAfter'] or x['inkZoom'] < 300:
            fail('crash', '%s #%d 차트에서 보기(확대) %s / %s · 전체 보기 %s' % (v['name'], c['n'], x['win'], [a - m, cc + m], x['winAfter']))
    # 구간 거르기·정렬
    dj = I['dji']['cr']
    if o['c40'] != [c['n'] for c in dj if c['b'] == 'c40']:
        fail('crash', '다우 −40~−50%% 거르기 %s' % o['c40'])
    if o['byMdd'] != [c['n'] for c in sorted(dj, key=lambda c: c['mdd'])]:
        fail('crash', '다우 낙폭 순 정렬 %s' % o['byMdd'][:6])
    if o['byRec'] != [c['n'] for c in sorted(dj, key=lambda c: -(1e9 if c.get('on') else c['rt']))]:
        fail('crash', '다우 회복 오래 걸린 순 %s' % o['byRec'][:6])
    if o['cntClick'] != {'k': 'spx', 'b': 'c50', 'rows': [c['n'] for c in I['spx']['cr'] if c['b'] == 'c50']}:
        fail('crash', '횟수 표 숫자 누르기 → 그 지수·구간 %s' % o['cntClick'])
    # 같은 사건 표
    if len(o['xev']) != len(d['xev']):
        fail('crash', '같은 사건 표 줄 %d ≠ %d' % (len(o['xev']), len(d['xev'])))
    else:
        for row, r in zip(o['xev'], d['xev']):
            want = [pc(r['v'][k]['mdd']) if k in r['v'] else '—' for k in O]
            if row[1:] != want:
                fail('crash', '같은 사건 %s 칸 %s ≠ %s' % (r['ev'], row[1:], want)); break
    if o.get('xClick') and (o['xClick'][2] != o['xClick'][0] or o['xClick'][3] != o['xClick'][1]):
        fail('crash', '같은 사건 칸 누르기 → 그 지수 폭락 열기 %s' % o.get('xClick'))
    # 원인별 횟수
    T = {}
    for k in O:
        for c in I[k]['cr']:
            for t in ((d['ev'].get(c.get('ev')) or {}).get('tag') or ['사유 정리 전']):
                T.setdefault(t, []).append(c['mdd'])
    got = {}
    for t in o['tags']:
        mm = re.match(r'^(.+?) (\d+)번 · 평균 (\S+)$', t or '')
        if mm:
            got[mm.group(1)] = (int(mm.group(2)), mm.group(3))
    want = {t: (len(v_), pc(sum(v_) / len(v_))) for t, v_ in T.items()}
    if got != want:
        fail('crash', '원인별 횟수 ≠ 자료 %s / %s' % (sorted(got.items())[:3], sorted(want.items())[:3]))
    # 공유 상태
    if o['st'] != {'k': 'sox', 'r': '10', 'so': 'new', 'b': 'c30', 'lg': 0, 'o': 4} or o['stRows'] != [c['n'] for c in sorted(I['sox']['cr'], key=lambda c: -c['n']) if c['b'] == 'c30'] or o['stLog'] or not o['stDet']:
        fail('crash', '공유 상태 되살리기 %s rows %s log %s det %s' % (o['st'], o['stRows'], o['stLog'], o['stDet']))
    if o['st2'] != {'k': 'kospi', 'r': 'all', 'so': 'time', 'b': 'all', 'lg': 1, 'o': 0}:
        fail('crash', '공유 상태 잘못된 값 바로잡기 %s' % o['st2'])
    # 휴대폰
    for w in (360, 390):
        page.set_viewport_size({'width': w, 'height': 800}); page.wait_for_timeout(350)
        r = page.evaluate("""() => { const tr = document.querySelector('#cr-cnt tbody tr'), lr = document.querySelector('#cr-list tr.cr-row');
          return [document.documentElement.scrollWidth, innerWidth, tr && getComputedStyle(tr).display, lr && getComputedStyle(lr).display,
                  Math.max(...[...document.querySelectorAll('#page-crash .cr-tbl')].map(t => t.getBoundingClientRect().width - t.closest('.cr-tbl-wrap').getBoundingClientRect().width))]; }""")
        if r[0] > r[1] + 1:
            fail('crash', '휴대폰(%d) 가로 넘침 %s' % (w, r))
        if r[2] != 'grid' or r[3] != 'grid' or r[4] > 1:
            fail('crash', '휴대폰(%d) 표가 카드 줄이 아니거나 칸 밖으로 넘침 %s' % (w, r))
    page.set_viewport_size({'width': 1440, 'height': 900})
    for t in [t for t, u_ in errs if not ignorable(t, u_)][:3]:
        fail('crash', '콘솔 오류: ' + t[:200])
    if local:
        page.unroute(re.compile(r'.*/qs\?s=.*'))
    else:   # 자료 신선도: 원본 마지막 종가가 열흘 넘게 오래되면 갱신 멈춤
        today = _dt.date.today()
        for k in O:
            lag = (today - _dt.date.fromisoformat(I[k]['last'][0])).days
            if lag > 10:
                fail('crash', '%s 마지막 종가 %s — %d일 동안 갱신되지 않음 (update-crash 워크플로 확인)' % (I[k]['name'], I[k]['last'][0], lag))

LD_JS = """async () => {
  const W = ms => new Promise(r => setTimeout(r, ms));
  for (let i = 0; i < 200 && !(window.LDdebug && LDdebug.S.d && LDdebug.S.res); i++) await W(100);
  const D = window.LDdebug; if (!D || !D.S.res) return { err: '자료를 불러오지 못했거나 계산하지 못함' };
  const S = D.S, txt = el => el ? el.innerText.replace(/\\s+/g, ' ').trim() : null, val = id => document.getElementById(id).value;
  const snap = () => { const R = S.res; return { p: S.p, N: R.N, T: Array.from(R.T), r0: Array.from(R.r0), px: R.s0.px[R.N], nav: R.s0.nav[R.N], und: R.s0.und[R.N], utr: R.s0.utr[R.N], dead0: R.s0.dead,
    fin: Array.from(R.fin), mean: R.mean, dec: R.dec, o: R.o, M: R.M, det: R.det, loss: R.loss, b3: R.below3, bU: R.belowU, dead: R.dead, mode: S.mode,
    kpi: [...document.querySelectorAll('#ld-kpis .ld-kpi')].map(k => [txt(k.querySelector('.ld-kpi-n')), txt(k.querySelector('.ld-kpi-v')), txt(k.querySelector('.ld-kpi-s'))]),
    dect: [...document.querySelectorAll('#ld-dec .ld-dr')].map(r => [txt(r.children[0]), txt(r.children[2])]), stats: [...document.querySelectorAll('#ld-stats .ld-stat')].map(s => [txt(s.querySelector('span')), txt(s.querySelector('b'))]),
    segsum: txt(document.getElementById('ld-segsum')) }; };
  const ink = id => { const c = document.getElementById(id), g = c.getContext('2d'), d = g.getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 64) if (d[i] > 0) n++; return n; };
  const o = { def: snap(), fields: {} };
  ['L', 'er', 'rf', 's', 'q', 'yU', 'uer', 'dist', 'p0u', 'p0l', 'seed'].forEach(k => o.fields[k] = val('ld-' + k));
  o.pre = [...document.querySelectorAll('#ld-pre [data-pre]')].map(b => [b.getAttribute('data-pre'), b.textContent.trim(), b.classList.contains('on')]);
  o.pick = txt(document.getElementById('ld-pick')); o.ink = ink('ld-chart'); o.inkH = ink('ld-hist');
  o.cost = [...document.querySelectorAll('#ld-cost tr')].map(r => [...r.children].map(td => txt(td)));
  o.form = txt(document.getElementById('ld-form'));
  { const cv = document.getElementById('ld-chart'), rc = cv.getBoundingClientRect(), G = S.geo, R = S.res, i = 100;
    cv.dispatchEvent(new MouseEvent('mousemove', { clientX: rc.left + G.X(R.T[i]) + 0.3, clientY: rc.top + 60, bubbles: true })); await W(60);
    o.tip = { i: S.hi, t: txt(document.getElementById('ld-tip')), lev: R.s0.px[i], und: R.s0.und[i], r: R.r0[i - 1], p0l: +val('ld-p0l'), p0u: +val('ld-p0u') };
    cv.dispatchEvent(new MouseEvent('mouseleave', { bubbles: true })); await W(30); }
  for (let k = 0; k < 150 && !S.heat; k++) await W(100);
  o.heat = { n: document.querySelectorAll('#ld-heat td[data-hr]').length, cell: S.heat && S.heat['-20:40'], cell0: S.heat && S.heat['10:0'], txt: txt(document.querySelector('#ld-heat td[data-hr="-20"][data-hv="40"]')) };
  document.querySelector('#ld-heat td[data-hr="-20"][data-hv="40"]').click(); await W(100);
  o.heatPick = { seg: JSON.parse(JSON.stringify(S.seg)), pre: S.pre };
  document.querySelector('#ld-pre [data-pre="alt"]').click(); await W(300);
  o.alt = snap();
  const X = window.dcStateX['leveraged-etf-decay'];
  const runSt = async st => { const c = S.calc; X.set(st); for (let k = 0; k < 100 && S.calc === c; k++) await W(50); await W(50); return snap(); };
  o.sc1 = await runSt({ p: 'tqqq', seg: [{ k: 'v', n: 6, u: 'm', R: 25, vol: 18 }, { k: 'v', n: 40, u: 'd', R: -20, vol: 35 }], dk: 't', ex: 0, M: 100, sd: 7, m: 'tr', ovc: { rf: 5, L: 3 }, ov: { tqqq: { er: 1, s: 0.5, q: 0.4, yU: 0.6, uer: 0.2 } } });
  o.sc1f = {}; ['L', 'er', 'rf', 's', 'q', 'yU', 'uer', 'dist'].forEach(k => o.sc1f[k] = val('ld-' + k));
  o.sc1mod = [...document.querySelectorAll('#ld-vars .ld-v.ld-mod')].length;
  o.sc2 = await runSt({ p: 'soxl', seg: [{ k: 'a', n: 30, u: 'd', up: 3, dn: 2.5 }, { k: 'v', n: 1, u: 'y', R: 10, vol: 50 }], dk: 'n', ex: 1, M: 100, sd: 3, m: 'px' });
  o.sc2pick = document.querySelector('#ld-pick .on') && document.querySelector('#ld-pick .on').getAttribute('data-p'); o.sc2und = txt(document.getElementById('ld-und-n')); o.sc2ct = txt(document.getElementById('ld-ct'));
  o.sc3 = await runSt({ p: 'tqqq', seg: [{ k: 'a', n: 10, u: 'd', up: 40, dn: 40 }], m: 'px', M: 100 });
  o.sc3note = txt(document.getElementById('ld-cnote'));
  o.sc4 = await runSt({ p: 'tqqq', seg: [{ k: 'v', n: 2, u: 'y', R: 50, vol: 20 }], dk: 'e', ex: 1, M: 300, sd: 11, m: 'px', ovc: { L: 2 } });
  X.set({ p: 'zzz', seg: [{ k: 'v', n: 0, u: 'y', R: 10, vol: 20 }], dk: 'q', M: 7, ex: 5, sd: -1, m: 'x', vw: 'x', hp: 9, hr: 'x', ovc: { L: 99, rf: -1 }, ov: { tqqq: { er: 'a', q: 9 } } }); await W(400);
  o.bad = X.get();
  X.set({ p: 'tqqq', seg: [{ k: 'v', n: 30, u: 'y', R: 10, vol: 20 }, { k: 'v', n: 1, u: 'y', R: 10, vol: 20 }] }); await W(200);
  o.tooLong = X.get().seg;
  X.set(X.def); await W(300);
  // 입력 칸: 기준금리 바꾸면 다시 계산 · 범위 밖은 무시
  const rf = document.getElementById('ld-rf'), c0 = S.calc; rf.value = '6'; rf.dispatchEvent(new Event('input', { bubbles: true })); await W(400);
  o.rfIn = { calc: S.calc > c0, rf: S.res.o.rf, mod: rf.closest('.ld-v').classList.contains('ld-mod'), borrow: txt(document.getElementById('ld-borrow')) };
  rf.value = '99'; rf.dispatchEvent(new Event('input', { bubbles: true })); await W(400); o.rfBad = S.res.o.rf;
  document.getElementById('ld-def').click(); await W(400); o.rfDef = S.res.o.rf;
  const n0 = document.querySelectorAll('#ld-segs .ld-seg').length; document.getElementById('ld-add').click(); await W(300);
  o.add = [n0, document.querySelectorAll('#ld-segs .ld-seg').length, S.res.N];
  X.set(X.def); await W(300);
  D.loadEc(); for (let k = 0; k < 400 && !(S.ec && S.H.res && !S.H.res.err); k++) await W(100);
  const H = () => { const x = S.H.res; if (!x || x.err) return { err: x && x.err }; const n = x.rows.length; return { n, t0: x.t[0], t1: x.t[n], act: x.act[n], mod: x.mod[n], utr: x.utr[n], sched: x.sched,
    stat: [...document.querySelectorAll('#ld-hstat .ld-stat')].map(s => [txt(s.querySelector('span')), txt(s.querySelector('b'))]) }; };
  o.h1 = H(); o.hink = ink('ld-hcv');
  for (const r of ['all', 'y2022']) { document.querySelector('#ld-hrng [data-hr0="' + r + '"]').click(); await W(250); o['h_' + r] = H(); }
  X.set(Object.assign({}, X.def, { p: 'soxl', hr: 'all' })); for (let k = 0; k < 50 && !(S.H.res && S.H.res.rows && S.p === 'soxl'); k++) await W(100); await W(200);
  o.h_soxl = H();
  X.set(Object.assign({}, X.def, { hr: 'c', hf: '2020-02-14', ht: '2020-06-30' })); await W(400); o.h_c = H();
  o.yt = document.querySelectorAll('#ld-yt tbody tr').length; o.ynote = document.getElementById('ld-ynote').textContent;
  X.set(X.def); await W(300);
  return o;
}"""


def levdecay_check(page, base, fail, errs, ignorable, local):
    """[LEVDECAY] 레버리지 ETF 변동성 잠식 (/leveraged-etf-decay/) — 기본값 = 자료 · 화면 엔진 = 파이썬 기준 계산(tests/levdecay_test.py ref_*)
    (경로·거래일 달력·하루 계산·몬테카를로 중앙값·분해·수익률 × 변동성 표 · 시나리오 넷(두꺼운 꼬리·평균만 맞춤·총수익 · SOXL 번갈아+변동성 · 하루 −40% 로 0 · 2배)
    · 실제 과거(1년·상장 이후·2022·SOXL·직접 기간) = 실제 일봉으로 따로 계산 · 카드·분해·통계 글자 · 손가락 값 · 입력 칸 · 공유 상태 · 휴대폰 넘침 · 콘솔 · 배포 신선도"""
    import datetime as _dt
    from decimal import Decimal as _D, ROUND_HALF_UP as _HU
    sys.path.insert(0, os.path.join(ROOT, 'tests'))
    import levdecay_test as LT
    U = LT.U
    errs.clear()
    rd = (lambda p: json.load(open(os.path.join(ROOT, 'data', p), encoding='utf-8'))) if local else (lambda p: json.loads(http_text(base + 'data/' + p)))
    d = rd('levdecay.json')

    def fx(v, n=1):   # JS toFixed(n): 정확한 이진 값 기준 · 가운데면 절댓값이 큰 쪽
        return str(abs(_D(v)).quantize(_D(1).scaleb(-n), rounding=_HU))

    def pct(v, n=1):
        s = fx(v, n)
        return ('−' if v < 0 and float(s) != 0 else '+' if v > 0 and float(s) != 0 else '') + s + '%'

    def pp(v, n=1):
        return pct(v, n)[:-1] + '%p'

    def qn(p):
        q = p['shape']['q']; m = sum(q) / len(q); v = (sum((x - m) ** 2 for x in q) / len(q)) ** 0.5
        return [(x - m) / v for x in q]

    def r1(v):
        return _math.floor(v * 10 + 0.5) / 10

    def prm(p, ov=None, ovc=None):
        o = {'L': p['L'], 'er': p['er'], 'rf': d['rate']['last'][1], 's': p['fit']['s'], 'q': p['fit']['q'], 'yU': p['yld']['und'], 'uer': p['uer'][-1][1], 'dist': p['yld']['lev']}
        o.update(ov or {}); o.update(ovc or {})
        return o

    STEPS = [('decay', {'div': 0, 'er': 0, 'rf': 0, 's': 0, 'q': 0, 'dist': 0}), ('div', {'er': 0, 'rf': 0, 's': 0, 'q': 0, 'dist': 0}), ('rf', {'er': 0, 's': 0, 'q': 0, 'dist': 0}),
             ('s', {'er': 0, 'q': 0, 'dist': 0}), ('er', {'q': 0, 'dist': 0}), ('q', {'dist': 0}), ('dist', {})]

    def ref(p, seg, dk='e', ex=1, M=300, seed=1, mode='px', o=None):
        o = o or prm(p)
        N = sum(LT.ref_days(s) for s in seg)
        T = LT.ref_cal(U.dnum(p['last']['d']), N)
        Q = qn(p)
        sim = lambda r, f=None: LT.ref_sim(T, r, o['L'], o['er'], o['uer'], o['s'], o['q'], o['rf'], yU=o['yU'], dist=o['dist'], f=f)
        fins, r0, x0 = [], None, None
        for m in range(M):
            r = LT.ref_path(seg, LT.ref_rng(seed, m), dk, Q, ex)
            x = sim(r)
            fins.append((x['px'] if mode == 'px' else x['nav'])[-1] - 1)
            if m == 0:
                r0, x0 = r, x
        fins.sort()
        Uu = 1.0
        for v in r0:
            Uu *= 1 + v
        prev, dec = o['L'] * (Uu - 1), []
        for k, f in STEPS:
            if k == 'dist' and mode != 'px':
                continue
            v = sim(r0, f)['px'][-1] - 1
            dec.append((k, v - prev)); prev = v
        med = fins[(M - 1) // 2] if M % 2 else (fins[M // 2 - 1] + fins[M // 2]) / 2
        return {'N': N, 'T': T, 'r0': r0, 'x0': x0, 'fin': fins, 'med': med, 'mean': sum(fins) / M, 'simple': o['L'] * (Uu - 1), 'und': Uu - 1, 'dec': dec, 'fin0': (x0['px'] if mode == 'px' else x0['nav'])[-1] - 1, 'o': o}

    def same(tag, J, Rf, mode='px'):
        if J['N'] != Rf['N'] or J['T'] != Rf['T']:
            fail('levdecay', '%s 거래일 달력 ≠ 기준 (%s일 · %s ~ %s / %s ~ %s)' % (tag, J['N'], U.dstr(J['T'][0]), U.dstr(J['T'][-1]), U.dstr(Rf['T'][0]), U.dstr(Rf['T'][-1]))); return False
        e1 = max(abs(a - b) for a, b in zip(J['r0'], Rf['r0']))
        if e1 > 1e-12:
            fail('levdecay', '%s 기초 경로 ≠ 기준 (최대 차 %.3g)' % (tag, e1)); return False
        jf = J['px'] if mode == 'px' else J['nav']
        if abs(jf - 1 - Rf['fin0']) > 1e-9:
            fail('levdecay', '%s 이 경로 끝 값 %.10f ≠ 기준 %.10f' % (tag, jf - 1, Rf['fin0'])); return False
        e2 = max(abs(a - b) for a, b in zip(J['fin'], Rf['fin'])) if len(J['fin']) == len(Rf['fin']) else 9
        if e2 > 1e-9:
            fail('levdecay', '%s 몬테카를로 경로별 끝 값 ≠ 기준 (최대 차 %.3g · %d / %d개)' % (tag, e2, len(J['fin']), len(Rf['fin']))); return False
        jd = [(r['k'], r['v']) for r in J['dec']['rows']]
        if [k for k, _ in jd] != [k for k, _ in Rf['dec']] or max(abs(a[1] - b[1]) for a, b in zip(jd, Rf['dec'])) > 1e-9 or abs(J['dec']['simple'] - Rf['simple']) > 1e-12:
            fail('levdecay', '%s 분해 ≠ 기준 %s / %s' % (tag, [(k, round(v, 6)) for k, v in jd], [(k, round(v, 6)) for k, v in Rf['dec']])); return False
        for k in ('L', 'er', 'rf', 's', 'q', 'yU', 'uer', 'dist'):
            if abs(J['o'][k] - Rf['o'][k]) > 1e-12:
                fail('levdecay', '%s 변수 %s %s ≠ %s' % (tag, k, J['o'][k], Rf['o'][k])); return False
        return True

    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(base + 'leveraged-etf-decay/', wait_until='load'); page.wait_for_timeout(300)
    o = page.evaluate(LD_JS)
    if o.get('err'):
        fail('levdecay', o['err']); return
    P = d['p']['tqqq']; S_ = d['p']['soxl']
    # 기본값 = 자료
    want = prm(P)
    for k in ('L', 'er', 'rf', 's', 'q', 'yU', 'uer', 'dist'):
        if abs(float(o['fields'][k]) - want[k]) > 1e-12:
            fail('levdecay', '기본 변수 칸 %s = %s ≠ 자료 %s' % (k, o['fields'][k], want[k]))
    if abs(float(o['fields']['p0u']) - P['last']['und']) > 1e-9 or abs(float(o['fields']['p0l']) - P['last']['lev']) > 1e-9 or o['fields']['seed'] != '1':
        fail('levdecay', '시작 가격·씨앗 칸 %s' % o['fields'])
    pk = 'TQQQ $%s · QQQ $%s' % (format(P['last']['lev'], ',.2f'), format(P['last']['und'], ',.2f'))
    if pk not in (o['pick'] or ''):
        fail('levdecay', '상품 카드 최근 종가 %s ∌ %s' % (o['pick'], pk))
    ids = [x[0] for x in o['pre']]
    if ids[:3] != ['flat', 'last', 'updown'] or 'alt0' not in ids or ('y2022' in ids) != any(y[0] == 2022 for y in P['years']) or [x[0] for x in o['pre'] if x[2]] != ['flat']:
        fail('levdecay', '미리 만든 시나리오 %s' % o['pre'])
    # 기본 시나리오(1년 제자리 · 변동성 = 최근 1년) = 기준 계산
    seg0 = [{'k': 'v', 'n': 1, 'u': 'y', 'R': 0, 'vol': r1(P['vol']['1y'])}]
    R0 = ref(P, seg0)
    if same('기본', o['def'], R0):
        J = o['def']
        if abs(J['dec']['fin'] - R0['fin0']) > 1e-9:
            fail('levdecay', '분해 합 %.9f ≠ 끝 값 %.9f' % (J['dec']['fin'], R0['fin0']))
        kv = [x[1] for x in J['kpi']]
        wk = [pct(R0['und'] * 100), pct(R0['simple'] * 100), pct(R0['fin0'] * 100), pp((R0['fin0'] - R0['simple']) * 100)]
        if kv != wk:
            fail('levdecay', '카드 값 %s ≠ %s' % (kv, wk))
        if '중앙값 ' + pct(R0['med'] * 100) not in J['kpi'][2][2]:
            fail('levdecay', '카드 중앙값 %s ≠ %s' % (J['kpi'][2][2], pct(R0['med'] * 100)))
        st = dict(J['stats'])
        if st.get('중앙값') != pct(R0['med'] * 100) or st.get('평균') != pct(R0['mean'] * 100) or st.get('손실(시작가 아래) 확률') != fx(sum(1 for v in R0['fin'] if v < 0) / 300 * 100) + '%':
            fail('levdecay', '몬테카를로 통계 글 %s (중앙 %s · 평균 %s)' % (J['stats'], pct(R0['med'] * 100), pct(R0['mean'] * 100)))
        dt = [x[1] for x in J['dect']]
        wd = [pct(R0['simple'] * 100)] + [pp(v * 100) for _, v in R0['dec']] + [pct(R0['fin0'] * 100)]
        if dt != wd:
            fail('levdecay', '분해 글 %s ≠ %s' % (dt, wd))
    if o['ink'] < 500 or o['inkH'] < 50:
        fail('levdecay', '차트가 그려지지 않음 (ink %s · 분포 %s)' % (o['ink'], o['inkH']))
    tp = o['tip']
    if tp['i'] != 100 or ('$' + format(tp['lev'] * tp['p0l'], ',.2f')) not in (tp['t'] or '') or ('그날 ' + pct(tp['r'] * 100, 2)) not in (tp['t'] or ''):
        fail('levdecay', '차트 손가락 값 %s (i %s · %s)' % ((tp['t'] or '')[:160], tp['i'], format(tp['lev'] * tp['p0l'], ',.2f')))
    if not any('빌린 돈 이자' in (r[0] or '') and r[1] == pp(-(P['L'] - 1) * d['rate']['last'][1], 2) for r in o['cost']):
        fail('levdecay', '1년 비용 표 이자 줄 %s' % o['cost'][:1])
    # 수익률 × 변동성 표
    H1 = ref(P, [{'k': 'v', 'n': 252, 'u': 'd', 'R': -20, 'vol': 40}], M=40)
    H0 = ref(P, [{'k': 'v', 'n': 252, 'u': 'd', 'R': 10, 'vol': 0}], M=1)
    hp = o['heat']
    if hp['n'] != 70 or hp['cell'] is None or abs(hp['cell'] - H1['med']) > 1e-9 or abs(hp['cell0'] - H0['med']) > 1e-9 or not (hp['txt'] or '').startswith(pct(H1['med'] * 100, 0)):
        fail('levdecay', '수익률 × 변동성 표 %s ≠ 기준 −20%%·40%% %.6f · +10%%·0%% %.6f' % (hp, H1['med'], H0['med']))
    if o['heatPick']['seg'] != [{'k': 'v', 'n': 1, 'u': 'y', 'R': -20, 'vol': 40}]:
        fail('levdecay', '표 칸 누르기 → 시나리오 %s' % o['heatPick'])
    # 매일 번갈아(미리 만든) — 무작위 없음
    Ra = ref(P, [{'k': 'a', 'n': 1, 'u': 'y', 'up': 2, 'dn': 2}], M=300)
    if same('매일 ±2% 번갈아', o['alt'], Ra) and (not o['alt']['det'] or max(o['alt']['fin']) - min(o['alt']['fin']) > 1e-12):
        fail('levdecay', '번갈아 시나리오는 경로가 하나여야 함 (det %s)' % o['alt']['det'])
    # 시나리오 넷
    o1 = prm(P, {'er': 1, 's': 0.5, 'q': 0.4, 'yU': 0.6, 'uer': 0.2}, {'rf': 5, 'L': 3})
    if same('두꺼운 꼬리·평균만 맞춤·총수익', o['sc1'], ref(P, [{'k': 'v', 'n': 6, 'u': 'm', 'R': 25, 'vol': 18}, {'k': 'v', 'n': 40, 'u': 'd', 'R': -20, 'vol': 35}], dk='t', ex=0, M=100, seed=7, mode='tr', o=o1), mode='tr'):
        if o['sc1']['mode'] != 'tr' or o['sc1mod'] < 6 or abs(float(o['sc1f']['rf']) - 5) > 1e-12:
            fail('levdecay', '시나리오 1 화면 칸 %s · 바뀐 칸 표시 %s' % (o['sc1f'], o['sc1mod']))
    if same('SOXL 번갈아 + 변동성', o['sc2'], ref(S_, [{'k': 'a', 'n': 30, 'u': 'd', 'up': 3, 'dn': 2.5}, {'k': 'v', 'n': 1, 'u': 'y', 'R': 10, 'vol': 50}], dk='n', ex=1, M=100, seed=3)):
        if o['sc2pick'] != 'soxl' or 'SOXX → SOXL' not in (o['sc2und'] or '') or 'SOXL' not in (o['sc2ct'] or ''):
            fail('levdecay', 'SOXL 로 바꾼 화면 %s %s %s' % (o['sc2pick'], o['sc2und'], o['sc2ct']))
    R3 = ref(P, [{'k': 'a', 'n': 10, 'u': 'd', 'up': 40, 'dn': 40}], M=100)
    if same('하루 −40%', o['sc3'], R3):
        if o['sc3']['dead0'] != 2 or o['sc3']['dead'] != 100 or max(o['sc3']['fin']) != -1 or '0 이 됐습니다' not in (o['sc3note'] or ''):
            fail('levdecay', '하루 −40%%(3배 −120%%) 날 0 처리 dead %s/%s · %s' % (o['sc3']['dead0'], o['sc3']['dead'], (o['sc3note'] or '')[:80]))
    same('2배', o['sc4'], ref(P, [{'k': 'v', 'n': 2, 'u': 'y', 'R': 50, 'vol': 20}], seed=11, o=prm(P, None, {'L': 2})))
    # 공유 상태 — 잘못된 값 바로잡기 · 30년 넘는 구간
    b = o['bad']
    if b['p'] != 'tqqq' or b['seg'] is None or b['seg'] != seg0 or b['dk'] != 'e' or b['M'] != 300 or b['ex'] != 1 or b['sd'] != 1 or b['m'] != 'px' or b['vw'] != 'px' or b['hp'] != 252 or b['hr'] != '1y' or b['ovc'] or b['ov'] != {'tqqq': {}, 'soxl': {}}:
        fail('levdecay', '공유 상태 잘못된 값 바로잡기 %s' % b)
    if o['tooLong'] != seg0:
        fail('levdecay', '30년 넘는 공유 구간은 버리고 기본 시나리오 %s' % o['tooLong'])
    ri = o['rfIn']
    if not ri['calc'] or ri['rf'] != 6 or not ri['mod'] or '× 6% = 연 12.00%' not in (ri['borrow'] or '') or o['rfBad'] != 6 or o['rfDef'] != d['rate']['last'][1]:
        fail('levdecay', '기준금리 칸 입력 %s · 범위 밖 %s · 기본값으로 %s' % (ri, o['rfBad'], o['rfDef']))
    if o['add'][1] != o['add'][0] + 1 or o['add'][2] != 252 + 126:
        fail('levdecay', '구간 더하기 %s (6개월 = 126거래일 더해짐)' % o['add'])
    # 실제 과거 — 실제 일봉 · 금리로 따로 계산
    E = (json.load(open(os.path.join(ROOT, 'data', 'etfcagr.json'), encoding='utf-8')) if local else json.loads(http_text(base + 'data/etfcagr.json')))['series']
    Rt = U.Rate(d['rate'])

    def hist(p, lo=None, hi=None, last=None, year=None):
        a, b2 = U.series(E, p['sym']), U.series(E, p['und'])
        ia = {x[0]: i for i, x in enumerate(a)}
        rows = []
        for j in range(1, len(b2)):
            t, pd = b2[j][0], b2[j - 1][0]
            i = ia.get(t)
            if i is None or i == 0 or a[i - 1][0] != pd:
                continue
            rows.append((t, pd, b2[j][1] / b2[j - 1][1] - 1, b2[j][2] / b2[j - 1][1], (a[i][1] + a[i][2]) / a[i - 1][1] - 1, Rt.at(pd)))
        if last:
            rows = rows[-last:]
        if year:
            rows = [r for r in rows if _dt.date.fromordinal(r[0] + U.EPOCH).year == year]
        if lo:
            rows = [r for r in rows if r[0] > U.dnum(lo) and r[0] <= U.dnum(hi)]
        o2 = prm(p)
        t = [rows[0][1]] + [r[0] for r in rows]
        dv = [r[3] + U.er_at(p['uer'], r[0]) * 100 / 100 * (r[0] - r[1]) / 365 for r in rows]
        x = LT.ref_sim(t, [r[2] for r in rows], o2['L'], o2['er'], 0, o2['s'], o2['q'], [r[5] for r in rows], dv=dv)
        act = 1.0
        for r in rows:
            act *= 1 + r[4]
        return {'n': len(rows), 't0': t[0], 't1': t[-1], 'mod': x['nav'][-1], 'act': act}

    for key, p, kw in (('h1', P, {'last': 252}), ('h_all', P, {}), ('h_y2022', P, {'year': 2022}), ('h_soxl', S_, {}), ('h_c', P, {'lo': '2020-02-14', 'hi': '2020-06-30'})):
        J, Rh = o.get(key) or {}, hist(p, **kw)
        if J.get('err') or J.get('n') != Rh['n'] or J.get('t0') != Rh['t0'] or J.get('t1') != Rh['t1'] or abs(J['act'] / Rh['act'] - 1) > 1e-9 or abs(J['mod'] / Rh['mod'] - 1) > 1e-9 or not J.get('sched'):
            fail('levdecay', '실제 과거 %s ≠ 따로 계산 %s / %s' % (key, {k: J.get(k) for k in ('err', 'n', 't0', 't1', 'act', 'mod')}, Rh)); continue
        st = dict(J['stat'])
        if st.get('실제 %s 총수익' % p['sym']) != pct((Rh['act'] - 1) * 100) or st.get('모형') != pct((Rh['mod'] - 1) * 100):
            fail('levdecay', '실제 과거 %s 글 %s' % (key, J['stat'][:2]))
        if key == 'h_all' and abs(_math.log(Rh['act'] / Rh['mod'])) > 0.15:
            fail('levdecay', '상장 이후 실제 ×%.1f · 모형 ×%.1f 가 15%% 넘게 다름' % (Rh['act'], Rh['mod']))
    if o['hink'] < 300:
        fail('levdecay', '실제 과거 차트가 그려지지 않음 (ink %s)' % o['hink'])
    if o['yt'] != len(S_['years']) or ('해마다' not in (o['ynote'] or '')):
        fail('levdecay', '해마다 표 줄 %s ≠ %d' % (o['yt'], len(S_['years'])))
    # 휴대폰
    for w in (360, 390):
        page.set_viewport_size({'width': w, 'height': 800}); page.wait_for_timeout(400)
        page.evaluate("() => { document.getElementById('ld-vars').open = true; document.getElementById('ld-ydet').open = true; }"); page.wait_for_timeout(150)
        r = page.evaluate("""() => { const pg = document.getElementById('page-levdecay'), over = [...pg.querySelectorAll('.card, table, canvas, .ld-seg-f, .ld-vgrid')].filter(e => { const b = e.getBoundingClientRect(); return b.width > 0 && (b.right > innerWidth + 1 || b.left < -1) && !e.closest('.ld-tbl-wrap, .table-scroll'); }).map(e => e.id || e.className).slice(0, 4);
          const wr = [...pg.querySelectorAll('.ld-tbl-wrap')].map(e => e.getBoundingClientRect().right).filter(x => x > innerWidth + 1);
          return [document.documentElement.scrollWidth, innerWidth, over, wr.length, document.getElementById('ld-vars').open, getComputedStyle(document.querySelector('#ld-kpis .ld-kpi')).display]; }""")
        if r[0] > r[1] + 1 or r[2] or r[3]:
            fail('levdecay', '휴대폰(%d) 가로 넘침 %s' % (w, r))
    page.set_viewport_size({'width': 1440, 'height': 900})
    for t in [t for t, u_ in errs if not ignorable(t, u_)][:3]:
        fail('levdecay', '콘솔 오류: ' + t[:200])
    if not local:   # 자료 신선도
        today = _dt.date.today()
        for k in ('tqqq', 'soxl'):
            lag = (today - _dt.date.fromisoformat(d['p'][k]['last']['d'])).days
            if lag > 10:
                fail('levdecay', '%s 최근 종가 %s — %d일 동안 갱신되지 않음 (update-levdecay 워크플로 확인)' % (k, d['p'][k]['last']['d'], lag))
        lag = (today - _dt.date.fromisoformat(d['rate']['last'][0])).days
        if lag > 10:
            fail('levdecay', 'EFFR 마지막 %s — %d일 동안 갱신되지 않음' % (d['rate']['last'][0], lag))


def semiprice_check(page, base, fail, errs, ignorable, local):
    """[SEMIPRICE] 반도체 가격현황 (/semiconductor-prices/) — 화면이 받은 자료(MQdebug.S.d) = 저장소 자료(로컬) · 위 카드·가격 표·한국은행 표·종목 표 글자 = 파이썬으로 따로 계산
    · 종류 8개 탭·줄 넣고 빼기·기간·처음 = 100 · 한국은행 지수/전년 대비·기간·선 끄기 · 가격과 주가 상관·시차 = 따로 계산(3조합) · 손가락 값 · 출처 표시(DRAMeXchange 약관 6.3)
    · 공유 상태(잘못된 값 바로잡기) · 차트 그림 · 휴대폰(360·390) 넘침·표 폭 · 콘솔 · 배포 신선도"""
    import datetime as _dt, math
    from decimal import Decimal as _D, ROUND_HALF_UP as _HU
    errs.clear()
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(base + 'semiconductor-prices/', wait_until='load')
    try:
        page.wait_for_function("() => window.MQdebug && MQdebug.S.d && document.querySelectorAll('#mq-tbl tr.mq-row').length", timeout=30000)
    except Exception:
        fail('semiprice', '자료를 불러오지 못함(MQdebug.S.d 없음 · 표 비어 있음)'); return
    page.wait_for_timeout(300)
    D = page.evaluate("() => MQdebug.S.d")
    if local:
        F = json.load(open(os.path.join(ROOT, 'data', 'semiprice.json'), encoding='utf-8'))
        if F != D:
            fail('semiprice', '화면이 받은 자료 ≠ data/semiprice.json (updated %s / %s)' % (D.get('updated'), F.get('updated')))

    def fx(v, n=1):   # JS toFixed(n)
        return str(abs(_D(v)).quantize(_D(1).scaleb(-n), rounding=_HU))

    def pct(v, n=1):
        if v is None:
            return '—'
        t = fx(v, n)
        return ('−' if v < 0 and float(t) != 0 else '+' if v > 0 and float(t) != 0 else '') + t + '%'

    def loc(v, lo, hi):   # JS toLocaleString('en-US', { minimumFractionDigits: lo, maximumFractionDigits: hi }) — 가장 짧은 십진 표기 기준 · 가운데면 절댓값이 큰 쪽
        q = _D(repr(float(v))).quantize(_D(1).scaleb(-hi), rounding=_HU)
        t = f'{abs(q):,.{hi}f}'
        while hi > lo and t.endswith('0'):
            t, hi = t[:-1], hi - 1
        t = t.rstrip('.')
        return ('-' if q < 0 else '') + t

    def usd(v):
        return '$' + loc(v, 2, 3)

    def money(v, cur):
        if cur == 'KRW':
            return f'{int(_D(repr(float(v))).quantize(_D(1), rounding=_HU)):,}원'
        if cur == 'JPY':
            return '¥' + loc(v, 0, 0)
        if cur == 'TWD':
            return 'NT$' + loc(v, 0, 1)
        if cur == 'IDX':
            return loc(v, 2, 2)
        return ('$' if cur == 'USD' else '') + loc(v, 2, 2)

    def chg(it):
        h = it['h']
        return ((h[-1][3] / h[-2][3] - 1) * 100, 'h') if len(h) >= 2 else (it.get('chg'), 'src')

    def yoy(d):
        m = dict((p[0], p[1]) for p in d)
        return [[p[0], (p[1] / m[str(int(p[0][:4]) - 1) + p[0][4:]] - 1) * 100] for p in d if (m.get(str(int(p[0][:4]) - 1) + p[0][4:]) or 0) > 0]

    def ymadd(ym, k):
        y, mm = int(ym[:4]), int(ym[5:7]) - 1 + k
        y += mm // 12; mm %= 12
        return '%d-%02d' % (y, mm + 1)

    def corr(a, b):
        n = len(a)
        if n < 3:
            return None
        ma, mb = sum(a) / n, sum(b) / n
        sab = sum((x - ma) * (y - mb) for x, y in zip(a, b)); saa = sum((x - ma) ** 2 for x in a); sbb = sum((y - mb) ** 2 for y in b)
        return sab / (saa * sbb) ** 0.5 if saa > 0 and sbb > 0 else None

    def lead(sy, py, frm):
        pm = dict((x[0], x[1]) for x in py); res, best = [], None
        for k in range(-12, 13):
            pr = [(x[1], pm[ymadd(x[0], k)]) for x in sy if x[0] >= frm and ymadd(x[0], k) in pm]
            r = corr([a for a, _ in pr], [b for _, b in pr]) if len(pr) >= 24 else None
            res.append((k, r, len(pr)))
            if r is not None and (best is None or r > best[1] + 1e-12):
                best = (k, r, len(pr))
        return res[12], best

    def back(d, months):
        if not d or len(d) < 2:
            return None
        y, mm, dd = int(d[-1][0][:4]), int(d[-1][0][5:7]) - 1 - months, int(d[-1][0][8:10])
        y += mm // 12; mm %= 12
        t = (_dt.date(y, mm + 1, 1) + _dt.timedelta(days=dd - 1)).isoformat()
        if d[0][0] > t:
            return None
        return (d[-1][1] / [p for p in d if p[0] <= t][-1][1] - 1) * 100

    G = dict((g['k'], g) for g in D['dx']['g']); B = dict((x['k'], x) for x in D['bok']['s']); K = dict((x['sym'], x) for x in D['stk']['s'])
    if not {'dram', 'dramc', 'wafer'} <= set(G) or list(B) != ['dram', 'nand', 'sys', 'wafer'] or '000660.KS' not in K:
        fail('semiprice', '자료 묶음 이상: DRAMeXchange %s · 한국은행 %s · 주가 %s' % (sorted(G), list(B), list(K))); return
    # 위 카드 6개 = 자료
    kp = page.evaluate("() => [...document.querySelectorAll('#mq-kpis .mq-kpi')].map(e => [e.querySelector('.mq-kpi-n').textContent, e.querySelector('.mq-kpi-v').textContent, e.querySelector('.mq-kpi-s').textContent])")
    want = []
    for g, pat, nm in (('dram', r'^DDR5 16Gb \(2Gx8\) 4800', 'DDR5 16Gb 현물가'), ('dram', r'^DDR4 16Gb \(2Gx8\) 3200', 'DDR4 16Gb 현물가'), ('wafer', r'^512Gb TLC', '낸드 웨이퍼 512Gb TLC'), ('dramc', r'^DDR4 8Gb 1Gx8', 'D램 고정거래가 DDR4 8Gb')):
        it = [x for x in G[g]['items'] if re.match(pat, x['name'])]
        if it:
            want.append([nm, usd(it[0]['h'][-1][3]), pct(chg(it[0])[0], 2)])
    bd = B['dram']['d']
    want.append(['D램 수출물가(한국은행)', fx(bd[-1][1], 1), pct((bd[-1][1] / bd[-2][1] - 1) * 100)])
    hx = K['000660.KS']
    want.append(['SK하이닉스 주가', money(hx['last']['c'], hx['cur']), pct(hx['last']['chg'], 2)])
    GA = [it for it in ((D.get('gpu') or {}).get('ai') or {}).get('items', []) if it.get('h')]
    GP = [it for it in ((D.get('gpu') or {}).get('pc') or {}).get('items', []) if it.get('h') and (it.get('msrp') or 0) > 0]
    FXV = ((D.get('gpu') or {}).get('fx') or {}).get('v')

    def gai(it):   # 화면 gaiRow — 마지막 주 · 지난주(직전 기록) · 정확히 52주 전 대비(온디맨드)
        h = it['h']; L = h[-1]; P = h[-2] if len(h) > 1 else None
        t = (_dt.date.fromisoformat(L[0]) - _dt.timedelta(days=364)).isoformat()
        Y = next((p for p in reversed(h) if p[0] == t), None)
        return L, ((L[1] / P[1] - 1) * 100 if P and P[1] and L[1] else None), ((L[1] / Y[1] - 1) * 100 if Y and Y[1] and L[1] else None), Y

    def gpcr(it):   # 화면 gpcRow
        h = it['h']; L = h[-1]; P = h[-2] if len(h) > 1 else None
        return L, L[1] / it['msrp'] * 100, (L[1] / it['msrp'] - 1) * 100, ((L[1] / P[1] - 1) * 100 if P else None)

    def krw(v):   # 화면 krw — Math.round(x) = floor(x + 0.5)
        if not FXV or v is None:
            return ''
        w = v * FXV
        return '≈' + (f'{int(math.floor(w / 1e4 + 0.5)):,}만 원' if w >= 1e5 else f'{int(math.floor(w + 0.5)):,}원')
    h100 = next((it for it in GA if it['id'] == 'nvidia-h100'), None)
    if h100:
        L, wk, y1, _ = gai(h100)
        want.append(['H100 대여가 (1시간)', usd(L[1]), pct(wk)])
    r5090 = next((it for it in GP if it['id'] == 'nvidia-rtx-5090'), None)
    if r5090:
        L, ratio, _, _ = gpcr(r5090)
        want.append(['RTX 5090 최저가', money(L[1], 'USD'), fx(ratio, 0) + '%'])
    got = [[k[0], k[1], k[2]] for k in kp]
    if len(got) != len(want) or any(g_[0] != w_[0] or g_[1] != w_[1] or w_[2] not in g_[2] for g_, w_ in zip(got, want)):
        fail('semiprice', '위 카드 ≠ 자료: %s / 기대 %s' % (got, want))
    # 가격 표: 종류마다 줄 수·평균가·변화·고가·저가 = 자료 · 기준 글자
    order = ['dram', 'dramc', 'flash', 'wafer', 'flashc', 'module', 'gddr', 'ssdc']
    tabs = page.evaluate("() => [...document.querySelectorAll('#mq-grp [data-g]')].map(b => b.dataset.g)")
    if tabs != [k for k in order if k in G and G[k]['items']] + [k for k in G if k not in order and G[k]['items']]:
        fail('semiprice', '가격 종류 탭 차례 %s' % tabs)
    for k in tabs:
        page.click('#mq-grp [data-g="%s"]' % k); page.wait_for_timeout(120)
        rows = page.evaluate("() => [...document.querySelectorAll('#mq-tbl tr.mq-row')].map(r => [r.dataset.id, ...[...r.cells].map(c => c.textContent)])")
        g = G[k]
        exp = [[it['id'], usd(it['h'][-1][3]), pct(chg(it)[0], 2) + ('*' if chg(it)[1] == 'src' else ''), usd(it['h'][-1][1]), usd(it['h'][-1][2]), it['h'][-1][0].replace('-', '.')] for it in g['items']]
        gotr = [[r[0], r[2], r[3], r[4], r[5], r[6]] for r in rows]
        if gotr != exp:
            fail('semiprice', '%s 표 ≠ 자료: %s / 기대 %s' % (k, gotr[:2], exp[:2]))
        if any(not r[1].startswith(it['name']) for r, it in zip(rows, g['items'])):
            fail('semiprice', '%s 표 이름 칸 %s' % (k, [r[1] for r in rows][:3]))
        asof = page.evaluate("() => document.getElementById('mq-asof').textContent")
        if g['asof'].replace('-', '.')[:10] not in asof:
            fail('semiprice', '%s 기준 글자 %s ∌ %s' % (k, asof, g['asof']))
    page.click('#mq-grp [data-g="dram"]'); page.wait_for_timeout(120)
    # 줄 넣고 빼기 → 그래프 선 · 처음 = 100 · 기간
    o = page.evaluate("""() => { const S = MQdebug.S, n0 = S.on.dram.length, r0 = document.querySelector('#mq-tbl tr.mq-row:not(.on)'); if (!r0) return null; const id = r0.dataset.id, row = () => [...document.querySelectorAll('#mq-tbl tr.mq-row')].find(x => x.dataset.id === id);
        row().click(); const n1 = S.on.dram.length, ser1 = MQdebug.pxSeries().length, on1 = row().classList.contains('on');   /* 누르면 표를 다시 그림 → 줄을 다시 찾음 */
        row().click(); const n2 = S.on.dram.length; document.getElementById('mq-idx').click(); const ix = MQdebug.pxSeries().map(s => s.pts.length ? s.pts[0][1] : null); document.getElementById('mq-idx').click();
        const w = document.getElementById('mq-wait'); return { n0, n1, ser1, on1, n2, ix, wait: w.classList.contains('on'), wt: w.textContent, maxPts: Math.max(...MQdebug.pxSeries().map(s => s.pts.length)) }; }""")
    if not o or o['n1'] != o['n0'] + 1 or o['ser1'] != o['n1'] or not o['on1'] or o['n2'] != o['n0'] or any(abs(v - 100) > 1e-9 for v in o['ix'] if v is not None):
        fail('semiprice', '표 줄 넣고 빼기·처음 = 100 이상 %s' % o)
    elif (o['maxPts'] < 2) != o['wait'] or (o['wait'] and (D['dx'].get('since') or '') not in o['wt']):
        fail('semiprice', '기록 쌓이는 중 안내 %s (점 %d개)' % (o['wt'][:80], o['maxPts']))
    # 한국은행 표 = 자료 (지수 · 전월 · 전년 · 5년 최고 대비 · 가중치)
    bt = page.evaluate("() => [...document.querySelectorAll('#mq-btbl tr')].slice(1).map(r => [...r.cells].map(c => c.textContent))")
    expb = []
    for k, x in B.items():
        d = x['d']; L = d[-1]; yy = yoy(d[-13:]); w5 = max(p[1] for p in d[-60:])
        expb.append([x['name'] + (x.get('desc') or ''), L[0].replace('-', '.'), fx(L[1], 2), pct((L[1] / d[-2][1] - 1) * 100), pct(yy[-1][1] if yy else None), pct((L[1] / w5 - 1) * 100), fx(x['w'], 1) if x.get('w') is not None else '—'])
    if bt != expb:
        fail('semiprice', '한국은행 표 ≠ 자료: %s / 기대 %s' % (bt[:1], expb[:1]))
    # 한국은행 차트: 지수/전년 대비 · 기간 · 선 끄기
    o = page.evaluate("""() => { const q = s => document.querySelector(s), r = {}; q('#mq-bmode [data-bm="yoy"]').click(); q('#mq-bper [data-bp="20"]').click();
        const s = MQdebug.bokSeries(); r.yoyFirst = s.map(x => x.pts.length ? x.pts[x.pts.length - 1][1] : null); r.span = s[0].pts.length ? (s[0].pts[s[0].pts.length - 1][0] - s[0].pts[0][0]) / 365.25 : 0;
        r.logHidden = q('#mq-blog-l').hidden; q('#mq-leg-bok [data-bk="dram"]').click(); r.off = Object.keys(MQdebug.S.boff).sort(); q('#mq-leg-bok [data-bk="dram"]').click();
        q('#mq-bmode [data-bm="idx"]').click(); q('#mq-bper [data-bp="all"]').click(); r.logAll = MQdebug.S.blog; r.first = MQdebug.bokSeries()[0].pts[0]; q('#mq-bper [data-bp="10"]').click();
        return r; }""")
    wy = [yoy(x['d'])[-1][1] for x in B.values()]
    if any(abs(a_ - b_) > 1e-9 for a_, b_ in zip(o['yoyFirst'], wy)) or not (19 < o['span'] <= 20.01) or not o['logHidden'] or 'dram' not in o['off'] or o['logAll'] != 1:
        fail('semiprice', '한국은행 차트 보기·기간·선 끄기 %s (기대 전년 대비 %s)' % (o, wy))
    # 메모리 가격과 주가: 상관계수·가장 잘 맞는 시차 = 따로 계산 (기본 · 마이크론+낸드+전체 · 삼성전자+D램+10년)
    for cs, cp, cq in (('000660.KS', 'dram', '20'), ('MU', 'nand', 'all'), ('005930.KS', 'dram', '10')):
        page.click('#mq-cmp-s [data-cs="%s"]' % cs); page.click('#mq-cmp-p [data-cp="%s"]' % cp); page.click('#mq-cper [data-cq="%s"]' % cq); page.wait_for_timeout(120)
        j = page.evaluate("() => { const C = MQdebug.cmpData(); return { from: C.from, same: C.L.same, best: C.L.best, stat: document.getElementById('mq-cstat').textContent }; }")
        py, sy = yoy(B[cp]['d']), yoy(K[cs]['m'])
        frm = max(py[0][0], sy[0][0]) if cq == 'all' else ymadd(py[-1][0], -12 * int(cq))
        same, best = lead(sy, py, frm)
        okk = j['from'] == frm and j['same']['n'] == same[2] and (same[1] is None) == (j['same']['r'] is None) and (same[1] is None or abs(same[1] - j['same']['r']) < 1e-9) \
            and (best is None) == (j['best'] is None) and (best is None or (best[0] == j['best']['k'] and abs(best[1] - j['best']['r']) < 1e-9))
        if not okk:
            fail('semiprice', '%s·%s·%s 상관·시차 ≠ 따로 계산: 화면 %s / 기대 from %s 같은 달 %s 최고 %s' % (cs, cp, cq, j, frm, same, best))
        elif best and (fx(same[1], 2) not in j['stat'] or ('%d개월 먼저' % best[0] if best[0] > 0 else '%d개월 늦게' % -best[0] if best[0] < 0 else '같은 달') not in j['stat']):
            fail('semiprice', '%s 상관 글자 %s' % (cs, j['stat']))
    # 종목 표 = 자료 (종가 · 하루 · 1·3개월 · 1년 · 기준일)
    st = page.evaluate("() => [...document.querySelectorAll('#mq-stbl tr')].slice(1).map(r => [...r.cells].map(c => c.textContent))")
    exps = [[x['name'] + (x.get('desc') or ''), money(x['last']['c'], x['cur']), pct(x['last']['chg'], 2), pct(back(x['d'], 1)), pct(back(x['d'], 3)), pct(back(x['d'], 12)), x['last']['d'].replace('-', '.')] for x in K.values()]
    if st != exps:
        fail('semiprice', '종목 표 ≠ 자료: %s / 기대 %s' % ([r for r, e in zip(st, exps) if r != e][:2], [e for r, e in zip(st, exps) if r != e][:2]))
    # GPU 가격 — AI 학습용(대여가 표·통계) · 일반 PC 용(최저가 표·현세대 평균) = 파이썬 따로 계산 · 줄 넣고 빼기 · 값 고르기 · 기간 · 처음 = 100 · 출처
    if len(GA) < 6 or len(GP) < 8 or not FXV:
        fail('semiprice', 'GPU 자료 부족: 대여가 %d · 그래픽카드 %d · 원/달러 %s' % (len(GA), len(GP), FXV))
    else:
        page.click('#mq-gk [data-gk="ai"]'); page.wait_for_timeout(150)
        gt = page.evaluate("() => [...document.querySelectorAll('#mq-gtbl tr')].slice(1).map(r => r.classList.contains('mq-sec') ? ['#', r.textContent] : [r.dataset.id, ...[...r.cells].map(c => c.textContent)])")
        kinds = {'dc': '데이터센터 — AI 학습·추론', 'ws': '워크스테이션', 'pc': '일반 PC용 카드 — AI 추론용으로 빌려 씀'}
        exp, k0 = [], None
        for it in GA:
            if it.get('kind') != k0:
                k0 = it.get('kind'); exp.append(['#', kinds.get(k0, k0)])
            L, wk, y1, _ = gai(it)
            exp.append([it['id'], it['name'] + it.get('desc', ''), usd(L[1]) + krw(L[1]), usd(L[2]), usd(L[3]), pct(wk), pct(y1), str(L[4] or '—')])
        if gt != exp:
            fail('semiprice', 'GPU 대여가 표 ≠ 자료: %s / 기대 %s' % ([g_ for g_, e_ in zip(gt, exp) if g_ != e_][:2], [e_ for g_, e_ in zip(gt, exp) if g_ != e_][:2] or (len(gt), len(exp))))
        st_ = page.evaluate("() => document.getElementById('mq-gstat').textContent")
        for gid in ('nvidia-h100', 'nvidia-b200'):
            it = next((x for x in GA if x['id'] == gid), None)
            if it:
                L, wk, y1, Y = gai(it)
                if usd(L[1]) not in st_ or pct(y1) not in st_ or (Y and usd(Y[1]) not in st_):
                    fail('semiprice', 'GPU 대여가 통계 %s ∌ %s %s' % (st_[:160], usd(L[1]), pct(y1)))
        # 줄 넣고 빼기 · 값 고르기(스팟) · 기간 3개월 · 처음 = 100
        o = page.evaluate("""() => { const S = MQdebug.S, q = s => document.querySelector(s), r = {}; r.on0 = S.gon.ai.slice(); const id = 'nvidia-a100', row = () => [...document.querySelectorAll('#mq-gtbl tr.mq-row')].find(x => x.dataset.id === id);
            row().click(); r.on1 = S.gon.ai.slice(); r.ser1 = MQdebug.gpuSeries().map(x => x.id); row().click(); r.on2 = S.gon.ai.slice();
            q('#mq-gm [data-gm="spot"]').click(); r.spot = MQdebug.gpuSeries().map(x => [x.id, x.pts.length ? x.pts[x.pts.length - 1][1] : null, x.pts.length]);
            q('#mq-gper [data-gp="3m"]').click(); r.p3 = MQdebug.gpuSeries().map(x => x.pts.length ? x.pts[x.pts.length - 1][0] - x.pts[0][0] : null);
            q('#mq-gidx').click(); r.ix = MQdebug.gpuSeries().map(x => x.pts.length ? x.pts[0][1] : null); q('#mq-gidx').click();
            q('#mq-gm [data-gm="od"]').click(); q('#mq-gper [data-gp="all"]').click(); r.gm = S.gma; r.gp = S.gp;
            r.src = [...document.querySelectorAll('#mq-g-src-ai a')].filter(a => a.offsetParent).map(a => a.href); return r; }""")
        dflt = [g for g in ('nvidia-h100', 'nvidia-h200', 'nvidia-b200') if any(x['id'] == g for x in GA)]
        spot_exp = [[g, next(x for x in GA if x['id'] == g)['h'][-1][2]] for g in dflt]
        if o['on0'] != dflt or o['on1'] != dflt + ['nvidia-a100'] or 'nvidia-a100' not in o['ser1'] or o['on2'] != dflt \
                or sorted(x[:2] for x in o['spot']) != sorted(spot_exp) or any(v is None or v > 92 for v in o['p3']) or any(abs(v - 100) > 1e-9 for v in o['ix'] if v is not None) or (o['gm'], o['gp']) != ('od', 'all'):
            fail('semiprice', 'GPU 대여가 그래프 줄·값·기간·처음 = 100 %s (기대 줄 %s · 스팟 %s)' % (o, dflt, spot_exp))
        if 'https://getdeploying.com/gpus' not in o['src'] or 'https://creativecommons.org/licenses/by/4.0/' not in o['src']:
            fail('semiprice', 'GPU 대여가 출처·CC BY 4.0 라이선스 링크 없음 %s' % o['src'])
        # 일반 PC 용
        page.click('#mq-gk [data-gk="pc"]'); page.wait_for_timeout(150)
        gt = page.evaluate("() => [...document.querySelectorAll('#mq-gtbl tr')].slice(1).map(r => r.classList.contains('mq-sec') ? ['#', r.textContent] : [r.dataset.id, ...[...r.cells].map(c => c.textContent)])")
        gens = {'current': '현세대 — RTX 50 · RX 9000', 'previous': '지난 세대 — RTX 40 · RX 7000'}
        dl = max(x['h'][-1][0] for x in GP)
        exp, g0 = [], None
        for it in GP:
            if it.get('gen') != g0:
                g0 = it.get('gen'); exp.append(['#', gens.get(g0, g0)])
            L, ratio, over, chg = gpcr(it)
            exp.append([it['id'], it['name'] + (it.get('maker') or ''), money(L[1], 'USD') + krw(L[1]), money(it['msrp'], 'USD'), pct(over), L[2] or '—', pct(chg), L[0].replace('-', '.')])
        if gt != exp:
            fail('semiprice', '그래픽카드 표 ≠ 자료: %s / 기대 %s' % ([g_ for g_, e_ in zip(gt, exp) if g_ != e_][:2], [e_ for g_, e_ in zip(gt, exp) if g_ != e_][:2] or (len(gt), len(exp))))
        cur = [x['h'][-1][1] / x['msrp'] * 100 for x in GP if x.get('gen') == 'current' and x['h'][-1][0] == dl]
        st_ = page.evaluate("() => document.getElementById('mq-gstat').textContent")
        if len(cur) >= 3 and ('현세대 %d종' % len(cur) not in st_ or fx(sum(cur) / len(cur), 1) + '%' not in st_):
            fail('semiprice', '그래픽카드 현세대 평균 %s ≠ %s%% (%d종)' % (st_, fx(sum(cur) / len(cur), 1), len(cur)))
        o = page.evaluate("""() => { const q = s => document.querySelector(s), r = {}; q('#mq-gm [data-gm="msrp"]').click(); const ss = MQdebug.gpuSeries(); r.ids = ss.map(x => x.id); r.vals = ss.map(x => x.pts.length ? x.pts[x.pts.length - 1][1] : null);
            q('#mq-gm [data-gm="usd"]').click(); r.usd = MQdebug.gpuSeries().map(x => x.pts.length ? x.pts[x.pts.length - 1][1] : null); r.on = MQdebug.S.gon.pc.slice();
            const w = document.getElementById('mq-gwait'); r.wait = w.classList.contains('on'); r.wt = w.textContent; r.n = MQdebug.gDates().length;
            r.src = [...document.querySelectorAll('#mq-g-src-pc a')].filter(a => a.offsetParent).map(a => a.href); return r; }""")
        on3 = [x['id'] for x in GP[:3]]
        vexp = [next(x for x in GP if x['id'] == g)['h'][-1][1] / next(x for x in GP if x['id'] == g)['msrp'] * 100 for g in on3]
        if o['on'] != on3 or o['ids'][:3] != on3 or any(abs(a_ - b_) > 1e-9 for a_, b_ in zip(o['vals'], vexp)) or (len(cur) >= 3 and (o['ids'][-1] != 'avg' or abs(o['vals'][-1] - sum(cur) / len(cur)) > 1e-9)) \
                or any(abs(a_ - next(x for x in GP if x['id'] == g)['h'][-1][1]) > 1e-9 for a_, g in zip(o['usd'], on3)):
            fail('semiprice', '그래픽카드 그래프(출시가 = 100 · 현세대 평균 · 달러) %s (기대 %s %s)' % (o, on3, vexp))
        if (o['n'] < 2) != o['wait'] or (o['wait'] and str(min(x['h'][0][0] for x in GP)) not in o['wt']):
            fail('semiprice', '그래픽카드 기록 쌓이는 중 안내 %s (기록 %d번)' % (o['wt'][:80], o['n']))
        if 'https://videocardprices.com/gpu-price-index/' not in o['src']:
            fail('semiprice', '그래픽카드 출처 링크 없음 %s' % o['src'])
        page.click('#mq-gk [data-gk="ai"]'); page.wait_for_timeout(100)
    # 차트 그림 · 손가락 값
    ink = page.evaluate("""() => ['px', 'gpu', 'bok', 'cmp'].map(k => { const c = document.getElementById('mq-c-' + k), g = c.getContext('2d'), d = g.getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 16) if (d[i] > 0) n++; return n; })""")
    if min(ink) < 50:
        fail('semiprice', '차트가 그려지지 않음 (점 수 %s)' % ink)
    page.locator('#mq-c-bok').scroll_into_view_if_needed(); page.wait_for_timeout(150)
    b = page.locator('#mq-c-bok').bounding_box()
    page.mouse.move(b['x'] + b['width'] * 0.5 - 30, b['y'] + b['height'] * 0.5)
    page.mouse.move(b['x'] + b['width'] * 0.5, b['y'] + b['height'] * 0.5); page.wait_for_timeout(150)
    tp = page.evaluate("() => { const t = document.getElementById('mq-tip-bok'); return [getComputedStyle(t).display, t.innerText]; }")
    if tp[0] == 'none' or not re.search(r'\d{4}\.\d{2}', tp[1]) or 'DRAM' not in tp[1]:
        fail('semiprice', '한국은행 차트 손가락 값 %s' % tp)
    page.mouse.move(5, 5)
    # 출처 표시 (DRAMeXchange 약관 6.3 — 사이트 이름·주소) · 저작권 문구
    src = page.evaluate("""() => { const pg = document.getElementById('page-semiprice'), a = [...pg.querySelectorAll('a[href^="https://www.dramexchange.com"]')].filter(x => x.offsetParent);
        return [a.length, a.length ? a[0].textContent : '', [...pg.querySelectorAll('.cr-gnote')].map(x => x.textContent).join(' ')]; }""")
    if src[0] < 1 or 'www.dramexchange.com' not in src[1] or 'TrendForce' not in src[2] or 'DRAMeXchange' not in src[2]:
        fail('semiprice', 'DRAMeXchange 출처(이름·주소)·저작권 표시 없음 %s' % src)
    # 공유 상태: 되살리기 · 잘못된 값 바로잡기
    sx = page.evaluate("""() => { const h = dcStateX['semiconductor-prices'], g0 = JSON.stringify(h.get());
        h.set({ g: 'wafer', on: { wafer: ['wafer:256Gb TLC'] }, per: '3m', ix: 1, lg: 0, bm: 'yoy', bp: '5', bl: 0, bo: ['nand'], cp: 'nand', cs: 'MU', cq: '10', gk: 'pc', gon: { pc: ['nvidia-rtx-5080'] }, gma: 'spot', gmp: 'msrp', gp: '6m', gi: 1, gl: 1 });
        const a = [MQdebug.S.grp, JSON.stringify(MQdebug.S.on.wafer), MQdebug.S.per, MQdebug.S.idx, MQdebug.S.bm, MQdebug.S.bp, Object.keys(MQdebug.S.boff).join(), MQdebug.S.cs, document.querySelector('#mq-grp .active').dataset.g,
          MQdebug.S.gk, JSON.stringify(MQdebug.S.gon.pc), MQdebug.S.gma, MQdebug.S.gmp, MQdebug.S.gp, MQdebug.S.gidx, MQdebug.S.glog, document.querySelector('#mq-gk .active').dataset.gk, JSON.stringify(h.get().gon)];
        h.set({ g: '<x>', on: { 'bad key': [1], dram: [123, 'dram:x'] }, per: 'zz', bm: 'q', bp: '7', bo: ['evil'], cp: 'x', cs: 'a b', cq: '99', gk: 'zz', gon: { ai: ['<b>', 'nvidia-zz-gone'], evil: ['x'] }, gma: 'q', gmp: 'q', gp: '9y', gi: 0, gl: 0 });
        const b = [MQdebug.S.grp, JSON.stringify(MQdebug.S.on), MQdebug.S.per, MQdebug.S.bm, MQdebug.S.bp, Object.keys(MQdebug.S.boff).join(), MQdebug.S.cp, MQdebug.S.cs, MQdebug.S.cq,
          MQdebug.S.gk, JSON.stringify(MQdebug.S.gon), MQdebug.S.gma, MQdebug.S.gmp, MQdebug.S.gp];
        h.set(h.def); return { a, b, back: JSON.stringify(h.get()) === JSON.stringify(h.def) }; }""")
    d3 = json.dumps({'dram': [x['id'] for x in G['dram']['items'][:3]]}, ensure_ascii=False, separators=(',', ':'))   # 없어진 항목만 있으면 기본 세 줄
    gd3 = json.dumps({'ai': [g for g in ('nvidia-h100', 'nvidia-h200', 'nvidia-b200') if any(x['id'] == g for x in GA)]}, separators=(',', ':'))   # 없어진 GPU 만 있으면 기본 줄
    if sx['a'] != ['wafer', '["wafer:256Gb TLC"]', '3m', 1, 'yoy', '5', 'nand', 'MU', 'wafer', 'pc', '["nvidia-rtx-5080"]', 'spot', 'msrp', '6m', 1, 1, 'pc', '{"pc":["nvidia-rtx-5080"]}'] \
            or sx['b'][0] != 'dram' or sx['b'][1] != d3 or sx['b'][2:9] != ['all', 'idx', '10', '', 'dram', '000660.KS', '20'] or sx['b'][9:] != ['ai', gd3, 'od', 'usd', 'all'] or not sx['back']:
        fail('semiprice', '공유 상태 되살리기·바로잡기 %s' % sx)
    # 휴대폰
    for w in (360, 390):
        page.set_viewport_size({'width': w, 'height': 800}); page.wait_for_timeout(400)
        r = page.evaluate("""() => { const pg = document.getElementById('page-semiprice'), over = [...pg.querySelectorAll('.card, table, canvas, .mq-tabs, .mq-kpi')].filter(e => { const b = e.getBoundingClientRect(); return b.width > 0 && (b.right > innerWidth + 1 || b.left < -1) && !e.closest('.table-scroll'); }).map(e => e.id || e.className).slice(0, 4);
          const tw = [...pg.querySelectorAll('.mq-tblwrap')].filter(e => e.scrollWidth > e.clientWidth + 1).map(e => e.firstElementChild.id);
          return [document.documentElement.scrollWidth, innerWidth, over, tw, getComputedStyle(document.querySelector('#mq-kpis')).gridTemplateColumns.split(' ').length]; }""")
        if r[0] > r[1] + 1 or r[2] or r[3] or r[4] != 2:
            fail('semiprice', '휴대폰(%d) 가로 넘침·표 폭·카드 줄 %s' % (w, r))
        page.click('#mq-gk [data-gk="pc"]'); page.wait_for_timeout(200)
        r = page.evaluate("() => { const e = document.querySelector('#mq-gtbl').parentElement; return [e.scrollWidth, e.clientWidth, document.documentElement.scrollWidth, innerWidth]; }")
        if r[0] > r[1] + 1 or r[2] > r[3] + 1:
            fail('semiprice', '휴대폰(%d) 그래픽카드 표 폭 %s' % (w, r))
        page.click('#mq-gk [data-gk="ai"]'); page.wait_for_timeout(100)
    page.set_viewport_size({'width': 1440, 'height': 900})
    for t in [t for t, u_ in errs if not ignorable(t, u_)][:3]:
        fail('semiprice', '콘솔 오류: ' + t[:200])
    if not local:   # 자료 신선도 (tests/semiprice_test.py --fresh 와 같은 기준)
        today = _dt.date.today()
        lag = (today - _dt.date.fromisoformat(G['dram']['asof'][:10])).days
        if lag > 12:
            fail('semiprice', 'D램 현물가 기준 %s — %d일 동안 갱신되지 않음 (update-semiprice 워크플로 확인)' % (G['dram']['asof'], lag))
        lag = (today - _dt.date.fromisoformat(D['stk']['asof'])).days
        if lag > 6:
            fail('semiprice', '주가 기준 %s — %d일 동안 갱신되지 않음' % (D['stk']['asof'], lag))
        lag = (today - _dt.date.fromisoformat(D['bok']['asof'] + '-01')).days
        if lag > 100:
            fail('semiprice', '한국은행 수출물가 %s — %d일 동안 갱신되지 않음' % (D['bok']['asof'], lag))
        g_ = D.get('gpu') or {}
        if (today - _dt.date.fromisoformat((g_.get('ai') or {}).get('asof') or '2000-01-01')).days > 15:
            fail('semiprice', 'GPU 대여가 %s 주 — 15일 넘게 갱신되지 않음' % (g_.get('ai') or {}).get('asof'))
        if (today - _dt.date.fromisoformat((g_.get('pc') or {}).get('asof') or '2000-01-01')).days > 6:
            fail('semiprice', '그래픽카드 최저가 %s — 6일 넘게 갱신되지 않음' % (g_.get('pc') or {}).get('asof'))


def semis_check(page, base, fail, errs, ignorable):
    """[SEMIS] SOX와 NYSE 반도체 지수 분석 (/semiconductor-index/) — 화면 흐름 SEMIS_JS · 주소 #v= 로 바로 열기 · 휴대폰 넘침 · 콘솔 오류 · 자료 갱신 멈춤"""
    errs.clear()
    data_lag_check(base, fail, 'semis', 'data/semis/summary.json', ['soxx', 'soxq'])
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(base + 'semiconductor-index/', wait_until='load'); page.wait_for_timeout(800)
    if not base.startswith('http://localhost') and not base.startswith('http://127.'):   # 실사이트: 진짜 Worker /qs 로 실시간 시세를 받는지 (로컬은 Worker 를 막음)
        q = page.evaluate("""async () => { const W = ms => new Promise(r => setTimeout(r, ms)); for (let i = 0; i < 200 && !(window.SMdebug && SMdebug.LV.q); i++) await W(100);
          const q = window.SMdebug && SMdebug.LV.q; if (!q) return null; const v = Object.values(q); return [v.length, v.filter(x => x && x.rp > 0 && x.d).length, SMdebug.LV.err]; }""")
        if not q or q[1] < q[0] - 3 or q[0] < 30:
            fail('semis', '실시간 시세(Worker /qs)를 받지 못함: %s' % q)
    for t in page.evaluate(SEMIS_JS):
        if not t['ok']:
            fail('semis', '%s%s' % (t['name'], (' — ' + str(t.get('info'))[:300]) if t.get('info') else ''))
    page.goto(base + 'semiconductor-index/#v=soxq-pe&r=3', wait_until='load')
    r = page.evaluate("""async () => { const W = ms => new Promise(r => setTimeout(r, ms)); for (let i = 0; i < 100 && !(window.SMdebug && SMdebug.S.ch.pe); i++) await W(100);
      const S = SMdebug.S; return [S.v, S.rng, !document.getElementById('sm-pe').hidden, document.querySelector('#sm-tabs .sm-tab.on').dataset.v]; }""")
    if r != ['soxq-pe', '3', True, 'soxq-pe']:
        fail('semis', '주소 #v=soxq-pe&r=3 로 열면 그 보기·기간이어야 함: %s' % r)
    for w in (360, 768):
        page.set_viewport_size({'width': w, 'height': 800}); page.wait_for_timeout(300)
        for v in ('soxx-fin', 'soxq-pe'):
            o = page.evaluate("""async (v) => { const W = ms => new Promise(r => setTimeout(r, ms)); const b = document.querySelector('#sm-tabs [data-v="' + v + '"]'); b.click();
              for (let i = 0; i < 60 && !(v.endsWith('fin') ? SMdebug.S.ch.m_rev : SMdebug.S.ch.pe); i++) await W(100); await W(200);
              return [document.documentElement.scrollWidth, innerWidth]; }""", v)
            if o[0] > o[1] + 1:
                fail('semis', '휴대폰·태블릿(%d) %s 화면 가로 넘침 %s' % (w, v, o))
    for t in [t for t, u in errs if not ignorable(t, u)][:3]:
        fail('semis', '콘솔 오류: ' + t[:200])
    page.set_viewport_size({'width': 1440, 'height': 900})


def data_lag_check(base, fail, tag, path, keys, limit=2):
    """자료 화면 갱신이 멈췄는지 — 자료 마지막 날짜가 SPY 마지막 거래일(data/etfcagr.json · 시세 봇이 하루 여러 번 갱신)보다 limit 거래일 넘게 늦으면 실패
    · 2026-12-06: 나스닥 100·S&P 500 지수 분석 자료가 12-03 부터 자료 검사(PER 상한)에 막혀 갱신이 멈췄는데 아무 검사도 못 잡음 → 추가
    · limit 2 = GitHub 정기 실행이 하루 가까이 늦어도(12-02 실제 19시간) 실패로 보지 않는 여유"""
    try:
        rd = lambda u: json.loads(urllib.request.urlopen(urllib.request.Request(base + u + '?t=%d' % time.time(), headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8'))
        sm, ec = rd(path), rd('data/etfcagr.json')
        spy = ec['series']['SPY']; n = spy['d0']; days = [n]
        for x in spy['dd']:
            n += x; days.append(n)
        last = _dt.date(1970, 1, 1) + _dt.timedelta(days=days[-1])
        ds = [sm[k]['date'] for k in keys if isinstance(sm.get(k), dict) and sm[k].get('date')]
        if len(ds) != len(keys):
            return fail(tag, '%s 에 날짜(date) 없음: %s' % (path, keys))
        d0 = min(ds)
        lag = sum(1 for x in days if (_dt.date(1970, 1, 1) + _dt.timedelta(days=x)).isoformat() > d0)
        if lag > limit:
            fail(tag, '자료 갱신이 멈춤 — %s 마지막 날짜 %s 가 SPY 마지막 거래일 %s 보다 %d거래일 늦음(Actions 갱신 작업 실패 확인)' % (path, d0, last.isoformat(), lag))
    except Exception as e:
        fail(tag, '자료 날짜를 읽지 못함(%s): %s' % (path, e))


# 자동 갱신 자료마다 'updated' 가 이 날수보다 오래되면 갱신이 멈춘 것 (2026-10-20~12-22 실제 가장 긴 간격 + 연휴 여유)
FRESH_DAYS = {'market': 2, 'earnings': 2, 'rates': 3, 'fedind': 3, 'whatif': 3, 'history': 3, 'apt_rank': 3, 'dxy': 4, 'etfdiv': 5, 'muhan_bt': 5, 'compare': 6, 'etfcagr': 6, 'crash': 6, 'levdecay': 6,
              'mcap': 6, 'semiprice': 6, 'etf_list': 6, 'usdkrw': 7, 'home': 11, 'realty': 11, 'dollar_hist': 16}


def ins_page_check(page, base, fail):
    """연봉 실수령액·건강보험료 계산기 — 새해가 되면 그 해 요율·문구로 저절로 바뀌는지(화면 시계를 2026-12-31 · 2027-01-01 한국 시간으로 맞춰 봄)"""
    for day, y, pen, ltc, ltcr in (('2026-12-31T14:00:00Z', '2026', '4.75%', '0.9448%', '13.14%'), ('2026-12-31T16:00:00Z', '2027', '5%', '0.9994%', '13.90%')):
        pg = page.context.new_page()
        try:
            pg.clock.set_fixed_time(_dt.datetime.fromisoformat(day.replace('Z', '+00:00')))
            pg.goto(base + 'salary/', wait_until='load'); pg.wait_for_timeout(500)
            r = pg.evaluate("() => ({ t: [...document.querySelectorAll('#sal-table tr')].map(x => x.innerText.replace(/\\s+/g, ' ')), n: document.querySelector('#page-salary .fc-notice').innerText.split('\\n')[0] })")
            if not (pen in r['t'][0] and ltc in r['t'][2] and ltcr in r['t'][2] and r['n'].startswith('※ %s년 기준: 국민연금 %s(근로자 %s)' % (y, '9.5%' if y == '2026' else '10%', pen))):
                fail('salary', '%s 연봉 계산기 요율·문구 이상: %s · %s' % (y, r['t'][:3], r['n'][:120]))
            pg.goto(base + 'health/', wait_until='load'); pg.wait_for_timeout(500)
            r = pg.evaluate("() => { document.getElementById('h-salary').value = '4800'; const b = document.querySelector('#h-salary-units .unit-btn[onclick*=man]'); if (b) hSetUnit('h-salary', 'man', b); document.getElementById('h-salary').value = '4800'; calcHealth();"
                            " const g = i => document.getElementById(i).textContent; return { h: g('h-w-health'), l: g('h-w-ltc'), s: g('h-w-ltc-sub'), sub: document.querySelector('#page-health .subtitle').textContent, note: document.querySelector('#page-health').innerText }; }")
            want = ('143,800원', '18,890원' if y == '2026' else '19,980원')      # 월 400만원 × 7.19% ÷ 2 · × (장기요양 ÷ 7.19)
            if (r['h'], r['l']) != want or ltcr not in r['s'] or not r['sub'].startswith(y + '년 기준') or ('2026년 고시 금액' in r['note']) != (y == '2027'):
                fail('health', '%s 건강보험료 계산기 이상: %s (기대 %s)' % (y, {k: r[k] for k in ('h', 'l', 's', 'sub')}, want))
        except Exception as e:
            fail('salary', '%s 4대보험 계산기 검사 실행: %s' % (y, str(e)[:200]))
        finally:
            pg.close()


def fresh_check(base, fail, now=None):
    """자료 파일의 마지막 갱신 시각 — 2026-11-26~12-22 '전세계 금리'가 26일 동안 멈췄는데(한국 2027년 회의 일정 하나가 비어 저장이 막힘) 어떤 검사도 알리지 못함 → 추가"""
    now = now or time.time()
    for k, lim in FRESH_DAYS.items():
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(base + 'data/%s.json?t=%d' % (k, now), headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8'))
            u = _dt.datetime.fromisoformat(d['updated'].replace('Z', '+00:00')).timestamp()
        except Exception as e:
            fail('fresh', 'data/%s.json 의 갱신 시각을 읽지 못함: %s' % (k, str(e)[:120])); continue
        if k == 'etfdiv':      # 월분배 달력의 확정 공시 — 매달 두 번(중순·월말) 나옴 · 현재가는 날마다 바뀌어 파일은 새것이어도 공시만 멈출 수 있음(2026-11-12~12-23 KIND 검색 방식이 바뀌어 0건)
            ann = max([e.get('ann') or '' for e in d.get('events') or []] or [''])[:10] or '1970-01-01'
            age = now / 86400 - _dt.date.fromisoformat(ann).toordinal() + _dt.date(1970, 1, 1).toordinal()
            if age > 24:
                fail('fresh', 'ETF 월분배 달력의 마지막 분배금 공시가 %s (%.0f일 전) — 공시 읽기가 멈춘 것' % (ann, age))
        if k == 'fedind':      # 주마다 나오는 실업수당 청구 — 파일은 날마다 새로 써져도 이 지표만 멈출 수 있음(2026-11-26~12-23 노동부가 서버 접속을 막음)
            last = ((d.get('ind') or {}).get('claims') or {}).get('s') or [['1970-01-01']]
            age = now / 86400 - _dt.date.fromisoformat(last[-1][0]).toordinal() + _dt.date(1970, 1, 1).toordinal()
            if age > 21:
                fail('fresh', '연준 지표의 실업수당 청구가 %s 주에서 멈춤 (%.0f일 전)' % (last[-1][0], age))
        if now - u > lim * 86400:
            fail('fresh', '자료 갱신이 멈춤 — data/%s.json 마지막 갱신 %s (%.0f일 전 · 한도 %d일) → 이 자료의 Actions 작업 실패 확인' % (k, d['updated'], (now - u) / 86400, lim))


def usidx_check(page, base, fail, errs, ignorable):
    """[USIDX] NASDAQ 100과 S&P500 지수 분석 (/nasdaq100-sp500-index/) — 화면 흐름 USIDX_JS · 주소 #v= 로 바로 열기 · 휴대폰 넘침 · 콘솔 오류
    · 실사이트: 진짜 Worker /qs 로 두 바구니(약 520종목) 실시간 시세를 받는지 · 자료 갱신 멈춤(data_lag_check)"""
    errs.clear()
    data_lag_check(base, fail, 'usidx', 'data/usidx/summary.json', ['ndx', 'spx'])
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(base + 'nasdaq100-sp500-index/', wait_until='load'); page.wait_for_timeout(800)
    if not base.startswith('http://localhost') and not base.startswith('http://127.'):
        q = page.evaluate("""async () => { const W = ms => new Promise(r => setTimeout(r, ms)); for (let i = 0; i < 300 && !(window.UXdebug && UXdebug.LV.q); i++) await W(100);
          const q = window.UXdebug && UXdebug.LV.q; if (!q) return null; const v = Object.values(q); return [v.length, v.filter(x => x && x.rp > 0 && x.d).length, UXdebug.LV.err, UXdebug.lvSyms().length]; }""")
        if not q or q[0] < q[3] - 15 or q[1] < q[0] - 15:
            fail('usidx', '실시간 시세(Worker /qs)를 받지 못함(받은 수·값 있는 수·오류·요청 수): %s' % q)
    for t in page.evaluate(USIDX_JS):
        if not t['ok']:
            fail('usidx', '%s%s' % (t['name'], (' — ' + str(t.get('info'))[:300]) if t.get('info') else ''))
    page.goto(base + 'nasdaq100-sp500-index/#v=spx-pe&r=3', wait_until='load')
    r = page.evaluate("""async () => { const W = ms => new Promise(r => setTimeout(r, ms)); for (let i = 0; i < 150 && !(window.UXdebug && UXdebug.S.ch.pe); i++) await W(100);
      const S = UXdebug.S; return [S.v, S.rng, !document.getElementById('ux-pe').hidden, document.querySelector('#ux-tabs .sm-tab.on').dataset.v]; }""")
    if r != ['spx-pe', '3', True, 'spx-pe']:
        fail('usidx', '주소 #v=spx-pe&r=3 로 열면 그 보기·기간이어야 함: %s' % r)
    for w in (360, 768):
        page.set_viewport_size({'width': w, 'height': 800}); page.wait_for_timeout(300)
        for v in ('ndx-fin', 'spx-fin', 'spx-pe'):
            o = page.evaluate("""async (v) => { const W = ms => new Promise(r => setTimeout(r, ms)); const b = document.querySelector('#ux-tabs [data-v="' + v + '"]'); b.click();
              for (let i = 0; i < 100 && !(v.endsWith('fin') ? UXdebug.S.ch.m_rev : UXdebug.S.ch.pe); i++) await W(100); await W(200);
              return [document.documentElement.scrollWidth, innerWidth]; }""", v)
            if o[0] > o[1] + 1:
                fail('usidx', '휴대폰·태블릿(%d) %s 화면 가로 넘침 %s' % (w, v, o))
    for t in [t for t, u in errs if not ignorable(t, u)][:3]:
        fail('usidx', '콘솔 오류: ' + t[:200])
    page.set_viewport_size({'width': 1440, 'height': 900})


def earn_check(page, base, fail, errs, ignorable):
    errs.clear()
    if base.startswith('http://127.0.0.1') or base.startswith('http://localhost'):
        d = json.load(open(os.path.join(ROOT, 'data', 'earnings.json'), encoding='utf-8'))
        dk = json.load(open(os.path.join(ROOT, 'data', 'earnings_kr.json'), encoding='utf-8'))
        du = json.load(open(os.path.join(ROOT, 'data', 'earnings_us.json'), encoding='utf-8'))
        earn_data_check(fail, d)
        miss = [r['c'] for r in d['kr'] if not (dk['co'].get(r['c']) or {}).get('fin')] + [r['s'] for r in d['us'] if not (du['co'].get(r['s']) or {}).get('fin')]
        if len(miss) > 20: fail('earn', '재무표 없는 기업 %d개: %s' % (len(miss), miss[:10]))
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(base + 'earnings-calendar/', wait_until='load'); page.wait_for_timeout(600)
    page.evaluate("() => { try { localStorage.removeItem('er-fav'); } catch (e) {} }")
    r = page.evaluate("""async () => {
      for (let i = 0; i < 60 && !(window.ERdebug && ERdebug.S.d); i++) await new Promise(r => setTimeout(r, 200));
      if (!window.ERdebug || !ERdebug.S.d) return { none: true };
      const D = ERdebug.S.d, $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
      const out = { kr0: D.kr[0].c, kr0n: D.kr[0].n, kr: D.kr.length, us: D.us.filter(x => !x.x).length, soxN: D.us.filter(x => x.sox).length, cells: $$('#er-cal .er-day').length, rows: $$('#er-body tr[data-key]').length,
        kpi: ['er-k-today', 'er-k-week', 'er-k-next', 'er-k-last'].map(id => document.getElementById(id).textContent),
        tips: [...new Set([...document.documentElement.innerHTML.matchAll(/data-tip="([a-z]+)"/g)].map(m => m[1]))],
        terms: $$('#er-gloss details.er-term').map(x => x.id), keyterms: $$('#er-gloss details.er-term.er-key').length,
        kst1: ERdebug.nyToKst('2026-10-29', 16, 5), kst2: ERdebug.nyToKst('2026-11-02', 16, 5), kst3: ERdebug.nyToKst('2027-03-15', 7, 0) };
      /* 시장 선택 · 날짜 선택 */
      $('#page-earn .er-mk [data-mk="us"]').click(); await new Promise(r => setTimeout(r, 50));
      out.usOnly = $$('#er-body tr[data-key]').every(tr => tr.dataset.key.startsWith('us-')) && $$('#er-body tr[data-key]').length > 0;
      $('#page-earn .er-mk [data-mk="all"]').click();
      $('#page-earn .er-mode [data-mode="all"]').click(); await new Promise(r => setTimeout(r, 50));
      out.allTitle = $('#er-list-t').textContent;
      out.allRows = $$('#er-body tr[data-key]').length;
      const keys1 = $$('#er-body tr[data-key]').map(t => t.dataset.key);
      out.pgBtns = $$('#er-pager .er-pg').map(b => b.textContent); out.pgInfo = ($('#er-pager .er-pg-info') || {}).textContent || '';
      /* 쪽 번호 입력으로 이동 · 다음 쪽 단추 · 마지막 쪽 */
      $('#er-pg-in').value = '3'; $('#er-pg-btn').click(); await new Promise(r => setTimeout(r, 50));
      out.p3 = { page: ERdebug.S.page, rows: $$('#er-body tr[data-key]').length, cur: ($('#er-pager .er-pg.on') || {}).textContent, info: $('#er-pager .er-pg-info').textContent,
                 overlap: $$('#er-body tr[data-key]').some(t => keys1.indexOf(t.dataset.key) >= 0) };
      $('#er-pg-in').value = '999'; $('#er-pg-in').dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true })); await new Promise(r => setTimeout(r, 50));
      out.pLast = { page: ERdebug.S.page, rows: $$('#er-body tr[data-key]').length };
      $('#er-pager [aria-label="첫 쪽"]').click(); await new Promise(r => setTimeout(r, 50)); out.pFirst = ERdebug.S.page;
      /* 목록 안 국내/미국 나눠 보기 */
      const lmk = mk => { [...document.querySelectorAll('#er-list-card .er-mk .chart-tab')].find(b => b.dataset.mk === mk).click(); };
      lmk('kr'); await new Promise(r => setTimeout(r, 50));
      out.lkr = { rows: $$('#er-body tr[data-key]').length, allKr: $$('#er-body tr[data-key]').every(t => t.dataset.key.startsWith('kr-')), info: $('#er-pager .er-pg-info').textContent,
                  calSync: ($('#page-earn .card .er-mk .chart-tab.active') || {}).dataset.mk };
      lmk('us'); await new Promise(r => setTimeout(r, 50));
      out.lus = $$('#er-body tr[data-key]').length > 0 && $$('#er-body tr[data-key]').every(t => t.dataset.key.startsWith('us-'));
      /* 필라델피아 반도체(SOX)만: 전체 기업 보기에서 구성 종목 수 그대로 · 미국 100 보기에는 TOP 100 밖 종목 없음 */
      $('#page-earn .er-mode [data-mode="all"]').click(); lmk('sox'); await new Promise(r => setTimeout(r, 50));
      out.lsox = { keys: $$('#er-body tr[data-key]').map(t => t.dataset.key), title: $('#er-list-t').textContent, info: $('#er-pager .er-pg-info').textContent,
                   flags: $$('#er-body tr[data-key]').every(t => !!t.querySelector('.er-sox')), cal: $$('#er-cal .er-ev').length };
      lmk('us'); out.usNoX = $$('#er-body tr[data-key]').every(t => !(D.us.find(x => 'us-' + x.s === t.dataset.key) || {}).x);
      lmk('all'); $('#page-earn .er-mode [data-mode="up"]').click();
      /* 목록 검색칸 */
      const ls = $('#er-lsearch'); ls.value = D.kr[0].n; ls.dispatchEvent(new Event('input', { bubbles: true })); await new Promise(r => setTimeout(r, 50));
      out.lsearch = { keys: $$('#er-body tr[data-key]').map(t => t.dataset.key), sync: $('#er-search').value, title: $('#er-list-t').textContent };
      ls.value = 'AAPL'; ls.dispatchEvent(new Event('input', { bubbles: true })); await new Promise(r => setTimeout(r, 50));
      out.lsearch2 = $$('#er-body tr[data-key]').map(t => t.dataset.key);
      ls.value = ''; ls.dispatchEvent(new Event('input', { bubbles: true }));
      $('#page-earn .er-mode [data-mode="up"]').click();
      const day = $$('#er-cal .er-day').find(b => b.querySelector('.er-ev'));
      if (day) { day.click(); await new Promise(r => setTimeout(r, 50));
        const ds = day.dataset.d; out.dayOk = $$('#er-body tr[data-key]').length > 0 && $('#er-list-t').textContent.indexOf('실적발표') >= 0 && !$('#er-filter').hidden;
        out.dayRows = $$('#er-body tr[data-key]').map(tr => tr.querySelector('.er-c-d b').textContent);
        $('#er-unsel').click(); }
      /* 관심 기업 */
      const fb = $('#er-body .er-fav'); const fk = fb && fb.dataset.fav; fb && fb.click();
      out.fav = JSON.parse(localStorage.getItem('er-fav') || '[]'); $('#er-favonly').click(); await new Promise(r => setTimeout(r, 50));
      out.favRows = $$('#er-body tr[data-key]').map(t => t.dataset.key); $('#er-favonly').click(); out.favKey = fk;
      /* 기업 상세: 국내 1위 · 미국 1위 */
      out.modal = [];
      for (const key of ['kr-' + D.kr[0].c, 'us-' + D.us[0].s]) {
        ERdebug.openCo(key);
        for (let i = 0; i < 60 && !$('#er-m-body .er-ft, #er-m-body .er-unit:not(:empty)'); i++) await new Promise(r => setTimeout(r, 200));
        for (let i = 0; i < 40 && /불러오는 중/.test($('#er-m-body').textContent); i++) await new Promise(r => setTimeout(r, 200));
        const m = { key, open: !$('#er-modal').hidden, hash: location.hash, kc: $$('#er-m-body .er-kc').length, pc: $$('#er-m-body .er-pc').length,
          ftRows: $$('#er-m-body .er-ft tbody tr:not(.grp)').length, keyRows: $$('#er-m-body .er-ft tr.key').length, cols: $$('#er-m-body .er-ft thead th').length - 1,
          eCols: $$('#er-m-body .er-ft thead th.e').length, next: ($('#er-m-body .er-m-next') || {}).textContent || '' };
        $('#er-m-body [data-ftab="y"]').click(); await new Promise(r => setTimeout(r, 50));
        m.yRows = $$('#er-m-body .er-ft tbody tr:not(.grp)').length;
        const tip = $('#er-m-body [data-tip="fcf"]'); if (tip) { tip.click(); m.tip = (($('#er-m-body tr.tip') || {}).textContent || '').slice(0, 30); }
        $('#er-m-body [data-ftab="q"]').click();
        document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })); await new Promise(r => setTimeout(r, 50));
        m.closed = $('#er-modal').hidden && !/co=/.test(location.hash);
        out.modal.push(m);
      }
      return out; }""")
    if r.get('none'):
        fail('earn', '자료를 불러오지 못함(ERdebug.S.d 없음)'); return
    if r['kr'] < 90 or r['us'] < 90: fail('earn', '화면 기업 수 국내 %d · 미국 %d' % (r['kr'], r['us']))
    if r['cells'] not in (35, 42): fail('earn', '달력 칸 %d개' % r['cells'])
    if r['rows'] < 1: fail('earn', '다가오는 발표 목록이 비어 있음')
    if any(k in ('—', '') for k in r['kpi'][:2]): fail('earn', 'KPI 비어 있음: %s' % r['kpi'])
    miss = [t for t in r['tips'] if 'er-t-' + t not in r['terms']]
    if miss: fail('earn', '표의 용어 설명(data-tip)에 맞는 용어 사전 항목 없음: %s' % miss)
    if r['keyterms'] != 8: fail('earn', '★ 핵심 용어 %d개 (기대 8: 영업이익·FCF·부채비율·이자보상배율·ROE·ROIC·PER·EV/EBITDA)' % r['keyterms'])
    if r['kst1'] != '10/30(금) 05:05' or r['kst2'] != '11/3(화) 06:05' or r['kst3'] != '3/15(월) 20:00':
        fail('earn', '미국 → 한국 시간 변환(서머타임) 오류: %s · %s · %s' % (r['kst1'], r['kst2'], r['kst3']))
    if not r['usOnly']: fail('earn', '미국만 보기에 국내 기업이 섞임')
    tot = r['kr'] + r['us']; pages = -(-tot // 50); d_kr0, ls_name = r['kr0'], r['kr0n']
    if '전체 기업' not in r['allTitle'] or r['allRows'] != 50: fail('earn', '전체 기업 보기 이상: %s · %d줄 (한 쪽 50곳)' % (r['allTitle'], r['allRows']))
    if not r['pgBtns'] or r['pgBtns'][-1] != '»' or ('전체 %d곳 중 1~50번째' % tot) not in r['pgInfo']: fail('earn', '쪽 넘김 단추 이상: %s / %s' % (r['pgBtns'], r['pgInfo']))
    p3 = r['p3']
    if p3['page'] != 3 or p3['rows'] != min(50, tot - 100) or p3['cur'] != '3' or p3['overlap'] or ('101~' not in p3['info']): fail('earn', '쪽 번호 입력(3쪽) 이동 이상: %s' % p3)
    if r['pLast']['page'] != pages or r['pLast']['rows'] != tot - 50 * (pages - 1): fail('earn', '없는 쪽(999) 입력 → 마지막 쪽(%d)으로 가지 않음: %s' % (pages, r['pLast']))
    if r['pFirst'] != 1: fail('earn', '첫 쪽 단추 이상: %s' % r['pFirst'])
    if not r['lkr']['allKr'] or r['lkr']['rows'] != 50 or ('전체 %d곳' % r['kr']) not in r['lkr']['info'] or r['lkr']['calSync'] != 'kr': fail('earn', '목록 국내만 보기 이상: %s' % r['lkr'])
    if not r['lus']: fail('earn', '목록 미국만 보기 이상')
    ls_ = r['lsox']
    if len(ls_['keys']) != r['soxN'] or not all(k.startswith('us-') for k in ls_['keys']) or not ls_['flags'] or 'SOX' not in ls_['title'] or ('전체 %d곳' % r['soxN']) not in ls_['info']:
        fail('earn', '필라델피아 반도체(SOX)만 보기 이상: %d곳(기대 %d) · %s · %s' % (len(ls_['keys']), r['soxN'], ls_['title'], ls_['info']))
    if not r['usNoX']: fail('earn', '미국 100 보기에 TOP 100 밖 종목이 섞임')
    ls = r['lsearch']
    if not ls['keys'] or not all(k == 'kr-' + d_kr0 for k in ls['keys'][:1]) or ls['sync'] != ls_name or '검색' not in ls['title']: fail('earn', '목록 검색칸 이상: %s' % ls)
    if 'us-AAPL' not in r['lsearch2']: fail('earn', '목록 검색 AAPL 결과에 애플 없음: %s' % r['lsearch2'][:5])
    if not r.get('dayOk'): fail('earn', '달력 날짜 선택 → 목록 이상 (%s)' % r.get('dayRows'))
    if not r['favKey'] or r['fav'] != [r['favKey']] or r['favRows'] != [r['favKey']]: fail('earn', '관심 기업 저장·보기 이상: %s / %s' % (r['fav'], r['favRows']))
    for m in r['modal']:
        w = 'earn ' + m['key']
        if not m['open'] or m['hash'] != '#co=' + m['key']: fail(w, '상세가 안 열리거나 주소(#co=) 이상: %s' % m['hash'])
        if m['kc'] != 8 or m['pc'] != 3: fail(w, '★ 핵심 카드 %d(기대 8) · PER 카드 %d(기대 3)' % (m['kc'], m['pc']))
        if m['ftRows'] < 15 or m['keyRows'] < 6 or m['cols'] < 5: fail(w, '분기 표 이상: 행 %d · ★행 %d · 열 %d' % (m['ftRows'], m['keyRows'], m['cols']))
        if m['eCols'] < 1: fail(w, '분기 표에 예상(E) 열이 없음')
        if m['yRows'] < 12: fail(w, '연간 표 행 %d' % m['yRows'])
        if '잉여현금흐름' not in (m.get('tip') or '') and '설비투자' not in (m.get('tip') or ''): fail(w, '표 행 설명(?)이 안 나옴: %r' % m.get('tip'))
        if '다음 실적발표' not in m['next']: fail(w, '다음 발표 상자 이상: %s' % m['next'][:60])
        if not m['closed']: fail(w, 'Esc 로 닫히지 않음')
    # 주소로 바로 열기 + 휴대폰 폭 상세 화면 넘침
    page.set_viewport_size({'width': 360, 'height': 780})
    page.goto(base + 'earnings-calendar/#co=us-AAPL', wait_until='load'); page.wait_for_timeout(2500)
    q = page.evaluate("""() => ({ open: !document.getElementById('er-modal').hidden, name: (document.getElementById('er-m-name') || {}).textContent || '',
        sw: document.documentElement.scrollWidth, vw: innerWidth,
        box: (b => b ? Math.round(b.getBoundingClientRect().right) : 0)(document.querySelector('.er-modal-box')) })""")
    if not q['open'] or 'AAPL' not in q['name']: fail('earn', '#co=us-AAPL 주소로 상세가 안 열림 (%s)' % q['name'][:40])
    if q['sw'] > q['vw'] + 1 or q['box'] > q['vw'] + 1: fail('earn', '360px 상세 화면 가로 넘침 (문서 %d · 상자 %d · 화면 %d)' % (q['sw'], q['box'], q['vw']))
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.evaluate("() => { try { localStorage.removeItem('er-fav'); } catch (e) {} }")
    for t in [t for t, u in errs if not ignorable(t, u)][:3]:
        fail('earn', '콘솔 오류: ' + t[:200])


IDX_KEYS = ['nasdaq', 'nasdaq100', 'dowjones', 'sp500', 'sox', 'djsemi', 'kospi', 'kospi200', 'kosdaq', 'n225', 'topix', 'sse',
            'csi300', 'szse', 'chinext', 'star50', 'hsi', 'hscei', 'hstech', 'taiex']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', help='검사할 사이트 주소 (기본: 저장소 루트를 임시 서버로)')
    ap.add_argument('--quick', action='store_true', help='화면 폭 4개만')
    ap.add_argument('--only', help='이 문자열이 들어간 경로만')
    ap.add_argument('--selftest', action='store_true', help='일부러 넘침·콘솔 오류를 넣어 검사가 잡아내는지 확인')
    ap.add_argument('--etf-audit', action='store_true', help='배포된 사이트의 ETF 차트 비교 기준·끝 가격을 실제 거래 가격과 대조 (--base 필요)')
    a = ap.parse_args()
    httpd = None
    base = a.base
    if not base:
        httpd, base = serve(ROOT)
    if not base.endswith('/'):
        base += '/'
    local = base.startswith('http://127.0.0.1') or base.startswith('http://localhost')
    if local:                          # [RAWDATA] 화면이 main 최신 자료 대신 이 저장소 data/ 를 받게
        global LOCAL_DATA
        LOCAL_DATA = os.path.join(ROOT, 'data')
    if a.etf_audit and local:
        print('--etf-audit 는 배포된 사이트 주소(--base)가 필요합니다 (로컬은 합성 자료라 실제 가격과 대조할 수 없음)'); sys.exit(2)

    cfg = json.load(open(os.path.join(ROOT, 'scripts', 'routes.json'), encoding='utf-8'))
    routes = cfg['routes']
    en = sorted(d for d in os.listdir(os.path.join(ROOT, 'en')) if os.path.isfile(os.path.join(ROOT, 'en', d, 'index.html')))
    learn = sorted(d for d in os.listdir(os.path.join(ROOT, 'learn')) if os.path.isfile(os.path.join(ROOT, 'learn', d, 'index.html'))) if os.path.isdir(os.path.join(ROOT, 'learn')) else []
    n_src = len([f for f in os.listdir(os.path.join(ROOT, 'content', 'learn')) if f.endswith('.html')]) if os.path.isdir(os.path.join(ROOT, 'content', 'learn')) else 0
    paths = [''] + [r['path'] + '/' for r in routes] + ['en/' + d + '/' for d in en] + (['learn/'] if learn or n_src else []) + ['learn/' + d + '/' for d in learn]
    if os.path.isfile(os.path.join(ROOT, 'content', 'books', 'books.json')):   # 자본가 서재(단계별 추천 도서 · scripts/build_books.py)
        paths.append('books/')
    if a.only:
        paths = [p for p in paths if a.only in p]
    widths = QUICK if a.quick else WIDTHS
    fails, t0 = [], time.time()

    def fail(where, what):
        fails.append('%s — %s' % (where or '/', what))
        print('  ✗ %s — %s' % (where or '/', what), flush=True)

    # 계정 자동 저장 키: 화면이 쓰는 /udata/<키> 가 Worker 허용 목록(UDATA_KEYS)에 모두 있어야 함 (없으면 로그인 사용자에게 '저장 실패')
    _src = open(os.path.join(ROOT, 'src', 'index.html'), encoding='utf-8').read()
    _ks = set(re.findall(r"/udata/([a-z0-9-]+)'", _src))
    _al = re.search(r"UDATA_KEYS = \[([^\]]*)\]", open(os.path.join(ROOT, 'worker', 'src', 'auth.js'), encoding='utf-8').read())
    _al = set(re.findall(r"'([a-z0-9-]+)'", _al.group(1))) if _al else set()
    for k in sorted(_ks - _al):
        fail('worker', '계정 저장 키 /udata/%s 가 worker/src/auth.js UDATA_KEYS 에 없음' % k)
    # 라오어 공식 카페 글 번호: 사용자가 준 원문 PDF 머리글 주소(cafes/30372164/articles/<번호>)로 확인한 번호만 링크
    #   (㉑ 처음 배포 때 '<번호>?menuid' 의 '?' 를 '2' 로 잘못 읽어 끝에 2가 붙은 번호 8개를 링크했던 것을 바로잡으며 추가)
    CAFE_OK = {7398, 10092, 10792, 15158, 21554, 21650, 23962, 25600, 27906, 31450, 35632, 36050, 36602, 36699, 36924, 41720, 42247,
               46445, 48743, 48765, 51593, 52930, 53077, 55636, 59826, 59921, 64842, 66627, 67080, 77247, 79251, 79263, 79264, 79277, 85652,   # 무한매수법
               30918, 38944, 38945, 38947, 39070, 41908, 45493, 48851, 53752, 54744, 55637, 66498, 67082, 78505, 82129}                          # VR
    for _id in sorted(set(int(x) for x in re.findall(r'cafe\.naver\.com/infinitebuying/(\d+)', _src)) - CAFE_OK):
        fail('src', '라오어 카페 글 번호 %d 이(가) 원문 PDF 로 확인한 목록(CAFE_OK)에 없음' % _id)
    # window.fcRegister 를 부르는 모듈은 정의([FC-UI]) 뒤에 있어야 함 — 앞에 두면 공용 스크립트가 거기서 멈춰 모든 페이지가 깨짐
    _def = _src.find('window.fcRegister = function')
    for _m in re.finditer(r"window\.fcRegister\('([a-z0-9]+)'", _src):
        if _def < 0 or _m.start() < _def:
            fail('src', "window.fcRegister('%s') 호출이 정의보다 앞에 있음 (스크립트 전체가 멈춤)" % _m.group(1))

    # 무한매수법 버전 엔진 (원문 숫자·V4 동등성·기록 다시 계산·양도세) — node 가 있으면
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'muhan_ver_test.js')], capture_output=True, text=True, timeout=300)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'muhan_ver_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('muhan', '버전 엔진 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:400])
    # 4대보험 요율(연도별 표)·10원 미만 버림 = 정수 계산과 대조 — node 가 있으면
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'ins_test.cjs')], capture_output=True, text=True, timeout=120)
        print('\n'.join(l for l in _r.stdout.strip().splitlines() if l.startswith(('경고', 'ins_test'))) or 'ins_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('salary', '4대보험 계산 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:400])
    # 72루틴 시작일별 연평균 수익률·최대 낙폭 분포([T72-DIST] R72D — 순수 함수·카드 계산과 같음·문서 숫자 대조·나눠 실행·화면 문자열) — node 가 있으면
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'r72dist_test.js')], capture_output=True, text=True, timeout=300)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'r72dist_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('72', '시작일별 분포 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:400])
    # Worker ETF 실제 가격 경로(야후 줄 변환·네이버 일별 시세 쪽 찾기) 단독 확인 — node 가 있으면
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'worker_etf_test.mjs')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'worker_etf_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('worker', 'ETF 실제 가격 경로 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:300])
    # Worker 72루틴 PC 생존 감시(/hb · 알림 대상 암호화 · 놓친 주문 시각 알림 · 두 PC 경고) 단독 확인 — node 가 있으면
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'worker_hb_test.mjs')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'worker_hb_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('worker', '생존 감시(/hb) 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:300])
    # Worker 72루틴 PC 여러 대(/grp · 주문 권한 한 대만 · 이어받기 · 공유 상태 ver · 토큰·비밀값) 단독 확인 — node 가 있으면
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'worker_grp_test.mjs')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'worker_grp_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('worker', 'PC 여러 대(/grp) 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:300])
    # Worker SNS 자동 게시(/sns · 관리자만 · 연결 OAuth · 영상 조각·공개 주소 Range · 유튜브·인스타·스레드·페이스북 게시 단계 · 한 번만) 단독 확인 — node 가 있으면
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'worker_sns_test.mjs')], capture_output=True, text=True, timeout=300)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'worker_sns_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('worker', 'SNS 자동 게시(/sns) 검사 실패: ' + (' | '.join(l.strip() for l in _r.stdout.splitlines() if '✗' in l) or _r.stderr.strip())[:300])

    # Worker D1 읽기 줄이기(2026-12-01 Cloudflare D1 하루 읽기 한도 경고) — cache 접두어 정리가 기본 키 색인을 탐(LIKE 로 표 전체를 훑지 않음) ·
    #   디코딩 뉴스 삭제(뉴스 표 지움 · /news 410 · 1분 cron 없음) — 진짜 SQLite(node:sqlite)
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'worker_cache_prefix_test.mjs')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'worker_cache_prefix_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('worker', 'D1 읽기 줄이기(cache 접두어 · 뉴스 삭제) 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stdout.strip()[-200:] or _r.stderr.strip())[:300])

    # Worker 건의 게시판(/board · 읽기·쓰기·고치기·지우기·공감·댓글·처리 상태·비밀글·닉네임 가림·횟수 제한·탈퇴 삭제) 단독 확인 — 진짜 SQLite(node:sqlite)
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'worker_board_test.mjs')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'worker_board_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('worker', '건의 게시판(/board) 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stdout.strip()[-200:] or _r.stderr.strip())[:300])

    # Worker 방문자 수(/hit · 네이버 애널리틱스 기준 — 브라우저마다 하루 1번 · 남용 한도 · 봇 제외 · 해시만 저장) 단독 확인 — 진짜 SQLite(node:sqlite)
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'worker_visit_test.mjs')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'worker_visit_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('worker', '방문자 수(/hit) 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:300])

    # [STRATSIM] 투자전략 시뮬레이터 계산(고정 구간 기준값 — 원본과 대조 끝난 엔진) · 과최적화 탐색기 자료(행 수 · 다시 계산 일치) — node 가 있으면
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'stratsim_test.cjs')], capture_output=True, text=True, timeout=300)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'stratsim_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('stratsim', '계산·탐색기 자료 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:400])

    # [SMA200-ENG] SMA 200 백테스트 엔진 — 투자전략 시뮬레이터와 끝 금액 차이 0(무작위 조건·기간 700번) · 실전·양도세 독립 검산 250번 · 자료·프리셋 — node 가 있으면
    if not a.etf_audit and shutil.which('node'):
        _r = subprocess.run(['node', os.path.join(ROOT, 'tests', 'sma200_test.cjs')], capture_output=True, text=True, timeout=300)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'sma200_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('sma200', '엔진 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:400])

    # [STRATSIM] 시뮬레이터 분배금 자료(data/stratsim/divs.csv · 원천징수 15%·양도세 원가 — 2026-11-28): 야후 분배금 읽기·파일 쓰기(가짜 응답) · 지금 파일 모양 — 네트워크 없이
    if not a.etf_audit:
        _r = subprocess.run([sys.executable, os.path.join(ROOT, 'tests', 'stratsim_divs_test.py')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'stratsim_divs_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('stratsim', '분배금 자료 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:400])

    # 실적발표 캘린더: 야후가 늦은 미국 실적을 나스닥 달력 값으로 먼저(nq_merge) — 네트워크 없이
    if not a.etf_audit:
        _r = subprocess.run([sys.executable, os.path.join(ROOT, 'tests', 'earn_nq_test.py')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'earn_nq_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('earn', '나스닥 잠정 실적(nq_merge) 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:300])

    # [RATES] 전세계 금리: data/rates.json 형식·결정 기록 = 금리 흐름·알려진 결정 · 계산 함수 — 네트워크 없이
    if not a.etf_audit:
        _r = subprocess.run([sys.executable, os.path.join(ROOT, 'tests', 'rates_test.py')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'rates_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('rates', '전세계 금리 자료 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:400])

    # [FEDIND] 연준 금리 결정 지표: data/fedind.json 형식·값 범위·SEP·점도표 중앙값·선물 · 읽기·계산 함수 — 네트워크 없이
    if not a.etf_audit:
        _r = subprocess.run([sys.executable, os.path.join(ROOT, 'tests', 'fedind_test.py')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'fedind_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('fedind', '연준 지표 자료 검사 실패: ' + (' | '.join(l for l in _r.stdout.splitlines() if l.startswith('FAIL')) or _r.stderr.strip())[:400])

    # [CRASH] 증시 대폭락: 판정 함수(지그재그·묶기·저점·회복·조정) · PER 계산 · data/crash.json = 일별 파일로 다시 계산 · 알려진 폭락 — 네트워크 없이
    if not a.etf_audit:
        _r = subprocess.run([sys.executable, os.path.join(ROOT, 'tests', 'crash_test.py')], capture_output=True, text=True, timeout=300)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'crash_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('crash', '증시 대폭락 자료 검사 실패: ' + (' | '.join(l.strip() for l in _r.stdout.splitlines() if l.strip().startswith('실패')) or _r.stderr.strip())[:400])

    # [LEVDECAY] 레버리지 ETF 변동성 잠식: 모형 맞추기·금리 이어 붙이기 함수 · data/levdecay.json = 같은 자료로 다시 맞춘 값 · 모형 정확도 — 네트워크 없이
    if not a.etf_audit:
        _r = subprocess.run([sys.executable, os.path.join(ROOT, 'tests', 'levdecay_test.py')], capture_output=True, text=True, timeout=300)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'levdecay_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('levdecay', '레버리지 ETF 변동성 잠식 자료 검사 실패: ' + (' | '.join(l.strip() for l in _r.stdout.splitlines() if l.strip().startswith('실패')) or _r.stderr.strip())[:400])

    # [SEMIPRICE] 반도체 가격현황: 출처 화면 읽기(DRAMeXchange 첫 화면·고정거래가 JSON) · 합치기(같은 날 덮기·늦은 날 끼우기·이상 값 거부) · 출처 흉내 끝에서 끝까지 · data/semiprice.json 형식 — 네트워크 없이
    if not a.etf_audit:
        _r = subprocess.run([sys.executable, os.path.join(ROOT, 'tests', 'semiprice_test.py')], capture_output=True, text=True, timeout=180)
        print(_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else 'semiprice_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('semiprice', '반도체 가격현황 자료 검사 실패: ' + (' | '.join(l.strip() for l in _r.stdout.splitlines() if l.strip().startswith('✗')) or _r.stderr.strip())[:400])

    # [SEMIS] 반도체 지수 분석: data/semis/*.json 형식·기준일까지 = 파이프라인 게시본·기준일 뒤 PER = 가격 변화·기업 표·시가총액 단위 — 네트워크 없이
    if not a.etf_audit:
        _r = subprocess.run([sys.executable, os.path.join(ROOT, 'tests', 'semis_test.py')], capture_output=True, text=True, timeout=120)
        print(_r.stdout.strip().splitlines()[0] if _r.stdout.strip() else 'semis_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('semis', '반도체 지수 자료 검사 실패: ' + (' | '.join(l.strip() for l in _r.stdout.splitlines()[1:6]) or _r.stderr.strip())[:400])

    # [USIDX] 나스닥 100·S&P 500 지수 분석: data/usidx/*.json 형식·요약 = 일별 마지막 줄·구성 종목 표·기업 상세(기간 순서·중복 분기·시가총액 크기) — 네트워크 없이
    if not a.etf_audit:
        _r = subprocess.run([sys.executable, os.path.join(ROOT, 'tests', 'usidx_test.py')], capture_output=True, text=True, timeout=300)
        print(_r.stdout.strip().splitlines()[0] if _r.stdout.strip() else 'usidx_test: 출력 없음', flush=True)
        if _r.returncode != 0:
            fail('usidx', '나스닥 100·S&P 500 자료 검사 실패: ' + (' | '.join(l.strip() for l in _r.stdout.splitlines()[1:6]) or _r.stderr.strip())[:400])

    # 외부 광고·방문 분석 서버(일시 오류가 잦고 사이트 기능과 무관) — 실패해도 사이트 오류로 보지 않음
    THIRD = ('clarity.ms', 'bing.com', 'naver.com', 'naver.net', 'pstatic.net', 'googlesyndication', 'doubleclick',
             'google-analytics', 'googletagmanager', 'adtrafficquality', 'googleadservices', 'gstatic.com', 'kakao', 'withgoogle.com')

    def ignorable(msg_text, url):
        t = msg_text or ''
        if t.startswith('Failed to load resource'):   # 주소가 없는 브라우저 메시지 → 아래 응답 기록(주소 포함)으로 대신 판단
            return True
        if t.startswith('[Report Only]') or 'report-only Content Security Policy' in t:
            return True   # 광고 iframe(google.com)의 CSP '보고 전용' 위반 알림 — 아무것도 막지 않음 · Chromium 판마다 문구가 달라 둘 다 (2026-10 부터 간헐 발생)
        if not local:
            return False
        return ('workers.dev' in t or 'CORS' in t or 'ERR_FAILED' in t or 'ERR_NAME_NOT_RESOLVED' in t
                or (url and not url.startswith(base)) or t.startswith('Failed to load resource'))

    with sync_playwright() as p:
        br = p.chromium.launch()
        ctx = br.new_context(viewport={'width': 1440, 'height': 900}, locale='ko-KR')
        # 광고·방문 분석 요청은 브라우저 밖으로 나가지 않게 막음 (로컬·배포 사이트·ETF 점검 모두)
        #  · 자동 검사가 애드센스 광고를 불러오면 '무효 트래픽'(자동화 도구가 만든 노출)이 되어 계정 제한 위험
        #  · GA4·Clarity·네이버 애널리틱스에 검사 방문이 사람 방문처럼 쌓이는 것도 막음
        #  · 스크립트는 빈 내용으로 응답 → 사이트 코드(gtag·clarity 대기열·wcs_do 확인)는 오류 없이 그대로 동작
        blocked = {'n': 0}
        def track_block(route):
            blocked['n'] += 1
            route.fulfill(status=200, content_type='application/javascript', body='')
        ctx.route(TRACK_RE, track_block)
        def track_leak(q):
            u = q.url
            if not TRACK_RE.match(u) and any(k in (urllib.parse.urlparse(u).hostname or '') for k in TRACK_HINT):
                fail('track', '광고·분석 요청이 차단 목록을 벗어남: ' + u[:160])
        ctx.on('request', track_leak)
        if local:   # ETF 차트 비교 일봉: 로컬 주소는 Worker 가 막으므로(허용 출처 아님) 합성 자료로 대신 · 공개 프록시도 부르지 않게
            ctx.route(re.compile(r'.*workers\.dev/etf\?.*'), etf_route)
            ctx.route(re.compile(r'.*/data/etfdist/\d\.json.*'), etf_dist_route)
            ctx.route(re.compile(r'.*/data/etfbt/.*\.json.*'), etf_bt_route)
            ctx.route(re.compile(r'.*allorigins\.win/.*'), lambda r: r.fulfill(status=200, headers={'Access-Control-Allow-Origin': '*'}, body=''))
        page = ctx.new_page()
        errs = []
        def attach(pg):   # 콘솔 오류·페이지 오류·HTTP 오류 수집 (관리자 검사 탭도 같은 목록에)
            pg.on('console', lambda m: errs.append((m.text, (m.location or {}).get('url', ''))) if m.type == 'error' else None)
            pg.on('pageerror', page_err)
            pg.on('response', bad_resp)
            pg.on('requestfailed', req_failed)
        def page_err(e):
            st = getattr(e, 'stack', '') or ''
            urls = [u for u in __import__('re').findall(r'https?://[^\s)]+', st)]
            if urls and all(any(d in u for d in THIRD) for u in urls):
                return                                      # 외부 광고·분석 스크립트 안에서만 난 오류 → 사이트 오류 아님
            errs.append(('pageerror: ' + str(e) + (' @ ' + urls[0][:120] if urls else ' (스택 없음)'), base))
        page.on('pageerror', page_err)
        def bad_resp(r):
            u = r.url
            if r.status >= 400 and not any(d in u for d in THIRD) and not (local and 'workers.dev' in u):
                errs.append(('HTTP %d %s' % (r.status, u[:160]), base))
        page.on('response', bad_resp)
        def req_failed(q):
            if 'ERR_ABORTED' not in str(q.failure) and not any(d in q.url for d in THIRD) and not (local and ('workers.dev' in q.url or 'raw.githubusercontent' in q.url)):
                errs.append(('요청 실패 %s %s' % (q.failure, q.url[:160]), base))
        page.on('requestfailed', req_failed)

        if a.etf_audit:
            print('[ETF 실제 가격 점검] %s' % base, flush=True)
            k = etf_audit(page, base, fail)
            br.close()
            if not blocked['n']:
                fail('track', '광고·분석 요청 차단 0건 — 차단 목록이 사이트의 실제 주소와 어긋났을 수 있음')
            print('광고·분석 요청 차단 %d건' % blocked['n'])
            print('\n대조 %d줄 · %.0f초 · 실패 %d건' % (k, time.time() - t0, len(fails)))
            sys.exit(1 if fails or not k else 0)

        if a.selftest:
            page.goto(base + 'muhan/', wait_until='load'); page.wait_for_timeout(800); errs.clear()
            page.evaluate("""() => { const d = document.createElement('div'); d.style.cssText = 'width:2000px;height:10px';
                document.querySelector('.app-page:not([style*="none"]) .card, .wrap').appendChild(d); setTimeout(() => { throw new Error('selftest'); }); }""")
            page.wait_for_timeout(300)
            r = page.evaluate(OVERFLOW_JS)
            caught = r['sw'] > r['vw'] + 1 and any('selftest' in t for t, u in errs)
            print('자체 확인: 넘침 감지 %s (문서 %dpx > 화면 %dpx) · 스크립트 오류 감지 %s' % (
                r['sw'] > r['vw'] + 1, r['sw'], r['vw'], any('selftest' in t for t, u in errs)))
            br.close()
            sys.exit(0 if caught else 1)

        # 1·2. 전 경로 × 화면 폭
        print('[1] 전 경로 %d개 × 화면 폭 %d개' % (len(paths), len(widths)), flush=True)
        RT = {r['path'] + '/': r for r in routes}
        earn_data = None
        if any(r.get('tab') == 'earn' for r in routes):
            try:
                earn_data = page.request.get(base + 'data/earnings.json').json()
            except Exception as exc:
                fail('earnings-calendar', '실적 요약 대조 자료를 가져오지 못함 %s' % exc)
        for path in paths:
            errs.clear()
            page.set_viewport_size({'width': 1440, 'height': 900})
            resp = page.goto(base + path, wait_until='load', timeout=60000)
            try:
                raw = resp.text() if resp else ''
            except Exception:
                raw = ''
            if raw:
                seo_raw_check(path, raw, fail, RT.get(path), earn_data)   # 처음 받은 HTML (광고·robots·h1·og:image·자동 요약·허브 해설)
            else:
                fail(path, '처음 받은 HTML 을 읽지 못함')
            page.wait_for_timeout(1200)
            for w in widths:
                page.set_viewport_size({'width': w, 'height': 900})
                page.wait_for_timeout(120)
                r = page.evaluate(OVERFLOW_JS)
                if r['sw'] > r['vw'] + 1:
                    fail(path, '%dpx 가로 넘침 (문서 %dpx)%s' % (w, r['sw'], (' · ' + ', '.join(r['out'])) if r['out'] else ''))
                elif r['out']:
                    fail(path, '%dpx 화면 밖 요소: %s' % (w, ', '.join(r['out'])))
            bad = [t for t, u in errs if not ignorable(t, u)]
            for t in bad[:3]:
                fail(path, '콘솔 오류: ' + t[:200])

        # 3. 메뉴 · 검색 · 허브 카드
        print('[2] 메뉴 · 검색 · 허브 카드', flush=True)
        page.set_viewport_size({'width': 1440, 'height': 900})
        page.goto(base, wait_until='load'); page.wait_for_timeout(800)
        pub = [r for r in routes if not r.get('admin')]          # 관리자 전용(자산 속도·72루틴)은 상단 메뉴에 없어야 함
        n = page.evaluate("document.querySelectorAll('[id^=\"drop-\"]').length")
        if n != len(pub) + 1:
            fail('', '메뉴 항목 %d개 (기대 %d = 홈 + 도구 %d)' % (n, len(pub) + 1, len(pub)))
        missing = page.evaluate("tabs => tabs.filter(t => !document.getElementById('drop-' + t))", [r['tab'] for r in pub])
        if missing:
            fail('', '메뉴에 없는 도구: ' + ', '.join(missing))
        shown = page.evaluate("tabs => tabs.filter(t => document.getElementById('drop-' + t))", [r['tab'] for r in routes if r.get('admin')])
        if shown:
            fail('', '관리자 전용 화면이 상단 메뉴에 보임: ' + ', '.join(shown))
        # 투자 메뉴 '투자전략 자료실'(ssres) 안: 투자전략 시뮬레이터 · 무한매수법 · 무한매수법 백테스트 · VR 5.0 · VR 5.0 백테스트 · 72루틴 · 72루틴 백테스트 · 장중 흐름 · 과최적화 탐색기 2
        #   (사용자 지정 2026-10-24 · 72루틴 둘은 2026-12-06 관리자 전용에서 공개 — VR 5.0 백테스트 바로 아래) — 메뉴 바로 아래에는 없음
        ss = page.evaluate("""() => { const p = document.querySelector('#grp-invest-drop .drop-parent[data-sub="ssres"]'); return p ? { sub: [...p.querySelectorAll('.drop-sub-in > .drop-item')].map(b => b.id),
            top: [...document.querySelectorAll('#grp-invest-drop > .drop-item')].map(b => b.id) } : null; }""")
        want_ss = ['drop-stratsim', 'drop-muhan', 'drop-muhanbt', 'drop-vr', 'drop-vrbt', 'drop-t72', 'drop-t72bt', 'drop-ssintra', 'drop-ss9fit', 'drop-sssmafit']
        if not ss or ss['sub'] != want_ss or set(want_ss) & set(ss['top']):
            fail('', "투자 메뉴 '투자전략 자료실' 항목이 다름: %s (기대 %s · 메뉴 바로 아래에는 없어야 함)" % (ss, want_ss))
        # 투자 메뉴 묶음 (2026-12-10 사용자 결정): '투자 계산기'(calc) = 계산기 다섯 · '지수 성장률'(idx) = 나라별 하위 메뉴 6개(그 안에 지수) — 둘 다 메뉴 바로 아래에는 없음 ·
        #   예전 소제목(.drop-label '지수 성장률') 없음 · 마우스를 올리면 오른쪽으로 펼침(지수 성장률 → 미국 → S&P 500 까지 보이고 누르면 이동)
        nv = page.evaluate("""() => { const d = document.getElementById('grp-invest-drop'), q = (s) => d.querySelector(s);
            const kids = (sel) => [...d.querySelectorAll(sel)].map(b => b.id || b.closest('.drop-parent').dataset.sub);
            return { calc: q('.drop-parent[data-sub="calc"]') ? [...q('.drop-parent[data-sub="calc"] > .drop-sub > .drop-sub-in').children].map(b => b.id) : null,
              idx: q('.drop-parent[data-sub="idx"]') ? [...q('.drop-parent[data-sub="idx"] > .drop-sub > .drop-sub-in').children].map(b => b.dataset.sub) : null,
              top: [...d.children].map(b => b.id || (b.dataset && b.dataset.sub) || b.className), label: [...d.querySelectorAll('.drop-label')].map(x => x.textContent),
              names: [...d.querySelectorAll('.drop-parent > .drop-parent-btn .drop-parent-label')].map(x => x.textContent) }; }""")
        want_calc = ['drop-compound', 'drop-avgdown', 'drop-stocktax', 'drop-fx', 'drop-cagr']
        if nv['calc'] != want_calc or nv['idx'] != ['us', 'kr', 'jp', 'cn', 'hk', 'tw'] or nv['label'] or set(want_calc) & set(nv['top']) \
                or [x for x in nv['top'] if x in ('us', 'kr', 'jp', 'cn', 'hk', 'tw')] or nv['top'][:2] != ['drop-hubinvest', 'calc'] or nv['top'][-2:] != ['ssres', 'idx'] \
                or nv['names'][:2] != ['투자 계산기', '투자전략 자료실'] or nv['names'][2] != '지수 성장률' \
                or 'drop-semis' not in nv['top'] or nv['top'][nv['top'].index('drop-semis') + 1] != 'drop-semiprice':   # [SEMIPRICE] 반도체 가격현황 = 메뉴 바로 아래 · SOX와 NYSE 반도체 지수 분석 바로 다음
            fail('', "투자 메뉴 묶음(투자 계산기·지수 성장률)이 다름: %s" % nv)
        try:
            page.click('#grp-invest-btn'); page.wait_for_timeout(200)
            page.hover('#grp-invest-drop .drop-parent[data-sub="idx"] > .drop-parent-btn'); page.wait_for_timeout(200)
            page.hover('#grp-invest-drop .drop-parent[data-sub="us"] > .drop-parent-btn'); page.wait_for_timeout(200)
            fl = page.evaluate("""() => { const r = (id) => { const e = document.getElementById(id); const b = e.getBoundingClientRect(); return !!e.offsetParent && b.width > 0 && b.right <= innerWidth && b.bottom <= innerHeight; };
                return { sp: r('drop-sp500'), kospi: !!document.getElementById('drop-kospi').offsetParent, calc: !!document.getElementById('drop-cagr').offsetParent }; }""")
            if not fl['sp'] or fl['kospi'] or fl['calc']:
                fail('', '투자 메뉴 지수 성장률 → 미국 펼침 이상(S&P 500 보임·화면 안 %s · 한국 지수 숨김 %s · 계산기 숨김 %s)' % (fl['sp'], not fl['kospi'], not fl['calc']))
            page.hover('#grp-invest-drop .drop-parent[data-sub="calc"] > .drop-parent-btn'); page.wait_for_timeout(200)
            if not page.evaluate("() => !!document.getElementById('drop-cagr').offsetParent && !document.getElementById('drop-sp500').offsetParent"):
                fail('', '투자 메뉴 투자 계산기 펼침 이상(CAGR 계산기가 안 보이거나 지수 메뉴가 남음)')
            page.click('#drop-cagr'); page.wait_for_timeout(500)
            if not page.url.rstrip('/').endswith('/cagr') and not page.evaluate("() => document.getElementById('page-cagr').classList.contains('active')"):
                fail('', '투자 계산기 → CAGR 계산기 누르기 이상: %s' % page.url)
            page.goto(base, wait_until='load'); page.wait_for_timeout(500)
        except Exception as e:
            fail('', '투자 메뉴 펼침 검사 실패: %s' % str(e)[:200])
        for q, want in [('연봉', '연봉'), ('무한', '무한매수법'), ('취득세', '취득세'), ('배당', '배당')]:
            res = page.evaluate("""async q => { const i = document.getElementById('ss-input'); i.focus(); i.value = q;
                i.dispatchEvent(new Event('input', { bubbles: true })); await new Promise(r => setTimeout(r, 300));
                const l = document.getElementById('ss-list'); return { hidden: l.hidden, items: [...l.children].map(c => c.textContent) }; }""", q)
            if res['hidden'] or not any(want in t for t in res['items']):
                fail('', '검색 "%s" 결과에 "%s" 없음 (%s)' % (q, want, res['items'][:5]))
        for hub in [r for r in routes if r.get('hub')]:
            want = len([r for r in routes if r['group'] == hub['group'] and not r.get('hub') and not r.get('admin')])   # 관리자 전용은 허브에 없음
            page.goto(base + hub['path'] + '/', wait_until='load'); page.wait_for_timeout(500)
            got = page.evaluate("[...document.querySelectorAll('.app-page')].filter(p => getComputedStyle(p).display !== 'none').reduce((a, p) => a + p.querySelectorAll('.hub-card').length, 0)")
            if got != want:
                fail(hub['path'], '허브 카드 %d개 (같은 그룹 도구 %d개)' % (got, want))
            if hub['group'] in HUB_GUIDE:
                g = page.evaluate("() => { const s = document.querySelector('.hub-guide'); return s ? { vis: !!s.offsetParent, faq: s.querySelectorAll('details.g-faq').length, after: !!s.nextElementSibling && s.nextElementSibling.classList.contains('hub-next') } : null; }")
                if not g or not g['vis'] or g['faq'] < 4 or not g['after']:
                    fail(hub['path'], "허브 단계 해설(.hub-guide)이 안 보이거나 FAQ 4개 미만·'다음 단계' 앞이 아님: %s" % g)

        # 투자 공부 글 (애드센스 '가치 있는 콘텐츠' 보완) — 목록·글·도구 페이지 연결
        if n_src:
            print('[2-1] 투자 공부 글 %d편' % n_src, flush=True)
            if len(learn) != n_src:
                fail('learn', '글 페이지 %d개 (원본 content/learn %d편)' % (len(learn), n_src))
            page.goto(base + 'learn/', wait_until='load'); page.wait_for_timeout(300)
            got = page.evaluate("new Set([...document.querySelectorAll('a[href^=\"/learn/\"]')].map(a => a.getAttribute('href')).filter(h => /^\\/learn\\/[a-z0-9-]+\\/$/.test(h))).size")
            if got != n_src:
                fail('learn/', '목록의 글 링크 %d개 (기대 %d)' % (got, n_src))
            if page.evaluate("/\\d{4}년 \\d{1,2}월 \\d{1,2}일/.test(document.querySelector('main') ? document.querySelector('main').innerText : document.body.innerText)"):
                fail('learn/', '목록 카드에 날짜가 보임 (목록에서는 숨기기로 함)')
            seen = set()
            for d in learn:
                page.goto(base + 'learn/' + d + '/', wait_until='load'); page.wait_for_timeout(150)
                r = page.evaluate("""() => ({ h1: (document.querySelector('h1') || {}).textContent || '',
                    ads: !!document.querySelector('script[src*="adsbygoogle.js?client=ca-pub-8051182229751523"]'),
                    canon: (document.querySelector('link[rel=canonical]') || {}).href || '',
                    ld: [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => { try { const j = JSON.parse(s.textContent); return (Array.isArray(j) ? j : [j]).map(x => x['@type']); } catch (e) { return ['ERR']; } }).flat(),
                    body: (document.querySelector('article') || {}).innerText || '',
                    links: [...document.querySelectorAll('a[href^="/"]')].map(a => a.getAttribute('href').split('#')[0]) })""")
                if not r['h1'].strip(): fail('learn/' + d, '제목(h1) 없음')
                if not r['ads']: fail('learn/' + d, '애드센스 스크립트 없음')
                if not r['canon'].endswith('/learn/' + d + '/'): fail('learn/' + d, 'canonical 주소 이상: ' + r['canon'])
                if 'ERR' in r['ld'] or 'Article' not in r['ld']: fail('learn/' + d, '구조화 데이터 이상: %s' % r['ld'])
                if len(r['body']) < 1200: fail('learn/' + d, '본문이 짧음 (%d자)' % len(r['body']))
                if '—' == r['body'].strip() or '조회 중' in r['body']: fail('learn/' + d, '본문에 빈 값 표시')
                seen.update(r['links'])
            if local:   # 글에 있는 사이트 안 링크가 모두 실제 파일인지 (배포 사이트는 빌드 단계에서 검사)
                for h in sorted(seen):
                    f = os.path.join(ROOT, h.strip('/'), 'index.html') if h.endswith('/') else os.path.join(ROOT, h.lstrip('/'))
                    if h != '/' and not os.path.isfile(f):
                        fail('learn', '깨진 링크 ' + h)
            page.goto(base, wait_until='load'); page.wait_for_timeout(300)
            if page.evaluate("document.querySelectorAll('.learn-home .lr-card').length") < 6:
                fail('', '홈의 투자 공부 글 카드 6개 미만')
            # 자동 숫자({{키}})가 모두 채워졌는지 · 자동 갱신 글에 자료 기준일 표시
            for d in learn:
                page.goto(base + 'learn/' + d + '/', wait_until='load'); page.wait_for_timeout(100)
                r = page.evaluate("({ raw: document.body.innerHTML.includes('{{'), auto: !!document.querySelector('.meta .auto') })")
                if r['raw']: fail('learn/' + d, '채워지지 않은 자동 값 {{…}} 남음')
                if d in ('index-investing', 'leveraged-etf', 'reading-earnings', 'market-cap-world', 'dollar-money-supply', 'gold-vs-stocks-cagr') and not r['auto']:
                    fail('learn/' + d, '자동 갱신 기준일 표시(.meta .auto) 없음')
                if d in ('dollar-money-supply', 'gold-vs-stocks-cagr'):   # 16~18 달러 글: 그래프(usd_facts.py)·표 숫자
                    g = page.evaluate("""() => ({ figs: [...document.querySelectorAll('figure.chart')].map(f => ({
                            paths: [...f.querySelectorAll('svg path')].map(p => p.getAttribute('d') || ''),
                            w: f.querySelector('svg').getBoundingClientRect().width, leg: f.querySelectorAll('.ch-legend span').length })),
                        dash: [...document.querySelectorAll('article td')].filter(td => td.textContent.trim() === '—').length })""")
                    if len(g['figs']) != 1 or any(len(x['paths']) < 2 or x['w'] < 200 or x['leg'] < 2 or any(len(pth) < 200 or 'NaN' in pth for pth in x['paths']) for x in g['figs']):
                        fail('learn/' + d, '그래프 이상: %s' % [(len(x['paths']), round(x['w']), x['leg']) for x in g['figs']])
                    if g['dash']: fail('learn/' + d, '표에 빈 값(—) %d칸 — 자동 숫자 자료(data/dollar_hist.json) 확인' % g['dash'])
        if 'books/' in paths:
            print('[2-1b] 자본가 서재', flush=True)
            books_check(page, base, fail, local)
        # 상단 메뉴 '투자 공부' · 좁은 화면에서도 메뉴 한 줄에 다 들어가는지 · 영어판에는 없음
        # 메뉴 9개(홈·투자 공부·영역 6개·커뮤니티)가 가로로 넘치지 않는지 — 320~1300px 를 10px 마다 + 줄바꿈 기준 바로 위·아래 (460px 아래는 두 줄)
        NAV_W = sorted(set(list(range(320, 1301, 10)) + [361, 461, 601, 871, 1141, 1251]))
        NAV_JS = """() => { const n = document.getElementById('mainNav'), c = document.getElementById('grp-community-btn');
                const nr = n.getBoundingClientRect(), cr = c ? c.getBoundingClientRect() : null, tops = new Set([...n.querySelectorAll(':scope > .tab-group')].map(g => Math.round(g.getBoundingClientRect().top)));
                return { sw: n.scrollWidth, cw: n.clientWidth, href: [...document.querySelectorAll('#grp-learn-drop a')].map(x => x.getAttribute('href')).join(','), rows: tops.size,
                         cin: !!cr && cr.width > 0 && cr.left >= nr.left - 1 && cr.right <= nr.right + 1,
                         order: [...n.querySelectorAll(':scope > .tab-group')].map(g => g.id).slice(0, 3).join(',') }; }"""
        page.goto(base + 'compound/', wait_until='load'); page.wait_for_timeout(300)
        bad = []
        for w in NAV_W:
            page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(60)
            r = page.evaluate(NAV_JS)
            if w in (320, 1440) and r['order'] != 'grp-home,grp-learn,grp-me': fail('compound/', "상단 메뉴 순서 이상 (홈 → 투자 공부 → 내 위치 기대): " + r['order'])
            if w == 320 and r['href'] != 'learn/,books/': fail('compound/', "상단 메뉴 '투자 공부' 드롭다운 링크 이상 (투자 공부 글 · 자본가 서재 기대): %s" % r['href'])
            if r['sw'] > r['cw'] + 1 or not r['cin'] or r['rows'] != (2 if w <= 460 else 1): bad.append('%d(%d>%d·커뮤니티 %s·%d줄)' % (w, r['sw'], r['cw'], r['cin'], r['rows']))
        if bad: fail('compound/', '상단 메뉴가 넘치거나 줄 수가 다름 (460px 이하 2줄 · 그 위 1줄 기대): ' + ', '.join(bad[:8]))
        if en:   # 영어판(메뉴 8개 · 750px 아래 두 줄) — 360px 이상 넘침 없음
            page.goto(base + 'en/' + en[0] + '/', wait_until='load'); page.wait_for_timeout(300)
            bad = []
            for w in [x for x in NAV_W if x >= 360]:
                page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(60)
                r = page.evaluate(NAV_JS)
                if r['sw'] > r['cw'] + 1 or not r['cin']: bad.append('%d(%d>%d)' % (w, r['sw'], r['cw']))
            if bad: fail('en/' + en[0], '영어판 상단 메뉴 넘침: ' + ', '.join(bad[:8]))
            page.goto(base + 'compound/', wait_until='load'); page.wait_for_timeout(300)
        page.set_viewport_size({'width': 1440, 'height': 900})
        r = page.evaluate("""() => ({ cols: [...document.querySelectorAll('.sf-map .sf-cols > .sf-col')].length,
            first: ((document.querySelector('.sf-map .sf-cols > .sf-col .sf-h') || {}).textContent || '').trim(),
            band: document.querySelectorAll('.sf-map .sf-band .sf-grp a').length })""")
        n_idx = sum(1 for x in routes if x['group'] == 'invest' and x['tab'] in IDX_KEYS)
        if r['first'] != '투자 공부': fail('compound/', "하단 사이트맵 첫 열이 '투자 공부'가 아님: " + r['first'])
        if r['cols'] != 8 or r['band'] != n_idx:   # 투자 공부 + 영역 6개 + 커뮤니티
            fail('compound/', '하단 사이트맵 열 %d개(기대 8) · 지수 묶음 %d개(기대 %d)' % (r['cols'], r['band'], n_idx))
        if en:
            page.goto(base + 'en/' + en[0] + '/', wait_until='load'); page.wait_for_timeout(200)
            if page.evaluate("!!document.getElementById('grp-learn') || !!document.getElementById('grp-learn-drop')"): fail('en/' + en[0], "영어판 상단 메뉴에 '투자 공부'(또는 드롭다운)가 남음")
        # 지수 20쪽 고유 해설 + 자동 통계
        for k in IDX_KEYS:
            page.goto(base + next(x['path'] for x in routes if x['tab'] == k) + '/', wait_until='load'); page.wait_for_timeout(150)
            r = page.evaluate("""() => { const s = document.querySelector('.idx-note'); if (!s || !s.offsetParent) return null;
                return { txt: s.querySelector('.in-text').innerText.length, rows: s.querySelectorAll('.in-tbl tr').length,
                         raw: s.innerHTML.includes('{{'), auto: s.querySelectorAll('.in-auto li').length }; }""")
            if not r: fail(k, '지수 해설(.idx-note)이 보이지 않음'); continue
            if r['txt'] < 500 or r['rows'] < 6 or r['raw'] or not r['auto']:
                fail(k, '지수 해설 이상: %s' % r)
        print('[2-4] 독립 페이지(소개·약관·개인정보·면책) · sitemap · 무한매수법·VR 정적 제목 · 자료 화면 자동 요약', flush=True)
        static_pages_check(page, base, fail, widths, routes, local)
        ssr_h1_check(br, page, base, fail)
        if local:   # 방문자 수 [VISIT-HIT] — 실제 도메인을 저장소 파일로 흉내 (실사이트에는 요청 안 함)
            visit_hit_check(br, fail)
        for r in [x for x in routes if x['tab'] in AUTOSUM_OF]:
            page.goto(base + r['path'] + '/', wait_until='load'); page.wait_for_timeout(300)
            a = page.evaluate("() => { const s = document.querySelector('.auto-sum'); return s ? { vis: !!s.offsetParent, rows: s.querySelectorAll('tbody tr').length, li: s.querySelectorAll('.in-auto li').length } : null; }")
            if r['tab'] == 'earn':
                enough = bool(a) and earn_summary_ok(page.locator('.auto-sum').first.inner_html(), earn_data)
            else:
                enough = bool(a) and a['rows'] >= 4 and a['li'] >= 2
            if not a or not a['vis'] or not enough:
                fail(r['path'], '자료 화면 자동 요약(.auto-sum)이 안 보이거나 비어 있음: %s' % a)
        print('[2-3] 관리자 전용 화면 잠금 · 자산 속도 시뮬레이터 · SMA 200 백테스트 · SOXL SMA 160 백테스트 · SPXL SMA 200 백테스트 · 3종 SMA 백테스트', flush=True)
        admin_lock_check(page, base, fail, routes)
        apage = admin_page(ctx, attach)
        aspeed_check(apage, base, fail, local)
        sma200_check(apage, base, fail, local)
        soxl160_check(apage, base, fail, local)
        spxl200_check(apage, base, fail, local)
        sma3_check(apage, base, fail, local)
        print('[2-3b] 72루틴 · 72루틴 백테스트 — 공개(2026-12-06 · 투자전략 자료실) · 로그인 없이 시작 · 백테스트 숫자 = 엔진', flush=True)
        _vp = page.viewport_size
        t72_public_check(page, base, fail, routes)
        t72bt_check(page, base, fail, local)   # 공개 화면 — 보통 탭(관리자 검사 탭 아님)에서
        if _vp:
            page.set_viewport_size(_vp)   # t72bt_check 가 1280 폭으로 바꿈 → 뒤 검사는 원래 폭 그대로
        print('[2-2] 커버드콜 코스피 비교 — 실제 종가(분배금 미반영)', flush=True)
        kcmp_check(page, base, fail, local)
        print('[2-5] 아파트 시세 순위 — 가격 구간', flush=True)
        apt_range_check(page, base, fail)
        print('[2-6] 공유 링크·내 저장함 — 주소 # 의 화면 상태(ETF 차트 비교 등)', flush=True)
        share_hash_check(br, base, local, fail)
        print('[2-6b] 로그인 창 — 네이버 로그인 잠정 숨김(카카오·구글만)', flush=True)
        login_prov_check(br, base, local, fail)
        print('[2-7] 모든 화면 공유 — 설정값(버튼 묶음·화면별 상태·검색어)·결과 카드 · ETF 로그 눈금', flush=True)
        share_all_check(br, base, local, fail)
        print('[2-8] 워런 버핏 추모 팝업 — 기간(12-02~12-08)·모양·닫기·오늘 하루 보지 않기·영어판·투자 공부 글', flush=True)
        memorial_check(br, base, fail, ('en/' + en[0] + '/') if en else None, ('learn/' + learn[0] + '/') if learn else None)
        for pth in ['compound/', 'earnings-calendar/', 'fire/']:
            page.goto(base + pth, wait_until='load'); page.wait_for_timeout(300)
            k = page.evaluate("[...document.querySelectorAll('.learn-rel .lr-card')].filter(a => a.offsetParent).length")
            if not k: fail(pth, '\'함께 읽으면 좋은 글\' 카드가 보이지 않음')

        # 4. 무한매수법 엔진 · 화면 · 가이드북
        print('[3] 무한매수법 엔진 · 기록 화면 · 가이드북', flush=True)
        errs.clear()
        page.goto(base + 'muhan/', wait_until='load'); page.wait_for_timeout(2500)
        for t in page.evaluate(MUHAN_JS):
            if not t['ok']:
                fail('muhan', '엔진 %s: got=%s exp=%s' % (t['name'], json.dumps(t.get('got'), ensure_ascii=False), json.dumps(t.get('exp'), ensure_ascii=False)))
        g = page.evaluate("""async () => {
          const g = document.getElementById('mhg'); if (!g) return { none: true };
          const root = document.getElementById('mh-root');
          const asof = [...g.querySelectorAll('[data-mk="asof"]')].map(e => e.textContent);
          const sim = [...g.querySelectorAll('[data-sim]')].filter(e => !e.textContent.trim()).length;
          window.mhGuide('mhg-3-1'); await new Promise(r => setTimeout(r, 400));
          const prog = document.getElementById('mhg-prog-txt').textContent;
          const bt = () => { const b = document.getElementById('mhbt-body'); return b ? { rows: b.querySelectorAll('.mhbt-tbl tbody tr').length, cards: b.querySelectorAll('.mhbt-card').length, txt: b.textContent } : null; };
          for (let i = 0; i < 40 && !(bt() && /계산 \\d{4}-/.test(bt().txt) && document.getElementById('mhbt')._bt); i++) await new Promise(r => setTimeout(r, 250));
          const bt0 = bt(); document.querySelector('#mhbt [data-bt-tk="SOXL"]').click(); await new Promise(r => setTimeout(r, 300));
          const bt1 = bt(); document.querySelector('#mhbt [data-bt-bg="5"]').click(); await new Promise(r => setTimeout(r, 300));
          const bt2 = bt(), btOn = [...document.querySelectorAll('#mhbt .mhbt-seg button.on')].map(b => b.textContent);
          return { chapters: g.querySelectorAll('details.mhg-ch').length, terms: g.querySelectorAll('dl.mhg-dl dt').length,
                   bt0, bt1, bt2, btOn, asof, sim, opened: document.getElementById('mhg-3-1').open, hash: location.hash, prog,
                   ui: root ? root.children.length : 0, store: !!(window.MHdebug && window.MHdebug.store) };
        }""")
        if g.get('none'):
            fail('muhan', '가이드북(#mhg) 없음')
        else:
            if g['chapters'] != 23: fail('muhan', '가이드북 장 %d개 (기대 23)' % g['chapters'])
            if g['terms'] != 31: fail('muhan', '용어 %d개 (기대 31)' % g['terms'])
            if not g['asof'] or not all(s.strip() for s in g['asof']): fail('muhan', 'PART 1·3 자동 숫자 미적용 (기준일 표시 없음): %s' % g['asof'])
            if g['sim']: fail('muhan', '3-1 모의 계산 빈 칸 %d개' % g['sim'])
            b0, b1, b2 = g.get('bt0') or {}, g.get('bt1') or {}, g.get('bt2') or {}
            if b0.get('rows') != 10 or b0.get('cards') != 4: fail('muhan', '3-6 백테스트 표 이상 (행 %s · 카드 %s, 기대 10 · 4)' % (b0.get('rows'), b0.get('cards')))
            if 'SOXL' not in (b1.get('txt') or '') or b1.get('txt') == b0.get('txt'): fail('muhan', '3-6 종목 전환(SOXL) 안 됨')
            if b2.get('txt') == b1.get('txt') or b2.get('rows') != 10: fail('muhan', '3-6 큰수 전환(5%) 안 됨')
            if g.get('btOn') != ['SOXL', '5%']: fail('muhan', '3-6 선택 버튼 표시 이상: %s' % g.get('btOn'))
            if not g['opened'] or g['hash'] != '#mhg-3-1': fail('muhan', 'mhGuide 장 열기 실패 (%s, %s)' % (g['opened'], g['hash']))
            if not g['prog'].endswith('1개 읽음'): fail('muhan', '읽음 진행률 표시 이상 (새 브라우저에서 1개 장을 열었는데): ' + g['prog'])
            if not g['ui']: fail('muhan', '기록 화면(#mh-root)이 그려지지 않음')
            if not g['store']: fail('muhan', '기록 저장소(MHdebug.store) 없음')
        bad = [t for t, u in errs if not ignorable(t, u)]
        for t in bad[:3]:
            fail('muhan', '콘솔 오류: ' + t[:200])
        # 무한매수법 버전별 기록 (빈 저장소에서 V2.2 시작 · 기록 · 화면 안 백테스트 · 분할 직접 입력)
        errs.clear()
        page.set_viewport_size({'width': 430, 'height': 900})
        page.evaluate("() => { localStorage.removeItem('muhan4-store'); }")
        page.goto(base + 'muhan/', wait_until='load'); page.wait_for_timeout(2500)
        for t in page.evaluate(MUHANV_JS):
            if not t['ok']:
                fail('muhan', '버전 기록 %s%s' % (t['name'], (' — ' + str(t.get('info'))[:200]) if t.get('info') else ''))
        # 화면 안 백테스트 카드 숫자 = '자세히 보기'로 연 시뮬레이터 숫자 (사이클이 끝나 센트 단위가 된 원금 · V2.2 T 올림까지 같은 조건으로 넘어가는지)
        if os.path.isdir(os.path.join(ROOT, 'muhan-backtest')):
            card = page.evaluate("""async () => {
              const W = ms => new Promise(r => setTimeout(r, ms)), st = MHdebug.store;
              const ses = st.sessions.filter(s => !s.archived && s.settings && s.settings.version === '2.2')[0];
              if (!ses) return { err: 'V2.2 세션 없음' };
              st.activeSessionId = ses.id; ses.settings = Object.assign({}, ses.settings, { totalCapital: 12345.67, tround: 'c1' });
              MHdebug.render();
              let r = null;
              for (let i = 0; i < 160; i++) { await W(250); r = Object.values(MHdebug.bt.cache).filter(x => x && x.cap === 12345.67 && (x.st === 'ok' || x.st === 'err'))[0]; if (r) break; }
              const a = document.querySelector('#mh-bt a');
              const out = r && r.st === 'ok' ? { href: a && a.getAttribute('href'), cagr: r.net.cagr, mdd: r.net.mdd, gcagr: r.gross.cagr, from: r.from, to: r.to } : { err: r ? r.msg || 'err' : '계산 안 끝남' };
              // 원금이 몇 센트만 바뀌어도(반올림하면 같은 12,346) · T 반올림만 바꿔도 카드를 다시 계산하는지 (예전 열쇠는 원금 반올림·T 반올림 없음 → 옛 결과를 그대로 보여 줌)
              const C = MHdebug.bt.cache, keys = () => Object.keys(C), done = k => C[k] && (C[k].st === 'ok' || C[k].st === 'err');
              const step = async (patch) => { const n0 = keys().length; ses.settings = Object.assign({}, ses.settings, patch); MHdebug.render();
                const k = keys()[keys().length - 1]; for (let i = 0; i < 160 && keys().length > n0 && !done(k); i++) await W(250);
                const b = document.querySelector('#mh-bt a'); return { added: keys().length - n0, cap: keys().length > n0 ? C[k].cap : null, href: b ? b.getAttribute('href') : '' }; };
              out.cents = await step({ totalCapital: 12345.89 }); out.tr = await step({ tround: 'r2' });
              return out;
            }""")
            if card.get('err') or not card.get('href'):
                fail('muhan', '화면 안 백테스트 카드 계산 실패: %s' % card.get('err'))
            else:
                if 'c=12345.67' not in card['href'] or 'tr=c1' not in card['href']:
                    fail('muhan', '자세히 보기 주소에 카드 조건이 빠짐 (원금 센트·T 올림): ' + card['href'][:200])
                ce, tr_ = card.get('cents') or {}, card.get('tr') or {}
                if ce.get('added') != 1 or ce.get('cap') != 12345.89 or 'c=12345.89' not in ce.get('href', '') or tr_.get('added') != 1 or 'tr=c1' in tr_.get('href', 'tr=c1'):
                    fail('muhan', '설정이 조금 바뀌어도 카드를 다시 계산해야 함 (원금 센트 %r · T 반올림 %r)' % (ce, tr_))
                page.goto('about:blank'); page.goto(base + card['href'], wait_until='load')
                page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().sn', timeout=90000)
                sim = page.evaluate("(() => { const R = MBTdebug.R(); return { cagr: R.sn.cagr, mdd: R.sn.mdd, gcagr: R.sg.cagr, from: R.D.d[R.net.from], to: R.D.d[R.net.to], cap: R.S.cap, tround: R.cfg.tround }; })()")
                if abs(sim['cagr'] - card['cagr']) > 1e-9 or abs(sim['mdd'] - card['mdd']) > 1e-9 or abs(sim['gcagr'] - card['gcagr']) > 1e-9 or sim['from'] != card['from'] or sim['to'] != card['to']:
                    fail('muhan', '화면 안 백테스트 카드와 시뮬레이터 숫자가 다름 — 카드 %r · 시뮬레이터 %r' % (card, sim))
            page.goto(base + 'muhan/', wait_until='load'); page.wait_for_timeout(1500)
        # 무한매수법 백테스트와 같은 세부 규칙·세금·수수료 (빈 저장소의 새 세션에서 — 위 V2.2 세션 검사가 끝난 뒤)
        page.evaluate("() => { localStorage.removeItem('muhan4-store'); }")
        page.goto('about:blank'); page.goto(base + 'muhan/', wait_until='load'); page.wait_for_timeout(1500)
        for t in page.evaluate(MUHANOPT_JS):
            if not t['ok']:
                fail('muhan', '세부 규칙 %s%s' % (t['name'], (' — ' + str(t.get('info'))[:300]) if t.get('info') else ''))
        page.goto('about:blank'); page.goto(base + 'muhan/', wait_until='load'); page.wait_for_timeout(500)
        page.evaluate("() => { localStorage.removeItem('muhan4-store'); }")
        bad = [t for t, u in errs if not ignorable(t, u)]
        for t in bad[:3]:
            fail('muhan', '버전 기록 콘솔 오류: ' + t[:200])
        # 글자 크기(CSS zoom) 130% 에서 그래프·⋮ 메뉴·72루틴 크게 보기 마우스 정확도 — 무한매수법 기록 · 72루틴(2026-12-06 공개 — 보통 탭)
        mh_zoom_check(page, base, 'muhan/', fail)
        mh_zoom_check(page, base, '72/', fail)
        page.goto(base + 'muhan/', wait_until='load'); page.wait_for_timeout(500)
        # 무한매수법 백테스트 화면
        if os.path.isdir(os.path.join(ROOT, 'muhan-backtest')):
            print('[3b] 무한매수법 백테스트', flush=True)
            errs.clear()
            page.set_viewport_size({'width': 1280, 'height': 900})
            page.goto(base + 'muhan-backtest/#v=2.2&t=TQQQ&c=10000&sp=40&tg=10&p=1', wait_until='load')
            for t in page.evaluate(MUHANBT_JS):
                if not t['ok']:
                    fail('muhan-backtest', '%s%s' % (t['name'], (' — ' + str(t.get('info'))[:200]) if t.get('info') else ''))
            # 닷컴버블 최고점 단추 — '상장 전 백테스트 포함'을 켰을 때만 눌러짐 · 누르면 1999~2000년 중 (재현) 종가가 가장 높았던 날이 시작일
            dot = page.evaluate("""async () => {
              const W = ms => new Promise(r => setTimeout(r, ms)), $ = id => document.getElementById(id), out = {};
              const setPre = async v => { const pre = $('mb-pre'); pre.checked = v; pre.dispatchEvent(new Event('change', { bubbles: true })); await W(80); };
              await setPre(false); out.offDis = !!($('mb-dot') && $('mb-dot').disabled);
              await setPre(true); out.onDis = $('mb-dot').disabled;
              // 기대값은 같은 종목을 상장 전 포함으로 돌린 결과의 일봉(재현 + 실제)에서 따로 구함
              document.querySelector('#mb-set [data-tk="TQQQ"]').click(); await W(80);   // TQQQ: 로컬 합성 재현도 1999년부터 있음
              const r0 = MBTdebug.R(); document.querySelector('#mb-set [data-act="run"]').click();
              for (let i = 0; i < 240 && !(MBTdebug.R() !== r0 && MBTdebug.R().S.pre); i++) await W(250);
              const D = MBTdebug.R().D; out.tk = MBTdebug.R().tk;
              let best = -1; for (let i = 0; i < D.d.length; i++) { if (D.d[i] < '1999-01-01' || D.d[i] > '2000-12-31') continue; if (best < 0 || D.c[i] > D.c[best]) best = i; }
              out.want = best >= 0 ? D.d[best] : null;
              $('mb-dot').click();
              for (let i = 0; i < 160 && ($('mb-dot').disabled || !$('mb-dot-msg')); i++) await W(250);
              out.from = MBTdebug.S().from; out.inp = $('mb-from').value; out.msg = ($('mb-dot-msg') || {}).textContent || '';
              return out; }""")
            if not dot['offDis'] or dot['onDis']:
                fail('muhan-backtest', "닷컴버블 최고점 단추가 '상장 전 포함'에 따라 켜지고 꺼지지 않음 %r" % dot)
            elif dot['want'] and (dot['from'] != dot['want'] or dot['inp'] != dot['want'] or dot['want'] not in dot['msg']):
                fail('muhan-backtest', '닷컴버블 최고점 시작일이 다름 (기대 %s) %r' % (dot['want'], dot))
            elif not dot['want'] and (local or '닷컴버블' not in dot['msg']):   # 로컬 합성 TQQQ 는 1999-03 부터라 반드시 찾아야 함
                fail('muhan-backtest', '닷컴버블 구간이 없는데 안내가 없음 %r' % dot)
            print('    닷컴버블 최고점: %s (%s)' % (dot['from'], dot['msg'][:60]), flush=True)
            # 기본값: 종목 SOXL · 수수료 0.25% (예전 기본 0.07% 로 저장된 조건은 한 번 0.25% 로 · 새로 고른 0.07% 는 그대로)
            dfl = []
            for seed, want_fee in [(None, 0.25), ('{"ver":"2.2","tk":"TQQQ","fee":0.07}', 0.25), ('{"ver":"2.2","tk":"TQQQ","fee":0.07,"sv":2}', 0.07), ('{"ver":"2.2","tk":"TQQQ","fee":0.1}', 0.1)]:
                page.evaluate("v => { localStorage.removeItem('mbt-settings'); if (v) localStorage.setItem('mbt-settings', v); }", seed)
                page.goto('about:blank'); page.goto(base + 'muhan-backtest/', wait_until='load')
                page.wait_for_function('window.MBTdebug && MBTdebug.S()', timeout=30000)
                g = page.evaluate("(() => { const S = MBTdebug.S(); return { tk: S.tk, custom: S.custom, fee: S.fee, on: !!document.querySelector('#mb-set [data-fee=\"0.25\"].on') }; })()")
                want_tk = 'SOXL' if seed is None else 'TQQQ'
                if g['tk'] != want_tk or g['custom'] or abs(g['fee'] - want_fee) > 1e-12 or (want_fee == 0.25) != g['on']:
                    dfl.append('%s → %r (기대 %s · %s%%)' % (seed, g, want_tk, want_fee))
            page.evaluate("() => localStorage.removeItem('mbt-settings')")
            for x in dfl:
                fail('muhan-backtest', '기본값(SOXL · 수수료 0.25%%) 이상: %s' % x)
            # 실행 기록 → '이 조건으로 무한매수법 시작': 기록 화면 새 세션(진행 중 세션은 그대로)의 시작 화면에 조건이 채워지고, 시작하면 그 설정
            if os.path.isdir(os.path.join(ROOT, 'muhan')):
                page.evaluate("""() => { localStorage.removeItem('mbt-history');
                  localStorage.setItem('muhan4-store', JSON.stringify({ activeSessionId: 'a1', sessions: [{ id: 'a1', name: 'TQQQ 40분할', settings: { ticker: 'TQQQ', splits: 40, totalCapital: 20000, targetProfit: 15, bigNumPercent: 12, lowerLocLines: 8, lowerLocShares: 1 },
                    transactions: [], isReverseMode: false, reverseStarPrice: null, archivedCycles: [], midEntry: null }] })); }""")
                PH = '#v=2.1&t=SOXL&c=20000&sp=10&tg=100&pt=4&cp=6&bg=10&ln=5&sh=2&x=hold&r=rsi&ao=-1.5&m=simple&id=1&fe=0.1&tm=avg&hv=1&dv=0'   # 세부 규칙·세금·수수료까지 모두 바꾼 조건
                page.goto('about:blank'); page.goto(base + 'muhan-backtest/' + PH, wait_until='load')
                pr = None
                try:
                    page.wait_for_function('window.MBTdebug && MBTdebug.R() && document.getElementById("mb-save")', timeout=90000)
                    page.evaluate("() => document.getElementById('mb-save').click()"); page.wait_for_timeout(100)
                    with page.expect_navigation(timeout=30000):
                        page.evaluate("() => document.querySelector('#mb-hist [data-hgo=\"0\"]').click()")
                    page.wait_for_function('window.MH && MH.setup && MH.setup.preset', timeout=30000)
                except Exception as e:
                    fail('muhan-backtest', '실행 기록 → 무한매수법 시작: 저장·이동·조건 채우기 실패 (%s)' % str(e).split('\n')[0][:160])
                pr = (page.evaluate("""async () => { const u = MH.setup, W = ms => new Promise(r => setTimeout(r, ms)), st = MHdebug.store;
                  const o = { u: { ver: u.ver, ticker: u.ticker, custom: u.custom, splits: u.splits, spc: u.spc, target: u.target, big: u.big, part: u.part, capP: u.capP, lines: u.lines, shares: u.shares, exhaust: u.exhaust, cap: u.cap,
                      avgOff: u.avgOff, money: u.money, restart: u.restart, rebase: u.rebase, ideal: u.ideal, fee: u.fee, tax: u.tax, method: u.method, harvest: u.harvest, divs: u.divs, more: u.more },
                    note: (document.getElementById('mh-preset') || {}).innerText || '', dis: document.querySelector('[data-act="su-start"]').disabled, live: st.sessions.filter(s => !s.archived).length, left: localStorage.getItem('muhan4-preset'),
                    sum: (document.querySelector('.mh-sumore') || {}).innerText || '', pre: Object.keys(MHdebug.bt.cache) };   /* 넘어온 조건 전에 예전 세션(a1)을 먼저 그려 그 카드를 계산하면 안 됨 */
                  document.querySelector('[data-act="su-start"]').click(); await W(300);
                  const a = st.sessions.filter(s => s.id === st.activeSessionId)[0], old = st.sessions.filter(s => s.id === 'a1')[0];
                  o.s = a.settings; o.oldOk = !!(old && old.settings && old.settings.ticker === 'TQQQ' && old.settings.splits === 40); o.n = st.sessions.length;
                  /* 시작한 세션의 '이 설정으로 백테스트' 카드 — 같은 조건 그대로 계산 (아래에서 시뮬레이터 숫자와 비교) */
                  /* 지금 화면 카드의 열쇠(data-btk)로 찾음 — 원금이 같은 다른 세션(a1 TQQQ $20,000) 카드와 섞이지 않게 */
                  let r = null; for (let i = 0; i < 240; i++) { const ch = document.querySelector('#mh-bt .mh-bt-ch'), x = ch && MHdebug.bt.cache[ch.getAttribute('data-btk')]; if (x && (x.st === 'ok' || x.st === 'err')) { r = x; break; }
                    const er = document.querySelector('#mh-bt .mh-bad'); if (er) { r = { st: 'err', msg: er.textContent }; break; } await W(250); }
                  const ah = document.querySelector('#mh-bt a');
                  o.card = r && r.st === 'ok' ? { href: ah && ah.getAttribute('href'), cagr: r.net.cagr, mdd: r.net.mdd, gcagr: r.gross.cagr, from: r.from, to: r.to, sub: ((document.querySelector('#mh-bt') || {}).innerText || '').slice(0, 300) } : { err: r ? r.msg || 'err' : '계산 안 끝남' };
                  return o; }""") if page.evaluate("() => !!(window.MH && MH.setup && MH.setup.preset)") else None)
                wu = {'ver': '2.1', 'ticker': 'SOXL', 'custom': False, 'splits': 10, 'spc': '10', 'target': '100', 'big': '10', 'part': '4', 'capP': '6', 'lines': '5', 'shares': '2', 'exhaust': 'hold', 'cap': '20000',
                      'avgOff': '-1.5', 'money': 'simple', 'restart': 'rsi', 'rebase': False, 'ideal': True, 'fee': '0.1', 'tax': True, 'method': 'avg', 'harvest': True, 'divs': False, 'more': True}
                if pr is None: pr = {'u': {}, 'dis': True, 'live': 0, 'left': None, 'note': '', 'oldOk': False, 's': {}, 'sum': '', 'pre': [], 'card': {'err': '시작 화면 없음'}}
                bu = [k for k, v in wu.items() if pr['u'].get(k) != v]
                s_ = pr.get('s') or {}
                ws = {'version': '2.1', 'targetProfit': 100, 'splits': 10, 'partPct': 4, 'capPct': 6, 'lowerLocLines': 5, 'lowerLocShares': 2, 'exhaust': 'hold', 'totalCapital': 20000, 'ticker': 'SOXL',
                      'avgOff': -1.5, 'money': 'simple', 'restart': 'rsi', 'ideal': True, 'btFee': 0.1, 'btMethod': 'avg', 'btHarvest': True, 'btDivs': False, 'cycleNo': 1}
                bs = [k for k, v in ws.items() if s_.get(k) != v] + [k for k in ('btTax', 'rebase', 'tround') if k in s_]
                note = pr['note']
                nbad = [w for w in ('RSI 60 이하', '평단 괴리 −1.5%', '단리', '정액(소수 주)', '수수료 0.1%', '이동평균', '연말 절세', '분배금 끔', '그대로') if w not in note] + [w for w in ('빼고',) if w in note]
                if bu or bs or nbad or pr['dis'] or pr['live'] != 2 or pr['left'] is not None or not pr['oldOk']:
                    fail('muhan-backtest', '실행 기록 → 무한매수법 시작 이상 — 다른 칸 %s · 저장 설정 %s · 안내 %s · %r' % (bu, bs, nbad, {k: pr[k] for k in ('u', 'dis', 'live', 'left', 'oldOk', 's', 'note')}))
                if pr.get('pre'):
                    fail('muhan-backtest', '실행 기록 → 무한매수법: 넘어온 조건보다 예전 세션이 먼저 그려져 그 백테스트 카드까지 계산함 %r' % pr['pre'][:2])
                cd = pr.get('card') or {}
                if cd.get('err') or not cd.get('href'):
                    fail('muhan-backtest', '실행 기록으로 시작한 세션의 백테스트 카드 계산 실패: %s' % cd.get('err'))
                else:
                    miss = [x for x in ('ao=-1.5', 'm=simple', 'r=rsi', 'id=1', 'fe=0.1', 'tm=avg', 'hv=1', 'dv=0', 'x=hold', 'pt=4', 'cp=6', 'ln=5', 'sh=2') if x not in cd['href'].split('#', 1)[-1].split('&')]
                    page.goto('about:blank'); page.goto(base + cd['href'], wait_until='load')
                    page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().sn', timeout=90000)
                    sim = page.evaluate("(() => { const R = MBTdebug.R(); return { cagr: R.sn.cagr, mdd: R.sn.mdd, gcagr: R.sg.cagr, from: R.D.d[R.net.from], to: R.D.d[R.net.to], S: { avgOff: R.S.avgOff, money: R.S.money, restart: R.S.restart, ideal: R.S.ideal, fee: R.S.fee, method: R.S.method, harvest: R.S.harvest, divs: R.S.divs } }; })()")
                    if miss or abs(sim['cagr'] - cd['cagr']) > 1e-9 or abs(sim['mdd'] - cd['mdd']) > 1e-9 or abs(sim['gcagr'] - cd['gcagr']) > 1e-9 or sim['from'] != cd['from'] or sim['to'] != cd['to']:
                        fail('muhan-backtest', '실행 기록으로 시작한 세션의 카드 ≠ 시뮬레이터 — 주소에 빠짐 %s · 카드 %r · 시뮬레이터 %r' % (miss, cd, sim))
                    print('    실행 기록 → 기록 화면 카드 = 시뮬레이터: CAGR %.4f%% · MDD %.4f%% (%s~%s)' % (cd['cagr'] * 100, cd['mdd'] * 100, cd['from'], cd['to']), flush=True)
                page.evaluate("() => { localStorage.removeItem('muhan4-store'); localStorage.removeItem('mbt-history'); }")
            # 주소만으로 같은 조건 — 평단 괴리율·취득가액·연말 절세·분배금(V2.1) · T 반올림(V2.2) 이 주소에 남고 다시 열면 그대로
            for h, want in [('#v=2.1&t=SOXL&c=20000&sp=33&tg=12.5&pt=4&cp=6&bg=10&fe=0.1&ln=5&sh=2&x=hold&r=rsi&ao=-1.5&tm=avg&hv=1&dv=0',
                             {'ver': '2.1', 'tk': 'SOXL', 'cap': 20000, 'splits': 33, 'target': 12.5, 'part': 4, 'capP': 6, 'big': 10, 'fee': 0.1, 'lines': 5, 'shares': 2, 'exhaust': 'hold', 'restart': 'rsi', 'avgOff': -1.5, 'method': 'avg', 'harvest': True, 'divs': False}),
                            ('#v=2.2&t=TQQQ&c=10000&sp=40&tg=10&tr=c1&m=simple', {'ver': '2.2', 'tround': 'c1', 'money': 'simple', 'method': 'fifo', 'harvest': False, 'divs': True})]:
                page.goto('about:blank'); page.goto(base + 'muhan-backtest/' + h, wait_until='load')   # 주소 #만 바뀌면 새로 열리지 않으므로 빈 화면을 거쳐 다시 엶
                page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().S', timeout=60000)
                got = page.evaluate("(() => { const S = MBTdebug.R().S; return { S: S, hash: location.hash }; })()")
                bad_k = [k for k, v in want.items() if got['S'].get(k) != v]
                hs = got['hash'].lstrip('#').split('&')
                if bad_k or any(x not in hs for x in h.lstrip('#').split('&')):
                    fail('muhan-backtest', '주소 조건 복원/유지 실패 %s — %s · 주소 %s' % (h[:40], ', '.join('%s=%r' % (k, got['S'].get(k)) for k in bad_k), got['hash'][:160]))
            # 계산(cfgOf)에 쓰는 버전별 설정은 화면에도 칸이 있어야 함 — 주소로만 바뀌고 안 보이는 값이 없게 (V2.0·V2.1 평단 괴리율이 빠져 있었음)
            NEED = {'1.0': ['mb-tg', 'mb-big', 'mb-avgoff'], '2.0': ['mb-tg', 'mb-big', 'mb-pt', 'mb-cp', 'mb-avgoff'], '2.1': ['mb-tg', 'mb-big', 'mb-pt', 'mb-cp', 'mb-avgoff', 'mb-ln', 'mb-sh'],
                    '2.2': ['mb-tg', 'mb-big', 'mb-ln', 'mb-sh'], '3.0': ['mb-tg', 'mb-big', 'mb-ln', 'mb-sh', 'mb-rebase'], '4.0': ['mb-tg', 'mb-big', 'mb-ln', 'mb-sh', 'mb-nobig']}
            NOT = ['mb-tg', 'mb-big', 'mb-pt', 'mb-cp', 'mb-avgoff', 'mb-ln', 'mb-sh', 'mb-rebase', 'mb-nobig']
            for ver, ids in NEED.items():
                h = '#v=%s&t=TQQQ&c=10000&sp=40&tg=10%s' % (ver, '&ao=-2' if 'mb-avgoff' in ids else '')
                page.goto('about:blank'); page.goto(base + 'muhan-backtest/' + h, wait_until='load')
                page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().S', timeout=60000)
                got = page.evaluate("ids => ids.map(i => { const e = document.getElementById(i); return e ? (e.type === 'checkbox' ? 'chk' : e.value) : null; })", NOT)
                have = {i: v for i, v in zip(NOT, got) if v is not None}
                miss = [i for i in ids if i not in have]; extra = [i for i in have if i not in ids]
                if miss or extra or ('mb-avgoff' in ids and have.get('mb-avgoff') != '-2'):
                    fail('muhan-backtest', 'V%s 설정 칸이 계산과 다름 — 빠짐 %s · 남음 %s · 평단 괴리율 칸 %r' % (ver, miss, extra, have.get('mb-avgoff')))
            # 설정 1~7 접이식(종합소득세 계산기와 같은 .inc-sec) — 처음엔 1번만 펼침 · 접은 요약 = 지금 조건(기본값과 다르면 파란색) · 펼친 상태는 다시 그려도·새로 열어도 그대로 ·
            # 입력하는 동안 요약 갱신 · 모두 펼친 채 버전마다 좁은 화면 넘침 없음 · V4.0 고급엔 정액 단추 없음
            ST = "() => [...document.querySelectorAll('#mb-set .mb-acc')].map(d => ({ k: d.dataset.sec, open: d.open, v: d.querySelector('.inc-sec-v').textContent, on: d.querySelector('.inc-sec-v').classList.contains('on') }))"
            page.evaluate("() => { localStorage.removeItem('mbt-open'); localStorage.removeItem('mbt-settings'); }")
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/', wait_until='load')
            page.wait_for_function("document.querySelectorAll('#mb-set .mb-acc').length === 7", timeout=30000)
            a0 = page.evaluate(ST)
            if [x['k'] for x in a0] != ['ver', 'tk', 'per', 'rule', 'exh', 'tax', 'adv'] or [x['open'] for x in a0] != [True] + [False] * 6 or not all(x['v'] for x in a0) or any(x['on'] for x in a0):
                fail('muhan-backtest', '설정 접이식 처음 상태가 다름 (1번만 펼침 · 요약 · 기본값은 회색) %r' % a0)
            page.click('#mb-set .mb-acc[data-sec="rule"] > summary'); page.wait_for_timeout(450)
            page.evaluate("""() => document.querySelector('#mb-set [data-ver="2.1"]').click()"""); page.wait_for_timeout(150)
            a1 = page.evaluate(ST)
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/', wait_until='load')
            page.wait_for_function("document.querySelectorAll('#mb-set .mb-acc').length === 7", timeout=30000)
            a2 = page.evaluate(ST)
            page.focus('#mb-set .mb-acc[data-sec="ver"] > summary'); page.keyboard.press('Enter')
            try:   # 닫는 모션(220ms)이 끝날 때까지 — 고정 450ms 는 페이지가 바쁠 때(큰 스크립트·자료 처리) 모자라 가끔 '안 닫힘'으로 잘못 실패했음
                page.wait_for_function("() => { const d = document.querySelector('#mb-set .mb-acc[data-sec=\"ver\"]'); return d && !d.open && d._accTarget == null; }", timeout=5000)
            except Exception:
                pass   # 정말 안 닫히면 아래 a3 검사가 실패로 알림
            page.evaluate("""() => { const e = document.getElementById('mb-cap'); e.value = '25000'; e.dispatchEvent(new Event('input', { bubbles: true }));
                                     const t = document.getElementById('mb-tg'); t.value = '12.5'; t.dispatchEvent(new Event('input', { bubbles: true })); }""")
            a3 = {x['k']: x for x in page.evaluate(ST)}
            op = [True, False, False, True, False, False, False]
            if [x['open'] for x in a1] != op or [x['open'] for x in a2] != op or not a2[0]['v'].startswith('V2.1') or a3['ver']['open'] \
                    or '$25,000' not in a3['per']['v'] or not a3['per']['on'] or '최종 12.5%' not in a3['rule']['v'] or not a3['rule']['on']:
                fail('muhan-backtest', '설정 접이식 펼침 기억·입력 즉시 요약 실패 — 다시 그림 %r · 새로 엶 %r · 입력 뒤 %r' % ([x['open'] for x in a1], [x['open'] for x in a2], a3))
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/#v=2.1&t=SOXL&c=20000&sp=33&tg=12.5&pt=4&cp=6&bg=10&fe=0.1&ln=5&sh=2&x=hold&r=rsi&ao=-1.5&tm=avg&hv=1&dv=0', wait_until='load')
            page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().S', timeout=60000)
            a4 = {x['k']: x for x in page.evaluate(ST)}
            want = {'tk': ('SOXL · 반도체 3배', False), 'per': ('처음부터 오늘까지 · $20,000', True),
                    'rule': ('33분할 · 최종 12.5% · 1차 4% · 큰수 10% · 큰수 상한 +6% · 평단 괴리 −1.5% · 하방 LOC 5줄×2주', True),
                    'exh': ('목표가까지 보유 · 새 사이클 RSI 60 이하', True), 'tax': ('수수료 0.1% · 양도세 22%(이동평균) · 연말 절세 · 분배금 끔', True), 'adv': ('실제 주문(1주 단위)', False)}
            badw = ['%s %r' % (k, a4[k]) for k, (t, on) in want.items() if a4[k]['v'] != t or a4[k]['on'] != on]
            if badw:
                fail('muhan-backtest', '주소로 연 조건의 접은 요약이 다름: ' + ' / '.join(badw))
            # ㉝ 증권사 주문 거부(rj) — 주소 rj=s 왕복 · 7. 고급 설정 요약 · 결과의 세 가지 비교 = 엔진 직접(옵션·자료를 따로 만들어) · 로컬은 시가를 만들어 넣어 거부가 생기게
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/#v=1.0&t=SOXL&c=100000&sp=72&tg=52.5&bg=13&fe=0.25&x=recover&rj=s', wait_until='load')
            page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().cmp', timeout=90000)
            rjs = page.evaluate("""async (live) => {
              const W = ms => new Promise(r => setTimeout(r, ms)), out = [], okk = (n, c, i) => out.push([n, !!c, i == null ? '' : String(i).slice(0, 300)]);
              let R = MBTdebug.R(); const S = MBTdebug.S(), sa = document.getElementById('mb-sum-adv');
              okk('주소 rj=s → 그날 건너뛰기 · 고급 설정 요약(파란 글씨) · 주소 왕복', S.rej === 'skip' && R.rej && R.rej.mode === 'skip' && /(^|&|#)rj=s(&|$)/.test(location.hash) && /주문 거부 그날 건너뛰기/.test(sa.textContent) && sa.classList.contains('on'), location.hash + ' | ' + sa.textContent);
              if (!live) { const D0 = await MBT.load('SOXL'); D0.o = D0.c.map((c, i) => i ? (i % 3 === 0 ? D0.c[i - 1] * 0.93 : D0.c[i - 1]) : c);
                document.querySelector('#mb-set [data-act="run"]').click(); for (let i = 0; i < 400; i++) { const r2 = MBTdebug.R(); if (r2 && r2 !== R && r2.cmp) break; await W(150); } R = MBTdebug.R(); }
              const D = await MBT.load('SOXL'), F = R.S.tax ? await MBT.fxData().catch(() => null) : null, fx = F ? MBT.fxFor(D.d, F) : null, cap = 100000, cfg = Object.assign(MHV.defaults('1.0', 'SOXL'), { splits: 72, target: 52.5, big: 13, exhaust: 'recover', ideal: false });
              const base = { from: 1, to: D.d.length - 1, capital: cap, norm: 'auto', rows: false }, eq = (a, b) => ['final', 'cagr', 'mdd'].every(k => Math.abs((a[k] || 0) - (b[k] || 0)) <= 1e-9 * Math.max(1, Math.abs(a[k] || 0)));
              const bad = [], vals = {};
              for (const m of ['none', 'clamp', 'skip']) { const rj = m === 'none' ? null : { mode: m, cap: 1.2 };
                const A = MHV.run(cfg, D, Object.assign({}, base, { fee: 0.0025, sec: 0.0000206, divTax: 0.15, tax: fx ? { fx: i => fx[i], method: 'fifo', harvest: false } : null, rej: rj })), G = MHV.run(cfg, D, Object.assign({}, base, { fee: 0, sec: 0, divTax: 0, tax: null, rej: rj }));
                const a = MBT.stats(A, D, cap), g = MBT.stats(G, D, cap); vals[m] = [a.cagr, A.rj && A.rj.days];
                if (!R.cmp || !eq(R.cmp[m].sn, a) || !eq(R.cmp[m].sg, g) || JSON.stringify(R.cmp[m].rjN) !== JSON.stringify(A.rj)) bad.push(m); }
              okk('결과 거부 비교 3가지 = 엔진 직접 (포함·미포함 · 통계)', !bad.length && eq(R.sn, R.cmp.skip.sn), bad.join(',') + ' ' + JSON.stringify(vals));
              okk('거부가 실제로 생김 · 위 결과 = 그날 건너뛰기 · 거부 일수 표시', R.net.rj && R.net.rj.days > 0 && R.net.rj.miss <= R.net.rj.days && document.querySelector('.mb-rj').innerText.includes(R.net.rj.days.toLocaleString() + '일') && document.querySelector('.mb-rj tr.on').getAttribute('data-rj') === 'skip', JSON.stringify(R.net.rj));
              const tr = [...document.querySelectorAll('.mb-rj tbody tr')], pc = v => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v * 100).toFixed(2) + '%';
              okk('비교 표 3줄 = 계산 값', tr.length === 3 && ['none', 'clamp', 'skip'].every((m, i) => tr[i].cells[1].textContent === pc(R.cmp[m].sn.cagr)), tr.map(x => x.innerText.replace(/\\s+/g, ' ')).join(' | '));
              okk('계산 가정에 거부 설명', /증권사 주문 거부\\(그날 건너뛰기\\)/.test(document.querySelector('.mb-assume').innerText));
              return out; }""", not local)
            for nm, okv, info in rjs:
                if not okv:
                    fail('muhan-backtest', '주문 거부 ' + nm + (' — ' + info if info else ''))
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/#v=2.2&t=TQQQ&c=10000&sp=40&tg=10&rj=c&e=2012-12-31', wait_until='load')
            page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().cmp', timeout=90000)
            rjc = page.evaluate("() => [MBTdebug.S().rej, /(^|&|#)rj=c(&|$)/.test(location.hash), document.querySelectorAll('.mb-rj tbody tr').length, document.querySelector('.mb-rj tr.on').getAttribute('data-rj')]")
            if rjc != ['clamp', True, 3, 'clamp']:
                fail('muhan-backtest', '주소 rj=c → 한도로 낮춰 넣기 복원·비교 표 실패 %r' % rjc)
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/#v=2.2&t=TQQQ&c=10000&sp=40&tg=10&e=2012-12-31', wait_until='load')
            page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().S', timeout=90000)
            if page.evaluate("() => [MBTdebug.S().rej, !!MBTdebug.R().rej, !!document.querySelector('.mb-rj'), /rj=/.test(location.hash)]") != ['', False, False, False]:
                fail('muhan-backtest', '주소에 rj 가 없으면 거부 반영 안 함(카드 없음)이어야 함')
            # ㉞ 주문 넣는 때(ft) — 주소 ft=p 왕복 · 고급 설정 요약 · 결과의 세 시각 비교 = 엔진 직접(거부 처리 그날 건너뛰기와 함께) · 프리장 시작이면 거부 기준 = 전날 종가
            #   로컬은 이틀마다 시가 = 그날 고가로 만들어 넣어 정규장 시작 전과 차이가 생기게, 배포는 실제 시가
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/#v=1.0&t=SOXL&c=100000&sp=72&tg=52.5&bg=13&fe=0.25&x=recover&rj=s&ft=p', wait_until='load')
            page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().cmp && MBTdebug.R().fcmp', timeout=90000)
            fls = page.evaluate("""async (live) => {
              const W = ms => new Promise(r => setTimeout(r, ms)), out = [], okk = (n, c, i) => out.push([n, !!c, i == null ? '' : String(i).slice(0, 300)]);
              let R = MBTdebug.R(); const S = MBTdebug.S(), sa = document.getElementById('mb-sum-adv');
              okk('주소 ft=p → 프리장 시작 주문 · 고급 설정 요약(파란 글씨) · 주소 왕복(rj=s 와 함께)', S.fill === 'pre' && R.fill === 'pre' && /(^|&|#)ft=p(&|$)/.test(location.hash) && /(^|&|#)rj=s(&|$)/.test(location.hash) && /프리장 시작 주문/.test(sa.textContent) && sa.classList.contains('on'), location.hash + ' | ' + sa.textContent);
              if (!live) { const D0 = await MBT.load('SOXL'); D0.o = D0.c.map((c, i) => i % 2 === 0 && D0.h ? Math.max(D0.h[i], c) : i ? D0.c[i - 1] : c);
                document.querySelector('#mb-set [data-act="run"]').click(); for (let i = 0; i < 400; i++) { const r2 = MBTdebug.R(); if (r2 && r2 !== R && r2.cmp && r2.fcmp) break; await W(150); } R = MBTdebug.R(); }
              const D = await MBT.load('SOXL'), F = R.S.tax ? await MBT.fxData().catch(() => null) : null, fx = F ? MBT.fxFor(D.d, F) : null, cap = 100000, cfg = Object.assign(MHV.defaults('1.0', 'SOXL'), { splits: 72, target: 52.5, big: 13, exhaust: 'recover', ideal: false });
              const base = { from: 1, to: D.d.length - 1, capital: cap, norm: 'auto', rows: false }, eq = (a, b) => ['final', 'cagr', 'mdd'].every(k => Math.abs((a[k] || 0) - (b[k] || 0)) <= 1e-9 * Math.max(1, Math.abs(a[k] || 0)));
              const run = (fill, rj, net) => MHV.run(cfg, D, Object.assign({}, base, net ? { fee: 0.0025, sec: 0.0000206, divTax: 0.15, tax: fx ? { fx: i => fx[i], method: 'fifo', harvest: false } : null } : { fee: 0, sec: 0, divTax: 0, tax: null }, { rej: rj, fill }));
              const bad = [], vals = {};
              for (const m of ['none', 'open', 'pre']) { const f = m === 'none' ? null : m, A = run(f, { mode: 'skip', cap: 1.2 }, true), G = run(f, { mode: 'skip', cap: 1.2 }, false), a = MBT.stats(A, D, cap), g = MBT.stats(G, D, cap); vals[m] = [a.cagr, A.fx && A.fx.days, A.rj.days];
                const x = R.fcmp && R.fcmp[m]; if (!x || !eq(x.sn, a) || !eq(x.sg, g) || JSON.stringify(x.fxN) !== JSON.stringify(A.fx) || JSON.stringify(x.fxG) !== JSON.stringify(G.fx) || JSON.stringify(x.rjN) !== JSON.stringify(A.rj)) bad.push(m); }
              okk('결과 주문 넣는 때 비교 3가지 = 엔진 직접 (그날 건너뛰기와 함께 · 포함·미포함 · 통계) · 위 결과 = 프리장 시작', !bad.length && eq(R.sn, R.fcmp.pre.sn), bad.join(',') + ' ' + JSON.stringify(vals));
              okk('정규장 시작 전: 비싸게 팔린 날 있음 · 기존 계산은 통계 없음 · 정규장 시작 전·기존은 그날 시가 기준이라 거부 있음', R.fcmp.open.fxN.days > 0 && R.fcmp.none.fxN === null && R.fcmp.open.rjN.days > 0 && R.fcmp.none.rjN.days > 0, JSON.stringify(vals));
              const badr = [];
              for (const m of ['none', 'clamp', 'skip']) { const rj = m === 'none' ? null : { mode: m, cap: 1.2 }, A = run('pre', rj, true); if (!R.cmp || !eq(R.cmp[m].sn, MBT.stats(A, D, cap)) || JSON.stringify(R.cmp[m].rjN) !== JSON.stringify(A.rj)) badr.push(m); }
              okk('프리장 시작 × 거부 비교 3가지 = 엔진 직접 · 기준 전날 종가 → 상단 매수선 +13% 거부 0일 · 세 처리 같음', !badr.length && R.cmp.clamp.rjN.days === 0 && R.cmp.skip.rjN.days === 0 && R.cmp.skip.sn.final === R.cmp.none.sn.final, badr.join(',') + ' ' + JSON.stringify([R.cmp.clamp.rjN, R.cmp.skip.rjN]));
              const fc = document.querySelector('.mb-fl'), tr = fc ? [...fc.querySelectorAll('tbody tr')] : [], pc = v => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v * 100).toFixed(2) + '%';
              okk('주문 넣는 때 표 3줄 = 계산 값 · 고른 줄 = 프리장 시작 · 거부 열 · 카드 순서(주문 넣는 때 → 거부)', tr.length === 3 && ['none', 'open', 'pre'].every((m, i) => tr[i].cells[1].textContent === pc(R.fcmp[m].sn.cagr) && tr[i].getAttribute('data-fl') === m) && fc.querySelector('tr.on').getAttribute('data-fl') === 'pre' &&
                  tr[1].cells[4].textContent === R.fcmp.open.fxN.days.toLocaleString() + '일' && tr[0].cells[4].textContent === '—' && fc.querySelectorAll('thead th').length === 6 && !!(fc.compareDocumentPosition(document.querySelector('.mb-rj')) & 4), tr.map(x => x.innerText.replace(/\\s+/g, ' ')).join(' | '));
              const rjh = document.querySelector('.mb-rj').innerText, asm = document.querySelector('.mb-assume').innerText;
              okk('거부 카드 기준 = 전날 종가 × 1.2 · 계산 가정에 프리장 시작 · 거부 기준 전날 종가(근사라는 설명)', /전날 종가 × 1\\.2 \\(프리장 시작 주문\\)/.test(rjh) && /프리장 시작\\(한국 오후 5~6시\\) 주문/.test(asm) && /주문 넣는 때 가격\\(전날 종가 — 프리장 시작 주문\\)/.test(asm) && /프리장 시작의 전날 종가 기준은 근사/.test(asm) && /전날 종가로 근사/.test(document.querySelector('.mb-fl').innerText), rjh.slice(0, 120) + ' | ' + asm.slice(0, 200));
              document.querySelector('#mb-set [data-fill="open"]').click(); await W(80);
              const hp = [...document.querySelectorAll('#mb-set .mh-help')].map(e => e.textContent).join(' ');   /* 접힌 칸 안 글자도 (innerText 는 접힌 칸에서 빈 글자) */
              okk('7. 고급 설정 단추로 정규장 시작 전 → 조건·설명·요약 바뀜 (주소는 실행 때)', MBTdebug.S().fill === 'open' && /정규장 시작 전 주문: 정규장이/.test(hp) && /정규장 시작 전 주문/.test(document.getElementById('mb-sum-adv').textContent) && /주문 넣는 때 가격\\(그날 시가\\)/.test(hp), [MBTdebug.S().fill, /정규장 시작 전 주문: 정규장이/.test(hp), document.getElementById('mb-sum-adv').textContent, /주문 넣는 때 가격\\(그날 시가\\)/.test(hp)].join(' | '));
              document.querySelector('#mb-set [data-fill=""]').click(); await W(60);
              okk('기존 계산으로 되돌림 → 요약에서 빠짐', MBTdebug.S().fill === '' && !/정규장|프리장/.test(document.getElementById('mb-sum-adv').textContent), document.getElementById('mb-sum-adv').textContent);
              return out; }""", not local)
            for nm, okv, info in fls:
                if not okv:
                    fail('muhan-backtest', '주문 넣는 때 ' + nm + (' — ' + info if info else ''))
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/#v=2.2&t=TQQQ&c=10000&sp=40&tg=10&ft=o&e=2012-12-31', wait_until='load')
            page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().fcmp', timeout=90000)
            flo = page.evaluate("() => [MBTdebug.S().fill, /(^|&|#)ft=o(&|$)/.test(location.hash), document.querySelectorAll('.mb-fl tbody tr').length, document.querySelector('.mb-fl tr.on').getAttribute('data-fl'), !!document.querySelector('.mb-rj'), document.querySelectorAll('.mb-fl thead th').length]")
            if flo != ['open', True, 3, 'open', False, 5]:
                fail('muhan-backtest', '주소 ft=o → 정규장 시작 전 복원·비교 표 실패 %r' % flo)
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/#v=2.2&t=TQQQ&c=10000&sp=40&tg=10&e=2012-12-31', wait_until='load')
            page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().S', timeout=90000)
            if page.evaluate("() => [MBTdebug.S().fill, !!MBTdebug.R().fill, !!document.querySelector('.mb-fl'), /ft=/.test(location.hash), MBTdebug.R().net.fx]") != ['', False, False, False, None]:
                fail('muhan-backtest', '주소에 ft 가 없으면 기존 계산(카드 없음 · fx 통계 없음)이어야 함')
            page.evaluate("() => localStorage.setItem('mbt-open', JSON.stringify({ ver: true, tk: true, per: true, rule: true, exh: true, tax: true, adv: true }))")
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/', wait_until='load')
            page.wait_for_function("document.querySelectorAll('#mb-set .mb-acc[open]').length === 7", timeout=30000)
            for ver in ['1.0', '2.0', '2.1', '2.2', '3.0', '4.0']:
                page.set_viewport_size({'width': 1280, 'height': 900})
                page.evaluate("v => document.querySelector('#mb-set [data-ver=\"' + v + '\"]').click()", ver); page.wait_for_timeout(120)
                for w in widths:
                    page.set_viewport_size({'width': w, 'height': 900}); page.wait_for_timeout(80)
                    r = page.evaluate(OVERFLOW_JS)
                    sw = page.evaluate("() => { const e = document.getElementById('mb-set'); return [e.scrollWidth, e.clientWidth]; }")   # 설정 칸은 스크롤 상자라 OVERFLOW_JS 가 안을 보지 않음
                    if r['sw'] > r['vw'] + 1 or r['out'] or sw[0] > sw[1] + 1:
                        fail('muhan-backtest', 'V%s 설정 모두 펼침 %dpx 넘침 (문서 %dpx · 설정 칸 %d > %dpx)%s' % (ver, w, r['sw'], sw[0], sw[1], (' · ' + ', '.join(r['out'])) if r['out'] else ''))
            adv = page.evaluate("() => { const d = document.querySelector('#mb-set .mb-acc[data-sec=\"adv\"]'); return [!!d.querySelector('[data-ideal]'), d.querySelector('.inc-sec-in').innerText]; }")
            if adv[0] or '1주 단위' not in adv[1]:
                fail('muhan-backtest', 'V4.0 고급 설정에 계산에 안 쓰는 정액 단추가 있음 %r' % adv)
            page.set_viewport_size({'width': 1280, 'height': 900})
            page.evaluate("() => { localStorage.removeItem('mbt-open'); localStorage.removeItem('mbt-settings'); }")
            # 장중에 저장된 오늘 일봉은 백테스트에서 뺌 (TQQQ·SOXL = etfcagr.json 경로 · 뉴욕 평일 16:00 ET 전)
            oc = page.evaluate("""() => { const B = window.MBT, U = (y, mo, d, h, mi) => Date.UTC(y, mo - 1, d, h, mi), dn = s => B.dnum(s), R = [];
              const s = { d0: dn('2026-10-12'), dd: [1], c: [10, 11], h: [10.5, 11.5], div: [[dn('2026-10-12'), 0.05], [dn('2026-10-13'), 0.1]] };
              const a = B.fromCagr(s, U(2026, 10, 13, 18, 0)), b = B.fromCagr(s, U(2026, 10, 13, 20, 30)), c = B.fromCagr(s, U(2026, 10, 14, 13, 0));
              R.push(['openDayNY 화 14:00 EDT', B.openDayNY(U(2026, 10, 13, 18, 0)) === '2026-10-13'], ['openDayNY 16:30 EDT', B.openDayNY(U(2026, 10, 13, 20, 30)) === ''],
                     ['openDayNY 토요일', B.openDayNY(U(2026, 10, 17, 15, 0)) === ''], ['openDayNY 15:30 EST', B.openDayNY(U(2026, 12, 15, 20, 30)) === '2026-12-15'],
                     ['장중 → 오늘 일봉 뺌', a.d.length === 1 && a.c.length === 1 && a.h.length === 1 && a.dv.length === 1 && a.dv[0] === 0.05],
                     ['마감 뒤 → 오늘 일봉 씀', b.d.length === 2 && b.d[1] === '2026-10-13' && b.c[1] === 11 && b.h[1] === 11.5 && b.dv[1] === 0.1],
                     ['다음 날 → 그대로', c.d.length === 2]);
              return R.filter(x => !x[1]).map(x => x[0]); }""")
            for t in oc:
                fail('muhan-backtest', '장중 일봉 빼기 검사 실패: ' + t)
            if local:   # 시세 수집기가 etfcagr.json 에 장중 값을 넣지 않고, 마감 15분 뒤 확정 일봉을 받는지 (네트워크 없이)
                bot_etfcagr_check(fail)
            # 상장 전 결과가 재현 가격·추정 고가 탓으로 크게 달라지면(오차 카드 ② |d| ≥ 5%p) 결과 위 ⚠ 알림 — 알림 ⇔ |d| ≥ 5%p
            # (로컬 합성 자료는 상장 뒤 재현이 없어 d 가 비므로, 계산된 결과의 d 를 바꿔 다시 그려 확인)
            page.goto('about:blank'); page.goto(base + 'muhan-backtest/#v=2.2&t=TQQQ&c=10000&sp=40&tg=10&p=1', wait_until='load')
            page.wait_for_function('window.MBTdebug && MBTdebug.R() && MBTdebug.R().pre && MBTdebug.R().pre.err', timeout=90000)
            w = page.evaluate("""async () => { const W = ms => new Promise(r => setTimeout(r, ms)), R = MBTdebug.R(), out = { d0: R.pre.err.d == null ? null : R.pre.err.d };
              const has = () => { const w = document.querySelector('.mb-warns'); return !!w && /상장 전 구간 결과는 믿기 어려워요/.test(w.innerText); };
              const redraw = async () => { document.querySelector('[data-view="gross"]').click(); await W(80); document.querySelector('[data-view="net"]').click(); await W(80); };
              out.w0 = has(); R.pre.err.d = 0.2; await redraw(); out.w20 = has() && document.querySelector('.mb-warns').innerText.includes('+20.0%p');
              R.pre.err.d = -0.051; await redraw(); out.wm = has(); R.pre.err.d = 0.01; await redraw(); out.w1 = has(); return out; }""")
            print('    상장 전 재현 차이 알림: 로컬 d %s · 20%%p → %s · −5.1%%p → %s · 1%%p → %s' % (w['d0'], w['w20'], w['wm'], w['w1']), flush=True)
            if w['w0'] != (w['d0'] is not None and abs(w['d0']) >= 0.05) or not w['w20'] or not w['wm'] or w['w1']:
                fail('muhan-backtest', '상장 전 재현 차이 알림이 d 와 맞지 않음 %r' % w)
            bad = [t for t, u in errs if not ignorable(t, u)]
            for t in bad[:3]:
                fail('muhan-backtest', '콘솔 오류: ' + t[:200])
        # 밸류리밸런싱 VR 5.0 — 엔진(라오어 원문 표·공식 그대로)·백테스트 재현·기록 화면 흐름
        if os.path.isdir(os.path.join(ROOT, 'vr')):
            print('[VR] 밸류리밸런싱', flush=True)
            errs.clear()
            page.set_viewport_size({'width': 390, 'height': 844})
            page.goto(base + 'vr/', wait_until='load'); page.wait_for_timeout(1500)
            page.evaluate("localStorage.removeItem('vr5-store'); localStorage.removeItem('vr5-sync')")
            page.reload(wait_until='load'); page.wait_for_timeout(2500)
            v = page.evaluate("""async () => {
              const R = [], ok = (name, c, info) => R.push({ name, ok: !!c, info }), W = ms => new Promise(r => setTimeout(r, ms)), E = window.VRE, $ = s => document.querySelector(s);
              if (!E || !window.VRdebug) return [{ name: 'VRE·VRdebug 없음', ok: false }];
              const t1 = E.buyTable(10509.46, 176, 383.14, 1e9, 5).map(r => r.price + '/' + r.pool).join(' ');
              ok('원문 매수표 ① (최소값 10,509.46 · 176개)', t1 === '59.71/323.43 59.38/264.05 59.04/205.01 58.71/146.3 58.39/87.91', t1);
              const t2 = E.buyTable(4599.89, 98, 929.09, 1e9, 12).map(r => r.price).join(' ');
              ok('원문 매수표 ② (최소값 4,599.89 · 98개)', t2 === '46.94 46.46 46 45.54 45.1 44.66 44.23 43.81 43.4 42.99 42.59 42.2', t2);
              const nx = E.next(9000, 1000, 10, 'acc', 250);
              ok('원문 V 계산 예 (9,000 + 1,000/10 + 250 = 9,350)', nx.V === 9350 && nx.pool === 1250, nx);
              ok('밴드 ±15% · 인출은 Pool 이 있는 만큼만', E.band(10000, 0.15).min === 8500 && E.band(10000, 0.15).max === 11500 && E.next(10000, 50, 20, 'wd', 100).flow === -50, '');
              ok('Pool 한도 안에서만 매수표', E.buyTable(8500, 100, 1000, 500, 999).reduce((s, r) => s + r.price, 0) <= 500.0001, '');
              const mx = E.sellTable(11500, 100, 0, 3); ok('매도표 = 최대값 ÷ 팔기 전 개수', mx[0].price === 115 && mx[1].price === 116.16 && mx[0].n === 99, mx);
              for (let i = 0; i < 40 && document.querySelectorAll('#vrbt tbody tr').length < 15; i++) await W(250);
              const rows = [...document.querySelectorAll('#vrbt table')].map(t => t.querySelectorAll('tbody tr').length);
              ok('백테스트 표 (그냥 보유 + G 7개 · 원문 비교 7줄)', rows[0] === 8 && rows[1] === 7, rows);
              const diffs = [...document.querySelectorAll('#vrbt table')][1] ? [...[...document.querySelectorAll('#vrbt table')][1].querySelectorAll('tbody tr')].map(tr => parseFloat(tr.cells[3].textContent.replace('−', '-'))) : [];
              ok('라오어 공개 수치 재현 (G 10~100, 연평균 차이 0.3%p 이내)', diffs.length === 7 && diffs.slice(1).every(d => Math.abs(d) <= 0.3), diffs);
              $('[data-vi="setup.n"]').value = '100'; $('[data-vi="setup.n"]').dispatchEvent(new Event('input', { bubbles: true }));
              const p = $('[data-vi="setup.pool"]'); p.value = '1000'; p.dispatchEvent(new Event('input', { bubbles: true }));
              const px = $('[data-vi="setup.px"]'); px.value = '50'; px.dispatchEvent(new Event('input', { bubbles: true }));
              $('[data-va="setup-ok"]').click(); await W(200);
              const c1 = VRdebug.store.accs[0].cycles[0], d = VRdebug.derive();
              ok('계좌 시작: V = 개수 × 현재가 · 밴드 · 매수 한도 75%', c1 && c1.V === 5000 && d.bd.min === 4250 && d.bd.max === 5750 && d.lim === 750 && d.bt.length > 0 && d.bt[0].price === 42.5, c1);
              $('[data-va="close-open"]').click(); await W(150);
              const n = $('[data-vi="close.n"]'); n.value = '100'; n.dispatchEvent(new Event('input', { bubbles: true }));
              const cp = $('[data-vi="close.pool"]'); cp.value = '1000'; cp.dispatchEvent(new Event('input', { bubbles: true })); await W(100);
              $('[data-va="close-ok"]').click(); await W(200);
              const cs = VRdebug.store.accs[0].cycles;
              ok('사이클 마감 → 다음 V = 5,000 + 1,000/10 + 250 = 5,350 · Pool 1,250', cs.length === 2 && cs[0].end && cs[1].V === 5350 && cs[1].pool === 1250 && cs[1].flow === 250, cs.map(c => [c.V, c.pool]));
              $('[data-va="view"][data-v="hist"]').click(); await W(300);
              ok('기록 탭: 그래프·표', !!document.getElementById('vr-chart') && document.querySelectorAll('.vr-tbl.hist .vr-tr').length === 3, '');
              ok('저장 (이 기기)', JSON.parse(localStorage.getItem('vr5-store')).accs[0].cycles.length === 2, '');
              return R;
            }""")
            for t in v:
                if not t['ok']:
                    fail('vr', '%s: %s' % (t['name'], json.dumps(t.get('info'), ensure_ascii=False)))
            page.reload(wait_until='load'); page.wait_for_timeout(1200)
            if page.evaluate("window.VRdebug ? VRdebug.store.accs[0].cycles.length : -1") != 2:
                fail('vr', '새로고침 뒤 기록이 남아 있지 않음')
            page.evaluate("localStorage.removeItem('vr5-store')")
            for t in [t for t, u in errs if not ignorable(t, u)][:3]:
                fail('vr', '콘솔 오류: ' + t[:200])
            page.set_viewport_size({'width': 1440, 'height': 900})
        # 밸류리밸런싱 VR 5.0 백테스트 — 엔진(tests/vr_bt_test.js) · 화면 · 기록 화면 카드 (tests/vr_bt_ui.py)
        if os.path.isdir(os.path.join(ROOT, 'vr-backtest')):
            import vr_bt_ui
            vr_bt_ui.check(page, base, local, fail, errs, ignorable, widths, OVERFLOW_JS)
        # 72루틴 — 무한매수법 기록 화면(mhApp) 고정 규칙 프로필: 시작 화면·수수료 기본값·용어·기록 그래프·실시간 · 카드 = 엔진·시뮬레이터 · 상장 전 · 크게 보기 · 중간 진입 · 계정 저장 (tests/t72_ui.py)
        if os.path.isdir(os.path.join(ROOT, '72')):
            import t72_ui
            page.goto('about:blank')   # 같은 출처의 다른 탭(앞 검사의 VR 화면)이 가짜 로그인(localStorage 공유)에 반응해 실제 Worker 401 → 로그아웃시키지 않게
            t72_ui.check(apage, base, local, fail, errs, ignorable, widths, OVERFLOW_JS)   # 따로 연 탭에서(가짜 로그인이 다른 탭에 번지지 않게 — 2026-12-06 공개 뒤엔 잠금 해제는 필요 없음)
        # 홈 첫 화면 — AI 시대, 노동자에서 자본가로: 두 힘·하나의 답 숫자 · 데이터 탭 · 직업 검색
        print('[홈] 첫 화면', flush=True)
        errs.clear()
        page.set_viewport_size({'width': 1440, 'height': 900})
        page.goto(base, wait_until='load'); page.wait_for_timeout(2500)
        h = page.evaluate("""async () => {
          const R = [], ok = (name, v, info) => R.push({ name, ok: !!v, info }), t = id => (document.getElementById(id) || {}).textContent || '', W = ms => new Promise(r => setTimeout(r, ms));
          ok('제목에 "노동자에서 자본가로"', /노동자에서 자본가로/.test(document.querySelector('#page-home h1').textContent) && /AI/.test(document.querySelector('#page-home h1').textContent), '');
          ok('두 힘·하나의 답 카드 3개 · 숫자 채워짐', document.querySelectorAll('.hm-f').length === 3 && ['hm-k-cpi', 'hm-k-seoul', 'hm-k-spy'].every(id => /^연 [+−-]?\\d/.test(t(id))), ['hm-k-cpi', 'hm-k-seoul', 'hm-k-spy'].map(t));
          ok('아이콘: 메뉴와 같은 선 아이콘(SVG) · 그림 문자 없음', document.querySelectorAll('.hm-tools .dc-ico svg').length === 12 && document.querySelectorAll('.hm-f-k .dc-ico svg, .hm-dtabs .dc-ico svg').length === 7 && !/\\p{Extended_Pictographic}/u.test(document.getElementById('page-home').textContent), (document.getElementById('page-home').textContent.match(/\\p{Extended_Pictographic}/gu) || []).slice(0, 5));
          ok('많이 찾는 도구 12개(ETF 차트 비교 포함 · 무한매수법 자리) · 6단계', document.querySelectorAll('.hm-tools .hm-tool').length === 12 && !!document.querySelector('.hm-tools a[href="etf-compare/"] svg') && !document.querySelector('.hm-tools a[href="muhan/"]') && document.querySelectorAll('.hm-ps').length === 6, '');
          const panels = () => [...document.querySelectorAll('[data-hp-panel]')].map(p => p.hidden);
          ok('데이터 탭: 처음엔 첫 주제만', JSON.stringify(panels()) === '[false,true,true,true]', panels());
          document.querySelector('.hm-dtabs [data-hp="3"]').click(); await W(400);
          const c = document.getElementById('hm-c-chart').getBoundingClientRect();
          ok('데이터 탭 전환 → 숨어 있던 차트가 칸에 맞게 그려짐', JSON.stringify(panels()) === '[true,true,true,false]' && c.width > 200 && c.height > 100, [panels(), c.width, c.height]);
          document.querySelector('.hm-dtabs [data-hp="0"]').click();
          const q = document.getElementById('hm-job-q'); q.value = '자산운용가'; q.dispatchEvent(new Event('input', { bubbles: true })); await W(80);
          ok('직업 검색 제안 → 직업 수명 주소', /job-life\\/#job=%ED%8E%80%EB%93%9C/.test((document.querySelector('#hm-job-sug a') || {}).href || ''), (document.querySelector('#hm-job-sug a') || {}).href);
          return R;
        }""")
        for t in h:
            if not t['ok']:
                fail('home', '%s: %s' % (t['name'], json.dumps(t.get('info'), ensure_ascii=False)))
        for t in [t for t, u in errs if not ignorable(t, u)][:3]:
            fail('home', '콘솔 오류: ' + t[:200])
        # 나의 직업 수명 — 데이터(776개·21분야)·모델 방향·연구 순서·검색·순위·주소·공유
        if os.path.isdir(os.path.join(ROOT, 'job-life')):
            print('[4] 나의 직업 수명', flush=True)
            errs.clear()
            page.goto(base + 'job-life/#job=' + '간호사', wait_until='load'); page.wait_for_timeout(2000)
            z = page.evaluate("""async () => {
              const J = window.JL, D = window.JLdebug, R = [], W = ms => new Promise(r => setTimeout(r, ms));
              if (!J || !D) return [{ name: 'JL·JLdebug 없음', ok: false }];
              const ok = (name, v, info) => R.push({ name, ok: !!v, info });
              const jobs = D.jobs(), on = (x, sp) => { const r = J.calc(x, sp || 'mid'); return r.onset == null ? 99 : r.onset; };
              const names = new Set(jobs.map(x => x.n)), als = jobs.flatMap(x => x.al);
              ok('직업 776개 · 업무 합 10 · 값 범위 · 이름 중복 없음', jobs.length === 776 && names.size === 776 && jobs.every(x => x.D + x.P + x.H === 10 && x.R >= 1 && x.R <= 5 && x.J >= 1 && x.J <= 5 && x.L >= 0 && x.L <= 3), jobs.length);
              ok('별칭이 다른 직업 이름·별칭과 겹치지 않음', new Set(als).size === als.length && als.every(a => !names.has(a)), '');
              ok('분야 21개 · 분야마다 직업·잃을 일/남을 일 있음', J.CATS.length === 21 && J.CATS.every(k => jobs.some(x => x.c === k) && J.LOSE_KEEP[k] && J.LOSE_KEEP[k][0].length && J.LOSE_KEEP[k][1].length), J.CATS.length);
              let mono = 0;
              jobs.forEach(x => {
                const a = on(x), j = on(Object.assign({}, x, { J: Math.min(5, x.J + 1) })), l = on(Object.assign({}, x, { L: Math.min(3, x.L + 1) })), r = on(Object.assign({}, x, { R: Math.max(1, x.R - 1) }));
                if (j < a - 1e-9 || l < a - 1e-9 || r < a - 1e-9 || !(on(x, 'fast') <= a && a <= on(x, 'slow'))) mono++;
              });
              ok('모델 방향: 판단·면허↑ 반복성↓ 이면 늦어짐 · 빠름 ≤ 보통 ≤ 느림', mono === 0, mono + '개 위반');
              const by = n => { const x = J.byName(n); return x ? on(x) : -1; };
              const early = ['콜센터 상담원', '번역가', '데이터 입력원', '경리'].map(by), late = ['요양보호사', '배관공', '간호사', '외과 의사', '헤어디자이너'].map(by);
              ok('연구 순서: 고노출(상담·번역·입력·경리) < 저노출(돌봄·설비·간호·외과·미용)', Math.min(...early) >= 0 && Math.max(...early) < Math.min(...late), [early, late]);
              ok('한국은행 고노출 직업(회계사·펀드매니저)이 돌봄·현장보다 이름', by('공인회계사') >= 0 && Math.max(by('공인회계사'), by('펀드매니저')) < Math.min(by('요양보호사'), by('배관공')), '');
              ok('검색: 별칭·부분 일치', J.find('자산운용가').n === '펀드매니저' && J.find('개발자').n === '소프트웨어 개발자' && J.suggest('간호', 8).length >= 3 && J.POP.every(n => J.byName(n)), '');
              const t = id => document.getElementById(id).textContent, res = document.getElementById('jl-res');
              ok('주소 #job=간호사 로 결과가 열림', !res.hidden && t('jl-r-name') === '간호사' && /\\d/.test(t('jl-r-big')) && document.querySelectorAll('#jl-r-tl li').length >= 3, t('jl-r-name'));
              ok('분야 아이콘: 선 아이콘(SVG) · 그림 문자 없음', document.querySelectorAll('#jl-all .jl-ico svg').length === 30 && document.querySelectorAll('#jl-pop .e svg').length === 8 && document.querySelectorAll('#jl-cats svg').length === 21 && !!document.querySelector('#jl-r-ico svg') && !/\\p{Extended_Pictographic}/u.test(['jl-pop', 'jl-top', 'jl-all', 'jl-cats', 'jl-rand', 'jl-r-ico'].map(t).join('')), '');
              ok('많이 찾는 직업 8개 · TOP 5 · 순위 30줄 · 분야 버튼 22개', document.querySelectorAll('#jl-pop .jl-card').length === 8 && document.querySelectorAll('#jl-top .jl-row').length === 5 && document.querySelectorAll('#jl-all .jl-row').length === 30 && document.querySelectorAll('#jl-cats button').length === 22, '');
              const q = document.getElementById('jl-q'); q.value = '자산운용가'; q.dispatchEvent(new Event('input', { bubbles: true })); await W(80);
              const first = (document.querySelector('#jl-sug li[data-job]') || {}).textContent || '';
              q.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true })); await W(150);
              ok('검색창: 제안 → Enter 로 결과', /펀드매니저/.test(first) && t('jl-r-name') === '펀드매니저' && document.getElementById('jl-sug').hidden, [first, t('jl-r-name')]);
              const mid = t('jl-r-big'); document.querySelector('.fc-seg[data-name="jl-spd"] [data-v="slow"]').click(); await W(150);
              ok('속도 느림으로 바꾸면 수명이 바뀜', t('jl-r-big') !== mid, [mid, t('jl-r-big')]);
              document.querySelector('.fc-seg[data-name="jl-spd"] [data-v="mid"]').click(); await W(100);
              document.querySelector('#jl-cats [data-cat="med"]').click(); await W(100);
              const medOk = [...document.querySelectorAll('#jl-all .jl-row')].every(li => J.byName(li.dataset.job).c === 'med');
              document.querySelector('#jl-sort [data-v="desc"]').click(); await W(100);
              const rows = [...document.querySelectorAll('#jl-all .jl-row')].map(li => by(li.dataset.job));
              ok('분야 거르기 · 늦은 순 정렬', medOk && rows.length > 5 && rows[0] >= rows[rows.length - 1], rows.slice(0, 3));
              document.querySelector('#jl-cats [data-cat="all"]').click(); document.querySelector('#jl-sort [data-v="asc"]').click(); await W(80);
              document.getElementById('jl-morebtn').click(); await W(100);
              const nRows = () => document.querySelectorAll('#jl-all .jl-row').length, no1 = () => +(document.querySelector('#jl-all .jl-no') || {}).textContent;
              ok('더 보기 (30 → 60줄, 페이지 1·2 함께 표시)', nRows() === 60 && document.querySelectorAll('#jl-pager .dv-pg.active').length === 2, nRows());
              document.querySelector('#jl-pager .dv-pg[data-pg="3"]').click(); await W(100);
              ok('페이지 3 → 61~90위만', nRows() === 30 && no1() === 61 && /61–90 \\/ 776/.test(t('jl-pager')), [nRows(), no1(), t('jl-pager')]);
              const gi = document.querySelector('#jl-pager .dv-pg-go input'); gi.value = 26; document.querySelector('#jl-pager .dv-pg-gobtn').click(); await W(150);
              ok('번호 입력 이동(26쪽 = 마지막 26줄) · 다음 버튼 꺼짐', nRows() === 26 && no1() === 751 && document.getElementById('jl-morebtn').hidden && document.querySelector('#jl-pager [aria-label="다음 페이지"]').disabled, [nRows(), no1()]);
              document.querySelector('#jl-pager .dv-pg[data-pg="1"]').click(); await W(100);
              const row = document.querySelectorAll('#jl-all .jl-row')[3]; row.click(); await W(150);
              ok('순위 줄을 누르면 그 직업 결과', t('jl-r-name') === row.dataset.job && location.hash === '#job=' + encodeURIComponent(row.dataset.job), [t('jl-r-name'), location.hash]);
              ok('은퇴 비교(4% 규칙)·공유 카드', /4% 규칙/.test(t('jl-cap')) && window.dcShareSpec && window.dcShareSpec['job-life'] && window.dcShareSpec['job-life'].title.indexOf(row.dataset.job) === 0, '');
              const d = document.getElementById('jl-d'); d.value = 0; d.dispatchEvent(new Event('input', { bubbles: true })); await W(80);
              ok('내 일에 맞게 조정 → 표시', /조정/.test(t('jl-r-cat')), t('jl-r-cat'));
              document.getElementById('jl-close').click(); await W(80);
              ok('닫기 → 결과·공유 카드 비움', res.hidden && window.dcShareSpec['job-life'] === null && !/job=/.test(location.hash), '');
              return R;
            }""")
            for t in z:
                if not t['ok']:
                    fail('job-life', '%s: %s' % (t['name'], json.dumps(t.get('info'), ensure_ascii=False)))
            for t in [t for t, u in errs if not ignorable(t, u)][:3]:
                fail('job-life', '콘솔 오류: ' + t[:200])
        # ETF 차트 비교 — 보기 2가지(시장가·기준가)·기간·MAX(가장 늦게 상장한 ETF 기준)·계산·정렬·재투자 수수료·검색·최대 10개·원화 환산·주소 복원·묶음 버튼·자료 없음
        if os.path.isdir(os.path.join(ROOT, 'etf-compare')):
            print('[ETF] ETF 차트 비교', flush=True)
            errs.clear()
            epoch = _dt.date(1970, 1, 1)
            ready = ("() => window.ECXdebug && ECXdebug.S.ready && ECXdebug.S.sel.length && !Object.keys(ECXdebug.S.pend).length"
                     " && !Object.keys(ECXdebug.S.distP).length && !Object.keys(ECXdebug.S.exP).length && !Object.keys(ECXdebug.S.pgP).length"
                     " && !Object.keys(ECXdebug.S.btP).length && !Object.keys(ECXdebug.S.depP).length"   # 상장 전 백테스트 식 묶음·재료까지
                     " && ECXdebug.S.sel.every(s => !ECXdebug.S.data[s.k + s.c] || ECXdebug.prepOf(s))"
                     " && (!ECXdebug.S.fx || ECXdebug.S.fxd)")
            del ETF_LOG[:]
            page.set_viewport_size({'width': 1280, 'height': 900})
            page.goto('about:blank'); page.goto(base + 'etf-compare/', wait_until='load')
            try:
                page.wait_for_function(ready, timeout=45000)
                x = page.evaluate(ETF_JS, local)
            except Exception as ex:
                x = {'R': [{'name': '화면 준비·검사 실행', 'ok': False, 'info': str(ex)[:200]}], 'm': {}, 'S1y': 0, 'maxS': 0, 'late': False, 'ix': {}}
            for t in x['R']:
                if not t['ok']:
                    fail('etf-compare', '%s: %s' % (t['name'], json.dumps(t.get('info'), ensure_ascii=False)))
            if local:   # 합성 일봉·분배 → 숫자까지 (실제 달력처럼 국내 2025-10-03~09 휴장 → 1Y 기준은 10-02 종가)
                log = list(ETF_LOG)
                if x['S1y'] != (_dt.date(2025, 10, 9) - epoch).days:
                    fail('etf-compare', '1Y 기준일 %s (기대 2025-10-09)' % x['S1y'])
                keys = ['K069500', 'K360750', 'USPY', 'UQQQ']
                for mode in ('px', 'nav'):
                    got, exp = x['m'].get(mode, {}), etf_expect(keys, x['S1y'], mode)
                    if sorted(got) != sorted(keys):
                        fail('etf-compare', '%s 1Y 표 종목 %s (기대 %s)' % (mode, sorted(got), keys)); continue
                    for k in keys:
                        etf_cmp(fail, '%s 1Y %s' % (mode, k), got[k], exp[k])
                n = etf_expect(keys, x['S1y'], 'nav')
                if not (n['K069500']['nk'] > 0 and n['K069500']['na'] > 0 and n['K360750']['nk'] == n['K360750']['n'] > 0 and n['USPY']['n'] > 0):
                    fail('etf-compare', '합성 자료가 과세표준 공개·평균 비율·미국 배당을 모두 담지 못함: %s' % {k: [v['n'], v['nk'], v['na']] for k, v in n.items()})
                for ik, rk in (('IKOSPI', 'KKOSPI'), ('ISPX', 'U^GSPC')):   # 지수: 네이버 KOSPI · 야후 ^GSPC 합성 일봉의 종가 비율
                    e1, g1 = etf_expect([rk], x['S1y'], 'px')[rk], (x.get('ix') or {}).get('px', {}).get(ik)
                    if not g1 or abs(g1['ret'] - e1['ret']) > 1e-9 or abs(((x.get('ix') or {}).get('nav', {}).get(ik) or {}).get('ret', 9) - e1['ret']) > 1e-9:
                        fail('etf-compare', '지수 %s 1Y 수익률: 화면 %s · 기대 %.10f' % (ik, g1 and g1['ret'], e1['ret']))
                if x['maxS'] != (ETF_FIRST['K0167A0'] - epoch).days or not x['late']:
                    fail('etf-compare', 'MAX 기준일 %s (기대 2026-03-17 = 가장 늦게 상장한 0167A0) · 1Y 기간 중 상장 %s' % (x['maxS'], x['late']))
                # 기간설정 2026-05-09 ~ 2026-09-09 (시가 기준) — 야후에 빠진 기준일(K360750 05-11)·끝날(K498400 09-09)도 실제 가격으로
                want = {'K069500': 'K069500', 'K360750': 'K360750', 'K498400': 'K498400', 'USPY': 'USPY', 'IKOSPI': 'KKOSPI'}
                ce = etf_expect(list(want.values()), (_dt.date(2026, 5, 9) - epoch).days, 'px', E=(_dt.date(2026, 9, 9) - epoch).days, open_=True)
                if sorted(x.get('c') or {}) != sorted(want):
                    fail('etf-compare', '기간설정 표 종목 %s (기대 %s)' % (sorted(x.get('c') or {}), sorted(want)))
                else:
                    for k, sk in want.items():
                        etf_cmp(fail, '기간설정 %s' % k, x['c'][k], ce[sk])
                # 사용자가 찾은 사례: 분배가 잦은 국내 ETF(K498400) + 코스피 · MAX → K498400 상장일(2024-12-03) 시가 → 마지막 거래일 종가
                me = etf_expect(['K498400', 'KKOSPI'], (ETF_FIRST['K498400'] - epoch).days, 'px', open_=True)
                if sorted(x.get('xm') or {}) != ['IKOSPI', 'K498400']:
                    fail('etf-compare', 'MAX(K498400·코스피) 표 종목 %s' % sorted(x.get('xm') or {}))
                else:
                    etf_cmp(fail, 'MAX K498400', x['xm']['K498400'], me['K498400']); etf_cmp(fail, 'MAX 코스피', x['xm']['IKOSPI'], me['KKOSPI'])
                # 합성 자료가 정말 '역산하면 틀리는' 조건인지 (수정주가 ÷ 구간 비율 → 호가 단위 근사가 실제 가격과 다른 날이 기준·끝날에 있음)
                bad = 0
                for k in ('K069500', 'K360750', 'K498400'):
                    days, raw = etf_series(k); f = etf_factors(raw, etf_dists(k, raw))
                    adj = json.loads(etf_body(k).replace("'", '"'))[1:]
                    bad += sum(1 for t, r in enumerate(adj) if f[t] != 1 and _tick(r[4] / f[t]) != raw[t])
                if bad < 50:
                    fail('etf-compare', '합성 수정주가가 너무 정확해 역산 오류를 재현하지 못함 (틀리는 날 %d)' % bad)
                # 실제 가격 요청: m=kr = 분배로 수정주가가 달라진 국내 ETF 만(분배 없는 0167A0 은 안 부름) · m=kp = 야후에 빠진 기준·끝날만 (화면이 추정한 쪽 = 실제 쪽)
                kr = sorted({r[1] for r in log if r[0] == 'kr'}); kp = sorted((r[1], r[2]) for r in log if r[0] == 'kp')
                if kr != ['069500', '360750', '498400']:
                    fail('etf-compare', '실제 거래 가격(m=kr) 요청 종목 %s (기대 069500·360750·498400)' % kr)
                if kp != [('069500', '20100615'), ('069500', '20100617'), ('069500', '20251002'), ('360750', '20260511'), ('498400', '20260909')]:
                    fail('etf-compare', '일별 시세 한 쪽(m=kp) 요청 %s (기대 069500 2010-06-15(자료 전 → 한 번만)·06-17(같은 쪽 나머지) · 2025-10-02 · 360750 2026-05-11 · 498400 2026-09-09)' % kp)
                if any(r[3] != r[4] for r in log if r[0] == 'kp' and r[4] != 'first'):
                    fail('etf-compare', '화면이 추정한 일별 시세 쪽 번호가 실제와 다름: %s' % [r for r in log if r[0] == 'kp'])
            # 주소로 열기(공유 링크): 종목·기간·원화 환산 복원 (로컬은 자료 없는 종목도 섞어 '자료 없음' 표시 확인)
            page.goto('about:blank')
            page.goto(base + 'etf-compare/#e=USPY,K069500,ISPX%s&p=MAX&fx=1&m=tr' % (',UNODATA' if local else ''), wait_until='load')   # 예전 주소의 m=tr → 기준가
            try:
                page.wait_for_function(ready, timeout=45000)
            except Exception:
                pass
            h = page.evaluate("""() => { const S = window.ECXdebug && ECXdebug.S, r = S && S.last; if (!S) return {};
                return { sel: S.sel.map(s => s.k + s.c), per: S.per, fx: S.fx, box: document.getElementById('ecx-fx').checked, mode: S.mode, hash: location.hash,
                  active: [...document.querySelectorAll('#ecx-per .chart-tab.active')].map(b => b.dataset.per), S: r && r.w ? r.w.S : null,
                  firsts: r && r.list ? r.list.map(o => o.s.d[0]) : [], chips: document.getElementById('ecx-sel').innerText, tbl: document.getElementById('ecx-stats').innerText }; }""")
            want = ['USPY', 'K069500', 'ISPX'] + (['UNODATA'] if local else [])
            if h.get('sel') != want or h.get('per') != 'MAX' or not h.get('fx') or not h.get('box') or h.get('active') != ['MAX'] or h.get('mode') != 'nav' or '&m=nav' not in (h.get('hash') or ''):
                fail('etf-compare', '주소 복원 실패: %s' % json.dumps({k: h.get(k) for k in ('sel', 'per', 'fx', 'box', 'active', 'mode', 'hash')}, ensure_ascii=False))
            if not h.get('firsts') or h.get('S') != max(h['firsts']):
                fail('etf-compare', '주소 복원 MAX 기준일 %s · 첫 거래일 %s' % (h.get('S'), h.get('firsts')))
            if local and (h.get('chips', '').count('자료 없음') != 1 or '자료 없음' not in h.get('tbl', '')):
                fail('etf-compare', "자료 없는 종목 → '자료 없음' 표시 안 됨: %s" % h.get('chips', '')[:120])
            # 같은 페이지에서 주소의 #e=… 만 바뀐 경우(주소창 수정·뒤로 가기): 라우터가 먼저 다시 그려도 새 주소가 이겨야 함
            page.evaluate("location.hash = '#e=UQQQ&p=3M'"); page.wait_for_timeout(300)
            try:
                page.wait_for_function(ready, timeout=30000)
            except Exception:
                pass
            hc = page.evaluate("() => { const S = ECXdebug.S; return [S.sel.map(s => s.k + s.c), S.per, S.fx, S.mode, location.hash]; }")
            if hc != [['UQQQ'], '3M', False, 'px', '#e=UQQQ&p=3M']:
                fail('etf-compare', '주소의 #e= 만 바꾼 경우 반영 안 됨: %s' % hc)
            # 좁은 화면: 표는 옆으로 밀기(이름 칸 고정) + 안내 · 넓은 화면은 안내 없음
            page.set_viewport_size({'width': 390, 'height': 844})
            try:   # 창 크기 바뀜 → 250ms 뒤 다시 그림 (CI 가 느려도 고정 대기 대신 상태를 기다림)
                page.wait_for_function("() => !document.getElementById('ecx-swipe').hidden", timeout=8000)
            except Exception:
                pass
            m = page.evaluate("""() => ({ hint: !document.getElementById('ecx-swipe').hidden, sticky: getComputedStyle(document.querySelector('#ecx-stats td')).position,
                  scroll: (s => s.scrollWidth > s.clientWidth)(document.querySelector('#page-etfcmp .table-scroll')) })""")
            if not (m['hint'] and m['sticky'] == 'sticky' and m['scroll']):
                fail('etf-compare', '390px 표 옆으로 밀기·이름 고정·안내 이상: %s' % m)
            page.set_viewport_size({'width': 1280, 'height': 900})
            try:
                page.wait_for_function("() => document.getElementById('ecx-swipe').hidden", timeout=8000)
            except Exception:
                pass
            if not page.evaluate("document.getElementById('ecx-swipe').hidden"):
                fail('etf-compare', '1280px 에서 옆으로 밀기 안내가 보임')
            for t in [t for t, u in errs if not ignorable(t, u)][:3]:
                fail('etf-compare', '콘솔 오류: ' + t[:200])
            # 영어판 /en/etf-compare/ — 언어·보기 버튼·표 머리·표 설명·기간 설명이 영어 · 목록·표가 그려짐 · 종목 이름 말고는 한글 없음
            if os.path.isdir(os.path.join(ROOT, 'en', 'etf-compare')):
                errs.clear()
                page.goto('about:blank'); page.goto(base + 'en/etf-compare/#e=K069500,K360750,USPY,UQQQ,ISPX&p=1Y&m=nav', wait_until='load')
                try:
                    page.wait_for_function(ready, timeout=45000)
                except Exception:
                    pass
                e = page.evaluate("""() => { const S = window.ECXdebug && ECXdebug.S, g = document.getElementById('page-etfcmp'); if (!S || !g) return { none: true };
                    const info = [...document.querySelectorAll('#ecx-stats .ecx-info')].map(x => x.textContent);
                    const c = g.cloneNode(true); c.querySelectorAll('#ecx-sel, #ecx-leg, #ecx-stats td:first-child, #ecx-range, #ecx-sug, [translate="no"]').forEach(x => x.remove());
                    return { lang: document.documentElement.lang, modes: [...document.querySelectorAll('#ecx-mode button')].map(b => b.textContent.trim()),
                      head: [...document.querySelectorAll('#ecx-head th')].map(t => t.textContent.replace(/[▼▲↕]/g, '').trim()), rows: document.querySelectorAll('#ecx-stats tr').length,
                      list: !!(S.L && S.L.length > 4000), info, range: document.getElementById('ecx-range').textContent, ko: (c.textContent.match(/[가-힣]+/g) || []).slice(0, 8),
                      koInfo: info.some(t => /[가-힣]/.test(t)), presets: [...document.querySelectorAll('#ecx-presets button')].map(b => b.textContent).join('|'),
                      mk: [...document.querySelectorAll('.ecx-mk button')].map(b => b.textContent.trim()), idxName: (S.by.ISPX || {}).n, cells: [...document.querySelectorAll('#ecx-stats tr')].map(tr => tr.cells[6] ? tr.cells[6].textContent : '') }; }""")
                if e.get('none'):
                    fail('en/etf-compare', 'ECXdebug·페이지 없음')
                else:
                    if e['lang'] != 'en': fail('en/etf-compare', 'html lang=%s' % e['lang'])
                    if e['modes'] != ['Market price', 'Reinvested (after tax)']: fail('en/etf-compare', '보기 버튼 %s' % e['modes'])
                    if e['head'] != ['ETF', 'Return', 'CAGR', 'Annualized', 'Max drawdown', 'Volatility (ann.)', 'Start → end price']: fail('en/etf-compare', '표 머리 %s' % e['head'])
                    if len(e['cells']) != 5 or not all(re.match(r'^\d{4}-\d\d-\d\d (open|close) [₩$]?[\d,.]+→ \d{4}-\d\d-\d\d close [₩$]?[\d,.]+(Data from|Listed in period|Data starts in period|Listed \d{4}-\d\d-\d\d · backtest (from|starts))', c) for c in e['cells']):
                        fail('en/etf-compare', '기준·끝 가격 칸이 영어 형식이 아님: %s' % [c[:80] for c in e['cells']])
                    if not e['list'] or e['rows'] != 5: fail('en/etf-compare', '목록 %s · 표 %d줄 (기대 5)' % (e['list'], e['rows']))
                    if len(e['info']) != 5 or e['koInfo'] or not all('of principal' in t for t in e['info'][:4]) or 'price index' not in e['info'][4]: fail('en/etf-compare', '표 이름 아래 설명이 영어가 아님: %s' % e['info'])
                    if e['mk'] != ['All', 'Korea', 'U.S.', 'Indices'] or e['idxName'] != 'S&P 500': fail('en/etf-compare', '시장 단추·지수 이름이 영어가 아님: %s · %s' % (e['mk'], e['idxName']))
                    if 'From' not in e['range'] or 'Reinvested (after tax)' not in e['range']: fail('en/etf-compare', '기간 설명이 영어가 아님: %s' % e['range'][:160])
                    if e['ko']: fail('en/etf-compare', '영어 화면에 한글 남음: %s' % e['ko'])
                    if 'KOSPI vs S&P 500' not in e['presets']: fail('en/etf-compare', '묶음 버튼이 영어가 아님: %s' % e['presets'][:120])
                for t in [t for t, u in errs if not ignorable(t, u)][:3]:
                    fail('en/etf-compare', '콘솔 오류: ' + t[:200])
                if local:   # 백테스트 방법 문구의 한국거래소 옵션 지수 이름('한글|영문')이 영어판에서 영문으로 (합성 식 K289480 — 체인 포함)
                    page.goto('about:blank'); page.goto(base + 'en/etf-compare/#e=K289480&p=MAX', wait_until='load')
                    try:
                        page.wait_for_function("() => window.ECXdebug && ECXdebug.S.ready && document.querySelector('#ecx-stats .ecx-bt')", timeout=45000)
                    except Exception:
                        pass
                    t_ = page.evaluate("() => (document.querySelector('#ecx-stats .ecx-bt') || {}).textContent || ''")
                    if not re.match(r'^Backtest: KOSPI 200 Covered Call ATM · expected error ±1\.4pp/yr \(chained earlier part ±4\.4pp\)$', t_):
                        fail('en/etf-compare', '백테스트 방법 문구(한국거래소 옵션 지수 영문 이름)가 영어가 아님: %s' % t_[:160])
                    # 파마-프렌치 업종(P:) 이름도 영어판에서 영문 (합성 식 UVGT)
                    page.goto('about:blank'); page.goto(base + 'en/etf-compare/#e=UVGT&p=MAX', wait_until='load')
                    try:
                        page.wait_for_function("() => window.ECXdebug && ECXdebug.S.ready && document.querySelector('#ecx-stats .ecx-bt')", timeout=45000)
                    except Exception:
                        pass
                    t_ = page.evaluate("() => (document.querySelector('#ecx-stats .ecx-bt') || {}).textContent || ''")
                    if not re.match(r'^Backtest: US business equipment \(tech\) industry TR \(Fama-French\) 1\.1x · expected error ±5\.0pp/yr$', t_):
                        fail('en/etf-compare', '백테스트 방법 문구(파마-프렌치 업종 영문 이름)가 영어가 아님: %s' % t_[:160])
            # 상장 전 백테스트 — 로컬: 합성 식(환 노출·체인·콜 매도 덧씌우기·S&P TR 이어 붙이기·재료 없음)을 파이썬 기준 구현과 숫자까지 · 배포: 실제 식 점검
            print('[ETF] 상장 전 백테스트', flush=True)
            errs.clear()
            page.goto('about:blank'); page.goto(base + 'etf-compare/', wait_until='load')
            try:
                page.wait_for_function(ready, timeout=45000)
            except Exception:
                pass
            want_live, why_ = (None, '') if local else bt_live_pick(base)
            if why_:
                print('    배포 검사 종목: %s (기본 %s 대신 — %s)' % (','.join(want_live), ','.join(g[0] for g in BT_LIVE_GROUPS), why_), flush=True)
            hash_ = '#e=K133690,K122630,UTQQQ,USSO,UIWM,K091160,UQYLD,K289480,UVGT&p=MAX' if local else '#e=%s&p=MAX' % ','.join(want_live)
            try:
                b = page.evaluate(bt_synth.BT_JS, {'hash': hash_})
            except Exception as ex:
                b = {'R': [{'name': '백테스트 검사 실행', 'ok': False, 'info': str(ex)[:200]}]}
            for t in b.get('R', []):
                if not t['ok']:
                    fail('etf-backtest', '%s: %s' % (t['name'], json.dumps(t.get('info'), ensure_ascii=False)))
            bt_check(fail, b, local, want_live)
            bt_data_check(fail)
            if not local:   # 실제 식·자료: 모의 커버드콜(Z:)·파마-프렌치 업종(P:)을 쓰는 ETF 백테스트가 식대로 그려지는지 (한·영)
                bt_zsim_live(page, base, fail, errs, ignorable)
                bt_ff_live(page, base, fail, errs, ignorable)
            if local:   # 식 고르기 스크립트의 모의 커버드콜 계산·받기 실패 안전장치 (합성 자료로)
                try:
                    for m_ in bt_synth.fit_selfcheck():
                        fail('etf-backtest', m_)
                except Exception as ex:
                    fail('etf-backtest', '식 고르기 스크립트 점검 실패: %r' % ex)
            # 후보 일봉 자료 오류 정리(btClean): 화면 JS = 순수 파이썬 기준 구현(= 로컬은 scripts/etf_bt_fit.clean_dep 까지) — 일부러 넣은 오류로
            try:
                cases = bt_synth.clean_cases()
                got = page.evaluate("cs => cs.map(c => { const r = ECX.btClean(c.k, { d: c.d, a: c.a, cur: 'KRW' }); return { d: r.d, a: r.a }; })", cases)
                ref_np = None
                if local:
                    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
                    import numpy as _np, etf_bt_fit as _F
                    ref_np = lambda c: [x.tolist() for x in _F.clean_dep(c['k'], _np.array(c['d'], _np.int64), _np.array(c['a'], _np.float64))]
                close = lambda x, y: len(x) == len(y) and all(abs(p - q) <= 1e-12 * max(1.0, abs(q)) for p, q in zip(x, y))
                for c, g in zip(cases, got):
                    ed, ea = bt_synth.clean_ref(c['k'], c['d'], c['a'])
                    if g['d'] != ed or not close(g['a'], ea):
                        fail('etf-backtest', '자료 오류 정리(btClean)가 기준과 다름: %s · 날 %d/%d' % (c['name'], len(g['d']), len(ed)))
                    if ref_np:
                        nd, na = ref_np(c)
                        if nd != ed or not close(na, ea):
                            fail('etf-backtest', '자료 오류 정리(clean_dep 파이썬)가 기준과 다름: %s' % c['name'])
                    same = ea == [round(y, 6) for y in c['a']][-len(ea):]
                    if same and c['k'] in ('K:TESTA', 'K:TESTB', 'K:TESTF'):
                        fail('etf-backtest', '자료 오류 정리 시험 자료에 정리할 오류가 없음: %s' % c['name'])
                    if not same and c['k'][0] == 'U':
                        fail('etf-backtest', '미국 일봉은 정리하지 않아야 함: %s' % c['name'])
            except Exception as ex:
                fail('etf-backtest', '자료 오류 정리 검사 실행: %s' % str(ex)[:200])
            for t in [t for t, u in errs if not ignorable(t, u)][:3]:
                fail('etf-backtest', '콘솔 오류: ' + t[:200])
        # [EARN] 실적발표 캘린더 — 자료 형식·PER 3종 계산·달력·목록·기업 상세·관심 기업·휴대폰 상세 화면 넘침
        if 'earnings-calendar/' in paths:
            print('[5] 실적발표 캘린더', flush=True)
            earn_check(page, base, fail, errs, ignorable)
        if 'salary/' in paths and 'health/' in paths:
            print('[4z] 4대보험 계산기 — 새해 요율 자동 전환', flush=True)
            ins_page_check(page, base, fail)
        if len(paths) > 20:
            print('[5a] 자료 신선도 — 자동 갱신이 멈춘 자료', flush=True)
            fresh_check(base, fail)
        # [RATES] 전세계 금리 — 주요국 카드·차트·기간·나라 더하기/빼기·기간 비교 표(= 금리 흐름)·한미 금리 차·일정·결정 기록·휠 확대·공유 상태
        if 'world-rates/' in paths:
            print('[5b] 전세계 금리', flush=True)
            rates_check(page, base, fail, errs, ignorable)
        # [FEDIND] 연준 금리 결정 지표 — 카드 = 자료 · 차트(기간·지표·보조 선·예상치·기준금리) · 선물 경로 확률 = 따로 계산 · 실시간 선물 · 점도표·SEP · 테일러 준칙 = 따로 계산 · 한국 시간(서머타임) · 공유 상태 · 휴대폰
        if 'fed-indicators/' in paths:
            print('[5b-1] 연준 금리 결정 지표', flush=True)
            fedind_check(page, base, fail, errs, ignorable, local)
        # [CRASH] 미국과 한국 증시의 대폭락 — 카드(지금 낙폭·실시간) · 횟수 표 · 지수마다 목록 = 자료 · 차트·손가락 값 = 일별 파일 · 사유·세부 구간 · 확대 · 거르기·정렬 · 같은 사건 · 원인별 · 공유 상태 · 휴대폰
        if 'market-crashes/' in paths:
            print('[5b-1b] 미국과 한국 증시의 대폭락', flush=True)
            crash_check(page, base, fail, errs, ignorable, local)
        # [LEVDECAY] 레버리지 ETF 변동성 잠식 — 기본값 = 자료 · 엔진 = 파이썬 기준 계산(경로·달력·하루 계산·몬테카를로·분해·표) · 시나리오 넷 · 실제 과거 = 따로 계산 · 글자 · 입력 · 공유 상태 · 휴대폰
        if 'leveraged-etf-decay/' in paths:
            print('[5b-1c] 레버리지 ETF 변동성 잠식', flush=True)
            levdecay_check(page, base, fail, errs, ignorable, local)
        # [SEMIPRICE] 반도체 가격현황 — 위 카드·가격 표(종류 8개)·한국은행 표·종목 표 = 따로 계산 · 줄 넣고 빼기·처음 = 100 · 한국은행 보기·기간·선 끄기 · 상관·시차 = 따로 계산 · 손가락 값 · 출처 표시 · 공유 상태 · 휴대폰
        if 'semiconductor-prices/' in paths:
            print('[5b-1d] 반도체 가격현황', flush=True)
            semiprice_check(page, base, fail, errs, ignorable, local)
        # [SEMIS] SOX와 NYSE 반도체 지수 분석 — 카드 = summary · 구성 종목 표(정렬·찾기·분야)·기업 상세(타일·14차트·기간 표·분기/연간)·PER 추이(요약 = summary·기간·선 끄기·설명창·기준일 뒤 표시)·SOXQ 상장선·공유 상태·주소 #·휴대폰 넘침
        if 'semiconductor-index/' in paths:
            print('[5b-2] 반도체 지수 분석', flush=True)
            semis_check(page, base, fail, errs, ignorable)
        # [USIDX] NASDAQ 100과 S&P500 지수 분석 — 카드 = summary · 구성 종목 표(정렬·찾기·업종)·기업 상세(타일·14차트·기간 표·분기/연간)·S&P 500 표(시가총액 단위)·PER 추이(요약 = summary·기간·선 끄기·설명창·조정 EPS 안내)·실시간(가짜 시세)·공유 상태·주소 #·휴대폰 넘침
        if 'nasdaq100-sp500-index/' in paths:
            print('[5b-3] 나스닥 100·S&P 500 지수 분석', flush=True)
            usidx_check(page, base, fail, errs, ignorable)
        # [COMMUNITY] 건의 게시판 — 실제 Worker 코드를 가짜 서버로 띄워 손님·회원·관리자 흐름 (실제 계정·게시판 안 건드림)
        if 'suggest/' in paths:
            print('[6] 건의 게시판', flush=True)
            board_check(ctx, base, fail, local, attach)
        # [STRATSIM] 투자전략 시뮬레이터 + 자료실 3쪽 — 고정 구간 숫자 · 라이브러리 · 분석 표 · 공유 링크 · 탐색기 표·열기 · 장중 흐름
        if 'strategy-simulator/' in paths:
            print('[7] 투자전략 시뮬레이터', flush=True)
            stratsim_check(br, base, fail, ignorable)
        # 영어판 무한매수법 — 가이드북·3-6·자동 숫자가 영어로, 일부러 남긴 원어(translate=no) 밖에는 한글 없음
        if os.path.isdir(os.path.join(ROOT, 'en', 'muhan')):
            errs.clear()
            page.goto(base + 'en/muhan/', wait_until='load'); page.wait_for_timeout(2500)
            e = page.evaluate("""async () => {
              const g = document.getElementById('mhg'); if (!g) return { none: true };
              for (let i = 0; i < 40 && !/computed \\d{4}-/.test((document.getElementById('mhbt-body') || {}).textContent || ''); i++) await new Promise(r => setTimeout(r, 250));
              const c = g.cloneNode(true); c.querySelectorAll('[translate="no"]').forEach(x => x.remove());
              const ko = (c.textContent.match(/[가-힣]+/g) || []).slice(0, 5);
              const asof = [...g.querySelectorAll('[data-mk="asof"]')].map(x => x.textContent);
              return { lang: document.documentElement.lang, chapters: g.querySelectorAll('details.mhg-ch').length, terms: g.querySelectorAll('dl.mhg-dl dt').length,
                       ko, asof, rows: document.querySelectorAll('#mhbt-body .mhbt-tbl tbody tr').length, bt: (document.getElementById('mhbt-body') || {}).textContent || '',
                       prog: document.getElementById('mhg-prog-txt').textContent, sim: (g.querySelector('[data-sim="down:20"]') || {}).textContent || '' };
            }""")
            if e.get('none'): fail('en/muhan', '영어 가이드북(#mhg) 없음')
            else:
                if e['lang'] != 'en': fail('en/muhan', 'html lang=%s' % e['lang'])
                if e['chapters'] != 23 or e['terms'] != 31: fail('en/muhan', '영어 가이드북 장 %d · 용어 %d (기대 23 · 31)' % (e['chapters'], e['terms']))
                if e['ko']: fail('en/muhan', '영어 가이드북에 한글 남음: %s' % e['ko'])
                if not all('as of' in x for x in e['asof']): fail('en/muhan', '자동 숫자 기준일이 영어가 아님: %s' % e['asof'])
                if e['rows'] != 10 or 'Buy and hold' not in e['bt'] or 'Buy &' not in e['bt'] or 'computed' not in e['bt']: fail('en/muhan', '3-6 영어 표 이상 (행 %s)' % e['rows'])
                if 'chapters read' not in e['prog'] or 'Ran out' not in e['sim']: fail('en/muhan', '진행률·3-1 문구가 영어가 아님: %s / %s' % (e['prog'], e['sim']))
            for t in [t for t, u in errs if not ignorable(t, u)][:3]:
                fail('en/muhan', '콘솔 오류: ' + t[:200])
        br.close()
    if httpd:
        httpd.shutdown()
    if not blocked['n']:
        fail('track', '광고·분석 요청 차단 0건 — 차단 목록이 사이트의 실제 주소와 어긋났을 수 있음')
    print('광고·분석 요청 차단 %d건' % blocked['n'])
    print('\n검사 %d개 경로 × %d개 폭 · %.0f초 · 실패 %d건' % (len(paths), len(widths), time.time() - t0, len(fails)))
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
