"""A SECE-javítótábla (B82, `adat/sece_javitas.tsv`, SEMA 2.95; F241-D20): a `szotari.py` korábbi `_SECE_JAVITAS`
szótára adattáblában. A tesztek: (1) a repó táblájának minden adatsorát elfogadja a betöltő, a tábla ma üres (a G2671
javítása beolvadt az adatba: a nyers SECE-ben a javított alak áll); (2) a TSV sora hat a
B28 megfelelő-listájára (mini-repó: a sor nélkül a forrás alakja, vele a javított alak áll); (3) hibás sor esetén a
betöltő hangosan megáll (BemenetHiba); (4) a valódi repón a κατάρα (G2671) listája a javított alakot adja."""
import sys
import unittest

import kozos
from lapgen.bemenet import Bemenet
from lapgen.bemenet import szotari as szotari_be
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.szoveg import Strong

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

FEJLEC = ('strong', 'forras_alak', 'javitott_alak', 'indoklas', 'proveniencia')
FORRAS_ALAK, JAVITOTT = 'עָלָה', 'אָלָה'
JAVITO_SOR = ('G2671', FORRAS_ALAK, JAVITOTT, 'teszt-indoklás', 'manual')


def tabla(*sorok):
    return kozos.tsv('# teszt', FEJLEC, *sorok)


class Ertelmezes(unittest.TestCase):
    def test_a_repo_tablaja_ures_es_a_javitas_az_adatban_all(self):
        with open(kozos.GYOKER + '/adat/sece_javitas.tsv', encoding='utf-8') as f:
            szoveg = f.read()
        javitas = szotari_be.sece_javitas_ertelmez(szoveg)
        # a betöltő minden adatsort elfogad (a kulcs egyedi: ismétlődésnél a betöltő megállna)
        sorok = [r for r in szoveg.splitlines() if r.strip() and not r.startswith('#')][1:]
        self.assertEqual(len(javitas), len(sorok))
        # javító sor csendben nem kerülhet be (a javítás a forrásadatban áll); a kivétel (üres `javitott_alak`: az elem
        # kimarad a listából, DT-F241dnm #21) itt áll
        self.assertEqual([r for r in sorok if r.split('\t')[2]], [])
        # a beolvasztott G2671-javítás a nyers adatban áll, nem a betöltő cseréjéből jön
        with open(kozos.GYOKER + '/konkordancia/SECE_G_teljes.tsv', encoding='utf-8') as f:
            g2671 = [r.split('\t') for r in f.read().split('\n') if r.startswith('G2671\t')]
        self.assertEqual(len(g2671), 1)
        szocikk = g2671[0][-1]
        self.assertIn(' Hebrew: ', szocikk)
        self.assertIn(' Derivation:', szocikk)
        lista = [e.strip() for e in szocikk.split(' Hebrew: ', 1)[1].split(' Derivation:', 1)[0].split(',')]
        self.assertIn(JAVITOTT, lista)
        self.assertNotIn(FORRAS_ALAK, lista)

    def test_a_kodban_nincs_tobb_beegetett_szotar(self):
        self.assertFalse(hasattr(szotari_be, '_SECE_JAVITAS'))

    def test_jo_sor_es_proveniencia(self):
        sor = ('H0423', 'x', 'y', 'ok', 'scope=G2671 | forras=konkordancia/Macula_heber_Genezis.tsv | ts=2026-12-12')
        self.assertEqual(szotari_be.sece_javitas_ertelmez(tabla(JAVITO_SOR, sor)),
                         {('G2671', FORRAS_ALAK): JAVITOTT, ('H0423', 'x'): 'y'})

    def test_az_ures_javitott_alak_indokkal_kivetel(self):
        self.assertEqual(szotari_be.sece_javitas_ertelmez(tabla(('G2671', FORRAS_ALAK, '', 'ok', 'manual'))),
                         {('G2671', FORRAS_ALAK): ''})

    def test_a_crlf_sorveg_nem_hiba(self):
        self.assertEqual(szotari_be.sece_javitas_ertelmez(tabla(JAVITO_SOR).replace('\n', '\r\n')),
                         {('G2671', FORRAS_ALAK): JAVITOTT})

    def test_hibas_sorok_hangosan_allnak_meg(self):
        rossz = {
            'fejléc': kozos.tsv(('strong', 'forras_alak', 'javitott_alak', 'proveniencia'), JAVITO_SOR[:3] + ('manual',)),
            'nincs fejléc': '# csak megjegyzés\n',
            'mezőszám': tabla(JAVITO_SOR[:4]),
            'Strong': tabla(('G671',) + JAVITO_SOR[1:]),
            'Strong-előtag': tabla(('A2671',) + JAVITO_SOR[1:]),
            'üres forrásalak': tabla(('G2671', '', JAVITOTT, 'ok', 'manual')),
            'szóközös forrásalak': tabla(('G2671', ' ' + FORRAS_ALAK, JAVITOTT, 'ok', 'manual')),
            'üres javított alak indok nélkül': tabla(('G2671', FORRAS_ALAK, '', '', 'manual')),
            'azonos alak': tabla(('G2671', FORRAS_ALAK, FORRAS_ALAK, 'ok', 'manual')),
            'üres indoklás': tabla(('G2671', FORRAS_ALAK, JAVITOTT, ' ', 'manual')),
            'üres proveniencia': tabla(JAVITO_SOR[:4] + ('',)),
            'hibás proveniencia': tabla(JAVITO_SOR[:4] + ('ellenőrizve',)),
            'ismétlődő kulcs': tabla(JAVITO_SOR, JAVITO_SOR[:2] + ('más', 'ok', 'manual')),
        }
        for nev, szoveg in rossz.items():
            with self.subTest(nev):
                with self.assertRaises(BemenetHiba):
                    szotari_be.sece_javitas_ertelmez(szoveg)


def _minirepo(javito_sorok):
    """Mini-repó a B28 két kötetével (egy-egy szócikk), az üres B81-gyel és a megadott B82-sorokkal."""
    jegyzek = (
        ('B28', 'konkordancia/SECE_G.tsv ; konkordancia/SECE_H.tsv', 'sece', 'igen', '-', '-', 'aktiv', '-', '-', 'manual'),
        ('B81', 'adat/alsor.tsv', 'alsor', 'igen', '-', '-', 'aktiv', '-', '-', 'manual'),
        ('B82', 'adat/sece_javitas.tsv', 'javitas', 'igen', '-', '-', 'aktiv', '-', '-', 'manual'),
    )
    sece_fej = ('Strong_padded', 'Strong_eredeti', 'Teljes_szocikk')
    return kozos.alap_minirepo(jegyzek_sorok=jegyzek, tovabbi={
        'konkordancia/SECE_G.tsv': kozos.tsv(sece_fej, ('G2671', 'G2671', 'κατάρα (x) Hebrew: %s, קְלָלָה, %s Derivation: y'
                                                         % (FORRAS_ALAK, JAVITOTT))),
        'konkordancia/SECE_H.tsv': kozos.tsv(sece_fej, ('H0423', 'H423', 'אָלָה (x) Greek: ἀρά Derivation: y')),
        'adat/alsor.tsv': kozos.tsv(('gorog_strong', 'heber_strong', 'b15_entry_id', 'forras', 'indok')),
        'adat/sece_javitas.tsv': tabla(*javito_sorok),
    })


def _lista(b, kod):
    return [m.ertek for m in szotari_be.b28_sece(b).megfelelok(Strong(kod))]


class HatasAKimenetre(unittest.TestCase):
    def _b(self, javito_sorok):
        repo = _minirepo(javito_sorok)
        self.addCleanup(repo.torol)
        return Bemenet(repo.gyoker)

    def test_sor_nelkul_a_forras_alakja_all(self):
        self.assertEqual(_lista(self._b(()), 'G2671'), [FORRAS_ALAK, 'קְלָלָה', JAVITOTT])

    def test_a_tsv_sora_csereli_az_alakot_es_az_ismetles_kiesik(self):
        b = self._b((JAVITO_SOR,))
        self.assertEqual(_lista(b, 'G2671'), [JAVITOTT, 'קְלָלָה'])
        self.assertEqual(_lista(b, 'H0423'), ['ἀρά'])
        self.assertIn('B82', {o.b_id for o in b.olvasasi_naplo()})

    def test_az_ures_javitott_alak_kiveszi_az_elemet(self):
        self.assertEqual(_lista(self._b(((JAVITO_SOR[:2] + ('', 'ok', 'manual')),)), 'G2671'), ['קְלָלָה', JAVITOTT])

    def test_mas_strong_sora_nem_hat(self):
        self.assertEqual(_lista(self._b((('G2672',) + JAVITO_SOR[1:],)), 'G2671'),
                         [FORRAS_ALAK, 'קְלָלָה', JAVITOTT])

    def test_hibas_tablanal_a_b28_sem_epul(self):
        b = self._b((JAVITO_SOR[:4] + ('',),))
        with self.assertRaises(BemenetHiba):
            szotari_be.b28_sece(b)


ITELET_FEJLEC = ('strong', 'sece_alak', 'macula_alak', 'itelet', 'indoklas', 'proveniencia')
ITELET_SOR = ('G2671', 'קָבַב', 'קבב', 'nem_hiba', 'teszt-indoklás', 'manual')


def itelet_tabla(*sorok):
    return kozos.tsv('# teszt', ITELET_FEJLEC, *sorok)


class Itelet(unittest.TestCase):
    """A SECE betűcsere-ítéletei (`adat/sece_betucsere_itelet.tsv`, SEMA 2.96, DT-F241tma)."""

    def test_a_repo_tablaja_ertelmezheto(self):
        with open(kozos.GYOKER + '/adat/sece_betucsere_itelet.tsv', encoding='utf-8') as f:
            self.assertIsInstance(szotari_be.sece_itelet_ertelmez(f.read()), dict)

    def test_jo_sorok(self):
        masik = ('G2671', 'קָבַב', 'קרב', 'nem_eldontheto', 'ok',
                 'scope=G2671 | forras=konkordancia/Macula_heber_Genezis.tsv | ts=2026-12-12')
        self.assertEqual(szotari_be.sece_itelet_ertelmez(itelet_tabla(ITELET_SOR, masik)), {
            ('G2671', 'קָבַב', 'קבב'): ('nem_hiba', 'teszt-indoklás', 'manual'),
            ('G2671', 'קָבַב', 'קרב'): ('nem_eldontheto', 'ok', masik[5])})

    def test_hibas_sorok_hangosan_allnak_meg(self):
        rossz = {
            'fejléc': kozos.tsv(ITELET_FEJLEC[:5], ITELET_SOR[:5]),
            'nincs fejléc': '',
            'mezőszám': itelet_tabla(ITELET_SOR[:5]),
            'héber Strong': itelet_tabla(('H0423',) + ITELET_SOR[1:]),
            'ítélet': itelet_tabla(ITELET_SOR[:3] + ('hiba',) + ITELET_SOR[4:]),
            'üres SECE-alak': itelet_tabla(('G2671', '') + ITELET_SOR[2:]),
            'szóközös Macula-alak': itelet_tabla(ITELET_SOR[:2] + ('קבב ',) + ITELET_SOR[3:]),
            'üres indoklás': itelet_tabla(ITELET_SOR[:4] + ('', 'manual')),
            'hibás proveniencia': itelet_tabla(ITELET_SOR[:5] + ('',)),
            'ismétlődő kulcs': itelet_tabla(ITELET_SOR, ITELET_SOR[:3] + ('nem_eldontheto', 'x', 'manual')),
        }
        for nev, szoveg in rossz.items():
            with self.subTest(nev):
                with self.assertRaises(BemenetHiba):
                    szotari_be.sece_itelet_ertelmez(szoveg)


HOMONIM_FEJLEC = ('gorog_strong', 'heber_strong', 'b15_entry_id', 'itelet', 'indoklas', 'proveniencia')
HOMONIM_SOR = ('G1311', 'H2254', 'H2254B', 'nem_hiba', 'ok', 'manual')
PONTCIM_FEJLEC = ('strong', 'sorszam', 'bdb_id', 'utvonal', 'pontcim_alak', 'itelet', 'indoklas', 'proveniencia')
PONTCIM_SOR = ('H0001', '3', 'BDB17', '1.a', '1. a.', 'alak_szerkezeti', 'ok', 'manual')


class TovabbiItelettablak(unittest.TestCase):
    """A SECE homonim-alsor és a B17 pontcím ítélettáblája (SEMA 2.97, 2.98, DT-F241tmf)."""

    def test_a_repo_tablai_ertelmezhetok(self):
        for rel, fv in (('adat/sece_homonim_itelet.tsv', szotari_be.sece_homonim_itelet_ertelmez),
                        ('adat/pontcim_itelet.tsv', szotari_be.pontcim_itelet_ertelmez)):
            with self.subTest(rel):
                with open(kozos.GYOKER + '/' + rel, encoding='utf-8') as f:
                    self.assertIsInstance(fv(f.read()), dict)

    def test_jo_sorok(self):
        self.assertEqual(szotari_be.sece_homonim_itelet_ertelmez(kozos.tsv(HOMONIM_FEJLEC, HOMONIM_SOR)),
                         {('G1311', 'H2254', 'H2254B'): ('nem_hiba', 'ok', 'manual')})
        ures_bdb = ('H0002', '1', '', 'cim', '§', 'hiba', 'ok', 'manual')
        self.assertEqual(szotari_be.pontcim_itelet_ertelmez(kozos.tsv(PONTCIM_FEJLEC, PONTCIM_SOR, ures_bdb)), {
            ('H0001', '3'): ('BDB17', '1.a', '1. a.', 'alak_szerkezeti', 'ok', 'manual'),
            ('H0002', '1'): ('', 'cim', '§', 'hiba', 'ok', 'manual')})

    def test_hibas_homonim_sorok(self):
        h = HOMONIM_SOR
        rossz = {
            'fejléc': kozos.tsv(HOMONIM_FEJLEC[:5], h[:5]),
            'görög Strong': kozos.tsv(HOMONIM_FEJLEC, ('H1311',) + h[1:]),
            'héber Strong': kozos.tsv(HOMONIM_FEJLEC, h[:1] + ('G2254',) + h[2:]),
            'más alsor': kozos.tsv(HOMONIM_FEJLEC, h[:2] + ('H2256B',) + h[3:]),
            'ítélet': kozos.tsv(HOMONIM_FEJLEC, h[:3] + ('hiba',) + h[4:]),
            'üres indoklás': kozos.tsv(HOMONIM_FEJLEC, h[:4] + ('', 'manual')),
            'proveniencia': kozos.tsv(HOMONIM_FEJLEC, h[:5] + ('ellenőrizve',)),
            'ismétlődő kulcs': kozos.tsv(HOMONIM_FEJLEC, h, h[:3] + ('nem_eldontheto', 'x', 'manual')),
        }
        for nev, szoveg in rossz.items():
            with self.subTest(nev):
                with self.assertRaises(BemenetHiba):
                    szotari_be.sece_homonim_itelet_ertelmez(szoveg)

    def test_hibas_pontcim_sorok(self):
        p = PONTCIM_SOR
        rossz = {
            'fejléc': kozos.tsv(PONTCIM_FEJLEC[:7], p[:7]),
            'nincs fejléc': '# csak megjegyzés\n',
            'görög Strong': kozos.tsv(PONTCIM_FEJLEC, ('G0001',) + p[1:]),
            'sorszám': kozos.tsv(PONTCIM_FEJLEC, p[:1] + ('0',) + p[2:]),
            'bdb_id': kozos.tsv(PONTCIM_FEJLEC, p[:2] + ('17',) + p[3:]),
            'üres útvonal': kozos.tsv(PONTCIM_FEJLEC, p[:3] + ('',) + p[4:]),
            'üres alak': kozos.tsv(PONTCIM_FEJLEC, p[:4] + ('',) + p[5:]),
            'ítélet': kozos.tsv(PONTCIM_FEJLEC, p[:5] + ('nem_hiba',) + p[6:]),
            'üres indoklás': kozos.tsv(PONTCIM_FEJLEC, p[:6] + (' ', 'manual')),
            'proveniencia': kozos.tsv(PONTCIM_FEJLEC, p[:7] + ('',)),
            'ismétlődő kulcs': kozos.tsv(PONTCIM_FEJLEC, p, p[:5] + ('hiba', 'x', 'manual')),
        }
        for nev, szoveg in rossz.items():
            with self.subTest(nev):
                with self.assertRaises(BemenetHiba):
                    szotari_be.pontcim_itelet_ertelmez(szoveg)


class ValodiRepo(unittest.TestCase):
    def test_katara_listaja_a_javitott_alakot_adja(self):
        b = Bemenet(kozos.GYOKER)
        lista = _lista(b, 'G2671')
        self.assertIn(JAVITOTT, lista)
        self.assertNotIn(FORRAS_ALAK, lista)
        self.assertEqual(len(lista), len(set(lista)))


if __name__ == '__main__':
    unittest.main()
