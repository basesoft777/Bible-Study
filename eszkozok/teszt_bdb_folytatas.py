#!/usr/bin/env python3
"""teszt_bdb_folytatas.py — a hamis BDB-szakaszhatár jele: közös szabály, K1 és K2 kapu (F241-KI23.21).

Futtatás: python eszkozok/teszt_bdb_folytatas.py  (adatbázis és hálózat nélkül; a lexikon és a Sefaria-archívum nem kell)
"""
import os
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(GYOKER, 'eszkozok'), os.path.join(GYOKER, 'eszkozok', 'bdb_jelolt')]
import bdb_folytatas as F  # noqa: E402
import folytatas_jelolt as J  # noqa: E402


def _sor(n, szoveg, jel='', jelolo='bekezdes', ut='-/1/-', bdb='B1', strong='H0001', **kw):
    return dict({'strong': strong, 'bdb_id': bdb, 'sorszam': str(n), 'alszocikk': '0', 'szakasz': '', 'resz': '', 'utvonal': ut,
                 'jelolo': jelolo, 'jel': jel, 'szoveg': szoveg}, **kw)


def tabla():
    return [_sor(1, 'H0001. x', jelolo='cim', ut='cim'), _sor(2, 'רַע adjective bad', jelolo='fej', ut='fej'),
            _sor(3, 'evil deeds (compare רֹעַ', '1', 'point'), _sor(4, '4); בֶּצַע רע Hab 2:9.'),
            _sor(5, 'distress, see', '2', 'point', '-/2/-'), _sor(6, '3 below'), _sor(7, 'Note: valódi bekezdés')]


def lista(*sorok):
    return [dict(zip(F.LISTA_OSZLOPOK, x)) for x in sorok]


def jelolve(jelek):
    return [dict(r, folytatas=jelek.get(r['sorszam'], '')) for r in tabla()]


JO = {'4': 'zarojel', '6': 'utalas'}


class Bizonyitek(unittest.TestCase):
    def egy(self, elozo, szoveg, **kw):
        return F.bizonyitek(elozo, _sor(9, szoveg, **kw))

    def test_folytatasok(self):
        for elozo, szoveg, vart in (
                ('Gen 6:12 (P; see דֶּרֶךְ', '6), נַפְשׁוֺ Prov 6:32', 'zarojel'), ('(compare', "Pi`el), perhaps", 'zarojel'),
                ('adjective, of a people of קֹרַח', '2; always with article', 'utalas'), ('Job 39:12 see', 'Qal 3 b. b. put back', 'utalas'),
                ('2Chr 28:23, see', 'Qal.', 'utalas'), ('שְׂאֵר,', '2 above', 'utalas')):
            self.assertEqual(self.egy(elozo, szoveg), vart, (elozo, szoveg))

    def test_valodi_kezdetek(self):
        for elozo, szoveg, kw in (
                ('garment; 342) —', 'Qal, only Participle active', {}), ('Jer 52:16; 39:10.', '2, leave or keep over', {}),
                ('1 spring of water :', 'a; figurative, of', {}), ('Gen 21:15 (E).', 'I, II. שִׂימָה see I, II. שׂום.', {}),
                ('(see', '4); x', {'jel': '4'}), ('(see', '4); x', {'jelolo': 'point'}), ('(see', '4); x', {'jelolo': 'fej'}), ('', '4); x', {})):
            self.assertEqual(self.egy(elozo, szoveg, **kw), '', (elozo, szoveg))

    def test_harom_tagu_zarojel(self):
        """A „(… | 3 and | 4)” harmadik tagja az első nyitó zárójelét zárja; másik szócikk sora nem folytatás."""
        s = [_sor(1, 'x (see', '1', 'point'), _sor(2, '3; and'), _sor(3, '4) y'), _sor(4, '5) z', bdb='B2')]
        self.assertEqual([b for _r, b, _e in F.bizonyitekok(s)], ['', 'utalas', 'zarojel', ''])


class Osszefuzes(unittest.TestCase):
    def test_logikai_szakasz(self):
        self.assertEqual([[r['sorszam'] for r in x] for x in F.logikai_szakaszok(jelolve(JO))], [['1'], ['2'], ['3', '4'], ['5', '6'], ['7']])
        self.assertEqual(F.osszefuz(['a ', '', None, 'b']), 'a b')

    def test_oszlop_nelkul_semmi_sem_valtozik(self):
        self.assertEqual(F.utvonal_oroklo(tabla()), tabla())
        self.assertEqual(F.utvonal_oroklo(jelolve({})), jelolve({}))

    def test_utvonal_oroklodik_es_ismetelheto(self):
        s = jelolve(JO)
        s[5].update(utvonal='-/3/-', szakasz='II', jelolo='alcimszo', alszocikk='1')
        uj = F.utvonal_oroklo(s)
        self.assertEqual([uj[5][m] for m in ('utvonal', 'szakasz', 'jelolo', 'alszocikk', 'szoveg')], ['-/2/-', '', 'bekezdes', '0', '3 below'])
        self.assertEqual(F.utvonal_oroklo(uj), uj)
        self.assertEqual(s[5]['utvonal'], '-/3/-')               # a bemenet nem változik

    def test_belso_fej_utan_a_belso_pont_folytatodik(self):
        s = jelolve(JO)
        s[4]['belso_fejek'] = '3|a.|-/2/a;9|b.|-/2/b'
        for sajat, vart in (('-/2/b', '-/2/b'), ('-/2/a', '-/2/-'), ('fej', '-/2/-')):     # csak az utolsó belső fej él tovább
            s[5]['utvonal'] = sajat
            self.assertEqual(F.utvonal_oroklo(s)[5]['utvonal'], vart)
            self.assertEqual(F.utvonal_oroklo(F.utvonal_oroklo(s)), F.utvonal_oroklo(s))


class K1(unittest.TestCase):
    def test_pozitiv(self):
        self.assertEqual(F.tabla_hibak(jelolve(JO), []), [])

    def test_oszlop_nelkul_a_varhato_lista_fedi(self):
        jo = lista(('H0001', '4', 'varhato', 'zarojel', 'ok'), ('H0001', '6', 'varhato', 'utalas', 'ok'))
        self.assertEqual(F.tabla_hibak(tabla(), jo), [])
        self.assertEqual(len(F.tabla_hibak(tabla(), jo[:1])), 1)
        self.assertEqual(len(F.tabla_hibak(tabla(), [])), 2)

    def test_negativ(self):
        for jelek, l, resz in (
                ({'4': 'zarojel'}, [], 'jelöletlen hamis szakaszhatár (utalas)'),
                (dict(JO, **{'7': 'utalas'}), [], 'bizonyítéka ma nincs meg'), (dict(JO, **{'4': 'utalas'}), [], 'bizonyítéka ma nincs meg'),
                (dict(JO, **{'4': 'x'}), [], 'ismeretlen'), (dict(JO, **{'3': 'zarojel'}), [], 'bizonyítéka ma nincs meg'),
                (JO, [('H0001', '4', 'nyitott', 'zarojel', 'ok')], 'nyitott listán'),
                (JO, [('H0001', '99', 'nyitott', 'zarojel', 'ok')], 'nincs a táblában'),
                ({'4': 'zarojel'}, [('H0001', '6', 'nyitott', 'utalas', ' ')], 'oka hibás'),
                ({'4': 'zarojel'}, [('H0001', '6', 'varhato', 'utalas', 'ok')], 'ki kell ürülnie')):
            hibak = F.tabla_hibak(jelolve(jelek), lista(*l))
            self.assertTrue(any(resz in h for h in hibak), (jelek, l, hibak))

    def test_nyitott_sor_megengedett(self):
        self.assertEqual(F.tabla_hibak(jelolve({'4': 'zarojel'}), lista(('H0001', '6', 'nyitott', 'utalas', 'nincs_tanu'))), [])

    def test_valodi_tabla_es_lista(self):
        self.assertEqual(F.tabla_hibak(J.tabla_olvas(os.path.join(GYOKER, *J.TABLA.split('/'))), F.lista_olvas(GYOKER)), [])


class K2(unittest.TestCase):
    @staticmethod
    def hu(uresek, kat='jelolo_nelkul'):
        return [{'strong': 'H0001', 'sorszam': r['sorszam'], 'szoveg_hu': '' if r['sorszam'] in uresek else 'szöveg', 'kategoria': kat} for r in tabla()]

    def test_pozitiv(self):
        self.assertEqual(F.ures_hu_hibak(jelolve(JO), self.hu('146'), []), [])
        self.assertEqual(F.ures_hu_hibak(jelolve(JO), self.hu('17'), lista(('H0001', '7', 'nyitott', 'megjegyzes', 'ok'))), [])

    def test_negativ(self):
        for hu, l, resz in ((self.hu('7'), [], 'indok nélküli'), (self.hu('4', 'szakasz'), [], 'szakaszonként fordított'),
                            (self.hu(''), [('H0001', '7', 'nyitott', 'x', 'ok')], 'elavult listasor'),
                            (self.hu('7'), [('H0001', '7', 'varhato', 'x', 'ok')], '`varhato` listasor'),
                            (self.hu('4'), [('H0001', '4', 'nyitott', 'x', 'ok')], 'az üres cellák listáján'),
                            (self.hu('7'), [('H0001', '7', 'nyitott', 'x', '')], 'oka hibás')):
            hibak = F.ures_hu_hibak(jelolve(JO), hu, lista(*l))
            self.assertTrue(any(resz in h for h in hibak), (l, hibak))

    def test_valodi_tabla_es_lista(self):
        self.assertEqual(F.ures_hu_hibak(J.tabla_olvas(os.path.join(GYOKER, *J.TABLA.split('/'))),
                                         J.tabla_olvas(os.path.join(GYOKER, 'adat', 'bdb_szakasz_hu.tsv')), F.lista_olvas(GYOKER, F.URES_LISTA_UT)), [])


class Tanu(unittest.TestCase):
    def test_illeszkedes(self):
        a, b = J.tokenek('wicked deeds of men compare רֹעַ'), J.tokenek('4); בֶּצַע רע wrong gain')
        egyben = J.tokenek(J.html_szoveg('<p>wicked deeds of men (compare <x>רֹעַ</x> <b>4</b>); בֶּצַע רע <i>wrong gain</i></p>'))
        torve = J.tokenek(J.html_szoveg('<p>wicked deeds of men (compare רֹעַ</p><div class="point"><b>4</b>); בֶּצַע רע wrong gain</div>'))
        self.assertEqual(J.illeszkedes(egyben, a, b), J.FOLYAMATOS)
        self.assertEqual(J.illeszkedes(torve, a, b), J.BLOKK)
        self.assertEqual(J.illeszkedes(egyben + torve, a, b), J.VITAS)
        self.assertEqual(J.illeszkedes(J.tokenek('egészen más szöveg 4'), a, b), J.NINCS)


class OszlopIras(unittest.TestCase):
    def test_csak_az_oszlop_valtozik(self):
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 't.tsv')
            eredeti = '# a\n# b\nstrong\tsorszam\tszoveg\teredet\r\nH0001\t1\tx\tnyers\r\nH0001\t2\t4) y\tnyers\r\n'
            with open(ut, 'w', encoding='utf-8', newline='') as f:
                f.write(eredeti)
            jel = [{'strong': 'H0001', 'sorszam': '2', 'osztaly': 'zarojel'}, {'strong': 'H0001', 'sorszam': '1', 'osztaly': 'nyitott'}]
            self.assertEqual(J.oszlop_ir(ut, jel, True), 1)
            vart = '# a\n# b\nstrong\tsorszam\tszoveg\teredet\tfolytatas\r\nH0001\t1\tx\tnyers\t\r\nH0001\t2\t4) y\tnyers\tzarojel\r\n'
            for _ in range(2):                                  # másodszor is: az oszlop felülíródik, nem kettőződik
                with open(ut, encoding='utf-8', newline='') as f:
                    self.assertEqual(f.read(), vart)
                J.oszlop_ir(ut, jel, True)
            with self.assertRaises(SystemExit):
                J.oszlop_ir(ut, [{'strong': 'H9999', 'sorszam': '1', 'osztaly': 'zarojel'}], True)


if __name__ == '__main__':
    unittest.main()
