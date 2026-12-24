#!/usr/bin/env python
"""241 KI23.4: a versszám-lista vak olvasásának feladat- és kulcsfájljai (adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/vak_versszam.py [--ellenoriz]

Sorok: minden zsoltáron kívüli listasor, és azok a zsoltársorok, amelyekről nem szóegyezés döntött (könyvszabály, egyetlen
jelölt, link nélkül maradó). A `vak/versszam_feladat_1..3.tsv`-ben csak a címszó, a mai hivatkozás és a Thayer angol és
magyar szövege áll; a csoport és a gépi válasz a `vak/versszam_kulcs.tsv`-ben. A kulcs a javítás ELŐTTI listából készült
(`GEPI_ALAP` commit), ezért a lista javítása nem változtatja meg.
"""
import collections
import os
import random
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import osz_szamozas as O  # noqa: E402

GEPI_ALAP = '4b9bc5cd2'
MAG = 20261223
RESZ = 3
SZKRIPT = 'naplok/BEOLVASZTAS/thayer/vak_versszam.py'


def gepi_lista():
    t = subprocess.run(['git', '-C', O.GY, 'show', GEPI_ALAP + ':naplok/BEOLVASZTAS/thayer/osz_szamozas_atvaltas.tsv'],
                       capture_output=True, check=True).stdout.decode('utf-8')
    s = [x.split('\t') for x in t.split('\n') if x and not x.startswith('#')]
    return [dict(zip(s[0], r)) for r in s[1:]]


def csoport(r):
    a = r['alap'].split('(')[0]
    if r['csoport'] == 'egyeb_konyv':
        return {'atvaltas': 'egyeb_atvaltas', 'nincs_link': 'egyeb_ketes', 'valtozatlan': 'egyeb_valtozatlan'}[r['teendo']]
    if r['teendo'] == 'nincs_link':
        return 'zsoltar_ketes'
    return {'konyv_szabaly': 'zsoltar_konyvszabaly', 'egyetlen_karoli_jelolt': 'zsoltar_egyetlen_jelolt'}.get(a, '')


def ablak(t, a, b):
    s = ('…' if a > 260 else '') + t[max(0, a - 260):a] + '⟦' + t[a:b] + '⟧' + t[b:b + 140] + ('…' if b + 140 < len(t) else '')
    return re.sub(r'\s+', ' ', s)


def helyek(en, hu):
    """{(nyelv, strong, sorszam): (kezdet, vég)}: ugyanaz a sorfogyasztás, mint az `osz_szamozas.meres`-ben."""
    ki = {}
    cs = collections.defaultdict(list)
    for r in O.tabla('adat/thayer_vers_jelentes.tsv'):
        cs[(r['strong'], r['szakasz'])].append(r)
    for nyelv, forr in (('en', en), ('hu', hu)):
        for (strong, sz), sorok in cs.items():
            s = forr.get((strong, sz))
            if s is None:
                continue
            tk, haszn = O.tokenek(s), set()
            for r in sorok:
                n = (int(r['fejezet']), int(r['vers']))
                i = next((i for i, t in enumerate(tk) if i not in haszn and t[:2] == n), None)
                if i is not None:
                    haszn.add(i)
                    ki[(nyelv, strong, r['sorszam'])] = tk[i][2:4]
                else:
                    m = re.search(r'\b%d\s*\(\d+\)\s*:\s*%d\b' % n, s)
                    if m:
                        ki[(nyelv, strong, r['sorszam'])] = m.span()
    return ki


def kimenetek():
    import blokkok
    O.konyvek_be()
    O.TH_REF, O.TH_FOLYT = blokkok._TH_REF, blokkok._TH_FOLYT
    en, cim = {}, {}
    for r in O.tabla('adat/thayer_szakaszok.tsv'):
        en[(r['strong'], r['sorszam'])] = r['szoveg']
        if r['utvonal'] == 'cim':
            cim[r['strong']] = re.sub(r'\s+', ' ', r['szoveg'])[:70]
    hu = {(r['strong'], r['jelentes_szam'][2:]): r['forditas_hu'] for r in O.tabla('adat/forditasok.tsv')
          if r['szotar'] == 'Thayer' and r['forditas_hu'] and r.get('allapot') != 'elavult'
          and re.match(r'^sz\d+$', r['jelentes_szam'])}
    H = helyek(en, hu)
    sorok = [r for r in gepi_lista() if csoport(r)]
    szocikk = sorted({r['strong'] for r in sorok})
    random.Random(MAG).shuffle(szocikk)                     # egy szócikk sorai együtt maradnak, a csoport nem látszik
    rang = {s: i for i, s in enumerate(szocikk)}
    sorok.sort(key=lambda r: (rang[r['strong']], int(r['sorkulcs'].split(':')[1])))
    fej = ['sorszam', 'strong', 'cimszo', 'mai_hivatkozas', 'angol', 'magyar']
    fe, ku, jel_nelkul = [], [], 0
    for i, r in enumerate(sorok, 1):
        k = (r['strong'], r['sorkulcs'].split(':')[1])
        p = []
        for nyelv, forr in (('en', en), ('hu', hu)):
            t = forr.get((r['strong'], r['szakasz']), '')
            h = H.get((nyelv,) + k)
            if t and not h:
                jel_nelkul += 1
            p.append(ablak(t, *h) if h else re.sub(r'\s+', ' ', t)[:700])
        fe.append([str(i), r['strong'], cim.get(r['strong'], ''), r['thayer_szam']] + p)
        ku.append([str(i), r['sorkulcs'], csoport(r), r['thayer_szam'], r['mai'], r['teendo'], r['uj'], r['alap']])
    fl = '# GENERÁLT: %s — kézzel nem szerkesztendő' % SZKRIPT
    hossz = -(-len(fe) // RESZ)
    kim = {}
    for j in range(RESZ):
        kim['vak/versszam_feladat_%d.tsv' % (j + 1)] = [[fl]] + [fej] + fe[j * hossz:(j + 1) * hossz]
    kim['vak/versszam_kulcs.tsv'] = [[fl], ['sorszam', 'sorkulcs', 'csoport', 'thayer_szam', 'mai', 'gepi_teendo', 'gepi_uj',
                                           'gepi_alap']] + ku
    print('sor: %d | %s | jel nélküli szöveg: %d' % (len(ku), dict(collections.Counter(x[2] for x in ku)), jel_nelkul))
    return {k: '\n'.join('\t'.join(x) for x in v) + '\n' for k, v in kim.items()}


def main():
    rossz = 0
    for ut, t in kimenetek().items():
        p = os.path.join(ITT, ut)
        if '--ellenoriz' in sys.argv:
            jo = os.path.exists(p) and open(p, encoding='utf-8', newline='').read() == t
            print('egyezik' if jo else 'ELTÉR', ut)
            rossz += not jo
        else:
            with open(p, 'w', encoding='utf-8', newline='') as f:
                f.write(t)
    return int(bool(rossz))


if __name__ == '__main__':
    sys.exit(main())
