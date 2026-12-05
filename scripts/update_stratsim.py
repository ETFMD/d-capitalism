#!/usr/bin/env python3
"""[STRATSIM] 투자전략 시뮬레이터 가격 자료 갱신 — data/stratsim/prices.csv · nfci.csv · updated.txt

· 일봉: 야후 파이낸스 수정주가(분할·분배금 반영) QQQ·TQQQ·SPY·QLD·SSO·SPXL·SQQQ·SOXL·SOXX·TECL·XLK·ROM·IVV·VOO·USD
  (SOXL·SOXX 2026-11-05 · TECL·XLK 2026-11-27 · ROM·IVV·VOO 2026-12-04 · USD 2026-12-05 추가 — 맨 뒤 열)
  - ROM(기술주 2배) 상장 전 = IYW × 2 재현 · IVV·VOO(S&P 500) 상장 전 = SPY·S&P 500 배당 재투자 재현 — 셋 다 1971-02-05 부터
  - USD(다우존스 미국 반도체 지수 2배) 상장 전 = SOXX × 1.9 재현(← 필라델피아 반도체 지수) 이라 SOXL·SOXX 처럼 1994-05-04 부터 (그 전 빈칸)
  - TECL 상장 전은 재료(XLK 실제 일봉)가 1998-12-22 부터라 그 전 줄은 빈칸 · XLK 상장 전은 나스닥 100(1985-10 전 나스닥 종합) 재현이라 1971-02-05 부터
  - SOXL·SOXX 상장 전은 재료(필라델피아 반도체 지수)가 1994-05-04 부터라 그 전 줄은 빈칸(= 자료 없음 · 화면은 0 으로 읽음)
  - 7열·9열·11열·14열이던 예전 파일도 읽음(새 열은 빈칸으로 시작해 이번 실행에서 채움) · prelist.csv 에 열이 없으면 그 열의 상장 전은 빈칸(경고)
  - 각 ETF 상장일부터는 야후 값으로 바꿔 씀(야후가 고친 지난 값도 따라감)
  - 상장 전 = data/stratsim/prelist.csv(상장 첫날 = 1 인 재현 수준 · scripts/stratsim_prelist.py 가 ETF 차트 비교·무한매수법/72루틴
    백테스트와 같은 재현 식으로 매주 만듦) × 야후 상장 첫날 수정 종가 → 상장 첫날 하루 변화도 재현 식 그대로 이어짐
    (야후가 분배금으로 지난 값을 다시 조정해도 상장 첫날 값에 맞춰 함께 따라감) · prelist.csv 첫날(1971-02-05) 전 줄은 지움
  - 장중에 돌면 오늘의 아직 끝나지 않은 일봉도 넣음(화면이 '아직 끝나지 않은 값'으로 표시) — 마감 뒤 다음 실행이 확정값으로 바꿈
· 분배금(2026-11-28 — 시뮬레이터 '분배금 미국 원천징수 15%'·양도세 원가): data/stratsim/divs.csv = 날짜,종목,주당 분배금,전날 종가
  - 같은 야후 응답의 분배금(events.dividends · 분할 반영)과 전날 종가(quote close · 분할만 반영) — 원천징수 몫 = 분배금 ÷ 전날 종가
  - 상장 뒤 실제 분배금만(상장 전 재현 구간은 기록 없음) · 받지 못한 종목은 예전 줄을 그대로 둠 · 바뀔 때만 씀
· NFCI: 미국 시카고 연은 금융 여건 지수(FRED, 주간) — 실패해도 가격 갱신은 그대로
· 검사: 15종목이 모두 있는 날만 새로 붙임 · 값은 양수·유한(빈칸은 그 열의 처음 앞쪽에만) · 야후 첫 일봉이 상장일과 5일 넘게 다르거나 행이 줄거나
  하루 변동이 ±70% 를 넘으면(분할 미반영 등) 아무것도 쓰지 않고 멈춤
  · 야후가 상장 첫날 값을 빠뜨리면(수정 종가 null 등) 파일 값 × 야후가 지난 값을 다시 조정한 비율로 이음
  · prelist.csv 를 쓸 수 없으면(상장 첫날이 IPO 와 다름·날 빠짐 등) 매시간 갱신은 멈추지 않고 상장 전 줄만 예전처럼 비율만 맞춤(경고)
    — --prelist-only 에서는 멈춤(update-etf-bt.yml 이 새 prelist.csv 를 커밋하기 전에 이 모드로 확인)
  · 쓰기 전에 상장 첫날 하루 변화 = 재현 식의 그날 변화인지 다시 확인
· 바뀔 때만 씀 — 값 차이가 상대 5e-6 이하면 예전 줄 글자를 그대로 둠(야후 값의 소수 끝자리 흔들림으로 매번 수천 줄이 바뀌지 않게)
· updated.txt = 마지막으로 자료가 바뀐 시각(UTC) — 화면 위쪽 '가격 자료 갱신' 시각
사용: python3 scripts/update_stratsim.py   (종료 코드 0 = 정상(바뀐 것 없음 포함), 1 = 실패)
      python3 scripts/update_stratsim.py --prelist-only   (야후를 받지 않고 prelist.csv 만 다시 반영 — 상장 첫날 값은 파일 그대로 · NFCI 도 건너뜀)
"""
import csv, datetime, io, json, math, os, sys, time, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIR = os.environ.get('STRATSIM_DIR') or os.path.join(ROOT, 'data', 'stratsim')   # 시험할 때만 다른 폴더
PRICES, NFCI, STAMP = os.path.join(DIR, 'prices.csv'), os.path.join(DIR, 'nfci.csv'), os.path.join(DIR, 'updated.txt')
DIVS = os.path.join(DIR, 'divs.csv')
DIV_GOT = {}                # 종목 → [(날짜, 분배금, 전날 종가)] (이번 실행에 야후에서 받은 것 — update_prices 가 채움)
PRELIST = os.path.join(DIR, 'prelist.csv')
COLS = ['qqq', 'tqqq', 'spy', 'qld', 'sso', 'spxl', 'sqqq', 'soxl', 'soxx', 'tecl', 'xlk', 'rom', 'ivv', 'voo', 'usd']   # 파일 열 순서 (date 다음 · soxl·soxx 2026-11-05 · tecl·xlk 2026-11-27 · rom·ivv·voo 2026-12-04 · usd 2026-12-05 맨 뒤에 추가)
OLD7 = COLS[:7]             # 처음 7열 — 빈칸이 없어야 하는 열 · 예전 파일 머리줄
OLD_N = (7, 9, 11, 14)      # 예전 파일 열 수 (읽기만 — 다음 쓰기부터 15열)
DATA_START = '1971-02-05'   # 자료 첫날 = scripts/stratsim_prelist.py START (나스닥 종합지수 첫날) — 바꿀 땐 두 곳 같이
IPO = {'qqq': '1999-03-10', 'tqqq': '2010-02-11', 'spy': '1993-01-29', 'qld': '2006-06-21', 'sso': '2006-06-21', 'spxl': '2008-11-05', 'sqqq': '2010-02-11',
       'soxl': '2010-03-11', 'soxx': '2001-07-13', 'tecl': '2008-12-30', 'xlk': '1998-12-22',
       'rom': '2007-02-01', 'ivv': '2000-05-19', 'voo': '2010-09-09', 'usd': '2007-02-01'}   # 야후 첫 일봉 (TECL 실제 상장 2008-12-17 · 야후 일봉은 12-30 부터 · ROM·USD 실제 2007-01-30)
LATE = {'soxl': '1994-05-04', 'soxx': '1994-05-04', 'usd': '1994-05-04'}   # 상장 전 재현이 늦게 시작하는 열(그 전 줄은 빈칸) — stratsim_prelist.py LATE 와 같음 (TECL 은 2026-11-27 부터 자료 첫날부터)
NOISE = 5e-6
MAX_MOVE = 0.70
# 야후는 같은 요청이라도 UA 에 따라 429 로 막을 때가 있어 짧은 UA → 브라우저 UA 를 번갈아 시도
UAS = ('Mozilla/5.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36')
UA_FRED = 'd-capitalism-data/1.0 (+https://d-capitalism.com/)'   # FRED 는 'Mozilla/5.0' 만 있는 요청을 끊음
ET = ZoneInfo('America/New_York')


def get(url, tries=3, ua=None):
    err = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': ua or UAS[i % len(UAS)], 'Accept': 'application/json,text/csv,*/*'})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except Exception as e:      # 일시 오류는 잠시 뒤 다시
            err = e
            time.sleep(3 * (i + 1))
    raise err


def yahoo_daily(sym, divs=None):
    """야후 v8 차트 → {YYYY-MM-DD: 수정 종가} (거래소 시간대 날짜)
    divs(리스트)를 주면 분배금을 [(날짜, 주당 분배금, 전날 종가)]로 채움 — 같은 응답의 분할 반영 값끼리"""
    now = int(time.time()) + 86400
    q = f'period1=0&period2={now}&interval=1d&events=div%7Csplit&includeAdjustedClose=true&includePrePost=false'
    err = None
    for host in ('query1', 'query2'):
        try:
            d = json.loads(get(f'https://{host}.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(sym)}?{q}'))
            res = ((d.get('chart') or {}).get('result') or [None])[0]
            if not res:
                raise RuntimeError(str((d.get('chart') or {}).get('error')))
            tz = ZoneInfo((res.get('meta') or {}).get('exchangeTimezoneName') or 'America/New_York')
            ts = res.get('timestamp') or []
            adj = (((res.get('indicators') or {}).get('adjclose') or [{}])[0] or {}).get('adjclose') or []
            out = {}
            for t, v in zip(ts, adj):
                if v is None or not math.isfinite(v) or v <= 0:
                    continue
                out[datetime.datetime.fromtimestamp(t, tz).strftime('%Y-%m-%d')] = float(v)
            if len(out) < 100:
                raise RuntimeError(f'{sym}: 일봉이 너무 적음 ({len(out)})')
            if divs is not None:
                try:
                    cl = (((res.get('indicators') or {}).get('quote') or [{}])[0] or {}).get('close') or []
                    closes, alld = [], set()
                    for t, v in zip(ts, cl):
                        dd = datetime.datetime.fromtimestamp(t, tz).strftime('%Y-%m-%d')
                        alld.add(dd)
                        if v is not None and math.isfinite(v) and v > 0:
                            closes.append((dd, float(v)))
                    closes.sort()
                    cdates, alls = [d for d, _ in closes], sorted(alld)
                    import bisect
                    for e in ((res.get('events') or {}).get('dividends') or {}).values():
                        amt = float(e.get('amount') or 0)
                        if not (amt > 0 and math.isfinite(amt)):
                            continue
                        d = datetime.datetime.fromtimestamp(int(e['date']), tz).strftime('%Y-%m-%d')
                        j = bisect.bisect_left(cdates, d)
                        if j <= 0 or j >= len(cdates) or cdates[j] != d:
                            continue            # 분배락일이 일봉에 없음 · 첫날 — 전날 종가를 모름
                        pc = closes[j - 1][1]
                        ja = bisect.bisect_left(alls, d)
                        if ja > 0 and alls[ja - 1] != closes[j - 1][0]:
                            # 바로 전 거래일 종가가 빔 — 그 앞 종가로 (하루 가격 변동만큼의 작은 오차 · 건너뛰면 그 분배금 전체가 빠짐)
                            print(f'::warning::{sym} {d} 분배락 전날({alls[ja - 1]}) 종가가 빔 — {closes[j - 1][0]} 종가로 셈')
                        if not (0 < amt / pc < 0.5):
                            print(f'::warning::{sym} {d} 분배금 {amt} / 전날 종가 {pc} 가 이상 — 건너뜀')
                            continue
                        divs.append((d, amt, pc))
                    divs.sort()
                except Exception as e2:     # 분배금은 덤 — 가격 갱신은 그대로
                    print(f'  {sym}: 분배금 읽기 실패 ({e2}) — divs.csv 의 이 종목 줄은 그대로')
                    divs.clear()
                    divs.append(None)
            return out
        except Exception as e:
            err = e
    raise err


def fmt(v):
    return '%.12g' % v


def read_prices():
    """{날짜: [글자 15칸]} — 7열·9열·11열·14열 예전 파일이면 새 열(soxl·soxx · tecl·xlk · rom·ivv·voo · usd)은 '' (빈칸 = 자료 없음)"""
    rows = {}
    with open(PRICES, encoding='utf-8') as f:
        rd = csv.reader(f)
        head = next(rd)
        if head == ['date'] + COLS:
            pad = 0
        elif any(head == ['date'] + COLS[:n] for n in OLD_N):
            n = len(head) - 1
            pad = len(COLS) - n
            print(f'  prices.csv: 예전 {n}열 파일 — 새 열 {COLS[n:]} 을 이번에 채움')
        else:
            raise SystemExit(f'prices.csv 머리줄이 예상과 다름: {head}')
        for r in rd:
            if len(r) != 1 + len(COLS) - pad:
                raise SystemExit(f'prices.csv 칸 수 이상: {r}')
            rows[f'{r[0][:4]}-{r[0][4:6]}-{r[0][6:]}'] = r[1:] + [''] * pad
    return rows


def num(x):
    return None if x == '' else float(x)


def read_prelist():
    """data/stratsim/prelist.csv → {열: (상장 첫날 'YYYY-MM-DD', {날짜: 수준(상장 첫날 = 1)})} — 이상하면 멈춤"""
    if not os.path.exists(PRELIST):
        raise SystemExit('prelist.csv 가 없음 — scripts/stratsim_prelist.py 먼저')
    with open(PRELIST, encoding='utf-8') as f:
        rd = csv.reader(f)
        head = next(rd)
        if head[0] != 'date' or head[1:] != COLS[:len(head) - 1] or len(head) - 1 < len(OLD7):
            raise SystemExit('prelist.csv 머리줄이 예상과 다름')
        have = head[1:]                         # 예전 7열 파일이면 새 열은 없음 → 그 열의 상장 전은 빈칸(경고)
        lv = {c: {} for c in have}
        for r in rd:
            if len(r) != 1 + len(have):
                raise SystemExit(f'prelist.csv 칸 수 이상: {r}')
            d = f'{r[0][:4]}-{r[0][4:6]}-{r[0][6:]}'
            for i, c in enumerate(have):
                if r[i + 1] != '':
                    v = float(r[i + 1])
                    if not (math.isfinite(v) and v > 0):
                        raise SystemExit(f'prelist.csv {d} {c}: 값 이상 {r[i + 1]}')
                    lv[c][d] = v
    out = {}
    for c in have:
        if not lv[c]:
            raise SystemExit(f'prelist.csv: {c} 값이 없음')
        first = max(lv[c])
        if lv[c][first] != 1.0 or first != IPO[c]:
            raise SystemExit(f'prelist.csv: {c} 상장 첫날 {first}(값 {lv[c][first]}) 이 {IPO[c]} 이 아님')
        if c in LATE:                           # 늦게 시작하는 열: 그 날(또는 그 전)부터 닿아야
            if min(lv[c]) > LATE[c]:
                raise SystemExit(f'prelist.csv: {c} 첫날 {min(lv[c])} 이 {LATE[c]} 뒤')
        elif min(lv[c]) != DATA_START:          # 앞이 잘린 파일로 prices.csv 앞줄을 지우지 않게 (지운 줄은 다시 채워지지 않음)
            raise SystemExit(f'prelist.csv: {c} 첫날 {min(lv[c])} 이 자료 첫날 {DATA_START} 이 아님')
        out[c] = (first, lv[c])
    for c in COLS:
        if c not in out:
            print(f'::warning::prelist.csv 에 {c} 열이 없어 {c} 상장 전 줄은 빈칸(다음 재현 갱신 뒤 채워짐)')
    return out


def update_prices(fetch=True):
    old = read_prices()
    dates_old = sorted(old)
    new_vals = {d: [num(x) for x in old[d]] for d in dates_old}
    if fetch:
        try:
            pre = read_prelist()
        except SystemExit as e:     # 매시간 갱신은 멈추지 않게 — 예전처럼 지금 파일 값을 같은 비율로 (경고만)
            print(f'::warning::prelist.csv 를 쓸 수 없어 상장 전 줄은 지금 값 그대로 비율만 맞춤 — {e}')
            pre = {}
    else:
        pre = read_prelist()        # --prelist-only: 문제가 있으면 멈춤
    # prelist.csv 첫날 전 줄은 지움 — 시뮬레이터 시작 = 상장 전 구간 첫날(1971-02-05 · 그 전 나스닥 값은 검증할 수 없는 가상값이라 뺌)
    p0 = min(min(p) for c, (_, p) in pre.items() if c not in LATE) if any(c not in LATE for c in pre) else None
    if p0 is not None:
        cut = [d for d in dates_old if d < p0]
        if cut:
            for d in cut:
                del new_vals[d]
            dates_old = [d for d in dates_old if d >= p0]
            print(f'  prelist.csv 첫날 {p0} 전 줄 {len(cut)}개({cut[0]} ~ {cut[-1]})를 지움')
    real, used = {}, {}
    for i, c in enumerate(COLS):
        fresh = not any(old[d][i] != '' for d in dates_old)   # 이 열이 지금 파일에 없음(7열·9열·11열·14열 → 15열 처음)
        if fetch:
            dl = []
            real[c] = yahoo_daily(c.upper(), dl)
            if dl != [None]:
                DIV_GOT[c] = [x for x in dl if x[0] >= IPO[c]]
        else:                       # --prelist-only: 상장 뒤 값은 지금 파일 그대로
            if fresh:               # 새 열은 야후를 받아야 채울 수 있음 → 이번엔 빈칸 그대로(다음 매시간 갱신이 채움)
                print(f'  {c}: 지금 파일에 없는 새 열 — --prelist-only 에서는 건너뜀')
                used[c] = None
                continue
            real[c] = {d: float(old[d][i]) for d in dates_old if d >= IPO[c]}
        first = min(real[c])
        if abs((datetime.date.fromisoformat(first) - datetime.date.fromisoformat(IPO[c])).days) > 5:
            raise SystemExit(f'{c}: 야후 첫 일봉 {first} 가 상장일 {IPO[c]} 과 다름 — 자료가 잘렸을 수 있어 멈춤')
        L = IPO[c]
        # 야후가 지난 값을 분배금으로 다시 조정한 비율 k (상장 첫날 이후 야후·파일 모두 있는 첫날) — 야후에 빠진 상장 초기 날에 씀
        ref = next((d for d in sorted(real[c]) if d >= L and d in old and old[d][i] != ''), None)
        if ref is None and not fresh:
            raise SystemExit(f'{c}: 상장 뒤 야후·파일에 같이 있는 날이 없음 — 멈춤')
        k = real[c][ref] / float(old[ref][i]) if ref is not None else 1.0   # 새 열은 비교할 예전 값이 없음
        if L in real[c]:
            base = real[c][L]
        elif L in old and old[L][i] != '':   # 야후가 상장 첫날 값을 빠뜨림(수정 종가 null 등) → 파일 값 × k
            base = float(old[L][i]) * k
            print(f'  {c}: 야후에 상장 첫날 {L} 값이 없어 파일 값 × {k:.8f} 로 이음')
        else:
            raise SystemExit(f'{c}: 상장 첫날 {L} 이 야후·파일 모두에 없음 — 멈춤')
        p = pre[c][1] if c in pre else None
        pf = min(p) if p is not None else None   # 재현 첫날 (늦게 시작하는 열은 그 전 줄이 빈칸)
        if p is not None and any(pf <= d < L and d not in p for d in dates_old):
            print(f'::warning::{c}: prelist.csv 에 빠진 날이 있어 상장 전 줄은 지금 값 그대로 비율만 맞춤')
            if not fetch:
                raise SystemExit(f'{c}: prelist.csv 에 빠진 날 — 멈춤')
            p = None
        used[c] = p
        # 상장 전 = 재현 수준 × 상장 첫날 수정 종가 (상장 첫날 하루 변화 = 재현 식 · 야후가 지난 값을 다시 조정해도 함께 따라감)
        #   (prelist 를 쓸 수 없을 때만 예전 방식: 지금 값 × 상장 첫날 비율)
        k0 = base / float(old[L][i]) if L in old and old[L][i] != '' else k
        for d in dates_old:
            o_ = num(old[d][i])
            if d < L:
                if p is not None:
                    new_vals[d][i] = base * p[d] if d >= pf else None   # 재현 첫날 전 = 빈칸
                else:
                    new_vals[d][i] = o_ * k0 if o_ is not None else None
            elif d == L:
                new_vals[d][i] = base
            elif d in real[c]:
                new_vals[d][i] = real[c][d]
            elif d < first:         # 야후에 빠진 상장 초기 날 → 파일 값 × k
                new_vals[d][i] = o_ * k if o_ is not None else None
    # 새 날: 15종목이 모두 있는 날만
    last = dates_old[-1]
    added = []
    for d in (sorted(set.intersection(*[set(real[c]) for c in COLS])) if fetch else []):
        if d > last:
            new_vals[d] = [real[c][d] for c in COLS]
            added.append(d)
    dates = sorted(new_vals)
    # 검사 — 빈칸은 그 열의 처음 앞쪽에만(한 번 값이 나오면 끝까지) · 상장 첫날부터는 반드시 값 · 앞 7열은 빈칸 없음
    for i, c in enumerate(COLS):
        skip = c not in real        # --prelist-only 에서 건너뛴 새 열(전부 빈칸)
        seen = False
        for d in dates:
            v = new_vals[d][i]
            if v is None:
                if not skip and (seen or d >= IPO[c] or c in OLD7):
                    raise SystemExit(f'{d} {c}: 빈칸 — 값이 있어야 하는 날')
                continue
            seen = True
            if not (math.isfinite(v) and v > 0):
                raise SystemExit(f'{d} {c}: 값 이상 {v}')
    for j in range(max(1, len(dates_old) - 5), len(dates)):
        a, b = new_vals[dates[j - 1]], new_vals[dates[j]]
        for i, c in enumerate(COLS):
            if a[i] is None or b[i] is None:
                continue
            if abs(b[i] / a[i] - 1) > MAX_MOVE:
                raise SystemExit(f'{dates[j]} {c}: 하루 변동 {b[i] / a[i] - 1:+.1%} — 분할 미반영 등 의심, 멈춤')
    if len(dates) < len(dates_old):
        raise SystemExit('행 수가 줄어 멈춤')
    # 쓰기 (차이가 작으면 예전 글자 그대로)
    out = io.StringIO()
    out.write('date,' + ','.join(COLS) + '\n')
    changed = 0
    for d in dates:
        cells = []
        for i, v in enumerate(new_vals[d]):
            o = old.get(d)
            if v is None:
                cells.append('')
                if o is not None and o[i] != '':
                    changed += 1
                continue
            if o is not None and o[i] != '':
                ov = float(o[i])
                if ov == v or abs(v - ov) <= NOISE * abs(ov):
                    cells.append(o[i])
                    continue
            if o is not None:
                changed += 1
            cells.append(fmt(v))
        out.write(d.replace('-', '') + ',' + ','.join(cells) + '\n')
    text = out.getvalue()
    # 상장 첫날 하루 변화 = 재현 식의 그날 변화 (글자로 쓴 값으로 다시 확인 — 예전 글자를 둔 칸의 작은 차이 5e-6 까지만 허용)
    back = {ln[:8]: ln.split(',')[1:] for ln in text.splitlines()[1:]}
    for i, c in enumerate(COLS):
        p, p_first = used[c], IPO[c]
        if p is None or p_first not in dates:
            continue
        j = dates.index(p_first)
        if j < 1:
            continue
        prev = dates[j - 1]
        r_file = float(back[p_first.replace('-', '')][i]) / float(back[prev.replace('-', '')][i]) - 1
        r_pre = 1.0 / p[prev] - 1
        if abs(r_file - r_pre) > 2e-5 * (1 + abs(r_pre)):
            raise SystemExit(f'{c}: 상장 첫날 {p_first} 하루 변화 {r_file:+.6%} 가 재현 식 {r_pre:+.6%} 와 다름 — 멈춤')
    cur = open(PRICES, encoding='utf-8').read()
    if text == cur:
        print(f'prices.csv: 바뀐 것 없음 ({len(dates)}일, 마지막 {dates[-1]})')
        return False
    with open(PRICES + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    os.replace(PRICES + '.tmp', PRICES)
    print(f'prices.csv: 저장 — 새 날 {len(added)}개 {added[-3:]} · 바뀐 값 {changed}개 · 마지막 {dates[-1]}')
    return True


def update_divs():
    """divs.csv — 받은 종목은 새 값으로 합침 · 받지 못한 종목은 예전 줄 그대로 · 바뀔 때만 씀 (True = 바뀜)
    합치는 규칙(2026-11-28 검토): 야후가 이번에 분배금을 하나도 주지 않으면(응답에서 빠짐) 예전 줄 그대로 + 경고 — 종목 줄이 통째로 지워지지 않게
      · 받은 것이 있으면 받은 첫 날 전의 예전 줄 + 받은 줄 (같은 구간은 받은 값 — 날짜를 고친 분배금이 두 번 세지지 않게) · 그 구간에서 빠진 예전 날은 경고"""
    old = {}
    if os.path.exists(DIVS):
        for ln in open(DIVS, encoding='utf-8').read().splitlines()[1:]:
            c = ln.split(',')
            if len(c) >= 4 and c[1]:
                old.setdefault(c[1], []).append(ln)
    rows = []
    for c in COLS:
        prev = old.get(c, [])
        if c not in DIV_GOT:
            rows += prev
            continue
        new = [f"{d.replace('-', '')},{c},{fmt(a)},{fmt(pc)}" for d, a, pc in DIV_GOT[c]]
        if not new:
            if prev:
                print(f'::warning::{c}: 야후 응답에 분배금이 없음 — divs.csv 의 예전 {len(prev)}줄 그대로')
            rows += prev
            continue
        first = min(r.split(',')[0] for r in new)
        keep = [r for r in prev if r.split(',')[0] < first]
        got = {r.split(',')[0] for r in new}
        gone = [r.split(',')[0] for r in prev if r.split(',')[0] >= first and r.split(',')[0] not in got]
        if gone:
            print(f'::warning::{c}: 예전에 있던 분배락일 {len(gone)}개가 이번 야후 응답에 없음 — 뺌 ({", ".join(gone[:5])})')
        rows += keep + new
    rows.sort()
    text = 'date,asset,div,prev_close\n' + ''.join(r + '\n' for r in rows)
    cur = open(DIVS, encoding='utf-8').read() if os.path.exists(DIVS) else ''
    if text == cur:
        print(f'divs.csv: 바뀐 것 없음 ({len(rows)}줄)')
        return False
    with open(DIVS + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    os.replace(DIVS + '.tmp', DIVS)
    print(f'divs.csv: 저장 — {len(rows)}줄 (받은 종목 {len(DIV_GOT)}개 · 그대로 둔 종목 {len([c for c in COLS if c not in DIV_GOT and c in old])}개)')
    return True


def update_nfci():
    raw = get('https://fred.stlouisfed.org/graph/fredgraph.csv?id=NFCI', ua=UA_FRED).decode('utf-8', 'replace')
    rows = []
    for ln in raw.splitlines()[1:]:
        p = ln.strip().split(',')
        if len(p) != 2 or p[1] in ('', '.'):
            continue
        v = float(p[1])
        if not (-10 < v < 20):
            raise ValueError(f'NFCI 값 이상: {ln}')
        rows.append((p[0].replace('-', ''), p[1]))
    if len(rows) < 2000 or rows != sorted(rows):
        raise ValueError(f'NFCI 행 이상 ({len(rows)})')
    old = open(NFCI, encoding='utf-8').read() if os.path.exists(NFCI) else ''
    if old and len(rows) < old.count('\n') - 1:
        raise ValueError('NFCI 행 수가 줄어듦')
    text = 'date,nfci\n' + ''.join(f'{d},{v}\n' for d, v in rows)
    if text == old:
        print(f'nfci.csv: 바뀐 것 없음 (마지막 {rows[-1][0]})')
        return False
    with open(NFCI + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    os.replace(NFCI + '.tmp', NFCI)
    print(f'nfci.csv: 저장 — {len(rows)}주, 마지막 {rows[-1][0]}')
    return True


def main():
    only = '--prelist-only' in sys.argv[1:]
    ch = update_prices(fetch=not only)
    if not only and DIV_GOT:
        try:                        # 분배금은 덤 — 실패해도 이미 쓴 prices.csv · nfci · 갱신 시각은 그대로 진행
            ch = update_divs() or ch
        except Exception as e:
            print(f'::warning::divs.csv: 갱신 실패 — 그대로 둠 ({e!r})')
    if not only:
        try:
            ch = update_nfci() or ch
        except Exception as e:
            print(f'nfci.csv: FRED 실패 — 그대로 둠 ({e})')
    if ch:
        with open(STAMP, 'w', encoding='utf-8', newline='\n') as f:
            f.write(datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ') + '\n')
        print('updated.txt: 갱신')


if __name__ == '__main__':
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        print(f'실패: {e!r}')
        sys.exit(1)
