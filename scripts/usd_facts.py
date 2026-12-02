#!/usr/bin/env python3
"""
달러·금·미국 주식 장기 자료(data/dollar_hist.json) → 투자 공부 글 16~18 의 자동 숫자 usd.* + 그래프(SVG)
· scripts/data_facts.py 의 learn_facts() 가 불러 다른 자동 숫자와 합침 → 자료가 갱신되면(update-dollar-hist.yml) 다시 빌드할 때 글이 따라 바뀜
· 시대 구분(월 기준, 시작 달 → 끝 달 월평균 값으로 연평균 CAGR):
    E1 고전적 금본위제   1879-01(미국 금 태환 재개) → 1914-07(1차 세계대전)
    E2 전쟁과 대공황     1914-07 → 1933-03(미국 금 태환 중단 직전)
    E3 브레턴우즈        1944-07(협정) → 1971-08(닉슨 쇼크)
    E4 법정화폐(변동환율) 1971-08 → 자료 끝
· 금 가격: 1971년까지는 법으로 정한 공식 가격(1온스 20.67달러 → 1934년 35달러)이라 시대 표에선 0% 로 두고, 1971년 이후는 시장 월평균
· S&P 500 총수익(배당 재투자) = 매달 (지수 + 연간 배당 ÷ 12) ÷ 전달 지수 · 최근 몇 달 비어 있는 배당은 마지막 값을 이어 씀(실러 자료 관례)
· 1913년 전 물가는 실러 물가지수(c), 1913년부터는 FRED CPIAUCNS
· 표준 라이브러리만
"""
import json, math, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = os.path.join(ROOT, 'data', 'dollar_hist.json')
ERAS = {'e1': ('1879-01', '1914-07'), 'e2': ('1914-07', '1933-03'), 'e3': ('1944-07', '1971-08'), 'e4': ('1971-08', None)}


def ym_next(m):
    y, mo = int(m[:4]), int(m[5:7])
    return f'{y + (mo == 12)}-{mo % 12 + 1:02d}'


def years(a, b):
    return int(b[:4]) - int(a[:4]) + (int(b[5:7]) - int(a[5:7])) / 12


def ser(block, field='v'):
    out, m = {}, block['start']
    for v in block[field]:
        if v is not None:
            out[m] = v
        m = ym_next(m)
    return out


def cagr(s, a, b):
    return (s[b] / s[a]) ** (1 / years(a, b)) - 1


def pct(x, d=1, sign=False):
    v = round(x * 100, d)
    if v == 0:
        v = 0.0
    s = f'{abs(v):.{d}f}%'
    return ('−' + s) if v < 0 else (('+' + s) if sign else s)


def ym_ko(m):
    return f'{int(m[:4])}년 {int(m[5:7])}월'


def won_usd(b):
    """10억 달러 단위 → 한국어 (3.714 → 약 37억 달러 · 2485.2 → 약 2조 4,852억 달러)"""
    eok = round(b * 10)
    if eok < 10000:
        return f'약 {eok:,}억 달러'
    jo, rest = divmod(eok, 10000)
    return f'약 {jo:,}조' + (f' {rest:,}억 달러' if rest else ' 달러')


def times(x):
    return f'약 {x:,.0f}배' if x >= 20 else f'약 {x:,.1f}배'


def load():
    d = json.load(open(SRC, encoding='utf-8'))
    s = {k: ser(d[k]) for k in ('gold', 'cpi', 'curr', 'm2')}
    s['p'] = ser(d['spx'], 'p')
    s['c13'] = ser(d['spx'], 'c')   # 1913년 전 물가
    # 총수익 지수
    tr, last_d, v, prev = {}, None, 1.0, None
    dv = ser(d['spx'], 'd')
    for m in sorted(s['p']):
        if m in dv:
            last_d = dv[m]
        if prev:
            v *= (s['p'][m] + (last_d or 0) / 12) / s['p'][prev]
        tr[m] = v
        prev = m
    s['tr'] = tr
    return d, s


def cpi_at(s, m):
    """1913년부터 FRED CPI · 그 전은 실러 물가를 1913-01 에서 이어 붙임"""
    if m >= '1913-01':
        return s['cpi'][m]
    return s['c13'][m] * s['cpi']['1913-01'] / s['c13']['1913-01']


def usd_facts():
    d, s = load()
    f = {}
    end = {k: max(v) for k, v in s.items() if k in ('gold', 'cpi', 'curr', 'm2', 'p')}
    asof = min(end.values())   # 다섯 자료가 모두 있는 마지막 달
    f['usd.asof'] = ym_ko(asof)
    f['usd.gold.asof'] = ym_ko(end['gold'])
    f['usd.spx.asof'] = ym_ko(end['p'])
    E = {k: (a, b or asof) for k, (a, b) in ERAS.items()}

    # ── 돈의 양 (2편) ──
    c = s['curr']
    for k, m in (('1917', '1917-08'), ('1933', '1933-03'), ('1944', '1944-07'), ('1971', '1971-08'), ('now', asof)):
        f[f'usd.curr.{k}'] = won_usd(c[m])
    for k, (a, b) in (('a', ('1917-08', '1933-03')), ('b', ('1933-03', '1944-07')), ('c', ('1944-07', '1971-08')), ('d', ('1971-08', asof))):
        f[f'usd.curr.cagr.{k}'] = pct(cagr(c, a, b))
        f[f'usd.curr.x.{k}'] = times(c[b] / c[a])
    m2 = s['m2']
    f['usd.m2.1959'] = won_usd(m2['1959-01'])
    f['usd.m2.1971'] = won_usd(m2['1971-08'])
    f['usd.m2.now'] = won_usd(m2[asof])
    f['usd.m2.cagr.bw'] = pct(cagr(m2, '1959-01', '1971-08'))
    f['usd.m2.cagr.fiat'] = pct(cagr(m2, '1971-08', asof))
    f['usd.m2.x71'] = times(m2[asof] / m2['1971-08'])
    yoy = [(m2[m] / m2[f'{int(m[:4]) - 1}{m[4:]}'] - 1, m) for m in m2 if f'{int(m[:4]) - 1}{m[4:]}' in m2]
    pk = max(yoy)
    f['usd.m2.peak_yoy'] = pct(pk[0])
    f['usd.m2.peak_m'] = ym_ko(pk[1])
    f['usd.m2.peak_prev'] = ym_ko(f'{int(pk[1][:4]) - 1}{pk[1][4:]}')
    neg = sorted(y for y in yoy if y[1] >= '2022-01')
    f['usd.m2.low_yoy'] = pct(neg[0][0], sign=True)
    f['usd.m2.low_m'] = ym_ko(neg[0][1])
    # 물가·구매력
    f['usd.cpi.x71'] = times(cpi_at(s, asof) / cpi_at(s, '1971-08'))
    f['usd.cpi.cent71'] = f'약 {100 * cpi_at(s, "1971-08") / cpi_at(s, asof):.0f}센트'
    f['usd.cpi.cent13'] = f'약 {100 * cpi_at(s, "1913-01") / cpi_at(s, asof):.0f}센트'
    f['usd.cpi.cent44'] = f'약 {100 * cpi_at(s, "1944-07") / cpi_at(s, asof):.0f}센트'

    # ── 시대별 CAGR (3편) ──
    for k, (a, b) in E.items():
        f[f'usd.{k}.span'] = f'{ym_ko(a)} ~ {ym_ko(b)}'
        f[f'usd.{k}.yrs'] = f'{years(a, b):.0f}년'
        p_c = cagr(s['p'], a, b)
        tr_c = cagr(s['tr'], a, b)
        cpi_c = (cpi_at(s, b) / cpi_at(s, a)) ** (1 / years(a, b)) - 1
        f[f'usd.{k}.spx'] = pct(p_c)
        f[f'usd.{k}.tr'] = pct(tr_c)
        f[f'usd.{k}.cpi'] = pct(cpi_c)
        f[f'usd.{k}.real'] = pct((1 + tr_c) / (1 + cpi_c) - 1)
        f[f'usd.{k}.spx_x'] = times(s['p'][b] / s['p'][a])
    a, b = E['e4']
    g = s['gold']
    gc = cagr(g, a, b)
    cpi4 = (cpi_at(s, b) / cpi_at(s, a)) ** (1 / years(a, b)) - 1
    f['usd.gold.1971'] = f'{g[a]:,.0f}달러'
    f['usd.gold.now'] = f'{g[b]:,.0f}달러'
    f['usd.gold.cagr'] = pct(gc)
    f['usd.gold.cagr35'] = pct((g[b] / 35) ** (1 / years(a, b)) - 1)
    f['usd.gold.real'] = pct((1 + gc) / (1 + cpi4) - 1)
    f['usd.gold.x71'] = times(g[b] / g[a])
    f['usd.gold.x35'] = times(g[b] / 35)
    # 1980년 1월 고점 → 바닥 → 회복
    pk_m = max((m for m in g if '1979-06' <= m <= '1981-12'), key=lambda m: g[m])
    lo_m = min((m for m in g if pk_m < m <= '2005-12'), key=lambda m: g[m])
    f['usd.gold.pk'] = f'{g[pk_m]:,.0f}달러'
    f['usd.gold.pk_m'] = ym_ko(pk_m)
    f['usd.gold.lo'] = f'{g[lo_m]:,.0f}달러'
    f['usd.gold.lo_m'] = ym_ko(lo_m)
    f['usd.gold.dd'] = pct(g[lo_m] / g[pk_m] - 1)
    rec = next((m for m in sorted(g) if m > lo_m and g[m] >= g[pk_m]), None)
    f['usd.gold.rec_m'] = ym_ko(rec) if rec else '아직 회복하지 못함'
    f['usd.gold.rec_y'] = f'{years(pk_m, rec):.0f}년' if rec else '—'
    real = {m: g[m] / cpi_at(s, m) for m in g if m >= '1913-01' and m in s['cpi']}
    rrec = next((m for m in sorted(real) if m > lo_m and real[m] >= real[pk_m]), None)
    f['usd.gold.rrec'] = (f'{ym_ko(rrec)}에야 물가를 뺀 실질 가격으로도 1980년 고점을 넘었습니다' if rrec else
                          '물가를 뺀 실질 가격으로는 아직 1980년 고점을 넘지 못했습니다')
    # 2000년 이후 (구간에 따라 순위가 바뀐다)
    for k, a2 in (('80', '1980-01'), ('00', '2000-01')):
        f[f'usd.gold.cagr{k}'] = pct(cagr(g, a2, asof))
        f[f'usd.spx.tr{k}'] = pct(cagr(s['tr'], a2, asof))
        f[f'usd.spx.p{k}'] = pct(cagr(s['p'], a2, asof))
    f['usd.spx.1971'] = f'{s["p"]["1971-08"]:,.0f}'
    f['usd.spx.now'] = f'{s["p"][asof]:,.0f}'
    # 1971년 이후 통화량(M2)과 비교한 문장 — 자료가 바뀌어도 사실과 맞게 매번 계산
    m2c, gc4, pc4, tc4 = cagr(m2, '1971-08', asof), gc, cagr(s['p'], '1971-08', asof), cagr(s['tr'], '1971-08', asof)
    fast = [n for n, v in (('금', gc4), ('주식 지수', pc4)) if v > m2c]
    f['usd.vs_m2'] = ('금과 주식 지수는 모두 통화량보다 빨랐습니다' if len(fast) == 2 else
                      f'{fast[0]}만 통화량보다 빨랐습니다' if fast else '금과 주식 지수 모두 통화량보다 느렸습니다')
    best = max((('배당을 재투자한 주식', tc4), ('금', gc4)), key=lambda x: x[1])[0]
    f['usd.best'] = f'모두 놓고 보면 {best}이 가장 앞섰습니다'
    f['usd.chart.money'] = chart_money(s, asof)
    f['usd.chart.assets'] = chart_assets(s, asof)
    return f, f'{asof}-01'


# ── 그래프 (로그 눈금 SVG · 화면 폭에 맞춰 줄어듦 · 색은 두 테마 모두에서 보이는 고정색) ──
W, H, L, R, T, B = 480, 300, 60, 12, 16, 36
COL = {'gold': '#d4a017', 'spx': '#3182f6', 'cpi': '#8b95a1', 'curr': '#e8590c', 'm2': '#12b886'}


def _x(m, m0, m1):
    return L + (W - L - R) * years(m0, m) / years(m0, m1)


def _y(v, lo, hi):
    return T + (H - T - B) * (1 - (math.log10(v) - lo) / (hi - lo))


def _path(series, m0, m1, lo, hi, step=3, a=None):
    """m0~m1 = 가로축 처음·끝 · a = 이 선이 시작하는 달(없으면 m0) — 가로 위치는 늘 m0~m1 기준"""
    ks = [m for m in sorted(series) if (a or m0) <= m <= m1]
    ks = [m for i, m in enumerate(ks) if i % step == 0 or m == ks[-1]]
    return 'M' + ' L'.join(f'{_x(m, m0, m1):.1f},{_y(series[m], lo, hi):.1f}' for m in ks)


def _frame(m0, m1, lo, hi, bands, yfmt):
    out = []
    for a, b, label, op in bands:
        xa, xb = _x(max(a, m0), m0, m1), _x(min(b, m1), m0, m1)
        out.append(f'<rect x="{xa:.1f}" y="{T}" width="{xb - xa:.1f}" height="{H - T - B}" fill="currentColor" opacity="{op}"/>')
        out.append(f'<text x="{(xa + xb) / 2:.1f}" y="{T + 13}" text-anchor="middle" class="ch-band">{label}</text>')
    for e in range(math.ceil(lo), math.floor(hi) + 1):
        y = _y(10 ** e, lo, hi)
        out.append(f'<line x1="{L}" x2="{W - R}" y1="{y:.1f}" y2="{y:.1f}" class="ch-grid"/>')
        out.append(f'<text x="{L - 5}" y="{y + 4:.1f}" text-anchor="end" class="ch-tick">{yfmt(10 ** e)}</text>')
    y0, y1 = int(m0[:4]), int(m1[:4])
    step = 20 if y1 - y0 > 70 else 10
    for yr in range((y0 // step + 1) * step, y1 + 1, step):
        x = _x(f'{yr}-01', m0, m1)
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{H - B}" y2="{H - B + 4}" class="ch-axis"/>')
        out.append(f'<text x="{x:.1f}" y="{H - B + 17}" text-anchor="middle" class="ch-tick">{yr}</text>')
    out.append(f'<line x1="{L}" x2="{W - R}" y1="{H - B}" y2="{H - B}" class="ch-axis"/>')
    return out


def _legend(items):
    return '<p class="ch-legend">' + ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in items) + '</p>'


def chart_money(s, asof):
    """유통 화폐(1917~)와 M2(1959~) — 로그 눈금 · 시대 띠"""
    m0 = '1917-08'
    c, m2 = s['curr'], s['m2']
    lo, hi = math.log10(min(c[m] for m in c if m >= m0)) - 0.1, math.log10(max(m2.values())) + 0.15
    bands = [('1917-08', '1933-03', '금본위제', .05), ('1944-07', '1971-08', '브레턴우즈', .05), ('1971-08', asof, '금과 분리', .1)]
    body = _frame(m0, asof, lo, hi, bands, lambda v: f'{v / 1000:g}조' if v >= 1000 else f'{v * 10:,.0f}억')
    body.append(f'<path d="{_path(c, m0, asof, lo, hi)}" fill="none" stroke="{COL["curr"]}" stroke-width="2"/>')
    body.append(f'<path d="{_path(m2, m0, asof, lo, hi, a="1959-01")}" fill="none" stroke="{COL["m2"]}" stroke-width="2"/>')
    x71 = _x('1971-08', m0, asof)
    body.append(f'<line x1="{x71:.1f}" x2="{x71:.1f}" y1="{T}" y2="{H - B}" class="ch-mark"/>')
    svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="미국 유통 화폐와 M2 통화량 (로그 눈금, 달러)">' + ''.join(body) + '</svg>')
    return ('<figure class="chart">' + svg +
            _legend([(COL['curr'], '시중에 풀린 현금(유통 화폐)'), (COL['m2'], 'M2 통화량(1959~)')]) +
            f'<figcaption>미국 달러 통화량 ({ym_ko(m0)} ~ {ym_ko(asof)}, 달러 · 로그 눈금 — 같은 높이 차이 = 같은 배율). 세로선은 1971년 8월 닉슨 쇼크. '
            f'자료: 연준·FRED(CURRCIR·MBCURRCIR·M2SL)</figcaption></figure>')


def chart_assets(s, asof):
    """1944-07 = 1 로 맞춘 금·S&P 500·물가 — 로그 눈금"""
    m0 = '1944-07'
    g, p = s['gold'], s['p']
    cpi = {m: cpi_at(s, m) for m in s['cpi'] if m >= m0}
    norm = lambda d: {m: v / d[m0] for m, v in d.items() if m0 <= m <= asof}
    G, P, C = norm(g), norm(p), norm(cpi)
    lo = math.log10(min(min(G.values()), min(C.values()), min(P.values()))) - 0.15
    hi = math.log10(max(max(G.values()), max(P.values()))) + 0.2
    bands = [('1944-07', '1971-08', '금 35달러 고정', .05), ('1971-08', asof, '금과 분리된 달러', .1)]
    body = _frame(m0, asof, lo, hi, bands, lambda v: f'{v:g}배')
    for d, col in ((C, COL['cpi']), (G, COL['gold']), (P, COL['spx'])):
        body.append(f'<path d="{_path(d, m0, asof, lo, hi)}" fill="none" stroke="{col}" stroke-width="2"/>')
    x71 = _x('1971-08', m0, asof)
    body.append(f'<line x1="{x71:.1f}" x2="{x71:.1f}" y1="{T}" y2="{H - B}" class="ch-mark"/>')
    svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="1944년 7월을 1로 놓은 금·S&amp;P 500·소비자물가 (로그 눈금)">' + ''.join(body) + '</svg>')
    return ('<figure class="chart">' + svg +
            _legend([(COL['gold'], '금 1온스'), (COL['spx'], 'S&amp;P 500 지수(배당 제외)'), (COL['cpi'], '미국 소비자물가')]) +
            f'<figcaption>1944년 7월(브레턴우즈 협정) = 1배로 놓고 본 상승 배율 ({ym_ko(m0)} ~ {ym_ko(asof)}, 월평균 · 로그 눈금). 세로선은 1971년 8월. '
            f'자료: 금 datahub(월평균) · S&amp;P 500 로버트 실러 · 물가 FRED CPIAUCNS</figcaption></figure>')


if __name__ == '__main__':
    fx, a = usd_facts()
    for k, v in fx.items():
        if not k.startswith('usd.chart'):
            print(k, '=', v)
    print('asof', a)
