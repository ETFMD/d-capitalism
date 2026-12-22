#!/usr/bin/env python3
"""[USIDX] 나스닥 애널리스트 자료 — 최근 4개 분기 실제 조정 EPS(발표일 포함) · 다음 분기들·연도 예상 EPS(컨센서스)
· RAW/ns/<티커>.json = {at, sur: [[분기 끝 'YYYY-MM', 발표일, 실제 EPS, 예상 EPS]], fq: [['YYYY-MM', 예상, 최고, 최저, 애널리스트 수]], fy: [['YYYY-MM', 예상, 수]]}
· 나스닥이 답하지 않으면(2026-12-17 무렵부터 클라우드 서버 접속에 답이 없음) 야후 실적·예상으로 이어 붙임 — 겹치는 분기가 같은 기준일 때만(yahoo_merge)
· 조정 EPS(회사 발표 기준) — 회계(GAAP) EPS 와 다름 → calc.py 가 최근 4개 분기 '회계 ÷ 조정' 비율로 회계 기준으로 바꿔 씀
  python3 scripts/usidx/consensus.py AAPL MSFT"""
import datetime as dt, json, os, sys, time, urllib.parse
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import _Y, host_down, jfetch, jload, jsave, rpath, log, yahoo_json   # noqa: E402

HDR = {'Accept': 'application/json, text/plain, */*', 'Origin': 'https://www.nasdaq.com', 'Referer': 'https://www.nasdaq.com/'}
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}


def ym(s):
    try:
        m, y = s.split()
        return '%04d-%02d' % (int(y), MON[m[:3]])
    except Exception:
        return None


def _f(x):
    try:
        return float(str(x).replace('$', '').replace(',', ''))
    except (TypeError, ValueError):
        return None


def nsym(sym):
    return sym.replace('-', '.')


def clean(o):
    """예상 EPS 한 분기가 터무니없이 큰 경우(애널리스트 한 명의 오기로 평균이 튐 — 예: 2026년 11월 HBAN·BSX 한 분기 최고 예상 44·76달러)
    → 그 분기 평균이 다른 분기들 중앙값의 3배를 넘고 최고·최저 예상 차이가 4배를 넘으면 다른 분기 중앙값으로 바꿈(줄 끝에 'fix')"""
    if not o or not o.get('fq'):
        return o
    fq = o['fq']
    for i, r in enumerate(fq):
        oth = sorted(abs(x[1]) for j, x in enumerate(fq) if j != i and x[1] is not None)
        if len(oth) < 2:
            continue
        med = oth[len(oth) // 2]
        hi, lo = r[2], r[3]
        if abs(r[1]) > 3 * max(med, 0.05) and hi is not None and lo is not None and abs(hi) > 4 * max(abs(lo), 0.01):
            sgn = 1 if sum(x[1] for j, x in enumerate(fq) if j != i) >= 0 else -1
            fq[i] = [r[0], sgn * med, hi, lo, r[4], 'fix']
    return o


mi = lambda s: int(s[:4]) * 12 + int(s[5:7]) - 1                     # 'YYYY-MM' → 달 번호
ym_of = lambda n: '%04d-%02d' % (n // 12, n % 12 + 1)


def yahoo(sym):
    """야후 quoteSummary → {sur: [[분기, 발표일, 실제, 예상]], tr: {'0q': [분기, 평균, 최고, 최저, 수], …}} (달러가 아니면 그날 환율로 달러)"""
    import calc
    try:
        d = yahoo_json('https://query1.finance.yahoo.com/v10/finance/quoteSummary/%s?modules=earnings,earningsTrend' % urllib.parse.quote(sym))
    except Exception as e:
        if _Y['bad'] <= 3:
            log('야후 실적·예상 실패', sym, e)
        return None
    r = ((d.get('quoteSummary') or {}).get('result') or [None])[0] or {}
    raw = lambda o, k: ((o or {}).get(k) or {}).get('raw')
    fmt = lambda o, k: ((o or {}).get(k) or {}).get('fmt')
    today = dt.date.today().isoformat()
    tr, cur = {}, None
    for t in (r.get('earningsTrend') or {}).get('trend') or []:
        e = t.get('earningsEstimate') or {}
        if t.get('period') in ('0q', '+1q', '0y', '+1y') and t.get('endDate') and raw(e, 'avg') is not None:
            cur = cur or e.get('earningsCurrency')
            tr[t['period']] = [t['endDate'][:7], raw(e, 'avg'), raw(e, 'high'), raw(e, 'low'), raw(e, 'numberOfAnalysts')]
    ec = (r.get('earnings') or {})
    cur = cur or ec.get('financialCurrency') or 'USD'
    fx = lambda day: 1.0 if cur == 'USD' else calc.fx_at(cur, day)
    sur = []
    for x in (ec.get('earningsChart') or {}).get('quarterly') or []:
        q, day, a = fmt(x, 'periodEndDate'), fmt(x, 'reportedDate'), raw(x, 'actual')
        if q and day and a is not None and q < day <= today:
            f = fx(day)
            if not f:
                return None
            es = raw(x, 'estimate')
            sur.append([q[:7], day, round(a / f, 4), round(es / f, 4) if es is not None else None])
    f = fx(today)
    if not f:
        return None
    return {'sur': sorted(sur), 'cur': cur, 'tr': {k: [v[0]] + [round(z / f, 5) if z is not None else None for z in v[1:4]] + [v[4]] for k, v in tr.items()}}


def _scale(osur, y):
    """겹치는 분기의 지난 자료 ÷ 야후 비율이 0.8~1.25 안이고 분기끼리 10% 안에서 고르면 그 가운데 값, 아니면 None(기준이 다른 회사 — 주식보상 포함 여부 등)"""
    rs = []
    for q, _, a, _ in y['sur']:
        m = next((x for x in osur if abs(mi(x[0]) - mi(q)) <= 1), None)
        if m:
            if m[2] <= 0.05 or a <= 0.05:
                return None
            rs.append(m[2] / a)
    if len(rs) < 2 or max(rs) / min(rs) > 1.10:
        return None
    k = sorted(rs)[len(rs) // 2]
    return k if 0.8 <= k <= 1.25 else None


def yahoo_merge(sym, old, y):
    """지난 나스닥 자료(없으면 None) + 야후 → 같은 모양의 새 자료 · 기준이 다르면(겹치는 분기가 안 맞음) None
    · 실제: 지난 자료 뒤로 새로 발표된 분기만 이어 붙임
    · 기준은 같은데 집계처 차이로 조금씩 다르면(_scale) 그 비율로 맞춰 이어 붙임
    · 예상: 다음 두 분기 = 야후 · 그 뒤 두 분기 = 지난 나스닥 분기 예상, 없으면 야후 연간 예상에서 아는 분기를 뺀 나머지를 지난해 같은 분기 비율로 나눔"""
    if not y or not y['sur']:
        return None
    osur = (old or {}).get('sur') or []
    if osur:
        n = bad = 0
        tol = 0.0105 if y['cur'] == 'USD' else None
        for q, _, a, _ in y['sur']:
            m = next((x for x in osur if abs(mi(x[0]) - mi(q)) <= 1), None)
            if m:
                n += 1
                bad += abs(m[2] - a) > (tol if tol else max(0.02, 0.05 * abs(m[2])))
        if n < 2:
            return None
        if bad * 2 >= n:
            k = _scale(osur, y)                                     # 집계처 차이로 조금씩만 다른 회사(예: 마이크론 1~3%) → 비율을 맞춰 이어 붙임
            if not k:
                new = [x[:3:2] for x in y['sur'] if mi(x[0]) >= mi(osur[-1][0]) + 2]
                if new:
                    log('새 실적을 이어 붙이지 못함(기준이 다름)', sym, '지난', [x[:3:2] for x in osur[-4:]], '야후', [x[:3:2] for x in y['sur']])
                return None
            y = {'cur': y['cur'], 'sur': [[q, d, round(v * k, 4), round(e * k, 4) if e is not None else None] for q, d, v, e in y['sur']],
                 'tr': {p: [v[0]] + [round(z * k, 5) if z is not None else None for z in v[1:4]] + v[4:] for p, v in y['tr'].items()}}
        sur = osur + [x for x in y['sur'] if mi(x[0]) >= mi(osur[-1][0]) + 2]
    else:
        sur = list(y['sur'])
    last = mi(sur[-1][0])
    fut, tr = {}, y['tr']
    for r in (old or {}).get('fq') or []:
        if mi(r[0]) >= last + 2:
            fut[mi(r[0])] = list(r)
    at = lambda m, k: next((m[z] for z in (k, k - 1, k + 1) if z in m), None)
    for p in ('0q', '+1q'):
        if p in tr and mi(tr[p][0]) >= last + 2:
            for z in [z for z in fut if abs(z - mi(tr[p][0])) <= 1]:
                del fut[z]
            fut[mi(tr[p][0])] = list(tr[p])
    act = {mi(x[0]): x[2] for x in sur}
    for p in ('0y', '+1y'):
        if p not in tr:
            continue
        fy = mi(tr[p][0])
        qs = [fy - 9, fy - 6, fy - 3, fy]
        val = [at(act, q) if at(act, q) is not None else (at(fut, q) or [None, None])[1] for q in qs]
        miss = [q for q, v in zip(qs, val) if v is None and q >= last + 2]
        if not miss or sum(v is None for v in val) != len(miss):
            continue
        rest = tr[p][1] - sum(v for v in val if v is not None)
        w = [at(act, q - 12) if at(act, q - 12) is not None else (at(fut, q - 12) or [None, None])[1] for q in miss]
        w = w if all(v is not None and v > 0 for v in w) and rest > 0 else [1.0] * len(miss)
        for q, k in zip(miss, w):
            fut[q] = [ym_of(q), round(rest * k / sum(w), 5), None, None, None]
    fq = [fut[k] for k in sorted(fut)][:8]
    fy = [[tr[p][0], tr[p][1], tr[p][4]] for p in ('0y', '+1y') if p in tr] or (old or {}).get('fy') or []
    return {'at': time.time(), 'sym': sym, 'src': 'yahoo', 'sur': sur[-8:], 'fq': fq, 'fy': fy}


def get(sym, max_age=20 * 3600):
    p = rpath('ns', sym + '.json')
    o = jload(p)
    if o and time.time() - o.get('at', 0) < max_age:
        return clean(o)
    s = nsym(sym)
    try:
        a = (jfetch('https://api.nasdaq.com/api/company/%s/earnings-surprise' % s, 'web', headers=HDR, tries=3, timeout=25) or {}).get('data') or {}
        b = (jfetch('https://api.nasdaq.com/api/analyst/%s/earnings-forecast' % s, 'web', headers=HDR, tries=3, timeout=25) or {}).get('data') or {}
    except Exception as e:
        if not host_down():
            log('나스닥 실패', sym, e)
        n = yahoo_merge(sym, o, yahoo(sym))
        if n:
            jsave(p, n)
            return clean(n)
        return clean(o)     # 야후도 못 받거나 기준이 다르면 지난 자료 그대로
    sur = []
    for r in ((a.get('earningsSurpriseTable') or {}).get('rows') or []):
        q, d, e = ym(r.get('fiscalQtrEnd') or ''), r.get('dateReported') or '', _f(r.get('eps'))
        try:
            mm, dd, yy = d.split('/')
            d = '%04d-%02d-%02d' % (int(yy), int(mm), int(dd))
        except ValueError:
            d = None
        if q and e is not None:
            sur.append([q, d, e, _f(r.get('consensusForecast'))])
    fq = [[ym(r.get('fiscalEnd') or ''), _f(r.get('consensusEPSForecast')), _f(r.get('highEPSForecast')), _f(r.get('lowEPSForecast')), _f(r.get('noOfEstimates'))]
          for r in (((b.get('quarterlyForecast') or {}).get('rows')) or [])]
    fy = [[ym(r.get('fiscalEnd') or ''), _f(r.get('consensusEPSForecast')), _f(r.get('noOfEstimates'))]
          for r in (((b.get('yearlyForecast') or {}).get('rows')) or [])]
    o = {'at': time.time(), 'sym': sym, 'sur': sorted(sur), 'fq': [x for x in fq if x[0] and x[1] is not None], 'fy': [x for x in fy if x[0] and x[1] is not None]}
    jsave(p, o)
    return clean(o)


def get_all(syms, max_age=20 * 3600, workers=4):
    out = {}
    with ThreadPoolExecutor(workers) as ex:
        for s, o in zip(syms, ex.map(lambda s: get(s, max_age), syms)):
            out[s] = o
    n = sum(1 for o in out.values() if o and o.get('src') == 'yahoo')
    if n:
        log('나스닥 대신 야후 실적·예상으로 이은 종목', n, '/', len(syms), '· 못 이은 종목', [s for s in syms if not out[s] or out[s].get('src') != 'yahoo' and host_down()][:20])
    return out


if __name__ == '__main__':
    for s in sys.argv[1:]:
        print(json.dumps(get(s, 0), ensure_ascii=False))
