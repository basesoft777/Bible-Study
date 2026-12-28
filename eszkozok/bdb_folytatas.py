"""bdb_folytatas.py — a hamis BDB-szakaszhatár jele és a logikai szakasz: egy szabály, egy hely (F241-KI23.21; SEMA 2.30).

A nyers `DictBDB.json` a kereszthivatkozás és a zárójeles megjegyzés közepén is bekezdést tör („see רֹעַ </p><p><b>4</b>); …”),
a szakasztábla pedig bekezdésenként egy sor. Az ilyen sor az előző sor folytatása. A tábla sorai, sorszámai és szövegei nem
változnak; a `folytatas` oszlop jelöli a folytatást, és minden megjelenítő az itteni függvénnyel fűzi össze a sorokat:

- `folytatas_e(sor)`: a sor az előző folytatása-e (hiányzó oszlopnál nem);
- `logikai_szakaszok(sorok)`: [[fő sor, folytatássor, …], …] a sorok rendjében, a teljes sorokkal;
- `utvonal_oroklo(sorok)`: a sorok másolata, a folytatássor szakaszt adó mezői (`OROKOLT`) az előző soréi (kivételek ott);
- `osszefuz(szovegek)`: a logikai szakasz szövege (egy szóköz, az üres kimarad).

A jel értéke `zarojel` (az előző szöveg nyitva hagyott zárójelét a sor zárja) vagy `utalas` (a sor egy hivatkozás jelével nyit).
`bizonyitek` a szövegbeli bizonyíték; a jelhez ezen felül második tanú is kell (`bdb_jelolt/folytatas_jelolt.py`). A tanú nélküli
és a nem egyértelmű sor jel nélkül, név szerint áll a `LISTA_UT` listán.

K1 kapu (`tabla_hibak`): jelöletlen sor nem kezdődhet bizonyítékkal, hacsak nincs név szerint a listán; jel csak ott állhat, ahol a
bizonyíték ma is megvan. A `varhato` listasorok az oszlop beírása előtti, várt eltérések: a beírt oszlop mellett ilyen sor hiba.
Hívja: `ellenoriz.py` 52. szabály, a beolvasztó utómérése.

K2 kapu (`ures_hu_hibak`): a `bdb_szakasz_hu.tsv` üres `szoveg_hu` cellája csak címsornál, `folytatas` jelű sornál vagy név
szerinti, indokolt listasornál (`URES_LISTA_UT`) állhat; szakaszonként fordított Strong folytatássora nem lehet üres
(`ellenoriz.py` 53. szabály). Csak standard könyvtár.
"""
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

OSZLOP = 'folytatas'
ZAROJEL, UTALAS = 'zarojel', 'utalas'
JELEK = (ZAROJEL, UTALAS)
OROKOLT = ('alszocikk', 'szakasz', 'resz', 'utvonal')
# folytatás csak jelölő nélküli sor lehet; `cim`, `fej`, `point`: valódi szakaszkezdet
FOLYTATHATO = ('bekezdes', 'alcimszo', 'remarks', 'section')
LISTA_UT = 'eszkozok/bdb_jelolt/folytatas_lista.tsv'
LISTA_OSZLOPOK = ('strong', 'sorszam', 'allapot', 'fajta', 'ok')
VARHATO, NYITOTT = 'varhato', 'nyitott'
URES_LISTA_UT = 'eszkozok/bdb_jelolt/ures_magyar_lista.tsv'         # a K2 név szerinti, indokolt üres magyar cellái
ZAROJEL_HATAR = 120

_TORZS = (r"(?:Qal|Niph|Pi|Pu|Hiph|Hoph|Hithpa|Hithpe|Hithpo|Po|Pe|Pa|Aph|Haph|Ithpe|Ithpa)(?:[`'\u00b4]?(?:el|al|il|e|a))?[`'\u00b4]?"
          r"(?![A-Za-z])\.?(?:\s\d{1,2}\s?[a-h]?)?")
_SZAM = r"(?:[IVX]+\.?\s)?\d{1,2}\s?[a-h]?(?:\s?\([a-z0-9]\))?(?![A-Za-z\d])"
_KIS = r"\.?\s*(?:above|below|q\. ?v)\b"
# (1) szám, utána „)”, „,”, „;” vagy visszautalás; (2) betű, utána „)” vagy visszautalás; (3) törzsnév, utána visszautalás.
# Római szám magában nem jel: az homonima-szócikk eleje („I, II. שִׂימָה see …”).
_UTALAS = re.compile(r"(?:%s(?:\s*[),;]|%s)|[a-h](?:\s*\)|%s)|%s%s)" % (_SZAM, _KIS, _KIS, _TORZS, _KIS))
# (4) az előző szöveg utaló szóval szakad meg, és a sor számmal vagy törzsnévvel nyit („see | Qal near the end”)
_UTALO_VEG = re.compile(r"(?:\b(?:see|compare|cf|read|reads|below|above|under|as|of)\.?(?:\s+(?:also|especially|perhaps|probably|possibly))?|=)\s*$")
_UTALT = re.compile(r"(?:%s|%s)" % (_SZAM, _TORZS))
# (5) kizárás: „below”/„above” után a jelentéssel nyitó törzsnév új igetörzs-fej („… denominative below | Po`l. go …”, H7751/4).
# Ha a törzsnév után írásjel, „near”, „above” vagy nagybetűs szó áll, a sor hivatkozás („… see above | Qal near the end)”).
_VISSZA_VEG = re.compile(r"\b(?:above|below)\.?\s*$")
_UJ_TORZSFEJ = re.compile(r"(?:Qal|Niph|Pi|Pu|Hiph|Hoph|Hithpa|Hithpe|Hithpo|Po|Pe|Pa|Aph|Haph|Ithpe|Ithpa)(?:[`'\u00b4][A-Za-z`'\u00b4]*)?"
                          r"(?![A-Za-z])\.?\s+(?!(?:above|below|near|end)\b)[a-z]{2,}")
_ROMAI_FEJ = re.compile(r'([IVXL]+)\. ')          # jelölő nélküli, római számmal nyíló sor
_NOTE_FEJ = re.compile(r'Note\s*\d')
# mondatvég vagy tagoló gondolatjel után a szám, betű, törzsnév valódi fej
_LEZART = re.compile(r"[.:;\u2014]\s*$")
_ROVIDITES_VEG = re.compile(r"\b(?:cf|see)\.\s*$")


def folytatas_e(sor):
    return bool(sor.get(OSZLOP))


def rendez(sorok):
    return sorted(sorok, key=lambda x: int(x['sorszam']))


def logikai_szakaszok(sorok):
    """[[fő sor, folytatássor, …], …] egy Strong soraira, sorszám szerint. Az első sor jele hatástalan (nincs előzménye)."""
    ki = []
    for r in rendez(sorok):
        if ki and folytatas_e(r):
            ki[-1].append(r)
        else:
            ki.append([r])
    return ki


def _cafolt_resz(elozok, resz):
    """Igaz, ha a szócikk eddigi soraiban a `resz` kezdete után jelöletlen római számmal nyíló sor áll, amelynek a száma nem a
    saját `resz`-e: a forrástábla a `resz`-t nem léptette, ezért a folytatássor nem örökli (H5920: „II. As preposition …”)."""
    if not resz:
        return False
    kezd = next((i for i, x in enumerate(elozok) if x.get('resz') == resz), None)
    if kezd is None:
        return False
    for x in elozok[kezd:]:
        m = None if x.get('jel') else _ROMAI_FEJ.match(x.get('szoveg') or '')
        if m and m.group(1) != x.get('resz'):
            return True
    return False


def utvonal_oroklo(sorok):
    """A sorok másolata sorszám szerint; a folytatássor `OROKOLT` mezői az előző soréi, a `jelolo`-je `bekezdes`: önálló szakaszt,
    alcímszót nem nyit. Kivétel: ha a sor útvonala az előző sor utolsó belső fejéé (`belso_fejek`), megmarad, mert azt a pontot
    folytatja (H7650/5–6: „1 subj man : a. … (compare | Hiph`il); …”). Az is megmarad, ha a sor saját igetörzset hordoz, az előző
    sor pedig törzs nélküli `fej` (H2095/3, H2685/3, H4449/3: a törzs neve a fejben áll), vagy ha a logikai szakasz fő sora
    számozott „Note” (H0834/31: a fő sor útvonala a megelőző ponté maradt). Cáfolt `resz`-t sem örököl (`_cafolt_resz`).
    Ha a jelölt sor eredetileg `alcimszo` volt, az utána álló, azonos (eredeti) alszócikkű, üres szakaszú sorok az örökölt
    szakaszt kapják a következő `cim`/`fej`/`alcimszo` sorig vagy alszócikkváltásig (H1323/16–21). Jel nélküli táblán minden
    sor változatlan."""
    ki = []
    szocikk, bdb, fo, atad = [], None, {}, None     # a szócikk eredeti sorai; a fő sor; (alszócikk, szakasz) az alcímszó után
    for r in rendez(sorok):
        if r.get('bdb_id') != bdb:
            bdb, szocikk, atad = r.get('bdb_id'), [], None
        eredeti = r
        if ki and folytatas_e(r):
            p = ki[-1]
            belso = [x.split('|', 2)[2] for x in (p.get('belso_fejek') or '').split(';') if x][-1:]
            sajat = r.get('utvonal')
            r = dict(r, jelolo='bekezdes', **{m: p[m] for m in OROKOLT if m in p})
            torzs = (sajat or '').split('/')[0] not in ('', '-', 'fej', 'cim', 'tagolatlan')
            if sajat in belso or (p.get('utvonal') == 'fej' and torzs) or _NOTE_FEJ.match(fo.get('szoveg') or ''):
                r['utvonal'] = sajat
            if _cafolt_resz(szocikk, p.get('resz')):
                r['resz'] = eredeti.get('resz', '')
            if eredeti.get('jelolo') == 'alcimszo':
                atad = (eredeti.get('alszocikk'), r['szakasz']) if r.get('szakasz') else None
        else:
            fo = r
            if atad and (r.get('alszocikk') != atad[0] or r.get('jelolo') in ('cim', 'fej', 'alcimszo')):
                atad = None
            elif atad and not r.get('szakasz'):
                r = dict(r, szakasz=atad[1])
        szocikk.append(eredeti)
        ki.append(r)
    return ki


def osszefuz(szovegek):
    return ' '.join(t for t in ((x or '').strip() for x in szovegek) if t)


def teljes_szoveg(sor):
    return osszefuz((sor.get('jel'), sor.get('szoveg')))


def nyitott_zarojel(t):
    m = 0
    for c in t:
        if c == '(':
            m += 1
        elif c == ')' and m:
            m -= 1
    return m


def elol_zar(t, n=ZAROJEL_HATAR):
    m = 0
    for c in t[:n]:
        if c == '(':
            m += 1
        elif c == ')':
            if m == 0:
                return True
            m -= 1
    return False


def bizonyitek(elozo, sor):
    """'zarojel' | 'utalas' | '': a sor szövegbeli bizonyítéka. `elozo`: az előző logikai szakasz teljes szövege."""
    t = (sor.get('szoveg') or '').strip()
    if not elozo or not t or sor.get('jel') or sor.get('jelolo') not in FOLYTATHATO:
        return ''
    if _VISSZA_VEG.search(elozo) and _UJ_TORZSFEJ.match(t):
        return ''
    if nyitott_zarojel(elozo) and elol_zar(t):
        return ZAROJEL
    if _LEZART.search(elozo) and not _ROVIDITES_VEG.search(elozo):
        return ''
    if _UTALAS.match(t) or (_UTALO_VEG.search(elozo) and _UTALT.match(t)):
        return UTALAS
    return ''


def bizonyitekok(sorok):
    """[(sor, bizonyíték, az előző logikai szakasz szövege)] egy Strong soraira. A logikai szakasz a jel szerint, jel nélküli sornál
    a `zarojel` bizonyíték szerint épül: a „(… | 3 and | 4)” harmadik tagja az első nyitó zárójelét zárja."""
    ki, elozo, bdb = [], '', None
    for r in rendez(sorok):
        if r.get('utvonal') == 'cim' or r.get('bdb_id') != bdb:
            b, bdb = '', r.get('bdb_id')
        else:
            b = bizonyitek(elozo, r)
        ki.append((r, b, elozo))
        elozo = osszefuz((elozo, teljes_szoveg(r))) if r.get(OSZLOP) or b else teljes_szoveg(r)
    return ki


def strongonkent(sorok):
    ki = {}
    for r in sorok:
        ki.setdefault(r['strong'], []).append(r)
    return ki


def lista_olvas(gyoker, rel=LISTA_UT):
    """A várt és a nyitott sorok; hiányzó fájl: üres lista."""
    ut = os.path.join(gyoker, *rel.split('/'))
    if not os.path.exists(ut):
        return []
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip() and not x.startswith('#')]
    if tuple(sorok[0]) != LISTA_OSZLOPOK:
        raise ValueError('%s: hibás fejléc: %r' % (rel, sorok[0]))
    return [dict(zip(LISTA_OSZLOPOK, m)) for m in sorok[1:]]


def tabla_hibak(sorok, lista):
    """A K1 kapu: [hibaszöveg] a szakasztábla soraira (dict-ek) és a név szerinti listára."""
    hibak, nyitott, varhato = [], {}, {}
    for x in lista:
        k = (x['strong'], x['sorszam'])
        if k in nyitott or k in varhato:
            hibak.append('%s %s: kétszer áll a listán' % k)
        if x['allapot'] not in (VARHATO, NYITOTT) or not x['ok'].strip():
            hibak.append('%s %s: a listasor állapota vagy oka hibás' % k)
        (varhato if x['allapot'] == VARHATO else nyitott)[k] = x
    van_oszlop = bool(sorok) and OSZLOP in sorok[0]
    if van_oszlop:
        hibak += ['%s %s: `varhato` listasor a beírt `folytatas` oszlop mellett (a listának ki kell ürülnie)' % k for k in varhato]
    latott = set()
    for csoport in strongonkent(sorok).values():
        for r, b, _elozo in bizonyitekok(csoport):
            k, jel = (r['strong'], r['sorszam']), r.get(OSZLOP) or ''
            if k in nyitott or k in varhato:
                latott.add(k)
            if jel and jel not in JELEK:
                hibak.append('%s %s: ismeretlen `folytatas` érték: %r' % (k + (jel,)))
            elif jel and jel != b:
                hibak.append('%s %s: a `%s` jel bizonyítéka ma nincs meg (a szöveg szerint: %s)' % (k + (jel, b or 'semmi')))
            elif jel and k in nyitott:
                hibak.append('%s %s: jelölt sor a nyitott listán' % k)
            elif not jel and b and k not in nyitott and k not in varhato:
                hibak.append('%s %s: jelöletlen hamis szakaszhatár (%s): „%s”' % (k + (b, (r.get('szoveg') or '')[:40])))
            elif not jel and k in varhato and b != varhato[k]['fajta']:
                hibak.append('%s %s: a `varhato` listasor fajtája (%s) nem a mai bizonyíték (%s)' % (k + (varhato[k]['fajta'], b or 'semmi')))
    # kis táblán (próbarepó) a lista idegen Strongjai nem számítanak
    strongok = {r['strong'] for r in sorok}
    hibak += ['%s %s: a listasor kulcsa nincs a táblában' % k for k in list(nyitott) + list(varhato) if k not in latott and k[0] in strongok]
    return hibak


def ures_hu_hibak(sorok, sorok_hu, lista):
    """A K2 kapu: [hibaszöveg]. `sorok`: a szakasztábla, `sorok_hu`: a magyar illesztés sorai, `lista`: az `URES_LISTA_UT` sorai."""
    hibak, nev = [], {}
    for x in lista:
        k = (x['strong'], x['sorszam'])
        if k in nev:
            hibak.append('%s %s: kétszer áll a listán' % k)
        if x['allapot'] not in (VARHATO, NYITOTT) or not x['ok'].strip():
            hibak.append('%s %s: a listasor állapota vagy oka hibás' % k)
        nev[k] = x
    hu = {(r['strong'], r['sorszam']): r for r in sorok_hu}
    van_oszlop = bool(sorok) and OSZLOP in sorok[0]
    strongok, uresek = {r['strong'] for r in sorok}, set()
    for r in sorok:
        k = (r['strong'], r['sorszam'])
        h = hu.get(k)
        if h is None or h['szoveg_hu'].strip() or r['utvonal'] == 'cim':
            continue
        uresek.add(k)
        if h['kategoria'] == 'szakasz' and (r.get('szoveg') or '').strip():
            hibak.append('%s %s: szakaszonként fordított sor üres magyarral' % k)
        elif folytatas_e(r):
            if k in nev:
                hibak.append('%s %s: `folytatas` jelű sor az üres cellák listáján' % k)
        elif k not in nev:
            hibak.append('%s %s: indok nélküli üres magyar cella: „%s”' % (k + ((r.get('szoveg') or '')[:40],)))
    if van_oszlop:
        hibak += ['%s %s: `varhato` listasor a beírt `folytatas` oszlop mellett' % k for k, x in nev.items() if x['allapot'] == VARHATO]
    hibak += ['%s %s: elavult listasor, a magyar cella nem üres' % k for k in nev if k not in uresek and k[0] in strongok]
    return hibak
