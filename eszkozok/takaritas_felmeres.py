#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
takaritas_felmeres.py -- a /takaritas felmérő, besoroló és worktree-eltávolító eszköze (helyi gép és VPS).

A besorolás szabályainak szöveges helye: `.claude/commands/takaritas.md` „Besorolás”; ez a fájl azt hajtja végre.

    python eszkozok/takaritas_felmeres.py --sessionok S.json --hivo ID [--indito ID] --lista L.md [--helyi]
    python eszkozok/takaritas_felmeres.py --vegrehajt --jovahagyott L.md.json --sessionok S.json --hivo ID [...] --lista V.md
    python eszkozok/takaritas_felmeres.py --meret --lista M.md [--helyi]      # ideiglenes mappák mérete, csak olvas
    ssh <vps> python3 - --gyujt --repo Bible-Study < eszkozok/takaritas_felmeres.py   # belső: a VPS tényei JSON-ban

S.json a `list_sessions` válasza (lista, vagy `sessions` kulcsú objektum). Végrehajtáshoz legfeljebb 10 perces lehet.
Session-t az eszköz nem archivál (az MCP-hívás az alágensé): a `--vegrehajt` kiírja az archiválandókat.
Worktree-t csak `git worktree remove` távolít el, `--force` nélkül. Ideiglenes fájlt nem töröl.
"""
import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

VPS = 'biblialex-vps'
VPS_REPO = 'Bible-Study'          # a VPS felhasználói könyvtárához képest
FRISS_ORA = 12
FRISS_LEVALASZTOTT_ORA = 48
PARDES_ORA = 72                    # VPS ~/.pardes worktree: 3 napnál régebbi (a szerkesztő, 2026-12-27)
SESSION_FAJL_PERC = 10
SORKORLAT = 30


# ---------------------------------------------------------------- tények

def futtat(args, cwd=None, bemenet=None, ido=600):
    return subprocess.run(args, cwd=cwd, input=bemenet, capture_output=True, text=True, encoding='utf-8',
                          errors='replace', timeout=ido)


def git(ut, *args):
    return futtat(['git', '-C', ut] + list(args))


def folyamat_utak():
    """Linux: a futó folyamatok munkakönyvtárai, nyitott fájljai és parancssorai."""
    utak, sorok = set(), []
    if not os.path.isdir('/proc'):
        return utak, sorok
    for pid in os.listdir('/proc'):
        if not pid.isdigit() or int(pid) == os.getpid():
            continue
        p = '/proc/' + pid
        try:
            utak.add(os.readlink(p + '/cwd'))
            for f in os.listdir(p + '/fd'):
                utak.add(os.readlink(p + '/fd/' + f))
        except OSError:
            pass
        try:
            with open(p + '/cmdline', 'rb') as fh:
                sorok.append(fh.read().replace(b'\0', b' ').decode('utf-8', 'replace'))
        except OSError:
            pass
    return utak, sorok


def gyujt(repo):
    """Egy gép worktree-inek tényei."""
    fetch = git(repo, 'fetch', '-q', 'origin')
    ki = git(repo, 'worktree', 'list', '--porcelain')
    if ki.returncode != 0:
        raise SystemExit('HIBA: git worktree list: ' + ki.stderr.strip()[:200])
    utak, sorok = folyamat_utak()
    most = time.time()
    wts = []
    for i, blokk in enumerate(b for b in ki.stdout.split('\n\n') if b.strip()):
        mezo = dict((s.split(' ', 1) + [''])[:2] for s in blokk.splitlines())
        ut = mezo['worktree']
        w = {'ut': ut, 'fo': i == 0, 'zarolt': 'locked' in mezo, 'hianyzik': 'prunable' in mezo or not os.path.isdir(ut),
             'ag': mezo.get('branch', '').replace('refs/heads/', '') or None, 'os': False, 'piszkos': 0, 'kor': 0,
             'ignoralt': 0, 'folyamat': False}
        if not w['hianyzik']:
            fej = git(ut, 'rev-parse', 'HEAD').stdout.strip()
            w['os'] = bool(fej) and git(ut, 'merge-base', '--is-ancestor', fej, 'origin/main').returncode == 0
            allapot = git(ut, 'status', '--porcelain')
            w['piszkos'] = len(allapot.stdout.splitlines()) if allapot.returncode == 0 else -1
            ido = (git(ut, 'log', '-g', '-1', '--format=%ct', 'HEAD').stdout.strip()
                   or git(ut, 'log', '-1', '--format=%ct').stdout.strip())
            w['kor'] = int((most - int(ido)) // 3600) if ido else 0
            if '/.pardes/' in ut.replace('\\', '/'):
                ig = git(ut, 'status', '--porcelain', '--ignored').stdout.splitlines()
                w['ignoralt'] = sum(1 for s in ig if s.startswith('!!') and '__pycache__' not in s)
            w['folyamat'] = any((u + '/').startswith(ut + '/') for u in utak) or any(ut + '/' in s + '/' for s in sorok)
        wts.append(w)
    return {'home': os.path.expanduser('~'), 'fetch_ok': fetch.returncode == 0, 'worktree': wts}


def tavoli_szkript(argumentumok, ido=900):
    """Ezt a fájlt a VPS python3-ának adja a szabványos bemeneten; a JSON-választ adja vissza, hibánál None."""
    with open(os.path.abspath(__file__), encoding='utf-8') as f:
        forras = f.read()
    parancs = 'python3 - ' + ' '.join(shlex.quote(a) for a in argumentumok)
    try:
        r = futtat(['ssh', VPS, parancs], bemenet=forras, ido=ido)
    except subprocess.TimeoutExpired:
        return None
    if r.returncode != 0:
        print('VPS-hiba: ' + (r.stderr.strip().splitlines() or ['?'])[-1][:200], file=sys.stderr)
        return None
    return json.loads(r.stdout)


def nyitott_prek(repo):
    r = futtat(['gh', 'pr', 'list', '--state', 'open', '--limit', '1000', '--json', 'number,headRefName'], cwd=repo)
    if r.returncode != 0:
        raise SystemExit('HIBA: gh pr list: ' + r.stderr.strip()[:200])
    return {p['headRefName']: p['number'] for p in json.loads(r.stdout)}


def sessionok_olvas(ut):
    with open(ut, encoding='utf-8-sig') as f:
        adat = json.load(f)
    if isinstance(adat, dict):
        adat = adat.get('sessions')
    if not isinstance(adat, list) or not adat or not all(isinstance(s, dict) and 'sessionId' in s for s in adat):
        raise SystemExit('HIBA: a session-fájl nem list_sessions-válasz (sessionId kulcsú elemek listája).')
    return adat


# ---------------------------------------------------------------- besorolás

def norm(ut):
    return (ut or '').replace('\\', '/').rstrip('/').lower()


def alatta(a, b):
    a, b = norm(a), norm(b)
    return a == b or a.startswith(b + '/')


def worktree_okok(w, gep, prek):
    """Miért érintetlen a worktree (a session-öktől függetlenül). Üres lista: nincs ok."""
    if w['fo']:
        return ['fő munkafa']
    if w['zarolt'] or w['hianyzik']:
        return ['zárolt vagy hiányzó']
    ok = []
    if not w['os']:
        ok.append('nem beolvadt')
    if w['piszkos']:
        ok.append('piszkos')
    if w['ag'] in prek:
        ok.append('nyitott PR')
    if w['kor'] < (FRISS_ORA if w['ag'] else FRISS_LEVALASZTOTT_ORA):
        ok.append('friss')
    if gep['nev'] == 'vps':
        ut, home = norm(w['ut']), norm(gep['home'])
        if ut.startswith(home + '/.pardes/'):
            if w['kor'] <= PARDES_ORA:
                ok.append('.pardes: legfeljebb 3 napos')
            if w['ignoralt']:
                ok.append('.pardes: ignorált tartalom')
        elif not (ut.startswith(home + '/wt-') or ut.startswith(home + '/' + VPS_REPO.lower() + '/.claude/worktrees/')):
            ok.append('VPS: a törölhető körön kívül')
        if w['folyamat']:
            ok.append('folyamat használja')
    return ok


def rovid_id(sid):
    return sid.replace('local_', '')[:8]


def csere_par(sessionok):
    """A legutolsó (még nem archivált elődű) csere-pár tagjai."""
    idk = {rovid_id(s['sessionId']) for s in sessionok}
    elod = {}
    for s in sessionok:
        m = re.search(r'\((?:local_)?([0-9a-f]{8})[^)]*után\)', s.get('title', ''))
        if m:
            elod[rovid_id(s['sessionId'])] = m.group(1)
    par = set()
    for utod, e in elod.items():
        if e in idk and utod not in elod.values():
            par.update((utod, e))
    return par


def session_okok(s, vedett, par):
    """A session saját jegyeiből adódó érintetlenség."""
    cim = s.get('title', '')
    ok = []
    if s['sessionId'] in vedett:
        ok.append('védett (hívó vagy indítója)')
    if s.get('pinned'):
        ok.append('rögzített')
    if 'state' not in s or 'group' not in s:
        ok.append('hiányzó state/group')
    csoport = s.get('group')
    if (csoport.get('name') if isinstance(csoport, dict) else csoport) == 'Útravaló':
        ok.append('Útravaló')
    if 'NE ARCHIVÁLD' in cim.upper():
        ok.append('NE ARCHIVÁLD')
    if re.match(r'\s*(fő)?(kapitány|orkesztrátor|integrátor)', cim, re.I):
        ok.append('integrátor')
    if rovid_id(s['sessionId']) in par:
        ok.append('csere-pár')
    if s.get('state') in ('working', 'needs_input', 'failed'):
        ok.append('dolgozik vagy válaszra vár')
    if s.get('sideChat'):
        ok.append('side chat')
    if s.get('prLinkedByClaude'):
        ok.append('csak kapcsolt PR')
    elif s.get('prState') == 'OPEN':
        ok.append('nyitott saját PR')
    return ok


def besorol(gepek, sessionok, prek, vedett, letezik=os.path.isdir):
    """gepek: [{nev, home, worktree}]. Visszaad: törlendő, sessionnel, archiválandó, érintetlenek, más mappa."""
    wts = [dict(w, gep=g['nev'], okok=worktree_okok(w, g, prek)) for g in gepek for w in g['worktree']]
    par = csere_par(sessionok)

    def gazda(cwd):
        jelolt = [w for w in wts if alatta(cwd, w['ut'])]
        return max(jelolt, key=lambda w: len(norm(w['ut']))) if jelolt else None

    okok, hol, mas = {}, {}, []
    for s in sessionok:
        sid, cwd = s['sessionId'], s.get('cwd', '')
        w = hol[sid] = gazda(cwd)
        lezart = s.get('prState') in ('MERGED', 'CLOSED') and not s.get('prLinkedByClaude')
        ok = session_okok(s, vedett, par)
        if w is None:
            if 'bible-study' not in norm(cwd):
                mas.append(sid)
                ok.append('más mappa')
            elif cwd.startswith('/') or letezik(cwd) or not lezart:
                ok.append('nem nyilvántartott mappa')
        elif w['fo']:
            if '/.claude/worktrees/' in norm(cwd):
                ok.append('nem nyilvántartott mappa')
            elif not lezart:
                ok.append('fő munkafa lezárt saját PR nélkül')
        elif w['okok']:
            ok.append('érintetlen worktree')
        okok[sid] = ok

    valtozott = True
    while valtozott:   # egy worktree-ben egy érintetlen session mindenkit megtart
        valtozott = False
        for s in sessionok:
            sid, w = s['sessionId'], hol[s['sessionId']]
            if okok[sid] or w is None or w['fo']:
                continue
            if any(okok[t] for t, v in hol.items() if v is w):
                okok[sid].append('a worktree-jében érintetlen session')
                valtozott = True

    torlendo, sessionnel, erintetlen = [], [], []
    for w in wts:
        bent = [sid for sid, v in hol.items() if v is w]
        ok = list(w['okok'])
        if not w['fo'] and any(okok[sid] for sid in bent):
            ok.append('érintetlen session dolgozik benne')
        if ok:
            erintetlen.append((w, ok))
        elif bent:
            sessionnel.append((w, bent))
        else:
            torlendo.append(w)
    archivalando = [s for s in sessionok if not okok[s['sessionId']]]
    return {'torlendo': torlendo, 'sessionnel': sessionnel, 'archivalando': archivalando,
            'wt_erintetlen': erintetlen, 'okok': okok, 'mas': mas, 'wt_db': len(wts), 'session_db': len(sessionok)}


# ---------------------------------------------------------------- kimenet

def csoportok(okok):
    szamlalo = {}
    for ok in okok:
        szamlalo[ok[0]] = szamlalo.get(ok[0], 0) + 1
    return ' · '.join('%s %d' % (k, v) for k, v in sorted(szamlalo.items(), key=lambda x: -x[1]))


def jelentes(e, figyelmeztetes, lista):
    fej = figyelmeztetes + [
        'Worktree: %d · törlendő %d · sessionnel %d · érintetlen %d | Session: %d · archiválandó %d · érintetlen %d · '
        'más mappa %d' % (e['wt_db'], len(e['torlendo']), len(e['sessionnel']), len(e['wt_erintetlen']), e['session_db'],
                          len(e['archivalando']), e['session_db'] - len(e['archivalando']), len(e['mas']))]
    teendo = ['törlendő · %s · %s · %s' % (w['gep'], w['ut'], w['ag'] or 'leválasztott') for w in e['torlendo']]
    teendo += ['sessionnel · %s · %s · %s' % (w['gep'], w['ut'], ', '.join(b)) for w, b in e['sessionnel']]
    teendo += ['archiválandó · %s · %s · PR #%s %s' % (s['sessionId'], s.get('title', ''), s.get('prNumber', '-'),
                                                       s.get('prState', '')) for s in e['archivalando']]
    veg = ['Érintetlen worktree: ' + csoportok(ok for _, ok in e['wt_erintetlen']),
           'Érintetlen session: ' + csoportok(ok for ok in e['okok'].values() if ok)]
    reszlet = ['', '## Érintetlen worktree']
    reszlet += ['%s · %s · %s · %s' % (w['gep'], w['ut'], w['ag'] or 'leválasztott', '; '.join(ok))
                for w, ok in e['wt_erintetlen']]
    reszlet += ['', '## Érintetlen session']
    reszlet += ['%s · %s' % (sid, '; '.join(ok)) for sid, ok in e['okok'].items() if ok]
    with open(lista, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(fej + teendo + veg + reszlet) + '\n')
    hely = SORKORLAT - len(fej) - len(veg) - 1
    if len(teendo) > hely:
        teendo = teendo[:hely - 1] + ['… még %d teendő csak a fájlban' % (len(teendo) - hely + 1)]
    print('\n'.join(fej + teendo + veg + ['Lista: ' + os.path.abspath(lista)]))


def jovahagyhato(e):
    return {'worktree': [[w['gep'], w['ut']] for w in e['torlendo']] + [[w['gep'], w['ut']] for w, _ in e['sessionnel']],
            'session': [s['sessionId'] for s in e['archivalando']]}


def vegrehajt(e, jovahagyott, repo, lista):
    """Csak azt viszi, ami a jóváhagyottban ÉS a friss besorolásban is szerepel."""
    ok_wt = {(g, u) for g, u in jovahagyott['worktree']}
    sorok = []
    for w in e['torlendo']:
        if (w['gep'], w['ut']) not in ok_wt:
            sorok.append('kihagyva (nem volt jóváhagyva): %s' % w['ut'])
            continue
        if w['gep'] == 'vps':
            r = futtat(['ssh', VPS, 'git -C %s worktree remove %s' % (shlex.quote(VPS_REPO), shlex.quote(w['ut']))])
        else:
            r = git(repo, 'worktree', 'remove', w['ut'])
        sorok.append('eltávolítva: %s · %s' % (w['gep'], w['ut']) if r.returncode == 0 else
                     'SIKERTELEN: %s · %s' % (w['ut'], (r.stderr.strip().splitlines() or ['?'])[0]))
    sorok += ['ARCHIVÁLANDÓ: %s · %s' % (s['sessionId'], s.get('title', ''))
              for s in e['archivalando'] if s['sessionId'] in jovahagyott['session']]
    erint = {(w['gep'], w['ut']): ok for w, ok in e['wt_erintetlen']}
    sorok += ['kihagyva (közben érintetlen): %s · %s' % (u, '; '.join(erint[(g, u)])) for g, u in ok_wt if (g, u) in erint]
    with open(lista, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(sorok) + '\n')
    print('\n'.join(sorok[:SORKORLAT - 1] + ['Lista: ' + os.path.abspath(lista)]) if sorok else 'Nincs teendő.')


# ---------------------------------------------------------------- méretmérés

def meret(ut):
    """Bájt és legújabb módosítás; linket nem követ, a nem olvasható elemet kihagyja."""
    osszes, legujabb, verem = 0, 0.0, [ut]
    while verem:
        p = verem.pop()
        try:
            st = os.lstat(p)
            legujabb = max(legujabb, st.st_mtime)
            if os.path.isdir(p) and not os.path.islink(p) and not getattr(st, 'st_reparse_tag', 0):
                with os.scandir(p) as it:
                    verem.extend(x.path for x in it)
            else:
                osszes += st.st_size
        except OSError:
            pass
    return osszes, legujabb


def meretek():
    """Az ideiglenes gyökerek közvetlen elemei, 200 MiB felett."""
    home = os.path.expanduser('~')
    if os.name == 'nt':
        gyokerek = [os.environ.get('LOCALAPPDATA', '') + '\\Temp', home + '\\.pardes\\tmp', home + '\\.pardes\\claude-tmp']
    else:
        gyokerek = ['/tmp', home + '/.pardes']
    tetel, csoport = [], {}
    for gy in gyokerek:
        if not os.path.isdir(gy):
            continue
        for nev in os.listdir(gy):
            bajt, mod = meret(os.path.join(gy, nev))
            kulcs = re.sub(r'[0-9a-f]{40}$|(?<=scoped_dir).*', '*', nev)
            if kulcs != nev:
                c = csoport.setdefault((gy, kulcs), [0, 0.0, 0])
                c[0], c[1], c[2] = c[0] + bajt, max(c[1], mod), c[2] + 1
            else:
                tetel.append([os.path.join(gy, nev), bajt, mod, 1])
    tetel += [[os.path.join(gy, k), c[0], c[1], c[2]] for (gy, k), c in csoport.items()]
    most = time.time()
    return [{'ut': u, 'mib': b // 2**20, 'db': db, 'ora': int((most - m) // 3600)}
            for u, b, m, db in sorted(tetel, key=lambda x: -x[1]) if b >= 200 * 2**20]


def meret_jelentes(helyi_csak, lista):
    gepek = [('helyi', meretek())]
    if not helyi_csak:
        tavoli = tavoli_szkript(['--gyujt-meret'], ido=900)
        gepek.append(('vps', tavoli))
    sorok = []
    for nev, t in gepek:
        sorok.append('## %s: %s' % (nev, 'NEM ELÉRHETŐ' if t is None else '200 MiB feletti ideiglenes tételek'))
        sorok += ['%6.1f GiB · %d db · %d órája módosult · %s' % (x['mib'] / 1024, x['db'], x['ora'], x['ut'])
                  for x in (t or [])]
    with open(lista, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(sorok) + '\n')
    print('\n'.join(sorok[:SORKORLAT - 1] + ['Lista: ' + os.path.abspath(lista)]))


# ---------------------------------------------------------------- belépés

def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    for kapcsolo in ('--helyi', '--vegrehajt', '--meret', '--gyujt', '--gyujt-meret'):
        ap.add_argument(kapcsolo, action='store_true')
    for ertek in ('--sessionok', '--hivo', '--indito', '--lista', '--jovahagyott', '--repo'):
        ap.add_argument(ertek)
    a = ap.parse_args()
    if a.gyujt:
        print(json.dumps(gyujt(os.path.expanduser(os.path.join('~', a.repo or VPS_REPO)))))
        return
    if a.gyujt_meret:
        print(json.dumps(meretek()))
        return
    if a.meret:
        if not a.lista:
            ap.error('--meret mellé --lista kell')
        meret_jelentes(a.helyi, a.lista)
        return
    if not (a.sessionok and a.hivo and a.lista):
        ap.error('--sessionok, --hivo és --lista kötelező')
    jovahagyott = None
    if a.vegrehajt:
        if not a.jovahagyott:
            ap.error('--vegrehajt mellé --jovahagyott kell')
        if time.time() - os.path.getmtime(a.sessionok) > SESSION_FAJL_PERC * 60:
            raise SystemExit('HIBA: a session-fájl %d percnél régebbi; kérd le újra.' % SESSION_FAJL_PERC)
        with open(a.jovahagyott, encoding='utf-8') as f:
            jovahagyott = json.load(f)

    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sessionok = sessionok_olvas(a.sessionok)
    figyelmeztetes = []
    gepek = [dict(gyujt(repo), nev='helyi')]
    if not a.helyi:
        tavoli = tavoli_szkript(['--gyujt', '--repo', VPS_REPO])
        if tavoli is None:
            figyelmeztetes.append('FIGYELEM: a VPS nem elérhető, kimaradt.')
        else:
            gepek.append(dict(tavoli, nev='vps'))
    figyelmeztetes += ['FIGYELEM: %s: a git fetch sikertelen.' % g['nev'] for g in gepek if not g['fetch_ok']]
    vedett = {a.hivo, a.indito} - {None}
    e = besorol(gepek, sessionok, nyitott_prek(repo), vedett)
    if a.vegrehajt:
        vegrehajt(e, jovahagyott, repo, a.lista)
    else:
        jelentes(e, figyelmeztetes, a.lista)
        with open(a.lista + '.json', 'w', encoding='utf-8') as f:
            json.dump(jovahagyhato(e), f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
