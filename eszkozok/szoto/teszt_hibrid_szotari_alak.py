#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_hibrid_szotari_alak.py -- a Károli-szótövező (`hibrid.py`, CK változat) regressziós tesztje a KAROLI-SZOTARI-ALAK
ok (F241-D20) hat esetére: a ragos alak a szótári alakra megy, nem önmagára. Két gyökérok:
1. a kisbetűsített tulajdonnévi alak (baálnak, refaimnak, seolban, seolnak, sálemben) a köznévi ágra esett, ahol a
   név töve nem attesztált: a `to()` kisbetűs alaknál is megpróbálja a névágat (feltétel: a tő csak nagybetűvel áll);
2. a torok tőváltó névszó hiányzott a `TOVALTO` táblából (torkában, torkából).
Az ellenpéldák azt védik, hogy a javítás a köznevet és a változatlanul hagyott alakokat nem érinti.

Futtatás: python eszkozok/szoto/teszt_hibrid_szotari_alak.py
"""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hibrid  # noqa: E402


class SzotariAlak(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def egyezik(self, alak, vart):
        self.assertEqual(hibrid.to(alak), vart, alak)

    def test_hat_eset_kisbetus_nev_es_torok(self):
        # a számláló (folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK) kisbetűsített alakjai
        for alak, vart in (('baálnak', 'Baál'), ('refaimnak', 'Refaim'), ('seolban', 'Seol'), ('seolnak', 'Seol'),
                           ('sálemben', 'Sálem'), ('torkában', 'torok')):
            self.egyezik(alak, vart)

    def test_nagybetus_nev_valtozatlan(self):
        for alak, vart in (('Baálnak', 'Baál'), ('Refaimnak', 'Refaim'), ('Seolban', 'Seol'), ('Seolnak', 'Seol'),
                           ('Sálemben', 'Sálem')):
            self.egyezik(alak, vart)

    def test_torok_tovalto(self):
        for alak in ('torkában', 'torkából', 'torkát', 'torkodat', 'torkom', 'torkuk', 'torkukban'):
            self.egyezik(alak, 'torok')
        self.egyezik('torkot', 'torok')   # a javítás előtt is jó volt

    def test_elemez_modszer(self):
        self.assertEqual(hibrid.elemez('seolban')['modszer'], 'nev')
        self.assertEqual(hibrid.elemez('torkában')['modszer'], 'szabaly')

    def test_szojegyzekes_ag_mai_alakja_modern(self):
        # F241 (független ellenőr): a szójegyzékes ragos ág Károli-írásmódú lemmája mellett a mai alak modern
        for alak, sz, mai in (('arczának', 'arcz', 'arc'), ('cziterának', 'czitera', 'citera'),
                              ('tömlöcznek', 'tömlöcz', 'tömlöc')):
            e = hibrid.elemez(alak)
            self.assertEqual((e['szotari_alak'], e['szotari_alak_mai']), (sz, mai), alak)

    def test_ellenpeldak_kozneves_alak_nem_valtozik(self):
        # köznév: a kisbetűs tő a Károliban önállóan áll, nem lesz belőle nagybetűs név
        self.egyezik('istennek', 'isten')
        self.egyezik('seol', 'seol')        # tő maga: nincs mit leválasztani
        self.egyezik('torkolat', 'torkolat')  # a tork- előtag nem a torok ragos alakja
        self.egyezik('fark', 'fark')
        self.egyezik('farkát', 'farok')     # a meglévő tőváltó (fark → farok) érintetlen

    def test_ellenpeldak_koznevi_elemzes_elsobbsege(self):
        # a köznévi ág már elemezte (atyátoknak → atya): a névág nem írja felül
        self.egyezik('atyátoknak', 'atya')
        # a leválasztott tő ritkább nagybetűs névnél, mint a ragos alak (lévita ↛ Lévit): a kisbetűs alak marad
        self.egyezik('lévita', 'lévita')


class HasonultValVel(unittest.TestCase):
    """A -val/-vel hasonult alakja (kettőzött tővégi mássalhangzó + -al/-el; F241-D20, a `torokkal` gyökéroka): a CK
    változat a javítás előtt önmagára vitte (torokkal → torokkal)."""

    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_torokkal_es_tarsai(self):
        for alak, vart in (('torokkal', 'torok'), ('lélekkel', 'lélek'), ('kézzel', 'kéz'), ('tűzzel', 'tűz'),
                           ('farokkal', 'farok'), ('kakassal', 'kakas'), ('leánynyal', 'leány'), ('Istennel', 'Isten'),
                           ('Jézussal', 'Jézus'), ('atyjukkal', 'atya')):
            self.assertEqual(hibrid.to(alak), vart, alak)

    def test_ellenpeldak(self):
        # lexikalizált határozószó: önmaga a szótári alak
        for alak in ('azonnal', 'ezennel', 'nappal', 'bizonnyal'):
            self.assertEqual(hibrid.to(alak), alak, alak)
        # a -vá/-vé hasonult alakja és a nem hasonult -val/-vel változatlan
        self.assertEqual(hibrid.to('torkával'), 'torok')

    def test_mert_teves_tovek_kizarva(self):
        # a B55 testvéralak-próbája szerint ezeken a szabály másik szóra vinne (félszemmel ↛ félsz): a régi érték marad
        for alak in ('félszemmel', 'figyelemmel', 'ismeretekkel', 'sártökkel', 'karommal', 'öveddel', 'étkemmel'):
            self.assertEqual(hibrid.to(alak), alak, alak)


class NeviBirtokosArany(unittest.TestCase):
    """Ragtalan névről a birtokos jel csak akkor válik le, ha a tő legalább harmadannyiszor áll nagybetűvel, mint a név
    (F241-D20, a `Lévita → Lévit` gyökéroka; a `_csupasz` mércéje)."""

    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_nev_marad(self):
        for alak in ('Lévita', 'Abija', 'Semája', 'Nóa', 'Sinai', 'Éli'):
            self.assertEqual(hibrid.to(alak), alak, alak)

    def test_ellenpeldak(self):
        self.assertEqual(hibrid.to('Lévinek'), 'Lévi')           # ragos név: változatlan szabály
        self.assertEqual(hibrid.to('Filiszteusok'), 'Filiszteus')  # többes jel: az arány nem köti
        self.assertEqual(hibrid.to('Káldeusok'), 'Káldeus')


class AlomElemTovalto(unittest.TestCase):
    """-alom/-elem tőváltó (F241 N302): fájdalm-a → fájdalom; az -alma/-elme szavak változatlanok."""

    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_alom_elem(self):
        for alak, vart in (('fájdalmait', 'fájdalom'), ('birodalmát', 'birodalom'), ('hatalmával', 'hatalom'),
                           ('veszedelmében', 'veszedelem'), ('kegyelmét', 'kegyelem'), ('félelmében', 'félelem')):
            self.assertEqual(hibrid.to(alak), vart, alak)

    def test_attesztacio_nelkuli_tovek(self):
        for alak, vart in (('türelmemet', 'türelem'), ('figyelmedet', 'figyelem'), ('győzelmet', 'győzelem'),
                           ('védelmem', 'védelem'), ('rágalmát', 'rágalom'), ('czimbalmokkal', 'cimbalom')):
            self.assertEqual(hibrid.to(alak), vart, alak)

    def test_ellenpeldak(self):
        for alak in ('alma', 'elme', 'alkalmas', 'hatalmas', 'figyelmes', 'türelmes', 'védelmez'):
            self.assertEqual(hibrid.to(alak), alak, alak)

    def test_manyi_i_melleknev(self):
        # -i képzős melléknév: szótári alakja önmaga; a ragos alak a főnévre megy
        for alak in ('fejedelmi', 'hatalmi', 'alkalmi', 'védelmi'):
            self.assertEqual(hibrid.to(alak), alak, alak)
        self.assertEqual(hibrid.to('fejedelmit'), 'fejedelem')
        self.assertEqual(hibrid.to('fájdalmiban'), 'fájdalom')


class RitkaNevszok(unittest.TestCase):
    """A CK korábban érintetlenül hagyott ragos névszói és a részben levágott toldalékok."""

    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_kepzett_fonev_raggal(self):
        for alak, vart in (('utazásban', 'utazás'), ('szakgatásnak', 'szakgatás'), ('eleséstől', 'elesés'),
                           ('tisztításhoz', 'tisztítás'), ('jóságban', 'jóság'), ('értelmességben', 'értelmesség'),
                           ('pálmafaragásról', 'pálmafaragás'), ('becsületességnek', 'becsületesség')):
            self.assertEqual(hibrid.to(alak), vart, alak)
        self.assertEqual(hibrid.elemez('harczoláshoz')['szotari_alak'], 'harczolás')
        self.assertEqual(hibrid.elemez('harczoláshoz')['szotari_alak_mai'], 'harcolás')

    def test_mas_tovalto_raggal(self):
        for alak, vart in (('vétkünkben', 'vétek'), ('férgével', 'féreg'), ('tegzének', 'tegez'),
                           ('fészkétől', 'fészek'), ('gyomrukban', 'gyomor'), ('gödreikben', 'gödör'),
                           ('álmokról', 'álom'), ('kosarában', 'kosár')):
            self.assertEqual(hibrid.to(alak), vart, alak)

    def test_alom_elem_hosszabb_toldaleksora(self):
        for alak, vart in (('Fejedelmeik', 'fejedelem'), ('fejedelmeiteken', 'fejedelem'),
                           ('fejedelmekével', 'fejedelem'), ('fejedelmekül', 'fejedelem'),
                           ('Fejedelmid', 'fejedelem'), ('fájdalmaik', 'fájdalom'), ('félelmül', 'félelem'),
                           ('gerjedelmeitekből', 'gerjedelem'), ('oltalmunkul', 'oltalom'),
                           ('szerelmimet', 'szerelem'), ('sokadalmadban', 'sokadalom')):
            self.assertEqual(hibrid.to(alak), vart, alak)

    def test_kepzok_es_azonos_vegu_szavak(self):
        for alak in ('hatalmas', 'irgalmaz', 'szerelmes', 'alkalmas', 'fejedelmi',
                     'szövétnek', 'ének', 'azonban', 'bizonnyal'):
            self.assertEqual(hibrid.to(alak), alak, alak)
        self.assertNotEqual(hibrid.to('késnek'), 'kés')
        self.assertEqual(hibrid.to('elhozom'), 'elhoz')
        self.assertEqual(hibrid.to('műveltem'), 'művel')
        self.assertNotEqual(hibrid.to('Jékóniásnak'), 'jékóniás')


class TovaltoCsaladok(unittest.TestCase):
    """N315. Családonként három próba, köztük a korpuszban nem szereplő toldalékolások is."""

    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def ellenoriz(self, peldak):
        for vart, alakok in peldak.items():
            for alak in alakok.split():
                with self.subTest(alak=alak):
                    self.assertEqual(hibrid.to(alak), vart)

    def test_hangkieses(self):
        self.ellenoriz({
            'vétek': 'Vétkeid vétkeinkért vétkében vétketeket vétkükért',
            'barom': 'Barmaid barmainkkal barmaitoknak barmokéi barmot',
            'titok': 'titka titkainak titkokat titkát',
            'féreg': 'férgek férgei férget',
            'marok': 'Markát markaimba markomba',
            'bokor': 'bokrok bokrot bokrában',
            'torok': 'torkát torkom torkukban',
            'haszon': 'haszna hasznod hasznotokra',
            'ajak': 'ajkaik ajkaikon ajkaitok',
            'lepel': 'leple leplekkel leplére',
            'dolog': 'dolgaikat dolgaitok dolgaiknak',
            'tegez': 'Tegze tegzedet tegzébe',
            'sátor': 'sátraikat sátraikba sátraitokba',
            'tízezer': 'tízezrei tízezreket tízezreink',
            'álom': 'álmomban álmukat álmából',
            'fészek': 'fészkemmel fészket fészkük',
            'verem': 'Vermet vermeikből vermébe',
            'veder': 'vedredből vedreiből vedret',
            'tulok': 'tulkaim tulkokkal tulkot',
            'kapocs': 'kapcsait kapcsok kapcsokat',
            'rézökör': 'rézökrökről rézökrök rézökröket',
        })

    def test_hosszusag_es_egyeb_tovaltas(self):
        self.ellenoriz({
            'balkéz': 'balkeze balkezedből balkezükben',
            'cserép': 'cserepein cserepek cserepet',
            'egér': 'egerek egerekkel egeret',
            'esztendő': 'esztendeik esztendeinknek esztendeit',
            'falu': 'falvaik falvaikat falvaikban',
            'fazék': 'fazekak fazekaitok fazekat',
            'gyapjú': 'gyapjat gyapjából gyapjának',
            'gyökér': 'gyökerestől gyökere gyökerük',
            'hév': 'hevében hevének hevétől',
            'hó': 'hava havat havának',
            'jó': 'javai javakban javaidnak',
            'kosár': 'kosarad kosarakba kosarából',
            'kő': 'köveiknek köveikben köveiket',
            'nyíl': 'nyilaival nyilakkal nyillal',
            'szamár': 'szamaraikat szamarat szamarán',
            'szén': 'szenek szenet szenekkel',
            'száj': 'szádra szátokból szátoktól',
            'szőlő': 'szőleinek szőlejébe szőlejét',
            'só': 'savai savával savát',
            'tér': 'tereken tereket teréről',
            'úr': 'uraik uraiknak uraitoknak',
            'út': 'Utad utaidnak utaimban',
        })

    def test_ritka_tovek_raggal(self):
        self.ellenoriz({
            'csodadolog': 'csodadolgaiban csodadolgaiból csodadolgaihoz',
            'csudadolog': 'csudadolgoknak csudadolgokban csudadolgokról csudadolgokból',
            'ín': 'inakkal inakban inaknak',
            'juhakol': 'juhaklokhoz juhaklokban juhaklokkal',
            'kézimalom': 'kézimalmokban kézimalmoknak kézimalmokhoz',
            'lé': 'levében levétől',
            'mennykő': 'mennyköveknek mennykövekkel mennykövekről',
            'rúd': 'rudaknak rudakhoz rudakkal',
            'tő': 'tövének tövében tövétől',
            'vasfazék': 'vasfazekakban vasfazekaknak vasfazekakkal',
            'vérmező': 'vérmezejének vérmezejében vérmezejéről',
            'öcs': 'öccsének öccsétől öccséhez öccséből',
            'önkéz': 'önkezével önkezében önkezétől',
            'őrtorony': 'őrtornyoktól őrtornyokban őrtornyokhoz',
        })

    def test_levenek_ige(self):
        for hely in ('1Krón 5:20', 'Zsolt 78:57', 'Zsolt 106:36'):
            with self.subTest(hely=hely):
                self.assertEqual(hibrid.to('levének'), 'lesz')
        self.assertEqual(hibrid.to('levében'), 'lé')

    def test_homonimak_es_kepzett_alakok(self):
        for alak in ('titkon', 'titkos', 'hasznos', 'használ', 'vétkes', 'álmodik', 'alma', 'havas',
                     'heves', 'szám', 'szánk', 'számlál', 'terem', 'levet', 'tövis', 'nyilt', 'torkolat',
                     'fejedelmi', 'hatalmas', 'alkalmas', 'szerelmes', 'irgalmaz'):
            self.assertEqual(hibrid.to(alak), alak, alak)
        for alak, vart in (('követek', 'követ'), ('álmodnak', 'álmod'), ('vétkezett', 'vétkezik'),
                           ('fészkelsz', 'fészkel'), ('után', 'után'), ('esztendei', 'esztendei')):
            self.assertEqual(hibrid.to(alak), vart, alak)
        self.assertIsNone(hibrid.tovalto_par('karját', hibrid.KIS, hibrid._TOVALTO_SZOTARI))
        self.assertIsNone(hibrid.tovalto_par('persze', hibrid.KIS, hibrid._TOVALTO_SZOTARI))

    def test_eredet_es_valtozat(self):
        e = hibrid.elemez('javai')
        self.assertEqual((e['szotari_alak'], e['modszer'], e['alapige'], e['regies_jegy']), ('jó', 'szabaly', '', ''))
        hibrid.valtozat('C')
        try:
            self.assertEqual(hibrid.to('vétkében'), 'vétke')
        finally:
            hibrid.valtozat('CK')



class RagosNakNekTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_koznevi_tobbesszam(self):
        self.assertEqual(hibrid.to('fűszereknek'), 'fűszer')

    def test_koznevi_birtokos_tobbesszam(self):
        self.assertEqual(hibrid.to('katonáinak'), 'katona')

    def test_koznevi_regies_birtokos(self):
        self.assertEqual(hibrid.to('szemöldökidnek'), 'szemöldök')

    def test_koznevi_birtokos(self):
        self.assertEqual(hibrid.to('szándékuknak'), 'szándék')

    def test_koznevi_egyenes_to(self):
        self.assertEqual(hibrid.to('tárháznak'), 'tárház')
        self.assertEqual(hibrid.to('varázslónak'), 'varázsló')
        e = hibrid.elemez('tárháznak')
        self.assertEqual((e['modszer'], e['szabaly_forras']),
                         ('szabaly', 'modell_ellenorizetlen'))

    def test_koznevi_ellenpeldak(self):
        self.assertEqual(hibrid.to('szövétnek'), 'szövétnek')
        self.assertEqual(hibrid.to('azonnal'), 'azonnal')

    def test_igei_ikes(self):
        self.assertEqual(hibrid.to('csudálkoznak'), 'csudálkozik')

    def test_igei_felteteles(self):
        self.assertEqual(hibrid.to('teljesednének'), 'teljesedik')

    def test_igei_felteteles_nem_ikes(self):
        self.assertEqual(hibrid.to('futnának'), 'fut')

    def test_igei_tobbesszam(self):
        self.assertEqual(hibrid.to('esznek'), 'eszik')
        self.assertEqual(hibrid.to('omlanak'), 'omlik')

    def test_igei_kotojos_es_ikes(self):
        self.assertEqual(hibrid.to('jönnének'), 'jön')
        self.assertEqual(hibrid.to('kifosztanak'), 'kifoszt')

    def test_igei_ellenpeldak(self):
        self.assertEqual(hibrid.to('neveljenek'), 'nevel')
        self.assertEqual(hibrid.to('szövétnek'), 'szövétnek')

    def test_nevi_massalhangzos(self):
        self.assertEqual(hibrid.to('Azúrnak'), 'Azúr')

    def test_nevi_nek(self):
        self.assertEqual(hibrid.to('Hadrielnek'), 'Hadriel')

    def test_nevi_maganhangzo(self):
        self.assertEqual(hibrid.to('Natániának'), 'Natánia')

    def test_nevi_ritka(self):
        self.assertEqual(hibrid.to('Hesronnak'), 'Hesron')
        self.assertEqual(hibrid.to('Daberáthnak'), 'Daberáth')

    def test_nevi_hosszu(self):
        self.assertEqual(hibrid.to('Mattánnak'), 'Mattán')

    def test_nevi_ellenpeldak(self):
        self.assertEqual(hibrid.to('istennek'), 'isten')
        self.assertEqual(hibrid.to('Lévinek'), 'Lévi')


class RagosBanValTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_ban_egyenes_to(self):
        self.assertEqual(hibrid.to('dűlőfélben'), 'dűlőfél')
        self.assertEqual(hibrid.to('akolban'), 'akol')

    def test_ban_birtokos_tobbesszam(self):
        self.assertEqual(hibrid.to('évkönyveiben'), 'évkönyv')
        self.assertEqual(hibrid.to('csűreidben'), 'csűr')

    def test_ban_tobbesszam(self):
        self.assertEqual(hibrid.to('bűbájakban'), 'bűbáj')

    def test_ban_igenevi_nevszo(self):
        self.assertEqual(hibrid.to('cselekvőiben'), 'cselekvő')

    def test_ban_tohoz_tartozo_veg(self):
        for w in ('azonban', 'lobban', 'robban'):
            with self.subTest(w=w):
                self.assertEqual(hibrid.to(w), w)

    def test_ban_kepzett_szo(self):
        for w in ('hatalmas', 'fejedelmi', 'szövevény'):
            with self.subTest(w=w):
                self.assertEqual(hibrid.to(w), w)

    def test_nevi_ban_kotojel(self):
        self.assertEqual(hibrid.to('Beth-Markabótban'), 'Beth-Markabót')

    def test_nevi_ben_kotojel(self):
        self.assertEqual(hibrid.to('Timnat-Héreszben'), 'Timnat-Héresz')

    def test_nevi_ban_osszetetel(self):
        self.assertEqual(hibrid.to('Gúr-Baálban'), 'Gúr-Baál')

    def test_nevi_ban_nem_tulajdonnev(self):
        self.assertEqual(hibrid.to('akolban'), 'akol')

    def test_nevi_ban_tohoz_tartozo_veg(self):
        self.assertEqual(hibrid.to('Azonban'), 'azonban')
        self.assertEqual(hibrid.to('lobban'), 'lobban')

    def test_nevi_ban_kepzett_szo(self):
        self.assertEqual(hibrid.to('fejedelmi'), 'fejedelmi')
        self.assertEqual(hibrid.to('hatalmas'), 'hatalmas')

    def test_val_maganhangzo(self):
        self.assertEqual(hibrid.to('drágakővel'), 'drágakő')

    def test_val_birtokos(self):
        self.assertEqual(hibrid.to('bűbájaival'), 'bűbáj')
        self.assertEqual(hibrid.to('seprőjével'), 'seprő')

    def test_val_egyszeru_hasonulas(self):
        self.assertEqual(hibrid.to('csókkal'), 'csók')
        self.assertEqual(hibrid.to('aranyövvel'), 'aranyöv')

    def test_val_tobbjegyu_hasonulas(self):
        self.assertEqual(hibrid.to('kőedénynyel'), 'kőedény')
        self.assertEqual(hibrid.to('kőedénnyel'), 'kőedény')

    def test_val_s_es_t_hasonulas(self):
        self.assertEqual(hibrid.to('késsel'), 'kés')
        self.assertEqual(hibrid.to('igyekezettel'), 'igyekezet')

    def test_val_lexikalizalt_es_kepzett(self):
        for w in ('azonnal', 'bizonnyal', 'fejedelmi', 'hatalmas'):
            with self.subTest(w=w):
                self.assertEqual(hibrid.to(w), w)

    def test_uj_szabaly_modszer_es_forras(self):
        e = hibrid.elemez('bűbájaival')
        self.assertEqual(e['szotari_alak'], 'bűbáj')
        self.assertEqual(e['modszer'], 'szabaly')
        self.assertEqual(e['szabaly_forras'], 'modell_ellenorizetlen')



class RegiMaiHasonulasTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_ny_korpusz_es_mai(self):
        self.assertEqual(hibrid.to('edénynyel'), 'edény')
        self.assertEqual(hibrid.to('edénnyel'), 'edény')

    def test_ly_korpusz_es_mai(self):
        self.assertEqual(hibrid.to('királylyal'), 'király')
        self.assertEqual(hibrid.to('királlyal'), 'király')

    def test_ty_nincs_korpusz_szintetikus_mag(self):
        # A korpuszban nincs tyty/tty + al/el; ez csak morfológiai egységpróba.
        self.assertEqual(hibrid._hasonult_nevszo_mag('kortytyal'), 'korty')
        self.assertEqual(hibrid._hasonult_nevszo_mag('korttyal'), 'korty')

    def test_gy_korpusz_es_mai(self):
        self.assertEqual(hibrid.to('hegygyel'), 'hegy')
        self.assertEqual(hibrid.to('heggyel'), 'hegy')

    def test_sz_korpusz_es_mai(self):
        self.assertEqual(hibrid.to('fűrészszel'), 'fűrész')
        self.assertEqual(hibrid.to('fűrésszel'), 'fűrész')

    def test_zs_korpusz_es_mai(self):
        self.assertEqual(hibrid.to('paizszsal'), 'paizs')
        self.assertEqual(hibrid.to('paizzsal'), 'paizs')

    def test_cs_kalapacs_nem_igazolhato_to(self):
        # A valódi táblában csak kalapácsnak a másik alak: 1 < 2.
        # Nyitott tétel; az igazolatlan tő kedvéért nem vágunk.
        self.assertEqual(hibrid.to('kalapácscsal'), 'kalapácscsal')
        self.assertEqual(hibrid.to('kalapáccsal'), 'kalapáccsal')

    def test_valodi_tobeli_kettozes(self):
        for w in ('gally', 'könny', 'hattyú', 'süllyed'):
            with self.subTest(w=w):
                self.assertEqual(hibrid.to(w), w)
        # A puszta formafelismerés nem igazolja az unattesztált galy tövet.
        self.assertEqual(hibrid.to('gallyal'), 'gallyal')

    def test_golyvaval_nem_hasonult(self):
        self.assertIsNone(hibrid._hasonult_nevszo_mag('golyvával'))



class HasonultMasAlakIgazolasTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_ket_mas_alak_igazol_szintetikus_lexikonban(self):
        # Ezek szándékosan szintetikus lexikonadatok, nem korpuszállítások.
        from unittest.mock import patch
        with patch.dict(hibrid.KIS, {'kalapácsot': 1, 'kalapácsa': 1}):
            self.assertEqual(hibrid.to('kalapácscsal'), 'kalapács')
            self.assertEqual(hibrid.to('kalapáccsal'), 'kalapács')

    def test_egy_mas_alak_nem_igazol(self):
        lex = {'kalapácsnak': 1, 'kalapácscsal': 1}
        self.assertEqual(hibrid._hasonult_mas_alakok('kalapács', 'kalapácscsal', lex),
                         ('kalapácsnak',))

    def test_input_nem_szamit_masodiknak(self):
        lex = {'kalapácsnak': 1, 'kalapácsot': 1}
        self.assertEqual(hibrid._hasonult_mas_alakok('kalapács', 'kalapácsnak', lex),
                         ('kalapácsot',))

    def test_ugyanazon_alak_gyakorisaga_nem_ket_alak(self):
        self.assertEqual(hibrid._hasonult_mas_alakok('kalapács', 'kalapácscsal',
                                                 {'kalapácsnak': 12}), ('kalapácsnak',))



    def test_kepzett_i_nem_masik_ragozott_alak(self):
        lex = {'erkölcsi': 1, 'erkölcsnek': 1}
        self.assertEqual(hibrid._hasonult_mas_alakok('erkölcs', 'erkölcscsel', lex),
                         ('erkölcsnek',))


class OtodikKorNakTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_normalizalt_czitera(self):
        self.assertEqual(hibrid.to('cziterának'), 'czitera')

    def test_normalizalt_tornacz(self):
        self.assertEqual(hibrid.to('tornáczának'), 'tornácz')

    def test_normalizalt_panczel(self):
        self.assertEqual(hibrid.to('pánczélnak'), 'pánczél')

    def test_normalizalt_tomlocz(self):
        self.assertEqual(hibrid.to('tömlöcznek'), 'tömlöcz')

    def test_normalizalt_utczak(self):
        self.assertEqual(hibrid.to('utczáinak'), 'utcza')

    def test_tobeli_veg_es_kepzett_szo(self):
        self.assertEqual(hibrid.to('szövétnek'), 'szövétnek')
        self.assertEqual(hibrid.to('dölyfösnek'), 'dölyfösnek')

    def test_igei_regies_mult(self):
        self.assertEqual(hibrid.to('virradának'), 'virrad')

    def test_igei_meglevo_lemma(self):
        self.assertEqual(hibrid.to('lankadnak'), 'lankad')

    def test_igei_masalak_igazolas(self):
        self.assertEqual(hibrid.to('megelőznek'), 'megelőz')
        self.assertEqual(hibrid.to('hajtatnak'), 'hajtatik')

    def test_igei_felszolito(self):
        self.assertEqual(hibrid.to('Gyűljenek'), 'gyűlik')

    def test_birtokos_tobbesszam(self):
        self.assertEqual(hibrid.to('húgaitoknak'), 'húg')
        self.assertEqual(hibrid.to('ajándékitoknak'), 'ajándék')

    def test_egyetlen_masalak_nem_igazol(self):
        self.assertEqual(hibrid.to('bámulnak'), 'bámulnak')
        self.assertFalse(hibrid._ot_bizonyitek('bámul', 'ige', 'bámulnak'))


class OtodikKorTolTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_tol_nagybetus_lexikon(self):
        self.assertEqual(hibrid.to('Ardtól'), 'Ard')

    def test_tol_magas_hangrend(self):
        self.assertEqual(hibrid.to('Aróertől'), 'Aróer')

    def test_tol_nevi_tobbesszam(self):
        self.assertEqual(hibrid.to('Aseráktól'), 'Asera')

    def test_tol_nevi_nyulas(self):
        self.assertEqual(hibrid.to('Beersebától'), 'Beerseba')

    def test_tol_igazolatlan_nev_valtozatlan(self):
        self.assertEqual(hibrid.to('Aczmontól'), 'Aczmontól')

    def test_tol_lexikalizalt_es_kepzett_ellenpelda(self):
        self.assertEqual(hibrid.to('mentől'), 'mentől')
        self.assertEqual(hibrid.to('előttől'), 'előttől')
        self.assertEqual(hibrid.to('attól'), 'attól')
        self.assertEqual(hibrid.to('alkotótól'), 'alkotótól')


class OtodikKorHozTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_hoz_mely(self):
        self.assertEqual(hibrid.to('barázdához'), 'barázda')

    def test_hez_magas(self):
        self.assertEqual(hibrid.to('ekéhez'), 'eke')

    def test_hoz_ajakkerekiteses(self):
        self.assertEqual(hibrid.to('malomkőhöz'), 'malomkő')
        self.assertEqual(hibrid.to('lépcsőkhöz'), 'lépcső')

    def test_hoz_tulajdonnev(self):
        self.assertEqual(hibrid.to('Kádes-Barneához'), 'Kádes-Barnea')

    def test_rossz_illeszkedes_nem_engedett_szintetikus(self):
        self.assertIsNone(hibrid._ot_ragos('malomkőhez'))
        self.assertIsNone(hibrid._ot_ragos('barázdáhöz'))

    def test_hoz_tobeli_es_kepzett_ellenpelda(self):
        self.assertEqual(hibrid.to('éhez'), 'éhez')
        self.assertEqual(hibrid.to('fölhoz'), 'föl')
        self.assertEqual(hibrid.to('kormányzó'), 'kormányzó')


class OtodikKorRolTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_rol_eredeti_helyesiras(self):
        self.assertEqual(hibrid.to('arczáról'), 'arcz')

    def test_rol_birtokos_tobbesszam(self):
        self.assertEqual(hibrid.to('bilincseimről'), 'bilincs')

    def test_rol_nevmas(self):
        self.assertEqual(hibrid.to('bármelyikről'), 'bármelyik')

    def test_rol_mely_es_magas(self):
        self.assertEqual(hibrid.to('csudákról'), 'csuda')
        self.assertEqual(hibrid.to('erdőkről'), 'erdő')

    def test_rol_lexikalizalt_ellenpeldak(self):
        self.assertEqual(hibrid.to('erről'), 'erről')
        self.assertEqual(hibrid.to('messziről'), 'messziről')

    def test_rol_kepzett_szo_es_korabbi_elemzes(self):
        self.assertEqual(hibrid.to('tanítóról'), 'tanító')
        self.assertEqual(hibrid.to('belülről'), 'belül')


class OtodikKorBizonyitekTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_kerekites_utolso_maganhangzo(self):
        self.assertTrue(hibrid._ot_hoz_illeszkedik('örömé', 'hez'))
        self.assertTrue(hibrid._ot_hoz_illeszkedik('gyűrűjé', 'hez'))
        self.assertFalse(hibrid._ot_hoz_illeszkedik('gyűrűjé', 'höz'))
        self.assertEqual(hibrid.to('szérűjéhez'), 'szérű')

    def test_onsajat_es_kepzos_alak_nem_ket_bizonyitek_szintetikus(self):
        eredeti = hibrid.KIS
        try:
            hibrid.KIS = {'tesztmaghoz': 2, 'tesztmagi': 4, 'tesztmagot': 1}
            self.assertFalse(hibrid._ot_bizonyitek('tesztmag', 'koz', 'tesztmaghoz'))
            hibrid.KIS['tesztmagban'] = 1
            self.assertTrue(hibrid._ot_bizonyitek('tesztmag', 'koz', 'tesztmaghoz'))
        finally:
            hibrid.KIS = eredeti

class Ku16NevszoTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def test_jel_es_esetrag(self):
        self.assertEqual(hibrid.to('Megtartónknak'), 'megtartó')
        self.assertEqual(hibrid.to('edényeikben'), 'edény')

    def test_ellenpeldak(self):
        self.assertEqual(hibrid.to('Aczmontól'), 'Aczmontól')
        self.assertIsNone(hibrid._ku16_nevszoi('harczol'))
        self.assertIsNone(hibrid._ku16_nevszoi('malomkőhez'))

    def test_tovabbi_esetragok(self):
        self.assertEqual(hibrid.to('lánczot'), 'láncz')
        self.assertEqual(hibrid.to('utczára'), 'utcza')
        self.assertEqual(hibrid.to('szolgáivá'), 'szolga')
        self.assertEqual(hibrid.to('szombatimat'), 'szombat')

    def test_ragozott_igek(self):
        self.assertEqual(hibrid.to('terítsék'), 'terít')
        self.assertEqual(hibrid.to('elfeledték'), 'elfeled')
        self.assertEqual(hibrid.to('kényszeríték'), 'kényszerít')
        self.assertEqual(hibrid.to('Üldözzem-é'), 'üldöz')
        self.assertEqual(hibrid.to('űzzenek'), 'űz')

    def test_targyas_mult(self):
        self.assertEqual(hibrid.to('Elhatározták'), 'elhatároz')
        self.assertEqual(hibrid.to('megmutatták'), 'megmutat')
        self.assertEqual(hibrid.to('mérték'), 'mérték')

    def test_tovek_utkozese(self):
        self.assertEqual(hibrid.to('patakból'), 'patak')
        self.assertEqual(hibrid.to('Harminczöt'), 'harmincöt')
        self.assertEqual(hibrid.to('Haggit'), 'Haggit')
        self.assertEqual(hibrid.to('hasadt'), 'hasad')
        self.assertEqual(hibrid.to('cselekvének'), 'cselekszik')


class Ku16FolytatasNevszoTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')
    def test_birtokos_tobbes(self):
        self.assertEqual(hibrid.to('gondolatitokat'),'gondolat')
        self.assertEqual(hibrid.to('borjaikat'),'borjú')
        self.assertEqual(hibrid.to('lovaitokat'),'ló')
        self.assertEqual(hibrid.to('atyáitokat'),'atya')
        self.assertIsNone(hibrid._ku16b_nevszoi('hordd','hordd'))
        self.assertNotEqual(hibrid.to('halmot'),'hal')
        self.assertNotEqual(hibrid.to('szarvait'),'szaru')


    def test_mas_esetrag(self):
        self.assertEqual(hibrid.to('bosszúból'),'bosszú')
        self.assertEqual(hibrid.to('Béth-Seántól'),'Béth-Seán')
        self.assertEqual(hibrid.to('deszkákból'),'deszka')
        self.assertEqual(hibrid.to('messziről'),'messziről')
        self.assertEqual(hibrid.to('nappal'),'nappal')


    def test_tobbes_targyrag(self):
        self.assertEqual(hibrid.to('ajtókat'),'ajtó')
        self.assertEqual(hibrid.to('vezetőket'),'vezető')
        self.assertEqual(hibrid.to('kősziklákat'),'kőszikla')
        self.assertEqual(hibrid.to('kőhalmokat'),'kőhalom')
        self.assertEqual(hibrid.to('Girzeusokat'),'Girzeusokat')
        self.assertEqual(hibrid.to('patakból'),'patak')


class Ku16FolytatasIgeTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')
    def test_felszolito(self):
        self.assertEqual(hibrid.to('Emlékezzetek'),'emlékezik')
        self.assertEqual(hibrid.to('hordozzatok'),'hordoz')
        self.assertEqual(hibrid.to('ölettessenek'),'ölettetik')
        self.assertIsNone(hibrid._ku16b_igei('házak','házak'))


class Ku16FolytatasTargyragTeszt(unittest.TestCase):
    def test_targyrag_igenév(self):
        hibrid.valtozat('CK')
        self.assertEqual(hibrid.to('bosszút'),'bosszú')
        self.assertEqual(hibrid.to('belsejét'),'belső')
        self.assertEqual(hibrid.to('elszáradt'),'elszárad')
        self.assertNotEqual(hibrid.to('becsület'),'becsül')
        self.assertNotEqual(hibrid.to('északon'),'ész')


class Ku16FolytatasNakTeszt(unittest.TestCase):
    def test_igei_nak(self):
        hibrid.valtozat('CK')
        self.assertEqual(hibrid.to('működnek'),'működik')
        self.assertEqual(hibrid.to('feküsznek'),'fekszik')
        self.assertNotEqual(hibrid.to('hamvadnak'),'hamu')
        self.assertIsNone(hibrid._ku16b_igei('házaknak','házak'))


class Ku16FolytatasMultTeszt(unittest.TestCase):
    def test_targyas_mult(self):
        hibrid.valtozat('CK')
        self.assertEqual(hibrid.to('vették'),'vesz')
        self.assertEqual(hibrid.to('megjelenték'),'megjelent')
        self.assertEqual(hibrid.to('megemésztették'),'megemészt')
        self.assertEqual(hibrid.to('egynek'),'egy')
        self.assertEqual(hibrid.to('hitnek'),'hit')


class Ku16FolytatasKkaTeszt(unittest.TestCase):
    def test_eredmenyhatarozo(self):
        hibrid.valtozat('CK')
        self.assertEqual(hibrid.to('dárdákká'),'dárda')
        self.assertEqual(hibrid.to('társokká'),'társ')
        self.assertEqual(hibrid.to('örökké'),'örökké')


class Ku16FolytatasNevmasTeszt(unittest.TestCase):
    def test_k1_k2_k3(self):
        hibrid.valtozat('CK')
        for a,t in [('mellettünk','mellett'),('helyettem','helyett'),('felettem','felett'),('körülöttök','körül'),('ellenünkre','ellen'),('okosabbaknak','okosabb'),('mélyebben','mélyebb'),('ugyanebben','ugyanez'),('ugyanabban','ugyanaz'),('mindabban','mindaz'),('mindenikőjöknek','mindenik'),('négyőjöknek','négy'),('önmagoknak','önmaga'),('mindnyájunknak','mindnyájan'),('magáéitól','maga'),('övéiket','övé')]:
            with self.subTest(alak=a): self.assertEqual(hibrid.to(a),t)
        self.assertEqual(hibrid.to('korábban'),'korábban')
        self.assertEqual(hibrid.to('gyakrabban'),'gyakrabban')
        self.assertEqual(hibrid.to('feleségestől'),'feleségestől')


class Ku16FolytatasUjSzamlaloTeszt(unittest.TestCase):
    def test_jeles_uj_talalatok(self):
        hibrid.valtozat('CK')
        self.assertEqual(hibrid.to('fogaikat'),'fog')
        self.assertEqual(hibrid.to('szárnyaikat'),'szárny')
        self.assertEqual(hibrid.to('szárazföldet'),'szárazföld')
        self.assertEqual(hibrid.to('Jóbbal'),'Jób')
        self.assertEqual(hibrid.to('mindennek'),'minden')


class Ku16FolytatasOszlopTeszt(unittest.TestCase):
    def test_alapige_orca(self):
        hibrid.valtozat('CK')
        for a,b in [('feldúlták','dúl'),('körülfogták','fog'),('lerombolták','rombol'),('felháboríták','háborít')]:
            with self.subTest(alak=a): self.assertEqual(hibrid.elemez(a)['alapige'],b)
        for a in ('orczádat','orczád','orczái','orcza','orczájok'):
            e=hibrid.elemez(a)
            with self.subTest(alak=a): self.assertEqual((e['szotari_alak'],e['szotari_alak_mai']),('orca','arc'))
        self.assertNotEqual(hibrid.elemez('orczájú')['szotari_alak'],'orca')
        self.assertEqual(hibrid.to('fogadnak'),'fogad')
        self.assertEqual(hibrid.elemez('nyolczvanöt')['szotari_alak'],'nyolczvanöt')
        self.assertNotEqual(hibrid.to('magukban'),'mag')


class Ku16FolytatasOsszetettTeszt(unittest.TestCase):
    def test_jel_rag_sor(self):
        hibrid.valtozat('CK')
        for a,t in [('házaitokból','ház'),('gondolataitokat','gondolat'),('bálványaitokat','bálvány'),('ihatták','ihat'),('mondhatták','mondhat'),('képtelenek','képtelen'),('fiainak','fiú')]:
            with self.subTest(alak=a): self.assertEqual(hibrid.to(a),t)
        self.assertNotEqual(hibrid.elemez('beszél')['alapige'],'szél')
        self.assertNotEqual(hibrid.elemez('lehet')['alapige'],'het')


class Ku16FolytatasHomonimaTeszt(unittest.TestCase):
    def test_nev_es_koznevi_homonima(self):
        hibrid.valtozat('CK')
        self.assertEqual(hibrid.to('Cziprusba'),'Cziprus')
        self.assertEqual(hibrid.to('Cziprust'),'Cziprus')
        self.assertEqual(hibrid.to('cziprust'),'cziprus')
        self.assertNotEqual(hibrid.to('ebben'),'ebb')
        self.assertNotEqual(hibrid.to('abban'),'abb')

    def test_birtokos_es_nevmas(self):
        hibrid.valtozat('CK')
        for a,t in [('bánatomat','bánat'),('gondolataitoknál','gondolat'),('valakiket','valaki'),('semmiket','semmi')]:
            with self.subTest(alak=a): self.assertEqual(hibrid.to(a),t)
        self.assertNotEqual(hibrid.to('halomból'),'hal')


class Ku16FolytatasTovaltoTanuTeszt(unittest.TestCase):
    def test_tovalto_mult_es_irasingadozas(self):
        hibrid.valtozat('CK')
        self.assertEqual(hibrid.to('hazamenének'),'hazamegy')
        self.assertEqual(hibrid.to('hazaméne'),'hazamegy')
        self.assertEqual(hibrid.to('hazament'),'hazamegy')
        self.assertEqual(hibrid.to('buzgólkodnak'),'buzgólkodik')
        self.assertNotEqual(hibrid.to('Halába'),'hal')


class Ku16FolytatasMaradekTanuTeszt(unittest.TestCase):
    def test_tovalto_es_osszetett_tobbes(self):
        hibrid.valtozat('CK')
        for a,t in [('juhaklokat','juhakol'),('mandragóra-bogyókat','mandragóra-bogyó'),('hamvvevőket','hamvvevő')]:
            with self.subTest(alak=a): self.assertEqual(hibrid.to(a),t)
        self.assertNotEqual(hibrid.to('pereczeket'),'Perecz')
        self.assertEqual(hibrid.elemez('megint')['alapige'],'')


class Ku16FolytatasZaroHomonimaTeszt(unittest.TestCase):
    def test_homonima_es_birtokjel(self):
        hibrid.valtozat('CK')
        self.assertEqual(hibrid.to('üstökénél'),'üstökénél')
        self.assertEqual(hibrid.to('elveszt'),'elveszt')
        self.assertEqual(hibrid.to('kiveszt'),'kiveszt')
        self.assertEqual(hibrid.elemez('kiveszt')['alapige'],'veszt')
        self.assertEqual(hibrid.to('elvesz'),'elvesz')
        self.assertEqual(hibrid.to('magáéitól'),'maga')


if __name__ == '__main__':
    unittest.main(verbosity=2)
