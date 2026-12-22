#!/usr/bin/env python3
"""
[FEDIND] 연준 금리 결정 지표 → data/fedind.json (화면 /fed-indicators/ · GitHub Actions '연준 금리 결정 지표 갱신' · 표준 라이브러리만)

연준(FOMC)이 금리를 정할 때 가장 크게 보는 지표의 과거·현재·예상치를 한 파일로 모읍니다.
받지 못한 부분은 직전 data/fedind.json 값을 그대로 둡니다(한 곳이 잠시 막혀도 화면이 깨지지 않게 · errs 에 기록).

자료 (모두 공식 기관·공개 자료 · 인증 키 없음)
  · 경제 지표(과거·현재)
      - 물가 CPI·근원 CPI, 실업률, 비농업 일자리, 평균 시간당 임금, 구인 건수(JOLTS)·실업자 수 ... 미국 노동통계국(BLS) API v1
        (CPI 전년 대비는 BLS 발표·언론 숫자처럼 계절조정 전 지수 · 3개월 연율은 계절조정 지수)
      - PCE·근원 PCE 물가지수, 실질 GDP 성장률 ... 미국 경제분석국(BEA) NIPA 원본 파일(바뀐 날만 받음)
      - 신규 실업수당 청구(계절조정·4주 평균) ... 미국 노동부(DOL) 주간 청구 자료 (막히면 같은 자료를 싣는 FRED ICSA·IC4WSA)
      - 2년 국채 금리 · 5년 기대 인플레이션(5년 명목 − 5년 물가연동국채 실질 금리 = BEI) ... 미국 재무부 일별 금리
      - 1년 기대 인플레이션 ... 미시간대 소비자 조사
      - 삼의 법칙 경기침체 지표 ... 위 실업률로 계산
      - 기준금리 목표(범위) 역사 ... data/rates.json(전세계 금리 화면 — 연준 성명서·뉴욕연은) · 최신 범위는 뉴욕연은 API 로 바로
      (FRED 는 GitHub Actions 에서 모든 요청이 시간 초과(2026-12)라 쓰지 않음)
  · 기준금리 최신값 ......... 뉴욕연은 EFFR API (실효금리 · 목표 범위)
  · 앞으로 예상치
      - FOMC 경제 전망(SEP) · 점도표 ... 연준 'FOMC Projections materials'(fomcprojtabl*.htm) — 중앙값·중심 경향·범위·지난 전망 · 점 분포
      - 지난 SEP 중앙값 ................. 같은 페이지(연준 일정 페이지에 있는 전부) — 처음 한 번 받아 두고 새 것만 더 받음
      - 시장 예상 금리 경로 ............. CBOT 30일 연방기금 선물(야후 파이낸스 ZQ 월물 13개 — 화면은 Worker /q 로 실시간으로 다시 받음)
      - 물가 나우캐스트 ................. 클리블랜드 연은 Inflation Nowcasting(CPI·근원 CPI·PCE·근원 PCE 전년 대비 · 전월 대비)
      - GDP 나우캐스트 .................. 애틀랜타 연은 GDPNow(최신 추정)
  · 일정
      - FOMC 회의 ....................... 연준 FOMC 일정(fomccalendars — 점도표 회의 * 표시)
      - 발표 일정 ....................... BLS(CPI·고용보고서·JOLTS) · BEA(PCE·GDP) 공식 일정 · 실업수당 청구는 매주 목요일(목요일이 연방 공휴일이면 수요일)

규칙
  · 파생 값은 여기서 계산해 화면은 그리기만: 전년 대비(%) · 3개월 연율(%) · 전월 대비 증감(천 명) · 3개월 평균 · 4주 평균 · 구인/실업자 비율
  · 달 사이에 빠진 달(예: 2025-10 정부 업무 정지로 CPI 미발표)은 메우지 않음 — 그 달·그 달을 기준으로 하는 전년 대비는 비움
  · 선물만 바뀐 경우(장중) 6시간에 한 번만 파일을 다시 씀 — 화면은 실시간 시세를 따로 받으므로 커밋이 너무 잦지 않게
  · BLS API v1 은 하루 25번 제한 → CPI·고용·JOLTS 발표 시각이 지났는데 받아 둔 자료에 그 달이 없을 때(발표 뒤 첫 실행 = 1시간 안)와 20시간마다만 부름
"""
import csv, datetime, hashlib, html, io, json, os, re, sys, time, urllib.request
import concurrent.futures as cf
from zoneinfo import ZoneInfo

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'data', 'fedind.json')
KST, NYT = ZoneInfo('Asia/Seoul'), ZoneInfo('America/New_York')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'
UA_BOT = 'research-bot admin@example.com'   # BLS 는 브라우저 이름이면 403 — 일반 연락 문자열(사용자 메일 아님)
RAW = os.path.join(ROOT, 'data', 'fedind_raw.json')   # 원본 자료 보관(지난 해·이미 받은 자료 — 화면은 안 씀)
RATES = os.path.join(ROOT, 'data', 'rates.json')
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


# ─────────────────────────── 1. 경제 지표 (공식 원본) ───────────────────────────
#  FRED 는 GitHub Actions 에서 모든 요청이 시간 초과(2026-12 확인) → 각 지표를 만든 기관의 원본에서 바로 받음
#  지난 자료(바뀌지 않는 해)는 data/fedind_raw.json 에 두고 최근 구간만 다시 받음 (개정·벤치마크 수정 반영)
BLS_API = 'https://api.bls.gov/publicAPI/v1/timeseries/data/'
BLS_IDS = {'CUUR0000SA0': 'CPI(계절조정 전)', 'CUSR0000SA0': 'CPI(계절조정)', 'CUUR0000SA0L1E': '근원 CPI(계절조정 전)', 'CUSR0000SA0L1E': '근원 CPI(계절조정)',
           'LNS14000000': '실업률', 'CES0000000001': '비농업 일자리(천 명)', 'CES0500000003': '평균 시간당 임금', 'JTS000000000000000JOL': '구인 건수(천 건)', 'LNS13000000': '실업자 수(천 명)'}
BEA_M = 'https://apps.bea.gov/national/Release/TXT/NipaDataM.txt'   # 월별 NIPA 전체(약 37MB · 바뀐 날만 받음 — If-Modified-Since)
BEA_Q = 'https://apps.bea.gov/national/Release/TXT/NipaDataQ.txt'   # 분기별 NIPA 전체
BEA_CODES_M = ('DPCERG', 'DPCCRG')                                    # PCE 물가지수 · 근원(식료품·에너지 뺀) PCE 물가지수
BEA_CODES_Q = ('A191RL',)                                             # 실질 GDP 전분기 대비 연율 %
DOL = 'https://oui.doleta.gov/unemploy/wkclaims/report.asp'
UST = 'https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/%d/all?type=%s&field_tdr_date_value=%d&page&_format=csv'
UMICH = 'https://www.sca.isr.umich.edu/files/tbmpx1px5.csv'


def post(url, data, ctype, ua=UA, timeout=60, tries=3):
    err = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={'User-Agent': ua, 'Content-Type': ctype, 'Accept': '*/*'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as e:
            err = e; time.sleep(2 + 3 * i)
    raise RuntimeError('%s — %s' % (url, err))


def parse_bls(j):
    """BLS API v1 응답 → {계열: {YYYY-MM: 값}} (발표 안 된 달 '-' 은 뺌 — 예: 2025-10 정부 업무 정지)"""
    if j.get('status') != 'REQUEST_SUCCEEDED':
        raise ValueError('BLS 응답 %s %s' % (j.get('status'), j.get('message')))
    out = {}
    for s in j['Results']['series']:
        m = {}
        for x in s.get('data', []):
            if re.match(r'^M(0[1-9]|1[0-2])$', x.get('period', '')) and re.match(r'^-?\d+(\.\d+)?$', str(x.get('value', '')).strip()):
                m['%s-%s' % (x['year'], x['period'][1:])] = float(x['value'])
        out[s['seriesID']] = m
    return out


def bls_fetch(y0, y1):
    body = json.dumps({'seriesid': list(BLS_IDS), 'startyear': str(y0), 'endyear': str(y1)}).encode()
    return parse_bls(json.loads(post(BLS_API, body, 'application/json', ua=UA_BOT, timeout=60)))


def bls_update(raw, year, full=False):
    """처음(또는 계열이 빠졌으면) 1987년부터 10년씩 4번 · 그 뒤로는 최근 10년 한 번(벤치마크 개정까지 덮어씀) — v1 은 하루 25번·10년·25계열 제한"""
    have = raw.setdefault('bls', {})
    n = 4 if full or any(not have.get(k) for k in BLS_IDS) else 1          # 4번 = 최근 40년(1987년 무렵부터 — 1990년 전년 대비·3개월 연율에 충분)
    for y0, y1 in [(year - 9 - 10 * i, year - 10 * i) for i in range(n)][::-1]:   # 오래된 구간부터 → 최근 구간이 마지막에 덮어씀
        got = bls_fetch(y0, y1)
        for k in BLS_IDS:
            if not got.get(k) and y1 == year:          # 지난 구간은 비어도 됨(평균 시간당 임금 2006~ · JOLTS 2000-12~)
                raise ValueError('BLS %s %d~%d 비어 있음' % (k, y0, y1))
            have.setdefault(k, {}).update(got.get(k, {}))
    raw['bls_at'] = int(time.time())


BLS_REL = {'cpi': ('CUUR0000SA0', 8, 30), 'jobs': ('LNS14000000', 8, 30), 'jolts': ('JTS000000000000000JOL', 10, 0)}   # 발표 종류 → 확인할 계열 · 발표 시각(미국 동부)


def bls_due(raw, cal, now):
    """('cpi' 같은 이름 | '', 마지막으로 받은 뒤 초) — 이미 발표 시각이 지났는데(3분 여유) 받아 둔 자료에 그 기준 달이 아직 없으면 그 발표 이름"""
    have = raw.get('bls', {})
    for c in cal:
        k = BLS_REL.get(c['k'])
        if not k or not re.match(r'^\d{4}-\d{2}$', c.get('ref', '')):
            continue
        y, m, dd = map(int, c['d'].split('-'))
        t = datetime.datetime(y, m, dd, k[1], k[2], tzinfo=NYT) + datetime.timedelta(minutes=3)
        if t <= now <= t + datetime.timedelta(days=3) and c['ref'] not in have.get(k[0], {}):
            return c['k'], time.time() - raw.get('bls_at', 0)
    return '', time.time() - raw.get('bls_at', 0)


def parse_bea_line(line, codes):
    """'DPCERG,1959M01,"16.153"' → (코드, 기간 YYYY-MM | YYYYQn, 값) · 다른 코드면 None"""
    if not line.startswith(codes):
        return None
    r = next(csv.reader([line]))
    if len(r) < 3 or r[0] not in codes:
        return None
    per = r[1]
    m = re.match(r'^(\d{4})M(\d{2})$', per)
    per = '%s-%s' % m.groups() if m else per if re.match(r'^\d{4}Q[1-4]$', per) else None
    try:
        v = float(r[2].replace(',', ''))
    except ValueError:
        return None
    return (r[0], per, v) if per else None


def bea_file(url, codes, lm):
    """NIPA 원본 파일에서 필요한 코드만 → ({코드: {기간: 값}}, Last-Modified) · 바뀐 것이 없으면(304) None"""
    h = {'User-Agent': UA, 'Accept': '*/*'}
    if lm:
        h['If-Modified-Since'] = lm
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120) as r:
                out = {c: {} for c in codes}
                for b in r:
                    x = parse_bea_line(b.decode('utf-8', 'replace').strip(), codes)
                    if x:
                        out[x[0]][x[1]] = x[2]
                if any(len(v) < 100 for v in out.values()):
                    raise ValueError('BEA %s 자료가 너무 적음 %s' % (url.rsplit('/', 1)[1], {k: len(v) for k, v in out.items()}))
                return out, r.headers.get('Last-Modified')
        except urllib.error.HTTPError as e:
            if e.code == 304:
                return None
            err = e
        except Exception as e:
            err = e
        time.sleep(3 + 3 * i)
    raise RuntimeError('%s — %s' % (url, err))


def parse_dol(x):
    """노동부 주간 실업수당 청구(전국 XML) → {주 끝 날짜: [계절조정 청구(천 건), 4주 평균(천 건)]} (아직 없는 주는 뺌)"""
    out = {}
    for w in re.findall(r'<week>(.*?)</week>', x, re.S):
        d = re.search(r'<weekEnded>(\d{2})/(\d{2})/(\d{4})</weekEnded>', w)
        ic = re.search(r'<InitialClaims>(.*?)</InitialClaims>', w, re.S)
        if not d or not ic:
            continue
        sa = re.search(r'<SA>([\d,]+)</SA>', ic.group(1)); s4 = re.search(r'<SA4WK>([\d,.]+)</SA4WK>', ic.group(1))
        if sa:
            out['%s-%s-%s' % (d.group(3), d.group(1), d.group(2))] = [round(float(sa.group(1).replace(',', '')) / 1000, 1),
                                                                       round(float(s4.group(1).replace(',', '')) / 1000, 2) if s4 else None]
    return out


FRED_CSV = 'https://fred.stlouisfed.org/graph/fredgraph.csv?id=ICSA,IC4WSA&cosd=%s'
UA_FRED = 'd-capitalism-data/1.0 (+https://d-capitalism.com/)'      # FRED 는 브라우저 흉내 이름이면 답하지 않고, 누구인지 밝히면 줌(투자전략 시뮬레이터 NFCI 와 같은 이름)


def parse_fred_claims(text):
    """FRED CSV(observation_date,ICSA,IC4WSA — 명) → {날: [천 명, 4주 평균 천 명]}"""
    out = {}
    for r in csv.reader(io.StringIO(text)):
        if len(r) >= 3 and re.match(r'^\d{4}-\d{2}-\d{2}$', r[0]) and re.match(r'^\d+(\.\d+)?$', r[1]):
            out[r[0]] = [round(float(r[1]) / 1000, 1), round(float(r[2]) / 1000, 2) if re.match(r'^\d+(\.\d+)?$', r[2]) else None]
    return out


def dol_update(raw, year):
    """노동부 원본 → 막히면(2026-11-26 부터 서버 접속을 403 으로 거절해 11-14 주에서 멈춤) 같은 자료를 싣는 FRED"""
    try:
        return dol_direct(raw, year)
    except Exception as e:
        log('노동부 실패 — FRED(ICSA·IC4WSA)로', str(e)[:120])
    have = raw.setdefault('dol', {})
    got = parse_fred_claims(get(FRED_CSV % ('%d-01-01' % (year - 1)), ua=UA_FRED, timeout=60))
    both = [k for k in got if k in have]
    off = [k for k in both if abs(got[k][0] / have[k][0] - 1) > 0.1]       # 계절조정 개정은 몇 % 안
    if len(got) < 40 or (len(have) > 100 and (len(both) < 20 or len(off) > len(both) * 0.1)):
        raise ValueError('FRED 청구 자료 이상 (%d주 · 겹침 %d · 다름 %d)' % (len(got), len(both), len(off)))
    have.update(got)


def dol_direct(raw, year):
    have = raw.setdefault('dol', {})
    y0 = 2000 if len(have) < 1000 else year - 1
    for i in range(3):           # 노동부 서버가 가끔 빈 응답을 줌(2026-12 '데이터베이스 기술 문제' 공지) → 몇 번 다시
        x = post(DOL, ('level=us&final_yr=%d&strtdate=%d&enddate=%d&filetype=xml' % (year + 1, y0, year)).encode(), 'application/x-www-form-urlencoded', timeout=90)
        got = parse_dol(x)
        if len(got) >= 40:
            have.update(got); return
        time.sleep(5 + 5 * i)
    raise ValueError('노동부 청구 자료가 너무 적음 (%d주)' % len(got))


def parse_ust(text, cols):
    """재무부 일별 금리 CSV → {열: {YYYY-MM-DD: 값}} (열 이름 대소문자 무시 — '5 Yr'/'5 YR')"""
    rd = csv.reader(io.StringIO(text))
    hdr = [h.strip().lower() for h in next(rd, [])]
    if not hdr or hdr[0] != 'date':
        raise ValueError('재무부 CSV 머리 이상: %s' % hdr[:3])
    idx = {c: hdr.index(c.lower()) for c in cols if c.lower() in hdr}
    out = {c: {} for c in cols}
    for r in rd:
        m = re.match(r'^(\d{2})/(\d{2})/(\d{4})$', r[0].strip()) if r else None
        if not m:
            continue
        d = '%s-%s-%s' % (m.group(3), m.group(1), m.group(2))
        for c, i in idx.items():
            if i < len(r) and re.match(r'^-?\d+(\.\d+)?$', r[i].strip()):
                out[c][d] = float(r[i])
    return out


def ust_year(y):
    """그해 2년·5년 명목 금리, 5년 실질 금리(TIPS · 2003~) → {'2y':{날:값}, '5y':…, 'r5':…}"""
    nom = parse_ust(get(UST % (y, 'daily_treasury_yield_curve', y), timeout=60), ['2 Yr', '5 Yr'])
    real = parse_ust(get(UST % (y, 'daily_treasury_real_yield_curve', y), timeout=60), ['5 Yr']) if y >= 2003 else {'5 Yr': {}}
    return {'2y': nom['2 Yr'], '5y': nom['5 Yr'], 'r5': real['5 Yr']}


def ust_months(days):
    """일별 → {YYYY-MM: [2년 평균, 5년 기대 인플레이션(5년 명목 − 5년 실질) 평균]}"""
    acc = {}
    for d, v in days['2y'].items():
        acc.setdefault(d[:7], [[], []])[0].append(v)
    for d, v in days['r5'].items():
        if d in days['5y']:
            acc.setdefault(d[:7], [[], []])[1].append(days['5y'][d] - v)
    return {m: [round(sum(a) / len(a), 3) if a else None, round(sum(b) / len(b), 3) if b else None] for m, (a, b) in acc.items()}


def ust_update(raw, today):
    """지난 해는 한 번만(달 평균으로 저장) · 올해(1월에는 지난해도)만 다시"""
    U_ = raw.setdefault('ust', {'m': {}, 'done': []})
    yrs = [y for y in range(1990, today.year + 1) if y not in U_['done'] or y >= today.year - (1 if today.month == 1 else 0)]
    last = raw.get('ust_now') or {}
    for y in yrs:
        days = ust_year(y)
        if not days['2y']:
            if y == today.year:          # 새해 첫 거래일 전 — 올해 파일이 아직 비어 있음
                continue
            raise ValueError('재무부 %d 2년 금리 없음' % y)
        U_['m'].update(ust_months(days))
        if y < today.year and y not in U_['done']:
            U_['done'].append(y)
        d2 = max(days['2y']); bd = [x for x in days['r5'] if x in days['5y']]
        if not last.get('2y') or d2 >= last['2y'][0]:
            last['2y'] = [d2, days['2y'][d2]]
        if bd and (not last.get('bei') or max(bd) >= last['bei'][0]):
            last['bei'] = [max(bd), round(days['5y'][max(bd)] - days['r5'][max(bd)], 2)]
    raw['ust_now'] = last
    U_['done'].sort()


def parse_umich(text):
    """미시간대 소비자 조사 tbmpx1px5.csv → {YYYY-MM: 1년 기대 인플레이션 중앙값}"""
    out = {}
    for r in csv.reader(io.StringIO(text)):
        if len(r) >= 3 and r[0].strip() in MON and re.match(r'^\d{4}$', r[1].strip()) and re.match(r'^-?\d+(\.\d+)?$', r[2].strip()):
            out['%s-%02d' % (r[1].strip(), MON[r[0].strip()])] = float(r[2])
    if len(out) < 300:
        raise ValueError('미시간대 자료가 너무 적음 (%d달)' % len(out))
    return out


def target_from_rates(path):
    """data/rates.json(전세계 금리 · 연준 성명서·뉴욕연은) 미국 변경점 → [[날짜, 하단, 상단]] (1990년부터 · 2008-12-16 부터 범위)"""
    us = next(c for c in json.load(open(path, encoding='utf-8'))['countries'] if c['c'] == 'US')
    s = us['s']
    first = max((x for x in s if x[0] <= '1990-01-01'), key=lambda x: x[0], default=None)
    pts = ([['1990-01-01', first[1]]] if first else []) + [x for x in s if x[0] > '1990-01-01']
    out = []
    for d, v in pts:
        lo = round(v - 0.25, 4) if d >= '2008-12-16' else v
        if not out or out[-1][1] != lo or out[-1][2] != v:
            out.append([d, lo, v])
    return out


def ym_add(m, k):
    y, mo = int(m[:4]), int(m[5:7]) - 1 + k
    return '%04d-%02d' % (y + mo // 12, mo % 12 + 1)


def yoy(m):
    """{YYYY-MM: 지수} → [[YYYY-MM, 전년 대비 %]] (12달 전 값이 없으면 그 달은 뺌)"""
    return [[k, r2((v / m[ym_add(k, -12)] - 1) * 100)] for k, v in sorted(m.items()) if ym_add(k, -12) in m]


def ann3(m):
    """3개월 연율 %: (지수 / 3달 전 지수)^4 − 1"""
    return [[k, r2(((v / m[ym_add(k, -3)]) ** 4 - 1) * 100)] for k, v in sorted(m.items()) if ym_add(k, -3) in m]


def diff1(m, scale=1):
    return [[k, r2((v - m[ym_add(k, -1)]) * scale, 1)] for k, v in sorted(m.items()) if ym_add(k, -1) in m]


def avg_n(s, n, nd=1):
    """[[기간, 값]] → n개 이동 평균(앞 n−1개는 뺌) · '연속한 n개 자료' 기준"""
    return [[s[i][0], r2(sum(x[1] for x in s[i - n + 1:i + 1]) / n, nd)] for i in range(n - 1, len(s))]


def lvl(m, nd=2):
    return [[k, r2(v, nd)] for k, v in sorted(m.items())]


def since(s, start):
    return [x for x in s if x[0] >= start]


def sahm(u):
    """삼의 법칙: 최근 3개월 평균 실업률 − 지난 12개월(이번 달 포함 13개월) 3개월 평균 중 가장 낮은 값 (0.5%p 이상이면 경기침체 신호)
    · 빠진 달(2025-10)은 그 3개월 창의 남은 달로 평균 · 지금 자료 기준(실시간판 SAHMREALTIME 과 개정분만큼 다를 수 있음)"""
    ks = sorted(u)
    a3 = {}
    for k in ks:
        w = [u[x] for x in (ym_add(k, -2), ym_add(k, -1), k) if x in u]
        if len(w) >= 2:
            a3[k] = sum(w) / len(w)
    out = []
    for k in sorted(a3):
        prev = [a3[x] for x in (ym_add(k, -i) for i in range(0, 13)) if x in a3]
        if len(prev) >= 12:
            out.append([k, r2(a3[k] - min(prev))])
    return out


def build_ind(R):
    """원본 자료(raw) → 지표별 화면 자료 {key: {...}} (원자료가 없는 지표는 빠짐 — 직전 값 유지)"""
    I = {}
    B = R.get('bls', {})
    E = R.get('bea', {})

    def has(*ms):
        return all(m and len(m) > 24 for m in ms)
    if has(E.get('DPCCRG')):
        I['pcec'] = {'s': since(yoy(E['DPCCRG']), '1990-01'), 'a3': since(ann3(E['DPCCRG']), '1990-01')}
    if has(E.get('DPCERG')):
        I['pce'] = {'s': since(yoy(E['DPCERG']), '1990-01')}
    # CPI 전년 대비는 BLS 발표(언론 숫자)와 같게 계절조정 안 한 지수(NSA) · 3개월 연율은 계절조정 지수(SA)
    if has(B.get('CUUR0000SA0'), B.get('CUSR0000SA0')):
        I['cpi'] = {'s': since(yoy(B['CUUR0000SA0']), '1990-01'), 'a3': since(ann3(B['CUSR0000SA0']), '1990-01'), 'lm': max(B['CUUR0000SA0'])}
    if has(B.get('CUUR0000SA0L1E'), B.get('CUSR0000SA0L1E')):
        I['cpic'] = {'s': since(yoy(B['CUUR0000SA0L1E']), '1990-01'), 'a3': since(ann3(B['CUSR0000SA0L1E']), '1990-01'), 'lm': max(B['CUUR0000SA0L1E'])}
    # lm = 지수가 있는 마지막 달 — 1년 전 지수가 없어(2025-10 미발표) 전년 대비를 못 낸 달이 있으면 화면이 그 사실을 알림
    if has(B.get('LNS14000000')):
        u = {k: v for k, v in B['LNS14000000'].items() if k >= '1988-01'}
        I['unrate'] = {'s': since(lvl(u, 1), '1990-01')}
        I['sahm'] = {'s': since(sahm(u), '1990-01')}
    if has(B.get('CES0000000001')):
        d1 = diff1(B['CES0000000001'])
        I['nfp'] = {'s': since(d1, '1990-01'), 'a3': since(avg_n(d1, 3, 1), '1990-01')}
    if has(B.get('CES0500000003')):
        I['ahe'] = {'s': yoy(B['CES0500000003'])}
    if has(B.get('JTS000000000000000JOL')):
        J = B['JTS000000000000000JOL']; Un = B.get('LNS13000000', {})
        I['jolts'] = {'s': lvl(J, 0), 'vu': [[k, r2(v / Un[k], 2)] for k, v in sorted(J.items()) if Un.get(k)]}
    D = R.get('dol', {})
    if len(D) > 100:
        ks = sorted(D)
        I['claims'] = {'s': [[k, D[k][0]] for k in ks], 'a4': [[k, r2(D[k][1], 1)] for k in ks if D[k][1] is not None]}
    if has(E.get('A191RL')):
        I['gdp'] = {'s': [['%s-%02d' % (k[:4], (int(k[5]) - 1) * 3 + 1), r2(v, 1)] for k, v in sorted(E['A191RL'].items()) if k >= '1990Q1']}
    if has(R.get('mich')):
        I['mich'] = {'s': since(lvl(R['mich'], 1), '1990-01')}
    M = R.get('ust', {}).get('m', {})
    if len(M) > 24:
        now = R.get('ust_now') or {}
        I['dgs2'] = {'s': [[k, r2(v[0])] for k, v in sorted(M.items()) if v[0] is not None]}
        I['bei5'] = {'s': [[k, r2(v[1])] for k, v in sorted(M.items()) if v[1] is not None]}
        if now.get('2y'):
            I['dgs2']['now'] = now['2y']
        if now.get('bei'):
            I['bei5']['now'] = now['bei']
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
def parse_bls_sched(s):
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
            rows = parse_bls_sched(get('https://www.bls.gov/schedule/news_release/%s.htm' % page, ua=UA_BOT, timeout=40))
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
    today_ny = now.astimezone(NYT).date()
    try:
        old = json.load(open(OUT, encoding='utf-8'))
    except Exception:
        old = {}
    try:
        raw = json.load(open(RAW, encoding='utf-8'))
    except Exception:
        raw = {}
    d = {'v': 1, 'updated': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'today': today.isoformat()}

    def step(name, fn, keep=None):
        t = time.time()
        try:
            v = fn(); log('✓ %s (%.1f초)' % (name, time.time() - t)); return v
        except Exception as e:
            ERRS.append('%s: %s' % (name, str(e)[:200])); log('✗ %s — %s · 직전 값 유지' % (name, e)); return keep

    d['cal'] = step('발표 일정', lambda: calendar(today), None)
    if d['cal'] is None:
        d['cal'] = [c for c in old.get('cal', []) if c['d'] >= today.isoformat()]
    # BLS(v1 하루 25번 제한): 발표가 났는데 아직 그 달 자료가 없으면 매 실행(발표 뒤 첫 실행 = 1시간 안) · 아니면 20시간마다
    due, gap = bls_due(raw, d['cal'] + old.get('cal', []), now)
    if due or gap > 20 * 3600 or any(not raw.get('bls', {}).get(k) for k in BLS_IDS) or os.environ.get('FEDIND_BLS'):
        step('BLS 물가·고용' + (' (' + due + ' 발표 뒤)' if due else ''), lambda: bls_update(raw, today_ny.year))
    else:
        log('· BLS 건너뜀 (%.1f시간 전에 받음 · 기다리는 발표 없음)' % (gap / 3600))

    def bea():
        E_ = raw.setdefault('bea', {}); lm = raw.setdefault('bea_lm', {})
        for key, url, codes in (('M', BEA_M, BEA_CODES_M), ('Q', BEA_Q, BEA_CODES_Q)):
            r = bea_file(url, codes, lm.get(key) if all(E_.get(c) for c in codes) else None)
            if r is None:
                log('  · BEA %s 바뀐 것 없음(304)' % key); continue
            got, lm[key] = r
            for c in codes:
                E_[c] = got[c]
    step('BEA PCE 물가·GDP', bea)
    step('노동부 실업수당 청구', lambda: dol_update(raw, today_ny.year))
    step('재무부 2년 금리·기대 인플레이션', lambda: ust_update(raw, today_ny))
    mi = step('미시간대 기대 인플레이션', lambda: parse_umich(get(UMICH, timeout=40)))
    if mi:
        raw['mich'] = mi
    ind = build_ind(raw)
    oi = old.get('ind', {})
    for k in set(oi) - set(ind):
        ind[k] = oi[k]; log('  · %s: 원자료가 없어 직전 값' % k)
    d['ind'] = ind
    d['tgt'] = step('기준금리 목표 역사(rates.json)', lambda: target_from_rates(RATES), old.get('tgt', []))
    d['effr'] = step('뉴욕연은 실효금리', nyfed_effr, old.get('effr'))
    if d['effr'] and d['tgt']:                          # rates.json 갱신 전에 새 범위가 나오면(결정 다음 날) 변경점 더함
        e = d['effr']
        if (e['lo'], e['hi']) != (d['tgt'][-1][1], d['tgt'][-1][2]) and e['d'] > d['tgt'][-1][0]:
            d['tgt'] = d['tgt'] + [[e['d'], e['lo'], e['hi']]]
    cal_s = step('FOMC 일정', lambda: get(FED + '/monetarypolicy/fomccalendars.htm', timeout=60))
    meets, seps = (parse_calendar(cal_s) if cal_s else (old.get('meet', []), []))
    d['meet'] = [x for x in meets if x['d'] >= '2021-01-01'] or old.get('meet', [])
    if seps:
        hist, latest = step('SEP·점도표', lambda: sep_hist(seps, old.get('seph')), (old.get('seph', []), None))
        d['seph'] = hist or old.get('seph', [])
        d['sep'] = latest if latest else old.get('sep')
    else:
        d['seph'], d['sep'] = old.get('seph', []), old.get('sep')
    d['now'] = step('클리블랜드 연은 물가 나우캐스트', nowcasts, old.get('now'))
    d['gdpnow'] = step('애틀랜타 연은 GDPNow', lambda: parse_gdpnow(get('https://www.atlantafed.org/cqer/research/gdpnow', timeout=60)), old.get('gdpnow'))
    d['fut'] = step('연방기금 선물', lambda: futures(now.astimezone(NYT)), old.get('fut'))
    d['errs'] = ERRS
    d['src'] = ('미국 노동통계국(BLS) · 경제분석국(BEA) · 노동부(DOL) · 재무부 · 미시간대 소비자 조사 · 연준 FOMC 경제 전망(SEP)·일정 · 뉴욕연은 · '
                'CBOT 연방기금 선물(야후 파이낸스) · 클리블랜드 연은 물가 나우캐스트 · 애틀랜타 연은 GDPNow')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(RAW, 'w', encoding='utf-8') as f:          # 원본 보관은 바뀐 경우에만 git 이 커밋(내용이 같으면 파일도 같음)
        json.dump(raw, f, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    # 선물만 바뀌었으면(장중) FUT_KEEP_H 시간 안에는 그대로 둠 — 커밋이 매시간 생기지 않게 (화면은 실시간 시세를 따로 받음)
    if old and stable_sig(old) == stable_sig(d) and old.get('fut') and d.get('fut') and time.time() - old['fut'].get('t', 0) < FUT_KEEP_H * 3600:
        log('바뀐 것 없음(선물 시세만 — %d시간 안) — 파일 그대로' % FUT_KEEP_H)
        return 0
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    log('저장 %s (%.0fKB) · 지표 %d개 · 오류 %d개' % (os.path.relpath(OUT, ROOT), os.path.getsize(OUT) / 1024, len(ind), len(ERRS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
