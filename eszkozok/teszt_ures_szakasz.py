#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_ures_szakasz.py — az üres szakasz kapu (`eszkozok/ures_szakasz.py`) tesztje.

Az ismerten jó és rossz esetek: üres szakasz (címsor + bevezető) → HIBA; tartalommal → nem HIBA;
csak „nincs adat” mondattal → jelzett_hiany; az alszakaszok helyes kezelése (a szülő nem üres, a
saját bevezetővel nem rendelkező alszakasz üres). A mintaillesztést is ez ellenőrzi (a helyőrzők
a sablonmondatban bármilyen szöveggel illeszkednek). Futtatás: python eszkozok/teszt_ures_szakasz.py

F241-KI16 (adatsor-elv): a kapu a friss lapokon 6 téves HIBÁT adott (1.1 „A keresés tárgya”, 4.7 és
4.8 „Versenkénti jelentés”), mert az adatot hordozó sablonsort (az 1.1 szószám-bekezdését, a Strong-
számos jelentés-sorokat) bevezető sablonmondatnak vette. A javítás elve (ures_szakasz.py docstringje):
az adatsor-sablon (sűrűn kitöltött, vagy rövid és azonosító-típusú helyőrzős) tartalom, nem
bevezető. A régi, a kapu eredeti szándékát kifejező helyőrzős-bevezető teszt (test_helyorzo_illesztes)
a határt tudatosan így rögzíti: a kevés helyőrzős, hosszabb vezérmondat továbbra is bevezető (a
kapu célja, hogy a hiányzó táblázatot jelezze), csak az adatsűrű sor számít tartalomnak; a
sűrűség és a rövid azonosítós ág új tesztjei (alul, test_adatsor_*) rögzítik az elvet, a kontroll-
tesztek pedig, hogy a valóban üres szakasz és a kimondott hiány változatlan.
"""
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
import ures_szakasz as USZ  # noqa: E402

SABLON_FEJ = 'kulcs\tmondat\tparameterek'
BEVEZETO = 'Ez a bevezető mondat a kilencedik szakaszhoz, elég hosszú ahhoz, hogy felismerhető legyen.'
NINCS_ADAT = 'A vizsgált helyekhez ez a szócikk nem közöl értelmező tanút.'
# Helyőrzős sablon: a {…} helyén bármilyen szöveg állhat.
HELYORZOS = 'A motívum {n} igehelyen fordul elő, {konyvek} bibliai könyvben.'


# A valós sablonsorok (adat/lapgen_sablonok.tsv) szó szerint, a három oszlopban (kulcs, mondat, paraméterek).
VALOS_SABLONOK = (
    'd11.targy\tA keresés tárgyát [{cim}](#{horgony}) határozza meg. A keresés {elemek|, | és } terjedt ki. '
    'A szavakat {szakasz|a}.{forrasok}., a kizárás okait {szakasz|a}.{kiesett}., a megmaradt helyeket '
    '{szakasz|a}.{maradt}. pont ismerteti.\tcim:lathato, horgony:horgony, elemek:lista(lathato), szakasz:szam, '
    'forrasok:szam, kiesett:szam, maradt:szam\n'
    's4.p9.mutato\tA versenkénti jelentést a [{szam}. {cim}](#{horgony}) táblázatának „{oszlop}” oszlopa '
    'mutatja; a szó további előfordulásaihoz külön szóismertetés tartozik. Forrás: {forras}.\t'
    'szam:szam, cim:lathato, horgony:horgony, forras:nev(forras), oszlop:lathato\n'
    's4.p9.kov.mind\tA szavak jelentése a motívum minden helyén egyértelmű.\t-\n'
    's4.p9.sor.gorog\t**{szo}** · {strong} · {n} újszövetségi hely: {reszek|, } · [szó-lap](/szo/{strong})\t'
    'szo:lathato, strong:strong, n:szam, reszek:lista(lathato)\n'
    's4.p9.sor.heber\t**{szo}** · {strong} · {n} ószövetségi hely: {reszek|, } · [szó-lap](/szo/{strong})\t'
    'szo:lathato, strong:strong, n:szam, reszek:lista(lathato)\n'
    's4.p9.sor.nincs.gorog\t**{szo}** · {strong} · a motívumnak nincs újszövetségi helye ezzel a szóval.\t'
    'szo:lathato, strong:strong\n'
    's4.p7.tabla_cim.gorog\t**{strong} — {szo}** · A Strong-féle bővített szólista héber megfelelői ({n}):\t'
    'strong:strong, szo:lathato, n:szam\n'
    's4.p7.tabla_cim.heber\t**{strong} — {szo}** · A Strong-féle bővített szólista görög megfelelői ({n}):\t'
    'strong:strong, szo:lathato, n:szam\n'
    's4.p7.tabla_cim.gorog.csak_strong\t**{strong}** · A Strong-féle bővített szólista héber megfelelői ({n}):\t'
    'strong:strong, n:szam\n'
    's4.p7.tabla_cim.heber.csak_strong\t**{strong}** · A Strong-féle bővített szólista görög megfelelői ({n}):\t'
    'strong:strong, n:szam\n'
    'e2.ubs.mt\t{elem} *(a héber szöveg versszámozása szerint: {vers})*\telem:lathato, vers:igehely\n'
)


def sablon_szoveg(torzs):
    return '# c\n%s\n%s\n' % (SABLON_FEJ, torzs)


class UresSzakaszTeszt(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='ures_szakasz_')
        self.ir('adat/lapgen_sablonok.tsv', sablon_szoveg(
            's9.bevezeto\t%s\ns9.tanu.nincs\t%s\ns9.osszegzo\t%s\n%s' %
            (BEVEZETO, NINCS_ADAT, HELYORZOS, VALOS_SABLONOK)))
        self.sb = USZ.sablonok(self.root)

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def ir(self, ut, szoveg):
        p = os.path.join(self.root, *ut.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def ellenoriz(self, szoveg):
        uresek, jelzett = USZ.lap_ellenoriz(szoveg, self.sb)
        return {c for _n, c in uresek}, {c for _n, c in jelzett}

    # --- esetek
    def test_ures_szakasz_hiba(self):
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n## Kolofon\n\nzáró tartalom\n'
               % BEVEZETO)
        uresek, jelzett = self.ellenoriz(lap)
        self.assertIn('9. Hatástörténet', uresek)
        self.assertNotIn('9. Hatástörténet', jelzett)

    def test_ures_alcim_nem_tolti_meg_a_szulot(self):
        # a független ellenőr E5 lelete: a puszta alcím (tartalom nélkül) nem tartalom; a szülő bevezetővel üres
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n### Ókori értelmezők\n\n## Kolofon\n\nzáró tartalom\n'
               % BEVEZETO)
        uresek, jelzett = self.ellenoriz(lap)
        self.assertIn('9. Hatástörténet', uresek)
        self.assertNotIn('Ókori értelmezők', uresek)          # a bevezető nélküli alcím maga nem hiba

    def test_alszakasz_kimondott_hianya_a_szulot_jelzetté_teszi(self):
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n### Ókori értelmezők\n\n%s\n\n## Kolofon\n\nzáró\n'
               % (BEVEZETO, NINCS_ADAT))
        uresek, jelzett = self.ellenoriz(lap)
        self.assertNotIn('9. Hatástörténet', uresek)
        self.assertIn('9. Hatástörténet', jelzett)
        self.assertIn('Ókori értelmezők', jelzett)

    def test_tartalmas_alszakasz_a_szulot_is_megtolti(self):
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n### Ókori értelmezők\n\n#### Vulgata\n\n| a | b |\n\n'
               '## Kolofon\n\nzáró\n' % BEVEZETO)
        uresek, jelzett = self.ellenoriz(lap)
        self.assertNotIn('9. Hatástörténet', uresek | jelzett)

    def test_tartalommal_nem_hiba(self):
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n| A | B |\n|---|---|\n| x | y |\n\n'
               '## Kolofon\n' % BEVEZETO)
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertNotIn('9. Hatástörténet', uresek)

    def test_csak_nincs_adat_jelzett_hiany(self):
        lap = '# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n## Kolofon\n' % NINCS_ADAT
        uresek, jelzett = self.ellenoriz(lap)
        self.assertNotIn('9. Hatástörténet', uresek)
        self.assertIn('9. Hatástörténet', jelzett)

    def test_alszakaszok(self):
        # A „## 2.”-nek van alszakasza (nem üres); az „### Alfa” csak bevezetőből áll (üres).
        lap = ('# 📖 TESZT\n\n## 2. Szótári háttér\n\n### Alfa\n\n%s\n\n### Béta\n\n'
               '## 3. Következő\n' % BEVEZETO)
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertIn('Alfa', uresek)
        self.assertNotIn('2. Szótári háttér', uresek)

    def test_helyorzo_illesztes(self):
        # A {n} és {konyvek} helyőrzők helyén bármilyen szöveg áll: ez is sablonmondat. F241-KI16: a
        # kevés helyőrzős (2 helyőrző a ~40 szó szerinti betűhöz, sűrűség < 1/16), a táblázatot
        # vezető mondat továbbra is bevezető, nem adatsor; az adatsűrű sor más eset (test_adatsor_*).
        lap = ('# 📖 TESZT\n\n## 2. Szótári háttér\n\nA motívum 11 igehelyen fordul elő, '
               '6 bibliai könyvben.\n\n## 3. Következő\n')
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertIn('2. Szótári háttér', uresek)

    def test_csak_cimsor_nem_hiba(self):
        # A bevezető nélküli, csak címsorból álló szakasz (pl. átirányítás) nem üres.
        lap = '# 📖 TESZT\n\n#### 4.11. Visszhang (l. [9. Hatástörténet](#9))\n\n#### 4.12. Más\n'
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertNotIn('4.11. Visszhang (l. [9. Hatástörténet](#9))', uresek)

    def test_olvasoi_jelolos_regi_bevezeto(self):
        # A régi lap régi bevezetője („<!-- olvasói -->” jelölő, a mai sablontáblában nem áll) is
        # bevezető: a szakasz csak címsorból + ilyen mondatból áll, tehát üres (HIBA).
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n'
               'A szakasz azt mutatja, hogyan olvasták a motívum láncát a legkorábbi fordítók.<!-- olvasói -->\n\n'
               '## Kolofon\n\nzáró tartalom\n')
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertIn('9. Hatástörténet', uresek)

    def test_olvasoi_jelolos_regi_bevezeto_ures_blokkal(self):
        # A régi bevezető + „üres blokk” jelölő: kimondott hiány (jelzett_hiany), nem üres (HIBA).
        lap = ('# 📖 TESZT\n\n## 13. Károli-megfelelők\n\n'
               'A motívum igehelyein a Károli-fordítás ezekkel a szavakkal adja vissza.<!-- olvasói -->\n\n'
               '<!-- ÜRES-BLOKK: Károli-megfelelők | javaslat -->\n'
               '*(üres blokk: javaslat; a hiány nincs kitöltve gyenge vagy asszociatív anyaggal)*\n\n'
               '## Kolofon\n\nzáró tartalom\n')
        uresek, jelzett = self.ellenoriz(lap)
        self.assertNotIn('13. Károli-megfelelők', uresek)
        self.assertIn('13. Károli-megfelelők', jelzett)

    # --- F241-KI16: az adatsor-sablon tartalom, nem bevezető (a valós szerkezetből, rövidítve)
    def test_adatsor_1_1_keresés_tárgya(self):
        # a HAMART-001 1.1-je: egyetlen számlálós bekezdés (hivatkozás, szószám, szópárok)
        lap = ('# 📖 TESZT\n\n### 1.1. A keresés tárgya\n\n'
               'A keresés tárgyát [Mi tartozik ide, és mi nem](#mi-tartozik-ide) határozza meg. A keresés '
               '8 héber szóra, 5 görög szóra és 3 szópárra terjedt ki. A szavakat az 1.2., a kizárás okait '
               'az 1.3., a megmaradt helyeket az 1.4. pont ismerteti.\n\n### 1.2. A keresés forrásai\n')
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertNotIn('1.1. A keresés tárgya', uresek)

    def test_adatsor_4_7_gorog_jelentessorok(self):
        # a HAMART-001 4.7-je: bevezető + mutató + szavanként egy sor Stronggal, helyszámmal, szó-lap-linkkel
        lap = ('# 📖 TESZT\n\n#### 4.7. Versenkénti jelentés\n\n'
               'A versenkénti jelentést a [2. Előfordulások](#2-előfordulások) táblázatának „Az Egyesült '
               'Bibliatársaságok szótára szerinti jelentés” oszlopa mutatja; a szó további előfordulásaihoz külön '
               'szóismertetés tartozik. Forrás: az UBS Dictionary of New Testament Greek.\n\n'
               '**διαφθείρω (diaftheiró)** · G1311 · 1 újszövetségi hely: 1 helyen több lehetséges jelentés · '
               '[szó-lap](/szo/G1311)\n\n'
               '**ἐπικατάρατος (epikataratosz)** · G1944 · 1 újszövetségi hely: 1 helyen egy jelentés · '
               '[szó-lap](/szo/G1944)\n\n#### 4.8. Más\n')
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertNotIn('4.7. Versenkénti jelentés', uresek)

    def test_adatsor_4_8_heber_jelentessorok_bevezetovel(self):
        # a HAMART-001 4.8-ja: a következtető mondat („olvasói”) + mutató + héber sorok
        lap = ('# 📖 TESZT\n\n#### 4.8. Versenkénti jelentés\n\n'
               'A szavak jelentése a motívum helyein szinte mindenütt egyértelmű.<!-- olvasói -->\n\n'
               'A versenkénti jelentést a [2. Előfordulások](#2-előfordulások) táblázatának „Az Egyesült '
               'Bibliatársaságok szótára szerinti jelentés” oszlopa mutatja; a szó további előfordulásaihoz külön '
               'szóismertetés tartozik. Forrás: az UBS Dictionary of Biblical Hebrew.\n\n'
               '**אָבַל (ával)** · H0056 · 3 ószövetségi hely: 2 helyen egy jelentés, 1 helyhez a szótár nem '
               'rendel jelentést · [szó-lap](/szo/H0056)\n\n#### 4.9. Más\n')
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertNotIn('4.8. Versenkénti jelentés', uresek)

    def test_adatsor_rovid_azonositos_sablon(self):
        # az `e2.ubs.mt` típusú sor: rövid, igehely-típusú helyőrzővel: adatsor
        lap = ('# 📖 TESZT\n\n## 2. Szótári háttér\n\n'
               'Gen 3:16 *(a héber szöveg versszámozása szerint: Gen 3:17)*\n\n## 3. Következő\n')
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertNotIn('2. Szótári háttér', uresek)

    def test_tabla_cim_felvezeto_tabla_nelkul_hiba_tablaval_rendben(self):
        # a kettősponttal záruló táblázatcím felvezető (bevezető), nem adatsor, mind a négy sablonra
        for cim in ('**G1311 — διαφθείρω (diaftheiró)** · A Strong-féle bővített szólista héber megfelelői (7):',
                    '**H0056 — אָבַל (ával)** · A Strong-féle bővített szólista görög megfelelői (2):',
                    '**G1311** · A Strong-féle bővített szólista héber megfelelői (7):',
                    '**H0056** · A Strong-féle bővített szólista görög megfelelői (2):'):
            ures = '# 📖 TESZT\n\n#### 4.7. Szólista\n\n%s\n\n#### 4.8. Más\n' % cim
            teli = '# 📖 TESZT\n\n#### 4.7. Szólista\n\n%s\n\n| a | b |\n|---|---|\n| x | y |\n\n#### 4.8. Más\n' % cim
            self.assertIn('4.7. Szólista', self.ellenoriz(ures)[0], cim)
            self.assertNotIn('4.7. Szólista', self.ellenoriz(teli)[0], cim)

    # --- kontrollok: a valóban üres szakasz és a kimondott hiány változatlan
    def test_kontroll_valoban_ures_4_7_tovabbra_hiba(self):
        # a 4.7 bevezetője és mutatója adat nélkül (a jelentéssorok hiányoznak): HIBA
        lap = ('# 📖 TESZT\n\n#### 4.7. Versenkénti jelentés\n\n'
               'A szavak jelentése a motívum minden helyén egyértelmű.<!-- olvasói -->\n\n'
               'A versenkénti jelentést a [2. Előfordulások](#2-előfordulások) táblázatának „Az Egyesült '
               'Bibliatársaságok szótára szerinti jelentés” oszlopa mutatja; a szó további előfordulásaihoz külön '
               'szóismertetés tartozik. Forrás: az UBS Dictionary of New Testament Greek.\n\n#### 4.8. Más\n')
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertIn('4.7. Versenkénti jelentés', uresek)

    def test_kontroll_kimondott_hiany_valtozatlan(self):
        # a „nincs ilyen helye” jelentéssor kimondott hiány (jelzett_hiany), nem üres és nem tartalom
        lap = ('# 📖 TESZT\n\n#### 4.7. Versenkénti jelentés\n\n'
               'A szavak jelentése a motívum minden helyén egyértelmű.<!-- olvasói -->\n\n'
               '**διαφθείρω (diaftheiró)** · G1311 · a motívumnak nincs újszövetségi helye ezzel a szóval.\n\n'
               '#### 4.8. Más\n')
        uresek, jelzett = self.ellenoriz(lap)
        self.assertNotIn('4.7. Versenkénti jelentés', uresek)
        self.assertIn('4.7. Versenkénti jelentés', jelzett)


if __name__ == '__main__':
    unittest.main(verbosity=1)
