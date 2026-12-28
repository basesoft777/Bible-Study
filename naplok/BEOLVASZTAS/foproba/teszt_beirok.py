#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_beirok.py — a főpróba beíróinak és vezérszkriptjének védelmei eldobható kis repón (F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/teszt_beirok.py
    FOPROBA_KOD=<mappa> python …/teszt_beirok.py          ugyanaz egy másik kódváltozaton (a bukó próba igazolása)

A tételszámok a beírók független ellenőrzésének leletei (2026-12-27). A kis repó a munkafa tíz adatfájlja és a két rögzített fej listái."""
import argparse
import contextlib
import importlib.util
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))
KOD = os.path.abspath(os.environ.get('FOPROBA_KOD') or ITT)
REL = 'naplok/BEOLVASZTAS/foproba/'
OKOK, PROZA = 'naplok/KI16_7_ELOKESZITES/', 'naplok/KI16_8_ELOKESZITES/'
LISTAK = {('6485141de', OKOK): ('csere.tsv', 'okok_csere.tsv', 'arva_olvasoi_indoklasok.tsv', 'blokk_csere.tsv'),
          ('f8d33a9df', PROZA): ('javasolt_mondatok.tsv', 'pr1349.tsv', 'n218.tsv')}
BLOKK = 'naplok/F123_teljesseg_HAMART-001_blokkok.tsv'
ADAT = ('adat/jeloltek.tsv', 'adat/elutasitasi_okok.tsv', 'adat/olvasoi_indoklasok.tsv', 'adat/elofordulasok.tsv', 'adat/olvasoi_nevtabla.tsv',
        'motivumok/HAMART-001.md', 'motivumok/ISTENTISZT-001.md', BLOKK, 'naplok/F123_teljesseg_ALVIL-001_blokkok.tsv',
        'naplok/F239_U1_TEREMT-001_teljesseg_blokkok.tsv')


def show(ut):
    r = subprocess.run(['git', '-C', GY, 'show', ut], capture_output=True)
    return r.stdout.decode('utf-8') if not r.returncode else None


@unittest.skipUnless(all(show('%s:%sATADO.md' % k) for k in LISTAK), 'a rögzített fejek nincsenek a repóban')
class Vedelem(unittest.TestCase):

    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.d, ignore_errors=True)
        for x in ADAT:
            self.ir(x, show('HEAD:' + x))
        for (fej, mappa), nevek in LISTAK.items():
            for x in nevek:
                self.ir(mappa + x, show('%s:%s%s' % (fej, mappa, x)))
        for x in os.listdir(KOD):
            if x.endswith(('.py', '.tsv')):
                os.makedirs(os.path.join(self.d, *REL.split('/')), exist_ok=True)
                shutil.copy(os.path.join(KOD, x), os.path.join(self.d, *REL.split('/'), x))

    def ut(self, rel):
        return os.path.join(self.d, *rel.split('/'))

    def ir(self, rel, szoveg):
        os.makedirs(os.path.dirname(self.ut(rel)), exist_ok=True)
        with open(self.ut(rel), 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)

    def olvas(self, rel):
        with open(self.ut(rel), encoding='utf-8', newline='') as f:
            return f.read()

    def fut(self, szkript, *argv):
        r = subprocess.run([sys.executable, '-B', self.ut(REL + szkript)] + list(argv), cwd=self.d, capture_output=True)
        return r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')

    def modul(self, nev):
        sys.modules.pop('lista_meret', None)
        spec = importlib.util.spec_from_file_location('proba_' + nev, self.ut(REL + nev + '.py'))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m

    def git(self, *argv):
        subprocess.run(['git', '-C', self.d, '-c', 'user.name=proba', '-c', 'user.email=proba@example.invalid', '-c', 'core.autocrlf=false']
                       + list(argv), check=True, capture_output=True)

    def repo(self):
        self.git('init', '-q')
        for k, v in (('user.name', 'proba'), ('user.email', 'proba@example.invalid'), ('core.autocrlf', 'false')):
            self.git('config', k, v)
        self.git('add', '-A')
        self.git('commit', '-q', '-m', 'alap')

    def futas(self, m, *allapot, proba=True, **mas):
        """Egy Futas a kis repón; `allapot`: a kész fázisok (lépés, fázis) a mai fejjel."""
        munka = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, munka, ignore_errors=True)
        f = m.Futas(argparse.Namespace(**dict(dict(munka=munka, proba=proba, modell='próba', iro='próba', csak_iras=False, sor_nelkul=True,
                                                      probaitelet=False, pr_cim=None, db=None), **mas)))
        for l, fz in allapot:
            f.rogzit(l, fz, 0)
        return f

    # ------------------------------------------------------------------ 1. tétel: üres vagy csonka lista
    def csonkan(self, szkript, argv, mappa, nevek):
        for nev in nevek:
            eredeti = self.olvas(mappa + nev)
            sorok = eredeti.split('\n')
            fej = next(i for i, x in enumerate(sorok) if x and not x.startswith('#'))
            for mi, szoveg in (('üres', ''), ('csak fejléc', '\n'.join(sorok[:fej + 1]) + '\n'),
                               ('csonka', '\n'.join(eredeti.rstrip('\n').split('\n')[:-1]) + '\n')):
                self.ir(mappa + nev, szoveg)
                elotte = {x: self.olvas(x) for x in ADAT}
                kod, ki = self.fut(szkript, *argv, '--ir')
                with self.subTest(lista=nev, eset=mi):
                    self.assertNotEqual(kod, 0, ki)
                    self.assertEqual({x: self.olvas(x) for x in ADAT}, elotte)
                for x, s in elotte.items():
                    self.ir(x, s)
            self.ir(mappa + nev, eredeti)

    def test_1_karoli_halo_csonka_lista(self):
        self.csonkan('beir_karoli_halo.py', [], OKOK, LISTAK['6485141de', OKOK])

    def test_1_proza_csonka_lista(self):
        self.csonkan('beir_proza.py', ['--ts', '2026-12-27'], PROZA, LISTAK['f8d33a9df', PROZA])

    def test_1_vezerlo_csonka_lista(self):
        """A vezérlő akkor is megáll, ha a csonka lista a rögzített fejen is ugyanaz."""
        self.ir(PROZA + 'n218.tsv', '\n'.join(self.olvas(PROZA + 'n218.tsv').rstrip('\n').split('\n')[:-1]) + '\n')
        t = self.olvas(REL + 'bemenetek.tsv')
        self.ir(REL + 'bemenetek.tsv', re.sub(r'(?m)^(proza\t[^\t]*\t)[^\t]*', r'\1HEAD', t))
        self.repo()
        m = self.modul('foproba')
        with self.assertRaisesRegex(m.Allj, 'n218'), contextlib.redirect_stdout(io.StringIO()):
            self.futas(m).lista_blobok('proza')

    def test_1_vart_darabszam(self):
        """Hiánytalan sorszámú, de más megoszlású lista: a záró sor írás előtt nem a várt."""
        s = self.olvas(OKOK + 'csere.tsv')
        self.ir(OKOK + 'csere.tsv', re.sub(r'(?m)^uj\t', 'megmarad\t', s, count=1))
        elotte = {x: self.olvas(x) for x in ADAT}
        kod, ki = self.fut('beir_karoli_halo.py', '--ir')
        self.assertNotEqual(kod, 0, ki)
        self.assertIn('nem a várt darabszám', ki)
        self.assertEqual({x: self.olvas(x) for x in ADAT}, elotte)

    # ------------------------------------------------------------------ 7. tétel: a teljes régi sor
    def test_7_teljes_regi_sor(self):
        """A kulcson kívüli mező (`dontes`, `karoli_szo`, `datum`) változása is megállít, írás nélkül."""
        fej, sorok = None, self.olvas('adat/jeloltek.tsv').split('\n')
        r = [x.split('\t') for x in self.olvas(OKOK + 'csere.tsv').split('\n') if x and not x.startswith('#')]
        r = dict(zip(r[0], r[1]))
        for i, x in enumerate(sorok):
            m = x.split('\t')
            if fej is None and x and not x.startswith('#'):
                fej = m
            elif fej and len(m) == len(fej) and (m[fej.index('id')], m[fej.index('igehely')]) == (r['id'], r['regi_igehely']):
                hol = i
        for mezo in ('dontes', 'karoli_szo', 'datum'):
            m = sorok[hol].split('\t')
            m[fej.index(mezo)] += 'X'
            self.ir('adat/jeloltek.tsv', '\n'.join(sorok[:hol] + ['\t'.join(m)] + sorok[hol + 1:]))
            elotte = {x: self.olvas(x) for x in ADAT}
            kod, ki = self.fut('beir_karoli_halo.py', '--ir')
            with self.subTest(mezo=mezo):
                self.assertNotEqual(kod, 0, ki)
                self.assertIn('a teljes régi sor nem', ki)
                self.assertEqual({x: self.olvas(x) for x in ADAT}, elotte)
            for x, s in elotte.items():
                self.ir(x, s)

    # ------------------------------------------------------------------ 2. tétel: nem egyedi horgony
    def test_2_ketertelmu_horgony(self):
        self.ir('t.tsv', 'k\te\nA\t1\n# ---\nB\t1\n# ---\nC\t1\n')
        self.ir('f.patch', '--- a/t.tsv\n+++ b/t.tsv\n@@ -4,3 +4,4 @@\n B\t1\n # ---\n+UJ\t1\n C\t1\n')
        elotte = self.olvas('t.tsv')
        kod, ki = self.fut('sorfolt.py', self.ut('f.patch'), 't.tsv', '--gyoker', self.d, '--ir')
        self.assertEqual(kod, 1, ki)
        self.assertIn('2-szer áll', ki)
        self.assertEqual(self.olvas('t.tsv'), elotte)

    def test_2_egyedi_horgony(self):
        """Ellenpróba: egyedi horgonynál beír; a táblából hiányzó környezeti sort átlépi."""
        self.ir('t.tsv', 'k\te\nA\t1\nC\t1\n')
        self.ir('f.patch', '--- a/t.tsv\n+++ b/t.tsv\n@@ -2,3 +2,4 @@\n A\t1\n B\t1\n+UJ\t1\n C\t1\n')
        kod, ki = self.fut('sorfolt.py', self.ut('f.patch'), 't.tsv', '--gyoker', self.d, '--ir')
        self.assertEqual((kod, self.olvas('t.tsv')), (0, 'k\te\nA\t1\nUJ\t1\nC\t1\n'), ki)

    # ------------------------------------------------------------------ 5. tétel: minden bemenet a rögzített fejhez kötve
    def test_5_minden_lista_kotott(self):
        fej = {x.split('\t')[0]: x.split('\t')[2] for x in self.olvas(REL + 'bemenetek.tsv').split('\n') if x and not x.startswith('#')}
        kotve = {(fej[x.split('\t')[1]], x.split('\t')[2]) for x in self.olvas(REL + 'listak.tsv').split('\n')
                 if x and not x.startswith('#') and x.split('\t')[1] in fej}
        self.assertEqual({(f, m + x) for (f, m), nevek in LISTAK.items() for x in nevek} - kotve, set())

    # ------------------------------------------------------------------ 6. tétel: visszaolvasás, blokklisták a jegyzékben
    def test_6_karoli_halo_visszaolvasas(self):
        elotte = {x: self.olvas(x).split('\n') for x in ADAT}
        kod, ki = self.fut('beir_karoli_halo.py', '--ir')
        self.assertEqual(kod, 0, ki)
        self.assertIn('visszaolvasva, eltérés: 0', ki)
        m = self.modul('beir_karoli_halo')
        self.assertEqual(m.visszaolvas(elotte), [])
        for x in ('adat/jeloltek.tsv', 'adat/elutasitasi_okok.tsv', 'adat/olvasoi_indoklasok.tsv', BLOKK):
            jo = self.olvas(x)
            self.ir(x, '\n'.join(elotte[x]))         # mintha ez az egy fájl nem íródott volna ki
            self.assertTrue([y for y in m.visszaolvas(elotte) if y.startswith(x)], x)
            self.ir(x, jo)

    def test_6_proza_visszaolvasas(self):
        elotte = {x: self.olvas(x) for x in ADAT}
        kod, ki = self.fut('beir_proza.py', '--ts', '2026-12-27', '--ir')
        self.assertEqual(kod, 0, ki)
        self.assertIn('visszaolvasva, eltérés: 0', ki)
        m = self.modul('beir_proza')
        for x in ('motivumok/HAMART-001.md', 'motivumok/ISTENTISZT-001.md', 'adat/elofordulasok.tsv', 'adat/olvasoi_nevtabla.tsv'):
            jo = self.olvas(x)
            self.ir(x, elotte[x])
            self.assertTrue([y for y in m.visszaolvas('2026-12-27') if y.startswith(x)], x)
            self.ir(x, jo)

    def test_6_blokklista_a_jegyzekben(self):
        self.repo()
        m = self.modul('foproba')
        with contextlib.redirect_stdout(io.StringIO()):
            f = self.futas(m, ('adatok', 'bemenet'))
            f.lepes, m.ALAPLAP = 'adatok', f.fej()
            self.ir(BLOKK, self.olvas(BLOKK) + '# proba\n')
            f.commit('próba')
            f.zaras()
        self.assertIn('\t' + BLOKK, self.olvas(REL + 'jegyzek/adatok.tsv'))

    # ------------------------------------------------------------------ „Gyanú”: idegen fájl a commitban
    def test_gyanu_proza_iras_tiszta_fan(self):
        self.repo()
        m = self.modul('foproba')
        hivva = []
        m.Futas.iras_proza = m.Futas.iras_proza_zar = lambda _f: hivva.append(1)
        with contextlib.redirect_stdout(io.StringIO()):
            f = self.futas(m, ('jeloles', 'zaras'), ('proza', 'bemenet'))
            self.ir('naplok/idegen.md', 'x\n')
            with self.assertRaisesRegex(m.Allj, 'idegen'):
                m.lepes(f, 'proza', 'iras')
            self.assertEqual(hivva, [])
            os.remove(self.ut('naplok/idegen.md'))
            self.ir(REL + 'proza_elfogad.txt', 'HM001\n')          # az ítélő fájlja szabad
            self.assertEqual(m.lepes(f, 'proza', 'iras'), 0)
        self.assertTrue(hivva)

    def test_gyanu_commit_csak_a_vart_fajlt(self):
        self.repo()
        m = self.modul('foproba')
        with contextlib.redirect_stdout(io.StringIO()):
            f = self.futas(m)
            f.lepes, elotte = 'proza', f.fej()
            self.ir('idegen.txt', 'x\n')
            self.ir('adat/jeloltek.tsv', self.olvas('adat/jeloltek.tsv') + '# proba\n')
            with self.assertRaisesRegex(m.Allj, 'idegen'):
                f.commit('próba')
            self.assertEqual(f.fej(), elotte)

    # ------------------------------------------------------------------ az összeillesztés: folt a rögzített fejen, mentés, egyetlen push
    def test_szal_foltja(self):
        self.repo()
        t = self.olvas(REL + 'bemenetek.tsv')
        self.ir(REL + 'bemenetek.tsv', re.sub(r'(?m)^(ismert\t[^\t]*\t)[^\t]*\t[^\t]*', r'\1HEAD\tp.patch', t))
        nev = PROZA + 'n218.tsv'
        elso, masodik = self.olvas(nev).split('\n')[:2]
        self.ir(REL + 'p.patch', '--- a/%s\n+++ b/%s\n@@ -1,2 +1,2 @@\n-%s\n+UJ\n %s\n' % (nev, nev, elso, masodik))
        m = self.modul('foproba')
        f = self.futas(m)
        self.assertEqual(f.git('show', '%s:%s' % (f.fa('ismert'), nev)).split('\n')[0], 'UJ')
        self.assertEqual((self.olvas(nev).split('\n')[0], f.fa('proza')), (elso, f.szal('proza')['fej']))      # a munkafa nem változik; folt nélkül maga a fej
        self.ir(REL + 'p.patch', self.olvas(REL + 'p.patch').replace('-' + elso, '-MAS'))
        with self.assertRaisesRegex(m.Allj, 'nem megy fel'):
            self.futas(m).fa('ismert')

    def test_vart_allapot(self):
        self.ir(REL + 'VART_ALLAPOT.tsv', '# x\nlepes\ttabla\tsor\tsha1\na\tt1\t1\taa\na\tt2\t1\tbb\n')
        self.ir(REL + 'vart_allapot_futolap.tsv', 'lepes\ttabla\tsor\tsha1\na\tt2\t2\tcc\nb\tt1\t3\tdd\n')
        self.repo()
        with contextlib.redirect_stdout(io.StringIO()):
            self.futas(self.modul('foproba')).vart_allapot()
        self.assertEqual(self.olvas(REL + 'VART_ALLAPOT.tsv'), '# x\nlepes\ttabla\tsor\tsha1\na\tt1\t1\taa\na\tt2\t2\tcc\nb\tt1\t3\tdd\n')

    def test_koztes_push_nincs(self):
        """A lépés zárása az éles menetben sem tol ki: git bundle-ba ment, és abból a lánc visszaállítható."""
        self.repo()
        m = self.modul('foproba')
        with contextlib.redirect_stdout(io.StringIO()):
            f = self.futas(m, proba=False)
            m.ALAPLAP = f.fej()
            f.rogzit('a', 'bemenet', 0)
            f.lepes = 'a'
            self.ir(BLOKK, self.olvas(BLOKK) + '# proba\n')
            f.commit('próba')
            f.fut = lambda nev, *_a, **_k: self.fail('külső parancs a zárásban: ' + nev)
            f.zaras()
        self.git('fetch', '-q', os.path.join(f.m, 'mentes.bundle'), 'HEAD')
        self.assertEqual(f.git('rev-parse', 'FETCH_HEAD').strip(), f.fej())

    def test_probaitelet(self):
        """A száraz menet ítélet-helyettese: a mintába kimondott próbaérték kerül, a mért párok a munkamappába; éles menetben nem adható."""
        minta = 'naplok/MINOSEG_meres/vak_ki16_7.tsv'
        self.ir(minta, 'fajl\tkulcs\titelet\titelo\tmegjegyzes\tiro\nt\tk1\t\t\t\tx\nt\tk2\tjo\tember\t\tx\n')
        self.ir('eszkozok/minoseg/minoseg.py', 'import sys\nif "u:M5=7-ab" in sys.argv:\n    open("naplok/MINOSEG_meres/alap.tsv", "w").write(" ".join(sys.argv[2:]))\n'
                'else:\n    print("  rogzit --elfogad \\"u:M5=7-ab\\" --indok \\"…\\"")\n    sys.exit(1)\n')
        self.repo()
        m = self.modul('foproba')
        with contextlib.redirect_stdout(io.StringIO()):
            f = self.futas(m, probaitelet=True)
            f.lepes = 'adatok'
            self.assertEqual(f.minoseg(), 0)
        sorok = [x.split('\t') for x in self.olvas(minta).split('\n')]
        self.assertEqual([sorok[1][2:4], sorok[2][2:4]], [['jo', m.PROBAITELO], ['jo', 'ember']])
        with open(os.path.join(f.m, 'parok_uj.tsv'), encoding='utf-8') as g:
            self.assertEqual(g.read(), 'lepes\tpar\tmert\tjegyzekben\nadatok\tu:M5\t7-ab\t-\n')
        self.assertIn('nem jóváhagyás', self.olvas('naplok/MINOSEG_meres/alap.tsv'))
        r = subprocess.run([sys.executable, '-B', self.ut(REL + 'foproba.py'), 'allapot', '--munka', f.m, '--probaitelet'], capture_output=True)
        self.assertEqual(r.returncode, 2)

    def test_kitol(self):
        """Push csak a teljes lánc után, és csak zöld kapunál."""
        self.ir('eszkozok/push_elott.py', 'import sys\nsys.exit(1)\n')
        self.repo()
        tav = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tav, ignore_errors=True)
        subprocess.run(['git', 'init', '-q', '--bare', tav], check=True, capture_output=True)
        self.git('remote', 'add', 'origin', tav)
        m = self.modul('foproba')

        def tavoli():
            return subprocess.run(['git', '-C', tav, 'for-each-ref'], capture_output=True).stdout
        with contextlib.redirect_stdout(io.StringIO()):
            f = self.futas(m, *[(l, 'zaras') for l in m.LEPESEK[:-1]], proba=False)
            self.git('checkout', '-q', '-b', f.b['ag'])
            with self.assertRaisesRegex(m.Allj, 'nincs lezárva: proza'):
                f.kitol()
            f.rogzit('proza', 'zaras', 0)
            self.sema_kesz(f)
            with self.assertRaisesRegex(m.Allj, 'kapu: kód 1'):
                f.kitol()
            self.assertEqual(tavoli(), b'')
            self.ir('eszkozok/push_elott.py', 'pass\n')
            self.git('commit', '-q', '-a', '-m', 'zöld kapu')
            f.kitol()
        self.assertIn(f.fej().encode(), tavoli())

    # ------------------------------------------------------------------ séma: az olvasó tárolt sémája a lánc végén
    SEMA_FAJLOK = ['eszkozok/olvaso_szerver/teszt_adat/pardes_meretek.tsv', 'eszkozok/olvaso_szerver/teszt_adat/pardes_sema.sql']

    def sema_kesz(self, f):
        """A `sema` sor és a hozzá tartozó, repón kívüli adatbázisfájl."""
        db = os.path.join(f.m, 'pardes_veg.db')
        open(db, 'w').close()
        f.jel('sema_db', db)
        f.rogzit('sema', 'zaras', 0)
        return db

    def sema_repo(self, lepesek=None, **mas):
        """Kis repó a három külső parancs helyettesével; a hívásokat (név, argumentumok, PARDES_DB) a munkamappa naplójába írják."""
        eleje = ('import os, sys\n'
                 'def naplo(nev, db=True):\n'
                 '    with open(os.environ["PROBA_NAPLO"], "a") as f:\n'
                 '        f.write("\\t".join([nev, " ".join(sys.argv[1:]), os.environ.get("PARDES_DB", "-") if db else "-"]) + "\\n")\n')
        self.ir('eszkozok/sqlite_epit.py', eleje + 'naplo("epit", False)\nopen(sys.argv[sys.argv.index("--kimenet") + 1], "w").close()\n')
        self.ir('eszkozok/db_friss_or.py', eleje + 'naplo("friss")\n')
        self.ir('eszkozok/olvaso_szerver/teszt_tervor.py', eleje + 'naplo("tervor")\n'
                'if "--sema-ment" in sys.argv:\n'
                '    os.makedirs("eszkozok/olvaso_szerver/teszt_adat", exist_ok=True)\n'
                '    for x in ("pardes_sema.sql", "pardes_meretek.tsv"):\n'
                '        open("eszkozok/olvaso_szerver/teszt_adat/" + x, "w").write("uj\\n")\n'
                '    if os.environ.get("PROBA_IDEGEN"):\n'
                '        open("idegen.txt", "w").write("x")\n')
        self.repo()
        m = self.modul('foproba')
        with contextlib.redirect_stdout(io.StringIO()):
            f = self.futas(m, *[(l, 'zaras') for l in (m.LEPESEK if lepesek is None else lepesek)], **mas)
        m.ALAPLAP = f.fej()                                 # a mentés bundle-je a kis repó első commitjától
        f.hely = lambda _gb: None
        f.env['PROBA_NAPLO'] = os.path.join(f.m, 'hivasok.tsv')
        return m, f

    def hivasok(self, f):
        if not os.path.exists(f.env['PROBA_NAPLO']):
            return []
        with open(f.env['PROBA_NAPLO'], encoding='utf-8') as g:
            return [tuple(x.split('\t')) for x in g.read().splitlines()]

    def test_sema_hianyos_lanc(self):
        m, f = self.sema_repo(lepesek=('elo', 'a'))
        with self.assertRaisesRegex(m.Allj, 'nincs lezárva: b, c'):
            f.sema()
        self.assertEqual(self.hivasok(f), [])

    def test_sema_rendes_ut(self):
        m, f = self.sema_repo()
        elotte, db = f.fej(), os.path.join(f.m, 'pardes_veg.db')
        with contextlib.redirect_stdout(io.StringIO()) as ki:
            for fz in m.FAZISOK[:-1]:                       # az utolsó lépés teljes, mint éles láncban
                f.rogzit('proza', fz, 0)
            f.sema()
        self.assertEqual(self.hivasok(f), [('epit', '--mod teljes --kimenet ' + db, '-'), ('tervor', '--sema-ment', db),
                                           ('friss', '', db), ('tervor', '', db)])
        self.assertEqual(sorted(f.git('diff', '--name-only', elotte, 'HEAD').split()), self.SEMA_FAJLOK)
        self.assertEqual([(r['lepes'], r['fazis'], r['fej']) for r in f.allapot()][-1], ('sema', 'zaras', f.fej()))
        self.assertIn('SÉMA KÉSZ: %s, adatbázis: %s' % (f.fej()[:9], db), ki.getvalue())
        with contextlib.redirect_stdout(io.StringIO()) as ki:
            f.sema()                                        # az újrahívás nem csinál semmit
            self.assertEqual(m.lepes(f, 'proza', None), 0)  # a `sema` sor a lépéseket nem rontja el
        self.assertEqual((len(self.hivasok(f)), len(f.allapot())), (4, len(m.LEPESEK) + len(m.FAZISOK)))
        self.assertIn('SÉMA KÉSZ', ki.getvalue())

    def test_sema_mentes(self):
        m, f = self.sema_repo()
        elotte = f.fej()
        with contextlib.redirect_stdout(io.StringIO()):
            f.sema()
        self.assertNotEqual(f.fej(), elotte)
        fejek = f.git('bundle', 'list-heads', os.path.join(f.m, 'mentes.bundle')).split()
        self.assertEqual(fejek, [f.fej(), 'HEAD'])

    def test_sema_idegen_fajl(self):
        m, f = self.sema_repo()
        elotte = f.fej()
        self.ir('idegen.txt', 'x\n')
        with self.assertRaisesRegex(m.Allj, 'idegen'):
            f.sema()
        self.assertEqual(self.hivasok(f), [])
        os.remove(self.ut('idegen.txt'))
        f.env['PROBA_IDEGEN'] = '1'                         # a parancs ír a várt két fájlon kívül
        with self.assertRaisesRegex(m.Allj, 'nem várt fájl.*idegen'), contextlib.redirect_stdout(io.StringIO()):
            f.sema()
        self.assertEqual((f.fej(), len(f.allapot())), (elotte, len(m.LEPESEK)))

    def test_sema_regi_adatbazis(self):
        m, f = self.sema_repo()
        db = os.path.join(f.m, 'pardes_veg.db')
        with open(db, 'w') as g:
            g.write('regi')
        f.jel('sema_db', db)
        f.jel('sema_db_fej', '0' * 40)
        with self.assertRaisesRegex(m.Allj, 'mozgasd el'):
            f.sema()
        with open(db) as g:
            self.assertEqual(g.read(), 'regi')
        self.assertEqual((self.hivasok(f), len(f.allapot())), ([], len(m.LEPESEK)))

    def test_sema_nelkul_nincs_kitol_es_olvaso(self):
        self.ir('eszkozok/push_elott.py', 'pass\n')
        m, f = self.sema_repo(proba=False)
        tav = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tav, ignore_errors=True)
        subprocess.run(['git', 'init', '-q', '--bare', tav], check=True, capture_output=True)
        self.git('remote', 'add', 'origin', tav)
        self.git('checkout', '-q', '-b', f.b['ag'])
        db = os.path.join(f.m, 'pardes_veg.db')
        open(db, 'w').close()
        f.jel('sema_db', db)                                # az adatbázis megvan, csak a `sema` sor hiányzik
        m.fejek = lambda _f: None
        for hivas in (f.kitol, lambda: m.olvaso(f, f.m)):
            with self.assertRaisesRegex(m.Allj, 'foproba.py sema'), contextlib.redirect_stdout(io.StringIO()):
                hivas()
        self.assertEqual(subprocess.run(['git', '-C', tav, 'for-each-ref'], capture_output=True).stdout, b'')


if __name__ == '__main__':
    unittest.main()
