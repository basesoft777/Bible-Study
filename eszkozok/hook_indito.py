#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hook_indito.py -- általános felhasználói hook-indító (F252). A projekt `.claude/settings.json` hookját az asztali app nem futtatja,
ezért a hook a felhasználói `~/.claude/settings.json`-ban áll, és ennek a fájlnak a `~/.claude/hooks/` alá másolt példánya keresi meg a
munkakönyvtárból (a hook-bemenet `cwd` mezőjéből felfelé) a repó saját `eszkozok/<szkript>` fájlját, és annak adja tovább a bemenetet.
Így minden worktree a saját, friss példányát futtatja; a kanonikus kód a repóban marad. A `kontextus_figyelo_indito.py` általánosítása.

Használat (a felhasználói settings.json PostToolUse-hookjában):
    "C:/Python314/python.exe" "C:/Users/<név>/.claude/hooks/hook_indito.py" dontes_figyelo.py
Csak az `ENGEDETT` szkriptek indíthatók. Repón kívül, vagy ha a szkript hiányzik, csendben kilép. Soha nem állítja meg a munkát.
"""
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ENGEDETT = ('kontextus_figyelo.py', 'dontes_figyelo.py')


def szkript_keres(mappa, nev):
    p = os.path.abspath(mappa)
    while True:
        szkript = os.path.join(p, 'eszkozok', nev)
        if os.path.isfile(szkript):
            return szkript
        szulo = os.path.dirname(p)
        if szulo == p:
            return None
        p = szulo


def main(argv):
    try:
        if len(argv) != 2 or argv[1] not in ENGEDETT:
            return 0
        nyers = sys.stdin.buffer.read()
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict):
            return 0
        szkript = szkript_keres(bemenet.get('cwd') or os.getcwd(), argv[1])
        if not szkript:
            return 0
        eredmeny = subprocess.run([sys.executable, szkript], input=nyers, capture_output=True, timeout=8)
        if eredmeny.stdout:
            sys.stdout.buffer.write(eredmeny.stdout)
    except Exception:  # a hook soha nem állítja meg a munkát
        pass
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
