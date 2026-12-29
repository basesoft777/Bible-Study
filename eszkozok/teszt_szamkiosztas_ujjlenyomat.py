#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_szamkiosztas_ujjlenyomat.py -- a szamkiosztas proza-ujjlenyomat-frissitese (adat/proza_forras.tsv, E41).
A valodi belepesi pontot (`szamkiosztas.py --ir --gyoker`) futtatja ideiglenes mappaban, az eredmenyt a
`proza_allitas.frissesseg` hibaszama igazolja.

Futtatas a repo gyokerebol:
    python eszkozok/teszt_szamkiosztas_ujjlenyomat.py
"""

import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _ITT)

import proza_allitas as PA  # noqa: E402
import szamkiosztas as SK  # noqa: E402

TABLA = 'adat/proza_forras.tsv'
MEGJEGYZES = '# megjegyzes: DT-F9a  szamkiosztas-kihagy'
FEJ = '\t'.join(PA.FRISS_FEJ)
ALAP_DONTESEK = '# DONTESEK\n\n| # | Feladat |\n|---|---|\n| DT1 | egy |\n| DT-F9a | uj |\n'
MONDAT = 'A lánc három szóból áll.'

# 2026-12-28: valodi sorok a 3e0fa9e8a (csere elott), 7c9a677ba (robot) es 16e442f1a (kezi javitas) commitokbol
J_FEJ = 'id\tigehely\tforras_kereses\tdontes\tindoklas\tkaroli_szo\tazonositas_modja\tmegbizhatosag\tdatum\tjelolt_tipus\tcel_id\tcel_igehely\tcel_alpont\tdontes_ref'
J_SOROK = [
    'HAMART-001\t2Móz 32:7\tF123 U1 teljesség-mérés, Strong-háló, blokk-sor (DT564 minta): 11 vers, a sor igehelye a blokk egy verse; a lista: naplok/F123_teljesseg_HAMART-001_blokkok.tsv (halo=strong, blokk=H7843/szovetseges), naplok/F123_teljesseg_HAMART-001.md | scope=TAHOT-teljes: strong=H7843, a megnyitott vers szerint | forras=TAHOT_kivonat.tsv, Karoli_1908.tsv | ts=2026-12-28\telutasítva\tÖsszesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a romlás igéje, a שָׁחַת (sáchat) ezekben a versekben a szövetséges nép hűtlenségét nevezi meg. Hiányzik belőlük az, ami a Zsolt 14:1 és 53:2 helyeit az 1Móz 6:12-höz köti: az egyetemes ítélet („nincs, a ki jót cselekedjék”) és Isten tekintete az egész emberiségre; a versek nem a Genezis romlás-mondatára utalnak vissza.\t\t\t\t2026.12.28\telofordulas\t\t\t\tDT-F241dnm',
    'ISTENTISZT-001\t1Móz 1:5\tF123 U1 teljesség-mérés, Károli-szó háló, szótár (BDB H7121, Thayer G1941) háló, blokk-kizárás (DT564 minta): 253 vers, az első itt; a lista: naplok/F123_teljesseg_ISTENTISZT-001_blokkok.tsv (blokk=qara_nev_nelkul), naplok/F123_teljesseg_ISTENTISZT-001.md | scope=ISTENTISZT-001 ELTÉRÉS × TAHOT_kivonat.tsv+TAGNT_kivonat.tsv (tokensorrend) | forras=naplok/F123_ISTTELJ_meres.py, naplok/F123_TUD1B_isttelj_sorok.py | ts=2026-11-04T07:34Z\telutasítva\tÖsszesítő sor 253 versre (az első itt áll): a קָרָא (kárá, hív, kiált) igéje a név, a שֵׁם (sém) nélkül áll a versben: hívás, kiáltás, hirdetés, meghívás, olvasás („olvas”) vagy nevezés („nevez”), a név segítségül hívása nélkül. A motívumhoz az a vers tartozik, amelyben a név segítségül hívásának nyelvi szerkezete áll, és a név helyén az Úr megnevezése: a héberben a קָרָא (kárá) ige a בְּשֵׁם (besém, »a nevén«) vonzattal, a görögben az ἐπικαλέω (epikaleó) ige az ὄνομα (onoma) szóval. Ahol a név helyén csak névmási rag áll („nevedet”), az a vers nem tartozik ide. Kimondott kivétel a Kármel-hegyi jelenet (1Kir 18:25–26), ahol a név után „a ti istenteknek” (18:25), illetve a Baál neve (18:26) áll, ellenpontként. Ezért egyik sem tartozik ide.\thív\t\t\t2026.11.04\telofordulas\t\t\t\tnaplok/F123_teljesseg_ISTENTISZT-001.md 2. szakasz · naplok/F123_teljesseg_ISTENTISZT-001_blokkok.tsv (blokk=qara_nev_nelkul) · DT-F241kelof · DT-F241dnm · DT-F241dnp',
]
J_TABLA = [
    'HAMART-001\tA szókeresés verseiből 575-ben a lánc négy szava (a bűn, a föld, a romlás és az erőszak) a láncra való visszautalás nélkül áll: 564-ben általános használatban, 11-ben a szövetséges nép hűtlenségére; ezeket egy célzott együttállás-keresés is átnézte (a föld színe és néhány kiválasztott pusztító ige együtt; a romlás igéje és a föld; az erőszak és a föld; a bűn és a föld), és a 38 találat közül egy sem került a listára; az 1Móz 7:4, 7:23 és a Sof 1:2-3 ugyanebből a keresésből már korábban felkerült.\tadat/jeloltek.tsv\tid=HAMART-001 & igehely=2Móz 32:7\t8c0d5d44f585827f4f2fe86be64650dc992ff87f1fcaf69866aa740deb5b0567',
    'ISTENTISZT-001\tA kereszthivatkozás-gyűjteményekből átvett helyekkel és a görög fordítás és a görög ige külön keresésével együtt 582 verset vizsgált meg a lista; ebből 468 csoportosan, közös ok miatt esett ki (legtöbbször azért, mert a hívás igéje a név nélkül áll, vagy mert a két szó elnevezést mond ki), 94 egyenként, indokkal, és 20 tartozik a motívumhoz.\tadat/jeloltek.tsv\tid=ISTENTISZT-001 & igehely=1Móz 1:5\t2c742fbf2f5455104934e9842a1702ba0732778f6b462239aade3c3645ad7d81',
]
# a 16e442f1a tablajanak hash-ei ugyanerre a ket sorra
J_UJ_HASH = [
    '0aadb18c21d463014b68ac77916b6d1e5ee66734e9c99b6abe81744e0d3b24f2',
    '1cf3dfc14340da6b29e44400e3988d032f9eef55c9506bdce4b4f77659f71b80',
]
# a 7c9a677ba uzenetenek helyorzoi DT1308-tol DT1398-ig, sorrendben (a DT-F241 utani vegzodes)
J_VEGZODESEK = (
    'fpa fpb fpc fpd fpe fpf fpg fph fla isma ismb ismc '
    'ismd isme dns dlp dlq dlr dls dlt dlu dlv dlw dlx '
    'dly dlz dmb dmc dmd dme dmg dmh dmi dmj dmk dml '
    'dmm dmn dmo dmp dmq dmr dms dmt dmu dmv dmw dmx '
    'dmy dmz dna dnb dnc dnd dne dnf dng dnh dni dnj '
    'dnk dnl dnm dnn dno dnp dnq dnu dnv dnw dnx dny '
    'dnz doa dob ksa ksb ksc ksd kse ksf ksg ksh ksi '
    'ksj keloa kelob keloc kelod keloe kelof '
).split()


class Ujjlenyomat(unittest.TestCase):
    def setUp(self):
        self.gy = tempfile.mkdtemp(prefix='ujjlenyomat_teszt_')
        self.addCleanup(shutil.rmtree, self.gy, True)

    # -- segedek --
    def ir(self, rel, szoveg):
        ut = os.path.join(self.gy, *rel.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'wb') as f:
            f.write(szoveg.encode('utf-8'))

    def olvas(self, rel):
        with open(os.path.join(self.gy, *rel.split('/')), 'rb') as f:
            return f.read().decode('utf-8')

    def rogzit(self):
        """A szamkiosztas git-repot var (git grep a kovetett fajlokon, git log a szamnaplohoz)."""
        git = ['git', '-C', self.gy, '-c', 'user.email=t@t', '-c', 'user.name=t', '-c', 'core.autocrlf=false']
        if not os.path.isdir(os.path.join(self.gy, '.git')):
            subprocess.check_call(git + ['init', '-q'])
        subprocess.check_call(git + ['add', '-A'])
        subprocess.check_call(git + ['commit', '-q', '--allow-empty', '-m', 'alap'])

    def pillanatkep(self):
        ki = {}
        for mappa, almappak, fajlok in os.walk(self.gy):
            almappak[:] = [a for a in almappak if a != '.git']
            for nev in fajlok:
                with open(os.path.join(mappa, nev), 'rb') as f:
                    ki[os.path.relpath(os.path.join(mappa, nev), self.gy)] = f.read()
        return ki

    def hash(self, rel, kulcs):
        return PA.Frissesseg(self.gy, os.path.join(self.gy, 'motivumok')).hash(rel, kulcs)

    def tabla(self, sorok, mid='AAA-001', mondatok=(MONDAT,)):
        """sorok: (allitas, forrasfajl, kulcs[, tarolt hash]); a hash alapbol a mai forrase."""
        self.ir('motivumok/%s.md' % mid, '# %s\n\n%s\n' % (mid, '\n\n'.join(mondatok)))
        ki = [MEGJEGYZES, FEJ]
        for s in sorok:
            h = s[3] if len(s) > 3 else self.hash(s[1], s[2])
            ki.append('\t'.join((mid,) + tuple(s[:3]) + (h,)))
        self.ir(TABLA, '\n'.join(ki) + '\n')

    def hashek(self):
        return [s.split('\t')[4] for s in self.olvas(TABLA).splitlines()[2:]]

    def hibak(self):
        return PA.frissesseg(gyoker=self.gy, tabla_ut=os.path.join(self.gy, *TABLA.split('/')),
                             kimenet=io.StringIO())[0]

    def fut(self, mod='--ir'):
        self.rogzit()
        p = subprocess.run([sys.executable, os.path.join(_ITT, 'szamkiosztas.py'), mod, '--gyoker', self.gy],
                           capture_output=True, encoding='utf-8')
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        return p.stdout

    def alap(self, forras='id\tszoveg\nAAA-001\tlasd DT-F9a\n'):
        self.ir('DONTESEK.md', ALAP_DONTESEK)
        self.ir('adat/forras.tsv', forras)

    # -- esetek --
    def test_a_csak_szamcsere(self):
        self.alap()
        self.tabla([(MONDAT, 'adat/forras.tsv', 'id=AAA-001')])
        regi = self.hashek()
        self.assertEqual(self.hibak(), 0)
        ki = self.fut()
        self.assertEqual(self.hibak(), 0)
        self.assertNotEqual(self.hashek(), regi)
        self.assertIn('1 ujjlenyomat frissitve', ki)
        self.assertNotIn('FIGYELMEZTETES', ki)

    def test_b_elavult_tarolt_hash_piros_marad(self):
        self.alap('id\tszoveg\nAAA-001\tregi szo, DT-F9a\nBBB-001\tDT-F9a\n')
        self.tabla([(MONDAT, 'adat/forras.tsv', 'id=AAA-001'), (MONDAT, 'adat/forras.tsv', 'id=BBB-001')])
        regi = self.hashek()
        self.ir('adat/forras.tsv', 'id\tszoveg\nAAA-001\tuj szo, DT-F9a\nBBB-001\tDT-F9a\n')
        self.assertEqual(self.hibak(), 1)
        ki = self.fut()
        uj = self.hashek()
        self.assertEqual(uj[0], regi[0])
        self.assertNotEqual(uj[1], regi[1])
        self.assertEqual(self.hibak(), 1)
        self.assertIn('FIGYELMEZTETES: proza_forras.tsv sor 3', ki)

    def test_c_csere_kozben_mas_is_valtozik(self):
        self.alap()
        self.tabla([(MONDAT, 'adat/forras.tsv', 'id=AAA-001')])
        regi = self.hashek()
        eredeti = SK.alkalmaz

        def rontott(gyoker, hozzarendeles, ir):
            ki = eredeti(gyoker, hozzarendeles, ir)
            if ir:
                self.ir('adat/forras.tsv', self.olvas('adat/forras.tsv').replace('lasd', 'nezd'))
            return ki

        ki = io.StringIO()
        self.rogzit()
        with mock.patch.object(SK, 'alkalmaz', rontott), contextlib.redirect_stdout(ki), \
                mock.patch.object(sys, 'argv', ['szamkiosztas.py', '--ir', '--gyoker', self.gy]):
            self.assertEqual(SK.main(), 0)
        self.assertEqual(self.hashek(), regi)
        self.assertEqual(self.hibak(), 1)
        self.assertIn('FIGYELMEZTETES: proza_forras.tsv sor 3', ki.getvalue())

    def test_d_helyorzo_kulcsban_es_allitasban(self):
        allitas = 'A DT-F9a döntés rögzíti a határt.'
        self.alap('id\tref\nAAA-001\tDT-F9a\nAAA-001\tDT1\n')
        self.tabla([(allitas, 'adat/forras.tsv', 'ref=DT-F9a')], mondatok=(allitas,))
        regi = self.hashek()
        self.assertEqual(self.hibak(), 0)
        self.fut()
        self.assertIn('ref=DT2', self.olvas(TABLA))
        self.assertIn('A DT2 döntés', self.olvas('motivumok/AAA-001.md'))
        self.assertNotEqual(self.hashek(), regi)
        self.assertEqual(self.hibak(), 0)

    def test_e_arva_allitas_nem_kap_uj_hasht(self):
        self.alap()
        self.tabla([('Ez a mondat nincs a forrásban.', 'adat/forras.tsv', 'id=AAA-001')])
        regi = self.hashek()
        ki = self.fut()
        self.assertEqual(self.hashek(), regi)
        self.assertEqual(self.hibak(), 1)
        self.assertIn('árva', ki)

    def test_f_kihagy_sor_a_forrasban(self):
        self.alap('id\tszoveg\nAAA-001\tDT-F9a\nAAA-001\tDT-F9a szamkiosztas-kihagy\n')
        self.tabla([(MONDAT, 'adat/forras.tsv', '*')])
        regi = self.hashek()
        self.fut()
        self.assertIn('DT-F9a szamkiosztas-kihagy', self.olvas('adat/forras.tsv'))
        self.assertNotEqual(self.hashek(), regi)
        self.assertEqual(self.hibak(), 0)

    def test_g_md_forras_es_atrendezodo_tsv(self):
        self.alap('id\tref\nDT-F9a\tx\nDT1\ty\n')
        self.ir('forras.md', 'elso sor DT-F9a\n\nmasodik sor\n')
        self.tabla([(MONDAT, 'forras.md', '*'), (MONDAT, 'adat/forras.tsv', '*')])
        regi = self.hashek()
        elotte = sorted(self.olvas('adat/forras.tsv').splitlines()[1:])
        self.fut()
        utana = sorted(self.olvas('adat/forras.tsv').splitlines()[1:])
        self.assertNotEqual([s.split('\t')[1] for s in elotte], [s.split('\t')[1] for s in utana])
        self.assertTrue(all(a != b for a, b in zip(regi, self.hashek())))
        self.assertEqual(self.hibak(), 0)

    def test_h_proba_hianyzo_tabla_es_idempotencia(self):
        self.alap()
        self.tabla([(MONDAT, 'adat/forras.tsv', 'id=AAA-001')])
        elotte = self.pillanatkep()
        ki = self.fut('--proba')
        self.assertEqual(self.pillanatkep(), elotte)
        self.assertIn('csak az --ir frissiti', ki)
        self.fut()
        egyszer = self.pillanatkep()
        self.fut()
        self.assertEqual(self.pillanatkep(), egyszer)
        os.remove(os.path.join(self.gy, *TABLA.split('/')))
        self.alap()
        ki = self.fut()
        self.assertNotIn('proza_forras', ki)
        self.assertFalse(os.path.exists(os.path.join(self.gy, *TABLA.split('/'))))

    def test_i_erintetlen_sorok_bajtra_azonosak(self):
        self.alap()
        self.ir('adat/masik.tsv', 'id\tszoveg\nAAA-001\tnincs benne helyorzo\n')
        self.tabla([(MONDAT, 'adat/masik.tsv', '*'), (MONDAT, 'adat/forras.tsv', '*')])
        # CRLF-es sorvegek, zaro sor nelkul
        self.ir(TABLA, self.olvas(TABLA).rstrip('\n').replace('\n', '\r\n'))
        regi = self.olvas(TABLA).split('\n')
        self.fut()
        uj = self.olvas(TABLA).split('\n')
        self.assertEqual(len(uj), len(regi))
        self.assertEqual(uj[:3], regi[:3])
        self.assertNotEqual(uj[3], regi[3])
        self.assertEqual(uj[3].split('\t')[:4], regi[3].split('\t')[:4])
        self.assertEqual(self.hibak(), 0)

    def test_j_2026_12_28_valodi_sorok(self):
        self.ir('DONTESEK.md', '# DONTESEK\n\n| # | Feladat |\n|---|---|\n| DT1307 | alap |\n'
                + ''.join('| DT-F241%s | x |\n' % v for v in J_VEGZODESEK))
        self.ir('adat/jeloltek.tsv', '\n'.join([J_FEJ] + J_SOROK) + '\n')
        for s in J_TABLA:
            mid, allitas = s.split('\t')[:2]
            self.ir('motivumok/%s.md' % mid, allitas + '\n')
        self.ir(TABLA, '\n'.join([MEGJEGYZES, FEJ] + J_TABLA) + '\n')
        self.assertEqual(self.hibak(), 0)
        ki = self.fut()
        self.assertIn('DT-F241dnm → DT1370', ki)
        self.assertIn('DT-F241kelof → DT1398', ki)
        self.assertEqual(self.hashek(), J_UJ_HASH)
        self.assertEqual(self.hibak(), 0)


if __name__ == '__main__':
    unittest.main()
