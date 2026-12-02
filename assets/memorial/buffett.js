/* [MEMORIAL] 워런 버핏 추모 팝업 (2026-12-02 사용자 요청 · 1주일)
   · 2026-12-02 00:00 ~ 2026-12-08 24:00 (한국 시간) 동안 사이트에 들어오면 한 번 뜸 — 기간 밖이면 아무것도 하지 않음
     (기간이 끝난 뒤 이 폴더와 이 파일을 부르는 <script> 두 줄(src/index.html · scripts/build_learn.py)을 지우면 됨)
   · 새로고침·새로 들어올 때마다 뜸 · 같은 탭에서 이미 본 뒤 사이트 안 다른 페이지로 옮길 때만 안 뜸(sessionStorage + 같은 사이트 referrer · 뒤로 가기)
   · '오늘 하루 보지 않기' → 그날 자정(한국 시간)까지 새로고침·새 접속에도 안 뜸(localStorage)
   · 별세 일시(DIED): 버크셔 해서웨이 공식 발표(2026-12-01, "passed away peacefully today")에 시각이 없어 날짜까지만 —
     시·분·초가 공개되면 h·mi·s 만 채우면 화면에 그 단위까지 나옴 (초 → 분 → 시 → 날짜 순으로 아는 만큼)
   · 그림: assets/memorial/buffett-2026.webp — Aaron Friedman 사진(CC BY 2.0)을 연필화로 바꾼 것 (출처는 CREDITS.txt · 팝업 아래 표시)
   · 자동 검사(tests/run_regression.py)는 window.__dcNoMemorial = 1 로 다른 검사를 가리지 않게 끄고, 팝업 검사(memorial_check)에서만 켜서 확인 */
(function () {
  'use strict';
  if (window.__dcNoMemorial || window.__dcMemorial) return;
  window.__dcMemorial = 1;
  var START = Date.UTC(2026, 11, 1, 15, 0, 0);   // 2026-12-02 00:00 KST
  var END = Date.UTC(2026, 11, 8, 15, 0, 0);     // 2026-12-09 00:00 KST (12-08 하루 끝까지)
  var DIED = { y: 2026, mo: 12, d: 1, h: null, mi: null, s: null };   // 미국 현지시간(오마하, 중부 표준시)
  var KEY_HIDE = 'dc-mem-buffett-hide', KEY_SEEN = 'dc-mem-buffett-seen';
  var now = Date.now();
  if (!(now >= START && now < END)) return;
  function get(st, k) { try { return window[st].getItem(k); } catch (e) { return null; } }
  function put(st, k, v) { try { window[st].setItem(k, v); } catch (e) {} }
  var hideUntil = +get('localStorage', KEY_HIDE) || 0;
  if (hideUntil > now) return;   // '오늘 하루 보지 않기' — 이것만 새로고침·새 접속에도 안 뜨게 함
  /* 새로고침 · 새로 들어옴(주소 입력·검색·외부 링크·새 탭) → 뜸 (2026-12-02 17:43 사용자: 새로고침하면 다시 떠야 함)
     같은 탭에서 이미 보고 사이트 안 다른 페이지로 옮김(링크·뒤로 가기) → 안 뜸 (도구마다 페이지가 따로라 옮길 때마다 뜨지 않게) */
  var nav = '', inSite = false;
  try { var ne = performance.getEntriesByType('navigation')[0]; nav = ne ? ne.type : (performance.navigation && performance.navigation.type === 1 ? 'reload' : performance.navigation && performance.navigation.type === 2 ? 'back_forward' : ''); } catch (e) {}
  try { inSite = !!document.referrer && new URL(document.referrer).origin === location.origin; } catch (e) {}
  if (nav !== 'reload' && get('sessionStorage', KEY_SEEN) && (inSite || nav === 'back_forward')) return;

  var EN = (document.documentElement.getAttribute('lang') || '').indexOf('en') === 0;
  var SCRIPT = document.currentScript && document.currentScript.src;
  var IMG = SCRIPT ? SCRIPT.replace(/[^\/]*$/, 'buffett-2026.webp') : '/assets/memorial/buffett-2026.webp';
  var pad = function (n) { return (n < 10 ? '0' : '') + n; };
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function diedText() {   // 아는 단위까지만: 초 → 분 → 시 → 날짜
    var t = DIED, clock = '';
    if (t.h != null) clock = ' ' + pad(t.h) + (t.mi != null ? ':' + pad(t.mi) + (t.s != null ? ':' + pad(t.s) : '') : (EN ? 'h' : '시'));
    return EN ? MON[t.mo - 1] + ' ' + t.d + ', ' + t.y + clock : t.y + '. ' + t.mo + '. ' + t.d + clock;
  }
  var T = EN ? {
    tag: 'In Memoriam', close: 'Close', today: 'Hide for today',
    h: 'Remembering Warren Buffett,<br>the legend of value investing',
    life: 'Aug 30, 1930 – ' + diedText(), lifeNote: '(U.S. local time · aged 96)',
    p1: 'Warren E. Buffett, the “Oracle of Omaha” and Chairman Emeritus of Berkshire Hathaway, passed away peacefully on December 1, 2026 (U.S. local time). He was 96.',
    p2: 'He bought his first stock at 11 and spent a lifetime buying wonderful businesses at fair prices and holding them for the long run. From 1965 through 2024 Berkshire’s stock compounded at 19.9% a year, against 10.4% for the S&amp;P 500 with dividends — roughly a 55,000-fold gain. He also pledged more than 99% of his wealth to philanthropy.',
    q: '“Someone’s sitting in the shade today because someone planted a tree a long time ago.”', qBy: '— Warren Buffett',
    p3: 'We will remember his lessons on compounding and patience. Rest in peace.', sign: '— Decoding Capitalism',
    src: 'Source: <a href="https://www.berkshirehathaway.com/dec0126.pdf" target="_blank" rel="noopener">Berkshire Hathaway announcement (Dec 1, 2026)</a>',
    credit: 'Drawing: pencil-style rendering of a photo by <a href="https://www.flickr.com/photos/9887729@N03/4395161160/" target="_blank" rel="noopener">Aaron Friedman</a> (<a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>)',
    alt: 'Pencil portrait of a smiling Warren Buffett with black mourning ribbons'
  } : {
    tag: '謹弔', close: '닫기', today: '오늘 하루 보지 않기',
    h: '가치투자의 전설,<br>워런 버핏을 추모합니다',
    life: '1930. 8. 30 – ' + diedText(), lifeNote: '(미국 현지시간 · 향년 96세)',
    p1: '‘오마하의 현인’ 워런 버핏 버크셔 해서웨이 명예회장이 2026년 12월 1일(미국 현지시간) 향년 96세로 평온히 눈을 감았습니다.',
    p2: '열한 살에 첫 주식을 산 뒤 평생 ‘훌륭한 기업을 적정한 가격에 사서 오래 보유한다’는 원칙을 지켰습니다. 1965~2024년 버크셔 해서웨이 주가는 연평균 19.9% 올라(같은 기간 S&amp;P 500 배당 포함 10.4%) 약 5만 5천 배가 되었고, 재산의 99% 이상을 기부하겠다는 약속으로 부를 어떻게 써야 하는지도 보여 주었습니다.',
    q: '“누군가 오늘 그늘에 앉아 쉴 수 있는 것은<br>오래전에 누군가 나무를 심었기 때문입니다.”', qBy: '— 워런 버핏',
    p3: '복리와 인내의 가치를 몸소 보여 준 그의 가르침을 오래 기억하겠습니다. 삼가 고인의 명복을 빕니다.', sign: '— 디코딩 자본주의',
    src: '출처: <a href="https://www.berkshirehathaway.com/dec0126.pdf" target="_blank" rel="noopener">버크셔 해서웨이 공식 발표(2026. 12. 1)</a>',
    credit: '그림: <a href="https://www.flickr.com/photos/9887729@N03/4395161160/" target="_blank" rel="noopener">Aaron Friedman</a> 사진(<a href="https://creativecommons.org/licenses/by/2.0/deed.ko" target="_blank" rel="noopener">CC BY 2.0</a>)을 연필화로 바꿈',
    alt: '검은 근조 리본을 단 워런 버핏의 웃는 얼굴 연필 초상화'
  };

  /* 흰 국화(꽃잎 3겹 + 꽃술 + 줄기·잎) — 다크·라이트 어디서나 보이게 옅은 회색 윤곽 */
  function flower() {
    var s = '', layers = [[22, 27, 5.2, '#ffffff'], [16, 19, 4.6, '#f6f7f9'], [11, 11.5, 3.6, '#eceef2']];
    layers.forEach(function (L, li) {
      for (var i = 0; i < L[0]; i++) {
        var a = (360 / L[0]) * i + li * 7;
        s += '<ellipse cx="60" cy="' + (60 - L[1] / 1.6) + '" rx="' + L[2] + '" ry="' + (L[1] / 1.55) + '" fill="' + L[3] + '" stroke="#c9ced6" stroke-width=".7" transform="rotate(' + a + ' 60 60)"/>';
      }
    });
    return '<svg class="dcmem-fl" viewBox="0 0 120 170" aria-hidden="true" focusable="false">' +
      '<path d="M60 92 C58 118 63 140 57 168" stroke="#6f8a68" stroke-width="3" fill="none" stroke-linecap="round"/>' +
      '<path d="M59 128 C44 118 33 121 24 130 C37 135 49 135 59 128Z" fill="#7d9776" opacity=".9"/>' +
      '<path d="M60 146 C74 136 86 138 95 146 C82 152 70 152 60 146Z" fill="#7d9776" opacity=".9"/>' +
      s + '<circle cx="60" cy="60" r="6.5" fill="#eef0d8" stroke="#c9ced6" stroke-width=".7"/></svg>';
  }

  var CSS =
    '.dcmem-ov{position:fixed;inset:0;z-index:10008;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(6,7,10,.68);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);animation:dcmemIn .35s ease-out}' +
    '.dcmem-box{--m-card:var(--bg2,#17171c);--m-tx:var(--text,#e4e4e5);--m-t2:var(--text2,#9e9ea4);--m-t3:var(--text3,#6d6d76);--m-bd:rgba(255,255,255,.10);--m-btn:rgba(255,255,255,.06);' +
      'position:relative;width:min(440px,100%);max-height:calc(100vh - 32px);max-height:calc(100dvh - 32px);overflow-y:auto;overscroll-behavior:contain;background:var(--m-card);color:var(--m-tx);border:1px solid var(--m-bd);border-radius:18px;padding:22px 22px 0;outline:none;box-shadow:0 24px 70px rgba(0,0,0,.5);text-align:center;font-family:\'Noto Sans KR\',sans-serif;word-break:keep-all;overflow-wrap:break-word;-webkit-font-smoothing:antialiased}' +
    'html[data-theme="light"] .dcmem-box{--m-card:var(--bg2,#fff);--m-tx:var(--text,#191f28);--m-t2:var(--text2,#4e5968);--m-t3:var(--text3,#8b95a1);--m-bd:rgba(0,27,55,.10);--m-btn:rgba(0,27,55,.05)}' +
    '.dcmem-x{position:absolute;top:10px;right:10px;width:34px;height:34px;border-radius:50%;border:1px solid var(--m-bd);background:var(--m-btn);color:var(--m-t2);font-size:20px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;z-index:2}' +
    '.dcmem-x:hover{color:var(--m-tx)}' +
    '.dcmem-tag{margin:0 0 12px;font-size:12px;letter-spacing:.32em;color:var(--m-t2);font-weight:500}' +
    '.dcmem-fig{position:relative;width:min(206px,58%);margin:0 auto 16px}' +
    '.dcmem-frame{position:relative;overflow:hidden;padding:7px;background:#f6f3ec;border:3px solid #23211e;border-radius:3px;box-shadow:0 0 0 1px rgba(255,255,255,.08),0 10px 26px rgba(0,0,0,.35)}' +
    '.dcmem-frame img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;background:#ece9e2}' +
    '.dcmem-rb{position:absolute;top:19px;width:96px;height:11px;background:#121212;box-shadow:0 1px 2px rgba(0,0,0,.35)}' +
    '.dcmem-rb.l{left:-26px;transform:rotate(-45deg)}.dcmem-rb.r{right:-26px;transform:rotate(45deg)}' +
    '.dcmem-fl{position:absolute;left:-30px;bottom:-26px;width:72px;height:auto;transform:rotate(-24deg);filter:drop-shadow(0 3px 5px rgba(0,0,0,.28))}' +
    '.dcmem-box h2{margin:0 0 8px;font-size:19px;line-height:1.42;font-weight:700;letter-spacing:-.3px;color:var(--m-tx)}' +
    '.dcmem-life{margin:0 0 14px;font-size:14px;font-weight:600;color:var(--m-tx);font-variant-numeric:tabular-nums}' +
    '.dcmem-life small{display:block;margin-top:2px;font-size:11.5px;font-weight:400;color:var(--m-t3)}' +
    '.dcmem-p{margin:0 0 10px;font-size:13.2px;line-height:1.72;color:var(--m-t2);text-align:left}' +
    '.dcmem-q{margin:14px 0;padding:12px 14px;border-left:3px solid var(--m-bd);background:var(--m-btn);border-radius:0 10px 10px 0;font-size:13.5px;line-height:1.65;color:var(--m-tx);text-align:left}' +
    '.dcmem-q cite{display:block;margin-top:4px;font-style:normal;font-size:12px;color:var(--m-t3)}' +
    '.dcmem-sign{margin:2px 0 12px;font-size:12.5px;color:var(--m-t2);text-align:right}' +
    '.dcmem-src{margin:0;font-size:11px;line-height:1.6;color:var(--m-t3);text-align:left}' +
    '.dcmem-src a{color:inherit;text-decoration:underline;text-underline-offset:2px}' +
    '.dcmem-act{position:sticky;bottom:0;display:flex;gap:8px;margin:14px -22px 0;padding:12px 22px 16px;background:var(--m-card);border-top:1px solid var(--m-bd)}' +
    '.dcmem-act button{flex:1;min-height:44px;border-radius:12px;font:inherit;font-size:14px;font-weight:600;cursor:pointer}' +
    '.dcmem-today{border:1px solid var(--m-bd);background:transparent;color:var(--m-t2)}' +
    '.dcmem-ok{border:none;background:#2b2b31;color:#f2f3f5}' +
    'html[data-theme="light"] .dcmem-ok{background:#191f28;color:#fff}' +
    '.dcmem-act button:focus-visible,.dcmem-x:focus-visible{outline:2px solid #3182f6;outline-offset:2px}' +
    '@media (max-height:700px){.dcmem-fig{width:min(160px,50%)}.dcmem-box h2{font-size:17px}}' +
    '@media (max-width:360px){.dcmem-box{padding:20px 16px 0}.dcmem-act{margin:14px -16px 0;padding:10px 16px 14px}}' +
    /* 넓은 화면: 그림 왼쪽 · 글 오른쪽 (높이 900px 화면에서도 스크롤 없이 버튼까지 보이게) */
    '@media (min-width:720px){.dcmem-box{width:min(780px,100%);padding:26px 28px 0;text-align:left}.dcmem-grid{display:grid;grid-template-columns:236px minmax(0,1fr);gap:30px;align-items:start}' +
      '.dcmem-left{position:sticky;top:0;text-align:center;padding-top:6px}.dcmem-fig{width:100%;margin:0 0 6px}.dcmem-box h2{margin-top:4px;padding-right:36px}.dcmem-act{margin:16px -28px 0;padding:12px 28px 18px;justify-content:flex-end}.dcmem-act button{flex:0 0 auto;padding:0 22px}}' +
    '@keyframes dcmemIn{from{opacity:0}to{opacity:1}}' +
    '@media (prefers-reduced-motion:reduce){.dcmem-ov{animation:none}}' +
    '@media print{.dcmem-ov{display:none!important}}';

  function show() {
    if (document.getElementById('dc-memorial')) return;
    put('sessionStorage', KEY_SEEN, '1');
    var st = document.createElement('style'); st.id = 'dc-memorial-css'; st.textContent = CSS; document.head.appendChild(st);
    var ov = document.createElement('div');
    ov.className = 'dcmem-ov'; ov.id = 'dc-memorial';
    ov.innerHTML =
      '<div class="dcmem-box" role="dialog" aria-modal="true" aria-labelledby="dcmem-h" aria-describedby="dcmem-d" tabindex="-1">' +
        '<button type="button" class="dcmem-x" data-act="close" aria-label="' + T.close + '">×</button>' +
        '<div class="dcmem-grid"><div class="dcmem-left"><p class="dcmem-tag">' + T.tag + '</p>' +
        '<div class="dcmem-fig"><div class="dcmem-frame"><img src="' + IMG + '" width="600" height="750" alt="' + T.alt + '" decoding="async">' +
          '<span class="dcmem-rb l" aria-hidden="true"></span><span class="dcmem-rb r" aria-hidden="true"></span></div>' + flower() + '</div></div><div class="dcmem-right">' +
        '<h2 id="dcmem-h">' + T.h + '</h2>' +
        '<p class="dcmem-life">' + T.life + '<small>' + T.lifeNote + '</small></p>' +
        '<div id="dcmem-d"><p class="dcmem-p">' + T.p1 + '</p><p class="dcmem-p">' + T.p2 + '</p>' +
          '<blockquote class="dcmem-q">' + T.q + '<cite>' + T.qBy + '</cite></blockquote>' +
          '<p class="dcmem-p">' + T.p3 + '</p><p class="dcmem-sign">' + T.sign + '</p></div>' +
        '<p class="dcmem-src">' + T.src + '<br>' + T.credit + '</p></div></div>' +
        '<div class="dcmem-act"><button type="button" class="dcmem-today" data-act="today">' + T.today + '</button>' +
          '<button type="button" class="dcmem-ok" data-act="close">' + T.close + '</button></div>' +
      '</div>';
    var prevFocus = document.activeElement, root = document.documentElement, prevOv = root.style.overflow;
    root.style.overflow = 'hidden';
    document.body.appendChild(ov);
    var box = ov.firstChild;
    function close(today) {
      if (today) {   // 그날 한국 시간 자정까지
        var day = 86400000, kst = 9 * 3600000, t = Date.now();
        put('localStorage', KEY_HIDE, String(Math.floor((t + kst) / day) * day + day - kst));
      }
      document.removeEventListener('keydown', onKey, true);
      if (ov.parentNode) ov.parentNode.removeChild(ov);
      root.style.overflow = prevOv;
      if (prevFocus && prevFocus.focus && document.contains(prevFocus)) { try { prevFocus.focus({ preventScroll: true }); } catch (e) {} }
    }
    function onKey(e) {
      if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(false); return; }
      if (e.key === 'Tab') {   // 포커스를 팝업 안에 가둠 (처음엔 팝업 상자 자체에 포커스 → Shift+Tab 도 안쪽 마지막 버튼으로)
        var f = box.querySelectorAll('a[href],button'), first = f[0], last = f[f.length - 1], a = document.activeElement;
        if (Array.prototype.indexOf.call(f, a) < 0) { e.preventDefault(); (e.shiftKey ? last : first).focus(); }
        else if (e.shiftKey && a === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && a === last) { e.preventDefault(); first.focus(); }
      }
    }
    document.addEventListener('keydown', onKey, true);
    ov.addEventListener('click', function (e) {
      if (e.target === ov) { close(false); return; }
      var b = e.target.closest && e.target.closest('[data-act]');
      if (b) close(b.getAttribute('data-act') === 'today');
    });
    try { box.focus({ preventScroll: true }); } catch (e) { box.focus(); }
    box.scrollTop = 0;
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', show); else show();
})();
