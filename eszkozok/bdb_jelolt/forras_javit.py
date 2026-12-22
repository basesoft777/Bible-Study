#!/usr/bin/env python
"""A BDB forráshibáinak javítótáblája (F107, 5. lépés; DT-F107f (a), felhasználó, 2026-10-18).

Az első hibaosztály: `pe_mem` — a DictBDB.json a dagesses pét dagesses memként írja (0 dagesses pe a JSON-ban,
`naplok/F107_BDB_JELOLT_SZOVEG_naplo.md` 2.2). A tábla az `adat/bdb_szakaszok.tsv` `szoveg` mezőjének MINDEN dagesses
memjére egy sort ad (a szó és azon belül a dagesses mem sorszámával), és eldönti:

  javitva       a mem → pe cserével kapott alak az illesztett lexikon-szócikk héber szavai között áll
                (és a változatlan alak nem): a javított alak a SZABÁLYBÓL jön, a lexikon csak igazol (DT-F107a (i))
  valodi_mem    a változatlan (dagesses mem-es) alak áll a lexikon-szócikkben: nem hiba
  jelolt_marad  egyik sem igazolt (a szóalak a lexikonban eltér, vagy a sornak nincs bdb_id-je): nincs javítás

Összevetés: NFD, a kantilláció (U+0591–U+05AF), a meteg (U+05BD), a paszek/szof pászuk (U+05C0, U+05C3) és a
U+200E nélkül, a holem haser for vav (U+05BA) holemként (U+05B9).

A nyers fájl (DictBDB.json) és a szakasztábla NEM változik; a javítás alkalmazása a szöveg-nézetben a DT-F107c (6. lépés)
döntése. Kimenet: adat/bdb_forras_javitas.tsv (séma: adat/SEMA.md, „bdb_forras_javitas.tsv”).

Módok: (alap) írás · --ellenoriz bájtos összevetés a fájllal · --meres csak számok.
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import argparse
import collections
import datetime
import hashlib
import os
import re
import sqlite3
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
TABLA = os.path.join(GYOKER, 'adat', 'bdb_szakaszok.tsv')
LEX_UT = os.path.join(GYOKER, 'konkordancia', 'lexikonok_nyers', 'BDB.lexicon')
KI_UT = os.path.join(GYOKER, 'adat', 'bdb_forras_javitas.tsv')

MEM, PE, DAG = 'מ', 'פ', 'ּ'
HEBER_SZO = re.compile(r'[֐-׿]+')
FEJLEC = ['strong', 'sorszam', 'bdb_id', 'hiba', 'szo_sorszam', 'elofordulas', 'forras_alak', 'javitott_alak',
          'allapot', 'indok', 'proveniencia', 'tanu']


def sha256_fajl(ut):
    h = hashlib.sha256()
    with open(ut, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def sha256_adatsorok(ut):
    """A fájl adatsorainak (a `#` kezdetű fejlécsorok nélkül, LF-re normalizálva) sha256-ja. A `bdb_vers_jelentes.tsv`-hez:
    annak fejléce e tábla hash-ét hordozza (a `hivatkozas_kezi` sorok miatt), ez a tábla pedig az övét (F105, a
    hivatkozott-vers-próba) — a fejléc nélküli hash töri meg a kört."""
    h = hashlib.sha256()
    with open(ut, 'rb') as f:
        for sor in f:
            if not sor.startswith(b'#'):
                h.update(sor.replace(b'\r\n', b'\n'))
    return h.hexdigest()


def kod_hash():
    """A forras_javit.py, a heber_sorrend.py (a heber_sorrend osztály szabálya) és a hivatkozott-vers-próba által használt
    eszkozok/olvaso_szerver/bdb_szelet.py (`lapit`; ELLENOR_F105 4.) együttes hash-e."""
    h = hashlib.sha256()
    for ut in (os.path.abspath(__file__), os.path.join(ITT, 'heber_sorrend.py'),
               os.path.join(GYOKER, 'eszkozok', 'olvaso_szerver', 'bdb_szelet.py')):
        with open(ut, 'rb') as f:
            h.update(f.read().replace(b'\r\n', b'\n'))
    return h.hexdigest()


def norm(szo):
    s = unicodedata.normalize('NFD', szo)
    s = ''.join(c for c in s if not ('֑' <= c <= '֯' or c in 'ֽ׀׃‎'))
    return s.replace('ֺ', 'ֹ')


def csak_pontozas(szo):
    """A szó mássalhangzó-váza (magánhangzó-pontok és kantilláció nélkül): két alak ezen egyezik, ha
    csak pontozásban tér el (a KEZI_JELOLT_HEBER_SORREND kézi alakjának ellenőrzése). A maqqéf és a sín/szín pontja
    marad (betű- és szóhatár; F241-KI16.7, az Opus-kör 7. lelete)."""
    return ''.join(c for c in unicodedata.normalize('NFD', szo)
                   if not ('\u0591' <= c <= '\u05c7') or c in '\u05be\u05c1\u05c2')


def mem_dagesh_helyek(nfd):
    """A dagesses mem-ek indexei (a mem betű pozíciója) az NFD alakban."""
    helyek = []
    for i, c in enumerate(nfd):
        if c == MEM:
            j = i + 1
            while j < len(nfd) and '֑' <= nfd[j] <= 'ׇ':
                if nfd[j] == DAG:
                    helyek.append(i)
                    break
                j += 1
    return helyek


def cserel(nfd, helyek):
    s = list(nfd)
    for i in helyek:
        s[i] = PE
    return ''.join(s)


def lexikon_szavak():
    con = sqlite3.connect('file:' + LEX_UT.replace('\\', '/') + '?mode=ro', uri=True)
    ki = {}
    for t, d in con.execute("select Topic, Definition from Lexicon where Topic like 'BDB%'"):
        szoveg = re.sub(r'<[^>]+>', ' ', d)
        ki[t] = set(norm(w) for w in HEBER_SZO.findall(unicodedata.normalize('NFD', szoveg)))
    con.close()
    return ki


def tabla_sorok():
    with open(TABLA, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    fej = sorok[2].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[3:] if s]


def general(ts, ts_heber=None, ts_atiras=None, ts_vers=None, ts_tanu=None, sefaria_cache=None):
    lex = lexikon_szavak()
    ki, stat = [], collections.Counter()
    prov = 'scope=%s | forras=bdb_jelolt/forras_javit.py (fejléc) | ts=%s'
    prov_tanu = 'scope=%s | forras=bdb_jelolt/forras_javit.py (fejléc) + belso_tanu.py | ts=%s'
    cache = SEFARIA_CACHE if sefaria_cache is None else sefaria_cache
    tsor = tabla_sorok()
    szov = _strong_szovegek(tsor)
    for r in tsor:
        szavak = HEBER_SZO.findall(unicodedata.normalize('NFD', r['szoveg']))
        for si, szo in enumerate(szavak, 1):
            helyek = mem_dagesh_helyek(szo)
            if not helyek:
                continue
            lszavak = lex.get(r['bdb_id'])
            for ei, h in enumerate(helyek, 1):
                egy = cserel(szo, [h])
                mind = cserel(szo, helyek)
                if lszavak is None:
                    allapot, jav, indok = 'jelolt_marad', '', 'a sornak nincs bdb_id-je (illesztes=%s): nincs igazoló szócikk' % r['illesztes']
                elif norm(egy) in lszavak and norm(szo) not in lszavak:
                    allapot, jav, indok = 'javitva', egy, 'a pe-s alak a %s szócikkben áll, a mem-es nem' % r['bdb_id']
                elif len(helyek) > 1 and norm(mind) in lszavak and norm(szo) not in lszavak:
                    allapot, jav, indok = 'javitva', mind, 'a szó minden dagesses memjét pére cserélve a %s szócikk alakja' % r['bdb_id']
                elif norm(szo) in lszavak:
                    allapot, jav, indok = 'valodi_mem', '', 'a dagesses mem-es alak a %s szócikkben áll: nem hiba' % r['bdb_id']
                else:
                    allapot, jav, indok = 'jelolt_marad', '', 'egyik alak sincs a %s szócikk héber szavai között' % r['bdb_id']
                tanu, sts = '', ts
                if allapot == 'jelolt_marad':
                    # F185 P4: tanús döntés (belső tanú, ahol kétes: Sefaria-gyorsítótár)
                    jel = [egy] + ([mind] if len(helyek) > 1 else [])
                    itelet, tanu = _tanu_dont(r['strong'], szov[r['strong']], set(jel), szo, cache,
                                              kulcs=(r['strong'], r['sorszam'], 'pe_mem', str(si), str(ei), szo))
                    sts = ts_tanu or ts
                    if itelet == 'javit':
                        import belso_tanu as BT
                        s1 = BT.tanu_halmaz()[0]
                        jav = egy if BT.norm1(egy) in s1 or len(helyek) == 1 else mind
                        allapot, indok = 'javitva', 'a pe-s alak a tanúban áll, a mem-es nem (%s)' % tanu
                    elif itelet == 'marad':
                        indok += '; a mem-es alak létező szó (a helyet nem igazolja; %s)' % tanu
                    else:
                        indok += '; a tanú nem dönt (%s)' % tanu
                stat[allapot] += 1
                ki.append([r['strong'], r['sorszam'], r['bdb_id'], 'pe_mem', str(si), str(ei), szo, jav, allapot, indok,
                           (prov_tanu if tanu else prov) % (r['strong'], sts), tanu])
    ki.extend(kezi_sorok(stat))
    ki.extend(hivatkozas_sorok(stat, ts))
    ki.extend(kezi_hivatkozas_sorok(stat))
    ki.extend(heber_sorrend_sorok(stat, ts_heber or ts, ts_vers))
    ki.extend(atiras_sorok(stat, ts_atiras or ts))
    ki.extend(kezi_szoveg_sorok(stat))
    ki.extend(kezi_betucsere_sorok(stat))
    ki.extend(res_dalet_sorok(stat, ts_tanu or ts, cache))
    for s in ki:
        while len(s) < len(FEJLEC):
            s.append('')
    return ki, stat


# ---------------------------------------------------------------- tanús döntés (F185 P4; DT-F185c, DT-F185d)
# A `pe_mem` `jelolt_marad` sorai és az új `res_dalet` osztály a `belso_tanu.py` szabályával: előbb a belső tanú (TAHOT/OSHB, L1,
# majd L2), ahol az kétes, a Sefaria-BDB ítélete a repón KÍVÜLI gyorsítótárból (`--sefaria-cache`, alap: a `BDB_SEFARIA_CACHE`
# környezeti változó; nélküle a mai tábla rögzített Sefaria-ítélete marad); ellentmondásnál `ketes`. A `tanu` oszlop: `<tanú>:<szint>:<ítélet>`
# (`tahot/oshb:L1:javit`, `sefaria-api 2026-11-10:L1:marad`, `tahot/oshb:ketes` …). A `javit` ítélet `javitva` sor (a javított
# alakkal), a `marad` és a `ketes` `jelolt_marad` (a `marad` csak a szó létezését igazolja, a helyet nem).
SEFARIA_CACHE = os.environ.get('BDB_SEFARIA_CACHE', '')
_LEMMA = None


def _lemma(strong):
    global _LEMMA
    if _LEMMA is None:
        _LEMMA = {}
        with open(os.path.join(GYOKER, 'konkordancia', 'Strong_szotar.tsv'), encoding='utf-8') as f:
            for sor in f:
                m = sor.rstrip('\n').split('\t')
                if len(m) > 1 and m[0].startswith('H'):
                    _LEMMA.setdefault(m[0], m[1])
    return _LEMMA.get(strong, '')


_ROGZITETT = None


def _rogzitett(kulcs):
    """A mai 2.31 `tanu` mezője a sor kulcsán (strong, sorszam, hiba, szo_sorszam, elofordulas, forras_alak); a gyorsítótár
    nélküli újragenerálás ebből tartja meg a rögzített Sefaria-ítéletet."""
    global _ROGZITETT
    if _ROGZITETT is None:
        _ROGZITETT = {}
        if os.path.exists(KI_UT):
            with open(KI_UT, encoding='utf-8') as f:
                sorok = [x.rstrip('\n').split('\t') for x in f if not x.startswith('#')]
            fej = sorok[0] if sorok else []
            for x in sorok[1:]:
                d = dict(zip(fej, x))
                if d.get('tanu'):
                    _ROGZITETT[(d['strong'], d['sorszam'], d['hiba'], d['szo_sorszam'], d['elofordulas'], d['forras_alak'])] = d['tanu']
    return _ROGZITETT.get(kulcs, '')


def _tanu_dont(strong, szoveg_strong, jeloltek, hibas, cache, csak_l1=False, kulcs=None):
    import belso_tanu as BT
    belso = BT.belso_itelet(jeloltek, hibas)
    if csak_l1 and belso[1] == 'L2':
        # rés/dálet: a jelöltet maga a vázszűrés választotta, ezért a belső vázszint körkörös — csak az L1 dönt
        belso = ('ketes', 'L1')
    kulso = ('', '')
    if belso[0] == 'ketes':
        kulso = BT.sefaria_itelet(cache, _lemma(strong), szoveg_strong, jeloltek, hibas)
        if kulso == ('', '') and kulcs is not None:
            # a gyorsítótár nélkül (vagy a szó nincs benne) a rögzített Sefaria-ítélet marad (SEMA 2.31 `tanu`)
            kulso = BT.rogzitett_itelet(_rogzitett(kulcs))
    return BT.osszesit(belso, kulso)


def _strong_szovegek(sorok):
    ki = collections.defaultdict(list)
    for r in sorok:
        ki[r['strong']].append(r['szoveg'])
    return {k: ' '.join(v) for k, v in ki.items()}


def res_dalet_sorok(stat, ts, cache):
    import belso_tanu as BT
    sorok = tabla_sorok()
    szov = _strong_szovegek(sorok)
    ki = []
    for r, k, w, alt in BT.res_dalet_jeloltek(sorok):
        itelet, tanu = _tanu_dont(r['strong'], szov[r['strong']], {alt}, w, cache, csak_l1=True,
                                  kulcs=(r['strong'], r['sorszam'], 'res_dalet', str(k), '', w))
        if itelet == 'javit':
            allapot, jav, indok = 'javitva', alt, 'a rés/dálet-cserélt alak a tanúban áll, a forrásé nem (%s)' % tanu
        elif itelet == 'marad':
            allapot, jav, indok = 'jelolt_marad', '', 'a forrás alakja létező szó (a helyet nem igazolja; %s)' % tanu
        else:
            allapot, jav, indok = 'jelolt_marad', '', 'a tanú nem dönt (%s)' % tanu
        stat['res_dalet_' + allapot] += 1
        ki.append([r['strong'], r['sorszam'], r['bdb_id'], 'res_dalet', str(k), '', w, jav, allapot, indok,
                   'scope=%s | forras=bdb_jelolt/forras_javit.py (fejléc) + belso_tanu.py | ts=%s' % (r['strong'], ts), tanu])
    return ki


def sefaria_lekerdezendo(cache=''):
    """A belső tanú után kétes `pe_mem` `jelolt_marad` és `res_dalet` sorok Sefaria-lekérdező szavai (a hívó szkript a repón kívül
    kérdez; ez a lista determinisztikus)."""
    import belso_tanu as BT
    sorok, _ = general('x', sefaria_cache='')
    ki = []
    for s in sorok:
        if s[3] in ('pe_mem', 'res_dalet') and s[11].startswith(BT.BELSO_TANU + ':ketes'):
            jel = {s[7]} if s[7] else ({cserel(s[6], [h]) for h in mem_dagesh_helyek(s[6])} if s[3] == 'pe_mem' else set())
            if s[3] == 'res_dalet' and not jel:
                jel = {BT.csere(s[6], i) for i, ch in enumerate(BT.vaz(s[6])) if ch in 'רד'}
            for q in BT.sefaria_kerdesek(_lemma(s[0]), jel):
                if q not in ki:
                    ki.append(q)
    return ki



# ---------------------------------------------------------------- heber_sorrend (N-F131y, DT445)
# A DictBDB.json héber kifejezéseinek szórend- és geres-hibája (naplok/BDB_HEBER_SORREND_meres.md). A szabály és a Biblia-próba:
# heber_sorrend.py. Egy sor = egy változó kifejezés (R_hib ≠ a forrás alakja) a szakasztábla sorában; `elofordulas`: a `forras_alak`
# hányadik (héber betűvel nem határos) előfordulása a sor `szoveg`-ében; a héber alakok a forrás alakjában (nem NFD), mert a
# megjelenítés betű szerint cserél (bdb_rovidites.heber_sorrend_javit). `javitva`: a Biblia igazolja a javított, tiszta alakot;
# `valodi_sorrend`: a Biblia a forrás alakját igazolja; `jelolt_marad`: eldönthetetlen, vagy írásjel / sziglum a futamban.
#
# Hivatkozott-vers-próba (F105, DT-F105a, 2026-11-10): ahol a „bármely vers” próba nem dönt (`jelolt_marad`, tiszta kifejezés),
# a kifejezés után hivatkozott vers (heber_sorrend.HivatkozottVers: BDB_teljes_unabridged.tsv + bdb_vers_jelentes.tsv) dönt:
# ha a TAHOT-ban a hivatkozott vers a javított alakot illeszti, a forrásét nem, a sor `javitva` (a proveniencia ezt a próbát
# nevezi meg). A több `<heb>` elemre bontott futam (a szakasz szövegében egymás mellett álló kifejezések, amelyeknek nincs
# saját sora) ugyanígy új `javitva` sort kap, a lexikon nélküli R_hib-bel (geres nélkül R0, geresnél R_str). A meglévő
# `javitva` és `valodi_sorrend` sorokhoz a próba nem nyúl; a hivatkozott verssel ütköző két `valodi_sorrend` kézi sor
# (KEZI_HEBER_SORREND).
JSON_UT = os.path.join(GYOKER, 'konkordancia', 'lexikonok_nyers', 'DictBDB.json')
TAHOT_UT = os.path.join(GYOKER, 'konkordancia', 'TAHOT_kivonat.tsv')
BDB_EN_UT = os.path.join(GYOKER, 'konkordancia', 'BDB_teljes_unabridged.tsv')
VJ_UT = os.path.join(GYOKER, 'adat', 'bdb_vers_jelentes.tsv')
FUTAM_RE = re.compile(r'[֑-ׇא-״יִ-ﭏ]+(?: [֑-ׇא-״יִ-ﭏ]+)+')
# (strong, forrás alak, hivatkozott vers, indok): a DT445 `valodi_sorrend` sora, amelyet a hivatkozott vers cáfol (F105)
KEZI_HEBER_SORREND = [
    ('H2638', 'ח לֵֿב׳אָדָם', 'Péld 17:18',
     'a hivatkozott vers (Péld 17:18, „אָדָם חֲסַר־לֵב”) a javított szórendet adja; a DT445 bármely-vers-próbája a forrás alakját '
     'a Sir 4:7-ben találta, a rövidítés 8 betűs résével (véletlen egyezés), ezért lett valodi_sorrend'),
    ('H3801', 'קֹדֶשׁ׳כּ בַּֿד', '3Móz 16:4',
     'a hivatkozott vers (3Móz 16:4, „כְּתֹנֶת־בַּד קֹדֶשׁ”) a javított szórendet adja; a DT445 bármely-vers-próbája a forrás '
     'alakját a 3Móz 23:8-ban találta, a rövidítés 8 betűs résével (véletlen egyezés), ezért lett valodi_sorrend'),
]
# F0.81 BDB-maradék (2026-12-10, DT445 B): a külső modell (`eszkozok/bdb_heber_jelolt_itelet.py`, naplok/BDB_HEBER_JELOLT_itelet.tsv)
# ítélete JELÖLT; `javitva` csak itt, és csak ha a generátor a megnevezett TAHOT-versben maga is igazolja (itelet_versen == helyes:
# a javasolt alak a vers vázában egybefüggően áll, a forrásé nem). (strong, forrás alak) -> a modell által megnevezett vers.
# A független ellenőr (#1171) a H2403 sorszam 5 (`בח ׳הלך`, 2Móz 21:19) tételt hamis egyezésnek találta: a `ח׳` a címszó (חַטָּאת)
# rövidítése, nem a „בַּחוּץ”; a versben nincs H2403. Ezért a szótár üres, és a kapu geresszel rövidített futamra nem alkalmazható.
KULSO_IGAZOLT_HEBER_SORREND = {
}

# F241-KI16.7 L11-SORREND (DT-F241ksa, a kapitány, 2026-12-21): a két kiadandó lap (HAMART-001, ISTENTISZT-001) `jelolt_marad`
# sorai, ahol a bármely-vers- és a hivatkozott-vers-próba nem döntött (egyik vagy mindkét alak áll, betűhiba, rövidítés), de a
# TAHOT egy versében a javasolt szórend szavai ebben a sorrendben állnak, és a BDB.lexicon (második digitalizálás) is a javasolt
# sorrendet hordozza. Kézi sor, `manual`: (strong, sorszam, forrás alak, javított alak = a szabály javaslata, indok a tanúval).
# A generátor ellenőrzi, hogy a javaslat ma is ez; különben megáll. A gerésszel rövidített, nem dönthető futamok
# `jelolt_marad` maradnak (naplok/F241_KI16_7_L11_kivetelek.tsv).
KEZI_JELOLT_HEBER_SORREND = [
    ('H0127', '5', 'מִןהָֿא ׳עָפָד', 'עָפָד מִןהָֿא׳',
     'kézi döntés: a TAHOT 1Móz 2:7 versében a javított szórend áll (TAHOT_kivonat.tsv עפר :820, מן :821, אדמה :823), a BDB.lexicon (BDB109) is ebben a sorrendben (mássalhangzóváz szerint); a rövidített הָא׳ = הָאֲדָמָה'),
    ('H0127', '6', 'הָא ׳רֶמֶס', 'רֶמֶס הָא׳',
     'kézi döntés: a TAHOT 1Móz 1:25 versében a javított szórend áll (TAHOT_kivonat.tsv רמש :491, אדמה :493), a BDB.lexicon (BDB109) is ebben a sorrendben (mássalhangzóváz szerint); a rövidített הָא׳ = הָאֲדָמָה'),
    ('H2555', '2', 'חָמָס וִיפֵהַ שֶׁקֶר עֵדֵי', 'עֵדֵי שֶׁקֶר וִיפֵהַ חָמָס',
     'kézi döntés: a TAHOT Zsolt 27:12 versében a javított szórend áll (TAHOT_kivonat.tsv עדי :291638, שקר :291639, יפח :291641, חמס :291642), a BDB.lexicon (BDB2873) is ebben a sorrendben'),
    ('H6975', '3', 'קוֺצִים בְּאֵשׁ', 'בְּאֵשׁ קוֺצִים',
     'kézi döntés: a TAHOT Zsolt 118:12 versében a javított szórend áll (TAHOT_kivonat.tsv אש :301308, קוצים :301309), a BDB.lexicon (BDB7382) is ebben a sorrendben'),
    ('H7451', '5', 'פְלשְׁתִּים סַרְנֵי בְּעֵינֵי רָ֔ע עָשָׂח', 'עָשָׂח רָ֔ע בְּעֵינֵי סַרְנֵי פְלשְׁתִּים',
     'kézi döntés: a TAHOT 1Sám 29:7 versében a javított szórend áll (TAHOT_kivonat.tsv תעשה :170316, רע :170317, עיני :170319, סרני :170320, פלשתים :170321), a BDB.lexicon (BDB8032) is ebben a sorrendben'),
    ('H7451', '14', 'רע אושׁ', 'אושׁ רָע',
     'kézi döntés: a TAHOT 1Sám 30:22 versében a javított szórend áll (TAHOT_kivonat.tsv איש :170993, רע :170994), a BDB.lexicon (BDB8032) is ebben a sorrendben; a רָע pontozása a TAHOT :170994 szerint (H22: csak ezen a helyen, a H7451 többi pontozatlan רע-je nem változik)'),
    ('H7451', '15', 'הָרָע הַלֵּב', 'הַלֵּב הָרָע',
     'kézi döntés: a TAHOT Jer 3:17 versében a javított szórend áll (TAHOT_kivonat.tsv לב :348464, רע :348467), a BDB.lexicon (BDB8032) is ebben a sorrendben'),
    ('H7451', '16', 'הרע (כ)דבר עשׂה', 'עשׂה (כ)דבר הרע',
     'kézi döntés: a TAHOT 5Móz 13:11 versében a javított szórend áll (TAHOT_kivonat.tsv דבר :440786, רע :440788), a BDB.lexicon (BDB8032) is ebben a sorrendben'),
    ('H7451', '16', 'הרעות עשׂה', 'עשׂה הרעות',
     'kézi döntés: a TAHOT Jer 3:5 versében a javított szórend áll (TAHOT_kivonat.tsv תעשי :348152, רעות :348154), a BDB.lexicon (BDB8032) is ebben a sorrendben'),
    ('H7451', '26', 'רעה אהב', 'אהב רעה',
     'kézi döntés: a TAHOT Mik 3:2 versében a javított szórend áll (TAHOT_kivonat.tsv אהבי :426327, רע :426328), a BDB.lexicon (BDB8034) is ebben a sorrendben'),
    ('H7451', '26', 'מרעה שׁוּב', 'שׁוּב מרעה',
     'kézi döntés: a TAHOT Jer 18:8 versében a javított szórend áll (TAHOT_kivonat.tsv שב :356127, רעת :356133), a BDB.lexicon (BDB8034) is ebben a sorrendben'),
    ('H7451', '26', 'רָעַתרעתכם מפגי', 'מפגי רָעַתרעתכם',
     'kézi döntés: a TAHOT Hós 10:15 versében a javított szórend áll (TAHOT_kivonat.tsv פני :420053, רעת :420054, רעתכם :420055), a BDB.lexicon (BDB8034) is ebben a sorrendben'),
    ('H7121', '32', 'אַחֵר שֵׁם', 'שֵׁם אַחֵר',
     'kézi döntés: a TAHOT Ézs 65:15 versében a javított szórend áll (TAHOT_kivonat.tsv שם :346078, אחר :346079), a BDB.lexicon (BDB7550) is ebben a sorrendben; a BDB itt 65:11-et ír; a שֵׁם אַחֵר az Ézs 65:15-ben áll'),
    ('H8034', '8', 'שָׁם מאתשְֿׁמִי אַוְּכִּיר אֲשֶׁר בְּכָלהַֿמָּקוֺם', 'בְּכָלהַֿמָּקוֺם אֲשֶׁר אַוְּכִּיר מאתשְֿׁמִי שָׁם',
     'kézi döntés: a TAHOT 2Móz 20:24 versében a javított szórend áll (TAHOT_kivonat.tsv מקום :42720, אשר :42721, אזכיר :42722, שמ :42724), a BDB.lexicon (BDB8776) is ebben a sorrendben; a záró שָׁם helyét a BDB.lexicon adja'),
    ('H8034', '8', 'שָׁם אֶתשְֿׁמוֺ', 'אֶתשְֿׁמוֺ שָׁם',
     'kézi döntés: a TAHOT 5Móz 12:5 versében a javított szórend áll (TAHOT_kivonat.tsv את :106236, שמ :106237, שם :106239), a BDB.lexicon (BDB8776) is ebben a sorrendben'),
    ('H8034', '8', 'לוֺ עָשָׁה', 'עָשָׁה לוֺ',
     'kézi döntés: a TAHOT Ézs 63:12 versében a javított szórend áll (TAHOT_kivonat.tsv עשות :345619, לו :345620–345621), a BDB.lexicon (BDB8776) is ebben a sorrendben'),
    ('H8034', '9', 'לְעֹלָם שְּׁמִי וֶה', 'וֶה שְּׁמִי לְעֹלָם',
     'kézi döntés: a TAHOT 2Móz 3:15 versében a javított szórend áll (TAHOT_kivonat.tsv זה :32665, שמי :32666, עולם :32669), a BDB.lexicon (BDB8776) is ebben a sorrendben'),
    ('H8034', '9', 'שְׁמֶ֑ךָ יֹדְעֵי', 'יֹדְעֵי שְׁמֶ֑ךָ',
     'kézi döntés: a TAHOT Zsolt 9:11 versében a javított szórend áll (TAHOT_kivonat.tsv יודעי :450987, שמ :450988), a BDB.lexicon (BDB8776) is ebben a sorrendben'),
    ('H8034', '9', 'אֲוַמֵּר לְשִׁמְךָ', 'לְשִׁמְךָ אֲוַמֵּר',
     'kézi döntés: a TAHOT 2Sám 22:50 versében a javított szórend áll (TAHOT_kivonat.tsv לשמך :185912–185915, אזמר :185916), a BDB.lexicon (BDB8776) is ebben a sorrendben'),
]


def heber_jel(c):
    """Héber betű (a prezentációs alak is), pontozás vagy geres / gerszajim: a kifejezés ezzel nem határos."""
    return 'א' <= c <= 'ת' or '\ufb1d' <= c <= '\ufb4f' or '֑' <= c <= 'ׇ' or c in '׳״'


def kifejezes_elofordulasok(szoveg, alak):
    """Az `alak` előfordulásai, amelyek előtt és után nem áll héber betű vagy jel."""
    ki, i = [], szoveg.find(alak)
    while i >= 0:
        e = i + len(alak)
        if not (i and heber_jel(szoveg[i - 1])) and not (e < len(szoveg) and heber_jel(szoveg[e])):
            ki.append(i)
        i = szoveg.find(alak, i + 1)
    return ki


def heber_sorrend_sorok(stat, ts, ts_vers=None):
    sys.path.insert(0, ITT)
    import heber_sorrend as HS
    import json
    import html as html_mod
    import bont
    sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'olvaso_szerver'))
    import bdb_szelet
    with open(JSON_UT, encoding='utf-8') as f:
        defek = {it['top']: it.get('def', '') for it in json.load(f)}
    lex = HS.lexikon_csoportok(LEX_UT)
    bib = HS.Biblia(TAHOT_UT)
    hv = HS.HivatkozottVers(BDB_EN_UT, VJ_UT, bdb_szelet.lapit)
    kezi = {(s, unicodedata.normalize('NFC', a)): (v, i) for s, a, v, i in KEZI_HEBER_SORREND}
    kezi_jelolt = {(s, sz, unicodedata.normalize('NFC', a)): (u, i) for s, sz, a, u, i in KEZI_JELOLT_HEBER_SORREND}
    prov_vers = ('scope=%s | forras=bdb_jelolt/forras_javit.py (fejléc): heber_sorrend.py R_hib + hivatkozott-vers-próba '
                 '(TAHOT a bdb_vers_jelentes.tsv Károli-versén; F105) | ts=%s')
    sorok_kulcs = collections.OrderedDict()
    for r in tabla_sorok():
        top, blokk = r['forras'].split(':', 1)[1].split('#')
        sorok_kulcs.setdefault(top, {})[int(blokk)] = r
    prov = 'scope=%s | forras=bdb_jelolt/forras_javit.py (fejléc): heber_sorrend.py R_hib + TAHOT-próba (DT445) | ts=%s'
    ki = []
    for top, sorok in sorok_kulcs.items():
        # a kifejezések a bontó blokkjai szerint (a tábla sora = a blokk, `forras` #n), a blokkon belül sorrendben
        kif, blokk_idx = [], []
        for bi, (bh, _s1) in enumerate(bont.json_blokkok(defek.get(top, ''))):
            for m in re.finditer(r'<heb><ref0[^>]*>(.*?)</ref0>', bh, re.S):
                kif.append(HS.ws(html_mod.unescape(re.sub(r'<[^>]+>', '', m.group(1)))))
                blokk_idx.append(bi)
        bdb_idk = []
        for bi in sorted(sorok):
            if sorok[bi]['bdb_id'] and sorok[bi]['bdb_id'] not in bdb_idk:
                bdb_idk.append(sorok[bi]['bdb_id'])
        csop = [c for b in bdb_idk for c in lex.get(b, [])]
        darabok = HS.parosit(kif, csop)
        kurzor = collections.Counter()
        for js, dar, bi in zip(kif, darabok, blokk_idx):
            r = sorok.get(bi)
            poz = [p for p in kifejezes_elofordulasok(r['szoveg'], js) if p >= kurzor[bi]] if r else []
            hol = (bi, poz[0]) if poz else None
            uj = HS.r_hib(js, dar)
            if hol is None:
                if uj != js:
                    stat['heber_sorrend_nem_talalt'] += 1
                continue
            kurzor[bi] = hol[1] + len(js)
            if uj == js:
                continue
            k = kifejezes_elofordulasok(r['szoveg'], js).index(hol[1]) + 1
            it, v_js, v_uj = HS.itelet(bib, js, uj)
            if not HS.tiszta(js):
                allapot, jav = 'jelolt_marad', ''
                indok = 'írásjel vagy sziglum a futamban: gépi javítás nincs (DT445); a szabály javaslata: %s' % uj
            elif it == 'helyes':
                allapot, jav = 'javitva', uj
                indok = ('a héber Biblia igazolja: a javított szórend a TAHOT %s versében áll, a forrás alakja egy versben sem '
                         '(R_hib%s)' % (v_uj, ', a BDB.lexicon darabhatára szerint' if HS.G in js and dar is not None else ''))
            elif it == 'rontott' and (r['strong'], unicodedata.normalize('NFC', js)) in kezi:
                v, kindok = kezi[(r['strong'], unicodedata.normalize('NFC', js))]
                if HS.itelet_versen(bib, js, uj, v) != 'helyes' or hv.vers(r['strong'], r['szoveg'], hol[1], js) != v:
                    raise SystemExit('HIBA: a kézi heber_sorrend sor (%s %s) próbája már nem áll' % (r['strong'], v))
                stat['heber_sorrend_kezi'] += 1
                ki.append([r['strong'], r['sorszam'], r['bdb_id'], 'heber_sorrend', '', str(k), js, uj, 'javitva', kindok,
                           'manual'])
                continue
            elif it == 'rontott':
                allapot, jav = 'valodi_sorrend', ''
                indok = ('a héber Biblia a forrás alakját igazolja (TAHOT %s), a javítottat nem: a sorrend marad; a szabály '
                         'javaslata: %s' % (v_js, uj))
            else:
                v = hv.vers(r['strong'], r['szoveg'], hol[1], js)
                if v and HS.itelet_versen(bib, js, uj, v) == 'helyes':
                    stat['heber_sorrend_vers_javitva'] += 1
                    ki.append([r['strong'], r['sorszam'], r['bdb_id'], 'heber_sorrend', '', str(k), js, uj, 'javitva',
                               'a hivatkozott vers igazolja: a javított szórend a TAHOT %s versében áll, a forrás alakja nem '
                               '(R_hib%s; a bármely-vers-próba nem döntött)' % (
                                   v, ', a BDB.lexicon darabhatára szerint' if HS.G in js and dar is not None else ''),
                               prov_vers % (r['strong'], ts_vers or ts)])
                    continue
                kv = KULSO_IGAZOLT_HEBER_SORREND.get((r['strong'], unicodedata.normalize('NFC', js)))
                if kv and HS.G not in js and HS.itelet_versen(bib, js, uj, kv) == 'helyes':
                    stat['heber_sorrend_kulso_javitva'] += 1
                    ki.append([r['strong'], r['sorszam'], r['bdb_id'], 'heber_sorrend', '', str(k), js, uj, 'javitva',
                               'külső modell ítélete (jelölt) + gépi igazolás: a javított szórend a TAHOT %s versében áll, a forrás '
                               'alakja nem (R_hib; F0.81 BDB-maradék, naplok/BDB_HEBER_JELOLT_itelet.tsv)' % kv,
                               prov_vers % (r['strong'], ts_vers or ts)])
                    continue
                kj = kezi_jelolt.get((r['strong'], r['sorszam'], unicodedata.normalize('NFC', js)))
                if kj is not None:
                    # a kézi alak a szabály javaslatától csak pontozásban térhet el (H22, a kapitány döntése, 2026-12-21:
                    # egyhelyes pontozás a futamon, tokencsere nélkül, TAHOT-tanúval az indokban)
                    if kj[0] != uj and csak_pontozas(kj[0]) != csak_pontozas(uj):
                        raise SystemExit('HIBA: a kézi jelolt_marad-javítás (%s %s) javaslata már nem ez' % (r['strong'], r['sorszam']))
                    stat['heber_sorrend_kezi_jelolt'] += 1
                    # szavanként: a javaslat szava, kivéve ahol a kézi alak (csak pontozásban) eltér; így a forrás
                    # betűalakja (pl. a sín előre komponált jele) megmarad
                    if unicodedata.normalize('NFC', kj[0]) == unicodedata.normalize('NFC', uj):
                        jav_kezi = uj
                    else:
                        uj_sz, kj_sz = uj.split(' '), kj[0].split(' ')
                        if len(uj_sz) != len(kj_sz):
                            raise SystemExit('HIBA: a kézi jelolt_marad-javítás (%s %s) szószáma eltér' % (r['strong'], r['sorszam']))
                        jav_kezi = ' '.join(a if unicodedata.normalize('NFC', a) == unicodedata.normalize('NFC', b)
                                            else unicodedata.normalize('NFD', b) for a, b in zip(uj_sz, kj_sz))
                    ki.append([r['strong'], r['sorszam'], r['bdb_id'], 'heber_sorrend', '', str(k), js, jav_kezi, 'javitva', kj[1],
                               'manual'])
                    continue
                allapot, jav = 'jelolt_marad', ''
                indok = ('a héber Biblia nem dönt (%s): gépi javítás nincs (DT445); a szabály javaslata: %s'
                         % ('mindkét alak áll' if v_js and v_uj else 'egyik alak sem áll, vagy kevés az anyag', uj))
            stat['heber_sorrend_' + allapot] += 1
            ki.append([r['strong'], r['sorszam'], r['bdb_id'], 'heber_sorrend', '', str(k), js, jav, allapot, indok,
                       prov % (r['strong'], ts)])
        # a több <heb> elemre bontott futamok (saját sor nélkül): hivatkozott-vers-próba, lexikon nélküli R_hib
        for bi in sorted(sorok):
            r = sorok[bi]
            sajat = {js for js, b in zip(kif, blokk_idx) if b == bi}
            for m in FUTAM_RE.finditer(r['szoveg']):
                futam = m.group(0)
                if futam in sajat:
                    continue
                uj = HS.r0(futam) if HS.G not in futam else HS.r_str(futam)
                if uj == futam:
                    continue
                v = hv.vers(r['strong'], r['szoveg'], m.start(), futam)
                if not v or HS.itelet_versen(bib, futam, uj, v) != 'helyes':
                    continue
                hely = kifejezes_elofordulasok(r['szoveg'], futam)
                if m.start() not in hely:
                    continue
                k = hely.index(m.start()) + 1
                stat['heber_sorrend_futam_javitva'] += 1
                ki.append([r['strong'], r['sorszam'], r['bdb_id'], 'heber_sorrend', '', str(k), futam, uj, 'javitva',
                           'több <heb> elemre bontott futam, saját sor nélkül; a hivatkozott vers igazolja: a javított '
                           'szórend a TAHOT %s versében áll, a forrás alakja nem (lexikon nélküli R_hib)' % v,
                           prov_vers % (r['strong'], ts_vers or ts)])
    return ki


# ---------------------------------------------------------------- atiras (B3, DT-F164a)
# A DictBDB.json latin betűs átírásainak betűkészlet-hibája: a „®” a redukált magánhangzó (ᵉ), a „°” az álef (ʾ) rossz kódja
# (pl. „Sh®°ôl” = Sheʾôl, H0011 és 32 további Strong). Egy sor = egy „®”-t tartalmazó szóalak egy előfordulása a szakasztábla
# sorában (`elofordulas`: a `forras_alak` hányadik részszöveg-előfordulása a sor `szoveg`-ében). A javított alak a SZABÁLYBÓL jön
# („e?®” → „e”, „°” → „ʾ”); a BDB.lexicon csak igazol: `javitva`, ha a javított alak (ʾ → ') a lexikon bármely szócikkében tiszta
# szóként áll (DT225 (i)); különben `jelolt_marad`, javítás nélkül. A csak „°”-t hordozó alakok (fokjel, akkád/egyiptomi átírás)
# kívül esnek (N-F164a). A megjelenítés (bdb_rovidites.atiras_javit) részszöveg szerint cserél, az angol szövegben és a magyar
# fordításban is (a torz alak a fordításban szó szerint áll, toldalékkal); a fordító bemenete és az `sz<n>` hash nem változik.
ATIRAS_ALAK = re.compile(r'(?:[^\W\d_]|[®°])*®(?:[^\W\d_]|[®°])*')
LEX_SZO = re.compile(r"(?:[^\W\d_]|['ʾ])+")


def atiras_szabaly(alak):
    return re.sub('e?®', 'e', alak).replace('°', 'ʾ')


def lexikon_latin_szavak():
    """A BDB.lexicon latin betűs szóalakjai (kisbetűsítve), az igazoláshoz; a torz jelet hordozók nélkül."""
    import html as html_mod
    con = sqlite3.connect('file:' + LEX_UT.replace('\\', '/') + '?mode=ro', uri=True)
    ki = set()
    for (d,) in con.execute("select Definition from Lexicon where Topic like 'BDB%'"):
        ki.update(w.casefold() for w in LEX_SZO.findall(html_mod.unescape(re.sub(r'<[^>]+>', ' ', d))))
    con.close()
    return ki


def atiras_sorok(stat, ts):
    lex = lexikon_latin_szavak()
    prov = 'scope=%s | forras=bdb_jelolt/forras_javit.py (fejléc): atiras-szabály + BDB.lexicon-igazolás | ts=%s'
    ki = []
    for r in tabla_sorok():
        kurzor = collections.Counter()
        for m in ATIRAS_ALAK.finditer(r['szoveg']):
            alak = m.group(0)
            kurzor[alak] += 1
            jav = atiras_szabaly(alak)
            if jav.replace('ʾ', "'").casefold() in lex:
                allapot, indok = 'javitva', ('a szabály szerinti alak (%s) tiszta szóként áll a BDB.lexiconban: a „®” a redukált '
                                             'magánhangzó, a „°” az álef torz kódja' % jav.replace('ʾ', "'"))
            else:
                allapot, jav, indok = 'jelolt_marad', '', ('a szabály szerinti alak (%s) a BDB.lexiconban nem áll: gépi javítás '
                                                           'nincs' % atiras_szabaly(alak))
            stat['atiras_' + allapot] += 1
            ki.append([r['strong'], r['sorszam'], r['bdb_id'], 'atiras', '', str(kurzor[alak]), alak, jav, allapot, indok,
                       prov % (r['strong'], ts)])
    return ki


# ---------------------------------------------------------------- hivatkozas (DT-F107c (d), felhasználó, 2026-10-18)
# A BDB_teljes_unabridged.tsv 247 sorát a #34 (ψ, naplok/F34_M2_csere.tsv) és a #46 (könyvfeloldás,
# naplok/BDB_KONYVFELOLDAS_csere.tsv és _kezi.tsv) utólag javította. Ezek a javítások a nyers JSON-ban nincsenek; hogy a táblából
# generált nézet ne lépjen vissza, a javítótábla átveszi őket: a TSV és a JSON (a _convert_bdb.py szerint újrakonvertálva) szóköz
# szerinti tokenjeinek eltérő szakaszai (difflib), soronként egy. `elofordulas` = a `forras_alak` hányadik egész-token előfordulása
# a Strong nézet-szövegében (a jel + szoveg sorok egy szóközzel); `sorszam` = a táblasor, amelyben ez az előfordulás áll.
F34_CSERE = os.path.join(GYOKER, 'naplok', 'F34_M2_csere.tsv')
F46_CSERE = os.path.join(GYOKER, 'naplok', 'BDB_KONYVFELOLDAS_csere.tsv')
F46_KEZI = os.path.join(GYOKER, 'naplok', 'BDB_KONYVFELOLDAS_kezi.tsv')
F240_CSERE = os.path.join(GYOKER, 'naplok', 'LXXBDB_konyvketto_csere.tsv')   # F240 L3: a kettőzött könyvszó törlése
F240_L7_CSERE = os.path.join(GYOKER, 'naplok', 'LXXBDB_konyvfeloldas_csere.tsv')   # F240.L7: a rossz könyvfeloldás
TSV = os.path.join(GYOKER, 'konkordancia', 'BDB_teljes_unabridged.tsv')
# F240.L8: a kiesett arab/etióp/szír szó jelölője (eszkozok/bdb_rokon_kieses.py); a TSV-ben, a JSON-ban nincs
L8_JELOLO = '[…]'
L8_FORRAS = 'F240.L8 (naplok/LXXBDB_rokon_kieses_csere.tsv)'
# F0.81 B6: a `[…]` helyére került Sefaria-token (arab/szír/etióp írás; `eszkozok/bdb_sefaria_csere.py`): ugyanúgy az előtte álló
# nyelvnév-tokenhez kötődik, mint a jelölő
SEF_TOKEN_RX = re.compile(r'[؀-ۿ܀-ݏݐ-ݿሀ-᎟]')
SEF_FORRAS = 'F0.81.B6 (konkordancia/BDB_rokon_irasok.tsv, Sefaria /api/words; eszkozok/bdb_sefaria_csere.py)'


def _ws(t):
    return re.sub(r'\s+', ' ', t).strip()


def _tsv_olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [s for s in f.read().split('\n') if s and not s.startswith('#')]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]


# A csere-naplókban nem szereplő, a git-történettel igazolt TSV-javítások (git log -G Pharaoh -- konkordancia/BDB_teljes_unabridged.tsv:
# a három sort a 6400b5a7 „F46.6: gépi csere a DT-F46 szerint” írta át; ellenőrizve 2026-10-18)
GIT_FORRAS = {
    (st, 'Phoenician', 'Pharaoh'): 'F46.6 (git 6400b5a7, gépi csere; a csere-naplóban nem szerepel)'
    for st in ('H5973', 'H7588', 'H9005')
}


def ref_kulcs(ref):
    """Hivatkozás-kulcs: (a könyvnév első 3 betűje kisbetűvel, a számelőtaggal; fejezet:vers) — „1Ki 50:1” = „1Kin 50:1”."""
    m = re.search(r'([1-3]?)\s*([A-Za-z]+)\.?\s+(\d+:\d+)', ref)
    if not m:
        return None
    return (m.group(1) + m.group(2)[:3].lower(), m.group(3))


def forrasjavitas_index():
    """(strong, az ÚJ hivatkozás kulcsa) → a javítás forrása (F34 / F46 csere / F46 kézi)."""
    idx = {}
    for d in _tsv_olvas(F34_CSERE):
        k = ref_kulcs(d.get('uj', ''))
        if d.get('dontes') == 'JAVIT' and k:
            idx.setdefault((d['szocikk_id'], k), 'F34 (naplok/F34_M2_csere.tsv, JAVIT)')
    for ut, nev in ((F46_CSERE, 'F46 (naplok/BDB_KONYVFELOLDAS_csere.tsv)'), (F46_KEZI, 'F46 (naplok/BDB_KONYVFELOLDAS_kezi.tsv)')):
        for d in _tsv_olvas(ut):
            k = ref_kulcs(d.get('javasolt_forras_alak', ''))
            if k:
                idx.setdefault((d['strong'], k), nev)
    return idx


def f240_index():
    """(strong, a hivatkozás kulcsa) → az F240 L3 forrása (a kettőzött könyvszó törlése, naplok/LXXBDB_konyvketto_csere.tsv)."""
    idx = {}
    for d in _tsv_olvas(F240_CSERE):
        k = ref_kulcs(d.get('uj', ''))
        if d.get('dontes') == 'javit' and k:
            idx.setdefault((d['strong'], k), 'F240 L3 (naplok/LXXBDB_konyvketto_csere.tsv)')
    for d in _tsv_olvas(F240_L7_CSERE) if os.path.exists(F240_L7_CSERE) else []:
        # az új szöveg minden hivatkozása (pl. „Ezek 40:38, 2Chr 4:6”: a javított a második)
        for m in re.finditer(r'[1-3]?\s*[A-Za-z]+\.?\s+\d+:\d+', d.get('uj', '')):
            k = ref_kulcs(m.group(0))
            if k:
                idx.setdefault((d['strong'], k), 'F240.L7 (naplok/LXXBDB_konyvfeloldas_csere.tsv)')
    return idx


def token_elofordulas(szoveg, token):
    """Az egész-token (szóközzel határolt) előfordulások kezdőpozíciói."""
    return [m.start() for m in re.finditer(r'(?<!\S)' + re.escape(token) + r'(?!\S)', szoveg)]


def strong_nezet(sorok):
    """A Strong nézet-szövege (jel + szoveg, egy szóközzel) és a sorhatárok."""
    darabok, hatar, p = [], [], 0
    for x in sorok:
        t = ' '.join(y for y in (x['jel'], x['szoveg']) if y)
        if not t:
            continue
        if darabok:
            p += 1
        hatar.append((p, p + len(t), x))
        darabok.append(t)
        p += len(t)
    return ' '.join(darabok), hatar


def beszuras_horgony(a, b, i1, i2, j2, nezet):
    """F241: tiszta beszúrásnál (i1 == i2) a javítás az utána álló tokenre horgonyzik („3:19” → „Dan 3:19”): (i2, j2) a horgony-token
    végével. Csak ha a horgony-token (a[i1] == b[j2]) a nézet-szövegben pontosan egyszer áll; különben változatlan (jelolt_marad)."""
    if i1 == i2 and i1 < len(a) and j2 < len(b) and b[j2] == a[i1] and len(token_elofordulas(nezet, a[i1])) == 1:
        return i2 + 1, j2 + 1
    return i2, j2


def hivatkozas_sorok(stat, ts):
    import json
    sys.path.insert(0, ITT)
    import bont
    import forras_osszevetes
    import difflib
    with open(TSV, encoding='utf-8', newline='') as f:
        tsv = {s.split('\t')[0]: s.split('\t')[2] for s in f.read().split('\n')[1:] if s}
    with open(bont.JSON_UT, encoding='utf-8') as f:
        ujra = {}
        for item in json.load(f):
            m = re.match(r'^H(\d+)', item.get('top', ''))
            if m:
                ujra['H%04d' % int(m.group(1)) + item['top'][len(m.group(0)):]] = forras_osszevetes.strip_html_142ad625(item['def'])
    tabla = collections.OrderedDict()
    for r in tabla_sorok():
        tabla.setdefault(r['strong'], []).append(r)
    idx = forrasjavitas_index()
    idx240 = f240_index()
    ki = []
    for st in tabla:
        if st not in tsv or st not in ujra or _ws(tsv[st]) == _ws(ujra[st]):
            continue
        a, b = _ws(ujra[st]).split(' '), _ws(tsv[st]).split(' ')
        nezet, hatar = strong_nezet(tabla[st])
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == 'equal':
                continue
            # F240.L8: a kiesett rokon nyelvi szó jelölője („Arabic” → „Arabic […]”) tiszta beszúrás; a javítás az előtte
            # álló tokenhez kötődik (a nézetben az azonosító token a forrás-alak)
            if op == 'insert' and i1 > 0 and all(L8_JELOLO in t or SEF_TOKEN_RX.search(t) for t in b[j1:j2]):
                i1, j1 = i1 - 1, j1 - 1
            # F241: a tiszta beszúrás (x üres) az utána álló tokenre horgonyzik („3:19” → „Dan 3:19”); csak ha a horgony-token a
            # nézet-szövegben pontosan egyszer áll, különben jelolt_marad (nem találgatunk)
            if op == 'insert':
                i2, j2 = beszuras_horgony(a, b, i1, i2, j2, nezet)
            x, y = ' '.join(a[i1:i2]), ' '.join(b[j1:j2])
            # hányadik előfordulás a JSON-szövegben (a nézetben ugyanannyiadik)
            elotte = ' '.join(a[:i1])
            k = len(token_elofordulas(elotte + ' ' + x, x)) if x else 0
            poz = token_elofordulas(nezet, x) if x else []
            sor = next((h[2] for h in hatar if poz and len(poz) >= k and h[0] <= poz[k - 1] < h[1]), None)
            if sor is None and x:
                # F0.81 N256/N258: a nyers JSON-ban a jelentésszám a hivatkozás könyvjeléhez tapadt („22Chr 31:4.”), a szakasztábla
                # a számot a `jel` mezőbe bontja („2” + „2Chr 31:4.”), ezért a nézetben „2 2Chr 31:4.” áll: a javított alak első
                # tokenje (a jelentésszám) a szétválasztás helye; csak egyetlen előfordulásnál horgonyzunk
                szam = y.split(' ')[0] if y and ' ' in y else ''
                if szam.isdigit() and x.startswith(szam) and x[len(szam):len(szam) + 1].isdigit():
                    x2 = szam + ' ' + x[len(szam):]
                    if x2 == y:
                        continue          # a szakasztábla már a szétválasztott (jó) alakot mutatja: a nézeten nincs javítanivaló
                    poz2 = token_elofordulas(nezet, x2)
                    if len(poz2) == 1:
                        sor = next((h[2] for h in hatar if h[0] <= poz2[0] < h[1]), None)
                        if sor is not None:
                            x, k = x2, 1
            # az új hivatkozás: ha a szakasz csak könyvnév, a fejezet:vers a TSV következő tokenje
            if not y:
                # F240 L3: tiszta törlés („Joel Joel 4:14” → „Joel 4:14”, „Joel Dan 4:14” → „Joel 4:14”): a megmaradt hivatkozás
                if j2 < len(b) and re.match(r'^\d+:\d+', b[j2]) and j1 > 0:
                    uj_ref = b[j1 - 1] + ' ' + b[j2]
                else:
                    uj_ref = ' '.join(b[j2:j2 + 2])
            elif not re.search(r'\d+:\d+', y):
                uj_ref = y + ' ' + (b[j2] if j2 < len(b) else '')
            elif not re.search(r'[A-Za-z]{2,}\.?\s+\d+:\d+', y) and j1 > 0:
                uj_ref = b[j1 - 1] + ' ' + y          # csak fejezet:vers változott: a könyvnév az előző token
            else:
                uj_ref = y
            forras = idx.get((st, ref_kulcs(uj_ref))) or GIT_FORRAS.get((st, x, y))
            f240 = idx240.get((st, ref_kulcs(uj_ref)))
            if L8_JELOLO in y and L8_JELOLO not in x:
                f240 = L8_FORRAS
            elif SEF_TOKEN_RX.search(y) and not SEF_TOKEN_RX.search(x):
                f240 = SEF_FORRAS
            if f240:
                forras = '%s; %s' % (forras, f240) if forras else f240
            if sor is None:
                allapot, indok = 'jelolt_marad', 'a forrás-alak a tábla nézet-szövegében nem található (%d. előfordulás)' % k
                stat['hivatkozas_jelolt_marad'] += 1
            else:
                allapot = 'javitva'
                indok = 'a TSV utólagos hivatkozás-javítása (a nyers JSON-ban nincs): %s' % (forras or 'a forrásjavítás-naplóban nem azonosított')
                stat['hivatkozas_javitva'] += 1
                if not forras:
                    stat['hivatkozas_forras_nem_azonositott'] += 1
            ki.append([st, sor['sorszam'] if sor else '', sor['bdb_id'] if sor else '', 'hivatkozas', '', str(k), x, y,
                       allapot, indok,
                       'scope=%s | forras=bdb_jelolt/forras_javit.py (fejléc): BDB_teljes_unabridged.tsv ↔ DictBDB.json, %s | ts=%s'
                       % (st, (forras or 'F34/F46').split(' ')[0], ts)])
    return ki


# DT-F107g (b), felhasználó, 2026-10-18: a szerkezeti forráshibák (a jelölő a nyers forrásban hiányzik vagy hamis), mindegyik a
# DictBDB.json-ban ÉS a BDB.lexicon-ban igazolva (naplok/F107_BDB_JELOLT_SZOVEG_naplo.md 4.6). Kézi sorok: `allapot=kezi`,
# proveniencia `manual`. A `sorszam` a szakasztábla azon sora, amelynek `jel`+`szoveg`-e a horgonyt tartalmazza (az első);
# a `forras_alak` a nyers JSON rövid részlete, a `javitott_alak` a várt szerkezet (útvonal).
# (strong, horgony, hiba, forras_alak, javitott_alak, indok)
KEZI = [
    ('H0559', 'Qal Perfect', 'jelolo_hianyzik', '— Qal <i>Perfect</i> ׳א Gen 3:1', 'Qal',
     'a „Qal” törzsnév sima szöveg (nem félkövér) a DictBDB.json-ban és a BDB.lexicon-ban is; a törzsszint ezért a táblában '
     'nem nyílik meg (aranyminta: Qal, Qal/1–4; seed-101 M102)'),
    ('H0559', 'Say (subject God', 'jelolo_hianyzik', 'April, 1887, 263</sup>.1<i>Say</i>', 'Qal/1',
     'az „1” a DictBDB.json-ban sima szöveg a lapszám után; a BDB.lexicon ugyanitt jelöl: <div class="section"><p>1. Say '
     '(a JSON hibája, a lexikon igazolja; seed-101 M102)'),
    ('H0539', 'as abstract noun see', 'jelolo_hianyzik', 'see אֵמֻן. Niph`al נֶאֱמַן Prov 11:13', "Niph'al",
     'a „Niph`al” törzsnév sima szöveg mindkét forrásban (seed-101 M117)'),
    ('H0539', 'carried by a nurse', 'jelolo_hianyzik', 'Deut 28:59. 1.<i>carried</i>', "Niph'al/1",
     'az „1.” jelöletlen mindkét forrásban (a lexikonban „28:59. 1. carried”, a 2. pont már <div class="point">) (seed-101 M117)'),
    ('H3318', 'go or come out or forth', 'jelolo_hianyzik', '— </p><p><b>1</b> <i>go</i> or <i>come out</i>', 'Qal/1',
     'a „Qal” törzsnév az első törzs előtt mindkét forrásban hiányzik (lexikon: „— <div class="point"><b>1.</b> go or come '
     'out”) (seed-101 M162)'),
    ('H4900', 'trail seed', 'hamis_jelolo', 'compare </p><p><b>Niph`al 6.</b> <i>trail</i>', 'Qal/6',
     'a „compare Niph`al” hivatkozás törzsneve a 6. jelentés félkövér fejébe olvadt mindkét forrásban (lexikon: '
     '„compare </div><div class="point"><b>Niph`al 6.</b>”); a 6–7. jelentés a Qal-é (aranyminta: Qal/6, Qal/7)'),
    ('H1242', 'figurative of bright joy', 'hamis_jelolo', '<b>d.</b> above, &amp; below </p><p><b>2. g.</b>', '-/1/g',
     'a „2.” a g. alpont fejében téves mindkét forrásban (lexikon: <div class="point"><b>2. g.</b>); a g–h alpont az 1. '
     'jelentésé, a 2. jelentés később következik („morrow, next day”) (aranyminta: -/1/g, -/1/h)'),
    # F107 javítókör (ELLENOR_F107 szúrópróba, 2026-10-18): mindkettő a DictBDB.json-ban ÉS a BDB.lexicon-ban igazolva
    ('H6440', '= presence, person', 'hamis_jelolo', '— See further below </p><p><b>7. 2. a.</b> = <i>presence, person</i>', '-/2/a',
     'a „See further below 7” hivatkozás „7.”-e a 2. jelentés a. alpontjának félkövér fejébe olvadt mindkét forrásban (lexikon: '
     '„See further below </div><div class="point"><b>7. 2. a.</b>”); az útvonal (-/2/a, I. szakasz) helyes, a „7.” a fejben hamis'),
    ('H6440', '(a) in the face of, mostly', 'hamis_jelolo', 'see II. אֵת <b>4a. 3.</b> בִּפְנֵי: <i>(a) in the face of</i>', '-/3',
     'a „see II. אֵת 4a” hivatkozás „4a.”-ja a II. szakasz 3. jelentésének (בִּפְנֵי) fejébe olvadt mindkét forrásban (lexikon: '
     '„see II. אֵת </div><div class="point"><b>4 a. 3.</b> בִּפְנֵי”); a JSON-ban a fej a bekezdés közepén, héber szó után áll, ezért a '
     'tábla nem nyit szakaszt: a II/3 csomópont hiányzik (aranyminta: II -/3; a szakaszt figyelmen kívül hagyó összevető ezt az I/3-mal '
     'fedte, l. napló, Javítókör)'),
]


# DT381 (a) (felhasználó, 2026-10-28): kézi hivatkozás-javítás (`hivatkozas_kezi`). A BDB forrásszövege (a DictBDB.json és a
# BDB_teljes_unabridged.tsv is) létező, de hibás verset idéz; a 2.23 (`bdb_igehely_javitas.tsv`) csak nem létező fejezetet javít,
# ezért kézi sor. `allapot=kezi`, proveniencia `manual`; a `forras_alak` / `javitott_alak` a fejezet:vers token, az `elofordulas` a
# `forras_alak` hányadik egész-token előfordulása a Strong nézet-szövegében. A szöveg-nézet (nezet_general.py, szakasz_bemenet.py)
# NEM alkalmazza (a fordító bemenete változatlan); a 2.29 kinyerője (olvaso_szerver/bdb_vers_jelentes.py) olvassa, és a feloldott
# verset javítja. (strong, horgony, forras_alak, javitott_alak, indok)
KEZI_HIVATKOZAS = [
    ('H8034', 'in worship, so 12:8; 13:4; 21:33; 26:35', '26:35', '26:25',
     'a BDB „call with … the name ׳י in worship, so 12:8; 13:4; 21:33; 26:35” sora (1Móz) a 26:35-öt idézi; ott a שֵׁם nem áll '
     '(Ézsau feleségei), a TAHOT szerint az 1Móz 26:25-ben áll a קָרָא mellett (H7121 + H8034), és a szövegkörnyezet (oltárt épít, '
     'segítségül hívja az Úr nevét) a 12:8; 13:4; 21:33 formulája: sajtóhiba a forrásban, 26:35 → 26:25 (DT381 (a))'),
    # F123 (felhasználó, 2026-10-29, a #123 ALVIL-001 ciklusában): a H7585 3/b pontja „׳שׁ וַאֲבַדּוֺן Prov 25:11”
    ('H7585', 'Prov 25:11, see', '25:11', '15:11',
     'a BDB „׳שׁ וַאֲבַדּוֺן Prov 25:11” sora a Péld 25:11-et idézi; ott a שְׁאוֹל nem áll (aranyalma ezüst tányéron), a TAHOT '
     'szerint a „Seól és Abaddón” párosa a Péld 15:11-ben áll (H7585 + H0011), és a BDB a 27:20-at (a pár másik helyét) a '
     'szócikk 1. pontjában külön idézi: sajtóhiba a forrásban, 25:11 → 15:11 (a DT381 (a) mintájára)'),
    # F12 (DT-F12b (1), az orkesztrátor döntése a felhasználó 2026-11-02-i felhatalmazásával): a H8414 2. pontja
    ('H8414', 'worthlessness 49:19', '49:19', '49:4',
     'a BDB „worthlessness 49:19 ׳לְת כִלֵּיתִי כֹּחִי וְהֶבֶל” sora (Ézs) a 49:19-et idézi; ott a תֹּהוּ nem áll (a TAHOT '
     'Ézs 49:19 versében nincs H8414-token), a TAHOT szerint az idézett „לְתֹהוּ וְהֶבֶל כֹּחִי כִלֵּיתִי” az Ézs 49:4-ben áll '
     '(H8414), és a heber_sorrend sor is a TAHOT Ézs 49:4 versével igazolja a szórendet: sajtóhiba a forrásban, '
     '49:19 → 49:4 (a DT381 (a) mintájára)'),
    # F202.4 (N102): a H1004 5.c pontja „דָּוִד בֵּית … 1Kin 12:19 2Chr 10:19, 2 Chronicles 10:20; 2 Chronicles 10:26; 13:2; 14:8;
    # 2Kin 17:21” — a BDB nyomtatott alakja „1 K 12:19 = 2 Ch 10:19, 1 K 12:20, 26; 13:2; 14:8”: a forrás a „1 K” könyvnevet
    # 2Krónikának, a 12. fejezetet 10.-nek írta (a 2Krón 10-ben 19 vers van). A javított alak a könyvet is megnevezi.
    ('H1004', '2 Chronicles 10:20', '10:20', '1Kir 12:20',
     'a BDB „2 Chronicles 10:20” sora nem létező verset idéz (a 2Krón 10-ben 19 vers van); a „Dávid háza” (H1004 + H1732) a TAHOT '
     'szerint az 1Kir 12:20-ban áll, és a hely a „1Kin 12:19 = 2Chr 10:19” párhuzam folytatása: könyvnév- és fejezethiba a '
     'forrásban, 2Krón 10:20 → 1Kir 12:20 (a DT381 (a) mintájára)'),
    ('H1004', '2 Chronicles 10:26', '10:26', '1Kir 12:26',
     'a BDB „2 Chronicles 10:26” sora nem létező verset idéz; a „Dávid háza” a TAHOT szerint az 1Kir 12:26-ban áll: könyvnév- és '
     'fejezethiba a forrásban, 2Krón 10:26 → 1Kir 12:26'),
    ('H1004', '2 Chronicles 10:26; 13:2', '13:2', '1Kir 13:2',
     'a „13:2” a hibás „2 Chronicles” könyvnevet örökli; a TAHOT szerint a „Dávid háza” az 1Kir 13:2-ben áll, a 2Krón 13:2-ben a '
     'H1004 nem áll: 2Krón 13:2 → 1Kir 13:2'),
    ('H1004', '13:2; 14:8', '14:8', '1Kir 14:8',
     'a „14:8” a hibás „2 Chronicles” könyvnevet örökli; a TAHOT szerint a „Dávid háza” az 1Kir 14:8-ban áll, a 2Krón 14:8-ban a '
     'H1004 nem áll: 2Krón 14:8 → 1Kir 14:8'),
    # F241-D20 (D20-KONYVFELOLDAS, az integrátor, 2026-12-13): a BDB-KONYVFELOLDAS 34 maradékából a 15 hivatkozás, amelynek idézete (angol szöveg vagy
    # héber alak a hivatkozás mellett) egyezik a célvers szövegével ÉS a számozás (MT ↔ Károli) igazolt; a javított alak MT-számozású.
    ('H0215', 'makes path shine behind him Job 42:24', '42:24', '41:24',
     'a BDB „which makes path shine behind him Job 42:24” sora a Jób 42:24-et idézi; a Jób 42-ben 17 vers van; az angol idézet az MT Jób 41:24 versével egyezik (Macula: אחרי ויאיר נתיב; KJV Job 41:32 „He maketh a path to shine after him”), a számozás az MT↔Károli megfeleltetés szerint igazolt (MT 41:24 = Károli Jób 41:32, a TAHOT ugyanott hordozza): sajtóhiba a forrásban, 42:24 → 41:24 (MT-számozás; D20-KONYVFELOLDAS)'),
    ('H1369', 'Exod 9:16; 10:17', '9:16', 'Préd 9:16',
     'a BDB „strength … Exod 9:16; 10:17” sora a 2Móz 9:16-ot idézi; ott a „strength” nem áll; az MT Préd 9:16 „טובה חכמה מגבורה” (KJV Eccl 9:16 „Wisdom is better than strength”), és a lánc „10:17” tagja is a Préd 10:17 (ב־גבורה); a számozás igazolt (MT Préd 9:16 = Károli Préd 9:18, a TAHOT ugyanott hordozza): könyvnév-hiba a forrásban, Exod → Eccl (D20-KONYVFELOLDAS; a „10:17” folytatás e mechanizmussal nem javítható)'),
    ('H1389', 'Josh 4:18; Amos 9:13', '4:18', 'Jóel 4:18',
     'a BDB „hill” szócikk hivatkozásai a próféták sorrendjében állnak (Hosea 4:13; 10:8; Josh 4:18; Amos 9:13); a Józs 4:18-ban „hill” nem áll, az MT Jóel 4:18 viszont „והגבעות תלכנה חלב” (KJV Joel 3:18 „the hills shall flow with milk”); a számozás igazolt (MT Jóel 4:18 = Károli Jóel 3:18, a TAHOT ugyanott hordozza): könyvnév-hiba a forrásban, Josh → Joel (MT-számozás; D20-KONYVFELOLDAS)'),
    ('H2530', 'ח ׳לֶחֶם Deut 10:3', '10:3', 'Dán 10:3',
     'a BDB „ח ׳לֶחֶם Deut 10:3” sora az 5Móz 10:3-at idézi; ott „לחם חמדות” nem áll, az MT Dán 10:3 viszont „לחם חמדות לא אכלתי”; a számozás azonos (MT = Károli Dán 10:3): könyvnév-hiba a forrásban, Deut → Dan (D20-KONYVFELOLDAS)'),
    ('H3032', 'אֶלֿ גוֺרָל יַדוּ Josh 4:3', '4:3', 'Jóel 4:3',
     'a BDB „אֶלֿ גוֺרָל יַדוּ Josh 4:3” sora a Józs 4:3-at idézi; ott „ידו גורל” nem áll, az MT Jóel 4:3 viszont „ואל עמי ידו גורל”; a számozás igazolt (MT Jóel 4:3 = Károli Jóel 3:3, a TAHOT ugyanott hordozza): könyvnév-hiba a forrásban, Josh → Joel (MT-számozás; D20-KONYVFELOLDAS)'),
    ('H3603', '2Kin 9:14 18t.', '9:14', '1Kir 9:14',
     'a BDB „זָהָבּ׳כ 2Sam 12:30; 2Kin 9:14 18t.” sora a 2Kir 9:14-et idézi; ott „ככר זהב” nem áll, az MT 1Kir 9:14 viszont „מאה ועשרים ככר זהב”; a számozás azonos (MT = Károli 1Kir 9:14): könyvnév-hiba a forrásban, 2Kin → 1Kin (D20-KONYVFELOLDAS)'),
    ('H3808', 'Genesis 13:19 Is not the whole land before thee', '13:19', '13:9',
     'a BDB „Genesis 13:19 Is not the whole land before thee ?” sora a 13:19-et idézi; az 1Móz 13-ban 18 vers van; az angol idézet szó szerint az 1Móz 13:9 (KJV „Is not the whole land before thee?”), a számozás azonos: számjegyhiba a forrásban, 13:19 → 13:9 (D20-KONYVFELOLDAS)'),
    ('H4103', '1Sam 22:5 (|| מְבוּכָה מְבוּסָה', '22:5', 'Ézs 22:5',
     'a BDB „מ ׳יוֺם 1Sam 22:5 (|| מְבוּכָה מְבוּסָה,)” sora az 1Sám 22:5-öt idézi; ott „מבוסה”, „מבוכה” nem áll, az MT Ézs 22:5 viszont „כי יום מהומה ומבוסה ומבוכה”; a számozás azonos (MT = Károli Ézs 22:5): könyvnév-hiba a forrásban, 1Sam → Isa (D20-KONYVFELOLDAS)'),
    ('H4480', '1Ki 32:47 מִכֶּם רֵק', '32:47', '5Móz 32:47',
     'a BDB „1Ki 32:47 מִכֶּם רֵק” sora az „1Ki 32:47”-et idézi; az 1Kir-nek nincs 32. fejezete; az idézet az MT 5Móz 32:47 versével egyezik („כי לא דבר רק הוא מכם”), a számozás azonos: könyvnév-hiba a forrásban, 1Ki → Deut (D20-KONYVFELOLDAS)'),
    ('H5193', '2Sam 17:10 = 1Chr 17:9', '17:10', '7:10',
     'a BDB „plant, figurative = establish … with accusative 2Sam 17:10 = 1Chr 17:9” sora a 2Sám 17:10-et idézi; ott „plant” nem áll; a megjelölt párhuzamban (1Krón 17:9: „ונטעתי הו”) és a 2Sám 7:10-ben („ונטעתי ו”, KJV „and will plant them”) ugyanaz az ige áll; a számozás azonos: számjegyhiba a forrásban, 17:10 → 7:10 (D20-KONYVFELOLDAS)'),
    ('H5352', 'נִקֵּיתִי Josh 4:21', '4:21', 'Jóel 4:21',
     'a BDB „Piel Perfect1singular נִקֵּיתִי Josh 4:21” sora a Józs 4:21-et idézi; ott „נקיתי” nem áll, az MT Jóel 4:21 viszont „ונקיתי דמם לא נקיתי”; a számozás igazolt (MT Jóel 4:21 = Károli Jóel 3:21, a TAHOT ugyanott hordozza): könyvnév-hiba a forrásban, Josh → Joel (MT-számozás; D20-KONYVFELOLDAS)'),
    ('H5591', 'בְּסַעַר Amos 1:14 and Joel 1:4, 12', '1:4', 'Jón 1:4',
     'a BDB „see also סוּפָה בְּיוֺם בְּסַעַר Amos 1:14 and Joel 1:4, 12” sora a Jóel 1:4-et idézi; a „tempest” (סער) ott nem áll, a Jón 1:4 viszont „ויהי סער גדול בים” (KJV „a mighty tempest”), és a „12” folytatás is a Jón 1:12 („הסער הגדול הזה”); a számozás azonos: könyvnév-hiba a forrásban, Joel → Jonah (D20-KONYVFELOLDAS; a „12” folytatás e mechanizmussal nem javítható)'),
    ('H6605', 'חוֺתָם פִתּוּחֵי מְפֻתָּחֹת Exod 39:9', '39:9', '39:6',
     'a BDB „חוֺתָם פִתּוּחֵי מְפֻתָּחֹת Exod 39:9” sora a 2Móz 39:9-et idézi; ott az idézet nem áll, az MT 2Móz 39:6 viszont „מפתחת פתוחי חותם”; a számozás azonos: számjegyhiba a forrásban, 39:9 → 39:6 (D20-KONYVFELOLDAS)'),
    ('H7043', 'homin. Exod 21:27', '21:27', '21:17',
     'a BDB „curse (properly make contemptible): 1 with accusative of person homin. Exod 21:27” sora a 2Móz 21:27-et idézi; ott „curse” nem áll, az MT 2Móz 21:17 viszont „ומקלל אביו ואמו” (KJV „he that curseth his father or his mother”); a számozás azonos: számjegyhiba a forrásban, 21:27 → 21:17 (D20-KONYVFELOLDAS)'),
    # F241 (BDB-KONYVFELOLDAS, DT1165 (a) kiterjesztése, az orkesztrátor, 2026-12-14): a hibás hely nem létezik vagy a Maculában (MT) egyetlen
    # egykarakteres változata van, és a szakasz idézett jegye (alak, nyelvtani jegy, szerkezet, együtt álló lexéma, tartomány) csak ott áll.
    # A H5462 (Préd 12:14 → 12:4) a DT1166 szerint nem eldönthető: nem kerül ide; a H7760 „Job 40:40” megkettőzött hivatkozás, törlése
    # csak a magyar szövegben (B78) lehetséges, a kézi lista nem enged üres célt.
    ('H3063', 'Joel 4:30', '4:30', '4:20',
     'a BDB „territory land of Judah, feminine Isa 7:6; Jer 23:6 = 33:16; Joel 4:30” sora a Jóel 4:30-at idézi; a Jóel 4-ben 21 vers van; a nőnemű egyeztetés (Macula: תֵּשֵׁב Vqi3fs, יהוּדָה H3063) csak az MT Jóel 4:20-ban áll, a számjegy egykarakteres változata: számjegyhiba a forrásban, 4:30 → 4:20 (MT-számozás; DT1165 (a) kiterjesztése)'),
    ('H4480', '1 Samuel 24:28', '24:28', '14:28',
     'a BDB „a man (or one) of . . . (so Num 25:6; 1 Samuel 24:28 +” sora az 1Sám 24:28-at idézi; az 1Sám 24-ben nincs 28. vers; az „אִישׁ מִן” szerkezet (Macula: אִישׁ H0376 + מֵ H4480) az egykarakteres változat, az 1Sám 14:28 versében áll: számjegyhiba a forrásban, 24:28 → 14:28 (DT1165 (a) kiterjesztése)'),
    ('H5186', '2 Samuel 9:15', '9:15', '19:15',
     'a BDB „Imperfect יַטֶּה Isa 31:3, וַיַּט 2 Samuel 9:15” sora a 2Sám 9:15-öt idézi; a 2Sám 9-ben 13 vers van; az idézett „וַיַּט” (Macula: H5186 Vhw3ms) csak a 2Sám 19:15-ben áll: számjegyhiba a forrásban, 9:15 → 19:15 (DT1165 (a) kiterjesztése)'),
    ('H5930', 'Exod 29:28', '29:28', '29:18',
     'a BDB „A ram was offered by Aaron and his sons Exod 29:28” sora a 2Móz 29:28-at idézi; ott a H5930 nem áll; a „kos” (H0352) és az „égőáldozat” (H5930) együtt csak a 2Móz 29:18-ban áll (Macula: אַיִל H0352 + עֹלָה H5930), egykarakteres változat: számjegyhiba a forrásban, 29:28 → 29:18 (DT1165 (a) kiterjesztése)'),
    ('H7725', 'Leviticus 5:33', '5:33', '5:23',
     'a BDB „Leviticus 5:33 (P)” sora a 3Móz 5:33-at idézi; a 3Móz 5-ben 26 vers van; a H7725 a 3Móz 5-ben csak az 5:23-ban áll, Hifil (Macula: הֵשִׁיב Vhq3ms), a szakasz Hifil pontja: számjegyhiba a forrásban, 5:33 → 5:23 (DT1165 (a) kiterjesztése)'),
    ('H8319', 'Lev 2:15-16', '2:15', 'JSir 2:15',
     'a BDB „Aramaic שְׁרֵיק id. ᵑ7 Lev 2:15-16” sora a 3Móz 2:15-16-ot idézi (a targumi tartomány); a H8319 a Maculában a JSir 2:15-ben és 2:16-ban áll (שָׁרְקוּ Vqp3cp mindkét versben), a 3Móz 2:15-ben nem; a javított alak a tartomány első versét hordozza, a „-16” a forrás szövegében marad: könyvnév-hiba a forrásban, Lev → Lam (DT1165 (a) kiterjesztése)'),
    ('H7121', '2Sam 18:16.', '18:16', '18:18',
     'a BDB „with ל of thing + עַלאשֵׁם 2Sam 18:16.” (Qal/6/g) sora a 2Sám 18:16-ot idézi; ott a H7121 nem áll; a TAHOT szerint a קָרָא + עַל + שֵׁם a 2Sám 18:18-ban áll (TAHOT_kivonat.tsv 2Sám 18:18: H7121, H5921, H8034): számjegyhiba a forrásban, 18:16 → 18:18 (F241-KI16-B0-10, a kapitány döntése, 2026-12-20)'),
    ('H7843', 'Deut 4:28 (+ verb of act)', '4:28', '4:25',
     'a BDB „declar. = act corruptly, Isa 1:4; Deut 4:28 (+ verb of act)” (Hiph`il/2) sora az 5Móz 4:28-at idézi; ott a H7843 nem áll; a TAHOT szerint a וְהִשְׁחַתֶּם + וַעֲשִׂיתֶם (a cselekedet igéje) az 5Móz 4:25-ben áll (TAHOT_kivonat.tsv 5Móz 4:25: H7843 הִשְׁחַתֶּם): számjegyhiba a forrásban, 4:28 → 4:25 (F241-KI16.7 BDB-VERSHIV, H27; F241 D53)'),
    ('H8034', 'Gen 32:9 +', '32:9', '32:29',
     'a BDB „suffix … שִׁמְךָ Gen 32:9 +” (a fej) sora az MT 1Móz 32:9-et idézi; ott a H8034 nem áll; a שִׁמְךָ az MT 1Móz 32:29-ben áll (a Károliban 32:28; TAHOT_kivonat.tsv 1Móz 32:28: H8034 שִׁמְ), a BDB ugyanitt a 32:29-et a névváltásért is idézi: a forrásban egy számjegy elveszett, 32:9 → 32:29 (F241-KI16.7 BDB-VERSHIV, I17; F241 D53)'),
]


def kezi_hivatkozas_sorok(stat):
    tabla = collections.OrderedDict()
    for r in tabla_sorok():
        tabla.setdefault(r['strong'], []).append(r)
    ki = []
    for st, horgony, forras_alak, javitott, indok in KEZI_HIVATKOZAS:
        nezet, hatar = strong_nezet(tabla.get(st, []))
        h = next((h for h in hatar if horgony in nezet[h[0]:h[1]]), None)
        if h is None:
            raise SystemExit('HIBA: a kézi hivatkozás-sor horgonya nem található: %s %r' % (st, horgony))
        # F123: a vers-token után írásjel is állhat („Prov 25:11, see …”); a hivatkozás-javítás csak a fejezet:vers alakot keresi; F241: a tartomány
        # kezdő verse is („Lev 2:15-16” → 2:15), az olvasó-szerver `hivatkozas_javit` is így számol
        poz = [m.start() for m in re.finditer(r'(?<!\S)' + re.escape(forras_alak) + r'(?:(?![^\s,;.)\]])|(?=-\d+[\s,;.)\]]))', nezet)]
        k = next((i for i, p in enumerate(poz, 1) if h[0] <= p < h[1] and p >= h[0] + nezet[h[0]:h[1]].find(horgony)), None)
        if k is None:
            raise SystemExit('HIBA: a kézi hivatkozás-sor forrás-alakja nem található a horgonyban: %s %r' % (st, forras_alak))
        stat['hivatkozas_kezi'] += 1
        ki.append([st, h[2]['sorszam'], h[2]['bdb_id'], 'hivatkozas_kezi', '', str(k), forras_alak, javitott, 'kezi', indok,
                   'manual'])
    return ki


# F123.GENKOR (DT-F181a): kézi szöveghelyesbítés a lapon álló, a szabályos osztályokon kívül eső forráshibákra. Mindkét nyers
# forrás (DictBDB.json és BDB.lexicon) ugyanígy hibás, ezért gépi igazolás nincs; a sor a betűkészlet torz átírását (`atiras`, a
# DT581 osztálya; a teljes betűkészlet-tábla visszafejtése N89) vagy a digitalizálásban elveszett zárójelet (`zarojel`) javítja.
# `allapot=javitva`, proveniencia `manual`; a megjelenítés (bdb_rovidites.atiras_javit, ill. zarojel_javit) részszöveg szerint
# cserél. Egy sor = egy alak: az angol forrásszövegé, vagy — a zárójelnél, ahol a fordítás más szöveg — a magyar fordításé (az
# `indok` megnevezi); a `sorszam` a horgonyt (az angol részszöveget) hordozó táblasor. (strong, horgony, hiba, forras_alak,
# javitott_alak, indok)
KEZI_SZOVEG = [
    ('H7121', "'†or°¹n", 'atiras', "'†or°¹n", 'Qorʾân',
     'a „read aloud, recite (the \'†or°¹n)” a Korán átírása a betűkészlet torz kódjával (a „†” a Q/Ḳ, a „°” az álef, a „¹” a '
     'hosszú â); a BDB.lexicon ugyanígy torz, de másutt a „Qoran” alakot hordozza (4×), és a forrás a Korán-helyeket „Qor”-ral '
     'idézi (pl. BDB55 „Qor 2:82”); a magyar fordításban „Korán” (bdb_rovidites.ATIRAS_MAGYAR)'),
    ('H7121', '†or°a¹n', 'atiras', '†or°a¹n', 'Qorʾân',
     'ugyanannak a szónak („the †or°a¹n”, a kiesett arab főnév fordítása) második torz alakja; l. az előző sort'),
    ('H2416', 'Leµi', 'atiras', 'Leµi', 'Leḥi',
     'a „rightly read לֶ֫חְיָה to Leµi, compare Judg 15:9” a Lehi helynév átírása a torz „µ” (ḥ) kóddal; a BDB.lexicon a helynevet '
     'másutt „Lehi” alakban hordozza (3×), és a Bír 15:9 Lehit nevezi meg; a magyar fordításban „Lehi”'),
    ('H7121', 'be read aloud compare Qal 4)', 'zarojel', 'be read aloud compare Qal 4)', 'be read aloud (compare Qal 4)',
     'angol forrásszöveg: a „(compare Qal 4)” nyitó zárójele a digitalizálásban elveszett (a DictBDB.json-ban és a BDB.lexicon-ban '
     'is „compare Qal 4 ):”); a párhuzamos a. és c. pont „(compare Qal 3)”, „(compare Qal 5” alakja'),
    ('H7121', 'be read aloud compare Qal 4)', 'zarojel', 'felolvastatni vö. Qal 4)', 'felolvastatni (vö. Qal 4)',
     'a magyar fordítás ugyanezen helye (l. az előző sort)'),
    ('H7121', 'be summoned (compare Qal 5:', 'zarojel', 'be summoned (compare Qal 5:', 'be summoned (compare Qal 5):',
     'angol forrásszöveg: a „(compare Qal 5)” záró zárójele a digitalizálásban elveszett (a DictBDB.json-ban és a BDB.lexicon-ban '
     'is „(compare Qal 5 : Isa 31:4”); a párhuzamos a., b. és d. pont a hivatkozást zárójelben zárja'),
    ('H7121', 'be summoned (compare Qal 5:', 'zarojel', 'megidéztetni (vö. Qal 5:', 'megidéztetni (vö. Qal 5):',
     'a magyar fordítás ugyanezen helye (l. az előző sort)'),
]


# F241-KI16.7 L12-BETŰCSERE (DT-F241ksc, a kapitány, 2026-12-21): a digitalizálás betűcseréi, amelyek a `pe_mem` és a
# `res_dalet` osztályon kívül esnek (ח/ה, ו/י, ז/א, ו/ז, ן/ז, ג/נ, ס/שׂ, ל-betoldás, szóközvesztés). A DictBDB.json és a
# BDB.lexicon ugyanígy hibás; a tanú a TAHOT (fájl:sor az indokban). Az általános betűcsere-típus a KU6-é (a mérés szerint kb.
# 790 helyen tüzelne). Egy sor = egy hibás héber szó (token) egy szakaszsorban: (strong, sorszam, forrás alak, javított alak,
# indok); a `szo_sorszam` a szó sorszáma a sor `szoveg`-ében (a `pe_mem` számolása), a generátor megáll, ha a szó nem pontosan
# egyszer áll. A megjelenítés (bdb_rovidites.betu_javit, mindkét nyelvre) a Strongon belül tokenre cserél, a `pe_mem` /
# `res_dalet` tiltólistája előtt (a kézi sor erősebb). `allapot=javitva`, proveniencia `manual`.
KEZI_BETUCSERE = [
    ('H0127', '6', 'רֶמֶס', 'רֶמֶשׂ',
     'ס/שׂ csere (H18): a רֶמֶשׂ הָאֲדָמָה az 1Móz 1:25-ben (%(T)s:491 רֶמֶשׂ)'),
    ('H7451', '5', 'עָשָׂח', 'עָשָׂה',
     'ח/ה csere (H20): az 1Sám 29:7 תַעֲשֶׂה (%(T)s:170316); a „עשה” váz a TAHOT teljes szavai között 486-szor áll'),
    ('H7451', '14', 'אושׁ', 'אִישׁ',
     'ו/י csere (H22): az 1Sám 30:22 אִישׁ רָע (%(T)s:170993 אִישׁ, :170994 רָע)'),
    ('H7451', '26', 'מפגי', 'מפני',
     'ג/נ csere (H24): a Hós 10:15 מִפְּנֵי (%(T)s:420053 פְּנֵי)'),
    ('H7451', '26', 'רָעַתרעתכם', 'רָעַת רעתכם',
     'szóközvesztés (H24): a Hós 10:15 רָעַת רָעַתְכֶם (%(T)s:420054 רָעַת, :420055 רָעַתְ)'),
    ('H7121', '2', 'קְלרא', 'קְרָא',
     'ל-betoldás (I11): az arámi lemma קְרָא (konkordancia/Strong_szotar.tsv:7124, H7123); versbeli tanú nincs, a BDB a lemmát idézi'),
    ('H7121', '3', 'וְקָרָזת', 'וְקָרָאת',
     'ז/א csere (I12): az Ézs 7:14 וְקָרָאת (%(T)s:324906 קָרָאת)'),
    ('H8034', '8', 'אַוְּכִּיר', 'אַזְכִּיר',
     'ו/ז csere (I18): a 2Móz 20:24 אַזְכִּיר (%(T)s:42722)'),
    ('H8034', '9', 'וֶה', 'זֶה',
     'ו/ז csere (I18): a 2Móz 3:15 זֶה־שְּׁמִי לְעֹלָם (%(T)s:32665 זֶה)'),
    ('H8034', '9', 'הִןכִּיר', 'הִזְכִּיר',
     'ן/ז csere (I18; végső nun a szó belsejében): a הִזְכִּיר az Ézs 49:1-ben (%(T)s:340475)'),
    ('H8034', '9', 'אֲוַמֵּר', 'אֲזַמֵּר',
     'ו/ז csere (I18 mellett): a 2Sám 22:50 אֲזַמֵּר (%(T)s:185916); a pe_mem osztály valodi_mem-nek vette (a mem-es alak létező váz)'),
    # a KI16.5 mérésének két új helye (ISTENTISZT-001 753, 831); a kapitány döntése, 2026-12-21: a 10 jóváhagyott
    # kézi sorral azonos mérce, ha a TAHOT-tanú egyértelmű
    ('H7121', '16', 'בְּאָוְבֵי', 'בְּאָזְנֵי',
     'ו/ז és ב/נ csere: a „read aloud, often בְּאָזְנֵי” a Jer 36:6 בְּאָזְנֵי (%(T)s:367681 בְּ, :367682 אָזְנֵי; ugyanott :367693)'),
    ('H8034', '9', 'עְבָאוֺת', 'צְבָאוֺת',
     'ע/צ csere: az Ámós 4:13 יְהוָה אֱלֹהֵי־צְבָאוֹת שְׁמוֹ (%(T)s:422659 צְבָאוֹת)'),
]


def kezi_betucsere_sorok(stat):
    sorok = {(x['strong'], x['sorszam']): x for x in tabla_sorok()}
    ki = []
    for st, sz, forras_alak, javitott, indok in KEZI_BETUCSERE:
        r = sorok.get((st, sz))
        if r is None:
            raise SystemExit('HIBA: a kézi betűcsere-sor szakaszsora nem található: %s %s' % (st, sz))
        szavak = HEBER_SZO.findall(unicodedata.normalize('NFD', r['szoveg']))
        alak = unicodedata.normalize('NFD', forras_alak)
        hol = [i for i, w in enumerate(szavak, 1) if w.strip('׳') == alak]
        if len(hol) != 1:
            raise SystemExit('HIBA: a kézi betűcsere-sor szava nem pontosan egyszer áll: %s %s %r (%d)' % (st, sz, forras_alak, len(hol)))
        stat['betucsere_kezi'] += 1
        ki.append([st, sz, r['bdb_id'], 'betucsere_kezi', str(hol[0]), '1', alak, unicodedata.normalize('NFD', javitott),
                   'javitva', 'kézi döntés: ' + indok % {'T': 'TAHOT_kivonat.tsv'}, 'manual'])
    return ki


def kezi_szoveg_sorok(stat):
    sorok = tabla_sorok()
    ki = []
    for st, horgony, hiba, forras_alak, javitott, indok in KEZI_SZOVEG:
        r = next((x for x in sorok if x['strong'] == st and horgony in x['szoveg']), None)
        if r is None:
            raise SystemExit('HIBA: a kézi szövegsor horgonya nem található: %s %r' % (st, horgony))
        stat['%s_kezi' % hiba] += 1
        ki.append([st, r['sorszam'], r['bdb_id'], hiba, '', '', forras_alak, javitott, 'javitva', indok, 'manual'])
    return ki


def kezi_sorok(stat):
    sorok = tabla_sorok()
    ki = []
    for st, horgony, hiba, forras_alak, javitott, indok in KEZI:
        r = next((x for x in sorok if x['strong'] == st and horgony in (x['jel'] + ' ' + x['szoveg'])), None)
        if r is None:
            raise SystemExit('HIBA: a kézi sor horgonya nem található: %s %r' % (st, horgony))
        stat['kezi'] += 1
        ki.append([st, r['sorszam'], r['bdb_id'], hiba, '', '', forras_alak, javitott, 'kezi', indok, 'manual'])
    return ki


def fajl_szoveg(sorok, ts, ts_heber=None, ts_atiras=None, ts_vers=None, ts_tanu=None):
    fej = ['# GENERÁLT: eszkozok/bdb_jelolt/forras_javit.py --ts %s%s — kézzel nem szerkesztendő (F107, DT228 (a); séma: adat/SEMA.md, bdb_forras_javitas.tsv). A héber alakok NFD-ben (a heber_sorrend sorok a forrás alakjában).'
           % (ts, (' --ts-heber-sorrend %s' % ts_heber if ts_heber else '') + (' --ts-atiras %s' % ts_atiras if ts_atiras else '')
              + (' --ts-hivatkozott-vers %s' % ts_vers if ts_vers else '') + (' --ts-tanu %s' % ts_tanu if ts_tanu else '')
              + ' --sefaria-cache <a repón kívüli Sefaria-gyorsítótár; nélküle a rögzített Sefaria-ítéletek maradnak>'),
           '# forras: adat/bdb_szakaszok.tsv@%s + konkordancia/lexikonok_nyers/BDB.lexicon@%s (csak igazolás és darabhatár) + '
           'konkordancia/lexikonok_nyers/DictBDB.json@%s + konkordancia/TAHOT_kivonat.tsv@%s (heber_sorrend) + '
           'konkordancia/BDB_teljes_unabridged.tsv@%s + adat/bdb_vers_jelentes.tsv@%s (adatsorok, a fejléc nélkül; heber_sorrend, hivatkozott vers; F105) + kód@%s'
           % (sha256_fajl(TABLA)[:12], sha256_fajl(LEX_UT)[:12], sha256_fajl(JSON_UT)[:12], sha256_fajl(TAHOT_UT)[:12],
              sha256_fajl(BDB_EN_UT)[:12], sha256_adatsorok(VJ_UT)[:12], kod_hash()[:12]),
           '\t'.join(FEJLEC)]
    return '\n'.join(fej + ['\t'.join(s) for s in sorok]) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ts', default=datetime.date.today().isoformat())
    ap.add_argument('--ts-heber-sorrend', help='a heber_sorrend sorok proveniencia-ts-e (alap: --ts)')
    ap.add_argument('--ts-atiras', help='az atiras sorok proveniencia-ts-e (alap: --ts)')
    ap.add_argument('--ts-hivatkozott-vers', help='a hivatkozott-vers-próbával javított heber_sorrend sorok ts-e (alap: --ts; F105)')
    ap.add_argument('--ts-tanu', help='a tanús döntésű pe_mem és a res_dalet sorok ts-e (alap: --ts; F185 P4)')
    ap.add_argument('--sefaria-cache', default=None, help='a Sefaria-válaszok gyorsítótára (a repón kívül; alap: BDB_SEFARIA_CACHE)')
    ap.add_argument('--meres', action='store_true')
    ap.add_argument('--ellenoriz', action='store_true')
    a = ap.parse_args()
    sorok, stat = general(a.ts, a.ts_heber_sorrend, a.ts_atiras, a.ts_hivatkozott_vers, a.ts_tanu, a.sefaria_cache)
    print('sor: %d (pe_mem + kezi); %s; érintett Strong (javitva): %d' % (
        len(sorok), dict(stat), len(set(s[0] for s in sorok if s[8] == 'javitva'))))
    if a.meres:
        return 0
    szoveg = fajl_szoveg(sorok, a.ts, a.ts_heber_sorrend, a.ts_atiras, a.ts_hivatkozott_vers, a.ts_tanu)
    if a.ellenoriz:
        with open(KI_UT, encoding='utf-8', newline='') as f:
            if f.read() != szoveg:
                print('ELTÉR: %s' % KI_UT)
                return 1
        print('azonos: %s' % KI_UT)
        return 0
    with open(KI_UT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
    print('írva: %s' % KI_UT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
