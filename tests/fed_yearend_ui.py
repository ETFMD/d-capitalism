"""python3 tests/fed_yearend_ui.py after building. Only local GETs (yearend_ui.open_page)."""
import json
import os
import re
import sys
from unittest.mock import patch

from playwright.sync_api import sync_playwright
from yearend_ui import ROOT, open_page, finish

sys.path.insert(0, str(ROOT / 'scripts'))
import data_facts

# 28d1fb22 data/fedind.json. The updater can reuse the last schedule without a new fetch.
FIXTURE = {'meet': [{'d': '2027-01-27', 'sep': 0, 'note': ''},
          {'d': '2027-03-17', 'sep': 1, 'note': ''},
          {'d': '2027-04-28', 'sep': 0, 'note': ''},
          {'d': '2027-06-09', 'sep': 1, 'note': ''},
          {'d': '2027-07-28', 'sep': 0, 'note': ''},
          {'d': '2027-09-15', 'sep': 1, 'note': ''},
          {'d': '2027-10-27', 'sep': 0, 'note': '통화정책 전략 회의'},
          {'d': '2027-11-17', 'sep': 1, 'note': ''}],
 'effr': {'d': '2026-12-23', 'v': 4.14, 'lo': 4.0, 'hi': 4.25},
 'tgt': [['2026-12-10', 4.0, 4.25]],
 'fut': {'t': 1798280510,
         'rows': [['2026-12', 'ZQZ26.CBT', 95.93, 1798136086, 95.933],
                  ['2027-01', 'ZQF27.CBT', 95.83, 1798136087, 95.83],
                  ['2027-02', 'ZQG27.CBT', 95.645, 1798136088, 95.65],
                  ['2027-03', 'ZQH27.CBT', 95.56, 1798135980, 95.565],
                  ['2027-04', 'ZQJ27.CBT', 95.455, 1798135907, 95.465],
                  ['2027-05', 'ZQK27.CBT', 95.37, 1798136062, 95.385],
                  ['2027-06', 'ZQM27.CBT', 95.3, 1798136074, 95.315],
                  ['2027-07', 'ZQN27.CBT', 95.265, 1798136099, 95.28],
                  ['2027-08', 'ZQQ27.CBT', 95.24, 1798136072, 95.255],
                  ['2027-09', 'ZQU27.CBT', 95.24, 1798135654, 95.25],
                  ['2027-10', 'ZQV27.CBT', 95.24, 1798135654, 95.25],
                  ['2027-11', 'ZQX27.CBT', 95.265, 1798135940, 95.27],
                  ['2027-12', 'ZQZ27.CBT', 95.295, 1798135867, 95.3]]},
 'cal': []}
DECISIONS = ['2027-' + md for md in ('01-27', '03-17', '04-28', '06-09', '07-28', '09-15', '11-17')]


def check_fed(browser, day, dates, next_day, strategy):
    p, errors = open_page(browser, 'fed-indicators', day + 'T18:30:00Z')
    p.wait_for_function('window.FIdebug && FIdebug.S.d')
    path = p.evaluate("""fixture => {
        Object.assign(FIdebug.S.d, fixture);
        FIdebug.S.live = {};
        FIdebug.render();
        return FIdebug.pathNow().P.map(x => [x.d, x.mid]);
    }""", FIXTURE)
    assert [row[0] for row in path] == dates, path
    rows = p.locator('#fi-path-t tr td:first-child').all_text_contents()
    assert len(rows) == len(dates) and all(
        row.startswith(f'{int(d[5:7])}월 {int(d[-2:])}일') for row, d in zip(rows, dates)), rows
    card = p.locator('#fi-kpis .fi-kpi').nth(1).inner_text()
    assert next_day in card and '14:00 발표' in card and '전략' not in card, card
    if len(path) == 7:
        assert abs(path[0][1] - 4.34) < 1e-9 and abs(path[-1][1] - 4.69) < 1e-9, path
        assert abs(path[5][1] - 4.745) < 1e-9, path
    cal = p.locator('#fi-cal tr').filter(has_text='통화정책 전략 회의')
    assert cal.count() == int(strategy), cal.all_text_contents()
    if strategy:
        text = cal.inner_text()
        assert all(s in text for s in ('10월 27일', '미국 동부', '금리 결정 없음')), text
        assert not re.search(r'\d+:\d+|기자회견|발표됨|선물|%', text), text
        decision = p.locator('#fi-cal tr').filter(has_text='FOMC 금리 결정').last.inner_text()
        assert '11월 18일' in decision and '04:00' in decision, decision
    data = json.loads((ROOT / 'data/fedind.json').read_text())
    with patch.object(data_facts, '_load', return_value={**data, **FIXTURE, 'today': day}):
        summary = data_facts.autosum_fedind()
        assert '다음 FOMC 금리 결정은 미국 동부 기준 2027년 ' + next_day in summary
    finish(p, errors)
    print('PASS FOMC', day, path)


def check_tax(browser):
    p, errors = open_page(browser, 'stocktax', '2026-12-26T12:00:00Z')
    faq = p.locator('details.g-faq').filter(has_text='손실 난 종목은 언제')
    faq.locator('summary').click()
    assert all(s in faq.inner_text() for s in ('미국 현지', 'T+1', '국내 증권사', '거래 세션별 마감', '국내 결제일'))
    assert p.locator('#ost-pay').inner_text() == '699,116원'
    p.locator('#ost-rows input[data-k=sell]').first.fill('16000')
    assert p.locator('#ost-pay').inner_text() == '1,007,116원'
    finish(p, errors)

    p, errors = open_page(browser, 'year-end-tax', '2026-12-26T12:00:00Z')
    p.locator('details[data-sec=house] summary').click()
    hint = p.locator('label:has(#ye-rent) .fc-hint').inner_text()
    assert all(s in hint for s in ('총급여 8천만원 이하', '전입신고 필수', '국민주택규모 이하 또는 기준시가 4억원 이하',
                                   '기본공제 대상 자녀', '입양자·위탁아동', '손자녀'))
    # 4억원을 넘는 도시 주택도 자녀 등 3명, 전용 90㎡이면 면적 요건을 충족한다.
    assert '85㎡' not in hint and '3명 이상이면 주거전용면적 100㎡ 이하 또는 기준시가 4억원 이하' in hint
    for rent, refund, tax in [(None, '183,030원 환급', '2,333,113원'), ('6000000', '1,305,030원 환급', '1,211,113원')]:
        if rent:
            p.locator('#ye-rent').fill(rent)
        assert p.locator('#ye-val').inner_text() == refund and p.locator('#ye-k1').inner_text() == tax
    finish(p, errors)
    print('PASS stocktax FAQ, rent hint and unchanged amounts')


if __name__ == '__main__':
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        check_tax(b)
        check_fed(b, '2026-12-26', DECISIONS, '1월 27일', True)
        for date in ('2027-09-16', '2027-10-27', '2027-10-28'):
            check_fed(b, date, DECISIONS[-1:], '11월 17일', date != '2027-10-28')
        b.close()
