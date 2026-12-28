#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
merge_kesz.py -- egy PR olvasztása és az ősellenőrzés egyetlen hívásban (az integrátor „Merge.” lépése;
MUNKAMENET „Az integrátor munkarendje”). A nyers gh/git-kimenet nem megy a stdout-ra: a kimenet pontosan EGY sor.

Használat (a repó gyökeréből):
    python eszkozok/merge_kesz.py <PR-szám> [--nem-var] [--szaraz]

Menet:
  1. `gh pr view`: MERGED -> csak az ősellenőrzés; draft vagy CLOSED -> megáll.
  2. Ha nincs `--nem-var`: `gh pr checks --watch`, utána újra lekéri a fejet.
  3. Csak akkor olvaszt, ha minden ellenőrzés SUCCESS/SKIPPED/NEUTRAL és a fej azonos a várás előttivel (közben jött új commit:
     egyszer újra vár, aztán megáll). `gh pr merge --merge --match-head-commit <fej>`. `--szaraz`: nem olvaszt, csak kiírja.
  4. `git fetch origin` + `git merge-base --is-ancestor <fej> origin/<alapág>`; az alapág a PR tényleges alapja (`baseRefName`):
     rendesen a `main`, gyűjtőágra menő PR-nál a gyűjtőág.

Kimenet (egy sor): `#1037 BENT: fej 44b241d0 ős az origin/main-ben (merge 9a81916e)` vagy `#1035 NEM: bukott: a, b — első HIBA: …`.
Kilépési kód: 0 bent (száraz: olvasztható), 1 nem olvasztott (piros, draft, mozgó fej), 2 hívási hiba.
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

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JO = ('SUCCESS', 'SKIPPED', 'NEUTRAL')
IDOKORLAT_VAR = 3600


class HivasiHiba(Exception):
    pass


def fut(args, idokorlat=300):
    """Külső parancs listával, shell nélkül; (kilépési kód, stdout, stderr). A hiányzó program HivasiHiba."""
    try:
        p = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=idokorlat, cwd=GYOKER, shell=False)
    except (OSError, subprocess.SubprocessError) as e:
        raise HivasiHiba('%s nem futott: %s' % (args[0], str(e).splitlines()[0][:80]))
    return p.returncode, p.stdout or '', p.stderr or ''


def rovid(sha):
    return (sha or '')[:8]


def pr_lekér(n, fut):
    rc, ki, hiba = fut(['gh', 'pr', 'view', str(n), '--json',
                        'state,isDraft,headRefOid,baseRefName,statusCheckRollup,mergeCommit'])
    if rc != 0:
        raise HivasiHiba('gh pr view #%s: %s' % (n, (hiba.strip().splitlines() or ['sikertelen'])[0][:100]))
    try:
        return json.loads(ki)
    except ValueError:
        raise HivasiHiba('gh pr view #%s: nem JSON a válasz' % n)


def ellenorzesek(pr):
    """(bukott nevek, függő nevek, ellenőrzések száma, első bukott futás azonosítója vagy None)."""
    bukott, fuggo, futas = [], [], None
    lista = pr.get('statusCheckRollup') or []
    for c in lista:
        nev = c.get('name') or c.get('context') or '?'
        if c.get('__typename') == 'StatusContext' or 'state' in c and 'conclusion' not in c:
            allapot = (c.get('state') or '').upper()
        elif (c.get('status') or '').upper() != 'COMPLETED':
            fuggo.append(nev)
            continue
        else:
            allapot = (c.get('conclusion') or '').upper()
        if allapot in JO:
            continue
        if allapot in ('PENDING', 'EXPECTED', ''):
            fuggo.append(nev)
            continue
        bukott.append(nev)
        if futas is None:
            m = re.search(r'/runs/(\d+)', c.get('detailsUrl') or '')
            if m:
                futas = m.group(1)
    return bukott, fuggo, len(lista), futas


def elso_hiba(futas, fut):
    """A bukott futás --log-failed kimenetéből az első legfeljebb 3 HIBA/FAIL: sor, rövidítve (≤200 karakter)."""
    if not futas:
        return ''
    try:
        rc, ki, _ = fut(['gh', 'run', 'view', futas, '--log-failed'], 120)
    except HivasiHiba:
        return ''
    sorok = []
    for s in ki.splitlines():
        if '[36;1m' in s or ('HIBA' not in s and 'FAIL:' not in s):
            continue   # a shell-lépés visszhangolt forrássora (színkóddal) nem hiba
        s = re.sub(r'(?:\x1b|\^)\[[0-9;]*m', '', s)
        reszek = s.split('\t', 2)
        s = reszek[2] if len(reszek) == 3 else s
        s = re.sub(r'^\d{4}-\d\d-\d\dT[\d:.]+Z\s*', '', s).strip()
        sorok.append(s)
        if len(sorok) == 3:
            break
    ossz = ' | '.join(sorok)
    return ossz if len(ossz) <= 200 else ossz[:199] + '…'


def alapag(pr):
    """A PR tényleges alapága (gyűjtőágra menő PR-nál nem a main)."""
    return pr.get('baseRefName') or 'main'


def os_e(fej, fut, alap='main'):
    fut(['git', 'fetch', 'origin'])
    if alap != 'main':   # szűkített fetch-beállítású klónban a gyűjtőág követő refje magától nem frissül
        fut(['git', 'fetch', 'origin', '+refs/heads/%s:refs/remotes/origin/%s' % (alap, alap)])
    rc, _, _ = fut(['git', 'merge-base', '--is-ancestor', fej, 'origin/%s' % alap])
    return rc == 0


def fo(n, nem_var=False, szaraz=False, fut=fut):
    """(egy kimeneti sor, kilépési kód). A hívási hibát HivasiHiba-ként dobja."""
    el = '#%s ' % n
    pr = pr_lekér(n, fut)
    allapot = (pr.get('state') or '').upper()
    fej = pr.get('headRefOid') or ''
    if allapot == 'MERGED':
        alap = alapag(pr)
        if os_e(fej, fut, alap):
            return el + 'BENT: fej %s ős az origin/%s-ben (már olvasztva%s)' % (
                rovid(fej), alap, _merge_txt(pr, ', merge ')), 0
        return el + 'NEM: MERGED, de a fej %s nem ős az origin/%s-ben' % (rovid(fej), alap), 1
    if allapot == 'CLOSED':
        return el + 'NEM: lezárt (CLOSED), nem olvasztom', 1
    if pr.get('isDraft'):
        return el + 'NEM: draft, nem olvasztom', 1

    if not nem_var:
        for kor in (1, 2):
            fut(['gh', 'pr', 'checks', str(n), '--watch'], IDOKORLAT_VAR)   # a kimenetét eldobjuk; az állapot újra lekérve
            pr = pr_lekér(n, fut)
            uj = pr.get('headRefOid') or ''
            if uj == fej:
                break
            if kor == 2:
                return el + 'NEM: mozgó fej (%s → %s a várás közben, kétszer)' % (rovid(fej), rovid(uj)), 1
            fej = uj
        if (pr.get('state') or '').upper() != 'OPEN':
            return fo(n, True, szaraz, fut)   # közben olvasztották vagy lezárták
    bukott, fuggo, db, futas = ellenorzesek(pr)
    if bukott:
        h = elso_hiba(futas, fut)
        return el + 'NEM: bukott: %s%s' % (', '.join(bukott), ' — első HIBA: ' + h if h else ''), 1
    if fuggo:
        return el + 'NEM: még fut: %s' % ', '.join(fuggo), 1
    if db == 0:
        return el + 'NEM: nincs ellenőrzés a fejen', 1
    if szaraz:
        return el + 'SZÁRAZ: olvasztható (%d ellenőrzés zöld, fej %s); nem olvasztottam' % (db, rovid(fej)), 0

    rc, _, hiba = fut(['gh', 'pr', 'merge', str(n), '--merge', '--match-head-commit', fej])
    if rc != 0:
        return el + 'NEM: a merge elutasítva: %s' % ((hiba.strip().splitlines() or ['?'])[0][:150]), 1
    alap = alapag(pr)
    if os_e(fej, fut, alap):
        try:
            pr2 = pr_lekér(n, fut)
        except HivasiHiba:
            pr2 = {}
        return el + 'BENT: fej %s ős az origin/%s-ben%s' % (rovid(fej), alap, _merge_txt(pr2, ' (merge ', ')')), 0
    return el + 'NEM: a merge lefutott, de a fej %s nem ős az origin/%s-ben' % (rovid(fej), alap), 1


def _merge_txt(pr, elo, utan=''):
    oid = (pr.get('mergeCommit') or {}).get('oid')
    return (elo + rovid(oid) + utan) if oid else ''


def main(argv=None):
    ap = argparse.ArgumentParser(description='PR olvasztása és ősellenőrzés, egy kimeneti sor.')
    ap.add_argument('pr', type=int)
    ap.add_argument('--nem-var', action='store_true', help='nem várja meg a CI-t')
    ap.add_argument('--szaraz', action='store_true', help='nem olvaszt, csak kiírja, mit tenne')
    a = ap.parse_args(argv)
    try:
        sor, kod = fo(a.pr, a.nem_var, a.szaraz)
    except HivasiHiba as e:
        print('#%s HÍVÁSI HIBA: %s' % (a.pr, e))
        return 2
    print(sor)
    return kod


if __name__ == '__main__':
    sys.exit(main())
