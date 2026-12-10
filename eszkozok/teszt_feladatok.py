#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_feladatok.py -- F20_BEFOGADAS_BRIEF.md (B1): az `eszkozok/feladatok.py`
tesztjei, ideiglenes konyvtarban felepitett fixture-briefekkel.

Futtatas: python eszkozok/teszt_feladatok.py
"""

import os
import subprocess
import sys
import tempfile
import unittest
from datetime import date

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feladatok as F  # noqa: E402

MA = date(2026, 9, 30)

FELADATOK_VAZ = """# FELADATOK.md

## 1. fázis
%s

## 2. fázis
%s

## Folyamat
%s

## Naplózás
%s

## Kész
%s
""" % tuple('%s\n%s\n%s' % (F.MARKER_KEZDET % c, '(régi)', F.MARKER_VEGE % c)
            for c in F.CELOK)


def brief_szoveg(szam=None, cim='Teszt', tipus='feladat', fazis='1', modell='sonnet',
                 allapot='nem_indult', olvas=None, ir=None, fugg=None, nem_fugg=None,
                 kod=None, extra='', torzs='', sav='SYSTEMS', **kozben):
    sorok = ['---']
    if szam is not None:
        sorok.append('feladat: %d' % szam)
    sorok.append('cim: %s' % cim)
    if kod:
        sorok.append('kod: %s' % kod)
    sorok.append('tipus: %s' % tipus)
    if fazis and tipus == 'feladat':
        sorok.append('fazis: %s' % fazis)
    sorok += ['modell: %s' % modell, 'allapot: %s' % allapot,
              'ad: mit ad', 'kovetkezo: következő lépés']
    if sav is not None and tipus in ('feladat', 'naplozas', 'felmeres'):
        sorok.append('sav: %s' % sav)
    if fugg is not None:
        sorok.append('fugg: [%s]' % ', '.join(str(x) for x in fugg))
    if nem_fugg is not None:
        sorok.append('nem_fugg: [%s]' % ', '.join(str(x) for x in nem_fugg))
    if olvas is not None:
        sorok.append('olvas: [%s]' % ', '.join(olvas))
    if ir is not None:
        sorok.append('ir: [%s]' % ', '.join(ir))
    for k, v in kozben.items():
        sorok.append('%s: %s' % (k, v))
    sorok.append('---')
    return '\n'.join(sorok) + '\n' + extra + '\n' + torzs + '\n'


class Gyoker(object):
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ut = self.tmp.name
        with open(os.path.join(self.ut, 'FELADATOK.md'), 'w', encoding='utf-8', newline='') as f:
            f.write(FELADATOK_VAZ)

    def brief(self, nev, szoveg):
        with open(os.path.join(self.ut, nev), 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)

    def olvas(self, nev='FELADATOK.md'):
        with open(os.path.join(self.ut, nev), encoding='utf-8', newline='') as f:
            return f.read()

    def briefek(self):
        return F.briefek_beolvas(self.ut)

    def bezar(self):
        self.tmp.cleanup()


class Alap(unittest.TestCase):
    def setUp(self):
        self.g = Gyoker()
        self.addCleanup(self.g.bezar)

    def fugg(self):
        return F.fuggesek(self.g.briefek(), {})


class FejlecTest(Alap):
    def test_lista_idezojellel(self):
        fej, _, hibak = F.fejlec_elemez('---\nolvas: [a, "*_BRIEF.md", b/]\n---\nszoveg')
        self.assertEqual(hibak, [])
        self.assertEqual(fej['olvas'], ['a', '*_BRIEF.md', 'b/'])

    def test_ures_lista(self):
        fej, _, _ = F.fejlec_elemez('---\nfugg: []\n---\n')
        self.assertEqual(fej['fugg'], [])

    def test_nincs_fejlec(self):
        fej, _, hibak = F.fejlec_elemez('# cim\nszoveg')
        self.assertEqual(fej, {})
        self.assertTrue(hibak)

    def test_crlf(self):
        fej, _, hibak = F.fejlec_elemez('---\r\nfeladat: 3\r\ncim: X\r\n---\r\n')
        self.assertEqual(hibak, [])
        self.assertEqual(fej['feladat'], 3)

    def test_kozvetlen_futtatas_blokk_atugrasa(self):
        """A nyitó prompt blokk a törzsben van; sem a fejlécet, sem a modellt nem érinti."""
        torzs = ('# cím\n<!-- KOZVETLEN_FUTTATAS -->\n> Modell: opus — hajtsd végre, és pusholj\n'
                 '<!-- /KOZVETLEN_FUTTATAS -->\n')
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, ir=['x'], olvas=['y'], torzs=torzs))
        b = self.g.briefek()[0]
        self.assertEqual(b.hibak, [])
        self.assertEqual(F.ellenoriz([b], self.g.ut), [])


class FuggesTest(Alap):
    def test_levezetett_fugges_fajlra(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['adat/x.tsv'], ir=['a.txt']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['b.txt'], ir=['adat/x.tsv']))
        fugg, utk, _, _ = self.fugg()
        self.assertIn(2, fugg[1])
        self.assertEqual(fugg[1][2][0], 'levezetett')
        self.assertEqual(fugg[2], {})
        self.assertEqual(utk, [])

    def test_konyvtar_olvasas_kontextus(self):
        """F39 (DT-F39g): a `/`-re végződő olvas-bejegyzés nem ad sorrendet."""
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['adat/'], ir=['a.txt']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['b.txt'], ir=['adat/x.tsv']))
        self.assertEqual(self.fugg()[0][1], {})

    def test_konyvtar_iras_konkret_olvasassal(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['adat/x.tsv'], ir=['a.txt']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['b.txt'], ir=['adat/']))
        self.assertIn(2, self.fugg()[0][1])

    def test_glob_illesztes(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['"eszkozok/*.py"'], ir=['a.txt']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['b.txt'], ir=['eszkozok/x.py']))
        self.assertIn(2, self.fugg()[0][1])

    def test_nincs_egyezes(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['adat/x.tsv'], ir=['a.txt']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['b.txt'], ir=['adat/y.tsv']))
        self.assertEqual(self.fugg()[0], {1: {}, 2: {}})

    def test_lezart_nem_fuggtet(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['adat/x.tsv'], ir=['a.txt']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['b.txt'], ir=['adat/x.tsv'],
                                                    allapot='lezarva'))
        self.assertEqual(self.fugg()[0][1], {})

    def test_iras_iras_utkozes(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['q'], ir=['adat/x.tsv']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['r'], ir=['adat/']))
        _, utk, _, sorrend = self.fugg()
        self.assertEqual([(a, b) for a, b, _ in utk], [(1, 2)])
        self.assertEqual(sorrend[0][:2], (1, 2))
        self.assertIn('számból', sorrend[0][2])

    def test_utkozes_sorrendjet_a_fugges_adja(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['q'], ir=['adat/x.tsv'], fugg=[2]))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['r'], ir=['adat/x.tsv']))
        sorrend = self.fugg()[3]
        self.assertEqual(sorrend[0], (2, 1, 'függésből'))

    def test_kozos_fajl_kivetele(self):
        for n, k in ((1, 'A'), (2, 'B')):
            self.g.brief('F0%d_%s_BRIEF.md' % (n, k),
                         brief_szoveg(n, olvas=['FELADATOK.md', 'DONTESEK.md'],
                                      ir=['FELADATOK.md', 'DONTESEK.md',
                                          'NYITOTT_FELADATOK.md', 'adat/szotar_szerepek.tsv']))
        fugg, utk, _, _ = self.fugg()
        self.assertEqual(fugg, {1: {}, 2: {}})
        self.assertEqual(utk, [])

    def test_sajat_brief_es_naplo_kivetele(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, kod='SZOTAR S2', olvas=['*_BRIEF.md'],
                                                    ir=['F01_A_BRIEF.md', 'naplok/SZOTAR_x.md']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, kod='BETA', olvas=['naplok/SZOTAR_x.md'],
                                                    ir=['F02_B_BRIEF.md', 'naplok/F02_y.md']))
        fugg, utk, _, _ = self.fugg()
        self.assertEqual(fugg, {1: {}, 2: {}})
        self.assertEqual(utk, [])

    def test_sajat_jelentesfajl_nem_utkozik(self):
        # F188 T1: a napló, a zárás és az ellenőri jelentés egy fájlban (naplok/F<nn>_jelentes.md); a feladat
        # saját fájlja (_kozos), ezért két, egymás jelentését nem író feladat között nem ad ütközést
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['a'], ir=['x', 'naplok/F01_jelentes.md']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['b'], ir=['y', 'naplok/F02_jelentes.md']))
        fugg, utk, _, _ = self.fugg()
        self.assertEqual(fugg, {1: {}, 2: {}})
        self.assertEqual(utk, [])

    def test_regi_fejlec(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['adat/x.tsv']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, ir=['a']))
        regiek = dict(self.fugg()[2])
        self.assertEqual(regiek[1], ['ir'])
        self.assertEqual(regiek[2], ['olvas'])

    def test_kezi_fugg_es_nem_fugg(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['adat/x.tsv'], ir=['a'],
                                                    fugg=[3], nem_fugg=[2]))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['b'], ir=['adat/x.tsv']))
        self.g.brief('F03_C_BRIEF.md', brief_szoveg(3, olvas=['c'], ir=['c']))
        fugg = self.fugg()[0]
        self.assertEqual(fugg[1], {3: ('kezi', 'kezi')})

    def test_kimenet_jelolese(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['adat/x.tsv'], ir=['a'], fugg=[3]))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, olvas=['b'], ir=['adat/x.tsv']))
        self.g.brief('F03_C_BRIEF.md', brief_szoveg(3, olvas=['c'], ir=['c']))
        szoveg = F.fuggesek_szoveg(self.g.briefek(), {})
        self.assertIn('FUGGES\t1\t2\tadat/x.tsv*', szoveg)
        self.assertIn('FUGGES\t1\t3\tkezi', szoveg)


class CodeReviewTest(Alap):
    """F251: a nehéz kör jelentésében a független ellenőrzés előtt Code-review szakasz."""

    def jelentes(self, szoveg, szam=251, ir='eszkozok/x.py'):
        self.g.brief('F%d_X_BRIEF.md' % szam, brief_szoveg(szam, ir=[ir]))
        os.makedirs(os.path.join(self.g.ut, 'naplok'), exist_ok=True)
        with open(os.path.join(self.g.ut, 'naplok', 'F%d_jelentes.md' % szam), 'w', encoding='utf-8') as f:
            f.write(szoveg)
        b = [x for x in self.g.briefek() if x.szam == szam][0]
        return F.code_review_hibak(b, self.g.ut)

    def test_hianyzik(self):
        self.assertTrue(self.jelentes('# F251\n\n## Független ellenőrzés — 1. ellenőrzés\nTISZTA\n'))

    def test_megvan_elotte(self):
        self.assertEqual(self.jelentes('# F251\n\n## Code-review (high)\n5 lelet, mind javítva\n\n'
                                       '## Független ellenőrzés — 1. ellenőrzés\nTISZTA\n'), [])

    def test_utana_nem_eleg(self):
        self.assertTrue(self.jelentes('## Független ellenőrzés — 1. ellenőrzés\nTISZTA\n\n## Code-review\nx\n'))

    def test_felkesz_jelentes_nem_bukik(self):
        self.assertEqual(self.jelentes('# F251\n\nmenet\n'), [])

    def test_fejminta_kotojel_nelkul_kisbetuvel(self):
        self.assertEqual(self.jelentes('## code review (high)\nx\n\n## Független ellenőrzés — 1.\nTISZTA\n'), [])

    def test_eszkalalt_konnyitett_szint_nem_merve(self):
        # a szabály a levezetett szintre szól (MUNKAMENET „Az ellenőrzés lépései” 6.)
        self.assertEqual(self.jelentes('## Független ellenőrzés — 1.\nSZINT-ESZKALÁCIÓ: konnyitett → teljes\n',
                                       szam=252, ir='naplok/x.md'), [])

    def test_szot_csak_emlito_menetfej_nem_eleg(self):
        self.assertTrue(self.jelentes('## (2) Explore és /code-review a folyamatban\nx\n\n'
                                      '## Független ellenőrzés — 1.\nTISZTA\n'))

    def test_eloutagos_fej(self):
        self.assertEqual(self.jelentes('## (1) Code-review (high)\nx\n\n## Független ellenőrzés — 1.\nTISZTA\n'), [])

    def test_regi_ellenor_fajl(self):
        os.makedirs(os.path.join(self.g.ut, 'naplok'), exist_ok=True)
        with open(os.path.join(self.g.ut, 'naplok', 'ELLENOR_F253_1.md'), 'w', encoding='utf-8') as f:
            f.write('TISZTA\n')
        self.assertTrue(self.jelentes('# F253\n\nmenet\n', szam=253))
        self.assertEqual(self.jelentes('# F253\n\n## Code-review\nx\n', szam=253), [])

    def test_regi_feladat_es_konnyitett_szint_nem_bukik(self):
        self.assertEqual(self.jelentes('## Független ellenőrzés — 1.\n', szam=250), [])
        self.assertEqual(self.jelentes('## Független ellenőrzés — 1.\n', szam=252, ir='naplok/x.md'), [])


class SzintTest(unittest.TestCase):
    """F188 T5: a kockázat szerinti ellenőrzési szint a `munka` és az `ir` mezőből."""

    def szint(self, **kw):
        fej, torzs, hibak = F.fejlec_elemez(brief_szoveg(1, **kw))
        return F.ellenorzesi_szint(F.Brief('F01_A_BRIEF.md', fej, torzs, hibak))[:2]

    def test_adatot_iro_teljes(self):
        self.assertEqual(self.szint(ir=['adat/elofordulasok.tsv'], munka='adat'), ('teljes', 2))
        self.assertEqual(self.szint(ir=['"adat/*.tsv"'], munka='folyamat'), ('teljes', 2))

    def test_lexikon_motivum_sablon_teljes(self):
        for ut in ('lexikon/HAMART-001_TUDOMANYOS.md', 'motivumok/HAMART-001.md', 'sablonok/6_x.md',
                   'adat/SEMA.md'):
            self.assertEqual(self.szint(ir=[ut], munka='folyamat'), ('teljes', 2), ut)

    def test_generator_teljes(self):
        self.assertEqual(self.szint(ir=['eszkozok/lexikon_general.py'], munka='adat'), ('teljes', 2))

    def test_ertelmezo_es_regi_teljes(self):
        self.assertEqual(self.szint(ir=['eszkozok/x.py'], munka='ertelmezo'), ('teljes', 2))
        self.assertEqual(self.szint(), ('teljes', 2))

    def test_doku_teszt_ci_konnyitett(self):
        # ELLENOR_F188 1.: könnyített csak, ha az `ir` minden eleme a szűk listán áll
        self.assertEqual(self.szint(ir=['.claude/commands/kovetkezo.md', 'eszkozok/ellenorzes/szabalyok.py',
                                        'naplok/F01_jelentes.md', 'MUNKAMENET.md', 'BRIEF_SABLON.md',
                                        'dontesek/uj/x.md', 'nyitott/uj/x.md', 'F01_A_BRIEF.md',
                                        '.github/workflows/ellenorzes.yml', 'eszkozok/ellenorzes/tesztek/'],
                                    munka='folyamat'), ('konnyitett', 1))
        self.assertEqual(self.szint(ir=['eszkozok/teszt_futtat.py', 'eszkozok/teszt_x.py',
                                        'eszkozok/karoli_strong/teszt_pontossag.py'], munka='adat'), ('konnyitett', 1))

    def test_valos_adat_ir_teljes(self):
        # F174 / F159 / F172 típusú `ir` (nyílt adatkészlet, fordítás-mappa, új adatmappa, szkript)
        for ir in (['nyilt_karoli_modern/', 'eszkozok/karoli_modern_export.py', 'eszkozok/teszt_karoli_modern_export.py'],
                   ['eszkozok/thayer_api_koteg.py', 'eszkozok/teszt_thayer_api_koteg.py', 'forditas/thayer_api/',
                    'naplok/THAYER_B_UT_naplo.md'],
                   ['f172/', 'naplok/KAROLI_PONTOSSAG_jelentes.md', 'eszkozok/karoli_strong/pontossag_meres.py']):
            self.assertEqual(self.szint(ir=ir, munka='folyamat'), ('teljes', 2), ir)

    def test_olvasoi_kimenet_teljes(self):
        for ut in ('eszkozok/olvaso_szerver/blokkok.py', 'eszkozok/olvaso_szerver/', 'eszkozok/olvaso_pilot/adat.py',
                   'eszkozok/olvasoi_kapu.py', 'eszkozok/nyilt_mag_export.py', 'eszkozok/general.py',
                   'eszkozok/olvaso_szerver/teszt_arculat.py'):
            self.assertEqual(self.szint(ir=[ut, 'naplok/F01_jelentes.md'], munka='folyamat'), ('teljes', 2), ut)

    def test_naplok_csak_md_konnyitett(self):
        # ELLENOR_F188_2 2.: a naplok/ nem egészben könnyített
        self.assertEqual(self.szint(ir=['naplok/F188_jelentes.md'], munka='folyamat'), ('konnyitett', 1))
        for ut in ('naplok/FORDITAS_P4_ellenoriz.py', 'naplok/ELOSZURES_x.tsv', 'naplok/THAYER_B_UT_mero_strongok.txt',
                   'naplok/'):
            self.assertEqual(self.szint(ir=[ut], munka='folyamat'), ('teljes', 2), ut)

    def test_olvasoi_kod_naplo_bemenete_teljes(self):
        # DT-F188e (a), ELLENOR_F188_3 2.: a nyilt_mag_export.py kh_meres() bemenete teljes; a saját jelentés könnyített
        self.assertEqual(self.szint(ir=['naplok/KAROLI_KH_EPSEG_jelentes.md'], munka='folyamat'), ('teljes', 2))
        self.assertEqual(self.szint(ir=['naplok/F188_jelentes.md'], munka='folyamat'), ('konnyitett', 1))
        mintak = F.olvasoi_naplok()
        self.assertIn('naplok/KAROLI_KH_EPSEG_jelentes.md', mintak)
        self.assertIn('naplok/F123_teljesseg_*.tsv', mintak)  # a `%s` helyen `*`
        self.assertFalse(any(m.endswith('/') for m in mintak))

    def test_lassu_lefedett_kodja_teljes(self):
        # ELLENOR_F188_2 2.: a két lista nem mondhat ellent egymásnak: amit a teszt_futtat.py LASSU_LEFEDETT olvasói
        # kódnak vesz, az a szint szerint teljes (kivétel a futtató maga, amely nem állít elő olvasói kimenetet)
        import importlib.util
        ut = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'teszt_futtat.py')
        spec = importlib.util.spec_from_file_location('teszt_futtat_szint', ut)
        TF = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(TF)
        elemek = {e for lista in TF.LASSU_LEFEDETT.values() for e in lista} - {'eszkozok/teszt_futtat.py'}
        self.assertTrue(elemek)
        for e in sorted(elemek):
            self.assertIsNotNone(F.szint_teljes_ok(e), e)
            if e.endswith('/'):
                self.assertIsNotNone(F.szint_teljes_ok(e + 'x.py'), e)

    def test_szelso_esetek_teljes(self):
        for ir in ([], ['lexikon'], ['ismeretlen.md'], ['"naplok/*.md"'], ['"**/README.md"'], ['naplok']):
            self.assertEqual(self.szint(ir=ir, munka='folyamat'), ('teljes', 2), ir)


class EszkalacioTest(unittest.TestCase):
    """ELLENOR_F188_2 3.: az eszkalációs sor bárhol a jelentésben, sor eleji illesztéssel."""

    def test_barhol_a_jelentesben(self):
        for szoveg in ('ELTÉRÉS: 2 tétel\nSZINT-ESZKALÁCIÓ: konnyitett → teljes — adat a diffben\n',
                       '⛔ DÖNTÉS KELL: x\nELTÉRÉS: 1 tétel\n\nSZINT-ESZKALÁCIÓ: konnyitett → teljes — x\n',
                       '## Független ellenőrzés — 2. ellenőrzés\r\n\r\nTISZTA\r\n| a | b |\r\n'
                       'SZINT-ESZKALÁCIÓ: konnyitett -> teljes — x\r\n'):
            self.assertTrue(F.eszkalacio(szoveg), szoveg)

    def test_nem_sor_eleji_vagy_mas_irany(self):
        for szoveg in ('TISZTA\n', 'a jelölés: `SZINT-ESZKALÁCIÓ: konnyitett → teljes` (idézet)\n',
                       ' SZINT-ESZKALÁCIÓ: konnyitett → teljes\n', 'SZINT-ESZKALÁCIÓ: teljes → konnyitett\n'):
            self.assertFalse(F.eszkalacio(szoveg), szoveg)

    def test_szint_parancs_a_jelentessel(self):
        feladatok_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'feladatok.py')
        with tempfile.TemporaryDirectory() as d:
            brief = os.path.join(d, 'fej.md')
            with open(brief, 'w', encoding='utf-8') as f:
                f.write(brief_szoveg(None, ir=['.claude/commands/x.md'], munka='folyamat'))
            jel = os.path.join(d, 'ELLENOR_F9.md')
            with open(jel, 'w', encoding='utf-8') as f:
                f.write('⛔ DÖNTÉS KELL: x\nELTÉRÉS: 1\nSZINT-ESZKALÁCIÓ: konnyitett → teljes — x\n')
            gyoker = os.path.join(d, 'repo')
            os.makedirs(gyoker)
            ki = subprocess.run([sys.executable, feladatok_py, '--gyoker', gyoker, 'szint', '--extra', brief],
                                capture_output=True, text=True, encoding='utf-8')
            self.assertIn('\tkonnyitett\t1 kör', ki.stdout, ki.stderr)
            ki = subprocess.run([sys.executable, feladatok_py, '--gyoker', gyoker, 'szint', '--extra', brief,
                                 '--jelentes', jel], capture_output=True, text=True, encoding='utf-8')
            self.assertIn('\tteljes\t2 kör\tellenőri eszkaláció', ki.stdout, ki.stderr)


class EllenorizTest(Alap):
    def hibak(self):
        return F.ellenoriz(self.g.briefek(), self.g.ut)

    def test_ervenyes(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['a'], ir=['b']))
        self.assertEqual(self.hibak(), [])

    def test_hibas_allapot(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, allapot='kesz'))
        self.assertTrue(any('allapot érvénytelen' in u for _, u in self.hibak()))

    def test_kettozott_szam(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1))
        self.g.brief('F01_B_BRIEF.md', brief_szoveg(1))
        self.assertTrue(any('kettőzött' in u for _, u in self.hibak()))

    def test_fajlnev_szam_egyezes(self):
        self.g.brief('F02_A_BRIEF.md', brief_szoveg(1))
        self.assertTrue(any('nem egyezik a `feladat`' in u for _, u in self.hibak()))

    def test_haromjegyu_szam(self):
        # a #100 az első háromjegyű feladat: az F100_… név érvényes, és a számot a fájlnévvel veti össze
        self.g.brief('F100_A_BRIEF.md', brief_szoveg(100))
        self.assertEqual(self.hibak(), [])
        self.g.brief('F101_B_BRIEF.md', brief_szoveg(100))
        self.assertTrue(any('nem egyezik a `feladat`' in u for _, u in self.hibak()))

    def test_modell_egyezes(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, modell='opus',
                                                    extra='*v1 · Modell: sonnet · x*'))
        self.assertTrue(any('régi `Modell:`' in u for _, u in self.hibak()))
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, modell='sonnet',
                                                    extra='**Modell:** Sonnet; Opus a fő szálon.'))
        self.assertEqual(self.hibak(), [])

    def test_hianyzo_mezo_es_tipus(self):
        self.g.brief('F01_A_BRIEF.md', '---\nfeladat: 1\ncim: X\ntipus: feladat\n---\n')
        ui = [u for _, u in self.hibak()]
        self.assertTrue(any('hiányzó kötelező mező: modell' in u for u in ui))
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, tipus='valami'))
        self.assertTrue(any('tipus érvénytelen' in u for _, u in self.hibak()))

    def test_archiv_fejlec_szam_nelkul(self):
        self.g.brief('RENDER_BRIEF.md', brief_szoveg(None, tipus='archiv', allapot='lezarva'))
        self.assertEqual(self.hibak(), [])
        self.g.brief('RENDER_BRIEF.md', brief_szoveg(5, tipus='archiv', allapot='lezarva'))
        self.assertTrue(self.hibak())

    def test_fejlec_nelkuli_brief_hiba_de_beerkezo_kimarad(self):
        self.g.brief('REGI_BRIEF.md', '# fejléc nélkül\n')
        self.assertTrue(self.hibak())
        os.remove(os.path.join(self.g.ut, 'REGI_BRIEF.md'))
        os.makedirs(os.path.join(self.g.ut, 'beerkezo'))
        with open(os.path.join(self.g.ut, 'beerkezo', 'X_BRIEF.md'), 'w', encoding='utf-8') as f:
            f.write('# fejléc nélkül\n')
        self.assertEqual(self.hibak(), [])

    def test_fugg_ismeretlen_szamra(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, fugg=[9]))
        self.assertTrue(any('nincs ilyen feladat' in u for _, u in self.hibak()))

    def test_ismeretlen_kulcs(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, valami='x'))
        self.assertTrue(any('ismeretlen kulcs' in u for _, u in self.hibak()))

    def test_motivum_kesz_csak_az_ir_motivuma(self):
        # DT-F123n: a `motivum_kesz` lista; eleme csak olyan motívum, amelynek kézi forrása az `ir`-ben áll
        def kesz_hibak():
            return [u for _, u in self.hibak() if 'motivum_kesz' in u]
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, ir=['motivumok/X-001.md'], motivum_kesz='[X-001]'))
        self.assertEqual(kesz_hibak(), [])
        self.assertEqual(F.briefek_beolvas(self.g.ut)[0].fej['motivum_kesz'], ['X-001'])
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, ir=['motivumok/X-001.md'], motivum_kesz='[Y-002]'))
        self.assertTrue(any('Y-002 nincs az `ir`-ben' in u for u in kesz_hibak()))
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, ir=['motivumok/X-001.md'], motivum_kesz='X-001'))
        self.assertTrue(any('értéke lista' in u for _, u in self.hibak()))


class GeneralTest(Alap):
    def felallit(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(
            1, cim='Első', kod='ELSO', olvas=['adat/x.tsv'], ir=['a'], allapot='fut'))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(
            2, cim='Második', olvas=['b'], ir=['adat/x.tsv'], fugg=[3]))
        self.g.brief('F03_C_BRIEF.md', brief_szoveg(
            3, cim='Harmadik', olvas=['c'], ir=['c'], allapot='lezarva',
            lezarva_osszegzes='kész, merge `abc1234` (PR #1, 09.29)'))
        self.g.brief('F04_D_BRIEF.md', brief_szoveg(
            4, cim='Render', fazis='2', olvas=['d'], ir=['d']))
        self.g.brief('F05_E_BRIEF.md', brief_szoveg(
            5, cim='Folyamat', fazis='folyamat', olvas=['e'], ir=['e']))
        self.g.brief('F06_F_BRIEF.md', brief_szoveg(
            6, cim='Napló', tipus='naplozas', olvas=['f'], ir=['naplok/F06_x.md']))

    def test_blokkok(self):
        self.felallit()
        b = F.blokkok(self.g.briefek(), self.g.ut, MA, {})
        self.assertIn('| 1 | Első (ELSO) |', b['fazis1'])
        self.assertIn('▶ fut', b['fazis1'])
        self.assertIn('#3 (kész)', b['fazis1'])
        self.assertIn('| 4 | Render |', b['fazis2'])
        self.assertIn('Megjegyzés', b['fazis2'])
        self.assertIn('| 5 | Folyamat |', b['folyamat'])
        self.assertIn('- #6 Napló', b['naplozas'])
        self.assertIn('- Harmadik (#3): kész, merge `abc1234`', b['kesz'])
        self.assertNotIn('Harmadik', b['fazis1'])

    def test_levezetett_fugges_csillaggal(self):
        self.felallit()
        b = F.blokkok(self.g.briefek(), self.g.ut, MA, {})
        sor = [s for s in b['fazis1'].split('\n') if s.startswith('| 1 |')][0]
        self.assertIn('#2*', sor)

    def test_general_idempotens_nulla_diff(self):
        self.felallit()
        self.assertTrue(F.general(self.g.ut, MA, main_all={}))
        elso = self.g.olvas()
        self.assertFalse(F.general(self.g.ut, MA, main_all={}))
        self.assertEqual(self.g.olvas(), elso)
        self.assertIn('(régi)', FELADATOK_VAZ)
        self.assertNotIn('(régi)', elso)

    def test_kezi_szakasz_erintetlen(self):
        self.felallit()
        F.general(self.g.ut, MA, main_all={})
        ut = self.g.olvas()
        self.assertIn('# FELADATOK.md\n\n## 1. fázis', ut)
        self.assertIn('## Kész\n', ut)

    def test_pr_allapot_es_kesz_kor(self):
        self.felallit()
        # a main-en a #3 még `fut` volt: a PR-ben lezárt -> 🔀 PR-ben, nem „Kész”
        b = F.blokkok(self.g.briefek(), self.g.ut, MA, {3: 'fut'})
        self.assertIn('🔀 PR-ben', b['fazis1'])
        self.assertNotIn('Harmadik (#3)', b['kesz'])

    def test_hianyzo_jelolo(self):
        self.felallit()
        with open(os.path.join(self.g.ut, 'FELADATOK.md'), 'w', encoding='utf-8') as f:
            f.write('# nincs jelölő\n')
        with self.assertRaises(ValueError):
            F.general(self.g.ut, MA, main_all={})

    def test_pr_blokk_modositas(self):
        """E18: az alap blokkjától eltérő generált blokk hibát ad (git nélkül: alap nincs -> nincs hiba)."""
        self.assertEqual(F.pr_blokk_ellenorzes(self.g.ut, 'nincs/ilyen'), [])


class PrTerkepOrTest(unittest.TestCase):
    """N-F53e: a feladatterkep fajljait a PR nem modosithatja (merge-base..HEAD)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ut = self.tmp.name
        self.git('init', '-q', '-b', 'main')
        self.fajl('x.txt', 'a')
        self.fajl('feladatterkep.json', '1')
        self.commit('alap')

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *a):
        subprocess.run(('git', '-c', 'user.name=t', '-c', 'user.email=t@t') + a,
                       cwd=self.ut, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def fajl(self, nev, szoveg):
        with open(os.path.join(self.ut, nev), 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)

    def commit(self, uz):
        self.git('add', '-A')
        self.git('commit', '-q', '-m', uz)

    def ellenoriz(self):
        return F.pr_terkep_ellenorzes(self.ut, 'main')

    def test_erintetlen_nincs_hiba(self):
        self.git('checkout', '-q', '-b', 'pr')
        self.fajl('y.txt', 'b')
        self.commit('pr')
        self.assertEqual(self.ellenoriz(), [])

    def test_pr_diff_a_ket_fajllal_hiba(self):
        self.git('checkout', '-q', '-b', 'pr')
        self.fajl('feladatterkep.json', '2')
        self.fajl('FELADATTERKEP.html', '<html>')
        self.commit('pr')
        self.assertEqual(sorted(f for f, _ in self.ellenoriz()),
                         ['FELADATTERKEP.html', 'feladatterkep.json'])

    def test_main_behuzasa_utan_a_bot_commitja_nem_bukik(self):
        self.git('checkout', '-q', '-b', 'pr')
        self.fajl('y.txt', 'b')
        self.commit('pr')
        self.git('checkout', '-q', 'main')
        self.fajl('feladatterkep.json', '3')
        self.fajl('FELADATTERKEP.html', '<html>')
        self.commit('bot')
        self.git('checkout', '-q', 'pr')
        self.git('merge', '-q', '--no-edit', 'main')
        self.assertEqual(self.ellenoriz(), [])

    def test_nem_behuzott_main_bot_commitja_nem_bukik(self):
        self.git('checkout', '-q', '-b', 'pr')
        self.fajl('y.txt', 'b')
        self.commit('pr')
        self.git('checkout', '-q', 'main')
        self.fajl('feladatterkep.json', '3')
        self.commit('bot')
        self.git('checkout', '-q', 'pr')
        self.assertEqual(self.ellenoriz(), [])

    def test_nincs_alap_nincs_hiba(self):
        self.assertEqual(F.pr_terkep_ellenorzes(self.ut, 'nincs/ilyen'), [])

    # CI.PRALAP.1: a PR-ellenorzes alapja a refs/pull/N/merge elso szuloje (HEAD^1),
    # nem az elavulhato base.sha.
    def _merge_ref(self, pr_valtoztat=False):
        """A main bot-committal tovabblep a PR nyitasa utan; a kicsekkolt merge-ref."""
        self.git('checkout', '-q', '-b', 'pr')
        self.fajl('y.txt', 'b')
        if pr_valtoztat:
            self.fajl('FELADATTERKEP.html', '<html>')
        self.commit('pr')
        self.git('checkout', '-q', 'main')
        elavult = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=self.ut, check=True,
                                 stdout=subprocess.PIPE).stdout.decode().strip()
        self.fajl('feladatterkep.json', '3')
        self.commit('bot')
        self.git('checkout', '-q', '--detach', 'main')
        self.git('merge', '-q', '--no-ff', '--no-edit', 'pr')
        return elavult

    def test_elavult_base_sha_regi_viselkedes_bukik(self):
        elavult = self._merge_ref()
        self.assertTrue(self.ellenoriz_alappal(elavult))

    def test_merge_ref_elso_szuloje_nem_bukik_elavult_base_mellett(self):
        self._merge_ref()
        self.assertEqual(self.ellenoriz_alappal('HEAD^1'), [])

    def test_merge_ref_elso_szuloje_a_pr_sajat_valtoztatasat_elkapja(self):
        self._merge_ref(pr_valtoztat=True)
        self.assertEqual([f for f, _ in self.ellenoriz_alappal('HEAD^1')],
                         ['FELADATTERKEP.html'])

    def ellenoriz_alappal(self, alap):
        return F.pr_terkep_ellenorzes(self.ut, alap)


class AlapMezoTest(Alap):
    """DT952 (a #842 esete): a #241 utáni brief kiinduló állapota kötelező mező."""
    def hibak_szoveg(self):
        return [h[1] for h in F.ellenoriz(self.g.briefek(), self.g.ut)]

    def test_uj_brief_alap_nelkul_hiba(self):
        self.g.brief('F242_A_BRIEF.md', brief_szoveg(242, olvas=['a'], ir=['a']))
        self.assertTrue(any('alap' in h for h in self.hibak_szoveg()))

    def test_regi_brief_alap_nelkul_rendben(self):
        self.g.brief('F241_A_BRIEF.md', brief_szoveg(241, olvas=['a'], ir=['a']))
        self.assertEqual(self.hibak_szoveg(), [])

    def test_ervenyes_alapok(self):
        for ertek in ('a3405522', 'olvaso-alapvonal-2026-11-23', 'PR #810 merge-e után'):
            self.g.brief('F242_A_BRIEF.md', brief_szoveg(242, olvas=['a'], ir=['a'], alap=ertek))
            self.assertEqual(self.hibak_szoveg(), [], ertek)

    def test_ervenytelen_alap_hiba(self):
        self.g.brief('F242_A_BRIEF.md', brief_szoveg(242, olvas=['a'], ir=['a'], alap='a mai main'))
        self.assertTrue(any('alap:' in h for h in self.hibak_szoveg()))

    def test_osszevetes_var_es_nincs(self):
        self.g.brief('F242_A_BRIEF.md', brief_szoveg(242, olvas=['a'], ir=['a'], alap='PR #810 merge-e után'))
        self.g.brief('F243_B_BRIEF.md', brief_szoveg(243, olvas=['b'], ir=['b']))
        by = {b.szam: b for b in self.g.briefek()}
        self.assertEqual(F.alap_osszevet(by[242], self.g.ut)[0], 'VAR')
        self.assertEqual(F.alap_osszevet(by[243], self.g.ut)[0], 'NINCS')


class MerceVakfoltTest(Alap):
    """DT952 (a 218c esete): a #243 utáni brief egy olvasói mondatban kimondja, mit NEM fog meg a mércéje."""
    JO = 'a bájtra azonos kimenet nem veszi észre a régi lap hibáit'
    SZAVA = '„a szótári rész legyen teljes” (2026-11-24, chat)'

    def hibak_szoveg(self):
        return [h[1] for h in F.ellenoriz(self.g.briefek(), self.g.ut)]

    def uj(self, **kw):
        kw.setdefault('szerkeszto_szava', self.SZAVA)
        self.g.brief('F244_A_BRIEF.md', brief_szoveg(244, olvas=['a'], ir=['a'], alap='a3405522', **kw))

    def test_uj_brief_vakfolt_nelkul_hiba(self):
        self.uj()
        self.assertTrue(any('merce_vakfolt' in h for h in self.hibak_szoveg()))

    def test_uj_brief_ures_vakfolt_hiba(self):
        self.uj(merce_vakfolt='""')
        self.assertTrue(any('merce_vakfolt' in h for h in self.hibak_szoveg()))

    def test_regi_brief_vakfolt_nelkul_rendben(self):
        self.g.brief('F243_A_BRIEF.md', brief_szoveg(243, olvas=['a'], ir=['a'], alap='a3405522'))
        self.assertEqual(self.hibak_szoveg(), [])

    def test_olvasoi_mondat_rendben(self):
        for ertek in (self.JO, 'A lap olvasói szövegének érthetőségét a gép nem méri, csak a számokat.',
                      'Ha a forrás maga hibás, az `F218_referencia.tsv` egyezése ezt sem jelzi.'):
            self.uj(merce_vakfolt=ertek)
            self.assertEqual(self.hibak_szoveg(), [], ertek)

    def test_csak_szakszo_hiba(self):
        for ertek in ('`--teljes` hash RENDBEN', 'regresszió hash-őr F218, 0 BUKÁS', 'diff 0 sor, nem tér el'):
            self.uj(merce_vakfolt=ertek)
            self.assertTrue(any('olvasói mondat' in h for h in self.hibak_szoveg()), ertek)

    def test_tagadas_nelkul_hiba(self):
        self.uj(merce_vakfolt='a mérce minden olvasói hibát biztosan megfog')
        self.assertTrue(any('NEM fog meg' in h for h in self.hibak_szoveg()))

    def test_naplozas_es_felmeres_is(self):
        self.g.brief('F244_A_BRIEF.md', brief_szoveg(244, tipus='naplozas', olvas=['a'], ir=['a'], alap='a3405522'))
        self.g.brief('F245_B_BRIEF.md', brief_szoveg(245, tipus='felmeres', olvas=['b'], ir=['naplok/F245_f.md'],
                                                     alap='a3405522'))
        self.assertEqual(len([h for h in self.hibak_szoveg() if 'merce_vakfolt' in h]), 2)


class JovahagyandoTest(Alap):
    """DT952: a mérés módja a befogadási jegyzékben tartalmi pont (DT920 határa), a `merce_vakfolt` szó szerint."""
    JO = MerceVakfoltTest.JO

    def futtat(self, *argv):
        import contextlib
        import io
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki):
            rc = F.main(['--gyoker', self.g.ut, 'jovahagyando'] + list(argv))
        return rc, ki.getvalue()

    def extra(self, szoveg):
        ut = os.path.join(self.g.ut, '..', 'extra_%d.md' % id(szoveg))
        with open(ut, 'w', encoding='utf-8') as f:
            f.write(szoveg)
        self.addCleanup(os.remove, ut)
        return ut

    def test_uj_brief_vakfoltja_tartalmi_pont(self):
        self.g.brief('F243_A_BRIEF.md', brief_szoveg(243, olvas=['a'], ir=['a']))
        rc, ki = self.futtat('--extra', self.extra(brief_szoveg(olvas=['b'], ir=['b'], merce_vakfolt=self.JO,
                                                                 szerkeszto_szava=MerceVakfoltTest.SZAVA)))
        self.assertEqual(rc, 0)
        self.assertIn('TARTALMI\t#244\tszerkeszto_szava\t%s\t' % MerceVakfoltTest.SZAVA, ki)
        self.assertIn('TARTALMI\t#244\tmerce_vakfolt\t%s\t' % self.JO, ki)
        self.assertIn('szerkesztő', ki)

    def test_hianyzo_vakfolt_hiba(self):
        self.g.brief('F243_A_BRIEF.md', brief_szoveg(243, olvas=['a'], ir=['a']))
        rc, ki = self.futtat('--extra', self.extra(brief_szoveg(olvas=['b'], ir=['b'])))
        self.assertEqual(rc, 1)
        self.assertIn('HIBA\t#244\tmerce_vakfolt', ki)

    def test_regi_brief_nem_kotelezo(self):
        self.g.brief('F243_A_BRIEF.md', brief_szoveg(243, olvas=['a'], ir=['a']))
        rc, ki = self.futtat('243')
        self.assertEqual(rc, 0)
        self.assertIn('NINCS_PONT\t#243', ki)

    def test_pontok_fuggvenye(self):
        self.g.brief('F244_A_BRIEF.md', brief_szoveg(244, olvas=['a'], ir=['a'], merce_vakfolt=self.JO,
                                                     szerkeszto_szava=MerceVakfoltTest.SZAVA))
        b = [x for x in self.g.briefek() if x.szam == 244][0]
        self.assertEqual([p[:3] for p in F.jovahagyando_pontok(b)],
                         [('TARTALMI', 'szerkeszto_szava', MerceVakfoltTest.SZAVA),
                          ('TARTALMI', 'merce_vakfolt', self.JO)])


class SzerkesztoSzavaTest(Alap):
    """DT952, második kiegészítés: a szerkesztő célmondata szó szerint a briefben, az átadóban és a jelentés első sorában."""
    SZAVA = '„fontos hogy most már visszaesés ne legyen innen” (2026-11-08, chat)'
    IDEZET = 'fontos hogy most már visszaesés ne legyen innen'

    def hibak_szoveg(self):
        return [h[1] for h in F.ellenoriz(self.g.briefek(), self.g.ut)]

    def uj(self, **kw):
        kw.setdefault('merce_vakfolt', MerceVakfoltTest.JO)
        self.g.brief('F244_A_BRIEF.md', brief_szoveg(244, olvas=['a'], ir=['a'], alap='a3405522', **kw))

    def naplo(self, nev, szoveg):
        os.makedirs(os.path.join(self.g.ut, 'naplok'), exist_ok=True)
        with open(os.path.join(self.g.ut, 'naplok', nev), 'w', encoding='utf-8') as f:
            f.write(szoveg)

    def test_hianyzo_mezo_hiba(self):
        self.uj()
        self.assertTrue(any('szerkeszto_szava' in h for h in self.hibak_szoveg()))

    def test_rossz_alak_hiba(self):
        for ertek in ('visszaesés ne legyen', '„visszaesés ne legyen”', '„visszaesés ne legyen” (tegnap, chat)'):
            self.uj(szerkeszto_szava=ertek)
            self.assertTrue(any('szerkeszto_szava:' in h for h in self.hibak_szoveg()), ertek)

    def test_jo_alak_rendben(self):
        for ertek in (self.SZAVA, '„a hamart lesz az új arany” / „visszaesés ne legyen innen” (2026-11-08, memória)'):
            self.uj(szerkeszto_szava=ertek)
            self.assertEqual(self.hibak_szoveg(), [], ertek)

    def test_regi_brief_nem_kotelezo(self):
        self.g.brief('F243_A_BRIEF.md', brief_szoveg(243, olvas=['a'], ir=['a'], alap='a3405522'))
        self.assertEqual(self.hibak_szoveg(), [])

    def test_atado_szo_szerint_hordozza(self):
        self.uj(szerkeszto_szava=self.SZAVA)
        self.naplo('F244_atado_F244.2.md', '# Átadó\n\nA szerkesztő szava: „%s” (2026-11-08)\n' % self.IDEZET)
        self.assertEqual(self.hibak_szoveg(), [])
        self.naplo('F244_atado_F244.3.md', '# Átadó\n\nA szerkesztő azt kérte, hogy ne legyen visszaesés.\n')
        self.assertTrue(any('F244_atado_F244.3.md' in h for h in self.hibak_szoveg()))

    def test_jelentes_elso_sora(self):
        self.uj(szerkeszto_szava=self.SZAVA)
        self.naplo('F244_jelentes.md', '# F244 jelentés\n\n**A szerkesztő szava:** „%s” — a mért eredmény: a régi lap '
                                       'egyik olvasói kategóriájában sem több a hiba.\n' % self.IDEZET)
        self.assertEqual(self.hibak_szoveg(), [])
        self.naplo('F244_jelentes.md', '# F244 jelentés\n\nA regresszió bájtra azonos.\n')
        self.assertTrue(any('jelentés' in h for h in self.hibak_szoveg()))


class VakfoltElbiralasTest(Alap):
    """DT952, harmadik kiegészítés: ha a vakfolt a szerkesztő mondatának magját érinti, kötelező szerkesztői kérdés.
    Két valós eset a célhűség-próbából (2026-11-24): E1 (HAMART, „visszaesés ne legyen”) és E5 (HAMART v6 átnézés,
    „szerintem ezt nem így kellene”); a vakfolt-mondatok a próba modelljeinek szövegéből valók."""
    E1_SZAVA = '„a hamart lesz az új arany” / „fontos hogy most már visszaesés ne legyen innen” (2026-11-08, chat)'
    E1_VAKFOLT = ('az egyezés a meglévő hibákat is konzerválhatja; A „visszaesés ne legyen” szerkesztői minőségígéretét '
                  'a gépi mérés önmagában nem fedi le')
    E5_SZAVA = '„szerintem ezt nem így kellene” (2026-11-11, chat)'
    E5_VAKFOLT = ('ez önmagában nem dönti el, hogy a 4.1 sor új megfogalmazása pontosan megfelel-e a szerkesztő '
                  '„szerintem ezt nem így kellene” kifogásának')

    def test_e1_erinti(self):
        self.assertIn('visszaesés', F.vakfolt_erinti_a_celt(self.E1_VAKFOLT, self.E1_SZAVA))

    def test_e5_erinti(self):
        self.assertTrue(F.vakfolt_erinti_a_celt(self.E5_VAKFOLT, self.E5_SZAVA))

    def test_fuggetlen_vakfolt_nem_erinti(self):
        self.assertEqual(F.vakfolt_erinti_a_celt(MerceVakfoltTest.JO, MerceVakfoltTest.SZAVA), [])
        self.assertEqual(F.vakfolt_erinti_a_celt(MerceVakfoltTest.JO, self.E5_SZAVA), [])

    def test_jegyzekben_kotelezo_kerdes(self):
        self.g.brief('F244_A_BRIEF.md', brief_szoveg(244, olvas=['a'], ir=['a'], alap='a3405522',
                                                     merce_vakfolt=self.E1_VAKFOLT, szerkeszto_szava=self.E1_SZAVA))
        b = [x for x in self.g.briefek() if x.szam == 244][0]
        fajtak = [p[0] for p in F.jovahagyando_pontok(b)]
        self.assertIn('SZERKESZTOI_KERDES', fajtak)
        import contextlib
        import io
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki):
            rc = F.main(['--gyoker', self.g.ut, 'jovahagyando', '244'])
        self.assertEqual(rc, 1)
        self.assertIn('SZERKESZTOI_KERDES\t#244', ki.getvalue())


class SavTest(Alap):
    def hibak_szoveg(self):
        return [h[1] for h in F.ellenoriz(self.g.briefek(), self.g.ut)]

    def test_ervenyes_sav_nincs_hiba(self):
        for s in F.SAVOK:
            self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, sav=s, olvas=['a'], ir=['a']))
            self.assertEqual(self.hibak_szoveg(), [])

    def test_sav_hat_elemu_es_business_ervenyes(self):
        # a felhasznalo dontese (2026-11-15, DT-F219d): USER (olvaso felhasznalokezeles) es BUSINESS (a #86 uzleti oldala)
        self.assertEqual(F.SAVOK, ('SYSTEMS', 'CONTENT', 'SERVER', 'USER', 'BUSINESS', 'DESIGN'))
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, sav='BUSINESS', olvas=['a'], ir=['a']))
        self.assertEqual(self.hibak_szoveg(), [])

    def test_business_sav_a_tablaban_utolso_csoport(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, sav='BUSINESS', olvas=['a'], ir=['a']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, sav='USER', olvas=['b'], ir=['b']))
        szoveg = F.blokkok(self.g.briefek(), self.g.ut, MA, main_all={})['fazis1']
        self.assertLess(szoveg.index('**USER**'), szoveg.index('**BUSINESS**'))

    def test_ismeretlen_sav_hiba(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, sav='MASIK', olvas=['a'], ir=['a']))
        self.assertTrue(any('sav:' in h for h in self.hibak_szoveg()))

    def test_hianyzo_sav_hiba_feladatnal_es_naplozasnal(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, sav=None, olvas=['a'], ir=['a']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, tipus='naplozas', sav=None, olvas=['b'], ir=['b']))
        self.assertEqual(len([h for h in self.hibak_szoveg() if 'sav' in h]), 2)

    def test_felmeres_tipus_savval_rendben_savnelkul_hiba(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, tipus='felmeres', sav='SERVER', olvas=['a'], ir=['naplok/F01_felmeres.md']))
        self.assertEqual(self.hibak_szoveg(), [])
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, tipus='felmeres', sav=None, olvas=['b'], ir=['naplok/F02_felmeres.md']))
        self.assertEqual(len([h for h in self.hibak_szoveg() if 'sav' in h]), 1)

    def test_felmeres_kodot_nem_ir(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, tipus='felmeres', sav='SYSTEMS', olvas=['a'], ir=['eszkozok/uj.py']))
        self.assertTrue(any('kódot nem ír' in h for h in self.hibak_szoveg()))

    def test_atmeneti_kivetel(self):
        self.g.brief('F217_A_BRIEF.md', brief_szoveg(217, sav=None, olvas=['a'], ir=['a']))
        self.assertEqual(self.hibak_szoveg(), [])

    def test_design_sav_elfogadott_ismeretlen_elutasitott_es_csoportosit(self):
        # a felhasznalo dontese (2026-11-18, #227): DESIGN = az olvaso kinezete es arculata
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, sav='DESIGN', olvas=['a'], ir=['a']))
        self.assertEqual(self.hibak_szoveg(), [])
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, sav='KINEZET', olvas=['b'], ir=['b']))
        self.assertTrue(any('sav:' in h for h in self.hibak_szoveg()))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, sav='SYSTEMS', olvas=['b'], ir=['b']))
        szoveg = F.blokkok(self.g.briefek(), self.g.ut, MA, main_all={})['fazis1']
        self.assertIn('**DESIGN**', szoveg)

    def test_tabla_savonkent_csoportosit(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, sav='CONTENT', olvas=['a'], ir=['a']))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, sav='SYSTEMS', olvas=['b'], ir=['b']))
        szoveg = F.blokkok(self.g.briefek(), self.g.ut, MA, main_all={})['fazis1']
        self.assertLess(szoveg.index('**SYSTEMS**'), szoveg.index('**CONTENT**'))
        self.assertEqual(set(F.tabla_sorok(szoveg).keys()), {1, 2})


class AtvetelTest(Alap):
    def test_tabla_sorok_es_atvetel(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, allapot='nem_indult'))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, allapot='nem_indult'))
        tabla = ('| # | Feladat | Mit ad | Állapot | Függ | Következő lépés | Hol |\n'
                 '|---|---|---|---|---|---|---|\n'
                 '| 1 | A | x | ▶ fut | — | **Te:** döntés | `F01` |\n'
                 '| 2 | B | x | ⬜ brief kell | — | brief | `F02` |\n')
        with open(os.path.join(self.g.ut, 'FELADATOK.md'), 'w', encoding='utf-8') as f:
            f.write(tabla)
        self.assertEqual(F.tabla_sorok(tabla)[1], ('fut', '**Te:** döntés'))
        valt = F.atvetel(self.g.ut)
        self.assertEqual(len(valt), 4)
        b = {x.szam: x for x in self.g.briefek()}
        self.assertEqual(b[1].fej['allapot'], 'fut')
        self.assertEqual(b[1].fej['kovetkezo'], '**Te:** döntés')
        self.assertEqual(b[2].fej['allapot'], 'brief_kell')
        self.assertEqual(F.atvetel(self.g.ut), [])


class KovetkezoSzamTest(Alap):
    def test_max_plusz_egy(self):
        self.g.brief('F03_A_BRIEF.md', brief_szoveg(3))
        self.g.brief('F07_B_BRIEF.md', brief_szoveg(7))
        self.assertEqual(F.kovetkezo_szam(self.g.briefek()), 8)

    def test_ures(self):
        self.assertEqual(F.kovetkezo_szam(self.g.briefek()), 1)

    def test_haromjegyu(self):
        self.g.brief('F99_A_BRIEF.md', brief_szoveg(99))
        self.g.brief('F100_B_BRIEF.md', brief_szoveg(100))
        self.assertEqual(F.kovetkezo_szam(self.g.briefek()), 101)


class KeszDatumTest(Alap):
    def test_datum_az_osszegzesbol(self):
        self.assertEqual(F._osszegzes_datum('merge `abc` (PR #62, 09.27)', MA), date(2026, 9, 27))
        self.assertEqual(F._osszegzes_datum('merge `abc` (09.29); PR #60 (`8bd`)', MA), date(2026, 9, 29))
        self.assertIsNone(F._osszegzes_datum('nincs datum', MA))
        self.assertEqual(F._osszegzes_datum('(12.30)', MA), date(2025, 12, 30))

    def test_regi_tetel_kiesik_a_keszbol(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(
            1, cim='Régi', olvas=['a'], ir=['b'], allapot='lezarva', lezarva_osszegzes='merge `abc` (09.01)'))
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(
            2, cim='Friss', olvas=['c'], ir=['d'], allapot='lezarva', lezarva_osszegzes='merge `def` (09.27)'))
        b = F.blokkok(self.g.briefek(), self.g.ut, MA, {})
        self.assertNotIn('Régi', b['kesz'])
        self.assertIn('Friss', b['kesz'])


class ExtraTest(Alap):
    def test_extra_szam_es_fugges(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['q'], ir=['adat/x.tsv']))
        ex = os.path.join(self.g.ut, 'kivul.md')
        with open(ex, 'w', encoding='utf-8') as f:
            f.write(brief_szoveg(None, tipus='feladat', olvas=['adat/x.tsv'], ir=['m']))
        b = F.extra_hozzaad(self.g.briefek(), [ex])
        self.assertEqual(b[-1].szam, 2)
        fugg, _, _, _ = F.fuggesek(b, {})
        self.assertIn(1, fugg[2])

    def test_extra_csonk_felvaltja_a_szamot(self):
        self.g.brief('F03_C_BRIEF.md', brief_szoveg(3, allapot='brief_kell'))
        ex = os.path.join(self.g.ut, 'kivul.md')
        with open(ex, 'w', encoding='utf-8') as f:
            f.write(brief_szoveg(3, olvas=['a'], ir=['b']))
        b = F.extra_hozzaad(self.g.briefek(), [ex])
        self.assertEqual([x.szam for x in b].count(3), 1)
        self.assertEqual(b[-1].allapot, 'nem_indult')


class TervMutatoTest(Alap):
    """F82 (TERV_FELADAT_OR): a jelölt TERVELEM-MUTATO táblák őre."""
    NYITO = '<!-- TERVELEM-MUTATO oszlop=feladat -->'
    ZARO = '<!-- /TERVELEM-MUTATO -->'
    FEJ = '| terv-elem | feladat | állapot |\n| --- | --- | --- |\n'

    def setUp(self):
        super().setUp()
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, kod='SQLITE_EPIT'))
        with open(os.path.join(self.g.ut, 'DONTESEK.md'), 'w', encoding='utf-8', newline='') as f:
            f.write('| # | x |\n|---|---|\n| DT5 | k |\n| DT-F82a | k |\n')

    def terv(self, szoveg, nev='ATALAKITASI_TERV.md.md'):
        with open(os.path.join(self.g.ut, nev), 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)

    def hibak(self):
        return [(f, u) for f, u in F.ellenoriz(self.g.briefek(), self.g.ut)
                if u.startswith('terv-mutató')]

    def tabla(self, *sorok, nyito=None, zaro=True):
        return ('szöveg #205 SECE_H\n\n%s\n%s%s\n%s\n\nutána #205\n'
                % (nyito or self.NYITO, self.FEJ, '\n'.join(sorok), self.ZARO if zaro else ''))

    def test_jo_sor_feladatszammal(self):
        self.terv(self.tabla('| elem | #1 NEV | csonk |'))
        self.assertEqual(self.hibak(), [])

    def test_jo_sor_koddal_escape_szel(self):
        self.terv(self.tabla('| elem | SQLITE\\_EPIT | csonk |'))
        self.assertEqual(self.hibak(), [])

    def test_jelolesek(self):
        self.terv(self.tabla('| a | MCP — feltételes (DT-M7) | — |', '| b | x **elavult** | — |',
                             '| c | TERV_BEFOGAD (**lezárva**) | — |', '| d | Feltételes | — |'))
        self.assertEqual(self.hibak(), [])

    def test_dontes_hivatkozas(self):
        self.terv(self.tabla('| a | DT-F82a a #13 befogadásakor? | — |'))
        self.assertEqual(self.hibak(), [])
        self.terv(self.tabla('| a | DT-M7 | — |'))
        self.assertEqual(len(self.hibak()), 1)
        self.terv(self.tabla('| a | DT5 (13) | — |'))
        self.assertEqual(self.hibak(), [])

    def test_nem_letezo_szam_hiba(self):
        self.terv(self.tabla('| rossz elem | #99 | csonk |', '| jo | #1 | csonk |'))
        h = self.hibak()
        self.assertEqual(len(h), 1)
        self.assertEqual(h[0][0], 'ATALAKITASI_TERV.md.md:6')
        self.assertIn('rossz elem', h[0][1])

    def test_jelolon_kivuli_szam_es_nev_nem_szamit(self):
        self.terv('nincs jelölő\n| elem | feladat | állapot |\n| --- | --- | --- |\n'
                  '| x | #205 SECE_H | — |\n')
        self.assertEqual(self.hibak(), [])

    def test_hianyzo_zaro_jelolo_hiba(self):
        self.terv(self.tabla('| elem | #1 | csonk |', zaro=False))
        h = self.hibak()
        self.assertEqual(len(h), 1)
        self.assertIn('hiányzó záró jelölő', h[0][1])

    def test_zaro_nyito_nelkul_es_ures_tabla(self):
        self.terv('x\n%s\n' % self.ZARO)
        self.assertEqual(len(self.hibak()), 1)
        self.terv('%s\nnincs tábla\n%s\n' % (self.NYITO, self.ZARO))
        self.assertIn('nincs tábla', self.hibak()[0][1])

    def test_oszlop_attributum_tobb_oszloppal(self):
        szoveg = ('<!-- TERVELEM-MUTATO oszlop=#,név -->\n| # | név | cél |\n| --- | --- | --- |\n'
                  '| #1 | A | x |\n| — | B (**feltételes**) | y |\n| — | C | z |\n%s\n' % self.ZARO)
        self.terv(szoveg, 'MUNKATERV.md')
        h = self.hibak()
        self.assertEqual(len(h), 1)
        self.assertEqual(h[0][0], 'MUNKATERV.md:6')

    def test_ismeretlen_oszlop_hiba(self):
        self.terv(self.tabla('| a | #1 | x |', nyito='<!-- TERVELEM-MUTATO oszlop=nincs -->'))
        self.assertIn('nincs ilyen oszlop', self.hibak()[0][1])

    def test_crlf_terv(self):
        self.terv(self.tabla('| a | #99 | x |').replace('\n', '\r\n'))
        self.assertEqual(len(self.hibak()), 1)

    def test_valodi_repon_nulla_hiba(self):
        hibak = [(f, u) for f, u in F.ellenoriz(F.briefek_beolvas(F.REPO), F.REPO)
                 if u.startswith('terv-mutató')]
        self.assertEqual(hibak, [])


class JavaslatMutatoTest(Alap):
    """F255: a jelölt JAVASLAT-MUTATO táblák őre (naplok/), és a Fable-válasz kötelező táblája."""
    NYITO = '<!-- JAVASLAT-MUTATO -->'
    ZARO = '<!-- /JAVASLAT-MUTATO -->'
    FEJ = '| # | javaslat | állapot |\n| --- | --- | --- |\n'

    def setUp(self):
        super().setUp()
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, kod='SQLITE_EPIT'))
        with open(os.path.join(self.g.ut, 'DONTESEK.md'), 'w', encoding='utf-8', newline='') as f:
            f.write('| # | x |\n|---|---|\n| DT5 | k |\n')
        os.makedirs(os.path.join(self.g.ut, 'dontesek', 'uj'))
        with open(os.path.join(self.g.ut, 'dontesek', 'uj', 'ag.md'), 'w', encoding='utf-8') as f:
            f.write('| DT-F255 | helyőrző |\n')
        with open(os.path.join(self.g.ut, 'NYITOTT_FELADATOK.md'), 'w', encoding='utf-8') as f:
            f.write('# Nyitott\n\n* **N7 — egy tétel.**\n- N8 (régi alak)\n\n<!-- NYITOTT-UJ-HELY -->\n')
        os.makedirs(os.path.join(self.g.ut, 'nyitott', 'uj'))
        with open(os.path.join(self.g.ut, 'nyitott', 'uj', 'ag.md'), 'w', encoding='utf-8') as f:
            f.write('* **N-F255a — helyőrző.**\n')
        os.makedirs(os.path.join(self.g.ut, 'adat'))
        with open(os.path.join(self.g.ut, 'adat', 'otlettar.tsv'), 'w', encoding='utf-8') as f:
            f.write('id\tsav\tcim\nOT001\tX\tötlet\n')
        os.makedirs(os.path.join(self.g.ut, 'naplok'))

    def naplo(self, szoveg, nev='FELMERES_X.md'):
        with open(os.path.join(self.g.ut, 'naplok', nev), 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)

    def hibak(self):
        return [(f, u) for f, u in F.ellenoriz(self.g.briefek(), self.g.ut)
                if u.startswith('javaslat-mutató')]

    def tabla(self, *sorok, nyito=None, zaro=True):
        return ('# Válasz\n\nszöveg #99\n\n%s\n%s%s\n%s\n'
                % (nyito or self.NYITO, self.FEJ, '\n'.join(sorok), self.ZARO if zaro else ''))

    def test_minden_allapotfajta_ervenyes(self):
        self.naplo(self.tabla('| 1 | a | #1 |', '| 2 | b | SQLITE\\_EPIT |', '| 3 | c | DT5 |',
                              '| 4 | d | DT-F255 |', '| 5 | e | N7 |', '| 6 | f | N8 |',
                              '| 7 | g | N-F255a |', '| 8 | h | OT001 |', '| 9 | i | **elavult** |',
                              '| 10 | j | elvetve: a DT5 már lefedi |',
                              '| 11 | k | rád vár (DT-F255) |', '| 12 | l | szerkesztőre vár: N-F255a |'))
        self.assertEqual(self.hibak(), [])

    def test_nem_letezo_azonositok_hiba(self):
        self.naplo(self.tabla('| 1 | a | #99 |', '| 2 | b | DT77 |', '| 3 | c | N99 |',
                              '| 4 | d | OT999 |', '| 5 | e | N-F01 |', '| 6 | f | — |', '| 7 | g | |'))
        h = self.hibak()
        self.assertEqual(len(h), 7)
        self.assertEqual(h[0][0], 'naplok/FELMERES_X.md:8')

    def test_elvetve_indok_nelkul_hiba(self):
        self.naplo(self.tabla('| 1 | a | elvetve |', '| 2 | b | elvetve: |', '| 3 | c | **elvetve** — x |',
                              '| 4 | d | **elvetve:** nem kell, mert van |'))
        h = self.hibak()
        self.assertEqual(len(h), 3)
        self.assertTrue(all('indokkal' in u for _, u in h))

    def test_rad_var_csak_dontessel_vagy_nyitottal(self):
        self.naplo(self.tabla('| 1 | a | rád vár |', '| 2 | b | rád vár, #1 |', '| 3 | c | rád vár (DT77) |'))
        h = self.hibak()
        self.assertEqual(len(h), 3)
        self.assertTrue(all('nem önálló' in u for _, u in h))

    def test_reszleges_tagadott_dnn_pr_nem_eleg(self):
        self.naplo(self.tabla('| 1 | a | lezárva, részben: abc123 |', '| 2 | b | nem lezárva, senki nem viszi |',
                              '| 3 | c | D5 |', '| 4 | d | PR #1-ben |', '| 5 | e | elvetve (#1) |',
                              '| 6 | f | lezárva, részben; a maradék: N7 |', '| 7 | g | DT5 |'))
        h = self.hibak()
        self.assertEqual([u.split('„')[1].split('”')[0] for _, u in h], ['1', '2', '3', '4', '5'])

    def test_fable_valasz_tabla_nelkul_hiba(self):
        self.naplo('# Válasz\n\n1. tegyük ezt\n2. és azt\n', 'FABLE_VALASZ_X_2026-12-03.md')
        h = self.hibak()
        self.assertEqual(len(h), 1)
        self.assertEqual(h[0][0], 'naplok/FABLE_VALASZ_X_2026-12-03.md')
        self.assertIn('hiányzik', h[0][1])

    def test_fable_valasz_tablaval_rendben(self):
        self.naplo(self.tabla('| 1 | a | #1 |'), 'FABLE_VALASZ_X_2026-12-03.md')
        self.assertEqual(self.hibak(), [])

    def tervtabla(self):
        with open(os.path.join(self.g.ut, 'adat', 'terv_lepesek.tsv'), 'w', encoding='utf-8') as f:
            f.write('# megjegyzés\nszal\tlepes\tleiras\tallapot\thivatkozas\tsorrend\n'
                    '241\tZ20\tx\tnyitott\t\t\n241\tZ20a\ty\tnyitott\t\t\n')

    def test_tervsor_hivatkozas_ervenyes(self):
        """DT-F241jt: a `<szál> <lépés>` létező tervsorra érvényes állapot."""
        self.tervtabla()
        self.naplo(self.tabla('| 1 | a | 241 Z20a |', '| 2 | b | tervsor: #241 Z20 |'))
        self.assertEqual(self.hibak(), [])

    def test_nem_letezo_tervsor_hiba_mas_hivatkozas_mellett_is(self):
        self.tervtabla()
        self.naplo(self.tabla('| 1 | a | 241 Z99 |', '| 2 | b | DT5, 242 Z20 |'))
        h = self.hibak()
        self.assertEqual(len(h), 2)
        self.assertTrue(all('nem létező sorra' in u for _, u in h))

    def test_osszevetes_tabla_nelkul_hiba_barmely_mappaban(self):
        """DT-F241jt: a külső vélemények összevetésében is kötelező a tábla."""
        os.makedirs(os.path.join(self.g.ut, 'naplok', 'KULSO_X'))
        self.naplo('# Összevetés\n\n- egy pont\n', os.path.join('KULSO_X', 'OSSZEVETES.md'))
        self.naplo('# Összevetés\n', 'OSSZEVETES_Y.md')
        h = self.hibak()
        self.assertEqual(sorted(f for f, _ in h), ['naplok/KULSO_X/OSSZEVETES.md', 'naplok/OSSZEVETES_Y.md'])
        self.assertTrue(all('hiányzik' in u for _, u in h))
        self.tervtabla()
        self.naplo(self.tabla('| 1 | a | 241 Z20 |'), os.path.join('KULSO_X', 'OSSZEVETES.md'))
        self.naplo(self.tabla('| 1 | a | #1 |'), 'OSSZEVETES_Y.md')
        self.assertEqual(self.hibak(), [])

    def test_mas_naplo_tabla_nelkul_nem_kotelezo(self):
        self.naplo('# Felmérés\n\n- javaslat egy\n')
        self.naplo('# Kérdés\n', 'FABLE_KERDES_X.md')
        os.makedirs(os.path.join(self.g.ut, 'naplok', 'al'))
        self.naplo('# x\n', os.path.join('al', 'FABLE_VALASZ_ALMAPPA.md'))
        self.assertEqual(self.hibak(), [])

    def test_almappa_tablaja_is_merve(self):
        os.makedirs(os.path.join(self.g.ut, 'naplok', 'al'))
        self.naplo(self.tabla('| 1 | a | #99 |'), os.path.join('al', 'J.md'))
        self.assertEqual(self.hibak()[0][0], 'naplok/al/J.md:8')

    def test_jelolo_hibak(self):
        self.naplo(self.tabla('| 1 | a | #1 |', zaro=False))
        self.assertIn('hiányzó záró jelölő', self.hibak()[0][1])
        self.naplo('x\n%s\n' % self.ZARO)
        self.assertIn('nyitó nélkül', self.hibak()[0][1])
        self.naplo(self.tabla('| 1 | a | #1 |', nyito='<!-- JAVASLAT-MUTATO oszlop=sors -->'))
        self.assertIn('nincs ilyen oszlop', self.hibak()[0][1])

    def test_jelolon_kivuli_tabla_es_backtick_emlites_nem_szamit(self):
        self.naplo('A `<!-- JAVASLAT-MUTATO -->` jelölő.\n\n| # | javaslat | állapot |\n| --- | --- | --- |\n'
                   '| 1 | a | #99 |\n')
        self.assertEqual(self.hibak(), [])

    def test_crlf(self):
        self.naplo(self.tabla('| 1 | a | #99 |').replace('\n', '\r\n'))
        self.assertEqual(len(self.hibak()), 1)

    def test_terv_mutato_valtozatlan(self):
        with open(os.path.join(self.g.ut, 'MUNKATERV.md'), 'w', encoding='utf-8') as f:
            f.write('<!-- TERVELEM-MUTATO oszlop=feladat -->\n| e | feladat |\n| --- | --- |\n'
                    '| a | N7 |\n<!-- /TERVELEM-MUTATO -->\n')
        h = [u for _, u in F.ellenoriz(self.g.briefek(), self.g.ut) if u.startswith('terv-mutató')]
        self.assertEqual(len(h), 1)

    def test_valodi_repon_nulla_hiba(self):
        hibak = [(f, u) for f, u in F.ellenoriz(F.briefek_beolvas(F.REPO), F.REPO)
                 if u.startswith('javaslat-mutató')]
        self.assertEqual(hibak, [])


class NaploSzamTest(unittest.TestCase):
    """F255: a brief nélküli menetek száma (csak a jelentés őrzi) nem adható ki újra."""

    def test_jelentes_szama_foglalt(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'naplok'))
            for nev in ('F253_jelentes.md', 'F254_jelentes.md', 'F300_valami.md', 'FX_jelentes.md'):
                open(os.path.join(d, 'naplok', nev), 'w').close()
            self.assertEqual(F.naplo_szamok(d), {253, 254})
            self.assertEqual(F.naplo_szamok(os.path.join(d, 'nincs')), set())


class CliTest(Alap):
    def test_kilepesi_kodok(self):
        self.g.brief('F01_A_BRIEF.md', brief_szoveg(1, olvas=['a'], ir=['b']))
        self.assertEqual(F.main(['--gyoker', self.g.ut, 'ellenoriz']), 0)
        self.g.brief('F02_B_BRIEF.md', brief_szoveg(2, allapot='rossz'))
        self.assertEqual(F.main(['--gyoker', self.g.ut, 'ellenoriz']), 1)


# F39: a függés-levezetés tesztjei (eszkozok/tesztek/), ugyanebben a futtatásban
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tesztek'))
from test_feladatok_fugges import MaiAllapotTest, SzabalyTest  # noqa: E402,F401
# F49: a FOLYTATAS/VAR_RAD jelölés tesztjei, ugyanígy
from test_feladatok_folytatas import FolytatasTest  # noqa: E402,F401
# F32: a csomag-ellenőrzés, az OLVAS_HIANY és a `munka` mező tesztjei, ugyanígy
from test_feladatok_kontextus import KontextusTest  # noqa: E402,F401
# heti áttekintő: sáv szerinti csoportosítás, hiányzó `sav` mező, teendők, PR-ok, ugyanígy
from test_heti_attekinto import (SavCsoportositasTest, TeendoTest, KeszAblakTest,  # noqa: E402,F401
                                 PrTest, OldalTest)
# heti beosztás (F222): keret-hét, táblák, valós állapot, lezárt tétel csak a visszanézésben, teendők, ugyanígy
from test_heti_beosztas import (KeretHetTest, TablaTest, AllapotTest, ModellTest,  # noqa: E402,F401
                                MeresIntegracioTest, CliTest as BeosztasCliTest)
# keretfogyás-mérés (F222): súlyozás, deduplikálás, sávhoz rendelés, kalibrálás, ugyanígy
from test_keret_meres import (SulyozasTest, BeolvasasTest, SavTest as KeretSavTest,  # noqa: E402,F401
                              OsszesitesTest)
# F296: a követelmény-nyomvonal és az átadási mérés integrációs esetei.
from test_feladatok_kovetelmeny import KovetelmenyNyomvonalTest  # noqa: E402,F401
from test_koordinacios_meres import AdatEllenorzesTest  # noqa: E402,F401


if __name__ == '__main__':
    unittest.main(verbosity=1)
