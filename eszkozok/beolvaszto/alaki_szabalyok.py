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
  maqqef_rafe     a BDB angol és magyar szövegében a maqqéf helyére került rafe (U+05BF) → maqqéf, az F105 `maqqef_javit`
                  szabálya szerint (D59; F241-KI23.9)
  seol_atiras     ugyanott a „Sh®°ôl” torz átírás rögzített párja: angolul „Sheʾôl”, magyarul „Seól” (D59; F241-KI23.9)
  rovidites_jel   ugyanott a szó elejére került rövidítőjel (׳) a rövidített szó végére, a G0–G3 csoportban, csak címszó- vagy
                  Jahve-tanúval (KI23_7 4. pont; F241-KI23.18). A G1–G3 és a Jahve-tanús (JAHVE) csoport csak akkor lép, ha a
                  csoport és a tábla (nyelv) legalább 50 soros, 98%-os vak mintája az `alaki_mintak.tsv`-ben áll; a G0 helye
                  csak a saját soronkénti vak ítéletével (`alaki_iteletek.tsv`). A lap és az olvasó ütköző helye (X1), a két
                  elcsúszott jel (X11) és a szó belsejébe kerülő jel (X13) nem megy be, akkor sem, ha a hely csak a lánc
                  előtti szövegen esik ide.
  angol_maradek   a magyar BDB-ben angolul maradt nyelvtani és szerkesztői szó (absolute, critical note, on the passage …), mértékegység
                  és tört-kódmaradék („1/2 miles”, „1/2-Jan”) zárt,
                  helyhez kötött mintatáblából (`_ANGOL_MARADEK`), és tíz igei hely, ahol a „status absolutus” a névszói alak
                  neve volt (F241-KU28.9; a szerkesztő, 2026-12-30: „Igen, javítsd”)
  zart_hely       ugyanott, mindkét nyelven: hét név szerint jóváhagyott hely (`_ZART_HELY`), három dátummá torzult tört és négy rosszul
                  feloldott könyvcím-rövidítés; NEM általános szabály, a tanú alapja a szerkesztő ítélete helyenként (DT-F241dpz;
                  2026-12-30: „Igen, mind a hetet”); új hely ide csak ugyanilyen döntéssel kerülhet, új szabálynévvel
  zart_hely_hu    csak a magyar BDB: öt név szerint jóváhagyott hely hét cseréje (`_ZART_HELY_HU`: H5953, H8400, H5471, H4761, H5920);
                  a `zart_hely`-hez hasonlóan NEM általános szabály (DT-F241dqa; a szerkesztő, 2027-01-02: „Igen, javítsa”)

A `maqqef_rafe` és a `seol_atiras` cseréje változatlan környezetet is hordozhat (`KORNYEZETES`): a csere a szabály egy vagy több TELJES
szerkesztését tartalmazza, és azokon kívül bájtra változatlan.

NEM alaki, ezért két tanút kér, bár a lapgen normalizálója ma szabályból végzi:
  Sophocles és Homer névalakja, és a „… to <név>” (Lex. to Xenophon, Index to Aristotle): az adatban modern szerző (E. A.
  Sophocles) és modern műcím (Nagelsbach, Homer. Theol.) is áll így, a szövegkörnyezet dönti el, melyik;
  a héber betűt tartalmazó idézőjelpár: a `'` az átírás jele is lehet (`'ayin ע`);
  az árva „>” törlése (K42): többször elveszett hivatkozás mellett áll, a hiány nyoma lehet;
  a héber futam megfordítása (T4): a szórend tartalmi állítás.

A szabályok a lapgen egykori Thayer-normalizálójának (`archivum/thayer_normalizalo/`, a Thayer-lánccal, KI23.4, megszűnt) szűkített
másolatai; a naplók utómérése ezután is újraszámolja a szabályt.
Meglévő szabály nem módosítható, mert a rá hivatkozó naplósorok utómérése bukna: új viselkedés új szabálynévvel kerül be.
"""
import difflib
import functools
import re
import sys
import unicodedata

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


RAFE, MAQQEF = '\u05bf', '\u05be'
_VEGBETU = dict(zip('\u05db\u05de\u05e0\u05e4\u05e6', '\u05da\u05dd\u05df\u05e3\u05e5'))      # kaf, mem, nun, pe, cáde
_VEGBETUK = frozenset(_VEGBETU.values())
_SVA = '\u05b0'
_PONTOK = frozenset('\u05b0\u05b1\u05b2\u05b3\u05b4\u05b5\u05b6\u05b7\u05b8\u05b9\u05ba\u05bb\u05c7')   # magánhangzó-pontok (a sva is)
_VAV_JOD, _ALEF = '\u05d5\u05d9', '\u05d0'


def _hb(c):
    return '\u05d0' <= c <= '\u05ea'


def _hjel(c):
    return '\u0591' <= c <= '\u05c7' and c != MAQQEF


def _szotag_zaro(s, b, e):
    """Az F105 kivétele: pont nélküli rafés betű nyitott szótag után. 'utana', 'marad' (szón belüli rafe) vagy None."""
    p = b - 1
    while p >= 0 and _hjel(s[p]):
        p -= 1
    if p < 0 or not _hb(s[p]) or s[p] in _VAV_JOD or not any(c in _PONTOK and c != _SVA for c in s[p + 1:b]) \
            or any(c in _PONTOK for c in s[b + 1:e]):
        return None
    return 'marad' if (e < len(s) and s[e] in _VAV_JOD) or s[b] == _ALEF else 'utana'


def _maqqef_rafe(t):
    """Az F105 `maqqef_javit` (eszkozok/bdb_rovidites.py, a KI23.9 után archivum/bdb_egyreteg/) másolata, amely a
    szerkesztéseket adja: rafénként a legszűkebb változó szakasz, az egymásba érők összevonva. `hol`: a karakterek eredeti helye."""
    if RAFE not in t:
        return []
    s, hol, szakaszok, i = list(t), list(range(len(t))), [], 0
    while i < len(s):
        if s[i] != RAFE:
            i += 1
            continue
        b = i - 1                                   # a rafét hordozó betű
        while b >= 0 and _hjel(s[b]):
            b -= 1
        if b < 0 or not _hb(s[b]):
            i += 1
            continue
        e = b + 1                                   # a betű jeleinek vége
        while e < len(s) and _hjel(s[e]):
            e += 1
        kov = s[e] if e < len(s) else ''
        zaro = _szotag_zaro(s, b, e)
        if zaro == 'marad':
            i += 1
            continue
        rafe = hol[i]
        if s[b] not in _VEGBETUK and (_hb(kov) or kov == GERES) and zaro != 'utana':      # maqqéf a betű elé
            p = b - 1
            while p >= 0 and (_hjel(s[p]) or s[p] == GERES):
                p -= 1
            if p < 0 or not _hb(s[p]):
                i += 1
                continue
            tol = hol[b]
            if GERES not in s[p + 1:b] and s[p] in _VEGBETU:
                s[p], tol = _VEGBETU[s[p]], hol[p]
            del s[i], hol[i]
            s.insert(b, MAQQEF)
            hol.insert(b, hol[b])
            szakaszok.append((tol, rafe + 1))
            i += 1
        elif kov and _hb(kov):                                                            # maqqéf a betű jelei után
            veg = hol[e]
            del s[i], hol[i]
            s.insert(e - 1, MAQQEF)
            hol.insert(e - 1, veg - 1)
            szakaszok.append((rafe, veg))
        elif kov == ' ' and e + 1 < len(s) and _hb(s[e + 1]):                             # a szóköz helyére
            szakaszok.append((rafe, hol[e] + 1))
            del s[i], hol[i]
            s[e - 1] = MAQQEF
        else:
            i += 1
    ossz = []
    for tol, ig in sorted(szakaszok):
        if ossz and tol < ossz[-1][1]:
            ossz[-1][1] = max(ossz[-1][1], ig)
        else:
            ossz.append([tol, ig])
    ki, k = [], 0
    for tol, ig in ossz:
        while k < len(s) and hol[k] < tol:
            k += 1
        kezd = k
        while k < len(s) and hol[k] < ig:
            k += 1
        ki.append((tol, ig, ''.join(s[kezd:k])))
    return ki


_SEOL = 'h\u00ae\u00b0\u00f4l'                                     # h®°ôl
_SEOL_RX = re.compile('(?<![^\\W\\d_])([Ss])' + _SEOL)
_SEOL_ALAK = {'adat/bdb_szakaszok.tsv': 'he\u02be\u00f4l', 'adat/forditasok.tsv': 'e\u00f3l'}       # Sheʾôl, Seól


def _seol_atiras(t, tabla):
    return [(m.start(), m.end(), m.group(1) + _SEOL_ALAK[tabla]) for m in _SEOL_RX.finditer(t)] if tabla in _SEOL_ALAK else []


# --- rövidítőjel (F241-KI23.18; a kapitány döntése, KI23_7 4. pont) -----------------------------------------------------
# A KI23.7 `jelek.py` `geres_helyek` és `tanu` szabályának másolata (a lapgen és az olvasó szabályai változhatnak, a naplók
# utómérése viszont ezt számolja újra). Csak a G0–G3 csoport megy be, csak címszó- vagy Jahve-tanúval; az X1 (a lap és az olvasó
# máshová tenné), az X2, az X11 és a szó belsejébe tevő hely (X13) soha. A címszót és a mért vak mintát a beolvasztó adja (`kornyezet`); nélkülük a szabálynak nincs
# szerkesztése.
_RB = '\u05d0-\u05ea\ufb1d-\ufb4f'                                  # héber alapbetű
_RJ = '\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4-\u05c7'                 # pontozás, a maqqéf és a geres nélkül
_RMAQ = '\u05be'
_R0 = re.compile('(%s)([%s][%s]*)%s(\\s+)%s(?=[%s])' % ('[%s][%s%s]*?' % (_RB, _RB, _RJ), _RB, _RJ.replace('\u05bf', ''),
                                                        '\u05bf', GERES, _RB))
_R1 = re.compile('(?<![%s%s%s])((?:[%s][%s]*){1,2})(\\s*,?\\s+)%s(?!\u05d9[%s]*(?![%s%s]))(?=[%s])'
                 % (_RB, _RJ, GERES, _RB, _RJ, GERES, _RJ, _RB, _RJ, _RB))
_R2 = re.compile('(?<![%s%s%s])%s((?:[%s][%s]*){1,3})(?![%s%s%s])' % (_RB, _RJ, GERES, GERES, _RB, _RJ, _RB, _RJ, GERES))
# a lap és az olvasó szabálya (`bdb_rovidites.ROVIDITES_RE`): az X1 ezt nézi; a G1 ezen felül nem kettőz gerest
_R_LAP = re.compile('(?<![%s\u05b0-\u05c7])%s([%s][\u05b0-\u05c7]*)(?![%s\u05b0-\u05c7])' % (_RB, GERES, _RB, _RB))
_R_G1 = re.compile(_R_LAP.pattern + '(?!%s)' % GERES)
_R_SZO = re.compile('[%s][%s%s]*' % (_RB, _RB, _RJ))
_R_HELY = re.compile('(?<![%s%s])%s(?=[%s])' % (_RB, _RJ, GERES, _RB))
ROVIDITES_CSOPORTOK = ('G0', 'G1', 'G2', 'G3')                       # a beírható helyzetek; X1, X2 sosem
MINTA_CSOPORTOK = ROVIDITES_CSOPORTOK + ('JAHVE',)                  # a Jahve-tanús G1–G3 hely külön csoport
TILTOTT_CSOPORTOK = ('X1', 'X2', 'X11', 'X13')                       # a lánc előtti szövegen is tiltanak
JAHVE_TANU = 'döntés: DT445 (י׳ = Jahve)'


def betui(szo):
    """A szó héber alapbetűi, a végbetűk a közép alakjukon (a címszó-egyeztetés alapja)."""
    zaro = str.maketrans('\u05da\u05dd\u05df\u05e3\u05e5', '\u05db\u05de\u05e0\u05e4\u05e6')
    return ''.join(c for c in unicodedata.normalize('NFD', szo) if '\u05d0' <= c <= '\u05ea').translate(zaro)


def cimszavak(lemmak, fejek):
    """A Strong címszavai: a Strong-szótár lemmái és a szócikk `fej` sorainak első héber szava (egybetűs fejszó nem)."""
    ki = {betui(x) for x in lemmak if betui(x)}
    for s in fejek:
        m = re.search('[%s][%s%s]*' % (_RB, _RB, _RJ), s.replace(GERES, ''))     # a geres helyétől független
        if m and len(betui(m.group(0))) > 1:
            ki.add(betui(m.group(0)))
    return ki


def _rovid(szo, cimszo):
    """A szó a címszó rövidítése lehet-e: elöljárók (ו, ה, ב, כ, ל, מ, ש) után a címszó valódi kezdete."""
    b = betui(szo)
    for k in range(len(b)):
        if any(c.startswith(b[k:]) and c != b[k:] for c in cimszo):
            return True
        if b[k] not in '\u05d5\u05d4\u05d1\u05db\u05dc\u05de\u05e9':
            return False
    return False


def _rov_tanu(s, i, uj, cimszo):
    m = re.search('([%s][%s%s]*)%s' % (_RB, _RB, _RJ, GERES), uj)
    if not m:
        return ''
    szo = m.group(1)
    if betui(szo) == '\u05d9':
        return JAHVE_TANU
    if not _rovid(szo, cimszo):
        return ''
    k = i                       # a futam más, geres nélküli szava is lehet-e a rövidítés
    while k > 0 and re.match('[%s%s%s%s ]' % (_RB, _RJ, GERES, _RMAQ), s[k - 1]):
        k -= 1
    v = re.compile('[%s%s%s%s ]*' % (_RB, _RJ, GERES, _RMAQ)).match(s, k).end()
    mas = [x.group(0) for x in _R_SZO.finditer(s, k, v) if betui(x.group(0)) != betui(szo) and _rovid(x.group(0), cimszo)]
    return '' if mas else 'címszó: %s' % '/'.join(sorted(cimszo))


def _ket_jel(s, k, v):
    """A `jelek.py` X11 kivétele: a futam előtt árva geres áll, és a hátsó (elcsúszott) jel után legfeljebb hárombetűs héber szó
    következik: két rövidített szó, két elcsúszott jel, a hely gépileg nem dönthető el."""
    g = s.find(GERES, k, v)
    i = k
    while i > 0 and re.match(r'[%s%s\u05bf%s \(\[]' % (_RB, _RJ, _RMAQ), s[i - 1]):
        i -= 1
    if g < 0 or i == 0 or s[i - 1] != GERES or i - 1 == g or (i > 1 and re.match('[%s%s\u05bf]' % (_RB, _RJ), s[i - 2])):
        return False
    m = _R_SZO.match(s, g + 1)
    return bool(m) and len(betui(m.group(0))) <= 3


def _helyzetek(s):
    """[(a geres helye, (csoport, kezdet, vég, új))] minden szó elején álló geresre, a tanú nélkül."""
    ki = []
    r0 = {m.end() - 1: m for m in _R0.finditer(s)}
    r1 = {m.end() - 1: m for m in _R1.finditer(s)}
    r2 = {m.start(): m for m in _R2.finditer(s)}
    lap = {m.start(): m for m in _R_LAP.finditer(s)}
    g1 = {m.start(): m for m in _R_G1.finditer(s)}
    for m in _R_HELY.finditer(s):
        i = m.start()
        if i in r0:
            x = r0[i]
            h = ('G0', x.start(), x.end(), x.group(1) + _RMAQ + x.group(2) + GERES + x.group(3))
        elif i in r1:
            x = r1[i]
            uj = x.group(1) + GERES + x.group(2)
            h = ('X1', x.start(), lap[i].end(), uj + lap[i].group(1)) if i in lap else ('G2', x.start(), x.end(), uj)
        elif i in g1:
            h = ('G1', i, g1[i].end(), g1[i].group(1) + GERES)
        elif i in r2:
            h = ('G3', i, r2[i].end(), r2[i].group(1) + GERES)
        else:
            v = re.compile('%s[%s%s]+' % (GERES, _RB, _RJ)).match(s, i)
            h = ('X2', i, v.end(), s[i:v.end()])
        if h[0] in ROVIDITES_CSOPORTOK and h[3].endswith(GERES) and re.match('[%s%s]' % (_RB, _RJ), s[h[2]:h[2] + 1]):
            h = ('X13',) + h[1:]                # a szó a csere vége után folytatódik: a jel a szó belsejébe kerülne
        if h[0] in ROVIDITES_CSOPORTOK and _ket_jel(s, h[1], h[2]):
            h = ('X11',) + h[1:]
        ki.append((i, h))
    return ki


def rovidites_helyek(s, cimszo, alap=None):
    """[(csoport, kezdet, vég, új, tanú)] minden szó elején álló geresre; tiltott csoportnál és tanú nélkül nem írható. A
    Jahve-tanús G1–G3 hely csoportja `JAHVE`. `alap`: a cella lánc előtti szövege; ha a hely (a geres sorszáma szerint) ott
    tiltott csoportba esik, itt is az, akkor is, ha a mai szövegen már nem. Ha a geresek száma eltér, és az alapszövegben van
    tiltott hely, a sorszám nem követhető, ezért a cella egyetlen helye sem írható."""
    tilt, nem_kovetheto = {}, ''
    if alap is not None and alap != s:
        regiek = {alap[:i].count(GERES): h[0] for i, h in _helyzetek(alap) if h[0] in TILTOTT_CSOPORTOK}
        if alap.count(GERES) == s.count(GERES):
            tilt = regiek
        elif regiek:
            nem_kovetheto = sorted(regiek.values())[0]
    ki = []
    for i, h in _helyzetek(s):
        if h[0] in ROVIDITES_CSOPORTOK and (nem_kovetheto or s[:i].count(GERES) in tilt):
            h = (tilt.get(s[:i].count(GERES)) or nem_kovetheto,) + h[1:]
        tanu = _rov_tanu(s, h[1], h[3], cimszo) if h[0] in ROVIDITES_CSOPORTOK else ''
        if tanu == JAHVE_TANU and h[0] != 'G0':                          # a G0 helyzetre a G0 szigorúbb szabálya áll
            h = ('JAHVE',) + h[1:]
        ki.append(h + (tanu,))
    return ki


_ROVIDITETT = re.compile('([%s][%s%s]*)%s' % (_RB, _RB, _RJ, GERES))


def geres_mozdult(regi, uj):
    """Igaz, ha a csere gerest töröl vagy tesz be (a helyben maradó geres nem az; az áthelyezett igen)."""
    if GERES not in regi + uj:
        return False
    lepesek = difflib.SequenceMatcher(None, regi, uj, autojunk=False).get_opcodes()
    return any(op != 'equal' and GERES in regi[a:b] + uj[c:d] for op, a, b, c, d in lepesek)


def _helyek(s, resz):
    return [m.start() for m in re.finditer('(?=%s)' % re.escape(resz), s)]


def tanu_eltunt(s, p, uj, cimszo):
    """Igaz, ha a beírt `uj` rövidítésének a mai szövegen (`s`) nincs tanúja (a teljes `_rov_tanu`, a versengő címszóval).
    `p`: a sor mai helye; None (későbbi sor átfedi): a rövidített szó bármely tanú nélküli előfordulása elég."""
    m = _ROVIDITETT.search(uj)
    if not m:
        return False
    return any(not _rov_tanu(s, i, uj, cimszo) for i in ([p] if p is not None else _helyek(s, m.group(0))))


@functools.lru_cache(maxsize=None)
def _blokkok(a, b):
    """A két szöveg egyező szakaszai; tiszta függvény, a gyorsítótár csak az ismételt számítást takarítja meg."""
    return tuple(difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())


def tanu_elveszett(elotte, cimszo_elotte, utana, cimszo_utana, uj):
    """Másik lánc sorára, ahol a mai hely nem ismert: igaz, ha a rövidített szó egy tanús előfordulása a változás után tanú
    nélkül marad. Az előfordulásokat a két szöveg változatlan szakaszai kötik össze."""
    m = _ROVIDITETT.search(uj)
    if not m or elotte == utana and cimszo_elotte == cimszo_utana:     # változatlan szövegen és címszón nincs mi elveszni
        return False
    szo = m.group(0)
    blokkok = _blokkok(elotte, utana)
    parositott, elveszett_hely = set(), False
    for i in _helyek(elotte, szo):
        j = next((b + i - a for a, b, n in blokkok if a <= i and i + len(szo) <= a + n), None)
        parositott.add(j)
        if not _rov_tanu(elotte, i, uj, cimszo_elotte):
            continue
        if j is None:
            elveszett_hely = True
        elif not _rov_tanu(utana, j, uj, cimszo_utana):
            return True
    return elveszett_hely and any(not _rov_tanu(utana, j, uj, cimszo_utana)
                                  for j in _helyek(utana, szo) if j not in parositott)


def _rovidites_jel(t, kornyezet):
    ki = []
    for cs_, s, v, uj, tanu in rovidites_helyek(t, kornyezet['cimszo'], kornyezet.get('alap')):
        if not tanu:
            continue
        if cs_ == 'G0':                      # csak a saját soronkénti vak ítélettel; a csoportminta nem elég
            jo = kornyezet.get('itelt') is not None and kornyezet['itelt'](t, s, v, uj)
        else:
            jo = cs_ in kornyezet['engedett']
        if jo:
            ki.append((s, v, uj))
    return ki


# --- angolul maradt szó a magyar BDB-ben (F241-KU28.9) ------------------------------------------------------------------
# (minta, új alak): az első illeszkedő minta nyer; az előre- és hátranézés csak környezet. A helyeket az angol eredetivel vetettük össze;
# az általános `absolute` az igei használat („abszolút használatban”), a névszói helyek saját mintát kaptak.
_ANGOL_MARADEK = [(re.compile(m), u) for m, u in (
    ('\\babsolute(?= mindig névelővel)', 'status absolutus'),
    ('(?<=főnév: sarok; — )absolute(?= פ׳)', 'status absolutus'),
    ('(?<=többes szám: )absolute(?= פִּנּוֺת)', 'status absolutus'),
    ('(?<=Zak 14:10; )construct(?= פִּנּוֺת)', 'status constructus'),
    ('\\babsolute Ani(?= Ámós 5:22)', 'abszolút használatban'),
    ('\\babsolute\\b', 'abszolút használatban'),
    ('(?<=\\^)critical note\\b', 'kritikai jegyzet'),
    ('(?<=\\^)on the passage\\b', 'a helyhez'),
    ('(?<=arab \\[…\\]) image un(?:%n)?available\\b|(?<=arab \\[…\\]) image u%navailable\\b', ''),
    ('(?<=status constructusban) stative(?=, )', ''),
    ('\\btheoph\\.(?=\\))', 'teofánia'),
    ('(?<=\\()iron\\.(?=\\))', 'ironikusan'),
    ('(?<=; )iron\\.(?= Hab 2:13)', 'ironikusan'),
    ('\\biron\\.(?= ellentétben)', 'ironikus'),
    ('(?<=אֶל־ארץ, )construct(?= praegn\\.)', 'constructio'),
    ('\\bIron\\.(?= 1Kir 18:27)', 'Ironikusan'),
    ('\\baccusative asye(?= nem tartjátok)', 'aszerint, ahogy ti'),
    ('(?<== )accusative as(?= a felhő)', 'aszerint, ahogy'),
    ('(?<=status constructusban) state(?=, )', ''),
    ('(?<=אֶת־דְּרָכַי )according as ye(?= nem tartjátok)', 'aszerint, ahogy ti'),
    ('(?<=1 1/2 )hour \\(3 1/2 miles\\)(?= Hebrontól)', 'óra (3 1/2 mérföld)'),
    ('(?<=\\[5 1/2 )miles(?=\\] Lyddától)', 'mérföld'),
    ('(?<=28 1/2 )miles(?= keletre a Jordántól)', 'mérfölddel'),
    ('(?<=49,11 )kilograms\\b', 'kilogramm'),
    ('(?<=2 1/2 )cubits x 1 1/2 cubits\\b', 'könyök x 1 1/2 könyök'),
    ('(?<=azaz 3 1/2 )years\\b', 'év'),
    ('(?<=vagy 67 )cents\\b', 'cent'),
    ('(?<=RVm\\), We )false\\b', 'hamis'),
    ('(?<=húrkísérettel) accompaniment(?=\\?)', ''),
    ('ב accompaniment(?=; l\\. Di)', 'kísérő ב'),
    ('ב-val accomp\\.(?=\\), 46:14)', 'kísérő ב-val'),
    ('\\bLate Hebrew(?= Hiph`il = bibliai héber)', 'késői héber'),
    ('\\bEth expand(?=, szétterjed)', 'etióp kiterjed'),
    ('(?<=7:42 \\()twice in verse(?=\\))', 'a versben kétszer'),
    ('(?<=פַּרְוָוד, )suburb\\b', 'előváros'),
    ('(?<=ᵐ5 )Vulgate(?= Gf\\))', 'Vulgata'),
    ('\\bAramaeans(?= népről)', 'arám'),
    ('(?<=az arámi )land Aḫlamû-ból\\b', 'Aḫlamû földjéből'),
    ('(?<=perfectum )3miles(?= כ׳ 1Móz 49:6)', '3. hímnemű egyes szám'),
    ('>Bible:Zsolt Zsolt 19:15>', 'Zsolt 19:15'),
    ('<Bible:Zsolt 78:38>', 'Zsolt 78:38'),
    ('(?<=224 1/2)-Jangramm\\b', ' grain'),
    ('(?<=\\d/\\d)-Jan ?(?=idő|mérföld|ór[aá])', ' '),
    ('(?<= 3 )2-Jan(?= kijelölt)', '1/2'),
    ('(?<=Ez 46:14 )3-Jan(?=hin)', '1/3 '),
    ('(?<=Tel Arad, 16 )2-Jan(?=mérföldre)', '1/2 '),
    ('(?<=5Móz 32:15 \\()status absolutus(?=\\))', 'abszolút használatban'),
    ('(?<=Én 5:2 )status absolutus(?= zörgető)', 'abszolút használatban'),
    ('(?<=2Móz 35:25 )status absolutus(?=, 35:26)', 'abszolút használatban'),
    ('(?<=átvitt értelemben, )status absolutus(?= az igazakról)', 'abszolút használatban'),
    ('(?<=egyes szám )status absolutus(?= יַשִּׂיק)', 'abszolút használatban'),
    ('(?<=22, 27, 35; )status absolutus(?= 13:23)', 'abszolút használatban'),
    ('(?<=2Móz 21:13 \\(E; )status absolutus(?=\\))', 'abszolút használatban'),
    ('(?<=6:16, )status absolutus(?= 6:12)', 'abszolút használatban'),
    ('(?<=fejedelmeket tettek \\()status absolutus(?=; )', 'abszolút használatban'),
    ('(?<=1Sám 26:8; )status absolutus(?= 1Kir 18:34)', 'abszolút használatban'),
)]


def _angol_maradek(t):
    ki = []
    for rx, uj in _ANGOL_MARADEK:
        for m in rx.finditer(t):
            if not any(s < m.end() and m.start() < e for s, e, _u in ki):
                ki.append((m.start(), m.end(), uj))
    return sorted(ki)


# DT-F241dpz: (minta, új alak); a környezet köti a mintát egyetlen szócikkhez (H2307, H7237, H6894, H7124, H2387, H6253, H0070).
_ZART_HELY = [(re.compile(m), uj) for m, uj in (
    ('(?<= 3 )4-Jan(?=miles north of east from Lydda|mérföldre Lyddától)', '1/4 '),
    ('(?<=modern )Ammâ132-Jan(?=miles northeast from Heshbon)', 'ʿAmmân, 13 1/2 '),
    ('(?<= mai )Ammâ132-Janmiles(?= északkeletre Hesbontól)', 'ʿAmmân, 13 1/2 mérföldre'),
    ('(?<= 6:25 )4-Jan(?=kab;)', '1/4 '),
    ('(?<=Bo\\^Hieroz\\. )Participle(?= 2, 81 )', 'Pt.'),
    ('(?<=RA\\^1867, )plural(?= 7, Dr\\^Sm)', 'Pl.'),
    ('(?<=Jastr\\^Rel\\. )Babylonian passive(?= especially 202 | különösen 202 )', 'Bab. passim'),
    ('(?<=Descriptive Atlas of Cesn\\. )Collective\\^l, (?:plural|többes szám)(?= lxvi\\.)', 'Coll.^l, Pl.'),
)]


def _zart_hely(t):
    return sorted((m.start(), m.end(), uj) for rx, uj in _ZART_HELY for m in rx.finditer(t))


# DT-F241dqa: csak a magyar cella; a környezet köti a mintát egyetlen szócikkhez (H5953, H8400, H5471 kétszer, H4761, H5920 kétszer).
_ZART_HELY_HU = [(re.compile(m), uj) for m, uj in (
    ('(?<=\\(vö\\. arab )l\\. \\)(?=, mindig )', 'V.)'),
    ('(?<=alakra vö\\. arab )ragozás, l\\.(?= infinitivus Sta\\^§ 267\\))', 'V. ragozás'),
    ('(?<=κατοικοῦντα )ἔ(?= Αἰγύπτῳ)', 'ἐν'),
    ('(?<=ix\\. 14, 1 )Ζωαν(?=; ᵑ9 Sua)', 'Σωαν'),
    ('(?<=\\(head-tires AV:m RV\\), olv\\. )מַרְאשֵׁיכֶם, 13:8 \\(head-tiresAV:m RV\\), olv\\. (?=מֵרָאשֵׁיכֶם a fejetekről)', ''),
    ('(?<=-lel, שָׁת),,(?= 1Móz 41:33)', ','),
    ('(?<=שַׂר-lel, פָּקִיד),,(?= stb\\., 1Móz 41:34)', ','),
)]


def _zart_hely_hu(t):
    return sorted((m.start(), m.end(), uj) for rx, uj in _ZART_HELY_HU for m in rx.finditer(t))


SZABALYOK = {'nevalak': _nevalak, 'idezojel': _idezojel, 'zarojel_szokoz': _zarojel_szokoz, 'et_torles': _et_torles,
             'geres_hely': _geres_hely, 'maqqef_rafe': _maqqef_rafe, 'seol_atiras': _seol_atiras,
             'rovidites_jel': _rovidites_jel, 'angol_maradek': _angol_maradek, 'zart_hely': _zart_hely,
             'zart_hely_hu': _zart_hely_hu}
KORNYEZETES = frozenset(('maqqef_rafe', 'seol_atiras'))     # a csere változatlan környezetet is hordozhat
TABLAFUGGO = frozenset(('seol_atiras',))                    # az új alak a táblától (a nyelvtől) függ
KORNYEZETFUGGO = frozenset(('rovidites_jel',))               # `kornyezet` = {'cimszo': set, 'engedett': set} kell
# szabály -> (tábla, mező, a kulcs kötelező tagja vagy None), vagy ilyen hármasok listája
_THAYER_HU = ('adat/forditasok.tsv', 'forditas_hu', 'szotar=Thayer')
HATOKOR = {'nevalak': _THAYER_HU, 'idezojel': _THAYER_HU, 'zarojel_szokoz': _THAYER_HU, 'et_torles': _THAYER_HU,
           'geres_hely': ('adat/bdb_szakaszok.tsv', 'szoveg', None)}
_BDB_KET_NYELV = [('adat/bdb_szakaszok.tsv', 'szoveg', None), ('adat/forditasok.tsv', 'forditas_hu', 'szotar=BDB')]
HATOKOR.update(maqqef_rafe=_BDB_KET_NYELV, seol_atiras=_BDB_KET_NYELV, rovidites_jel=_BDB_KET_NYELV,
               angol_maradek=_BDB_KET_NYELV[1], zart_hely=_BDB_KET_NYELV,
               zart_hely_hu=_BDB_KET_NYELV[1])


def szerkesztesek(szabaly, t, tabla=None, kornyezet=None):
    """[(kezdet, vég, új)] a szabály szerkesztései a szövegen, átfedés nélkül; a változatlan hely kimarad. A `TABLAFUGGO`
    szabálynak a javított tábla neve is kell, a `KORNYEZETFUGGO` szabálynak a `kornyezet` (nélküle nincs szerkesztése)."""
    f = SZABALYOK[szabaly]
    if szabaly in KORNYEZETFUGGO:
        szerk = f(t, kornyezet) if kornyezet else []
    else:
        szerk = f(t, tabla) if szabaly in TABLAFUGGO else f(t)
    return [(s, e, uj) for s, e, uj in szerk if t[s:e] != uj]


def szabaly_szerint(szabaly, t, p, regi, uj, tabla=None, kornyezet=None):
    """Igaz, ha a csere (hely, régi, új) bájtra a szabály egyik szerkesztése ezen a szövegen; `KORNYEZETES` szabálynál akkor
    is, ha a csere egy vagy több teljes szerkesztés a változatlan környezetével (félbevágott szerkesztés nem jó)."""
    veg = p + len(regi)
    if t[p:veg] != regi:
        return False
    szerk = szerkesztesek(szabaly, t, tabla, kornyezet)
    if szabaly not in KORNYEZETES:
        return (p, veg, uj) in szerk
    erinti = [x for x in szerk if x[0] < veg and p < x[1]]
    if not erinti or erinti[0][0] < p or erinti[-1][1] > veg:
        return False
    for s, e, u in reversed(erinti):
        regi = regi[:s - p] + u + regi[e - p:]
    return regi == uj


def hatokorben(szabaly, sor):
    """Igaz, ha a sor a szabály hatókörében áll (`HATOKOR`)."""
    hely = HATOKOR[szabaly]
    return any(sor['tabla'] == tabla and sor['mezo'] == mezo and (tag is None or tag in sor['kulcs'].split('|'))
               for tabla, mezo, tag in (hely if isinstance(hely, list) else [hely]))


def szabaly_neve(tanuk):
    """Az `ALAKI::<szabály>` mező szabályneve; None, ha a mező nem ilyen alakú. A név ismertségét a hívó nézi."""
    return tanuk[len(JEL):] if tanuk.startswith(JEL) else None
