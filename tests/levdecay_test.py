#!/usr/bin/env python3
"""[LEVDECAY] 레버리지 ETF 변동성 잠식 — scripts/update_levdecay.py 함수 시험 + data/levdecay.json 자료 검사
+ 화면 엔진(LDE)과 같은 계산을 파이썬으로 따로 짠 기준 계산(ref_*) — tests/run_regression.py 가 화면 값과 맞춰 봄

  python3 tests/levdecay_test.py            # 함수 + 자료
  python3 tests/levdecay_test.py --no-data  # 함수만

자료 검사는 '같은 etfcagr·금리로 다시 맞추면 같은 값인가'와 '모형이 실제와 충분히 맞는가'를 봄 · 늦은 자료는 경고(WARN)만 — 실패는 커밋을 막음(Actions)."""
import contextlib, datetime, io, json, math, os, random, sys, tempfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import update_levdecay as U   # noqa: E402

OK, BAD, WARN = [], [], []
M32 = 0xFFFFFFFF


def ck(c, msg):
    (OK if c else BAD).append(msg)
    if not c:
        print('  실패:', msg)


def warn(msg):
    WARN.append(msg)
    print('  WARN', msg)


STALE = [False]      # etfcagr.json 이 levdecay.json 보다 나중에 갱신됨(시세 봇 21시 → 이 자료 22시 UTC 사이) — 마지막 종가가 1센트 안팎 정정되면 다시 맞춘 값이 저장값과 조금 다름


def ck_same(strict, loose, msg):
    """'같은 자료면 같은 값' 검사 — 시세가 더 새것이면 크게 다를 때만 실패(조금 다름은 경고: 다음 갱신 때 맞춰짐)"""
    if strict or not STALE[0]:
        ck(strict, msg)
    else:
        ck(loose, msg + ' (시세가 더 새것 — 너그러운 기준)')
        warn(msg + ' — 시세가 더 새것이라 조금 다름')


def near(a, b, tol):
    return a is not None and b is not None and abs(a - b) <= tol


# ─────────────────────────── 화면 엔진과 같은 기준 계산 (JS LDE 를 보지 않고 규칙대로) ───────────────────────────
UNIT = {'d': 1, 'm': 21, 'y': 252}


def mulberry(a):
    st = [a & M32]

    def f():
        a2 = (st[0] + 0x6D2B79F5) & M32
        st[0] = a2
        t = ((a2 ^ (a2 >> 15)) * (1 | a2)) & M32
        t = ((t + (((t ^ (t >> 7)) * (61 | t)) & M32)) & M32) ^ t
        return ((t ^ (t >> 14)) & M32) / 4294967296.0
    return f


def ref_rng(seed, m):
    return mulberry((((seed & M32) * 2654435761) & M32) ^ (((m + 1) * 40503) & M32))


def ref_normal(rnd):
    u = rnd()
    while u <= 1e-12:
        u = rnd()
    return math.sqrt(-2 * math.log(u)) * math.cos(2 * math.pi * rnd())


def ref_draw(rnd, dk, Q):
    if dk == 't':
        z = ref_normal(rnd)
        u1, u2 = rnd(), rnd()
        while u1 <= 1e-12:
            u1 = rnd()
        while u2 <= 1e-12:
            u2 = rnd()
        return z / math.sqrt(-2 * math.log(u1 * u2) / 4) * math.sqrt(0.5)
    if dk == 'e' and Q and len(Q) > 1:
        p = rnd() * len(Q) - 0.5
        if p <= 0:
            return Q[0]
        if p >= len(Q) - 1:
            return Q[-1]
        i = int(math.floor(p))
        return Q[i] + (Q[i + 1] - Q[i]) * (p - i)
    return ref_normal(rnd)


def ref_days(sg):
    return max(1, int(math.floor(sg['n'] * UNIT.get(sg['u'], 1) + 0.5)))


def ref_path(segs, rnd, dk, Q, ex):
    out = []
    for sg in segs:
        n = ref_days(sg)
        if sg['k'] == 'a':
            out += [sg['up'] / 100.0 if j % 2 == 0 else -sg['dn'] / 100.0 for j in range(n)]
            continue
        z = [0.0] * n
        m = 0.0
        for j in range(n):
            z[j] = ref_draw(rnd, dk, Q)
            m += z[j]
        if ex:
            m /= n
            v = 0.0
            for j in range(n):
                v += (z[j] - m) * (z[j] - m)
            v = math.sqrt(v / n)
            z = [(x - m) / v if v > 0 else 0.0 for x in z]
        mu, sd = math.log(1 + sg['R'] / 100.0) / n, sg['vol'] / 100.0 / math.sqrt(252)
        out += [math.expm1(mu + sd * x) for x in z]
    return out


def ref_sim(t, r, L, er, uer, s, q, rf, yU=0.0, dv=None, dist=0.0, f=None):
    """하루 계산 — 화면 LDE.sim 과 같은 규칙: 지수 r = 기초 + (분배 + 기초 보수)·g/365 ·
    R = L·r − 보수·g/365 − (L−1)·금리·g/360 − s·g/360 − q·(L−1)/2·r² · 가격 = 총수익 − 분배·g/365 · R ≤ −1 이면 그 뒤 0"""
    f = f or {}
    on = lambda k: f.get(k, 1) != 0
    N = len(r)
    nav, px, und, utr = [1.0], [1.0], [1.0], [1.0]
    dead, qe = 0, q * max(0.0, L - 1) / 2.0
    for i in range(1, N + 1):
        g = t[i] - t[i - 1]
        ru = r[i - 1]
        dvi = dv[i - 1] if dv is not None else yU / 100.0 * g / 365.0
        ri = ru + ((dvi + uer / 100.0 * g / 365.0) if on('div') else 0.0)
        rfi = rf if isinstance(rf, (int, float)) else rf[i - 1]
        R = L * ri - (er / 100.0 * g / 365.0 if on('er') else 0.0) - ((L - 1) * rfi / 100.0 * g / 360.0 if on('rf') else 0.0) \
            - (s / 100.0 * g / 360.0 if on('s') else 0.0) - (qe * ri * ri if on('q') else 0.0)
        if dead or R <= -1:
            dead = dead or i
            nav.append(0.0)
            px.append(0.0)
        else:
            nav.append(nav[-1] * (1 + R))
            px.append(px[-1] * max(0.0, 1 + R - (dist / 100.0 * g / 365.0 if on('dist') else 0.0)))
        und.append(und[-1] * (1 + ru))
        utr.append(utr[-1] * (1 + ru + dvi))
    return {'nav': nav, 'px': px, 'und': und, 'utr': utr, 'dead': dead}


def ref_hol(y):
    """미국 정규 휴장일(날 수 집합) — 새해(토요일이면 대체 없음) · 마틴 루서 킹 · 대통령의 날 · 성금요일 · 메모리얼 · 준틴스(2022~) · 독립기념일 · 노동절 · 추수감사절 · 성탄절"""
    D = lambda m, d: datetime.date(y, m, d)
    o = set()

    def fix(dt, ny=False):
        if dt.weekday() == 5:
            if not ny:
                o.add(dt - datetime.timedelta(days=1))
        elif dt.weekday() == 6:
            o.add(dt + datetime.timedelta(days=1))
        else:
            o.add(dt)

    def nth(m, wd, n):   # wd: 월=0
        d = D(m, 1)
        d += datetime.timedelta(days=(wd - d.weekday()) % 7)
        return d + datetime.timedelta(days=7 * (n - 1))

    def last(m, wd):
        d = D(m + 1, 1) - datetime.timedelta(days=1)   # 5월만 씀
        return d - datetime.timedelta(days=(d.weekday() - wd) % 7)
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l2 = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l2) // 451
    easter = D((h + l2 - 7 * m + 114) // 31, (h + l2 - 7 * m + 114) % 31 + 1)
    fix(D(1, 1), True)
    o |= {nth(1, 0, 3), nth(2, 0, 3), easter - datetime.timedelta(days=2), last(5, 0), nth(9, 0, 1), nth(11, 3, 4)}
    if y >= 2022:
        fix(D(6, 19))
    fix(D(7, 4))
    fix(D(12, 25))
    return {x.toordinal() - U.EPOCH for x in o}


def ref_cal(t0, N):
    t, n, cache = [t0], t0, {}
    while len(t) <= N:
        n += 1
        dt = datetime.date.fromordinal(n + U.EPOCH)
        if dt.weekday() >= 5:
            continue
        if dt.year not in cache:
            cache[dt.year] = ref_hol(dt.year)
        if n in cache[dt.year]:
            continue
        t.append(n)
    return t


# ─────────────────────────── 함수 시험 ───────────────────────────
def functions():
    print('[함수]')
    # 1. 금리 압축·풀기
    pts = [(10, 1.0), (11, 1.0), (12, 1.5), (15, 1.5), (16, 1.0)]
    pk = U.pack(pts)
    ck(pk == {'d0': 10, 'dd': [2, 4], 'v': [1.0, 1.5, 1.0]}, '금리 압축 = 값이 바뀌는 날만 %s' % pk)
    ck(U.unpack(pk) == [(10, 1.0), (12, 1.5), (16, 1.0)], '금리 풀기')
    R = U.Rate(pk)
    ck([R.at(x) for x in (5, 10, 11, 12, 14, 16, 99)] == [1.0, 1.0, 1.0, 1.5, 1.5, 1.0, 1.0], '금리: 그날(없으면 그 전 마지막) · 첫날 전 = 첫 값')
    # 2. 보수 이력
    sch = [['2000-01-01', 0.46], ['2021-07-30', 0.43]]
    ck(U.er_at(sch, U.dnum('2021-07-29')) == 0.0046 and U.er_at(sch, U.dnum('2021-07-30')) == 0.0043 and U.er_at(sch, U.dnum('1999-01-01')) == 0.0046, '보수 이력 경계(바뀐 날부터 새 값)')
    # 3. 일별 행 — 두 종목 앞 거래일이 같은 날만 · 분배금 · 기초 보수 · 앞날 금리
    d0 = U.dnum('2020-01-06')
    E = {'LEV': {'d0': d0, 'dd': [1, 1, 2, 1], 'c': [10, 11, 10, 12, 12.5], 'div': [[d0 + 4, 0.1]]},
         'UND': {'d0': d0, 'dd': [1, 1, 1, 1, 1], 'c': [100, 101, 100, 102, 103, 104], 'div': [[d0 + 1, 0.5]]}}
    E['LEV']['div'] = [[d0 + 5, 0.1]]
    Rt = U.Rate(U.pack([(d0 - 5, 2.0), (d0 + 1, 3.0)]))
    rows = U.rows_of(E, Rt, 'LEV', 'UND', [['2000-01-01', 0.365]])
    ck([r[0] - d0 for r in rows] == [1, 2, 5], '일별 행: 레버리지 빈 날(d0+3)의 앞뒤 구간은 뺌 %s' % [r[0] - d0 for r in rows])
    r1 = rows[0]
    ck(near(r1[2], 0.1, 1e-12) and near(r1[3], (101 + 0.5) / 100 - 1 + 0.00365 * 1 / 365, 1e-12) and near(r1[4], 0.02, 1e-12) and near(r1[5], 0.01, 1e-12),
       '일별 행: 레버리지 총수익 · 지수 = 기초 총수익 + 보수 · 앞날 금리 · 기초 가격 수익 %s' % (r1,))
    ck(near(rows[1][4], 0.03, 1e-12) and near(rows[2][2], (12.5 + 0.1) / 12 - 1, 1e-12), '일별 행: 금리 바뀐 다음 날 · 레버리지 분배금 포함')
    # 4. 하루 식
    row = (0, 3, 0.0, 0.02, 0.04, 0.0)
    exp = 3 * 0.02 - 0.0078 * 3 / 365 - 2 * 0.04 * 3 / 360 - 0.002 * 3 / 360 - 0.3 * 0.02 ** 2
    ck(near(U.day_ret(row, 3, 0.0078, 0.002, 0.3), exp, 1e-15), '하루 식(월요일 3일치 보수·이자)')
    ck(near(U.day_ret(row, 2, 0.0078, 0.0, 0.3), 2 * 0.02 - 0.0078 * 3 / 365 - 0.04 * 3 / 360 - 0.3 * 0.5 * 0.02 ** 2, 1e-15), '하루 식: 2배면 마찰 (L−1)/2')
    # 5. 맞추기 — 알고 있는 s·q 로 만든 자료에서 되찾기
    rnd = random.Random(7)
    t, out = U.dnum('2010-01-04'), []
    for i in range(4000):
        g = 3 if i % 5 == 0 else 1
        t += g
        ri = rnd.gauss(0.0005, 0.005 if (i // 21) % 2 else 0.03)   # 달마다 변동성이 바뀌어야 상수(s)와 제곱(q)이 갈림 — 실제 자료도 2017(낮음)·2020(높음)처럼 바뀜
        rf = 0.02 if i < 2000 else 0.05
        base = (t, g, 0.0, ri, rf, ri)
        rl = U.day_ret(base, 3, 0.008, 0.004, 0.3) + rnd.gauss(0, 0.0005)
        out.append((t, g, rl, ri, rf, ri))
    s, q = U.fit(out, 3, 0.008)
    ck(near(s, 0.004, 0.002) and near(q, 0.3, 0.06), '맞추기: 만든 s 0.4%%·q 0.3 되찾음 (%.4f%% · %.3f)' % (s * 100, q))
    out0 = [(x[0], x[1], U.day_ret(x, 3, 0.008, 0.0, 0.0) - 0.000002, x[3], x[4], x[5]) for x in out]
    s0, q0 = U.fit(out0, 3, 0.008)
    ck(s0 >= 0 and q0 >= 0 and (s0 > 0 or q0 > 0), '맞추기: 0 아래로 안 내림 (%.5f · %.4f)' % (s0, q0))
    out1 = [(x[0], x[1], U.day_ret(x, 3, 0.008, 0.0, 0.0) + 0.00001, x[3], x[4], x[5]) for x in out]
    ck(U.fit(out1, 3, 0.008) == [0.0, 0.0], '맞추기: 모형보다 실제가 나으면 둘 다 0')
    out2 = [(x[0], x[1], U.day_ret(x, 3, 0.008, -0.03, 0.02), x[3], x[4], x[5]) for x in out]   # s 만 크게 음수 → s = 0 으로 두고 q 만 다시 맞추면 q 도 음수가 됨
    p2 = U.fit(out2, 3, 0.008)
    ck(p2 == [0.0, 0.0] or (p2[0] == 0.0 and p2[1] >= 0), '맞추기: 한쪽을 0 으로 두고 다시 맞춘 값도 0 아래로 안 내림 %s' % p2)
    # 6. 검증 표 — 실제 = 모형이면 차이 0
    exact = [(x[0], x[1], U.day_ret(x, 3, 0.008, 0.004, 0.3), x[3], x[4], x[5]) for x in out]
    V = U.validate(exact, 3, 0.008, 0.004, 0.3)
    ck(all(abs(y[5]) < 1e-6 for y in V['years']) and V['win1y']['max'] < 1e-6 and abs(V['mult']['err_yr']) < 1e-6, '검증: 실제 = 모형이면 해마다·1년 구간 차이 0')
    ck(V['loyo']['mae'] < 0.05, '검증: LOYO 도 거의 0 (%s)' % V['loyo'])
    ck([y[0] for y in V['years']] == sorted(set(datetime.date.fromordinal(x[0] + U.EPOCH).year for x in out)), '검증: 연도 줄 = 자료의 연도')
    # 7. 모양 분위수
    rnd2 = random.Random(3)
    px, c = [100.0], 100.0
    for _ in range(5000):
        c *= math.exp(rnd2.gauss(0, 0.01))
        px.append(c)
    sh = U.shape_of([(i, v, 0.0) for i, v in enumerate(px)])
    ck(len(sh['q']) == 400 and all(a <= b for a, b in zip(sh['q'], sh['q'][1:])), '모양: 400개 · 오름차순')
    ck(2.6 < sh['kurt'] < 3.4 and abs(sh['q'][200] + sh['q'][199]) < 0.1, '모양: 정규 표본이면 첨도 ≈ 3 · 가운데 대칭 (%s)' % sh['kurt'])
    # 8. 지금 값
    sr = [(d0 + i, 10.0, 0.0) for i in range(400)]
    sr[-10] = (sr[-10][0], 10.0, 0.25)
    sr[-370] = (sr[-370][0], 10.0, 9.0)
    ck(U.trail_yield(sr, sr[-1][0]) == 2.5, '분배 수익률: 최근 365일만 ÷ 마지막 종가')
    ck(U.vol_of([(i, 100 * math.exp(0.01 * (i % 2)), 0) for i in range(300)], 252) == round(math.sqrt(252 * 1e-4 / 251) * math.sqrt(252) * 100, 1), '실현 변동성: 하루 ±1% 번갈아 → 연 약 15.9%')
    ck(U.chg_of([(i, 100 + i, 0) for i in range(300)], 252) == round((399 / 147 - 1) * 100, 1), '최근 n거래일 변화')
    # 9. 금리 받기 — 보관본 + 새 값 이어 붙이기 · 실패하면 보관본 그대로 · 보관본도 없으면 DFF 사본
    old = {'rate': dict(U.pack([(U.dnum('2026-01-02'), 3.5), (U.dnum('2026-02-02'), 3.6)]), last=['2026-03-02', 3.6])}
    got = {'rows': [{'effectiveDate': '2026-02-27', 'percentRate': 3.6, 'targetRateFrom': 3.5, 'targetRateTo': 3.75},
                    {'effectiveDate': '2026-03-02', 'percentRate': 3.61, 'targetRateFrom': 3.5, 'targetRateTo': 3.75},
                    {'effectiveDate': '2026-03-03', 'percentRate': 3.64, 'targetRateFrom': 3.5, 'targetRateTo': 3.75}]}
    keep_nyfed, keep_ffc = U.nyfed, U.FFC

    def fake(path, a, b):
        if 'sofr' in path:
            return [{'effectiveDate': '2026-03-03', 'percentRate': 3.66}]
        if got.get('fail'):
            raise RuntimeError('막힘')
        return got['rows']
    try:
        U.nyfed = fake
        with contextlib.redirect_stdout(io.StringIO()):
            rate, info = U.update_rate(old)
        pts2 = U.unpack(rate)
        ck(pts2[0] == (U.dnum('2026-01-02'), 3.5) and pts2[-1] == (U.dnum('2026-03-03'), 3.64) and rate['last'] == ['2026-03-03', 3.64]
           and rate['tgt'] == ['2026-03-03', 3.5, 3.75] and rate['sofr'] == ['2026-03-03', 3.66], '금리 받기: 보관본 + 새 값 · 목표 범위 · SOFR %s' % rate)
        ck(U.Rate(rate).at(U.dnum('2026-03-02')) == 3.61 and U.Rate(rate).at(U.dnum('2026-02-26')) == 3.6, '금리 받기: 다시 받은 기간은 새 값')
        got['fail'] = True
        n0 = len(U.ERRS)
        with contextlib.redirect_stdout(io.StringIO()):
            rate2, _ = U.update_rate(old)
        ck(U.unpack(rate2) == U.unpack(old['rate']) and rate2['last'] == ['2026-03-02', 3.6] and len(U.ERRS) == n0 + 1, '금리 받기 실패: 보관본 그대로 + 오류 기록')
        with tempfile.TemporaryDirectory() as td:
            fp = os.path.join(td, 'ff.json')
            json.dump({'d0': U.dnum('2009-11-28'), 'dd': [1, 1, 1, 1], 'y': [0.1, 0.12, 0.11, 0.11, 0.13]}, open(fp, 'w'))
            U.FFC = fp
            with contextlib.redirect_stdout(io.StringIO()):
                rate3, _ = U.update_rate({})
            ck(U.unpack(rate3) == [(U.dnum('2009-12-01'), 0.11), (U.dnum('2009-12-02'), 0.13)] and rate3['last'] == ['2009-12-02', 0.13], '금리: 보관본도 없고 못 받으면 DFF 사본(2009-12~) %s' % U.unpack(rate3))
        U.ERRS[:] = U.ERRS[:n0]
    finally:
        U.nyfed, U.FFC = keep_nyfed, keep_ffc
    # 10. 기준 계산(화면 엔진과 같은 규칙) 자체 확인
    rr = ref_rng(1, 0)
    a = [rr() for _ in range(3)]
    ck(all(0 <= x < 1 for x in a) and len(set(a)) == 3 and ref_rng(1, 0)() == a[0] and ref_rng(1, 1)() != a[0], '기준 난수: 씨앗·경로 번호로 같은 값')
    p1 = ref_path([{'k': 'v', 'n': 1, 'u': 'y', 'R': 10, 'vol': 30}], ref_rng(5, 0), 'n', None, 1)
    lr = [math.log1p(x) for x in p1]
    mu = sum(lr) / len(lr)
    ck(len(p1) == 252 and near(sum(lr), math.log(1.1), 1e-9) and near(math.sqrt(sum((x - mu) ** 2 for x in lr) / len(lr)) * math.sqrt(252), 0.30, 1e-9), '기준 경로: 정확히 맞춤 = 변화율·연 변동성 그대로')
    p2 = ref_path([{'k': 'a', 'n': 4, 'u': 'd', 'up': 2, 'dn': 1}], None, 'n', None, 1)
    ck(p2 == [0.02, -0.01, 0.02, -0.01], '기준 경로: 매일 번갈아')
    t4 = ref_cal(U.dnum('2026-12-23'), 6)
    ck([U.dstr(x) for x in t4] == ['2026-12-23', '2026-12-24', '2026-12-28', '2026-12-29', '2026-12-30', '2026-12-31', '2027-01-04'], '기준 달력: 성탄절(금)·주말·새해 %s' % [U.dstr(x) for x in t4])
    h27 = sorted(U.dstr(x) for x in ref_hol(2027))
    ck(h27 == ['2027-01-01', '2027-01-18', '2027-02-15', '2027-03-26', '2027-05-31', '2027-06-18', '2027-07-05', '2027-09-06', '2027-11-25', '2027-12-24'], '기준 휴장일 2027(NYSE 발표와 같음) %s' % h27)
    x = ref_sim([0, 1, 4], [0.1, -0.05], 3, 0.78, 0.18, 0.2, 0.3, 4.0, yU=0.5, dist=1.0)
    g1 = 0.1 + (0.5 + 0.18) / 100 / 365
    R1 = 3 * g1 - 0.0078 / 365 - 2 * 0.04 / 360 - 0.002 / 360 - 0.3 * g1 * g1
    ck(near(x['nav'][1], 1 + R1, 1e-15) and near(x['px'][1], 1 + R1 - 0.01 / 365, 1e-15), '기준 하루 계산 1일째')
    ck(ref_sim([0, 1], [-0.34], 3, 0, 0, 0, 0, 0)['dead'] == 1 and ref_sim([0, 1, 2], [-0.34, 0.5], 3, 0, 0, 0, 0, 0)['nav'] == [1.0, 0.0, 0.0], '기준: 하루 −34% 면 3배는 0 · 그 뒤로도 0')


# ─────────────────────────── 자료 검사 ───────────────────────────
def data():
    print('[자료]')
    d = json.load(open(U.OUT, encoding='utf-8'))
    EJ = json.load(open(U.ETF, encoding='utf-8'))
    E = EJ['series']
    STALE[0] = (EJ.get('updated') or '') > d['updated']
    ck(d.get('v') == 1 and d.get('order') == ['tqqq', 'soxl'] and set(d['p']) == {'tqqq', 'soxl'}, '형식·상품 둘')
    ck(not d.get('errs'), '갱신 오류 없음 %s' % d.get('errs'))
    upd = datetime.datetime.fromisoformat(d['updated'].replace('Z', '+00:00'))
    age = (datetime.datetime.now(datetime.timezone.utc) - upd).days
    if age > 4:
        warn('levdecay.json 이 %d일 전 것' % age)
    # 금리
    rt = d['rate']
    pts = U.unpack(rt)
    ck(len(pts) > 300 and all(a[0] < b[0] for a, b in zip(pts, pts[1:])) and all(0 <= v <= 25 for _, v in pts), '금리: 날짜 순 · 0~25%%')
    ck(U.dstr(pts[0][0]) <= '2010-01-04', '금리: 2010년 전부터 (%s)' % U.dstr(pts[0][0]))
    ck(U.Rate(rt).at(U.dnum(rt['last'][0])) == rt['last'][1] and rt['last'][0] >= U.dstr(pts[-1][0]), '금리: 마지막 값 = 그날 금리')
    lag = (datetime.date.today() - datetime.date.fromisoformat(rt['last'][0])).days
    if lag > 10:
        warn('EFFR 마지막 %s (%d일 전)' % (rt['last'][0], lag))
    if rt.get('tgt'):
        ck(rt['tgt'][0] != rt['last'][0] or rt['tgt'][1] - 0.05 <= rt['last'][1] <= rt['tgt'][2] + 0.05, 'EFFR %s 가 그날 목표 범위 %s 안' % (rt['last'], rt['tgt']))
    R = U.Rate(rt)
    for P in U.PRODUCTS:
        k = P['k']
        v = d['p'][k]
        f = v['fit']
        ck(v['er'] == P['er'] and v['L'] == P['L'] and v['uer'] == P['uer'], '%s 보수·배수·기초 보수 = 스크립트 표' % k)
        ck(0 <= f['s'] <= 3 and 0 <= f['q'] <= 2 and f['n'] > 3500 and f['from'] < '2010-04-01', '%s 맞춘 값 범위 s %s · q %s · %d일 · %s~' % (k, f['s'], f['q'], f['n'], f['from']))
        # 같은 자료로 다시 맞추면 같은 값(맞춘 끝날까지)
        if P['sym'] in E and P['und'] in E:
            rows = [r for r in U.rows_of(E, R, P['sym'], P['und'], P['uer']) if r[0] <= U.dnum(f['to'])]
            ck(len(rows) == f['n'] and U.dstr(rows[0][0]) == f['from'], '%s 일별 행 수·첫날 = 저장값' % k)
            s, q = U.fit(rows, P['L'], P['er'] / 100.0)
            ck_same(near(s * 100, f['s'], 0.0006) and near(q, f['q'], 0.00006), near(s * 100, f['s'], 0.1) and near(q, f['q'], 0.03), '%s 다시 맞춘 s·q = 저장값 (%.4f%% · %.5f)' % (k, s * 100, q))
            V = U.validate(rows, P['L'], P['er'] / 100.0, f['s'] / 100.0, f['q'])
            rel = lambda a, b: near(a / b, 1, 0.03)
            ck_same(near(V['mult']['act'], v['mult']['act'], 0.06) and near(V['mult']['mod'], v['mult']['mod'], 0.06) and V['years'] == v['years'],
                    rel(V['mult']['act'], v['mult']['act']) and rel(V['mult']['mod'], v['mult']['mod']) and len(V['years']) == len(v['years']), '%s 다시 계산한 배수·해마다 표 = 저장값' % k)
            ck(v['last']['d'] >= f['to'], '%s 지금 값 날짜 %s ≥ 맞춘 끝날 %s' % (k, v['last']['d'], f['to']))
        # 정확도
        ck(abs(math.log(v['mult']['act'] / v['mult']['mod'])) < 0.15, '%s 상장 이후 실제 ×%s · 모형 ×%s (15%% 안)' % (k, v['mult']['act'], v['mult']['mod']))
        ck(v['mult']['base'] > v['mult']['act'], '%s 보수·이자만 뺀 3배가 실제보다 큼(마찰이 있음)' % k)
        ck(v['loyo']['mae'] < 1.5 and v['loyo']['max'] < 4, '%s 해마다 맞혀 본 차이 평균 %s · 최대 %s' % (k, v['loyo']['mae'], v['loyo']['max']))
        if v['loyo']['mae'] > 1.0:
            warn('%s LOYO 평균 %s%%p 가 1 넘음' % (k, v['loyo']['mae']))
        ck(v['win1y']['n'] > 3000 and v['win1y']['p95'] < 4 and v['win1y']['p50'] < 1.2, '%s 1년 보유 구간 차이 %s' % (k, v['win1y']))
        ys = [y[0] for y in v['years']]
        ck(ys == list(range(int(f['from'][:4]), int(f['to'][:4]) + 1)), '%s 해마다 표 연도 이어짐' % k)
        ck(all(abs(y[5]) < 4 for y in v['years']), '%s 해마다 차이 모두 4%%p 안' % k)
        # 지금 값
        ck(v['last']['lev'] > 0 and v['last']['und'] > 0, '%s 최근 종가' % k)
        if P['sym'] in E:
            sl = U.series(E, P['sym'])
            cl = next((c for dd, c, _ in sl if dd == U.dnum(v['last']['d'])), None)
            ck_same(cl is not None and abs(cl - v['last']['lev']) < 1e-9, cl is not None and abs(cl / v['last']['lev'] - 1) < 0.01, '%s 최근 종가 = etfcagr 그날 종가' % k)
        ck(0 <= v['yld']['und'] <= 5 and 0 <= v['yld']['lev'] <= 8, '%s 분배 수익률 %s' % (k, v['yld']))
        ck(all(5 <= v['vol'][x] <= 150 for x in ('1y', '3y', '5y', 'all')), '%s 실현 변동성 %s' % (k, v['vol']))
        sh = v['shape']
        ck(len(sh['q']) == 400 and all(a <= b for a, b in zip(sh['q'], sh['q'][1:])) and sh['kurt'] > 3 and sh['min'] < sh['q'][0] and sh['max'] > sh['q'][-1], '%s 하루 움직임 모양(두꺼운 꼬리 · 첨도 %s)' % (k, sh['kurt']))
    # 2배 확인 — 3배 기준 계수가 3배와 비슷(마찰 ∝ (L − 1))
    for c in d.get('check2x') or []:
        r = c['q'] / d['p']['tqqq']['fit']['q']
        if not 0.5 <= r <= 1.6:
            warn('%s 2배 마찰 계수 %s 가 TQQQ %s 와 많이 다름(배수에 따른 줄임 확인)' % (c['sym'], c['q'], d['p']['tqqq']['fit']['q']))
        ck(0 < c['q'] < 2, '2배 확인 %s q %s' % (c['sym'], c['q']))
    ck(len(d.get('check2x') or []) == 2, '2배 확인 두 상품(QLD·SSO)')
    # 화면 설명 글의 숫자 = 자료 (FAQ: TQQQ 2022년 −79%)
    y22 = next(y for y in d['p']['tqqq']['years'] if y[0] == 2022)
    ck(round(y22[3]) == -79, 'FAQ TQQQ 2022년 −79%% = 자료 %s' % y22[3])


def main():
    functions()
    if '--no-data' not in sys.argv:
        data()
    print('확인 %d개 통과 · 실패 %d · 경고 %d' % (len(OK), len(BAD), len(WARN)))
    return 1 if BAD else 0


if __name__ == '__main__':
    sys.exit(main())
