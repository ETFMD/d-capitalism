#!/usr/bin/env python3
"""
[LEVDECAY] 레버리지 ETF 변동성 잠식 → data/levdecay.json (화면 /leveraged-etf-decay/)
GitHub Actions '레버리지 ETF 변동성 잠식 자료 갱신' · 표준 라이브러리만

하는 일
  1. 금리: 뉴욕연은 EFFR(연방기금 실효금리 · 2009-12 ~ 매 영업일) — 레버리지 ETF 가 빌린 돈(배수 − 1)에 내는 이자의 기준
     · 보관본(data/levdecay.json 의 rate)에 최근 몇 주를 다시 받아 이어 붙임 · 못 받으면 보관본 그대로(없으면 data/etfbt/r/R_FF.json — FRED DFF 사본)
     · 최신 SOFR(담보부 익일물)·목표 범위도 화면 참고용으로
  2. 일별 종가·분배금: data/etfcagr.json(사이트 시세 봇이 야후에서 받는 상장 이후 일봉 · 분할 반영 · 분배금) 의 TQQQ·QQQ·SOXL·SOXX
  3. 모형 맞추기 — 레버리지 ETF 하루 수익률(분배금 포함 총수익)
        R = L·r − 보수·g/365 − (L − 1)·금리·g/360 − s·g/360 − q·(L − 1)/2·r²
        r = 추종 지수 총수익 ≈ 기초 ETF 총수익(종가 + 분배금) + 기초 ETF 보수·g/365 · g = 앞 거래일부터 달력 날 수 · 금리 = 앞 거래일 EFFR
        보수 = 지금 순보수(고정) · s = 그 밖의 금융 비용(스왑 스프레드 등 · 연) · q = 리밸런싱 마찰(하루 움직임의 제곱에 비례 · 3배 기준)
     · s·q 는 달마다 '실제 로그 수익 − 모형 로그 수익' 제곱합이 가장 작게(가우스–뉴턴 · 0 아래로는 안 내림) — 상장 이후 전체
     · 검증: 해마다 그해를 빼고 맞춘 값으로 그해를 맞혀 봄(LOYO) · 상장 이후 전체 배수 · 날마다 시작한 1년 보유 구간 오차 분포
     · 2배(QLD) 를 같은 방식으로 맞춘 q 를 함께 적음 — 화면에서 배수를 바꾸면 q·(L − 1)/2 로 줄이는 근거
  4. 지금 값: 최근 종가 · 최근 12개월 분배 수익률(기초·레버리지) · 기초 ETF 실현 변동성(1·3·5년·상장 이후) · 해마다 기초 가격 변화·변동성·레버리지 실제·모형
  · 내용이 같으면(updated 빼고) 파일을 다시 쓰지 않음
"""
import datetime, json, math, os, sys, time, urllib.request

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'data', 'levdecay.json')
ETF = os.path.join(ROOT, 'data', 'etfcagr.json')
FFC = os.path.join(ROOT, 'data', 'etfbt', 'r', 'R_FF.json')
UA = 'Mozilla/5.0'
LOG, ERRS = [], []
EPOCH = 719163          # date.toordinal(1970-01-01) — etfcagr 의 날짜 = 1970-01-01 부터 날 수
NYFED = 'https://markets.newyorkfed.org/api/rates/'

# 상품 — 보수는 운용사 상품 페이지의 지금 순보수(총보수는 참고) · 기초 ETF 보수 이력(지수 총수익으로 되돌릴 때)
PRODUCTS = [
    {'k': 'tqqq', 'sym': 'TQQQ', 'und': 'QQQ', 'L': 3, 'full': 'ProShares UltraPro QQQ', 'idx': '나스닥 100 지수', 'idx_en': 'Nasdaq-100 Index',
     'und_full': 'Invesco QQQ', 'er': 0.78, 'er_gross': 0.94, 'er_asof': '2026-12-04',
     'er_src': ['ProShares — TQQQ 상품 페이지(총보수 0.94% · 순보수 0.78%)', 'https://www.proshares.com/our-etfs/leveraged-and-inverse/tqqq'],
     'uer': [['1999-03-10', 0.20], ['2025-12-22', 0.18]],
     'uer_src': ['Invesco — QQQ 개방형 전환(2025-12-22)으로 총보수 0.20% → 0.18%', 'https://www.etf.com/sections/features/invesco-wins-approval-convert-qqq-standard-etf'],
     'swap': ['나스닥 100 지수 총수익 스왑(씨티·JP모건 등 — 연방기금·OBFR 기준 + 스프레드) · 나스닥 100 E-mini 선물 · 구성 종목 직접 보유',
              'https://www.sec.gov/Archives/edgar/data/1174610/000175272421230283/ProShares_Geared_nportex.htm']},
    {'k': 'soxl', 'sym': 'SOXL', 'und': 'SOXX', 'L': 3, 'full': 'Direxion Daily Semiconductor Bull 3X', 'idx': 'NYSE 반도체 지수', 'idx_en': 'NYSE Semiconductor Index',
     'und_full': 'iShares Semiconductor ETF', 'er': 0.75, 'er_gross': 0.91, 'er_asof': '2026-10-01',
     'er_src': ['Direxion — SOXL 상품 페이지(총보수 0.91% · 순보수 0.75%)', 'https://www.direxion.com/product/daily-semiconductor-bull-3x-etf'],
     'uer': [['2001-07-10', 0.46], ['2021-07-30', 0.43], ['2023-01-01', 0.35], ['2026-01-01', 0.34], ['2026-08-01', 0.33]],
     'uer_src': ['iShares — SOXX 보수 0.46% → 0.43%(2021-07-30) → 0.35% → 0.34% → 0.33%(2026 · 바뀐 날은 근사)', 'https://www.ishares.com/us/products/239705/'],
     'swap': ['NYSE 반도체 지수 총수익 스왑(BNP파리바·골드만삭스·뱅크오브아메리카 등 — 1개월 SOFR + 스프레드) · 구성 종목 직접 보유',
              'https://www.sec.gov/Archives/edgar/data/1424958/000114554923059574/direxionetfs_73123.htm'],
     'note': '2021년 6~8월: SOXX 는 6월 21일, SOXL 은 8월 25일 추종 지수를 필라델피아 반도체(SOX) → NYSE 반도체 지수로 바꿔 두 달 남짓 서로 다른 지수'},
]
# 배수에 따라 리밸런싱 마찰을 (L − 1)/2 로 줄이는 근거 — 2배 ETF 를 같은 식(q 는 3배 기준 계수)으로 맞춰 3배와 비슷한지(화면엔 숫자만)
CHECK2X = [{'sym': 'QLD', 'und': 'QQQ', 'L': 2, 'er': 0.95, 'uer': [['1999-03-10', 0.20], ['2025-12-22', 0.18]], 'idx': '나스닥 100 2배'},
           {'sym': 'SSO', 'und': 'SPY', 'L': 2, 'er': 0.89, 'uer': [['1993-01-22', 0.0945]], 'idx': 'S&P 500 2배'}]


def log(*a):
    s = ' '.join(str(x) for x in a)
    LOG.append(s)
    print(s, flush=True)


def err(s):
    ERRS.append(s)
    log('오류:', s)


def get(url, timeout=60, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:   # noqa: BLE001
            last = e
            time.sleep(2 + 3 * i)
    raise RuntimeError('%s: %s' % (url[:90], last))


def dnum(s):
    return datetime.date.fromisoformat(s).toordinal() - EPOCH


def dstr(n):
    return datetime.date.fromordinal(int(n) + EPOCH).isoformat()


def r2(x, n=2):
    return None if x is None else round(float(x), n)


# ─────────────────────────── 금리 (EFFR) ───────────────────────────
def pack(pts):
    """[(날, 값)] 날짜 순 → 값이 바뀌는 날만 {d0, dd, v}"""
    out, last = [], None
    for d, v in pts:
        if last is None or v != last:
            out.append((d, v))
            last = v
    if not out:
        return None
    return {'d0': out[0][0], 'dd': [b[0] - a[0] for a, b in zip(out, out[1:])], 'v': [v for _, v in out]}


def unpack(o):
    """{d0, dd, v} → [(날, 값)]"""
    if not o or not o.get('v'):
        return []
    d, out = o['d0'], []
    for i, v in enumerate(o['v']):
        if i:
            d += o['dd'][i - 1]
        out.append((d, v))
    return out


def nyfed(path, start, end):
    j = json.loads(get(NYFED + path + '/search.json?startDate=%s&endDate=%s' % (start, end)))
    return j.get('refRates') or []


def update_rate(old):
    """보관본 rate + 뉴욕연은 최근 값 → (rate, info) · rate = 값이 바뀌는 날만 · 마지막 영업일 값은 last 에"""
    today = datetime.date.today()
    pts = dict(unpack(old.get('rate')))
    last = (old.get('rate') or {}).get('last')
    start = '2009-12-01'
    if pts and last:
        start = (datetime.date.fromisoformat(last[0]) - datetime.timedelta(days=21)).isoformat()
    info, fresh = {}, None
    try:
        rows = nyfed('unsecured/effr', start, (today + datetime.timedelta(days=1)).isoformat())
        new, tgt = {}, None
        for r in rows:
            if r.get('percentRate') is None:
                continue
            new[dnum(r['effectiveDate'])] = round(float(r['percentRate']), 2)
            if r.get('targetRateFrom') is not None and (tgt is None or r['effectiveDate'] > tgt[0]):
                tgt = [r['effectiveDate'], float(r['targetRateFrom']), float(r['targetRateTo'])]
        if not new:
            raise RuntimeError('EFFR 0줄')
        # 보관본은 값이 바뀐 날만 들고 있으니, 다시 받은 기간 안의 점은 지우고 새 값으로(같은 값이면 pack 이 다시 줄임)
        cut = min(new)
        pts = {d: v for d, v in pts.items() if d < cut}
        pts.update(new)
        fresh = max(new)
        log('EFFR %d줄 받음 (%s ~)' % (len(new), start))
        if tgt:
            info['tgt'] = tgt
    except Exception as e:   # noqa: BLE001
        err('EFFR 받기 실패(보관본 유지): %s' % e)
        if not pts or not last:
            try:   # 보관본도 없으면 FRED DFF 사본(etf_bt_data — 주 1회)
                o = json.load(open(FFC, encoding='utf-8'))
                d, out = o['d0'], []
                for i, v in enumerate(o['y']):
                    if i:
                        d += o['dd'][i - 1]
                    if d >= dnum('2009-12-01'):
                        out.append((d, round(float(v), 2)))
                pts = dict(out)
                fresh = max(pts)
                log('FRED DFF 사본 사용 %d줄' % len(out))
            except Exception as e2:   # noqa: BLE001
                err('금리 자료 없음: %s' % e2)
                return old.get('rate'), info
    try:
        rows = nyfed('secured/sofr', (today - datetime.timedelta(days=14)).isoformat(), (today + datetime.timedelta(days=1)).isoformat())
        rows = sorted((r for r in rows if r.get('percentRate') is not None), key=lambda r: r['effectiveDate'])
        if rows:
            info['sofr'] = [rows[-1]['effectiveDate'], round(float(rows[-1]['percentRate']), 2)]
    except Exception as e:   # noqa: BLE001
        log('SOFR 못 받음(참고값이라 넘어감): %s' % e)
        if (old.get('rate') or {}).get('sofr'):
            info['sofr'] = old['rate']['sofr']
    if 'tgt' not in info and (old.get('rate') or {}).get('tgt'):
        info['tgt'] = old['rate']['tgt']
    srt = sorted(pts.items())
    rate = pack(srt)
    # 마지막으로 값이 있는 날 — 압축본은 값이 바뀐 날만 들고 있어, 새로 못 받았으면 보관본의 last 를 그대로
    rate['last'] = [dstr(fresh), pts[fresh]] if fresh is not None else (last if last else [dstr(srt[-1][0]), srt[-1][1]])
    rate.update(info)
    return rate, info


class Rate:
    def __init__(self, rate):
        self.pts = unpack(rate)
        self.d = [p[0] for p in self.pts]

    def at(self, day):
        """그날(없으면 그 전 마지막 영업일) 금리 % — 자료 첫날 전이면 첫 값"""
        import bisect
        i = bisect.bisect_right(self.d, day) - 1
        return self.pts[max(i, 0)][1]


# ─────────────────────────── 일별 종가 ───────────────────────────
def series(E, sym):
    """etfcagr 한 종목 → [(날, 종가, 그날 분배금)]"""
    s = E[sym]
    d = [s['d0']]
    for g in s['dd']:
        d.append(d[-1] + g)
    dv = {}
    for a, b in s['div']:
        dv[a] = dv.get(a, 0) + b
    return [(d[i], s['c'][i], dv.get(d[i], 0.0)) for i in range(len(d))]


def er_at(sched, day):
    """보수 이력 [[날짜, %]] → 그날 보수(소수)"""
    v = sched[0][1]
    for a, b in sched:
        if dnum(a) <= day:
            v = b
    return v / 100.0


def rows_of(E, R, lev, und, uer):
    """두 종목이 같은 앞 거래일을 가진 날만 → [(날, 날 수 g, 레버리지 총수익, 지수 총수익, 앞날 금리(소수), 기초 가격 수익)]"""
    a, b = series(E, lev), series(E, und)
    ia = {x[0]: i for i, x in enumerate(a)}
    out = []
    for j in range(1, len(b)):
        t, p = b[j][0], b[j - 1][0]
        i = ia.get(t)
        if i is None or i == 0 or a[i - 1][0] != p:
            continue
        g = t - p
        ru_px = b[j][1] / b[j - 1][1] - 1
        ru = (b[j][1] + b[j][2]) / b[j - 1][1] - 1
        rl = (a[i][1] + a[i][2]) / a[i - 1][1] - 1
        ri = ru + er_at(uer, t) * g / 365.0
        out.append((t, g, rl, ri, R.at(p) / 100.0, ru_px))
    return out


# ─────────────────────────── 모형 ───────────────────────────
def day_ret(row, L, er, s, q):
    t, g, rl, ri, rf, _ = row
    return L * ri - er * g / 365.0 - (L - 1) * rf * g / 360.0 - s * g / 360.0 - q * (L - 1) / 2.0 * ri * ri


def month(t):
    d = datetime.date.fromordinal(int(t) + EPOCH)
    return d.year * 12 + d.month - 1


def year(t):
    return datetime.date.fromordinal(int(t) + EPOCH).year


def fit(rows, L, er, use=None):
    """s·q (소수/연 · 3배 기준 계수) — 달마다 로그 오차 제곱합 최소 · 0 아래 금지 · use(row) 가 참인 날만"""
    rs = [r for r in rows if use is None or use(r)]
    months = {}
    for r in rs:
        months.setdefault(month(r[0]), []).append(r)
    groups = list(months.values())

    def solve(free, p):
        for _ in range(60):
            JtJ = [[0.0] * len(free) for _ in free]
            Jtr = [0.0] * len(free)
            for gr in groups:
                res, jac = 0.0, [0.0] * len(free)
                for r in gr:
                    x = day_ret(r, L, er, p[0], p[1])
                    if x <= -1:
                        x = -0.999999
                    res += math.log1p(r[2]) - math.log1p(x)
                    dx = [r[1] / 360.0, (L - 1) / 2.0 * r[3] * r[3]]
                    for k, f in enumerate(free):
                        jac[k] += dx[f] / (1 + x)          # x = … − s·g/360 − q·c·r² 이라 d(−log(1+x))/dp = +dx/(1+x)
                for k in range(len(free)):
                    Jtr[k] += jac[k] * res
                    for m in range(len(free)):
                        JtJ[k][m] += jac[k] * jac[m]
            # res(p + δ) ≈ res + J·δ → 최소: (JᵀJ)δ = −Jᵀres
            if len(free) == 1:
                step = [-Jtr[0] / JtJ[0][0]]
            else:
                det = JtJ[0][0] * JtJ[1][1] - JtJ[0][1] * JtJ[1][0]
                step = [-(JtJ[1][1] * Jtr[0] - JtJ[0][1] * Jtr[1]) / det, -(JtJ[0][0] * Jtr[1] - JtJ[1][0] * Jtr[0]) / det]
            for k, f in enumerate(free):
                p[f] += step[k]
            if max(abs(x) for x in step) < 1e-12:
                break
        return p

    p = solve([0, 1], [0.0, 0.0])
    if p[0] < 0 and p[1] < 0:
        return [0.0, 0.0]
    if p[0] < 0:
        p = solve([1], [0.0, max(p[1], 0.0)])
    elif p[1] < 0:
        p = solve([0], [max(p[0], 0.0), 0.0])
    return [max(p[0], 0.0), max(p[1], 0.0)]


def logsum(rows, f):
    return sum(math.log1p(max(f(r), -0.999999)) for r in rows)


def validate(rows, L, er, s, q):
    """해마다 실제·모형·비용 없음 · LOYO · 1년 보유 구간 오차 분포"""
    yrs = sorted(set(year(r[0]) for r in rows))
    by = {y: [r for r in rows if year(r[0]) == y] for y in yrs}
    table, loyo = [], []
    for y in yrs:
        rr = by[y]
        act = logsum(rr, lambda r: r[2])
        mod = logsum(rr, lambda r: day_ret(r, L, er, s, q))
        base = logsum(rr, lambda r: day_ret(r, L, er, 0, 0))
        und = logsum(rr, lambda r: r[5])
        vol = sd([math.log1p(r[5]) for r in rr]) * math.sqrt(252) * 100 if len(rr) > 20 else None
        ps = fit(rows, L, er, use=lambda r, y=y: year(r[0]) != y)
        lo = logsum(rr, lambda r: day_ret(r, L, er, ps[0], ps[1]))
        loyo.append((act - lo) * 100)
        table.append([y, r2(math.expm1(und) * 100), r2(vol, 1), r2(math.expm1(act) * 100), r2(math.expm1(mod) * 100), r2((act - mod) * 100), len(rr)])
    # 날마다 시작한 252거래일 보유 구간: 로그 오차(실제 − 모형) 의 절댓값 분포
    cum = [0.0]
    for r in rows:
        cum.append(cum[-1] + math.log1p(r[2]) - math.log1p(max(day_ret(r, L, er, s, q), -0.999999)))
    win = sorted(abs(cum[i + 252] - cum[i]) * 100 for i in range(len(rows) - 252 + 1)) if len(rows) > 300 else []
    pc = lambda a, x: a[min(len(a) - 1, int(round(x * (len(a) - 1))))] if a else None
    tot_act = logsum(rows, lambda r: r[2])
    tot_mod = logsum(rows, lambda r: day_ret(r, L, er, s, q))
    tot_base = logsum(rows, lambda r: day_ret(r, L, er, 0, 0))
    yrs_n = len(rows) / 252.0
    return {
        'years': table,
        'loyo': {'mae': r2(sum(abs(x) for x in loyo) / len(loyo)), 'rmse': r2(math.sqrt(sum(x * x for x in loyo) / len(loyo))), 'max': r2(max(abs(x) for x in loyo))},
        'win1y': {'n': len(win), 'p50': r2(pc(win, .5)), 'p90': r2(pc(win, .9)), 'p95': r2(pc(win, .95)), 'max': r2(win[-1] if win else None)},
        'mult': {'act': r2(math.exp(tot_act), 1), 'mod': r2(math.exp(tot_mod), 1), 'base': r2(math.exp(tot_base), 1),
                 'cagr_act': r2((math.exp(tot_act / yrs_n) - 1) * 100), 'cagr_mod': r2((math.exp(tot_mod / yrs_n) - 1) * 100), 'cagr_base': r2((math.exp(tot_base / yrs_n) - 1) * 100),
                 'err_yr': r2((tot_act - tot_mod) / yrs_n * 100, 3)},
    }


def sd(a):
    if len(a) < 2:
        return 0.0
    m = sum(a) / len(a)
    return math.sqrt(sum((x - m) ** 2 for x in a) / (len(a) - 1))


# ─────────────────────────── 지금 값 ───────────────────────────
def trail_yield(sr, last_day):
    """최근 365일 분배금 합 ÷ 마지막 종가 (%)"""
    tot = sum(dv for d, c, dv in sr if last_day - 365 < d <= last_day)
    return r2(tot / sr[-1][1] * 100, 2)


def vol_of(sr, n):
    """마지막 n 거래일 가격 로그 수익률 연 변동성 % (n=None → 전체)"""
    px = [c for _, c, _ in sr]
    lr = [math.log(px[i] / px[i - 1]) for i in range(1, len(px))]
    if n:
        if len(lr) < n:
            return None
        lr = lr[-n:]
    return r2(sd(lr) * math.sqrt(252) * 100, 1)


def shape_of(sr, n=400):
    """기초 ETF 하루 로그 수익률을 평균 0 · 표준편차 1 로 맞춘 분포의 분위수 n 개((i + 0.5)/n) — 화면 '실제 하루 움직임 모양' 뽑기용
    · 첨도(정규 = 3) 도 함께"""
    px = [c for _, c, _ in sr]
    lr = [math.log(px[i] / px[i - 1]) for i in range(1, len(px))]
    m, v = sum(lr) / len(lr), sd(lr)
    z = sorted((x - m) / v for x in lr)
    k = sum(x ** 4 for x in z) / len(z)
    qs = []
    for i in range(n):
        u = (i + 0.5) / n * (len(z) - 1)
        a, f = int(u), u - int(u)
        qs.append(round(z[a] + (z[min(a + 1, len(z) - 1)] - z[a]) * f, 3))
    # 분위수만 뽑으면 표준편차가 1 보다 조금 작아짐(꼬리 끝이 잘림) → 화면이 뽑은 뒤 다시 맞추므로 그대로 둠
    return {'q': qs, 'kurt': round(k, 2), 'n': len(z), 'min': round(z[0], 2), 'max': round(z[-1], 2)}


def chg_of(sr, n):
    if len(sr) <= n:
        return None
    return r2((sr[-1][1] / sr[-1 - n][1] - 1) * 100, 1)


def main():
    t0 = time.time()
    old = {}
    if os.path.exists(OUT):
        try:
            old = json.load(open(OUT, encoding='utf-8'))
        except Exception as e:   # noqa: BLE001
            err('보관본 읽기 실패: %s' % e)
    rate, info = update_rate(old)
    if not rate:
        err('금리 없음 — 쓰지 않음')
        return 1
    R = Rate(rate)
    E = json.load(open(ETF, encoding='utf-8'))['series']
    out = {'v': 1, 'updated': None, 'rate': rate, 'p': {}, 'order': [p['k'] for p in PRODUCTS], 'errs': []}
    for P in PRODUCTS:
        if P['sym'] not in E or P['und'] not in E:
            err('%s/%s 일봉 없음' % (P['sym'], P['und']))
            if (old.get('p') or {}).get(P['k']):
                out['p'][P['k']] = old['p'][P['k']]
            continue
        rows = rows_of(E, R, P['sym'], P['und'], P['uer'])
        er = P['er'] / 100.0
        s, q = fit(rows, P['L'], er)
        s, q = round(s * 100, 3) / 100.0, round(q, 4)   # 화면이 쓰는 값(반올림) 그대로 검증
        V = validate(rows, P['L'], er, s, q)
        sl, su = series(E, P['sym']), series(E, P['und'])
        last = min(sl[-1][0], su[-1][0])
        o = {k: P[k] for k in ('sym', 'und', 'L', 'full', 'idx', 'idx_en', 'und_full', 'er', 'er_gross', 'er_asof', 'er_src', 'uer', 'uer_src', 'swap') if k in P}
        if P.get('note'):
            o['note'] = P['note']
        o['fit'] = {'s': round(s * 100, 3), 'q': q, 'from': dstr(rows[0][0]), 'to': dstr(rows[-1][0]), 'n': len(rows)}
        o.update(V)
        o['last'] = {'d': dstr(last), 'lev': sl[-1][1] if sl[-1][0] == last else None, 'und': su[-1][1] if su[-1][0] == last else None}
        for k2, srr in (('lev', sl), ('und', su)):
            if o['last'][k2] is None:
                o['last'][k2] = [c for d, c, _ in srr if d <= last][-1]
        o['yld'] = {'und': trail_yield(su, last), 'lev': trail_yield(sl, last)}
        o['vol'] = {'1y': vol_of(su, 252), '3y': vol_of(su, 756), '5y': vol_of(su, 1260), 'all': vol_of([x for x in su if x[0] >= rows[0][0] - 1], None)}
        o['chg'] = {'1y': chg_of(su, 252), '3y': chg_of(su, 756), '5y': chg_of(su, 1260)}
        o['shape'] = shape_of([x for x in su if x[0] >= rows[0][0] - 1])
        out['p'][P['k']] = o
        log('%s: s %.3f%% · q %.4f · 상장 이후 실제 ×%s · 모형 ×%s · 보수·이자만 뺀 3배 ×%s · LOYO 해마다 |오차| 평균 %s%%p(최대 %s) · 1년 구간 오차 중앙 %s · 95%% %s%%p'
            % (P['sym'], s * 100, q, V['mult']['act'], V['mult']['mod'], V['mult']['base'], V['loyo']['mae'], V['loyo']['max'], V['win1y']['p50'], V['win1y']['p95']))
    # 2배 확인(QLD · SSO) — 같은 식으로 맞춘 q(3배 기준 계수)가 3배와 비슷하면 '마찰 ∝ (L − 1)' 이 맞음
    chk = []
    for C in CHECK2X:
        try:
            r0 = R.d[0] + 14   # 금리 자료(2009-12~) 안의 날만 — 2006년 상장이라 그 전은 금리를 모름
            rows2 = [r for r in rows_of(E, R, C['sym'], C['und'], C['uer']) if r[0] >= r0]
            s2, q2 = fit(rows2, C['L'], C['er'] / 100.0)
            chk.append({'sym': C['sym'], 'idx': C['idx'], 'L': C['L'], 'q': r2(q2, 4), 's': r2(s2 * 100, 3), 'from': dstr(rows2[0][0]), 'to': dstr(rows2[-1][0])})
            log('%s(2배) q %.4f(3배 기준 계수 · 실제 하루 계수 %.4f) · s %.3f%%' % (C['sym'], q2, q2 * (C['L'] - 1) / 2.0, s2 * 100))
        except Exception as e:   # noqa: BLE001
            log('%s 확인 못 함(참고값): %s' % (C['sym'], e))
    if chk:
        out['check2x'] = chk
    elif old.get('check2x'):
        out['check2x'] = old['check2x']
    out['errs'] = ERRS[:]
    sig = lambda d: json.dumps({k: v for k, v in d.items() if k not in ('updated', 'errs')}, sort_keys=True, ensure_ascii=False)
    if old and sig(old) == sig(out):
        log('변경 없음 — 쓰지 않음 · %.0f초' % (time.time() - t0))
        return 0
    out['updated'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    log('저장 %s (%.0fKB) · %.0f초 · 오류 %d' % (os.path.relpath(OUT, ROOT), os.path.getsize(OUT) / 1024, time.time() - t0, len(ERRS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
