"""Az arculati token-fájl (`konfig/arculat.json`) betöltése, ellenőrzése és a token-blokk előállítása (#98 M1, DT-F98e).

A token-fájl az arculat egyetlen forrása: a színek (világos és sötét téma), a betűcsaládok, a betűméretek, a sorközök, a
térközök és a lekerekítések értékei. A stíluslap (`statikus/olvaso.css`) egyetlen token-értéket sem ismétel, csak
`var(--…)`-hivatkozást tartalmaz. A token-blokk (`:root` és a két sötét téma-blokk) nem generált fájl a repóban: a szerver a
`/arculat.css?v=<hash>` útvonalon adja, a statikus export ugyanebből a függvényből (`css_blokk`) írja ki.

A CSS-változó neve a csoportból és a kulcsból áll: `szin.bg` → `--bg`, `betucsalad.ui` → `--font-ui`,
`betumeret.X` → `--fs-X`, `sorkoz.X` → `--lh-X`, `terkoz.X` → `--space-X`, `lekerekites.X` → `--radius-X`.

**Megjelenés (F-BETU, 2026-11-16).** A lap három, egymástól független választást visel a `<html>` elemen: `data-betu`
(betűkészlet: `mostani`, `a`, `b`, `c`), `data-szin` (színséma: `klasszikus`, `papir`, `pala`, `olajzold`, `szepia`, `sarki`, `pasztell`, `retro`, `rozsakvarc`, `felhofeher`) és `data-mod` (`vilagos`,
`sotet`, `rendszer`). A `mostani` készlet a `betucsalad` csoport, a többi a `betukeszlet` csoport felülírása; a `klasszikus` séma a `szin`
csoport, a többi a `szinsema` csoport (minden színtoken mindkét módban). A token-blokk a `:root` alapjára (mostani, klasszikus,
világos) teszi a felülírásokat; a sötét érték a `data-mod="sotet"`-re és a `rendszer` mód `prefers-color-scheme: dark` esetére jár.

A betöltés csak a formát ellenőrzi (ismeretlen csoport, rossz név vagy rossz alakú érték: indulási hiba). A mentés
tartományai és a regiszterhez kötött írási jog az M2 mentési végpontjának dolga.
"""
import hashlib
import json
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ALAP_UT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'konfig', 'arculat.json')
FAJLNEV = 'arculat.json'

# csoport → CSS-változó előtag; a sorrend a token-blokk sorrendje
ELOTAG = {'szin': '--', 'betucsalad': '--font-', 'betumeret': '--fs-', 'sorkoz': '--lh-', 'terkoz': '--space-', 'lekerekites': '--radius-'}
TEMAK = ('light', 'dark')

# a megjelenés választásai (a `<html>` jelölőinek értékei); az első az alap (a felhasználó jóváhagyásáig ideiglenes: F-BETU)
BETUK = ('mostani', 'a', 'b', 'c')
SZINEK = ('klasszikus', 'papir', 'pala', 'olajzold', 'szepia', 'sarki', 'pasztell', 'retro', 'rozsakvarc', 'felhofeher')
MODOK = ('vilagos', 'sotet', 'rendszer')
ALAP = {'betu': BETUK[0], 'szin': SZINEK[0], 'mod': MODOK[0]}
# a választások olvasói neve (a Megjelenés menü); a `jel` a betűkészlet rövid jele
BETU_NEV = {'mostani': ('Mostani', 'Source Serif 4 + IBM Plex Sans'), 'a': ('A', 'Literata + Inter'),
            'b': ('B', 'Newsreader + Geist'), 'c': ('C', 'Inter')}
SZIN_NEV = {'klasszikus': 'Klasszikus', 'papir': 'Papír', 'pala': 'Pala', 'olajzold': 'Olajzöld',
            'szepia': 'Szépia', 'sarki': 'Sarki', 'pasztell': 'Pasztell', 'retro': 'Retró', 'rozsakvarc': 'Rózsakvarc', 'felhofeher': 'Felhőfehér'}
MOD_NEV = {'vilagos': 'Világos', 'sotet': 'Sötét', 'rendszer': 'Rendszer szerint'}

NEV = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
SZIN = re.compile(r'^(?:#[0-9a-fA-F]{3}|#[0-9a-fA-F]{6}'
                  r'|rgb\(\s*\d{1,3}\s*,\s*\d{1,3}\s*,\s*\d{1,3}\s*\)'
                  r'|hsl\(\s*\d{1,3}(?:\.\d+)?\s*,\s*\d{1,3}(?:\.\d+)?%\s*,\s*\d{1,3}(?:\.\d+)?%\s*\))$')
HOSSZ = re.compile(r'^\d+(?:\.\d+)?(?:px|rem|em)$')
PX = re.compile(r'^\d+(?:\.\d+)?px$')
SZAM = re.compile(r'^\d+(?:\.\d+)?$')
# betűcsalád: idézett és csupasz nevek vesszővel; CSS-t lezáró vagy HTML-be törő jel nem lehet benne
CSALAD = re.compile(r'^[A-Za-z0-9 ",\-]+$')

ERTEK_MINTA = {'betumeret': HOSSZ, 'terkoz': HOSSZ, 'lekerekites': PX, 'sorkoz': SZAM, 'betucsalad': CSALAD}


class ArculatHiba(ValueError):
    pass


def ellenoriz(adat):
    """A token-fájl formájának ellenőrzése; hibánál ArculatHiba, a hibás kulcs megnevezésével."""
    if not isinstance(adat, dict):
        raise ArculatHiba('arculat.json: a gyökér nem objektum')
    ismeretlen = set(adat) - set(ELOTAG) - {'verzio', 'betukeszlet', 'szinsema'}
    if ismeretlen:
        raise ArculatHiba('arculat.json: ismeretlen csoport: %s' % ', '.join(sorted(ismeretlen)))
    if adat.get('verzio') != 1:
        raise ArculatHiba('arculat.json: a verzio nem 1')
    for csop in ELOTAG:
        if not isinstance(adat.get(csop), dict) or not adat[csop]:
            raise ArculatHiba('arculat.json: hiányzó vagy üres csoport: %s' % csop)
        for nev, ertek in adat[csop].items():
            if not NEV.match(nev):
                raise ArculatHiba('arculat.json: rossz token-név: %s.%s' % (csop, nev))
            if csop == 'szin':
                if not isinstance(ertek, dict) or set(ertek) != set(TEMAK):
                    raise ArculatHiba('arculat.json: a szín tokenje két témát vár (light, dark): szin.%s' % nev)
                for t in TEMAK:
                    if not isinstance(ertek[t], str) or not SZIN.match(ertek[t]):
                        raise ArculatHiba('arculat.json: rossz színérték: szin.%s.%s = %r' % (nev, t, ertek[t]))
            elif not isinstance(ertek, str) or not ERTEK_MINTA[csop].match(ertek):
                raise ArculatHiba('arculat.json: rossz érték: %s.%s = %r' % (csop, nev, ertek))
    # a betűkészletek: a `mostani` a betucsalad csoport; a többi ugyanazokat a szerepeket adja
    bk = adat.get('betukeszlet')
    if not isinstance(bk, dict) or set(bk) != set(BETUK[1:]):
        raise ArculatHiba('arculat.json: a betukeszlet csoport kulcsai: %s' % ', '.join(BETUK[1:]))
    for k, csal in bk.items():
        if not isinstance(csal, dict) or set(csal) != set(adat['betucsalad']):
            raise ArculatHiba('arculat.json: a betukeszlet.%s szerepei a betucsalad szerepei: %s' % (k, ', '.join(sorted(adat['betucsalad']))))
        for szerep, ertek in csal.items():
            if not isinstance(ertek, str) or not CSALAD.match(ertek):
                raise ArculatHiba('arculat.json: rossz érték: betukeszlet.%s.%s = %r' % (k, szerep, ertek))
    # a színsémák: a `klasszikus` a szin csoport; a többi minden színtokent mindkét módban megad
    ss = adat.get('szinsema')
    if not isinstance(ss, dict) or set(ss) != set(SZINEK[1:]):
        raise ArculatHiba('arculat.json: a szinsema csoport kulcsai: %s' % ', '.join(SZINEK[1:]))
    for k, tok in ss.items():
        if not isinstance(tok, dict) or set(tok) != set(adat['szin']):
            raise ArculatHiba('arculat.json: a szinsema.%s tokenjei a szin csoport tokenjei' % k)
        for nev, ertek in tok.items():
            if not isinstance(ertek, dict) or set(ertek) != set(TEMAK):
                raise ArculatHiba('arculat.json: a szín tokenje két témát vár (light, dark): szinsema.%s.%s' % (k, nev))
            for t in TEMAK:
                if not isinstance(ertek[t], str) or not SZIN.match(ertek[t]):
                    raise ArculatHiba('arculat.json: rossz színérték: szinsema.%s.%s.%s = %r' % (k, nev, t, ertek[t]))
    return adat


def szinek(adat, szin, tema):
    """{token: érték} egy séma egy módjára (a `klasszikus` a szin csoport)."""
    forras = adat['szin'] if szin == SZINEK[0] else adat['szinsema'][szin]
    return {n: forras[n][tema] for n in forras}


def betucsaladok(adat, betu):
    """{szerep: betűcsalád} egy betűkészletre (a `mostani` a betucsalad csoport)."""
    return dict(adat['betucsalad'] if betu == BETUK[0] else adat['betukeszlet'][betu])


def valtozok(adat, tema='light'):
    """[(CSS-változó, érték)] a token-blokk sorrendjében; a színek a megadott téma értékével."""
    ki = []
    for csop, elo in ELOTAG.items():
        for nev in sorted(adat[csop]):
            ertek = adat[csop][nev][tema] if csop == 'szin' else adat[csop][nev]
            ki.append((elo + nev, ertek))
    return ki


MINTA_SZEREP = (('lap', 'bg'), ('kiem', 'accent'), ('arany', 'gold'), ('vonal', 'rule'))


def minta_valtozok(adat, tema):
    """[(CSS-változó, érték)] a Megjelenés választó mintáihoz: `--minta-betu-<készlet>` (a szövegbetű) és
    `--minta-<séma>-<lap|kiem|arany|vonal>` (a séma színe a megadott módban)."""
    ki = [('--minta-betu-%s' % b, betucsaladok(adat, b)['text']) for b in BETUK]
    for sz in SZINEK:
        c = szinek(adat, sz, tema)
        ki += [('--minta-%s-%s' % (sz, nev), c[tok]) for nev, tok in MINTA_SZEREP]
    return ki


def _szin_decl(adat, szin, tema):
    d = ' '.join('%s%s: %s;' % (ELOTAG['szin'], n, e) for n, e in sorted(szinek(adat, szin, tema).items()))
    return d + (' color-scheme: dark;' if tema == 'dark' else ' color-scheme: light;')


def css_blokk(adat):
    """A token-blokk (CSS-szöveg). `:root`: minden token az alap választással (mostani betű, klasszikus séma, világos mód);
    utána a betűkészletek (`data-betu`), a nem klasszikus sémák világos értéke (`data-szin`), végül a sötét értékek: kifejezett
    sötét mód (`data-mod="sotet"`) és a rendszer szerinti mód sötét rendszer-beállítással (`prefers-color-scheme: dark`). A sémás
    sötét szabály (`[data-szin][data-mod]`) erősebb a klasszikus sötétnél (`[data-mod]`), így a sorrend nem számít."""
    sorok = ['/* GENERÁLT: eszkozok/olvaso_szerver/konfig/arculat.json (arculat.py, css_blokk). Kézzel ne szerkeszd: a forrás a token-fájl. */',
             ':root {']
    sorok += ['  %s: %s;' % (v, e) for v, e in valtozok(adat, 'light')]
    sorok += ['  color-scheme: light;']
    # a Megjelenés választó mintái (sablonok/_megjelenes.html): a betűkészlet szövegbetűje és a sémák pöttyei a látott módban
    sorok += ['  %s: %s;' % (v, e) for v, e in minta_valtozok(adat, 'light')]
    sorok += ['}']
    for b in BETUK[1:]:
        sorok.append(':root[data-betu="%s"] { %s }' % (b, ' '.join('%s%s: %s;' % (ELOTAG['betucsalad'], n, e) for n, e in sorted(betucsaladok(adat, b).items()))))
    for sz in SZINEK[1:]:
        sorok.append(':root[data-szin="%s"] { %s }' % (sz, _szin_decl(adat, sz, 'light')))
    minta_sotet = ' '.join('%s: %s;' % (v, e) for v, e in minta_valtozok(adat, 'dark') if not v.startswith('--minta-betu-'))
    sorok.append(':root[data-mod="sotet"] { %s }' % _szin_decl(adat, SZINEK[0], 'dark'))
    sorok.append(':root[data-mod="sotet"] { %s }' % minta_sotet)
    for sz in SZINEK[1:]:
        sorok.append(':root[data-szin="%s"][data-mod="sotet"] { %s }' % (sz, _szin_decl(adat, sz, 'dark')))
    sorok.append('@media (prefers-color-scheme: dark) {')
    sorok.append('  :root[data-mod="rendszer"] { %s }' % _szin_decl(adat, SZINEK[0], 'dark'))
    sorok.append('  :root[data-mod="rendszer"] { %s }' % minta_sotet)
    for sz in SZINEK[1:]:
        sorok.append('  :root[data-szin="%s"][data-mod="rendszer"] { %s }' % (sz, _szin_decl(adat, sz, 'dark')))
    sorok += ['}', '']
    return '\n'.join(sorok)


def ervenyes(betu=None, szin=None, mod=None):
    """A megjelenés választása érvényes értékekkel ({'betu', 'szin', 'mod'}); ismeretlen vagy hiányzó érték helyén az alap."""
    return {'betu': betu if betu in BETUK else ALAP['betu'], 'szin': szin if szin in SZINEK else ALAP['szin'],
            'mod': mod if mod in MODOK else ALAP['mod']}


def html_nyito(m):
    """A lap `<html>` nyitó címkéje a megjelenés jelölőivel (az értékek a fix listákból: escape nem kell)."""
    m = ervenyes(**m)
    return '<html lang="hu" data-betu="%s" data-szin="%s" data-mod="%s">' % (m['betu'], m['szin'], m['mod'])


def tartalom_hash(nyers):
    """A token-fájl tartalmának kivonata (a sorvég-különbség nem számít); a lap gyorsítótár-kulcsába, az ETag-be és a
    stíluslap címébe (`/arculat.css?v=`) kerül."""
    return hashlib.sha256(nyers.replace(b'\r\n', b'\n')).hexdigest()[:16]


class Arculat:
    """A betöltött token-fájl: `adat` (ellenőrzött szótár), `hash`, `css` (a token-blokk)."""

    def __init__(self, ut, nyers):
        self.ut = ut
        try:
            adat = json.loads(nyers.decode('utf-8'))
        except (UnicodeDecodeError, json.JSONDecodeError) as ex:
            raise ArculatHiba('arculat.json: nem olvasható JSON (%s): %s' % (ut, ex)) from ex
        self.adat = ellenoriz(adat)
        self.hash = tartalom_hash(nyers)
        self.css = css_blokk(self.adat)

    @classmethod
    def betolt(cls, ut=None):
        ut = ut or ALAP_UT
        with open(ut, 'rb') as f:
            return cls(ut, f.read())

    @classmethod
    def konfigbol(cls, konfig_dir):
        """A konfiguráció könyvtárának `arculat.json`-ja, ha van; különben a szerver alap token-fájlja."""
        ut = os.path.join(konfig_dir, FAJLNEV) if konfig_dir else None
        return cls.betolt(ut if ut and os.path.exists(ut) else None)

    def tokenek(self):
        """A CSS-változók halmaza (a regiszter és a stíluslap összevetéséhez)."""
        return {v for v, _ in valtozok(self.adat)} | {v for v, _ in minta_valtozok(self.adat, 'light')}
