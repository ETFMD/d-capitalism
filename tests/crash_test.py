#!/usr/bin/env python3
"""[CRASH] 미국과 한국 증시의 대폭락 — scripts/update_crash.py 함수 시험 + data/crash.json · data/crash/<지수>.json 자료 검사

  python3 tests/crash_test.py            # 함수 + 자료
  python3 tests/crash_test.py --no-data  # 함수만

자료 검사는 '자료를 다시 계산하면 같은가'(일별 파일 → 같은 판정 함수 → crash.json)와 '알려진 역사적 폭락이 제 날짜·값으로 있는가'를 봅니다.
늦은 자료(원본 사정)는 경고(WARN)만 — 실패는 커밋을 막음(Actions)."""
import contextlib, datetime, io, json, os, sys, tempfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import update_crash as U   # noqa: E402

OK, BAD, WARN = [], [], []


def ck(c, msg):
    (OK if c else BAD).append(msg)
    if not c:
        print('  실패:', msg)


def warn(msg):
    WARN.append(msg)
    print('  WARN', msg)


def ser(vals, start='2000-01-03'):
    d = datetime.date.fromisoformat(start)
    out = []
    for v in vals:
        out.append((d.isoformat(), float(v)))
        d += datetime.timedelta(days=1)
    return out


def path(pts, step=1.0):
    """꺾은선 꼭짓점 [100, 120, 90, ...] → 일별 값(꼭짓점 사이를 step 간격으로)"""
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(abs(b - a) / step))
        out += [a + (b - a) * i / n for i in range(1, n + 1)]
    return out


def functions():
    print('[함수]')
    # 1. 지그재그 — 하락 한 번
    s = ser(path([100, 120, 90, 130]))
    L = U.legs(s, 0.2)
    ck(len(L) == 1 and s[L[0][0]][1] == 120 and s[L[0][1]][1] == 90, '지그재그: 120 → 90 한 번 %s' % [(s[a][1], s[b][1]) for a, b, _ in L])
    # 2. 묶기 — 20% 반등 뒤 앞 고점 못 넘고 더 낮은 저점 → 하나
    s = ser(path([100, 80, 98, 70, 110]))
    C = U.crashes(s)
    ck(len(C) == 1 and s[C[0]['h']][1] == 100 and s[C[0]['t']][1] == 70 and len(C[0]['legs']) == 2, '묶기: 100 → 70 하나(세부 2) %s' % [(s[c['h']][1], s[c['t']][1], len(c['legs'])) for c in C])
    # 3. 안 묶기 — 다음 저점이 앞 저점보다 높음
    s = ser(path([100, 75, 95, 76, 110]))
    C = U.crashes(s)
    ck(len(C) == 2 and [s[c['t']][1] for c in C] == [75, 76], '안 묶기: 75 · 76 따로 %s' % [(s[c['h']][1], s[c['t']][1]) for c in C])
    # 4. 안 묶기 — 다음 고점이 앞 고점을 넘음(회복 뒤 새 폭락)
    s = ser(path([100, 75, 105, 70, 120]))
    C = U.crashes(s)
    ck(len(C) == 2 and C[0]['rec'] is not None, '고점 회복 뒤 새 폭락은 따로 %s' % [(s[c['h']][1], s[c['t']][1]) for c in C])
    # 4-1. 바로 다음 구간끼리만 묶음 — 사이에 따로 센 폭락(저점이 더 높음)이 있으면 그 뒤 더 낮은 저점도 따로
    s = ser(path([100, 50, 70, 55, 90, 40, 120]))
    C = U.crashes(s)
    ck([(s[c['h']][1], s[c['t']][1]) for c in C] == [(100, 50), (70, 55), (90, 40)], '바로 다음 구간끼리만 묶기 %s' % [(s[c['h']][1], s[c['t']][1]) for c in C])
    # 5. 저점 넓히기 — 20% 반등 뒤 20% 못 되는 하락으로 더 낮은 저점(고점 회복 전) → 그 저점
    s = ser(path([100, 80, 96.8, 78, 101]))
    C = U.crashes(s)
    ck(len(C) == 1 and abs(s[C[0]['t']][1] - 78) < 1e-9, '저점 넓히기: 78 %s' % [(s[c['h']][1], s[c['t']][1]) for c in C])
    # 6. 회복은 고점 종가를 '넘은' 날(같은 값은 아님)
    s = ser([100, 70, 80, 100, 100, 100.5])
    C = U.crashes(s)
    ck(len(C) == 1 and C[0]['rec'] == 5, '회복 = 고점 초과 첫날 %s' % C)
    # 7. 진행 중 — 마지막 하락이 아직 20% 반등 전
    s = ser(path([100, 120, 90, 95]))
    C = U.crashes(s)
    ck(len(C) == 1 and C[0]['rec'] is None and s[C[0]['t']][1] == 90, '진행 중 폭락(회복 없음) %s' % C)
    # 8. 조정 — 폭락 기간 밖 10~20%만
    s = ser(path([100, 85, 110, 80, 115, 100, 130]))
    C = U.crashes(s)
    K = U.corrections(s, C)
    got = sorted(round(s[j][1] / s[i][1] - 1, 4) for i, j, _ in K)
    ck(len(C) == 1 and got == sorted([round(85 / 100 - 1, 4), round(100 / 115 - 1, 4)]), '조정 2번(−15%% · −13.0%%) · 폭락 1번 %s %s' % (got, len(C)))
    # 9. 구간 경계
    ck([U.bucket(x) for x in (-19.99, -20, -29.99, -30, -40, -49.99, -50, -89)] == ['c10', 'c20', 'c20', 'c30', 'c40', 'c40', 'c50', 'c50'], '낙폭 구간 경계')
    # 10. 보관본 이어 붙이기
    old = ser([100 + i for i in range(30)])
    new = [(d, v) for d, v in old[20:]] + [('2000-02-03', 200.0)]
    m = U.merge('t', old, new)
    ck(len(m) == 31 and m[-1] == ('2000-02-03', 200.0) and m[:20] == old[:20], '이어 붙이기')
    bad = [(d, v * 1.05) for d, v in old[10:]]
    n0 = len(U.ERRS)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):   # 일부러 넣은 이상 — '오류:' 줄이 로그에 섞이지 않게 받아서 확인
        m2 = U.merge('t', old, bad)
    ck(m2 == old and len(U.ERRS) == n0 + 1 and buf.getvalue().startswith('오류: t'), '원본 이상(5일 넘게 0.2% 넘게 다름) → 보관본 그대로 · 오류 기록')
    U.ERRS[:] = U.ERRS[:n0]
    # 11. 일별 파일 저장·읽기
    d0 = U.DDIR
    with tempfile.TemporaryDirectory() as td:
        U.DDIR = td
        rows = [('1980-01-04', 100.0), ('1980-01-05', 100.15), ('1980-01-07', 102.53), ('1999-12-31', 1028.07), ('2026-12-04', 5241.55)]
        U.save_px('x', rows)
        ck(U.load_px('x') == rows, '일별 파일 저장·읽기 같음')
        o = json.load(open(os.path.join(td, 'x.json')))
        ck(o.get('updated') and o.get('last') == '2026-12-04', '일별 파일 updated·last')
    U.DDIR = d0
    # 12. 한국 장 끝(15:30 + 20분) 전 오늘 봉 빼기
    K_ = U.KST
    ck(U.kr_open_day(datetime.datetime(2026, 12, 7, 15, 49, tzinfo=K_)) == '2026-12-07', '한국 15:49 → 오늘 봉 뺌')
    ck(U.kr_open_day(datetime.datetime(2026, 12, 7, 15, 50, tzinfo=K_)) is None, '한국 15:50 → 오늘 봉 씀')
    ck(U.kr_open_day(datetime.datetime(2026, 12, 5, 11, 0, tzinfo=K_)) is None, '토요일 → 없음')
    # 13. PER 계산(가짜 자료)
    pe = U.PE.__new__(U.PE)
    pe.px = {'spx': {'2000-03-24': 1527.46, '2013-05-01': 1582.7, '1990-01-02': 359.69}, 'kospi': {'2008-10-24': 938.75, '2008-10-31': 1113.06}, 'ixic': {'1990-01-02': 459.33}, 'dji': {'1920-01-02': 105.0}, 'sox': {'2005-01-07': 400.0}}
    pe.sh = {'2000-03': 50.0, '2001-03': 45.0, '1990-01': 22.0, '1991-01': 20.0, '1920-01': 10.0}
    pe.shp = {'1920-01': 7.0}
    pe.spy = {'2013-05-01': {'pe_ttm': 16.2, 'pe_ntm': 15.1, 'est': 0}}
    pe.qqq, pe.soxx = {}, {}
    pe.soxref = [('2005-01-07', 30.5)]
    pe.kper = {'200810': 8.84}
    pe.man = {'kospi': {'2008-10-24': {'f': 6.27, 'ft': 'c', 'src': 'x', 'url': 'u'}}}
    pe.used_man = set()
    a = pe.at('spx', '2000-03-24')
    ck(a and a['t'] == round(1527.46 / 50, 1) and a['f'] == round(1527.46 / 45, 1) and a['ft'] == 'r' and a['ts'] == 'shiller', '실러 후행·선행(1년 뒤 실제) %s' % a)
    a = pe.at('spx', '2013-05-01')
    ck(a and a['t'] == 16.2 and a['f'] == 15.1 and a['ts'] == 'spy' and a['ft'] == 'r', '2012년부터 SPY 계산 %s' % a)
    a = pe.at('kospi', '2008-10-24')
    ck(a and a['t'] == round(8.84 * 938.75 / 1113.06, 1) and a['f'] == 6.3 and a['fs'] == 'm' and a.get('m', {}).get('url') == 'u', 'ECOS 달 말 PER × 그날/달 말 종가 + 기사 선행 %s' % a)
    ck(('kospi', '2008-10-24') in pe.used_man, '쓴 기사 값 기록')
    a = pe.at('ixic', '1990-01-02')
    ck(a and 't' not in a and 'f' not in a and a.get('ref') == {'t': round(359.69 / 22, 1), 'f': round(359.69 / 20, 1), 's': 'shiller'}, '나스닥 2012 전 = 같은 날 S&P 500 참고만 %s' % a)
    a = pe.at('dji', '1920-01-02')
    ck(a and a['ref']['t'] == 0.7 and 't' not in a, '다우 1928 전 = 실러 그달 평균 지수 ÷ 이익(참고) %s' % a)
    a = pe.at('sox', '2005-01-07')
    ck(a and a['f'] == 30.5 and a['ft'] == 'c' and a['fs'] == 'soxref' and 't' not in a, 'SOX 2013 전 = 선행(당시 예상)만 %s' % a)
    # 14. 같은 사건 표 — 폭락 아닌 지수는 같은 기간 최대 낙폭
    idx = {'spx': {'cr': [{'ev': 'e', 'n': 1, 'mdd': -30.0, 'h': ['2000-01-05', 1], 't': ['2000-01-20', 1]}]},
           'dji': {'cr': [{'ev': 'e', 'n': 3, 'mdd': -25.0, 'h': ['2000-01-03', 1], 't': ['2000-01-25', 1]}]},
           'kospi': {'cr': []}, 'ixic': {'cr': []}, 'sox': {'cr': []}}
    pxx = {'spx': ser(path([100, 70])), 'dji': ser(path([100, 75])), 'kospi': ser(path([100, 110, 95, 120], 0.5)), 'ixic': ser(path([100, 90])), 'sox': ser([100] * 5, '2001-01-01')}
    X = U.cross_events(idx, pxx)
    ck(len(X) == 1 and X[0]['w'] == ['2000-01-03', '2000-01-25'] and X[0]['v']['spx']['n'] == 1 and X[0]['v']['dji']['n'] == 3, '같은 사건: 폭락 지수 %s' % X)
    ks = [r for r in pxx['kospi'] if '2000-01-03' <= r[0] <= '2000-01-25']
    pk, best = ks[0][1], 0
    for d, v in ks:
        pk = max(pk, v); best = min(best, v / pk - 1)
    ck(X and abs(X[0]['v']['kospi']['mdd'] - round(best * 100, 2)) < 1e-9 and X[0]['v']['kospi'].get('x') == 1, '같은 사건: 폭락 아닌 지수 기간 낙폭 %s / %s' % (X and X[0]['v'].get('kospi'), best))
    ck(X and 'sox' not in X[0]['v'], '같은 사건: 그 기간 자료 없는 지수는 비움')


# 알려진 폭락 — (지수, 고점 날짜, 고점, 저점 날짜, 저점) — 공개 역사 자료와 같은 종가
KNOWN = [
    ('spx', '1929-09-16', 31.86, '1932-06-01', 4.40), ('spx', '1973-01-11', 120.24, '1974-10-03', 62.28), ('spx', '1987-08-25', 336.77, '1987-12-04', 223.92),
    ('spx', '2000-03-24', 1527.46, '2002-10-09', 776.76), ('spx', '2007-10-09', 1565.15, '2009-03-09', 676.53), ('spx', '2020-02-19', 3386.15, '2020-03-23', 2237.40),
    ('spx', '2022-01-03', 4796.56, '2022-10-12', 3577.03),
    ('dji', '1929-09-03', 381.17, '1932-07-08', 41.22), ('dji', '1987-08-25', 2722.42, '1987-10-19', 1738.74), ('dji', '2007-10-09', 14164.53, '2009-03-09', 6547.05),
    ('ixic', '2000-03-10', 5048.62, '2002-10-09', 1114.11), ('ixic', '2007-10-31', 2859.12, '2009-03-09', 1268.64),
    ('kospi', '1989-04-01', 1007.77, '1992-08-21', 459.07), ('kospi', '1994-11-08', 1138.75, '1998-06-16', 280.00), ('kospi', '2007-10-31', 2064.85, '2008-10-24', 938.75),
    ('kospi', '2018-01-29', 2598.19, '2020-03-19', 1457.64),
    ('sox', '2000-03-10', 1332.73, '2002-10-09', 214.06),
]
START = {'kospi': ('1980-01-04', 100.0), 'spx': ('1927-12-30', 17.66), 'ixic': ('1971-02-05', 100.0), 'sox': ('1994-05-04', 119.03), 'dji': ('1896-10-07', None)}


def data():
    print('[자료]')
    d = json.load(open(U.OUT, encoding='utf-8'))
    ck(d.get('order') == [s['k'] for s in U.IDX] and set(d['idx']) == set(d['order']), '지수 5개 · 차례')
    ck(not d.get('errs'), '만들 때 오류 없음 %s' % d.get('errs'))
    ck(isinstance(d.get('warns', []), list), '경고 목록 형식 %s' % d.get('warns'))
    evs = {e['id']: e for e in U.load_events()}
    pes = set(d['pesrc'])
    today = datetime.date.today()
    for k in d['order']:
        v, px = d['idx'][k], U.load_px(k)
        nm = v['name']
        ck(len(px) > 5000, '%s 일별 %d개' % (nm, len(px)))
        ck(px[0][0] == START[k][0] and (START[k][1] is None or abs(px[0][1] - START[k][1]) < 0.01), '%s 첫날 %s' % (nm, px[0]))
        ck(all(a[0] < b[0] for a, b in zip(px, px[1:])) and all(x[1] > 0 for x in px), '%s 날짜 차례·값 > 0' % nm)
        big = [(a[0], b[0], round(b[1] / a[1] - 1, 3)) for a, b in zip(px, px[1:]) if abs(b[1] / a[1] - 1) > 0.25]
        ck(not big, '%s 하루 ±25%% 넘는 변화 없음 %s' % (nm, big[:3]))
        gap = [(a[0], b[0]) for a, b in zip(px, px[1:]) if (datetime.date.fromisoformat(b[0]) - datetime.date.fromisoformat(a[0])).days > 12]
        okgap = {('1914-07-30', '1914-12-12'), ('1933-03-03', '1933-03-15')}
        ck(all(g in okgap for g in gap), '%s 12일 넘는 빈 곳은 거래소 휴장만 %s' % (nm, gap[:4]))
        lag = (today - datetime.date.fromisoformat(px[-1][0])).days
        if lag > 6:
            warn('%s 마지막 종가 %s (%d일 전)' % (nm, px[-1][0], lag))
        ck(v['last'] == [px[-1][0], U.rnd(px[-1][1])] and v['first'][0] == px[0][0], '%s first·last = 일별 파일' % nm)
        # 다시 계산하면 같은가
        C = U.crashes(px)
        ck(len(C) == len(v['cr']) and all(px[c['h']][0] == x['h'][0] and px[c['t']][0] == x['t'][0] and (px[c['rec']][0] if c['rec'] is not None else None) == x.get('rec')
                                           for c, x in zip(C, v['cr'])), '%s 폭락 목록 = 일별 파일로 다시 계산' % nm)
        K = U.corrections(px, C)
        ck(len(K) == len(v['corr']) == v['cnt']['c10'], '%s 조정 수 = 다시 계산 = 표 (%d)' % (nm, len(K)))
        ck(sum(v['cnt'][b] for b in ('c20', 'c30', 'c40', 'c50')) == v['st']['n'] == len(v['cr']), '%s 구간 합 = 폭락 수' % nm)
        ath = max(range(len(px)), key=lambda i: (px[i][1], i))
        ck(v['now']['ath'] == [px[ath][0], U.rnd(px[ath][1])] and abs(v['now']['ddath'] - round((px[-1][1] / px[ath][1] - 1) * 100, 2)) < 0.011, '%s 최고가·지금 낙폭' % nm)
        P = dict(px)
        for x in v['cr']:
            tag = '%s #%d %s' % (nm, x['n'], x['h'][0])
            ck(x['mdd'] <= -20 and x['h'][0] < x['t'][0] and abs(x['mdd'] - round((x['t'][1] / x['h'][1] - 1) * 100, 2)) < 0.011, tag + ' 낙폭·날짜')
            ck(abs(P[x['h'][0]] - x['h'][1]) < 0.006 and abs(P[x['t'][0]] - x['t'][1]) < 0.006, tag + ' 고점·저점 값 = 일별')
            ck(x['b'] == U.bucket(x['mdd']), tag + ' 구간')
            seg = [r for r in px if x['h'][0] <= r[0] <= (x.get('rec') or '9999')]
            ck(max(r[1] for r in seg if r[0] < (x.get('rec') or '9999')) <= x['h'][1] + 1e-9, tag + ' 회복 전 고점 넘은 날 없음')
            nx = next((y['h'][0] for y in v['cr'] if y['h'][0] > x['h'][0]), '9999')   # 저점 = 고점부터 (회복일 · 다음 폭락 고점) 전까지 최저
            ck(min(r[1] for r in seg if r[0] < nx) >= x['t'][1] - 1e-9, tag + ' 다음 폭락·회복 전 저점보다 낮은 날 없음')
            if x.get('rec'):
                ck(P[x['rec']] > x['h'][1] and x['rec'] > x['t'][0], tag + ' 회복일')
            else:
                ck(x is v['cr'][-1] and x.get('on') == 1, tag + ' 진행 중은 마지막 하나만')
            if x.get('legs'):
                ck(x['legs'][0][0] == x['h'][0] and min(l[3] for l in x['legs']) >= x['t'][1] - 1e-9, tag + ' 세부 구간')
            if x.get('ev'):
                e = evs.get(x['ev'])
                ck(e and x['ev'] in d['ev'] and e.get('why') and e.get('src') and e.get('name'), tag + ' 사유 ' + str(x.get('ev')))
            elif x.get('on'):
                warn(tag + ' 진행 중 폭락에 사유가 아직 없음(화면: 사유 정리 전)')
            else:
                ck(False, tag + ' 사유 없음')
            for w in ('h', 't'):
                p = (x.get('pe') or {}).get(w)
                if not p:
                    continue
                ck((p.get('t') is None or 0 < p['t'] < 400) and (p.get('f') is None or 0 < p['f'] < 300), tag + ' PER 범위 %s' % p)
                ck(all(p.get(s) in pes for s in ('ts', 'fs') if p.get(s)) and (p.get('f') is None or p.get('ft') in ('r', 'm', 'c')), tag + ' PER 출처 키')
                if p.get('ref'):
                    ck(k in ('dji', 'ixic') and p.get('t') is None and p.get('f') is None and p['ref']['s'] in pes, tag + ' S&P 500 참고는 다우·나스닥 빈칸에만')
        for c in v['corr']:
            ck(-20 < c[4] <= -10 and c[0] < c[2], '%s 조정 %s %s' % (nm, c[0], c[4]))
    # 알려진 폭락
    for k, hd, hv, td, tv in KNOWN:
        x = next((x for x in d['idx'][k]['cr'] if x['h'][0] == hd), None)
        ck(x and x['t'][0] == td and abs(x['h'][1] - hv) < 0.006 and abs(x['t'][1] - tv) < 0.006, '알려진 폭락 %s %s %.2f → %s %.2f (%s)' % (k, hd, hv, td, tv, x and (x['t'], x['h'])))
    # 다우 이음매(1991 MeasuringWorth → 1992 야후)
    dj = dict(U.load_px('dji'))
    ck(abs(dj['1992-01-02'] / dj['1991-12-31'] - 1) < 0.03, '다우 1991-12-31 → 1992-01-02 이음매')
    ck(abs(dj['1929-09-03'] - 381.17) < 0.005 and abs(dj['1906-01-19'] - 75.4541) < 0.005, '다우 MeasuringWorth 값(1929 공식 값 · 1906 조정값)')
    # 같은 사건 표
    for r in d['xev']:
        n = sum(1 for c in r['v'].values() if not c.get('x'))
        ck(n >= 2 and r['w'][0] <= r['w'][1] and r['ev'] in d['ev'], '같은 사건 %s 폭락 지수 %d' % (r['ev'], n))
    # 화면 설명 글의 숫자 = 자료 (FAQ: 2009년 3월 S&P 500 후행 98배 · 선행 11배 · 2025년 S&P 500 −18.9%)
    x = next(x for x in d['idx']['spx']['cr'] if x['t'][0] == '2009-03-09')
    ck(int(x['pe']['t']['t']) == 98 and round(x['pe']['t']['f']) == 11, 'FAQ 2009년 3월 S&P 500 PER 98·11 = 자료 %s' % x['pe']['t'])
    g = next((r for r in d['xev'] if r['ev'] == 'gl2024'), None)
    ck(g and g['v']['spx'].get('x') and abs(g['v']['spx']['mdd'] + 18.9) < 0.05, 'FAQ 2025년 S&P 500 −18.9%% = 자료 %s' % (g and g['v'].get('spx')))
    # 사유 표의 지수·날짜 범위가 겹치지 않음(한 폭락 = 사건 하나)
    for k in d['order']:
        for x in d['idx'][k]['cr']:
            m = [e['id'] for e in evs.values() for a in e.get('at', []) if a[0] == k and a[1] <= x['h'][0] <= a[2]]
            ck(len(m) <= 1, '%s %s 사건 겹침 %s' % (k, x['h'][0], m))
    # 기사 PER 값은 모두 쓰임(날짜가 폭락 고점·저점과 맞음)
    man = json.load(open(U.PEMAN, encoding='utf-8'))
    for k, m in man.items():
        if k.startswith('_'):
            continue
        for dd in m:
            ck(any(x['h'][0] == dd or x['t'][0] == dd for x in d['idx'][k]['cr']), 'crash_pe.json %s %s 가 폭락 날짜와 맞음' % (k, dd))


def main():
    functions()
    if '--no-data' not in sys.argv:
        data()
    print('확인 %d개 통과 · 실패 %d · 경고 %d' % (len(OK), len(BAD), len(WARN)))
    return 1 if BAD else 0


if __name__ == '__main__':
    sys.exit(main())
