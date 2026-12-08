# -*- coding: utf-8 -*-
"""A sablontábla-osztálykapu tesztjei (F275): szabályonként bukó és átmenő sor, az ismert-lista csak-fogyhat logikája,
és a teljes tábla kapuja.

    python eszkozok/teszt_sablon_osztalykapu.py
"""
import contextlib
import io
import os
import sys
import tempfile
import time
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sablon_osztalykapu as K  # noqa: E402

FEJ = ('t.tabla.fejlec.biz', 'Bizonyosság', '-', '7')


def szabalyok(*sorok):
    """{(kulcs, szabály)} a megadott (kulcs, mondat, paraméterek, szakasz) sorok mérésén."""
    talalatok, hibak = K.meres(list(sorok))
    if hibak:
        raise AssertionError(hibak)
    return {(t[0], t[1]) for t in talalatok}


class Szabalyok(unittest.TestCase):
    def assertBukik(self, szabaly, *sorok):
        self.assertIn((sorok[0][0], szabaly), szabalyok(*sorok))

    def assertAtmegy(self, szabaly, *sorok):
        self.assertNotIn((sorok[0][0], szabaly), szabalyok(*sorok))

    def test_szam_egyeztetes(self):
        self.assertBukik('SZAM_EGYEZTETES', ('t.se', 'A motívum {n} helye közül 2 helyhez kapcsolnak utalást.', 'n:szam', '6'))
        self.assertAtmegy('SZAM_EGYEZTETES', ('t.se', 'A motívum {n} helyéhez kapcsolnak utalást.', 'n:szam', '6'))

    def test_szam_egyeztetes_testver_valtozat_kizarja(self):
        sor = ('t.se', 'A motívum {n} helye közül 2 helyhez kapcsolnak utalást.', 'n:szam', '6')
        self.assertAtmegy('SZAM_EGYEZTETES', sor, ('t.se.egy', 'A motívum egyetlen helyéhez kapcsolnak utalást.', '-', '6'),
                          ('t.se.nulla', 'A motívum helyeihez nem kapcsolnak utalást.', '-', '6'))

    def test_nevelo_szam(self):
        self.assertBukik('NEVELO_SZAM', ('t.ns', 'Ezt a {n} találat mutatja.', 'n:szam', '4'))
        self.assertAtmegy('NEVELO_SZAM', ('t.ns', 'Ezt {n|a} találat mutatja.', 'n:szam', '4'))

    def test_szam_valtozat(self):
        self.assertBukik('SZAM_VALTOZAT', ('t.sv', '{n} vers, mind egyenként', 'n:szam', '13'))
        self.assertAtmegy('SZAM_VALTOZAT', ('t.sv', '{n} vers, egyenként', 'n:szam', '13'))

    def test_szam_valtozat_egy_valtozattal(self):
        self.assertAtmegy('SZAM_VALTOZAT', ('t.sv', '{n} vers, mind egyenként', 'n:szam', '13'),
                          ('t.sv.egy', 'Egy vers, egyenként', '-', '13'))

    def test_nevelo_rogzitett(self):
        self.assertBukik('NEVELO_ROGZITETT', ('t.nr', 'Ezt a {szo} szó mutatja.', 'szo:lathato', '9'))
        self.assertAtmegy('NEVELO_ROGZITETT', ('t.nr', 'Ezt {szo|a} szó mutatja.', 'szo:lathato', '9'))

    def test_nevelo_hiany(self):
        self.assertBukik('NEVELO_HIANY', ('t.nh', 'A részletek {sz}.{p}. pontban olvashatók.', 'sz:szam, p:szam', '4'))
        self.assertAtmegy('NEVELO_HIANY', ('t.nh', 'A részletek {sz|a}.{p}. pontban olvashatók.', 'sz:szam, p:szam', '4'))

    def test_kod_nyers(self):
        self.assertBukik('KOD_NYERS', ('t.kn', 'Forrás: keresés {strongok|, }.', 'strongok:lista(strong)', 'k3'))
        self.assertAtmegy('KOD_NYERS', ('t.kn', 'Forrás: [keresés](#{strong}).', 'strong:strong', 'k3'))

    def test_kod_nyers_tavoli_lathato_mezo_nem_ment_fel(self):
        self.assertAtmegy('KOD_NYERS', ('t.kn', '**{szo}** · {strong}', 'szo:lathato, strong:strong', '4'))
        self.assertBukik('KOD_NYERS', ('t.kn', '{nev} szerint a keresés a teljes korpuszon, minden könyvben {strong} '
                                                'alapján történt.', 'nev:lathato, strong:strong', '4'))

    def test_sajat_utotag_nem_szukit(self):
        self.assertEqual(K._kizart_osztalyok('t.x.ures', {'t.x', 't.x.ures'}), {})
        self.assertEqual(K._kizart_osztalyok('t.x', {'t.x', 't.x.ures', 't.x.egy'}), {'0': {'*'}, '1': {'*'}})

    def test_szukites_parameterenkent(self):
        """A gazda 1. pontja (#1081): csak a változatból kieső számos paraméter próbája marad el."""
        kulcsok = {'t.x': frozenset({'n', 'l'}), 't.x.ures': frozenset({'n'}), 't.x.egy': frozenset({'n', 'l'})}
        self.assertEqual(K._kizart_osztalyok('t.x', kulcsok), {'0': {'l'}})   # az .egy mindent megtart: nincs szűkítés
        kulcsok['t.x.egy.reszlet'] = frozenset({'l'})                        # mélyebb sor: a változathoz tartozik
        self.assertEqual(K._kizart_osztalyok('t.x', kulcsok), {'0': {'l'}})

    def test_tobb_parametert_ejto_valtozat_nem_szukit(self):
        """A gazda 2. átnézése (#1081): a `.nincs` „nincs adat” ága (`s4.p6.tars.nincs`) több számos paramétert ejt:
        nem egy szám nulla-esete, a 0 próba fut."""
        kulcsok = {'t.x': frozenset({'n', 'p', 'l'}), 't.x.nincs': frozenset(), 't.x.ures': frozenset({'n', 'p'})}
        self.assertEqual(K._kizart_osztalyok('t.x', kulcsok), {'0': {'l'}})
        kulcsok = {'s4.p6.tars': frozenset({'n', 'p', 'tarsak'}), 's4.p6.tars.nincs': frozenset()}
        self.assertEqual(K._kizart_osztalyok('s4.p6.tars', kulcsok), {})

    def test_szukites_parameterenkent_a_meresben(self):
        sor = ('t.k', '{n} vers, mind egyenként. Lásd még {l|, }.', 'n:szam, l:lista(lathato)', '13')
        self.assertBukik('SZAM_VALTOZAT', sor, ('t.k.egy', '{n} vers, mind egyenként.', 'n:szam', '13'))
        self.assertAtmegy('SZAM_VALTOZAT', sor, ('t.k.egy', 'Egy vers. Lásd még {l|, }.', 'l:lista(lathato)', '13'))

    def test_hivatkozas(self):
        self.assertBukik('HIVATKOZAS', ('t.hv', 'A „PaRDeS-szint” oszlop mutatja.', '-', '7'), FEJ)
        self.assertAtmegy('HIVATKOZAS', ('t.hv', 'A „Bizonyosság” oszlop mutatja.', '-', '7'), FEJ)


class IsmertLista(unittest.TestCase):
    T1 = ('a.b', 'SZAM_EGYEZTETES', '1', 'egy: …')
    T2 = ('c.d', 'KOD_NYERS', 'statikus', 'nyersen')

    def setUp(self):
        self.mappa = tempfile.TemporaryDirectory()
        self.ut = os.path.join(self.mappa.name, 'ismert.tsv')

    def tearDown(self):
        self.mappa.cleanup()

    def ir(self, szoveg):
        with open(self.ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def test_uj_lista_es_ok_megmarad(self):
        self.assertEqual(K.ismert_ir([self.T1, self.T2], self.ut, 'scope=x'), 2)
        ismert = K.ismert_be(self.ut)
        self.assertEqual(set(ismert), {('a.b', 'SZAM_EGYEZTETES'), ('c.d', 'KOD_NYERS')})
        self.ir('kulcs\tszabaly\tok\na.b\tSZAM_EGYEZTETES\tvalódi (HF1): x\nc.d\tKOD_NYERS\tzaj: y\n')
        self.assertEqual(K.ismert_ir([self.T1], self.ut), 1)   # fogyhat
        self.assertEqual(K.ismert_be(self.ut), {('a.b', 'SZAM_EGYEZTETES'): 'valódi (HF1): x'})

    def test_ures_lista_sem_bovulhet(self):
        self.ir('kulcs\tszabaly\tok\n')
        with self.assertRaises(K.IsmertHiba):
            K.ismert_ir([self.T1], self.ut)

    def test_rovid_tablasor_hiba(self):
        self.ir('kulcs\tmondat\tparameterek\tszakasz\na.b\tSzöveg\n')
        self.assertRaises(K.TablaHiba, K.tabla_be, self.ut)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(K.main(['--tabla', self.ut]), 1)

    def test_csak_fogyhat(self):
        K.ismert_ir([self.T1], self.ut)
        with self.assertRaises(K.IsmertHiba):
            K.ismert_ir([self.T1, self.T2], self.ut)
        self.assertEqual(set(K.ismert_be(self.ut)), {('a.b', 'SZAM_EGYEZTETES')})   # nem írt

    def test_osszevet_uj_es_elavult(self):
        ismert = {('a.b', 'SZAM_EGYEZTETES'): 'x', ('e.f', 'HIVATKOZAS'): 'y'}
        uj, elavult = K.osszevet([self.T1, self.T2], ismert)
        self.assertEqual([t[0] for t in uj], ['c.d'])
        self.assertEqual(elavult, [('e.f', 'HIVATKOZAS')])

    def test_hibas_lista(self):
        for szoveg in ('kulcs\tszabaly\n',                                          # fejléc
                       'kulcs\tszabaly\tok\na.b\tSZAM_EGYEZTETES\n',               # mezőszám
                       'kulcs\tszabaly\tok\na.b\tNINCS_ILYEN\tx\n',                # szabálynév
                       'kulcs\tszabaly\tok\na.b\tSZAM_EGYEZTETES\t \n',            # üres ok
                       'kulcs\tszabaly\tok\na.b\tKOD_NYERS\tx\na.b\tKOD_NYERS\ty\n'):  # ismétlődő kulcs
            self.ir(szoveg)
            with self.assertRaises(K.IsmertHiba, msg=szoveg):
                K.ismert_be(self.ut)

    def test_kapu_elavult_sorra_bukik(self):
        """A teljes tábla mai ismert-listája egy már nem bukó sorral bővítve: a kapu 1-gyel lép ki."""
        with open(K.ISMERT, encoding='utf-8') as f:
            self.ir(f.read().rstrip('\n') + '\nnincs.ilyen.kulcs\tHIVATKOZAS\tzaj: próba\n')
        with contextlib.redirect_stdout(io.StringIO()) as ki:
            self.assertEqual(K.main(['--kapu', '--ismert', self.ut]), 1)
        self.assertIn('elavult ismert sor', ki.getvalue())

    def test_bovules(self):
        alap = {('a.b', 'SZAM_EGYEZTETES'): 'zaj: x'}
        ismert = dict(alap)
        ismert[('c.d', 'KOD_NYERS')] = 'valódi: y'
        ismert[('e.f', 'HIVATKOZAS')] = 'zaj: z; jóváhagyta: DT-F12'
        self.assertEqual(K.bovules(ismert, alap), [('c.d', 'KOD_NYERS')])
        self.assertEqual(K.bovules(alap, ismert), [])                  # fogyás: rendben

    def test_kapu_alaphoz_kepest_bovulesre_bukik(self):
        """A gazda 4. pontja (#1081): az alapon nem álló, jóváhagyás nélküli sor HIBA; a jóváhagyott átmegy."""
        with open(K.ISMERT, encoding='utf-8') as f:
            sorok = f.read().rstrip('\n').split('\n')
        torolt = next(s for s in sorok if s and not s.startswith('#') and not s.startswith('kulcs\t')
                      and not K.JOVAHAGYAS_RX.search(s.split('\t')[2]))     # az első jóváhagyás nélküli sor
        self.ir('\n'.join(s for s in sorok if s != torolt) + '\n')          # az alap: egy sorral kevesebb
        with contextlib.redirect_stdout(io.StringIO()) as ki:
            self.assertEqual(K.main(['--kapu', '--alap-fajl', self.ut]), 1)
        self.assertIn('bővült (csak fogyhat): %s %s' % tuple(torolt.split('\t')[:2]), ki.getvalue())
        jovahagyott = os.path.join(self.mappa.name, 'jovahagyott.tsv')
        with open(jovahagyott, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(s + '; jóváhagyta: DT-F1' if s == torolt else s for s in sorok) + '\n')
        with contextlib.redirect_stdout(io.StringIO()) as ki:
            self.assertEqual(K.main(['--kapu', '--ismert', jovahagyott, '--alap-fajl', self.ut]), 0, ki.getvalue()[-500:])

    def test_alap_nem_letezo_ref_hiba(self):
        with self.assertRaises(K.IsmertHiba):
            K.alap_be('nincs-ilyen-ref-f275')

    def test_kapu_uj_talalatra_bukik(self):
        with open(K.ISMERT, encoding='utf-8') as f:
            sorok = f.read().rstrip('\n').split('\n')
        torolt = next(s for s in sorok if s and not s.startswith('#') and not s.startswith('kulcs\t'))
        self.ir('\n'.join(s for s in sorok if s != torolt) + '\n')
        with contextlib.redirect_stdout(io.StringIO()) as ki:
            self.assertEqual(K.main(['--kapu', '--ismert', self.ut]), 1)
        self.assertIn('új találat: %s %s' % tuple(torolt.split('\t')[:2]), ki.getvalue())


class TeljesTabla(unittest.TestCase):
    def test_kapu_zold_es_gyors(self):
        kezdet = time.monotonic()
        with contextlib.redirect_stdout(io.StringIO()) as ki:
            rc = K.main(['--kapu'])
        self.assertEqual(rc, 0, ki.getvalue()[-2000:])
        self.assertLess(time.monotonic() - kezdet, 60)

    def test_ismert_lista_ok_alakja(self):
        for (kulcs, szabaly), ok in K.ismert_be().items():
            self.assertRegex(ok, r'^(valódi|látens|zaj)\b', '%s %s' % (kulcs, szabaly))


if __name__ == '__main__':
    unittest.main()
