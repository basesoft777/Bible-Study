#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_adatmero.py -- F241 KI22.1: az adatmérő tesztje.

(a) szabálypróbák kis, mesterséges bemeneten (minden Thayer-jelre jó és rossz eset);
(b) teljes mérés, egyezés a `naplok/ADATMERO_meres/referencia.tsv` értékeivel (ha a bemenet ujjlenyomata változott:
    „bemenet változott”, és a sor az élő régi számlálóval vetendő össze, nem a rögzített számmal);
(c) a régi számlálók külön folyamatban futtatott CLI-je ugyanazt a számot adja (legfeljebb 3 folyamat + a mérés);
(d) a commitolt táblák sorai egyeznek az újraszámolttal (ha a bemenet nem változott);
(e) olvasásszámláló (egy fájl sem kétszer; a gyorsítótár sorai sértetlenek);
(f) a két ellenőrző mód (`--itelet`, `--tetelek`) a hibás táblákon bukik, a jón átmegy;
(h) a BDB-jelölttábla mérői (L11, L12) saját kis mintán; hiányzó, üres, csak fejléces vagy más oszlopú bemenetnél hiba;
(g) egy ok-nál a kimenet utolsó sora `ÉRTÉK: <n>`, egyébként nincs ilyen sor.

Futtatás: python eszkozok/adatmero/teszt_adatmero.py   (kilépés 0 = zöld)
Kapcsolóval (`--ok A,B`, `--itelet <mappa>`, `--tetelek <mappa>`, `--elonezet <mappa>`) nem az önteszt fut, hanem a kért
mérés vagy táblaellenőrzés, az `adatmero.py` kilépési kódjával: ezt hívják a későbbi taskok ellenőrzői.
"""
import concurrent.futures
import contextlib
import glob
import hashlib
import importlib
import io
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
ESZKOZOK = os.path.dirname(ITT)
REPO = os.path.dirname(ESZKOZOK)
for _p in (ESZKOZOK, ITT):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import adatmero as A  # noqa: E402
import itelet  # noqa: E402
import szamlalo_pontossag  # noqa: E402
import tar as tarmod  # noqa: E402
import thayer_belso as tb  # noqa: E402

HIBAK = []
ESETEK = [0]


def elnyelo():
    """Eldobott kimenet; a régi modulok importkor `sys.stdout.reconfigure`-t hívnak, ezért TextIOWrapper."""
    return io.TextIOWrapper(io.BytesIO(), encoding='utf-8')


def allit(feltetel, nev):
    ESETEK[0] += 1
    if not feltetel:
        HIBAK.append(nev)
        print('  BUKÁS: ' + nev)


# --- (a) szabálypróbák ---------------------------------------------------------------------------------------------
def proba_szabalyok():
    ts = {'Mt 1:1': {'G0001'}, 'Mt 2:2': {'G0002'}}
    lemmak = {'G0001': {'αλφα'}}
    lxx = {'1Móz 1:1': ({1}, set()), '1Móz 1:2': ({9}, {'αλφα'}), '1Móz 1:3': ({9}, {'βητα'})}
    usz = {'Mt'}

    def o(v, konyv='1Móz', prov='', st='G0001'):
        return tb.hivatkozas_osztaly({'strong': st, 'karoli_vers': v, 'konyv': konyv, 'proveniencia': prov}, ts,
                                     lemmak, lxx, usz)

    allit(o('Mt 1:1', 'Mt') == 'igazolt', 'hivatkozás: a szó a versben van: igazolt')
    allit(o('Mt 2:2', 'Mt') == 'usz_hiv_szo_nincs', 'hivatkozás: az ÚSZ-versben nincs a szó')
    allit(o('1Móz 1:1') == 'nem_usz_hiv/osz_lxx_ott', 'ÓSZ: az LXX-ben Strong-számmal ott')
    allit(o('1Móz 1:2') == 'nem_usz_hiv/osz_lxx_ott', 'ÓSZ: az LXX-ben szótővel ott')
    allit(o('1Móz 1:3') == 'nem_usz_hiv/osz_lxx_nincs_ott', 'ÓSZ: az LXX-ben nincs ott')
    allit(o('1Móz 9:9') == 'nem_usz_hiv/osz_lxx_nem_merheto', 'ÓSZ: nincs LXX-adat a versre')
    allit(o('', prov='nem_bibliai') == 'nem_usz_hiv/apokrif', 'nem bibliai mű')
    allit(o('') == 'nem_usz_hiv/karoli_hely_nincs', 'a hely egyik táblában sincs')
    rom = {'strong': 'G0026', 'karoli_vers': '', 'konyv': 'Róm', 'fejezet': '8', 'vers': '39', 'proveniencia': ''}
    allit(tb.hivatkozas_osztaly(rom, {'Róm 8:39': {'G0026'}}, {}, {}, {'Róm'})
          == 'nem_usz_hiv/karoli_szam_nincs_szo_ott', 'létező vers, a Károli számozásában nincs, a szó ott')
    allit(tb.hivatkozas_osztaly(rom, {'Róm 8:39': {'G9999'}}, {}, {}, {'Róm'})
          == 'nem_usz_hiv/karoli_szam_nincs_szo_nincs', 'létező vers, a szó nincs ott')
    ism = [{'kulcs': 'a'}, {'kulcs': 'a'}, {'kulcs': 'b'}]
    tb.egyedi_kulcsok(ism)
    allit([x['kulcs'] for x in ism] == ['a', 'a (2)', 'b'], 'ismétlődő kulcs utótagot kap')
    allit(o('Mt 9:9', 'Mt') == 'nem_usz_hiv/usz_vers_nincs_tagnt', 'ÚSZ-vers, amely a TAGNT-ban nincs')

    ismert = {'λογοσ'}
    allit(tb.gorog_ismeretlen('a λόγος szó', ismert) == [], 'görög: ismert alak nem találat (ékezet, ς)')
    allit([x for x, _n in tb.gorog_ismeretlen('a λογξος szó', ismert)] == ['λογξος'], 'görög: ismeretlen alak')
    allit(tb.gorog_ismeretlen('ξξ és a', ismert) == [], 'görög: 3 betűnél rövidebb nem számít')

    for nev, rossz, jo in (('ures_zarojel', 'a ( ) b', 'a (x) b'), ('vesszo_pontosvesszo', 'a, ; b', 'a; b'),
                           ('cf_zaro', '(cf. )', '(cf. Mt)'), ('cf_irasjel', 'cf. ; x', 'cf. x;'),
                           ('ket_vesszo', 'a,, b', 'a, b')):
        allit([x[0] for x in tb.kieso_talalatok(rossz)] == [nev], 'kieső %s: talál' % nev)
        allit(tb.kieso_talalatok(jo) == [], 'kieső %s: nem talál' % nev)
    allit(tb.kieso_talalatok('see )') == [], 'kieső: a see_zaro nem része')

    allit(tb.zarojel_paratlan('egy (nyitott zárójel'), 'zárójel: páratlan')
    allit(not tb.zarojel_paratlan('egy (zárt) zárójel'), 'zárójel: páros')

    allit(tb.filemon_jelolt({'proveniencia': 'forras=x (fejléc, filemon_atkulcs)'}), 'Filemon: átkulcsolt')
    allit(not tb.filemon_jelolt({'proveniencia': 'forras=x (fejléc)'}), 'Filemon: nem átkulcsolt')

    import folt_szamlalo as F
    alakok = {'קללה'}
    allit(F.heber_ismeretlen('כללה', alakok), 'héber: ismeretlen szóalak')
    allit(not F.heber_ismeretlen('קללה', alakok), 'héber: ismert szóalak')
    allit(not F.heber_ismeretlen('וקללה', alakok), 'héber: előtaggal ismert')
    allit(tb.heber_alak_allapot(None) == 'jelolt' and tb.heber_alak_allapot('NEM_HIBA') == 'nem_hiba'
          and tb.heber_alak_allapot('NYITOTT') == 'nyitott', 'héber: az ítélet állapota')

    # KI23.14: a négy szabály
    ts_ = {'Mt 1:2': {'G0001'}}
    lxx_ = {'Zsolt 23:1': ({7}, set())}
    b = lambda o, st, hely, sz='': tb.szabaly_besorolas(o, st, hely, ts_, {'G0001'}, {}, lxx_, tb.cimszo('G9999 — δοῦλος'),
                                                        {'Mt 1:1': {'δουλοσ'}}, sz)
    allit(b('nem_usz_hiv/osz_lxx_ott', 'G0007', 'Zsolt 22:1') == ('besorolt', 'lxx_igazolt'), 'szabály: LXX igazolt')
    allit(b('nem_usz_hiv/osz_lxx_nincs_ott', 'G0007', 'Zsolt 22:1') == ('besorolt', 'zsoltar_szamozas'),
          'szabály: zsoltár eggyel később')
    allit(b('nem_usz_hiv/osz_lxx_nincs_ott', 'G0007', 'Zsolt 23:1') == ('jelolt', ''), 'szabály: zsoltár nincs')
    allit(b('nem_usz_hiv/osz_lxx_nincs_ott', 'G0007', 'Jer 22:1') == ('jelolt', ''), 'szabály: csak zsoltár')
    allit(b('usz_hiv_szo_nincs', 'G9999', 'Mt 1:1') == ('besorolt', 'strong_nincs_tagnt'), 'szabály: Strong nincs')
    allit(b('usz_hiv_szo_nincs', 'G0001', 'Mt 1:1') == ('jelolt', 'szomszed_vers'), 'szabály: szomszéd csak jelöl')
    allit(b('usz_hiv_szo_nincs', 'G9999', 'Mt 1:7') == ('jelolt', 'strong_nincs_tagnt_cimszo_nincs'),
          'szabály: a címszó nincs a versben')
    allit(b('nem_usz_hiv/osz_lxx_ott', 'G0007', '1Móz 15:2', 'Gen 15:2 Macc. 7:9') == ('jelolt', 'konyvszam_olvadt'),
          'szabály: olvadt könyvszám nem besorolható')
    allit(b('nem_usz_hiv/osz_lxx_ott', 'G0007', '1Móz 15:2', 'Gen 15:2; 2 Macc. 7:9')[0] == 'besorolt',
          'szabály: elválasztott Macc besorolható')
    allit(b('usz_hiv_szo_nincs', 'G0001', 'Mt 1:9') == ('jelolt', ''), 'szabály: nem szomszéd')
    allit(b('gorog_ismeretlen', 'G9999', 'x') == ('jelolt', ''), 'szabály: görög alakra nincs')


    # L11: a két jel szabálya
    jav = 'a héber Biblia nem dönt: gépi javítás nincs (DT445); a szabály javaslata: '
    for nev, alak, javaslat, jel in (
            ('egy szó', '׳שׁ', 'שׁ׳', 'geres_helyzet'),
            ('geressel egybeírt két elem, fordított sorrend', 'י׳ע', 'ע׳י', 'heber_sorrend'),
            ('csak sziglumok', 'ᵑ9 ᵑ7', 'ᵑ7 ᵑ9', 'sziglum_helyzet'),
            ('egy szó és sziglum', 'וַיְדַבֵּר ᵑ0', 'ᵑ0 וַיְדַבֵּר', 'sziglum_helyzet'),
            ('több szó, sziglum, azonos szórend', 'ᵐ5 ׳ד הַקָּדִים', 'ד ᵐ5׳ הַקָּדִים', 'sziglum_helyzet'),
            ('sziglum, de fordított szórend', 'אָבִי בֵּית ᵐ5', 'ᵐ5 בֵּית אָבִי', 'heber_sorrend'),
            ('két szó, azonos betűsorrendű javaslat', '׳א גדולה', 'א׳ גדולה', 'geres_helyzet'),
            ('fordított szórend', 'אָבִי בֵּית', 'בֵּית אָבִי', 'heber_sorrend'),
            ('makkeffel határolt két szó, fordítva', 'אָבִי־בֵּית', 'בֵּית אָבִי', 'heber_sorrend'),
            ('szórend geressel', 'מּ ׳אֵת', 'אֵת מּ׳', 'heber_sorrend')):
        allit(A.l11_jel(alak, jav + javaslat) == jel, 'L11 %s: %s' % (nev, jel))
    allit(A.l11_jel('אָבִי בֵּית', 'nincs benne javaslat') == 'heber_sorrend', 'L11 javaslat nélkül, két szó')
    allit(A.l11_jel('אָבִי', '') == 'geres_helyzet', 'L11 javaslat nélkül, egy szó')
    allit(A.l11_jel('תִּפְצָרָה׳צ', jav + 'צ׳תִּפְצָרָה') == 'heber_sorrend', 'L11 geressel egybeírt két szó, '
                                                                        'fordított sorrend')
    allit(A.l11_jel('׳וָאֲאַבּ', jav + 'וָאֲאַבּ׳') == 'geres_helyzet', 'L11 egy rövidítés')
    allit(A.l11_jel('שֶׁקֶל שָׁקַל,', jav + 'שָׁקַל, שֶׁקֶל') == 'heber_sorrend', 'L11 csak pontozásban eltérő '
                                                                          'szópár cseréje')
    allit(A.l11_jel('וֶלֶד וָלָד,', jav + 'וָלָד, וֶלֶד') == 'heber_sorrend', 'L11 pontozott szópár, vesszővel')
    allit(A.l11_jel('׳א מַיִם', jav + 'א׳ מַיִם') == 'geres_helyzet', 'L11 pontozott sor, csak a geres mozdul')
    for alak, javitott, jel in (('יַפְרִחַ', 'מֵרֵיחַ', 'heber_sorrend'), ('מֵרֵיחַ,', 'יַפְרִחַ,', 'heber_sorrend'),
                                ('׳בנה', 'בנה׳', 'geres_helyzet'), ('פ ׳קֵדְמָה', 'קֵדְמָה פ׳', 'heber_sorrend'),
                                ('אָבִי בֵּית', 'אָבִי׳ בֵּית', 'geres_helyzet'), ('אָבִי', '', 'geres_helyzet'),
                                ('אָבִי', 'Syriac', 'geres_helyzet')):
        allit(A.l11_jel(alak, 'nyersen áll', javitott) == jel, 'L11 javitott_alak: %s → %s: %s' % (alak, javitott, jel))


JELOLT_FEJ = ['strong', 'sorszam', 'bdb_id', 'hiba', 'szo_sorszam', 'elofordulas', 'forras_alak', 'javitott_alak', 'allapot',
              'indok', 'proveniencia', 'tanu']


def _jelolt_sorok(ut):
    """[(hiba, allapot, forras_alak, indok)] a jelölttáblából, az adatmérőtől független olvasással."""
    with open(ut, encoding='utf-8') as f:
        s = [x.rstrip('\r\n').split('\t') for x in f if x.strip() and not x.startswith('#')]
    i = [s[0].index(n) for n in ('hiba', 'allapot', 'forras_alak', 'indok', 'javitott_alak')]
    return [tuple(r[j] for j in i) for r in s[1:]]


def proba_bdb_jelolt(ideig):
    """(h) Az L11 és az L12 jelöltjei kis mintán, és a hiányzó bemenet hibája (nincs csendes nulla)."""
    gy = os.path.join(ideig, 'jelolt')
    ut = os.path.join(gy, *A.BDB_JELOLT.split('/'))
    os.makedirs(os.path.dirname(ut))

    def ir(sorok, fej=JELOLT_FEJ):
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write('# fejléc\n' + ''.join('\t'.join(x) + '\n' for x in ([fej] if fej else []) + sorok))

    def sor(strong, hiba, alak, allapot='jelolt_marad', javaslat=''):
        return [strong, '2', 'BDB1', hiba, '', '1', alak, '', allapot,
                'nem dönt' + ('; ' + A.L11_JAVASLAT + javaslat if javaslat else ''), 'p', '']

    ir([sor('H0001', 'heber_sorrend', 'אָבִי בֵּית', javaslat='בֵּית אָבִי'), sor('H0001', 'heber_sorrend', 'אָבִי בֵּית'),
        sor('H0002', 'heber_sorrend', '׳שׁ', javaslat='שׁ׳'), sor('H0003', 'heber_sorrend', 'אָבִי בֵּית', 'valodi_sorrend'),
        sor('H0004', 'pe_mem', 'מפגי'), sor('H0004', 'pe_mem', 'מפגי', 'valodi_mem'), sor('H0005', 'res_dalet', 'ארני'),
        sor('H0006', 'heber_sorrend+hivatkozas', 'אָבִי בֵּית Gen'), sor('H0007', 'hivatkozas', 'Gen')])
    m = A.Meres(gyoker=gy)
    sorok, o = m._l11()
    allit([(s['jel'], s['kulcs'], s['hely']) for s in sorok] == [
        ('heber_sorrend', 'H0001 2: אָבִי בֵּית', A.BDB_JELOLT + ':3'),
        ('heber_sorrend', 'H0001 2: אָבִי בֵּית #2', A.BDB_JELOLT + ':4'),
        ('geres_helyzet', 'H0002 2: ׳שׁ', A.BDB_JELOLT + ':5')], 'jelölttábla: az L11 sorai a kis mintán: %s' % sorok)
    allit(A._ertek('L11-SORREND', sorok, o) == 2 and o['jelolt'] == 3 and o['forras'] == A.BDB_JELOLT,
          'jelölttábla: L11 ÉRTÉK 2, jelölt 3: %s' % o)
    allit('heber_sorrend+hivatkozas 1' in o['megjegyzes'], 'jelölttábla: az összetett okú sor megnevezve: %s' % o['megjegyzes'])
    l12 = m._forras_javitas('L12-BETUCSERE', ('pe_mem', 'res_dalet', 'atiras'))
    allit([(s['jel'], s['strong']) for s in l12] == [('pe_mem', 'H0004'), ('res_dalet', 'H0005')],
          'jelölttábla: az L12 jelöltjei a kis mintán: %s' % l12)

    def bukik(nev, hiv, mit=A.BDB_JELOLT):
        try:
            hiv()
        except (FileNotFoundError, ValueError) as e:
            allit(mit in str(e), 'hiányzó bemenet (%s): a hiba megnevezi: %s' % (nev, e))
        else:
            allit(False, 'hiányzó bemenet (%s): csendben lefut' % nev)

    for nev, tesz in (('csak fejléc', lambda: ir([])), ('üres', lambda: ir([], None)),
                      ('más oszlopok', lambda: ir([['x', 'y']], ['a', 'b'])), ('nincs fájl', lambda: os.remove(ut))):
        tesz()
        bukik('L11, ' + nev, m._l11)
        bukik('L12, ' + nev, lambda: m._forras_javitas('L12-BETUCSERE', ('pe_mem',)))
    bukik('ujjlenyomat', lambda: A.Meres(gyoker=gy).bemenet_hash('L11-SORREND'))
    for kulcs, mintak in A.BEMENETEK.items():       # megszűnt tábla ne maradjon a deklarált bemenetek közt
        for minta in mintak:
            allit(glob.glob(os.path.join(REPO, *minta.split('/'))), 'a deklarált bemenet létezik: %s: %s' % (kulcs, minta))


def proba_l11_elo(m):
    c = {}
    for s in m.eredmeny['L11-SORREND'][0]:
        c[s['jel']] = c.get(s['jel'], 0) + 1
    darab = sum(x[:2] == ('heber_sorrend', 'jelolt_marad') for x in _jelolt_sorok(os.path.join(REPO, *A.BDB_JELOLT.split('/'))))
    allit(set(c) == {'heber_sorrend', 'geres_helyzet', 'sziglum_helyzet'} and sum(c.values()) == darab,
          'L11: a három jel összege a tábla sorszáma (%d): %s' % (darab, c))


def proba_szabaly_sorok():
    """A `szabaly_sorok` mesterséges táblán (KI22.16): jelek, `el`, egybeesés, elavult cella_hash; az ÉRTÉK-képlet."""
    hash_ = importlib.import_module('bdb_szabaly').cella_hash
    cellak = {'H1': 'cella'}

    def sor(poz, jel, **kw):
        d = {'strong': 'H1', 'poz': str(poz), 'jel': jel, 'mai_alak': 'a%d' % poz, 'javasolt_vaz': 'b', 'csere': 'c',
             'vers': 'v', 'cella_hash': hash_('cella')}
        d.update(kw)
        return (poz, d)

    tabla = [sor(1, 'egy_csere'), sor(2, 'egy_csere'), sor(3, 'egy_csere'), sor(4, 'betoldas'), sor(5, 'ket_csere')]
    uj, elavult, szaml, _a = A.szabaly_sorok('L12-BETUCSERE', 'x.tsv', tabla, cellak, lambda d: d['poz'] not in ('2', '4'),
                                         lambda d: d['poz'] == '3', ('egy_csere', 'ket_csere'))
    allit([s['jel'] for s in uj] == ['szabaly_egy_csere', 'nyitott_betoldas', 'szabaly_ket_csere'],
          'szabaly_sorok: a nem élő és a hiba-sorral egybeeső számító sor kimarad, a nem számító megmarad')
    allit(elavult == 0 and all(s['allapot'] == 'jelolt' for s in uj) and uj[0]['kulcs'] == 'H1 @1 a1',
          'szabaly_sorok: jelölt, egyedi `Strong @poz alak` kulcs')
    allit(szaml[('egy_csere', 'nem_el')] == 1 and szaml[('egy_csere', 'egybeesik')] == 1, 'szabaly_sorok: számok')
    _u, elavult, _s, _a = A.szabaly_sorok('L12-BETUCSERE', 'x.tsv', [sor(1, 'egy_csere', cella_hash='x'),
                                                                 sor(2, 'egy_csere', strong='H9')], cellak,
                                      lambda d: True, lambda d: False, ('egy_csere',))
    allit(elavult == 2 and not _u, 'szabaly_sorok: eltérő vagy hiányzó cella → elavult')
    o = {'meres': 'MERT', 'hiba': 10}
    allit(A._ertek('L12-BETUCSERE', uj + [{'allapot': 'jelolt', 'jel': 'pe_mem'}], o) == 12,
          'ÉRTÉK: L12 = hiba + a `szabaly_` jelű jelöltek')
    allit(A._ertek('BDB-VERSHIV', uj, o) == 12 and A._ertek('L11-SORREND', uj, o) == 10
          and A._ertek('L12-BETUCSERE', uj, {'meres': 'ELAVULT', 'hiba': ''}) is None,
          'ÉRTÉK: VERSHIV ugyanígy; L11 nem számol `szabaly_` jelet; ELAVULT-nál nincs')


def proba_nem_hiba():
    """A kézi `nem_hiba` sor nem számít; a számító sorra nem illő (árva) sor kulcsa visszajön."""
    hash_ = importlib.import_module('bdb_szabaly').cella_hash
    d = {'strong': 'H1', 'poz': '1', 'jel': 'egy_csere', 'mai_alak': 'a', 'javasolt_vaz': 'b', 'csere': 'c',
         'vers': 'v', 'cella_hash': hash_('cella')}
    tabla = [(1, d), (2, dict(d, poz='2')), (3, dict(d, poz='3', jel='betoldas'))]
    nh = {('H1', '1', 'a'): 'indok', ('H1', '3', 'a'): 'x', ('H1', '9', 'a'): 'y', ('H1', '2', 'z'): 'w'}
    uj, _e, _s, arva = A.szabaly_sorok('L12-BETUCSERE', 'x', tabla, {'H1': 'cella'}, lambda d: False, lambda d: False,
                                       ('egy_csere',), nh)
    allit([(s['allapot'], s['tanu']) for s in uj[:1]] == [('nem_hiba', 'indok')] and len(uj) == 2
          and A._ertek('L12-BETUCSERE', uj, {'meres': 'MERT', 'hiba': 0}) == 0, 'nem_hiba: az indok a tanu, nem számít')
    allit(arva == [('H1', '2', 'z'), ('H1', '3', 'a'), ('H1', '9', 'a')],
          'nem_hiba: árva az eltérő alak, a nem számító jel és a hiányzó hely: %s' % arva)


def proba_tabla_or(ideig):
    """A tábla-őr mesterséges fában: jó tábla → None, minden rontás → ok."""
    gy = os.path.join(ideig, 'or')
    h = lambda u: tarmod.Tar((gy,)).hash12(u)

    def ir(rel, t):
        ut = os.path.join(gy, *rel.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(t)

    for rel in A.SZABALY_OR:
        ir(rel, rel)
    forras = '# forras: adat/bdb_szakaszok.tsv@rossz + ' + ' + '.join(
        '%s@%s' % (r, h(os.path.join(gy, *r.split('/')))) for r in A.SZABALY_OR)
    jo = [forras, '# sorok: 1', 'strong\tpoz', 'H1\t1']

    def egy(sorok, fejsorok=()):
        ir('t.tsv', '\n'.join(sorok) + '\n')
        return A.tabla_or(gy, h, 't.tsv', fejsorok)

    allit(egy(jo) is None, 'tábla-őr: jó tábla (a bdb_szakaszok hash nem számít): %s' % egy(jo))
    for nev, sorok in (('sorszám', [forras, '# sorok: 2', 'strong\tpoz', 'H1\t1']),
                       ('csonka', jo[:3]), ('üres', [forras, '# sorok: 0', 'strong\tpoz']),
                       ('nincs forras', jo[1:]), ('nincs sorok', [jo[0]] + jo[2:]),
                       ('hash', [forras.replace('@', '@0'), *jo[1:]])):
        allit(egy(sorok) is not None, 'tábla-őr bukik: ' + nev)
    allit(egy(jo, ('lefedetlen:',)) is not None, 'tábla-őr bukik: hiányzó kért fejlécsor')
    allit(A.tabla_or(gy, h, 'nincs.tsv') is not None, 'tábla-őr bukik: hiányzó tábla')
    egy(jo)
    ir(A.SZABALY_OR[1], 'mas')
    allit(A.tabla_or(gy, h, 't.tsv') is not None, 'tábla-őr bukik: megváltozott bemenet')


def _szabaly_ok(ok):
    ki = elnyelo()
    with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(elnyelo()):
        rc = A.main(['--ok', ok, '--elonezet', ''])
    ki.flush()
    return rc, ki.buffer.getvalue().decode('utf-8')


def proba_elavult():
    eredeti = A.L12_TABLA, A.VERSHIV_TABLA, A.Meres._szamozott
    A.L12_TABLA = A.VERSHIV_TABLA = 'naplok/TANU_meres/nincs_ilyen.tsv'
    try:
        for ok in ('L12-BETUCSERE', 'BDB-VERSHIV'):
            rc, s = _szabaly_ok(ok)
            allit(rc == 3 and 'ELAVULT' in s and 'hiányzó tábla' in s and 'ÉRTÉK:' not in s,
                  '%s: hiányzó tábla → ELAVULT' % ok)
    finally:
        A.L12_TABLA, A.VERSHIV_TABLA = eredeti[:2]

    def arvas(self, *reszek):
        ki = eredeti[2](self, *reszek)
        if reszek[-1] == 'bdb_szabaly_nem_hiba.tsv':
            ki = ki + [(0, {'ok_id': o, 'strong': 'H9999', 'poz': '1', 'alak': 'x', 'indok': 'y'})
                       for o in ('L12-BETUCSERE', 'BDB-VERSHIV')]
        return ki

    A.Meres._szamozott = arvas
    try:
        for ok in ('L12-BETUCSERE', 'BDB-VERSHIV'):
            rc, s = _szabaly_ok(ok)
            allit(rc == 3 and 'árva nem_hiba' in s and 'H9999 @1' in s and 'ÉRTÉK:' not in s,
                  '%s: árva nem_hiba sor → ELAVULT' % ok)
    finally:
        A.Meres._szamozott = eredeti[2]


def proba_elavult_cella():
    eredeti = A.Meres._szamozott

    def rontott(self, *reszek):
        ki = eredeti(self, *reszek)
        if reszek[-1].startswith('bdb_szabaly_'):
            ki = [(ki[0][0], dict(ki[0][1], cella_hash='0'))] + ki[1:]
        return ki

    A.Meres._szamozott = rontott
    try:
        for ok in ('L12-BETUCSERE', 'BDB-VERSHIV'):
            ki = elnyelo()
            with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(elnyelo()):
                rc = A.main(['--ok', ok, '--elonezet', ''])
            ki.flush()
            s = ki.buffer.getvalue().decode('utf-8')
            allit(rc == 3 and 'ELAVULT' in s and '1 táblasor' in s and 'ÉRTÉK:' not in s,
                  '%s: elavult cella_hash → ELAVULT, 3-as kilépés, nincs ÉRTÉK (rc %s)' % (ok, rc))
    finally:
        A.Meres._szamozott = eredeti


def proba_szabaly_elo(m):
    """Ellenpróba a teljes adaton: a KI22.6 VALÓDI L12-helyei, Zsolt 118:12 és a három VERSHIV-hely a mérésben."""
    n = lambda s: unicodedata.normalize('NFC', s)
    l12, o = m.eredmeny['L12-BETUCSERE']
    with open(os.path.join(REPO, 'naplok', 'K54_meres', 'L12-BETUCSERE__2026-12-22_ki226.tsv'), encoding='utf-8') as f:
        itelet = [x.rstrip('\n').split('\t') for x in f if x.startswith('konkordancia/')]
    helyek = [x for x in itelet if x[3] in ('VALÓDI', 'ÁLNEGATÍV')]
    hianyzik = []
    for x in helyek:
        sor = 'konkordancia/BDB_teljes_unabridged.tsv:' + x[1]
        alak = n(re.search('`([^`]+)`', x[5]).group(1))
        st = next((s['strong'] for s in l12 if s['hely'] == sor), None)
        if st is None:
            with open(os.path.join(REPO, 'konkordancia', 'BDB_teljes_unabridged.tsv'), encoding='utf-8') as f:
                st = f.read().split('\n')[int(x[1]) - 1].split('\t')[0]
        if not any(s['strong'] == st and s['allapot'] in ('hiba', 'jelolt') and s['alak']
                   and (n(s['alak']) in alak or alak in n(s['alak'])) for s in l12):
            hianyzik.append((st, alak))
    allit(len(helyek) == 16 and not hianyzik, 'ellenpróba L12: mind a 16 hely a mérésben: %s' % hianyzik)
    allit([s['jel'] for s in l12 if s['strong'] == 'H6975' and n(s['alak']) == n('בְּאֵשׁ')] == ['szabaly_egy_csere'],
          'L12: Zsolt 118:12 `בְּאֵשׁ` a szabály találata')
    allit([s['allapot'] for s in l12 if s['strong'] == 'H0374' and n(s['alak']) == n('אושׁ')] == ['nem_hiba'],
          'L12: a H0374 `אושׁ` nem_hiba')
    for ok in ('L12-BETUCSERE', 'BDB-VERSHIV'):
        sorok, o = m.eredmeny[ok]
        allit(o['meres'] == 'MERT' and A._ertek(ok, sorok, o) == o['hiba'] + sum(
            1 for s in sorok if s['jel'].startswith('szabaly_') and s['allapot'] == 'jelolt'), '%s: ÉRTÉK = hiba + szabály-jelöltek' % ok)
        with open(os.path.join(REPO, *A.NEM_HIBA_TABLA.split('/')), encoding='utf-8') as f:
            kezi = sum(x.startswith(ok + '\t') for x in f)
        allit(sum(s['allapot'] == 'nem_hiba' and s['jel'].startswith('szabaly_') for s in sorok) == kezi > 0,
              '%s: mind a %d kézi nem_hiba sor a mérésben' % (ok, kezi))
        kulcsok = [s['kulcs'] for s in sorok if s['jel'].startswith(('szabaly_', 'nyitott_'))]
        allit(len(kulcsok) == len(set(kulcsok)), '%s: a szabály-sorok kulcsa egyedi' % ok)
    v = m.eredmeny['BDB-VERSHIV'][0]
    allit(sum(1 for s in v if s['allapot'] == 'hiba') == 3 and not [
        s for s in v if s['jel'].startswith('szabaly_') and s['kulcs'].startswith(
            ('H7843 @4549 ', 'H8034 @527 ', 'H7121 @8086 '))], 'VERSHIV: a három ismert hely egyszer számít')


def proba_illesztes(m):
    """Az ILLESZTES-ELVESZETT értéke a leltar saját `--ertek lapgen_pelda` száma."""
    p = subprocess.run([sys.executable, 'eszkozok/illesztes/leltar.py', '--ertek', 'lapgen_pelda'], cwd=REPO,
                       capture_output=True, text=True, encoding='utf-8', timeout=900)
    leltar = szamlalo_pontossag.szamlalo_kimenet_ertelmez(p.stdout)
    sorok, o = m.eredmeny['ILLESZTES-ELVESZETT']
    allit(leltar is not None and leltar[0] == o['hiba'] == len(sorok) == A._ertek('ILLESZTES-ELVESZETT', sorok, o),
          'ILLESZTES-ELVESZETT: ÉRTÉK = a leltar száma (%s / %s)' % (o['hiba'], leltar))


# --- (c) régi számlálók külön folyamatban --------------------------------------------------------------------------
def regi_parancsok():
    ki = {}
    for ok in A.FOLT_OKOK:
        c = ['eszkozok/folt_szamlalo.py', '--ok', ok]
        if ok == 'KAROLI-SZOTARI-ALAK':
            c.append('--teljes')
        ki[ok] = c
    for ok, kulcs in A.HIBAOK.items():
        if ok != 'pontcim_lap_jelolt':
            ki[ok] = ['eszkozok/hibaok_szamlalo.py', '--ok', kulcs]
    return ki


def regi_futtat(cmd):
    p = subprocess.run([sys.executable] + cmd, cwd=REPO, capture_output=True, text=True, encoding='utf-8',
                       errors='replace', timeout=900)
    if p.returncode:
        return None, {}, p.stderr[-800:]
    sorok = [x.strip() for x in p.stdout.split('\n') if x.strip()]
    nyitott = {}
    for x in sorok:
        m = re.match(r'^\S+ nyitott: (\d+)$', x)
        if m:
            nyitott['nyitott'] = int(m.group(1))
    return int(sorok[-1]), nyitott, ''


def vart_regi(m, ok):
    """A mért érték, amelynek a régi CLI utolsó számával egyeznie kell."""
    o = m.eredmeny[ok][1]
    if ok == 'BDB-HIVATKOZAS-STRONG-NINCS':
        return o['jelolt']
    if ok == 'pontcim' and re.search(r'besorolatlan=[1-9]|elavult_itelet=[1-9]', o['megjegyzes']):
        return o['jelolt']
    return o['hiba']


# --- (b) referencia ------------------------------------------------------------------------------------------------
def referencia():
    ut = os.path.join(REPO, A.ADAT_MAPPA, 'referencia.tsv')
    with open(ut, encoding='utf-8') as f:
        s = [x.rstrip('\r\n').split('\t') for x in f if x.strip() and not x.startswith('#')]
    return [dict(zip(s[0], r)) for r in s[1:]]


def proba_referencia(m, regi):
    valtozott = 0
    for r in referencia():
        ok, jel, egyseg = r['ok_id'], r['jel'], r['egyseg']
        kulcs = ok + ':' + jel.split('/')[0] if ok == 'THAYER-OCR' else ok
        if jel.startswith('hivatkozas_'):
            kulcs = 'THAYER-OCR:usz_hiv_szo_nincs'
        mert = m.ertek(ok, jel, egyseg)
        if m.bemenet_hash(kulcs) != r['bemenet_hash']:
            valtozott += 1
            if ok in regi and jel in ('hiba', 'jelolt'):
                v = regi[ok][0]
                print('  bemenet változott: %s %s (rögzített %s; élő régi számláló %s; mért %s)' % (ok, jel, r['vart'], v,
                                                                                              mert))
                allit(v == mert, 'bemenet változott: %s %s egyezik az élő régi számlálóval' % (ok, jel))
            else:
                print('  bemenet változott: %s %s (rögzített %s; mért %s; nincs élő régi számláló, az elvárt szám '
                      'frissítendő)' % (ok, jel, r['vart'], mert))
            continue
        allit(str(mert) == r['vart'], 'referencia: %s %s [%s] várt %s, mért %s' % (ok, jel, egyseg, r['vart'], mert))
    print('  referencia-sorok: %d, ebből bemenet változott: %d' % (len(referencia()), valtozott))


# --- (d) commitolt táblák ------------------------------------------------------------------------------------------
def adatsorok(ut):
    with open(ut, encoding='utf-8') as f:
        s = f.read().split('\n')
    forras = [x for x in s if x.startswith('# forras:')]
    adat = [x.split('\t') for x in s if x and not x.startswith('#')]
    if adat and adat[0][-1] == 'proveniencia':
        adat = [r[:-1] for r in adat]
    return forras, adat


def proba_tablak(m, ideig):
    m.ir(ts='2000-01-01', cel=ideig)
    for mappa, nev in ((A.ADAT_MAPPA, 'jeloltek.tsv'), (A.ADAT_MAPPA, 'osszesito.tsv'),
                       (A.THAYER_MAPPA, 'jeloltek.tsv'), (A.THAYER_MAPPA, 'osszesito.tsv')):
        regi, uj = os.path.join(REPO, mappa, nev), os.path.join(ideig, mappa, nev)
        allit(os.path.isfile(regi), 'a commitolt %s/%s megvan' % (mappa, nev))
        if not os.path.isfile(regi):
            continue
        fr, sr = adatsorok(regi)
        fu, su = adatsorok(uj)
        if fr != fu:
            # okonként: csak annak az oknak a sorai maradnak ki, amelynek a saját bemenete változott
            regi_h = {r[0]: r[-1] for r in adatsorok(os.path.join(REPO, A.ADAT_MAPPA, 'osszesito.tsv'))[1][1:]}
            valtozott = {ok for ok in regi_h if m.ok_hash(ok) != regi_h[ok]}
            print('  RÉSZLEGES: %s/%s, változott bemenetű okok, nem összevetve (a tábla elavult, --ir kell): %s' % (
                mappa, nev, ', '.join(sorted(valtozott)) or '-'))
            if mappa == A.THAYER_MAPPA:
                if 'THAYER-OCR' in valtozott:
                    continue
            else:
                sr, su = ([r for r in s if r[0] not in valtozott] for s in (sr, su))
        allit(sr == su, '%s/%s: a commitolt sorok egyeznek az újraszámolttal (%d / %d)' % (mappa, nev, len(sr), len(su)))
    with open(os.path.join(REPO, A.THAYER_MAPPA, 'MERHETETLEN.md'), encoding='utf-8') as f:
        egyezik = f.read() == m.merhetetlen
        if m.ok_hash('THAYER-OCR') == {r[0]: r[-1] for r in adatsorok(
                os.path.join(REPO, A.ADAT_MAPPA, 'osszesito.tsv'))[1][1:]}.get('THAYER-OCR'):
            allit(egyezik, 'a MERHETETLEN.md egyezik az újraszámolttal')


def proba_ir_hianyzo(m, ideig):
    """(i) Próbasértés: hiányzó bemenetnél vagy számítási hibánál az `ir` egyetlen táblát sem módosít."""
    cel = os.path.join(ideig, 'ir_proba')
    m.ir(ts='2000-01-01', cel=cel)

    def lenyomat():
        ki = {}
        for mappa, _d, fajlok in os.walk(cel):
            for nev in fajlok:
                with open(os.path.join(mappa, nev), 'rb') as f:
                    ki[os.path.join(mappa, nev)] = hashlib.sha256(f.read()).hexdigest()
        return ki

    elotte = lenyomat()
    allit(len(elotte) == 5, 'ir: öt kimenet, ideiglenes fájl nélkül: %s' % sorted(elotte))
    eredeti = A.BEMENETEK['K-INDOK']
    mer, ir = A.Meres.mer, A.Meres.ir
    A.BEMENETEK['K-INDOK'] = eredeti + ['adat/nincs_ilyen_tabla.tsv']
    try:
        try:
            m.ir(ts='2001-01-01', cel=cel)
        except FileNotFoundError as e:
            allit('nincs_ilyen_tabla' in str(e), 'ir: a hiba megnevezi a hiányzó bemenetet: %s' % e)
        else:
            allit(False, 'ir: hiányzó bemenettel lefut')
        # a `--ir` a mérés előtt megáll; a csonk véd attól, hogy hibás kódnál a próba a repó tábláit írja
        A.Meres.mer = A.Meres.ir = lambda self, *a, **k: allit(False, '--ir: hiányzó bemenettel továbbfut')
        hibaki = io.StringIO()
        with contextlib.redirect_stdout(elnyelo()), contextlib.redirect_stderr(hibaki):
            rc = A.main(['--ir', '--elonezet', ''])
        allit(rc == 2 and 'egyetlen tábla sem módosult' in hibaki.getvalue() and 'nincs_ilyen' in hibaki.getvalue(),
              '--ir hiányzó bemenettel: kilépés %s, %r' % (rc, hibaki.getvalue()[:200]))
    finally:
        A.BEMENETEK['K-INDOK'] = eredeti
        A.Meres.mer, A.Meres.ir = mer, ir

    def bukik():
        raise ValueError('próba: az utolsó tábla számítása elbukik')

    m.thayer_osszesito = bukik
    try:
        m.ir(ts='2001-01-01', cel=cel)
    except ValueError:
        pass
    else:
        allit(False, 'ir: a számítási hiba elveszett')
    finally:
        del m.thayer_osszesito
    allit(lenyomat() == elotte, 'ir: a megállt írás után minden tábla SHA-256-a változatlan')


# --- (e) olvasásszámláló -------------------------------------------------------------------------------------------
def proba_szamlalo_onmagaban(ideig):
    ut = os.path.join(ideig, 'x.tsv')
    with open(ut, 'w', encoding='utf-8') as f:
        f.write('a\tb\n')
    with tarmod.Olvasasszamlalo((ideig,)) as c:
        for _ in (1, 2):
            with open(ut, encoding='utf-8') as f:
                f.read()
    allit(c.tobbszor() and max(c.db.values()) == 2, 'a számláló a kétszeri olvasást kimutatja')
    with tarmod.Olvasasszamlalo((ideig,)) as c:
        with tarmod.Tar((ideig,)) as t:
            for _ in (1, 2):
                with open(ut, encoding='utf-8') as f:
                    allit(f.read() == 'a\tb\n', 'a gyorsítótárból olvasott tartalom egyezik')
            sorok = [['a', 'b']]

            class M:
                __name__ = 'proba'
                f = staticmethod(lambda: sorok)
            t.memoizal(M, 'f', lambda: None)
            M.f()
            allit(t.ellenoriz_sertetlenseg() == [], 'sértetlen gyorsítótár')
            sorok[0].append('c')
            allit(t.ellenoriz_sertetlenseg() != [], 'az átírt sor kimutatva')
    allit(c.db and not c.tobbszor(), 'gyorsítótárral egy fájlt egyszer olvas')


# --- (f) ellenőrző módok -------------------------------------------------------------------------------------------
def _ir(ut, fejlec, sorok):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(fejlec) + '\n')
        for s in sorok:
            f.write('\t'.join(s[k] for k in fejlec) + '\n')


def proba_ellenorzok(ideig):
    gy = os.path.join(ideig, 'gy')
    os.makedirs(os.path.join(gy, 'konkordancia'), exist_ok=True)
    os.makedirs(os.path.join(gy, 'adat'), exist_ok=True)
    with open(os.path.join(gy, 'adat', 'f.tsv'), 'w', encoding='utf-8') as f:
        f.write('G0001\thibas alak itt\nG0002\tmas szoveg\n')
    with open(os.path.join(gy, 'konkordancia', 'TAGNT_kivonat.tsv'), 'w', encoding='utf-8') as f:
        f.write('Mt 1:1\tG0001\ttanu szoveg\n')
    with open(os.path.join(gy, 'konkordancia', 'Thayer_teljes.tsv'), 'w', encoding='utf-8') as f:
        f.write('Mt 1:1\tG0001\ttanu szoveg\n')
    jo = {'kulcs': 'G0001|sz1', 'ok_id': 'THAYER-OCR', 'forras_fajl': 'adat/f.tsv', 'forras_alak': 'hibas alak',
          'itelet': 'hiba', 'javaslat': 'jo alak', 'tanu_fajl': 'konkordancia/TAGNT_kivonat.tsv', 'tanu_hely': 'Mt 1:1',
          'tanu_szoveg': 'tanu szoveg', 'megnezett_tanuk': '', 'kez': 'A', 'modell': 'sonnet', 'proveniencia': 'manual'}

    def fut(nev, fv, mappa):
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki):
            kod = fv(mappa, gy)
        return kod, ki.getvalue()

    def itelet_eset(nev, sorok, bukik, fejlec=itelet.ITELET_FEJLEC):
        d = os.path.join(ideig, 'i_' + nev)
        _ir(os.path.join(d, 't.tsv'), fejlec, sorok)
        kod, _ki = fut(nev, itelet.ellenoriz_itelet, d)
        allit(kod == (1 if bukik else 0), '--itelet %s: %s' % (nev, 'bukik' if bukik else 'átmegy'))
        return _ki

    ki = itelet_eset('jo', [jo, dict(jo, kez='B')], False)
    allit('kétszer igazolt: 1; ellentmondó: 0' in ki, '--itelet: kétszer igazolt számolva')
    allit('(beírható): 1' in ki, '--itelet: beírható sor számolva')
    ki = itelet_eset('ket_nem_hiba', [dict(jo, itelet='nem_hiba', javaslat=''), dict(jo, itelet='nem_hiba', javaslat='', kez='B')], False)
    allit('(beírható): 0' in ki, '--itelet: a két nem_hiba nem beírható')
    ki = itelet_eset('ellentmondo', [jo, dict(jo, kez='B', javaslat='mas')], False)
    allit('ellentmondó: 1' in ki, '--itelet: ellentmondó számolva')
    itelet_eset('rossz_forrasalak', [dict(jo, forras_alak='nincs ilyen')], True)
    itelet_eset('rossz_strong_sora', [dict(jo, kulcs='G0002|sz1')], True)
    itelet_eset('rossz_tanuszoveg', [dict(jo, tanu_szoveg='nincs ilyen')], True)
    itelet_eset('szkennelt_tanu', [dict(jo, tanu_fajl='konkordancia/Thayer_teljes.tsv')], True)
    for nem in ('adat/bdb_szakaszok.tsv', 'naplok/ADATMERO_meres/jeloltek.tsv', 'motivumok/HAMART-001.md',
                'konkordancia/BDB_teljes_unabridged.tsv', 'konkordancia/lexikonok_nyers/Thayer.lexicon'):
        allit(not itelet.tanu_e(nem), 'nem tanú: ' + nem)
    allit(itelet.tanu_e('konkordancia/TAHOT_kivonat.tsv') and itelet.tanu_e('konkordancia/Macula_heber_Genezis.tsv'),
          'a TAHOT és a Macula tanú')
    itelet_eset('ismeretlen_ok', [dict(jo, ok_id='NINCS-ILYEN')], True)
    itelet_eset('ures_tanu_szoveg', [dict(jo, tanu_szoveg=' ')], True)
    itelet_eset('javaslat_azonos', [dict(jo, javaslat=jo['forras_alak'])], True)
    ki = itelet_eset('ket_kulon_ok', [jo, dict(jo, kez='B', ok_id='L12-BETUCSERE')], False)
    allit('(beírható): 0' in ki, '--itelet: két különböző ok ítélete nem egymás második keze')
    itelet_eset('kez_szokozzel', [jo, dict(jo, kez=jo['kez'] + ' ')], True)
    itelet_eset('hiba_javaslat_nelkul', [dict(jo, javaslat='')], True)
    itelet_eset('hiba_tanu_nelkul', [dict(jo, tanu_fajl='', tanu_hely='', tanu_szoveg='')], True)
    itelet_eset('nyitott_tanuk_nelkul', [dict(jo, itelet='nyitott')], True)
    itelet_eset('ismetlodo', [jo, jo], True)
    itelet_eset('rossz_itelet', [dict(jo, itelet='talan')], True)
    itelet_eset('rossz_fejlec', [jo], True, fejlec=itelet.ITELET_FEJLEC[:-1])
    itelet_eset('ures', [], True)
    for nev in ('hianyzik', 'ures_mappa'):
        d = os.path.join(ideig, nev)
        if nev == 'ures_mappa':
            os.makedirs(d)
        allit(fut(nev, itelet.ellenoriz_itelet, d)[0] == 1, '--itelet: %s mappa bukik' % nev)
        allit(fut(nev, itelet.ellenoriz_tetelek, d)[0] == 1, '--tetelek: %s mappa bukik' % nev)

    tj = {'tetel': 't1', 'cikk': 'X-001', 'strong': 'G0001', 'fajta': 'adat', 'allapot': 'kesz', 'fajl': 'adat/f.tsv',
          'kulcs': 'G0001', 'bizonyitek': 'hibas alak itt', 'proveniencia': 'manual'}

    def tetel_eset(nev, sorok, bukik, fejlec=itelet.TETEL_FEJLEC):
        d = os.path.join(ideig, 't_' + nev)
        _ir(os.path.join(d, 't.tsv'), fejlec, sorok)
        allit(fut(nev, itelet.ellenoriz_tetelek, d)[0] == (1 if bukik else 0),
              '--tetelek %s: %s' % (nev, 'bukik' if bukik else 'átmegy'))

    tetel_eset('jo', [tj], False)
    tetel_eset('rossz_bizonyitek', [dict(tj, bizonyitek='nincs')], True)
    tetel_eset('ures_strong', [dict(tj, strong='')], True)
    tetel_eset('rossz_strong', [dict(tj, strong='G1')], True)
    tetel_eset('nincs_kulcs', [dict(tj, kulcs='G9999')], True)
    tetel_eset('rovid_bizonyitek', [dict(tj, bizonyitek=' ')], True)
    tetel_eset('csak_fejlec', [], True)
    tetel_eset('rossz_fajta', [dict(tj, fajta='egyeb')], True)
    tetel_eset('rossz_allapot', [dict(tj, allapot='talan')], True)
    tetel_eset('ismetlodo', [tj, tj], True)
    tetel_eset('nincs_fajl', [dict(tj, fajl='adat/nincs.tsv')], True)
    tetel_eset('rossz_fejlec', [tj], True, fejlec=itelet.TETEL_FEJLEC[:-1])


def proba_kilepes():
    """A --ok kilépési kódja: 0 nincs hiba, 1 hiba, 3 LAP_KELL vagy ismeretlen."""
    for okok, kod in (('L11-SORREND', 0), ('PROZA-TENY', 1), ('KI-ATLAG', 3), ('NINCS-ILYEN', 3),
                      ('L11-SORREND,KI-ATLAG', 3)):
        with contextlib.redirect_stdout(elnyelo()):
            rc = A.main(['--ok', okok, '--elonezet', ''])
        allit(rc == kod, '--ok %s: kilépés %s (várt %d)' % (okok, rc, kod))
    for argv in (['--ok', ','], ['--ok', ' '], ['--ok', ''], ['--itelet', ''], ['--tetelek', ''],
                 ['--ok', 'PROZA-TENY', '--gyoker', tempfile.gettempdir()], ['--itelet', 'x', '--ok', 'PROZA-TENY']):
        with contextlib.redirect_stdout(elnyelo()), contextlib.redirect_stderr(elnyelo()):
            try:
                rc = A.main(argv)
            except SystemExit as e:
                rc = e.code
        allit(rc == 2, 'rossz hívás %s: kilépés %s (várt 2)' % (argv, rc))
    # A későbbi taskok ezt a fájlt hívják kapcsolóval: a kapcsoló nem veszhet el (hamis zöld).
    korny = {k: v for k, v in os.environ.items() if k != 'ADATMERO_ELONEZET'}
    for kapcs, kod in ((['--ok', 'PROZA-TENY'], 1), (['--ok', 'KI-ATLAG'], 3),
                       (['--ok', 'S9-USZ-EGYELEMU'], 3), (['--itelet', 'nincs-ilyen-mappa'], 1),
                       (['--tetelek', 'nincs-ilyen-mappa'], 1)):
        rc = subprocess.run([sys.executable, os.path.abspath(__file__)] + kapcs, cwd=REPO, env=korny,
                            capture_output=True).returncode
        allit(rc == kod, 'teszt_adatmero.py %s: kilépés %s (várt %d)' % (' '.join(kapcs), rc, kod))


# --- (g) az ÉRTÉK-sor ----------------------------------------------------------------------------------------------
def _ok_kimenet(okok):
    ki = elnyelo()
    with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(elnyelo()):
        A.main(['--ok', okok, '--elonezet', ''])
    ki.flush()
    return ki.buffer.getvalue().decode('utf-8')


def proba_ertek_sor():
    s = _ok_kimenet('PROZA-TENY')
    m = re.search(r'^PROZA-TENY: hiba=(\d+) ', s, re.M)
    allit(m is not None and s.splitlines()[-1] == 'ÉRTÉK: ' + m.group(1), 'ÉRTÉK: az utolsó sor az ok hibaszáma')
    allit(m is not None and szamlalo_pontossag.szamlalo_kimenet_ertelmez(s) == (int(m.group(1)), 0),
          'ÉRTÉK: a szamlalo_kimenet_ertelmez a hibaszámot adja: %s' % (
              szamlalo_pontossag.szamlalo_kimenet_ertelmez(s),))

    darab = sum(1 for hiba, allapot, alak, indok, javitott in _jelolt_sorok(os.path.join(REPO, *A.BDB_JELOLT.split('/')))
                if allapot == 'jelolt_marad' and hiba == 'heber_sorrend' and A.l11_jel(alak, indok, javitott) == 'heber_sorrend')
    s = _ok_kimenet('L11-SORREND')
    allit(darab and s.splitlines()[-1] == 'ÉRTÉK: %d' % darab, 'ÉRTÉK: L11-nél a heber_sorrend darab (%d): %r' % (
        darab, s.splitlines()[-1]))
    allit(szamlalo_pontossag.szamlalo_kimenet_ertelmez(s)[0] == darab, 'ÉRTÉK: L11 a számlálóértelmezőn át')

    for okok in ('KI-ATLAG', 'S9-USZ-EGYELEMU', 'NINCS-ILYEN', 'L11-SORREND,PROZA-TENY', 'PROZA-TENY,NINCS-ILYEN'):
        allit('ÉRTÉK:' not in _ok_kimenet(okok), 'nincs ÉRTÉK-sor: --ok %s' % okok)
    eredeti = tarmod.Tar.ellenoriz_sertetlenseg
    tarmod.Tar.ellenoriz_sertetlenseg = lambda self: ['próba']
    try:
        allit('ÉRTÉK:' not in _ok_kimenet('PROZA-TENY'), 'nincs ÉRTÉK-sor a 4-es ágon')
    finally:
        tarmod.Tar.ellenoriz_sertetlenseg = eredeti


def main():
    t0 = time.perf_counter()
    print('(a) szabálypróbák')
    proba_szabalyok()
    proba_szabaly_sorok()
    proba_nem_hiba()
    with tempfile.TemporaryDirectory() as ideig:
        proba_tabla_or(ideig)
        print('(e) olvasásszámláló, (f) ellenőrzők')
        os.makedirs(os.path.join(ideig, 'e'))
        proba_szamlalo_onmagaban(os.path.join(ideig, 'e'))
        proba_ellenorzok(os.path.join(ideig, 'f'))
        proba_bdb_jelolt(ideig)
        print('(b) teljes mérés, (c) régi számlálók külön folyamatban')
        parancsok = regi_parancsok()
        with concurrent.futures.ThreadPoolExecutor(3) as ex:
            jovok = {ok: ex.submit(regi_futtat, c) for ok, c in parancsok.items()}
            t1 = time.perf_counter()
            with A.Meres() as m:
                with contextlib.redirect_stdout(elnyelo()):
                    m.mer()
                meres_ido = time.perf_counter() - t1
                regi = {ok: j.result() for ok, j in jovok.items()}
                for ok, (ertek, nyitott, hiba) in regi.items():
                    allit(ertek is not None, 'régi számláló lefut: %s %s' % (ok, hiba))
                    if ertek is None:
                        continue
                    v = vart_regi(m, ok)
                    allit(ertek == v, 'régi számláló %s: %s, mérő: %s' % (ok, ertek, v))
                    if 'nyitott' in nyitott:
                        allit(nyitott['nyitott'] == m.eredmeny[ok][1]['nyitott'],
                              'régi számláló nyitott %s: %s, mérő: %s' % (ok, nyitott['nyitott'],
                                                                          m.eredmeny[ok][1]['nyitott']))
                proba_l11_elo(m)
                proba_szabaly_elo(m)
                proba_illesztes(m)
                print('(b) referencia')
                proba_referencia(m, regi)
                print('(d) commitolt táblák')
                proba_tablak(m, os.path.join(ideig, 'ki'))
                proba_ir_hianyzo(m, ideig)
                allit(m.szamlalo.db and not m.szamlalo.tobbszor(), 'egy fájlt sem olvasott kétszer: %s' % list(
                    m.szamlalo.tobbszor())[:5])
                allit(m.tar.ellenoriz_sertetlenseg() == [], 'a gyorsítótár sorait senki nem írta át')
                print('  olvasott fájl: %d, gyorsítótár-bejegyzés: %d; teljes mérés: %.1f s' % (
                    len(m.szamlalo.db), m.tar.tarolt_darab(), meres_ido))
    with open(os.path.join(REPO, 'adat', 'hibaokok.tsv'), encoding='utf-8') as f:
        okok = [x.split('\t')[0] for x in f if x.strip() and not x.startswith('#')][1:]
    allit(okok and not set(okok) - set(A.MINDEN_OK), 'a hibaokok.tsv minden oka a regiszterben: %s' % sorted(
        set(okok) - set(A.MINDEN_OK)))
    print('kilépési kódok')
    proba_kilepes()
    print('(g) ÉRTÉK-sor')
    proba_ertek_sor()
    proba_elavult()
    proba_elavult_cella()
    print('%d eset, %d bukás; futásidő %.1f s' % (ESETEK[0], len(HIBAK), time.perf_counter() - t0))
    for h in HIBAK:
        print('  BUKÁS: ' + h)
    return 1 if HIBAK else 0


if __name__ == '__main__':
    sys.exit(A.main(sys.argv[1:]) if sys.argv[1:] else main())
