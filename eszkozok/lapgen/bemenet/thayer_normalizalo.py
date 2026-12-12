"""lapgen.bemenet.thayer_normalizalo — a Thayer magyar szövegének determinisztikus normalizálója (DT-F241aa K46,
DT-F241v K39, DT-F241w K42; a 2. változat: DT-F241ab–af).

A gerinc a Thayer-szakasz magyar szövegét (B14) a B78 javítósorai UTÁN ezen a függvényen vezeti át
(`gerinc.thayer_fa`); a sorrend kötött, mert a B78 `hibas_alak`-ja a nyers szövegre illeszkedik. A forrástábla
(`adat/forditasok.tsv`), a `forras_hash` és a fordítási kapuk bemenete nem változik (DT28): a normalizálás csak a
lapgen olvasási útján történik.

Három lépés, ebben a sorrendben (mindegyik önállóan idempotens):

- `szetesett_jel` (K42): az elárvult „>” törlése (nincs hozzá nyitó „<”, és közvetlenül előtte nem szóköz, „-” vagy
  „=” áll), és a szóközös `( x )` zárójel `(x)`-re szűkítése;
- `nevalak` (K39 + DT-F241ac): az angol (és a régi magyar) antik szerzőnév a magyar alakra, a modern szótár címében
  vagy szerzőjeként álló név védett; a ragos alakok a táblában soronként megadott raggal;
- `idezojel` (K46): a `'` és a `` ` `` jelpárok „…”-re, beágyazva »…«-re; a szón belüli aposztróf, a görög elízió,
  a birtokos többes és minden páratlan (kétes) jel változatlan.

A glossza-kinyerés nem változhat (DT-F241ab): a `normalizal` eredménye `NormalizaltSzoveg`, amely a normalizálás
előtti alakot is hordozza (`nyers`); a `szotari_glossza` Thayer-függvényei ebből nyernek.
"""
import difflib
import re

_GOROG = re.compile('[Ͱ-Ͽἀ-῿]')


class NormalizaltSzoveg(str):
    """A normalizált szöveg (str), mellette a normalizálás előtti alak (`nyers`): a `thayer_fa` így mindkét alakot
    hordozza (DT-F241ab: a glossza a nyersből nyerődik)."""

    def __new__(cls, szoveg, nyers):
        ki = super().__new__(cls, szoveg)
        ki.nyers = nyers
        return ki

    def __reduce__(self):
        return (NormalizaltSzoveg, (str(self), self.nyers))

    def reszlet(self, reszlet):
        """A nyers alakból kinyert részlet (glossza) a normalizált alakban: `reszlet_normalizal(self.nyers, …)`."""
        return reszlet_normalizal(self.nyers, reszlet)


def nyers_alak(szoveg):
    """A normalizálás előtti alak, ha a szöveg a normalizálóból jön; különben maga a szöveg."""
    return getattr(szoveg, 'nyers', szoveg)


# --- K39 + DT-F241ac: névalak ----------------------------------------------------------------------------------------
# soronként: (a cserélendő alakok, a magyar alak, a -tól/-től rag, a -nál/-nél rag a magyar alakon). A ragos bemenet
# (angol vagy régi tő + magyar rag) a magyar alakra a sor ragjával kerül: a magánhangzó-illeszkedés és a hasonulás a
# táblában áll, nem kódból becsült. Az első 17 sor angol alakja a K39 táblája (`adat/thayer_sigla.tsv`, `antik
# szerző`); a régi magyar alakok (`Aelianus`, `Strabó`/`Strabón`, `Pindaros`) a DT-F241ac szerint.
NEVSOROK = (
    (('Aeschylus',), 'Aiszkhülosz', 'Aiszkhülosztól', 'Aiszkhülosznál'),
    (('Sophocles',), 'Szophoklész', 'Szophoklésztől', 'Szophoklésznél'),
    (('Euripides',), 'Euripidész', 'Euripidésztől', 'Euripidésznél'),
    (('Diodorus',), 'Diodórosz', 'Diodórosztól', 'Diodórosznál'),
    (('Aelian', 'Aelianus'), 'Ailianosz', 'Ailianosztól', 'Ailianosznál'),
    (('Demosthenes',), 'Démoszthenész', 'Démoszthenésztől', 'Démoszthenésznél'),
    (('Aristophanes',), 'Arisztophanész', 'Arisztophanésztől', 'Arisztophanésznél'),
    (('Strabo', 'Strabó', 'Strabón'), 'Sztrabón', 'Sztrabóntól', 'Sztrabónnál'),
    (('Theophrastus',), 'Theophrasztosz', 'Theophrasztosztól', 'Theophrasztosznál'),
    (('Pindar', 'Pindaros'), 'Pindarosz', 'Pindarosztól', 'Pindarosznál'),
    (('Hesiod',), 'Hésziodosz', 'Hésziodosztól', 'Hésziodosznál'),
    (('Homer',), 'Homérosz', 'Homérosztól', 'Homérosznál'),
    (('Polybius',), 'Polübiosz', 'Polübiosztól', 'Polübiosznál'),
    (('Lucian',), 'Lukianosz', 'Lukianosztól', 'Lukianosznál'),
    (('Thucydides',), 'Thuküdidész', 'Thuküdidésztől', 'Thuküdidésznél'),
    (('Xenophon',), 'Xenophón', 'Xenophóntól', 'Xenophónnál'),
    (('Aristotle',), 'Arisztotelész', 'Arisztotelésztől', 'Arisztotelésznél'),
)
# a K39 angol alakjai → magyar alak (a `thayer_sigla.tsv` konzisztencia-tesztjének kulcsa)
NEVTABLA = {s[0][0]: s[1] for s in NEVSOROK}
_RAGOK = (('tól', 'től'), ('nál', 'nél'))
# {bemeneti alak (tő vagy tő+rag): kimeneti alak}
NEVALAKOK = {}
for _alakok, _magyar, _tol, _nal in NEVSOROK:
    for _a in _alakok:
        NEVALAKOK[_a] = _magyar
        for _rag in _RAGOK[0]:
            NEVALAKOK[_a + _rag] = _tol
        for _rag in _RAGOK[1]:
            NEVALAKOK[_a + _rag] = _nal
# a modern szótár (E. A. Sophocles, Ebeling Lex. Homer, …) címe és szerzője védett: a számláló (`folt_szamlalo`
# `NEVALAK_RX`) ugyanezt a védelmet használja (egy forrás)
NEV_VEDELEM_ELOTTE = r"(?<!Lex\. )(?<!Lexicon )"
NEV_VEDELEM_UTANA = r"(?!'?s? ?,? ?(?:Lexicon|Glossary|Lex\b|Gloss))(?! \(Lexicon)(?! professzor)(?! pedig Lex)"
_NEV_RX = re.compile(r"%s\b(%s)\b%s" % (NEV_VEDELEM_ELOTTE, '|'.join(sorted(NEVALAKOK, key=len, reverse=True)),
                                        NEV_VEDELEM_UTANA))


def nevalak(t):
    """A névalak-csere (K39, DT-F241ac); a védett (modern szótári) helyek változatlanok."""
    return _NEV_RX.sub(lambda m: NEVALAKOK[m.group(1)], t)


# --- K46: idézőjel ---------------------------------------------------------------------------------------------------
# birtokos többes számú szótárnevek: `Sophocles' Lexicon`
_TOBBES_NEVEK = ('Sophocles', 'Harpers', 'Stephanus', 'Hesychius', 'Gesenius', 'Christus')


def _osztaly(c):
    if c == '':
        return 'B'
    if c.isspace():
        return 'S'
    if _GOROG.match(c):
        return 'G'
    if c.isalpha():
        return 'L'
    if c.isdigit():
        return 'D'
    return c


def idezojel_parok(t):
    """([(nyitó, záró)], {pozíció: ok}) — a `'` és a `` ` `` jelek párosítása veremmel. A páratlan jel marad; az ok
    `atiras`, `szonbelul`, `birtokos_tobbes`, `pont_utan`, `gorog_elizio` vagy `kétes` (nem eldönthető)."""
    verem, parok, maradt = [], [], {}
    for m in re.finditer("['`]", t):
        i, ch = m.start(), m.group()
        p = _osztaly(t[i - 1] if i else '')
        n = _osztaly(t[i + 1] if i + 1 < len(t) else '')
        if ch == '`':
            verem.append(i)
            continue
        if p in ('B', 'S', '(', '[', '„', '—', '–') and n != 'B':
            verem.append(i)                                              # nyitó
            continue
        if p == '-':
            maradt[i] = 'atiras'                                         # el-'Aziriyeh
            continue
        if p == 'L' and n == 'L':
            maradt[i] = 'szonbelul'                                      # Winer's, o'clock
            continue
        if p == 'L' and n == 'S' and t[:i].endswith(_TOBBES_NEVEK):
            maradt[i] = 'birtokos_tobbes'                                # Sophocles' Lexicon
            continue
        if p == '.' and n == 'L':
            maradt[i] = 'pont_utan'                                      # Alex.'s Kitto
            continue
        if p == 'G' and n in ('S', ',', ';', '.', ')'):
            utana = t[i + 1:].lstrip()[:1]
            if not verem or (utana and _GOROG.match(utana)):
                maradt[i] = 'gorog_elizio'                               # ἀφ' ὑμῶν, θ'.
                continue
        if n == 'L' and p != 'L':
            if not verem and p == ',':
                verem.append(i)                                          # ,'túlbőség,'
                continue
            if not verem:
                maradt[i] = 'kétes'
                continue
        if verem:
            parok.append((verem.pop(), i))                               # záró
        else:
            maradt[i] = 'kétes'
    for o in verem:
        maradt[o] = 'kétes'
    return parok, maradt


def ketes_jelek(t):
    """A nem eldönthető (páratlan, nem szón belüli, nem elíziós) jelek pozíciói: a normalizáló nem nyúl hozzájuk
    (DT-F241ae); a számláló „nem eldönthető” számként mutatja őket."""
    return sorted(i for i, ok in idezojel_parok(t)[1].items() if ok == 'kétes')


def idezojel(t):
    """A páros `'…'` / `` `…' `` idézet „…”-re; a nyitott „…” vagy egy külső pár belsejében »…«-re (DT-F241ad)."""
    parok, _ = idezojel_parok(t)
    jel = {}
    for o, c in parok:
        jel[o], jel[c] = 'o', 'c'
    ki, mely, belso = [], 0, []
    for i, ch in enumerate(t):
        if i in jel:
            if jel[i] == 'o':
                belso.append(mely > 0)
                ki.append('»' if mely > 0 else '„')
                mely += 1
            else:
                ki.append('«' if (belso.pop() if belso else False) else '”')
                mely = max(0, mely - 1)
        else:
            if ch == '„':
                mely += 1
            elif ch == '”':
                mely = max(0, mely - 1)
            ki.append(ch)
    return ''.join(ki)


# --- K42: szétesett jel ----------------------------------------------------------------------------------------------
_ZAROJEL_SZOKOZ_RX = re.compile(r'\( ([^()\n]{1,80}) \)')


def szetesett_jel(t):
    """Az elárvult „>” törlése (a „<” párja hiányzik; a szóköz, „-”, „=” utáni relációjel marad) és a szóközös
    `( x )` zárójel `(x)`-re."""
    ki, nyitott = [], 0
    for i, ch in enumerate(t):
        if ch == '<':
            nyitott += 1
        elif ch == '>':
            elozo = t[i - 1] if i else ''
            if nyitott:
                nyitott -= 1
            elif elozo and not elozo.isspace() and elozo not in '-=':
                continue
        ki.append(ch)
    return _ZAROJEL_SZOKOZ_RX.sub(r'(\1)', ''.join(ki))


def szerkesztesek(t):
    """A normalizálás a nyers szöveg koordinátáiban: [(kezdet, vég, csere)] a nyers szöveg rendjében, átfedés nélkül
    (törlés: üres csere; név: a teljes alak cseréje; idézőjel: egy jel cseréje). A nyers szövegen sorban alkalmazva a
    `normalizal` eredményét adja (a teszt ezt ellenőrzi)."""
    # 1. szetesett_jel: a megmaradó karakterek nyers indexe
    ki1, m1, nyitott = [], [], 0
    torolt = []
    for i, ch in enumerate(t):
        if ch == '<':
            nyitott += 1
        elif ch == '>':
            elozo = t[i - 1] if i else ''
            if nyitott:
                nyitott -= 1
            elif elozo and not elozo.isspace() and elozo not in '-=':
                torolt.append(i)
                continue
        ki1.append(ch)
        m1.append(i)
    o1 = ''.join(ki1)
    o1b, m1b, utolso = [], [], 0
    for m in _ZAROJEL_SZOKOZ_RX.finditer(o1):
        o1b.append(o1[utolso:m.start() + 1])
        m1b.extend(m1[utolso:m.start() + 1])
        torolt.append(m1[m.start() + 1])
        o1b.append(m.group(1))
        m1b.extend(m1[m.start(1):m.end(1)])
        torolt.append(m1[m.end(1)])
        o1b.append(')')
        m1b.append(m1[m.end() - 1])
        utolso = m.end()
    o1b.append(o1[utolso:])
    m1b.extend(m1[utolso:])
    o1, m1 = ''.join(o1b), m1b
    ed = [(i, i + 1, '') for i in torolt]
    # 2. nevalak: a név a nyersben is összefüggő (betűk; törölt jel nincs benne)
    o2, m2, utolso = [], [], 0
    for m in _NEV_RX.finditer(o1):
        o2.append(o1[utolso:m.start()])
        m2.extend(m1[utolso:m.start()])
        csere = NEVALAKOK[m.group(1)]
        ed.append((m1[m.start()], m1[m.end() - 1] + 1, csere))
        o2.append(csere)
        m2.extend([None] * len(csere))
        utolso = m.end()
    o2.append(o1[utolso:])
    m2.extend(m1[utolso:])
    o2 = ''.join(o2)
    # 3. idezojel: egy jel, egy csere
    o3 = idezojel(o2)
    for i, (a, b) in enumerate(zip(o2, o3)):
        if a != b:
            ed.append((m2[i], m2[i] + 1, b))
    return sorted(ed)


def reszlet_normalizal(nyers, reszlet):
    """A nyers szövegből kinyert részlet (a glossza: összefüggő részlet vagy kihagyásos, szóköz-normalizált, „…”-re
    vágott alak) a normalizált alakban (DT-F241ab, B út: a kiválasztás a nyersből, a megjelenés normalizált). A részlet
    karakterei a nyers szöveghez illesztődnek (`difflib`, a leghosszabb egyező blokkok); a teljesen lefedett
    szerkesztés a részletre is érvényes, a részben lefedett név (a vágás a név közepén) a részlet végéről elmarad.
    Szerkesztés nélküli szövegnél a részlet változatlan."""
    if not reszlet or not nyers:
        return reszlet
    ed = szerkesztesek(nyers)
    if not ed:
        return reszlet
    terkep = [None] * len(reszlet)
    for a, b, n in difflib.SequenceMatcher(None, nyers, reszlet, autojunk=False).get_matching_blocks():
        for k in range(n):
            terkep[b + k] = a + k
    hova = {r: j for j, r in enumerate(terkep) if r is not None}
    csere, torol, vag = {}, set(), None
    for s, e, uj in ed:
        js = [hova.get(r) for r in range(s, e)]
        if all(j is None for j in js):
            continue
        if None in js or js != list(range(js[0], js[0] + len(js))):
            # részben lefedett szerkesztés: csak a részlet végi csonka név lehet (a 70 karakteres vágás)
            vag = min(j for j in js if j is not None) if vag is None else min(vag, min(j for j in js if j is not None))
            continue
        if uj:
            csere[js[0]] = uj
            torol.update(js[1:])
        else:
            torol.update(js)
    ki = []
    for j, ch in enumerate(reszlet):
        if vag is not None and j >= vag and terkep[j] is not None:
            continue
        if j in torol:
            continue
        ki.append(csere.get(j, ch))
    ki = ''.join(ki)
    if vag is not None:
        ki = ki[:-1].rstrip(' ,;') + '…' if ki.endswith('…') else ki.rstrip(' ,;')
    return ki


def normalizal(t):
    """A három lépés (`szetesett_jel` → `nevalak` → `idezojel`); az eredmény `NormalizaltSzoveg`, a normalizálás
    előtti alakkal (`nyers`). Üres vagy None bemenet változatlan."""
    if not t:
        return t
    nyers = nyers_alak(t)
    return NormalizaltSzoveg(idezojel(nevalak(szetesett_jel(str(t)))), nyers)
