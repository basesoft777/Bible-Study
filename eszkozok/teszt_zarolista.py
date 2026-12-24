#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241-KI23.20: a `zarolista.py` tesztje kis, mesterséges lánccal: minden tételre egy átmenő és legalább egy bukó próba."""
import collections
import contextlib
import hashlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zarolista as Z  # noqa: E402

M = 'naplok/BEOLVASZTAS/proba/'
# hamis eszközök: a viselkedést az `allapot/` alatti, commitolt jelzőfájlok adják
BEOLVASZT = r"""import hashlib, os, sys
sys.stdout.reconfigure(encoding='utf-8')
van = lambda n: os.path.exists('allapot/' + n)
olvas = lambda u: open(u, encoding='utf-8', newline='').read().split('\n')
p, t = sys.argv[1], 'adat/proba_tabla.tsv'
if p == 'utomeres':
    jel = 'utomeres_nelkul' if '--archivum-nelkul' in sys.argv else 'utomeres'
    print('HIBA: 1' if van(jel) else 'RENDBEN')
    sys.exit(1 if van(jel) else 0)
lista = [s.split('\t') for s in olvas(sys.argv[2]) if s and not s.startswith('#')][1:]
if p == 'hash':
    mai = hashlib.sha1(olvas(t)[1].split('\t')[1].encode()).hexdigest()
    rossz = [r for r in lista if r[11] != mai]
    for r in rossz:
        print('elavult: ' + r[1])
    print('sor: %d, a cellától eltérő (elavult): %d' % (len(lista), len(rossz)))
    sys.exit(1 if rossz else 0)
n = 1 if van('elutasit') else 0
s = olvas(t)
for r in lista:
    s[1] = s[1].replace(r[4], r[5])
open(t, 'w', encoding='utf-8', newline='').write('\n'.join(s))
be = lista[1:] if van('kimarad') else lista
lanc = 'egeszen_mas' if van('idegen') else 'proba'
with open('naplok/BEOLVASZTAS/proba/naplo.tsv', 'w', encoding='utf-8', newline='') as f:
    f.write('# BEOLVASZTÁSI NAPLÓ | lanc=%s | alap=x\nazon\tlanc\tfajta\ttabla\tkulcs\tmezo\tregi\tuj\tvonatkozik\n' % lanc)
    for i, r in enumerate(be):
        f.write('\t'.join(['p-%d' % i, lanc, 'csere', r[0], r[1], r[2], r[4], r[5], '']) + '\n')
print('csere: %d, elutasított: %d' % (len(lista), n))
"""
KAPU = """import os, sys
sys.stdout.reconfigure(encoding='utf-8')
if os.path.exists('allapot/kapu_ures'):
    print('nincs mit futtatni')
open('adat/kapu_irta.txt', 'w').close()
sys.exit(1 if os.path.exists('allapot/kapu') else 2 if os.path.exists('allapot/kapu2') else 0)
"""
OLVASO = """import os, sys
sys.stdout.reconfigure(encoding='utf-8')
van = lambda n: os.path.exists('allapot/' + n)
print('vizsgált hely: %d' % (0 if van('olvaso_ures') else 5))
if not van('olvaso_nema'):
    print('romlott hely: %d' % (2 if van('romlas') else 0))
sys.exit(1 if van('olvaso_kod') else 0)
"""
TESZT = """import os, unittest
# a `proba_tabla` táblát olvassa
class T(unittest.TestCase):
    @unittest.skipIf(os.path.exists('allapot/kihagy'), 'x')
    def test_a(self):
        self.assertFalse(os.path.exists('allapot/teszt'))
if __name__ == '__main__':
    unittest.main()
"""
SZKRIPT = "import sys\nassert sys\nprint('OK')\n"
AZON = """import os
van = lambda n: os.path.exists('allapot/' + n)
class naplo:
    @staticmethod
    def negy_szam(gy, lanc, mero, a, b, c):
        if van('negy_kivetel'):
            raise RuntimeError('nem fut')
        return not van('negy'), ['angol: 1/1', 'olvasó: 1/1'] + (['angol p-1: R'] if van('negy') else [])
mero = alap_mero = None
def minosegor(lanc, gy):
    r = van('minoseg')
    return not r, 'M1 igazolt hely: %s\\nMINŐSÉGŐR: %s' % (('HIBA (1)', 'SÉRÜL (1 mérce)') if r else ('OK', 'OK'))
"""
LG = """def motivum_strong_tokenek(s):
    return ['G0001']
def rokon_szavak_strongok(s, t):
    return []
"""
FEJ = 'tabla\tkulcs\tmezo\telofordulas\tregi\tuj\tok\ttanuk\tindok\tproveniencia\tregi_proba\tcella_hash\n'
SHA = hashlib.sha1('régi 1:1'.encode()).hexdigest()
PROV = 'scope=x | forras=y | ts=2026-12-24'


def sor(**kw):
    r = dict(tabla='adat/proba_tabla.tsv', kulcs='strong=G0001', mezo='szoveg', elofordulas='1/1', regi='1:1', uj='1:2',
             ok='igehely', tanuk='TAGNT::Mt 1:2::igazol::x', indok='indok', proveniencia=PROV,
             regi_proba='hibas::Mt 1:1::gepi', cella_hash=SHA)
    r.update(kw)
    return '\t'.join(r[o] for o in FEJ.strip().split('\t')) + '\n'


LEIRAS = {'mappa': 'naplok/BEOLVASZTAS/proba', 'listak': [('csere.tsv', 'proba', 'csere')],
          'lepesek': [('beolvaszt', 'csere.tsv', 'proba'), ('folt', 'folt/*.patch')], 'folt': ['folt/*.patch'],
          'tablak': ['adat/proba_tabla.tsv'], 'tesztek': ['eszkozok/teszt_sajat.py'],
          'olvaso': [[M + 'osszevet.py', '--elotte', '{elotte}']], 'negy_szam': ['proba'],
          'nyitott': ('nyitott.tsv', 'csere'), 'negy_lap': 'negy_lap.tsv', 'jelentes': ['JELENTES.md']}


def ir(gyoker, rel, szoveg=''):
    ut = os.path.join(gyoker, *rel.split('/'))
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


class Proba(unittest.TestCase):
    def setUp(self):
        self._d = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(self._d.cleanup)
        self.g = os.path.join(self._d.name, 'repo')
        self.enterContext(mock.patch.dict(os.environ))
        os.environ.pop('PARDES_TANU_BDB', None)
        os.makedirs(self.g)
        self.git('init', '-q')
        for k, v in (('user.name', 't'), ('user.email', 't@t'), ('core.autocrlf', 'false'), ('core.fsync', 'none')):
            self.git('config', k, v)
        for rel, t in (('eszkozok/beolvaszto/beolvaszt.py', BEOLVASZT), ('eszkozok/push_elott.py', KAPU),
                       ('eszkozok/beolvaszto/tanuk.tsv', 'SEFARIA_BDB\tgepi\tx\tmappa\tsefaria\n'), ('sefaria/a.json', '[]'),
                       ('eszkozok/teszt_sajat.py', TESZT), ('eszkozok/teszt_emlito.py', TESZT),
                       ('eszkozok/teszt_idegen.py', 'import sys\n'), ('eszkozok/modul_x.py', 'A = 1\n'),
                       ('eszkozok/teszt_modulos.py', 'import modul_x\nassert modul_x.A\n'), ('eszkozok/teszt_szkript.py', '# proba_tabla\n' + SZKRIPT),
                       ('eszkozok/azonossag/teszt_azonossag.py', AZON), ('eszkozok/lexikon_general.py', LG),
                       ('eszkozok/ellenoriz.py', '_strong_padded = str\n'),
                       ('eszkozok/general.py', 'tsv_beolvas = lambda u: (0, [])\nelofordulasok_id_szerint = lambda s: {}\n'),
                       ('adat/proba_tabla.tsv', 'strong\tszoveg\nG0001\trégi 1:1\n'), ('adat/masik.tsv', 'a\n1\n')):
            ir(self.g, rel, t)
        self.alap = self.commit()
        for rel, t in ((M + 'csere.tsv', '# alap=%s | ts=2026-12-24\n%s%s' % (self.alap, FEJ, sor())), (M + 'osszevet.py', OLVASO),
                       (M + 'nyitott.tsv', '# p\nstrong\tszakasz\tregi\tuj\tok\nG0001\tsz1\ta\tb\tnem dönthető\n'),
                       (M + 'negy_lap.tsv', '# p\nlap\tstrong\tok\nHAMART-001\tG0001\tnem dönthető\n'),
                       (M + 'JELENTES.md', 'Kész.\n\nNyitott kérdés: nincs\n'),
                       (M + 'folt/01.patch', '--- a/eszkozok/modul_x.py\n+++ b/eszkozok/modul_x.py\n@@ -1 +1 @@\n-A = 1\n+A = 2\n')):
            ir(self.g, rel, t)
        self.commit()

    def git(self, *a):
        return subprocess.run(['git', '-C', self.g] + list(a), check=True, capture_output=True, encoding='utf-8').stdout

    def commit(self):
        self.git('add', '-A')
        self.git('commit', '-qm', 'x')
        return self.git('rev-parse', 'HEAD').strip()

    def futas(self, *kapcsolok, leiras=LEIRAS, alap=None, kivetelek=()):
        ki = io.StringIO()
        with mock.patch.dict(Z.LANCOK, {'proba': leiras}), mock.patch.object(Z, 'KIVETELEK', kivetelek), \
                contextlib.redirect_stdout(ki):
            kod = Z.main(['proba', '--gyoker', self.g, '--alap', alap or self.alap, '--helyi'] + list(kapcsolok))
        return kod, ki.getvalue()

    def allapot(self, ki, resz):
        s = [x for x in ki.splitlines() if resz in x and not x.startswith(' ')]
        self.assertTrue(s, ki)
        return next((a for a in (Z.ATMENT, Z.BUKOTT, Z.NEM_MERHETO, Z.KIHAGYVA, Z.KIVETEL) if s[0].startswith(a)), s[0])

    def bukik(self, resz, vart, *a, **kw):
        kod, ki = self.futas(*a, **kw)
        self.assertEqual((self.allapot(ki, resz), kod), (vart, 1), ki)
        self.assertIn('ÖSSZESÍTŐ: BUKOTT', ki)
        return ki

    def test_minden_atmegy(self):
        kod, ki = self.futas()
        self.assertEqual(kod, 0, ki)
        self.assertIn('ÖSSZESÍTŐ: ÁTMENT', ki)
        for n in Z.KOTELEZO:
            self.assertEqual(self.allapot(ki, n), Z.ATMENT)
        for t in ('teszt_sajat', 'teszt_emlito', 'teszt_modulos', 'teszt_szkript'):
            self.assertEqual(self.allapot(ki, t), Z.ATMENT)
        self.assertNotIn('teszt_idegen', ki)
        # sem a beírás, sem a kapu nem nyúl a munkafához
        self.assertEqual(self.git('status', '--porcelain'), '')
        self.assertFalse(os.path.exists(os.path.join(self.g, 'adat', 'kapu_irta.txt')))

    def egyutt(self, csoport, *kapcsolok):
        """Egymástól független rontások egy futásban: [(rontás, tétel, várt állapot)]; a rontás jelzőfájl vagy (fájl, tartalom)."""
        for rontas, _t, _v in csoport:
            if isinstance(rontas, str):
                ir(self.g, 'allapot/' + rontas)
            elif rontas[1] is None:
                os.remove(os.path.join(self.g, *rontas[0].split('/')))
            else:
                ir(self.g, *rontas)
        self.commit()
        kod, ki = self.futas(*kapcsolok)
        self.git('reset', '-q', '--hard', 'HEAD~1')
        self.assertEqual(kod, 1, ki)
        self.assertIn('ÖSSZESÍTŐ: BUKOTT', ki)
        for rontas, tetel, vart in csoport:
            with self.subTest(rontas):
                self.assertEqual(self.allapot(ki, tetel), vart, ki)

    def test_eszkozbukasok(self):
        R, N = Z.BUKOTT, Z.NEM_MERHETO
        self.egyutt([('utomeres', 'utómérés, archívummal', R), ('utomeres_nelkul', '--archivum-nelkul', R), ('teszt', 'teszt_sajat.py', R),
                     ('romlas', 'olvasói', R), ('negy', '6. négy szám', R), ('minoseg', '7. minőségőr', R), ('kapu', '12. gyors kapu', R)])
        self.egyutt([('kihagy', 'teszt_sajat.py', N), ('olvaso_nema', 'olvasói', N), ('negy_kivetel', '6. négy szám', N),
                     ('negy_kivetel', '7. minőségőr', N), ('kapu2', '12. gyors kapu', N)])
        self.egyutt([('olvaso_ures', 'olvasói', N), ('kapu_ures', '12. gyors kapu', N)], '--csak', '5.,12.')
        self.egyutt([('olvaso_kod', 'olvasói', R)], '--csak', '5.')

    def test_masolat_bukasai(self):
        rossz_folt = '--- a/eszkozok/modul_x.py\n+++ b/eszkozok/modul_x.py\n@@ -1 +1 @@\n-B = 1\n+A = 2\n'
        for r in ('elutasit', 'kimarad', 'idegen', (M + 'folt/01.patch', None), (M + 'folt/01.patch', rossz_folt)):
            self.egyutt([(r, '2. próbamásolat', Z.BUKOTT)], '--csak', '2.')

    def test_rossz_listak(self):
        fej = '# alap=%s\n' % self.alap + FEJ
        k = Z.Kor(self.g, 'proba', LEIRAS, 'HEAD', self.alap, self._d.name)
        ut = os.path.join(self.g, *(M + 'csere.tsv').split('/'))
        self.assertEqual(Z.lista_hibak(k, 'csere.tsv', 'csere', self.g), ([], 1))
        for nev, t in (('üres tanú', fej + sor(tanuk='')), ('üres régi próba', fej + sor(regi_proba='')),
                       ('üres vagy hibás cella_hash', fej + sor(cella_hash='')), ('elavult:', fej + sor(cella_hash='0' * 40)),
                       ('hiányos proveniencia', fej + sor(proveniencia='scope=x')), ('nincs alap-commit', '# x\n' + FEJ + sor()),
                       ('az alap-commit nincs a repóban', '# alap=%s\n' % ('1' * 40) + FEJ + sor()), ('0 sor', fej),
                       ('hiányzó oszlop: cella_hash', '# alap=%s\n' % self.alap + '\n'.join(
                           '\t'.join(x.split('\t')[:-1]) for x in (FEJ + sor()).strip().split('\n')) + '\n'), ('nem olvasható', None)):
            with self.subTest(nev):
                if t is None:
                    os.remove(ut)
                else:
                    ir(self.g, M + 'csere.tsv', t)
                self.assertIn(nev, ' | '.join(Z.lista_hibak(k, 'csere.tsv', 'csere', self.g)[0]))
        self.commit()
        self.bukik('1. csere-lista', Z.BUKOTT, '--csak', '1.')

    def test_fajlhianyok(self):
        R, N = Z.BUKOTT, Z.NEM_MERHETO
        ures = 'import unittest\nif __name__ == "__main__":\n    unittest.main()\n'
        self.egyutt([(('sefaria/a.json', None), 'utómérés, archívummal', N), ((M + 'osszevet.py', None), 'olvasói', N),
                     ((M + 'negy_lap.tsv', None), '8. a négy lap', N), ((M + 'JELENTES.md', None), '9. nincs nyitott', N),
                     (('eszkozok/teszt_sajat.py', ures), 'teszt_sajat.py', N)], '--kapu-nelkul')
        self.egyutt([((M + 'negy_lap.tsv', '# p\nlap\tstrong\tok\nHAMART-001\tG0002\tx\n'), '8. a négy lap', R),
                     ((M + 'JELENTES.md', 'Kész.\n'), '9. nincs nyitott', R), (('adat/masik.tsv', 'a\n2\n'), '0. tiszta fa', R)],
                    '--csak', '0.,8.,9.')
        self.egyutt([((M + 'JELENTES.md', 'Nyitott kérdés: nincs\n## Kérdés a szerkesztőnek\n'), '9. nincs nyitott', R)], '--csak', '9.')

    def test_nem_commitolt_fa(self):
        ir(self.g, 'eszkozok/modul_x.py', 'A = 3\n')
        self.bukik('0. tiszta fa', Z.BUKOTT, '--csak', '0.')

    def test_leirasbeli_hianyok(self):
        l = dict(LEIRAS, tesztek=['eszkozok/teszt_nincs_*.py'], olvaso=[])
        ki = self.bukik('teszt_nincs_', Z.NEM_MERHETO, '--kapu-nelkul', leiras=l)
        self.assertEqual(self.allapot(ki, '5. olvasói összevetés'), Z.NEM_MERHETO)
        ki = self.bukik('2. próbamásolat', Z.BUKOTT, '--csak', '2.', leiras=dict(LEIRAS, lepesek=LEIRAS['lepesek'][:1] + [('folt', 'folt/0[2-9]*')]))
        self.assertIn('nincs ilyen folt', ki)

    def test_reszleges(self):
        for k in (('--kapu-nelkul',), ('--csak', '1.')):
            kod, ki = self.futas(*k)
            self.assertEqual(kod, 1, ki)
            self.assertIn('ÖSSZESÍTŐ: RÉSZLEGES', ki)

    def test_kivetel(self):
        jel = 'FAIL: test_a (__main__.T.test_a): AssertionError: True is not false'
        nevek = [('proba', '4. teszt: eszkozok/%s.py' % t, (jel,), 'az alapon is bukik') for t in ('teszt_sajat', 'teszt_emlito')]
        # a kivétel zöld tételre maga is bukás
        self.assertEqual(self.allapot(self.bukik('0. kivétellista', Z.BUKOTT, '--csak', '4.', kivetelek=nevek), 'teszt_sajat'), Z.ATMENT)
        ir(self.g, 'allapot/teszt')
        uj_alap = self.commit()
        kod, ki = self.futas(alap=uj_alap, kivetelek=nevek)
        self.assertEqual((kod, self.allapot(ki, 'teszt_sajat')), (0, Z.KIVETEL), ki)
        # ugyanaz a bukás a szálé, ha az alap zöld; és más hibajelre sem áll
        self.assertEqual(self.allapot(self.bukik('0. kivétellista', Z.BUKOTT, '--csak', '4.', kivetelek=nevek), 'teszt_sajat'), Z.BUKOTT)
        mas = [n[:2] + (('FAIL: masik',),) + n[3:] for n in nevek]
        self.bukik('0. kivétellista', Z.BUKOTT, '--csak', '4.', alap=uj_alap, kivetelek=mas)

    def test_beirt_lista(self):
        """A beírás után a lista sorait a már commitolt naplóval veti össze."""
        subprocess.run([sys.executable, 'eszkozok/beolvaszto/beolvaszt.py', 'beolvaszt', M + 'csere.tsv'], cwd=self.g, check=True, capture_output=True)
        self.commit()
        self.assertIn('a folt nincs', self.bukik('2. próbamásolat', Z.BUKOTT, '--csak', '2.'))
        self.git('apply', M + 'folt/01.patch')
        self.commit()
        kod, ki = self.futas()
        self.assertEqual(kod, 0, ki)
        ir(self.g, M + 'csere.tsv', '# alap=%s\n' % self.alap + FEJ + sor(uj='1:3'))
        self.commit()
        self.assertIn('nincs a naplóban', self.bukik('2. próbamásolat', Z.BUKOTT, '--csak', '2.'))

    def test_teszt_kivalasztas(self):
        futok, hianyzo = Z.tesztek(self.g, LEIRAS, ['eszkozok/modul_x.py'])
        self.assertEqual(futok, ['eszkozok/' + t for t in ('teszt_emlito.py', 'teszt_modulos.py', 'teszt_sajat.py', 'teszt_szkript.py')])
        self.assertEqual(hianyzo, [])


class Egyseg(unittest.TestCase):
    def test_helyi_megallas(self):
        self.assertTrue(Z.helyben_megall(False, 'nt'))
        self.assertFalse(Z.helyben_megall(True, 'nt'))
        self.assertFalse(Z.helyben_megall(False, 'posix'))

    def test_osszesito(self):
        T = Z.Tetel
        for a in (Z.BUKOTT, Z.NEM_MERHETO, 'ismeretlen'):
            self.assertEqual(Z.vegeredmeny([T('a', Z.ATMENT), T('b', a)]), Z.BUKOTT)
        self.assertEqual(Z.vegeredmeny([]), Z.BUKOTT)
        self.assertEqual(Z.vegeredmeny([T('a', Z.ATMENT), T('b', Z.KIVETEL)]), Z.ATMENT)
        self.assertEqual(Z.vegeredmeny([T('a', Z.KIHAGYVA)]), 'RÉSZLEGES')
        self.assertEqual({t.allapot for t in Z.hianyzo_tetelek([])}, {Z.NEM_MERHETO})
        self.assertEqual(Z.biztosan('x', lambda: 1 / 0)[0].allapot, Z.NEM_MERHETO)

    def test_olvaso_ertekel(self):
        f = lambda *a: Z.olvaso_ertekel(*a)[0]  # noqa: E731
        self.assertEqual(f(0, 'vizsgált szócikk: 3\nromlott hely: 0'), Z.ATMENT)
        self.assertEqual(f(0, 'x; romló hely: en 0, hu 0; besorolás nélkül: 0'), Z.ATMENT)
        self.assertEqual(f(0, 'x; romló hely: en 0, hu 14; besorolás nélkül: 0'), Z.BUKOTT)
        self.assertEqual(f(0, 'x; romló hely: en 0, hu 0; besorolás nélkül: 36'), Z.BUKOTT)
        self.assertEqual(f(1, 'romlott hely: 0'), Z.BUKOTT)
        self.assertEqual(f(0, 'kész'), Z.NEM_MERHETO)
        self.assertEqual(f(0, 'vizsgált szócikk: 0\nromlott hely: 0'), Z.NEM_MERHETO)

    def test_bdb_romlas(self):
        o = Z.osszevet_modul(Z.ROOT)

        class Hiv:
            def refs(self, t):
                return collections.Counter(w for w in t.split() if ':' in w)

            def jo(self, strong, q):
                return True
        tanu = {o.mss('אבג')}.__contains__
        f = lambda a, b: Z.romlas(o, 'H0001', a and {'hu': a}, b and {'hu': b}, Hiv(), tanu)  # noqa: E731
        self.assertEqual(f('אבג 1:1', 'אבג 1:1 uj'), [])
        self.assertEqual(f('אבג 1:1', 'אבג 2:2'), [])
        self.assertTrue(f('אבג 1:1', 'דהו 1:1'))
        self.assertTrue(f('אבג 1:1', 'אבג'))
        self.assertTrue(f('x', 'x […]'))
        self.assertTrue(f('x', None))
        # az egyik bekezdésben vagy nyelvben elveszett hivatkozást a másikban megjelenő nem fedi el
        self.assertTrue(f('a 1:1\nb', 'a\nb 9:9'))
        self.assertTrue(Z.romlas(o, 'H0001', {'hu': 'a 1:1', 'en': 'b'}, {'hu': 'a', 'en': 'b 9:9'}, Hiv(), tanu))

    def test_bdb_kivetel_nem_atmenet(self):
        jo = lambda s, a, b: []  # noqa: E731
        self.assertEqual(Z.bdb_itelet({'H1': {'hu': 'a'}, 'H2': None}, {'H1': {'hu': 'a'}, 'H2': None}, jo)[1:], (0, 0))
        k = {'kivetel': 'RuntimeError'}
        for a, b in ((k, k), (k, {'hu': 'a'}), ({'hu': 'a'}, k)):
            sorok, _n, hiba = Z.bdb_itelet({'H1': a}, {'H1': b}, jo)
            self.assertEqual(hiba, 1)
            self.assertIn('megjelenítési hiba: H1', sorok[0])
        # a romlott szócikk száma a kiírt számba is bekerül
        self.assertIn('romlott hely: 1', Z.bdb_itelet({'H1': {'hu': 'a'}}, {'H1': {'hu': 'b'}}, lambda s, a, b: ['x'])[0])

    def test_bdb_kinyer_minden_szocikk(self):
        """Szűkítés nincs, és csak a „nem ad blokkot” számít hiánynak."""
        with tempfile.TemporaryDirectory() as d:
            ir(d, 'meres.py', "class Fa:\n    def __init__(self, g): pass\n"
                              "    def tabla(self, r): return [{'strong': s} for s in ('H1', 'H2', 'H3', 'H1')]\n"
                              "    def olvaso(self, sz, s):\n"
                              "        return {'H1': {'hu': 'x'}, 'H2': {'h': %r}, 'H3': {'h': 'RuntimeError', 'kivetel': True}}[s]\n" % Z.NINCS_BLOKK)
            with mock.patch.object(sys, 'path', list(sys.path)), mock.patch.dict(sys.modules):
                sys.modules.pop('meres', None)
                self.assertEqual(Z.bdb_kinyer(d, d), {'H1': {'hu': 'x'}, 'H2': None, 'H3': {'kivetel': 'RuntimeError'}})

    def test_lancleirasok(self):
        for lanc, l in Z.LANCOK.items():
            with self.subTest(lanc):
                self.assertTrue(all(l[m] for m in ('mappa', 'listak', 'lepesek', 'tablak', 'tesztek', 'olvaso', 'negy_szam', 'nyitott',
                                                   'negy_lap', 'jelentes')))


if __name__ == '__main__':
    unittest.main()
