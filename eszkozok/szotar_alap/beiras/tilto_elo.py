"""F241-KU28.7: a csere-lista ÖSSZES tiltólista-ütközése egyszerre (a beolvasztó az elsőnél megáll):
tilto_elo.py <W> <csere.tsv> <kizar.tsv>. Memóriában alkalmazza a listát, a kapu saját `tilto_talalatok` függvényével mér,
és az érintett sorok azonosítóit a kizáráslistához fűzi (mindkét oldalra). TSV: split/join."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'beolvaszto'))
import beolvaszt as B  # noqa: E402


def main(W, csere, kizar):
    sorok = [x.rstrip('\r').split('\t') for x in open(csere, encoding='utf-8').read().split('\n') if x]
    cserek = [dict(zip(sorok[0], x)) for x in sorok[1:]]
    t = B.Tablak(W)
    uj_bajtok = {}
    cellak = {}
    for r in cserek:
        kulcs = (r['tabla'], r['kulcs'], r['mezo'])
        tabla = t.tabla(r['tabla'])
        if kulcs not in cellak:
            cellak[kulcs] = tabla.cella(tabla.keres(r['kulcs']), r['mezo'])
        k = int(r['elofordulas'].split('/')[0])
        p = B.elofordulasok(cellak[kulcs], r['regi'])[k - 1]
        cellak[kulcs] = cellak[kulcs][:p] + r['uj'] + cellak[kulcs][p + len(r['regi']):]
    for rel in {k[0] for k in cellak}:
        fejsorok = open(os.path.join(W, *rel.split('/')), 'rb').read().decode('utf-8').split('\n')
        elso = next(i for i, x in enumerate(fejsorok) if not x.startswith('#'))
        fej = fejsorok[elso].rstrip('\r').split('\t')
        cserelendo = {}
        for (tb, kulcs, mezo), ertek in cellak.items():
            if tb == rel:
                felt = dict(x.split('=', 1) for x in kulcs.split('|'))
                cserelendo.setdefault(tuple(sorted(felt)), {})[tuple(felt[o] for o in sorted(felt))] = (mezo, ertek)
        for i in range(elso + 1, len(fejsorok)):
            if not fejsorok[i]:
                continue
            m = fejsorok[i].split('\t')
            for oszlopok, terkep in cserelendo.items():
                v = terkep.get(tuple(m[fej.index(o)] for o in oszlopok))
                if v:
                    m[fej.index(v[0])] = v[1]
                    fejsorok[i] = '\t'.join(m)
        uj_bajtok[rel] = '\n'.join(fejsorok).encode('utf-8')

    def kapott(rel):
        return uj_bajtok.get(rel) or B.fajl_bajtok(t.ut(rel)) or b''

    talalt = set()
    for profil in B.ATEMELT.PROFILOK:
        tilto, hiba = B.tiltolista(W, profil)
        assert not hiba, hiba
        if not tilto:
            continue
        elotte = {(x['_sor'], h) for x, helyek, _a in B.tilto_talalatok(W, tilto, t, profil) for h in helyek}
        for x, helyek, _a in B.tilto_talalatok(W, tilto, B.Tablak(W, kapott), profil):
            if any((x['_sor'], h) not in elotte for h in helyek):
                cella = [r for r in cserek if (r['tabla'], r['mezo']) == (x['tabla'], x['mezo']) and
                         B.kulcs_bont(r['kulcs']) == B.kulcs_bont(x['kulcs'])]
                szavak = set(B._heber_szavak(x['regi']))
                ide = [r for r in cella if x['regi'] in r['regi'] or x['uj'] in r['uj'] or r['regi'] in x['regi']
                       or set(B._PAR_JEL_RX.findall(r['uj'])) & set(B._PAR_JEL_RX.findall(x['uj']))] or \
                      [r for r in cella if szavak & set(B._heber_szavak(r['regi']))]        # a tiltott alak egy tágabb cserében
                assert ide, ('nincs meg az ütköző sor', x['kulcs'], x['regi'])
                talalt |= {(r['indok'].split()[1].rstrip(':'), r['tabla'], r['kulcs']) for r in ide}
                print('ütközés', x['kulcs'], repr(x['regi']), '->', repr(x['uj']))
    with open(kizar, 'a', encoding='utf-8', newline='') as g:
        for i, tabla, _k in sorted(talalt):
            oldal = 'angol' if tabla.endswith('bdb_szakaszok.tsv') else 'magyar'
            g.write('%s\t%s\ttiltolista (elutasitott_cserek)\n' % (i, oldal))
    print('kizarando sor', len(talalt))


if __name__ == '__main__':
    main(*sys.argv[1:4])
