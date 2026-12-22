#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thayer_belso.py -- F241 KI22.1: a hat Thayer-belső jel (`THAYER-OCR`) a teljes Thayer-szakaszanyagon.

A bíró mindig szerkesztett adat (TAGNT, Macula, LXX, LSJ, SBLGNT); a szkennelt szöveg (Sefaria,
Thayer.lexicon) nem. A jelek a tervező lekérdezéseit követik (KI22_1_tervezoi_kod); a zárójel a
`nyersjel_meres.py` szabálya, a héber alak a `folt_szamlalo.py` `thayer_ocr_jeloltek` szabálya (importtal).

Jelek: usz_hiv_szo_nincs, nem_usz_hiv/<alosztály>, gorog_ismeretlen, kieso_elem/<minta>, zarojel_paratlan,
filemon_filippi, heber_alak/<típus>. Minden találat `jelolt`, kivéve amit ítélettábla lezárt vagy a
`szabaly_besorolas` `besorolt` állapotba tett (a sor megmarad).

A tiszta függvények (`hivatkozas_osztaly`, `gorog_tokenek`, `gorog_ismeretlen`, `kieso_talalatok`,
`zarojel_paratlan`, `filemon_jelolt`, `heber_alak_allapot`) kis, mesterséges bemeneten is próbálhatók.
"""
import collections
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

OK_ID = 'THAYER-OCR'

# A görög szó: legalább 2 betűs görög futam (tervező plan_4).
GOROG_RX = re.compile('[\u0370-\u03ff\u1f00-\u1ffc]{2,}')
MIN_HOSSZ = 3
# A bíró-fájlok NFC-je a teljes szövegen lassú (~50 s): előbb a görög betűs és kombináló jeles nyers futamok, majd
# futamonként NFC és a `GOROG_RX` -- ugyanaz a halmaz (a kompozíció csak ilyen futamon belül történhet).
_NYERS_FUTAM = re.compile('[\u0300-\u036f\u0370-\u03ff\u1f00-\u1fff\u2126]{2,}')

# Kieső elem a Thayer angol szakaszszövegében (plan_3; sorrend: az első öt minta).
KIESO_MINTAK = (
    ('ures_zarojel', re.compile(r'\(\s*\)')),
    ('vesszo_pontosvesszo', re.compile(r',\s*;')),
    ('cf_zaro', re.compile(r'\bcf\.\s*\)')),
    ('cf_irasjel', re.compile(r'\bcf\.\s*[;,]')),
    ('ket_vesszo', re.compile(r',\s*,')),
)

# Görög bíró-források (plan_4). TBESG: a tervező mintája `TBESG*.tsv`, ilyen fájl nincs (a TBESG .txt).
GOROG_FORRASOK = ('TAGNT_kivonat.tsv', 'Macula_gorog.tsv', 'LSJ_teljes.tsv', 'SBLGNT_apparatus.tsv',
                  'TAGNT_valtozatok.tsv')


def gorog_norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if not unicodedata.combining(c)).replace('ς', 'σ')


def gorog_tokenek(szoveg):
    """(eredeti, normalizált) görög szavak, a normalizált alak legalább 3 betű."""
    ki = []
    for x in GOROG_RX.findall(unicodedata.normalize('NFC', szoveg)):
        n = gorog_norm(x)
        if len(n) >= MIN_HOSSZ:
            ki.append((x, n))
    return ki


def gorog_ismeretlen(szoveg, ismert):
    """A szöveg azon görög szavai, amelyek normalizált alakja nincs az `ismert` halmazban."""
    return [(x, n) for x, n in gorog_tokenek(szoveg) if n not in ismert]


def kieso_talalatok(szoveg):
    """(minta neve, kezdőhely, találat) a kieső elem mintáira."""
    return [(nev, m.start(), m.group(0)) for nev, rx in KIESO_MINTAK for m in rx.finditer(szoveg)]


def zarojel_paratlan(szoveg):
    """A nyersjel_meres.py zárójelszabálya (a lapgen kapuja), importtal."""
    import nyersjel_meres
    return not nyersjel_meres._paros_e(szoveg)


def filemon_jelolt(r):
    return 'filemon_atkulcs' in r.get('proveniencia', '')


def heber_alak_allapot(ok):
    return {'NEM_HIBA': 'nem_hiba', 'NYITOTT': 'nyitott'}.get(ok, 'jelolt')


def hivatkozas_osztaly(r, ts, lemmak, lxx, usz_konyvek):
    """Egy `thayer_vers_jelentes.tsv` sor osztálya: 'igazolt' | 'usz_hiv_szo_nincs' |
    'nem_usz_hiv/osz_lxx_ott|osz_lxx_nincs_ott|osz_lxx_nem_merheto|apokrif|karoli_szam_nincs_szo_ott|
    karoli_szam_nincs_szo_nincs|karoli_hely_nincs|usz_vers_nincs_tagnt'. A `karoli_szam_nincs_*`: a Károli számozásában nincs ilyen
    sorszám, de a TAGNT-ban a forrás szerinti vers áll (pl. Róm 8:39), és a szó ott van / nincs ott; a `karoli_hely_nincs`:
    a hely egyik táblában sem áll ezen a számon (számozási eltérés vagy hibás hivatkozás, a jel nem dönti el).
    `ts`: {vers: {Strong}} (TAGNT); `lemmak`: {Strong: {normalizált szótő}}; `lxx`: {Károli-vers: (Strong-számok,
    normalizált szótövek)}; `usz_konyvek`: az újszövetségi könyvrövidítések."""
    v = r.get('karoli_vers', '')
    st = r['strong']
    if st in ts.get(v, ()):
        return 'igazolt'
    if v in ts:
        return 'usz_hiv_szo_nincs'
    if 'nem_bibliai' in r.get('proveniencia', ''):
        return 'nem_usz_hiv/apokrif'
    if not v:
        forras_vers = '%s %s:%s' % (r.get('konyv', ''), r.get('fejezet', ''), r.get('vers', ''))
        if forras_vers in ts:
            return 'nem_usz_hiv/karoli_szam_nincs_szo_' + ('ott' if st in ts[forras_vers] else 'nincs')
        return 'nem_usz_hiv/karoli_hely_nincs'
    if r.get('konyv') in usz_konyvek:
        return 'nem_usz_hiv/usz_vers_nincs_tagnt'
    l = lxx.get(v)
    if not l:
        return 'nem_usz_hiv/osz_lxx_nem_merheto'
    strongok, tovek = l
    if int(st[1:]) in strongok or lemmak.get(st, set()) & tovek:
        return 'nem_usz_hiv/osz_lxx_ott'
    return 'nem_usz_hiv/osz_lxx_nincs_ott'


# Szabály szerinti besorolás (F241 KI23.14, D61). A sor nem törlődik: `besorolt` állapotot és a `tanu` mezőben a
# szabály nevét kapja. A mért pontosság: naplok/THAYER_BELSO_meres/SZABALY_naplo.md. A szomszéd vers kb. fele véletlen,
# ezért az csak megjegyzés, az állapot `jelolt` marad. Görög alakra nincs szabály.
# A `strong_nincs_tagnt` csak akkor sorol be, ha a címszó a hivatkozott versben lemmaként vagy szóalakként áll; egyik
# szabály sem sorol be, ha a szakaszban a hely verse egy „Macc”/„Esdr” sorszámával olvadt egybe („15:2 Macc. 7:9”).
SZABALYOK_BESOROL = ('lxx_igazolt', 'zsoltar_szamozas', 'strong_nincs_tagnt')
SZABALY_JELOL = 'szomszed_vers'
SZABALY_OLVADT = 'konyvszam_olvadt'
SZABALY_CIMSZO_NINCS = 'strong_nincs_tagnt_cimszo_nincs'
JELOLO_SZABALYOK = (SZABALY_JELOL, SZABALY_OLVADT, SZABALY_CIMSZO_NINCS)


def konyvszam_olvadt(hely, szoveg):
    """Igaz, ha a szakaszban a hely fejezet:verse után elválasztó nélkül „Macc” vagy „Esdr” áll (az „1 Macc.” egyese
    versszám lett)."""
    m = re.search(r' (\d+):(\d+)$', hely)
    return bool(m) and re.search(r'(?<!\d)%s:%s\s*(?:Macc|Esdr)' % m.groups(), szoveg) is not None


def cimszo(szoveg):
    """A címsor görög címszavának normalizált alakjai: az első szó, és több szónál az egybeírt alak."""
    szavak = [gorog_norm(x) for x in GOROG_RX.findall(unicodedata.normalize('NFC', szoveg))]
    return {szavak[0], ''.join(szavak)} if szavak else set()


def tagnt_szavak(tar, gy):
    """{vers: {normalizált lemma(részek) és szóalak}} a TAGNT_kivonat-ból."""
    ki = collections.defaultdict(set)
    for r in _sorok(tar, _konk(gy, 'TAGNT_kivonat.tsv'))[1:]:
        if len(r) > 4:
            for x in [r[2]] + re.split(r'[+,]', r[4]):
                ki[r[0]].update(gorog_norm(w) for w in GOROG_RX.findall(unicodedata.normalize('NFC', x)))
    return ki


def _eltol(vers, fejezet, v):
    m = re.match(r'(.+) (\d+):(\d+)$', vers)
    return '%s %d:%d' % (m.group(1), int(m.group(2)) + fejezet, int(m.group(3)) + v) if m else ''


def _lxx_ben(vers, strong, lemmak, lxx):
    l = lxx.get(vers)
    return bool(l) and (int(strong[1:]) in l[0] or bool(lemmak.get(strong, set()) & l[1]))


def szabaly_besorolas(osztaly, strong, hely, ts, tagnt_strongok, lemmak, lxx, cim=frozenset(), szavak=None,
                      szoveg=''):
    """(állapot, szabálynév vagy ''). `tagnt_strongok`: a TAGNT-ben bárhol álló Strong-számok halmaza; `cim`: a
    szócikk címszavának alakjai; `szavak`: a `tagnt_szavak` eredménye; `szoveg`: a hivatkozó szakasz szövege."""
    if konyvszam_olvadt(hely, szoveg):
        return 'jelolt', SZABALY_OLVADT
    if osztaly == 'nem_usz_hiv/osz_lxx_ott':
        return 'besorolt', 'lxx_igazolt'
    if osztaly == 'nem_usz_hiv/osz_lxx_nincs_ott' and hely.startswith('Zsolt ') and _lxx_ben(
            _eltol(hely, 1, 0), strong, lemmak, lxx):
        return 'besorolt', 'zsoltar_szamozas'
    if osztaly == 'usz_hiv_szo_nincs':
        if strong not in tagnt_strongok:
            if cim & (szavak or {}).get(hely, set()):
                return 'besorolt', 'strong_nincs_tagnt'
            return 'jelolt', SZABALY_CIMSZO_NINCS
        if any(strong in ts.get(_eltol(hely, 0, d), ()) for d in (-1, 1)):
            return 'jelolt', SZABALY_JELOL
    return 'jelolt', ''


# --- beolvasás -----------------------------------------------------------------------------------------------------
def _sorok(tar, ut):
    """A TSV nem megjegyzés, nem üres sorai (lista), a gyorsítótárazott bájtokból."""
    szoveg = tar.bajt(ut).decode('utf-8-sig')
    ki = []
    for x in szoveg.split('\n'):
        x = x.rstrip('\r')
        if x and not x.startswith('#'):
            ki.append(x.split('\t'))
    return ki


def _szotarak(tar, ut):
    s = _sorok(tar, ut)
    return [dict(zip(s[0], r)) for r in s[1:]]


def _konk(gy, *reszek):
    return os.path.join(gy, 'konkordancia', *reszek)


def lxx_fajlok(gy):
    d = _konk(gy, 'LXX_OS')
    return [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith('.tsv')]


def ismert_gorog(tar, gy):
    """A bíró-források görög szavainak normalizált halmaza (a fájlok teljes szövegéből, plan_4)."""
    nyers = set()
    for ut in [_konk(gy, f) for f in GOROG_FORRASOK] + lxx_fajlok(gy):
        nyers.update(_NYERS_FUTAM.findall(tar.bajt(ut).decode('utf-8-sig')))
    szavak = set()
    for x in nyers:
        szavak.update(GOROG_RX.findall(unicodedata.normalize('NFC', x)))
    return {gorog_norm(x) for x in szavak}


def tagnt_adatok(tar, gy):
    """({vers: {Strong}}, {Strong: {normalizált szótő}}) a TAGNT_kivonat-ból."""
    ts, lemmak = collections.defaultdict(set), collections.defaultdict(set)
    s = _sorok(tar, _konk(gy, 'TAGNT_kivonat.tsv'))
    for r in s[1:]:
        for q in re.findall(r'G(\d{4})', r[1]):
            ts[r[0]].add('G' + q)
            if len(r) > 4 and r[4]:
                lemmak['G' + q].add(gorog_norm(r[4]))
    return ts, lemmak


def lxx_index(tar, gy):
    """{Károli-vers: ({Strong-szám}, {normalizált szótő})} a teljes LXX_OS kivonatból (minden szövegváltozat)."""
    ki = {}
    for ut in lxx_fajlok(gy):
        fej = None
        for x in tar.bajt(ut).decode('utf-8-sig').split('\n'):
            x = x.rstrip('\r')
            if not x or x[0] == '#':
                continue
            if fej is None:
                fej = x.split('\t')
                if not {'igehely_karoli', 'lemma', 'strong'} <= set(fej):
                    break
                iv, il, ist = fej.index('igehely_karoli'), fej.index('lemma'), fej.index('strong')
                continue
            r = x.split('\t', ist + 1)       # a proveniencia-oszlopokat nem kell bontani
            if len(r) <= ist or not r[iv]:
                continue
            e = ki.get(r[iv])
            if e is None:
                e = ki[r[iv]] = (set(), set())
            if r[ist].isdigit():
                e[0].add(int(r[ist]))
            e[1].add(r[il])
    nmemo = {}

    def n(x):
        v = nmemo.get(x)
        if v is None:
            v = nmemo[x] = gorog_norm(x)
        return v
    return {k: (a, {n(x) for x in b}) for k, (a, b) in ki.items()}


def usz_konyvek(tar, gy):
    s = _sorok(tar, _konk(gy, 'Konyv_normalizalo_tabla.tsv'))
    i = s[0].index('Magyar rövidítés')
    return {r[i] for r in s[40:]}


def szakaszok(tar, gy):
    return _szotarak(tar, os.path.join(gy, 'adat', 'thayer_szakaszok.tsv'))


def vers_hivatkozasok(tar, gy):
    return _szotarak(tar, os.path.join(gy, 'adat', 'thayer_vers_jelentes.tsv'))


def _sor(jel, strong, szakasz, kulcs, alak, hely, allapot, biro, tanu):
    return {'ok_id': OK_ID, 'jel': jel, 'szotar': 'Thayer', 'strong': strong, 'szakasz': szakasz, 'kulcs': kulcs,
            'alak': alak, 'hely': hely, 'allapot': allapot, 'biro': biro, 'tanu': tanu}


def egyedi_kulcsok(sorok):
    """Az ismétlődő `kulcs` második és további sora ` (2)`, ` (3)` utótagot kap, hogy az ítélettábla soronként kötődjön."""
    latott = collections.Counter()
    for s in sorok:
        latott[s['kulcs']] += 1
        if latott[s['kulcs']] > 1:
            s['kulcs'] += ' (%d)' % latott[s['kulcs']]


def meres(tar, gy, folt):
    """(sorok, extra): a hat jel teljes mérése. `folt` a betöltött `folt_szamlalo` modul (memoizált olvasókkal).
    `extra`: a jelekhez tartozó kísérő számok (igazolt hivatkozás, görög szavak száma, Filemon magyar szöveg)."""
    import nyersjel_meres
    ki, extra = [], {}
    ts, lemmak = tagnt_adatok(tar, gy)
    lxx = lxx_index(tar, gy)
    usz = usz_konyvek(tar, gy)
    vt = vers_hivatkozasok(tar, gy)

    tagnt_strongok = set().union(*ts.values()) if ts else set()
    szavak = tagnt_szavak(tar, gy)
    zsz = szakaszok(tar, gy)
    szovegek = {(r['strong'], r['sorszam']): r['szoveg'] for r in zsz}
    cimek = collections.defaultdict(set)         # egy szócikknek több címsora is lehet (G2504: κἀγώ, κἀμέ, κἀμοί)
    for r in zsz:
        if r['utvonal'] == 'cim':
            cimek[r['strong']] |= cimszo(r['szoveg'])
    igazolt = 0
    for r in vt:
        o = hivatkozas_osztaly(r, ts, lemmak, lxx, usz)
        if o == 'igazolt':
            igazolt += 1
            continue
        hely = r['karoli_vers'] or '%s %s:%s' % (r['konyv'], r['fejezet'], r['vers'])
        kulcs = '%s sz%s #%s %s' % (r['strong'], r['szakasz'], r['sorszam'], hely)
        tanu = 'TAGNT: %d Strong a versben' % len(ts[r['karoli_vers']]) if r['karoli_vers'] in ts else ''
        allapot, nev = szabaly_besorolas(o, r['strong'], hely, ts, tagnt_strongok, lemmak, lxx, cimek.get(r['strong'], set()),
                                      szavak, szovegek.get((r['strong'], r['szakasz']), ''))
        if nev:
            tanu = '; '.join(x for x in (tanu, 'szabaly: ' + nev) if x)
        ki.append(_sor(o, r['strong'], 'sz' + r['szakasz'], kulcs, hely, hely, allapot,
                       'TAGNT_kivonat' if o == 'usz_hiv_szo_nincs' else 'TAGNT_kivonat+LXX_OS', tanu))
    extra['hivatkozas_osszes'] = len(vt)
    extra['hivatkozas_igazolt'] = igazolt

    ismert = ismert_gorog(tar, gy)
    extra['ismert_gorog_alak'] = len(ismert)
    ossz = 0
    for r in zsz:
        sz = 'sz' + r['sorszam']
        tok = gorog_tokenek(r['szoveg'])
        ossz += len(tok)
        for i, (x, n) in enumerate(tok, 1):
            if n not in ismert:
                ki.append(_sor('gorog_ismeretlen', r['strong'], sz, '%s %s %s #%d' % (r['strong'], sz, n, i), x,
                               'adat/thayer_szakaszok.tsv', 'jelolt', 'TAGNT+Macula+LXX+LSJ+SBLGNT', ''))
        for nev, poz, talalat in kieso_talalatok(r['szoveg']):
            kornyezet = r['szoveg'][max(0, poz - 30):poz + len(talalat) + 20]
            ki.append(_sor('kieso_elem/' + nev, r['strong'], sz, '%s %s %s @%d' % (r['strong'], sz, nev, poz), talalat,
                           'adat/thayer_szakaszok.tsv', 'jelolt', '', kornyezet))
    extra['gorog_szo_osszes'] = ossz
    extra['szakasz_osszes'] = len(zsz)

    # zárójel: a nyersjel_meres kapuja, a mért fa gyökerével
    tar.csere(nyersjel_meres, 'GYOKER', gy)
    d = nyersjel_meres.meres(('Thayer',))['Thayer']
    extra['zarojel_szocikk_osszes'] = d['osszes']
    extra['zarojel_besorolas'] = dict(collections.Counter(d['zarojel_besorolas'].values()))
    for strong, lista in sorted(d['hibas'].items()):
        for tip, kulcs_sz, sor in lista:
            if tip != 'ZAROJEL':
                continue
            alak = sor.split(' — ', 1)[1].split(' — javasolt')[0] if ' — ' in sor else sor
            ki.append(_sor('zarojel_paratlan', strong, kulcs_sz, sor.replace('\t', '\\t'), alak,
                           'lapgen nyersjel-kapu', 'jelolt', '', d['zarojel_besorolas'].get(strong, '')))

    fil = [r for r in vt if filemon_jelolt(r)]
    for r in fil:
        hely = r['karoli_vers'] or '%s %s:%s' % (r['konyv'], r['fejezet'], r['vers'])
        kulcs = '%s sz%s #%s %s' % (r['strong'], r['szakasz'], r['sorszam'], hely)
        ki.append(_sor('filemon_filippi', r['strong'], 'sz' + r['szakasz'], kulcs, 'Fil 1:%s → %s' % (r['vers'], hely),
                       hely, 'jelolt', 'TAGNT_kivonat', ''))
    hu = {}
    for r in _szotarak(tar, os.path.join(gy, 'adat', 'forditasok.tsv')):
        if r.get('szotar') == 'Thayer' and r.get('allapot') != 'elavult':
            hu[(r['strong'], r['jelentes_szam'])] = r.get('forditas_hu', '')
    sz_db = collections.Counter((r['strong'], 'sz' + r['szakasz']) for r in fil)
    nelkul = [k for k in sz_db if 'Filem' not in hu.get(k, '')]
    extra['filemon_szakasz'] = len(sz_db)
    extra['filemon_magyarban_nincs_szakasz'] = len(nelkul)
    extra['filemon_magyarban_nincs_hivatkozas'] = sum(sz_db[k] for k in nelkul)

    for talalat, ok in folt.thayer_ocr_jeloltek(gy):
        kulcs = folt.thayer_ocr_kulcs(talalat)
        strong, sz, alak = (kulcs.split('|', 2) + ['', ''])[:3] if '|' in kulcs else ('', '', talalat)
        m = re.match(r'^G\d{4} sz\d+: (ismeretlen|futam|fordított|maqaf-vég)\b', talalat)
        tip = m.group(1) if m else 'nemet_fi'
        ki.append(_sor('heber_alak/' + tip, strong, sz, talalat, alak, 'adat/forditasok.tsv',
                       heber_alak_allapot(ok), 'Macula_heber',
                       'adat/thayer_ocr_itelet.tsv' if ok else ''))
    extra['itelettabla_sor'] = len(folt.thayer_ocr_itelet(gy))
    egyedi_kulcsok(ki)
    return ki, extra


def merhetetlen(sorok, tar, gy):
    """A MERHETETLEN.md szövege: a jel nélküli, értelmes, de rossz helyen álló angol szó; a G2671 szakaszon mérve."""
    hely = [r for r in szakaszok(tar, gy) if r['strong'] == 'G2671' and 'near by God' in r['szoveg']]
    reszek = []
    if not hely:
        reszek.append('A G2671 „near by God” szakasza a mai `adat/thayer_szakaszok.tsv`-ben nem áll (a mintát ellenőrizni kell).')
        sz, szoveg = '', ''
    else:
        sz, szoveg = 'sz' + hely[0]['sorszam'], hely[0]['szoveg']
    talalt = collections.defaultdict(list)
    for r in sorok:
        if r['strong'] == 'G2671' and r['szakasz'] == sz:
            talalt[r['jel'].split('/')[0]].append(r['alak'])
    mind = ['usz_hiv_szo_nincs', 'nem_usz_hiv', 'gorog_ismeretlen', 'kieso_elem', 'zarojel_paratlan',
            'filemon_filippi', 'heber_alak']
    okok = {
        'usz_hiv_szo_nincs': 'csak a hivatkozott verset veti össze a TAGNT-tal; a mondat angol szavait nem olvassa',
        'nem_usz_hiv': 'csak a hivatkozás helyét osztályozza, a körülötte álló angol szöveget nem',
        'gorog_ismeretlen': 'csak a görög betűs szavakat méri; az angol szó nincs a látókörében',
        'kieso_elem': 'csak üres zárójelt és páratlan írásjelet keres; a felcserélt szó után az írásjelezés rendben van',
        'zarojel_paratlan': 'csak a zárójelpárokat számolja; a csere nem bont zárójelet',
        'filemon_filippi': 'csak a Filippi/Filemon-kulcsolást méri',
        'heber_alak': 'csak a héber szóalakokat méri',
    }
    tabla = ['| jel | a G2671 %s szakaszán | miért nem látja a hibát |' % sz, '|---|---|---|']
    for j in mind:
        tabla.append('| `%s` | %s | %s |' % (j, ('szól, de másra: %s' % ', '.join(talalt[j])) if talalt[j] else 'nem szól',
                                             okok[j]))
    reszlet = ''
    i = szoveg.find('near by God')
    if i >= 0:
        reszlet = szoveg[max(0, i - 90):i + 110].replace('\n', ' ')
    return '\n'.join([
        '# MERHETETLEN: `THAYER-HELYTELEN-SZO-JELOLETLEN`',
        '',
        '**Fajta:** értelmes angol szó rossz helyen (elcsúszott vagy felcserélt szó), jel nélkül. A forrás szövege '
        'nyelvtanilag és szótárilag rendben lévő szavakból áll, csak a sorrendjük vagy a helyük hibás.',
        '',
        '**Példa (G2671, κατάρα):** „near by God”, „to being cursed” — egy sorral elcsúszva.',
        '',
        '> ' + reszlet,
        '',
        '## Mit mér a hat jel ezen a szakaszon', '',
        *reszek, *tabla, '',
        '## Miért nem látja egyik jel sem', '',
        'Minden jel egy szerkesztett adattal (TAGNT, Macula, LXX, LSJ, SBLGNT) összevethető **azonosítót** vagy '
        '**formát** vizsgál: hivatkozást, görög vagy héber betűs szót, írásjelet, zárójelet. A felcserélt angol szó '
        'egyiket sem sérti, ezért a jelek egyike sem szól rá. A digitális forrás (Thayer.lexicon) ugyanaz a szkennelt '
        'szöveg, ezért nem bíró.',
        '',
        '## Mi következik belőle', '',
        '- A `THAYER-OCR` nulla találata nem jelenti, hogy a Thayer-szöveg hibátlan: erre a fajtára nincs gépi mérce.',
        '- A fajta géppel nem kereshető, egy-egy ismert hely mégis javítható szkennelt szöveg nélkül: a G2671 szavai a mai '
        'szövegben megvannak, csak elcsúsztak, és a helyes rendet a Zsid 6:8 görög szövege igazolja (terv, 3.2 lista 4. pont).',
        '- Az ismert helyek a táblában `ismert_alak` jellel, `hiba` állapottal állnak; a többi ilyen hely ismeretlen.',
        '- A mért jeleket nem szabad úgy olvasni, hogy lefedik ezt a fajtát: a fenti tábla a G2671 szakaszán mutatja.',
        '']) + '\n'
