"""A blokk-regiszter és a blokkok HTML-je (#76 M2, M0 3.4): a #60 pilot blokk-készlete a `pardes.db`-re átírva.

Minden blokk regiszter-bejegyzés: azonosító, oldal (`vers`, `szo_h`, `szo_g`), cím, **jelleg** (forrásadat / gépi
feldolgozás / modell-kimenet), a táblák (innen jön a licenc- és forrássor, és a kiadási kizárás), az adatlekérő és a
megjelenítő. A jelleg-címke és a forrás+licencsor a regiszterből generálódik (`blokk_html`), így nem maradhat ki;
hiány hibát dob.

Kimenet: a forrásokból jövő szöveg mindenütt escape-elt (`markupsafe`); `Markup` csak a saját, escape-elt elemekből
összeállított töredék. A 9. blokk (angol szavak) két regiszter-bejegyzés (BSB, KJV), mert a KJV-fél GPL miatt
kiadás szerint kimarad; így az M2-ben 40 azonosító állt a pilot 39 mért adatblokkjára. Az M2b a pilot kirajzolt készletéhez hozzáad hatot
(héber és LXX szócsempe, LXX versszintű együttelőfordulás, „Ebben a versben”, az adatréteg-blokk háromra bontása): 46 azonosító.
"""
import importlib.util
import os
import re
import sys
import unicodedata
from collections import defaultdict
from dataclasses import dataclass
from typing import Callable

from markupsafe import Markup, escape

import adatbazis
import lekerdezesek as q

def _pilot_modul(nev):
    """A #60 pilot meglévő modulja (kódmásolás nélkül, DT-F76g): csak a megadott fájl töltődik be, a pilot könyvtára nem kerül a `sys.path`-ra."""
    ut = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'olvaso_pilot', nev + '.py')
    spec = importlib.util.spec_from_file_location('pilot_' + nev, ut)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


import bdb_szelet  # noqa: E402  (élesben a szerver mellett, DT-F99c (a); a pilot ugyanezt tölti be)
import bdb_szokartya  # noqa: E402  (F213: a szókártya megjelenítési szabályai)
import szocsoport  # noqa: E402  (F231: a héber elemek írott szó szerinti csoportja)
import szokartya_szoveg  # noqa: E402  (F231: a szótári szöveg olvasói alakja)
from feliratok import F, Fv  # noqa: E402  (DT897: a fordítótábla)


def _eszkoz_modul(nev):
    """Az `eszkozok/` közös modulja (a lexikon-generátorral közös kód, N-F131x), fájlútvonalról, a `sys.path` változtatása nélkül."""
    ut = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), nev + '.py')
    spec = importlib.util.spec_from_file_location('eszkoz_' + nev, ut)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


bdb_rovidites = _eszkoz_modul('bdb_rovidites')
tanulmany_regiszter = _eszkoz_modul('tanulmany_regiszter')
bdb_vj_szabaly = _eszkoz_modul('bdb_vj_szabaly')   # a 2.29 sorainak minősítése, közös a lexikon-generátorral (DT-F104d/e)
szotari_glossza = _eszkoz_modul('szotari_glossza')   # a szótári glossza-szabály, közös a lexikon-generátorral (F187)
bdb_tagolas = _eszkoz_modul('bdb_tagolas')   # a BDB tagolása a szakasztáblából, közös a lexikon-generátorral (F182, F33)


def _lapgen_kartya():
    """A lapgen bemeneti `kartya` modulja (F241-KI16): a szótári jel-felismerés végleges szabálya (`_nem_jel`, `_MU_JEL`, a héber
    határ) egy helyen áll, az olvasó ezt használja, másolat nélkül. Az import könnyű (csak stdlib és lapgen-modulok, adatbázis nélkül)."""
    esz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if esz not in sys.path:
        sys.path.append(esz)
    from lapgen.bemenet import kartya
    return kartya


_KARTYA = _lapgen_kartya()

JELLEG = {
    'forras': ('forrásadat', 'jelleg-forras', 'változtatás nélkül egy adatkészletből'),
    'gepi': ('gépi feldolgozás', 'jelleg-gepi', 'determinisztikus szabály rendezi vagy párosítja a forrásadatot'),
    'modell': ('modell-kimenet', 'jelleg-modell', 'nyelvi modell állította elő; javaslat-értékű'),
}


class BlokkHiba(Exception):
    pass


@dataclass(frozen=True)
class Blokk:
    id: str
    oldal: str
    cim: str
    jelleg: object          # str vagy tuple: a pilot SUGO-listája szerinti jellegek (egy blokk több jellegű is lehet)
    tablak: tuple
    fetch: Callable
    render: Callable
    jelleg_megj: str = ''
    forras_szoveg: str = ''      # ha a blokk adata nincs a pardes.db-ben: a forrás- és licencsor szövege (tábla híján)
    kovet: tuple = ()            # azok a blokkok, amelyek láthatóságát követi (pl. a szó-lap „Ebben a versben” blokkja a vers-adat blokkok szintjét)
    jelleg_fn: Callable = None   # az adatból függő jelleg (pl. a bontott BDB: modell-kimenet csak magyar bontásnál)
    vers_kell: bool = False      # csak vers-kontextussal jelenik meg (a szó-lap „Ebben a versben” blokkja)
    ures_html: Callable = None   # F230: az üres eredmény saját jelzése (K -> Markup) a szokásos „Nincs adat” helyett
    opcionalis: bool = False     # a blokk táblái hiányozhatnak a régebbi `pardes.db`-ből (F149): hiányuknál a blokk kimarad, nem indulási hiba
    ures_rejt: bool = False      # F230: ha az adatlekérő üres eredményt ad, a blokk nem jelenik meg (nem „Nincs adat”): a tartalma máshol áll (pl. a BDB-kártyában)

    def hianyzik(self, kozos):
        return self.opcionalis and any(t not in kozos.licenc for t in self.tablak)

    def __post_init__(self):
        j = (self.jelleg,) if isinstance(self.jelleg, str) else tuple(self.jelleg)
        object.__setattr__(self, 'jelleg', j)

    def kiadas_kizart(self, kiadas):
        ki = adatbazis.kizart_tablak(kiadas)
        return any(t in ki for t in self.tablak)


# ---------------------------------------------------------------------------------------------------------------------
# a megjelenítés segédei
# ---------------------------------------------------------------------------------------------------------------------
e = escape


def _szoveg(s):
    return Markup('<div class="szoveg gordul">%s</div>') % e(s or '')


def _tabla(fejlec, sorok, osztaly=''):
    """fejlec: [str]; sorok: [[cella]]; a cella str (escape-elve) vagy Markup (változatlanul)."""
    fh = Markup('').join(Markup('<th>%s</th>') % c for c in fejlec)
    sh = Markup('').join(
        Markup('<tr>%s</tr>') % Markup('').join(Markup('<td>%s</td>') % c for c in sor) for sor in sorok)
    # DT-F134p: a burkoló a részletek lapján vízszintesen görgethető doboz (olvaso.css), máshol semleges blokk
    return Markup('<div class="tabla-doboz"><table class="adat %s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>') % (osztaly, fh, sh)


def _lista(elemek):
    return Markup('<ul class="lista">%s</ul>') % Markup('').join(Markup('<li>%s</li>') % x for x in elemek)


def _ures():
    return Markup('<p class="ures">Nincs adat (üres eredmény, nem negatív lelet).</p>')


def _heb(s):
    return Markup('<span class="heb" lang="he" dir="rtl">%s</span>') % e(s or '')


def _gor(s):
    return Markup('<span class="gor" lang="grc">%s</span>') % e(s or '')


def strong_link(K, s):
    n = q.hnorm(s) if s else None
    if not n:
        return e(s or '')
    return Markup('<a class="strong" href="/szo/%s">%s</a>') % (n, n)


def _ctx_href(K, strong):
    """A Strong-szám hivatkozásának címe a vers-kontextusban: `/<könyv>/<fejezet>/<vers>?szo=H0430&ful=szo#v<vers>` (a szó-lap a vers mellett
    nyílik meg, így az „Ebben a versben” blokk is megjelenik); vers nélkül az önálló szó-lap."""
    n = q.hnorm(strong) if strong else None
    m = re.match(r'^(.+?) (\d+):(\d+)$', K.ig or '')
    slug = K.kozos.slug.get(m.group(1)) if m else None
    if slug and n:
        return '/%s/%s/%s?szo=%s&ful=szo#v%s' % (slug, m.group(2), m.group(3), n, m.group(3))
    return '/szo/%s' % n if n else '#'


def ctx_strong_link(K, strong, szoveg=None, osztaly='strong'):
    n = q.hnorm(strong) if strong else None
    if not n:
        return e(szoveg or strong or '')
    return Markup('<a class="%s" href="%s">%s</a>') % (osztaly, _ctx_href(K, n), szoveg or n)


def ig_link(K, szoveg):
    """`1Móz 1:4` (vagy `1Móz 1:4-6`, `Zsolt 22:1`) -> a versoldal hivatkozása, ha a könyv ismert; különben sima szöveg."""
    m = re.match(r'^(.+?) (\d+):(\d+)', szoveg or '')
    if m and m.group(1) in K.kozos.slug:
        return Markup('<a class="igehely" href="/%s/%s/%s">%s</a>') % (K.kozos.slug[m.group(1)], m.group(2), m.group(3), szoveg)
    return e(szoveg or '')


# ---------------------------------------------------------------------------------------------------------------------
# az igealak magyar feloldása (a pilot `MorfKulcs`-ának átirata a pardes.db táblájára)
# ---------------------------------------------------------------------------------------------------------------------
def morf_dekodol(kulcs, kod, nyelv='H'):
    """A Macula morfológiai kódjának magyar feloldása (`morf_kulcs_heber`); (szöveg, ismeretlen-e)."""
    if not kod:
        return '', False

    def k(poz, c):
        d = kulcs.get(poz, {})
        return d.get((nyelv, c)) or d.get(('*', c))

    sz, rest = kod[0], kod[1:]
    elso = k('szofaj', sz)
    if elso is None:
        return '', True
    ki, ism = [elso], False
    if sz == 'V':
        mezok = ['igetorzs', 'igetipus']
        tip = rest[1:2]
        if tip in ('r', 's'):
            mezok += ['nem', 'szam', 'allapot']
        elif tip in ('a', 'c'):
            mezok += ['allapot']
        else:
            mezok += ['szemely', 'nem', 'szam', 'allapot']
    elif sz in ('N', 'A'):
        mezok = ['tipus_' + sz, 'nem', 'szam', 'allapot']
    elif sz in ('P', 'S'):
        mezok = ['tipus_' + sz, 'szemely', 'nem', 'szam']
    elif sz in ('R', 'T'):
        mezok = ['tipus_' + sz]
    else:
        mezok = []
    for poz, c in zip(mezok, rest):
        if c == 'x':
            continue
        hu = k(poz, c)
        if hu is None:
            ism = True
            ki.append('[%s?]' % c)
            continue
        ki.append(hu + ' személy' if poz == 'szemely' else hu)
    if len(rest) > len(mezok):
        ism = True
    return ', '.join(ki), ism


# ---------------------------------------------------------------------------------------------------------------------
# vers-lap blokkok: fetch(K) és render(adat, K); K.ig = igehely, K.con = kapcsolat
# ---------------------------------------------------------------------------------------------------------------------
def _f_karoli(K):
    t = q.karoli_szoveg(K.con, K.ig)
    return t


def _r_karoli(d, K):
    return Markup('<p class="karoli-szoveg">%s</p>') % e(d)


def _f_par(K):
    return q.par_szavak(K.con, K.ig)


def _r_par(d, K):
    """A Károli–Strong párok a magyar szó szerint összevonva (F231, #30: a „Kezdetben” egy sor, „בְּ + רֵאשִׁ֖ית”); az utolsó oszlop a
    könyvcsoport mért pontossága (#38, DT860), nem a modell-egyezés címkéje."""
    csop = []
    for hs, hu, ers, erszo, st, bz in d:
        if csop and csop[-1][0] == hs:
            csop[-1][2].append(erszo)
            csop[-1][3].append(st)
            csop[-1][4].append(bz)
        else:
            csop.append((hs, hu, [erszo], [st], [bz]))
    sorok = []
    for hs, hu, er, st, bz in csop:
        p, sugo = par_pontossag(K, 'magas' if all(b == 'magas' for b in bz) else (bz[0] or ''))
        sorok.append([str(hs), hu, Markup(' + ').join(_heb(x) for x in er), Markup(' + ').join(strong_link(K, x) for x in st),
                      Markup('<span title="%s">%s</span>') % (sugo, p) if p else ''])
    return _tabla([F('par.oszlop_sorszam'), F('par.oszlop_szo'), F('par.oszlop_eredeti'), F('par.oszlop_strong'), F('par.oszlop_pontossag')], sorok)


def _f_eredeti(K):
    return K.memo('eredeti', lambda: q.eredeti_szavak(K.con, K.ig))


def _r_eredeti(d, K):
    sorok = []
    for sz, ny, sn, alak, kiej, szoto, rovid, tukor in d:
        # F231 (#35): a görög szóhoz tapadó központozás („λόγος,”) nem a szó része: a „Szó” oszlopban nélküle áll
        sorok.append([str(sz), _heb(alak) if ny == 'H' else _gor((alak or '').rstrip(',.;:·')), kiej or '', strong_link(K, sn),
                      _heb(szoto) if ny == 'H' else _gor(szoto), rovid or '', tukor or ''])
    return _tabla(['#', 'Szó', 'Kiejtés', 'Strong', 'Szótő', 'Rövid jelentés', 'Angol tükörfordítás'], sorok)


def _f_macula(K):
    return K.memo('macula', lambda: q.macula(K.con, K.ig))


def _r_macula_morf(d, K):
    sorok = [[_heb(m['szo']), _heb(m['lemma']), strong_link(K, m['strong']) if m['strong'] else '', m['morf'] or '', m['szofaj'] or '', m['gloss'] or ''] for m in d]
    return _tabla(['Szó', 'Lemma', 'Strong', 'Morfológiai kód', 'Szófaj', 'Gloss'], sorok)


def _macula_gor_cella(m):
    """A javított görög alak (F115, DT-F115a); ahol a Rahlfs-minősítés nem `rahlfs_igazolt` (és nem üres), jelölő áll mellette
    (`title`: az osztály és a forrásalak)."""
    cella = _gor(m['lxx'])
    r = m.get('lxx_rahlfs') or ''
    if r and r != 'rahlfs_igazolt':
        cim = '%s; forrásalak (upstream): %s' % (r, m.get('lxx_forras') or '')
        cella += Markup(' <sup title="%s">nem igazolt</sup>') % cim
    return cella


def _r_macula_gorog(d, K):
    sorok = [[_heb(m['szo']), m['gloss'] or '', _macula_gor_cella(m), strong_link(K, m['lxx_strong']) if m['lxx_strong'] else ''] for m in d if m['lxx'] or m['lxx_strong']]
    return _tabla(['Héber szó', 'Gloss', 'Görög (Macula)', 'Görög Strong'], sorok) if sorok else None


def _f_morf_hu(K):
    return K.memo('macula', lambda: q.macula(K.con, K.ig))


def _r_morf_hu(d, K):
    kulcs = K.kozos.morf_kulcs
    aramai = K.kozos.aramai_lekerdez(K.con, [m['xml_id'] for m in d])
    sorok = []
    for m in d:
        if not m['morf']:
            continue
        hu, ism = morf_dekodol(kulcs, m['morf'], aramai.get(m['xml_id'], 'H'))
        sorok.append([_heb(m['szo']), m['morf'], hu or '[ismeretlen kód]', aramai.get(m['xml_id'], 'H')])
    return _tabla(['Szó', 'Kód', 'Magyar feloldás', 'Nyelv'], sorok) if sorok else None


def _f_lxx_szavak(K):
    return q.lxx_szavak(K.con, K.ig)


def _r_lxx_szavak(d, K):
    csop = {}
    for x in d:
        csop.setdefault(x['szovegforma'] or '', []).append(x)
    ki = Markup('')
    for forma, lista in csop.items():
        if forma and len(csop) > 1:
            ki += Markup('<h4>%s</h4>') % forma
        ki += _tabla(['Szóalak', 'Lemma', 'Strong', 'Morf'], [[_gor(x['szoalak']), _gor(x['lemma']), strong_link(K, x['strong']) if x['strong'] else '', x['morf'] or ''] for x in lista])
    return ki


def _f_lxx_versszam(K):
    lxx, extra, terkep = q.lxx_versszam(K.con, K.ig)
    return (lxx, extra, terkep) if (lxx or extra or terkep) else None


def _r_lxx_versszam(d, K):
    """F231 (#37, #48): egysoros összefoglaló a lap tetején; a forrás belső azonosítója és a KJV-kulcsú térkép csak súgóban."""
    lxx, extra, terkep = d
    kk = (K.ig or '').rpartition(' ')[0]
    # a forrás angol könyvneve („Psalms (LXX) 21:2”) helyett a vers magyar könyvneve, a Septuaginta fejezet:vers-e
    ertekek = list(dict.fromkeys(re.sub(r'^.*?(\d+:\d+(?:[-–]\d+)?)\s*$', lambda m: '%s %s' % (kk, m.group(1)), x)
                                 for x in list(lxx) + [x for _f, x in extra]))
    sugo = '; '.join(['LXX_OS: %s' % x for x in lxx] + ['%s: %s' % (f, x) for f, x in extra] + ['KJV: %s' % x for x in terkep])
    # F231.17 (DT-F231d): a main táblázata is áll (Forrás · LXX-versszám), ahogy a main-en; a forrás olvasói nevén
    sorok = [['LXX_OS', x] for x in lxx] + [[Fv('vers.lxx_forras.' + f, f), x] for f, x in extra] + \
        [[F('vers.lxx_terkep'), x] for x in terkep]
    tabla = _tabla([F('vers.lxx_forras_fej'), F('vers.lxx_versszam_fej')], sorok) if sorok else Markup('')
    if not ertekek:
        return tabla
    return Markup('<p class="szamozas-sor" title="%s">%s</p>%s') % (sugo, F('vers.lxx_sor', lxx=', '.join(ertekek)), tabla)


def _f_versszamozas(K):
    return q.versszamozas(K.con, K.ig)


def _r_versszamozas(d, K):
    """F231 (#37, #48): egysoros összefoglaló a lap tetején (héber és angol számozás); a megfeleltetés forrása csak súgóban."""
    osz, kjvi, mti, mf = d
    # F231.17 (DT-F231d): a main táblázata is áll (Osztály · KJV · MT · a megfeleltetés forrása), ahogy a main-en; az osztály és a
    # megfeleltetés forrása olvasói nevén (a belső kód a súgóban)
    tabla = _tabla([F('vers.szamozas_fej.osztaly'), F('vers.szamozas_fej.kjv'), F('vers.szamozas_fej.mt'), F('vers.szamozas_fej.forras')],
                   [[Fv('vers.osztaly.' + (osz or ''), osz or ''), kjvi or '', mti or kjvi or '',
                     Markup('<span title="%s">%s</span>') % (mf or '', Fv('vers.megfeleltetes.' + (mf or ''), (mf or '').replace('_', ' ')))]])
    return Markup('<p class="szamozas-sor" title="%s">%s</p>%s') % (
        F('vers.szamozas_sugo', osztaly=osz or '', forras=mf or ''), F('vers.szamozas_sor', mt=mti or kjvi or '', kjv=kjvi or ''), tabla)


def _f_bsb(K):
    return q.bsb(K.con, K.ig)


def _ures_bsb(K):
    """F231 (#40): a BSB-forrásból néhány vers hiányzik (pl. a Zsolt 22:1–2 a héber számozás szerint): ez a forrás hiánya, nem üres
    eredmény."""
    return Markup('<p class="ures">%s</p>') % F('bsb.hianyzik')


def _r_angol(d, K):
    """Szavankénti csempék (a pilot angol blokkjai): az angol szó és alatta a Strong-szám (kattintható); üres szó: —."""
    cs = Markup('').join(
        Markup('<span class="ang-csempe" title="%s"><span class="ang">%s</span><span class="st">%s</span></span>') % (
            x[3] or '', x[1] or '—', ctx_strong_link(K, x[2], x[2], 'st-link') if x[2] else '') for x in d)
    return Markup('<div class="angol-sor" lang="en">%s</div>') % cs


def _f_kjv(K):
    return q.kjv(K.con, K.ig)


def _f_nave(K):
    vers, fej = q.nave(K.con, K.ig), q.nave_fejezet(K.con, K.ig)
    if not (vers or fej):
        return None
    hu = q.nave_tema_hu(K.con, [x[4] for x in vers] + [x[3] for x in fej])     # F213: a témák magyar neve (`nave_tema_hu`)
    return vers, fej, hu


def _nave_hely(K, hely, tart=False):
    """F230: a Nave-hely a KJV-számozás szerint áll (a Zsolt 22:1 a Károli 22:2, a Jób 38:41 a Károli 39:3); a hivatkozás a megfelelő
    Károli-versre mutat, és ahol a két számozás eltér, ezt a szöveg jelzi. Egy verses helynél a sor a lap versére van leképezve
    (`nave_vers.igehely`, a KjvRacs a versmegfeleltetés mellett az LXX_OS-t is használja), tehát a megfelelő maga a lap verse; tartománynál a
    kezdő vers a `vers_szamozas` szerint. Nem létező Károli-versre nem hivatkozunk (ott a hely szövegesen áll)."""
    m = re.match(r'^(.+?) (\d+):(\d+)', hely or '')
    if not (m and m.group(1) in K.kozos.slug):
        return ig_link(K, hely)
    konyv, f, v = m.groups()
    sajat = '%s %s:%s' % (konyv, f, v)
    if not tart and K.ig:
        ig = K.ig
    else:
        ter = K.memo('kjv_karoli:' + konyv, lambda: q.kjv_karoli_terkep(K.con, konyv))
        ig = ter.get('%s:%s' % (f, v)) or sajat
    if not K.memo('vers_van:' + ig, lambda: q.vers_van(K.con, ig)):
        return Markup('%s <span class="megj">(KJV-számozás)</span>') % hely
    if ig == sajat:
        return ig_link(K, hely)
    kf, kv = ig[len(konyv) + 1:].split(':')
    return Markup('<a class="igehely" href="/%s/%s/%s">%s</a> <span class="megj">(KJV-számozás; Károli: %s)</span>') % (
        K.kozos.slug[konyv], kf, kv, hely, ig)


def _r_nave(d, K):
    d, fej, hu = d if len(d) == 3 else (d[0], d[1], {})

    def tema_hu(tema, tid):
        return _hu_en(hu.get((tid, '')), tema)

    def cimke_hu(cimke, tid):
        # F231 (#42): a forrás „.” címke-helyőrzője (a témának nincs alcíme) nem jelenik meg
        cimke = (cimke or '').strip()
        return _hu_en(hu.get((tid, cimke)), cimke) if cimke.strip('.') else ''
    ki = Markup('')
    if d:
        sorok = [[tema_hu(tema, tid), cimke_hu(cimke, tid), _nave_hely(K, hely, t) if hely else '', 'tartomány (versekre bontva)' if t else 'vers'] for tema, cimke, hely, t, tid in d[:80]]
        ki += _tabla(['Téma', 'Cím', 'Nave-hely', 'Jelleg'], sorok)
        if len(d) > 80:
            ki += Markup('<p class="megj">Összesen %d sor; az első 80 látszik.</p>') % len(d)
    else:
        ki += Markup('<p class="ures">Nincs Nave-sor erre a vershez.</p>')
    if fej:
        ki += Markup('<details class="fejezet-nave" open><summary>Fejezet-szintű hivatkozások (%d)</summary>%s</details>') % (
            len(fej), _tabla(['Téma', 'Cím', 'Nave-hely'], [[tema_hu(tema, tid), cimke_hu(cimke, tid), ig_link(K, hely)] for tema, cimke, hely, tid in fej]))
    return ki


def _f_tipnr(K):
    return q.tipnr(K.con, K.ig)


def _r_tipnr(d, K):
    return _tabla(['Név', 'Névváltozat', 'Strong', 'Nyelv'], [[n, v or '', strong_link(K, s) if s else '', ny or ''] for n, v, s, ny in d])


def _f_motivum(K):
    return q.motivum_elofordulasok(K.con, K.ig)


def _forras_tanulmany_id(ertek):
    """Az `elofordulasok.forras_tanulmany` fájlútjából a regiszter azonosítója (`genezis/1Moz_12v1-20_bovitett.md` -> `1Moz_12v1-20`)."""
    if not ertek:
        return None
    nev = ertek.replace('\\', '/').rsplit('/', 1)[-1]
    for veg in ('_bovitett.md', '_melyelemzes.md'):
        if nev.endswith(veg):
            return nev[:-len(veg)]
    return None


_PROV_SCOPE = re.compile(r'scope=([^|]*)')
_PROV_TS = re.compile(r'ts=([^\s|]+)')


def _prov_olvaso(pr):
    """F230: a sor szintű proveniencia olvasói alakja („kézi bevitel · 2026-11-05”). A teljes gépi sor (`scope=… | forras=… | ts=…`:
    feladat- és döntésszám, modellnév) változatlanul megmarad a `data-proveniencia` attribútumban (a repó 1. szabálya), nem látható szöveg."""
    if not pr:
        return ''
    sc, ts = _PROV_SCOPE.search(pr), _PROV_TS.search(pr)
    mod = (sc.group(1).strip() if sc else '')
    szoveg = 'kézi bevitel' if mod == 'manual' else 'rögzítve'      # a többi scope (pl. „F08 LXX-döntés, …”) belső címke: az olvasói alak semleges
    return Markup('<span data-proveniencia="%s">%s</span>') % (pr, szoveg + (' · %s' % ts.group(1) if ts else ''))


def _r_motivum(mot, K):
    """Táblázat + előző/következő előfordulás a kánoni sorrendben + a „hol merült fel” tanulmány (csak ha a mező ki van töltve és a
    tanulmány a regiszterben van: üres mezőnél nincs hivatkozás, nem találgat)."""
    # F231 (#44): a fejléc a fordítótáblából; a „PaRDeS-szint” olvasói neve „értelmezési szint”
    ki = _tabla([F('mot.azonosito'), F('mot.motivum'), F('mot.szint'), F('mot.funkcio'), F('mot.strong'), F('mot.karoli_szo'),
                 F('mot.megbizhatosag'), F('mot.proveniencia')],
                [[a, cim or '', szint or '', fk or '', strong_link(K, st) if st else '', kszo or '', mb or '', _prov_olvaso(pr)] for a, ig, fk, st, kszo, mb, pr, cim, szint, ft in mot])
    for a, ig, fk, st, kszo, mb, pr, cim, szint, ft in mot:
        sor = []
        elozo, kov = q.motivum_szomszedok(K.con, a, ig)
        for felirat, x in ((F('mot.elozo'), elozo), (F('mot.kovetkezo'), kov)):
            if x:
                sor.append(Markup('%s: %s%s') % (felirat, ig_link(K, x[0]), Markup(' (%s)') % x[1] if x[1] else Markup('')))
        tid = _forras_tanulmany_id(ft)
        t = q.tanulmany_van(K.con, tid) if tid else None
        if t:
            sor.append(Markup('%s <a href="/tanulmany/%s">%s</a>') % (F('mot.hol'), tid, tanulmany_nev(t[3], t[2])))
        if sor:
            ki += Markup('<div class="motivum-lanc"><p><b>%s</b>%s</p>%s</div>') % (a, Markup(' – %s') % cim if cim else Markup(''), _lista(sor))
    return ki


TANULMANY_TIPUS = {'bovitett': 'bővített tanulmány', 'melyelemzes': 'mélyelemzés'}


def tanulmany_nev(tartomany, cim):
    """A tanulmány megjelenített neve: a tartomány, és a cím, ha az nem csak a tanulmány fajtáját mondja („bővített PaRDeS-tanulmány”)."""
    c = (cim or '').strip()
    ltd = c.lower()
    if not c or 'pardes' in ltd or ltd.startswith(('bővített', 'mélyelemzés')):
        return tartomany
    return '%s — %s' % (tartomany, c)


def _f_tanulmany(K):
    tart, hiv = q.tanulmanyok_versre(K.con, K.ig)
    return (tart, hiv) if (tart or hiv) else None


_CIM_JELOLO = re.compile(r'\s*(?:[—–-]\s*)?\*[^*]+\*')
_MUNKANAPLO = re.compile(r'módszertani napló|motívum-napló|lexikai audit', re.I)


def szakasz_cim_olvaso(cim):
    """F230: a tanulmány címsorának olvasói alakja: a szerkesztői jelölő (`*(tömör, fegyelmezett)*`, `— *részletesen kifejtve*`) és a nyers
    Markdown-jelek nélkül."""
    c = _CIM_JELOLO.sub('', cim or '').replace('*', '').replace('`', '')
    return re.sub(r'\s+', ' ', c).strip(' —–-')


def _szakasz_link(tid, hor, cim):
    return Markup('<a href="/tanulmany/%s#%s">%s</a>') % (tid, hor, szakasz_cim_olvaso(cim))


def _szakasz_linkek(tid, lista):
    """A szakaszcímek hivatkozásai; a munkanapló-jellegű szakasz (módszertani napló, motívum-napló, lexikai audit) nem olvasói tartalom: kimarad."""
    return Markup(', ').join(_szakasz_link(tid, h, c) for h, c, *_ in lista if not _MUNKANAPLO.search(c or ''))


def _r_tanulmany(d, K):
    """A tartalmazó tanulmány(ok) és tartományuk; a versre név szerint hivatkozó szakasz(ok), ill. a tartományt egészében tárgyaló szakasz;
    hivatkozás nélkül explicit jelzés (DT-F149b). A tanulmány szövege nem másolódik ide: csak a szakaszcímek és a hivatkozások."""
    tart, hiv = d
    ki = Markup('')
    for tid, tip, cim, tt, so, sorok in tart:
        nev = [(h, c, r) for h, c, f, r in sorok if f == 'nev']
        tr = [(h, c, r) for h, c, f, r in sorok if f == 'tartomany']
        reszek = []
        if nev:
            lk = _szakasz_linkek(tid, nev)
            if lk:
                reszek.append(Markup('<li>A tanulmány erről a versről név szerint szól: %s</li>') % lk)
        if tr:
            lk = _szakasz_linkek(tid, tr)
            if lk:
                reszek.append(Markup('<li>A tanulmány ezt a szakaszt egészében tárgyalja (%s): %s</li>') % (', '.join(sorted({r for _, _, r in tr})), lk))
        if not reszek:
            reszek.append(Markup('<li>A tanulmány ezt a szakaszt tárgyalja, de erre a versre külön nem hivatkozik.</li>'))
        ki += Markup('<div class="tan-blokk"><p><a href="/tanulmany/%s"><b>%s</b></a> <span class="megj">%s · %s</span></p><ul class="lista">%s</ul></div>') % (
            tid, tanulmany_nev(tt, cim), TANULMANY_TIPUS.get(tip, tip), tt, Markup('').join(reszek))
    elemek = []
    for tid, tip, cim, tt, lista in hiv:
        lk = _szakasz_linkek(tid, lista)
        if lk:
            elemek.append(Markup('<a href="/tanulmany/%s">%s</a> (%s): %s') % (
                tid, tanulmany_nev(tt, cim), TANULMANY_TIPUS.get(tip, tip), lk))
    if elemek:
        ki += Markup('<p class="megj">Más tanulmányok is hivatkoznak erre a versre:</p>') + _lista(elemek)
    return ki


def _f_kapcsolat(K):
    return q.kapcsolatok(K.con, K.ig)


def _r_kapcsolat(kap, K):
    return _tabla(['Forrás', 'Cél', 'Azonosító', 'Típus', 'Funkció', 'Bizonyosság'],
                  [[ig_link(K, a), ig_link(K, b), c, t or '', f or '', bz or ''] for a, b, c, t, f, bz in kap])


def _f_lxx_dontes(K):
    return q.lxx_dontesek(K.con, K.ig)


def _r_lxx_dontes(lx, K):
    return _tabla(['Azonosító', 'LXX-hely', 'Héber', 'Görög', 'Típus', 'Megjegyzés', 'Bizonyosság', 'Proveniencia'],
                  [[a, c or '', strong_link(K, hs) if hs else '', Markup('%s %s') % (_gor(gl), strong_link(K, gs) if gs else ''), t or '', mj or '', bz or '', _prov_olvaso(pv)] for a, ig, c, hs, gl, gs, t, mj, bz, pv in lx])


def _f_tsk(K):
    return q.tsk(K.con, K.ig)


def _r_tsk(d, K):
    """F231 (#43): a darabszám és a szűkítés a táblázat előtt áll."""
    sorok = [[ig_link(K, c), str(v)] for c, v in d[:15]]
    ki = Markup('<p class="megj">%s</p>') % F('tsk.osszeg', n=len(d), db=min(len(d), 15))
    return ki + _tabla([F('tsk.hivatkozas'), F('tsk.szavazat')], sorok)


def _f_kh(K):
    return q.kh(K.con, K.ig)


def _kh_veg(a, b):
    """A tartomány vége a kezdethez képest rövidítve: azonos fejezetben „5”, azonos könyvben „3:2”, különben a teljes hivatkozás."""
    ma, mb = re.match(r'^(.+?) (\d+):(\d+)', a or ''), re.match(r'^(.+?) (\d+):(\d+)', b or '')
    if not (ma and mb) or a == b:
        return ''
    if ma.group(1) != mb.group(1):
        return ' – %s' % b
    return '–%s' % (mb.group(3) if ma.group(2) == mb.group(2) else '%s:%s' % (mb.group(2), mb.group(3)))


def _r_kh(d, K):
    """F230: a tartomány vége is látszik („1Móz 2:4–5”); a hivatkozás a kezdő versre mutat."""
    return _lista([ig_link(K, a) + escape(_kh_veg(a, b)) for a, b in d])


def _f_lxx_par(K):
    return q.lxx_versszintu(K.con, K.ig) or None


def _r_lxx_par(d, K):
    lem = K.kozos_szotar(list(d))
    sorok = Markup('').join(
        Markup('<div class="sor"><span class="fo">%s%s</span><span class="al">%s</span></div>') % (
            strong_link(K, h), Markup(' · %s') % _heb(lem[h][0]) if lem.get(h) and lem[h][0] else '',
            Markup(', ').join(strong_link(K, g) for g in gs)) for h, gs in d.items())
    return Markup('<details open><summary class="megj">%d héber szó, %d pár</summary><div class="sorok">%s</div></details>') % (
        len(d), sum(len(g) for g in d.values()), sorok)


# --- szócsempék: a héber szöveg és az LXX szavanként (a pilot `heber-sor` és `lxx-sor`)
def _csupasz(szo):
    """Görög szóalak ékezet és hehezet nélkül, kisbetűvel, végső szigma egységesítve (a pilot `csupasz`-a)."""
    t = unicodedata.normalize('NFD', szo or '')
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return t.lower().replace('ς', 'σ').strip('.,;·')


def _tavolsag(a, b):
    if a == b:
        return 0
    elozo = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        akt = [i]
        for j, cb in enumerate(b, 1):
            akt.append(min(elozo[j] + 1, akt[j - 1] + 1, elozo[j - 1] + (ca != cb)))
        elozo = akt
    return elozo[-1]


def _heber_csempek(K):
    """A vers héber szavai (TAHOT) a Macula-sorral párosítva (pozíció szerint, eltérő szegmentálásnál Strong szerint), a görög
    LXX-megfelelővel, a magyar alaktannal: a pilot `adat.py` párosítása. A memo-ban lévő Macula-sorokat nem módosítja."""
    def f():
        con, ig = K.con, K.ig
        th = [{'strong': q.hnorm(sn) or sn, 'heber': alak, 'atiras': kiej, 'tukor': tukor}
              for sz, ny, sn, alak, kiej, szoto, rovid, tukor in q.eredeti_szavak(con, ig) if ny == 'H']
        mac = [dict(m) for m in K.memo('macula', lambda: q.macula(con, ig))]
        if len(mac) == len(th):
            for w, m in zip(th, mac):
                w['macula'] = m
        else:
            hasznalt = set()
            for w in th:
                if w['strong'] and w['strong'].startswith('H9'):
                    jel = [i for i, m in enumerate(mac) if m['strong'] is None and i not in hasznalt]
                else:
                    jel = [i for i, m in enumerate(mac) if m['strong'] == w['strong'] and i not in hasznalt]
                w['macula'] = mac[jel[0]] if jel else None
                if jel:
                    hasznalt.add(jel[0])
        # a görög szóalak az LXX_OS-ből (Rahlfs) jön; a Macula csak a párosítást adja (szóalakja helyenként hibás)
        szabad = [dict(x) for x in q.lxx_szavak_sorrendben(con, ig)]
        for w in th:
            m = w['macula']
            if m and m.get('lxx_strong'):
                jelolt = [x for x in szabad if x['strong'] == m['lxx_strong'] and not x.get('_hasznalt')]
                mc = _csupasz(m['lxx'])
                cel = next((x for x in jelolt if _csupasz(x['szoalak']) == mc), None)
                if cel is None:
                    cel = next((x for x in jelolt if _tavolsag(_csupasz(x['szoalak']), mc) <= 1), None)
                if cel:
                    cel['_hasznalt'] = True
                    m['lxx'] = cel['szoalak']
        aramai = K.kozos.aramai_lekerdez(con, [m['xml_id'] for m in mac if m.get('xml_id')])
        for w in th:
            m = w['macula']
            w['nyelvtani'] = (not w['strong']) or w['strong'] in K.kozos.nyelvtani
            if m:
                m['nyelv'] = aramai.get(m['xml_id'], 'H')
                m['morf_hu'] = morf_dekodol(K.kozos.morf_kulcs, m['morf'], m['nyelv'])[0] if m['morf'] else ''
        return th
    return K.memo('heber_csempek', f)


def _f_heber_csempe(K):
    return _heber_csempek(K) or None


def _heber_szocsoportok(th):
    """F231 (#30, F233 2. pont): a csempék írott szavanként (`szocsoport.heber_csoport`: a Macula szóazonosítója, ennek híján a
    JOHD-validáció tartalék szabálya a TAHOT-kiejtésből): [[csempe-index, ...], ...] a vers sorrendjében."""
    tok = [{'s': w['strong'] or '', 'w': szocsoport.macula_szo((w.get('macula') or {}).get('xml_id'))} for w in th]
    g = szocsoport.heber_csoport(tok, [w['atiras'] or '' for w in th]) if th else []
    ki = []
    for i, c in enumerate(g):
        if ki and g[i - 1] == c:
            ki[-1].append(i)
        else:
            ki.append([i])
    return ki


def _r_heber_csempe(th, K):
    ki = Markup('')
    csoport = {i: cs for cs in _heber_szocsoportok(th) for i in cs}
    for n, w in enumerate(th):
        cs = csoport.get(n, [n])
        if len(cs) > 1 and n == cs[0]:
            # a keret nyitása: az egész írott szó és a kiejtése (a TAHOT a kiejtést az írott szóhoz adja, a csempén nem ismétlődik)
            egesz = ''.join((th[i]['heber'] or '').rstrip('/') for i in cs)
            kiejt = ''.join(th[i]['atiras'] or '' for i in cs)
            ki += Markup('<div class="he-szocsoport" title="%s"><p class="he-szocsoport-fej"><span class="he" lang="he">%s</span>'
                         '<span class="at">%s</span></p><div class="he-szocsoport-csempek">') % (F('csempe.szocsoport_sugo', db=len(cs)), egesz, kiejt)
        m = w.get('macula') or {}
        mf = m.get('morf_hu') or m.get('szofaj') or ''
        cim = ('Nyelvtani elem (prefixum, névelő, tárgyjelölő): nincs szó-lapja' if w['nyelvtani'] else '%s szó-lapja' % w['strong']) + (' · morfológia: %s' % m['morf'] if m.get('morf') else '')
        fo = Markup('<span class="he" lang="he">%s</span><span class="at">%s</span><span class="gl">%s</span><span class="st">%s</span>%s') % (
            w['heber'], '' if len(cs) > 1 else (w['atiras'] or ''), w['tukor'] or '', w['strong'] or '',
            Markup('<span class="mf">%s</span>') % mf if mf else '')
        if not w['nyelvtani']:
            fo = Markup('<a class="he-fo" href="%s" title="%s">%s</a>') % (_ctx_href(K, w['strong']), cim, fo)
        else:
            fo = Markup('<span class="he-fo" title="%s">%s</span>') % (cim, fo)
        if m.get('lxx'):
            if m.get('lxx_strong'):
                lx = Markup('<a class="lx kat" lang="grc" href="%s" title="%s görög szó-lapja">%s</a>') % (_ctx_href(K, m['lxx_strong']), m['lxx_strong'], m['lxx'])
            else:
                lx = Markup('<span class="lx" lang="grc" title="nincs Strong-szám">%s</span>') % m['lxx']
        else:
            lx = Markup('<span class="lx ures">LXX: —</span>')
        ki += Markup('<div class="he-szo%s" data-strong="%s">%s%s</div>') % (' nyelvtani' if w['nyelvtani'] else '', w['strong'] or '', fo, lx)
        if len(cs) > 1 and n == cs[-1]:
            ki += Markup('</div></div>')
    return Markup('<p class="megj">Jobbról balra. Szavanként: átírás, angol tükörfordítás, Strong-szám, igealak (magyarul), alul a görög LXX-megfelelő (kattintható). '
                  'Szaggatott keret: nyelvtani elem, nincs szó-lapja.</p><div class="heber-sor" lang="he" dir="rtl">%s</div>') % ki


def _f_lxx_csempe(K):
    return q.lxx_szavak_sorrendben(K.con, K.ig) or None


def _r_lxx_csempe(d, K):
    cs = Markup('').join(
        (Markup('<a class="gk" href="%s" data-strong="%s" title="%s · %s · kattintásra görög szó-lap"><span class="gr" lang="grc">%s</span><small>%s</small></a>') % (
            _ctx_href(K, x['strong']), x['strong'], x['lemma'] or '', x['morf'] or '', x['szoalak'], x['strong'])
         if x['strong'] else
         Markup('<span class="nincs-st" title="%s · %s"><span class="gr" lang="grc">%s</span><small>nincs Strong</small></span>') % (x['lemma'] or '', x['morf'] or '', x['szoalak']))
        for x in d)
    return Markup('<p class="megj">A keretes, aláhúzott görög szavakra kattintva megnyílik a görög szó-lap (jelentés, újszövetségi előfordulások, héber háttér). '
                  'A szó alatt a Strong-szám; „nincs Strong”: a szónak nincs újszövetségi Strong-száma.</p><div class="lxx-sor" lang="grc">%s</div>') % cs


# --- „Ebben a versben”: a szó-lap vers-kontextusos blokkja (a pilot `ebbenAVersben`)
def _f_ebben(K):
    if not K.ig or not K.strong or K.strong[0] != 'H':
        return None
    talalat = [w for w in _heber_csempek(K) if w['strong'] == K.strong]
    ubs, lat = [], set()
    hu = None
    for st, lex, dom, df, gl in q.ubs_dbh(K.con, K.ig):
        if st == K.strong and lex not in lat:
            lat.add(lex)
            if hu is None:
                # F213: a magyar UBS DBH-fordítás, mint a teljes UBS-blokkban (`q.ubs_dbh_szo`); a `szo.ubs_dbh` szintjét követi
                hu = q.ubs_dbh_hu(K.con, K.strong) if getattr(K, 'ubs_hu_ok', True) else {}
            ubs.append((dom, df, gl, q.ubs_tisztit(hu.get((lex, 'definicio_hu'), '')), q.ubs_tisztit(hu.get((lex, 'glosszak_hu'), ''))))
    par = q.hu_par_szavak(K.con, K.ig)
    szofaj = q.szofajok(K.con, {p[2] for _, (hu, ps) in par.items() for p in ps})
    karoli = None
    for hs, (hu, ps) in sorted(par.items()):
        fo = q.fo_lista(ps, K.kozos.nyelvtani, szofaj)
        if fo and (fo[0][0] == K.strong or any(x[0] == K.strong for x in fo[1:])):
            karoli = (hu, fo)
            break
    sz = q.strong_szotar(K.con, K.strong) if getattr(K, 'szotar_ok', True) else None
    # F213: az UBS angol glosszáinak magyarja a szó glossza-fordításaiból (pontos angol egyezés), a glossza forrásblokkja szerint
    gl_hu = q.glosszak_heber_hu_angol(K.con, K.strong) if (ubs and getattr(K, 'glossza_ok', True)) else {}
    return {'talalat': talalat, 'ubs': ubs, 'karoli': karoli, 'glossza': _glossza_hu(K), 'glossza_en': (sz or ('',) * 4)[3], 'gl_hu': gl_hu}


def _r_ebben(d, K):
    if not d['talalat']:
        return Markup('<p class="megj">A szó nem fordul elő a %s versben.</p>') % K.ig
    w = d['talalat'][0]
    m = w.get('macula') or {}
    ki = Markup('<p class="megj">Vers: %s</p>') % K.ig
    if d['karoli']:
        hu, fo = d['karoli']
        sor = Markup('Károli itt: „%s”') % hu
        if len(fo) > 1:
            lem = K.kozos_szotar([x[0] for x in fo])
            reszek = []
            for st, bz in fo:
                lemma = _heb((lem.get(st) or (st,))[0] or st)
                cim = Markup('<b>%s</b>') % lemma if st == K.strong else Markup('<a href="%s">%s</a>') % (_ctx_href(K, st), lemma)
                reszek.append(Markup('%s (%s)') % (cim, st))
            sor += Markup(' — ') + F('ebben.tobb_heber') + Markup(' ') + Markup(' + ').join(reszek)
        p, sugo = par_pontossag(K, 'magas' if all(b == 'magas' for _s, b in fo) else (fo[0][1] if fo else ''))
        if p:
            sor += Markup(' <span class="megj" title="%s">(%s)</span>') % (sugo, F('ebben.pontossag', p=p))
        ki += Markup('<p class="megj karoli-itt">%s</p>') % sor
    if m.get('morf'):
        ki += Markup('<p class="megj alak">Alak: %s (%s) · %s (%s)</p>') % (_heb(w['heber']), w['atiras'] or '', m.get('morf_hu') or m.get('szofaj') or '', m['morf'])
    if m.get('lxx'):
        if m.get('lxx_strong'):
            lx = Markup('<a class="gk" lang="grc" href="%s">%s</a>') % (_ctx_href(K, m['lxx_strong']), m['lxx'])
        else:
            lx = _gor(m['lxx'])
        ki += Markup('<p class="megj">Görögül ebben a versben (LXX): %s%s</p>') % (lx, Markup(' · %s') % m['lxx_strong'] if m.get('lxx_strong') else '')
    if d.get('glossza') or d.get('glossza_en'):
        # F213: a szó glosszája magyarul (DT-F213a), mellette az angol eredeti
        ki += Markup('<p class="megj glossza-sor">Glossza: %s</p>') % _hu_en(d.get('glossza'), d.get('glossza_en'))
    if d['ubs']:
        for dom, df, gl, df_hu, gl_hu in d['ubs']:
            if df_hu or gl_hu:
                # F213: a magyar UBS DBH-fordítás elöl, az angol eredeti mellette (a teljes UBS-blokk szabálya)
                ki += Markup('<div class="ubs"><span class="dom">%s</span> <span class="def">%s</span> <span class="gl">Glosszák: %s</span>'
                             '<span class="angol-kis" lang="en">%s · %s</span></div>') % (dom or '', df_hu or df or '', gl_hu or gl or '', df or '', gl or '')
            else:
                gl_hu = '; '.join(d['gl_hu'][g] for g in re.split(r'\s*[;,]\s*', gl or '') if g in d.get('gl_hu', {}))
                ki += Markup('<div class="ubs"><span class="dom">%s</span> <span class="def" lang="en">%s</span> <span class="gl">Glosszák: %s</span>'
                             '<span class="megj">A UBS-jelentés magyar fordítása ehhez a szóhoz még nincs.</span></div>') % (dom or '', df or '', _hu_en(gl_hu, gl))
    else:
        ki += Markup('<p class="megj">A UBS-szótár ehhez az előforduláshoz nem ad jelentés-besorolást.</p>')
    return ki


def _f_ubs(K):
    return q.ubs_dbh(K.con, K.ig)


def _r_ubs(d, K):
    return _tabla(['Strong', 'Azonosító', 'Domén', 'Rövid definíció', 'Glosszák'], [[strong_link(K, st), lex, dom or '', df or '', gl or ''] for st, lex, dom, df, gl in d])


# ---------------------------------------------------------------------------------------------------------------------
# héber szó-lap blokkok: K.strong
# ---------------------------------------------------------------------------------------------------------------------
def _f_szotar(K):
    sz = q.strong_szotar(K.con, K.strong)
    return (sz, _glossza_hu(K)) if sz else sz


def _glossza_hu(K):
    """F213: a szó magyar glosszája (DT-F213a: héber szónál a `glosszak_heber_hu` fő sora, görögnél a TBESG-glossza fordítása), ha a
    lap a forrásblokkját mutathatja (`K.glossza_ok`); '' ha nincs."""
    if not getattr(K, 'glossza_ok', True) or not getattr(K, 'strong', None):
        return ''
    def f():
        if K.strong[:1] == 'G':
            return q.glossza_gorog_hu(K.con, K.strong)
        g = q.glossza_heber_hu(K.con, K.strong)
        return g[0] if g else ''
    return K.memo('glossza_hu', f)


def _hu_en(hu, en):
    """F213: magyar elöl, mellette kisebben az angol eredeti; magyar híján az angol. (Az F231 #58 súgóba vitte az angolt; F231.17:
    a main szerint visszaállítva, a szerkesztő szabálya: ami a main-en látszott, az látsszon.)"""
    if hu and en:
        return Markup('%s <span class="angol-kis" lang="en">%s</span>') % (hu, en)
    return escape(hu or en or '')


def _r_szotar(d, K):
    (szoto, kiej, szofaj, jel, gyok), _hu = d
    return _tabla(['Szótő', 'Kiejtés', 'Szófaj', 'Rövid jelentés', 'Gyök / származtatás'], [[_heb(szoto) if K.strong[0] == 'H' else _gor(szoto), kiej or '', szofaj or '', _hu_en(_glossza_hu(K), jel), gyok or '']])


def _f_elofordulas(K):
    db, kony = q.elofordulas(K.con, K.strong)
    return (db, kony) if db else None


def _r_elofordulas(d, K):
    return Markup('<p><b>%d</b> előfordulás, <b>%d</b> könyvben.</p>') % d


def _f_karoli_alakok(K):
    ossz, magas, top = q.karoli_alakok(K.con, K.strong)
    return (ossz, magas, top) if ossz else None


# A két modell egyezése (a `bizonyossag` mező) nem minősítés; a minősítés a mért pontosság (felhasználói döntés, 2026-11-14).
# A szám egyetlen forrása a `konfig/karoli_pontossag.toml` (proveniencia-sorral; a #172 mérőtáblájából).
def _karoli_pontossag_betolt(nev='karoli_pontossag.toml'):
    import tomllib
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'konfig', nev), 'rb') as f:
        m = tomllib.load(f)['parositas']
    for k in ('p', 'ci_also', 'ci_felso', 'minta', 'datum', 'leiras', 'proveniencia'):
        if k not in m:
            raise ValueError('konfig/%s: hiányzó mező: %s' % (nev, k))
    return m


KAROLI_PONTOSSAG = _karoli_pontossag_betolt()


def _karoli_retegek_betolt(nev='karoli_pontossag.toml'):
    import tomllib
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'konfig', nev), 'rb') as f:
        m = tomllib.load(f)
    reteg = {k: v for k, v in m['reteg'].items() if isinstance(v, dict)}
    konyv = {sl: cs for cs, lista in m['csoport'].items() for sl in lista}
    return reteg, konyv, m['reteg']['proveniencia']


KAROLI_RETEG, KAROLI_RETEG_KONYV, KAROLI_RETEG_PROV = _karoli_retegek_betolt()


def par_pontossag(K, bz, ig=None):
    """F231 (#38, N-F175d, DT860): a pár könyvcsoportjának mért pontossága olvasói alakban („99% (Mózes öt könyve)”) és a súgója; a
    Mózes-rétegben a mérés szerint a „magas” egyezésű pár a saját rétegének számát kapja. ('', '') ha a könyv nem azonosítható."""
    kk = (ig or K.ig or '').rpartition(' ')[0]
    cs = KAROLI_RETEG_KONYV.get(K.kozos.slug.get(kk, ''))
    if not cs:
        return '', ''
    r = KAROLI_RETEG[cs + '_magas' if cs + '_magas' in KAROLI_RETEG and bz == 'magas' else cs]
    szam = lambda x: ('%.1f' % (100 * x)).replace('.', ',').replace(',0', '')
    return (F('par.pontossag', p=szam(r['p']), csoport=r['cimke']),
            F('par.pontossag_sugo', also=szam(r['also']), felso=szam(r['felso']), prov=KAROLI_RETEG_PROV))
KAROLI_MERT_PONTOSSAG = 'A párosítás mért pontossága %d%%.' % round(100 * KAROLI_PONTOSSAG['p'])


def _r_karoli_alakok(d, K):
    ossz, _, top = d
    p = KAROLI_PONTOSSAG
    ki = Markup('<p>%s <span title="%s">%s</span></p>') % (
        F('karoli.osszes', n=ossz), F('karoli.pontossag_sugo', leiras=p['leiras'], p=('%.2f%%' % (100 * p['p'])).replace('.', ','),
                                      also=('%.2f' % (100 * p['ci_also'])).replace('.', ','),
                                      felso=('%.2f' % (100 * p['ci_felso'])).replace('.', ','), prov=p['proveniencia']),
        KAROLI_MERT_PONTOSSAG)
    # F231 (#57): arányos sáv (<meter>; a CSP inline stílust nem enged) az alakok darabszámához (a legnagyobbhoz mérve); a könyvek felsorolása csak akkor, ha nem mind párosított
    leg = max((n for _a, n in top), default=0) or 1
    ki += _tabla([F('karoli.alak'), F('karoli.darab')], [[a, Markup('<meter class="sav" min="0" max="%d" value="%d"></meter> %d') % (leg, n, n)]
                                                         for a, n in top])
    kv = K.kozos.karoli_strong_konyvek
    if len(kv) >= len(K.kozos.konyvek):
        return ki + Markup('<p class="megj">%s</p>') % F('karoli.mind', n=len(kv))
    nevek = ', '.join(K.kozos.konyv_nev.get(k, k) for k in kv) if hasattr(K.kozos, 'konyv_nev') else ', '.join(kv)
    return ki + Markup('<p class="megj">%s</p>') % F('karoli.resz', n=len(kv), konyvek=nevek)


def _bdb_adat(K):
    """A BDB-szócikk angol és magyar szövege (és az alias). A magyar fordítást (`forditasok`) csak akkor olvassa, ha a lap `magyar_ok`
    (a `szo.bdb_apparatus` blokk, amely a magyar BDB-t is hordozza, szint és kiadás szerint látható): tiltott magyar BDB-t sem a szó-lap, sem a számláló nem olvas."""
    def f():
        mo = getattr(K, 'magyar_ok', True)
        en, hu = q.bdb_angol(K.con, K.strong), (q.bdb_magyar(K.con, K.strong) if mo else None)
        alias = None
        if not hu and not en:
            a = q.bdb_alias(K.con, K.strong)
            if a:
                en2, hu2 = q.bdb_angol(K.con, a[0]), (q.bdb_magyar(K.con, a[0]) if mo else None)
                if hu2 or en2:
                    alias, en, hu = {'tabla_strong': a[0], 'bdb_id': a[1], 'hasonlosag': a[2]}, en2, hu2
        return {'en': en, 'hu': hu, 'alias': alias}
    return K.memo('bdb', f)


def _bdb_cimszo(K):
    """(„lemma (kiejtés)”, a lemma alapbetűje) a BDB-rövidítések feloldásához: a szócikk Strongjának (alias esetén a tábla-Strongnak)
    TBESH-lemmája, a jóváhagyott héber kiejtéssel (kiejtés-szabály: ha nincs, csak a lemma); ('', ''), ha nincs TBESH-sor."""
    def f():
        d = _bdb_adat(K)
        r = q.tbesh_lemma(K.con, d['alias']['tabla_strong'] if d['alias'] else K.strong)
        if not r:
            return '', ''
        return bdb_rovidites.cimszo_alak(r[0], bdb_rovidites.heber_kiejtes(*r)), bdb_rovidites.alapbetu(r[0])
    return K.memo('bdb_cimszo', f)


_CIMKE_RE = re.compile(r'(<[^>]*>)')


def _heber_sorrend(t, strong):
    """A kártya héber javítása a rövidítőjel áthelyezése előtt: a Biblia által igazolt sorrend-csere a forrás alakján, utána a
    pe/mem és rés/dálet betűjavítás MÉG a rafe-maqqéf feloldása előtt (a javítótábla kulcsa a rafés forrásalak: `אֶתמִּֿיהָ`;
    a feloldás után `אֶת־מִּיהָ` két token, és nem illeszkedik: H0127 4Móz 16:30, F231 #20), végül a közös
    `heber_sorrend_javit` (maqqéf, betűjavítás; a sorrend-csere másodszor már nem talál)."""
    t = bdb_rovidites.betu_javit(bdb_rovidites._sorrend_csere(t, strong), strong)
    return bdb_rovidites.heber_sorrend_javit(t, strong)


def _rovidites(K, html, magyar=False):
    """A BDB egybetűs rövidítései (׳י → י׳) <abbr class="rovidites">-ként a kész, escape-elt blokk-HTML szövegrészeiben (N-F131x; a jelölő
    közös a lexikon-generátorral: `eszkozok/bdb_rovidites.py`). A címkék (és attribútumaik) érintetlenek; a jelölő csak héber betűt és
    geres jelet fog meg, a cím escape-elve kerül be, így injekció nem lehet. `tabindex`: érintésre, fókuszra is megjelenik a feloldás;
    hivatkozáson (a vázlat <a>-ján) belül nincs, ott a koppintás a hivatkozásé, a feloldás a `title`. `magyar`: a blokk a magyar
    fordítást mutatja (a torz átírás magyar alakja, B3)."""
    cimszo, kezdo = _bdb_cimszo(K)
    d = _bdb_adat(K)
    alias = d.get('alias') if isinstance(d, dict) else None
    strong = alias['tabla_strong'] if alias else getattr(K, 'strong', '')
    # DT-F131z: a Biblia által igazolt héber sorrend-javítás (szövegrészenként), majd a futam utáni szám izolálása (LRM);
    # előtte a digitalizálásban elveszett zárójel és a torz átírás (F123.GENKOR, B3)
    reszek = _CIMKE_RE.split(str(html))
    # F231 (#20, N176): a pe/mem betűjavítás a maqqef-feloldás ELŐTT is lefut (a rafe-maqqéffel egy tokenben álló forrásalakra); a
    # közös `heber_sorrend_javit` változatlan, a második futás idempotens
    html = bdb_rovidites.izolal(''.join(r if i % 2 else bdb_rovidites.heber_sorrend_javit(
                                            bdb_rovidites.betu_javit(bdb_rovidites.atiras_javit(bdb_rovidites.zarojel_javit(r, strong), strong,
                                                                                                magyar=magyar), strong), strong)
                                        for i, r in enumerate(reszek)))
    ki, linkben = [], False
    for i, r in enumerate(_CIMKE_RE.split(html)):
        if i % 2:
            linkben = (r.startswith('<a ') or r == '<a>') or (linkben and r != '</a>')
            ki.append(r)
        else:
            ki.append(_GYAKORISAG_RE.sub(_GYAKORISAG_HTML, bdb_rovidites.jelol(r, cimszo, kezdo, cim_esc=lambda s: str(escape(s)),
                                                                            attr='' if linkben else ' tabindex="0"')))
    return Markup(szokartya_szoveg.tudosjel_html(''.join(ki)))     # F231 (#6): a „^” felső indexe


# F104 (HAMART-001 F10 (5)): a BDB gyakoriságszáma a forrásban alsó index (<sub>), az átalakított szövegben `_226` a héber szó
# után (a magyar fordításban a szófaj után is: „főnév_79”): a lapon újra alsó index, súgóval; az aláhúzásjel nem jelenik meg
_GYAKORISAG_RE = re.compile(r'(?<=[^\s_])_(\d+)(?!\d)')
_GYAKORISAG_HTML = r'<sub title="a szó előfordulásainak száma a BDB szerint">\1</sub>'
# a BDB-sor eleje a forrásfájl kulcsa (Strong-szám és STEP-átírás: „H7451. ra ' ”), nem a szócikk szövege; a projekt kiejtése
# nem ez (kiejtés-szabály), ezért a nyers blokkban nem áll (a Strong-szám a lap címében van)
_SOR_KULCS_RE = re.compile(r"^H\d+\.\s+\S+(?:\s')?\s+")


def _sor_kulcs_nelkul(s):
    return _SOR_KULCS_RE.sub('', s or '', count=1)


def _alias_megj(a):
    """F104 (HAMART-001 F10 (3)): olvasói alakban — a belső BDB-azonosító és a párosító tábla neve nem jelenik meg."""
    return Markup('<p class="megj">A BDB ezt a szócikket a(z) %s Strong-szám alatt tartja (gépi párosítás, szöveghasonlóság: %s).</p>') % (a['tabla_strong'], a['hasonlosag'])


def _fej_elemzes(cim, szoveg):
    """A címszó fejének elemzése (alapjelentés, szófaj, nyelvi háttér, alakok) a szeletelő fej-elemzőjével (`bdb_szelet._egy`):
    ez a fej szövegének bontása, nem a tagolás (F33). A címsor („H2403. chatta'ah”) a fej elé kerül, ha a szöveg nem azzal nyílik."""
    if not szoveg:
        return {}
    t = szoveg if re.match(r'^H\d+\.\s', szoveg) else ('%s %s' % (cim, szoveg) if cim else 'H0000. - ' + szoveg)
    return bdb_szelet._egy(t) or {}


def _ref_szam(t):
    return len(bdb_szelet.REF.findall(t or ''))


_SOR_VEGI_REF = re.compile(r'\s+(?:\d?[A-Za-z]{1,8}\.?\s+)?\d+:\d+.*$')


def _alap_jelentes(alap):
    """A fejléc alapjelentése a szakasztábla `alap` szövegéből: a közös `bdb_szelet.alap_jelentes`, de a jelentés után álló igehely-hivatkozás
    előtt levágva (H0559: „ige: kimondani, mondani Gen 3:17; Num …” → „ige: kimondani, mondani”). A levágás itt áll, nem a `bdb_szelet.py`-ban:
    annak kód-hash-e a generált `adat/bdb_vers_jelentes.tsv` fejében van (F207)."""
    if alap:
        fej = re.split(r';| — |\(', alap)[0]                    # a `bdb_szelet.alap_jelentes` első jelentés-sora
        if _SOR_VEGI_REF.search(fej):
            alap = _SOR_VEGI_REF.sub('', fej, count=1).strip() + alap[len(fej):]
    return bdb_szelet.alap_jelentes(alap)


_HIV_JAVITAS = None


def _hiv_javitasok():
    """F231 (#19): a BDB hivatkozás-javításai (`adat/bdb_forras_javitas.tsv`, `hivatkozas` / `javitva`, 412 sor): {Strong: [(sorszám,
    hányadik egész-token előfordulás, forrás alak, javított alak)]}. A szakasztábla (a nyers JSON) ezeket nem tartalmazza, ezért a
    kártya angol eredetije javítás nélkül a régi alakot mutatná."""
    global _HIV_JAVITAS
    if _HIV_JAVITAS is None:
        ki = defaultdict(list)
        with open(bdb_rovidites.JAVITAS_UT, encoding='utf-8') as f:
            fej = None
            for sor in f:
                if sor.startswith('#'):
                    continue
                m = sor.rstrip('\n').split('\t')
                if fej is None:
                    fej = m
                    continue
                d = dict(zip(fej, m))
                if d.get('hiba') == 'hivatkozas' and d.get('allapot') == 'javitva':
                    ki[d['strong']].append((d['sorszam'], int(d['elofordulas']), d['forras_alak'], d['javitott_alak']))
        _HIV_JAVITAS = dict(ki)
    return _HIV_JAVITAS


def bdb_hiv_javit(sorok, strong):
    """A szakasztábla soraira a hivatkozás-javítások (a `bdb_jelolt/forras_javit.py` `strong_nezet` szabálya: a sorok `jel` + `szoveg`
    alakja egy szóközzel összefűzve; az `elofordulas` a forrás alak hányadik egész-token előfordulása ebben). Csak ott cserél, ahol a
    hely a megadott sorba esik és a forrás alak ott áll; a sorokat másolja. (új sorok, alkalmazott, kihagyott)."""
    jav = _hiv_javitasok().get(strong)
    if not jav:
        return sorok, 0, 0
    sorok = [dict(r) for r in sorok]
    darabok, hatar, p = [], [], 0
    for x in sorok:
        t = ' '.join(y for y in (x.get('jel') or '', x.get('szoveg') or '') if y)
        if not t:
            continue
        if darabok:
            p += 1
        hatar.append((p, p + len(t), x))
        darabok.append(t)
        p += len(t)
    nezet = ' '.join(darabok)
    cserek, kihagy = defaultdict(list), 0
    for sorszam, hanyadik, regi, uj in jav:
        poz = [m.start() for m in re.finditer(r'(?<!\S)' + re.escape(regi) + r'(?!\S)', nezet)]
        if hanyadik < 1 or hanyadik > len(poz):
            kihagy += 1
            continue
        hol = poz[hanyadik - 1]
        sor = next(((a, x) for a, b, x in hatar if a <= hol < b), None)
        if not sor or str(sor[1].get('sorszam')) != str(sorszam):
            kihagy += 1
            continue
        a, x = sor
        off = hol - a - (len(x['jel']) + 1 if x.get('jel') else 0)
        if off < 0 or (x.get('szoveg') or '')[off:off + len(regi)] != regi:
            kihagy += 1
            continue
        cserek[id(x)].append((off, regi, uj, x))
    db = 0
    for lista in cserek.values():
        x = lista[0][3]
        t = x['szoveg']
        for off, regi, uj, _x in sorted(lista, key=lambda c: -c[0]):
            t = t[:off] + uj + t[off + len(regi):]
            db += 1
        x['szoveg'] = t
    return sorok, db, kihagy


def _bdb_bontas(K):
    """A BDB-szócikk tagolása a szakasztáblából (F182, F33; SEMA 2.30): a `bdb_tagolas.szeletelo_alak` fája — ugyanaz a tábla, amelyből
    a 2.29 jelentéspontja (DT726) és a lexikon-generátor 4.2-es kártyája épül (egy szabály, egy hely). A csomópont szövege a magyar bontás
    (`bdb_szakasz_hu`), ha a lap magyar BDB-t mutathat és van, különben az angol eredeti. None, ha nincs szócikk vagy szakasztábla."""
    def f():
        d = _bdb_adat(K)
        if not (d['hu'] or d['en']):
            return None
        forras_strong = d['alias']['tabla_strong'] if d['alias'] else K.strong
        sorok = q.bdb_szakasz_sorok(K.con, forras_strong)
        if not sorok:
            return None
        sorok = bdb_hiv_javit(sorok, forras_strong)[0]       # F231 (#19): a hivatkozás-javítások az angol szövegben is
        hu_sorok = (q.bdb_szakasz_hu_sorok(K.con, forras_strong) or {}) if d['hu'] else {}
        hu = bool(d['hu']) and any(r.get('szoveg_hu') for r in hu_sorok.values())
        cim = next((r['szoveg'] for r in sorok if r.get('utvonal') == 'cim'), '')
        appar = bdb_tagolas.szeletelo_alak(sorok, hu_sorok, 'hu' if hu else 'en', lambda t: _fej_elemzes(cim, t), _ref_szam)
        if not appar:
            return None
        return {'appar': appar, 'hu': hu, 'meta': q.bdb_magyar_meta(K.con, forras_strong) if hu else None, 'alias': d['alias'],
                'alap': _alap_jelentes(bdb_szokartya.alap_nemi_tanu(appar['alap'])) if hu and appar.get('alap') else None,
                'sorok': sorok, 'cim': cim}
    return K.memo('bdb_bontas', f)


_ALAP_SUGO = {
    'glossza': 'a szó magyar glosszája (a STEPBible rövid glosszájának magyar fordítása)',
    'bdb': 'gépi tisztítás: a magyar BDB-fejsorból a héber betűk, hivatkozások és szófaji szavak kivéve',
    'angol': 'angol: magyar glossza és magyar szótári sor híján a Strong-szótár (görög szónál a TBESG) szava',
}


def _bdb_alap(K):
    """A magyar BDB-fejsor alapjelentése, vagy None (F213: a nemi tanú igehelye nem vágja le a jelentést, és csak szófajból álló
    eredmény nem fogadható el: H1242 „főnév hímnemű^2Móz 10:13 reggel” → „reggel”)."""
    b = _bdb_bontas(K)
    al = b['alap'] if b and b['hu'] else None
    if not al or not al.get('szoveg') or bdb_szokartya.csak_szofaj(al['szoveg']):
        return None
    return al


def alapjelentes(K, magyar_ok=True, angol_ok=True, glossza_ok=True):
    """A szó-lap fejlécének alapjelentése, a DT-F213a tartalék-sorrendjében (a felhasználó, 2026-11-12: „Igen, B (glossza)”; a DT-F76f
    helyett): (1) a magyar glossza (héber: `glosszak_heber_hu` fő sora; görög: a TBESG-glossza magyar fordítása); (2) héber szónál a
    magyar BDB-fejsor gépi tisztítása; (3) az angol (Strong-szótár, ill. TBESG). {'szoveg', 'nyelv', 'forras', 'sugo'} vagy None.
    `magyar_ok`/`angol_ok`/`glossza_ok`: a hívó (OldalGyar) a blokk-szintű kiadási és hozzáférési szűrésen átengedte-e a magyar BDB-t,
    a Strong-szótárat (görögnél a TBESG-t), illetve a glossza forrásblokkját (`szo.tbesh` / `szo.tbesg`); tiltott forrást nem olvas."""
    def ki(szoveg, nyelv, forras):
        return {'szoveg': szoveg, 'nyelv': nyelv, 'forras': forras, 'sugo': _ALAP_SUGO[forras]}
    if K.strong[:1] == 'G':
        hu = q.glossza_gorog_hu(K.con, K.strong) if glossza_ok else ''
        if hu:
            return ki(hu, 'hu', 'glossza')
        tb = q.tbesg(K.con, K.strong) if angol_ok else None
        return ki(tb[2], 'en', 'angol') if tb and tb[2] else None
    g = q.glossza_heber_hu(K.con, K.strong) if glossza_ok else None
    if g:
        return ki(g[0], 'hu', 'glossza')
    al = _bdb_alap(K) if magyar_ok else None
    if al:
        return ki(al['szoveg'], 'hu', 'bdb')
    if not angol_ok:
        return None
    sz = q.strong_szotar(K.con, K.strong)
    return ki(sz[3], 'en', 'angol') if sz and sz[3] else None


_HIVATKOZAS_SUGO = ('a BDB ennél a jelentésnél kiírt igehely-hivatkozásainak gépi száma (minden „fejezet:vers” alak), '
                    'nem a szó előfordulásainak száma: a „vö.” helyek beleszámítanak, az „és máshol” nem')


def _helyek(n):
    return Markup('<span class="helyek" title="%s">%s hivatkozás</span>') % (_HIVATKOZAS_SUGO, n) if n else Markup('')


def _rovid(s, n):
    s = s or ''
    return s if len(s) <= n else re.sub(r'\s+\S*$', '', s[:n]) + ' …'


# A BDB rövidítéseinek jelmagyarázata (konfig/bdb_jelek.tsv, kézi összeállítás): a jelentések szövegében <abbr>-ral jelölve, a blokk végén
# a szócikkben előforduló jelek listája. A forrásjelek (J, E, P …) csak zárójelben („(J)”, „(mind P)”, „(mindkettő J E)”) jelölők.
def _bdb_jelek_betolt():
    ut = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'konfig', 'bdb_jelek.tsv')
    jelek, fej = {}, None
    with open(ut, encoding='utf-8') as f:
        for sor in f:
            sor = sor.rstrip('\n')
            if not sor or sor.startswith('#'):
                continue
            mezok = sor.split('\t')
            if fej is None:
                fej = mezok
                continue
            d = dict(zip(fej, mezok))
            jelek[d['jel']] = (d['feloldas'], d['csoport'], d.get('olvasoi') or d['jel'])     # F231 (#6): a látható olvasói alak
    return jelek


BDB_JELEK = _bdb_jelek_betolt()
_FORRASJEL = sorted((j for j, (_, cs, _o) in BDB_JELEK.items() if cs == 'forrásjel'), key=len, reverse=True)
_SZOJEL = sorted((j for j, (_, cs, _o) in BDB_JELEK.items() if cs != 'forrásjel'), key=len, reverse=True)
# A jel-felismerés szabálya a lapgenben áll (`lapgen.bemenet.kartya`: `_nem_jel`, `_MU_JEL`, `_HEBER_BLOKKOK`); ide csak a határ-minta kerül:
# a „^” utáni mű-sigla nem jel, és a héber határ csak a két héber blokk (a ⅏ U+214F nem héber karakter).
_HATAR = r'\w' + ''.join('%s-%s' % ab for ab in _KARTYA._HEBER_BLOKKOK)
_SZOJEL_RE = re.compile(r'(?<![%s%s])(%s)(?![%s])' % (_HATAR, re.escape(_KARTYA._MU_JEL), '|'.join(re.escape(j) for j in _SZOJEL), _HATAR))
_FJ = '|'.join(re.escape(j) for j in _FORRASJEL)
_FORRAS_ZAROJEL_RE = re.compile(r'\(((?:(?:mind|mindkettő|mindhárom)\s+)?(?:%s)(?:\s+(?:%s))*)\)' % (_FJ, _FJ))
_FORRAS_BETU_RE = re.compile(r'(?<![\w])(%s)(?![\w])' % _FJ)


def _abbr(jel):
    return Markup('<abbr title="%s">%s</abbr>') % (BDB_JELEK[jel][0], BDB_JELEK[jel][2])


def _jeles(szoveg, talalt=None):
    """A szöveg escape-elve, a jelmagyarázat jelei <abbr>-ral; a `talalt` halmazba gyűjti a megjelölt jeleket."""
    ki, poz = [], 0
    s = szoveg or ''
    for m in _FORRAS_ZAROJEL_RE.finditer(s):
        ki.append(_jeles_szojel(s[poz:m.start()], talalt))
        belso = Markup('')
        bp = 0
        for b in _FORRAS_BETU_RE.finditer(m.group(1)):
            belso += escape(m.group(1)[bp:b.start()]) + _abbr(b.group(1))
            if talalt is not None:
                talalt.add(b.group(1))
            bp = b.end()
        ki.append(Markup('(') + belso + escape(m.group(1)[bp:]) + Markup(')'))
        poz = m.end()
    ki.append(_jeles_szojel(s[poz:], talalt))
    return Markup('').join(ki)


def _jeles_szojel(s, talalt):
    ki, poz = Markup(''), 0
    for m in _SZOJEL_RE.finditer(s):
        if _KARTYA._nem_jel(m.group(1), s, m):
            continue
        ki += escape(s[poz:m.start()]) + _abbr(m.group(1))
        if talalt is not None:
            talalt.add(m.group(1))
        poz = m.end()
    return ki + escape(s[poz:])


def _jelmagyarazat_html(talalt):
    if not talalt:
        return Markup('')
    rend = {'forrásjel': 0, 'szövegtanú': 1, 'rövidítés': 2, 'szerző': 3}
    sorok = sorted(talalt, key=lambda j: (rend.get(BDB_JELEK[j][1], 9), j))
    return Markup('<dl class="jelmagyarazat">%s</dl><p class="megj">A feloldás nem a BDB része; csak a fenti jelentésekben előforduló '
                  'jelek. A szövegben a pontozottan aláhúzott jelre mutatva is megjelenik.</p>') % Markup('').join(
        Markup('<dt>%s</dt><dd>%s</dd>') % (BDB_JELEK[j][2], BDB_JELEK[j][0]) for j in sorok)


def _jel_id(elotag, ti, jel, al=''):
    return '%s-%d-%s%s' % (elotag, ti, jel or 'x', al)


# ---------------------------------------------------------------------------------------------------------------------
# F104 (FELADATOK #104, DT178): a vers -> jelentés tábla (`bdb_vers_jelentes`, SEMA 2.29) a BDB-blokkban. A szócikk mindig
# teljes; csak jelölés van. Erős („a BDB itt idézi”): a tábla szerinti pont, ahol a hivatkozás Károli-verse a lap verse;
# gyenge („vonatkozhat”): (a) a bizonytalan okkódú hivatkozás pontja, (b) idézet nélküli versnél az igetörzs szakasza,
# jelentéspont nélkül. Pontot nem tippelünk: ami a táblából nem köthető a megjelenített bontás csomópontjához, az csak a
# blokk elején, szövegesen áll.
# ---------------------------------------------------------------------------------------------------------------------
# a táblában maradó bizonytalan sorok okkódjai és a bizonytalan versfeloldás: az ilyen hivatkozás pontja csak gyenge jelölést kap;
# a halmaz és a szabály az `eszkozok/bdb_vj_szabaly.py`-ban áll, mert a lexikon-generátor 4.2-es kártyája is ezt használja (DT-F104e)
BIZONYTALAN_OK = bdb_vj_szabaly.BIZONYTALAN_OK
BIZONYTALAN_VERS = bdb_vj_szabaly.BIZONYTALAN_VERS

_HELYEK_PONTOS_SUGO = ('a BDB ennél a pontnál kiírt bibliai hivatkozásainak száma, feloldva és szűrve (a nem bibliai és a '
                       'kommentár-jelhez tapadt helyek nélkül); nem a szó előfordulásainak száma')
_REF_CV = re.compile(r'(?<![\d:])(\d{1,3}):(\d{1,3})(?:\s*[-–]\s*\d{1,3})?')
_REF_FOLYT = re.compile(r'\s*,\s*(\d{1,3})(?![\d:])(?:\s*[-–]\s*\d{1,3})?')
_REF_KONYV = re.compile(r'(?:[1-5]\s?)?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s$')
_SOR_CV = re.compile(r'(\d+):(\d+)')


_vj_bizonytalan = bdb_vj_szabaly.vj_bizonytalan      # a sor bizonytalanságának okai (olvasói szöveg); üres lista: biztos sor


# a pontos hivatkozásszám alapja (nem szűrt, feloldott bibliai hivatkozás): a szabály az `eszkozok/bdb_vj_szabaly.py`-ban áll, mert a
# lexikon-generátor 4.2-es kártyája is ezt használja (DT-F104d)
_vj_feloldott = bdb_vj_szabaly.vj_feloldott


def _sor_kulcs(r):
    m = _SOR_CV.search(r.get('mt_vers') or '') or _SOR_CV.search(r.get('nyers') or '')
    return (int(m.group(1)), int(m.group(2))) if m else None


_SZERZO_JEL = frozenset(j for j, (_f, cs, _o) in BDB_JELEK.items() if cs == 'szerző')


def _ref_tokenek(s):
    """[(kezdet, vég, (fejezet, vers))]: a szöveg igehely-alakjai — „fejezet:vers” (előtte a könyvnév, ha közvetlenül előtte áll)
    és a vesszős vers-folytatás („Bír 8:7, 16” → 8:16)."""
    ki = []
    for m in _REF_CV.finditer(s or ''):
        if ki and m.start() < ki[-1][1]:
            continue
        fej = int(m.group(1))
        k = _REF_KONYV.search(s[max(0, m.start() - 9):m.start()])
        if k and k.group(0).strip() in _SZERZO_JEL:
            k = None        # F231 (#7): a „Di 7:13” tudós-jelzés (Dillmann a kommentált helyhez), nem könyvnév: a jel <abbr>-t kap
        kezd = m.start() - (len(k.group(0)) if k else 0)
        ki.append((kezd, m.end(), (fej, int(m.group(2)))))
        p = m.end()
        while True:
            f = _REF_FOLYT.match(s, p)
            if not f:
                break
            ki.append((f.start(1), f.end(), (fej, int(f.group(1)))))
            p = f.end()
    return ki


def _torzs_kulcs(nev):
    """A törzsnév összevetési kulcsa: a BDB „Pi'el”, „Hiph`il” és a morfológiai kulcs „piel”, „hiphil” alakja egyezik."""
    return re.sub(r"[\s'`’ʼ]", '', nev or '').lower()


def _cimke(r):
    return r['szakasz'] + (bdb_szelet.RESZ_SEP + r['resz'] if r.get('resz') else '')


# F213: a motívumhely osztálya a hivatkozáson (a regiszter-őr a szótár-literál értékeit olvassa)
_MOT_OSZTALY = {'': ('',), 'szk-mot': (' szk-mot',), 'szk-mot2': (' szk-mot2',)}


class VersJelolo:
    """A megjelenített bontás csomópontjai a tábla kulcsával (szakasz-címke, útvonal) → DOM-azonosító, a sorok csomópontonként, a
    vers szerinti jelölés, és a szöveg hivatkozásainak linkelése. `sorok` None: a tábla nem érhető el (csak a gépi szám marad)."""

    def __init__(self, a, sorok, ig=None, slug=None, igetorzsek=None, motiv=None):
        self.a, self.ig, self.slug = a, ig, slug or {}
        self.motiv = motiv or {}     # F213: {Károli-vers: ('szk-mot' | 'szk-mot2', motívum-id)} — a motívum helyeinek kiemelése
        self.sorok = sorok
        self.fo = a['fej'].get('cimke', a['fej'].get('homonima', '')) or ''   # F33: a 2.29 címkéje (a kijelzés a homonima)
        self.csp, self.ketszer, self.szakasz_cimke, self.torzs_id = {}, set(), {}, {}
        self._bejar(self.fo, 'bdb', a['torzsek'])
        for k, x in enumerate(a.get('szakaszok') or []):
            self.szakasz_cimke[k] = bdb_tagolas.szakasz_cimke(x)   # F33: a 2.29 címkéje
            self._bejar(self.szakasz_cimke[k], 'bdb-s%d' % k, x['torzsek'])
        for kulcs in self.ketszer:
            self.csp.pop(kulcs, None)
        self.csomopont_sorok, self.medence, self.nem_azonosithato = defaultdict(list), defaultdict(list), []
        for r in sorok or []:
            r['_cimke'] = _cimke(r)
            dom = None if r['utvonal'] in ('fej', 'tagolatlan') else self.csp.get((r['_cimke'], r['utvonal']))
            r['_dom'] = dom
            if dom:
                self.csomopont_sorok[dom].append(r)
            else:
                self.medence[r['_cimke']].append(r)
                if r['utvonal'] not in ('fej', 'tagolatlan'):
                    self.nem_azonosithato.append(r)
        self.hasznalt, self.mutato = set(), {}
        itt = [r for r in (sorok or []) if ig and r['karoli_vers'] == ig and r['szurt'] != '1']
        self.eros = [r for r in itt if not _vj_bizonytalan(r)]
        self.gyenge = [r for r in itt if _vj_bizonytalan(r)]
        self.jel, self.csop_jel = {}, {}
        for szint, lista in (('gyenge', self.gyenge), ('eros', self.eros)):
            for r in lista:
                if r['_dom']:
                    self.jel[r['_dom']] = szint
                    if r.get('csoport'):
                        self.csop_jel[(r['_dom'], r['csoport'])] = szint
        # (b) idézet nélküli versnél az igetörzs szakasza, jelentéspont nélkül (DT178): csak ha a táblában a versre nincs sor
        self.igetorzsek = igetorzsek or {}
        self.torzs_jel = set()
        if ig and sorok is not None and not itt and self.igetorzsek:
            self.torzs_jel = {tid for (nev, tid) in self.torzs_id.items() if _torzs_kulcs(nev[1]) in self.igetorzsek}

    def _bejar(self, cimke, elotag, tl):
        for ti, t in enumerate(tl):
            tn = t['nev'] or '-'
            if t['nev']:
                self.torzs_id[(elotag, t['nev'], ti)] = '%s-t%d' % (elotag, ti)
            for i, j in enumerate(t['jelentesek']):
                jp = '%s/%s' % (tn, j['jel'] or '-')
                self._uj((cimke, jp), _jel_id(elotag, ti, j['jel'] or 'x%d' % i))
                for s in j['al']:
                    self._uj((cimke, '%s/%s' % (jp, s['jel'])), _jel_id(elotag, ti, j['jel'], s['jel']))

    def _uj(self, kulcs, dom):
        if kulcs in self.csp:
            self.ketszer.add(kulcs)
        else:
            self.csp[kulcs] = dom

    def torzs_dom(self, elotag, nev, ti):
        return self.torzs_id.get((elotag, nev, ti))

    @property
    def van(self):
        return self.sorok is not None

    def db(self, dom):
        return sum(1 for r in self.csomopont_sorok.get(dom, ()) if _vj_feloldott(r))

    def db_cimke(self, cimke, szakasz_szerint=False):
        """A szakasz (vagy a fő címszó: `szakasz_szerint` — a fő tagolás részeivel együtt) feloldott hivatkozásainak száma."""
        if szakasz_szerint:
            return sum(1 for r in self.sorok or () if r['szakasz'] == cimke and _vj_feloldott(r))
        return sum(1 for r in self.sorok or () if r['_cimke'] == cimke and _vj_feloldott(r))

    def _keres(self, kulcs, dom, cimke):
        """A szöveg egy igehely-alakjához a tábla sora: a csomópont sorai sorrendben (legfeljebb 4 sort átugorva), majd a szakasz
        csomóponthoz nem köthető sorai (fej, tagolatlan, nem azonosítható) sorrend nélkül. Egyezés: fejezet és vers."""
        sorok = self.csomopont_sorok.get(dom, []) if dom else []
        p = self.mutato.get(dom, 0)
        for i in range(p, min(len(sorok), p + 5)):
            r = sorok[i]
            if id(r) not in self.hasznalt and _sor_kulcs(r) == kulcs:
                self.hasznalt.add(id(r))
                self.mutato[dom] = i + 1
                return r
        for r in self.medence.get(cimke, ()):
            if id(r) not in self.hasznalt and _sor_kulcs(r) == kulcs:
                self.hasznalt.add(id(r))
                return r
        return None

    def link(self, r, szoveg):
        """A hivatkozás a feloldott Károli-versre; súgóban a feloldás. Ha a vers a lap verse: a jelölés szintje is."""
        if r is None or not _vj_feloldott(r) or not r['karoli_vers']:
            return escape(szoveg)
        m = re.match(r'^(.+?) (\d+):(\d+)$', r['karoli_vers'])
        sl = self.slug.get(m.group(1)) if m else None
        if not sl:
            return escape(szoveg)
        sugo = 'feloldva: %s' % r['karoli_vers']
        if r['mt_vers'] and r['mt_vers'] != r['karoli_vers']:
            sugo += ' (a BDB a héber versszámozást követi: %s)' % r['mt_vers']
        okok = _vj_bizonytalan(r)
        if okok:
            sugo += '; bizonytalan: %s' % '; '.join(okok)
        itt = bool(self.ig and r['karoli_vers'] == self.ig)
        mot = self.motiv.get(r['karoli_vers'])
        if mot:
            sugo += '; a %s motívum helye%s' % (mot[1], '' if mot[0] == 'szk-mot' else ' (a motívum sora más szón áll)')
        return Markup('<a class="igehely%s%s" href="/%s/%s/%s" title="%s">%s</a>') % (
            (' bdb-vonatkozhat' if okok else ' bdb-itt') if itt else '', _MOT_OSZTALY[(mot or ('',))[0]][0],
            sl, m.group(2), m.group(3), sugo, szoveg)

    def szoveg(self, s, talalt=None, dom=None, cimke=None):
        """A szöveg a jelmagyarázat jeleivel (`_jeles`) és a táblából feloldott, kattintható hivatkozásokkal."""
        if not self.van or not s:
            return _jeles(s, talalt)
        ki, poz = Markup(''), 0
        for a, b, kulcs in _ref_tokenek(s):
            r = self._keres(kulcs, dom, self.fo if cimke is None else cimke)
            ki += _jeles(s[poz:a], talalt) + self.link(r, s[a:b])
            poz = b
        return ki + _jeles(s[poz:], talalt)

    def pont_nev(self, r):
        """A jelentéspont olvasói neve: „Pi'el 1. c.”, „II. szakasz: 3.”, „a szócikk feje”."""
        if r['utvonal'] == 'fej':
            nev = 'a szócikk feje (címsor, alakok)'
        elif r['utvonal'] == 'tagolatlan':
            nev = 'a szakasz egésze (számozott jelentés nélkül)'
        else:
            reszek = r['utvonal'].split('/')
            nev = ' '.join(x if i == 0 else '%s.' % x for i, x in enumerate(reszek) if x and x != '-')
        if r['_cimke'] != self.fo:
            sz, resz = bdb_szelet.szakasz_bont(r['_cimke'])
            if resz:
                elo = '%s. rész' % resz
            elif sz.startswith('h:'):
                k = next((k for k, c in self.szakasz_cimke.items() if c == r['_cimke']), None)
                elo = 'a(z) %s szakasz' % (self.a['szakaszok'][k]['heber'] if k is not None else sz[2:])
            else:
                elo = '%s. szakasz' % sz
            nev = '%s: %s' % (elo, nev)
        return nev


def _helyek_pontos(n):
    return Markup('<span class="helyek" title="%s">%s hivatkozás</span>') % (_HELYEK_PONTOS_SUGO, n) if n else Markup('')


def _jelzes(szint, okok=None):
    """A jelölés szövege (a színen túl szövegesen is különbözik: DT178)."""
    if szint == 'eros':
        return Markup('<span class="bdb-jelzes">a BDB itt idézi ezt a verset</span>')
    sugo = ('; '.join(okok) if okok else 'a vers szerinti igetörzs szakasza, jelentéspont nélkül')
    return Markup('<span class="bdb-jelzes" title="%s">vonatkozhat</span>') % sugo


def _okok(vj, dom):
    """A gyenge jelölés okai a csomópont versbeli soraiból."""
    if not vj:
        return []
    return sorted({o for r in vj.gyenge if r['_dom'] == dom for o in _vj_bizonytalan(r)})


# DT-F99l (c) (felhasználó, 2026-10-15): a lapon a NYERS mért pontosság áll (95%-os CI), az ítélet utáni érték csak a naplóban.
# F185 (DT-F185e, orkesztrátori döntés, 2026-11-10): a „próba” felirat kivezetve; helyette a mért szám (seed-103, a szakasztábla
# hozzárendelése, valóban vak) és az, hogy a kétes pontok jelölve vannak („vonatkozhat”, `bdb_vj_szabaly.BIZONYTALAN_PONT`).
# F104: a szám egyetlen forrása a `konfig/bdb_pontossag.toml` (proveniencia-sorral); a százalék a találat / minta hányadosa.
def _bdb_pontossag_betolt(nev='bdb_pontossag.toml'):
    import tomllib
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'konfig', nev), 'rb') as f:
        m = tomllib.load(f)['jelentespont']
    for k in ('talalt', 'minta', 'ci_also', 'ci_felso', 'datum', 'leiras', 'proveniencia'):
        if k not in m:
            raise ValueError('konfig/%s: hiányzó mező: %s' % (nev, k))
    return m


def _szazalek(x):
    return ('%.1f' % x).replace('.', ',')


BDB_PONTOSSAG = _bdb_pontossag_betolt()
BDB_MERT_PONTOSSAG = 'Mért pontosság (%s, %s): %s%% (95%%-os konfidencia-intervallum: %s–%s%%).' % (
    BDB_PONTOSSAG['leiras'], BDB_PONTOSSAG['datum'], _szazalek(100.0 * BDB_PONTOSSAG['talalt'] / BDB_PONTOSSAG['minta']),
    _szazalek(BDB_PONTOSSAG['ci_also']), _szazalek(BDB_PONTOSSAG['ci_felso']))


def _pontossag_html():
    """A mért pontosság a blokkban; a proveniencia a súgóban (title)."""
    return Markup('<span class="bdb-pontossag" title="proveniencia: %s">%s</span>') % (BDB_PONTOSSAG['proveniencia'], BDB_MERT_PONTOSSAG)


def _bdb_kiejtes(K):
    """A címszó jóváhagyott kiejtése (kiejtés-szabály: `bdb_rovidites.heber_kiejtes`, a TBESH-lemmához), vagy ''. A BDB-sor
    STEP-átírása („qots”, „ra '”) nem a projekt kiejtése: nem jelenik meg (HAMART-001 F10 (5))."""
    def f():
        d = _bdb_adat(K)
        r = q.tbesh_lemma(K.con, d['alias']['tabla_strong'] if d['alias'] else K.strong)
        return bdb_rovidites.heber_kiejtes(*r) if r else ''
    return K.memo('bdb_kiejtes', f)


def _vers_igetorzsek(K):
    """A szó a versben (DT178 (b)): (áll-e a TAHOT szerint a versben, {törzs-kulcs: törzsnév}). A törzs a TAHOT-szóval azonos
    Strongú Macula-sor morfológiai kódjából (OSHB; `morf_kulcs_heber` `igetorzs`, arámi szónál az arámi kulcs) jön: a TAHOT
    kivonata morfológiát nem hordoz (DT-F104a)."""
    def f():
        th = [x for x in q.eredeti_szavak(K.con, K.ig) if x[1] == 'H' and (q.hnorm(x[2]) or x[2]) == K.strong]
        if not th:
            return False, {}
        mac = [m for m in K.memo('macula', lambda: q.macula(K.con, K.ig)) if m['strong'] == K.strong and (m['morf'] or '')[:1] == 'V']
        aram = K.kozos.aramai_lekerdez(K.con, [m['xml_id'] for m in mac if m.get('xml_id')])
        nevek = q.igetorzs_nevek(K.con)
        ki = {}
        for m in mac:
            ny, kod = aram.get(m['xml_id'], 'H'), m['morf'][1:2]
            nev = nevek.get((ny, kod)) or nevek.get(('*', kod))
            if nev:
                ki[_torzs_kulcs(nev)] = nev
        return True, ki
    return K.memo('vers_igetorzsek', f)


def _motiv_terkep(K, strong):
    """F213: a szó motívumai a szókártyához: ({Károli-vers: (osztály, motívum)}, {motívum: a szó saját motívumverseinek
    halmaza}). `szk-mot`: a motívum sora ezen a szón áll; `szk-mot2`: a motívum helye, a sor más szón (a lexikonlap 4.2-es
    kártyájának szabálya: a motívum minden helye kiemelt, bármelyik szón áll a sora)."""
    def f():
        terkep, sajat = {}, {}
        for m, (s_helyek, o_helyek) in q.motivum_helyek_szo(K.con, strong).items():
            sv = set()
            for h in s_helyek:
                sv |= bdb_szokartya.vers_kulcsok(h)
            sajat[m] = sv
            for h in o_helyek:
                for v in bdb_szokartya.vers_kulcsok(h):
                    if v in sv:
                        terkep[v] = ('szk-mot', m)
                    else:
                        terkep.setdefault(v, ('szk-mot2', m))
        return terkep, sajat
    return K.memo('szk_motiv', f)


def _f_bdb_apparatus(K):
    b = _bdb_bontas(K)
    if not b:
        # F231 (#13, N225): szakasztábla nélkül is kártya, ha van szócikk: a szöveg egyben (magyar elöl, ha van), a nyers blokk nem kell
        a = _bdb_adat(K)
        st = a['alias']['tabla_strong'] if a['alias'] else K.strong
        return {'egyszeru': True, 'hu_szoveg': a['hu'], 'en_szoveg': a['en'], 'alias': a['alias'],
                'meta': q.bdb_magyar_meta(K.con, st) if a['hu'] else None} if (a['hu'] or a['en']) else None
    d = dict(b)
    tabla_strong = b['alias']['tabla_strong'] if b['alias'] else K.strong
    d['vj_sorok'] = q.bdb_vers_jelentes(K.con, tabla_strong)
    d['ig'] = K.ig
    # F241-K45 (DT-F241z): a „csak szabállyal” sorok és a vers-nézet nyelvtani szava (bizonyosság: szabály, nem idézet)
    d['szabaly'] = q.vers_szabaly(K.con, tabla_strong, K.ig) if K.ig else None
    d['nyelvtani_szerep'] = q.vers_nyelvtani(K.con, K.strong) if K.ig else None
    d['igetorzsek'] = _vers_igetorzsek(K) if K.ig else None
    d['kiejtes'] = _bdb_kiejtes(K)
    # F213: a szókártya adatai — a kézi címkék (SEMA 2.40), a szó LXX-párjai (Macula), a motívumhelyek, az angol fa (ugyanabból
    # a szakasztáblából, azonos csomópont-kulcsokkal)
    d['cimkek'] = q.bdb_cimkek(K.con, tabla_strong)
    d['lxx'] = q.lxx_par_szo(K.con, K.strong)
    d['motiv'] = _motiv_terkep(K, K.strong)
    d['en_fa'] = b['appar'] if not b['hu'] else bdb_tagolas.szeletelo_alak(
        b['sorok'], {}, 'en', lambda t: _fej_elemzes(b['cim'], t), _ref_szam)
    g = sorted({x for v in d['lxx'].values() for x in v if x})
    d['lem'] = K.kozos_szotar(g) if g else {}
    kozos = getattr(K, 'kozos', None)
    d['nyelvtani'] = getattr(kozos, 'nyelvtani', set()) or set()
    # F230: a külön magyar nyers blokk megszűnt; a tagolt kártya néhány szócikknél nem ad vissza minden tagmondatot (N-F76d biztosítéka),
    # ezért a teljes magyar szöveg csukva a kártyában marad
    d['hu_nyers'] = _bdb_adat(K)['hu'] if b['hu'] else None
    return d


def _besorolt(vj):
    """DT914 (DT-F231c): a vers jelentéspontja csak ott áll „A BDB besorolása” címkével, ahol a 2.29 sora biztos, és a pont a
    megjelenített bontás csomópontja (nem a szócikk feje és nem tagolatlan szócikk); kétes besorolásnál nincs jelölés."""
    return [r for r in vj.eros if r['_dom'] and r['utvonal'] not in ('fej', 'tagolatlan')]


def _szabaly_html(vj, szabaly, nyelvtani):
    """F241-K45 (DT-F241z): a szabály szerinti réteg, az idézett besorolástól elválasztva. (a) A nyelvtani szó szerepe és glosszája
    (a lista feltétel nélküli sora, ill. a pānîm elöljárós összetétele a versben): nem jelentéspont. (b) A szabály szerinti jelentéspont
    csak a szótár által nem idézett versnél (`idezett=nem`; az idézett vers a régi úton marad), és csak ha a pont a megjelenített
    bontás csomópontja. Visszaad: (a nyelvtani bekezdések, [(dom, pontnév, fordulat)])."""
    ny, pontok, lat = Markup(''), [], set()
    elemek = ([nyelvtani] if nyelvtani else []) + [(r['szerep'], r['glossza']) for r in szabaly or [] if r['szabaly'] == 'nyelvtani_panim']
    for szerep, glossza in elemek:
        if (szerep, glossza) not in lat:
            lat.add((szerep, glossza))
            ny += Markup('<p class="bdb-szabaly">%s</p>') % F('szk.szabaly_nyelvtani', szerep=szerep, glossza=glossza)
    for r in szabaly or []:
        if r['szabaly'] == 'nyelvtani_panim' or r['idezett'] != 'nem' or not vj.van:
            continue
        sor = {'szakasz': r['szakasz'], 'resz': r['resz'], 'utvonal': r['utvonal']}
        sor['_cimke'] = _cimke(sor)
        dom = vj.csp.get((sor['_cimke'], r['utvonal']))
        if dom and (dom, r['bizonyitek']) not in lat:
            lat.add((dom, r['bizonyitek']))
            pontok.append((dom, vj.pont_nev(sor), r['bizonyitek']))
    return ny, pontok


def _ebben_html(vj, ig, glosszak=None, szabaly=None, nyelvtani=None):
    """A szókártya „A BDB besorolása” doboza (DT914, DT-F231c; a DT178 „Ebben a versben” doboza helyett): a vers jelentéspontja a
    szótár besorolásaként, csak biztos sornál; kétes besorolásnál, a szócikk fejénél és tagolatlan szócikknél jelölés nélkül. A
    pontok a jelentésre ugranak. A mért pontosság nem áll a lapon (DT733)."""
    def pontok(lista):
        ki, lat = [], set()
        for r in lista:
            nev = vj.pont_nev(r)
            if (r['_dom'], nev) in lat:
                continue
            lat.add((r['_dom'], nev))
            gl = (glosszak or {}).get(r['_dom'])
            p = Markup('<a href="#%s">%s</a>') % (r['_dom'], Markup('%s — %s') % (nev, gl) if gl else nev)
            if r['mt_vers'] and r['mt_vers'] != r['karoli_vers']:
                p += Markup(' ') + F('szk.besorolas_heber_szamozas', mt=r['mt_vers'])
            ki.append(p)
        return Markup('; ').join(ki)
    ki = Markup('<p><b>%s</b></p>') % F('szk.besorolas_cim', ig=ig)
    ny, sz_pontok = _szabaly_html(vj, szabaly, nyelvtani)
    ki += ny
    if not vj.van:
        ki += Markup('<p>%s</p>') % F('szk.besorolas_nincs_tabla')
    else:
        biztos = _besorolt(vj)
        if biztos:
            ki += Markup('<p class="bdb-itt">%s %s</p>') % (F('szk.besorolas_pont'), pontok(biztos))
        elif vj.eros or vj.gyenge:
            ki += Markup('<p>%s</p>') % F('szk.besorolas_ketes')
        elif sz_pontok:
            ki += Markup('<p class="bdb-szabaly-pont">%s %s</p>') % (F('szk.szabaly_pont'), Markup('; ').join(
                Markup('<a href="#%s">%s</a> (<span class="he" lang="he">%s</span>)') % (dom, nev, fordulat)
                for dom, nev, fordulat in sz_pontok))
        else:
            if not ny:
                ki += Markup('<p>%s</p>') % F('szk.besorolas_nem_idezi')
            if vj.torzs_jel:
                jelolt = sorted(((tid, nev) for (_, nev, _), tid in vj.torzs_id.items() if tid in vj.torzs_jel))
                ki += Markup('<p>%s %s</p>') % (F('szk.besorolas_torzs'), Markup(', ').join(
                    Markup('<a href="#%s">%s</a>') % (tid, nev) for tid, nev in jelolt))
    return Markup('<div class="bdb-ebben">%s</div>') % ki


# ---------------------------------------------------------------------------------------------------------------------
# F213 (FELADATOK #213), F231 (olvasó egyben, 2026-11-22): a BDB-szókártya. A lexikonlap 4.2 „Mélységi szócikk” modellje (DT-F231a
# (b)): a jelentések rendje rövid meghatározással, alatta jelentésenként a szótár szövege egybefüggően, az eredeti szórendben, a
# kattintható helyekkel (a felhasználó: „az md lapon jobb a szeletelő”). A tagolás a szakasztáblából (`_bdb_bontas`, F33); ahol a
# tagolási jelző rossz tagolást mutat (alaktani sor jelentéspontként), a törzs egyben áll. A szöveg olvasói alakja a
# `szokartya_szoveg`-é; a feliratok a fordítótáblából (`feliratok.py`, DT897).
# ---------------------------------------------------------------------------------------------------------------------
_NEMI_JEL_RE = re.compile(r'(hímnemű|nőnemű|közös|főnév)\^')


class _NEMI_JEL:
    """A nem tanújának jele (`^`) a szófaji szó után: olvasói alakban szóköz."""
    @staticmethod
    def sub(csere, s):
        return _NEMI_JEL_RE.sub(lambda m: m.group(1) + csere, s or '')


_LXX_SUGO_KULCS = 'szk.lxx_sugo'


def _szk_inline(cx, s, dom, cimke):
    """A szótári szöveg olvasói alakja (`szokartya_szoveg.olvasoi`), a jelmagyarázat jeleivel és a táblából feloldott, kattintható
    hivatkozásokkal (a vers helye kiemelve)."""
    vj, talalt = cx['vj'], cx['talalt']
    cx.setdefault('szovegek', []).append(s or '')
    t = szokartya_szoveg.olvasoi(s or '', magyar=cx.get('hu', True), elotte=cx.get('sorrend'))
    return vj.szoveg(t, talalt, dom, cimke) if vj.van else _jeles(t, talalt)


def _szk_szoveg(cx, s, dom, cimke):
    return Markup('<p class="szk-szoveg jsz">%s</p>') % _szk_inline(cx, s, dom, cimke) if s else Markup('')


def _szk_lxx(cx, dom):
    vj = cx['vj']
    if not (vj.van and dom):
        return Markup('')
    db, nelkul = defaultdict(int), 0
    for v in {r['karoli_vers'] for r in vj.csomopont_sorok.get(dom, ()) if r['karoli_vers'] and _vj_feloldott(r)}:
        for g in cx['lxx'].get(v, ()):
            if not g:
                nelkul += 1
            elif g not in cx['nyelvtani']:
                db[g] += 1
    if not db:
        return Markup('')
    rend = sorted(db.items(), key=lambda x: (-x[1], x[0]))[:4]
    reszek = Markup(' · ').join(Markup('<span class="gr" lang="grc">%s</span> %d') % ((cx['lem'].get(g) or (g,))[0] or g, n) for g, n in rend)
    return Markup('<span class="szk-lxx" title="%s">%s %s%s</span>') % (
        F(_LXX_SUGO_KULCS), F('szk.lxx_elotag'), reszek, (Markup(' · ') + F('szk.lxx_nelkul', n=nelkul)) if nelkul else '')


def _szk_mot_cimkek(cx, dom):
    vj = cx['vj']
    if not (vj.van and dom):
        return Markup(''), False
    # DT914: a motívum jelentése csak biztos besorolású helyről (a kétes pont nem hordozó; a lexikonlap 4.2 félkövérjével azonos)
    versek = {r['karoli_vers'] for r in vj.csomopont_sorok.get(dom, ()) if r['karoli_vers'] and _vj_feloldott(r) and not _vj_bizonytalan(r)}
    ki = Markup('')
    for m, sv in sorted(cx['motiv'][1].items()):
        n = len(versek & sv)
        if n:
            ki += Markup('<span class="szk-tag szk-tag-mot" title="%s">%s</span>') % (
                F('szk.motivum_sugo', mot=m), F('szk.motivum_cimke', mot=m, n=n))
    return ki, bool(ki)


def _szk_szamozas(cx, dom):
    """A versszámozás eltérése a csomópont helyein (a BDB a héber számozást követi): egy megjegyzés-sor, ha van."""
    vj = cx['vj']
    if not (vj.van and dom):
        return Markup('')
    vsz, lat = [], set()
    for r in vj.csomopont_sorok.get(dom, ()):
        if _vj_feloldott(r) and r['mt_vers'] and r['karoli_vers'] and r['mt_vers'] != r['karoli_vers'] and r['karoli_vers'] not in lat:
            lat.add(r['karoli_vers'])
            vsz.append(F('szk.szamozas_par', mt=r['mt_vers'], karoli=r['karoli_vers']))
    if not vsz:
        return Markup('')
    return Markup('<p class="megj szk-szamozas">%s %s</p>') % (F('szk.szamozas'), '; '.join(vsz))


_SZERZO_RE = re.compile(r'(?<![\w])(%s)(?![\w])' % '|'.join(re.escape(j) for j in sorted(_SZERZO_JEL, key=len, reverse=True)))


def _app_e(belso):
    """A zárójeles rész apparátus-megjegyzés: kérdőjeles alternatíva, szerzői hivatkozás (`szerző^mű`, a jelmagyarázat szerzői)."""
    return '?' in belso or '^' in belso or bool(_SZERZO_RE.search(belso))


def _szk_forras_parok(s):
    """A forrásjel-csoportok a helyükkel (F231.17, a hibalista 15. pontja: a forrásjel ne álljon a versek nélkül): a felső szintű
    „(J)”, „(mindkettő J E)” csoport előtt közvetlenül álló hely, a „mind…” csoportnál a közvetlenül előtte álló, csak vesszővel
    vagy pontosvesszővel elválasztott helyek sora. A könyvnév nélküli hely („44:3”) a szövegben előtte álló könyvnevet kapja.
    [(hely-szöveg, csoport)]."""
    refek = _ref_tokenek(s)
    konyv, hely = '', []
    for a, b, (fej, vers) in refek:
        m = re.match(r'^(.*?)\s*\d{1,3}:\d', s[a:b])           # a könyvnév a „fejezet:vers” előtt („2Móz 21:6” → „2Móz”)
        if m and m.group(1).strip():
            konyv = m.group(1).strip()
        hely.append((konyv, fej, vers))

    def lista(sor):
        """„2Móz 16:7, 12, 13; 3Móz 6:13”: a könyvnév és a fejezet csak változáskor."""
        ki, elozo = '', None
        for j in sor:
            k, f, v = hely[j]
            if elozo and elozo[:2] == (k, f):
                ki += ', %d' % v
            elif elozo and elozo[0] == k:
                ki += '; %d:%d' % (f, v)
            else:
                ki += ('; ' if ki else '') + ('%s %d:%d' % (k, f, v) if k else '%d:%d' % (f, v))
            elozo = (k, f)
        return ki
    ki = []
    for m in _FORRAS_ZAROJEL_RE.finditer(s):
        elotte = s[:m.start()]
        if elotte.count('(') != elotte.count(')'):
            continue                                    # zárójelen belüli csoport: a szövegben marad
        # a hely és a csoport között legfeljebb hivatkozás nélküli zárójeles megjegyzés áll („34:2 (a versben kétszer) (mindkettő J E)”)
        utolso = [i for i, (a, b, _k) in enumerate(refek) if b <= m.start() and re.fullmatch(r'(?:\s*\([^()]*\))*\s*', s[b:m.start()])]
        if not utolso:
            ki.append(('', m.group(0)))
            continue
        i = utolso[-1]
        sor = [i]
        if re.match(r'\((?:mind|mindkettő|mindhárom)\s', m.group(0)):
            while sor[0] > 0 and re.fullmatch(r'[\s,;]*', s[refek[sor[0] - 1][1]:refek[sor[0]][0]]):
                sor.insert(0, sor[0] - 1)
        ki.append((lista(sor), m.group(0)))
    return ki


def _szk_apparatus(cx, doms, szovegek):
    """Az „Apparátus és szövegkritika” lenyíló a jelentésnél, ahogy a main-en (F231.17: a #810 elvitte, a szerkesztő visszakérte):
    forrásjel (a helyével, #15), apparátus-megjegyzés (a felső szintű, hivatkozás nélküli kérdőjeles vagy szerzői zárójel) és
    versszámozás. A darabszám felirattal (a hibalista 10. pontja: felirat nélküli szám). `doms`: a csomópontok (a számozáshoz),
    `szovegek`: a csomópontok magyar szövege."""
    vj, talalt = cx['vj'], cx['talalt']
    parok, app = [], []
    for s in szovegek:
        if not s:
            continue
        parok += _szk_forras_parok(s)
        app += bdb_szokartya.apparatusba(s, _ref_tokenek, _app_e, _FORRAS_ZAROJEL_RE)[2]
    elemek = []
    if parok:
        elemek.append((F('szk.app_forrasjel'), Markup(' · ').join(
            (Markup('%s ') % h if h else Markup('')) + _jeles(cs, talalt) for h, cs in parok)))
    for a in app:
        elemek.append((F('szk.app_megjegyzes'), _jeles(a, talalt)))
    if vj.van:
        vsz, lat = [], set()
        for dom in doms:
            for r in vj.csomopont_sorok.get(dom, ()) if dom else ():
                if _vj_feloldott(r) and r['mt_vers'] and r['karoli_vers'] and r['mt_vers'] != r['karoli_vers'] and r['karoli_vers'] not in lat:
                    lat.add(r['karoli_vers'])
                    vsz.append(F('szk.szamozas_par', mt=r['mt_vers'], karoli=r['karoli_vers']))
        if vsz:
            elemek.append((F('szk.app_szamozas'), Markup('%s %s') % (F('szk.szamozas'), '; '.join(vsz))))
    if not elemek:
        return Markup('')
    return Markup('<details class="szk-app"><summary>%s <span class="szk-db">%s</span></summary><ul class="szk-app-lista">%s</ul>'
                  '</details>') % (F('szk.apparatus'), F('szk.app_db', n=len(elemek)), Markup('').join(
                      Markup('<li><span class="szk-app-fajta">%s</span> %s</li>') % (f, t) for f, t in elemek))


def _szk_angol(en, talalt=None, sorrend=None):
    if not en:
        return Markup('')
    return Markup('<details class="szk-en"><summary>%s</summary><p class="szk-en-szoveg" lang="en">%s</p></details>') % (
        F('szk.angol_eredeti'), _jeles(szokartya_szoveg.olvasoi(en, magyar=False, elotte=sorrend), talalt))


def _szk_en_terkep(en_fa):
    """{(csomópont-előtag, törzs-index, jel, al): angol szöveg} az angol fából (ugyanazok a kulcsok, mint a magyaréi)."""
    ki = {}
    if not en_fa:
        return ki

    def bejar(elotag, tl):
        for ti, t in enumerate(tl):
            for i, j in enumerate(t['jelentesek']):
                ki[(elotag, ti, j['jel'] or 'x%d' % i, '')] = j['szoveg']
                for s in j['al']:
                    ki[(elotag, ti, j['jel'], s['jel'])] = s['szoveg']
    bejar('bdb', en_fa['torzsek'])
    for k, x in enumerate(en_fa.get('szakaszok') or []):
        bejar('bdb-s%d' % k, x['torzsek'])
    return ki


def _szk_glossza(cx, n, tn, jel, al, cimke):
    """(glossza, kézi címke-e, pótcím-e): a lexikonlap szabálya (`szotari_glossza.olvasoi_glossza`, a jóváhagyott kézi címkével);
    meghatározás nélkül a szöveg első tagmondata (dőlten, `szk-potcim`), nem helyőrző."""
    vj = cx['vj']
    ut = '%s/%s/%s' % (tn or '-', jel or '-', al or '-')
    kezi = cx['cimkek'].get(ut, '') if cimke == vj.fo else ''
    sajat = jel if not al else '%s.%s' % (jel, al)
    gl = szotari_glossza.bdb_olvasoi_glossza(('%s %s' % (tn, sajat)).strip(), kezi, n['szoveg']) or ''
    if gl == 'szemben':         # „szemben עֶרֶב …” (H1242 1.e): a cím az olvasói alak „ellentétben: X” része, a héber szóval
        m = re.match(r'\s*(%s)' % re.escape(F('szk.ellentetben', szo='')) + r'\s*\S+', szokartya_szoveg.olvasoi(n['szoveg'] or '', elotte=cx.get('sorrend')))
        gl = m.group(0).strip() if m else gl
    if gl:
        return gl, kezi, False
    return szokartya_szoveg.elso_tagmondat(szokartya_szoveg.olvasoi(n['szoveg'] or '', magyar=cx.get('hu', True), elotte=cx.get('sorrend'))), kezi, True


def _szk_meta(cx, nid, n, kezi):
    vj = cx['vj']
    mot, van_mot = _szk_mot_cimkek(cx, nid)
    szint = vj.jel.get(nid)
    db = _helyek_pontos(vj.db(nid)) if vj.van else _helyek(n.get('ref'))
    meta = Markup('<span class="szk-meta">%s%s%s%s%s</span>') % (
        db, _szk_lxx(cx, nid),
        Markup('<span class="szk-tag szk-tag-kezi" title="%s">%s</span>') % (F('szk.kezi_cimke_sugo'), F('szk.kezi_cimke')) if kezi else '',
        mot, Markup('<span class="bdb-jelzes">%s</span>') % F('szk.besorolas_jelzes') if szint else '')
    return meta, szint, van_mot


def _szk_cim(gl, pot):
    return Markup('<span class="szk-glossza%s">%s</span>') % (' szk-potcim' if pot else '', gl)


def _szk_reszfa_db(vj, jid, j, elotag, ti):
    """A jelentés a tartalomjegyzékben: a saját és az alpontjai hivatkozásainak száma (a teljes részfa); 0 esetén nem áll."""
    if not vj.van:
        return j.get('ref') or 0
    return vj.db(jid) + sum(vj.db(_jel_id(elotag, ti, j['jel'], s['jel'])) for s in j['al'])


def _alak_pont(n):
    """A pont meghatározás nélkül, alaktani felsorolással nyílik (a ragozás sora, nem jelentés)."""
    return not szotari_glossza.olvasoi_glossza('', '', n['szoveg']) and szokartya_szoveg.paradigma(n['szoveg'])


def _rossz_tagolas(t):
    """A tagolási jelző (11.): a törzs rosszul tagolt, ha egy SZÁMOZOTT pontja (vagy alpontja) meghatározás nélkül alaktani felsorolással
    nyílik: a ragozás egy sora lett jelentéspont (H3615 Qal 1.a „1. egyes szám …”, Pi'el 1 „egyes szám …”). A törzs elején álló jel
    nélküli alaktani pont nem hiba: a BDB a törzs alakjait sorolja a jelentések előtt (H2398 Qal „perfectum …”), ez a törzs
    „Alakok” sora."""
    for j in t['jelentesek']:
        if (j['jel'] and _alak_pont(j)) or any(_alak_pont(x) for x in j['al']):
            return True
    return False


def _szk_torzs_egyben(cx, t, elotag, ti, cimke):
    """A rosszul tagolt törzs egyben: a pontok szövege egy bekezdésben, a forrás jelével, a hivatkozások a pontjuk szerint
    feloldva."""
    vj = cx['vj']
    darab = []
    for i, j in enumerate(t['jelentesek']):
        jid = _jel_id(elotag, ti, j['jel'] or 'x%d' % i)
        jel = Markup('<b class="szk-jel-inline">%s</b> ') % j['jel'] if j['jel'] else Markup('')
        darab.append(jel + _szk_inline(cx, j['szoveg'], jid, cimke))
        for s in j['al']:
            sid = _jel_id(elotag, ti, j['jel'], s['jel'])
            darab.append(Markup('<b class="szk-jel-inline">%s.</b> ') % s['jel'] + _szk_inline(cx, s['szoveg'], sid, cimke))
    db = sum(_szk_reszfa_db(vj, _jel_id(elotag, ti, j['jel'] or 'x%d' % i), j, elotag, ti) for i, j in enumerate(t['jelentesek']))
    doms = [_jel_id(elotag, ti, j['jel'] or 'x%d' % i) for i, j in enumerate(t['jelentesek'])] + [
        _jel_id(elotag, ti, j['jel'], x['jel']) for j in t['jelentesek'] for x in j['al']]
    szov = [j['szoveg'] for j in t['jelentesek']] + [x['szoveg'] for j in t['jelentesek'] for x in j['al']]
    app = _szk_apparatus(cx, doms, szov)
    return Markup('<p class="megj">%s</p><p class="szk-szoveg jsz">%s</p>%s') % (
        F('szk.egyben_megj'), Markup(' ').join(darab), Markup('<div class="szk-also">%s</div>') % app if app else ''), db


def _szk_torzsek(cx, tl, elotag, cimke):
    """A törzsek és jelentéseik szókártya-alakban; (HTML, a tartalomjegyzék sorai). Jelentésenként: jel, meghatározás, a helyek
    száma, az LXX-megfelelők, alatta a szótár szövege egyben, csukva az angol eredeti."""
    vj = cx['vj']
    ki, tj = Markup(''), []
    for ti, t in enumerate(tl):
        tdom = vj.torzs_dom(elotag, t['nev'], ti) if t['nev'] else None
        fej = Markup('')
        if t['nev']:
            fej = Markup('<h4 class="szk-torzsnev">%s%s</h4>') % (
                t['nev'], Markup('<span class="szk-db">%s</span>') % F('szk.torzs_db', n=t['db']) if t['db'] else '')
        tid = Markup(' id="%s"') % tdom if tdom else Markup('')
        if t['jelentesek'] and _rossz_tagolas(t):
            cx['egyben_torzs'] = cx.get('egyben_torzs', 0) + 1
            torzs, db = _szk_torzs_egyben(cx, t, elotag, ti, cimke)
            ki += Markup('<div class="torzs szk-torzs szk-torzs-egyben"%s>%s%s</div>') % (tid, fej, torzs)
            tj.append(Markup('<li class="szk-tj-torzs">%s%s</li>') % (
                t['nev'] or '', Markup(' <span class="szk-tj-db">%s</span>') % F('szk.hivatkozas_db', n=db) if db else ''))
            continue
        if t['nev']:
            tj.append(Markup('<li class="szk-tj-torzs">%s</li>') % t['nev'])
        li, alakok = Markup(''), Markup('')
        for i, j in enumerate(t['jelentesek']):
            jid = _jel_id(elotag, ti, j['jel'] or 'x%d' % i)
            if not j['jel'] and not j['al'] and _alak_pont(j):
                # a törzs alakjai (jel nélküli alaktani pont): a törzs „Alakok” sora, nem jelentéspont
                alakok += Markup('<p class="szk-torzs-alakok jsz" id="%s"><b>%s</b> %s</p>') % (
                    jid, F('szk.alakok_sor'), _szk_inline(cx, j['szoveg'], jid, cimke))
                # az Alakok-sor forrásjele és apparátus-megjegyzése sem veszhet el (az egyben-ággal azonos gyűjtés)
                app = _szk_apparatus(cx, [jid], [j['szoveg']])
                if app:
                    alakok += Markup('<div class="szk-also">%s</div>') % app
                continue
            gl, kezi, pot = _szk_glossza(cx, j, t['nev'], j['jel'], '', cimke)
            if pot and j['al'] and not j['szoveg']:
                gl, _k, pot = _szk_glossza(cx, j['al'][0], t['nev'], j['jel'], j['al'][0]['jel'], cimke)
            cx.setdefault('glosszak', {})[jid] = gl
            meta, szint, van_mot = _szk_meta(cx, jid, j, kezi)
            szov = _szk_szoveg(cx, j['szoveg'], jid, cimke)
            also = _szk_apparatus(cx, [jid], [j['szoveg']]) + _szk_szamozas(cx, jid) + _szk_angol(cx['en'].get((elotag, ti, j['jel'] or 'x%d' % i, '')), cx['talalt'], cx.get('sorrend'))
            alok = Markup('')
            for s in j['al']:
                sid = _jel_id(elotag, ti, j['jel'], s['jel'])
                sgl, skezi, spot = _szk_glossza(cx, s, t['nev'], j['jel'], s['jel'], cimke)
                cx.setdefault('glosszak', {})[sid] = sgl
                smeta, sszint, s_mot = _szk_meta(cx, sid, s, skezi)
                van_mot = van_mot or s_mot
                salso = _szk_apparatus(cx, [sid], [s['szoveg']]) + _szk_szamozas(cx, sid) + _szk_angol(cx['en'].get((elotag, ti, j['jel'], s['jel'])), cx['talalt'], cx.get('sorrend'))
                alok += Markup('<li id="%s" data-jel="%s." class="szk-alpont%s"><p class="szk-alcim"><span class="szk-jelszam">%s.</span>'
                               '%s%s</p>%s<div class="szk-also">%s</div></li>') % (
                    sid, s['jel'], ' bdb-itt' if sszint else '', s['jel'], _szk_cim(sgl, spot), smeta,
                    _szk_szoveg(cx, s['szoveg'], sid, cimke), salso)
            nyitva = cx['nezet'] != 'motivum' or van_mot
            li += Markup('<li id="%s" data-jel="%s" class="szk-jel%s%s"><details class="szk-jel-d"%s><summary><span class="szk-jelszam">%s</span>'
                         '%s%s</summary>%s%s<div class="szk-also">%s</div></details></li>') % (
                jid, j['jel'] or '·', ' bdb-itt' if szint else '', ' szk-van-mot' if van_mot else '', Markup(' open') if nyitva else '',
                j['jel'] or '·', _szk_cim(gl, pot), meta, szov, Markup('<ol class="szk-al">%s</ol>') % alok if alok else '', also)
            if j['jel']:
                db = _szk_reszfa_db(vj, jid, j, elotag, ti)
                tj.append(Markup('<li class="szk-tj-sor%s%s"><a href="#%s"><span class="szk-jelszam">%s</span>%s'
                                 '<span class="szk-tj-db">%s</span></a>%s</li>') % (
                    ' szk-van-mot' if van_mot else '', ' bdb-itt' if szint else '', jid, j['jel'],
                    Markup('<span class="szk-tj-gl%s">%s</span>') % (' szk-potcim' if pot else '', gl),
                    F('szk.hivatkozas_db', n=db) if db else '',
                    Markup('<span class="szk-tag szk-tag-ez">%s</span>') % F('szk.ez_a_vers') if szint else ''))
        ki += Markup('<div class="torzs szk-torzs"%s>%s%s<ol class="szk-jelentesek">%s</ol></div>') % (tid, fej, alakok, li)
    return ki, tj


_SZO4 = re.compile(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{4,}')


def _lefedettseg(nyers, szovegek):
    """A nyers magyar szócikk 4+ betűs szavainak hányada a kártyán megjelenített szövegekben (multihalmaz szerint)."""
    from collections import Counter
    ny = Counter(w.lower() for w in _SZO4.findall(_sor_kulcs_nelkul(nyers)))
    if not ny:
        return 1.0
    kt = Counter(w.lower() for w in _SZO4.findall(' '.join(szovegek)))
    return sum(min(n, kt[w]) for w, n in ny.items()) / sum(ny.values())


def _szakasz_cim(x):
    if x['szerep'] == 'elo':
        return F('szk.szakasz.elo')
    return F('szk.szakasz.aramit' if x['nyelv'] == 'arámi' else 'szk.szakasz.' + x['szerep'])


def _r_bdb_egyszeru(d, K):
    """A szakasztábla nélküli szócikk kártyája (F231, #13): állapotsor, a szöveg egyben (olvasói alakban, a jelmagyarázat jeleivel),
    magyar fordításnál csukva az angol eredeti."""
    talalt = set()
    hu, en = d['hu_szoveg'], d['en_szoveg']
    meta = d.get('meta') or ''
    ki = Markup('<span class="allapot%s" data-modell="%s">%s</span>') % (
        '' if hu else ' folyamat', meta if hu else '',
        (F('szk.allapot_forditva', datum=meta.rpartition(', ')[2]) if meta else F('szk.allapot_forditva_rovid')) if hu else F('szk.allapot_angol'))
    if d['alias']:
        ki += _alias_megj(d['alias'])
    _st = d['alias']['tabla_strong'] if d.get('alias') else getattr(K, 'strong', '')
    sorrend = lambda t: _heber_sorrend(t, _st)                                 # noqa: E731
    ki += Markup('<p class="szk-szoveg jsz">%s</p>') % _jeles(szokartya_szoveg.olvasoi(_sor_kulcs_nelkul(hu or en), magyar=bool(hu),
                                                                                        elotte=sorrend), talalt)
    if hu and en:
        ki += _szk_angol(_sor_kulcs_nelkul(en), talalt, sorrend)
    if talalt:
        ki += Markup('<details class="szk-jelmagyarazat"><summary>%s</summary>%s</details>') % (F('szk.jelmagyarazat'), _jelmagyarazat_html(talalt))
    return _rovidites(K, Markup('<div class="szk" data-nezet="olvaso">%s</div>') % ki, magyar=bool(hu))


def _r_bdb_apparatus(d, K):
    """A BDB-szókártya (F213, F231): fej (címszó, alapjelentés, csukva a rokon nyelvek), a jelentések rendje (tartalomjegyzék, a
    helyek számával), jelentésenként meghatározás és a szótár szövege egyben, csukva az angol eredeti. A vers szónézetéből „A BDB
    besorolása” (DT914). Tagolatlan szócikknél a teljes szöveg a fő bekezdés. Minden forrásszöveg escape-elve."""
    if d.get('egyszeru'):
        return _r_bdb_egyszeru(d, K)
    a, hu = d['appar'], d['hu']
    ig = d.get('ig')
    kozos = getattr(K, 'kozos', None)
    igt = d.get('igetorzsek') or (False, {})
    motiv = d.get('motiv') or ({}, {})
    vj = VersJelolo(a, d.get('vj_sorok'), ig, getattr(kozos, 'slug', None), igt[1], motiv=motiv[0])
    vj.jel = {r['_dom']: 'eros' for r in _besorolt(vj)} if vj.van else {}       # DT914: csak a biztos besorolás jelölt
    talalt = set()
    cx = {'vj': vj, 'talalt': talalt, 'cimkek': d.get('cimkek') or {}, 'lxx': d.get('lxx') or {}, 'lem': d.get('lem') or {},
          'nyelvtani': d.get('nyelvtani') or set(), 'motiv': motiv, 'en': _szk_en_terkep(d.get('en_fa')),
          'nezet': d.get('nezet') or 'szo', 'hu': bool(hu)}
    _st = d['alias']['tabla_strong'] if d.get('alias') else getattr(K, 'strong', '')
    cx['sorrend'] = lambda t: _heber_sorrend(t, _st)                           # a Biblia által igazolt sorrend a rövidítőjel előtt
    ki = Markup('<span class="allapot%s" data-modell="%s">%s</span>') % (
        '' if hu else ' folyamat', (d['meta'] or '') if hu else '',
        F('szk.allapot_forditva', datum=(d['meta'] or '').rpartition(', ')[2]) if hu else F('szk.allapot_angol'))
    if d['alias']:
        ki += _alias_megj(d['alias'])
    besorolas_helye = len(ki)
    fej, kiej = a['fej'], d.get('kiejtes')
    osszes = (Markup('<span class="helyek" title="%s">%s</span>') % (_HELYEK_PONTOS_SUGO, F('szk.hivatkozas_cimszo', n=vj.db_cimke(vj.fo, szakasz_szerint=True)))
              if vj.van else Markup('<span class="helyek">%s</span>') % F('szk.hivatkozas_szocikk', n=a['ref_ossz']))
    lemma = Markup('<p class="szk-lemma-sor"><span class="szk-cimszo he" lang="he">%s</span>%s%s%s%s</p>') % (
        fej.get('heber') or '', Markup('<span class="szk-kiejtes">%s</span>') % kiej if kiej else '',
        Markup('<span class="szk-db">%s</span>') % F('szk.homonima', n=fej['homonima']) if fej.get('homonima') else '',
        Markup('<span class="szk-db">%s</span>') % F('szk.elofordulas_bdb', n=fej['ossz']) if fej.get('ossz') else '', osszes)
    if a['alap']:
        cx.setdefault('szovegek', []).append(a['alap'])
        lemma += Markup('<p class="szk-alap jsz">%s</p>') % vj.szoveg(
            szokartya_szoveg.olvasoi(re.sub(r'\s+([.,;])', r'\1', _NEMI_JEL.sub(' ', a['alap'])), magyar=bool(hu), elotte=cx['sorrend']), talalt)
    tagolatlan = not any(t['jelentesek'] for t in a['torzsek']) and not a.get('szakaszok')
    lenyilo = Markup('')
    if a.get('alaktan') and not tagolatlan:
        lenyilo += Markup('<details class="szk-alakok"><summary>%s</summary>%s</details>') % (
            F('szk.alakok'), _szk_szoveg(cx, a['alaktan'], None, None))
    rokon = Markup('').join(Markup('<li>%s</li>') % _szk_inline(cx, n, None, None) for n in a.get('nyelvi') or [])
    jelek = Markup('').join(Markup('<span class="jel-cimke" title="%s">%s</span>') % (F('szk.irodalom_sugo'), x) for x in a.get('irodalom') or []) + \
        Markup('').join(Markup('<span class="jel-cimke krit" title="%s">%s</span>') % (
            BDB_JELEK[x][0] if x in BDB_JELEK else F('szk.krit_sugo'), BDB_JELEK[x][2] if x in BDB_JELEK else x) for x in a.get('krit') or [])
    if rokon or jelek:
        lenyilo += Markup('<details class="szk-rokon"><summary>%s</summary>%s%s</details>') % (
            F('szk.rokon'), Markup('<ul class="lista">%s</ul>') % rokon if rokon else '', Markup('<div class="jelek">%s</div>') % jelek if jelek else '')
    if lenyilo:
        lemma += Markup('<div class="szk-lenyilok">%s</div>') % lenyilo
    ki += Markup('<div class="szk-lemma">%s</div>') % lemma
    if tagolatlan and a.get('alaktan'):
        ki += Markup('<p class="megj">%s</p>') % F('szk.tagolatlan_megj') + _szk_szoveg(cx, a['alaktan'], None, None)
    torzsek, tj = _szk_torzsek(cx, a['torzsek'], 'bdb', vj.fo)
    szakaszok = Markup('')
    for k, x in enumerate(a.get('szakaszok') or []):
        cim = _szakasz_cim(x)
        if x['szerep'] != 'elo' and x.get('jel'):
            cim = '%s. %s' % (x['jel'], cim)
        c = vj.szakasz_cimke.get(k)
        sz_t, sz_tj = _szk_torzsek(cx, x['torzsek'], 'bdb-s%d' % k, c)
        ny = Markup('<ul class="lista">%s</ul>') % Markup('').join(Markup('<li>%s</li>') % _szk_inline(cx, n, None, c) for n in x['nyelvi']) if x['nyelvi'] else Markup('')
        alap = szokartya_szoveg.olvasoi(x['alap'] or '', magyar=bool(hu), elotte=cx['sorrend'])
        teljes_alap = _szk_szoveg(cx, x['alap'], None, c) if len(alap) > 80 else Markup('')     # a 80 jel fölötti rész se vesszen el
        if alap and len(alap) <= 80:
            cx.setdefault('szovegek', []).append(x['alap'])
        szakaszok += Markup('<div class="szk-szakasz" id="bdb-s%d"><h4 class="szk-szakasz-cim">%s · <span class="he" lang="he">%s</span>%s%s</h4>%s%s%s</div>') % (
            k, cim, x['heber'] or '', (Markup(' · ') + _rovid(alap, 80)) if alap else '',
            _helyek_pontos(vj.db_cimke(c)) if vj.van else _helyek(x.get('ref')), teljes_alap, ny, sz_t)
        tj.append(Markup('<li class="szk-tj-torzs"><a href="#bdb-s%d">%s · <span class="he" lang="he">%s</span></a></li>') % (k, cim, x['heber'] or ''))
        tj.extend(sz_tj)
    if sum(1 for x in tj if 'szk-tj-sor' in str(x)) > 1:
        ki += Markup('<nav class="szk-tj" aria-label="%s"><p class="szk-tj-cim">%s</p><ol>%s</ol></nav>') % (
            F('szk.rendje'), F('szk.rendje'), Markup('').join(tj))
    ki += torzsek + szakaszok
    if ig:      # „A BDB besorolása” a kártya elején; a pont neve mellett a meghatározása (a jelentések bejárása után ismert)
        ki = ki[:besorolas_helye] + _ebben_html(vj, ig, cx.get('glosszak'), d.get('szabaly'), d.get('nyelvtani_szerep')) + ki[besorolas_helye:]
    nem_az = sum(1 for r in vj.nem_azonosithato if _vj_feloldott(r)) if vj.van else 0
    if nem_az:
        ki += Markup('<p class="megj">%s</p>') % F('szk.nem_azonosithato', n=nem_az)
    if talalt:
        ki += Markup('<details class="szk-jelmagyarazat"><summary>%s</summary>%s</details>') % (F('szk.jelmagyarazat'), _jelmagyarazat_html(talalt))
    if d.get('hu_nyers'):
        # F231 (#12): ahol a tagolt kártya a magyar szócikk szövegének egy részét nem adja vissza (a szótár szavainak kevesebb mint
        # 85%-a áll a kártyán), a teljes szöveg nyitva áll, és a kártya ezt kimondja; különben csukva, biztosítékként
        lef = _lefedettseg(d['hu_nyers'], cx.get('szovegek') or [])
        nyitva = lef < 0.85
        ki += Markup('<details class="szk-teljes"%s><summary>%s</summary>%s%s</details>') % (
            Markup(' open') if nyitva else '', F('szk.teljes_szoveg'),
            Markup('<p class="megj">%s</p>') % F('szk.teljes_nyitva') if nyitva else '',
            _szoveg(szokartya_szoveg.olvasoi(_sor_kulcs_nelkul(d['hu_nyers']), elotte=cx['sorrend'])))
    return _rovidites(K, Markup('<div class="szk" data-nezet="olvaso">%s</div>') % ki, magyar=bool(hu))


def _f_lxx_tobblet(K):
    return {'hiany': True}


def _r_lxx_tobblet(d, K):
    return Markup('<p class="ures">Ez az adat ebben a kiadásban még nem érhető el. Az üres lap itt nem jelenti azt, hogy a versnek nincs '
                  'Septuaginta-többlete vagy számozási eltérése.</p>')


def _f_bdb_angol(K):
    """A nyers angol BDB-szócikk. F230: ahol a tagolt BDB-kártya (`szo.bdb_apparatus`) látszik, az angol eredeti a kártyában áll
    (fordítás nélkül nyitva, fordítással csukva), ezért a nyers blokk nem ismétli; ott marad, ahol a kártya nem látszik (hozzáférési
    szint, kiadás) vagy nincs szakasztáblája."""
    d = _bdb_adat(K)
    if getattr(K, 'bdb_kartya_ok', False):       # F231 (#13): a kártya szakasztábla nélkül is áll
        return None
    return d if (d['en'] or d['hu']) else None


def _r_bdb_angol(d, K):
    """A nyers BDB-szócikk. Kártya nélkül (szakasztábla híján) a magyar fordítás elöl áll, az angol eredeti csukva (F230: a külön magyar blokk
    megszűnt); fordítás nélkül az angol szöveg áll."""
    alias = _alias_megj(d['alias']) if d['alias'] else Markup('')
    en = _rovidites(K, _szoveg(_sor_kulcs_nelkul(d['en']))) if d['en'] else Markup('')
    if d['hu']:
        return alias + _rovidites(K, _szoveg(_sor_kulcs_nelkul(d['hu'])), magyar=True) + (
            Markup('<details class="angol-eredeti"><summary>Angol eredeti</summary>%s</details>') % en if en else Markup(''))
    return alias + en


def _f_lxx_bridge(K):
    return q.lxx_bridge_h(K.con, K.strong)[:10] or None


def _r_lxx_bridge(d, K, irany='h'):
    cimk = K.kozos_szotar([g for _, g in d])
    return _tabla(['Görög Strong', 'Szótő', 'Jelentés', 'Darab'], [[strong_link(K, g), _gor(cimk.get(g, ('', ''))[0]), cimk.get(g, ('', ''))[1] or '', str(c)] for c, g in d])


def _r_sdbh(d, K):
    """A doménkód látható oszlop, ahogy a main-en (F231.17, DT-F231e: a #27 súgóba vitte, a szerkesztő szabálya szerint vissza)."""
    sorok, hu = d if isinstance(d, tuple) else (d, {})
    return _tabla([F('domen.kod'), F('domen.domen'), F('domen.glossza'), F('domen.hivatkozas')],
                  [[a or '', _hu_en(hu.get((a, 'domen', 'glosszak_hu')), b), c or '', str(n or '')] for a, b, c, n in sorok])


def _domen_hu(K, szotar, sorok):
    """F213: a domén magyar neve a `forditasok`-ból (SDBH/SDGNT, `glosszak_hu`, a doménkód a bejegyzés)."""
    return (sorok, q.forditas_bejegyzesek(K.con, szotar, [x[0] for x in sorok])) if sorok else sorok


def _f_sdbh(K):
    return _domen_hu(K, 'SDBH', q.sdbh(K.con, K.strong))


def _f_sece_h(K):
    return q.sece_h(K.con, K.strong)


def _r_szoveg(d, K):
    return _szoveg(d)


def _f_oshl(K):
    lex, hely = q.oshl(K.con, K.strong)
    return (lex, hely) if (lex or hely) else None


def _r_oshl(d, K):
    lex, hely = d
    ki = _tabla(['TWOT', 'BDB-azonosító', 'Nyelv', 'OSHL-azonosító', 'Lemma', 'Átírás', 'Szófaj', 'Angol meghatározás'],
                [[a or '', b or '', c or '', f or '', _heb(g), h or '', i or '', j or ''] for a, b, c, f, g, h, i, j in lex])
    if hely:
        ki += Markup('<h4>BDB-helyek (az első %d)</h4>') % len(hely)
        ki += _lista([Markup('%s %s:%s (%s)') % (k, f, v, b) for b, k, f, v in hely])
    return ki


def _f_oshl_csalad(K):
    d = q.oshl_csalad(K.con, K.strong)
    return d if d is not None else {'nincs_oszlop': True}


def _r_oshl_csalad(d, K):
    """„Rokon szavak” (F99 M1): a gyök és a származékai Strong-linkkel; ha nincs család, kifejezett felirat (nem negatív lelet)."""
    if d.get('nincs_oszlop'):
        return Markup('<p class="ures">Az adatbázisban még nincs OSHL-gyökcsalád adat (a pardes.db újraépítése után jelenik meg).</p>')
    if not d['csaladok']:
        if 'single' in d['tipusok']:
            return Markup('<p class="ures">Nincs OSHL-gyökcsalád: az OSHL a szót családon kívüliként jelöli (single). Nem negatív lelet.</p>')
        return Markup('<p class="ures">Nincs OSHL-gyökcsalád (az OSHL-ben ehhez a szóhoz nincs gyökcsalád-adat). Nem negatív lelet.</p>')
    ki = Markup('')
    for cs in d['csaladok']:
        oid, st, lemma, atiras, szofaj, def_en, gyok = cs['gyok']
        nev = gyok if gyok and gyok != '—' else lemma
        ki += Markup('<h4>Gyök: %s %s</h4>') % (_heb(nev), strong_link(K, st) if st and st != '—' else Markup('(Strong-szám nélküli gyök-bejegyzés)'))
        sorok = []
        for t_oid, t_st, t_lemma, t_atiras, t_szofaj, t_def in cs['tagok']:
            sorok.append([strong_link(K, t_st) if t_st and t_st != '—' else '—', _heb(t_lemma), t_atiras or '', t_szofaj or '', t_def or ''])
        if sorok:
            ki += _tabla(['Strong', 'Lemma', 'Átírás', 'Szófaj', 'Angol meghatározás'], sorok)
        else:
            ki += Markup('<p class="ures">A gyök-bejegyzésnek nincs felsorolt származéka.</p>')
    return ki


def _f_tbesh(K):
    sorok = q.tbesh(K.con, K.strong)
    if not sorok:
        return sorok
    # F213: a glosszák magyarul (`glosszak_heber_hu`) és a szócikk magyar fordítása (`forditasok`, TBESH), ha van
    return sorok, q.glosszak_heber_hu_angol(K.con, K.strong), q.forditas_bejegyzesek(K.con, 'TBESH', [K.strong])


_BR_RE = re.compile(r'<br\s*/?>', re.I)


def _br_szoveg(s):
    """F230: a forrásszöveg `<br>` jelölője sortörés (nem nyers szöveg); minden más escape-elt."""
    return Markup('<br>').join(escape(x.strip()) for x in _BR_RE.split(s or ''))


def _r_tbesh(d, K):
    sorok, gl, ford = d if isinstance(d, tuple) else (d, {}, {})
    ki = _tabla(['Szó', 'Átírás', 'Morf', 'Gloss', 'Jelentés'], [[_heb(a), b or '', c or '', _hu_en(gl.get(dd), dd), _br_szoveg(f)] for a, b, c, dd, f in sorok])
    teljes = next((f for (e, j, m), f in ford.items() if m == 'forditas_hu'), '')
    if teljes:
        ki += Markup('<p class="megj">A szócikk magyarul:</p>') + _szoveg(teljes)
    return ki


def _f_tw(K):
    sorok = q.tw(K.con, K.strong)
    if not sorok:
        return sorok
    return sorok, q.forditas_bejegyzesek(K.con, 'tW_szocikkek', [x[0] for x in sorok])     # F213: a tW magyar fordítása


_MD_LINK_RE = re.compile(r'\[([^\]]*)\]\([^)]*\)')
_MD_FELKOV_RE = re.compile(r'(\*\*|__)(?=\S)(.+?)(?<=\S)\1')
_MD_KOV_RE = re.compile(r'(?<![\w*])\*(?=[^\s*])([^*]+?)(?<=[^\s*])\*(?![\w*])')


def _md_inline(s):
    """Soron belüli Markdown (translationWords): a hivatkozás csak a szövegét adja (a rc:// és a ../kt/x.md cél a szó-lapon nem
    követhető), **x** / __x__ → <strong>, *x* → <em>; minden más escape-elt szöveg."""
    s = _MD_LINK_RE.sub(lambda m: m.group(1), s)
    h = str(e(s))
    h = _MD_FELKOV_RE.sub(lambda m: '<strong>%s</strong>' % m.group(2), h)
    h = _MD_KOV_RE.sub(lambda m: '<em>%s</em>' % m.group(1), h)
    return Markup(h)


def _md_tw(szoveg, cim=None):
    """A translationWords-szócikk Markdownja HTML-lé (N-F99a). Az adatban a sortörés szó szerinti perjel+n (két karakter); a
    fejléc-sorok (#, ##), a `* ` felsorolás és a bekezdések kapnak elemet. Az első, a blokk címével azonos `# cím` sor kimarad
    (a blokk h4-e már kiírja). Nyers perjel+n, `#` vagy `*` jel a kimenetben nem maradhat."""
    sorok = (szoveg or '').replace('\\n', '\n').split('\n')
    ki, lista, elso = [], [], True
    def lista_zar():
        if lista:
            ki.append(Markup('<ul class="lista">%s</ul>') % Markup('').join(Markup('<li>%s</li>') % x for x in lista))
            lista.clear()
    for sor in sorok:
        t = sor.strip()
        if not t:
            lista_zar()
            continue
        m = re.match(r'^(#{1,6})\s+(.*)$', t)
        if m:
            lista_zar()
            if elso and len(m.group(1)) == 1 and (cim is None or m.group(2).strip() == (cim or '').strip()):
                elso = False
                continue
            ki.append(Markup('<h5>%s</h5>') % _md_inline(m.group(2)))
        elif re.match(r'^[*\-]\s+', t):
            lista.append(_md_inline(re.sub(r'^[*\-]\s+', '', t)))
        else:
            lista_zar()
            ki.append(Markup('<p>%s</p>') % _md_inline(t))
        elso = False
    lista_zar()
    return Markup('<div class="szoveg gordul">%s</div>') % Markup('').join(ki)


def _r_tw(d, K):
    sorok, hu = d if isinstance(d, tuple) else (d, {})
    ki = Markup('')
    for twid, kat, cim, sz in sorok:
        cim_hu = hu.get((twid, 'cim', 'glosszak_hu'), '')
        szoveg_hu = next((f for (e, j, m), f in hu.items() if e == twid and m == 'forditas_hu'), '')
        ki += Markup('<h4>%s <span class="megj">(%s, %s)</span></h4>') % (_hu_en(cim_hu, cim), kat or '', twid)
        if szoveg_hu:
            ki += _md_tw(szoveg_hu) + Markup('<details class="angol-eredeti"><summary>Angol eredeti</summary>%s</details>') % _md_tw(sz, cim)
        else:
            ki += _md_tw(sz, cim)
    return ki


def _f_nyelvtani(K):
    """F230: csak a ténylegesen nyelvtani Strong-számnál; a tartalmas szónál a blokk nem jelenik meg (`ures_rejt`)."""
    return q.nyelvtani(K.con, K.strong) or None


def _r_nyelvtani(d, K):
    return Markup('<p>Nyelvtani Strong-szám (%s): %s. %s</p>') % (d[0] or '', d[1] or '', d[2] or '')


# ---------------------------------------------------------------------------------------------------------------------
# görög szó-lap blokkok: K.strong
# ---------------------------------------------------------------------------------------------------------------------
def _f_tbesg(K):
    tb = q.tbesg(K.con, K.strong)
    if not tb:
        return tb
    return tb, q.forditas_bejegyzesek(K.con, 'TBESG', [K.strong])      # F213: a TBESG magyar fordítása (glossza, szócikk)


def _ford_szoveg(ford, angol):
    """F213: a szótári szócikk magyar fordítása elöl (a teljes, ennek híján a jelentésenkénti vagy a részlet), az angol eredeti
    lenyílóban; fordítás nélkül az angol változatlanul."""
    teljes = [f for (e, j, m), f in ford.items() if m == 'forditas_hu' and j == 'teljes']
    reszek = [(j, f) for (e, j, m), f in ford.items() if m == 'forditas_hu' and j != 'teljes']
    if not teljes and not reszek:
        return _szoveg(angol)
    if teljes:
        hu = _szoveg(teljes[0])
    else:
        hu = Markup('').join(Markup('<p class="megj">%s</p>') % ('magyar fordítás (részlet)' if j == 'részlet' else '%s. jelentés magyarul' % j) + _szoveg(f)
                             for j, f in reszek)
    return hu + Markup('<details class="angol-eredeti"><summary>Angol eredeti</summary>%s</details>') % _szoveg(angol)


def _r_tbesg(d, K):
    (szo, atiras, gloss, jel), ford = d if isinstance(d[0], tuple) else (d, {})
    gl_hu = next((f for (e, j, m), f in ford.items() if m == 'glosszak_hu'), '')
    return _tabla(['Szó', 'Átírás', 'Gloss'], [[_gor(szo), atiras or '', _hu_en(gl_hu, gloss)]]) + _ford_szoveg(ford, jel)


def _f_thayer(K):
    return q.thayer(K.con, K.strong)


def _f_magyar_gorog(K):
    """F231: a Thayer-szókártya adatai: a szakaszok (útvonal, jel), a magyar fordítás szakaszonként, az angol szakaszszöveg, a vers →
    jelentéspont sorok és a jóváhagyott címkék. None, ha nincs Thayer-szakasztábla és fordítás sem."""
    sorok4 = q.thayer_szakasz_sorok(K.con, K.strong, szoveggel=True)
    th = [r for r in q.magyar_gorog(K.con, K.strong) if r[0] == 'Thayer']
    if not sorok4 and not th:
        return None
    angol_ok = getattr(K, 'thayer_ok', True)
    return {'szakaszok': [r[:3] for r in sorok4], 'th': th, 'en': {r[0]: r[3] for r in sorok4} if angol_ok else {},
            'sorok': q.thayer_vers_pontok(K.con, K.strong, None), 'cimke': q.thayer_cimkek(K.con, K.strong)}


# F187 (a #186 T4-e): a Thayer vers -> jelentéspont hozzárendelés mért pontossága; egyetlen forrás a `konfig/thayer_pontossag.toml`
# (F231: a lapon nem áll, mint a BDB-é sem, DT733; a módszertani dokumentáció és a teszt olvassa)
THAYER_PONTOSSAG = _bdb_pontossag_betolt('thayer_pontossag.toml')
THAYER_MERT_PONTOSSAG = 'Mért pontosság (%s, %s): %s%% (95%%-os konfidencia-intervallum: %s–%s%%).' % (
    THAYER_PONTOSSAG['leiras'], THAYER_PONTOSSAG['datum'],
    _szazalek(100.0 * THAYER_PONTOSSAG['talalt'] / THAYER_PONTOSSAG['minta']),
    _szazalek(THAYER_PONTOSSAG['ci_also']), _szazalek(THAYER_PONTOSSAG['ci_felso']))
_TH_SZ = re.compile(r'^sz(\d+)$')
_TH_REF = re.compile(r'(?:(?<![\w])(?:[1-3]\s?)?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,5}\.?\s)?(?<![\d:])(\d{1,3}):(\d{1,3})(?:\s*[-–]\s*\d{1,3})?')
_TH_FOLYT = re.compile(r'\s*,\s*(\d{1,3})(?![\d:])(?:\s*[-–]\s*\d{1,3})?')


def _th_jel(utvonal, jel):
    """A Thayer-szakasz olvasói jele az útvonalból (`A.I/2/b` → „A.I 2.b”, `-/1/-` → „1”); a fej és a tagolatlan: ''."""
    if utvonal in ('fej', 'tagolatlan', 'cim', ''):
        return ''
    r = [x for x in utvonal.split('/')]
    elol = r[0] if r and r[0] != '-' else ''
    szam = '.'.join(x for x in r[1:] if x and x != '-')
    return ('%s %s' % (elol, szam)).strip() or (jel or '').strip(' .')


class _ThayerJelolo:
    """A Thayer-szakasz szövegének hivatkozásai a vers → jelentéspont tábla soraira (a szakasz sorai sorrendben, a BDB `VersJelolo`
    mintájára): a hivatkozás a feloldott Károli-versre mutat; a lap verse kiemelve."""

    def __init__(self, sorok, ig, slug):
        self.ig, self.slug, self.sorok, self.mutato = ig, slug or {}, defaultdict(list), {}
        for sz, f, v, kv in sorok:
            self.sorok[sz].append([f, v, kv, False])

    def db(self, szakasz):
        return len(self.sorok.get(szakasz, ()))

    def _link(self, szakasz, fej, vers, szoveg):
        for r in self.sorok.get(szakasz, ()):
            if not r[3] and r[0] == fej and r[1] == vers and r[2]:
                r[3] = True
                m = re.match(r'^(.+?) (\d+):(\d+)$', r[2])
                sl = self.slug.get(m.group(1)) if m else None
                if sl:
                    return Markup('<a class="igehely%s" href="/%s/%s/%s" title="%s">%s</a>') % (
                        ' bdb-itt' if self.ig and r[2] == self.ig else '', sl, m.group(2), m.group(3), F('szk.feloldva', ig=r[2]), szoveg)
        return escape(szoveg)

    def szoveg(self, s, szakasz):
        ki, poz = Markup(''), 0
        for m in _TH_REF.finditer(s or ''):
            if m.start() < poz:
                continue
            ki += escape(s[poz:m.start()]) + self._link(szakasz, m.group(1), m.group(2), m.group(0))
            poz = m.end()
            while True:
                f = _TH_FOLYT.match(s, poz)
                if not f:
                    break
                ki += escape(s[poz:f.start(1)]) + self._link(szakasz, m.group(1), f.group(1), f.group(1)) + escape(s[f.end(1):f.end()])
                poz = f.end()
        return ki + escape((s or '')[poz:])


def _r_magyar_gorog(d, K):
    """F231 (#21, #22, #25): a Thayer-szókártya a BDB-kártya modelljével: a jelentések rendje a Thayer szerint (a pontok a szakasztábla
    útvonalából, a meghatározás a lap szabályával: `szotari_glossza.thayer_glossza`, a jóváhagyott címkével), alatta szakaszonként a
    szöveg egyben: magyarul, ahol van, különben ugyanabban a kártyában az angol eredeti (nyitva); magyar szövegnél az angol csukva.
    A szöveg hivatkozásai kattinthatók, a vers szónézetéből a vers helye kiemelve; ott „A Thayer besorolása” (a vers → jelentéspont
    tábla szerint, pont tippelése nélkül)."""
    szakaszok, cimke = d['szakaszok'], d['cimke']
    hu = {_TH_SZ.match(jsz).group(1): fh for _s, jsz, fh, _m in d['th'] if _TH_SZ.match(jsz or '')}
    egyeb_hu = [fh for _s, jsz, fh, _m in d['th'] if not _TH_SZ.match(jsz or '')]
    tj = _ThayerJelolo(d['sorok'], K.ig, getattr(K.kozos, 'slug', None))
    pontok = []           # [(utvonal, [sorszam])] a szakasztábla sorrendjében, útvonalanként egyszer
    for n, ut, _jel in szakaszok:
        p = next((p for p in pontok if p[0] == ut), None)
        if p:
            p[1].append(n)
        else:
            pontok.append((ut, [n]))
    van_hu = bool(hu or egyeb_hu)
    ki = Markup('<span class="allapot%s">%s</span>') % ('' if van_hu else ' folyamat',
                                                         F('szk.allapot_forditva_rovid') if van_hu else F('szk.allapot_angol'))
    nevek, test, tartalom = {}, Markup(''), []
    for ut, sorok in pontok:
        jel = _th_jel(ut, '')
        szov_hu = [hu[n] for n in sorok if n in hu]
        szov_en = [d['en'].get(n, '') for n in sorok if d['en'].get(n)]
        if ut == 'fej':
            gl = next((g for g in (szotari_glossza.thayer_fej_glossza(s) for s in szov_hu) if g), '')
        else:
            gl = next((g for g in (szotari_glossza.thayer_glossza(jel, cimke.get(ut, ''), s) for s in (szov_hu or [''])) if g), '')
            if not gl and szov_hu:
                gl = szotari_glossza.thayer_csak_alak(' '.join(szov_hu))
        pot = not gl
        if pot:
            gl = cimke.get(ut, '') or szokartya_szoveg.elso_tagmondat(' '.join(szov_hu or szov_en))
        dom = 'th-%s' % sorok[0]
        db = sum(tj.db(n) for n in sorok)
        cim = jel or F('szk.th_szocikk_eleje')
        nevek.update({n: (dom, Markup('%s — %s') % (cim, gl) if gl else Markup('%s') % cim) for n in sorok})
        if ut != 'fej':
            tartalom.append((dom, jel, gl, pot, db))
        bek = Markup('')
        for n in sorok:
            if n in hu:
                bek += Markup('<p class="szk-szoveg jsz">%s</p>') % tj.szoveg(hu[n], n)
            elif d['en'].get(n):
                bek += Markup('<p class="szk-szoveg jsz" lang="en">%s</p>') % tj.szoveg(d['en'][n], n)
        angol = Markup('')
        if szov_hu and szov_en:
            angol = Markup('<details class="szk-en"><summary>%s</summary>%s</details>') % (F('szk.angol_eredeti'), Markup('').join(
                Markup('<p class="szk-en-szoveg" lang="en">%s</p>') % escape(t) for t in szov_en))
        if not bek and not szov_en:
            bek = Markup('<p class="szk-szoveg">%s</p>') % F('szk.forditasra_var')
        fej_sor = Markup('<span class="szk-jelszam">%s</span>') % jel if jel else Markup('')
        test += Markup('<li id="%s" class="szk-jel"><p class="szk-alcim">%s%s%s</p>%s<div class="szk-also">%s</div></li>') % (
            dom, fej_sor, Markup('<span class="szk-glossza%s">%s</span>') % (' szk-potcim' if pot else '', gl) if gl else '',
            _helyek_pontos(db) if db else '', bek, angol)
    if K.ig:
        vp = q.thayer_vers_pontok(K.con, K.strong, K.ig)
        nyt = q.vers_nyelvtani(K.con, K.strong)      # F241-K45 (DT-F241z): a nyelvtani szó szerepe, nem jelentéspont
        if vp is None:
            itt = F('szk.besorolas_nincs_tabla')
        elif not vp:
            itt = F('szk.szabaly_nyelvtani', szerep=nyt[0], glossza=nyt[1]) if nyt else F('szk.th_nem_idezi')
        else:
            lat, ki_p = set(), []
            for szn, ut in vp:
                dom, nev = nevek.get(szn) or ('', Markup('%s') % (_th_jel(ut, '') or F('szk.th_szocikk_eleje')))
                if (dom, str(nev)) not in lat:
                    lat.add((dom, str(nev)))
                    ki_p.append(Markup('<a href="#%s">%s</a>') % (dom, nev) if dom else nev)
            itt = Markup('%s %s') % (F('szk.th_besorolas_pont'), Markup('; ').join(ki_p))
            if nyt:
                itt = Markup('%s %s') % (F('szk.szabaly_nyelvtani', szerep=nyt[0], glossza=nyt[1]), itt)
        ki += Markup('<div class="bdb-ebben"><p><b>%s</b></p><p>%s</p></div>') % (F('szk.th_besorolas_cim', ig=K.ig), itt)
    if len(tartalom) > 1:
        ki += Markup('<nav class="szk-tj" aria-label="%s"><p class="szk-tj-cim">%s</p><ol>%s</ol></nav>') % (
            F('szk.th_rendje'), F('szk.th_rendje'), Markup('').join(
                Markup('<li class="szk-tj-sor"><a href="#%s"><span class="szk-jelszam">%s</span><span class="szk-tj-gl%s">%s</span>'
                       '<span class="szk-tj-db">%s</span></a></li>') % (dom, jel or '·', ' szk-potcim' if pot else '', gl,
                                                                        F('szk.hivatkozas_db', n=db) if db else '')
                for dom, jel, gl, pot, db in tartalom))
    ki += Markup('<ol class="szk-jelentesek">%s</ol>') % test
    if egyeb_hu:
        ki += Markup('').join(Markup('<p class="szk-szoveg jsz">%s</p>') % escape(t) for t in egyeb_hu)
    return Markup('<div class="szk" data-nezet="olvaso">%s</div>') % ki


def _ures_magyar_gorog(K):
    """F230: fordítás nélkül nem „üres eredmény”, hanem a hiányzó fordítás jelzése (a BDB-kártya szövegével): az angol Thayer-szócikk a
    `szo.thayer` blokkban áll (ha az a szinten/kiadásban látszik: `K.thayer_ok`). Ha az sincs, a szokásos üres jelzés."""
    if getattr(K, 'thayer_ok', True) and q.thayer(K.con, K.strong):
        return Markup('<p class="ures">Magyar fordítás nincs · az angol eredeti áll.</p>')
    return _ures()


def _f_ubs_dbh(K):
    if not K.strong or K.strong[0] != 'H':
        return None
    return q.ubs_dbh_szo(K.con, K.strong) or None


def _r_ubs_dbh(d, K):
    """Az UBS-azonosító látható oszlop, ahogy a main-en (F231.17, DT-F231e: a #27 súgóba vitte, a szerkesztő szabálya szerint vissza)."""
    return _tabla([F('ubs.azonosito'), F('ubs.domen'), F('ubs.glossza_hu'), F('ubs.definicio_hu'), F('ubs.glossza_en'), F('ubs.definicio_en')],
                  [[lex, dom or '', gh or F('szk.forditasra_var'), dh or F('szk.forditasra_var'), ge or '', de or '']
                   for lex, dom, de, ge, dh, gh in d])


def _f_usz(K):
    n, v, versek = q.usz(K.con, K.strong)
    if not n:
        return None
    jel, _ref = q.ubs_dntg(K.con, K.strong)
    return n, v, versek, q.usz_lanc(K.con, K.strong), q.ubs_dntg_versek(K.con, K.strong, [ig for ig, _t in versek]),         {lex: gl for lex, _dom, _def, gl in jel}


def _r_usz(d, K):
    """F231 (#28): a szám, a látható versek száma kimondva, és versenként az UBS DNTG jelentése (a glosszája; az azonosító csak súgóban)."""
    n, v, versek, lanc, ubs, glossza = d
    ki = Markup('<p>%s</p>') % F('usz.osszeg', n=n, v=v)
    if lanc:
        ki += Markup('<p class="megj">%s</p>') % F('usz.lanc', n=n, lanc=lanc, egesz=n - lanc)
    if len(versek) < v:
        ki += Markup('<p class="megj">%s</p>') % F('usz.elso', db=len(versek), v=v)
    sorok = []
    for ig, t in versek:
        lexek = ubs.get(ig, [])
        sorok.append([ig_link(K, ig), t, Markup('; ').join(Markup('<span title="%s">%s</span>') % (F('usz.ubs_sugo', lex=x), glossza.get(x) or x)
                                                           for x in lexek)])
    return ki + _tabla([F('usz.oszlop_igehely'), F('usz.oszlop_karoli'), F('usz.oszlop_ubs')], sorok)


def _f_heber_hatter(K):
    return q.lxx_bridge_g(K.con, K.strong)[:10] or None


def _r_heber_hatter(d, K):
    cimk = K.kozos_szotar([h for _, h in d])
    return _tabla(['Héber Strong', 'Szótő', 'Jelentés', 'Darab'], [[strong_link(K, h), _heb(cimk.get(h, ('', ''))[0]), cimk.get(h, ('', ''))[1] or '', str(c)] for c, h in d])


def _f_sdgnt(K):
    return _domen_hu(K, 'SDGNT', q.sdgnt(K.con, K.strong))


def _f_sece_g(K):
    return q.sece_g(K.con, K.strong)


def _f_lsj(K):
    sz = q.lsj(K.con, K.strong)
    return (sz, q.forditas_bejegyzesek(K.con, 'LSJ', [K.strong])) if sz else sz     # F213: az LSJ magyar fordítása


def _ures_lsj(K):
    """F0.43: ahol az `lsj` táblában a szónak üres szövegű sora van (`adat/lsj_forras_javitas.tsv` `nincs_szocikk` döntése: a nyers modul
    pótszövege — név-helyőrző, Strong-mondat — kiesett), a forrás határát mondja ki a blokk, a szöveg helyett; ahol nincs sor
    (nincs döntés), a szokásos üres jelzés áll."""
    if K.strong and q.lsj_dontott_nincs(K.con, K.strong):
        return Markup('<p class="ures">%s</p>') % F('lsj.nincs_szocikk')
    return _ures()


def _r_lsj(d, K):
    sz, ford = d if isinstance(d, tuple) else (d, {})
    return _ford_szoveg(ford, sz)


def _f_mcged(K):
    return q.mcged(K.con, K.strong)


def _r_mcged(d, K):
    return _tabla(['GK-szám', 'Lemma', 'Átírat', 'Gyakoriság', 'Glossza'], [[a or '', _gor(b), c or '', str(dd or ''), f or ''] for a, b, c, dd, f in d])


def _f_ubs_dntg(K):
    jel, ref = q.ubs_dntg(K.con, K.strong)
    return (jel, ref) if (jel or ref) else None


def _r_ubs_dntg(d, K):
    """F231 (#27): az UBS DNTG jelentései jelentésenként: domén, definíció és glosszák (a magyar fordítás elöl, ha van), alatta a
    jelentés előfordulásai egy sorban, ismétlés nélkül. A belső azonosító (15 jegyű lexid) nem látható, csak súgóban."""
    jel, ref = d
    hu = {}
    for (lex, _jsz, mezo), fh in q.forditas_bejegyzesek(K.con, 'UBS_DNTG', [x[0] for x in jel]).items():     # a bejegyzés kulcsa a lexid (entry_id)
        hu.setdefault(lex, {})[mezo] = fh
    helyek = defaultdict(list)
    for lex, ig in ref:
        if ig not in helyek[lex]:
            helyek[lex].append(ig)
    ki = Markup('')
    for i, (lex, dom, defi, gl) in enumerate(jel, 1):
        h = hu.get(lex, {})
        cim = h.get('glosszak_hu') or gl or ''
        # F231.17 (DT-F231e): az azonosító látható, ahogy a main táblázatában
        ki += Markup('<div class="ubs-jelentes" title="%s"><p><b>%d. %s</b>%s <span class="megj">%s</span></p>%s%s</div>') % (
            F('usz.ubs_sugo', lex=lex), i, cim, Markup(' · <span class="megj">%s</span>') % dom if dom else '',
            F('ubs.azonosito_sor', lex=lex),
            Markup('<p>%s</p>') % (h.get('definicio_hu') or defi or ''),
            Markup('<p class="megj">%s %s</p>') % (F('ubs.elofordulasok', db=len(helyek[lex])),
                                                     Markup(', ').join(ig_link(K, ig) for ig in helyek[lex])) if helyek.get(lex) else '')
    if len(ref) >= 40:
        ki += Markup('<p class="megj">%s</p>') % F('ubs.elso40')
    return ki


# ---------------------------------------------------------------------------------------------------------------------
# a regiszter
# ---------------------------------------------------------------------------------------------------------------------
B = Blokk


def _csukva(render, felirat='blokk.forrasszoveg'):
    """F231 (#21, #36): a nyers forrásszöveg és a csempék adatát ismétlő táblázat lenyílóban, a felirat a fordítótáblából. F231.17:
    a lenyíló alapból nyitva, ahogy a main-en a tartalom nyitva állt (a szerkesztő szabálya: ami a main-en látszott, az látsszon);
    az olvasó becsukhatja."""
    def f(d, K):
        t = render(d, K)
        return Markup('<details class="forrasszoveg" open><summary>%s</summary>%s</details>') % (F(felirat), t) if t else t
    return f


def _jelleg_hu(i):
    """F213: a blokk jellege a magyar fordítással: az adat i-edik eleme a magyar rész; ha nem üres, a „modell-kimenet” is áll."""
    def f(d):
        return ('forras', 'modell') if isinstance(d, tuple) and len(d) > i and d[i] else ('forras',)
    return f


REGISZTER = [
    # vers-lap
    B('vers.karoli', 'vers', 'Károli-szöveg', 'forras', ('vers',), _f_karoli, _r_karoli),
    B('vers.versszamozas', 'vers', 'Versszámozás (MT / KJV)', 'forras', ('vers_szamozas',), _f_versszamozas, _r_versszamozas),
    B('vers.lxx_versszam', 'vers', 'LXX-versszám', 'forras', ('lxx_versszam',), _f_lxx_versszam, _r_lxx_versszam),
    B('vers.heber_csempe', 'vers', 'Héber szöveg', ('forras', 'gepi'), ('token_eredeti', 'token_macula', 'lxx_token', 'morf_kulcs_heber', 'morf_nyelv_aramai'), _f_heber_csempe, _r_heber_csempe,
      'szavankénti csempék; a táblázatos nézet alább'),
    B('vers.lxx_csempe', 'vers', 'Septuaginta (LXX, Rahlfs)', 'forras', ('lxx_token',), _f_lxx_csempe, _r_lxx_csempe, 'szavankénti csempék; a táblázatos nézet alább'),
    B('vers.par', 'vers', 'Károli–Strong párosítás', 'modell', ('token_par',), _f_par, _csukva(_r_par, 'blokk.tablazatos'), 'a pontozott aláhúzás a szövegben is modell-kimenet'),
    B('vers.eredeti', 'vers', 'Eredeti szavak (TAHOT / TAGNT)', 'forras', ('token_eredeti',), _f_eredeti, _csukva(_r_eredeti, 'blokk.tablazatos')),
    B('vers.macula_morf', 'vers', 'Igealak-kód és szófaj (Macula)', 'forras', ('token_macula',), _f_macula, _csukva(_r_macula_morf, 'blokk.tablazatos')),
    B('vers.macula_gorog', 'vers', 'Héber–görög párosítás szavanként (Macula)', 'forras', ('token_macula',), _f_macula, _csukva(_r_macula_gorog, 'blokk.tablazatos')),
    B('vers.lxx_szavak', 'vers', 'Görög szóalak és LXX-vers szavai (LXX_OS)', 'forras', ('lxx_token',), _f_lxx_szavak, _csukva(_r_lxx_szavak, 'blokk.tablazatos')),
    B('vers.bsb', 'vers', 'Angol szavak szavanként (BSB)', ('forras', 'gepi'), ('bsb',), _f_bsb, _r_angol, ures_html=_ures_bsb),
    B('vers.kjv', 'vers', 'Angol szavak szavanként (KJV + Strong)', ('forras', 'gepi'), ('kjv',), _f_kjv, _r_angol, 'a Strong-címkék GPL-eredetűek: nyilvános kiadásból kimarad'),
    B('vers.nave', 'vers', 'Témák (Nave, versekre bontva)', ('forras', 'gepi'), ('nave_vers', 'nave_basokant', 'nave_tema_hu'), _f_nave, _r_nave),
    B('vers.tipnr', 'vers', 'Tulajdonnevek (TIPNR)', ('forras', 'gepi'), ('tipnr',), _f_tipnr, _r_tipnr),
    B('vers.morf_hu', 'vers', 'Az igealak magyar feloldása', 'gepi', ('morf_kulcs_heber', 'token_macula', 'morf_nyelv_aramai'), _f_morf_hu, _csukva(_r_morf_hu, 'blokk.tablazatos')),
    B('vers.motivum', 'vers', 'Motívumadat (adatréteg)', 'forras', ('elofordulasok', 'motivumok', 'vers'), _f_motivum, _r_motivum, 'soronként saját proveniencia-mező; az előző/következő előfordulás a kánoni sorrendből'),
    B('vers.tanulmany', 'vers', 'Tanulmányok erről a versről', ('forras', 'gepi'), ('tanulmany', 'tanulmany_tartomany', 'tanulmany_hivatkozas'), _f_tanulmany, _r_tanulmany,
      'a tanulmány saját szöveg; a szakasz-jegyzék a címsorokból és a hivatkozásokból gépi úton készül', opcionalis=True),
    B('vers.kapcsolat', 'vers', 'Igehely-kapcsolatok (adatréteg)', 'forras', ('kapcsolatok',), _f_kapcsolat, _r_kapcsolat),
    B('vers.lxx_dontes', 'vers', 'LXX-fordítói döntések (adatréteg)', 'forras', ('lxx_dontesek',), _f_lxx_dontes, _r_lxx_dontes, 'soronként saját proveniencia-mező'),
    B('vers.lxx_par', 'vers', 'LXX versszintű együttelőfordulás', 'forras', ('lxx_versszintu_parok',), _f_lxx_par, _r_lxx_par, 'együttelőfordulás a versben, nem szóillesztés'),
    B('vers.lxx_tobblet', 'vers', 'LXX többlet és számozási eltérés', 'forras', (), _f_lxx_tobblet, _r_lxx_tobblet, 'az adat ebben a kiadásban még nem érhető el',
      forras_szoveg='a Septuaginta-többlet és a versszámozási eltérések táblái (a licenc a betöltéskor rögzül; ebben a kiadásban még nincsenek betöltve)'),
    B('vers.tsk', 'vers', 'Kereszthivatkozások (TSK)', 'forras', ('tsk',), _f_tsk, _r_tsk),
    B('vers.kh', 'vers', 'Károli-kereszthivatkozások', 'forras', ('kh',), _f_kh, _r_kh),
    B('vers.ubs', 'vers', 'UBS-jelentés az előfordulásra', 'forras', ('ubs_dbh_referenciak', 'ubs_dbh_jelentesek'), _f_ubs, _r_ubs),
    # héber szó-lap
    B('szo.szotar', 'szo', 'Strong-szótár', 'forras', ('strong_szotar', 'glosszak_heber_hu'), _f_szotar, _r_szotar, jelleg_fn=_jelleg_hu(1)),
    B('szo.elofordulas', 'szo', 'Előfordulás, könyvek száma', 'gepi', ('token_strong',), _f_elofordulas, _r_elofordulas),
    B('szo.ebben', 'szo_h', 'Ebben a versben', ('forras', 'gepi', 'modell'), ('token_par', 'token_eredeti', 'token_macula', 'lxx_token', 'ubs_dbh_referenciak', 'ubs_dbh_jelentesek', 'morf_kulcs_heber', 'morf_nyelv_aramai', 'glosszak_heber_hu', 'strong_szotar', 'forditasok'), _f_ebben, _r_ebben, vers_kell=True,
      kovet=('vers.ubs', 'vers.heber_csempe', 'vers.par')),     # az UBS DBH-, a héber csempe- és a párosítás-adat blokkjainak láthatóságát követi
    B('szo.karoli_alakok', 'szo', 'Károli-alakok és pontosság', 'modell', ('token_par',), _f_karoli_alakok, _r_karoli_alakok),
    # F104: a vers szerinti jelölés táblái is a forrássorban (a vers -> jelentés tábla; a TAHOT-jelenlét és a Macula-morfológia, DT-F104a)
    # F213: a szókártya; a tagolás a javított szakasztáblából, a forrás egyszer, a blokk alján (a regiszter forrássora)
    B('szo.bdb_apparatus', 'szo_h', 'Szótár: BDB-szócikk (Brown–Driver–Briggs)', ('forras', 'modell', 'gepi'),
      ('bdb', 'bdb_alias', 'forditasok', 'bdb_vers_jelentes', 'token_eredeti', 'token_macula', 'morf_kulcs_heber', 'morf_nyelv_aramai',
       'szotar_szakasz_cimke', 'elofordulasok'),
      _f_bdb_apparatus, _r_bdb_apparatus,
      jelleg_fn=lambda d: ('forras', 'modell', 'gepi') if d.get('hu') or d.get('hu_szoveg') else ('forras', 'gepi')),     # modell-kimenet csak a magyar fordításból készült bontásnál
    B('szo.bdb_angol', 'szo_h', 'BDB-szócikk (nyers szöveg)', 'forras', ('bdb', 'bdb_alias'), _f_bdb_angol, _r_bdb_angol,
      'ahol a Strong-számnak nincs saját szócikke, a rokon szám szócikke áll', ures_rejt=True,       # a magyar szöveg (kártya nélkül) csak ott áll, ahol a `forditasok` olvasható (K.magyar_ok)
      jelleg_fn=lambda d: ('forras', 'modell') if d.get('hu') else ('forras',)),
    B('szo.lxx_bridge', 'szo_h', 'Görög megfelelő (Septuaginta)', 'forras', ('lxx_bridge',), _f_lxx_bridge, _r_lxx_bridge),
    B('szo.ubs_dbh', 'szo_h', 'UBS DBH jelentések (a teljes szócikk, magyar fordítással)', ('forras', 'modell'), ('ubs_dbh_jelentesek', 'forditasok'), _f_ubs_dbh, _r_ubs_dbh,
      'CC BY-SA 4.0 (UBS); a magyar glossza és definíció modell-kimenet'),
    B('szo.sdbh', 'szo_h', 'Szemantikai domén (SDBH)', 'forras', ('sdbh_domenek', 'forditasok'), _f_sdbh, _r_sdbh, 'üres eredmény nem negatív lelet',
      jelleg_fn=_jelleg_hu(1)),
    B('szo.sece_h', 'szo_h', 'SECE-szócikk (héber)', 'forras', ('sece_h',), _f_sece_h, _r_szoveg),
    B('szo.oshl', 'szo_h', 'OSHL: TWOT- és BDB-azonosító, BDB-helyek', 'forras', ('oshl_lexikalis_index', 'oshl_bdb_igehelyek'), _f_oshl, _r_oshl),
    B('szo.oshl_csalad', 'szo_h', 'Rokon szavak (OSHL-gyökcsalád)', 'forras', ('oshl_lexikalis_index',), _f_oshl_csalad, _r_oshl_csalad,
      'az OSHL <etym> eleme: a gyök és a származékai; üres család nem negatív lelet'),
    B('szo.tbesh', 'szo_h', 'Bővített Strong-szócikk (TBESH)', ('forras', 'gepi'), ('tbesh', 'glosszak_heber_hu', 'forditasok'), _f_tbesh, _r_tbesh,
      jelleg_fn=lambda d: ('forras', 'gepi', 'modell') if isinstance(d, tuple) and (d[2] or any(r[3] in d[1] for r in d[0])) else ('forras', 'gepi')),
    B('szo.tw_h', 'szo_h', 'translationWords', 'forras', ('tw_szocikkek', 'forditasok'), _f_tw, _r_tw, jelleg_fn=_jelleg_hu(1)),
    B('szo.nyelvtani', 'szo_h', 'Nyelvtani Strong-számok szűrése', 'gepi', ('grammatikai_strongok',), _f_nyelvtani, _r_nyelvtani, ures_rejt=True),
    # görög szó-lap (F231, #21: a héber lap blokksorát követi: Strong-szótár, Előfordulás, Károli-alakok (közös, 'szo'), a szókártya,
    # ÚSZ-előfordulás, héber háttér, SDGNT, UBS DNTG; a nyers forrásszövegek alul, csukva)
    B('szo.magyar_gorog', 'szo_g', F('blokk.szo.magyar_gorog'), ('modell', 'gepi'), ('forditasok', 'thayer_szakaszok', 'thayer_vers_jelentes'), _f_magyar_gorog, _r_magyar_gorog,
      ures_html=_ures_magyar_gorog, jelleg_fn=lambda d: ('modell', 'gepi') if d.get('th') else ('forras', 'gepi')),
    B('szo.usz', 'szo_g', 'ÚSZ-előfordulás és versek', 'forras', ('token_strong', 'vers', 'ubs_dntg_jelentesek', 'ubs_dntg_referenciak'), _f_usz, _r_usz),
    B('szo.heber_hatter', 'szo_g', 'Héber háttér (Septuaginta)', 'forras', ('lxx_bridge',), _f_heber_hatter, _r_heber_hatter),
    B('szo.sdgnt', 'szo_g', 'Szemantikai domén (SDGNT)', 'forras', ('sdgnt_domenek', 'forditasok'), _f_sdgnt, _r_sdbh, 'üres eredmény nem negatív lelet',
      jelleg_fn=_jelleg_hu(1)),
    B('szo.ubs_dntg', 'szo_g', 'UBS DNTG jelentés', 'forras', ('ubs_dntg_jelentesek', 'ubs_dntg_referenciak'), _f_ubs_dntg, _r_ubs_dntg),
    B('szo.tbesg', 'szo_g', F('blokk.szo.tbesg'), 'forras', ('tbesg', 'forditasok'), _f_tbesg, _csukva(_r_tbesg), jelleg_fn=_jelleg_hu(1)),
    B('szo.thayer', 'szo_g', F('blokk.szo.thayer'), 'forras', ('thayer',), _f_thayer, _csukva(_r_szoveg)),
    B('szo.lsj', 'szo_g', 'LSJ', 'forras', ('lsj', 'forditasok'), _f_lsj, _csukva(_r_lsj), jelleg_fn=_jelleg_hu(1), ures_html=_ures_lsj),
    B('szo.mcged', 'szo_g', 'MCGED (Mounce)', 'forras', ('mcged',), _f_mcged, _r_mcged, 'nem kereskedelmi: kereskedelmi kiadásból kimarad'),
    B('szo.sece_g', 'szo_g', 'SECE-szócikk (görög)', 'forras', ('sece_g',), _f_sece_g, _csukva(_r_szoveg)),
    B('szo.tw_g', 'szo_g', 'translationWords', 'forras', ('tw_szocikkek', 'forditasok'), _f_tw, _r_tw, jelleg_fn=_jelleg_hu(1)),
]
BLOKK_ID = {b.id: b for b in REGISZTER}
assert len(BLOKK_ID) == len(REGISZTER), 'ismétlődő blokk-azonosító'
OLDALAK = ('vers', 'szo_h', 'szo_g', 'szo')     # F231: a 'szo' blokk mindkét szó-lapon áll


def blokkok_oldalra(oldal):
    return [b for b in REGISZTER if b.oldal == oldal or (b.oldal == 'szo' and oldal in ('szo_h', 'szo_g'))]


# ---------------------------------------------------------------------------------------------------------------------
# a blokk HTML-je: jelleg-címke + tartalom + forrás- és licencsor (a regiszterből, kihagyhatatlanul)
# ---------------------------------------------------------------------------------------------------------------------
def forras_sor(b, kozos):
    """Forrás- és licencsor a `tabla_licenc`/`licencek` táblákból: dataset, licenc-címke, jelzések."""
    if b.forras_szoveg:
        return 'Forrás és licenc: ' + b.forras_szoveg
    reszek, lat = [], set()
    for t in b.tablak:
        l = kozos.licenc.get(t)
        if not l:
            raise BlokkHiba('a(z) %s blokk %s táblájának nincs licencsora a tabla_licenc táblában' % (b.id, t))
        kulcs = (l['dataset'], l['cimke'])
        if kulcs in lat:
            continue
        lat.add(kulcs)
        jel = []
        if l['allapot'] == 'tisztazatlan':
            jel.append('tisztázatlan')
        if l['kereskedelmi'] == 'nem':
            jel.append('nem kereskedelmi')
        elif l['kereskedelmi'] == 'feltetelesen':
            jel.append('feltételesen kereskedelmi')
        sa = any(kozos.share_alike.get(d) == 'igen' for d in l['dataset'].split('+')) or 'BY-SA' in (l['cimke'] or '')
        if sa:
            jel.append('share-alike')
        reszek.append('%s (%s): %s%s' % (l['dataset'], t, l['cimke'], ' [' + ', '.join(jel) + ']' if jel else ''))
    return 'Forrás és licenc: ' + ' · '.join(reszek)


def osszefuz(lista):
    """A blokkok HTML-je egymás után. `lista`: [(Blokk, html)]. (Az F231 #47 összesítő sora visszavonva, F231.17: az üres
    eredményű blokk a main szerint a saját helyén, a saját „Nincs adat” sorával áll.)"""
    ki = Markup('')
    for _b, h in lista:
        ki += h
    return ki


def jelleg_cimkek(jellegek):
    """A jelleg-címkék HTML-je (egy vagy több)."""
    for j in jellegek:
        if j not in JELLEG:
            raise BlokkHiba('ismeretlen jelleg: %s' % j)
    return Markup(' ').join(Markup('<span class="jelleg %s" title="%s">%s</span>') % (JELLEG[j][1], JELLEG[j][2], JELLEG[j][0]) for j in jellegek)


_DATASET_OLVASOI = {'projekt_adat': 'forras.projekt_adat'}


def _forras_olvasoi(forras):
    """F231 (#46): a forrás- és licencsor olvasói alakja: a belső táblanév („(strong_szotar)”) nélkül, az adatkészlet aláhúzása
    szóközzel, a projekt saját adata olvasói néven. A teljes, belső nevű sor a súgóban marad (proveniencia)."""
    t = re.sub(r'\s\([a-z0-9_]+\)(?=:)', '', forras)
    t = re.sub(r'\b(projekt_adat)\b', lambda m: F(_DATASET_OLVASOI[m.group(1)]), t)
    return t.replace('_', ' ')


def blokk_html(b, K):
    """A blokk teljes HTML-je. Hibát dob, ha a jelleg- vagy a forrássor hiányozna. A jelleg-címkék és a blokk rövid
    forrásmegjegyzése a cím mellett, a forrás- és licencsor nyitva a blokk alján áll, ahogy a main-en (F231.17, a szerkesztő
    szabálya: ami a main-en látszott, az látsszon; kapu: `teszt_blokkfej.py`). A forrássor olvasói alakú (#46), a belső táblanevű
    teljes sor a súgóban; az üres eredményű blokk a saját „Nincs adat” sorával áll (#47 visszavonva)."""
    forras = forras_sor(b, K.kozos)
    adat = b.fetch(K)
    cimkek = jelleg_cimkek(b.jelleg_fn(adat) if (b.jelleg_fn and adat) else b.jelleg)
    torzs = None
    if adat:
        torzs = b.render(adat, K)
    if not torzs:
        torzs = b.ures_html(K) if b.ures_html else _ures()
    megj = Markup('<span class="megj">%s</span>') % b.jelleg_megj if b.jelleg_megj else Markup('')
    html = Markup(
        '<section class="blokk" id="b-%s" data-blokk="%s"><h3>%s %s %s</h3>%s<p class="forras" title="%s">%s</p></section>') % (
            b.id.replace('.', '-'), b.id, b.cim, cimkek, megj, torzs, forras, _forras_olvasoi(forras))
    if 'class="jelleg ' not in html or 'class="forras"' not in html:
        raise BlokkHiba('hiányzó jelleg-címke vagy forrássor: %s' % b.id)
    return html


# a szövegoszlop jelölése (folyó szöveg és az interlineáris réteg, #134): a Károli-szöveg forrásadat, az aláhúzás és a
# szópárok a `token_par` modell-kimenete; a párosítatlan eredeti szavak a `token_karoli`-ból jönnek
SZOVEG_FORRAS = B('szoveg.karoli', 'vers', 'szövegoszlop', 'forras', ('vers',), None, None)
SZOVEG_PAR = B('szoveg.par', 'vers', 'szövegoszlop', 'modell', ('token_par', 'token_karoli'), None, None)


def szoveg_jegy_html(kozos, il=False):
    """Jelleg-címke és forrássor a szövegoszlophoz (a részletek lapjának üres állapotában); `il`: az interlineáris réteg be van
    kapcsolva. Hibát dob, ha a licencsor hiányzik."""
    if il:
        par = 'A szavak alatti szópárok és a párosítatlan eredeti szavak sora:'
    else:
        par = 'A szavak pontozott aláhúzása (a kattintható szó):'
    return Markup(
        '<div class="szoveg-jegy"><p><b>Károli-szöveg</b> %s<br><span class="forras">%s</span></p>'
        '<p><b>%s</b> Károli–Strong párosítás %s<br><span class="forras">%s</span></p></div>') % (
            jelleg_cimkek(SZOVEG_FORRAS.jelleg), forras_sor(SZOVEG_FORRAS, kozos), par, jelleg_cimkek(SZOVEG_PAR.jelleg), forras_sor(SZOVEG_PAR, kozos))


# a tanulmány-oldal (F149 M3) jelleg- és forrássora: a tanulmány kézi forrás, az oldal generált nézet
TANULMANY_OLDAL = B('tanulmany.oldal', 'tanulmany', 'Tanulmány-oldal', 'forras', ('tanulmany', 'tanulmany_szoveg'), None, None,
                    'a kézi forrásból generált nézet, kézzel nem szerkeszthető', opcionalis=True)


def tanulmany_oldal_jegy_html(kozos):
    return Markup('<div class="szoveg-jegy"><p><b>Tanulmány</b> %s <span class="megj">%s</span><br><span class="forras">%s</span></p></div>') % (
        jelleg_cimkek(TANULMANY_OLDAL.jelleg), TANULMANY_OLDAL.jelleg_megj, forras_sor(TANULMANY_OLDAL, kozos))


# a keresés (M3) találatlistáinak jelölése: jelleg-címke, forrás- és licencsor (a regiszterből, mint a blokkoké). A lapon nem blokkként
# jelennek meg, hanem a találatlista fölött; az azonosítójuk a hozzáférési konfigban szintet kaphat (`hozzaferes.toml`, `[blokk]`).
# A (c) mód Strong-ága és a találatok kiemelése a `token_par` párosításán át a `vers.par` blokk láthatóságát követi (kereses.py).
KERESES = {
    'strong': B('kereses.strong', 'kereses', 'Strong-szám', ('forras', 'modell'), ('token_strong', 'vers', 'token_par'), None, None,
                'a versek a TAHOT/TAGNT Strong-címkéiből; a magyar szavak kiemelése a Károli–Strong párosításból (modell-kimenet)'),
    'szo': B('kereses.szo', 'kereses', 'magyar szó', ('gepi', 'modell'),
             ('token_karoli', 'vers', 'szotari_kereso', 'szotari_alak', 'szotari_token_kotojeles', 'token_par'), None, None,
             'a szótokenek gépi bontás; a szótári alak gépi szabály és részben modell-javaslat; a Strong-lista és a (c) mód a párosításból (modell-kimenet)'),
    'frazis': B('kereses.frazis', 'kereses', 'magyar frázis', 'gepi', ('token_karoli', 'vers'), None, None,
                'egymást követő szótokenek egy Károli-versen belül'),
    'heber': B('kereses.heber', 'kereses', 'héber frázis', ('gepi', 'modell'), ('token_karoli', 'vers', 'token_par'), None, None,
               'a héber tokenek mássalhangzós alakja (TAHOT); a magyar szavak kiemelése a párosításból (modell-kimenet)'),
}
KERESES_ID = {b.id: b for b in KERESES.values()}


def ismert_azonositok():
    """A hozzáférési konfigban megengedett azonosítók: a blokkok és a keresési módok."""
    return set(BLOKK_ID) | set(KERESES_ID)


def kereses_jegy_html(b, kozos):
    """A találatlista jelleg- és forrássora (a blokkok szabálya: hiányzó licencsor hiba)."""
    html = Markup('<div class="szoveg-jegy"><p><b>Találatlista (%s)</b> %s <span class="megj">%s</span><br><span class="forras">%s</span></p></div>') % (
        b.cim, jelleg_cimkek(b.jelleg), b.jelleg_megj, forras_sor(b, kozos))
    if 'class="jelleg ' not in html or 'class="forras"' not in html:
        raise BlokkHiba('hiányzó jelleg-címke vagy forrássor: %s' % b.id)
    return html
