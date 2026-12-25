"""Rebuild pages before running: python3 tests/yearend_ui.py (Playwright + Chromium)."""
from datetime import datetime
import json
from pathlib import Path
import os
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright
from t72_ui import RCK_JS

ROOT = Path(__file__).resolve().parents[1]
BASE = 'http://localhost/'

def open_page(browser, path, iso, zone='Asia/Seoul', debug=False):
    ctx = browser.new_context(timezone_id=zone, locale='ko-KR', service_workers='block',
                              viewport={'width': 390, 'height': 854})
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.set_default_timeout(7000)
    page.clock.set_fixed_time(datetime.fromisoformat(iso.replace('Z', '+00:00')))
    if debug:
        page.add_init_script("localStorage.setItem('muhan4-debug-settling','1')")

    def serve(route):
        url = urlsplit(route.request.url)
        if url.hostname != 'localhost' or route.request.method != 'GET':
            return route.abort()
        f = (ROOT / url.path.lstrip('/')).resolve()
        if f.is_dir():
            f = f / 'index.html'
        if ROOT not in f.parents or not f.is_file():
            return route.abort()
        if f.name == 'muhan.json':
            data = json.loads(f.read_text())
            for item in data['tickers'].values():
                # 휴장일 일봉도 넣어 당일 필터를 확인한다.
                item['days'] = [{'date': d, 'close': price, 'open': price, 'dayHigh': price}
                                for d, price in [('2026-12-22', 50), ('2026-12-23', 51),
                                                 ('2026-12-24', 52), ('2026-12-25', 53),
                                                 ('2027-11-26', 54)] if d != '2026-12-25' or iso.startswith(d)]
                item['closes'] = []
                item['quote'] = {'price': 55, 'time': 1798069500}
            return route.fulfill(json=data)
        return route.fulfill(path=f)

    ctx.route('**/*', serve)
    page.goto(BASE + path + '/')
    return page, errors


def start(page):
    page.locator('[data-in="su:cap"]').fill('20000')
    page.locator('[data-act="su-start"]').click()
    page.locator('#mh-loc-hint').wait_for()


def finish(page, errors):
    assert not errors, errors
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), page.url
    page.context.close()


def check_content(browser):
    for path in ['dividend-calendar', 'learn/monthly-dividend-etf', 'stocktax']:
        p, errors = open_page(browser, path, '2026-12-24T18:00:00Z')
        body = p.locator('body').inner_text()
        if path == 'stocktax':
            for phrase in ('매도 대금 결제일', '소득세법 제98조', '2026년 귀속', '2027년 5월 1일~31일',
                           '시장·증권사별 연말 매매 마감 공지'):
                assert phrase in body, phrase
            assert '12월 31일에 판 주식' not in body
            assert p.locator('#ost-pay').inner_text() == '699,116원'
            p.locator('#ost-rows input[data-k=sell]').first.fill('16000')
            assert p.locator('#ost-pay').inner_text() == '1,007,116원'
        else:
            assert '보통 기준일 2영업일 뒤' not in body
            assert '종목·운용사·회차' in body and '분배금 확정 공시' in body
        finish(p, errors)
        print('PASS', path)


def check_salary(browser):
    for zone in ['Asia/Seoul', 'America/Los_Angeles', 'Pacific/Auckland']:
        for time, month, rate, net, ins in [
            ('14:59:59', '2026-12', '4.75%', '3,571,586원', '385,400원'),
            ('15:00:00', '2027-01', '5%', '3,560,576원', '396,410원'),
        ]:
            p, errors = open_page(browser, 'salary', '2026-12-31T' + time + 'Z', zone)
            assert p.locator('[data-ins=y]').first.inner_text() == month[:4]
            assert p.locator('[data-ins=pensionE]').first.inner_text() == rate
            assert p.locator('#sal-net').inner_text() == net, (zone, time)
            assert p.locator('#sal-table td').nth(2).inner_text() == rate
            assert p.locator('#sal-ref .fc-hl td').nth(2).inner_text() == ins
            assert p.locator('#sal-ref .fc-hl td').last.inner_text() == net
            # 입력 후 메인 1회와 참고표 15행이 모두 같은 월을 명시하는지 확인한다.
            p.evaluate("""() => {
              window.months = [];
              const calc = FC.salary;
              FC.salary = o => { months.push(o.ymd); return calc(o); };
            }""")
            p.locator('#sal-annual').fill('60000000')
            assert p.evaluate('months') == [month] * 16, p.evaluate('months')
            assert p.locator('#sal-net').inner_text() == p.locator('#sal-ref .fc-hl td').last.inner_text()
            finish(p, errors)
            print('PASS salary', zone, month, rate, net)


def check_market(browser):
    # UTC, 확정 일봉 마지막 날짜, 기준가 출처, 마감 후 15분 주의, 디버그
    for iso, last, live, warn, debug in [
        ('2026-12-23T20:59:59Z', '2026-12-22', True, False, False),
        ('2026-12-23T21:00:00Z', '2026-12-23', True, True, False),
        ('2026-12-23T21:15:00Z', '2026-12-23', True, False, False),
        ('2026-12-24T17:59:59Z', '2026-12-23', True, False, False),
        ('2026-12-24T18:00:00Z', '2026-12-24', False, True, False),
        ('2026-12-24T18:14:59Z', '2026-12-24', False, True, False),
        ('2026-12-24T18:15:00Z', '2026-12-24', False, False, False),
        ('2026-12-24T21:00:00Z', '2026-12-24', False, False, False),
        ('2026-12-25T21:05:00Z', '2026-12-24', False, False, False),
        ('2026-12-25T21:05:00Z', '2026-12-24', False, True, True),
        ('2027-11-26T17:59:59Z', '2026-12-24', True, False, False),
        ('2027-11-26T18:00:00Z', '2027-11-26', False, True, False),
    ]:
        p, errors = open_page(browser, 'muhan', iso, debug=debug)
        start(p)
        p.wait_for_function('MHdebug.curD().mk?.prices.length > 0')
        got = p.evaluate('MHdebug.curD().mk.prices.at(-1).date')
        assert got == last, (iso, got)
        assert ('종가 확정 전' in p.locator('#mh-root').inner_text()) == warn, iso
        assert ('기준가 = 현재가' if live else '기준가 = 직전 종가') in p.locator('#mh-loc-hint').inner_text(), iso
        finish(p, errors)
        print('PASS muhan', iso, last, 'warning', warn, 'debug', debug)

    p, errors = open_page(browser, '72', '2026-12-24T17:30:00Z')
    start(p)
    p.locator('#mh-rck.now').wait_for()
    assert '조기 폐장일' in p.locator('#mh-rck-t').inner_text()
    assert '02:30' in p.locator('#mh-rck-t').inner_text()
    checks = p.evaluate(RCK_JS)
    assert checks and all(r['ok'] for r in checks), [r for r in checks if not r['ok']]
    finish(p, errors)
    print('PASS 72 early reminder + existing RCK_JS', len(checks))


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        check_content(browser)
        check_salary(browser)
        check_market(browser)
        browser.close()
