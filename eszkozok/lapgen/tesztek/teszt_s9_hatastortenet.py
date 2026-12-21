"""A „9. Hatástörténet: ókori fordítások és értelmezők” szakasz (S7): a modell számai a valós adaton, a szakasz
bájtra a HAMART-001 mai lapjával, a szópár (GK-SZOPAR), a rokon nyelvi tábla hiánymondata (GK-A6) és a forrás-állapot
mondatai (GK-28: Targum, Peshitta).

A HAMART-001 mai lapjának 9. szakasza: hat lánc-szó (a több versben álló ötből a Targum 3, a Vulgata 2, a LXX 4 szót
ad vissza minden versben egy szóval), egy betoldás (1Móz 8:21, a Targum); két görög szócsalád (egy egyezik); hat
helyen tíz tanú, köztük a Glossa Ordinaria.

A `teszt_f194_szopar.py` esetei az új generátoron (GK-SZOPAR): `SzoparLanc` — itt (`Szopar`); `Szoparkapu` — a
`teszt_lxx.py` `test_lxx_egyezes_kapu` tesztje (a szópáros motívumon minden tag a teljes versszámot mondja);
`TobbLemma` — itt (`test_tobb_lemmas_tarsitas`); `PontozatlanRokonAlak` (a táblarész) — a `teszt_szocikkek.py`
`test_istentiszt_szopar_ut` tesztje; `SzoparJegyzet` — a 2. tábla jegyzete a szópáros lapon, a `teszt_elofordulas.py`
jegyzet-tesztjei; a régi lapszöveg-kapuk esetei (`PontozatlanRokonAlak` kapurésze, `Szabaly42Cimke`, `NyersJelKapu`,
`MintaKapu`) az `olvasoi_kapu.py`-t és az `ellenoriz.py`-t mérik, a `teszt_f194_szopar.py`-ban maradnak; a 218c
(F241.3) óta ezek a kapuk a szakaszt a lapmodell azonosítójával nevezik meg (`lapgen/lapszakasz.py`).
"""
import datetime
import os
import unittest

import kozos
from lapgen import bemenet, fo, konfig
from lapgen.bemenet import elofordulas as elofordulas_be
from lapgen.bemenet import hatastortenet as HB
from lapgen.bemenet import lxx as lxx_be
from lapgen.bemenet import nyelvi_hatter as nyelvi_hatter_be
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.szoveg import SablonHiba
from lapgen.ertekek import ForrasAllapot, TanuForras
from lapgen.megjelenites.md import hatastortenet as MD
from lapgen.megjelenites.md.iro import MEGJEGYZES
from lapgen.szamitas import hatastortenet as HS
from lapgen.szamitas import nyelvi_hatter as nyelvi_hatter_sz
from lapgen.szamitas import szocikkek as szocikkek_sz
from lapgen.szamitas.szotari_tipusok import Szo
from lapgen.szoveg import MotivumId, Strong, kiiras

import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_MODELL, _LAP = {}, {}
_DATUM = datetime.date(2026, 11, 13)
HAMART, ISTENTISZT = 'HAMART-001', 'ISTENTISZT-001'


class _Korny:
    def __init__(self, azonosito):
        self.b, self.motivum, self.mod = bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito), fo.Mod.MUNKA


def modell(azonosito):
    if azonosito not in _MODELL:
        _MODELL[azonosito] = HS.szamit(_Korny(azonosito))
    return _MODELL[azonosito]


def ny():
    return bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))


def szoveg(lathato):
    return kiiras(lathato).szoveg


def lathato(sor):
    return ''.join(sor.szoveg[k:v] for k, v, f in sor.tartomanyok if f != MEGJEGYZES)


def szakasz_sorai(azonosito):
    """A kész lap 9. szakaszának sorai (a 9. címsortól a következő szakaszig, illetve a nézet végéig)."""
    if azonosito not in _LAP:
        lap = kozos.lap_keszit(azonosito, _DATUM).nezetek[konfig.NEZET_TUDOMANYOS]
        eleje = next(i for i, s in enumerate(lap) if s.szoveg.startswith('## ') and 'Hatástörténet' in s.szoveg)
        vege = next((i for i in range(eleje + 1, len(lap)) if lap[i].szoveg.startswith('## ')), len(lap))
        _LAP[azonosito] = lap[eleje:vege]
    return _LAP[azonosito]


class Szamok(unittest.TestCase):
    def test_hamart_oszovetsegi_tabla(self):
        o = modell(HAMART).osz
        self.assertFalse(o.szopar)
        self.assertEqual(o.teljes, (3, 2, 4))
        self.assertEqual([s.szo.strong.kod for s in o.sorok], ['H0779', 'H6093', 'H0127', 'H2403', 'H7843', 'H2555'])
        self.assertEqual([s.strong.kod for s in o.egyverses], ['H2403'])
        self.assertEqual((o.mag_hely.konyv, o.mag_elso, o.mag_utolso), ('1Móz', 3, 9))
        self.assertEqual([(b.hely.kod, b.betoldok) for b in o.betoldasok], [('1Móz 8:21', (HS.Forditas.TARGUM,))])
        # az iccávón Targum-cellája: minden versben más szó; a sáchat Vulgata-cellája: a versek egy részében
        self.assertIs(o.sorok[1].cellak[0].fajta, HS.CellaFajta.KULONBOZO)
        sachat = o.sorok[4].cellak[1]
        self.assertEqual((sachat.fajta, sachat.n, sachat.nn, sachat.mind_mas_szo), (HS.CellaFajta.RESZ, 2, 6, True))

    def test_hamart_lxx_alapvonal(self):
        """A LXX-mondatok számai jelentésszűrő nélkül (D55 O100, integrátori döntés 2026-12-01; a régi lap szűrt
        számai zárójelben): árar 40/48 (39/47; a szócsalád), adámá 188/197 (87/89), chattát 252/266, chámász 26/56
        (22/52; gyakori); az iccávón a láncon kívül nem fordul elő; a sáchat egy versben más szót kap."""
        lxx = [s.mondatok[-1].lxx for s in modell(HAMART).osz.sorok]
        alap = [(m.alapvonal.talalat, m.alapvonal.nn, m.alapvonal.sav, m.szocsalad) if m.alapvonal else m.fajta
                for m in lxx]
        self.assertEqual(alap, [(40, 48, HS.Sav.SZOKASOS, True), HS.LxxFajta.NEM_MERHETO,
                                (188, 197, HS.Sav.SZOKASOS, False), (252, 266, HS.Sav.SZOKASOS, False),
                                HS.LxxFajta.ELTERES, (26, 56, HS.Sav.GYAKORI, False)])

    def test_hamart_lxx_tocsalad_tagok(self):
        """F241-KI16.6 LXX-TOCSALAD (DT-F241ki166a, a szerkesztő: „Igen, mindhárom”): a szám a tőcsaládé, a mondat a
        szócsaládot mondja, a tagokkal versszámuk szerint (chattát: ἁμαρτία 243, ἁμαρτάνω 31, ἁμάρτημα 11; chámász: ἀδικία
        13, ἄδικος 11, ἀδικέω 2, ἀδίκημα 1); ha a láncon kívüli tőcsalád csak a cella saját szava (adámá: γῆ), a régi,
        igaz „ez a szó áll” mondat marad."""
        import unicodedata
        n = ny()
        lxx = [s.mondatok[-1].lxx for s in modell(HAMART).osz.sorok]
        mondatok = [szoveg(MD._mondat(n, m)) for m in lxx if m.alapvonal]
        nfc = [unicodedata.normalize('NFC', x) for x in mondatok]
        self.assertIn(unicodedata.normalize('NFC', 'Septuaginta: a vizsgált verseken kívüli 266 versből 252 versben (95%) '
                      'áll e szó szócsaládja (ἁμαρτία, ἁμαρτάνω, ἁμάρτημα); ez a szokásos fordítás, ezért itt nem jelez '
                      'különleges szóválasztást.'), nfc)
        self.assertIn(unicodedata.normalize('NFC', 'Septuaginta: a vizsgált verseken kívüli 56 versből 26 versben (46%) '
                      'áll e szó szócsaládja (ἀδικία, ἄδικος, ἀδικέω, ἀδίκημα); gyakori, de nem kizárólagos fordítás.'), nfc)
        self.assertIn('197 versből 188 versben (95%) is ez a szó áll', ' '.join(nfc))
        self.assertNotIn('252 versben (95%) is ez a szó áll', ' '.join(nfc))
        self.assertNotIn('26 versben (46%) is ez a szó áll', ' '.join(nfc))


    def test_hamart_ujszovetsegi_tabla_es_tanuk(self):
        u = modell(HAMART).usz
        self.assertEqual([r.mit for r in u.sorok], [HS.UszMit.RESZBEN, HS.UszMit.EGYEZO])
        self.assertEqual(u.egyezo, 1)
        self.assertEqual([t.kod for t in u.tematikus], ['Jel 22:3'])
        self.assertTrue(u.sorok[0].csaladon_belul)
        self.assertEqual([len(r.valtozatok) for r in u.sorok], [1, 0])
        self.assertIs(u.peshitta, ForrasAllapot.NEM_VIZSGALT)
        t = modell(HAMART).tanuk
        self.assertEqual((len(t.sorok), t.helyek, t.glossa), (10, 6, True))
        self.assertEqual(sum(1 for x in t.sorok if x.forras is TanuForras.CHAIN_LINEAGE), 4)

    def test_a_bevezeto_a_szo_nelkuli_kapcsolatfajta_szerint(self):
        """DT1028 (F241r): ha a szó nélküli újszövetségi helyek közt nem tematikus kapcsolat is van (MENNY-001:
        hivatkozás, idézet, formula), a bevezető a `.szo_nelkul` mondat, mind a szó nélküli helyekkel; csak tematikus
        hellyel a `.tematikus` marad (a HAMART-001 lapja nem változik)."""
        import dataclasses
        from lapgen.megjelenites.md.iro import Lapiro
        from lapgen.szoveg import Igehely

        def bevezeto(u):
            iro = Lapiro()
            MD._usz(iro, ny(), u)
            return [lathato(s) for s in iro.kesz() if 'görög szavak állnak' in lathato(s)]

        u = modell(HAMART).usz
        self.assertEqual([h.kod for h in u.szo_nelkul], ['Jel 22:3'])
        (tem,) = bevezeto(u)
        # DT-F280b (F280.19, 1.7): „kivéve, ahol a kapcsolat tematikus, e szavak nélkül: Jel 22:3.”
        self.assertIn('kivéve, ahol a kapcsolat tematikus, e szavak nélkül: Jel 22:3.', tem)
        (szn,) = bevezeto(dataclasses.replace(u, szo_nelkul=(Igehely('Mt 5:3'), Igehely('Jel 22:3'))))
        self.assertIn('kivéve, ahol a kapcsolat a motívum jellegzetes szava nélküli, e szavak nélkül: Mt 5:3, Jel 22:3.', szn)
        self.assertEqual(tem.split(' nélkül: Jel 22:3. ', 1)[1], szn.split(' nélkül: Mt 5:3, Jel 22:3. ', 1)[1])

    def test_egy_szocsaladnal_a_harom_ag_egyelemu_zaro_mondatot_ad(self):
        """DT-F241usz: n == 1 esetén a szópáros, a tematikus és a szó nélküli ág a `.egy` (e = 1) / `.egy.elter`
        (e = 0) mondatot adja: nincs „száma 1”, „közülük”, „egyiknél sem”; n == 2 változatlan."""
        import dataclasses
        from lapgen.megjelenites.md.iro import Lapiro
        from lapgen.szoveg import Igehely

        def bevezeto(u):
            iro = Lapiro()
            MD._usz(iro, ny(), u)
            (m,) = [lathato(s) for s in iro.kesz() if 'A motívum újszövetségi helyein' in lathato(s)]
            return m

        u = modell(HAMART).usz
        egy = 'A vizsgált görög szócsaládnál a Vulgata mindkét szövetségben ugyanazt a latin szócsaládot használja.'
        elter = ('A vizsgált görög szócsaládnál a Vulgata nem használja mindkét szövetségben mindenütt ugyanazt a '
                 'latin szócsaládot.')
        ujsz = dataclasses.replace(u, tematikus=(), szo_nelkul=(Igehely('Mt 5:3'),))
        ag = {'tematikus': u,
              'szo_nelkul': ujsz,
              'szopar': dataclasses.replace(u, szopar=True, mag_hely=None, tematikus=(), szo_nelkul=())}
        for nev, alap in ag.items():
            for e, zaro in ((1, egy), (0, elter)):
                with self.subTest(ag=nev, e=e):
                    m = bevezeto(dataclasses.replace(alap, sorok=alap.sorok[:1], egyezo=e))
                    self.assertIn(zaro, m)
                    for tilos in ('száma 1', 'egyiknél sem', 'közülük'):
                        self.assertNotIn(tilos, m)
            with self.subTest(ag=nev, n=2):
                m = bevezeto(dataclasses.replace(alap, sorok=alap.sorok[:2], egyezo=1))
                self.assertIn('A vizsgált görög szócsaládok száma 2; közülük 1 esetében', m)


# A korábbi `Regresszio.test_a_hamart_kilencedik_szakasza_bajtra_a_mai_lap` törölve (az integrátor, 2026-12-01): a régi
# laphoz mért tartalmi összevetés a visszaesés-kapué (#863, három lap; az egész lapot méri, a 9. szakaszt is); a
# generált lap bájt-őre a hash-mérce, a 218c végén frissül. A 9. szakasz számait a `Szamok` tesztjei őrzik.


class Szopar(unittest.TestCase):
    """GK-SZOPAR (DT833; a spec 6.3 feltételei): tisztán szópáros motívumon (van `H…+H…` hordozó elem, és nincs egyes
    szavas héber) (1) a 9. szakasz ószövetségi táblája nem üres; (2) a lánc-szó a formula igéje (a pár első tagja);
    (3) a versek a motívum saját ószövetségi versei, Peshat-mag nélkül; (4) a bevezető kimondja, hogy a táblázat a
    formula igéjét követi; (5) az ellenőrzött, alak nélküli LXX-sor „nincs megfelelő szó”; (6) az LXX-egyezés kapuja a
    szópár-feltételt használja; (7) a HAMART-001 szakasza változatlan (`Regresszio`); (8) a régi `SzoparLanc`
    esetei."""

    class _Sor:
        def __init__(self, elem):
            self.gerinc_elem = type('E', (), {'ertek': elem})()

    def test_szopar_felismeres(self):
        sorok = [self._Sor('H7121+H8034'), self._Sor('G1941')]
        self.assertTrue(elofordulas_be.szopar_motivum(sorok))
        # az egyes szavas lánc melletti szópár nem teszi szópárossá (HAMART-001: málé + chámász)
        self.assertFalse(elofordulas_be.szopar_motivum(sorok + [self._Sor('H2555')]))
        self.assertFalse(elofordulas_be.szopar_motivum([self._Sor('H0779')]))

    def test_istentiszt_lanc(self):
        f = szocikkek_sz.forrasok(bemenet.Bemenet(kozos.GYOKER), MotivumId(ISTENTISZT))
        self.assertTrue(elofordulas_be.szopar_motivum(f.sorok))
        lanc = nyelvi_hatter_sz.lanc_szavak(f, MotivumId(ISTENTISZT))
        self.assertEqual([g.kod for g, _v in lanc], ['H7121'])
        versek = lanc[0][1]
        self.assertEqual(len(versek), 16)
        self.assertEqual(versek[0].kod, '1Móz 4:26')
        self.assertFalse([v for v in versek if f.konyvek.ujszovetsegi(v.konyv)])
        o = modell(ISTENTISZT).osz
        self.assertTrue(o.szopar)
        self.assertEqual((o.sorok[0].szo.strong.kod, o.par.strong.kod), ('H7121', 'H8034'))

    def test_hamart_lanc_nem_szopar(self):
        f = szocikkek_sz.forrasok(bemenet.Bemenet(kozos.GYOKER), MotivumId(HAMART))
        self.assertFalse(elofordulas_be.szopar_motivum(f.sorok))
        self.assertFalse(modell(HAMART).osz.szopar)

    def test_a_szakasz_szovege(self):
        sorok = [lathato(s) for s in szakasz_sorai(ISTENTISZT)]
        bevezeto = next(s for s in sorok if s.startswith('A táblázat azt mutatja, hogyan adja vissza'))
        self.assertIn('a táblázat a formula igéjét követi', bevezeto)
        self.assertIn('(16 vers)', bevezeto)
        tabla = next(s for s in sorok if s.startswith('| קָרָא'))
        self.assertTrue(tabla.endswith('| Septuaginta: egy versben nincs megfelelő szó. |'))   # s9.lxx.elteres
        self.assertFalse([s for s in sorok if 'Genezis' in s])

    def test_az_lxx_kapu_a_szo_sajat_versszamat_hasznalja(self):
        """F270: a GK-04 a szópár-feltétel helyett a szó saját versszámát méri (HF13/HF14/HF33)."""
        import inspect
        from lapgen.szamitas import lxx as lxx_sz
        self.assertIn('osszevetes_modell.szo_versek', inspect.getsource(lxx_sz.hid))
        self.assertNotIn('szopar_motivum', inspect.getsource(lxx_sz.hid))

    def test_tobb_lemmas_tarsitas(self):
        """A régi `TobbLemma`: a több lemmás társítás (1Kir 18:24: βοάω · ἐπικαλέω) minden lemmája külön számít."""
        b = bemenet.Bemenet(kozos.GYOKER)
        t = lxx_be.Tarsitas(b.forrasszoveg('B38', 'lemma', 'βοάω · ἐπικαλέω', '1Kir 18:24'),
                            b.forrasszoveg('B38', 'kiejtes', 'boaó · epikaleó', '1Kir 18:24'))
        self.assertEqual(t.lemmak(), ['βοαω', 'επικαλεω'])


class RokonNyelviTabla(unittest.TestCase):
    def test_gk_a6_rokon_nyelvi_tabla(self):
        """GK-A6: „a kinyerés még nem történt meg” pontosan azoknál a lánc-szavaknál áll, amelyeknek nincs
        BDB-soruk a visszhang-táblában, és a rokon írások lekérdezése sem futott rájuk; a lekérdezett, sor nélküli
        szónál a „nincs rokon nyelvi alak” mondat áll."""
        for azonosito in kozos.MINTALAPOK:
            b = bemenet.Bemenet(kozos.GYOKER)
            motivum = MotivumId(azonosito)
            f = szocikkek_sz.forrasok(b, motivum)
            from lapgen.bemenet import gerinc as gerinc_be
            rokon = nyelvi_hatter_sz._rokon(f, motivum, gerinc_be.gerinc(b))
            van_sora = {r.strong for r in nyelvi_hatter_be.b38_visszhang(b, motivum).rokon}
            lekerdezve = nyelvi_hatter_be.b24_rokon_irasok(b)
            for r in rokon:
                vart = r.szo.strong not in van_sora and r.szo.strong.kod not in lekerdezve
                self.assertEqual(r.hiany is nyelvi_hatter_sz.Hiany.NINCS_KINYERES, vart, (azonosito, r.szo.strong))
                if r.szo.strong not in van_sora and not vart:
                    self.assertIs(r.hiany, nyelvi_hatter_sz.Hiany.NINCS_SOR)


class ForrasAllapotMondat(unittest.TestCase):
    """GK-28 (T7), a szelet része: a Targum- és a Peshitta-mondat a jegyzék `allapot` mezőjéből és az adat tényleges
    állapotából. (A Chain Lineage- és a közel-keleti mondat a Kolofoné: S8; a SECE-mondat az S3-é.)"""

    def test_a_targum_hiany_a_forras_lefedettsegebol(self):
        """A Targum-forrás a Zsoltárokat nem fedi: a három Zsoltár-vers „nincs Targum-forrás”, nem „nincs
        megfelelő szó”; a kódba írt Mózes-könyv lista mondata egyik lapon sem áll."""
        b = bemenet.Bemenet(kozos.GYOKER)
        targum = HB.b64_targum(b)
        self.assertIs(targum.allapot, ForrasAllapot.RESZLEGES)
        cella = modell(ISTENTISZT).osz.sorok[0].cellak[0]
        self.assertEqual([v.kod for v in cella.targum_kivul], ['Zsolt 116:4', 'Zsolt 116:13', 'Zsolt 116:17'])
        self.assertTrue(all(not targum.fedi(v) for v in cella.targum_kivul))
        self.assertFalse([e for e in cella.versek if e.hely in cella.targum_kivul])
        for azonosito in kozos.MINTALAPOK:
            self.assertFalse([s for s in szakasz_sorai(azonosito) if 'Mózes-könyveket' in s.szoveg])

    def test_a_targum_allapota_es_az_adat_ellentmondasa_bukas(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        b.jegyzek_sor('B64').allapot = 'aktiv'
        with self.assertRaises(BemenetHiba):
            HB.b64_targum(b)
        b = bemenet.Bemenet(kozos.GYOKER)
        b.jegyzek_sor('B64').allapot = 'nem_vizsgalt'
        with self.assertRaises(BemenetHiba):
            HB.b64_targum(b)

    def test_a_targum_kulcs_kapuja(self):
        """A lefedettség csak ismert ószövetségi „könyv fejezet:vers” kulcsokból állapítható meg; idegen kulcs és üres
        forrás BUKÁS (különben minden Targum-cella hamisan „nincs Targum-forrás” lenne)."""
        from lapgen.bemenet.jegyzek import Tabla
        for sorok in ([('Psalms 1:1',)], [('Mt 1:1',)], []):
            b = bemenet.Bemenet(kozos.GYOKER)
            eredeti = b._tabla

            def tabla(b_id, _s=sorok, _e=eredeti, **kw):
                return Tabla(('igehely',), _s) if b_id == 'B64' else _e(b_id, **kw)
            b._tabla = tabla
            with self.assertRaises(BemenetHiba, msg=repr(sorok)):
                HB.b64_targum(b)

    def test_a_nem_fedett_versre_allo_targum_sor_bukas(self):
        """Ha a Targum-forrás nem fedi a verset, de ellenőrzött, alakos Targum-sor áll rá, az adat ellentmond: BUKÁS
        (a sor nem rejtőzhet el a „nincs Targum-forrás” mondat mögött). A lefedés itt a Mózes-könyveket nem
        tartalmazza; a HAMART-001 láncversei mind az 1Mózesben állnak."""
        eredeti = HS.ht_be.b64_targum
        HS.ht_be.b64_targum = lambda b: HB.TargumLefedes(ForrasAllapot.RESZLEGES, frozenset({'Ézs'}))
        try:
            with self.assertRaises(BemenetHiba):
                HS.szamit(_Korny(HAMART))
        finally:
            HS.ht_be.b64_targum = eredeti

    def test_szopar_tematikus_hellyel_kapuhiba(self):
        """A szópáros újszövetségi bevezető a tematikus helyek kimaradását nem tudja kimondani: kimondott hiba, nem
        néma hiány (GK-06)."""
        from lapgen.megjelenites.md.iro import Lapiro
        from lapgen.szamitas.vizsgalat import KapuHiba
        from lapgen.szoveg import Igehely
        u = HS.UszTabla(szopar=True, mag_hely=None, tematikus=(Igehely('Jel 22:3'),), sorok=(), egyezo=0,
                        peshitta=ForrasAllapot.NEM_VIZSGALT)
        with self.assertRaises(KapuHiba):
            MD._usz(Lapiro(), ny(), u)

    def test_a_tanu_koranak_belso_resze(self):
        """A tanú korának látható része a mező eleje; a belső rész csak „ (HCF: <év>)” alakú lehet."""
        self.assertEqual(HB._KOR_RX.match('4. sz. (HCF: 373)').group('kor'), '4. sz.')
        self.assertEqual(HB._KOR_RX.match('7. sz.').group('kor'), '7. sz.')
        self.assertEqual(HB._KOR_RX.match('').group('kor'), '')
        self.assertIsNone(HB._KOR_RX.match('4. sz. (HCF 373)'))

    def test_a_peshitta_mondat_az_allapotbol(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        self.assertIs(HB.b73_peshitta(b), ForrasAllapot.NEM_VIZSGALT)
        for azonosito in kozos.MINTALAPOK:
            sorok = [s.szoveg for s in szakasz_sorai(azonosito)]
            self.assertEqual(sum(1 for s in sorok if 'A szír fordítás (Peshitta) nem vizsgált' in s), 1, azonosito)
        # a forrás megvan, a jegyzék „nem vizsgált”-at mond: elavult jegyzék, BUKÁS
        b = bemenet.Bemenet(kozos.GYOKER)
        b._utvonalak = lambda b_id, motivum=None: ['konkordancia/Peshitta.tsv']
        b._van = lambda b_id, motivum=None: True
        with self.assertRaises(BemenetHiba):
            HB.b73_peshitta(b)
        # aktív állapotnál a szakasz a szír fordítást még nem olvassa: kimondott hiba, nem néma mondat
        b = bemenet.Bemenet(kozos.GYOKER)
        b.jegyzek_sor('B73').allapot = 'aktiv'
        with self.assertRaises(BemenetHiba):
            HB.b73_peshitta(b)


class TanuForrasMondat(unittest.TestCase):
    """F284, 4.7: a tábla alatti forrásmondat csak a „Forrás” oszlopban ténylegesen álló forrásokat nevezi meg; egy
    forrásnál „forrása”, többnél „forrásai”; a verslánc-mondat csak a Chain Lineage Browser mellett áll."""

    @staticmethod
    def _sorok(*forrasok):
        return [type('T', (), {'forras': f})() for f in forrasok]

    def _lab(self, *forrasok):
        return szoveg(MD._tanu_lab(ny(), self._sorok(*forrasok)))

    def test_egy_forras_verslanc_nelkul(self):
        self.assertEqual(self._lab(TanuForras.HCF, TanuForras.HCF),
                         '*A tanúk forrása: a HistoricalChristianFaith kommentár-adatbázis. Az összefoglaló mondat a '
                         'forrásszövegen ellenőrizve áll a táblázatban. A tanúk szövegét a szócikk nem idézi.*')

    def test_tobb_forras_verslanccal(self):
        lab = self._lab(TanuForras.HCF, TanuForras.GLOSSA, TanuForras.CHAIN_LINEAGE)
        self.assertTrue(lab.startswith('*A tanúk forrásai: a HistoricalChristianFaith kommentár-adatbázis, a Glossa '
                                       'Ordinaria jegyzetei és a Chain Lineage Browser. '), lab)
        self.assertIn('a versláncok adata (szerző, mű, század, nyelv, az együtt idézett versek) a lekérdezés '
                      'megismétlésével ellenőrizve. A tanúk szövegét a szócikk nem idézi. A Chain Lineage Browser '
                      'bibliai hivatkozásai a BiblIndexből valók', lab)
        self.assertNotIn('Sefaria', lab)

    def test_a_sefaria_a_masodik(self):
        lab = self._lab(TanuForras.CHAIN_LINEAGE, TanuForras.GLOSSA, TanuForras.SEFARIA, TanuForras.HCF)
        self.assertIn('a HistoricalChristianFaith kommentár-adatbázis, a Sefaria, a Glossa Ordinaria jegyzetei és a '
                      'Chain Lineage Browser.', lab)

    def test_a_ket_jovahagyatlan_kombinacio_megall(self):
        """Egy forrás verslánccal (csak a Chain Lineage Browser) és több forrás verslánc nélkül: a mondat a mintaívben
        nincs, a generátor egyértelmű hibával megáll (1. ellenőrzés 5.)."""
        from lapgen.szamitas.vizsgalat import KapuHiba
        for forrasok in ((TanuForras.CHAIN_LINEAGE,), (TanuForras.HCF, TanuForras.SEFARIA),
                         (TanuForras.HCF, TanuForras.GLOSSA)):
            with self.assertRaises(KapuHiba) as hiba:
                self._lab(*forrasok)
            self.assertIn('a mintaívben nincs', str(hiba.exception))
            self.assertIn('a szerkesztő elé megy', str(hiba.exception))

    def test_a_jovahagyatlan_sablonsorok_nincsenek_a_tablaban(self):
        ny_ = ny()
        for kulcs in ('s9.tanu.lab', 's9.tanu.lab.verslanc.egy'):
            self.assertFalse(ny_.s.van(kulcs), kulcs)

    def test_a_harom_lap_jovahagyott_alakban_all(self):
        for azonosito in ('TEREMT-001', HAMART, ISTENTISZT):
            sorok = [lathato(s) for s in szakasz_sorai(azonosito) if '*A tanúk forrás' in lathato(s)]
            self.assertEqual(len(sorok), 1, azonosito)


class UresTanutabla(unittest.TestCase):
    """1. ellenőrzés 6.: üres tanútáblánál nincs forrásmondat és nincs kettős üres sor."""

    def test_nincs_kettos_ures_sor(self):
        from types import SimpleNamespace
        from lapgen.megjelenites.md.iro import Lapiro
        iro = Lapiro()
        MD._tanuk(iro, ny(), SimpleNamespace(sorok=(), glossa=False, helyek=0))
        sorok = [s.szoveg for s in iro.kesz()]
        self.assertFalse(any('A tanúk forrás' in x for x in sorok), sorok)
        for elozo, kovetkezo in zip(sorok, sorok[1:]):
            self.assertFalse(elozo == '' and kovetkezo == '', sorok)
        self.assertEqual(sorok[-1], '')


class Mondatok(unittest.TestCase):
    """A „Mit mutat” cella mondatai, a két mintalapon nem álló ágakkal együtt (a régi `_egyesites_mondat`,
    `_visszhang_mondat_lxx`)."""

    @staticmethod
    def _szo(kod, kiejtes):
        b = bemenet.Bemenet(kozos.GYOKER)
        from lapgen.szoveg import idezet
        return Szo(Strong(kod), None, idezet(b.forrasszoveg('B12', 'kiejtes', kiejtes, kod)))

    def test_egyesites_agai(self):
        n = ny()
        a, b = self._szo('H0779', 'árar'), self._szo('H7043', 'kálal')
        vart = {
            HS.EgyesitesFajta.NEM_MERHETO_FORRAS: 'A Targum az itt vizsgált versekben mindkét héber szót (árar és kálal) ugyanazzal a '
                                                  'szóval adja vissza; hogy máshol is így fordítja-e, ebből a forrásból '
                                                  'nem mérhető.',
            # s9.egy.* (a szerkesztő, 2026-11-25, sablon_dontes_v2)
            HS.EgyesitesFajta.NEM_MERHETO: 'A Targum mindkét héber szót (árar és kálal) ugyanazzal a szócsaláddal adja '
                                           'vissza; az összevetett verseken kívül ez itt nem mérhető.',
            HS.EgyesitesFajta.SZOKASOS: 'A Targum mindkét héber szót (árar és kálal) ugyanazzal a szócsaláddal adja '
                                        'vissza; ez az összevetett verseken kívül is gyakori (árar 85%, kálal 90%).',
            HS.EgyesitesFajta.RITKA: '**A Targum mindkét héber szót (árar és kálal) ugyanazzal a szócsaláddal adja '
                                     'vissza, az összevetett verseken kívül viszont ritkán (árar 85%, kálal 90%): itt '
                                     'sajátos szóválasztás figyelhető meg.**',
            HS.EgyesitesFajta.GYAKORI: 'A Targum mindkét héber szót (árar és kálal) ugyanazzal a szócsaláddal adja '
                                       'vissza; az összevetett verseken kívül is gyakran, de nem mindig így fordít '
                                       '(árar 85%, kálal 90%).'}
        for fajta, mondat in vart.items():
            m = HS.Egyesites((HS.Forditas.TARGUM,), fajta, (a, b), True, (85, 90))
            self.assertEqual(szoveg(MD._mondat(n, m)), mondat)
        tv = HS.Egyesites((HS.Forditas.TARGUM, HS.Forditas.VULGATA), HS.EgyesitesFajta.NEM_MERHETO_FORRAS, (a, b),
                          False, ())
        self.assertTrue(szoveg(MD._mondat(n, tv)).startswith('A Targum és a Vulgata az itt vizsgált versekben'))
        self.assertEqual(szoveg(MD._mondat(n, HS.Utalas(a))), 'L. az árar sorát.')

    def test_lxx_mondat_agai(self):
        n = ny()
        m = HS.LxxMondat(HS.LxxFajta.ELTERES, None, 2, 1, 3, None, False)
        # s9.lxx.* (a szerkesztő, 2026-11-25, sablon_dontes_v2)
        self.assertEqual(szoveg(MD._mondat(n, m)), 'Septuaginta: 2 versben más szó; egy versben nincs megfelelő szó; '
                                                   '3 vershez itt nincs ellenőrzött adat.')
        m = HS.LxxMondat(HS.LxxFajta.NINCS_ADAT, HS.Hiany.NINCS_KINYERES, 0, 0, 0, None, False)
        self.assertEqual(szoveg(MD._mondat(n, m)), 'A Septuaginta esetében itt nincs megállapítva a megfelelő.')
        m = HS.LxxMondat(HS.LxxFajta.ALAPVONAL, None, 0, 0, 0, HS.Alapvonal(HS.Sav.RITKA, 20, 10, 2), True)
        self.assertEqual(szoveg(MD._mondat(n, m)), '**Septuaginta: a vizsgált verseken kívüli 10 versből csak 2 '
                                                   'versben (20%) áll ez a szó; itt tehát a máshol szokásostól eltérő '
                                                   'szóválasztás figyelhető meg.**')
        # a ritka sáv tőcsalád-mondata nincs jóváhagyva (a kapitány, 2026-12-21): SablonHiba, nem csendes alak
        m = HS.LxxMondat(HS.LxxFajta.ALAPVONAL, None, 0, 0, 0,
                         HS.Alapvonal(HS.Sav.RITKA, 20, 10, 2, (('x', 'x'),)), True)
        with self.assertRaises(SablonHiba):
            MD._mondat(n, m)


class MuCimRomaiSzam(unittest.TestCase):
    """Code-review 6. (F241.Z16): a csupa nagybetűs cím szokásos címírásra vált, a római szám marad."""

    def test_romai_szam_marad(self):
        from lapgen.bemenet.hatastortenet import _mu_olvasoi
        self.assertEqual(_mu_olvasoi('HOMILIES ON GENESIS II', None), 'Homilies on Genesis II')
        self.assertEqual(_mu_olvasoi('THE CITY OF GOD, BOOK XI.', None), 'The City of God, Book XI.')
        self.assertEqual(_mu_olvasoi('MIX OF THINGS', None), 'Mix of Things')


if __name__ == '__main__':
    unittest.main(verbosity=1)
