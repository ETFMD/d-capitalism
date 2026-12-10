#!/usr/bin/env python3
"""[SEMIPRICE] 반도체 가격현황 자료 시험 — scripts/update_semiprice.py 함수 · data/semiprice.json

  python3 tests/semiprice_test.py            # 함수 + 자료
  python3 tests/semiprice_test.py --no-data  # 함수만
  python3 tests/semiprice_test.py --fresh    # 자료가 늦었는지만(워크플로가 커밋 뒤에 — 늦으면 실패로 알림)
"""
import datetime, json, os, re, sys, time

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import update_semiprice as U   # noqa: E402

N, FAIL, WARN = [0], [], []


def ok(cond, msg):
    N[0] += 1
    if not cond:
        FAIL.append(msg)
        print('  ✗', msg, flush=True)


SECTION = '''<td style="height: 25px" class="title_left"><a href="/Price/X"><font face="Arial">{title}</font></a></td>
<td class="title_right"><span class="tab_time">Last Update: {stamp} (GMT+8) <a href="#"><span>&lt;Price Notice&gt;</span></a></span></td></tr></tbody></table>
<div id="note">notice</div>
<table><tbody id="tb_X">
<tr><td class="tab_title">Item</td><td class="tab_title">Daily High</td><td class="tab_title">Daily Low</td><td class="tab_title">Session High</td><td class="tab_title">Session Low</td><td class="tab_title">Session Average</td><td class="tab_title">Session Change</td><td class="tab_title">History</td></tr>
{rows}
</tbody></table>'''
ROW = '''<tr><td class="tab_tr_gray2"><a original-title="SK Hynix、Samsung" href="/Price/Dram_Spot"><img src="/c.gif"> {name} </a></td>
<td class="tab_tr_gray">{hi}</td><td class="tab_tr_gray">{lo}</td><td class="tab_tr_gray">{hi}</td><td class="tab_tr_gray">{lo}</td><td class="tab_tr_gray">{avg}</td>
<td class="tab_tr_font9"><img src="/down.gif"><br>{chg} %</td><td class="tab_tr_gray"><img onclick="x"></td></tr>'''


def page(sections):
    return '<html><body><table><tbody><tr>' + '\n'.join(
        SECTION.format(title=t, stamp=st, rows='\n'.join(ROW.format(name=n, hi=h, lo=l, avg=a, chg=c) for n, h, l, a, c in rows)) for t, st, rows in sections) + '</body></html>'


def t_parse():
    ok(U.parse_stamp('Dec.10 2026    11:00') == ('2026-12-10', '11:00'), 'parse_stamp 기본')
    ok(U.parse_stamp('Nov.30 2026 14:40 (GMT+8)') == ('2026-11-30', '14:40'), 'parse_stamp 괄호')
    ok(U.parse_stamp('Sept.3 2026 9:05') == ('2026-09-03', '09:05'), 'parse_stamp Sept · 한 자리 시')
    ok(U.parse_stamp('May 31 2012, 12:00') == ('2012-05-31', '12:00'), 'parse_stamp 마침표 없음·쉼표')
    ok(U.parse_stamp('Feb.30 2026 10:00') is None and U.parse_stamp('loading') is None, 'parse_stamp 없는 날짜·글자는 None')
    ok(U.num('-0.60 %') == -0.6 and U.num('1,234.50') == 1234.5 and U.num('—') is None, 'num')
    p = page([('DRAM Spot Price', 'Dec.10 2026 11:00', [('DDR5 16Gb (2Gx8) 4800/5600', '70.00', '39.00', '55.833', '-0.60'), ('DDR4 8Gb (1Gx8) 3200', '72.00', '24.00', '40.607', '1.25')]),
              ('Module Spot Price', 'Nov.30 2026 14:40', [('DDR5 UDIMM 16GB 4800/5600', '280.00', '227.00', '244.000', '-0.14')]),
              ('SSD Street Price', 'Nov.27 2026 13:00', [('X', '1', '1', '1', '0')])])
    s = U.parse_spot(p)
    ok(set(s) == {'dram', 'module'}, 'parse_spot 표 둘(모르는 제목은 뺌): %s' % sorted(s))
    d = s.get('dram', {})
    ok(d.get('d') == '2026-12-10' and d.get('t') == '11:00' and len(d.get('rows', [])) == 2, 'parse_spot D램 날짜·줄 수 %s' % d)
    r = d['rows'][0]
    ok(r == {'name': 'DDR5 16Gb (2Gx8) 4800/5600', 'maker': 'SK Hynix · Samsung', 'hi': 70.0, 'lo': 39.0, 'avg': 55.833, 'chg': -0.6}, 'parse_spot 첫 줄 %s' % r)
    ok(s['module']['d'] == '2026-11-30' and s['module']['rows'][0]['avg'] == 244.0, 'parse_spot 모듈(주간 표)')
    # 'Last Update' 가 없는 표는 뺌 · 다음 표 제목을 넘어서는 몸통을 가져오지 않음
    bad = p.replace('Last Update: Nov.30 2026 14:40', 'loading...')
    s2 = U.parse_spot(bad)
    ok('module' not in s2 and s2['dram']['rows'][0]['avg'] == 55.833, "parse_spot 'Last Update' 없는 표는 뺌")
    ok(U.parse_spot('<html>바뀐 화면</html>') == {}, 'parse_spot 표가 없으면 빈 것')
    # 숫자가 빠진 줄은 뺌
    p3 = page([('DRAM Spot Price', 'Dec.10 2026 11:00', [('A', '1.0', '0.5', '0.8', '0'), ('B', '-', '-', '-', '-')])])
    ok([x['name'] for x in U.parse_spot(p3)['dram']['rows']] == ['A'], 'parse_spot 숫자 없는 줄 뺌')
    js = json.dumps([{'show_listid': 99, 'show_name': 'NAND 128Gb 16Gx8 Speedns', 'show_day': '2026-10-30T10:00:00', 'Apptype': 'M', 'show_hi': 30.8, 'show_lo': 30.3, 'show_avg': 30.608, 'show_avg_change': 0.0},
                     {'show_listid': 5, 'show_name': 'NAND  64Gb', 'show_day': 'bad', 'show_avg': 1},
                     {'show_listid': 6, 'show_name': 'Z', 'show_day': '2026-10-30T10:00:00', 'show_avg': 0}])
    c = U.parse_contract('NationalFlashContract', js)
    ok(len(c) == 1 and c[0]['name'] == 'NAND 128Gb 16Gx8 MLC' and c[0]['id'] == '99' and c[0]['d'] == '2026-10-30', 'parse_contract 낸드 MLC 이름·나쁜 날짜·0 뺌 %s' % c)
    c2 = U.parse_contract('NationalDramContract', json.dumps([{'show_listid': 481, 'show_name': 'DDR5 8GB SO-DIMM', 'show_day': '2026-10-30T15:00:00', 'Apptype': 'C', 'show_hi': 175, 'show_lo': 160, 'show_avg': 165, 'show_avg_change': 24.06}]))
    ok(c2 == [{'id': '481', 'name': 'DDR5 8GB SO-DIMM', 'd': '2026-10-30', 'hi': 175.0, 'lo': 160.0, 'avg': 165.0, 'chg': 24.06}], 'parse_contract D램 %s' % c2)
    c3 = U.parse_contract('PCC', json.dumps([{'show_listid': 27, 'Name': '1TB-mSATA/M.2 TLC PCIe-Value Grade', 'show_day': '2026-08-05T11:00:00', 'show_hi': 385, 'show_lo': 265, 'show_avg': 321, 'show_avg_change': 18.85}]))
    ok(len(c3) == 1 and c3[0]['name'].startswith('1TB-mSATA') and c3[0]['avg'] == 321.0, 'parse_contract SSD(Name 칸)')
    ok(U.parse_contract('NationalDramContract', json.dumps([{'show_listid': 1, 'show_name': 'DDR4 X Speedns', 'show_day': '2026-10-30', 'Apptype': 'M', 'show_avg': 2}]))[0]['name'] == 'DDR4 X Speedns', 'parse_contract MLC 바꾸기는 낸드만')


def t_merge():
    U.ERRS.clear()
    ok(U.sane(None, 1.0) and U.sane(10, 39.9) and not U.sane(10, 40.1) and not U.sane(10, 2.4) and not U.sane(None, 0) and not U.sane(None, None), 'sane 1/4 ~ 4배 · 양수')
    g = {'k': 'dram', 'items': []}
    key = lambda r: 'dram:' + r['name']   # noqa: E731
    U.merge_items(g, [{'name': 'A', 'maker': 'S', 'd': '2026-12-10', 'hi': 2, 'lo': 1, 'avg': 1.5, 'chg': 0.5}], key, '2026-12-10')
    U.merge_items(g, [{'name': 'A', 'd': '2026-12-10', 'hi': 2.2, 'lo': 1, 'avg': 1.6, 'chg': 0.7}], key, '2026-12-10')
    it = g['items'][0]
    ok(it['h'] == [['2026-12-10', 2.2, 1, 1.6]] and it['chg'] == 0.7 and it['maker'] == 'S', '같은 날 = 덮어쓰기(오후 세션) · maker 유지 %s' % it)
    U.merge_items(g, [{'name': 'A', 'd': '2026-12-11', 'hi': 2.4, 'lo': 1.2, 'avg': 1.8, 'chg': 12.5}, {'name': 'B', 'd': '2026-12-11', 'hi': 9, 'lo': 7, 'avg': 8, 'chg': 0}], key, '2026-12-11')
    ok([p[0] for p in g['items'][0]['h']] == ['2026-12-10', '2026-12-11'] and [x['id'] for x in g['items']] == ['dram:A', 'dram:B'], '새 날 = 뒤에 · 새 항목 = 끝에')
    U.merge_items(g, [{'name': 'A', 'd': '2026-12-09', 'hi': 2, 'lo': 1, 'avg': 1.4, 'chg': 0}], key, '2026-12-11')
    ok([p[0] for p in g['items'][0]['h']] == ['2026-12-09', '2026-12-10', '2026-12-11'], '늦게 온 옛 날짜는 그 자리에')
    U.merge_items(g, [{'name': 'A', 'd': '2026-12-12', 'hi': 99, 'lo': 90, 'avg': 95, 'chg': 0}, {'name': 'B', 'd': '2026-12-31', 'hi': 9, 'lo': 7, 'avg': 8, 'chg': 0}], key, '2026-12-12')
    ok(len(g['items'][0]['h']) == 3 and len(g['items'][1]['h']) == 1 and len(U.ERRS) == 2, '4배 넘는 값·미래 날짜는 버리고 errs 에 %s' % U.ERRS)
    U.ERRS.clear()
    U.merge_items(g, [{'name': 'A', 'd': '2026-12-12', 'hi': 7, 'lo': 6, 'avg': 6.5, 'chg': 0}], key, '2026-12-12')
    ok(g['items'][0]['h'][-1] == ['2026-12-12', 7, 6, 6.5], '직전 1.8 의 4배 안(6.5)은 받음')
    ok(U.r4(0.0123456) == 0.01235 and U.r4(55.83333) == 55.8333 and U.r4(None) is None, 'r4')
    ok(U.ym_add('202612', 1) == '202701' and U.ym_add('202601', -1) == '202512' and U.ym_add('199001', 9) == '199010', 'ym_add')


GD_HEAD = 'gpu_slug,date,billing_type,reservation_months,min_price,max_price,median_price,provider_median_price,provider_count,offering_count'
GD_WEEKS = ['2026-11-02', '2026-11-09', '2026-11-16', '2026-11-23', '2026-11-30', '2026-12-07']


def gd_csv(weeks=GD_WEEKS, last=None, head=GD_HEAD):
    """GetDeploying weekly.csv 흉내 — GPU i 의 온디맨드 = 1 + i + 주 번호 × 0.01 · 스팟 × 0.7 · 1년 약정 × 0.8 · 6개월 약정·CUSTOM 은 999 (안 읽어야 함) · last = 마지막 주 온디맨드 덮어쓰기"""
    out = [head]
    for i, g in enumerate(U.AI_GPUS):
        for j, w in enumerate(weeks):
            od = 1 + i + j * 0.01 if not (last and j == len(weeks) - 1) else last
            out += [f'{g[0]},{w},ON_DEMAND,,0.5,20,{od:.4f},{od:.4f},{10 + i},{30 + i}', f'{g[0]},{w},SPOT,,0.1,9,{(1 + i) * 0.7:.4f},1,{3},{5}',
                    f'{g[0]},{w},RESERVATION,12,0.1,9,{(1 + i) * 0.8:.4f},1,{4},{6}', f'{g[0]},{w},RESERVATION,6,0.1,9,999,1,{4},{6}', f'{g[0]},{w},CUSTOM,,0.1,9,999,1,1,1']
    out.append('nvidia-k80,2026-12-07,ON_DEMAND,,0.1,0.2,0.15,0.15,2,2')   # 목록에 없는 GPU 는 안 읽음
    return '\n'.join(out) + '\n'


VCP_HEAD = 'indexUpdatedAt,indexValue,cardId,model,manufacturer,launchMsrpUsd,newPriceUsd,retailer,percentOverMsrp,generation'


def vcp_csv(d='2026-12-09', p5090='6999.99', head=VCP_HEAD):
    rows = [('nvidia-rtx-5090', 'RTX 5090', 'NVIDIA', '1999', p5090, 'Newegg', 'current'), ('nvidia-rtx-5080', 'RTX 5080', 'NVIDIA', '999', '2080.00', 'Amazon', 'current'),
            ('amd-rx-9070-xt', 'Radeon RX 9070 XT', 'AMD', '599', '1032.30', 'Amazon', 'current'), ('nvidia-rtx-4060', 'RTX 4060', 'NVIDIA', '299', '599.00', 'Amazon', 'previous'),
            ('nvidia-gtx-1080-ti', 'GTX 1080 Ti', 'NVIDIA', '699', '445.00', 'Amazon', 'legacy'), ('intel-arc-b580', 'Arc B580', 'Intel', '249', '', '', 'current')]
    return '\n'.join([head] + ['"%sT14:44:39.473Z","168.94",%s' % (d, ','.join('"%s"' % x if x else '' for x in (r[0], r[1], r[2], r[3], r[4], r[5], '1', r[6]))) for r in rows]) + '\n'


def t_gpu_parse():
    g = U.parse_gd(gd_csv())
    ok(sorted(g) == sorted(x[0] for x in U.AI_GPUS) and 'nvidia-k80' not in g, 'parse_gd 목록 GPU 만 %s' % sorted(g)[:3])
    ok(g['nvidia-h100']['2026-12-07'] == [U.r4(1 + 3 + 0.05), U.r4(4 * 0.7), U.r4(4 * 0.8), 13], 'parse_gd 온디맨드·스팟·1년 약정·공급사(6개월·CUSTOM 안 읽음) %s' % g['nvidia-h100']['2026-12-07'])
    bad = gd_csv().replace('nvidia-h100,2026-12-07,SPOT,,0.1,9,2.8000', 'nvidia-h100,2026-12-07,SPOT,,0.1,9,0').replace('nvidia-a100,2026-12-07,RESERVATION,12,0.1,9,4.0000', 'nvidia-a100,2026-12-07,RESERVATION,12,0.1,9,5000')
    gb = U.parse_gd(bad)
    ok(gb['nvidia-h100']['2026-12-07'][1] is None and gb['nvidia-a100']['2026-12-07'][2] is None, 'parse_gd 0·1000 넘는 값은 비움 %s %s' % (gb['nvidia-h100']['2026-12-07'], gb['nvidia-a100']['2026-12-07']))
    try:
        U.parse_gd(gd_csv(head=GD_HEAD.replace('median_price', 'p50'))); ok(False, 'parse_gd 열 이름이 바뀌면 오류')
    except ValueError:
        ok(True, 'parse_gd 열 이름이 바뀌면 오류')
    d, rows = U.parse_vcp(vcp_csv())
    ids = [r['id'] for r in rows]
    ok(d == '2026-12-09' and ids == ['nvidia-rtx-5090', 'nvidia-rtx-5080', 'amd-rx-9070-xt', 'nvidia-rtx-4060', 'intel-arc-b580'], 'parse_vcp 날짜·legacy 뺌 %s %s' % (d, ids))
    ok(rows[0] == {'id': 'nvidia-rtx-5090', 'name': 'RTX 5090', 'maker': 'NVIDIA', 'msrp': 1999.0, 'gen': 'current', 'price': 6999.99, 'shop': 'Newegg'} and rows[-1]['price'] is None, 'parse_vcp 한 줄 · 값 없는 카드 %s' % rows[0])
    try:
        U.parse_vcp(vcp_csv(head=VCP_HEAD.replace('newPriceUsd', 'price'))); ok(False, 'parse_vcp 열 이름이 바뀌면 오류')
    except ValueError:
        ok(True, 'parse_vcp 열 이름이 바뀌면 오류')


def t_update(tmp):
    """출처를 흉내 내 update_* · main 을 끝에서 끝까지 — 못 받으면 보관본 그대로 · 바뀌면 저장 · 같으면 안 씀"""
    sp = page([('DRAM Spot Price', 'Dec.10 2026 11:00', [('DDR5 16Gb (2Gx8) 4800/5600', '70.00', '39.00', '55.833', '-0.60')]),
               ('Module Spot Price', 'Nov.30 2026 14:40', [('DDR5 UDIMM 16GB 4800/5600', '280.00', '227.00', '244.000', '-0.14')]),
               ('Flash Spot Price', 'Nov.30 2026 14:40', [('SLC 2Gb 256MBx8', '4.75', '4.45', '4.595', '0.59')]),
               ('GDDR Spot Price', 'Nov.30 2026 14:40', [('GDDR6 8Gb', '18.00', '10.50', '12.562', '0.00')]),
               ('Wafer Spot Price', 'Nov.30 2026 14:40', [('512Gb TLC', '16.00', '10.50', '12.659', '-8.18')])])
    cj = {'NationalDramContract': [{'show_listid': 481, 'show_name': 'DDR5 8GB SO-DIMM', 'show_day': '2026-10-30T15:00:00', 'show_hi': 175, 'show_lo': 160, 'show_avg': 165, 'show_avg_change': 24.06}],
          'NationalFlashContract': [{'show_listid': 99, 'show_name': 'NAND 128Gb 16Gx8 Speedns', 'show_day': '2026-10-30T10:00:00', 'Apptype': 'M', 'show_hi': 30.8, 'show_lo': 30.3, 'show_avg': 30.608, 'show_avg_change': 0}], 'PCC': [{'show_listid': 27, 'Name': '1TB SSD', 'show_day': '2026-08-05T11:00:00', 'show_hi': 385, 'show_lo': 265, 'show_avg': 321, 'show_avg_change': 18.85}]}
    state = {'down': set()}

    def fake_get(url, timeout=40, tries=3, headers=None):
        for k in state['down']:
            if k in url:
                raise RuntimeError('막힘')
        if url == U.DX:
            return state.get('page', sp)
        if 'HomePrice?Source=' in url:
            return json.dumps(cj[url.split('Source=')[1]])
        if url == U.GD_CSV:
            return state.get('gd') or gd_csv()
        if url == U.VCP_CSV:
            return state.get('vcp') or vcp_csv()
        raise AssertionError(url)

    def fake_ecos(key, item, t0, t1):
        if 'ecos' in state['down']:
            raise RuntimeError('ECOS 막힘')
        base = {'30911201AA': 100.0, '30911202AA': 50.0, '30911203AA': 80.0, '30911104AA': 90.0}[item]
        out, t = [], max(t0, '201001')
        while t <= min(t1, state.get('bokend', '202610')):
            out.append({'TIME': t, 'DATA_VALUE': '%.2f' % (base + int(t[4:])), 'WGT': '103.4'})
            t = U.ym_add(t, 1)
        return out

    def fake_yahoo(sym, interval, rng):
        if 'yahoo' in state['down']:
            raise RuntimeError('야후 막힘')
        if sym == 'KRW=X':
            ts = [int(datetime.datetime(2026, 12, 8 + i, 12, tzinfo=datetime.timezone.utc).timestamp()) for i in range(3)]
            return {'timestamp': ts, 'meta': {'gmtoffset': 0}, 'indicators': {'quote': [{'close': [1318.5, 1320.0, state.get('fx', 1321.07)]}]}}
        if interval == '1mo':
            ts = [int(datetime.datetime(2026, m, 1, 5).timestamp()) for m in range(1, 13)]
            return {'timestamp': ts, 'indicators': {'quote': [{'close': [100 + m for m in range(12)]}], 'adjclose': [{'adjclose': [90 + m for m in range(12)]}]}}
        ts = [int(datetime.datetime(2026, 11, 1, 6).timestamp()) + 86400 * i for i in range(30)]
        return {'timestamp': ts, 'meta': {'gmtoffset': 32400}, 'indicators': {'quote': [{'close': [200 + i if i != 5 else None for i in range(30)]}]}}

    keep = (U.get, U.ecos_rows, U.yahoo, U.OUT, U.utcnow, os.environ.get('ECOS_API_KEY'))
    U.get, U.ecos_rows, U.yahoo, U.OUT = fake_get, fake_ecos, fake_yahoo, os.path.join(tmp, 'semiprice.json')
    U.utcnow = lambda: datetime.datetime(2026, 12, 10, 4, 0)
    os.environ['ECOS_API_KEY'] = 'k'
    try:
        U.ERRS.clear(); sys.argv = ['x']
        U.main()
        d = json.load(open(U.OUT, encoding='utf-8'))
        ks = [g['k'] for g in d['dx']['g']]
        ok(ks == ['dram', 'flash', 'wafer', 'module', 'gddr', 'dramc', 'flashc', 'ssdc'], 'update_dx 그룹 차례(SPOT·CONTRACT 차례 — 화면 차례와 다름) %s' % ks)
        dr = d['dx']['g'][0]
        ok(dr['asof'] == '2026-12-10 11:00' and dr['items'][0]['h'] == [['2026-12-10', 70.0, 39.0, 55.833]] and dr['items'][0]['maker'] == 'SK Hynix · Samsung', 'update_dx D램 %s' % dr)
        ok(d['dx']['g'][5]['items'][0]['id'] == 'dramc:481' and d['dx']['g'][5]['asof'] == '2026-10-30' and d['dx']['g'][6]['items'][0]['name'] == 'NAND 128Gb 16Gx8 MLC', 'update_dx 고정거래가 항목 번호·날짜·낸드 MLC 이름')
        ok([s['k'] for s in d['bok']['s']] == ['dram', 'nand', 'sys', 'wafer'] and d['bok']['asof'] == '2026-10' and d['bok']['s'][0]['d'][0] == ['2010-01', 101.0] and d['bok']['s'][0]['w'] == 103.4, 'update_bok %s' % d['bok']['s'][0]['d'][:2])
        st = d['stk']['s'][0]
        ok(len(d['stk']['s']) == len(U.STOCKS) and st['m'][0] == ['2026-01', 90] and st['m'][-1] == ['2026-12', 101] and len(st['d']) == 29 and st['last']['c'] == 229, 'update_stk 월(수정종가)·일(빈 값 뺌)·마지막 %s' % st['last'])
        ok(abs(st['last']['chg'] - (229 / 228 - 1) * 100) < 1e-3, 'update_stk 하루 변화')
        ok(d['errs'] == [] and d.get('updated'), 'errs 없음·updated')
        ok(d['dx'].get('since') == '2026-12-10', '모으기 시작한 날 dx.since %s' % d['dx'].get('since'))
        ga, gp = d['gpu']['ai'], d['gpu']['pc']
        ok([it['id'] for it in ga['items']] == [x[0] for x in U.AI_GPUS] and ga['asof'] == '2026-12-07' and 'CC BY 4.0' in ga['src'], 'update_gpu AI 학습용 차례·asof·라이선스 %s' % ga['asof'])
        h1 = next(it for it in ga['items'] if it['id'] == 'nvidia-h100')
        ok(len(h1['h']) == 6 and h1['h'][-1] == ['2026-12-07', U.r4(4.05), U.r4(2.8), U.r4(3.2), 13] and h1['kind'] == 'dc' and h1['name'] == 'NVIDIA H100', 'update_gpu H100 주간 %s' % h1['h'][-1])
        ok([it['id'] for it in gp['items']] == ['nvidia-rtx-5090', 'nvidia-rtx-5080', 'amd-rx-9070-xt', 'nvidia-rtx-4060'] and gp['asof'] == '2026-12-09', 'update_gpu PC 용 차례(현세대 출시가 큰 차례 → 지난 세대)·값 없는 카드 뺌 %s' % [it['id'] for it in gp['items']])
        ok(gp['items'][0]['h'] == [['2026-12-09', 6999.99, 'Newegg']] and gp['items'][0]['msrp'] == 1999 and gp['items'][0]['gen'] == 'current', 'update_gpu RTX 5090 %s' % gp['items'][0])
        ok(d['gpu']['fx'] == {'d': '2026-12-10', 'v': 1321.07, 'src': 'Yahoo Finance KRW=X'}, 'update_gpu 원/달러 %s' % d['gpu']['fx'])
        m0 = os.path.getmtime(U.OUT); first = open(U.OUT, encoding='utf-8').read()
        U.ERRS.clear(); U.main()
        ok(open(U.OUT, encoding='utf-8').read() == first, '같은 내용이면 다시 쓰지 않음')
        # 다음 날: 새 세션 · 한국은행 새 달 — 보관본이 있어도 바뀐 것을 저장해야(얕은 사본으로 '변경 없음' 되던 것 — 2026-12-10)
        state['page'] = sp.replace('Dec.10 2026 11:00', 'Dec.11 2026 11:00').replace('55.833', '57.1')
        state['bokend'] = '202611'
        state['gd'] = gd_csv(GD_WEEKS[1:], last=4.3)   # 공개 파일은 최근 주만(맨 앞 주가 빠짐) · 이번 주 값 바뀜
        state['vcp'] = vcp_csv('2026-12-10', '6899.99')
        U.utcnow = lambda: datetime.datetime(2026, 12, 11, 4, 0)
        U.ERRS.clear(); U.main()
        d2 = json.load(open(U.OUT, encoding='utf-8'))
        ok(d2['dx']['g'][0]['items'][0]['h'][-1] == ['2026-12-11', 70.0, 39.0, 57.1] and len(d2['dx']['g'][0]['items'][0]['h']) == 2, '보관본 + 새 날 저장 %s' % d2['dx']['g'][0]['items'][0]['h'])
        ok(d2['bok']['asof'] == '2026-11', '보관본 + 한국은행 새 달 저장')
        ok(d2['dx'].get('since') == '2026-12-10', '다음 날에도 dx.since 는 처음 날 그대로 %s' % d2['dx'].get('since'))
        h2 = next(it for it in d2['gpu']['ai']['items'] if it['id'] == 'nvidia-h100')['h']
        ok([p[0] for p in h2] == GD_WEEKS and h2[0][1] == U.r4(4.0) and h2[-1][1] == 4.3, 'GPU 대여가: 공개 파일에서 빠진 옛 주는 보관본에 남고 이번 주는 새 값 %s' % [p[:2] for p in h2])
        p2 = d2['gpu']['pc']['items'][0]['h']
        ok(p2 == [['2026-12-09', 6999.99, 'Newegg'], ['2026-12-10', 6899.99, 'Newegg']], 'GPU 소매가: 새 날 쌓기 %s' % p2)
        # 이상한 값(10배)·미래 주·옛 날짜는 버림
        state['gd'] = gd_csv(GD_WEEKS[1:] + ['2026-12-14'], last=43.0)
        state['vcp'] = vcp_csv('2026-12-09', '6000')
        keep_d2 = json.loads(json.dumps(d2))
        U.ERRS.clear(); g3 = U.update_gpu(json.loads(json.dumps(d2)))
        h3 = next(it for it in g3['ai']['items'] if it['id'] == 'nvidia-h100')['h']
        ok('2026-12-14' not in [p[0] for p in h3] and len(h3) == 6 and sum('미래 날짜 2026-12-14' in e for e in U.ERRS) == len(U.AI_GPUS), 'GPU 대여가 미래 주 버림 %s' % U.ERRS[:2])
        state['gd'] = gd_csv(GD_WEEKS[1:], last=43.0)
        U.ERRS.clear(); g3 = U.update_gpu(json.loads(json.dumps(d2)))
        h3 = next(it for it in g3['ai']['items'] if it['id'] == 'nvidia-h100')['h']
        ok(h3[-1][1] == 4.3 and any('이상한 온디맨드 값 43' in e for e in U.ERRS), 'GPU 대여가 직전의 4배 넘는 값 버림 %s' % [e for e in U.ERRS if 'H100' in e][:1])
        ok(g3['pc']['items'][0]['h'] == p2 and any('옛 날짜 2026-12-09' in e for e in U.ERRS), 'GPU 소매가 옛 날짜 버림')
        state['gd'] = gd_csv(head=GD_HEAD.replace('median_price', 'p50')); state['vcp'] = vcp_csv('2026-12-12')   # 실행 2026-12-11 04:00 UTC = 한국 12-11
        U.ERRS.clear(); g3 = U.update_gpu(json.loads(json.dumps(d2)))
        ok(g3['ai'] == keep_d2['gpu']['ai'] and any('GetDeploying' in e and '열 이름' in e for e in U.ERRS), '대여가 파일 모양이 바뀌면 보관본 그대로 · errs')
        ok(any('videocardprices' in e and '미래 날짜' in e for e in U.ERRS) and g3['pc'] == keep_d2['gpu']['pc'], '소매가 미래 날짜(한국 날짜보다 뒤)면 보관본 그대로')
        state['gd'] = gd_csv(GD_WEEKS[1:], last=4.3); state['vcp'] = vcp_csv('2026-12-10', '6899.99')
        # 출처가 막히면 그 부분만 보관본 그대로 · errs 에 적음
        state['down'] = {'dramexchange', 'ecos', 'yahoo', 'getdeploying', 'videocardprices'}
        U.ERRS.clear(); U.main()
        d3 = json.load(open(U.OUT, encoding='utf-8'))
        ok(d3 == d2, '모두 막혀도 보관본 그대로(파일을 다시 쓰지 않음 — errs 는 실행 기록에만)')
        ok(len(U.ERRS) == 1 + 3 + 4 + len(U.STOCKS) + 3, '막힌 출처마다 errs(현물가 1 · 고정거래가 3 · 한국은행 4 · 주가 %d · GPU 대여가·소매가·원달러 3) %d개' % (len(U.STOCKS), len(U.ERRS)))
        # 화면 구조가 바뀌어 D램 표를 못 찾으면 — 현물가는 보관본 · errs
        state['down'] = set(); state['page'] = '<html>바뀐 화면</html>'
        U.ERRS.clear(); U.main()
        d4 = json.load(open(U.OUT, encoding='utf-8'))
        ok(d4['dx']['g'][:5] == d2['dx']['g'][:5] and any('D램 현물가 표를 찾지 못함' in e for e in U.ERRS), '첫 화면 구조가 바뀌면 현물가는 보관본 · errs %s' % U.ERRS)
        # --only
        state['page'] = sp.replace('Dec.10 2026 11:00', 'Dec.12 2026 11:00')
        U.utcnow = lambda: datetime.datetime(2026, 12, 12, 4, 0)
        sys.argv = ['x', '--only', 'dx']; state['down'] = {'ecos', 'yahoo'}
        U.ERRS.clear(); U.main()
        d5 = json.load(open(U.OUT, encoding='utf-8'))
        ok(d5['dx']['g'][0]['items'][0]['h'][-1][0] == '2026-12-12' and not d5['errs'], '--only dx 는 다른 출처를 건드리지 않음 %s' % d5['errs'])
        # 장중(또는 마감 30분 안)이면 오늘 막대는 종가가 아니라 빼야 — 대만 11:47 갱신 때 한국·대만·일본 종목 (2026-12-10)
        now = int(time.time())

        def live_yahoo(sym, interval, rng):
            if interval == '1mo':
                return fake_yahoo(sym, interval, rng)
            ts = [now - 86400 * (29 - i) - 600 for i in range(30)]
            return {'timestamp': ts, 'meta': {'gmtoffset': 32400, 'currentTradingPeriod': {'regular': {'start': now - 3600, 'end': now + state['end']}}},
                    'indicators': {'quote': [{'close': [300 + i for i in range(30)]}]}}
        U.yahoo = live_yahoo; state['down'] = set()
        for end, want in ((3600, 328), (-1200, 328), (-2400, 329)):   # 장중 · 마감 20분 뒤(30분 안) → 오늘 빼고 어제 값 · 마감 40분 뒤 → 오늘 값
            state['end'] = end; U.ERRS.clear()
            st = U.update_stk({})['s'][0]
            ok(st['last']['c'] == want and abs(st['last']['chg'] - (want / (want - 1) - 1) * 100) < 1e-3, '장중·마감 직후 오늘 막대 빼기 (end %+d초) %s' % (end, st['last']))
        state['end'] = 3600
        live2 = lambda sym, interval, rng: dict(live_yahoo(sym, interval, rng), meta={'gmtoffset': 32400})   # 거래 시간 정보가 없으면 그대로
        U.yahoo = live2
        ok(U.update_stk({})['s'][0]['last']['c'] == 329, '거래 시간 정보 없으면 마지막 막대 그대로')
    finally:
        U.get, U.ecos_rows, U.yahoo, U.OUT, U.utcnow = keep[:5]
        if keep[5] is None:
            os.environ.pop('ECOS_API_KEY', None)
        else:
            os.environ['ECOS_API_KEY'] = keep[5]
        sys.argv = ['x']


def load():
    with open(os.path.join(ROOT, 'data', 'semiprice.json'), encoding='utf-8') as f:
        return json.load(f)


def t_data():
    d = load()
    today = datetime.date.today().isoformat()
    ok(d.get('v') == 1 and d.get('updated'), '자료 v·updated')
    gs = {g['k']: g for g in d['dx']['g']}
    ok({'dram', 'wafer', 'dramc'} <= set(gs), 'DRAMeXchange 그룹 D램 현물가·웨이퍼·D램 고정거래가 %s' % sorted(gs))
    ok(len(gs.get('dram', {}).get('items', [])) >= 5, 'D램 현물가 항목 5개 이상')
    ok(d['dx'].get('src') == ['DRAMeXchange (TrendForce)', 'https://www.dramexchange.com/'], '출처 이름·주소(약관 6.3)')
    for g in d['dx']['g']:
        ok(g.get('name') and g.get('freq') in ('일', '주', '월', '분기') and g.get('kind') in ('spot', 'contract') and g.get('asof'), '%s 그룹 이름·주기·종류·asof' % g['k'])
        ids = [it['id'] for it in g['items']]
        ok(len(ids) == len(set(ids)), '%s 항목 id 겹침' % g['k'])
        for it in g['items']:
            h = it['h']
            ds = [p[0] for p in h]
            ok(h and ds == sorted(set(ds)) and ds[-1] <= today, '%s %s 날짜 차례·겹침·미래' % (g['k'], it['name']))
            ok(all(p[3] > 0 and p[1] > 0 and p[2] > 0 and p[2] <= p[1] * 1.0001 for p in h), '%s %s 값 양수·저가 ≤ 고가' % (g['k'], it['name']))
            ok(all(h[i - 1][3] / 4 <= h[i][3] <= h[i - 1][3] * 4 for i in range(1, len(h))), '%s %s 하루 사이 4배 넘는 변화' % (g['k'], it['name']))
            ok(it['id'].startswith(g['k'] + ':') and it.get('name'), '%s 항목 id·이름' % g['k'])
    bk = {s['k']: s for s in d['bok']['s']}
    ok(list(bk) == ['dram', 'nand', 'sys', 'wafer'], '한국은행 수출물가 4종 %s' % list(bk))
    for k, s in bk.items():
        ms = [p[0] for p in s['d']]
        ok(ms == sorted(set(ms)) and all(p[1] > 0 for p in s['d']), '한국은행 %s 달 차례·양수' % k)
        ok(len(ms) >= (400 if k in ('dram', 'sys') else 300), '한국은행 %s %d개월' % (k, len(ms)))
    ok(bk['dram']['d'][0][0] == '1990-01' and bk['nand']['d'][0][0] == '2000-01', '한국은행 시작 달 DRAM 1990-01 · 플래시 2000-01')
    st = {s['sym']: s for s in d['stk']['s']}
    ok(list(st) == [x[0] for x in U.STOCKS], '주가 종목·차례 %s' % list(st))
    for sym, s in st.items():
        ms = [p[0] for p in s['m']]; ds = [p[0] for p in s['d']]
        ok(ms == sorted(set(ms)) and ds == sorted(set(ds)) and 20 <= len(ds) <= 400, '%s 월·일 차례·개수' % sym)
        ok(s['last']['d'] == ds[-1] and s['last']['c'] == s['d'][-1][1], '%s 마지막 = 일별 끝' % sym)
        ok(all(p[1] > 0 for p in s['m'] + s['d']), '%s 값 양수' % sym)
    ok(len(st['MU']['m']) > 400, '마이크론 월 막대가 진짜 월(3개월 막대 아님) %d' % len(st['MU']['m']))
    ok(all(s['cur'] == dict((x[0], x[2]) for x in U.STOCKS)[k] for k, s in st.items()) and st['^SOX']['cur'] == 'IDX', '종목 통화(지수는 IDX — 화폐 기호 없이) %s' % [(k, s['cur']) for k, s in st.items()])
    ok(re.match(r'^\d{4}-\d{2}-\d{2}$', d['dx'].get('since') or '') and d['dx']['since'] <= today, '모으기 시작한 날 dx.since %s' % d['dx'].get('since'))
    gpu = d.get('gpu') or {}
    ai = gpu.get('ai') or {}
    ok([it['id'] for it in ai.get('items', [])] == [x[0] for x in U.AI_GPUS], 'GPU 대여가 9종·차례 %s' % [it['id'] for it in ai.get('items', [])])
    ok(ai.get('src') == ['GetDeploying — GPU rental price history', 'https://getdeploying.com/gpus', 'CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/'], 'GPU 대여가 출처·라이선스(CC BY 4.0 — 출처와 라이선스 링크)')
    for it in ai.get('items', []):
        h = it['h']; ws = [p[0] for p in h]
        ok(len(h) >= 30 and ws == sorted(set(ws)) and ws[-1] <= today and all(datetime.date.fromisoformat(w).weekday() == 0 for w in ws), 'GPU 대여가 %s 주(월요일)·차례 %d' % (it['id'], len(h)))
        ok(all((p[1] is None or 0 < p[1] < 1000) and (p[2] is None or 0 < p[2] < 1000) and (p[3] is None or 0 < p[3] < 1000) for p in h) and h[-1][1] and h[-1][4] >= 3, 'GPU 대여가 %s 값 범위·마지막 주 온디맨드·공급사 3곳 이상' % it['id'])
        od = [p[1] for p in h if p[1]]
        ok(all(od[i - 1] / 4 <= od[i] <= od[i - 1] * 4 for i in range(1, len(od))), 'GPU 대여가 %s 한 주 사이 4배 넘는 변화' % it['id'])
        ok(it.get('kind') in ('dc', 'ws', 'pc') and it.get('name') and it.get('desc'), 'GPU 대여가 %s 갈래·이름·설명' % it['id'])
    ok(ai.get('asof') == max(it['h'][-1][0] for it in ai['items']), 'GPU 대여가 asof = 마지막 주')
    pc = gpu.get('pc') or {}
    ok(len(pc.get('items', [])) >= 8 and pc.get('src') == ['videocardprices.com — GPU Price Index', 'https://videocardprices.com/gpu-price-index/'], 'GPU 소매가 8종 이상·출처 %d' % len(pc.get('items', [])))
    ok(any(it['id'] == 'nvidia-rtx-5090' for it in pc.get('items', [])), 'GPU 소매가에 RTX 5090')
    gr = [it.get('gen') for it in pc.get('items', [])]
    ok(all(g in U.VCP_GEN for g in gr) and gr == sorted(gr, key=lambda g: U.VCP_GEN.index(g)), 'GPU 소매가 세대(현세대 → 지난 세대 · legacy 없음) %s' % gr)
    for it in pc.get('items', []):
        h = it['h']; ds = [p[0] for p in h]
        ok(h and ds == sorted(set(ds)) and ds[-1] <= today and all(0 < p[1] < 1e5 and isinstance(p[2], str) for p in h) and (it.get('msrp') or 0) > 0, 'GPU 소매가 %s 날짜·값·판매처·출시가' % it['id'])
        ok(all(h[i - 1][1] / 4 <= h[i][1] <= h[i - 1][1] * 4 for i in range(1, len(h))), 'GPU 소매가 %s 하루 사이 4배 넘는 변화' % it['id'])
    fx = gpu.get('fx') or {}
    ok(500 < (fx.get('v') or 0) < 5000 and re.match(r'^\d{4}-\d{2}-\d{2}$', fx.get('d') or ''), '원/달러 %s' % fx)
    if d.get('errs'):
        WARN.append('자료 errs: %s' % d['errs'][:5])


def t_fresh():
    """늦음 알림 — D램 현물가 12일(설 연휴 최장 9일 안팎) · 주가 6일 · 한국은행 100일(매달 중순 전월 값) · GPU 대여가 15일(주 표시) · GPU 소매가 6일 · 원/달러 7일"""
    d = load()
    now = datetime.date.today()
    dram = next(g for g in d['dx']['g'] if g['k'] == 'dram')
    age = (now - datetime.date.fromisoformat(dram['asof'][:10])).days
    ok(age <= 12, 'D램 현물가가 %d일 늦음(마지막 %s)' % (age, dram['asof']))
    sa = (now - datetime.date.fromisoformat(d['stk']['asof'])).days
    ok(sa <= 6, '주가가 %d일 늦음(%s)' % (sa, d['stk']['asof']))
    y, m = map(int, d['bok']['asof'].split('-'))
    ba = (now - datetime.date(y, m, 1)).days
    ok(ba <= 100, '한국은행 수출물가가 %d일 늦음(%s)' % (ba, d['bok']['asof']))
    ga = (now - datetime.date.fromisoformat(d['gpu']['ai']['asof'])).days   # 주(월요일) 표시 — 그 주 내내 같은 날짜
    ok(ga <= 15, 'GPU 대여가가 %d일 늦음(%s 주)' % (ga, d['gpu']['ai']['asof']))
    pa = (now - datetime.date.fromisoformat(d['gpu']['pc']['asof'])).days
    ok(pa <= 6, 'GPU 소매가가 %d일 늦음(%s)' % (pa, d['gpu']['pc']['asof']))
    fa = (now - datetime.date.fromisoformat(d['gpu']['fx']['d'])).days
    ok(fa <= 7, '원/달러가 %d일 늦음(%s)' % (fa, d['gpu']['fx']['d']))


def main():
    if '--fresh' in sys.argv:
        t_fresh()
    else:
        import tempfile
        t_parse(); t_merge(); t_gpu_parse()
        with tempfile.TemporaryDirectory() as tmp:
            t_update(tmp)
        if '--no-data' not in sys.argv:
            t_data()
    for w in WARN:
        print('  ! ' + w)
    print('확인 %d개 %s' % (N[0], '통과' if not FAIL else '— 실패 %d개' % len(FAIL)))
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
