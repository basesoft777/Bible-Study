"""A belső munkaszó és a tábla-oszlopbeli mondatismétlés kapuja (lapgen.munkaszo; F241.Z16, a javítókör zárása).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py (a lapgen-tesztsor része).
"""
import re
import unittest

import kozos
from lapgen import bemenet, konfig, munkaszo
from lapgen.megjelenites.md.iro import KeszSor, Lapiro
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import Fajta, SablonSor, proza, sablon

import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

KOZOS = 'A motívumba csak az a hely tartozik, amelyben a szó a mélységet jelenti.'


def _s(szoveg):
    return sablon(SablonSor('t', szoveg.replace('{', '{{').replace('}', '}}'), ''))


def _kezi(szoveg):
    return proza(bemenet.Bemenet(kozos.GYOKER).kezi('B02', 'negativ_kriterium', szoveg))


def _lap(*sorok):
    iro = Lapiro()
    for d in sorok:
        iro.sor(*(d if isinstance(d, tuple) else (d,)))
    return iro.kesz()


def _tabla(cellak):
    sorok = [_s('| Igehely | Indok |'), _s('|---|---|')]
    sorok += [_s('| 1Móz %d:1 | %s |' % (i + 1, c)) for i, c in enumerate(cellak)]
    return sorok


class Munkaszo(unittest.TestCase):
    def test_tiszta_lap(self):
        lap = _lap(_s('A vizsgált versek közül 98 a szavak keresésével került a vizsgálatba.'))
        self.assertEqual(munkaszo.munkaszo_talalatok(lap), [])
        munkaszo.kapu(lap)

    def test_minden_munkaszo_bukik(self):
        for szoveg in ('Forrás: lánc-keresés.', 'a láncban mindkét szót', 'a szónézetben', 'A lelet szerint',
                       'egyben TSK-ajánlás', '3 helyen nincs hozzárendelés', 'a grammatikai szavak nélkül',
                       '(szerkesztői döntés, 2026-10-28 (A))', 'l. TEREMT-001_KIZARASOK.md'):
            with self.subTest(szoveg=szoveg):
                self.assertTrue(munkaszo.munkaszo_talalatok(_lap(_s(szoveg))), szoveg)
                with self.assertRaises(KapuHiba):
                    munkaszo.kapu(_lap(_s(szoveg)))

    def test_rokon_szo_nem_munkaszo(self):
        self.assertEqual(munkaszo.munkaszo_talalatok(_lap(_s('a gondolatok láncolata; a szerkesztői döntés szerint'))),
                         [])

    def test_kezi_proza_nem_merodik(self):
        """A kézi próza a forrás gazdájáé (O10, O44): a kapu csak a gépi szöveget nézi."""
        self.assertEqual(munkaszo.munkaszo_talalatok(_lap(_kezi('A lánc lelete szerint.'))), [])

    def test_link_celja_nem_lathato(self):
        self.assertEqual(munkaszo.munkaszo_talalatok(_lap(_s('l. a [kizárt helyek mellékletét](TEREMT-001_KIZARASOK.md)'))),
                         [])


class SzamKezdet(unittest.TestCase):
    """Az integrátor döntése (2026-12-05, a 9. gazdának): a lap generált mondata nem kezdődhet számjeggyel."""

    def test_szammal_kezdodo_mondat_bukik(self):
        for szoveg in ('56 kapcsolat 42 helyet köt össze.', 'A motívum 49 igehelyen áll. 42 hely azonosítása biztos.',
                       '*1 versben a szónak nincs görög megfelelője.*', '- 3 versben más szó áll.'):
            with self.subTest(szoveg=szoveg):
                self.assertTrue(munkaszo.szamkezdet_talalatok(_lap(_s(szoveg))), szoveg)
                with self.assertRaises(KapuHiba):
                    munkaszo.kapu(_lap(_s(szoveg)))

    def test_szam_a_mondat_belsejeben_rendben(self):
        for szoveg in ('A helyek közül 38 biztosabban, 5 kevésbé biztosan azonosítható.',
                       'Típusok: 43 párhuzam, 7 kontraszt; 26 magas, 30 közepes bizonyosságú.',
                       '1Móz 3:16 a motívum helye.', 'A 2. pont: 3. szakasz.', 'l. a 4.2. pontot. 2. pont',
                       '5. – 7. (3 szakasz): ország, vidék'):
            with self.subTest(szoveg=szoveg):
                self.assertEqual(munkaszo.szamkezdet_talalatok(_lap(_s(szoveg))), [], szoveg)

    def test_cim_es_tabla_nem_mondat(self):
        lap = _lap(_s('### 1.2 A keresés forrásai'), _s('| 3 versben | 2 |'), _s('|---|---|'), _s('| 4 vers | 1 |'))
        self.assertEqual(munkaszo.szamkezdet_talalatok(lap), [])

    def test_kezi_proza_nem_merodik(self):
        self.assertEqual(munkaszo.szamkezdet_talalatok(_lap(_kezi('3 vers tartozik ide.'))), [])

    def test_talalat_a_mondat_eleje(self):
        self.assertEqual(munkaszo.szamkezdet_talalatok(_lap(_s('A motívum. 13 vers görög megfelelőjét nem.'))),
                         [(1, '13 vers görög megfelelőjét nem.')])


class TablaIsmetles(unittest.TestCase):
    def test_harom_cellaban_bukik(self):
        lap = _lap(*_tabla(['Más jelentésben áll. ' + KOZOS] * konfig.TABLA_ISMETLES_CELLA))
        talalat = munkaszo.tabla_ismetlesek(lap)
        self.assertEqual(len(talalat), 1)
        self.assertEqual(talalat[0][1], 1)            # 0-tól számozva: az „Indok” oszlop
        self.assertEqual(len(talalat[0][3]), konfig.TABLA_ISMETLES_CELLA)
        with self.assertRaises(KapuHiba):               # BUKÁS (DT-F241zze)
            munkaszo.kapu(lap)

    def test_elfogadasi_lista(self):
        lap = _lap(*_tabla([KOZOS] * konfig.TABLA_ISMETLES_CELLA))
        kulcs = munkaszo.tabla_ismetlesek(lap)[0][2]
        regi = dict(konfig.TABLA_ISMETLES_ELFOGADOTT)
        try:
            konfig.TABLA_ISMETLES_ELFOGADOTT[kulcs] = 'a teszt indoka'
            munkaszo.kapu(lap)
        finally:
            konfig.TABLA_ISMETLES_ELFOGADOTT.clear()
            konfig.TABLA_ISMETLES_ELFOGADOTT.update(regi)

    def test_rovidites_nem_mondathatar(self):
        self.assertEqual(len(munkaszo.mondat_reszek('A toposza, ill. a másik; a 3. pont. Vö. Zsolt 1:1. Kész.')), 4)


class TablaJegyzet(unittest.TestCase):
    def test_a_mondat_egyszer_a_tabla_alatt(self):
        lap = _lap(*(_tabla(['Más jelentésben áll. ' + KOZOS] * 3 + ['Egyedi indok.']) + [_s(''), _s('Utána.')]))
        uj = munkaszo.tabla_jegyzetek(lap)
        szoveg = [s.szoveg for s in uj]
        self.assertEqual(szoveg[2:6], ['| 1Móz 1:1 | Más jelentésben áll. (a) |', '| 1Móz 2:1 | Más jelentésben áll. (a) |',
                                       '| 1Móz 3:1 | Más jelentésben áll. (a) |', '| 1Móz 4:1 | Egyedi indok. |'])
        self.assertEqual(szoveg[6:9], ['', '(a) ' + KOZOS, ''])
        self.assertEqual(szoveg[9], 'Utána.')
        munkaszo.kapu(uj)                               # utána a kapu rendben
        for s in uj:                                    # a fajta-térkép a sor szövegén belül marad
            self.assertTrue(all(0 <= k <= v <= len(s.szoveg) for k, v, _f in s.tartomanyok))

    def test_tagmondat_nagybetuvel_ponttal(self):
        tag = 'a motívumba csak az a hely tartozik, amelyben a szó a mélységet jelenti'
        uj = munkaszo.tabla_jegyzetek(_lap(*_tabla(['Más; ' + tag] * 3)))
        self.assertEqual(uj[2].szoveg, '| 1Móz 1:1 | Más. (a) |')
        self.assertEqual(uj[-1].szoveg, '(a) A' + tag[1:] + '.')

    def test_jegyzetjel_elott_pont_all(self):
        """A három HAMART-001 hely (1Kir 13:34; 14:15–16; 2Kir 17:22–23; F241-KI23.26): „utal vissza; (b)” helyett pont."""
        zaro = 'hogy a föld elvesztése a kiűzetés ismétlése-e, a következő kiadás nyitott kérdése.'
        elejek = ('A hely nem az egyetemes ítéletre utal vissza', 'Más; a hely nem az egyetemes ítéletre utal vissza',
                  'A hely a szövetségi rendben áll, és nem az egyetemes ítéletre utal vissza')
        uj = munkaszo.tabla_jegyzetek(_lap(*_tabla([e + '; ' + zaro for e in elejek])))
        for i, e in enumerate(elejek):
            self.assertTrue(uj[2 + i].szoveg.endswith(' | ' + e + '. (a) |'), uj[2 + i].szoveg)
        self.assertEqual(uj[-1].szoveg, '(a) H' + zaro[1:])
        for jel in (',', ':'):
            uj = munkaszo.tabla_jegyzetek(_lap(*_tabla(['Más' + jel + ' ; ' + KOZOS] * 3)))
            self.assertNotIn(';', uj[2].szoveg)

    def test_ponttal_vegzodo_eleje_valtozatlan(self):
        uj = munkaszo.tabla_jegyzetek(_lap(*_tabla(['Más (lásd ott). ' + KOZOS] * 3)))
        self.assertEqual(uj[2].szoveg, '| 1Móz 1:1 | Más (lásd ott). (a) |')

    def test_jelolest_nem_vag(self):
        cella = '*A motívumba csak az a hely tartozik, amelyben a szó a mélységet jelenti. Más.*'   # a dőlt kettévágva
        lap = _lap(*_tabla([cella] * 3))
        self.assertEqual([s.szoveg for s in munkaszo.tabla_jegyzetek(lap)], [s.szoveg for s in lap])

    def test_betujel(self):
        self.assertEqual([munkaszo._betujel(n) for n in (1, 26, 27, 31)], ['(a)', '(z)', '(aa)', '(ae)'])

    def test_ket_cella_marad(self):
        lap = _lap(*_tabla([KOZOS] * 2))
        self.assertEqual(munkaszo.tabla_jegyzetek(lap), lap)

    def test_ket_cella_rendben(self):
        lap = _lap(*_tabla([KOZOS] * (konfig.TABLA_ISMETLES_CELLA - 1) + ['Más indok.']))
        self.assertEqual(munkaszo.tabla_ismetlesek(lap), [])

    def test_rovid_mondat_rendben(self):
        lap = _lap(*_tabla(['Más jelentésben áll.'] * 5))
        self.assertEqual(munkaszo.tabla_ismetlesek(lap), [])

    def test_ket_tabla_kulon_szamol(self):
        """A két külön tábla (köztük nem táblasor) nem adódik össze."""
        lap = _lap(*(_tabla([KOZOS] * 2) + [_s('Köztes bekezdés.')] + _tabla([KOZOS] * 2)))
        self.assertEqual(munkaszo.tabla_ismetlesek(lap), [])

    def test_fejlec_nem_cella(self):
        lap = _lap(_s('| %s | b |' % KOZOS), _s('|---|---|'), _s('| %s | x |' % KOZOS), _s('| %s | y |' % KOZOS))
        self.assertEqual(munkaszo.tabla_ismetlesek(lap), [])

    def test_csak_idezetben_elter_nem_buktat(self):
        """A kapu és a javítás azonossága közös (code-review 1.): az idézetben eltérő mondat két mondat, a kapu sem
        bukik rajta, a lap generálódik."""
        sorok = [KeszSor('| Igehely | Indok |', ((0, 18, Fajta.SABLON),)), KeszSor('|---|---|', ((0, 9, Fajta.SABLON),))]
        for i, szo in enumerate(('„tehom”', '„jam”', '„mabbul”')):
            szoveg = '| 1Móz %d:1 | ' % (i + 1)
            eleje = 'A motívumba csak az a hely tartozik, amelyben a szó '
            veg = ' a mélységet jelenti. |'
            k = len(szoveg) + len(eleje)
            szoveg += eleje + szo + veg
            sorok.append(KeszSor(szoveg, ((0, k, Fajta.SABLON), (k, k + len(szo), Fajta.IDEZET),
                                          (k + len(szo), len(szoveg), Fajta.SABLON))))
        self.assertEqual(munkaszo.tabla_ismetlesek(sorok), [])
        munkaszo.kapu(sorok)
        self.assertEqual(munkaszo.tabla_jegyzetek(sorok), tuple(sorok))

    def test_escape_csillag_nem_jeloles(self):
        """Az idézet `\\*`-a nem dőlt jelölés (code-review 7.): a mondat mozdul, a kapu rendben."""
        cella = 'A motívumba csak az a hely tartozik, amelyben a \\* jelű szó a mélységet jelenti.'
        uj = munkaszo.tabla_jegyzetek(_lap(*_tabla([cella] * 3)))
        self.assertEqual(uj[2].szoveg, '| 1Móz 1:1 | (a) |')
        self.assertEqual(uj[-1].szoveg, '(a) ' + cella)
        munkaszo.kapu(uj)


if __name__ == '__main__':
    unittest.main()
