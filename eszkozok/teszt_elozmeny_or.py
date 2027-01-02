#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_elozmeny_or.py -- az elozmeny.py kereső és az elozmeny_or.py hook egységtesztje. Futtatás: python eszkozok/teszt_elozmeny_or.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elozmeny  # noqa: E402
import elozmeny_or as ff  # noqa: E402

KEREM = 'Csak olvasó felmérés a repóban: mi van meg a zsiráfrétegből.\n'


class Alap(unittest.TestCase):
    """Saját kis repó és tudástár, hogy az eredmény ne függjön a valódi naplóktól."""

    def setUp(self):
        self.g = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.g, True)
        self.t = os.path.join(self.g, 'tar')
        self.ir('naplok/ZSIRAF_2026-12-07.md', '# A zsiráfrétegek állapota\n\nszöveg\n')
        self.ir('naplok/mas.md', '# Más\n\n' + 'x ' * 900 + '\nitt a törzsben zsiráfréteg áll\n')
        self.ir('DONTESEK.md', '| DT1 | Az elefántfül mérete (2026-10-01) | szöveg | a | b |\n')
        self.ir('tar/sajat/titok.md', '# Orrszarvú\n')
        self.ir('tar/beszelgetesek/nyers/a.md', '# Orrszarvú\n')
        self.ir('tar/orom.md', '# Az ürge öröme\n')
        for cel, nev, ertek in ((elozmeny, 'GYOKER', self.g), (elozmeny, 'TUDASTAR', self.t), (ff, 'GYOKER', self.g)):
            p = mock.patch.object(cel, nev, ertek)
            p.start()
            self.addCleanup(p.stop)

    def ir(self, ut, szoveg):
        ut = os.path.join(self.g, ut)
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8') as f:
            f.write(szoveg)
        return ut.replace('\\', '/')

    def hiv(self, prompt, eszkoz='Agent', leiras='Zsiráfréteg', **tobb):
        be = dict({'description': leiras, 'title': leiras, 'prompt': prompt}, **tobb)
        tilt, figy = ff.feldolgoz(json.dumps({'tool_name': eszkoz, 'tool_input': be}).encode('utf-8'))
        self.assertIsNone(figy)
        return tilt


class Kereso(Alap):
    def nevek(self, szavak, **k):
        return [f for f, _, _ in elozmeny.keres(szavak, **k)]

    def test_ragozott_es_ekezet_nelkuli(self):
        for q in ('zsiráfréteg', 'ZSIRAFRETEGET', 'zsiráfrétegnek', 'zsiráfréteg felmérése'):
            self.assertEqual(self.nevek(q), ['naplok/ZSIRAF_2026-12-07.md'], q)   # a törzsben álló említés nem találat

    def test_sor_alakja(self):
        self.assertEqual(elozmeny.keres('zsiráfréteg'), [('naplok/ZSIRAF_2026-12-07.md', 'A zsiráfrétegek állapota', '2026-12-07')])

    def test_dontes_es_tudastar(self):
        self.assertEqual(self.nevek('elefántfül'), ['DONTESEK.md DT1'])
        self.assertEqual(self.nevek('ürge öröm'), [self.t.replace('\\', '/') + '/orom.md'])

    def test_kihagyott_mappa_es_hianyzo_tudastar(self):
        self.assertEqual(self.nevek('orrszarvú'), [])
        self.assertEqual(len(self.nevek('zsiráfréteg', tudastar=os.path.join(self.g, 'nincs_ilyen'))), 1)

    def test_vesszos_megnevezesek_kulon(self):
        self.assertEqual(self.nevek('víziló'), [])
        self.assertEqual(len(self.nevek('víziló, zsiráfréteg')), 1)
        self.assertEqual(self.nevek('víziló zsiráfréteg'), [])

    def test_legfeljebb_tiz(self):
        for i in range(15):
            self.ir('naplok/v%d.md' % i, '# Víziló %d\n' % i)
        self.assertEqual(len(self.nevek('víziló')), 10)


class Jegyzek(Alap):
    """A tudástár jegyzéktáblái: „Ezt már felmértük” és a KEZDD_ITT témái."""

    def setUp(self):
        super().setUp()
        self.szavak = self.ir('tar/olvaso/SZAVAK.md', '# A szerkesztő szavai\n\n## 9. Ezt már felmértük: új felmérés nem indul rá\n\n'
                              '- „a zebracsíkot már felmértük”\n\n| Mit | Hol van kész |\n|---|---|\n'
                              '| Milyen adatblokkjaink vannak, és melyik hasznos | `keszlet.tsv` (93 kártya) |\n'
                              '| Mit ad az adat egy-egy versnek | `vers_kinalat.md` (mind) |\n'
                              '| Mit kérdez az olvasó a zsiráftól | még sehol: `nincs_ilyen.md` |\n\n'
                              '## Más\n\n| Mit | Hol van kész |\n|---|---|\n| A teve púpja | `vers_kinalat.md` |\n')
        self.kinalat = self.ir('tar/olvaso/vers_kinalat.md', '# Versenként\n')
        self.keszlet = self.ir('tar/olvaso/keszlet.tsv', 'a\tb\n')
        self.ir('tar/olvaso/harom.md', '## Ezt már felmértük\n\n| Téma | Hol | Korlát |\n|---|---|---|\n| A hiéna nevetése | `vers_kinalat.md` | x |\n')
        self.terkep = self.ir('tar/tud/terkep.md', '# Térkép\n')
        self.kezdd = self.ir('tar/KEZDD_ITT.md', '# Kezdd itt\n\n## Témák\n| Téma | Így is keresed | Mire ad választ | Előbb ezt olvasd |\n|---|---|---|---|\n'
                             '| Olvasó és adatvagyon | olvasóterv, mockup, munkaterület | mit próbáltunk már ki | [térkép](tud/terkep.md) |\n'
                             '| Lámák ügye | láma | mi a lámák dolga | nincs még irat |\n\n'
                             '## Tervek\n| Téma | Fájl |\n|---|---|\n| zsinat | x |\n')

    def nevek(self, szavak, **k):
        return [f for f, _, _ in elozmeny.keres(szavak, **k)]

    def test_mai_eset(self):
        u = self.hiv(KEREM + 'Előzmény: keresve: adatkínálat, hasznos blokk; kész: nincs; hiányzik: a teljes felmérés.', leiras='Adatkínálat felmérése')
        self.assertIsNotNone(u)
        self.assertIn(self.kinalat + ' | felmértük: Mit ad az adat egy-egy versnek', u)
        self.assertEqual(self.nevek('adatkínálat')[0], self.kinalat)
        self.assertIsNone(self.hiv(KEREM + 'Előzmény: keresve: adatkínálat; kész: %s; hiányzik: x.' % self.kinalat, leiras='Adatkínálat felmérése'))

    def test_tablasorok(self):
        self.assertEqual(self.nevek('adatblokk')[0], self.keszlet)
        self.assertEqual(self.nevek('zsiráftól')[0], self.szavak)      # nincs önálló fájl: a jegyzék útja
        self.assertNotIn(self.kinalat, self.nevek('zebracsík'))        # a tábla fölötti idézet nem tétel
        self.assertNotIn(self.kinalat, self.nevek('teve púpja'))       # másik szakasz táblája
        self.assertNotIn(self.kinalat, self.nevek('hiéna nevetése'))   # háromoszlopos tábla

    def test_kezdd_itt(self):
        self.assertEqual(self.nevek('mockup')[0], self.terkep)         # „Így is keresed”, fejlécnév szerint
        self.assertEqual(self.nevek('adatvagyon')[0], self.terkep)
        self.assertEqual(self.nevek('láma')[0], self.kezdd)            # nincs hivatkozott fájl
        self.assertNotIn(self.terkep, self.nevek('olvasóterv mockup'))   # két külön kifejezés nem együttállás
        self.assertNotIn(self.terkep, self.nevek('zsinat'))

    def test_hianyzo_tudastar(self):
        self.assertEqual(elozmeny.keres('adatkínálat', tudastar=os.path.join(self.g, 'nincs_ilyen')), [])


class Kapu(Alap):
    def test_hianyzo_sor_bukik(self):
        u = self.hiv(KEREM)
        self.assertIn('hiányzik az `Előzmény:` sor', u)
        self.assertIn('python eszkozok/elozmeny.py keres', u)

    def test_jo_sor_atmegy(self):
        self.assertIsNone(self.hiv(KEREM + 'Előzmény: keresve: zsiráfréteg; kész: `naplok/ZSIRAF_2026-12-07.md`; hiányzik: a 2027-es adat.'))
        self.assertIsNone(self.hiv(KEREM + '**Előzmény:** keresve: ürge; kész: DONTESEK.md DT1; hiányzik: x'))
        self.assertIsNone(self.hiv(KEREM + 'Előzmény: keresve: víziló, nílusi ló; kész: „nincs”; hiányzik: minden.'))

    def test_hamis_nincs_bukik(self):
        u = self.hiv(KEREM + 'Előzmény: keresve: zsiráfréteg, hosszú nyak; kész: nincs; hiányzik: minden.')
        self.assertIn('naplok/ZSIRAF_2026-12-07.md | A zsiráfrétegek állapota | 2026-12-07', u)

    def test_nincs_egy_megnevezessel_bukik(self):
        self.assertIn('legalább két', self.hiv(KEREM + 'Előzmény: keresve: víziló; kész: nincs; hiányzik: minden.'))

    def test_nem_letezo_fajl_bukik(self):
        self.assertIn('nem létezik', self.hiv(KEREM + 'Előzmény: keresve: zsiráfréteg; kész: naplok/nincs.md; hiányzik: x.'))

    def test_kitoltetlen_es_temaszo_nelkuli_bukik(self):
        self.assertIn('kitöltetlen', self.hiv(KEREM + ff.MINTA))
        self.assertIn('témaszó', self.hiv(KEREM + 'Előzmény: keresve: felmérés, leltár; kész: nincs; hiányzik: x.'))

    def test_nem_felmeres_atmegy(self):
        for leiras, prompt in (('A három lap olvasása', 'Olvasd el a naplok/mas.md fájlt, és foglald össze.'),
                               ('Független ellenőrzés', 'Ellenőrizd a felmérés számait, mérd újra.'),
                               ('A leltár javítóköre', KEREM),
                               ('Kapu futtatása', 'Futtasd a meglévő számlálót, és mérd meg az eltérést.'),
                               ('Terv', 'Új felmérés nem kell, a mostaniból dolgozz. A szerkesztő: „készíts leltárt”.')):
            self.assertIsNone(self.hiv(prompt, leiras=leiras), leiras)
        self.assertIsNone(self.hiv(KEREM, subagent_type='fuggetlen-ellenor'))
        self.assertIsNone(self.hiv(KEREM, eszkoz='Bash'))

    def test_gazda_inditas_es_brief(self):
        brief = self.ir('tar/gazda/BRIEF.md', '# Víziló\n1. **Leltár** (`X.tsv`): minden víziló.\n')
        p = 'alap: a szerkesztő: „x”\nBrief: `%s` — olvasd el végig.' % brief
        u = self.hiv(p, eszkoz=ff.INDITAS, leiras='Gazda (víziló)')
        self.assertIn('hiányzik az `Előzmény:` sor', u)
        # a sor a briefben is állhat, és a feladat saját briefje nem számít előzménynek
        self.ir('tar/gazda/BRIEF.md', '# Víziló\nElőzmény: keresve: víziló, nílusi ló; kész: nincs; hiányzik: minden\n1. **Leltár** (`X.tsv`)\n')
        self.assertIsNone(self.hiv(p, eszkoz=ff.INDITAS, leiras='Gazda (víziló)'))
        self.assertIsNone(self.hiv(KEREM, eszkoz=ff.INDITAS, leiras='Kapitány (olvasó) · indult'))
        self.assertIsNone(self.hiv(KEREM, eszkoz=ff.INDITAS, proposal_id='task_1'))

    def test_posix_brief_ut(self):
        self.assertEqual(ff.MD_UT.search('Brief: `/tmp/x/BRIEF.md`').group(0), '/tmp/x/BRIEF.md')
        self.assertEqual(ff.MD_UT.search('Brief: `C:/x/BRIEF.md`').group(0), 'C:/x/BRIEF.md')

    def test_hiba_atenged_figyelmeztetessel(self):
        nyers = json.dumps({'tool_name': 'Agent', 'tool_input': {'description': 'x', 'prompt': KEREM}}).encode('utf-8')
        with mock.patch.object(ff, 'sor_hiba', side_effect=RuntimeError('próba')):
            tilt, figy = ff.feldolgoz(nyers)
        self.assertIsNone(tilt)
        self.assertIn('átengedte', figy)
        self.assertIsNone(ff.feldolgoz(b'nem json')[0])


class Folyamat(unittest.TestCase):
    """A hook külön folyamatként, a `.claude/settings.json` bekötésével."""
    GY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def fut(self, be):
        p = subprocess.run([sys.executable, os.path.join(self.GY, 'eszkozok', 'elozmeny_or.py')], input=be, capture_output=True, timeout=60)
        self.assertEqual(p.returncode, 0)
        return p.stdout.decode('utf-8')

    def test_kimenet(self):
        ki = json.loads(self.fut(json.dumps({'tool_name': 'Agent', 'tool_input': {'description': 'x', 'prompt': KEREM}}).encode('utf-8')))
        self.assertEqual(ki['hookSpecificOutput']['permissionDecision'], 'deny')
        self.assertNotIn('permissionDecision', self.fut(b'nem json'))

    def test_bekotes(self):
        with open(os.path.join(self.GY, '.claude', 'settings.json'), encoding='utf-8') as f:
            pre = json.load(f)['hooks']['PreToolUse']
        minta = {m for x in pre for m in x['matcher'].split('|') if any('elozmeny_or.py' in h['command'] for h in x['hooks'])}
        self.assertEqual(minta, {'Agent', 'Task', ff.INDITAS})


if __name__ == '__main__':
    unittest.main()
