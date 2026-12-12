"""A hibafajta-kapuk (lapgen.hibafajta; F266): a fajták, kézzel épített sorokon, lapgenerálás nélkül.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py hibafajta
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


def _sor(szoveg, idezet=None, proza=None, nyom=()):
    """A sor teljesen SABLON; az `idezet` / `proza` részlet (első előfordulása) IDEZET / PROZA."""
    tart = [(0, len(szoveg), Fajta.SABLON)]
    for resz, fajta in ((idezet, Fajta.IDEZET), (proza, Fajta.PROZA)):
        if resz:
            k = szoveg.index(resz)
            tart = [t for t in tart if not (t[0] < k + len(resz) and t[1] > k)] + [
                (a, b, f) for a, b, f in [(0, k, Fajta.SABLON), (k + len(resz), len(szoveg), Fajta.SABLON)] if b > a
            ] + [(k, k + len(resz), fajta)]
    return Sor(szoveg, tuple(sorted(tart)), tuple(nyom))


# A magyar könyvrövidítések (a kapu fájlt nem olvas: a hívó adja; élesben a bemeneti réteg `b63_konyvek`-je).
KONYVEK = ('1Móz', '2Móz', 'Ézs', 'Zsolt', 'Jel', 'Mt', 'ApCsel', 'Sof', '1Kor', '2Kor', '1Pét', 'Jn')


def _talalatok(sorok, sablonok=None):
    return hibafajta.talalatok(sorok, sablonok, KONYVEK)


def _fajtak(*sorok, sablonok=None):
    return [t.fajta for t in _talalatok(list(sorok), sablonok)]


def _md(szoveg):
    return _talalatok(hibafajta.sorok_md(szoveg))


def _fajta_md(szoveg):
    return [t.fajta for t in _md(szoveg)]


class Szerkezet(unittest.TestCase):
    def test_fajtankent_minden_fajta(self):
        db = hibafajta.fajtankent([])
        self.assertEqual(len(db), 33)   # 32–33.: F241-D20 (teszt_hibafajta_d20)
        self.assertEqual(set(db.values()), {0})
        self.assertEqual(list(db), [f[0] for f in hibafajta.FAJTAK])

    def test_talalat_mezoi_es_rendezes(self):
        t = _md('Szép sor.\n\nA 1Móz 1–8 szakasz, a 5. pont.')
        self.assertEqual([x.fajta for x in t], ['NEVELO_SZAM', 'NEVELO_SZAM'])
        self.assertEqual(t[0].sor, 3)
        self.assertLess(t[0].oszlop, t[1].oszlop)
        self.assertEqual(t[0].kulcs, '-')
        self.assertLessEqual(max(len(x.reszlet) for x in t), 100)


class SzamKezdet(unittest.TestCase):
    def test_rossz(self):
        self.assertIn('SZAMKEZDET', _fajta_md('56 kapcsolat kötődik a motívumhoz.'))
        self.assertIn('SZAMKEZDET', _fajta_md('Első mondat. 3 hely van itt.'))
        sor = '| Szó | Megjegyzés |\n|---|---|\n| H0006 | 12 hely közös igehely, a többi nem. |'
        t = [x for x in _md(sor) if x.fajta == 'SZAMKEZDET']
        self.assertEqual([x.sor for x in t], [3])

    def test_jo(self):
        self.assertNotIn('SZAMKEZDET', _fajta_md('A motívumhoz 56 kapcsolat kötődik.'))
        self.assertNotIn('SZAMKEZDET', _fajta_md('1Móz 3:16 a szakasz kulcsa.'))
        self.assertNotIn('SZAMKEZDET', _fajta_md('| Igehely | Szám |\n|---|---|\n| 12 | 3 vers |'))
        self.assertNotIn('SZAMKEZDET', _fajta_md('2. A második pont áll itt.'))

    def test_idezet_kivetel(self):
        sor = _sor('Az idézet: 12 hely közös igehely, a többi nem.', idezet='12 hely közös igehely, a többi nem.')
        self.assertNotIn('SZAMKEZDET', _fajtak(_sor('| Szó | Mj |'), _sor('|---|---|'),
                                              _sor('| x | 12 hely közös igehely, a többi nem. |',
                                                   idezet='12 hely közös igehely, a többi nem.')))
        self.assertNotIn('SZAMKEZDET', _fajtak(sor))


class NeveloSzam(unittest.TestCase):
    def test_rossz(self):
        for szoveg, varhato in (('a 1Móz 1–8 szakasz', 'az'), ('a 5. pont', 'az'), ('az 2Móz 3:1 helye', 'a'),
                                ('a Ézs 6:3 szakasz', 'az'), ('a 1000 szó', 'az'), ('az 10 szó', 'a')):
            with self.subTest(szoveg=szoveg):
                t = [x for x in _md(szoveg) if x.fajta == 'NEVELO_SZAM']
                self.assertEqual(len(t), 1, szoveg)
                self.assertIn('„%s”' % varhato, t[0].reszlet)

    def test_jo(self):
        for szoveg in ('az 1Móz 1–8 szakasz', 'a 2Móz 3:1 helye', 'az Ézs 6:3 szakasz', 'a 100 szó', 'az 50 szó',
                       'a Jer 7:1 szakasz', 'az 5. pont', 'a 10 szó'):
            with self.subTest(szoveg=szoveg):
                self.assertNotIn('NEVELO_SZAM', _fajta_md(szoveg))

    def test_nevelo_helyes_a_szoveg_modulban(self):
        from lapgen.szoveg import nevelo
        for tok, v in (('1', 'az'), ('5', 'az'), ('10', 'a'), ('100', 'a'), ('1000', 'az'), ('50', 'az'),
                       ('1Móz', 'az'), ('2Móz', 'a'), ('5.', 'az'), ('Ézs', 'az'), ('Jer', 'a')):
            self.assertEqual(nevelo(tok), v, tok)

    def test_idezet_es_nevelo_helye(self):
        # a névelő SABLON legyen: idézetbeli névelő nem találat; a következő token bármely fajta lehet
        self.assertNotIn('NEVELO_SZAM', _fajtak(_sor('Az idézet: a 1Móz 1', idezet='a 1Móz 1')))
        self.assertIn('NEVELO_SZAM', _fajtak(_sor('Lásd a 1Móz 1', idezet='1Móz 1')))


class KonyvekAHivotol(unittest.TestCase):
    def test_a_konyvroviditeseket_a_hivo_adja(self):
        sorok = hibafajta.sorok_md('A szakasz a Ézs 6:3 helyen áll.')
        self.assertEqual([x.fajta for x in hibafajta.talalatok(sorok, None, KONYVEK)], ['NEVELO_SZAM'])
        # könyvlista nélkül a könyvrövidítés előtti névelő nem ismerhető fel (a kapu fájlt nem olvas)
        self.assertEqual(hibafajta.talalatok(sorok), [])
        # a számos névelő-ellenőrzés a listától független
        self.assertEqual([x.fajta for x in hibafajta.talalatok(hibafajta.sorok_md('a 5. pont'))], ['NEVELO_SZAM'])


class NagybetuNevelo(unittest.TestCase):
    def test_rossz(self):
        self.assertIn('NAGYBETU_NEVELO', _fajta_md('A lap szerint A motívum itt áll.'))
        self.assertIn('NAGYBETU_NEVELO', _fajta_md('Lásd a szakaszt, Az idézet itt áll.'))

    def test_jo(self):
        for szoveg in ('Az első mondat. A második mondat.', '(A) jelölés áll itt.', 'A. pont áll itt.',
                       'Változat A: ez a lényeg.', '- A lista eleme áll itt.', '| A | B |', 'Mondat: „A szó” itt áll.'):
            with self.subTest(szoveg=szoveg):
                self.assertNotIn('NAGYBETU_NEVELO', _fajta_md(szoveg))

    def test_zaro_idezojel_utan_mondatkezdet(self):
        self.assertNotIn('NAGYBETU_NEVELO', _fajta_md('Azt írta: „Ez az Úr.” A fáradság itt áll.'))
        self.assertNotIn('NAGYBETU_NEVELO', _fajta_md('Azt írta: „Ez az Úr!” Az átok itt áll.'))
        self.assertIn('NAGYBETU_NEVELO', _fajta_md('Azt írta: „Ez az Úr” A fáradság itt áll.'))

    def test_jeloles_kihagyasa_visszafele(self):
        from lapgen.megjelenites.md.iro import JELOLES
        # betűjel (JELOLES) után: mondatkezdet
        s = '(a) A lefordított szöveg itt áll.'
        self.assertEqual(_fajtak(Sor(s, ((0, 3, JELOLES), (3, len(s), Fajta.SABLON)), ())), [])
        # sorelejére jutva: mondatkezdet; szó előtt jelöléssel: találat
        s = '<b>A</b> lap, <b>A</b> motívum itt áll.'
        t = ((0, 3, JELOLES), (3, 4, Fajta.SABLON), (4, 8, JELOLES), (8, 14, Fajta.SABLON), (14, 17, JELOLES),
             (17, 18, Fajta.SABLON), (18, 22, JELOLES), (22, len(s), Fajta.SABLON))
        t = [x for x in _talalatok([Sor(s, t, ())]) if x.fajta == 'NAGYBETU_NEVELO']
        self.assertEqual(len(t), 1)
        # fajta-térkép nélkül a sor eleji betűjel mondatkezdet
        self.assertNotIn('NAGYBETU_NEVELO', _fajta_md('(b) A lefordított szöveg itt áll.'))
        self.assertIn('NAGYBETU_NEVELO', _fajta_md('(b) szöveg és A lap itt áll.'))

    def test_cellaeleje_fajtatol_fuggetlenul(self):
        self.assertNotIn('NAGYBETU_NEVELO', _fajta_md('| Róm 9:15 | A Károli-fordítás kereszthivatkozása itt áll. |'))
        self.assertNotIn('NAGYBETU_NEVELO', _fajta_md('(a Bűn gyűrűzése) | A Vulgata itt áll.'))
        self.assertIn('NAGYBETU_NEVELO', _fajta_md('| Róm 9:15 \\| és A Károli-fordítás itt áll. |'))

    def test_idezet_kivetel(self):
        self.assertNotIn('NAGYBETU_NEVELO', _fajtak(_sor('Az idézet, A motívum itt áll.', idezet='A motívum itt áll.')))


class StrongSzo(unittest.TestCase):
    def test_rossz(self):
        self.assertIn('STRONG_SZO', _fajta_md('A vizsgálat a H0006 szót érinti.'))
        self.assertIn('STRONG_SZO', _fajta_md('Itt H0006 szavak állnak.'))
        tabla = '| Igehely | Szó |\n|---|---|\n| 1Móz 1:1 | H0006, H0007 |'
        self.assertEqual([x.sor for x in _md(tabla) if x.fajta == 'STRONG_SZO'], [3])

    def test_jo(self):
        self.assertNotIn('STRONG_SZO', _fajta_md('A szó (H0006) a vizsgálat tárgya.'))
        self.assertNotIn('STRONG_SZO', _fajta_md('| Igehely | Strong-szám |\n|---|---|\n| 1Móz 1:1 | H0006 |'))
        self.assertNotIn('STRONG_SZO', _fajta_md('| Igehely | Szó |\n|---|---|\n| 1Móz 1:1 | ádám |'))

    def test_idezet_kivetel(self):
        self.assertNotIn('STRONG_SZO', _fajtak(_sor('Idézet: a H0006 szót', idezet='a H0006 szót')))


class Ismetles(unittest.TestCase):
    def test_szoismetles_rossz(self):
        self.assertIn('ISMETLES', _fajta_md('A motívum a szakasz szakasz kulcsa.'))
        self.assertIn('ISMETLES', _fajta_md('A kapcsolat Kapcsolat jelölése itt áll.'))

    def test_szoismetles_jo(self):
        for szoveg in ('A 12 12 szám áll itt.', 'A szó, szó marad itt.', '| szó | szó |', 'Az 1Móz 1:1; 1Móz 2:3 áll itt.'):
            with self.subTest(szoveg=szoveg):
                self.assertNotIn('ISMETLES', _fajta_md(szoveg))

    def test_mondat_kétszer_egy_szakaszban(self):
        mondat = 'A motívum minden előfordulása ugyanazt a szerepet tölti be itt.'
        t = [x for x in _md('## Első\n\n%s\n\nMás sor.\n\n%s' % (mondat, mondat)) if x.fajta == 'ISMETLES']
        self.assertEqual(len(t), 1)
        self.assertIn('3, 7', t[0].reszlet)

    def test_mondat_szakaszok_kozott_es_rovid_jo(self):
        mondat = 'A motívum minden előfordulása ugyanazt a szerepet tölti be itt.'
        self.assertNotIn('ISMETLES', _fajta_md('## Első\n\n%s\n\n## Második\n\n%s' % (mondat, mondat)))
        self.assertNotIn('ISMETLES', _fajta_md('## Első\n\nRövid mondat.\n\nRövid mondat.'))

    def test_felkover_alcim_nem_ismetles(self):
        c = '**A jelentések rendje a BDB szerint és a szótár szerint**'
        self.assertNotIn('ISMETLES', _fajta_md('## Első\n\n%s\n\nA tartalom.\n\n%s' % (c, c)))
        m = 'A jelentések rendje a BDB szerint és a szótár szerint áll.'
        self.assertIn('ISMETLES', _fajta_md('## Első\n\n%s\n\nA tartalom.\n\n%s' % (m, m)))

    def test_idezet_kivetel(self):
        m = 'A motívum minden előfordulása ugyanazt a szerepet tölti be itt.'
        self.assertNotIn('ISMETLES', _fajtak(_sor('## Első'), _sor(m, idezet=m), _sor(m, idezet=m)))
        self.assertNotIn('ISMETLES', _fajtak(_sor('Idézet: a a', idezet='a a')))

    def test_mondat_ismetles_csak_a_nem_idezet_szoveget_meri(self):
        # helyes: ugyanaz az (idézet) mondat kétszer, a mondatban egyetlen SABLON karakterrel (a felsorolásjel)
        m = 'A motívum minden előfordulása ugyanazt a szerepet tölti be itt.'
        self.assertNotIn('ISMETLES', _fajtak(_sor('## Első'), _sor('- ' + m, idezet=m), _sor('- ' + m, idezet=m)))
        # helyes: azonos sablonrész (6+ szó), különböző idézet: nem ugyanaz a mondat
        sablon = 'A jelentések rendje a szótár szerint áll: '
        self.assertEqual(_fajtak(_sor('## Első'), _sor(sablon + 'egy szó', idezet='egy szó'),
                                 _sor(sablon + 'másik szó', idezet='másik szó')), [])
        # rossz: két teljesen azonos mondat, 6+ nem idézet szóval (az idézet is azonos)
        self.assertEqual(_fajtak(_sor('## Első'), _sor(sablon + 'egy szó', idezet='egy szó'),
                                 _sor(sablon + 'egy szó', idezet='egy szó')), ['ISMETLES'])
        # rossz: ugyanaz a mondat sablonszövegként kétszer (nincs idézet)
        self.assertEqual(_fajtak(_sor('## Első'), _sor(sablon + 'a vég.'), _sor(sablon + 'a vég.')), ['ISMETLES'])


class IsmetlesSzotariIdezet(unittest.TestCase):
    """A mondat-ismétlés idézetkivétele csak a szótári szöveg idézetére (B14 Thayer, B17 BDB, B18 BDB magyar; legalább 3
    szó) áll; a licencnév (B01) és a rövid jelentésszám szövegnek számít (F266.14)."""

    @staticmethod
    def _sor_nyommal(szoveg, resz, kod, fajta=Fajta.IDEZET, tipus='idezet'):
        k = szoveg.index(resz)
        tart = tuple(t for t in ((0, k, Fajta.SABLON), (k, k + len(resz), fajta),
                                 (k + len(resz), len(szoveg), Fajta.SABLON)) if t[1] > t[0])
        nyom = ((0, len(szoveg), Hivas('s.burkolo', 'sablon', ()), None),
                (k, k + len(resz), Hivas('%s:%s' % (tipus, kod), tipus, ()), None))
        return Sor(szoveg, tart, nyom)

    def test_licencmondat_ketszer_rossz(self):
        m = 'Felhasználási feltétel: a szöveg licence CC BY-SA 4.0.'
        sorok = [_sor('## Első')] + [self._sor_nyommal(m, 'CC BY-SA 4.0', 'B01') for _ in range(2)]
        self.assertEqual(_fajtak(*sorok), ['ISMETLES'])

    def test_cimke_es_rovid_szam_ketszer_rossz(self):
        m = '- bűnért való áldozat jelentés szám 2'
        sorok = [_sor('## Első')] + [self._sor_nyommal(m, '2', 'B17') for _ in range(2)]
        self.assertEqual(_fajtak(*sorok), ['ISMETLES'])

    def test_szotari_idezet_ismetlese_helyes(self):
        m = '- a bűn és a vétek mint jelentés a szótárban'
        for kod in ('B14', 'B17', 'B18'):
            sorok = [_sor('## Első')] + [self._sor_nyommal(m, 'a bűn és a vétek mint jelentés a szótárban', kod)
                                          for _ in range(2)]
            with self.subTest(kod=kod):
                self.assertEqual(_fajtak(*sorok), [])
        # a „Hiph'il 1” és a „Qal 3.b” címke + jelentésszám (két szó), nem szótári szöveg
        m3 = "  - Hiph'il 1 — elront, tönkretesz (termést, földet)"
        sorok = [_sor('## Első')] + [self._sor_nyommal(m3, "Hiph'il 1", 'B17') for _ in range(2)]
        self.assertEqual(_fajtak(*sorok), ['ISMETLES'])
        # a rövid (3 szónál kevesebb) szótári tartomány nem szövegidézet: a mondat ismétlése találat
        m2 = '- bűnért való áldozat jelentés szám 12'
        sorok = [_sor('## Első')] + [self._sor_nyommal(m2, '12', 'B18') for _ in range(2)]
        self.assertEqual(_fajtak(*sorok), ['ISMETLES'])


class SzamEgyeztetes(unittest.TestCase):
    def test_valodi_esetek(self):
        t = _fajta_md('A vizsgált görög szócsaládok száma 1; közülük 0 esetében a Vulgata eltér a héber szövegtől.')
        self.assertEqual(t.count('SZAM_EGYEZTETES'), 1)
        t = _fajta_md('A motívumot 1 kapcsolat köti 1 másik motívumhoz (Hádész/Seol: 1 kapcsolat), mind „közös '
                      'igehely”; további 1 kapcsolat megítélése nyitott.')
        self.assertEqual(t.count('SZAM_EGYEZTETES'), 1)

    def test_jo(self):
        for szoveg in ('A motívumhoz 12 kapcsolat köti, mind közös igehely.', 'A 1. pont szerint a szakasz áll itt.',
                       'Az 1Móz 3:1 és a Ézs 1–3 igehely áll itt.', 'A 0,5 arány áll itt.', 'A 0% értéke jelzés.',
                       'Az 1 vers a szakasz kulcsa.'):
            with self.subTest(szoveg=szoveg):
                self.assertNotIn('SZAM_EGYEZTETES', _fajta_md(szoveg))

    def test_ezres_szam_es_zarojel(self):
        ez = '\u00a0'
        self.assertNotIn('SZAM_EGYEZTETES', _fajta_md('A lap mind az 1%s784 verset érinti.' % ez))
        self.assertIn('SZAM_EGYEZTETES', _fajta_md('A lap mind az 1 verset érinti.'))
        self.assertNotIn('SZAM_EGYEZTETES', _fajta_md(
            'A motívum (Bűn gyűrűzése: 1 kapcsolat), mind „szomszédos”; további 3 kapcsolat nyitott.'))
        self.assertIn('SZAM_EGYEZTETES', _fajta_md('A motívum (Bűn gyűrűzése), mind „szomszédos”; további 1 kapcsolat.'))
        self.assertIn('NEVELO_SZAM', _fajta_md('a 1%s784 vers' % ez))
        self.assertNotIn('NEVELO_SZAM', _fajta_md('az 1%s784 vers' % ez))

    def test_idezet_kivetel(self):
        self.assertNotIn('SZAM_EGYEZTETES', _fajtak(_sor('Idézet: száma 1', idezet='száma 1')))

    def test_nyommal_es_dedup(self):
        mondat = 'A motívumot {n} másik motívum köti, mind közös igehely.'
        szoveg = 'A motívumot 1 másik motívum köti, mind közös igehely.'
        hivas = Hivas('K1', 'sablon', (('n', 'szam', '1', '1'),))
        # a regex már találja (1 + mind): a nyomos szabály nem ad másodikat
        sor = Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), ((0, len(szoveg), hivas, None),))
        t = [x for x in _talalatok([sor], {'K1': mondat}) if x.fajta == 'SZAM_EGYEZTETES']
        self.assertEqual(len(t), 1)
        self.assertEqual(t[0].kulcs, 'K1')
        # a regex nem találja (a szám szóval van kiírva), a nyom igen
        szoveg2 = 'A motívumot egy másik motívum köti, mind közös igehely.'
        sor2 = Sor(szoveg2, ((0, len(szoveg2), Fajta.SABLON),), ((0, len(szoveg2), hivas, None),))
        t = [x for x in _talalatok([sor2], {'K1': mondat}) if x.fajta == 'SZAM_EGYEZTETES']
        self.assertEqual(len(t), 1)
        self.assertIn('n=1', t[0].reszlet)
        # a `{szazalek}%` nem elemszám: nem találat; ugyanez `{n}` százalékjel nélkül találat
        szoveg4 = 'Mindegyik téma legalább 1%-a közös.'
        sor4 = Sor(szoveg4, ((0, len(szoveg4), Fajta.SABLON),),
                   ((0, len(szoveg4), Hivas('K7', 'sablon', (('szazalek', 'szam', '1', '1'),)), None),))
        t = _talalatok([sor4], {'K7': 'Mindegyik téma legalább {szazalek}%-a közös.'})
        self.assertEqual([x for x in t if x.fajta == 'SZAM_EGYEZTETES'], [])
        t = _talalatok([sor4], {'K7': 'Mindegyik téma legalább {szazalek} közös.'})
        self.assertEqual(len([x for x in t if x.fajta == 'SZAM_EGYEZTETES']), 1)
        # osztály 'tobb': nem találat
        h2 = Hivas('K1', 'sablon', (('n', 'szam', '12', 'tobb'),))
        sor3 = Sor(szoveg2, ((0, len(szoveg2), Fajta.SABLON),), ((0, len(szoveg2), h2, None),))
        self.assertEqual([x for x in _talalatok([sor3], {'K1': mondat}) if x.fajta == 'SZAM_EGYEZTETES'], [])


class AllitasSzam(unittest.TestCase):
    def test_rossz_nyommal(self):
        szoveg = 'A motívum minden előfordulása a Pentateuchban áll.'
        hivas = Hivas('K2', 'sablon', ())
        sor = Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), ((0, len(szoveg), hivas, None),))
        t = [x for x in _talalatok([sor]) if x.fajta == 'ALLITAS_SZAM']
        self.assertEqual(len(t), 1)
        self.assertIn('minden', t[0].reszlet)
        self.assertIn('nincs szám', t[0].reszlet)
        self.assertEqual(t[0].kulcs, 'K2')
        szoveg0 = 'Mind a 0 hely közös igehely.'
        h0 = Hivas('K3', 'sablon', (('n', 'szam', '0', '0'),))
        sor0 = Sor(szoveg0, ((0, len(szoveg0), Fajta.SABLON),), ((0, len(szoveg0), h0, None),))
        t = [x for x in _talalatok([sor0]) if x.fajta == 'ALLITAS_SZAM']
        self.assertEqual(len(t), 1)
        self.assertIn('osztály 0', t[0].reszlet)

    def test_rossz_nyom_nelkul(self):
        self.assertIn('ALLITAS_SZAM', _fajta_md('A motívum minden előfordulása a Pentateuchban áll.'))
        self.assertIn('ALLITAS_SZAM', _fajta_md('A szó csak a prófétai könyvekben áll.'))

    def test_jo(self):
        szoveg = 'Mind a 12 hely közös igehely.'
        h = Hivas('K4', 'sablon', (('n', 'szam', '12', 'tobb'),))
        sor = Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), ((0, len(szoveg), h, None),))
        self.assertNotIn('ALLITAS_SZAM', [x.fajta for x in _talalatok([sor])])
        self.assertNotIn('ALLITAS_SZAM', _fajta_md('Mind a 12 hely közös igehely.'))
        # idézetben és kézi prózában nem számít
        self.assertNotIn('ALLITAS_SZAM', _fajtak(_sor('Idézet: Mind a hely közös.', idezet='Mind a hely közös.')))
        self.assertNotIn('ALLITAS_SZAM', _fajtak(_sor('A szerkesztő: csak a szó áll itt.', proza='csak a szó áll itt.')))
        self.assertNotIn('ALLITAS_SZAM', _fajta_md('Soha többé, de ez nem a mondat része: 3 helyen.'.replace('Soha', 'Sose')))

    def test_lista_tipus_a_nyomban(self):
        szoveg = 'Mindegyik helyen Gen 1:1 áll.'
        h = Hivas('K11', 'sablon', (('helyek', 'lista(igehely)', 'Gen 1:1', '1'),))
        sor = Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), ((0, len(szoveg), h, None),))
        t = _talalatok([sor], {'K11': 'Mindegyik helyen {helyek} áll.'})
        self.assertEqual([x.fajta for x in t if x.fajta == 'SZAM_EGYEZTETES'], ['SZAM_EGYEZTETES'])

    def test_legbelso_szamos_hivas_dont(self):
        szoveg = 'A kapcsolatok közül minden szócsalád közös.'
        k = szoveg.index('minden')
        benti = (k, k + 6, Hivas('ertek.nev', 'sablon', ()), None)
        tart = ((0, len(szoveg), Fajta.SABLON),)
        kulso_tobb = (0, len(szoveg), Hivas('K8', 'sablon', (('n', 'lista(igehely)', '12', 'tobb'),)), None)
        kulso_nulla = (0, len(szoveg), Hivas('K8', 'sablon', (('n', 'lista(igehely)', '', '0'),)), None)
        kulso_semmi = (0, len(szoveg), Hivas('K8', 'sablon', ()), None)
        for kulso, vart in ((kulso_tobb, 0), (kulso_nulla, 1), (kulso_semmi, 1)):
            t = [x for x in _talalatok([Sor(szoveg, tart, (kulso, benti))]) if x.fajta == 'ALLITAS_SZAM']
            self.assertEqual(len(t), vart, kulso)
        self.assertEqual(t[0].kulcs, 'ertek.nev')

    def test_tagadott_allitas_jo(self):
        for szoveg in ('A kapcsolat nem kizárólagos jellegű.', 'A szó nem csak itt áll.', 'Ez nem minden helyre igaz.',
                       'A szó nemcsak itt áll.'):
            with self.subTest(szoveg=szoveg):
                self.assertNotIn('ALLITAS_SZAM', _fajta_md(szoveg))
        self.assertIn('ALLITAS_SZAM', _fajta_md('A kapcsolat kizárólagos jellegű.'))
        self.assertIn('ALLITAS_SZAM', _fajta_md('A szó csak itt áll, nem csak ott.'))

    def test_dedup_osztaly_1(self):
        szoveg = 'Mind a 1 hely közös igehely.'
        h = Hivas('K5', 'sablon', (('n', 'szam', '1', '1'),))
        sor = Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), ((0, len(szoveg), h, None),))
        fajtak = [x.fajta for x in _talalatok([sor], {'K5': 'Mind a {n} hely közös igehely.'})]
        self.assertNotIn('ALLITAS_SZAM', fajtak)
        self.assertEqual(fajtak.count('SZAM_EGYEZTETES'), 1)


class ZajSzukites(unittest.TestCase):
    """A zajszűkítés (F266.7; 1. ellenőrzés 5.): minden pontra rossz és helyes példa."""

    def test_a_statikus_jelmagyarazat_es_kolofon_nem_allit_az_adatrol(self):
        mondat = '- **Remez** — csak felismerés/azonosítás, következtetés nélkül.'
        self.assertNotIn('ALLITAS_SZAM', _fajta_md('## Jelmagyarázat és rövidítések\n\n' + mondat))
        self.assertNotIn('ALLITAS_SZAM', _fajta_md('## Kolofon\n\nA módszer csak értelmezésként áll.'))
        # rossz: ugyanez a mondat adatszakaszban állítás a szám igazolása nélkül
        self.assertIn('ALLITAS_SZAM', _fajta_md('## 4. Szótári háttér\n\n' + mondat))

    def test_a_mondaton_kivuli_os_szama_nem_igazol_es_nem_vadol(self):
        szoveg = 'A szótár jelöl. A motívum minden előfordulása a Pentateuchban áll.'
        k = szoveg.index('A motívum')
        tart = ((0, len(szoveg), Fajta.SABLON),)
        benti = (k, len(szoveg), Hivas('s.allit', 'sablon', ()), None)
        for osztaly in ('0', 'tobb', '1'):
            kulso = (0, len(szoveg), Hivas('s.kulso', 'sablon', (('n', 'szam', '3', osztaly),)), None)
            t = [x for x in _talalatok([Sor(szoveg, tart, (kulso, benti))]) if x.fajta == 'ALLITAS_SZAM']
            self.assertEqual(t, [], osztaly)
        # rossz: ugyanaz a hívás szám nélkül (a mondaton kívüli ősnek sincs száma): találat
        kulso = (0, len(szoveg), Hivas('s.kulso', 'sablon', ()), None)
        t = [x for x in _talalatok([Sor(szoveg, tart, (kulso, benti))]) if x.fajta == 'ALLITAS_SZAM']
        self.assertEqual([x.kulcs for x in t], ['s.allit'])
        # rossz: a mondaton belüli őst fedő nullás szám vádol
        benti_os = (k, len(szoveg), Hivas('s.allit', 'sablon', (('n', 'szam', '0', '0'),)), None)
        t = [x for x in _talalatok([Sor(szoveg, tart, (benti_os,))]) if x.fajta == 'ALLITAS_SZAM']
        self.assertEqual(len(t), 1)
        self.assertIn('osztály 0', t[0].reszlet)

    def test_az_osszesen_cimke_nem_allitas(self):
        self.assertNotIn('ALLITAS_SZAM', _fajta_md('Megvizsgált versek összesen itt áll.'))
        self.assertNotIn('ALLITAS_SZAM', _fajta_md('**Összesen** vers áll itt.'))
        # az „összes” marad
        self.assertIn('ALLITAS_SZAM', _fajta_md('Az összes keresés együtt áll itt.'))
        self.assertIn('ALLITAS_SZAM', _fajta_md('Összes helyen áll itt.'))

    def test_a_sorszam_nem_elemszam(self):
        mondat_rossz = '{i} szócikk a {n} közül'
        mondat_jo = '{i}. szócikk a {n} közül'
        szoveg = '(H2403: 1. szócikk a 2 közül)'
        szoveg_rossz = '(H2403: 1 szócikk a 2 közül)'
        hivas = Hivas('K12', 'sablon', (('i', 'szam', '1', '1'), ('n', 'szam', '2', 'tobb')))
        sor_jo = Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), ((0, len(szoveg), hivas, None),))
        sor_rossz = Sor(szoveg_rossz, ((0, len(szoveg_rossz), Fajta.SABLON),), ((0, len(szoveg_rossz), hivas, None),))
        t = _talalatok([sor_jo], {'K12': mondat_jo})
        self.assertEqual([x for x in t if x.fajta == 'SZAM_EGYEZTETES'], [])
        t = [x for x in _talalatok([sor_rossz], {'K12': mondat_rossz}) if x.fajta == 'SZAM_EGYEZTETES']
        self.assertEqual(len(t), 1)
        self.assertIn('i=1', t[0].reszlet)
        # a pontozott, számozott szakasz-hivatkozás sem elemszám
        t = _talalatok([sor_jo], {'K12': '{szakasz}.{i}. pontban szereplő közül {n}'})
        self.assertEqual([x for x in t if x.fajta == 'SZAM_EGYEZTETES'], [])


class LapSzerkezet(unittest.TestCase):
    def test_tartalomjegyzek_es_kolofon(self):
        jo = ['## Tartalomjegyzék', '', '1. [A szavak](#a-szavak)', '- [Az 1Móz szakasza](#x)', '',
              '## Kolofon', '', 'Kiadás: 3. kiadás, 2026-12-01.']
        self.assertEqual(_md('\n'.join(jo)), [])
        rossz = ['## Tartalomjegyzék', '', '- 12 szakasz tartozik ide.', '', '## Kolofon', '',
                 'Készült a 1Móz alapján, minden szó csak névelővel.']
        fajtak = [t.fajta for t in _md('\n'.join(rossz))]
        self.assertIn('SZAMKEZDET', fajtak)
        self.assertIn('NEVELO_SZAM', fajtak)

    def test_kulcs_a_nyombol(self):
        szoveg = 'Lásd a 1Móz 1 szakaszt és a 1Móz 2 szakaszt.'
        kulcsos = Hivas('K9', 'sablon', ())
        kulcsos_belso = Hivas('K10', 'sablon', ())
        k = szoveg.index('a 1Móz 2')
        sor = Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),),
                  ((0, len(szoveg), kulcsos, None), (k, k + 8, kulcsos_belso, None),
                   (0, 4, Hivas('X', 'proza', ()), None)))
        t = [x for x in _talalatok([sor]) if x.fajta == 'NEVELO_SZAM']
        self.assertEqual([x.kulcs for x in t], ['K9', 'K10'])

    def test_kulcs_a_legbelso_hivas_barmely_fajtaju(self):
        # a szöveget a `proza:indoklas_kh` kézi mező adja egy `s6.indok` sablonban: a kulcs a forrás, nem a burkoló
        szoveg = 'Az indok: a H4893 szót fordítja a vers.'
        k = szoveg.index('a H4893')
        burkolo = (0, len(szoveg), Hivas('s6.indok', 'sablon', ()), None)
        forras = (k, len(szoveg) - 1, Hivas('proza:indoklas_kh', 'proza', ()), None)
        sor = Sor(szoveg, ((0, k, Fajta.SABLON), (k, len(szoveg) - 1, Fajta.PROZA), (len(szoveg) - 1, len(szoveg), Fajta.SABLON)),
                  (burkolo, forras))
        t = [x for x in _talalatok([sor]) if x.fajta == 'STRONG_SZO']
        self.assertEqual([x.kulcs for x in t], ['proza:indoklas_kh'])
        # a burkolón kívüli (a forrást nem fedő) hely kulcsa a burkoló sablon
        szoveg2 = 'Az a H0006 szót mondja.'
        sor2 = Sor(szoveg2, ((0, len(szoveg2), Fajta.SABLON),),
                   ((0, len(szoveg2), Hivas('s6.indok', 'sablon', ()), None), (20, 22, Hivas('proza:x', 'proza', ()), None)))
        t = [x for x in _talalatok([sor2]) if x.fajta == 'STRONG_SZO']
        self.assertEqual([x.kulcs for x in t], ['s6.indok'])
        # az idézet kulcsa is: a más fajta ugyanígy a legbelsőt választja
        szoveg3 = 'Sorszám: a 1Móz 1 szakasz.'
        sor3 = Sor(szoveg3, ((0, len(szoveg3), Fajta.SABLON),),
                   ((0, len(szoveg3), Hivas('K1', 'sablon', ()), None), (9, 18, Hivas('idezet:B16', 'idezet', ()), None)))
        t = [x for x in _talalatok([sor3]) if x.fajta == 'NEVELO_SZAM']
        self.assertEqual([x.kulcs for x in t], ['idezet:B16'])


class BdbPeldaCimke(unittest.TestCase):
    """A jelentéscímke BDB-idézete nem végződhet az első példa leírásával (F269, HF01)."""

    @staticmethod
    def _sor(szoveg, resz, kod='B18', hivas='e2.jelentes.cimke'):
        k = szoveg.index(resz)
        nyom = ((0, len(szoveg), Hivas(hivas, 'sablon', ()), None), (k, k + len(resz), Hivas('idezet:' + kod, 'idezet', ()), None))
        return Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), nyom)

    def _t(self, szoveg, resz, **kw):
        return [x for x in _talalatok([self._sor(szoveg, resz, **kw)]) if x.fajta == 'BDB_PELDA_CIMKE']

    def test_rossz(self):
        t = self._t('(mély) tenger, amely elborítja Tírust · 2', '(mély) tenger, amely elborítja Tírust')
        self.assertEqual(len(t), 1)
        self.assertIn('amely elborítja', t[0].reszlet)
        self.assertEqual(t[0].kulcs, 'idezet:B18')

    def test_jo(self):
        self.assertEqual(self._t('(mély) tenger · 2', '(mély) tenger'), [])
        # a kézi (nem idezet:B18) címke nem mérődik; a nem címke-hívásban álló idézet sem
        self.assertEqual(self._t('A megművelt föld, amely táplál · 1', 'A megművelt föld, amely táplál', kod='B16'), [])
        self.assertEqual(self._t('A tenger, amely elborít', 'A tenger, amely elborít', hivas='k1.mas'), [])


class IgehelySorrend(unittest.TestCase):
    """A `lista(igehely)` értékű hívás elemeinek kánoni sorrendje (F269, HF113)."""
    KONYVEK_K = ('1Móz', '2Móz', 'Préd', 'Zsolt')

    @staticmethod
    def _sor(szoveg, lista, tipus='lista(igehely)', hivas=None):
        hivas = hivas or Hivas('d13.egyen.torzs', 'sablon', (('versek', tipus, lista, 'tobb'),))
        return Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), ((0, len(szoveg), hivas, None),)), hivas

    def _t(self, *sorok, konyvek=KONYVEK_K):
        return [x for x in hibafajta.talalatok(list(sorok), None, konyvek) if x.fajta == 'IGEHELY_SORREND']

    def test_rossz(self):
        sor, _h = self._sor('Elutasított versek: Préd 1:13, Préd 1:2', 'Préd 1:13, Préd 1:2')
        t = self._t(sor)
        self.assertEqual(len(t), 1)
        self.assertIn('Préd 1:13 → Préd 1:2', t[0].reszlet)
        self.assertEqual(t[0].kulcs, 'd13.egyen.torzs')

    def test_jo(self):
        sor, _h = self._sor('Versek: 1Móz 3:1, Préd 1:2, Préd 1:13', '1Móz 3:1, Préd 1:2, Préd 1:13')
        self.assertEqual(self._t(sor), [])
        # ismeretlen könyvű elem nem mérődik; könyvlista nélkül nincs találat
        sor2, _h = self._sor('Versek: Sir 3:47, 1Móz 1:1', 'Sir 3:47, 1Móz 1:1')
        self.assertEqual(self._t(sor2), [])
        sor3, _h = self._sor('Versek: Préd 1:13, Préd 1:2', 'Préd 1:13, Préd 1:2')
        self.assertEqual(self._t(sor3, konyvek=()), [])

    def test_egy_hivas_egyszer_tobb_soron(self):
        sor, h = self._sor('Versek: Préd 1:13, Préd 1:2', 'Préd 1:13, Préd 1:2')
        sor2 = Sor('Ismét: Préd 1:13, Préd 1:2', sor.tartomanyok, ((0, 5, h, None),))
        t = self._t(sor, sor2)
        self.assertEqual([x.sor for x in t], [1])


class IgehelyKonyv(unittest.TestCase):
    """Ismeretlen könyvrövidítés az igehelyben (F269, HF130): a kapu csak mér, a javítás adatkérdés."""
    KONYVEK_K = ('1Móz', 'Ézs', 'JSir')

    def _t(self, szoveg, tipus, ertek, konyvek=KONYVEK_K):
        hivas = Hivas('k3.hely', 'sablon', (('hely', tipus, ertek, ''),))
        sor = Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), ((0, len(szoveg), hivas, None),))
        return [x for x in hibafajta.talalatok([sor], None, konyvek) if x.fajta == 'IGEHELY_KONYV']

    def test_rossz(self):
        t = self._t('Hely: Sir 3:47', 'igehely', 'Sir 3:47')
        self.assertEqual(len(t), 1)
        self.assertIn('Sir 3:47', t[0].reszlet)
        t = self._t('Helyek: 1Móz 1:1, Sir 3:47', 'lista(igehely)', '1Móz 1:1, Sir 3:47')
        self.assertEqual(len(t), 1)
        # a tartomány (az `Igehely` nem értelmezi) könyve is mérődik
        self.assertEqual(len(self._t('Hely: Sir 3:47–48', 'igehely', 'Sir 3:47–48')), 1)
        self.assertEqual(self._t('Hely: 1Móz 1:1–3', 'igehely', '1Móz 1:1–3'), [])

    def test_jo(self):
        self.assertEqual(self._t('Hely: JSir 3:47', 'igehely', 'JSir 3:47'), [])
        self.assertEqual(self._t('Helyek: 1Móz 1:1, JSir 3:47', 'lista(igehely)', '1Móz 1:1, JSir 3:47'), [])
        self.assertEqual(self._t('Hely: Sir 3:47', 'igehely', 'Sir 3:47', konyvek=()), [])


class CsoportElso(unittest.TestCase):
    """A csoportos sor helye a csoport kánoni első verse (F269, HF02); a csoportokat a hívó adja."""
    KONYVEK_K = ('1Móz', '2Móz', '1Kir')
    CSOPORTOK = [{'1Kir 1:52', '1Móz 2:17', '2Móz 5:19'}, {'2Móz 1:1', '2Móz 1:2'}]

    @staticmethod
    def _sor(hely, n, mondat='k3.miert.teljesseg.csoport', helykulcs='s6.hely'):
        szoveg = '| %s | A teljes keresés, %s versből itt csak az első |' % (hely, n)
        csoport = Hivas(mondat, 'sablon', (('n', 'szam', str(n), 'tobb'),))
        h = Hivas(helykulcs, 'sablon', (('hely', 'igehely', hely, ''),))
        return Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),),
                   ((2, 2 + len(hely), h, None), (len(hely) + 5, len(szoveg) - 1, csoport, None)))

    def _t(self, sor, csoportok=CSOPORTOK, konyvek=KONYVEK_K):
        return [x for x in hibafajta.talalatok([sor], None, konyvek, csoportok) if x.fajta == 'CSOPORT_ELSO']

    def test_rossz(self):
        t = self._t(self._sor('1Kir 1:52', 3))
        self.assertEqual(len(t), 1)
        self.assertIn('nem az 3 verses csoport első verse', t[0].reszlet)
        t = self._t(self._sor('1Móz 2:17', 5, mondat='k3.miert.teljesseg.halo.csoport', helykulcs='k3.hely.tartomany'))
        self.assertIn('nincs ilyen (5 verses) csoport', t[0].reszlet)

    def test_jo(self):
        self.assertEqual(self._t(self._sor('1Móz 2:17', 3)), [])
        self.assertEqual(self._t(self._sor('2Móz 1:1', 2, mondat='k3.miert.teljesseg.halo.csoport')), [])
        # csoportok vagy könyvlista nélkül nincs találat
        self.assertEqual(self._t(self._sor('1Kir 1:52', 3), csoportok=None), [])
        self.assertEqual(self._t(self._sor('1Kir 1:52', 3), konyvek=()), [])


if __name__ == '__main__':
    unittest.main()
