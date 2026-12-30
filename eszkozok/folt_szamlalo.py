#!/usr/bin/env python3
"""folt_szamlalo.py -- a D19 javítósorainak okszámlálói (F294, E49; F241 D19 gazda 9).

Egy ok egy mérés a TELJES adaton, nem csak a három próbalapon: a BDB magyar szakaszszövegén (`adat/bdb_szakasz_hu.tsv`),
a Thayer magyar szakaszszövegén (`adat/forditasok.tsv`, Thayer, `sz<n>`), a SECE görög kötetén × a Macula héber kötetein,
ill. minden motívum Károli-szaván (`adat/elofordulasok.tsv`). A szótári szövegen a B78 javítótábla
(`adat/szotar_hu_javitas.tsv`) cseréivel mér, ugyanúgy, ahogy a lapgenerátor (`lapgen.bemenet.szotar_javitas`): a
javítósorral javított, de a forrásban álló hibát a javítás utáni kimeneten méri (SEMA 2.88 `utana`).

A kód ebből a repóból fut, az adatot a `--gyoker` adja: az `elotte` érték a main fáján (a D19 előtt), az `utana` a
fej-állapoton mérve. Az utolsó kiírt egész szám a mért érték (a `folt_kapu.py --futtat` ezt olvassa).

Kivételek (`adat/hibaok_kivetel.tsv`, SEMA 2.93): az a találat, amelynek azonosítója egy kivételsor kulcsa, nem számít a fő értékbe,
de a kiírásban külön sor jelzi (`kivétel (adat/hibaok_kivetel.tsv): <n>`; az elavult kivétel, amelyhez nincs találat:
`elavult kivétel: <n>`), mindkettő a záró szám előtt. A kivétel nem nulla: az ok `allapot`-a nem `kesz`, amíg van kivétel.

Használat:
    python eszkozok/folt_szamlalo.py --ok BDB-KONYVFELOLDAS [--gyoker DIR] [--peldak N]
    python eszkozok/folt_szamlalo.py --lista

Mit nem mér: a minta az ok jellegzetes alakját keresi; a számláló nem bizonyítja, hogy a forma minden előfordulása
hiba (pl. a THAYER-NEVALAK-ANGOL egy angol névalakot számol, a THAYER-IDEZOJEL-ANGOL az egyszeres idézőjelet).
TSV: split('\\t').
"""
import argparse
import collections
import importlib.util
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# A maqaf (U+05BE) szóhatár: a két összekötött szó két token, nem egy (B-jegyzet A1: a `massalhangzo` a maqafot törölné,
# és az egybeolvadt alak a Maculában nincs).
HEBER_RX = re.compile('[\u05d0-\u05ea][\u0591-\u05bd\u05bf-\u05c7\u05d0-\u05ea]*')
NIQQUD_RX = re.compile(r'[֑-ׇ]')


def tsv(ut):
    with open(ut, encoding='utf-8') as f:
        return [s.rstrip('\n').split('\t') for s in f if s.strip() and not s.startswith('#')]


def nfc(s):
    return unicodedata.normalize('NFC', s)


def massalhangzo(s):
    return NIQQUD_RX.sub('', nfc(s))


# --- a szótári magyar szöveg a B78 cseréivel ------------------------------------------------------------------------

def b78(gy):
    jav = collections.defaultdict(list)
    sorok = tsv(os.path.join(gy, 'adat', 'szotar_hu_javitas.tsv'))
    fej = sorok[0]
    for s in sorok[1:]:
        r = dict(zip(fej, s))
        jav[(r['szotar'], r['strong'], r['kulcs'])].append((r['hibas_alak'], r['javitott_alak']))
    return jav


def javit(jav, kulcs, szoveg):
    for hibas, javitott in jav.get(kulcs, ()):
        if szoveg.count(hibas) == 1:
            szoveg = szoveg.replace(hibas, javitott)
    return szoveg


def bdb_hu(gy):
    """{(strong, sorszám): magyar szöveg a B78 cseréivel}."""
    jav = b78(gy)
    sorok = tsv(os.path.join(gy, 'adat', 'bdb_szakasz_hu.tsv'))
    fej = sorok[0]
    i_st, i_sz, i_hu = fej.index('strong'), fej.index('sorszam'), fej.index('szoveg_hu')
    return {(s[i_st], s[i_sz]): javit(jav, ('BDB', s[i_st], s[i_sz]), s[i_hu]) for s in sorok[1:] if len(s) > i_hu}


def thayer_hu(gy):
    """{(strong, 'sz<n>'): a `forditasok.tsv` Thayer `sz<n>` sorainak magyar szövege}. A Thayer javításai a forrásszövegbe
    olvadtak (F241-KI23.4); a javítótáblában maradt Thayer-sort a lap sem alkalmazza."""
    sorok = tsv(os.path.join(gy, 'adat', 'forditasok.tsv'))
    fej = sorok[0]
    ki = {}
    for s in sorok[1:]:
        r = dict(zip(fej, s))
        if r.get('szotar') != 'Thayer' or not re.match(r'^sz\d+$', r.get('jelentes_szam', '')):
            continue
        st = r['strong'] if re.match(r'^G\d{4}$', r['strong']) else 'G%04d' % int(r['strong'][1:])
        hu = r.get('forditas_hu') or ''
        ki[(st, r['jelentes_szam'])] = hu
    return ki


def thayer_angol(gy):
    sorok = tsv(os.path.join(gy, 'adat', 'thayer_szakaszok.tsv'))
    fej = sorok[0]
    ki = {}
    for s in sorok[1:]:
        r = dict(zip(fej, s))
        ki[(r['strong'], 'sz' + r['sorszam'])] = ('%s %s' % (r.get('jel') or '', r.get('szoveg') or '')).strip()
    return ki


# --- az okok ---------------------------------------------------------------------------------------------------------

def _f46():
    spec = importlib.util.spec_from_file_location('f46_hu_javit', os.path.join(ITT, 'eszkozok', 'bdb_jelolt', 'f46_hu_javit.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def konyvfeloldas_kihagy(r):
    """Igaz, ha a napló sora nem számít a BDB-KONYVFELOLDAS okba: `csere` vagy elvetett döntés (a javaslat a forrásba
    került / nem hiba), VAGY a „listaszám-tapadás” bizonyított álpozitív osztálya (D-jegyzet 2. pont: 8 sor, pl.
    „32Chr 35:9” = 3. jelentés + 2Chr 35:9; a hibatípus `osszeolvadt_alak`, az `ok` „jelentesszam tapadt a szamozott
    konyvhoz”: a forrás egy listaszámot tapasztott a könyvnévhez, a hely helyes, a Strong a versben áll). Csak ez az
    osztály; a H5553 / H6040 egyedi esetei és minden más létező hely továbbra is számít."""
    d = r.get('dt_f46', '')
    if d.startswith('csere') or 'elvetve' in d:
        return True
    return r.get('hibatipus', '') == 'osszeolvadt_alak' and r.get('ok', '').startswith('jelentesszam tapadt')


_KONYV_ADAT = {}


def _konyvfeloldas_adat(gy):
    """(bdb_konyv_javit modul, Bizonyitek, {Strong-szám: alias-Strongok}) a mért fából; egyszer tölt."""
    if gy not in _KONYV_ADAT:
        ut = os.path.join(gy, 'eszkozok', 'bdb_konyv_javit.py')
        spec = importlib.util.spec_from_file_location('bdb_konyv_javit_gy', ut)
        m = importlib.util.module_from_spec(spec)
        sys.modules['bdb_konyv_javit_gy'] = m
        spec.loader.exec_module(m)
        alias = collections.defaultdict(set)
        for s in tsv(os.path.join(gy, 'konkordancia', 'BDB_strong_alias.tsv'))[1:]:
            if len(s) > 1:
                a, b = m.strong_szam(s[0]), m.strong_szam(s[1])
                if a is not None and b is not None:
                    alias[a].add(b)
                    alias[b].add(a)
        _KONYV_ADAT[gy] = (m, m.Bizonyitek(), alias)
    return _KONYV_ADAT[gy]


def vers_egyjegyu_valtozatai(v):
    """A versszám egyjegyű változatai (egy számjegy törlése, beszúrása vagy cseréje), az eredeti és a vezető nullás
    alak nélkül: 17 → 7, 1, 117, 177, 27, 16 stb."""
    s = str(v)
    ki = set()
    for i in range(len(s)):
        ki.add(s[:i] + s[i + 1:])
        for d in '0123456789':
            ki.add(s[:i] + d + s[i + 1:])
    for i in range(len(s) + 1):
        for d in '0123456789':
            ki.add(s[:i] + d + s[i:])
    ki.discard(s)
    return sorted(int(x) for x in ki if x and x[0] != '0' and int(x) > 0)


def konyvfeloldas_szukit(fo, strong_szam, biz, alias):
    """Igaz, ha a napló sora NEM számít a BDB-KONYVFELOLDAS okba (D20-KONYVFELOLDAS (2), F241-D20): a forráshely létezik (Macula MT
    ∪ TAHOT), ÉS sem a vers egyjegyű változata (törlés, beszúrás, csere) ugyanabban a könyvben és fejezetben, sem más
    könyv azonos fejezet:verse nem hordozza a szócikk Strongját (a `BDB_strong_alias.tsv` Strongjaival együtt): nincs
    hely, amelyre a hivatkozás javítható volna, tehát a forrás szövege (szövegkritikai, kapcsolódó-szó, kt/qr, alias-
    eltérés idézete) a vers tartalmához nem hiba. Nem létező hely (vagy az új szövetségi könyv, amelyet a `letezik` nem mér)
    és minden olyan sor, amelynek van jelölt helye, tovább számít."""
    k, c, v = fo
    if not biz.letezik(k, c, v):
        return False
    st = {strong_szam} | alias.get(strong_szam, set())

    def hordoz(kk, cc, vv):
        return bool(st & (biz.mac_strong.get((kk, cc, vv), set()) | biz.tahot.get((kk, cc, vv), set())))

    if any(hordoz(k, c, w) for w in vers_egyjegyu_valtozatai(v)):
        return False
    konyvek = set(biz.mac_versek) | set(biz.tahot_versek)
    return not any(hordoz(kk, c, v) for kk in konyvek if kk != k)


# Név szerint nyitott tétel (nem hiba és nem nulla; DT1166): a hely nem eldönthető, ezért nincs javítás, de a számláló sem
# viseli. Kulcs: ahogy a számláló a találatot írja („<Strong> <forrás-alak>”). A kulcs elavul, ha a hivatkozás kikerül a
# magyar szövegből: akkor a nyitott sorban sem szerepel.
# A H5462 (Préd 12:14) két tanúval 12:4-re javítva, ezért a lista üres (DT-F241kibdcd, a DT1202 (2) pontja helyett).
KONYVFELOLDAS_NYITOTT = {}


def konyvfeloldas_jeloltek(gy):
    """Az `ok_bdb_konyvfeloldas` összes jelöltje (a hiba és a név szerint nyitott együtt), a napló sorrendjében."""
    f46 = _f46()
    hu = collections.defaultdict(list)
    for (st, _sz), szoveg in bdb_hu(gy).items():
        hu[st].append(szoveg)
    naplo = tsv(os.path.join(gy, 'naplok', 'BDB_KONYVFELOLDAS_csere.tsv'))
    fej = naplo[0]
    ki = []
    for s in naplo[1:]:
        r = dict(zip(fej, s))
        if konyvfeloldas_kihagy(r):
            continue
        fo = f46.hu_hiv(r.get('forras_alak', ''))
        if not fo:
            continue
        rx = re.compile(r'(?<![\w:])' + re.escape('%s %d:%d' % fo) + r'(?![\d])')
        if any(rx.search(x) for x in hu.get(r['strong'], ())):
            m, biz, alias = _konyvfeloldas_adat(gy)
            if konyvfeloldas_szukit(fo, m.strong_szam(r['strong']), biz, alias):
                continue
            ki.append('%s %s' % (r['strong'], r['forras_alak']))
    return ki


def ok_bdb_konyvfeloldas(gy):
    """Az F46 könyvfeloldási naplójának nem `csere` sorai (a javaslat a forrásba nem került át), amelyek hibás
    hivatkozása a Strong magyar BDB-szövegében a javítás után is áll; a listaszám-tapadás osztály nélkül
    (`konyvfeloldas_kihagy`), a jelölt hely nélküli, létező forráshelyek nélkül (`konyvfeloldas_szukit`) és a név szerint
    nyitott tétel nélkül (`KONYVFELOLDAS_NYITOTT`, DT1166; `nyitott_bdb_konyvfeloldas`)."""
    return [j for j in konyvfeloldas_jeloltek(gy) if j not in KONYVFELOLDAS_NYITOTT]


def nyitott_bdb_konyvfeloldas(gy):
    """A név szerint nyitott tételek (nem hiba és nem nulla, külön sor), ha a hibás hivatkozás még áll a magyar szövegben."""
    return [j for j in konyvfeloldas_jeloltek(gy) if j in KONYVFELOLDAS_NYITOTT]


def _heber_tokenek(s):
    return [nfc(t) for t in HEBER_RX.findall(s)]


def _macula_heber(gy):
    """(szóalakok és lemmák mássalhangzós halmaza, szomszédos szópárok halmaza) a Macula héber köteteiből; a szóalak a
    morfémák összevonása (az `xml_id` utolsó jegye a morféma sorszáma: „וּ”+„לְ”+„שֵׁת” → „ולשת”)."""
    alakok, parok = set(), set()
    kd = os.path.join(gy, 'konkordancia')
    for fn in sorted(os.listdir(kd)):
        if not fn.startswith('Macula_heber_'):
            continue
        sorok = tsv(os.path.join(kd, fn))
        fej = sorok[0]
        i_id, i_sz, i_l = fej.index('xml_id'), fej.index('szo'), fej.index('lemma')
        szavak, utolso = [], None
        for s in sorok[1:]:
            if len(s) <= i_l:
                continue
            alakok.add(massalhangzo(s[i_l]))
            alakok.add(massalhangzo(s[i_sz]))
            if s[i_id][:-1] == utolso:
                szavak[-1] += massalhangzo(s[i_sz])
            else:
                szavak.append(massalhangzo(s[i_sz]))
                utolso = s[i_id][:-1]
        szavak = [w.replace('\u05be', '') for w in szavak]
        alakok.update(szavak)
        parok.update(zip(szavak, szavak[1:]))
    return alakok, parok


ELOTAGOK = '\u05d5\u05d4\u05d1\u05db\u05dc\u05de\u05e9'   # ו ה ב כ ל מ ש


def heber_ismeretlen(t, alakok):
    """Igaz, ha a mássalhangzós héber token (hosszabb 2 betűnél) sem önmagában, sem egy előtag (ו ה ב כ ל מ ש) lehúzása
    után nem áll a Macula alakjai között. A többszörös előtag lehúzását nem vezettük be: a mai adaton egyetlen bizonyított
    álpozitívot sem zárna ki, a tágabb lánc viszont valódi gyanút rejtene el (B-jegyzet A3; „שכינה” ← ש+כ+ינה)."""
    if len(t) <= 2 or t in alakok:
        return False
    return not (t[0] in ELOTAGOK and t[1:] in alakok)


def heber_futamok(hu):
    """A szöveg héber futamai: a szóközzel (kizárólag szóközzel) elválasztott héber egységek sorozatai, futamonként egy
    egységlista; az egység a maqaffal (U+05BE) összekötött szavak sora, mássalhangzós alakban, ` `-ra nem bontva:
    `(token, ...)`. Az 1 egységből álló futam is szerepel (a `heber_forditott_parok` ezen halad végig)."""
    egysegek = []
    for m in HEBER_RX.finditer(hu):
        t = massalhangzo(nfc(m.group(0)))
        if egysegek and hu[egysegek[-1][2]:m.start()] == '\u05be':
            egysegek[-1][0].append(t)
            egysegek[-1][2] = m.end()
        else:
            egysegek.append([[t], m.start(), m.end()])
    futamok = []
    elozo_vege = None
    for toks, kezd, vege in egysegek:
        if futamok and elozo_vege != kezd and hu[elozo_vege:kezd].strip(' \u00a0\t') == '':
            futamok[-1].append((tuple(toks), kezd, vege))
        else:
            futamok.append([(tuple(toks), kezd, vege)])
        elozo_vege = vege
    return futamok


def futam_alak(futam):
    """Egy futam (`heber_futamok` eleme) szóközzel elválasztott mássalhangzós alakja; az egységen belüli maqaf marad."""
    return ' '.join('\u05be'.join(toks) for toks, _k, _v in futam)


def heber_nyers_sorrendu_futamok(hu, nyers):
    """A magyar szöveg ≥2 egységes héber futamai, amelyek betűre egyeznek a nyers angol szakasz egy futamával: a nyers
    forrás vizuális (fordított) sorrendje a magyarban megmaradt (a javítás nem fordította meg). A palindrom
    futam (az egységek sorrendje megfordítva is ugyanaz: `יום יום`) kimarad, mert a sorrend belőle nem dönthető el.
    Kimenet: a futam alakja (`futam_alak`), előfordulásonként."""
    nyers_alakok = {futam_alak(f) for f in heber_futamok(nyers) if len(f) >= 2}
    ki = []
    for f in heber_futamok(hu):
        if len(f) < 2:
            continue
        egysegek = [toks for toks, _k, _v in f]
        if egysegek == egysegek[::-1]:
            continue
        if futam_alak(f) in nyers_alakok:
            ki.append(futam_alak(f))
    return ki


def heber_forditott_parok(hu, parok, kizart=frozenset()):
    """A magyar szövegben szóközzel szomszédos két héber egység, amelynek fordított sorrendjét a Macula ismeri, az állót nem.
    Egység: a maqaffal (U+05BE) összekötött szavak sora (`אֶת־נֶפֶשׁ`); a fordított futamban az egység belső sorrendje
    megmarad, ezért a próba a két egység határán: fordított = (B utolsó, A első) a Maculában, álló = (A utolsó, B első)
    nem (független ellenőrzés, 2026-12-12: e nélkül 8 valódi maqafos futam tűnt el, pl. G1909 sz8 `עַל־פִּי יָקוּם`).
    B-jegyzet P1: a felsorolás, vessző vagy közbeékelt szó nem szomszédság (a sorrend szabad), ezért a két egység közti
    szakasz kizárólag szóköz lehet. Kimenet: (A utolsó, B első) párok. `kizart`: futamalakok (`futam_alak`), amelyeknek a
    párjait nem vizsgálja (a nyers sorrendű futamot a `futam` részmérés számolja, T1)."""
    ki = []
    for f in heber_futamok(hu):
        if len(f) < 2 or futam_alak(f) in kizart:
            continue
        for (a, _s1, _e1), (b, _s2, _e2) in zip(f, f[1:]):
            if (b[-1], a[0]) in parok and (a[-1], b[0]) not in parok:
                ki.append((a[-1], b[0]))
    return ki


OCR_ITELET_FEJLEC = ['kulcs', 'itelet', 'osztaly', 'indoklas', 'dontes_ref', 'proveniencia']
OCR_ITELETEK = ('nem_hiba', 'nem_eldontheto')
OCR_OSZTALYOK = ('aramai_targumi', 'rabbinikus', 'binjan_idezo', 'plene_defektiv', 'nem_hasznalt_gyok', 'tulajdonnev',
                  'macula_lemma_mas_alak', 'lxx_igei_megfelelo', 'normalizalt_sorrend', 'maqaf_kotoalak', 'nincs')


def thayer_ocr_itelet(gy):
    """Az ítélettábla (`adat/thayer_ocr_itelet.tsv`, SEMA 2.100): {kulcs `strong|sz|alak`: (ítélet, osztály)}. Szigorú: hibás
    fejléc, mezőszám, kulcs, ítélet, osztály (a `nincs` osztály csak a `nem_eldontheto` soré), üres indoklás/döntés-hivatkozás,
    hibás proveniencia és ismétlődő kulcs ValueError. A tábla előtti fán {}."""
    ut = os.path.join(gy, 'adat', 'thayer_ocr_itelet.tsv')
    if not os.path.isfile(ut):
        return {}
    sorok = tsv(ut)
    if not sorok or sorok[0] != OCR_ITELET_FEJLEC:
        raise ValueError('thayer_ocr_itelet.tsv: a fejléc nem %s' % '\t'.join(OCR_ITELET_FEJLEC))
    ki = {}
    for i, s in enumerate(sorok[1:], 2):
        if len(s) != len(OCR_ITELET_FEJLEC):
            raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: %d mező (kell %d)' % (i, len(s), len(OCR_ITELET_FEJLEC)))
        kulcs, itelet, osztaly, indok, dref, prov = s
        if not re.match(r'^G\d{4}\|sz\d+\|\S(.*\S)?$', kulcs):
            raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: hibás kulcs %r' % (i, kulcs))
        if itelet not in OCR_ITELETEK:
            raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: hibás ítélet %r' % (i, itelet))
        if osztaly not in OCR_OSZTALYOK or (itelet == 'nem_hiba' and osztaly == 'nincs'):
            raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: hibás osztály %r (ítélet: %s)' % (i, osztaly, itelet))
        if not indok.strip() or not dref.strip():
            raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: üres indoklás vagy döntés-hivatkozás' % i)
        if prov != 'manual' and not prov.startswith('scope='):
            raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: hibás proveniencia' % i)
        if kulcs in ki:
            raise ValueError('thayer_ocr_itelet.tsv, %d. adatsor: ismétlődő kulcs %s' % (i, kulcs))
        ki[kulcs] = (itelet, osztaly)
    return ki


def angol_betujavitott(jav, kulcs, angol):
    """A nyers angol szakasz a B78 egyetlen héber tokenes (betű-OCR) cseréivel: a futam-összevetés így akkor is a nyers
    sorrendet látja, ha a magyar szöveg egyik szavát a B78 már kijavította (G0918: `טָלְמַי בַּר` → `תַּלְמַי בַּר`). A
    többszavas (sorrendfordító) cserék nem kerülnek át: azok a futam sorrendjét változtatnák."""
    for hibas, javitott in jav.get(('Thayer',) + tuple(kulcs), ()):
        if re.fullmatch(HEBER_RX.pattern, hibas) and angol.count(hibas) == 1:
            angol = angol.replace(hibas, javitott)
    return angol


# T4: szó végi maqaf, amelyet nem követ héber betű (a futam sorrendjének megfordítása a maqafot a szó végén hagyta: `עַל דְּבַר־`
# a `עַל־דְּבַר` helyett); a szerkezetileg 0-t adó `futam`/`fordított` mérés mellett külön ellenőrzés
VEGI_MAQAF_RX = re.compile('[\u05d0-\u05ea][\u0591-\u05bd\u05bf-\u05c7\u05d0-\u05ea]*\u05be(?![\u05d0-\u05ea])')


def thayer_ocr_nyers_talalatok(gy):
    """A THAYER-FORRAS-OCR nyers találatai az ítélettábla nélkül, `szakasz: típus alak` sorokban. Részmérések: ismeretlen
    héber szóalak (Macula-ban nincs), nyers sorrendű futam (`futam`, T1), fordított pár (a nem nyers sorrendű futamokon),
    német „fi” a „fl” helyett, szó végi maqaf (`maqaf-vég`, `VEGI_MAQAF_RX`)."""
    alakok, parok = _macula_heber(gy)
    angol = thayer_angol(gy)
    jav = b78(gy)
    ki = []
    for k, hu in thayer_hu(gy).items():
        for t in [massalhangzo(t) for t in _heber_tokenek(hu)]:
            if heber_ismeretlen(t, alakok):
                ki.append('%s %s: ismeretlen %s' % (k[0], k[1], t))
        nyers = heber_nyers_sorrendu_futamok(hu, angol_betujavitott(jav, k, angol.get(k, '')))
        for futam in nyers:
            ki.append('%s %s: futam %s' % (k[0], k[1], futam))
        for x, y in heber_forditott_parok(hu, parok, frozenset(nyers)):
            ki.append('%s %s: fordított %s %s' % (k[0], k[1], x, y))
        for m in VEGI_MAQAF_RX.finditer(hu):
            ki.append('%s %s: maqaf-vég %s' % (k[0], k[1], massalhangzo(m.group(0)[:-1]) + '־'))
        for m in re.finditer(r'német ([^)]*)', hu):
            for t in re.findall(r'[A-ZÄÖÜ][a-zäöüß]*fi[uü][a-zäöüß]*', m.group(1)):
                ki.append('%s %s: %s' % (k[0], k[1], t))
    return ki


def thayer_ocr_kulcs(talalat):
    """A találatsor ítélettábla-kulcsa: `strong|sz|alak` (az alak a típusszó után áll; típus nélküli sornál a teljes szöveg)."""
    m = re.match(r'^(G\d{4}) (sz\d+): (?:ismeretlen |futam |fordított |maqaf-vég )?(.*)$', talalat)
    return '%s|%s|%s' % m.groups() if m else talalat


def thayer_ocr_jeloltek(gy):
    """(találat, állapot) párok: állapot None (hiba), 'NEM_HIBA' vagy 'NYITOTT' (az ítélettábla `nem_hiba`, ill.
    `nem_eldontheto` sora; a kulcs minden azonos alakú előfordulásra érvényes)."""
    itelet = thayer_ocr_itelet(gy)
    ki = []
    for t in thayer_ocr_nyers_talalatok(gy):
        i = itelet.get(thayer_ocr_kulcs(t))
        ki.append((t, {'nem_hiba': 'NEM_HIBA', 'nem_eldontheto': 'NYITOTT'}.get(i[0]) if i else None))
    return ki


def ok_thayer_forras_ocr(gy):
    """A digitális Thayer-forrás OCR- és írásirány-hibája, amely a magyar szövegbe is átment: héber szó, amely a Macula
    héber szóalakjai és lemmái között nem áll (כְּלָלָה a קְלָלָה helyett); két szomszédos héber szó fordított sorrendben
    (a Macula a fordított párt ismeri, az állót nem: „יְהוָה בְּשֵׁם קָרָא”); ≥2 szavas héber futam, amely betűre
    egyezik a nyers angol szakasz futamával, vagyis a forrás vizuális (fordított) sorrendje a magyarban megmaradt (`futam`);
    német szó „fl” helyett „fi”-vel („Verfiuchung”). Nem számít: az ítélettábla (`adat/thayer_ocr_itelet.tsv`, SEMA 2.100)
    `nem_hiba` sora; a `nem_eldontheto` sor a `nyitott` sorban áll (`nyitott_thayer_forras_ocr`)."""
    return [t for t, ok in thayer_ocr_jeloltek(gy) if ok is None]


def nyitott_thayer_forras_ocr(gy):
    """A `nem_eldontheto` ítéletű THAYER-FORRAS-OCR találatok név szerint (nem hiba és nem nulla, külön sor)."""
    return [t for t, ok in thayer_ocr_jeloltek(gy) if ok == 'NYITOTT']


NEVEK = ('Aeschylus', 'Euripides', 'Sophocles', 'Herodotus', 'Thucydides', 'Xenophon', 'Plutarch', 'Aristotle',
         'Homer', 'Polybius', 'Diodorus', 'Lucian', 'Strabo', 'Pindar', 'Hesiod', 'Isocrates', 'Demosthenes',
         'Aristophanes', 'Theophrastus', 'Aelian', 'Epictetus')


# A modern szótárak nem szerzőnév-találatok (mért: 22 `Lex. <név>` cím + 122 E. A. Sophocles modern szótára, köztük
# `Sophocles professzor`; a `thayer_sigla.tsv` a modern szerzőket és a `Lex.` címet változatlannak veszi): `Lex. Homer`,
# `Ebeling, Lex. Homer`; `Sophocles' Lexicon`, `Sophocles' Glossary`, `Sophocles Lex.`/`Gloss`, `Sophocles (Lexicon`,
# `Sophocles professzor`, `Sophocles pedig Lex.-ében`. A klasszikus szerző (Diodorus, Sophocles Antig. 1204) számít.
NEVALAK_RX = re.compile(r"(?<!Lex\. )(?<!Lexicon )\b(%s)\b(?!'?s? ?,? ?(?:Lexicon|Glossary|Lex\b|Gloss))(?! \(Lexicon)(?! professzor)(?! pedig Lex)"
                        % '|'.join(NEVEK))


# Név szerinti kivételek (DT-F241dmi; mérés: naplok/K54_meres/THAYER-NEVALAK-ANGOL__2026-12-28.tsv, 13 hely, mind álpozitív): (Strong, szakasz) ->
# {a név a rákövetkező vagy megelőző szöveggel, ahogy a cellában áll: miért nem hiba}. Csak a pontos hely marad ki, a minta nem lazul.
NEVALAK_KIVETEL = {
    ('G2532', 'sz17'): {'Fritzsche, Quaest. Lucian': 'latin műcím'},
    ('G2316', 'sz3'): {'Nagelsbach, Homer. Theol.': 'modern mű rövidített címe (Homerische Theologie)'},
    ('G2443', 'sz10'): {'(Sophocles, mint fent)': 'E. A. Sophocles modern szótára (a visszautalás a sz9-re megy)'},
    ('G2443', 'sz15'): {'l. Sophocles, mint fent, § 88': 'E. A. Sophocles modern szótára'},
    ('G3756', 'sz2'): {'Sophocles, Hist. of Greek Alphab.': 'E. A. Sophocles, modern szerző'},
    ('G2309', 'sz8'): {'Crosby, Lex. to Xenophon': 'modern szótár címe', 'in N. T. ex Diodorus Siculus': 'latin műcím'},
    ('G2588', 'sz6'): {'Nägelsbach, Homer. Theol.': 'modern mű rövidített címe'},
    ('G4521', 'sz6'): {'prof. Sophocles': 'E. A. Sophocles, modern szerző'},
    ('G4893', 'sz4'): {'jud. Thucydides 8': 'latin műcím (Dionysius Halicarnassus)'},
    ('G5288', 'sz4'): {'Index graecit. Demosthenes': 'latin műcím'},
    ('G1967', 'sz2'): {'Bonitz, Index to Aristotle': 'modern mű címe'},
    ('G0445', 'sz2'): {'comp. Demosthenes c. Cicero': 'latin műcím (Comparatio)'}}


def _nevalak_kivetel(k, hu, a, b):
    """Igaz, ha a `hu[a:b]` név a `NEVALAK_KIVETEL` egyik pontos szövegkörnyezetében áll."""
    for alak in NEVALAK_KIVETEL.get(k, ()):
        p = hu.find(alak)
        while p >= 0:
            if p <= a and b <= p + len(alak):
                return True
            p = hu.find(alak, p + 1)
    return False


def ok_thayer_nevalak_angol(gy):
    """Görög vagy zsidó szerző angol névalakja a Thayer magyar szövegében (a magyar alak helyett: Aeschylus →
    Aiszkhülosz). Nem számít a modern szótár: `Lex. <név>` cím és E. A. Sophocles szótára / „Sophocles professzor”
    (`NEVALAK_RX`, a bizonyított álpozitív 144-es osztály), sem a `NEVALAK_KIVETEL` név szerinti helye."""
    rx = NEVALAK_RX
    return ['%s %s: %s' % (k[0], k[1], m.group(1)) for k, hu in thayer_hu(gy).items() for m in rx.finditer(hu)
            if not _nevalak_kivetel(k, hu, m.start(1), m.end(1))]


def ok_thayer_zarojel_szetes(gy):
    """Szétesett zárójel vagy hivatkozásjel a Thayer magyar szövegében: belül szóközzel nyitott-zárt zárójel
    („( Bölcs 3:13 )”) vagy a forrás „>” jele írásjel előtt."""
    rx = re.compile(r'\( [^()]{1,80} \)|>[;,.]')
    return ['%s %s: %s' % (k[0], k[1], m.group(0)) for k, hu in thayer_hu(gy).items() for m in rx.finditer(hu)]


# B-jegyzet 1.: ha a „Septuaginta/LXX”-tól a mondatrész végéig (`.` `;` `)`) ige áll (használ / adja / visszaad), a mondat
# teljes („a LXX ezt a X szóra használja”), nem a D19-ben javított csonka alak („a Septuaginta nagyon gyakran a קָרָא
# szóra;”); az 5 ilyen találat bizonyított álpozitív. A csonka (ige nélküli) alak, a régi G1941 sz2, továbbra is találat.
SZORA_RX = re.compile(r'(Septuaginta|LXX)(?![^.;)]*(?:használ|adja|visszaad))[^.;]{0,80}? szóra[;,.]')


# Név szerinti kivétel (kapitányi döntés, 2026-12-25): a vak ítélet a régi alakot tartotta jobbnak, és a mondat folytatása is
# „szóra” („… és a עֲרָפֶל szóra”). A minta nem lazul.
SZORA_KIVETEL = {('G1105', 'sz2'): 'vak ítélet: a „Septuaginta is a עָנָן szóra” jobb, mint a „fordítására használja”'}


def ok_thayer_szora(gy):
    """Jelöltminta: Thayer Septuaginta-megfelelésben „for” → „szóra”, ige nélkül (a D19-ben javított G1941 sz2
    szerkezete). Nem számít a teljes mondat, amelyben ige áll (`SZORA_RX`, B-jegyzet 1.).

    Ez a minta nem bizonyít önmagában fordítási hibát; a találatokat
    mondatszerkezet szerint kell ellenőrizni.
    """
    rx = SZORA_RX
    return ['%s %s: %s' % (k[0], k[1], m.group(0)[-40:]) for k, hu in thayer_hu(gy).items() for m in rx.finditer(hu)
            if k not in SZORA_KIVETEL]


# Név szerinti kivétel (DT-F241dmi; mérés: naplok/K54_meres/THAYER-IDEZOJEL-ANGOL__2026-12-28.tsv, 2 hely, mind álpozitív): az első jel az ajin
# átírásjele, a második a görög betűnév vonása, nem idézőjelpár.
IDEZOJEL_KIVETEL = {
    ('G1007', 'sz2'): ("'ayin ע szigmává ς'",),
    ('G1048', 'sz2'): ("'ayin ע képviselője a gamma γ'",)}


def ok_thayer_idezojel_angol(gy):
    """Az angol forrás egyszeres idézőjele a Thayer magyar szövegében („'a mélység'”), a magyar „…” helyett. Nem számít az
    `IDEZOJEL_KIVETEL` két név szerinti helye."""
    rx = re.compile(r"(?<![\w’'])'[^'\n]{2,60}'(?![\w])")
    return ['%s %s: %s' % (k[0], k[1], m.group(0)) for k, hu in thayer_hu(gy).items() for m in rx.finditer(hu)
            if m.group(0) not in IDEZOJEL_KIVETEL.get(k, ())]


# A nyers `Thayer.lexicon` saját címkéi, amelyekben olvasói szöveg áll (DT-F241dmi, N-F241uui): címszónév, évszám, igehely. Ha a címke után
# a látható szöveg is ott áll (`<span class="topic">`, `<span class="date">`), a címke csak a hivatkozás célja.
MODULCIMKE_RX = re.compile(r'<(TOPIC|DATE RANGE|ERROR/BIBLE(?:/CHAPTER VERSE)?):([^<>]+)>(?!\s*<span class="(?:topic|date)">)')
MODULCIMKE_NEV = {'T': 'címszó', 'D': 'évszám', 'E': 'igehely'}
_LEX_SZAKASZ = {}


def _suru(s):
    return re.sub(r'\s', '', s)


def thayer_lexikon_szakaszok(gy):
    """[(strong, 'sz<n>', nyers HTML, a mai `jel` + `szoveg`)] a szakasztábla minden sorára, a `gy` fa nyers lexikonjából (a bontó ebből a
    repóból való). A szakasztábla és a lexikon szakaszszámának eltérése ValueError."""
    sys.path.insert(0, os.path.join(ITT, 'eszkozok', 'thayer_jelolt'))
    import bont
    if gy not in _LEX_SZAKASZ:
        ki, mai = [], thayer_angol(gy)
        for strong, (_t, d) in bont.lexikon_beolvas(os.path.join(gy, 'konkordancia', 'lexikonok_nyers', 'Thayer.lexicon')).items():
            for i, x in enumerate(bont.szerkezet(d), 1):
                ki.append((strong, 'sz%d' % i, x['raw'], mai.get((strong, 'sz%d' % i), '')))
        if {(s, n) for s, n, _r, _m in ki} != set(mai):
            raise ValueError('a thayer_szakaszok.tsv szakaszai nem a nyers lexikonéi')
        _LEX_SZAKASZ[gy] = ki
    return _LEX_SZAKASZ[gy]


def thayer_hianyzo_reszek(raw, mai):
    """A nyers szakasz olvasható szövegéből (`bont.sima`) a mai szövegben hiányzó részek, két próbával: (1) a címkét nem nyitó „<” mögötti
    szöveg a megelőző vagy a rákövetkező 10 jellel együtt nem áll a maiban; (2) a két teljes szöveg összevetésében legalább 4 jeles, betűt vagy
    számot tartalmazó törlés vagy csere nyers oldala, amely a mai szövegben máshol sem áll (az áthelyezés nem hiány; a hiány helyén álló „[…]”,
    „()” vagy „?” nem takarja el, DT-F241dmt 1.)."""
    import difflib
    import bont
    nyers, ma = _suru(bont.sima(raw)), _suru(mai)
    if nyers == ma:
        return []
    ki = []
    for m in bont.CSUPASZ.finditer(raw):
        resz = raw[m.end():].split('<', 1)[0]
        el, ut = _suru(bont.sima(raw[:m.start()] + '<'))[-10:], _suru(bont.sima(raw[m.end() + len(resz):]))[:10]
        f = _suru(bont.sima(resz))
        if f and el + f not in ma and f + ut not in ma:
            ki.append(f)
    for muv, a1, a2, _b1, _b2 in difflib.SequenceMatcher(None, nyers, ma, autojunk=False).get_opcodes():
        f = nyers[a1:a2]
        if muv not in ('delete', 'replace') or len(f) < 4 or not re.search(r'\w', f) or f in ma or any(f in x for x in ki):
            continue
        for x in [x for x in ki if x in f]:         # az (1) próba része ugyanannak a hiánynak
            ki.remove(x)
        ki.append(f)
    return ki


def ok_thayer_tsv_szovegvesztes(gy):
    """A `Thayer_teljes.tsv` konverziójában kiesett szöveg (`adat/thayer_forras_javitas.tsv`, SEMA 2.38), amely a szakasztábla mai szövegében
    sem áll ott: a teljes szakasztábla minden sora a nyers `Thayer.lexicon` szakaszával összevetve (`thayer_hianyzo_reszek`). A modul saját
    címkéiben álló szöveg külön ok (THAYER-MODULCIMKE-SZOVEG)."""
    return ['%s %s: %s' % (s, n, f[:40]) for s, n, raw, mai in thayer_lexikon_szakaszok(gy) for f in thayer_hianyzo_reszek(raw, mai)]


def modulcimke_hianyok(raw, mai):
    """[(fajta, szöveg)]: a szakasz modulcímkéiben álló, a mai szövegből hiányzó olvasói szöveg. Megvan, ha a megelőző vagy a rákövetkező 10
    jellel együtt a mai szövegben áll."""
    import bont
    ma, ki = _suru(mai), []
    for m in MODULCIMKE_RX.finditer(raw):
        f = _suru(m.group(2))
        el, ut = _suru(bont.sima(raw[:m.start()]))[-10:], _suru(bont.sima(raw[m.end():]))[:10]
        if el + f not in ma and f + ut not in ma:
            ki.append((MODULCIMKE_NEV[m.group(1)[0]], m.group(2).strip()))
    return ki


def ok_thayer_modulcimke_szoveg(gy):
    """A nyers `Thayer.lexicon` saját címkéiben álló olvasói szöveg (címszónév: „B. D. under the word <TOPIC:Rain>”, évszám: „Ctesias
    (<DATE RANGE:401 B.C.>)”, igehely: „<ERROR/BIBLE:Matt. 4:40>”), amelyet a konverzió címkének vett és eldobott: a mai szakaszból hiányzik."""
    return ['%s %s: %s %s' % (s, n, fajta, f) for s, n, raw, mai in thayer_lexikon_szakaszok(gy) for fajta, f in modulcimke_hianyok(raw, mai)]


def ok_bdb_rovidites_nyers(gy):
    """A BDB nyers hivatkozás-rövidítése a magyar szövegben („Jastr^s.see”: a felső index jele és az angol „see”)."""
    rx = re.compile(r'\bs\.see\b|\bs\.v\.(?=\s|$)')
    return ['%s %s: %s' % (k[0], k[1], m.group(0)) for k, hu in bdb_hu(gy).items() for m in rx.finditer(hu)]


def ok_bdb_zarojel(gy):
    """Páratlan zárójel a BDB magyar szócikkszövegében (a Strong szakaszai a sorszám rendjében összefűzve, a
    lapgenerátor `zarojel_hibak` kapujával; a szócikk szintje a szakaszhatár eltolódására nem érzékeny)."""
    sys.path.insert(0, os.path.join(ITT, 'eszkozok'))
    from lapgen.bemenet.szotar_javitas import zarojel_hibak
    szocikk = collections.defaultdict(list)
    for (st, sz), hu in bdb_hu(gy).items():
        szocikk[st].append((int(sz), hu))
    return [st for st, r in sorted(szocikk.items()) if zarojel_hibak(' '.join(t for _n, t in sorted(r)))]


def sece_javitas_tabla(gy):
    """A SECE-javítótábla (`adat/sece_javitas.tsv`, B82, SEMA 2.95): {(Strong, a forrás alakja): a javított alak}.
    Ha a `gy` fáján a tábla megvan, a fájlt ez a függvény olvassa (utf-8), és a szövegét a lapgen
    `sece_javitas_ertelmez` tiszta függvénye értelmezi (hibás táblánál BemenetHiba, nem néma {}). A tábla előtti fán
    (a D19-es `elotte` mérés) a régi út él: a `szotari.py` modulszintű `_SECE_JAVITAS`-a, hiányában {}."""
    ut = os.path.join(gy, 'adat', 'sece_javitas.tsv')
    if os.path.isfile(ut):
        sys.path.insert(0, os.path.join(ITT, 'eszkozok'))
        from lapgen.bemenet.szotari import sece_javitas_ertelmez
        with open(ut, encoding='utf-8') as f:
            return sece_javitas_ertelmez(f.read())
    regi = os.path.join(gy, 'eszkozok', 'lapgen', 'bemenet', 'szotari.py')
    if not os.path.isfile(regi):
        return {}
    spec = importlib.util.spec_from_file_location('szotari_gy', regi)
    try:
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return dict(getattr(m, '_SECE_JAVITAS', {}))
    except Exception:
        return {}


# A helyesírási váltakozás betűpárjai (matres lectionis ו/י; nőnemű végződés ת/ה): itt az eltérés csak akkor nem
# betűcsere, ha a teljes Macula igazolja (l. `sece_valtozat`); a mintán (S2, S3 réteg) mind nem_hiba volt.
SECE_VALTOZAT_PAROK = (frozenset('וי'), frozenset('תה'))


def sece_valtozat(sece, macula, lemma_strong):
    """Igaz, ha a SECE-alak és a Macula-alak egyetlen eltérése ו/י vagy ת/ה, és a teljes Macula szerint ez helyesírási
    változat: a SECE-alak a Macula egyetlen lemmája sem (nem másik szó), vagy a két alak közös héber Strong-számot
    visel. Más betűpárnál, vagy ha a SECE-alak a Maculában másik Strong-szám lemmája, hamis (a jelölt bent marad)."""
    elteres = [frozenset((a, b)) for a, b in zip(sece, macula) if a != b]
    if len(elteres) != 1 or elteres[0] not in SECE_VALTOZAT_PAROK:
        return False
    s_sece = lemma_strong.get(sece, set())
    return not s_sece or bool(s_sece & lemma_strong.get(macula, set()))


# A párok az `adat/sece_javitas.tsv`-ben legalább ötször javított betűpárok (61, 9, 7, 6 javítás), a kapitány döntése, 2026-12-20.
SECE_BETUCSERE_PAROK = (frozenset('אע'), frozenset('בו'), frozenset('טת'), frozenset('סש'))


def sece_betucsere_jeloltek(gy):
    """A SECE-HEBER-BETUCSERE jelöltjei rétegenként: (jelölt, kizárás oka vagy None) párok. Rétegek (a mintavétel,
    `naplok/F241_D20_team_jegyzetek/sece_betucsere/minta.tsv`; az integrátor döntése, 2026-12-12):
    S1 — a Macula-alak maga is a SECE-lista eleme: külön listatétel, nem betűcsere (mintán 12/12 nem_hiba);
    VALTOZAT — ו/י vagy ת/ה, a teljes Maculán igazolt helyesírási változat (`sece_valtozat`);
    BETUPAR — az egyetlen eltérő betűpár nem a legalább ötször javított párok egyike (ע/א, ב/ו, ט/ת, ס/ש), vagy a Macula-alak a הוא névmás: kizárt; BETUPAR-szomszéd után a következő egybetűs szomszéd jön;
    NEM_HIBA, NYITOTT — az ítélettábla (`adat/sece_betucsere_itelet.tsv`, SEMA 2.96; DT-F241tma) `nem_hiba`, ill.
    `nem_eldontheto` sora; kulcs: (görög Strong, a SECE-elem nyers alakja, a Macula-alak mássalhangzói)."""
    javitas = sece_javitas_tabla(gy)
    itelet = sece_itelet_tabla(gy)
    # a Macula görög párja csak a segéden át (F240 L1, `lxx_strong_javitas`: a javítótábla cseréivel)
    sys.path.insert(0, os.path.join(ITT, 'eszkozok'))
    import lxx_strong_javitas as LXJ
    kd = os.path.join(gy, 'konkordancia')
    par = collections.Counter()
    lemma_strong = collections.defaultdict(set)
    for r, g, _javitva in LXJ.macula_tokenek(kd, LXJ.javitasok(gy)):
        l = massalhangzo(r['lemma'])
        if r.get('strong'):
            lemma_strong[l].add(r['strong'])
        if g:
            par[(g, l)] += 1
    gorog_lemmak = collections.defaultdict(set)
    for (g, l), _n in par.items():
        gorog_lemmak[g].add(l)
    rx = re.compile(r'\sHebrew:\s(.*?)\sDerivation:')
    ki = []
    for s in tsv(os.path.join(kd, 'SECE_G_teljes.tsv')):
        if len(s) < 3 or not re.match(r'^G\d{4}$', s[0]):
            continue
        m = rx.search(' ' + s[2] + ' ')
        if not m:
            continue
        # A javítás kulcsa a SECE-elem nyers alakja, NFC nélkül, ahogy a generátor hasonlít (B82): a csak NFC-ben
        # egyező kulcs nem számít javítottnak. Az NFC csak a javítás után, a Macula-összevetéshez kell.
        nyersek = [e.strip() for e in m.group(1).split(',')]
        # A generátor (`szotari.py` b28_sece) a javítás utáni nyers alakra egyedít: az ismétlődő elem egyszer számít.
        elemek, latott = [], set()
        for nyers in nyersek:
            jav = javitas.get((s[0], nyers), nyers)
            if jav and jav not in latott:
                latott.add(jav)
                elemek.append((nyers, nfc(jav)))
        lista = {massalhangzo(e) for _n, e in elemek}
        for nyers, elem in elemek:
            l = massalhangzo(elem)
            if not l or par[(s[0], l)]:
                continue
            utolso_betupar = None  # a BETUPAR-ág továbbnéz: az utolsó ilyen szomszéd alakja (kapitány (i), 2026-12-20)
            for masik in sorted(gorog_lemmak[s[0]]):
                if len(masik) == len(l) and sum(1 for a, b in zip(masik, l) if a != b) == 1:
                    elteres = [frozenset((a, b)) for a, b in zip(l, masik) if a != b]
                    if masik in lista:
                        ok = 'S1'
                    elif sece_valtozat(l, masik, lemma_strong):
                        ok = 'VALTOZAT'
                    # BETUPAR: csak a legalább ötször javított betűpárok maradnak jelöltek, és a הוא névmás nem
                    elif masik == 'הוא' or len(elteres) != 1 or elteres[0] not in SECE_BETUCSERE_PAROK:
                        ok = 'BETUPAR'
                    else:
                        ok = {'nem_hiba': 'NEM_HIBA', 'nem_eldontheto': 'NYITOTT'}.get(
                            (itelet.get((s[0], nyers, masik)) or ('',))[0])
                    jelolt = ('%s: %s ~ %s' % (s[0], nyers, masik), ok)  # nyers: az ítélettábla kulcsa
                    # Csak a BETUPAR-ág néz tovább (a kapitány (i) hatókör-döntése, 2026-12-20): a ciklus a következő
                    # egybetűs szomszédra lép. Minden más kód (S1, VALTOZAT, NEM_HIBA, NYITOTT, None) végleges.
                    if ok == 'BETUPAR':
                        utolso_betupar = jelolt
                        continue
                    ki.append(jelolt)
                    break
            else:
                # egy szomszéd sem döntött: ha volt BETUPAR-szomszéd, az utolsó alakjával egy jelölt kerül be
                if utolso_betupar is not None:
                    ki.append(utolso_betupar)
    return ki


def sece_itelet_tabla(gy):
    """Az ítélettábla (`adat/sece_betucsere_itelet.tsv`): {(Strong, nyers SECE-alak, Macula-mássalhangzók): (ítélet,
    indoklás, proveniencia)}; a fájlt ez olvassa, a lapgen `sece_itelet_ertelmez` értelmezi (hibánál BemenetHiba).
    A tábla előtti fán {}."""
    ut = os.path.join(gy, 'adat', 'sece_betucsere_itelet.tsv')
    if not os.path.isfile(ut):
        return {}
    sys.path.insert(0, os.path.join(ITT, 'eszkozok'))
    from lapgen.bemenet.szotari import sece_itelet_ertelmez
    with open(ut, encoding='utf-8') as f:
        return sece_itelet_ertelmez(f.read())


def nyitott_sece_heber_betucsere(gy):
    """A `nem_eldontheto` ítéletű SECE-jelöltek név szerint (Strong + alak): nem hiba és nem nulla, külön sor."""
    return [j for j, ok in sece_betucsere_jeloltek(gy) if ok == 'NYITOTT']


def ok_sece_heber_betucsere(gy):
    """A SECE görög kötetének héber megfelelője egy betűben eltér attól a szótól, amelyhez a Macula a görög szót
    illeszti, és ehhez a görög szóhoz a Macula maga egyszer sem illeszti (κατάρα: עָלָה ↔ אָלָה). Az
    `adat/sece_javitas.tsv` (B82) cseréivel mér. Nem számít: a Macula-alak maga is a SECE-lista eleme (S1), és a teljes
    Maculán igazolt ו/י, ת/ה helyesírási változat, a `SECE_BETUCSERE_PAROK`-on kívüli betűpár és a הוא Macula-alak
    (BETUPAR; F241 számláló-szűkítés), és az ítélettábla `nem_hiba` sora; a `nem_eldontheto` sor nem hiba
    és nem is nulla: a `nyitott` sorban áll (`nyitott_sece_heber_betucsere`)."""
    return [j for j, ok in sece_betucsere_jeloltek(gy) if ok is None]


RAG_RX = re.compile(r'(nyal|nyel|nnal|nnel|val|vel|ban|ben|nak|nek|ról|ről|hoz|hez|höz|tól|től)$')


# a birtokos jel és a ragok sora (képzők nélkül: hatalmas, irgalmaz, szerelmes, értelmetlen nem illeszkedik)
_ALOM_ELEM_RAG = re.compile(
    r'^(.{2,}?)([ae])lm(?:a|e|ai|ei|i|ja|je|á|é)?(?:m|d|k|t|n|kal|kel|ból|ből|nál|nél|uk|ük|unk|ünk|tok|tek|tök|ok|ek|ök|ak|át|ét|at|et|ot|ött|'
    r'ban|ben|ra|re|ba|be|nak|nek|val|vel|ért|tól|től|ról|ről|hoz|hez|höz|on|en|ön|ig|ul|ül|kor)*$')



def karoli_szotari_paradigma(h, alak, szotari):
    """Korpuszbeli paradigma igazolja, hogy a szóvégi ragszerű rész a tőhöz tartozik.

    Csak a szóvégi ragmintát szűri: a tőváltó hibavizsgálatok elsőbbsége megmarad.
    A szójegyzék nem tartalmaz bemeneti alakokra szabott kivételeket.
    """
    w = alak.lower().removesuffix('-é')
    t = szotari.lower()
    veg = set(h._MAI_VEG) | {'', 't', 'ták', 'ték', 'ván', 'vén', 'a', 'e', 'á', 'é', 'ék', 'ák',
                              'ál', 'él', 'átok', 'étek', 'ának', 'ének', 'jétek', 'jetek'}
    if t.endswith(('hoz', 'vel')) and _karoli_igei_tanu(h, t) and w in {t+v for v in veg}:
        return True
    if szotari[:1].isupper() and szotari in h.NAGY_BELUL and w.startswith(t) and w[len(t):] in ('nak','nek','tól','től','ból','ből','ban','ben','ra','re','t'):
        return True
    if h._igekotovel(t, h._ige_to_j):
        alakok = {t + v for v in veg}
        if t.endswith('z'):
            alakok.update(t + 'z' + v for v in ('a', 'ák', 'ad', 'on', 'anak', 'uk', 'átok'))
        if w in alakok:
            return True
    # Több, különböző tőbővülés: a ragként látszó rész után újabb toldalékok állnak.
    if sum(t + v in h.KIS for v in ('t', 'at', 'et', 'ot', 'öt', 'ek', 'ok', 'ak', 'ök',
                                    'em', 'om', 'e', 'a', 'ei', 'ai')) >= 3 and w.startswith(t):
        # A paradigma nem igazol tetszőleges, más képzős szót (hozományban ↛ hoz).
        vegzodesek = set(h.BIRT + h.RAG + ['kal', 'kel', 'al', 'el',
                                          t[-1:] + 'á', t[-1:] + 'é'])
        if re.fullmatch('(?:' + '|'.join(re.escape(v) for v in
                        sorted(vegzodesek, key=lambda x: (-len(x), x))) + ')*', w[len(t):]):
            return True
    if t in h.KIVETEL.values() or t in h._HATAROZOSZO_VAL:
        return True
    return w == t and bool(re.search(r'(közben|különben|ellenben|ellenében)$', t) or
                           re.fullmatch(r'(?:az|ez|e|a)(?:on|en)?(?:ban|ben)', t))


_karoli_esetrag = re.compile(r'(ból|ből|nál|nél|ra|re|vá|vé|kká|kké|[aeoö]?t)$')
_karoli_nevjel = re.compile(r'(?:j?[aáeé]i(?:m|d|k|nk|tok|tek)?|i(?:m|d|nk|tok|tek)|[aoeö]?k|[aáeé]m|[aáeé]d|j[áé]|[áé])$')
_karoli_nevutok = frozenset('alatt fölött felett mellett előtt mögött között közül körül felől helyett nélkül ellen után által iránt'.split())
_karoli_szemelyjel = re.compile(r'(?:em|am|om|ed|ad|od|e|a|etek|atok|ünk|unk|ük|uk|ök|ok)$')


def _karoli_nevszoi_esetbizonyitek(h, t):
    mag = t[:-1] + ('á' if t.endswith('a') else 'é') if t.endswith(('a', 'e')) else t
    return sum(mag + r in h.KIS for r in
               ('ban', 'ben', 'hoz', 'hez', 'höz', 'ból', 'ből', 'ra', 're',
                'tól', 'től', 'nak', 'nek', 't', 'ot', 'et', 'at', 'öt'))


def _karoli_nevszoi_jelolt(h, mag):
    """Tő, jel, kötőhangzó és tőváltás egymástól elkülönítve."""
    tovek = {mag}
    def valtas(t):
        result = {t}
        if t.endswith(('á', 'é')):
            result.add(t[:-1] + ('a' if t.endswith('á') else 'e'))
        for rovid, teljes in {**h.TOVALTO, 'borj':'borjú', 'halm':'halom', 'gyomr':'gyomor', 'esz':'ész'}.items():
            if t.endswith(rovid) and len(rovid) >= 3:
                result.add(t[:-len(rovid)] + teljes)
        return result
    tovek.update(valtas(mag))
    for j in ('jaitok','jeitek','aitok','eitek','áitok','éitek',
              'jaim','jeim','jaid','jeid','jaink','jeink','jaik','jeik',
              'ait','eit','áit','éit','aitok','eitek','aim','eim','aid','eid',
              'aink','eink','aik','eik','áim','éim','áid','éid','ái','éi',
              'ai','ei','im','id','ink','itok','itek','otok','etek','ötök',
              'ját','jét','ja','je','jok','jök','juk','jük','ám','ém','ád','éd',
              'am','em','om','öm','ad','ed','od','öd','unk','ünk','ok','ak','ek','ök','k','a','e','á','é'):
        if mag.endswith(j) and len(mag)>len(j)+2:
            v=mag[:-len(j)]
            tovek.update(valtas(v))
            if j.startswith(('ái','áit','áim','áid')):
                tovek.add(v+'a')
            if j.startswith(('éi','éit','éim','éid')):
                tovek.add(v+'e')
    nevszok = set(h._OT_KOZ) | set(h._BV_KOZ) | set(h._R_KOZNEVEK)
    return {t for t in tovek if len(t) >= 3 and (t in nevszok or
            (t in h.KIS and (_karoli_nevszoi_esetbizonyitek(h,t) >= 2 or (_karoli_nevszoi_esetbizonyitek(h,t) >= 1 and any(t+r in h.KIS for r in ('a','e','i'))))))}


def _karoli_igei_tanu(h, to):
    """Két külön igei toldalékút; a puszta címszóegyezés nem elegendő."""
    return len(to) >= 2 and sum(any(to + r in h.KIS for r in c) for c in (
        ('ni', 'ani', 'eni'), ('va', 've', 'ván', 'vén'),
        ('ta', 'te', 'tam', 'tem', 'tad', 'ted', 'tuk', 'tük', 'otta', 'ette'),
        ('á', 'é', 'ának', 'ének'), ('ja', 'i', 'ják', 'ik'),
    )) >= 2


def _karoli_uj_rag(h, alak, szotari):
    """Új végződéscsaládok, a régies részleges tövezést is vizsgálva.

    Eltérő nyelvi olvasatnál a jelölt nem kész lemma: a számláló hibagyanút
    ad. Nem függ a KU16-ban újonnan felvett hibrid-függvényektől.
    """
    w = alak.lower().removesuffix('-é')
    t = szotari.lower()
    if len(alak) <= 5 or w.endswith(('ni', 'ani', 'eni')):
        return None
    # A vesz rendhagyó múltú, az -szt-végű ige viszont önálló
    # címszó lehet. A saját, két külön igei ragútja esetén a rövidebb
    # alak nem helyettesíti a hosszabbat, a helyes címre nem jelezünk.
    if w.endswith('veszt') and w in h.KIS and _karoli_igei_tanu(h,w):
        if t == w:
            return None
        if t == w[:-1]:
            return ('tőváltó ige', w)
    # Összetett számnevek utótagja nem tárgyrag, a közismert összetételi
    # séma a korpusz régi cz-írású tízesére is áll.
    if re.fullmatch(r'(?:huszon|harminc?z?|negyven|ötven|hatvan|hetven|nyolcz?van|kilencz?ven)(?:egy|kettő|három|négy|öt|hat|hét|nyolcz?|kilencz?)', w):
        return None
    # Személyragozott névutó: az -ött tőbővülés is előfordul.
    for m in (w, t):
        j = _karoli_szemelyjel.search(m)
        if j:
            mag = m[:j.start()]
            nevuto = mag if mag in _karoli_nevutok else mag[:-3] if mag.endswith('ött') else ''
            if nevuto in _karoli_nevutok and t not in _karoli_nevutok and t not in ('én', 'te', 'ő', 'mi', 'ti', 'ők'):
                return ('személyragos névutó', nevuto)

    if t == w and t in h.KIS and (_karoli_nevszoi_esetbizonyitek(h,t) >= 3 or
            (t.endswith(('lat','let','zat','zet')) and any(t+j in h.KIS for j in ('a','e'))) or
            (any(t+j in h.KIS for j in ('ve','va')) and any(t+j in h.KIS for j in ('nek','nak')))):
        return None
    if w==t+'t' and t in h.KIS and (_karoli_igei_tanu(h,t) or t.endswith('d') and t+'a' in h.KIS):
        return None

    # A ragozott igealak szűkebb végződésosztályai. A -ték és a -tsék
    # elválasztandó a régies -ék-től; a felszólító z-hasonulást feloldjuk.
    igek = []
    if w.endswith('tsék'):
        igek.append(w[:-3])
    if w.endswith(('nték','lték','rték','nták','lták','rták')) and _karoli_igei_tanu(h,w[:-2]):
        igek.append(w[:-2])
    if w.endswith(('ték', 'ták')):
        stem = w[:-3]
        if stem.endswith('t'):
            igek.append(stem[:-1]+'sz') if stem[:-1].endswith(('ve','te','hi')) else None
            if stem.endswith(('et','ot','öt')): igek.append(stem[:-2])
        igek.append(stem)
    if w.endswith(('íték', 'íták')):
        igek.append(w[:-2])
    m = re.fullmatch(r'(.+z)z(a|e)(m|d|nek|nak|tek|tok|n|k)?', w)
    if m:
        igek.append(m.group(1))
    if t == w or re.fullmatch(r'.+zz[ae]', t):
        for i in igek:
            if i != t and _karoli_igei_tanu(h, i):
                return ('ragozott ige', i+'ik' if i+'ik' in h.KIS and i not in h.KIS else i)

    r = _karoli_esetrag.search(w)
    if not r:
        return None
    rag = r.group(1)
    mag = w[:r.start()]
    if rag in ('kká', 'kké'):
        mag += 'k'
    if rag in ('vá', 'vé') and mag[-1:] not in 'aáeéiíoóöőuúüű':
        return None  # mássalhangzó után a -vá/-vé hasonul
    # Régi többes birtokos -im/-id: a korábban levágott tárgyrag után
    # a melléknévképzőnek látszó -i nem feltétlenül címszó.
    j = re.fullmatch(r'(.{3,})i(?:m|d|nk|tok|tek)[aoeö]?t', w)
    if j and t == j.group(1) + 'i' and j.group(1) in h.KIS:
        return ('birtokos jel + tárgyrag', j.group(1))
    azonos = t == w or h._helyesiras_csendes(w) == h._helyesiras_csendes(t)
    # A részben levágott birtokos jel nem végállomás.
    if not azonos and t != mag:
        valtomag=any(mag.startswith(g) and t!=l and (t==g or g.startswith(t)) for g,l in {'borj':'borjú','halm':'halom','gyomr':'gyomor','esz':'ész'}.items())
        csonk=w.startswith(t) and re.search(r'(?:[aáeé]i(?:m|d|k|nk|tok|tek|t)|it|[aoeö][md])$',t)
        if not (valtomag or csonk): return None
    if not azonos and szotari[:1].isupper() and szotari in h.NAGY_BELUL:
        return None
    jeloltek = _karoli_nevszoi_jelolt(h, mag)
    # A jól elemezhető, rag előtt többesjelet is hordozó alakot akkor is
    # jelezni kell, ha a ritka címszó nem önálló korpuszalak.
    tobbes = re.fullmatch(r'(.{3,}?)([aáeéoöőóuúüű]?k)', mag)
    if azonos and tobbes and (rag in ('at', 'et', 'nál', 'nél', 'kká', 'kké')):
        c = tobbes.group(1)
        if tobbes.group(2)[0] in 'áé':
            c += 'a' if tobbes.group(2)[0] == 'á' else 'e'
        elif tobbes.group(2)[0] in 'óőúű':
            c += tobbes.group(2)[0]
        if not jeloltek:
            jeloltek.add(c)
    # -vá/-vé előtt birtokos alak is lehet; az é/a nyúlást külön nézzük.
    if azonos and rag in ('vá', 'vé') and mag.endswith(('á', 'é')):
        c = mag[:-1] + ('a' if mag.endswith('á') else 'e')
        if c in h.KIS:
            jeloltek.add(c)
    # A névszói -kké mellett az örökké-típusú időhatározó külön
    # lexikalizálódott, nem névszói többes számú eredményhatározó.
    if rag == 'kké' and re.search(r'örökké$', w):
        return None
    # A j-s többes birtokjel tőváltó magja: a közös rövid előtag
    # (bor) nem elég, ha a teljes mag (borj) tőváltó névszóhoz tartozik.
    valtozo={teljes for rovid,teljes in {'borj':'borjú','halm':'halom','gyomr':'gyomor','esz':'ész'}.items()
             if mag.startswith(rovid) and teljes in jeloltek}
    if valtozo and t not in valtozo:
        return (rag,max(valtozo,key=len))
    if t in jeloltek and t != w and t != mag:
        return None
    if not azonos and t!=mag and not valtozo:
        jeloltek={c for c in jeloltek if len(c)<len(t)}
    if t == mag and t in jeloltek and _karoli_nevszoi_esetbizonyitek(h,t) >= 3 and not any((mag.startswith(c) or c.endswith(('a','e')) and mag.startswith(c[:-1]+('á' if c.endswith('a') else 'é'))) and c!=t and re.search(r'(?:[aáeé]i(?:m|d|k|nk|tok|tek)?|[aoeö][md])$',mag) for c in jeloltek):
        return None
    jeloltek = {c for c in jeloltek if c != t and c != w}
    if jeloltek:
        def rang(c):
            # Az összetétel és a hosszú magánhangzós igenév megmarad. A
            # tőjelölt saját névszói paradigmája erősebb a puszta csonknál.
            return (int(c in h.KIS), int(not c.endswith(('ái','éi','ai','ei'))), _karoli_nevszoi_esetbizonyitek(h,c), len(c))
        return (rag, max(jeloltek,key=lambda c:(rang(c),c)))
    return None


def ok_karoli_szotari_alak(gy, teljes=False):
    """A Károli-szótövező (`eszkozok/szoto/hibrid.py`) a motívumok Károli-szavai közül a ragozott alakot nem a szótári
    alakra viszi: a tő ragot visel („ragadománynyal” → „ragadománnyal”). Mit nem lát: a hibás, de ragtalan igetőt
    („elveszessek” → „elvész” az „elveszt” helyett). A --teljes ezt a ragvizsgálatot is a generált tábla minden
    öt betűnél hosszabb alakján végzi, az írásváltozatokat külön, egy sort legfeljebb egyszer számolva.
    Második vizsgálat (F241 N302), a teljes `adat/szoto/karoli_szotari_alak.tsv` táblára: minden sor, amelynek
    `szotari_alak`-ja tő + „[ae]lm” + birtokos jel és/vagy rag alakú (a tő legalább 2 betű; képzett szó, pl. hatalmas,
    irgalmaz, szerelmes, nem illeszkedik), a belőle képzett
    `…alom/…elem` alak a Károli-lexikonban attesztált vagy a hibrid `TOVALTO` szótári alakjai közt áll, és a
    `szotari_alak` nem egyenlő vele, jelölt
    (`alak → szotari_alak (… → helyes)`): a tőváltó -alom/-elem névszó birtokos vagy ragos alakja nem szótári alak
    (fájdalmait → „fájdalma”, hatalmad → „hatalmad”; helyes: „fájdalom”, „hatalom”). Mit lát: a ragsor által
    ismert végződésű alakot, és a hibrid ismeretlen végződéseit is (-eik/-eit/-aik, -ekül/-ül/-ul, -imet,
    -eitekből/-eitekre). Ez az -alom/-elem vizsgálat nem méri a többi tőváltó mintát, a
    képzett szót (hatalmas, irgalmaz, szerelmes, alkalmas), és az olyan -alm/-elm… tövet, amelynek nincs attesztált vagy
    TOVALTO-s -alom/-elem párja. Az -i képzős melléknév kivétel csak a magányos alakra áll: ha maga az alak tő + „i”
    (fejedelmi, hatalmi, alkalmi), szótári alakja önmaga; a „Fejedelmid” (= fejedelmeid) jelölt.
    Az N315 további névszócsaládjainál a teljes szóalakból indulunk ki. Ha a rövid tőhöz ismert toldaléksor
    járul, és a lexikonban vagy a TOVALTO-ban igazolt szótári alak eltér a tábláétól, a sor egyszer számít."""
    from szoto.hibrid import tovalto_par
    spec = importlib.util.spec_from_file_location('hibrid_gy', os.path.join(gy, 'eszkozok', 'szoto', 'hibrid.py'))
    h = importlib.util.module_from_spec(spec)
    regi = list(sys.path)
    sys.path.insert(0, os.path.join(gy, 'eszkozok', 'szoto'))
    sys.path.insert(0, os.path.join(gy, 'eszkozok'))
    cwd = os.getcwd()
    os.chdir(gy)
    try:
        spec.loader.exec_module(h)
        h.valtozat('CK')   # a kiadott tövező (DT-F94e; `szoto/szotari_alak_epit.py`), simplemma nélkül
        ki = []
        if not teljes:
            sorok = tsv(os.path.join(gy, 'adat', 'elofordulasok.tsv'))
            i_k = sorok[0].index('karoli_szo')
            alakok = set()
            for s in sorok[1:]:
                if len(s) > i_k:
                    alakok.update(w.lower() for w in re.findall(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]+', s[i_k]))
            ki = ['%s → %s' % (a, h.to(a)) for a in sorted(alakok) if len(a) > 5 and RAG_RX.search(h.to(a)) and not karoli_szotari_paradigma(h, a, h.to(a))]
        # 2. a teljes szótárialak-tábla: tőváltó -alom/-elem névszó birtokos alakja szótári alakként
        with open(os.path.join(gy, 'adat', 'szoto', 'karoli_szotari_alak.tsv'), encoding='utf-8') as f:
            for sor in f:
                sor = sor.rstrip('\n')
                if not sor or sor.startswith('#'):
                    continue
                c = sor.split('\t')
                if len(c) < 2 or c[0] == 'alak':
                    continue
                m = _ALOM_ELEM_RAG.match(c[1])
                if m:
                    helyes = m.group(1) + m.group(2) + 'l' + ('o' if m.group(2) == 'a' else 'e') + 'm'
                    # a magányos -i (tő + i) -i képzős melléknév (fejedelmi, hatalmi, alkalmi): nem jelölt
                    if (c[1] != helyes and c[0].lower() != m.group(1) + m.group(2) + 'lmi'
                            and (h.KIS.get(helyes, 0) >= 1 or helyes in h._TOVALTO_SZOTARI)):
                        ki.append('%s → %s (… → %s)' % (c[0], c[1], helyes))
                        continue
                par = tovalto_par(c[0].lower(), h.KIS, h._TOVALTO_SZOTARI)
                if par and c[1].lower() != par[1] and (len(c) < 6 or c[5] not in ('k_tabla', 'nev', 'kivetel')):
                    ki.append('%s → %s (… → %s)' % (c[0], c[1], par[1]))
                elif (teljes and len(c[0]) > 5 and RAG_RX.search(c[1])
                      and not karoli_szotari_paradigma(h, c[0], c[1])):
                    ki.append('%s → %s' % (c[0], c[1]))
                elif teljes:
                    uj = _karoli_uj_rag(h, c[0], c[1])
                    if uj:
                        ki.append('%s → %s (… → %s)' % (c[0], c[1], uj[1]))
    finally:
        os.chdir(cwd)
        sys.path[:] = regi
    return ki


# --- LSJ-PERSEUS-ATIRAS ----------------------------------------------------------------------------------------------

_LSJ_GOROG = '[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]'
LSJ_KOTOJELES_RX = re.compile(r'(?<!%s)(?<!-)%s+(?:-%s+)+' % ((_LSJ_GOROG,) * 3))
LSJ_GOROG_RX = re.compile(r'%s+(?:-%s+)*' % ((_LSJ_GOROG,) * 2))
# A Beta-kód mellékjele a hivatkozásszám betűje után („5.92.a/” az „5.92.ά” helyett).
LSJ_BETA_SZAM_RX = re.compile(r'(?<![\w.])\d+(?:\.\d+)*\.[a-z][/\\=]')
# Igekötők (ékezet nélkül): egyszerű igecímszó szócikkében az igekötős alak (ἀν-αιλῆθαι) nem címszó-rövidítés.
LSJ_IGEKOTOK = frozenset('αμφ αμφι αν ανα αντ αντι απ απο αφ δι δια εισ εκ εξ εν εμ εγ επ επι εφ κατ κατα καθ μετ μετα μεθ '
                         'παρ παρα περι προ προσ συν συμ συγ συλ υπερ υπ υπο υφ'.split())


def _lsj_alap(s):
    """Kötőjel, ékezet és hosszúságjel nélkül, kisbetűvel; az attikai ττ/ρρ és a γιγν- alak egységesítve."""
    a = ''.join(c for c in unicodedata.normalize('NFD', s) if c.isalpha() and not unicodedata.combining(c))
    a = a.lower().replace('ς', 'σ').replace('ϲ', 'σ')
    return a.replace('ττ', 'σσ').replace('ρρ', 'ρσ').replace('γιγν', 'γιν')


def lsj_cimszo(szoveg):
    """A cella feje: a „a(z) X szócikke” utalásnál X, egyébként az első görög szó."""
    u = re.search(r'a\(z\) (%s) szócikke' % LSJ_GOROG_RX.pattern, szoveg)
    if u:
        return u.group(1)
    m = LSJ_GOROG_RX.search(szoveg)
    return m.group(0) if m else ''


def lsj_hibas_alak(alak, cimszo):
    """Igaz, ha a kötőjeles alak előtagja nem a címszó megfelelő eleje. LSJ-konvenció: a kötőjel utáni rész a címszó
    végét váltja. Hiba: (a) az előtag nem a címszó eleje; vagy (b) mássalhangzóval kezdődő végződés eleje (két betűje,
    ill. első betűje) a címszóban máshol áll, mint az előtag végén; vagy (c) magánhangzóval kezdődő végződés eleje az
    előtag betűit ismétli. Nem hiba: a több kötőjeles (szóelemző) alak, az
    egybetűs előtag mássalhangzó előtt, az igekötős alak egyszerű címszó szócikkében, és az az összetett, amelynek
    utótagja a címszóval kezdődik."""
    if alak.count('-') != 1:
        return False
    elotag, _k, veg = alak.partition('-')
    e, v, c = _lsj_alap(elotag), _lsj_alap(veg), _lsj_alap(cimszo)
    if not e or not v or not c:
        return False
    massal = v[0] not in 'αεηιουω'
    if len(e) == 1 and massal:
        return False
    if not c.startswith(e):
        return not (e in LSJ_IGEKOTOK or (len(e) >= 2 and len(v) >= 2 and c.startswith(v[:2])))
    n = len(e)
    if c[n:n + 2] == v[:2]:
        return False
    if not massal:
        # a végződés eleje az előtag végét ismétli („ἀπελευθερ-έρη”, „προνο-οίη”)
        return (len(v) >= 3 and e.find(v[:2], 1) >= 0) or (e[-1] == v[0] and c[n:n + 1] != v[0] and len(v) >= 3)
    if len(v) >= 2 and c.find(v[:2], 1) >= 0:
        return True
    return c[n:n + 1] != v[0] and c.find(v[0], 1) >= 0


def lsj_atiras_talalatok(gy):
    """[(strong, alak, címszó, szövegkörnyezet)] a teljes LSJ-adaton: a `LSJ_teljes.tsv` minden cellája és az
    `lsj_forras_javitas.tsv` `szoveg` mezője; egy hely (Strong + alak) egyszer."""
    cellak = []
    for s in tsv(os.path.join(gy, 'konkordancia', 'LSJ_teljes.tsv'))[1:]:
        cellak += [(s[0], x) for x in s[2:]]
    sorok = tsv(os.path.join(gy, 'adat', 'lsj_forras_javitas.tsv'))
    i_st, i_sz = sorok[0].index('strong'), sorok[0].index('szoveg')
    cellak += [(s[i_st], s[i_sz]) for s in sorok[1:] if len(s) > i_sz]
    ki = {}
    for st, szoveg in cellak:
        cimszo = lsj_cimszo(szoveg)
        hibak = [m for m in LSJ_KOTOJELES_RX.finditer(szoveg)
                 if m.group(0) != cimszo and lsj_hibas_alak(m.group(0), cimszo)]
        hibak += LSJ_BETA_SZAM_RX.finditer(szoveg)
        for m in hibak:
            korny = szoveg[max(0, m.start() - 70):m.end() + 70]
            ki.setdefault((st, nfc(m.group(0))), (st, m.group(0), cimszo, ' '.join(korny.split())))
    return sorted(ki.values())


def ok_lsj_perseus_atiras(gy):
    """A Perseus-LSJ átírási hibája a teljes LSJ-adaton: a rövidített, kötőjeles alak előtagja nem a címszó
    megfelelő eleje, vagy a hivatkozásszám Beta-kódban maradt. Egy hely: Strong + alak."""
    return ['%s %s (címszó: %s)' % (st, alak, c) for st, alak, c, _k in lsj_atiras_talalatok(gy)]


_HIV_BARE_RX = re.compile(r'(?<![\w:.\d])(\d{1,3}):(\d{1,3})(?![\d:])')
_HIV_ELOZO_RX = re.compile(r'[;,(]\s*$')
_HIV_NEVES_RX = re.compile(r'(?<![\w])((?:[1-5]\s?)?[A-ZÁÉÍÓÖŐÚÜŰ][\wáéíóöőúüű]*)\.?\s+\d{1,3}:\d{1,3}')


def bdb_hivatkozasok(szoveg, konyvnevek):
    """A szövegben álló hivatkozások (könyv, fejezet, vers) a szövegbeli sorrendben: `Könyv fej:vers` és az örökölt
    `fej:vers` (a legutóbbi nevesített könyv szerint; csak `;`, `,` vagy `(` után, és legfeljebb 200 karakterre a könyvtől).
    A tartomány vége (`3:1-5`) és a versszám nélküli hivatkozás nem külön hivatkozás; nem ÓSZ-i sziglum (Qor, Sir, Makk …)
    megszakítja az öröklődést."""
    krx = re.compile(r'(?<![\w])(' + '|'.join(re.escape(k) for k in sorted(konyvnevek, key=len, reverse=True))
                     + r')\s+(\d{1,3}):(\d{1,3})')
    toks = [(x.start(), x.group(1), int(x.group(2)), int(x.group(3))) for x in krx.finditer(szoveg)]
    poz = [(a, k) for a, k, _c, _v in toks]
    for x in _HIV_BARE_RX.finditer(szoveg):
        if not _HIV_ELOZO_RX.search(szoveg[:x.start()]):
            continue
        el = [(a, k) for a, k in poz if a < x.start()]
        if not el or x.start() - el[-1][0] > 200:
            continue
        # nem ÓSZ-i sziglum (Qor, Sir, Makk, Kt …) a lánc közben: az örökölt fej:vers az övé, nem az ÓSZ-könyvé
        if any(g.group(1) not in konyvnevek for g in _HIV_NEVES_RX.finditer(szoveg, el[-1][0], x.start())):
            continue
        toks.append((x.start(), el[-1][1], int(x.group(1)), int(x.group(2))))
    return [(k, c, v) for _p, k, c, v in sorted(toks)]


def bdb_hivatkozas_strong_nincs(gy):
    """A BDB magyar szakaszszövegének (B78 után) minden Könyv fej:vers és örökölt fej:vers hivatkozására, amely létező
    helyet jelöl (Macula MT ∪ TAHOT; az új szövetségi hivatkozást a `letezik` nem méri), a Strong (és a `BDB_strong_alias.tsv`
    Strongjai) a TAHOT (Károli-kulcs, az MT↔Károli térképpel) és a Macula (MT) szerint a hivatkozott versben és ±1 szomszédjában
    sem áll. Találat: `<Strong> <Könyv fej:vers>` (Strongonként és helyenként egy; a szakasz nem része a kulcsnak). FIGYELMEZTETŐ mérés: nem bizonyítja, hogy a hivatkozás
    hibás (a szócikk idézhet rokon alakot vagy más Strongot); az alap a K54/E51 pontosság- és teljességméréséhez."""
    m, biz, alias = _konyvfeloldas_adat(gy)
    ki = set()
    for (st, _sz), szoveg in bdb_hu(gy).items():
        sn = m.strong_szam(st)
        if sn is None:
            continue
        strongok = {sn} | alias.get(sn, set())
        for k, c, v in bdb_hivatkozasok(szoveg, m.OSZ_SET):
            if biz.letezik(k, c, v) and not any(biz.talal(s, k, c, v) for s in strongok):
                ki.add('%s %s %d:%d' % (st, k, c, v))
    return sorted(ki)


def bdb_hivatkozas_kuszobos_lapok(gy, talalatok):
    """A találatokból a hat (küszöböt elért, `adat/lap_kuszob.tsv`) lap szócikkeire eső rész: a lap szövegében (`lexikon/<ID>_TUDOMANYOS.md`)
    álló Strongok. Tájékoztató sor, nem része a fő számnak."""
    ut = os.path.join(gy, 'adat', 'lap_kuszob.tsv')
    if not os.path.isfile(ut):
        return {}
    ki = {}
    sorok = [s for s in tsv(ut) if s and not s[0].startswith('#')]
    for s in sorok[1:]:
        if len(s) < 3 or s[2] != 'igen':
            continue
        lap = os.path.join(gy, 'lexikon', s[0] + '_TUDOMANYOS.md')
        if not os.path.isfile(lap):
            continue
        szoveg = open(lap, encoding='utf-8').read()
        strongok = {'H%04d' % int(x) for x in re.findall(r'\bH0*(\d{1,4})[A-Za-z]?\b', szoveg)}
        ki[s[0]] = sum(1 for t in talalatok if t.split(' ', 1)[0] in strongok)
    return ki


def ok_bdb_hivatkozas_strong_nincs(gy):
    return bdb_hivatkozas_strong_nincs(gy)


def _bdb_folytatas(gy):
    """(a szakasztábla sorai, a K1 listája) a közös szabály moduljával (`bdb_folytatas.py`, F241-KI23.21)."""
    sys.path.insert(0, os.path.join(ITT, 'eszkozok'))
    import bdb_folytatas as FOLY
    s = tsv(os.path.join(gy, 'adat', 'bdb_szakaszok.tsv'))
    return FOLY, [dict(zip(s[0], x)) for x in s[1:]], FOLY.lista_olvas(gy)


def ok_bdb_hamis_szakasz(gy):
    """Jelöletlen hamis szakaszhatár a BDB szakasztáblájában: a sor az előző sor zárójelének vagy hivatkozásának közepén kezdődik
    (a nyers forrás ott bekezdést tör), és nincs `folytatas` jele. A tanú nélküli és a nem egyértelmű sor a nyitott listán áll."""
    FOLY, sorok, lista = _bdb_folytatas(gy)
    nyitott = {(x['strong'], x['sorszam']) for x in lista if x['allapot'] == FOLY.NYITOTT}
    return ['%s %s' % (r['strong'], r['sorszam']) for cs in FOLY.strongonkent(sorok).values() for r, b, _e in FOLY.bizonyitekok(cs)
            if b and not FOLY.folytatas_e(r) and (r['strong'], r['sorszam']) not in nyitott]


def nyitott_bdb_hamis_szakasz(gy):
    """A név szerint nyitott sorok: a tanú nélküli, a tanúval ellentmondó és a vegyes folytatás."""
    FOLY, _sorok, lista = _bdb_folytatas(gy)
    return ['%s %s: %s' % (x['strong'], x['sorszam'], x['ok']) for x in lista if x['allapot'] == FOLY.NYITOTT]


OKOK = collections.OrderedDict([
    ('BDB-KONYVFELOLDAS', ok_bdb_konyvfeloldas),
    ('THAYER-FORRAS-OCR', ok_thayer_forras_ocr),
    ('THAYER-NEVALAK-ANGOL', ok_thayer_nevalak_angol),
    ('THAYER-ZAROJEL-SZETES', ok_thayer_zarojel_szetes),
    ('THAYER-SZORA', ok_thayer_szora),
    ('THAYER-IDEZOJEL-ANGOL', ok_thayer_idezojel_angol),
    ('THAYER-TSV-SZOVEGVESZTES', ok_thayer_tsv_szovegvesztes),
    ('THAYER-MODULCIMKE-SZOVEG', ok_thayer_modulcimke_szoveg),
    ('BDB-ROVIDITES-NYERS', ok_bdb_rovidites_nyers),
    ('LSJ-PERSEUS-ATIRAS', ok_lsj_perseus_atiras),
    ('BDB-ZAROJEL', ok_bdb_zarojel),
    ('SECE-HEBER-BETUCSERE', ok_sece_heber_betucsere),
    ('KAROLI-SZOTARI-ALAK', ok_karoli_szotari_alak),
    ('BDB-HIVATKOZAS-STRONG-NINCS', ok_bdb_hivatkozas_strong_nincs),
    ('BDB-HAMIS-SZAKASZ', ok_bdb_hamis_szakasz),
])


KIVETEL_TABLA = os.path.join('adat', 'hibaok_kivetel.tsv')


def kivetelek(gy, ok_id, igazolt=True):
    """A kivétellista (`adat/hibaok_kivetel.tsv`, SEMA 2.93) kulcsai az adott okra (a számláló találat-azonosítójával pontosan
    egyezők). `igazolt=True`: csak az igazolt `forras-egyedi` sorok (`osztaly`, kitöltött `besorolta`), ezek kerülnek ki a fő
    értékből külön számként; `igazolt=False`: a többi, besorolatlan sor, amely a fő értékben marad (KI16-K; a szerkesztő,
    2026-12-22: „Szerintem ez a cél megkerülése.”: a kivétel nem nulláz). Hiányzó tábla: nincs kivétel."""
    ut = os.path.join(gy, KIVETEL_TABLA)
    if not os.path.isfile(ut):
        return set()
    sorok = tsv(ut)
    if not sorok:
        return set()
    fej = sorok[0]
    ki = set()
    for s in sorok[1:]:
        d = dict(zip(fej, s))
        jo = d.get('osztaly', '') == 'forras-egyedi' and d.get('besorolta', '').strip() not in ('', '-')
        if d.get('ok_id') == ok_id and 'kulcs' in d and jo == igazolt:
            ki.add(d['kulcs'])
    return ki


def kivetel_szetvalaszt(talalat, kulcsok):
    """(fő találatok, kivételes találatok, elavult kivételkulcsok): a kivételes találat azonosítója pontosan egyezik egy
    kivételkulccsal; az elavult kulcshoz nincs találat."""
    fo = [t for t in talalat if t not in kulcsok]
    kivett = [t for t in talalat if t in kulcsok]
    elavult = sorted(set(kulcsok) - set(talalat))
    return fo, kivett, elavult


# Okok, amelyeknek a hibán kívül név szerinti nyitott tételük is van (nem hiba, nem nulla; DT-F241tma).
NYITOTT = {'SECE-HEBER-BETUCSERE': nyitott_sece_heber_betucsere, 'BDB-KONYVFELOLDAS': nyitott_bdb_konyvfeloldas,
           'THAYER-FORRAS-OCR': nyitott_thayer_forras_ocr, 'BDB-HAMIS-SZAKASZ': nyitott_bdb_hamis_szakasz}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ok', choices=list(OKOK))
    ap.add_argument('--gyoker', default=ITT)
    ap.add_argument('--peldak', type=int, default=0)
    ap.add_argument('--lista', action='store_true')
    ap.add_argument('--teljes', action='store_true', help='KAROLI-SZOTARI-ALAK: a ragvizsgálat is a teljes táblán fut')
    a = ap.parse_args()
    if a.teljes and a.ok != 'KAROLI-SZOTARI-ALAK':
        ap.error('A --teljes kapcsolóhoz a --ok KAROLI-SZOTARI-ALAK szükséges.')
    if a.lista or not a.ok:
        for k, f in OKOK.items():
            print('%s\t%s' % (k, ' '.join(f.__doc__.split())))
        return 0
    gy = os.path.abspath(a.gyoker)
    nyers = ok_karoli_szotari_alak(gy, teljes=True) if a.teljes else OKOK[a.ok](gy)
    talalat, kivett, elavult = kivetel_szetvalaszt(nyers, kivetelek(gy, a.ok))
    besorolatlan_kulcsok = kivetelek(gy, a.ok, igazolt=False)
    _fo, besorolatlan, elavult_b = kivetel_szetvalaszt(nyers, besorolatlan_kulcsok)
    elavult = sorted(set(elavult) | set(elavult_b))
    for t in talalat[:a.peldak]:
        print('  ' + t)
    # A kivételes és az elavult sor a záró szám ELŐTT áll: a `folt_kapu.py --futtat` az utolsó egész számot olvassa.
    print('kivétel (adat/hibaok_kivetel.tsv): %d' % len(kivett))
    print('besorolatlan kivétel (a fő értékben marad): %d' % len(besorolatlan))
    if elavult:
        print('elavult kivétel: %d' % len(elavult))
        for k in elavult[:a.peldak]:
            print('  ' + k)
    if a.ok == 'BDB-HIVATKOZAS-STRONG-NINCS':
        for lap, n in bdb_hivatkozas_kuszobos_lapok(gy, talalat).items():
            print('  küszöbös lap %s: %d találat (a lap Strongjain)' % (lap, n))
    if a.ok in NYITOTT:
        nyitott = NYITOTT[a.ok](os.path.abspath(a.gyoker))
        for t in nyitott:
            print('  nyitott: ' + t)
        print('%s nyitott: %d' % (a.ok, len(nyitott)))
    print('%s: %d' % (a.ok, len(talalat)))
    print(len(talalat))
    return 0


if __name__ == '__main__':
    sys.exit(main())
