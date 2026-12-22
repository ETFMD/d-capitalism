#!/usr/bin/env python3
"""[FEDIND] 연준 금리 결정 지표 — update_fedind.py 계산·읽기 함수 단독 확인(네트워크 없음) + data/fedind.json 검사
(python3 tests/fedind_test.py · run_regression.py · Actions '연준 금리 결정 지표 갱신' 이 커밋 전에 부름 — 하나라도 틀리면 커밋하지 않음)
· --no-data : 함수 확인만 (자료 파일이 아직 없을 때)"""
import datetime, json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import update_fedind as U

fails = oks = 0
WARN = []


def ok(c, m, i=''):
    global fails, oks
    if c: oks += 1
    else: fails += 1; print('FAIL', m, str(i)[:400])


# ── 1. 계산 함수 ──
bj = {'status': 'REQUEST_SUCCEEDED', 'Results': {'series': [{'seriesID': 'CUUR0000SA0', 'data': [
    {'year': '2025', 'period': 'M11', 'value': '324.122'}, {'year': '2025', 'period': 'M10', 'value': '-'}, {'year': '2025', 'period': 'M13', 'value': '322.0'},
    {'year': '2025', 'period': 'M09', 'value': '324.800'}]}]}}
ok(U.parse_bls(bj) == {'CUUR0000SA0': {'2025-11': 324.122, '2025-09': 324.8}}, 'BLS API 읽기 (미발표 달 - · 연평균 M13 뺌)', U.parse_bls(bj))
try:
    U.parse_bls({'status': 'REQUEST_NOT_PROCESSED', 'message': ['daily threshold']}); ok(False, 'BLS 하루 제한 초과 응답은 실패로')
except ValueError:
    ok(True, '')
ok(U.parse_bea_line('DPCERG,1959M01,"16.153"', ('DPCERG', 'DPCCRG')) == ('DPCERG', '1959-01', 16.153)
   and U.parse_bea_line('A191RL,2026Q3,"4.3"', ('A191RL',)) == ('A191RL', '2026Q3', 4.3)
   and U.parse_bea_line('DPCERGX,1959M01,"1"', ('DPCERG',)) is None and U.parse_bea_line('A015RC,1967M01,"22,068"', ('A015RC',)) == ('A015RC', '1967-01', 22068.0), 'BEA NIPA 줄 읽기 (월·분기 · 천 단위 쉼표 · 비슷한 코드 구분)')
dx = ('<r539cyNational><week><weekEnded>11/28/2026</weekEnded><InitialClaims><NSA>230,000</NSA><SF>100</SF><SA>215,000</SA><SA4WK>212,250</SA4WK></InitialClaims>'
      '<ContinuedClaims><SA>1,900,000</SA></ContinuedClaims></week><week><weekEnded>12/05/2026</weekEnded><InitialClaims><NSA>&#160;</NSA><SA>&#160;</SA><SA4WK>&#160;</SA4WK></InitialClaims></week></r539cyNational>')
ok(U.parse_dol(dx) == {'2026-11-28': [215.0, 212.25]}, '노동부 청구 XML 읽기 (계절조정·4주 평균 · 아직 없는 주 뺌 · 계속 청구와 헷갈리지 않음)', U.parse_dol(dx))
ok(U.parse_fred_claims('observation_date,ICSA,IC4WSA\n2026-12-05,201000,199250\n2026-12-12,198000,.\n') == {'2026-12-05': [201.0, 199.25], '2026-12-12': [198.0, None]}, 'FRED 실업수당 청구 CSV 읽기(노동부가 막힐 때)')
_dd, _gg = U.dol_direct, U.get
def _boom(*a): raise RuntimeError('403')
import datetime as _dt
_wk = [(_dt.date(2025, 12, 6) + _dt.timedelta(days=7 * i)).isoformat() for i in range(54)]
_csv = 'observation_date,ICSA,IC4WSA\n' + ''.join('%s,%d,%d\n' % (w, 200000 + i * 100, 200000) for i, w in enumerate(_wk))
try:
    U.dol_direct, U.get = _boom, lambda *a, **k: _csv
    _raw = {'dol': {w: [200.0 + i * 0.1, 200.0] for i, w in enumerate(_wk[:50])}}
    U.dol_update(_raw, 2026)
    ok(len(_raw['dol']) == 54 and _raw['dol'][_wk[-1]] == [205.3, 200.0], '노동부가 막히면 FRED 로 뒤 주를 이음', list(_raw['dol'].items())[-1])
    _bad = {'dol': {('%d-01-%02d' % (y, d)): [999.0, 999.0] for y in range(1900, 1905) for d in range(1, 29)}}
    _bad['dol'].update({w: [900.0, 900.0] for w in _wk[:50]})
    try: U.dol_update(_bad, 2026); ok(False, '겹치는 주가 크게 다르면 쓰지 않음')
    except ValueError: ok(True, '겹치는 주가 크게 다르면 쓰지 않음')
finally:
    U.dol_direct, U.get = _dd, _gg
ut = U.parse_ust('Date,"3 Mo","2 Yr","5 Yr"\n12/03/2026,4.3,4.86,4.92\n12/02/2026,4.3,N/A,4.91\n', ['2 Yr', '5 Yr'])
ok(ut == {'2 Yr': {'2026-12-03': 4.86}, '5 Yr': {'2026-12-03': 4.92, '2026-12-02': 4.91}}, '재무부 금리 CSV 읽기 (빈 값 뺌)', ut)
ok(U.parse_ust('Date,"5 YR","10 YR"\n01/02/2003,1.75,2.4\n', ['5 Yr'])['5 Yr'] == {'2003-01-02': 1.75}, '재무부 실질 금리 열 이름 대소문자')
um = U.ust_months({'2y': {'2026-11-02': 4.0, '2026-11-03': 4.2}, '5y': {'2026-11-02': 4.5, '2026-11-03': 4.6}, 'r5': {'2026-11-02': 2.3, '2026-11-04': 2.0}})
ok(um == {'2026-11': [4.1, 2.2]}, '달 평균 · 기대 인플레이션 = 같은 날 명목 − 실질만', um)
mi = U.parse_umich('Month,YYYY,PX_MD,PX5_MD\n' + ''.join('%s,%d,%.1f,\n' % (mn, y, 3.0) for y in range(2000, 2026) for mn in list(U.MON)))
ok(len(mi) == 312 and mi['2025-12'] == 3.0, '미시간대 CSV 읽기')
u = {'2025-%02d' % i: 4.0 for i in range(1, 13)}
u.update({'2026-01': 4.0, '2026-02': 4.5, '2026-03': 5.0, '2026-04': 5.0})
sh = dict(U.sahm(u))
ok(sh['2026-01'] == 0.0 and sh['2026-03'] == 0.5 and sh['2026-04'] == round((4.5 + 5 + 5) / 3 - 4, 2), '삼의 법칙 (3개월 평균 − 지난 12개월 최저)', sh)
u2 = dict(u); del u2['2026-02']
ok(dict(U.sahm(u2))['2026-03'] == 0.5, '삼의 법칙 — 빠진 달은 창의 남은 달로 평균', dict(U.sahm(u2)))
m = {'2024-%02d' % i: 100 + i for i in range(1, 13)}
m.update({'2025-01': 113.0, '2025-02': 114.0, '2025-04': 116.0})           # 2025-03 빠짐(정부 업무 정지 같은 경우)
y = dict(U.yoy(m))
ok(y == {'2025-01': round((113 / 101 - 1) * 100, 2), '2025-02': round((114 / 102 - 1) * 100, 2), '2025-04': round((116 / 104 - 1) * 100, 2)}, '전년 대비 % (빠진 달은 비움 · 메우지 않음)', y)
a3 = dict(U.ann3(m))
ok(abs(a3['2025-01'] - round(((113 / 110) ** 4 - 1) * 100, 2)) < 1e-9 and '2025-03' not in a3 and '2025-06' not in a3, '3개월 연율', a3)
ok(U.diff1({'2025-01': 1000.0, '2025-02': 1150.5, '2025-04': 1200.0}) == [['2025-02', 150.5]], '전월 대비 증감 (앞 달이 빠지면 그 달은 비움)')
ok(U.avg_n([['a', 1], ['b', 2], ['c', 6], ['d', 7]], 3) == [['c', 3.0], ['d', 5.0]], '이동 평균')
mo = lambda a, b, f: {'%04d-%02d' % (yy, mm): f(yy, mm) for yy in range(a, b + 1) for mm in range(1, 13)}
R = {'bea': {'DPCCRG': mo(2023, 2025, lambda yy, mm: 100 * 1.03 ** (yy - 2023 + mm / 12))},
     'bls': {'CUUR0000SA0': mo(2023, 2025, lambda yy, mm: 300.0 * 1.03 ** (yy - 2023)), 'CUSR0000SA0': mo(2023, 2025, lambda yy, mm: 300.0),
             'CES0000000001': mo(2023, 2025, lambda yy, mm: 1000.0 + mm), 'JTS000000000000000JOL': mo(2023, 2025, lambda yy, mm: 7000.0), 'LNS13000000': mo(2023, 2025, lambda yy, mm: 7000.0)},
     'dol': {'2025-%02d-%02d' % (1 + i // 4, 1 + 7 * (i % 4)): [220.0, 221.5] for i in range(120)}, 'ust': {'m': mo(2023, 2025, lambda yy, mm: [4.0, 2.3])}, 'ust_now': {'2y': ['2025-12-31', 4.1], 'bei': ['2025-12-31', 2.31]}}
I = U.build_ind(R)
ok(set(I) == {'pcec', 'cpi', 'nfp', 'jolts', 'claims', 'dgs2', 'bei5'}, '지표 만들기 — 원자료가 없는 지표는 빠짐(직전 값 유지)', sorted(I))
ok(I['pcec']['s'][-1] == ['2025-12', 3.0] and I['cpi']['s'][-1] == ['2025-12', 3.0] and I['cpi']['a3'][-1] == ['2025-12', 0.0] and I['cpi']['lm'] == '2025-12',
   'CPI 전년 대비 = 계절조정 전(NSA) · 3개월 연율 = 계절조정(SA) · 근원 PCE', (I['pcec']['s'][-1], I['cpi']['s'][-1], I['cpi']['a3'][-1]))
ok(I['nfp']['s'][-1] == ['2025-12', 1.0] and I['nfp']['s'][-12] == ['2025-01', -11.0] and I['jolts']['vu'][-1] == ['2025-12', 1.0], '비농업 일자리 증감 · 구인/실업자 비율', I['nfp']['s'][-12:])
ok(I['claims']['s'][0][1] == 220.0 and I['claims']['a4'][0][1] == 221.5 and I['dgs2']['now'] == ['2025-12-31', 4.1] and I['bei5']['s'][-1] == ['2025-12', 2.3], '청구 · 2년 금리 · 기대 인플레이션')
rj = os.path.join(ROOT, 'data', 'rates.json')
if os.path.exists(rj):
    T = U.target_from_rates(rj)
    ok(T[0][0] == '1990-01-01' and all(t[2] - t[1] == (0.25 if t[0] >= '2008-12-16' else 0) for t in T) and all(a[0] < b[0] for a, b in zip(T, T[1:])), '기준금리 목표 역사 (rates.json · 2008-12-16 부터 범위)', T[:2] + T[-2:])
cal = ('<h4><a id="1">2026 FOMC Meetings</a></h4><div class="panel">'
       '<div class="row fomc-meeting"><div class="fomc-meeting__month col"><strong>March</strong></div><div class="fomc-meeting__date col">17-18*</div><div>Statement: HTML Projection Materials <a href="/monetarypolicy/fomcprojtabl20260318.htm">HTML</a></div></div>'
       '<div class="fomc-meeting--shaded row fomc-meeting"><div class="fomc-meeting__month col"><strong>Apr/May</strong></div><div class="fomc-meeting__date col">30-1</div><div>Statement</div></div>'
       '<div class="row fomc-meeting"><div class="fomc-meeting__month col"><strong>May</strong></div><div class="fomc-meeting__date col">20 (notation vote)</div></div>'
       '<div class="row fomc-meeting"><div class="fomc-meeting__month col"><strong>June</strong></div><div class="fomc-meeting__date col">8 (unscheduled)</div><div>Statement</div></div>'
       '</div><div class="panel-heading"> 2027 FOMC Meetings </div>'
       '<div class="row fomc-meeting"><div class="fomc-meeting__month col"> October </div><div class="fomc-meeting__date col">26-27</div><div> Monetary Policy Strategy Meeting </div></div>')
mt, seps = U.parse_calendar(cal)
ok(mt == [{'d': '2026-03-18', 'sep': 1, 'note': ''}, {'d': '2026-05-01', 'sep': 0, 'note': ''}, {'d': '2026-06-08', 'sep': 0, 'note': '임시 회의'}, {'d': '2027-10-27', 'sep': 0, 'note': '통화정책 전략 회의'}]
   and seps == ['20260318'], 'FOMC 일정 읽기 (결정일 = 마지막 날 · 두 달 회의 · 서면 결의 뺌 · 점도표 * · 임시 · 전략 회의)', (mt, seps))


def tr(*c):
    return '<tr>' + ''.join('<td>%s</td>' % x for x in c) + '</tr>'


hdr = ['2026', '2027', 'Longer run'] * 3
sep = ('<table><tr><th>Variable</th><th>Median</th><th>Central</th><th>Range</th></tr>' + tr(*hdr) +
       tr('Change in real GDP', '2.3', '2.4', '2.0', '2.2–2.4', '2.2–2.6', '2.0–2.2', '2.1–2.6', '2.0–2.9', '1.7–2.5') +
       tr('June projection', '2.2', '2.3', '2.0', '', '', '', '', '', '') +
       tr('Unemployment rate', '4.1', '4.1', '4.2', '4.1–4.2', '4.0–4.2', '4.0–4.3', '4.0–4.3', '4.0–4.5', '3.8–4.4') +
       tr('PCE inflation', '3.7', '2.3', '2.0', '3.5–3.7', '2.2–2.5', '2.0', '2.9–3.8', '2.0–2.6', '2.0') +
       tr('Core PCE inflation4', '3.4', '2.5', '', '3.3–3.4', '2.3–2.6', '', '2.8–3.5', '2.1–2.7', '') +
       tr('Memo: Projected appropriate policy path') + tr('Federal funds rate', '4.1', '4.1', '3.2', '4.1–4.4', '3.6–4.4', '3.0–3.6', '3.9–4.4', '3.1–4.4', '2.9–3.9') +
       tr('June projection', '3.8', '3.6', '3.1', '', '', '', '', '', '') + '</table>'
       '<table>' + tr('Midpoint of target range or target level (Percent)', '2026', '2027', 'Longer run') + tr('4.375', '4', '8', '') + tr('4.125', '12', '6', '') + tr('3.875', '2', '', '2') + tr('3.000', '', '4', '16') + '</table>')
p = U.parse_sep(sep, '2026-09-16')
ok(p['cols'] == ['2026', '2027', 'LR'] and p['v']['ff']['md'] == [4.1, 4.1, 3.2] and p['v']['ff']['pmd'] == [3.8, 3.6, 3.1] and p['v']['ff']['ct'][0] == [4.1, 4.4]
   and p['v']['pcec']['md'] == [3.4, 2.5, None] and p['v']['pce']['ct'][2] == [2.0, 2.0] and p['v']['gdp']['pwhen'] == 'June', 'SEP 표 1 읽기 (중앙값·중심 경향·범위·지난 전망 · 각주 번호 · 빈 칸)', p['v'])
ok(p['dots'] == {'cols': ['2026', '2027', 'LR'], 'lv': [4.375, 4.125, 3.875, 3.0], 'n': [[4, 8, 0], [12, 6, 0], [2, 0, 2], [0, 4, 16]]}, '점도표 읽기 (금리 단계 × 해 · 사람 수)', p['dots'])
bls = '<table>' + tr('October 2026', 'Nov. 10, 2026', '08:30 AM') + tr('September 2027', 'Sept. 14, 2027', '08:30 AM') + tr('June 2027', 'Jul. 14, 2027', '08:30 AM') + '</table>'
ok(U.parse_bls_sched(bls) == [['2026-10', '2026-11-10'], ['2027-09', '2027-09-14'], ['2027-06', '2027-07-14']], 'BLS 발표 일정 읽기', U.parse_bls_sched(bls))
bea = ('<table><tr><td>Year 2026</td><td>Release</td></tr><tr><td>December 23</td><td>8:30 AM</td><td><span>N</span>ews</td><td>Personal Income and Outlays, November 2026</td></tr>'
       '<tr><td>December 23</td><td>8:30 AM</td><td>News</td><td>GDP (Third Estimate), Industries, Corporate Profits, 3rd Quarter 2026</td></tr>'
       '<tr><td>December 18</td><td>8:30 AM</td><td>News</td><td>U.S. International Transactions</td></tr></table>')
ok(U.parse_bea(bea) == [['2026-12-23', 'pce', 'Personal Income and Outlays, November 2026'], ['2026-12-23', 'gdp', 'GDP (Third Estimate), Industries, Corporate Profits, 3rd Quarter 2026']], 'BEA 발표 일정 읽기 (PCE·GDP 만)', U.parse_bea(bea))
ok(U.bea_ref('pce', 'Personal Income and Outlays, November 2026') == '2026-11' and U.bea_ref('gdp', 'GDP (Advance Estimate), 4th Quarter and Year 2026') == '2026Q4 1', 'BEA 제목 → 기준 기간')
ok(U.parse_gdpnow('<img alt="On January 29, the GDPNow model estimate for real GDP growth (seasonally adjusted annual rate) in the fourth quarter of 2026 is -0.4 percent.">')
   == {'d': '2027-01-29', 'q': '2026Q4', 'v': -0.4}, 'GDPNow 문장 읽기 (1월에 지난해 4분기 · 음수)')
H = U.us_holidays(2026)
ok(datetime.date(2026, 11, 26) in H and datetime.date(2026, 7, 3) in H and datetime.date(2026, 12, 25) in H and datetime.date(2026, 5, 25) in H, '연방 공휴일 (추수감사절 · 7월 4일 토 → 3일 금 · 메모리얼 데이)')
ok(U.claims_dates(datetime.date(2026, 11, 20), 3) == ['2026-11-25', '2026-12-03', '2026-12-10'], '실업수당 청구 발표일 (추수감사절 주는 수요일)')
cj = [{'chart': {'subcaption': '2026-11', '_comment': '2026-12-04 00:00'}, 'dataset': [
    {'seriesname': 'CPI Inflation', 'data': [{'value': '3.7'}, {'value': '3.73'}]}, {'seriesname': 'Core PCE Inflation', 'data': [{'value': ''}, {'value': '3.38'}]},
    {'seriesname': 'Actual CPI Inflation', 'data': [{'value': ''}]}]}, {'chart': {'subcaption': '2026:Q4', '_comment': '2026-12-04 00:00'}, 'dataset': [
    {'seriesname': 'PCE Inflation', 'data': [{'value': '3.9'}]}, {'seriesname': 'Actual PCE Inflation', 'data': [{'value': '4.0'}]}]}]
ok(U.parse_clev(cj) == [{'p': '2026-11', 'at': '2026-12-04', 'v': {'cpi': 3.73, 'pcec': 3.38}, 'act': {}}, {'p': '2026-Q4', 'at': '2026-12-04', 'v': {'pce': 3.9}, 'act': {'pce': 4.0}}],
   '클리블랜드 나우캐스트 읽기 (마지막 값 · 실제 발표값)', U.parse_clev(cj))
now_ = datetime.datetime(2026, 12, 10, 13, 40, tzinfo=datetime.timezone.utc)                     # 미국 동부 8:40 (CPI 8:30 발표 10분 뒤)
cal_ = [{'k': 'cpi', 'd': '2026-12-10', 'ref': '2026-11'}, {'k': 'claims', 'd': '2026-12-10', 'ref': ''}]
ok(U.bls_due({'bls': {'CUUR0000SA0': {'2026-10': 1.0}}, 'bls_at': 0}, cal_, now_)[0] == 'cpi', 'BLS: 발표 시각이 지났는데 그 달 자료가 없으면 받음')
ok(U.bls_due({'bls': {'CUUR0000SA0': {'2026-11': 1.0}}, 'bls_at': 0}, cal_, now_)[0] == '', 'BLS: 이미 받았으면 다시 부르지 않음(하루 25번 제한)')
ok(U.bls_due({'bls': {'CUUR0000SA0': {'2026-10': 1.0}}, 'bls_at': 0}, cal_, now_ - datetime.timedelta(minutes=20))[0] == '', 'BLS: 발표 시각 전에는 부르지 않음')
ok(U.bls_due({'bls': {}, 'bls_at': 0}, [{'k': 'jolts', 'd': '2026-07-07', 'ref': '2026-05'}], datetime.datetime(2026, 7, 7, 14, 5, tzinfo=datetime.timezone.utc))[0] == 'jolts', 'BLS: JOLTS 10:00(서머타임 14:00 UTC) 뒤')
ok(U.fut_months(datetime.datetime(2026, 12, 5), 3) == [('2026-12', 'ZQZ26.CBT'), ('2027-01', 'ZQF27.CBT'), ('2027-02', 'ZQG27.CBT')], '선물 월물 기호')

if '--no-data' in sys.argv:
    print('함수 확인 %d개 통과 · 실패 %d' % (oks, fails)); sys.exit(1 if fails else 0)

# ── 2. data/fedind.json ──
P = os.path.join(ROOT, 'data', 'fedind.json')
try:
    d = json.load(open(P, encoding='utf-8'))
except Exception as e:
    print('FAIL 자료 파일을 읽지 못함', e); sys.exit(1)
today = datetime.date.fromisoformat(d.get('today', '2000-01-01'))
age = lambda s: (today - datetime.date.fromisoformat(s[:10] if len(s) >= 10 else s + '-01')).days
SPEC = {   # key: (최소 개수, 값 범위, 마지막 자료가 이보다 오래되면 경고(일) — 늦은 자료는 커밋을 막지 않음(다른 자료는 새로 반영 · 화면이 기준일을 보여 줌))
    'pcec': (400, (-3, 12), 80), 'pce': (400, (-3, 15), 80), 'cpi': (400, (-3, 16), 80), 'cpic': (400, (-3, 14), 80), 'unrate': (400, (2, 16), 80),
    'nfp': (400, (-22000, 5000), 80), 'ahe': (200, (-3, 10), 80), 'jolts': (250, (2000, 15000), 110), 'claims': (1300, (150, 7000), 20),
    'gdp': (130, (-35, 40), 200), 'mich': (400, (-2, 12), 80), 'bei5': (250, (-2, 5), 10), 'dgs2': (400, (0, 12), 10), 'sahm': (400, (-1, 10), 80)}
I = d.get('ind', {})
for k, (n, (lo, hi), lag) in SPEC.items():
    x = I.get(k)
    if not x or not x.get('s'):
        ok(False, '지표 %s 없음' % k); continue
    s = x['s']
    ok(len(s) >= n, '지표 %s 자료 수 %d (기대 ≥ %d)' % (k, len(s), n))
    ok(all(isinstance(v, (int, float)) and lo <= v <= hi for _, v in s), '지표 %s 값이 범위(%s~%s) 밖' % (k, lo, hi), [p for p in s if not (isinstance(p[1], (int, float)) and lo <= p[1] <= hi)][:3])
    ok(all(s[i][0] < s[i + 1][0] for i in range(len(s) - 1)), '지표 %s 날짜 순서' % k)
    if age(s[-1][0]) > lag:
        WARN.append('지표 %s 마지막 자료 %s 가 %d일 넘게 오래됨 (원본 발표 지연?)' % (k, s[-1][0], lag))
for k in ('pcec', 'cpi', 'cpic'):
    ok(len(I.get(k, {}).get('a3', [])) > 300, '지표 %s 3개월 연율' % k)
ok(len(I.get('nfp', {}).get('a3', [])) > 300 and len(I.get('claims', {}).get('a4', [])) > 1000 and len(I.get('jolts', {}).get('vu', [])) > 250, '일자리 3개월 평균 · 청구 4주 평균 · 구인/실업자 비율')
for k in ('bei5', 'dgs2'):
    nw = I.get(k, {}).get('now')
    ok(nw and len(nw) == 2 and isinstance(nw[1], (int, float)), '지표 %s 최신 일별 값 %s' % (k, nw))
    if nw and age(nw[0]) > 7:
        WARN.append('지표 %s 최신 일별 값 %s 가 7일 넘게 오래됨' % (k, nw))
for k in ('cpi', 'cpic'):
    lm_ = I.get(k, {}).get('lm')
    ok(lm_ and lm_ >= I[k]['s'][-1][0], '지표 %s 지수 마지막 달 lm' % k, lm_)
T = d.get('tgt', [])
ok(len(T) >= 60 and T[0][0] == '1990-01-01' and all(a[0] < b[0] for a, b in zip(T, T[1:])) and all(t[1] <= t[2] and 0 <= t[1] <= 12 and t[2] - t[1] <= 0.25 + 1e-9 for t in T), '기준금리 목표 변경점', T[-3:])
E = d.get('effr') or {}
ok(E and T and abs(E['hi'] - T[-1][2]) < 1e-9 and abs(E['lo'] - T[-1][1]) < 1e-9 and E['lo'] - 0.05 <= E['v'] <= E['hi'] + 0.05, '실효금리가 지금 목표 범위 안 · 범위 = 마지막 변경점', (E, T[-1:]))
if age(E.get('d', '2000-01-01')) > 7:
    WARN.append('실효금리 날짜 %s 가 7일 넘게 오래됨' % E.get('d'))
M = d.get('meet', [])
fut_m = [x for x in M if x['d'] >= today.isoformat()]
ok(len(M) >= 30 and len(fut_m) >= 4 and all(a['d'] < b['d'] for a, b in zip(M, M[1:])), 'FOMC 회의 목록 (앞으로 4번 이상)', fut_m[:3])
S = d.get('sep') or {}
ok(S and S['d'] == max(h['d'] for h in d.get('seph', [{'d': ''}])), '최신 SEP = 지난 SEP 목록의 마지막', (S.get('d'), [h['d'] for h in d.get('seph', [])][-2:]))
if S and age(S['d']) > 130:
    WARN.append('최신 SEP %s 가 130일 넘게 오래됨' % S['d'])
if S:
    ok(S['cols'][-1] == 'LR' and len(S['cols']) >= 4 and S['cols'][0] == S['d'][:4], 'SEP 열 (올해 … 장기)', S['cols'])
    for k in ('ff', 'pcec', 'pce', 'unrate', 'gdp'):
        v = S['v'].get(k, {})
        ok(len(v.get('md', [])) == len(S['cols']) and all(x is None or -10 < x < 20 for x in v['md']), 'SEP %s 중앙값' % k, v.get('md'))
        ok(all(r is None or (r[0] <= m_ <= r[1] if m_ is not None else True) for r, m_ in zip(v.get('rg', []), v.get('md', []))), 'SEP %s 중앙값이 범위 안' % k)
    D = S['dots']; tot = [sum(c[i] for c in D['n']) for i in range(len(D['cols']))]
    ok(D['cols'] == S['cols'] and 15 <= max(tot) <= 19 and all(a > b for a, b in zip(D['lv'], D['lv'][1:])), '점도표 (열 = SEP 열 · 위원 15~19명 · 금리 내림차순)', (D['cols'], tot))
    # 점도표 중앙값 = 표 1 의 기준금리 중앙값 (반올림 0.1 — 연준이 표에 소수 한 자리로 적음)
    for i, c in enumerate(D['cols']):
        pts = sorted(v for v, cnt in zip(D['lv'], D['n']) for _ in range(cnt[i]))
        if pts:
            n_ = len(pts); med = pts[n_ // 2] if n_ % 2 else (pts[n_ // 2 - 1] + pts[n_ // 2]) / 2
            ok(abs(med - S['v']['ff']['md'][i]) <= 0.051, '점도표 %s 중앙값 %.3f = 표 1 %.1f (연준 반올림 차이 0.05 안)' % (c, med, S['v']['ff']['md'][i]))
ok(len(d.get('seph', [])) >= 15, '지난 SEP 중앙값 목록')
F_ = d.get('fut') or {}
R = F_.get('rows', [])
ok(len(R) >= 6 and all(90 < r[2] <= 100.5 for r in R) and all(U.ym_add(a[0], 1) == b[0] for a, b in zip(R, R[1:])), '연방기금 선물 (6개월 이상 · 달 연속 · 가격 범위)', R[:2])
if R and E:
    ok(abs((100 - R[0][2]) - E['v']) < 1.0, '선물 이번 달 금리가 실효금리와 1%p 안', (R[0], E))
NW = d.get('now') or {}
ok(NW.get('yoy') and all(set(x['v']) <= {'cpi', 'cpic', 'pce', 'pcec'} and all(-5 < v < 20 for v in x['v'].values()) for x in NW['yoy']), '물가 나우캐스트 (전년 대비)', NW.get('yoy', [])[-1:] if NW else None)
if NW.get('yoy') and age(NW['yoy'][-1]['at']) > 10:
    WARN.append('물가 나우캐스트가 10일 넘게 오래됨 %s' % NW['yoy'][-1]['at'])
G = d.get('gdpnow') or {}
ok(G and -30 < G.get('v', 99) < 30 and __import__('re').match(r'^\d{4}Q[1-4]$', G.get('q', '')), 'GDPNow', G)
C = d.get('cal', [])
ok(C and all(c['d'] >= (today - datetime.timedelta(days=1)).isoformat() for c in C) and {'claims'} <= {c['k'] for c in C}, '발표 일정 (지난 날짜 없음)', C[:3])
for k in ('cpi', 'jobs', 'pce'):
    if k not in {c['k'] for c in C}:
        WARN.append('발표 일정에 %s 없음 (원본이 막혔거나 아직 다음 해 일정 미공개)' % k)
if d.get('errs'):
    WARN.append('이번 갱신 중 받지 못한 자료(직전 값 유지): ' + ' | '.join(d['errs'])[:600])
for w in WARN:
    print('WARN', w)
print('확인 %d개 통과 · 실패 %d' % (oks, fails))
sys.exit(1 if fails else 0)
