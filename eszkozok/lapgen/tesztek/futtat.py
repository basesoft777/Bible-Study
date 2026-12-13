"""A lapgen tesztjeinek futtatója.

    python eszkozok/lapgen/tesztek/futtat.py            # minden teszt_*.py
    python eszkozok/lapgen/tesztek/futtat.py szoveg     # csak a megnevezett fájl(ok): teszt_szoveg.py

Kilépési kód: 0, ha minden teszt zöld (a kihagyott teszt nem hiba; a számukat a futás kiírja).
A futás a gép közös sorában (`eszkozok/gepsor.py`; MUNKAMENET „Menet-ellenőrzés” 5. pont): egyszerre egy lapgen-futás a gépen (kizárólagos jegy; a helyek száma szerint más futás mellette mehet).
"""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.dirname(os.path.dirname(ITT)))


def main(argv):
    betolto = unittest.TestLoader()
    if argv:
        csomag = unittest.TestSuite(betolto.loadTestsFromName('teszt_%s' % nev) for nev in argv)
    else:
        csomag = betolto.discover(ITT, pattern='teszt_*.py', top_level_dir=ITT)
    import gepsor
    try:
        with gepsor.Sor('lapgen-tesztek%s (%s)' % ((': ' + ' '.join(argv)) if argv else '', os.getcwd()), kizarolagos=True):
            eredmeny = unittest.TextTestRunner(verbosity=1).run(csomag)
    except gepsor.ElavultFej as exc:   # DT-F296: a fej a sorra várás alatt elmozdult
        print(str(exc), file=sys.stderr)
        return gepsor.ELAVULT_FEJ_KOD
    print('futott: %d, hiba: %d, bukás: %d, kihagyva: %d' % (
        eredmeny.testsRun, len(eredmeny.errors), len(eredmeny.failures), len(eredmeny.skipped)))
    return 0 if eredmeny.wasSuccessful() else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
