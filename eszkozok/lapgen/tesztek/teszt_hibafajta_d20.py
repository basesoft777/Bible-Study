"""Az F241-D20 két új, nem zajos hibafajtája (lapgen.hibafajta 32–33.): a szakaszblokkon belüli mondatkettőzés és az
„egyiket sem idézi” + „idézi” ellentmondás. A regressziós esetek a két javított generátorhiba régi kimenetének sorai
(ANTROP-001 8. szakasz, `fd3100803` előtt; ANTROP-001 4.2, `7246e08e3` előtt), a nyommal együtt kézzel építve.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py hibafajta_d20
"""
import sys
import unittest
from collections import namedtuple

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import hibafajta
from lapgen.szoveg import Fajta

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

Sor = namedtuple('Sor', 'szoveg tartomanyok nyom')
Hivas = namedtuple('Hivas', 'kulcs fajta ertekek')

NINCS = 'Ez a szócikk nem mutat be kapcsolatot más motívummal.'


def _sor(szoveg, kulcs=None):
    """Teljesen SABLON sor; a `kulcs` a teljes sort fedő sablonhívás nyoma."""
    nyom = ((0, len(szoveg), Hivas(kulcs, 'sablon', ()), None),) if kulcs and szoveg else ()
    return Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),) if szoveg else (), nyom)


def _fajta(sorok, fajta):
    return [t for t in hibafajta.talalatok(sorok) if t.fajta == fajta]


class MondatKettozes(unittest.TestCase):
    def _antrop_8_regi(self):
        # Az `fd3100803` előtti kimenet: az olvasói bekezdés és a táblás ág „nincs” sora ugyanazt mondja.
        return [_sor('## 8. Kapcsolódó motívumok'), _sor(''),
                _sor(NINCS, 's8.olvasoi.nincs'), _sor(''),
                _sor('*A táblázat a motívum más motívumokkal való kapcsolatait adja.*', 's8.hatokor'), _sor(''),
                _sor(NINCS, 's8.nincs'), _sor('')]

    def test_antrop_8_regi_kimenet_talal(self):
        t = _fajta(self._antrop_8_regi(), 'MONDAT_KETTOZES')
        self.assertEqual(len(t), 1)
        self.assertEqual((t[0].sor, t[0].kulcs), (7, 's8.nincs'))

    def test_javitott_kimenet_nem_talal(self):
        sorok = [_sor('## 8. Kapcsolódó motívumok'), _sor(''), _sor(NINCS, 's8.olvasoi.nincs'), _sor('')]
        self.assertEqual(_fajta(sorok, 'MONDAT_KETTOZES'), [])

    def test_elemenkent_ismetlodo_azonos_sablon_nem_talal(self):
        # Az `ISMETLES` zaja: ugyanaz a sablon elemenként (pl. `res.szakirodalom.hiany`) nem kettőzés.
        m = '*(A keresés az OpenAlex és a Crossref adatbázisában történt, 2026-11-23.)*'
        sorok = [_sor('## 10. Értelmezés'), _sor(m, 'res.szakirodalom.hiany'), _sor(''), _sor(m, 'res.szakirodalom.hiany')]
        self.assertEqual(_fajta(sorok, 'MONDAT_KETTOZES'), [])

    def test_cimsor_bontja_a_blokkot(self):
        # Két alszakasz azonos bevezetője (pl. a héber és a görög 4.1) nem kettőzés.
        sorok = [_sor('### Héber szó'), _sor('A teljes szócikk a hivatkozásnál olvasható.', 'a.heber'),
                 _sor('### Görög szó'), _sor('A teljes szócikk a hivatkozásnál olvasható.', 'a.gorog')]
        self.assertEqual(_fajta(sorok, 'MONDAT_KETTOZES'), [])

    def test_lista_es_details_sor_nem_mer(self):
        sorok = [_sor('## 1.'), _sor('- ' + NINCS, 'a'), _sor('- ' + NINCS, 'b'),
                 _sor('<details><summary>x</summary>' + NINCS + '</details>', 'c'),
                 _sor('<details><summary>y</summary>' + NINCS + '</details>', 'd')]
        self.assertEqual(_fajta(sorok, 'MONDAT_KETTOZES'), [])

    def test_nyom_nelkul_nem_talal(self):
        # Vakfolt (a docstring szerint): nyom nélkül a forrás nem ismert.
        self.assertEqual(_fajta(hibafajta.sorok_md('## 8.\n\n%s\n\n%s\n' % (NINCS, NINCS)), 'MONDAT_KETTOZES'), [])


class IdeziEllentmondas(unittest.TestCase):
    def test_antrop_42_regi_kimenet_talal(self):
        # A `7246e08e3` előtti kimenet (ANTROP-001 4.2, 1Móz 2:7).
        sor = ('**A motívum helyein:** a szótár egyiket sem idézi. A szótár idézi a verset, de a motívum szavának '
               'jelentéspontja ebből nem azonosítható biztosan: 1Móz 2:7.')
        t = _fajta([_sor(sor, 's4.p2.helyein.ures')], 'IDEZI_ELLENTMONDAS')
        self.assertEqual(len(t), 1)

    def test_tartomany_mellett_is_talal(self):
        sor = ('**A motívum helyein:** a szótár egyiket sem idézi. Csak egy verstartomány részeként idézi, '
               'jelentésponthoz nem köthető: 1Móz 2:4–7.')
        self.assertEqual(len(_fajta([_sor(sor, 'x')], 'IDEZI_ELLENTMONDAS')), 1)

    def test_javitott_kimenet_nem_talal(self):
        sor = ('**A motívum helyein:** A szótár idézi a verset, de a motívum szavának jelentéspontja ebből nem '
               'azonosítható biztosan: 1Móz 2:7.')
        self.assertEqual(_fajta([_sor(sor, 'x')], 'IDEZI_ELLENTMONDAS'), [])

    def test_versekkel_tagado_nem_altalanos(self):
        # A „nem idézi: <versek>” a versek listájára szól, nem általános tagadás: mellette az „idézi” nem ellentmondás.
        sor = ('**A motívum helyein:** 1Móz 1:2 → 1. A szótár nem idézi: Zsolt 33:7. Csak egy verstartomány részeként '
               'idézi, jelentésponthoz nem köthető: Jób 38:16.')
        self.assertEqual(_fajta([_sor(sor, 'x')], 'IDEZI_ELLENTMONDAS'), [])

    def test_csak_tagadas_nem_talal(self):
        sor = '**A motívum helyein:** a szótár egyiket sem idézi.'
        self.assertEqual(_fajta([_sor(sor, 'x')], 'IDEZI_ELLENTMONDAS'), [])


class SmokeVakfoltok(unittest.TestCase):
    """A smoke két vakfoltja (F241-D20): a pontosvesszős (tanú-) lista és a tartomány második könyve az IGEHELY_KONYV-ben;
    a nyom igehely-értéke nem csonkul 200 karakternél."""
    KONYVEK_K = ('1Móz', 'Zsolt', 'Luk', 'JSir')

    def _t(self, ertek, fajta, tipus='lista(igehely)', kulcs='s9.tanu.mit.targyalt'):
        szoveg = 'Helyek: ' + ertek
        h = Hivas(kulcs, 'sablon', (('helyek', tipus, ertek, 'tobb'),))
        sor = Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), ((0, len(szoveg), h, None),))
        return [x for x in hibafajta.talalatok([sor], None, self.KONYVEK_K) if x.fajta == fajta]

    def test_pontosvesszos_lista_konyve_merodik(self):
        # A régi `split(', ')` a „Zsolt 77:17; Sir 3:47” listát egy (értelmezhetetlen) elemnek látta, és csak az első
        # könyvet nézte: nem talált.
        self.assertEqual(len(self._t('Zsolt 77:17; Sir 3:47', 'IGEHELY_KONYV')), 1)
        self.assertEqual(self._t('Zsolt 77:17; 1Móz 1:2; Luk 8:31', 'IGEHELY_KONYV'), [])

    def test_pontosvesszos_lista_konyv_orokles(self):
        # „Zsolt 33:7; 104:6”: a második elem a Zsolt könyvét örökli, nem ismeretlen könyv.
        self.assertEqual(self._t('Zsolt 33:7; 104:6', 'IGEHELY_KONYV'), [])

    def test_tartomany_masodik_konyve(self):
        # „1Móz 50:26–Sir 1:1”: a régi tartalék csak az első könyvet olvasta.
        self.assertEqual(len(self._t('1Móz 50:26–Sir 1:1', 'IGEHELY_KONYV', tipus='igehely', kulcs='k3.hely')), 1)
        self.assertEqual(self._t('1Móz 1:1–3', 'IGEHELY_KONYV', tipus='igehely', kulcs='k3.hely'), [])

    def test_pontosvesszos_tanulista_sorrendje_nem_merodik(self):
        # A tanúlista a forrás idézési rendjét követi (nincs kánoni rendet előíró döntés): szándékosan nem SORREND.
        self.assertEqual(self._t('Luk 8:31; 1Móz 1:2', 'IGEHELY_SORREND'), [])
        # a vesszős lista sorrendje továbbra is mérődik
        self.assertEqual(len(self._t('Luk 8:31, 1Móz 1:2', 'IGEHELY_SORREND', kulcs='d13.egyen.torzs')), 1)

    def test_nyom_igehely_ertek_nem_csonkul(self):
        from lapgen import szoveg as SZ
        from lapgen.szoveg import Igehely, SablonSor, sablon
        versek = tuple(Igehely('Zsolt %d:%d' % (f, v)) for f in range(100, 120) for v in (11, 12))
        s = SablonSor('t.vakfolt', 'Versek: {versek|, }.', 'versek:lista(igehely)')
        kesz = sablon(s, versek=versek)
        ertek = next(e for _a, _b, h in kesz._nyom for n, _t, e, _o in h.ertekek if n == 'versek')
        self.assertGreater(len(ertek), SZ._NYOM_ERTEK_HOSSZ)       # a régi csonkítás itt 200-at adott
        self.assertTrue(ertek.endswith('Zsolt 119:12'))


if __name__ == '__main__':
    unittest.main()
