#!/usr/bin/env python3
"""
[FEDIND] 연준 금리 결정 지표 → data/fedind.json (화면 /fed-indicators/ · GitHub Actions '연준 금리 결정 지표 갱신' · 표준 라이브러리만)

연준(FOMC)이 금리를 정할 때 가장 크게 보는 지표의 과거·현재·예상치를 한 파일로 모읍니다.
받지 못한 부분은 직전 data/fedind.json 값을 그대로 둡니다(한 곳이 잠시 막혀도 화면이 깨지지 않게 · errs 에 기록).

자료 (모두 공식 기관·공개 자료)
  · 경제 지표(과거·현재) ... FRED(세인트루이스 연은) fredgraph.csv — 근원 PCE·PCE·CPI·근원 CPI 물가지수, 실업률, 비농업 일자리,
                              평균 시간당 임금, 구인 건수(JOLTS)·실업자 수, 신규 실업수당 청구, 실질 GDP 성장률, 미시간대 기대 인플레이션,
                              5년 기대 인플레이션(BEI), 2년 국채 금리, 연방기금 실효금리, 삼 규칙 경기침체 지표, 기준금리 목표(범위)
  · 기준금리 최신값 ......... 뉴욕연은 EFFR API (실효금리 · 목표 범위 — FRED 보다 하루 빠름)
  · 앞으로 예상치
      - FOMC 경제 전망(SEP) · 점도표 ... 연준 'FOMC Projections materials'(fomcprojtabl*.htm) — 중앙값·중심 경향·범위·지난 전망 · 점 분포
      - 지난 SEP 중앙값 ................. 같은 페이지(연준 일정 페이지에 있는 전부) — 처음 한 번 받아 두고 새 것만 더 받음
      - 시장 예상 금리 경로 ............. CBOT 30일 연방기금 선물(야후 파이낸스 ZQ 월물 13개 — 화면은 Worker /q 로 실시간으로 다시 받음)
      - 물가 나우캐스트 ................. 클리블랜드 연은 Inflation Nowcasting(CPI·근원 CPI·PCE·근원 PCE 전년 대비 · 전월 대비)
      - GDP 나우캐스트 .................. 애틀랜타 연은 GDPNow(최신 추정 · 실패하면 FRED GDPNOW)
  · 일정
      - FOMC 회의 ....................... 연준 FOMC 일정(fomccalendars — 점도표 회의 * 표시)
      - 발표 일정 ....................... BLS(CPI·고용보고서·JOLTS) · BEA(PCE·GDP) 공식 일정 · 실업수당 청구는 매주 목요일(목요일이 연방 공휴일이면 수요일)

규칙
  · 파생 값은 여기서 계산해 화면은 그리기만: 전년 대비(%) · 3개월 연율(%) · 전월 대비 증감(천 명) · 3개월 평균 · 4주 평균 · 구인/실업자 비율
  · 달 사이에 빠진 달(예: 2025-10 정부 업무 정지로 CPI 미발표)은 메우지 않음 — 그 달·그 달을 기준으로 하는 전년 대비는 비움
  · 선물만 바뀐 경우(장중) 6시간에 한 번만 파일을 다시 씀 — 화면은 실시간 시세를 따로 받으므로 커밋이 너무 잦지 않게
"""
import csv, datetime, hashlib, html, io, json, os, re, sys, time, urllib.request
import concurrent.futures as cf
from zoneinfo import ZoneInfo

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'data', 'fedind.json')
KST, NYT = ZoneInfo('Asia/Seoul'), ZoneInfo('America/New_York')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'
UA_BOT = 'research-bot admin@example.com'   # BLS 는 브라우저 이름이면 403 — 일반 연락 문자열(사용자 메일 아님)
FRED = 'https://fred.stlouisfed.org/graph/fredgraph.csv?id=%s&cosd=%s'
FED = 'https://www.federalreserve.gov'
CLEV = 'https://www.clevelandfed.org/-/media/files/webcharts/inflationnowcasting/'
FUT_KEEP_H = 6          # 선물만 바뀌었으면 이 시간 안에는 파일을 다시 쓰지 않음
LOG, ERRS = [], []
MON = {m: i + 1 for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'])}
MON3 = {k[:3]: v for k, v in MON.items()}
MON3['Sep'] = 9
FUT_CODE = 'FGHJKMNQUVXZ'


def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s, flush=True)


def get(url, ua=UA, timeout=60, tries=3):
    err = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': ua, 'Accept': '*/*', 'Accept-Language': 'en-US,en;q=0.9'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as e:
            err = e
            time.sleep(2 + 3 * i)
    raise RuntimeError('%s — %s' % (url.split('?')[0], err))


def strip(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def r2(v, n=2):
    return None if v is None else round(v + 0.0, n)


# ─────────────────────────── 1. FRED 경제 지표 ───────────────────────────
def parse_fred(text):
    """fredgraph.csv → [(YYYY-MM-DD, 값)] (빈 값 '.' 은 뺌) · 머리 'observation_date,ID' 또는 'DATE,ID'"""
    rows = list(csv.reader(io.StringIO(text)))
    if not rows or len(rows[0]) < 2 or not re.match(r'(?i)(observation_date|date)$', rows[0][0].strip()):
        raise ValueError('FRED CSV 머리가 이상함: %r' % (rows[0] if rows else None))
    out = []
    for r in rows[1:]:
        if len(r) >= 2 and re.match(r'\d{4}-\d{2}-\d{2}$', r[0]) and r[1].strip() not in ('', '.'):
            out.append((r[0], float(r[1])))
    return out


# id → 시작일 (일별 자료는 최근만 — 지금 값과 목표 변경점용)
def fred_ids(today):
    recent = (today - datetime.timedelta(days=75)).isoformat()
    return {
        'PCEPILFE': '1989-01-01', 'PCEPI': '1989-01-01', 'CPIAUCSL': '1989-01-01', 'CPILFESL': '1989-01-01',
        'UNRATE': '1990-01-01', 'PAYEMS': '1989-10-01', 'CES0500000003': '2006-03-01', 'JTSJOL': '2000-12-01', 'UNEMPLOY': '2000-12-01',
        'ICSA': '2000-01-01', 'A191RL1Q225SBEA': '1990-01-01', 'MICH': '1990-01-01', 'T5YIEM': '2003-01-01', 'GS2': '1990-01-01',
        'FEDFUNDS': '1990-01-01', 'SAHMREALTIME': '1990-01-01', 'GDPNOW': '2011-01-01',
        'DGS2': recent, 'T5YIE': recent, 'DFEDTARU': '2008-12-16', 'DFEDTARL': '2008-12-16', 'DFEDTAR': '1982-09-27',
    }


def fetch_fred(ids):
    """여러 계열을 4개씩 동시에 받음 → {id: [(날짜, 값)]} · 실패한 id 는 빠짐(ERRS)"""
    out = {}

    def one(k):
        return k, parse_fred(get(FRED % (k, ids[k]), timeout=45, tries=4))
    with cf.ThreadPoolExecutor(4) as ex:
        for f in cf.as_completed([ex.submit(one, k) for k in ids]):
            try:
                k, rows = f.result()
                if not rows:
                    raise ValueError('빈 자료')
                out[k] = rows
            except Exception as e:
                ERRS.append('FRED ' + str(e)[:160]); log('  ! FRED', e)
    return out


def ym_add(m, k):
    y, mo = int(m[:4]), int(m[5:7]) - 1 + k
    return '%04d-%02d' % (y + mo // 12, mo % 12 + 1)


def monthly(rows):
    """[(날짜, 값)] → {YYYY-MM: 값} (달마다 1개 · 빠진 달은 없음 그대로)"""
    return {d[:7]: v for d, v in rows}


def yoy(m):
    """{YYYY-MM: 지수} → [[YYYY-MM, 전년 대비 %]] (12달 전 값이 없으면 그 달은 뺌)"""
    return [[k, r2((v / m[ym_add(k, -12)] - 1) * 100)] for k, v in sorted(m.items()) if ym_add(k, -12) in m]


def ann3(m):
    """3개월 연율 %: (지수 / 3달 전 지수)^4 − 1"""
    return [[k, r2(((v / m[ym_add(k, -3)]) ** 4 - 1) * 100)] for k, v in sorted(m.items()) if ym_add(k, -3) in m]


def diff1(m, scale=1):
    return [[k, r2((v - m[ym_add(k, -1)]) * scale, 1)] for k, v in sorted(m.items()) if ym_add(k, -1) in m]


def avg_n(s, n, nd=1):
    """[[기간, 값]] → n개 이동 평균(앞 n−1개는 뺌) · 사이에 빠진 기간이 있어도 '연속한 n개 자료' 기준"""
    out = []
    for i in range(n - 1, len(s)):
        out.append([s[i][0], r2(sum(x[1] for x in s[i - n + 1:i + 1]) / n, nd)])
    return out


def lvl(m, nd=2):
    return [[k, r2(v, nd)] for k, v in sorted(m.items())]


def since(s, start):
    return [x for x in s if x[0] >= start]


def target_steps(F):
    """목표 금리 변경점 [[날짜, 하단, 상단]] — 1982-09-27~2008-12-15 단일 목표(DFEDTAR) · 그 뒤 범위(DFEDTARL·U)"""
    out = []
    for d, v in F.get('DFEDTAR', []):
        if d < '2008-12-16' and (not out or out[-1][2] != v):
            out.append([d, v, v])
    lo = dict(F.get('DFEDTARL', [])); hi = F.get('DFEDTARU', [])
    for d, v in hi:
        if d in lo and (not out or out[-1][1] != lo[d] or out[-1][2] != v):
            out.append([d, lo[d], v])
    return out


def build_ind(F):
    """FRED 원자료 → 지표별 화면 자료 {key: {...}} (받지 못한 원자료가 있는 지표는 빠짐 — 직전 값 유지)"""
    I = {}

    def need(*ks):
        return all(k in F and F[k] for k in ks)
    m = {k: monthly(v) for k, v in F.items()}
    if need('PCEPILFE'):
        I['pcec'] = {'s': since(yoy(m['PCEPILFE']), '1990-01'), 'a3': since(ann3(m['PCEPILFE']), '1990-01')}
    if need('PCEPI'):
        I['pce'] = {'s': since(yoy(m['PCEPI']), '1990-01')}
    if need('CPIAUCSL'):
        I['cpi'] = {'s': since(yoy(m['CPIAUCSL']), '1990-01'), 'a3': since(ann3(m['CPIAUCSL']), '1990-01')}
    if need('CPILFESL'):
        I['cpic'] = {'s': since(yoy(m['CPILFESL']), '1990-01'), 'a3': since(ann3(m['CPILFESL']), '1990-01')}
    if need('UNRATE'):
        I['unrate'] = {'s': lvl(m['UNRATE'], 1)}
    if need('PAYEMS'):
        d1 = diff1(m['PAYEMS'])
        I['nfp'] = {'s': since(d1, '1990-01'), 'a3': since(avg_n(d1, 3, 1), '1990-01')}
    if need('CES0500000003'):
        I['ahe'] = {'s': yoy(m['CES0500000003'])}
    if need('JTSJOL'):
        I['jolts'] = {'s': lvl(m['JTSJOL'], 0)}
        if need('UNEMPLOY'):
            I['jolts']['vu'] = [[k, r2(v / m['UNEMPLOY'][k], 2)] for k, v in sorted(m['JTSJOL'].items()) if m['UNEMPLOY'].get(k)]
    if need('ICSA'):
        w = [[d, r2(v / 1000, 1)] for d, v in F['ICSA']]          # 천 명
        I['claims'] = {'s': w, 'a4': avg_n(w, 4, 1)}
    if need('A191RL1Q225SBEA'):
        I['gdp'] = {'s': [[d[:7], r2(v, 1)] for d, v in F['A191RL1Q225SBEA']]}
    if need('MICH'):
        I['mich'] = {'s': lvl(m['MICH'], 1)}
    if need('T5YIEM'):
        I['bei5'] = {'s': lvl(m['T5YIEM'], 2)}
        if need('T5YIE'):
            I['bei5']['now'] = list(F['T5YIE'][-1])
    if need('GS2'):
        I['dgs2'] = {'s': lvl(m['GS2'], 2)}
        if need('DGS2'):
            I['dgs2']['now'] = list(F['DGS2'][-1])
    if need('FEDFUNDS'):
        I['effr'] = {'s': lvl(m['FEDFUNDS'], 2)}
    if need('SAHMREALTIME'):
        I['sahm'] = {'s': lvl(m['SAHMREALTIME'], 2)}
    return I


# ─────────────────────────── 2. 뉴욕연은 실효금리 ───────────────────────────
def nyfed_effr():
    j = json.loads(get('https://markets.newyorkfed.org/api/rates/unsecured/effr/last/1.json', timeout=40))
    r = j['refRates'][0]
    return {'d': r['effectiveDate'], 'v': float(r['percentRate']), 'lo': float(r['targetRateFrom']), 'hi': float(r['targetRateTo'])}


# ─────────────────────────── 3. FOMC 일정 · SEP · 점도표 ───────────────────────────
def parse_calendar(s):
    """fomccalendars.htm → ([{d: 결정 발표일(회의 마지막 날), sep: 0|1, note}], [SEP 페이지 이름 …])"""
    meets = []
    for m in re.finditer(r'(\d{4}) FOMC Meetings(.*?)(?=\d{4} FOMC Meetings|$)', s, re.S):
        y, body = int(m.group(1)), m.group(2)
        rows = re.split(r'<div class="(?:fomc-meeting--shaded )?row fomc-meeting"', body)[1:]
        for r in rows:
            mo = re.search(r'fomc-meeting__month[^>]*>(.*?)</div>', r, re.S)
            dd = re.search(r'fomc-meeting__date[^>]*>(.*?)</div>', r, re.S)
            if not mo or not dd:
                continue
            mo_t, dd_t, rest = strip(mo.group(1)), strip(dd.group(1)), strip(r)
            low = dd_t.lower()
            if 'notation' in low or 'cancel' in low:
                continue
            mons = [MON.get(x.strip()) or MON3.get(x.strip()[:3]) for x in mo_t.split('/')]
            days = re.findall(r'\d+', dd_t)
            if not days or not mons[-1]:
                continue
            note = 'Monetary Policy Strategy Meeting' if 'Strategy Meeting' in rest and 'Statement' not in rest else ''
            unsch = 'unscheduled' in low
            meets.append({'d': datetime.date(y, mons[-1], int(days[-1])).isoformat(), 'sep': 1 if '*' in dd_t else 0,
                          'note': ('임시 회의' if unsch else '') or ('통화정책 전략 회의' if note else '')})
    seen, out = set(), []
    for x in sorted(meets, key=lambda x: x['d']):
        if x['d'] not in seen:
            seen.add(x['d']); out.append(x)
    seps = sorted(set(re.findall(r'fomcprojtabl(\d{8})\.htm', s)))
    return out, seps


def _num(t):
    t = t.replace('−', '-').replace('–', '-').strip()
    return float(t) if re.match(r'^-?\d+(\.\d+)?$', t) else None


def _rng(t):
    t = t.replace('−', '-').replace('–', '-').replace(' ', '')
    m = re.match(r'^(-?\d+(?:\.\d+)?)(?:-(-?\d+(?:\.\d+)?))?$', t)
    if not m:
        return None
    a = float(m.group(1)); b = float(m.group(2)) if m.group(2) else a
    return [a, b]


def _rows(tb):
    out = []
    for tr in re.findall(r'<tr.*?</tr>', tb, re.S):
        out.append([strip(c) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', tr, re.S)])
    return out


SEP_VARS = [('Change in real GDP', 'gdp'), ('Unemployment rate', 'unrate'), ('PCE inflation', 'pce'), ('Core PCE inflation', 'pcec'), ('Federal funds rate', 'ff')]


def parse_sep(s, date):
    """fomcprojtabl*.htm → {d, cols:[해…,'LR'], v:{변수:{md,ct,rg,pmd}}, dots:{lv:[…], n:[[해마다 사람 수]…]}}"""
    tabs = re.findall(r'<table.*?</table>', s, re.S)
    if not tabs:
        raise ValueError('SEP 표 없음')
    rows = _rows(tabs[0])
    hdr = next((r for r in rows if r and re.match(r'^\d{4}$', r[0])), None)
    if not hdr:
        raise ValueError('SEP 표 1 머리(해) 없음')
    n = len(hdr) // 3
    if n < 2 or hdr[0] != hdr[n] or hdr[n] != hdr[2 * n]:
        raise ValueError('SEP 표 1 머리 모양이 다름: %s' % hdr)
    cols = ['LR' if c.lower().startswith('longer') else c for c in hdr[:n]]
    V, cur = {}, None
    for r in rows:
        if not r:
            continue
        name = re.sub(r'\d+$', '', r[0]).strip()
        key = next((k for t, k in SEP_VARS if name.lower() == t.lower()), None)
        if key and len(r) >= 1 + 3 * n:
            vals = r[1:1 + 3 * n]
            V[key] = {'md': [_num(x) for x in vals[:n]], 'ct': [_rng(x) for x in vals[n:2 * n]], 'rg': [_rng(x) for x in vals[2 * n:3 * n]]}
            cur = key
        elif cur and r[0].lower().endswith('projection') and len(r) >= 1 + n:
            V[cur]['pmd'] = [_num(x) for x in r[1:1 + n]]
            V[cur]['pwhen'] = r[0].split()[0]       # 'June' 등 — 지난 전망 달
            cur = None
    if 'ff' not in V or 'pcec' not in V or 'unrate' not in V:
        raise ValueError('SEP 표 1 변수 부족: %s' % list(V))
    dots = None
    for tb in tabs[1:]:
        rr = _rows(tb)
        if rr and rr[0] and rr[0][0].lower().startswith('midpoint of target range'):
            dc = ['LR' if c.lower().startswith('longer') else c for c in rr[0][1:]]
            lv, cnt = [], []
            for r in rr[1:]:
                v = _num(r[0]) if r else None
                if v is None:
                    continue
                lv.append(v); cnt.append([int(x) if re.match(r'^\d+$', x) else 0 for x in (r[1:] + [''] * len(dc))[:len(dc)]])
            dots = {'cols': dc, 'lv': lv, 'n': cnt}
            break
    if not dots:
        raise ValueError('점도표 표 없음')
    tot = [sum(c[i] for c in dots['n']) for i in range(len(dots['cols']))]
    if not tot or max(tot) < 10:
        raise ValueError('점도표 사람 수 이상: %s' % tot)
    return {'d': date, 'cols': cols, 'v': V, 'dots': dots}


def sep_hist(seps, old):
    """지난 SEP 중앙값 목록 — 이미 있는 것은 그대로 · 새 것만 받음 → [{d, cols, ff, pcec, pce, unrate, gdp (중앙값)}]"""
    have = {h['d']: h for h in (old or [])}
    out, latest = [], None
    dt = lambda c: '%s-%s-%s' % (c[:4], c[4:6], c[6:])
    last_d = dt(seps[-1]) if seps else None
    for code in seps:
        d = dt(code)
        if d in have and d != last_d:             # 지난 SEP 는 바뀌지 않음 — 처음 한 번만 받음 (최신 것은 점도표까지 매번 다시 읽음)
            out.append(have[d]); continue
        try:
            p = parse_sep(get(FED + '/monetarypolicy/fomcprojtabl%s.htm' % code, timeout=60), d)
        except Exception as e:
            ERRS.append('SEP %s %s' % (d, str(e)[:120])); log('  ! SEP', d, e)
            if d in have:
                out.append(have[d])
            continue
        h = {'d': d, 'cols': p['cols']}
        for k in ('ff', 'pcec', 'pce', 'unrate', 'gdp'):
            if k in p['v']:
                h[k] = p['v'][k]['md']
        out.append(h)
        latest = p
    return out, latest


# ─────────────────────────── 4. 연방기금 선물(시장 예상) ───────────────────────────
def fut_months(now_ny, n=13):
    y, m = now_ny.year, now_ny.month
    out = []
    for i in range(n):
        mm = (m - 1 + i) % 12 + 1; yy = y + (m - 1 + i) // 12
        out.append(('%04d-%02d' % (yy, mm), 'ZQ%s%02d.CBT' % (FUT_CODE[mm - 1], yy % 100)))
    return out


def yahoo_price(sym):
    last = None
    for host in ('query1', 'query2'):
        try:
            j = json.loads(get('https://%s.finance.yahoo.com/v8/finance/chart/%s?range=5d&interval=1d' % (host, sym), timeout=30, tries=2))
            mt = j['chart']['result'][0]['meta']
            p = mt.get('regularMarketPrice')
            if p and 90 < p <= 100.5:
                return {'p': round(p, 4), 't': int(mt.get('regularMarketTime') or 0), 'pc': round(mt.get('chartPreviousClose') or mt.get('previousClose') or 0, 4) or None}
            last = 'price %r' % p
        except Exception as e:
            last = e
    raise RuntimeError('%s %s' % (sym, last))


def futures(now_ny):
    rows = []
    with cf.ThreadPoolExecutor(4) as ex:
        res = {ym: ex.submit(yahoo_price, s) for ym, s in fut_months(now_ny)}
    for ym, s in fut_months(now_ny):
        try:
            q = res[ym].result(); rows.append([ym, s, q['p'], q['t'], q['pc']])
        except Exception as e:
            log('  ! 선물', e)
            if len(rows) < 2:          # 앞 달 2개가 없으면 계산이 안 됨 → 실패
                raise
            break                      # 뒤 달이 없으면 거기까지만
    return {'t': int(time.time()), 'rows': rows}


# ─────────────────────────── 5. 나우캐스트 ───────────────────────────
CLEV_NM = {'CPI Inflation': 'cpi', 'Core CPI Inflation': 'cpic', 'PCE Inflation': 'pce', 'Core PCE Inflation': 'pcec'}


def parse_clev(j, keep=3):
    """클리블랜드 연은 nowcast_*.json → [{p: 대상 기간, at: 계산일, v:{cpi,cpic,pce,pcec}, act:{…발표된 실제}}] (최근 keep개)"""
    out = []
    for e in j[-keep:]:
        ch = e.get('chart', {})
        per = ch.get('subcaption', '')
        at = (ch.get('_comment') or '')[:10]
        v, act = {}, {}
        for s in e.get('dataset', []):
            nm = s.get('seriesname', '')
            vals = [x.get('value') for x in s.get('data', []) if x.get('value') not in (None, '')]
            if not vals:
                continue
            if nm.startswith('Actual '):
                k = CLEV_NM.get(nm[7:])
                if k: act[k] = round(float(vals[-1]), 3)
            elif nm in CLEV_NM:
                v[CLEV_NM[nm]] = round(float(vals[-1]), 3)
        if per and (v or act):
            out.append({'p': per.replace(':', '-'), 'at': at, 'v': v, 'act': act})
    return out


def nowcasts():
    y = parse_clev(json.loads(get(CLEV + 'nowcast_year.json', timeout=90)))
    m = parse_clev(json.loads(get(CLEV + 'nowcast_month.json', timeout=90)))
    if not y:
        raise ValueError('클리블랜드 나우캐스트 비어 있음')
    return {'yoy': y, 'mom': m}


def parse_gdpnow(s):
    t = re.sub(r'\s+', ' ', html.unescape(s))          # 그림 설명(alt)에도 있어 태그를 지우지 않고 찾음
    m = re.search(r'On ([A-Z][a-z]+) (\d{1,2}), the GDPNow model estimate for real GDP growth(?: \([^)]*\))? in the (first|second|third|fourth) quarter of (\d{4}) is (-?\d+(?:\.\d+)?) percent', t)
    if not m:
        raise ValueError('GDPNow 문장을 찾지 못함')
    q = {'first': 1, 'second': 2, 'third': 3, 'fourth': 4}[m.group(3)]
    y = int(m.group(4)); mo = MON[m.group(1)]
    yy = y if mo >= 3 * q - 2 else y + 1          # 1월에 '지난해 4분기' 추정 → 날짜 해는 다음 해
    return {'d': datetime.date(yy, mo, int(m.group(2))).isoformat(), 'q': '%dQ%d' % (y, q), 'v': float(m.group(5))}


# ─────────────────────────── 6. 발표 일정 ───────────────────────────
def parse_bls(s):
    """BLS 발표 일정 페이지 → [[기준 달 YYYY-MM, 발표일]]"""
    out = []
    for r in _rows(''.join(re.findall(r'<table.*?</table>', s, re.S))):
        if len(r) >= 2:
            a = re.match(r'([A-Z][a-z]+) (\d{4})$', r[0]); b = re.match(r'([A-Z][a-z]{2,3})\.? (\d{1,2}), (\d{4})$', r[1])
            if a and b and a.group(1) in MON and b.group(1)[:3] in MON3:
                out.append(['%s-%02d' % (a.group(2), MON[a.group(1)]), '%s-%02d-%02d' % (b.group(3), MON3[b.group(1)[:3]], int(b.group(2)))])
    return out


def parse_bea(s):
    """BEA 발표 일정 → [[발표일, 'pce'|'gdp', 제목]] (페이지의 'Year 2026' 머리로 해를 정함)"""
    out, year = [], None
    for tr in re.findall(r'<tr.*?</tr>', s, re.S):
        t = strip(tr)
        y = re.match(r'Year (\d{4})', t)
        if y:
            year = int(y.group(1)); continue
        m = re.match(r'([A-Z][a-z]+) (\d{1,2}) \d{1,2}:\d{2} [AP]M (?:N ews|News)? ?(.*)$', t)
        if not (m and year and m.group(1) in MON):
            continue
        title = m.group(3).strip()
        k = 'pce' if title.startswith('Personal Income and Outlays') else 'gdp' if title.startswith('GDP') else None
        if k:
            out.append(['%04d-%02d-%02d' % (year, MON[m.group(1)], int(m.group(2))), k, title])
    return out


def bea_ref(k, title):
    """'Personal Income and Outlays, November 2026' → '2026-11' · 'GDP (Third Estimate), …, 3rd Quarter 2026' → '2026Q3 3' (추정 차수 1·2·3)"""
    if k == 'pce':
        m = re.search(r'([A-Z][a-z]+) (\d{4})\s*$', title)
        return '%s-%02d' % (m.group(2), MON[m.group(1)]) if m and m.group(1) in MON else ''
    q = re.search(r'(\d)(?:st|nd|rd|th) Quarter(?: and Year)? (\d{4})', title)
    e = re.search(r'\((Advance|Second|Third)', title)
    return ('%sQ%s' % (q.group(2), q.group(1)) if q else '') + (' %d' % {'Advance': 1, 'Second': 2, 'Third': 3}[e.group(1)] if e else '')


def us_holidays(y):
    """연방 공휴일(관찰일 포함) — 실업수당 청구 발표 요일 판단용"""
    def nth(mo, wd, k):          # k번째 요일(wd 0=월) · k=-1 마지막
        if k > 0:
            d = datetime.date(y, mo, 1); d += datetime.timedelta((wd - d.weekday()) % 7); return d + datetime.timedelta(7 * (k - 1))
        d = datetime.date(y, mo + 1, 1) - datetime.timedelta(1) if mo < 12 else datetime.date(y, 12, 31)
        return d - datetime.timedelta((d.weekday() - wd) % 7)

    def obs(d):
        return d - datetime.timedelta(1) if d.weekday() == 5 else d + datetime.timedelta(1) if d.weekday() == 6 else d
    fixed = [obs(datetime.date(y, 1, 1)), obs(datetime.date(y, 6, 19)), obs(datetime.date(y, 7, 4)), obs(datetime.date(y, 11, 11)), obs(datetime.date(y, 12, 25))]
    return set(fixed + [nth(1, 0, 3), nth(2, 0, 3), nth(5, 0, -1), nth(9, 0, 1), nth(10, 0, 2), nth(11, 3, 4)])


def claims_dates(today, n=6):
    out, d = [], today
    while len(out) < n:
        if d.weekday() == 3:
            out.append((d - datetime.timedelta(1) if d in us_holidays(d.year) else d).isoformat())
        d += datetime.timedelta(1)
    return out


def calendar(today):
    cal, t0 = [], today.isoformat()
    for k, page in (('cpi', 'cpi'), ('jobs', 'empsit'), ('jolts', 'jolts')):
        try:
            rows = parse_bls(get('https://www.bls.gov/schedule/news_release/%s.htm' % page, ua=UA_BOT, timeout=40))
            if not rows:
                raise ValueError('일정 표 없음')
            cal += [{'k': k, 'd': d, 'ref': ref} for ref, d in rows if d >= t0][:4]
        except Exception as e:
            ERRS.append('BLS 일정 %s %s' % (k, str(e)[:120])); log('  ! BLS', k, e)
    try:
        for d, k, title in parse_bea(get('https://www.bea.gov/news/schedule', timeout=40)):
            if d >= t0:
                cal.append({'k': k, 'd': d, 'ref': bea_ref(k, title)})
    except Exception as e:
        ERRS.append('BEA 일정 %s' % str(e)[:120]); log('  ! BEA', e)
    cal += [{'k': 'claims', 'd': d, 'ref': ''} for d in claims_dates(today)]
    return sorted(cal, key=lambda x: (x['d'], x['k']))


# ─────────────────────────── 7. 모으기 ───────────────────────────
def stable_sig(d):
    x = {k: v for k, v in d.items() if k not in ('updated', 'today', 'fut', 'errs')}
    return hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def main():
    now = datetime.datetime.now(datetime.timezone.utc)
    today = now.astimezone(KST).date()
    try:
        old = json.load(open(OUT, encoding='utf-8'))
    except Exception:
        old = {}
    d = {'v': 1, 'updated': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'today': today.isoformat()}

    def step(name, fn, keep):
        t = time.time()
        try:
            v = fn(); log('✓ %s (%.1f초)' % (name, time.time() - t)); return v
        except Exception as e:
            ERRS.append('%s: %s' % (name, str(e)[:200])); log('✗ %s — %s · 직전 값 유지' % (name, e)); return keep

    F = {} if os.environ.get('FEDIND_NO_FRED') else step('FRED 경제 지표', lambda: fetch_fred(fred_ids(today)), {})   # 로컬 작업 공간은 FRED 가 막혀 있어 건너뛰는 용도
    ind = build_ind(F)
    oi = old.get('ind', {})
    for k in set(oi) - set(ind):
        ind[k] = oi[k]; log('  · %s: 이번에 받지 못해 직전 값' % k)
    if 'GDPNOW' in F:
        ind.setdefault('gdp', {})['nowh'] = [[dd[:7], r2(v, 1)] for dd, v in F['GDPNOW']]
    elif oi.get('gdp', {}).get('nowh'):
        ind.setdefault('gdp', {})['nowh'] = oi['gdp']['nowh']
    d['ind'] = ind
    tg = target_steps(F) if ('DFEDTARU' in F and 'DFEDTAR' in F) else old.get('tgt', [])
    d['tgt'] = tg
    d['effr'] = step('뉴욕연은 실효금리', nyfed_effr, old.get('effr'))
    if d['effr'] and d['tgt']:                          # 결정 다음 날 FRED 보다 먼저 새 범위가 들어오면 변경점 더함
        e = d['effr']
        if (e['lo'], e['hi']) != (d['tgt'][-1][1], d['tgt'][-1][2]) and e['d'] > d['tgt'][-1][0]:
            d['tgt'] = d['tgt'] + [[e['d'], e['lo'], e['hi']]]
    cal_s = step('FOMC 일정', lambda: get(FED + '/monetarypolicy/fomccalendars.htm', timeout=60), None)
    meets, seps = (parse_calendar(cal_s) if cal_s else (old.get('meet', []), []))
    d['meet'] = [x for x in meets if x['d'] >= '2021-01-01'] or old.get('meet', [])
    if seps:
        hist, latest = step('SEP·점도표', lambda: sep_hist(seps, old.get('seph')), (old.get('seph', []), None))
        d['seph'] = hist or old.get('seph', [])
        d['sep'] = latest if latest else old.get('sep')
        if d.get('sep') and d['seph'] and d['sep']['d'] != d['seph'][-1]['d']:
            ERRS.append('최신 SEP 를 읽지 못해 직전 SEP 를 씀')
    else:
        d['seph'], d['sep'] = old.get('seph', []), old.get('sep')
    d['now'] = step('클리블랜드 연은 물가 나우캐스트', nowcasts, old.get('now'))
    gn = step('애틀랜타 연은 GDPNow', lambda: parse_gdpnow(get('https://www.atlantafed.org/cqer/research/gdpnow', timeout=60)), None)
    if not gn and F.get('GDPNOW'):
        dd, v = F['GDPNOW'][-1]; gn = {'d': None, 'q': '%sQ%d' % (dd[:4], (int(dd[5:7]) - 1) // 3 + 1), 'v': r2(v, 1)}
    d['gdpnow'] = gn or old.get('gdpnow')
    d['cal'] = step('발표 일정', lambda: calendar(today), old.get('cal', []))
    now_ny = now.astimezone(NYT)
    d['fut'] = step('연방기금 선물', lambda: futures(now_ny), old.get('fut'))
    d['errs'] = ERRS
    d['src'] = ('FRED(세인트루이스 연은) · 미국 노동통계국(BLS) · 미국 경제분석국(BEA) · 연준 FOMC 경제 전망(SEP)·일정 · 뉴욕연은 · '
                'CBOT 연방기금 선물(야후 파이낸스) · 클리블랜드 연은 물가 나우캐스트 · 애틀랜타 연은 GDPNow')
    # 선물만 바뀌었으면(장중) FUT_KEEP_H 시간 안에는 그대로 둠 — 커밋이 매시간 생기지 않게 (화면은 실시간 시세를 따로 받음)
    if old and stable_sig(old) == stable_sig(d) and old.get('fut') and d.get('fut') and time.time() - old['fut'].get('t', 0) < FUT_KEEP_H * 3600:
        log('바뀐 것 없음(선물 시세만 — %d시간 안) — 파일 그대로' % FUT_KEEP_H)
        return 0
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    log('저장 %s (%.0fKB) · 지표 %d개 · 오류 %d개' % (os.path.relpath(OUT, ROOT), os.path.getsize(OUT) / 1024, len(ind), len(ERRS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
