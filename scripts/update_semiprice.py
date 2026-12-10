#!/usr/bin/env python3
"""
[SEMIPRICE] 반도체 가격현황 → data/semiprice.json (화면 /semiconductor-prices/)
GitHub Actions '반도체 가격현황 자료 갱신' · 표준 라이브러리만

하는 일 (못 받은 출처는 보관본 그대로 두고 errs 에 적음 — 한 출처가 막혀도 나머지는 갱신)
  1. DRAMeXchange(TrendForce) 첫 화면 — 메모리 현물가(대만 시간 GMT+8 · 거래일마다 오전·오후 세션)
       D램 현물가(칩 · 매일) · 낸드 플래시 현물가(칩 · 매일) · 낸드 웨이퍼 현물가(매주) · D램 모듈 현물가(매주) · 그래픽 D램 현물가(매주)
     표마다 'Last Update' 날짜(대만 날짜)의 값으로 기록 — 같은 날을 다시 받으면 그날 값을 새 세션 값으로 덮어씀 · 휴장이면 날짜가 그대로라 새 줄 없음
     · 과거 값(그래프 내려받기)은 유료 회원 전용이라 받지 않음 → 이 사이트가 2026-12-10 부터 날마다 모아 쌓음
     · 고정거래가격(계약가 · 월/분기) — 같은 사이트 첫 화면 표가 쓰는 JSON(/Home/HomePrice?Source=…): D램(칩·모듈) · 낸드(MLC 칩) · PC 용 SSD
       항목 번호(show_listid)마다 발표일(show_day) 값으로 기록
     · 사용자 결정(2026-12-10): 사이트 약관 6.2(사전 서면 동의 없는 게시 금지)를 알고 표시하기로 함 — 화면에 출처(이름·주소)를 늘 적음(약관 6.3)
       요청은 실행마다 첫 화면 1번 + JSON 3번뿐
  2. 한국은행 경제통계시스템(ECOS) 402Y016 수출물가지수(품목별 · 2020 = 100 · 달러 기준 'D') — DRAM · 플래시메모리 · 시스템반도체 · 실리콘웨이퍼 (월 · 1990/2000 ~)
     · 인증키: 환경 변수 ECOS_API_KEY(GitHub Secrets) · 없으면 공개 'sample' 키로 10개월씩 나눠 받음(느리지만 같은 값)
  3. 메모리 기업 주가(야후 파이낸스 차트) — 삼성전자 · SK하이닉스 · 마이크론 · 샌디스크 · 키옥시아 · 난야테크놀로지 + 필라델피아 반도체 지수(SOX)
     월말 수정종가(상장 이후 · period1=0) · 최근 400일 일별 종가 · 마지막 종가
  4. GPU 가격 (2026-12-10 사용자 요청 '반도체 가격 현황 페이지에 gpu 가격도 함께 넣어줘. ai 학습용과 일반pc용 둘다')
     · AI 학습용 = 클라우드 대여가(달러 / GPU 1개 · 1시간) — GetDeploying 'GPU Rental Price History' 주간 자료(CC BY 4.0 · 출처 표시와 라이선스 링크 조건 ·
       하루 한 번 갱신 · 그 주 일요일까지는 그 주 값이 바뀜): 온디맨드 중앙값 · 스팟 중앙값 · 1년 약정 중앙값 · 온디맨드 공급사 수
       데이터센터 GPU 는 정가·소매가가 공개되지 않아(엔비디아 정가 없음) 시장 가격의 기준이 대여가(CME 컴퓨트 선물도 대여가 지수로 정산)
       공개 파일은 최근 53주만 — 보관본에 합쳐 그보다 오랜 주도 남김(같은 주는 새 값으로 덮어씀)
     · 일반 PC 용 = 그래픽카드 새 제품 최저가(달러) — videocardprices.com 'GPU Price Index' CSV(출처 표시하면 재사용 허용 · 아마존·뉴에그 · 72시간 안 확인 ·
       매일 갱신): 카드마다 최저가 · 판매처 · 출시가(MSRP) · 세대 — 과거 값 파일은 없어 이 사이트가 2026-12-10 부터 날마다 쌓음 · 2017~2021 '지난 세대(legacy)'는 뺌
     · 원/달러(야후 KRW=X 마지막 종가) — 화면의 원화 어림
  · 내용이 같으면(updated 빼고) 파일을 다시 쓰지 않음 · 값 검사(양수 · 날짜 차례 · 하루 사이 4배 넘는 변화 거부)는 이 스크립트와 tests/semiprice_test.py

  python3 scripts/update_semiprice.py              # 전체
  python3 scripts/update_semiprice.py --only dx    # dx | bok | stk | gpu 하나만(나머지는 보관본)
"""
import datetime, html, json, os, re, sys, time, urllib.parse, urllib.request

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'data', 'semiprice.json')
UA = 'Mozilla/5.0'
DX = 'https://www.dramexchange.com/'
LOG, ERRS = [], []

# 첫 화면 표 제목 → (키, 이름, 주기) — 차례 = 화면 차례
SPOT = [('DRAM Spot Price', 'dram', 'D램 현물가', '일'),
        ('Flash Spot Price', 'flash', '낸드 플래시 현물가', '일'),
        ('Wafer Spot Price', 'wafer', '낸드 웨이퍼 현물가', '주'),
        ('Module Spot Price', 'module', 'D램 모듈 현물가', '주'),
        ('GDDR Spot Price', 'gddr', '그래픽 D램 현물가', '주')]
CONTRACT = [('NationalDramContract', 'dramc', 'D램 고정거래가격', '월'),
            ('NationalFlashContract', 'flashc', '낸드 고정거래가격', '월'),
            ('PCC', 'ssdc', 'PC용 SSD 고정거래가격', '분기')]
MON = {m: i + 1 for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'])}

# 한국은행 수출물가지수(품목별) — 가중치는 2020 년 기준 수출물가 1000 중 몫
BOK_STAT = '402Y016'
BOK = [('dram', '30911201AA', 'DRAM', 'D램(DRAM) — 메모리 반도체 중 가장 큰 품목'),
       ('nand', '30911202AA', '플래시메모리', '낸드 플래시 등 — SSD·스마트폰 저장장치'),
       ('sys', '30911203AA', '시스템반도체', 'CPU·AP·이미지센서 등 비메모리'),
       ('wafer', '30911104AA', '실리콘웨이퍼', '반도체를 만드는 원판')]

STOCKS = [('005930.KS', '삼성전자', 'KRW', 'D램·낸드 세계 1위 · 파운드리'),
          ('000660.KS', 'SK하이닉스', 'KRW', 'D램 2위 · HBM 1위 · 낸드(솔리다임)'),
          ('MU', '마이크론', 'USD', '미국 D램·낸드 · HBM'),
          ('SNDK', '샌디스크', 'USD', '낸드 플래시 · SSD (2025-02 웨스턴디지털에서 분리 상장)'),
          ('285A.T', '키옥시아', 'JPY', '낸드 플래시 (2024-12 도쿄 상장)'),
          ('2408.TW', '난야테크놀로지', 'TWD', '대만 D램 — 현물가에 가장 민감한 편'),
          ('^SOX', '필라델피아 반도체 지수', 'IDX', '미국 상장 반도체 30종목 (지수 · 포인트)')]   # cur IDX = 지수(화폐 기호 없이 포인트)

# [GPU] AI 학습용 — GetDeploying 주간 대여가(CC BY 4.0) · (출처 이름표, 이름, 갈래 dc 데이터센터 / ws 워크스테이션 / pc 일반 PC, 설명) · 차례 = 화면 차례
GD_CSV = 'https://getdeploying.com/dataset/gpu-prices/weekly.csv'
AI_GPUS = [('nvidia-b300', 'NVIDIA B300', 'dc', '블랙웰 울트라 · HBM3e 288GB — 최신 학습용'),
           ('nvidia-b200', 'NVIDIA B200', 'dc', '블랙웰 · HBM3e 192GB — 지금 주력 학습용'),
           ('nvidia-h200', 'NVIDIA H200', 'dc', '호퍼 · HBM3e 141GB'),
           ('nvidia-h100', 'NVIDIA H100', 'dc', '호퍼 · HBM3 80GB — AI 붐의 기준 GPU'),
           ('nvidia-a100', 'NVIDIA A100', 'dc', '암페어 · 80GB — 이전 세대'),
           ('amd-mi300x', 'AMD Instinct MI300X', 'dc', 'AMD 데이터센터 GPU · HBM3 192GB'),
           ('nvidia-rtx-pro-6000', 'NVIDIA RTX PRO 6000', 'ws', '워크스테이션 블랙웰 · 96GB — 추론·작은 학습'),
           ('nvidia-rtx-5090', 'GeForce RTX 5090', 'pc', '일반 PC용 최상위 · 32GB — AI 추론용으로도 빌려 씀'),
           ('nvidia-rtx-4090', 'GeForce RTX 4090', 'pc', '지난 세대 일반 PC용 최상위 · 24GB')]
# [GPU] 일반 PC 용 — videocardprices.com GPU Price Index CSV(출처 표시하면 재사용 허용)
VCP_CSV = 'https://videocardprices.com/gpu-price-index.csv'
VCP_GEN = ('current', 'previous')   # legacy(2017~2021 카드 · 제3자 판매 글이라 값이 들쭉날쭉)는 뺌


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)


def utc(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).replace(tzinfo=None)


def log(*a):
    s = ' '.join(str(x) for x in a)
    LOG.append(s)
    print(s, flush=True)


def err(where, e):
    s = f'{where}: {e}'
    ERRS.append(s)
    log('  ※', s)


def get(url, timeout=40, tries=3, headers=None):
    last = None
    for k in range(tries):
        try:
            h = {'User-Agent': UA, 'Accept': '*/*'}
            h.update(headers or {})
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as e:   # noqa: BLE001 — 네트워크 오류는 다시 시도
            last = e
            time.sleep(2 + 3 * k)
    raise RuntimeError(f'{url} — {last}')


def num(s):
    """'1,234.5' · '-0.60 %' → float · 숫자가 아니면 None"""
    m = re.search(r'-?\d[\d,]*(?:\.\d+)?', s or '')
    if not m:
        return None
    try:
        return float(m.group(0).replace(',', ''))
    except ValueError:
        return None


def plain(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()


def parse_stamp(s):
    """'Dec.10 2026    11:00 (GMT+8)' → ('2026-12-10', '11:00') · 못 읽으면 None"""
    m = re.search(r'([A-Za-z]{3})[a-z]*\.?\s*(\d{1,2}),?\s+(\d{4})[,\s]+(\d{1,2}):(\d{2})', s or '')
    if not m or m.group(1).lower() not in MON:
        return None
    try:
        d = datetime.date(int(m.group(3)), MON[m.group(1).lower()], int(m.group(2)))
    except ValueError:
        return None
    return d.isoformat(), '%02d:%s' % (int(m.group(4)), m.group(5))


def parse_spot(page):
    """첫 화면 → {키: {'d': 날짜, 't': 시각, 'rows': [{name, maker, hi, lo, avg, chg}]}} — 표 제목(title_left) 다음 'Last Update' 다음 표 몸통(tbody)"""
    out = {}
    for m in re.finditer(r'class="title_left"[^>]*>(.*?)</td>', page, re.S):
        title = plain(m.group(1))
        hit = next((x for x in SPOT if title == x[0]), None)
        if not hit or hit[1] in out:
            continue
        rest = page[m.end():m.end() + 60000]
        st = re.search(r'Last\s*Update\s*:?\s*([^<(]+)', rest)
        stamp = parse_stamp(st.group(1)) if st else None
        tb = re.search(r'<tbody[^>]*>(.*?)</tbody>', rest[st.end():] if st else '', re.S)
        nxt = re.search(r'class="title_left"', rest)
        if not stamp or not tb or (nxt and st.end() + tb.start() > nxt.start()):
            continue
        rows = []
        for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', tb.group(1), re.S):
            tds = re.findall(r'<td([^>]*)>(.*?)</td>', tr, re.S)
            if len(tds) < 7 or 'tab_title' in tds[0][0]:
                continue
            name = plain(tds[0][1])
            mk = re.search(r'original-title="([^"]*)"', tds[0][1])
            vals = [num(plain(x[1])) for x in tds[1:7]]
            if not name or any(v is None for v in vals[:5]):
                continue
            rows.append({'name': name, 'maker': html.unescape(mk.group(1)).replace('、', ' · ') if mk else '',
                         'hi': vals[0], 'lo': vals[1], 'avg': vals[4], 'chg': vals[5]})
        if rows:
            out[hit[1]] = {'d': stamp[0], 't': stamp[1], 'rows': rows}
    return out


def parse_contract(src, txt):
    """/Home/HomePrice JSON → [{id, name, d, hi, lo, avg, chg}] (화면 표와 같은 이름 바꾸기 — 낸드 'Speedns' → 'MLC')"""
    out = []
    for x in json.loads(txt):
        name = (x.get('show_name') or x.get('Name') or '').strip()
        if src == 'NationalFlashContract' and x.get('Apptype') == 'M':
            name = name.replace('Speedns', 'MLC')
        name = re.sub(r'\s+', ' ', name)
        d = str(x.get('show_day') or '')[:10]
        try:
            datetime.date.fromisoformat(d)
        except ValueError:
            continue
        av = x.get('show_avg')
        if not name or not isinstance(av, (int, float)) or av <= 0:
            continue
        out.append({'id': str(x.get('show_listid')), 'name': name, 'd': d, 'hi': float(x.get('show_hi') or av), 'lo': float(x.get('show_lo') or av),
                    'avg': float(av), 'chg': float(x.get('show_avg_change') or 0)})
    return out


def r4(x):
    return None if x is None else float('%.4g' % x) if abs(x) < 1 else round(x, 4)


def sane(prev, v):
    """새 값 검사 — 양수 · 직전 값의 1/4 ~ 4배 (메모리 값이 몇 주에 두 배가 되는 때도 있어 넉넉히 · 그 밖이면 표 모양이 바뀐 것)"""
    return v is not None and v > 0 and v < 1e7 and (prev is None or prev / 4 <= v <= prev * 4)


def merge_items(group, rows, key_of, today):
    """보관본 항목(group['items'])에 새 값 합치기 — 같은 날짜면 덮어쓰기 · 새 날짜면 뒤에 붙임 · 미래 날짜·이상한 값은 버림"""
    items = {it['id']: it for it in group.get('items', [])}
    order = [it['id'] for it in group.get('items', [])]
    seen = []
    for r in rows:
        k = key_of(r)
        it = items.get(k)
        if it is None:
            it = items[k] = {'id': k, 'name': r['name'], 'h': []}
            order.append(k)
        it['name'] = r['name']
        if r.get('maker'):
            it['maker'] = r['maker']
        d = r['d']
        if d > today:
            err(f'{group["k"]} {r["name"]}', f'미래 날짜 {d} — 버림')
            continue
        h = it['h']
        prev = next((p[3] for p in reversed(h) if p[0] < d), None)
        if not sane(prev, r['avg']):
            err(f'{group["k"]} {r["name"]}', f'이상한 값 {r["avg"]} (직전 {prev}) — 버림')
            continue
        row = [d, r4(r['hi']), r4(r['lo']), r4(r['avg'])]
        if h and h[-1][0] == d:
            h[-1] = row
        elif h and h[-1][0] > d:   # 늦게 온 옛 날짜 — 그 자리에 끼우기(같은 날짜면 덮어씀)
            j = next(i for i, p in enumerate(h) if p[0] >= d)
            if h[j][0] == d:
                h[j] = row
            else:
                h.insert(j, row)
        else:
            h.append(row)
        it['chg'] = r4(r['chg'])        # 출처가 적은 직전 대비 변화(%) — 화면은 쌓인 기록이 둘 이상이면 기록으로 계산
        it['chgd'] = d
        seen.append(k)
    group['items'] = [items[k] for k in order]
    return seen


def update_dx(old):
    """DRAMeXchange — 보관본(old['dx'])에 오늘 값을 합침"""
    dx = old.get('dx') or {}
    groups = {g['k']: g for g in dx.get('g', [])}
    today = (utcnow() + datetime.timedelta(hours=8)).date().isoformat()   # 대만 날짜
    try:
        page = get(DX)
        spot = parse_spot(page)
        if 'dram' not in spot:
            raise RuntimeError('첫 화면에서 D램 현물가 표를 찾지 못함(화면 구조가 바뀐 듯)')
        for title, k, name, freq in SPOT:
            g = groups.setdefault(k, {'k': k, 'name': name, 'freq': freq, 'kind': 'spot', 'items': []})
            g.update({'name': name, 'freq': freq, 'kind': 'spot'})
            s = spot.get(k)
            if not s:
                err('DRAMeXchange', f'{title} 표 없음 — 보관본 그대로')
                continue
            rows = [dict(r, d=s['d']) for r in s['rows']]
            merge_items(g, rows, lambda r, k=k: k + ':' + r['name'], today)
            g['asof'] = s['d'] + ' ' + s['t']
            log(f'  DRAMeXchange {name}: {len(rows)}개 · {g["asof"]} (GMT+8)')
        dx.setdefault('since', today)   # 이 사이트가 현물가를 모으기 시작한 대만 날짜(과거 그래프는 회원 전용 → 이날부터 쌓음) · 한 번 정하면 그대로
    except Exception as e:   # noqa: BLE001
        err('DRAMeXchange 현물가', e)
    for src, k, name, freq in CONTRACT:
        g = groups.setdefault(k, {'k': k, 'name': name, 'freq': freq, 'kind': 'contract', 'items': []})
        g.update({'name': name, 'freq': freq, 'kind': 'contract'})
        try:
            rows = parse_contract(src, get(DX + 'Home/HomePrice?Source=' + src, headers={'X-Requested-With': 'XMLHttpRequest'}))
            if not rows:
                raise RuntimeError('항목 없음')
            merge_items(g, rows, lambda r, k=k: k + ':' + r['id'], today)
            g['asof'] = max(r['d'] for r in rows)
            log(f'  DRAMeXchange {name}: {len(rows)}개 · {g["asof"]}')
        except Exception as e:   # noqa: BLE001
            err(f'DRAMeXchange {name}', e)
    order = [x[1] for x in SPOT] + [x[1] for x in CONTRACT]
    dx['g'] = [groups[k] for k in order if k in groups and groups[k].get('items')] + [g for k, g in groups.items() if k not in order]
    dx['src'] = ['DRAMeXchange (TrendForce)', DX]
    dx['tz'] = 'GMT+8'
    return dx


def ecos_rows(key, item, t0, t1):
    url = 'https://ecos.bok.or.kr/api/StatisticSearch/%s/json/kr/%d/%d/%s/M/%s/%s/%s/D' % (urllib.parse.quote(key), 1, 2000 if key != 'sample' else 10, BOK_STAT, t0, t1, item)
    d = json.loads(get(url))
    if 'StatisticSearch' not in d:
        res = d.get('RESULT') or {}
        if res.get('CODE') == 'INFO-200':   # 자료 없음
            return []
        raise RuntimeError(f'ECOS {item}: {res}')
    return d['StatisticSearch'].get('row') or []


def ym_add(ym, n):
    y, m = int(ym[:4]), int(ym[4:])
    m += n
    y += (m - 1) // 12
    m = (m - 1) % 12 + 1
    return '%04d%02d' % (y, m)


def update_bok(old):
    bok = old.get('bok') or {}
    have = {s['k']: s for s in bok.get('s', [])}
    key = os.environ.get('ECOS_API_KEY') or 'sample'
    now = datetime.date.today().strftime('%Y%m')
    out = []
    for k, item, name, desc in BOK:
        prev = have.get(k)
        try:
            if key != 'sample':
                rows = ecos_rows(key, item, '199001', now)
            else:   # 공개 키는 한 번에 10개까지 — 보관본이 있으면 마지막 몇 달만, 없으면 10개월씩 처음부터
                start = ym_add(prev['d'][-1][0].replace('-', ''), -12) if prev and prev.get('d') else '199001'
                rows, t = [], start
                while t <= now:
                    rows += ecos_rows(key, item, t, ym_add(t, 9))
                    t = ym_add(t, 10)
                    time.sleep(0.6)
            pts = {}
            for r in rows:
                v = num(r.get('DATA_VALUE'))
                if v is not None and v > 0 and re.fullmatch(r'\d{6}', r.get('TIME', '')):
                    pts[r['TIME'][:4] + '-' + r['TIME'][4:]] = round(v, 2)
            if prev and prev.get('d'):
                merged = {a: b for a, b in prev['d']}
                merged.update(pts)
                pts = merged
            if len(pts) < 24:
                raise RuntimeError(f'값이 {len(pts)}개뿐')
            wgt = num((rows[-1] if rows else {}).get('WGT')) if rows else (prev or {}).get('w')
            out.append({'k': k, 'code': item, 'name': name, 'desc': desc, 'w': wgt, 'd': [[a, pts[a]] for a in sorted(pts)]})
            log(f'  한국은행 수출물가 {name}: {len(pts)}개월 · {min(pts)} ~ {max(pts)} · 마지막 {pts[max(pts)]}')
        except Exception as e:   # noqa: BLE001
            err(f'한국은행 수출물가 {name}', e)
            if prev:
                out.append(prev)
    if out:
        bok['s'] = out
        bok['asof'] = max(s['d'][-1][0] for s in out)
    bok['src'] = ['한국은행 경제통계시스템(ECOS) — 수출물가지수(품목별 · 2020 = 100 · 달러 기준)', 'https://ecos.bok.or.kr/']
    return bok


def yahoo(sym, interval, rng):
    """rng = 'max' 는 period1=0 으로(야후는 range=max + 1mo 를 종목에 따라 3개월 막대로 줌 — 마이크론 2026-12-10 확인)"""
    q = urllib.parse.quote(sym)
    span = f'period1=0&period2={int(time.time()) + 86400}' if rng == 'max' else f'range={rng}'
    last = None
    for host in ('query1', 'query2'):
        try:
            d = json.loads(get(f'https://{host}.finance.yahoo.com/v8/finance/chart/{q}?interval={interval}&{span}&includeAdjustedClose=true', tries=2))
            res = d['chart']['result'][0]
            return res
        except Exception as e:   # noqa: BLE001
            last = e
    raise RuntimeError(f'야후 {sym} {interval}: {last}')


def update_stk(old):
    stk = old.get('stk') or {}
    have = {s['sym']: s for s in stk.get('s', [])}
    out = []
    for sym, name, cur, desc in STOCKS:
        try:
            m = yahoo(sym, '1mo', 'max')
            ts = m.get('timestamp') or []
            q = m['indicators']['quote'][0]['close']
            adj = ((m['indicators'].get('adjclose') or [{}])[0] or {}).get('adjclose') or q
            mon = {}
            for t, c in zip(ts, adj):
                if c and c > 0:
                    dt = utc(t + 9 * 3600)
                    mon[dt.strftime('%Y-%m')] = r4(c)   # 같은 달이 둘이면(상장 달·지금 달) 뒤 값
            dd = yahoo(sym, '1d', '2y')
            meta = dd.get('meta') or {}
            off = meta.get('gmtoffset') or 0
            reg = (meta.get('currentTradingPeriod') or {}).get('regular') or {}
            open_from = reg['start'] if reg.get('start') and reg.get('end') and reg['start'] <= time.time() < reg['end'] + 1800 else None   # 장중(아시아 종목은 대만 11:47 갱신 때)이거나 마감 30분 안(야후 한국 시세는 약 20분 늦음 — 마감 직후엔 마감 전 값)이면 오늘 막대는 종가가 아니라 빼고 직전 종가까지만
            day = {}
            for t, c in zip(dd.get('timestamp') or [], dd['indicators']['quote'][0]['close']):
                if open_from is not None and t >= open_from:
                    continue
                if c and c > 0:
                    day[utc(t + off).strftime('%Y-%m-%d')] = r4(c)
            if len(day) < 20:
                raise RuntimeError(f'일별 값이 {len(day)}개뿐')
            ks = sorted(day)[-400:]   # 최근 400일(약 13개월 · 1년 수익률·현물가와 나란히 보기) — 파일 크기
            out.append({'sym': sym, 'name': name, 'cur': cur, 'desc': desc, 'm': [[a, mon[a]] for a in sorted(mon)], 'd': [[a, day[a]] for a in ks],
                        'last': {'d': ks[-1], 'c': day[ks[-1]], 'chg': r4((day[ks[-1]] / day[ks[-2]] - 1) * 100) if len(ks) > 1 else None}})
            log(f'  주가 {name}({sym}): 월 {len(mon)}개 · 일 {len(day)}개 · {ks[-1]} {day[ks[-1]]}')
        except Exception as e:   # noqa: BLE001
            err(f'주가 {name}({sym})', e)
            if sym in have:
                out.append(have[sym])
    if out:
        stk['s'] = out
        stk['asof'] = max(s['last']['d'] for s in out)
    stk['src'] = ['야후 파이낸스(Yahoo Finance) — 월말 수정종가 · 일별 종가', 'https://finance.yahoo.com/']
    return stk


def parse_gd(txt):
    """GetDeploying weekly.csv → {슬러그: {주(월요일 날짜): [온디맨드 중앙값, 스팟 중앙값, 1년 약정 중앙값, 온디맨드 공급사 수]}} (AI_GPUS 만)"""
    import csv, io
    want = {g[0] for g in AI_GPUS}
    out = {}
    rd = csv.DictReader(io.StringIO(txt))
    need = {'gpu_slug', 'date', 'billing_type', 'reservation_months', 'median_price', 'provider_count'}
    if not need <= set(rd.fieldnames or []):
        raise ValueError(f'열 이름이 바뀜: {rd.fieldnames}')
    for r in rd:
        g = r['gpu_slug']
        if g not in want or not re.match(r'^\d{4}-\d{2}-\d{2}$', r['date'] or ''):
            continue
        bt, rm = (r['billing_type'] or '').upper(), (r['reservation_months'] or '').strip()
        col = 0 if bt == 'ON_DEMAND' and rm in ('', '0') else 1 if bt == 'SPOT' and rm in ('', '0') else 2 if bt == 'RESERVATION' and rm == '12' else None
        if col is None:
            continue
        v = num(r['median_price'])
        row = out.setdefault(g, {}).setdefault(r['date'], [None, None, None, None])
        row[col] = r4(v) if v is not None and 0 < v < 1000 else None
        if col == 0:
            row[3] = int(num(r['provider_count']) or 0)
    return out


def parse_vcp(txt):
    """videocardprices.com gpu-price-index.csv → (날짜 UTC, [{id, name, maker, msrp, gen, price, shop}]) — legacy 는 뺌"""
    import csv, io
    rd = csv.DictReader(io.StringIO(txt))
    need = {'indexUpdatedAt', 'cardId', 'model', 'manufacturer', 'launchMsrpUsd', 'newPriceUsd', 'retailer', 'generation'}
    if not need <= set(rd.fieldnames or []):
        raise ValueError(f'열 이름이 바뀜: {rd.fieldnames}')
    rows, d = [], None
    for r in rd:
        m = re.match(r'^(\d{4}-\d{2}-\d{2})T', r['indexUpdatedAt'] or '')
        if not m:
            continue
        d = max(d or '', m.group(1))
        if (r['generation'] or '') not in VCP_GEN or not re.match(r'^[a-z0-9-]{3,60}$', r['cardId'] or ''):
            continue
        rows.append({'id': r['cardId'], 'name': (r['model'] or '').strip()[:60], 'maker': (r['manufacturer'] or '').strip()[:20],
                     'msrp': num(r['launchMsrpUsd']), 'gen': r['generation'], 'price': num(r['newPriceUsd']), 'shop': (r['retailer'] or '').strip()[:30]})
    if not rows or not d:
        raise ValueError('카드 줄이 없음')
    return d, rows


def update_gpu(old):
    """GPU 가격 — 보관본(old['gpu'])에 AI 학습용 주간 대여가 · 일반 PC 용 최저가(오늘) · 원/달러를 합침"""
    gpu = old.get('gpu') or {}
    today = (utcnow() + datetime.timedelta(hours=9)).strftime('%Y-%m-%d')   # 미래 날짜 막기는 한국 날짜 기준(미국 날짜보다 늦거나 같음)
    # AI 학습용
    ai = gpu.get('ai') or {}
    try:
        got = parse_gd(get(GD_CSV, timeout=60))
        have = {it['id']: it for it in ai.get('items', [])}
        items = []
        for slug, name, kind, desc in AI_GPUS:
            it = have.get(slug) or {'id': slug, 'h': []}
            it.update({'name': name, 'kind': kind, 'desc': desc})
            h = {p[0]: p for p in it['h']}
            for d, row in sorted((got.get(slug) or {}).items()):
                if d > today:
                    err(f'GPU {name}', f'미래 날짜 {d} — 버림')
                    continue
                prev = next((h[k][1] for k in sorted(h, reverse=True) if k < d and h[k][1]), None)
                if row[0] is not None and not sane(prev, row[0]):
                    err(f'GPU {name}', f'이상한 온디맨드 값 {row[0]} (직전 {prev}) — 버림')
                    continue
                if row[0] is None and row[1] is None and row[2] is None:
                    continue
                h[d] = [d] + row
            it['h'] = [h[k] for k in sorted(h)]
            if not it['h']:
                err(f'GPU {name}', 'GetDeploying 자료에 없음')
                if slug not in have:
                    continue
            items.append(it)
            L = it['h'][-1] if it['h'] else None
            log(f'  GPU 대여가 {name}: {len(it["h"])}주 · {L[0] if L else "—"} 온디맨드 {L[1] if L else "—"} · 스팟 {L[2] if L else "—"} · 1년 {L[3] if L else "—"} · 공급사 {L[4] if L else "—"}')
        ai = {'items': items, 'asof': max((it['h'][-1][0] for it in items if it['h']), default=ai.get('asof')),
              'src': ['GetDeploying — GPU rental price history', 'https://getdeploying.com/gpus', 'CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/']}
    except Exception as e:   # noqa: BLE001
        err('GetDeploying GPU 대여가', e)
    # 일반 PC 용
    pc = gpu.get('pc') or {}
    try:
        d, rows = parse_vcp(get(VCP_CSV, timeout=40))
        if d > today:
            raise ValueError(f'미래 날짜 {d}')
        have = {it['id']: it for it in pc.get('items', [])}
        order = [it['id'] for it in pc.get('items', [])]
        for r in rows:
            it = have.get(r['id'])
            if it is None:
                it = have[r['id']] = {'id': r['id'], 'h': []}
                order.append(r['id'])
            it.update({'name': r['name'], 'maker': r['maker'], 'gen': r['gen']})
            if r['msrp'] and r['msrp'] > 0:
                it['msrp'] = r['msrp']
            if r['price'] is None:
                continue
            h = it['h']
            prev = next((p[1] for p in reversed(h) if p[0] < d), None)
            if not sane(prev, r['price']):
                err(f'GPU {r["name"]}', f'이상한 값 {r["price"]} (직전 {prev}) — 버림')
                continue
            row = [d, r4(r['price']), r['shop']]
            if h and h[-1][0] == d:
                h[-1] = row
            elif h and h[-1][0] > d:
                err(f'GPU {r["name"]}', f'옛 날짜 {d} (마지막 {h[-1][0]}) — 버림')
            else:
                h.append(row)
        gen_rank = {'current': 0, 'previous': 1}
        items = sorted((have[k] for k in order if have[k]['h']), key=lambda it: (gen_rank.get(it.get('gen'), 2), -(it.get('msrp') or 0), it['name']))
        pc = {'items': items, 'asof': d, 'src': ['videocardprices.com — GPU Price Index', 'https://videocardprices.com/gpu-price-index/']}
        log(f'  GPU 소매가 {d}: {len(items)}개 · ' + ' · '.join(f'{it["name"]} {it["h"][-1][1]}' for it in items[:4]))
    except Exception as e:   # noqa: BLE001
        err('videocardprices GPU 소매가', e)
    # 원/달러
    fx = gpu.get('fx') or {}
    try:
        res = yahoo('KRW=X', '1d', '5d')
        off = (res.get('meta') or {}).get('gmtoffset') or 0
        pts = [(utc(t + off).strftime('%Y-%m-%d'), c) for t, c in zip(res.get('timestamp') or [], res['indicators']['quote'][0]['close']) if c]
        if not pts or not (500 < pts[-1][1] < 5000):
            raise ValueError(f'값 이상 {pts[-1:]}')
        fx = {'d': pts[-1][0], 'v': round(pts[-1][1], 2), 'src': 'Yahoo Finance KRW=X'}
        log(f'  원/달러 {fx["d"]} {fx["v"]}')
    except Exception as e:   # noqa: BLE001
        err('원/달러', e)
    return {'ai': ai, 'pc': pc, 'fx': fx}


def sig(o):
    return json.dumps({k: v for k, v in o.items() if k not in ('updated', 'errs')}, ensure_ascii=False, sort_keys=True)


def main():
    only = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else None
    old = {}
    if os.path.exists(OUT):
        with open(OUT, encoding='utf-8') as f:
            old = json.load(f)
    new = json.loads(json.dumps(old))   # 깊은 사본 — 아래 갱신 함수들이 보관본 안의 목록을 그 자리에서 고치므로, 비교용 old 는 따로 둠(2026-12-10 · 얕은 사본이면 '변경 없음'으로 저장을 건너뜀)
    new['v'] = 1
    if only in (None, 'dx'):
        log('DRAMeXchange')
        new['dx'] = update_dx(new)
    if only in (None, 'bok'):
        log('한국은행 수출물가')
        new['bok'] = update_bok(new)
    if only in (None, 'stk'):
        log('메모리 기업 주가')
        new['stk'] = update_stk(new)
    if only in (None, 'gpu'):
        log('GPU 가격')
        new['gpu'] = update_gpu(new)
    new['errs'] = ERRS
    if old and sig(old) == sig(new):
        log('변경 없음')
        return 0
    new['updated'] = utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(new, f, ensure_ascii=False, separators=(',', ':'))
    os.replace(tmp, OUT)
    log(f'저장 {OUT} ({os.path.getsize(OUT):,} 바이트) · 오류 {len(ERRS)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
