"""A szótári magyar szöveg javítótáblája (B78) és a nyersjel-kapu (218c 3. gyökér, PR1).

* a betöltő kapui (rossz szótár, kulcs, üres mező, ismétlődés, nyers jelet hordozó javított alak);
* a csere pontos egyezéssel, egyszer; az elavult sor megállít;
* a nyersjel-kapu negatív tesztje: „[ET]”, „,;”, tapadás, páratlan zárójel → BemenetHiba, a hellyel és a javasolt
  sorral; a tiszta szöveg átmegy;
* a valós tábla minden sora a mai forrássorban pontosan egyszer illeszkedik (elavult sor nincs).
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lapgen.tesztek import kozos  # noqa: E402
from lapgen.bemenet import szotar_javitas as SJ  # noqa: E402
from lapgen.bemenet.jegyzek import BemenetHiba  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class _Tabla:
    def __init__(self, sorok):
        self._sorok = sorok

    def szotarak(self):
        return [dict(zip(SJ.OSZLOPOK, s)) for s in self._sorok]


class _B:
    """A jegyzék helyettesítője: a B78 táblát a megadott sorokkal adja."""

    def __init__(self, sorok):
        self._sorok = sorok

    def egyszer(self, _kulcs, epito):
        return epito()

    def _tabla(self, b_id, oszlopok=()):
        assert b_id == 'B78'
        return _Tabla(self._sorok)


def _sor(**kw):
    alap = dict(szotar='Thayer', strong='G0012', kulcs='sz2', hibas_alak='[ET] x', javitott_alak='x', tetel='O65',
                indok='a forrás belső jele', dontes_ref='D40', proveniencia='manual')
    alap.update(kw)
    return tuple(alap[o] for o in SJ.OSZLOPOK)


class Betolto(unittest.TestCase):
    def test_jo_sor(self):
        jav = SJ.b78_szotar_hu_javitas(_B([_sor()]))
        self.assertEqual(jav.javit('Thayer', 'G0012', 'sz2', 'a [ET] x b'), 'a x b')

    def test_rossz_sorok(self):
        for kw in (dict(szotar='LSJ'), dict(strong='G12'), dict(kulcs='2'), dict(szotar='BDB', kulcs='sz2'),
                   dict(hibas_alak=''), dict(javitott_alak='[ET] x'), dict(tetel=' '), dict(indok=''),
                   dict(dontes_ref=''), dict(proveniencia='ellenőrizve'), dict(javitott_alak='a,; b')):
            with self.subTest(kw=kw), self.assertRaises(BemenetHiba):
                SJ.b78_szotar_hu_javitas(_B([_sor(**kw)]))

    def test_ismetlodo(self):
        with self.assertRaises(BemenetHiba):
            SJ.b78_szotar_hu_javitas(_B([_sor(), _sor()]))

    def test_torles_es_tobb_csere_sorrendben(self):
        jav = SJ.b78_szotar_hu_javitas(_B([_sor(szotar='BDB', strong='H8415', kulcs='10', hibas_alak='l. הפך.',
                                                javitott_alak=''),
                                           _sor(szotar='BDB', strong='H8415', kulcs='10', hibas_alak='alább,',
                                                javitott_alak='')]))
        self.assertEqual(jav.javit('BDB', 'H8415', '10', 'l. הפך.alább,'), '')

    def test_elavult_sor_megallit(self):
        jav = SJ.b78_szotar_hu_javitas(_B([_sor()]))
        for szoveg in ('nincs benne', '[ET] x és [ET] x'):
            with self.subTest(szoveg=szoveg), self.assertRaises(BemenetHiba):
                jav.javit('Thayer', 'G0012', 'sz2', szoveg)

    def test_mas_kulcs_valtozatlan(self):
        jav = SJ.b78_szotar_hu_javitas(_B([_sor()]))
        self.assertEqual(jav.javit('Thayer', 'G0012', 'sz3', '[ET] x'), '[ET] x')


class NyersjelKapu(unittest.TestCase):
    def test_talalatok(self):
        for szoveg, minta in (('Római Kelemen, 1 Cor. 20, 5 [ET] ἀβύσσων', 'ET'),
                              ('(|| גַּלִּים מִשְׁבָּרִים,; de itt', 'VESSZO_PONTOSVESSZO'),
                              ('(Act. Thom.32ὁ τήν', 'TAPADAS')):
            with self.subTest(minta=minta):
                with self.assertRaises(BemenetHiba) as cm:
                    SJ.nyersjel_kapu('Thayer', 'G0012', [('sz2', szoveg)], [[szoveg + ')']] if '(' in szoveg else
                                     [[szoveg]])
                uzenet = str(cm.exception)
                self.assertIn(minta, uzenet)
                self.assertIn('Thayer G0012 sz2', uzenet)
                self.assertIn('javasolt sor', uzenet)

    def test_zarojel_a_szocikkben(self):
        with self.assertRaises(BemenetHiba) as cm:
            SJ.nyersjel_kapu('BDB', 'H0127', [('5', '(vö. a b); c d)')], [['(vö. a b); c d)']])
        self.assertIn('ZAROJEL', str(cm.exception))
        self.assertIn('BDB H0127 5', str(cm.exception))

    def test_sorhataron_atnyulo_zarojel_atmegy(self):
        # a BDB szakasza két forrássoron át folytatódik: a szócikk szövegében párban áll
        SJ.nyersjel_kapu('BDB', 'H8415', [('5', 'a (vö.'), ('6', '4); b')], [['a (vö. 4); b']])

    def test_tiszta_szoveg(self):
        SJ.nyersjel_kapu('Thayer', 'G0012', [('sz2', 'Római Kelemen első levele 20,5: ἀβύσσων (x)')],
                         [['Római Kelemen első levele 20,5: ἀβύσσων (x)']])


class Modok(unittest.TestCase):
    """D43: a nyersjel-találat kiadási módban BUKÁS, munka módban figyelmeztetés. A G1909 Thayer-szócikk a mai
    adatban nyitva maradt zárójelet hordoz (sz2; F0.70 maradék), és egyik kiadott lapon sem áll: a valós próba."""

    @classmethod
    def setUpClass(cls):
        from lapgen import bemenet
        from lapgen.bemenet import gerinc as gerinc_be
        from lapgen.szamitas import szocikkek as SZ
        from lapgen.szoveg import MotivumId
        b = bemenet.Bemenet(kozos.GYOKER)
        cls.g = gerinc_be.gerinc(b)
        cls.g.thayer_fa('G1909', SZ._Forrasok(b, MotivumId('ISTENTISZT-001')).forditasok)   # nem áll meg
        cls.talalatok = cls.g.nyersjel_talalatok()

    def test_munka_modban_figyelmeztetes(self):
        from lapgen import fo
        self.assertTrue(any(t.startswith('Thayer G1909 sz16: ZAROJEL') for t in self.talalatok), self.talalatok)
        self.assertEqual(fo.nyersjel_dontes(self.talalatok, fo.Mod.MUNKA), tuple(self.talalatok))
        self.assertTrue(all('javasolt sor' in t for t in self.talalatok if 'G1909 sz' in t))

    def test_kiadasi_modban_bukas(self):
        from lapgen import fo
        with self.assertRaises(BemenetHiba) as cm:
            fo.nyersjel_dontes(self.talalatok, fo.Mod.KIADAS)
        self.assertIn('Thayer G1909 sz16', str(cm.exception))

    def test_talalat_nelkul_mindket_modban_atmegy(self):
        from lapgen import fo
        for mod in fo.Mod:
            self.assertEqual(fo.nyersjel_dontes((), mod), ())


def _forras_sorok():
    """{(szótár, Strong, kulcs): a mai forrás magyar szövege} a javítótábla kulcsaira."""
    gy = kozos.GYOKER
    ki = {}
    with open(os.path.join(gy, 'adat', 'forditasok.tsv'), encoding='utf-8') as f:
        for s in f:
            m = s.rstrip('\n').split('\t')
            if len(m) > 7 and m[0] == 'Thayer' and m[3].startswith('sz') and m[4] == 'forditas_hu':
                ki.setdefault(('Thayer', m[1], m[3]), m[6])
    fej = None
    with open(os.path.join(gy, 'adat', 'bdb_szakasz_hu.tsv'), encoding='utf-8') as f:
        for s in f:
            if s.startswith('#'):
                continue
            m = s.rstrip('\n').split('\t')
            if fej is None:
                fej = m
                continue
            r = dict(zip(fej, m))
            ki[('BDB', r['strong'], r['sorszam'])] = r['szoveg_hu']
    return ki


class ValosTabla(unittest.TestCase):
    def test_minden_sor_egyszer_illeszkedik(self):
        with open(os.path.join(kozos.GYOKER, 'adat', 'szotar_hu_javitas.tsv'), encoding='utf-8') as f:
            sorok = [s.rstrip('\n').split('\t') for s in f if not s.startswith('#')]
        self.assertEqual(tuple(sorok[0]), SJ.OSZLOPOK)
        forras = _forras_sorok()
        tabla = [tuple(s) for s in sorok[1:] if s and s != ['']]
        # a Thayer javításai a forrásszövegbe valók (F241-KI23.4): a két közvetlen csere a cellába ment, a G1105 sz2 a mai
        # szövegen marad (vak ítélet), tehát Thayer-javítósor nem lehet
        self.assertEqual(sorted((s[1], s[2]) for s in tabla if s[0] == 'Thayer'),
                         [])
        jav = SJ.b78_szotar_hu_javitas(_B(tabla))
        for kulcs in jav.kulcsok():
            with self.subTest(kulcs=kulcs):
                self.assertIn(kulcs, forras)
                jav.javit(*kulcs, forras[kulcs])


if __name__ == '__main__':
    unittest.main()
