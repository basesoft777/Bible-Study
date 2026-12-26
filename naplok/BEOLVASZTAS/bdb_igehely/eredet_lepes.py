"""eredet_lepes.py — a beírás UTÁN futó lépés: az átírt BDB-szakaszok `eredet` mezőjének pótlása (F241-KI23.5, L1).

  python eredet_lepes.py <gyökér> --alap <commit> [--ir] [--naplo <naplo.tsv>] [--eles]

`<gyökér>`: a beírt fa gyökere (alapból csak próbamásolat). `--alap`: a beírás előtti commit, amelynek
`adat/bdb_szakaszok.tsv`-je az összevetés alapja. `--ir` nélkül csak mér. A napló alapból
`<gyökér>/naplok/BEOLVASZTAS/bdb_igehely/naplo.tsv`.

Szabály (a `beolvaszt.py` `eredet` parancsáé): azt a szakaszt állítja, amelynek a `szoveg`-e vagy `jel`-e az alaphoz képest
megváltozott, és az alapban `nyers`; az érték `javitott:` + a napló élő cseréinek `ok` osztályai (`+` szerint bontva, ábécérendben).
A már `javitott:…` sorokhoz nem nyúl, csak megszámolja őket.

Megáll (nem ír), ha: az alaphoz képest olyan cella vagy sor tér el, amelyet a napló nem magyaráz; vagy az írandó tábla a
célzott sorok `eredet` celláján kívül bármiben eltérne a mostanitól.

Gyökér-korlát: a fő munkafa (~/Bible-Study), a ~/wt-f241-ki23-5-szal és minden csatolt git-munkafa (`.git` fájl) tilos.
Helye a beírási sorrendben: `beolvaszt --ir` → **ez a lépés (`--ir`)** → `hu_illeszt.py` → `szotar_hu_javitas` folt →
`bdb_vers_jelentes.py`. A `hu_illeszt.py` ELŐTT kell futnia: annak fejléce a `bdb_szakaszok.tsv` hash-ét rögzíti, fordítva a
`teszt_bont.py` `test_ellenoriz`-e piros (a törzs azonos, csak a hash tér el).
A valódi beíráshoz (a fő vagy csatolt munkafába; az alap a beírás előtti commit) a `--eles` kapcsoló kell."""
import argparse
import collections
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.dont_write_bytecode = True          # az eszkozok/beolvaszto/ mappába semmi ne íródjon
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'eszkozok', 'beolvaszto'))
import beolvaszt as B  # noqa: E402

TABLA = 'adat/bdb_szakaszok.tsv'
NAPLO = 'naplok/BEOLVASZTAS/bdb_igehely/naplo.tsv'
TILTOTT = ('~/Bible-Study', '~/wt-f241-ki23-5-szal')


class Megall(Exception):
    pass


def szamol(mai_b, alap_b, naplo):
    """(az új tábla bájtjai, [(kulcs, új érték)], [a változott szövegű, már `javitott:` sorok kulcsai, amelyek nem kapják meg
    az új osztályt]). Tiszta függvény: semmit nem ír."""
    mai, alap, uj = (B.Tabla(TABLA, b) for b in (mai_b, alap_b, mai_b))
    if mai.fej != alap.fej or len(mai.sorok) != len(alap.sorok):
        raise Megall('a fejléc vagy a sorok száma eltér az alaptól')
    okok, irhato = collections.defaultdict(list), collections.defaultdict(set)
    elo = B._elo_sorok(naplo.sorok)
    azonok = {s['azon'] for s in elo}
    for s in naplo.sorok:       # az élő cserék és a hozzájuk tartozó származtatott sorok
        if s['tabla'] != TABLA or not (s['azon'] in azonok or s['vonatkozik'] in azonok):
            continue
        i = mai.keres(s['kulcs'])
        irhato[i].add(s['mezo'])
        if s['fajta'] == 'csere':
            okok[i].append(s['ok'])
    ki, mas = [], []
    for i, (a, m) in enumerate(zip(alap.sorok, mai.sorok)):
        valtozott = False
        if a != m:
            ac, mc = a.rstrip('\r').split('\t'), m.rstrip('\r').split('\t')
            if i <= mai.fej_i or len(ac) != len(mc) or a.endswith('\r') != m.endswith('\r'):
                raise Megall('idegen eltérés az alaptól a %d. sorban' % (i + 1))
            kulonbseg = {mai.fej[j] for j in range(len(ac)) if ac[j] != mc[j]}
            idegen = kulonbseg - irhato[i] - {B.EREDET}
            if idegen:
                raise Megall('idegen eltérés az alaptól a %d. sorban: %s' % (i + 1, ', '.join(sorted(idegen))))
            valtozott = bool(kulonbseg & set(B.HASH_MEZOK))
        if i <= mai.fej_i or not m.rstrip('\r'):
            continue
        regi, most = alap.cella(i, B.EREDET), mai.cella(i, B.EREDET)
        kulcs = 'strong=%s|sorszam=%s' % (mai.cella(i, 'strong'), mai.cella(i, 'sorszam'))
        vart = regi
        if valtozott and okok[i]:
            if regi == 'nyers':
                vart = 'javitott:' + ','.join(sorted({x for ok in okok[i] for x in ok.split('+') if x}))
            elif regi.startswith('javitott:') and {x for ok in okok[i] for x in ok.split('+')} - set(regi[9:].split(',')):
                mas.append(kulcs)
        if most not in (regi, vart):
            raise Megall('%s: az `eredet` idegen értékű: %s' % (kulcs, most))
        if most != vart:
            uj.ir(i, B.EREDET, vart)
            ki.append((kulcs, vart))
    ellenoriz_iras(mai_b, uj.bajtok(), mai.oszlop[B.EREDET], len(ki))
    return uj.bajtok(), ki, mas


def ellenoriz_iras(regi_b, uj_b, oszlop, vart_db):
    """Az írandó bájtok a mostanitól pontosan `vart_db` sor `eredet` cellájában térhetnek el."""
    r, u = regi_b.split(b'\n'), uj_b.split(b'\n')
    if len(r) != len(u):
        raise Megall('írás előtti összevetés: eltér a sorok száma')
    db = 0
    for a, b in zip(r, u):
        if a == b:
            continue
        ac, bc = a.split(b'\t'), b.split(b'\t')
        if len(ac) != len(bc) or [j for j in range(len(ac)) if ac[j] != bc[j]] != [oszlop]:
            raise Megall('írás előtti összevetés: az `eredet` cellán kívül is eltérne')
        db += 1
    if db != vart_db:
        raise Megall('írás előtti összevetés: %d eltérő sor, várt %d' % (db, vart_db))


def gyoker_ellenoriz(gyoker, eles):
    g = os.path.realpath(gyoker)
    if eles:
        return g
    for t in TILTOTT:
        t = os.path.realpath(os.path.expanduser(t))
        if g == t or g.startswith(t + os.sep):
            raise Megall('a gyökér nem lehet %s (csak --eles kapcsolóval)' % t)
    if not os.path.isdir(os.path.join(g, '.git')):
        raise Megall('a gyökér nem önálló klón (nincs `.git` mappa): csak --eles kapcsolóval')
    return g


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('gyoker')
    p.add_argument('--alap', required=True)
    p.add_argument('--naplo')
    p.add_argument('--ir', action='store_true')
    p.add_argument('--eles', action='store_true')
    a = p.parse_args(argv)
    try:
        gyoker = gyoker_ellenoriz(a.gyoker, a.eles)
        r = subprocess.run(['git', '-C', gyoker, 'show', '%s:%s' % (a.alap, TABLA)], capture_output=True)
        if r.returncode:
            raise Megall('az alap táblája nem olvasható: %s' % r.stderr.decode('utf-8', errors='replace').strip())
        ut = os.path.join(gyoker, TABLA)
        with open(ut, 'rb') as f:
            mai = f.read()
        naplo = B.Naplo.olvas(a.naplo or os.path.join(gyoker, NAPLO))
        uj, ki, mas = szamol(mai, r.stdout, naplo)
    except (Megall, B.Hiba) as e:
        print('MEGÁLLT: %s' % e, file=sys.stderr)
        return 2
    print('állítandó `eredet`: %d%s' % (len(ki), '' if a.ir else ' (mérés: semmi nem íródott)'))
    for ertek, db in sorted(collections.Counter(v for _, v in ki).items()):
        print('  %s: %d' % (ertek, db))
    print('változott szövegű, már `javitott:` sor új osztállyal (nem állítja): %d' % len(mas))
    if a.ir and ki:
        with open(ut + '.uj', 'wb') as f:
            f.write(uj)
        os.replace(ut + '.uj', ut)
    return 0


if __name__ == '__main__':
    sys.exit(main())
