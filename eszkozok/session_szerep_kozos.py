#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
session_szerep_kozos.py -- a session szerepe a hook-bemenetből (közös segéd az F241-NEGY-KAPU hookjaihoz).

A hook-bemenet (stdin JSON) nem hordozza a session címét, de megadja az átiratot (`transcript_path`); a cím az átirat utolsó
`custom-title` sorának `customTitle` mezője (ugyanez az út, mint a `kontextus_figyelo.py` szerepfelismerésénél; a cím kapuja:
`session_cim_or.py`). Ha nincs átirat vagy nincs cím, a szerep ismeretlen, és a hookok átengednek (nem tévesztünk szerepet).
A „gazda” szó a cím első „ · ” előtti, zárójel nélküli részében áll szóhatárral (a `modell_szerep_or.py` címfelismerésével azonos
szabály), és a cím nem „Orkesztrátor”/„Integrátor”/„Kapitány”-nal kezdődik.
"""
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kontextus_figyelo as kf  # noqa: E402

KAPITANY_ELO = ('orkesztrátor', 'orkesztrator', 'integrátor', 'integrator', 'kapitány', 'kapitany')


def egyszerusit(s):
    return unicodedata.normalize('NFC', s or '').lower()


def cim(bemenet):
    """A session címe a hook-bemenetből, vagy None."""
    try:
        atirat = bemenet.get('transcript_path') if isinstance(bemenet, dict) else None
        return kf.session_cim(atirat) if atirat else None
    except Exception:
        return None


def kapitany_e(c):
    return bool(c) and egyszerusit(c).lstrip().startswith(KAPITANY_ELO)


def gazda_e(c):
    if not c or kapitany_e(c):
        return False
    fej = re.sub(r'\([^)]*\)', ' ', egyszerusit(c).split(' · ', 1)[0])
    return re.search(r'(?<!\w)gazda(?!\w)', fej) is not None


def minimax_gazda_e(c):
    """Gazda-session, amelynek címe a MiniMax-munkára vagy a SZAMLALO-feladatra utal (a cím bármely részében)."""
    if not gazda_e(c):
        return False
    t = egyszerusit(c)
    return 'minimax' in t or 'szamlalo' in t or 'számláló' in t
