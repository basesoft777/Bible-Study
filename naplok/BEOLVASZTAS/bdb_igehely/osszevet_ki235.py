"""osszevet_ki235.py — az olvasó által látott BDB-szöveg összevetése a gyűjtőággal (F241 KI23.5; írás nélkül).

A `bdb_pr/megjelenites/osszevet.py` a KI23.9 előtti alapra készült (javítórétege volt). A gyűjtőágon a javítás már a gondozott
táblában áll, ezért a megjelenített szöveg mindkét oldalon a szakasztábla, a magyarban a `szotar_hu_javitas.tsv` sorai után.
A tanúk és a romlás szabálya változatlan. Futtatás a próbamásolat gyökerében:
    python3 naplok/BEOLVASZTAS/bdb_igehely/osszevet_ki235.py --alap af58be493 --ki MAPPA"""
import collections
import importlib.util
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
_ut = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bdb_pr', 'megjelenites', 'osszevet.py')
_sp = importlib.util.spec_from_file_location('osszevet_alap', _ut)
O = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(O)


def megjelenites(alap, ki_mappa):
    nem = collections.Counter()

    def jv(t, lista, nev):
        for a, b in lista:
            if t.count(a) == 1:
                t = t.replace(a, b)
            else:
                nem[nev, t.count(a)] += 1
        return t
    en_g, en_h, hu_g, hu_h = O.en_tabla(alap), O.en_tabla(None), O.huv_tabla(alap), O.huv_tabla(None)
    b0, b1 = O.b78(alap), O.b78(None)
    if set(en_g) != set(en_h) or set(hu_g) != set(hu_h):
        O.hiba('a két oldal cellakészlete eltér')
    ki = [('en', s, n, O.nyers_angol(r), O.nyers_angol(en_h[s, n])) for (s, n), r in en_g.items()]
    ki += [('hu', s, n, jv(t, b0.get((s, n), []), 'régi'), jv(hu_h[s, n], b1.get((s, n), []), 'új')) for (s, n), t in hu_g.items()]
    print('b78 nem illett: %s; megváltozott cella: %d' % (dict(nem), sum(x[3] != x[4] for x in ki)))
    return ki


O.megjelenites = megjelenites
if __name__ == '__main__':
    O.main()
