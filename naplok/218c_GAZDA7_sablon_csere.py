"""Sablonsor-csere a lapgen sablontáblában: `python sablon.py <csere.tsv>`.

A csere.tsv soronként: kulcs<TAB>régi részlet<TAB>új részlet<TAB>új paraméterek (vagy `=`)<TAB>döntés-hivatkozás.
Új sor: kulcs<TAB>`+`<TAB>mondat<TAB>paraméterek<TAB>döntés-hivatkozás<TAB>szakasz (az utolsó meglévő sor után kerül).
Az eredet `uj`-ra vált. Minden régi részletnek pontosan egyszer kell állnia a sor mondatában; különben megáll.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

UT = 'adat/lapgen_sablonok.tsv'


def main(csere_ut):
    with open(csere_ut, encoding='utf-8') as f:
        cserek = [s.split('\t') for s in f.read().split('\n') if s.strip() and not s.startswith('#')]
    with open(UT, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    kulcsok = {s.split('\t')[0]: i for i, s in enumerate(sorok) if s and not s.startswith('#')}
    ujak = []
    for c in cserek:
        if c[1] == '+':
            kulcs, _, mondat, param, dontes, szakasz = c
            assert kulcs not in kulcsok, 'már van: ' + kulcs
            ujak.append('\t'.join([kulcs, mondat, param, szakasz, 'uj', dontes]))
            continue
        kulcs, regi, uj, param, dontes = c
        i = kulcsok[kulcs]
        m = sorok[i].split('\t')
        assert m[1].count(regi) == 1, (kulcs, regi, m[1])
        m[1] = m[1].replace(regi, uj)
        if param != '=':
            m[2] = param
        m[4], m[5] = 'uj', dontes
        sorok[i] = '\t'.join(m)
        print('cserélve:', kulcs, '→', m[1][:120])
    if ujak:
        veg = max(kulcsok.values())
        sorok[veg + 1:veg + 1] = ujak
        print('új sor:', len(ujak))
    with open(UT, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(sorok))


if __name__ == '__main__':
    main(sys.argv[1])
