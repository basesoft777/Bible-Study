#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_hibaok_szamlalo.py -- F241-D20: a `hibaok_szamlalo.py` egységtesztje.

Szintetikus TSV- és lap-mappákon ellenőrzi a három ok számlálóját:
- (a) szotari_jel: mintaillesztés a forditasok.tsv `forditas_hu` oszlopában
  és a lapokon.
- (b) pontcim: a `bdb_szakasz_hu.tsv` jelöletlen sorai (kategoria = jelolo_nelkul,
  utvonal = 'cim' vagy '-/N/-', szoveg_hu üres).
- (c) sece_homonim: NotImplementedError, ha a függvény a SECE táblán fut.

A teszt ideiglenes mappát épít, és a `hibaok_szamlalo` modul `GYOKER`,
`ADAT`, `KONK`, `LEXIKON`, `PROBA` konstansait monkey-patcheli, így a
számláló a szintetikus fájlokon dolgozik.

Futtatás: python eszkozok/teszt_hibaok_szamlalo.py
"""
import inspect
import os
import shutil
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)
import hibaok_szamlalo as HS  # noqa: E402


def _ir(ut, tartalom):
    p = ut
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(tartalom)


# Minimális, önálló fejlécek a szintetikus táblákhoz.
FEJ_FORDITASOK = 'szotar\tstrong\tentry_id\tjelentes_szam\tmezo\tforras_hash\tforditas_hu\tallapot\tmodell\tdatum\tterminologia_verzio\tmegjegyzes'
FEJ_BDB_SZAKASZ = 'strong\tsorszam\tbdb_id\tszakasz\tresz\tutvonal\tjel\tkategoria\thorgony\thu_kezdet\thu_hossz\tszoveg_hu\tforditas_forras_hash\tproveniencia'


class HibaokSzamlaloTeszt(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='hibaok_sz_')
        self._regi = (HS.GYOKER, HS.ADAT, HS.KONK, getattr(HS, 'LEXIKON', None), getattr(HS, 'PROBA', None))
        self._regi_lap = HS.LAP_KIMENET
        HS.GYOKER = self.root
        HS.ADAT = os.path.join(self.root, 'adat')
        HS.KONK = os.path.join(self.root, 'konkordancia')
        HS.LEXIKON = os.path.join(self.root, 'lexikon')
        HS.PROBA = os.path.join(self.root, 'generalt_proba')

    def tearDown(self):
        HS.GYOKER, HS.ADAT, HS.KONK, HS.LEXIKON, HS.PROBA = self._regi
        HS.LAP_KIMENET = self._regi_lap
        shutil.rmtree(self.root, ignore_errors=True)

    def _ir_forditasok(self, sorok):
        tartalom = '# fejlec-komment\n%s\n%s\n' % (FEJ_FORDITASOK, '\n'.join(sorok))
        _ir(os.path.join(HS.ADAT, 'forditasok.tsv'), tartalom)

    def _ir_bdb(self, sorok):
        tartalom = '# fejlec-komment\n%s\n%s\n' % (FEJ_BDB_SZAKASZ, '\n'.join(sorok))
        _ir(os.path.join(HS.ADAT, 'bdb_szakasz_hu.tsv'), tartalom)

    def _ir_lapok(self, tartalom_elso='nincs itt semmi'):
        """A négy előnézeti lap (CEL_LAPOK) a LAP_KIMENET alatt; az elsőnek a
        megadott tartalma van, a többi semleges. A lapmutató csak így mér."""
        kimenet = os.path.join(self.root, 'elonezet')
        for i, azon in enumerate(HS.CEL_LAPOK):
            _ir(os.path.join(kimenet, 'lexikon', azon + '_TUDOMANYOS.md'),
                tartalom_elso if i == 0 else 'nincs itt semmi')
        HS.LAP_KIMENET = kimenet

    def _ir_lap(self, nev, tartalom):
        _ir(os.path.join(HS.LEXIKON, nev), tartalom)

    # --- (a) szotari_jel
    def test_a_talalat_a_tablaban(self):
        self._ir_forditasok([
            'BDB\tH0001\tH0001\t1\tforditas_hu\thash1\taz első jel: Kt meg Qr\tkezi\t\t\t\t',
            'Thayer\tG0001\tG0001\t1\tforditas_hu\thash2\tJastr is We látszik\tkezi\t\t\t\t',
            'TBESG\tG0001\tG0001\t1\tforditas_hu\thash3\tnincs jel itt\tkezi\t\t\t\t',  # nem BDB/Thayer
        ])
        self._ir_lapok()
        tabla_db, lap_db, peldak = HS.szamol_szotari_jel()
        # Kt (1) + Qr (1) + Jastr (1) + We (1) = 4 a táblában; a TBESG-sor nem számít
        self.assertEqual(tabla_db, 4)
        self.assertEqual(lap_db, 0)
        self.assertEqual(len(peldak), 2)  # két forrás-sorból jönnek a példák

    def test_a_talalat_a_lapon(self):
        self._ir_forditasok(['BDB\tH0001\tH0001\t1\tforditas_hu\thash1\ttiszta szöveg\tkezi\t\t\t\t'])
        self._ir_lapok('# Lap\nKt előfordul és Jastr is.')
        tabla_db, lap_db, peldak = HS.szamol_szotari_jel()
        self.assertEqual(tabla_db, 0)
        self.assertEqual(lap_db, 2)  # Kt + Jastr
        self.assertGreater(len(peldak), 0)
        self.assertTrue(any('Kt' in p for p in peldak))

    def test_a_nincs_talalat(self):
        self._ir_forditasok(['BDB\tH0001\tH0001\t1\tforditas_hu\thash1\ttiszta szöveg, jelek nélkül\tkezi\t\t\t\t'])
        self._ir_lapok('nincs itt semmi')
        tabla_db, lap_db, peldak = HS.szamol_szotari_jel()
        self.assertEqual(tabla_db, 0)
        self.assertEqual(lap_db, 0)

    # --- (b) pontcim
    def test_b_pontcim_nem_merheto_a_vart_allapot(self):
        # A B17 teljes mérőszabálya hiányzik: a nem mérhetőség a várt állapot
        # (NotImplementedError), nem 0 -- a marker-join 0-ja nem pontcím-mérés.
        self._ir_bdb([
            'H0001\t1\tBDB17\t\t\tcim\t\tjelolo_nelkul\t\t\t\t\thash\tscope=H0001',
        ])
        with self.assertRaises(NotImplementedError):
            HS.szamol_pontcim()

    def test_b_pontcim_nem_merheto_talalat_nelkul_sem_nulla(self):
        self._ir_bdb([
            'H0001\t1\tBDB17\t\t\t-/1/-\t1\tilleszkedik\t1\t100\t50\tszöveg\thash\tscope=H0001',
        ])
        with self.assertRaises(NotImplementedError):
            HS.szamol_pontcim()

    # --- (c) sece_homonim
    def test_c_notimplemented(self):
        # A SECE homonim számláló mindig NotImplementedError-t dob, amíg a
        # szerkesztői döntés meg nem születik a homonim fogalmáról.
        self._ir_lap('BARMELY.md', 'H1200 szócikk')
        with self.assertRaises(NotImplementedError):
            HS.szamol_sece_homonim()

    # --- (d) B81: sece_homonim_g1311_h2254 és sece_homonim_alsor
    def _valos_adat(self):
        """A valós repó adat/ mappája (a setUp ideiglenesre állította át az ADAT-ot)."""
        HS.ADAT = self._regi[1]

    def test_d_g1311_nem_importal_lapgenbol(self):
        forras = inspect.getsource(HS.szamol_sece_homonim_g1311_h2254)
        self.assertNotIn('lapgen', forras)
        self.assertNotIn('_SECE_HOMONIM_JAVITAS', inspect.getsource(HS))

    def test_d_g1311_valos_adat_nulla(self):
        self._valos_adat()
        tabla_db, lap_db, peldak = HS.szamol_sece_homonim_g1311_h2254()
        self.assertEqual(tabla_db, 0)
        self.assertIsNone(lap_db)  # lap-kimenet nélkül nincs lapmérés

    def test_d_alsor_valos_adat_nulla(self):
        self._valos_adat()
        tabla_db, lap_db, peldak = HS.szamol_sece_homonim_alsor()
        self.assertEqual(tabla_db, 0)
        self.assertIsNone(lap_db)
        self.assertIn('B81 referencián kívüli sor: 0', peldak[0])

    def test_d_tobbstrongos_cella_bontasa(self):
        self.assertEqual(HS.glossza_cellabol('H2416 vagy H2417 *(a szólista csak a szóalakot közli)*',
                                             'H2416: élet / H2417: élő', 'H2416'), 'élet')
        self.assertEqual(HS.glossza_cellabol('H2416 vagy H2417 *(x)*', 'H2416: élet / H2417: élő', 'H2417'), 'élő')
        self.assertEqual(HS.glossza_cellabol('H2254', 'elpusztítani', 'H2254'), 'elpusztítani')

    def test_d_kiolvashatatlan_cella_hibat_dob(self):
        with self.assertRaises(RuntimeError):
            HS.glossza_cellabol('H2416 vagy H2417', 'élet, élő', 'H2416')
        with self.assertRaises(RuntimeError):
            HS.glossza_cellabol('H2416 vagy H2417', 'H2417: élő', 'H2416')

    def test_d_hianyzo_b81_sor_tabla_hiba(self):
        # B81 csak fejléccel: egyik pár sem áll benne.
        _ir(os.path.join(HS.ADAT, 'sece_homonim_alsor.tsv'),
            'gorog_strong\theber_strong\tb15_entry_id\tforras\tindok\n')
        glosszak = ['H2254\tH2254B\t\tigen\tto destroy\th\telpusztítani\tsonnet\tm\td\t']
        _ir(os.path.join(HS.ADAT, 'glosszak_heber_hu.tsv'),
            'strong\tentry_id\tkapcsolat\tfo\tglossza_en\tforras_hash\tglossza_hu\tallapot\tmodell\tdatum\tmegjegyzes\n'
            + '\n'.join(glosszak) + '\n')
        self.assertEqual(HS.szamol_sece_homonim_g1311_h2254()[0], 1)
        self.assertEqual(HS.szamol_sece_homonim_alsor()[0], 5)

    def test_d_masik_entry_id_tabla_hiba(self):
        _ir(os.path.join(HS.ADAT, 'sece_homonim_alsor.tsv'),
            'gorog_strong\theber_strong\tb15_entry_id\tforras\tindok\nG1311\tH2254\tH2254A\tf\ti\n')
        _ir(os.path.join(HS.ADAT, 'glosszak_heber_hu.tsv'),
            'strong\tentry_id\tkapcsolat\tfo\tglossza_en\tforras_hash\tglossza_hu\tallapot\tmodell\tdatum\tmegjegyzes\n'
            'H2254\tH2254B\t\tigen\tto destroy\th\telpusztítani\tsonnet\tm\td\t\n')
        self.assertEqual(HS.szamol_sece_homonim_g1311_h2254()[0], 1)

    # --- minta_db: szóhatár (fcdad130a; régen szoveg.count)
    def test_minta_db_szohatar(self):
        # A régi nem szóhatáros számlálás 2-t adott ('We' a 'Weiss'-ben is).
        self.assertEqual(HS.minta_db('Weiss és We', 'We'), 1)
        self.assertEqual(HS.minta_db('Weiss és We', 'We'), 1)
        self.assertEqual(HS.minta_db('Kt, Ktisis, aKt, (Kt)', 'Kt'), 2)
        self.assertEqual(HS.minta_db('We', 'We'), 1)
        self.assertEqual(HS.minta_db('Weiss', 'We'), 0)

    def test_minta_db_nem_ascii_jel_szo_szerint(self):
        # A speciális jelalak nem szóhatáros: betű mellett is számít.
        self.assertEqual(HS.minta_db('xᵐ5 ᵐ5y ᵐ5', 'ᵐ5'), 3)

    # --- pontcim_marker
    def test_pontcim_marker_darabszam(self):
        fej_forras = 'strong\tsorszam\tjelolo\tjel'
        _ir(os.path.join(HS.ADAT, 'bdb_szakaszok.tsv'), '\n'.join([
            fej_forras,
            'H1\t1\tpoint\ta',      # hibás: forrásban jel, magyarban nincs
            'H1\t2\tsection\tI',    # hibás
            'H1\t3\tremarks\tb',    # hibás
            'H1\t4\tpoint\tc',      # magyarban van jel: nem hiba
            'H1\t5\tcim\td',        # nem pont/szakasz/megjegyzés jelölő
            'H1\t6\tpoint\t',       # forrásban nincs jel
        ]) + '\n')
        sorok = [
            'H1\t1\tB\t\t\tp1\t\tx\t\t\t\tszöveg\thash\tscope',
            'H1\t2\tB\t\t\tp2\t\tx\t\t\t\tszöveg\thash\tscope',
            'H1\t3\tB\t\t\tp3\t\tx\t\t\t\tszöveg\thash\tscope',
            'H1\t4\tB\t\t\tp4\tc\tx\t\t\t\tszöveg\thash\tscope',
            'H1\t5\tB\t\t\tp5\t\tx\t\t\t\tszöveg\thash\tscope',
            'H1\t6\tB\t\t\tp6\t\tx\t\t\t\tszöveg\thash\tscope',
            'H1\t7\tB\t\t\tp7\t\tx\t\t\t\tszöveg\thash\tscope',  # nincs forrássor
        ]
        self._ir_bdb(sorok)
        tabla_db, lap_db, peldak = HS.szamol_pontcim_marker()
        self.assertEqual(tabla_db, 3)
        self.assertEqual(lap_db, 0)
        self.assertEqual(len(peldak), 3)

    # --- Segédfüggvények
    def test_prov_sor(self):
        s = HS.prov_sor('adat+lex', 'eszkozok/hibaok_szamlalo.py', ts='2026-12-10T00:00:00Z')
        self.assertEqual(s, 'scope=adat+lex | forras=eszkozok/hibaok_szamlalo.py | ts=2026-12-10T00:00:00Z')

    def test_sor_4col(self):
        s = HS.sor_4col('a', 3, 1, ['p1', 'p2'])
        self.assertEqual(s.split('\t'), ['a', '3', '1', 'p1; p2'])

    def test_iras_ts(self):
        ts = HS.iras_ts()
        self.assertRegex(ts, r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$')


if __name__ == '__main__':
    unittest.main(verbosity=1)
