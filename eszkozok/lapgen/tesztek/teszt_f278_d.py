"""F278, D csoport: a bekötés vége (D-1: a HF48 ragos száma, a K19 számos „más szó” címkéje) és a 3. kör kész lapot néző
kapui (D-2).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f278_d
"""
import sys
import unittest

import kozos
from lapgen import hibafajta
from lapgen.megjelenites.md import hatastortenet as MD
from teszt_f278_c3 import cella_szoveg, cellak, modell, sorok

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class D1_Bekotes(unittest.TestCase):
    def test_istentiszt_hf48_betura(self):
        """F241 D19: a 8. okcsoport (F286 I:1427) után a második tagmondatnak saját állítmánya van („12-ben szintén ezt
        használja”)."""
        szov = ' '.join(sorok(MD._usz, modell('ISTENTISZT-001').usz))
        self.assertIn(
            'A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használja; a formula azon 15 '
            'ószövetségi versében, ahol a görög fordításban ugyanez a görög szócsalád áll, a 13 ellenőrzött latin '
            'versből 12-ben szintén ezt használja (2 vershez itt nincs ellenőrzött latin adat): a latin szóválasztás a két szövetség '
            'között csak részben egyezik.', szov)

    def test_istentiszt_targum_k19_betura(self):
        self.assertEqual(
            cella_szoveg(cellak('ISTENTISZT-001')[0]).split(': nincs Targum-forrás')[0],
            'צְלָא (celá) · 5/7; két versben más szó: 2Móz 33:19: קְרָא (kerá); 2Móz 34:5: קְרָא (kerá); hat vershez itt '
            'nincs ellenőrzött adat: 1Kir 18:24, 1Kir 18:25, 1Kir 18:26, 2Kir 5:11, Jóel 2:32, Sof 3:9; Zsolt 116:4, '
            'Zsolt 116:13, Zsolt 116:17')


# --- D-2: a 3. kör kész lapot néző kapui (10 fajta; a lapokból vett rövid sorok, nyom nélkül: sorok_md) ----------------

def _t(fajta, szoveg):
    return [t for t in hibafajta.talalatok(hibafajta.sorok_md(szoveg)) if t.fajta == fajta]


_IGE_FEJ = ('| Igehely | Kulcsszó | Jelentés (a szó) | Funkció (a motívumban) | PaRDeS-szint | Strong-szótári szám | '
            'Az Egyesült Bibliatársaságok szótára szerinti jelentés | Az azonosítás bizonyossága és alapja |\n'
            '|---|---|---|---|---|---|---|---|\n')


def _ige_sor(hely, ubs='kiáltani [ⓘ](/szo/H7121)'):
    return '| [%s](#ige-%s) | k | j | f | Remez | H7121 | %s | biztos |\n' % (hely, hely.lower().replace(' ', '-').replace(':', '-'), ubs)


_BENT = ('| Lépés | Vers | Miért |\n|---|---|---|\n| **Megvizsgált versek összesen** | **599** | 1.2. pont. |\n'
         '| **A motívumhoz tartozik** | **20** | %s |\n')


class D2_Bent(unittest.TestCase):
    """HF15 (BENT_TOBBVERSES)."""

    def test_rossz_istentiszt_main(self):
        t = _t('BENT_TOBBVERSES', _BENT % '20 igehely; egyes hivatkozások több verset fognak át.'
               + '\n' + _IGE_FEJ + _ige_sor('1Móz 4:26') + _ige_sor('2Móz 33:19'))
        self.assertEqual(len(t), 1)
        self.assertEqual(t[0].sor, 4)

    def test_jo_egyverses(self):
        self.assertEqual(_t('BENT_TOBBVERSES', _BENT % '20 igehely, mindegyik egyetlen vers.'
                            + '\n' + _IGE_FEJ + _ige_sor('1Móz 4:26')), [])

    def test_jo_hamart_regi_mondat_kotojeles_linkkel(self):
        # a régi mondat nem hiba, ha van kötőjeles link (a HAMART és a TEREMT mai lapja)
        self.assertEqual(_t('BENT_TOBBVERSES', _BENT % '49 igehely; egyes hivatkozások több verset fognak át.'
                            + '\n' + _IGE_FEJ + _ige_sor('Gal 3:13-14')), [])

    def test_egy_es_n(self):
        ige = '\n' + _IGE_FEJ + _ige_sor('Gal 3:13-14') + _ige_sor('Zsid 6:7-8')
        self.assertEqual(_t('BENT_TOBBVERSES', _BENT % '20 igehely; közülük 2 több verset fog át.' + ige), [])
        self.assertEqual(len(_t('BENT_TOBBVERSES', _BENT % '20 igehely; közülük egy több verset fog át.' + ige)), 1)
        self.assertEqual(_t('BENT_TOBBVERSES', _BENT % '20 igehely; közülük egy több verset fog át.'
                            + '\n' + _IGE_FEJ + _ige_sor('Gal 3:13-14')), [])


class D2_Ubs(unittest.TestCase):
    """HF16 b (UBS_EGYERTELMU)."""
    NEM = ' *(lehetséges, nem egyértelmű)*'

    def test_rossz_hamart_zsid(self):
        t = _t('UBS_EGYERTELMU', _IGE_FEJ + _ige_sor('Zsid 6:7-8', 'átkozott; elátkozott [ⓘ](/szo/G2671)' + self.NEM))
        self.assertEqual(len(t), 1)

    def test_jo_tobb_jelentes(self):
        cella = 'mélység [ⓘ](/szo/G0012)%s; a gonosz lelkek lakóhelye [ⓘ](/szo/G0012)%s' % (self.NEM, self.NEM)
        self.assertEqual(_t('UBS_EGYERTELMU', _IGE_FEJ + _ige_sor('Jel 11:18', cella)), [])

    def test_jo_egyertelmu_cella(self):
        self.assertEqual(_t('UBS_EGYERTELMU', _IGE_FEJ + _ige_sor('Zsid 6:7-8', 'átkozott [ⓘ](/szo/G2671)')), [])


_FEJ_12 = '| Keresés | Vers | Mit nézett |\n|---|---|---|\n| A szavak minden előfordulása | %s | A motívum szavai |\n'
_LXX_SOR = ('\n**שֵׁם (sém)**<sup class="strong" title="H8034">H8034</sup>: a Septuaginta %s versében szerepel; ezek '
            'közül %s versben található számításba vett görög szó.\n')


class D2_Halo(unittest.TestCase):
    """HF19 (HALO_MIN)."""

    def test_rossz_istentiszt_main(self):
        t = _t('HALO_MIN', _FEJ_12 % '204' + _LXX_SOR % ('764', '764'))
        self.assertEqual(len(t), 1)
        self.assertIn('204', t[0].reszlet)

    def test_jo_hamart_main_ezres_szokozzel(self):
        self.assertEqual(_t('HALO_MIN', _FEJ_12 % '1 392' + _LXX_SOR % ('609', '609')), [])

    def test_jo_teremt_main(self):
        self.assertEqual(_t('HALO_MIN', _FEJ_12 % '44' + _LXX_SOR % ('35', '35')), [])


_HID = ('A motívum ószövetségi helyei 16 versre terjednek. A görög Ószövetség és az Újszövetség szavai %s szón keresztül '
        'kapcsolódnak össze: a קָרָא (kárá). E szó %s ószövetségi versében a görög fordítás %s. %s Ez a kapcsolat erős.')


class D2_HidOsszeg(unittest.TestCase):
    """HF42 (HID_OSSZEG)."""

    def test_rossz_istentiszt_main(self):
        t = _t('HID_OSSZEG', _HID % ('egy', 15, '13 versben ugyanazt a szót használja, mint az Újszövetség, 2 versben '
                                     'ugyanannak a szócsaládnak egy másik tagját', 'A szónak 1 versben nincs görög '
                                     'megfelelője.'))
        self.assertEqual(len(t), 1)

    def test_jo_az_osszeg_a_minusszal(self):
        self.assertEqual(_t('HID_OSSZEG', _HID % ('egy', 16, '13 versben ugyanazt a szót használja, mint az '
                           'Újszövetség, 2 versben ugyanannak a szócsaládnak egy másik tagját', 'A szónak 1 versben '
                           'nincs görög megfelelője.')), [])

    def test_jo_teremt_main(self):
        self.assertEqual(_t('HID_OSSZEG', _HID % ('egy', 35, '30 versben ugyanazt a szót használja, mint az '
                           'Újszövetség, 5 versben mást', '')), [])

    def test_jo_ket_szo_a_minusz_nem_szamit(self):
        self.assertEqual(_t('HID_OSSZEG', _HID % ('két', 14, '7 versben ugyanazt a szót használja, mint az Újszövetség, '
                           '6 versben ugyanannak a szócsaládnak egy másik tagját, 1 versben mást', '')), [])


_PAROK = ('**Külső megerősítés** (%s):\n\n- 1Móz 6:5 → 1Móz 8:21 — Treasury of Scripture Knowledge (18 olvasói szavazat)\n'
          '- 1Móz 6:5 → 1Móz 8:21 — Károli-fordítás kereszthivatkozása\n'
          '- 1Móz 8:21 → 1Móz 6:5 — Károli-fordítás kereszthivatkozása\n'
          '- Zsolt 14:1 → Zsolt 53:2 — Treasury of Scripture Knowledge (21 olvasói szavazat)\n'
          '- Zsolt 14:1 → Zsolt 53:2 — Károli-fordítás kereszthivatkozása\n'
          '- Jer 12:4 → Sof 1:3 — Károli-fordítás kereszthivatkozása\n\nKövetkező.\n')


class D2_MinParok(unittest.TestCase):
    """HF43 (MIN_PAROK)."""

    def test_rossz_hamart_main(self):
        t = _t('MIN_PAROK', _PAROK % '6 pár')
        self.assertEqual(len(t), 1)
        self.assertIn('3', t[0].reszlet)

    def test_jo_uj_alak(self):
        self.assertEqual(_t('MIN_PAROK', _PAROK % '6 utalás, 3 helypár'), [])

    def test_rossz_uj_alak_rossz_szammal(self):
        self.assertEqual(len(_t('MIN_PAROK', _PAROK % '6 utalás, 4 helypár')), 1)
        self.assertEqual(len(_t('MIN_PAROK', _PAROK % '5 utalás, 3 helypár')), 1)

    def test_jo_teremt_main(self):
        self.assertEqual(_t('MIN_PAROK', '**Külső megerősítés** (3 pár):\n\n- 5Móz 33:13 → 1Móz 49:22-26 — K\n'
                            '- Jel 17:8 → Jel 11:7 — K\n- Jel 20:1 → Jel 9:1 — K\n\nx\n'), [])


_TANU_FEJ = '| Hely | Tanú · hagyomány · kor | Mit lát | Forrás |\n|---|---|---|---|\n'


def _tanu_sor(hely, tanu, hagyomany):
    return '| [%s](#ige-x) | %s, *Mű* · %s · 4. sz. | Mit. | HCF |\n' % (hely, tanu, hagyomany)


_TANU_BEV = ('Az ókori értelmezők egyes tanúi megmagyarázzák a motívum egy helyét. Az itt szereplő hagyományok: %s. '
             'Helyenként és hagyományonként legfeljebb egy tanú szerepel. %s\n\n')


class D2_TanuHagyomany(unittest.TestCase):
    """HF44/45 (TANU_HAGYOMANY)."""

    def test_rossz_istentiszt_main(self):
        t = _t('TANU_HAGYOMANY', _TANU_BEV % ('görög, latin, szír, rabbinikus', 'A motívum 2 helyén 2 értelmező tanú '
               'szerepel.') + _TANU_FEJ + _tanu_sor('Jóel 2:32', 'Szent Jeromos', 'latin')
               + _tanu_sor('Róm 10:13', 'Órigenész', 'görög'))
        self.assertEqual(len(t), 1)

    def test_jo_felsorolt_hagyomanyok(self):
        self.assertEqual(_t('TANU_HAGYOMANY', _TANU_BEV % ('görög, latin és szír', '') + _TANU_FEJ
                            + _tanu_sor('Jóel 2:32', 'Szent Jeromos', 'latin') + _tanu_sor('Róm 10:13', 'Órigenész', 'görög')
                            + _tanu_sor('Róm 1:1', 'Efrém', 'szír')), [])


class D2_TanuDb(unittest.TestCase):
    """HF46 (TANU_DB)."""
    TABLA = (_TANU_FEJ + _tanu_sor('Gal 3:13-14', 'Szent Jeromos', 'latin') + _tanu_sor('Zsid 6:7-8', 'Szent Jeromos', 'latin')
             + _tanu_sor('Róm 8:21', 'Aranyszájú Szent János', 'görög'))

    def test_rossz_hamart_main(self):
        t = _t('TANU_DB', 'A motívum 3 helyén 2 értelmező tanú szerepel.\n\n' + self.TABLA)
        self.assertEqual(len(t), 1)

    def test_jo_sorszam(self):
        self.assertEqual(_t('TANU_DB', 'A motívum 3 helyén 3 értelmező tanú szerepel.\n\n' + self.TABLA), [])

    def test_ismetlodo_jo_es_rossz(self):
        self.assertEqual(_t('TANU_DB', 'A táblázat a motívum 3 helyéhez 3 tanút sorol fel, 2 értelmezőtől.\n\n' + self.TABLA), [])
        self.assertEqual(len(_t('TANU_DB', 'A táblázat a motívum 3 helyéhez 3 tanút sorol fel, 3 értelmezőtől.\n\n'
                                + self.TABLA)), 1)
        self.assertEqual(len(_t('TANU_DB', 'A táblázat a motívum 3 helyéhez 2 tanút sorol fel, 2 értelmezőtől.\n\n'
                                + self.TABLA)), 1)


_LXX5_FEJ = ('| Igehely (Károli) | Septuaginta-igehely | Héber kulcsszó | Görög megfelelő | Egyezés |\n|---|---|---|---|---|\n')


def _lxx5_sor(vers, lemma='ἐπικαλέω', forma='ἐπικαλεῖσθαι (epikaleiszthai), szótári alakja '):
    return ('| %s | %s | אֶקְרָ֣א (ekrá) | %s%s ([epikaleó](/szo/G1941)<sup class="strong" title="G1941">G1941</sup>) | egyező |\n'
            % (vers, vers, forma, lemma))


_USZ_FEJ = ('| Görög szó · helyek | Vulgata | Szövegváltozat | Ugyanez a szó a fordulat ószövetségi verseinek görög '
            'fordításában | Mit mutat |\n|---|---|---|---|---|\n')


def _usz_sor(versek, mit='A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használja.'):
    return ('| ἐπικαλέω (epikaleó)<br>ApCsel 2:21 | ApCsel 2:21 *invocaverit* · 1/1 | nincs | %s | %s |\n'
            % (versek, mit))


class D2_UszLxx(unittest.TestCase):
    """HF47 (USZ_LXX)."""
    OT5 = _LXX5_FEJ + _lxx5_sor('1Kir 18:24') + _lxx5_sor('1Kir 18:25') + _lxx5_sor('2Móz 33:19', 'καλέω', '')

    def test_rossz_istentiszt_main(self):
        t = _t('USZ_LXX', self.OT5 + '\n' + _USZ_FEJ + _usz_sor('1Kir 18:25, 2Móz 33:19 (ἐπικαλέω, καλέω)'))
        self.assertEqual(len(t), 1)
        self.assertIn('1Kir 18:24', t[0].reszlet)

    def test_jo_minden_vers_szerepel(self):
        self.assertEqual(_t('USZ_LXX', self.OT5 + '\n' + _USZ_FEJ
                            + _usz_sor('1Kir 18:24, 1Kir 18:25, 2Móz 33:19 (ἐπικαλέω, καλέω)')), [])

    def test_jo_masik_lemma_nem_szamit(self):
        self.assertEqual(_t('USZ_LXX', self.OT5 + '\n' + _USZ_FEJ + _usz_sor('2Móz 33:19 (καλέω)')), [])

    def test_rovid_versjelu_cella_nem_meres(self):
        self.assertEqual(_t('USZ_LXX', self.OT5 + '\n' + _USZ_FEJ + _usz_sor('3:16, 3:17 (ἐπικαλέω)')), [])


class D2_UszDb(unittest.TestCase):
    """HF48 (USZ_DB)."""
    REGI = ('A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használja; a formula azon 12 '
            'ószövetségi versében, ahol a görög fordításban ugyanez a görög szócsalád áll, 11 versben: a latin '
            'szóválasztás a két szövetség között csak részben egyezik.')
    UJ = REGI.replace('12', '15').replace('11 versben', 'a 13 ellenőrzött latin versből 12-ben (2 vershez itt nincs '
                                                         'ellenőrzött latin adat)')
    CELLA = ', '.join('1Kir 18:%d' % i for i in range(10, 24))

    def test_rossz_istentiszt_main(self):
        t = _t('USZ_DB', _USZ_FEJ + _usz_sor(self.CELLA + ' (ἐπικαλέω)', self.REGI))
        self.assertEqual(len(t), 1)
        self.assertIn('12', t[0].reszlet)

    def test_jo_javitott(self):
        cella = ', '.join('1Kir 18:%d' % i for i in range(10, 25))
        self.assertEqual(_t('USZ_DB', _USZ_FEJ + _usz_sor(cella + ' (ἐπικαλέω)', self.UJ)), [])


_OSZ_FEJ = '| Héber kulcsszó · versek | Targum | Vulgata | Septuaginta | Mit mutat |\n|---|---|---|---|---|\n'
_VERSEK16 = ('1Móz 4:26, 1Móz 12:8, 1Móz 13:4, 1Móz 21:33, 1Móz 26:25, 2Móz 33:19, 2Móz 34:5, 1Kir 18:24, 1Kir 18:25, '
             '1Kir 18:26, 2Kir 5:11, Zsolt 116:4, Zsolt 116:13, Zsolt 116:17, Jóel 2:32, Sof 3:9')
_TARGUM_REGI = ('צְלָא (celá) · 5/13; 8 versben: 2Móz 33:19: קְרָא (kerá); 2Móz 34:5: קְרָא (kerá); 1Kir 18:24: itt nincs '
                'ellenőrzött adat; 1Kir 18:25: itt nincs ellenőrzött adat; 1Kir 18:26: itt nincs ellenőrzött adat; 2Kir 5:11: '
                'itt nincs ellenőrzött adat; Jóel 2:32: itt nincs ellenőrzött adat; Sof 3:9: itt nincs ellenőrzött adat; '
                'Zsolt 116:4, Zsolt 116:13, Zsolt 116:17: nincs Targum-forrás (a szabad Targum-szöveg ezt a könyvet nem '
                'tartalmazza)')
_TARGUM_UJ = ('צְלָא (celá) · 5/7; két versben más szó: 2Móz 33:19: קְרָא (kerá); 2Móz 34:5: קְרָא (kerá); hat vershez itt '
              'nincs ellenőrzött adat: 1Kir 18:24, 1Kir 18:25, 1Kir 18:26, 2Kir 5:11, Jóel 2:32, Sof 3:9; Zsolt 116:4, '
              'Zsolt 116:13, Zsolt 116:17: nincs Targum-forrás (a szabad Targum-szöveg ezt a könyvet nem tartalmazza)')


def _osz_sor(targum, vulgata='*invoco* · 16/16'):
    return '| קָרָא (kárá) — hívni<br>%s | %s | %s | x · 16/16 | - |\n' % (_VERSEK16, targum, vulgata)


class D2_CellaEllenorzott(unittest.TestCase):
    """K19 (CELLA_ELLENORZOTT)."""

    def test_rossz_istentiszt_targum_main(self):
        t = _t('CELLA_ELLENORZOTT', _OSZ_FEJ + _osz_sor(_TARGUM_REGI))
        self.assertEqual(len(t), 1)
        self.assertIn('Targum', t[0].reszlet)

    def test_jo_jovahagyott_alak(self):
        self.assertEqual(_t('CELLA_ELLENORZOTT', _OSZ_FEJ + _osz_sor(_TARGUM_UJ)), [])

    def test_jo_ellenorizetlen_nelkul_nem_meres(self):
        self.assertEqual(_t('CELLA_ELLENORZOTT', _OSZ_FEJ + _osz_sor('צְלָא (celá) · 5/5', '*labor* · 2/3')), [])

    def test_vulgata_regi_alak_is_rossz(self):
        regi = ('*invoco* · 12/16; négy versben: 2Móz 33:19: *voco*; Zsolt 116:4: itt nincs ellenőrzött adat; Zsolt '
                '116:13: itt nincs ellenőrzött adat; Zsolt 116:17: itt nincs ellenőrzött adat')
        t = _t('CELLA_ELLENORZOTT', _OSZ_FEJ + _osz_sor(_TARGUM_UJ, regi))
        self.assertEqual([x.reszlet[:7] for x in t], ['Vulgata'])


class D2_Szerkezet(unittest.TestCase):
    def test_harmincegy_fajta(self):
        self.assertEqual(len(hibafajta.FAJTAK), 33)   # 32–33.: F241-D20 (teszt_hibafajta_d20)
        self.assertEqual([f[0] for f in hibafajta.FAJTAK[21:31]],
                         ['BENT_TOBBVERSES', 'UBS_EGYERTELMU', 'HALO_MIN', 'HID_OSSZEG', 'MIN_PAROK', 'TANU_HAGYOMANY',
                          'TANU_DB', 'USZ_LXX', 'USZ_DB', 'CELLA_ELLENORZOTT'])


if __name__ == '__main__':
    unittest.main()
