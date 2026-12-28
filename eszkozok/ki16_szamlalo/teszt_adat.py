#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_adat.py -- a KI16.2 `adat.py` tesztje (python eszkozok/ki16_szamlalo/teszt_adat.py).

(a) pozitiv: az ok minden vizsgalista-idezete egy rovid szintetikus lapszovegben talalat;
(b) negativ: okonkent legalabb egy jo (nem hibas) mondat NEM talalat;
(c) a valodi KI14-lapon a vizsgalista minden sora MEGTALALT (a lap hianyaban: skip).
"""
import builtins
import contextlib
import io
import os
import sys
import tempfile
import unicodedata
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import adat  # noqa: E402

VIZSGALISTA = os.path.join(adat.REPO, 'naplok', 'KI16_meres', 'ki15_leletek.tsv')
ELONEZET = os.environ.get('KI16_ELONEZET', 'D:/Claude/scratch-ki14/lap')
ELES_LISTA = adat.L11_LISTA

# KI22.8: a számláló-tesztek nem az éles L11-listát olvassák, hanem ezt a rögzített kivonatot (kulcs, strong, sorszam, oszt,
# kivetel_vers): így a lista újraépítése (KI26.3) vagy egy adatjavítás nem buktatja őket. Az illesztés szabályát nézik,
# nem a lista tartalmát.
ROGZITETT_SOROK = (
    'אומר לשמך\tH8034\t9\tegyik_alak_sem\t',
    'אחר שם\tH7121\t32\tmindket_alak\t',
    'ארותיה וארותי,\tH0779\t3\tirasjel\t',
    'הא ׳רמס\tH0127\t6\tegyik_alak_sem\t',
    'המלך ׃חי ארני חי\tH2416\t4\tegyik_alak_sem\t',
    'הרע הלב\tH7451\t15\tegyik_alak_sem\t',
    'ח בער ׳כפר\tH2403\t8\tegyik_alak_sem\t',
    'ימאסו מים כמו\tH3988\t10\tegyik_alak_sem\t',
    'ימי הפורים\tH2143\t8\tvalodi_sorrend\tEszt 9:28',
    'כל תחת השמים\tH8478\t10\tegyik_alak_sem\t',
    'לעלם שמי וה\tH8034\t9\tegyik_alak_sem\t',
    'מ רעה ׳בער\tH7451\t26\tegyik_alak_sem\t',
    'מןהא ׳עפר\tH0127\t5\tegyik_alak_sem\t',
    'על העביר\tH8593\t3\tegyik_alak_sem\t',
    'פלשתים סרני בעיני רע עשח\tH7451\t5\tegyik_alak_sem\t',
    'צר לא\tH6862\t3\tmindket_alak\t',
    'ראש פתנים\tH6620\t2\tvalodi_sorrend\t5Móz 32:33',
    'רע אוש\tH7451\t14\tegyik_alak_sem\t',
    'רעה ממני\tH7451\t26\tegyik_alak_sem\t',
    'רעה מעשה\tH7451\t26\tvalodi_sorrend\t1Móz 40:17',
    'רעה מפני\tH7451\t26\tegyik_alak_sem\t',
    'רעתרעתכם מפגי\tH7451\t26\tegyik_alak_sem\t',
    'שם מאתשמי אוכיר אשר בכלהמקום\tH8034\t8\tegyik_alak_sem\t',
    'שמח לב\tH6094\t2\tmindket_alak\t',
)
_ELES = {}
_TMP = None


def setUpModule():
    global _TMP
    _TMP = tempfile.TemporaryDirectory()
    ut = os.path.join(_TMP.name, 'l11.tsv')
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# rögzített tesztkivonat\nkulcs\tstrong\tsorszam\toszt\tkivetel_vers\n')
        f.write(''.join(x + '\n' for x in ROGZITETT_SOROK))
    _ELES.update(lista=adat.L11_LISTA, idx=adat._L11_IDX)
    adat.L11_LISTA = ut
    adat._L11_IDX = adat._l11_betolt()


def tearDownModule():
    adat.L11_LISTA, adat._L11_IDX = _ELES['lista'], _ELES['idx']
    _TMP.cleanup()


def nfc(s):
    return unicodedata.normalize('NFC', s)


def okok(szoveg, ok=None, lap='X-001'):
    if ok == 'USZ-ONOMA' and lap == 'X-001':      # az USZ-ONOMA a formula-hiányos motívum lapján szól (adatból)
        lap = 'ISTENTISZT-001'
    return [t for t in adat.talalatok(lap, nfc(szoveg)) if ok is None or t[0] == ok]


# a vizsgalista azon L12 sorai, amelyeket a szamlalo a hivatkozott TAHOT-versen ellenoriz (a lapbol vett kivonat)
VERSSZINTU_SOR = {
    'H22': '  > רע אושׁ\u200e 1Sám 30:22',
    'I18': '  > ezért az istentisztelet helyéről שָׁם מאת־שְׁמִי אַוְּכִּיר אֲשֶׁר בְּכָל־הַמָּקוֺם\u200e 2Móz 20:24 (Gi 20:21)',
}


def sorok(ok):
    return [x for x in adat.vizsgalista(VIZSGALISTA) if x[0] == ok]


# a vizsgalista idezetebol a szintetikus lapsor (a K-INDOK es a USZ-ONOMA sora a mondat kornyezetet is kivanja)
def szintetikus(ok, lelet, idezet):
    if ok == 'K-INDOK':
        ref = {'H5': '1Kir 14:15-16', 'I6': '1Móz 41:52'}[lelet]
        return '| %s | (r) | A föld elvesztése: Izrael kigyomlálása: %s: egy királyi ház. (s) (b) |' % (ref, idezet)
    if ok == 'USZ-ONOMA' and lelet == 'I20':
        return 'A שֵׁם (sém) a motívum 16 ószövetségi versében áll; %s. A görög fordításban 16 vers.' % idezet
    if ok == 'USZ-ONOMA' and lelet == 'I21':
        return ('- **hív** (18) — hívni: 1Móz 4:26, ApCsel 2:21, Róm 10:13\n'
                '- %s — nevét, nevén: 1Móz 4:26, Sof 3:9\n' % idezet)
    if ok == 'USZ-ONOMA':
        return '| ἐπικαλέω | x · 4/4 | %s | 1Móz 4:26 |' % idezet
    if ok == 'L12-BETUCSERE' and lelet in VERSSZINTU_SOR:      # versszintu ok: a valodi futam + hivatkozas kell
        return VERSSZINTU_SOR[lelet]
    return '  > föld mint anyag %s 1Móz 2:7; így az állatok' % idezet


class PozitivTeszt(unittest.TestCase):
    def test_vizsgalista_idezetek(self):
        for ok in adat.OK_IDK:
            sz = sorok(ok)
            self.assertTrue(sz, 'a vizsgalistan nincs %s sor' % ok)
            for _, lap, lelet, _sorok, idezet in sz:
                with self.subTest(ok=ok, lelet=lelet):
                    sor = szintetikus(ok, lelet, idezet)
                    tal = okok(sor, ok)
                    self.assertTrue(tal, '%s %s: nem talalat: %s' % (ok, lelet, sor))

    def test_usz_ures_valtozat(self):
        # s4.p6.szo.nincs_par.ures: ugyanaz a hamis allitas, a ", ezert egyezes nem varhato" nelkul
        self.assertTrue(okok('A שֵׁם (sém) a motívum 16 ószövetségi versében áll; a szónak a motívumban nincs újszövetségi '
                             'párja. Ezek görög fordítását ez a szócikk nem ismerteti.', 'USZ-ONOMA'))
        self.assertTrue(okok('A שֵׁם (sém) a motívum 15 helyén, 16 ószövetségi versében áll; a szónak a motívumban nincs '
                             'újszövetségi párja. Ezek görög fordítását ez a szócikk nem ismerteti.', 'USZ-ONOMA'))

    def test_kindok_h6(self):
        sor = ('| Jóel 1:10 | A motívum szavainak teljes bibliai keresése | A föld gyásza vagy pusztulása megnevezett bűn és a '
               'lánc szava nélkül: Határeset: a föld (adámá) gyászol. |')
        self.assertEqual([t[1] for t in okok(sor, 'K-INDOK')], [1])

    def test_l12_mpgi(self):
        self.assertTrue(okok('  > רָעַתרעתכם מפגי Hós 10:15', 'L12-BETUCSERE'))


class NegativTeszt(unittest.TestCase):
    def test_kindok_jo_sor(self):
        # az 1Kir 13:34 sorban ugyanez a mondat IGAZ; a 41:52-tol kulonbozo csoporttag sora sem hiba
        self.assertFalse(okok('| 1Kir 13:34 | (r) | Jeroboám háza: a „föld színéről” fordulat itt a szövetségi rendben áll: x. (s) (b) |',
                              'K-INDOK'))
        self.assertFalse(okok('| 2Móz 31:2 | (b) | x: a קָרָא (kárá) és a שֵׁם (sém) egy versben áll, de nem egy szerkezetben: y |',
                              'K-INDOK'))
        self.assertFalse(okok('| 1Kir 14:15-16 | (r) | Izrael kigyomlálása a jó földről: a vers a szövetségi átokról szól. |',
                              'K-INDOK'))

    def test_thayer_jo(self):
        self.assertFalse(okok('κατάρας, ἡ; szemben εὐλογία szóval; γῆ κατάρας ἐγγύς, az átokhoz közel, Zsid 6:8.', 'THAYER-OCR'))

    def test_l11_jo(self):
        # helyes sorrend; a kulcs reszekent szereplo hosszabb szo; egy szavas rovidites
        self.assertFalse(okok('  > 1Móz 2:7 (עָפָר מִן־הָא׳); רֶמֶס הָא׳ 1Móz 1:25', 'L11-SORREND'))
        self.assertFalse(okok('  > szavakról, ישמח לב ומתק רעהו Péld 27:9; ׳א', 'L11-SORREND'))
        self.assertFalse(okok('  > a vers: שמן וקטרת ישמח לב Péld 27:9', 'L11-SORREND'))

    def test_l12_jo(self):
        self.assertFalse(okok('  > — személyekről, רע אִישׁ‎ 1Sám 30:22; וְקָרָאת; אַזְכִּיר; בְּאָזְנֵי; זֶה שְׁמִי; מִפְּנֵי רָעַת',
                              'L12-BETUCSERE'))
        self.assertFalse(okok('  > הִזְכִּיר; צְבָאוֺת; עָשָׂה; אֲזַמֵּר; בֵּרַח', 'L12-BETUCSERE'))

    def test_kindok_h6_jo(self):
        # a masik negy, azonos cimkejű vers igaz: a minta a Jóel 1:10 cellahoz kotott
        self.assertFalse(okok('| Jer 14:2 | x | A föld gyásza vagy pusztulása megnevezett bűn és a lánc szava nélkül: Aszály. |',
                              'K-INDOK'))
        self.assertFalse(okok('| Jóel 1:10 | x | Egy másik indok, amely a földről szól. |', 'K-INDOK'))

    def test_l11_elore_kizart(self):
        # a rovidites-jel elcsuszott, de a sorrend a hivatkozott TAHOT-versben ugyanez (2Kir 3:3, 1Moz 38:9): nem L11
        self.assertFalse(okok('  > בח ׳דבק 2Kir 3:3; ׳וְשׁ אַרְצָה 1Móz 38:9', 'L11-SORREND'))

    def test_usz_labjegyzet_nem_talalat(self):
        # az 1444. sor allando modszertani labjegyzet (lapgen_sablonok.tsv:887): nem a D53 harom mondata
        self.assertFalse(okok('A táblázat lábjegyzete: csak a fordulat szavait érintő eltérések szerepelnek.', 'USZ-ONOMA'))

    def test_vershiv_jo(self):
        self.assertFalse(okok('<li>5Móz 4:28: <em>És szolgáltok ott emberi kéz által csinált isteneknek</em></li>', 'BDB-VERSHIV'))
        self.assertFalse(okok('declar. = romlottan cselekedni, Ézs 1:4; 5Móz 4:25 (+ a cselekedet igéje), 2Krón 27:2', 'BDB-VERSHIV'))
        self.assertFalse(okok('Jákob imája: 1Móz 32:8 és 1Móz 32:9 (héber számozás: 32:10)', 'BDB-VERSHIV'))

    def test_usz_jo(self):
        # a HAMART-lap mondata egy MASIK szora igaz; a szukitett sablon; UJSZ-i igehellyel ellatott `név` sor
        self.assertFalse(okok('A חַטָּאת (chattát) a motívum 2 ószövetségi versében áll; a szónak a motívumban nincs '
                              'újszövetségi párja, ezért egyezés nem várható.', 'USZ-ONOMA'))
        self.assertFalse(okok('| ἐπικαλέω | x | nincs az itt vizsgált szót érintő változat | 1Móz 4:26 |', 'USZ-ONOMA'))
        self.assertFalse(okok('- **hív** (18) — hívni: 1Móz 4:26, ApCsel 2:21\n- **név** (20) — nevét: 1Móz 4:26, Róm 10:13\n',
                              'USZ-ONOMA'))
        self.assertFalse(okok('- **hív** (2) — hívni: 1Móz 4:26, Sof 3:9\n- **név** (2) — nevét: 1Móz 4:26, Sof 3:9\n',
                              'USZ-ONOMA'))


class FeltetelesMentesseg(unittest.TestCase):
    """DT-F241dmm 5–6., DT-F241dmq B: két hely csak addig nem találat, amíg a lapon a feltétele áll."""
    SIMKA = 'suffixummal שִׁמְךָ\u200e 1Móz 32:8 (héber számozás: 32:9)%s és máshol'

    def test_helyesbitett_igehely_nem_talalat(self):
        self.assertEqual(okok(self.SIMKA % ' [helyesen 32:28; a héber számozásban 32:29]', 'BDB-VERSHIV'), [])

    def test_helyesbites_nelkul_vagy_rossz_helyesbitessel_talalat(self):
        for megj in ('', ' [helyesen 32:28; a héber számozásban 32:29', ' [32:28]', ' (helyesen 32:28)',
                     ' [helyesen 32:20; a héber számozásban 32:21]',      # a megadott versben a szó nem áll
                     '; máshol [helyesen 32:28; a héber számozásban 32:29]'):       # nem ehhez a hivatkozáshoz tartozik
            self.assertEqual(len(okok(self.SIMKA % megj, 'BDB-VERSHIV')), 1, megj)

    def test_hamis_szamu_helyesbites_talalat(self):
        """DT-F241dmy 4.: a kiírt magyar és héber szám is egyezzen a versmegfeleltetővel."""
        for megj in (' [helyesen 32:28; a héber számozásban 32:99]', ' [helyesen 32:28; a héber számozásban 32:28]',
                     ' [helyesen 32:27; a héber számozásban 32:28]', ' [helyesen 32:29; a héber számozásban 32:30]',
                     ' [helyesen 32:30; a héber számozásban 32:31]', ' [helyesen 32:27]', ' [helyesen 32:29]',
                     ' [helyesen 32:30]', ' [helyesen 32:99]'):
            self.assertEqual(len(okok(self.SIMKA % megj, 'BDB-VERSHIV')), 1, megj)
        self.assertEqual(okok(self.SIMKA % ' [helyesen 32:28]', 'BDB-VERSHIV'), [])

    NEV = ('### Áttekintés: a motívum szavai\n\n| Szó (kiejtés) | Alapjelentés | Görög szó | Helyek |\n|---|---|---|---|\n'
           '| שֵׁם (sém) | név | ὄνομα (onoma) · 721 vers | 16 |\n%s\n### Görög szó\n\n| ὄνομα | onoma | név |\n\n'
           '- **hív** (18) — hívni: 1Móz 4:26, ApCsel 2:21\n- **%s** (16) — 1Móz 4:26, Sof 3:9\n')
    EPI = '| ἐπικαλέω (epikaleó) | hívni | héber megfelelője: קָרָא (kárá) | 4 |\n'

    def test_nev_sora_nem_talalat_amig_az_onoma_nem_vizsgalt_szo(self):
        self.assertEqual(okok(self.NEV % (self.EPI, 'név'), 'USZ-ONOMA'), [])

    def test_nev_sora_talalat_ha_az_onoma_vizsgalt_szo(self):
        self.assertEqual(len(okok(self.NEV % (self.EPI + '| ὄνομα (onoma) | név | x | 4 |\n', 'név'), 'USZ-ONOMA')), 1)

    def test_nev_sora_talalat_ha_a_vizsgalt_szavak_nem_olvashatok(self):
        for lap in (self.NEV % ('', 'név'),                                            # görög szó nincs a táblában
                    (self.NEV % (self.EPI, 'név')).replace('Áttekintés: a motívum szavai', 'Más cím')):
            self.assertEqual(len(okok(lap, 'USZ-ONOMA')), 1, lap)

    def test_mas_szo_sora_es_a_tobbi_mondat_tovabbra_talalat(self):
        self.assertEqual(len(okok(self.NEV % (self.EPI, 'szó'), 'USZ-ONOMA')), 1)
        self.assertEqual(len(okok(self.NEV % (self.EPI, 'név') + 'x nincs a fordulat szavát érintő változat y', 'USZ-ONOMA')), 1)


MOTIVUMOK_PROBA = 'id\tazonossag_tipusa\nA-1\tformulaikus\nB-1\tlexikai\nC-1\tformulaikus\nD-1\tformulaikus\n'
ELOF_PROBA = ('id\tigehely\tstrong\n' + ''.join('%s\t1Móz %d:1\tH1+H2\n' % (m, i) for m in ('A-1', 'B-1', 'C-1') for i in (1, 2, 3, 4))
              + ''.join('D-1\t1Móz %d:1\tH1+H2\n' % i for i in (1, 2, 3, 4))
              + 'A-1\t1Móz 9:1\tH1\nA-1\tRóm 10:13\tG1\nB-1\tRóm 10:13\tG1\nC-1\tRóm 10:13\tG1+G2\n')


class UszSzabalyTeszt(unittest.TestCase):
    """KI22.17: a formula-motívum az adatból; bármely formulatag szavára, nem csak a שֵׁם-re."""

    def setUp(self):
        self.addCleanup(setattr, adat, '_FORMULA', adat._FORMULA)
        adat._FORMULA = adat.formula_motivumok_szamol(MOTIVUMOK_PROBA, ELOF_PROBA)

    def mondat(self, n, helyek=''):
        return ('A קָרָא (kárá) a motívum %s%s ószövetségi versében áll; a szónak a motívumban nincs újszövetségi párja, '
                'ezért egyezés nem várható.' % (helyek, n))

    def test_levezetes(self):
        # A-1, C-1: formulaikus, van ÚSZ-sora (a strong-számoktól függetlenül); B-1 nem formulaikus; D-1-nek nincs ÚSZ-sora
        self.assertEqual(adat._FORMULA, {'A-1': 4, 'C-1': 4})

    def test_pozitiv(self):
        for sz in (self.mondat(3), self.mondat(4, '4 helyén, '), 'x nincs a fordulat szavát érintő változat y',
                   '- **hív** (4) — hívni: 1Móz 1:1, Róm 10:13\n- **szó** (3) — 1Móz 1:1\n'):
            for lap in ('A-1', 'C-1'):
                self.assertEqual(len(okok(sz, 'USZ-ONOMA', lap)), 1, sz)

    def test_negativ(self):
        # küszöb: N*2 > 4, a 2 még nem
        blokk = '- **hív** (4) — hívni: 1Móz 1:1, Róm 10:13\n- **kiált** (2) — 1Móz 1:1\n'
        for sz in (self.mondat(2), self.mondat(2, '2 helyén, '), blokk):
            self.assertEqual(okok(sz, 'USZ-ONOMA', 'A-1'), [], sz)
        for lap in ('B-1', 'D-1', 'NINCS-001'):
            self.assertEqual(okok(self.mondat(30) + '\nnincs a fordulat szavát érintő változat', 'USZ-ONOMA', lap), [], lap)

    def test_az_adatjavitas_nem_nemitja_el(self):
        adat._FORMULA = adat.formula_motivumok_szamol(MOTIVUMOK_PROBA, ELOF_PROBA.replace('\tG1\n', '\tG1+G2\n'))
        self.assertEqual(len(okok(self.mondat(4), 'USZ-ONOMA', 'A-1')), 1)

    def test_eles_kuszob_tizenot_igen_ketto_nem(self):
        adat._FORMULA = None
        m = self.mondat
        for sz in (m(15), '- **hív** (18) — Róm 10:13\n- **név** (15) — 1Móz 1:1\n'):
            self.assertEqual(len(okok(sz, 'USZ-ONOMA')), 1, sz)
        for sz in (m(8), '- **hív** (18) — Róm 10:13\n- **kiált** (2) — 1Móz 1:1\n'):
            self.assertEqual(okok(sz, 'USZ-ONOMA'), [], sz)

    def test_hianyzo_adat_hangos_hiba(self):
        for attr in ('MOTIVUMOK_UT', 'ELOFORDULAS_UT'):
            self.addCleanup(setattr, adat, attr, getattr(adat, attr))
        adat.MOTIVUMOK_UT, adat._FORMULA = os.path.join(_TMP.name, 'nincs.tsv'), None
        with self.assertRaises(ValueError):
            adat.talalatok('A-1', 'x')
        with self.assertRaises(ValueError):
            adat.formula_motivumok_szamol('id\n1\n', ELOF_PROBA)

    def test_eles_adat(self):
        adat._FORMULA = None
        self.assertEqual(adat._formula_motivumok(), {'ISTENTISZT-001': 16})


class LevalasztasTeszt(unittest.TestCase):
    """KI22.8: a lista rögzített pillanatkép; a mérés a javítótáblát nem olvassa, adatváltozás nem buktat."""

    def _lap(self, d):
        os.makedirs(os.path.join(d, 'lexikon'))
        with open(os.path.join(d, 'lexikon', 'HAMART-001_TUDOMANYOS.md'), 'w', encoding='utf-8') as f:
            f.write('  > צר לא Ézs 63:9\n')

    def test_a_meres_nem_olvas_adattablat(self):
        nyitott, eredeti = [], builtins.open

        def figyel(ut, *a, **k):
            nyitott.append(os.path.abspath(str(ut)))
            return eredeti(ut, *a, **k)
        with tempfile.TemporaryDirectory() as d:
            self._lap(d)
            builtins.open = figyel
            try:
                rc, out, err = OkKapcsolo._fut(['--elonezet', d, '--lap', 'HAMART-001'])
            finally:
                builtins.open = eredeti
        self.assertEqual(rc, 0, err)
        self.assertIn('L11-SORREND\tHAMART-001\t1', out)
        self.assertEqual(err, '')
        adattabla = os.path.join(adat.REPO, 'adat') + os.sep
        self.assertEqual([x for x in nyitott if x.startswith(adattabla)], [])

    def test_az_eles_lista_betoltheto(self):
        regi = adat.L11_LISTA
        adat.L11_LISTA = ELES_LISTA
        try:
            idx = adat._l11_betolt()
        finally:
            adat.L11_LISTA = regi
        self.assertGreater(sum(len(x) for x in idx.values()), 0)

    def test_az_eles_lista_gepi_kizaras_nelkul_epult(self):
        # a gépi „előre álló” kizárás (--kizar-elore) alapból ki; ha azzal épülne a lista, mellé írná ezt a fájlt.
        # Adattól független őr: konkrét kulcsok meglétét nem kéri számon (egy adatjavítás jogosan törölheti őket).
        self.assertFalse(os.path.exists(os.path.join(os.path.dirname(ELES_LISTA), 'l11_kizart_elore.tsv')))

    def test_forras_csak_az_epitovel(self):
        with self.assertRaises(SystemExit) as c:
            OkKapcsolo._fut(['--elonezet', ELONEZET, '--forras', 'x.tsv'])
        self.assertEqual(c.exception.code, 2)

    def test_epito_mas_nevu_forrasbol(self):
        fej = ['strong', 'sorszam', 'bdb_id', 'hiba', 'szo_sorszam', 'elofordulas', 'forras_alak', 'javitott_alak',
               'allapot', 'indok', 'proveniencia', 'tanu']
        sor = ['H0001', '1', 'BDB1', 'heber_sorrend', '', '1', 'אבג דהו', '', 'jelolt_marad',
               'a héber Biblia nem dönt (egyik alak sem áll, vagy kevés az anyag): x', 'p', '']
        regi = adat.L11_LISTA
        with tempfile.TemporaryDirectory() as d:
            forras, adat.L11_LISTA = os.path.join(d, 'uj_tabla.tsv'), os.path.join(d, 'l.tsv')
            try:
                with open(forras, 'w', encoding='utf-8', newline='\n') as f:
                    f.write('\t'.join(fej) + '\n' + '\t'.join(sor) + '\n')
                rc, _out, err = OkKapcsolo._fut(['--epit-l11', '--forras', forras])
                self.assertEqual(rc, 0, err)
                with open(adat.L11_LISTA, encoding='utf-8') as f:
                    # a repón kívüli forrásnak csak a fájlneve kerül a fejlécbe: hamis `adat/` utat nem rögzít
                    self.assertIn('Forras: uj_tabla.tsv@%s ' % adat.forras_sha(forras), f.readline())
            finally:
                adat.L11_LISTA = regi


class EloreKizarasTeszt(unittest.TestCase):
    """A szukitett L11 elore-kizaras (`illeszkedik`) es a kezi kizarasi lista."""

    # egy kepzeletbeli vers morfematombjei (vaz): ו | שחת | את | ה | ארץ | ... | דבק
    VERS = ['ו', 'שחת', 'ארצה', 'ו', 'ל', 'א', 'ירבעם', 'חטאות', 'רבק', 'לא', 'סר']

    def tok(self, kulcs):
        return adat._tokenek(kulcs)

    def test_elore_pozitiv(self):
        self.assertTrue(adat.illeszkedik(self.tok('שחת ארצה'), self.VERS))
        self.assertFalse(adat.illeszkedik(self.tok('שחת ארצה'), self.VERS, fordit=True))
        # rovidites csak elotagkent: a ׳ jelolt token a morfema elejere igazitva, a vege szabad
        self.assertTrue(adat.illeszkedik(self.tok('׳חט רבק'), self.VERS))
        self.assertTrue(adat.illeszkedik(self.tok('׳שח ארצה'), self.VERS))

    def test_negativ(self):
        # megforditott sorrend a versben: nem illeszkedik elore
        self.assertFalse(adat.illeszkedik(self.tok('ארצה שחת'), self.VERS))
        # a nem rovidites token mindket vegen morfema-hatarra igazitott: reszsztring nem elegendo
        self.assertFalse(adat.illeszkedik(self.tok('שח ארצה'), self.VERS))
        self.assertFalse(adat.illeszkedik(self.tok('חטא רבק'), self.VERS))
        # res > 12 betu
        hosszu = ['אב'] + ['ג' * 13] + ['רר']
        self.assertFalse(adat.illeszkedik(self.tok('אב דד'), hosszu))
        self.assertTrue(adat.illeszkedik(self.tok('אב דד'), ['אב', 'ג' * 12, 'רר']))
        # egyszavas kulcs: nincs sorrend
        self.assertFalse(adat.illeszkedik(self.tok('שחת'), self.VERS))
        # mindket sorrend megvan a versben: az epito nem zarja ki (elore es hatra egyszerre igaz)
        ketto = ['אב', 'גר', 'אב']
        self.assertTrue(adat.illeszkedik(self.tok('אב גד'), ketto))
        self.assertTrue(adat.illeszkedik(self.tok('אב גד'), ketto, fordit=True))

    def test_kezi_lista(self):
        kulcsok = adat.kezi_kizart()
        self.assertEqual(len(kulcsok), 4)
        with open(adat.L11_KEZI, encoding='utf-8') as f:
            sorok = [x.rstrip('\n').split('\t') for x in f if x.strip() and not x.startswith('#')]
        for r in sorok[1:]:
            self.assertEqual(len(r), 3)
            self.assertTrue(all(x.strip() for x in r))
        # a kezi kulcsok nincsenek az eles kulcslistaban, es a lapon nem talalatok
        with open(ELES_LISTA, encoding='utf-8') as f:
            lista = {x.split('\t')[0] for x in f if not x.startswith('#')}
        self.assertFalse(kulcsok & lista)
        self.assertFalse(okok('  > בח ׳דבק 2Kir 3:3; ׳וְשׁ אַרְצָה 1Móz 38:9; ׳מש מטה Péld 15:24; ׳הש רים Jer 49:9', 'L11-SORREND'))

    def test_hibas_kezi_sor(self):
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 'k.tsv')
            with open(ut, 'w', encoding='utf-8') as f:
                f.write('kulcs\tvers\tmiert\nאב גד\t1Móz 1:1\t\n')
            with self.assertRaises(ValueError):
                adat.kezi_kizart(ut)

    def test_valodi_forditott_futamok_talalatok(self):
        # a mero 13 erosen hibas kizarasa: valodi forditott futamok, a lapon talalatok (a gepi kizaras alapbol ki:
        # test_epito_alapbol_csak_kezi_kizarast_alkalmaz)
        for sor in ('המלך ׃חי ארני חי', 'צר לא', 'כל תחת השמים', 'ימאסו מים כמו', 'על העביר'):
            self.assertTrue(okok('  > ' + sor + ' 1Móz 1:1', 'L11-SORREND'), sor)

    def test_epito_alapbol_csak_kezi_kizarast_alkalmaz(self):
        fej = ['strong', 'sorszam', 'bdb_id', 'hiba', 'szo_sorszam', 'elofordulas', 'forras_alak', 'javitott_alak',
               'allapot', 'indok', 'proveniencia', 'tanu']

        def sor(alak):
            return ['H0001', '1', 'BDB1', 'heber_sorrend', '', '1', alak, '', 'jelolt_marad',
                    'a héber Biblia nem dönt (egyik alak sem áll, vagy kevés az anyag): x', 'p', '']
        with tempfile.TemporaryDirectory() as d:
            forras, ki = os.path.join(d, 'f.tsv'), os.path.join(d, 'l.tsv')
            with open(forras, 'w', encoding='utf-8', newline='\n') as f:
                f.write('\t'.join(fej) + '\n')
                for alak in ('אבג דהו', 'זחט יכל', 'מנס עפצ'):
                    f.write('\t'.join(sor(alak)) + '\n')
            kezi = {adat._csontvaz('מנס עפצ')[0].strip()}
            n, gepi, k = adat.epit_l11(forras, ki, kezi=kezi)      # kizar_elore alapbol False: a ~2 perces gepezet nem fut
            self.assertEqual((n, gepi, k), (2, 0, 1))
            with open(ki, encoding='utf-8') as f:
                kulcsok = {x.split('\t')[0] for x in f if not x.startswith('#') and not x.startswith('kulcs')}
            self.assertEqual(len(kulcsok), 2)
            self.assertFalse(os.path.exists(os.path.join(d, 'l11_kizart_elore.tsv')))


class Ki167Tanuk(unittest.TestCase):
    """KI16.7-M: a kibontas (naplok/F241_KI16_jelentes.md) 6 helye es a 2 igazolt tovabbi L11-hely tanukent; a lapbol vett
    kivonatok (F241 KI16.7 elonezet, f056c0b); minden tanu mellett a helyes alak ikerteszt. Hatokor: lap."""

    def test_vershiv_ezs_65_11(self):
        # ISTENTISZT 769: a (שֵׁם אַחֵר) futam az Ezs 65:15-ben all, nem a 65:11-ben
        sor = 'בְּשֵׁם (besém) + ל szerkezettel Ézs 40:26, vö. 65:11 (שֵׁם אַחֵר (sém achér)), Zsolt 147:4 (שֵׁמוֺת (sémót)), Ruth 4:17'
        self.assertEqual([t[0] for t in okok(sor, 'BDB-VERSHIV')], ['BDB-VERSHIV'])
        # a helyes hivatkozas es a hivatkozas nelkuli futam nem talalat
        self.assertFalse(okok(sor.replace('65:11', '65:15'), 'BDB-VERSHIV'))
        self.assertFalse(okok('  > vö. 65:11 (שֵׁמוֺת (sémót))', 'BDB-VERSHIV'))

    def test_vershiv_ritka_futam_es_szamozasi_elteres(self):
        # gyakori egyszavas futam (עשה): egy versszam nem bizonyit
        self.assertFalse(okok('  > עָשָׂה 5Móz 26:16', 'BDB-VERSHIV'))
        # a +1 vers eltérés (Eng./Heb. számozás): a futam az 1Móz 32:8-ban áll, a lap 32:7-et ír: nem hiba
        self.assertFalse(okok('  > וַיַּחַץ אֶת־הָעָם 1Móz 32:7', 'BDB-VERSHIV'))
        # ismeretlen vers: nem eldontheto, nem talalat
        self.assertFalse(okok('  > שֵׁם אַחֵר Ézs 99:11', 'BDB-VERSHIV'))

    def test_vershiv_regi_ket_hely_tovabbra_is_talalat(self):
        # a kodba irt ket mondat helyett: Gen 32:8 versszintu; a (+ ... igeje) mondat marad (nincs mellette heber futam)
        self.assertTrue(okok('  > שִׁמְךָ\u200e 1Móz 32:8 (héber számozás: 32:9) és máshol', 'BDB-VERSHIV'))
        self.assertTrue(okok('  > declar. = romlottan cselekedni, Ézs 1:4; 5Móz 4:28 (+ a cselekedet igéje), 2Krón 27:2', 'BDB-VERSHIV'))
        self.assertFalse(okok('  > שִׁמְךָ\u200e 1Móz 32:30 (héber számozás: 32:30)', 'BDB-VERSHIV'))

    def test_l12_he_het(self):
        # HAMART 1602: וִיפֵהַ (ה) a Zsolt 27:12-ben וִיפֵחַ (ח)
        sor = 'עֵדֵי ח׳ Zsolt 35:11; עֵדֵי שֶׁקֶר וִיפֵהַ חָמָס\u200e 27:12; שׂנאת ח׳\u200e 25:19'
        self.assertEqual([t[0] for t in okok(sor, 'L12-BETUCSERE')], ['L12-BETUCSERE'])
        self.assertFalse(okok(sor.replace('וִיפֵהַ', 'וִיפֵחַ'), 'L12-BETUCSERE'))

    def test_l12_bet_kaf_onmagaban_letezo_szo(self):
        # HAMART 1649: a בְּאֵשׁ onmagaban letezo szo; a Zsolt 118:12-ben כְּאֵשׁ all
        sor = 'בְּאֵשׁ קוֺצִים Zsolt 118:12'
        self.assertEqual([t[0] for t in okok(sor, 'L12-BETUCSERE')], ['L12-BETUCSERE'])
        self.assertFalse(okok(sor.replace('בְּאֵשׁ', 'כְּאֵשׁ'), 'L12-BETUCSERE'))
        # horgony nelkul (egyetlen szavas futam) nem talalat: a versszamnak a szora kell vonatkoznia
        self.assertFalse(okok('  > בְּאֵשׁ Zsolt 118:12', 'L12-BETUCSERE'))

    def test_l12_betoldott_mem(self):
        # ISTENTISZT 831: מאת־שְׁמִי az 2Moz 20:24-ben אֶת־שְׁמִי (a betoldott מ)
        sor = 'בְּכָל־הַמָּקוֺם אֲשֶׁר אַזְכִּיר מאת־שְׁמִי שָׁם\u200e 2Móz 20:24 (Gi 20:21)'
        self.assertEqual([t[0] for t in okok(sor, 'L12-BETUCSERE')], ['L12-BETUCSERE'])
        self.assertFalse(okok(sor.replace('מאת־', 'את־'), 'L12-BETUCSERE'))
        # a telepitett lista nem fut: a lista nelkuli szavakat a vers dont (a מ-vel eleve szereplo szo marad)
        self.assertFalse(okok('  > מֵאֵת יְהוָה 2Móz 20:24', 'L12-BETUCSERE'))

    def test_l12_a_regi_lista_alakjai_versszinten(self):
        # a 11 alakos lista helyett: ezek a hivatkozott versben megtalalhatok
        self.assertTrue(okok('  > לְעֹלָם שְּׁמִי וֶה\u200e 2Móz 3:15', 'L12-BETUCSERE'))
        self.assertTrue(okok('  > אֲוַמֵּר לְשִׁמְךָ\u200e 2Sám 22:50', 'L12-BETUCSERE'))
        self.assertTrue(okok('  > רָעַתרעתכם מפגי Hós 10:15', 'L12-BETUCSERE'))

    def test_l11_pe_mem_a_kulcs_javitas_utan(self):
        # HAMART 1756: a kulcs a forras_alak-bol („רעה ממני”) epul; a lapon a javitott „מפני” all
        sor = 'רעה מַעֲשֵׂה Préd 8:11; אהב רעה Mik 3:2 (ketív); שׁוּב מרעה Jer 18:8; 23:14; 44:5; מ רעה ׳בִּעֵר Bír 20:13 (l. II. רַע\u200e 3); רָעָה מִפְּנֵי Jer 7:12; 44:3'
        tal = okok('  > רָעָה מִפְּנֵי Jer 7:12; 44:3', 'L11-SORREND')
        self.assertEqual(len(tal), 1)
        # HAMART 1567: ח בעד ׳כפּר (a forras „כמּר”, a lapon a javitott pe)
        self.assertEqual(len(okok('ח בעד ׳כפּר (kpr)\u200e 2Móz 32:30', 'L11-SORREND')), 1)

    def test_l11_valodi_sorrend_vershez_kotott(self):
        # a „רעה מַעֲשֵׂה” sorrendje az 1Moz 40:17-ben igazolt (tanu); a Pred 8:11-ben nem
        self.assertEqual(len(okok('  > רעה מַעֲשֵׂה Préd 8:11; x', 'L11-SORREND')), 1)
        self.assertFalse(okok('  > רעה מַעֲשֵׂה\u200e 1Móz 40:17', 'L11-SORREND'))
        # hivatkozas nelkul a regi kizaras marad (nem eldontheto)
        self.assertFalse(okok('  > a futam רעה מַעֲשֵׂה szerepel', 'L11-SORREND'))

    def test_l11_irasjeles_kulcs_a_hivatkozott_versben_megforditva(self):
        # HAMART 1488: a forrasban „ארותיה וארותי,” (irasjeles futam); a Mal 2:2-ben megforditva all
        sor = 'Qal perfectum אָרוֺתִיהָ וְאָרוֺתִ֫י, Mal 2:2'
        self.assertEqual(len(okok(sor, 'L11-SORREND')), 1)
        # ugyanez a futam a vers sorrendjeben: nem talalat
        self.assertFalse(okok('  > Qal perfectum וְאָרוֺתִ֫י אָרוֺתִיהָ, Mal 2:2', 'L11-SORREND'))
        # hivatkozas nelkul nem eldontheto: nem talalat
        self.assertFalse(okok('  > Qal perfectum אָרוֺתִיהָ וְאָרוֺתִ֫י, majd', 'L11-SORREND'))

    # ---- Opus 4-8. (2026-12-22): valodi peldak
    def test_l11_javitott_kulcs_orokli_a_tanut(self):
        # 4: a pe_mem utani kulcsok tanu-verssel; a helyes sorrend a tanu-versben es a sorrendet igazolo versben nem talalat
        for sor in ('  > ראש פתנים 5Móz 32:33, Jób 20:16', '  > ימי הפורים Eszt 9:28'):
            self.assertFalse(okok(sor, 'L11-SORREND'), sor)
        with open(ELES_LISTA, encoding='utf-8') as f:
            ures = [x for x in f if not x.startswith(('#', 'kulcs')) and x.rstrip('\n').split('\t')[3:] == ['valodi_sorrend', '']]
        self.assertEqual(ures, [])

    def test_vershiv_heber_szamozas_job_41(self):
        # 5: a (MT) Jób 41:13 a Karoli Jób 41:21
        self.assertFalse(okok('  > נַפְשׁוֺ גֶּחָלִים תְּלַהֵט Jób 41:13', 'BDB-VERSHIV'))

    def test_vershiv_tartomany_lista_es_ismeretlen_konyv(self):
        # 6: tartomany / lista minden verse szamit; a Sir szama nem orokli az elozo konyvet
        for ref in ('65:11-15', '65:11, 15'):
            self.assertFalse(okok('  > Ézs 40:26, vö. %s (שֵׁם אַחֵר (sém achér))' % ref, 'BDB-VERSHIV'), ref)
        self.assertTrue(okok('  > Ézs 40:26, vö. 65:3-8 (שֵׁם אַחֵר (sém achér))', 'BDB-VERSHIV'))
        self.assertEqual([x[2] for x in adat._refek('Ézs 40:26; Sir 3:4; 5:6; 1Móz 2:7')], ['Ézs 40:26', '1Móz 2:7'])

    def test_l12_qere_perpetuum(self):
        # 7a: a TAHOT ketivje (הִוא) a qere היא: nem hiba
        self.assertFalse(okok('  > הָאָרֶץ הַהִיא 1Móz 2:12', 'L12-BETUCSERE'))
        self.assertIn('היא', adat._halmaz('1Móz 3:12'))
        self.assertFalse(okok('  > הִיא נָתְנָה 1Móz 3:12', 'L12-BETUCSERE'))

    def test_l12_rogzitett_alak_egyszer_szamol(self):
        # 7b: a rogzitett listan allo alak hivatkozott, horgonyos futamban egyszer szamolodik
        self.assertEqual(len(okok('  > יְהוָה עְבָאוֺת 1Sám 1:3', 'L12-BETUCSERE')), 1)

    def test_l11_a_hivatkozas_lanc_tovabbi_tagjai(self):
        # 8: a tanu utani Préd 8:11 (megforditva) talalat
        self.assertEqual(len(okok('  > רעה מַעֲשֵׂה 1Móz 40:17; Préd 8:11', 'L11-SORREND')), 1)

    def test_l11_epito_javitasok_es_tanu(self):
        fej = ['strong', 'sorszam', 'bdb_id', 'hiba', 'szo_sorszam', 'elofordulas', 'forras_alak', 'javitott_alak',
               'allapot', 'indok', 'proveniencia', 'tanu']
        nem_dont = 'a héber Biblia nem dönt (egyik alak sem áll, vagy kevés az anyag): x'

        def sor(hiba, fa, ja, allapot, indok=''):
            return ['H0001', '1', 'BDB1', hiba, '', '1', fa, ja, allapot, indok, 'p', '']
        sorok = [
            sor('heber_sorrend', 'אבג דהמ', '', 'jelolt_marad', nem_dont),
            sor('pe_mem', 'דהמ', 'דהפ', 'javitva'),
            sor('heber_sorrend', 'זחט יכל', '', 'valodi_sorrend', 'a héber Biblia a forrás alakját igazolja (TAHOT 1Móz 40:17), x'),
            sor('heber_sorrend', 'מנס עפצ', '', 'jelolt_marad', 'írásjel vagy sziglum a futamban: gépi javítás nincs'),
            sor('heber_sorrend', 'אבג לא', '', 'jelolt_marad', 'írásjel vagy sziglum a futamban: gépi javítás nincs'),
            sor('heber_sorrend', 'אבג לא', '', 'jelolt_marad', nem_dont),
        ]
        with tempfile.TemporaryDirectory() as d:
            forras, ki = os.path.join(d, 'f.tsv'), os.path.join(d, 'l.tsv')
            with open(forras, 'w', encoding='utf-8', newline='\n') as f:
                f.write('\t'.join(fej) + '\n')
                for r in sorok:
                    f.write('\t'.join(r) + '\n')
            adat.epit_l11(forras, ki, kezi=set())
            with open(ki, encoding='utf-8') as f:
                lista = {x.split('\t')[0]: x.rstrip('\n').split('\t') for x in f if not x.startswith(('#', 'kulcs'))}
        # (1) a szoszintu javitas utan is: a csere elotti es a javitott kulcs
        kulcs = lambda x: adat._csontvaz(x)[0]      # noqa: E731  (a ד -> ר osszevonas miatt)
        self.assertIn(kulcs('אבג דהמ'), lista)
        self.assertIn(kulcs('אבג דהפ'), lista)
        # (2) a valodi_sorrend kulcsa a tanu-verssel, nem kizarva
        self.assertEqual(lista['זחט יכל'][3:], ['valodi_sorrend', '1Móz 40:17'])
        # (3) irasjeles kulcs: ket teljes szo kell; a sziglumos/1 szavas nem; a szigorubb (versellenorzes nelkuli) osztaly gyoz
        self.assertEqual(lista['מנס עפצ'][3], 'irasjel')
        self.assertEqual(lista['אבג לא'][3], 'egyik_alak_sem')


class ProbaTeszt(unittest.TestCase):
    def test_i26_1444_kivetel(self):
        lista = [('USZ-ONOMA', 'ISTENTISZT-001', 'I26', [1442, 1444], 'x')]
        tal = {'ISTENTISZT-001': [('USZ-ONOMA', 1442, 'nincs a fordulat szavát érintő változat')]}
        ered, mind = adat.proba(lista, tal)
        self.assertTrue(mind)
        self.assertEqual(ered[0][4], 'MEGTALÁLT')
        self.assertIn('1444: állandó lábjegyzet', ered[0][5])
        ered, mind = adat.proba(lista, {'ISTENTISZT-001': []})
        self.assertFalse(mind)


class TisztasagTeszt(unittest.TestCase):
    def test_cwd_fuggetlen(self):
        regi = os.getcwd()
        d = tempfile.mkdtemp()
        try:
            os.chdir(d)
            self.assertTrue(okok('  > רע אושׁ‎ 1Sám 30:22', 'L12-BETUCSERE'))
        finally:
            os.chdir(regi)
            os.rmdir(d)

    def test_sorszam_es_interfesz(self):
        t = adat.talalatok('X', 'jó sor\n  > רע אושׁ‎ 1Sám 30:22\n')
        self.assertEqual([x[1] for x in t if x[0] == 'L12-BETUCSERE'], [2])
        self.assertTrue(all(isinstance(x, tuple) and len(x) == 3 for x in t))
        self.assertTrue(set(x[0] for x in t) <= set(adat.OK_IDK))


@unittest.skipUnless(os.path.isfile(os.path.join(ELONEZET, 'lexikon', 'HAMART-001_TUDOMANYOS.md')),
                     'a KI14-lap nincs a gepen (%s)' % ELONEZET)
class ValodiLapTeszt(unittest.TestCase):
    def setUp(self):
        regi = adat._L11_IDX
        adat._L11_IDX = _ELES['idx']      # a valódi lapot az éles listával mérjük
        self.addCleanup(setattr, adat, '_L11_IDX', regi)

    def test_vizsgalista_minden_sora_megtalalt(self):
        tal = {}
        for lap in adat.LAPOK:
            sz = adat._lap_szoveg(ELONEZET, lap)
            if sz is not None:
                tal[lap] = adat.talalatok(lap, sz)
        ered, mind = adat.proba(adat.vizsgalista(VIZSGALISTA), tal)
        self.assertTrue(ered)
        rossz = [e for e in ered if e[4] != 'MEGTALÁLT']
        self.assertEqual(rossz, [])
        self.assertTrue(mind)

    def test_cli_kilepesi_kod(self):
        with contextlib.redirect_stdout(io.StringIO()):
            rc = adat.main(['--elonezet', ELONEZET, '--proba-ki15', VIZSGALISTA])
        self.assertEqual(rc, 0)


class OkKapcsolo(unittest.TestCase):
    """KI16.5 (a kapitány feltételei): az `--ok <ID>` csak szűr és összegez; az okonkénti összegek összege a modulösszeg;
    ismeretlen azonosítóra a hívás hibával (2) áll meg, nem 0-t ad."""

    @staticmethod
    def _fut(argv):
        import contextlib
        import io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = adat.main(argv)
        return rc, out.getvalue(), err.getvalue()

    def test_ismeretlen_ok_hiba(self):
        rc, out, err = self._fut(['--elonezet', ELONEZET, '--ok', 'NEM-LETEZO-OK'])
        self.assertEqual(rc, 2)
        self.assertNotIn('OSSZES', out.replace('ÖSSZES', 'OSSZES'))
        self.assertIn('ismeretlen ok', err)

    def test_ok_es_proba_egyutt_tiltott(self):
        with self.assertRaises(SystemExit) as c:
            self._fut(['--elonezet', ELONEZET, '--ok', 'adat.OK_IDK[0]', '--proba-ki15', VIZSGALISTA])
        self.assertEqual(c.exception.code, 2)

    def test_ismeretlen_ok_az_epit_l11_elott_is_hiba(self):
        # az --ok ellenőrzése a parse_args után azonnal áll: az --epit-l11 nem fut le, és a kilépés 2
        rc, out, err = self._fut(['--epit-l11', '--ok', 'NEM-LETEZO-OK'])
        self.assertEqual(rc, 2)
        self.assertNotIn('L11 kulcsok', out)
        self.assertIn('ismeretlen ok', err)

    def test_modul_okai_ismertek(self):
        # minden modulbeli ok elfogadott (a lap hianyaban is a kapcsolo-ellenorzes elobb fut, nem 2-es "ismeretlen")
        for ok in adat.OK_IDK:
            rc, out, err = self._fut(['--elonezet', ELONEZET, '--ok', ok])
            self.assertNotIn('ismeretlen ok', err, ok)

    @unittest.skipUnless(os.path.isfile(os.path.join(ELONEZET, 'lexikon', 'HAMART-001_TUDOMANYOS.md')), 'a KI14-lap nincs a gépen (%s)' % ELONEZET)
    def test_okonkenti_osszegek_osszege_a_modulosszeg(self):
        regi = adat._L11_IDX
        adat._L11_IDX = _ELES['idx']      # a KI14-lap száma az éles listára szól
        self.addCleanup(setattr, adat, '_L11_IDX', regi)
        _rc, ki, _e = self._fut(['--elonezet', ELONEZET])
        modulosszeg = [int(s.split('\t')[-1]) for s in ki.splitlines() if s.upper().startswith(('OSSZES', 'ÖSSZES'))][-1]
        egyes = 0
        for ok in adat.OK_IDK:
            rc, o, _e = self._fut(['--elonezet', ELONEZET, '--ok', ok])
            self.assertEqual(rc, 0, ok)
            sorok = [s for s in o.splitlines() if s.strip()]
            ossz = sorok[-1].split('\t')
            self.assertEqual(ossz[1], ok)
            n = int(ossz[2])
            self.assertEqual(n, sum(int(s.split('\t')[2]) for s in sorok[:-1]), ok)
            self.assertTrue(all(s.split('\t')[0] == ok for s in sorok[:-1]), ok)
            egyes += n
        self.assertEqual(egyes, modulosszeg)
        with open(ELES_LISTA, encoding='utf-8') as f:
            if '@7946cbacf784 ' in f.readline():     # a 64 ehhez a listához mért: újraépítés után nem kötelez
                self.assertEqual(modulosszeg, 64)    # KI16.7-M: 55 + 9


if __name__ == '__main__':
    unittest.main(verbosity=1)
