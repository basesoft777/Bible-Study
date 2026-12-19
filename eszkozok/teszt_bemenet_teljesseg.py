#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_bemenet_teljesseg.py — a bemenet-teljesség kapu (`eszkozok/bemenet_teljesseg.py`) tesztje
ideiglenes könyvtárban.

Az ismerten jó és rossz esetek: hiányzó sor → HIBA; kivétellel → nincs HIBA; nem motívumonkénti
tábla → nem számít; nem küszöbös motívum → nem számít; a „*” minden-motívum érték; a pár-tábla
(id_a / id_b); az érvénytelen kivételsor (üres mező, döntésre nem mutató
`dontes_ref`, hibás fejléc) HIBA és nem takar; az elavult kivétel figyelmeztetés. Futtatás: python eszkozok/teszt_bemenet_teljesseg.py
"""
import contextlib
import io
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
import bemenet_teljesseg as BT  # noqa: E402

KUSZOB_FEJ = 'id\tfo_elofordulas\telerte_kuszobot\tproveniencia'
MOTIVUM_FEJ = 'id\tcim'
BEMENET_FEJ = 'id\tutvonal\tleiras\tkotelezo\tallapot'
VISSZHANG_FEJ = 'motivum\tstrong\tigehely\tforras'


def kuszob_sor(mid, elerte):
    return '\t'.join([mid, '6', elerte, 'x'])


class BemenetTeljessegTeszt(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='bemenet_teljesseg_')
        # Alap: két küszöbös (ALVIL, ANTROP) és egy nem küszöbös (HODIT) motívum.
        self.ir('adat/lap_kuszob.tsv', '# c\n%s\n%s\n%s\n%s\n' % (
            KUSZOB_FEJ,
            kuszob_sor('ALVIL-001', 'igen'),
            kuszob_sor('ANTROP-001', 'igen'),
            kuszob_sor('HODIT-001', 'nem')))
        self.ir('adat/motivumok.tsv', '# c\n%s\nALVIL-001\tAlvil\nANTROP-001\tAntrop\nHODIT-001\tHodit\n'
                % MOTIVUM_FEJ)
        # A bemeneti jegyzék: B38/B39 motívumoszlopos, B66 nem, B46 pár, B53 „*”.
        self.ir('adat/lapgen_bemenetek.tsv', '# c\n%s\n'
                'B38\tadat/visszhang_megfelelok.tsv\tvisszhang\tigen\taktiv\n'
                'B39\tadat/visszhang_tanuk.tsv\ttanuk\tigen\taktiv\n'
                'B66\tadat/lapgen_sablonok.tsv\tsablon\tigen\taktiv\n'
                'B46\tadat/motivum_kapcsolatok.tsv\tkapcsolatok\tigen\taktiv\n'
                'B53\tadat/funkcio_kapcsolok.tsv\tkapcsolok\tigen\taktiv\n'
                % BEMENET_FEJ)
        # B38: csak ALVIL-nak van sora, ANTROP-nak nincs (a HODIT nem küszöbös).
        self.ir('adat/visszhang_megfelelok.tsv', '# c\n%s\nALVIL-001\tH0127\t1Móz 1:1\ttargum\n'
                % VISSZHANG_FEJ)
        self.ir('adat/visszhang_tanuk.tsv', '# c\n%s\nALVIL-001\t1Móz 1:1\tgorog\tx\n'
                % VISSZHANG_FEJ)
        self.ir('adat/lapgen_sablonok.tsv', '# c\nkulcs\tmondat\ns9.bevezeto\tBevezető.\n')
        self.ir('adat/motivum_kapcsolatok.tsv', '# c\nid_a\tid_b\ttipus\n'
                'ALVIL-001\tHODIT-001\tpar\n')
        self.ir('adat/funkcio_kapcsolok.tsv', '# c\nkapcsolo\tid\tallapot\n'
                'SZOTARI_GERINC\t*\tkivetel\n')

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def ir(self, ut, szoveg):
        p = os.path.join(self.root, *ut.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def hibak(self):
        return set(tuple(h) for h in BT.ellenoriz(self.root)['hibak'])

    # --- esetek
    def test_hianyzo_sor_hiba(self):
        # ANTROP-001-nek nincs sora a B38-ban és a B39-ben sem.
        self.assertIn(('ANTROP-001', 'B38'), self.hibak())
        self.assertIn(('ANTROP-001', 'B39'), self.hibak())

    def test_meglevo_sor_nem_hiba(self):
        # ALVIL-001-nek van sora mindkettőben.
        self.assertNotIn(('ALVIL-001', 'B38'), self.hibak())
        self.assertNotIn(('ALVIL-001', 'B39'), self.hibak())

    def test_kivetellel_nincs_hiba(self):
        self.ir('adat/bemenet_teljesseg_kivetelek.tsv', '# c\n'
                'motivum\tbemenet\tindok\tdontes_ref\tproveniencia\n'
                'ANTROP-001\tB38\tindok\tDT-F999z\tscope=manual | forras=teszt | ts=2026-12-16\n')
        self.assertNotIn(('ANTROP-001', 'B38'), self.hibak())
        # A B39-re nincs kivétel, az továbbra is HIBA.
        self.assertIn(('ANTROP-001', 'B39'), self.hibak())

    def test_ervenytelen_kivetelsor_nem_takar_es_hiba(self):
        # Üres indok, ill. döntésre nem mutató dontes_ref: a sor nem takar el, és maga is HIBA.
        self.ir('adat/bemenet_teljesseg_kivetelek.tsv', '# c\n'
                'motivum\tbemenet\tindok\tdontes_ref\tproveniencia\n'
                'ANTROP-001\tB38\t\tDT-F999z\tmanual\n'
                'ANTROP-001\tB39\tindok\tF241-K<nn>\tmanual\n')
        e = BT.ellenoriz(self.root)
        self.assertIn(('ANTROP-001', 'B38'), set(tuple(h) for h in e['hibak']))
        self.assertIn(('ANTROP-001', 'B39'), set(tuple(h) for h in e['hibak']))
        self.assertEqual(len(e['kivetel_hibak']), 2)

    def test_hibas_fejlec_hiba(self):
        self.ir('adat/bemenet_teljesseg_kivetelek.tsv', '# c\nmotivum\tbemenet\n'
                'ANTROP-001\tB38\n')
        e = BT.ellenoriz(self.root)
        self.assertEqual(len(e['kivetel_hibak']), 1)
        self.assertIn(('ANTROP-001', 'B38'), set(tuple(h) for h in e['hibak']))

    def test_elavult_kivetel_figyelmeztetes(self):
        # ALVIL-001 B38-nak van sora (elavult kivétel), HODIT-001 nem küszöbös (nem vizsgált pár).
        self.ir('adat/bemenet_teljesseg_kivetelek.tsv', '# c\n'
                'motivum\tbemenet\tindok\tdontes_ref\tproveniencia\n'
                'ALVIL-001\tB38\tindok\tDT1\tmanual\n'
                'HODIT-001\tB38\tindok\tDT-F999z\tmanual\n'
                'ANTROP-001\tB38\tindok\tDT-F999z\tmanual\n')
        e = BT.ellenoriz(self.root)
        self.assertEqual(e['elavult_kivetelek'], [('ALVIL-001', 'B38', 1), ('HODIT-001', 'B38', None)])
        self.assertEqual(e['kivetel_hibak'], [])
        self.assertNotIn(('ANTROP-001', 'B38'), set(tuple(h) for h in e['hibak']))

    def test_ures_motivumoszlopos_tabla_hiba(self):
        # a független ellenőr E1 lelete: a csak fejléces (adatsor nélküli) motivum-oszlopos tábla is motívumonkénti
        self.ir('adat/visszhang_tanuk.tsv', '# c\n%s\n' % VISSZHANG_FEJ)
        e = BT.ellenoriz(self.root)
        self.assertIn('B39', {bid for bid, _u, _f in e['oszlopos']})
        self.assertIn(('ALVIL-001', 'B39'), set(tuple(h) for h in e['hibak']))

    def test_ures_id_tabla_es_hianyzo_fajl_nem_eldontheto_hiba(self):
        # E1/E2: adatsor nélküli `id`-oszlopos tábla és hiányzó kötelező fájl: nem eldönthető -> HIBA (--kapu: 1)
        self.ir('adat/motivum_kapcsolatok.tsv', '# c\nid\ttipus\n')
        os.remove(os.path.join(self.root, 'adat', 'visszhang_tanuk.tsv'))
        e = BT.ellenoriz(self.root)
        nem_eld = {bid for bid, _u, _j in e['nem_eldontheto']}
        self.assertEqual(nem_eld, {'B46', 'B39'})
        regi = sys.argv
        try:
            sys.argv = ['bemenet_teljesseg.py', '--root', self.root, '--kapu']
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(BT.main(), 1)
        finally:
            sys.argv = regi

    def test_felfuggesztett_csillag_sor_nem_szamit(self):
        # E3: a felfüggesztett `*` sor nem bemenet
        self.ir('adat/funkcio_kapcsolok.tsv', '# c\nkapcsolo\tid\tallapot\nSZPA_JOIN\t*\tfelfuggesztve\n'
                'X\tALVIL-001\tkivetel\n')
        self.assertIn(('ANTROP-001', 'B53'), self.hibak())
        self.assertNotIn(('ALVIL-001', 'B53'), self.hibak())

    def test_ketszer_allo_kulcs_egyik_sora_sem_takar(self):
        # E4
        self.ir('adat/bemenet_teljesseg_kivetelek.tsv', '# c\n'
                'motivum\tbemenet\tindok\tdontes_ref\tproveniencia\n'
                'ANTROP-001\tB38\tindok\tDT-F999z\tmanual\n'
                'ANTROP-001\tB38\tmasik\tDT-F999z\tmanual\n')
        e = BT.ellenoriz(self.root)
        self.assertIn(('ANTROP-001', 'B38'), set(tuple(h) for h in e['hibak']))
        self.assertEqual(len(e['kivetel_hibak']), 1)

    def test_nem_motivumonkenti_nem_szamit(self):
        e = BT.ellenoriz(self.root)
        nem_mot = {bid for bid, _u, _j in e['nem_motivumonkenti']}
        oszlopos = {bid for bid, _u, _f in e['oszlopos']}
        self.assertIn('B66', nem_mot)
        self.assertNotIn('B66', oszlopos)
        self.assertNotIn(('ANTROP-001', 'B66'), self.hibak())

    def test_nem_kuszobos_nem_szamit(self):
        # HODIT-001 (elerte_kuszobot=nem) hiánya a B38-ban nem HIBA.
        self.assertNotIn(('HODIT-001', 'B38'), self.hibak())

    def test_csillag_minden_motivumra(self):
        # A B53-ban csak „*” sor áll: minden küszöbös motívumra érvényes, nincs HIBA.
        self.assertNotIn(('ALVIL-001', 'B53'), self.hibak())
        self.assertNotIn(('ANTROP-001', 'B53'), self.hibak())

    def test_par_tabla_id_a_id_b(self):
        # A B46-ban az ALVIL a pár egyik tagja; az ANTROP egyikben sem áll.
        self.assertNotIn(('ALVIL-001', 'B46'), self.hibak())
        self.assertIn(('ANTROP-001', 'B46'), self.hibak())


if __name__ == '__main__':
    unittest.main(verbosity=1)
