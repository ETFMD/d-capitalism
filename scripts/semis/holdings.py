#!/usr/bin/env python3
"""[SEMIS] SOXX·SOXQ 보유 바구니 — 지수 정기 변경(3·6·9·12월 셋째 금요일 비중 조정 · 9월 구성 종목 재구성 · 인수합병 수시)에 맞춰 자동 갱신 (2026-12-01 사용자 요청)
(표준 라이브러리만)

왜: 일별 PER(soxx_pe · soxq_pe — 자동매매 바닥 분할매수가 쓰는 pe_ntm)은 'ETF 가 담은 종목별 주식 수 × 종가 ÷ 같은 주식 수 × EPS' 라
    보유 바구니가 지수 변경을 따라가지 않으면 비중이 틀린 채로 계산됨(예전: 기준 base.json 의 SOXX 2026-09-30 · SOXQ 2026-10-02 Zacks 보유 내역 고정)

자료: Zacks ETF 보유 내역(기준과 같은 출처) — 종목 · 보유 주식 수 · 비중(%) · 'As of' 날짜(전 거래일 장 마감 기준)
    · 현금·선물·머니마켓(USD · AGPXX · XTSLA · 선물 등)은 뺌 — 아는 종목(기준·지난 바구니)이 아니면 야후 일봉 meta 의 instrumentType 이 EQUITY 인 것만 종목으로

바구니 구간(data/semis/hold.json):
  · 기준 바구니(base.json pe.pos — 2026-09-21 부터) 뒤에 '구간'을 이어 붙임: { from 이 바구니를 쓰는 첫날, hold 보유 내역 날짜, pos [{t, v 보유액(hold 날 종가 × 주식 수), p0 그 종가, sh 주식 수}],
    unc 미국 가격이 없는 종목 보유액(SK하이닉스 등 — 기준 unc 와 같은 뜻), all {종목: 주식 수}(기업 표 비중용), w {종목: 비중 %}, add/drop 들어온·나간 종목, dw 비중 변화 최대(%p) }
  · 새 구간 = 지난 바구니와 종목이 다르거나, 같은 가격으로 잰 비중이 0.25%p 넘게 다른 보유 내역 — 다음 보유 내역(다른 날짜)에서도 같으면 확정(하루짜리 자료 오류로 구간을 만들지 않게)
      ETF 에 돈이 들고 나면 모든 종목 주식 수가 같은 비율로 바뀌어 비중은 그대로 → 구간을 만들지 않음(PER 도 그대로)
  · from = 정기 변경일(3·6·9·12월 셋째 금요일 — 그날 장 마감 뒤 적용)이 지난 바구니를 마지막으로 본 날과 바뀐 것을 처음 본 날 사이에 있으면 그 다음 거래일 ·
           아니면(인수합병 등 수시 변경) 바뀐 것을 처음 본 보유 내역 날짜의 다음 거래일
  · 새 종목의 EPS(기준에 없는 종목): 야후 earningsHistory 최근 4개 분기 실제 + 발표일(나스닥 · 실적발표 캘린더) → eps.build 로 다음 4개 분기 예상 → hold.json eps
    (그 뒤로는 다른 종목처럼 실적 반영 단계가 이어 붙임) · 못 만들면 그 종목은 PER 계산에서 빠지고(보유액에는 들어가 cov 가 낮아짐) 다음 전체 갱신에 다시

  python3 scripts/semis/holdings.py SOXQ SOXX    # 확인용 — Zacks 보유 내역을 받아 종목·주식 수·비중만 출력(쓰지 않음)"""
import datetime as dt, json, re, sys, urllib.request

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
CASH = {'USD', 'N/A', 'CASH', 'AGPXX', 'XTSLA', 'BLKFDS', 'FGXXX', 'TSTXX', 'MSTXX'}
W_TOL = 0.25          # %p — 같은 가격으로 잰 비중이 이보다 크게 다르면 바뀐 바구니
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}


def log(*a):
    print(*a, flush=True, file=sys.stderr)


def _get(url, tries=3, need=None):
    """화면 받기 — curl 먼저(Zacks 는 파이썬 urllib 요청을 봇으로 막음 'Pardon Our Interruption' · curl 은 통과 — 2026-12-01 확인) · 안 되면 urllib
    need: 이 글자가 들어 있어야 제대로 받은 것(막힘 화면 거르기)"""
    import shutil, subprocess, time
    err = None
    for i in range(tries):
        if i:
            time.sleep(5 * i)
        if shutil.which('curl'):
            try:
                o = subprocess.run(['curl', '-s', '-L', '--compressed', '--max-time', '40', '-A', UA, url], capture_output=True, timeout=60)   # Accept 머리를 더하면 Zacks 가 막음(2026-12-01 확인)
                h = o.stdout.decode('utf-8', 'replace')
                if o.returncode == 0 and h and (need is None or need in h):
                    return h
                err = RuntimeError('curl %s · %d자%s' % (o.returncode, len(h), ' · 막힘 화면' if 'Pardon Our Interruption' in h else ''))
            except Exception as e:
                err = e
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,*/*'})
            with urllib.request.urlopen(req, timeout=40) as r:
                h = r.read().decode('utf-8', 'replace')
            if need is None or need in h:
                return h
            err = RuntimeError('urllib %d자%s' % (len(h), ' · 막힘 화면' if 'Pardon Our Interruption' in h else ''))
        except Exception as e:
            err = e
    raise err


def parse_zacks(html):
    """Zacks 보유 내역 화면 → {'asof': 'YYYY-MM-DD', 'rows': [[티커, 주식 수, 비중 %]]} (현금 등 뺌 전 — 거르는 것은 부르는 쪽)"""
    m = re.search(r'etf_holdings\.formatted_data\s*=\s*(\[.*?\]\s*\])\s*;', html, re.S)
    if not m:
        raise RuntimeError('Zacks 보유 내역 표를 찾지 못함')
    rows = json.loads(m.group(1))
    a = re.search(r'As of ([A-Z][a-z]{2}) (\d{1,2}), (\d{4})', html)
    if not a:
        raise RuntimeError('Zacks 보유 내역 날짜를 찾지 못함')
    asof = '%04d-%02d-%02d' % (int(a.group(3)), MON[a.group(1)], int(a.group(2)))
    out = []
    for r in rows:
        t = re.search(r'rel=\\?"([A-Za-z0-9.\-]+)\\?"', r[1] if len(r) > 1 else '')
        tk = t.group(1).upper() if t else re.sub(r'<[^>]+>', '', str(r[1] if len(r) > 1 else '')).strip().upper()
        try:
            sh = float(str(r[2]).replace(',', ''))
            w = float(str(r[3]).replace(',', ''))
        except (ValueError, IndexError):
            continue
        if tk:
            out.append([tk, sh, w])
    return {'asof': asof, 'rows': out}


def zacks(etf):
    return parse_zacks(_get('https://www.zacks.com/funds/etf/%s/holding' % etf, need='etf_holdings.formatted_data'))


def third_friday(y, m):
    d = dt.date(y, m, 1)
    d += dt.timedelta(days=(4 - d.weekday()) % 7)
    return d + dt.timedelta(days=14)


def rebal_between(a, b):
    """(a, b] 사이의 정기 변경일(3·6·9·12월 셋째 금요일) — 마지막 것 · 없으면 None"""
    a, b = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    hit = None
    for y in range(a.year, b.year + 1):
        for m in (3, 6, 9, 12):
            f = third_friday(y, m)
            if a < f <= b:
                hit = f
    return hit.isoformat() if hit else None


def weights(sh, px):
    """{종목: 주식 수} × {종목: 가격} → {종목: 비중 %} (가격이 있는 종목만)"""
    v = {t: n * px[t] for t, n in sh.items() if px.get(t)}
    s = sum(v.values())
    return {t: x / s * 100 for t, x in v.items()} if s else {}


def diff(old_sh, new_sh, px, members_old, members_new):
    """지난 바구니 ↔ 새 보유 내역 — 같은 가격으로 잰 비중 차이 최대(%p) · 들어온·나간 종목"""
    add = sorted(set(members_new) - set(members_old))
    drop = sorted(set(members_old) - set(members_new))
    com = {t for t in old_sh if t in new_sh and px.get(t)}
    wo = weights({t: old_sh[t] for t in com}, px)
    wn = weights({t: new_sh[t] for t in com}, px)
    dw = max((abs(wn[t] - wo[t]) for t in com), default=0.0)
    return add, drop, round(dw, 3)


def decide(st, asof, eq, px, cur_sh, cur_mem):
    """이번 보유 내역(asof · eq {종목: 주식 수} · px 그날 종가)을 지금 바구니(cur_sh · cur_mem)와 견줘 할 일
    st = hold.json 의 그 ETF 칸({seen 지난 바구니를 마지막으로 본 날, pend 바뀐 것을 처음 본 보유 내역})
    → ('same', None) 그대로(seen 갱신 · pend 지움) | ('wait', None) 이미 본 날짜 · 할 일 없음 | ('pend', 새 pend) 처음 봄(다음 보유 내역에서 확인)
      | ('confirm', pend) 다음 보유 내역에서도 같음 → pend 로 구간 확정"""
    if st.get('seen') and asof <= st['seen'] and not st.get('pend'):
        return 'wait', None
    add, drop, dw = diff(cur_sh, eq, px, cur_mem, set(eq))
    if not add and not drop and dw <= W_TOL:
        return 'same', None
    p = st.get('pend')
    if p and p['hold'] == asof:
        return 'wait', None
    if p and p['hold'] < asof:
        a2, d2, w2 = diff(p['eq'], eq, px, set(p['eq']), set(eq))
        if not a2 and not d2 and w2 <= W_TOL:
            return 'confirm', p
    return 'pend', {'hold': asof, 'eq': dict(eq), 'add': add, 'drop': drop, 'dw': dw}


def fin_currency(y, sym):
    """야후 financialData.financialCurrency(회사가 실적을 보고하는 통화) — 못 받으면 None (y = eps.Yahoo)"""
    import urllib.parse
    from eps import _get
    try:
        u = 'https://query1.finance.yahoo.com/v10/finance/quoteSummary/%s?modules=financialData&crumb=%s' % (urllib.parse.quote(sym), urllib.parse.quote(y.crumb))
        d = json.loads(_get(u, y.op).decode('utf-8', 'replace'))
        r = ((d.get('quoteSummary') or {}).get('result') or [None])[0] or {}
        return (r.get('financialData') or {}).get('financialCurrency')
    except Exception as e:
        log('  야후 보고 통화 실패', sym, e)
        return None


if __name__ == '__main__':
    for e in sys.argv[1:] or ['SOXQ', 'SOXX']:
        z = zacks(e)
        print(e, z['asof'], len(z['rows']))
        for r in z['rows']:
            print('  ', r)
