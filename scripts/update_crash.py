#!/usr/bin/env python3
"""
[CRASH] 미국과 한국 증시의 대폭락 → data/crash.json (화면 /market-crashes/) + data/crash/<지수>.json (일별 종가 · 화면 차트 · 이 스크립트의 보관본)
GitHub Actions '증시 대폭락 자료 갱신' · 표준 라이브러리만

지수 (일별 종가 · 처음부터)
  · 코스피 ............ 1980-01-04 ~ · 다음 금융(1980~ 전체 — 처음 한 번) · 매일은 네이버 금융(겹치는 1990~ 날은 두 곳 값이 같음을 확인함)
  · S&P 500 ........... 1927-12-30 ~ · 야후 ^GSPC (1957-03-04 전은 S&P 전신 지수 — 야후·S&P 가 이어 붙인 값)
  · 나스닥 종합 ....... 1971-02-05 ~ · 야후 ^IXIC
  · 필라델피아 반도체 . 1994-05-04 ~ · 야후 ^SOX (야후 일봉 첫날)
  · 다우 산업 ......... 1896-10-07 ~ · 1991-12-31 까지 MeasuringWorth 'Daily Closing Value of the Dow Jones Average'(처음 한 번) · 1992~ 야후 ^DJI
                        (1896-10-07 ~ 1914-07-30 은 첫 다우 지수(12종목)를 1914년 12월 다시 연 20종목 지수에 이어 붙인 MeasuringWorth 조정값
                         — 당시 발표값 = 조정값 × 약 1.365 · 1896-05-26 ~ 10-06 은 다른 평균이라 쓰지 않음)
  · 아직 끝나지 않은 장의 오늘 봉은 쓰지 않음(정규장 끝 + 20분 전) — 장중 값이 종가로 굳지 않게
  · 받은 최근 값이 보관본과 0.2% 넘게 다른 날이 5일 넘으면(원본 이상) 그 지수는 보관본 그대로 두고 errs 에 적음

폭락 판정 (종가 기준 · 계산은 여기서 · 화면은 그리기만)
  1. 20% 지그재그: 고점에서 20% 이상 내리면 하락 구간 시작, 그 뒤 저점에서 20% 이상 오르면 그 저점에서 끝 → '세부 하락 구간'
  2. 묶기: 바로 다음 세부 구간의 고점이 앞 고점보다 낮고(앞 고점을 회복하지 못함) 저점이 앞 저점보다 더 낮으면 같은 폭락으로 묶음
     (예: 2000~2002 IT 버블 · 2007~2009 금융위기 — 중간 20% 넘는 반등이 있어도 한 번의 폭락)
     바로 다음 구간끼리만 봄 — 사이에 따로 센 폭락이 있으면(예: SOX 2002-11 ~ 2003-02) 그 뒤 더 낮은 저점(2008)도 따로 셈
  3. 폭락의 저점 = 그 고점부터 (고점 회복일 · 다음 폭락 고점) 전까지 가장 낮은 종가 · 회복일 = 저점 뒤 처음으로 고점 종가를 넘은 날
  4. 조정(−10 ~ −20%): 10% 지그재그 하락 구간 중 낙폭이 20% 안 되고 고점이 어느 폭락 기간(고점~저점) 안에도 없는 것
  5. MDD 구간별 횟수: 조정 10~20 · 폭락 20~30 · 30~40 · 40~50 · 50% 이상

PER (폭락 고점·저점의 후행 · 선행 — 칸마다 출처)
  · S&P 500 ...... 2012 전: 로버트 실러 월별 S&P 500 이익(GAAP · 직전 12개월 — datasets/s-and-p-500 사본) — 후행 = 그날 종가 ÷ 그달 이익 · 선행 = 그날 종가 ÷ 12개월 뒤 이익(실제)
                   2012~: 이 사이트 '나스닥 100·S&P 500 지수 분석'(data/usidx/spx_pe.json — SPY 보유 종목 SEC 공시 EPS · 그날까지 알려진 4분기 / 다음 4분기)
  · 나스닥 ....... 2012~: 같은 계산의 나스닥 100(QQQ · data/usidx/ndx_pe.json) — 나스닥 종합 PER 공개 시계열은 없어 '나스닥 100 기준'으로 표시
  · 필라델피아 반도체 2013-08~: 'SOX와 NYSE 반도체 지수 분석'(data/semis/soxx_pe.json — SOXX 보유 종목) · 2002~2013: History of Market SOX 섹터 선행 PER(주간 · data/semis/sox_fwd_ref.json)
  · 코스피 ....... 2004~: 한국은행 ECOS '주식시장(월) — KOSPI 주가이익비율'(월말) × 그날 종가 ÷ 그달 말 종가 (선행 PER 공개 시계열 없음)
                   (ECOS 인증키: 환경변수 ECOS_API_KEY · 없으면 공개 시험용 키 'sample'(한 번에 10줄) 로 최근 10개월만)
  · 나머지 칸 .... scripts/crash_pe.json (공개 자료·기사에서 찾은 값 · 칸마다 출처) — 없으면 비움(화면 '자료 없음')

사유
  · scripts/crash_events.json — 사건마다 이름·사유·출처 · 지수와 고점 날짜 범위로 폭락에 붙임
  · 새로 생긴 폭락(진행 중 포함)에 맞는 사건이 없으면 ev 없음 → 화면 '사유 정리 전(자동 감지)'
"""
import csv, datetime, io, json, os, re, sys, time, urllib.request
from zoneinfo import ZoneInfo

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'data', 'crash.json')
DDIR = os.path.join(ROOT, 'data', 'crash')
EVENTS = os.path.join(ROOT, 'scripts', 'crash_events.json')
PEMAN = os.path.join(ROOT, 'scripts', 'crash_pe.json')
KST, NYT = ZoneInfo('Asia/Seoul'), ZoneInfo('America/New_York')
UA = 'Mozilla/5.0'
SETTLE = 20 * 60
TH, TC = 0.20, 0.10           # 폭락 · 조정 기준
LOG, ERRS, WARNS = [], [], []
D = datetime.date.fromisoformat

IDX = [   # 화면 차례
    {'k': 'kospi', 'name': '코스피', 'en': 'KOSPI', 'sym': '^KS11', 'cc': 'KR', 'start': '1980-01-04'},
    {'k': 'spx', 'name': 'S&P 500', 'en': 'S&P 500', 'sym': '^GSPC', 'cc': 'US', 'start': '1927-12-30'},
    {'k': 'ixic', 'name': '나스닥', 'en': 'Nasdaq Composite', 'sym': '^IXIC', 'cc': 'US', 'start': '1971-02-05'},
    {'k': 'sox', 'name': '필라델피아 반도체', 'en': 'PHLX Semiconductor (SOX)', 'sym': '^SOX', 'cc': 'US', 'start': '1994-05-04'},
    {'k': 'dji', 'name': '다우존스', 'en': 'Dow Jones Industrial Average', 'sym': '^DJI', 'cc': 'US', 'start': '1896-10-07'},
]
SRC = {
    'kospi': '다음 금융(1980~) · 네이버 금융(매일) — 한국거래소 코스피 종가',
    'spx': '야후 파이낸스 ^GSPC (1957-03-04 전은 S&P 전신 지수)',
    'ixic': '야후 파이낸스 ^IXIC',
    'sox': '야후 파이낸스 ^SOX (야후 일봉 첫날 1994-05-04)',
    'dji': 'MeasuringWorth(1896-10-07 ~ 1991 · 1914년 전은 20종목 지수에 이어 붙인 조정값) · 야후 파이낸스 ^DJI(1992~)',
}
MW_CITE = "Samuel H. Williamson, 'Daily Closing Value of the Dow Jones Average, 1885 to Present', MeasuringWorth"


def log(*a):
    s = ' '.join(str(x) for x in a)
    LOG.append(s)
    print(s, flush=True)


def err(s):
    ERRS.append(s)
    log('오류:', s)


def warn(s):
    """갱신을 막지 않는 문제(보관본으로 대신해 자료가 그대로인 경우) — crash.json 의 warns 에 남김"""
    WARNS.append(s)
    log('경고:', s)


def get(url, headers=None, timeout=60, tries=3, data=None):
    h = {'User-Agent': UA}
    h.update(headers or {})
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=h, data=data)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:   # noqa: BLE001
            last = e
            time.sleep(2 + 3 * i)
    raise RuntimeError('%s: %s' % (url[:90], last))


# ─────────────────────────── 일별 종가 보관본 ───────────────────────────
def load_px(k):
    """data/crash/<k>.json = {s: 첫날, d: [앞날과 날 수 차이], v: [종가]} → [(날짜, 종가)]"""
    p = os.path.join(DDIR, k + '.json')
    if not os.path.exists(p):
        return []
    o = json.load(open(p, encoding='utf-8'))
    out, cur = [], D(o['s'])
    for i, (gap, v) in enumerate(zip(o['d'], o['v'])):
        cur = cur + datetime.timedelta(days=gap) if i else cur
        out.append((cur.isoformat(), v))
    return out


def rnd(v):
    return round(v, 4) if v < 100 else round(v, 2)


def save_px(k, rows):
    os.makedirs(DDIR, exist_ok=True)
    s = rows[0][0]
    gaps, prev = [], D(s)
    for d, _ in rows:
        dd = D(d)
        gaps.append((dd - prev).days)
        prev = dd
    o = {'updated': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'last': rows[-1][0], 's': s, 'd': gaps, 'v': [rnd(v) for _, v in rows]}
    with open(os.path.join(DDIR, k + '.json'), 'w', encoding='utf-8') as f:
        json.dump(o, f, separators=(',', ':'))


def merge(k, old, new):
    """보관본(old)에 새로 받은 최근 값(new)을 이어 붙임 — 겹치는 날이 0.2% 넘게 다른 날이 5일 넘으면 원본 이상으로 보고 old 그대로"""
    if not new:
        return old
    new = [(d, rnd(v)) for d, v in new]   # 보관본과 같은 자리수(같은 날 값이 그대로면 파일도 그대로)
    o = dict(old)
    diff = [(d, o[d], v) for d, v in new if d in o and abs(v / o[d] - 1) > 0.002]
    if len(diff) > 5:
        err('%s 받은 값이 보관본과 0.2%% 넘게 다른 날 %d일(예: %s) — 보관본 그대로' % (k, len(diff), diff[:3]))
        return old
    for d, a, b in diff:
        log('  %s %s 값 바뀜 %s → %s (원본 정정)' % (k, d, a, b))
    first = new[0][0]
    return [r for r in old if r[0] < first] + list(new)


def yahoo(sym, start_ts):
    for host in ('query1', 'query2'):
        try:
            j = json.loads(get('https://%s.finance.yahoo.com/v8/finance/chart/%s?period1=%d&period2=%d&interval=1d' % (
                host, urllib.request.quote(sym), start_ts, int(time.time()) + 86400)))
            r = j['chart']['result'][0]
            break
        except Exception as e:   # noqa: BLE001
            last = e
    else:
        raise RuntimeError('야후 %s: %s' % (sym, last))
    m = r.get('meta') or {}
    off = int(m.get('gmtoffset') or 0)
    reg = (m.get('currentTradingPeriod') or {}).get('regular') or {}
    open_d = None
    if reg.get('start') and reg.get('end') and time.time() < reg['end'] + SETTLE:
        open_d = datetime.datetime.fromtimestamp(reg['start'] + off, datetime.timezone.utc).date().isoformat()
    rows = {}
    for t, c in zip(r.get('timestamp') or [], ((r.get('indicators') or {}).get('quote') or [{}])[0].get('close') or []):
        if c is None or c <= 0:
            continue
        d = datetime.datetime.fromtimestamp(t + off, datetime.timezone.utc).date().isoformat()
        rows[d] = float(c)
    if open_d and open_d in rows:
        log('  %s 오늘(%s) 장이 아직 끝나지 않아 그날 봉은 뺌' % (sym, open_d))
        del rows[open_d]
    return sorted(rows.items())


def kr_open_day(now=None):
    """한국 정규장이 아직 안 끝난(15:30 + 20분 전) 오늘 날짜 — 주말은 None"""
    n = datetime.datetime.now(KST) if now is None else now
    if n.weekday() >= 5:
        return None
    return n.date().isoformat() if n.hour * 60 + n.minute < 15 * 60 + 30 + SETTLE // 60 else None


def naver_kospi(start):
    s = get('https://api.finance.naver.com/siseJson.naver?symbol=KOSPI&requestType=1&startTime=%s&endTime=%s&timeframe=day' % (
        start.replace('-', ''), (datetime.date.today() + datetime.timedelta(days=1)).strftime('%Y%m%d'))).decode('utf-8', 'ignore')
    rows = [('%s-%s-%s' % (a[:4], a[4:6], a[6:]), float(c)) for a, c in re.findall(r'\["(\d{8})",\s*[\d.]+,\s*[\d.]+,\s*[\d.]+,\s*([\d.]+)', s)]
    return sorted(dict(rows).items())


def daum_kospi(pages=None):
    """다음 금융 코스피 일별(1980-01-04 ~) — pages=None 이면 전체(약 125쪽)"""
    H = {'Referer': 'https://finance.daum.net/domestic/kospi'}
    out, p, total = {}, 1, None
    while True:
        j = json.loads(get('https://finance.daum.net/api/market_index/days?page=%d&perPage=100&market=KOSPI&pagination=true' % p, H))
        total = j.get('totalPages') or 1
        for x in j.get('data') or []:
            if x.get('tradePrice'):
                out[x['date'][:10]] = float(x['tradePrice'])
        p += 1
        if p > total or (pages and p > pages):
            break
        time.sleep(0.15)
    return sorted(out.items())


def mw_dji():
    """MeasuringWorth 다우 일별(1896-10-07 ~ 1991-12-31) — CSV 내보내기"""
    s = get('https://www.measuringworth.com/datasets/DJA/export.php?monthStartD=10&dayStartD=07&yearStartD=1896&monthEndD=12&dayEndD=31&yearEndD=1991',
            timeout=120).decode('utf-8', 'ignore')
    rows = []
    for r in csv.reader(io.StringIO(s)):
        if len(r) == 2 and re.match(r'^\d+/\d+/\d{4}$', r[0]):
            m, d, y = map(int, r[0].split('/'))
            rows.append(('%04d-%02d-%02d' % (y, m, d), float(r[1])))
    return rows


def update_px(spec):
    k, old = spec['k'], load_px(spec['k'])
    try:
        if k == 'kospi':
            if not old:   # 처음: 1980년대는 다음 금융(네이버는 1990-01-04 부터) + 1990~ 네이버(두 곳 값이 같음 — 다음엔 2000-05-01 이 빠져 있음)
                dm = daum_kospi()
                nv = naver_kospi('1990-01-01')
                if len(nv) < 9000:
                    raise RuntimeError('네이버 코스피 1990~ 자료가 짧음 %d' % len(nv))
                new = [r for r in dm if r[0] < nv[0][0]] + nv
            else:
                st = (D(old[-1][0]) - datetime.timedelta(days=400)).isoformat()
                try:
                    new = naver_kospi(st)
                except Exception as e:   # noqa: BLE001
                    log('  네이버 실패 → 다음 금융:', e)
                    new = daum_kospi(pages=3)
            od = kr_open_day()
            if od:
                new = [r for r in new if r[0] != od]
            rows = merge(k, old, new)
        elif k == 'dji' and not old:
            mw = [r for r in mw_dji() if r[0] >= '1896-10-07']
            y = yahoo('^DJI', int(datetime.datetime(1991, 12, 1).timestamp()))
            rows = [(d, rnd(v)) for d, v in mw if d < '1992-01-02'] + [(d, rnd(v)) for d, v in y if d >= '1992-01-02']
        else:
            st = int(time.time()) - 400 * 86400 if old else -2600000000
            rows = merge(k, old, yahoo(spec['sym'], st))
    except Exception as e:   # noqa: BLE001
        err('%s 시세 못 받음: %s' % (spec['name'], e))
        rows = old
    p = os.path.join(DDIR, k + '.json')
    fmt_old = os.path.exists(p) and 'updated' not in json.load(open(p, encoding='utf-8'))   # 예전 형식(updated·last 없음)이면 한 번 다시 씀
    if rows and (rows != old or fmt_old):
        save_px(k, rows)
    return rows


# ─────────────────────────── 폭락 판정 ───────────────────────────
def zigzag(s, th):
    """종가 [(날짜, 값)] → 바뀜점 [('H'|'L', i)] · 마지막 상태(mode, hi, lo)"""
    piv, mode, hi, lo = [], None, 0, 0
    for i, (_, v) in enumerate(s):
        if mode is None:
            if v > s[hi][1]:
                hi = i
            if v < s[lo][1]:
                lo = i
            if hi < i and v <= s[hi][1] * (1 - th):
                piv.append(('H', hi)); mode, lo = 'down', i
            elif lo < i and v >= s[lo][1] * (1 + th):
                piv.append(('L', lo)); mode, hi = 'up', i
        elif mode == 'down':
            if v < s[lo][1]:
                lo = i
            if v >= s[lo][1] * (1 + th):
                piv.append(('L', lo)); mode, hi = 'up', i
        else:
            if v > s[hi][1]:
                hi = i
            if v <= s[hi][1] * (1 - th):
                piv.append(('H', hi)); mode, lo = 'down', i
    return piv, mode, hi, lo


def legs(s, th):
    """하락 구간 [(고점 i, 저점 i, 진행 중)] — 마지막 고점 뒤 아직 20% 반등이 없으면 지금까지 최저가 저점"""
    piv, mode, hi, lo = zigzag(s, th)
    out = []
    for k, (t, i) in enumerate(piv):
        if t == 'H':
            j = piv[k + 1][1] if k + 1 < len(piv) else lo
            out.append((i, j, k + 1 >= len(piv)))
    return out


def crashes(s, th=TH):
    G = [[l] for l in legs(s, th)]
    changed = True
    while changed:
        changed = False
        for k in range(len(G) - 1):
            a, b = G[k], G[k + 1]
            if s[b[0][0]][1] < s[a[0][0]][1] and min(s[x[1]][1] for x in b) < min(s[x[1]][1] for x in a):
                G[k] = a + b
                del G[k + 1]
                changed = True
                break
    out = []
    for k, g in enumerate(G):
        h = g[0][0]
        rec = next((i for i in range(h + 1, len(s)) if s[i][1] > s[h][1]), None)
        nxt = G[k + 1][0][0] if k + 1 < len(G) else len(s)
        end = min(x for x in (rec, nxt, len(s)) if x is not None)
        t = min(range(h, end), key=lambda i: (s[i][1], i))
        out.append({'h': h, 't': t, 'rec': rec, 'legs': [(a, b) for a, b, _ in g]})
    return out


def corrections(s, C, th=TC):
    win = [(s[c['h']][0], s[c['t']][0]) for c in C]
    out = []
    for i, j, og in legs(s, th):
        dd = s[j][1] / s[i][1] - 1
        if any(a <= s[i][0] <= b for a, b in win):
            continue
        if dd <= -TH:
            err('20%% 넘는 하락이 폭락 목록 밖에 있음 %s → %s (규칙 점검)' % (s[i], s[j]))
            continue
        out.append((i, j, og))
    return out


def bucket(mdd):
    a = -mdd
    return 'c50' if a >= 50 else 'c40' if a >= 40 else 'c30' if a >= 30 else 'c20' if a >= 20 else 'c10'


# ─────────────────────────── PER ───────────────────────────
def ym_add(ym, k):
    y, m = int(ym[:4]), int(ym[5:7]) + k
    y += (m - 1) // 12
    m = (m - 1) % 12 + 1
    return '%04d-%02d' % (y, m)


def shiller():
    """({YYYY-MM: 이익(직전 12개월 · GAAP)}, {YYYY-MM: 그달 평균 지수}) — datasets/s-and-p-500(실러 자료 사본)"""
    s = get('https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv').decode('utf-8')
    out, px = {}, {}
    for r in csv.DictReader(io.StringIO(s)):
        try:
            e = float(r.get('Earnings') or 0)
            p = float(r.get('SP500') or 0)
        except ValueError:
            continue
        if e > 0:
            out[r['Date'][:7]] = e
        if p > 0:
            px[r['Date'][:7]] = p
    if len(out) < 1500:
        raise RuntimeError('실러 이익 자료가 너무 짧음 %d' % len(out))
    return out, px


def ecos_kospi_per(cache):
    """한국은행 ECOS 901Y014 · 1110000 KOSPI 주가이익비율(월) — cache {YYYYMM: 값} 에 최근 10개월 더함"""
    key = os.environ.get('ECOS_API_KEY') or 'sample'
    now = datetime.datetime.now(KST)
    a = ym_add('%04d-%02d' % (now.year, now.month), -9).replace('-', '')
    b = '%04d%02d' % (now.year, now.month)
    j = json.loads(get('https://ecos.bok.or.kr/api/StatisticSearch/%s/json/kr/1/10/901Y014/M/%s/%s/1110000' % (key, a, b)))
    rows = (j.get('StatisticSearch') or {}).get('row') or []
    if not rows and 'RESULT' in j and 'INFO-200' not in json.dumps(j['RESULT']):
        raise RuntimeError('ECOS %s' % j['RESULT'])
    for x in rows:
        cache[x['TIME']] = float(x['DATA_VALUE'])
    return cache


def rows_by_date(o):
    c = o['c']
    return {r[0]: dict(zip(c, r)) for r in o['r']}


def on_or_before(m, d, maxgap=7):
    """dict(날짜 → 값) 에서 d 또는 그 전 maxgap 일 안의 마지막 값"""
    for i in range(maxgap + 1):
        x = (D(d) - datetime.timedelta(days=i)).isoformat()
        if x in m:
            return m[x]
    return None


class PE:
    def __init__(self, px):
        self.px = {k: dict(v) for k, v in px.items()}
        self.sh = self.shp = None
        try:
            self.sh, self.shp = shiller()
            log('실러 이익 %d개월 (마지막 %s)' % (len(self.sh), max(self.sh)))
        except Exception as e:   # noqa: BLE001
            err('실러 S&P 500 이익 못 받음: %s' % e)
        jl = lambda p: json.load(open(os.path.join(ROOT, 'data', p), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, 'data', p)) else None
        self.spy = rows_by_date(jl('usidx/spx_pe.json') or {'c': [], 'r': []})
        self.qqq = rows_by_date(jl('usidx/ndx_pe.json') or {'c': [], 'r': []})
        self.soxx = rows_by_date(jl('semis/soxx_pe.json') or {'c': [], 'r': []})
        ref = jl('semis/sox_fwd_ref.json') or {'r': []}
        self.soxref = sorted((d, v) for d, v in ref['r'] if v)
        self.kper = {}
        p = os.path.join(DDIR, 'kospi_per.json')
        if os.path.exists(p):
            self.kper = json.load(open(p, encoding='utf-8')).get('m', {})
        try:
            n0 = len(self.kper)
            ecos_kospi_per(self.kper)
            log('ECOS 코스피 PER %d개월 (+%d · 마지막 %s)' % (len(self.kper), len(self.kper) - n0, max(self.kper) if self.kper else '-'))
            with open(p, 'w', encoding='utf-8') as f:
                json.dump({'src': '한국은행 ECOS 901Y014 · KOSPI 주가이익비율(월)', 'm': dict(sorted(self.kper.items()))}, f, ensure_ascii=False, separators=(',', ':'))
        except Exception as e:   # noqa: BLE001
            # 월별 자료라 보관본(kospi_per.json)이 최근이면 그대로 써서 결과가 바뀌지 않음 → 한 번의 접속 실패(2026-12-22 시간 초과)로 갱신 전체를 막지 않음
            # 보관본 마지막 달이 3달 넘게 지났으면(원본이 오래 멈춤) 지금처럼 오류
            now = datetime.datetime.now(KST)
            last = max(self.kper) if self.kper else None
            gap = (now.year * 12 + now.month) - (int(last[:4]) * 12 + int(last[4:6])) if last else None
            if gap is not None and gap <= 3:
                warn('ECOS 코스피 PER 못 받음 — 보관본(마지막 %s) 사용: %s' % (last, e))
            else:
                err('ECOS 코스피 PER 못 받음 (보관본 마지막 %s): %s' % (last, e))
        self.man = json.load(open(PEMAN, encoding='utf-8')) if os.path.exists(PEMAN) else {}
        self.used_man = set()

    def mon_end_close(self, k, ym):
        xs = [d for d in self.px[k] if d[:7] == ym]
        return self.px[k][max(xs)] if xs else None

    def at(self, k, d):
        """그날 후행·선행 PER → {t, f, ft(r 실제 · m 실제+예상 · c 당시 예상), s(출처 키)} 들의 목록(칸마다 따로 출처)"""
        P = self.px[k].get(d)
        t = f = None
        ts = fs = None
        ft = None
        note = None
        if k == 'spx':
            if d >= '2012-01-03' and on_or_before(self.spy, d):
                r = on_or_before(self.spy, d)
                t, ts = r.get('pe_ttm'), 'spy'
                f, fs = r.get('pe_ntm'), 'spy'
                ft = 'r' if (r.get('est') or 0) == 0 else 'm'
            elif self.sh and P:
                ym = d[:7]
                if ym in self.sh:
                    t, ts = P / self.sh[ym], 'shiller'
                if ym_add(ym, 12) in self.sh:
                    f, fs, ft = P / self.sh[ym_add(ym, 12)], 'shiller', 'r'
        elif k == 'ixic' and d >= '2012-01-03' and on_or_before(self.qqq, d):
            r = on_or_before(self.qqq, d)
            t, ts, f, fs = r.get('pe_ttm'), 'qqq', r.get('pe_ntm'), 'qqq'
            ft = 'r' if (r.get('est') or 0) == 0 else 'm'
        elif k == 'sox':
            if d >= '2013-08-15' and on_or_before(self.soxx, d):
                r = on_or_before(self.soxx, d)
                t, ts, f, fs = r.get('pe_ttm'), 'soxx', r.get('pe_ntm'), 'soxx'
                ft = 'r' if (r.get('est') or 0) == 0 else 'm'
            elif self.soxref and self.soxref[0][0] <= d:
                cand = [x for x in self.soxref if x[0] <= d]
                if cand and (D(d) - D(cand[-1][0])).days <= 7:
                    f, fs, ft = cand[-1][1], 'soxref', 'c'
        elif k == 'kospi' and P:
            ym = d[:7]
            v = self.kper.get(ym.replace('-', ''))
            me = self.mon_end_close(k, ym)
            if v and me:
                t, ts = v * P / me, 'ecos'
        m = (self.man.get(k) or {}).get(d) or {}
        if m:
            self.used_man.add((k, d))
        out = {}
        if t is None and m.get('t') is not None:
            t, ts = m['t'], 'm'
        if f is None and m.get('f') is not None:
            f, fs, ft = m['f'], 'm', m.get('ft') or 'c'
        if t is not None:
            out['t'] = round(t, 1)
            out['ts'] = ts
        if f is not None:
            out['f'] = round(f, 1)
            out['fs'] = fs
            out['ft'] = ft
        if m and (ts == 'm' or fs == 'm'):
            out['m'] = {x: m[x] for x in ('src', 'url', 'note') if m.get(x)}
        if k in ('dji', 'ixic') and t is None and f is None:
            r = self.spx_ref(d)
            if r:
                out['ref'] = r
        return out or None

    def spx_ref(self, d):
        """다우·나스닥 칸이 비었을 때 참고로 보일 같은 날 S&P 500 PER — 그날 S&P 종가가 없으면(1928년 전) 실러 그달 평균 지수"""
        if d >= '2012-01-03':
            r = on_or_before(self.spy, d)
            if r and r.get('pe_ttm'):
                return {'t': round(r['pe_ttm'], 1), 'f': round(r['pe_ntm'], 1) if r.get('pe_ntm') else None, 's': 'spy'}
            return None
        if not self.sh:
            return None
        ym = d[:7]
        P = self.px['spx'].get(d) or (self.shp or {}).get(ym)
        if not P or ym not in self.sh:
            return None
        f = round(P / self.sh[ym_add(ym, 12)], 1) if ym_add(ym, 12) in self.sh else None
        return {'t': round(P / self.sh[ym], 1), 'f': f, 's': 'shiller'}


PESRC = {
    'shiller': {'n': '로버트 실러 S&P 500 월별 이익(GAAP 발표 이익 · 직전 12개월)', 'u': 'https://github.com/datasets/s-and-p-500',
                'd': '후행 = 그날 종가 ÷ 그달 직전 12개월 이익 · 선행 = 그날 종가 ÷ 12개월 뒤 직전 12개월 이익(그 뒤 실제로 나온 이익)'},
    'spy': {'n': '이 사이트 계산 — SPY(S&P 500) 보유 종목 SEC 공시 EPS', 'u': '/nasdaq100-sp500-index/',
            'd': '후행 = 그날까지 발표된 최근 4개 분기 · 선행 = 다음 4개 분기(이미 발표된 분기는 실제 값 · 아직이면 예상)'},
    'qqq': {'n': '이 사이트 계산 — 나스닥 100(QQQ) 보유 종목 SEC 공시 EPS · 나스닥 종합이 아닌 나스닥 100 기준', 'u': '/nasdaq100-sp500-index/',
            'd': '나스닥 종합지수 PER 공개 시계열이 없어 대표 100종목(나스닥 100) 값으로 대신 보여 줍니다'},
    'soxx': {'n': '이 사이트 계산 — SOXX(필라델피아 반도체 지수 추종) 보유 종목 EPS', 'u': '/semiconductor-index/',
             'd': '후행 = 최근 4개 분기 · 선행 = 다음 4개 분기(발표된 분기는 실제 · 아직이면 예상)'},
    'soxref': {'n': 'History of Market — 필라델피아 반도체 지수 섹터 선행 PER(주간)', 'u': 'https://www.historyofmarket.com/',
               'd': '당시 시장 예상 이익 기준 선행 PER(그 주 값)'},
    'ecos': {'n': '한국은행 경제통계시스템(ECOS) — KOSPI 주가이익비율(월말)', 'u': 'https://ecos.bok.or.kr/',
             'd': '그달 말 PER × 그날 종가 ÷ 그달 말 종가(한 달 안에서는 이익이 같다고 봄) · 2004년부터'},
    'm': {'n': '공개 자료·기사(칸마다 출처)', 'u': '', 'd': '공개된 값을 찾은 칸 — 마우스를 올리면 출처'},
}


# ─────────────────────────── 사유 ───────────────────────────
def load_events():
    if not os.path.exists(EVENTS):
        return []
    return json.load(open(EVENTS, encoding='utf-8'))['ev']


def match_event(evs, k, hd):
    for e in evs:
        for a in e.get('at', []):
            if a[0] == k and a[1] <= hd <= a[2]:
                return e['id']
    return None


# ─────────────────────────── 만들기 ───────────────────────────
def days(a, b):
    return (D(b) - D(a)).days


def build(px, evs):
    pe = PE(px)
    out = {}
    for spec in IDX:
        k, s = spec['k'], px[spec['k']]
        C = crashes(s)
        K = corrections(s, C)
        ath = max(range(len(s)), key=lambda i: (s[i][1], i))
        cr = []
        for n, c in enumerate(C, 1):
            h, t, rec = c['h'], c['t'], c['rec']
            hd, td = s[h][0], s[t][0]
            mdd = round((s[t][1] / s[h][1] - 1) * 100, 2)
            x = {'n': n, 'h': [hd, rnd(s[h][1])], 't': [td, rnd(s[t][1])], 'mdd': mdd, 'dd': days(hd, td), 'td': t - h,
                 'b': bucket(mdd)}
            if rec is not None:
                x['rec'] = s[rec][0]
                x['rd'] = days(td, s[rec][0])
                x['rt'] = days(hd, s[rec][0])
            else:
                x['on'] = 1
            if len(c['legs']) > 1:
                x['legs'] = [[s[a][0], rnd(s[a][1]), s[b][0], rnd(s[b][1]), round((s[b][1] / s[a][1] - 1) * 100, 2)] for a, b in c['legs']]
            ev = match_event(evs, k, hd)
            if ev:
                x['ev'] = ev
            ph, pt = pe.at(k, hd), pe.at(k, td)
            if ph or pt:
                x['pe'] = {'h': ph, 't': pt}
            cr.append(x)
        corr = [[s[i][0], rnd(s[i][1]), s[j][0], rnd(s[j][1]), round((s[j][1] / s[i][1] - 1) * 100, 2)] + ([1] if og else []) for i, j, og in K]
        cnt = {b: 0 for b in ('c10', 'c20', 'c30', 'c40', 'c50')}
        cnt['c10'] = len(corr)
        for x in cr:
            cnt[x['b']] += 1
        # 지금 상태: 사상 최고가 대비 · 마지막 지그재그 고점 대비 · 진행 중 폭락이 아직 내려가는 중(20% 반등 전)인지
        p20, m20, _, _ = zigzag(s, TH)
        if cr and cr[-1].get('on') and m20 == 'down':
            cr[-1]['dn'] = 1
        piv, mode, hi, lo = zigzag(s, TC)
        last = s[-1]
        yrs = days(s[0][0], last[0]) / 365.25
        done = [x for x in cr if not x.get('on')]
        st = {
            'n': len(cr), 'worst': min((x['mdd'] for x in cr), default=None),
            'avg': round(sum(x['mdd'] for x in cr) / len(cr), 1) if cr else None,
            'dd_med': sorted(x['dd'] for x in cr)[len(cr) // 2] if cr else None,
            'rt_med': sorted(x['rt'] for x in done)[len(done) // 2] if done else None,
            'rt_max': max(done, key=lambda x: x['rt'])['n'] if done else None,
            'per10y': round(len(cr) / yrs * 10, 2),
            'yrs': round(yrs, 1),
        }
        nowx = {'ath': [s[ath][0], rnd(s[ath][1])], 'ddath': round((last[1] / s[ath][1] - 1) * 100, 2)}
        if mode == 'up' or mode is None:
            nowx['hi'] = [s[hi][0], rnd(s[hi][1])]
            nowx['ddhi'] = round((last[1] / s[hi][1] - 1) * 100, 2)
        out[k] = {'name': spec['name'], 'en': spec['en'], 'sym': spec['sym'], 'cc': spec['cc'], 'src': SRC[k],
                  'first': [s[0][0], rnd(s[0][1])], 'last': [last[0], rnd(last[1])], 'cnt': cnt, 'st': st, 'now': nowx,
                  'cr': cr, 'corr': corr}
        log('%s %s ~ %s · 폭락 %d · 조정 %d · 최악 %s%% · 지금 최고가 대비 %s%%' % (spec['name'], s[0][0], last[0], len(cr), len(corr), st['worst'], nowx['ddath']))
    unused = [(k, d) for k, m in pe.man.items() if isinstance(m, dict) for d in m if not d.startswith('_') and (k, d) not in pe.used_man]
    if unused:
        log('참고: crash_pe.json 에서 폭락 날짜와 맞지 않아 쓰지 않은 값', unused)
    return out


def cross_events(idx, px):
    """여러 지수에 같은 사건이 있으면 지수마다 낙폭을 나란히 — 폭락이 아닌 지수는 같은 기간(가장 이른 고점 ~ 가장 늦은 저점) 안 최대 낙폭"""
    by = {}
    for k, v in idx.items():
        for x in v['cr']:
            if x.get('ev'):
                by.setdefault(x['ev'], {})[k] = x
    out = []
    for ev, m in by.items():
        if len(m) < 2:
            continue
        w0 = min(x['h'][0] for x in m.values())
        w1 = max(x['t'][0] for x in m.values())
        row = {'ev': ev, 'w': [w0, w1], 'v': {}}
        for spec in IDX:
            k = spec['k']
            if k in m:
                x = m[k]
                row['v'][k] = {'mdd': x['mdd'], 'n': x['n'], 'h': x['h'][0], 't': x['t'][0]}
                continue
            s = [r for r in px[k] if w0 <= r[0] <= w1]
            if len(s) < 5 or px[k][0][0] > w0:
                continue
            pk, best = s[0], (0, None, None)
            for r in s:
                if r[1] > pk[1]:
                    pk = r
                dd = r[1] / pk[1] - 1
                if dd < best[0]:
                    best = (dd, pk[0], r[0])
            if best[1]:
                row['v'][k] = {'mdd': round(best[0] * 100, 2), 'h': best[1], 't': best[2], 'x': 1}
        out.append(row)
    out.sort(key=lambda r: r['w'][0])
    return out


def main():
    t0 = time.time()
    old = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else None
    px = {}
    for spec in IDX:
        rows = update_px(spec)
        if not rows:
            err('%s 자료 없음 — 중단' % spec['name'])
            return 1
        px[spec['k']] = rows
        log('%s 일별 %d개 (%s ~ %s)' % (spec['name'], len(rows), rows[0][0], rows[-1][0]))
    evs = load_events()
    idx = build(px, evs)
    evmap = {e['id']: {k: e[k] for k in ('name', 'y', 'tag', 'why', 'src') if k in e} for e in evs}
    used = {x['ev'] for v in idx.values() for x in v['cr'] if 'ev' in x}
    d = {'v': 1, 'updated': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
         'rule': {'th': int(TH * 100), 'tc': int(TC * 100)}, 'order': [s['k'] for s in IDX], 'idx': idx, 'xev': cross_events(idx, px),
         'ev': {k: v for k, v in evmap.items() if k in used}, 'pesrc': PESRC, 'mw': MW_CITE, 'errs': ERRS, 'warns': WARNS}
    sig = lambda o: json.dumps({k: v for k, v in (o or {}).items() if k not in ('updated', 'errs', 'warns')}, sort_keys=True, ensure_ascii=False)
    if old and sig(old) == sig(d):
        log('바뀐 것 없음 — 파일 그대로')
        return 0
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    log('저장 %s (%.0fKB) · %.0f초 · 오류 %d' % (os.path.relpath(OUT, ROOT), os.path.getsize(OUT) / 1024, time.time() - t0, len(ERRS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
