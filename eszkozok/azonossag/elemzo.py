#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saját igehely- és szövegelemző: a mérő nem a mért réteg hivatkozás-elemzőjével igazolja magát.

A könyvnév angolul és magyarul magyar rövidítésre oldódik; a könyv és a vers-folytatás öröklődik. Ismeretlen,
nagybetűs szó után álló szám könyve ismeretlen (None): a mérő ezt kétesnek veszi, soha nem jónak.
"""
import collections
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# `jelolt`: ismeretlen könyvnél (konyv=None) az utolsó ismert könyv, amelyhez a hely tartozhat
Hiv = collections.namedtuple('Hiv', 'konyv fej vers kezd veg eredeti jelolt kiadas', defaults=(None, None))

# angol alakok könyvenként (a STEPBible- és magyar alakokat a Konyv_normalizalo_tabla adja); a számozott könyvek alapalakja
_EGYSZERU = {
    '1Móz': 'Gen Genesis', '2Móz': 'Ex Exo Exod Exodus', '3Móz': 'Lev Leviticus', '4Móz': 'Num Numbers',
    '5Móz': 'Deu Deut Deuteronomy', 'Józs': 'Jos Josh Joshua', 'Bír': 'Jdg Judg Judges Jugd', 'Ruth': 'Rut Ruth Rth',
    'Ezsd': 'Ezr Ezra', 'Neh': 'Neh Nehemiah', 'Eszt': 'Est Esth Esther', 'Jób': 'Job',
    'Zsolt': 'Ps Psa Psalm Psalms Paslm Plalm', 'Péld': 'Pr Pro Prov Proverbs', 'Préd': 'Ec Ecc Eccl Ecclesiastes',
    'Én': 'Ct Cant Canticles Sng Song Songs', 'Ézs': 'Is Isa Isaiah', 'Jer': 'Jer Jeremiah Je',
    'JSir': 'La Lam Lamentations', 'Ez': 'Ez Eze Ezek Ezk Ezekiel', 'Dán': 'Dan Daniel', 'Hós': 'Ho Hos Hosea',
    'Jóel': 'Joe Joel Jol', 'Ámós': 'Am Amo Amos', 'Abd': 'Ob Oba Obad Obadiah', 'Jón': 'Jon Jonah',
    'Mik': 'Mi Mic Micah', 'Náh': 'Na Nah Nam Nahum', 'Hab': 'Hab Habakkuk', 'Sof': 'Zep Zeph Zephaniah Zef Zp',
    'Hag': 'Hag Haggai', 'Zak': 'Zec Zech Zechariah', 'Mal': 'Mal Malachi', 'Mt': 'Mt Mat Matt Matthew',
    'Mk': 'Mk Mar Mark Mrk', 'Luk': 'Lk Luk Luke', 'Ján': 'Jn Jhn Joh John', 'ApCsel': 'Ac Act Acts',
    'Róm': 'Ro Rom Romans', 'Gal': 'Gal Galatians', 'Ef': 'Eph Ephes Ephesians', 'Fil': 'Phi Phil Php Philippians',
    'Kol': 'Col Colossians', 'Tit': 'Tit Titus', 'Filem': 'Phm Phlm Philem Philemon', 'Zsid': 'Heb Hebr Hebrews',
    'Jak': 'Jas Jam James', 'Júd': 'Jud Jude', 'Jel': 'Rev Apoc Revelation',
}
_SZAMOZOTT = {
    'Sám': ('12', 'Sa Sam Samuel'), 'Kir': ('12', 'Ki Kin King Kings Kgs'), 'Krón': ('12', 'Ch Chr Chron Chronicles Che'),
    'Kor': ('12', 'Co Cor Corinthians'), 'Thessz': ('12', 'Th Thes Thess Thessalonians'),
    'Tim': ('12', 'Ti Tim Timothy'), 'Pét': ('12', 'Pe Pet Peter'), 'Ján': ('123', 'Jn Jo Joh John'),
}
# nagybetűs szavak, amelyek után a bare „12:3” az előző könyvé
_NEM_KONYV = {'Compare', 'Cf', 'Cp', 'See', 'So', 'Also', 'And', 'Vgl', 'Lásd', 'Vesd', 'Így', 'Pl', 'Ld', 'Vö', 'Qr', 'Kt', 'Qal', 'In',
              'On', 'Infinitive', 'Genitive', 'Aramaic', 'General', 'Generations'}
# tulajdonnevek (magyarul ragozva is), amelyek nem könyvek: utánuk is az előző könyv folytatódik. Az apokrif és egyéb művek
# (Ecclus, Sir, Macc, Qor, Judith …) szándékosan nincsenek itt: azok megszakítják az öröklést.
_NEV = re.compile(r'(?:God|Israel|Jerusalem|Judah|Egypt|Canaan|Benjamin|Aaron|Yahweh|Bethel|Babylon|Shechem|David|Moab|'
                  r'Manasseh|Levites|Zion|Joseph|Jacob|Philistines|Hebron|Laban|Edom|Gad|Nile|Saul|Chaldeans|Tyre|Samaria|'
                  r'Simeon|Moses|Jeduthun)$|'
                  r'(?:Isten|Izráel|Jeruzsálem|Dávid|Babilon|Sion|Moáb|Benjámin|Kánaán|Egyiptom|Jedutun|Asdód|Ászáf|József|'
                  r'Zebulon|Simeon|Elizeus|Kús|Mózes|Áron|Jákób)')
_ROMAI = {'1': 'I', '2': 'II', '3': 'III'}


def _konyvalakok():
    alakok = {}
    for rov, lista in _EGYSZERU.items():
        for a in [rov] + lista.split():
            alakok[a] = rov
    for nev, (szamok, lista) in _SZAMOZOTT.items():
        for n in szamok:
            rov = n + nev
            for a in [nev] + lista.split():
                for elo in (n, n + ' ', _ROMAI[n] + ' ', 'i' if n == '1' else n):
                    alakok[elo + a] = rov
    ut = os.path.join(REPO, 'konkordancia', 'Konyv_normalizalo_tabla.tsv')
    with open(ut, encoding='utf-8-sig') as f:
        for sor in f.read().split('\n')[1:]:
            m = sor.rstrip('\r').split('\t')
            if len(m) < 2 or not m[1]:
                continue
            rov = m[1]
            tovabbi = [x.strip() for x in m[3].split(',')] if len(m) > 3 else []
            for a in [m[0], rov] + tovabbi:
                if a:
                    alakok[a] = rov
                    if a[0].isdigit() and ' ' not in a:
                        alakok[a[0] + ' ' + a[1:]] = rov
    alakok['ψ'] = 'Zsolt'
    return alakok


ALAKOK = _konyvalakok()
_KONYV_RX = '|'.join(re.escape(a) for a in sorted(ALAKOK, key=len, reverse=True))
_BETU = r'A-Za-zÀ-ɏ'
_TOKEN = re.compile(
    r'(?P<kar>\(\s*héber számozás:\s*(?P<hc>\d{1,3}):(?P<hv>\d{1,3})\s*\))'
    r'|(?:(?<![%(b)s])|(?<!\d)(?=[1-5]))(?P<konyv>%(k)s)(?![%(b)s])\.?(?=\s*\d)'
    r'|(?<![%(b)s0-9])(?P<ismeretlen>\^?[A-ZÀ-ÖØ-Þ][%(b)s\'`]*)\.?\s*(?=\d{1,3}:\d)'
    r'|(?<!\d)(?<!\d:)(?P<c>\d{1,3}):(?P<v>\d{1,3})(?!\d|:\d)'
    % {'b': _BETU, 'k': _KONYV_RX})
# betűs vers utótagja („24:3b”, „53f”, „3kk.”); a „11t.” (darabszám) nem ilyen
_UTOTAG = re.compile(r'(?:ff|kk|[a-fk])(?![%s])\.?' % _BETU)
_TARTOMANY = re.compile(r'\s*[-–]\s*(\d{1,3})(?![\d:])')
_FOLYT = re.compile(r'\s*,\s*(\d{1,3})(?![\d:])')
_ES = re.compile(r'\s*(?:és|and|&)\s*(\d{1,3})(?![\d:])')
_NAGY_SZO = re.compile(r'\s*[A-ZÀ-ÖØ-Þ][%s]+' % _BETU)
_VESSZOS = re.compile(r'\s*(\d{1,3}),(\d{1,3})(?![\d:,])')
_KONYV_ELOTAG = re.compile(r'\s*(?:,|és|and|&)\s*(?:%s)(?![%s])' % (_KONYV_RX, _BETU))
_LATIN = re.compile('[%s]' % _BETU)
_IRANYJEL = re.compile('[‎‏‪-‮⁦-⁩­]')


# a szófaj és a nem utáni „^” („masculine^Zech 13:1”, „főnév_79 ^2Móz 4:8”) bibliai hely; a szerző- és szövegtanú-jel
# utáni („De^Job 34:36”, „ᵑ7^Jer 3:4”) nem az
_NEMI_TANU = re.compile(r'(?:^|[\s(;,])[a-záéíóöőúüű]+\.?(?:_\d+)?\s*\^$|_\d+\s*\^$')


def _sigla(s, i):
    """Az `i`-n kezdődő könyvnév előtt szerző- vagy szövegtanú-jel „^”-ja áll-e."""
    return i > 0 and s[i - 1] == '^' and not _NEMI_TANU.search(s[max(0, i - 40):i])


def normalizal(szoveg):
    """NFC, irányjelek nélkül, egyszeres szóközökkel."""
    s = unicodedata.normalize('NFC', szoveg or '')
    return re.sub(r'\s+', ' ', _IRANYJEL.sub('', s)).strip()


# Más bibliakiadás eltérő versszáma: „1Chr 12:37 (van d. H. v.12:36)”, „(Baer; v.12:5 van d. H)”, „(Gi; van d. H. Baer
# 32:15)”, „(van d. H. Baer; 24:10 Gi)”. van d. H. = van der Hooght, Gi/Ginsb = Ginsburg.
_VDH = r'\b[Vv](?:an|\.) ?d\. ?H\b'
_KIADAS_NEVEK = ('Baer', 'Bear', 'Gi', 'Ginsb', 'Ginsburg')
_KIADAS_NEV = r'(?:%s|\b(?:%s)\b)' % (_VDH, '|'.join(_KIADAS_NEVEK))
_KIADAS = re.compile(_KIADAS_NEV + r'\.?')
_KIADAS_KOZ = re.compile(r'[\s.,]*(?:%s[\s.,]*)*(?:v\.)?\s*$' % _KIADAS_NEV)       # a jelölés és az első szám közt
_KIADAS_TOVABB = re.compile(r'[\s.,;]*(?:v\.)?\s*$')                               # a csoport további számai közt
_NINCS_SZAM = r'(?![\s.,]*(?:%s[\s.,]*)*(?:v\.)?\s*(?:(?:%s)\.?\s*)?\d+:\d)' % (_KIADAS_NEV, _KONYV_RX)
_KIADAS_UTANA = re.compile(r'[.,]?\s*(?:v\.\s*)?%s%s' % (_KIADAS_NEV, _NINCS_SZAM))
_VDH_UTANA = re.compile(r',?\s*%s%s' % (_VDH, _NINCS_SZAM))
_KIADAS_VEGE = re.compile(r'\b[Vv](?:an|\.) ?d\. ?H$')


def _kiadas_jelol(s, hivek):
    """A más kiadás számai a `kiadas` mezővel: a fő hivatkozás (könyv, héber fej, vers, kiírt fej, vers), amelynek a
    másik számát adják; `()`: nem párosítható. A többi helyen None."""
    ki, fo, csoport, biztos = list(hivek), [], [], [True]
    jelek = [m.end() for m in _KIADAS.finditer(s)]

    def zar():
        parok = fo[-len(csoport):] if len(fo) >= len(csoport) else [None] * len(csoport)
        for i, f in zip(csoport, parok):
            h = ki[i]
            jo = f is not None and f.konyv is not None and f.konyv == h.konyv and abs(f.fej - h.fej) <= 1
            heber = sorted(f.eredeti)[0] if jo and f.eredeti else (f.fej, f.vers) if jo else None
            if jo or biztos[0]:
                ki[i] = h._replace(kiadas=(f.konyv,) + heber + (f.fej, f.vers) if jo else ())
            else:                       # „vö. Baer 1Móz 12:8”: párosítatlan szám Baer vagy Ginsburg neve után utalás
                fo.append(h)
        csoport.clear()
    if not jelek:
        return ki
    for i, h in enumerate(hivek):
        nev = re.search(r'(?:%s)\.?\s*$' % _KONYV_RX, s[max(0, h.kezd - 25):h.kezd])
        eleje = h.kezd - (len(nev.group(0)) if nev else 0)
        elozo = [ki[csoport[-1]].veg] if csoport else [e for e in jelek if e <= eleje][-1:]
        if elozo and elozo[0] <= eleje and (_KIADAS_TOVABB if csoport else _KIADAS_KOZ).fullmatch(s[elozo[0]:eleje]):
            if not csoport:             # csak a van d. H. jelölés biztos pár nélkül is
                biztos[0] = bool(re.search(_VDH + r'[^()\d]*$', s[max(0, eleje - 40):eleje]))
            csoport.append(i)
            continue
        zar()
        biztos[0] = True
        # a szám után álló jelölés: a zárójelben a fő hivatkozással azonos fejezet száma, a zárójel korábbi számaival
        # együtt; zárójelen kívül csak a van d. H., közeli számmal (a „17:14 van d. H; …” szövegváltozat, nem szám)
        nyit = s.rfind('(', 0, h.kezd)
        if nyit >= 0 and ')' not in s[nyit:h.kezd] and _KIADAS_UTANA.match(s, h.veg):
            elozok = [n for n in range(i) if hivek[n].kezd > nyit and ki[n].kiadas is None]
            kinn = [x for x in fo if x.kezd < nyit]
            f = kinn[-1] if kinn else None
            if f and f.konyv == h.konyv and f.fej == h.fej and (f.eredeti or f.vers != h.vers):
                fo[:] = kinn
                csoport.extend([n for n in elozok if hivek[n].konyv == h.konyv and hivek[n].fej == h.fej] + [i])
                zar()
                continue
        f = fo[-1] if fo else None
        if (f and _VDH_UTANA.match(s, h.veg) and f.konyv == h.konyv and f.fej == h.fej
                and 0 < abs(f.vers - h.vers) <= 3):
            csoport.append(i)
            zar()
            continue
        fo.append(h)
    zar()
    return ki


def hivatkozasok(szoveg, kezdo=None):
    """[Hiv] a szöveg (normalizált alakjának) minden igehelyére, a könyv és a vers-folytatás öröklésével. Amit az
    elemző nem tud biztosan besorolni, az ismeretlen könyvű (`konyv=None`, `jelolt`: a lehetséges könyv). `kezdo`: a
    szöveg elején érvényes könyv."""
    s = normalizal(szoveg)
    ki, konyv, jelolt = [], kezdo, kezdo
    poz, konyv_veg = 0, None
    while True:
        m = _TOKEN.search(s, poz)
        if not m:
            return _kiadas_jelol(s, ki)
        poz = m.end()
        if m.group('kar'):
            if ki:
                ki[-1].eredeti.add((int(m.group('hc')), int(m.group('hv'))))
        elif m.group('konyv'):
            konyv = None if _sigla(s, m.start()) else ALAKOK[m.group('konyv')]
            jelolt = konyv or jelolt
            konyv_veg = m.end()
            v = _VESSZOS.match(s, m.end())
            if v:           # „1Móz 24,11”
                ki.append(Hiv(None, int(v.group(1)), int(v.group(2)), v.start(1), v.end(2), set(), jelolt))
        elif m.group('ismeretlen'):
            nev = m.group('ismeretlen')
            kiadasjel = nev in _KIADAS_NEVEK or (
                nev == 'H' and _KIADAS_VEGE.search(s[max(0, m.start() - 12):m.start() + 1]))
            if nev not in _NEM_KONYV and not _NEV.match(nev) and not kiadasjel:
                konyv = None
        else:
            i = m.start()
            fej, vers = int(m.group('c')), int(m.group('v'))
            # latin betűhöz tapadt szám nem biztos hely, kivéve közvetlenül a könyvnév után
            tapadt = bool(i and _LATIN.match(s[i - 1])) and not (
                konyv_veg is not None and konyv_veg <= i and not s[konyv_veg:i].strip(' .'))
            k = None if tapadt else konyv
            ki.append(Hiv(k, fej, vers, i, m.end(), set(), jelolt))
            poz = _folytatas(s, m.end(), ki, k, fej, vers, jelolt)


def _folytatas(s, poz, ki, konyv, fej, vers, jelolt):
    """A verset követő utótag, tartomány, vesszős és „és”-es folytatás; a kétes elemek ismeretlen könyvűek."""
    while True:
        u = _UTOTAG.match(s, poz)
        if u:
            poz = u.end()
        t = _TARTOMANY.match(s, poz)
        if t:
            veg = int(t.group(1))
            if 0 < veg - vers <= 200:
                ki.extend(Hiv(None, fej, n, t.start(1), t.end(1), set(), jelolt) for n in range(vers + 1, veg + 1))
            poz = t.end()
            u = _UTOTAG.match(s, poz)
            if u:
                poz = u.end()
        if _KONYV_ELOTAG.match(s, poz):
            return poz
        f = _FOLYT.match(s, poz)
        es = None if f else _ES.match(s, poz)
        m = f or es
        if not m:
            return poz
        veg = m.end()
        u = _UTOTAG.match(s, veg)
        if u:
            veg = u.end()
        elif _LATIN.match(s[veg:veg + 1]):
            return poz          # „11t.”: darabszám, nem vers
        vers = int(m.group(1))
        ketes = bool(es) or bool(_NAGY_SZO.match(s, veg))
        ki.append(Hiv(None if ketes else konyv, fej, vers, m.start(1), m.end(1), set(), jelolt))
        poz = m.end()


_EGY_HIV = re.compile(r'^\s*(?P<k>%s)\.?\s*(?P<c>\d{1,3}):(?P<v>\d{1,3})\s*(?:\(\s*Károli\s+(?P<kc>\d{1,3}):(?P<kv>\d{1,3})\s*\))?\s*$'
                      % _KONYV_RX)


def cel_hivatkozas(alak):
    """A „Könyv f:v (Károli f:v)” alakból {(könyv, fejezet, vers)}; None, ha nem hivatkozás."""
    m = _EGY_HIV.match(normalizal(alak))
    if not m:
        return None
    k = ALAKOK[m.group('k')]
    ki = [(k, int(m.group('c')), int(m.group('v')))]
    if m.group('kc'):
        ki.append((k, int(m.group('kc')), int(m.group('kv'))))
    return ki


def azonositok(h):
    """A hely azonossága: a „(héber számozás: …)” jelölésű helyé a héber szám, a többié a kiírt."""
    return h.eredeti or {(h.fej, h.vers)}


def szamol(hivek, celok, kizart=(), helyes=False):
    """(hányszor áll a célok valamelyike, hány ismeretlen könyvű hely lehet a cél: a szám egyezik, és az
    utolsó ismert könyv is, vagy nincs ilyen). Héber számozás jelölésnél a `ma` csak a héber számmal egyezhet; a
    `helyes` (`helyes=True`) mindkét számmal, ha a héber szám nem a `kizart` (a `ma`)."""
    celok, kizart = set(celok), set(kizart)
    db = ketes = 0
    for h in hivek:
        alakok = azonositok(h)
        sajat = {(h.konyv, f, v) for f, v in alakok}
        if sajat & kizart:
            continue
        if helyes:
            sajat = sajat | {(h.konyv, h.fej, h.vers)}
        if sajat & celok:
            db += 1
        elif h.konyv is None and any((h.jelolt in (None, k)) and (f, v) in alakok for k, f, v in celok):
            ketes += 1
    return db, ketes


def _szohatar(c):
    return not (c and (unicodedata.category(c)[0] in 'LM' or c.isdigit()))


def szo_helyek(szoveg, alak):
    """Az alak egész szavas előfordulásainak (kezd, veg) listája; a záró „…” előtag-egyezést jelent."""
    s = normalizal(szoveg)
    elotag = alak.rstrip().endswith(('…', '...'))
    a = normalizal(alak.rstrip().rstrip('….') if elotag else alak)
    ki, p = [], 0
    if not a:
        return ki
    while True:
        i = s.find(a, p)
        if i < 0:
            return ki
        j = i + len(a)
        if (i == 0 or _szohatar(s[i - 1])) and (elotag or j == len(s) or _szohatar(s[j])):
            ki.append((i, j))
        p = i + 1


def alap_alak(helyes):
    """A `helyes` záró zárójeles magyarázata nélkül."""
    return re.sub(r'\s+\([^()]*\)\s*$', '', helyes.strip())


_SECE_MEZO = re.compile(r"\b(?:Hebrew|Greek):\s*(.*?)(?=\s+(?:Derivation|Strong's|KJV|See|LN|GK|Greek|Hebrew):|$)")


def sece_elemek(szoveg, strong):
    """A SECE-szócikk másik nyelvi megfelelőinek listája (görög szó: `Hebrew:`, héber szó: `Greek:`); None, ha nincs."""
    nev = 'Hebrew:' if strong.startswith('G') else 'Greek:'
    s = normalizal(szoveg)
    i = s.find(nev)
    if i < 0:
        return None
    m = _SECE_MEZO.match(s, i)
    return [x.strip() for x in m.group(1).split(',') if x.strip()] if m else None
