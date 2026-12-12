#!/usr/bin/env python3
"""folt_szamlalo.py -- a D19 javítósorainak okszámlálói (F294, E49; F241 D19 gazda 9).

Egy ok egy mérés a TELJES adaton, nem csak a három próbalapon: a BDB magyar szakaszszövegén (`adat/bdb_szakasz_hu.tsv`),
a Thayer magyar szakaszszövegén (`adat/forditasok.tsv`, Thayer, `sz<n>`), a SECE görög kötetén × a Macula héber kötetein,
ill. minden motívum Károli-szaván (`adat/elofordulasok.tsv`). A szótári szövegen a B78 javítótábla
(`adat/szotar_hu_javitas.tsv`) cseréivel mér, ugyanúgy, ahogy a lapgenerátor (`lapgen.bemenet.szotar_javitas`): a
javítósorral javított, de a forrásban álló hibát a javítás utáni kimeneten méri (SEMA 2.88 `utana`).

A kód ebből a repóból fut, az adatot a `--gyoker` adja: az `elotte` érték a main fáján (a D19 előtt), az `utana` a
fej-állapoton mérve. Az utolsó kiírt egész szám a mért érték (a `folt_kapu.py --futtat` ezt olvassa).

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
HEBER_RX = re.compile(r'[א-ת][֑-ׇא-ת]*')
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
    """{(strong, 'sz<n>'): magyar szöveg a B78 cseréivel} (a `forditasok.tsv` Thayer `sz<n>` sorai)."""
    jav = b78(gy)
    sorok = tsv(os.path.join(gy, 'adat', 'forditasok.tsv'))
    fej = sorok[0]
    ki = {}
    for s in sorok[1:]:
        r = dict(zip(fej, s))
        if r.get('szotar') != 'Thayer' or not re.match(r'^sz\d+$', r.get('jelentes_szam', '')):
            continue
        st = r['strong'] if re.match(r'^G\d{4}$', r['strong']) else 'G%04d' % int(r['strong'][1:])
        ki[(st, r['jelentes_szam'])] = javit(jav, ('Thayer', st, r['jelentes_szam']), r.get('forditas_hu') or '')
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


def ok_bdb_konyvfeloldas(gy):
    """Az F46 könyvfeloldási naplójának nem `csere` sorai (a javaslat a forrásba nem került át), amelyek hibás
    hivatkozása a Strong magyar BDB-szövegében a javítás után is áll."""
    f46 = _f46()
    hu = collections.defaultdict(list)
    for (st, _sz), szoveg in bdb_hu(gy).items():
        hu[st].append(szoveg)
    naplo = tsv(os.path.join(gy, 'naplok', 'BDB_KONYVFELOLDAS_csere.tsv'))
    fej = naplo[0]
    ki = []
    for s in naplo[1:]:
        r = dict(zip(fej, s))
        d = r.get('dt_f46', '')
        if d.startswith('csere') or 'elvetve' in d:
            continue
        fo = f46.hu_hiv(r.get('forras_alak', ''))
        if not fo:
            continue
        rx = re.compile(r'(?<![\w:])' + re.escape('%s %d:%d' % fo) + r'(?![\d])')
        if any(rx.search(x) for x in hu.get(r['strong'], ())):
            ki.append('%s %s' % (r['strong'], r['forras_alak']))
    return ki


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


def ok_thayer_forras_ocr(gy):
    """A digitális Thayer-forrás OCR- és írásirány-hibája, amely a magyar szövegbe is átment: héber szó, amely a Macula
    héber szóalakjai és lemmái között nem áll (כְּלָלָה a קְלָלָה helyett); két szomszédos héber szó fordított sorrendben
    (a Macula a fordított párt ismeri, az állót nem: „יְהוָה בְּשֵׁם קָרָא”); német szó „fl” helyett „fi”-vel
    („Verfiuchung”)."""
    alakok, parok = _macula_heber(gy)
    ki = []
    for k, hu in thayer_hu(gy).items():
        tok = [massalhangzo(t) for t in _heber_tokenek(hu)]
        for t in tok:
            if len(t) > 2 and t not in alakok and not (t[0] in '\u05d5\u05d4\u05d1\u05db\u05dc\u05de\u05e9' and t[1:] in alakok):
                ki.append('%s %s: ismeretlen %s' % (k[0], k[1], t))
        for x, y in zip(tok, tok[1:]):
            if (y, x) in parok and (x, y) not in parok:
                ki.append('%s %s: fordított %s %s' % (k[0], k[1], x, y))
        for m in re.finditer(r'német ([^)]*)', hu):
            for t in re.findall(r'[A-ZÄÖÜ][a-zäöüß]*fi[uü][a-zäöüß]*', m.group(1)):
                ki.append('%s %s: %s' % (k[0], k[1], t))
    return ki


NEVEK = ('Aeschylus', 'Euripides', 'Sophocles', 'Herodotus', 'Thucydides', 'Xenophon', 'Plutarch', 'Aristotle',
         'Homer', 'Polybius', 'Diodorus', 'Lucian', 'Strabo', 'Pindar', 'Hesiod', 'Isocrates', 'Demosthenes',
         'Aristophanes', 'Theophrastus', 'Aelian', 'Epictetus')


def ok_thayer_nevalak_angol(gy):
    """Görög vagy zsidó szerző angol névalakja a Thayer magyar szövegében (a magyar alak helyett: Aeschylus →
    Aiszkhülosz)."""
    rx = re.compile(r'\b(%s)\b' % '|'.join(NEVEK))
    return ['%s %s: %s' % (k[0], k[1], m.group(1)) for k, hu in thayer_hu(gy).items() for m in rx.finditer(hu)]


def ok_thayer_zarojel_szetes(gy):
    """Szétesett zárójel vagy hivatkozásjel a Thayer magyar szövegében: belül szóközzel nyitott-zárt zárójel
    („( Bölcs 3:13 )”) vagy a forrás „>” jele írásjel előtt."""
    rx = re.compile(r'\( [^()]{1,80} \)|>[;,.]')
    return ['%s %s: %s' % (k[0], k[1], m.group(0)) for k, hu in thayer_hu(gy).items() for m in rx.finditer(hu)]


def ok_thayer_szora(gy):
    """Jelöltminta: Thayer Septuaginta-megfelelésben „for” → „szóra”.

    Ez a minta nem bizonyít önmagában fordítási hibát; a találatokat
    mondatszerkezet szerint kell ellenőrizni.
    """
    rx = re.compile(r'(Septuaginta|LXX)[^.;]{0,80}? szóra[;,.]')
    return ['%s %s: %s' % (k[0], k[1], m.group(0)[-40:]) for k, hu in thayer_hu(gy).items() for m in rx.finditer(hu)]


def ok_thayer_idezojel_angol(gy):
    """Az angol forrás egyszeres idézőjele a Thayer magyar szövegében („'a mélység'”), a magyar „…” helyett."""
    rx = re.compile(r"(?<![\w’'])'[^'\n]{2,60}'(?![\w])")
    return ['%s %s: %s' % (k[0], k[1], m.group(0)) for k, hu in thayer_hu(gy).items() for m in rx.finditer(hu)]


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
    """A SECE-javítótábla (`adat/sece_javitas.tsv`, B82, SEMA 2.93): {(Strong, a forrás alakja): a javított alak}.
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


def sece_betucsere_jeloltek(gy):
    """A SECE-HEBER-BETUCSERE jelöltjei rétegenként: (jelölt, kizárás oka vagy None) párok. Rétegek (a mintavétel,
    `naplok/F241_D20_team_jegyzetek/sece_betucsere/minta.tsv`; az integrátor döntése, 2026-12-12):
    S1 — a Macula-alak maga is a SECE-lista eleme: külön listatétel, nem betűcsere (mintán 12/12 nem_hiba);
    VALTOZAT — ו/י vagy ת/ה, a teljes Maculán igazolt helyesírási változat (`sece_valtozat`);
    NEM_HIBA, NYITOTT — az ítélettábla (`adat/sece_betucsere_itelet.tsv`, SEMA 2.94; DT-F241tm1) `nem_hiba`, ill.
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
            for masik in sorted(gorog_lemmak[s[0]]):
                if len(masik) == len(l) and sum(1 for a, b in zip(masik, l) if a != b) == 1:
                    if masik in lista:
                        ok = 'S1'
                    elif sece_valtozat(l, masik, lemma_strong):
                        ok = 'VALTOZAT'
                    else:
                        ok = {'nem_hiba': 'NEM_HIBA', 'nem_eldontheto': 'NYITOTT'}.get(
                            (itelet.get((s[0], nyers, masik)) or ('',))[0])
                    ki.append(('%s: %s ~ %s' % (s[0], nyers, masik), ok))  # nyers: az ítélettábla kulcsa
                    break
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
    Maculán igazolt ו/י, ת/ה helyesírási változat, és az ítélettábla `nem_hiba` sora; a `nem_eldontheto` sor nem hiba
    és nem is nulla: a `nyitott` sorban áll (`nyitott_sece_heber_betucsere`)."""
    return [j for j, ok in sece_betucsere_jeloltek(gy) if ok is None]


RAG_RX = re.compile(r'(nyal|nyel|nnal|nnel|val|vel|ban|ben|nak|nek|ról|ről|hoz|hez|höz|tól|től)$')


def ok_karoli_szotari_alak(gy):
    """A Károli-szótövező (`eszkozok/szoto/hibrid.py`) a motívumok Károli-szavai közül a ragozott alakot nem a szótári
    alakra viszi: a tő ragot visel („ragadománynyal” → „ragadománnyal”). Mit nem lát: a hibás, de ragtalan igetőt
    („elveszessek” → „elvész” az „elveszt” helyett)."""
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
        sorok = tsv(os.path.join(gy, 'adat', 'elofordulasok.tsv'))
        fej = sorok[0]
        i_k = fej.index('karoli_szo')
        alakok = set()
        for s in sorok[1:]:
            if len(s) > i_k:
                alakok.update(w.lower() for w in re.findall(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]+', s[i_k]))
        ki = ['%s → %s' % (a, h.to(a)) for a in sorted(alakok) if len(a) > 5 and RAG_RX.search(h.to(a))]
    finally:
        os.chdir(cwd)
        sys.path[:] = regi
    return ki


OKOK = collections.OrderedDict([
    ('BDB-KONYVFELOLDAS', ok_bdb_konyvfeloldas),
    ('THAYER-FORRAS-OCR', ok_thayer_forras_ocr),
    ('THAYER-NEVALAK-ANGOL', ok_thayer_nevalak_angol),
    ('THAYER-ZAROJEL-SZETES', ok_thayer_zarojel_szetes),
    ('THAYER-SZORA', ok_thayer_szora),
    ('THAYER-IDEZOJEL-ANGOL', ok_thayer_idezojel_angol),
    ('BDB-ROVIDITES-NYERS', ok_bdb_rovidites_nyers),
    ('BDB-ZAROJEL', ok_bdb_zarojel),
    ('SECE-HEBER-BETUCSERE', ok_sece_heber_betucsere),
    ('KAROLI-SZOTARI-ALAK', ok_karoli_szotari_alak),
])


# Okok, amelyeknek a hibán kívül név szerinti nyitott tételük is van (nem hiba, nem nulla; DT-F241tm1).
NYITOTT = {'SECE-HEBER-BETUCSERE': nyitott_sece_heber_betucsere}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ok', choices=list(OKOK))
    ap.add_argument('--gyoker', default=ITT)
    ap.add_argument('--peldak', type=int, default=0)
    ap.add_argument('--lista', action='store_true')
    a = ap.parse_args()
    if a.lista or not a.ok:
        for k, f in OKOK.items():
            print('%s\t%s' % (k, ' '.join(f.__doc__.split())))
        return 0
    talalat = OKOK[a.ok](os.path.abspath(a.gyoker))
    for t in talalat[:a.peldak]:
        print('  ' + t)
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
