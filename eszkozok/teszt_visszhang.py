#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_visszhang.py -- F176 (VISSZHANG_ADAT) tesztek:
  * az arany-kapu (nyilt_mag_kapu.py ARANY) a 0,5% / 2% / 6% mesterseges esetre a harom szintet adja
    (rendben / FIGYELMEZTETES / BUKAS), a hatarertekeken (1,0% es 5,0%) meg nem lep at;
  * a BDB-gyorsitotar masodik futasa nem ker le ujra (a "nincs rokon iras" a fejlecben rogzul, nem sor);
  * a BDB-token szetvalogatas (arab / etiop / szir, Unicode-blokk szerint; heber es latin nem);
  * az ot visszhang-tabla szerkezete: oszlopszam, igehely-forma, a README tetelszama egyezik a sorszammal,
    a THGNT-szoveg nem szerepel, a Vulgata-lábjegyzet nem szerepel, a HAMART-001 elso futasanak elvart eredmenye.
    (A tablateszteket csak akkor futtatja, ha a tablak a repoban megvannak.)
  * N181/N183: a megfelelo_kinyer.py a kezi es a modell LXX-sort meghagyja, a Targum versszovege Karoli-kulcson all.

    python eszkozok/teszt_visszhang.py
"""
import os
import re
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

HELY = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(HELY)
sys.path.insert(0, HELY)
sys.path.insert(0, os.path.join(HELY, 'visszhang'))

import nyilt_mag_kapu as KAPU  # noqa: E402
import bdb_rokon as B  # noqa: E402
import kozos as KZ  # noqa: E402
import ideiglenes_hely as IH  # noqa: E402

KONK = os.path.join(GYOKER, 'konkordancia')


def olvas(nev):
    return KZ.olvas_tsv(os.path.join(KONK, nev))


def szoveg_fajl(ut):
    with open(ut, encoding='utf-8') as f:
        return f.read()


class AranyKapu(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.readme = os.path.join(self.tmp, 'README.md')
        # a tetelszam a README gepi tablajabol jon (1000-1000 tetel); a kapu a fajlt innen olvassa
        with open(self.readme, 'w', encoding='utf-8') as f:
            f.write('| dataset | fajl | tetel | sha256 | licenc |\n|---|---|---|---|---|\n')
            for n in ('TesztA', 'TesztB', 'TesztC', 'TesztD', 'TesztE'):
                f.write('| %s | konkordancia/%s.tsv | 1000 | x | y |\n' % (n, n))
        self.regi = KAPU.VISSZHANG_README
        KAPU.VISSZHANG_README = self.readme

    def tearDown(self):
        KAPU.VISSZHANG_README = self.regi

    def csomag(self, darabok):
        sorok = ['motivum_azonosito\tforras_dataset\tszotar']
        for n, d in darabok.items():
            sorok += ['X-001\t%s\t' % n] * d
        return {'elofordulasok.tsv': '# GENERÁLT\n' + '\n'.join(sorok) + '\n'}

    def test_harom_szint(self):
        # 5 / 1000 = 0,5% ; 20 / 1000 = 2% ; 60 / 1000 = 6%
        ki = KAPU.ell_arany(self.csomag({'TesztA': 5, 'TesztB': 20, 'TesztC': 60}))
        szint = {t.idezet: t.suly for t in ki}
        self.assertNotIn('TesztA', szint)                         # 0,5% -> semmi
        self.assertEqual(szint['TesztB'], KAPU.FIGY)              # 2% -> FIGYELMEZTETES
        self.assertEqual(szint['TesztC'], KAPU.BUKAS)             # 6% -> BUKAS
        self.assertTrue(any(s.startswith('TesztC: 60 / 1000 = 6.00%') for s in KAPU.ARANY_INFO))

    def test_hatarertek_nem_lep_at(self):
        ki = KAPU.ell_arany(self.csomag({'TesztD': 10, 'TesztE': 50}))     # 1,0% es 5,0%
        szint = {t.idezet: t.suly for t in ki}
        self.assertNotIn('TesztD', szint)                         # pontosan 1% meg rendben
        self.assertEqual(szint['TesztE'], KAPU.FIGY)              # pontosan 5% meg csak FIGYELMEZTETES, nem BUKAS

    def test_szint_fuggveny(self):
        self.assertEqual(KAPU.arany_szint(5, 1000)[1], 'rendben')
        self.assertEqual(KAPU.arany_szint(20, 1000)[1], 'figy')
        self.assertEqual(KAPU.arany_szint(60, 1000)[1], 'hiba')
        self.assertEqual(KAPU.arany_szint(1, 0)[1], 'ismeretlen')

    def test_ismeretlen_tetelszam_figyelmeztet(self):
        ki = KAPU.ell_arany(self.csomag({'NincsTetelszam': 3}))
        szint = {t.idezet: t.suly for t in ki}
        self.assertEqual(szint['NincsTetelszam'], KAPU.FIGY)      # nem ellenorizheto arany: FIGYELMEZTETES, nem csend
        self.assertTrue(any(s.startswith('NincsTetelszam: 3 / ?') for s in KAPU.ARANY_INFO))

    def test_tobbforrasu_sor(self):
        cs = {'elofordulasok.tsv': 'motivum_azonosito\tforras_dataset\tszotar\nX-001\tTesztA; TesztB\tTesztA\n'}
        KAPU.ell_arany(cs)
        info = ' | '.join(KAPU.ARANY_INFO)
        self.assertIn('TesztA: 1 / 1000', info)                   # egy sor egyszer szamit, akkor is, ha ketszer nevezi
        self.assertIn('TesztB: 1 / 1000', info)

    def test_readme_tabla_olvasasa(self):
        t = KAPU.visszhang_tetelszamok(szoveg_fajl(os.path.join(KONK, 'VISSZHANG_README.md')))
        for n in ('Targum_PD', 'Vulgata_Clementina', 'SBLGNT_apparatus', 'TAGNT_valtozatok', 'BDB_rokon_irasok'):
            self.assertIn(n, t)
        self.assertEqual(t['BDB_rokon_irasok'][1], 'sor')


class BdbToken(unittest.TestCase):
    def test_iras_szerinti_szetvalogatas(self):
        szoveg = 'Arabic سحت extirpate; Ethiopic ሰሐጠ: injure; Aramaic שחת , ܫܚܛ (assim.) Greek θεός shachath'
        ki = B.tokenek(szoveg)
        nyelvek = [n for n, _, _ in ki]
        self.assertEqual(nyelvek, ['arab', 'etióp', 'szír'])      # heber, gorog, latin nem
        self.assertEqual(ki[0][1], 'سحت')

    def test_latin_heber_nem_token(self):
        self.assertEqual(B.tokenek('shachath שחת θεός'), [])


class BdbGyorsitotar(unittest.TestCase):
    ENTRY = [{'parent_lexicon': 'BDB Dictionary', 'headword': 'x', 'rid': 'BDBT1', 'strong_numbers': ['7843'],
              'content': {'senses': [{'definition': 'destroy; Arabic سحت extirpate; Ethiopic ሰሐጠ: injure; Syriac ܫܚܛ mutilate'}]}}]

    def setUp(self):
        self.ki = os.path.join(tempfile.mkdtemp(), 'BDB_rokon_irasok.tsv')
        self.hivas = []

    def lekero(self, szo, volt):
        self.hivas.append(szo)
        # a H7843 talal; a H2555 BDB-szocikket talal, de nincs benne rokon irast
        if szo == B.fejszo('H2555'):
            return [{'parent_lexicon': 'BDB Dictionary', 'headword': 'y', 'strong_numbers': ['2555'],
                     'content': {'senses': [{'definition': 'violence'}]}}]
        return self.ENTRY

    def nem_hivhato(self, szo, volt):
        raise AssertionError('a gyorsitotar-talalatnal nem szabad lekerdezni: %s' % szo)

    def test_masodik_futas_nem_kerdez(self):
        jel, keres, sorok = B.fut(['H7843', 'H2555'], self.ki, self.lekero)
        self.assertEqual(keres, 2)
        self.assertEqual(len(sorok), 3)                            # arab, etiop, szir
        self.assertEqual(sorted(s[2] for s in sorok), ['arab', 'etióp', 'szír'])
        szoveg = szoveg_fajl(self.ki)
        self.assertIn('# lekérdezve: H2555 | ', szoveg)            # a "nincs rokon iras" a fejlecben van ...
        self.assertIn('rokon_írás_sor=0', szoveg)
        self.assertEqual(sum(1 for s in szoveg.split('\n') if s.startswith('H2555\t')), 0)   # ... nem sorkent
        # masodik futas: semmi lekeres
        jel2, keres2, sorok2 = B.fut(['H7843', 'H2555'], self.ki, self.nem_hivhato)
        self.assertEqual(keres2, 0)
        self.assertEqual(len(sorok2), 3)
        self.assertEqual([j[1] for j in jel2], ['gyorsítótárban', 'gyorsítótárban'])
        # a fajl bajtra azonos (determinisztikus)
        self.assertEqual(szoveg_fajl(self.ki), szoveg)

    def test_uj_strong_csak_az_hianyzot_kerdezi(self):
        B.fut(['H7843'], self.ki, self.lekero)
        n0 = len(self.hivas)
        jel, keres, sorok = B.fut(['H7843', 'H2555'], self.ki, self.lekero)
        self.assertEqual(keres, 1)
        self.assertEqual(len(self.hivas) - n0, 1)

    def test_egybetus_token_kiszurve(self):
        adat = [{'parent_lexicon': 'BDB Dictionary', 'headword': 'x', 'strong_numbers': ['7843'],
                 'content': {'senses': [{'definition': 'Aramaic שחת , ܫܚܛ (assim. of ܬ ) mutilate'}]}}]
        sorok = B.feldolgoz('H7843', adat, '2026-11-08')
        self.assertEqual([s[3] for s in sorok], ['ܫܚܛ'])           # az egybetus "ܬ" nem rokon szoalak

    def test_kontextus_max_120(self):
        jel, keres, sorok = B.fut(['H7843'], self.ki, self.lekero)
        for s in sorok:
            self.assertLessEqual(len(s[4]), 120)
            self.assertIn('scope=', s[5])
            self.assertIn('forras=', s[5])
            self.assertIn('ts=', s[5])


@unittest.skipUnless(all(os.path.exists(os.path.join(KONK, n)) for n in (
    'Targum_PD.tsv', 'Vulgata_Clementina.tsv', 'SBLGNT_apparatus.tsv', 'TAGNT_valtozatok.tsv', 'BDB_rokon_irasok.tsv')),
    'a visszhang-tablak nincsenek a repoban')
class Tablak(unittest.TestCase):
    IGEHELY = re.compile(r'^[1-5]?[^\W\d_]+ [0-9]+:[0-9]+$')

    def sorok(self, nev):
        fej, sorok = olvas(nev)
        return fej, sorok

    def test_readme_tetelszam_egyezik(self):
        t = KAPU.visszhang_tetelszamok(szoveg_fajl(os.path.join(KONK, 'VISSZHANG_README.md')))
        for n, nev in (('Targum_PD', 'Targum_PD.tsv'), ('Vulgata_Clementina', 'Vulgata_Clementina.tsv'),
                       ('SBLGNT_apparatus', 'SBLGNT_apparatus.tsv'), ('TAGNT_valtozatok', 'TAGNT_valtozatok.tsv')):
            self.assertEqual(t[n][1], len(self.sorok(nev)[1]), n)

    def test_igehely_es_oszlopok(self):
        for nev in ('Targum_PD.tsv', 'Vulgata_Clementina.tsv', 'SBLGNT_apparatus.tsv', 'TAGNT_valtozatok.tsv'):
            fej, sorok = self.sorok(nev)
            self.assertIn('igehely', fej)
            self.assertIn('forras_kulcs', fej)
            self.assertNotIn('', fej)
            for d in sorok:
                self.assertRegex(d['igehely'], self.IGEHELY, '%s: %r' % (nev, d['igehely']))
                self.assertIn(d['forras_kulcs'], ('igen', 'nem'))

    def test_targum_csak_pd_es_ket_targum(self):
        fej, sorok = self.sorok('Targum_PD.tsv')
        self.assertEqual({d['targum'] for d in sorok}, {'Onkelos', 'Jonatan'})
        self.assertEqual(len({d['forras_mu'] for d in sorok}), 26)
        szoveg = szoveg_fajl(os.path.join(KONK, 'Targum_PD.tsv'))
        self.assertIn('license=Public Domain', szoveg)
        self.assertTrue(all(d['szoveg'] for d in sorok))
        kulcs = [d['igehely'] + '|' + d['targum'] for d in sorok]
        self.assertEqual(len(kulcs), len(set(kulcs)))              # nincs ketszer ugyanaz a vers

    def test_vulgata_nincs_labjegyzet(self):
        fej, sorok = self.sorok('Vulgata_Clementina.tsv')
        for d in sorok:
            self.assertNotIn(chr(92), d['szoveg'])                 # nincs USFM-jeloles / labjegyzet
            self.assertTrue(d['szoveg'])
        self.assertEqual(len({d['forras_vers'].split()[0] for d in sorok}), 66)
        k = [d['igehely'] for d in sorok]
        self.assertEqual(len(k), len(set(k)))

    def test_sblgnt_csak_apparatus(self):
        fej, sorok = self.sorok('SBLGNT_apparatus.tsv')
        self.assertEqual(fej, ['igehely', 'forras_vers', 'sorszam', 'forras_kulcs', 'jegyzet'])
        self.assertTrue(all(d['jegyzet'] for d in sorok))
        self.assertTrue(any('WH' in d['jegyzet'] for d in sorok))
        self.assertEqual(len({d['forras_vers'].rsplit(' ', 1)[0] for d in sorok}), 27)

    def test_tagnt_pontos_utotag(self):
        # a fejezet.vers alaku utotag (Byz«x14.24) is levagodik a nevbol: a kiadas nem hianyzik, hanem mozgatott
        import re as _re
        fej, sorok = self.sorok('TAGNT_valtozatok.tsv')
        n = 0
        for d in sorok:
            for e in d['kiadasok'].split('+'):
                m = _re.match(r'^(.*?)((?:[»«]\d+(?:\.\d+)?)+)$', e)
                if not m:
                    continue
                n += 1
                self.assertNotIn(m.group(1), d['hianyzik_ebbol'].split(), d['igehely'])
                self.assertIn(e, d['mozgatas'].split(), d['igehely'])
        self.assertGreaterEqual(n, 53)
        r = [d for d in sorok if '«14.24' in d['kiadasok']]
        self.assertEqual(len(r), 20)
        self.assertTrue(all(d['hianyzik_ebbol'] == 'SBL' and d['mozgatas'] == 'Byz«14.24' for d in r))

    def test_tagnt_nincs_thgnt_szoveg(self):
        fej, sorok = self.sorok('TAGNT_valtozatok.tsv')
        self.assertNotIn('Spelling variants', ' '.join(fej))
        self.assertNotIn('meaning_variants', fej)
        self.assertIn('jelentesvaltozat', fej)
        # a csak-Tyn szo gorog mezoje ures (a szoveg THGNT-eredetu lenne)
        tyn = [d for d in sorok if set(d['kiadasok'].split('+')) <= {'Tyn'}]
        self.assertTrue(tyn)
        self.assertTrue(all(d['gorog'] == '' for d in tyn))
        for d in sorok:
            self.assertTrue(d['kiadasok'])
            self.assertIn(d['szamozas'], ('nrsv', 'kjv', 'egyeb', 'na'))
            self.assertRegex(d['szo_sorszam'], r'^#[0-9]+$')
        # a teljes halmaz + NKO sor nincs a kimenetben
        teljes = 'NA28+NA27+Tyn+SBL+WH+Treg+TR+Byz'
        self.assertFalse([d for d in sorok if d['kiadasok'] == teljes and d['tipus'] == 'NKO'])

    def test_bdb_rokon_hamart(self):
        fej, sorok = olvas('BDB_rokon_irasok.tsv')
        self.assertEqual(fej, ['strong', 'sefaria_ref', 'nyelv', 'szoalak', 'kontextus', 'proveniencia'])
        szoveg = szoveg_fajl(os.path.join(KONK, 'BDB_rokon_irasok.tsv'))
        lek = {s.split(' | ')[0][len('# lekérdezve: '):] for s in szoveg.split('\n') if s.startswith('# lekérdezve: ')}
        for st in ('H0779', 'H0127', 'H6093', 'H2403', 'H2555', 'H7843', 'H6975', 'H1863'):
            self.assertIn(st, lek)
        h7843 = {d['nyelv'] for d in sorok if d['strong'] == 'H7843'}
        self.assertEqual(h7843, {'arab', 'etióp', 'szír'})                  # elvart: a H7843-ra mindharom megvan
        for st in ('H2555', 'H6093', 'H6975'):                              # elvart: nincs rokon szo
            self.assertFalse([d for d in sorok if d['strong'] == st], st)
        for d in sorok:
            self.assertLessEqual(len(d['kontextus']), 120)
            self.assertIn(d['nyelv'], ('arab', 'etióp', 'szír'))
            self.assertEqual({B.irasa(c) for c in d['szoalak'] if B.irasa(c)}, {d['nyelv']})


class Szamozas(unittest.TestCase):
    """F239 U4b: a görög/latin igehely Károli-kulcsra vezetése (kozos.lxx_zsoltar, kozos.vulgata_karoli) a TVTMS-alapú
    térképpel összevetve; a Chain Lineage zsoltárhelyei (tanu_kinyer) és a Vulgata Jób 38–41 (megfelelo_kinyer)."""

    @classmethod
    def setUpClass(cls):
        cls.terkep = olvas('LXX_versificacios_terkep.tsv')[1]

    def _sima_parok(self, oszlop):
        for d in self.terkep:
            h = re.match(r'^Psa\.(\d+):(\d+)$', d['Heber_vers'])
            g = re.match(r'^Psa\.(\d+):(\d+)$', d[oszlop])
            if h and g:
                yield (g.group(1), g.group(2)), (int(h.group(1)), int(h.group(2)))

    def test_gorog_zsoltar_a_terkep_szerint(self):
        parok = list(self._sima_parok('Gorog_LXX_vers'))
        self.assertGreater(len(parok), 2000)
        for (f, v), heb in parok:
            self.assertEqual(KZ.lxx_zsoltar(f, v), heb, (f, v))

    def test_latin_zsoltar_a_terkep_szerint(self):
        parok = list(self._sima_parok('Latin_vers'))
        self.assertGreater(len(parok), 2000)
        for (f, v), heb in parok:
            self.assertEqual(KZ.vulgata_karoli('Zsolt', f, v), ('Zsolt',) + heb, (f, v))

    def test_vulgata_jób_és_zsoltár_a_károli_kulcson(self):
        import megfelelo_kinyer as MK
        szov = {r['igehely']: r['szoveg'] for r in olvas('Vulgata_Clementina.tsv')[1]}
        ki = MK.vulgata_karoli_kulcson(szov)
        karoli = {r['Igehely'] for r in olvas('Karoli_1908.tsv')[1]}
        for f in (38, 39, 40, 41):   # a Jób 38–41 minden Károli-verse pontosan egy Vulgata-verset kap
            elotag = 'Jób %d:' % f
            self.assertEqual({k for k in ki if k.startswith(elotag)}, {k for k in karoli if k.startswith(elotag)})
        self.assertIn('Leviathan', ki['Jób 41:1'])            # korábban a Vulgata 41:1 („Non quasi crudelis”) állt itt
        self.assertTrue(ki['Jób 39:34'].startswith('Et adjecit Dominus'))
        self.assertTrue(ki['Zsolt 147:12'].startswith('Alleluja. [Lauda, Jerusalem'))   # korábban a Zsolt 147:1-en
        self.assertTrue(ki['Zsolt 10:1'].startswith('Ut quid, Domine'))              # a Vulgata 9:22
        self.assertTrue(ki['Zsolt 115:1'].startswith('Non nobis, Domine'))           # a Vulgata 113:9
        self.assertIn('In Domino confido', ki['Zsolt 11:1'])                         # a Vulgata 10:1–2 együtt

    def test_chain_lineage_zsoltar(self):
        import tanu_kinyer as TK
        self.assertTrue(TK.cl_gorog_zsoltar('[BiblIndex] Capita contra Gaium (Apologia)*'))
        self.assertTrue(TK.cl_gorog_zsoltar('Commentarius in Apocalypsin'))
        self.assertFalse(TK.cl_gorog_zsoltar('[Sefaria] Mekhilta DeRabbi Yishmael'))
        self.assertEqual(TK.karoli_alak('ps 117.24', True), 'Zsolt 118:24')   # a héber 117. zsoltár kétverses
        self.assertEqual(TK.karoli_alak('ps 28.7', True), 'Zsolt 29:7')
        self.assertEqual(TK.karoli_alak('ps 77.17', False), 'Zsolt 77:17')
        self.assertEqual(TK.karoli_alak('ps 148.7', True), 'Zsolt 148:7')
        self.assertEqual(TK.karoli_alak('rev 20.3', True), 'Jel 20:3')

    def test_chain_lineage_kor_felulirasa(self):
        """F239 U6 (D25): a SPEC `kor` oszlopa felülírja a CL `century` értékét (a születési századot); üresen a CL-é."""
        import types
        import tanu_kinyer as TK
        import chain_lineage as CL
        valasz = [(1, 'gen 1.2 ; rom 10.7', 'Eusebius of Caesarea', 'De ecclesiastica theologia', '3', 'grc', 0)]
        with tempfile.TemporaryDirectory() as d:
            spec = os.path.join(d, 'spec.tsv')
            with open(spec, 'w', encoding='utf-8', newline='\n') as f:
                f.write('motivum\tigehely\thagyomany\tq\tszerzo\tmu\ttanu_nev\tkor\n')
                f.write('X-001\tRóm 10:7\tgorog\tgen 1.2 + rom 10.7\tEusebius of Caesarea\tDe ecclesiastica theologia'
                        '\tEuszébiosz\t4. sz. (HCF: 339)\n')
                f.write('X-001\tJób 38:16\tgorog\tgen 1.2 + job 38.16\tEusebius of Caesarea\tDe ecclesiastica theologia'
                        '\tEuszébiosz\t\n')
            regi_tabla, regi_lek = TK.TABLA, CL.lekerdez
            TK.TABLA, CL.lekerdez = os.path.join(d, 't.tsv'), (lambda q, n=None: valasz)
            try:
                TK.cl(types.SimpleNamespace(spec=spec))
                kor = {r['igehely']: r['kor'] for r in TK.tsv_olvas(TK.TABLA)}
            finally:
                TK.TABLA, CL.lekerdez = regi_tabla, regi_lek
        self.assertEqual(kor, {'Róm 10:7': '4. sz. (HCF: 339)', 'Jób 38:16': '3. sz.'})


class MegfeleloKinyero(unittest.TestCase):
    """N183: a `megfelelo_kinyer.py lxx` a második kézzel ellenőrzött LXX-sorokat (kezi, modell) meghagyja.
    N181: a Targum versszövege (Onkelos és Jonatan) a Károli-kulcson áll, ezért a tábla minden alakos Targum-sora
    gépileg egyezik. A kinyerő a valódi táblát csak olvassa: a `tabla_ir` elfogóra cserélve."""

    MOTIVUMOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001')
    # Károli-vers -> a Targum_PD.tsv (forrás-, azaz MT-számozású) kulcsa
    KULCSPAROK = {'Jóel 2:32': 'Jóel 3:5', 'Jóel 3:5': 'Jóel 4:5', '1Móz 31:55': '1Móz 32:1', 'Mal 4:1': 'Mal 3:19',
                  '2Móz 20:17': '2Móz 20:14', '2Móz 20:26': '2Móz 20:23', '5Móz 5:33': '5Móz 5:30'}
    # a térkép ezeknél több MT-verset ad, de a Károli-vers csak az elsőnek felel meg
    EGY_VERSUEK = {'1Móz 5:31': '1Móz 5:31', '1Móz 50:22': '1Móz 50:22', '2Móz 35:15': '2Móz 35:15',
                   '2Móz 37:13': '2Móz 37:13', '5Móz 23:24': '5Móz 23:25', '5Móz 23:25': '5Móz 23:26'}
    # a Károli-vers két MT-verset von össze (f22/versosszevonas.tsv), ill. a térkép nem ad párt (Zak 3:2)
    POTOLTAK = {'4Móz 29:39': ('4Móz 29:39', '4Móz 30:1'), 'Hós 1:11': ('Hós 2:2', 'Hós 2:3'),
                'Hós 11:11': ('Hós 11:11', 'Hós 12:1'), 'Zak 3:2': ('Zak 3:2',)}

    @classmethod
    def setUpClass(cls):
        import megfelelo_kinyer as MK
        cls.MK = MK
        cls.tabla = MK.tsv_olvas(MK.TABLA)
        cls.targum = MK.versszoveg('targum')
        cls.nyers = {r['igehely']: r['szoveg'] for r in MK.tsv_olvas(os.path.join(KONK, 'Targum_PD.tsv'))}

    def _lxx_kimenet(self, motivum):
        import types
        elfogott, regi = [], self.MK.tabla_ir
        self.MK.tabla_ir = elfogott.append
        try:
            self.MK.lxx(types.SimpleNamespace(motivum=motivum))
        finally:
            self.MK.tabla_ir = regi
        self.assertEqual(len(elfogott), 1)
        return elfogott[0]

    def _nem_egyezo(self, sorok, szov):
        return ['%s %s: %s' % (r['motivum'], r['igehely'], r['alak']) for r in sorok
                if not self.MK.gepi_egyezik(r['alak'], self.MK.kanon(szov.get(r['igehely'], '')), self.MK.kanon)]

    def test_lxx_az_orzott_sort_meghagyja(self):
        for motivum in self.MOTIVUMOK:
            with self.subTest(motivum=motivum):
                orzott = [r for r in self.tabla if r['motivum'] == motivum and r['forras'] == 'lxx'
                          and r['kinyeres'] in ('modell', 'kezi')]
                self.assertTrue(orzott)
                ki = self._lxx_kimenet(motivum)
                kulcsok = [self.MK.kulcs(r) for r in ki]
                kettos = sorted({k for k in kulcsok if kulcsok.count(k) > 1})
                valtozott = [r['strong'] + ' ' + r['igehely'] for r in orzott if r not in ki]
                self.assertEqual((valtozott, kettos), ([], []))

    def test_targum_minden_alakos_sora_egyezik(self):
        sorok = [r for r in self.tabla if r['forras'] == 'targum' and r['alak'].strip()]
        self.assertTrue(sorok)
        self.assertEqual(self._nem_egyezo(sorok, self.targum), [])

    def test_targum_karoli_kulcsparok(self):
        for karoli, forras in self.KULCSPAROK.items():
            with self.subTest(karoli=karoli):
                self.assertTrue(self.nyers[forras])
                self.assertEqual(self.targum.get(karoli), self.nyers[forras])

    def test_targum_csak_a_sajat_verse(self):
        for karoli, forras in self.EGY_VERSUEK.items():
            with self.subTest(karoli=karoli):
                self.assertTrue(self.nyers[forras])
                self.assertEqual(self.targum.get(karoli), self.nyers[forras])

    def test_targum_potolt_versek(self):
        for karoli, forrasok in self.POTOLTAK.items():
            with self.subTest(karoli=karoli):
                self.assertEqual(self.targum.get(karoli), ' '.join(self.nyers[k] for k in forrasok))

    def test_targum_minden_verse_kulcsra_kerul(self):
        """Az Ézs 9 kihagyott szakaszán (MT 8:23–9:20) kívül nincs Targum-vers, amely egyetlen Károli-kulcson sem áll."""
        ossz = '\n'.join(self.targum.values())
        sehol = {k for k, v in self.nyers.items() if v not in ossz}
        self.assertTrue(sehol)
        self.assertEqual({k for k in sehol if k != 'Ézs 8:23' and not k.startswith('Ézs 9:')}, set())

    def test_targum_hianyzo_versek(self):
        """Szöveg nélkül csak az Ézs 9 marad (a versmegfeleltetés ott eltolt, N-F146a)."""
        konyvek = {k.rpartition(' ')[0] for k in self.nyers}
        karoli = {r['Igehely'] for r in olvas('Karoli_1908.tsv')[1] if r['Igehely'].rpartition(' ')[0] in konyvek}
        ezs9 = {k for k in karoli if k.startswith('Ézs 9:')}
        self.assertTrue(ezs9)
        self.assertEqual({k for k in self.targum if k.startswith('Ézs 9:')}, set())
        elter = (karoli - set(self.targum)) ^ ezs9
        self.assertEqual((len(elter), sorted(elter)[:10]), (0, []))
        self.assertEqual(sorted(set(self.targum) - karoli)[:10], [])

    def test_vulgata_zsolt_116_egyezik(self):
        helyek = {'Zsolt 116:4', 'Zsolt 116:13', 'Zsolt 116:17'}
        sorok = [r for r in self.tabla if r['forras'] == 'vulgata' and r['igehely'] in helyek]
        self.assertEqual({r['igehely'] for r in sorok}, helyek)
        self.assertEqual(self._nem_egyezo(sorok, self.MK.versszoveg('vulgata')), [])


if __name__ == '__main__':
    with IH.teszt_hely():
        unittest.main(verbosity=2)
