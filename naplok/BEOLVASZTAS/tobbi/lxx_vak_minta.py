"""KI23.3 — vak minta az LXX-cserékhez (kapitányi döntés, 2026-12-23: LXX_OS + TAGNT két tanú, beírás előtt 50 soros vak minta).

`keszit CEL`: az LXX_OS (azonos vers és alak, csak a helyes Strong) és a TAGNT által is igazolt sorok (`lxx_irhato.tsv`) közül 50 véletlen, közéjük
keverve 30 más sor (a többi szabályból, ahol van új Strong). Tételenként a vers, a héber szó, a görög alak és a két szótári szó véletlen sorrendben.
`osszesit KULCS ITELET KI`. Mag: 2304.
"""
import collections, os, random, sys
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__)); GY = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path[:0] = [ITT, os.path.join(GY, 'eszkozok')]
import lxx_strong_javitas as L  # noqa: E402
from lsj_vak_minta import tabla  # noqa: E402
from sornaplo import alap_commit  # noqa: E402


def ir(ut, szoveg):
    """A kész szöveget írja: a hibázható lépéseknek (alap_commit, mezőhiány) a megnyitás előtt le kell futniuk."""
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


def lista():
    ix = L.lxx_os_index(os.path.join(GY, 'konkordancia'))[0]
    ki = []
    for r in tabla('lxx_kiserolap.tsv'):
        st = {s for k in r['karoli'].split(';') for (s, _l) in ix.get(k, {}).get(r['alak_norm'], {})}
        r['jo'] = st == {r['uj']} and bool(r['uj']) and 'stepbible' in r['tanu_csaladok'] and r['regi_alak_proba'] == 'hibas'
        ki.append(r)
    return ki


def keszit(cel):
    rnd = random.Random(2304)
    sorok = lista()
    jo = [r for r in sorok if r['jo']]
    irhato_szoveg = (
        '# GENERÁLT: naplok/BEOLVASZTAS/tobbi/lxx_vak_minta.py keszit | scope=az LXX-tokenek két családdal (LXX_OS + TAGNT) | forras=lxx_kiserolap.tsv + LXX_OS | ts=2026-12-23\n'
        + '\n'.join('\t'.join(x) for x in [('xml_id', 'tabla', 'karoli', 'gorog_lxx', 'regi', 'uj')] +
                    [tuple(r[k] for k in ('xml_id', 'tabla', 'karoli', 'gorog_lxx', 'regi', 'uj')) for r in jo]) + '\n')
    ir(os.path.join(ITT, 'lxx_irhato.tsv'), irhato_szoveg)
    mas = [r for r in sorok if not r['jo'] and r['uj']]
    minta = [(r, 'irhato') for r in rnd.sample(jo, 50)] + [(r, 'egyeb') for r in rnd.sample(mas, 30)]
    rnd.shuffle(minta)
    szo = {}
    with open(os.path.join(GY, 'konkordancia', 'TBESG.txt'), encoding='utf-8-sig') as f:
        for s in f.read().split('\n'):
            p = s.split('\t')
            if len(p) > 6 and p[0][:1] == 'G' and p[0][1:5].isdigit():
                szo.setdefault(p[0][:5], '%s (%s, %s)' % (p[3].strip(), p[5].strip(), p[6].strip()))
    kar = {}
    for s in open(os.path.join(GY, 'konkordancia', 'Karoli_1908.tsv'), encoding='utf-8').read().split('\n'):
        p = s.split('\t')
        if len(p) > 1:
            kar[p[0]] = p[1]
    mac = {}
    for f in {r['tabla'] for r, _ in minta}:
        for m in L.tsv(os.path.join(GY, f))[1]:
            mac[m['xml_id']] = m
    kulcs, ki = [('tetel', 'csoport', 'xml_id', 'uj_oldal')], []
    for i, (r, cs) in enumerate(minta):
        b = rnd.random() < .5
        a = (szo[r['regi']], szo[r['uj']]) if b else (szo[r['uj']], szo[r['regi']])
        m = mac[r['xml_id']]
        v = r['karoli'].split(';')[0]
        kulcs.append(('L%02d' % (i + 1), cs, r['xml_id'], 'B' if b else 'A'))
        ki.append('### L%02d · %s\n%s\nhéber szó: %s (%s, %s) → görög alak a Septuagintában: %s\nA: %s\nB: %s\n' % (
            i + 1, v, kar.get(v, '-'), m['szo'], m['lemma'], m['gloss'], r['gorog_lxx'], a[0], a[1]))
    os.makedirs(cel, exist_ok=True)
    ir(os.path.join(cel, 'lxx_kulcs.tsv'), '\n'.join('\t'.join(k) for k in kulcs) + '\n')
    ir(os.path.join(cel, 'lxx_tetelek.txt'), '\n'.join(ki))
    print('írható', len(jo), 'minta', len(minta))


def osszesit(ku, iu, ki_ut):
    k = [s.split('\t') for s in open(ku, encoding='utf-8').read().split('\n') if s][1:]
    it = {p[0]: p for p in (s.split('\t') for s in open(iu, encoding='utf-8').read().split('\n')) if p[0][:1] == 'L'}
    assert set(it) == {r[0] for r in k}
    sorok = [(a, cs, x, it[a][1 if o == 'A' else 2], it[a][2 if o == 'A' else 1], it[a][3] if len(it[a]) > 3 else '') for a, cs, x, o in k]
    ir(ki_ut, '# GENERÁLT: lxx_vak_minta.py osszesit | scope=80 LXX-token (mag 2304) | forras=független Opus-ítélő, manual | ts=2026-12-23\n'
       + '\n'.join('\t'.join(x) for x in [('tetel', 'csoport', 'xml_id', 'uj_itelet', 'regi_itelet', 'megjegyzes')] + sorok) + '\n')
    for x, n in sorted(collections.Counter((r[1], 'új=' + r[3], 'régi=' + r[4]) for r in sorok).items()):
        print(n, *x)


def csere():
    """`csere`: a beadandó lista (lxx_csere_irhato.tsv): az lxx_irhato.tsv sorai az lxx_csere.tsv-ből, LXX_OS + TAGNT tanúval."""
    jo = {r['xml_id'] for r in tabla('lxx_irhato.tsv')}
    sorok = [r for r in tabla('lxx_csere.tsv') if r['kulcs'].split('=')[1] in jo]
    kis = {r['xml_id']: r for r in tabla('lxx_kiserolap.tsv')}
    ver = {x: r['karoli'].split(';')[0] for x, r in kis.items()}
    import regi_proba as RP      # csak a `csere` lépéshez kell (LXX_OS-index)
    fej = list(sorok[0])
    for r in sorok:
        tagnt = [t for t in r['tanuk'].split(' ;; ') if t.startswith('TAGNT::')]
        assert tagnt and r['regi_proba'].startswith('hibas'), r['kulcs']
        # az LXX_OS `strong` cellája G nélkül áll (`4404`)
        r['regi_proba'] = RP.lxx_mezo(kis[r['kulcs'].split('=')[1]])[1]      # soronként mérve
        r['tanuk'] = ' ;; '.join(['LXX_OS::%s::igazol::%s' % (ver[r['kulcs'].split('=')[1]], r['uj'].lstrip('G'))] + tagnt)
    alap = alap_commit(*sorted({r['tabla'] for r in sorok}))     # hiba esetén a lista nem változik
    szoveg = (
        '# GENERÁLT: naplok/BEOLVASZTAS/tobbi/lxx_vak_minta.py csere | scope=lxx_irhato.tsv | forras=lxx_csere.tsv + LXX_OS (tanúsor: folt/a_tanuk.patch) | alap=%s | ts=2026-12-23\n' % alap
        + '\n'.join(['\t'.join(fej)] + ['\t'.join(r[o] for o in fej) for r in sorok]) + '\n')
    ir(os.path.join(ITT, 'lxx_csere_irhato.tsv'), szoveg)
    print('beadandó LXX-csere:', len(sorok))


if __name__ == '__main__':
    {'keszit': keszit, 'osszesit': osszesit, 'csere': csere}[sys.argv[1]](*sys.argv[2:])
