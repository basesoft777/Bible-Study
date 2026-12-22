"""KI16.1 — a `generator.py` tesztje (a 7 generátor-ok lapszöveg-számlálója).

Futtatás: `python eszkozok/ki16_szamlalo/teszt_generator.py`.
(a) pozitív: az ok vizsgalista-idézetei egy rövid szintetikus lapszövegben találatok (a környezettel, amely a mintához kell);
(b) negatív: okonként legalább egy jó (nem hibás) szöveg NEM találat;
(c) a valódi KI14-lapon (`D:/Claude/scratch-ki14/lap`, vagy a `KI16_ELONEZET` környezeti változó) a vizsgalista minden
    sora MEGTALÁLT; ha a lap nincs a gépen, a teszt kihagyja.
"""
import contextlib
import io
import os
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generator as G  # noqa: E402

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VIZSGALISTA = os.path.join(GYOKER, 'naplok', 'KI16_meres', 'ki15_leletek.tsv')
ELONEZET = os.environ.get('KI16_ELONEZET', 'D:/Claude/scratch-ki14/lap')


def main_csendben(argv):
    with contextlib.redirect_stdout(io.StringIO()):
        return G.main(argv)


def sorok_ok(szoveg, ok):
    return [s for o, s, _ in G.talalatok('X-001', szoveg) if o == ok]


KI_ATLAG_TABLA = ('| **Megvizsgált versek összesen** | **1\u202f840** | 1.2. pont: valamennyi találat. |\n'
                  '| **A motívumhoz tartozik** | **56** | 49 igehely; közülük 6 több verset fog át. |\n')
KI_ATLAG_MONDAT = ('A vizsgált versek számát az 1.3. pont adja. A motívum minden helyére átlagosan %d vizsgált vers jut. '
                   'A leggyakoribb elutasítási ok: „x”.<!-- olvasói -->\n')

EREDET_SOR = ('**κατάρα (katara)** · eredete: Strong szerint: κατα, αρα · Thayer megjegyzést fűz hozzá, de abból az eredet '
              'nem olvasható ki biztosan. · Az LSJ nem ír az eredetéről.\n')


def eredet_lap(sor, bevezeto, szo='κατάρα (katara)'):
    return ('Honnan ered a szó?\n\n' + sor + '\n##### G2671 — ' + szo + ' · Thayer-szótár\n<!-- APPARATUS-KEZDET: G2671 -->\n'
            '**A szócikk nyelvi bevezetője.** ' + bevezeto + '\n')


FTART_MONDAT = ('**A motívum helyein:** 1Móz 3:17 → 1. a megművelt föld. A szótár nem idézi: Ez 12:19. Csak egy verstartomány '
                'részeként idézi, jelentésponthoz nem köthető: Sof 1:3.\n')
FTART_MEGJ = ('*ⓘ Megjegyzés: Sof 1:3: a BDB a helyet nem önállóan idézi, hanem a 4. szakaszban a Sof 1:2–3 verstartomány '
              'belsejében (a BDB-ben: „Zeph 1:2-3”); a lexikon a tartományt nem bontja versekre, ezért a hely nem BDB-példa.*\n')

LXX_FEJ = ('| Igehely (Károli) | Septuaginta-igehely | Héber kulcsszó | Görög megfelelő | Egyezés |\n|---|---|---|---|---|\n')
IGEHELY_SOR = ('| [Jóel 2:32](#ige-jóel-2-32) | az Úrnak nevét hívja segítségül — יִקְרָ֛א (jikrá); בְּשֵׁ֥ם (besém) | '
               'יִקְרָ֛א (jikrá): segítségül hívni · Qal 2.c | ígéret | Remez | H7121+H8034 |\n')

TARS_HAT = ('**חַטָּאת (chattát)**<sup class="strong" title="H2403">H2403</sup>: a Septuaginta 267 versében szerepel, és '
            'mindegyikben található számításba vett görög szó. A legerősebben társuló szavak: ἁμαρτία '
            '([hamartia](/szo/G0266)<sup class="strong" title="G0266 · bűn">G0266</sup>): 243 vers; ἁμαρτάνω '
            '([hamartanó](/szo/G0264)<sup class="strong" title="G0264 · vétkezni">G0264</sup>): 32 vers.\n')
TARS_ADAMA = ('**אֲדָמָה (adámá)**<sup class="strong" title="H0127">H0127</sup>: a Septuaginta 209 versében szerepel. A '
              'legerősebben társuló szavak: γῆ ([gé](/szo/G1093)<sup class="strong" title="G1093 · föld">G1093</sup>): 200 vers.\n')
LXX_CHATTAT = ('| חַטָּאת (chattát) — bűn<br>4:7 | חֶטְאָא (chet\'á) · 1/1 | *peccatum* · 1/1 | ἁμαρτάνω (hamartanó) · 1/1 | '
               'Septuaginta: a vizsgált verseken kívüli 266 versből 252 versben (95%) is ez a szó áll; (a) |\n')
LXX_ADAMA = ('| אֲדָמָה (adámá) — föld: talaj<br>3:17 | אַרְעָא (ar\'á) · 11/12 | *terra* · 11/12 | γῆ (gé) · 12/12 | '
             'Septuaginta: a vizsgált verseken kívüli 197 versből 188 versben (95%) is ez a szó áll; (a) |\n')

BDB_GYOK_SAJAT = '**אֲדָמָה (adámá)** · alapjelentés: föld, termőföld · gyök (√): דם vö. arab […] bekenni\n'
BDB_GYOK_MONDAT = ('**אֲדָמָה (adámá)** · eredete: Strong szerint: אָדֹם · A BDB szerint a gyöke: אדם · a szótárak ugyanazt a '
                   'szót adják meg\n')

HOGYAN_ROSSZ = ('**Hogyan idézd.** Demeter Tamás: *Logosz-lexikon*, „Segítségül hívni az Úr nevét” (ISTENTISZT-001), 1. '
                'kiadás, 2026.11.04, https://logoszlexikon.hu/ISTENTISZT-001/1. A lap adatai nyílt adatkészletként is elérhetők.\n')


class KiAtlag(unittest.TestCase):
    def test_pozitiv(self):
        t = KI_ATLAG_TABLA + KI_ATLAG_MONDAT % 36
        self.assertEqual(sorok_ok(t, 'KI-ATLAG'), [3])

    def test_negativ_helyes_atlag(self):
        self.assertEqual(sorok_ok(KI_ATLAG_TABLA + KI_ATLAG_MONDAT % 38, 'KI-ATLAG'), [])

    def test_negativ_nincs_mondat(self):
        self.assertEqual(sorok_ok(KI_ATLAG_TABLA + 'A leggyakoribb elutasítási ok: „x”.\n', 'KI-ATLAG'), [])

    def test_nem_ellenorizheto_atlag_talalat(self):
        self.assertEqual(sorok_ok(KI_ATLAG_MONDAT % 36, 'KI-ATLAG'), [1])


class EredetSzuro(unittest.TestCase):
    def test_pozitiv_kotoszavas_lista(self):
        t = eredet_lap(EREDET_SOR, 'κατάρας, ἡ (κατά és ἄρα, vö. német Verfluchung, Verwünschung (vö. κατά, III. 4)); a '
                                   'Septuaginta főként a קְלָלָה megfelelője;')
        self.assertEqual(sorok_ok(t, 'EREDET-SZURO'), [3])

    def test_negativ_nem_szolista_zarojel(self):
        sor = ('**ἄβυσσος (abüsszosz)** · eredete: Strong szerint: α, βυθος · Thayer megjegyzést fűz hozzá, de abból az '
               'eredet nem olvasható ki biztosan. · Az LSJ nem ír az eredetéről.\n')
        t = eredet_lap(sor, 'a klasszikus görögben melléknév (a ὁ βύσσος = βυθός szóból), feneketlen', 'ἄβυσσος (abüsszosz)')
        self.assertEqual(sorok_ok(t, 'EREDET-SZURO'), [])

    def test_negativ_nem_a_strong_szavai(self):
        t = eredet_lap(EREDET_SOR, 'κατάρας, ἡ (ἀρά és κατηρία, vö. német Verfluchung)')
        self.assertEqual(sorok_ok(t, 'EREDET-SZURO'), [])

    def test_negativ_vesszos_lista_nincs_kotoszo(self):
        t = eredet_lap(EREDET_SOR, 'κατάρας, ἡ (κατά, ἄρα, vö. német Verfluchung)')
        self.assertEqual(sorok_ok(t, 'EREDET-SZURO'), [])

    def test_negativ_nincs_thayer_fejezet(self):
        self.assertEqual(sorok_ok('Honnan ered a szó?\n\n' + EREDET_SOR, 'EREDET-SZURO'), [])


class FTart(unittest.TestCase):
    def test_pozitiv_mondat_es_megjegyzes(self):
        self.assertEqual(sorok_ok(FTART_MONDAT + '\n' + FTART_MEGJ, 'F-TART'), [1, 3])

    def test_pozitiv_istentiszt_alak(self):
        t = ('**A motívum helyein:** 1Kir 18:24 → Qal 2.c. Csak egy verstartomány részeként idézi, jelentésponthoz nem '
             'köthető: 1Kir 18:25.\n' + FTART_MEGJ.replace('Sof 1:3', '1Kir 18:25'))
        self.assertEqual(sorok_ok(t, 'F-TART'), [1, 2])

    def test_negativ_megjegyzes_onmagaban(self):
        self.assertEqual(sorok_ok(FTART_MEGJ, 'F-TART'), [])

    def test_pozitiv_pontosvesszos_lista(self):
        t = ('Csak egy verstartomány részeként idézi, jelentésponthoz nem köthető: Ez 2:1; Sof 1:3.\n'
             + FTART_MEGJ)
        self.assertEqual(sorok_ok(t, 'F-TART'), [1, 2])

    def test_pozitiv_rovid_alak_konyvnev_oroklessel(self):
        t = ('Csak egy verstartomány részeként idézi, jelentésponthoz nem köthető: 1Kir 18:25, 18:26.\n'
             + FTART_MEGJ.replace('Sof 1:3', '1Kir 18:26'))
        self.assertEqual(sorok_ok(t, 'F-TART'), [1, 2])

    def test_pozitiv_listajeles_megjegyzes(self):
        t = FTART_MONDAT + '- ' + FTART_MEGJ
        self.assertEqual(sorok_ok(t, 'F-TART'), [1, 2])

    def test_pozitiv_csak_versszamos_elem(self):
        t = ('Csak egy verstartomány részeként idézi, jelentésponthoz nem köthető: 1Kir 18:24, 26.\n'
             + FTART_MEGJ.replace('Sof 1:3', '1Kir 18:26'))
        self.assertEqual(sorok_ok(t, 'F-TART'), [1, 2])

    def test_negativ_rovid_alak_mas_konyvhoz_nem_parosul(self):
        # a „18:26” 1Kir 18:26, a Megjegyzés viszont Sof 18:26-ról szólna: nem a mondat verse, nincs második találat
        t = ('Csak egy verstartomány részeként idézi, jelentésponthoz nem köthető: 1Kir 18:25, 18:26.\n'
             + FTART_MEGJ.replace('Sof 1:3', 'Sof 18:26'))
        self.assertEqual(sorok_ok(t, 'F-TART'), [1])

    def test_negativ_lablec_es_megjegyzes_nelkuli_szoveg(self):
        t = ('- [8] A BDB a helyet csak az 1Kir 18:24–25 tartományban idézi, ezért nem példahely.<!-- eredeti: a BDB a helyet '
             'nem önállóan idézi, hanem a Qal 2.c szakaszban az 1Kir 18:24–25 verstartomány belsejében -->\n')
        self.assertEqual(sorok_ok(t, 'F-TART'), [])


class OshlBdb(unittest.TestCase):
    def test_pozitiv_ellentmondo_gyok(self):
        self.assertEqual(sorok_ok(BDB_GYOK_SAJAT + '\n' + BDB_GYOK_MONDAT, 'OSHL-BDB'), [3])

    def test_negativ_egyezo_gyok(self):
        t = ('**קָרָא (kárá)** · alapjelentés: hívni · gyök (√): קרא\n'
             '**קָרָא (kárá)** · eredete: Strong nem ír · A BDB szerint a gyöke: קרא\n')
        self.assertEqual(sorok_ok(t, 'OSHL-BDB'), [])

    def test_negativ_ismeretlen_mindket_helyen(self):
        t = ('**שֵׁם (sém)** · alapjelentés: név · gyök (√): ismeretlen\n'
             '**שֵׁם (sém)** · eredete: Strong szerint: שׂוּם · A BDB szerint a gyöke: ismeretlen\n')
        self.assertEqual(sorok_ok(t, 'OSHL-BDB'), [])

    def test_pozitiv_nem_heber_allitott_gyok_heber_bdb_gyok_mellett(self):
        t = (BDB_GYOK_SAJAT + BDB_GYOK_MONDAT.replace('אדם', 'ismeretlen'))
        self.assertEqual(sorok_ok(t, 'OSHL-BDB'), [2])

    def test_negativ_nincs_bdb_gyok_sor(self):
        self.assertEqual(sorok_ok(BDB_GYOK_MONDAT, 'OSHL-BDB'), [])


class LxxTocsalad(unittest.TestCase):
    def test_pozitiv_tocsalad_szam(self):
        self.assertEqual(sorok_ok(TARS_HAT + LXX_CHATTAT, 'LXX-TOCSALAD'), [2])

    def test_pozitiv_chamasz_alak(self):
        t = ('**חָמָס (chámász)**<sup class="strong" title="H2555">H2555</sup>: a Septuaginta 58 versében szerepel. A '
             'legerősebben társuló szavak: ἀσέβεια : 12 vers; ἀδικία ([adikia](/szo/G0093)<sup class="strong" '
             'title="G0093">G0093</sup>): 15 vers.\n'
             '| חָמָס (chámász) — erőszak<br>6:11, 6:13 | חֲטוֹף (chatóf) · 2/2 | *iniquitas* · 2/2 | ἀδικία (adikia) · 2/2 | '
             'Septuaginta: a vizsgált verseken kívüli 56 versből 26 versben (46%) is ez a szó áll; gyakori, de nem '
             'kizárólagos fordítás. |\n')
        self.assertEqual(sorok_ok(t, 'LXX-TOCSALAD'), [2])

    def test_negativ_szo_szerinti_szam_elfer(self):
        self.assertEqual(sorok_ok(TARS_ADAMA + LXX_ADAMA, 'LXX-TOCSALAD'), [])

    def test_negativ_nincs_4_6_adat(self):
        self.assertEqual(sorok_ok(LXX_CHATTAT, 'LXX-TOCSALAD'), [])

    def test_negativ_szocsalad_mondat(self):
        t = TARS_HAT + LXX_CHATTAT.replace('is ez a szó áll', 'is ez a szócsalád szerepel')
        self.assertEqual(sorok_ok(t, 'LXX-TOCSALAD'), [])


class LxxToken(unittest.TestCase):
    def test_pozitiv_masik_token_ugyanabbol_a_gyokbol(self):
        t = (IGEHELY_SOR + '\n' + LXX_FEJ +
             '| Jóel 2:32 | Jóel 3:5 | קֹרֵֽא (kóré) | ἐπικαλέσηται (epikaleszétai), szótári alakja ἐπικαλέω | egyező |\n')
        self.assertEqual(sorok_ok(t, 'LXX-TOKEN'), [5])

    def test_negativ_egyezo_token(self):
        t = (IGEHELY_SOR + '\n' + LXX_FEJ +
             '| Jóel 2:32 | Jóel 3:5 | יִקְרָא (jikrá) | ἐπικαλέσηται (epikaleszétai) | egyező |\n')
        self.assertEqual(sorok_ok(t, 'LXX-TOKEN'), [])

    def test_negativ_masik_szo_ugyanabban_a_versben(self):
        t = ('| [1Móz 3:17](#ige-1móz-3-17) | föld — הָֽאֲדָמָה֙ (háadámá) | A megművelt föld · 1 | kulcsvers | Peshat | H0127 |\n\n'
             + LXX_FEJ + '| 1Móz 3:17 | 1Móz 3:17 | אֲרוּרָ֤ה (arúrá) | ἐπικατάρατος (epikataratosz) | egyező |\n')
        self.assertEqual(sorok_ok(t, 'LXX-TOKEN'), [])

    def test_pozitiv_elotagos_token_is_ugyanaz_a_gyok(self):
        t = ('| [1Kir 18:24](#ige-1kir-18-24) | x — וַיִּקְרָא (vajjikrá) | y |\n\n' + LXX_FEJ +
             '| 1Kir 18:24 | 1Kir 18:24 | קֹרֵא (kóré) | ἐπικαλέσομαι | egyező |\n')
        self.assertEqual(sorok_ok(t, 'LXX-TOKEN'), [5])

    def test_pozitiv_lrm_jel_a_token_utan(self):
        t = (IGEHELY_SOR + '\n' + LXX_FEJ + '| Jóel 2:32 | Jóel 3:5 | קֹרֵֽא\u200e (kóré) | ἐπικαλέσηται | egyező |\n')
        self.assertEqual(sorok_ok(t, 'LXX-TOKEN'), [5])

    @staticmethod
    def _token_lap(igehely_token, lxx_token):
        return ('| [1Móz 1:1](#ige-1móz-1-1) | x — ' + igehely_token + ' | y |\n\n' + LXX_FEJ
                + '| 1Móz 1:1 | 1Móz 1:1 | ' + lxx_token + ' | g | egyező |\n')

    def test_pozitiv_vegzodeses_alakok_ugyanaz_a_gyok(self):
        for igeh, lxx in (('אָרוּר (árúr)', 'אֲרוּרָה (arúrá)'), ('אֲרוּרָה (arúrá)', 'אָרוּר (árúr)'),
                          ('קָרָא (kárá)', 'קְרָאתִי (kerátí)'), ('קְרָאתִי (kerátí)', 'קָרָא (kárá)'),
                          ('אָרוּר (árúr)', 'אָרוּרִים (árúrím)'), ('יִקְרָא (jikrá)', 'קֹרֵא (kóré)'),
                          ('וַיִּקְרָא (vajjikrá)', 'קֹרֵא (kóré)')):
            self.assertEqual(sorok_ok(self._token_lap(igeh, lxx), 'LXX-TOKEN'), [5], (igeh, lxx))

    def test_negativ_a_sin_nem_elotag(self):
        self.assertEqual(sorok_ok(self._token_lap('הַשָּׁמַיִם (hasámájim)', 'מַיִם (májim)'), 'LXX-TOKEN'), [])

    def test_negativ_ugyanaz_a_token_es_mas_gyok(self):
        for igeh, lxx in (('הָאָרֶץ (háárec)', 'אֲרוּרָה (arúrá)'), ('הָֽאֲדָמָה (háadámá)', 'אָדָם (ádám)'),
                          ('אָדָם (ádám)', 'הָֽאֲדָמָה (háadámá)'), ('חָמָס (chámász)', 'מַשְׁחִיתָם (maschítám)')):
            self.assertEqual(sorok_ok(self._token_lap(igeh, lxx), 'LXX-TOKEN'), [], (igeh, lxx))

    def test_negativ_adam_nem_adama(self):
        t = ('| [1Móz 3:17](#ige-1móz-3-17) | föld — הָֽאֲדָמָה֙ (háadámá) | A megművelt föld · 1 | kulcsvers | Peshat | H0127 |\n\n'
             + LXX_FEJ + '| 1Móz 3:17 | 1Móz 3:17 | אָדָם (ádám) | ἄνθρωπος | egyező |\n')
        self.assertEqual(sorok_ok(t, 'LXX-TOKEN'), [])

    def test_gyenge_gyokok_dokumentalt_alnegativ(self):
        # a modulfej „Álnegatív kockázat (gyenge gyökök)” sora: III-ה, I-נ, üreges gyök; ha ez változik, a modulfejet is frissíteni kell
        for igeh, lxx in (('וַיַּעַשׂ (vajjaas)', 'עָשָׂה (ásá)'), ('וַיִּתֵּן (vajjitten)', 'נָתַן (nátan)'),
                          ('וַיָּשֶׂם (vajjászem)', 'שׂוּם (szúm)')):
            t = ('| [1Móz 1:1](#ige-1) | x — ' + igeh + ' | y |\n\n' + LXX_FEJ + '| 1Móz 1:1 | 1Móz 1:1 | ' + lxx + ' | g | egyező |\n')
            self.assertEqual(sorok_ok(t, 'LXX-TOKEN'), [], igeh)

    def test_negativ_nincs_igehely_sor(self):
        t = LXX_FEJ + '| Jóel 2:32 | Jóel 3:5 | קֹרֵֽא (kóré) | ἐπικαλέσηται (epikaleszétai) | egyező |\n'
        self.assertEqual(sorok_ok(t, 'LXX-TOKEN'), [])


class NevDomain(unittest.TestCase):
    def test_pozitiv(self):
        self.assertEqual(sorok_ok('x\n' + HOGYAN_ROSSZ, 'NEV-DOMAIN'), [2])

    def test_pozitiv_valtozatok(self):
        for s in ('a Logosz Lexikon szerint', 'LOGOSZ-LEXIKON', 'https://logoszlexikon.hu/X-001/1', 'a Logosz-lexikont'):
            self.assertEqual(sorok_ok(s + '\n', 'NEV-DOMAIN'), [1], s)

    def test_negativ_helyes_nev(self):
        t = ('**Hogyan idézd.** Demeter Tamás: *Biblia-Lexikon*, „Segítségül hívni az Úr nevét” (ISTENTISZT-001), 1. kiadás, '
             '2026.11.04, https://biblialex.org/ISTENTISZT-001/1.\n')
        self.assertEqual(sorok_ok(t, 'NEV-DOMAIN'), [])

    def test_negativ_logosz_onmagaban_es_megjegyzes(self):
        t = 'Jn 1:1: a Logosz (λόγος) szó a lexikon más szócikkében szerepel.\n<!-- forrás: logoszlexikon.hu -->\n'
        self.assertEqual(sorok_ok(t, 'NEV-DOMAIN'), [])


    def test_szabaly_pozitiv(self):
        jo = ('**Hogyan idézd.** D: *Biblia-Lexikon*, „x” (X-001), 1. kiadás, https://biblialex.org/X-001/1. Adat: '
              'https://doi.org/10.5281/zenodo.1.\n')
        for sz in (jo.replace('*Biblia-Lexikon*', '*Bible Lexikon*'), jo.replace('*Biblia-Lexikon*', '*Bibliai Szótár*'),
                   jo.replace('https://biblialex.org/', 'https://example.org/'), jo.replace('biblialex.org', 'bibliaLex.hu'),
                   jo.replace('https://doi.org/', 'https://zenodo.org/'), 'lásd: szolex.com\n', '[x](http://www.biblialex.org/a)\n',
                   'írj: info@biblia-lexikon.hu\n'):
            self.assertEqual(sorok_ok(sz, 'NEV-DOMAIN'), [1], sz)
        self.assertEqual(sorok_ok('logoszlexikon.hu és Logosz-lexikon és szolex.com\n', 'NEV-DOMAIN'), [1])   # soronként egy

    def test_szabaly_negativ(self):
        for sz in ('**Hogyan idézd.** D: *Bible Lexicon*, „x”, https://biblialex.org/X-001, https://doi.org/10.1/x.\n',
                   '**Hogyan hivatkozz:** lásd a „Hogyan idézd” bekezdést.\n',
                   'a *lexikon* szó és https://en.wiktionary.org/wiki/lex, a TBESG_lexicon.tsv és lexikon.md fájl\n',
                   '*Bibliai Szótár*, https://example.org/ (nem a hivatkozási bekezdés)\n'):
            self.assertEqual(sorok_ok(sz, 'NEV-DOMAIN'), [], sz)


class Interfesz(unittest.TestCase):
    def test_ok_idk_es_alak(self):
        self.assertEqual(len(G.OK_IDK), 7)
        for ok, sor, idezet in G.talalatok('X-001', HOGYAN_ROSSZ):
            self.assertIn(ok, G.OK_IDK)
            self.assertIsInstance(sor, int)
            self.assertIsInstance(idezet, str)

    def test_sorszam_az_eredeti_sorszam_megjegyzes_utan_is(self):
        t = '<!-- a\nb\nc -->\n' + HOGYAN_ROSSZ
        self.assertEqual(sorok_ok(t, 'NEV-DOMAIN'), [4])

    def test_vizsgalista_idezeteinek_pozitiv_kornyezete(self):
        """A vizsgalista generátor-okainak idézetei egy szintetikus lapon: ugyanannyi ok-találat, mint amennyi a környezet."""
        t = (KI_ATLAG_TABLA + KI_ATLAG_MONDAT % 36 + eredet_lap(EREDET_SOR, 'κατάρας, ἡ (κατά és ἄρα, vö. német Verfluchung)')
             + FTART_MONDAT + FTART_MEGJ + BDB_GYOK_SAJAT + BDB_GYOK_MONDAT + TARS_HAT + LXX_CHATTAT + HOGYAN_ROSSZ)
        van = {o for o, _, _ in G.talalatok('X-001', t)}
        self.assertEqual(van, {'KI-ATLAG', 'EREDET-SZURO', 'F-TART', 'OSHL-BDB', 'LXX-TOCSALAD', 'NEV-DOMAIN'})


class Cli(unittest.TestCase):
    def test_proba_kilepesi_kod(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'lexikon'))
            with open(os.path.join(d, 'lexikon', 'HAMART-001_TUDOMANYOS.md'), 'w', encoding='utf-8') as f:
                f.write('x\n' + HOGYAN_ROSSZ)
            lista = os.path.join(d, 'lista.tsv')
            with open(lista, 'w', encoding='utf-8') as f:
                f.write('# megjegyzés\nok_id\tlap\tlelet\tsor_ki14\tidezet\nNEV-DOMAIN\tHAMART-001\tK1\t2\tx\n')
            self.assertEqual(main_csendben(['--elonezet', d, '--lap', 'HAMART-001', '--proba-ki15', lista]), 0)
            with open(lista, 'w', encoding='utf-8') as f:
                f.write('# megjegyzés\nok_id\tlap\tlelet\tsor_ki14\tidezet\nNEV-DOMAIN\tHAMART-001\tK1\t9\tx\n')
            self.assertEqual(main_csendben(['--elonezet', d, '--lap', 'HAMART-001', '--proba-ki15', lista]), 1)


@unittest.skipUnless(os.path.isfile(os.path.join(ELONEZET, 'lexikon', 'HAMART-001_TUDOMANYOS.md')),
                     'a KI14-lap nincs a gépen (%s)' % ELONEZET)
class ValodiLap(unittest.TestCase):
    def test_vizsgalista_minden_sora_megtalalt(self):
        self.assertEqual(main_csendben(['--elonezet', ELONEZET, '--proba-ki15', VIZSGALISTA]), 0)

    def test_vizsgalista_sorai_okonkent(self):
        hely = {}
        for lap in G.LAPOK:
            ut = os.path.join(ELONEZET, 'lexikon', '%s_TUDOMANYOS.md' % lap)
            if os.path.isfile(ut):
                with open(ut, encoding='utf-8') as f:
                    for ok, sor, _ in G.talalatok(lap, f.read()):
                        hely.setdefault((ok, lap), set()).add(sor)
        lista = G._vizsgalista(VIZSGALISTA)
        db = 0
        for r in lista:
            if r['ok_id'] not in G.OK_IDK:
                continue
            db += 1
            for s in r['sor_ki14'].split(','):
                self.assertIn(int(s), hely.get((r['ok_id'], r['lap']), set()), '%s %s %s' % (r['ok_id'], r['lap'], s))
        self.assertEqual(db, 12)


class OkKapcsolo(unittest.TestCase):
    """KI16.5 (a kapitány feltételei): az `--ok <ID>` csak szűr és összegez; az okonkénti összegek összege a modulösszeg;
    ismeretlen azonosítóra a hívás hibával (2) áll meg, nem 0-t ad."""

    @staticmethod
    def _fut(argv):
        import contextlib
        import io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = G.main(argv)
        return rc, out.getvalue(), err.getvalue()

    def test_ismeretlen_ok_hiba(self):
        rc, out, err = self._fut(['--elonezet', ELONEZET, '--ok', 'NEM-LETEZO-OK'])
        self.assertEqual(rc, 2)
        self.assertNotIn('OSSZES', out.replace('ÖSSZES', 'OSSZES'))
        self.assertIn('ismeretlen ok', err)

    def test_ok_es_proba_egyutt_tiltott(self):
        with self.assertRaises(SystemExit) as c:
            self._fut(['--elonezet', ELONEZET, '--ok', 'G.OK_IDK[0]', '--proba-ki15', VIZSGALISTA])
        self.assertEqual(c.exception.code, 2)

    def test_modul_okai_ismertek(self):
        # minden modulbeli ok elfogadott (a lap hianyaban is a kapcsolo-ellenorzes elobb fut, nem 2-es "ismeretlen")
        for ok in G.OK_IDK:
            rc, out, err = self._fut(['--elonezet', ELONEZET, '--ok', ok])
            self.assertNotIn('ismeretlen ok', err, ok)

    @unittest.skipUnless(os.path.isfile(os.path.join(ELONEZET, 'lexikon', 'HAMART-001_TUDOMANYOS.md')), 'a KI14-lap nincs a gépen (%s)' % ELONEZET)
    def test_okonkenti_osszegek_osszege_a_modulosszeg(self):
        _rc, ki, _e = self._fut(['--elonezet', ELONEZET])
        modulosszeg = [int(s.split('\t')[-1]) for s in ki.splitlines() if s.upper().startswith(('OSSZES', 'ÖSSZES'))][-1]
        egyes = 0
        for ok in G.OK_IDK:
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
        self.assertEqual(modulosszeg, 18)


if __name__ == '__main__':
    unittest.main(verbosity=1)
