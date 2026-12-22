#!/usr/bin/env python3
"""[USIDX] data/usidx/*.json 자료 검사 — 갱신 워크플로(update-usidx.yml)가 커밋 전에 돌림 · 회귀 테스트에서도 돌림
· 요약 · 일별 PER · 구성 종목 표 · 기업 상세 파일의 꼴과 값의 범위, 서로 맞는지(요약 = 일별 PER 마지막 줄 · 표 종목 = 상세 파일)
  python3 tests/usidx_test.py"""
import datetime as dt, json, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DIR = os.path.join(ROOT, 'data', 'usidx')
FAIL, N, WARN = [], [0], []
PE_WARN = 5000   # 이보다 큰 PER 은 경고만(실패 아님) — 회계 순이익이 0 에 가까우면 정상 값도 수천 배(2026-12 PANW 회계 PER 5,071.8 · 그 전엔 이 상한이 실패여서 12-03 부터 자료 갱신이 멈춤)
FCOLS = ['sym', 'ko', 'name', 'seg', 'weight', 'cur', 'mcap_usd', 'px', 'pe_ttm', 'pe_mix', 'pe_ntm', 'pe_gaap', 'pbr', 'roe', 'rev_ttm', 'rev_g',
         'opm', 'ni_ttm', 'debt', 'icr', 'dy', 'sr', 'last_q', 'since_q', 'since_a', 'nq', 'na', 'pxd', 'eps_d', 'pend', 'dup']
PCOLS = ['end', 'label', 'rev', 'rev_g', 'oi', 'opm', 'ni', 'ocf', 'icr', 'debt', 'roe', 'per', 'pbr', 'dy', 'sr', 'mcap', 'oi_est']


def ok(c, msg):
    N[0] += 1
    if not c:
        FAIL.append(msg)


def load(n):
    with open(os.path.join(DIR, n), encoding='utf-8') as f:
        return json.load(f)


def isdate(s):
    try:
        dt.date.fromisoformat(s)
        return True
    except Exception:
        return False


def funcs():
    """계산 함수 단독 확인(네트워크 없음) — 나스닥이 답하지 않을 때 야후 실적·예상으로 이어 붙이기 · 접속 차단기"""
    sys.path.insert(0, os.path.join(ROOT, 'scripts', 'usidx'))
    import common, consensus as C
    near = lambda a, b: abs(a - b) < 1e-4
    old = {'at': 0, 'sym': 'T', 'sur': [['2025-11', '2025-12-17', 4.0, 3.9], ['2026-02', '2026-03-18', 12.2, 9.1], ['2026-05', '2026-06-24', 25.11, 20.6], ['2026-08', '2026-09-30', 33.42, 31.8]],
           'fq': [['2026-11', 38.4, 40, 37, 9], ['2027-02', 43.0, 44, 42, 9], ['2027-05', 46.0, 47, 45, 9], ['2027-08', 48.0, 50, 46, 9], ['2027-11', 49.0, 50, 46, 9]], 'fy': []}
    y = {'cur': 'USD', 'sur': [['2026-02', '2026-03-18', 12.2, 9.1], ['2026-05', '2026-06-24', 25.11, 20.6], ['2026-08', '2026-09-30', 33.42, 31.8], ['2026-11', '2026-12-17', 39.93, 38.4]],
         'tr': {'0q': ['2027-02', 43.6, 44, 43, 27], '+1q': ['2027-05', 47.0, 49, 45, 27], '0y': ['2027-08', 180.4, 190, 162, 30], '+1y': ['2028-08', 206.0, 300, 128, 38]}}
    m = C.yahoo_merge('T', old, y)
    ok(m and m['sur'][-1] == ['2026-11', '2026-12-17', 39.93, 38.4] and len(m['sur']) == 5, '새로 발표된 분기를 이어 붙임 %s' % (m and m['sur']))
    ok(m and [r[:2] for r in m['fq'][:4]] == [['2027-02', 43.6], ['2027-05', 47.0], ['2027-08', 48.0], ['2027-11', 49.0]], '다음 두 분기 = 야후 · 그 뒤 = 지난 나스닥 예상 · 발표된 분기는 뺌 %s' % (m and m['fq']))
    m = C.yahoo_merge('T', None, y)
    ok(m and len(m['sur']) == 4 and near(m['fq'][2][1], 180.4 - 39.93 - 43.6 - 47.0) and len(m['fq']) >= 4 and near(sum(r[1] for r in m['fq'][3:7]), 206.0), '지난 자료가 없으면 연간 예상에서 나눔 %s' % (m and m['fq']))
    ok(C.yahoo_merge('T', dict(old, sur=[[a, b, c * 10, d] for a, b, c, d in old['sur']]), y) is None, '기준이 다르면(액면분할 등) 이어 붙이지 않음')
    # 기준은 같은데 집계처마다 조금씩 다른 회사(마이크론: 12월 새 실적이 빠져 후행 PER 10.4 ↔ 반도체 지수 분석 7.0 · 2026-12-23)
    o3 = dict(old, sur=[[a, b, round(c * 0.97, 4), d] for a, b, c, d in old['sur']]); m3 = C.yahoo_merge('T', o3, y)
    yl = y['sur'][-1]
    ok(bool(m3) and len(m3['sur']) == 5 and m3['sur'][:-1] == o3['sur'] and abs(m3['sur'][-1][2] / yl[2] - 0.97) < 2e-3,
       '조금씩(3%%) 다르면 비율로 맞춰 새 분기를 잇고 지난 분기는 그대로 %s' % (m3 and m3['sur']))
    o4 = dict(old, sur=[[a, b, round(c * (0.6 if j % 2 else 0.95), 4), d] for j, (a, b, c, d) in enumerate(old['sur'])])
    ok(C.yahoo_merge('T', o4, y) is None, '분기마다 들쭉날쭉 다르면(주식보상 등 기준 차이) 이어 붙이지 않음')
    ok(C.yahoo_merge('T', old, None) is None and C.yahoo_merge('T', old, {'cur': 'USD', 'sur': [], 'tr': {}}) is None, '야후 자료가 없으면 지난 자료 그대로')
    keep, keep_open = common.FLAKY['api.nasdaq.com'], common.urllib.request.urlopen
    hits = [0]

    def dead(*a, **k):
        hits[0] += 1
        raise TimeoutError('x')
    try:
        common.FLAKY['api.nasdaq.com'], common.urllib.request.urlopen, common.time.sleep, sl = 0, dead, (lambda s: None), common.time.sleep
        for _ in range(5):
            try:
                common.fetch('https://api.nasdaq.com/api/x')
            except Exception:
                pass
        ok(common.host_down() and hits[0] == 4, '나스닥이 연속 두 번 답하지 않으면 그 실행에서는 더 부르지 않음(요청 %d번)' % hits[0])
    finally:
        common.FLAKY['api.nasdaq.com'], common.urllib.request.urlopen, common.time.sleep = keep, keep_open, sl


def main():
    funcs()
    sm = load('summary.json')
    ok(set(sm) >= {'updated', 'fx', 'ndx', 'spx'}, 'summary 키')
    fx = sm.get('fx') or {}
    ok(fx.get('rate') and 800 < fx['rate'] < 3000, 'summary 환율 %s' % fx.get('rate'))
    for e, etf, n0, n1, cov0 in (('ndx', 'qqq', 95, 110, 75), ('spx', 'spy', 480, 520, 90)):
        s = sm[e]
        for k in ('pe_ttm', 'pe_mix', 'pe_ntm'):
            ok(s.get(k) and 5 < s[k] < 120, '%s %s %s' % (e, k, s.get(k)))
            ok(s.get(k + '_p') is not None and 0 <= s[k + '_p'] <= 100, '%s %s_p' % (e, k))
            ok(s.get(k + '_lo') and s.get(k + '_hi') and s[k + '_lo'] <= s[k] <= s[k + '_hi'], '%s %s 범위 안' % (e, k))
        ok(s.get('cov') and s['cov'] >= cov0, '%s 계산 비중 %s' % (e, s.get('cov')))
        ok(n0 <= s.get('syms', 0) <= n1, '%s 종목 수 %s' % (e, s.get('syms')))
        ok(s.get('mcap') and s['mcap'] > 1e13, '%s 시가총액 %s' % (e, s.get('mcap')))
        lv = s.get('live') or {}
        pos = lv.get('pos') or []
        ok(len(pos) >= n0 * 0.7 and abs(sum(p[1] for p in pos) - 1) < 0.01, '%s live.pos %d 비중 합 %.4f' % (e, len(pos), sum(p[1] for p in pos)))
        ok(all(p[0] and p[2] and p[2] > 0 for p in pos), '%s live.pos 티커·가격')
        ok(isdate(lv.get('d') or '') and lv.get('d') == s['date'], '%s live.d = 요약 날짜' % e)
        adj = s.get('adj') or {}
        ok(adj.get('pe_ntm') and 5 < adj['pe_ntm'] < 80 and adj.get('pe_ntm_cov', 0) > 80, '%s 조정 EPS 선행 PER %s' % (e, adj))
        # 일별 PER
        pe = load(e + '_pe.json')
        ok(pe.get('c') == ['date', etf, 'pe_ttm', 'pe_mix', 'pe_ntm', 'cov', 'est', 'hold'], '%s_pe 칸' % e)
        r = pe['r']
        ok(len(r) >= 3500 and r[0][0] <= '2012-01-31', '%s_pe 줄 %d · 시작 %s' % (e, len(r), r[0][0]))
        ok(all(r[i][0] < r[i + 1][0] for i in range(len(r) - 1)), '%s_pe 날짜 순서' % e)
        ok(r[-1][0] == s['date'] and r[-1][2] == s['pe_ttm'] and r[-1][4] == s['pe_ntm'] and r[-1][1] == s['px'], '%s 요약 = 일별 마지막 줄' % e)
        bad = [x for x in r if any(v is not None and not (0 < v < 300) for v in x[2:5])]
        ok(len(bad) < len(r) * 0.002, '%s_pe 범위 밖 PER %d줄 %s' % (e, len(bad), bad[:3]))
        bad = [x for x in r if not (x[5] is not None and 50 <= x[5] <= 100.0001)]
        ok(not bad, '%s_pe 계산 비중 50~100%% 밖 %d줄 %s' % (e, len(bad), bad[:2]))
        bad = [x for x in r if x[6] is None or not (0 <= x[6] <= 100.0001) or not isdate(x[7]) or (x[7] > x[0] and (dt.date.fromisoformat(x[7]) - dt.date.fromisoformat(x[0])).days > 100)]   # 같은 정기 조정 구간의 보유 내역은 그 구간 앞날에도 씀(최대 약 3개월)
        ok(not bad, '%s_pe est·보유 기준일 %s' % (e, bad[:2]))
        jumps = [(r[i][0], r[i - 1][4], r[i][4]) for i in range(1, len(r)) if r[i][4] and r[i - 1][4] and abs(r[i][4] / r[i - 1][4] - 1) > 0.25]
        ok(len(jumps) <= 3, '%s_pe 하루 25%% 넘는 선행 PER 변화 %d번 %s' % (e, len(jumps), jumps[:4]))
        # 구성 종목 표
        fin = load(e + '_fin.json')
        ok(fin['c']['c'] == FCOLS, '%s_fin 칸' % e)
        rows = [dict(zip(FCOLS, x)) for x in fin['c']['r']]
        ok(n0 <= len(rows) <= n1, '%s_fin 종목 수 %d' % (e, len(rows)))
        ok(len({x['sym'] for x in rows}) == len(rows), '%s_fin 티커 중복' % e)
        w = sum(x['weight'] or 0 for x in rows)
        ok(99 <= w <= 101, '%s_fin 비중 합 %.2f' % (e, w))
        ok(all(x['seg'] for x in rows), '%s_fin 업종 없음 %s' % (e, [x['sym'] for x in rows if not x['seg']][:5]))
        ok(sum(1 for x in rows if x['px'] and x['px'] > 0) >= len(rows) - 2, '%s_fin 가격 없는 종목 %s' % (e, [x['sym'] for x in rows if not x['px']]))
        ok(sum(1 for x in rows if x['mcap_usd'] and x['mcap_usd'] > 1e9) >= len(rows) - 3, '%s_fin 시가총액 없음 %s' % (e, [x['sym'] for x in rows if not x['mcap_usd']]))
        ok(sum(1 for x in rows if x['pe_ntm']) >= len(rows) * 0.9, '%s_fin 선행 PER 있는 종목 %d' % (e, sum(1 for x in rows if x['pe_ntm'])))
        ok(sum(1 for x in rows if x['ko']) >= len(rows) * 0.97, '%s_fin 한국어 이름 없는 종목 %s' % (e, [x['sym'] for x in rows if not x['ko']][:10]))
        for x in rows:
            for k in ('pe_ttm', 'pe_mix', 'pe_ntm', 'pe_gaap'):
                if x[k] is not None and not (isinstance(x[k], (int, float)) and 0 < x[k] < float('inf')):   # 0 이하·숫자 아님 = 계산 오류(적자면 None 이어야 함)
                    FAIL.append('%s %s %s %s' % (e, x['sym'], k, x[k]))
                elif x[k] is not None and x[k] >= PE_WARN:
                    WARN.append('%s %s %s %s' % (e, x['sym'], k, x[k]))
            if x['since_q']:
                p = os.path.join(DIR, 'co', x['sym'] + '.json')
                ok(os.path.exists(p), '%s 상세 파일 없음 %s' % (e, x['sym']))
        blank, cmpn, haspq = [], 0, 0
        for x in sorted(rows, key=lambda x: -(x['weight'] or 0))[:60]:    # 기업 상세 마지막 분기 시가총액이 지금 시가총액과 같은 크기(주식 수 단위 오류·한 클래스만 — 2026-11 맥도날드 2억 달러 같은 것)
            p = os.path.join(DIR, 'co', x['sym'] + '.json')
            if x['cur'] != 'USD' or not x['mcap_usd'] or not os.path.exists(p):
                continue
            co = load('co/' + x['sym'] + '.json')
            q = [dict(zip(PCOLS, r)) for r in co['q']['r']]
            haspq += 'pq' in co
            if q and co.get('pq') and x['px']:                              # 주식 수끼리 견줌 — 주가가 크게 움직인 회사(2026-12 샌디스크 분기 말 뒤 -60%)를 오류로 잡지 않게
                if q[-1]['mcap'] is None:
                    blank.append(x['sym'])
                    continue
                cmpn += 1
                k = (q[-1]['mcap'] / co['pq']) / (x['mcap_usd'] / x['px'])
                ok(0.39 <= k <= 2.55, '%s %s 상세 마지막 주식 수가 지금의 %.2f배 (시가총액 %s vs %s)' % (e, x['sym'], k, q[-1]['mcap'], x['mcap_usd']))
        ok(not haspq or cmpn >= 40, '%s 주식 수를 견준 큰 기업 %d곳(40곳 이상이어야 함)' % (e, cmpn))
        ok(len(blank) <= 3, '%s 상세 마지막 분기 시가총액이 빈 큰 기업 %s' % (e, blank))
        WARN.extend('%s %s 마지막 분기 시가총액 빈 칸' % (e, b) for b in blank)
        top = sorted(rows, key=lambda x: -(x['weight'] or 0))[:10]
        ok(all(x['last_q'] and x['last_q'] >= (dt.date.fromisoformat(s['date']) - dt.timedelta(days=200)).isoformat() for x in top if x['sym'] not in ('ASML', 'PDD', 'SPCX')),
           '%s 비중 상위 10종목 최근 분기 %s' % (e, [(x['sym'], x['last_q']) for x in top]))
    # 기업 상세
    cof = sorted(os.listdir(os.path.join(DIR, 'co')))
    ok(len(cof) >= 500, '상세 파일 %d개' % len(cof))
    for n in cof:
        d = load('co/' + n)
        ok(d.get('sym') + '.json' == n and d['q']['c'] == PCOLS and d['a']['c'] == PCOLS, '상세 꼴 %s' % n)
        for blk, gap in (('q', 10), ('a', 60)):
            ends = [x[0] for x in d[blk]['r']]
            ok(ends == sorted(ends) and len(set(ends)) == len(ends), '상세 %s %s 기간 순서' % (n, blk))
            close = [(a, b) for a, b in zip(ends, ends[1:]) if (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days < gap]
            ok(not close, '상세 %s %s 끝 날짜가 %d일 안에 붙은 기간(같은 분기 중복·10-Q 의 최근 12개월 값) %s' % (n, blk, gap, close[:2]))
    a = load('co/AAPL.json')
    q = {x[0]: dict(zip(PCOLS, x)) for x in a['q']['r']}
    ok(len(q) >= 60 and min(q) <= '2010-12-31', 'AAPL 분기 %d개 시작 %s' % (len(q), min(q)))
    last = q[max(q)]
    ok(last['rev'] and last['rev'] > 5e10 and last['ni'] and last['ni'] > 1e10 and last['mcap'] and last['mcap'] > 1e12, 'AAPL 마지막 분기 값 %s' % last)
    print('usidx_test: 검사 %d개 · 실패 %d개 · 경고 %d개' % (N[0], len(FAIL), len(WARN)))
    for f in FAIL[:40]:
        print('  FAIL', f)
    for w in WARN[:20]:   # 아주 큰 PER(순이익이 0 에 가까움) — 자료 갱신은 막지 않음 · Actions 로그에 남김
        print('  WARN PER %d배 이상(순이익 0 근처 — 값은 맞을 수 있음):' % PE_WARN, w)
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
