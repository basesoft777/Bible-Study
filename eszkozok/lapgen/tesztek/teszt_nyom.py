"""A szövegdarabok forrásnyomának tesztjei (F266, a #241 Z17 lépése): `szoveg.Hivas`, a `Lathato._nyom` követése a
sablon-beágyazáson, a mondatzáró ponton, az idézet-védelmen és a tábla-jegyzeteken; a `nyom.iras` / `nyom.olvas` oda-vissza.
Lapgenerálás nélkül fut (könnyű).

Futtatás: python eszkozok/lapgen/tesztek/teszt_nyom.py
"""
import os
import sys
import tempfile
import unittest

import kozos  # noqa: F401  (a sys.path beállítása)
from lapgen import munkaszo, nyom
from lapgen.megjelenites.md import iro
from lapgen.megjelenites.md.iro import KeszSor, Lapiro
from lapgen.szoveg import (Fajta, Forrasszoveg, Hivas, Igehely, Kezi, Lathato, SablonSor, cim_horgony, idezet, kiiras,
                           mondatkezdo, mondatzaro, nyom_gyujtes, osszetett_horgony, prov, proza, sablon)

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

KOZOS = 'A motívumba csak az a hely tartozik, amelyben a szó a mélységet jelenti.'


def _sor(kulcs, mondat, parameterek='-'):
    return SablonSor(kulcs, mondat, parameterek)


def _s(szoveg):
    return sablon(_sor('t', szoveg.replace('{', '{{').replace('}', '}}')))


def _tartomanyok(lathato):
    """[(kezdet, vég, kulcs)]: a nyom a kiírt szöveg koordinátáival."""
    return [(k, v, h.kulcs) for k, v, h in kiiras(lathato).nyom]


class SablonNyom(unittest.TestCase):
    def test_beagyazott_sablon_gyerek_es_szulo(self):
        """A beágyazott sablon nyoma a szülő szövegében a beszúrás helyére kerül; a szülő a teljes szöveget fedi."""
        bel = sablon(_sor('bel', 'a {n} b', 'n:szam'), n=3)
        kulso = sablon(_sor('kulso', 'Itt: {x} vége', 'x:lathato'), x=bel)
        kiirt = kiiras(kulso)
        self.assertEqual(kiirt.szoveg, 'Itt: a 3 b vége')
        self.assertEqual(_tartomanyok(kulso), [(0, 15, 'kulso'), (5, 10, 'bel')])
        szoveg = kiirt.szoveg
        self.assertEqual(szoveg[5:10], 'a 3 b')

    def test_nevelo_eltolja_a_gyereket(self):
        """A `{x|a}` névelő a gyerek elé kerül: a gyerek nyoma a névelő hosszával tolódik."""
        bel = sablon(_sor('bel', 'alma'))
        kulso = sablon(_sor('kulso', 'Itt: {x|a} van', 'x:lathato'), x=bel)
        kiirt = kiiras(kulso)
        self.assertEqual(kiirt.szoveg, 'Itt: az alma van')
        self.assertEqual(_tartomanyok(kulso), [(0, 16, 'kulso'), (8, 12, 'bel')])
        self.assertEqual(kiirt.szoveg[8:12], 'alma')

    def test_harom_szint(self):
        a = sablon(_sor('a', 'x'))
        b = sablon(_sor('b', '<{a}>', 'a:lathato'), a=a)
        c = sablon(_sor('c', '[{b}]', 'b:lathato'), b=b)
        self.assertEqual(kiiras(c).szoveg, '[<x>]')
        self.assertEqual(_tartomanyok(c), [(0, 5, 'c'), (1, 4, 'b'), (2, 3, 'a')])

    def test_lista_lathato_elemeinek_nyoma(self):
        """A lista `lathato` elemei külön tartományt kapnak, az elválasztók a szülőhöz tartoznak."""
        e1 = sablon(_sor('e1', 'egy'))
        e2 = proza(Kezi('kettő', 'm'))
        e3 = sablon(_sor('e3', 'há{r}om', 'r:szam'), r=7)
        lista = sablon(_sor('lista', 'Lista: {l|, | és }.', 'l:lista(lathato)'), l=(e1, e2, e3))
        kiirt = kiiras(lista)
        self.assertEqual(kiirt.szoveg, 'Lista: egy, kettő és há7om.')
        tart = _tartomanyok(lista)
        self.assertEqual(tart, [(0, 27, 'lista'), (7, 10, 'e1'), (12, 17, 'proza:m'), (21, 26, 'e3')])
        for (k, v, _kulcs), szoveg in zip(tart[1:], ('egy', 'kettő', 'há7om')):
            self.assertEqual(kiirt.szoveg[k:v], szoveg)

    def test_ertekek_es_osztaly(self):
        sor = _sor('s', '{a} {b} {c} {d} {e} {f}', 'a:szam, b:tizedes(1), c:lista(szam), d:szam, e:igehely, f:szam')
        lathato = sablon(sor, a=0, b=1.0, c=(4,), d=-2, e=Igehely('1Móz 3:16'), f=1728)
        h = [h for _k, _v, h in lathato._nyom][0]
        self.assertEqual(h.kulcs, 's')
        self.assertEqual(h.fajta, 'sablon')
        self.assertEqual([(n, sz, o) for n, _t, sz, o in h.ertekek],
                         [('a', '0', '0'), ('b', '1,0', '1'), ('c', '4', '1'), ('d', '-2', 'neg'),
                          ('e', '1Móz 3:16', ''), ('f', '1728', 'tobb')])
        self.assertEqual(h.ertekek[2][1], 'lista(szam)')
        self.assertTrue(h.hivo.endswith(':SablonNyom.test_ertekek_es_osztaly'), h.hivo)
        self.assertTrue(h.hivo.startswith('tesztek/teszt_nyom:'), h.hivo)

    def test_proza_es_idezet_kulcsa(self):
        p = proza(Kezi('kézi', 'prozamezo'))
        i = idezet(Forrasszoveg('És monda', 'szoveg', 'B07', Igehely('1Móz 3:14')))
        self.assertEqual(_tartomanyok(p), [(0, 4, 'proza:prozamezo')])
        self.assertEqual(_tartomanyok(i), [(0, 8, 'idezet:B07')])
        self.assertEqual((kiiras(p).nyom[0][2].fajta, kiiras(i).nyom[0][2].fajta), ('proza', 'idezet'))

    def test_osszevon_utan_is_ervenyes(self):
        """Az azonos fajtájú szegmensek összevonása a szöveget nem változtatja: a pozíciók érvényesek maradnak."""
        bel = sablon(_sor('bel', 'x'))
        kulso = sablon(_sor('kulso', 'ab{x}cd', 'x:lathato'), x=bel)
        self.assertEqual(len(kulso._szegmensek), 1)
        self.assertEqual(_tartomanyok(kulso), [(0, 5, 'kulso'), (2, 3, 'bel')])

    def test_horgony_szegmens_koordinata(self):
        """A horgony-szegmens benne van a koordinátában (ahogy a `kiiras()` is)."""
        h = osszetett_horgony('a', 1)
        kulso = sablon(_sor('k', '{h} és {x}', 'h:horgony, x:lathato'), h=h, x=sablon(_sor('bel', 'zöld')))
        kiirt = kiiras(kulso)
        self.assertEqual(kiirt.szoveg, 'a-1 és zöld')
        self.assertEqual(_tartomanyok(kulso), [(0, 11, 'k'), (7, 11, 'bel')])


class Mondat(unittest.TestCase):
    def test_mondatkezdo_valtozatlan(self):
        bel = sablon(_sor('bel', 'alma'))
        kulso = sablon(_sor('kulso', 'itt {x}', 'x:lathato'), x=bel)
        self.assertEqual(_tartomanyok(mondatkezdo(kulso)), _tartomanyok(kulso))
        self.assertEqual(kiiras(mondatkezdo(kulso)).szoveg, 'Itt alma')

    def test_mondatzaro_eltolas(self):
        """A pont a p helyre kerül: a p-n vagy után kezdődő tartomány tolódik, a p-t elérő a pontot is fedi."""
        x = proza(Kezi('b', 'x'))
        y = proza(Kezi(' ', 'y'))
        kulso = sablon(_sor('k', 'A {x}{y}', 'x:lathato, y:lathato'), x=x, y=y)
        self.assertEqual(kiiras(kulso).szoveg, 'A b ')
        self.assertEqual(_tartomanyok(kulso), [(0, 4, 'k'), (2, 3, 'proza:x'), (3, 4, 'proza:y')])
        zart = mondatzaro(kulso)
        self.assertEqual(kiiras(zart).szoveg, 'A b. ')
        self.assertEqual(_tartomanyok(zart), [(0, 5, 'k'), (2, 4, 'proza:x'), (4, 5, 'proza:y')])

    def test_mondatzaro_nem_valtoztat_ha_van_pont(self):
        l = sablon(_sor('k', 'Kész.'))
        self.assertIs(mondatzaro(l), l)


class HorgonyEsProv(unittest.TestCase):
    def test_mashol_jelzo(self):
        with nyom_gyujtes() as hivasok:
            cim = sablon(_sor('cim', 'Egy cím'))
            cim_horgony(cim)
            szoveg = sablon(_sor('szoveg', 'Mondat'))
            prov('{}', szoveg)
            tiszta = sablon(_sor('tiszta', 'Más'))
        kulcs = {h.kulcs: h for h in hivasok}
        self.assertEqual(kulcs['cim'].mashol, {'horgony'})
        self.assertEqual(kulcs['szoveg'].mashol, {'prov'})
        self.assertEqual(kulcs['tiszta'].mashol, set())
        self.assertIsNotNone(tiszta)


class Gyujto(unittest.TestCase):
    def test_a_lapra_nem_kerult_hivas_is_bekerul(self):
        with nyom_gyujtes() as hivasok:
            a = sablon(_sor('a', 'x'))
            sablon(_sor('eldobott', 'y'))
            proza(Kezi('p', 'm'))
        self.assertEqual([h.kulcs for h in hivasok], ['a', 'eldobott', 'proza:m'])
        self.assertIs(kiiras(a).nyom[0][2], hivasok[0])

    def test_beagyazott_gyujtes_a_legbelsobe(self):
        with nyom_gyujtes() as kulso:
            sablon(_sor('k1', 'x'))
            with nyom_gyujtes() as bels:
                sablon(_sor('b1', 'x'))
            sablon(_sor('k2', 'x'))
        self.assertEqual([h.kulcs for h in kulso], ['k1', 'k2'])
        self.assertEqual([h.kulcs for h in bels], ['b1'])

    def test_gyujto_nelkul_is_kesz_hivas(self):
        self.assertEqual(_tartomanyok(sablon(_sor('a', 'x'))), [(0, 1, 'a')])

    def test_egyenloseg_a_nyomtol_fuggetlen(self):
        a, b = sablon(_sor('a', 'azonos')), sablon(_sor('b', 'azonos'))
        self.assertEqual(a, b)
        self.assertEqual(hash(a), hash(b))
        self.assertNotEqual(_tartomanyok(a), _tartomanyok(b))
        self.assertEqual(Lathato(a._szegmensek, kozos_engedely(), ()), a)


def kozos_engedely():
    from lapgen import szoveg
    return szoveg._ENGEDELY


class IdezetVedelem(unittest.TestCase):
    def test_nyom_tolodik_a_beszurasokkal(self):
        h1, h2, h3, h4 = (Hivas('k%d' % i, 'sablon', (), 'x') for i in range(4))
        nyom_be = ((0, 6, h1, ''), (1, 3, h2, ''), (2, 6, h3, ''), (3, 5, h4, ''))
        szoveg, tart, nyom_ki = iro._idezet_vedve('ab*cd*', ((0, 6, Fajta.IDEZET),), nyom_be)
        self.assertEqual(szoveg, 'ab\\*cd\\*')
        # (0,6): a vég 2 beszúrással tolódik; (1,3): a `*` előtti beszúrás a végét tolja; (2,6): a p-n kezdődő tolódik
        self.assertEqual([(k, v) for k, v, _h, _j in nyom_ki], [(0, 8), (1, 4), (3, 8), (4, 6)])
        self.assertEqual([szoveg[k:v] for k, v, _h, _j in nyom_ki], ['ab\\*cd\\*', 'b\\*', '*cd\\*', 'cd'])

    def test_a_lapiro_atveszi_a_nyomot(self):
        iroo = Lapiro()
        iroo.sor(sablon(_sor('a', 'x *y* z')), idezet(Forrasszoveg('Cím*', 'szoveg', 'B07', Igehely('1Móz 3:14'))))
        sor = iroo.kesz()[0]
        self.assertEqual(sor.szoveg, 'x *y* zCím\\*')
        self.assertEqual([(k, v, h.kulcs, j) for k, v, h, j in sor.nyom],
                         [(0, 7, 'a', ''), (7, 12, 'idezet:B07', '')])


class Jegyzet(unittest.TestCase):
    @staticmethod
    def _lap(cella_szovegek):
        iroo = Lapiro()
        iroo.tabla_sor([_s('Igehely'), _s('Indok')])
        iroo.tabla_elvalaszto(2)
        for i, cella in enumerate(cella_szovegek, start=1):
            iroo.tabla_sor([_s('1Móz %d:1' % i), _s(cella)])
        return iroo.kesz()

    @staticmethod
    def _nyom_szovegei(sor):
        return [(sor.szoveg[k:v], j) for k, v, _h, j in sor.nyom]

    def test_a_koltoztetett_mondat_athelyezett(self):
        """A cellát teljesen kitöltő mondat a jegyzetbe költözik: a cellában a nyoma kiesik, a jegyzetsorban
        `athelyezett` jellel áll."""
        uj = munkaszo.tabla_jegyzetek(self._lap([KOZOS] * 3))
        self.assertEqual(uj[2].szoveg, '| 1Móz 1:1 | (a) |')
        self.assertEqual(self._nyom_szovegei(uj[2]), [('1Móz 1:1', '')])
        jegyzet = uj[-1]
        self.assertEqual(jegyzet.szoveg, '(a) ' + KOZOS)
        self.assertEqual(self._nyom_szovegei(jegyzet), [(KOZOS, 'athelyezett')])
        for sor in uj:
            for k, v, _h, _j in sor.nyom:
                self.assertTrue(0 <= k < v <= len(sor.szoveg))

    def test_a_cellaban_a_betujelet_tartalmazo_tartomany_vagott(self):
        cella = 'Más jelentésben áll. ' + KOZOS
        uj = munkaszo.tabla_jegyzetek(self._lap([cella] * 3))
        self.assertEqual(uj[2].szoveg, '| 1Móz 1:1 | Más jelentésben áll. (a) |')
        self.assertEqual(self._nyom_szovegei(uj[2]),
                         [('1Móz 1:1', ''), ('Más jelentésben áll. (a)', 'vagott')])
        self.assertEqual(self._nyom_szovegei(uj[-1]), [(KOZOS, 'athelyezett,vagott')])

    def test_a_nyom_a_jelzesen_kivul_nem_hasznal_hosszt(self):
        """A jegyzet pontja (jelölés) a nyomon kívül marad; a nagybetűsítés nem változtat hosszt."""
        tag = 'a motívumba csak az a hely tartozik, amelyben a szó a mélységet jelenti'
        uj = munkaszo.tabla_jegyzetek(self._lap(['Más; ' + tag] * 3))
        jegyzet = uj[-1]
        self.assertEqual(jegyzet.szoveg, '(a) A' + tag[1:] + '.')
        (k, v, _h, jel), = jegyzet.nyom
        self.assertEqual(jegyzet.szoveg[k:v], 'A' + tag[1:])
        self.assertTrue(jel.startswith('athelyezett'))

    def test_a_lap_szovege_nem_valtozik_a_nyomtol(self):
        """A `KeszSor` nyoma nélkül is ugyanazt a szöveget és fajta-térképet adja a jegyzetkészítés."""
        lap = self._lap([KOZOS] * 3)
        nyom_nelkul = tuple(KeszSor(s.szoveg, s.tartomanyok) for s in lap)
        a, b = munkaszo.tabla_jegyzetek(lap), munkaszo.tabla_jegyzetek(nyom_nelkul)
        self.assertEqual([(s.szoveg, s.tartomanyok) for s in a], [(s.szoveg, s.tartomanyok) for s in b])


class IrasOlvas(unittest.TestCase):
    def test_oda_vissza(self):
        with nyom_gyujtes() as hivasok:
            iroo = Lapiro()
            bel = sablon(_sor('bel', 'a {n} *b*', 'n:szam'), n=3)
            iroo.sor(sablon(_sor('kulso', 'Itt: {x} vége', 'x:lathato'), x=bel),
                     idezet(Forrasszoveg('Cím*', 'szoveg', 'B07', Igehely('1Móz 3:14'))))
            iroo.ures()
            iroo.sor(proza(Kezi('Kézi próza.', 'mezo')))
            sablon(_sor('eldobott', 'nincs a lapon'))
            gyorsitott = sablon(_sor('gyorsitott', 'lapon, de regisztráción kívül'))
        # a regisztráción kívül a lapra kerülő hívás (pl. gyorsítótárból): a lista nem tartalmazza
        iroo2 = Lapiro()
        iroo2.sor(gyorsitott)
        nezetek = {'TUDOMANYOS': iroo.kesz(), 'KIZARASOK': iroo2.kesz()}
        regisztralt = tuple(h for h in hivasok if h.kulcs != 'gyorsitott')
        with tempfile.TemporaryDirectory() as konyvtar:
            nyom_ut = os.path.join(konyvtar, 'X_nyom.tsv')
            nyom.iras(nyom_ut, nezetek, regisztralt)
            lap_utak = {}
            for nezet, sorok in nezetek.items():
                lap_utak[nezet] = os.path.join(konyvtar, nezet + '.md')
                with open(lap_utak[nezet], 'w', encoding='utf-8', newline='\n') as f:
                    f.write(iro.lap_szoveg(sorok))
            lapok, hivasok_be = nyom.olvas(nyom_ut, lap_utak)
            with open(nyom_ut, encoding='utf-8') as f:
                tartalom = f.read()
            # a fájl szerkezete: fejléc, tab nélküli cellák, 14 oszlop mindenhol
            for sor in tartalom.split('\n')[:-1]:
                self.assertEqual(len(sor.split('\t')), len(nyom.OSZLOPOK))
            self.assertTrue(tartalom.startswith('\t'.join(nyom.OSZLOPOK) + '\n'))
            for nezet, sorok in nezetek.items():
                self.assertEqual([s.szoveg for s in lapok[nezet]], [s.szoveg for s in sorok])
                self.assertEqual([s.tartomanyok for s in lapok[nezet]], [s.tartomanyok for s in sorok])
                for be, ki in zip(lapok[nezet], sorok):
                    self.assertEqual([(k, v, h.kulcs, j) for k, v, h, j in be.nyom],
                                     [(k, v, h.kulcs, j) for k, v, h, j in ki.nyom])
            # azonosítók: előbb a regisztráltak, utána a lapon talált nem regisztrált
            self.assertEqual([hivas.kulcs for hivas in hivasok_be.values()],
                             [h.kulcs for h in regisztralt] + ['gyorsitott'])
            self.assertEqual(hivasok_be['h1'].kulcs, regisztralt[0].kulcs)
            self.assertEqual(hivasok_be[sorted(hivasok_be, key=lambda i: int(i[1:]))[-1]].jel,
                             'lapon,regisztralatlan')
            eldobott = [h for h in hivasok_be.values() if h.kulcs == 'eldobott'][0]
            self.assertEqual(eldobott.jel, 'nincs_lapon')
            bel_be = [h for h in hivasok_be.values() if h.kulcs == 'bel'][0]
            self.assertEqual(bel_be.ertekek, (('n', 'szam', '3', 'tobb'),))
            self.assertEqual(bel_be.osztaly, 'n=tobb')

    def test_szulo_oszlop(self):
        with nyom_gyujtes() as hivasok:
            iroo = Lapiro()
            iroo.sor(sablon(_sor('kulso', 'Itt: {x} vége', 'x:lathato'), x=sablon(_sor('bel', 'alma'))))
        with tempfile.TemporaryDirectory() as konyvtar:
            ut = os.path.join(konyvtar, 'n.tsv')
            nyom.iras(ut, {'T': iroo.kesz()}, hivasok)
            with open(ut, encoding='utf-8') as f:
                sorok = [s.split('\t') for s in f.read().split('\n')[1:-1]]
        hely = {s[5]: s for s in sorok if s[0] == 'hely'}
        self.assertEqual(hely['h2'][6], '-')       # a kulső (h2; a belső sablon jött létre előbb: h1) szülő nélkül áll
        self.assertEqual(hely['h1'][6], 'h2')

    def test_elavult_nyom(self):
        with nyom_gyujtes() as hivasok:
            iroo = Lapiro()
            iroo.sor(sablon(_sor('a', 'Eredeti szöveg')))
        with tempfile.TemporaryDirectory() as konyvtar:
            ut, md = os.path.join(konyvtar, 'n.tsv'), os.path.join(konyvtar, 'T.md')
            nyom.iras(ut, {'T': iroo.kesz()}, hivasok)
            with open(md, 'w', encoding='utf-8', newline='\n') as f:
                f.write('Más szöveg!!\n')
            with self.assertRaisesRegex(ValueError, 'elavult nyom'):
                nyom.olvas(ut, {'T': md})


if __name__ == '__main__':
    unittest.main(verbosity=1)
