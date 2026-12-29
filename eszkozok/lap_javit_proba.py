#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lap_javit_proba.py -- F123.LAPJAVIT (DT-F123f): a `/lap-javit <ID>` próza-javításának előnézete, éles írás nélkül.

A lap a kiadás belépési pontján át generálódik (`generalt_nezetek.lexikon_general`: a motívumnak megfelelő
generátor), a commitolt lap dátumával, egy repón kívüli ideiglenes könyvtárba: `alap/` a repó gyökeréből (csere
nélkül: bájtra a commitolt lap), `uj/` egy ideiglenes **tükör-gyökérből** (a repó munkafa-fájljainak valódi
másolata, nem link), amelyben a javasolt cserék (forrásfájl, régi szöveg, új szöveg) a lap kézi forrásán
érvényesülnek. A kettőt veti össze: a lap minden fájljának diffje és az olvasói kapu (`olvasoi_kapu.py`)
BUKÁS/FIGYELMEZTETÉS-száma mindkét változaton. A repóban semmit nem ír, a tükör a végén törlődik; a forrás tényleges
javítása a parancsban, a felhasználó jóváhagyása után történik (Edit), és utána a lap `generalt_nezetek.py --ir`-rel
generálódik.

Kiadott lapnál a próza cseréje után a kiadás módú jóváhagyás-kapu (GK-27) bukik (új szerzői átnézés kell). Ilyenkor
a szkript ezt kimondja, és az `alap`/`uj` párt **munka módban** generálja (a tükör jegyzékében), hogy a diff látsszon.

A csere-fájl TSV (`split('\\t')`), fejléc: `forras	regi	uj`; a `forras` repó-relatív út (pl.
`motivumok/HODIT-001.md`, `tematikus_lezart/Rafaim_tematikus.md`). A `regi` pontosan egyszer forduljon elő a
forrásfájlban és a lapra kerülő nézetében is; különben a szkript megáll (kilépési kód 2), mert a javítás helye
nem egyértelmű. A héber/görög/magyar szöveg ezért fájlból jön, nem parancssorból (CLAUDE.md, Shell).

    python eszkozok/lap_javit_proba.py --id HODIT-001 --csere <tmp>/csere.tsv --kimenet <tmp>/proba

Kilépési kód: 0 = az új változaton az olvasói kapu nem ad több BUKÁS-t, mint az alapon; 1 = több BUKÁS;
2 = hiba (nem egyértelmű csere, repón belüli kimenet, a generátor hibakódja).
"""

import argparse
import difflib
import io
import os
import shutil
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import general as G  # noqa: E402
import generalt_nezetek as GN  # noqa: E402
import lexikon_general as LG  # noqa: E402
import olvasoi_kapu as OK  # noqa: E402

GYOKER = G.ROOT
GK27 = 'GK-27'   # a kiadás módú jóváhagyás-kapu jele a generátor üzenetében


class GeneratorHiba(Exception):
    def __init__(self, kod, uzenet):
        Exception.__init__(self, 'a lapgenerátor hibával állt le (kód %s): %s' % (kod, uzenet.strip()[-800:]))
        self.kod, self.uzenet = kod, uzenet


def csere_beolvas(ut):
    """[(forras, regi, uj)] a csere-fájlból; a `#`-sor és az üres sor kimarad."""
    with io.open(ut, encoding='utf-8') as f:
        sorok = [s.rstrip('\r\n') for s in f if s.strip() and not s.startswith('#')]
    fejlec = sorok[0].split('\t')
    if fejlec != ['forras', 'regi', 'uj']:
        raise ValueError('a csere-fájl fejléce: forras, regi, uj (kapott: %r)' % fejlec)
    ki = []
    for s in sorok[1:]:
        mezok = s.split('\t')
        if len(mezok) != 3 or not mezok[0].strip() or not mezok[1]:
            raise ValueError('hibás csere-sor: %r' % s)
        ki.append((mezok[0].strip(), mezok[1], mezok[2]))
    return ki


def generalt_lap(kimenet, motivum_id, datum, gyoker):
    """A lap generálása a `gyoker`-ből a `kimenet` alá a belépési ponton át. {relut: szöveg} a lap minden fájljára
    (`lap_fajlok`), ami előállt. GeneratorHiba, ha a generátor hibával állt le, vagy a lap nem állt elő."""
    fajlok = GN.lap_fajlok(motivum_id, gyoker)
    for r in fajlok:   # a korábbi próba maradéka ne látsszon eredménynek
        ut = os.path.join(kimenet, *r.split('/'))
        if os.path.exists(ut):
            os.remove(ut)
    kod, uzenet = GN.lexikon_general(motivum_id, kimenet, datum, gyoker)
    if kod != 0:
        raise GeneratorHiba(kod, uzenet)
    ki = {}
    for r in fajlok:
        ut = os.path.join(kimenet, *r.split('/'))
        if os.path.exists(ut):
            with io.open(ut, encoding='utf-8', newline='') as f:
                ki[r] = f.read()
    if fajlok[0] not in ki:
        raise GeneratorHiba(kod, 'a lapgenerátor nem állította elő: %s\n%s' % (fajlok[0], uzenet))
    return ki


def tukor_epit(gyoker, cel):
    """A `gyoker` munkafájlainak (követett és nem ignorált) VALÓDI másolata a `cel` alá; a `.git` csak mutató a
    repó git-könyvtárára (a generátor kiadás módban olvassa a történetet)."""
    p = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], cwd=gyoker,
                       capture_output=True, check=True)
    for r in sorted(set(p.stdout.decode('utf-8').split('\0'))):
        forras = os.path.join(gyoker, *r.split('/'))
        if not r or not os.path.isfile(forras):
            continue
        ut = os.path.join(cel, *r.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        shutil.copyfile(forras, ut)
    g = subprocess.run(['git', 'rev-parse', '--absolute-git-dir'], cwd=gyoker, capture_output=True, check=True)
    with io.open(os.path.join(cel, '.git'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('gitdir: %s\n' % g.stdout.decode('utf-8').strip())


def munka_modra(tukor):
    """A tükör (soha nem a repó) jegyzékében a G01 sor `{mod}` helyőrzője `munka`-ra."""
    ut = os.path.join(tukor, *GN.JEGYZEK.split('/'))
    with open(ut, 'rb') as f:
        sorok = f.read().split(b'\n')
    talalt = 0
    for i, s in enumerate(sorok):
        if s.startswith(GN.LAP_SOR.encode('ascii') + b'\t') and b'{mod}' in s:
            sorok[i] = s.replace(b'{mod}', b'munka')
            talalt += 1
    if talalt != 1:
        raise ValueError('a jegyzék %s sorában nincs `{mod}` helyőrző: a munka módú próba nem futtatható' % GN.LAP_SOR)
    with open(ut, 'wb') as f:
        f.write(b'\n'.join(sorok))


def _ir(gyoker, tartalmak):
    for r, adat in tartalmak.items():
        with open(os.path.join(gyoker, *r.split('/')), 'wb') as f:
            f.write(adat)


def lapok_general(motivum_id, datum, alap_dir, uj_dir, ujak):
    """(alap, uj, megjegyzes): a két változat {relut: szöveg}. `ujak`: {forrás: a cserélt bájtok}. Üres `ujak`
    mellett nincs tükör (csak a GK-27 utáni munka módhoz)."""
    tukor, megjegyzes = None, None

    def uj_tukor():
        t = tempfile.mkdtemp(prefix='lapjavit_tukor_')
        if not G.helyi_kimenet_engedett(t, GYOKER):
            shutil.rmtree(t, ignore_errors=True)
            raise ValueError('az ideiglenes könyvtár a repón belül van: %s' % t)
        try:
            tukor_epit(GYOKER, t)
        except BaseException:
            shutil.rmtree(t, ignore_errors=True)
            raise
        return t

    try:
        try:
            alap = generalt_lap(alap_dir, motivum_id, datum, GYOKER)
            if not ujak:
                for r, szoveg in alap.items():
                    GN._ir_fajl(uj_dir, r, szoveg)
                return alap, dict(alap), None
            tukor = uj_tukor()
            _ir(tukor, ujak)
            uj = generalt_lap(uj_dir, motivum_id, datum, tukor)
        except GeneratorHiba as e:
            if GK27 not in e.uzenet:
                raise
            megjegyzes = ('A kiadás módú jóváhagyás-kapu (%s) bukott: a csere után a lap csak új szerzői átnézéssel '
                          'adható ki. Az alap és az új változat ezért MUNKA módban készült (a kiadás mondatai '
                          'eltérhetnek a commitolt lapétól). Üzenet: %s' % (GK27, e.uzenet.strip()[-400:]))
            tukor = tukor or uj_tukor()
            munka_modra(tukor)
            eredeti = {}
            for r in ujak:
                with open(os.path.join(GYOKER, *r.split('/')), 'rb') as f:
                    eredeti[r] = f.read()
            _ir(tukor, eredeti)
            alap = generalt_lap(alap_dir, motivum_id, datum, tukor)
            _ir(tukor, ujak)
            uj = generalt_lap(uj_dir, motivum_id, datum, tukor)
        return alap, uj, megjegyzes
    finally:
        if tukor:
            shutil.rmtree(tukor, ignore_errors=True)


def kapu(kimenet, motivum_id):
    """(BUKÁS, FIGYELMEZTETÉS) az olvasói kapuból a `kimenet/lexikon/` lapján."""
    OK.LEXIKON_KONYVTAR = os.path.abspath(os.path.join(kimenet, 'lexikon'))
    tal, megj = OK.motivum_meres(motivum_id)
    if tal is None:
        return None, megj
    _, b, fi = OK.osszesit(tal)
    return (b, fi), tal


def csere_alkalmaz(cserek):
    """(hibalista, {forrás: a cserélt bájtok}); a repóban semmit nem ír. Hiba, ahol a `regi` nem pontosan egyszer áll
    a forrásfájlban vagy a lapra kerülő nézetében. A sorvég az eredeti marad (a csere-mező egysoros)."""
    hibak, ujak, nezetek = [], {}, {}
    for forras, regi, uj in cserek:
        rel = forras.replace('\\', '/')
        ut = os.path.join(GYOKER, *rel.split('/'))
        if os.path.isabs(forras) or ':' in rel or '..' in rel.split('/') or not os.path.isfile(ut):
            hibak.append('%s: a forrás a repón belüli, létező fájl repó-relatív útja legyen' % forras)
            continue
        if rel not in ujak:
            with open(ut, 'rb') as f:
                nyers = f.read()
        else:
            nyers = ujak[rel]
        db = nyers.decode('utf-8').replace('\r\n', '\n').count(regi)
        if db != 1:
            hibak.append('%s: a régi szöveg %d-szer áll a forrásfájlban (pontosan 1 kell)' % (forras, db))
            continue
        nezet = nezetek[rel] if rel in nezetek else LG._tanulmany_szoveg(rel)
        if nezet.count(regi) != 1:
            hibak.append('%s: a régi szöveg %d-szer áll a lapra kerülő nézetben (belső szinten van, vagy '
                         'ismétlődik)' % (forras, nezet.count(regi)))
            continue
        nezetek[rel] = nezet.replace(regi, uj)
        ujak[rel] = nyers.replace(regi.encode('utf-8'), uj.encode('utf-8'), 1)
    return hibak, ujak


def main():
    ap = argparse.ArgumentParser(description='A /lap-javit próza-javításának előnézete, éles írás nélkül')
    ap.add_argument('--id', required=True)
    ap.add_argument('--csere', required=True, help='TSV: forras, regi, uj')
    ap.add_argument('--kimenet', required=True, help='repón KÍVÜLI ideiglenes könyvtár')
    ap.add_argument('--jelentes', help='a jelentés Markdown-fájlba (alapból <kimenet>/jelentes.md)')
    a = ap.parse_args()
    if not G.helyi_kimenet_engedett(a.kimenet, GYOKER):
        print('HIBA: a --kimenet csak a repón kívül lehet (CLAUDE.md: a --kimenet próbák ideiglenes könyvtárba)',
              file=sys.stderr)
        return 2
    cserek = csere_beolvas(a.csere)
    hibak, ujak = csere_alkalmaz(cserek)
    if hibak:
        for h in hibak:
            print('HIBA: ' + h, file=sys.stderr)
        return 2

    alap_dir, uj_dir = (os.path.abspath(os.path.join(a.kimenet, n)) for n in ('alap', 'uj'))
    lap = GN.lap_fajlok(a.id, GYOKER)[0]
    commitolt = GN._olvas(os.path.join(GYOKER, *lap.split('/')))
    datum = GN.lap_datuma(commitolt) or GN.head_datum(GYOKER)
    try:
        alap, uj, megjegyzes = lapok_general(a.id, datum, alap_dir, uj_dir, ujak)
    except (GeneratorHiba, ValueError, OSError, subprocess.CalledProcessError) as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 2

    k_alap, _ = kapu(alap_dir, a.id)
    k_uj, _ = kapu(uj_dir, a.id)
    diff, valtozott = [], 0
    for r in sorted(set(alap) | set(uj)):
        d = list(difflib.unified_diff(alap.get(r, '').split('\n'), uj.get(r, '').split('\n'), 'alap/' + r,
                                      'uj/' + r, lineterm='', n=0))
        diff += d
        valtozott += sum(1 for s in d if s[:1] in '+-' and not s.startswith(('+++', '---')))

    ki = ['# /lap-javit próba — %s' % a.id, '',
          '*scope=%s | forras=eszkozok/lap_javit_proba.py (tükör-gyökérben cserélt forrás, éles írás nélkül) | '
          'ts=%s*' % (a.id, datum), '']
    if megjegyzes:
        ki += ['**FIGYELEM:** ' + megjegyzes, '']
    elif commitolt is not None:
        egyezik = commitolt.replace('\r\n', '\n') == alap[lap].replace('\r\n', '\n')
        ki += ['Az alap a commitolt lappal %s.' % ('egyezik' if egyezik else 'NEM egyezik'), '']
    ki += ['## Cserék', '']
    for forras, regi, uj_sz in cserek:
        ki += ['- `%s`' % forras, '  - régi: %s' % regi, '  - új: %s' % uj_sz]
    ki += ['', '## Olvasói kapu', '', '| Változat | BUKÁS | FIGYELMEZTETÉS |', '|---|---|---|',
           '| alap | %s | %s |' % (k_alap or ('—', '—')), '| új | %s | %s |' % (k_uj or ('—', '—')), '']
    if cserek and not diff:
        ki += ['**A lap a csere után nem változott.**', '']
    ki += ['## Lapdiff (alap → új)', '', '```diff'] + diff + ['```', '']
    jelentes = a.jelentes or os.path.join(a.kimenet, 'jelentes.md')
    os.makedirs(os.path.dirname(os.path.abspath(jelentes)), exist_ok=True)
    with io.open(jelentes, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(ki))
    if megjegyzes:
        print('FIGYELEM: ' + megjegyzes)
    if cserek and not diff:
        print('A lap a csere után nem változott.')
    print('lap_javit_proba: %s — %d csere, %d megváltozott lapsor; olvasói kapu alap %s → új %s; jelentés: %s'
          % (a.id, len(cserek), valtozott, k_alap, k_uj, jelentes))
    if k_alap and k_uj and k_uj[0] > k_alap[0]:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
