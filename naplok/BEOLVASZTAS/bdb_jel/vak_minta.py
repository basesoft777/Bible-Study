"""vak_minta.py — vak minta csoportonként (rögzített mag): a feladatlapokon (`vak/feladat_*.tsv`) a két alak véletlen sorrendben áll,
a kulcs külön fájlban (`vak/kulcs_*.tsv`), tartalmi azonosítóval. Az ítélet: `vak/itelet_*.tsv` (azon, valasz, indok).

  python vak_minta.py           # feladat + kulcs (a listák mai állapotából)
  python vak_minta.py ertekel   # az ítéletek a kulccsal összevetve; ami nem illik a mai listára, név szerint"""
import collections
import hashlib
import os
import random
import re
import sys

from kozos import ITT, REPO, szotarak

VAK = os.path.join(ITT, 'vak')
KAR = {r['Igehely']: r for r in szotarak(REPO, 'konkordancia/Karoli_1908.tsv')}
KM = [k for k in next(iter(KAR.values())) if k != 'Igehely'][0]


def lista(nev):
    return szotarak(ITT, nev)


def azon(*x):
    return hashlib.sha1('|'.join(x).encode('utf-8')).hexdigest()[:10]


def ir(nev, fej, sorok):
    with open(os.path.join(VAK, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(fej) + '\n' + ''.join('\t'.join(s) + '\n' for s in sorok))


def vers_tetelek():
    en = {}
    for r in szotarak(REPO, 'adat/bdb_szakaszok.tsv'):
        en.setdefault(r['strong'], []).append(r)
    szak = {(r['strong'], r['sorszam']): r['szakasz_sorszam'] for r in szotarak(REPO, 'adat/bdb_vers_jelentes.tsv')}
    ki = []
    for r in lista('atvaltas_tabla.tsv'):
        regi = r['karoli_regi'] if r['karoli_regi'] != '—' else r['mt_vers']
        uj = r['karoli_uj']
        t = next((x['szoveg'] for x in en.get(r['strong'], []) if x['sorszam'] == szak[(r['strong'], r['sorszam'])]), '')
        j = t.find(re.sub('^, ', '', r['nyers']))
        ki.append((azon('v', r['strong'], r['sorszam'], r['mt_vers']), r, regi, uj, t[max(0, j - 170):j + 80] if j >= 0 else t[:250]))
    return ki


def fo():
    rnd = random.Random(237)
    os.makedirs(VAK, exist_ok=True)
    fel, kul = [], []
    csop = collections.defaultdict(list)
    for az, r, regi, uj, korny in vers_tetelek():
        if regi == uj:
            continue          # az azonos számú, eddig üres sor: nincs két vers, a lista `B` csoportja (a szám nem változik)
        t = (r['tahot_a_regi_versben'], r['tahot_az_uj_versben'])
        csop['olvasando' if t[1] == 'nem' else 'minta'].append((az, r, regi, uj, korny))
    for nev, l in sorted(csop.items()):
        for az, r, regi, uj, korny in l if nev == 'olvasando' else rnd.sample(l, min(50, len(l))):
            par = [regi, uj]
            rnd.shuffle(par)
            szoveg = [KAR[v][KM] if v in KAR else '(nincs ilyen vers a Károliban)' for v in par]
            fel.append([az, r['strong'], korny, r['nyers'], szoveg[0], szoveg[1]])
            kul.append([az, nev, 'A' if par[0] == uj else 'B', r['strong'], regi, uj])
    rnd.shuffle(fel)
    ir('feladat_vers.tsv', ['azon', 'strong', 'szotar_szovege', 'hivatkozas', 'A_vers', 'B_vers'], fel)
    ir('kulcs_vers.tsv', ['azon', 'csoport', 'helyes', 'strong', 'regi', 'uj'], kul)
    lem = {}
    for r in szotarak(REPO, 'konkordancia/Strong_szotar.tsv'):
        k = list(r.values())
        lem[k[0]] = k[1]
    fel, kul, csop = [], [], collections.defaultdict(list)
    for r in lista('jel_valtozasok.tsv'):
        if r['tabla'].endswith('bdb_szakaszok.tsv'):
            csop[r['csoport'][:2]].append(r)
    for nev, l in sorted(csop.items()):
        for r in rnd.sample(l, min(30, len(l))):
            st = re.search('strong=(H[^|]*)', r['kulcs']).group(1)
            i = r['kornyezet'].find(r['regi'], max(0, min(40, len(r['kornyezet']) - len(r['regi'])) - 40))
            j = 40 if r['kornyezet'][40:40 + len(r['regi'])] == r['regi'] else i
            uj = r['kornyezet'][:j] + r['uj'] + r['kornyezet'][j + len(r['regi']):]
            par = [r['kornyezet'], uj]
            rnd.shuffle(par)
            az = azon(r['csoport'], r['kulcs'], r['elofordulas'], r['regi'])
            fel.append([az, st, lem.get(st, ''), par[0], par[1]])
            kul.append([az, r['csoport'], 'A' if par[0] == uj else 'B', st, r['regi'], r['uj']])
    rnd.shuffle(fel)
    ir('feladat_jel.tsv', ['azon', 'strong', 'cimszo', 'A_alak', 'B_alak'], fel)
    ir('kulcs_jel.tsv', ['azon', 'csoport', 'helyes', 'strong', 'regi', 'uj'], kul)


def ertekel():
    for f in ('vers', 'jel'):
        kul = {r['azon']: r for r in szotarak(VAK, 'kulcs_%s.tsv' % f)}
        ite = {r['azon']: r for r in szotarak(VAK, 'itelet_%s.tsv' % f)}
        c = collections.defaultdict(collections.Counter)
        for az, k in kul.items():
            v = ite.get(az, {}).get('valasz', 'hiányzik')
            c[k['csoport']]['jó' if v == k['helyes'] else 'rossz' if v in 'AB' else v] += 1
            if v != k['helyes']:
                print('#', f, az, k['csoport'][:28], k['strong'], k['regi'], '→', k['uj'], '| válasz:', v, '| helyes:', k['helyes'], '|',
                      ite.get(az, {}).get('indok', ''))
        for az in sorted(set(ite) - set(kul)):
            print('# %s: az ítélet nem illik a mai listára: %s' % (f, az))
        for nev in sorted(c):
            print(f, nev, dict(c[nev]))


if __name__ == '__main__':
    ertekel() if sys.argv[1:] == ['ertekel'] else fo()
