"""folytatas_jelolt.py — a hamis BDB-szakaszhatárok jelöltlistája, második tanúval (F241-KI23.21).

A szövegbeli bizonyíték a közös szabályé (`eszkozok/bdb_folytatas.py`). Jelet csak az a sor kap, amelyet egy második tanú is igazol:
  - LEXIKON: a `konkordancia/lexikonok_nyers/BDB.lexicon` ugyanazon szócikkében az előző sor vége és a sor eleje közvetlenül
    egymás után áll, blokkhatár nélkül (`<p>`, `<div>`, `<br>`, `<li>`);
  - SEFARIA: a helyi Sefaria-BDB archívumban (`--sefaria`, alap: PARDES_TANU_BDB, ill. D:/pardes_tanu/bdb/api) ugyanazon Strong
    szócikkében a két szövegrész egyetlen `definition` mezőben áll. A Sefaria rövidít, ezért itt csak a héber szavak és a számok számítanak.
A lexikon csak szerkezeti tanú, szöveget nem ad (DT225). Jelet az a sor kap, amelynek minden felelő tanúja folyamatosnak látja:
ellentmondásnál (a lexikon határt lát, a Sefaria nem) a sor név szerint nyitott, a Sefaria nem dönt egymaga (F241-D62 3.).

Az olvasott lista (`OLVASOTT`): soronként egy ellenőr ítélete indokkal. `folytatas`: ellentmondó sor, amelyet az olvasás
folytatásnak talált; jelet kap (a szerkesztő jóváhagyta 2026-12-25-én: „Mind a 4”; a F241-D62 3. pontja alóli kivétel; a
`--no-olvasott` kikapcsolja). A lista zárt: a `folytatas` sorok száma (`OLVASOTT_DB`), lenyomata (`OLVASOTT_LENYOMAT`) és soronként
a szöveg hash-e rögzített; eltérésnél a jelölő megáll (`olvasott_hibak`). Más ellentmondó sor név szerint nyitott.
`uj_fej`: a sor elején a folytatás mellett valódi új fej is áll ugyanabban a félkövér jelben; mindig nyitott.

Osztályok: `zarojel`, `utalas` (jelölendő) és `nyitott`; a nyitott oka (`ok`): `tanu_ellentmond`; `uj_fej`; `nincs_tanu`;
`tanu_ellene` (a Sefaria szerint határ, vagy csak a lexikon felel, és szerinte határ); `vegyes` (a KI23.21 listáján hamis, de
szövegbeli bizonyítéka nincs); `cimszo_folytatas` (a KI23.21 szerint a címszó folytatása, szövegbeli bizonyíték nincs);
`csak_tervezo` (csak a tervező listáján áll).

Módok:
  python eszkozok/bdb_jelolt/folytatas_jelolt.py lista --ts NAP [--ir]        a jelöltlista és a K1 listája (`LISTA_UT`)
  python eszkozok/bdb_jelolt/folytatas_jelolt.py oszlop --cel TABLA [--ir]    a `folytatas` oszlop beírása a jelöltlistából
  python eszkozok/bdb_jelolt/folytatas_jelolt.py ujraszamol --ts NAP --ir     A BEÍRÓ EGYETLEN PARANCSA (az A, B, C lista és a KI23.7 után):
      a végleges szövegen újraszámolt jelöltlista (az eltérés a korábbitól név szerint), a `folytatas` oszlop, a magyar illesztés és
      a versenkénti jelentéspont és az `adat/vers_szabaly_pont.tsv` újragenerálása, az újraszámolt határlista, a két név szerinti lista (a várt sorok kiürülnek), végül a
      K1, a K2, a határkapu és az öt átmenetileg üres szakasz ellenőrzése. Bármelyik hibájánál nem nulla a kilépési kód. `--ir` nélkül csak a jelöltlista különbsége.
`--ir` nélkül csak számok. TSV: split('\\t'), csv modul nélkül. Csak standard könyvtár.
"""
import argparse
import collections
import hashlib
import html
import json
import os
import re
import sqlite3
import subprocess
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
import bdb_folytatas as F  # noqa: E402

TABLA = 'adat/bdb_szakaszok.tsv'
NAPLO = 'naplok/F241_KI23_21_JELOLES/'
JELOLTEK = NAPLO + 'jeloltek.tsv'
KI23_21 = 'naplok/F241_KI23_21/angol_szakasz_osztaly.tsv'
TERVEZO = NAPLO + 'tervezo_1102.tsv'
HU = 'adat/bdb_szakasz_hu.tsv'
HATAR_LISTA = 'naplok/F241_KI23_21/hatar_lista.tsv'
HATAR_UJ = NAPLO + 'hatar_lista_beiras.tsv'      # a beíráskor újraszámolt határlista
OLVASOTT = NAPLO + 'olvasott_folytatas.tsv'
OLVASOTT_DB = 28
OLVASOTT_LENYOMAT = 'ff1ad50e228093b5'          # nyolc (F241-KU28.7), majd négy sor hash-e frissítve (F241-KU28.9; a lista fejléce mondja meg, miért)
# a jelölés utáni megjelenítő az üres magyar cella helyén nem ad angolt: ennek az öt, új útvonalat nyitó sornak a tábla
# újragenerálása után magyar szöveget kell hordoznia
OT_SZAKASZ = (('H3988', '11'), ('H5117', '13'), ('H5676', '5'), ('H5676', '6'), ('H6485', '12'))
LEXIKON = 'konkordancia/lexikonok_nyers/BDB.lexicon'
SEFARIA = os.environ.get('PARDES_TANU_BDB') or 'D:/pardes_tanu/bdb/api'
NEGY_LAP = ('H2403', 'H7451', 'H7843', 'H8034')
OSZLOPOK = ('strong', 'sorszam', 'osztaly', 'ok', 'bizonyitek', 'lexikon', 'sefaria', 'jelolo', 'elozo_utvonal', 'utvonal',
            'ki23_21', 'tervezo', 'elozo_vege', 'eleje')
HATAR = '\x00'
FOLYAMATOS, BLOKK, VITAS, NINCS = 'folyamatos', 'blokkhatar', 'vitas', '-'
MERETEK = ((5, 5), (4, 4), (3, 3), (2, 4), (4, 2), (1, 5), (5, 1), (2, 2))

_PONT = re.compile('[\u0591-\u05bd\u05bf-\u05c7]')
_TOKEN = re.compile('\x00|[A-Za-z]{2,}|\\d+|[\u05d0-\u05ea]+')
_BLOKK = re.compile(r'<(?:/?(?:p|div|li|ul|ol|h\d)\b|br\b)[^>]*>', re.I)


def tabla_olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip() and not x.startswith('#')]
    return [dict(zip(sorok[0], m)) for m in sorok[1:]]


def tokenek(szoveg, csak_kozos=False):
    """Szavak, számok, héber mássalhangzó-vázak sorrendben; `csak_kozos`: a rövidítő tanúhoz csak a héber és a szám."""
    t = _PONT.sub('', unicodedata.normalize('NFD', szoveg.replace('\u05be', ' ').replace('_', ' ')))
    ki = [x.lower() for x in _TOKEN.findall(t)]
    return [x for x in ki if x == HATAR or not ('a' <= x[0] <= 'z')] if csak_kozos else ki


def html_szoveg(h, blokkok=True):
    h = _BLOKK.sub(HATAR if blokkok else ' ', h)
    h = re.sub(r'<su[bp]>.*?</su[bp]>', ' ', h, flags=re.S | re.I)
    return html.unescape(re.sub(r'<[^>]+>', ' ', h))


def illeszkedes(folyam, veg, eleje, legkisebb=4):
    """A `veg` utolsó és az `eleje` első tokenjei egymás után a tanú tokenfolyamában: FOLYAMATOS / BLOKK / VITAS / NINCS. A
    leghosszabb illeszkedő ablak dönt; `legkisebb`: az ablak legkisebb összhossza."""
    tiszta, hatar = [], set()
    for x in folyam:
        if x == HATAR:
            hatar.add(len(tiszta))
        else:
            tiszta.append(x)
    hely = collections.defaultdict(list)
    for i, x in enumerate(tiszta):
        hely[x].append(i)
    for a, b in MERETEK:
        if a + b < legkisebb or len(veg) < a or len(eleje) < b:
            continue
        minta = veg[-a:] + eleje[:b]
        talalat = [i for i in hely.get(minta[0], ()) if tiszta[i:i + a + b] == minta]
        if talalat:
            volt = {i + a in hatar for i in talalat}
            return VITAS if len(volt) > 1 else BLOKK if True in volt else FOLYAMATOS
    return NINCS


def lexikon_folyamok(ut, azonok):
    con = sqlite3.connect('file:' + ut.replace('\\', '/') + '?mode=ro', uri=True)
    ki = {}
    for t, d in con.execute("select Topic, Definition from Lexicon where Topic like 'BDB%'"):
        if t in azonok:
            d = re.sub(r'<h1>.*?</h1>|<div class="navigation">.*?</div>', ' ', d, flags=re.S)
            ki[t] = tokenek(html_szoveg(d))
    con.close()
    return ki


def _definiciok(x):
    if isinstance(x, dict):
        if isinstance(x.get('definition'), str):
            yield x['definition']
        for k, v in x.items():
            if k != 'definition':
                yield from _definiciok(v)
    elif isinstance(x, list):
        for v in x:
            yield from _definiciok(v)


def sefaria_folyamok(mappa, strongok):
    """{Strong: tokenfolyam}: a két BDB szócikkei, a `definition` mezők határával. Hiányzó archívumnál hiba, nem néma hiány."""
    if not os.path.isdir(mappa):
        raise SystemExit('HIBA: nincs Sefaria-archívum: %s' % mappa)
    ki = collections.defaultdict(list)
    for nev in sorted(os.listdir(mappa)):
        if not nev.endswith('.json'):
            continue
        with open(os.path.join(mappa, nev), encoding='utf-8') as f:
            adat = json.load(f)
        for e in adat if isinstance(adat, list) else [adat]:
            if not isinstance(e, dict) or e.get('parent_lexicon') not in ('BDB Dictionary', 'BDB Aramaic Dictionary'):
                continue
            for s in e.get('strong_numbers') or ():
                m = re.match(r'H?(\d+)', str(s))
                if m and 'H%04d' % int(m.group(1)) in strongok:
                    st = 'H%04d' % int(m.group(1))
                    for d in _definiciok(e.get('content')):
                        ki[st] += [HATAR] + tokenek(html_szoveg(d, False), True)
    return ki


def _hash(szoveg):
    return hashlib.sha256(szoveg.encode('utf-8')).hexdigest()[:16]


def olvasott_hibak(olv, tabla):
    """[hibaszöveg]: a zárt olvasott lista (`olv`: a sorai) eltérése a rögzített darabszámtól, lenyomattól és a mai tábla szövegétől."""
    sorok = {(r['strong'], r['sorszam']): r for r in tabla}
    egy = [x for x in olv if x['itelet'] == 'folytatas']
    hibak = ['%s %s: ismeretlen ítélet: %r' % (x['strong'], x['sorszam'], x['itelet']) for x in olv
             if x['itelet'] not in ('folytatas', 'uj_fej')]
    if len(egy) != OLVASOTT_DB:
        hibak.append('az olvasott lista zárt: %d `folytatas` sor helyett %d' % (OLVASOTT_DB, len(egy)))
    if _hash(''.join(sorted('%s\t%s\t%s\n' % (x['strong'], x['sorszam'], x['szoveg_hash']) for x in egy))) != OLVASOTT_LENYOMAT:
        hibak.append('az olvasott lista lenyomata eltér a rögzítettől')
    for x in egy:
        r = sorok.get((x['strong'], x['sorszam']))
        if r is None:
            hibak.append('%s %s: az olvasott sor nincs a táblában' % (x['strong'], x['sorszam']))
        elif _hash(F.teljes_szoveg(r)) != x['szoveg_hash']:
            hibak.append('%s %s: a szöveg az olvasás óta változott' % (x['strong'], x['sorszam']))
    return hibak


def osztalyoz(b, l1, l2, o, itelet, olvasott_be=True):
    """(osztály, ok). `b`: a szövegbeli bizonyíték, `l1`, `l2`: a lexikon és a Sefaria ítélete, `o`: a KI23.21 osztálya,
    `itelet`: az olvasott lista ítélete, `olvasott_be`: a kapcsoló."""
    if not b:
        ok = 'vegyes' if o.startswith('hamis') else 'cimszo_folytatas' if o == 'cimszo_folytatas' else 'csak_tervezo'
        return F.NYITOTT, ok
    if itelet == 'uj_fej':
        return F.NYITOTT, 'uj_fej'
    tanuk = {l1, l2} - {NINCS}
    if tanuk == {FOLYAMATOS}:
        return b, '-'
    if (l1, l2) == (BLOKK, FOLYAMATOS):
        return (b, 'olvasott') if olvasott_be and itelet == 'folytatas' else (F.NYITOTT, 'tanu_ellentmond')
    return F.NYITOTT, 'tanu_ellene' if tanuk else 'nincs_tanu'


def ot_szakasz_hibak(sorok_hu):
    """[hibaszöveg]: az `OT_SZAKASZ` sorai, amelyeknek nincs magyar szövegük."""
    hu = {(r['strong'], r['sorszam']): r['szoveg_hu'].strip() for r in sorok_hu}
    return ['%s %s: a tábla újragenerálása után is üres a magyar szakasz' % k for k in OT_SZAKASZ if not hu.get(k)]


def jeloltek(gyoker, sefaria, olvasott_be=True):
    """A jelöltlista sorai (`OSZLOPOK`): minden szövegbeli bizonyítékkal bíró sor, és ami csak a két korábbi listán áll."""
    sorok = tabla_olvas(os.path.join(gyoker, *TABLA.split('/')))
    ki21 = {(r['strong'], r['sorszam']): r for r in tabla_olvas(os.path.join(gyoker, *KI23_21.split('/')))}
    terv = {(r['strong'], r['sorszam']): r['tipus'] for r in tabla_olvas(os.path.join(gyoker, *TERVEZO.split('/')))}
    olvasott = tabla_olvas(os.path.join(gyoker, *OLVASOTT.split('/')))
    hibak = olvasott_hibak(olvasott, sorok)
    if hibak:
        raise SystemExit('HIBA: olvasott lista: %s' % '; '.join(hibak))
    olv = {(r['strong'], r['sorszam']): r['itelet'] for r in olvasott}
    nezendo = []
    for csoport in F.strongonkent(sorok).values():
        elozo_sor = None
        for r, b, elozo in F.bizonyitekok([dict(x, **{F.OSZLOP: ''}) for x in csoport]):
            k = (r['strong'], r['sorszam'])
            o = ki21.get(k, {}).get('osztaly', '')
            if b or o in ('hamis', 'hamis_ellenorzendo', 'cimszo_folytatas') or k in terv:
                nezendo.append((r, b, elozo, elozo_sor, o, terv.get(k, '')))
            elozo_sor = r
    lex = lexikon_folyamok(os.path.join(gyoker, *LEXIKON.split('/')), {x[0]['bdb_id'] for x in nezendo if x[0]['bdb_id']})
    sef = sefaria_folyamok(sefaria, {x[0]['strong'] for x in nezendo})
    ki = []
    for r, b, elozo, p, o, t in nezendo:
        l1 = illeszkedes(lex.get(r['bdb_id'], ()), tokenek(elozo[-400:]), tokenek(r['szoveg'][:400]))
        l2 = illeszkedes(sef.get(r['strong'], ()), tokenek(elozo[-400:], True), tokenek(r['szoveg'][:400], True))
        osztaly, ok = osztalyoz(b, l1, l2, o, olv.get((r['strong'], r['sorszam']), ''), olvasott_be)
        ki.append(dict(zip(OSZLOPOK, (r['strong'], r['sorszam'], osztaly, ok, b or '-', l1, l2, r['jelolo'], p['utvonal'] if p else '-',
                                      r['utvonal'], o or '-', t or '-', elozo[-60:].strip(), r['szoveg'][:80].strip()))))
    return ki


def _ir(ut, sorok):
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(sorok) + '\n')


def lista_ir(gyoker, jel, ts, beirva, ir):
    """A jelöltlista és a K1 listája. `beirva`: a táblában már áll az oszlop, ekkor a jelölendő sorok nem várt eltérések."""
    prov = '# proveniencia: scope=%s | forras=%s + %s + Sefaria-BDB helyi archívum | ts=%s' % (TABLA, TABLA, LEXIKON, ts)
    lista = []
    for x in jel:
        if x['osztaly'] == F.NYITOTT:
            lista.append((x['strong'], x['sorszam'], F.NYITOTT, x['bizonyitek'], x['ok']))
        elif x['osztaly'] in F.JELEK and not beirva:
            lista.append((x['strong'], x['sorszam'], F.VARHATO, x['osztaly'], 'a jel a KI23.7 után íródik be (F241-KI23.21)'))
    if ir:
        _ir(os.path.join(gyoker, *JELOLTEK.split('/')), [prov, '\t'.join(OSZLOPOK)] + ['\t'.join(x[o] for o in OSZLOPOK) for x in jel])
        _ir(os.path.join(gyoker, *F.LISTA_UT.split('/')), [prov + ' | GENERÁLT: eszkozok/bdb_jelolt/folytatas_jelolt.py lista',
                                                           '\t'.join(F.LISTA_OSZLOPOK)] + ['\t'.join(x) for x in lista])
    return lista


def oszlop_ir(ut, jel, ir):
    """A `folytatas` oszlop a tábla végén; más cella nem változik (írás előtt soronként összevetve)."""
    with open(ut, encoding='utf-8', newline='') as f:
        regi = f.read().split('\n')
    j = {(x['strong'], x['sorszam']): x['osztaly'] for x in jel if x['osztaly'] in F.JELEK}
    uj, fej, n = [], None, 0
    for x in regi:
        cr, t = ('\r' if x.endswith('\r') else ''), x.rstrip('\r')
        if not t or t.startswith('#'):
            uj.append(x)
            continue
        m = t.split('\t')
        if fej is None:
            fej = [o for o in m if o != F.OSZLOP]
            if F.OSZLOP in m and m[-1] != F.OSZLOP:
                raise SystemExit('HIBA: a `%s` nem az utolsó oszlop' % F.OSZLOP)
            szel = len(m)
            uj.append('\t'.join(fej + [F.OSZLOP]) + cr)
            continue
        if len(m) != szel:
            raise SystemExit('HIBA: eltérő mezőszám: %s' % m[:3])
        m = m[:len(fej)]
        ertek = j.pop((m[fej.index('strong')], m[fej.index('sorszam')]), '')
        n += bool(ertek)
        uj.append('\t'.join(m + [ertek]) + cr)
    if j:
        raise SystemExit('HIBA: a táblában nem álló jelölt sor: %s' % sorted(j)[:5])

    def nelkul(sorok):
        return [x if not x.rstrip('\r') or x.startswith('#') else '\t'.join(x.rstrip('\r').split('\t')[:len(fej)]) for x in sorok]
    if nelkul(regi) != nelkul(uj):
        raise SystemExit('HIBA: az oszlopon kívül is változna a tábla')
    if ir:
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(uj))
    return n


URES_OK = {'utalosor': 'önálló utalósor', 'cimszo_folytatas': 'a címszó folytatása', 'valodi_bekezdes': 'valódi bekezdés jelölő nélkül',
           'megjegyzes': 'megjegyzés jelölő nélkül', 'jeloletlen_igeto': 'jelöletlen igetörzs', 'valodi_alcimszo': 'alcímszó',
           'valodi_szakasz': 'valódi szakasz', 'hamis': 'folytatás, de a jelhez nincs elég bizonyíték',
           'hamis_ellenorzendo': 'folytatásgyanús, ellenőrzendő'}


def ures_lista(gyoker, ts, ir):
    """A K2 név szerinti listája: a mai üres magyar cellák címsor és `folytatas` jelű sor nélkül. `varhato`: a jel vagy a határ
    helyretétele megszünteti; a többi indoka a KI23.21 osztálya. Indok nélküli cellánál megáll."""
    szak = tabla_olvas(os.path.join(gyoker, *TABLA.split('/')))
    jel = {(x['strong'], x['sorszam']): x for x in tabla_olvas(os.path.join(gyoker, *JELOLTEK.split('/')))}
    ki21 = {(x['strong'], x['sorszam']): x['osztaly'] for x in tabla_olvas(os.path.join(gyoker, *KI23_21.split('/')))}
    hatar = {(x['strong'], x['sorszam']): x for x in tabla_olvas(os.path.join(gyoker, *HATAR_LISTA.split('/')))}
    hu = {(r['strong'], r['sorszam']): r for r in tabla_olvas(os.path.join(gyoker, *HU.split('/')))}
    beirva = F.OSZLOP in szak[0]
    ki, c, indok_nelkul = [], collections.Counter(), []
    for r in szak:
        k = (r['strong'], r['sorszam'])
        h, j = hu.get(k), jel.get(k)
        if h is None or h['szoveg_hu'].strip() or r['utvonal'] == 'cim' or F.folytatas_e(r):
            continue
        if not beirva and j and j['osztaly'] in F.JELEK:
            sor = (F.VARHATO, 'folytatas', 'a `folytatas` jel beírása megszünteti')
        elif not beirva and hatar.get(k, {}).get('uj_hossz', '0') not in ('', '0'):
            sor = (F.VARHATO, 'hatar', 'a határ helyretétele (tábla-újragenerálás) megszünteti')
        elif ki21.get(k) in URES_OK:
            sor = (F.NYITOTT, ki21[k], URES_OK[ki21[k]] + '; a magyar az előző sorban áll')
        else:
            indok_nelkul.append('%s %s' % k)
            continue
        c[sor[:2]] += 1
        ki.append('\t'.join(k + sor))
    print('üres magyar cella címsor és jelölt sor nélkül: %d; %s' % (len(ki), dict(c)))
    if indok_nelkul:
        raise SystemExit('HIBA: indok nélküli üres magyar cella: %s' % ', '.join(indok_nelkul))
    if ir:
        _ir(os.path.join(gyoker, *F.URES_LISTA_UT.split('/')),
            ['# proveniencia: scope=az üres `szoveg_hu` cellák, címsor nélkül | forras=%s + %s + %s | ts=%s | GENERÁLT: '
             'eszkozok/bdb_jelolt/folytatas_jelolt.py' % (HU, JELOLTEK, KI23_21, ts), '\t'.join(F.LISTA_OSZLOPOK)] + ki)


def lista_kulonbseg(regi, uj):
    """A két jelöltlista eltérő ítéletű sorai név szerint."""
    a, b = ({(x['strong'], x['sorszam']): '%s/%s' % (x['osztaly'], x['ok']) for x in s} for s in (regi, uj))
    ki = [(k, a.get(k, 'nincs'), b.get(k, 'nincs')) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
    print('eltérés a korábbi jelöltlistától: %d' % len(ki))
    for k, x, y in ki:
        print('  %s %s: %s -> %s' % (k + (x, y)))
    return ki


def ujraszamol(gyoker, ts, sefaria, ir, olvasott_be=True):
    """A beíró egyetlen parancsa (l. a docstringet). -> kilépési kód."""
    if ir and os.path.normcase(os.path.abspath(gyoker)) != os.path.normcase(GYOKER):
        raise SystemExit('HIBA: a parancs csak a saját munkafáján írhat (--gyoker nélkül)')     # minden írás előtt
    jel = jeloltek(gyoker, sefaria, olvasott_be)
    lista_kulonbseg(tabla_olvas(os.path.join(gyoker, *JELOLTEK.split('/'))), jel)
    osszegzes(jel)
    if not ir:
        return 0
    tabla = os.path.join(gyoker, *TABLA.split('/'))
    lista_ir(gyoker, jel, ts, True, True)
    print('jelölt sor beírva: %d' % oszlop_ir(tabla, jel, True))
    sys.path.insert(0, os.path.join(gyoker, 'eszkozok', 'bdb_jelolt'))
    import hu_illeszt as HI
    uj = HI.general(ts)[0]
    nelkul = [dict(zip(HI.FEJLEC, r)) for r in HI.general(ts, hatar_javitas=False)[0]]
    print('újraszámolt határlista: %d cella -> %s' % (HI.hatar_lista(nelkul, uj, os.path.join(gyoker, *HATAR_UJ.split('/'))), HATAR_UJ))
    _ir(HI.KI_UT, HI.fajl_szoveg(uj, ts).rstrip('\n').split('\n'))
    ures_lista(gyoker, ts, True)
    subprocess.run([sys.executable, os.path.join(gyoker, 'eszkozok', 'olvaso_szerver', 'bdb_vers_jelentes.py'), '--ts', ts],
                   check=True, stdout=subprocess.DEVNULL)
    # a fejléce a szakasztábla és a versjelentés lenyomatát hordozza, mindkettő most változott
    subprocess.run([sys.executable, os.path.join(gyoker, 'eszkozok', 'vers_szabaly_pont.py'), '--ts', ts],
                   check=True, stdout=subprocess.DEVNULL)
    sorok, hu = tabla_olvas(tabla), tabla_olvas(HI.KI_UT)
    hibak = ['K1 ' + x for x in F.tabla_hibak(sorok, F.lista_olvas(gyoker))]
    hibak += ['K2 ' + x for x in F.ures_hu_hibak(sorok, hu, F.lista_olvas(gyoker, F.URES_LISTA_UT))]
    hibak += ['határkapu %s %s [%s] %s' % x for x in HI.hatar_hibak(sorok, hu)]
    hibak += ['üres ' + x for x in ot_szakasz_hibak(hu)]
    for x in hibak:
        print('HIBA %s' % x)
    print('K1, K2, határkapu, öt szakasz: %s' % ('RENDBEN' if not hibak else '%d hiba' % len(hibak)))
    return 1 if hibak else 0


def osszegzes(jel):
    c = collections.Counter
    print('jelölt sorok osztályonként: %s' % dict(c(x['osztaly'] for x in jel)))
    print('nyitott okonként: %s' % dict(c(x['ok'] for x in jel if x['osztaly'] == F.NYITOTT)))
    print('tanúk a szövegbeli bizonyítékkal bíró sorokon (lexikon, Sefaria): %s'
          % dict(c((x['lexikon'], x['sefaria']) for x in jel if x['bizonyitek'] != '-')))
    for x in jel:
        if x['strong'] in NEGY_LAP:
            print('  négy lap: %s' % ' | '.join(x[o] for o in OSZLOPOK))


def main():
    ap = argparse.ArgumentParser()
    al = ap.add_subparsers(dest='mod', required=True)
    p = al.add_parser('lista')
    p.add_argument('--ts', required=True)
    p.add_argument('--sefaria', default=SEFARIA)
    u = al.add_parser('ujraszamol')
    u.add_argument('--ts', required=True)
    u.add_argument('--sefaria', default=SEFARIA)
    q = al.add_parser('oszlop')
    q.add_argument('--cel', required=True)
    for x in (p, q, u):
        x.add_argument('--gyoker', default=GYOKER)
        x.add_argument('--ir', action='store_true')
    for x in (p, u):
        x.add_argument('--olvasott', action=argparse.BooleanOptionalAction, default=True,
                       help='a zárt olvasott lista `folytatas` ítéletű ellentmondó sorai jelet kapnak (alapból igen)')
    a = ap.parse_args()
    if a.mod == 'ujraszamol':
        kod = ujraszamol(os.path.abspath(a.gyoker), a.ts, a.sefaria, a.ir, a.olvasott)
        if not a.ir:
            print('--ir nélkül nincs írás')
        return kod
    if a.mod == 'lista':
        jel = jeloltek(a.gyoker, a.sefaria, a.olvasott)
        with open(os.path.join(a.gyoker, *TABLA.split('/')), encoding='utf-8') as f:
            beirva = any(F.OSZLOP in x.rstrip('\r\n').split('\t') for x in list(f)[:3])
        lista = lista_ir(a.gyoker, jel, a.ts, beirva, a.ir)
        osszegzes(jel)
        print('K1 lista: %s' % dict(collections.Counter(x[2] for x in lista)))
    else:
        jel = tabla_olvas(os.path.join(a.gyoker, *JELOLTEK.split('/')))
        print('jelölt sor beírva: %d' % oszlop_ir(a.cel, jel, a.ir))
    if not a.ir:
        print('--ir nélkül nincs írás')
    return 0


if __name__ == '__main__':
    sys.exit(main())
