#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dontes_figyelo.py -- döntésfájl-jelzés (F252, DT1020 kiegészítője): ha az integrátor döntésfájlja nőtt, a futó session a következő
eszközhívása után egy sort kap róla (`additionalContext`). Így a sorban álló, el nem jutó üzenet helyett a futó fordulóba jut be.

Claude Code PostToolUse-hook, a `kontextus_figyelo.py` mintájára. Az asztali app a projekt `.claude/settings.json` hookját nem
futtatja, ezért a felhasználói `~/.claude/settings.json` hívja egy indítón át (`eszkozok/hook_indito.py`, a `~/.claude/hooks/`
alá másolva), amely a hook-bemenet `cwd` mezőjéből megkeresi ezt a szkriptet a worktree-ben.

Beállítás (a figyelt fájlok; nélküle a hook csendben semmit nem csinál): `~/.pardes/dontes_figyelo.json` (a `PARDES_DONTES_FIGYELO`
környezeti változó más útra állítja):
    {"figyelt": [
        {"minta": "C:/Users/<név>/AppData/Local/Claude-Data/*/side-session-notes/*/INTEGRATOR_DONTESEK_218c.md", "ag": "218c"}
    ]}
  * `minta`: fájlút vagy glob-minta; a `{ag}` helyére a session ágneve kerül (a `/` helyett `_`), így ágnévből képzett fájl is figyelhető.
  * `ag` (nem kötelező): reguláris kifejezés; csak az a session kap jelzést, amelynek ágneve (a `cwd` git-HEAD-je) illeszkedik rá.
Működés: sessiononként (a rendszer ideiglenes mappájában) megjegyzi a figyelt fájlok méretét. Az első híváskor csak megjegyzi (nem
szól); ha később egy fájl nagyobb, egy sort ad: „ÚJ INTEGRÁTORI DÖNTÉS: <út> (+N bájt); olvasd el a döntés-szakaszt”. A fájl tartalmát
nem adja be, csak az utat. Hiba esetén csendben kilép 0-val; soha nem állítja meg a munkát.

Kézi próba:
    python eszkozok/dontes_figyelo.py --proba <cwd>     # mely fájlokat figyelné ebben a munkakönyvtárban, és mekkorák
"""
import glob
import json
import os
import re
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

BEALLITAS_VALTOZO = 'PARDES_DONTES_FIGYELO'
LEGFELJEBB_FAJL = 20


def beallitas_ut():
    return os.environ.get(BEALLITAS_VALTOZO) or os.path.join(os.path.expanduser('~'), '.pardes', 'dontes_figyelo.json')


def beallitas_olvas(ut=None):
    """A figyelt bejegyzések listája ([{'minta', 'ag'}]); hiányzó vagy hibás beállítás: []."""
    try:
        with open(ut or beallitas_ut(), encoding='utf-8') as f:
            adat = json.load(f)
    except (OSError, ValueError):
        return []
    lista = adat.get('figyelt') if isinstance(adat, dict) else None
    if not isinstance(lista, list):
        return []
    return [b for b in lista if isinstance(b, dict) and isinstance(b.get('minta'), str) and b['minta'].strip()]


def agnev(cwd):
    """A munkakönyvtár git-ágának neve a `.git` (könyvtár vagy worktree-fájl) HEAD-jéből, git-hívás nélkül; None, ha nem olvasható."""
    try:
        p = os.path.abspath(cwd)
        while True:
            g = os.path.join(p, '.git')
            if os.path.isdir(g):
                gitdir = g
                break
            if os.path.isfile(g):
                with open(g, encoding='utf-8') as f:
                    sor = f.read().strip()
                if not sor.startswith('gitdir:'):
                    return None
                gitdir = sor[len('gitdir:'):].strip()
                if not os.path.isabs(gitdir):
                    gitdir = os.path.join(p, gitdir)
                break
            szulo = os.path.dirname(p)
            if szulo == p:
                return None
            p = szulo
        with open(os.path.join(gitdir, 'HEAD'), encoding='utf-8') as f:
            head = f.read().strip()
    except OSError:
        return None
    return head[len('ref: refs/heads/'):] if head.startswith('ref: refs/heads/') else None


def figyelt_fajlok(bejegyzesek, ag):
    """A session által figyelt fájlok (abszolút utak, rendezve)."""
    ki = set()
    for b in bejegyzesek:
        szuro = b.get('ag')
        if szuro:
            try:
                if not ag or not re.search(szuro, ag):
                    continue
            except re.error:
                continue
        minta = b['minta']
        if '{ag}' in minta:
            if not ag:
                continue
            minta = minta.replace('{ag}', ag.replace('/', '_'))
        for f in glob.glob(os.path.expanduser(minta)):
            if os.path.isfile(f):
                ki.add(os.path.abspath(f))
    return sorted(ki)[:LEGFELJEBB_FAJL]


def allapot_fajl(session_id):
    tiszta = ''.join(c for c in str(session_id) if c.isalnum() or c in '-_')[:80] or 'ismeretlen'
    return os.path.join(tempfile.gettempdir(), 'dontes_figyelo_%s.json' % tiszta)


def allapot_olvas(ut):
    try:
        with open(ut, encoding='utf-8') as f:
            adat = json.load(f)
        return adat if isinstance(adat, dict) else None
    except (OSError, ValueError):
        return None


def futtat(bemenet, bejegyzesek=None):
    """A hook kimenete (JSON-szöveg) vagy None."""
    bejegyzesek = beallitas_olvas() if bejegyzesek is None else bejegyzesek
    if not bejegyzesek:
        return None
    cwd = bemenet.get('cwd') or os.getcwd()
    fajlok = figyelt_fajlok(bejegyzesek, agnev(cwd))
    allapot_ut = allapot_fajl(bemenet.get('session_id') or bemenet.get('transcript_path') or 'ismeretlen')
    regi = allapot_olvas(allapot_ut)
    most = {}
    for f in fajlok:
        try:
            most[f] = os.path.getsize(f)
        except OSError:
            pass
    if regi != most:
        try:
            with open(allapot_ut, 'w', encoding='utf-8') as f:
                json.dump(most, f, ensure_ascii=False)
        except OSError:
            pass
    if regi is None:   # első hívás: csak megjegyzi
        return None
    nott = [(f, m - regi[f]) for f, m in sorted(most.items()) if f in regi and m > regi[f]]
    uj = [f for f in sorted(most) if f not in regi]
    if not nott and not uj:
        return None
    sorok = ['ÚJ INTEGRÁTORI DÖNTÉS: %s (+%d bájt); olvasd el az új szakaszt, és a döntés szerint folytasd.' % (f, d) for f, d in nott]
    sorok += ['ÚJ INTEGRÁTORI DÖNTÉSFÁJL: %s; olvasd el.' % f for f in uj]
    return json.dumps({'hookSpecificOutput': {
        'hookEventName': bemenet.get('hook_event_name') or 'PostToolUse',
        'additionalContext': '\n'.join(sorok)}}, ensure_ascii=False)


def main(argv):
    if len(argv) == 3 and argv[1] == '--proba':
        ag = agnev(argv[2])
        bej = beallitas_olvas()
        print('beállítás: %s (%d bejegyzés); ág: %s' % (beallitas_ut(), len(bej), ag))
        for f in figyelt_fajlok(bej, ag):
            print('figyelt: %s (%d bájt)' % (f, os.path.getsize(f)))
        return 0
    try:
        bemenet = json.loads(sys.stdin.buffer.read() or b'{}')
        kimenet = futtat(bemenet if isinstance(bemenet, dict) else {})
        if kimenet:
            print(kimenet)
    except Exception:  # a jelzés soha nem állítja meg a munkát
        pass
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
