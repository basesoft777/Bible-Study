"""F291 (C csomag): a csomag generátoros javításainak célzott tesztjei.

- T:853 (F286 S1): a 4.7 „minden helyén” (`Fok.MIND`) csak akkor, ha minden hely egy jelentésű; a hozzárendelés
  nélküli hely kizárja (`szocikkek._versenkenti`).
- I:922 (HF116): a megfelelők táblájában a motívum saját szava a lap többi részén álló kiejtéssel áll
  (`szotari_sece._Szamolo.tabla`).
- I:555 (HF56): a görög (Thayer-) kártya kiejtés-pótlása a héber szót a héber kiejtővel írja át
  (`bemenet/szavak.Kiejtes.szoveg_kartya_kiejtes_gorog`).
"""
import collections
import sys
import unittest
from types import SimpleNamespace

import kozos  # noqa: F401  (a lapgen útvonala)
from lapgen.bemenet import szavak as SZB
from lapgen.szamitas import szocikkek as SZC
from lapgen.szamitas import szotari_sece as SS
from lapgen.szoveg import Strong

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

TEHOM = Strong('H8415')
_Hely = collections.namedtuple('_Hely', 'konyv n')


def _f(cellak):
    """F241 D19: a `_versenkenti` a hely számát a `szo_soron`-nal dönti el; a fake versszöveg nélkül a `strongok` szerint."""
    return SimpleNamespace(ubs_cellak=lambda: cellak,
                           konyvek=SimpleNamespace(ujszovetsegi=lambda konyv: False),
                           szo=lambda strong: strong,
                           szo_soron=lambda sor, strong: strong in sor.strongok)


def _cella(n, glosszak):
    sor = SimpleNamespace(strongok=(TEHOM,), igehely=_Hely('1Móz', n))
    g = tuple(SimpleNamespace(glossza=x, nem_egyertelmu=False) for x in glosszak)
    return sor, SimpleNamespace(tokenek=(SimpleNamespace(strong=TEHOM, glosszak=g),))


class Versenkenti(unittest.TestCase):
    def test_minden_hely_egy_jelentesu_mind(self):
        v = SZC._versenkenti(_f([_cella(i, ['mélység']) for i in range(8)]), SZC.Nyelv.HEBER, (TEHOM,))
        self.assertIs(v.fok, SZC.Fok.MIND)

    def test_nem_rendelt_hely_kizarja_a_mind_et(self):
        cellak = [_cella(i, ['mélység']) for i in range(33)] + [_cella(100 + i, [None]) for i in range(2)]
        v = SZC._versenkenti(_f(cellak), SZC.Nyelv.HEBER, (TEHOM,))
        self.assertEqual((v.szavak[0].helyek, v.szavak[0].egy), (35, 33))
        self.assertIs(v.fok, SZC.Fok.SZINTE)


class SeceKiejtes(unittest.TestCase):
    def test_a_motivum_szava_a_sajat_kiejtesevel(self):
        g = Strong('G1941')
        motszo = SimpleNamespace(alak='ἐπικαλέω', kiejtes='epikaleó')

        def tablaban(_x):
            raise AssertionError('a motívum szavánál a szólista alakja nem kerülhet a táblába')
        fake = SimpleNamespace(
            sece=SimpleNamespace(megfelelok=lambda strong: ('ἐπικαλέομαι',), kivetel=lambda strong: None),
            parosul=lambda alak, masik: (g,), sajat=frozenset((g,)),
            f=SimpleNamespace(szo=lambda st: motszo if st == g else SimpleNamespace(alak='קָרָא', kiejtes='kárá'),
                              tablaban=tablaban, versek=(), jelentes=lambda st: 'j',
                              kiejtes=SimpleNamespace(alak_kiejtes=lambda st, alak, versek: 'epikaleomai')))
        tabla = SS._Szamolo.tabla(fake, Strong('H7121'))
        (sor,) = tabla.sorok
        self.assertEqual((sor.szo, sor.kiejtes, sor.motivum_szava), ('ἐπικαλέω', 'epikaleó', True))


class GorogKartyaKiejto(unittest.TestCase):
    def test_heber_szo_a_heber_kiejtohoz(self):
        fake = SimpleNamespace(szoveg_heber_kiejtes=lambda s: ('heber', s), szoveg_gorog_kiejtes=lambda s: ('gorog', s))
        self.assertEqual(SZB.Kiejtes.szoveg_kartya_kiejtes_gorog(fake, 'שֵׁם נִקְרָא'), ('heber', 'שֵׁם נִקְרָא'))
        self.assertEqual(SZB.Kiejtes.szoveg_kartya_kiejtes_gorog(fake, 'ὄνομα'), ('gorog', 'ὄνομα'))


if __name__ == '__main__':
    unittest.main()
