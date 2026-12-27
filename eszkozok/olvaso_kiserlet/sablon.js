(function () {
"use strict";

var D = null, ST = {}, KEY = "f281-valasztas", MKEY = "f281-jegyzet";
var SEL = { ig: null, n: null, s: null };
var FIX = null, PTAB = "vers", KERT = {}, NYITOTT = {}, ELOZMENY = { szo: [], vers: [] };
var JEGY = {}, ST_TIME = "", PARHUZ = false, KW = { szur: {}, rend: "ig", ktx: 7, oszl: { karoli: 1, alak: 1, mf: 1, lxx: 1 }, parnelkul: false, db: 20, nyitva: {} };
var VALT = { elso: false, masodik: false, keresk: "", mfsz: "", konyv: "", kereses: "", mutasd: { nemkell: false, lex: false, mas: false }, sorkeres: "", azonosKi: false, popup: null, aa: { betu: 100, sorkoz: 16, csalad: "text", szel: 56, vszam: true, tordel: true, aanyit: false } };
var Q = function (s, r) { return (r || document).querySelector(s); };
var QA = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

function el(tag, attr, kids) {
  var e = document.createElement(tag), k;
  if (attr) for (k in attr) {
    if (attr[k] === null || attr[k] === undefined || attr[k] === false) continue;
    if (k === "class") e.className = attr[k];
    else if (k === "text") e.textContent = attr[k];
    else if (k === "html") e.innerHTML = attr[k];
    else if (k.slice(0, 2) === "on") e.addEventListener(k.slice(2), attr[k]);
    else e.setAttribute(k, attr[k] === true ? "" : attr[k]);
  }
  if (kids !== undefined && kids !== null) [].concat(kids).forEach(function (c) { if (c !== null && c !== undefined && c !== false) e.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
  return e;
}
function gomb(felirat, fv, attr) { var a = attr || {}; a.type = "button"; a.onclick = fv; return el("button", a, felirat); }
function toast(t) { var x = Q("#toast"); x.textContent = t; x.hidden = false; clearTimeout(toast.i); toast.i = setTimeout(function () { x.hidden = true; }, 3500); }
function tarol(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* a tárolás hiánya nem hiba */ } }
function olvas(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }

/* ---------- elemek és állapot ---------- */
var ELEMEK = [], EL = {};
function csoportNev(g) { return g === "kartyak" ? "blokk" : g === "lekerdezesek" ? "lekerdezes" : "forma"; }
function alapForma(e) { return e.kiemelt ? "panel" : "lenyilo"; }
function alapAllas() {
  ST = {};
  ELEMEK.forEach(function (e) {
    var f = e._g === "forma" ? "kapcsoló" : e.tipus === "kiserlet" ? "sor" : alapForma(e);
    ST[e.id] = { be: e.alap === "be", forma: f };
  });
}
function be(id) { return !!(ST[id] && ST[id].be); }
var PAR = {};
function van(fm) { return be(fm) || (PAR[fm] || []).some(be); }
function mentsd() { tarol(KEY, { sema: 1, ts: new Date().toISOString(), elemek: exportElemek() }); }

function exportElemek() {
  return ELEMEK.map(function (e) {
    return { id: e.id, csoport: e.csoport, be: ST[e.id].be, forma: ST[e.id].forma, alap: e.alap, vitatott: !!e.vitatott };
  });
}
function exportJson() { return JSON.stringify({ sema: 1, ts: new Date().toISOString(), adat_commit: D.meta.adat_commit, elemek: exportElemek() }, null, 1); }
function betoltValasztas(obj) {
  if (!obj || !Array.isArray(obj.elemek)) return 0;
  var n = 0;
  obj.elemek.forEach(function (x) {
    if (!x || !ST[x.id] || typeof x.be !== "boolean") return;
    ST[x.id].be = x.be;
    if (typeof x.forma === "string") ST[x.id].forma = x.forma;
    n++;
  });
  return n;
}

/* ---------- adat ---------- */
var MINDEN = false;
var VERS = {}, VSORREND = [], KONYV = {};
function vers(ig) { return VERS[ig]; }
/* a kártyán álló rövid jelentés: az elöljárós összetétel vers-szabálya megelőzi a szó rövid jelentését */
function itt(t) { return t.jp.o === "szabaly" ? t.jp.szoveg : t.gl; }
/* a kiírt szöveg élő hibái: a címke csak a hibás szövegre kerül (`latszik`), a szó más, jó szövegére nem; `h.ig` nélkül a hiba minden
   versben áll, vers nélküli helyen (szótár, lista) csak az ilyen számít. A teszt ezt a függvényt futtatja. */
function hibaSzovege(x) { return String(x || "").replace(/\s+/g, " ").trim().replace(/\.$/, ""); }
function szovegHibai(hibak, s, ig, szoveg) {
  return hibak.filter(function (h) {
    return !h.megszunt && !h.kartya && h.strong === s && (!h.ig || h.ig === ig) && hibaSzovege(h.latszik) === hibaSzovege(szoveg);
  });
}
function hibaLeiras(h) { return (h.helyes ? "helyesen: " + h.helyes + "; " : "") + h.leiras; }
function hibaCimke(l) { return l.length ? el("span", { class: "hibajel", title: l.map(hibaLeiras).join(" · "), text: "ismert hiba" }) : null; }
/* magyar jelentés kiírása: minden hely ezt hívja, hogy a hibás jelentés sehol ne álljon címke nélkül */
function jelentes(s, ig, szoveg) { var j = hibaCimke(szovegHibai(D.ismert_hibak, s, ig, szoveg)); return j ? [(szoveg || "") + " ", j] : [szoveg || ""]; }
function szoHu(s) { return (D.strongok[s] || {}).hu || ""; }
/* a kivonat táblázataiban a jelentés `data-jel="szó@vers"` jelet visel: ugyanaz a címke kerül mellé */
function jelolHiba(gyoker) {
  QA("[data-jel]", gyoker).forEach(function (x) {
    var r = x.getAttribute("data-jel").split("@"), j = hibaCimke(szovegHibai(D.ismert_hibak, r[0], r[1], x.textContent));
    if (j) x.append(" ", j);
  });
}
/* az egész írott szó (alak, kiejtés, elemszám), amelynek az elem a része */
function irottSzo(ig, t) { return VERS[ig].szavak.filter(function (x) { return x.g === t.g; })[0]; }
function elem(ig, n) { var v = VERS[ig]; return v ? v.el.filter(function (t) { return t.n === n; })[0] : null; }
function parhu(ig, t) {
  var v = VERS[ig], hu = {};
  v.hu.forEach(function (w) { hu[w.n] = w.s; });
  return v.parok.filter(function (p) { return p[1] === t.n; }).map(function (p) { return hu[p[0]]; }).join(", ") || (t.szab ? "szokás szerint nincs bekötve" : "—");
}
function szovegIg(ig) {
  if (VERS[ig]) return VERS[ig].szoveg;
  if (D.celvers && D.celvers[ig]) return D.celvers[ig];
  if (D.parhuzamos && D.parhuzamos[ig]) return D.parhuzamos[ig].karoli;
  return null;
}
var GONLY = new Map();
function csakGorog(b) {
  if (!GONLY.has(b)) { var k = Object.keys(b.adat); GONLY.set(b, k.length > 0 && k.every(function (x) { return x.charAt(0) === "G"; })); }
  return GONLY.get(b);
}
function tar(e) { return e._g === "blokk" ? D.blokk[e.id] : e._g === "lekerdezes" ? D.valasz[e.id] : null; }
function hatokor(e) { var b = tar(e); return b ? b.hatokor : e.hatokor; }
/* {html, kulcs}: a kiválasztáshoz tartozó blokk; html null = nincs adat */
function blokkAdat(e, sel) {
  var b = tar(e);
  if (!b) return { html: null, kulcs: "" };
  var h = b.hatokor, k = null, v = null;
  if (h === "vers") k = sel.ig;
  else if (h === "szo") {
    var s = sel.s;
    if (s && csakGorog(b) && s.charAt(0) === "H") { var t = sel.n !== null ? elem(sel.ig, sel.n) : null; s = t ? t.lxx_s : null; }
    if (s) { k = s + "@" + sel.ig; if (!(k in b.adat)) k = s; }
  } else k = "fejezet";
  if (k !== null && (k in b.adat)) v = b.adat[k];
  return { html: v, kulcs: k || "" };
}

function blokkCim(e) {
  var n = e.nev;
  if (/\s/.test(n) || !/[._]/.test(n)) return n;
  var b = tar(e), h = b && Object.keys(b.adat).map(function (k) { return b.adat[k]; }).filter(Boolean)[0];
  var m = h && /<h3>([\s\S]*?)(<span|<\/h3>)/.exec(h);
  return m ? m[1].replace(/<[^>]+>/g, "").trim() : n;
}
/* a kártya egészére szóló hiba (pl. hiányzó szócikk); a hibás jelentés címkéje magán a szövegen áll */
function hibaBlokk(e, sel) {
  /* héber szónál a görög szócikk az LXX-pár szócikke: a kártya saját szava számít, nem a kiválasztott */
  var s = hatokor(e) === "szo" ? blokkAdat(e, sel).kulcs.split("@")[0] || sel.s : sel.s;
  return D.ismert_hibak.filter(function (h) {
    return !h.megszunt && h.kartya === e.id && (!h.strong || h.strong === s);
  });
}
function nyelvJel(e, html) {
  var resz = e.nyelv === "vegyes" || (e.nyelv === "en" && html && html.indexOf("hu-ford") >= 0);   /* az angol kártyán magyar fordítás is áll */
  return resz ? el("span", { class: "nyelvjel", text: "részben angol eredeti" }) : e.nyelv === "en" ? el("span", { class: "nyelvjel", text: "angol eredeti" }) : null;
}
function fejlec(e, sel) {
  var h = hibaBlokk(e, sel);
  return [el("span", { text: blokkCim(e) }), e.kiemelt ? el("span", { class: "csillag", title: "megkülönböztető kártya", text: "★" }) : null, nyelvJel(e, blokkAdat(e, sel).html), hibaCimke(h),
    el("span", { class: "id", text: e.id })];
}
function tartalom(html, uresSzoveg) {
  var t = el("div", { class: "atest" + (van("FM22") ? "" : " halott") });
  if (html === null) { t.appendChild(el("p", { class: "halvany", text: uresSzoveg })); return t; }
  t.innerHTML = html;
  jelolHiba(t);
  if (be("FM29")) QA("a[data-ig]", t).slice(0, 30).forEach(function (a) {
    var sz = szovegIg(a.getAttribute("data-ig"));
    if (sz) a.parentNode.insertBefore(el("small", { class: "versszov", text: sz }), a.nextSibling);
  });
  return t;
}
/* az üres blokk felirata: a fejezethez, a vershez vagy csak ehhez a szóhoz nincs adat */
function uresFelirat(e) {
  var b = tar(e), h = hatokor(e), van_ = b && Object.keys(b.adat).some(function (k) { return b.adat[k] !== null; });
  if (!van_ || (h !== "szo" && h !== "vers")) return "nincs adat ehhez a fejezethez";
  return h === "vers" ? "nincs adat ehhez a vershez" : "nincs adat ehhez a szóhoz";
}
/* egy blokk doboza: nyitva vagy lenyíló (a tartalom csak nyitáskor kerül a DOM-ba) */
function doboz(e, sel, csukva) {
  var a = blokkAdat(e, sel);
  if (!csukva) return el("div", { class: "ablokk", "data-blokk": e.id }, [el("div", { class: "afej" }, fejlec(e, sel)), tartalom(a.html, uresFelirat(e))]);
  var kulcs = e.id + "|" + a.kulcs;
  var d = el("details", { class: "ablokk", "data-blokk": e.id }, el("summary", { class: "afej" }, fejlec(e, sel)));
  var kesz = false;
  function epit() { if (!kesz) { kesz = true; d.appendChild(tartalom(a.html, uresFelirat(e))); } }
  d.addEventListener("toggle", function () { NYITOTT[kulcs] = d.open; if (d.open) epit(); });
  if (NYITOTT[kulcs]) { d.open = true; epit(); }
  return d;
}

/* ---------- melyik fülre ---------- */
function fulHely(e) {
  var id = e.id;
  if (id === "vers.kh" || id === "vers.tsk" || id === "P11" || id === "P11b" || id === "vers.verslancok") return "kereszt";
  if (id === "vers.nave" || id === "vers.tanulmany" || id === "t.tematikus_sajat_szo") return "temak";
  if (/motivum|^lex\.|kapcsolat|^P(7|8|10|12|18|21|24|25|26)$/.test(id)) return "motivum";
  var h = hatokor(e);
  return h === "szo" ? "szo" : h === "vers" ? "vers" : "fejezet";
}
var FULNEV = { vers: "Vers", szo: "Szó", kereszt: "Kereszthiv.", temak: "Témák", motivum: "Motívum", fejezet: "Fejezet" };
function blokkLista() { return ELEMEK.filter(function (e) { return e._g !== "forma" && e.tipus !== "kiserlet"; }); }

/* ---------- versek ---------- */
var H2E = {}, E2H = {};
function indexParok() {
  D.versek.forEach(function (v) {
    var h = {}, x = {};
    v.parok.forEach(function (p) { (h[p[0]] = h[p[0]] || []).push(p[1]); (x[p[1]] = x[p[1]] || []).push(p[0]); });
    H2E[v.ig] = h; E2H[v.ig] = x;
  });
}
function szekcio(ig) { return Q('section.vb[data-ig="' + ig + '"]'); }
function kifejezes(ig, o, n) {
  var hu = {}, er = {}, i;
  if (o === "hu") hu[n] = 1; else er[n] = 1;
  for (i = 0; i < 2; i++) {
    Object.keys(hu).forEach(function (h) { (H2E[ig][h] || []).forEach(function (e) { er[e] = 1; }); });
    Object.keys(er).forEach(function (e) { (E2H[ig][e] || []).forEach(function (h) { hu[h] = 1; }); });
  }
  return { hu: Object.keys(hu), er: Object.keys(er) };
}
function kapcsJelol(ig, o, n) {
  QA(".kapcs, .kapcs-szo").forEach(function (x) { x.classList.remove("kapcs", "kapcs-szo"); });
  if (!ig) return;
  var s = szekcio(ig), k = kifejezes(ig, o, n);
  k.hu.forEach(function (h) { QA('[data-hu="' + h + '"]', s).forEach(function (x) { x.classList.add("kapcs"); }); });
  k.er.forEach(function (e) {
    QA('[data-er="' + e + '"]', s).forEach(function (x) {
      x.classList.add("kapcs");
      if (x.parentNode.classList.contains("fszo")) x.parentNode.classList.add("kapcs-szo");
    });
  });
}
function kapcsVissza() { if (FIX) kapcsJelol(FIX.ig, FIX.o, FIX.n); else kapcsJelol(null); }

function elozmeny(fajta, x, kulcs) {
  var l = ELOZMENY[fajta].filter(function (y) { return y.k !== kulcs; });
  l.unshift({ k: kulcs, x: x });
  ELOZMENY[fajta] = l.slice(0, 8);
}
function valaszt(ig, n, s, lapozz) {
  if (s !== SEL.s) { KW.szur = {}; KW.parnelkul = false; KW.db = 20; KW.nyitva = {}; }
  SEL = { ig: ig, n: n, s: s };
  VALT.azonosKi = false;
  elozmeny("vers", { ig: ig }, ig);
  if (s) elozmeny("szo", { ig: ig, n: n, s: s }, s);
  if (lapozz) { var x = szekcio(ig); if (x) x.scrollIntoView({ block: "center" }); }
  render();
}
function versValaszt(ig) {
  var v = VERS[ig], t = v.el.filter(function (x) { return !x.nyt; })[0] || v.el[0];
  valaszt(ig, t.n, t.s);
  popup("vers");
}
function elemValaszt(ig, n) {
  var t = elem(ig, n);
  if (!t) return;
  valaszt(ig, n, t.s);
  popup("szo");
  if (van("FM19")) lebego(ig, n);
}
function strongValaszt(s) {
  var tal = null, igs = [SEL.ig].concat(VSORREND);
  igs.some(function (ig) { var t = VERS[ig].el.filter(function (x) { return x.s === s || x.lxx_s === s; })[0]; if (t) tal = { ig: ig, t: t }; return !!t; });
  /* a teljes szólap csak akkor zárul be, ha van hová lépni */
  if (tal || D.strongok[s]) Q("#reteg").hidden = true;
  if (tal) { valaszt(tal.ig, tal.t.n, s.charAt(0) === "G" ? s : tal.t.s, tal.ig !== SEL.ig); return; }
  if (D.strongok[s]) { valaszt(SEL.ig, null, s); return; }
  toast("nincs adat ehhez a szóhoz: " + s);
}
function odaugrik(ig) {
  if (!VERS[ig]) return false;
  PARHUZ = false; Q("#reteg").hidden = true; versValaszt(ig); szekcio(ig).scrollIntoView({ block: "center" });
  return true;
}
function elonezet(ig, x, y, kattinthato) {
  var b = Q("#buborek"), sz = szovegIg(ig);
  b.textContent = "";
  b.className = kattinthato ? "kattinthato" : "";
  b.appendChild(el("b", { text: ig }));
  b.appendChild(el("p", { text: sz || "a szöveg nincs a kísérletben (nincs adat ehhez a fejezethez)" }));
  if (kattinthato) b.appendChild(gomb("Bezárás", function () { b.hidden = true; }));
  b.hidden = false;
  var w = b.offsetWidth, h = b.offsetHeight;
  b.style.left = Math.max(4, Math.min(x, window.innerWidth - w - 4)) + "px";
  b.style.top = Math.max(4, Math.min(y + 12, window.innerHeight - h - 4)) + "px";
}

/* lebegő szókártya (FM19) és névkártya (FM33) */
function zarFelugro() { Q("#felugro").hidden = true; VALT.popup = null; }
function lebego(ig, n) {
  var t = elem(ig, n), f = Q("#felugro");
  f.textContent = "";
  f.appendChild(gomb("Bezárás", zarFelugro, { class: "lapzar" }));
  f.lastChild.style.display = "block";
  f.appendChild(szokartya(ig, t, true));
  VALT.popup = "szo";
  blokkPopupTartalom(f, "szo");
  f.hidden = false;
}
function szokartya(ig, t, gombbal) {
  var pontHiba = szovegHibai(D.ismert_hibak, t.s, ig, t.jp.szoveg);
  var hibak = szovegHibai(D.ismert_hibak, t.s, ig, itt(t)).map(function (h) { return "a rövid jelentés " + hibaLeiras(h); })
    .concat(t.jp.o === "bdb_idezi" ? pontHiba.map(function (h) { return "a szótári pont " + hibaLeiras(h); }) : []);
  var st = D.strongok[t.s] || {}, sz = irottSzo(ig, t);
  var d = el("div", { class: "szokartya" }, [
    el("p", null, [el("span", { class: "he", lang: "he", dir: "rtl", text: t.a.replace(/\/+$/, "") }), " ", el("b", { text: t.s }), " "]),
    el("p", { class: "szokiejtes" }, sz.db > 1 ? ["Az egész szó: ", el("span", { class: "he", lang: "he", dir: "rtl", text: sz.a }), " · kiejtése: ", el("i", { text: sz.k || "nincs adat" })] : ["Kiejtése: ", el("i", { text: sz.k || "nincs adat" })]),
    el("p", null, [el("b", null, jelentes(t.s, ig, itt(t))), " ", el("span", { class: "halvany", text: t.jp.o === "szabaly" ? "ebben az összetételben; a szó magában: " + t.gl : t.jp.o === "egy_jelentes" ? "egyjelentésű szó" : "rövid jelentés" })]),
    hibak.length ? el("p", { class: "hibaleiras", text: "Ismert hiba: " + hibak.join("; ") }) : null,
    t.jp.o === "bdb_idezi" ? (t.jp.szoveg.length > 200
      ? el("details", null, [el("summary", null, ["A szótár ezt a verset idézi: " + t.jp.szoveg.slice(0, 120) + "… ", hibaCimke(pontHiba)]), el("p", { text: t.jp.szoveg })])
      : el("p", null, ["A szótár ezt a verset idézi: " + t.jp.szoveg + " ", hibaCimke(pontHiba)])) : null,
    el("p", { class: "halvany", text: t.mf + " · Károli: " + parhu(ig, t) + (st.gyak ? " · " + st.gyak + "× a Bibliában" : "") })]);
  if (gombbal) d.appendChild(el("div", { class: "gombsor" }, [gomb("Részletek a panelen", function () { PTAB = "szo"; zarFelugro(); Q("#panel").classList.add("nyitva"); renderPanel(); }),
    van("F5") || van("F16") ? gomb("Teljes szólap", function () { teljesLap(ig, t.n, t.s); }) : null]));
  return d;
}
function nevKartya(ig, n) {
  var t = elem(ig, n), st = D.strongok[t.s] || {}, f = Q("#felugro");
  f.textContent = "";
  f.appendChild(gomb("Bezárás", zarFelugro));
  VALT.popup = "nev:" + SEL.ig + ":" + SEL.n;
  f.appendChild(el("h3", null, ["◆ "].concat(jelentes(t.s, ig, st.hu || t.gl))));
  f.appendChild(el("p", null, [el("span", { class: "he", lang: "he", dir: "rtl", text: st.lemma || t.a }), " " + t.s + (st.kiejtes ? " · " + st.kiejtes : "") + (st.gyak ? " · " + st.gyak + "× a Bibliában" : "")]));
  f.hidden = false;
}

/* felugró forma: a kiválasztott blokkok */
function blokkPopupTartalom(f, fajta) {
  blokkLista().forEach(function (e) {
    if (!be(e.id) || ST[e.id].forma !== "felugro") return;
    if (e._g === "lekerdezes" && !KERT[e.id]) return;
    var h = hatokor(e);
    if (fajta === "szo" ? h !== "szo" : h === "szo") return;
    var a = blokkAdat(e, SEL);
    if (a.html !== null) f.appendChild(doboz(e, SEL, false));
    else f.appendChild(el("p", { class: "halvany", text: blokkCim(e) + ": " + uresFelirat(e) }));
  });
}
function popup(fajta) {
  var van_ = blokkLista().some(function (e) {
    if (!be(e.id) || ST[e.id].forma !== "felugro" || (e._g === "lekerdezes" && !KERT[e.id])) return false;
    return fajta === "szo" ? hatokor(e) === "szo" : hatokor(e) !== "szo";
  });
  if (!van_) { if (VALT.popup === fajta) zarFelugro(); return; }
  var f = Q("#felugro");
  f.textContent = "";
  f.appendChild(gomb("Bezárás", zarFelugro));
  VALT.popup = fajta;
  blokkPopupTartalom(f, fajta);
  f.hidden = false;
}

/* teljes szólap rétegben (F5, F16) */
function teljesLap(ig, n, s) {
  var r = Q("#reteg"), sel = { ig: ig, n: n, s: s }, st = D.strongok[s] || {};
  r.textContent = "";
  r.appendChild(gomb("Vissza a fejezethez", function () { r.hidden = true; }));
  r.appendChild(el("h2", null, ["Szólap: ", el("span", { class: s.charAt(0) === "G" ? "gor" : "he", text: st.lemma || s }), " " + s + (st.hu ? " · " : "")].concat(jelentes(s, null, st.hu))));
  var ures = [];
  blokkLista().forEach(function (e) {
    if (hatokor(e) !== "szo" || !be(e.id)) return;
    if (blokkAdat(e, sel).html === null) ures.push(blokkCim(e)); else r.appendChild(doboz(e, sel, true));
  });
  if (ures.length) r.appendChild(el("p", { class: "halvany", text: "Nincs adat (" + ures.length + "): " + ures.join(", ") }));
  r.hidden = false;
}

/* ---------- vers díszítés ---------- */
function szamol(e_id, ig, minta) {
  var b = D.blokk[e_id], h = b && b.adat[ig];
  if (!h) return 0;
  return (h.match(minta) || []).length;
}
function khSzam(ig) {
  var h = D.blokk["vers.tsk"] && D.blokk["vers.tsk"].adat[ig], m = /(\d+) kereszthivatkozás/.exec(h || "");
  return szamol("vers.kh", ig, /<li>/g) + (m ? +m[1] : 0);
}
function temaSzam(ig) { return szamol("vers.nave", ig, /<tr>/g) - szamol("vers.nave", ig, /<thead>/g); }
function refLista(ig) {
  var ki = [];
  ["vers.kh", "vers.tsk"].forEach(function (id) {
    var h = D.blokk[id] && D.blokk[id].adat[ig], re = /data-ig="([^"]+)"/g, m;
    while (h && (m = re.exec(h)) && ki.length < 5) if (ki.indexOf(m[1]) < 0) ki.push(m[1]);
  });
  return ki;
}
function fulre(ful, ig) { if (ig !== SEL.ig) { var t = VERS[ig].el[0]; SEL = { ig: ig, n: t.n, s: t.s }; } PTAB = ful; Q("#panel").classList.add("nyitva"); render(); }

function diszit(v, i) {
  var s = szekcio(v.ig), m = Q(".margo", s), alatt = Q(".valatt", s), sel = v.ig === SEL.ig;
  s.classList.toggle("kivalasztott", sel);
  s.classList.toggle("nyitva", sel);
  var j = JEGY[v.ig] || {};
  s.classList.remove("szin-sarga", "szin-zold", "szin-lila");
  if (van("F18") && j.szin) s.classList.add("szin-" + j.szin);
  m.textContent = "";
  if (van("FM16")) m.textContent = "↗" + khSzam(v.ig) + " #" + temaSzam(v.ig) + " M0";
  if (van("F19") && j.konyvjelzo) m.textContent += " 🔖";
  QA(".f8, .sorkivonat-k", s).forEach(function (x) { x.remove(); });
  QA(".folyo.hu sup", s).forEach(function (x) { x.remove(); });
  alatt.textContent = "";
  if (van("F8")) {
    var refs = refLista(v.ig);
    if (refs.length) {
      var betuk = "abcde", h = Q(".folyo.hu", s);
      refs.forEach(function (r, k) { h.appendChild(el("sup", { class: "ref", "data-ig": r, title: r, text: betuk[k] })); });
      var p = el("p", { class: "halvany" });
      refs.forEach(function (r, k) { p.appendChild(el("span", null, [betuk[k] + ") ", el("a", { "data-ig": r, class: "ref", text: r }), "  "])); });
      alatt.appendChild(p);
    }
  }
  if (van("FM15") || van("FM34")) {
    var c = el("div", { class: "gombsor chipek" });
    if (van("FM15")) {
      c.appendChild(gomb("kapcsolt szavak: " + v.parok.length, function (e) { var x = s.classList.toggle("parvil"); v.hu.forEach(function (w) { QA('[data-hu="' + w.n + '"]', s).forEach(function (y) { y.classList.toggle("talalt", x && !!H2E[v.ig][w.n]); }); }); e.stopPropagation(); }));
      c.appendChild(gomb("kereszthivatkozás: " + khSzam(v.ig), function () { fulre("kereszt", v.ig); }));
      c.appendChild(gomb("motívum: nincs adat", function () { toast("Motívum: nincs adat ehhez a fejezethez."); }));
      c.appendChild(gomb("témák: " + temaSzam(v.ig), function () { fulre("temak", v.ig); }));
    }
    if (van("FM34")) {
      var nevek = v.el.filter(function (t) { return t.nev; });
      c.appendChild(gomb("nevek: " + nevek.length, function () { if (nevek.length) nevKartya(v.ig, nevek[0].n); }));
    }
    alatt.appendChild(c);
  }
  if (van("FM17")) alatt.appendChild(el("div", { class: "gombsor" }, [
    gomb("Részletek", function () { fulre("vers", v.ig); }),
    gomb("Kereszthiv. (" + khSzam(v.ig) + ")", function () { fulre("kereszt", v.ig); }),
    gomb("Témák (" + temaSzam(v.ig) + ")", function () { fulre("temak", v.ig); })]));
  if (!sel) return;
  var sor = el("div", { class: "gombsor" });
  if (van("FM18")) sor.appendChild(gomb("Másolás forrással", function () { masol("„" + v.szoveg + "” (" + v.ig + ", Károli 1908)"); }));
  if (van("F19")) sor.appendChild(gomb(j.konyvjelzo ? "Könyvjelző törlése" : "Könyvjelző", function () { jegyzet(v.ig, "konyvjelzo", !j.konyvjelzo); }));
  if (van("F18")) ["sarga", "zold", "lila"].forEach(function (sz) {
    sor.appendChild(gomb({ sarga: "Sárga", zold: "Zöld", lila: "Lila" }[sz] + " kiemelés", function () { jegyzet(v.ig, "szin", j.szin === sz ? null : sz); }, { "aria-pressed": j.szin === sz ? "true" : "false" }));
  });
  if (sor.childNodes.length) alatt.appendChild(sor);
  if (van("F17")) {
    var ta = el("textarea", { "aria-label": "Jegyzet a vershez: " + v.ig, placeholder: "Saját jegyzet (csak ezen az eszközön)" });
    ta.value = j.jegyzet || "";
    ta.addEventListener("input", function () { (JEGY[v.ig] = JEGY[v.ig] || {}).jegyzet = ta.value; tarol(MKEY, JEGY); });
    alatt.appendChild(el("div", { class: "jegyzet" }, ta));
  }
  blokkLista().forEach(function (e) {
    if (!be(e.id) || ST[e.id].forma !== "vers") return;
    if (e._g === "lekerdezes" && !KERT[e.id]) return;
    var h = hatokor(e);
    if (h === "vers" || h === "szo") alatt.appendChild(doboz(e, SEL, false));
  });
}
function jegyzet(ig, k, v) { (JEGY[ig] = JEGY[ig] || {})[k] = v; tarol(MKEY, JEGY); render(); }
function masol(t) {
  function hiba() { var a = el("textarea"); a.value = t; document.body.appendChild(a); a.select(); var ok = false; try { ok = document.execCommand("copy"); } catch (e) { ok = false; } a.remove(); toast(ok ? "Másolva." : "A másolás nem sikerült."); }
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(function () { toast("Másolva."); }, hiba); else hiba();
}

/* „sor” forma: rövid kivonat a héber elemkártyán (csak szó-blokk) */
var KIV = new Map();
function kivonat(html, kulcs) {
  if (!KIV.has(kulcs)) {
    var d = new DOMParser().parseFromString(html, "text/html");
    QA("h3", d).forEach(function (x) { x.remove(); });
    jelolHiba(d.body);
    var t = d.body.textContent.replace(/\s+/g, " ").trim();
    KIV.set(kulcs, t.length > 90 ? t.slice(0, 90) + "…" : t);
  }
  return KIV.get(kulcs);
}
function sorFrissit() {
  QA(".vb .sorkivonat").forEach(function (x) { x.remove(); });
  var lista = blokkLista().filter(function (e) { return be(e.id) && ST[e.id].forma === "sor" && hatokor(e) === "szo" && (e._g !== "lekerdezes" || KERT[e.id]); });
  if (!lista.length) return;
  D.versek.forEach(function (v) {
    var s = szekcio(v.ig);
    if (!s.classList.contains("nyitva") && !MINDEN) return;
    QA(".ek", s).forEach(function (k) {
      var n = +k.getAttribute("data-er"), t = elem(v.ig, n), sel = { ig: v.ig, n: n, s: t.s };
      lista.forEach(function (e) {
        var a = blokkAdat(e, sel);
        if (a.html === null) { k.appendChild(el("span", { class: "sorkivonat", text: blokkCim(e).slice(0, 22) + ": nincs adat" })); return; }
        k.appendChild(el("span", { class: "sorkivonat", title: blokkCim(e) }, [el("b", { text: blokkCim(e).slice(0, 22) + ": " }), kivonat(a.html, e.id + "|" + a.kulcs)]));
      });
    });
  });
}

/* ---------- panel ---------- */
function fulek() {
  var f = [];
  if (van("FM20")) ["vers", "szo", "kereszt", "temak", "motivum", "fejezet"].forEach(function (k) { f.push([k, FULNEV[k]]); });
  else f.push(["minden", "Minden"]);
  f.push(["kerdes", "Kérdések"]);
  if (van("FM32")) f.push(["elemzes", "Elemzés"]);
  if (van("FM36") || van("F14")) f.push(["kwic", "Konkordancia"]);
  f.push(["formak", "Formák"]);
  blokkLista().forEach(function (e) {
    if (be(e.id) && ST[e.id].forma === "ful" && (e._g !== "lekerdezes" || KERT[e.id])) f.push(["e:" + e.id, blokkCim(e)]);
  });
  return f;
}
function renderPanel() {
  var fej = Q("#panel-fej"), fs = Q("#panel-fulek"), test = Q("#panel-test"), t = SEL.n !== null ? elem(SEL.ig, SEL.n) : null;
  var panel = Q("#panel"), gorg = panel.scrollTop;
  fej.textContent = ""; fs.textContent = ""; test.textContent = "";
  var st = D.strongok[SEL.s] || {};
  /* a fejlécben a kiválasztott szó alakja áll: héber elemnél az elem, görög szónál a vers görög alakja vagy a szótári alak */
  if (SEL.s) {
    var sajat = t && t.s === SEL.s, gor = SEL.s.charAt(0) === "G";
    var alak = sajat ? t.a.replace(/\/+$/, "") : (gor && t && t.lxx_s === SEL.s && t.lxx) || st.lemma || "";
    fej.appendChild(el("div", { class: "panel-szo" }, [el("b", { text: SEL.ig }), " · ", el("span", { class: gor ? "gor" : "he", lang: gor ? "grc" : "he", text: alak }), " " + SEL.s + " "].concat(jelentes(SEL.s, sajat ? SEL.ig : null, sajat ? itt(t) : st.hu))));
  } else fej.appendChild(el("div", null, el("b", { text: SEL.ig })));
  if (van("FM23") && (ELOZMENY.szo.length || ELOZMENY.vers.length)) {
    var lg = el("div", { class: "gombsor" }, el("span", { class: "halvany", text: "Legutóbb:" }));
    ELOZMENY.szo.slice(0, 5).forEach(function (y) { lg.appendChild(gomb([y.x.s + " "].concat(jelentes(y.x.s, null, szoHu(y.x.s))), function () { valaszt(y.x.ig, y.x.n, y.x.s, true); })); });
    ELOZMENY.vers.slice(0, 4).forEach(function (y) { lg.appendChild(gomb(y.x.ig, function () { odaugrik(y.x.ig); })); });
    fej.appendChild(lg);
  }
  var f = fulek();
  if (!f.some(function (x) { return x[0] === PTAB; })) PTAB = f[0][0];
  f.forEach(function (x) {
    fs.appendChild(gomb(x[1], function () { PTAB = x[0]; renderPanel(); }, { role: "tab", "aria-selected": PTAB === x[0] ? "true" : "false" }));
  });
  if (PTAB === "formak") formaFul(test);
  else if (PTAB === "kerdes") kerdesFul(test);
  else if (PTAB === "elemzes") elemzesFul(test);
  else if (PTAB === "kwic") kwicFul(test);
  else if (PTAB.slice(0, 2) === "e:") test.appendChild(doboz(EL[PTAB.slice(2)], SEL, false));
  else blokkFul(test, PTAB);
  panel.scrollTop = gorg;
}
function blokkFul(test, ful) {
  var ures = [], lista = blokkLista().filter(function (e) {
    var f = ST[e.id].forma;
    return be(e.id) && e._g === "blokk" && (f === "panel" || f === "lenyilo") && (ful === "minden" || fulHely(e) === ful);
  });
  lista.sort(function (a, b) { return (ST[a.id].forma === "panel" ? 0 : 1) - (ST[b.id].forma === "panel" ? 0 : 1); });
  var dobozok = [];
  lista.forEach(function (e) {
    if (blokkAdat(e, SEL).html === null) ures.push(e); else dobozok.push([e, doboz(e, SEL, ST[e.id].forma === "lenyilo")]);
  });
  if ((ful === "szo" || ful === "minden") && (van("F5") || van("F16")) && SEL.s) test.appendChild(gomb("Teljes szólap", function () { teljesLap(SEL.ig, SEL.n, SEL.s); }));
  if (van("FM21") && dobozok.length) {
    var sel = el("select", { "aria-label": "Ugrás blokkhoz" }, el("option", { value: "", text: "Ugrás blokkhoz…" }));
    dobozok.forEach(function (d, i) { sel.appendChild(el("option", { value: i, text: blokkCim(d[0]) })); });
    sel.addEventListener("change", function () { if (sel.value !== "") { var d = dobozok[+sel.value][1]; if (d.tagName === "DETAILS") d.open = true; d.scrollIntoView({ block: "start" }); } });
    test.appendChild(el("div", { class: "gombsor" }, [sel,
      gomb("Mind nyit", function () { QA("details.ablokk", test).forEach(function (d) { d.open = true; }); QA("div.ablokk > .atest", test).forEach(function (x) { x.hidden = false; }); }),
      gomb("Mind csuk", function () { QA("details.ablokk", test).forEach(function (d) { d.open = false; }); QA("div.ablokk > .atest", test).forEach(function (x) { x.hidden = true; }); })]));
    dobozok.forEach(function (d) {
      if (d[1].tagName === "DIV") { var h = d[1].firstChild; h.style.cursor = "pointer"; h.addEventListener("click", function () { d[1].lastChild.hidden = !d[1].lastChild.hidden; }); }
    });
  }
  dobozok.forEach(function (d) { test.appendChild(d[1]); });
  if (ful === "vers" || ful === "minden") { var v = VERS[SEL.ig]; test.appendChild(el("p", { class: "halvany", text: v.ig + ": " + v.szoveg })); }
  if (ful === "temak" || ful === "motivum") test.appendChild(el("p", { class: "halvany", text: ful === "motivum" ? "A Jónás 1-ben nincs motívumhely; a motívumadat blokkjai „nincs adat”-ot adnak." : "A témák a „Témák (Nave)” blokkban állnak, ha be van kapcsolva." }));
  if (be("FM14")) forrasDoboz(test, dobozok.length);
  if (ures.length) {
    var d = el("details", { class: "nincs-lista" }, el("summary", { text: "Nincs adat (" + ures.length + ")" }));
    var ul = el("ul");
    ures.forEach(function (e) { ul.appendChild(el("li", null, [blokkCim(e), " ", el("span", { class: "vit-id", text: e.id }), ": " + uresFelirat(e) + " ", hibaCimke(hibaBlokk(e, SEL))])); });
    d.appendChild(ul); test.appendChild(d);
  }
  if (!lista.length) test.appendChild(el("p", { class: "halvany", text: "Ezen a fülön nincs bekapcsolt blokk. Bal oldalt kapcsolhatsz be blokkot." }));
}
function forrasDoboz(test, db) {
  var lista = [];
  blokkLista().forEach(function (e) {
    if (!be(e.id) || e._g !== "blokk") return;
    var h = blokkAdat(e, SEL).html, re = /<p class="forras[^"]*">([\s\S]*?)<\/p>/g, m;
    while (h && (m = re.exec(h))) { var t = m[1].replace(/<[^>]+>/g, "").trim(); if (t && lista.indexOf(t) < 0) lista.push(t); }
  });
  test.appendChild(el("div", { class: "kalauz" }, el("div", null, [el("h3", { text: "Források és számláló" }), el("p", { text: db + " blokk adattal ezen a fülön." }),
    el("ul", null, lista.map(function (t) { return el("li", { text: t }); })), el("p", { class: "halvany", text: "Útmutató: a blokkok alján a forrás áll; a lenyíló blokk nyitáskor töltődik be." })])));
}
function kerdesFul(test) {
  var lista = ELEMEK.filter(function (e) { return e._g === "lekerdezes" && be(e.id); });
  if (!lista.length) { test.appendChild(el("p", { class: "halvany", text: "Nincs bekapcsolt lekérdezés." })); return; }
  lista.forEach(function (e) {
    var f = ST[e.id].forma;
    test.appendChild(gomb(e.leiras + " (" + e.nev + ")", function () {
      KERT[e.id] = !KERT[e.id];
      if (KERT[e.id] && f === "ful") PTAB = "e:" + e.id;
      render();
      if (KERT[e.id] && f === "felugro") popup(hatokor(e) === "szo" ? "szo" : "vers");
    }, { class: "kerdes-gomb", "aria-pressed": KERT[e.id] ? "true" : "false" }));
    if (KERT[e.id] && (f === "panel" || f === "lenyilo")) test.appendChild(doboz(e, SEL, f === "lenyilo"));
    if (KERT[e.id] && (f === "vers" || f === "sor" || f === "felugro")) test.appendChild(el("p", { class: "halvany", text: "A válasz a választott helyen nyílt: " + { vers: "a vers alatt", sor: "a héber szókártyán", felugro: "felugró kártyán" }[f] + "." }));
  });
}
function elemzesFul(test) {
  var v = VERS[SEL.ig];
  var t = el("table", { class: "elemzes" }, el("tr", null, ["Írott szó és kiejtése", "Eleme", "Strong", "Jelentés", "Nyelvtan", "LXX", "Károli"].map(function (x) { return el("th", { text: x }); })));
  var elozo = null;
  v.el.forEach(function (x) {
    var sz = irottSzo(v.ig, x), uj = x.g !== elozo;
    elozo = x.g;
    t.appendChild(el("tr", null, [el("td", null, uj ? [el("span", { class: "he", lang: "he", dir: "rtl", text: sz.a }), " " + (sz.k || "—")] : ""), el("td", { class: "he", lang: "he", dir: "rtl", text: x.a.replace(/\/+$/, "") }), el("td", null, el("a", { class: "ref", "data-strong": x.s, text: x.s })),
      el("td", null, jelentes(x.s, v.ig, itt(x))), el("td", { text: x.mf }), el("td", { lang: "grc", text: x.lxx || "" }), el("td", { text: parhu(v.ig, x) })]));
  });
  test.appendChild(el("p", { text: v.ig + ": szavankénti táblázat" }));
  test.appendChild(el("div", { class: "szeles" }, t));
}

/* KWIC (FM36–FM42, F6, F14) */
function kwicSorok() {
  var k = D.kwic[SEL.s];
  return k ? k.sorok.map(function (r) {
    var kk = r.ig.split(" ")[0], ko = KONYV[kk] || {};
    return { ig: r.ig, konyv: kk, testamentum: ko.ut ? "Újszövetség" : "Ószövetség", mufaj: ko.mufaj || "", karoli: r.karoli || "", alak: r.alak || "", mf: r.mf || "", lxx: r.lxx || "", szoveg: szovegIg(r.ig) || "", h: r.h || [] };
  }) : [];
}
var TENGELY = [["konyv", "Könyv"], ["testamentum", "Testamentum"], ["mufaj", "Műfaj"], ["karoli", "Károli-szó"], ["alak", "Alak"], ["mf", "Nyelvtan"], ["lxx", "LXX"], ["par", "Pár"]];
function parErtek(r) { return r.karoli ? "van Károli-pár" : "pár nélkül"; }
function ertek(r, k) { return k === "par" ? parErtek(r) : r[k]; }
function kornyezet(r) {
  /* a kiemelt rész a pár helye a versben (`h`, a párosítás szószáma szerint), nem hasonló betűsor */
  var szavak = [], re = /\S+/g, m, i = -1;
  while ((m = re.exec(r.szoveg))) szavak.push([m.index, m.index + m[0].length]);
  if (!szavak.length) return el("span");
  if (r.h.length) szavak.some(function (w, j) { if (r.h[0][0] >= w[0] && r.h[0][0] < w[1]) { i = j; return true; } return false; });
  var a = i < 0 ? 0 : Math.max(0, i - KW.ktx), b = Math.min(szavak.length, i < 0 ? KW.ktx * 2 + 1 : i + KW.ktx + 1);
  var hely = szavak[a][0], veg = szavak[b - 1][1], ki = [a ? "… " : ""];
  r.h.forEach(function (x) {
    if (x[0] < hely || x[1] > veg) return;
    ki.push(r.szoveg.slice(hely, x[0]), el("mark", { text: r.szoveg.slice(x[0], x[1]) }));
    hely = x[1];
  });
  ki.push(r.szoveg.slice(hely, veg) + (b < szavak.length ? " …" : ""));
  return el("span", null, ki);
}
function kwicFul(test) {
  var k = D.kwic[SEL.s];
  if (!k) { test.appendChild(el("p", { class: "halvany", text: "Ehhez a szóhoz nincs előfordulás-lista: nincs adat ehhez a fejezethez." })); return; }
  var mind = kwicSorok(), szur = KW.szur, sorok = mind.filter(function (r) {
    if (van("FM40") && KW.parnelkul && r.karoli) return false;
    return Object.keys(szur).every(function (t) { return !szur[t] || ertek(r, t) === szur[t]; });
  });
  test.appendChild(el("p", null, [SEL.s + " "].concat(jelentes(SEL.s, null, szoHu(SEL.s)), mind.length ? " · " + sorok.length + " / " + mind.length + " sor" : "")));
  if (!mind.length) { test.appendChild(el("p", { class: "halvany", text: "Ennek a Strong-számnak nincs külön előfordulás-listája: ragozott alak száma, a szó a szótári alakjának számánál van számolva." })); return; }
  if (k.reszek) test.appendChild(el("p", { class: "halvany", text: "Előfordulás: " + k.reszek.map(function (r) { return r.nev + " " + r.ossz + (r.ossz > r.db ? " (itt az első " + r.db + ")" : ""); }).join(", ") }));
  else if (k.ossz > mind.length) test.appendChild(el("p", { class: "halvany", text: "csak az első " + mind.length + " az összesből (" + k.ossz + ")" }));
  if (van("FM36")) {
    var sz = el("div", { class: "kw-szuro" });
    TENGELY.forEach(function (t) {
      var szamlalo = {};
      mind.forEach(function (r) { var x = ertek(r, t[0]); if (x) szamlalo[x] = (szamlalo[x] || 0) + 1; });
      var s = el("select", { "aria-label": "Szűrés: " + t[1] }, el("option", { value: "", text: t[1] + ": mind" }));
      Object.keys(szamlalo).sort().forEach(function (x) { s.appendChild(el("option", { value: x, text: x + " (" + szamlalo[x] + ")" })); });
      s.value = szur[t[0]] || "";
      s.addEventListener("change", function () { szur[t[0]] = s.value; KW.db = 20; renderPanel(); });
      sz.appendChild(s);
    });
    test.appendChild(sz);
  }
  if (van("FM37")) {
    var c = el("div", { class: "gombsor" });
    TENGELY.forEach(function (t) { if (szur[t[0]]) c.appendChild(gomb(t[1] + ": " + szur[t[0]] + " ×", function () { szur[t[0]] = ""; renderPanel(); })); });
    c.appendChild(gomb("Minden szűrő törlése", function () { KW.szur = {}; KW.parnelkul = false; renderPanel(); }));
    test.appendChild(c);
  }
  if (van("FM38")) {
    var r = el("select", { "aria-label": "Rendezés" });
    [["ig", "Kánoni sorrend"], ["konyv", "Könyv szerint"], ["karoli", "Károli-szó szerint"], ["alak", "Alak szerint"], ["mf", "Nyelvtan szerint"], ["lxx", "LXX szerint"]].forEach(function (x) { r.appendChild(el("option", { value: x[0], text: "Rendezés: " + x[1] })); });
    r.value = KW.rend;
    r.addEventListener("change", function () { KW.rend = r.value; renderPanel(); });
    test.appendChild(r);
  }
  if (van("FM38") && KW.rend !== "ig") sorok.sort(function (a, b) { return String(a[KW.rend]).localeCompare(String(b[KW.rend]), "hu"); });
  if (van("FM39")) {
    var g = el("div", { class: "gombsor" }, el("span", { class: "halvany", text: "Környezet:" }));
    [4, 7, 12].forEach(function (n) { g.appendChild(gomb(n + " szó", function () { KW.ktx = n; renderPanel(); }, { "aria-pressed": KW.ktx === n ? "true" : "false" })); });
    test.appendChild(g);
  }
  if (van("FM40")) {
    var o = el("div", { class: "gombsor" });
    [["karoli", "Károli-szó"], ["alak", "Alak"], ["mf", "Nyelvtan"], ["lxx", "LXX"]].forEach(function (x) {
      o.appendChild(gomb(x[1], function () { KW.oszl[x[0]] = !KW.oszl[x[0]]; renderPanel(); }, { "aria-pressed": KW.oszl[x[0]] ? "true" : "false" }));
    });
    o.appendChild(gomb("Pár nélküli versek", function () { KW.parnelkul = !KW.parnelkul; renderPanel(); }, { "aria-pressed": KW.parnelkul ? "true" : "false" }));
    test.appendChild(o);
  }
  if (van("F14")) grafikon(test, mind, k);
  var lathato = van("FM42") ? sorok.slice(0, KW.db) : sorok;
  lathato.forEach(function (r) {
    var d = el("div", { class: "kw-sor" }, [el("a", { class: "ref", "data-ig": r.ig, text: r.ig }), " "]);
    ["karoli", "alak", "mf", "lxx"].forEach(function (x) {
      if (KW.oszl[x] && r[x]) d.appendChild(el("span", { class: x !== "alak" ? "halvany" : SEL.s.charAt(0) === "G" ? "gor" : "he", lang: x !== "alak" ? null : SEL.s.charAt(0) === "G" ? "grc" : "he", text: " " + r[x] + " " }));
    });
    d.appendChild(el("div", null, kornyezet(r)));
    if (van("FM41")) {
      d.appendChild(gomb(KW.nyitva[r.ig] ? "Vers bezárása" : "Teljes vers", function () { KW.nyitva[r.ig] = !KW.nyitva[r.ig]; renderPanel(); }));
      if (KW.nyitva[r.ig]) d.appendChild(el("p", { text: r.szoveg }));
    }
    test.appendChild(d);
  });
  if (van("FM42") && sorok.length > KW.db) test.appendChild(gomb("Továbbiak (" + (sorok.length - KW.db) + ")", function () { KW.db += 20; renderPanel(); }));
}
function grafikon(test, sorok, k) {
  var sz = {}, max = 1;
  sorok.forEach(function (r) { sz[r.konyv] = (sz[r.konyv] || 0) + 1; });
  Object.keys(sz).forEach(function (x) { max = Math.max(max, sz[x]); });
  var g = el("div", { class: "graf" }, el("p", { class: "halvany", text: "Könyvenkénti eloszlás" + (k.ossz > sorok.length ? " (csak az első " + sorok.length + " előfordulásból)" : "") }));
  Object.keys(sz).forEach(function (x) { var i = el("i"); i.style.width = Math.round(150 * sz[x] / max) + "px"; g.appendChild(el("div", null, [el("span", { text: x }), i, String(sz[x])])); });
  test.appendChild(g);
}

/* ---------- formák listája ---------- */
var NINCS = {
  FM6: "nincs adat ehhez a fejezethez: a motívum-javaslathoz motívumhely kellene",
  FM10b: "a munkaasztal külön elrendezés, a kísérlet nem építi meg",
  FM12: "a hozzáférési szint szerverhez kötött, a kísérlet szerver nélkül fut",
  FM43: "nincs adat ehhez a fejezethez: nincs motívumhely", FM44: "nincs adat ehhez a fejezethez: nincs motívumhely",
  FM45: "nincs adat ehhez a fejezethez: nincs motívumhely", FM46: "nincs adat ehhez a fejezethez: nincs motívumhely",
  FM47: "nincs adat ehhez a fejezethez: nincs motívumhely",
  F13: "szerkezeti kereséshez szerver és külön index kell",
  F20: "eszközök közti szinkronhoz szerver és fiók kell"
};
function formaFul(test) {
  var lista = ELEMEK.filter(function (e) { return e._g === "forma" && be(e.id); });
  if (!lista.length) { test.appendChild(el("p", { class: "halvany", text: "Nincs bekapcsolt forma." })); return; }
  test.appendChild(el("p", { text: "Bekapcsolt formák: " + lista.length }));
  var ul = el("ul");
  lista.forEach(function (e) {
    var p = e.megfelel;
    ul.appendChild(el("li", null, [e.nev, " ", el("span", { class: "vit-id", text: e.id }), ": ",
      NINCS[e.id] ? NINCS[e.id] : "működik" + (p ? " (ugyanaz a funkció, mint: " + p + (be(p) ? ", az is be van kapcsolva" : "") + ")" : "")]));
  });
  test.appendChild(ul);
  var meg = D.ismert_hibak.filter(function (h) { return h.megszunt; });
  if (meg.length) test.appendChild(el("p", { class: "halvany", text: "Azóta javítva: " + meg.map(function (h) { return (h.kartya || h.strong) + ": " + h.leiras; }).join("; ") }));
  var elo = D.ismert_hibak.filter(function (h) { return !h.megszunt; });
  if (elo.length) test.appendChild(el("p", { class: "halvany", text: "Ismert hibák: " + elo.map(function (h) {
    return (h.strong || h.kartya) + (h.ig ? " " + h.ig : "") + ": " + (h.latszik ? "„" + (h.latszik.length > 40 ? h.latszik.slice(0, 40) + "…" : h.latszik) + "”, " : "") + hibaLeiras(h);
  }).join("; ") }));
}

/* ---------- eszközsor ---------- */
function ujKonyv() { toast("A kísérletben csak a Jónás 1 van."); }
function eszkozsor() {
  var s = Q("#eszkozsor"), volt = document.activeElement && document.activeElement.id;
  var fokusz = volt === "gyors" || volt === "kereso" || volt === "mfsz" ? volt : null;
  s.textContent = "";
  if (van("FM11")) {
    var tm = el("select", { "aria-label": "Téma", onchange: function () { VALT.tema = tm.value; alkalmazTema(); } }, [["", "Rendszer szerinti téma"], ["light", "Világos téma"], ["dark", "Sötét téma"]].map(function (x) { return el("option", { value: x[0], text: x[1] }); }));
    tm.value = VALT.tema || "";
    s.appendChild(tm);
  }
  if (van("FM9")) { s.appendChild(gomb("‹ Előző fejezet", ujKonyv)); s.appendChild(gomb("Következő fejezet ›", ujKonyv)); }
  if (van("FM25")) {
    s.appendChild(gomb("Aa", function () { VALT.aa.anyit = !VALT.aa.anyit; eszkozsor(); }, { "aria-expanded": VALT.aa.anyit ? "true" : "false", title: "Betű és tördelés" }));
    if (VALT.aa.anyit) {
      var a = VALT.aa, box = el("div", { class: "aa gombsor" });
      var csusz = function (cim, k, min, max) {
        var i = el("input", { type: "range", min: min, max: max, "aria-label": cim });
        i.value = a[k];
        i.addEventListener("input", function () { a[k] = +i.value; alkalmazAa(); });
        box.appendChild(el("label", null, [cim, i]));
      };
      csusz("Betűméret", "betu", 80, 160); csusz("Sorköz", "sorkoz", 12, 24); csusz("Sorszélesség", "szel", 34, 80);
      var cs = el("select", { "aria-label": "Betűcsalád", onchange: function () { a.csalad = cs.value; alkalmazAa(); } }, [el("option", { value: "text", text: "Talpas" }), el("option", { value: "ui", text: "Talp nélküli" })]);
      cs.value = a.csalad; box.appendChild(cs);
      box.appendChild(gomb("Versszám", function () { a.vszam = !a.vszam; alkalmazAa(); eszkozsor(); }, { "aria-pressed": a.vszam ? "true" : "false" }));
      box.appendChild(gomb("Folyamatos tördelés", function () { a.tordel = !a.tordel; alkalmazAa(); eszkozsor(); }, { "aria-pressed": a.tordel ? "false" : "true" }));
      s.appendChild(box);
    }
  }
  if (van("FM10a") || van("FM30")) s.appendChild(gomb("Minden vers kibontva", function () { MINDEN = !MINDEN; render(); }, { "aria-pressed": MINDEN ? "true" : "false" }));
  if (van("FM35") || van("F3")) s.appendChild(gomb("Párhuzamos nézet", function () { PARHUZ = !PARHUZ; render(); }, { "aria-pressed": PARHUZ ? "true" : "false" }));
  if (van("F21")) s.appendChild(gomb("Jegyzetek exportja", function () {
    letolt("jegyzetek.json", JSON.stringify(JEGY, null, 1));
  }));
  if ([3, 4, 5, 6, 7, 8].some(function (n) { return van("FM" + n); })) {
    var g = el("input", { type: "search", id: "gyors", placeholder: "Gyorsugró: igehely, Strong, szó…", "aria-label": "Gyorsugró mező" });
    g.value = VALT.keresk;
    g.addEventListener("input", function () { VALT.keresk = g.value; talalatok("gyors-ki", gyorsTalalat(g.value)); });
    s.appendChild(g);
    var ki = el("div", { id: "gyors-ki", class: "gombsor" }); s.appendChild(ki);
    talalatok("gyors-ki", gyorsTalalat(VALT.keresk), ki);
  }
  if (van("F10")) {
    var k = el("input", { type: "search", id: "kereso", placeholder: "Szöveges keresés", "aria-label": "Szöveges keresés" });
    k.value = VALT.kereses;
    k.addEventListener("input", function () { VALT.kereses = k.value; talalatok("keres-ki", szovegTalalat(k.value)); });
    s.appendChild(k);
    if (van("F11")) s.appendChild(konyvSzuro());
    var kk = el("div", { id: "keres-ki", class: "gombsor" }); s.appendChild(kk);
    talalatok("keres-ki", szovegTalalat(VALT.kereses), kk);
  } else if (van("F11")) s.appendChild(el("span", { class: "halvany" }, ["Könyvszűrő (a szöveges kereséshez): ", konyvSzuro()]));
  if (van("F12")) {
    var m = el("input", { type: "search", id: "mfsz", placeholder: "Nyelvtani szűrés (pl. ige, főnév)", "aria-label": "Nyelvtani szűrés" });
    m.value = VALT.mfsz;
    m.addEventListener("input", function () { VALT.mfsz = m.value; talalatok("mf-ki", mfTalalat(m.value)); mfJelol(); });
    s.appendChild(m);
    var mk = el("div", { id: "mf-ki", class: "gombsor" }); s.appendChild(mk);
    talalatok("mf-ki", mfTalalat(VALT.mfsz), mk);
  }
  if (van("F1")) s.appendChild(el("span", { class: "halvany", text: "Interlineáris sor: bekapcsolva" }));
  if (van("FM24")) s.appendChild(el("span", { class: "halvany", text: "Billentyűk: j/k vers, [ ] fejezet, / keresés, g ugrás" }));
  if (fokusz) { var f = Q("#" + fokusz); if (f) { f.focus(); f.setSelectionRange(f.value.length, f.value.length); } }
}
function konyvSzuro() {
  var s = el("select", { "aria-label": "Könyvszűrő", onchange: function () { VALT.konyv = s.value; eszkozsor(); } }, [el("option", { value: "", text: "Minden könyv" }), el("option", { value: "osz", text: "Ószövetség" }), el("option", { value: "usz", text: "Újszövetség" })]);
  D.konyvek.forEach(function (k) { s.appendChild(el("option", { value: k.kk, text: k.nev })); });
  s.value = VALT.konyv;
  return s;
}
function talalatok(id, lista, cel) {
  var k = cel || Q("#" + id);
  if (!k) return;
  k.textContent = "";
  lista.forEach(function (x) { k.appendChild(x); });
}
function talalat(felirat, fv) { return gomb(felirat, fv); }
function minden_versek() {
  var ki = VSORREND.map(function (ig) { return [ig, VERS[ig].szoveg]; });
  Object.keys(D.celvers).forEach(function (ig) { if (!VERS[ig]) ki.push([ig, D.celvers[ig]]); });
  return ki;
}
function keresSzoveg(q, lista, cimke) {
  var ql = q.toLowerCase(), ki = [el("span", { class: "halvany", text: cimke })];
  lista.filter(function (x) { return x[1].toLowerCase().indexOf(ql) >= 0; }).slice(0, 8).forEach(function (x) {
    ki.push(talalat(x[0] + " " + x[1].slice(0, 40) + "…", function (ev) { if (!odaugrik(x[0])) elonezet(x[0], ev.clientX, ev.clientY, true); }));
  });
  return ki;
}
function gyorsTalalat(q) {
  q = q.trim();
  if (!q) return [];
  var ki = [], m;
  if (van("FM3")) {
    m = /^(?:j[oó]n(?:[áa]s)?\s*)?(?:1\s*[:.,]\s*)?(\d{1,2})$/i.exec(q);
    if (m && VERS["Jón 1:" + +m[1]]) ki.push(talalat("Igehely: Jón 1:" + +m[1], function () { odaugrik("Jón 1:" + +m[1]); }));
    else if ((m = /^(\d?\s*[^\d\s:.,]+)\s*(\d+)\s*[:.,]\s*(\d+)$/.exec(q))) {
      var kk = m[1].replace(/\s+/g, "").toLowerCase(), kny = D.konyvek.filter(function (x) { return x.kk.toLowerCase() === kk; })[0], ig = kny && kny.kk + " " + m[2] + ":" + m[3];
      if (ig && szovegIg(ig)) ki.push(talalat("Igehely: " + ig, function (ev) { elonezet(ig, ev.clientX, ev.clientY, true); }));
      else if (kny) ki.push(el("span", { class: "halvany", text: ig + ": a vers szövege nincs a kísérletben" }));
    }
  }
  if (van("FM4") && /^[hg]\d{1,4}$/i.test(q)) {
    var s = q.charAt(0).toUpperCase() + ("0000" + q.slice(1)).slice(-4);
    ki.push(D.strongok[s] ? talalat(["Szó: " + s + " "].concat(jelentes(s, null, szoHu(s))), function () { strongValaszt(s); }) : el("span", { class: "halvany", text: s + ": nincs adat ehhez a fejezethez" }));
  }
  if (van("FM5") && q.length > 1) {
    Object.keys(D.strongok).filter(function (s) { return szoHu(s).toLowerCase().indexOf(q.toLowerCase()) >= 0; }).slice(0, 6).forEach(function (s) {
      ki.push(talalat(["Jelentés: "].concat(jelentes(s, null, szoHu(s)), " (" + s + ")"), function () { strongValaszt(s); }));
    });
  }
  if (van("FM6")) ki.push(el("span", { class: "halvany", text: "Motívum: nincs adat ehhez a fejezethez" }));
  if (van("FM7") && q.length > 1) ki = ki.concat(keresSzoveg(q, VSORREND.map(function (ig) { return [ig, VERS[ig].szoveg]; }), "Ebben a fejezetben:"));
  if (van("FM8") && q.length > 1) ki = ki.concat(keresSzoveg(q, minden_versek(), "A teljes Károli helyett a kísérletben elérhető versek:"));
  if (!ki.length) ki.push(el("span", { class: "halvany", text: "Nincs találat." }));
  return ki;
}
function szovegTalalat(q) {
  q = q.trim();
  if (q.length < 2) return [];
  var l = minden_versek();
  if (van("F11") && VALT.konyv) l = l.filter(function (x) {
    var kk = x[0].split(" ")[0], ut = (KONYV[kk] || {}).ut;
    return VALT.konyv === "osz" ? !ut : VALT.konyv === "usz" ? ut : kk === VALT.konyv;
  });
  return keresSzoveg(q, l, "Találatok a kísérletben elérhető versek közt:");
}
function mfTalalat(q) {
  q = q.trim().toLowerCase();
  if (q.length < 2) return [];
  var ki = [], n = 0;
  VSORREND.forEach(function (ig) {
    VERS[ig].el.forEach(function (t) {
      if (t.mf.toLowerCase().indexOf(q) < 0) return;
      n++;
      if (ki.length < 12) ki.push(talalat(ig.replace("Jón ", "") + " " + t.a.replace(/\/+$/, "") + " " + t.mf, function () { valaszt(ig, t.n, t.s, true); }));
    });
  });
  ki.unshift(el("span", { class: "halvany", text: n + " elem a fejezetben" }));
  return ki;
}
function mfJelol() {
  QA(".vb .talalt.mfj").forEach(function (x) { x.classList.remove("talalt", "mfj"); });
  var q = VALT.mfsz.trim().toLowerCase();
  if (!van("F12") || q.length < 2) return;
  VSORREND.forEach(function (ig) {
    var s = szekcio(ig);
    VERS[ig].el.forEach(function (t) { if (t.mf.toLowerCase().indexOf(q) >= 0) QA('[data-er="' + t.n + '"]', s).forEach(function (x) { x.classList.add("talalt", "mfj"); }); });
  });
}
function alkalmazTema() {
  var t = van("FM11") ? VALT.tema : "";
  if (t) document.documentElement.setAttribute("data-tema", t); else document.documentElement.removeAttribute("data-tema");
}
function alkalmazAa() {
  var r = document.documentElement.style, a = VALT.aa;
  if (!van("FM25")) { ["--betu", "--sorkoz", "--szelesseg", "--olvaso-betu"].forEach(function (p) { r.removeProperty(p); }); document.body.classList.remove("nincs-versszam", "folyamatos"); return; }
  r.setProperty("--betu", a.betu / 100); r.setProperty("--sorkoz", a.sorkoz / 10); r.setProperty("--szelesseg", a.szel + "rem");
  r.setProperty("--olvaso-betu", "var(--font-" + a.csalad + ")");
  document.body.classList.toggle("nincs-versszam", !a.vszam);
  document.body.classList.toggle("folyamatos", !a.tordel);
}

/* ---------- morzsa, kalauz, fejezet-blokkok, párhuzamos ---------- */
function morzsa() {
  var m = Q("#morzsa");
  m.textContent = "";
  if (van("FM1")) {
    var k = el("select", { "aria-label": "Könyv", onchange: function () { if (k.value !== "Jón") { ujKonyv(); k.value = "Jón"; } } }, D.konyvek.map(function (x) { return el("option", { value: x.kk, text: x.nev }); }));
    k.value = "Jón";
    var f = el("select", { "aria-label": "Fejezet", onchange: function () { if (f.value !== "1") { ujKonyv(); f.value = "1"; } } });
    var j = KONYV["Jón"] || { fejezetek: 4 };
    for (var i = 1; i <= j.fejezetek; i++) f.appendChild(el("option", { value: i, text: i + ". fejezet" }));
    m.appendChild(el("span", { text: "Biblia › Jónás › 1. fejezet" })); m.appendChild(k); m.appendChild(f);
  }
  if (van("FM2")) {
    var s = el("div", { class: "kanon", role: "group", "aria-label": "Kánon-sáv" });
    D.konyvek.forEach(function (x) { s.appendChild(gomb(x.kk, x.kk === "Jón" ? function () { window.scrollTo(0, 0); } : ujKonyv, { title: x.nev, "aria-pressed": x.kk === "Jón" ? "true" : "false" })); });
    m.appendChild(s);
  }
}
function kalauz() {
  var k = Q("#kalauz");
  k.textContent = "";
  if (!van("FM31")) return;
  var d = D.kalauz, doboz_ = el("div", { class: "kalauz" });
  function kartya(cim, gyerek) { doboz_.appendChild(el("div", null, [el("h3", { text: cim }), gyerek])); }
  var max = Math.max.apply(null, d.kulcsszavak.map(function (x) { return x.db; }).concat([1]));
  kartya("Kulcsszavak", el("div", null, d.kulcsszavak.map(function (x) {
    var i = el("i"); i.style.width = Math.round(70 * x.db / max) + "px";
    return gomb(jelentes(x.s, null, x.hu).concat(" ", i, " " + x.db), function () { strongValaszt(x.s); }, { class: "sav-gomb" });
  })));
  kartya("Nevek", el("div", { class: "gombsor" }, d.nevek.map(function (x) { return gomb(["◆ "].concat(jelentes(x.s, null, x.hu)), function () { strongValaszt(x.s); }); })));
  kartya("Ritka szavak", el("div", { class: "gombsor" }, d.ritka_szavak.map(function (x) { return gomb(jelentes(x.s, null, x.hu).concat(" (" + x.gyak + "×)"), function () { strongValaszt(x.s); }); })));
  kartya("Hivatkozások", el("div", null, [el("p", { text: "Károli-kereszthivatkozás: " + d.kh_ossz + " · TSK: " + d.tsk_ossz }),
    d.sajat_hivatkozas && d.sajat_hivatkozas.length ? el("ul", null, d.sajat_hivatkozas.map(function (x) { return el("li", { text: typeof x === "string" ? x : JSON.stringify(x) }); })) : el("p", { class: "halvany", text: "Saját hivatkozás: nincs adat ehhez a fejezethez" })]));
  kartya("Versszám-eltérés", d.versszam_elteres && d.versszam_elteres.length ? el("ul", null, d.versszam_elteres.map(function (x) { return el("li", { text: x.ig + (x.kjv ? " · King James: " + x.kjv : "") + (x.mt ? " · héber Biblia: " + x.mt : "") }); })) : el("p", { class: "halvany", text: "nincs adat ehhez a fejezethez" }));
  var dt = el("details", { class: "kalauz-d" }, el("summary", { text: "Fejezet-kalauz: kulcsszavak, nevek, ritka szavak, hivatkozások, versszámozás" }));
  dt.open = !!NYITOTT.kalauz;
  dt.addEventListener("toggle", function () { NYITOTT.kalauz = dt.open; });
  dt.appendChild(doboz_);
  k.appendChild(dt);
}
function fejezetBlokkok() {
  var felett = Q("#fejezet-felett"), alatt = Q("#fejezet-alatt");
  felett.textContent = ""; alatt.textContent = "";
  blokkLista().forEach(function (e) {
    if (!be(e.id) || (e._g === "lekerdezes" && !KERT[e.id])) return;
    var h = hatokor(e), f = ST[e.id].forma;
    if (h !== "vers" && h !== "szo" && f === "vers") felett.appendChild(doboz(e, SEL, false));
  });
}
function parhuzamos() {
  var p = Q("#parhuzam"), v = Q("#versek");
  var be_ = PARHUZ && (van("FM35") || van("F3"));
  p.hidden = !be_; v.hidden = be_;
  p.textContent = "";
  if (!be_) return;
  var oszl = [["karoli", "Károli"], ["heber", "Héber"], ["lxx", "LXX"], ["kjv", "King James (angol eredeti)"], ["modern", "Modern Károli"]];
  var wr = el("div", { class: "oszlopok" }), dobozok = [];
  oszl.forEach(function (o) {
    var d = el("div", { class: "oszlop", tabindex: "0", "aria-label": o[1] }, el("h3", { text: o[1] }));
    VSORREND.forEach(function (ig) {
      var t = (D.parhuzamos[ig] || {})[o[0]];
      d.appendChild(el("p", { "data-sor": ig, lang: o[0] === "heber" ? "he" : o[0] === "lxx" ? "grc" : o[0] === "kjv" ? "en" : null, dir: o[0] === "heber" ? "rtl" : null }, [el("b", { text: ig.split(":")[1] + " " }), t || "nincs adat"]));
    });
    dobozok.push(d); wr.appendChild(d);
  });
  p.appendChild(wr);
  if (van("F3")) {
    var folyik = false;
    dobozok.forEach(function (d) {
      d.addEventListener("scroll", function () {
        if (folyik) return;
        folyik = true;
        var sorok = QA("p[data-sor]", d), tet = d.scrollTop, i = 0;
        while (i < sorok.length - 1 && sorok[i + 1].offsetTop - d.offsetTop <= tet) i++;
        var rel = sorok[i] ? (tet - (sorok[i].offsetTop - d.offsetTop)) / Math.max(1, sorok[i].offsetHeight) : 0;
        dobozok.forEach(function (x) {
          if (x === d) return;
          var s = QA("p[data-sor]", x)[i];
          if (s) x.scrollTop = s.offsetTop - x.offsetTop + rel * s.offsetHeight;
        });
        requestAnimationFrame(function () { folyik = false; });
      });
    });
  }
}

/* azonos Strong kiemelése (FM26, F7), előfordulás-sáv (FM27) */
function azonosak() {
  QA(".azonos").forEach(function (x) { x.classList.remove("azonos"); });
  var sav = Q("#sav"), es = Q("#elofordulas-sav");
  sav.textContent = ""; sav.hidden = true; es.textContent = ""; es.hidden = true;
  if (!SEL.s) return;
  var talalt = [];
  VSORREND.forEach(function (ig) { VERS[ig].el.forEach(function (t) { if (t.s === SEL.s || t.lxx_s === SEL.s) talalt.push({ ig: ig, t: t }); }); });
  if (van("FM26") && !VALT.azonosKi && talalt.length) {
    talalt.forEach(function (x) { QA('[data-er="' + x.t.n + '"]', szekcio(x.ig)).forEach(function (y) { y.classList.add("azonos"); }); });
    var hely = -1;
    talalt.forEach(function (x, i) { if (x.ig === SEL.ig && x.t.n === SEL.n) hely = i; });
    var lep = function (d) { var x = talalt[(Math.max(hely, 0) + d + talalt.length) % talalt.length]; valaszt(x.ig, x.t.n, SEL.s.charAt(0) === "G" ? SEL.s : x.t.s, true); };
    sav.appendChild(el("span", { text: SEL.s + ": " + (hely + 1) + " / " + talalt.length + " a fejezetben" }));
    sav.appendChild(gomb("Előző", function () { lep(-1); }));
    sav.appendChild(gomb("Következő", function () { lep(1); }));
    sav.appendChild(gomb("Törlés", function () { VALT.azonosKi = true; azonosak(); }));
    sav.hidden = false;
  }
  if (van("FM27")) {
    VSORREND.forEach(function (ig) {
      var db = talalt.filter(function (x) { return x.ig === ig; }).length;
      es.appendChild(gomb("", function () { odaugrik(ig); }, { class: db ? "van" : "", title: ig + ": " + db + " előfordulás", "aria-label": ig + ", " + db + " előfordulás" }));
    });
    es.hidden = false;
  }
}

/* ---------- jelölés, teljes rajz ---------- */
function celJelol() {
  QA(".cel, .cel-szo").forEach(function (x) { x.classList.remove("cel", "cel-szo"); });
  if (SEL.n === null) return;
  var s = szekcio(SEL.ig);
  QA('[data-er="' + SEL.n + '"]', s).forEach(function (x) { x.classList.add("cel"); if (x.parentNode.classList.contains("fszo")) x.parentNode.classList.add("cel-szo"); });
  (E2H[SEL.ig][SEL.n] || []).forEach(function (h) { QA('[data-hu="' + h + '"]', s).forEach(function (x) { x.classList.add("cel"); }); });
}
function render() {
  var cls = document.body.classList;
  ["fm10a", "fm30", "fm33"].forEach(function (k) { cls.toggle("f-" + k, van(k === "fm10a" ? "FM10a" : k === "fm30" ? "FM30" : "FM33")); });
  cls.toggle("minden", MINDEN);
  cls.toggle("k-lx", be("kiserlet.lxx_elem"));
  cls.toggle("k-szolap", be("kiserlet.szolap_link"));
  alkalmazTema(); alkalmazAa();
  eszkozsor(); morzsa(); kalauz(); parhuzamos(); fejezetBlokkok();
  D.versek.forEach(diszit);
  celJelol(); sorFrissit(); azonosak(); mfJelol(); kapcsVissza();
  renderPanel();
  if (!Q("#felugro").hidden && VALT.popup) {
    /* a nyitott kártya mindig a mostani választást mutatja; ha már nincs mit mutatnia, bezárul */
    if (VALT.popup.slice(0, 4) === "nev:") { if (VALT.popup !== "nev:" + SEL.ig + ":" + SEL.n || !van("FM33") && !van("FM34")) zarFelugro(); }
    else if (VALT.popup === "vers") popup("vers");
    else if (SEL.n !== null && van("FM19")) lebego(SEL.ig, SEL.n);
    else popup("szo");
  }
}

/* ---------- vezérlősáv ---------- */
var FORMAK = [["vers", "a versben"], ["panel", "oldalpanel"], ["felugro", "felugró kártya"], ["sor", "interlineáris sor"], ["ful", "saját fül"], ["lenyilo", "lenyíló"]];
function sorElem(e) {
  var ch = el("input", { type: "checkbox", "data-kap": e.id });
  ch.checked = ST[e.id].be;
  ch.addEventListener("change", function () { kapcsol(e.id, ch.checked); });
  var sor = el("div", { class: "vsor", "data-sorid": e.id, "data-keres": (blokkCim(e) + " " + e.nev + " " + e.id + " " + e.leiras).toLowerCase() }, el("label", null, [ch,
    el("span", { class: "nev" }, [e.kiemelt ? el("span", { class: "csillag", text: "★ " }) : null, blokkCim(e), " ", el("span", { class: "id", text: e.id })])]));
  if (e._g !== "forma" && e.tipus !== "kiserlet") {
    var sel = el("select", { "data-forma": e.id, "aria-label": "Megjelenés: " + e.nev });
    FORMAK.forEach(function (x) { if (x[0] !== "sor" || hatokor(e) === "szo") sel.appendChild(el("option", { value: x[0], text: x[1] })); });
    sel.value = ST[e.id].forma;
    sel.addEventListener("change", function () { ST[e.id].forma = sel.value; QA('select[data-forma="' + e.id + '"]').forEach(function (s) { s.value = sel.value; }); mentsd(); render(); });
    sor.appendChild(sel);
  } else if (e.megfelel) sor.appendChild(el("div", { class: "vit-mod halvany", text: "ugyanaz a funkció, mint: " + e.megfelel }));
  return sor;
}
function kapcsol(id, ertek) {
  ST[id].be = ertek;
  QA('input[data-kap="' + id + '"]').forEach(function (c) { c.checked = ertek; });
  if (id === "FM35" || id === "F2" || id === "F3") PARHUZ = ertek;
  if (ertek && (id === "FM36" || id === "F6" || id === "F14")) PTAB = "kwic";
  if (ertek && id === "FM32") PTAB = "elemzes";
  mentsd(); render();
  var e = EL[id];
  if (ertek && NINCS[id]) toast(NINCS[id]);
  else if (TIPP[id]) toast((ertek ? "Bekapcsolva: " : "Kikapcsolva: ") + TIPP[id]);
  else if (ertek && e && e.megfelel && be(e.megfelel)) toast("Ugyanaz a funkció, mint: " + e.megfelel + ", az már be van kapcsolva.");
}
/* a csak használat közben látszó formák: hol próbálható ki */
var TIPP = {
  FM3: "írj igehelyet a Gyorsugró mezőbe, például: Jón 1:5.", FM4: "írj Strong-számot a Gyorsugró mezőbe, például: H3220.",
  FM5: "írj egy szót a Gyorsugró mezőbe, például: tenger.", FM7: "a Gyorsugró mező a fejezet szövegében is keres.",
  FM8: "a Gyorsugró mező a kísérletben elérhető többi versben is keres.", FM19: "koppints egy szóra: lebegő szókártya nyílik.",
  FM23: "a legutóbb nézett szavak és versek a jobb oldali panel tetején állnak.", FM28: "mutass rá vagy koppints egy igehelyre: megjelenik a vers szövege.",
  FM29: "a panelen a hivatkozások alatt a vers szövege is ott áll.", F4: "mutass rá egy szóra: gyors szókártya jelenik meg.",
  F5: "koppints egy szóra, és a szókártyán nyisd meg a teljes szólapot.", F16: "koppints egy szóra, és a szókártyán nyisd meg a teljes szólapot."
};
function vitSor(e) {
  var ch = el("input", { type: "checkbox", "data-kap": e.id });
  ch.checked = ST[e.id].be;
  ch.addEventListener("change", function () { kapcsol(e.id, ch.checked); });
  var v = e.vitatott;
  var d = el("details", { class: "vit-mod" }, el("summary", { text: "A mi besorolásunk: " + v.mi }));
  v.modellek.forEach(function (m) { d.appendChild(el("p", null, [el("b", { text: m.nev + ": " + m.itelet }), m.utak ? " (" + m.utak + ")" : "", " · " + m.indok])); });
  return el("div", { class: "vsor", "data-sorid": e.id, "data-keres": (blokkCim(e) + " " + e.nev + " " + e.id).toLowerCase() }, [el("label", null, [ch, el("span", { class: "nev" }, [blokkCim(e), " ", el("span", { class: "id", text: e.id })])]), d]);
}
function csoportDoboz(cim, lista, rejtett, rejtettFelirat, nyitva, kulcs) {
  var d = el("details", { "data-csoport": kulcs });
  d.open = nyitva;
  d.appendChild(el("summary", { text: cim + " (" + (lista.length + rejtett.length) + ")" }));
  lista.forEach(function (e) { d.appendChild(sorElem(e)); });
  if (rejtett.length) {
    var c = el("input", { type: "checkbox" }), r = el("div", { class: "rejtett" });
    c.checked = !!VALT.mutasd[kulcs];
    r.hidden = !c.checked;
    rejtett.forEach(function (e) { r.appendChild(sorElem(e)); });
    c.addEventListener("change", function () { VALT.mutasd[kulcs] = c.checked; r.hidden = !c.checked; });
    d.appendChild(el("div", { class: "vsor" }, el("label", null, [c, el("span", { class: "nev", text: rejtettFelirat + " (" + rejtett.length + ")" })])));
    d.appendChild(r);
  }
  return d;
}
function vezerlo() {
  var t = Q("#vez-test");
  t.textContent = "";
  var k = el("input", { type: "search", class: "keres-mezo", id: "vkeres", placeholder: "Keresés a kapcsolók közt", "aria-label": "Keresés a kapcsolók közt" });
  k.addEventListener("input", function () {
    var q = k.value.trim().toLowerCase();
    QA(".vsor[data-keres]", t).forEach(function (s) { s.hidden = !!q && s.getAttribute("data-keres").indexOf(q) < 0; });
    if (q) QA("details[data-csoport]", t).forEach(function (d) { d.open = true; });
    /* a „nem kell” és társai doboza keresés közben nyitva áll, a keresés törlése után a kapcsolója dönt */
    QA("details[data-csoport]", t).forEach(function (d) { var r = Q(":scope > .rejtett", d); if (r) r.hidden = !q && !VALT.mutasd[d.getAttribute("data-csoport")]; });
  });
  t.appendChild(k);
  t.appendChild(el("p", { class: "halvany", text: "★ = a 12 megkülönböztető kártya" }));
  var k1 = ELEMEK.filter(function (e) { return e._g === "blokk"; });
  t.appendChild(csoportDoboz("Adatblokkok", k1.filter(function (e) { return e.csoport !== "nem_kell"; }), k1.filter(function (e) { return e.csoport === "nem_kell"; }), "A „nem kell” elemek mutatása", true, "nemkell"));
  var k2 = ELEMEK.filter(function (e) { return e._g === "lekerdezes"; });
  var lexb = function (e) { return e.csoport === "lexikonlap" || e.csoport === "kizart"; };
  t.appendChild(csoportDoboz("Lekérdezések", k2.filter(function (e) { return !lexb(e); }), k2.filter(lexb), "Lexikonlap és kizárt elemek mutatása", false, "lex"));
  var k3 = ELEMEK.filter(function (e) { return e._g === "forma"; });
  var mas = function (e) { return e.csoport === "mas_szoftver" || e.csoport === "nem_kell"; };
  t.appendChild(csoportDoboz("Formák", k3.filter(function (e) { return !mas(e); }), k3.filter(mas), "Más szoftverek funkciói és a „nem kell” formák", false, "mas"));
  var vd = el("details", { "data-csoport": "vit" });
  var vl = ELEMEK.filter(function (e) { return e.vitatott; });
  vd.appendChild(el("summary", { text: "Vitatott (" + vl.length + ")" }));
  vd.appendChild(el("p", { class: "halvany", text: "A kapcsoló ugyanaz, mint a fenti listában." }));
  vl.forEach(function (e) { vd.appendChild(vitSor(e)); });
  t.appendChild(vd);
  exportDoboz(t);
}
function letolt(nev, szoveg) {
  var a = el("a", { download: nev });
  a.href = URL.createObjectURL(new Blob([szoveg], { type: "application/json" }));
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
}
function exportDoboz(t) {
  var d = el("div", { class: "exportdoboz" });
  var ta = el("textarea", { "aria-label": "Exportált választások (JSON)", placeholder: "Ide jön az export; beillesztett JSON visszatölthető." });
  function visszatolt(szoveg) {
    var o = null;
    try { o = JSON.parse(szoveg); } catch (e) { toast("Ez nem olvasható JSON."); return; }
    var n = betoltValasztas(o);
    if (!n) { toast("Nem találtam benne választást."); return; }
    mentsd(); vezerlo(); render(); toast(n + " elem visszatöltve.");
  }
  var fajl = el("input", { type: "file", accept: "application/json,.json", "aria-label": "Visszatöltés fájlból" });
  fajl.addEventListener("change", function () { var f = fajl.files[0]; if (f) f.text().then(visszatolt); });
  d.appendChild(el("h3", { text: "Mentés és visszatöltés" }));
  d.appendChild(el("div", { class: "gombsor" }, [
    gomb("Választásaim exportja", function () { ta.value = exportJson(); }),
    gomb("Másolás", function () { if (!ta.value) ta.value = exportJson(); masol(ta.value); }),
    gomb("Letöltés", function () { letolt("valasztas_" + new Date().toISOString().slice(0, 10) + ".json", exportJson()); }),
    gomb("Visszatöltés", function () { visszatolt(ta.value); }),
    gomb("Alapállás visszaállítása", function () { alapAllas(); KERT = {}; mentsd(); vezerlo(); render(); toast("Alapállás visszaállítva."); })]));
  d.appendChild(ta);
  d.appendChild(el("label", { class: "halvany" }, ["Fájlból: ", fajl]));
  var port = el("input", { type: "text", inputmode: "numeric", "aria-label": "A helyi olvasó portja", size: "6" });
  port.value = PORT;
  port.addEventListener("change", function () { PORT = port.value.replace(/\D/g, "") || "8765"; port.value = PORT; tarol("f281-port", PORT); szolapHref(); });
  d.appendChild(el("p", null, ["A helyi olvasó portja (a szó-lap linkekhez): ", port]));
  t.appendChild(d);
}
var PORT = "8765";
function szolapHref() {
  var alap = "http://127.0.0.1:" + PORT;
  QA(".szolap a").forEach(function (a) { a.href = alap + a.getAttribute("data-ut"); a.target = "_blank"; a.rel = "noopener"; });
}

/* ---------- események ---------- */
function esemenyek() {
  var versek = Q("#versek");
  function cel(t) { return t.closest && t.closest("[data-er], [data-hu]"); }
  function hely(x) {
    var o = x.hasAttribute("data-er") ? "er" : "hu";
    return { ig: x.closest("section.vb").getAttribute("data-ig"), o: o, n: +x.getAttribute("data-" + o) };
  }
  versek.addEventListener("mouseover", function (ev) {
    var x = cel(ev.target); if (!x) return;
    var h = hely(x); kapcsJelol(h.ig, h.o, h.n);
    if (van("F4")) {
      var t = h.o === "er" ? elem(h.ig, h.n) : elem(h.ig, (H2E[h.ig][h.n] || [])[0]);
      if (t) { var b = Q("#buborek"); b.textContent = ""; b.className = ""; b.appendChild(szokartya(h.ig, t, false)); b.hidden = false; b.style.left = Math.min(ev.clientX + 10, window.innerWidth - b.offsetWidth - 4) + "px"; b.style.top = Math.min(ev.clientY + 14, window.innerHeight - b.offsetHeight - 4) + "px"; }
    }
  });
  versek.addEventListener("mouseout", function (ev) {
    if (!cel(ev.target)) return;
    kapcsVissza();
    if (!Q("#buborek").classList.contains("kattinthato")) Q("#buborek").hidden = true;
  });
  function szoKattint(x) {
    var h = hely(x);
    if (x.closest(".ek.nev") && van("FM33")) { elemValaszt(h.ig, h.n); nevKartya(h.ig, h.n); }
    if (FIX && FIX.ig === h.ig && FIX.o === h.o && FIX.n === h.n) FIX = null; else FIX = h;
    if (h.o === "er") { if (!(x.closest(".ek.nev") && van("FM33"))) elemValaszt(h.ig, h.n); else kapcsVissza(); }
    else {
      var e = (H2E[h.ig][h.n] || [])[0];
      if (e !== undefined) elemValaszt(h.ig, e); else versValaszt(h.ig);
    }
    kapcsVissza();
  }
  versek.addEventListener("click", function (ev) {
    if (ev.target.closest("a, button, textarea, input, select, summary, .ablokk, .ref")) {
      var vb = ev.target.closest(".vszam"); if (vb) { versValaszt(vb.closest("section.vb").getAttribute("data-ig")); Q("#panel").classList.add("nyitva"); }
      return;
    }
    var x = cel(ev.target);
    if (x) { szoKattint(x); return; }
    var s = ev.target.closest("section.vb");
    if (s && !ev.target.closest(".valatt")) versValaszt(s.getAttribute("data-ig"));
  });
  versek.addEventListener("keydown", function (ev) {
    if (ev.key !== "Enter" && ev.key !== " ") return;
    if (ev.target.closest("a, button, input, textarea, select, summary")) return;
    var x = ev.target.closest(".ek, .hk");
    if (x) { ev.preventDefault(); szoKattint(x); }
  });
  /* hivatkozások a blokkokban */
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest("[data-strong], a[data-ig], sup[data-ig]");
    if (!a || a.closest("section.vb .kartyasor") || a.tagName === "SECTION" || (a.closest(".atest") && !van("FM22"))) return;
    if (a.hasAttribute("data-strong")) { ev.preventDefault(); strongValaszt(a.getAttribute("data-strong")); return; }
    var ig = a.getAttribute("data-ig");
    ev.preventDefault();
    if (!odaugrik(ig)) elonezet(ig, ev.clientX, ev.clientY, true);
  });
  document.addEventListener("mouseover", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[data-ig], sup[data-ig]");
    if (a && van("FM28") && !(a.closest(".atest") && !van("FM22"))) elonezet(a.getAttribute("data-ig"), ev.clientX, ev.clientY, false);
  });
  document.addEventListener("mouseout", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[data-ig], sup[data-ig]");
    if (a && !Q("#buborek").classList.contains("kattinthato")) Q("#buborek").hidden = true;
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") { zarFelugro(); Q("#reteg").hidden = true; Q("#buborek").hidden = true; QA(".vezerlo, .panel").forEach(function (x) { x.classList.remove("nyitva"); }); return; }
    if (!van("FM24") || ev.ctrlKey || ev.metaKey || ev.altKey || /INPUT|TEXTAREA|SELECT/.test(ev.target.tagName)) return;
    var i = VSORREND.indexOf(SEL.ig);
    if (ev.key === "j" && i < VSORREND.length - 1) odaugrik(VSORREND[i + 1]);
    else if (ev.key === "k" && i > 0) odaugrik(VSORREND[i - 1]);
    else if (ev.key === "[" || ev.key === "]") ujKonyv();
    else if (ev.key === "/" || ev.key === "g") { var g = Q("#gyors") || Q("#kereso"); if (g) { ev.preventDefault(); g.focus(); } else toast("A gyorsugró mező ki van kapcsolva."); }
  });
  QA("[data-lap]").forEach(function (b) {
    b.addEventListener("click", function () { var id = b.getAttribute("data-lap"); QA(".vezerlo, .panel").forEach(function (x) { if (x.id !== id) x.classList.remove("nyitva"); }); Q("#" + id).classList.toggle("nyitva"); });
  });
  QA("[data-zar]").forEach(function (b) { b.addEventListener("click", function () { Q("#" + b.getAttribute("data-zar")).classList.remove("nyitva"); }); });
  Q("#sugo-gomb").addEventListener("click", function () { var s = Q("#sugo"); s.hidden = !s.hidden; Q("#sugo-gomb").setAttribute("aria-expanded", String(!s.hidden)); });
}

/* ---------- indulás ---------- */
function indul() {
  ["kartyak", "lekerdezesek", "formak"].forEach(function (g) {
    D.elemek[g].forEach(function (e) { e._g = csoportNev(g); ELEMEK.push(e); EL[e.id] = e; });
  });
  ELEMEK.forEach(function (e) { if (e.megfelel) (PAR[e.megfelel] = PAR[e.megfelel] || []).push(e.id); });
  PAR.FM36 = PAR.FM36 || [];
  D.versek.forEach(function (v) { VERS[v.ig] = v; VSORREND.push(v.ig); });
  var ut = false;
  D.konyvek.forEach(function (k) { if (k.kk === "Mt") ut = true; KONYV[k.kk] = { nev: k.nev, fejezetek: k.fejezetek, mufaj: k.mufaj, ut: ut }; });
  indexParok();
  alapAllas();
  var m = olvas(KEY);
  if (m) betoltValasztas(m);
  JEGY = olvas(MKEY) || {};
  PORT = olvas("f281-port") || "8765";
  var v1 = VERS[VSORREND[0]], t1 = v1.el.filter(function (t) { return !t.nyt; })[0] || v1.el[0];
  SEL = { ig: v1.ig, n: t1.n, s: t1.s };
  vezerlo(); esemenyek(); render(); szolapHref();
}

function kibont() {
  var adat = JSON.parse(document.getElementById("adat").textContent);
  var b = atob(document.getElementById("adat-nagy").textContent), u = new Uint8Array(b.length);
  for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
  return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream("gzip"))).text().then(function (t) { return Object.assign(adat, JSON.parse(t)); });
}
kibont().then(function (d) { D = d; indul(); }).catch(function (e) {
  Q("#vez-test").textContent = "Az adatot nem sikerült betölteni: " + e.message + ". A lapot friss böngészőben nyisd meg.";
});
})();
