"""A „4. Szótári háttér” szakasz tesztjei (F218.6, S3): a váz, az áttekintő tábla és az egyszerű pontok.

GK-15 (fordítás-állapot), GK-16 (egy glossza-út), a szótári pontok rendje a táblából, a Septuaginta-megfelelő
egy mércéje, a nagy bemenetek naplózása, a regresszió részleges módja.
"""
import sys
import dataclasses
import re
import unittest

import kozos
from lapgen import bemenet, fo, konfig, regresszio
from lapgen.bemenet import motivum as motivum_be
from lapgen.bemenet import szavak as szavak_be
from lapgen.bemenet import szotari as szotari_be
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.megjelenites.md import szocikkek as md_szocikkek
from lapgen.szamitas import szocikkek as sz
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import MotivumId, Strong, kiiras, prov

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_MODELLEK = {}


def modell(azonosito, mod=fo.Mod.MUNKA):
    """A szakasz lapmodellje a valós adaton (motívumonként és módonként egyszer számolva)."""
    if (azonosito, mod) not in _MODELLEK:
        b = bemenet.Bemenet(kozos.GYOKER)
        _MODELLEK[(azonosito, mod)] = (sz.szamit(fo.Kornyezet(b, MotivumId(azonosito), mod)), b)
    return _MODELLEK[(azonosito, mod)]


def szoveg(lathato):
    return kiiras(lathato).szoveg


def szo_a_soron(b, sor, strong):
    """Saját számlálás a K10-szabállyal (F241 D19): a sor számít, ha a `strongok`-jában a szó áll, vagy a sor valamelyik
    versében a TAHOT, görög szónál a TAGNT szerint áll (F241-KI23.26; a görög ág tételesen: `test_a_gorog_ag_helyei`)."""
    if strong in sor.strongok:
        return True
    kiejtes = szavak_be.kiejtes(b)
    return any(kiejtes.token_szam(v, strong) > 0 for v in bemenet.b07_karoli(b).versek(sor.igehely))


class Vaz(unittest.TestCase):
    def test_a_pontok_rendje_a_tablabol_jon(self):
        """A nyelvek saját pontjai és a nyelvfüggetlen pontok a szótári pontok táblájából jönnek; minden pontnak
        van olvasói neve a névtáblában, a megjelenítő pedig nem ismer a táblában nem álló pontot."""
        b = bemenet.Bemenet(kozos.GYOKER)
        szerepek = szotari_be.b52_szerepek(b)
        self.assertEqual(szerepek.nyelvi('gorog'), tuple(range(1, 11)))
        self.assertEqual(szerepek.nyelvi('heber'), tuple(range(1, 11)))
        self.assertEqual(szerepek.kozos(), (12, 13, 14))
        ny = bemenet.nyelv(b)
        for pont in szerepek.nyelvi('gorog') + szerepek.kozos():
            ny.nev(md_szocikkek.PONT_NEV_TIPUS, pont)
        self.assertLessEqual(set(md_szocikkek._PONTOK), set(szerepek.nyelvi('gorog')) | set(szerepek.kozos()))
        self.assertNotIn(konfig.PONT_VISSZHANG, szerepek.nyelvi('gorog') + szerepek.kozos())

    def test_a_szavak_a_ket_nyelv_kozott_oszlanak_meg(self):
        for azonosito in kozos.MINTALAPOK:
            m, _b = modell(azonosito)
            self.assertEqual(len(m.attekintes), len(m.szavak), azonosito)
            self.assertEqual(sum(len(resz.szavak) for resz in m.nyelvek), len(m.szavak), azonosito)
            self.assertEqual([resz.nyelv for resz in m.nyelvek], [sz.Nyelv.GOROG, sz.Nyelv.HEBER])
            sz.kapu(m)

    def test_a_helyek_szama_az_elofordulas_sorokbol(self):
        """Az áttekintő tábla „Helyek a motívumban” száma: ahány előfordulás-sorban a szó áll (saját számlálás).
        F241 D19: a sor a K10-szabállyal számít (héber szónál a sor versében a TAHOT szerint álló szó is)."""
        for azonosito in kozos.MINTALAPOK:
            m, b = modell(azonosito)
            sorok = bemenet.b03_elofordulasok(b, MotivumId(azonosito))
            for sor in m.attekintes:
                self.assertEqual(sor.helyek, sum(1 for s in sorok if szo_a_soron(b, s, sor.szo.strong)))

    def test_a_gorog_ag_helyei(self):
        """A görög szó más kulcsszó sorában, tételesen a TAGNT-ből: a két mintalapon egyetlen ilyen hely van, a κατάρα a
        Gal 3:13-ban (kétszer), az ἐπικατάρατος sorában; ezért a κατάρα helyeinek száma 1 helyett 2 (F241-KI23.26, 16. sor)."""
        ki = []
        for azonosito in kozos.MINTALAPOK:
            m, b = modell(azonosito)
            kiejtes, karoli = szavak_be.kiejtes(b), bemenet.b07_karoli(b)
            for szo in (x.szo.strong for x in m.attekintes if not x.szo.strong.heber):
                for s in bemenet.b03_elofordulasok(b, MotivumId(azonosito)):
                    if szo not in s.strongok:
                        ki += [(azonosito, szo.kod, s.igehely.kod, [t.kod for t in s.strongok], v.kod, kiejtes.token_szam(v, szo))
                               for v in karoli.versek(s.igehely) if kiejtes.token_szam(v, szo)]
        self.assertEqual(ki, [('HAMART-001', 'G2671', 'Gal 3:13-14', ['G1944'], 'Gal 3:13', 2)])
        self.assertEqual([x.helyek for x in modell('HAMART-001')[0].attekintes if x.szo.strong.kod == 'G2671'], [2])


class Glossza(unittest.TestCase):
    def test_gk16_egy_glossza_ut(self):
        """GK-16: a rövid jelentés egy függvényből jön (héber és görög szóra is), egyféle hiánnyal: az áttekintő
        tábla, a 4.1 pont és a Döntési út ugyanazt a szöveget kapja; magyar híján az angol eredeti áll, kimondott
        hiányként, és a magyar mezőbe angol szöveg nem kerül."""
        for azonosito in kozos.MINTALAPOK:
            m, b = modell(azonosito)
            rovid = motivum_be.rovid_jelentes(b)
            versek = sz._Forrasok(b, MotivumId(azonosito)).versek   # a kiírt címszó jelentése (H7451, F241-KI25.1)
            egy = {sor.szo.strong: sor.jelentes for resz in m.nyelvek for sor in resz.alapjelentes}
            for sor in m.attekintes:
                self.assertEqual(sor.jelentes, egy[sor.szo.strong])
                kozvetlen = rovid.jelentes(sor.szo.strong, versek)
                self.assertEqual(sor.jelentes.magyar is None, kozvetlen.magyar is None)
                if kozvetlen.magyar is not None:
                    self.assertEqual(szoveg(sor.jelentes.magyar), kozvetlen.magyar.ertek)
                    self.assertEqual(rovid.magyar(sor.szo.strong, versek).ertek, kozvetlen.magyar.ertek)
                    self.assertIsNone(sor.jelentes.angol)

    def test_gk16_magyar_hijan_az_angol_all_kimondott_hianykent(self):
        """Magyar rövid jelentés híján a forrás angol szava áll (`angol`), a `magyar` üres; ha az sincs, mindkettő
        hiányzik. Héber és görög szóra ugyanaz a szerkezet."""
        b = bemenet.Bemenet(kozos.GYOKER)
        rovid = motivum_be.rovid_jelentes(b)
        glosszak = motivum_be.b15_heber_glosszak(b)
        angol_csak = next((s for s, (hu, en) in sorted(glosszak.items()) if not hu and en), None)
        if angol_csak is not None:
            j = rovid.jelentes(Strong(angol_csak))
            self.assertIsNone(j.magyar)
            self.assertEqual(j.angol.ertek, glosszak[angol_csak][1])
        nincs = rovid.jelentes(Strong('H9999'))
        self.assertIsNone(nincs.magyar)
        self.assertIsNone(nincs.angol)
        gorog = rovid.jelentes(Strong('G9999'))
        self.assertIsNone(gorog.magyar)
        self.assertIsNone(gorog.angol)

    def test_gk15_forditas_allapot(self):
        """GK-15 (T5): a modell tételesen listázza a hiányzó és az elavult fordítást; `kiadas` módban ilyen tétellel
        a kapu megáll, `munka` módban a lap elkészül (az angol eredeti, illetve a régi magyar szöveg jelölve áll)."""
        m, _b = modell('HAMART-001')
        jelzes = sz.ForditasJelzes(sz.ForditasFajta.HIANYZIK, prov('{} {}', 'tW_szocikkek', Strong('H0056')))
        munka = dataclasses.replace(m, kiadas=False, forditas_allapot=(jelzes,))
        self.assertIs(sz.kapu(munka), munka)
        with self.assertRaises(KapuHiba):
            sz.kapu(dataclasses.replace(m, kiadas=True, forditas_allapot=(jelzes,)))
        with self.assertRaises(KapuHiba):
            sz.kapu(dataclasses.replace(m, kiadas=True, forditas_allapot=(
                sz.ForditasJelzes(sz.ForditasFajta.ELAVULT, prov('{}', 'Thayer')),)))
        self.assertIs(sz.kapu(dataclasses.replace(m, kiadas=True, forditas_allapot=())).kiadas, True)
        kiadas, _b = modell('HAMART-001', fo.Mod.KIADAS)
        self.assertTrue(kiadas.kiadas)
        self.assertEqual(kiadas.forditas_allapot, m.forditas_allapot)

    def test_gk15_a_jeloles_a_megjelenitoben(self):
        """A hiányzó fordítás „magyar fordítása itt még nem szerepel” (a v2 szövege; korábban „fordításra vár”), az elavult „a magyar fordítás itt még nem végleges” jelölést kap; a jelölés
        sablonszöveg, a forrásszöveg változatlan."""
        m, b = modell('HAMART-001')
        ny = bemenet.nyelv(b)
        alap = m.attekintes[0].jelentes.magyar
        var = md_szocikkek.szoveg_allapottal(ny, sz.Szoveg(alap, True))
        self.assertEqual(szoveg(var), szoveg(alap) + ' *(magyar fordítása itt még nem szerepel)*')
        elavult = md_szocikkek.szoveg_allapottal(ny, sz.Szoveg(alap, False, True))
        self.assertEqual(szoveg(elavult), szoveg(alap) + ' *(a magyar fordítás itt még nem végleges)*')
        self.assertIs(md_szocikkek.szoveg_allapottal(ny, sz.Szoveg(alap, False)), alap)
        self.assertEqual(szoveg(md_szocikkek.jelentes(ny, sz.Jelentes(None, None))),
                         'Itt nem szerepel magyar rövid jelentés.')
        self.assertEqual(szoveg(md_szocikkek.jelentes(ny, sz.Jelentes(None, alap))),
                         szoveg(alap) + ' *(magyar fordítása itt még nem szerepel)*')


class SeptuagintaMegfelelo(unittest.TestCase):
    def test_egy_merce_az_attekintesben(self):
        """A héber szó Septuaginta-megfelelője a társlista első eleme; a görög szóé a motívum héber szavai közül a
        legerősebben társuló. A társulás mértéke a közös versek kétszerese osztva a két szó verseinek összegével."""
        m, b = modell('HAMART-001')
        t = sz.tarsulas(b)
        parok = szotari_be.b36_lxx_parok(b)
        versszam = szotari_be.b35_lxx_szo_versszam(b)
        for sor in m.attekintes:
            if not sor.szo.strong.heber:
                continue
            tarsak = t.tarsak(sor.szo.strong)
            if not tarsak:
                self.assertIsNone(sor.tars)
                continue
            self.assertEqual(sor.tars.strong, tarsak[0][0])
            self.assertEqual(sor.tars_versek, tarsak[0][1])
            versek = parok.versek(sor.szo.strong)
            gorog = tarsak[0][0].kod
            kozos_db = sum(1 for g in versek.values() if gorog in g)
            self.assertEqual(kozos_db, tarsak[0][1])
            mertek = 2.0 * kozos_db / (len(versek) + versszam[gorog])
            self.assertGreaterEqual(mertek, konfig.LXX_TARS_KUSZOB)
            self.assertEqual(t.mertek(sor.szo.strong, gorog), (mertek, kozos_db))

    def test_a_nagy_bemenet_minden_fajlja_a_naploban_all(self):
        """A Septuaginta szövegkiadásának minden olvasott fájlja a naplóba kerül (a gyorsítótárból jövő indexnél
        is), a hash-ével."""
        _m, b = modell('HAMART-001')
        naplozott = {o.utvonal: o.sha256 for o in b.olvasasi_naplo() if o.b_id == 'B35'}
        self.assertEqual(sorted(naplozott), sorted(b._utvonalak('B35')))
        self.assertTrue(all(len(sha) == 64 for sha in naplozott.values()))
        masik = bemenet.Bemenet(kozos.GYOKER)
        szotari_be.b35_lxx_szo_versszam(masik)
        self.assertEqual({o.utvonal: o.sha256 for o in masik.olvasasi_naplo() if o.b_id == 'B35'}, naplozott)


class Versenkenti(unittest.TestCase):
    def test_a_szamok_a_2_tabla_ubs_cellajabol(self):
        """A versenkénti pont számai a 2. tábla UBS-cellájának modelljéből jönnek: szavanként a helyek száma a szó
        nyelvének szövetségében (saját számlálás), és a három részszám kiadja a helyek számát.
        F241 D19: a hely a K10-szabállyal számít (`szo_a_soron`; az áttekintő tábla száma ugyanez); így van hozzárendelés
        nélküli hely is, ezért a `nem_egy` a több jelentésű helyek száma, nem a helyek − egy."""
        for azonosito in kozos.MINTALAPOK:
            m, b = modell(azonosito)
            sorok = bemenet.b03_elofordulasok(b, MotivumId(azonosito))
            konyvek = bemenet.b63_konyvek(b)
            for resz in m.nyelvek:
                heber = resz.nyelv is sz.Nyelv.HEBER
                for s in resz.versenkent.szavak:
                    sajat = sum(1 for sor in sorok if szo_a_soron(b, sor, s.szo.strong)
                                and konyvek.ujszovetsegi(sor.igehely.konyv) != heber)
                    self.assertEqual(s.helyek, sajat, (azonosito, s.szo.strong))
                    self.assertGreaterEqual(s.helyek - s.egy - s.tobb, 0)
                    self.assertEqual(len(s.nem_egy), s.tobb)   # a hozzárendelés nélküli hely nem kétértelmű (O76)

    def test_kovetkeztetes_csak_eleg_helynel(self):
        """Ha minden szó legfeljebb `VERSENKENTI_KIS` helyen áll, a pont nem von le következtetést; különben a
        fokozat az egy jelentésű helyek arányából jön.
        F241 D19: a K10-szabállyal a hozzárendelés nélküli helyek is számítanak; az arány a hozzárendelt (egy + több
        jelentésű) helyekből jön (D55), és a „minden helyén” csak akkor, ha minden hely egy jelentésű (F291)."""
        m, _b = modell('HAMART-001')
        gorog, heber = m.nyelvek
        self.assertIsNone(gorog.versenkent.fok)
        self.assertLessEqual(max(s.helyek for s in gorog.versenkent.szavak), konfig.VERSENKENTI_KIS)
        vannak = [s for s in heber.versenkent.szavak if s.helyek]
        vart = sz.fok(sum(s.egy for s in vannak) / sum(s.egy + s.tobb for s in vannak))
        if vart is sz.Fok.MIND and sum(s.egy for s in vannak) != sum(s.helyek for s in vannak):
            vart = sz.Fok.SZINTE
        self.assertEqual(heber.versenkent.fok, vart)
        self.assertIs(sz.fok(0.95), sz.Fok.SZINTE)
        self.assertIs(sz.fok(0.67), sz.Fok.TOBBSEG)
        self.assertIs(sz.fok(0.5), sz.Fok.FELE)
        self.assertIs(sz.fok(0.1), sz.Fok.KEVES)


class MasikNyelv(unittest.TestCase):
    def test_a_hid_a_motivum_szavai_kozott(self):
        """A kétnyelvű szótár hídja: a megfelelő a motívum saját szava (pontos), vagy héber szónál a görög megfelelő
        szócsaládjából áll a motívum szava az Újszövetségben; a helyek listája legfeljebb `HID_HELYEK` elemű.
        F241 D19: a κατάρα (G2671) SECE-listájában a forrás עָלָה-ja javítva אָלָה (H0423), így a G2671 is pontos híd."""
        m, _b = modell('HAMART-001')
        gorog, heber = m.nyelvek
        self.assertEqual([[x.strong.kod for x in p.szavak] for p in gorog.sece.pontosak],
                         [['G1311', 'G5351'], ['G2671']])
        self.assertEqual([[x.strong.kod for x in p.megfelelok] for p in gorog.sece.pontosak], [['H7843'], ['H0423']])
        self.assertTrue(gorog.sece.pontosak[0].tovabbi)
        self.assertEqual(len(gorog.sece.pontosak[0].helyek), konfig.HID_HELYEK)
        # F270 HF39: a görög rész a héber rész családjait használja (az ἐπικατάρατος és a κατάρα az אָרַר-é)
        self.assertEqual([cs.szo.strong.kod for cs in gorog.sece.csaladok], ['H0779'])
        self.assertEqual([t.szo.strong.kod for t in gorog.sece.csaladok[0].tagok], ['G1944', 'G2671'])
        self.assertEqual([cs.szo.strong.kod for cs in heber.sece.csaladok], ['H0779'])
        self.assertEqual([t.szo.strong.kod for t in heber.sece.csaladok[0].tagok], ['G1944', 'G2671'])
        self.assertEqual([[x.strong.kod for x in p.megfelelok] for p in heber.sece.pontosak], [['G1311', 'G5351']])
        self.assertIs(heber.sece.maradek, gorog.sece.maradek)
        self.assertEqual(heber.sece.maradek.value, 'tobbi')

    def test_a_tabla_minden_szora_all(self):
        """Szavanként egy tábla (vagy a lista kimondott hiánya); a motívum szava jelölve; a Strong-szám nélküli
        sornak nincs kiejtése és jelentése."""
        for azonosito in kozos.MINTALAPOK:
            m, _b = modell(azonosito)
            sajat = {szo.strong for szo in m.szavak}
            for resz in m.nyelvek:
                self.assertEqual([t.szo for t in resz.sece.tablak], list(resz.szavak))
                for tabla in resz.sece.tablak:
                    for sor in tabla.sorok or ():
                        self.assertEqual(sor.motivum_szava, any(st in sajat for st in sor.strongok))
                        self.assertEqual(len(sor.jelentesek), len(sor.strongok))
                        if not sor.strongok:
                            self.assertIsNone(sor.kiejtes)

    def test_sece_g5351_h2254_a_destroy_jelentest_hasznalja(self):
        """A B28 G5351–H2254 pár a H2254B „to destroy” alsorra mutat; a javítás csak erre a párra érvényes."""
        m, b = modell('HAMART-001')
        gorog = next(r for r in m.nyelvek if r.nyelv is sz.Nyelv.GOROG)
        tabla = {t.szo.strong.kod: t for t in gorog.sece.tablak}
        self.assertIn('B81', {o.b_id for o in b.olvasasi_naplo()})

        def jelentessel(strong_kod, masik_kod):
            for sor in tabla[strong_kod].sorok or ():
                for strong, jelentes in zip(sor.strongok, sor.jelentesek):
                    if strong.kod == masik_kod:
                        return szoveg(jelentes.magyar)
            self.fail(f"Nincs {strong_kod}–{masik_kod} SECE-sor")

        self.assertEqual(jelentessel('G5351', 'H2254'), 'elpusztítani')
        self.assertEqual(jelentessel('G1311', 'H2254'), 'elpusztítani')
        # A G5356–H2256 pár a forrásolt crosswalk szerint a H2256D pusztulás-alsor.
        self.assertEqual(jelentessel('G5356', 'H2256'), 'pusztulás')
        # A Bír 16:7–8 G1311–H2717 tokenjei a kiszáradás jelentést támogatják.
        self.assertEqual(jelentessel('G1311', 'H2717'), 'kiszáradni')
        # A G5351 másik héber megfelelőjét nem érinti a H2254-re célzott javítás.
        self.assertEqual(jelentessel('G5351', 'H1238'), 'kiüríteni')
        # Az azonos H2254 partnerkód sem elég: a javítás csak a forrásolt G párokra vonatkozik.
        from lapgen.szamitas import szotari_sece
        f = sz._Forrasok(b, MotivumId('HAMART-001'))
        g1195 = Strong('G1195')
        g1195_sece = szotari_sece.szamit(f, False, (g1195,), (g1195,))
        g1195_tablak = {t.szo.strong.kod: t for t in g1195_sece.tablak}
        g1195_tabla = g1195_tablak['G1195']
        h2254_sor = next(sor for sor in g1195_tabla.sorok or ()
                         if any(st.kod == 'H2254' for st in sor.strongok))
        h2254_jelentes = next(szoveg(jelentes.magyar) for st, jelentes in
                              zip(h2254_sor.strongok, h2254_sor.jelentesek) if st.kod == 'H2254')
        self.assertEqual(h2254_jelentes, 'zálogba venni')

    def test_sece_g5590_h2416_elet_alsort_valaszt(self):
        """A három pontos G5590–H2416 Macula-tanú a B15 H2416E élet alsorát támogatja."""
        m, _b = modell('ANTROP-001')
        gorog = next(r for r in m.nyelvek if r.nyelv is sz.Nyelv.GOROG)
        tabla = next(t for t in gorog.sece.tablak if t.szo.strong.kod == 'G5590')
        sor = next(s for s in tabla.sorok or () if any(x.kod == 'H2416' for x in s.strongok))
        i = next(i for i, x in enumerate(sor.strongok) if x.kod == 'H2416')
        self.assertEqual(szoveg(sor.jelentesek[i].magyar), 'élet')

    def test_sece_heberes_homografok_kozt_tanuzott_arami_jelolt_is_megmarad(self):
        """A רוּחַ H7306/H7307/H7308 jelöltjei megmaradnak; H7308-at Dán 5:12 és 6:4 tokenje tanúsítja."""
        m, _b = modell('ANTROP-001')
        gorog = next(r for r in m.nyelvek if r.nyelv is sz.Nyelv.GOROG)
        tabla = next(t for t in gorog.sece.tablak if t.szo.strong.kod == 'G4151')
        sor = next(s for s in tabla.sorok if any(x.kod in ('H7306', 'H7307', 'H7308') for x in s.strongok))
        alakazonos_jeloltek = {x.kod for x in sor.strongok if x.kod in ('H7306', 'H7307', 'H7308')}
        self.assertEqual(alakazonos_jeloltek, {'H7306', 'H7307', 'H7308'})

    def test_a_kiirt_gorog_alak_gepi_atirasa(self):
        """A szótári alaktól eltérő, forrásban kiírt görög alak kiejtése a kiírt alak gépi átírásából jön."""
        from lapgen.bemenet import szavak
        self.assertEqual(szavak.gorog_gepi_atiras('ἀπόλλυμι'), 'apollymi')
        self.assertEqual(szavak.gorog_gepi_atiras('ᾅδης'), 'hadēs')
        self.assertEqual(szavak.gorog_gepi_atiras('εὐλογέω'), 'eulogeō')
        self.assertEqual(szavak.gorog_gepi_atiras('ῥῆμα'), 'rēma')

    def test_hn15_hamis_allapotmondat(self):
        """HN-15, GK-28 (a SECE-mondat): a megfelelők táblája alatti jegyzet a rövid jelentés forrását a valóban
        olvasott tábla nevével nevezi meg; a hamis „magyar rövid glossza-tábla a görögre még nincs” mondat egyik új
        lapon sem áll."""
        for azonosito in kozos.MINTALAPOK:
            eredmeny = fo.lap_keszit(kozos.GYOKER, MotivumId(azonosito))
            sorok = [sor.szoveg for sor in eredmeny.nezetek[konfig.NEZET_TUDOMANYOS]]
            self.assertFalse([s for s in sorok if 'még nincs' in s and 'glossza' in s], azonosito)
            jegyzet = [s for s in sorok if s.startswith('*A szavak és sorrendjük a Strong-féle bővített szólistát követik')]
            self.assertEqual(len(jegyzet), 1, azonosito)   # egy hely: csak az első SECE-tábla alatt (Z13)
            self.assertTrue(all('görögül a lexikon fordítástáblája' in s for s in jegyzet))
            self.assertIn('B14', {o.b_id for o in eredmeny.naplo})
            self.assertIn('B15', {o.b_id for o in eredmeny.naplo})


class NyelviHatterGorog(unittest.TestCase):
    """A 4.8 pont görög része (LSJ), a bemenetekből (B25, B26, B77, B37). A lap az LSJ-ről csak azt mondja, amit a
    forrás-javítás (B77) kimond: a modul pótszövegéből (pl. a G1941 Strong-mondata) nem következtet (PR-C,
    `naplok/LSJ_HIBAOSZTALYOK_2026-11-24.md`)."""

    @staticmethod
    def _gorog(azonosito):
        m, _b = modell(azonosito)
        return next(r for r in m.nyelvek if r.nyelv is sz.Nyelv.GOROG)

    def test_hamart_nincs_feldolgozva(self):
        """A HAMART-001 szavainak és rokon szavainak LSJ-szócikke nincs a lexikon adatai között: a „nincsenek
        feldolgozva” eset (nem az, hogy az LSJ-nek nincs szócikke: mind az öt szónak van)."""
        h = self._gorog('HAMART-001').gorog_hatter
        self.assertIs(h.fajta, sz.HatterFajta.NINCS)
        self.assertEqual((h.szulok, h.rokon), ((), ()))

    def test_istentiszt_valodi_szocikk(self):
        """Az ISTENTISZT-001 szavának (G1941 ἐπικαλέω) a Perseus-LSJ-ben önálló szócikke van (B77 `perseus_csere`):
        nem szülőszócikkes eset; a rokon szó (G2564) LSJ-szócikke a lexikon adatai között áll."""
        h = self._gorog('ISTENTISZT-001').gorog_hatter
        self.assertIs(h.fajta, sz.HatterFajta.ROKON)
        self.assertEqual(h.szulok, ())
        self.assertEqual([s.strong.kod for s in h.rokon], ['G2564'])

    def _lsj(self, szocikkek, javitasok):
        from lapgen.bemenet import nyelvi_hatter
        return nyelvi_hatter.Lsj(bemenet.Bemenet(kozos.GYOKER), szocikkek, javitasok)

    def test_a_szulo_a_javitas_tablabol(self):
        """Szülőszócikkes eset csak a javítás-tábla `perseus_szulo` sora; a Strong-mondatú modul-szöveg önmagában
        nem az (a régi csonk-regex esete), és a `perseus_csere` sem."""
        from lapgen.bemenet import nyelvi_hatter
        modul = 'ἐπικαλεìομαι Middle voice from G1909 and G2564'
        h = nyelvi_hatter.modul_hash(modul)
        jelzes = 'Az LSJ-ben önálló szócikke nincs; a(z) καλέω szócikke, amely ezt az alakot tárgyalja.'
        lsj = self._lsj({'G1941': modul, 'G0001': modul},
                        {'G1941': {'strong': 'G1941', 'tipus': 'perseus_csere', 'modul_hash': h, 'jelzes': ''},
                         'G0001': {'strong': 'G0001', 'tipus': 'perseus_szulo', 'modul_hash': h, 'jelzes': jelzes}})
        self.assertIsNone(lsj.szulo(Strong('G1941')))
        self.assertEqual(lsj.szulo(Strong('G0001')).ertek, jelzes)
        self.assertIsNone(self._lsj({'G1941': modul}, {}).szulo(Strong('G1941')))

    def test_elavult_javitas_sor(self):
        """Ha a javítás-sor más modul-szövegre szól, mint a mai nyers sor, a döntés elavult: hiba, nem találgatás."""
        lsj = self._lsj({'G1941': 'más szöveg'},
                        {'G1941': {'strong': 'G1941', 'tipus': 'perseus_csere', 'modul_hash': '0' * 16,
                                   'jelzes': ''}})
        with self.assertRaises(BemenetHiba):
            lsj.szulo(Strong('G1941'))

    def test_a_valodi_tabla_g1941(self):
        """A valódi B77: a G1941 sora `perseus_csere`, és a lenyomata a mai nyers sorra szól."""
        from lapgen.bemenet import nyelvi_hatter
        lsj = nyelvi_hatter.b26_lsj(bemenet.Bemenet(kozos.GYOKER))
        self.assertIsNone(lsj.szulo(Strong('G1941')))

    def test_a_lapon(self):
        """A két mintalap görög 4.8 pontja: a bevezető és az eset igaz mondata; a régi hamis mondatok („nem ad
        adatot”, „csak az alapigére utal”) és a fájlnév, a Strong-szám, a nyers modul-szöveg nem áll a lapon."""
        for azonosito, mondat in (('HAMART-001', 'Az LSJ-szótárból itt csak a szó eredete szerepel.'),
                                  ('ISTENTISZT-001', 'a felsorolt rokon szó LSJ-szócikke')):
            eredmeny = fo.lap_keszit(kozos.GYOKER, MotivumId(azonosito))
            sorok = [sor.szoveg for sor in eredmeny.nezetek[konfig.NEZET_TUDOMANYOS]]
            gorog = next(i for i, s in enumerate(sorok) if s.startswith(('### Görög szavak', '### Görög szó')))
            # a pont száma a lapon álló pontok szerint folytonos (Z13 O70): a címet a neve azonosítja
            cimek = [i for i, s in enumerate(sorok) if re.match(r'#### 4\.[GH]\d+\. Nyelvi háttér$', s)]
            self.assertTrue(cimek, azonosito)
            eleje = next(i for i in cimek if i > gorog)
            pont = sorok[eleje:next(i for i in range(eleje + 1, len(sorok)) if sorok[i].startswith('#### '))]
            self.assertTrue(any(mondat in s for s in pont), azonosito)
            self.assertFalse([s for s in pont if 'LSJ_teljes' in s or 'Middle voice' in s or 'G2564' in s
                              or 'nem ad adatot' in s or 'alapigére utal' in s or 'laphoz' in s])
            self.assertTrue({'B25', 'B26', 'B37', 'B77'} <= {o.b_id for o in eredmeny.naplo})

    def test_rokon_lsj_mondat_szama_egyezik_a_lista_hosszaval(self):
        """Egy rokon LSJ-szóhoz egyes számú mutató kell; több tételnél megmarad a többes szám."""
        ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))
        szo = ny.s('s4.p8.gorog.nincs')
        egy = szoveg(ny.s('s4.p8.gorog.rokon.egy', rokon=(szo,)))
        tobb = szoveg(ny.s('s4.p8.gorog.rokon', rokon=(szo, szo)))
        self.assertIn('a felsorolt rokon szó LSJ-szócikke', egy)
        self.assertIn('ezekhez van LSJ-szócikk', tobb)

    def test_a_megjelenito_a_rokon_lista_hossza_szerint_valaszt_sablont(self):
        """A valódi választó (`_gorog_hatter`): egy rokon szónál az egyes számú, két rokon szónál a többes számú
        LSJ-mondat áll, és minden rokon szó megjelenik (a sablont nem közvetlenül hívjuk)."""
        from types import SimpleNamespace
        from lapgen.megjelenites.md.iro import Lapiro
        from lapgen.szamitas.szotari_tipusok import Szo
        ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))

        def hatter_sorai(rokon):
            resz = SimpleNamespace(gorog_hatter=sz.GorogHatter(fajta=sz.HatterFajta.ROKON, szulok=(), rokon=rokon))
            iro = Lapiro()
            md_szocikkek._gorog_hatter(iro, ny, resz)
            return '\n'.join(s.szoveg for s in iro.kesz())

        egy_szo, masik_szo = Szo(Strong('G2564'), None, None), Szo(Strong('G1941'), None, None)
        egy = hatter_sorai((egy_szo,))
        self.assertIn('a felsorolt rokon szó LSJ-szócikke', egy)
        self.assertNotIn('ezekhez van LSJ-szócikk', egy)
        self.assertIn('G2564', egy)
        tobb = hatter_sorai((egy_szo, masik_szo))
        self.assertIn('ezekhez van LSJ-szócikk', tobb)
        self.assertNotIn('a felsorolt rokon szó LSJ-szócikke', tobb)
        self.assertIn('G2564', tobb)
        self.assertIn('G1941', tobb)


class NyelviHatterHeber(unittest.TestCase):
    """A 4.8 pont héber része: a BDB-fej rövid alakja és a lánc szavainak rokon nyelvi táblája."""

    @staticmethod
    def _heber(azonosito):
        m, _b = modell(azonosito)
        return next(r for r in m.nyelvek if r.nyelv is sz.Nyelv.HEBER).heber_hatter

    def test_a_fej_reszletei(self):
        """Az alapjelentés az első zárójel előtti utolsó „: ” utáni rész (az első gondolatjelig), a gyök a „√”
        utáni rész; mindkettő a fej szövegének változatlan részlete."""
        from lapgen.bemenet import gerinc
        hu = 'H0127. adama אֲדָמָה főnév: föld, termőföld — a ׳א 1Móz 2:5 (√ דם vö. arab bekenni; ld. ott)'
        self.assertEqual(gerinc.fej_alap_gyok(hu), ('föld, termőföld', 'דם vö. arab bekenni'))
        self.assertEqual(gerinc.fej_alap_gyok('H0001. ab אָב főnév (atya)'), ('', ''))
        self.assertIsNone(gerinc._FEJ_ALAP_MEGENGEDETT_RX.match('a ׳י szava 3'))

    def test_a_jelentes_mezo_olvasoi_resze_a_mezo_eleje(self):
        """A B38 jelentés-mezőjéből a BDB-utalás zárójele csak a mező végéről válhat le (szerkezeti bontás); ha a
        maradék nem a mező eleje, a bemenet megáll (a forrásban javítandó)."""
        from lapgen.bemenet import nyelvi_hatter
        self.assertEqual(nyelvi_hatter._eleje('jelentes', 'átkozni (a BDB a kötésre utal)', 'átkozni'), 'átkozni')
        with self.assertRaises(bemenet.BemenetHiba):
            nyelvi_hatter._eleje('jelentes', 'kenni (cf. arab) és bekenni', 'kenni és bekenni')

    def test_a_lanc_mag(self):
        """A HAMART-001 lánca a kritérium „az 1Móz 3–9 láncára” fordulatából jön; az ISTENTISZT-001-nek nincs
        Pesat-gerince (szópáros motívum)."""
        from lapgen.bemenet import motivum as mb
        b = bemenet.Bemenet(kozos.GYOKER)
        for azonosito, vart in (('HAMART-001', ('1Móz', 3, 9)), ('ISTENTISZT-001', None)):
            motivum = MotivumId(azonosito)
            mag = mb.lanc_mag(b, motivum, bemenet.b03_elofordulasok(b, motivum), bemenet.b07_karoli(b))
            self.assertEqual(None if mag is None else (mag.konyv, mag.elso, mag.utolso), vart, azonosito)

    def test_hamart_szolista_es_tabla(self):
        """A HAMART-001: tíz héber szó, mindegyiknek van magyar fejrésze; a táblában hat lánc-szó a régi rendben, a
        hiány okaival és a tővel (iccávón → ácav, chattát → chátá, chámász → chámasz)."""
        h = self._heber('HAMART-001')
        self.assertEqual(len(h.szavak), 10)
        self.assertTrue(all(s.van_fej for s in h.szavak))
        self.assertEqual([r.szo.strong.kod for r in h.rokon], ['H0779', 'H6093', 'H0127', 'H2403', 'H7843', 'H2555'])
        hiany = {r.szo.strong.kod: (r.hiany, r.to.strong.kod if r.to else None) for r in h.rokon}
        self.assertEqual(hiany['H6093'], (sz.nyelvi_hatter_sz.Hiany.NEM_AZONOSITOTT, 'H6087'))
        self.assertEqual(hiany['H2403'], (sz.nyelvi_hatter_sz.Hiany.NINCS_SOR, 'H2398'))
        self.assertEqual(hiany['H2555'], (sz.nyelvi_hatter_sz.Hiany.NINCS_ADAT, 'H2554'))
        self.assertEqual(len(next(r for r in h.rokon if r.szo.strong.kod == 'H7843').sorok), 6)

    def test_istentiszt_szopar_ut(self):
        """Az ISTENTISZT-001 rokon nyelvi táblája a formula igéjére (kárá) épül; a targumi és az újhéber sor nem áll
        benne. Az F274 óta az arámi és az arab sor írott alakkal áll (a B24 Sefaria-szövegéből), ezért egyik sor sem
        kap romlottság- vagy „írás nélkül” megjegyzést (korábban az alak nélküli arámi sor ROMLOTT-tal állt)."""
        h = self._heber('ISTENTISZT-001')
        self.assertEqual([r.szo.strong.kod for r in h.rokon], ['H7121'])
        sorok = h.rokon[0].sorok
        self.assertEqual(len(sorok), 3)
        self.assertEqual([s.megjegyzesek for s in sorok], [(), (), ()])   # F274: mind alakkal áll
        self.assertTrue(all(s.alakok for s in sorok))


class RokonMegjegyzes(unittest.TestCase):
    def test_minden_megjegyzes_egyutteshez_van_sablonmondat(self):
        """E6 (az 5. ellenőrzés): a rokon nyelvi sor mind a nyolc megjegyzés-együttese sablonmondatot kap (a régi
        `_hatter_sorok` bármely együttest kiírt, betűrendben, „; ”-vel); a két, a mintalapokon nem futó együttes
        szövege a régi szabály kimenete."""
        import itertools
        from lapgen.szamitas.nyelvi_hatter import Megjegyzes
        b = bemenet.Bemenet(kozos.GYOKER)
        ny = bemenet.nyelv(b)
        for n in range(4):
            for egyuttes in itertools.combinations(sorted(Megjegyzes, key=lambda m: m.value), n):
                with self.subTest(egyuttes):
                    self.assertIn(egyuttes, md_szocikkek._MEGJEGYZES)
                    self.assertTrue(szoveg(ny.s(md_szocikkek._MEGJEGYZES[egyuttes])))
        regi = {Megjegyzes.IRAS_NELKUL: 'a BDB az alakot írás nélkül adja',
                Megjegyzes.BIZONYTALAN: 'a BDB szerint bizonytalan vagy ritka',
                Megjegyzes.ROMLOTT: 'a BDB szövegében az alak romlottan áll'}
        for egyuttes in ((Megjegyzes.IRAS_NELKUL, Megjegyzes.ROMLOTT),
                         (Megjegyzes.IRAS_NELKUL, Megjegyzes.BIZONYTALAN, Megjegyzes.ROMLOTT)):
            vart = '; '.join(sorted(regi[m] for m in egyuttes))
            self.assertEqual(szoveg(ny.s(md_szocikkek._MEGJEGYZES[egyuttes])), vart[0].upper() + vart[1:])


class ReszlegesRegresszio(unittest.TestCase):
    """A részleges mód gépezete egy próbaszakaszon (a „4. Szótári háttér” az S8b óta egészben mérődik: a tesztek
    idejére a listába kerül)."""

    def setUp(self):
        self._eredeti = regresszio.RESZLEGES_SZAKASZOK
        regresszio.RESZLEGES_SZAKASZOK = ('4. Szótári háttér',)

    def tearDown(self):
        regresszio.RESZLEGES_SZAKASZOK = self._eredeti

    REGI = '## 4. Szótári háttér\n\nbevezető\n\n### A\n\n#### 4.1. x\n\nrégi egy\n\n#### 4.2. y\n\nrégi kettő\n\n' \
           '<!-- GENERÁLT-VÉGE: z -->\n\n### Rés\n\nkézi\n'

    def _osszevet(self, uj, teljes=False):
        return regresszio.osszevet('TUDOMANYOS', self.REGI, uj, [], teljes)

    def test_a_hianyzo_alblokk_nincs_kesz(self):
        """Részleges szakaszban a még meg nem írt alblokk „nincs kész” (megszámolva), a megírt alblokk soronként
        vetődik össze; a generált blokk záró jelölője külön alblokk."""
        uj = '## 4. Szótári háttér\n\nbevezető\n\n### A\n\n#### 4.1. x\n\nrégi egy\n\n<!-- GENERÁLT-VÉGE: z -->\n\n'
        jelentes, kint, _h = self._osszevet(uj)
        self.assertEqual(kint, [])
        self.assertIn('részleges: 2 alblokk nincs kész', jelentes[-1][1])
        self.assertTrue(jelentes[-1][1].startswith('egyezik'))

    def test_a_megirt_alblokk_elterese_bukas(self):
        uj = '## 4. Szótári háttér\n\nbevezető\n\n### A\n\n#### 4.1. x\n\nmás\n\n<!-- GENERÁLT-VÉGE: z -->\n\n'
        jelentes, kint, _h = self._osszevet(uj)
        self.assertEqual(len(kint), 1)
        self.assertTrue(jelentes[-1][1].startswith('BUKÁS'))

    def test_teljes_modban_a_hianyzo_alblokk_is_elteres(self):
        uj = '## 4. Szótári háttér\n\nbevezető\n\n### A\n\n#### 4.1. x\n\nrégi egy\n\n<!-- GENERÁLT-VÉGE: z -->\n\n'
        _jelentes, kint, _h = self._osszevet(uj, teljes=True)
        self.assertGreater(len(kint), 0)

    def test_mas_szakasz_nem_reszleges(self):
        """A részleges mód csak a megnevezett szakaszra áll: más szakasz hiányzó alblokkja eltérés."""
        regi = '## 2. Előfordulások\n\n### A\n\negy\n\n### B\n\nkettő\n'
        uj = '## 2. Előfordulások\n\n### A\n\negy\n'
        _jelentes, kint, _h = regresszio.osszevet('TUDOMANYOS', regi, uj, [])
        self.assertGreater(len(kint), 0)
        self.assertNotIn('4. Szótári háttér', self._eredeti)   # az S8b óta a 4. szakasz egészben mérődik


class AlsorHibak(unittest.TestCase):
    """A héber homonim-alsor jelentése (B15 entry_id): a rossz bemenet hangosan bukik, a hiányt és az elavulást a
    `jelentes_alsor` az állapotba jelzi (a `jelentes` testvér mintájára)."""

    def _forrasok(self, rovid):
        """Egy _Forrasok, amelynek rövid-jelentés forrása a megadott helyettes; a többi mező nem kell."""
        _m, b = modell('HAMART-001')
        f = object.__new__(sz._Forrasok)
        f.b, f.rovid, f.allapot = b, rovid, sz.ForditasAllapot()
        return f, b

    class _Helyettes:
        def __init__(self, rovid):
            self._rovid = rovid

        def heber_entry_jelentes(self, strong, entry_id):
            return self._rovid

    def test_gorog_strong_alsorhoz_hibat_ad(self):
        _m, b = modell('HAMART-001')
        with self.assertRaisesRegex(BemenetHiba, 'héber alsorhoz héber Strong'):
            motivum_be.rovid_jelentes(b).heber_entry_jelentes(Strong('G1311'), 'H2254B')

    def test_nem_letezo_alsor_hibat_ad(self):
        _m, b = modell('HAMART-001')
        rovid = motivum_be.rovid_jelentes(b)
        self.assertIsNotNone(rovid.heber_entry_jelentes(Strong('H2254'), 'H2254B').magyar)
        with self.assertRaises(BemenetHiba):
            rovid.heber_entry_jelentes(Strong('H2254'), 'H2254Z')

    def test_hianyzo_magyar_alsor_hianyzik_jelzest_ad(self):
        _m, b = modell('HAMART-001')
        strong = Strong('H2254')
        angol = b.forrasszoveg('B15', 'glossza_en', 'to destroy', strong)
        f, _ = self._forrasok(self._Helyettes(motivum_be.Rovid(None, angol)))
        jelentes = f.jelentes_alsor(strong, 'H2254B')
        self.assertIsNone(jelentes.magyar)
        self.assertIsNotNone(jelentes.angol)
        self.assertEqual([j.fajta for j in f.allapot.tetelek()], [sz.ForditasFajta.HIANYZIK])

    def test_elavult_alsor_elavult_jelzest_ad(self):
        _m, b = modell('HAMART-001')
        strong = Strong('H2254')
        magyar = b.forrasszoveg('B15', 'glossza_hu', 'elpusztítani', strong)
        f, _ = self._forrasok(self._Helyettes(motivum_be.Rovid(magyar, None, True)))
        jelentes = f.jelentes_alsor(strong, 'H2254B')
        self.assertTrue(jelentes.elavult)
        self.assertEqual([j.fajta for j in f.allapot.tetelek()], [sz.ForditasFajta.ELAVULT])

    def test_rendes_alsor_nem_jelez(self):
        _m, b = modell('HAMART-001')
        f = sz._Forrasok(b, MotivumId('HAMART-001'))
        jelentes = f.jelentes_alsor(Strong('H2254'), 'H2254B')
        self.assertEqual(szoveg(jelentes.magyar), 'elpusztítani')
        self.assertEqual(f.allapot.tetelek(), ())


class PontSzamozas(unittest.TestCase):
    """F241-KI16: a 4. szakasz pontjainak száma nyelvi betűjellel (4.G1…, 4.H1…, 4.K1…); a lapon nincs két azonos
    pontszám (a görög, a héber és a közös blokk számozása nem folytatja egymást)."""

    @staticmethod
    def _modell(nyelvek, kozos_pontok):
        import types
        return types.SimpleNamespace(
            nyelvek=tuple(types.SimpleNamespace(nyelv=sz.Nyelv(n), pontok=p) for n, p in nyelvek),
            kozos_pontok=kozos_pontok)

    @staticmethod
    def _cimek(modell):
        import types
        from lapgen.megjelenites.md.iro import MEGJEGYZES, Lapiro
        ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))
        keret = types.SimpleNamespace(ny=ny, pontok=sz.pont_szamozas(modell))
        iro = Lapiro()
        for resz in modell.nyelvek:
            for pont in resz.pontok:
                md_szocikkek._pont_cim(iro, ny, 4, keret, resz.nyelv.value, pont)
        for pont in modell.kozos_pontok:
            md_szocikkek._pont_cim(iro, ny, 4, keret, sz.KOZOS, pont)
        sorok = [''.join(s.szoveg[k:v] for k, v, f in s.tartomanyok if f != MEGJEGYZES) for s in iro.kesz()]
        return [s for s in sorok if s.startswith('#### ')]

    def _jelek(self, modell):
        return [re.match(r'#### (4\.[GHK]\d+)\. ', c).group(1) for c in self._cimek(modell)]

    def test_ket_nyelvi_blokk_es_kozos_blokk(self):
        modell = self._modell((('gorog', (1, 2, 3, 4, 6, 7, 8)), ('heber', (1, 2, 3, 4, 6, 7, 8, 9))), (12, 13, 14))
        jelek = self._jelek(modell)
        self.assertEqual(jelek, ['4.G%d' % i for i in range(1, 8)] + ['4.H%d' % i for i in range(1, 9)]
                         + ['4.K%d' % i for i in range(1, 4)])
        self.assertEqual(len(set(jelek)), len(jelek))   # nincs két azonos pontszám

    def test_egynyelvu_lapon_is_betujeles(self):
        self.assertEqual(self._jelek(self._modell((('heber', (1, 2, 3)),), (13,))), ['4.H1', '4.H2', '4.H3', '4.K1'])
        self.assertEqual(self._jelek(self._modell((('gorog', (1, 2)),), ())), ['4.G1', '4.G2'])

    def test_a_szam_egesz_is_marad_es_betujeles(self):
        szamok = sz.pont_szamozas(self._modell((('gorog', (1, 2, 6)), ('heber', (1, 2, 6))), (13,)))
        self.assertLess(szamok[('heber', 1)], szamok[('heber', 6)])   # rendezhető (min/max a nyelvi tartományhoz)
        self.assertEqual(int(szamok[('gorog', 6)]), 3)
        self.assertEqual([szamok[k].jel for k in (('gorog', 6), ('heber', 6), ('kozos', 13))], ['G3', 'H3', 'K1'])

    def test_pontjel_masolhato_es_betut_is_egyeztet(self):
        import copy
        import pickle
        from lapgen.szoveg import Pontjel
        g1 = Pontjel(1, 'G')
        for masolat in (copy.copy(g1), copy.deepcopy(g1), pickle.loads(pickle.dumps(g1))):
            self.assertEqual(masolat, g1)
            self.assertEqual(masolat.jel, 'G1')
        self.assertNotEqual(g1, Pontjel(1, 'H'))
        self.assertEqual(g1, 1)   # sima egésszel az egész-egyenlőség marad


if __name__ == '__main__':
    unittest.main()
