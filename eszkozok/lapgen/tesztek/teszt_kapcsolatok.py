"""A „7. Kapcsolatok”, az Alátámasztás és a „8. Kapcsolódó motívumok” szakasz (S6): a modell számai a valós adaton,
a kapuk, a záró döntés-hivatkozás leválasztása, a következtetés ágai és a gráf szerkezete.

A HAMART-001 mai lapjának 7. szakasza: 56 kapcsolat 42 helyet köt össze (43 párhuzam, 7 kontraszt, 6 variáns; 26
magas, 30 közepes); az Alátámasztás 44 sora; a 8. szakasz 1 motívumközi kapcsolata és 1 döntésre váró jelölt.
"""
import dataclasses
import datetime
import unittest

import kozos
from lapgen import bemenet, fo
from lapgen.bemenet import kapcsolat as KB
from lapgen.ertekek import KapcsolatBiztossag, KapcsolatSzerkezet, KapcsolatTipus, Megbizhatosag
from lapgen.megjelenites.md import kapcsolatok as MD
from lapgen.megjelenites.md.elofordulas import FEJLEC_PARDES
from lapgen.megjelenites.md.iro import JELOLES, MEGJEGYZES, Lapiro
from lapgen.szamitas import kapcsolatok as KS
from lapgen.szoveg import MotivumId, kiiras
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_MODELL, _LAP = {}, {}
_DATUM = datetime.date(2026, 11, 13)


class _Korny:
    def __init__(self, azonosito):
        self.b, self.motivum, self.mod = bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito), fo.Mod.MUNKA


def modell(azonosito, kapcsolodo=False):
    kulcs = (azonosito, kapcsolodo)
    if kulcs not in _MODELL:
        korny = _Korny(azonosito)
        _MODELL[kulcs] = KS.szamit_kapcsolodo(korny) if kapcsolodo else KS.szamit(korny)
    return _MODELL[kulcs]


def ny():
    return bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))


def szoveg(lathato):
    return kiiras(lathato).szoveg


def szakasz_sorai(azonosito):
    """A kész lap 7. és 8. szakaszának sorai (a 7. címsortól a 9. szakaszig)."""
    if azonosito not in _LAP:
        lap = kozos.lap_keszit(azonosito, _DATUM).nezetek['TUDOMANYOS']
        eleje = next(i for i, s in enumerate(lap) if s.szoveg.startswith('## ') and 'Kapcsolatok' in s.szoveg)
        kapcsolodo = next(i for i in range(eleje + 1, len(lap)) if lap[i].szoveg.startswith('## '))
        vege = next((i for i in range(kapcsolodo + 1, len(lap)) if lap[i].szoveg.startswith('## ')), len(lap))
        _LAP[azonosito] = lap[eleje:vege]
    return _LAP[azonosito]


def lathato(sor):
    return ''.join(sor.szoveg[k:v] for k, v, f in sor.tartomanyok if f != MEGJEGYZES)


class Szamok(unittest.TestCase):
    def test_a_hamart_szamai_a_regi_lappal_egyeznek(self):
        m = modell('HAMART-001')
        self.assertEqual((m.n, len(m.csomopontok), m.magas, m.kozepes, m.alacsony), (56, 42, 26, 30, 0))
        self.assertEqual(m.tipusok, ((KapcsolatTipus.PARHUZAM, 43), (KapcsolatTipus.KONTRASZT, 7),
                                     (KapcsolatTipus.VARIANS, 6)))
        self.assertEqual((m.szerkezet, m.biztossag),
                         (KapcsolatSzerkezet.TULNYOMO_PARHUZAM, KapcsolatBiztossag.KOZEPES_TOBBSEG))
        a = m.alatamasztas
        # két forrásmegjelölés: 54 pár a közös F182/F125-ös; az 1Móz 6:12 → 6:13 és a 6:17 → 9:11 funkciója a DT-F241dnd
        # szerint javult (b822651e3: „minden test”), és ezt a két sor saját forrásmegjelölése mondja ki
        self.assertEqual((len(a.sorok), len(a.nelkul), len(a.megjegyzesek)), (44, 0, 2))
        self.assertEqual(sum(len(s.parok) for s in a.sorok), 56)
        KS.kapu(m)

    def test_az_istentiszt_szamai(self):
        m = modell('ISTENTISZT-001')
        self.assertEqual((m.n, len(m.csomopontok), m.magas, m.kozepes), (16, 20, 13, 3))
        self.assertEqual(m.tipusok, ((KapcsolatTipus.PARHUZAM, 13), (KapcsolatTipus.BETELJESEDES, 2),
                                     (KapcsolatTipus.VARIANS, 1)))
        self.assertEqual((m.szerkezet, m.biztossag), (KapcsolatSzerkezet.TULNYOMO_PARHUZAM, KapcsolatBiztossag.TOBBSEG))
        self.assertEqual([(a.kod, b.kod) for a, b in m.alatamasztas.nelkul], [])
        KS.kapu(m)

    def test_a_csomopontok_kanoni_sorrendben_allnak(self):
        m = modell('HAMART-001')
        self.assertEqual([h.kod for h in m.csomopontok[:3]], ['1Móz 3:14', '1Móz 3:16', '1Móz 3:17'])
        self.assertEqual([h.kod for h in m.csomopontok[-3:]], ['Jel 11:18', 'Jel 19:2', 'Jel 22:3'])

    def test_a_kapcsolodo_szamai(self):
        h = modell('HAMART-001', kapcsolodo=True)
        self.assertEqual([(r.masik.kod, r.itt.kod, r.ott.kod) for r in h.sorok],
                         [('ISTENTISZT-001', '1Móz 12:3', '1Móz 12:8')])
        self.assertEqual(([(m.kod, n) for m, n in h.nyitott], h.csak_szomszedos), ([('ISTENTISZT-001', 1)], True))
        self.assertEqual(h.dontes_datum, datetime.date(2026, 10, 19))
        i = modell('ISTENTISZT-001', kapcsolodo=True)
        self.assertEqual([(m.kod, n) for m, n in i.motivumok], [('ALVIL-001', 2), ('HAMART-001', 1)])
        self.assertEqual(i.nyitott_ossz, 3)
        KS.kapu_kapcsolodo(h)
        KS.kapu_kapcsolodo(i)


class Kapu(unittest.TestCase):
    def test_a_kapu_megfogja_a_nem_egyezo_szamot(self):
        m = modell('HAMART-001')
        with self.assertRaises(KS.KapuHiba):
            KS.kapu(dataclasses.replace(m, magas=m.magas + 1))
        with self.assertRaises(KS.KapuHiba):
            KS.kapu(dataclasses.replace(m, elek=m.elek[1:]))

    def test_a_kapu_megfogja_a_hianyzo_alatamasztast(self):
        m = modell('HAMART-001')
        a = dataclasses.replace(m.alatamasztas, sorok=m.alatamasztas.sorok[1:])
        with self.assertRaises(KS.KapuHiba):
            KS.kapu(dataclasses.replace(m, alatamasztas=a))

    def test_a_kapcsolodo_kapuja(self):
        h = modell('HAMART-001', kapcsolodo=True)
        with self.assertRaises(KS.KapuHiba):
            KS.kapu_kapcsolodo(dataclasses.replace(h, nyitott_ossz=h.nyitott_ossz + 1))


class ZaroDontes(unittest.TestCase):
    def test_a_b46_atmeneti_levalasztasa_csak_a_rogzitett_alak(self):
        """N-F218r (átmenet): a B46-on csak a záró „Döntés: DT<n> (felhasználó, dátum).” válik le; más alak marad, és
        a benne álló döntésszámon a kapu megáll."""
        self.assertEqual(
            KB._mk_zaro_dontes_nelkul('A közös fejezet nem bizonyít. Döntés: DT280 (felhasználó, 2026-10-20).'),
            'A közös fejezet nem bizonyít.')
        for szoveg in ('A hely a lánc része (DT479, a felhasználó, 2026-11-01: „Igen, (b)”)',
                       'A hely a lánc része. Döntés: DT280 (a lánc szava miatt).'):
            self.assertEqual(KB._mk_zaro_dontes_nelkul(szoveg), szoveg)
            self.assertIsNotNone(KB.nem_olvasoi(szoveg))

    def test_a_b45_kezi_szovegeben_nincs_dontes_hivatkozas(self):
        """DT-F218t (a felhasználó döntése): a B45 indoklásának kézi részében döntés-hivatkozás nem áll (az adat a
        végleges alak; a döntés a sor proveniencia-részében). A kapu a hivatkozáson megállna: a két mintalap sorai
        ezért a bemeneten át sem jutnának, ha maradt volna."""
        b = bemenet.Bemenet(kozos.GYOKER)
        for azonosito in kozos.MINTALAPOK:
            for k in KB.b45_kapcsolatok(b, MotivumId(azonosito)):
                if k.indok is not None:
                    self.assertIsNone(KB.nem_olvasoi(k.indok.ertek), (azonosito, k.forras.kod))
        self.assertFalse(hasattr(KB, '_zaro_dontes_nelkul'))


class Megjelenites(unittest.TestCase):
    def test_a_kovetkeztetes_agai(self):
        """F241 D19: a `s7.biz.keves` a tábla fokozatának szavával mondja („… kevesebb mint fele biztos”)."""
        m, n = modell('HAMART-001'), ny()
        esetek = [
            (dict(szerkezet=KapcsolatSzerkezet.LANC), 'az újszövetségi beteljesedésig vezetnek'),
            (dict(szerkezet=KapcsolatSzerkezet.TULNYOMO, fo_tipus=KapcsolatTipus.KONTRASZT),
             'túlnyomórészt kontraszt figyelhető meg'),   # s7.szerk.tulnyomo
            (dict(szerkezet=KapcsolatSzerkezet.TOBBFELE), 'egyik sem uralkodó'),
            (dict(biztossag=KapcsolatBiztossag.SZINTE_MIND), 'szinte mind biztosak'),
            (dict(biztossag=KapcsolatBiztossag.KEVES), 'kevesebb mint fele biztos'),
            (dict(magas=56, kozepes=0, alacsony=0), 'bizonyosság szerint 56 biztos.'),
            (dict(magas=20, kozepes=30, alacsony=6), 'bizonyosság szerint 20 biztos, 30 kevésbé biztos, 6 bizonytalan.'),
        ]
        for valtozas, vart in esetek:
            self.assertIn(vart, szoveg(MD.olvasoi(n, dataclasses.replace(m, **valtozas))), valtozas)
        self.assertIn('43 párhuzam, 7 kontraszt, 6 variáns', szoveg(MD.olvasoi(n, m)))

    def test_a_lelet_a_bizonyossag_oszlop_szavait_mondja(self):
        """F284, 4.5: a leletmondat a Bizonyosság oszlop szavaival (a névtábla `megbizhatosag` sorai) mondja a számokat."""
        m, n = modell('HAMART-001'), ny()
        self.assertTrue(m.magas and m.kozepes and not m.alacsony)
        self.assertIn('bizonyosság szerint %d biztos, %d kevésbé biztos.' % (m.magas, m.kozepes),
                      szoveg(MD.olvasoi(n, m)))

    def test_a_hatokor_mondat_a_tablafej_neveit_hasznalja(self):
        """F284, 4.4: a hatókör-mondat a két tábla oszlopfejét a táblafej-állandóból nevezi meg."""
        sor = next(lathato(s) for s in szakasz_sorai('HAMART-001') if 'A táblázat a motívum ' in lathato(s))
        self.assertIn('Az „%s” oszlop a kapcsolat jellegét' % szoveg(ny().s(MD.FEJLEC_SZINT)), sor)
        self.assertIn('a 2. szakasz táblázatának „%s” oszlopában áll' % szoveg(ny().s(FEJLEC_PARDES)), sor)

    def test_ures_ag_sablonjai(self):
        """A kapcsolat nélküli motívum ágai (a két mintalapon nem futnak) kimondott mondatot adnak."""
        n = ny()
        self.assertIn('ez a szócikk nem mutat be', szoveg(MD.olvasoi(n, dataclasses.replace(modell('HAMART-001'), n=0))))
        h = modell('HAMART-001', kapcsolodo=True)
        self.assertIn('1 kapcsolat megítélése még nyitott', szoveg(MD.olvasoi_kapcsolodo(n, dataclasses.replace(h, sorok=()))))
        self.assertTrue(szoveg(MD.olvasoi_kapcsolodo(n, dataclasses.replace(h, sorok=(), nyitott_ossz=0)))
                        .endswith('más motívummal.'))

    @staticmethod
    def _kapcsolodo_sorai(m):
        """A 8. szakasz megjelenítője közvetlenül, a kész lap nélkül: a látható sorok szövege."""
        b = bemenet.Bemenet(kozos.GYOKER)
        keret = fo.Keret(bemenet.nyelv(b), MotivumId('HAMART-001'), fo.szakaszrend(), 'ts=2026-11-13', fo.Mod.MUNKA, b)
        iro = Lapiro()
        MD.megjelenit_kapcsolodo(iro, m, keret, fo._forrasok(b, None, frozenset()))
        return [lathato(s) for s in iro.kesz()]

    def test_ures_kapcsolatlistanal_nincs_hatokor_sor_es_a_nincs_mondat_egyszer_all(self):
        """F241-D20: tábla nélkül nincs „A táblázat…” hatókör-sor, és a „nem mutat be …” mondat egyszer áll."""
        h = modell('HAMART-001', kapcsolodo=True)
        for ures in (dataclasses.replace(h, sorok=()), dataclasses.replace(h, sorok=(), nyitott_ossz=0, nyitott=())):
            sorok = self._kapcsolodo_sorai(ures)
            self.assertEqual(sum('nem mutat be ' in s for s in sorok), 1, sorok)
            self.assertFalse([s for s in sorok if s.startswith('*A táblázat')], sorok)
            self.assertFalse([s for s in sorok if s.startswith('|')], sorok)

    def test_nem_ures_kapcsolatlistanal_a_hatokor_sor_es_a_tabla_megvan(self):
        h = modell('HAMART-001', kapcsolodo=True)
        self.assertTrue(h.sorok)
        sorok = self._kapcsolodo_sorai(h)
        self.assertEqual(len([s for s in sorok if s.startswith('*A táblázat')]), 1, sorok)
        self.assertEqual(len([s for s in sorok if s.startswith('|')]), 2 + len(h.sorok), sorok)
        self.assertFalse([s for s in sorok if 'nem mutat be ' in s], sorok)

    def test_a_graf_csomopontjai_es_elei(self):
        sorok = [s.szoveg for s in szakasz_sorai('HAMART-001')]
        eleje, vege = sorok.index('```mermaid'), sorok.index('```')
        graf = sorok[eleje + 2:vege]
        self.assertEqual(sum(1 for s in graf if s.endswith('"]')), 42)
        self.assertEqual(sum(1 for s in graf if ' -->|' in s), 56)
        self.assertIn('    n3 -->|Kontraszt| n42', graf)

    def test_a_link_a_masik_motivum_lapjara_mutat_a_cel_jeloles(self):
        # D34 (O95): a link felirata a másik motívum olvasói neve (B02 `ui_cimke`), nem az azonosítója
        sor = next(s for s in szakasz_sorai('HAMART-001') if s.szoveg.startswith('| [Névbe vetett segítségülhívás]'))
        self.assertTrue(sor.szoveg.startswith('| [Névbe vetett segítségülhívás](ISTENTISZT-001_TUDOMANYOS.md) | '
                                              '1Móz 12:3 |'))
        szoveg_resz = ''.join(sor.szoveg[k:v] for k, v, f in sor.tartomanyok if f not in (MEGJEGYZES, JELOLES))
        self.assertNotIn('TUDOMANYOS', szoveg_resz)

    def test_a_lathato_szovegben_nincs_dontesszam(self):
        for azonosito in kozos.MINTALAPOK:
            for s in szakasz_sorai(azonosito):
                self.assertNotRegex(lathato(s), r'\bDT\d+', (azonosito, s.szoveg[:80]))


class Hozzaferes(unittest.TestCase):
    def test_gk01_a_b04_egyetlen_hozzaferesi_pontja(self):
        """GK-01: a döntésnaplót (B04) csak a `bemenet/dontes.py` nyitja (`jeloltnaplo_tabla`); a többi olvasó ezt
        hívja (a 9. ellenőrzés E4 tétele)."""
        nyitok = [rel for rel in kozos.kodfajlok('bemenet') if "_tabla('B04'" in kozos.forras(rel)]
        self.assertEqual([r.replace('\\', '/') for r in nyitok], ['bemenet/dontes.py'])

    def test_a_kapcsolodo_kapu_megfogja_az_ismetlodo_part(self):
        h = modell('HAMART-001', kapcsolodo=True)
        with self.assertRaises(KS.KapuHiba):
            KS.kapu_kapcsolodo(dataclasses.replace(h, sorok=h.sorok + h.sorok,
                                                   motivumok=((h.sorok[0].masik, 2),)))


class Iro(unittest.TestCase):
    def test_a_link_jelolo_csak_motivumot_es_ismert_nezetet_fogad(self):
        from lapgen.megjelenites.md.iro import lap_link_zar
        from lapgen.szoveg import SzovegHiba
        with self.assertRaises(SzovegHiba):
            lap_link_zar('ISTENTISZT-001', 'TUDOMANYOS')
        with self.assertRaises(SzovegHiba):
            lap_link_zar(MotivumId('ISTENTISZT-001'), 'masik')
        iro = Lapiro()
        iro.sor(lap_link_zar(MotivumId('ISTENTISZT-001'), 'TUDOMANYOS'))
        self.assertEqual(iro.kesz()[0].szoveg, '](ISTENTISZT-001_TUDOMANYOS.md)')


class UresTablaKereszthiv(unittest.TestCase):
    """Z13, O94 (D55 13.): üres kapcsolattáblánál a 7. szakasz ugyanazt a párszámot látja, mint a 6. szakasz
    Minősítése (egy mennyiség, egy hely), és ha van pár, a 6. szakaszra utal; az Alátámasztás nem készül."""

    def test_a_teremt_parszama_a_minositesevel_egyezik(self):
        from lapgen.szamitas import kereszthiv as KH
        m = modell('TEREMT-001')
        self.assertEqual(m.n, 0)
        self.assertEqual(m.kereszthiv_parok, len(KH.szamit(_Korny('TEREMT-001')).minosites.parok))
        self.assertGreater(m.kereszthiv_parok, 0)

    def test_az_ures_ag_mondata(self):
        m = modell('TEREMT-001')
        self.assertIn('a 6. szakasz sorolja fel', szoveg(MD.olvasoi(ny(), m, 6)))
        self.assertNotIn('kereszthivatkoz', szoveg(MD.olvasoi(ny(), dataclasses.replace(m, kereszthiv_parok=0), 6)))


if __name__ == '__main__':
    unittest.main()
