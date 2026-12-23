#!/usr/bin/env python
"""241 KI23.4: minta a kiírás alakjához (döntés előtt; adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/kiiras_minta.py [--ellenoriz]

A lista zsoltáron kívüli `atvaltas` soraiból (a gépi, 143-as csoport és az újak külön jelölve): `harom_azonos`: a héber, a
görög és az angol szám ugyanaz, csak a Károlié más; `karoli_mar_ott`: a Károli-szám ugyanabban a szócikkben önálló
hivatkozásként már áll. Kimenet: `kiiras_minta.tsv`.
"""
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import osz_szamozas as O  # noqa: E402
import vak_versszam as VV  # noqa: E402

KI = os.path.join(ITT, 'kiiras_minta.tsv')


def main():
    with open(O.KI_A, encoding='utf-8', newline='') as f:
        s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    L = [dict(zip(s[0], r)) for r in s[1:]]
    VV.kimenetek()                                            # betölti a könyvtáblát és az olvasó mintáit
    M = O.Modell()
    alap = {r['sorkulcs'] for r in VV.gepi_lista() if VV.csoport(r) == 'egyeb_atvaltas'}
    szakasz, szocikk = {}, {}
    for r in O.tabla('adat/thayer_vers_jelentes.tsv'):
        k = r['strong'] + ':' + r['sorszam']
        szocikk.setdefault((r['strong'], '%s %s:%s' % (r['konyv'], r['fejezet'], r['vers'])), []).append(k)
        szakasz[k] = r['szakasz']
    hu = {(r['strong'], r['jelentes_szam'][2:]): r['forditas_hu'] for r in O.tabla('adat/forditasok.tsv')
          if r['szotar'] == 'Thayer' and r['forditas_hu'] and r.get('allapot') != 'elavult'
          and re.match(r'^sz\d+$', r['jelentes_szam'])}
    H = VV.helyek({}, hu)
    ki = []
    for r in L:
        if r['csoport'] != 'egyeb_konyv' or r['teendo'] != 'atvaltas':
            continue
        kh, n = O.kv3(r['uj']), O.kv3(r['thayer_szam'])[1:]
        z = M.szamok(kh)
        harom = all(z[x] and n in z[x] for x in ('heber', 'lxx', 'angol'))
        ott = [k for k in szocikk.get((r['strong'], r['uj']), []) if k != r['sorkulcs']]
        if not harom and not ott:
            continue
        t, h = hu.get((r['strong'], r['szakasz']), ''), H.get(('hu',) + tuple(r['sorkulcs'].split(':')))
        ki.append([r['sorkulcs'], 'igen' if r['sorkulcs'] in alap else 'uj', 'igen' if harom else '', ';'.join(ott),
                   'igen' if any(szakasz[k] == r['szakasz'] for k in ott) else '', r['thayer_szam'], r['uj'], r['cikk_alak'],
                   re.sub(r'\s+', ' ', t[max(0, h[0] - 60):h[1] + 60]) if h else ''])
    fej = ['sorkulcs', 'a_143_kozott', 'harom_azonos', 'karoli_mar_ott', 'ugyanabban_a_szakaszban', 'thayer_szam', 'karoli',
           'mai_terv_szerinti_alak', 'magyar_reszlet']
    t = '\n'.join(['# GENERÁLT: naplok/BEOLVASZTAS/thayer/kiiras_minta.py — kézzel nem szerkesztendő', '\t'.join(fej)]
                  + ['\t'.join(x) for x in ki]) + '\n'
    for a in ('igen', 'uj'):
        print('a 143 között: %s | harom_azonos %d | karoli_mar_ott %d | ebből ugyanabban a szakaszban %d | mindkettő %d' % (
            a, sum(x[1] == a and x[2] != '' for x in ki), sum(x[1] == a and x[3] != '' for x in ki),
            sum(x[1] == a and x[4] != '' for x in ki), sum(x[1] == a and x[2] != '' and x[3] != '' for x in ki)))
    if '--ellenoriz' in sys.argv:
        with open(KI, encoding='utf-8', newline='') as f:
            jo = f.read() == t
        print('egyezik' if jo else 'ELTÉR')
        return int(not jo)
    with open(KI, 'w', encoding='utf-8', newline='') as f:
        f.write(t)
    return 0


if __name__ == '__main__':
    sys.exit(main())
