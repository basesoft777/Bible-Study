#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_szabalyok.py -- CI.1: minden E2-E16 szabalyhoz legalabb egy pozitiv es
egy negativ tesztfixture, a F02_CI_ELLENORZES_BRIEF.md-ben hivatkozott
incidensek rekonstrualt mintaival.

A tesztek egy ideiglenes konyvtarba irjak a fixture-fajlokat (nem az eles
repoba -- a lexikon/, tematikus_lezart/ stb. valodi tartalmat a teszt nem
piszkitja), es a `kozos`/`szabalyok` modulok ROOT/ADAT valtozojat erre az
ideiglenes gyokerre allitjak at a teszt idejere -- l. `_IdeiglenesGyoker`.

Futtatas a repo gyokerebol:
    python -m unittest eszkozok.ellenorzes.tesztek.test_szabalyok -v
vagy
    python eszkozok/ellenorzes/tesztek/test_szabalyok.py
"""

import contextlib
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_ITT = os.path.dirname(os.path.abspath(__file__))
_ELLENORZES = os.path.dirname(_ITT)
sys.path.insert(0, _ELLENORZES)

import kozos as K
import szabalyok as SZ
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import ideiglenes_hely as IH  # noqa: E402


class _IdeiglenesGyoker(object):
    """Context manager: `kozos.ROOT`/`ADAT` es `szabalyok.ROOT`/`ADAT` egy
    ideiglenes konyvtarra mutat a `with` blokk idejere, utana visszaall."""

    def __init__(self):
        self.tmp = None
        self._eredeti = {}

    def __enter__(self):
        self.tmp = tempfile.mkdtemp(prefix='ci_teszt_')
        adat = os.path.join(self.tmp, 'adat')
        os.makedirs(adat)
        self._eredeti = {
            (K, 'ROOT'): K.ROOT, (K, 'ADAT'): K.ADAT,
            (SZ, 'ROOT'): SZ.ROOT, (SZ, 'ADAT'): SZ.ADAT,
        }
        K.ROOT = self.tmp
        K.ADAT = adat
        SZ.ROOT = self.tmp
        SZ.ADAT = adat
        return self.tmp

    def __exit__(self, *exc):
        for (mod, nev), ertek in self._eredeti.items():
            setattr(mod, nev, ertek)
        IH.torol_fa(self.tmp)
        return False


def _ir(gyoker, relut, tartalom):
    teljes = os.path.join(gyoker, relut)
    konyvtar = os.path.dirname(teljes)
    if konyvtar and not os.path.isdir(konyvtar):
        os.makedirs(konyvtar)
    # LF-fel ir (newline=''): Windowson sem lesz CRLF, mint az adat/ tablaiban (E19, KeyError 'illesztes')
    with open(teljes, 'w', encoding='utf-8', newline='') as f:
        f.write(tartalom)
    return relut.replace(os.sep, '/')


SABLON_7_OSZLOPOS = (
    "# 4. PaRDeS tematikus sablon\n\n"
    "## 1. Előfordulások összegyűjtése\n\n"
    "| Igehely | Kapcsolódás | PaRDeS-szint, ahol felmerült | Strong-szám(ok) "
    "| BDB-entry-id | Sense-szám | Jelentés-szöveg (BDB eredeti + magyar) |\n"
    "|---|---|---|---|---|---|---|\n"
    "| *(igehely)* | *(...)* | *(...)* | *(...)* | *(...)* | *(...)* | *(...)* |\n\n"
    "## 2. Eredeti nyelvi összevetés\n"
)


class E2Teszt(unittest.TestCase):
    """2026.09.10-es incidens: lefuttatatlan lekerdezes 'ellenőrizve'
    jelolessel, proveniencia-sor nelkul."""

    def test_pozitiv_jeloles_proveniencia_nelkul(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'motivumlog/teszt.md', (
                "## Szakasz\n\n"
                "1Krón 16:8 → Zsolt 105:15 — 🔍 STEPBible-ellenőrizve, releváns.\n"
            ))
            talalatok = SZ.e2_ellenorizve_proveniencia([rel])
            self.assertEqual(len(talalatok), 1)
            self.assertEqual(talalatok[0].sor, 3)

    def test_negativ_proveniencia_sorral(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'motivumlog/teszt.md', (
                "## Szakasz\n\n"
                "scope=range:1Móz 1:1 | forras=TAHOT_kivonat.tsv | ts=2026-09-10T10:00Z\n"
                "1Krón 16:8 → Zsolt 105:15 — 🔍 STEPBible-ellenőrizve, releváns.\n"
            ))
            talalatok = SZ.e2_ellenorizve_proveniencia([rel])
            self.assertEqual(talalatok, [])

    def test_negativ_sima_ellenorizve_szo_d10(self):
        """D10: a sima 'ellenőrizve' szo (jelzoku nelkul) nem szamit."""
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'motivumlog/teszt.md', (
                "## Szakasz\n\nEz a mondat ellenőrizve lett, de nincs kulon jelzes.\n"
            ))
            talalatok = SZ.e2_ellenorizve_proveniencia([rel])
            self.assertEqual(talalatok, [])


class E3Teszt(unittest.TestCase):
    def test_pozitiv_ures_proveniencia(self):
        with _IdeiglenesGyoker() as gy:
            os.makedirs(os.path.join(gy, 'adat'), exist_ok=True)
            _ir(gy, 'adat/elofordulasok.tsv', (
                "# fejlec\n"
                "id\tigehely\tproveniencia\n"
                "TEREMT-001\t1Móz 1:2\t\n"
            ))
            talalatok = SZ.e3_proveniencia_mezo_ures_vagy_ellenorizve(['__TELJES__'])
            self.assertEqual(len(talalatok), 1)
            self.assertEqual(talalatok[0].sor, 3)

    def test_negativ_kitoltott_proveniencia(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/elofordulasok.tsv', (
                "# fejlec\n"
                "id\tigehely\tproveniencia\n"
                "TEREMT-001\t1Móz 1:2\tscope=x | forras=y | ts=2026-09-10T10:00Z\n"
            ))
            talalatok = SZ.e3_proveniencia_mezo_ures_vagy_ellenorizve(['__TELJES__'])
            self.assertEqual(talalatok, [])


class E4Teszt(unittest.TestCase):
    def test_pozitiv_nincs_naplo(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/auditok.tsv', "id\tlepes\tproveniencia\tdatum\nTEREMT-003\tB3\tscope=x\t2026.09.20\n")
            _ir(gy, 'adat/jeloltek.tsv', "id\tigehely\tdontes\n")
            talalatok = SZ.e4_teljes_scan_naplo_es_dontes(['__TELJES__'])
            self.assertEqual(len(talalatok), 1)
            self.assertIn('TEREMT-003', talalatok[0].reszlet)

    def test_negativ_naplo_es_dontes_megvan(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/auditok.tsv', "id\tlepes\tproveniencia\tdatum\nTEREMT-003\tB3\tscope=x\t2026.09.20\n")
            _ir(gy, 'adat/jeloltek.tsv', "id\tigehely\tdontes\nTEREMT-003\t1Móz 1:2\tbekerult\n")
            _ir(gy, 'genezis/naplok/x_kereszthivatkozas_naplo.md', "TEREMT-003 lezarva.\n")
            talalatok = SZ.e4_teljes_scan_naplo_es_dontes(['__TELJES__'])
            self.assertEqual(talalatok, [])


class E6Teszt(unittest.TestCase):
    def test_pozitiv_hianyzo_forras_szakasz(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'sablonok/4_PaRDeS_tematikus_sablon.md', SABLON_7_OSZLOPOS)
            rel = _ir(gy, 'tematikus_lezart/Proba_tematikus.md', "# Proba\n\n## 1. Előfordulások összegyűjtése\n")
            talalatok = SZ.e6_tematikus_forras_es_tabla([rel])
            self.assertTrue(any('Forrás-összegyűjtés' in t.reszlet for t in talalatok))

    def test_negativ_megvan_a_szakasz_es_a_tabla_egyezik(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'sablonok/4_PaRDeS_tematikus_sablon.md', SABLON_7_OSZLOPOS)
            rel = _ir(gy, 'tematikus_lezart/Proba_tematikus.md', (
                "# Proba\n\n## 0. Forrás-összegyűjtés a meglévő anyagból\n\nszoveg\n\n"
                + SABLON_7_OSZLOPOS.split('## 1.', 1)[1].join(['## 1.', ''])
            ))
            talalatok = SZ.e6_tematikus_forras_es_tabla([rel])
            self.assertEqual(talalatok, [])


class E7Teszt(unittest.TestCase):
    def test_pozitiv_bekerult_csak_prozaban(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/jeloltek.tsv', "id\tigehely\tdontes\nTEREMT-001\t1Móz 3:16\tbekerult\n")
            rel = _ir(gy, 'tematikus_lezart/Proba_tematikus.md', (
                "## 1. Előfordulások\n\n"
                "| Igehely | X |\n|---|---|\n| 1Móz 3:17 | y |\n\n"
                "A szövegben említve: 1Móz 3:16 is idetartozik.\n"
            ))
            talalatok = SZ.e7_bekerult_de_nincs_tablaban([rel])
            self.assertEqual(len(talalatok), 1)

    def test_negativ_bekerult_a_tablaban_is(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/jeloltek.tsv', "id\tigehely\tdontes\nTEREMT-001\t1Móz 3:16\tbekerult\n")
            rel = _ir(gy, 'tematikus_lezart/Proba_tematikus.md', (
                "## 1. Előfordulások\n\n| Igehely | X |\n|---|---|\n| 1Móz 3:16 | y |\n"
            ))
            talalatok = SZ.e7_bekerult_de_nincs_tablaban([rel])
            self.assertEqual(talalatok, [])


class E8Teszt(unittest.TestCase):
    def test_pozitiv_tiltott_format(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'genezis/proba.md', "Lásd 1 Móz 3:16 és ApCsel. 2:1.\n")
            talalatok = SZ.e8_igehely_format([rel])
            self.assertGreaterEqual(len(talalatok), 2)

    def test_negativ_helyes_format(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'genezis/proba.md', "Lásd 1Móz 3:16 és ApCsel 2:1.\n")
            talalatok = SZ.e8_igehely_format([rel])
            self.assertEqual(talalatok, [])

    def test_negativ_backtickes_szabalyleiro_sor_d16(self):
        """D16: a F02_CI_ELLENORZES_BRIEF.md-fele szabalyleiro sor, ahol a
        tiltott minta csak peldakent, backtickben szerepel, nem talalat."""
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'F02_CI_ELLENORZES_BRIEF.md', (
                "| E8 | Igehely-formátum: `1 Móz`, `1. Móz`, `ApCsel. ` stb. "
                "tiltott; helyes: `1Móz 2:7` | study-rules | HIBA |\n"
            ))
            talalatok = SZ.e8_igehely_format([rel])
            self.assertEqual(talalatok, [])

    def test_negativ_kodblokkban_d16(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'genezis/proba.md', "```\n1 Móz 3:16\n```\n")
            talalatok = SZ.e8_igehely_format([rel])
            self.assertEqual(talalatok, [])


class E9Teszt(unittest.TestCase):
    def test_pozitiv_angol_sense(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'tematikus_lezart/proba.md', "A sense-szám mező kitöltendő.\n")
            talalatok = SZ.e9_angol_sense([rel])
            self.assertEqual(len(talalatok), 1)

    def test_negativ_blockquote_kizarva_d11(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'tematikus_lezart/proba.md', '> "be left over" in this sense\n')
            talalatok = SZ.e9_angol_sense([rel])
            self.assertEqual(talalatok, [])

    # F11 M3 (DT-F11f (2)): az archivum/ kivétel csak az archívumra szól.
    ARCHIV_SOR = '<!-- ARCHÍV: x.md @ 0 · F11 M3 · 2026-10-18 · nem forrás -->\nBDB sense 3, nem sense 2.c.\n'

    def test_negativ_archivum_kizarva(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'archivum/PROBA-001/Proba_tematikus.md', self.ARCHIV_SOR)
            talalatok = SZ.e9_angol_sense([rel])
            self.assertEqual(talalatok, [])

    def test_pozitiv_ugyanaz_tematikus_alatt_hiba(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'tematikus_lezart/Proba_tematikus.md', self.ARCHIV_SOR)
            talalatok = SZ.e9_angol_sense([rel])
            self.assertEqual(len(talalatok), 1)
            self.assertEqual(talalatok[0].szint, 'HIBA')


class E10Teszt(unittest.TestCase):
    """D17: E10 hatokore adat/ es lexikon/ -- a gyoker brief-/tervfajlok
    (ahol a szabaly sajat magat dokumentalja peldakent) kizarva."""

    def test_pozitiv_spirit_lelek_lexikonban(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'lexikon/PROBA-001_TORZSCIKK.md', 'A spirit szót itt lélek-nek fordítottuk.\n')
            talalatok = SZ.e10_spirit_lelek([rel])
            self.assertEqual(len(talalatok), 1)

    def test_pozitiv_spirit_lelek_adatban(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'adat/terminologia.tsv', "angol\tmagyar\nspirit\tlélek\n")
            talalatok = SZ.e10_spirit_lelek([rel])
            self.assertEqual(len(talalatok), 1)

    def test_negativ_szellem_forditas(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'lexikon/PROBA-001_TORZSCIKK.md', 'A spirit szót itt szellem-nek fordítottuk.\n')
            talalatok = SZ.e10_spirit_lelek([rel])
            self.assertEqual(talalatok, [])

    def test_negativ_hatokoron_kivul_d17(self):
        """A gyoker F05_SZOTAR_BRIEF.md-fele sor, ahol a szabaly sajat magat
        dokumentalja, nincs a D17 hatokorben."""
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'F05_SZOTAR_BRIEF.md', (
                "induló sorok: spirit = szellem, spiritual = szellemi, soul = lélek.\n"
            ))
            talalatok = SZ.e10_spirit_lelek([rel])
            self.assertEqual(talalatok, [])

    def test_pozitiv_idezojeles_glossza_d17a(self):
        """D17a: az idezojel-kizarast a D17a visszavonta -- a lexikon a
        magyar glosszat idezojelben adja, ezt nem szabad elrejteni."""
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'lexikon/PROBA-001_TORZSCIKK.md', 'pneuma: „lélek” (spirit)\n')
            talalatok = SZ.e10_spirit_lelek([rel])
            self.assertEqual(len(talalatok), 1)

    def test_pozitiv_blockquote_d17a(self):
        """D17a: a blockquote-kizarast a D17a visszavonta -- a Thayer-forditas
        (#7) blockquote-ban renderel, ezt nem szabad elrejteni."""
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'lexikon/PROBA-001_TORZSCIKK.md', '> pneuma: spirit, azaz lélek\n')
            talalatok = SZ.e10_spirit_lelek([rel])
            self.assertEqual(len(talalatok), 1)

    def test_negativ_inline_kod_kizarva_d17a(self):
        """D17a: kizarolag az inline kod marad kizarva."""
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'lexikon/PROBA-001_TORZSCIKK.md', 'Lásd: `spirit -> lélek` (kódpélda).\n')
            talalatok = SZ.e10_spirit_lelek([rel])
            self.assertEqual(talalatok, [])

    def test_negativ_nyilt_mag_angol_forditas_f170(self):
        """F170: a nyílt mag magyar -> angol gépi fordításának tárában az E10 csak az angol mezőt nézi, a magyar
        idézetek nélkül: a Károli-idézet szó szerinti angol párja („lelki test” ["spiritual body"]) nem találat, a
        magyar forrásmező sem; az angol szövegben idézeten kívül maradt „lélek” a spirit mellett igen."""
        elo = 't\to\tk\th\ta „lelki test” lélek spirit\t'
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'adat/nyilt_angol.tsv', elo + 'the „lelki test” ["spiritual body"]\tm\td\n')
            self.assertEqual(SZ.e10_spirit_lelek([rel]), [])
            rossz = _ir(gy, 'adat/nyilt_angol.tsv', elo + 'the spirit as lélek\tm\td\n')
            self.assertEqual(len(SZ.e10_spirit_lelek([rossz])), 1)
            masik = _ir(gy, 'adat/terminologia.tsv', 'a „lelki test”\tthe „lelki test” ["spiritual body"]\n')
            self.assertEqual(len(SZ.e10_spirit_lelek([masik])), 1)


class E11Teszt(unittest.TestCase):
    def test_pozitiv_cremer_lexikonban(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'lexikon/PROBA-001_TORZSCIKK.md', "Forrás: Cremer (1895).\n")
            talalatok = SZ.e11_cremer_nidntte_nidotte([rel])
            self.assertEqual(len(talalatok), 1)

    def test_negativ_hatokoron_kivul_d12(self):
        """D12: a hatokoron kivuli (pl. brief-) fajlban a Cremer emlites nem szamit."""
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'CREMER_OCR_BRIEF.md', "A Cremer szotar OCR-javitasa.\n")
            talalatok = SZ.e11_cremer_nidntte_nidotte([rel])
            self.assertEqual(talalatok, [])

    def test_negativ_blockquote_lexikonban_d12(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'lexikon/PROBA-001_TORZSCIKK.md', "> idézet: Cremer szerint...\n")
            talalatok = SZ.e11_cremer_nidntte_nidotte([rel])
            self.assertEqual(talalatok, [])


class E12Teszt(unittest.TestCase):
    def test_pozitiv_proveniencia_prozaban(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'motivumlog/proba.md', "2026.09.10-én az audit során felismerve, l. 3. pont.\n")
            talalatok = SZ.e12_proveniencia_prozaban([rel])
            self.assertEqual(len(talalatok), 1)

    def test_negativ_naplo_blokkban(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'motivumlog/proba.md', "【NAPLO: 2026.09.10-én lefutott lekérdezés.】\n")
            talalatok = SZ.e12_proveniencia_prozaban([rel])
            self.assertEqual(talalatok, [])

    def test_negativ_hatokoron_kivul_d13(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'F8_BRIEF.md', "2026.09.10-én az audit során felismerve.\n")
            talalatok = SZ.e12_proveniencia_prozaban([rel])
            self.assertEqual(talalatok, [])


class E13Teszt(unittest.TestCase):
    def test_pozitiv_kiejtes_hianya(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'genezis/proba.md', "A תֹהוּ szó jelentése pusztaság.\n")
            talalatok = SZ.e13_kiejtes_hianya([rel])
            self.assertEqual(len(talalatok), 1)

    def test_negativ_kotojeles_atirassal(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'genezis/proba.md', "A תֹהוּ – tohu szó jelentése pusztaság.\n")
            talalatok = SZ.e13_kiejtes_hianya([rel])
            self.assertEqual(talalatok, [])

    def test_negativ_veszos_atirassal_zarojelben_d13(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'genezis/proba.md', "A תֹהוּ (H8414, tohu) szó jelentése pusztaság.\n")
            talalatok = SZ.e13_kiejtes_hianya([rel])
            self.assertEqual(talalatok, [])

    def test_negativ_step_pontozott_atirassal_d13(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'genezis/proba.md', "A תֹהוּ szó, te.hom, jelentése pusztaság.\n")
            talalatok = SZ.e13_kiejtes_hianya([rel])
            self.assertEqual(talalatok, [])


class E14Teszt(unittest.TestCase):
    """D15: bizonyitando, hogy a szabaly egyaltalan talal."""

    def test_pozitiv_angol_jelentes_szoveg(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'tematikus_lezart/Proba_tematikus.md', (
                "## 1. Előfordulások összegyűjtése\n\n"
                "| Igehely | Kapcsolódás | PaRDeS-szint, ahol felmerült | Strong-szám(ok) "
                "| BDB-entry-id | Sense-szám | Jelentés-szöveg (BDB eredeti + magyar) |\n"
                "|---|---|---|---|---|---|---|\n"
                "| 1Móz 3:16 | x | Peshat | H1234 | H1234 | 1 | be left over and out of the it "
                "in on for and or is are be with as by at from that this not no into up down |\n"
            ))
            talalatok = SZ.e14_jelentes_szoveg_angol([rel])
            self.assertEqual(len(talalatok), 1)

    def test_negativ_magyar_jelentes_szoveg(self):
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'tematikus_lezart/Proba_tematikus.md', (
                "## 1. Előfordulások összegyűjtése\n\n"
                "| Igehely | Kapcsolódás | PaRDeS-szint, ahol felmerült | Strong-szám(ok) "
                "| BDB-entry-id | Sense-szám | Jelentés-szöveg (BDB eredeti + magyar) |\n"
                "|---|---|---|---|---|---|---|\n"
                "| 1Móz 3:16 | x | Peshat | H1234 | H1234 | 1 | hátramarad, megmarad |\n"
            ))
            talalatok = SZ.e14_jelentes_szoveg_angol([rel])
            self.assertEqual(talalatok, [])


class E15Teszt(unittest.TestCase):
    """D15: bizonyitando, hogy a szabaly egyaltalan talal."""

    def test_pozitiv_25_szonal_hosszabb_idezet(self):
        hosszu = ' '.join(['szo%d' % i for i in range(30)])
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'tematikus_lezart/proba.md', 'SzPA szerint: "%s"\n' % hosszu)
            talalatok = SZ.e15_szpa_idezet_hossz([rel])
            self.assertEqual(len(talalatok), 1)

    def test_negativ_rovid_idezet(self):
        rovid = ' '.join(['szo%d' % i for i in range(10)])
        with _IdeiglenesGyoker() as gy:
            rel = _ir(gy, 'tematikus_lezart/proba.md', 'SzPA szerint: "%s"\n' % rovid)
            talalatok = SZ.e15_szpa_idezet_hossz([rel])
            self.assertEqual(talalatok, [])


class E16Teszt(unittest.TestCase):
    def test_pozitiv_onmodositas_jeloles_nelkul(self):
        talalatok = SZ.e16_ellenorzo_onmodositas(
            ['eszkozok/ellenorzes/szabalyok.py'], pr_cim='Uj szabaly hozzaadasa'
        )
        self.assertEqual(len(talalatok), 1)

    def test_negativ_ellenorzo_jelolessel(self):
        talalatok = SZ.e16_ellenorzo_onmodositas(
            ['eszkozok/ellenorzes/szabalyok.py'], pr_cim='[ELLENŐRZŐ] Uj szabaly hozzaadasa'
        )
        self.assertEqual(talalatok, [])

    def test_negativ_nem_erinti_az_ellenorzot(self):
        talalatok = SZ.e16_ellenorzo_onmodositas(
            ['genezis/proba.md'], pr_cim='Study frissites'
        )
        self.assertEqual(talalatok, [])


class E5CimAtszamozasTeszt(unittest.TestCase):
    """E5: a pontcimek atszamozasa (16.x -> 22.x) nem torles; a szoveg
    valtozasa vagy a tenyleges torles az."""

    def test_atszamozas_nem_torles(self):
        self.assertEqual(SZ._tenylegesen_torolt_cimsorok(
            ['### 16.0 Felmérés és előkészítés', '## A FELADATOK.md #16 sorának mezője'],
            ['### 22.0 Felmérés és előkészítés', '## A FELADATOK.md #22 sorának mezője']), [])

    def test_szovegvaltozas_torles(self):
        self.assertEqual(SZ._tenylegesen_torolt_cimsorok(
            ['### 16.1 Prompt és kapu'], ['### 22.1 Prompt']), ['### 16.1 Prompt és kapu'])

    def test_szintvaltas_es_darabszam(self):
        self.assertEqual(len(SZ._tenylegesen_torolt_cimsorok(
            ['### 1 A', '### 2 A'], ['### 3 A'])), 1)
        self.assertEqual(len(SZ._tenylegesen_torolt_cimsorok(
            ['### 1 A'], ['## 1 A'])), 1)

    def test_helyorzo_veglegesre_csereje_nem_torles(self):
        self.assertEqual(SZ._tenylegesen_torolt_cimsorok(
            ['### 2026-10-29 DT-F131q — N-F131a és N-F131b lezárva',
             '## 3. Döntés (DT-F124a)'],
            ['### 2026-10-29 DT406 — N62 és N63 lezárva',
             '## 3. Döntés (DT403)']), [])

    def test_helyorzo_csere_mellett_szovegvaltozas_torles(self):
        self.assertEqual(SZ._tenylegesen_torolt_cimsorok(
            ['## 3. Döntés (DT-F124a)'], ['## 3. Határozat (DT403)']),
            ['## 3. Döntés (DT-F124a)'])


class E5UjKiadasTeszt(unittest.TestCase):
    """E5: a kiadott lap uj kiadasanak gepi lapcommitja torolhet cimsort. A kiadas-sor a lap-commit ELOTT,
    kulon commitban jon (merge), a base..head diffben mar nincs benne."""

    LAP = 'lexikon/HAMART-001_TUDOMANYOS.md'
    FEJ = 'id\tkiadas\tdatum\n'

    def _git(self, gy, *arg):
        subprocess.check_call(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false']
                              + list(arg), cwd=gy, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def _commit(self, gy, uzenet):
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', uzenet)

    def _e5(self, uj_sor, fajl=LAP):
        """Alap (lap + 1. kiadas sora) -> `uj_sor` kulon commitban -> a lap ujrairasa torolt cimsorral."""
        with _IdeiglenesGyoker() as gy:
            self._git(gy, 'init', '-q')
            _ir(gy, fajl, '## Regi szakasz\n\nszoveg\n')
            _ir(gy, 'adat/kiadasok.tsv', self.FEJ + 'HAMART-001\t1\t2026-11-12\n')
            self._commit(gy, 'alap')
            if uj_sor:
                _ir(gy, 'adat/kiadasok.tsv', self.FEJ + 'HAMART-001\t1\t2026-11-12\n' + uj_sor)
                self._commit(gy, 'kiadas-sor')
            _ir(gy, fajl, '## Uj szakasz\n\nszoveg\n')
            self._commit(gy, 'lapcommit')
            return SZ.e5_tartalomvesztes_or('HEAD~1', 'HEAD', 'szamkiosztas')

    def test_uj_kiadas_nem_hiba(self):
        self.assertEqual(self._e5('HAMART-001\t2\t2026-12-29\n'), [])

    def test_uj_sor_nelkul_hiba(self):
        self.assertEqual(len(self._e5('')), 1)

    def test_masik_motivum_uj_sora_nem_ment_fel(self):
        self.assertEqual(len(self._e5('ISTENTISZT-001\t2\t2026-12-29\n')), 1)

    def test_nem_lexikon_fajl_hiba(self):
        self.assertEqual(len(self._e5('HAMART-001\t2\t2026-12-29\n', 'naplok/HAMART-001_TUDOMANYOS.md')), 1)
        self.assertEqual(len(self._e5('HAMART-001\t2\t2026-12-29\n', 'lexikon/alatta/HAMART-001_x.md')), 1)


class SzamkiosztasTorlesTeszt(unittest.TestCase):
    """A szamkiosztas Action a beolvasztott kis fajlt torli (main-CI ketszer piros):
    az E5 ezt nem nezi adatvesztesnek, az E27 a ket gyujtokonyvtarat ures allapotban is letezonek veszi;
    a valodi, jeloletlen cimsor-torles tovabbra is talalat."""

    def _git(self, gy, *arg):
        subprocess.check_call(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false']
                              + list(arg), cwd=gy, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def _e5(self, torolt_fajl, marad_fajl=None):
        """Ket commit egy ideiglenes repoban: az elsoben mindket fajl, a masodikban `torolt_fajl` torlodik."""
        with _IdeiglenesGyoker() as gy:
            self._git(gy, 'init', '-q')
            tartalom = '### 2026-11-23 (lezárt, N1)\n\n- tétel\n'
            _ir(gy, torolt_fajl, tartalom)
            if marad_fajl:
                _ir(gy, marad_fajl, tartalom)
            self._git(gy, 'add', '-A')
            self._git(gy, 'commit', '-q', '-m', 'alap')
            self._git(gy, 'rm', '-q', torolt_fajl)
            self._git(gy, 'commit', '-q', '-m', 'szamkiosztas')
            return SZ.e5_tartalomvesztes_or('HEAD~1', 'HEAD', 'szamkiosztas')

    def test_beolvasztott_kis_fajl_torlese_nem_hiba(self):
        self.assertEqual(self._e5('nyitott/uj/ag_x.md'), [])
        self.assertEqual(self._e5('dontesek/uj/ag_x.md'), [])

    def test_valodi_jeloletlen_cimsor_torles_tovabbra_hiba(self):
        t = self._e5('DONTESEK_proba.md')
        self.assertEqual(len(t), 1)
        self.assertIn('jeloles nelkul', t[0].reszlet)

    def test_nem_gyujtokonyvtar_alatti_torles_hiba(self):
        self.assertEqual(len(self._e5('nyitott/masik/ag_x.md')), 1)

    def test_gyujtokonyvtar_e27_ures_allapotban_letezik(self):
        with _IdeiglenesGyoker():
            self.assertTrue(SZ._e27_van_ut('dontesek/uj/'))
            self.assertTrue(SZ._e27_van_ut('nyitott/uj'))
            self.assertFalse(SZ._e27_van_ut('dontesek/masik/'))


class D8DiffHatokorTeszt(unittest.TestCase):
    """D8: a HIBA csak a diff altal hozzaadott sorra vonatkozik, a fajl
    regi sorai csak JELENTES-t kapnak."""

    def test_git_diff_hozzaadott_sorok_uj_es_regi_sor(self):
        gy = tempfile.mkdtemp(prefix='ci_teszt_git_')
        try:
            import subprocess
            subprocess.check_call(['git', 'init', '-q'], cwd=gy)
            subprocess.check_call(['git', 'config', 'user.email', 'x@x.hu'], cwd=gy)
            subprocess.check_call(['git', 'config', 'user.name', 'x'], cwd=gy)
            _ir(gy, 'proba.md', "a\nb\nc\n")
            subprocess.check_call(['git', 'add', '.'], cwd=gy)
            subprocess.check_call(['git', 'commit', '-q', '-m', 'elso'], cwd=gy)
            _ir(gy, 'proba.md', "a\nX\nb\nc\n")
            subprocess.check_call(['git', 'add', '.'], cwd=gy)
            subprocess.check_call(['git', 'commit', '-q', '-m', 'masodik'], cwd=gy)

            eredeti_root = K.ROOT
            K.ROOT = gy
            try:
                sorok = K.git_diff_hozzaadott_sorok('HEAD~1', 'HEAD', 'proba.md')
            finally:
                K.ROOT = eredeti_root
            self.assertEqual(sorok, {2})
        finally:
            IH.torol_fa(gy)


class E16EsemenyTest(unittest.TestCase):
    """Az E16 push-esemenynel (ures PR-cim) nem ertelmezett; a PR-en fut."""

    FAJLOK = ['.github/workflows/ellenorzes.yml', 'eszkozok/ellenoriz.py']

    def _hiba(self, **kw):
        import futtat as FU
        eredmeny = FU.fut(self.FAJLOK, False, **kw)
        return eredmeny, FU

    def test_push_ures_cimmel_nem_piros(self):
        eredmeny, FU = self._hiba(pr_cim='', esemeny='push')
        self.assertEqual([t for t in eredmeny['E16'] if t.szint == 'HIBA'], [])
        szoveg, hiba_van = FU.jelentes_szoveg(eredmeny, False, 3, 'push')
        self.assertIn('E16: push-esemény, nem értelmezett (a PR-en fut)', szoveg)
        self.assertFalse(hiba_van)  # az összesített jelentés sem piros

    def test_pr_cim_nelkul_piros(self):
        eredmeny, _ = self._hiba(pr_cim='', esemeny='pull_request')
        self.assertTrue([t for t in eredmeny['E16'] if t.szint == 'HIBA'])

    def test_esemeny_megadasa_nelkul_piros(self):
        eredmeny, _ = self._hiba(pr_cim='')
        self.assertTrue([t for t in eredmeny['E16'] if t.szint == 'HIBA'])

    def test_pr_ellenorzo_cimmel_zold(self):
        eredmeny, _ = self._hiba(pr_cim='[ELLENŐRZŐ] valami', esemeny='pull_request')
        self.assertEqual([t for t in eredmeny['E16'] if t.szint == 'HIBA'], [])


class EloPrCimTest(unittest.TestCase):
    """F0.74: a PR cime futaskor az API-bol; hiba eseten a payload, kiirva."""

    class _P:
        def __init__(self, kod, ki, hiba=b''):
            self.returncode, self.stdout, self.stderr = kod, ki, hiba

    def _hivas(self, payload, esemeny, szam, gh):
        import futtat as FU
        naplo = []
        return FU.elo_pr_cim(payload, esemeny, szam, futtat_gh=gh, uzenet=naplo.append), naplo

    def test_api_cim_felulirja_a_payloadot(self):
        cim, naplo = self._hivas('regi cim', 'pull_request', '12',
                                 lambda sz: self._P(0, '[ELLENŐRZŐ] uj cim\n'.encode('utf-8')))
        self.assertEqual(cim, '[ELLENŐRZŐ] uj cim')
        self.assertEqual(len(naplo), 1)

    def test_api_hiba_visszaesik_es_kiirja(self):
        cim, naplo = self._hivas('payload cim', 'pull_request', '12', lambda sz: self._P(1, b'', b'nincs token'))
        self.assertEqual(cim, 'payload cim')
        self.assertIn('visszaeses', naplo[0])

    def test_kivetel_visszaesik(self):
        def rossz(sz):
            raise OSError('nincs gh')
        cim, naplo = self._hivas('payload cim', 'pull_request', '12', rossz)
        self.assertEqual(cim, 'payload cim')
        self.assertIn('visszaeses', naplo[0])

    def test_nem_pr_esemeny_vagy_szam_nelkul_nem_hiv(self):
        def tilos(sz):
            raise AssertionError('nem hivhato')
        self.assertEqual(self._hivas('p', 'push', '12', tilos)[0], 'p')
        self.assertEqual(self._hivas('p', 'pull_request', '', tilos)[0], 'p')


class BeerkezoKizarasTest(unittest.TestCase):
    """F20 B6: a beerkezo/ minden szabalybol kimarad."""

    def test_kizart_e(self):
        self.assertTrue(K.kizart_e('beerkezo/valami_BRIEF.md'))
        self.assertTrue(K.kizart_e('beerkezo/README.md'))
        self.assertFalse(K.kizart_e('F20_BEFOGADAS_BRIEF.md'))


class E19Teszt(unittest.TestCase):
    """F28_EMELES_BRIEF.md E6: Thayer/BDB szotari hivatkozas forditas nelkul."""

    LEX = (
        "# szotari hivatkozasok\n"
        "strong\tszotar\tentry_id\tjelentes_szam\tszoveg_en\tforrasfajl\n"
        "G0012\tThayer\tG12\tteljes\tx\tk\n"
        "H7121\tBDB\tH7121\t2.c\tx\tk\n"
        "G1941\tTBESG\tG1941\t1\tx\tk\n"
    )
    FEJ = "szotar\tstrong\tentry_id\tjelentes_szam\tmezo\tforras_hash\tforditas_hu\tallapot\n"

    def _futtat(self, ford_sorok, fajlok=('adat/forditasok.tsv',)):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/lexikon_hivatkozasok.tsv', self.LEX)
            _ir(gy, 'adat/forditasok.tsv', "# gyorsitotar\n" + self.FEJ + ''.join(ford_sorok))
            return SZ.e19_szotari_forditas_hiany(list(fajlok))

    def test_negativ_minden_megvan(self):
        t = self._futtat([
            "Thayer\tG0012\tG12\tteljes\tforditas_hu\th\tf\topus\n",
            "BDB\tH7121\tH7121\tteljes\tforditas_hu\th\tf\tkezi\n",  # teljes fedi a 2.c-t
        ])
        self.assertEqual(t, [])

    def test_pozitiv_direkt_hianyzo_sor(self):
        # a G0012 forditasa hianyzik -> HIBA a lexikon_hivatkozasok 3. soran
        t = self._futtat(["BDB\tH7121\tH7121\t2.c\tforditas_hu\th\tf\tkezi\n"])
        self.assertEqual(len(t), 1)
        self.assertEqual(t[0].szabaly, 'E19')
        self.assertEqual(t[0].szint, 'HIBA')
        self.assertEqual(t[0].sor, 3)

    def test_pozitiv_pilot_allapot_nem_eleg(self):
        t = self._futtat([
            "Thayer\tG0012\tG12\tteljes\tforditas_hu\th\tf\tpilot\n",
            "BDB\tH7121\tH7121\t2.c\tforditas_hu\th\tf\tkezi\n",
        ])
        self.assertEqual(len(t), 1)

    def test_nem_fut_ha_a_tablak_nem_valtoztak(self):
        t = self._futtat([], fajlok=('lexikon/X.md',))
        self.assertEqual(t, [])

    def test_teljes_modban_fut(self):
        # ELLENOR_F28 2. tetel: a futtat.py --teljes modja az E19-nek is a
        # '__TELJES__' jelzot adja; korabban az md-lista miatt el sem indult.
        import futtat as FU
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/lexikon_hivatkozasok.tsv', self.LEX)
            _ir(gy, 'adat/forditasok.tsv', "# gyorsitotar\n" + self.FEJ
                + "BDB\tH7121\tH7121\t2.c\tforditas_hu\th\tf\tkezi\n")
            eredmeny = FU.fut([], True)
        self.assertEqual(len(eredmeny['E19']), 1)
        self.assertEqual(eredmeny['E19'][0].sor, 3)
        self.assertEqual(eredmeny['E19'][0].szint, 'JELENTES')  # --teljes: minden JELENTES

    def test_teljes_jelzo_kozvetlenul(self):
        t = self._futtat(["BDB\tH7121\tH7121\t2.c\tforditas_hu\th\tf\tkezi\n"], fajlok=('__TELJES__',))
        self.assertEqual(len(t), 1)


class E19SzakaszTeszt(unittest.TestCase):
    """F145 (DT-F142d, 2b): a `teljes` hivatkozast a Strong osszes szotari szakaszat lefedo `sz<n>` sorok is fedik."""

    LEX = (
        "# szotari hivatkozasok\n"
        "strong\tszotar\tentry_id\tjelentes_szam\tszoveg_en\tforrasfajl\n"
        "G0086\tThayer\tG86\tteljes\tx\tk\n"
        "G0540\tThayer\tG540\tteljes\tx\tk\n"
        "H0001\tBDB\tH1\tteljes\tx\tk\n"
    )
    FEJ = "szotar\tstrong\tentry_id\tjelentes_szam\tmezo\tforras_hash\tforditas_hu\tallapot\n"
    THAYER = (
        "# GENERALT: teszt\n"
        "strong\tsorszam\tutvonal\tjel\tszoveg\tillesztes\n"
        "G0086\t1\tcim\t\tG86 - a\tegyezik\n"
        "G0086\t2\t-/1/-\t1.\tb\tegyezik\n"
        "G0086\t3\t-/2/-\t2.\tc\tegyezik\n"
        "G0540\t1\tcim\t\tG540 - d\tegyezik\n"
        "G0540\t2\t-/1/-\t1.\te\tegyezik\n"
    )
    BDB = (
        "# GENERALT: teszt\n# forras: teszt\n"
        "strong\tbdb_id\tsorszam\tutvonal\tjelolo\tjel\tszoveg\tillesztes\n"
        "H0001\tBDB17\t1\tcim\tcim\t\tH1. ab\tegyezik\n"
        "H0001\tBDB17\t2\t-/1/-\tpoint\t1\tfather\tegyezik\n"
    )

    @staticmethod
    def _sz(szotar, strong, entry, n, allapot='sonnet'):
        return "%s\t%s\t%s\tsz%d\tforditas_hu\th\tf\t%s\n" % (szotar, strong, entry, n, allapot)

    def _futtat(self, ford_sorok, thayer=True, bdb=True, fajlok=('adat/forditasok.tsv',)):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/lexikon_hivatkozasok.tsv', self.LEX)
            _ir(gy, 'adat/forditasok.tsv', "# gyorsitotar\n" + self.FEJ + ''.join(ford_sorok))
            if thayer:
                _ir(gy, 'adat/thayer_szakaszok.tsv', self.THAYER)
            if bdb:
                _ir(gy, 'adat/bdb_szakaszok.tsv', self.BDB)
            return SZ.e19_szotari_forditas_hiany(list(fajlok))

    def _teljes_ot(self):
        return ([self._sz('Thayer', 'G0086', 'G86', n) for n in (1, 2, 3)]
                + [self._sz('Thayer', 'G0540', 'G540', n, 'kezi') for n in (1, 2)]
                + [self._sz('BDB', 'H0001', 'H1', n, 'opus') for n in (1, 2)])

    def test_negativ_teljes_lefedettseg_fed(self):
        # a #142 esete: a `teljes` hivatkozas sora, a fordito nem `teljes`, hanem szakaszsorokat rogzitett -> nincs talalat
        self.assertEqual(self._futtat(self._teljes_ot()), [])

    def test_pozitiv_hianyzo_szakasz_nem_fed(self):
        sorok = [r for r in self._teljes_ot() if not r.startswith('Thayer\tG0086\tG86\tsz3')]
        t = self._futtat(sorok)
        self.assertEqual([(x.szabaly, x.szint, x.sor) for x in t], [('E19', 'HIBA', 3)])  # G0086: a lexikon_hivatkozasok 3. sora

    def test_pozitiv_reszleges_bdb_lefedettseg_nem_fed(self):
        sorok = [r for r in self._teljes_ot() if not r.startswith('BDB\tH0001\tH1\tsz2')]
        self.assertEqual([x.sor for x in self._futtat(sorok)], [5])

    def test_pozitiv_elavult_es_pilot_szakasz_nem_szamit(self):
        sorok = self._teljes_ot()
        sorok[2] = self._sz('Thayer', 'G0086', 'G86', 3, 'elavult')
        sorok[4] = self._sz('Thayer', 'G0540', 'G540', 2, 'pilot')
        self.assertEqual([x.sor for x in self._futtat(sorok)], [3, 4])

    def test_pozitiv_masik_strong_szakaszai_nem_fednek(self):
        # a G0540 szakaszsorai a G0086 hivatkozasat nem fedik, es forditva
        sorok = [r for r in self._teljes_ot() if r.startswith('Thayer\tG0540')]
        self.assertEqual([x.sor for x in self._futtat(sorok)], [3, 5])

    def test_pozitiv_nincs_szakasztabla_nincs_alap(self):
        # tabla nelkul a szakaszkeszlet ismeretlen: a szakaszsorok nem fedhetik a `teljes` hivatkozast
        self.assertEqual([x.sor for x in self._futtat(self._teljes_ot(), thayer=False, bdb=False)], [3, 4, 5])
        self.assertEqual([x.sor for x in self._futtat(self._teljes_ot(), thayer=False)], [3, 4])

    def test_negativ_nem_teljes_hivatkozas_valtozatlan(self):
        # a nem `teljes` hivatkozast a szakaszok nem fedik (csak az azonos jelentes_szam vagy a `teljes` sor)
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/lexikon_hivatkozasok.tsv', "strong\tszotar\tentry_id\tjelentes_szam\tszoveg_en\tforrasfajl\n"
                "G0086\tThayer\tG86\t1\tx\tk\n")
            _ir(gy, 'adat/forditasok.tsv', "# gy\n" + self.FEJ + ''.join(self._sz('Thayer', 'G0086', 'G86', n) for n in (1, 2, 3)))
            _ir(gy, 'adat/thayer_szakaszok.tsv', self.THAYER)
            self.assertEqual([x.sor for x in SZ.e19_szotari_forditas_hiany(['adat/forditasok.tsv'])], [2])

    # F123 (ELLENOR_F123_ALVIL-001 E7): a szamozott hivatkozast a szotar_szakasz_cimke.tsv lekepezese szerinti szakasz fedi
    CIMKE_FEJ = "szotar\tstrong\tszakasz\tlexikon_jelentes_szam\tcimke_hu\tproveniencia\tmegjegyzes\n"

    def _szamozott(self, ford_sorok, cimke_sorok):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/lexikon_hivatkozasok.tsv', "strong\tszotar\tentry_id\tjelentes_szam\tszoveg_en\tforrasfajl\n"
                "G0086\tThayer\tG86\t2\tx\tk\n")
            _ir(gy, 'adat/forditasok.tsv', "# gy\n" + self.FEJ + ''.join(ford_sorok))
            _ir(gy, 'adat/thayer_szakaszok.tsv', self.THAYER)
            if cimke_sorok is not None:
                _ir(gy, 'adat/szotar_szakasz_cimke.tsv', self.CIMKE_FEJ + ''.join(cimke_sorok))
            return [x.sor for x in SZ.e19_szotari_forditas_hiany(['adat/forditasok.tsv'])]

    def test_negativ_szamozott_lekepezett_szakasz_fed(self):
        # az ALVIL-001 esete: Thayer G0086 `2` -> `-/2/-` -> sz3 (a tesztben), a `teljes` sor nincs vagy elavult
        cimke = ["Thayer\tG0086\t-/2/-\t2\tc\tp\t\n", "Thayer\tG0086\t-/1/-\t\tb\tp\t\n"]
        self.assertEqual(self._szamozott([self._sz('Thayer', 'G0086', 'G86', 3)], cimke), [])

    def test_pozitiv_szamozott_masik_szakasz_nem_fed(self):
        # a lekepezett szakasz (sz3) forditasa hianyzik, csak a -/1/- (sz2) van meg -> HIBA
        cimke = ["Thayer\tG0086\t-/2/-\t2\tc\tp\t\n"]
        self.assertEqual(self._szamozott([self._sz('Thayer', 'G0086', 'G86', 2)], cimke), [2])

    def test_pozitiv_szamozott_elavult_nem_fed(self):
        cimke = ["Thayer\tG0086\t-/2/-\t2\tc\tp\t\n"]
        self.assertEqual(self._szamozott([self._sz('Thayer', 'G0086', 'G86', 3, 'elavult')], cimke), [2])

    def test_pozitiv_szamozott_lekepezes_nelkul_nem_fed(self):
        # nincs cimketabla, vagy a kulcs nincs lekepezve, vagy tobb szakaszra mutat -> a regi viselkedes (HIBA)
        sz = [self._sz('Thayer', 'G0086', 'G86', n) for n in (2, 3)]
        self.assertEqual(self._szamozott(sz, None), [2])
        self.assertEqual(self._szamozott(sz, ["Thayer\tG0086\t-/2/-\t\tc\tp\t\n"]), [2])
        self.assertEqual(self._szamozott(sz, ["Thayer\tG0086\t-/2/-\t2\tc\tp\t\n",
                                              "Thayer\tG0086\t-/1/-\t2\tb\tp\t\n"]), [2])

    def test_utvonal_alatt(self):
        self.assertTrue(SZ._e19_utvonal_alatt('-/2/-', '-/2/-'))
        self.assertTrue(SZ._e19_utvonal_alatt('Qal/3/a', 'Qal/3/-'))
        self.assertFalse(SZ._e19_utvonal_alatt('-/1/-', '-/2/-'))
        self.assertFalse(SZ._e19_utvonal_alatt('Qal/30/a', 'Qal/3/-'))


class E25Teszt(unittest.TestCase):
    """F51 K3: a dontes_hatas.tsv alapu atvezetes-ellenorzes (E25)."""

    FEJ = ("dontes_forras\tdatum\terintett_fajl\ttilos_minta\tatmeneti_jeloles"
           "\ttovabbvivo_feladat\tmegjegyzes\n")
    FORRAS = "# dontesek\n| D34 | motivumonkent egy forras |\n"

    def _sor(self, erintett='ERINTETT.md', minta='regi allapot', atm='', tv='11',
             forras='FORRAS_BRIEF.md#D34', datum='2026-09-30'):
        return '\t'.join([forras, datum, erintett, minta, atm, tv, 'teszt']) + '\n'

    def _futtat(self, tabla_sorok, erintett_szoveg="regi allapot itt\n", brief_allapot='brief_kell',
                ma=None, extra=None, forras_szoveg=None):
        import datetime
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/dontes_hatas.tsv', "# komment\n" + self.FEJ + ''.join(tabla_sorok))
            _ir(gy, 'FORRAS_BRIEF.md', self.FORRAS if forras_szoveg is None else forras_szoveg)
            _ir(gy, 'ERINTETT.md', erintett_szoveg)
            _ir(gy, 'F11_X_BRIEF.md', "---\nfeladat: 11\nallapot: %s\n---\n" % brief_allapot)
            for rel, szoveg in (extra or {}).items():
                _ir(gy, rel, szoveg)
            regi = SZ.MA
            SZ.MA = ma or datetime.date(2026, 10, 5)
            try:
                return SZ.e25_dontes_atvezetes(['__TELJES__'])
            finally:
                SZ.MA = regi

    def test_negativ_nincs_regi_allapot(self):
        t = self._futtat([self._sor()], erintett_szoveg="uj allapot\n")
        self.assertEqual(t, [])

    def test_pozitiv_regi_allapot_figyelmeztetes(self):
        t = self._futtat([self._sor()])
        self.assertEqual(len(t), 1)
        self.assertEqual(t[0].szabaly, 'E25')
        self.assertEqual(t[0].szint, 'FIGYELMEZTETES')
        self.assertEqual((t[0].fajl, t[0].sor), ('ERINTETT.md', 1))

    def test_atmeneti_jeloles_jelentes(self):
        t = self._futtat([self._sor(atm='Atmenet')], erintett_szoveg="regi allapot\nAtmenet (D34)\n")
        self.assertEqual(len(t), 1)
        self.assertEqual(t[0].szint, 'JELENTES')

    def test_atmeneti_jeloles_hianyzik_a_fajlbol(self):
        t = self._futtat([self._sor(atm='Atmenet')])
        self.assertEqual(t[0].szint, 'FIGYELMEZTETES')

    def test_archiv_fajl_kimarad(self):
        archiv = "---\ntipus: archiv\n---\nregi allapot\n"
        t = self._futtat([self._sor()], erintett_szoveg=archiv)
        self.assertEqual(t, [])

    def test_nem_archiv_tipus_nem_marad_ki(self):
        t = self._futtat([self._sor()], erintett_szoveg="---\ntipus: feladat\n---\nregi allapot\n")
        self.assertEqual(len(t), 1)

    def test_b_regota_all_a_tovabbvivo(self):
        import datetime
        t = self._futtat([self._sor()], erintett_szoveg="uj\n", ma=datetime.date(2026, 10, 15))
        self.assertEqual(len(t), 1)
        self.assertEqual(t[0].szint, 'FIGYELMEZTETES')
        self.assertEqual(t[0].fajl, 'adat/dontes_hatas.tsv')

    def test_b_pont_14_nap_meg_nem(self):
        import datetime
        t = self._futtat([self._sor()], erintett_szoveg="uj\n", ma=datetime.date(2026, 10, 14))
        self.assertEqual(t, [])

    def test_b_lezart_tovabbvivo_nem_szol(self):
        import datetime
        t = self._futtat([self._sor()], erintett_szoveg="uj\n", brief_allapot='lezarva',
                         ma=datetime.date(2026, 12, 1))
        self.assertEqual(t, [])

    def test_b_ures_tovabbvivo_nem_szol(self):
        import datetime
        t = self._futtat([self._sor(tv='')], erintett_szoveg="uj\n", ma=datetime.date(2026, 12, 1))
        self.assertEqual(t, [])

    def test_c_hianyzo_forrasfajl_hiba(self):
        t = self._futtat([self._sor(forras='NINCS_BRIEF.md#D34')], erintett_szoveg="uj\n")
        self.assertEqual([x.szint for x in t], ['HIBA'])

    def test_c_hianyzo_azonosito_hiba(self):
        t = self._futtat([self._sor(forras='FORRAS_BRIEF.md#D99')], erintett_szoveg="uj\n")
        self.assertEqual([x.szint for x in t], ['HIBA'])

    def test_c_hianyzo_erintett_fajl_hiba(self):
        t = self._futtat([self._sor(erintett='NINCS.md')])
        self.assertEqual([x.szint for x in t], ['HIBA'])

    def test_c_hibas_regex_hiba(self):
        t = self._futtat([self._sor(minta='(nyitott')])
        self.assertEqual([x.szint for x in t], ['HIBA'])

    def test_c_hibas_datum_hiba(self):
        t = self._futtat([self._sor(datum='tegnap')])
        self.assertEqual([x.szint for x in t], ['HIBA'])

    def test_futtat_teljes_modban_jelentes_es_nincs_hiba(self):
        import futtat as FU
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/dontes_hatas.tsv', "# k\n" + self.FEJ + self._sor())
            _ir(gy, 'FORRAS_BRIEF.md', self.FORRAS)
            _ir(gy, 'ERINTETT.md', "regi allapot\n")
            eredmeny = FU.fut([], True)
        self.assertEqual(len(eredmeny['E25']), 1)
        self.assertEqual(eredmeny['E25'][0].szint, 'JELENTES')  # --teljes: minden JELENTES

    def test_futtat_valtozott_modban_megorzi_a_szintet(self):
        import futtat as FU
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/dontes_hatas.tsv', "# k\n" + self.FEJ + self._sor())
            _ir(gy, 'FORRAS_BRIEF.md', self.FORRAS)
            _ir(gy, 'ERINTETT.md', "regi allapot\n")
            eredmeny = FU.fut(['ERINTETT.md'], False)
        self.assertEqual([x.szint for x in eredmeny['E25']], ['FIGYELMEZTETES'])

    def test_valodi_tabla_nincs_hiba(self):
        # a repo tenyleges dontes_hatas.tsv-je: nulla HIBA (a jelenlegi main-en)
        t = SZ.e25_dontes_atvezetes(['__TELJES__'])
        self.assertEqual([x for x in t if x.szint == 'HIBA'], [])


class E27Teszt(unittest.TestCase):
    """F40: hivatkozas-ellenorzes (A-E), a DT-F40a/b dontes szerint. A
    `_kilepes*` segedek a futtat.py VALODI kilepesi kodjat merik (main()),
    nem a talalatok szintjebol szamolnak."""

    # kezzel irt (nem generalt) feladatkovetes
    JO = (
        "# FELADATOK.md\n\n## 1. fazis\n"
        "| 1 | Valami | `adat/SEMA.md` | `claude/nyitott-ag` | abc1234 |\n"
        "\n## Kész (utolsó 2 hét)\n"
        "| 2 | Régi | `claude/torolt-ag` |\n"
    )

    BRIEF1 = '---\nfeladat: 1\nir: [adat/SEMA.md]\nfugg: []\n---\n'

    @staticmethod
    def _gen(nyitott='', kesz=''):
        """Generalt blokkos FELADATOK.md: a nyitott sor az 1. feladaté."""
        return (
            "# FELADATOK.md\n\n## 1. fázis — adatréteg\n\n"
            "<!-- GENERÁLT-KEZDET: feladatok.py --cel fazis1 -->\n"
            "| # | Feladat | Hol |\n|---|---|---|\n"
            "| 1 | Valami | %s |\n"
            "<!-- GENERÁLT-VÉGE: feladatok.py --cel fazis1 -->\n\n"
            "## Kész (utolsó 2 hét)\n\n"
            "<!-- GENERÁLT-KEZDET: feladatok.py --cel kesz -->\n"
            "- Régi (#2): %s\n"
            "<!-- GENERÁLT-VÉGE: feladatok.py --cel kesz -->\n" % (nyitott, kesz)
        )

    def setUp(self):
        self._eredeti = (SZ._e27_tavoli_agak, SZ._e27_commit_van, SZ._e27_diff_statusz)
        SZ._e27_tavoli_agak = lambda: {'main', 'claude/nyitott-ag'}
        SZ._e27_commit_van = lambda az: az == 'abc1234'
        SZ._e27_diff_statusz = lambda b, h: {}

    def tearDown(self):
        SZ._e27_tavoli_agak, SZ._e27_commit_van, SZ._e27_diff_statusz = self._eredeti

    def _fixture(self, gy, feladatok, extra):
        _ir(gy, 'adat/SEMA.md', 'x\n')
        if feladatok.startswith('@CRLF@'):
            with open(os.path.join(gy, 'FELADATOK.md'), 'wb') as f:
                f.write(feladatok[6:].replace(chr(10), chr(13) + chr(10)).encode('utf-8'))
        else:
            _ir(gy, 'FELADATOK.md', feladatok)
        for ut, tart in (extra or {}).items():
            _ir(gy, ut, tart)

    def _fut(self, feladatok, extra=None, **kw):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy, feladatok, extra)
            kw.setdefault('base_ref', 'A')
            kw.setdefault('head_ref', 'B')
            return SZ.e27_hivatkozas(**kw)

    def _kilepes(self, feladatok, extra=None, hozzaadott=None, diff=True):
        """A futtat.py main() VALODI kilepesi kodja (--valtozott, push-esemeny).
        `hozzaadott`: a PR altal hozzaadott sorok halmaza (None = nem allapithato
        meg, a talalat a sajat szintjen marad)."""
        import contextlib
        import io
        import futtat as FU
        eredeti_hs = SZ._e27_hozzaadott_sorok
        eredeti_argv = sys.argv
        eredeti_root = FU.ROOT
        SZ._e27_hozzaadott_sorok = lambda b, h, ut: hozzaadott
        try:
            with _IdeiglenesGyoker() as gy:
                self._fixture(gy, feladatok, extra)
                FU.ROOT = gy
                # F0.30: a változott fájl az ideiglenes gyökér alatti teljes útvonal, nem a cwd-relatív név: a
                # futtat.py a ROOT-hoz relpath-ol, és a cwd (pl. E:) más meghajtón lehet, mint a temp-gyökér (C:)
                # (`ValueError: path is on mount`)
                sys.argv = ['futtat.py', '--valtozott', os.path.join(gy, 'FELADATOK.md'), '--esemeny', 'push']
                if diff:
                    sys.argv += ['--diff-alap', 'A', '--diff-fej', 'B']
                with contextlib.redirect_stdout(io.StringIO()):
                    return FU.main()
        finally:
            SZ._e27_hozzaadott_sorok = eredeti_hs
            sys.argv = eredeti_argv
            FU.ROOT = eredeti_root

    # --- DT-F09h: szűk kivétel a gitignore-olt _nyers/ hivatkozásra ------

    def test_nyers_hivatkozas_jelolo_nelkul_hiba(self):
        t = self._fut(self._gen(nyitott='`konkordancia/_nyers/x/y.tsv`'))
        self.assertTrue([x for x in t if x.szint == 'HIBA' and '_nyers/x/y.tsv' in x.reszlet], t)

    def test_nyers_hivatkozas_opcionalis_jelolovel_engedett(self):
        t = self._fut(self._gen(nyitott='`konkordancia/_nyers/x/y.tsv` (opcionális, DT-F09h)'))
        self.assertFalse([x for x in t if '_nyers/x/y.tsv' in x.reszlet], t)

    def test_jelolo_nem_nyers_hivatkozast_nem_ment(self):
        t = self._fut(self._gen(nyitott='`adat/nincs_ilyen.tsv` (opcionális, DT-F09h)'))
        self.assertTrue([x for x in t if x.szint == 'HIBA' and 'nincs_ilyen.tsv' in x.reszlet], t)

    # --- jo eset, "csak chatben" ---------------------------------------

    def test_jo_feladatkovetes_figyelmeztetes_a_keszben_es_a_kilepes_0(self):
        t = self._fut(self.JO)
        self.assertEqual([(x.szint, x.sor) for x in t], [('FIGYELMEZTETES', 7)])
        self.assertEqual(self._kilepes(self.JO), 0)

    def test_csak_chatben_sor_nem_ad_a_hibat_a_generalt_blokkban_sem(self):
        f = self._gen(nyitott='`F99_X_BRIEF.md` (csak chatben)')
        self.assertEqual([x for x in self._fut(f, {'F01_X_BRIEF.md': self.BRIEF1}) if x.szint == 'HIBA'], [])
        self.assertEqual(self._kilepes(f, {'F01_X_BRIEF.md': self.BRIEF1}, hozzaadott=set()), 0)

    # --- DT-F40a (a): a FELADATOK.md generalt blokkjanak nyitott sorai ----

    def test_a_generalt_nyitott_sor_hianyzo_fajl_mindig_hiba_es_nevezi_a_briefet(self):
        f = self._gen(nyitott='`adat/nincs.tsv`')
        for kw in ({'hozzaadott': set()}, {'hozzaadott': None}):
            self.assertEqual(self._kilepes(f, {'F01_X_BRIEF.md': self.BRIEF1}, **kw), 1)
        # diff nelkul (kezi futas) is HIBA, a PR altal nem erintett soron is
        t = self._fut(f, {'F01_X_BRIEF.md': self.BRIEF1}, base_ref=None, head_ref=None)
        h = [x for x in t if x.szint == 'HIBA']
        self.assertEqual(len(h), 1)
        self.assertIn('adat/nincs.tsv', h[0].reszlet)
        self.assertIn('F01_X_BRIEF.md', h[0].reszlet)      # DT-F40a (e)
        self.assertEqual(h[0].fajl, 'FELADATOK.md')

    def test_a_generalt_nyitott_sor_hianyzo_commit_mindig_hiba(self):
        f = self._gen(nyitott='deadbe1')
        t = self._fut(f, {'F01_X_BRIEF.md': self.BRIEF1})
        self.assertEqual([x.szint for x in t], ['HIBA'])
        self.assertIn('F01_X_BRIEF.md', t[0].reszlet)
        self.assertEqual(self._kilepes(f, {'F01_X_BRIEF.md': self.BRIEF1}, hozzaadott=set()), 1)

    def test_a_generalt_nyitott_sor_letezo_commit_nem_hiba(self):
        t = self._fut(self._gen(nyitott='abc1234'), {'F01_X_BRIEF.md': self.BRIEF1})
        self.assertEqual(t, [])

    def test_a_generalt_nyitott_sor_nem_letezo_ag_csak_figyelmeztetes(self):
        # a tervezett (meg nem letezo) ag ervenyes, pl. claude/f38-adag7
        f = self._gen(nyitott='`claude/f38-adag7`')
        t = self._fut(f, {'F01_X_BRIEF.md': self.BRIEF1})
        self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES'])
        self.assertIn('F01_X_BRIEF.md', t[0].reszlet)
        self.assertEqual(self._kilepes(f, {'F01_X_BRIEF.md': self.BRIEF1}, hozzaadott=set()), 0)

    def test_a_generalt_sor_szama_nem_azonosit_briefet(self):
        t = self._fut(self._gen(nyitott='`adat/nincs.tsv`'))      # nincs brief
        self.assertEqual([x.szint for x in t], ['HIBA'])
        self.assertIn('nem azonosít briefet', t[0].reszlet)

    # --- F156.2: a generalt nyitott sor hianyzo fajlja, ha egy nyitott feladat `ir`-je fedi --

    BRIEF_IRO = '---\nfeladat: 3\nallapot: nem_indult\nir: [eszkozok/uj_szkript.py, generalt/uj/]\nfugg: []\n---\n'

    def test_f156_2_fedett_hivatkozas_nem_hiba(self):
        f = self._gen(nyitott='`eszkozok/uj_szkript.py` és `generalt/uj/a.json`')
        extra = {'F01_X_BRIEF.md': self.BRIEF1, 'F03_IRO_BRIEF.md': self.BRIEF_IRO}
        t = self._fut(f, extra)
        self.assertEqual([x for x in t if x.szint == 'HIBA'], [], t)
        self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES', 'FIGYELMEZTETES'])
        self.assertIn('F03_IRO_BRIEF.md', t[0].reszlet)
        self.assertEqual(self._kilepes(f, extra, hozzaadott=set()), 0)

    def test_f156_2_nem_fedett_hivatkozas_tovabbra_is_hiba(self):
        f = self._gen(nyitott='`eszkozok/mas_szkript.py`')
        extra = {'F01_X_BRIEF.md': self.BRIEF1, 'F03_IRO_BRIEF.md': self.BRIEF_IRO}
        h = [x for x in self._fut(f, extra) if x.szint == 'HIBA']
        self.assertEqual(len(h), 1)
        self.assertIn('eszkozok/mas_szkript.py', h[0].reszlet)
        self.assertEqual(self._kilepes(f, extra, hozzaadott=set()), 1)

    def test_f156_2_lezart_feladat_ir_mezoje_nem_fed(self):
        f = self._gen(nyitott='`eszkozok/uj_szkript.py`')
        extra = {'F01_X_BRIEF.md': self.BRIEF1,
                 'F03_IRO_BRIEF.md': self.BRIEF_IRO.replace('nem_indult', 'lezarva')}
        h = [x for x in self._fut(f, extra) if x.szint == 'HIBA']
        self.assertEqual(len(h), 1)
        self.assertIn('eszkozok/uj_szkript.py', h[0].reszlet)
        self.assertEqual(self._kilepes(f, extra, hozzaadott=set()), 1)

    # --- DT-F40a (c): a Kesz szakasz --------------------------------------

    def test_kesz_szakasz_fajlhiany_figyelmeztetes_a_generalt_blokkban(self):
        f = self._gen(kesz='`adat/nincs.tsv`')
        t = self._fut(f, {'F01_X_BRIEF.md': self.BRIEF1})
        self.assertEqual([(x.szint, x.fajl) for x in t], [('FIGYELMEZTETES', 'FELADATOK.md')])
        self.assertEqual(self._kilepes(f, {'F01_X_BRIEF.md': self.BRIEF1}, hozzaadott=set()), 0)

    def test_kesz_szakasz_torolt_ag_figyelmeztetes(self):
        f = self._gen(kesz='`claude/torolt-ag`')
        t = self._fut(f, {'F01_X_BRIEF.md': self.BRIEF1})
        self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES'])
        self.assertEqual(self._kilepes(f, {'F01_X_BRIEF.md': self.BRIEF1}), 0)

    def test_kesz_szakasz_kezi_sorban_a_fajlhiany_figyelmeztetes(self):
        t = self._fut("## Kész\n| 1 | `adat/nincs.tsv` |\n")
        self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES'])

    # --- DT-F40a (d): minden egyeb diff-hatokoru -------------------------

    def test_a_hianyzo_fajl_kezi_sorban_hiba(self):
        f = self.JO.replace("\n## Kész", "| 3 | `adat/nincs.tsv` |\n\n## Kész")
        t = self._fut(f)
        h = [x for x in t if x.szint == 'HIBA']
        self.assertEqual(len(h), 1)
        self.assertIn('adat/nincs.tsv', h[0].reszlet)
        self.assertEqual(self._kilepes(f), 1)

    def test_torolt_ag_kezi_nyitott_sorban_hiba(self):
        f = "| 1 | `claude/torolt-ag` |\n"
        self.assertEqual([x.szint for x in self._fut(f)], ['HIBA'])
        self.assertEqual(self._kilepes(f), 1)

    def test_torolt_ag_a_kesz_szakaszban_figyelmeztetes(self):
        f = "## Kész\n| 1 | `claude/torolt-ag` |\n"
        self.assertEqual([x.szint for x in self._fut(f)], ['FIGYELMEZTETES'])
        self.assertEqual(self._kilepes(f), 0)

    def test_nem_elerheto_tavoli_ag_nem_hiba(self):
        SZ._e27_tavoli_agak = lambda: None
        f = "| 1 | `claude/valami` |\n"
        self.assertEqual([x.szint for x in self._fut(f)], ['FIGYELMEZTETES'])
        self.assertEqual(self._kilepes(f), 0)

    def test_c_hianyzo_commit_kezi_sorban_figyelmeztetes(self):
        t = self._fut("| 1 | deadbe1 |\n")
        self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES'])
        self.assertIn('deadbe1', t[0].reszlet)
        self.assertEqual(self._kilepes("| 1 | deadbe1 |\n"), 0)

    def test_d8_a_regi_hibas_kezi_sor_csak_jelentes(self):
        # a PR nem erinti a hibas sort: JELENTES (nem blokkol)
        eredeti = SZ._e27_hozzaadott_sorok
        SZ._e27_hozzaadott_sorok = lambda b, h, ut: set()
        try:
            t = self._fut("| 1 | `adat/nincs.tsv` |\n", base_ref='A', head_ref='B')
        finally:
            SZ._e27_hozzaadott_sorok = eredeti
        self.assertEqual([x.szint for x in t], ['JELENTES'])
        self.assertEqual(self._kilepes("| 1 | `adat/nincs.tsv` |\n", hozzaadott=set()), 0)

    def test_nyitott_feladatok_md_diff_hatokoru(self):
        # NYITOTT_FELADATOK.md: a PR altal hozzaadott soron HIBA, a regi soron JELENTES
        sor = "- hivatkozas: `adat/nincs.tsv`\n"
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'NYITOTT_FELADATOK.md', sor)
            eredeti = SZ._e27_hozzaadott_sorok
            try:
                SZ._e27_hozzaadott_sorok = lambda b, h, ut: {1}
                uj = SZ.e27_hivatkozas('A', 'B')
                SZ._e27_hozzaadott_sorok = lambda b, h, ut: set()
                regi = SZ.e27_hivatkozas('A', 'B')
            finally:
                SZ._e27_hozzaadott_sorok = eredeti
        self.assertEqual([x.szint for x in uj], ['HIBA'])
        self.assertEqual([x.szint for x in regi], ['JELENTES'])

    def test_diff_nelkul_a_kezi_sor_csak_jelentes(self):
        t = self._fut("| 1 | `adat/nincs.tsv` |\n", base_ref=None, head_ref=None)
        self.assertEqual([x.szint for x in t], ['JELENTES'])
        self.assertEqual(self._kilepes("| 1 | `adat/nincs.tsv` |\n", diff=False), 0)

    # --- DT-F40a (b), DT-F40b: a brief `olvas` mezoje --------------------

    def test_olvas_hianyzo_fajl_mindig_hiba(self):
        b = '---\nfeladat: 2\nolvas: [adat/SEMA.md, adat/nincs.md]\nir: [uj/fajl.md]\nfugg: []\n---\n'
        for diff in (True, False):
            t = self._fut('x\n', {'F02_X_BRIEF.md': b}, **({} if diff else {'base_ref': None, 'head_ref': None}))
            self.assertEqual([x.szint for x in t], ['HIBA'])    # az `ir` nem ellenorzott
            self.assertIn('adat/nincs.md', t[0].reszlet)
            self.assertEqual(t[0].sor, 3)
        self.assertEqual(self._kilepes('x\n', {'F02_X_BRIEF.md': b}, hozzaadott=set()), 1)

    def test_olvas_hianyzo_fajl_figyelmeztetes_ha_fugg_feladat_ir_mezoje_fedi(self):
        elo = '---\nfeladat: 5\nir: [naplok/audit.md]\nfugg: []\n---\n'
        b = '---\nfeladat: 6\nolvas: [naplok/audit.md]\nfugg: [5]\n---\n'
        extra = {'F05_ELO_BRIEF.md': elo, 'F06_UTO_BRIEF.md': b}
        t = self._fut('x\n', extra)
        self.assertEqual([(x.szint, x.fajl) for x in t], [('FIGYELMEZTETES', 'F06_UTO_BRIEF.md')])
        self.assertIn('F05_ELO_BRIEF.md', t[0].reszlet)
        self.assertEqual(self._kilepes('x\n', extra), 0)

    def test_olvas_konyvtar_elotag_is_fedi(self):
        elo = '---\nfeladat: 5\nir: [naplok/]\nfugg: []\n---\n'
        b = '---\nfeladat: 6\nolvas: [naplok/audit.md]\nfugg: [5]\n---\n'
        t = self._fut('x\n', {'F05_ELO_BRIEF.md': elo, 'F06_UTO_BRIEF.md': b})
        self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES'])

    def test_olvas_figyelmeztetes_ha_barmely_nem_lezart_feladat_ir_mezoje_fedi(self):
        # DT-F40c (b): a fedo feladat nem kell, hogy a `fugg`-ben legyen
        elo = '---\nfeladat: 5\nallapot: nem_indult\nir: [naplok/audit.md]\nfugg: []\n---\n'
        b = '---\nfeladat: 6\nallapot: nem_indult\nolvas: [naplok/audit.md]\nfugg: [7]\n---\n'
        extra = {'F05_ELO_BRIEF.md': elo, 'F06_UTO_BRIEF.md': b}
        t = self._fut('x\n', extra)
        self.assertEqual([(x.szint, x.fajl) for x in t], [('FIGYELMEZTETES', 'F06_UTO_BRIEF.md')])
        self.assertEqual(self._kilepes('x\n', extra), 0)

    def test_olvas_hiba_ha_csak_lezart_feladat_ir_mezoje_fedi(self):
        # DT-F40c (b): a lezart feladat mar nem allitja elo a fajlt
        elo = '---\nfeladat: 5\nallapot: lezarva\nir: [naplok/audit.md]\nfugg: []\n---\n'
        b = '---\nfeladat: 6\nallapot: nem_indult\nolvas: [naplok/audit.md]\nfugg: [5]\n---\n'
        extra = {'F05_ELO_BRIEF.md': elo, 'F06_UTO_BRIEF.md': b}
        self.assertEqual([x.szint for x in self._fut('x\n', extra)], ['HIBA'])
        self.assertEqual(self._kilepes('x\n', extra), 1)

    def test_olvas_jokeres_ir_is_fedi_nyitott_briefnel(self):
        elo = '---\nfeladat: 5\nallapot: fut\nir: [naplok/MF_*.tsv]\nfugg: []\n---\n'
        b = '---\nfeladat: 6\nolvas: [naplok/MF_x.tsv]\n---\n'
        t = self._fut('x\n', {'F05_ELO_BRIEF.md': elo, 'F06_UTO_BRIEF.md': b})
        self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES'])

    def test_olvas_lezart_brief_hianyzo_fajl_figyelmeztetes(self):
        # DT-F40c (a): az F46 esete, a fedes nem szamit
        b = '---\nfeladat: 6\nallapot: lezarva\nolvas: [adat/SEMA.md, beerkezo/eltunt.md]\nir: [uj/x.md]\nfugg: [4]\n---\n'
        for diff in (True, False):
            t = self._fut('x\n', {'F06_X_BRIEF.md': b}, **({} if diff else {'base_ref': None, 'head_ref': None}))
            self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES'])
            self.assertIn('beerkezo/eltunt.md', t[0].reszlet)
        self.assertEqual(self._kilepes('x\n', {'F06_X_BRIEF.md': b}), 0)
        self.assertEqual(self._kilepes('x\n', {'F06_X_BRIEF.md': b}, hozzaadott=set()), 0)

    def test_olvas_nyitott_brief_fedetlen_hianyzo_fajl_hiba_kilepes_1(self):
        b = '---\nfeladat: 6\nallapot: fut\nolvas: [beerkezo/eltunt.md]\n---\n'
        self.assertEqual([x.szint for x in self._fut('x\n', {'F06_X_BRIEF.md': b})], ['HIBA'])
        self.assertEqual(self._kilepes('x\n', {'F06_X_BRIEF.md': b}), 1)

    def test_olvas_hiba_ha_a_fugg_feladat_ir_mezeje_nem_fedi(self):
        elo = '---\nfeladat: 5\nir: [mas/fajl.md]\nfugg: []\n---\n'
        b = '---\nfeladat: 6\nolvas: [naplok/audit.md]\nfugg: [5]\n---\n'
        t = self._fut('x\n', {'F05_ELO_BRIEF.md': elo, 'F06_UTO_BRIEF.md': b})
        self.assertEqual([x.szint for x in t], ['HIBA'])

    def test_hibas_yaml_fejlec_nem_e27_dolga_nincs_talalat_es_kilepes_0(self):
        # DT-F40b: lezaratlan fejlec / lezaratlan lista: az E18 jelez, az E27 hallgat
        for tartalom in ('---\nfeladat: 1\nolvas: [adat/SEMA.md\n---\n',
                         '---\nfeladat: 1\nolvas: [adat/SEMA.md]\n(nincs zaro)\n'):
            t = self._fut('x\n', {'F01_X_BRIEF.md': tartalom})
            self.assertEqual(t, [])
            self.assertEqual(self._kilepes('x\n', {'F01_X_BRIEF.md': tartalom}), 0)

    def test_skalar_olvas_mezo_is_ellenorzott(self):
        t = self._fut('x\n', {'F01_X_BRIEF.md': '---\nfeladat: 1\nolvas: adat/nincs.md\n---\n'})
        self.assertEqual([x.szint for x in t], ['HIBA'])

    # --- E: torles/atnevezes ----------------------------------------------

    def test_e_torolt_fajl_mutato_nelkul_hiba(self):
        SZ._e27_diff_statusz = lambda b, h: {'adat/SEMA.md': 'D'}
        f = "| 1 | `adat/SEMA.md` |\n"
        t = self._fut(f, base_ref='A', head_ref='B')
        self.assertEqual([x.szint for x in t], ['HIBA'])
        self.assertIn('ugyanabban a commitban', t[0].reszlet)
        self.assertEqual(self._kilepes(f), 1)

    def test_e_atnevezett_fajl_olvas_mezoben_hiba(self):
        SZ._e27_diff_statusz = lambda b, h: {'adat/SEMA.md': 'R'}
        b = {'F01_X_BRIEF.md': '---\nfeladat: 1\nolvas: [adat/SEMA.md]\n---\n'}
        t = self._fut('x\n', b, base_ref='A', head_ref='B')
        self.assertEqual([x.szint for x in t], ['HIBA'])
        self.assertEqual(self._kilepes('x\n', b), 1)

    # --- CRLF, kivetelek (a brief 2. pontja es naplok/F40_zaras.md) ---------

    def test_crlf_tures(self):
        t = self._fut('@CRLF@' + self.JO)
        self.assertEqual([(x.szint, x.sor) for x in t], [('FIGYELMEZTETES', 7)])

    def test_kivetel_rovid_alapnev_barmely_azonos_nevu_fajllal(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy, "| 1 | `SEMA.md` `nincs_ilyen.md` |\n", {'mappa/almappa/mas.py': 'x\n'})
            t = SZ.e27_hivatkozas('A', 'B')
        self.assertEqual(len(t), 1)
        self.assertIn('nincs_ilyen.md', t[0].reszlet)      # SEMA.md (adat/SEMA.md) elfogadott
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy, "| 1 | `mas.py` |\n", {'mappa/almappa/mas.py': 'x\n'})
            self.assertEqual(SZ.e27_hivatkozas('A', 'B'), [])   # mas helyen levo azonos nevu fajl

    def test_kivetel_kiterjesztes_nelkuli_a_b_csak_letezo_elso_taggal_utvonal(self):
        # `szervezet/repo` (nem letezo elso tag): nem fajlutvonal; `adat/nincs` (letezo `adat/`): az
        self.assertEqual(self._fut("| 1 | `szervezet/repo` |\n"), [])
        t = self._fut("| 1 | `adat/nincs` |\n")
        self.assertEqual([x.szint for x in t], ['HIBA'])

    def test_kivetel_url_es_ag_nem_fajlutvonal(self):
        t = self._fut("| 1 | `https://x.y/z` `claude/nyitott-ag` `a/b` |\n")
        self.assertEqual(t, [])

    def test_kivetel_beerkezo_es_konkordancia_briefjei_nem_szamitanak_a_d_agban(self):
        rossz = '---\nfeladat: 9\nolvas: [adat/nincs.md]\n---\n'
        t = self._fut('x\n', {'beerkezo/F09_X_BRIEF.md': rossz, 'konkordancia/F09_Y_BRIEF.md': rossz})
        self.assertEqual(t, [])
        t = self._fut('x\n', {'tema/F09_X_BRIEF.md': rossz})
        self.assertEqual([x.szint for x in t], ['HIBA'])    # mas mappa: ellenorzott

    def test_valodi_repo_nincs_kivetel(self):
        # a repo tenyleges allapota: lefut, minden talalat E27
        t = SZ.e27_hivatkozas()
        self.assertTrue(all(x.szabaly == 'E27' for x in t))


# ---------------------------------------------------------------------------
# E28, E29 (F116 -- naplok/MOTIVUM_FORRAS_ci_terv.md 1. es 2. szakasz)
# ---------------------------------------------------------------------------

_LAP = 'lexikon/ZZTESZT-001_TUDOMANYOS.md'
_VALOS_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def _jegyzek_ir(gy):
    """F217: a lapok listája a generált nézetek jegyzékéből származik (G01: forrással és commitolt lappal bíró,
    nem befagyasztott motívum); a teszt a valós jegyzéket másolja az ideiglenes gyökérbe."""
    with open(os.path.join(_VALOS_ROOT, 'adat', 'generalt_nezetek.tsv'), encoding='utf-8') as f:
        _ir(gy, 'adat/generalt_nezetek.tsv', f.read())


def _ir_nyers(gyoker, relut, tartalom):
    """Mint a _ir, de a sorvegek valtozatlanok (Windowson sem lesz CRLF az LF-bol):
    az E28 a blob bajtjait veti ossze."""
    teljes = os.path.join(gyoker, relut)
    os.makedirs(os.path.dirname(teljes) or gyoker, exist_ok=True)
    with open(teljes, 'w', encoding='utf-8', newline='') as f:
        f.write(tartalom)
    return relut.replace(os.sep, '/')


class _Szigor(object):
    """F217: a commitolt és az újragenerált nézet eltérése csak a gépi commit futásában HIBA
    (`PARDES_GENERALT_SZIGOR=1`); a régi tesztek a szigorú módot nézik."""

    def __init__(self, ertek='1'):
        self.ertek = ertek

    def __enter__(self):
        self.regi = os.environ.get(SZ.GENERALT_SZIGOR_VALTOZO)
        if self.ertek is None:
            os.environ.pop(SZ.GENERALT_SZIGOR_VALTOZO, None)
        else:
            os.environ[SZ.GENERALT_SZIGOR_VALTOZO] = self.ertek

    def __exit__(self, *exc):
        if self.regi is None:
            os.environ.pop(SZ.GENERALT_SZIGOR_VALTOZO, None)
        else:
            os.environ[SZ.GENERALT_SZIGOR_VALTOZO] = self.regi


_MARKER_BLOKK = (
    '<!-- GENERÁLT-KEZDET: general.py --cel naplo#teszt | forrás: x | ts=2026-10-18 -->\n'
    '\nEgy.\nKetto.\n\n<!-- GENERÁLT-VÉGE: naplo#teszt -->'
)


def _hamis_blokkok(cel):
    return [('naplo#teszt', _MARKER_BLOKK)]


class E28Teszt(unittest.TestCase):
    """E28: a generalt nezet bajtra egyezik az ujragenerálttal. A generator-hivas
    (`_e28_general_futtat`), a commitolt blob (`_e28_commitolt`) és a marker-blokkok
    forrása (`_e28_generalt_blokkok`) a teszt idejére helyettesítve: a fixture ideiglenes
    gyökérben áll, az éles repón nem fut generátor."""

    GEN_FEJ = '<!-- GENERÁLT: general.py --cel lexikon | ts=%s -->\n'

    def setUp(self):
        self._szigor = _Szigor('1')
        self._szigor.__enter__()

    def tearDown(self):
        self._szigor.__exit__()

    def _render(self, gy, datum):
        """A "generator": a nezet az adat- es a forrasretegbol (fixture) all elo."""
        adat = open(os.path.join(gy, 'adat', 'elofordulasok.tsv'), encoding='utf-8').read()
        forras = open(os.path.join(gy, 'motivumok', 'ZZTESZT-001.md'), encoding='utf-8').read()
        return (self.GEN_FEJ % datum) + '## 2. Adat\n' + adat + '## 3. Olvasoi\n' + forras

    def _futtat(self, gy, fajlok=('__TELJES__',), marker_celok=(), generator=None):
        def hamis_generator(cel, azonosito, datum, kimenet):
            if generator:
                return generator(cel, azonosito, datum, kimenet)
            ut = os.path.join(kimenet, *_LAP.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'w', encoding='utf-8', newline='') as f:
                f.write(self._render(gy, datum))
            return 0, ''

        def blob(relut):
            try:
                with open(os.path.join(gy, *relut.split('/')), encoding='utf-8', newline='') as f:
                    return f.read()    # nyers: a blob sorvegei is szamitanak
            except OSError:
                return None

        from unittest import mock
        with mock.patch.object(SZ, '_e28_general_futtat', hamis_generator), \
                mock.patch.object(SZ, '_e28_commitolt', blob), \
                mock.patch.object(SZ, 'E28_MARKER_CELOK', tuple(marker_celok)), \
                mock.patch.object(SZ, '_e28_generalt_blokkok', _hamis_blokkok):
            return SZ.e28_generalt_nezet_egyezes(list(fajlok))

    def _fixture(self, gy, elof='ZZTESZT-001\t1Móz 1:1\tkapcsolodas: x\n', forras='Olvasoi bekezdes.\n'):
        _ir(gy, 'adat/elofordulasok.tsv', elof)
        _ir(gy, 'motivumok/ZZTESZT-001.md', forras)
        _jegyzek_ir(gy)
        # a commitolt nezet = a generator kimenete a nezet sajat datumara
        _ir_nyers(gy, _LAP, self._render(gy, '2026-10-01'))

    def test_pozitiv_valtozatlan_forrasbol_generalt_nezet_zold(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            self.assertEqual(self._futtat(gy), [])
            self.assertIn('E28: 1 migrált nézet', SZ.E28_JEGYZETEK)

    def test_pozitiv_marker_blokk_zold(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir_nyers(gy, 'naplo.md', 'kezi sor\n' + _MARKER_BLOKK.replace('ts=2026-10-18', 'ts=2026-09-15') + '\nkezi vege\n')
            self.assertEqual(self._futtat(gy, marker_celok=[('naplo', 'naplo.md')]), [])

    def test_negativ_a_kezzel_irt_szo_piros(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            szoveg = open(os.path.join(gy, _LAP), encoding='utf-8').read()
            _ir_nyers(gy, _LAP, szoveg.replace('Olvasoi bekezdes.', 'Olvasoi KEZZEL bekezdes.'))
            t = self._futtat(gy)
            self.assertEqual(len(t), 1)
            self.assertEqual((t[0].szabaly, t[0].szint, t[0].fajl), ('E28', 'HIBA', _LAP))
            self.assertIn('helyben: python eszkozok/generalt_nezetek.py --ir --id ZZTESZT-001', t[0].reszlet)
            self.assertGreater(t[0].sor, 0)

    def test_negativ_adat_valtozik_a_nezet_nem(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir(gy, 'adat/elofordulasok.tsv', 'ZZTESZT-001\t1Móz 1:1\tkapcsolodas: MODOSITOTT\n')
            t = self._futtat(gy)
            self.assertEqual([x.szabaly for x in t], ['E28'])
            self.assertIn('MODOSITOTT', t[0].reszlet)

    def test_negativ_forras_olvasoi_bekezdese_valtozik_a_nezet_nem(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir(gy, 'motivumok/ZZTESZT-001.md', 'Uj olvasoi bekezdes.\n')
            t = self._futtat(gy)
            self.assertEqual([x.szabaly for x in t], ['E28'])

    def test_negativ_marker_blokk_torzsenek_kezi_atirasa_piros(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            kezi = _MARKER_BLOKK.replace('Ketto.', 'Ketto KEZZEL ATIRVA.')
            _ir_nyers(gy, 'naplo.md', 'kezi sor\n' + kezi + '\n')
            t = self._futtat(gy, marker_celok=[('naplo', 'naplo.md')])
            self.assertEqual(len(t), 1)
            self.assertEqual((t[0].fajl, t[0].szint), ('naplo.md', 'HIBA'))
            self.assertIn('naplo#teszt', t[0].reszlet)
            self.assertIn('python eszkozok/general.py --cel naplo --ir', t[0].reszlet)
            self.assertEqual(t[0].sor, 5)      # a torzs 4. sora = a fajl 5. sora

    def test_negativ_marker_par_hianyzik(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir_nyers(gy, 'naplo.md', 'csak kezi sor\n')
            t = self._futtat(gy, marker_celok=[('naplo', 'naplo.md')])
            self.assertEqual(len(t), 1)
            self.assertIn('hiányzik', t[0].reszlet)

    def test_a_nem_listan_levo_befagyasztott_lap_nem_fut(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            # a befagyasztott lap tartalma eltér mindentől, de nincs a listán
            _ir(gy, 'lexikon/MASIK-001_TUDOMANYOS.md', 'kezzel irt, befagyasztott lap, 【NAPLO: x】\n')
            self.assertEqual(self._futtat(gy), [])

    def test_ures_lista_nulla_nezet(self):
        with _IdeiglenesGyoker() as gy:
            _jegyzek_ir(gy)
            self.assertEqual(self._futtat(gy), [])
            self.assertEqual(SZ.E28_JEGYZETEK, ['E28: 0 migrált nézet'])

    def test_f217_nem_szigoru_modban_az_elteres_jelentes(self):
        with _IdeiglenesGyoker() as gy, _Szigor(None):
            self._fixture(gy)
            _ir(gy, 'adat/elofordulasok.tsv', 'ZZTESZT-001\t1Móz 1:1\tkapcsolodas: MODOSITOTT\n')
            t = self._futtat(gy)
            self.assertEqual([(x.szabaly, x.szint) for x in t], [('E28', 'JELENTES')])
            self.assertTrue(any('JELENTES' in j for j in SZ.E28_JEGYZETEK))

    def test_f217_kiadott_lap_valtozasa_mindig_hiba(self):
        with _IdeiglenesGyoker() as gy, _Szigor(None):
            self._fixture(gy)
            _ir(gy, 'adat/kiadasok.tsv', 'id\tkiadas\tdatum\tvaltozas\tproza_modell\tforras\n'
                                         'ZZTESZT-001\t1\t2026.10.01\tteszt\tmanual\tmanual\n')
            _ir(gy, 'adat/elofordulasok.tsv', 'ZZTESZT-001\t1Móz 1:1\tkapcsolodas: MODOSITOTT\n')
            t = self._futtat(gy)
            self.assertEqual(sorted(x.szint for x in t), ['HIBA', 'JELENTES'])
            self.assertTrue(any('kiadott lap' in x.reszlet and x.szint == 'HIBA' for x in t))

    def test_f217_kiadott_lap_csak_dt_szam_valtozik_nem_hiba(self):
        with _IdeiglenesGyoker() as gy, _Szigor(None):
            self._fixture(gy, elof='ZZTESZT-001\t1Móz 1:1\tkapcsolodas: DT-F12a\n')
            _ir(gy, 'adat/kiadasok.tsv', 'id\tkiadas\tdatum\tvaltozas\tproza_modell\tforras\n'
                                         'ZZTESZT-001\t1\t2026.10.01\tteszt\tmanual\tmanual\n')
            _ir(gy, 'adat/elofordulasok.tsv', 'ZZTESZT-001\t1Móz 1:1\tkapcsolodas: DT812\n')
            t = self._futtat(gy)
            self.assertEqual([x.szint for x in t], ['JELENTES'])

    def test_nem_indul_erintetlen_fajlokkal(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir_nyers(gy, _LAP, 'tetszoleges, a generatortol eltero tartalom\n')
            self.assertEqual(self._futtat(gy, fajlok=['README.md']), [])
            self.assertIn('nem futott', SZ.E28_JEGYZETEK[0])

    def test_indul_adat_tsv_valtozassal(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir_nyers(gy, _LAP, 'tetszoleges, GENERÁLT ts=2026-10-01 jelolovel, de mas tartalom\n')
            self.assertEqual(len(self._futtat(gy, fajlok=['adat/jeloltek.tsv'])), 1)

    def test_negativ_generalt_jelolo_nelkuli_nezet(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir_nyers(gy, _LAP, 'kezi fajl jelolo nelkul\n')
            t = self._futtat(gy)
            self.assertEqual(len(t), 1)
            self.assertIn('nincs GENERÁLT jelölő', t[0].reszlet)

    # B4: a helyben frissítő út (--ir) == a nulláról generálás

    def _futtat_helyben(self, gy, helyben_torzs):
        """A hamis generátor új fájlnál a _render kimenetét írja; meglévő fájlnál
        (a helyben frissítő út) a `helyben_torzs(meglevo_bajtok, render)` kimenetét."""
        latott = []

        def hamis_generator(cel, azonosito, datum, kimenet):
            ut = os.path.join(kimenet, *_LAP.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            uj = self._render(gy, datum)
            if os.path.exists(ut):
                with open(ut, 'rb') as f:
                    meglevo = f.read()
                latott.append(meglevo)
                uj = helyben_torzs(meglevo, uj)
            with open(ut, 'w', encoding='utf-8', newline='') as f:
                f.write(uj)
            return 0, ''

        return self._futtat(gy, generator=hamis_generator), latott

    def test_helyben_ag_crlf_bemenetet_kap_es_egyezo_kimenet_zold(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            t, latott = self._futtat_helyben(gy, lambda meglevo, uj: uj)
            self.assertEqual(t, [])
            self.assertEqual(len(latott), 1)
            self.assertIn(b'\r\n', latott[0])
            self.assertNotIn(b'\n', latott[0].replace(b'\r\n', b''))

    def test_negativ_helyben_ket_ures_sorral_tobb_piros(self):
        # a TEREMT-002 esete: a --ir két üres sort tett a res_labjegyzet blokk elé
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            t, _ = self._futtat_helyben(gy, lambda meglevo, uj: uj.replace('## 3.', '\n\n## 3.'))
            self.assertEqual([x.szabaly for x in t], ['E28'])
            self.assertIn('helyben frissítő út', t[0].reszlet)
            self.assertIn('nem a lapon', t[0].reszlet)
            self.assertGreater(t[0].sor, 1)

    def test_negativ_helyben_crlf_kimenet_piros(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            t, _ = self._futtat_helyben(gy, lambda meglevo, uj: meglevo.decode('utf-8'))
            self.assertEqual([x.szabaly for x in t], ['E28'])
            self.assertIn('helyben frissítő út', t[0].reszlet)

    def test_kimeneti_ut_kiirasa_mas_meghajton_nem_bukik(self):
        # a munkakönyvtár D:-n, az E28 ideiglenes --kimenet-e a C:-n: a relpath ValueError-t dob
        from unittest import mock
        G = SZ._general_modul()
        tmp = os.path.join(tempfile.gettempdir(), 'e28_x', 'lexikon', 'ZZTESZT-001_TUDOMANYOS.md')

        def mas_meghajto(ut, start=None):
            raise ValueError("path is on mount 'C:', start on mount 'D:'")

        with mock.patch.object(G.os.path, 'relpath', mas_meghajto):
            self.assertEqual(G.kiirt_ut(tmp), os.path.abspath(tmp))
        self.assertEqual(G.kiirt_ut(os.path.join(G.ROOT, 'lexikon', 'x.md')),
                         os.path.join('lexikon', 'x.md'))

    def test_negativ_crlf_blob_lf_generalt_kimenettel_piros(self):
        # CI-terv 1. szakasz 3. pont: a sorvegnek is egyeznie kell (nincs normalizalas)
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir_nyers(gy, _LAP, self._render(gy, '2026-10-01').replace('\n', '\r\n'))
            t = self._futtat(gy)
            self.assertEqual([x.szabaly for x in t], ['E28'])
            self.assertEqual(t[0].sor, 1)
            self.assertIn('\\r', t[0].reszlet)     # a repr-ben latszik a CR

    def test_negativ_crlf_marker_blokk_piros(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir_nyers(gy, 'naplo.md', ('kezi\n' + _MARKER_BLOKK + '\n').replace('\n', '\r\n'))
            t = self._futtat(gy, marker_celok=[('naplo', 'naplo.md')])
            self.assertEqual(len(t), 1)
            self.assertEqual(t[0].szint, 'HIBA')

    def test_negativ_nyito_marker_zaro_nelkul_hibatalalat_nem_kivetel(self):
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            _ir_nyers(gy, 'naplo.md', 'kezi\n<!-- GENERÁLT-KEZDET: general.py --cel naplo#teszt | forrás: x | ts=2026-09-15 -->\ntorzs\n')
            t = self._futtat(gy, marker_celok=[('naplo', 'naplo.md')])
            self.assertEqual(len(t), 1)
            self.assertEqual((t[0].szabaly, t[0].szint, t[0].fajl), ('E28', 'HIBA', 'naplo.md'))
            self.assertIn('naplo#teszt', t[0].reszlet)
            self.assertIn('záró pár nélkül', t[0].reszlet)
            self.assertIn('python eszkozok/general.py --cel naplo --ir', t[0].reszlet)

    def test_valodi_blob_ag_nyers_bajtokat_ad_nem_mockolt_commitolt(self):
        # A `_e28_commitolt` NINCS mockolva: a `git show` kimenetet a subprocess.run
        # helyettesiti CRLF-es bajtokkal (commitolt CRLF-blob). A blob-agnak meg kell
        # orznie a CR-t, es az E28 piros (a generalt kimenet LF-es).
        from unittest import mock
        with _IdeiglenesGyoker() as gy:
            self._fixture(gy)
            crlf_blob = self._render(gy, '2026-10-01').replace('\n', '\r\n').encode('utf-8')
            hivasok = []

            def hamis_run(args, **kw):
                hivasok.append(args)
                self.assertEqual(args[:2], ['git', 'show'])
                return subprocess.CompletedProcess(args, 0, stdout=crlf_blob, stderr=b'')

            def hamis_generator(cel, azonosito, datum, kimenet):
                ut = os.path.join(kimenet, *_LAP.split('/'))
                os.makedirs(os.path.dirname(ut), exist_ok=True)
                with open(ut, 'w', encoding='utf-8', newline='') as f:
                    f.write(self._render(gy, datum))
                return 0, ''

            with mock.patch.object(SZ.subprocess, 'run', hamis_run):
                self.assertEqual(SZ._e28_commitolt(_LAP), crlf_blob.decode('utf-8'))
                self.assertIn('\r\n', SZ._e28_commitolt(_LAP))
                with mock.patch.object(SZ, '_e28_general_futtat', hamis_generator), \
                        mock.patch.object(SZ, 'E28_MARKER_CELOK', ()):
                    t = SZ.e28_generalt_nezet_egyezes(['__TELJES__'])
            self.assertTrue(hivasok)
            self.assertEqual([x.szabaly for x in t], ['E28'])
            self.assertIn('\\r', t[0].reszlet)

    def test_munkafa_tartalek_lf_es_jelzi_hogy_nem_blob(self):
        with _IdeiglenesGyoker() as gy:
            _ir_nyers(gy, 'x.md', 'a\r\nb\r\n')
            del SZ.E28_JEGYZETEK[:]
            self.assertEqual(SZ._e28_commitolt('x.md'), 'a\nb\n')
            self.assertTrue(any('nem blob-összevetés' in j for j in SZ.E28_JEGYZETEK))

    def test_szint_fajlszintu_hiba(self):
        self.assertEqual(SZ.SZINT['E28'], 'HIBA')
        self.assertIn('E28', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E28', SZ.SZABALYOK_FUGGVENYEI)


class E29Teszt(unittest.TestCase):
    """E29: a kiadhato kimenetben nulla `belso` jeloles es nulla 【NAPLO."""

    def _fut(self, tartalom, extra=None):
        with _IdeiglenesGyoker() as gy:
            _jegyzek_ir(gy)
            _ir(gy, 'motivumok/ZZTESZT-001.md', 'forras\n')
            _ir(gy, _LAP, tartalom)
            for relut, szoveg in (extra or {}).items():
                _ir(gy, relut, szoveg)
            return SZ.e29_kiadhato_kimenet_tisztasaga(['__TELJES__'])

    def test_pozitiv_apparatus_nezet_naplo_nelkul_zold(self):
        self.assertEqual(self._fut('# Lap\n\nApparatus szoveg, proveniencia: scope=x.\n'), [])

    def test_negativ_naplo_a_lapon_piros(self):
        t = self._fut('# Lap\n\nSzoveg 【NAPLO: folyamat-nyom】\n')
        self.assertEqual([(x.szabaly, x.szint, x.fajl, x.sor) for x in t], [('E29', 'HIBA', _LAP, 3)])
        self.assertIn('【NAPLO', t[0].reszlet)

    def test_negativ_naplo_kodkeritesen_belul_is(self):
        t = self._fut('```\n【NAPLO: kodblokkban】\n```\n')
        self.assertEqual(len(t), 1)
        self.assertEqual(t[0].sor, 2)

    def test_negativ_belso_szintjelolo_piros(self):
        t = self._fut('# Lap\n<!-- SZINT-KEZDET: belso -->\nbelso\n<!-- SZINT-VÉGE: belso -->\n')
        self.assertEqual([x.sor for x in t], [2, 4])

    def test_negativ_inaktiv_jelolo_piros(self):
        t = self._fut('# Lap\n<!-- INAKTÍV: nincs adat -->\n')
        self.assertEqual(len(t), 1)
        self.assertIn('INAKTÍV:', t[0].reszlet)

    def test_apparatus_melysegben_a_proveniencia_nem_piros(self):
        # F217: a jegyzékből származó lap mélysége `apparatus` (az `olvasoi` mélységű nézet nincs a listán)
        sor = '# Lap\nAllitas. proveniencia: scope=x | forras=y | ts=z\n<!-- RÉS-KEZDET: kivonat -->\n'
        self.assertEqual(self._fut(sor), [])

    def test_a_motivumok_forras_nem_hatokor(self):
        # a forrasban a 【NAPLO kotelezo hely; a lista csak a lexikon-lapot nevezi meg
        t = self._fut('# tiszta lap\n', extra={'motivumok/ZZTESZT-001.md': '【NAPLO: forrasban szabad】\n'})
        self.assertEqual(t, [])

    def test_befagyasztott_lap_is_a_hatokorben(self):
        # F217: az E29 a befagyasztott (kiadott) lapot is nézi; a törzscikkes, régi szerkezetű lap nincs benne
        t = self._fut('# Lap\n【NAPLO: x】\n', extra={'adat/lap_befagyasztas.tsv':
                                                     'id\tok\tdontes\tdatum\nZZTESZT-001\tteszt\tteszt\t2026-11-15\n'})
        self.assertEqual(len(t), 1)
        t = self._fut('# Lap\n【NAPLO: x】\n', extra={'lexikon/ZZTESZT-001_TORZSCIKK.md': '# régi törzscikk\n'})
        self.assertEqual(t, [])

    def test_ures_lista_nulla_talalat(self):
        with _IdeiglenesGyoker() as gy:
            _jegyzek_ir(gy)
            self.assertEqual(SZ.e29_kiadhato_kimenet_tisztasaga(['__TELJES__']), [])

    def test_szint_fajlszintu_hiba(self):
        self.assertEqual(SZ.SZINT['E29'], 'HIBA')
        self.assertIn('E29', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E29', SZ.SZABALYOK_FUGGVENYEI)


class TestE30(unittest.TestCase):
    """F112: ekezet nelkul irt magyar szo a commit-uzenetben (DT-F112a: FIGYELMEZTETES)."""

    SZOTAR = {'ket': 'két', 'javitas': 'javítás', 'konyv': 'könyv', 'meg': 'még',
              'allapot': 'állapot', 'forras': 'forrás', 'fuggetlen': 'független'}
    KIZ = {'meg': 'ketertelmu', 'allapot': 'mezonev'}

    def _j(self, uzenet):
        return [a for a, _ in SZ.e30_jeloltek(uzenet, self.SZOTAR, self.KIZ)]

    def test_ekezetlen_szo_jelol(self):
        self.assertEqual(self._j('F1.1: ket javitas'), ['ket', 'javitas'])
        self.assertEqual(SZ.e30_jeloltek('a konyv', self.SZOTAR, self.KIZ), [('konyv', 'könyv')])

    def test_mezonev_nem_jelol(self):
        self.assertEqual(self._j('brief fejlec: allapot: fut'), [])

    def test_ketertelmu_par_nem_jelol(self):
        self.assertEqual(self._j('meg nem kesz'), [])

    def test_kodreszben_allo_szo_nem_jelol(self):
        self.assertEqual(self._j('a `ket` mezo'), [])

    def test_fajlut_azonosito_coauthored_nem_jelol(self):
        self.assertEqual(self._j('naplok/ket_javitas.md frissitve'), [])
        self.assertEqual(self._j('lásd F112_ket_BRIEF.md és ISTENTISZT-001'), [])
        self.assertEqual(self._j('szöveg\n\nCo-Authored-By: Ket Konyv <a@b>'), [])
        self.assertEqual(self._j('forras=manual'), [])

    def test_ekezetes_alak_nem_jelol(self):
        self.assertEqual(self._j('két javítás'), [])

    def test_gepi_commit_kimarad(self):
        self.assertEqual(self._j('szamkiosztas: DT-F1a -> DT1 ket konyv'), [])

    def test_push_esemenynel_nem_fut(self):
        self.assertEqual(SZ.e30_ascii_commit('a', 'b', 'ket konyv javitas', 'push'), [])

    def test_szint_fajlszintu_figyelmeztetes(self):
        self.assertEqual(SZ.SZINT['E30'], 'FIGYELMEZTETES')
        self.assertIn('E30', SZ.FAJLSZINTU_SZABALYOK)

    def test_kizaras_tsv_minden_soranak_van_oka_es_forrasa(self):
        with open(SZ.E30_ALAKOK_TSV, encoding='utf-8') as f:
            sorok = [s for s in f.read().split('\n')[1:] if s.strip()]
        for s in sorok:
            m = s.split('\t')
            self.assertEqual(len(m), 3, s)
            self.assertIn(m[1], ('mezonev', 'ertekkeszlet', 'ketertelmu', 'rovidites'), s)
            self.assertTrue(m[2].strip(), s)


# ---------------------------------------------------------------------------
# E31 (#11 S2, DT250): a `forras_tanulmany` letezo, reponbeli fajlra mutat
# ---------------------------------------------------------------------------

_E31_FEJ = '# fejlec\nid\tigehely\tfelmerult_tanulmany\tforras_tanulmany\n'


class E31Teszt(unittest.TestCase):
    """E31: nem ures `forras_tanulmany` csak letezo, reponbeli fajlra mutathat;
    az ures ertek nem jelez."""

    def _fut(self, *ertekek, fajlok=('genezis/1Moz_3v7-24_bovitett.md',)):
        with _IdeiglenesGyoker() as gy:
            for relut in fajlok:
                _ir(gy, relut, '# tanulmany\n')
            sorok = ''.join('PROBA-001\t1Móz 3:%d\tx\t%s\n' % (i + 1, e) for i, e in enumerate(ertekek))
            _ir(gy, 'adat/elofordulasok.tsv', _E31_FEJ + sorok)
            return SZ.e31_forras_tanulmany_letezik(['__TELJES__'])

    def test_pozitiv_letezo_fajl_es_ures_ertek_zold(self):
        self.assertEqual(self._fut('genezis/1Moz_3v7-24_bovitett.md', ''), [])

    def test_pozitiv_csak_ures_ertekek_zold(self):
        self.assertEqual(self._fut('', '', fajlok=()), [])

    def test_negativ_nem_letezo_fajl_hiba(self):
        t = self._fut('genezis/1Moz_3v7-24_bovitett.md', 'genezis/nincs_ilyen.md')
        self.assertEqual([(x.szabaly, x.szint, x.fajl, x.sor) for x in t],
                         [('E31', 'HIBA', 'adat/elofordulasok.tsv', 4)])
        self.assertIn('nem létező fájl', t[0].reszlet)

    def test_negativ_csak_fajlnev_ut_nelkul_hiba(self):
        t = self._fut('1Moz_3v7-24_bovitett.md')
        self.assertEqual(len(t), 1)
        self.assertIn('nem létező fájl', t[0].reszlet)

    def test_negativ_kis_nagybetu_elteres_hiba(self):
        t = self._fut('Genezis/1Moz_3v7-24_bovitett.md')
        self.assertEqual(len(t), 1)
        self.assertIn('nem létező fájl', t[0].reszlet)

    def test_negativ_konyvtar_hiba(self):
        t = self._fut('genezis')
        self.assertEqual(len(t), 1)
        self.assertIn('könyvtár', t[0].reszlet)

    def test_negativ_reponbeliseg_es_alak(self):
        rossz = ['./genezis/1Moz_3v7-24_bovitett.md', 'genezis/../genezis/1Moz_3v7-24_bovitett.md',
                 '../kivul.md', '/genezis/1Moz_3v7-24_bovitett.md', 'C:/genezis/x.md',
                 'genezis\\1Moz_3v7-24_bovitett.md', ' genezis/1Moz_3v7-24_bovitett.md',
                 'genezis//1Moz_3v7-24_bovitett.md']
        t = self._fut(*rossz)
        self.assertEqual([x.sor for x in t], list(range(3, 3 + len(rossz))))
        self.assertTrue(all(x.szint == 'HIBA' for x in t))

    def test_tabla_nelkul_nulla_talalat(self):
        with _IdeiglenesGyoker():
            self.assertEqual(SZ.e31_forras_tanulmany_letezik(['__TELJES__']), [])

    def test_oszlop_nelkuli_tabla_nem_jelez(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/elofordulasok.tsv', '# fejlec\nid\tigehely\nPROBA-001\t1Móz 3:1\n')
            self.assertEqual(SZ.e31_forras_tanulmany_letezik(['__TELJES__']), [])

    def test_szint_fajlszintu_hiba(self):
        self.assertEqual(SZ.SZINT['E31'], 'HIBA')
        self.assertIn('E31', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E31', SZ.SZABALYOK_FUGGVENYEI)

    def test_eles_tabla_zold(self):
        # a repo mai tablaja (az S2.4 19 athozott sora) az E31-en zold
        self.assertEqual(SZ.e31_forras_tanulmany_letezik(['__TELJES__']), [])


# ---------------------------------------------------------------------------
# E32 (#141, DT370): kiosztott helyorzo egy kimeneti string-literalban
# ---------------------------------------------------------------------------

class E32Teszt(unittest.TestCase):
    """E32: a szamkiosztas mar kiosztott helyorzoja a string-literalban jelez;
    megjegyzesben, docstringben, kihagy-jelolt soron es tesztfajlban nem."""

    KIOSZTOTT = {'DT-F127b': 'DT277'}

    def _fut(self, forras, relut='eszkozok/proba_kimenet.py', kiosztott=None, varo=None):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, relut, forras)
            eredeti, eredeti_varo = SZ._e32_kiosztasok, SZ._e32_kiosztasra_varo
            SZ._e32_kiosztasok = lambda: dict(self.KIOSZTOTT if kiosztott is None else kiosztott)
            SZ._e32_kiosztasra_varo = lambda: dict(varo or {})
            try:
                return SZ.e32_kiosztott_helyorzo_literalban([relut])
            finally:
                SZ._e32_kiosztasok, SZ._e32_kiosztasra_varo = eredeti, eredeti_varo

    def test_pozitiv_visszairt_kiosztott_helyorzo_a_literalban(self):
        t = self._fut('x = 1\nprint("lásd DT-F127b döntés")\n')
        self.assertEqual([(x.szabaly, x.szint, x.fajl, x.sor) for x in t],
                         [('E32', 'HIBA', 'eszkozok/proba_kimenet.py', 2)])
        self.assertIn('DT-F127b', t[0].reszlet)
        self.assertIn('DT277', t[0].reszlet)

    def test_pozitiv_tobbsoros_literal_pontos_sora(self):
        t = self._fut('S = """elso\nmasodik DT-F127b\nharmadik"""\n')
        self.assertEqual([x.sor for x in t], [2])

    def test_pozitiv_osszefuzott_tobbsoros_literal_tenyleges_sora(self):
        # implicit string-osszefuzes: egyetlen Constant, lineno = elso sor
        forras = ('x = 1\nS = ("elso sor "\n     "masodik DT-F127b "\n     "harmadik DT-F127b")\n')
        t = self._fut(forras)
        self.assertEqual([x.sor for x in t], [3, 4])

    def test_pozitiv_nem_ascii_osszefuzott_tobbsoros_literal(self):
        # az ast bajt-, a tokenize karakter-offszetet ad: nem-ASCII elotag nem ejtheti ki a tokent
        forras = ("print('Hiányzó', ('… DT-F127b '\n"
                  "                 'második sor … DT-F127b'))\n")
        self.assertEqual([x.sor for x in self._fut(forras)], [1, 2])

    def test_pozitiv_osszefuzott_literal_harmadik_soron(self):
        forras = 'print("a "\n      "b "\n      "c DT-F127b")\n'
        self.assertEqual([x.sor for x in self._fut(forras)], [3])

    def test_negativ_osszefuzott_literal_kihagy_a_tenyleges_soron(self):
        forras = ('S = ("elso "\n     "DT-F127b "  # e32-kihagy: torteneti\n     "vege")\n')
        self.assertEqual(self._fut(forras), [])

    def test_pozitiv_osszefuzott_literal_kihagy_mas_soron_nem_vedi(self):
        # a kihagy-jeloles az elso soron van, a helyorzo a masodikon
        forras = ('S = ("elso "  # e32-kihagy\n     "DT-F127b "\n     "vege")\n')
        self.assertEqual([x.sor for x in self._fut(forras)], [2])

    def test_pozitiv_fstring_literal_resze(self):
        t = self._fut('n = 3\nprint(f"{n} db, DT-F127b szerint")\n')
        self.assertEqual([x.sor for x in t], [2])

    def test_negativ_megjegyzes_nem_jelez(self):
        self.assertEqual(self._fut('# DT-F127b a megjegyzésben\nx = 1  # N-F127b\n', kiosztott={'DT-F127b': 'DT277', 'N-F127b': 'N5'}), [])

    def test_negativ_docstring_nem_jelez(self):
        forras = ('"""Modul DT-F127b.\n"""\n\n\ndef f():\n    """Függvény DT-F127b."""\n    return 1\n\n\n'
                  'class C:\n    "osztály DT-F127b"\n')
        self.assertEqual(self._fut(forras), [])

    def test_negativ_nem_kiosztott_helyorzo_nem_jelez(self):
        self.assertEqual(self._fut('print("DT-F999z")\n'), [])

    def test_pozitiv_kiosztasra_varo_helyorzo_pr_modban(self):
        # F123.LAPJAVIT.5: a merge-kor kiosztando helyorzo mar a PR-en bukik (a #621 esete)
        t = self._fut('cim = "31. szabaly (DT-F174a)"\n', kiosztott={}, varo={'DT-F174a': 'DT597'})
        self.assertEqual([(x.szabaly, x.szint, x.sor) for x in t], [('E32', 'HIBA', 1)])
        self.assertIn('DT-F174a', t[0].reszlet)
        self.assertIn('DT597', t[0].reszlet)
        self.assertIn('számfüggetlen', t[0].reszlet)

    def test_negativ_kiosztasra_varo_megjegyzesben_es_docstringben(self):
        forras = '"""Modul DT-F174a."""\nx = 1  # DT-F174a\n'
        self.assertEqual(self._fut(forras, kiosztott={}, varo={'DT-F174a': 'DT597'}), [])

    def test_negativ_kiosztasra_varo_kihagy_jelolessel(self):
        self.assertEqual(self._fut('print("DT-F174a")  # e32-kihagy\n', kiosztott={},
                                   varo={'DT-F174a': 'DT597'}), [])

    def test_teljes_mod_a_varo_helyorzot_nem_nezi(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'eszkozok/k.py', 'print("DT-F174a")\n')
            eredeti, eredeti_varo = SZ._e32_kiosztasok, SZ._e32_kiosztasra_varo
            SZ._e32_kiosztasok = lambda: {}
            SZ._e32_kiosztasra_varo = lambda: {'DT-F174a': 'DT597'}
            try:
                self.assertEqual(SZ.e32_kiosztott_helyorzo_literalban(['__TELJES__']), [])
            finally:
                SZ._e32_kiosztasok, SZ._e32_kiosztasra_varo = eredeti, eredeti_varo

    def test_kiosztasra_varo_az_ag_uj_fajljaibol(self):
        # valodi (ideiglenes) gyoker: a dontesek/uj/ helyorzoje varo, az oroklott nem;
        # a szimulacio lemezre nem ir (a kis fajl megmarad, a DONTESEK.md valtozatlan)
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'DONTESEK.md', '| DT5 | #5 | k |\n| DT-F42a | #42 | k |\n')
            _ir(gy, 'eszkozok/szamkiosztas_oroklott.txt', 'DT-F42a\n')
            _ir(gy, 'dontesek/uj/ag.md', '| DT-F174a | #174 | k |\n')
            self.assertEqual(SZ._e32_kiosztasra_varo(), {'DT-F174a': 'DT6'})
            self.assertTrue(os.path.exists(os.path.join(gy, 'dontesek', 'uj', 'ag.md')))
            with open(os.path.join(gy, 'DONTESEK.md'), encoding='utf-8') as f:
                self.assertNotIn('DT-F174a', f.read())

    def test_negativ_kiosztott_szam_nem_jelez(self):
        self.assertEqual(self._fut('print("DT277")\n'), [])

    def test_negativ_kihagy_jeloles_a_soron(self):
        self.assertEqual(self._fut('print("DT-F127b")  # e32-kihagy: történeti\n'), [])
        self.assertEqual(self._fut('print("DT-F127b")  # szamkiosztas-kihagy\n'), [])

    def test_negativ_tesztfajl_es_szabalyfajl_kizart(self):
        for relut in ('eszkozok/teszt_proba.py', 'eszkozok/ellenorzes/tesztek/test_x.py',
                      'eszkozok/szamkiosztas.py', 'eszkozok/ellenorzes/szabalyok.py'):
            self.assertEqual(self._fut('print("DT-F127b")\n', relut=relut), [], relut)

    def test_negativ_nem_eszkozok_py_nem_jelez(self):
        self.assertEqual(self._fut('print("DT-F127b")\n', relut='masik/proba.py'), [])

    def test_negativ_szintaktikai_hibas_fajl_nem_omlik(self):
        self.assertEqual(self._fut('def (:\n'), [])

    def test_teljes_mod_bejarja_az_eszkozok_fat(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'eszkozok/al/mappa/k.py', 'print("DT-F127b")\n')
            eredeti = SZ._e32_kiosztasok
            SZ._e32_kiosztasok = lambda: dict(self.KIOSZTOTT)
            try:
                t = SZ.e32_kiosztott_helyorzo_literalban(['__TELJES__'])
            finally:
                SZ._e32_kiosztasok = eredeti
            self.assertEqual([(x.fajl, x.sor) for x in t], [('eszkozok/al/mappa/k.py', 1)])

    def test_kiosztasok_a_szamkiosztas_commitokbol(self):
        # valodi (ideiglenes) git-repo: a `szamkiosztas:` commit uzenetebol
        # kiolvasott hozzarendeles; a ma is definialt helyorzo nem kiosztott
        with _IdeiglenesGyoker() as gy:
            def git(*a):
                subprocess.check_call(('git', '-c', 'user.name=t', '-c', 'user.email=t@t') + a,
                                      cwd=gy, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            git('init', '-q')
            _ir(gy, 'DONTESEK.md', '| DT-F7q | #7 | kerdes |\n')
            git('add', '-A')
            git('commit', '-q', '-m', 'F1: alap')
            uz = _ir(gy, 'uzenet.txt', 'szamkiosztas: DT-F127b \u2192 DT277, DT-F7q \u2192 DT278\n')
            git('commit', '-q', '--allow-empty', '-F', 'uzenet.txt')
            self.assertEqual(SZ._e32_kiosztasok(), {'DT-F127b': 'DT277'})

    def test_szint_d8_jelentes_a_regi_soron(self):
        # nem fajlszintu: a futtat.py D8-cal csak a diff-ben hozzaadott soron HIBA
        self.assertEqual(SZ.SZINT['E32'], 'HIBA')
        self.assertNotIn('E32', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E32', SZ.HATOKOR_SZABALYOK)
        self.assertIn('E32', SZ.SZABALYOK_FUGGVENYEI)

    def test_eles_repo_csak_a_tesztek_kivul_jelez_es_fut(self):
        # a mai repon a szabaly lefut es a kizart fajlokat nem jelzi
        t = SZ.e32_kiosztott_helyorzo_literalban(['__TELJES__'])
        self.assertTrue(all(not SZ._e32_kizart(x.fajl) for x in t))


# ---------------------------------------------------------------------------
# E33 (#149, DT-F149a): az uj/modositott tanulmany bekerul-e a tanulmany-regiszterbe
# ---------------------------------------------------------------------------

class E33Teszt(unittest.TestCase):
    """E33: nev- vagy cimsor-hiba, tartomany-eltérés -> FIGYELMEZTETES a PR-ban; a rendes tanulmany nem jelez."""

    REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

    def _fut(self, fajlok):
        with _IdeiglenesGyoker() as gy:
            os.makedirs(os.path.join(gy, 'konkordancia'))
            for n in ('Karoli_1908.tsv', 'Konyv_normalizalo_tabla.tsv'):
                shutil.copy(os.path.join(self.REPO, 'konkordancia', n), os.path.join(gy, 'konkordancia', n))
            for rel, szoveg in fajlok.items():
                _ir(gy, rel, szoveg)
            return SZ.e33_tanulmany_regiszterbe_kerul(sorted(fajlok))

    def test_rendes_tanulmany_nem_jelez(self):
        self.assertEqual(self._fut({'genezis/1Moz_14v18-20_bovitett.md': '# 1Mózes 14:18–20 — x\n\n## 1. A\nszöveg\n'}), [])

    def test_eltero_cimsor_jelez(self):
        t = self._fut({'genezis/1Moz_14v18-20_bovitett.md': '# 1Mózes 14:18–21 — x\n\n## 1. A\nszöveg\n'})
        self.assertEqual([(x.szabaly, x.szint, x.fajl) for x in t], [('E33', 'FIGYELMEZTETES', 'genezis/1Moz_14v18-20_bovitett.md')])
        self.assertIn('nem egyezik', t[0].reszlet)

    def test_ertelmezhetetlen_cimsor_jelez(self):
        t = self._fut({'ujszovetseg/Rom_8v10_bovitett.md': '# Valami cím\n\nszöveg\n'})
        self.assertEqual(len(t), 1)
        self.assertIn('nem értelmezhető', t[0].reszlet)

    def test_rossz_fajlnev_vegzodes_jelez(self):
        t = self._fut({'genezis/1Moz_17_bovit.md': '# 1Mózes 17 — x\n'})
        self.assertEqual(len(t), 1)
        self.assertIn('_bovitett.md', t[0].reszlet)

    def test_nem_tanulmany_es_tematikus_nev(self):
        self.assertEqual(self._fut({'genezis/Konnyu_ellenorzes_1-16_osszesito.md': 'x\n', 'tematikus_lezart/Rafaim_tematikus.md': 'x\n'}), [])
        t = self._fut({'tematikus_lezart/Valami.md': 'x\n'})
        self.assertEqual(len(t), 1)

    def test_szint_jelentes_nem_buktat(self):
        self.assertEqual(SZ.SZINT['E33'], 'FIGYELMEZTETES')
        self.assertIn('E33', SZ.FAJLSZINTU_SZABALYOK)

    def test_eles_repo_minden_tanulmany_bekerul(self):
        self.assertEqual(SZ.e33_tanulmany_regiszterbe_kerul(['__TELJES__']), [])


# ---------------------------------------------------------------------------
# E34 (#166, DT-F166a): Karoli-idezet az adatban
# ---------------------------------------------------------------------------

_E34_FEJ = '# fejlec\nid\tigehely\tkapcsolodas\n'
_E34_KAROLI = ('Igehely\tKároli-szöveg (teljes vers)\n'
               'Ézs 52:6\tAzért megismeri az én népem az én nevemet.\n'
               'Ézs 52:7\tMely szépek a hegyeken az örömhírhozónak lábai!\n'
               '1Móz 7:11\tFelfakadának a nagy mélység minden forrásai.\n')
# HAMART-001 Ézs 24:5-6 `kapcsolodas` mondata (megnevezett helyű idézettel)
_E34_EZS_24 = ('Ézsaiás a földről mondja: „A föld megfertőztetett lakosai alatt”, és „Ezért átok emészti meg a földe'
               't”. A föld, az átok és a lakók hármasa az 1Móz 3:17 szerkezete, de a héberben itt az átok más szava '
               '(álá) áll; a hely ezért tematikus, nem lexikai kapcsolatként tartozik ide. A vers az örök szövetség '
               'megszegéséről szól, mégis ide tartozik: az átok a földet és lakóit éri. Az „örök szövetség” kifejezé'
               's (berít ólám) az özönvíz után is áll, ott minden élőlényre szól (1Móz 9:16), és a fejezet az özönví'
               'z képével folytatódik: „az egek csatornái megnyílnak” (Ézs 24:18; vö. 1Móz 7:11). Hogy Ézsaiás melyi'
               'k szövetségre gondol, azt a szöveg nem mondja meg.')


class E34Teszt(unittest.TestCase):
    """E34: a `kapcsolodas` idezojeles reszlete a Karoli-vers szovege, vagy „saját fordítás” jelolt."""

    def _fut(self, kapcsolodas, id_='PROBA-001', kiadott=False, igehely='Ézs 52:6'):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'konkordancia/Karoli_1908.tsv', _E34_KAROLI)
            _ir(gy, 'adat/elofordulasok.tsv', _E34_FEJ + '%s\t%s\t%s\n' % (id_, igehely, kapcsolodas))
            if kiadott:
                _ir(gy, 'adat/kiadasok.tsv', '# fejlec\nid\tkiadas\n%s\t1\n' % id_)
            return SZ.e34_karoli_idezet(['__TELJES__'])

    def test_pozitiv_egyezo_idezet_zold(self):
        self.assertEqual(self._fut('„megismeri az én népem az én nevemet” — a név ismerete'), [])

    def test_pozitiv_modernizalt_helyesiras_es_irasjel_zold(self):
        self.assertEqual(self._fut('"Azért megismeri az en nepem az én nevemet!" — a név'), [])

    def test_pozitiv_tartomany_es_kihagyas_zold(self):
        self.assertEqual(self._fut('„megismeri az én népem... mely szépek a hegyeken” — két vers', igehely='Ézs 52:6-7'), [])

    def test_negativ_eltero_szo_kihirdetem_tipus(self):
        # az ISTENTISZT-001 A1-A5 tipusa: mas igealak a Karoli szava helyett
        t = self._fut('„kihirdetem az én nevemet az én népemnek” — a névhirdetés', kiadott=True)
        self.assertEqual([(x.szabaly, x.szint, x.sor) for x in t], [('E34', 'HIBA', 3)])
        self.assertIn('PROBA-001 | Ézs 52:6', t[0].reszlet)

    def test_negativ_ki_nem_adott_motivumon_figyelmeztetes(self):
        t = self._fut('„kihirdetem az én nevemet az én népemnek” — a névhirdetés')
        self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES'])

    def test_pozitiv_sajat_forditas_jelolessel_zold(self):
        self.assertEqual(self._fut('„kihirdetem az én nevemet az én népemnek” (saját fordítás) — a névhirdetés'), [])

    def test_pozitiv_idezojel_nelkuli_szoveg_zold(self):
        self.assertEqual(self._fut('kihirdetem az én nevemet az én népemnek — a névhirdetés'), [])

    def test_pozitiv_rovid_idezet_es_glossza_zold(self):
        self.assertEqual(self._fut('a kifejezés „kihirdet”, és a „nevet” szó'), [])
        self.assertEqual(self._fut('héber szó („kihirdetem az én nevemet az én népemnek”) glosszája'), [])

    def test_pozitiv_megnevezett_vers_idezete_zold(self):
        self.assertEqual(self._fut('„mely szépek a hegyeken” (Ézs 52:7; vö. 1Móz 7:11)', kiadott=True), [])
        # a sor saját verse hiányzik a Károliból: a megnevezett helyű idézet akkor is mérendő
        t = self._fut('„kihirdetem az én nevemet” (Ézs 52:7)', igehely='Ézs 99:1')
        self.assertEqual(len(t), 1)

    def test_negativ_megnevezett_verssel_nem_egyezo_idezet(self):
        t = self._fut('„kihirdetem az én nevemet” (Ézs 52:7)', kiadott=True)
        self.assertEqual([x.szint for x in t], ['HIBA'])
        self.assertIn('PROBA-001 | Ézs 52:7 --', t[0].reszlet)

    def test_negativ_sajat_verssel_egyezo_de_mas_helyre_hivatkozo_idezet(self):
        t = self._fut('„megismeri az én népem” (Ézs 52:7)', kiadott=True)
        self.assertEqual([x.szint for x in t], ['HIBA'])

    def test_negativ_vo_hivatkozas_nem_ment_fel(self):
        t = self._fut('„felfakadának a nagy mélység” (vö. 1Móz 7:11)', kiadott=True)
        self.assertEqual([x.szint for x in t], ['HIBA'])
        self.assertIn('PROBA-001 | Ézs 52:6 --', t[0].reszlet)

    def test_negativ_nem_letezo_megnevezett_vers_a_sajattal_merodik(self):
        self.assertEqual(self._fut('„megismeri az én népem” (Ézs 99:1)'), [])
        t = self._fut('„kihirdetem az én nevemet” (Ézs 99:1)')
        self.assertIn('PROBA-001 | Ézs 52:6 --', t[0].reszlet)

    def test_fejezet_hivatkozas_nem_megnevezett_hely(self):
        t = self._fut('„mely szépek a hegyeken” (Ézs 52)', kiadott=True)
        self.assertEqual([x.szint for x in t], ['HIBA'])
        self.assertIn('PROBA-001 | Ézs 52:6 --', t[0].reszlet)
        self.assertEqual(self._fut('„megismeri az én népem” (Ézs 52)', kiadott=True), [])

    def test_fejezeteken_atnyulo_tartomany_nem_idezetforras(self):
        # az 52:7 szövege benne van a két fejezetet átfogó tartományban, de az nem megnevezett vers (DT-F241dlz 4.)
        t = self._fut('„mely szépek a hegyeken” (Ézs 1:1-66:24)', kiadott=True)
        self.assertEqual([x.szint for x in t], ['HIBA'])
        self.assertIn('PROBA-001 | Ézs 52:6 --', t[0].reszlet)

    def test_megnevezett_hely_az_eles_karolival(self):
        with open(os.path.join(SZ.ROOT, *SZ.E34_KAROLI.split('/')), encoding='utf-8') as f:
            karoli = f.read()

        def fut(kapcsolodas):
            with _IdeiglenesGyoker() as gy:
                _ir(gy, 'konkordancia/Karoli_1908.tsv', karoli)
                _ir(gy, 'adat/elofordulasok.tsv', _E34_FEJ + 'PROBA-001\tÉzs 24:5-6\t%s\n' % kapcsolodas)
                return SZ.e34_karoli_idezet(['__TELJES__'])

        self.assertEqual(fut(_E34_EZS_24), [])
        t = fut(_E34_EZS_24.replace('megnyílnak', 'bezárultak mind'))
        self.assertEqual(len(t), 1)
        self.assertIn('PROBA-001 | Ézs 24:18 --', t[0].reszlet)

    def test_szint_fajlszintu_adatszabaly(self):
        self.assertIn('E34', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E34', SZ.HATOKOR_SZABALYOK)
        self.assertIn('E34', SZ.SZABALYOK_FUGGVENYEI)

    def test_tabla_nelkul_nulla_talalat(self):
        with _IdeiglenesGyoker():
            self.assertEqual(SZ.e34_karoli_idezet(['__TELJES__']), [])

    def test_eles_adat_kiadott_motivumon_zold(self):
        t = SZ.e34_karoli_idezet(['__TELJES__'])
        self.assertEqual([x for x in t if x.szint == 'HIBA'], [])


# ---------------------------------------------------------------------------
# E35 (F169.3): a commitolt nyilt_mag/ naprakesz, ha a PR adatot vagy az exportgeneratort modositja
# ---------------------------------------------------------------------------

class E35Teszt(unittest.TestCase):
    """E35: adat-tabla vagy exportgenerator valtozasakor a commitolt nyilt_mag/ egyezik az ujragenerald exporttal."""

    def setUp(self):
        self._szigor = _Szigor('1')
        self._szigor.__enter__()

    def tearDown(self):
        self._szigor.__exit__()

    def test_f217_nem_szigoru_modban_jelentes(self):
        with _Szigor(None):
            t = self._fut(['adat/x.tsv'], {'a.tsv': 'regi'}, {'a.tsv': 'uj'})
        self.assertEqual([x.szint for x in t], ['JELENTES'])

    def _fut(self, valtozott, lemez, uj, teljes=False):
        with _IdeiglenesGyoker() as gy:
            for rel, sz in lemez.items():
                _ir(gy, 'nyilt_mag/' + rel, sz)
            return SZ.e35_nyilt_mag_naprakesz(valtozott, teljes, root=gy, export_fn=lambda k: uj)

    def test_pozitiv_egyezo_export_zold(self):
        self.assertEqual(self._fut(['adat/kiadasok.tsv'], {'a.tsv': 'x\n'}, {'a.tsv': 'x\n'}), [])

    def test_negativ_elavult_fajl_hiba(self):
        t = self._fut(['adat/motivumok.tsv'], {'a.tsv': 'regi\n'}, {'a.tsv': 'uj\n'})
        self.assertEqual([(x.szabaly, x.szint, x.fajl) for x in t], [('E35', 'HIBA', 'nyilt_mag/a.tsv')])

    def test_negativ_uj_motivum_hianyzo_fajl_hiba(self):
        t = self._fut(['adat/kiadasok.tsv'], {'a.tsv': 'x\n'}, {'a.tsv': 'x\n', 'b.tsv': 'y\n'})
        self.assertEqual([x.fajl for x in t], ['nyilt_mag/b.tsv'])

    def test_negativ_generator_valtozasa_is_kivalto(self):
        t = self._fut(['eszkozok/nyilt_mag_export.py'], {'a.tsv': 'regi\n'}, {'a.tsv': 'uj\n'})
        self.assertEqual(len(t), 1)

    def test_negativ_lexikonlap_is_kivalto(self):
        # F167.3: a feldolgozasi_allapot a kiadott lap olvasoi kapujabol szamol
        t = self._fut(['lexikon/X-001_TUDOMANYOS.md'], {'a.tsv': 'regi\n'}, {'a.tsv': 'uj\n'})
        self.assertEqual(len(t), 1)

    def test_pozitiv_nem_erintett_pr_nem_fut(self):
        self.assertEqual(self._fut(['lexikon/X.md'], {'a.tsv': 'regi\n'}, {'a.tsv': 'uj\n'}), [])

    def test_pozitiv_teljes_modban_nem_fut(self):
        self.assertEqual(self._fut(['adat/kiadasok.tsv'], {'a.tsv': 'regi\n'}, {'a.tsv': 'uj\n'}, teljes=True), [])

    # F223 (a): ha csak a szovegsablon valtozott, az osszevetes fajlonkenti (csak a szoveg-fajlok)
    def _fut_szoveg(self, valtozott, lemez, uj_szoveg):
        hivott = []

        def teljes_export(k):
            hivott.append('teljes')
            return {}

        def szoveg_export(k):
            hivott.append('szoveg')
            return uj_szoveg

        with _IdeiglenesGyoker() as gy:
            for rel, sz in lemez.items():
                _ir(gy, 'nyilt_mag/' + rel, sz)
            t = SZ.e35_nyilt_mag_naprakesz(valtozott, False, root=gy, export_fn=teljes_export, szoveg_export_fn=szoveg_export)
        return t, hivott

    def test_pozitiv_szovegsablon_csak_a_szoveg_exportot_hivja(self):
        t, hivott = self._fut_szoveg(['eszkozok/nyilt_mag_szovegek.py'], {'MODSZER.md': 'x\n', 'adat.tsv': 'a\n'},
                                     {'MODSZER.md': 'x\n'})
        self.assertEqual((t, hivott), ([], ['szoveg']))

    def test_negativ_szovegsablon_elavult_szovegfajl_hiba_csak_azon(self):
        t, hivott = self._fut_szoveg(['eszkozok/nyilt_mag_szovegek.py'], {'MODSZER.md': 'regi\n', 'adat.tsv': 'a\n'},
                                     {'MODSZER.md': 'uj\n'})
        self.assertEqual([(x.fajl, 'csak-szovegek' in x.reszlet) for x in t], [('nyilt_mag/MODSZER.md', True)])
        self.assertEqual(hivott, ['szoveg'])

    def test_pozitiv_szovegsablon_az_adatfajlt_nem_vizsgalja(self):
        # az adatfajl a lemezen tetszoleges: a szoveg-mod nem veti ossze
        t, _ = self._fut_szoveg(['eszkozok/nyilt_mag_szovegek.py'], {'MODSZER.md': 'x\n', 'adat.tsv': 'regi\n'},
                                {'MODSZER.md': 'x\n'})
        self.assertEqual(t, [])

    def test_negativ_sablon_es_adat_egyutt_a_teljes_export(self):
        t, hivott = self._fut_szoveg(['eszkozok/nyilt_mag_szovegek.py', 'adat/kiadasok.tsv'], {'MODSZER.md': 'x\n'}, {})
        self.assertEqual(hivott, ['teljes'])


_VALODI_GYOKER = os.path.dirname(os.path.dirname(_ELLENORZES))


def _masol(gyoker, relut):
    with open(os.path.join(_VALODI_GYOKER, *relut.split('/')), encoding='utf-8') as f:
        return _ir(gyoker, relut, f.read())


_E36_SEMA = ('# SEMA\n\n## 2. Táblák\n\n### 2.1 `motivumok.tsv`\n\nx\n\n#### 2.2.2 mező\n\n'
             '## 3. Integritási szabályok\n\n1. **Hivatkozási épség.** x\n2. **Nincs közvetlen út.** y\n')
_E36_MM = '| # | Lépés |\n|---|---|\n| C-vh | visszhang |\n| C5 ⛔ | lezárás |\n| ~~B9~~ | kivezetve |\n'
_E36_ELL = "def a():\n    return Sor('1. Hivatkozási épség', 'RENDBEN')\ncim = '24. Lábjegyzet'\n"


class E36Teszt(unittest.TestCase):
    """E36 (F184 D5): a folyamat-dokumentumok szakasz- és szabályhivatkozása létező célra mutat; a SEMA
    szakaszszámai egyediek."""

    def _fut(self, claude='', sema=_E36_SEMA, sablon=None):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/SEMA.md', sema)
            _ir(gy, 'MUNKAMENET.md', _E36_MM)
            _ir(gy, 'eszkozok/ellenoriz.py', _E36_ELL)
            _ir(gy, 'CLAUDE.md', claude)
            if sablon is not None:
                _ir(gy, 'sablonok/6_proba.md', sablon)
            return SZ.e36_hivatkozas_cel(None)

    def test_pozitiv_minden_cel_letezik(self):
        t = self._fut('a: SEMA 2.1, `adat/SEMA.md` 2.2.2, SEMA 3.2 (a 3. szakasz 2. tétele)\n'
                      'b: `MUNKAMENET.md` C-vh, MUNKAMENET C5, MUNKAMENET B9\n'
                      'c: `ellenoriz.py` 24. és `ellenoriz.py` (1. szabály)\n'
                      'd: olvasói kapu VISSZHANG, `olvasoi_kapu.py` NAVE_ANGOL\n')
        self.assertEqual(t, [])

    def test_negativ_nem_letezo_sema_szakasz(self):
        t = self._fut('elso sor\nl. SEMA 2.9\n')
        self.assertEqual([(x.szabaly, x.szint, x.fajl, x.sor) for x in t], [('E36', 'HIBA', 'CLAUDE.md', 2)])
        self.assertIn('SEMA 2.9', t[0].reszlet)

    def test_negativ_ismetlodo_sema_szakaszszam(self):
        t = self._fut(sema=_E36_SEMA + '\n### 2.1 masik tabla\n')
        self.assertEqual([(x.fajl, x.sor) for x in t], [('adat/SEMA.md', 16)])
        self.assertIn('nem egyedi', t[0].reszlet)

    def test_negativ_lepes_szabaly_es_kapu(self):
        t = self._fut(sablon='MUNKAMENET.md C-zz\n`ellenoriz.py` 99.\nolvasói kapu NINCS_ILYEN\n')
        self.assertEqual([(x.fajl, x.sor) for x in t],
                         [('sablonok/6_proba.md', 1), ('sablonok/6_proba.md', 2), ('sablonok/6_proba.md', 3)])

    def test_pozitiv_harmadik_szakasz_tetele_csak_ott_ervenyes(self):
        # a „3.2” a 3. szakasz tétele; a 2. szakaszban álló számozott sor nem ad „3.n” célt
        t = self._fut('SEMA 3.2\nSEMA 3.5\n')
        self.assertEqual([x.sor for x in t], [2])

    def test_hatokor_csak_a_valtozott_dokumentum(self):
        with _IdeiglenesGyoker() as gy:
            _ir(gy, 'adat/SEMA.md', _E36_SEMA + '\n### 2.1 masik tabla\n')
            _ir(gy, 'MUNKAMENET.md', _E36_MM)
            _ir(gy, 'CLAUDE.md', 'SEMA 2.9\n')
            _ir(gy, 'BRIEF_SABLON.md', 'SEMA 2.8\n')
            t = SZ.e36_hivatkozas_cel(['BRIEF_SABLON.md', 'eszkozok/x.py'])
            self.assertEqual([(x.fajl, x.sor) for x in t], [('BRIEF_SABLON.md', 1)])
            self.assertEqual(SZ.e36_hivatkozas_cel(['eszkozok/x.py']), [])

    def test_valodi_repo_nem_dob_kivetelt(self):
        self.assertIsInstance(SZ.e36_hivatkozas_cel(None), list)


class E37Teszt(unittest.TestCase):
    """E37 (F184 D3): az `adat/SEMA.md` 3.11 kapulista-blokkja egyezik a kódból generálttal, és a forrástáblák
    (olvasói kapu `KAPUK`, `VISSZHANG_ALSZABALYOK`, CI `SZABALY_LEIRAS`) a kóddal."""

    FORRASOK = ('eszkozok/olvasoi_kapu.py', 'eszkozok/ellenoriz.py', '.github/workflows/ellenorzes.yml')

    def _gyoker(self, gy, sema_blokkal=True):
        for f in self.FORRASOK:
            _masol(gy, f)
        if sema_blokkal:
            _ir(gy, 'adat/SEMA.md', '### 3.11 Gépi kapuk\n\n%s\n%s\n\n## 4.\n' % (SZ.E37_KEZDET, SZ.E37_VEGE))
            SZ.kapulista_ir(gy)

    def test_pozitiv_frissen_generalt_blokk_zold(self):
        with _IdeiglenesGyoker() as gy:
            self._gyoker(gy)
            self.assertEqual(SZ.e37_kapulista_naprakesz(None), [])
            self.assertFalse(SZ.kapulista_ir(gy))

    def test_negativ_hianyzo_jelolok(self):
        with _IdeiglenesGyoker() as gy:
            self._gyoker(gy, sema_blokkal=False)
            _ir(gy, 'adat/SEMA.md', '### 3.11 Gépi kapuk\n\nnincs blokk\n')
            t = SZ.e37_kapulista_naprakesz(None)
            self.assertEqual([(x.szabaly, x.szint) for x in t], [('E37', 'HIBA')])
            self.assertIn('jelölői hiányoznak', t[0].reszlet)

    def test_negativ_kezzel_szerkesztett_blokk(self):
        with _IdeiglenesGyoker() as gy:
            self._gyoker(gy)
            ut = os.path.join(gy, 'adat', 'SEMA.md')
            with open(ut, encoding='utf-8') as f:
                s = f.read()
            _ir(gy, 'adat/SEMA.md', s.replace('| `BELSO` |', '| `BELSO2` |'))
            t = SZ.e37_kapulista_naprakesz(None)
            self.assertEqual(len(t), 1)
            self.assertIn('elavult', t[0].reszlet)

    def test_negativ_kod_es_tabla_elter(self):
        with _IdeiglenesGyoker() as gy:
            self._gyoker(gy)
            ut = os.path.join(gy, 'eszkozok', 'olvasoi_kapu.py')
            with open(ut, encoding='utf-8') as f:
                s = f.read()
            _ir(gy, 'eszkozok/olvasoi_kapu.py', s + "\n# x\n_ = lambda: talalat('UJ_KAPU', BUKAS, 0, '', 'V9 uj')\n")
            hibak = SZ.kapulista_ellentmondasok(gy)
            self.assertTrue(any('UJ_KAPU' in h for h in hibak), hibak)
            self.assertTrue(any('V9' in h for h in hibak), hibak)

    def test_negativ_workflow_ismeretlen_azonosito(self):
        with _IdeiglenesGyoker() as gy:
            self._gyoker(gy)
            _ir(gy, '.github/workflows/ellenorzes.yml', 'jobs:\n  - name: E99 -- uj lepes\n')
            self.assertTrue(any('E99' in h for h in SZ.kapulista_ellentmondasok(gy)))

    def test_hatokor_csak_kivalto_fajlnal_fut(self):
        with _IdeiglenesGyoker() as gy:
            self._gyoker(gy, sema_blokkal=False)
            _ir(gy, 'adat/SEMA.md', 'nincs blokk\n')
            self.assertEqual(SZ.e37_kapulista_naprakesz(['MUNKAMENET.md']), [])
            self.assertEqual(len(SZ.e37_kapulista_naprakesz(['eszkozok/olvasoi_kapu.py'])), 1)

    def test_valodi_repo_forrastablai_egyeznek_a_koddal(self):
        self.assertEqual(SZ.kapulista_ellentmondasok(), [])

    def test_szint_emeles_a_blokkban(self):
        # ELLENOR_F184 5., DT-F184c: az E34 sora az alapszint mellett a kiadott motívumon adott HIBA-t is kimondja
        sor = [s for s in SZ.kapulista_blokk().split('\n') if s.startswith('| E34 |')]
        self.assertEqual(len(sor), 1, sor)
        self.assertIn('FIGYELMEZTETES; HIBA a kiadott motívumon', sor[0])

    def test_szint_emeles_e13_a_blokkban(self):
        # ELLENOR_F184_2 1., DT-F184c: az E13 sora a tanulmányfájlon adott HIBA-t is kimondja (E13_TANULMANY_SZINT)
        self.assertEqual(SZ.E13_TANULMANY_SZINT, 'HIBA')
        sor = [s for s in SZ.kapulista_blokk().split('\n') if s.startswith('| E13 |')]
        self.assertEqual(len(sor), 1, sor)
        self.assertIn('FIGYELMEZTETES; HIBA a tanulmányfájlon', sor[0])

    def test_szint_emeles_e25_a_blokkban(self):
        # ELLENOR_F184_2 1., DT-F184c: az E25 sora a (c) pont HIBA-ját is kimondja
        sor = [s for s in SZ.kapulista_blokk().split('\n') if s.startswith('| E25 |')]
        self.assertEqual(len(sor), 1, sor)
        self.assertIn('FIGYELMEZTETES; HIBA a hibás `adat/dontes_hatas.tsv`-soron', sor[0])


class SzamismetlesTeszt(unittest.TestCase):
    """F188 T2: a tábla-szám ismétlése (még nem CI-szabály; az elojavit.py jelzi, N-F188a)."""

    def test_hatokor(self):
        for f in ('NYITOTT_FELADATOK.md', 'nyitott/uj/f188-x.md', 'README.md', 'eszkozok/x/README.md',
                  'naplok/F188_jelentes.md'):
            self.assertTrue(SZ.szamismetles_hatokor(f), f)
        for f in ('MUNKAMENET.md', 'naplok/ELLENOR_F1.md', 'naplok/F188_zaras.md', 'adat/SEMA.md'):
            self.assertFalse(SZ.szamismetles_hatokor(f), f)

    def test_sorok(self):
        sorok = ['Az `adat/kiadasok.tsv` 779 sor.',                                   # 1: találat
                 'A Karoli_versmegfeleltetes.tsv 26 során áll.',                     # 2: találat
                 'A tábla (adat/x.tsv) 14 976 tételt hordoz.',                        # 3: találat, ezres tagolás
                 'adat/x.tsv: 12 sor `scope=adat/x.tsv | forras=lekerdez | ts=2026-11-10`',  # 4: proveniencia
                 'Az adat/x.tsv 3 versösszevonásos helye.',                          # 5: nem darabszám-szó
                 '<!-- GENERÁLT-KEZDET: x -->', 'adat/x.tsv 5 sor', '<!-- GENERÁLT-VÉGE: x -->',  # 6-8
                 '```', 'adat/x.tsv 5 sor', '```',                                    # 9-11: kódblokk
                 'Lásd az adat/x.tsv-t, a `5 sor` csak példa.']                        # 12: backtick
        self.assertEqual([(n, kif) for n, _, kif in SZ.szamismetles_sorok(sorok)],
                         [(1, '779 sor'), (2, '26 során'), (3, '14 976 tételt')])

    def test_nincs_a_ci_szabalyok_kozott(self):
        # a CI-szabállyá emelés a #104 merge-e után (SEMA 3.11 + SZINT együtt); addig az E37 zöld marad
        self.assertNotIn(SZ.SZAMISMETLES_AZON, SZ.SZINT)
        self.assertNotIn(SZ.SZAMISMETLES_AZON, SZ.SZABALYOK_FUGGVENYEI)


class E28CsakTeszt(unittest.TestCase):
    """F188 T4: a PARDES_E28_CSAK szűkítés csak helyi futásban hat, a CI-ben (GITHUB_ACTIONS) nem."""

    def setUp(self):
        self._regi = {k: os.environ.get(k) for k in (SZ.E28_CSAK_VALTOZO, 'GITHUB_ACTIONS')}

    def tearDown(self):
        for k, v in self._regi.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    def test_nincs_valtozo(self):
        os.environ.pop(SZ.E28_CSAK_VALTOZO, None)
        os.environ.pop('GITHUB_ACTIONS', None)
        self.assertIsNone(SZ.e28_csak_szures())

    def test_lista(self):
        os.environ.pop('GITHUB_ACTIONS', None)
        os.environ[SZ.E28_CSAK_VALTOZO] = ' HAMART-001, ALVIL-001 ,'
        self.assertEqual(SZ.e28_csak_szures(), {'HAMART-001', 'ALVIL-001'})

    def test_ci_ben_nem_hat(self):
        os.environ[SZ.E28_CSAK_VALTOZO] = 'HAMART-001'
        os.environ['GITHUB_ACTIONS'] = 'true'
        self.assertIsNone(SZ.e28_csak_szures())

    def test_szukites_a_futasban(self):
        # a migrált lista két soros; a szűkítés után csak a kért ID generálódna, a jegyzet a kihagyottat megnevezi
        os.environ.pop('GITHUB_ACTIONS', None)
        os.environ[SZ.E28_CSAK_VALTOZO] = 'B-001'
        regi_lista, regi_indul, regi_commitolt = SZ._migralt_lista, SZ._e28_indul, SZ._e28_commitolt
        regi_celok = SZ.E28_MARKER_CELOK
        SZ._migralt_lista = lambda: [(2, {'id': 'A-001', 'fajl': 'lexikon/A-001_TUDOMANYOS.md', 'cel': 'lexikon'}),
                                     (3, {'id': 'B-001', 'fajl': 'lexikon/B-001_TUDOMANYOS.md', 'cel': 'lexikon'})]
        SZ._e28_indul = lambda fajlok: True
        SZ._e28_commitolt = lambda relut: None
        SZ.E28_MARKER_CELOK = ()
        try:
            talalatok = SZ.e28_generalt_nezet_egyezes(['adat/x.tsv'])
        finally:
            SZ._migralt_lista, SZ._e28_indul, SZ._e28_commitolt = regi_lista, regi_indul, regi_commitolt
            SZ.E28_MARKER_CELOK = regi_celok
        self.assertEqual([t.fajl for t in talalatok], ['lexikon/B-001_TUDOMANYOS.md'])
        self.assertTrue(any('szűkítve' in j and 'kihagyva: A-001' in j for j in SZ.E28_JEGYZETEK), SZ.E28_JEGYZETEK)


class E43Teszt(unittest.TestCase):
    """E43: az U3 előfeltétele -- a próza (RÉS-blokk) nem előzheti meg az ellenőrzött visszhang-sort (TEREMT-001, #239)."""

    FEJ_MF = 'motivum\tstrong\tellenorzes\n'
    FEJ_TANU = 'motivum\tigehely\tellenorzes\n'
    KIADASOK = '# kiadasok\nid\tkiadas\nHAMART-001\t1\n'
    FORRAS_ELOTT = '# Cím\n\n<!-- RÉS-KEZDET: kivonat -->\nrégi\n<!-- RÉS-VÉGE: kivonat -->\n\n## Más\n'
    FORRAS_UTAN = '# Cím\n\n<!-- RÉS-KEZDET: kivonat -->\núj próza\n<!-- RÉS-VÉGE: kivonat -->\n\n## Más\n'

    def _git(self, gyoker, *a):
        subprocess.check_call(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false'] + list(a),
                              cwd=gyoker, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def _iras(self, gyoker, relut, szoveg):
        ut = os.path.join(gyoker, *relut.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def _repo(self, az, forras_utan, megfelelo_sor='', tanu_sor='', alap_forras=None):
        """(gyoker, alap, fej): az alap a próza előtti állapot, a fej a próza + a megadott visszhang-sorok."""
        gyoker = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gyoker)
        self._git(gyoker, 'init', '-q')
        self._iras(gyoker, 'adat/kiadasok.tsv', self.KIADASOK)
        self._iras(gyoker, 'adat/visszhang_megfelelok.tsv', self.FEJ_MF)
        self._iras(gyoker, 'adat/visszhang_tanuk.tsv', self.FEJ_TANU)
        if alap_forras is not None:
            self._iras(gyoker, 'motivumok/%s.md' % az, alap_forras)
        self._git(gyoker, 'add', '-A')
        self._git(gyoker, 'commit', '-q', '-m', 'alap')
        alap = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=gyoker).decode().strip()
        self._iras(gyoker, 'motivumok/%s.md' % az, forras_utan)
        self._iras(gyoker, 'adat/visszhang_megfelelok.tsv', self.FEJ_MF + megfelelo_sor)
        self._iras(gyoker, 'adat/visszhang_tanuk.tsv', self.FEJ_TANU + tanu_sor)
        self._git(gyoker, 'add', '-A')
        self._git(gyoker, 'commit', '-q', '-m', 'fej')
        fej = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=gyoker).decode().strip()
        return gyoker, alap, fej

    def test_proza_ures_visszhanggal_hiba(self):
        gy, alap, fej = self._repo('TEREMT-001', self.FORRAS_UTAN, alap_forras=self.FORRAS_ELOTT)
        t = SZ.e43_u3_elofeltetel(alap, fej, root=gy)
        self.assertEqual([(x.szabaly, x.szint, x.fajl) for x in t], [('E43', 'HIBA', 'motivumok/TEREMT-001.md')])
        self.assertEqual(t[0].sor, 4)

    def test_uj_fajl_proza_hiba(self):
        gy, alap, fej = self._repo('TEREMT-001', self.FORRAS_UTAN)
        self.assertEqual(len(SZ.e43_u3_elofeltetel(alap, fej, root=gy)), 1)

    def test_ellenorizetlen_sor_nem_eleg(self):
        gy, alap, fej = self._repo('TEREMT-001', self.FORRAS_UTAN, megfelelo_sor='TEREMT-001\tH8415\t\n',
                                   alap_forras=self.FORRAS_ELOTT)
        self.assertEqual(len(SZ.e43_u3_elofeltetel(alap, fej, root=gy)), 1)

    def test_mindket_tablaban_ellenorzott_sor_nincs_hiba(self):
        gy, alap, fej = self._repo('TEREMT-001', self.FORRAS_UTAN, 'TEREMT-001\tH8415\tclaude-opus-5-5, kézi\n',
                                   'TEREMT-001\t1Móz 1:2\tkézi\n', alap_forras=self.FORRAS_ELOTT)
        self.assertEqual(SZ.e43_u3_elofeltetel(alap, fej, root=gy), [])

    def test_csak_az_egyik_tabla_hiba(self):
        for megf, tanu, hianyzik in (('TEREMT-001\tH8415\tkézi\n', '', 'visszhang_tanuk'),
                                     ('', 'TEREMT-001\t1Móz 1:2\tkézi\n', 'visszhang_megfelelok')):
            gy, alap, fej = self._repo('TEREMT-001', self.FORRAS_UTAN, megf, tanu, alap_forras=self.FORRAS_ELOTT)
            t = SZ.e43_u3_elofeltetel(alap, fej, root=gy)
            self.assertEqual(len(t), 1)
            self.assertIn(hianyzik, t[0].reszlet)

    def test_mas_motivum_visszhangja_nem_szamit(self):
        gy, alap, fej = self._repo('TEREMT-001', self.FORRAS_UTAN, 'HAMART-001\tH0127\tkézi\n', alap_forras=self.FORRAS_ELOTT)
        self.assertEqual(len(SZ.e43_u3_elofeltetel(alap, fej, root=gy)), 1)

    def test_kiadott_motivum_javitasa_kivetel(self):
        gy, alap, fej = self._repo('HAMART-001', self.FORRAS_UTAN, alap_forras=self.FORRAS_ELOTT)
        self.assertEqual(SZ.e43_u3_elofeltetel(alap, fej, root=gy), [])

    def test_res_kivuli_valtozas_nem_proza(self):
        utan = self.FORRAS_ELOTT.replace('## Más', '## Más\nújabb sor a rés kívül\n')
        gy, alap, fej = self._repo('TEREMT-001', utan, alap_forras=self.FORRAS_ELOTT)
        self.assertEqual(SZ.e43_u3_elofeltetel(alap, fej, root=gy), [])

    def test_push_es_hianyzo_ref_nem_fut(self):
        gy, alap, fej = self._repo('TEREMT-001', self.FORRAS_UTAN, alap_forras=self.FORRAS_ELOTT)
        self.assertEqual(SZ.e43_u3_elofeltetel(alap, fej, 'push', root=gy), [])
        self.assertEqual(SZ.e43_u3_elofeltetel(None, None, root=gy), [])


class NincsAgFajlHivatkozasTeszt(unittest.TestCase):
    """F0.31: kód, teszt vagy CI nem hivatkozhat a `nyitott/uj/` és a `dontesek/uj/` mappa konkrét fájljára.

    Ok: a PR-onkénti kis fájlt a `szamkiosztas` Action a merge után a `NYITOTT_FELADATOK.md` / `DONTESEK.md` megfelelő helyére olvasztja, és törli
    (számot ad). Egy teszt, amely a kis fájlt olvassa, a merge után bukik a main-en (mért: a `teszt_tetelmerce` `_kulon_14`-e az N247 kis fájlját
    olvasta; előtte a #824 szamkiosztó-commitja). A tartalom a fő fájlban áll, tartalom alapján keresendő (nem helyőrzővel vagy számmal).

    Nem hiba: a mappa neve (glob, `<ágnév>`, `%s` mintával), és az a fájl, amely a számkiosztás saját működését vizsgálja ideiglenes gyökérben
    (`IDEIGLENES_GYOKER_TESZTEK`: ott a konkrét fájlnév fixture, nem a valódi repó fájlja). Az ide felvett fájlnak ténylegesen tartalmaznia kell
    ilyen hivatkozást (a lista nem hízhat el)."""

    # a számkiosztás/döntésnézet/teher/kapu eszközök tesztjei: a `nyitott/uj/x.md` itt ideiglenes gyökérbe írt fixture
    IDEIGLENES_GYOKER_TESZTEK = (
        'eszkozok/ellenorzes/tesztek/test_dontes_nezet.py',
        'eszkozok/ellenorzes/tesztek/test_szabalyok.py',
        'eszkozok/ellenorzes/tesztek/test_szamkiosztas.py',
        'eszkozok/ellenorzes/tesztek/test_teher_meres.py',
        'eszkozok/teszt_atallt_lap_eszkozok.py',
        'eszkozok/teszt_feladatok.py',
        'eszkozok/teszt_helyorzo_atiras.py',
        'eszkozok/teszt_push_elott.py',
    )
    KIT = ('.py', '.yml', '.yaml', '.sh')
    # konkrét fájl: `nyitott/uj/valami.md` szövegben, vagy `'nyitott', 'uj', 'valami.md'` os.path.join-alakban
    _SZOVEG = re.compile(r'(?:nyitott|dontesek)/uj/[A-Za-z0-9_.-]+\.md')
    _JOIN = re.compile(r'''['"](?:nyitott|dontesek)['"]\s*,\s*['"]uj['"]\s*,\s*['"][A-Za-z0-9_.-]+\.md['"]''')

    @classmethod
    def hivatkozas(cls, szoveg):
        return bool(cls._SZOVEG.search(szoveg) or cls._JOIN.search(szoveg))

    def _fajlok(self):
        try:
            ki = subprocess.run(['git', 'ls-files', '-z'], cwd=K.ROOT, capture_output=True, timeout=120, check=True).stdout
        except (OSError, subprocess.SubprocessError):
            self.skipTest('nem git-munkafa: a követett fájlok nem listázhatók')
        return sorted(f for f in ki.decode('utf-8').split('\0') if f.endswith(self.KIT) and os.path.isfile(os.path.join(K.ROOT, f)))

    def test_nincs_konkret_fajlra_hivatkozas(self):
        rossz = []
        for f in self._fajlok():
            if f in self.IDEIGLENES_GYOKER_TESZTEK:
                continue
            with open(os.path.join(K.ROOT, f), encoding='utf-8', errors='replace') as fh:
                for n, sor in enumerate(fh, 1):
                    if self.hivatkozas(sor):
                        rossz.append('%s:%d: %s' % (f, n, sor.strip()[:120]))
        self.assertEqual(rossz, [], 'konkrét `nyitott/uj/` vagy `dontesek/uj/` fájlra hivatkozik (a számkiosztás merge után törli): a tartalmat a '
                                    'NYITOTT_FELADATOK.md / DONTESEK.md-ben keresd, tartalom alapján')

    def test_az_engedelyezett_fajl_valoban_hivatkozik(self):
        felesleges = []
        for f in self.IDEIGLENES_GYOKER_TESZTEK:
            with open(os.path.join(K.ROOT, f), encoding='utf-8', errors='replace') as fh:
                if not self.hivatkozas(fh.read()):
                    felesleges.append(f)
        self.assertEqual(felesleges, [], 'az IDEIGLENES_GYOKER_TESZTEK-ben szerepel, de nincs benne konkrét fájlra hivatkozás: töröld a listáról')

    def test_a_minta_felismeri_a_hibas_alakot_es_nem_a_mappanevet(self):
        H = self.hivatkozas
        self.assertTrue(H("NYITOTT_AG = os.path.join(GY, 'nyitott', 'uj', 'olvaso-egyben-3464e1.md')"))
        self.assertTrue(H('open("nyitott/uj/x.md")'))
        self.assertTrue(H("p = 'dontesek/uj/ag_x.md'"))
        self.assertFalse(H("fnmatch.fnmatch(ut, 'nyitott/uj/*')"))
        self.assertFalse(H("# a PR-onkénti kis fájl: nyitott/uj/<ágnév>.md"))
        self.assertFalse(H("ADMIN_KONYVTARAK = ('naplok/', 'dontesek/uj/', 'nyitott/uj/')"))
        self.assertFalse(H("'dontesek/uj/%s.md' % ag"))
        self.assertFalse(H("re.compile(r'^nyitott/uj/[^/]+\\.md$')"))


class KimenetiCsereTilalomTeszt(unittest.TestCase):
    """DT952 (a 218c esete): a lapgenerátor a kész lapszövegen nem cserél szöveget utólag.

    Ok: a régi generátor a kapuk kizöldítésére a kimeneti szövegen végzett cserékkel foltozott, a forrás javítása helyett;
    a hiba így a forrásban maradt, és a szerkesztő nem látta. A javítás helye a forrás (kézi próza, adat, sablonmondat), a
    bemeneti rétegben a megnevezett forrásjavítás.

    A teszt a `eszkozok/lapgen/` minden kódfájlján (a `KIVETT` könyvtárak és fájlok kivételével) bukik, ha egy függvény `.sub`,
    `.subn`, `.replace` vagy `.translate` hívást tartalmaz, vagy a `re` modulból `sub`/`subn` nevet importál, és a függvény nincs
    a `MEGENGEDETT` listán. A listán csak egyetlen értéket formázó vagy a lapot nem író (mérő) függvény állhat, indokkal; az ide
    felvett függvénynek ténylegesen tartalmaznia kell ilyen hívást (a lista nem hízhat el).

    Mérés a bevezetéskor (c23d4ebe): a renderelő és a számító réteg (`megjelenites/`, `szamitas/`, `fo.py`) 0 találat; a többi
    11 találat egyetlen érték formázása vagy mérőeszköz, ezek állnak lent; a 218c futó ágain még két mérő függvény (a kapuk
    címazonosítása és a névelő-kapu elembontása), szintén lent."""

    LAPGEN = os.path.join('eszkozok', 'lapgen')
    HIVASOK = ('sub', 'subn', 'replace', 'translate')
    KIVETT = {
        'bemenet/': 'bemeneti réteg: a forrásadat beolvasása és tisztítása, még a lap összerakása előtt; a kártya kódba írt '
                    'forrásjavításait a `teszt_kartya.KodbeliForrasjavitas` jegyzéke őrzi (DT-F218q)',
        'tesztek/': 'tesztek: nem állítanak elő lapot',
        'regresszio.py': 'mérőeszköz: a régi és az új lapot veti össze (az okonkénti engedélyt is), a lapot nem írja',
        'hash_or_kapu.py': 'mérőeszköz: a változott fájlok útvonalát normalizálja, a lapot nem írja',
    }
    MEGENGEDETT = {
        ('ismetles.py', 'jeloles_nelkul'): 'mérés: a szószámláláshoz a jelölést azonos hosszú szóközre takarja; a kiírt lap nem '
                                           'változik (F241.Z16: nyilvános név, a munkaszó-kapu is ezt használja)',
        ('munkaszo.py', '_ep'): 'mérés: a jelölés épségét vizsgálja (az escape-elt karaktert a számláláshoz kiveszi); a lap nem '
                                'változik (F241.Z16)',
        ('szoveg.py', '_tizedes'): 'egyetlen szám formázása: tizedesvessző',
        ('szoveg.py', '_skalar_szegmensek'): 'egyetlen szám formázása: az ezres tagolás jele',
        ('szoveg.py', 'horgony'): 'egyetlen érték horgony-azonosítója (nem látható szöveg)',
        ('szoveg.py', 'cim_horgony'): 'egy cím horgony-azonosítója (nem látható szöveg)',
        ('lapszakasz.py', 'cim_alap'): 'mérés: a kész lap címsorát a kapu szakasz-azonosításához számozás nélkül olvassa; '
                                       'a lap nem változik (F241.3)',
        ('nevelo.py', 'elemek'): 'mérés: a névelő-kapu a lista- és táblaelemeket a megjegyzés kitakarásával bontja; a lap '
                                 'nem változik (F241.5b)',
        ('hibafajta.py', '_nevelo_szam'): 'mérés: a hibafajta-kapu a csoportos szám számjegyeiből a várt névelőt veszi; a '
                                          'kész lapot olvassa, nem írja (F266, 241 Z18)',
        ('szoveg.py', '_hivo'): 'a nyom hívó-azonosítójának modulútja (útvonal-elválasztó); nem látható szöveg, a nyomfájlba '
                                'megy (F266, 241 Z17)',
        ('nyom.py', '_cella'): 'a nyomfájl egy cellájának tisztítása (tab, sortörés); a nyomfájl a lap melletti mellékfájl, '
                               'a lap nem változik (F266, 241 Z17)',
    }
    # a 218c futó ágain készülő fájlok (F241.3, F241.5b): a merge-ükig a main-en nincsenek, a hiányuk nem hiba
    FUTO_AGON = ('lapszakasz.py', 'nevelo.py')

    def _hivasok(self, rel):
        return self.csere_hivasok(os.path.join(K.ROOT, self.LAPGEN, *rel.split('/')))

    @classmethod
    def csere_hivasok(cls, ut):
        """{függvénynév: [sorszám, …]} a fájl csere-hívásaival; a modulszintű hívás neve `<modul>`."""
        import ast
        with open(ut, encoding='utf-8') as f:
            fa = ast.parse(f.read(), filename=ut)
        ki = {}

        def bejar(csomopont, nev):
            for gyerek in ast.iter_child_nodes(csomopont):
                if isinstance(gyerek, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    bejar(gyerek, gyerek.name)
                    continue
                if (isinstance(gyerek, ast.Call) and isinstance(gyerek.func, ast.Attribute)
                        and gyerek.func.attr in cls.HIVASOK):
                    ki.setdefault(nev, []).append(gyerek.lineno)
                if (isinstance(gyerek, ast.ImportFrom) and gyerek.module == 're'
                        and any(a.name in ('sub', 'subn') for a in gyerek.names)):
                    ki.setdefault(nev, []).append(gyerek.lineno)
                bejar(gyerek, nev)
        bejar(fa, '<modul>')
        return ki

    def _fajlok(self):
        gyoker = os.path.join(K.ROOT, self.LAPGEN)
        ki = []
        for dir_, konyvtarak, fajlok in os.walk(gyoker):
            konyvtarak[:] = sorted(k for k in konyvtarak if k != '__pycache__')
            for f in sorted(fajlok):
                if f.endswith('.py'):
                    rel = os.path.relpath(os.path.join(dir_, f), gyoker).replace(os.sep, '/')
                    if not any(rel == k or (k.endswith('/') and rel.startswith(k)) for k in self.KIVETT):
                        ki.append(rel)
        return ki

    def test_a_kivett_ut_letezik(self):
        if not os.path.isdir(os.path.join(K.ROOT, self.LAPGEN)):
            self.skipTest('nincs lapgenerátor')
        hianyzik = [k for k in self.KIVETT if not os.path.exists(os.path.join(K.ROOT, self.LAPGEN, *k.rstrip('/').split('/')))]
        self.assertEqual(hianyzik, [], 'a KIVETT listán nem létező út áll: töröld a listáról')

    def test_nincs_kimeneti_csere(self):
        if not os.path.isdir(os.path.join(K.ROOT, self.LAPGEN)):
            self.skipTest('nincs lapgenerátor')
        rossz = []
        for rel in self._fajlok():
            for nev, sorok in sorted(self._hivasok(rel).items()):
                if (rel, nev) not in self.MEGENGEDETT:
                    rossz.append('%s:%s (%s. sor)' % (rel, nev, ', '.join(str(s) for s in sorok)))
        self.assertEqual(rossz, [], 'szövegcsere a lapgenerátor kimeneti oldalán: a hibát a forrásban (próza, adat, sablonmondat) '
                                    'vagy a bemeneti rétegben megnevezett forrásjavításként javítsd, ne a kész szövegen')

    def test_a_megengedett_fuggveny_valoban_cserel(self):
        if not os.path.isdir(os.path.join(K.ROOT, self.LAPGEN)):
            self.skipTest('nincs lapgenerátor')
        felesleges = [k for k in self.MEGENGEDETT
                      if not (k[0] in self.FUTO_AGON
                              and not os.path.isfile(os.path.join(K.ROOT, self.LAPGEN, *k[0].split('/'))))
                      and k[1] not in self._hivasok(k[0])]
        self.assertEqual(felesleges, [], 'a MEGENGEDETT listán áll, de nincs benne csere-hívás: töröld a listáról')

    def test_a_minta_felismeri_a_cseret(self):
        minta = ('import re\nfrom re import sub\ndef kesz(lap):\n    return lap.replace("x", "y")\n'
                 'def jo(lap):\n    return lap.upper()\n')
        ut = os.path.join(tempfile.mkdtemp(), 'm.py')
        with open(ut, 'w', encoding='utf-8') as f:
            f.write(minta)
        try:
            self.assertEqual(self.csere_hivasok(ut), {'<modul>': [2], 'kesz': [4]})
        finally:
            IH.torol_fa(os.path.dirname(ut))


class VisszaesesKapuTeszt(unittest.TestCase):
    """DT952, 0. kapu (`eszkozok/visszaeses_kapu.py`): az új lap egyik olvasói kategóriában sem hozhat több találatot,
    mint a régi (a main-en kiadott) lap; a régi lap hibáit nem kell megőrizni, az egyezés nem cél."""

    REGI = '# X\n\n## 1. Döntési út\n\nA motívum a bűn útja; a szöveg „idézett” szót tartalmaz.\n'
    UJ_ROSSZABB = REGI + '\nItt "egyenes" idézőjel áll, és fordításra vár a szó.\n'

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, os.path.dirname(_ELLENORZES))
        import visszaeses_kapu
        cls.V = visszaeses_kapu

    def test_tobb_talalat_visszaeses(self):
        rossz = self.V.visszaesesek(self.V.osszevet(self.REGI, self.UJ_ROSSZABB))
        self.assertEqual([k for k, _r, _u in rossz], ['FORDITASRA_VAR', 'IDEZOJEL BUKÁS'])

    def test_kevesebb_talalat_nem_visszaeses(self):
        # a régi lap hibáit nem kell lemásolni: ha az új lapon kevesebb a hiba, az rendben van
        self.assertEqual(self.V.visszaesesek(self.V.osszevet(self.UJ_ROSSZABB, self.REGI)), [])

    def test_azonos_lap_rendben(self):
        self.assertEqual(self.V.visszaesesek(self.V.osszevet(self.REGI, self.REGI)), [])

    def test_mindket_lap_szigoru_szaballyal(self):
        # a régi szerkezetű lapot sem méri enyhébben: az új szerkezet jele nélkül is a kivétel nélküli szabály fut
        self.assertNotRegex(self.REGI.replace('## 1. Döntési út', '## 1. Más'), self.V.OK.UJ_SZERKEZET_RX)
        eredeti = self.V.OK.UJ_SZERKEZET_RX
        self.V.kategoriak(self.REGI.replace('## 1. Döntési út', '## 1. Más'))
        self.assertIs(self.V.OK.UJ_SZERKEZET_RX, eredeti)

    # --- a névelő-térkép (DT-F241dmy 3.) ---------------------------------------------------------------------------
    MENTES = '- az Úr nevét\n' * 6
    SABLON = ''.join('- a BDB-szótár %d\n' % i for i in range(5))

    @staticmethod
    def _terkep(lap):
        """A lap „az Úr nevét” elemeit idézetként jelölő térkép."""
        return 'sor\thely\tfajta\telem\n' + ''.join('%d\t2\tidezet\taz Úr nevét\n' % n
                                                    for n, s in enumerate(lap.split('\n'), 1) if s == '- az Úr nevét')

    def _futtat(self, regi, uj, regi_terkep=None, uj_terkep=None):
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d, True)
        utak = []
        for mappa, lap, terkep in (('regi', regi, regi_terkep), ('uj', uj, uj_terkep)):
            os.mkdir(os.path.join(d, mappa))
            utak.append(os.path.join(d, mappa, 'X-001_TUDOMANYOS.md'))
            for ut, sz in ((utak[-1], lap), (os.path.join(d, mappa, 'X-001_nevelo.tsv'), terkep)):
                if sz is not None:
                    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                        f.write(sz)
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki):
            kod = self.V.main(['X-001', '--regi', utak[0], '--uj', utak[1], '--elfogadas', os.path.join(d, 'nincs.tsv')])
        return kod, ki.getvalue()

    def test_uj_sablonnevelo_nem_bujhat_a_regi_idezetek_moge(self):
        uj = self.MENTES + self.SABLON
        for regi_terkep in (None, self._terkep(self.MENTES)):
            kod, ki = self._futtat(self.MENTES, uj, regi_terkep, self._terkep(uj))
            self.assertEqual(kod, 1, ki)
            self.assertIn('(0 → 5)', ki)

    def test_csak_idezet_nevelo_rendben(self):
        kod, ki = self._futtat(self.MENTES, self.MENTES, None, self._terkep(self.MENTES))
        self.assertEqual(kod, 0, ki)

    def test_hianyzo_vagy_idegen_terkep_szigoru_es_kiirja(self):
        idegen = self._terkep('x\n' + self.MENTES)
        for uj_terkep, ok in ((None, 'nincs névelő-térkép'), (idegen, 'nem a laphoz tartozik'),
                              ('más\tfejléc\n', 'hibás')):
            kod, ki = self._futtat(self.MENTES, self.MENTES + self.SABLON, None, uj_terkep)
            self.assertEqual(kod, 1, ki)
            self.assertIn(ok, ki)
            self.assertIn('(6 → 11)', ki)

    # --- az elfogadási tábla (SEMA 2.76; az integrátor döntése, 2026-11-24) ---------------------------------------------
    FEJ = 'id\tkategoria\tregi\tuj\tok\tdontes_ref\tproveniencia\n'
    SOR = 'X-001\tIDEZOJEL BUKÁS\t0\t1\ta forrásidézet egyenes idézőjele\tDT-F00a\tmanual\n'

    def _tabla(self, *sorok):
        d = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, d)
        ut = os.path.join(d, 'visszaeses_elfogadas.tsv')
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(self.FEJ + ''.join(sorok))
        return ut

    def test_pontosan_egyezo_elfogadas_atenged(self):
        rossz = [('IDEZOJEL BUKÁS', 0, 1), ('FORDITASRA_VAR', 0, 1)]
        elf, mar = self.V.szetvalaszt('X-001', rossz, self.V.elfogadasok(self._tabla(self.SOR)))
        self.assertEqual([e[0] for e in elf], [('IDEZOJEL BUKÁS', 0, 1)])
        self.assertEqual(mar, [('FORDITASRA_VAR', 0, 1)])

    def test_mas_szam_vagy_mas_lap_nem_enged_at(self):
        tabla = self.V.elfogadasok(self._tabla(self.SOR))
        self.assertEqual(self.V.szetvalaszt('X-001', [('IDEZOJEL BUKÁS', 0, 2)], tabla)[1], [('IDEZOJEL BUKÁS', 0, 2)])
        self.assertEqual(self.V.szetvalaszt('Y-001', [('IDEZOJEL BUKÁS', 0, 1)], tabla)[1], [('IDEZOJEL BUKÁS', 0, 1)])

    def test_hibas_sor_megallit(self):
        for sor in ('X-001\tIDEZOJEL BUKÁS\t1\t1\tok\tDT-F00a\tmanual\n',        # nem növekedés
                    'X-001\tIDEZOJEL BUKÁS\t0\t1\t\tDT-F00a\tmanual\n',          # nincs ok
                    'X-001\tIDEZOJEL BUKÁS\t0\t1\tok\t\tmanual\n',               # nincs döntés
                    'X-001\tIDEZOJEL BUKÁS\t0\t1\tok\tDT-F00a\tellenőrizve\n',   # rossz proveniencia
                    'X-001\tIDEZOJEL BUKÁS\t0\tegy\tok\tDT-F00a\tmanual\n'):     # nem szám
            with self.assertRaises(ValueError, msg=sor):
                self.V.elfogadasok(self._tabla(sor))
        with self.assertRaises(ValueError):
            self.V.elfogadasok(self._tabla(self.SOR, self.SOR))                 # kétszer ugyanaz

    def test_elavult_elfogadas_jelzett(self):
        tabla = self.V.elfogadasok(self._tabla(self.SOR))
        self.assertEqual(self.V.elavult_elfogadasok('X-001', [('IDEZOJEL BUKÁS', 0, 0)], tabla), tabla)
        self.assertEqual(self.V.elavult_elfogadasok('X-001', [('IDEZOJEL BUKÁS', 0, 1)], tabla), [])

    def test_a_repo_elfogadasi_tablaja_ervenyes(self):
        self.V.elfogadasok(os.path.join(K.ROOT, *self.V.ELFOGADAS_TSV.split('/')))


class E44Teszt(unittest.TestCase):
    """E44: a kapuk módjának kapcsolótáblája és az IRANY.md `kapcsoló: <név> (<mód>)` jelölője egyezik (F0.76)."""

    FEJ = 'kapcsolo\tmod\tmeddig\tszerkeszto_szava\tdatum\n'

    def _gyoker(self, tabla, irany):
        gyoker = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gyoker)
        os.makedirs(os.path.join(gyoker, 'adat'))
        if tabla is not None:
            with open(os.path.join(gyoker, 'adat', 'kapu_modok.tsv'), 'w', encoding='utf-8', newline='\n') as f:
                f.write('# teszt\n' + self.FEJ + tabla)
        if irany is not None:
            with open(os.path.join(gyoker, 'IRANY.md'), 'w', encoding='utf-8', newline='\n') as f:
                f.write(irany)
        return gyoker

    def _fut(self, tabla, irany):
        return [x.reszlet for x in SZ.e44_kapu_modok(root=self._gyoker(tabla, irany))]

    SOR = 'hash_or\tfigyelmeztet\ta 218c lezárásáig\t„mérci kikapcsolhatok”\t2026-11-24\n'

    def test_egyezo_rendben(self):
        self.assertEqual(self._fut(self.SOR, 'A hash-őr (kapcsoló: hash_or (figyelmeztet)) munka módban figyel.\n'), [])

    def test_mas_mod_hiba(self):
        t = self._fut(self.SOR, 'kapcsoló: hash_or (bukik)\n')
        self.assertEqual(len(t), 1)
        self.assertIn('módja eltér a táblától', t[0])

    def test_jelolt_kapcsolo_nincs_a_tablaban(self):
        t = self._fut(self.SOR, 'kapcsoló: hash_or (figyelmeztet) és kapcsoló: nincs_ilyen (bukik)\n')
        self.assertEqual(len(t), 1)
        self.assertIn('nincs a(z)', t[0])

    def test_tablasor_jelolo_nelkul_hiba(self):
        t = self._fut(self.SOR, 'Nincs itt jelölő.\n')
        self.assertEqual(len(t), 1)
        self.assertIn('nincs `kapcsoló: hash_or', t[0])

    def test_ervenytelen_mod_es_ures_mezo(self):
        t = self._fut('hash_or\ttalan\t\t„x”\t2026-11-24\n', 'kapcsoló: hash_or (talan)\n')
        self.assertTrue(any('érvénytelen mód' in x for x in t), t)
        self.assertTrue(any('`meddig` mező üres' in x for x in t), t)

    def test_ketszer_allo_kapcsolo_fejlec_datum_es_hianyzo_tabla(self):
        t = self._fut(self.SOR + self.SOR, 'kapcsoló: hash_or (figyelmeztet)\n')
        self.assertTrue(any('kétszer áll' in x for x in t), t)
        t = self._fut('hash_or\tfigyelmeztet\tx\t„y”\n2026.11.24\n'.replace('\n2026.11.24', '\t2026.11.24'),
                      'kapcsoló: hash_or (figyelmeztet)\n')
        self.assertTrue(any('nem ÉÉÉÉ-HH-NN' in x for x in t), t)
        t = self._fut(None, 'kapcsoló: hash_or (figyelmeztet)\n')
        self.assertTrue(any('nincs a(z)' in x for x in t), t)
        self.assertTrue(any('hiányzik a kapuk módjának' in x for x in t), t)

    def test_nem_ennek_a_reponak_a_szerkezete(self):
        self.assertEqual(self._fut(None, None), [])

    def test_a_valodi_repo_egyezik(self):
        self.assertEqual([x.reszlet for x in SZ.e44_kapu_modok()], [])

    def test_regisztralva(self):
        self.assertEqual(SZ.SZINT['E44'], 'HIBA')
        self.assertIn('E44', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIs(SZ.SZABALYOK_FUGGVENYEI['E44'], SZ.e44_kapu_modok)


class E45Teszt(unittest.TestCase):
    """E45: a futó szálak terv- és záró-lista-lépései (`adat/terv_lepesek.tsv`) nem tűnhetnek el némán."""

    FEJ = 'szal\tlepes\tleiras\tallapot\thivatkozas\tsorrend\tfugg\tkesz_merce\tszerep\n'
    FEJ_REGI = 'szal\tlepes\tleiras\tallapot\thivatkozas\tsorrend\n'

    def _git(self, gyoker, *a):
        subprocess.check_call(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false'] + list(a),
                              cwd=gyoker, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def _iras(self, gyoker, relut, szoveg):
        ut = os.path.join(gyoker, *relut.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def _gyoker(self, tabla, brief_allapot='fut'):
        gyoker = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gyoker)
        self._iras(gyoker, 'IRANY.md', 'x\n')
        if tabla is not None:
            self._iras(gyoker, 'adat/terv_lepesek.tsv', '# teszt\n' + self.FEJ + tabla)
        if brief_allapot is not None:
            self._iras(gyoker, 'F7_TESZT_BRIEF.md', '---\nfeladat: 7\nallapot: %s\n---\n\n# brief\n' % brief_allapot)
        return gyoker

    def _fut(self, tabla, brief_allapot='fut'):
        return [x.reszlet for x in SZ.e45_terv_lepesek(root=self._gyoker(tabla, brief_allapot))]

    NYITOTT = '7\tP2\tegy mennyiség, egy hely\tnyitott\t\n'
    KESZ = '7\tP1\tsablontábla\tkesz\tPR 900\n'

    def test_rendben(self):
        self.assertEqual(self._fut(self.KESZ + self.NYITOTT), [])

    def test_hiba_esetek(self):
        t = self._fut('7\tP1\tx\ttalan\t\n')
        self.assertTrue(any('érvénytelen állapot' in x for x in t), t)
        t = self._fut(self.KESZ + self.KESZ)
        self.assertTrue(any('kétszer áll' in x for x in t), t)
        t = self._fut('7\tP1\t\tkesz\tPR 900\n')
        self.assertTrue(any('`leiras` üres' in x for x in t), t)
        t = self._fut('7\tP1\tx\tkesz\t\n')
        self.assertTrue(any('hivatkozás nélkül' in x for x in t), t)

    def test_elvetve_dontes_hivatkozassal(self):
        self.assertTrue(any('elvetve' in x for x in self._fut('7\tP1\tx\telvetve\tmajd egyszer\n')))
        self.assertEqual(self._fut('7\tP1\tx\telvetve\tDT1001\n'), [])
        self.assertEqual(self._fut('7\tP1\tx\telvetve\t„ezt nem csináljuk meg” (2026-12-01)\n'), [])

    def test_fejlec_es_hianyzo_tabla(self):
        gy = self._gyoker(None)
        self.assertTrue(any('hiányzik' in x.reszlet for x in SZ.e45_terv_lepesek(root=gy)))
        gy = self._gyoker(None)
        self._iras(gy, 'adat/terv_lepesek.tsv', 'szal\tlepes\n7\tP1\n')
        self.assertTrue(any('fejléc eltér' in x.reszlet for x in SZ.e45_terv_lepesek(root=gy)))
        with tempfile.TemporaryDirectory() as ures:
            self.assertEqual(SZ.e45_terv_lepesek(root=ures), [])

    def test_sorrend_mezo(self):
        self.assertEqual(self._fut('7\tP1\tx\tnyitott\t\tutana\n'), [])
        self.assertTrue(any('érvénytelen `sorrend`' in x for x in self._fut('7\tP1\tx\tnyitott\t\tkesobb\n')))

    def test_sorrend_kiadas_utan(self):
        self.assertEqual(self._fut('7\tP1\tx\tnyitott\t\tkiadas_utan\n'), [])

    def test_fugg_rendben(self):
        t = '7\tA\tx\tkesz\tPR 1\n7\tB\tx\tnyitott\t\t\tA\n7\tC\tx\tnyitott\t\t\tA, B\n'
        self.assertEqual(self._fut(t), [])

    def test_fugg_nem_letezo(self):
        t = self._fut('7\tA\tx\tnyitott\t\t\tZ9\n')
        self.assertTrue(any('nem létező' in x for x in t), t)

    def test_fugg_onhivatkozas(self):
        t = self._fut('7\tA\tx\tnyitott\t\t\tA\n')
        self.assertTrue(any('önmagára' in x for x in t), t)

    def test_fugg_kor(self):
        t = self._fut('7\tA\tx\tnyitott\t\t\tB\n7\tB\tx\tnyitott\t\t\tA\n')
        self.assertTrue(any('kör' in x and '7/A' in x and '7/B' in x for x in t), t)
        t = self._fut('7\tA\tx\tnyitott\t\t\tC\n7\tB\tx\tnyitott\t\t\tA\n7\tC\tx\tnyitott\t\t\tB\n7\tD\tx\tnyitott\t\t\tA\n')
        self.assertTrue(any('kör' in x and '7/D' not in x for x in t), t)

    def test_kesz_sor_nem_kesz_elofeltetellel(self):
        t = self._fut('7\tA\tx\tnyitott\t\n7\tB\tx\tkesz\tPR 2\t\tA\n')
        self.assertTrue(any('nem `kesz` előfeltételre' in x for x in t), t)
        self.assertEqual(self._fut('7\tA\tx\tkesz\tPR 1\n7\tB\tx\tkesz\tPR 2\t\tA\n'), [])

    def test_nyitott_sor_elvetett_elofeltetellel(self):
        t = self._fut('7\tA\tx\telvetve\tDT1001\n7\tB\tx\tnyitott\t\t\tA\n')
        self.assertTrue(any('`elvetve` előfeltételre' in x for x in t), t)

    def _szerepes(self, tabla):
        gy = self._gyoker(tabla)
        self._iras(gy, 'eszkozok/modell_szerepek.json',
                   '{"szerepek": [{"szerep": "gazda", "kulcsszavak": ["gazda", "utód"]}, {"szerep": "orkesztrátor", "kulcsszavak": ["orkesztrátor"]}]}')
        return gy

    def test_szerep_ertek(self):
        for jo in ('gazda', 'orkesztrátor', 'szerkesztő', ''):
            gy = self._szerepes('7\tA\tx\tnyitott\t\t\t\tm\t%s\n' % jo)
            self.assertEqual([x.reszlet for x in SZ.e45_terv_lepesek(root=gy)], [], jo)
        gy = self._szerepes('7\tA\tx\tnyitott\t\t\t\tm\tvarázsló\n')
        t = [x.reszlet for x in SZ.e45_terv_lepesek(root=gy)]
        self.assertTrue(any('érvénytelen `szerep`' in x for x in t), t)
        # json nélkül nincs szerep-ellenőrzés
        self.assertEqual(self._fut('7\tA\tx\tnyitott\t\t\t\tm\tvarázsló\n'), [])

    def test_uj_sor_kesz_merce_es_szerep_kotelezo(self):
        gy = self._gyoker('7\tP1\tx\tnyitott\t\n')
        self._git(gy, 'init', '-q')
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', 'alap')
        alap = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=gy).decode().strip()
        # a régi sor üres mezői mentesek
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap), [])
        # új sor üres mezőkkel: HIBA (két mező)
        self._iras(gy, 'adat/terv_lepesek.tsv', '# teszt\n' + self.FEJ + '7\tP1\tx\tnyitott\t\n7\tN1\ty\tnyitott\t\n')
        t = [x.reszlet for x in SZ.e45_terv_lepesek(root=gy, base_ref=alap)]
        self.assertEqual(len(t), 2, t)
        self.assertTrue(any('kesz_merce' in x for x in t) and any('`szerep`' in x for x in t), t)
        # push-eseménynél nem fut
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap, esemeny='push'), [])
        # kitöltve rendben
        self._iras(gy, 'adat/terv_lepesek.tsv', '# teszt\n' + self.FEJ + '7\tP1\tx\tnyitott\t\n7\tN1\ty\tnyitott\t\t\t\tmérce\tgazda\n')
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap), [])

    def test_regi_6_oszlopos_alap_elfogadott(self):
        gy = self._gyoker(None)
        self._iras(gy, 'adat/terv_lepesek.tsv', '# teszt\n' + self.FEJ_REGI + self.KESZ + self.NYITOTT)
        self._git(gy, 'init', '-q')
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', 'alap')
        alap = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=gy).decode().strip()
        self._iras(gy, 'adat/terv_lepesek.tsv', '# teszt\n' + self.FEJ + self.KESZ + self.NYITOTT)
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap), [])
        # törölt lépés a régi alapon is bukik
        self._iras(gy, 'adat/terv_lepesek.tsv', '# teszt\n' + self.FEJ + self.KESZ)
        t = [x.reszlet for x in SZ.e45_terv_lepesek(root=gy, base_ref=alap)]
        self.assertTrue(any('törölve' in x for x in t), t)

    def test_a_szalnak_van_briefje(self):
        t = self._fut(self.KESZ, brief_allapot=None)
        self.assertTrue(any('nincs briefje' in x for x in t), t)

    def test_lezart_szal_nyitott_lepessel_bukik(self):
        t = self._fut(self.KESZ + self.NYITOTT, brief_allapot='lezarva')
        self.assertEqual(len(t), 1)
        self.assertIn('le van zárva', t[0])
        self.assertEqual(self._fut(self.KESZ, brief_allapot='lezarva'), [])

    def test_a_mainhez_kepest_torolt_lepes_bukik(self):
        gy = self._gyoker(self.KESZ + self.NYITOTT)
        self._git(gy, 'init', '-q')
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', 'alap')
        alap = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=gy).decode().strip()
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap), [])
        self._iras(gy, 'adat/terv_lepesek.tsv', '# teszt\n' + self.FEJ + self.KESZ)
        t = [x.reszlet for x in SZ.e45_terv_lepesek(root=gy, base_ref=alap)]
        self.assertEqual(len(t), 1)
        self.assertIn('7/P2', t[0])
        self.assertIn('törölve', t[0])
        # elvetve-re állítva a lépés nem törlés
        self._iras(gy, 'adat/terv_lepesek.tsv', '# teszt\n' + self.FEJ + self.KESZ + '7\tP2\tx\telvetve\tDT1001\n')
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap), [])
        # push-eseménynél nincs base-összevetés
        self._iras(gy, 'adat/terv_lepesek.tsv', '# teszt\n' + self.FEJ + self.KESZ)
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap, esemeny='push'), [])

    def test_feloldhatatlan_alap_hiba(self):
        gy = self._gyoker(self.KESZ)
        self._git(gy, 'init', '-q')
        t = [x.reszlet for x in SZ.e45_terv_lepesek(root=gy, base_ref='nincs-ilyen-ref')]
        self.assertEqual(len(t), 1)
        self.assertIn('nem oldható fel', t[0])

    # --- F249: az adat/terv_bemenetek.tsv kapuja ---
    BFEJ = 'szal\tlepes\tbemenet\tleiras\n'
    BJO = '7\tP2\tnaplok/terv.md\tkódszintű terv\n'

    def _bgyoker(self, lepesek, bemenetek):
        gy = self._gyoker(lepesek)
        self._iras(gy, 'naplok/terv.md', 'terv\n')
        if bemenetek is not None:
            self._iras(gy, 'adat/terv_bemenetek.tsv', '# teszt\n' + self.BFEJ + bemenetek)
        return gy

    def _balap(self, gy):
        self._git(gy, 'init', '-q')
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', 'alap')
        return subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=gy).decode().strip()

    def test_bemenet_rendben(self):
        gy = self._bgyoker(self.KESZ + self.NYITOTT, self.BJO)
        self.assertEqual(SZ.e45_terv_lepesek(root=gy), [])
        self.assertEqual(SZ.e45_terv_lepesek(root=self._bgyoker(self.KESZ + self.NYITOTT, None)), [])   # nincs tábla: nincs kötelezés

    def test_bemenet_lepes_nincs_a_lepes_tablaban(self):
        gy = self._bgyoker(self.KESZ, self.BJO)
        t = [x.reszlet for x in SZ.e45_terv_lepesek(root=gy)]
        self.assertTrue(any('nincs az adat/terv_lepesek.tsv-ben' in x for x in t), t)

    def test_bemenet_nem_repon_beluli_vagy_nem_letezo(self):
        for ut in ('C:/Users/x/AppData/Local/terv.txt', 'C:\\Users\\x\\terv.txt', '/tmp/terv.md', '../terv.md', 'naplok/nincs.md', '',
                   '\\\\srv\\x\\terv.md', '~/terv.md', 'naplok\\terv.md', '.', '.git/config'):
            gy = self._bgyoker(self.NYITOTT, '7\tP2\t%s\tx\n' % ut)
            t = [x.reszlet for x in SZ.e45_terv_lepesek(root=gy)]
            self.assertEqual(len(t), 1, (ut, t))
            self.assertIn('`bemenet`', t[0])

    def test_bemenet_eltunese_nyitott_lepesnel_bukik(self):
        gy = self._bgyoker(self.KESZ + self.NYITOTT, self.BJO)
        alap = self._balap(gy)
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap), [])
        # a sor törölve
        self._iras(gy, 'adat/terv_bemenetek.tsv', '# teszt\n' + self.BFEJ)
        t = [x.reszlet for x in SZ.e45_terv_lepesek(root=gy, base_ref=alap)]
        self.assertTrue(any('7/P2' in x and 'eltűnt vagy üres' in x for x in t), t)
        # a bemenet üresre váltott
        self._iras(gy, 'adat/terv_bemenetek.tsv', '# teszt\n' + self.BFEJ + '7\tP2\t\tkódszintű terv\n')
        t = [x.reszlet for x in SZ.e45_terv_lepesek(root=gy, base_ref=alap)]
        self.assertTrue(any('eltűnt vagy üres' in x for x in t), t)
        # áthelyezett (másik létező útvonal) nem bukik
        self._iras(gy, 'naplok/uj.md', 'x\n')
        self._iras(gy, 'adat/terv_bemenetek.tsv', '# teszt\n' + self.BFEJ + '7\tP2\tnaplok/uj.md\tkódszintű terv\n')
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap), [])
        # push-eseménynél nincs base-összevetés
        self._iras(gy, 'adat/terv_bemenetek.tsv', '# teszt\n' + self.BFEJ)
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap, esemeny='push'), [])

    def test_bemenet_eltunese_kesz_lepesnel_nem_bukik(self):
        gy = self._bgyoker(self.KESZ + '7\tP2\tx\tkesz\tPR 901\n', self.BJO)
        alap = self._balap(gy)
        self._iras(gy, 'adat/terv_bemenetek.tsv', '# teszt\n' + self.BFEJ)
        self.assertEqual(SZ.e45_terv_lepesek(root=gy, base_ref=alap), [])

    def test_a_valodi_repo_egyezik(self):
        self.assertEqual([x.reszlet for x in SZ.e45_terv_lepesek()], [])

    def test_regisztralva(self):
        self.assertEqual(SZ.SZINT['E45'], 'HIBA')
        self.assertIn('E45', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E45', SZ.SZABALY_LEIRAS)



class E46Teszt(unittest.TestCase):
    """E46: a lapgenerátor modultérképe (`eszkozok/lapgen/TERKEP.md`) egyezik a `lapgen_terkep.py` kimenetével (F250)."""

    SABLON = ('# teszt\nkulcs\tmondat\tparameterek\tszakasz\teredet\tdontes\n'
              'k3.okok.fej\tOk\t-\t3\t-\t-\nk3.miert.szo\tSzó\t-\t3\t-\t-\n')
    MODUL = ('"""lapgen.megjelenites.md.kizart — a „3. Kizárt” szakasz. Második mondat."""\n'
             'from lapgen import fo\n\nAZONOSITO = \'kizart\'\n_F = (\'k3.okok.fej\',)\n\n\n'
             'def megjelenit(ny):\n    return ny.s(\'k3.miert.szo\')\n')

    def _gyoker(self):
        gy = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gy)
        os.makedirs(os.path.join(gy, 'adat'))
        os.makedirs(os.path.join(gy, 'eszkozok', 'lapgen', 'megjelenites', 'md'))
        with open(os.path.join(gy, 'adat', 'lapgen_sablonok.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(self.SABLON)
        for rel, tart in (('fo.py', '"""lapgen.fo — belépés."""\n\n\ndef futtat():\n    pass\n'),
                          ('megjelenites/md/kizart.py', self.MODUL)):
            with open(os.path.join(gy, 'eszkozok', 'lapgen', *rel.split('/')), 'w', encoding='utf-8',
                      newline='\n') as f:
                f.write(tart)
        return gy

    def _ir(self, gy, szoveg):
        with open(os.path.join(gy, 'eszkozok', 'lapgen', 'TERKEP.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def test_naprakesz_rendben(self):
        gy = self._gyoker()
        T = SZ._lapgen_terkep_modul()
        friss = T.terkep(gy)
        self.assertTrue(friss.startswith('# GENERÁLT:'))
        self.assertIn('md/kizart:(modul)', friss)
        self.assertIn('md/kizart:megjelenit', friss)
        self.assertIn('ny: megjelenit() · imp: fo · kulcs: k3(2) · →sz 3', friss)
        self.assertIn('a „3. Kizárt” szakasz.', friss)
        self.assertNotIn('Második mondat', friss)
        self._ir(gy, friss)
        self.assertEqual(SZ.e46_lapgen_terkep(root=gy), [])
        self._ir(gy, friss.replace('\n', '\r\n'))   # a CRLF-es munkapéldány nem bukik
        self.assertEqual(SZ.e46_lapgen_terkep(root=gy), [])

    def test_elavult_hiba_paranccsal(self):
        gy = self._gyoker()
        T = SZ._lapgen_terkep_modul()
        self._ir(gy, T.terkep(gy))
        with open(os.path.join(gy, 'eszkozok', 'lapgen', 'megjelenites', 'md', 'kizart.py'), 'a',
                  encoding='utf-8') as f:
            f.write('\n\ndef uj_fuggveny():\n    pass\n')
        t = SZ.e46_lapgen_terkep(root=gy)
        self.assertEqual(len(t), 1)
        self.assertEqual(t[0].szint, 'HIBA')
        self.assertIn('elavult', t[0].reszlet)
        self.assertIn('python eszkozok/lapgen_terkep.py --ir', t[0].reszlet)

    def test_sablontabla_valtozasa_is_elavit(self):
        gy = self._gyoker()
        T = SZ._lapgen_terkep_modul()
        self._ir(gy, T.terkep(gy))
        with open(os.path.join(gy, 'adat', 'lapgen_sablonok.tsv'), 'a', encoding='utf-8', newline='\n') as f:
            f.write('k3.uj\tÚj\t-\t3\t-\t-\n')
        self.assertEqual(len(SZ.e46_lapgen_terkep(root=gy)), 1)

    def test_fuggvenytorzs_szerkesztese_nem_avit(self):
        gy = self._gyoker()
        T = SZ._lapgen_terkep_modul()
        self._ir(gy, T.terkep(gy))
        ut = os.path.join(gy, 'eszkozok', 'lapgen', 'fo.py')
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write('"""lapgen.fo — belépés."""\n\n\ndef futtat():\n    x = 1\n    return x\n')
        self.assertEqual(SZ.e46_lapgen_terkep(root=gy), [])

    def test_helyorzo_nem_kerul_a_terkepre(self):
        T = SZ._lapgen_terkep_modul()
        self.assertEqual(T.elso_mondat('lapgen.x — kapuk (GK-03; DT-F218d (a), réteg). Más.'), 'kapuk.')
        self.assertEqual(T.elso_mondat('kapu (GK-03) és N-F12a.'), 'kapu (GK-03) és ….')

    def test_bekotes_importalt_azonositoval(self):
        """A bekötés azonosítója importált névből is feloldódik (md/resek: `from ... import RES_X`)."""
        gy = self._gyoker()
        alap = os.path.join(gy, 'eszkozok', 'lapgen')
        os.makedirs(os.path.join(alap, 'szamitas'))
        fajlok = {
            'szakaszok.py': 'def _rend():\n    return (SzakaszLeiro(\'fej\', False), SzakaszLeiro(\'ertelmezes\', True))\n',
            'szamitas/resek.py': 'RES_E = \'ertelmezes\'\n\n\ndef szamit_e():\n    pass\n',
            'megjelenites/md/resek.py': ('from lapgen.szamitas.resek import RES_E\n\nAZONOSITO_E, = RES_E,\n\n\n'
                                         'def megjelenit_e():\n    pass\n'),
            'bekotes.py': ('from lapgen.megjelenites.md import resek as md_resek\n'
                           'from lapgen.szamitas import resek as sz_resek\n\n\ndef bekot(rend):\n'
                           '    rend.bekot(md_resek.AZONOSITO_E, sz_resek.szamit_e, md_resek.megjelenit_e)\n'),
        }
        for rel, tart in fajlok.items():
            with open(os.path.join(alap, *rel.split('/')), 'w', encoding='utf-8', newline='\n') as f:
                f.write(tart)
        friss = SZ._lapgen_terkep_modul().terkep(gy)
        self.assertIn('| 1 | ertelmezes | szamitas/resek.szamit_e | md/resek.megjelenit_e |  |', friss)

    def test_pont_nelkuli_kulcs_csak_kulcshivasban(self):
        gy = self._gyoker()
        with open(os.path.join(gy, 'adat', 'lapgen_sablonok.tsv'), 'a', encoding='utf-8', newline='\n') as f:
            f.write('szam\t{n}\t-\tkeret\t-\t-\nszamnev.1\tegy\t-\tkeret\t-\t-\n')
        with open(os.path.join(gy, 'eszkozok', 'lapgen', 'szoveg.py'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('import re\n\n\ndef f(m):\n    return m.group(\'szam\')\n')
        with open(os.path.join(gy, 'eszkozok', 'lapgen', 'megjelenites', 'md', 'lxx.py'), 'w', encoding='utf-8',
                  newline='\n') as f:
            f.write('def g(ny, n):\n    return ny.s(\'szam\', n=n) + ny.s(ny.kulcs(\'szamnev\', str(n)))\n')
        friss = SZ._lapgen_terkep_modul().terkep(gy)
        self.assertIn('`szam`(1): md/lxx:g', friss)
        self.assertIn('`szamnev.*` (1): md/lxx:g', friss)
        self.assertNotIn('szoveg:f', friss)

    def test_atnevezett_sablontabla_nem_nema(self):
        gy = self._gyoker()
        os.remove(os.path.join(gy, 'adat', 'lapgen_sablonok.tsv'))
        t = SZ.e46_lapgen_terkep(root=gy)
        self.assertEqual(len(t), 1)
        self.assertIn('hiányzik', t[0].reszlet)

    def test_hianyzo_terkep_hiba(self):
        t = SZ.e46_lapgen_terkep(root=self._gyoker())
        self.assertEqual(len(t), 1)
        self.assertIn('hiányzik', t[0].reszlet)
        self.assertIn('--ir', t[0].reszlet)

    def test_szintaktikai_hiba_nem_omlik_ossze(self):
        gy = self._gyoker()
        with open(os.path.join(gy, 'eszkozok', 'lapgen', 'fo.py'), 'w', encoding='utf-8') as f:
            f.write('def (:\n')
        t = SZ.e46_lapgen_terkep(root=gy)
        self.assertEqual(len(t), 1)
        self.assertIn('nem generálható', t[0].reszlet)

    def test_a_valodi_repo_egyezik(self):
        self.assertEqual([x.reszlet for x in SZ.e46_lapgen_terkep()], [])

    def test_regisztralva(self):
        self.assertEqual(SZ.SZINT['E46'], 'HIBA')
        self.assertIn('E46', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E46', SZ.SZABALY_LEIRAS)
        self.assertIn('E46', SZ.SZABALYOK_FUGGVENYEI)


class E48Teszt(unittest.TestCase):
    """E48: az átadó önálló, nem utalhat korábbi átadóra munkautasításként (F264)."""

    def _gyoker(self, nev, tartalom):
        gy = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gy)
        os.makedirs(os.path.join(gy, 'naplok'))
        with open(os.path.join(gy, 'naplok', nev), 'w', encoding='utf-8', newline='\n') as f:
            f.write(tartalom)
        return gy, 'naplok/' + nev

    def _fut(self, nev, tartalom):
        gy, rel = self._gyoker(nev, tartalom)
        return SZ.e48_atado_onallo([rel], root=gy)

    def test_a_z16_7_atado_mintamondata_bukik(self):
        ki = self._fut('F241_Z16_ATADO_7.md', 'Irányadó: a döntésfájl, a 6. átadó, az 5. átadó »Munkamód« szakasza.\n')
        self.assertEqual(len(ki), 1)
        self.assertEqual((ki[0].szabaly, ki[0].sor), ('E48', 1))

    def test_masik_atado_fajlneve_es_az_elozo_atado_bukik(self):
        self.assertTrue(self._fut('F241_Z16_ATADO_8.md', 'Lásd naplok/F241_Z16_ATADO_7.md.\n'))
        self.assertTrue(self._fut('F241_Z16_ATADO_8.md', 'Az előző átadó munkamódja érvényes.\n'))
        self.assertTrue(self._fut('f241_atado_b.md', 'a korábbi átadóban leírt lépések\n'))

    def test_a_z16_3_4_8_atado_hezagai_bukik(self):
        self.assertTrue(self._fut('F241_Z16_ATADO_3.md', 'Az irányadó továbbra is az ATADO_1 (munkamód) és az ATADO_2.\n'))
        self.assertTrue(self._fut('F241_Z16_ATADO_4.md', 'Munkamód: ATADO_1.\n'))
        self.assertTrue(self._fut('F241_Z16_ATADO_8.md', '# Cím\n## Munkamód (a 7. átadó szerint, kiegészítve)\n'))
        self.assertTrue(self._fut('F241_Z16_ATADO_8.md', 'A 7. gazda átadója szerint; a legutóbbi átadó.\n'))

    def test_hamis_pozitivok_atmennek(self):
        self.assertEqual(self._fut('F241_Z16_ATADO_8.md', '4. Átadó előtt: python eszkozok/gepsor.py leszed\n- Átadó előtt a gép sora.\n'), [])
        self.assertEqual(self._fut('F241_Z16_ATADO_8.md', 'A brief: F264_ATADO_ONALLO_BRIEF.md\n'), [])

    def test_onallo_atado_atmegy(self):
        szoveg = ('# Z16 8. átadó\nEz a 8. átadó. Munkamód: egy futás egyszerre.\n'
                  'Jelentés: naplok/F241_jelentes.md; döntés: dontesek/uj/z16.md.\n'
                  'Saját fájl: F241_Z16_ATADO_8.md\n')
        self.assertEqual(self._fut('F241_Z16_ATADO_8.md', szoveg), [])

    def test_tortenet_jelolo_es_nem_atado_fajl_es_teljes_mod(self):
        self.assertEqual(self._fut('F241_Z16_ATADO_8.md', 'A 7. átadó volt a gazda 7. <!-- atado-tortenet -->\n'), [])
        gy, rel = self._gyoker('F241_jelentes.md', 'a 6. átadó\n')
        self.assertEqual(SZ.e48_atado_onallo([rel], root=gy), [])
        gy, rel = self._gyoker('F241_ATADO_8.md', 'a 6. átadó\n')
        self.assertEqual(SZ.e48_atado_onallo(['__TELJES__'], root=gy), [])

    def test_hatokor_kuszob_elotti_atado_nem_bukik_utani_igen(self):
        import datetime
        from unittest import mock
        szoveg = 'Irányadó: a 6. átadó.'+chr(10)
        gy, rel = self._gyoker('F241_Z16_ATADO_9.md', szoveg)
        with mock.patch.object(SZ, '_e48_elso_commit', return_value=datetime.datetime(2026, 12, 5, 23, 59)):
            self.assertEqual(SZ.e48_atado_onallo([rel], root=gy), [])
        with mock.patch.object(SZ, '_e48_elso_commit', return_value=datetime.datetime(2026, 12, 6, 0, 1)):
            self.assertEqual(len(SZ.e48_atado_onallo([rel], root=gy)), 1)
        self.assertIsNone(SZ._e48_elso_commit(gy, rel))   # nem git-repó: új fájlnak számít (ellenőrzött)

    def test_regisztralva(self):
        self.assertEqual(SZ.SZINT['E48'], 'HIBA')
        self.assertIn('E48', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E48', SZ.SZABALY_LEIRAS)
        self.assertIn('E48', SZ.SZABALYOK_FUGGVENYEI)


class E47Teszt(unittest.TestCase):
    """E47: a küszöb-tábla (`adat/lap_kuszob.tsv`) egyezik az `eszkozok/kuszob.py` mai adatból számolt értékével (DT-F241rs)."""

    MOTIVUMOK = 'id\tcim\tforras_study\nA-001\tNagy\tx\nB-001\tKicsi\tx\nC-001\tLap nélküli\tx\n'
    ELOFORDULASOK = ('id\tfo_elofordulas\n' + ''.join('A-001\tcs%d\n' % i for i in range(3))
                     + 'B-001\tcs0\n' + ''.join('C-001\tcs%d\n' % i for i in range(4)))
    PROV = 'scope=lexikonlapos motívumok | forras=eszkozok/kuszob.py | ts=2026-12-04T10:20Z'

    def _gyoker(self, tabla=None):
        gy = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gy)
        os.makedirs(os.path.join(gy, 'adat'))
        os.makedirs(os.path.join(gy, 'lexikon'))
        for nev, tart in (('motivumok.tsv', self.MOTIVUMOK), ('elofordulasok.tsv', self.ELOFORDULASOK)):
            with open(os.path.join(gy, 'adat', nev), 'w', encoding='utf-8', newline='\n') as f:
                f.write(tart)
        for i in ('A-001', 'B-001'):   # a C-001-nek nincs lexikonlapja
            with open(os.path.join(gy, 'lexikon', i + '_TUDOMANYOS.md'), 'w', encoding='utf-8') as f:
                f.write('# lap\n')
        if tabla is not None:
            with open(os.path.join(gy, 'adat', 'lap_kuszob.tsv'), 'w', encoding='utf-8', newline='\n') as f:
                f.write(tabla)
        return gy

    def _tabla(self, a='3\tigen', b='1\tnem', prov=None):
        prov = prov or self.PROV
        return (SZ._kuszob_modul().LAP_KUSZOB_FEJSOR + chr(10) + 'id\tfo_elofordulas\telerte_kuszobot\tproveniencia\n'
                'A-001\t%s\t%s\nB-001\t%s\t%s\n' % (a, prov, b, prov))

    def test_jo_tabla_rendben(self):
        self.assertEqual(SZ.e47_lap_kuszob(root=self._gyoker(self._tabla())), [])

    def test_elrontott_sor_hiba_a_szabalyal(self):
        t = SZ.e47_lap_kuszob(root=self._gyoker(self._tabla(b='1\tigen')))   # 1 fő előfordulás nem érte el a küszöböt
        self.assertEqual(len(t), 1)
        self.assertIn('B-001', t[0].reszlet)
        self.assertIn('küszöb alatti motívumért nem készül munka', t[0].reszlet)
        self.assertIn('szerkesztői döntés', t[0].reszlet)

    def test_hianyzo_sor_hianyzo_tabla_es_rossz_proveniencia(self):
        gy = self._gyoker(self._tabla().replace('B-001\t1\tnem\t' + self.PROV + '\n', ''))
        self.assertIn('nincs sora', ' '.join(x.reszlet for x in SZ.e47_lap_kuszob(root=gy)))
        self.assertIn('hiányzik', ' '.join(x.reszlet for x in SZ.e47_lap_kuszob(root=self._gyoker())))
        t = SZ.e47_lap_kuszob(root=self._gyoker(self._tabla(prov='manual')))
        self.assertEqual(len(t), 2)
        self.assertIn('proveniencia', t[0].reszlet)

    def test_a_ts_nem_szamit(self):
        uj_ts = self.PROV.replace('2026-12-04T10:20Z', '2027-01-01T00:00Z')
        self.assertEqual(SZ.e47_lap_kuszob(root=self._gyoker(self._tabla(prov=uj_ts))), [])

    def test_nem_ez_a_repo_szerkezete_nincs_mit_merni(self):
        gy = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gy)
        self.assertEqual(SZ.e47_lap_kuszob(root=gy), [])

    def test_ir_es_ellenoriz_koruljar(self):
        K = SZ._kuszob_modul()
        gy = self._gyoker()
        irt, valt = K.lap_kuszob_ir(gy)
        self.assertTrue(irt)
        self.assertEqual(len(valt), 2)
        self.assertEqual(K.lap_kuszob_elteresek(gy), [])
        self.assertEqual(SZ.e47_lap_kuszob(root=gy), [])
        self.assertEqual(K.lap_kuszob_ir(gy), (False, []))   # nincs változás: a fájlhoz nem nyúl (a ts stabil)

    def test_lap_motivum_sor_nelkul_es_atirt_fejsor_hiba(self):
        gy = self._gyoker(self._tabla())
        with open(os.path.join(gy, 'lexikon', 'Z-001_TUDOMANYOS.md'), 'w', encoding='utf-8') as f:
            f.write('# lap' + chr(10))
        self.assertIn('nincs motívum-sora', ' '.join(x.reszlet for x in SZ.e47_lap_kuszob(root=gy)))
        gy = self._gyoker(self._tabla().replace('# GENERÁLT', '# kézi'))
        self.assertIn('fejsor', ' '.join(x.reszlet for x in SZ.e47_lap_kuszob(root=gy)))

    def test_a_valodi_repo_egyezik(self):
        self.assertEqual([x.reszlet for x in SZ.e47_lap_kuszob()], [])

    def test_regisztralva(self):
        self.assertEqual(SZ.SZINT['E47'], 'HIBA')
        self.assertIn('E47', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E47', SZ.SZABALY_LEIRAS)
        self.assertIn('E47', SZ.SZABALYOK_FUGGVENYEI)


class E50Teszt(unittest.TestCase):
    """E50: a szerkesztő szó szerinti idézete a védett szabályfájlból nem eshet ki (F295)."""

    IDEZET = 'a generált hibát a generátorban javítsd és kapuval őrizd'
    REGI = ('# Szabály\n\nA szerkesztő, 2026-11-03: „%s”, laponként nem foltozunk.\n'
            'Más sor, rövid „idézet” szerkesztő nélkül.\n' % IDEZET)

    def _repo(self, fajlok):
        gy = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gy)
        self._git(gy, 'init', '-q', '-b', 'main')
        self._ir(gy, fajlok)
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', 'alap')
        return gy

    def _git(self, gy, *a):
        subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@invalid'] + list(a), cwd=gy, check=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def _ir(self, gy, fajlok):
        for rel, szoveg in fajlok.items():
            ut = os.path.join(gy, *rel.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(szoveg)

    def _fut(self, gy, valtozas, torol=()):
        self._git(gy, 'checkout', '-q', '-b', 'ag')
        self._ir(gy, valtozas)
        for rel in torol:
            os.remove(os.path.join(gy, *rel.split('/')))
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', 'valtozas')
        return SZ.e50_szerkesztoi_idezet('main', 'ag', root=gy)

    def test_kivett_idezet_bukik(self):
        gy = self._repo({'CSAPDAK.md': self.REGI})
        ki = self._fut(gy, {'CSAPDAK.md': '# Szabály\n\nA szerkesztő kérte, hogy ne foltozzunk laponként.\n'})
        self.assertEqual([t.szabaly for t in ki], ['E50'])
        self.assertEqual(ki[0].fajl, 'CSAPDAK.md')

    def test_atirt_idezet_bukik(self):
        gy = self._repo({'IRANY.md': self.REGI})
        ki = self._fut(gy, {'IRANY.md': self.REGI.replace('javítsd', 'javítsad')})
        self.assertEqual(len(ki), 1)

    def test_rovidites_az_idezeten_belul_bukik(self):
        gy = self._repo({'MUNKAMENET.md': self.REGI})
        ki = self._fut(gy, {'MUNKAMENET.md': self.REGI.replace(' és kapuval őrizd', '')})
        self.assertEqual(len(ki), 1)

    def test_athelyezett_idezet_hivatkozassal_atmegy(self):
        gy = self._repo({'CSAPDAK.md': self.REGI})
        ki = self._fut(gy, {'CSAPDAK.md': '# Szabály\n\nA szerkesztő kérése: l. `naplok/F9_IRANYITAS.md`.\n',
                            'naplok/F9_IRANYITAS.md': 'A szerkesztő: „%s”\n' % self.IDEZET})
        self.assertEqual(ki, [])

    def test_athelyezett_idezet_hivatkozas_nelkul_bukik(self):
        gy = self._repo({'CSAPDAK.md': self.REGI})
        ki = self._fut(gy, {'CSAPDAK.md': '# Szabály\n\nÜres.\n',
                            'naplok/F9_IRANYITAS.md': 'A szerkesztő: „%s”\n' % self.IDEZET})
        self.assertEqual(len(ki), 1)
        self.assertIn('hivatkozást nem vett fel', ki[0].reszlet)

    def test_azonos_fajlon_belul_athelyezett_idezet_atmegy(self):
        gy = self._repo({'IRANY.md': self.REGI})
        ki = self._fut(gy, {'IRANY.md': '# Új hely\n\nSzerkesztő: „%s”\n' % self.IDEZET})
        self.assertEqual(ki, [])

    def test_torolt_fajl_masutt_megmaradt_idezettel_atmegy(self):
        gy = self._repo({'F9_REGI_BRIEF.md': self.REGI})
        ki = self._fut(gy, {'archivum/F9_REGI_BRIEF.md': self.REGI}, torol=['F9_REGI_BRIEF.md'])
        self.assertEqual(ki, [])

    def test_torolt_fajl_idezettel_bukik(self):
        gy = self._repo({'F9_REGI_BRIEF.md': self.REGI})
        ki = self._fut(gy, {'NAPLO.md': 'semmi\n'}, torol=['F9_REGI_BRIEF.md'])
        self.assertEqual(len(ki), 1)

    def test_nem_szerkesztoi_vagy_rovid_idezet_kimarad(self):
        gy = self._repo({'CSAPDAK.md': 'A „határ nem a meghatározás” elve; a szerkesztő „igen” szava.\n'})
        ki = self._fut(gy, {'CSAPDAK.md': 'Üres.\n'})
        self.assertEqual(ki, [])

    def test_nem_vedett_fajl_kimarad(self):
        gy = self._repo({'naplok/jegyzet.md': self.REGI})
        self.assertEqual(self._fut(gy, {'naplok/jegyzet.md': 'Üres.\n'}), [])

    def test_hozzaadott_idezet_es_mas_valtozas_atmegy(self):
        gy = self._repo({'CSAPDAK.md': self.REGI})
        ki = self._fut(gy, {'CSAPDAK.md': self.REGI + 'A szerkesztő: „egy új és hosszú szerkesztői mondat”\n'})
        self.assertEqual(ki, [])

    def test_teljes_modban_nincs_mit_merni(self):
        self.assertEqual(SZ.e50_szerkesztoi_idezet(None, None), [])

    def test_memoria_fokonyv(self):
        M = SZ._szerkesztoi_idezet_modul()
        gy = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gy)
        self._ir(gy, {'MEMORY.md': 'A szerkesztő: „%s” — l. archivum/a.md\n' % self.IDEZET})
        self.assertEqual(M.memoria_hibak(gy), [])          # főkönyv nélkül nincs mihez mérni
        self.assertEqual(M.memoria_rogzit(gy), 1)
        self.assertEqual(M.memoria_hibak(gy), [])
        self._ir(gy, {'MEMORY.md': 'Karcsúsított sor, idézet nélkül.\n'})
        self.assertEqual(len(M.memoria_hibak(gy)), 1)       # kiesett
        self._ir(gy, {'MEMORY.md': 'Karcsúsított; l. archivum/a.md és archivum/a.md\n',
                      'archivum/a.md': 'A szerkesztő: „%s”\n' % self.IDEZET})
        self.assertEqual(M.memoria_hibak(gy), [])           # átkerült, hivatkozik

    def test_meglevo_hivatkozas_nem_szamit_ujnak(self):
        # a régi hely már említette a fájlt: az áthelyezés új hivatkozás nélkül nem védett
        regi = self.REGI + 'L. még `naplok/F9_IRANYITAS.md`.\n'
        gy = self._repo({'CSAPDAK.md': regi})
        ki = self._fut(gy, {'CSAPDAK.md': '# Szabály\n\nL. még `naplok/F9_IRANYITAS.md`.\n',
                            'naplok/F9_IRANYITAS.md': 'A szerkesztő: „%s”\n' % self.IDEZET})
        self.assertEqual(len(ki), 1)

    def test_tobbszor_megnevezett_fajl_atmegy(self):
        regi = self.REGI + 'L. még `naplok/F9_IRANYITAS.md`.\n'
        gy = self._repo({'CSAPDAK.md': regi})
        ki = self._fut(gy, {'CSAPDAK.md': '# Szabály\n\nL. `naplok/F9_IRANYITAS.md` és `naplok/F9_IRANYITAS.md`.\n',
                            'naplok/F9_IRANYITAS.md': 'A szerkesztő: „%s”\n' % self.IDEZET})
        self.assertEqual(ki, [])

    def test_pontosvesszo_nem_mondathatar(self):
        gy = self._repo({'IRANY.md': 'A szerkesztő döntése; B47: „egy hosszabb szerkesztői mondat”\n'})
        ki = self._fut(gy, {'IRANY.md': 'Üres.\n'})
        self.assertEqual(len(ki), 1)

    def test_uj_mondat_megszakitja_a_kotest(self):
        gy = self._repo({'IRANY.md': 'A szerkesztő dönt. Az MI-nyilatkozat mondata („adatbázis és szócikkek MI-segített gyűjteménye”)\n'})
        ki = self._fut(gy, {'IRANY.md': 'Üres.\n'})
        self.assertEqual(ki, [])

    def test_szerkesztobizottsag_nem_szerkeszto(self):
        gy = self._repo({'IRANY.md': 'Külső szerkesztőbizottság nélkül „motívum-adatbázis szócikkekkel” a név\n'})
        ki = self._fut(gy, {'IRANY.md': 'Üres.\n'})
        self.assertEqual(ki, [])

    def test_rovid_de_haromszavas_idezet_vedett(self):
        gy = self._repo({'CSAPDAK.md': 'A szerkesztő, 2026-11-03: „ez nagy hiba”, és ennyi.\n'})
        ki = self._fut(gy, {'CSAPDAK.md': 'Üres.\n'})
        self.assertEqual(len(ki), 1)

    def test_memoria_meglevo_hivatkozas_nem_szamit_ujnak(self):
        M = SZ._szerkesztoi_idezet_modul()
        gy = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gy)
        self._ir(gy, {'MEMORY.md': 'A szerkesztő: „%s” — l. archivum/a.md\n' % self.IDEZET, 'archivum/a.md': 'Régi.\n'})
        M.memoria_rogzit(gy)
        self._ir(gy, {'MEMORY.md': 'Karcsú; l. archivum/a.md\n',
                      'archivum/a.md': 'A szerkesztő: „%s”\n' % self.IDEZET})
        self.assertEqual(len(M.memoria_hibak(gy)), 1)

    def test_a_kapu_regisztralva_van(self):
        self.assertEqual(SZ.SZINT['E50'], 'HIBA')
        self.assertIn('E50', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E50', SZ.SZABALY_LEIRAS)


class E52Teszt(unittest.TestCase):
    """E52: a B19 regresszió engedélytáblájának séma- és FK-kapuja (F241-K57; SEMA 2.99)."""

    UJ_FEJ = '\t'.join(SZ.E52_UJ_FEJLEC)
    REGI_FEJ = '\t'.join(SZ.E52_REGI_FEJLEC)
    HIBAOK_FEJ = 'ok_id\tleiras\tlanc_pont\tszamlalo\telotte\tutana\tallapot\tproveniencia'

    def _repo(self, engedely=None, okok=('OK-A', 'OK-B')):
        gy = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gy)
        fajlok = {}
        if engedely is not None:
            fajlok[SZ.E52_ENGEDELY] = engedely
        if okok is not None:
            fajlok['adat/hibaokok.tsv'] = '# teszt\n' + self.HIBAOK_FEJ + '\n' + ''.join(
                '%s\tl\tgenerator\tx\t1\t0\tnyitott\tmanual\n' % o for o in okok)
        for rel, szoveg in fajlok.items():
            ut = os.path.join(gy, *rel.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(szoveg)
        return gy

    def _tabla(self, *sorok, fej=None):
        return '# teszt\n' + (fej or self.UJ_FEJ) + '\n' + ''.join('\t'.join(s) + '\n' for s in sorok)

    JO = ('E1', 'TUDOMANYOS', '*', 'OK-A', 'ok', '*', '*', '2', 'D26', 'manual')

    def _fut(self, *sorok, **kw):
        return SZ.e52_engedely_sema(root=self._repo(self._tabla(*sorok), **kw))

    def test_jo_uj_sema_nem_ad_talalatot(self):
        self.assertEqual(self._fut(self.JO), [])
        self.assertEqual(self._fut(self.JO[:3] + ('OK-B', 'minta', 'a', 'b', '1', 'DT1', 'scope=x | forras=y | ts=z')), [])

    def test_ures_uj_sema_rendben(self):
        self.assertEqual(self._fut(), [])
        self.assertEqual(self._fut(okok=None), [])   # sor nincs, az FK-tábla sem kell

    def test_nincs_engedelyfajl_rendben(self):
        self.assertEqual(SZ.e52_engedely_sema(root=self._repo(None)), [])

    def test_regi_sema_az_ujraalapozasig_elfogadott(self):
        regi = self._tabla(('S1', 'TUDOMANYOS', '*', 'GK-07', 'sor', 'aaaa', 'bbbb', '1', 'ok'), fej=self.REGI_FEJ)
        self.assertEqual(SZ.e52_engedely_sema(root=self._repo(regi)), [])

    def test_ismeretlen_ok_id_bukik(self):
        ki = self._fut(self.JO[:3] + ('OK-X',) + self.JO[4:])
        self.assertEqual([t.szabaly for t in ki], ['E52'])
        self.assertIn('ismeretlen `ok_id`', ki[0].reszlet)

    def test_sor_kotes_bukik(self):
        ki = self._fut(self.JO[:4] + ('sor', 'aaaa', 'bbbb') + self.JO[7:])
        self.assertEqual(len(ki), 1)
        self.assertIn('`sor` kötés megszűnt', ki[0].reszlet)

    def test_hianyzo_hibaok_tabla_bukik(self):
        ki = self._fut(self.JO, okok=None)
        self.assertEqual(len(ki), 1)
        self.assertIn('FK nem ellenőrizhető', ki[0].reszlet)

    def test_rossz_mezok_bukik(self):
        self.assertIn('mezőszám', self._fut(self.JO[:9])[0].reszlet)
        self.assertIn('elvart_db', self._fut(self.JO[:7] + ('-1',) + self.JO[8:])[0].reszlet)
        self.assertIn('dontes_ref', self._fut(self.JO[:8] + ('',) + self.JO[9:])[0].reszlet)
        self.assertIn('proveniencia', self._fut(self.JO[:9] + ('ellenőrizve',))[0].reszlet)

    def test_regex_unicode_szamjegy_es_fajl_bukik(self):
        self.assertIn('reguláris', self._fut(self.JO[:5] + ('(', '*') + self.JO[7:])[0].reszlet)
        self.assertIn('reguláris', self._fut(self.JO[:4] + ('minta', '[', 'x') + self.JO[7:])[0].reszlet)
        self.assertIn('elvart_db', self._fut(self.JO[:7] + ('²',) + self.JO[8:])[0].reszlet)
        self.assertIn('`fajl`', self._fut(('E1', 'LAP') + self.JO[2:])[0].reszlet)
        self.assertEqual(self._fut(self.JO[:5] + ('-', '*') + self.JO[7:]), [])

    def test_ismetlodo_id_bukik(self):
        ki = self._fut(self.JO, self.JO)
        self.assertEqual(len(ki), 1)
        self.assertIn('ismétlődik', ki[0].reszlet)

    def test_ismeretlen_fejlec_bukik(self):
        rossz = self._tabla(self.JO[:9], fej='id\tfajl\tszakasz\tok')
        ki = SZ.e52_engedely_sema(root=self._repo(rossz))
        self.assertEqual(len(ki), 1)
        self.assertIn('sem a régi, sem az új', ki[0].reszlet)

    def test_a_kapu_regisztralva_van(self):
        self.assertEqual(SZ.SZINT['E52'], 'HIBA')
        self.assertIn('E52', SZ.FAJLSZINTU_SZABALYOK)
        self.assertIn('E52', SZ.SZABALY_LEIRAS)

    def test_a_futtat_bekotese(self):
        with open(os.path.join(os.path.dirname(SZ.__file__), 'futtat.py'), encoding='utf-8') as f:
            self.assertIn("nyers['E52'] = SZ.e52_engedely_sema()", f.read())


class _GitRepoTeszt(unittest.TestCase):
    """Közös segéd az E53/E54 tesztekhez: ideiglenes git-repó `main` (alap) és `ag` (változás) ággal."""

    def _repo(self, fajlok):
        gy = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, gy)
        self._git(gy, 'init', '-q', '-b', 'main')
        self._ir(gy, fajlok)
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', 'alap')
        return gy

    def _git(self, gy, *a):
        subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@invalid'] + list(a), cwd=gy, check=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def _ir(self, gy, fajlok):
        for rel, szoveg in fajlok.items():
            ut = os.path.join(gy, *rel.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(szoveg)

    def _ag(self, gy, valtozas):
        self._git(gy, 'checkout', '-q', '-b', 'ag')
        self._ir(gy, valtozas)
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', 'valtozas')


class E53Teszt(_GitRepoTeszt):
    """E53: a döntésfájlban bejelentett `Régi alak` nem marad a szabályfájlokban (D44; a #1288 esete)."""

    DONTES = 'dontesek/uj/f241_valami.md'
    ALAP = {'CLAUDE.md': '# Belépés\n\n10. **Kontextus-plafon:** átadó 600 ezernél.\n',
            'MUNKAMENET.md': '# Menet\n\nA gazda a küszöbnél (300 ezer) ír átadót.\n',
            'IRANY.md': '# Irány\n',
            '.claude/commands/csere.md': 'A csere 600 ezernél indul.\n'}

    def _fut(self, valtozas):
        gy = self._repo(self.ALAP)
        self._ag(gy, valtozas)
        return SZ.e53_szabalymaradek('main', 'ag', root=gy)

    def test_1288_bent_maradt_regi_alak_hiba(self):
        # a döntés átírja a plafont, a CLAUDE.md-t javítja, a parancsfájlban viszont bent marad a „600 ezer”
        ki = self._fut({self.DONTES: '| DT-F241x | plafon | Régi alak: „600 ezernél”. Új: 300 ezer |\n',
                        'CLAUDE.md': '# Belépés\n\n10. **Kontextus-plafon:** átadó 300 ezernél.\n'})
        self.assertEqual([(t.szabaly, t.szint, t.fajl, t.sor) for t in ki], [('E53', 'HIBA', '.claude/commands/csere.md', 1)])
        self.assertIn('600 ezernél', ki[0].reszlet)

    def test_mindenhol_atirva_rendben(self):
        ki = self._fut({self.DONTES: 'Régi alak: „600 ezernél”\n',
                        'CLAUDE.md': 'új\n', '.claude/commands/csere.md': 'A csere 300 ezernél indul.\n'})
        self.assertEqual(ki, [])

    def _fut_ketto(self, parancs):
        return self._fut({self.DONTES: 'Régi alak: „600 ezernél”\n', 'CLAUDE.md': 'új\n', '.claude/commands/csere.md': parancs})

    def test_idezeten_beluli_elofordulas_torteneti_kivetel(self):
        self.assertEqual(self._fut_ketto('A D44 régi szabálya („600 ezernél”) megszűnt.\nA csere 300-nál indul.\n'), [])

    def test_felulirhato_sor_nem_ment(self):
        # a #1288 mintája: a sorban „felülírható” áll, de a régi alak idézeten kívül: HIBA
        ki = self._fut_ketto('A küszöb felülírható, alapértéke 600 ezernél van.\n')
        self.assertEqual([t.szint for t in ki], ['HIBA'])

    def test_idezett_es_nem_idezett_elofordulas_egy_sorban_hiba(self):
        ki = self._fut_ketto('Régi „600 ezernél”, de ma is 600 ezernél cserélünk.\n')
        self.assertEqual([t.szint for t in ki], ['HIBA'])

    def test_felulir_szo_idezet_nelkul_nem_ment(self):
        ki = self._fut_ketto('A D44 felülírja a régi 600 ezernél szabályt.\n')
        self.assertEqual([t.szint for t in ki], ['HIBA'])

    def test_tobb_regi_alak_egy_dontesben(self):
        ki = self._fut({self.DONTES: 'Régi alak: „600 ezernél”\nRégi alak: „(300 ezer)”\n'})
        self.assertEqual(sorted((t.fajl, t.sor) for t in ki),
                         [('.claude/commands/csere.md', 1), ('CLAUDE.md', 3), ('MUNKAMENET.md', 3)])

    def test_torolt_sor_bejelentes_nelkul_figyelmeztetes(self):
        ki = self._fut({'CLAUDE.md': '# Belépés\n'})
        self.assertEqual([(t.szabaly, t.szint, t.fajl) for t in ki], [('E53', 'FIGYELMEZTETES', 'CLAUDE.md')])
        self.assertIn('jelentsd be a régi alakot', ki[0].reszlet)

    def test_torolt_sor_bejelentessel_nem_figyelmeztet(self):
        ki = self._fut({'CLAUDE.md': '# Belépés\n', self.DONTES: 'Régi alak: „kontextus-plafon”\n'})
        self.assertEqual(ki, [])

    def test_nem_szabalyfajl_valtozasa_nem_zaj(self):
        self.assertEqual(self._fut({'naplok/x.md': 'valami\n'}), [])
        self.assertEqual(SZ.e53_szabalymaradek(None, None), [])

    def test_regi_dontesfajl_valtozatlanul_nem_szamit(self):
        # a base-ben már álló, a PR által nem érintett döntésfájl Régi alak sora nem vizsgált
        alap = dict(self.ALAP)
        alap[self.DONTES] = 'Régi alak: „600 ezernél”\n'
        gy = self._repo(alap)
        self._ag(gy, {'naplok/x.md': 'valami\n'})
        self.assertEqual(SZ.e53_szabalymaradek('main', 'ag', root=gy), [])


class E54Teszt(_GitRepoTeszt):
    """E54: a vitatott-forrás sor ellenőrzése az összefoglaló mai lenyomatát hordozza (D44; a #1290 esete)."""

    FEJ = 'motivum\tpont\tosszefoglalo\tellenorzes\n'
    L = None

    def setUp(self):
        self.L = SZ._vitatott_lenyomat_modul()

    def _sor(self, pont, osszefoglalo, ellenorzes):
        return 'HAMART-001\t%s\t%s\t%s\n' % (pont, osszefoglalo, ellenorzes)

    def _fut(self, alap, uj):
        gy = self._repo({SZ.E54_TABLA: '# c\n' + self.FEJ + alap})
        self._ag(gy, {SZ.E54_TABLA: '# c\n' + self.FEJ + uj})
        return SZ.e54_vitatott_lenyomat('main', 'ag', root=gy)

    def _ell(self, osszefoglalo):
        return 'Sonnet 5.5, 2026-12-20, rendben ' + self.L.jeloles(osszefoglalo)

    def test_lenyomat_alakja(self):
        j = self.L.jeloles('próba')
        self.assertRegex(j, r'^\[összefoglaló-lenyomat: [0-9a-f]{8}\]$')
        self.assertEqual(j, self.L.jeloles('próba'))
        self.assertNotEqual(j, self.L.jeloles('próba.'))

    def test_uj_sor_jo_lenyomattal_rendben(self):
        self.assertEqual(self._fut('', self._sor('A', 'Egy mondat.', self._ell('Egy mondat.'))), [])

    def test_uj_sor_lenyomat_nelkul_hiba(self):
        ki = self._fut('', self._sor('A', 'Egy mondat.', 'Sonnet 5.5, rendben'))
        self.assertEqual([(t.szabaly, t.szint, t.fajl) for t in ki], [('E54', 'HIBA', SZ.E54_TABLA)])
        self.assertIn('HAMART-001 / A', ki[0].reszlet)
        self.assertIn(self.L.lenyomat('Egy mondat.'), ki[0].reszlet)

    def test_1290_osszefoglalo_a_jelolés_utan_valtozott_hiba(self):
        regi = 'Régi összefoglaló.'
        # a base-ben a sor helyes jelöléssel áll; az ág az összefoglalót átírja, a régi jelölés marad
        ki = self._fut(self._sor('A', regi, self._ell(regi)), self._sor('A', 'Új összefoglaló.', self._ell(regi)))
        self.assertEqual(len(ki), 1)
        self.assertIn('nem egyezik', ki[0].reszlet)
        # új sor ugyanezzel (régi jelölés, új szöveg) szintén hiba
        self.assertEqual(len(self._fut('', self._sor('A', 'Új összefoglaló.', self._ell(regi)))), 1)
        # frissített jelöléssel rendben
        self.assertEqual(self._fut(self._sor('A', regi, self._ell(regi)),
                                   self._sor('A', 'Új összefoglaló.', self._ell('Új összefoglaló.'))), [])

    def test_valtozatlan_regi_sor_mentes(self):
        regi = self._sor('A', 'Régi.', 'Opus, 2026-11-11, rendben')
        self.assertEqual(self._fut(regi, regi + self._sor('B', 'Új.', self._ell('Új.'))), [])

    def test_regi_sor_ellenorzes_valtozasa_lenyomatot_kivan(self):
        ki = self._fut(self._sor('A', 'Régi.', 'Opus, rendben'), self._sor('A', 'Régi.', 'Opus, újra nézte'))
        self.assertEqual(len(ki), 1)

    def test_ures_ellenorzes_mentes(self):
        self.assertEqual(self._fut('', self._sor('A', 'Hiány-sor.', '')), [])

    def test_nincs_base_vagy_tabla(self):
        self.assertEqual(SZ.e54_vitatott_lenyomat(None, None), [])
        gy = self._repo({'x.md': 'x\n'})
        self._ag(gy, {'y.md': 'y\n'})
        self.assertEqual(SZ.e54_vitatott_lenyomat('main', 'ag', root=gy), [])


class E55Teszt(_GitRepoTeszt):
    """E55: MiniMax-feladat PR-ban a kód-/adatcommit `Co-Authored-By: MiniMax-M4` sort hordoz (F241-NEGY-KAPU)."""

    MM = 'Co-Authored-By: MiniMax-M4 <noreply@minimax.io>'
    CL = 'Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>'
    PR = {'labels': ['minimax'], 'body': ''}

    def _commit(self, gy, fajlok, uzenet):
        self._ir(gy, fajlok)
        self._git(gy, 'add', '-A')
        self._git(gy, 'commit', '-q', '-m', uzenet)

    def _fut(self, commitok, pr_jel=None):
        """commitok: [(fajlok, üzenet), ...] a `ag` ágon; a visszatérés az E55 találatai."""
        gy = self._repo({'README.md': 'x\n'})
        self._git(gy, 'checkout', '-q', '-b', 'ag')
        for fajlok, uzenet in commitok:
            self._commit(gy, fajlok, uzenet)
        return SZ.e55_minimax_commit('main', 'ag', self.PR if pr_jel is None else pr_jel, root=gy)

    def test_kod_claude_jelolessel_hiba(self):
        ki = self._fut([({'eszkozok/szamlalo.py': 'x = 1\n'}, 'F241: kod\n\n' + self.CL)])
        self.assertEqual([(t.szabaly, t.szint, t.fajl) for t in ki], [('E55', 'HIBA', 'eszkozok/szamlalo.py')])
        self.assertIn('Co-Authored-By: MiniMax-M4', ki[0].reszlet)

    def test_adat_jeloles_nelkul_hiba(self):
        for ut in ('adat/jeloltek.tsv', 'konkordancia/x.tsv'):
            ki = self._fut([({ut: 'a\tb\n'}, 'F241: adat')])
            self.assertEqual([t.fajl for t in ki], [ut], ut)

    def test_minimax_jelolessel_rendben(self):
        self.assertEqual(self._fut([({'eszkozok/szamlalo.py': 'x\n', 'adat/jeloltek.tsv': 'a\n'}, 'F241: kod\n\n' + self.MM)]), [])

    def test_merce_fajlok_claude_commitja_rendben(self):
        merce = {'eszkozok/teszt_szamlalo.py': 't\n', 'eszkozok/ellenorzes/tesztek/test_x.py': 't\n',
                 'naplok/K54_meres/X__2026-12-20.tsv': 'a\n', 'naplok/jelentes.md': 'x\n'}
        self.assertEqual(self._fut([(merce, 'F241: merce\n\n' + self.CL)]), [])

    def test_vegyes_commit_hiba_csak_a_rossz(self):
        ki = self._fut([({'eszkozok/teszt_a.py': 't\n'}, 'teszt\n\n' + self.CL),
                        ({'eszkozok/a.py': 'a\n'}, 'kod\n\n' + self.CL),
                        ({'eszkozok/b.py': 'b\n'}, 'kod\n\n' + self.MM)])
        self.assertEqual([t.fajl for t in ki], ['eszkozok/a.py'])

    def test_nem_minimax_pr_nincs_meres(self):
        for pr in ({'labels': ['egyeb'], 'body': 'Mérce · Állapot\nMiniMax-feladat'}, {'labels': [], 'body': ''}, None):
            self.assertEqual(self._fut([({'eszkozok/a.py': 'a\n'}, 'kod\n\n' + self.CL)], pr_jel=pr if pr is not None else {}), [], pr)

    def test_pr_jeloles(self):
        self.assertTrue(SZ.e55_minimax_pr({'labels': ['MiniMax'], 'body': ''}))
        self.assertTrue(SZ.e55_minimax_pr({'labels': [], 'body': '\nMiniMax-feladat · számláló\nmásik sor'}))
        self.assertTrue(SZ.e55_minimax_pr({'labels': [], 'body': '**MiniMax-feladat**'}))
        self.assertFalse(SZ.e55_minimax_pr({'labels': [], 'body': 'Mérce\nMiniMax-feladat'}))
        self.assertFalse(SZ.e55_minimax_pr(None))

    def test_ut_besorolas(self):
        for f in ('eszkozok/a.py', 'eszkozok/ellenorzes/szabalyok.py', 'adat/x.tsv', 'konkordancia/y.tsv'):
            self.assertTrue(SZ.e55_kod_vagy_adat(f), f)
        for f in ('eszkozok/teszt_a.py', 'eszkozok/ellenorzes/tesztek/test_a.py', 'naplok/x.tsv', 'CLAUDE.md', 'adat/SEMA.md', 'eszkozok/x.json'):
            self.assertFalse(SZ.e55_kod_vagy_adat(f), f)

    def test_nincs_base(self):
        self.assertEqual(SZ.e55_minimax_commit(None, None, self.PR), [])

    def test_szabaly_nyilvantartva(self):
        self.assertEqual(SZ.SZINT['E55'], 'HIBA')
        self.assertIn('E55', SZ.SZABALY_LEIRAS)
        self.assertIn('E55', SZ.FAJLSZINTU_SZABALYOK)


class EloPrJelTeszt(unittest.TestCase):
    """A futtat.py `elo_pr_jel` segédje: a PR címkéi és leírása a `gh pr view`-ból."""

    class _P:
        def __init__(self, kod, ki, hiba=b''):
            self.returncode, self.stdout, self.stderr = kod, ki, hiba

    def test_jo(self):
        import futtat as F
        ki = F.elo_pr_jel('pull_request', '12', lambda sz: self._P(0, '{"labels":[{"name":"minimax"}],"body":"MiniMax-feladat"}'.encode()), lambda t: None)
        self.assertEqual(ki, {'labels': ['minimax'], 'body': 'MiniMax-feladat'})

    def test_nincs_pr_vagy_hiba_none(self):
        import futtat as F
        self.assertIsNone(F.elo_pr_jel('push', '12', lambda sz: None, lambda t: None))
        self.assertIsNone(F.elo_pr_jel('pull_request', '', lambda sz: None, lambda t: None))
        self.assertIsNone(F.elo_pr_jel('pull_request', '12', lambda sz: self._P(1, b'', b'nincs token'), lambda t: None))
        self.assertIsNone(F.elo_pr_jel('pull_request', '12', lambda sz: self._P(0, b'nem json'), lambda t: None))


if __name__ == '__main__':
    unittest.main()
