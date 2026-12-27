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
import types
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
if os.path.exists('allapot/kapu_beirt'):
    olvas = lambda u: open(u, encoding='utf-8').read()
    if 'régi 1:1' in olvas('adat/proba_tabla.tsv') or 'A = 1' in olvas('eszkozok/modul_x.py'):
        print('HIBA: a kapu a beírás előtti állapotot látja')
        sys.exit(1)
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
             regi_proba='hibas::Mt 1:2::gepi', cella_hash=SHA)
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
    AG = Z.GYUJTO.partition('/')[2]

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
                       ('adat/proba_tabla.tsv', 'strong\tszoveg\nG0001\trégi 1:1\n'), ('adat/masik.tsv', 'a\n1\n'),
                       ('konkordancia/Konyv_normalizalo_tabla.tsv', 'STEPBible-rövidítés\tMagyar rövidítés\tForrás-alakok\nMat\tMt\t\n'),
                       ('konkordancia/Karoli_versmegfeleltetes.tsv', 'igehely_karoli\tigehely_mt\n')):
            ir(self.g, rel, t)
        self.git('init', '-q', '--bare', os.path.join(self._d.name, 'tavoli'))
        self.git('remote', 'add', 'origin', os.path.join(self._d.name, 'tavoli'))
        self.alap = self.commit()
        self.git('push', '-q', 'origin', 'HEAD:refs/heads/' + self.AG)
        for rel, t in ((M + 'csere.tsv', '# alap=%s | ts=2026-12-24\n%s%s' % (self.alap, FEJ, sor())), (M + 'osszevet.py', OLVASO),
                       (M + 'nyitott.tsv', '# p\nstrong\tszakasz\tregi\tuj\tok\nG0001\tsz1\t\t\tnem dönthető\n'),
                       (M + 'negy_lap.tsv', '# p\nlap\tstrong\tszakasz\tok\nHAMART-001\tG0001\thu sz1\tnem dönthető\n'),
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

    def test_kapu_a_beirt_allapotot_meri(self):
        ir(self.g, 'allapot/kapu_beirt')
        self.commit()
        kod, ki = self.futas('--csak', '12.')
        self.assertEqual(self.allapot(ki, '12. gyors kapu'), Z.ATMENT, ki)

    def test_kapu_allo_probamasolat_nelkul_nem_merheto(self):
        ir(self.g, 'allapot/elutasit')
        self.commit()
        self.assertEqual(self.allapot(self.bukik('12. gyors kapu', Z.NEM_MERHETO, '--csak', '12.'), '2. próbamásolat'), Z.BUKOTT)

    def hu_illeszt_alap(self):
        ir(self.g, 'eszkozok/bdb_jelolt/hu_illeszt.py', """import os
p = 'adat/bdb_szakasz_hu.tsv'
s = open(p, encoding='utf-8').read().split('\\n')
s[1] = '# forras: uj'
if os.path.exists('allapot/hu_sor'):
    s[3] = s[3] + ' MAS'
open(p, 'w', encoding='utf-8', newline='\\n').write('\\n'.join(s))
""")
        ir(self.g, 'adat/bdb_szakasz_hu.tsv', '# GENERÁLT: x --ts 2026-01-02 —\n# forras: regi\nstrong\tsorszam\tszoveg_hu\nH4671\t2\ta\n')
        return dict(LEIRAS, lepesek=LEIRAS['lepesek'] + [('parancs', ['eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', '{hu_ts}'])])

    def test_hu_illeszt_csak_a_fejlecet_irhatja(self):
        nev = '2. hu_illeszt'
        leiras = self.hu_illeszt_alap()
        alap = self.commit()
        ir(self.g, 'x.txt', 'x')
        self.commit()
        kod, ki = self.futas('--csak', '2.', leiras=leiras, alap=alap)
        self.assertEqual(self.allapot(ki, nev), Z.ATMENT, ki)
        ir(self.g, 'allapot/hu_sor')
        self.commit()
        ki = self.bukik(nev, Z.BUKOTT, '--csak', '2.', leiras=leiras, alap=alap)
        self.assertIn('H4671 sz2', ki)
        self.assertEqual(self.allapot(ki, '2. próbamásolat'), Z.ATMENT)

    def test_folt_nem_illik_a_gyujtoag_mai_fejen(self):
        szal = self.git('rev-parse', 'HEAD').strip()
        self.git('checkout', '-q', '--detach', self.alap)
        ir(self.g, 'eszkozok/modul_x.py', 'A = 9\n')
        self.commit()
        self.git('push', '-qf', 'origin', 'HEAD:refs/heads/' + self.AG)
        self.git('checkout', '-q', '--detach', szal)
        ki = self.bukik('0. a foltok a gyűjtőág mai fején', Z.BUKOTT, '--csak', '2.')
        self.assertIn('01.patch', ki)
        self.assertEqual(self.allapot(ki, '2. próbamásolat'), Z.ATMENT)

    def test_nem_unittest_tobb_azonos_hibasor(self):
        szkript = """import os, sys
sys.stdout.reconfigure(encoding='utf-8')
for i in range(3 if os.path.exists('allapot/uj_hiba') else 1):
    print('HIBA: ugyanaz')
assert sys
sys.exit(1)
"""
        ir(self.g, 'eszkozok/teszt_szkript.py', '# proba_tabla\n' + szkript)
        alap = self.commit()
        ir(self.g, 'allapot/uj_hiba')
        self.commit()
        self.assertIn('az alapon más bukik', self.bukik('teszt_szkript.py', Z.BUKOTT, '--csak', '4.', alap=alap))

    def test_nem_unittest_uj_hiba_nem_rejtozik(self):
        """Az alapon és a szálon is ugyanaz az utolsó sor, de a szálon egy hibasorral több van."""
        szkript = """import os, sys
sys.stdout.reconfigure(encoding='utf-8')
print('  BUKÁS: regi')
if os.path.exists('allapot/uj_hiba'):
    print('  BUKÁS: uj')
print('összesítő: BDB 8000/8090 Strong')
assert sys
sys.exit(1)
"""
        ir(self.g, 'eszkozok/teszt_szkript.py', '# proba_tabla\n' + szkript)
        alap = self.commit()
        ir(self.g, 'allapot/uj_hiba')
        self.commit()
        kivetel = [('proba', '4. teszt: eszkozok/teszt_szkript.py', ('  BUKÁS: regi'.strip(),), 'x')]
        ki = self.bukik('teszt_szkript.py', Z.BUKOTT, '--csak', '4.', alap=alap, kivetelek=kivetel)
        self.assertIn('az alapon más bukik', ki)
        self.assertIn('- BUKÁS: uj', ki)

    def test_hibasor_nelkul_nem_bizonyitott(self):
        ir(self.g, 'eszkozok/teszt_szkript.py', '# proba_tabla\nimport sys\nassert sys\nprint("BDB 1/2")\nsys.exit(1)\n')
        alap = self.commit()
        ir(self.g, 'x.txt', 'x')
        self.commit()
        kivetel = [('proba', '4. teszt: eszkozok/teszt_szkript.py', (Z.NINCS_HIBASOR,), 'x')]
        ki = self.bukik('teszt_szkript.py', Z.BUKOTT, '--csak', '4.', alap=alap, kivetelek=kivetel)
        self.assertIn('azonosság nem bizonyított', ki)
        self.assertNotIn('pontosan ugyanez', ki)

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
        # a listaszűrő a teljes menetben is fut, és a hibája az összesítőt buktatja
        ir(self.g, M + 'csere.tsv', fej + sor(regi_proba='hibas::Mt 1:2::nem_keresheto: nem héber szó változik'))
        self.commit()
        self.bukik('10. szűrő: próba nélküli', Z.BUKOTT, '--csak', '10.')

    def test_fajlhianyok(self):
        R, N = Z.BUKOTT, Z.NEM_MERHETO
        ures = 'import unittest\nif __name__ == "__main__":\n    unittest.main()\n'
        self.egyutt([(('sefaria/a.json', None), 'utómérés, archívummal', N), ((M + 'osszevet.py', None), 'olvasói', N),
                     ((M + 'negy_lap.tsv', None), '8. a négy lap', N), ((M + 'JELENTES.md', None), '9. nincs nyitott', N),
                     (('eszkozok/teszt_sajat.py', ures), 'teszt_sajat.py', N)], '--kapu-nelkul')
        self.egyutt([((M + 'negy_lap.tsv', '# p\nlap\tstrong\tszakasz\tok\nHAMART-001\tG0001\tsz9\tx\n'), '8. a négy lap', R),
                     ((M + 'JELENTES.md', 'Kész.\n'), '9. nincs nyitott', R), (('adat/masik.tsv', 'a\n2\n'), '0. tiszta fa', R)],        # U5: ugyanaz a szó más szakasza nem fedi a nyitott helyet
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
        ir(self.g, 'x.txt', 'x')        # az alap nem lehet maga a mért commit
        self.commit()
        kod, ki = self.futas(alap=uj_alap, kivetelek=nevek)
        self.assertEqual((kod, self.allapot(ki, 'teszt_sajat')), (0, Z.KIVETEL), ki)
        # ugyanaz a bukás a szálé, ha az alap zöld; és más hibajelre sem áll
        ki = self.bukik('0. kivétellista', Z.BUKOTT, '--csak', '4.', kivetelek=nevek)
        self.assertEqual(self.allapot(ki, 'teszt_sajat'), Z.BUKOTT)
        self.assertIn('az alapon ÁTMENT', ki)
        mas = [n[:2] + (('FAIL: masik',),) + n[3:] for n in nevek]
        self.assertIn('az alapon pontosan ugyanez bukik', self.bukik('0. kivétellista', Z.BUKOTT, '--csak', '4.', alap=uj_alap, kivetelek=mas))

    def test_torolt_teszt_es_elarvult_kivetel(self):
        """U6: az eltűnt teszt és a nem létező tételre szóló kivétel nem maradhat hangtalan."""
        self.git('rm', '-q', 'eszkozok/teszt_emlito.py')
        self.commit()
        ki = self.bukik('4. törölt tesztek', Z.BUKOTT, '--csak', '4.')
        self.assertIn('az alap óta eltűnt teszt: eszkozok/teszt_emlito.py', ki)
        self.git('reset', '-q', '--hard', 'HEAD~1')
        arva = [('proba', '4. teszt: eszkozok/teszt_nincs.py', ('FAIL: x',), 'indok')]
        self.assertIn('elárvult kivétel', self.bukik('0. kivétellista', Z.BUKOTT, '--kapu-nelkul', kivetelek=arva))
        self.assertNotIn('elárvult', self.futas('--csak', '9.', kivetelek=arva)[1])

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

    def beir(self):
        """A lista beírása és a folt commitolva, mint a beírási PR-ben."""
        subprocess.run([sys.executable, 'eszkozok/beolvaszto/beolvaszt.py', 'beolvaszt', M + 'csere.tsv'], cwd=self.g, check=True, capture_output=True)
        self.git('apply', M + 'folt/01.patch')
        return self.commit()

    def test_beolvasztott_lista_alapja(self):
        """U1: a gyűjtőágba beolvadt beírást önmagával (vagy a beírást már tartalmazó alappal) nem veti össze."""
        beirt = self.beir()
        ir(self.g, 'x.txt', 'x')
        self.commit()
        self.git('push', '-q', 'origin', 'HEAD:refs/heads/' + self.AG)
        for alap in ('HEAD', beirt):
            kod, ki = self.futas(alap=alap)
            self.assertEqual(kod, 2, ki)
            self.assertIn('--alap', ki)
            self.assertNotIn('ÖSSZESÍTŐ', ki)
        kod, ki = self.futas('--csak', '0.')            # a valódi beírás előtti alappal mérhető
        self.assertIn('már a gyűjtőágon van', ki)

    def test_mozgo_gyujtoag(self):
        """U2: a gyűjtőág friss (most lekért) fejéhez mér."""
        szal = self.git('rev-parse', 'HEAD').strip()
        for rel, t, vart in (('adat/proba_tabla.tsv', 'strong\tszoveg\nG0001\tmár más 1:1\n', 'a cella a gyűjtőágon már más'),
                             ('eszkozok/beolvaszto/alaki_szabalyok.py', 'A = 1\n', 'a gyűjtőágon változott: eszkozok/beolvaszto/alaki'),
                             ('adat/proba_tabla.tsv', 'strong\tszoveg\nG0001\trégi 1:1\nG0002\túj sor\n', None),
                             ('eszkozok/beolvaszto/README.md', 'x\n', None)):
            with self.subTest(rel, vart=vart):
                self.git('checkout', '-q', '--detach', self.alap)
                ir(self.g, rel, t)
                self.commit()
                self.git('push', '-qf', 'origin', 'HEAD:refs/heads/' + self.AG)
                self.git('checkout', '-q', '--detach', szal)
                self.git('update-ref', 'refs/remotes/' + Z.GYUJTO, self.alap)       # a helyi mutató elavult
                kod, ki = self.futas('--csak', '0.')
                self.assertEqual(self.allapot(ki, '0. a gyűjtőág friss feje'), Z.BUKOTT if vart else Z.ATMENT, ki)
                if vart:
                    self.assertIn(vart, ki)
        self.git('remote', 'set-url', 'origin', os.path.join(self._d.name, 'nincs'))
        self.bukik('0. a gyűjtőág friss feje', Z.NEM_MERHETO, '--csak', '0.')

    def test_teszt_kivalasztas(self):
        futok, hianyzo = Z.tesztek(self.g, LEIRAS, ['eszkozok/modul_x.py'])
        self.assertEqual(futok, ['eszkozok/' + t for t in ('teszt_emlito.py', 'teszt_modulos.py', 'teszt_sajat.py', 'teszt_szkript.py')])
        self.assertEqual(hianyzo, [])


class Egyseg(unittest.TestCase):
    def test_fejlec_darabszam_levagas(self):
        self.assertEqual(Z.bukasjelek('HIBA:\n - a\n - b\n'), ('HIBA: - a', 'HIBA: - b'))
        self.assertEqual(Z.bukasjelek('HIBA:\nkész\n'), (Z.NINCS_HIBASOR,))
        self.assertEqual(Z.bukasjelek('HIBA: a\nHIBA: a\n'), ('HIBA: a', 'HIBA: a'))
        for ki in ('HIBA: a\n  … és még 4\n', 'HIBA: teljesség: 9 hiba, pl. [1, 2, 3]\n', 'HIBA: a\nés további 2 diff-sor\n'):
            self.assertIn(Z.LEVAGOTT, Z.bukasjelek(ki), ki)
        self.assertNotIn(Z.LEVAGOTT, Z.bukasjelek('HIBA: és még sok minden\n'))

    def test_hu_illeszt_a_lista_szakaszan_valtozhat(self):
        e = '# a\nstrong\tsorszam\tx\nH0001\t2\ta\nH0001\t3\ta\n'
        u = '# b\nstrong\tsorszam\tx\nH0001\t2\tb\nH0001\t3\ta\n'
        self.assertEqual(Z.hu_illeszt_baj(e, u, {('H1', '2')}), [])
        self.assertEqual(len(Z.hu_illeszt_baj(e, u, {('H1', '3')})), 1)

    def test_hibasorok(self):
        tb = 'Traceback (most recent call last):\n  File "%s", line %d, in <module>\n    assert %s\n           ^^^^\nAssertionError\n'
        self.assertEqual(Z.bukasjelek(tb % ('/a/t.py', 3, 'x')), Z.bukasjelek(tb % ('/b/t.py', 4, 'x')))
        self.assertNotEqual(Z.bukasjelek(tb % ('/a/t.py', 3, 'x')), Z.bukasjelek(tb % ('/a/t.py', 3, 'y')))
        self.assertEqual(Z.bukasjelek('HIBA: t1\n[x] HIBA: t2\n  BUKÁS: t3\nM1 helyek: HIBA\nelszámolás-teszt: BUKÁS (2 hiba)\n'),
                         ('BUKÁS: t3', 'HIBA: t1', 'M1 helyek: HIBA', '[x] HIBA: t2'))
        self.assertEqual(Z.bukasjelek('BDB 8000/8090 Strong\n'), (Z.NINCS_HIBASOR,))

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
        self.assertEqual(f(0, 'vizsgált cella: 9\nx; romló hely: en 0, hu 0; besorolás nélkül: 0'), Z.ATMENT)
        # U4: a mért darabszám kötelező, sor közben is, rétegenként is; két blokk nélküli fa nem mérés
        self.assertEqual(f(0, 'megváltozott cella: 0\nromlott hely: 0'), Z.NEM_MERHETO)
        self.assertEqual(f(0, 'lsj_olvaso           vizsgált    907, eltérő      9\nkh  vizsgált 5, eltérő 0\nromlott hely: 0'), Z.ATMENT)
        self.assertEqual(f(0, 'lsj_olvaso           vizsgált    907, eltérő      9\nkh  vizsgált 0, eltérő 0\nromlott hely: 0'), Z.NEM_MERHETO)
        self.assertEqual(f(0, '\n'.join(Z.bdb_itelet({'H1': None, 'H2': None}, {'H1': None, 'H2': None}, lambda *a: [])[0])), Z.NEM_MERHETO)
        self.assertEqual(f(0, 'vizsgált cella: 9\nx; romló hely: en 0, hu 14; besorolás nélkül: 0'), Z.BUKOTT)
        self.assertEqual(f(0, 'vizsgált cella: 9\nx; romló hely: en 0, hu 0; besorolás nélkül: 36'), Z.BUKOTT)
        self.assertEqual(f(1, 'vizsgált hely: 5\nromlott hely: 0'), Z.BUKOTT)
        self.assertEqual(f(0, 'kész'), Z.NEM_MERHETO)
        self.assertEqual(f(0, 'vizsgált szócikk: 0\nromlott hely: 0'), Z.NEM_MERHETO)

    def test_olvaso_teszt_kimenete(self):
        """U3: a `teszt_futtat.py` valódi kimenetalakja; az ismert helyi bukás és a csupa kihagyott teszt nem átmenés."""
        t = 'eszkozok/olvaso_szerver/teszt_x.py'
        fej = '[teszt_futtat] fut: teszt_x.py ...\n'
        zold = fej + '[teszt_futtat] teszt_x.py: ZÖLD, 1.2 mp -- Ran 12 tests in 1.1s | OK%s\n'
        ismert = fej + ('[teszt_futtat] ISMERT HELYI bukás (adat/ismert_helyi_bukasok.tsv): teszt_x.py -- T.test_a, T.test_b\n'
                        '[teszt_futtat] teszt_x.py: ISMERT HELYI, 1.2 mp -- Ran 30 tests in 1.1s | FAILED (failures=2)\n')
        with tempfile.TemporaryDirectory() as d:
            ir(d, t, 'x')
            for kod, ki, vart in ((0, zold % '', Z.ATMENT), (0, zold % ' (skipped=12)', Z.NEM_MERHETO), (0, zold % ' (skipped=3)', Z.ATMENT),
                                  (0, ismert, Z.BUKOTT), (1, fej + '[teszt_futtat] teszt_x.py: HIBA (1), 1 mp -- Ran 3 tests in 1s | FAILED (failures=1)', Z.BUKOTT)):
                with self.subTest(ki), mock.patch.object(Z, 'futtat', lambda *_a: (kod, ki)):
                    a, _megj, jelek = Z.teszt_futas(d, t)
                    self.assertEqual(a, vart)
                    if ki == ismert:
                        self.assertEqual(jelek, ('ismert helyi: T.test_a', 'ismert helyi: T.test_b'))

    def test_kerdes_kimondasa(self):
        """U8: a „Nyitott kérdés: nincs” sor csak ennyi lehet."""
        for sor_, jo in (('Nyitott kérdés: nincs', True), ('**Nyitott kérdés:** nincs.', True), ('- Nyitott kérdés: 0', True),
                         ('Nyitott kérdés: nincs lezárva három pont', False), ('Nyitott kérdés: 0, de kettő vár', False), ('Nyitott kérdés: 3', False),
                         ('Nyitott kérdés:\nnincs', False)):
            with self.subTest(sor_), tempfile.TemporaryDirectory() as d:
                ir(d, M + 'JELENTES.md', 'Kész.\n%s\n' % sor_)
                k = Z.Kor(d, 'proba', LEIRAS, 'x', 'y', d)
                k.proba = d
                self.assertEqual(Z.tetel_kerdes(k).allapot, Z.ATMENT if jo else Z.BUKOTT)

    def test_sorlista_a_naploban(self):
        """U10: a sorlistát soronként, azonosítóval és tartalommal keresi a naplóban, nem darabszámmal."""
        l = [('kh-1', 'sor_torles', 'a.tsv', 'régi', ''), ('kh-2', 'sor_beszuras', 'a.tsv', '', 'új')]
        n = [['proba-1', 'proba', 'csere', 'a.tsv', 'hely=1|sor_hash=x|lista_azon=kh-1', 'sor_torles', 'régi', '', ''],
             ['proba-2', 'proba', 'csere', 'a.tsv', 'hely=2|sor_hash=x|lista_azon=kh-2', 'sor_beszuras', '', 'új', '']]
        vissza = ['proba-3', 'proba', 'visszavonas', 'a.tsv', 'hely=2|sor_hash=x|lista_azon=kh-2', 'sor_torles', 'új', '', 'proba-2']

        def hibak(naplo):
            with tempfile.TemporaryDirectory() as d:
                ir(d, M + 'sorok.tsv', '# x\nazon\tmuvelet\ttabla\tregi\tuj\n' + ''.join('\t'.join(x) + '\n' for x in l))
                ir(d, M + 'naplo.tsv', '# x | lanc=proba\nazon\tlanc\tfajta\ttabla\tkulcs\tmezo\tregi\tuj\tvonatkozik\n' + ''.join('\t'.join(x) + '\n' for x in naplo))
                k = Z.Kor(d, 'proba', dict(LEIRAS, listak=[('sorok.tsv', 'proba', 'sorlista')]), 'x', 'y', d)
                k.proba = d
                return Z.lista_a_naploban(k)[0]
        self.assertEqual(hibak(n), [])
        for rossz in ([n[0], n[1][:4] + ['hely=2|sor_hash=x|lista_azon=ZZZ'] + n[1][5:]], [n[0], n[1][:7] + ['más', '']], n[:1], n + [vissza], n + [n[0]]):
            self.assertTrue(hibak(rossz), rossz)

    def test_nem_futo_teszt(self):
        """U7: a 0 kód és a kiírt szöveg magában nem bizonyíték."""
        fo = "if __name__ == '__main__':\n    "
        for forras, jo in (('def test_a():\n    assert False\n' + fo + "print('kész')\n", False),
                           ('def test_a():\n    assert True\n' + fo + "test_a()\n    print('kész')\n", True),
                           ('def test_a():\n    assert True\ndef test_b():\n    assert False\n' + fo + "test_a()\n    print('kész')\n", False),
                           ("def test_a():\n    assert True\nfor n, f in list(globals().items()):\n    if n[:5] == 'test_':\n        f()\nprint('kész')\n", True),
                           ('import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.fail()\n' + fo + "print('kész')\n", False),
                           ("print('kész')\n", False), ("assert 1\nprint('OK')\n", True), ("import sys\nprint('OK')\nsys.exit(0)\n", True)):
            with self.subTest(forras), tempfile.TemporaryDirectory() as d:
                ir(d, 'eszkozok/teszt_x.py', forras)
                self.assertEqual(Z.teszt_futas(d, 'eszkozok/teszt_x.py')[0], Z.ATMENT if jo else Z.NEM_MERHETO)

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
        # a jelzés a saját bekezdéspárjával; a `romlas` alakja a régi
        regi, uj = {'hu': 'c\na 1:1 2:2', 'en': 'b'}, {'hu': 'c\na 1:1', 'en': 'b'}
        self.assertEqual(Z.romlas_parok(o, 'H0001', regi, uj, Hiv(), tanu), [('hu', 'elveszett hivatkozás: 1', 'a 1:1 2:2', 'a 1:1')])
        self.assertEqual(Z.romlas(o, 'H0001', regi, uj, Hiv(), tanu), ['hu: elveszett hivatkozás: 1'])
        self.assertEqual(Z.romlas(o, 'H0001', regi, None, Hiv(), tanu), ['a blokk eltűnt'])
        self.assertEqual(Z.romlas_parok(o, 'H0001', regi, None, Hiv(), tanu), [('-', 'a blokk eltűnt', 'b\nc\na 1:1 2:2', '')])
        self.assertNotEqual(Z.jelzes_ujjlenyomat('H1', 'hu', 'j', 'a', 'b'), Z.jelzes_ujjlenyomat('H1', 'hu', 'j', 'a', 'c'))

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
                self.assertEqual(sorted(l['negy_szam']), sorted(x[1] for x in l['listak']))     # U9: egy lista sem maradhat mérés nélkül


class NegyBelso(unittest.TestCase):
    """A `negy_belso` mérőválasztása: a próbamásolat `sormero`-ja, ha illik, különben a `naplo` (F241-KI23.23)."""

    def fut(self, illik=None, jo=True):
        naplo = mock.Mock()
        naplo.negy_szam.return_value = (True, ['napló: 1/1'])
        t = types.SimpleNamespace(naplo=naplo, mero=None, alap_mero=None,
                                  minosegor=lambda lanc, gy: (True, 'MINŐSÉGŐR: OK'))
        if illik is not None:
            t.sormero = mock.Mock()
            t.sormero.illik.return_value = illik
            t.sormero.negy_szam.return_value = (jo, ['sor: 2/2'] + ([] if jo else ['sor p-1: R']))
        ki = io.StringIO()
        with mock.patch.dict(sys.modules, {'teszt_azonossag': t}), mock.patch.object(sys, 'path', list(sys.path)), \
                contextlib.redirect_stdout(ki):
            self.assertEqual(Z.negy_belso('gy', 'lxx'), 0)
        return t, Z.negy_ertekel(0, ki.getvalue())[0]

    def test_sormero_illik(self):
        t, negy = self.fut(illik=True)
        self.assertEqual(negy, (Z.ATMENT, 'sor: 2/2', ()))
        t.sormero.illik.assert_called_once_with('gy', 'lxx')
        t.sormero.negy_szam.assert_called_once_with('gy', 'lxx')
        t.naplo.negy_szam.assert_not_called()

    def test_sormero_nem_illik(self):
        t, negy = self.fut(illik=False)
        self.assertEqual(negy, (Z.ATMENT, 'napló: 1/1', ()))
        t.sormero.negy_szam.assert_not_called()
        t.naplo.negy_szam.assert_called_once()

    def test_nincs_sormero(self):
        t, negy = self.fut()
        self.assertEqual(negy, (Z.ATMENT, 'napló: 1/1', ()))
        t.naplo.negy_szam.assert_called_once()

    def test_sormero_hibas_eredmeny(self):
        t, negy = self.fut(illik=True, jo=False)
        self.assertEqual(negy, (Z.BUKOTT, 'sor: 2/2', ('sor p-1: R',)))
        t.naplo.negy_szam.assert_not_called()


class Lancjavitas(unittest.TestCase):
    """A valódi `LANCOK` folt- és parancslépései egy mesterséges repón."""

    def setUp(self):
        d = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(d.cleanup)
        self.g = d.name
        self.git('init', '-q')
        for k, v in (('user.name', 't'), ('user.email', 't@t'), ('core.autocrlf', 'false'), ('core.fsync', 'none')):
            self.git('config', k, v)

    def git(self, *a):
        return subprocess.run(['git', '-C', self.g] + list(a), check=True, capture_output=True, encoding='utf-8').stdout

    def folt(self, lanc, nev, cel, sor='x', regi=None):
        """Folt, amely a `cel` fájlt létrehozza, vagy a `regi` sorát `sor`-ra cseréli."""
        fej = '--- /dev/null\n+++ b/%s\n@@ -0,0 +1 @@\n' % cel if regi is None else \
            '--- a/%s\n+++ b/%s\n@@ -1 +1 @@\n-%s\n' % (cel, cel, regi)
        ir(self.g, Z.B + lanc + '/' + nev, fej + '+%s\n' % sor)

    def lepesek(self, lanc, fajtak=('folt', 'folt_ha_van', 'sajat_folt', 'lanc')):
        """A lánc megadott fajtájú lépéseit futtatja; -> az alkalmazott foltok."""
        self.git('add', '-A')
        self.git('commit', '-q', '--allow-empty', '-m', 'x')
        rovid = {n: dict(l, lepesek=[x for x in l['lepesek'] if x[0] in fajtak]) for n, l in Z.LANCOK.items()}
        k = Z.Kor(self.g, lanc, rovid[lanc], 'HEAD', 'HEAD', self.g)
        k.proba, k.foltok = self.g, []
        with mock.patch.dict(Z.LANCOK, rovid):
            for x in rovid[lanc]['lepesek']:
                Z._lep(k, rovid[lanc], x, [])
        return k.foltok

    def thayer(self):
        self.folt('thayer', 'folt/01_a.patch', 'uj.txt', 'b', regi='a')     # az előfolt fájljára épül

    def test_thayer_elofolt_elol(self):
        self.thayer()
        self.folt('thayer', 'folt/elotte/15_b.patch', 'uj.txt', 'a')
        self.assertEqual(self.lepesek('thayer'), ['15_b.patch', '01_a.patch'])
        self.assertIn('folt/elotte/*.patch', Z.LANCOK['thayer']['folt'])         # a beírt fán is ellenőrzött

    def test_thayer_elofolt_nelkul_es_hibas_elofolttal(self):
        ir(self.g, 'uj.txt', 'a\n')
        self.thayer()
        self.assertEqual(self.lepesek('thayer'), ['01_a.patch'])
        self.folt('thayer', 'folt/elotte/15_b.patch', 'uj.txt', 'c', regi='nincs ilyen')
        with self.assertRaisesRegex(Z.Allj, 'nem alkalmazható: 15_b'):
            self.lepesek('thayer')

    def test_thayer_kotelezo_folt_marad(self):
        self.folt('thayer', 'folt/elotte/15_b.patch', 'uj.txt', 'a')
        with self.assertRaisesRegex(Z.Allj, 'nincs ilyen folt'):
            self.lepesek('thayer')

    def test_thayer_hu_illeszt_a_tabla_napjaval(self):
        ir(self.g, 'eszkozok/bdb_jelolt/hu_illeszt.py', "import sys\nopen('adat/hivas.txt', 'w').write(' '.join(sys.argv[1:]))\n")
        ir(self.g, 'adat/bdb_szakasz_hu.tsv', '# GENERÁLT: eszkozok/bdb_jelolt/hu_illeszt.py --ts 2026-01-02 — x\nstrong\n')
        self.lepesek('thayer', ('parancs',))
        with open(os.path.join(self.g, 'adat', 'hivas.txt'), encoding='utf-8') as f:
            self.assertEqual(f.read(), '--ts 2026-01-02')

    def bdb(self):
        for n in ('tilto_lekerult', 'mert_tanuk', 'beolvaszt_egyenkent', 'szotar_hu_javitas'):
            self.folt('bdb_igehely', 'folt/%s.patch' % n, n + '.txt')

    def test_bdb_vart_ertekek_foltja(self):
        self.bdb()
        self.folt('bdb_igehely', 'folt/tesztek_varthato.patch', 'vart.txt')
        self.assertIn('tesztek_varthato.patch', self.lepesek('bdb_igehely'))

    def jel(self, gerinc_regi=None):
        self.bdb()
        for n in ('kieses_kapu', 'atvaltas', 'cimke', 'olvaso_elrejt'):
            self.folt('bdb_jel', 'folt/%s.patch' % n, n + '.txt')
        self.folt('bdb_jel', 'folt/teszt_gerinc.patch', 'vart.txt' if gerinc_regi else 'g.txt', 'b', regi=gerinc_regi)

    def test_bdb_jel_a_hianyzo_vart_foltot_nev_szerint_bukja(self):
        self.jel()
        with self.assertRaisesRegex(Z.Allj, 'nincs ilyen folt: .*bdb_igehely/folt/tesztek_varthato'):
            self.lepesek('bdb_jel')

    def test_bdb_jel_a_nem_illo_foltot_nev_szerint_bukja(self):
        ir(self.g, 'vart.txt', 'a\n')
        self.jel(gerinc_regi='a')                      # a `teszt_gerinc` a régi értéket várja, amelyet a várt értékek foltja átírt
        self.folt('bdb_igehely', 'folt/tesztek_varthato.patch', 'vart.txt', 'c', regi='a')
        with self.assertRaisesRegex(Z.Allj, 'nem alkalmazható: teszt_gerinc'):
            self.lepesek('bdb_jel')

    def test_bdb_vart_ertekek_foltja_a_sajat_lancban_kotelezo(self):
        self.bdb()
        with self.assertRaisesRegex(Z.Allj, 'nincs ilyen folt: .*tesztek_varthato'):
            self.lepesek('bdb_igehely')

    def test_bdb_hibas_vart_folt_buktat(self):
        self.bdb()
        self.folt('bdb_igehely', 'folt/tesztek_varthato.patch', 'mert_tanuk.txt', 'y', regi='nincs ilyen')
        with self.assertRaisesRegex(Z.Allj, 'nem alkalmazható: tesztek_varthato'):
            self.lepesek('bdb_igehely')

    def test_bdb_tobbi_folt_kotelezo(self):
        self.bdb()
        os.remove(os.path.join(self.g, *(Z.B + 'bdb_igehely/folt/mert_tanuk.patch').split('/')))
        with self.assertRaisesRegex(Z.Allj, 'nincs ilyen folt: .*mert_tanuk'):
            self.lepesek('bdb_igehely')

    def test_nyitott_kell_szakaszszam(self):
        nyitva = ('H4671/2', 'H8382/4', 'H3190/', 'H6213/15', 'H1931/13', 'H4758/5')     # a `nyitott.tsv` `sorszam`-a: szakaszszám
        v = mock.Mock(cellak={})
        sorok = [dict(strong=x.split('/')[0], szakasz=x.split('/')[1], regi='', uj='', ok='két tanú ellentmond') for x in nyitva]
        self.assertEqual(Z.szuro_nyitott(v, sorok, 'bdb_igehely')[0], [])
        for i, x in enumerate(nyitva):
            biztos = Z.szuro_nyitott(v, sorok[:i] + sorok[i + 1:], 'bdb_igehely')[0]
            self.assertEqual(biztos, ['%s: döntés szerint nyitott, de nincs a listán' % x])


class Szuro(unittest.TestCase):
    """A közös listaszűrő: minden tételre a két ellenőri kör valódi lelete (bukik vagy gyanú) és a javított alakja (átmegy)."""

    def setUp(self):
        d = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(d.cleanup)
        self.g = d.name
        # az „előtte” állapot git nélkül, a memóriából jön
        self.enterContext(mock.patch.object(Z, 'commit_szoveg', lambda _g, ref, rel: self.commit_szoveg(ref, rel)))
        for rel, t in (
                ('konkordancia/Konyv_normalizalo_tabla.tsv', 'STEPBible-rövidítés\tMagyar rövidítés\tTeljes magyar könyvnév\tForrás-alakok\n'
                 'Jer\tJer\tx\t\nSng\tÉn\tx\tCant, Songs\nLuk\tLuk\tx\t\nMic\tMik\tx\t\nEcc\tPréd\tx\t\n1Ki\t1Kir\tx\t1 Ki\n2Ch\t2Krón\tx\t\nMat\tMt\tx\t\n'),
                ('konkordancia/TAGNT_kivonat.tsv', 'Igehely\tStrong-szám\nMt 1:1\tG0976\nMt 1:2\tG0976\n'),
                ('konkordancia/TAHOT_kivonat.tsv', 'Igehely\tStrong-szám\nJer 8:2\tH6912\n'),
                ('konkordancia/Karoli_versmegfeleltetes.tsv', 'igehely_karoli\tigehely_mt\nJer 9:12\t9:11\n'),
                ('konkordancia/LXX_OS/wisdom.tsv', 'igehely_lxx\tstrong\nWisdom of Solomon 3:12\t1944\nWisdom of Solomon 3:13\t2919\n')):
            ir(self.g, rel, t)

    def commit_szoveg(self, ref, rel):
        if ref == 'MERT':
            if rel not in self.meresek:
                raise ValueError('nem olvasható')
            return self.meresek[rel]
        return self.elotte[rel]

    def tablak(self, cellak, i):
        """`cellak`: {(strong, szakasz): (angol előtte, angol utána, magyar előtte, magyar utána[, a fordítás hash-e])}"""
        sor = {'Thayer': [], 'BDB': []}
        ford = []
        for (st, n), c in cellak.items():
            sz = 'Thayer' if st[0] == 'G' else 'BDB'
            sor[sz].append('\t'.join((st, n, '', c[i])))
            h = c[4] if len(c) > 4 else hashlib.sha1(c[i].encode()).hexdigest()
            ford.append('\t'.join((sz, st, st, 'sz' + n, 'forditas_hu', c[2 + i], h)))
        for sz, rel in Z.SZOTAR_SZAKASZ.items():
            ir(self.g, rel, '\n'.join(['strong\tsorszam\tjel\tszoveg'] + sor[sz]) + '\n')
        ir(self.g, Z.FORDITASOK, '\n'.join(['# gyorsítótár', 'szotar\tstrong\tentry_id\tjelentes_szam\tmezo\tforditas_hu\tforras_hash'] + ford) + '\n')

    def szur(self, f, cellak, nyitott=(), lanc='thayer', **mezok):
        """Egy szűrő (biztos, gyanú) száma; minden megváltozott cellára egy listasor kerül, a `mezok` értékeivel."""
        self.tablak(cellak, 0)
        self.elotte = {}
        for rel in (Z.FORDITASOK, *Z.SZOTAR_SZAKASZ.values()):
            with open(os.path.join(self.g, *rel.split('/')), encoding='utf-8') as x:
                self.elotte[rel] = x.read()
        self.tablak(cellak, 1)
        sorok = []
        for (st, n), c in cellak.items():
            sz = 'Thayer' if st[0] == 'G' else 'BDB'
            for a, b, rel, kulcs, mezo in ((c[0], c[1], Z.SZOTAR_SZAKASZ[sz], 'strong=%s|sorszam=%s' % (st, n), 'szoveg'),
                                           (c[2], c[3], Z.FORDITASOK, 'szotar=%s|strong=%s|entry_id=%s|jelentes_szam=sz%s|mezo=forditas_hu' % (sz, st, st, n), 'forditas_hu')):
                if a != b:
                    sorok.append(dict(dict(tabla=rel, kulcs=kulcs, mezo=mezo, regi=a, uj=b, ok='x', tanuk='-', regi_proba='-', _sor='1'), **mezok))
        v = Z.Vegallapot(self.g, 'HEAD', [('lista', sorok)], 'MERT', 'naplok/BEOLVASZTAS/proba')
        return tuple(map(len, f(v, list(nyitott), lanc)[:2]))

    def test_tartomany(self):
        regi, hu = '(Bölcs 3:12 ( Bölcs 3:13 ); Bölcs 14:8>;', '(Bölcs %s; 14:8;'
        self.assertEqual(self.szur(Z.szuro_tartomany, {('G1944', '2'): ('x', 'x', regi, hu % '3:12–13')}), (1, 0))
        self.assertEqual(self.szur(Z.szuro_tartomany, {('G1944', '2'): ('x', 'x', regi, hu % '3:12 (3:13)')}), (0, 0))
        # mindkét versben ott a szó: valódi tartomány; tanú nélkül gyanú; zárójel nélküli felsorolásból lett tartomány rendben
        self.assertEqual(self.szur(Z.szuro_tartomany, {('G0976', '2'): ('x', 'x', 'Mt 1:1 (2);', 'Mt 1:1-2;')}), (0, 0))
        self.assertEqual(self.szur(Z.szuro_tartomany, {('G0976', '2'): ('x', 'x', 'Mt 9:1 (2);', 'Mt 9:1-2;')}), (0, 1))
        self.assertEqual(self.szur(Z.szuro_tartomany, {('G1944', '2'): ('x', 'x', 'Bölcs 3:12, 13;', 'Bölcs 3:12–13;')}), (0, 0))

    def test_mondat(self):
        cimszo = {('G2899', '2'): ('x', 'x', '(B. D. a kifejezésnél, ; Edersheim, Jesus the', '(B. D. a kifejezésnél, […]; Edersheim, Jesus the')}
        evszam = {('G2882', '2'): ('x', 'x', 'az akhájai háborúban, ; de egy évszázad', 'az akhájai háborúban, […]; de egy évszázad')}
        jo = {('G0565', '4'): ('x', 'x', 'Mt 26:36; Mt 27:5 (), ; Luk 5:14. b.', 'Mt 26:36; Mt 27:5 (), […]; Luk 5:14. b.')}
        self.assertEqual(self.szur(Z.szuro_mondat, cimszo), (0, 1))
        self.assertEqual(self.szur(Z.szuro_mondat, evszam), (0, 1))
        self.assertEqual(self.szur(Z.szuro_mondat, jo), (0, 0))
        # név szerint nyitott hely nem gyanú; más lánc nem ír mondatot
        self.assertEqual(self.szur(Z.szuro_mondat, cimszo, [{'strong': 'G2899', 'szakasz': '2', 'uj': ', […];'}]), (0, 0))
        self.assertEqual(self.szur(Z.szuro_mondat, cimszo, lanc='bdb_jel'), (0, 0))

    def test_osszetapadt(self):
        self.assertEqual(self.szur(Z.szuro_osszetapadt, {('G4407', '2'): ('ἀστήρ πρωι', 'ἀστήρ πρωι ὁ πρωινός', 'csillag πρωιὁ πρωινός', 'csillag πρωιὁ πρωινός')}), (1, 0))
        self.assertEqual(self.szur(Z.szuro_osszetapadt, {('G4407', '2'): ('ἀστήρ πρωι', 'ἀστήρ πρωι ὁ πρωινός', 'csillag πρωιὁ πρωινός', 'csillag πρωι ὁ πρωινός')}), (0, 0))
        # a lista írta latin–görög és héber tapadás; a régebbi csak gyanú
        self.assertEqual(self.szur(Z.szuro_osszetapadt, {('G4404', '2'): ('ἅμα Mat 20:1', 'ἅμα πρωιMat 20:1', 'x', 'x')}), (1, 0))
        self.assertEqual(self.szur(Z.szuro_osszetapadt, {('H4478', '2'): ('accusative אֲ', 'accusativeהֶאֱכִילְךָ', 'x', 'x')}), (1, 0))
        # U11: a már az alapon is tapadt hely a szórendcsere után is régi; de új helyen, másik szóhoz vagy másodszor tapadó szó a listáé
        f = lambda a, b: self.szur(Z.szuro_osszetapadt, {('H1241', '4'): (a, b, 'x', 'x')})  # noqa: E731
        self.assertEqual(f('14; בָקָר מִקְנֵהpossession of', '14; מִקְנֵה בָקָרpossession of'), (0, 1))
        self.assertEqual(f('read probablyצעירה אחרת fo', 'read probablyאחרת צעירה fo'), (0, 1))
        self.assertEqual(f('14; בָקָר מִקְנֵהpossession of', '14; מִקְנֵה possession בָקָרof'), (1, 0))
        self.assertEqual(f('14; בָקָר מִקְנֵהpossession of', '14; possessionמִקְנֵה בָקָר of'), (1, 0))
        self.assertEqual(f('מִקְנֵהGen 1:1; Gen 2:2', 'מִקְנֵהGen 1:1; בָקָרGen 2:2'), (1, 1))
        self.assertEqual(self.szur(Z.szuro_osszetapadt, {('G4102', '8'): ('πιστόςet a', 'πιστόςet b', 'x', 'x')}), (0, 1))

    def test_hash(self):
        c = {('G4151', '6'): ('a', 'ab', 'x', 'x', hashlib.sha1(b'a').hexdigest()), ('G3778', '4'): ('c', 'c', 'y', 'y', '0' * 40), ('G0001', '1'): ('d', 'd', 'z', 'z')}
        self.assertEqual(self.szur(Z.szuro_hash, c), (2, 0))        # a lista után elavult, és a régen elavult is
        self.assertEqual(self.szur(Z.szuro_hash, {('G4151', '6'): ('a', 'ab', 'x', 'x', hashlib.sha1(b'ab').hexdigest())}), (0, 0))

    def test_proba(self):
        c = {('H8609', '3'): ('Eccl 3:6; x', 'Eccl 3:7; y', 'x', 'x')}
        for proba, vart in (('hibas::Préd 3:7::nem_keresheto: nem héber szó változik', (1, 0)), ('hibas::Préd 3:6::gepi', (0, 1)),
                            ('hibas::Préd 3:7::gepi', (0, 0)), ('nem_eldontheto::Préd 3:7::nem_keresheto: x::kezi: a | 2026-12-24 | b c d', (0, 0))):
            self.assertEqual(self.szur(Z.szuro_proba, c, regi_proba=proba), vart, proba)
        self.assertEqual(self.szur(Z.szuro_proba, {('H2450', '7'): ('Jer 9:11 x', 'Jer 9:11 y', 'x', 'x')}, regi_proba='hibas::Jer 9:12::gepi'), (0, 0))

    def test_mert_proba(self):
        """U13: a `nem_keresheto` csak a vizsgált commitban álló, a listasorral egyező mérési sorral elfogadott."""
        c = {('H0251', '7'): ('Joel 7:10', 'Zech 7:10', 'x', 'x')}
        ut_, fej = M + 'proba_meres.tsv', 'sorkulcs\ttabla\tkulcs\tmezo\tregi\tuj\tmit_mert\teredmeny\tproveniencia\n'
        jo = ['m1', 'adat/bdb_szakaszok.tsv', 'strong=H0251|sorszam=7', 'szoveg', 'Joel 7:10', 'Zech 7:10', 'a szó a régi helyen nincs, az újon ott van', 'hibas', PROV]
        alak = 'hibas::Jóel 7:10::nem_keresheto: merve: %s#%s'

        def f(tabla, proba=alak % (ut_, 'm1')):
            self.meresek = tabla if isinstance(tabla, dict) else {ut_: '# p\n' + fej + ''.join('\t'.join(s) + '\n' for s in tabla)}
            return self.szur(Z.szuro_proba, c, regi_proba=proba)
        self.assertEqual(f([jo]), (0, 0))
        rossz = [f({}), f([]), f([jo, jo]), f([jo], alak % (ut_, 'm2')), f([jo], alak % ('naplok/BEOLVASZTAS/mas/proba_meres.tsv', 'm1')),
                 f([jo], alak % (M + '../proba/proba_meres.tsv', 'm1')), f([jo], 'hibas::Jóel 7:10::nem_keresheto: nem héber szó változik'),
                 f({ut_: ''})]
        for i, ertek in ((1, 'adat/x.tsv'), (2, 'strong=H0251|sorszam=8'), (3, 'jel'), (4, 'Joel 7:11'), (5, 'Zech 7:11'), (6, ''), (7, 'jo'), (7, 'nem_merheto'), (8, '')):
            rossz.append(f([jo[:i] + [ertek] + jo[i + 1:]]))
        self.assertEqual(set(rossz), {(1, 0)}, rossz)

    def test_kettozott(self):
        for a, b in (('15:15Jer 8:2', '15:15Jer Jer 8:2'), ('ct 4:8', 'ct Song 4:8'), ('MI 1:11', 'MI Micah 1:11'), ('EC 1:17', 'EC Eccl 1:17'),
                     ('1 k 7:1', '1 k 1Kin 7:1'), ('2 h 26:20', '2 h 2Chr 26:20')):
            self.assertEqual(self.szur(Z.szuro_kettozott, {('H6912', '5'): (a, b, 'x', 'x')}), (1, 0), b)
        for b in ('15:15; Jer 8:2', 'in Jer 8:2', 'pl. Préd 1:1', 'L Luk 12:27', 'Song 4:8; Eccl 1:17', 'cf. Luk 5:14'):
            self.assertEqual(self.szur(Z.szuro_kettozott, {('H6912', '5'): ('x', b, 'x', 'x')}), (0, 0), b)

    def test_nyitott(self):
        c = {('H0739', '2'): ('régi', 'új', 'x', 'x'), ('H7580', '4'): ('marad Joel 3:16', 'marad Joel 3:16', 'x', 'x')}
        n = lambda **k: [dict(dict(strong='H7580', szakasz='4', regi='Joel 3:16', uj='Joel 4:16', ok='két tanú ellentmond', nyelv='angol'), **k)]  # noqa: E731
        f = lambda s, lanc='thayer': self.szur(Z.szuro_nyitott, c, s, lanc)  # noqa: E731
        self.assertEqual(f(n()), (0, 0))
        self.assertEqual(f(n(ok='ELÁRVULT ÍTÉLET: a mai jelöltek közt nincs ilyen sor')), (1, 0))
        self.assertEqual(f(n(ok='')), (1, 0))
        self.assertEqual(f(n(strong='H0739', szakasz='2', regi='régi', uj='új')), (1, 0))      # már rendezett
        self.assertEqual(f(n(regi='Joel 9:9')), (0, 1))
        kell = Z.NYITOTT_KELL['bdb_igehely']
        self.assertEqual(f(n(), 'bdb_igehely'), (len(kell), 0))
        mind = [n(strong=x.split('/')[0], szakasz=x.split('/')[1], regi='', uj='')[0] for x in kell]
        self.assertEqual(f(mind, 'bdb_igehely'), (0, 0))

    def test_tanuidezet(self):
        def f(regi, uj, tanuk, ok='x'):
            return self.szur(Z.szuro_tanuidezet, {('G3796', '3'): ('x', 'x', regi, uj)}, tanuk=tanuk, ok=ok)
        self.assertEqual(f('עֶבֶר', 'עֶרֶב', 'ATEMELT::heber_betu ;; MACULA_HEBER::1Kir 10:15::nem_dont::עֶ֖רֶב'), (0, 1))
        self.assertEqual(f('עֶבֶר', 'עֶרֶב', 'MACULA_HEBER::1Móz 24:11::igazol::עֶ֖רֶב'), (0, 0))
        self.assertEqual(f('הָאִישׁ זֶה', 'זֶה הָאִישׁ', 'TAHOT::1Móz 24:11::igazol::הַ'), (0, 1))                 # egybetűs
        self.assertEqual(f('הַתּודָה זֶבַח', 'זֶבַח הַתּודָה', 'TAHOT::3Móz 7:12::igazol::זֶ֣בַח'), (0, 1))          # egy szó nem sorrend
        self.assertEqual(f('הַתּודָה זֶבַח', 'זֶבַח הַתּודָה', 'TAHOT::3Móz 7:12::igazol::זֶ֣בַח הַתּוֹדָ֔ה'), (0, 0))
        self.assertEqual(f('אָב', 'אֵם', 'TAHOT::3Móz 7:12::igazol::שָׁלוֹם'), (0, 1))                              # más szó
        # U12: a ψ a Zsoltárok jele, a „פ׳” rövidítés, a hivatkozásos idézet teljes; a puszta betű és a más szó rövidítése gyanú marad
        ig = lambda i: f('Hós 7:7; 3:6', 'Hós 7:7; 3:5', 'SEFARIA_BDB::a.json::igazol::' + i, 'igehely')  # noqa: E731
        self.assertEqual(ig('Ho 7:7 ψ 3:5'), (0, 0))
        self.assertEqual(ig('ψ 3:7'), (0, 1))
        self.assertEqual(ig('ב loc. Gn 3:5'), (0, 0))
        self.assertEqual(f('פָּנִים אֶל', 'אֶל פָּנִים', 'SEFARIA_BDB::a.json::igazol::אֶל פ׳'), (0, 0))
        self.assertEqual(f('פָּנָם', 'פָּנִיךָ', 'SEFARIA_BDB::a.json::igazol::פ׳'), (0, 0))
        self.assertEqual(f('פָּנָם', 'פָּנִיךָ', 'SEFARIA_BDB::a.json::igazol::שׁ׳'), (0, 1))
        self.assertEqual(f('פָּנָם', 'פָּנִיךָ', 'TAHOT::3Móz 7:12::igazol::פ'), (0, 1))
        self.assertEqual(f('Mik 2:2; 5:4', 'Mik 2:2; 2:4', 'SEFARIA_BDB::a.json::igazol::sim.) Ru 2:2', 'igehely'), (0, 1))
        self.assertEqual(f('Mik 2:2; 5:4', 'Mik 2:2; 2:4', 'SEFARIA_BDB::a.json::igazol::Mi 2:2, 4', 'igehely'), (0, 0))

    def test_latin_cim(self):
        for bal, vart in (('Fritzsche, Quaest. ', (0, 1)), ('Schol. ad ', (0, 1)), ('így írja ', (0, 0))):
            with self.subTest(bal):
                c = {('G2532', '17'): ('x', 'x', bal + 'Lucian, o. 9', bal + 'Lukianosz, o. 9')}
                self.assertEqual(self.szur(Z.szuro_latin_cim, c, regi='Lucian', uj='Lukianosz'), vart)

    def test_tetelek_es_atnezes(self):
        self.szur(Z.szuro_mondat, {('G2899', '2'): ('x', 'x', 'a kifejezésnél, ; Edersheim', 'a kifejezésnél, […]; Edersheim')})
        sor = dict(tabla=Z.FORDITASOK, kulcs='szotar=Thayer|strong=G2899|entry_id=G2899|jelentes_szam=sz2|mezo=forditas_hu', mezo='forditas_hu', regi=', ;',
                   uj=', […];', ok='jel', tanuk='-', regi_proba='-', _sor='1')
        v = Z.Vegallapot(self.g, 'HEAD', [('lista', [sor])])
        nev = '10. szűrő: hamis „kiesett igehely” mondat'
        t = {x.nev: x for x in Z.szuro_tetelek(v, [], 'thayer')}
        self.assertEqual({n for n, x in t.items() if x.allapot != Z.ATMENT}, {nev})
        self.assertEqual((t[nev].allapot, Z.vegeredmeny([t[nev]])), (Z.GYANU, Z.BUKOTT))
        azon = t[nev].jelek[0].split('[')[1].split(']')[0]
        atnezett = dict(szuro=nev, azon=azon, itelet='jo', indok='a kiesett elem igehely volt', atnezte='olvasó')
        t = {x.nev: x.allapot for x in Z.szuro_tetelek(v, [], 'thayer', [atnezett])}
        self.assertEqual(set(t.values()), {Z.ATMENT})
        for rossz in (dict(atnezett, azon='0' * 12), dict(atnezett, indok='jó'), dict(atnezett, atnezte='')):
            t = {x.nev: x.allapot for x in Z.szuro_tetelek(v, [], 'thayer', [rossz])}
            self.assertEqual((t['11. átnézett gyanúk listája'], t[nev]), (Z.BUKOTT, Z.GYANU))
        # a hibára futó szűrő nem átmenés
        with mock.patch.object(Z, 'SZUROK', (('10. szűrő: x', lambda *a: 1 / 0),)):
            self.assertEqual(Z.szuro_tetelek(v, [], 'thayer')[0].allapot, Z.NEM_MERHETO)


if __name__ == '__main__':
    unittest.main()
