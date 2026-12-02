#!/usr/bin/env python3
"""
달러·금·미국 주식 장기 월별 자료 → data/dollar_hist.json
(투자 공부 글 '달러는 어떻게 기축통화가 되었나' 3편의 자동 숫자·그래프 · scripts/data_facts.py 의 usd.* 키)

· cpi  : 미국 소비자물가지수 CPIAUCNS (1913-01~ · 월 · 계절조정 안 함)            — FRED
· curr : 시중에 풀린 현금(유통 화폐) CURRCIR (1917-08~ · 10억 달러)               — FRED
         CURRCIR 가 끝난 뒤의 달은 MBCURRCIR(본원통화 중 유통 화폐 · 1959~)로 이어 붙임
         (두 자료가 겹치는 달의 비율이 0.98~1.02 일 때만 · 아니면 이어 붙이지 않음)
· m2   : 광의통화 M2 (M2SL · 1959-01~ · 10억 달러 · 계절조정)                     — FRED
· gold : 금 1온스 월평균 가격(달러) (1833-01~)                                     — datahub core/gold-prices (월별)
· spx  : S&P 500 월평균 지수 p · 연간 배당 d · 실러 물가지수 c (1871-01~ · 로버트 실러 자료) — datahub core/s-and-p-500
         (최근 몇 달은 배당 d 가 비어 있음 — 쓰는 쪽에서 마지막 배당을 이어 씀)
· 받기에 실패한 자료는 직전 파일 값을 그대로 둠(한 곳이 잠시 막혀도 글이 깨지지 않게) · 새 자료가 예전보다 짧아지면 예전 것 유지
· 표준 라이브러리만 · .github/workflows/update-dollar-hist.yml 이 매주 실행(바뀔 때만 커밋)
"""
import csv, datetime, io, json, os, sys, time, urllib.request

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'data', 'dollar_hist.json')
UA = 'Mozilla/5.0 (d-capitalism.com data bot)'
FRED = 'https://fred.stlouisfed.org/graph/fredgraph.csv?id='
GOLD = 'https://raw.githubusercontent.com/datasets/gold-prices/main/data/monthly.csv'
SPX = 'https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv'


def get(url, tries=3):
    last = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=90) as r:
                return r.read().decode('utf-8')
        except Exception as e:
            last = e
            time.sleep(3 * (i + 1))
    raise RuntimeError(f'{url} — {last}')


def ym(s):
    return s[:7]


def ym_next(m):
    y, mo = int(m[:4]), int(m[5:7])
    return f'{y + (mo == 12)}-{mo % 12 + 1:02d}'


FILLED = {}   # 자료 이름 → 앞뒤 달 사이를 메운 달 목록 (예: 2025-10 미국 정부 업무 정지로 CPI 가 발표되지 않음)


def monthly(rows, name=''):
    """[(YYYY-MM, 값)] → (첫 달, [값...]) · 2달 이하로 빠진 달은 앞뒤 값의 기하 평균으로 메우고 기록 · 더 길게 빠지면 오류"""
    rows = sorted(rows)
    out, m = [], rows[0][0]
    for k, v in rows:
        gap = []
        while k != m:
            gap.append(m)
            m = ym_next(m)
            if len(gap) > 2:
                raise ValueError(f'빠진 달이 3달 넘음 {gap[0]}~')
        if gap:
            prev = out[-1]
            if prev is None or v is None:
                out += [None] * len(gap)
            else:
                n = len(gap) + 1
                out += [round(prev * (v / prev) ** (i / n), 4) for i in range(1, n)]
                FILLED.setdefault(name, []).extend(gap)
        out.append(v)
        m = ym_next(m)
    return rows[0][0], out


def fred(sid):
    rows = []
    for r in list(csv.reader(io.StringIO(get(FRED + sid))))[1:]:
        if len(r) >= 2 and r[1] not in ('', '.'):
            rows.append((ym(r[0]), float(r[1])))
    return rows


def series_from(start, vals):
    m, out = start, []
    for v in vals:
        out.append((m, v))
        m = ym_next(m)
    return out


def build_curr():
    a = dict(fred('CURRCIR'))
    b = dict(fred('MBCURRCIR'))
    last = max(a)
    ov = [k for k in a if k in b and k > '2015']
    ratio = sorted(a[k] / b[k] for k in ov)[len(ov) // 2] if ov else 0
    rows = sorted(a.items())
    if 0.98 <= ratio <= 1.02:
        rows += [(k, round(v * ratio, 3)) for k, v in sorted(b.items()) if k > last]
    else:
        print(f'  ※ CURRCIR·MBCURRCIR 비율 {ratio:.3f} — 이어 붙이지 않음', file=sys.stderr)
    return rows, last


def build_gold():
    rows = []
    for r in list(csv.reader(io.StringIO(get(GOLD))))[1:]:
        if len(r) >= 2 and r[1]:
            rows.append((ym(r[0]), round(float(r[1]), 3)))
    return rows


def build_spx():
    p, d, c = [], [], []
    for r in csv.DictReader(io.StringIO(get(SPX))):
        k = ym(r['Date'])
        if r['SP500']:
            p.append((k, round(float(r['SP500']), 3)))
            d.append((k, round(float(r['Dividend']), 4) if r.get('Dividend') else None))
            c.append((k, round(float(r['Consumer Price Index']), 3) if r.get('Consumer Price Index') else None))
    return p, d, c


def main():
    old = json.load(open(OUT, encoding='utf-8')) if os.path.isfile(OUT) else {}
    new = dict(old)
    src = dict(old.get('src', {}))
    jobs = {
        'cpi': lambda: (fred('CPIAUCNS'), 'FRED CPIAUCNS (미국 노동통계국 소비자물가지수, 계절조정 안 함)'),
        'm2': lambda: ([(k, round(v, 1)) for k, v in fred('M2SL')], 'FRED M2SL (연준 광의통화 M2, 계절조정, 10억 달러)'),
        'gold': lambda: (build_gold(), 'datahub core/gold-prices 월별 (금 1온스 달러 월평균)'),
    }
    for key, job in jobs.items():
        try:
            rows, s = job()
            st, v = monthly(rows, key)
            if key in old and len(v) < len(old[key]['v']):
                raise ValueError(f'자료가 짧아짐 {len(old[key]["v"])} → {len(v)}')
            new[key] = {'start': st, 'v': v}
            src[key] = s
        except Exception as e:
            print(f'  ※ {key} 받기 실패 — 직전 값 유지: {e}', file=sys.stderr)
    try:
        rows, last = build_curr()
        st, v = monthly(rows, 'curr')
        if 'curr' in old and len(v) < len(old['curr']['v']):
            raise ValueError('자료가 짧아짐')
        new['curr'] = {'start': st, 'v': v, 'currcir_end': last}
        src['curr'] = f'FRED CURRCIR (유통 화폐, 10억 달러) · {ym_next(last)}부터는 MBCURRCIR 로 이어 붙임'
    except Exception as e:
        print(f'  ※ curr 받기 실패 — 직전 값 유지: {e}', file=sys.stderr)
    try:
        p, d, c = build_spx()
        st, pv = monthly(p, 'spx')
        _, dv = monthly(d, 'spx_d')
        _, cv = monthly(c, 'spx_d')
        if 'spx' in old and len(pv) < len(old['spx']['p']):
            raise ValueError('자료가 짧아짐')
        new['spx'] = {'start': st, 'p': pv, 'd': dv, 'c': cv}
        src['spx'] = 'datahub core/s-and-p-500 (로버트 실러 S&P 500 월평균 지수·연간 배당·물가지수 c — 1913년 전 물가에 씀)'
    except Exception as e:
        print(f'  ※ spx 받기 실패 — 직전 값 유지: {e}', file=sys.stderr)
    need = ('cpi', 'm2', 'gold', 'curr', 'spx')
    miss = [k for k in need if k not in new]
    if miss:
        sys.exit(f'자료가 없음: {miss}')
    new['unit'] = 'month'
    new['src'] = src
    new['filled'] = {k: v for k, v in FILLED.items() if k != 'spx_d'} if FILLED else old.get('filled', {})
    body = {k: new[k] for k in ('unit', 'src', 'filled') + need}
    same = {k: old.get(k) for k in body} == body
    if same:
        print('변경 없음')
        return
    body['updated'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    with open(OUT + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(body, f, ensure_ascii=False, separators=(',', ':'))
    os.replace(OUT + '.tmp', OUT)
    for k in need:
        s = body[k]
        n = len(s.get('v') or s.get('p'))
        end = s['start']
        for _ in range(n - 1):
            end = ym_next(end)
        print(f'  {k}: {s["start"]} ~ {end} ({n}달)')


if __name__ == '__main__':
    main()
