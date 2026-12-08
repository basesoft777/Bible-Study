"""teszt_f280_gyoker.py -- F280.12: a döntésnyom egy egység; a lap nem függ a döntés számozásától (helyőrző vs. végleges
szám), a régi (`szerep_kizart` -> `lexikon_general.jelolt_labjegyzet_olvasoi` -> `tablajegyzet`) és az új generátorban
(`lapgen.bemenet.vizsgalt.osszevonas_kulcs`).

Futtatás: python eszkozok/teszt_f280_gyoker.py
"""
import ast
import os
import sys
import unittest

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
if ESZKOZOK not in sys.path:
    sys.path.insert(0, ESZKOZOK)

import lexikon_general as LG  # noqa: E402
import szerep_kizart as SK  # noqa: E402
import tablajegyzet as TJ  # noqa: E402
from lapgen.bemenet import vizsgalt as VZ  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

HELYORZOS = 'DT683 · DT-F273c'
FELOLDOTT = ('DT683 · DT1113', 'DT683 · DT683', 'DT683 · DT1099')
NEM_ISMETLO = 'négy forrás összevetése (a lap munkaanyaga)'
ISMETLO = 'TSK 1Móz 4:11 (4, 2)'


def lanc(farok, dontes_ref):
    """A `szerep_kizart` jegyzet-építésének alakja, majd a valódi olvasói lánc."""
    lj = 'forrás: `adat/x.tsv` · ' + farok
    nyom = SK.nyom_lapra(dontes_ref)
    if nyom:
        lj += ' · a döntés nyoma: `%s`' % nyom
    return TJ.olvasoi_jegyzet(LG.jelolt_labjegyzet_olvasoi(lj))


def lap(jegyzet):
    return '\n'.join(['## 3. Kizárt helyek', '', '| Hely | Miért lett jelölt |', '|---|---|',
                      '| 1Móz 4:11 | valami[^a1] |', '', '[^a1]: ' + jegyzet, ''])


class RegiGenerator(unittest.TestCase):
    def egyezik(self, farok):
        h = lanc(farok, HELYORZOS)
        for ref in FELOLDOTT:
            self.assertEqual(h, lanc(farok, ref), ref)
            self.assertEqual(TJ.tabla_ala(lap(h)), TJ.tabla_ala(lap(lanc(farok, ref))), ref)
        return h

    def test_nem_ismetlo(self):
        h = self.egyezik(NEM_ISMETLO)
        self.assertIn('kereszthivatkozás-naplója', h)
        self.assertNotIn('DT', h)

    def test_ismetlo_tsk(self):
        h = self.egyezik(ISMETLO)
        self.assertIn('TSK-ajánlás', h)

    def test_nyom_szegmens_utan_azonosito_kiesik(self):
        for t in ('forrás: `x` · a motívum adattáblái · döntés: `DT683 · szerkesztői döntés`',
                  'forrás: `x` · a motívum adattáblái · döntés: `DT683 · szerkesztői döntés, 2026-12-08`',
                  'forrás: `x` · a motívum adattáblái · döntés: `DT683 · N1099 · DT-F273c`',
                  'forrás: `x` · a motívum adattáblái · a döntés nyoma: `jeloltek.tsv · #123 · naplok/x.md`'):
            self.assertEqual(TJ.olvasoi_jegyzet(t), 'Forrás: `x`; a motívum adattáblái.', t)

    def test_negativ_nem_kapcsolodo_szerkesztoi_dontes_marad(self):
        j = TJ.olvasoi_jegyzet('forrás: `x` · szerkesztői döntés K12 · a motívum adattáblái')
        self.assertIn('szerkesztői döntés', j)
        j = TJ.olvasoi_jegyzet('forrás: `x` · szerkesztői döntés · a motívum adattáblái')
        self.assertIn('szerkesztői döntés', j)     # nem a „döntés:” szegmens után áll


# a nyom nem azonosító elemei is (fájlnév, #szám, toldalékos alak) ugyanazt a látható jegyzetet adják mindkét állapotban
NYOM_PAROK = (
    ('jeloltek.tsv · elofordulasok.tsv · N-F63a', 'jeloltek.tsv · elofordulasok.tsv · N1200'),
    ('DT280 · DT277 (C) · #123 · DT-F123d (#123) · naplok/x.md 3.', 'DT280 · DT277 (C) · #123 · DT1200 (#123) · naplok/x.md 3.'),
    ('F114 · naplok/x.md · DT-F273c', 'F114 · naplok/x.md · DT1113'),
    ('DT-F273c', 'DT1113'), ('N-F63e', 'N1200'), ('DT683 · DT-F273c', 'DT683 · DT1113'),
)


class LathatoJegyzet(unittest.TestCase):
    def test_nyom_barmilyen_alakban_kiesik(self):
        for h, f in NYOM_PAROK:
            a, b = lanc('négy forrás összevetése (a lap munkaanyaga)', h), lanc('négy forrás összevetése (a lap munkaanyaga)', f)
            self.assertEqual(a, b, (h, f))
            for tilos in ('DT', 'N1200', 'N-F', '#123', 'naplok', 'jeloltek', 'elofordulasok'):
                self.assertNotIn(tilos, a, (h, tilos))

    def test_nyers_nyom_a_kozvetlen_hivasban_is(self):
        for h, f in NYOM_PAROK:
            self.assertEqual(TJ.olvasoi_jegyzet('forrás: `x` · döntés: `%s` · a motívum adattáblái' % h),
                             TJ.olvasoi_jegyzet('forrás: `x` · döntés: `%s` · a motívum adattáblái' % f))


class RegiOsszevonas(unittest.TestCase):
    """A régi generátor valódi `blokk_torzs` -> `osszevon` útja: két szomszédos vers, helyőrzős és feloldott nyommal."""

    def par(self, ref1, ref2):
        alap = {'id': 'HAMART-001', 'forras_kereses': 'Károli-KH ApCsel 2:21', 'dontes': 'elutasítva',
                'indoklas': 'névadás, NEM releváns | négy forrás összevetése (a lap munkaanyaga)'}
        a = dict(alap, igehely='Jób 16:18', dontes_ref=ref1)
        b = dict(alap, igehely='Jób 16:19', dontes_ref=ref2)
        torzs, labj = SK.blokk_torzs([a, b], 'HAMART-001')[:2]
        return [x for s in torzs for x in s.split('\n') if x.startswith('| Jób')], labj

    def test_ket_allapot_azonos_osszevonas(self):
        for r1, r2, f1, f2 in (('DT683 · DT-F273c', 'DT683 · DT-F273d', 'DT683 · DT1113', 'DT683 · DT1114'),
                               ('DT-F273c', 'DT-F273d', 'DT1113', 'DT1114'),
                               ('DT683 · DT-F273c', 'DT683 · DT-F273c', 'DT683 · DT1113', 'DT683 · DT1113')):
            h, hl = self.par(r1, r2)
            f, fl = self.par(f1, f2)
            self.assertEqual(len(h), len(f), (r1, r2))
            self.assertEqual(len(hl), len(fl), (r1, r2))
            self.assertEqual(len(h), 1 if r1 == r2 else 2, (r1, r2))

    def test_azonos_ref_egy_sorba_von(self):
        t, l = self.par('DT683 · DT1113', 'DT683 · DT1113')
        self.assertEqual((len(t), len(l)), (1, 1))
        self.assertIn('Jób 16:18–19', t[0])

    def test_negyes_sor_tovabbra_is_mukodik(self):
        a = ('1Móz 25:21', 'K', 'x', 'f')
        b = ('1Móz 25:22', 'K', 'x', 'f')
        self.assertEqual(SK.osszevon([a, b]), [('1Móz 25:21–22', 'K', 'x', 'f')])


class UjGenerator(unittest.TestCase):
    def test_hivasi_hely_a_nyers_dontes_ref_et_adja(self):
        """A `vizsgalt.py` az `osszevonas_kulcs`-ot a nyers `dontes_ref` oszlopból hívja (nem a `nyom_lapra`-ból)."""
        with open(os.path.join(ESZKOZOK, 'lapgen', 'bemenet', 'vizsgalt.py'), encoding='utf-8') as f:
            forras = f.read()
        hivasok = [n for n in ast.walk(ast.parse(forras)) if isinstance(n, ast.Call)
                   and isinstance(n.func, ast.Name) and n.func.id == 'osszevonas_kulcs']
        self.assertEqual(len(hivasok), 1)
        arg = ast.unparse(hivasok[0].args[3])
        self.assertEqual(arg, "sor[idx['dontes_ref']]")
        self.assertNotIn('nyom', ast.unparse(hivasok[0]))

    def csoportok(self, refek):
        kulcsok = [VZ.osszevonas_kulcs('f', 'i', 'D', r) for r in refek]
        return [[j for j, k2 in enumerate(kulcsok) if k2 == k] for k in kulcsok]

    def test_osszevonas_mindket_allapotban_azonos(self):
        helyorzo = ['DT683 · DT-F273c', 'DT683 · DT-F273d', 'DT683 · DT-F273c']
        vegleges = ['DT683 · DT1113', 'DT683 · DT1114', 'DT683 · DT1113']
        self.assertEqual(self.csoportok(helyorzo), self.csoportok(vegleges))
        self.assertEqual(self.csoportok(helyorzo), [[0, 2], [1], [0, 2]])


if __name__ == '__main__':
    unittest.main()
