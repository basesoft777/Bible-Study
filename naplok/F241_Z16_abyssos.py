"""F241.Z16 — az „ἄβυσσος-t” két TEREMT-001 megjegyzés-alakja az integrátor döntése szerint (DT-F241z16d).

Az adat/elutasitasi_okok.tsv TEREMT-001 megjegyzéseiben és a névtábla ok_leiras_cella soraiban
(a DT869 kapu szerint a cella a megjegyzés kezdőbetű-eltérésű alakja) csak a szórend és a ragozás változik.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

CSEREK = (('ἄβυσσος-t ír,', 'az ἄβυσσος szót írja,'), ('nem az ἄβυσσος-t fordítja', 'nem az ἄβυσσος szót fordítja'))
PROV = ('; a megjegyzés alakja: DT-F241z16d, szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával), '
        '~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md 2026-12-05 „az 5. gazdának”')


def javit(utv, mezo, prov_mezo, szuro):
    with open(utv, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    db = 0
    for i, s in enumerate(sorok):
        m = s.split('\t')
        if not szuro(m) or len(m) <= mezo:
            continue
        uj = m[mezo]
        for a, b in CSEREK:
            uj = uj.replace(a, b)
        if uj == m[mezo]:
            continue
        m[mezo] = uj
        if prov_mezo is not None:
            m[prov_mezo] = m[prov_mezo].replace(' | ts=', PROV + ' | ts=', 1)
        uj_sor = '\t'.join(m)
        if uj_sor.count('\t') != s.count('\t'):
            sys.exit('mezőszám eltér: %s %d' % (utv, i + 1))
        sorok[i] = uj_sor
        db += 1
    with open(utv, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(sorok))
    print(utv, db)
    return db


a = javit('adat/elutasitasi_okok.tsv', 4, 5, lambda m: len(m) > 1 and m[1] == 'TEREMT-001')
b = javit('adat/olvasoi_nevtabla.tsv', 2, None, lambda m: m[0] == 'ok_leiras_cella')
assert (a, b) == (3, 2), (a, b)
