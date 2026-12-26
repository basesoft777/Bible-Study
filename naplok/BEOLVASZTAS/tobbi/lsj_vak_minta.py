"""KI23.3 — vak minta az LSJ-cserékhez (D62 4.; EJSZAKAI_KOZOS 14.: a régi alak külön kérdés).

Tételenként a szó (TBESG-lemma, szófajkód, rövid jelentés) és két szöveg, véletlen sorrendben. Az ítélő nem tudja, melyik a csere.
  * csoport `gepi` (60 véletlen), `gepi_homograf` (a két szócikkből álló, a 60-ban nem szereplő sorok), `kezi` (mind a 33),
    `dontes_pontos` (mind az 54), `dontes_szulo` (mind a 24): az egyik szöveg az írandó Perseus-szöveg (a szülő-jelzés nélkül), a másik a
    régi cella; ha a régi cella a modul sablonmondata (felismerhető volna), helyette csali: betűrendben közeli másik szó szócikke;
  * `ep_kezi` (17 ép sor, amelyet csak a laza kulcs talál) és `ep_elteres` (az ép anyag minden olyan sora, ahol a gépi módszer 0,95-ön nem
    „ugyanaz”): az egyik a módszer Perseus-szövege, a másik a modul szövege.
Szócikkenként az első 420 karakter látszik. Mag: 2303.

  python lsj_vak_minta.py keszit PERSEUS_MAPPA CEL_MAPPA     # tetelek_1..3.txt + kulcs.tsv
  python lsj_vak_minta.py osszesit KULCS ITELET [ITELET ...] KI   # az ítéletek összevetése a kulccsal, a KI tábla írása
"""
import collections
import os
import random
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
import lsj_forras_javit as J  # noqa: E402

ITELETEK = ('sajat', 'szulo', 'vegyes', 'mas', 'nem_dont')


def tabla(nev):
    fej, ki = None, []
    with open(os.path.join(ITT, nev), encoding='utf-8') as f:
        for s in f.read().split('\n'):
            if not s or s.startswith('#'):
                continue
            p = s.split('\t')
            if fej is None:
                fej = p
            else:
                ki.append(dict(zip(fej, p)))
    return ki


def rovid(reszek):
    r = [x[:420] + (' […]' if len(x) > 420 else '') for x in reszek]
    return r[0] if len(r) == 1 else ' '.join('(%d. szócikk) %s' % (i + 1, x) for i, x in enumerate(r))


def keszit(perseus_mappa, cel):
    rnd = random.Random(2303)
    per = J.perseus_beolvas(perseus_mappa)
    idx = {e['file'].replace('grc.lsj.perseus-', '').replace('.xml', '') + '#' + e['id']: e['text'] for e in per}
    nyers = J.nyers_tabla(os.path.join(GY, J.NYERS))
    jav = J.betolt(os.path.join(GY, J.TABLA))
    szo = {}
    with open(os.path.join(GY, J.TBESG), encoding='utf-8-sig') as f:
        for s in f.read().split('\n'):
            p = s.split('\t')
            if len(p) > 6 and p[0][:1] == 'G' and p[0][1:5].isdigit():
                szo.setdefault(p[0][:5], (p[3].strip(), p[5].strip(), p[6].strip()))
    kis = {r['strong']: r for r in tabla('lsj_kiserolap.tsv')}
    mer = tabla('lsj_meres.tsv')
    jo = [r for r in mer if r['itelet_095'] == 'teljes']
    csoport = collections.defaultdict(list)
    for s, r in sorted(kis.items()):
        csoport[{'gepi_lemma_egyezes': 'gepi', 'kezi_lemma_valtozat': 'kezi'}.get(r['modszer'], r['modszer'])].append(s)
    gepi60 = sorted(rnd.sample(csoport['gepi'], 60))
    csoport['gepi_homograf'] = [s for s in csoport['gepi'] if int(kis[s]['homografok_szama']) > 1 and s not in gepi60]
    csoport['gepi'] = gepi60
    ugy = ('teljes', 'modul_csonkolt', 'modul_hosszabb')
    laza = [r for r in mer if r['modszer'] not in ('gepi_lemma_egyezes', 'nincs_talalat') and r['perseus_azonosito']]
    csoport['ep_kezi'] = sorted(r['strong'] for r in rnd.sample(laza, 17))
    csoport['ep_elteres'] = sorted(r['strong'] for r in mer if r['modszer'] == 'gepi_lemma_egyezes' and r['itelet_095'] not in ugy
                                   and r['itelet_095'] not in ('-', ''))
    merd = {r['strong']: r for r in mer}
    tetelek = []
    for cs in sorted(csoport):
        for s in csoport[cs]:
            azon = (kis[s] if s in kis else merd[s])['perseus_azonosito'].split(';')
            p = [idx[a] for a in azon]
            if s in kis:
                assert ' '.join(p) == jav[s]['szoveg'], s
            if s in kis and kis[s]['regi_proba_eredmeny'] == 'hibas':
                poz = sorted(jo, key=lambda r: (abs(int(r['strong'][1:]) - int(s[1:])), r['strong']))[:6]
                poz = [r for r in poz if r['tbesg_lemma'] != szo[s][0]]
                m, fajta = nyers[rnd.choice(poz)['strong']], 'csali'
            else:
                m, fajta = nyers[s], 'modul'
            tetelek.append((cs, s, rovid(p), rovid([m]), fajta))
    rnd.shuffle(tetelek)
    os.makedirs(cel, exist_ok=True)
    kulcs, ki = [], [[], [], []]
    for i, (cs, s, p, m, fajta) in enumerate(tetelek):
        az = 'T%03d' % (i + 1)
        ford = rnd.random() < 0.5
        a, b = (m, p) if ford else (p, m)
        kulcs.append((az, cs, s, 'B' if ford else 'A', fajta))
        ki[i % 3].append('### %s\nszó: %s · %s · %s\nA: %s\nB: %s\n' % ((az,) + szo[s] + (a, b)))
    for n, r in enumerate(ki):
        with open(os.path.join(cel, 'tetelek_%d.txt' % (n + 1)), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(r))
    with open(os.path.join(cel, 'kulcs.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join('\t'.join(k) for k in [('tetel', 'csoport', 'strong', 'perseus_oldal', 'masik_fajta')] + kulcs) + '\n')
    print(len(tetelek), dict(collections.Counter(t[0] for t in tetelek)), collections.Counter(t[4] for t in tetelek))


def osszesit(kulcs_ut, itelet_utak, ki_ut):
    k = [s.split('\t') for s in open(kulcs_ut, encoding='utf-8').read().split('\n') if s][1:]
    it = {}
    for u in itelet_utak:
        for s in open(u, encoding='utf-8').read().split('\n'):
            p = s.split('\t')
            if len(p) >= 3 and p[0][:1] == 'T' and p[0][1:].isdigit():
                assert p[1] in ITELETEK and p[2] in ITELETEK and p[0] not in it, s
                it[p[0]] = (p[1], p[2], p[3] if len(p) > 3 else '')
    assert set(it) == {r[0] for r in k}, 'hiányzó vagy idegen tétel: %s' % sorted(set(it) ^ {r[0] for r in k})[:5]
    ossz, sorok = collections.Counter(), []
    for az, cs, s, oldal, fajta in k:
        a, b, m = it[az]
        p, mas = (a, b) if oldal == 'A' else (b, a)
        ossz[(cs, 'perseus', p)] += 1
        ossz[(cs, fajta, mas)] += 1
        sorok.append((az, cs, s, p, fajta, mas, m))
    szoveg = ('# GENERÁLT: lsj_vak_minta.py osszesit | scope=az LSJ-cserék vak mintája (mag 2303) | forras=független ítélők (Opus) ítéletei, manual | ts=2026-12-23\n'
              + '\n'.join('\t'.join(x) for x in [('tetel', 'csoport', 'strong', 'perseus_itelet', 'masik_fajta', 'masik_itelet', 'megjegyzes')]
                          + sorted(sorok, key=lambda r: (r[1], r[2]))) + '\n')
    with open(ki_ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
    for x, n in sorted(ossz.items()):
        print(n, *x)


if __name__ == '__main__':
    if sys.argv[1] == 'keszit':
        keszit(sys.argv[2], sys.argv[3])
    else:
        osszesit(sys.argv[2], sys.argv[3:-1], sys.argv[-1])
