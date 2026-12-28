"""teszt_igehely.py — a felismerő kiesés-kimutatásának és második illesztési körének tesztjei (F241 KI23.5, vakfolt).

  python naplok/BEOLVASZTAS/bdb_igehely/teszt_igehely.py
Környezet: PARDES_TANU_BDB, KI235_TS; a `TESZT_MAPPA` egy másik (régi) kód-mappát ad vizsgálatra. Fájlt nem ír: az `ir` el van fogva."""
import collections
import importlib
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True
MAPPA = os.environ.get('TESZT_MAPPA') or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, MAPPA)

# H1624: a példa; H4672: kétes példa; H3051: kézi javítások; H5061, H1934: darabszám-jelek; H6958: horgony nélküli
MINTA = ('H0053', 'H1624', 'H4672', 'H3051', 'H5061', 'H1934', 'H6958', 'H0834')
_FUTAS = {}


def futas():
    """A `futtat()` a minta-szócikkeken, a kimenetek memóriába fogva: {fájlnév: [sor-dict]}."""
    if not _FUTAS:
        import kozos
        if 'igehely' not in sys.modules and hasattr(kozos, 'beiras_elotti'):
            kozos.beiras_elotti()
        I = importlib.import_module('igehely')
        mind = kozos.szakaszok()
        resz = collections.OrderedDict((s, mind[s]) for s in MINTA)

        def fog(nev, scope, bemenet, fej, sorok, megj=''):
            _FUTAS[nev] = [dict(zip(fej, (str(x) for x in s))) for s in sorok]
        modulok = [I] + ([sys.modules['igehely_vak']] if 'igehely_vak' in sys.modules else [])
        regi = [(m, m.ir, m.szakaszok) for m in modulok]
        try:
            for m in modulok:
                m.ir, m.szakaszok = fog, lambda: resz
            I.futtat()
        finally:
            for m, ir, sz in regi:
                m.ir, m.szakaszok = ir, sz
        _FUTAS['_I'] = I
    return _FUTAS


def hianyok(I, strong):
    """Független felsorolás: a `hivatkozasok` azon helyei, ahol a szócikk szava nincs a versben."""
    S = I.strongok(strong)
    return [str(i) for i, x in enumerate(I.hivatkozasok(strong))
            if x['vers'][0] in I.OT and not (x['vers'] in I.MK and I.VS[x['vers']] & S)]


class Kiesettek(unittest.TestCase):
    def test_h1624_sz7_nem_tunik_el(self):
        F = futas()
        talalat = [(n, d) for n, sorok in F.items() if n.endswith('.tsv') for d in sorok
                   if d.get('strong') == 'H1624' and d.get('sorszam') == '7' and '14:19' in d.get('regi', '')]
        self.assertTrue(talalat, 'a H1624 sz7 2Kir 14:19 egyik kimenetben sincs')

    def test_h1624_sz7_javaslat(self):
        # a hely a csere-listában javítva van, ezért a jelöltlistán már nem, a kiesett helyek listáján a javaslattal áll
        F = futas()
        j = [d for d in F.get('igehely_kiesett.tsv', []) if d['strong'] == 'H1624' and d['sorszam'] == '7' and '14:19' in d['regi']]
        self.assertEqual([(d['javasolt'], d['itelet'], d['csereben_javitva']) for d in j], [('2Kir 14:10', 'ket_tanu', 'igen')])

    def test_kiesett_hely_nem_tunik_el(self):
        F = futas()
        I = F['_I']
        for strong in MINTA:
            listaban = {d['hiv'] for n in ('igehely_osszes.tsv', 'igehely_kiesett.tsv') for d in F.get(n, [])
                        if d['strong'] == strong}
            for h in hianyok(I, strong):
                if h in listaban:
                    continue
                self.assertEqual(I.itel(strong, int(h))['d'], 'a mai jó: Sefaria', '%s hiv=%s szó nélkül eltűnt' % (strong, h))

    def test_szamlalas_zar(self):
        F = futas()
        self.assertIn('vakfolt_szamlalo.tsv', F, 'nincs zárás-kimenet')
        z = {d['tetel']: int(d['darab']) for d in F['vakfolt_szamlalo.tsv']}
        self.assertEqual(z['vizsgalt'], z['talalt_hiba'] + z['nyitott'] + z['jogos'] + z['kiesett'])
        self.assertEqual(z['kiesett'], len(F['igehely_kiesett.tsv']))
        self.assertEqual(z['kiesett'], sum(n for k, n in z.items() if k.startswith('kiesett/')))

    def test_elteresnel_megall(self):
        F = futas()
        V = importlib.import_module('igehely_vak')
        eredeti = V.vizsgalando
        V.vizsgalando = lambda I: eredeti(I)[:1] * 2
        try:
            with self.assertRaises(SystemExit):
                V.kiir(F['_I'], [])
        finally:
            V.vizsgalando = eredeti


class Illesztes(unittest.TestCase):
    def keres(self, sajat, masik, szam):
        V = importlib.import_module('igehely_vak')
        A, S = V.jelek(sajat), V.jelek(masik)
        t = next(i for i, x in enumerate(A) if x[0] == 'N' and sajat[x[2]:x[3]] == szam)
        allapot, T = V.keres(A, t, [('x.json', masik, S, V.feloldas(S))])
        return allapot, T[0][5][:3] if T else None

    def test_nem_egyenlo_hosszu_blokk(self):
        a = 'excite oneself against, engage in strife with, literally Deut 2:5, 19; 2Kin 14:19 2Chr 25:19 (followed by challenged)'
        s = 'excite oneself against, engage in strife with, lit. Dt 2:5, 19, Je 50:24, 2 K 14:10 = 2 Ch 25:19 (sq. challenged)'
        self.assertEqual(self.keres(a, s, '14:19'), ('pont', ('2Kir', 14, 10)))

    def test_bizonytalan_nem_ad_javaslatot(self):
        a = 'goring oxen שׁוֹר נַגָּח Exod 21:28 בְּקָרְנָיו of the owner'
        s = ('goring oxen שׁוֹר נַגָּח Ex 21:29 בְּקָרְנָיו of the owner; '
             'goring oxen שׁוֹר נַגָּח Ex 21:30 בְּקָרְנָיו of the owner')
        self.assertEqual(self.keres(a, s, '21:28'), ('nem_egyertelmu', None))

    def test_kimaradt_tag_nem_ad_javaslatot(self):
        allapot, F = self.keres('the men of Judg 7:3, 5, 8 went down', 'the men of Ju 7:3, 8 went down', '5')
        self.assertIsNone(F, allapot)

    def test_osszevont_szam_nem_ad_javaslatot(self):
        allapot, F = self.keres('bring to ground touch literally Isa 25:5, compare Lam 2:2',
                                'bring to ground touch literally Is 25:12; 26:5, cf. La 2:2', '25:5')
        self.assertIsNone(F, allapot)

    def test_nincs_horgony(self):
        self.assertEqual(self.keres('vomit up Lev 18:28; 20:22 and more', 'quite another text Is 28:8 here', '20:22'),
                         ('nincs_horgony', None))

    def test_darabszam_nem_igehely(self):
        V = importlib.import_module('igehely_vak')
        J = V.jelek('Ex 34:1 (pl.) v 4(×2) Dt 8 15 times. 2. give victory')
        self.assertEqual([x[4][1] for x in J if x[0] == 'N'], [1, 4, 8])

    def test_a_mait_irja(self):
        V = importlib.import_module('igehely_vak')
        self.assertEqual(V.kulonbozik(('1Móz', 18, 31), ('1Móz', 18, 31, True, True), ('1Móz', 18, 31)), ('mait_irja', None))
        # csak az öröklött fejezet tér el: nem tanú
        self.assertEqual(V.kulonbozik(('1Móz', 18, 21), ('1Móz', 19, 21, False, False), ('1Móz', 18, 21))[0], 'oroklott')


if __name__ == '__main__':
    unittest.main(verbosity=2)
