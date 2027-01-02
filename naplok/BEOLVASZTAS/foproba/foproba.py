#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""foproba.py — F241-KI23.26: a főpróba nyolc beírásának vezérszkriptje (D114–D116). A menet leírása: FUTOLAP.md (ugyanitt).

    python naplok/BEOLVASZTAS/foproba/foproba.py allapot  --munka MAPPA           hol tart; nem ír
    python naplok/BEOLVASZTAS/foproba/foproba.py fejek    --munka MAPPA           a rögzített fejek, a kódcommitok, a listák ellenőrzése; nem ír
    python naplok/BEOLVASZTAS/foproba/foproba.py lepes L  --munka MAPPA [--meddig FÁZIS]   az L lépés következő fázisaitól folytatja
    python naplok/BEOLVASZTAS/foproba/foproba.py javit L  --munka MAPPA           a javitasok.tsv jóváhagyott, név szerinti tételei két fázis közt
    python naplok/BEOLVASZTAS/foproba/foproba.py vissza   --munka MAPPA           a félbemaradt fázis nyomának visszavétele
    python naplok/BEOLVASZTAS/foproba/foproba.py sema     --munka MAPPA [--db ÚT]        a lezárt lánc után: az olvasó tárolt sémája a végállapotból; a kitol és az olvaso előfeltétele
    python naplok/BEOLVASZTAS/foproba/foproba.py kitol    --munka MAPPA [--pr-cim CÍM]     a lezárt lánc után: a push előtti teljes kapu, és zöld kapunál push
    python naplok/BEOLVASZTAS/foproba/foproba.py olvaso   --munka MAPPA --lapok LAPMAPPA   indítható-e az olvasás (OLVASAS.md 1. pont)

Lépések: elo, a, b, c, jel, adatok, ismert, jeloles, proza. Fázisok lépésenként, kötött sorrendben:
  bemenet  tiszta fa, az ág neve, a fej = az utoljára rögzített fej, az előző lépés sha256-jegyzéke, a listák blobja = a rögzített fejé
  iras     kód (cherry-pick), adat és napló, generált táblák: külön commitok; várt csereszám, 0 elutasított
  meres    utómérés két módban, visszajátszás, négy szám, olvasói összevetés, párhuzamosan (legfeljebb 4)
  minta    a minőségőr vak mintájának sorsolása láncanként; utána a szkript 10-es kóddal megáll: független ítélet kell
  minoseg  `minoseg.py rogzit` a lépés saját, jóváhagyott párjaival (elfogadas.tsv); az új alap és a megítélt minta commitolva
  zaras    a táblák sha256-jegyzéke (jegyzek/<lépés>.tsv), commit; a lánc mentése a MAPPA/mentes.bundle fájlba (köztes push nincs: `mentes`)

Szabályok: minden fázis csak az előző fázis fején indul; hibánál a szkript megáll, és a következő lépés nem indítható. A `MAPPA`
a repón kívüli munkamappa (naplók, allapot.tsv). A dátum egyetlen helyen áll: beallitas.tsv, `ts`; a várt számok a vart.tsv-ben.
Kitöltetlen helyőrző (`ISMERT_…`) mellett az éles menet az első fázisban megáll; `--proba` mellett a mért értéket írja ki. Kilépési kód: 0 kész, 1 megállt,
2 hívási hiba, 10 ítéletre vár. Nehéz fázis csak a gépsoron át: a hívás a FUTOLAP.md-ben. A `--proba` eldobható klónon enged:
push nincs, az ág neve szabad, a jóváhagyás hiánya csak figyelmeztetés; a minta ítélete és a rögzítés ott sem kerülhető meg, csak
`--meddig` állítja meg előtte. A száraz menet (`szaraz_menet.sh`) `--probaitelet` kapcsolója az ítélet helyére kimondott próbaértéket ír,
hogy a lánc megállás nélkül végigmenjen, és a meg nem nevezett minőségőr-párokat a MAPPA/parok_uj.tsv-be gyűjti: egyik sem ítélet, és
nem jóváhagyás.

TSV: split('\\t'), '\\t'.join."""
import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import lista_meret as LM  # noqa: E402

GY = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
REL = 'naplok/BEOLVASZTAS/foproba'
N = 'naplok/BEOLVASZTAS'
BEOLV = 'eszkozok/beolvaszto/beolvaszt.py'
FAZISOK = ('bemenet', 'iras', 'meres', 'minta', 'minoseg', 'zaras')
LEPESEK = ('elo', 'a', 'b', 'c', 'jel', 'adatok', 'ismert', 'jeloles', 'proza')
ALAPLAP = '99f624faf'
VAR = 10
# a két sorművelet-naplót a közös beolvasztó nem játssza vissza; az oda-vissza próbájuk a `tobbi/teszt_sornaplo.py` (meresek.tsv)
KIVEVE = ('visszajatszas.lxx_hid', 'visszajatszas.karoli_kh')
ISMERT = N + '/ismert'          # a nyolcadik beírás listái (claude/f241-foproba-ismert)
DONTES = 'dontesek/uj/%s.md'      # a szálak döntéssorai; a számkiosztás a merge után törli őket
ISMERT_DONTES = DONTES % 'f241-foproba-ismert'
LAPGATAK_01 = N + '/lapgatak/folt/01_adatok_teremt_masolat.patch'
HELYORZO = re.compile(r'(?:ISMERT|VART)_[A-Z_]+')     # kitöltetlen érték: a kész lista vagy a száraz menet adja; VART_…: még készülő ág feje
PROBAITELO = 'PRÓBA, nem ítélet (száraz menet)'
ALAP = 'naplok/MINOSEG_meres/alap.tsv'
ITELO = 'fuggetlen-ellenor (vak ítélő; claude-opus-5-6)'
IRHATO = ('adat/', 'konkordancia/', 'naplok/', 'eszkozok/', 'motivumok/', 'dontesek/')      # egy lépés írása máshová nem nyúl
VISSZAJATSZOTT = re.compile(r'(adat/(forditasok|bdb_szakaszok|thayer_szakaszok)\.tsv|konkordancia/)')
MINTAK = 'naplok/MINOSEG_meres/vak_%s.tsv'
KODSZALAK = ('foltsor', 'olvaso', 'lapgatak')       # a szálak, amelyeknek minden commitja a kodcommitok.tsv-ben áll


class Allj(Exception):
    pass


def tsv(ut):
    with open(ut, encoding='utf-8') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    for x in s[1:]:
        if len(x) != len(s[0]):
            raise Allj('%s: hibás mezőszám: %s' % (ut, x[:2]))
    return [dict(zip(s[0], x)) for x in s[1:]]


def itt(nev):
    return os.path.join(ITT, nev)


def sha256(ut):
    h = hashlib.sha256()
    with open(ut, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


class Futas:
    def __init__(self, a):
        self.a, self.m, self.lepes = a, os.path.abspath(a.munka), None
        if os.path.normcase(self.m).startswith(os.path.normcase(GY) + os.sep):
            raise Allj('a --munka a repón kívül legyen')
        self.b = {r['nev']: r['ertek'] for r in tsv(itt('beallitas.tsv'))}
        self.ts = self.b['ts']
        if not re.fullmatch(r'\d{4}-\d\d-\d\d', self.ts):
            raise Allj('beallitas.tsv: a `ts` nincs kitöltve')
        self.env = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONDONTWRITEBYTECODE='1')
        self.env.setdefault('PARDES_TANU_BDB', os.path.expanduser(self.b['tanu_bdb']))
        self.allapot_ut = os.path.join(self.m, 'allapot.tsv')
        self.fak = {}

    # ---------------------------------------------------------------- várt számok
    def szam(self, nev, lepes=None):
        """A vart.tsv értéke; kitöltetlen helyőrzőnél None (az éles menet már a `bemenet` fázisban megállt)."""
        lepes = lepes or self.lepes
        e = [r['ertek'] for r in tsv(itt('vart.tsv')) if (r['lepes'], r['nev']) == (lepes, nev)]
        if len(e) != 1:
            raise Allj('vart.tsv: %d sor: %s / %s' % (len(e), lepes, nev))
        return None if HELYORZO.fullmatch(e[0]) else e[0]

    def zarosor(self, szoveg, nev, mi, lepes=None):
        """A parancs egyik sora szó szerint a vart.tsv záró sora."""
        e = self.szam(nev, lepes)
        if e is None:
            print('  KITÖLTENDŐ (vart.tsv, %s / %s), mért: %s' % (lepes or self.lepes, nev, szoveg.strip().split('\n')[-1]))
        else:
            self.var(szoveg, '(?m)^' + re.escape(e) + r'(?:;.*)?$', mi)

    def szal(self, nev):
        e = [r for r in tsv(itt('bemenetek.tsv')) if r['szal'] == nev]
        if len(e) != 1:
            raise Allj('bemenetek.tsv: %d sor: %s' % (len(e), nev))
        return e[0]

    def fa(self, nev):
        """A szál rögzített fája: a fej, ill. ha a `folt` mezőben e mappa egy foltja áll, a fej fája a folttal (tree-azonosító; a
        munkafát nem írja). A lista így is bájtra kötött, és a szál ága változatlan marad."""
        r = self.szal(nev)
        if r['folt'] == '-':
            return r['fej']
        if nev not in self.fak:
            fd, index = tempfile.mkstemp(dir=self.m)
            os.close(fd)
            os.remove(index)
            env = dict(self.env, GIT_INDEX_FILE=index)
            for argv in (['read-tree', r['fej']], ['apply', '--cached', '--whitespace=nowarn', itt(r['folt'])], ['write-tree']):
                p = subprocess.run(['git', '-C', GY] + argv, env=env, capture_output=True)
                if p.returncode:
                    raise Allj('a(z) %s szál foltja (%s) nem megy fel a %s fejre: %s' % (nev, r['folt'], r['fej'], p.stderr.decode('utf-8', 'replace')[:800]))
            os.remove(index)
            self.fak[nev] = p.stdout.decode().strip()
        return self.fak[nev]

    def helyorzok(self):
        """A kitöltetlen helyőrzők név szerint, minden vezérlőtáblában."""
        ki = ['%s: %s' % (t, r[m]) for t, m in (('bemenetek.tsv', 'fej'), ('vart.tsv', 'ertek'), ('listak.tsv', 'sorok'), ('meresek.tsv', 'vart_minta'))
              for r in tsv(itt(t)) if HELYORZO.fullmatch(r[m])]
        return ki + ['lancok.tsv (%s): %s' % (r['lepes'], x) for r in tsv(itt('lancok.tsv')) for m in ('utomeres', 'minta')
                     for x in r[m].split(' ') if HELYORZO.fullmatch(x)]

    # ---------------------------------------------------------------- futtatás
    def fut(self, nev, argv, jo=(0,), env=None, ki=False):
        """Parancs a fában; napló: MAPPA/naplo/<lépés>/<nev>.log. -> kimenet, ill. `ki` mellett (kód, kimenet, mp)."""
        d = os.path.join(self.m, 'naplo', self.lepes or 'altalanos')
        os.makedirs(d, exist_ok=True)
        t = time.time()
        r = subprocess.run(argv, cwd=GY, env=dict(self.env, **(env or {})), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
        szoveg, mp = r.stdout.decode('utf-8', 'replace'), time.time() - t
        with open(os.path.join(d, nev + '.log'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('$ %s\n%s\n# kód %d, %.0f mp\n' % (' '.join(argv), szoveg, r.returncode, mp))
        if ki:
            return r.returncode, szoveg, mp
        if mp > 5 or r.returncode not in jo:
            print('  %s: kód %d, %.0f mp' % (nev, r.returncode, mp), flush=True)
        if r.returncode not in jo:
            raise Allj('%s: kód %d\n%s' % (nev, r.returncode, '\n'.join(szoveg.rstrip().split('\n')[-15:])[-3000:]))
        return szoveg

    def py(self, nev, *argv, **k):
        return self.fut(nev, [sys.executable, '-B'] + list(argv), **k)

    def git(self, *argv, hiba=True):
        r = subprocess.run(['git', '-C', GY, '-c', 'core.quotepath=false'] + list(argv), capture_output=True)
        if r.returncode and hiba:
            raise Allj('git %s: %s' % (' '.join(argv)[:200], r.stderr.decode('utf-8', 'replace').strip()[:1500]))
        return r.stdout.decode('utf-8', 'replace') if not r.returncode else None

    def fej(self):
        return self.git('rev-parse', 'HEAD').strip()

    def valtozott(self):
        """A munkafa commitolatlan fájljai (új, módosított, törölt)."""
        return [x[3:] for x in self.git('status', '--porcelain', '--no-renames', '-uall').split('\n') if x]

    def tiszta(self, kiveve=()):
        s = [x for x in self.valtozott() if x not in kiveve]
        if s:
            raise Allj('a fa nem tiszta:\n' + '\n'.join(s[:15]))

    def commit(self, uzenet, varhato=IRHATO):
        """A fa változásai egy commitba; a változatlan fa hiba (egy várt írás maradt el). `varhato`: a várt fájlok, ill. `/`-re
        végződő mappák; minden más változás megállít, és nem kerül a commitba."""
        utak = self.valtozott()
        if not utak:
            raise Allj('nincs mit commitolni: ' + uzenet)
        idegen = [x for x in utak if not any(x == v or v.endswith('/') and x.startswith(v) for v in varhato)]
        if idegen:
            raise Allj('nem várt fájl a commit előtt (%s): %s' % (uzenet[:80], ', '.join(idegen[:10])))
        self.git('add', '-A', '--', *(['.'] if varhato is IRHATO else utak))
        fd, ut = tempfile.mkstemp(dir=self.m)
        with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as f:
            f.write('%s\n\nCo-Authored-By: %s <noreply@anthropic.com>\n' % (uzenet, self.a.modell))
        self.git('-c', 'i18n.commitEncoding=UTF-8', 'commit', '-q', '-F', ut)
        os.remove(ut)
        print('  commit %s %s' % (self.fej()[:9], uzenet))

    def commit_ha_van(self, uzenet, varhato=IRHATO):
        if self.valtozott():
            self.commit(uzenet, varhato)
            return True
        print('  nincs változás: ' + uzenet)
        return False

    # ---------------------------------------------------------------- állapot
    def allapot(self):
        if not os.path.exists(self.allapot_ut):
            return []
        return tsv(self.allapot_ut)

    def rogzit(self, lepes, fazis, mp):
        uj = not os.path.exists(self.allapot_ut)
        with open(self.allapot_ut, 'a', encoding='utf-8', newline='\n') as f:
            if uj:
                f.write('lepes\tfazis\tfej\tmp\tido\n')
            f.write('%s\t%s\t%s\t%.0f\t%s\n' % (lepes, fazis, self.fej(), mp, time.strftime('%Y-%m-%dT%H:%M:%S')))

    def csak_beallitas(self, fej, itelet=()):
        """Igaz, ha a rögzített fej óta csak e mappa kézi fájljai (jóváhagyás, vezérszkript) változtak, commitolva; a gépi
        jegyzék és eredmény nem. `itelet`: a lépés láncai, amelyeknek a megítélt mintája is változhatott (egy hiányzó jóváhagyás
        miatt megállt `minoseg` fázis már commitolta)."""
        if self.git('merge-base', '--is-ancestor', fej, 'HEAD', hiba=False) is None:
            return False
        utak = [x for x in self.git('diff', '--name-only', '--no-renames', fej, 'HEAD').split('\n') if x]
        marad = [x for x in utak if x not in [MINTAK % y for y in itelet]]
        return bool(utak) and all(x.startswith(REL + '/') and not x.startswith((REL + '/jegyzek/', REL + '/eredmeny/')) for x in marad)

    # ---------------------------------------------------------------- közös ellenőrzések
    def lista_blobok(self, lepes):
        """A lépés bemeneti listái bájtra a rögzített fejen állók."""
        for r in tsv(itt('listak.tsv')):
            if r['lepes'] != lepes:
                continue
            fej = self.fa(r['szal'])
            var, van = (self.git('rev-parse', '--verify', '%s:%s' % (x, r['ut']), hiba=False) for x in (fej, 'HEAD'))
            if not var or var != van:
                raise Allj('a lista nem a rögzített fejé (%s %s): %s' % (r['szal'], fej, r['ut']))
            baj = [x for x in LM.bajok(GY, [r['ut']]) if 'kitöltetlen' not in x or not self.a.proba]
            if baj:
                raise Allj('a lista sorszáma nem a várt: ' + '; '.join(baj))
            print('  lista = %s %s, %s sor: %s' % (r['szal'], self.szal(r['szal'])['fej'], r['sorok'], r['ut']))

    def jegyzek_ellenoriz(self, lepes):
        ut = itt('jegyzek/%s.tsv' % lepes)
        if not os.path.exists(ut):
            raise Allj('hiányzik az előző lépés sha256-jegyzéke: jegyzek/%s.tsv' % lepes)
        rossz = [r['ut'] for r in tsv(ut) if (sha256(os.path.join(GY, r['ut'])) if os.path.exists(os.path.join(GY, r['ut'])) else 'törölve') != r['sha256']]
        if rossz:
            raise Allj('a jegyzéktől (%s) eltérő fájl: %s' % (lepes, ', '.join(rossz[:10])))
        print('  a(z) %s lépés jegyzéke egyezik' % lepes)

    def hely(self, gb):
        van = shutil.disk_usage(self.m).free / 2 ** 30
        if van < 4 + gb:
            raise Allj('kevés a szabad hely: %.1f GB (4 + %d kell)' % (van, gb))

    def var(self, szoveg, minta, mi):
        """A várt eredménysor; hiányzó sornál megáll."""
        if not re.search(minta, szoveg):
            raise Allj('%s: nem a várt eredmény (%s):\n%s' % (mi, minta, '\n'.join(szoveg.rstrip().split('\n')[-8:])[-1500:]))
        print('  %s: a várt eredmény' % mi)

    # ---------------------------------------------------------------- az írás építőkövei
    def kod(self, mikor, ures=False):
        """A foltsor-ág (`foproba-elokeszites`; az `ismert` lépésben és `ismert_lap` jellel a nyolcadik listáé) e lépéshez sorolt commitjai, a jegyzék
        sorrendjében; adattáblát nem írhatnak."""
        sorok = [r for r in tsv(itt('kodcommitok.tsv')) if r['lepes'] == self.lepes and r['mikor'] == mikor]
        if not sorok and not ures:
            raise Allj('kodcommitok.tsv: nincs commit: %s / %s' % (self.lepes, mikor))
        for r in sorok:
            elott = self.fej()
            if self.git('cherry-pick', r['commit'], hiba=False) is None:
                utk = (self.git('diff', '--name-only', '--diff-filter=U') or '').split()
                self.git('cherry-pick', '--abort', hiba=False)
                raise Allj('a kódcommit nem megy fel: %s %s; ütközik: %s' % (r['commit'], r['targy'][:80], ', '.join(utk)))
            adat = [x for x in self.git('diff', '--name-only', elott, 'HEAD', '--', 'adat', 'konkordancia').split('\n')
                    if x and not x.endswith('.md')]
            if adat:
                raise Allj('a kódcommit adattáblát ír: %s: %s' % (r['commit'], ', '.join(adat)))
            print('  kód: %s -> %s %s' % (r['commit'], self.fej()[:9], r['targy'][:90]))

    def adatfolt(self, *mikor, ures=False):
        """A foltok adatrésze (adatfoltok.tsv): a kódrészt a foltsor-ág hozza. Az illesztett változat (adatfolt/…) az elsőbb."""
        n = 0
        for r in tsv(itt('adatfoltok.tsv')):
            if r['lepes'] != self.lepes or r['mikor'] not in mikor:
                continue
            illesztett = itt('adatfolt/%s_%s' % (r['lepes'], os.path.basename(r['folt'])))
            ut = illesztett if os.path.exists(illesztett) else os.path.join(GY, r['folt'])
            if not os.path.exists(ut):
                raise Allj('nincs ilyen folt: ' + r['folt'])
            fajlok = r['fajlok'].split(' ')
            argv = ['--whitespace=nowarn'] + ['--include=' + x for x in fajlok] + [ut]
            if self.git('apply', '--check', *argv, hiba=False) is not None:
                self.git('apply', *argv)
                mod = ''
            else:       # a környezetét korábbi lánc írta: teljes sorok szerint (sorfolt.py), ugyanazzal az eredménnyel
                print('    ' + self.py('sorfolt_' + os.path.basename(ut), REL + '/sorfolt.py', ut, *fajlok, '--ir').strip().replace('\n', '\n    '))
                mod = ' (soronként)'
            for x in fajlok:
                if self.git('status', '--porcelain', '--', x).strip() == '':
                    raise Allj('%s: a folt nem írta: %s' % (r['folt'], x))
            print('  adatfolt: %s%s%s -> %s' % (os.path.basename(r['folt']), ' (illesztett)' if ut == illesztett else '', mod, r['fajlok']))
            n += 1
        if not n and not ures:
            raise Allj('adatfoltok.tsv: nincs sor: %s / %s' % (self.lepes, mikor))

    def beolvaszt(self, lista, lanc, csere, cella=None, alap=None):
        """Beírás a közös beolvasztóval; várt csereszám (`szam`, szövegként; None: kitöltetlen) és 0 elutasított sor. `--elutasitott` nélkül a beolvasztó egyetlen elutasított
        sornál sem ír semmit, ezért külön próba nem kell; a névsort megálláskor egy próba adja."""
        if os.path.exists(os.path.join(GY, N, lanc, 'naplo.tsv')):
            raise Allj('a(z) %s lánc naplója már létezik' % lanc)
        alap = alap or self.fej()
        self.git('cat-file', '-e', alap + '^{commit}')
        m = r'(?s)csere: %s,.*?változott cella: %s,.*?elutasított: 0\b' % (csere or r'\d+', cella or r'\d+')
        argv = [BEOLV, 'beolvaszt', lista, '--lanc', lanc, '--alap', alap]
        kod, ki, mp = self.py('beolvaszt_' + lanc, *argv, '--ir', ki=True)
        if kod:
            elut = os.path.join(self.m, 'elutasitott_%s.tsv' % lanc)
            self.py('beolvaszt_%s_elutasitott' % lanc, *argv, '--elutasitott', elut, ki=True)
            raise Allj('%s: a beírás megállt, semmi nem íródott; az elutasított sorok: %s\n%s' % (lanc, elut, ki[-1500:]))
        self.var(ki, m, '%s beírás (%.0f mp)' % (lanc, mp))
        if csere is None:
            print('  KITÖLTENDŐ (vart.tsv), mért: ' + ' '.join(re.search(m, ki)[0].split()))

    def bdb_tablak(self, nev):
        self.py('hu_illeszt_' + nev, 'eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', self.ts)
        self.py('vers_jelentes_' + nev, 'eszkozok/olvaso_szerver/bdb_vers_jelentes.py', '--ts', self.ts)

    def terkep(self):
        self.py('terkep', 'eszkozok/lapgen_terkep.py', '--ir')

    def atvesz(self, commit, ut):
        """Egy fájl átvétele egy rögzített commitból, ha a fában még nincs."""
        if not os.path.exists(os.path.join(GY, ut)):
            self.git('checkout', commit, '--', ut)
            print('  átvéve: %s %s' % (commit, ut))

    def kieg(self, szal, *utak):
        """A szál minőségőr-kiegészítő naplói: a tartalmuk csak az adattal együtt, új sorként számít (FUTOLAP 2. pont)."""
        self.git('checkout', self.szal(szal)['fej'], '--', *utak)

    def kieg_ir(self, lanc, alap, *argv):
        self.py('kieg_' + lanc, REL + '/kieg_ir.py', '--lanc', lanc, '--alap', alap, *argv)

    # ---------------------------------------------------------------- a lépések: írás
    def iras_elo(self):
        """Az örökölt minőségőr-alap rögzítése a gyűjtőág fején, majd a szálak naplómappái és az új alap (MINOSEGOR.md)."""
        self.minoseg_rogzit()
        self.commit('F241-KI23.26: a minőségőr alapja a főpróba előtt, csak a jóváhagyott örökölt párokkal')
        self.kod('naplok')
        for x in ('thayer', 'bdb_igehely'):
            self.git('rm', '-q', '--', *[u for u in self.git('ls-files', '%s/%s/kieg_m*.tsv' % (N, x)).split('\n') if u])
        self.git('checkout', self.fa('ismert'), '--', ISMERT)       # a nyolcadik lista a saját ágáról jön, az összeillesztés foltjával
        if os.path.isdir(os.path.join(GY, ISMERT)) and {'naplo.tsv', 'kieg.tsv'} & set(os.listdir(os.path.join(GY, ISMERT))):
            raise Allj('a nyolcadik lista mappájában napló áll: azt a beírás írja')
        self.adatfolt('naplok')     # tájékoztató lista; a C lépésben külön láncnak látszana, és második mintát kérne ugyanazokra a sorokra
        self.vart_allapot()
        self.commit('F241-KI23.26: a nyolcadik beírás listái; a kiegészítő naplók a saját lépésükkel jönnek vissza (a minőségőr csak új sort vesz figyelembe)')

    def vart_allapot(self):
        """A foltsor-ág VART_ALLAPOT.tsv-jébe a futólap ágán mért sorok (vart_allapot_futolap.tsv): a nyolcadik beírás utáni állapot;
        azonos lépés és tábla sorát váltja, a többi a végére kerül."""
        with open(itt('VART_ALLAPOT.tsv'), encoding='utf-8', newline='') as f:
            s = f.read().split('\n')
        uj = {(r['lepes'], r['tabla']): '\t'.join((r['lepes'], r['tabla'], r['sor'], r['sha1'])) for r in tsv(itt('vart_allapot_futolap.tsv'))}
        n = len(uj)
        ki = [uj.pop(tuple(x.split('\t')[:2]), x) if x and not x.startswith('#') else x for x in s if x] + list(uj.values())
        with open(itt('VART_ALLAPOT.tsv'), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(ki) + '\n')
        print('  várt állapot: %d sor a futólap ágáról, ebből új: %d' % (n, len(uj)))

    def lapgatak(self, mikor='lapgatak'):
        """A lapgenerálást megállító helyek javítása (claude/f241-foproba-lapgatak) e lépésben: foltok (adatfoltok.tsv) és a lapgen-térkép, egy commitban."""
        self.adatfolt(mikor)
        self.terkep()
        self.commit('F241-KI23.26: a(z) %s lépés lapgátjainak javítása' % self.lepes)

    def teremt_masolat(self):
        """A TEREMT-001 blokklistájának másolata (B06) a meglévő szkripttel újra; a kimenete bájtra a lapgatak-ág 01. foltjáé."""
        self.py('teremt_masolat', 'naplok/F239_U3_teljesseg_masolat.py')
        with open(os.path.join(GY, *LAPGATAK_01.split('/')), encoding='utf-8') as f:
            cel, var = re.search(r'(?m)^diff --git a/(\S+) .*\nindex [0-9a-f]+\.\.([0-9a-f]+)', f.read()).groups()
        valtozott, van = self.valtozott(), self.git('hash-object', cel).strip()
        if valtozott != [cel] or not van.startswith(var):
            raise Allj('a TEREMT-másolat nem a várt (%s): %s; változott: %s' % (var, van[:9], ', '.join(valtozott) or '-'))
        self.commit('F241-KI23.26: a TEREMT-001 blokklistájának másolata a javított forrásból', (cel,))

    def iras_a(self):
        self.kod('elotte')
        self.terkep()
        self.commit_ha_van('F241-KI23.3: a lapgen-térkép az A kódja után')
        ki = self.py('a_beiras', N + '/tobbi/proba_beiras.py', '--foltok-fent', '--ir')
        lsj, kiur, lxx, vm = (self.szam(x) for x in ('lsj_csere', 'lsj_kiurites', 'lxx_csere', 'versmegf_torolt'))
        for n, mi in ((lsj, 'LSJ-csere'), (lxx, 'LXX-csere')):
            self.var(ki, r'csere: %s,(?s:.*?)elutasított: 0\b' % n, mi)
        self.var(ki, r'LSJ-kiürítés: %s cella, elutasított: 0' % kiur, 'LSJ-kiürítés')
        self.var(ki, r'versmegf javítótábla: %s adatsor törölve' % vm, 'versmegfeleltetés')
        self.var(ki, r'(?m)^KÉSZ: a beírás és a gépi ellenőrzés rendben', 'az A beírója')
        self.commit('F241-KI23.3: az A lista beírása: %s LSJ-csere, %s kiürítés, %s LXX-csere, a híd és a kereszthivatkozás; 0 elutasított' % (lsj, kiur, lxx))

    def iras_b(self):
        T = N + '/thayer'
        kezdet = self.fej()
        self.kod('elotte')
        alap = self.fej()
        self.py('jegyzeksor', T + '/jegyzeksor.py', '--alap', alap, '--ir')
        self.beolvaszt(T + '/irhato_csereterv.tsv', 'thayer', self.szam('csere'), self.szam('cella'), alap)
        valtozott = sorted(x[3:] for x in self.git('status', '--porcelain', '-uall').split('\n') if x)
        varhato = sorted(['adat/forditasok.tsv', 'adat/thayer_szakaszok.tsv', 'eszkozok/beolvaszto/atemelt_naplok.tsv', T + '/naplo.tsv'])
        if valtozott != varhato:
            raise Allj('a B beírása nem pontosan a négy várt fájlt írta: %s' % valtozott)
        self.commit('F241-KI23.4: a Thayer-lista beírása: %s csere, %s cella, 0 elutasított' % (self.szam('csere'), self.szam('cella')))
        self.jel('b_adat', self.fej())
        self.kod('utana')
        self.adatfolt('utana')
        self.kieg('B', T + '/kieg_m1.tsv', T + '/kieg_m2.tsv', T + '/kieg_m3.tsv')
        self.kieg_ir('thayer', kezdet, '--tabla', 'adat/szotar_szakasz_cimke.tsv',
                     '--indok', 'KI23.4: a 18. folt hat fej-címkéje (JELENTES.md 0.6), a forrás szó szerinti részlete')
        self.terkep()
        self.commit('F241-KI23.4: a Thayer-foltok adatrésze: javítótábla, versszámtábla, versenkénti tábla, jegyzékek')
        self.jel('b_kezdet', kezdet)

    def iras_c(self):
        R = N + '/bdb_igehely'
        self.kod('elotte')
        self.adatfolt('elotte')
        self.commit('F241-KI23.5: a tiltólistáról levett 38 sor és a rafe-lista igazítása')
        self.beolvaszt(R + '/csere/ki23_5.tsv', 'bdb_igehely', self.szam('csere'))
        self.commit('F241-KI23.5: a BDB-igehelyek, szórend és betűk listája: %s csere, 0 elutasított' % self.szam('csere'))
        self.py('hu_illeszt_c', 'eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', self.ts)
        self.adatfolt('utana')
        self.py('vers_jelentes_c', 'eszkozok/olvaso_szerver/bdb_vers_jelentes.py', '--ts', self.ts)
        self.kieg('C', R + '/kieg_m1.tsv', R + '/kieg_m2.tsv')
        self.terkep()
        self.commit('F241-KI23.5: a magyar szakasztábla, a versenkénti tábla és a magyar javítósorok a C lista után')

    def iras_jel(self):
        J = N + '/bdb_jel'
        kezdet = self.fej()
        rogzitett = ('adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/forditasok.tsv',
                     'konkordancia/Karoli_versmegfeleltetes.tsv')
        elotte = {x: sha256(os.path.join(GY, x)) for x in rogzitett}
        # 1. az átváltás: az első írás, külön commit (D80, D114)
        self.kod('atvaltas')
        self.lapgatak()             # a kiemelés címe az átváltással együtt; a generált versenkénti táblát nem érinti
        self.py('vers_jelentes_atvaltas', 'eszkozok/olvaso_szerver/bdb_vers_jelentes.py', '--ts', self.ts)
        if {x: sha256(os.path.join(GY, x)) for x in rogzitett} != elotte:
            raise Allj('az átváltás szöveg- vagy verstáblát írt')
        self.py('atvaltas_ellenoriz', REL + '/atvaltas_ellenoriz.py', '--alap', kezdet)
        self.commit('F241-KI23.7: a héber versszámok átváltása (D80): a versenkénti tábla')
        # 2. a többi kód, a címketábla, a H6307 visszavonása
        self.kod('utana')
        self.adatfolt('cimke')
        self.py('vers_jelentes_cimke', 'eszkozok/olvaso_szerver/bdb_vers_jelentes.py', '--ts', self.ts)
        self.terkep()
        self.commit('F241-KI23.7: a kézi szakaszcímek adatban; a versenkénti tábla')
        self.var(self.py('elavult_b78', J + '/elavult_b78.py', '--gyoker', '.'), r'elavult: 0 sor', 'elavult B78-sor: 0')
        # a h6307.sh sora és indoka, a külön próbája nélkül: a `visszavon` vagy hiánytalanul ír, vagy semmit (a próba még egyszer 7–13 perc)
        with open(os.path.join(GY, J, 'h6307.sh'), encoding='utf-8') as f:
            sh = f.read()
        azon, indok = re.search(r'AZON=(\S+)', sh)[1], re.search(r'(?m)^INDOK="(.*)"$', sh)[1]
        ki = self.py('h6307', BEOLV, 'visszavon', N + '/bdb_pr/naplo.tsv', azon, '--indok', indok, '--ir')
        self.var(ki, r'visszavonás: 1,', 'a H6307 visszavonása')
        self.commit('F241-KI23.7: a H6307 hamis „[…]” jelének visszavonása')
        self.bdb_tablak('h6307')
        self.commit_ha_van('F241-KI23.7: generált táblák a H6307 után')
        # 3. a négy lista; minden írás után a generált táblák saját commitban (a következő lánc alapja így renderelhető)
        self.fuz(J + '/csere/h0423_mert_szorend_sorok.tsv', N + '/bdb_igehely/mert_szorend.tsv', 2)
        for lista, lanc in (('ki23_7_kivetelek', 'ki23_7'), ('h0423_szorend', 'ki23_7h'), ('rovidites_jel', 'ki23_7j'),
                            ('kieses_jel', 'ki23_7k')):
            elott, db = self.fej(), self.szam(lanc)
            self.beolvaszt('%s/csere/%s.tsv' % (J, lista), lanc, db)
            self.commit('F241-KI23.7: %s: %s csere, 0 elutasított' % (lista, db))
            self.bdb_tablak(lanc)
            if lanc == 'ki23_7j':
                self.adatfolt('jel_utan')
            self.commit_ha_van('F241-KI23.7: generált táblák a(z) %s után' % lanc)
            if lanc == 'ki23_7j':       # a 12 elavult várt érték, a cseresorokból levezetve (D116): a rafe-lista (adat) és a tesztfolt (kód)
                self.py('vart_levezet', REL + '/vart_levezet.py', '--elott', elott, '--rafe-ir')
                self.commit('F241-KI23.7: a nyitott rafe-lista a jellista után')
                self.kod('tesztfolt')
        # 4. a név szerint engedélyezett cserék (DT-F241dkz): a lista az engedély és a cserefájl is, a lenyomatát a beolvaszt.py rögzíti
        self.kod('nev_engedely')
        self.beolvaszt('eszkozok/beolvaszto/nev_engedely/hu_hamis_jel.tsv', 'nev_engedely', self.szam('nev_engedely'))
        self.commit('F241-KI23.26: a név szerint engedélyezett cserék: %s csere, 0 elutasított' % self.szam('nev_engedely'))
        self.bdb_tablak('nev_engedely')
        self.commit_ha_van('F241-KI23.26: generált táblák a név szerinti engedélyek után')
        self.py('regi_hash', J + '/regi_hash.py', '--gyoker', '.')
        self.kieg_ir('atvaltas', kezdet, '--tabla', 'adat/bdb_vers_jelentes.tsv', '--tabla', 'adat/szotar_szakasz_cimke.tsv',
                     '--tabla', 'adat/bdb_jp_kezi.tsv', '--tabla', 'adat/szotar_hu_javitas.tsv', '--elveszett', J + '/atvaltas_tabla.tsv',
                     '--indok', 'KI23.7: a héber versszám átváltása (D80; atvaltas_tabla.tsv), a kézi szakaszcím (cimke.patch) vagy a H0558 javítósora')
        self.commit('F241-KI23.7: a régi oszlopok új ellenőrző összege és a minőségőr kiegészítő naplója')

    def iras_adatok(self):
        K = 'naplok/KI16_7_ELOKESZITES'
        # a lista a mai táblákból bájtra újraszámolható-e (a C és a KI23.7 után készült)
        self.var(self.py('ki16_7_keszit', K + '/csere_keszit.py', '--gyoker', '.'), r'csere: %s \|' % self.szam('ki16_7_csere'), 'az adat-okok listája')
        if self.git('status', '--porcelain', '--', K).strip():
            raise Allj('az adat-okok listája a mai táblákon más; a lista készül újra, a hash nem íródik át')
        self.beolvaszt(K + '/csere/ki16_7.tsv', 'ki16_7', self.szam('ki16_7_csere'), self.szam('ki16_7_cella'))
        self.commit('F241-KI16.7: az adat-okok szótári listája: %s csere, %s cella, 0 elutasított' % (self.szam('ki16_7_csere'), self.szam('ki16_7_cella')))
        self.zarosor(self.py('ki16_7_ellenoriz', K + '/ellenoriz.py'), 'kizaras_zarosor', 'a kizárások listája')
        for szkript, nev, mi in ((REL + '/beir_karoli_halo.py', 'karoli_halo_zarosor', 'a Károli-háló'),
                                 (K + '/beir_1355.py', 'pr1355_zarosor', 'a #1355 sorai')):
            self.zarosor(self.py(nev[:-8] + '_proba', szkript), nev, mi + ' (próba, írás előtt)')
            self.zarosor(self.py(nev[:-8], szkript, '--ir'), nev, mi)
        self.atvesz('8efb1a9b5', DONTES % 'f241-ki16-7-adat')            # DT-F241ksa–ksj (#1355)
        self.commit('F241-KI16.7: a kizárási indokok: a Károli-háló sorai és a #1355 átvitele')
        self.teremt_masolat()
        self.lapgatak()
        self.kod('elotte')          # egyetlen tesztfolt: az új mondat várt szövege
        self.bdb_tablak('adatok')
        self.commit_ha_van('F241-KI16.7: a generált szótári táblák az adat-okok után')
        self.kod('utana')           # két várt érték, amelyet a szótári lista avultat el

    def iras_ismert(self):
        """A nyolcadik beírás szótári fele (FUTOLAP 4., `ismert`): a lista `ismert_szotar` sorai. A többi (`ismert_lap`) a próza után."""
        kezdet = self.fej()
        fej = self.fa('ismert')
        if self.git('diff', '--name-only', fej, 'HEAD', '--', ISMERT).strip():
            raise Allj('a nyolcadik lista mappája nem a rögzített fejé (%s)' % self.szal('ismert')['fej'])
        if self.git('cat-file', '-e', '%s:%s' % (fej, ISMERT_DONTES), hiba=False) is not None:
            self.atvesz(fej, ISMERT_DONTES)
            self.commit_ha_van('F241-KI23.26: a nyolcadik beírás döntéssorai', (ISMERT_DONTES,))
        self.kod('elotte', ures=True)
        self.adatfolt('elotte', ures=True)      # a beolvasztó a TBESG rövid jelentését is írja: nyersen írva minden lánc visszajátszása bukna
        self.terkep()
        self.commit_ha_van('F241-KI23.26: az ismert javítások kódja a szótári lista előtt')
        lista = ISMERT + '/csere/ismert_szotar.tsv'
        if os.path.exists(os.path.join(GY, lista)):
            # a jelölés 28 olvasott sorának szövege zárt: az olvasott_frissit.py az `ismert_szotar` láncot nem ismeri, ott a `jeloles` állna meg
            zart = {'strong=%(strong)s|sorszam=%(sorszam)s' % r for r in tsv(os.path.join(GY, 'naplok/F241_KI23_21_JELOLES/olvasott_folytatas.tsv'))}
            baj = [r['kulcs'] for r in tsv(os.path.join(GY, lista)) if r['tabla'] == 'adat/bdb_szakaszok.tsv' and r['kulcs'] in zart]
            if baj:
                raise Allj('a lista a jelölés zárt, olvasott sorát írja; előbb új olvasás és az olvasott_frissit.py listái: %s' % ', '.join(baj))
            # a lista a mai táblákból bájtra újraszámolható-e (az adat-okok után készült)
            self.py('ismert_keszit', ISMERT + '/szotar_keszit.py', '--gyoker', '.')
            if self.git('status', '--porcelain', '--', ISMERT).strip():
                raise Allj('a nyolcadik szótári lista a mai táblákon más; a lista készül újra, a hash nem íródik át')
            self.beolvaszt(lista, 'ismert_szotar', self.szam('szotari_csere'), self.szam('szotari_cella'))
            self.commit('F241-KI23.26: az ismert javítások szótári cseréi, 0 elutasított')
        elif self.szam('szotari_csere') not in (None, '0'):
            raise Allj('nincs szótári cserelista, a vart.tsv szerint %s csere kell' % self.szam('szotari_csere'))
        self.ismert_beir('ismert_szotar', 'zarosor')
        self.adatfolt('utana', ures=True)
        self.bdb_tablak('ismert')
        if self.py('thayer_vers_ellenoriz', 'eszkozok/thayer_jelolt/vers_jelentes.py', '--ellenoriz', ki=True)[0]:
            self.py('thayer_vers', 'eszkozok/thayer_jelolt/vers_jelentes.py', '--ts', self.ts)
        self.py('regi_hash', N + '/bdb_jel/regi_hash.py', '--gyoker', '.')
        self.ismert_kieg('ismert_szotar', kezdet)
        self.commit_ha_van('F241-KI23.26: az ismert javítások szótári táblasorai, a generált szótári táblák, a kiegészítő napló')
        self.kod('utana', ures=True)

    def ismert_beir(self, resz, nev):
        """A lista egyik fele a saját beírójával: próba, a várt záró sor, beírás, újra a záró sor. -> a lista írta fájlok."""
        argv = [ISMERT + '/beir_ismert.py', '--lepes', resz]
        baj = [r['azonosito'] for r in tsv(os.path.join(GY, ISMERT, 'lap_csere.tsv')) if r['lepes'] == resz and VISSZAJATSZOTT.match(r['fajl'])]
        if baj:         # mérve (G1093, TBESG): a munkafa ott pontosan alap + napló, a nyers sorcsere minden lánc visszajátszását elrontja
            raise Allj('a lista nyersen írna olyan táblát, amelyet a beolvasztó naplói visszajátszanak: %s' % ', '.join(baj))
        self.zarosor(self.py(resz + '_proba', *argv), nev, 'az ismert javítások (próba, írás előtt)')
        self.zarosor(self.py(resz, *argv, '--ir'), nev, 'az ismert javítások')
        return sorted({r['fajl'] for r in tsv(os.path.join(GY, ISMERT, 'lap_csere.tsv')) if r['lepes'] == resz})

    def ismert_kieg(self, resz, kezdet):
        """Kiegészítő napló a lista és a foltok mért, de a beolvasztó naplójában nem álló táblasorairól; csak a megnevezett táblákra."""
        sys.path.insert(0, os.path.join(GY, 'eszkozok', 'minoseg'))
        import minoseg
        mikor = 'utana' if resz == 'ismert_szotar' else 'ismert_lap'
        utak = [r['fajl'] for r in tsv(os.path.join(GY, ISMERT, 'lap_csere.tsv')) if r['lepes'] == resz]
        utak += [x for r in tsv(itt('adatfoltok.tsv')) if (r['lepes'], r['mikor']) == (self.lepes, mikor)
                 for x in r['fajlok'].split(' ')]
        mert = {x for x in utak if minoseg.mert_fajl(x)}
        if mert:
            tablak = sorted(mert | {'adat/bdb_vers_jelentes.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/thayer_vers_jelentes.tsv'})
            self.kieg_ir(resz, kezdet, *[y for x in tablak for y in ('--tabla', x)],
                         '--indok', 'KI23.26: a szerkesztő által jóváhagyott ismert javítás (naplok/BEOLVASZTAS/ismert/lap_csere.tsv)')

    def iras_jeloles(self):
        self.kod('elotte')
        self.terkep()
        self.commit_ha_van('F241-KI23.21: a lapgen-térkép a jelölés kódja után')
        kezdet = self.fej()
        # HÍVÁSI PONT (a társgazda szkriptje): a 11 zárt sor hash-ének és a lenyomatnak az újraszámolása a naplózott cserékből
        szkript = self.b['zart_hash']
        if not os.path.exists(os.path.join(GY, *szkript.split('/'))):
            raise Allj('hiányzik a zárt sorok hash-számolója: %s (beallitas.tsv, `zart_hash`)' % szkript)
        self.py('zart_hash', szkript, *self.b['zart_hash_arg'].split())
        self.commit_ha_van('F241-KI23.21: a zárt lista 11 sorának új lenyomata (a C és a jellista naplózott cseréi)')
        ki = self.py('ujraszamol', 'eszkozok/bdb_jelolt/folytatas_jelolt.py', 'ujraszamol', '--ts', self.ts, '--ir')
        self.var(ki, r'jelölt sor beírva: %s\b' % self.szam('jelolt_sor'), 'a beírt jelek')
        self.var(ki, r'K1, K2, határkapu, öt szakasz: RENDBEN', 'a jelölés kapui')
        if self.b['h7235'] in ('', '-') and not self.a.proba:
            raise Allj('a H7235 javítósorának foltja (kulcs 23 -> 21) a kapitány jóváhagyására vár: beallitas.tsv, `h7235`')
        self.adatfolt('utana')      # nélküle a javítósor elárvul, és a lapgen a H7235-öt hordozó lapon megáll
        self.py('regi_hash', N + '/bdb_jel/regi_hash.py', '--gyoker', '.')
        self.py('jeloles_ellenoriz', REL + '/jeloles_ellenoriz.py', '--alap', kezdet)
        self.kieg_ir('jeloles', kezdet, '--tabla', 'adat/bdb_szakasz_hu.tsv', '--tabla', 'adat/bdb_vers_jelentes.tsv',
                     '--tabla', 'adat/szotar_hu_javitas.tsv',
                     '--fejlec', 'adat/bdb_szakaszok.tsv',
                     '--indok', 'KI23.21: a hamis szakaszhatár jele (folytatas) és a vele újragenerált határ, út, jelentéspont')
        self.commit('F241-KI23.21: a hamis BDB-szakaszhatárok jele: %s sor; a négy generált tábla' % self.szam('jelolt_sor'))

    def iras_proza(self):
        P = 'naplok/KI16_8_ELOKESZITES'
        self.py('meres_elott', P + '/meres.py')
        self.git('checkout', '--', P)
        for ir in ((), ('--ir',)):
            ki = self.py('beir_proza' + ('' if ir else '_proba'), REL + '/beir_proza.py', *ir, '--ts', self.ts)
            self.zarosor(ki, 'zarosor', 'a próza cseréi' + ('' if ir else ' (próba, írás előtt)'))
        self.atvesz('6df296884', DONTES % 'f241-ki16-8-proza')           # DT-F241kpa (#1349)
        self.adatfolt('utana')      # a teszt_resek.py várt forrássorai
        self.commit('F241-KI16.8: a jóváhagyott mondatok, a forrássorok és a két napló-bekezdés a két cikkben; a forrássor-teszt várt értékei',
                    ('motivumok/HAMART-001.md', 'motivumok/ISTENTISZT-001.md', 'adat/elofordulasok.tsv', 'adat/olvasoi_nevtabla.tsv',
                     DONTES % 'f241-ki16-8-proza', 'eszkozok/lapgen/tesztek/teszt_resek.py'))
        # a nyolcadik beírás lap-fele: a régi oldala a próza beírása utáni állapot, és a zárás (hash) előtt kell állnia
        kezdet = self.fej()
        fajlok = self.ismert_beir('ismert_lap', 'ismert_lap_zarosor')
        self.adatfolt('ismert_lap', ures=True)
        self.ismert_kieg('ismert_lap', kezdet)
        self.commit('F241-KI23.26: az ismert javítások táblasorai és kézi prózája, a szerkesztő jóváhagyásával',
                    fajlok + [N + '/ismert_lap/kieg.tsv', 'f22/valaszok/sonnet/Ezs_javito.jsonl']
                    + [x for r in tsv(itt('adatfoltok.tsv')) if r['mikor'] == 'ismert_lap' for x in r['fajlok'].split(' ')])
        self.kod('ismert_lap', ures=True)
        self.terkep()
        self.commit_ha_van('F241-KI23.26: a lapgen-térkép az ismert javítások után', ('eszkozok/lapgen/TERKEP.md',))
        # a 4.9 szakasz héber sorai: szerkesztői döntés; „-” mellett a folt kimarad (beallitas.tsv, `heber_49`)
        if self.b['heber_49'] in ('', '-'):
            print('  KIMARAD, nincs elfogadva: a 4.9 héber sorainak foltja (beallitas.tsv, `heber_49`)')
        else:
            self.lapgatak('heber_49')
        self.jel('proza_beirva', self.fej())
        # az újraolvasott állítások: az ítélő (Opus, a próza gazdája) az azonosítókat a foproba/proza_elfogad.txt-be írja
        kod, ki, _ = self.py('zaras_allapot', P + '/zaras.py', *(['--elfogad', itt('proza_elfogad.txt')] if os.path.exists(itt('proza_elfogad.txt')) else []), ki=True)
        print('\n'.join('  ' + x for x in ki.strip().split('\n')[-12:]))
        if self.a.probaitelet and not os.path.exists(itt('proza_elfogad.txt')):
            azon = re.findall(r'(?m)^  (\S+) \S+:', ki.split('Újraolvasandó állítás', 1)[-1])
            with open(itt('proza_elfogad.txt'), 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(azon) + '\n')
            print('  PRÓBA, nem ítélet: %d újraolvasandó állítás olvasás nélkül átengedve; az éles menetben az ítélő olvassa' % len(azon))
        if not os.path.exists(itt('proza_elfogad.txt')):
            raise Allj('újraolvasás kell: a felsorolt állítások az adattal összevetve, az igazak azonosítója a %s/proza_elfogad.txt-be; utána '
                       '`lepes proza` (a mondatok már commitolva vannak)' % REL)

    def iras_proza_zar(self):
        P = 'naplok/KI16_8_ELOKESZITES'
        self.py('zaras_ir', P + '/zaras.py', '--ir', '--elfogad', itt('proza_elfogad.txt'))
        self.commit('F241-KI16.8: a próza forrástáblája (adat/proza_forras.tsv) az újraolvasott állításokkal',
                    ('adat/proza_forras.tsv', REL + '/proza_elfogad.txt'))

    # ---------------------------------------------------------------- segédek az íráshoz
    def fuz(self, sorok_ut, cel, db):
        with open(os.path.join(GY, sorok_ut), encoding='utf-8', newline='') as f:
            s = [x for x in f.read().split('\n') if x]
        with open(os.path.join(GY, cel), encoding='utf-8', newline='') as f:
            van = f.read()
        fej = next(x for x in van.split('\n') if x and not x.startswith('#'))
        if s[0] != fej or len(s) - 1 != db or not van.endswith('\n') or any('\n' + x.split('\t')[0] + '\t' in van for x in s[1:]):
            raise Allj('%s: a hozzáfűzendő sorok nem illenek' % cel)
        with open(os.path.join(GY, cel), 'a', encoding='utf-8', newline='') as f:
            f.write(''.join(x + '\n' for x in s[1:]))

    def jel(self, nev, ertek=None):
        """Megjegyzett commit a munkamappában (a mérések alapja)."""
        ut = os.path.join(self.m, 'jelek.json')
        d = json.load(open(ut, encoding='utf-8')) if os.path.exists(ut) else {}
        if ertek is None:
            return d[nev]
        d[nev] = ertek
        with open(ut, 'w', encoding='utf-8') as f:
            json.dump(d, f, indent=1)

    def jel_vagy(self, nev):
        """A megjegyzett commit, vagy „-”, ha nincs."""
        ut = os.path.join(self.m, 'jelek.json')
        return (json.load(open(ut, encoding='utf-8')) if os.path.exists(ut) else {}).get(nev, '-')

    def lepes_kezdete(self):
        """A lépés `bemenet` fázisának feje: az utána írt adat és kód az összevetés tárgya."""
        return [r['fej'] for r in self.allapot() if (r['lepes'], r['fazis']) == (self.lepes, 'bemenet')][-1]

    def elotte_fa(self):
        """A lépés előtti fa eldobható munkafája (az olvasói összevetéshez); a végén törlődik."""
        ut = os.path.join(self.m, 'elotte')
        self.elotte_torol()
        self.git('worktree', 'add', '-q', '--detach', ut, self.lepes_kezdete())
        return ut

    def elotte_torol(self):
        ut = os.path.join(self.m, 'elotte')
        if os.path.exists(ut):
            self.git('worktree', 'remove', '--force', ut)

    # ---------------------------------------------------------------- javítás két fázis közt (`javit`)
    def sort_visszavon(self, r):
        """Egy naplózott csere visszavonása a közös beolvasztóval, és a táblájából generált táblák."""
        lanc, _, azon = r['azonosito'].partition('/')
        naplo = '%s/%s/naplo.tsv' % (N, lanc)
        if naplo not in self.naplok() or 'visszajatszas.' + lanc in KIVEVE:
            raise Allj('a(z) %s láncnak nincs soronkénti visszavonása ebben a lépésben (sorművelet vagy kiegészítő napló): döntés kell' % lanc)
        sor = [x for x in tsv(os.path.join(GY, naplo)) if x['azon'] == azon]
        if len(sor) != 1 or (sor[0]['fajta'], sor[0]['tabla'], sor[0]['kulcs']) != ('csere', r['tabla'], r['sorkulcs']):
            raise Allj('%s: a naplósor nem a megnevezett csere: %s' % (r['azonosito'], [(x['fajta'], x['tabla'], x['kulcs']) for x in sor]))
        self.py('visszavon_' + azon, BEOLV, 'visszavon', naplo, azon, '--indok', '%s (jóváhagyta: %s)' % (r['indok'], r['jovahagyta']), '--ir')
        bdb = r['tabla'].startswith('adat/bdb_') or 'szotar=BDB' in r['sorkulcs'].split('|')
        if bdb:
            self.bdb_tablak('visszavon_' + azon)
            if self.lepes in ('jel', 'jeloles'):
                self.py('regi_hash', N + '/bdb_jel/regi_hash.py', '--gyoker', '.')
        elif r['tabla'].startswith('adat/thayer_') or 'szotar=Thayer' in r['sorkulcs'].split('|'):
            self.py('thayer_vers', 'eszkozok/thayer_jelolt/vers_jelentes.py', '--ts', self.ts)

    def kodjavitas(self, r):
        """Egy megnevezett commit az eszkozok/ alatt; adatot, naplót, prózát nem írhat."""
        utak = [x for x in self.git('diff-tree', '--no-commit-id', '--name-only', '-r', r['azonosito']).split('\n') if x]
        if not utak or any(not x.startswith('eszkozok/') for x in utak + r['fajlok'].split(' ')):
            raise Allj('%s: a kódjavítás csak az eszkozok/ alatt írhat: %s' % (r['azonosito'], ', '.join(utak)))
        if self.git('cherry-pick', '--no-commit', r['azonosito'], hiba=False) is None:
            self.git('reset', '-q', '--hard', 'HEAD')
            raise Allj('a kódjavítás nem megy fel: ' + r['azonosito'])
        self.terkep()

    # ---------------------------------------------------------------- mérés
    def lancnevek(self, mezo):
        """A lépés láncai (lancok.tsv). Kitöltetlen helyőrző (csak próbán): a nyolcadik lista lánca, ha van naplója."""
        ki = []
        for x in [y for r in tsv(itt('lancok.tsv')) if r['lepes'] == self.lepes and r[mezo] != '-' for y in r[mezo].split(' ')]:
            if HELYORZO.fullmatch(x):
                lanc = 'ismert_lap' if 'LAP' in x else 'ismert_szotar'
                van = [n for n in ('naplo.tsv', 'kieg.tsv')[:1 if mezo == 'utomeres' else 2] if os.path.exists(os.path.join(GY, N, lanc, n))]
                print('  KITÖLTENDŐ (lancok.tsv, %s): %s; ma: %s' % (self.lepes, x, lanc if van else 'a jel törlendő'))
                x = lanc if van else ''
            ki += [x] if x else []
        return ki

    def naplok(self):
        """A lépés utómérendő naplói."""
        return [N + '/%s/naplo.tsv' % x for x in self.lancnevek('utomeres')]

    def meres(self):
        l, nap = self.lepes, self.naplok()
        F = []                                                                          # (név, parancs, kötelező, várt minta)
        # a szabványos helyű naplót a beolvasztó magában is méri (alap + a napló + a többi napló = munkafa): naplónként külön folyamat
        for u in nap:
            x = u.split('/')[-2]
            F += [('utomeres.' + x, ['-B', BEOLV, 'utomeres', u], True, r'(?m)^RENDBEN'),
                  ('utomeres_archivum_nelkul.' + x, ['-B', BEOLV, 'utomeres', u, '--archivum-nelkul'], True, r'(?m)^RENDBEN'),
                  ('visszajatszas.' + x, ['-B', BEOLV, 'visszajatszas', u], True, r'EGYEZIK')]
        F = [x for x in F if x[0] not in KIVEVE]
        elotte = None
        for r in tsv(itt('meresek.tsv')):
            if r['lepes'] != l:
                continue
            if '{elotte}' in r['parancs']:
                elotte = elotte or self.elotte_fa()
            argv = [x.format(elotte=elotte, alap=self.lepes_kezdete(), ki=os.path.join(self.m, 'ki_' + r['nev']),
                             b_adat=self.jel('b_adat') if '{b_adat}' in x else '') for x in r['parancs'].split(' ')]
            os.makedirs(os.path.join(self.m, 'ki_' + r['nev']), exist_ok=True)
            F.append((r['nev'], ['-B'] + argv, r['kotelezo'] == 'igen', r['vart_minta']))
        # a C összevetője a beírás előtti fa beolvasztóját is betölti (bdb_igehely/csere_ir.py)
        kornyezet = {'KI235_ALAP': elotte, 'KI235_SCRATCH': os.path.join(self.m, 'ki235'), 'KI235_TS': self.ts} if elotte and l == 'c' else {}
        elfogadva = {(r['lepes'], r['nev'], r['eredmeny']): r for r in tsv(itt('elteres_elfogadva.tsv'))}
        sorok, baj = [], []
        with concurrent.futures.ThreadPoolExecutor(4) as p:
            jov = {p.submit(self.py, nev, *argv[1:], ki=True, env=kornyezet): (nev, kot, minta) for nev, argv, kot, minta in F}
            for j in concurrent.futures.as_completed(jov):
                (nev, kot, minta), (kod, ki, mp) = jov[j], j.result()
                if HELYORZO.fullmatch(minta):           # csak próbán jut idáig
                    print('  KITÖLTENDŐ (meresek.tsv, %s / %s), mért:\n    %s' % (l, nev, '\n    '.join(ki.strip().split('\n')[-6:])))
                    sorok.append((nev, 'KITÖLTENDŐ', 'kód %d' % kod, '%.0f' % mp))
                    continue
                m = re.search(minta, ki) if minta != '-' else None
                jo = bool(m) and (kod == 0 or not kot) if minta != '-' else kod == 0
                utolso = ' '.join((ki.strip().split('\n') or [''])[-1].split())[:200]
                eredm = 'kód %d; %s' % (kod, utolso)
                if not jo and (l, nev, eredm) in elfogadva and elfogadva[(l, nev, eredm)]['jovahagyta'] not in ('', '-'):
                    jo = 'elfogadva: ' + elfogadva[(l, nev, eredm)]['jovahagyta']
                sorok.append((nev, 'jó' if jo is True else jo or 'NEM A VÁRT', eredm, '%.0f' % mp))
                print('  %-34s %-12s %4.0f mp  %s' % (nev, sorok[-1][1], mp, eredm[:120]), flush=True)
                if not jo:
                    baj.append(nev)
        self.elotte_torol()
        os.makedirs(itt('eredmeny'), exist_ok=True)
        # a megállt mérés eredménye csak a munkamappába kerül: a fa tiszta marad, az újrahívás újramér
        with open(os.path.join(self.m, 'bukott_%s.tsv' % l) if baj else itt('eredmeny/%s.tsv' % l), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# F241 főpróba, %s lépés | scope=a lépés láncai | forras=foproba.py meres, mért fej: %s | ts=%s\n' % (l, self.fej(), self.ts))
            f.write('meres\tallapot\teredmeny\tmp\n' + ''.join('\t'.join(s) + '\n' for s in sorted(sorok)))
        if baj:
            raise Allj('nem a várt mérés: %s (napló: %s). Jogos eltérés: egy jóváhagyott sor az elteres_elfogadva.tsv-ben, a kiírt '
                       'eredménnyel szó szerint.' % (', '.join(baj), os.path.join(self.m, 'naplo', l)))
        if self.git('status', '--porcelain', '-uall', '--', 'adat', 'konkordancia', 'eszkozok').strip():
            raise Allj('a mérés a fát írta')
        self.commit('F241-KI23.26: a(z) %s lépés mérései' % l, (REL + '/eredmeny/%s.tsv' % l,))

    # ---------------------------------------------------------------- minőségőr
    def lancok(self):
        return self.lancnevek('minta')

    def minta(self):
        lancok = self.lancok()
        if lancok:       # az összes lánc egy méréssel; meglévő mintánál megáll, csak a `javit` utáni kör cseréli az elavultat
            ujra = any(r['lepes'] == self.lepes and r['fazis'] == 'javitas_sor' for r in self.allapot())
            ki = self.py('minta', REL + '/minta_mind.py', '--iro', self.a.iro, *(['--elavult-ujra'] if ujra else []), *lancok)
            print('\n'.join('  ' + x for x in ki.split('\n') if x.startswith('vak minta: ')))
            (self.commit_ha_van if ujra else self.commit)('F241-KI23.26: a(z) %s lépés vak mintái, ítélet nélkül' % self.lepes,
                                                             [MINTAK % x for x in self.lancnevek('minta')])

    def itelet_kesz(self):
        """Minden minta minden sora megítélt; az ítélő nem az író."""
        hiany, rossz = [], []
        for lanc in self.lancok():
            if not os.path.exists(os.path.join(GY, MINTAK % lanc)):     # változás nélkül maradt lánc (`javit`); a `rogzit` a kellő mintát megköveteli
                continue
            s = tsv(os.path.join(GY, MINTAK % lanc))
            n = sum(r['itelet'] not in ('jo', 'hiba') or not r['itelo'].strip() for r in s)
            hiany += ['%s: %d / %d sor vár ítéletre' % (lanc, n, len(s))] if n else []
            sajat = sum(r['itelo'].strip().casefold() == r['iro'].strip().casefold() for r in s if r['itelo'].strip())
            hiany += ['%s: %d sorban az `itelo` maga az író („%s”): a mező alakja: „%s”' % (lanc, sajat, s[0]['iro'], ITELO)] if sajat else []
            rossz += ['%s: %s %s: %s' % (lanc, r['fajl'], r['kulcs'], r['megjegyzes']) for r in s if r['itelet'] == 'hiba']
        return hiany, rossz

    def minoseg_rogzit(self, elfogadassal=True):
        """`rogzit` csak a jóváhagyott párokkal: minden mérce fut, és bármely meg nem nevezett bukás megállít."""
        parok = [r for r in tsv(itt('elfogadas.tsv')) if r['lepes'] == self.lepes and elfogadassal]
        nincs = [r['par'] for r in parok if r['jovahagyta'] in ('', '-')]
        if nincs and not self.a.proba:
            raise Allj('a kapitány jóváhagyása hiányzik (elfogadas.tsv, `jovahagyta`): %s' % ', '.join(nincs))
        argv = []
        for r in parok:
            argv += ['--elfogad', '%s=%s' % (r['par'], r['ertek'])]
        if argv:
            argv += ['--indok', '; '.join(dict.fromkeys(r['indok'] for r in parok))]
        if not self.a.probaitelet:
            self.py('minoseg_rogzit', 'eszkozok/minoseg/minoseg.py', 'rogzit', *argv)
            return
        kod, ki, _ = self.py('minoseg_rogzit', 'eszkozok/minoseg/minoseg.py', 'rogzit', *argv, ki=True)
        if not kod:
            return
        # száraz menet: a mért párok a munkamappába, a kapitány elé; ugyanezekkel az értékekkel egy második hívás, csak hogy a lánc továbbmenjen
        mert = dict(re.findall(r'--elfogad "([^"=]+)=([^"]+)"', ki))
        if not mert:
            raise Allj('minoseg_rogzit: kód %d\n%s' % (kod, ki[-3000:]))
        ut, van = os.path.join(self.m, 'parok_uj.tsv'), {r['par']: r['ertek'] for r in parok}
        uj = not os.path.exists(ut)
        with open(ut, 'a', encoding='utf-8', newline='\n') as f:
            f.write(('lepes\tpar\tmert\tjegyzekben\n' if uj else '')
                    + ''.join('\t'.join((self.lepes, p, e, van.get(p, '-'))) + '\n' for p, e in mert.items() if van.get(p) != e)
                    + ''.join('\t'.join((self.lepes, p, 'nem bukik', e)) + '\n' for p, e in van.items() if p not in mert))
        print('  PRÓBA, nem jóváhagyás: a mért párok eltérnek az elfogadas.tsv-től; l. %s' % ut)
        self.py('minoseg_rogzit_proba', 'eszkozok/minoseg/minoseg.py', 'rogzit', *[x for p, e in mert.items() for x in ('--elfogad', '%s=%s' % (p, e))],
                '--indok', 'PRÓBA, nem jóváhagyás (száraz menet)')

    def probaitelet(self):
        """A száraz menet mintáiba kimondott próbaérték az ítélet helyére; csak --proba mellett, eldobható klónon."""
        for lanc in self.lancok():
            ut = os.path.join(GY, MINTAK % lanc)
            with open(ut, encoding='utf-8', newline='') as f:
                s = [x.split('\t') for x in f.read().split('\n')]
            fej = next(x for x in s if x[0] and not x[0].startswith('#'))
            i, k = fej.index('itelet'), fej.index('itelo')
            n = 0
            for x in s:
                if x is not fej and len(x) == len(fej) and not x[i]:
                    x[i], x[k], n = 'jo', PROBAITELO, n + 1
            with open(ut, 'w', encoding='utf-8', newline='') as f:
                f.write('\n'.join('\t'.join(x) for x in s))
            print('  PRÓBA, nem ítélet: %s: %d mintasor kitöltve' % (lanc, n))

    def minoseg(self):
        if self.lepes == 'elo':
            self.minoseg_rogzit(False)      # a naplómappák utáni alap: a beírandó listák így nem számítanak naplónak
            self.commit('F241-KI23.26: a minőségőr alapja a szálak naplómappái után, elfogadás nélkül')
            return 0
        if self.lepes == 'proza' and not self.lancok():
            return 0                         # mért táblát csak a nyolcadik lista lap-fele írhat (kapcsolatok.tsv)
        if self.a.probaitelet:
            self.probaitelet()
        hiany, rossz = self.itelet_kesz()
        if rossz:
            raise Allj('„hiba” ítélet a mintában: a sor visszavonása a javitasok.tsv-be, név szerint, jóváhagyva; utána `javit %s`, és ugyanaz a '
                       '`lepes` hívás új mintát sorsol (D115 3.; FUTOLAP.md 3. pont):\n  ' % self.lepes + '\n  '.join(rossz[:20]))
        if hiany:
            print('ÍTÉLETRE VÁR (friss Opus, nem az író; mezői: `itelet`: jo | hiba; `itelo`: „%s”; `megjegyzes`):\n  ' % ITELO + '\n  '.join(hiany))
            return VAR
        self.commit_ha_van('F241-KI23.26: a(z) %s lépés vak mintáinak ítélete' % self.lepes, [MINTAK % x for x in self.lancok()])
        self.minoseg_rogzit()
        self.commit('F241-KI23.26: a minőségőr új alapja a(z) %s lépés után' % self.lepes, (ALAP,))
        return 0

    def zaras(self):
        kezdet = self.lepes_kezdete()
        utak = [x for x in self.git('diff', '--name-only', '--no-renames', kezdet, 'HEAD', '--', 'adat', 'konkordancia', N, 'eszkozok/beolvaszto',
                                    'motivumok', ALAP, ':(glob)naplok/*_blokkok.tsv').split('\n')
                if x and not x.startswith(REL + '/')]
        os.makedirs(itt('jegyzek'), exist_ok=True)
        with open(itt('jegyzek/%s.tsv' % self.lepes), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# F241 főpróba, %s lépés: a lépésben változott táblák, naplók | scope=%s..%s | forras=foproba.py zaras | ts=%s\n'
                    % (self.lepes, kezdet[:12], self.fej()[:12], self.ts))
            f.write('sha256\tut\n')
            for x in utak:
                t = os.path.join(GY, x)
                f.write('%s\t%s\n' % (sha256(t) if os.path.exists(t) else 'törölve', x))
        self.commit('F241-KI23.26: a(z) %s lépés sha256-jegyzéke: %d fájl' % (self.lepes, len(utak)), (REL + '/jegyzek/%s.tsv' % self.lepes,))
        self.mentes()

    def mentes(self):
        """A lánc eddigi állapota a munkamappába, egyetlen git bundle-ban (a gyűjtőág fejétől; az előzőt váltja). Köztes push nincs: a
        félig beírt adaton a push előtti kapu szükségszerűen piros, és megkerülni tilos. Visszaállítás: `git fetch MAPPA/mentes.bundle HEAD`,
        `git reset --hard FETCH_HEAD` a munkafán; az allapot.tsv ugyanott áll."""
        ut = os.path.join(self.m, 'mentes.bundle')
        self.git('bundle', 'create', ut + '.uj', 'HEAD', '^' + ALAPLAP)
        self.git('bundle', 'verify', ut + '.uj')
        os.replace(ut + '.uj', ut)
        print('  mentve: %s (%.0f MB, fej: %s); push nincs, az a teljes lánc után: `kitol`' % (ut, os.path.getsize(ut) / 2 ** 20, self.fej()[:9]))

    def teljes_lanc(self):
        """Az állapot, ha minden lépés lezárva és a fa tiszta."""
        a = self.allapot()
        hiany = [l for l in LEPESEK if not any(r['lepes'] == l and r['fazis'] == 'zaras' for r in a)]
        if hiany:
            raise Allj('a lánc nem teljes, nincs lezárva: ' + ', '.join(hiany))
        self.tiszta()
        return a

    def sema_kell(self, a):
        if not any(r['lepes'] == 'sema' and r['fazis'] == 'zaras' for r in a):
            raise Allj('az olvasó tárolt sémája nincs frissítve a lánc végállapotából: előbb `foproba.py sema --munka %s`' % self.m)

    def sema(self):
        """A lezárt lánc végén az olvasó tárolt sémája és táblaméretei a főpróba végállapotából (új adatbázis a repón kívül)."""
        a, self.lepes = self.teljes_lanc(), 'sema'
        if self.git('merge-base', '--is-ancestor', a[-1]['fej'], 'HEAD', hiba=False) is None:
            raise Allj('a fa feje nem az utoljára rögzített fej (%s) leszármazottja' % a[-1]['fej'][:9])
        db = os.path.abspath(self.a.db or os.path.join(self.m, 'pardes_veg.db'))
        if os.path.normcase(os.path.realpath(db)).startswith(os.path.normcase(os.path.realpath(GY)) + os.sep):
            raise Allj('a --db a repón kívül legyen: ' + db)
        fej = self.fej()
        kesz = [r for r in a if r['lepes'] == 'sema' and r['fazis'] == 'zaras']
        if kesz and kesz[-1]['fej'] == fej and self.jel_vagy('sema_db') == db and os.path.isfile(db):
            print('SÉMA KÉSZ: %s, adatbázis: %s' % (fej[:9], db))
            return
        if not os.environ.get('PARDES_SOR_TARTVA') and not self.a.sor_nelkul:
            raise Allj('nehéz fázis: a gépsoron át indítsd (FUTOLAP.md 3. pont)')
        self.hely(2)
        t = time.time()
        with open(os.path.join(self.m, 'fazis_kezdet'), 'w') as g:
            g.write(fej)
        if not os.path.exists(db):
            self.py('sqlite_epit', 'eszkozok/sqlite_epit.py', '--mod', 'teljes', '--kimenet', db)
            self.jel('sema_db_fej', fej)
            self.jel('sema_db', db)
        elif (self.jel_vagy('sema_db_fej'), self.jel_vagy('sema_db')) != (fej, db):
            raise Allj('az adatbázis nem a mostani fejből (%s) épült: %s; mozgasd el a régit, vagy adj másik --db utat (törölni nem szabad)' % (fej[:9], db))
        env = {'PARDES_DB': db}
        self.py('sema_ment', 'eszkozok/olvaso_szerver/teszt_tervor.py', '--sema-ment', env=env)
        self.commit_ha_van('F241-KI23.26: az olvasó tárolt sémája és táblaméretei a főpróba végállapotából',
                           ('eszkozok/olvaso_szerver/teszt_adat/pardes_sema.sql', 'eszkozok/olvaso_szerver/teszt_adat/pardes_meretek.tsv'))
        self.py('db_friss', 'eszkozok/db_friss_or.py', env=env)
        self.py('tervor_teszt', 'eszkozok/olvaso_szerver/teszt_tervor.py', env=env)
        self.rogzit('sema', 'zaras', time.time() - t)
        self.mentes()
        print('SÉMA KÉSZ: %s, adatbázis: %s' % (self.fej()[:9], db))

    def kitol(self):
        """A teljes lánc utáni egyetlen push: minden lépés lezárva, tiszta fa, zöld teljes kapu (push_elott.py). Piros kapunál nincs push."""
        a, self.lepes = self.teljes_lanc(), 'kitol'
        self.sema_kell(a)
        ag = (self.git('symbolic-ref', '--short', 'HEAD', hiba=False) or '').strip()
        if self.a.proba or ag != self.b['ag'] or self.git('merge-base', '--is-ancestor', a[-1]['fej'], 'HEAD', hiba=False) is None:
            raise Allj('kitolni csak a főpróba ágát lehet (%s), a lezárt lánc végéről; ez: „%s”' % (self.b['ag'], ag))
        fej = self.fej()
        db = self.jel_vagy('sema_db')
        if not os.path.isfile(db):
            raise Allj('a séma adatbázisa nincs meg (%s): előbb `foproba.py sema --munka %s`' % (db, self.m))
        self.py('kapu', 'eszkozok/push_elott.py', '--teljes', *(['--pr-cim', self.a.pr_cim] if self.a.pr_cim else []), env={'PARDES_DB': db})
        self.tiszta()
        if self.fej() != fej:
            raise Allj('a kapu alatt a fej elmozdult')
        self.fut('push', ['git', 'push', 'origin', 'HEAD:refs/heads/' + ag])
        print('KITOLVA: %s %s' % (ag, fej[:9]))

    def bemenet(self):
        l = self.lepes
        self.tiszta()
        ag = (self.git('symbolic-ref', '--short', 'HEAD', hiba=False) or '').strip()
        if not self.a.proba and ag != self.b['ag']:
            raise Allj('nem a főpróba ága: „%s” (kell: %s)' % (ag, self.b['ag']))
        if self.git('merge-base', '--is-ancestor', ALAPLAP, 'HEAD', hiba=False) is None:
            raise Allj('a gyűjtőág rögzített feje (%s) nem őse a fának' % ALAPLAP)
        if not any(x.endswith('.json') for x in os.listdir(self.env['PARDES_TANU_BDB'])):
            raise Allj('nincs Sefaria-archívum: PARDES_TANU_BDB=%s' % self.env['PARDES_TANU_BDB'])
        self.hely(3 if l == 'jel' else 2)
        ures = self.helyorzok()
        if ures:
            if not self.a.proba or any(x.startswith('bemenetek') and ' VART_' not in x for x in ures):
                raise Allj('kitöltetlen helyőrző (FUTOLAP.md 6. pont):\n  ' + '\n  '.join(ures))
            print('  FIGYELEM, kitöltetlen helyőrző; az éles menet itt megállna:\n    ' + '\n    '.join(ures))
        if l == 'elo':
            elter = [x for x in self.git('diff', '--name-only', ALAPLAP, 'HEAD').split('\n') if x and not x.startswith(REL + '/')]
            if elter:
                raise Allj('a gyűjtőág feje óta más is változott: %s' % ', '.join(elter[:8]))
        else:
            self.jegyzek_ellenoriz(LEPESEK[LEPESEK.index(l) - 1])
            self.lista_blobok(l)


def fejek(f):
    """A rögzített fejek, a kódcommitok teljessége szálanként, a listák és a foltok."""
    bem, ures = tsv(itt('bemenetek.tsv')), []
    for r in bem:
        if HELYORZO.fullmatch(r['fej']):
            print('%-10s %-9s %-42s %s' % (r['szal'], '-', r['ag'], 'MÉG KÉSZÜL (%s): az éles menet nélküle megáll' % r['fej'] if r['fej'].startswith('VART_') else 'KITÖLTETLEN'))
            ures += [r['szal']] if not r['fej'].startswith('VART_') else []
            continue
        van = f.git('rev-parse', '--verify', '%s^{commit}' % r['fej'], hiba=False)
        agak = [f.git('rev-parse', '--verify', '%s/%s' % (x, r['ag']), hiba=False) for x in ('refs/remotes/origin', 'refs/heads')]
        allapot = ('NINCS MEG' if not van else 'az ág feje' if agak[0] == van else 'a helyi ág feje, nincs kitolva' if agak[1] == van
                   else 'az ág neve itt nem ismert, a commit megvan' if not any(agak)
                   else 'az ág egy korábbi commitja (a fej: %s)' % next(x for x in agak if x)[:9])
        print('%-10s %-9s %-42s %s%s' % (r['szal'], r['fej'], r['ag'], allapot, '' if r['folt'] == '-' else '; folt: ' + r['folt']))
        if not van:
            raise Allj('a rögzített fej nincs a repóban: ' + r['fej'])
        f.fa(r['szal'])
    fej, kc = {r['szal']: r['fej'] for r in bem if not HELYORZO.fullmatch(r['fej'])}, tsv(itt('kodcommitok.tsv'))
    idegen = sorted({r['szal'] for r in kc} - set(KODSZALAK) - {'ismert'}) + sorted({r['szal'] for r in kc} - set(fej))
    if idegen:
        raise Allj('kodcommitok.tsv: ismeretlen vagy fej nélküli szál: ' + ', '.join(idegen))
    for szal in KODSZALAK:      # ezeknek az ágaknak minden commitja lépéshez sorolt; a futólap ágáról induló ágnak csak a saját commitjai
        if szal not in fej:
            continue
        s = [r for r in kc if r['szal'] == szal]
        ag = [x.split(' ', 1) for x in f.git('log', '--reverse', '--no-merges', '--format=%H %s', fej[szal], '^' + ALAPLAP, '^HEAD').split('\n') if x]
        ismert = {f.git('rev-parse', r['commit'] + '^{commit}').strip() for r in s}
        hianyzik = [x for x in ag if x[0] not in ismert]
        for h, t in hianyzik:
            print('BESOROLATLAN KÓDCOMMIT: %s %s' % (h[:9], t))
        print('kódcommit, %s: %d a jegyzékben, %d az ágon, besorolatlan %d' % (szal, len(ismert), len(ag), len(hianyzik)))
        if hianyzik or len(ismert) != len(s) or not ismert <= {x[0] for x in ag}:
            raise Allj('a kodcommitok.tsv nem fedi pontosan az ágat: ' + szal)
    if 'ismert' in fej:                 # a nyolcadik lista a saját ágáról jön; ott a listamappán kívül csak besorolt kódcommit állhat
        sorolt = {f.git('rev-parse', r['commit'] + '^{commit}').strip() for r in kc if r['szal'] == 'ismert'}
        for h in f.git('log', '--reverse', '--no-merges', '--format=%H', '%s..%s' % (ALAPLAP, fej['ismert'])).split():
            kint = [x for x in f.git('diff-tree', '--no-commit-id', '--name-only', '-r', h).split('\n')
                    if x and x != ISMERT_DONTES and not x.startswith(ISMERT + '/')]
            if bool(kint) != (h in sorolt):
                raise Allj('az ismert-ág commitja %s: %s: %s' % ('nincs besorolva (kodcommitok.tsv)' if kint else 'nem kódcommit', h[:9], ', '.join(kint[:5])))
            sorolt.discard(h)
        if sorolt:
            raise Allj('a kodcommitok.tsv `ismert` sora nincs az ismert-ágon: %s' % ', '.join(x[:9] for x in sorolt))
        kint = [x for x in f.git('diff', '--name-only', fej['ismert'], f.fa('ismert')).split('\n') if x and x != ISMERT_DONTES and not x.startswith(ISMERT + '/')]
        if kint:
            raise Allj('az ismert-ág foltja a listamappán kívül is ír: ' + ', '.join(kint))
    for r in tsv(itt('listak.tsv')):
        if r['szal'] == 'ismert':
            if f.git('rev-parse', '--verify', '%s:%s' % (f.fa('ismert'), r['ut']), hiba=False) is None:
                raise Allj('nincs ilyen lista az ismert-ágon: ' + r['ut'])
            continue
        a, b = (f.git('rev-parse', '--verify', '%s:%s' % (x, r['ut']), hiba=False) for x in (fej[r['szal']], fej['foltsor']))
        if not a or a != b:
            raise Allj('a foltsor-ág listája nem a rögzített fejé: %s' % r['ut'])
    print('a listák a foltsor-ágon bájtra a rögzített fejekéi')
    fak = ['HEAD', f.fa('ismert')] + [fej[x] for x in KODSZALAK if x in fej]
    nincs = [r['folt'] for r in tsv(itt('adatfoltok.tsv')) if all(f.git('cat-file', '-e', '%s:%s' % (x, r['folt']), hiba=False) is None for x in fak)]
    if nincs:
        raise Allj('az adatfoltok.tsv foltja egyik rögzített fában sem áll: ' + ', '.join(nincs))
    print('az adatfoltok mind megvannak: %d' % len(tsv(itt('adatfoltok.tsv'))))
    if ures:
        raise Allj('kitöltetlen fej: ' + ', '.join(ures))


def kesz_fazisok(allapot, l):
    """A lépés érvényes fázisai: a két fázis közti javítás a mérést, sor visszavonása a mintát is érvényteleníti."""
    ki = []
    for r in allapot:
        if r['lepes'] != l:
            continue
        if r['fazis'].startswith('javitas_'):
            ki = [x for x in ki if x not in (('meres', 'minta') if r['fazis'] == 'javitas_sor' else ('meres',))]
        else:
            ki.append(r['fazis'])
    return ki


def javit(f, l):
    """A javitasok.tsv jóváhagyott tételei (egy naplózott csere visszavonása vagy egy eszkozok/-commit), tételenként egy commit.

    Más út nincs: csak a megnevezett fájlok változhatnak, mindegyikük; utána a mérés, visszavont sornál a minta is újra fut."""
    a, kesz = f.allapot(), kesz_fazisok(f.allapot(), l)
    if 'iras' not in kesz or 'zaras' in kesz or a[-1]['lepes'] != l:
        raise Allj('javítani csak a futó lépést lehet, az `iras` fázisa után és a `zaras` előtt')
    f.lepes = l
    lancok = f.lancok() if l != 'elo' else []
    if f.fej() != a[-1]['fej'] and not f.csak_beallitas(a[-1]['fej'], lancok):
        raise Allj('a fa feje (%s) nem az utoljára rögzített (%s): `vissza` kell' % (f.fej()[:9], a[-1]['fej'][:9]))
    kezdet = f.lepes_kezdete()

    def uzenet(r):
        return 'F241-KI23.26: javítás a(z) %s lépésben: %s %s' % (l, r['fajta'], r['azonosito'])
    megvan = set(f.git('log', '--format=%s', kezdet + '..HEAD').split('\n'))
    sorok = [r for r in tsv(itt('javitasok.tsv')) if r['lepes'] == l and uzenet(r) not in megvan]
    if not sorok:
        raise Allj('javitasok.tsv: nincs új tétel ehhez a lépéshez')
    for r in sorok:
        if r['jovahagyta'].strip() in ('', '-') or not r['indok'].strip():
            raise Allj('javitasok.tsv: hiányzó jóváhagyás vagy indok: ' + r['azonosito'])
    piszkos = f.valtozott()
    idegen = [x for x in piszkos if x not in [MINTAK % y for y in lancok]]
    if idegen:
        raise Allj('a fa nem tiszta: ' + ', '.join(idegen[:8]))
    if piszkos:
        f.commit('F241-KI23.26: a(z) %s lépés vak mintáinak ítélete, a hibás sorokkal' % l)
    for r in sorok:
        with open(os.path.join(f.m, 'fazis_kezdet'), 'w') as g:
            g.write(f.fej())
        if r['fajta'] == 'sor':
            f.sort_visszavon(r)
        elif r['fajta'] == 'kod':
            f.kodjavitas(r)
        else:
            raise Allj('javitasok.tsv: ismeretlen fajta: ' + r['fajta'])
        irt, kell = set(f.valtozott()), set(r['fajlok'].split(' '))
        if irt != kell:
            raise Allj('%s: nem pontosan a megnevezett fájlok változtak; nem megnevezett: %s; megnevezett, de változatlan: %s (`vissza`, majd a '
                       '`fajlok` mező javítása)' % (r['azonosito'], ', '.join(sorted(irt - kell)) or '-', ', '.join(sorted(kell - irt)) or '-'))
        f.commit(uzenet(r) + '\n\n%s Jóváhagyta: %s.' % (r['indok'], r['jovahagyta']))
        f.rogzit(l, 'javitas_' + r['fajta'], 0)
    print('kész: %d tétel; ugyanaz a `lepes %s` hívás a méréstől folytatja' % (len(sorok), l))


def lepes(f, l, meddig):
    a = f.allapot()
    kesz = kesz_fazisok(a, l)
    i = LEPESEK.index(l)
    if i and not any(r['lepes'] == LEPESEK[i - 1] and r['fazis'] == 'zaras' for r in a):
        raise Allj('az előző lépés (%s) nincs lezárva' % LEPESEK[i - 1])
    if any(r['lepes'] in LEPESEK and LEPESEK.index(r['lepes']) > i for r in a):       # a `sema` sor nem lépés
        raise Allj('egy későbbi lépés már elindult')
    f.lepes = l
    itelt = f.lancok() if 'minta' in kesz and 'minoseg' not in kesz and l != 'elo' else ()
    if a and f.fej() != a[-1]['fej'] and not f.csak_beallitas(a[-1]['fej'], itelt) and not (l == 'proza' and 'bemenet' in kesz and 'iras' not in kesz):
        raise Allj('a fa feje (%s) nem az utoljára rögzített (%s): a megállt fázis nyoma, `vissza` kell' % (f.fej()[:9], a[-1]['fej'][:9]))
    for fz in FAZISOK:
        if fz in kesz:
            continue
        if f.a.csak_iras and fz in ('meres', 'minta', 'minoseg') and l != 'elo':
            print('== %s / %s  KIHAGYVA (--csak-iras)' % (l, fz))
            continue
        print('== %s / %s  %s' % (l, fz, time.strftime('%H:%M:%S')), flush=True)
        if fz in ('iras', 'meres', 'minta', 'minoseg') and not os.environ.get('PARDES_SOR_TARTVA') and not f.a.sor_nelkul:
            raise Allj('nehéz fázis: a gépsoron át indítsd (FUTOLAP.md 3. pont)')
        t = time.time()
        with open(os.path.join(f.m, 'fazis_kezdet'), 'w') as g:
            g.write(f.fej())
        if fz not in ('bemenet', 'minoseg'):        # a próza írása előtt csak az ítélő fájlja lehet commitolatlan
            f.tiszta([REL + '/proza_elfogad.txt'] if (l, fz) == ('proza', 'iras') else ())
        if fz == 'iras' and l == 'proza':
            # csak a hiánytalanul beírt próza után léphet tovább; a félbemaradtnál a beíró a már cserélt szövegen megáll (`vissza`)
            if f.jel_vagy('proza_beirva') not in f.git('log', '--format=%H', '%s..HEAD' % f.lepes_kezdete()).split('\n'):
                f.iras_proza()
            f.iras_proza_zar()
        elif fz == 'iras':
            getattr(f, 'iras_' + l)()
        elif fz in ('meres', 'minta') and l == 'elo':
            print('  nincs mérendő')
        else:
            kod = getattr(f, fz)()
            if kod == VAR:
                return VAR
        f.rogzit(l, fz, time.time() - t)
        if fz == meddig:
            print('megállt a(z) %s fázis után (--meddig)' % fz)
            return 0
    print('KÉSZ: %s' % l)
    return 0


def vissza(f):
    """A félbemaradt fázis visszavétele: a fa az utoljára rögzített fejre; csak a saját, helyi commitokat dobja el."""
    a = f.allapot()
    if not a:
        raise Allj('nincs rögzített fázis')
    cel = a[-1]['fej']
    ut = os.path.join(f.m, 'fazis_kezdet')      # a megállt fázis induló feje: a közben commitolt jóváhagyás megmarad
    if os.path.exists(ut):
        with open(ut) as g:
            kezdet = g.read().strip()
        if f.fej() != kezdet and f.git('merge-base', '--is-ancestor', cel, kezdet, hiba=False) is not None \
                and f.git('merge-base', '--is-ancestor', kezdet, 'HEAD', hiba=False) is not None:
            cel = kezdet
        elif f.fej() == kezdet:
            cel = kezdet
    if f.git('merge-base', '--is-ancestor', cel, 'HEAD', hiba=False) is None:
        raise Allj('a rögzített fej nem őse a mai fejnek: kézi vizsgálat kell')
    tav = f.git('rev-parse', '--verify', 'origin/' + f.b['ag'], hiba=False)
    if tav and f.git('merge-base', '--is-ancestor', tav.strip(), cel, hiba=False) is None:
        raise Allj('a távoli ág a rögzített fejnél tovább jutott: nem veszem vissza')
    ment = 'refs/foproba/megallt_%s' % time.strftime('%Y%m%d_%H%M%S')
    f.git('update-ref', ment, 'HEAD')
    f.git('reset', '-q', '--hard', cel)
    f.git('clean', '-fdq', '--', 'adat', 'konkordancia', 'naplok', 'eszkozok', 'motivumok')
    f.elotte_torol()
    print('visszavéve: %s (%s / %s); a megállt állapot commitjai: %s' % (cel[:9], a[-1]['lepes'], a[-1]['fazis'], ment))


LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
# a lapgenerálás után csak mérési és naplófájl változhat; minden más a lapot elavulttá teszi
MERES_UTAN = re.compile(r'^(naplok/(BEOLVASZTAS/foproba|KI16_meres|K54_meres)/|adat/(lap_hibaszam|szamlalo_meresek|hibaokok|hibaok_kivetel)\.tsv$)')


def jegyzekek_ellenoriz(f):
    """Minden jegyzett fájl a rá érvényes (utolsó) sorral mérve: a lépések sorrendben, végül a lánc utáni beolvasztások
    jegyzéke, a `jegyzek/javitas2.tsv` (DT-F241dni; `jegyzek_javitas2.py` írja; nem lépés, ezért nincs a LEPESEK-ben)."""
    ervenyes = {r['ut']: (r['sha256'], 'a(z) %s lépés' % l) for l in LEPESEK for r in tsv(itt('jegyzek/%s.tsv' % l))}
    ut = itt('jegyzek/javitas2.tsv')
    if os.path.exists(ut):
        with open(ut, encoding='utf-8') as g:
            m = re.match(r'#.*\bscope=[0-9a-f]+\.\.([0-9a-f]{7,40}) ', g.readline())
        if not m:
            raise Allj('a javitas2 jegyzék fejlécében nincs fej (scope=alap..fej)')
        if f.git('merge-base', '--is-ancestor', m.group(1), 'HEAD', hiba=False) is None:
            raise Allj('a javitas2 jegyzék feje (%s) nem őse a HEAD-nek' % m.group(1))
        ervenyes.update((r['ut'], (r['sha256'], 'a javitas2 jegyzék')) for r in tsv(ut))
    for x, (h, honnan) in ervenyes.items():
        van = os.path.join(GY, x)
        if (sha256(van) if os.path.exists(van) else 'törölve') != h and not MERES_UTAN.match(x):
            raise Allj('%s óta változott: %s' % (honnan, x))


def olvaso(f, mappa):
    """D116: olvasó csak végleges lapon. Minden lépés lezárva, a rögzített fejek állnak, a lapok a mai fából készültek."""
    fejek(f)
    f.tiszta()
    a = f.allapot()
    hiany = [l for l in LEPESEK if not any(r['lepes'] == l and r['fazis'] == 'zaras' for r in a)]
    if hiany:
        raise Allj('nem végleges lap: nincs lezárva: %s' % ', '.join(hiany))
    f.sema_kell(a)
    jegyzekek_ellenoriz(f)
    with open(os.path.join(mappa, 'FEJ'), encoding='utf-8') as g:
        lapfej = g.read().strip()
    if f.git('merge-base', '--is-ancestor', lapfej, 'HEAD', hiba=False) is None:
        raise Allj('a lapok feje (%s) nem a főpróba-ág commitja' % lapfej[:9])
    if f.git('merge-base', '--is-ancestor', a[-1]['fej'], lapfej, hiba=False) is None:
        raise Allj('a lapok az utolsó lezárt lépés (%s) előtt készültek: %s' % (a[-1]['fej'][:9], lapfej[:9]))
    mas = [x for x in f.git('diff', '--name-only', '--no-renames', lapfej, 'HEAD').split('\n') if x and not MERES_UTAN.match(x)]
    if mas:
        raise Allj('a lapok generálása óta a fa változott: %s' % ', '.join(mas[:8]))
    mert = {r['lap']: (r['lap_sha256'], r['fej']) for r in tsv(os.path.join(GY, 'adat/lap_hibaszam.tsv'))}
    for l in LAPOK:
        h = sha256(os.path.join(mappa, 'lexikon', l + '_TUDOMANYOS.md'))
        if mert.get(l) != (h, lapfej):
            raise Allj('a(z) %s lap nem az, amelynek a hibaszáma az adat/lap_hibaszam.tsv-ben áll' % l)
        print('%-15s %s' % (l, h))
    print('OLVASÁS INDÍTHATÓ: lapfej=%s, főpróba-fej=%s, ts=%s' % (lapfej[:9], f.fej()[:9], f.ts))


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('mod', choices=('allapot', 'fejek', 'lepes', 'javit', 'vissza', 'sema', 'kitol', 'olvaso'))
    p.add_argument('lepes', nargs='?', choices=LEPESEK)
    p.add_argument('--munka', required=True)
    p.add_argument('--meddig', choices=FAZISOK)
    p.add_argument('--db', help='(sema) az épülő adatbázis útja a repón kívül (alap: MAPPA/pardes_veg.db)')
    p.add_argument('--lapok', help='(olvaso) a lap_hibaszam.py --generalj mappája')
    p.add_argument('--modell', default='Claude Opus 5.6', help='a futtató tényleges modellje (a commitok Co-Authored-By sora)')
    p.add_argument('--iro', default='claude-opus-5-6', help='a beírás írója a vak mintában; az ítélő nem lehet azonos vele')
    p.add_argument('--proba', action='store_true', help='eldobható klón: push nincs, az ág neve szabad')
    p.add_argument('--csak-iras', action='store_true', help='csak --proba mellett: a mérés, a minta és a minőségőr kimarad')
    p.add_argument('--probaitelet', action='store_true', help='csak --proba mellett: kimondott próbaérték az ítéletek helyén (száraz menet)')
    p.add_argument('--pr-cim', help='(kitol) a PR címe a kapu E16 lépésének')
    p.add_argument('--sor-nelkul', action='store_true', help='a gépsor-ellenőrzés kikapcsolása (csak saját eldobható próbán)')
    a = p.parse_args()
    if (a.mod in ('lepes', 'javit')) != bool(a.lepes):
        p.error('a `lepes` és a `javit` módhoz kell a lépés neve, a többihez nem')
    if (a.csak_iras or a.probaitelet) and not a.proba:
        p.error('a --csak-iras és a --probaitelet csak eldobható klónon (--proba) adható')
    if (a.mod == 'olvaso') != bool(a.lapok):
        p.error('az `olvaso` módhoz kell a --lapok')
    if a.db and a.mod != 'sema':
        p.error('a --db csak a `sema` módban adható')
    os.makedirs(os.path.abspath(a.munka), exist_ok=True)
    f = None
    try:
        f = Futas(a)
        if a.mod == 'allapot':
            for r in f.allapot():
                print('%-8s %-11s %s %6s mp %s' % (r['lepes'], r['fazis'], r['fej'][:9], r['mp'], r['ido']))
            print('fej: %s | ts=%s' % (f.fej()[:9], f.ts))
        elif a.mod == 'fejek':
            fejek(f)
        elif a.mod == 'javit':
            javit(f, a.lepes)
        elif a.mod == 'vissza':
            vissza(f)
        elif a.mod == 'sema':
            f.sema()
        elif a.mod == 'kitol':
            f.kitol()
        elif a.mod == 'olvaso':
            olvaso(f, os.path.abspath(a.lapok))
        else:
            return lepes(f, a.lepes, a.meddig)
    except Allj as e:
        print('ÁLLJ: %s' % e, flush=True)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
