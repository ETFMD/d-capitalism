"""Run python3 tests/ria_ui.py after the official build. Only local files are served."""
from fractions import Fraction
from math import isclose
import os
from random import Random

from playwright.sync_api import sync_playwright
from yearend_ui import finish, open_page


def oracle(periods, gain, loss, used):
    """Independent rational arithmetic, no browser rounding or decimal weights."""
    def weighted(column):
        return sum(Fraction(row[column] * pct, 100)
                   for row, pct in zip(periods, (100, 80, 50)))

    c, nominal, a, b = map(weighted, range(4))
    net = a - b
    ratio = 1 if net <= 0 else 0 if net >= c else (c - net) / c
    income = max(gain - loss, 0)
    basic = min(income, max(2_500_000 - used, 0))
    deduction = min(income - basic, int(nominal * ratio))
    base = income - basic - deduction
    tax = base // 5
    return dict(basic=basic, income=income, riaDed=deduction, base=base, tax=tax,
                local=tax // 10, total=tax + tax // 10), dict(
                    a=a, b=b, c=c, nominal=nominal, ratio=ratio)


def check_engine(page):
    cases = []
    empty = (0, 0, 0, 0)
    m = 1_000_000

    def add(label, periods, gain=10*m, loss=0, used=0):
        trades = [dict(sell=gain), dict(buy=loss)]
        rows = [dict(sale=s or None, gain=g if s else None, buy=a, redeem=b)
                for s, g, a, b in periods]
        status = 'entered' if any(a or b for _, _, a, b in periods) else 'none'
        data = dict(trades=trades, usedDeduction=used, ria=dict(periods=rows, outside=status))
        cases.append((label, data, *oracle(periods, gain, loss, used)))

    for label, buy, redeem in [('none', 0, 0), ('half', 20, 0), ('zero', 40, 0),
                               ('clamp-low', 80, 1), ('net-sale', 1, 2), ('equal', 8, 8)]:
        add(label, [empty, empty, (40*m, 10*m, buy*m, redeem*m)])
    add('mixed', [(10*m, 2*m, 8*m, 1*m), (20*m, 3*m, 2*m, 5*m),
                  (20*m, 5*m, 10*m, 1*m)])
    # May and December purchases, June disposal. C uses proceeds, not gains.
    june_dec = [(0, 0, 10*m, 0), (20*m, 4*m, 0, 5*m), (20*m, 6*m, 10*m, 0)]
    add('June-December', june_dec)
    add('June-December-basic-limit', june_dec, loss=6*m)
    add('weighted-net', [(10*m, 5*m, 8*m, 0), empty, (20*m, 5*m, 0, 8*m)])
    add('loss-sale-in-C', [(20*m, 0, 5*m, 0), empty, (20*m, 10*m, 0, 0)], loss=2*m)
    add('fraction', [empty, (9_100_011, 3_100_009, 101_111, 0), (3_999_999, 111_111, 0, 33)])
    for loss in (0, 7_499_999, 7_500_000, 7_500_001, 11*m):
        add('loss '+str(loss), [(50*m, 10*m, 0, 0), empty, empty], loss=loss)
    for used in (1_000_000, 2_500_000, 2_500_001):
        add('used '+str(used), [empty, (49_999_999, 0, 0, 0), empty], used=used)
    rng = Random(9126)
    for i in range(240):
        periods = []
        for _ in range(3):
            sale = rng.randint(1, 16*m)
            periods.append((sale, rng.randint(0, sale), rng.randrange(40*m), rng.randrange(24*m)))
        gain = sum(p[1] for p in periods) + rng.randrange(5*m)
        add('seeded '+str(i), periods, gain, rng.randrange(gain+1), rng.randrange(3*m))
    results = page.evaluate('xs => xs.map(x => TAX.overseasStock(x))', [c[1] for c in cases])
    assert len(results) == len(cases)
    for (name, _, expected, detail), got in zip(cases, results):
        assert all(got.get(k) == v for k, v in expected.items()), (name, got, expected)
        assert all(isclose(got['ria'][k], float(v), rel_tol=1e-14)
                   for k, v in detail.items()), (name, got, detail)
        if name.startswith('June-December'):
            d = got['ria']
            assert (d['a'], d['b'], d['c'], d['nominal']) == (15*m, 4*m, 26*m, 6_200_000)
            assert d['ratio'] == 15/26
            if name == 'June-December':
                assert (got['riaDed'], got['total']) == (3_576_923, 863_076)
            else:
                assert (got['basic'], got['riaDed'], got['total']) == (2_500_000, 1_500_000, 0)
        if not name.startswith('seeded'):
            print(name, got['ria'], 'tax incl. local', got['total'])
    print('PASS rational reference', len(cases))
    legacy = page.evaluate('TAX.overseasStock({trades:[{sell:10000000}],ria:{sale:40000000,gain:10000000,rate:0.5}})')
    assert legacy['total'] is None and legacy['ria']['error']
    for loss, total in [(0, 1_650_000), (2*m, 1_210_000), (12*m, 0)]:
        result = page.evaluate('loss => TAX.overseasStock({trades:[{sell:10000000},{buy:loss}]})', loss)
        assert result['total'] == total and result['riaDed'] == 0
    print('PASS legacy needs confirmation, no RIA, loss offset')


def check_ui(p):
    pay = p.locator('#ost-pay')
    box = p.locator('#ost-ria-box')
    status = box.get_by_role('status')
    outside = box.get_by_role('button', name='2026년 전체 RIA 외 거래 확인')
    checkbox = p.get_by_role('checkbox', name='2026년 RIA 매도분의 공제액 추정하기')

    def choose(option):
        # The site closes popovers on scroll. Finish moving focus before opening.
        outside.focus()
        outside.evaluate("""el => new Promise(done => {
            el.scrollIntoView({block: 'center', behavior: 'instant'});
            requestAnimationFrame(() => requestAnimationFrame(() => done(true)));
        })""")
        outside.press('Enter')
        p.get_by_role('listbox').wait_for()
        p.keyboard.press('Home')
        for _ in range(['아직 모름', '대상 거래 없음', '대상 거래 입력'].index(option)):
            p.keyboard.press('ArrowDown')
        assert p.get_by_role('option', name=option).evaluate('el => document.activeElement === el')
        p.keyboard.press('Enter')

    def field(key):
        return box.locator('#ost-ria-' + key)

    def pending(phrase):
        assert pay.inner_text() == '—' and phrase in status.inner_text(), status.inner_text()
        assert not p.locator('#ost-table tr').count()

    assert pay.inner_text() == '699,116원'
    p.locator('#ost-rows input[data-k=sell]').first.fill('16000')
    assert pay.inner_text() == '1,007,116원'
    p.locator('[data-name=ost-mode] [data-v=sum]').click()
    p.locator('#ost-loss').fill('0')
    checkbox.press('Space')
    pending('매도대금')
    p.keyboard.press('Tab')
    first = box.get_by_role('textbox', name='1~5월 · 100% RIA 매도대금 (원)')
    assert first.evaluate("el => document.activeElement === el && getComputedStyle(el.parentElement).outlineStyle !== 'none'")
    field('sale-2').fill('40,000,000')
    pending('모두 입력')
    field('gain-2').fill('10000000')
    pending('대상 거래를 확인')
    choose('대상 거래 없음')
    assert pay.inner_text() == '550,000원' and '100%' in status.inner_text()
    choose('대상 거래 입력')
    pending('대상 금액')
    field('buy-2').fill('40000000')
    assert pay.inner_text() == '1,650,000원' and '조정비율 0%' in status.inner_text()
    field('redeem-2').fill('20000000')
    assert pay.inner_text() == '1,100,000원' and '조정비율 50%' in status.inner_text()
    field('redeem-2').fill('50000000')
    assert pay.inner_text() == '550,000원' and '100%' in status.inner_text()
    print('PASS 699116 / 1007116, missing inputs, 550000 / 1650000 / 1100000 / 550000')
    choose('아직 모름')
    pending('대상 거래를 확인')
    choose('대상 거래 입력')
    for v in ['-1', '1.2', '1,0', '1e4', '999999999999999999']:
        field('buy-2').fill(v)
        pending('정수')
    # Independently vary the verified deposit, keeping RIA gross proceeds at 40m.
    for i, row in enumerate([(None, None, 10, 0), (20, 4, 0, 5), (20, 6, 10, 0)]):
        for key, value in zip(('sale', 'gain', 'buy', 'redeem'), row):
            field(f'{key}-{i}').fill('' if value is None else str(value * 1_000_000))
    assert '57.6923%' in status.inner_text() and '3,576,923원' in status.inner_text()
    for v in ('15,000,000원', '4,000,000원', '26,000,000원', '6,200,000원'):
        assert v in p.locator('#ost-table').inner_text()
    assert pay.inner_text() == '863,076원'
    field('deposit').fill('50000001')
    pending('납입 한도')
    field('deposit').fill('50000000')
    assert pay.inner_text() == '863,076원'
    p.locator('#ost-loss').fill('6000000')
    assert '1,500,000원' in status.inner_text() and pay.inner_text() == '0원'
    p.locator('#ost-loss').fill('0')
    field('deposit').fill('')
    print('PASS June/December ratio 15/26, deduction 3576923, tax 863076, independent caps')
    for i, row in enumerate([(10, 2, 8, 1), (20, 3, 2, 5), (20, 5, 10, 1)]):
        for key, value in zip(('sale', 'gain', 'buy', 'redeem'), row):
            field(f'{key}-{i}').fill(str(value * 1_000_000))
    # A=14.6m B=5.5m C=36m nominal=6.9m. Floor(6.9m * 26.9 / 36).
    assert '74.7222%' in status.inner_text() and '5,155,833원' in status.inner_text(), status.inner_text()
    assert pay.inner_text() == '515,716원', pay.inner_text()
    for v in ['14,600,000원', '5,500,000원', '36,000,000원', '6,900,000원']:
        assert v in p.locator('#ost-table').inner_text()
    field('sale-0').fill('10000001')
    pending('납입 한도')
    field('deposit').fill('50000001')
    pending('납입 한도')
    field('deposit').fill('50000000')
    assert pay.inner_text() != '—'
    field('deposit').fill('0')
    pending('납입 한도')
    field('sale-0').fill('10000000')
    field('deposit').fill('')
    field('gain-0').fill('2000001')
    pending('연간')
    field('gain-0').fill('10000001')
    pending('매도대금을 초과')
    field('gain-0').fill('2000000')
    box.locator('summary').press('Enter')
    assert '60%' in box.inner_text()
    names = box.get_by_role('textbox').evaluate_all(
        "els => els.map(e => e.getAttribute('aria-label') || e.labels[0].innerText)")
    assert len(names) == len(set(names)) == 13 and all(names)
    assert status.get_attribute('aria-atomic') == 'true'
    widths = (320, 360, 375, 390, 412, 480, 768, 1024, 1440)
    for width in widths:
        p.set_viewport_size(dict(width=width, height=850))
        clipped = p.evaluate("""() => [...document.querySelectorAll('html, #ost-ria-box, #ost-ria-box *, #ost-table, #ost-table *')]
            .filter(n => n.clientWidth && n.scrollWidth > n.clientWidth + 1)
            .map(n => [n.tagName, n.id, n.scrollWidth, n.clientWidth])""")
        assert not clipped, (width, clipped)
    print('PASS mixed periods, cap, malformed values, keyboard, labels, live status, widths', widths)
    choose('대상 거래 없음')
    assert not field('buy-0').is_visible() and '100%' in status.inner_text()
    checkbox.uncheck()
    assert not box.is_visible() and pay.inner_text() == '1,650,000원'


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        page, errors = open_page(browser, 'stocktax', '2026-12-29T03:00:00Z')
        check_engine(page)
        check_ui(page)
        finish(page, errors)
        browser.close()
    print('PASS /stocktax/ RIA')
