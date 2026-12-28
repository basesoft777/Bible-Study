#!/usr/bin/env python3
"""teszt_bdb_folytatas.py — a hamis BDB-szakaszhatár jele: közös szabály, K1 és K2 kapu (F241-KI23.21).

Futtatás: python eszkozok/teszt_bdb_folytatas.py  (adatbázis és hálózat nélkül; a lexikon és a Sefaria-archívum nem kell)
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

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


class Orokles(unittest.TestCase):
    """F241: a folytatássor öröklésének három kivétele, a valós sorok (H1323, H5920, H0834) kis mása."""

    def test_alcimszonak_vett_folytatas_utan_a_szakasz_tovabb_el(self):
        s = [_sor(14, 'personification', '3', 'point', '-/3/-', szakasz='I'),
             _sor(15, '1i); בְּנוֺת', jelolo='alcimszo', ut='fej', alszocikk='1', folytatas='zarojel'),
             _sor(16, 'plural = villages', '4', 'point', '-/4/-', alszocikk='1'),
             _sor(17, 'in phrases', '5', 'point', '-/5/-', alszocikk='1'),
             _sor(18, 'אַחֵר héber alcímszó', jelolo='alcimszo', ut='fej', alszocikk='1'),
             _sor(19, 'x', '6', 'point', '-/6/-', alszocikk='1')]
        uj = F.utvonal_oroklo(s)
        self.assertEqual([x['szakasz'] for x in uj], ['I', 'I', 'I', 'I', '', ''])
        self.assertEqual([x['alszocikk'] for x in uj[2:4]], ['1', '1'])
        self.assertEqual([x['utvonal'] for x in uj[2:4]], ['-/4/-', '-/5/-'])
        self.assertEqual(F.utvonal_oroklo(uj), uj)

    def test_heber_alcimszo_utani_sorok_nem_kapnak_szakaszt(self):
        s = [_sor(1, 'a', '1', 'point', szakasz='I'), _sor(2, 'אַחֵר', jelolo='alcimszo', ut='fej', alszocikk='1'),
             _sor(3, 'b', '2', 'point', alszocikk='1')]
        self.assertEqual(F.utvonal_oroklo(s)[2]['szakasz'], '')

    def test_cafolt_resz_nem_oroklodik(self):
        s = [_sor(3, 'substantive height', 'I.', 'point', '-/-/-', resz='I'),
             _sor(4, 'II. As preposition upon', jelolo='section', ut='-/-/-', resz='I'),
             _sor(13, 'the basis (compare', jelolo='section', ut='-/1/f', resz='I'),
             _sor(14, 'III). And so often', jelolo='alcimszo', ut='fej', folytatas='zarojel')]
        uj = F.utvonal_oroklo(s)
        self.assertEqual((uj[3]['resz'], uj[3]['utvonal']), ('', '-/1/f'))
        self.assertEqual(F.utvonal_oroklo(uj), uj)
        s[1]['szoveg'] = 'As preposition upon'                  # cáfolat nélkül a rész öröklődik
        self.assertEqual(F.utvonal_oroklo(s)[3]['resz'], 'I')

    def test_note_utan_a_sajat_utvonal_marad(self):
        s = [_sor(29, 'conjunctions', 'f.', 'point', '-/8/f'), _sor(30, 'Note1אֲשֶׁר a link (compare', jelolo='section', ut='-/8/f'),
             _sor(31, '8c), Isa 28:12', jelolo='alcimszo', ut='fej', folytatas='zarojel')]
        uj = F.utvonal_oroklo(s)
        self.assertEqual(uj[2]['utvonal'], 'fej')
        self.assertEqual(F.utvonal_oroklo(uj), uj)
        s[1]['szoveg'] = 'Noteworthy (compare'                   # nem számozott Note: az útvonal öröklődik
        self.assertEqual(F.utvonal_oroklo(s)[2]['utvonal'], '-/8/f')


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


class JavitoKor(unittest.TestCase):
    """A #1525 független ellenőrzésének leletei (kapitányi döntés, 2026-12-25)."""
    MASIK_14 = ('H0646/12 H1004/5 H1980/31 H2029/4 H2470/4 H2505/10 H3588/6 H4294/7 H5315/40 H5608/12 H6258/17 H7235/11 H8254/5 H9005/54').split()

    @staticmethod
    def _kulcsos(rel):
        return {'%s/%s' % (r['strong'], r['sorszam']): r for r in J.tabla_olvas(os.path.join(GYOKER, *rel.split('/')))}

    def test_ellentmondas_csak_a_zart_listan_allo_sort_jeloli(self):
        b, f, h, n = 'utalas', J.FOLYAMATOS, J.BLOKK, J.NINCS
        self.assertEqual(J.osztalyoz(b, h, f, 'hamis', 'folytatas'), (b, 'olvasott'))           # a kapcsoló alapból be
        self.assertEqual(J.osztalyoz(b, h, f, 'hamis', 'folytatas', False), (F.NYITOTT, 'tanu_ellentmond'))
        self.assertEqual(J.osztalyoz(b, h, f, 'hamis', ''), (F.NYITOTT, 'tanu_ellentmond'))
        self.assertEqual(J.osztalyoz(b, h, f, 'hamis', '', True), (F.NYITOTT, 'tanu_ellentmond'))
        for l1, l2 in ((f, f), (f, n), (n, f)):
            self.assertEqual(J.osztalyoz(b, l1, l2, 'hamis', ''), (b, '-'))
        for l1, l2, ok in ((f, h, 'tanu_ellene'), (h, n, 'tanu_ellene'), (n, n, 'nincs_tanu')):
            self.assertEqual(J.osztalyoz(b, l1, l2, 'hamis', ''), (F.NYITOTT, ok))
        self.assertEqual(J.osztalyoz(b, f, f, 'hamis', 'uj_fej', True), (F.NYITOTT, 'uj_fej'))
        for o, ok in (('hamis_ellenorzendo', 'vegyes'), ('cimszo_folytatas', 'cimszo_folytatas'), ('-', 'csak_tervezo')):
            self.assertEqual(J.osztalyoz('', f, f, o, ''), (F.NYITOTT, ok))

    def test_olvasott_lista(self):
        o = self._kulcsos(J.OLVASOTT)
        jel = self._kulcsos(J.JELOLTEK)
        egy = {k for k, r in o.items() if r['itelet'] == 'folytatas'}
        self.assertEqual(len(egy), 28)
        self.assertIn('H2403/13', egy)
        self.assertEqual(egy, {k for k, r in jel.items() if r['ok'] == 'olvasott'})
        self.assertEqual({r['ok'] for k, r in jel.items() if k in egy and r['osztaly'] in F.JELEK}, {'olvasott'})
        self.assertEqual({k for k, r in o.items() if r['itelet'] == 'uj_fej'}, {'H7533/9', 'H7725/48'})
        for k, r in o.items():
            self.assertIn(jel[k]['osztaly'], (F.NYITOTT,) if r['itelet'] == 'uj_fej' else F.JELEK, k)
            self.assertTrue(o[k]['indok'].strip(), k)

    def test_zart_lista(self):
        olv = J.tabla_olvas(os.path.join(GYOKER, *J.OLVASOTT.split('/')))
        tabla = J.tabla_olvas(os.path.join(GYOKER, *J.TABLA.split('/')))
        self.assertEqual(J.olvasott_hibak(olv, tabla), [])
        egy = next(x for x in olv if x['itelet'] == 'folytatas')
        kulcs = (egy['strong'], egy['sorszam'])
        uj_sor = dict(egy, strong='H0001', sorszam='7')
        atirt = [dict(r, szoveg=r['szoveg'] + ' x') if (r['strong'], r['sorszam']) == kulcs else r for r in tabla]
        for o, t, resz in (
                (olv + [uj_sor], tabla, '29'),                                                   # 29. sor
                ([x for x in olv if x is not egy], tabla, '27'),
                ([uj_sor if x is egy else x for x in olv], tabla, 'lenyomat'),                   # csere azonos darabszámmal
                (olv, atirt, 'a szöveg az olvasás óta változott'),
                (olv, [r for r in tabla if (r['strong'], r['sorszam']) != kulcs], 'nincs a táblában'),
                ([dict(x, szoveg_hash='0' * 16) if x is egy else x for x in olv], atirt, 'lenyomat'),   # a lista hash-e átírva
                (olv + [dict(uj_sor, itelet='mas')], tabla, 'ismeretlen ítélet')):
            hibak = J.olvasott_hibak(o, t)
            self.assertTrue(any(resz in h for h in hibak), (resz, hibak))

    def test_uj_igetorzs_below_utan_nem_jelolt(self):
        for elozo, szoveg, vart in (('Participle שָׁטִים see שׁוּט denominative below', 'Po`l. go eagerly, quickly', ''),
                                    ('x above', 'Qal. rest', ''),
                                    ('see above', 'Qal near the end) Num 12:2', 'utalas'), ('compare below', 'Pi`el; x', 'utalas'), ('x see below', 'Pi`el above)', 'utalas'),
                                    ('Amos 7:13 compare below', '2 below; x', 'utalas'), ('2Chr 28:23, see', 'Qal.', 'utalas')):
            self.assertEqual(F.bizonyitek(elozo, _sor(9, szoveg)), vart, (elozo, szoveg))
        jel = self._kulcsos(J.JELOLTEK)
        self.assertNotIn(jel.get('H7751/4', {}).get('osztaly'), F.JELEK)
        for k in self.MASIK_14:
            self.assertEqual(jel[k]['osztaly'], 'utalas', k)

    def test_sajat_igetorzs_fej_utan_megmarad(self):
        s = [_sor(1, 'x verb Pe`al warned (compare', jelolo='fej', ut='fej'), _sor(2, 'Hiph`il warn).', ut="Pe'al/-/-", folytatas='zarojel')]
        self.assertEqual(F.utvonal_oroklo(s)[1]['utvonal'], "Pe'al/-/-")
        self.assertEqual(F.utvonal_oroklo(F.utvonal_oroklo(s)), F.utvonal_oroklo(s))
        s[1]['utvonal'] = '-/1/-'                    # törzs nélküli pont nem saját fej
        self.assertEqual(F.utvonal_oroklo(s)[1]['utvonal'], 'fej')

    def test_cimszo_folytatas_mind_nev_szerint(self):
        ki21 = self._kulcsos(J.KI23_21)
        lista = {'%s/%s' % (x['strong'], x['sorszam']): x for x in F.lista_olvas(GYOKER)}
        cim = [k for k, r in ki21.items() if r['osztaly'] == 'cimszo_folytatas']
        jel = self._kulcsos(J.JELOLTEK)        # a jelölt sor a beírás után lekerül a listáról
        self.assertEqual([k for k in cim if k not in lista and jel.get(k, {}).get('osztaly') not in F.JELEK], [])

    def test_ot_szakasz_nem_maradhat_ures(self):
        hu = [{'strong': s, 'sorszam': n, 'szoveg_hu': 'x'} for s, n in J.OT_SZAKASZ]
        self.assertEqual(len(J.OT_SZAKASZ), 5)
        self.assertEqual(J.ot_szakasz_hibak(hu), [])
        hu[0]['szoveg_hu'] = ' '
        self.assertEqual(len(J.ot_szakasz_hibak(hu)), 1)
        self.assertEqual(len(J.ot_szakasz_hibak([])), 5)


class Ujraszamol(unittest.TestCase):
    def test_serult_lista_megallitja_a_jelolot(self):
        with mock.patch.object(J, 'olvasott_hibak', return_value=['x']), mock.patch.object(J, 'sefaria_folyamok') as sef:
            with self.assertRaises(SystemExit):
                J.jeloltek(J.GYOKER, 'x')
            sef.assert_not_called()

    def test_idegen_gyoker_iras_elott_megall(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(J, 'jeloltek') as jel, \
                mock.patch.object(J, 'lista_ir') as lista, mock.patch.object(J, 'oszlop_ir') as oszlop:
            with self.assertRaises(SystemExit):
                J.ujraszamol(d, '2026-01-01', 'x', True)
            for m in (jel, lista, oszlop):
                m.assert_not_called()

    def test_vers_szabaly_pont_is_frissul_a_versjelentes_utan(self):
        sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'bdb_jelolt'))
        import hu_illeszt as HI
        futott = []
        with mock.patch.object(J, 'jeloltek', return_value=[]), mock.patch.object(J, 'lista_kulonbseg'), \
                mock.patch.object(J, 'osszegzes'), mock.patch.object(J, 'lista_ir'), mock.patch.object(J, 'oszlop_ir', return_value=0), \
                mock.patch.object(J, '_ir'), mock.patch.object(J, 'ures_lista'), mock.patch.object(J, 'tabla_olvas', return_value=[]), \
                mock.patch.object(J, 'ot_szakasz_hibak', return_value=[]), mock.patch.object(HI, 'general', return_value=([], None)), \
                mock.patch.object(HI, 'hatar_lista', return_value=0), mock.patch.object(HI, 'fajl_szoveg', return_value=''), \
                mock.patch.object(HI, 'hatar_hibak', return_value=[]), \
                mock.patch.object(J.subprocess, 'run', side_effect=lambda a, **k: futott.append(os.path.basename(a[1]))):
            J.ujraszamol(J.GYOKER, '2026-01-01', 'x', True)
        self.assertEqual(futott, ['bdb_vers_jelentes.py', 'vers_szabaly_pont.py'])


if __name__ == '__main__':
    unittest.main()
