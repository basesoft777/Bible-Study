"""osszevet_ki235.py — az olvasó által látott BDB-szöveg összevetése a gyűjtőággal (F241 KI23.5; írás nélkül).

A `bdb_pr/megjelenites/osszevet.py` a KI23.9 előtti alapra készült (javítórétege volt). A gyűjtőágon a javítás már a gondozott
táblában áll, ezért a megjelenített szöveg mindkét oldalon a szakasztábla, a magyarban a `szotar_hu_javitas.tsv` sorai után.
A tanúk és a romlás szabálya változatlan. Futtatás a próbamásolat gyökerében:
    python3 naplok/BEOLVASZTAS/bdb_igehely/osszevet_ki235.py --alap af58be493 --ki MAPPA"""
import collections
import contextlib
import importlib.util
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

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


# ---------------------------------------------------------------- gépi besorolás (ELLENOR_KI23_5, 7. tétel)
def heber_szamozas(strong, regi, ujak, strongok, mt_strongok, karoli, tanuhelyek):
    """A `regi` (a szövegből eltűnő) hivatkozást váltó új hivatkozás, ha a csere héber számozásra váltás; különben None.
    Négy feltétel együtt: (1) azonos könyv; (2) az új hely a héber számozás szerint a szócikk szavát tartalmazza; (3) a régi
    hely héber számozás szerint olvasva NEM tartalmazza; (4) az új hely Károli-megfelelőjét a csere-lista vers-tanúja
    megnevezi. `mt_strongok`: {héber számozású vers: {Strong-szám}}; `karoli`: héber vers → Károli-név."""
    S = strongok(strong)
    if mt_strongok.get(regi, set()) & S:
        return None
    for u in ujak:
        if u[0] == regi[0] and mt_strongok.get(u, set()) & S and karoli(u) in tanuhelyek.get(strong, set()):
            return u
    return None


def besorol(ki_mappa):
    import csere_ir as C
    from kozos import itt, macula, pv, st, strongok
    mt = {v: {m[1] for w in ws for m in w if m[1]} for v, ws in macula().items()}
    tanuhelyek = collections.defaultdict(set)
    for d in itt('csere/ki23_5.tsv'):
        m = dict(x.split('=', 1) for x in d['kulcs'].split('|'))
        for t in d['tanuk'].split(' ;; '):
            r = t.split('::')
            if r[0] in ('MACULA_HEBER', 'TAHOT'):
                tanuhelyek[m['strong']].add(r[1])
    # a tételesen indokolt elveszett versek (kieg_m1.tsv): név és vers szerint, indok nélküli sor nem számít
    naplozott = {(d['kulcs'].split('|')[0], d['elveszett_vers']) for d in itt('kieg_m1.tsv')
                 if d['fajl'] == 'adat/bdb_vers_jelentes.tsv' and d['indok'].strip()}
    indokolt = 0
    with open(os.path.join(ki_mappa, 'hivatkozas.tsv'), encoding='utf-8', newline='') as f:
        sorok = [s.split('\t') for s in f.read().split('\n') if s]
    fej, maradt, romlo, igazolt = sorok[0], [], collections.Counter(), 0
    for x in sorok[1:]:
        d = dict(zip(fej, x))
        if d['besorolas'] != 'nincs sor':
            x.append('-')
            continue
        regiek = [pv(y) for y in d['eltunt_jo_hivatkozasok'].split('; ')]
        ujak = [pv(y) for y in d['uj_hivatkozasok'].split('; ') if pv(y)]
        par = [(r, heber_szamozas(d['strong'], r, ujak, strongok, mt, lambda v: C.kar(st(v)), tanuhelyek)) for r in regiek]
        kieg = [st(r) for r, u in par if u is None and (d['strong'], st(r)) in naplozott]
        rossz = [st(r) for r, u in par if u is None and st(r) not in kieg]
        if kieg and not rossz:
            x.append('naplózott indok (kieg_m1.tsv): ' + '; '.join(kieg))
            indokolt += 1
            print('  indokolt (kieg_m1.tsv): %s %s sz%s: %s' % (d['nyelv'], d['strong'], d['szakasz'], '; '.join(kieg)))
        elif rossz:
            x.append('igazolatlan: ' + '; '.join(rossz))
            maradt.append('%s %s sz%s: %s' % (d['nyelv'], d['strong'], d['szakasz'], '; '.join(rossz)))
            romlo[d['nyelv']] += len(rossz)
        else:
            x.append('héber számozás: ' + '; '.join('%s → %s (Károli %s)' % (st(r), st(u), C.kar(st(u))) for r, u in par))
            igazolt += 1
    with open(os.path.join(ki_mappa, 'hivatkozas.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join('\t'.join(x) for x in [fej + ['gepi_besorolas']] + sorok[1:]) + '\n')
    print('gépi besorolás: héber számozásra váltás %d sor; kieg_m1.tsv szerint indokolt %d sor; igazolatlan %d sor '
          '(romló hely: en %d, hu %d); besorolás nélkül: %d' % (igazolt, indokolt, len(maradt), romlo['en'], romlo['hu'], len(maradt)))
    for s_ in maradt:
        print('  igazolatlan: ' + s_)
    return len(maradt)


if __name__ == '__main__':
    # az alapszkript a saját kézi jegyzéke szerint számol („besorolás nélkül”); a végső szám a gépi besorolás utáni, lent
    nyers = io.StringIO()
    try:
        with contextlib.redirect_stdout(nyers):
            kod = O.main()
    finally:
        print(nyers.getvalue().replace('besorolás nélkül: ', 'a gépi besorolásra vár: '), end='')
    maradt = besorol(os.path.abspath(sys.argv[sys.argv.index('--ki') + 1]))
    sys.exit(kod or (1 if maradt else 0))
