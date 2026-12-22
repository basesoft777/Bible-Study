"""F241 (KI23.13): a megfeleltetés-tábla régi és új állapotának összevetése (oszloponként, és a tsk_kulcs leképezései).

Futtatás: python naplok/BEOLVASZTAS/versszam/elotte_utana.py [<régi tábla útja>]
Útvonal nélkül a régi tábla a napló alapjáé (ALAP). Csak olvas (az alap-táblát ideiglenes fájlba menti, majd törli).
"""
import os
import subprocess
import sys
import tempfile
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
REL = 'konkordancia/Karoli_versmegfeleltetes.tsv'
ALAP = 'c4d20be550e54bd626a1459f6803895a1d177405'
sys.path.insert(0, os.path.join(ROOT, 'eszkozok'))
import tsk_kulcs as T  # noqa: E402


def olvas(path):
    with open(path, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    fejsorok = [s for s in sorok if s.startswith('#')]
    adat = [s.split('\t') for s in sorok if s and not s.startswith('#')]
    return fejsorok, adat[0], {p[0]: p for p in adat[1:]}


def terkepek(path):
    T.TABLA, T._K2J, T._J2K, T._KONYVEK = path, None, None, None
    T._betolt()
    return dict(T._K2J), {k: list(v) for k, v in T._J2K.items()}


def osszevet(regi_ut):
    uj_ut = os.path.join(ROOT, REL)
    rf, ro, r = olvas(regi_ut)
    uf, uo, u = olvas(uj_ut)
    print('oszlopfej azonos: %s | régi adatsor %d, új %d' % (ro == uo, len(r), len(u)))
    print('törölt fejlécsor: %d, új fejlécsor: %d' % (len(set(rf) - set(uf)), len(set(uf) - set(rf))))
    print('törölt sor: %d' % len([k for k in r if k not in u]))
    ujak = [k for k in u if k not in r]
    valt = [k for k in r if k in u and r[k] != u[k]]
    db = Counter(ro[i] for k in valt for i in range(len(ro)) if r[k][i] != u[k][i])
    print('változott sor: %d; oszloponként: %s' % (len(valt), {o: db[o] for o in ro}))
    for i in (3, 4):
        print('  %s átmenet: %s' % (ro[i], dict(Counter('%s->%s' % (r[k][i], u[k][i]) for k in valt))))
    print('  igehely_mt átmenet: %s' % dict(Counter('%s->%s' % ('üres' if not r[k][2] else 'kitöltött',
                                                              'üres' if not u[k][2] else 'kitöltött') for k in valt)))
    print('meglévő sorok igehely_kjv oszlopa azonos: %s' % all(r[k][1] == u[k][1] for k in r if k in u))
    print('új sor: %d: %s' % (len(ujak), ', '.join('%s (kjv %s, mt %s)' % (k, u[k][1], u[k][2]) for k in ujak)))
    r_k2j, r_j2k = terkepek(regi_ut)
    u_k2j, u_j2k = terkepek(uj_ut)
    for nev, a, b in (('Károli->KJV', r_k2j, u_k2j), ('KJV->Károli', r_j2k, u_j2k)):
        kul = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
        print('tsk_kulcs %s különbség: %d: %s' % (nev, len(kul), '; '.join(
            '%s: %s -> %s' % (k, a.get(k), b.get(k)) for k in kul)))


def main():
    if len(sys.argv) > 1:
        osszevet(sys.argv[1])
        return
    regi = subprocess.run(['git', '-C', ROOT, 'show', '%s:%s' % (ALAP, REL)], capture_output=True, check=True).stdout
    with tempfile.TemporaryDirectory() as d:
        ut = os.path.join(d, 'regi.tsv')
        with open(ut, 'wb') as f:
            f.write(regi)
        osszevet(ut)


if __name__ == '__main__':
    main()
