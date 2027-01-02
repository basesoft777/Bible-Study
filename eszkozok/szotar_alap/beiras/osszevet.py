"""F241-KU28.7: független összevetés a beírás után: osszevet.py <W> <alap_commit> <angol.tsv> <magyar.tsv> [elutasitott.tsv].

Az elutasított sorok nem íródtak be: ha a fájl adott, a listából kimaradnak (az elutasított sorok száma egyeznie kell a kimaradtakéval).

A két tábla minden változott cellája pontosan a lista cseréiből áll-e; a lista nélküli változás csak a beolvasztó
származtatott oszlopa lehet (eredet, forras_hash, belso_fejek), amelyet külön ellenőriz. TSV: split/join, a
beolvasztótól független alkalmazás."""
import collections
import hashlib
import subprocess
import sys

# a két táblából újragenerált táblák: változhatnak; hogy csak a cserék miatt változtak, azt az alap fejen végzett
# újragenerálás igazolja (JELENTES.md „A származtatott táblák”)
SZARMAZTATOTT = {'adat/bdb_szakasz_hu.tsv', 'adat/bdb_vers_jelentes.tsv', 'adat/vers_szabaly_pont.tsv'}

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')


def sorok(bajtok):
    return bajtok.decode('utf-8').replace('\r\n', '\n').split('\n')


def lista(f):
    s = [x.rstrip('\r').split('\t') for x in open(f, encoding='utf-8').read().split('\n') if x]
    return [dict(zip(s[0], x)) for x in s[1:]]


def azon(r):
    return tuple(r[o] for o in ('tabla', 'kulcs', 'elofordulas', 'regi', 'uj', 'indok'))


def elutasitottak(f):
    s = [x.rstrip('\r').split('\t') for x in open(f, encoding='utf-8').read().split('\n') if x and not x.startswith('#')]
    return collections.Counter(azon(dict(zip(s[0], x))) for x in s[1:])


def pozicio(szoveg, resz, k, n):
    helyek = []
    p = szoveg.find(resz)
    while p >= 0:
        helyek.append(p)
        p = szoveg.find(resz, p + 1)
    assert len(helyek) == n, ('elofordulas', resz, len(helyek), n)
    return helyek[k - 1]


def main(W, alap, angol, magyar, elut=None):
    hibak = []
    ki = elutasitottak(elut) if elut else collections.Counter()
    kimaradt = 0
    ossz = collections.Counter()
    ujszakasz = {}
    for tabla, mezo, f in (('adat/bdb_szakaszok.tsv', 'szoveg', angol), ('adat/forditasok.tsv', 'forditas_hu', magyar)):
        regi = sorok(subprocess.run(['git', '-C', W, 'show', '%s:%s' % (alap, tabla)], capture_output=True, check=True).stdout)
        uj = sorok(open(W + '/' + tabla, 'rb').read())
        if len(regi) != len(uj):
            hibak.append('%s: sorszám eltér: %d / %d' % (tabla, len(regi), len(uj)))
            continue
        fi = next(i for i, x in enumerate(regi) if not x.startswith('#'))
        fej = regi[fi].split('\t')
        if regi[:fi + 1] != uj[:fi + 1]:
            hibak.append('%s: a fejléc változott' % tabla)
        cserek = collections.defaultdict(list)
        for r in lista(f):
            if ki[azon(r)]:
                ki[azon(r)] -= 1
                kimaradt += 1
                continue
            felt = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
            cserek[tuple(sorted(felt.items()))].append(r)
        kulcsoszlopok = {tuple(o for o, _ in k) for k in cserek}
        talalt = set()
        for i in range(fi + 1, len(regi)):
            if not regi[i]:
                assert not uj[i]
                continue
            a, b = regi[i].split('\t'), uj[i].split('\t')
            if len(a) != len(b):
                hibak.append('%s %d: oszlopszám eltér' % (tabla, i))
                continue
            kulcs = None
            for o in kulcsoszlopok:
                k = tuple((x, a[fej.index(x)]) for x in o)
                if k in cserek:
                    kulcs = k
            var = list(a)
            if kulcs:
                talalt.add(kulcs)
                c = fej.index(mezo)
                for r in cserek[kulcs]:
                    k, n = map(int, r['elofordulas'].split('/'))
                    p = pozicio(var[c], r['regi'], k, n)
                    var[c] = var[c][:p] + r['uj'] + var[c][p + len(r['regi']):]
                    ossz[tabla, 'csere'] += 1
                ossz[tabla, 'cella'] += 1
                if tabla.endswith('bdb_szakaszok.tsv'):
                    jel = a[fej.index('jel')]          # a szakasz forras_hash-e a `jel` és a `szoveg` együttes hash-e
                    ujszakasz[a[fej.index('strong')], a[fej.index('sorszam')]] = tuple(
                        ' '.join(t for t in (jel, v) if t) for v in (a[c], var[c]))
            for j, (x, y) in enumerate(zip(var, b)):
                if x == y:
                    continue
                o = fej[j]
                if tabla.endswith('bdb_szakaszok.tsv') and o == 'eredet' and kulcs:
                    ossz[tabla, 'eredet'] += 1
                elif tabla.endswith('bdb_szakaszok.tsv') and o == 'belso_fejek' and kulcs:
                    ossz[tabla, 'belso_fejek'] += 1
                elif tabla.endswith('forditasok.tsv') and o == 'forras_hash':
                    s = ujszakasz.get((a[fej.index('strong')], a[fej.index('jelentes_szam')][2:]))
                    sha = lambda t: hashlib.sha1(t.encode('utf-8')).hexdigest()
                    if not s or x != sha(s[0]) and x != a[j] or y != sha(s[1]) or a[j] != sha(s[0]):
                        hibak.append('%s %d: a forras_hash változása nem a szakaszé' % (tabla, i))
                    ossz[tabla, 'forras_hash'] += 1
                else:
                    hibak.append('%s %d. sor, %s oszlop: a listán kívüli változás' % (tabla, i, o))
        if set(cserek) - talalt:
            hibak.append('%s: nem talált kulcs: %d' % (tabla, len(set(cserek) - talalt)))
    if sum(ki.values()):
        hibak.append('a listában nem álló elutasított sor: %d' % sum(ki.values()))
    print('elutasított, a listából kihagyott sor:', kimaradt)
    for k, v in sorted(ossz.items()):
        print(k[0], k[1], v)
    valtozott = subprocess.run(['git', '-C', W, 'diff', '--name-only', alap, '--', 'adat', 'konkordancia'],
                               capture_output=True, check=True).stdout.decode('utf-8').split()
    print('változott adat/konkordancia fájl:', valtozott)
    mas = set(valtozott) - {'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'} - SZARMAZTATOTT
    if mas:
        hibak.append('más tábla is változott: %s' % sorted(mas))
    print('HIBA' if hibak else 'RENDBEN', len(hibak))
    for h in hibak[:30]:
        print(' ', h)
    return 1 if hibak else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:6]))
