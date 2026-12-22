#!/usr/bin/env python3
"""[USIDX] 지금 바구니 — 날마다 갱신
· SPY: 운용사(State Street) 일별 보유 내역 엑셀 — 종목명·티커·CUSIP·비중·주식 수 (실제 보유)
· QQQ: 운용사(Invesco) 일별 보유 내역 — 티커·CUSIP·주식 수·비중(실제 보유 · 2026-12-23 부터 첫 번째 출처)
       못 받으면 나스닥 100 지금 구성 종목(나스닥 → 위키백과 → 지난번 목록) + 마지막 QQQ N-PORT 의 주식 수(분할 반영) · 그 뒤 새로 들어온 종목은
       기존 종목들의 '보유액 ÷ 시가총액' 중앙값 × 시가총액 으로 주식 수를 추정(est 표시)
· 나스닥 스크리너: 전 종목 섹터·시가총액(회사 전체 — 여러 클래스 주식 포함) · 못 받으면 야후 시세(시가총액·이름) + 지난번 스크리너의 섹터
· 위키백과 S&P 500 목록: GICS 섹터 (못 받으면 지난번 것 → 게시 자료의 섹터 → 나스닥 섹터를 GICS 이름으로 바꿈)
· 나스닥 서버는 클라우드 서버를 통째로 막는 때가 있음(2026-12-17 ~ ) — 한 출처가 막혀도 나머지 자료가 멈추지 않게 모두 두 번째 출처를 둠
결과: RAW/hold/<etf>/now-<기준일>.json (보유 내역과 같은 꼴 · form 'NOW') — 일별 PER 의 마지막 구간·실시간 바구니"""
import datetime as dt, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import OUT, WIKI_UA, fetch, host_down, jfetch, jload, jsave, rpath, log, yahoo_json, xlsx_rows   # noqa: E402

SSGA = 'https://www.ssga.com/us/en/intermediary/library-content/products/fund-data/etfs/us/holdings-daily-us-en-spy.xlsx'
QQQ_HOLD = 'https://dng-api.invesco.com/cache/v1/accounts/en_US/shareclasses/QQQ/holdings/fund?idType=ticker&productType=ETF'
NDX = 'https://api.nasdaq.com/api/quote/list-type/nasdaq100'
WIKI_NDX = 'https://en.wikipedia.org/w/index.php?title=List_of_NASDAQ-100_companies&action=raw'
SCREENER = 'https://api.nasdaq.com/api/screener/stocks?tableonly=true&download=true'
CMC = 'https://companiesmarketcap.com/usa/largest-companies-in-the-usa-by-market-cap/?download=csv'
CMC_ALL = 'https://companiesmarketcap.com/?download=csv'      # 해외 본사 회사(ASML·린데 등)까지
WIKI = 'https://en.wikipedia.org/w/index.php?title=List_of_S%26P_500_companies&action=raw'
NH = {'Accept': 'application/json, text/plain, */*', 'Origin': 'https://www.nasdaq.com', 'Referer': 'https://www.nasdaq.com/'}
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}

GICS_KO = {'Information Technology': '정보기술', 'Health Care': '헬스케어', 'Financials': '금융', 'Consumer Discretionary': '경기소비재',
           'Communication Services': '커뮤니케이션', 'Industrials': '산업재', 'Consumer Staples': '필수소비재', 'Energy': '에너지',
           'Utilities': '유틸리티', 'Real Estate': '부동산', 'Materials': '소재'}
NAS2GICS = {'Technology': 'Information Technology', 'Telecommunications': 'Communication Services', 'Health Care': 'Health Care', 'Finance': 'Financials',
            'Consumer Discretionary': 'Consumer Discretionary', 'Consumer Staples': 'Consumer Staples', 'Industrials': 'Industrials', 'Energy': 'Energy',
            'Utilities': 'Utilities', 'Real Estate': 'Real Estate', 'Basic Materials': 'Materials'}
GICS_FIX = {   # S&P 500 밖 나스닥 100 종목(위키 목록에 없음) — 나스닥 섹터가 GICS 와 다른 회사
    'ASML': 'Information Technology', 'ARM': 'Information Technology', 'AZN': 'Health Care', 'PDD': 'Consumer Discretionary', 'MELI': 'Consumer Discretionary',
    'SHOP': 'Information Technology', 'CCEP': 'Consumer Staples', 'TRI': 'Industrials', 'TEAM': 'Information Technology', 'ZS': 'Information Technology',
    'MDB': 'Information Technology', 'GFS': 'Information Technology', 'BIDU': 'Communication Services', 'JD': 'Consumer Discretionary', 'NTES': 'Communication Services',
    'TCOM': 'Consumer Discretionary', 'LULU': 'Consumer Discretionary', 'MRVL': 'Information Technology', 'ROP': 'Information Technology', 'CTAS': 'Industrials',
    'PAYX': 'Industrials', 'ADP': 'Industrials', 'CPRT': 'Industrials', 'FAST': 'Industrials', 'ODFL': 'Industrials', 'PCAR': 'Industrials',
    'CSGP': 'Real Estate', 'DASH': 'Consumer Discretionary', 'ABNB': 'Consumer Discretionary', 'APP': 'Information Technology', 'AXON': 'Industrials',
    'ALAB': 'Information Technology', 'ANT': 'Information Technology', 'NBIS': 'Information Technology', 'MSTR': 'Information Technology', 'RKLB': 'Industrials', 'ROIV': 'Health Care', 'LNG': 'Energy',
    'SPCX': 'Communication Services', 'FER': 'Industrials', 'MDLN': 'Health Care', 'DDOG': 'Information Technology', 'WDAY': 'Information Technology', 'TTD': 'Communication Services', 'PLTR': 'Information Technology', 'CRWD': 'Information Technology'}


def ytick(s):
    return (s or '').strip().upper().replace('.', '-').replace('/', '-')


def _num(x):
    try:
        return float(str(x).replace('$', '').replace(',', '').strip())
    except (TypeError, ValueError):
        return None


def spy_now():
    """→ {date, form:'NOW', rows:[{name, cusip, tick, sh, val(=비중 %), w}]}"""
    rows = xlsx_rows(fetch(SSGA, timeout=60))
    asof = None
    for r in rows[:6]:
        if r and str(r[0]).startswith('Holdings') and len(r) > 1:
            m = re.search(r'(\d{1,2})-([A-Za-z]{3})-(\d{4})', str(r[1]))
            if m:
                asof = '%s-%02d-%02d' % (m.group(3), MON[m.group(2).title()], int(m.group(1)))
    hi = next(i for i, r in enumerate(rows) if r and r[0] == 'Name')
    h = rows[hi]
    ix = {k: h.index(k) for k in ('Name', 'Ticker', 'Identifier', 'Weight', 'Shares Held')}
    out = []
    for r in rows[hi + 1:]:
        if not r or len(r) <= ix['Shares Held'] or not r[ix['Name']]:
            continue
        w, sh, cu = _num(r[ix['Weight']]), _num(r[ix['Shares Held']]), str(r[ix['Identifier']] or '').strip().upper()
        t = ytick(r[ix['Ticker']])
        if not (w and sh and sh > 0 and t) or not re.fullmatch(r'[A-Z]{1,5}(-[A-Z])?', t):   # 현금·선물·권리(CVR 등 '2602335D') 제외
            continue
        out.append({'name': str(r[ix['Name']]).strip(), 'cusip': cu if len(cu) == 9 else None, 'tick': t, 'sh': sh, 'val': w, 'w': w})
    tw = sum(x['w'] for x in out)
    if not asof or len(out) < 480 or not 95 <= tw <= 101.5:
        raise RuntimeError('SPY 보유 내역 이상: %s 종목 %d 비중 합 %.1f' % (asof, len(out), tw))
    return {'etf': 'spy', 'date': asof, 'form': 'NOW', 'rows': out}


def qqq_hold(b=None):
    """운용사(Invesco) QQQ 일별 보유 내역 → {date, form:'NOW', rows:[{name, cusip, tick, sh, val(=비중 %), w}]} (spy_now 와 같은 꼴)
    · 주식만(현금·단기 자금·선물 제외) · 종목 수·비중 합·기준일이 이상하면 예외"""
    j = json.loads((b or fetch(QQQ_HOLD, headers={'Accept': 'application/json', 'Origin': 'https://www.invesco.com', 'Referer': 'https://www.invesco.com/'}, tries=3)).decode('utf-8'))
    asof = str(j.get('effectiveDate') or '')[:10]
    out = []
    for r in j.get('holdings') or []:
        t, sh, w, cu = ytick(r.get('ticker')), _num(r.get('units')), _num(r.get('percentageOfTotalNetAssets')), str(r.get('cusip') or '').strip().upper()
        if re.search(r'curr|cash|future|collateral|money|swap|forward|treasury', str(r.get('securityTypeName')), re.I) or str(r.get('securityTypeCode') or '')[:3] in ('CUR', 'SYN'):
            continue                                                       # 현금·담보·선물 — 나머지(보통주·예탁증서)만
        if not (t and sh and sh > 0 and w and w > 0) or not re.fullmatch(r'[A-Z]{1,5}(-[A-Z])?', t):
            continue
        out.append({'name': html.unescape(str(r.get('issuerName') or t)).strip(), 'cusip': cu if len(cu) == 9 else None, 'tick': t, 'sh': sh, 'val': w, 'w': w})
    tw = sum(x['w'] for x in out)
    if not re.fullmatch(r'20\d\d-\d\d-\d\d', asof) or not 95 <= len(out) <= 110 or not 95 <= tw <= 101.5:
        raise RuntimeError('QQQ 보유 내역 이상: %s 종목 %d 비중 합 %.1f' % (asof, len(out), tw))
    if (dt.date.today() - dt.date.fromisoformat(asof)).days > 10:
        raise RuntimeError('QQQ 보유 내역이 오래됨: %s' % asof)
    return {'etf': 'qqq', 'date': asof, 'form': 'NOW', 'rows': out}


def ndx_wiki(t=None):
    """위키백과 '나스닥 100 기업 목록' → [티커] (구성이 바뀌는 날 바로 고쳐짐 · 95~110개가 아니면 예외)"""
    t = t or fetch(WIKI_NDX, headers={'User-Agent': WIKI_UA}, tries=2).decode('utf-8', 'replace')
    i = t.find('id="constituents"')
    blk = t[i:t.find('\n|}', i)] if i >= 0 else ''
    out = [ytick(m.group(1)) for m in re.finditer(r'\n\|-[^\n]*\n\|\s*([A-Z]{1,5}(?:[.\-][A-Z])?)\s*\|\|', blk)]
    if not 95 <= len(set(out)) <= 110:
        raise RuntimeError('위키 나스닥 100 목록 이상: %d' % len(set(out)))
    return out


def ndx_now():
    """→ (기준일, [(티커, 이름, 시가총액, 가격)]) — 나스닥이 잠깐 빈 응답이면 몇 번 다시 · 그래도 안 되면 위키백과 목록(시가총액·가격은 야후) → 지난번 목록(RAW/ndx_list.json)"""
    import time
    d = None
    for i in range(4):
        try:
            d = (jfetch(NDX, headers=NH) or {}).get('data')
        except Exception as e:
            log('나스닥 100 목록 실패', e)
        if d and (d.get('data') or {}).get('rows'):
            break
        d = None
        if host_down():
            break
        time.sleep(5 * (i + 1))
    p = rpath('ndx_list.json')
    if d is None:
        try:
            ts = ndx_wiki()
            try:
                Q = yquotes(ts)
            except Exception as e:              # 목록이 먼저 — 시가총액·가격은 부르는 쪽이 다른 출처로 채움
                Q = {}
                log('나스닥 100 시세 실패', e)
            log('나스닥 100 목록: 위키백과', len(ts))
            out = [(t, (Q.get(t) or ('',))[0], (Q.get(t) or (None,) * 4)[2], (Q.get(t) or (None,) * 4)[3]) for t in ts]
            return dt.date.today().isoformat(), out
        except Exception as e:
            log('위키 나스닥 100 목록 실패', e)
        o = jload(p)
        if not o:
            raise RuntimeError('나스닥 100 구성 종목을 받지 못함')
        log('나스닥 100 목록: 지난번 것', o[0])
        return o[0], [tuple(x) for x in o[1]]
    out = None
    m = re.match(r'([A-Za-z]{3}) (\d{1,2}), (\d{4})', d.get('date') or '')
    asof = '%s-%02d-%02d' % (m.group(3), MON[m.group(1)], int(m.group(2))) if m else dt.date.today().isoformat()
    out = [(ytick(r['symbol']), r.get('companyName') or '', _num(r.get('marketCap')), _num(r.get('lastSalePrice'))) for r in d['data']['rows']]
    if not 95 <= len(out) <= 110:
        raise RuntimeError('나스닥 100 구성 종목 수 이상: %d' % len(out))
    jsave(p, [asof, out])
    return asof, out


def ndx_members():
    """지금 나스닥 100 티커 집합 — 운용사 보유 내역 먼저 · 안 되면 나스닥·위키 목록"""
    try:
        return {r['tick'] for r in qqq_hold()['rows']}
    except Exception as e:
        log('QQQ 보유 내역 실패 — 나스닥 100 목록으로', e)
        return {x[0] for x in ndx_now()[1]}


def qqq_now(last_nport, tick, pxat):
    """last_nport: 마지막 QQQ N-PORT · tick {cusip: 티커} · pxat(티커, 날짜) → 실제 종가
    → 보유 내역 꼴 {date, form:'NOW', rows:[{name, cusip, tick, sh, val, est?}]}"""
    try:
        return qqq_hold()
    except Exception as e:
        log('QQQ 운용사 보유 내역 실패 — 구성 종목 목록 + N-PORT 로', e)
    asof, lst = ndx_now()
    by = {}
    for r in last_nport['rows']:
        t = tick.get(r.get('cusip'))
        if t:
            by[t] = r
    rows, ratios = [], []
    for t, nm, mc, p in lst:
        r = by.get(t)
        pr = pxat(t, asof) or p
        if r and pr:
            from prices import chart     # N-PORT 날 뒤 분할이 있으면 실제 주식 수도 그만큼 바뀜
            o = chart(t)
            f = 1.0
            for sd, k in (o or {}).get('s', []):
                if last_nport['date'] < sd <= asof:
                    f *= k
            sh = r['sh'] * f
            rows.append({'name': r['name'], 'cusip': r['cusip'], 'tick': t, 'sh': sh, 'val': sh * pr})
            if mc:
                ratios.append(sh * pr / mc)
        else:
            rows.append({'name': nm, 'cusip': None, 'tick': t, 'sh': None, 'val': None, '_mc': mc, '_p': pr})
    k = sorted(ratios)[len(ratios) // 2] if ratios else None
    for r in rows:
        if r['sh'] is None:
            if not (k and r.get('_mc') and r.get('_p')):
                raise RuntimeError('QQQ 새 종목 주식 수 추정 불가: %s' % r['tick'])
            r['val'] = r['_mc'] * k
            r['sh'] = r['val'] / r['_p']
            r['est'] = 1
        r.pop('_mc', None)
        r.pop('_p', None)
    return {'etf': 'qqq', 'date': asof, 'form': 'NOW', 'rows': rows, 'nport': last_nport['date']}


def yquotes(syms):
    """야후 시세 → {티커: (이름, '', 시가총액(회사 전체·달러), 가격)} — 나스닥 스크리너를 못 받을 때 (쿠키·crumb · 100개씩)"""
    import time, urllib.parse
    out = {}
    syms = sorted(set(syms))
    for i in range(0, len(syms), 100):
        d = yahoo_json('https://query1.finance.yahoo.com/v7/finance/quote?symbols=' + urllib.parse.quote(','.join(syms[i:i + 100]), safe=','))
        for r in d['quoteResponse']['result']:
            if (r.get('currency') or 'USD') == 'USD':
                out[r['symbol']] = (r.get('longName') or r.get('shortName') or '', '', _num(r.get('marketCap')), _num(r.get('regularMarketPrice')))
        time.sleep(0.3)
    return out


def cmc_quotes():
    """companiesmarketcap.com 미국 기업 표(CSV) → {티커: (이름, '', 시가총액, 가격)} — 야후까지 막혔을 때 (회사당 티커 하나)"""
    import csv, io
    out = {}
    for u in (CMC, CMC_ALL):
        for r in csv.DictReader(io.StringIO(fetch(u, tries=2, timeout=60).decode('utf-8', 'replace'))):
            t, m, p = ytick(r.get('Symbol')), _num(r.get('marketcap')), _num(r.get('price (USD)'))
            if t and m and p:
                out.setdefault(t, (r.get('Name') or '', '', m, p))
    if len(out) < 2000:
        raise RuntimeError('기업 시가총액 표 줄 수 이상: %d' % len(out))
    return out


def screener(syms=()):
    """{티커: (이름, 섹터(나스닥), 시가총액, 가격)}
    · 나스닥 스크리너(전 종목) → 못 받으면 야후 시세(syms 만) + 지난번 스크리너의 이름·섹터(RAW/screener.json.gz)"""
    p = rpath('screener.json.gz')
    try:
        j = jfetch(SCREENER, headers=NH, timeout=60)
        out = {}
        for r in j['data']['rows']:
            out[ytick(r['symbol'])] = (r.get('name') or '', r.get('sector') or '', _num(r.get('marketCap')), _num(r.get('lastsale')))
        if len(out) < 3000:
            raise RuntimeError('나스닥 스크리너 종목 수 이상: %d' % len(out))
        jsave(p, out)
        return out
    except Exception as e:
        log('나스닥 스크리너 실패 — 야후 시세로', e)
    old = {k: tuple(v) for k, v in (jload(p) or {}).items()}
    pub, syms = pub_rows(), set(syms)
    Q = {}
    for nm, f in (('야후 시세', lambda: yquotes(syms)), ('기업 시가총액 표', cmc_quotes)):
        if len(set(Q) & syms) >= 0.97 * len(syms):
            break
        try:
            for t, v in f().items():
                Q.setdefault(t, v)
            log(nm, '로 채움', len(set(Q) & syms), '/', len(syms))
        except Exception as e:
            log(nm, '실패', e)
    out = {}
    for t in syms:
        o, w, q = old.get(t) or ('', '', None, None), pub.get(t) or {}, Q.get(t)
        if not q and w.get('mcap_usd') and w.get('px'):            # 마지막 예비 = 지난번 게시 자료의 시가총액 ÷ 가격(= 주식 수) — 쓰는 쪽은 비율·크기 비교만 함
            q = ('', '', w['mcap_usd'], w['px'])
        q = q or o
        out[t] = (o[0] or w.get('name') or q[0], o[1], q[2], q[3])    # 이름은 예전 것 그대로(회사 하나에 클래스 여럿을 이름으로 묶음)
    if sum(1 for v in out.values() if v[2]) < 0.95 * len(syms):
        raise RuntimeError('시가총액을 아는 종목이 모자람: %d / %d' % (sum(1 for v in out.values() if v[2]), len(syms)))
    return out


def pub_rows():
    """게시된 구성 종목 표(data/usidx/*_fin.json) → {티커: 줄} — 이름·섹터의 마지막 예비"""
    out = {}
    for k in ('ndx', 'spx'):
        c = (jload(os.path.join(OUT, k + '_fin.json')) or {}).get('c') or {}
        for r in c.get('r') or []:
            o = dict(zip(c['c'], r))
            out[o['sym']] = o
    return out


def gics():
    """위키백과 S&P 500 목록 → {티커: (GICS 섹터, 세부 산업, CIK)} · 못 받으면 지난번 것(RAW/gics.json) → 게시 자료의 섹터"""
    p = rpath('gics.json')
    try:
        out = _gics()
        jsave(p, out)
        return out
    except Exception as e:
        log('위키 GICS 실패 — 지난번 것으로', e)
    old = {k: tuple(v) for k, v in (jload(p) or {}).items()}
    EN = {v: k for k, v in GICS_KO.items()}
    for t, o in pub_rows().items():
        if t not in old and EN.get(o.get('seg')):
            old[t] = (EN[o['seg']], '', None)
    return old


def _gics():
    t = fetch(WIKI, headers={'User-Agent': WIKI_UA}).decode('utf-8', 'replace')
    i = t.find('id="constituents"')
    blk = t[i:t.find('\n|}', i)]
    out = {}
    for row in blk.split('\n|-')[1:]:
        cells = [c.strip() for c in re.split(r'\n\|\|?|\|\|', row) if c.strip()]
        if len(cells) < 7:
            continue
        m = re.search(r'\{\{\s*(?:\w*Symbol|BZX link|[A-Za-z ]+ link)\s*\|\s*([A-Za-z.\-]+)', cells[0], re.I)     # {{NyseSymbol|MMM}} · {{BZX link|CBOE}}
        if not m:
            continue
        cik = re.search(r'(\d{10})', row)
        out[ytick(m.group(1))] = (cells[2], cells[3], int(cik.group(1)) if cik else None)
    if len(out) < 480:
        raise RuntimeError('위키 S&P 500 목록 이상: %d' % len(out))
    return out


def sector_of(t, G, S):
    g = (G.get(t) or (None,))[0] or GICS_FIX.get(t) or NAS2GICS.get((S.get(t) or ('', ''))[1])
    return GICS_KO.get(g) or (pub_rows().get(t) or {}).get('seg') or '기타'     # 마지막은 지난번 게시 자료의 섹터
