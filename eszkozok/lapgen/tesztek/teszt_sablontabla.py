"""A sablontábla tartós kapuja (a 218c 1. gyökere; D12: minden soron, az `eredet`-től függetlenül).

Az `adat/lapgen_sablonok.tsv` minden sorára:
1. **Paraméterhelyek.** A sor betölthető `SablonSor`-ként: a mondat minden helyőrzője le van írva a `parameterek`
   oszlopban, és minden leírt paraméter szerepel a mondatban. A kód a sort a `parameterek` szerint hívja (a
   `sablon()` a hiányzó és a fölös paramétert futáskor elutasítja), így a mondat helyőrzői a kódhoz kötöttek.
2. **Belső szó.** A látható szövegben (helyőrző, link- és href-cél nélkül) nincs az olvasói kapu `BELSO` mintája.
3. **Önreferáló „lap”.** Nincs `ONREF` találat a Kolofonon kívül (a kapu saját kivétele, `tablajegyzet.ONREF_*`).
4. **Motívum-azonosító** link nélkül nem áll a mondatban.
5. **Készítői szó.** Nincs a lap készítésére utaló szó (generátor, sablon, kapu, brief, szkript, szónézet,
   B-azonosító); kivétel csak a `KESZITOI_KIVETEL` jóváhagyott sora.
"""
import os
import re
import sys
import unittest

import kozos  # noqa: F401  (a sys.path beállítása)
import olvasoi_kapu
import tablajegyzet
from lapgen.szoveg import SablonSor

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
TABLA = os.path.join(GYOKER, 'adat', 'lapgen_sablonok.tsv')
OSZLOPOK = ['kulcs', 'mondat', 'parameterek', 'szakasz', 'eredet', 'dontes']

HELYORZO_RX = re.compile(r'\{[^}]*\}')
LINKCEL_RX = re.compile(r'\]\([^)]*\)|\bhref="[^"]*"')
KESZITOI_RX = re.compile(r'generátor\w*|(?<![\w-])sablon\w*|\bkapu\w*|\bbrief\w*|\bszkript\w*|'
                         r'szónézet\w*|(?<![\w-])B\d\d\b', re.I)
# A szerkesztő a 2026-11-25-i jóváhagyásban (sablon_dontes_v2) ezeknek a soroknak az átírását elvetette.
KESZITOI_KIVETEL = {
    'e2.ubs_magyarazat': 'elvetve: az átírásban a szerkesztői jelölés kiesett',
    'kolofon.megjeloles.tw': 'elvetve: licencmegjelölés, jogi szöveg',
}
KOLOFON = 'kolofon'


def sorok():
    with open(TABLA, encoding='utf-8') as f:
        nyers = [s.rstrip('\r') for s in f.read().split('\n')]
    nyers = [s for s in nyers if s and not s.startswith('#')]
    assert nyers[0].split('\t') == OSZLOPOK, nyers[0]
    return [dict(zip(OSZLOPOK, s.split('\t'))) for s in nyers[1:]]


def lathato(mondat):
    """A mondat látható szövege: helyőrző és link-cél nélkül."""
    return HELYORZO_RX.sub(' ', LINKCEL_RX.sub('](', mondat))


def keszitoi(mondat):
    return [m.group(0) for m in KESZITOI_RX.finditer(lathato(mondat))]


def onref(sor):
    if sor['szakasz'].strip().lower() == KOLOFON:
        return []
    t = lathato(sor['mondat'])
    if tablajegyzet.ONREF_KIVETEL_RX.search(HELYORZO_RX.sub(' ', sor['mondat'])):
        return []
    return [m.group(0) for m in tablajegyzet.ONREF_RX.finditer(t)]


class Sablontabla(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sorok = sorok()

    def test_minden_sor_hat_mezos_es_kulcsa_egyedi(self):
        kulcsok = [s['kulcs'] for s in self.sorok]
        self.assertEqual(len(kulcsok), len(set(kulcsok)))
        self.assertGreater(len(kulcsok), 900)
        for s in self.sorok:
            self.assertNotIn(None, s.values(), s['kulcs'])

    def test_parameterhelyek(self):
        hibak = []
        for s in self.sorok:
            try:
                SablonSor(s['kulcs'], s['mondat'], s['parameterek'], s['szakasz'], s['eredet'])
            except Exception as exc:  # noqa: BLE001  (minden betöltési hiba lelet)
                hibak.append('%s' % exc)
        self.assertEqual(hibak, [])

    def test_belso_szo(self):
        hibak = []
        for s in self.sorok:
            t = lathato(s['mondat'])
            for rx, nev in olvasoi_kapu.BELSO:
                m = rx.search(t)
                if m:
                    hibak.append('%s: %s (%s)' % (s['kulcs'], nev, m.group(0)))
        self.assertEqual(hibak, [])

    def test_onref(self):
        hibak = ['%s: %s' % (s['kulcs'], t) for s in self.sorok for t in onref(s)]
        self.assertEqual(hibak, [])

    def test_forditasra_var_jelolo_egyezik(self):
        """A hiányzó fordítás jelölőjét magyarázó mondat (`e2.ubs_magyarazat`) betűre azt a jelölést idézi, amelyet a
        lap kiír (`s4.forditasra_var`, `s4.p3.cim.var`); a régi „fordításra vár” nem áll benne (F241 D42)."""
        mondat = {s['kulcs']: s['mondat'] for s in self.sorok}
        jelolok = set()
        for kulcs in ('s4.forditasra_var', 's4.p3.cim.var'):
            m = re.search(r'\*\(([^)]*)\)\*', mondat[kulcs])
            self.assertIsNotNone(m, kulcs)
            jelolok.add(m.group(1))
        self.assertEqual(len(jelolok), 1, jelolok)
        magyarazat = mondat['e2.ubs_magyarazat']
        self.assertIn('»%s«' % jelolok.pop(), magyarazat)
        self.assertNotIn('fordításra vár', magyarazat)

    def test_motivum_id(self):
        hibak = ['%s: %s' % (s['kulcs'], m.group(1)) for s in self.sorok
                 for m in olvasoi_kapu.MOTIVUM_ID.finditer(lathato(s['mondat']))]
        self.assertEqual(hibak, [])

    def test_keszitoi_szo(self):
        hibak = ['%s: %s' % (s['kulcs'], ', '.join(keszitoi(s['mondat']))) for s in self.sorok
                 if keszitoi(s['mondat']) and s['kulcs'] not in KESZITOI_KIVETEL]
        self.assertEqual(hibak, [])
        meglevo = {s['kulcs'] for s in self.sorok}
        self.assertEqual(sorted(set(KESZITOI_KIVETEL) - meglevo), [], 'megszűnt kivételsor')


class KapuOnmaga(unittest.TestCase):
    """A kapu mintái pozitív és negatív példán."""

    def test_keszitoi_minta(self):
        self.assertEqual(keszitoi('A generátor ezt a sablont tölti ki.'), ['generátor', 'sablont'])
        self.assertEqual(keszitoi('A B66 tábla.'), ['B66'])
        self.assertEqual(keszitoi('Lásd a [szó-lap](szonezet.html) mutatóját; {sablon} helyőrző.'), [])
        self.assertEqual(keszitoi('A lap minden szakasza az adattáblákból generált.'), [])

    def test_onref_minta(self):
        self.assertEqual(onref({'szakasz': 'Kolofon', 'mondat': 'A lap adatai'}), [])
        self.assertEqual(onref({'szakasz': '3', 'mondat': 'A lapon áll.'}), ['A lapon'])
        self.assertEqual(onref({'szakasz': '3', 'mondat': 'A [{cim} lap]({ut}) melléklete.'}), [])
        self.assertEqual(onref({'szakasz': '3', 'mondat': 'Ez a lexikonlap.'}), [])

    def test_lathato_link_cel_nelkul(self):
        self.assertEqual(lathato('[x](a/b.md#h)'), '[x](')
        self.assertEqual(lathato('<a href="X.md">y</a>'), '<a ](>y</a>')


if __name__ == '__main__':
    unittest.main(verbosity=1)
