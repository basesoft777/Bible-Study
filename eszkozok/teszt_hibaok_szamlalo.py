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
        self._regi = (HS.GYOKER, HS.ADAT, HS.KONK, HS.LEXIKON, HS.PROBA)
        HS.GYOKER = self.root
        HS.ADAT = os.path.join(self.root, 'adat')
        HS.KONK = os.path.join(self.root, 'konkordancia')
        HS.LEXIKON = os.path.join(self.root, 'lexikon')
        HS.PROBA = os.path.join(self.root, 'generalt_proba')

    def tearDown(self):
        HS.GYOKER, HS.ADAT, HS.KONK, HS.LEXIKON, HS.PROBA = self._regi
        shutil.rmtree(self.root, ignore_errors=True)

    def _ir_forditasok(self, sorok):
        tartalom = '# fejlec-komment\n%s\n%s\n' % (FEJ_FORDITASOK, '\n'.join(sorok))
        _ir(os.path.join(HS.ADAT, 'forditasok.tsv'), tartalom)

    def _ir_bdb(self, sorok):
        tartalom = '# fejlec-komment\n%s\n%s\n' % (FEJ_BDB_SZAKASZ, '\n'.join(sorok))
        _ir(os.path.join(HS.ADAT, 'bdb_szakasz_hu.tsv'), tartalom)

    def _ir_lap(self, nev, tartalom):
        _ir(os.path.join(HS.LEXIKON, nev), tartalom)

    # --- (a) szotari_jel
    def test_a_talalat_a_tablaban(self):
        self._ir_forditasok([
            'BDB\tH0001\tH0001\t1\tforditas_hu\thash1\taz első jel: Kt meg Qr\tkezi\t\t\t\t',
            'Thayer\tG0001\tG0001\t1\tforditas_hu\thash2\tJastr is We látszik\tkezi\t\t\t\t',
            'TBESG\tG0001\tG0001\t1\tforditas_hu\thash3\tnincs jel itt\tkezi\t\t\t\t',  # nem BDB/Thayer
        ])
        tabla_db, lap_db, peldak = HS.szamol_szotari_jel()
        # Kt (1) + Qr (1) + Jastr (1) + We (1) = 4 a táblában; a TBESG-sor nem számít
        self.assertEqual(tabla_db, 4)
        self.assertEqual(lap_db, 0)
        self.assertEqual(len(peldak), 2)  # két forrás-sorból jönnek a példák

    def test_a_talalat_a_lapon(self):
        self._ir_forditasok(['BDB\tH0001\tH0001\t1\tforditas_hu\thash1\ttiszta szöveg\tkezi\t\t\t\t'])
        self._ir_lap('MINTA.md', '# Lap\nKt előfordul és Jastr is.')
        tabla_db, lap_db, peldak = HS.szamol_szotari_jel()
        self.assertEqual(tabla_db, 0)
        self.assertEqual(lap_db, 2)  # Kt + Jastr
        self.assertGreater(len(peldak), 0)
        self.assertTrue(any('Kt' in p for p in peldak))

    def test_a_nincs_talalat(self):
        self._ir_forditasok(['BDB\tH0001\tH0001\t1\tforditas_hu\thash1\ttiszta szöveg, jelek nélkül\tkezi\t\t\t\t'])
        self._ir_lap('URES.md', 'nincs itt semmi')
        tabla_db, lap_db, peldak = HS.szamol_szotari_jel()
        self.assertEqual(tabla_db, 0)
        self.assertEqual(lap_db, 0)

    # --- (b) pontcim
    def test_b_talalat_a_tablaban(self):
        # Minden sornak 14 mezőt kell tartalmaznia (a fejléccel egyezően).
        # A pontcím-sorok: utvonal='cim' vagy '-/N/-', kategoria='jelolo_nelkul',
        # szoveg_hu üres. A 3 utolsó tab után jön a forditas_forras_hash, majd a
        # proveniencia, a valódi tábla formátumát követve.
        self._ir_bdb([
            'H0001\t1\tBDB17\t\t\tcim\t\tjelolo_nelkul\t\t\t\t\thash\tscope=H0001',
            'H0001\t2\tBDB17\t\t\t-/1/-\t1\tilleszkedik\t1\t100\t50\tvalami szöveg\thash\tscope=H0001',
            'H0001\t3\tBDB17\t\t\t-/4/-\t\tjelolo_nelkul\t\t\t\t\thash\tscope=H0001',
            'H0001\t4\tBDB17\t\t\t-/5/-\t5\tjelolo_nelkul\t5\t200\t30\trövid szöveg\thash\tscope=H0001',
        ])
        tabla_db, lap_db, peldak = HS.szamol_pontcim()
        self.assertEqual(tabla_db, 2)  # a két jelöletlen sor

    def test_b_nincs_talalat(self):
        self._ir_bdb([
            'H0001\t1\tBDB17\t\t\t-/1/-\t1\tilleszkedik\t1\t100\t50\tszöveg\thash\tscope=H0001',
        ])
        tabla_db, lap_db, _ = HS.szamol_pontcim()
        self.assertEqual(tabla_db, 0)

    # --- (c) sece_homonim
    def test_c_notimplemented(self):
        # A SECE homonim számláló mindig NotImplementedError-t dob, amíg a
        # szerkesztői döntés meg nem születik a homonim fogalmáról.
        self._ir_lap('BARMELY.md', 'H1200 szócikk')
        with self.assertRaises(NotImplementedError):
            HS.szamol_sece_homonim()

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
