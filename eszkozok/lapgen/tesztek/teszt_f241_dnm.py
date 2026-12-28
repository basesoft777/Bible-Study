"""F241-KI23.26, JAVÍTÁS 3 (DT-F241dnm): az olvasói leletek sablon- és generátorjavításai, pontonként egy teszttel.

A tesztek szakaszonként számolnak (`szakasz`), egész lapot nem generálnak. Futtatás:
    python eszkozok/lapgen/tesztek/futtat.py f241_dnm
"""
import re
import sys
import unicodedata
import unittest

import kozos
import heber_kiejtes
import kiejtes_szoveg
from lapgen import bemenet, fo, konfig, munkaszo
from lapgen.bemenet import gerinc as gerinc_be
from lapgen.bemenet import kartya as kartya_be
from lapgen.bemenet import motivum as motivum_be
from lapgen.bemenet import szavak as szavak_be
from lapgen.bemenet import szotari as szotari_be
from lapgen.bemenet import ubs as ubs_be
from lapgen.bemenet.bdb_jelek import b84_bdb_jelek
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.megjelenites.md.iro import MEGJEGYZES, Lapiro
from lapgen.szamitas import kolofon as kolofon_sz
from lapgen.szamitas import szocikkek as szocikkek_sz
from lapgen.szamitas import szotari_nave
from lapgen.szoveg import MotivumId, Strong

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

HAM, IST = 'HAMART-001', 'ISTENTISZT-001'
_B, _MODELL, _SOROK = [], {}, {}


def b():
    if not _B:
        _B.append(bemenet.Bemenet(kozos.GYOKER))
    return _B[0]


def modell(azonosito, nev):
    if (azonosito, nev) not in _MODELL:
        leiro = next(x for x in fo.szakaszrend().mind() if x.azonosito == nev)
        m = leiro.szamit(fo.Kornyezet(b(), MotivumId(azonosito), fo.Mod.MUNKA))
        if leiro.kapu is not None:
            leiro.kapu(m)
        _MODELL[(azonosito, nev)] = m
    return _MODELL[(azonosito, nev)]


def nfc(s):
    return unicodedata.normalize('NFC', s)


def szakasz(azonosito, nev):
    """Egy szakasz látható sorai (NFC) a táblajegyzetek lépése után, egész lap nélkül."""
    if (azonosito, nev) not in _SOROK:
        rend = fo.szakaszrend()
        m = modell(azonosito, nev)
        pontok = szocikkek_sz.pont_szamozas(modell(azonosito, 'szocikkek')) if nev in ('szocikkek', 'hatastortenet') else {}
        keret = fo.Keret(bemenet.nyelv(b()), MotivumId(azonosito), rend, fo._ts(None, b().olvasasi_naplo()), fo.Mod.MUNKA,
                         b(), None, pontok)
        iro = Lapiro()
        leiro = next(x for x in rend.mind() if x.azonosito == nev)
        leiro.megjelenit(iro, m, keret, fo._forrasok(b(), bemenet.b01_licencek(b()), frozenset()))
        _SOROK[(azonosito, nev)] = [nfc(re.sub(r'<!--.*?-->', '', ''.join(
            s.szoveg[k:v] for k, v, f in s.tartomanyok if f != MEGJEGYZES))).rstrip() for s in munkaszo.tabla_jegyzetek(iro.kesz())]
    return _SOROK[(azonosito, nev)]


def sor(azonosito, nev, eleje):
    talalt = [s for s in szakasz(azonosito, nev) if s.startswith(nfc(eleje))]
    assert talalt, '%s %s: nincs „%s” kezdetű sor' % (azonosito, nev, eleje)
    return talalt[0]


class Bemenet(unittest.TestCase):
    def test_1_a_nave_a_tartomany_verseit_szamolja(self):
        f = szocikkek_sz.forrasok(b(), MotivumId(HAM))
        m = szotari_nave.szamit(f, MotivumId(HAM))
        atok = m.temak[0]
        self.assertEqual((len(atok.motivumversek), atok.temavers), (8, 51))
        self.assertIn('1Móz 4:11', [v.kod for v in atok.motivumversek])
        self.assertTrue(any([v.kod for v in a.versek] == ['1Móz 4:11', '1Móz 4:12', '1Móz 4:14'] for a in atok.altetelek))

    def test_5_az_ubs_jelentes_a_szo_helye_szerint(self):
        dbh = ubs_be.b33_ubs_dbh(b())
        self.assertEqual(len(dbh.lexidek('H7121', '1Móz 4:26')), 2)
        self.assertEqual(dbh.lexidek('H7121', '1Móz 4:26', (1, 2)), ['006562001001000'])   # to cry out
        self.assertEqual(dbh.lexidek('H7121', '1Móz 4:26', (0, 2)), ['006562001009000'])   # to name
        self.assertEqual(dbh.lexidek('H7121', '1Móz 4:26', (0, 3)), dbh.lexidek('H7121', '1Móz 4:26'))   # nem illeszthető

    def test_9_a_kifejezes_azonositja_a_peldahelyet(self):
        g = gerinc_be.gerinc(b())
        for strong in ('H7121', 'H8034'):
            self.assertGreaterEqual(g.token_szam('1Móz 4:26', strong), 2)
            self.assertFalse(kartya_be.pelda_ketes_szo(g, '1Móz 4:26', strong))
            self.assertTrue(kartya_be.pelda_ketes_szo(g, '1Kir 18:24', strong))
        # a kivétel alapja a szótár szövege: közvetlenül az idézet előtt a formula áll (a mássalhangzók szerint)
        with open(kozos.GYOKER + '/konkordancia/BDB_teljes_unabridged.tsv', encoding='utf-8') as f:
            szocikk = {s.split('\t')[0]: s for s in f if s.startswith(('H7121\t', 'H8034\t'))}
        for strong, elotte in (('H8034', 'in phrase'), ('H7121', 'call with name of')):
            i = szocikk[strong].index('Gen 4:26')
            self.assertIn(elotte, szocikk[strong][i - 70:i], strong)

    def test_21_az_ures_javitott_alak_kiveszi_az_elemet(self):
        def tabla(*sorok):
            return kozos.tsv(('strong', 'forras_alak', 'javitott_alak', 'indoklas', 'proveniencia'), *sorok)
        self.assertEqual(szotari_be.sece_javitas_ertelmez(tabla(('G1941', 'x', '', 'a versben nem fordítás', 'manual'))),
                         {('G1941', 'x'): ''})
        for indok in ('', ' '):
            with self.assertRaises(BemenetHiba):
                szotari_be.sece_javitas_ertelmez(tabla(('G1941', 'x', '', indok, 'manual')))
        with self.assertRaises(BemenetHiba):
            szotari_be.sece_javitas_ertelmez(tabla(('G1941', 'x', ' ', 'ok', 'manual')))

    def test_32_a_kamecos_kotoszo_kiejtese(self):
        """A TAHOT „va.” kötőszava á-val; a קִרְאוּ „kireú” marad: a szerkesztő rögzített döntése (DT430, R3)."""
        k = szavak_be.kiejtes(b())
        self.assertEqual(k.szoveg_heber_kiejtes('יָד וָשֵׁם טוֺב').ertek, 'jád vásém tóv')
        self.assertEqual(k.szoveg_heber_kiejtes('וְשֵׁם').ertek, 'vesém')
        self.assertEqual(kiejtes_szoveg.heber_kiejtes('וָשֵׁם'), 'vásém')
        self.assertEqual(heber_kiejtes.kiejt('קִרְאוּ'), 'kireú')

    def test_33_a_felso_index_ezsaias_reszet_jeloli(self):
        def csere(s):
            for rx, uj in kartya_be._BDB_CSERE:
                s = rx.sub(uj, s)
            return s
        self.assertEqual(csere('Pu`al (Ezékiel és Ézs^2) perfectum'), 'Pu`al (Ezékiel és a második Ézsaiás) perfectum')
        self.assertEqual(csere('Ezékielnél, Ézs^2, 3-nál, a Zsoltárokban'),
                         'Ezékielnél, a második és a harmadik Ézsaiásnál, a Zsoltárokban')
        self.assertEqual(csere('az Ézs^2-ben és Jóbnál'), 'a második Ézsaiásban és Jóbnál')
        self.assertEqual(csere('29:23; Ézs^3, 24:15'), '29:23; a harmadik Ézsaiás, 24:15')   # a 24:15 nem index

    def test_23_az_infinitivus_absolutus_nem_nevszoi_allapot(self):
        jelek = {j.jel: j.feloldas.ertek for j in b84_bdb_jelek(b())}
        self.assertIn('nem névszói állapot', jelek['infinitivus absolutus'])
        rx = kartya_be._bdb_jel_mintak(tuple((j.jel, j.csoport, j.olvasoi) for j in b84_bdb_jelek(b())))[0]
        self.assertEqual([m.group(1) for m in rx.finditer('infinitivus absolutus אָרוֺר, status absolutus, absolutus')],
                         ['infinitivus absolutus', 'status absolutus', 'absolutus'])


class DontesiUt(unittest.TestCase):
    def test_7_a_vizsgalt_versekrol_indulo_kereszthivatkozas(self):
        self.assertIn('a motívum igehelyeiről vagy a vizsgált versekről más versekre mutatnak',
                      sor(IST, 'dontesi_ut', '| Kereszthivatkozások |'))
        self.assertIn('a motívum igehelyeiről más versekre mutatnak', sor(HAM, 'dontesi_ut', '| Kereszthivatkozások |'))

    def test_27_a_szotari_kereses_a_ket_igere_futott(self):
        self.assertIn('ahol a héber és a görög szótár a két igénél (קָרָא (kárá), ἐπικαλέω (epikaleó)) egy verset idéz',
                      sor(IST, 'dontesi_ut', '| A szótárak idézőhelyei |'))
        self.assertIn('ahol a szótár a következő szavaknál egy verset idéz: ', sor(HAM, 'dontesi_ut', '| A szótárak idézőhelyei |'))

    def test_ismert_2_a_kulon_szokeresesek(self):
        s = sor(HAM, 'dontesi_ut', 'Külön szókeresés')
        for szo in ('אָלַח (álach)', 'καταράομαι (kataraomai)'):
            self.assertIn(szo, s)


class Elofordulasok(unittest.TestCase):
    def test_5_a_kiirt_alak_jelentese(self):
        s = sor(IST, 'elofordulasok', '| [1Móz 4:26]')
        self.assertIn('kiáltani', s)
        self.assertNotIn('nevezni', s)
        s = sor(IST, 'elofordulasok', '| [Jóel 2:32]')
        self.assertIn('elismerni', s)
        self.assertNotIn('magához hívni', s)

    def test_9_a_szem_pontja(self):
        self.assertIn('név: Isten megjelölése', sor(IST, 'elofordulasok', '| [1Móz 4:26]'))
        self.assertRegex(sor(IST, 'elofordulasok', '| [1Kir 18:24]'), r'\(vesém\): —')


class Szocikkek(unittest.TestCase):
    def test_t1_a_tobbi_szo_szama_a_lap_tablajabol(self):
        m = modell(HAM, 'szocikkek')
        targyalt = {szo.strong for x in m.karoli.megfelelok.merheto for szo in x.szavak}
        self.assertEqual(m.karoli.megfelelok.tobbi, len({s.szo.strong for s in m.attekintes} - targyalt))
        szoveg = '\n'.join(szakasz(HAM, 'szocikkek'))
        self.assertIn('A többi 11 szó egyenként kevesebb mint 3 olyan helyen áll, amelyet egyedül hordoz, így', szoveg)

    def test_t3_a_gorog_szavak_az_otodik_szakaszban(self):
        for lap in (HAM, IST):
            s = sor(lap, 'szocikkek', '*A görög szó és a héber szó')
            self.assertIn('az 5. szakasz (A Septuaginta görög megfelelői) versenként egy héber kulcsszó görög '
                          'megfelelőjét közli', s)   # DT-F241dnz

    def test_12_a_csaladmondat_minden_helyet_felsorol(self):
        s = next(x for x in szakasz(HAM, 'szocikkek') if x.startswith('Az Újszövetség görög szavai a görög Bibliában'))
        self.assertIn('(1Móz 3:14, 1Móz 3:17, 1Móz 4:10-11, 1Móz 5:29, 1Móz 12:3, 5Móz 28:18)', s)

    def test_ismert_12_az_ala_a_gorog_szo_felol(self):
        s = next(x for x in szakasz(HAM, 'szocikkek') if x.startswith('A görög Biblia a héber szavakat'))
        self.assertIn('Az אָלָה (álá) a görög szó felől kapcsolódik: a kétnyelvű szótárban a κατάρα (katara) héber '
                      'megfelelői között ez a szóalak szerepel; saját görög megfelelőit a szólista nem adja meg.', s)

    def test_13_a_szotari_resz_szavai(self):
        s = sor(HAM, 'szocikkek', 'A szótári rész héber szavai: ')
        self.assertTrue(s.endswith('A motívum szavai közül itt nem kap külön szótári pontot: דַּרְדַּר (dardar).'), s)
        sor(IST, 'szocikkek', 'A motívumot hordozó héber szavak: קָרָא (kárá) és שֵׁם (sém).')

    def test_24_a_sem_gorog_megfeleloje(self):
        self.assertEqual(sor(IST, 'szocikkek', 'A שֵׁם (sém) a motívum'),
                         'A שֵׁם (sém) a motívum 16 ószövetségi versében áll; a motívum újszövetségi szava nem ennek a '
                         'párja. A 16 ószövetségi helyből 15-ben az ὄνομα (onoma) áll.')

    def test_28_a_szotar_altal_nem_idezett_hely(self):
        for lap in (HAM, IST):
            szoveg = '\n'.join(szakasz(lap, 'szocikkek'))
            self.assertIn('a jelentéspont szerkesztői hozzárendelés, vagy nem áll jelentéspont', szoveg)
            self.assertNotIn('ott nem rendelhető hozzá szótári jelentés', szoveg)

    def test_ismert_133_az_arami_szo_onallo(self):
        szoveg = '\n'.join(szakasz(IST, 'szocikkek'))
        self.assertIn('· שֻׁם (sum) · arámi** *(önálló arámi szó)*', szoveg)
        self.assertIn('- *önálló arámi szó*', szoveg)
        self.assertNotIn('2. szócikke a 2 közül', szoveg)
        self.assertNotIn('1. szócikk a 2 közül', szoveg)

    def test_ismert_143_az_lsj_sajat_szocikke(self):
        sor(IST, 'szocikkek', '*Ez a szócikk az LSJ-szótár anyagát nem dolgozza fel, bár az ἐπικαλέω (epikaleó) önálló '
                              'szócikk benne;')

    def test_5_9_33_a_szotari_reszben(self):
        szoveg = '\n'.join(szakasz(IST, 'szocikkek'))
        self.assertIn('16 ószövetségi hely: 16 helyen egy jelentés', szoveg)
        self.assertIn('nem azonosítható biztosan: 1Kir 18:24.', szoveg)
        self.assertIn('a második és a harmadik Ézsaiásnál', szoveg)
        self.assertIn('jád vásém tóv', szoveg)


class Lxx(unittest.TestCase):
    def test_11_a_vers_masik_motivumszava_es_a_szo_nelkuli_vers(self):
        self.assertIn('| 1Móz 4:10 | 1Móz 4:10 | הָֽאֲדָמָֽה (háadámá) | γῆ (gé) *(', sor(HAM, 'lxx', '| 1Móz 4:10 |'))
        for vers in ('Ézs 24:5', 'Hós 4:1', 'Hós 4:2'):
            self.assertTrue(sor(HAM, 'lxx', '| %s |' % vers).endswith('| — | (a) |'))   # az ismétlődő mondat a tábla alatt
        self.assertIn('(a) A versben a motívum egyik héber szava sem áll.', szakasz(HAM, 'lxx'))
        szoveg = '\n'.join(szakasz(HAM, 'lxx'))
        self.assertIn(kozos.sablon_mondat('s5.osszesites.nincs_szo').replace('{n}', '3'), szoveg)
        m = modell(HAM, 'lxx')
        self.assertEqual((m.szamlalo.osszes(), m.szamlalo.nincs_szo), (len(m.sorok), 3))


class Hatastortenet(unittest.TestCase):
    def test_15_az_oszlopfej_a_lanc_fejezeteit_nevezi(self):
        szoveg = '\n'.join(szakasz(HAM, 'hatastortenet'))
        self.assertIn('| Ugyanez a szó az ószövetségi táblázat Septuaginta-oszlopában (1Móz 3–9) |', szoveg)
        self.assertNotIn('Ugyanez a szó a Genezis könyvének', szoveg)

    def test_16_a_szocsalad_all_minden_kiadasban(self):
        szoveg = '\n'.join(szakasz(HAM, 'hatastortenet'))
        self.assertIn('a szócsalád minden kiadásban jelen van', szoveg)

    def test_25_arany_csak_ott_igert_ahol_a_tabla_adja(self):
        ist, ham = ('\n'.join(szakasz(x, 'hatastortenet')) for x in (IST, HAM))
        self.assertNotIn('szokásos-e ez a fordítás', ist)
        self.assertNotIn('a Septuagintánál ez mérhető', ist)
        self.assertIn('A „Mit mutat” oszlop ott, ahol arányt ad, azt mondja meg', ham)

    def test_26_csak_a_szereplo_hagyomanyok(self):
        self.assertNotIn('rabbinikus', '\n'.join(szakasz(IST, 'hatastortenet')))
        self.assertIn('ókori és középkori keresztény, valamint rabbinikus értelmezések', '\n'.join(szakasz(HAM, 'hatastortenet')))

    def test_4_az_oszlopfej_es_a_hianyzo_kor(self):
        self.assertIn('| Hely | Tanú · hagyomány · kor (az évszázad a felhasznált tanúindex évszámából) |',
                      '\n'.join(szakasz(IST, 'hatastortenet')))
        self.assertEqual(kozos.sablon_mondat('s9.tanu.kor.nincs'), 'nincs adat')


class Kolofon(unittest.TestCase):
    def test_19_a_vulgata_szakaszai(self):
        korny = fo.Kornyezet(b(), MotivumId(IST), fo.Mod.MUNKA)
        b38 = frozenset({'B38'})
        tabla, _fedett = kolofon_sz._forrastabla(korny, {'szocikkek': b38, 'lxx': b38, 'hatastortenet': b38,
                                                         'ertelmezes': b38})
        vulgata = next(s for s in tabla if s.nev.ertek == 'vulgata')
        rend = fo.szakaszrend()
        self.assertEqual(vulgata.szakaszok, (rend.sorszam('hatastortenet'), rend.sorszam('ertelmezes')))


class Melleklet(unittest.TestCase):
    def test_48_56_a_negyedik_kereses_es_a_lathato_forras(self):
        for lap, n in ((HAM, 99), (IST, 45)):
            s = sor(lap, 'kizarasok_melleklet', '- **Kereszthivatkozások**')
            self.assertIn('(%d vers). Forrás: a Treasury of Scripture Knowledge' % n, s)
            self.assertIn('Forrás: a STEPBible héber szövege (TAHOT) és a STEPBible görög szövege (TAGNT).',
                          sor(lap, 'kizarasok_melleklet', '- **A szavak'))

    def test_42_44_47_54_a_sorok_sajat_indoka(self):
        def indok(lap, hely):
            return next(s.split(': ', 1)[1] for s in szakasz(lap, 'kizarasok_melleklet')
                        if s.startswith('- ') and re.search(r'^- (?:[^„]*, )?%s(?:, [^„:]*:\d+)*: ' % re.escape(hely), s))
        self.assertIn('eszkatológiai ítélet-formula', indok(HAM, 'Mt 25:41'))
        self.assertIn('Júda', indok(HAM, 'Jer 14:2'))
        for vers in ('1Móz 16:5', '1Móz 49:5', 'Hab 2:8', 'Hab 2:17'):
            self.assertTrue(indok(HAM, vers))
        # a csoportos sor (5Móz 12:5) magyarázata: a szenvedő ige a görög fordításé, a héberben a kárá nem áll
        self.assertTrue(any(re.match(r'- \d+ vers, köztük az 5Móz 12:5: ', s) and 'a héber szövegben' in s
                            for s in szakasz(IST, 'kizarasok_melleklet')))

    def test_a_vegosszeg_valtozatlan(self):
        self.assertEqual(modell(HAM, 'dontesi_ut').vizsgalat.osszes, 1886)
        self.assertEqual(modell(IST, 'dontesi_ut').vizsgalat.osszes, 582)


if __name__ == '__main__':
    unittest.main()
