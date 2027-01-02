"""A regresszió tesztjei (F218a brief 8.1): szakasz-diff, engedély-összevetés darabszámmal, bemenet-hash őr."""
import sys
import hashlib
import os
import shutil
import tempfile
import unittest

from kozos import MiniRepo, alap_minirepo, tsv
from lapgen import regresszio as R
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import ideiglenes_hely as IH  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

REFERENCIA = '\n'.join([
    '# Cím', '',
    '## 1. Első', '', 'első sor', 'második sor ts=2026-11-12', '',
    '## 2. Második', '', 'A sor', 'B sor', 'C sor', '',
]) + '\n'


def _sha(szoveg):
    return hashlib.sha256(szoveg.encode('utf-8')).hexdigest()


def _repo(engedelyek=(), referencia=REFERENCIA, bemenet='x\ty\n', rogzitett_bemenet=None):
    fajlok = {
        'lexikon/PROBA-001_TUDOMANYOS.md': referencia,
        'adat/be.tsv': bemenet,
        'naplok/F218_referencia.tsv': tsv(
            '# teszt', R.REFERENCIA_OSZLOPOK,
            ('referencia', '-', 'lexikon/PROBA-001_TUDOMANYOS.md', _sha(referencia), '%d' % len(referencia)),
            ('bemenet', 'B03', 'adat/be.tsv', _sha(rogzitett_bemenet if rogzitett_bemenet is not None else bemenet),
             '1')),
    }
    if engedelyek:
        fajlok['naplok/F218_elteres_engedely.tsv'] = tsv('# teszt', R.ENGEDELY_OSZLOPOK, *engedelyek)
    return MiniRepo(fajlok)


class Regresszio(unittest.TestCase):
    def setUp(self):
        self.uj = tempfile.mkdtemp(prefix='lapgen_uj_')
        self.repok = []

    def tearDown(self):
        IH.torol_fa(self.uj)
        for repo in self.repok:
            repo.torol()

    def _meres(self, uj_szoveg, **kw):
        teljes = kw.pop('teljes', False)
        hash_mod = kw.pop('hash_mod', R.MOD_KIADAS)
        naplo = kw.pop('naplo', (('B03', 'adat/be.tsv', _sha(kw.get('bemenet', 'x\ty\n'))),
                                  ('B13', '-', '')))
        repo = _repo(**kw)
        self.repok.append(repo)
        with open(os.path.join(self.uj, 'PROBA-001_TUDOMANYOS.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(uj_szoveg)
        naplo_ut = os.path.join(self.uj, R.NAPLO_FAJLNEV % 'PROBA-001')
        if naplo is not None:
            with open(naplo_ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(tsv(R.NAPLO_OSZLOPOK, *naplo))
        elif os.path.isfile(naplo_ut):
            os.remove(naplo_ut)
        return R.meres('PROBA-001', self.uj, gyoker=repo.gyoker, teljes=teljes, hash_mod=hash_mod)

    def test_szakaszol(self):
        szakaszok = R.szakaszol(REFERENCIA)
        self.assertEqual([c for c, _ in szakaszok], [R.ELOSZO, '1. Első', '2. Második'])
        self.assertEqual(szakaszok[2][1], ['## 2. Második', '', 'A sor', 'B sor', 'C sor', ''])

    def test_reszleges_lap_egyezo_szakasszal(self):
        """Részleges lap: a kész szakasz egyezik, a többi „nincs kész”, nem BUKÁS."""
        e = self._meres('## 2. Második\n\nA sor\nB sor\nC sor\n\n')
        self.assertFalse(e['bukas'])
        allapotok = {cim: allapot for cim, allapot, _d, _k in e['jelentesek']['TUDOMANYOS']}
        self.assertEqual(allapotok, {'1. Első': 'nincs kész', '2. Második': 'egyezik'})

    def test_teljes_modban_a_hianyzo_szakasz_bukas(self):
        e = self._meres('## 2. Második\n\nA sor\nB sor\nC sor\n\n', teljes=True)
        self.assertTrue(e['bukas'])

    def test_engedely_nelkuli_diff_bukas(self):
        e = self._meres('## 2. Második\n\nA sor\nB más\nC sor\n\n')
        self.assertTrue(e['bukas'])
        self.assertEqual(e['engedely_nelkul'], [('TUDOMANYOS', '2. Második', 'B sor', 'B más')])

    def test_sor_kotesu_engedely_darabszammal(self):
        """Minden diff-sor pontosan egy engedélysorhoz tartozik, és a darabszám egyezik az elvárttal."""
        eng = [('E1', 'TUDOMANYOS', '2. Második', 'HN-01', 'sor', R.sor_hash('B sor'), R.sor_hash('B más'), '1', 'ok')]
        e = self._meres('## 2. Második\n\nA sor\nB más\nC sor\n\n', engedelyek=eng)
        self.assertFalse(e['bukas'])
        self.assertEqual(e['hasznalat'], {'E1': 1})

    def test_fel_nem_hasznalt_engedely_bukas(self):
        """A fel nem használt engedélysor is BUKÁS (tényleges 0 ≠ elvárt 1)."""
        eng = [('E1', 'TUDOMANYOS', '2. Második', 'HN-01', 'sor', R.sor_hash('B sor'), R.sor_hash('B más'), '1', 'ok')]
        e = self._meres('## 2. Második\n\nA sor\nB sor\nC sor\n\n', engedelyek=eng)
        self.assertTrue(e['bukas'])
        self.assertEqual(e['engedely_hiba'], [('E1', 1, 0)])

    def test_tulhasznalt_engedely_bukas(self):
        """A túlhasznált engedélysor is BUKÁS: a minta két sorra illik, az elvárt darabszám egy."""
        eng = [('E1', 'TUDOMANYOS', '2. Második', 'T', 'minta', r' sor$', ' más', '1', 'ok')]
        e = self._meres('## 2. Második\n\nA más\nB más\nC sor\n\n', engedelyek=eng)
        self.assertTrue(e['bukas'])
        self.assertEqual(e['engedely_hiba'], [('E1', 1, 2)])

    def test_minta_kotes_csak_a_cserevel_egyezo_sorra_illik(self):
        eng = [('E1', 'TUDOMANYOS', '2. Második', 'T', 'minta', r'^B sor$', 'B más', '1', 'ok')]
        self.assertFalse(self._meres('## 2. Második\n\nA sor\nB más\nC sor\n\n', engedelyek=eng)['bukas'])
        self.assertTrue(self._meres('## 2. Második\n\nA sor\nB egészen más\nC sor\n\n', engedelyek=eng)['bukas'])

    def test_ket_engedelyre_illo_diff_bukas(self):
        """Ha egy diff-sor két engedélysorra is illik, nem tartozik pontosan egyhez: BUKÁS."""
        eng = [('E1', 'TUDOMANYOS', '2. Második', 'T', 'minta', r'^B sor$', 'B más', '1', 'ok'),
               ('E2', 'TUDOMANYOS', '*', 'T', 'sor', R.sor_hash('B sor'), R.sor_hash('B más'), '1', 'ok')]
        self.assertTrue(self._meres('## 2. Második\n\nA sor\nB más\nC sor\n\n', engedelyek=eng)['bukas'])

    def test_beszuras_es_torles_engedellyel(self):
        eng = [('E1', 'TUDOMANYOS', '2. Második', 'T', 'sor', '-', R.sor_hash('új sor'), '1', 'ok'),
               ('E2', 'TUDOMANYOS', '2. Második', 'T', 'sor', R.sor_hash('C sor'), '-', '1', 'ok')]
        e = self._meres('## 2. Második\n\nA sor\núj sor\nB sor\n\n', engedelyek=eng)
        self.assertEqual(sorted(e['hasznalat'].items()), [('E1', 1), ('E2', 1)])
        self.assertFalse(e['bukas'])

    def test_ok_kotes_egy_sor_egy_okra_darabszammal(self):
        """D19: egy szándékos eltérés okonként egy sorban: a törölt és a beszúrt sorok egy engedélyre, pontos számmal."""
        eng = [('O1', 'TUDOMANYOS', '2. Második', 'D19', 'ok', '*', '*', '3', 'D-teszt: a tábla helyett mondat')]
        e = self._meres('## 2. Második\n\nA sor\núj mondat\n\n', engedelyek=eng)
        self.assertFalse(e['bukas'])
        self.assertEqual(e['hasznalat'], {'O1': 3})

    def test_ok_kotes_a_nem_okhoz_kotott_elterest_jelzi(self):
        """Egy további, nem okhoz kötött eltérés a darabszámot elrontja: BUKÁS; más szakaszban engedély nélküli."""
        eng = [('O1', 'TUDOMANYOS', '2. Második', 'D19', 'ok', '*', '*', '3', 'D-teszt')]
        e = self._meres('## 2. Második\n\nA más\núj mondat\n\n', engedelyek=eng)
        self.assertTrue(e['bukas'])
        self.assertEqual(len(e['engedely_hiba']), 1)
        self.assertNotEqual(e['engedely_hiba'][0][2], 3)
        e = self._meres('## 1. Első\n\nelső sor\nmásik\n\n## 2. Második\n\nA sor\núj mondat\n\n',
                        engedelyek=eng)
        self.assertTrue(e['bukas'])

    def test_ok_kotes_oldalmintaja(self):
        """A `-` oldal hiányt kér, a reguláris kifejezés az oldal sorára illik."""
        eng = [('O1', 'TUDOMANYOS', '2. Második', 'D19', 'ok', r'^[BC] sor$', '-', '2', 'D-teszt: törlés')]
        self.assertFalse(self._meres('## 2. Második\n\nA sor\n\n', engedelyek=eng)['bukas'])
        self.assertTrue(self._meres('## 2. Második\n\nA sor\nB más\n\n', engedelyek=eng)['bukas'])

    def test_a_soronkenti_engedely_elobb_az_ok_utana(self):
        """Ha egy diff-sorra soronkénti és okonkénti engedély is illik, a soronkénti viszi; nem kettős illés."""
        eng = [('E1', 'TUDOMANYOS', '2. Második', 'T', 'sor', R.sor_hash('C sor'), '-', '1', 'ok'),
               ('O1', 'TUDOMANYOS', '2. Második', 'D19', 'ok', '*', '*', '2', 'D-teszt')]
        e = self._meres('## 2. Második\n\nA sor\nB más\n\n', engedelyek=eng)
        self.assertFalse(e['bukas'])
        self.assertEqual(sorted(e['hasznalat'].items()), [('E1', 1), ('O1', 2)])

    def test_a_meg_nem_kesz_szakasz_engedelye_nem_szamit(self):
        """Részleges lapnál a még el nem készült szakasz engedélysora nem BUKÁS."""
        eng = [('E9', 'TUDOMANYOS', '1. Első', 'T', 'sor', R.sor_hash('első sor'), R.sor_hash('x'), '1', 'ok')]
        self.assertFalse(self._meres('## 2. Második\n\nA sor\nB sor\nC sor\n\n', engedelyek=eng)['bukas'])

    def test_bemenet_hash_or(self):
        """A mérce bemenetének változása kimondott hibával megállítja a mérést."""
        with self.assertRaises(R.MerceHiba) as hiba:
            self._meres('## 2. Második\n\nA sor\nB sor\nC sor\n\n', rogzitett_bemenet='régi tartalom\n')
        self.assertIn('a mérce bemenete megváltozott: B03 adat/be.tsv', '%s' % hiba.exception)

    def test_naplo_or_ismeretlen_bemenet(self):
        """Ha az új generátor olyan fájlt olvasott, amely nincs a referencia-táblában, a mérés megáll; a nem
        fájl-bemenet (szabálymodul) sora nem számít."""
        jo = '## 2. Második\n\nA sor\nB sor\nC sor\n\n'
        self.assertFalse(self._meres(jo)['bukas'])
        with self.assertRaises(R.MerceHiba) as hiba:
            self._meres(jo, naplo=(('B03', 'adat/be.tsv', _sha('x\ty\n')), ('B67', 'adat/uj.tsv', _sha('z\n'))))
        self.assertIn('B67 adat/uj.tsv (nincs a referencia-táblában)', '%s' % hiba.exception)

    def test_naplo_or_mas_tartalom_es_hianyzo_naplo(self):
        """Más tartalommal olvasott bemenet és hiányzó olvasási napló is megállítja a mérést."""
        jo = '## 2. Második\n\nA sor\nB sor\nC sor\n\n'
        with self.assertRaises(R.MerceHiba) as hiba:
            self._meres(jo, naplo=(('B03', 'adat/be.tsv', _sha('más\n')),))
        self.assertIn('B03 adat/be.tsv (más tartalommal olvasva)', '%s' % hiba.exception)
        with self.assertRaises(R.MerceHiba) as hiba:
            self._meres(jo, naplo=None)
        self.assertIn('hiányzik az új generátor olvasási naplója', '%s' % hiba.exception)

    def test_hash_or_kivetel_b51(self):
        """N240: a B51 olvasási napló-sora nem vetődik össze (a lapon használt része a szakasz-diffben mérődik),
        a referencia-táblában álló B51-sor pedig kimondott hiba."""
        jo = '## 2. Második\n\nA sor\nB sor\nC sor\n\n'
        self.assertFalse(self._meres(jo, naplo=(('B03', 'adat/be.tsv', _sha('x\ty\n')),
                                                ('B51', 'DONTESEK.md', _sha('bármi\n'))))['bukas'])
        self.assertEqual(R.HASH_OR_KIVETEL, frozenset({'B51'}))
        repo = _repo()
        self.repok.append(repo)
        ut = os.path.join(repo.gyoker, *R.REFERENCIA_TSV.split('/'))
        with open(ut, 'a', encoding='utf-8', newline='') as f:
            f.write('bemenet\tB51\tDONTESEK.md\t%s\t1\n' % _sha('x\n'))
        with self.assertRaises(R.MerceHiba) as hiba:
            R.hash_or(repo.gyoker)
        self.assertIn('hash-őr kivétele', '%s' % hiba.exception)

    def test_a_naplo_fajlneve_egyezik_a_generatoreval(self):
        from lapgen import konfig
        self.assertEqual((R.NAPLO_FAJLNEV, R.NAPLO_OSZLOPOK), (konfig.NAPLO_FAJLNEV, konfig.NAPLO_OSZLOPOK))

    def test_hash_or_sorveg_fuggetlen(self):
        repo = _repo()
        self.repok.append(repo)
        ut = os.path.join(repo.gyoker, 'lexikon', 'PROBA-001_TUDOMANYOS.md')
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(REFERENCIA.replace('\n', '\r\n'))
        self.assertEqual(R.hash_or(repo.gyoker), 2)

    def test_hash_or_mod_a_kapcsolotablabol(self):
        """F0.76: a mód a központi kapcsolótáblából (adat/kapu_modok.tsv) jön; hiányzó tábla/sor: kiadási mód;
        ismeretlen mód érték hiba; a szünettábla megszűnt."""
        self.assertFalse(hasattr(R, 'SZUNET_TSV'))
        self.assertFalse(hasattr(R, 'HASH_OR_MOD'))
        repo = _repo(rogzitett_bemenet='régi tartalom\n')
        self.repok.append(repo)
        self.assertEqual(R.kapu_mod('hash_or', repo.gyoker), R.MOD_KIADAS)   # nincs tábla
        with self.assertRaises(R.MerceHiba):
            R.hash_or_reszletes(repo.gyoker)
        ut = os.path.join(repo.gyoker, *R.KAPU_MODOK_TSV.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)

        def tabla(*sorok):
            with open(ut, 'w', encoding='utf-8', newline='') as f:
                f.write(tsv('# teszt', R.KAPU_MODOK_OSZLOPOK, *sorok))

        tabla(('masik', 'figyelmeztet', 'x', 'x', '2026-11-24'))
        self.assertEqual(R.kapu_mod('hash_or', repo.gyoker), R.MOD_KIADAS)   # nincs sor
        tabla(('hash_or', 'figyelmeztet', 'x', 'x', '2026-11-24'))
        self.assertEqual(R.kapu_mod('hash_or', repo.gyoker), R.MOD_MUNKA)
        self.assertEqual(R.hash_or_reszletes(repo.gyoker)[0], 1)   # alap: a tábla (munka)
        tabla(('hash_or', 'bukik', 'x', 'x', '2026-11-24'))
        with self.assertRaises(R.MerceHiba):
            R.hash_or_reszletes(repo.gyoker)
        tabla(('hash_or', 'talan', 'x', 'x', '2026-11-24'))
        with self.assertRaises(R.MerceHiba) as hiba:
            R.kapu_mod('hash_or', repo.gyoker)
        self.assertIn('ismeretlen mód', '%s' % hiba.exception)
        with self.assertRaises(R.MerceHiba):
            R.hash_or_reszletes(repo.gyoker, 'ismeretlen')

    def test_a_valodi_kapcsolotabla_hash_or_sora(self):
        """A repó táblájában a hash_or sor áll, meddig és a szerkesztő szava kitöltve."""
        sorok = R.tsv_sorok(os.path.join(R.GYOKER, *R.KAPU_MODOK_TSV.split('/')), R.KAPU_MODOK_OSZLOPOK)
        sor = [x for x in sorok if x['kapcsolo'] == 'hash_or']
        self.assertEqual(len(sor), 1)
        self.assertTrue(sor[0]['meddig'].strip() and sor[0]['szerkeszto_szava'].strip() and sor[0]['datum'].strip())

    def test_hash_or_munka_mod_figyelmeztet(self):
        """Munka módban a megváltozott bemenet figyelmeztetés (nincs kivétel), kiadási módban BUKÁS."""
        repo = _repo(rogzitett_bemenet='régi tartalom\n')
        self.repok.append(repo)
        db, megvaltozott = R.hash_or_reszletes(repo.gyoker, R.MOD_MUNKA)
        self.assertEqual((db, [(b, u) for b, u, _ok in megvaltozott]), (1, [('B03', 'adat/be.tsv')]))
        self.assertEqual(R.hash_or(repo.gyoker, R.MOD_MUNKA), 1)
        with self.assertRaises(R.MerceHiba) as hiba:
            R.hash_or(repo.gyoker, R.MOD_KIADAS)
        self.assertIn('a mérce bemenete megváltozott: B03 adat/be.tsv', '%s' % hiba.exception)

    def test_hash_or_kiadasi_modban_a_hiany_es_a_b51_hiba(self):
        repo = _repo()
        self.repok.append(repo)
        os.remove(os.path.join(repo.gyoker, 'adat', 'be.tsv'))
        with self.assertRaises(R.MerceHiba):
            R.hash_or(repo.gyoker, R.MOD_KIADAS)

    def test_hash_or_kapu_kiadas_jelzes_a_diffben(self):
        """Ha a diff az adat/kiadasok.tsv-t írja, a hash-őr kiadási módban fut (a tábla munka módja ellenére)."""
        import contextlib
        import io
        from lapgen import hash_or_kapu as K
        repo = _repo(rogzitett_bemenet='régi tartalom\n')
        self.repok.append(repo)
        ut = os.path.join(repo.gyoker, *R.KAPU_MODOK_TSV.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(tsv('# teszt', R.KAPU_MODOK_OSZLOPOK, ('hash_or', 'figyelmeztet', 'x', 'x', '2026-11-24')))
        lista = os.path.join(self.uj, 'lista.txt')
        for tartalom, kod in (('adat/be.tsv\n', 0), ('adat/be.tsv\nadat/kiadasok.tsv\n', 1)):
            with open(lista, 'w', encoding='utf-8') as f:
                f.write(tartalom)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(K.main(['--valtozott-lista', lista], gyoker=repo.gyoker), kod)

    def test_hash_or_kiadas_jel_a_kifejezett_munka_modot_is_felulirja(self):
        import contextlib
        import io
        from lapgen import hash_or_kapu as K
        repo = _repo(rogzitett_bemenet='régi tartalom\n')
        self.repok.append(repo)
        lista = os.path.join(self.uj, 'lista.txt')
        with open(lista, 'w', encoding='utf-8') as f:
            f.write('adat/be.tsv\nadat/kiadasok.tsv\n')
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(K.main(['--valtozott-lista', lista, '--mod', 'munka'], gyoker=repo.gyoker), 1)

    def _kapu_futas(self, kapcsolo_mod, valtozott, **kw):
        """A hash-őr a hamis repón: a kapcsolótábla `hash_or` sora `kapcsolo_mod`; a lista `valtozott` (a be.tsv
        eltér a referenciától). Visszaadja: (kilépési kód, kimenet)."""
        import contextlib
        import io
        from lapgen import hash_or_kapu as K
        repo = _repo(rogzitett_bemenet='régi tartalom\n')
        self.repok.append(repo)
        ut = os.path.join(repo.gyoker, *R.KAPU_MODOK_TSV.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(tsv('# teszt', R.KAPU_MODOK_OSZLOPOK, ('hash_or', kapcsolo_mod, 'x', 'x', '2026-12-07')))
        lista = os.path.join(self.uj, 'lista.txt')
        with open(lista, 'w', encoding='utf-8') as f:
            f.write(''.join(u + '\n' for u in valtozott))
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki):
            kod = K.main(['--valtozott-lista', lista], gyoker=repo.gyoker)
        return kod, ki.getvalue()

    def test_hash_or_lapjavitas_a_kapcsolo_modjat_koveti(self):
        """F241-K14 (2): a lap_javitasok.tsv változása a kapcsolót követi: figyelmeztet → 0 figyelmeztetéssel;
        bukik → kiadási mód, HIBA. A kiadasok.tsv változása a figyelmeztet kapcsolónál is kiadási mód (HIBA)."""
        kod, ki = self._kapu_futas('figyelmeztet', ['adat/lap_javitasok.tsv'])
        self.assertEqual(kod, 0)
        self.assertIn('FIGYELMEZTETÉS', ki)
        kod, ki = self._kapu_futas('bukik', ['adat/lap_javitasok.tsv'])
        self.assertEqual(kod, 1)
        self.assertIn('HIBA', ki)
        kod, ki = self._kapu_futas('figyelmeztet', ['adat/kiadasok.tsv'])
        self.assertEqual(kod, 1)
        self.assertIn('HIBA', ki)

    def test_kapu_mod_ketszer_allo_kapcsolo_es_fejlec_nelkuli_tabla(self):
        repo = _repo()
        self.repok.append(repo)
        ut = os.path.join(repo.gyoker, *R.KAPU_MODOK_TSV.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        sor = ('hash_or', 'figyelmeztet', 'x', 'x', '2026-11-24')
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(tsv('# teszt', R.KAPU_MODOK_OSZLOPOK, sor, sor))
        with self.assertRaises(R.MerceHiba) as hiba:
            R.kapu_mod('hash_or', repo.gyoker)
        self.assertIn('kétszer áll', '%s' % hiba.exception)
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write('# csak megjegyzés\n')
        with self.assertRaises(R.MerceHiba) as hiba:
            R.kapu_mod('hash_or', repo.gyoker)
        self.assertIn('nincs fejlécsor', '%s' % hiba.exception)

    def test_hash_or_munka_modban_a_hiany_hiba(self):
        """A hiányzó bemenetfájl munka módban is hiba (nem hash-eltérés)."""
        repo = _repo()
        self.repok.append(repo)
        os.remove(os.path.join(repo.gyoker, 'adat', 'be.tsv'))
        with self.assertRaises(R.MerceHiba) as hiba:
            R.hash_or(repo.gyoker, R.MOD_MUNKA)
        self.assertIn('hiányzik', '%s' % hiba.exception)

    def _megszunt_repo(self, jegyzek='adat/uj.tsv', sorok=(('B17', 'adat/bdb_forras_javitas.tsv'), ('B17', 'adat/bdb_szakaszok.tsv')),
                       fajlok=('adat/bdb_szakaszok.tsv',), szoveg='a\n1\n'):
        """Hamis repó a KI23.9 állapotával: a referencia-tábla `sorok`-at ismeri, a fában csak a `fajlok` állnak."""
        tartalom = {ut: szoveg for ut in fajlok}
        tartalom[R.REFERENCIA_TSV] = tsv('# teszt', R.REFERENCIA_OSZLOPOK,
                                         *[('bemenet', b, ut, _sha(szoveg), '2') for b, ut in sorok])
        if jegyzek is not None:
            tartalom[R.JEGYZEK_TSV] = tsv('# teszt', ('id', 'utvonal', 'leiras'), ('B17', jegyzek, 'x'))
        repo = MiniRepo(tartalom)
        self.repok.append(repo)
        return repo.gyoker

    def test_hash_or_ismert_megszunes(self):
        """F241 KI23.9: a név szerint megadott, az utódjába olvadt bemenet hiánya munka módban figyelmeztetés (nem
        hallgatja el), kiadási módban HIBA; ha a fájl megvan, a hash-e ugyanúgy mérődik."""
        utod = 'adat/bdb_szakaszok.tsv'
        gy = self._megszunt_repo(jegyzek=utod)
        db, megvaltozott = R.hash_or_reszletes(gy, R.MOD_MUNKA)
        self.assertEqual((db, megvaltozott),
                         (1, [('B17', 'adat/bdb_forras_javitas.tsv', 'megszűnt, beolvadt: %s' % utod)]))
        with self.assertRaises(R.MerceHiba) as hiba:
            R.hash_or(gy, R.MOD_KIADAS)
        self.assertIn('megszűnt', '%s' % hiba.exception)
        mind = ('adat/bdb_forras_javitas.tsv', utod)
        self.assertEqual(R.hash_or_reszletes(self._megszunt_repo(jegyzek=' ; '.join(mind), fajlok=mind), R.MOD_MUNKA), (2, []))

    def test_hash_or_felig_megszunt_bemenet_hiba(self):
        """A megszűnés csak teljesen elfogadott: a jegyzék nem sorolja fel a fájlt, az utódnak sora és fájlja van."""
        javitas, utod = 'adat/bdb_forras_javitas.tsv', 'adat/bdb_szakaszok.tsv'
        esetek = {
            'a jegyzék még felsorolja': {'jegyzek': '%s ; %s' % (utod, javitas)},
            'a jegyzék az utódot nem ismeri': {'jegyzek': 'adat/mas.tsv'},
            'nincs jegyzék': {'jegyzek': None},
            'az utódnak nincs sora': {'jegyzek': utod, 'sorok': (('B17', javitas),)},
            'az utód fájlja hiányzik': {'jegyzek': utod, 'fajlok': ()},
            'más kód alatt': {'jegyzek': utod, 'sorok': (('B18', javitas), ('B17', utod))},
            'más tábla hiányzik': {'jegyzek': utod, 'sorok': (('B17', 'adat/mas.tsv'), ('B17', utod))},
        }
        for nev, kw in esetek.items():
            with self.subTest(nev), self.assertRaises(R.MerceHiba) as hiba:
                R.hash_or(self._megszunt_repo(**kw), R.MOD_MUNKA)
            self.assertIn('hiányzik', '%s' % hiba.exception)

    def test_hash_or_ures_utod_hiba(self):
        """Az utód csak adatsorral utód: a 0 bájtos, a csak fejléces és a csak üres sorokat tartalmazó fájl mellett a megszűnt
        tábla mindkét módban hiányzó bemenet (a referencia hash-e itt egyezik: egyedül az üresség buktat)."""
        utod = 'adat/bdb_szakaszok.tsv'
        esetek = {'0 bájt': '', 'csak fejléc': '# komment\na\tb\n', 'csak üres sorok': '\n \n\t\n',
                  'fejléc és üres sorok': 'a\tb\n\n\t\n# komment\n'}
        for nev, szoveg in esetek.items():
            for mod in (R.MOD_MUNKA, R.MOD_KIADAS):
                with self.subTest(nev, mod=mod):
                    with self.assertRaises(R.MerceHiba) as hiba:
                        R.hash_or(self._megszunt_repo(jegyzek=utod, szoveg=szoveg), mod)
                    self.assertIn('adat/bdb_forras_javitas.tsv (hiányzik)', '%s' % hiba.exception)

    def test_meres_munka_modban_a_hash_figyelmeztet_a_visszaesesi_kapu_bukik(self):
        """A visszaesés-kapu (a régi laphoz mért kategóriák) munka módban is megállít; a hash-eltérés csak
        figyelmeztetés a jelentésben."""
        jo = '## 2. Második\n\nA sor\nB sor\nC sor\n\n'
        regi = {'rogzitett_bemenet': 'régi tartalom\n', 'hash_mod': R.MOD_MUNKA}
        naplo = (('B03', 'adat/be.tsv', _sha('régi tartalom\n')), ('B13', '-', ''))
        eredmeny = self._meres(jo, naplo=naplo, **regi)
        self.assertFalse(eredmeny['bukas'])
        self.assertEqual([u for _b, u, _o in eredmeny['hash_figyelmeztetes']], ['adat/be.tsv'])
        self.assertIn('FIGYELMEZTETÉS (munka mód', R.jelentes_szoveg(eredmeny))
        rossz = self._meres('## 2. Második\n\nA sor\nÚJ sor\nC sor\n\n', naplo=naplo, **regi)
        self.assertTrue(rossz['bukas'])

    def test_hash_or_kapu_cli_modok(self):
        """A hash-őr CLI: munka módban eltérés → figyelmeztetés, 0; kiadási módban → HIBA, 1 (lista nélkül is fut)."""
        import contextlib
        import io
        from lapgen import hash_or_kapu as K
        repo = _repo(rogzitett_bemenet='régi tartalom\n')
        self.repok.append(repo)
        lista = os.path.join(self.uj, 'lista.txt')
        with open(lista, 'w', encoding='utf-8') as f:
            f.write('adat/be.tsv\n')

        def fut(*arg):
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki):
                kod = K.main(list(arg), gyoker=repo.gyoker)
            return kod, ki.getvalue()

        kod, ki = fut('--valtozott-lista', lista, '--mod', 'munka')
        self.assertEqual(kod, 0)
        self.assertIn('FIGYELMEZTETÉS', ki)
        self.assertIn('adat/be.tsv', ki)
        kod, ki = fut('--valtozott-lista', lista, '--mod', 'kiadas')
        self.assertEqual(kod, 1)
        self.assertIn('HIBA', ki)
        kod, _ki = fut('--mod', 'kiadas')
        self.assertEqual(kod, 1)
        kod, ki = fut('--valtozott-lista', lista)   # alap: a tábla (itt nincs tábla: kiadási mód)
        self.assertEqual(kod, 1)


if __name__ == '__main__':
    unittest.main(verbosity=1)


class HashOrKapu(unittest.TestCase):
    """A mérce hash-őre a push előtti kapuban és a CI-ben (a 6. ellenőrzés E1 tétele; az újraellenőrzés U3 tétele):
    csak a lapgenerátort vagy a mércéjét érintő változásra fut."""

    def test_erintett_utvonalak(self):
        from lapgen import hash_or_kapu as H
        self.assertEqual(H.erintett(['DONTESEK.md', 'eszkozok/lexikon_general.py', 'naplok/F218_jelentes.md']), [])
        self.assertEqual(H.erintett(['eszkozok\\lapgen\\fo.py','adat/lapgen_sablonok.tsv',
                                     'naplok/F218_referencia.tsv', 'naplok/F218_jelentes.md']),
                         ['eszkozok/lapgen/fo.py', 'adat/lapgen_sablonok.tsv', 'naplok/F218_referencia.tsv'])

    def test_referencia_bemenet_erinti(self):
        from lapgen import hash_or_kapu as H
        ref = H.referencia_utvonalak()
        for u in ('adat/bdb_vers_jelentes.tsv', 'adat/licencek.tsv', 'lexikon/HAMART-001_TUDOMANYOS.md'):
            self.assertIn(u, ref)
            self.assertEqual(H.erintett([u]), [u])

    def test_bdb_adat_elavult_merce_bukik(self):
        # a #878/#904 esete: csak BDB-adatot módosító PR, a mércét nem frissíti → kiadási módban a hash-őr HIBA (1); munka módban figyelmeztetés (0)
        from lapgen import hash_or_kapu as H
        d = tempfile.mkdtemp()
        try:
            gy = os.path.join(d, 'gyoker')
            for rel in ('naplok/F218_referencia.tsv', 'adat/bdb_vers_jelentes.tsv'):
                cel = os.path.join(gy, *rel.split('/'))
                os.makedirs(os.path.dirname(cel), exist_ok=True)
            with open(os.path.join(gy, 'adat', 'bdb_vers_jelentes.tsv'), 'wb') as f:
                f.write(b'valtozott\n')
            with open(os.path.join(gy, 'naplok', 'F218_referencia.tsv'), 'w', encoding='utf-8', newline='') as f:
                f.write('\t'.join(('tipus', 'b_id', 'utvonal', 'sha256', 'meret')) + '\n')
                f.write('\t'.join(('bemenet', 'B19', 'adat/bdb_vers_jelentes.tsv', '0' * 64, '1')) + '\n')
            lista = os.path.join(d, 'lista.txt')
            with open(lista, 'w', encoding='utf-8') as f:
                f.write('adat/bdb_vers_jelentes.tsv\n')
            self.assertEqual(H.main(['--valtozott-lista', lista, '--mod', 'kiadas'], gyoker=gy), 1)
            self.assertEqual(H.main(['--valtozott-lista', lista, '--mod', 'munka'], gyoker=gy), 0)
        finally:
            shutil.rmtree(d)

    # --- F241-K14 kiegészítés (az integrátor, 2026-12-07): a kiadasok.tsv csak új kiadás-kulcsnál feltétlen kiadási jel
    ALAP_KIADASOK = ('id\tkiadas\tdatum\tvaltozas\n'
                     'A-001\t1\t2026.11.04\tRégi szöveg\n'
                     'B-001\t1\t2026.11.05\tMásik\n')

    def _kiadasok_futas(self, kapcsolo_mod, mai, alap):
        """A hash-őr a hamis repón, a változott lista: adat/kiadasok.tsv. `mai`: a mai fájl szövege; `alap`: az alap-változat
        szövege (None: nem olvasható). Visszaadja: (kilépési kód, kimenet)."""
        import contextlib
        import io
        from unittest import mock
        from lapgen import hash_or_kapu as K
        repo = _repo(rogzitett_bemenet='régi tartalom\n')
        d = tempfile.mkdtemp()
        try:
            ut = os.path.join(repo.gyoker, *R.KAPU_MODOK_TSV.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'w', encoding='utf-8', newline='') as f:
                f.write(tsv('# teszt', R.KAPU_MODOK_OSZLOPOK, ('hash_or', kapcsolo_mod, 'x', 'x', '2026-12-07')))
            with open(os.path.join(repo.gyoker, 'adat', 'kiadasok.tsv'), 'w', encoding='utf-8', newline='') as f:
                f.write(mai)
            lista = os.path.join(d, 'lista.txt')
            with open(lista, 'w', encoding='utf-8') as f:
                f.write('adat/kiadasok.tsv\n')
            ki = io.StringIO()
            with mock.patch.object(K, 'alap_kiadasok_szoveg', return_value=alap), contextlib.redirect_stdout(ki):
                kod = K.main(['--valtozott-lista', lista], gyoker=repo.gyoker)
            return kod, ki.getvalue()
        finally:
            repo.torol()
            IH.torol_fa(d)

    def test_uj_kiadas_kulcsok(self):
        from lapgen import hash_or_kapu as K
        alap = self.ALAP_KIADASOK
        self.assertEqual(K.uj_kiadas_kulcsok(alap, alap + 'A-001\t2\t2026.12.01\tÚj\n'), {('A-001', '2')})
        self.assertEqual(K.uj_kiadas_kulcsok(alap, alap.replace('Régi szöveg', 'Javított szöveg')), set())
        self.assertEqual(K.uj_kiadas_kulcsok(alap, 'id\tkiadas\tdatum\tvaltozas\nA-001\t1\tx\ty\n'), set())
        self.assertEqual(K.uj_kiadas_kulcsok('# megjegyzés\n' + alap, '# más megjegyzés\n' + alap + '\n'), set())

    def test_kiadasok_uj_kulcs_feltetlen_kiadasi_mod(self):
        mai = self.ALAP_KIADASOK + 'B-001\t2\t2026.12.01\tÚj kiadás\n'
        kod, ki = self._kiadasok_futas('figyelmeztet', mai, self.ALAP_KIADASOK)
        self.assertEqual(kod, 1)
        self.assertIn('HIBA', ki)

    def test_kiadasok_meglevo_sor_javitasa_a_kapcsolot_koveti(self):
        mai = self.ALAP_KIADASOK.replace('Régi szöveg', 'Javított szöveg')
        kod, ki = self._kiadasok_futas('figyelmeztet', mai, self.ALAP_KIADASOK)
        self.assertEqual(kod, 0)
        self.assertIn('FIGYELMEZTETÉS', ki)
        kod, ki = self._kiadasok_futas('bukik', mai, self.ALAP_KIADASOK)
        self.assertEqual(kod, 1)
        self.assertIn('HIBA', ki)
        # sor törlése sem új kiadás
        kod, _ = self._kiadasok_futas('figyelmeztet', 'id\tkiadas\tdatum\tvaltozas\nA-001\t1\tx\ty\n', self.ALAP_KIADASOK)
        self.assertEqual(kod, 0)

    def test_kiadasok_olvashatatlan_alap_konzervativ(self):
        mai = self.ALAP_KIADASOK.replace('Régi szöveg', 'Javított szöveg')
        kod, ki = self._kiadasok_futas('figyelmeztet', mai, None)
        self.assertEqual(kod, 1)
        self.assertIn('HIBA', ki)

    def test_nem_erinto_lista_nem_fut(self):
        from lapgen import hash_or_kapu as H
        d = tempfile.mkdtemp()
        try:
            lista = os.path.join(d, 'lista.txt')
            with open(lista, 'w', encoding='utf-8') as f:
                f.write('DONTESEK.md\n')
            self.assertEqual(H.main(['--valtozott-lista', lista]), 0)
        finally:
            shutil.rmtree(d)


class SzamlaloMondatok(unittest.TestCase):
    """A számlálók a lap mai mondatait olvassák (Z16): az 5. szakasz összegsora (a nullás tag elmarad, a hiányzó tag
    0; a függőben és a számozás miatti eset külön mondat), az 1.3 tábla (a „Döntésre vár” sor hiánya 0)."""

    def test_az_osszegsor_tagjai(self):
        import kozos
        szoveg = ('*Összesen: 13 egyező, 2 azonos szócsaládba tartozó és 1 görög megfelelő nélküli eset. '
                  'A megfelelő 3 esetben nincs megállapítva.*')
        ertek = R._lxx_osszesites(kozos.GYOKER, szoveg)
        self.assertEqual(ertek, {'egyező': 13, 'ugyanaz a szócsalád': 2, 'eltérő': 0, 'pár nélkül': 0,
                                 'LXX-minusz': 1, 'függőben': 3, 'számozás miatt': 0,
                                 'szó nélküli vers': 0})   # a kulcs a DT-F241dnm #11 (f4aae9886) óta

    def test_a_par_nelkuli_tag_vesszovel_es_az_osszevont_mondat(self):
        """#90/#92/#93: a pár nélküli tag a keret végén (vesszővel), a két külön eset egy mondatban."""
        import kozos
        szoveg = ('*Összesen: 7 egyező, 6 azonos szócsaládba tartozó és 1 eltérő eset, továbbá 20 eset, ahol a görög '
                  'szó nem tartozik az itt vizsgált újszövetségi szavak közé. A megfelelő 13 esetben nincs megállapítva, 1 '
                  'esetben pedig a versszámozás eltérése miatt nincs párosítás.*')
        self.assertEqual(R._lxx_osszesites(kozos.GYOKER, szoveg),
                         {'egyező': 7, 'ugyanaz a szócsalád': 6, 'eltérő': 1, 'pár nélkül': 20, 'LXX-minusz': 0,
                          'függőben': 13, 'számozás miatt': 1, 'szó nélküli vers': 0})   # DT-F241dnm, #11
        csak = ('*Összesen: 2 eset, ahol a görög szó nem tartozik az itt vizsgált újszövetségi szavak közé. A versszámozás '
                'eltérése miatt 4 esetben nincs párosítás.*')
        self.assertEqual(R._lxx_osszesites(kozos.GYOKER, csak),
                         {'egyező': 0, 'ugyanaz a szócsalád': 0, 'eltérő': 0, 'pár nélkül': 2, 'LXX-minusz': 0,
                          'függőben': 0, 'számozás miatt': 4, 'szó nélküli vers': 0})

    def test_a_szo_nelkuli_versek_szama(self):
        """DT-F241dnm, #11 (f4aae9886), DT-F241dno: a motívum héber szavai nélküli versek külön mondata is olvasott; a
        HAMART-001 összegsora szó szerint."""
        import kozos
        szoveg = ('*Összesen: 7 egyező, 6 azonos szócsaládba tartozó és 1 eltérő eset, továbbá 21 eset, ahol a görög szó '
                  'nem tartozik az itt vizsgált újszövetségi szavak közé. A megfelelő 9 esetben nincs megállapítva, 1 esetben '
                  'pedig a versszámozás eltérése miatt nincs párosítás. Van 3 vers, amelyben a motívum héber szavai közül '
                  'egyik sem áll.*')
        self.assertEqual(R._lxx_osszesites(kozos.GYOKER, szoveg),
                         {'egyező': 7, 'ugyanaz a szócsalád': 6, 'eltérő': 1, 'pár nélkül': 21, 'LXX-minusz': 0,
                          'függőben': 9, 'számozás miatt': 1, 'szó nélküli vers': 3})

    def test_ismeretlen_tag_megall(self):
        import kozos
        with self.assertRaises(ValueError):
            R._lxx_osszesites(kozos.GYOKER, '*Összesen: 4 egyező és 2 ismeretlen fajtájú eset.*')

    def test_nincs_osszegsor(self):
        import kozos
        self.assertIsNone(R._lxx_osszesites(kozos.GYOKER, 'A motívum ószövetségi helyei 3 versre terjednek.'))

    def test_a_dontesi_ut_tablaja(self):
        import kozos
        szoveg = ('| **Megvizsgált versek összesen** | **1\u00a0840** | x |\n| **Csoportosan kizárva** | **1542** | x |\n'
                  '| **Egyenként elbírálva és elutasítva** | **242** | x |\n| **A motívumhoz tartozik** | **56** | x |\n')
        self.assertEqual(R._dontesi_ut_tabla(kozos.GYOKER, szoveg),
                         {'megvizsgált': 1840, 'csoport': 1542, 'egyen': 242, 'bent': 56, 'nyitva': 0})
        self.assertIsNone(R._dontesi_ut_tabla(kozos.GYOKER, szoveg.split('\n', 1)[1]))


class Szamlalok(unittest.TestCase):
    """A brief 8.2/1 független számlálói (S9b; a 10. ellenőrzés 4. tétele): a lapon kimondott számok és a regresszió
    saját számlálása az adattáblákból, mindkét mintalapon."""

    @classmethod
    def setUpClass(cls):
        import datetime
        import kozos
        from lapgen import fo
        from lapgen.megjelenites.md.iro import lap_szoveg
        from lapgen.szoveg import MotivumId
        cls.konyvtar = tempfile.mkdtemp()
        for azonosito in kozos.MINTALAPOK:
            eredmeny = kozos.lap_keszit(azonosito, datetime.date(2026, 11, 13))
            with open(os.path.join(cls.konyvtar, '%s_TUDOMANYOS.md' % azonosito), 'w', encoding='utf-8',
                      newline='\n') as f:
                f.write(lap_szoveg(eredmeny.nezetek['TUDOMANYOS']))
        cls.gyoker = kozos.GYOKER
        cls.mintalapok = kozos.MINTALAPOK

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.konyvtar)

    def test_a_kuszob_egyezik_a_generatoreval(self):
        from lapgen import konfig
        self.assertEqual(R.TSK_KUSZOB, konfig.TSK_SZAVAZAT_KUSZOB)

    def test_mindket_lapon_egyeznek(self):
        """Minden kimondott szám egyezik a független számlálással; a Döntési út, a KH és az LXX számai mindkét
        lapon állnak, az ISTENTISZT-001-en a szópár-lánc is."""
        for azonosito in self.mintalapok:
            sorok = R.szamlalok(azonosito, self.konyvtar, self.gyoker)
            _szoveg, hiba = R.szamlalo_jelentes(sorok, azonosito)
            self.assertFalse(hiba, '%s: %s' % (azonosito, _szoveg))
            meglevo = {nev for nev, lapon, _s in sorok if lapon is not None}
            for nev in ('megvizsgált versek (1.)', 'KH: utalások összesen (6.)', 'ószövetségi versek (5.)',
                        'LXX: az összesítés összege (5.)', 'LXX: egyező versek (5.)', 'LXX: LXX-minusz (5.)'):
                self.assertIn(nev, meglevo, azonosito)
        self.assertIn('a szópár igéje a héber szövegben (9.)',
                      {nev for nev, lapon, _s in R.szamlalok('ISTENTISZT-001', self.konyvtar, self.gyoker)
                       if lapon is not None})

    def test_nincs_ismert_elteres(self):
        """N238: az LXX-összesítés független számlálója; az egyetlen ismert eltérés (N196) szerkesztői döntéssel
        (2026-11-23, részenként) megszűnt: az eltérés minden motívumnál BUKÁS."""
        self.assertEqual(R.ISMERT_ELTERES, {})
        nev = 'LXX: egyező versek (5.)'
        self.assertTrue(R.szamlalo_jelentes([(nev, 12, 13)], 'ISTENTISZT-001')[1])
        self.assertFalse(R.szamlalo_jelentes([(nev, 13, 13)], 'ISTENTISZT-001')[1])

    def test_az_elrontott_szamot_kimutatja(self):
        ut = os.path.join(self.konyvtar, 'ISTENTISZT-001_TUDOMANYOS.md')
        with open(ut, encoding='utf-8') as f:
            eredeti = f.read()
        try:
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(eredeti.replace('versre terjednek', 'versre terjednek', 1).replace(
                    'A motívum ószövetségi helyei 16 versre', 'A motívum ószövetségi helyei 17 versre', 1))
            _szoveg, hiba = R.szamlalo_jelentes(R.szamlalok('ISTENTISZT-001', self.konyvtar, self.gyoker))
            self.assertTrue(hiba)
        finally:
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(eredeti)


# --- F241-K57: a kétsémás engedélyfájl és az újraalapozás ---------------------------------------------------------

HIBAOK_FEJ = ('ok_id', 'leiras', 'lanc_pont', 'szamlalo', 'elotte', 'utana', 'allapot', 'proveniencia')


B83_SOR = ('B83', 'adat/hibaokok.tsv', 'hibaokok', 'igen', '-', '-', 'aktiv', '-', '-', 'manual')


def _hibaokok(*okok):
    return tsv('# teszt', HIBAOK_FEJ, *[(o, 'l', 'generator', 'python x.py', '1', '0', 'nyitott', 'manual')
                                         for o in okok])


class EngedelyUjSema(unittest.TestCase):
    def setUp(self):
        self.repok = []

    def tearDown(self):
        for repo in self.repok:
            repo.torol()

    def _betolt(self, *sorok, okok=('OK-A',), hibaok=True, jegyzek=True):
        """`hibaok`: a tábla fájlja van-e; `jegyzek`: a mini-jegyzékben áll-e a B83 sor."""
        fajlok = {'naplok/F218_elteres_engedely.tsv': tsv('# teszt', R.ENGEDELY_OSZLOPOK_UJ, *sorok)}
        if hibaok:
            fajlok['adat/hibaokok.tsv'] = _hibaokok(*okok)
        repo = alap_minirepo(tovabbi=fajlok, jegyzek_sorok=[B83_SOR] if jegyzek else ())
        self.repok.append(repo)
        return R.engedelyek_betolt(repo.gyoker)

    def test_ures_uj_sema(self):
        self.assertEqual(self._betolt(hibaok=False), [])

    def test_okhoz_kotott_sor(self):
        e = self._betolt(('E1', 'TUDOMANYOS', '*', 'OK-A', 'ok', '*', '*', '2', 'D26', 'manual'))
        self.assertEqual((e[0]['ok'], e[0]['elvart_db'], e[0]['kotes']), ('OK-A', 2, 'ok'))

    def test_ismeretlen_ok_id(self):
        with self.assertRaises(R.MerceHiba) as k:
            self._betolt(('E1', 'TUDOMANYOS', '*', 'OK-X', 'ok', '*', '*', '1', 'D26', 'manual'))
        self.assertIn('ismeretlen ok_id', str(k.exception))

    def test_sor_kotes_hiba(self):
        with self.assertRaises(R.MerceHiba) as k:
            self._betolt(('E1', 'TUDOMANYOS', '*', 'OK-A', 'sor', 'aaaa', 'bbbb', '1', 'D26', 'manual'))
        self.assertIn('kötés', str(k.exception))

    def test_hianyzo_hibaok_tabla(self):
        with self.assertRaises(R.MerceHiba) as k:
            self._betolt(('E1', 'TUDOMANYOS', '*', 'OK-A', 'ok', '*', '*', '1', 'D26', 'manual'), hibaok=False)
        self.assertIn('hiányzó bemeneti fájl', str(k.exception))

    def test_hianyzo_b83_jegyzeksor(self):
        """A tábla megvan, de a jegyzékben nincs B83 sor: MerceHiba (nem BemenetHiba)."""
        with self.assertRaises(R.MerceHiba) as k:
            self._betolt(('E1', 'TUDOMANYOS', '*', 'OK-A', 'ok', '*', '*', '1', 'D26', 'manual'), jegyzek=False)
        self.assertIn('B83', str(k.exception))
        self.assertIn('ismeretlen bemenet-azonosító', str(k.exception))
        with self.assertRaises(R.MerceHiba):
            R.hibaok_tabla(self.repok[-1].gyoker)

    def test_hibaok_tabla_a_jegyzekbol(self):
        repo = alap_minirepo(jegyzek_sorok=[B83_SOR])
        self.repok.append(repo)
        self.assertEqual(R.hibaok_tabla(repo.gyoker), 'adat/hibaokok.tsv')

    def test_b83_azonositok_a_jegyzek_utvonalan(self):
        """Az `ok_id`-k a jegyzék útvonaláról jönnek: más útvonalú B83 sor mást olvas."""
        repo = alap_minirepo(tovabbi={'adat/mas_hibaok.tsv': _hibaokok('OK-M')},
                             jegyzek_sorok=[('B83', 'adat/mas_hibaok.tsv', 'hibaokok', 'igen', '-', '-', 'aktiv',
                                             '-', '-', 'manual')])
        self.repok.append(repo)
        self.assertEqual(R.hibaok_azonositok(repo.gyoker), {'OK-M'})

    def test_regi_sema_valtozatlan(self):
        repo = MiniRepo({'naplok/F218_elteres_engedely.tsv': tsv(
            '# teszt', R.ENGEDELY_OSZLOPOK, ('S1', 'TUDOMANYOS', '*', 'GK', 'sor', '-', '-', '0', 'régi'))})
        self.repok.append(repo)
        e = R.engedelyek_betolt(repo.gyoker)
        self.assertEqual((e[0]['kotes'], e[0]['ok']), ('sor', 'régi'))


class Ujraalapozas(unittest.TestCase):
    """Az `ujraalapoz.py` fixture-repón: a hash a sorvég-normalizált tartalomból, a nem olvasott bemenet kiesik, az új
    bekerül, az engedélyfájl kiürül, utána a regresszió 0 diffet ad, két futás azonos."""

    def setUp(self):
        from lapgen import ujraalapoz as U
        self.U = U
        self.uj = tempfile.mkdtemp(prefix='lapgen_ujraalapoz_')
        self.repo = alap_minirepo(jegyzek_sorok=[B83_SOR], tovabbi={
            'lexikon/PROBA-001_TUDOMANYOS.md': REFERENCIA,
            'adat/be.tsv': 'x\ty\r\n',
            'adat/uj.tsv': 'u\n',
            'adat/regi.tsv': 'r\n',
            'naplok/F218_referencia.tsv': tsv('# régi', R.REFERENCIA_OSZLOPOK,
                                              ('bemenet', 'B03', 'adat/be.tsv', 'régi-hash', '1'),
                                              ('bemenet', 'B09', 'adat/regi.tsv', _sha('r\n'), '2')),
            'naplok/F218_elteres_engedely.tsv': tsv('# régi', R.ENGEDELY_OSZLOPOK,
                                                    ('S1', 'TUDOMANYOS', '*', 'GK', 'sor', 'aa', 'bb', '1', 'régi')),
        })
        with open(os.path.join(self.uj, 'PROBA-001_TUDOMANYOS.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(REFERENCIA)
        self._naplo(('B03', 'adat/be.tsv', _sha('x\ty\n')), ('B12', 'adat/uj.tsv', _sha('u\n')),
                    ('B51', 'DONTESEK.md', 'x'), ('B13', '-', ''))

    def tearDown(self):
        IH.torol_fa(self.uj)
        self.repo.torol()

    def _naplo(self, *sorok):
        with open(os.path.join(self.uj, R.NAPLO_FAJLNEV % 'PROBA-001'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(tsv(R.NAPLO_OSZLOPOK, *sorok))

    def _futtat(self, **kw):
        return self.U.ujraalapoz('PROBA-001', self.uj, self.repo.gyoker, forras='abc1234', ts='2026-12-13',
                                 ir=True, tisztasag=False, **kw)

    def _olvas(self, rel):
        with open(os.path.join(self.repo.gyoker, *rel.split('/')), 'rb') as f:
            return f.read()

    def test_ujraalapozas(self):
        e = self._futtat()
        self.assertEqual([(s[0], s[1], s[2]) for s in e['sorok']],
                         [('referencia', '-', 'lexikon/PROBA-001_TUDOMANYOS.md'), ('bemenet', 'B03', 'adat/be.tsv'),
                          ('bemenet', 'B12', 'adat/uj.tsv')])
        be = [s for s in e['sorok'] if s[2] == 'adat/be.tsv'][0]
        self.assertEqual(be[3], hashlib.sha256(R._olvas(os.path.join(self.repo.gyoker, 'adat', 'be.tsv'))).hexdigest())
        self.assertEqual(be[3], _sha('x\ty\n'))   # a CRLF sorvég-normalizálva
        self.assertEqual(e['kiesett'], [('B09', 'adat/regi.tsv')])
        self.assertEqual(e['uj'], [('B12', 'adat/uj.tsv')])
        self.assertIn('forras=abc1234 | ts=2026-12-13', self._olvas('naplok/F218_referencia.tsv').decode('utf-8'))
        self.assertEqual(R.engedelyek_betolt(self.repo.gyoker), [])
        self.assertEqual(R._fejlec(os.path.join(self.repo.gyoker, 'naplok', 'F218_elteres_engedely.tsv')),
                         R.ENGEDELY_OSZLOPOK_UJ)
        # utána a regresszió a jóváhagyott laphoz: 0 diff, 0 engedély
        m = R.meres('PROBA-001', self.uj, gyoker=self.repo.gyoker, teljes=True, hash_mod=R.MOD_KIADAS)
        self.assertFalse(m['bukas'])
        self.assertEqual(m['engedely_nelkul'], [])

    def test_ket_futas_azonos(self):
        self._futtat()
        elso = (self._olvas('naplok/F218_referencia.tsv'), self._olvas('naplok/F218_elteres_engedely.tsv'))
        self._futtat()
        self.assertEqual(elso, (self._olvas('naplok/F218_referencia.tsv'),
                                self._olvas('naplok/F218_elteres_engedely.tsv')))

    def test_valtozott_bemenet_megall(self):
        self._naplo(('B03', 'adat/be.tsv', _sha('más')))
        with self.assertRaises(R.MerceHiba) as k:
            self._futtat()
        self.assertIn('a generálás óta változott', str(k.exception))

    def test_hianyzo_naplo(self):
        os.remove(os.path.join(self.uj, R.NAPLO_FAJLNEV % 'PROBA-001'))
        with self.assertRaises(R.MerceHiba):
            self._futtat()

    def test_ir_nelkul_nem_ir(self):
        elotte = self._olvas('naplok/F218_referencia.tsv')
        self.U.ujraalapoz('PROBA-001', self.uj, self.repo.gyoker, forras='x', ts='y', ir=False, tisztasag=False)
        self.assertEqual(elotte, self._olvas('naplok/F218_referencia.tsv'))

    def test_piszkos_munkafa_megall(self):
        import subprocess
        g = self.repo.gyoker
        for args in (('init', '-q'), ('config', 'user.email', 't@example.invalid'), ('config', 'user.name', 't'),
                     ('add', '-A'), ('commit', '-q', '-m', 'x')):
            subprocess.run(['git', '-C', g] + list(args), check=True, capture_output=True)
        self.U.tiszta_munkafa(g)
        with open(os.path.join(g, 'adat', 'uj.tsv'), 'a', encoding='utf-8') as f:
            f.write('változás\n')
        with self.assertRaises(R.MerceHiba):
            self.U.tiszta_munkafa(g)

    def test_generalas_az_uj_generatorral(self):
        """Az alapút (`--uj` nélkül) az új lapgenerátort hívja (`--cel lexikon2`): a `lexikon` a nem átállt motívumra a
        régi generátor, amely olvasási naplót nem ír (a független ellenőr lelete, F241-K57)."""
        import subprocess
        hivas = []

        class _Kesz:
            returncode = 0

        eredeti = subprocess.run
        subprocess.run = lambda args, **kw: hivas.append(args) or _Kesz()
        try:
            cel = self.U.general(self.repo.gyoker, 'PROBA-001', self.uj)
        finally:
            subprocess.run = eredeti
        self.assertEqual(hivas[0][2:], ['--cel', 'lexikon2', '--id', 'PROBA-001', '--kimenet', self.uj])
        self.assertEqual(cel, os.path.join(self.uj, 'lexikon'))
