"""F270 (241 Z20, 2. kör): a hibafajtánkénti javítások és kapuik, kis egységeken (lapgenerálás nélkül).

A (HF07) szo_versei; B (HF13/HF14/HF32/HF33) a szavankénti számláló saját ítélete; C (HF11) a hamis párhuzam; D (HF12) a
kétszer álló szó pontja; E (K6) a Siralmak könyvalakja; F a 12-15. hibafajta-kapu.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f270
"""
import sys
import unittest
from collections import namedtuple
from types import SimpleNamespace
from unittest import mock

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet, hibafajta
from lapgen.bemenet import kartya as K
from lapgen.bemenet.karoli_kereso import KeresoIndex
from lapgen.bemenet.konyvek import Konyvek
from lapgen.szamitas import lxx as LX
from lapgen.szamitas import szocikkek as SZ
from lapgen.szamitas import szotari_karoli as SK
from lapgen.szoveg import Fajta, Igehely, MotivumId, Strong

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def _forrasok(sorok, token_szam):
    """Egy `_Forrasok` a valódi Károli-bemenettel, kézi sorokkal és kézi TAHOT-számlálóval."""
    f = object.__new__(SZ._Forrasok)
    f.b = bemenet.Bemenet(kozos.GYOKER)
    f.sorok = sorok
    f.kiejtes = SimpleNamespace(token_szam=lambda vers, strong: token_szam(vers.kod, strong.kod))
    return f


def _kezi_sor(hely, *strongok):
    return SimpleNamespace(igehely=Igehely(hely), strongok=tuple(Strong(s) for s in strongok))


class A_SzoVersei(unittest.TestCase):
    def test_tobb_verses_sor_csak_a_szo_versei(self):
        f = _forrasok([_kezi_sor('1Móz 4:10-11', 'H0779')], lambda v, s: 1 if v == '1Móz 4:11' else 0)
        self.assertEqual([v.kod for v in f.szo_versei(Strong('H0779'))], ['1Móz 4:11'])

    def test_egyverses_sor_mindig_marad(self):
        f = _forrasok([_kezi_sor('1Móz 4:10', 'H0779')], lambda v, s: 0)
        self.assertEqual([v.kod for v in f.szo_versei(Strong('H0779'))], ['1Móz 4:10'])

    def test_adathiany_a_sor_minden_verse_marad(self):
        f = _forrasok([_kezi_sor('1Móz 4:10-11', 'H0779')], lambda v, s: 0)
        self.assertEqual([v.kod for v in f.szo_versei(Strong('H0779'))], ['1Móz 4:10', '1Móz 4:11'])

    def test_gorog_szo_minden_verse_marad(self):
        f = _forrasok([_kezi_sor('Mt 24:37-38', 'G3957')], lambda v, s: 0)
        self.assertEqual([v.kod for v in f.szo_versei(Strong('G3957'))], ['Mt 24:37', 'Mt 24:38'])

    def test_masik_szo_sora_nem_szamit(self):
        f = _forrasok([_kezi_sor('1Móz 4:10', 'H0001'), _kezi_sor('1Móz 4:11', 'H0779')], lambda v, s: 1 if v == '1Móz 4:11' and s == 'H0779' else 0)
        self.assertEqual([v.kod for v in f.szo_versei(Strong('H0779'))], ['1Móz 4:11'])

    def test_valodi_adat(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        f = SZ.forrasok(b, MotivumId('HAMART-001'))
        kodok = [v.kod for v in f.szo_versei(Strong('H0779'))]
        self.assertIn('1Móz 4:11', kodok)
        self.assertNotIn('1Móz 4:10', kodok)


class B_SajatItelet(unittest.TestCase):
    def test_a_sor_szava_marad_es_a_valtozatlan_ag_nem_valtozik(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        f = SZ.forrasok(b, MotivumId('HAMART-001'))
        sz = LX._Szamito(f)
        vers = Igehely('1Móz 6:13')
        h2555 = Strong('H2555')
        tokenek, _sor_, _nyers = sz.vers_itelet(vers, (h2555,), sajat=True)
        self.assertEqual(tokenek, (h2555,))
        tokenek, _sor_, _nyers = sz.vers_itelet(vers, (h2555,))
        self.assertEqual([t.kod for t in tokenek], ['H7843'])   # a mai viselkedés: hídszóra váltott token

    def test_az_5_szakasz_tablaja_nem_valtozik(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        m = LX.osszevetes(SZ.forrasok(b, MotivumId('HAMART-001')))
        self.assertEqual(m.szamlalo, LX.Szamlalo(egyezo=6, szocsalad=6, eltero=1, nincs_par=20, minusz=0,   # K37: 7 -> 6 (az 5Móz 28:18 kikerült)
                                                 fuggoben=13, szamozas=1))
        szamok = {sz.strong.kod: sz.szamlalo.osszes() for sz in m.szavankent}
        # F241-K10 (HF29): 4 -> 6, mert a szó a 3:17-ben és az 5:29-ben is áll (a TAHOT szerint; a motívumsoruk más kulcsszóé)
        self.assertEqual(szamok['H0779'], 5)   # K37: 6 -> 5 (az 5Móz 28:18 kikerült); a 1Móz 4:10-11 tartományból csak a 4:11 számít
        self.assertNotIn('1Móz 4:10', [v.kod for v in dict(m.szo_versek)[Strong('H0779')]])

    def test_szopar_minden_szo_a_sajat_versein(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        m = LX.osszevetes(SZ.forrasok(b, MotivumId('ISTENTISZT-001')))
        for sz in m.szavankent:
            self.assertEqual(sz.szamlalo.osszes(), len(dict(m.szo_versek)[sz.strong]))
        self.assertEqual(sorted(sz.strong.kod for sz in m.szavankent), ['H7121', 'H8034'])
        # HF32: a sém (H8034) nem kapja a kárá ἐπικαλέω-egyezését (az ἐπικαλέω a sémhez csak a καλέω szócsaládján át
        # illeszkedik, a kárá-nak közvetlen megfelelője); a kárá egyezése változatlan
        szamok = {sz.strong.kod: sz.szamlalo for sz in m.szavankent}
        self.assertEqual(szamok['H8034'].egyezo, 0)
        self.assertEqual(szamok['H7121'].egyezo, 13)

    def test_szocsaladon_at_illeszkedo_egyezes_tarsszo_nelkul_marad(self):
        # az árar (H0779) LXX-verseiben az ἐπikατάρατος a szó szócsaládján át illeszkedik, más sorszó nincs: egyező
        b = bemenet.Bemenet(kozos.GYOKER)
        m = LX.osszevetes(SZ.forrasok(b, MotivumId('HAMART-001')))
        self.assertEqual({sz.strong.kod: sz.szamlalo for sz in m.szavankent}['H0779'].egyezo, 3)   # F241-K10: 3 -> 4 (mért); K37: 4 -> 3 (az 5Móz 28:18 kikerült)


class C_HamisParhuzam(unittest.TestCase):
    """A hamis párhuzam a Károli teljes szövegén keres, az együtt kereső olvasó alapján (F241 D23, DT-F241w): a
    kombináció kulcsszavai a `KeresoIndex.versek` találatainak metszetei, szövetségi szűrés nélkül."""

    def _szamolo(self, versek, kulcsszavak):
        sz = object.__new__(SK._Szamolo)
        sz.f = SimpleNamespace(konyvek=bemenet.b63_konyvek(bemenet.Bemenet(kozos.GYOKER)))
        sz.b = None
        sz.karoli = SimpleNamespace(mind=lambda: list(versek.items()), versek=lambda h: (h,))
        index = KeresoIndex({k: {k} for k in kulcsszavak}, list(versek.items()), set())
        sz.kereso = lambda: index
        return sz

    def _hamis(self, versek, strongok, kulcs, sorok):
        sz = self._szamolo(versek, {k for v in kulcs.values() for k in v})
        tabla = SimpleNamespace(sorok=lambda kod: [(s, 0, 0, 0) for s in strongok.get(kod, ())])
        with mock.patch.object(SK.szavak_be, 'b08_tahot', return_value=tabla), \
                mock.patch.object(SK.szavak_be, 'b09_tagnt', return_value=SimpleNamespace(sorok=lambda kod: [])):
            return sz.hamis(sorok, kulcs)

    @staticmethod
    def _sorok(*kombok):
        return [SimpleNamespace(igehely=Igehely('Gal 9:9'), strongok=tuple(SimpleNamespace(kod=k) for k in komb))
                for komb in kombok]

    def test_hebraj_kulcs_az_ujszovetseg_versen_is_mer(self):
        kombo = frozenset({'H0001', 'H0009'})
        versek = {'Zsolt 1:1': 'a hív szó', 'Mt 1:1': 'a hív szó'}
        strongok = {'Zsolt 1:1': ['H0001'], 'Mt 1:1': ['H0001']}
        hamis = self._hamis(versek, strongok, {kombo: ['hív']}, self._sorok(kombo))
        self.assertEqual([v for v, _ in hamis], ['Zsolt 1:1', 'Mt 1:1'])

    def test_gorog_kulcs_az_oszovetseg_versen_is_mer(self):
        kombo = frozenset({'G0002', 'G0008'})
        versek = {'Zsolt 1:1': 'a kiált szó', 'Mt 1:1': 'a kiált szó'}
        strongok = {'Zsolt 1:1': ['G0002'], 'Mt 1:1': ['G0002']}
        hamis = self._hamis(versek, strongok, {kombo: ['kiált']}, self._sorok(kombo))
        self.assertEqual([v for v, _ in hamis], ['Zsolt 1:1', 'Mt 1:1'])

    def test_vegyes_kombinacio_mindket_szovetsegen_mer(self):
        kombo = frozenset({'H0001', 'G0002'})
        versek = {'Zsolt 1:1': 'a hív szó', 'Mt 1:1': 'a hív szó'}
        strongok = {'Zsolt 1:1': ['H0001'], 'Mt 1:1': ['G0002']}
        hamis = self._hamis(versek, strongok, {kombo: ['hív']}, self._sorok(kombo))
        self.assertEqual([v for v, _ in hamis], ['Zsolt 1:1', 'Mt 1:1'])

    def test_egyutt_keres_minden_kulcsszo_kell(self):
        """Két kulcsszavú kombináció: csak az a vers hamis, amelyben mindkettő áll (az olvasó együtt keresése)."""
        kombo = frozenset({'H0001', 'H0009'})
        versek = {'Zsolt 1:1': 'a hív név', 'Zsolt 1:2': 'a hív szó', 'Zsolt 1:3': 'a név'}
        hamis = self._hamis(versek, {}, {kombo: ['hív', 'név']}, self._sorok(kombo))
        self.assertEqual([v for v, _ in hamis], ['Zsolt 1:1'])

    def test_a_motivum_sajat_verse_es_a_teljes_kombinacio_kimarad(self):
        kombo = frozenset({'H0001', 'H0009'})
        versek = {'Gal 9:9': 'a hív szó', 'Zsolt 1:1': 'a hív szó', 'Zsolt 1:2': 'a hív szó'}
        strongok = {'Zsolt 1:1': ['H0001'], 'Zsolt 1:2': ['H0001', 'H0009']}
        hamis = self._hamis(versek, strongok, {kombo: ['hív']}, self._sorok(kombo))
        self.assertEqual([v for v, _ in hamis], ['Zsolt 1:1'])

    def test_masik_szo_a_motivum_minden_szava_a_kivaltok_tagjai_nelkul(self):
        egyik, masik = frozenset({'H0001', 'H0009'}), frozenset({'H0005', 'H0006'})
        versek = {'Zsolt 1:1': 'a hív szó'}
        # a vers kiváltója az `egyik` kombináció (a kulcsszava áll); a `masik` kombinációnak nincs kulcsszava
        strongok = {'Zsolt 1:1': ['H0001', 'H0005']}
        hamis = self._hamis(versek, strongok, {egyik: ['hív']}, self._sorok(egyik, masik))
        self.assertEqual(hamis, [('Zsolt 1:1', ['H0005'])])


class D_KetszerAlloSzo(unittest.TestCase):
    def _g(self, token_szam, kut):
        r = {'utvonal': '1', 'sorszam': 5, 'nyers': 'x', 'okkod': '', 'vers_feloldas': ''}
        return SimpleNamespace(
            vers_sorok=lambda strong, vers: [r], tartomanyban=lambda strong, vers: [],
            pelda_szocikk=lambda strong, sor: ('B1', None), token_szam=lambda vers, strong: token_szam,
            kutatoi_szakasz=lambda szotar, strong, kulcs: ('B1', kulcs) if kulcs == kut else None)

    FA = ([{'szakaszok': [(('B1', '1'), None, None, None, None)]}], {})

    def test_ketszer_allo_szo_kutatoi_kulcs_nelkul_pont_nelkul(self):
        p = K.bdb_pontok(self._g(2, '1'), 'H8415', ['Zsolt 42:8'], {}, self.FA, {})
        self.assertEqual(p.pont_nelkul, ['Zsolt 42:8'])
        self.assertEqual(p.vers_pont, [])

    def test_ketszer_allo_szo_kutatoi_kulccsal_ponttal(self):
        p = K.bdb_pontok(self._g(2, '1'), 'H8415', ['Zsolt 42:8'], {}, self.FA, {'Zsolt 42:8': '1'})
        self.assertEqual(p.pont_nelkul, [])
        self.assertEqual(p.vers_pont, [('Zsolt 42:8', ('B1', '1'))])

    def test_a_kutatoi_kulcs_alatt_nem_eso_sor_pont_nelkul(self):
        p = K.bdb_pontok(self._g(2, '2'), 'H8415', ['Zsolt 42:8'], {}, self.FA, {'Zsolt 42:8': '2'})
        self.assertEqual(p.pont_nelkul, ['Zsolt 42:8'])

    def test_egyszer_allo_szo_valtozatlan(self):
        p = K.bdb_pontok(self._g(1, '1'), 'H8415', ['Zsolt 42:8'], {}, self.FA)
        self.assertEqual(p.vers_pont, [('Zsolt 42:8', ('B1', '1'))])


class E_Siralmak(unittest.TestCase):
    KONYVEK = Konyvek({'JSir': 0, '1Móz': 1}, frozenset(), {}, adat_lap={'Sir': 'JSir'})

    def test_lap_igehely_es_adat_kod(self):
        self.assertEqual(self.KONYVEK.lap_igehely(Igehely('Sir 2:8')).kod, 'JSir 2:8')
        self.assertEqual(self.KONYVEK.lap_igehely(Igehely('Sir 2:8-9')).kod, 'JSir 2:8-9')
        self.assertEqual(self.KONYVEK.lap_igehely(Igehely('1Móz 1:1')).kod, '1Móz 1:1')
        self.assertEqual(self.KONYVEK.adat_kod('JSir 2:8'), 'Sir 2:8')
        self.assertEqual(self.KONYVEK.adat_kod('1Móz 1:1'), '1Móz 1:1')
        self.assertEqual(self.KONYVEK.adat_alak, {'Sir': 'JSir'})

    def test_kanoni_kulcs_az_adat_alakot_a_tabla_helyen_rendezi(self):
        self.assertEqual(self.KONYVEK.kanoni_kulcs(Igehely('Sir 2:8')), self.KONYVEK.kanoni_kulcs(Igehely('JSir 2:8')))
        self.assertEqual(self.KONYVEK.kanoni_kulcs(Igehely('Sir 2:8'))[0], 0)

    def test_forrasalak_elfogadja_az_adat_alakot(self):
        self.assertEqual(self.KONYVEK.forrasalak_igehely('Sir 2:8').kod, 'JSir 2:8')

    def test_tabla_nelkul_nincs_leképezes(self):
        ures = Konyvek({'JSir': 0}, frozenset(), {})
        self.assertEqual(ures.adat_alak, {})
        self.assertEqual(ures.lap_igehely(Igehely('Sir 2:8')).kod, 'Sir 2:8')
        self.assertEqual(ures.adat_kod('JSir 2:8'), 'JSir 2:8')

    def test_b80_nelkuli_jegyzek_ures_leképezes(self):
        with open(kozos.GYOKER + '/konkordancia/Konyv_normalizalo_tabla.tsv', encoding='utf-8', newline='') as fajl:
            tabla = fajl.read()
        repo = kozos.alap_minirepo(
            jegyzek_sorok=[('B63', 'konkordancia/Konyv_normalizalo_tabla.tsv', 'k', 'igen', '-', '-', 'aktiv', '-', '-',
                            'manual')],
            tovabbi={'konkordancia/Konyv_normalizalo_tabla.tsv': tabla})
        try:
            self.assertEqual(bemenet.b63_konyvek(bemenet.Bemenet(repo.gyoker)).adat_alak, {})
        finally:
            repo.torol()

    def test_valodi_tabla(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        self.assertEqual(bemenet.b63_konyvek(b).adat_alak, {'Sir': 'JSir'})
        karoli = bemenet.b07_karoli(b)
        vers = Igehely('JSir 2:8')
        self.assertTrue(karoli.van(vers))
        self.assertIsNotNone(karoli.szoveg(vers))
        self.assertEqual(karoli.sorrend(vers), karoli.sorrend(Igehely('Sir 2:8')))
        self.assertEqual([v.kod for v in karoli.versek(Igehely('JSir 2:8-9'))], ['Sir 2:8', 'Sir 2:9'])


# --- F. a 12-15. hibafajta-kapu ---------------------------------------------------------------------------------------
Sor = namedtuple('Sor', 'szoveg tartomanyok nyom')
Hivas = namedtuple('Hivas', 'kulcs fajta ertekek')
KONYVEK = ('1Móz', '2Móz', 'Ézs', 'Zsolt', '1Kir')


def _h(kulcs, **ertekek):
    return Hivas(kulcs, 'sablon', tuple((n, 'lathato', v, '') for n, v in ertekek.items()))


def _sor(szoveg, *hivasok):
    """Sor nyommal: minden hívás (resz, Hivas) a `resz` első előfordulásának helyén (a külső hívás előbb)."""
    nyom = []
    for resz, hivas in hivasok:
        k = szoveg.index(resz)
        nyom.append((k, k + len(resz), hivas, None))
    return Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), tuple(nyom))


def _talalatok(fajta, sorok, szo_all=None, versek=None):
    return [t for t in hibafajta.talalatok(sorok, None, KONYVEK, None, szo_all, versek) if t.fajta == fajta]


class F_Szerkezet(unittest.TestCase):
    def test_tizenot_fajta(self):
        self.assertEqual(len(hibafajta.FAJTAK), 33)   # 16–21.: F270 (teszt_f270_e); 22–31.: F278 (teszt_f278_d); 32–33.: F241-D20 (teszt_hibafajta_d20)
        self.assertEqual([f[0] for f in hibafajta.FAJTAK[11:15]],
                         ['NEM_ALLO_SZO', 'SZO_VERSSZAM', 'HAMIS_MASIK', 'PONT_HOZZARENDELES'])


class F12_NemAlloSzo(unittest.TestCase):
    @staticmethod
    def _kartya(strong='H0779', helyein='s4.p2.helyein.csoport'):
        cim = _sor('#### H0779 — חָמָס · BDB-szótár', ('#### H0779 — חָמָס · BDB-szótár', _h('s4.p2.cim.heber', strong=strong,
                                                                                            szo='חָמָס')))
        szoveg = '**A motívum helyein:** 1Móz 4:10, 4:11 → pont'
        helyek = _sor(szoveg, ('1Móz 4:10, 4:11 → pont', _h(helyein, versek='1Móz 4:10, 4:11', nevek='pont')),
                      ('1Móz 4:10', _h('s4.p2.vers', vers='1Móz 4:10')), ('4:11', _h('s4.p2.vers.resz', vers='4:11')))
        return [cim, helyek]

    def test_rossz(self):
        t = _talalatok('NEM_ALLO_SZO', self._kartya(), lambda s, v: v != '1Móz 4:10')
        self.assertEqual(len(t), 1)
        self.assertIn('1Móz 4:10', t[0].reszlet)

    def test_rossz_resz_vers_a_megelozo_konyvvel(self):
        t = _talalatok('NEM_ALLO_SZO', self._kartya(), lambda s, v: v != '1Móz 4:11')
        self.assertEqual(len(t), 1)
        self.assertIn('1Móz 4:11', t[0].reszlet)

    def test_helyes(self):
        self.assertEqual(_talalatok('NEM_ALLO_SZO', self._kartya(), lambda s, v: True), [])

    def test_nem_idezi_mondat_is_meri(self):
        t = _talalatok('NEM_ALLO_SZO', self._kartya(helyein='s4.p2.helyein.nem_idezi'), lambda s, v: False)
        self.assertEqual(len(t), 2)

    def test_gorog_kartya_es_hivo_nelkul_nincs_talalat(self):
        self.assertEqual(_talalatok('NEM_ALLO_SZO', self._kartya(strong='G3957'), lambda s, v: False), [])
        self.assertEqual(_talalatok('NEM_ALLO_SZO', self._kartya(), None), [])


def _tabla2(hely, strong, *tovabbi):
    szoveg = '| %s | %s | %s |' % (hely, strong, ' '.join(r for r, _h_ in tovabbi) or 'tartalom')
    return _sor(szoveg, (hely, _h('e2.igehely_link', hely=hely, horgony='x')),
                (strong, _h('e2.strong', strongok=strong)), *[(r, h) for r, h in tovabbi])


class F13_SzoVersszam(unittest.TestCase):
    SZO = 'חָמָס'

    def _sorok(self, n, hely='1Móz 4:10-11', strong='H0779'):
        nyelvi = _sor('**חָמָס** · H0779 · 4 ószövetségi hely: x', ('**חָמָס** · H0779 · 4 ószövetségi hely: x',
                                                                   _h('s4.p9.sor.heber', szo=self.SZO, strong='H0779')))
        mondat = _sor('חָמָס (chámász) a motívum %s ószövetségi versében áll' % n,
                      ('חָמָס (chámász) a motívum %s ószövetségi versében áll' % n,
                       _h('s4.p6.szo', nev='%s (chámász)' % self.SZO, n=str(n))))
        return [_tabla2(hely, strong), nyelvi, mondat]

    @staticmethod
    def _versek(hely):
        return ('1Móz 4:10', '1Móz 4:11') if hely == '1Móz 4:10-11' else (hely,)

    def test_rossz_a_tartomany_szo_nelkuli_versevel(self):
        t = _talalatok('SZO_VERSSZAM', self._sorok(2), lambda s, v: v == '1Móz 4:11', self._versek)
        self.assertEqual(len(t), 1)
        self.assertIn('H0779', t[0].reszlet)

    def test_helyes_egy_verses(self):
        self.assertEqual(_talalatok('SZO_VERSSZAM', self._sorok(1), lambda s, v: v == '1Móz 4:11', self._versek), [])

    def test_konzervativ_adathiany_a_sor_minden_verse(self):
        self.assertEqual(_talalatok('SZO_VERSSZAM', self._sorok(2), lambda s, v: False, self._versek), [])

    def test_nullaelemes_mondat_nem_ad_hamis_talalatot(self):
        sorok = self._sorok(0)
        # a szó nincs a 2. táblában: nincs elvárt szám, nincs találat
        sorok[0] = _tabla2('1Móz 4:10', 'H0001')
        self.assertEqual(_talalatok('SZO_VERSSZAM', sorok, lambda s, v: True, self._versek), [])

    def test_hivo_nelkul_nincs_talalat(self):
        self.assertEqual(_talalatok('SZO_VERSSZAM', self._sorok(2), None, None), [])


class F14_HamisMasik(unittest.TestCase):
    def _sorok(self, szavak_24_6='שֵׁם'):
        nyelvi = [_sor('**קָרָא** · H7121', ('**קָרָא** · H7121', _h('s4.p9.sor.heber', szo='קָרָא', strong='H7121'))),
                  _sor('**שֵׁם** · H8034', ('**שֵׁם** · H8034', _h('s4.p9.sor.heber', szo='שֵׁם', strong='H8034')))]
        kulcs = _sor('ἐπικαλέω: „hív”', ('ἐπικαλέω: „hív”', _h('s4.p14.kulcs', szo='ἐπικαλέω', kulcsszavak='hív')))
        szoveg = '- Ézs 24:6 (a versben: %s), 24:7 — 2 vers' % szavak_24_6
        hamis = _sor(szoveg, (szoveg, _h('s4.p14.konyv_sor', konyv='Ézs', versek='x', db='2')),
                     ('24:6 (a versben: %s)' % szavak_24_6, _h('s4.p14.vers.szoval', vers='24:6', szavak=szavak_24_6)),
                     ('24:7', _h('s4.p14.vers', vers='24:7')))
        return nyelvi + [kulcs, hamis]

    def test_nem_nevezett_szo_es_nem_allo_nevezett_szo(self):
        # a H7121 áll a 24:7-ben, de nincs megnevezve; a H8034 a 24:6 zárójelében áll, de a versben nem
        t = _talalatok('HAMIS_MASIK', self._sorok(), lambda s, v: (s, v) == ('H7121', 'Ézs 24:7'))
        reszletek = sorted(x.reszlet for x in t)
        self.assertEqual(len(t), 2, reszletek)
        self.assertTrue(any('H7121' in r and 'Ézs 24:7' in r for r in reszletek))
        self.assertTrue(any('H8034' in r and 'Ézs 24:6' in r for r in reszletek))

    def test_helyes(self):
        self.assertEqual(_talalatok('HAMIS_MASIK', self._sorok(), lambda s, v: (s, v) == ('H8034', 'Ézs 24:6')), [])

    def test_hivo_nelkul_nincs_talalat(self):
        self.assertEqual(_talalatok('HAMIS_MASIK', self._sorok(), None), [])


class F15_PontHozzarendeles(unittest.TestCase):
    @staticmethod
    def _sorok(vers='1Móz 4:26'):
        cim = _sor('#### H8034 — שֵׁם · BDB-szótár', ('#### H8034 — שֵׁם · BDB-szótár', _h('s4.p2.cim.heber', strong='H8034',
                                                                                         szo='שֵׁם')))
        szoveg = '**A motívum helyein:** %s → pont' % vers
        helyek = _sor(szoveg, ('%s → pont' % vers, _h('s4.p2.helyein.csoport', versek=vers, nevek='pont')),
                      (vers, _h('s4.p2.vers', vers=vers)))
        tabla = _tabla2('1Móz 4:26', 'H8034', ('—', _h('e2.jelentes.nincs_hozzarendeles')))
        return [tabla, cim, helyek]

    def test_rossz(self):
        t = _talalatok('PONT_HOZZARENDELES', self._sorok(), lambda s, v: True, lambda h: (h,))
        self.assertEqual(len(t), 1)
        self.assertIn('1Móz 4:26', t[0].reszlet)

    def test_helyes_masik_vers(self):
        self.assertEqual(_talalatok('PONT_HOZZARENDELES', self._sorok('1Móz 4:25'), lambda s, v: True,
                                    lambda h: (h,)), [])

    def test_tokenenkent_gondolatjel(self):
        tabla = _tabla2('1Kir 18:24', 'H8034', ('H8034: —', _h('e2.jelentes.tokenenkent', strong='H8034', tartalom='—')))
        cim = self._sorok('1Kir 18:24')[1:]
        t = _talalatok('PONT_HOZZARENDELES', [tabla] + cim, lambda s, v: True, lambda h: (h,))
        self.assertEqual(len(t), 1)

    def test_hivo_nelkul_nincs_talalat(self):
        self.assertEqual(_talalatok('PONT_HOZZARENDELES', self._sorok(), None, None), [])


if __name__ == '__main__':
    unittest.main()
