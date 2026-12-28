#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_hibaok_szamlalo.py -- F241-D20: a `hibaok_szamlalo.py` egységtesztje.

Szintetikus TSV- és lap-mappákon ellenőrzi az okok számlálóit:
- (a) szotari_jel (K48): a fel nem oldott, szóhatáros jel a nem elavult BDB/Thayer `forditas_hu` sorokban, a B78
  után; a lapokon a nyers, szóhatáros előfordulás.
- (b) pontcim (DT-F241tmf (c)): a jelöltek a pontcím-ítélettábla szerint; besorolatlan jelöltnél „jelölt, nem
  hibaszám”.
- (c) sece_homonim (DT-F241tmf (b)): jelölt − B81 − nem_hiba; a nem_eldontheto nyitott.
- (d) a B81 két oka; a folt_szamlalo.py SECE-HEBER-BETUCSERE része (B82-tábla nyers kulccsal, S1/VALTOZAT,
  ítélettábla, DT-F241tma).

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
import unittest.mock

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
        # K48: a BDB Kt/Qr-ját a lapgen-csere feloldja; a Thayer Jastr/We-jét semmi (a jelmagyarázat csak BDB):
        # 2 a táblában (a régi, nyers definíció 4-et adott); a TBESG-sor nem számít
        self.assertEqual(tabla_db, 2)
        self.assertEqual(lap_db, 0)
        self.assertEqual(len(peldak), 2)  # a Thayer-sor két jele

    def _ir_jelek(self, jelek):
        ut = os.path.join(self.root, 'bdb_jelek.tsv')
        _ir(ut, '# x\njel\tfeloldas\tcsoport\tproveniencia\tolvasoi\n'
            + ''.join('%s\tf\tszerző\tmanual\t\n' % j for j in jelek))
        regi = HS.BDB_JELEK_UT
        HS.BDB_JELEK_UT = ut
        self.addCleanup(setattr, HS, 'BDB_JELEK_UT', regi)

    def test_a_k48_jelmagyarazat_hianya_hiba(self):
        # A jelmagyarázatban nem álló BDB-sigla hiba; a felvett nem (Dy: a K48 mintájának „c” ítélete).
        self._ir_forditasok(['BDB\tH0001\tH0001\tsz1\tforditas_hu\th\tolv. Dy Che We szerint\tsonnet\t\t\t\t'])
        self._ir_jelek(['We', 'Che'])
        self.assertEqual(HS.szamol_szotari_jel()[0], 1)
        self._ir_jelek(['We', 'Che', 'Dy'])
        self.assertEqual(HS.szamol_szotari_jel()[0], 0)

    def test_a_k48_b78_javitas_kivon(self):
        # A B78 javítósora a lapgen módján javít: utána a jel nem számít (a B78 nélkül 1).
        self._ir_jelek([])
        self._ir_forditasok(['Thayer\tG647\tG647\tsz4\tforditas_hu\th\tLightfoot, We egy másolata.\tsonnet\t\t\t\t'])
        self.assertEqual(HS.szamol_szotari_jel()[0], 1)
        _ir(os.path.join(HS.ADAT, 'szotar_hu_javitas.tsv'),
            'szotar\tstrong\tkulcs\thibas_alak\tjavitott_alak\n'
            'Thayer\tG0647\tsz4\tWe egy másolata\tközöljük egy másolatát\n')
        self.assertEqual(HS.szamol_szotari_jel()[0], 0)

    def test_a_k48_reszsztring_es_elavult_nem_szamit(self):
        # A régi `forras.count` itt 3-at adott: Weiss, Dyck (részsztring) és az elavult sor Dy-ja.
        self._ir_jelek([])
        self._ir_forditasok([
            'BDB\tH0001\tH0001\tsz1\tforditas_hu\th\tWeiss és Van Dyck szerint\tsonnet\t\t\t\t',
            'BDB\tH0001\tH0001\tsz2\tforditas_hu\th\tolv. Dy szerint\telavult\t\t\t\t',
        ])
        self.assertEqual(HS.szamol_szotari_jel()[0], 0)

    def test_a_talalat_a_lapon(self):
        self._ir_forditasok(['BDB\tH0001\tH0001\t1\tforditas_hu\thash1\ttiszta szöveg\tkezi\t\t\t\t'])
        self._ir_lapok('# Lap\nKt előfordul és Jastr is.')
        tabla_db, lap_db, peldak = HS.szamol_szotari_jel()
        self.assertEqual(tabla_db, 0)
        self.assertEqual(lap_db, 2)  # Kt + Jastr
        self.assertGreater(len(peldak), 0)
        self.assertTrue(any('Kt' in p for p in peldak))

    def test_a_lapon_az_abbr_jelolt_jel_nem_hiba_csak_a_nyers(self):
        # F241-KI16 (D7): a lapgen a jelmagyarázat jeleit <abbr>-ral jelöli; a lap-oldal a jelmagyarázatban álló, de
        # <abbr> nélküli (nyers) előfordulást számolja.
        self._ir_forditasok(['BDB\tH0001\tH0001\t1\tforditas_hu\thash1\ttiszta szöveg\tkezi\t\t\t\t'])
        self._ir_lapok('# Lap\n<abbr class="rovidites" title="Wellhausen">We</abbr> és <abbr class="rovidites" '
                       'title="x">Jastr</abbr>, de nyersen: We, Kt.')
        tabla_db, lap_db, peldak = HS.szamol_szotari_jel()
        self.assertEqual((tabla_db, lap_db), (0, 2))   # a nyers We és Kt; a két jelölt nem
        self.assertTrue(all('<abbr' not in p for p in peldak), peldak)

    def test_a_lapon_a_csupa_jelolt_lap_nulla(self):
        self._ir_forditasok(['BDB\tH0001\tH0001\t1\tforditas_hu\thash1\ttiszta szöveg\tkezi\t\t\t\t'])
        self._ir_lapok('<abbr class="rovidites" title="a jel \'We\' jelentése">We</abbr> '
                       '<abbr class="rovidites" title="x">Dy</abbr>')
        self.assertEqual(HS.szamol_szotari_jel()[1], 0)

    def test_a_lapon_a_jelmagyarazatban_nem_allo_jel_nem_a_lap_oldali_hiba(self):
        # a jelmagyarázatban nem álló jel hiányát a tábla-oldal és a névszerinti jelentés mutatja, nem a lapmutató
        self._ir_jelek(['We'])
        self._ir_forditasok(['BDB\tH0001\tH0001\t1\tforditas_hu\thash1\ttiszta szöveg\tkezi\t\t\t\t'])
        self._ir_lapok('# Lap\nnyersen: We, Jastr, Kt.')
        self.assertEqual(HS.szamol_szotari_jel()[1], 1)   # csak a We (a jelmagyarázatban álló); Jastr, Kt nem

    def test_a_jelmagyarazatban_nem_allo_jelet_a_szamlalo_nem_meri_es_ezt_kimondja(self):
        # E5: a SIGLA_MINTAK minden jele a jelmagyarázatban áll, a hiányzókat (Dl, Zim …) senki nem méri: az állítás
        # a számláló megjegyzésében és a hibaokok.tsv leírásában kimondott.
        self.assertTrue(set(HS.SIGLA_MINTAK) <= HS.bdb_jelmagyarazat())
        forras = inspect.getsource(HS.szamol_szotari_jel)
        self.assertIn('a számláló nem méri', forras)
        self.assertNotIn('hiányát a tábla-oldal mutatja', forras)
        with open(os.path.join(HS.GYOKER if False else os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                               'adat', 'hibaokok.tsv'), encoding='utf-8') as f:
            sor = next(s for s in f.read().split('\n') if s.startswith('szotari_jel\t'))
        self.assertIn('a számláló nem méri', sor.split('\t')[1])

    def test_a_nincs_talalat(self):
        self._ir_forditasok(['BDB\tH0001\tH0001\t1\tforditas_hu\thash1\ttiszta szöveg, jelek nélkül\tkezi\t\t\t\t'])
        self._ir_lapok('nincs itt semmi')
        tabla_db, lap_db, peldak = HS.szamol_szotari_jel()
        self.assertEqual(tabla_db, 0)
        self.assertEqual(lap_db, 0)

    # --- (b) pontcim, (c) sece_homonim: a DT-F241tmf óta mérnek (a régi NotImplementedError-tesztek helyett l. lent:
    # test_pontcim_*, test_sece_homonim_*).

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
        # A B81 a 8de119aa6 óta 5 referenciasor + 30 független ellenőrzésen átment sor (DT-F241tmd/tm9): a
        # referencián kívüli sorok száma a mai TSV-ből számolt, és mindegyiknek van egyértelmű várt glosszája.
        b81 = HS.b81_sorok()
        self.assertEqual(len(set((g, h) for g, h, _ in b81)), len(b81))  # egy pár, egy sor
        self.assertTrue(all(r in b81 for r in HS.SECE_ALSOR_REFERENCIA))
        self.assertEqual(peldak[0], 'B81 referencián kívüli sor: %d' % (len(b81) - len(HS.SECE_ALSOR_REFERENCIA)))
        self.assertEqual([x for x in b81 if not HS.vart_glossza(x[1], x[2])], [])

    def _alsor_elonezet(self, antrop_g5590=True):
        """Szintetikus négylapos előnézet a referencia öt párjával (a várt glosszával); az ANTROP-lapon a G5590|H2416
        sor elhagyható (a generátor kivette, vagy a lap másképp jeleníti meg)."""
        v = {(h, e): HS.vart_glossza(h, e) for _, h, e in HS.SECE_ALSOR_REFERENCIA}
        hamart = '\n'.join([
            '**G1311 — διαφθείρω**', '| x | y | H2254 | %s |' % v[('H2254', 'H2254B')],
            '| x | y | H2717 | %s |' % v[('H2717', 'H2717A')],
            '**G5351 — φθείρω**', '| x | y | H2254 | %s |' % v[('H2254', 'H2254B')],
            '**G5356 — φθορά**', '| x | y | H2256 | %s |' % v[('H2256', 'H2256D')], ''])
        antrop = ('**G5590 — ψυχή**\n| x | y | H2416 | %s |\n' % v[('H2416', 'H2416E')]) if antrop_g5590 else 'semmi\n'
        kimenet = os.path.join(self.root, 'elonezet')
        for azon, t in (('HAMART-001', hamart), ('ISTENTISZT-001', 'semmi\n'), ('TEREMT-001', 'semmi\n'),
                        ('ANTROP-001', antrop)):
            _ir(os.path.join(kimenet, 'lexikon', azon + '_TUDOMANYOS.md'), t)
        HS.LAP_KIMENET = kimenet

    def test_s_alsor_lap_kimenet_negy_lapon_fut(self):
        # őr: a nem-referencia B81-párok (a K54-ben a G0172–H0441) hiánya nem RuntimeError (3bf19478a)
        self._valos_adat()
        self._alsor_elonezet()
        tabla_db, lap_db, _ = HS.szamol_sece_homonim_alsor()
        self.assertEqual((tabla_db, lap_db), (0, 0))

    def test_s_alsor_lap_kimenet_hianyzo_referenciaparral_sem_omlik_ossze(self):
        # F241-KU6-KIS-s: a referencia egy párja (G5590|H2416) a négy előnézet egyikén sem áll → ma RuntimeError
        # („A négy előnézet egyikében sem található G5590–H2416 sor”); a várt: a mérés lefut, a pár név szerint
        # „nem mérhető”-ként a példák közt áll, a lapszám a mért párokra szól
        self._valos_adat()
        self._alsor_elonezet(antrop_g5590=False)
        tabla_db, lap_db, peldak = HS.szamol_sece_homonim_alsor()
        # a lap_db elvárása (nem 0, hanem None: nem mérhető) a test_s_alsor_hianyzo_referenciapar_nem_hibatlan_nulla-ban
        self.assertEqual(tabla_db, 0)
        self.assertTrue(any('G5590' in p and 'H2416' in p for p in peldak), peldak)

    def test_s_alsor_hianyzo_referenciapar_nem_hibatlan_nulla(self):
        # F241-KU6-KIS-s, az Opus-ellenőr lelete a #1340-en: ha a referencia egy párja egyik előnézeten sem áll, a
        # lapmérés nem teljes; a lap_db nem lehet 0 (hibátlannak olvasható), hanem None („nem mérhető”), a pár neve
        # pedig „nem mérhető” jelöléssel a példák közt áll
        self._valos_adat()
        self._alsor_elonezet(antrop_g5590=False)
        tabla_db, lap_db, peldak = HS.szamol_sece_homonim_alsor()
        self.assertEqual(tabla_db, 0)
        self.assertIsNone(lap_db)
        self.assertTrue(any('G5590|H2416' in p and 'nem mérhető' in p for p in peldak), peldak)

    def test_s_alsor_valodi_elteres_a_hianyzo_par_jelolese_elott(self):
        # F241-KU6-KIS-s: két hiányzó referenciapár mellett egy valódi lapeltérés (G1311|H2717 rossz glosszával) a
        # kimeneti 3 példa közé jut (sor_4col: peldak[:3]); a valódi eltérés a „nem mérhető” jelölés előtt áll
        self._valos_adat()
        self._alsor_elonezet(antrop_g5590=False)
        hamart = os.path.join(HS.LAP_KIMENET, 'lexikon', 'HAMART-001_TUDOMANYOS.md')
        with open(hamart, encoding='utf-8') as f:
            t = f.read()
        v = HS.vart_glossza('H2717', 'H2717A')
        t = t.replace('| x | y | H2717 | %s |' % v, '| x | y | H2717 | ROSSZ-GLOSSZA |')
        t = t.replace('**G5356 — φθορά**', '**G9999 — semmi**')  # a G5356|H2256 pár is eltűnik
        _ir(hamart, t)
        tabla_db, lap_db, peldak = HS.szamol_sece_homonim_alsor()
        kimenet = HS.sor_4col('x', tabla_db, lap_db, peldak).split('\t')[3]
        self.assertIn('G1311|H2717', kimenet)
        # az újraellenőrzés lelete (2026-12-21): a None csak akkor áll, ha a hiányos mérés valódi eltérést NEM talált; a
        # talált eltérések száma (itt 1) nem veszhet el (alsó korlát; a nem teljességet a „nem mérhető” példa jelöli)
        self.assertEqual(lap_db, 1)
        self.assertIn('ROSSZ-GLOSSZA', kimenet)
        elteres = next(i for i, p in enumerate(peldak) if 'ROSSZ-GLOSSZA' in p)
        hianyzo = [i for i, p in enumerate(peldak) if 'nem mérhető' in p]
        self.assertTrue(hianyzo, peldak)
        self.assertLess(elteres, min(hianyzo), peldak)

    def test_uj_meresi_scope_reszleges_lapkeszletnel_csak_a_mert_lapok(self):
        # F241-KU6-KIS-ÚJ, az Opus-ellenőr lelete a #1340-en: két lap van meg a négyből → a provenienciasor
        # lapelőnézet-része csak a két mért lapot nevezi meg; a hiányzó lap legfeljebb „hiányzik: …” alakban állhat
        import contextlib
        import io
        kimenet = os.path.join(self.root, 'elonezet')
        for azon in ('HAMART-001', 'TEREMT-001'):
            _ir(os.path.join(kimenet, 'lexikon', azon + '_TUDOMANYOS.md'), 'semmi\n')
        HS.LAP_KIMENET = kimenet
        with contextlib.redirect_stderr(io.StringIO()):
            scope = HS.meresi_scope('BARMELY-OK')
        mert = scope.split('hiányzik')[0]
        self.assertIn('HAMART-001', mert)
        self.assertIn('TEREMT-001', mert)
        self.assertNotIn('ISTENTISZT-001', mert)
        self.assertNotIn('ANTROP-001', mert)

    def test_uj_lap_utak_hianyzo_lap_kimarad_figyelmeztetessel(self):
        # F241-KU6-KIS-ÚJ: két lap van meg a négyből → nincs kivétel, a két meglévő útja jön vissza, és a stderr
        # figyelmeztetés a két hiányzót név szerint megnevezi
        import contextlib
        import io
        kimenet = os.path.join(self.root, 'elonezet')
        for azon in ('HAMART-001', 'TEREMT-001'):
            _ir(os.path.join(kimenet, 'lexikon', azon + '_TUDOMANYOS.md'), 'semmi\n')
        HS.LAP_KIMENET = kimenet
        hiba = io.StringIO()
        with contextlib.redirect_stderr(hiba):
            utak = HS.lap_utak()
        self.assertEqual(sorted(os.path.basename(u) for u in utak),
                         ['HAMART-001_TUDOMANYOS.md', 'TEREMT-001_TUDOMANYOS.md'])
        self.assertIn('ISTENTISZT-001', hiba.getvalue())
        self.assertIn('ANTROP-001', hiba.getvalue())
        self.assertNotIn('HAMART-001', hiba.getvalue())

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

    # --- pontcim (DT-F241tmf (c)): ítélettábla szerint; besorolatlan jelöltnél „jelölt, nem hibaszám”
    def _pontcim(self, jeloltek, itelet_sorok, glosszalt=()):
        """`jeloltek`: az üres glosszájú sorok; `glosszalt`: a jelölhető, ma glosszát kapó sorok (strong, sorszam,
        bdb_id, utvonal) — a kétirányú mérés (DT-F241pa) ezekből számolja a megoldottat és a fordítottat."""
        regi = HS.pontcim_jeloltek, HS.pontcim_jelolheto
        HS.pontcim_jeloltek = lambda: jeloltek
        HS.pontcim_jelolheto = lambda: [j[:4] for j in jeloltek] + list(glosszalt)
        self.addCleanup(setattr, HS, 'pontcim_jeloltek', regi[0])
        self.addCleanup(setattr, HS, 'pontcim_jelolheto', regi[1])
        _ir(os.path.join(HS.ADAT, 'pontcim_itelet.tsv'),
            '# x\nstrong\tsorszam\tbdb_id\tutvonal\tpontcim_alak\titelet\tindoklas\tproveniencia\n'
            + ''.join('%s\t%s\t%s\t%s\tcím\t%s\tteszt\tmanual\n' % s for s in itelet_sorok))
        return HS.szamol_pontcim()

    def test_pontcim_iteletek(self):
        j = [('H0001', '1', 'BDB1', 'Qal/-/-', 'Qal'), ('H0001', '2', 'BDB1', '-/2/-', '2'),
             ('H0002', '3', 'BDB2', '-/1/-', '1'), ('H0003', '4', 'BDB3', '-/1/-', '1')]
        tabla, lap, peldak = self._pontcim(j, [('H0001', '1', 'BDB1', 'Qal/-/-', 'hiba'),
                                               ('H0001', '2', 'BDB1', '-/2/-', 'alak_szerkezeti'),
                                               ('H0002', '3', 'BDB2', '-/1/-', 'kontextusfuggo'),
                                               ('H0003', '4', 'BDB3', '-/1/-', 'nem_eldontheto')])
        self.assertEqual(tabla, 1)
        self.assertEqual(len(HS.NYITOTT[HS.OK_PONTCIM]), 2)
        self.assertNotIn('jelölt, nem hibaszám', peldak[0])

    def test_pontcim_ketiranyu(self):
        # DT-F241pa: a glosszát kapó `hiba` sor megoldott; a glosszát kapó nem-hiba sor fordított hiba; a már nem
        # jelölhető sor elavult
        j = [('H0001', '1', 'BDB1', 'Qal/-/-', 'Qal')]
        tabla, _lap, peldak = self._pontcim(j, [('H0001', '1', 'BDB1', 'Qal/-/-', 'hiba'),
                                               ('H0002', '1', 'BDB2', 'Qal/-/-', 'hiba'),
                                               ('H0003', '1', 'BDB3', '-/1/-', 'alak_szerkezeti')],
                                            glosszalt=[('H0002', '1', 'BDB2', 'Qal/-/-'), ('H0003', '1', 'BDB3', '-/1/-')])
        self.assertEqual(tabla, 2)
        self.assertIn('fordított 1', peldak[0])
        self.assertIn('megoldott=1', peldak[0])
        # a már nem jelölhető ítéletsor elavult: a szám jelölt marad
        tabla, _lap, peldak = self._pontcim(j, [('H0001', '1', 'BDB1', 'Qal/-/-', 'hiba'),
                                               ('H0004', '1', 'BDB4', '-/1/-', 'kontextusfuggo')])
        self.assertIn('elavult_itelet=1', peldak[0])

    def test_pontcim_besorolatlan_jelolt_nem_hibaszam(self):
        j = [('H0001', '1', 'BDB1', 'Qal/-/-', 'Qal'), ('H0001', '2', 'BDB1', '-/2/-', '2')]
        tabla, _lap, peldak = self._pontcim(j, [('H0001', '1', 'BDB1', 'Qal/-/-', 'hiba')])
        self.assertEqual(tabla, 2)
        self.assertTrue(peldak[0].startswith('jelölt, nem hibaszám'))

    def test_pontcim_elavult_tanu(self):
        # A tanú (utvonal) eltér: elavult ítéletsor, a szám jelölt marad.
        j = [('H0001', '1', 'BDB1', 'Qal/-/-', 'Qal')]
        tabla, _lap, peldak = self._pontcim(j, [('H0001', '1', 'BDB1', 'Niph`al/-/-', 'hiba')])
        self.assertEqual(tabla, 1)
        self.assertIn('elavult_itelet=1', peldak[0])

    # --- sece_homonim (DT-F241tmf (b)): jelölt − B81 − nem_hiba; nem_eldontheto nyitott
    def _homonim_adat(self, itelet_sorok=(), b81=()):
        _ir(os.path.join(HS.ADAT, 'lxx_strong_javitas.tsv'),
            'alak_norm\thibas_strong\thelyes_strong\tok\tindok\tproveniencia\n')
        _ir(os.path.join(HS.ADAT, 'glosszak_heber_hu.tsv'),
            'strong\tentry_id\tkapcsolat\tfo\tglossza_en\tforras_hash\tglossza_hu\tallapot\tmodell\tdatum\tmegjegyzes\n'
            'H2896\tH2896A\t\tigen\tpleasant\th\tkellemes\ts\tm\td\t\n'
            'H2896\tH2896B\t\t\tgood\th\tjó\ts\tm\td\t\n'
            'H7218\tH7218A\t\tigen\thead\th\tfej\ts\tm\td\t\n'
            'H7218\tH7218I\t\t\thead: top\th\tcsúcs\ts\tm\td\t\n')
        lemma_tob, lemma_ros = 'טוב', 'ראש'
        _ir(os.path.join(HS.KONK, 'Macula_heber_Proba.tsv'),
            'lemma\tstrong\tgloss\tgorog_lxx\tgorog_strong\n'
            + '%s\tH2896\t[is].good\tx\tG0018\n' % lemma_tob * 3
            + '%s\tH7218\ttop\tx\tG2776\n' % lemma_ros * 3)
        _ir(os.path.join(HS.KONK, 'SECE_G_teljes.tsv'),
            'Strong_padded\tStrong_eredeti\tTeljes_szocikk\n'
            'G0018\tG18\tx Hebrew: %s Derivation: y\nG2776\tG2776\tx Hebrew: %s Derivation: y\n' % (lemma_tob, lemma_ros))
        # A szűkítés (sece_homonim_szukites_oka) TBESH-sorai; a Macula-próba `morf` nélküli, ezért itt nem szűkít.
        _ir(os.path.join(HS.KONK, 'TBESH.txt'),
            'TBESH fejléc\n'
            'H2896a\tH2896A =\tH2896A\t%s\ttov\tH:A\tpleasant\tx\n'
            'H2896b\tH2896B =\tH2896B\t%s\ttov\tH:N-M\tgood\tx\n' % (lemma_tob, lemma_tob))
        _ir(os.path.join(HS.ADAT, 'sece_homonim_alsor.tsv'),
            'gorog_strong\theber_strong\tb15_entry_id\tforras\tindok\n' + ''.join('%s\t%s\t%s\tf\ti\n' % b for b in b81))
        _ir(os.path.join(HS.ADAT, 'sece_homonim_itelet.tsv'),
            '# x\ngorog_strong\theber_strong\tb15_entry_id\titelet\tindoklas\tproveniencia\n'
            + ''.join('%s\t%s\t%s\t%s\tteszt\tmanual\n' % s for s in itelet_sorok))

    def test_sece_homonim_jelolt_es_fo_lexema_alpontja(self):
        # G0018–H2896: a tokenek a „good” (H2896B) alsorra illenek, a fő „pleasant”-re nem: jelölt.
        # G2776–H7218: a „head: top” a fő lexéma alpontja, nem homonim: nem jelölt.
        self._homonim_adat()
        jeloltek = HS.sece_homonim_jeloltek()
        self.assertEqual([(j[0], j[1], j[2]) for j in jeloltek], [('G0018', 'H2896', 'H2896B')])
        self.assertEqual(HS.szamol_sece_homonim()[0], 1)

    def _homonim_morf(self, morf):
        """A próba-Macula G0018–H2896 tokenjei `morf` szófajkóddal (a többi adat a `_homonim_adat`-é)."""
        self._homonim_adat()
        _ir(os.path.join(HS.KONK, 'Macula_heber_Proba.tsv'),
            'lemma\tstrong\tmorf\tgloss\tgorog_lxx\tgorog_strong\n'
            + 'טוב\tH2896\t%s\t[is].good\tx\tG0018\n' % morf * 3
            + 'ראש\tH7218\tNcmsa\ttop\tx\tG2776\n' * 3)

    def test_sece_homonim_szukites_a_jeloltutvonalon(self):
        # mas[0] + ≥75%: a melléknévi tokenek (Aamsa) a fő H2896A (H:A) lexémáját adják, a jelölt H2896B (H:N-M)
        # lexémájára 0 token: a jelölt kiesik (lexema), a hiba 0
        self._homonim_morf('Aamsa')
        self.assertEqual(HS.sece_homonim_jeloltek(), [])
        self.assertEqual(HS.SECE_HOMONIM_SZUKITETT, [('G0018', 'H2896', 'H2896B', 'lexema')])
        self.assertEqual(HS.szamol_sece_homonim()[0], 0)
        # főnévi tokenek (Ncmsa): a jelölt lexémájára mutatnak, a jelölt marad
        self._homonim_morf('Ncmsa')
        self.assertEqual([j[:3] for j in HS.sece_homonim_jeloltek()], [('G0018', 'H2896', 'H2896B')])
        self.assertEqual(HS.SECE_HOMONIM_SZUKITETT, [])

    def test_tbesh_alsorok_szofaj_es_nev(self):
        _ir(os.path.join(HS.KONK, 'TBESH.txt'),
            'TBESH fejléc\n'
            'H3651c\tH3651C =\tH3651C\tכֵּן\tken\tH:Adv\tso\tx\n'
            'H5921a\tH5921A =\tH5921A\tעַל\tal\tH:Prep\tupon\tx\n'
            'H6635b\tH6635B = a Name of\tH3068G\tצָבָא\ttsa.va\tN:N-M-T\tHosts\tx\n'
            'H7704h\tH7704H = a Part of\tH3526G\tשָׂדֶה\tsa.deh\tH:N-M\tField (of the Launderer)\tx\n'
            'H2818a\tH2818A =\tH2818A\tחֲשַׁח\tcha.shach\tA:V\tto need\tx\n')
        tb = HS.tbesh_alsorok({'H3651', 'H5921', 'H6635', 'H7704', 'H2818'})
        self.assertEqual(tb['H3651C'][2:], ('D', False))     # határozószó: Macula D, nem melléknév (A)
        self.assertEqual(tb['H5921A'][2:], ('R', False))     # elöljáró: Macula R
        self.assertEqual(tb['H6635B'][2:], ('Np', True))     # név (N:N-M-T): a Macula Np-je, név
        self.assertEqual(tb['H7704H'][2:], ('N', True))      # névrész (a Part of): név
        self.assertEqual(tb['H2818A'][2:], ('V', False))     # arámi ige
        self.assertEqual(HS.tbesh_szofaj('H:Intj'), 'T')
        self.assertEqual(HS.tbesh_szofaj('Punct.'), '')

    def test_tbesh_szofaj_a_macula_kodjaira(self):
        # a Macula valódi kódjai: H4310/H4100 Ti, H0518 C, H0834 Tr, H3068 Np (a `macula_szofaj` első betűje, Np)
        eset = {'H:Intg': 'T', 'H:Cond': 'C', 'H:RelP': 'T', 'H:Prep+H:RelP': 'R', 'H:A / H:N-M': 'A',
                'H:N-M / H:A': 'N', 'N:N-M-T': 'Np', 'N:N--L / N:N--LG': 'Np', 'A:Adv': 'D', 'H:Conj': 'C', '': ''}
        self.assertEqual({m: HS.tbesh_szofaj(m) for m in eset}, eset)
        self.assertEqual([HS.macula_szofaj(m) for m in ('Ti', 'Tr', 'C', 'Np')],
                         [HS.tbesh_szofaj(t) for t in ('H:Intg', 'H:RelP', 'H:Cond', 'N:N-M-P')])

    def test_ismeretlen_szofaj_nem_szukit(self):
        # a '' kulcs nem lehet egyezés: ismeretlen szófajú jelölt vagy fő mellett nincs szűkítés
        tb = {'H9999A': ('', 'אב', 'A', False), 'H9999B': ('', 'אב', '', False), 'H9999C': ('', 'אב', '', False)}
        self.assertIsNone(HS.sece_homonim_szukites_oka({('אב', 'A'): 5}, tb, 'H9999B', 'H9999A'))
        self.assertIsNone(HS.sece_homonim_szukites_oka({('אב', ''): 5}, tb, 'H9999A', 'H9999C'))

    def test_macula_szofaj_kodok(self):
        self.assertEqual([HS.macula_szofaj(m) for m in ('Dd', 'R', 'Npm', 'Ncmsa', 'Vqp3ms', 'Aamsa', '')],
                         ['D', 'R', 'Np', 'N', 'V', 'A', ''])

    def test_sece_homonim_nem_hiba_kizar_nem_eldontheto_nyitott_b81_feloldva(self):
        self._homonim_adat(itelet_sorok=[('G0018', 'H2896', 'H2896B', 'nem_hiba')])
        self.assertEqual(HS.szamol_sece_homonim()[0], 0)
        self._homonim_adat(itelet_sorok=[('G0018', 'H2896', 'H2896B', 'nem_eldontheto')])
        self.assertEqual(HS.szamol_sece_homonim()[0], 0)
        self.assertEqual(len(HS.NYITOTT[HS.OK_SECE_HOMONIM]), 1)
        self._homonim_adat(b81=[('G0018', 'H2896', 'H2896B')])
        self.assertEqual(HS.szamol_sece_homonim()[0], 0)

    def test_glossza_tovek(self):
        self.assertEqual(HS.glossza_tovek('to plow/plot'), [('plow',), ('plot',)])
        self.assertTrue(HS.glossza_illik(HS.glossza_tovek('to profane'), ('profaning',)))
        self.assertTrue(HS.glossza_illik(HS.glossza_tovek('to dry'), ('it', 'will', 'become', 'dry')))
        self.assertFalse(HS.glossza_illik(HS.glossza_tovek('to destroy'), ('it', 'will', 'become', 'dry')))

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

    def test_hu_illeszt_szemelyjel_hibak(self):
        """F241 HU-ILLESZT-SZEMELYJEL: személyjellel kezdődő magyar szöveg; hiba, ha a forrás nem nyelvtani szóval nyit vagy a héber szó eltér."""
        fej = 'strong\tbdb_id\tsorszam\tszoveg'
        _ir(os.path.join(HS.ADAT, 'bdb_szakaszok.tsv'), '\n'.join([
            '# komment', '# komment 2', fej,
            'H0001\tBDB1\t1\tGen 3:16 egyszeru szoveg',                 # EN nem nyelvtani -> hiba
            'H0002\tBDB2\t1\tplural אָבוֹת fathers',                      # legit
            'H0003\tBDB3\t1\t3 masculine singular בָּרָא he created',    # a héber szó eltér -> hiba
        ]) + '\n')
        self._ir_bdb([
            'H0001\t1\tBDB1\t\t\t\t1\tilleszkedik\t\t0\t10\t1. egyes szám אָבַד elveszett\t\tscope=x',
            'H0002\t1\tBDB2\t\t\t\t1\tilleszkedik\t\t0\t10\t3. többes szám אָבוֹת apák\t\tscope=x',
            'H0003\t1\tBDB3\t\t\t\t1\tilleszkedik\t\t0\t10\t3. hímnemű egyes szám אָמַר mondta\t\tscope=x',
            'H0004\t1\tBDB4\t\t\t\t1\tilleszkedik\t\t0\t10\tegy sima szöveg\t\tscope=x',
        ])
        db, lap, peldak = HS.szamol_hu_illeszt_szemelyjel()
        self.assertEqual((db, lap), (2, None))
        self.assertEqual(sorted(p.split(':')[0] for p in peldak), ['H0001|1', 'H0003|1'])

    def test_heber_sorrend_magyar_atrendez(self):
        """F241 HEBER-SORREND-MAGYAR-ATRENDEZ (adaton): az angol futam szavait más sorrendben tartalmazó magyar futam
        találat; az azonos sorrendű (részfutamként is), az egyszavas és az eltérő szavú nem."""
        fej = 'strong\tsorszam\tbdb_id\talszocikk\tszakasz\tresz\tutvonal\tjelolo\tjel\tgyakorisag\tszoveg\tillesztes\tforras\tforras_hash'
        _ir(os.path.join(HS.ADAT, 'bdb_szakaszok.tsv'), '\n'.join([fej] + [
            'H%04d\t1\tB1\t\t\t\t\t\t\t\tx אב גד הו y\t\t\t' % n for n in (1, 2, 3, 4)]) + '\n')
        self._ir_bdb([
            'H0001\t1\tB1\t\t\t\t1\tilleszkedik\t\t0\t10\tigy: אב גד vege\t\tscope=x',
            'H0002\t1\tB2\t\t\t\t1\tilleszkedik\t\t0\t10\tigy: גד אב vege\t\tscope=x',
            'H0003\t1\tB3\t\t\t\t1\tilleszkedik\t\t0\t10\tigy: גד, majd אב vege\t\tscope=x',
            'H0004\t1\tB4\t\t\t\t1\tilleszkedik\t\t0\t10\tigy: גד זח vege\t\tscope=x',
        ])
        db, lap, peldak = HS.szamol_heber_sorrend_magyar_atrendez()
        self.assertEqual((db, lap), (1, None))
        self.assertEqual([p.split(':')[0] for p in peldak], ['H0002|1'])

    def _sorrend_merese(self, angol, magyar):
        """Egy Strong: `angol` szakaszszövegek × egy magyar szakasz; a találatok száma."""
        fej = 'strong\tsorszam\tbdb_id\talszocikk\tszakasz\tresz\tutvonal\tjelolo\tjel\tgyakorisag\tszoveg\tillesztes\tforras\tforras_hash'
        _ir(os.path.join(HS.ADAT, 'bdb_szakaszok.tsv'), '\n'.join([fej] + [
            'H0001\t%d\tB1\t\t\t\t\t\t\t\t%s\t\t\t' % (i, t) for i, t in enumerate(angol, 1)]) + '\n')
        self._ir_bdb(['H0001\t1\tB1\t\t\t\t1\tilleszkedik\t\t0\t10\t%s\t\tscope=x' % magyar])
        return HS.szamol_heber_sorrend_magyar_atrendez()[0]

    def test_heber_sorrend_hibas_es_beagyazott_futam(self):
        self.assertEqual(self._sorrend_merese(['x אב גד הו y'], 'igy: אב הו גד'), 1)        # hibás sorrend
        self.assertEqual(self._sorrend_merese(['x אב־גד הו y'], 'igy: גד הו'), 0)            # beágyazott, maqqéf = szóköz
        self.assertEqual(self._sorrend_merese(['אָב גָד'], 'גָד אָב'), 1)
        self.assertEqual(self._sorrend_merese(['אָב גָד'], 'גַד אָב'), 0)                      # más pontozás: más szó

    def test_heber_sorrend_a_szamlalo_vakfoltjai(self):
        """Rögzített korlátok; ezeket a `teszt_bdb_egyreteg.RegiMegjelenites` fedi a teljes adaton."""
        self.assertEqual(self._sorrend_merese(['x (הַ)אב גד'], 'גד (הַ)אב'), 0)              # annotáció: a zárójel vágja a futamot
        self.assertEqual(self._sorrend_merese(['אב גד', 'גד אב'], 'גד אב'), 0)                # a sorrend másik szakaszban áll

    def test_bdb_maqqef_alef(self):
        """F241-KI16-B0-10: a maqqéf helyén álló „א” a szakaszszövegben (ráillesztés nélkül): a két valódi helyet számolja,
        a javított és a valódi szavakat nem."""
        fej = 'strong\tsorszam\tbdb_id\talszocikk\tszakasz\tresz\tutvonal\tjelolo\tjel\tgyakorisag\tszoveg\tillesztes\tforras\tforras_hash'
        _ir(os.path.join(HS.ADAT, 'bdb_szakaszok.tsv'), '\n'.join([fej] + [
            'H9999\t1\tB1\t\t\t\t\t\t\t\tx עַלאשֵׁם y\t\t\t',
            'H9999\t2\tB2\t\t\t\t\t\t\t\tx בְּכָלאגּוֺיִם y\t\t\t',
            'H9999\t3\tB3\t\t\t\t\t\t\t\tx כִּיאוֺר כְּלָאוֺ אלאלת כָּלִאתִי עַל־שֵׁם y\t\t\t']) + '\n')
        db, lap, peldak = HS.szamol_bdb_maqqef_alef()
        self.assertEqual((db, lap), (2, None))
        self.assertIn('H9999 sz2', peldak[1])

    def test_bdb_irasjel_maradek(self):
        """F241-KI23.9: a vegyes „,;” / „, ;” / „;,” maradék számít (egy futam egy találat); a „[…]” jeles kihagyás,
        az azonos jel kettőzése és a rendes írásjelezés nem."""
        sor = lambda sz, t: '\t'.join(['H9999', sz] + [''] * 9 + [t, '', ''])
        self._ir_bdb([sor('1', 'a,; b'), sor('2', 'a, ; b ;, c'), sor('3', 'köves; , , talaj'),
                      sor('4', 'szír […], […]; a,, b; c, d;; e')])
        db, lap, peldak = HS.szamol_bdb_irasjel_maradek()
        self.assertEqual((db, lap), (4, None))
        self.assertTrue(peldak[0].startswith('H9999|1: '))


# --- folt_szamlalo.py SECE-HEBER-BETUCSERE (F241-D20 merok: B82-tábla, nyers kulcs, S1/VALTOZAT szűkítés) ---
import folt_szamlalo as FS  # noqa: E402

# Héber alakok kódpontokkal (CLAUDE.md „Shell”): ע/א + qamec, lamed, he.
H_ALA_HIBAS = 'עָלָה'      # forrásbeli hibás alak (ajin)
H_ALA_JO = 'אָלָה'         # a Macula lemmája (alef)
H_KALA = 'וָלָה'       # vav + qamec: a ב/ו pár a szűkítés (F241 számláló-szűkítés, `teszt_ki_sece_betucsere.py`) engedett
                         # párja; a régi כ/ב fixtúra az új szabállyal BETUPAR-kizárás volna
H_BALA_NEM_NFC = 'בָּלָה'  # bet + dages + qamec: NEM NFC
H_BALA_NFC = 'בָּלָה'


class SeceBetucsereTeszt(unittest.TestCase):
    """Szintetikus gyökér: Macula-token, SECE-sor, B82-tábla; a számláló a gyökér `adat/`, `konkordancia/` fájljait
    olvassa."""

    def setUp(self):
        self.gy = tempfile.mkdtemp(prefix='sece_bc_')
        _ir(os.path.join(self.gy, 'adat', 'lxx_strong_javitas.tsv'),
            'alak_norm\thibas_strong\thelyes_strong\tok\tindok\tproveniencia\n')

    def tearDown(self):
        shutil.rmtree(self.gy, ignore_errors=True)

    def _macula(self, tokenek):
        sorok = ['lemma\tstrong\tgorog_lxx\tgorog_strong'] + ['\t'.join(t) for t in tokenek]
        _ir(os.path.join(self.gy, 'konkordancia', 'Macula_heber_Proba.tsv'), '\n'.join(sorok) + '\n')

    def _sece(self, sorok):
        _ir(os.path.join(self.gy, 'konkordancia', 'SECE_G_teljes.tsv'),
            'Strong_padded\tStrong_eredeti\tTeljes_szocikk\n'
            + ''.join('%s\t%s\tx Hebrew: %s Derivation: y\n' % (g, g, ', '.join(h)) for g, h in sorok))

    def _tabla(self, sorok):
        _ir(os.path.join(self.gy, 'adat', 'sece_javitas.tsv'),
            '# megjegyzés\nstrong\tforras_alak\tjavitott_alak\tindoklas\tproveniencia\n'
            + ''.join('%s\t%s\t%s\tteszt\tmanual\n' % s for s in sorok))

    def test_tabla_nelkul_jelolt(self):
        self._macula([(H_ALA_JO, 'H0423', 'x', 'G2671')])
        self._sece([('G2671', [H_ALA_HIBAS])])
        self.assertEqual(len(FS.ok_sece_heber_betucsere(self.gy)), 1)

    def test_b82_tabla_javit(self):
        # A régi út a `szotari.py` `_SECE_JAVITAS`-át olvasta; a tábla nélkül itt 1 lenne.
        self._macula([(H_ALA_JO, 'H0423', 'x', 'G2671')])
        self._sece([('G2671', [H_ALA_HIBAS])])
        self._tabla([('G2671', H_ALA_HIBAS, H_ALA_JO)])
        self.assertEqual(FS.ok_sece_heber_betucsere(self.gy), [])

    def test_nfc_kulcs_nem_javit(self):
        # A forrás nem-NFC alakot hordoz, a tábla kulcsa NFC: a generátor nyersen hasonlít, így nem javít;
        # a számláló sem számolhatja javítottnak (a régi `nfc(elem)`-kulcs 0-t adott volna).
        self.assertNotEqual(H_BALA_NEM_NFC, H_BALA_NFC)
        self._macula([(H_KALA, 'H3615', 'x', 'G2664')])
        self._sece([('G2664', [H_BALA_NEM_NFC])])
        self._tabla([('G2664', H_BALA_NFC, H_KALA)])
        self.assertEqual(len(FS.ok_sece_heber_betucsere(self.gy)), 1)
        self._tabla([('G2664', H_BALA_NEM_NFC, H_KALA)])
        self.assertEqual(FS.ok_sece_heber_betucsere(self.gy), [])

    def test_ismetlodo_sece_elem_egyszer_szamit(self):
        # A generátor a SECE-lista ismétlődő elemét kiejti; a számláló sem számolhatja kétszer (a javítás nélkül 2).
        self._macula([(H_ALA_JO, 'H0423', 'x', 'G2671')])
        self._sece([('G2671', [H_ALA_HIBAS, H_ALA_HIBAS])])
        self.assertEqual(len(FS.ok_sece_heber_betucsere(self.gy)), 1)

    def test_s1_kizarva(self):
        # A Macula-alak maga is a SECE-lista eleme: külön tétel, nem betűcsere (a régi definíció 1-et adott).
        self._macula([(H_ALA_JO, 'H0423', 'x', 'G2671')])
        self._sece([('G2671', [H_ALA_HIBAS, H_ALA_JO])])
        jeloltek = FS.sece_betucsere_jeloltek(self.gy)
        self.assertEqual([ok for _j, ok in jeloltek], ['S1'])
        self.assertEqual(FS.ok_sece_heber_betucsere(self.gy), [])

    def _itelet(self, sorok):
        _ir(os.path.join(self.gy, 'adat', 'sece_betucsere_itelet.tsv'),
            '# megjegyzés\nstrong\tsece_alak\tmacula_alak\titelet\tindoklas\tproveniencia\n'
            + ''.join('%s\t%s\t%s\t%s\tteszt\tmanual\n' % s for s in sorok))

    def test_itelet_nem_hiba_kizar_nem_eldontheto_nyitott(self):
        # DT-F241tma: a nem_hiba kizár; a nem_eldontheto nem hiba, de nem is nulla: név szerint a nyitott sorban.
        self._macula([(H_ALA_JO, 'H0423', 'x', 'G2671'), (H_KALA, 'H3615', 'x', 'G2664')])
        self._sece([('G2671', [H_ALA_HIBAS]), ('G2664', [H_BALA_NFC])])
        self.assertEqual(len(FS.ok_sece_heber_betucsere(self.gy)), 2)
        self._itelet([('G2671', H_ALA_HIBAS, FS.massalhangzo(H_ALA_JO), 'nem_hiba'),
                      ('G2664', H_BALA_NFC, FS.massalhangzo(H_KALA), 'nem_eldontheto')])
        self.assertEqual(FS.ok_sece_heber_betucsere(self.gy), [])
        nyitott = FS.nyitott_sece_heber_betucsere(self.gy)
        self.assertEqual(len(nyitott), 1)
        self.assertTrue(nyitott[0].startswith('G2664: ' + H_BALA_NFC))

    def test_itelet_nyers_kulcs(self):
        # A nem-NFC forráselemre csak a nyers kulcsú ítélet illik; az NFC-kulcsú nem zár ki.
        self._macula([(H_KALA, 'H3615', 'x', 'G2664')])
        self._sece([('G2664', [H_BALA_NEM_NFC])])
        self._itelet([('G2664', H_BALA_NFC, FS.massalhangzo(H_KALA), 'nem_hiba')])
        self.assertEqual(len(FS.ok_sece_heber_betucsere(self.gy)), 1)

    def test_valtozat_teljes_maculan(self):
        lemma_strong = {'שימ': {'H7760'}, 'חטאת': {'H2403'},
                        'חטאה': {'H2401'}}
        # ו/י, a SECE-alak egyetlen Macula-lemma sem: változat.
        self.assertTrue(FS.sece_valtozat('שומ', 'שימ', lemma_strong))
        # ת/ה, de a SECE-alak másik Strong-számú Macula-lemma: nem igazolt, bent marad.
        self.assertFalse(FS.sece_valtozat('חטאה', 'חטאת', lemma_strong))
        # Más betűpár (א/ע): soha nem változat.
        self.assertFalse(FS.sece_valtozat('עלה', 'אלה', {}))


class GondolatjelNemJelentesTeszt(unittest.TestCase):
    """DT-F241tmk: a `gondolatjel_nem_jelentes` számláló oka és a valós adat nulla."""

    def test_oka(self):
        import hibaok_szamlalo as H
        hu = 'x [vö. a francia en — en honnête homme] y'
        self.assertEqual(H.gondolatjel_nem_jelentes_oka(hu, 'en honnête homme]'), 'zarojelben')
        self.assertEqual(H.gondolatjel_nem_jelentes_oka('— a Qal szenvedő alakja', 'a Qal szenvedő alakja'), 'nyelvtani_alak')
        self.assertIsNone(H.gondolatjel_nem_jelentes_oka('Qal — befal, elzár;', 'befal, elzár'))
        self.assertIsNone(H.gondolatjel_nem_jelentes_oka('Qal', None))
        # F241-D20: a szerkezeti osztályok (a generátor `jo()`-jától függetlenül)
        self.assertEqual(H.gondolatjel_nem_jelentes_oka('Hós 10:2 ő — gondolataik és tetteik szemlélője (Che)',
                                                        'gondolataik és tetteik szemlélője'), 'igehely_fordites')
        self.assertIsNone(H.gondolatjel_nem_jelentes_oka('Ézs 5:1 a szőlő szeretett barátom — szőlőskert gondozása;',
                                                         'szőlőskert gondozása'))
        self.assertEqual(H.gondolatjel_nem_jelentes_oka('x; — visszaható és nem átható:', 'visszaható és nem átható'),
                         'igenem_jellemzes')
        self.assertIsNone(H.gondolatjel_nem_jelentes_oka('x; — visszaható módon áll fel;', 'visszaható módon áll fel'))
        self.assertEqual(H.gondolatjel_nem_jelentes_oka('x; — de a szöveg valószínűleg romlott', 'de a szöveg valószínűleg romlott'),
                         'kotoszoval_nyilik')
        self.assertEqual(H.gondolatjel_nem_jelentes_oka('x; — az értelemről vö', 'az értelemről vö'), 'utalo_veg')
        # H7378/4: a héber betűk közti be nem zárt „(” nem zárójel
        self.assertIsNone(H.gondolatjel_nem_jelentes_oka('יָרֵב לוֺ(בּוֺׅ יָ֫רֶב Bír 6:31; participium רָב Ézs 19:20 +; — küzd:', 'küzd'))

    def test_valos_adat_nulla(self):
        import hibaok_szamlalo as H
        self.assertEqual(H.szamol_gondolatjel_nem_jelentes()[0], 0)


class SeceHomonimSzukitesTeszt(unittest.TestCase):
    """A sece_homonim bizonyított álpozitív osztályai (F241-D20, a K54-mérés után): tiszta függvény, kézi TBESH-adattal."""
    TB = {
        'H2896A': ('', 'טוֹב', 'A', False), 'H2896B': ('', 'טוֹב', 'N', False), 'H2896C': ('', 'טוֹבָה', 'N', False),
        'H7704B': ('', 'שָׂדֶה', 'N', False), 'H7704H': ('a Part of H3526G', 'שָׂדֶה', 'N', True),
        'H5945A': ('', 'עֶלְיוֹן', 'A', False), 'H5945B': ('in Hebrew of H3068G', 'עֶלְיוֹן', 'N', False),
        'H5945G': ('a Part of H1032H', 'עֶלְיוֹן', 'N', True),
    }

    def test_lexema_fo_melleknev_jelolt_fonev(self):
        # G0018|H2896: a tokenek melléknevek, a jelölt főnévi alsorára 0 token
        self.assertEqual(HS.sece_homonim_szukites_oka({('טוֹב', 'A'): 260, ('טוֹבָה', 'N'): 42}, self.TB, 'H2896B', 'H2896A'),
                         'lexema')

    def test_lexema_nem_szukit_ha_a_fo_kisebbseg(self):
        # G0019|H2896: a tokenek többsége טוֹבָה (H2896C): valódi hiba marad
        self.assertIsNone(HS.sece_homonim_szukites_oka({('טוֹבָה', 'N'): 9, ('טוֹב', 'A'): 1}, self.TB, 'H2896B', 'H2896A'))

    def test_nev_jelolt_koznevi_tokenekkel(self):
        # G1091|H7704: a jelölt helynév része, a fő köznév
        self.assertEqual(HS.sece_homonim_szukites_oka({('שָׂדֶה', 'N'): 2}, self.TB, 'H7704H', 'H7704B'), 'nev')

    def test_nev_nem_szukit_ha_a_fo_istencim(self):
        # G1883|H5945: a fő „Most High” (más szófaj), a tokenek melléknevek: valódi hiba marad (B81 → H5945A)
        self.assertIsNone(HS.sece_homonim_szukites_oka({('עֶלְיוֹן', 'A'): 3}, self.TB, 'H5945G', 'H5945B'))

    def test_ekezet_normalizalas(self):
        self.assertEqual(HS.heber_lemma('אַ֫יִל'), 'אַיִל')
        self.assertEqual(HS.macula_szofaj('Npm'), 'Np')
        self.assertEqual(HS.macula_szofaj('Aamsa'), 'A')


class Gk27HianyElfedesTeszt(unittest.TestCase):
    """GK27-HIANY-ELFEDES számláló: a mai repón 0; hamisított (hiányzó) útvonalnál > 0."""

    def test_mai_repon_nulla(self):
        tabla_db, lap_db, peldak = HS.szamol_gk27_hiany_elfedes()
        self.assertEqual((tabla_db, lap_db, peldak), (0, None, []))
        self.assertIn('jóváhagyási útvonalai a munkafán', HS.meresi_scope(HS.OK_GK27_HIANY_ELFEDES))

    def test_hamisitott_hiany_nullanal_tobb(self):
        sys.path.insert(0, ESZKOZOK)
        from lapgen.bemenet import jovahagyas
        with unittest.mock.patch.object(jovahagyas, 'hianyzo_utvonalak',
                                        lambda _b, m: [('B70', 'adat/nincs_%s.tsv' % m.kod)]):
            tabla_db, lap_db, peldak = HS.szamol_gk27_hiany_elfedes()
        self.assertGreater(tabla_db, 0)
        self.assertIsNone(lap_db)
        self.assertRegex(peldak[0], r'^\S+-\d+ B70 adat/nincs_')


class S9UszEgyelemuTeszt(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='hibaok_s9_')

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def test_s9_usz_egyelemu(self):
        """DT-F241usz: a hiányzó `.egy` / `.egy.elter` sablonsor (3 ág x 2) és a hívás nélküli ág számít; 6 -> 0."""
        ut_tsv = os.path.join(self.root, 'adat', 'lapgen_sablonok.tsv')
        ut_py = os.path.join(self.root, HS.S9_USZ_HATASTORTENET)
        _ir(ut_tsv, '# fejlec\nkulcs\tmondat\ns9.usz.bevezeto\tx\n')
        _ir(ut_py, "ny.s('s9.usz.bevezeto.szopar')\n")
        tabla_db, lap_db, peldak = HS.szamol_s9_usz_egyelemu(self.root)
        self.assertEqual((tabla_db, lap_db), (6, None))
        self.assertEqual(peldak[0], 's9.usz.bevezeto.szopar.egy')
        sorok = ['s9.usz.bevezeto.%s%s\tx' % (ag, suf) for ag in HS.S9_USZ_AGAK for suf in ('.egy', '.egy.elter')]
        _ir(ut_tsv, '# fejlec\nkulcs\tmondat\n' + '\n'.join(sorok) + '\n')
        # a sablonsorok megvannak, de a forrás egyik ágnál sem hívja őket: 3
        self.assertEqual(HS.szamol_s9_usz_egyelemu(self.root)[0], 3)
        _ir(ut_py, ''.join("ny.s('s9.usz.bevezeto.%s.egy' if e else 's9.usz.bevezeto.%s.egy.elter')\n" % (a, a)
                           for a in HS.S9_USZ_AGAK))
        self.assertEqual(HS.szamol_s9_usz_egyelemu(self.root)[0], 0)


if __name__ == '__main__':
    unittest.main(verbosity=1)
