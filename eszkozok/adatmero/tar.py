#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tar.py -- F241 KI22.1: egyszeri olvasás és gyorsítótár a közös adatmérőhöz.

Két dolgot ad, és mérhetővé teszi a harmadikat:
- a mérés alatt a `builtins.open` / `io.open` olvasó módja a repóbeli fájlt memóriából adja (a lemezről egyszer
  olvassa); a modulok saját olvasói (`tsv`, `tsv_sorok`, ...) és a drága függvények eredménye is egyszer készül el
  (`memoizal`, futásidejű csere, a `helyreallit` visszaállítja);
- minden gyorsítótárba tett eredményről ujjlenyomatot vesz, és a végén összeveti (`ellenoriz_sertetlenseg`): ha egy
  fogyasztó átírta a sorokat, hibát ad;
- az `Olvasasszamlalo` a Python `open` audit-eseményét figyeli, ez a lemezolvasás független tanúja (a `.py`/`.pyc`
  modulbetöltés nem adatolvasás, nem számít).

TSV: split('\\t'), a `csv` modul nélkül.
"""
import builtins
import hashlib
import io
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_NEM_ADAT = ('.py', '.pyc', '.pyd', '.dll', '.exe')


def norm_ut(ut):
    return os.path.normcase(os.path.abspath(os.fspath(ut)))


def lenyomat(o):
    """Tartalom-ujjlenyomat (beágyazott lista, szótár, halmaz, szöveg), a módosítás kimutatására."""
    if isinstance(o, (str, bytes, int, float, bool, type(None))):
        return hash(o)
    if isinstance(o, (list, tuple)):
        if o and isinstance(o[0], list):
            try:
                return hash(tuple(map(tuple, o)))
            except TypeError:
                pass
        try:
            return hash(tuple(o))
        except TypeError:
            return hash(tuple(lenyomat(x) for x in o))
    if isinstance(o, dict):
        return hash(frozenset((k, lenyomat(v)) for k, v in o.items()))
    if isinstance(o, (set, frozenset)):
        return hash(frozenset(o))
    return id(o)


class Olvasasszamlalo:
    """A lemezről olvasó `open` hívások számlálója a megadott gyökerek alatt (audit-horog; egyszer regisztrál)."""

    _aktiv = []
    _horog_kesz = False

    def __init__(self, gyokerek):
        self.gyokerek = tuple(norm_ut(g) + os.sep for g in gyokerek)
        self.db = {}

    def __enter__(self):
        if not Olvasasszamlalo._horog_kesz:
            sys.addaudithook(Olvasasszamlalo._horog)
            Olvasasszamlalo._horog_kesz = True
        Olvasasszamlalo._aktiv.append(self)
        return self

    def __exit__(self, *a):
        Olvasasszamlalo._aktiv.remove(self)
        return False

    @staticmethod
    def _horog(esemeny, args):
        if esemeny != 'open' or not Olvasasszamlalo._aktiv:
            return
        ut, mod, flags = args[0], args[1], args[2]
        if not isinstance(ut, str):
            return
        if mod is None:
            if flags & (os.O_WRONLY | os.O_RDWR):
                return
        elif set(mod) & set('wax+'):
            return
        if ut.lower().endswith(_NEM_ADAT) or '__pycache__' in ut:
            return
        n = os.path.normcase(os.path.abspath(ut))
        for sz in Olvasasszamlalo._aktiv:
            if n.startswith(sz.gyokerek):
                sz.db[n] = sz.db.get(n, 0) + 1

    def tobbszor(self):
        return {u: n for u, n in self.db.items() if n > 1}


class Tar:
    """Egyszeri olvasás a megadott gyökerek alatt + memoizált modulfüggvények."""

    def __init__(self, gyokerek):
        self.gyokerek = tuple(norm_ut(g) + os.sep for g in gyokerek)
        self._bajt = {}
        self._memo = {}
        self._lenyomatok = []
        self._csereek = []
        self._eredeti_open = None
        self.open_talalat = 0

    # --- bájtok ---------------------------------------------------------------------------------------------------
    def bajt(self, ut):
        n = norm_ut(ut)
        b = self._bajt.get(n)
        if b is None:
            eredeti = self._eredeti_open or builtins.open
            with eredeti(n, 'rb') as f:
                b = f.read()
            self._bajt[n] = b
        return b

    def hash12(self, ut):
        """A fájl tartalmának rövid ujjlenyomata, CRLF → LF normalizálással (a Windows- és a CI-checkout azonos)."""
        return hashlib.sha256(self.bajt(ut).replace(b'\r\n', b'\n')).hexdigest()[:12]

    # --- open-csere -----------------------------------------------------------------------------------------------
    def _nyit(self, file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True,
              opener=None):
        eredeti = self._eredeti_open
        if (isinstance(file, (str, os.PathLike)) and opener is None and not (set(mode) & set('wax+'))):
            n = norm_ut(file)
            if n.startswith(self.gyokerek) and not n.endswith(_NEM_ADAT) and os.path.isfile(n):
                self.open_talalat += 1
                nyers = io.BytesIO(self.bajt(n))
                if 'b' in mode:
                    return nyers
                return io.TextIOWrapper(nyers, encoding=encoding, errors=errors, newline=newline)
        return eredeti(file, mode, buffering, encoding, errors, newline, closefd, opener)

    def __enter__(self):
        self._eredeti_open = builtins.open
        builtins.open = self._nyit
        io.open = self._nyit
        return self

    def __exit__(self, *a):
        builtins.open = self._eredeti_open
        io.open = self._eredeti_open
        self.helyreallit()
        return False

    # --- függvénycsere --------------------------------------------------------------------------------------------
    def memoizal(self, modul, nev, kulcs, lenyomatolt=True):
        """A `modul.<nev>` helyére memoizált burkoló kerül; `kulcs(*args, **kw)` adja a gyorsítótár-kulcsot.
        Ha `lenyomatolt`, az eredmény ujjlenyomata a végén ellenőrzésre kerül."""
        eredeti = getattr(modul, nev)

        def burkolt(*args, **kw):
            k = (modul.__name__, nev, kulcs(*args, **kw))
            if k not in self._memo:
                ertek = eredeti(*args, **kw)
                self._memo[k] = ertek
                if lenyomatolt:
                    self._lenyomatok.append((k, ertek, lenyomat(ertek)))
            return self._memo[k]

        burkolt.__name__ = nev
        burkolt.__doc__ = eredeti.__doc__
        setattr(modul, nev, burkolt)
        self._csereek.append((modul, nev, eredeti))
        return burkolt

    def csere(self, modul, nev, uj):
        """Modulattribútum ideiglenes cseréje (a `helyreallit` visszaállítja)."""
        self._csereek.append((modul, nev, getattr(modul, nev)))
        setattr(modul, nev, uj)

    def helyreallit(self):
        for modul, nev, eredeti in reversed(self._csereek):
            setattr(modul, nev, eredeti)
        del self._csereek[:]

    def rogzit(self, kulcs, ertek):
        """Saját memóban tartott eredmény ujjlenyomatának felvétele a sértetlenség-ellenőrzésbe."""
        self._lenyomatok.append((kulcs, ertek, lenyomat(ertek)))

    def ellenoriz_sertetlenseg(self):
        """A gyorsítótárba tett eredmények közül azok kulcsai, amelyeket valaki átírt (üres lista a jó)."""
        return [k for k, ertek, le in self._lenyomatok if lenyomat(ertek) != le]

    def tarolt_darab(self):
        return len(self._lenyomatok)
