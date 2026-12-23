#!/usr/bin/env python
"""Az átemelt Thayer-javítások osztályai és tartalmi szabályai (F241-KI23.4).

A szerkesztő, 2026-12-23, erre: „Maradhat a Thayer kb. 850 élő javítása két független forrás nélkül is?”: „Igen, maradjanak”;
„maradjanak”; a hiányjelre: „Igen, jó így”; a négy Platón-helyre: „Igen, írjátok át”. Mérés: naplok/BEOLVASZTAS/thayer/JELENTES.md.

Az engedély a `thayer` lánc rögzített naplójára szól (`atemelt.PROFILOK`); itt csak az áll, mit írhat egy osztály sora. Minden
osztály magában szigorú: ami a szabályán túl változtat, bukik; „magában elég, a többi igazolással” ág nincs.

  arva_jel      a `regi` egyetlen „>”, az `uj` üres; a cellában nincs hozzá nyitó „<”
  zarojel       egyetlen zárójel („<>” is) törlése, beírása vagy cseréje; a cella párosítatlan zárójeleinek száma csökken
  szorend       ugyanazok a héber szavak, pontozással együtt, más sorrendben; minden más jel és szó a helyén
  heber_betu    egyetlen héber szó egy-két mássalhangzója; az új szó a sor héber tanújánál áll (vagy a `BETU_ZART` sora)
  egyeb         mondatcsonk („… szóra” -> „… fordítására használja”), héber szórend, szóköz a szám mellett, vagy az `EGYEB_ZART` sora
  ketseges_nev  a `NEVEK` zárt táblája; Platón művénél és a modern szótárcímnél nem
  beszuras      a `BESZURASOK` 15 helye, a szöveg lenyomatával
  kiesesjel     csak „[…]” (és szóköze) a „, ;” alakú üres helyre; a sor megnézett tanúja (Thayer-szócikk vagy vers) megvan
  sofista       a `SOFISTA` négy helye, az LSJ „Pl. Sph.” idézetével
"""
import hashlib
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

SZAKASZOK, FORDITASOK = 'adat/thayer_szakaszok.tsv', 'adat/forditasok.tsv'
# a csereterv `ok` mezője -> az egyetlen osztály, amelybe tartozhat
OK_OSZTALY = {'heber_sorrend': 'szorend', 'arva_jel': 'arva_jel', 'b78:zarojel': 'zarojel', 'b78:heber_betu': 'heber_betu',
              'b78:egyeb': 'egyeb', 'ketseges_nev': 'ketseges_nev', 'beszuras': 'beszuras', 'jel': 'kiesesjel',
              'sofista': 'sofista'}
OSZTALYOK = tuple(sorted(OK_OSZTALY.values()))
# osztály -> a táblák, amelyeket írhat; ami itt nem áll, csak a magyar fordítást
_TABLAK = {'beszuras': (SZAKASZOK,), 'kiesesjel': (SZAKASZOK, FORDITASOK)}

NEVEK = {'Sophocles': 'Szophoklész', 'Homer': 'Homérosz'}
_NEV_RX = re.compile(r'(Sophocles|Homer)(?:-?(t[óő]l))?')
_MODERN_RX = re.compile(r'\W*(?:Greek )?(?:Lex|Gloss)')                   # E. A. Sophocles szótára
_SZOFISTA_RX = re.compile(r'Platón\W*$')

SOFISTA = {('G1624', 'sz4'): ('Platón, Sophocles, o. 222 a', 'Platón, A szofista, o. 222 a'),
           ('G1243', 'sz4'): ('Platón, Szophoklész, o. 267 b', 'Platón, A szofista, o. 267 b'),
           ('G0823', 'sz2'): ('Platón, Sophocles 229 d', 'Platón, A szofista 229 d'),
           ('G1365', 'sz2'): ('(Platón (Sophocles)', '(Platón (A szofista)')}

# tanú nélküli héberbetű-csere; vak ítélet: jó
BETU_ZART = {('G5043', 'sz4', 'הַגְּבִיאִים', 'הַנְּבִיאִים')}
# egyedi mondatjavítások, egyenként vak ítélettel (naplok/BEOLVASZTAS/thayer/vak/); bővíteni csak új ítélettel
EGYEB_ZART = {
    ('G2671', 'sz2', 'Verfiuchung,Verwünschung', 'Verfluchung, Verwünschung'),
    ('G2671', 'sz2', 'a Septuaginta főként כְּלָלָה megfelelője', 'a Septuaginta főként a קְלָלָה megfelelője'),
    ('G5356', 'sz2', 'Aeschylus és Hérodotosz óta', 'Aiszkhülosz és Hérodotosz óta'),
    ('G0012', 'sz2', 'a klasszikus görögben melléknév, (ος, (a ὁ βύσσος = βυθός szóból), feneketlen',
     'a klasszikus görögben melléknév (a ὁ βύσσος = βυθός szóból), feneketlen'),
    ('G0012', 'sz2', 'Aeschylus, a Septuaginta (931) 950', 'Aiszkhülosz, Heten Théba ellen (931) 950'),
    ('G0012', 'sz2', 'Római Kelemen, 1 Cor. 20, 5 [ET] ἀβύσσων', 'Római Kelemen első levele 20,5: ἀβύσσων'),
    ('G0012', 'sz2', 'uo. 59, 3 [ET] ὁ ἐπιβλέπων', 'uo. 59,3: ὁ ἐπιβλέπων'),
    ('G0012', 'sz2', '(Act. Thom.32ὁ τήν', '(Tamás cselekedetei 32: ὁ τήν'),
    ('G0012', 'sz2', 'B. D. American edition under the word )', 'B. D. amerikai kiadás, a címszónál)'),
    ('G0012', 'sz2', "Innen: 'a mélység' tengere:", 'Innen a tengerről mint „mélységről”:'),
    ('G1944', 'sz2', '(Bölcs 3:12 ( Bölcs 3:13 ); Bölcs 14:8>;', '(Bölcs 3:12–13; 14:8;'),
    ('G0647', 'sz4', 'a helyen, We egy ilyennek a másolata.', 'a helyen, közlik egy ilyennek a másolatát.'),
    ('G3857', 'sz2', 'Delitzsch, We lag das Paradies?', 'Delitzsch, Wo lag das Paradies?')}

# (strong, sorszam) -> SHA-1(`regi` TAB `uj`); a szöveg az adat/thayer_forras_javitas.tsv jóváhagyott pótlása, elöl egy szóközzel
BESZURASOK = {
    ('G0260', '4'): '99849da2ea6ce3c9a6f55a88cbed36a28cbcef6b', ('G0575', '13'): '0aa30adae0c082b2ebd1449181e19ffff877185c',
    ('G0846', '23'): '1ca0a46f18c05bdb526eddbae35e45fcdfc86ff9', ('G1100', '4'): 'bdd076bde9f45fa5b4f98a25be40ce858a95b71d',
    ('G1909', '49'): '37946269f999ce9263869d8dffffa2d4f6d92d36', ('G2675', '5'): 'eb2d3a6b1179a026d90c1e8b2ca6f33e242842c0',
    ('G3536', '2'): '70e3a68ee5e14556d2b475c332bdaba0e0eb19aa', ('G3563', '4'): '55e9a1ef8888c23dd484e4c6bae2f006fd36355c',
    ('G4151', '6'): 'bc8da4dbf33f478f66c26973677a1c0270783e38', ('G4404', '2'): 'c4711c888c481e0283b60f623ab2f4ef60f8b2f2',
    ('G4405', '4'): '3ecd9ad6f68941cc5122ccda0f140b39b0f064ff', ('G4406', '4'): 'f5e504085944cf8ebbc960192fc180d7ef7894ef',
    ('G4407', '2'): '0be96abfa8097529ed8041c7f3d06c99f7badcf0', ('G5132', '5'): 'c58d706915fb676554108c4b574a323d08952f40',
    ('G5567', '4'): '6f8cd93f3691b4451e5392e0470e0fb10994ae13'}

JEL = '[…]'
_HEBER = re.compile('[\u05d0-\u05ea]')
_VEG = str.maketrans('\u05da\u05dd\u05df\u05e3\u05e5', '\u05db\u05de\u05e0\u05e4\u05e6')
_ZAROJEL = re.compile(r'[()\[\]<>]')


def _massalhangzok(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if '\u05d0' <= c <= '\u05ea').translate(_VEG)


def _atrendezes(regi, uj):
    """Igaz, ha a két alak csak a héber szavak (pontozással együtt vett) sorrendjében tér el."""
    a, b = ([x for x in re.split('[ \u05be]', s) if x] for s in (regi, uj))
    vaz = [[x if not _HEBER.search(x) else None for x in s] for s in (a, b)]
    return a != b and sorted(a) == sorted(b) and vaz[0] == vaz[1] and regi.count('\u05be') == uj.count('\u05be')


def _arva_jel(k, regi, uj, tanuk):
    return None if (regi, uj) == ('>', '') else 'csak egyetlen „>” jelet törölhet'


def _zarojel(k, regi, uj, tanuk):
    if re.sub(r'\s', '', _ZAROJEL.sub('', regi)) != re.sub(r'\s', '', _ZAROJEL.sub('', uj)):
        return 'a zárójelen kívül mást is változtat'
    a, b = _ZAROJEL.findall(regi), _ZAROJEL.findall(uj)
    egy = [a[:i] + x + a[i + n:] for i in range(len(a) + 1)
           for n, x in [(1, [])] + [(n, [z]) for n in (0, 1) for z in '()[]']]      # „<”, „>” csak törölhető
    if a == b or b not in egy:
        return 'nem pontosan egy zárójelet töröl, ír be vagy cserél'
    if ' '.join(_ZAROJEL.sub(' ', regi).split()) != ' '.join(_ZAROJEL.sub(' ', uj).split()) and _ZAROJEL.sub('', regi) != _ZAROJEL.sub('', uj):
        return 'a szóközöket is átírja'
    return None


def _szorend(k, regi, uj, tanuk):
    return None if _atrendezes(regi, uj) else 'nem csak a héber szavak sorrendje változik'


def _heber_betu(k, regi, uj, tanuk):
    if (k['strong'], k.get('jelentes_szam'), regi, uj) in BETU_ZART:
        return None
    a, b = regi.split(' '), uj.split(' ')
    mas = [(x, y) for x, y in zip(a, b) if x != y]
    if len(a) != len(b) or len(mas) != 1 or any(re.search('[^\u0591-\u05ea]', x) for x in mas[0]):
        return 'nem egyetlen héber szót változtat'
    x, y = map(_massalhangzok, mas[0])
    if len(x) != len(y) or not 1 <= sum(c != d for c, d in zip(x, y)) <= 2:
        return 'nem egy-két mássalhangzót cserél'
    if not any(nev in ('MACULA_HEBER', 'TAHOT') and y in map(_massalhangzok, idezet.split()) for nev, _h, idezet in tanuk):
        return 'az új szó nem áll a sor héber tanújánál'
    return None


def _egyeb(k, regi, uj, tanuk):
    if (k['strong'], k.get('jelentes_szam'), regi, uj) in EGYEB_ZART:
        return None
    if re.fullmatch(r'(?:a )?Septuaginta [^;:()]*szóra;?', regi) and _HEBER.search(regi) and regi.count('szóra') == 1 \
            and uj == regi.replace('szóra', 'fordítására használja'):
        return None
    if _atrendezes(regi, uj):
        return None
    # csak beszúrt szóköz, szám és betű vagy pont és szám között („Sept.622γέροντα”)
    if uj != regi and uj == re.sub(r'(?<=\d)(?=[^\W\d_])|(?<=[^\W\d_])(?=\d)|(?<=[^\W\d_]{4}\.)(?=\d)', ' ', regi):
        return None
    return 'nem ismert mintájú, és nem áll a zárt listán'


def _ketseges_nev(k, regi, uj, tanuk):
    m = _NEV_RX.fullmatch(regi)
    vart = m and NEVEK[m[1]] + (('től' if m[1] == 'Sophocles' else 'tól') if m[2] else '')
    if not m or uj not in (vart, NEVEK[m[1]] + (m[2] or '')) or m[2] and uj != vart:
        return 'nem a zárt névtábla cseréje'
    return None


def _beszuras(k, regi, uj, tanuk):
    if not uj.startswith(regi + ' ') or BESZURASOK.get((k['strong'], k.get('sorszam'))) != \
            hashlib.sha1((regi + '\t' + uj).encode('utf-8')).hexdigest():
        return 'nem a 15 jóváhagyott beszúrás egyike'
    return None


def _kiesesjel(k, regi, uj, tanuk):
    if uj.count(JEL) <= regi.count(JEL) or re.sub(r'\s', '', uj.replace(JEL, '')) != re.sub(r'\s', '', regi.replace(JEL, '')):
        return 'nem csak „[…]” jelet ír be'
    if any(not re.search(r'[,;]\s*$', uj[:m.start()]) or not re.match(r'\s*;', uj[m.end():]) for m in re.finditer(re.escape(JEL), uj)):
        return 'a jel nem két írásjel közti üres helyen áll'
    if not any(nev == 'MACULA_GOROG' or nev == 'THAYER' and hely == k['strong'] for nev, hely, _idezet in tanuk):
        return 'nincs megnézett tanúja (a szócikk Thayer-szövege vagy a vers)'
    return None


def _sofista(k, regi, uj, tanuk):
    if SOFISTA.get((k['strong'], k.get('jelentes_szam'))) != (regi, uj):
        return 'nem a négy jóváhagyott Platón-hely egyike'
    if not any(nev == 'LSJ' and hely == k['strong'] and idezet.startswith('Pl. Sph. ') for nev, hely, idezet in tanuk):
        return 'nincs LSJ-idézet („Pl. Sph.”)'
    return None


_SZABALYOK = {'arva_jel': _arva_jel, 'zarojel': _zarojel, 'szorend': _szorend, 'heber_betu': _heber_betu, 'egyeb': _egyeb,
              'ketseges_nev': _ketseges_nev, 'beszuras': _beszuras, 'kiesesjel': _kiesesjel, 'sofista': _sofista}


def tartalom_baj(osztaly, tabla, kulcs, ok, regi, uj, tanuk):
    """Az osztály tartalmi szabályának hibája vagy None. `kulcs`: a kulcs mezői; `tanuk`: [(név, hely, idézet)], a sor
    megtalált tételei."""
    if osztaly not in _SZABALYOK:
        return 'ismeretlen osztály: %s' % osztaly[:40]
    if OK_OSZTALY.get(ok) != osztaly:
        return 'a sor `ok` mezője (%s) nem `%s` osztályú' % (ok, osztaly)
    if tabla not in _TABLAK.get(osztaly, (FORDITASOK,)):
        return 'a `%s` osztály nem írhatja ezt a táblát: %s' % (osztaly, tabla)
    if not re.fullmatch(r'G\d{4}', kulcs.get('strong', '')):
        return 'a kulcsban nincs Strong-szám'
    baj = _SZABALYOK[osztaly](kulcs, regi, uj, tanuk)
    return baj and '`%s`: %s' % (osztaly, baj)


def paratlan(s):
    """A párosítatlan zárójelek száma, a három fajta külön számolva."""
    ki = 0
    for nyit, zar in ('()', '[]', '<>'):
        nyitva = 0
        for c in s:
            if c == nyit:
                nyitva += 1
            elif c == zar and nyitva:
                nyitva -= 1
            elif c == zar:
                ki += 1
        ki += nyitva
    return ki


_KOVETKEZO = re.compile(r'(?:kk?(?:\.|(?=\)))|ff?(?![^\W\d_]))')                      # „10:25>k.”: a „következő vers” jele


def folytatas_jele(osztaly, szoveg, p):
    """Igaz, ha az árva „>” egy szám és a hozzá tartozó „k.”, „kk.”, „f”, „ff” közt áll: a törlése a jelet a számhoz adja vissza."""
    return osztaly == 'arva_jel' and szoveg[p - 1:p].isdigit() and bool(_KOVETKEZO.match(szoveg, p + 1))


def hely_baj(osztaly, szoveg, p, regi, uj):
    """A csere hibája a cella szövegében (`szoveg`: a csere előtt, `p`: a hely), vagy None."""
    elotte, utana = szoveg[:p], szoveg[p + len(regi):]
    if osztaly == 'arva_jel' and elotte.count('<') > elotte.count('>'):
        return 'a „>” nem árva: nyitó „<” áll előtte'
    if osztaly == 'zarojel' and paratlan(elotte + uj + utana) >= paratlan(szoveg):
        return 'a párosítatlan zárójelek száma nem csökken'
    if osztaly == 'ketseges_nev' and (_SZOFISTA_RX.search(elotte) or _MODERN_RX.match(utana) or re.search(r'E\. ?A\. ?$', elotte)):
        return 'a név itt Platón műve vagy modern szerző'
    return None
