#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A közös Károli-besoroló (besorolo.py) és a téves megnevezés mérésének (f172_meres.py) tesztjei (F241 KU23.1).

    python eszkozok/karoli_halo/teszt_karoli_halo.py             # minden osztály külön folyamatban, párhuzamosan
    python eszkozok/karoli_halo/teszt_karoli_halo.py Probahelyek  # egy osztály ebben a folyamatban
"""
import collections
import json
import os
import re
import subprocess
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import besorolo as B  # noqa: E402

NAPLO = os.path.join(B.GYOKER, 'naplok')
MERES = {'HAMART-001': 'F123_teljesseg_HAMART-001.tsv', 'TEREMT-001': 'F239_U1_TEREMT-001_teljesseg.tsv',
         'ALVIL-001': 'F123_teljesseg_ALVIL-001.tsv', 'ANTROP-001': 'F123_teljesseg_ANTROP-001.tsv'}
EZ = ('Ez 26:20', 'Ez 31:14', 'Ez 31:16', 'Ez 32:18', 'Ez 32:24')


def meres_ut(mid):
    return os.path.join(NAPLO, MERES[mid])


def kimenet(mid, nev='besorolas'):
    return B.TM.olvas(os.path.join(NAPLO, 'KAROLI_HALO_meres', '%s_%s.tsv' % (mid, nev)))


def kis_adat(karoli, parok, tok, szoto=None, glossza=None, domen=None):
    """Kitalált adat a szabály próbáihoz. parok: {vers: [(sorszám, szó, {Strong})]}."""
    ad = B.Adat.__new__(B.Adat)
    ad.karoli, ad.szoto, ad._to = karoli, szoto or {}, {}
    ad.onallo = {t.lower() for s in karoli.values() for t in B.KOTOJELES.findall(s) if '-' not in t}
    ad.tok = collections.defaultdict(set, tok)
    ad.lemma, ad.gramm = {}, set()
    ad.parok = collections.defaultdict(dict, {v: {n: (h, set(s)) for n, h, s in p} for v, p in parok.items()})
    ad.parindex = collections.defaultdict(set)
    for v, d in ad.parok.items():
        for h, s in d.values():
            if len(s) == 1:
                ad.parindex[(ad.to(h), next(iter(s)))].add(v)
    ad.glossza = collections.defaultdict(list, glossza or {})
    ad.domen = collections.defaultdict(dict, domen or {})
    ad.domen_meret = collections.Counter(k for d in ad.domen.values() for k in d)
    return ad


SZOTO = {'romlást': 'romlás', 'romlása': 'romlás'}


def harom(**kw):
    """Három vers, mindegyikben a romlás szó, ugyanazzal a párral."""
    d = dict(karoli={'Jób 1:%d' % i: 'nagy romlás' for i in (1, 2, 3)},
             parok={'Jób 1:%d' % i: [('2', 'romlás', {'H0002'})] for i in (1, 2, 3)},
             tok={'Jób 1:%d' % i: {'H0002'} for i in (1, 2, 3)}, szoto=SZOTO)
    d.update(kw)
    return kis_adat(**d)


def egy(ad, vers='Jób 1:1', alakok=('romlás',), strongok=('H0001',), lemmak=('romlás',), gerinc=False):
    return B.besorol_vers(ad, B.Motivum(ad, strongok, lemmak), 'X-001', vers, list(alakok), 'ELTÉRÉS', gerinc)


class Szabaly(unittest.TestCase):
    def test_a_ag(self):
        r = egy(harom())
        self.assertEqual((r['csoport'], r['lexema'], r['feltetel']), ('mas_lexema', 'H0002', 'a'))

    def test_egy_masik_vers_keves(self):
        ad = harom()
        ad.parindex[('romlás', 'H0002')].discard('Jób 1:3')
        self.assertEqual(egy(ad)['lexema'], B.NELKUL)

    def test_b_ag(self):
        ad = harom(parok={'Jób 1:1': [('2', 'romlás', {'H0002'})]}, glossza={'H0002': [('romlás, pusztulás', 'x')]})
        self.assertEqual((egy(ad)['lexema'], egy(ad)['feltetel']), ('H0002', 'b'))

    def test_ket_tartalmi_szo(self):
        ad = harom()
        ad.parok['Jób 1:1']['2'][1].add('H0003')
        ad.tok['Jób 1:1'].add('H0003')
        self.assertEqual(egy(ad)['csoport'], 'lexema_nelkul')

    def test_nincs_par(self):
        ad = harom()
        ad.parok['Jób 1:1'] = {}
        self.assertEqual(egy(ad)['lexema'], B.NELKUL)

    def test_par_nem_all_a_versben(self):
        ad = harom()
        ad.tok['Jób 1:1'] = {'H0009'}
        self.assertEqual(egy(ad)['lexema'], B.NELKUL)

    def test_minden_elofordulas_kell(self):
        ad = harom()
        ad.karoli['Jób 1:1'] = 'romlás romlása'
        self.assertEqual(egy(ad)['lexema'], B.NELKUL)
        ad.parok['Jób 1:1']['3'] = ('romlása', {'H0002'})
        self.assertEqual(egy(ad)['lexema'], 'H0002')

    def test_rokon_igazolas_nelkul_nem_nevez_meg(self):
        ad = harom(domen={'H0001': {'9': 'Curse'}, 'H0002': {'9': 'Curse'}})
        for i in (4, 5):  # a motívum lexémáját a Károli ugyanezzel a szóval fordítja
            ad.parindex[('romlás', 'H0001')].add('Jób 1:%d' % i)
        r = egy(ad)
        self.assertEqual((r['csoport'], r['lexema']), ('rokon', 'H0002'))
        ad.parindex[('romlás', 'H0002')].clear()
        r = egy(ad)
        self.assertEqual((r['csoport'], r['lexema'], r['parositott_strong']), ('rokon', B.NELKUL, 'H0002'))
        self.assertEqual((r['motivum_szavai'], r['motivum_szavai_alap']), ('H0001', 'azonos_szo'))

    def test_motivumszo_elsobbseg(self):
        self.assertEqual(egy(harom(), gerinc=True)['csoport'], 'motivumszo')
        self.assertEqual(egy(harom(), strongok=('H0002',))['csoport'], 'motivumszo')

    def test_ismeretlen_talalat_bukik(self):
        with self.assertRaises(B.BesorolasHiba):
            egy(harom(), vers='Jób 9:9')
        with self.assertRaises(B.BesorolasHiba):
            egy(harom(), alakok=('tövis',))
        with self.assertRaises(B.BesorolasHiba):
            egy(harom(), alakok=())

    def test_osszetett_szolista_bukik(self):
        with self.assertRaises(B.BesorolasHiba):
            B.besorol('X-001', {'H0001'}, {'hív∧név'}, {}, set(), {}, harom())


class Elofordulas(unittest.TestCase):
    def ad(self, *szovegek):
        return kis_adat({'Jób 1:%d' % i: s for i, s in enumerate(szovegek, 1)}, {}, {})

    def test_szoto_minden_alakja(self):
        s = 'a próféták sírjait és az igazak síremlékeit'
        self.assertEqual([a for a, _ in B.elofordulasok(s, ['sírjait'], {'sír'}, self.ad(s))[0]],
                         ['sírjait', 'síremlékeit'])

    def test_kepzo_nelkuli_es_hangzohianyos_to(self):
        self.assertEqual((B.tovek('romlás'), B.tovek('átok'), B.tovek('sír'), B.tovek('mély')),
                         ({'romlás', 'roml'}, {'átok', 'átk'}, {'sír'}, {'mély'}))
        s = 'romlása miatt megromlottam'
        self.assertEqual(len(B.elofordulasok(s, ['romlása'], {'romlás'}, self.ad(s))[0]), 2)

    def test_kotojeles(self):
        ad = self.ad('Sírás-rívás és jajgatás', 'sírás', 'síro-fenicziai')
        self.assertEqual(B.elofordulasok('Sírás-rívás', ['Sírás'], {'sír'}, ad), ([('Sírás', True)], []))
        self.assertEqual(B.elofordulasok('síro-fenicziai', ['síro'], {'sír'}, ad), ([], ['síro']))


class Elszamolas(unittest.TestCase):
    """Minden találat pontosan egy csoportban, az összeg egyezik; a próbasértések buknak."""

    def setUp(self):
        self.sorok = kimenet('TEREMT-001')
        self.tal = B.meres_beolvas(meres_ut('TEREMT-001'))[2]

    def bukik(self, minta, sorok):
        h = B.ellenoriz(sorok, self.tal)
        self.assertTrue(any(re.search(minta, x) for x in h), h[:3])

    def test_jo(self):
        self.assertEqual(B.ellenoriz(self.sorok, self.tal), [])

    def test_kimaradt(self):
        self.bukik('be nem sorolt', self.sorok[1:])
        self.bukik('összeg', self.sorok[1:])

    def test_idegen(self):
        self.bukik('ismeretlen találat', self.sorok + [dict(self.sorok[0], igehely='Jób 99:1')])

    def test_ket_csoportban(self):
        self.bukik('több csoportban', self.sorok + [self.sorok[0]])

    def test_ismeretlen_csoport(self):
        self.bukik('ismeretlen csoport', [dict(self.sorok[0], csoport='egyéb')] + self.sorok[1:])

    def test_megnevezes_igazolas_nelkul(self):
        i = next(i for i, r in enumerate(self.sorok) if r['csoport'] == 'mas_lexema')
        self.sorok[i] = dict(self.sorok[i], feltetel='', bizonyitek='')
        self.bukik('igazolás nélkül', self.sorok)

    def test_szabad_szoveg_lexema_helyett(self):
        self.bukik('igazolás nélkül', [dict(self.sorok[0], lexema='bizonytalan')] + self.sorok[1:])

    def test_parancssor(self):
        e = [sys.executable, os.path.join(B.ITT, 'besorolo.py'), '--ellenoriz',
             os.path.join(NAPLO, 'KAROLI_HALO_meres', 'TEREMT-001_besorolas.tsv'), '--meres']
        self.assertEqual(subprocess.run(e + [meres_ut('TEREMT-001')], capture_output=True).returncode, 0)
        self.assertEqual(subprocess.run(e + [meres_ut('ALVIL-001')], capture_output=True).returncode, 1)


class Friss(unittest.TestCase):
    """A naplók kimenete = a mai eszköz kimenete, mind a négy mérésre; mondat nincs benne."""

    def test_ujrafuttatva_egyezik(self):
        ad = B.Adat()
        for mid in MERES:
            for nev, sorok in B.meresbol(mid, meres_ut(mid), ad)[0].items():
                self.assertEqual(sorok, kimenet(mid, nev), '%s %s' % (mid, nev))

    def test_nincs_mondat(self):
        d = os.path.join(NAPLO, 'KAROLI_HALO_meres')
        tiltott = re.compile(r'motívum saját szava|motívum szavaé?|a motívum szaváé|nem tartozik|fordítása|kint marad')
        for nev in os.listdir(d):
            if nev.endswith('.tsv'):
                with open(os.path.join(d, nev), encoding='utf-8') as f:
                    self.assertIsNone(tiltott.search(f.read()), nev)


class Probahelyek(unittest.TestCase):
    """A szerződés próbahelyei a valódi adaton, frissen számolva (nem a naplóból)."""

    @classmethod
    def setUpClass(cls):
        ad = B.Adat()
        cls.er = {m: B.meresbol(m, meres_ut(m), ad)[0] for m in ('HAMART-001', 'TEREMT-001', 'ALVIL-001')}
        cls.s = {(m, r['igehely']): r for m, e in cls.er.items() for r in e['besorolas']}

    def test_1tim_6_9(self):
        r = self.s[('HAMART-001', '1Tim 6:9')]
        self.assertEqual(r['lexema'], 'G0684')
        self.assertIn('G0684', r['lexema_nev'])

    def test_jel_22_3_a_rokon_listan(self):
        self.assertEqual(self.s[('HAMART-001', 'Jel 22:3')]['csoport'], 'rokon')
        x = [r for r in self.er['HAMART-001']['rokon'] if 'Jel 22:3 ' in r['versek']]
        self.assertEqual([r['lexema'] for r in x], ['G2652'])

    def test_lexema_nelkul(self):
        for k in (('TEREMT-001', 'Ef 3:18'), ('HAMART-001', 'Ján 7:49')):
            self.assertEqual((self.s[k]['csoport'], self.s[k]['lexema']), ('lexema_nelkul', B.NELKUL), k)

    def test_ez_csoport(self):
        for v in EZ:
            self.assertEqual(self.s[('TEREMT-001', v)]['lexema'], 'H8482', v)

    def test_motivum_szavai_nevvel(self):
        for k, r in self.s.items():
            self.assertRegex(r['motivum_szavai'], r'^\S+ \([^)]+\) [HG]\d{4}', k)

    def test_ki2218_ellentmondo_helyek(self):
        """A KI22.18 saját 14 HAMART- és 7 TEREMT-helye: a javasolt lexéma, vagy lexéma nélkül."""
        with open(os.path.join(NAPLO, 'INDOK_ITELET', 'KAROLI_HALO.md'), encoding='utf-8') as f:
            md = f.read().split('## Ellentmondó helyek')[1].split('\n## ')[0]
        for mid, db in (('HAMART-001', 14), ('TEREMT-001', 7)):
            resz = md.split('**%s:' % mid)[1].split('\n**')[0]
            helyek = re.findall(r'(?m)^- \d+\. sor, ([^:]+:\d+): a mai mondat (\S+), a javaslat (\S+)$', resz)
            self.assertEqual(len(helyek), db)
            for v, _, jo in helyek:
                lex = self.s[(mid, v)]['lexema']
                self.assertTrue(lex == B.NELKUL or jo in lex.split('+'), (v, lex, jo))

    def test_ki2218_opus_ellenor_hibai(self):
        """Minden előfordulás lexémája, vagy lexéma nélkül; a kötőjeles és a vitatott hely nem kap lexémát."""
        for m, v, kell in (('ALVIL-001', 'Mt 23:29', {'G3419', 'G5028'}), ('HAMART-001', 'Jer 8:21', {'H7665', 'H7667'}),
                           ('ALVIL-001', 'Ez 32:23', {'H6900', 'H6913'})):
            lex = self.s[(m, v)]['lexema']
            self.assertTrue(lex == B.NELKUL or kell <= set(lex.split('+')), (v, lex))
        self.assertEqual(self.s[('ALVIL-001', 'Mk 7:26')]['csoport'], 'nem_a_szo')
        for v in ('Mt 2:18', 'Luk 6:25'):
            self.assertEqual(self.s[('ALVIL-001', v)]['lexema'], B.NELKUL, v)

    def test_ki2218_minden_eltetese(self):
        """A besorolas_eltetesek.jsonl minden „elter” rekordja: a téves mai lexéma egyedül nem kerül elő."""
        with open(os.path.join(NAPLO, 'INDOK_ITELET', 'besorolas_eltetesek.jsonl'), encoding='utf-8') as f:
            rek = [json.loads(x) for x in f if x.strip()]
        rek = [r for r in rek if r['fajta'] == 'elter']
        self.assertEqual(len(rek), 27)
        for r in rek:
            lex = self.s[(r['motivum'], r['vers'])]['lexema']
            self.assertTrue(lex == B.NELKUL or set(r['javasolt']) & set(lex.split('+')), (r['vers'], lex))

    def test_probahely_nincs_a_kodban(self):
        with open(os.path.join(B.ITT, 'besorolo.py'), encoding='utf-8') as f:
            kod = f.read()
        self.assertEqual(re.findall(r'\b(?:\d?[A-ZÁÉ][a-zö-ű]+|\d[A-Z]\w+) \d+:\d+', kod), [])
        self.assertEqual(re.findall(r'\b[HG]\d{4}\b', kod), [])


class F172(unittest.TestCase):
    """A téves megnevezés legfeljebb 2%, az (a) és a (b) ágra külön is, mindkét szinten."""

    @classmethod
    def setUpClass(cls):
        import f172_meres as M
        cls.db, cls.ossz, cls.hibak = M.meres(B.Adat())
        cls.agak = M.AGAK

    def test_merce(self):
        self.assertEqual(self.db, 1599)
        t = {x[:3]: x for x in self.ossz}
        for szint in ('szo', 'vers'):
            for ag in self.agak:
                x = t[(szint, ag, 'opus')]
                self.assertGreater(x[3], 0, x)
                self.assertLessEqual(x[5], 0.02, x)

    def test_naplo_friss(self):
        ut = os.path.join(NAPLO, 'KAROLI_HALO_meres', 'F172_tevesztes.tsv')
        self.assertEqual([(r['szint'], r['ag'], r['biralo'], int(r['megnevezett']), int(r['teves']))
                          for r in B.TM.olvas(ut)], [x[:5] for x in self.ossz])


OSZTALYOK = ('Szabaly', 'Elofordulas', 'Elszamolas', 'Friss', 'Probahelyek', 'F172')


def parhuzamos():
    """Osztályonként külön folyamat, egyszerre; hiba esetén a kimenete is látszik."""
    futo = [(o, subprocess.Popen([sys.executable, os.path.abspath(__file__), o], stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT)) for o in OSZTALYOK]
    hibas = 0
    for o, p in futo:
        ki = p.communicate()[0].decode('utf-8', 'replace')
        m = re.search(r'Ran (\d+) test', ki)
        jo = p.returncode == 0 and m and int(m.group(1)) > 0
        hibas += not jo
        print('%-12s %s (%s teszt)' % (o, 'OK' if jo else 'BUKÁS', m.group(1) if m else '?'))
        if not jo:
            print(ki)
    return 1 if hibas else 0


if __name__ == '__main__':
    if len(sys.argv) > 1:
        unittest.main()
    sys.exit(parhuzamos())
