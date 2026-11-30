/* custom.js — Flight Deck theme for Web Logbook
   Marks the active sidebar link (data-fd-active) so custom.css can style it,
   because the app flags its active item only with generated class names. */
(function () {
  var pending = false;

  function norm(path) {
    return (path || '').replace(/\/+$/, '') || '/';
  }

  function markActive() {
    pending = false;
    var current = norm(location.pathname);
    var links = document.querySelectorAll('.MuiDrawer-root a.MuiListItemButton-root[href]');
    links.forEach(function (link) {
      var target = norm(link.getAttribute('href'));
      var active = target === current || (target !== '/' && current.indexOf(target + '/') === 0);
      link.toggleAttribute('data-fd-active', active);
    });
  }

  function queue() {
    if (!pending) { pending = true; requestAnimationFrame(markActive); }
  }

  new MutationObserver(queue).observe(document.documentElement, { childList: true, subtree: true });
  window.addEventListener('popstate', queue);
  queue();
})();
