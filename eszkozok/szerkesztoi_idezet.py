#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szerkesztoi_idezet.py -- F295: a szerkesztő szó szerinti idézetének őre (E50).

A szerkesztő, 2026-12-10: „ilyen ne történhet meg hogy a saját szavaimat karcsúsitod”.
A szabály és a mért kár: `CSAPDAK.md` „A szerkesztő mondata nem rövidíthető”.

Mit csinál: egy szabályfájl (CLAUDE.md, IRANY.md, MUNKAMENET.md, CSAPDAK.md, DONTESEK.md, naplok/F*_IRANYITAS.md,
a briefek) régi és új szövegét összeveti. A szerkesztőhöz kötött idézet („…” legalább 3 szó és 10 karakter, és a
előtte lévő 100 karakterben, ugyanabban a sorban a szerkesztőre mutató jelzés áll: szerkesztő (a szerkesztőbizottság
nem), a te szavad / mondatod / kérésed, „a felhasználó” 85 karakteren belül) a régi szövegben van, az újban nincs -> HIBA, kivéve, ha (1) az idézet szó szerint, teljes
egészében megmarad a repó másik fájljában ÉS (2) a régi hely új szövege többször nevezi meg azt a fájlt, mint a régi (új hivatkozás).
Törölt vagy átnevezett fájlnál a (2) nem kérhető: elég, hogy az idézet másik fájlban megvan.
A rövidítés a szerkesztő mondatát soha nem érintheti: ha a hely szűk, a mondat a szabályhelyére költözik, változatlanul.

Ugyanez a mag őrzi a felhasználói memóriamappát (tanulságfájl és archivum; a repón kívül): `--memoria <mappa>`
(l. lent), egy idézet-főkönyvvel (`.szerkesztoi_idezetek.json`).

Mit NEM mér: a jelöletlenül átvett vagy átfogalmazva rögzített kérést (nincs „…” idézet, nincs mit összevetni); a több
sorra tört idézetet; azt, hogy a szerkesztő mondatát valaki jól idézte-e eredetileg; az új, helytelenül idézett
mondatot. Javított elírás az idézetben is hiba: a szerkesztő szavát csak ő javíthatja.

CLI (a repó gyökeréből):
    python eszkozok/szerkesztoi_idezet.py --alap origin/main [--fej HEAD]      # repó-kapu (E50)
    python eszkozok/szerkesztoi_idezet.py --memoria <mappa>                    # a memóriamappa ellenőrzése
    python eszkozok/szerkesztoi_idezet.py --memoria <mappa> --rogzit           # ellenőrzés + főkönyv frissítése, ha rendben
Kilépési kód: 0 rendben, 1 van HIBA, 2 hívási hiba.
"""

import argparse
import json
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# a védett szabályfájlok (repó-relatív, / jellel)
VEDETT_FIX = ('CLAUDE.md', 'IRANY.md', 'MUNKAMENET.md', 'CSAPDAK.md', 'DONTESEK.md')
VEDETT_MINTA = re.compile(r'^(?:naplok/F\d+[A-Za-z0-9_]*_IRANYITAS\.md|F\d+_[A-Za-z0-9_]+_BRIEF\.md)$')

IDEZET = re.compile(r'„([^„”\n]+)”')
SZERKESZTOI_UTALAS = re.compile(r'szerkeszt[őo](?!bizotts)|a te (?:szavad|mondatod|kérésed)', re.IGNORECASE)
FELHASZNALOI_UTALAS = re.compile(r'felhasználó', re.IGNORECASE)   # a régi szóhasználat; szűkebb ablakban (FELHASZNALO_ABLAK)
ABLAK = 100          # az idézet előtti, ugyanabban a sorban vizsgált karakterek („szerkesztő”, „a te szavad”)
FELHASZNALO_ABLAK = 85   # a régi „felhasználó” szóhasználat szűkebb ablaka (hamis riasztás ellen)
MIN_SZO, MIN_KARAKTER = 3, 10
FOKONYV = '.szerkesztoi_idezetek.json'


def vedett(rel):
    rel = rel.replace('\\', '/')
    return rel in VEDETT_FIX or bool(VEDETT_MINTA.match(rel))


def _norm(s):
    return re.sub(r'\s+', ' ', s).strip()


MONDATHATAR = re.compile(r'[.!?]\s+[A-ZÁÉÍÓÖŐÚÜŰ]')   # a jelzés és az idézet közt új mondat kezdődik: nem hozzá tartozik


def _kotott(minta, elotte):
    """True, ha az idézet előtti szakaszban a jelzés áll, és utána (az idézetig) nem kezdődik új mondat."""
    jelzesek = list(minta.finditer(elotte))
    return bool(jelzesek) and not MONDATHATAR.search(elotte[jelzesek[-1].end():])


def idezetek(szoveg):
    """A szerkesztőhöz kötött idézetek (normalizált szöveggel) halmaza."""
    ki = set()
    for sor in szoveg.splitlines():
        for m in IDEZET.finditer(sor):
            t = _norm(m.group(1))
            if len(t) < MIN_KARAKTER or len(t.split()) < MIN_SZO:
                continue
            if (_kotott(SZERKESZTOI_UTALAS, sor[max(0, m.start() - ABLAK):m.start()])
                    or _kotott(FELHASZNALOI_UTALAS, sor[max(0, m.start() - FELHASZNALO_ABLAK):m.start()])):
                ki.add(t)
    return ki


def hivatkozas_db(szoveg, rel):
    """Hányszor nevezi meg a szöveg a fájlt (a fájlnévvel; az útvonal is a fájlnévre végződik)."""
    return szoveg.replace(chr(92), '/').count(rel.replace(chr(92), '/').rsplit('/', 1)[-1])


def elveszett(regi_idezetek, regi_hiv, uj, hol_van):
    """regi_idezetek: a régi szöveg szerkesztői idézetei; regi_hiv(fájl) -> hányszor nevezte meg a régi szöveg a fájlt;
    uj: az új szöveg (None: a fájl megszűnt). hol_van(idezet) -> [másik fájl relatív útjai], ahol az idézet szó szerint,
    „…” között áll. Védett a veszteség, ha az idézet máshol megvan, és az új szöveg többször nevezi meg azt a fájlt,
    mint a régi (a hivatkozást a rövidítéssel együtt kell felvenni; a meglévő, máshonnan származó említés nem számít).
    Törölt fájlnál elég, hogy az idézet máshol megvan. Visszaad: [(idezet, ok)] a nem védhető veszteségekről."""
    ki = []
    for q in sorted(regi_idezetek):
        if uj is not None and idezet_szo_szerint(uj, q):
            continue   # szó szerint, „…” között megmaradt ugyanabban a fájlban (a felismerő jelzés változása nem veszteség)
        mashol = hol_van(q)
        if not mashol:
            ki.append((q, 'az idézet sehol nem maradt meg szó szerint'))
        elif uj is not None and not any(hivatkozas_db(uj, m) > regi_hiv(m) for m in mashol):
            ki.append((q, 'az idézet átkerült (%s), de a régi hely új hivatkozást nem vett fel rá' % mashol[0]))
    return ki


# ---------------------------------------------------------------- repó (git)

def git(*args, gyoker=None, check=True):
    p = subprocess.run(('git', '-c', 'core.quotePath=false') + args, cwd=gyoker or ROOT,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and p.returncode != 0:
        raise RuntimeError('git %s: %s' % (' '.join(args), p.stderr.decode('utf-8', 'replace').strip()))
    return p.stdout.decode('utf-8', 'replace')


def _show(ref, rel, gyoker=None):
    p = subprocess.run(['git', 'show', '%s:%s' % (ref, rel)], cwd=gyoker or ROOT,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.decode('utf-8', 'replace') if p.returncode == 0 else None


def _hol_van_git(fej, kizar, gyoker=None):
    def hol(q):
        # a „…” alakot keressük, hogy egy hosszabb idézet belseje ne számítson
        talalat = []
        szoveg = '„' + q + '”'
        for rel in git('grep', '-l', '-F', '--no-color', '-e', szoveg, fej, gyoker=gyoker, check=False).splitlines():
            rel = rel.split(':', 1)[1] if ':' in rel else rel
            if rel != kizar and idezet_szo_szerint(_show(fej, rel, gyoker) or '', q):
                talalat.append(rel)
        return talalat
    return hol


def idezet_szo_szerint(szoveg, q):
    """True, ha a q normalizált alakban „…” között áll a szövegben (nem feltétlenül szerkesztői utalással)."""
    for sor in szoveg.splitlines():
        for m in IDEZET.finditer(sor):
            if _norm(m.group(1)) == q:
                return True
    return False


def repo_hibak(alap, fej='HEAD', gyoker=None):
    """[(fájl, idézet, ok)]: a base..head diffben védett fájlból elveszett szerkesztői idézetek."""
    valt = git('diff', '--name-status', '-M', '--no-color', '--no-ext-diff', '%s...%s' % (alap, fej), gyoker=gyoker)
    hibak = []
    for sor in valt.splitlines():
        r = sor.split('\t')
        st = r[0][0]
        regi_ut = r[1]
        uj_ut = r[2] if st == 'R' else r[1]
        if not vedett(regi_ut):
            continue
        base = git('merge-base', alap, fej, gyoker=gyoker).strip() or alap
        regi = _show(base, regi_ut, gyoker)
        if regi is None:
            continue
        uj = None if st == 'D' else _show(fej, uj_ut, gyoker)
        for q, ok in elveszett(idezetek(regi), lambda m, r=regi: hivatkozas_db(r, m), uj,
                               _hol_van_git(fej, uj_ut if uj is not None else regi_ut, gyoker)):
            hibak.append((regi_ut, q, ok))
    return hibak


# ---------------------------------------------------------------- memóriamappa

def _memoria_fajlok(mappa):
    ki = {}
    for gy, _, nevek in os.walk(mappa):
        for n in nevek:
            if n.endswith('.md'):
                ut = os.path.join(gy, n)
                rel = os.path.relpath(ut, mappa).replace('\\', '/')
                with open(ut, encoding='utf-8') as f:
                    ki[rel] = f.read()
    return ki


def memoria_hibak(mappa):
    """[(fájl, idézet, ok)]: a főkönyvben (utolsó rögzített állapot) szereplő, de elveszett szerkesztői idézetek."""
    fk_ut = os.path.join(mappa, FOKONYV)
    if not os.path.isfile(fk_ut):
        return []   # nincs mihez mérni; az első `--rogzit` rögzíti a mai állapotot
    with open(fk_ut, encoding='utf-8') as f:
        regi = json.load(f)
    mai = _memoria_fajlok(mappa)
    hibak = []
    for rel, adat in sorted(regi.items()):
        def hol(q, kizar=rel):
            return [r for r, sz in mai.items() if r != kizar and idezet_szo_szerint(sz, q)]
        for q, ok in elveszett(set(adat['q']), lambda m, h=adat['h']: h.get(m.rsplit('/', 1)[-1], 0), mai.get(rel), hol):
            hibak.append((rel, q, ok))
    return hibak


def memoria_rogzit(mappa):
    """A főkönyv: fájlonként a szerkesztői idézetei és az egymásra mutató hivatkozások száma (fájlnév -> db)."""
    fajlok = _memoria_fajlok(mappa)
    mai = {}
    for rel, sz in fajlok.items():
        q = sorted(idezetek(sz))
        if q:
            # minden említett .md fájlnév (a később létrejövőké is): hiányzó kulcs = 0 említés
            h = {}
            for n in re.findall(r'[\w\-.]+\.md', sz.replace(chr(92), '/')):
                h[n] = h.get(n, 0) + 1
            mai[rel] = {'q': q, 'h': h}
    with open(os.path.join(mappa, FOKONYV), 'w', encoding='utf-8', newline=chr(10)) as f:
        json.dump(mai, f, ensure_ascii=False, indent=1, sort_keys=True)
    return sum(len(v['q']) for v in mai.values())


def main(argv=None):
    p = argparse.ArgumentParser(description='F295: a szerkesztő szó szerinti idézetének őre')
    p.add_argument('--alap', help='az alap ref (repó-kapu)')
    p.add_argument('--fej', default='HEAD')
    p.add_argument('--memoria', metavar='MAPPA', help='a felhasználói memóriamappa ellenőrzése')
    p.add_argument('--rogzit', action='store_true', help='memória: rendben lévő állapot esetén a főkönyv frissítése')
    a = p.parse_args(argv)
    if a.memoria:
        hibak = memoria_hibak(a.memoria)
    elif a.alap:
        hibak = repo_hibak(a.alap, a.fej)
    else:
        p.error('--alap vagy --memoria kell')
        return 2
    for rel, q, ok in hibak:
        print('HIBA\t%s\t%s: „%s”' % (rel, ok, q[:120]))
    if a.memoria and a.rogzit and not hibak:
        print('főkönyv: %d idézet rögzítve' % memoria_rogzit(a.memoria))
    return 1 if hibak else 0


if __name__ == '__main__':
    sys.exit(main())
