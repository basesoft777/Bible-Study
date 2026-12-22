#!/usr/bin/env python
"""A tisztán alaki javítások zárt szabálylistája (F241-KI23.1; a szerkesztő, 2026-12-22: „mehet igy”).

Ami itt szerepel, tanú nélkül mehet be a közös beolvasztón, mert a gép a cella mai szövegéből maga számolja újra: a javasolt
cserének helyre és bájtra azonosnak kell lennie a szabály egyik szerkesztésével (`szabaly_szerint`). Minden más csere
tartalmi, és két független tanút kér (D56).

Szabályok (a hatókör szabályonként a `HATOKOR` táblában; a Thayer hatóköre: `adat/forditasok.tsv`, szotar=Thayer,
mezo=forditas_hu):
  nevalak         antik szerzőnév angol vagy régi alakja a projekt magyar alakjára (K39, DT1160), a védett helyek nélkül;
                  Sophocles és Homer nincs benne (l. lent)
  idezojel        páros '…' / `…' idézet „…”-re, beágyazva »…«-re (K46); egy csere a teljes külső pár
  zarojel_szokoz  a szóközös „( x )” zárójel „(x)”-re (K42)
  et_torles       az „[ET]” szerkesztői jel és az előtte álló egy szóköz törlése (D62 7.; a szerkesztő, 2026-12-22)
  geres_hely      a BDB angol szövegében (`adat/bdb_szakaszok.tsv`, szoveg) a héber futam ELSŐ szava elé került ׳ jel a szó
                  végére (D62 7.); a futam belsejében tilos, mert ott a jel az előző rövidítésé („ד ׳בנה”)

NEM alaki, ezért két tanút kér, bár a lapgen normalizálója ma szabályból végzi:
  Sophocles és Homer névalakja, és a „… to <név>” (Lex. to Xenophon, Index to Aristotle): az adatban modern szerző (E. A.
  Sophocles) és modern műcím (Nagelsbach, Homer. Theol.) is áll így, a szövegkörnyezet dönti el, melyik;
  a héber betűt tartalmazó idézőjelpár: a `'` az átírás jele is lehet (`'ayin ע`);
  az árva „>” törlése (K42): többször elveszett hivatkozás mellett áll, a hiány nyoma lehet;
  a héber futam megfordítása (T4): a szórend tartalmi állítás.

A szabályok a `lapgen/bemenet/thayer_normalizalo.py` szűkített másolatai: az a modul a Thayer-lánccal (KI23.4) megszűnik, a naplók
utómérése viszont ezután is újraszámolja a szabályt. Amíg mindkettő él, a teszt a teljes Thayer-adaton egyezteti őket (alaki szerkesztés csak az lehet, amit a lapgen is ad).
Meglévő szabály nem módosítható, mert a rá hivatkozó naplósorok utómérése bukna: új viselkedés új szabálynévvel kerül be.
"""
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

JEL = 'ALAKI::'                     # a napló és a csere `tanuk` mezője: ALAKI::<szabály>
_GOROG = re.compile('[Ͱ-Ͽἀ-῿]')
_HEBER = re.compile('[\u0590-\u05ff\ufb1d-\ufb4f]')


# --- névalak ----------------------------------------------------------------------------------------------------------
# soronként: (a cserélendő alakok, a magyar alak, a -tól/-től rag, a -nál/-nél rag a magyar alakon). A ragos bemenet
# (angol vagy régi tő + magyar rag) a magyar alakra a sor ragjával kerül: a magánhangzó-illeszkedés és a hasonulás a
# táblában áll, nem kódból becsült. Az angol alak a K39 táblája (`adat/thayer_sigla.tsv`, `antik
# szerző`); a régi magyar alakok (`Aelianus`, `Strabó`/`Strabón`, `Pindaros`) a DT1160 szerint.
NEVSOROK = (
    (('Aeschylus',), 'Aiszkhülosz', 'Aiszkhülosztól', 'Aiszkhülosznál'),
    (('Euripides',), 'Euripidész', 'Euripidésztől', 'Euripidésznél'),
    (('Diodorus',), 'Diodórosz', 'Diodórosztól', 'Diodórosznál'),
    (('Aelian', 'Aelianus'), 'Ailianosz', 'Ailianosztól', 'Ailianosznál'),
    (('Demosthenes',), 'Démoszthenész', 'Démoszthenésztől', 'Démoszthenésznél'),
    (('Aristophanes',), 'Arisztophanész', 'Arisztophanésztől', 'Arisztophanésznél'),
    (('Strabo', 'Strabó', 'Strabón'), 'Sztrabón', 'Sztrabóntól', 'Sztrabónnál'),
    (('Theophrastus',), 'Theophrasztosz', 'Theophrasztosztól', 'Theophrasztosznál'),
    (('Pindar', 'Pindaros'), 'Pindarosz', 'Pindarosztól', 'Pindarosznál'),
    (('Hesiod',), 'Hésziodosz', 'Hésziodosztól', 'Hésziodosznál'),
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
# `NEVALAK_RX`) a lapgen védelmét használja; itt a „to <név>” és a kötőjeles rag is védett
NEV_VEDELEM_ELOTTE = r"(?<!Lex\. )(?<!Lexicon )(?<! to )"
NEV_VEDELEM_UTANA = r"(?!'?s? ?,? ?(?:Lexicon|Glossary|Lex\b|Gloss))(?! \(Lexicon)(?! professzor)(?! pedig Lex)(?!-)"
_NEV_RX = re.compile(r"%s\b(%s)\b%s" % (NEV_VEDELEM_ELOTTE, '|'.join(sorted(NEVALAKOK, key=len, reverse=True)),
                                        NEV_VEDELEM_UTANA))


# --- idézőjel ---------------------------------------------------------------------------------------------------------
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


def idezojel(t):
    """A páros `'…'` / `` `…' `` idézet „…”-re; a nyitott „…” vagy egy külső pár belsejében »…«-re (DT1161)."""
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


# --- szabályok --------------------------------------------------------------------------------------------------------
_ZAROJEL_SZOKOZ_RX = re.compile(r'\( ([^()\n]{1,80}) \)')


def _nevalak(t):
    return [(m.start(), m.end(), NEVALAKOK[m.group(1)]) for m in _NEV_RX.finditer(t)]


def _idezojel(t):
    """A külső párok teljes szakasza egy-egy csere: a jelenkénti csere a másik jelet páratlanná tenné."""
    uj, ki, veg = idezojel(t), [], -1
    for o, c in sorted(idezojel_parok(t)[0]):
        if o > veg:
            veg = c
            if not _HEBER.search(t[o:c + 1]):
                ki.append((o, c + 1, uj[o:c + 1]))
    return ki


def _zarojel_szokoz(t):
    return [(m.start(), m.end(), '(%s)' % m.group(1)) for m in _ZAROJEL_SZOKOZ_RX.finditer(t)]


def _et_torles(t):
    """Az `[ET]` és az előtte álló egy szóköz; nem lép, ha a törlés két betűt vagy számot tapasztana össze."""
    ki = []
    for m in re.finditer(r' ?\[ET\]', t):
        if not (t[:m.start()][-1:].isalnum() and t[m.end():m.end() + 1].isalnum()):
            ki.append((m.start(), m.end(), ''))
    return ki


GERES = '\u05f3'
_HB = '\u0590-\u05f2\ufb1d-\ufb4f'                             # héber betű vagy jel, a geres nélkül
_GERES_SZO_RX = re.compile('%s([\u05d0-\u05ea\ufb1d-\ufb4f][%s]*)(?![%s%s\'(\\[])' % (GERES, _HB, _HB, GERES))
_SZIGLUM_VEG_RX = re.compile('[\u1d00-\u1dbf][0-9]?$')          # felső indexes sziglum: ᵐ5, ᵑ0
_HEBER_UTAN_RX = re.compile('[%s%s]([^%s%s]*)$' % (_HB, GERES, _HB, GERES))


def _geres_hely(t):
    """A szó elé került ׳ a szó végére, csak a héber futam első szaván: előtte vagy nincs héber a szövegben, vagy az
    utolsó héber jel óta latin betű vagy számjegy áll. Nem lép felső indexes sziglum után, és ha a szót közvetlenül
    `(`, `[`, aposztróf vagy újabb ׳ követi (ott a jel helye nem egyértelmű)."""
    ki = []
    for m in _GERES_SZO_RX.finditer(t):
        elotte = t[:m.start()].rstrip()
        heber = _HEBER_UTAN_RX.search(elotte)
        if _SZIGLUM_VEG_RX.search(elotte) or heber and not re.search('[A-Za-z0-9]', heber.group(1)):
            continue
        ki.append((m.start(), m.end(), m.group(1) + GERES))
    return ki


SZABALYOK = {'nevalak': _nevalak, 'idezojel': _idezojel, 'zarojel_szokoz': _zarojel_szokoz, 'et_torles': _et_torles,
             'geres_hely': _geres_hely}
# szabály -> (tábla, mező, a kulcs kötelező tagja vagy None)
_THAYER_HU = ('adat/forditasok.tsv', 'forditas_hu', 'szotar=Thayer')
HATOKOR = {'nevalak': _THAYER_HU, 'idezojel': _THAYER_HU, 'zarojel_szokoz': _THAYER_HU, 'et_torles': _THAYER_HU,
           'geres_hely': ('adat/bdb_szakaszok.tsv', 'szoveg', None)}


def szerkesztesek(szabaly, t):
    """[(kezdet, vég, új)] a szabály szerkesztései a szövegen, átfedés nélkül; a változatlan hely kimarad."""
    return [(s, e, uj) for s, e, uj in SZABALYOK[szabaly](t) if t[s:e] != uj]


def szabaly_szerint(szabaly, t, p, regi, uj):
    """Igaz, ha a csere (hely, régi, új) bájtra a szabály egyik szerkesztése ezen a szövegen."""
    return (p, p + len(regi), uj) in szerkesztesek(szabaly, t) and t[p:p + len(regi)] == regi


def hatokorben(szabaly, sor):
    """Igaz, ha a sor a szabály hatókörében áll (`HATOKOR`)."""
    tabla, mezo, kulcstag = HATOKOR[szabaly]
    return sor['tabla'] == tabla and sor['mezo'] == mezo and (kulcstag is None or kulcstag in sor['kulcs'].split('|'))


def szabaly_neve(tanuk):
    """Az `ALAKI::<szabály>` mező szabályneve; None, ha a mező nem ilyen alakú. A név ismertségét a hívó nézi."""
    return tanuk[len(JEL):] if tanuk.startswith(JEL) else None
