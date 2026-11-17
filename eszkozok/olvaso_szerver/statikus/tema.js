// A megjelenés alkalmazása az első rajzolás előtt (F-BETU, 2026-11-16; előtte #134 M3, DT295). A `<html>` elemen három jelölő:
// `data-betu` (betűkészlet), `data-szin` (színséma), `data-mod` (vilagos / sotet / rendszer). A szerver a `pardes_betu`, `pardes_szin`,
// `pardes_mod` sütiből már a választottat adja; ez a kis, nem halasztott külső szkript a `<head>`-ben a sütit újra alkalmazza (ha egy
// közbenső gyorsítótár régi lapot adna), és a régi, localStorage-beli `pardes_tema` választást (light / dark / rendszer) egyszer átveszi
// a `pardes_mod` sütibe. A választót (a Megjelenés menü) az olvaso.js kezeli. Inline szkript nincs (CSP: script-src 'self').
(function () {
  'use strict';
  var ERTEK = { betu: ['mostani', 'a', 'b', 'c'], szin: ['klasszikus', 'papir', 'pala', 'olajzold', 'szepia', 'sarki', 'pasztell', 'retro', 'rozsakvarc', 'felhofeher'], mod: ['vilagos', 'sotet', 'rendszer'] };
  var h = document.documentElement;
  function suti(nev) {
    var m = document.cookie.match(new RegExp('(?:^|; )' + nev + '=([^;]*)'));
    return m ? decodeURIComponent(m[1]) : null;
  }
  if (suti('pardes_mod') === null) {
    var regi = null;
    try { regi = window.localStorage.getItem('pardes_tema'); } catch (e) { /* tiltott tároló */ }
    var atvett = { dark: 'sotet', light: 'vilagos', rendszer: 'rendszer' }[regi];
    if (atvett) { document.cookie = 'pardes_mod=' + atvett + '; Path=/; Max-Age=31536000; SameSite=Lax'; }
  }
  Object.keys(ERTEK).forEach(function (k) {
    var v = suti('pardes_' + k);
    if (v !== null && ERTEK[k].indexOf(v) >= 0) { h.setAttribute('data-' + k, v); }
  });
})();
