"""Bizonyítható címkeismétlés az indoklás elején és szövegében."""
import re

_SZAVAK = re.compile(r'[^\W_]+')
_TILTOTT = re.compile(r'[\d\[\]→#(]')
_NINCS_MEG = re.compile(r'^nincs\s+meg\s+(a|az)\s+([^,:;.!?]+?)\s+(a|az)\s+versben\b')


def _szavak(szoveg):
    return _SZAVAK.findall((szoveg or '').casefold())


def teljes_szovegben(cimke, szoveg):
    """A teljes címke egymás melletti szavai a szövegben."""
    cim, indok = _szavak(cimke), _szavak(szoveg)
    return len(cim) >= 2 and any(indok[i:i + len(cim)] == cim
                                 for i in range(len(indok) - len(cim) + 1))


def elejen(cimke, szoveg):
    """Teljes ismétlés az elején, vagy a 'nincs meg ... a versben' szórendi változat."""
    cim = (cimke or '').strip().casefold()
    indok = (szoveg or '').strip().casefold()
    if not cim or _TILTOTT.search(cim):
        return False
    c, s = _szavak(cim), _szavak(indok)
    if len(c) >= 2 and s[:len(c)] == c:
        return True
    m = _NINCS_MEG.match(indok)
    if m:
        return c == _szavak('%s %s nincs %s versben' % m.groups())
    return False
