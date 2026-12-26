/* Vectored — Google Analytics (through Google Tag Manager) behind a consent choice.

   The same file runs on vectored.dev and docs.vectored.dev; only THEME differs.

   Google Analytics sets cookies, so unlike the cookieless Cloudflare beacon in
   analytics.js it needs consent first (GDPR / ePrivacy). Nothing from Google is
   loaded until the visitor presses Accept. The choice is kept in one first-party
   cookie, vc_consent, set on .vectored.dev so one answer covers both sites, for
   180 days.

   - Do Not Track or Global Privacy Control counts as Decline: no banner, no tag,
     unless the visitor opens cookie settings and presses Accept themselves.
   - Skipped on localhost and file:// so local editing stays out of the stats.
   - Any element with data-cookie-settings reopens the banner. Withdrawing
     consent tells Google to stop and deletes the _ga cookies.
   - Consent Mode keeps ad storage, ad user data and ad personalisation denied
     even after Accept: the policy only covers analytics. If an ads tag is ever
     added in GTM, privacy.html and this banner must change first. */
(function () {
  var GTM_ID = 'GTM-P6G7HMG5';
  var COOKIE = 'vc_consent';
  var MAX_AGE = 60 * 60 * 24 * 180;
  var POLICY = 'https://docs.vectored.dev/privacy.html#website';
  var THEME = { bg: 'var(--card, #1A2740)', tx: 'var(--tx, #F8FAFC)', muted: 'var(--body, #CBD5E1)', line: 'var(--border, #2B3A54)', accent: 'var(--green, #22C55E)', onAccent: 'var(--onGreen, #052e16)', font: 'inherit' };

  var host = location.hostname;
  var isLocal = location.protocol === 'file:' || host === 'localhost' || host === '127.0.0.1' ||
                host === '[::1]' || host === '' || /\.local$/.test(host);
  var optedOut = navigator.doNotTrack === '1' || window.doNotTrack === '1' || !!navigator.globalPrivacyControl;

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }

  function read() {
    var m = document.cookie.match(/(?:^|;\s*)vc_consent=(granted|denied)/);
    return m ? m[1] : null;
  }
  function domainAttr() { return /(^|\.)vectored\.dev$/.test(host) ? '; domain=vectored.dev' : ''; }
  function save(v) {
    document.cookie = COOKIE + '=' + v + '; max-age=' + MAX_AGE + '; path=/; SameSite=Lax' +
      (location.protocol === 'https:' ? '; Secure' : '') + domainAttr();
  }
  function clearGa() {
    document.cookie.split(/;\s*/).forEach(function (c) {
      var name = c.split('=')[0];
      if (!/^_ga/.test(name) && name !== '_gid') return;
      var gone = name + '=; max-age=0; path=/';
      document.cookie = gone;
      document.cookie = gone + domainAttr();
    });
  }

  var loaded = false;
  function load() {
    if (loaded || isLocal) return;
    loaded = true;
    gtag('consent', 'default', {
      analytics_storage: 'granted',
      ad_storage: 'denied',
      ad_user_data: 'denied',
      ad_personalization: 'denied'
    });
    gtag('js', new Date());
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM_ID;
    document.head.appendChild(s);
  }

  var box = null;
  function close() { if (box) { box.remove(); box = null; } }
  function choose(v) {
    save(v);
    close();
    if (v === 'granted') load();
    else {
      if (loaded) gtag('consent', 'update', { analytics_storage: 'denied' });
      clearGa();
    }
  }
  function show() {
    if (box) return;
    box = document.createElement('div');
    box.setAttribute('role', 'region');
    box.setAttribute('aria-label', 'Cookie choice');
    box.style.cssText = 'position:fixed;z-index:2147483000;left:16px;right:16px;bottom:16px;margin:0 auto;max-width:560px;' +
      'box-sizing:border-box;padding:16px 18px;border-radius:12px;border:1px solid ' + THEME.line + ';background:' + THEME.bg +
      ';color:' + THEME.tx + ';font:14px/1.5 ' + THEME.font + ';box-shadow:0 12px 32px rgba(0,0,0,.28);' +
      'display:flex;flex-wrap:wrap;gap:12px 16px;align-items:center;justify-content:space-between';
    var btn = 'cursor:pointer;font:inherit;font-weight:600;padding:8px 16px;border-radius:8px;';
    box.innerHTML =
      '<p style="margin:0;flex:1 1 260px;color:' + THEME.muted + '">Can we use Google Analytics cookies to see which pages help? ' +
      'Nothing is used for ads. <a href="' + POLICY + '" style="color:' + THEME.tx + ';text-decoration:underline">Privacy policy</a></p>' +
      '<div style="display:flex;gap:8px;flex:0 0 auto">' +
      '<button type="button" data-v="denied" style="' + btn + 'background:transparent;color:' + THEME.tx + ';border:1px solid ' + THEME.line + '">Decline</button>' +
      '<button type="button" data-v="granted" style="' + btn + 'background:' + THEME.accent + ';color:' + THEME.onAccent + ';border:1px solid ' + THEME.accent + '">Accept</button>' +
      '</div>';
    box.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-v]');
      if (b) choose(b.getAttribute('data-v'));
    });
    document.body.appendChild(box);
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-cookie-settings]');
    if (!t) return;
    e.preventDefault();
    show();
  });

  if (isLocal) return;
  var choice = read();
  if (choice === 'granted') load();
  else if (choice !== 'denied' && !optedOut) {
    if (document.body) show();
    else document.addEventListener('DOMContentLoaded', show);
  }
})();
