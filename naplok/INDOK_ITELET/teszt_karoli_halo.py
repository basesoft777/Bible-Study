# -*- coding: utf-8 -*-
"""A task gyors ellenőrzője (F241 KI22.18): a karoli_halo.py egységtesztje (jó és rossz eset) és a generált kimenet
ellenőrzése a valódi adaton, a generátor sorlistájától függetlenül (saját jeloltek.tsv- és TAHOT/TAGNT-olvasás).
Futtatás paraméter nélkül: python3 naplok/INDOK_ITELET/teszt_karoli_halo.py — hiba esetén nem nulla a kilépési kód.
Elavult kimenetnél előbb a karoli_halo.py futtatandó."""
import collections
import copy
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karoli_halo as K  # noqa: E402

ELO = 'Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): '


def igen(szo, strong):
    return {'feltetel': 'a', 'strong': strong, 'szo': szo}


def nem(szo, strong):
    return None


class Lexema(unittest.TestCase):
    def test_jo_egy_tartalmi_szo_es_tamogatas(self):
        parok = [('22', 'romlásba', 'G0684'), ('22', 'romlásba', 'G1519')]
        r = K.lexema_vers(['romlásba'], parok, {'G0684'}, {'G1519'}, igen)
        self.assertEqual(r[:2], (True, {'G0684'}))
        self.assertEqual(r[3][0]['feltetel'], 'a')

    def test_rossz_nincs_tamogatas(self):
        self.assertFalse(K.lexema_vers(['romlás'], [('1', 'romlás', 'G0684')], {'G0684'}, set(), nem)[0])

    def test_rossz_nincs_parositas(self):
        self.assertFalse(K.lexema_vers(['romlás'], [], {'G0684'}, set(), igen)[0])

    def test_rossz_ket_tartalmi_szo(self):
        parok = [('1', 'romlás', 'G3639'), ('1', 'romlás', 'G0684')]
        self.assertFalse(K.lexema_vers(['romlás'], parok, {'G3639', 'G0684'}, set(), igen)[0])

    def test_rossz_csak_grammatikai(self):
        self.assertFalse(K.lexema_vers(['átkozott'], [('1', 'átkozott', 'G1510')], {'G1510'}, {'G1510'}, igen)[0])

    def test_rossz_parositott_szo_nincs_a_versben(self):
        self.assertFalse(K.lexema_vers(['romlás'], [('1', 'romlás', 'G0684')], set(), set(), igen)[0])


class Valogatas(unittest.TestCase):
    def sor(self, **kw):
        r = {'id': 'HAMART-001', 'indoklas': ELO + 'x', 'dontes': 'elutasítva',
             'forras_kereses': 'F123, blokk-sor (DT564 minta): 3 vers; (halo=karoli, blokk=romlás|G0862)'}
        r.update(kw)
        return r

    def test_jo(self):
        self.assertTrue(K.korbe_tartozik(self.sor()))

    def test_rossz_mas_halo(self):
        self.assertFalse(K.korbe_tartozik(self.sor(forras_kereses='(halo=szotar, blokk=H7451)')))

    def test_rossz_beepitett(self):
        self.assertFalse(K.korbe_tartozik(self.sor(dontes='beépítve', indoklas='Beépítve')))

    def test_versszam_es_blokk(self):
        fk = self.sor()['forras_kereses']
        self.assertEqual((K.versszam(fk), K.blokk_kulcs(fk)), (3, 'romlás|G0862'))

    def test_kivetel_csak_ha_a_forras_mondja(self):
        v = ['Jób 16:22', 'Jób 1:1']
        self.assertEqual(K.blokk_versei(v, 'a Jób 16:22 külön sorban áll', {'Jób 16:22'}), (['Jób 1:1'], ['Jób 16:22']))
        self.assertEqual(K.blokk_versei(v, 'semmi', {'Jób 16:22'}), (v, []))

    def test_siralmak(self):
        self.assertEqual(K.norm_hely('JSir 3:53'), 'Sir 3:53')


class Mondat(unittest.TestCase):
    def test_elotag_es_versszam(self):
        for elo in (ELO, 'Összesítő sor 3 versre (az első itt áll): '):
            for lex in (None, ['az ἀπώλεια (apóleia)']):
                for n in (1, 4):
                    s = K.mondat(elo, n, ['romlás'], lex)
                    self.assertEqual(int(re.match(r'Összesítő sor (\d+) versre', s).group(1)), n)
                    self.assertIsNotNone(K.elotag(s))

    def test_generator_mindket_elotagot_olvassa(self):
        import lexikon_general as LG
        for elo in (ELO, 'Összesítő sor 3 versre (az első itt áll): '):
            s = K.mondat(elo, 1, ['romlás'])
            mintak = [x[0] for v in vars(LG).values() if isinstance(v, tuple) for x in v
                      if isinstance(x, tuple) and x and isinstance(x[0], re.Pattern) and 'versre' in x[0].pattern]
            self.assertTrue(any(rx.search(s) for rx in mintak), s)

    def test_rossz_elotag(self):
        self.assertIsNone(K.elotag('Beépítve: …'))

    def test_bizonytalan_nem_nevez_meg_lexemat(self):
        s = K.mondat(ELO, 1, ['romlás'])
        self.assertNotIn('fordítása', s)
        self.assertNotIn('ezért', s)

    def test_tulleposek(self):
        s = ELO + 'de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót.'
        self.assertEqual(K.tulleposek(s)[0][0], 'F')
        self.assertEqual(K.tulleposek(K.mondat(ELO, 2, ['romlás'], ['az ἀπώλεια (apóleia)'])), [])


class Elofordulas(unittest.TestCase):
    def test_minden_elofordulas(self):
        m = K.to_minta('ALVIL-001', 'temetkezes')
        self.assertEqual([a for a, _ in K.elofordulasok('a próféták sírjait és az igazak síremlékeit', m, ['síremlékeit'])],
                         ['sírjait', 'síremlékeit'])

    def test_siro_fenicziai_nem_sir(self):
        m = K.to_minta('ALVIL-001', 'egyeb')
        self.assertEqual(K.elofordulasok('pogány vala síro-fenicziai származású', m, ['síro']), [])

    def test_kotojeles_osszetett(self):
        m = K.to_minta('ALVIL-001', 'siras')
        self.assertEqual(K.elofordulasok('Sírás-rívás és jajgatás', m), [('Sírás', True)])

    def test_nem_minden_elofordulas_parositott(self):
        p = [('1', 'romlás', 'H7667')]
        r = K.lexema_vers(['romlás', 'romlás'], p, {'H7667'}, set(), igen)
        self.assertFalse(r[0])


class Valos(unittest.TestCase):
    """A repó adatán: 1Tim 6:9 romlás = G0684 (nem G3639); a kör elemszáma."""

    @classmethod
    def setUpClass(cls):
        cls.ad = K.Adat()

    def test_1tim(self):
        a = self.ad
        er = K.lexema_vers(['romlásba'], a.parok['1Tim 6:9'], a.tok['1Tim 6:9'], a.gramm,
                           lambda szo, st: a.tamogatas('1Tim 6:9', szo, st))
        self.assertEqual(er[:2], (True, {'G0684'}))

    def test_motivumszo_nem_kap_mondatot(self):
        a = self.ad
        kulon = {m: set() for m in K.MOTIVUMOK}
        r = next(r for r in a.jel if r['_sor'] == 747)
        e = K.sor_vizsgalat(a, r, kulon)
        self.assertIn('Jer 42:18', e['sajatszo'])
        x = {y['vers']: y for y in K.eltetes_rekordok(a, [e])}
        self.assertEqual(x['Jer 42:18']['javasolt'], 'olvasandó')

    def test_darabszam(self):
        c = collections.Counter(r['id'] for r in self.ad.jel if K.korbe_tartozik(r))
        self.assertEqual(dict(c), {'ALVIL-001': 5, 'HAMART-001': 62, 'TEREMT-001': 27})


# --- Kimenet-ellenőrző: a generátor függvényeit nem használja ---

def fajl(ut):
    with open(ut, encoding='utf-8') as f:
        return f.read()


def jsonl(ut):
    return [json.loads(x) for x in fajl(ut).split('\n') if x]


def elvart_sorok(jeloltek):
    """{fizikai sorszám: motívum}: a három motívum elutasított, „Összesítő” kezdetű Károli-háló sorai."""
    ki, fej = {}, None
    for i, s in enumerate(jeloltek.split('\n'), 1):
        if not s or s.startswith('#'):
            continue
        c = s.split('\t')
        if fej is None:
            fej = {n: j for j, n in enumerate(c)}
            continue
        if (c[fej['id']] in ('HAMART-001', 'TEREMT-001', 'ALVIL-001') and c[fej['dontes']] == 'elutasítva'
                and c[fej['indoklas']].startswith('Összesítő')
                and re.search(r'Károli-szó[^,|]*háló', c[fej['forras_kereses']].split(' | ')[0])):
            ki[i] = c[fej['id']]
    return ki


def vers_strongok():
    d = collections.defaultdict(set)
    for nev in ('TAHOT_kivonat.tsv', 'TAGNT_kivonat.tsv'):
        for s in fajl(os.path.join(K.GY, 'konkordancia', nev)).split('\n')[1:]:
            c = s.split('\t')
            if len(c) > 1:
                d[c[0]].add(c[1])
    return d


def md_szakaszok(md):
    """[(sorszám, szöveg)] a „### N. sor” szakaszokra."""
    r = re.split(r'(?m)^### (\d+)\. sor ', md.split('\n## Nem tartozik ide')[0])
    return [(int(r[i]), r[i + 1]) for i in range(1, len(r), 2)]


def ellenoriz(elvart, md, sorlista, rekordok, tokenek):
    hibak = []
    # (1) teljesség, idegen sor nélkül, ismétlés nélkül
    for nev, lista in (('KAROLI_HALO.md', [n for n, _ in md_szakaszok(md)]),
                       ('karoli_sorlista.jsonl', [x.get('sor') for x in sorlista])):
        for n in sorted(set(elvart) - set(lista)):
            hibak.append('HIÁNYZÓ SOR %s: %d' % (nev, n))
        for n in sorted(set(lista) - set(elvart), key=str):
            hibak.append('IDEGEN SOR %s: %s' % (nev, n))
        if len(lista) != len(set(lista)):
            hibak.append('ISMÉTELT SOR %s' % nev)
    # (2) pozitív és negatív mező
    for n, sz in md_szakaszok(md):
        for cimke in ('Pozitív', 'Negatív'):
            if not re.search(r'(?m)^- %s: \S' % cimke, sz):
                hibak.append('HIÁNYZÓ MEZŐ md %d: %s' % (n, cimke))
    for x in sorlista:
        p, g = x.get('pozitiv'), x.get('negativ')
        if not isinstance(p, dict) or not isinstance(p.get('beepitett'), list):
            hibak.append('HIÁNYZÓ MEZŐ jsonl %s: pozitiv' % x.get('sor'))
        if not isinstance(g, dict) or not all(isinstance(g.get(k), list)
                                              for k in ('javaslatok', 'bizonytalan', 'motivumszo',
                                                        'nem_a_karoli_szo')):
            hibak.append('HIÁNYZÓ MEZŐ jsonl %s: negativ' % x.get('sor'))
            continue
        besorolt = set(g['bizonytalan']) | set(g['motivumszo']) | set(g['nem_a_karoli_szo']) | {v for j in g['javaslatok'] for v in j['versek']}
        if besorolt != set(x.get('versek') or []) or not besorolt:
            hibak.append('HIÁNYZÓ MEZŐ jsonl %s: a negatív mező nem fedi a sor verseit' % x.get('sor'))
    # (3) minden javasolt Strong áll a versben: sorlista, eltéréslista, md
    javasolt = []
    for x in sorlista:
        for j in (x.get('negativ') or {}).get('javaslatok', []):
            javasolt += [('sorlista %s' % x.get('sor'), v, s) for v in j['versek'] for s in j['lexema']]
            if not j['lexema']:
                hibak.append('ÜRES LEXÉMA sorlista %s' % x.get('sor'))
    for r in rekordok:
        if r['javasolt'] != 'olvasandó':
            javasolt += [('eltéréslista %s' % r['sor'], r['vers'], s) for s in r['javasolt']]
    for n, sz in md_szakaszok(md):
        for m in re.finditer(r'(?m)^- biztos `([^`]+)`, \d+ vers[^:]*: (.+)$', sz):
            javasolt += [('md %d' % n, v, s) for v in m.group(2).split(', ') for s in m.group(1).split('+')]
    if not javasolt:
        hibak.append('NINCS egyetlen javasolt lexéma sem')
    for hol, v, s in javasolt:
        if s not in tokenek.get(v, set()):
            hibak.append('LEXÉMA NINCS A VERSBEN %s: %s %s' % (hol, v, s))
    # (4) 1Tim 6:9 = G0684, mindhárom kimenetben
    t = [j['lexema'] for x in sorlista for j in (x.get('negativ') or {}).get('javaslatok', [])
         if '1Tim 6:9' in j['versek']]
    u = [r['javasolt'] for r in rekordok if r['vers'] == '1Tim 6:9']
    w = [m.group(1) for _, sz in md_szakaszok(md)
         for m in re.finditer(r'(?m)^- biztos `([^`]+)`, \d+ vers[^:]*: (.+)$', sz)
         if '1Tim 6:9' in m.group(2).split(', ')]
    if t != [['G0684']] or u != [['G0684']] or w != ['G0684']:
        hibak.append('1TIM 6:9 javaslata nem G0684: sorlista %s, eltéréslista %s, md %s' % (t, u, w))
    hibak += ellenor_kor(md, sorlista)
    hibak += probahelyek(md, sorlista)
    hibak += bizonyitek_ellenorzes(sorlista)
    return hibak


EZ_BOR = ('Ez 26:20', 'Ez 31:14', 'Ez 31:16', 'Ez 32:18', 'Ez 32:24')


def probahelyek(md, sorlista):
    """(7) a kapitány próbahelyei: a mai בּוֹר sor (H0953) versei H8482; Ef 3:18 és Ján 7:49 olvasandó."""
    hibak = []
    bor = [x for x in sorlista if x.get('blokk') == 'H0953']
    for v in EZ_BOR:
        k = [j['lexema'] for x in bor for j in (x.get('negativ') or {}).get('javaslatok', []) if v in j['versek']]
        if k != [['H8482']]:
            hibak.append('PRÓBAHELY %s: nem H8482: %s' % (v, k))
    for v in ('Ef 3:18', 'Ján 7:49'):
        for x in sorlista:
            g = x.get('negativ') or {}
            if v in x.get('versek', []) and (v not in g.get('bizonytalan', [])
                                              or any(v in j['versek'] for j in g.get('javaslatok', []))):
                hibak.append('PRÓBAHELY %s: nem olvasandó (%s. sor)' % (v, x.get('sor')))
    if '## Ellentmondó helyek' not in md or 'A vak minta a régi szabállyal készült' not in md:
        hibak.append('HIÁNYZÓ SZÖVEG: ellentmondó helyek / régi szabály')
    return hibak


PAROK = None


def parok_szotar():
    global PAROK
    if PAROK is None:
        PAROK = collections.defaultdict(set)
        d = os.path.join(K.GY, 'adat', 'karoli_strong')
        for nev in os.listdir(d):
            if nev.startswith('parok_'):
                for s in fajl(os.path.join(d, nev)).split('\n'):
                    c = s.split('\t')
                    if len(c) > 5 and not s.startswith('#'):
                        PAROK[c[0]].add(c[5])
    return PAROK


def bizonyitek_ellenorzes(sorlista):
    """(8) minden javasolt versnek van (a) vagy (b) bizonyítéka a javasolt lexémákra."""
    hibak = []
    parok = parok_szotar()
    for x in sorlista:
        for j in (x.get('negativ') or {}).get('javaslatok', []):
            for v in j['versek']:
                biz = (j.get('bizonyitek') or {}).get(v) or []
                if {b['strong'] for b in biz} != set(j['lexema']):
                    hibak.append('BIZONYÍTÉK HIÁNYZIK %s: %s' % (x.get('sor'), v))
                    continue
                for b in biz:
                    if b['feltetel'] == 'a':
                        p = b.get('peldaversek', [])
                        if b.get('versszam', 0) < 2 or len(p) < 2 or v in p or any(
                                b['strong'] not in parok.get(w, set()) for w in p):
                            hibak.append('BIZONYÍTÉK (a) HIBÁS %s: %s' % (x.get('sor'), v))
                    elif b['feltetel'] != 'b' or not b.get('glossza'):
                        hibak.append('BIZONYÍTÉK (b) HIBÁS %s: %s' % (x.get('sor'), v))
    return hibak


def ellenor_kor(md, sorlista):
    """(6) az Opus-ellenőr 4 eltérése és a fejléc számai."""
    hibak = []
    biztos, biz, nemszo = {}, set(), set()
    for x in sorlista:
        g = x.get('negativ') or {}
        for j in g.get('javaslatok', []):
            for v in j['versek']:
                biztos[v] = set(j['lexema'])
        biz |= set(g.get('bizonytalan', []))
        nemszo |= set(g.get('nem_a_karoli_szo', []))
    # minden előfordulás lexémája (vagy a vers bizonytalan)
    for v, kell in (('Mt 23:29', {'G3419', 'G5028'}), ('Jer 8:21', {'H7665', 'H7667'}), ('Ez 32:23', {'H6913'})):
        if v not in biz and not kell <= biztos.get(v, set()):
            hibak.append('KIMARADT ELŐFORDULÁS %s: %s' % (v, sorted(biztos.get(v, set()))))
    for v in ('Mt 2:18', 'Luk 6:25'):
        if v in biztos or v not in biz:
            hibak.append('BIZONYTALAN KELL %s' % v)
    lelet = next((s for s in md.split('\n') if s.startswith('**Mért lelet:**')), '')
    if 'Mk 7:26' not in nemszo or 'Mk 7:26' in biztos or 'Mk 7:26' in biz:
        hibak.append('NEM A KÁROLI-SZÓ: Mk 7:26 nincs külön')
    if '(1) a Károli-szó nem igazolható: 1 vers' not in lelet or not re.search(r'sor, Mk 7:26: síro', md):
        hibak.append('NEM A KÁROLI-SZÓ: a lelet (1) nem 1, vagy a Mk 7:26 nincs név szerint')
    # fejléc: a motívumszavas versek nélküli számok egyeznek a soronkénti listával
    m = re.search(r'nélkülük: (\d+) biztos, (\d+) bizonytalan', lelet)
    if not m or (int(m.group(1)), int(m.group(2))) != (
            sum(len(j['versek']) for x in sorlista for j in (x.get('negativ') or {}).get('javaslatok', [])),
            sum(len((x.get('negativ') or {}).get('bizonytalan', [])) for x in sorlista)):
        hibak.append('FEJLÉC SZÁM nem egyezik a soronkénti listával')
    if 'csoport_tagjai' not in md or 'saját igehely' not in md or '## Ellenőrzés' not in md or '24/25' not in md:
        hibak.append('HIÁNYZÓ SZÖVEG: szétosztás / Ellenőrzés szakasz')
    return hibak


class Kimenet(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.elvart = elvart_sorok(fajl(os.path.join(K.GY, 'adat', 'jeloltek.tsv')))
        cls.md = fajl(K.KIMENET)
        cls.lista = jsonl(K.SORLISTA)
        cls.rek = jsonl(K.JSONL)
        cls.tok = vers_strongok()

    def futtat(self, md=None, lista=None, rek=None):
        return ellenoriz(self.elvart, self.md if md is None else md, self.lista if lista is None else lista,
                         self.rek if rek is None else rek, self.tok)

    def bukik(self, kezdet, **kw):
        h = self.futtat(**kw)
        self.assertTrue(any(x.startswith(kezdet) for x in h), '%s nem bukott: %s' % (kezdet, h[:3]))

    def test_valodi_kimenet_rendben(self):
        self.assertEqual(dict(collections.Counter(self.elvart.values())),
                         {'ALVIL-001': 5, 'HAMART-001': 62, 'TEREMT-001': 27})
        self.assertEqual(self.futtat(), [])

    # próbasértések
    def test_serto_kihagyott_sor(self):
        self.bukik('HIÁNYZÓ SOR karoli_sorlista', lista=self.lista[1:])
        n = self.lista[3]['sor']
        md = re.sub(r'(?ms)^### %d\. sor .*?(?=^### )' % n, '', self.md)
        self.bukik('HIÁNYZÓ SOR KAROLI_HALO.md: %d' % n, md=md)

    def test_serto_idegen_sor(self):
        uj = dict(self.lista[0], sor=1)
        self.bukik('IDEGEN SOR', lista=self.lista + [uj])

    def test_serto_hianyzo_mezo(self):
        for k in ('pozitiv', 'negativ'):
            lista = copy.deepcopy(self.lista)
            del lista[5][k]
            self.bukik('HIÁNYZÓ MEZŐ jsonl', lista=lista)
        for c in ('Pozitív', 'Negatív'):
            self.bukik('HIÁNYZÓ MEZŐ md', md=re.sub(r'(?m)^- %s: .*\n' % c, '', self.md, count=1))

    def test_serto_versben_nem_allo_lexema(self):
        lista = copy.deepcopy(self.lista)
        next(x for x in lista if x['negativ']['javaslatok'])['negativ']['javaslatok'][0]['lexema'] = ['G9998']
        self.bukik('LEXÉMA NINCS A VERSBEN sorlista', lista=lista)
        rek = copy.deepcopy(self.rek)
        next(r for r in rek if r['javasolt'] != 'olvasandó')['javasolt'] = ['H9998']
        self.bukik('LEXÉMA NINCS A VERSBEN eltéréslista', rek=rek)
        self.bukik('LEXÉMA NINCS A VERSBEN md', md=re.sub(r'(?m)^- biztos `[^`]+`', '- biztos `H9998`', self.md,
                                                          count=1))

    def test_serto_rossz_1tim(self):
        # G3639 áll a versben, ezért csak a (4) pont foghatja meg
        lista = copy.deepcopy(self.lista)
        for x in lista:
            for j in x['negativ']['javaslatok']:
                if '1Tim 6:9' in j['versek']:
                    j['lexema'] = ['G3639']
        self.assertIn('G3639', self.tok['1Tim 6:9'])
        self.bukik('1TIM 6:9', lista=lista)

    def test_serto_ellenor_kor(self):
        def rontott(vers, uj):
            lista = copy.deepcopy(self.lista)
            for x in lista:
                g = x['negativ']
                if vers in x['versek']:
                    g['bizonytalan'] = [v for v in g['bizonytalan'] if v != vers]
                    g['nem_a_karoli_szo'] = [v for v in g['nem_a_karoli_szo'] if v != vers]
                    for j in g['javaslatok']:
                        j['versek'] = [v for v in j['versek'] if v != vers]
                    g['javaslatok'].append({'lexema': uj, 'versek': [vers]})
            return lista
        self.bukik('KIMARADT ELŐFORDULÁS Mt 23:29', lista=rontott('Mt 23:29', ['G3419']))
        self.bukik('KIMARADT ELŐFORDULÁS Jer 8:21', lista=rontott('Jer 8:21', ['H7667']))
        self.bukik('KIMARADT ELŐFORDULÁS Ez 32:23', lista=rontott('Ez 32:23', ['H0953']))
        self.bukik('BIZONYTALAN KELL Mt 2:18', lista=rontott('Mt 2:18', ['G2355']))
        self.bukik('BIZONYTALAN KELL Luk 6:25', lista=rontott('Luk 6:25', ['G3996']))
        self.bukik('NEM A KÁROLI-SZÓ', lista=rontott('Mk 7:26', ['G4949']))
        self.bukik('FEJLÉC SZÁM', md=self.md.replace('nélkülük: ', 'nélkülük: 9', 1))

    def test_serto_probahely_es_bizonyitek(self):
        lista = copy.deepcopy(self.lista)
        for x in lista:
            for j in x['negativ']['javaslatok']:
                if 'Ez 31:14' in j['versek']:
                    j['lexema'] = ['H0953']
        self.bukik('PRÓBAHELY Ez 31:14', lista=lista)
        for vers in ('Ef 3:18', 'Ján 7:49'):
            lista = copy.deepcopy(self.lista)
            for x in lista:
                if vers in x['versek']:
                    x['negativ']['javaslatok'].append({'lexema': ['G0001'], 'versek': [vers], 'bizonyitek': {}})
            self.bukik('PRÓBAHELY %s' % vers, lista=lista)
            self.bukik('BIZONYÍTÉK HIÁNYZIK', lista=lista)

    def test_serto_kilepesi_kod(self):
        """A sértett sorlistával a teszt-futás maga is nem nulla kóddal bukik."""
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 'rontott.jsonl')
            with open(ut, 'w', encoding='utf-8') as f:
                for x in self.lista[1:]:
                    f.write(json.dumps(x, ensure_ascii=False) + '\n')
            kod = ('import sys,unittest; sys.path.insert(0,sys.argv[1]); import teszt_karoli_halo as T; '
                   'T.K.SORLISTA=sys.argv[2]; '
                   'unittest.main(module=T, argv=["x","Kimenet.test_valodi_kimenet_rendben"])')
            p = subprocess.run([sys.executable, '-c', kod, os.path.dirname(os.path.abspath(__file__)), ut],
                               capture_output=True, text=True, encoding='utf-8',
                               env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8'))
            self.assertNotEqual(p.returncode, 0)
            self.assertIn('HIÁNYZÓ SOR', p.stderr)


if __name__ == '__main__':
    unittest.main()
