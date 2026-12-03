#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lapgen_teszt_kapu.py -- F251 (D48 2. kapu): a lapgen-tesztsorban nem lehet új bukás.

Miért: 2026-12-01-én háromszor jött öröklött lapgen-tesztbukás (a main-en is bukó teszt a PR-nak tűnt), és a gazda nem látta,
melyik bukás új. Az alapvonal adat: `adat/lapgen_ismert_bukasok.tsv` (SEMA 2.83); a mai main-en ismert bukás nem állítja meg a
push-t, minden más bukás igen.

Két feladat:
  * `--futtat` -- lefuttatja a lapgen-tesztsort (`eszkozok/lapgen/tesztek/futtat.py`; az a gép közös sorában fut, `gepsor.py`:
    kizárólagos jegy: gépenként egy lapgen-tesztsor fut egyszerre, 3–4 GB; a teljes sor 501 teszt, mérve kb. 18 perc), és a bukásokat az alapvonallal veti össze. `--kimenet <fájl>`: futás helyett egy
    mentett kimenetet minősít (pl. a gazda saját futását, hogy a 18 perces futás ne ismétlődjön).
  * `--kapu [--alap origin/main]` -- a lista érvényes, és csak a `main`-en mért bukással bővülhet (gyors, futás nélkül; CI és push előtt).

Minősítés (egy bukás = a unittest `FAIL:`/`ERROR:` sora, a hozzá tartozó traceback-blokkal):
  * ismert -- a (tesztfájl, `Osztály.metódus`) a listán áll, és a sor `minta` kifejezése illeszkedik a bukás saját blokkjára;
  * ÚJ BUKÁS -- minden más (nincs a listán, vagy más okból bukik: a minta nem illeszkedik; a modul importhibája is). Kilépés: 1.
  * JELZÉS, nem bukás (az integrátor döntése, 2026-12-01): a listás teszt zöld lett vagy eltűnt -- a sor kivehető a listából.

Egy sor: `tesztfajl` (`teszt_kartya.py`, az `eszkozok/lapgen/tesztek/` alatt) · `teszt` (`Osztály.metódus`) · `minta` (reguláris
kifejezés a bukás blokkjára a fejsor nélkül, kötelező, legalább 12 karakter: a mért assert-üzenet vagy a traceback forrássorának
jellemző része; az általános szöveg -- `AssertionError`, `Traceback (most recent call last)`, `False is not true`, a kivétel
osztályneve -- nem számít bele: nélküle is legalább 8 betű vagy számjegy kell) · `ok` · `feltetel` (mikor szűnik meg) · `megmert`
(`ÉÉÉÉ-HH-NN main@<commit>`: a main commitja, amelyen a bukást mérték).

Mit NEM mér: hogy a listás teszt a mintán belül rosszabbul bukik-e (ugyanaz az üzenet, más szám); hogy a minta a sajátos részén
belül elég szűk-e (a kapu csak az általános szöveget szűri ki); mentett kimenetnél (`--kimenet`) hogy egy listás teszt futott-e (a
nem bukott listás teszt ott nem „zöld”, csak „nem bukott a kimenetben”); a gyors (`--gyors`) push előtti
próbában nem fut (a teljes kapu futtatja, lapgen-érintő diffnél); a CI-ben nem fut (nincs lapgen-futás a CI-ben).

CLI:
    python eszkozok/lapgen_teszt_kapu.py --futtat [--kimenet <mentett kimenet>]
    python eszkozok/lapgen_teszt_kapu.py --kapu [--alap origin/main]
Kilépési kód: 0 rendben, 1 új bukás / listahiba, 2 hívási hiba.
"""
import argparse
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTA_UT = 'adat/lapgen_ismert_bukasok.tsv'
TESZT_MAPPA = 'eszkozok/lapgen/tesztek'
OSZLOPOK = ['tesztfajl', 'teszt', 'minta', 'ok', 'feltetel', 'megmert']
MEGMERT_MINTA = re.compile(r'^\d{4}-\d{2}-\d{2} main@[0-9a-f]{7,40}$')
MIN_MINTA_HOSSZ = 12
MIN_SAJAT = 8   # a minta általános szöveg nélküli része: legalább ennyi betű vagy számjegy
# a minta általános része (F251 ellenőr 1, 2.): ez minden bukásra illik, a tesztből semmit nem hordoz (a traceback kerete is: fájlút, sorszám, tesztnév)
ALTALANOS = re.compile(r'Traceback|\(?most recent call last\)?|\(?most recent call|\(?most recent|False is not true|True is not false|\b\w*(?:Error|Exception)\b|File \"[^\"]*\"|\bline \d+|\btest_\w+|\bteszt_\w+(?:\.py)?')
# `FAIL: test_x (teszt_kartya.Osztaly.test_x)`; importhibánál `ERROR: teszt_x (unittest.loader._FailedTest.teszt_x)`
# subTest-bukásnál a zárójel után `[üzenet]` vagy `(param=…)` áll
FEJ_SOR = re.compile(r'^(FAIL|ERROR): (\w+) \(([\w.]+)\)(?: \[.*\]| \(.*\))?\s*$')
ELVALASZTO = re.compile(r'^(?:=|-){20,}\s*$')


def sorok_szovegbol(szoveg):
    """A TSV szövegéből [(sorszám, {oszlop: érték})]; `#` kezdetű és üres sor kimarad; a fejléc ellenőrzött. Hiba: ValueError."""
    ki, fejlec = [], None
    for i, s in enumerate(szoveg.splitlines(), 1):
        if not s.strip() or s.startswith('#'):
            continue
        mezok = s.split('\t')
        if fejlec is None:
            if mezok != OSZLOPOK:
                raise ValueError('a fejléc eltér (kell: %s)' % '\t'.join(OSZLOPOK))
            fejlec = mezok
            continue
        if len(mezok) != len(OSZLOPOK):
            raise ValueError('%d. sor: %d mező (kell: %d)' % (i, len(mezok), len(OSZLOPOK)))
        ki.append((i, dict(zip(OSZLOPOK, mezok))))
    return ki


def betolt(gyoker=None):
    ut = os.path.join(gyoker or ROOT, LISTA_UT)
    if not os.path.isfile(ut):
        return []
    with open(ut, encoding='utf-8', newline='') as f:
        return sorok_szovegbol(f.read())


def bukasok(kimenet):
    """A unittest-kimenet bukásai: [(tesztfajl, 'Osztály.metódus', blokk)]. A blokk a `FAIL:`/`ERROR:` sortól a következő
    elválasztó-fejig tart (a traceback és az assert-üzenet). Importhibánál a tesztfájl a hiányzó modul neve, a teszt `*`."""
    sorok = kimenet.splitlines()
    ki = []
    for i, s in enumerate(sorok):
        m = FEJ_SOR.match(s)
        if not m:
            continue
        j = i + 1
        while j < len(sorok) and not (FEJ_SOR.match(sorok[j]) or (ELVALASZTO.match(sorok[j]) and j + 1 < len(sorok)
                                                                    and FEJ_SOR.match(sorok[j + 1]))):
            j += 1
        blokk = '\n'.join(sorok[i:j])
        tagok = m.group(3).split('.')
        if tagok[0] == 'unittest':                       # a modul nem tölthető be: `unittest.loader._FailedTest.<modul>`
            ki.append((m.group(2) + '.py', '*', blokk))
        elif len(tagok) == 2:                            # osztályszintű hiba: `setUpClass (modul.Osztály)`
            ki.append((tagok[0] + '.py', '%s.%s' % (tagok[1], m.group(2)), blokk))
        elif len(tagok) == 1:                            # modulszintű hiba: `setUpModule (modul)`
            ki.append((tagok[0] + '.py', m.group(2), blokk))
        else:
            ki.append((tagok[-3] + '.py', '.'.join(tagok[-2:]), blokk))
    return ki


def osszegzo(kimenet):
    """A futás összegző sora (`Ran N tests`), ha van: (futott, bukott a FAILED sorból) vagy None."""
    m = re.search(r'^Ran (\d+) tests?', kimenet, re.MULTILINE)
    if not m:
        return None
    f = re.findall(r'^FAILED \((.*)\)\s*$', kimenet, re.MULTILINE)
    bukott = sum(int(x) for x in re.findall(r'(?:failures|errors|unexpected successes)=(\d+)', f[-1])) if f else 0
    return int(m.group(1)), bukott


def teszt_letezik(fajl, teszt, gyoker=None):
    ut = os.path.join(gyoker or ROOT, TESZT_MAPPA, fajl)
    if not os.path.isfile(ut):
        return False
    with open(ut, encoding='utf-8') as f:
        tartalom = f.read()
    return re.search(r'def %s\(' % re.escape(teszt.split('.')[-1]), tartalom) is not None


def minta_terep(blokk):
    """A blokk része, amelyre a minta illeszkedhet: a traceback-tól (ha nincs: a fejsor után), hogy a fejsor tesztneve ne
    illeszkedjen."""
    sorok = blokk.split('\n')
    for i, s in enumerate(sorok):
        if s.startswith('Traceback'):
            return '\n'.join(sorok[i:])
    return '\n'.join(sorok[1:])


def minosit(kimenet, sorok, letezik=teszt_letezik, teljes=True):
    """(ujak, ismertek, jelzesek): ujak = [(fajl, teszt, ok)], ismertek = [(fajl, teszt)], jelzesek = [szöveg]. `teljes=False`
    (mentett kimenet): a nem bukott listás teszt csak „nem bukott a kimenetben”, mert a kimenet részleges futásé is lehet."""
    lista = {(s['tesztfajl'], s['teszt']): s for _, s in sorok}
    ujak, ismertek, jelzesek, bukott = [], [], [], set()
    for fajl, teszt, blokk in bukasok(kimenet):
        bukott.add((fajl, teszt))
        s = lista.get((fajl, teszt))
        if s is None:
            ujak.append((fajl, teszt, 'nincs az ismert listán'))
        elif not re.search(s['minta'], minta_terep(blokk)):
            ujak.append((fajl, teszt, 'a listán áll, de más okból bukik (a minta nem illeszkedik: %s)' % s['minta']))
        else:
            ismertek.append((fajl, teszt))
    # a nem futott tesztek: a modul nem tölthető be (`*`) vagy a modul (`setUpModule`), ill. az osztály (`Osztály.setUpClass`) előkészítése bukott
    kiesett_modul = {f for f, t in bukott if t == '*' or '.' not in t}
    kiesett_osztaly = {(f, t.split('.')[0]) for f, t in bukott if '.' in t and t.split('.')[-1].startswith(('setUp', 'tearDown'))}
    for (fajl, teszt) in sorted(lista):
        if (fajl, teszt) in bukott:
            continue
        if fajl in kiesett_modul or (fajl, teszt.split('.')[0]) in kiesett_osztaly:
            jelzesek.append('a listás teszt nem futott (%s %s): a modul vagy az osztály előkészítése elbukott' % (fajl, teszt))
        elif not teljes:
            jelzesek.append('a listás teszt nem bukott a mentett kimenetben (%s %s): csak a teljes sor futásánál vehető ki a listából'
                            % (fajl, teszt))
        elif not letezik(fajl, teszt):
            jelzesek.append('a listás teszt eltűnt (%s %s): a sor kivehető a listából' % (fajl, teszt))
        else:
            jelzesek.append('a listás teszt zöld (%s %s): a sor kivehető a listából' % (fajl, teszt))
    return ujak, ismertek, jelzesek


def sajat_resz(minta):
    """A minta betűi és számjegyei az általános szöveg nélkül (az escape-elt jel önmagát adja; a reguláris osztályjel -- szó,
    számjegy, szóköz, szóhatár -- nem számít)."""
    szoveg = re.sub(r'\\[wWdDsSbB]', ' ', minta)
    szoveg = re.sub(r'\\(.)', r'\1', szoveg)
    szoveg = ALTALANOS.sub(' ', szoveg)
    return sum(1 for c in szoveg if c.isalnum())


def sor_hibai(sor):
    h = []
    for o in OSZLOPOK:
        if not sor[o].strip():
            h.append('üres mező: %s' % o)
    if sor['tesztfajl'] and not re.match(r'^teszt_\w+\.py$', sor['tesztfajl']):
        h.append('a `tesztfajl` alakja `teszt_<név>.py`')
    if sor['teszt'] and not re.match(r'^\w+\.\w+$', sor['teszt']):
        h.append('a `teszt` alakja `Osztály.metódus`')
    if sor['megmert'].strip() and not MEGMERT_MINTA.match(sor['megmert']):
        h.append('a `megmert` alakja `ÉÉÉÉ-HH-NN main@<commit>` (kapott: %r)' % sor['megmert'])
    if sor['minta'].strip():
        try:
            if len(sor['minta'].strip()) < MIN_MINTA_HOSSZ or re.search(sor['minta'], ''):
                h.append('a `minta` legalább %d karakteres, üres szövegre nem illeszkedő kifejezés (a mért assert-üzenet része)'
                         % MIN_MINTA_HOSSZ)
            elif sajat_resz(sor['minta']) < MIN_SAJAT:
                h.append('a `minta` általános szövegen (%s) kívül legalább %d betűt vagy számjegyet hordoz: a mért assert-üzenet '
                         'vagy a traceback forrássorának sajátos része' % ('AssertionError, Traceback, False is not true, kivételnév',
                                                                            MIN_SAJAT))
        except re.error as ex:
            h.append('a `minta` nem érvényes reguláris kifejezés: %s' % ex)
    return h


def git(*args):
    p = subprocess.run(('git',) + args, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout.decode('utf-8', 'replace')


def kapu(alap):
    """A lista hibái (üres: rendben). Az `alap`-hoz képest új vagy módosított sor `megmert` commitja az `origin/main` története,
    és azon a tesztfájl és a tesztmetódus már állt. A sor törlése (a lista csökkenése) szabad."""
    try:
        mai = betolt()
    except ValueError as ex:
        return ['%s: %s' % (LISTA_UT, ex)]
    hibak, kulcsok = [], set()
    for i, s in mai:
        for h in sor_hibai(s):
            hibak.append('%s %d. sor (%s %s): %s' % (LISTA_UT, i, s['tesztfajl'], s['teszt'], h))
        k = (s['tesztfajl'], s['teszt'])
        if k in kulcsok:
            hibak.append('%s %d. sor: ismétlődő sor (%s %s)' % (LISTA_UT, i, k[0], k[1]))
        kulcsok.add(k)
    if not alap:
        return hibak
    rc, regi = git('show', '%s:%s' % (alap, LISTA_UT))
    try:
        regi_sorok = {(x['tesztfajl'], x['teszt']): x for _, x in sorok_szovegbol(regi)} if rc == 0 and regi.strip() else {}
    except ValueError:
        regi_sorok = {}
    for i, s in mai:
        if regi_sorok.get((s['tesztfajl'], s['teszt'])) == s:
            continue
        m = re.search(r'main@([0-9a-f]{7,40})$', s['megmert'])
        if not m:
            continue
        sha = m.group(1)
        if git('cat-file', '-e', sha + '^{commit}')[0] != 0:
            hibak.append('%s %d. sor: a `megmert` commitja nem létezik: %s' % (LISTA_UT, i, sha))
            continue
        if git('merge-base', '--is-ancestor', sha, 'origin/main')[0] != 0:
            hibak.append('%s %d. sor: a `megmert` commitja (%s) nem az origin/main története; a lista csak a `main`-en mért '
                         'bukással bővülhet' % (LISTA_UT, i, sha))
            continue
        rc3, tartalom = git('show', '%s:%s/%s' % (sha, TESZT_MAPPA, s['tesztfajl']))
        if rc3 != 0:
            hibak.append('%s %d. sor: a(z) %s nem állt a `megmert` commitján (%s)' % (LISTA_UT, i, s['tesztfajl'], sha))
        elif not re.search(r'def %s\(' % re.escape(s['teszt'].split('.')[-1]), tartalom):
            hibak.append('%s %d. sor: a(z) %s tesztnév nem állt a `megmert` commitján (%s)' % (LISTA_UT, i, s['teszt'], sha))
    return hibak


def futtat(kimenet_fajl=None):
    if kimenet_fajl:
        with open(kimenet_fajl, encoding='utf-8', errors='replace') as f:
            kimenet = f.read()
        rc = None
    else:
        p = subprocess.run([sys.executable, os.path.join(TESZT_MAPPA, 'futtat.py')], cwd=ROOT,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        kimenet = p.stdout.decode('utf-8', 'replace')
        rc = p.returncode
    try:
        sorok = betolt()
    except ValueError as ex:
        print('HIBA: %s: %s' % (LISTA_UT, ex))
        return 1
    osz = osszegzo(kimenet)
    if osz is None:
        print('HIBA: a lapgen-tesztsor kimenetében nincs összegző sor (`Ran N tests`): a futás nem fejeződött be.')
        print('\n'.join(kimenet.splitlines()[-20:]))
        return 1
    ujak, ismertek, jelzesek = minosit(kimenet, sorok, teljes=not kimenet_fajl)
    futott, bukott = osz
    if bukott != len(ujak) + len(ismertek):
        print('HIBA: az összegző sor %d bukást mond, az azonosított bukás %d: a kimenet nem értelmezhető biztosan.'
              % (bukott, len(ujak) + len(ismertek)))
        return 1
    if rc not in (None, 0, 1):
        print('HIBA: a futtató kilépési kódja %s.' % rc)
        return 1
    for j in jelzesek:
        print('JELZÉS ' + j)
    for fajl, teszt, ok in ujak:
        print('ÚJ BUKÁS %s %s: %s' % (fajl, teszt, ok))
    print('lapgen-tesztsor: futott %d, bukott %d (ismert %d, új %d); az ismert lista %d sor.'
          % (futott, bukott, len(ismertek), len(ujak), len(sorok)))
    if ujak:
        print('A push ne menjen: új bukás a lapgen-tesztsorban (D48 2.). Ha a bukás a main-en is áll, a sor a main-en mérve kerül '
              'a %s-be (SEMA 2.83).' % LISTA_UT)
        return 1
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--futtat', action='store_true', help='a lapgen-tesztsor futtatása és minősítése')
    ap.add_argument('--kimenet', help='futás helyett egy mentett kimenet minősítése')
    ap.add_argument('--kapu', action='store_true', help='a lista érvényessége és bővülésének feltétele')
    ap.add_argument('--alap', default='origin/main')
    a = ap.parse_args(argv)
    if a.kapu == a.futtat:
        ap.error('pontosan egy kell: --futtat vagy --kapu')
    if a.kapu:
        hibak = kapu(a.alap)
        for h in hibak:
            print('HIBA ' + h)
        if hibak:
            print('%s: %d hiba' % (LISTA_UT, len(hibak)))
        else:
            print('%s: %d sor, 0 hiba' % (LISTA_UT, len(betolt())))
        return 1 if hibak else 0
    return futtat(a.kimenet)


if __name__ == '__main__':
    sys.exit(main())
