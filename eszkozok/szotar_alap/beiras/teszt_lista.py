"""A `lista.py` könyvnév-feloldásának tesztje: python eszkozok/szotar_alap/beiras/teszt_lista.py"""
import os
import re
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import lista  # noqa: E402
import szures  # noqa: E402

# a hivatkozás előtti szó: „Psalm 2:1”, „1 Kings 8:1”, „1Ki 2:3”, „Cant. 4:15”
ALAK = re.compile(r'(?<![A-Za-z])((?:[1-5] ?)?[A-Z][a-z]+)\.? (\d{1,3}:\d{1,3})')


def adat_alakjai():
    ut = os.path.join(ITT, '..', '..', '..', 'adat', 'bdb_szakaszok.tsv')
    return {m.group(1) for r in szures.t(ut) for m in ALAK.finditer(r['szoveg'])}


def konyvek(cella):
    letezik = {'%s 1:1' % k for k in lista.KONYV.values()}
    return [h.rsplit(' ', 1)[0] for _a, _b, h in lista.hivatkozasok(cella, {}, letezik)]


class Konyvnev(unittest.TestCase):
    def test_az_adat_minden_konyvalakja_feloldodik(self):
        lek = {lista._kulcs(k): v for k, v in lista.K.LEK.items()}
        alakok = [a for a in adat_alakjai() if lista._kulcs(a) in lek and lista._kulcs(a) not in lista.NEM_FELOLD]
        for nev in ('Micah', 'Psalm', '1 Kings', 'Numbers', 'Cant', '1 Chronicles', 'Ezekiel', 'Leviticus', 'Nehemiah'):
            self.assertIn(nev, alakok)
        for a in alakok:
            cel = lek[lista._kulcs(a)]
            self.assertEqual(konyvek('Gen 1:1; %s 1:1' % a)[-1:], [lista.TAHOT_NEV.get(cel, cel)], a)

    def test_a_tobbertelmu_es_az_apokrif_nem_orokli_az_elozo_konyvet(self):
        for a in ('Kings', 'Samuel', 'Chronicles', 'Ecclus', 'Sir', 'Qor'):
            self.assertEqual(konyvek('Gen 1:1; %s 1:1; 1:1' % a), ['1Móz'], a)

    def test_tapadt_szamozott_konyv_es_tahot_alak(self):
        self.assertEqual(konyvek('compare1 Sam 1:1'), ['1Sám'])
        self.assertEqual(konyvek('2Chronicles 1:1; Amos 1:1; Lam 1:1'), ['2Krón', 'Ámós', 'Sir'])


if __name__ == '__main__':
    unittest.main()
