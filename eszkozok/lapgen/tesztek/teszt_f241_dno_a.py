"""DT-F241dno, A csoport: a lapgen 3., 5., 6. és 11. pontjának tesztjei.

Szakaszonként számolnak, egész lapot nem generálnak. Futtatás:
    python eszkozok/lapgen/tesztek/futtat.py f241_dno_a
"""
import sys
import unittest

import kozos
from teszt_f241_dnm import HAM, IST, b, modell, nfc, szakasz
from lapgen import bemenet, fo
from lapgen.bemenet import dontes as dontes_be
from lapgen.bemenet import olvasoi_indok as olvasoi_be
from lapgen.bemenet import szotari as szotari_be
from lapgen.bemenet import vizsgalt as vizsgalt_be
from lapgen.szamitas import szotari_sece
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import MotivumId

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

# a két egyversű sor szövege a DT-F241dnp óta külön, ezért két kulcs
SINGULAR_KULCSOK = {'Zsolt 18:3': 'ede923cc36e7', '2Móz 21:27': '8d08a65db285'}


class SeceCim(unittest.TestCase):
    def test_3_a_kivett_elemmel_a_cim_a_forras_elemszamat_mondja(self):
        for strong, m, n in (('H0056', 5, 3), ('H0779', 5, 2), ('H7451', 14, 12)):
            sorok = [s for s in szakasz(HAM, 'szocikkek')
                     if s.startswith('**%s' % strong) and 'görög megfelelői' in s]
            self.assertEqual(len(sorok), 1, strong)
            self.assertIn(nfc('a forrás %d eleméből %d; a többit a Septuaginta' % (m, n)), sorok[0])

    def test_3_kivett_elem_nelkul_a_mai_cim(self):
        sorok = [s for s in szakasz(HAM, 'szocikkek') if s.startswith('**H0127') and 'görög megfelelői' in s]
        self.assertEqual(len(sorok), 1)
        self.assertNotIn('a forrás', sorok[0])

    def test_3_osszevonas_vagy_ismetles_eseten_bukik(self):
        sece = szotari_be.b28_sece(b())
        self.assertEqual(sece.kivetel(next(t.szo.strong for t in self._tablak() if t.szo.strong.kod == 'H0056')),
                         (5, 2))
        hamis = szotari_be.Sece(b(), {'H0056': ('πενθέω',)}, (), {}, {'H0056': (5, 2)})
        f = self._forrasok()
        sz = szotari_sece.szamolo(f, ())
        sz.sece = hamis
        with self.assertRaises(KapuHiba):
            sz.tabla(next(t.szo.strong for t in self._tablak() if t.szo.strong.kod == 'H0056'))

    def _forrasok(self):
        from lapgen.szamitas import szocikkek as szocikkek_sz
        return szocikkek_sz.forrasok(b(), MotivumId(HAM))

    def _tablak(self):
        def jar(o):
            import dataclasses
            if isinstance(o, szotari_sece.Sece):
                yield from o.tablak
            elif dataclasses.is_dataclass(o):
                for mezo in dataclasses.fields(o):
                    yield from jar(getattr(o, mezo.name))
            elif isinstance(o, (tuple, list)):
                for x in o:
                    yield from jar(x)
        return tuple(jar(modell(HAM, 'szocikkek')))


class Mercek(unittest.TestCase):
    def test_5_a_kulon_szavak_merceje_az_1_2_lista(self):
        # a keresett szavak közül mind kiíródik, amelyik az 1.2 listájában nem áll: a `strong` oszlop szavai is
        m = modell(HAM, 'dontesi_ut')
        kiirt = {s.strong.kod for s in m.szavak}
        kulon = {s.strong.kod for s in m.kulon_szavak}
        self.assertTrue({'H0056', 'H0423', 'H7451'} <= kulon, kulon)
        self.assertFalse(kiirt & kulon)
        oszlop = {st.kod for s in bemenet.b03_elofordulasok(b(), MotivumId(HAM)) for st in s.strongok}
        self.assertEqual(oszlop - kiirt - kulon, set())

    def test_5_a_szotari_keresesnel_a_tenyleges_szavak_allnak(self):
        m = modell(HAM, 'dontesi_ut')
        szotar = {s.strong.kod for s in m.szotar_szavak}
        self.assertTrue({'H0056', 'H0423', 'H7451', 'H0127'} <= szotar)
        self.assertNotEqual(szotar, {s.strong.kod for s in m.szavak})
        self.assertFalse(m.szotar_igek)
        self.assertTrue(any(nfc('ahol a szótár a következő szavaknál egy verset idéz:') in s
                            for s in szakasz(HAM, 'dontesi_ut')))

    def test_5_az_istentisztelet_ket_iges_mondata_valtozatlan(self):
        m = modell(IST, 'dontesi_ut')
        self.assertEqual([s.strong.kod for s in m.szotar_szavak], ['H7121', 'G1941'])
        self.assertTrue(m.szotar_igek)
        self.assertEqual(m.kulon_szavak, ())


class Forditott(unittest.TestCase):
    def test_6_lista_nelkuli_heber_szonal_mas_mondat(self):
        sorok = '\n'.join(szakasz(HAM, 'szocikkek'))
        self.assertIn(nfc('ez a szóalak szerepel; saját görög megfelelőit a szólista nem adja meg.'), sorok)
        self.assertNotIn(nfc('a saját görög megfelelői között azonban nem áll'), sorok)


class EgyesSzam(unittest.TestCase):
    """11.: az egyversű összesítő sor a teljes indoklás hash-ére kulcsolt egyes számú olvasói alakot kapja."""

    def _sorok(self):
        tabla = dontes_be.jeloltnaplo_tabla(b())
        i_id, i_ig, i_in = tabla.oszlop('id'), tabla.oszlop('igehely'), tabla.oszlop('indoklas')
        return [(s[i_ig], s[i_in].partition(' | ')[0]) for s in tabla.sorok
                if s[i_id] == HAM and 'ezeket a verseket' in s[i_in]]

    def test_11_a_ket_egyversu_sor_kulcsa_kulon_es_a_tobbversueke_mas(self):
        egy = [s for s in self._sorok() if olvasoi_be.egyversu(s[1])]
        self.assertEqual(sorted(h for h, _ in egy), ['2Móz 21:27', 'Zsolt 18:3'])
        self.assertEqual({h: olvasoi_be.indok_hash(t) for h, t in egy}, SINGULAR_KULCSOK)
        self.assertFalse(set(SINGULAR_KULCSOK.values()) & {olvasoi_be.indok_hash(t) for _h, t in self._sorok()
                                                           if not olvasoi_be.egyversu(t)})

    def test_11_az_egyes_alak_csak_az_egyversu_sorra_lep_be(self):
        egyes = 'a szótár ezt a verset a szó szócikkében idézi.'
        olvasoi = olvasoi_be.OlvasoiIndoklasok(b(), MotivumId(HAM),
                                                {k: egyes for k in SINGULAR_KULCSOK.values()})
        sorok = self._sorok()
        for hely, teljes in sorok:
            lapra = vizsgalt_be._indoklas(b(), olvasoi, teljes, hely)[3][0]
            if olvasoi_be.egyversu(teljes):
                self.assertEqual(lapra, egyes, hely)
            else:
                self.assertIn('ezeket a verseket', lapra, hely)


if __name__ == '__main__':
    unittest.main()
