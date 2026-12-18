#!/usr/bin/env python3
"""[SEMIS] data/semis/*.json 자료 검사 — 갱신 워크플로(update-semis.yml)가 커밋 전에 돌림 · 회귀 테스트에서도 돌림

· 모양: 파일·칸·줄 수 · 날짜 순서 · 숫자 범위(PER·비중·계산 비중·예상치 비중)
· 기준일(frozen)까지의 일별 PER = 파이프라인 게시본 그대로(줄 수·첫날·지문) · 기준일 뒤 줄 = 하루 PER 변화가 가격 변화와 맞음
  (그날 실적 발표가 없으면 EPS 가 같아 PER 비율 = 바구니 가격 비율 근처 · 발표 날은 더 넓게)
· 실적 반영(eps.json): 새 실제 분기가 기준 뒤로 3달 간격으로 이어지고 발표일이 순서대로 · 예상 4개 · 모든 종목 EPS 창이 마지막 날에 만들어짐
· 분기·연간 재무: '발표'(정식 공시 전) 줄은 종목마다 맨 끝에만
· 기업 표: 20~40종목 · 비중 합 100(새로 들어와 기업 표에 아직 없는 종목 비중은 뺌) · 시가총액 합 = summary · 요약(summary.json) = 일별 PER 마지막 줄
· 보유 바구니 구간(hold.json — 지수 정기 변경): 시작일 순서 · 기준일 뒤 · 날마다 hold = 그날 바구니 · 새 종목 EPS 순서 · holdings.py 낱낱
표준 라이브러리만 · 실패하면 종료 코드 1"""
import datetime, hashlib, json, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DIR = os.path.join(ROOT, 'data', 'semis')
N = 0
FAIL = []
WARN = []
PE_WARN = 2000   # 이보다 큰 PER 은 경고만(실패 아님) — 순이익이 0 에 가까우면 정상 값도 수천 배 · 상한을 실패로 두면 자료 갱신이 멈춤(2026-12 나스닥 100·S&P 500 지수 분석 PANW 사례)
# 기준일까지(2013-08-15 ~ 2026-11-06) 줄 수 · 마지막 줄 — 파이프라인 게시본(2026-11-07) 그대로여야 함
FROZEN = {'soxx': (3328, ['2026-11-06', 136.53, 25.9, 18.99, 15.69, 96.1, 100.0, '2026-09-30']),
          'soxq': (3328, ['2026-11-06', 73.82, 9390.25, 25.55, 18.76, 15.47, 100.0, 100.0, '2026-10-02', 'SOXQ'])}


def ok(cond, msg):
    global N
    N += 1
    if not cond:
        FAIL.append(msg)
    return cond


def load(n):
    with open(os.path.join(DIR, n), encoding='utf-8') as f:
        return json.load(f)


def isodate(s):
    try:
        datetime.date.fromisoformat(s)
        return True
    except Exception:
        return False


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def eps_check(base):
    """eps.json(기준 뒤 실적 반영분) 모양 · 기준과 이어짐 → {티커: 새 발표일 집합}"""
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import update_semis as U
    try:
        X = load('eps.json')
    except FileNotFoundError:
        return {}, None
    BE = U.base_eps(base)
    rd = {}
    ok(isinstance(X.get('c'), dict) and isinstance(X.get('fin'), dict), 'eps.json 모양')
    for t, x in (X.get('c') or {}).items():
        ok(t in BE, f'eps {t}: 기준에 없는 종목')
        if t not in BE:
            continue
        be = BE[t]
        acts = [v for v in be['s'] if not v[2]]
        a, d, e = x.get('a') or [], x.get('d') or [], x.get('e') or []
        ok(len(a) == len(d), f'eps {t}: 새 실제 {len(a)}개 ≠ 발표일 {len(d)}개')
        qs = [acts[-1][0]] + [q for q, _ in a]
        ok(all(qs[i + 1] - qs[i] == 3 for i in range(len(qs) - 1)), f'eps {t}: 새 실제 분기가 3달 간격이 아님 {qs}')
        ds = [be['d'][-1]] + d
        ok(all(isodate(z) for z in d) and all(ds[i] < ds[i + 1] for i in range(len(ds) - 1)), f'eps {t}: 발표일 순서 {ds[-3:]}')
        ok(all(num(v) and abs(v) < 500 for _, v in a + e), f'eps {t}: EPS 값 범위')
        if e:
            eq = [q for q, _ in e]
            ok(len(e) == 4 and eq[0] == qs[-1] + 3 and all(eq[i + 1] - eq[i] == 3 for i in range(3)), f'eps {t}: 예상 4개가 마지막 실제 뒤로 이어지지 않음 {eq}')
        if x.get('at'):
            ok(isodate(x['at']), f'eps {t}: at')
        m = U.merge_eps(be, x)
        ok(U.eps_at(m, '2099-12-31') is not None, f'eps {t}: 합친 EPS 창(최근 실제 4 + 예상 4)을 못 만듦')
        rd[t] = set(d)
    return rd, X


def hold_check_data(base):
    """보유 바구니 구간(hold.json — 지수 정기 변경 · 2026-12-01) 모양 → {ETF: {'seg': [...]}} (파일이 없으면 빈 구간)"""
    try:
        H = load('hold.json')
        H['_file'] = True
    except FileNotFoundError:
        H = {}
    frozen = base['basis']
    for e in ('SOXX', 'SOXQ'):
        st = H.setdefault(e, {})
        segs = st.setdefault('seg', [])
        fr = [S.get('from') for S in segs]
        ok(all(isodate(x or '') for x in fr) and fr == sorted(set(fr)) and all(x > frozen for x in fr), f'hold {e} 구간 시작일 {fr}')
        for S in segs:
            ok(isodate(S.get('hold') or '') and S['hold'] < S['from'], f'hold {e} {S.get("from")} 보유 내역 날짜 {S.get("hold")}')
            pos = S.get('pos') or []
            ok(len(pos) >= 15 and all(num(x.get('v')) and x['v'] > 0 and num(x.get('p0')) and x['p0'] > 0 and x['t'] in (S.get('all') or {}) for x in pos), f'hold {e} {S["from"]} 바구니 {len(pos)}종목')
            ok(num(S.get('unc')) and S['unc'] >= 0 and 90 <= sum((S.get('w') or {}).values()) <= 101, f'hold {e} {S["from"]} 가격 없는 보유액·비중 합')
        if st.get('pend'):
            ok(isodate(st['pend'].get('hold') or '') and st['pend'].get('eq'), f'hold {e} 확인 대기 모양')
    for t, x in (H.get('eps') or {}).items():
        act = [v for v in x.get('s') or [] if not v[2]]
        ok(len(act) >= 4 and len(x.get('d') or []) == len(act) and x['d'] == sorted(x['d']) and sum(1 for v in x['s'] if v[2]) == 4 and
           all(x['s'][i + 1][0] - x['s'][i][0] == 3 for i in range(len(x['s']) - 1)), f'hold 새 종목 {t} EPS 순서')
    unit_holdings()
    return H


def unit_holdings():
    """scripts/semis/holdings.py 낱낱 — Zacks 화면 읽기 · 정기 변경일 · 비중 차이 · 할 일 판단(그대로 · 처음 봄 · 확인 · 기다림)"""
    sys.path.insert(0, os.path.join(ROOT, 'scripts', 'semis'))
    import holdings as HL
    html = 'x As of Nov 30, 2026 04:00 PM ET y etf_holdings.formatted_data = [ [ "NVIDIA Corp", "<button rel=\\"NVDA\\">NVDA</button>", "1,649,571", "12.23", "-1", "" ] , [ "Cash", "<span>USD</span>", "-1", "0.02", "", "" ] ] ;'
    z = HL.parse_zacks(html)
    ok(z['asof'] == '2026-11-30' and z['rows'][0] == ['NVDA', 1649571.0, 12.23] and z['rows'][1][0] == 'USD', 'holdings Zacks 읽기 %s' % z)
    ok(HL.third_friday(2026, 12).isoformat() == '2026-12-18' and HL.third_friday(2027, 3).isoformat() == '2027-03-19', 'holdings 셋째 금요일')
    ok(HL.rebal_between('2026-11-30', '2026-12-21') == '2026-12-18' and HL.rebal_between('2026-12-18', '2026-12-21') is None and HL.rebal_between('2026-10-02', '2026-11-30') is None, 'holdings 정기 변경일 사이')
    px = {'A': 100.0, 'B': 50.0, 'C': 10.0}
    old = {'A': 10.0, 'B': 20.0, 'C': 100.0}
    flow = {k: v * 1.07 for k, v in old.items()}
    ok(HL.diff(old, flow, px, set(old), set(flow)) == ([], [], 0.0), '돈이 들고 남(같은 비율) → 바뀐 것 아님')
    rb = dict(flow, A=flow['A'] * 1.1)
    a, d, dw = HL.diff(old, rb, px, set(old), set(rb))
    ok(not a and not d and dw > HL.W_TOL, '비중 조정 → 바뀜 %s' % dw)
    st = {}
    ok(HL.decide(st, '2026-11-30', flow, px, old, set(old))[0] == 'same', '판단: 그대로')
    act, p = HL.decide(st, '2026-12-18', rb, px, old, set(old))
    ok(act == 'pend' and p['hold'] == '2026-12-18', '판단: 처음 봄 → 확인 대기')
    st['pend'] = p
    ok(HL.decide(st, '2026-12-18', rb, px, old, set(old))[0] == 'wait', '판단: 같은 날짜 → 기다림')
    act2, p2 = HL.decide(st, '2026-12-21', {k: v * 1.01 for k, v in rb.items()}, px, old, set(old))
    ok(act2 == 'confirm' and p2['hold'] == '2026-12-18', '판단: 다음 보유 내역에서도 같음 → 확정(처음 본 날 바구니)')
    act3, p3 = HL.decide(st, '2026-12-21', dict(rb, B=rb['B'] * 1.3), px, old, set(old))
    ok(act3 == 'pend' and p3['hold'] == '2026-12-21', '판단: 다음 날 또 다름 → 새로 확인 대기')
    st2 = {'seen': '2026-12-21'}
    ok(HL.decide(st2, '2026-12-21', rb, px, old, set(old))[0] == 'wait', '판단: 이미 본 날짜 → 기다림')
    a4, d4, _ = HL.diff(old, {'A': 10.0, 'B': 20.0, 'D': 5.0}, dict(px, D=20.0), set(old), {'A', 'B', 'D'})
    ok(a4 == ['D'] and d4 == ['C'], '종목이 들고 남')


def behind_check():
    """빠른 갱신(--quick)이 일별 PER 이 시세 자료보다 늦은 것을 알아보는지 (2026-12-01 — 예약 실행이 빠진 날 전체 갱신으로) · 임시 폴더의 가짜 자료로"""
    import tempfile
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import update_semis as U
    r0, d0 = U.ROOT, U.DIR
    with tempfile.TemporaryDirectory() as t:
        os.makedirs(os.path.join(t, 'data', 'semis'))
        def put(px_last, pe_last):
            n = (datetime.date.fromisoformat(px_last) - datetime.date(1970, 1, 1)).days
            with open(os.path.join(t, 'data', 'etfcagr.json'), 'w') as f:
                json.dump({'series': {'SOXX': {'d0': n - 3, 'dd': [1, 2], 'c': [1, 2, 3]}}}, f)
            with open(os.path.join(t, 'data', 'semis', 'soxq_pe.json'), 'w') as f:
                json.dump({'c': ['date', 'pe_ntm'], 'r': [['2026-11-20', 14.0], [pe_last, 14.5]]}, f)
        try:
            U.ROOT, U.DIR = t, os.path.join(t, 'data', 'semis')
            put('2026-11-30', '2026-11-27')
            ok(U.pe_behind() == ('2026-11-27', '2026-11-30'), '빠른 갱신: 일별 PER(11-27)이 시세(11-30)보다 늦음을 알아봄 %s' % (U.pe_behind(),))
            put('2026-11-30', '2026-11-30')
            ok(U.pe_behind() is None, '빠른 갱신: 같은 날이면 늦지 않음')
            put('2026-11-26', '2026-11-27')
            ok(U.pe_behind() is None, '빠른 갱신: 시세가 더 앞(휴장 등)이면 늦지 않음')
            os.remove(os.path.join(t, 'data', 'etfcagr.json'))
            import contextlib, io
            with contextlib.redirect_stdout(io.StringIO()):   # 그 안내 줄이 시험 결과 첫 줄(회귀 화면에 보이는 줄)을 가리지 않게
                r4 = U.pe_behind()
            ok(r4 is None, '빠른 갱신: 시세 자료를 못 읽으면 예전처럼(빠른 갱신 그대로)')
        finally:
            U.ROOT, U.DIR = r0, d0


def earnings_outage_check():
    """나스닥이 응답하지 않아도 확인된 실제 EPS와 다음 4개 분기 예상은 이어진다."""
    import contextlib, io
    from unittest.mock import patch
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import update_semis as U
    import eps as EP
    reports = ({'c': {'MU': {}}}, {}, ['MU'])
    with patch.object(U, 'earnings', return_value=reports) as collect, \
            patch.object(U, 'pe_behind', return_value=('2026-12-16', '2026-12-17')) as behind:
        ok(U.quick_reports({}, {}, {}) == reports and not behind.called, '마감 직후 새 발표는 전체 갱신보다 우선')
        collect.return_value = (None, {}, [])
        with contextlib.redirect_stdout(io.StringIO()):
            ok(U.quick_reports({}, {}, {}) is None, '새 발표 없이 일별 PER만 늦으면 전체 갱신')
        behind.return_value = None
        ok(U.quick_reports({}, {}, {}) == (None, {}, []), '모두 최신이면 추가 조회 없음')
    with contextlib.redirect_stderr(io.StringIO()), patch.object(EP, '_get', side_effect=TimeoutError) as get:
        batch = EP.NasdaqBatch()
        for i in range(35):
            batch.get(str(i))
        ok(get.call_count == 2 and batch.paused, '나스닥 연속 시간초과 뒤 나머지 조회 중단')
        ok(get.call_args.kwargs['tries'] == 1 and get.call_args.kwargs['timeout'] <= 5, '나스닥 한 요청 대기 제한')
    with patch.object(EP, '_get', return_value=b'{"data":{}}') as get:
        ok(EP.NasdaqBatch().get('MU') is not None and get.call_count == 2, '다음 실행은 나스닥 다시 확인')
    for status, count in ((403, 2), (429, 2), (404, 3)):
        err = EP.urllib.error.HTTPError('test', status, 'test', {}, None)
        with contextlib.redirect_stderr(io.StringIO()), patch.object(EP, '_get', side_effect=err) as get:
            batch = EP.NasdaqBatch()
            for sym in ('ADI', 'AMD', 'MU'):
                batch.get(sym)
            ok(get.call_count == count, f'나스닥 {status} 응답 시 조회 횟수')
    with contextlib.redirect_stderr(io.StringIO()), patch.object(EP, 'nasdaq', return_value={}) as fetch, \
            patch.object(EP.time, 'monotonic', side_effect=[0, 24, 30, 51]):
        batch = EP.NasdaqBatch()
        for sym in ('ADI', 'AMD', 'MU'):
            batch.get(sym)
        ok(fetch.call_count == 2, '나스닥 누적 대기 45초 뒤 추가 요청 중단')
    with patch.object(EP, 'time') as clock, patch.object(EP.urllib.request, 'urlopen', side_effect=TimeoutError):
        with contextlib.redirect_stderr(io.StringIO()):
            EP.nasdaq('MU')
        ok(not clock.sleep.called, '마지막 요청이 실패한 뒤 불필요한 대기 없음')
    q = EP.qi('2026-08')
    prev = {'d': ['2025-12-17', '2026-03-18', '2026-06-24', '2026-09-30'],
            's': [[q-9, 4.78, 0], [q-6, 12.2, 0], [q-3, 25.11, 0], [q, 33.42, 0]]}
    yahoo = {'hist': [['2026-02', 12.2], ['2026-05', 25.11], ['2026-08', 33.42], ['2026-11', 39.93]],
             'trend': {'0q': ['2027-02', 42.2472], '+1q': ['2027-05', 45.6033],
                       '0y': ['2027-08', 175.0493], '+1y': ['2028-08', 203.7682]}}
    cal = {'ls': {'d': '2026-12-17'}}
    seq, st = EP.build('MU', prev, yahoo, None, cal, '2026-12-18')
    ok(not st['warn'] and st['new'] == [['2026-11', 39.93, '2026-12-17', '야후']], '나스닥 없이 MU 발표일·실제 EPS 반영')
    ok(len(seq['s']) == 9 and round(U.eps_at(seq, '2026-12-17')[0], 2) == 110.66, 'MU 최근 4분기와 다음 4분기')
    delta = {'c': {'MU': U.delta_of(prev, seq)}}
    stale, rep = U.status_lists(delta, {'MU': cal}, {'MU': [{'end': '2026-12-03', 'supp': 1}]}, ['MU'], {'MU': prev})
    ok(not stale and rep == [['MU', '2026-12-17', '2026-11', 39.93, 'press']], '공시 분기말과 EPS 기준월이 달라도 같은 실적으로 표시')
    yahoo['hist'][0][1] = 0.01
    seq, st = EP.build('MU', prev, yahoo, None, cal, '2026-12-18')
    ok(st['warn'] and not st['new'] and seq == prev, '출처 기준이 다르면 실제 EPS를 붙이지 않음')


def main():
    base = load('base.json')
    frozen = base['basis']
    summ = load('summary.json')
    HD = hold_check_data(base)
    ok(isodate(summ.get('basis', '')) and isodate(summ.get('eps_asof', '')), 'summary 기준일')
    rd, X = eps_check(base)
    ok(X is None or isodate(summ.get('eps_at') or ''), 'summary eps_at')
    for e in ('soxx', 'soxq'):
        pe, fin = load(e + '_pe.json'), load(e + '_fin.json')
        for o, n in ((pe, 'pe'), (fin, 'fin')):
            ok(isinstance(o.get('updated'), str) and o['updated'].endswith('Z'), f'{e}_{n} updated')
        cols = pe['c']
        rows = [dict(zip(cols, r)) for r in pe['r']]
        ok(all(len(r) == len(cols) for r in pe['r']), f'{e}_pe 칸 수')
        ds = [r['date'] for r in rows]
        ok(all(isodate(d) for d in ds) and ds == sorted(set(ds)), f'{e}_pe 날짜 순서·중복')
        ok(ds[0] == '2013-08-15', f'{e}_pe 첫날 {ds[0]}')
        fz = [r for r in pe['r'] if r[0] <= frozen]
        n0, last0 = FROZEN[e]
        ok(len(fz) == n0 and fz[-1] == last0, f'{e}_pe 기준일까지 게시본과 다름 ({len(fz)}줄 · {fz[-1] if fz else None})')
        pk = 'soxx' if e == 'soxx' else 'soxq'
        for r in rows:
            for k in ('pe_ttm', 'pe_mix', 'pe_ntm'):
                v = r.get(k)
                if v is not None and not ok(num(v) and 0 < v < 400, f'{e} {r["date"]} {k}={v}'):
                    break
            ok(num(r.get('cov')) and 0 < r['cov'] <= 100, f'{e} {r["date"]} cov={r.get("cov")}')
            ok(r.get('est') is None or (num(r['est']) and 0 <= r['est'] <= 100), f'{e} {r["date"]} est={r.get("est")}')
            ok(isodate(r.get('hold') or ''), f'{e} {r["date"]} hold')
        # 기준일 뒤: 실적 발표가 없는 날은 EPS 가 같아 PER 은 가격만 따라 움직임 (하루 30% 넘게 움직이면 가격 자료 이상)
        aft = [r for r in rows if r['date'] > frozen]
        prev = next((r for r in reversed(rows) if r['date'] <= frozen), None)
        segs = HD[e.upper()]['seg']
        bt0 = {x['t'] for x in base['etf'][e.upper()]['pe']['pos']} | {x['t'] for S in segs for x in S['pos']}
        froms = {S['from'] for S in segs}
        for r in aft:
            rep_day = any(r['date'] >= dd > prev['date'] for t in bt0 for dd in rd.get(t, ())) if prev else False
            rep_day = rep_day or r['date'] in froms   # 보유 바구니가 바뀐 날(지수 정기 변경)도 PER 변화를 넓게
            G = None
            for S in segs:
                if S['from'] <= r['date']:
                    G = S
            ok(r['hold'] == (G['hold'] if G else base['etf'][e.upper()]['pe']['hold']), f'{e} {r["date"]} 보유 기준 {r["hold"]} ≠ 그날 바구니 {(G or base["etf"][e.upper()]["pe"])["hold"]}')
            for k in ('pe_ttm', 'pe_mix', 'pe_ntm'):
                if prev and prev.get(k) and r.get(k):
                    ok(abs(r[k] / prev[k] - 1) < 0.3, f'{e} {r["date"]} {k} 하루 변화 {prev[k]}→{r[k]}')
            if prev and prev.get(pk) and r.get(pk) and prev.get('pe_ttm') and r.get('pe_ttm'):   # PER 비율과 ETF 가격 비율이 크게 어긋나지 않음(바구니 ≈ ETF)
                ok(abs((r['pe_ttm'] / prev['pe_ttm']) / (r[pk] / prev[pk]) - 1) < (0.15 if rep_day else 0.05), f'{e} {r["date"]} PER 변화와 {pk} 가격 변화가 어긋남' + (' (실적 반영 날)' if rep_day else ''))
            prev = r
        last = rows[-1]
        s = summ[e]
        ok(s['date'] == last['date'] and all(s[k] == last[k] for k in ('pe_ttm', 'pe_mix', 'pe_ntm')), f'{e} summary ≠ 마지막 줄')
        ok(pe.get('asof') == last['date'], f'{e}_pe asof {pe.get("asof")} ≠ {last["date"]}')
        # 기업 표
        cc = fin['c']['c']
        comp = [dict(zip(cc, r)) for r in fin['c']['r']]
        ok(20 <= len(comp) <= 40 and len({c['sym'] for c in comp}) == len(comp), f'{e} 기업 수 {len(comp)}')
        if HD.get('_file') or 'hold' in s:   # hold.json 이 생긴 뒤(보유 바구니 자동 갱신 첫 실행 뒤)부터 — 그 전 자료는 이 칸이 없음
            ok(s.get('hold') == last['hold'] and isodate(s.get('hfrom') or '') and isinstance(s.get('hnew'), list), f'{e} summary 보유 바구니 칸')
        w = [c['weight'] for c in comp if c.get('weight') is not None]
        nw = sum(x[1] or 0 for x in s.get('hnew') or [])   # 기업 표에 아직 없는 새 종목 비중
        ok(len(w) >= len(comp) - 2 and abs(sum(w) - (100 - nw)) < 0.2, f'{e} 비중 합 {sum(w):.2f} ({len(w)}곳 · 새 종목 {nw:.2f}%)')
        ok([c['weight'] or 0 for c in comp] == sorted([c['weight'] or 0 for c in comp], reverse=True), f'{e} 비중 순서')
        for c in comp:
            ok(num(c.get('px')) and c['px'] > 0 and num(c.get('mcap_usd')) and c['mcap_usd'] > 0, f'{e} {c["sym"]} 가격·시가총액')
            for k in ('pe_ttm', 'pe_mix', 'pe_ntm', 'pe_gaap'):
                ok(c.get(k) is None or (num(c[k]) and c[k] > 0), f'{e} {c["sym"]} {k}={c.get(k)}')   # 0 이하·숫자 아님 = 계산 오류
                if c.get(k) is not None and num(c[k]) and c[k] >= PE_WARN:
                    WARN.append(f'{e} {c["sym"]} {k}={c[k]}')
            if c.get('pxd'):
                ok(c['pxd'] <= fin['asof'], f'{e} {c["sym"]} 가격 날짜 {c["pxd"]} > {fin["asof"]}')
        ok(abs(sum(c['mcap_usd'] for c in comp) - (s.get('mcap') or 0)) <= 2, f'{e} 시가총액 합 ≠ summary')
        # 실시간 반영 자료(화면 computeLive): 마지막 날 PER 바구니 비중 합 1 · 종목 = 기준 바구니 · 기업 표 종목·시가총액·종가 = fin
        lv = s.get('live') or {}
        pos = lv.get('pos') or []
        bt = {x['t'] for x in base['etf'][e.upper()]['pe']['pos']} | {x['t'] for S in HD[e.upper()]['seg'] for x in S['pos']}
        ok(lv.get('d') == last['date'], f'{e} live 날짜 {lv.get("d")} ≠ {last["date"]}')
        ok(len(pos) >= 20 and abs(sum(p[1] for p in pos) - 1) < 1e-4 and all(p[0] in bt and p[1] > 0 and num(p[2]) and p[2] > 0 for p in pos), f'{e} live 바구니 ({len(pos)}종목 · 비중 합 {sum(p[1] for p in pos):.6f})')
        sy = {x[0]: x for x in lv.get('syms') or []}
        ok(set(sy) == {c['sym'] for c in comp} and all(sy[c['sym']][1] == c['mcap_usd'] and sy[c['sym']][2] == c['px'] for c in comp), f'{e} live 기업 표 = fin 과 다름')
        syms = {c['sym'] for c in comp}
        once = syms | {c['sym'] for c in base['etf'][e.upper()]['companies']}   # 지수에서 빠진 기준 종목의 재무 줄은 남겨 둠(다시 들어오면 그대로 씀)
        for kk in ('q', 'a'):
            qc = fin[kk]['c']
            qr = [dict(zip(qc, r)) for r in fin[kk]['r']]
            ok(len(qr) > 300 and all(r['sym'] in once for r in qr), f'{e} {kk} 줄 {len(qr)}')
            by = {}
            for r in qr:
                by.setdefault(r['sym'], []).append(r['end'])
            ok(all(v == sorted(v) and len(v) == len(set(v)) for v in by.values()), f'{e} {kk} 기간 순서')
            sp = {}
            for r in qr:
                sp.setdefault(r['sym'], []).append((r['end'], bool(r.get('supp'))))
            for sym, v in sp.items():   # '발표'(정식 공시 전) 줄은 맨 끝에만 · 분기는 많아야 1줄
                v.sort()
                fl = [f for _, f in v]
                ok(not any(fl[i] and not fl[i + 1] for i in range(len(fl) - 1)) and (kk == 'a' or sum(fl) <= 1), f'{e} {kk} {sym} 발표 줄 위치 {[d for d, f in v if f]}')
            for r in qr:
                if r['end'] > base['eps_asof'] and r.get('rev') is not None:
                    ok(num(r['rev']) and r['rev'] > 0 and (r.get('opm') is None or -1000 < r['opm'] <= 100), f'{e} {kk} {r["sym"]} {r["end"]} 새 줄 값 범위')
            ok(set(by) <= once and len(set(by) & syms) >= len(syms) - 1, f'{e} {kk} 기업 {len(by)}')   # 세레브라스(2026-05 상장)는 연간 자료가 아직 없음
            mc = {}
            for r in qr:
                if r['mcap'] and r['mcap'] > 0:
                    mc.setdefault(r['sym'], []).append((r['end'], r['mcap']))
            for sym, v in mc.items():   # 시가총액 단위 오류(XBRL 발행주식 수 1천·100만 배) 다시 생기지 않게 — scripts/semis/units.py
                v.sort()
                for i, (d, x) in enumerate(v):
                    nb = sorted(y for j, (_, y) in enumerate(v) if j != i and abs(j - i) <= 4)
                    if len(nb) >= 2:
                        m = nb[len(nb) // 2] if len(nb) % 2 else (nb[len(nb) // 2 - 1] + nb[len(nb) // 2]) / 2
                        ok(x / m < 300, f'{e} {kk} {sym} {d} 시가총액이 앞뒤의 {x / m:.0f}배 (단위 오류?)')
        ok(fin['fx'].get('pair') == 'USD/KRW' and num(fin['fx'].get('rate')) and 900 < fin['fx']['rate'] < 2500, f'{e} 환율 {fin["fx"]}')
        ok(isinstance(fin.get('stale'), list) and all(len(x) == 2 and x[0] in syms and isodate(x[1]) for x in fin['stale']), f'{e} stale')
        ok(isinstance(fin.get('rep', []), list) and all(len(x) == 5 and x[0] in syms and isodate(x[1]) and num(x[3]) and x[4] in ('press', 'sec', 'yahoo', None) for x in fin.get('rep', [])), f'{e} rep')
        ok(s.get('stale') == fin['stale'] and s.get('rep', []) == fin.get('rep', [])[:12], f'{e} summary 실적 상태 ≠ fin')
    U = {x[0] for e in ('soxx', 'soxq') for x in (summ[e].get('live') or {}).get('syms', []) + (summ[e].get('live') or {}).get('pos', [])}
    ok(0 < len(U) and len(U) + 3 <= 45, f'실시간 종목 수 {len(U)}+3 — Worker /qs 한도(45) 넘음')   # 화면 lvSyms = 두 ETF 합 + SOXX·SOXQ·KRW=X
    ref = load('sox_fwd_ref.json')
    ok(len(ref['r']) > 1000 and ref['r'][0][0] == '2002-01-11', 'sox_fwd_ref 줄')
    behind_check()
    earnings_outage_check()
    print(f'semis_test: 검사 {N}개 · 실패 {len(FAIL)}개 · 경고 {len(WARN)}개')
    for m in FAIL[:30]:
        print('  ✗', m)
    for m in WARN[:20]:   # 아주 큰 PER — 자료 갱신은 막지 않음 · Actions 로그에 남김
        print(f'  ⚠ PER {PE_WARN}배 이상(순이익 0 근처 — 값은 맞을 수 있음):', m)
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
