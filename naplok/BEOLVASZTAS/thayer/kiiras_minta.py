#!/usr/bin/env python
"""241 KI23.4: minta a kiírás alakjához, a döntések szerint (adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/kiiras_minta.py [--ellenoriz]

A lista zsoltáron kívüli `atvaltas` soraiból (a gépi, 143-as csoport és az újak külön jelölve): `harom_azonos`: a héber, a
görög és az angol szám ugyanaz, csak a Károlié más; `karoli_mar_ott`: a Károli-szám ugyanabban a szócikkben önálló
hivatkozásként már áll. Kimenet: `kiiras_minta.tsv`.
A minta (`harom_azonos`, a szerkesztő, 2026-12-23: „Mehet”): „Préd 9:3 (a Thayernél: 9:1)”. B minta (`karoli_mar_ott`, kapitányi
döntés, 2026-12-23): a hely egyszer áll, a Károli-szám elöl; a Thayer saját második száma a cikkben nem ismétlődik. A `MONDAT`
a teljes mondatrészt adja a mai szövegből; a `{sorkulcs}` helyére a sor alakja kerül. Ahol a kettőzés nem szüntethető meg
tisztán, a sor `nyitott` (`NYITOTT`). A szótár szövege nem változik.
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
MONDAT = [
    ('Jóel 3:19 (Jóel 3:24)', '{G1342:51}'),
    ('Hós 14:1 (Hós 13:16)', '{G1474:6}'),
    ('Jóel 2:28, Jóel 2:29 nyomán (Jóel 3:1,2>)', '{G1632:32}, {G1632:33} nyomán'),
    ('2Móz 38:7 (2Móz 37:6)', '{G2435:5}'),
    ('1Kir 20:10, 1Kir 20:13 (1Kir 21:10,13>)', '{G2649:4}, {G2649:5}'),
    ('Jer 51:3,8> (Jer 44:3,8>)', '{G3893:4}, {G3893:5}'),
    ('Jer 33:9, Jer 33:11, Jer 33:20; Jer 26:9, Jer 26:11, Jer 26:20', '{G4395:10}, {G4395:11}, {G4395:12}'),
    ('2Móz 36:17 (2Móz 39:10)', '{G4556:2}'),
    ('Jer 41:8, Jer 41:15 (Jer 34:8,15>)', '{G4931:11}, {G4931:12}'),
    ('2Móz 36:30 (2Móz 39:22)', '{G5307:2}'),
    ('2Móz 36:35 (2Móz 39:27', '{G5307:4}'),              # a Thayer zárójele nincs bezárva
    ('Jer 48:7, Jer 48:9 (Jer 41:7,9>)', '{G5421:3}, {G5421:4}'),
    ('2Móz 36:20 (2Móz 39:13)', '{G5555:3}'),
    ('Jer 33:8, Jer 33:11, Jer 33:16 (Jer 26:8,11,16>)', '{G5578:13}, {G5578:14}, {G5578:15}'),
    ('Jer 36:1, Jer 36:8 (Jer 29:1,8>', '{G5578:20}, {G5578:21}'),      # a Thayer zárójele nincs bezárva
]
NYITOTT = {'G3886:9': ('Jer 27:15, 27:43 (Jer 50:15,43>)',
                       'a „27:43” nem önálló sor a táblában, ezért a párja (50:43) nem írható össze vele')}


def mondatresz(sorkulcs, szoveg, alak):
    """(állapot, mai mondatrész, új mondatrész vagy ok) egy B mintás sorhoz."""
    if sorkulcs in NYITOTT:
        regi, ok = NYITOTT[sorkulcs]
        assert szoveg.count(regi) == 1, sorkulcs
        return ['nyitott', regi, ok]
    (regi, uj), = [m for m in MONDAT if '{%s}' % sorkulcs in m[1]]
    assert szoveg.count(regi) == 1, sorkulcs
    return ['egyszer', regi, re.sub(r'\{(G\d+:\d+)\}', lambda m: alak[m.group(1)], uj)]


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
    ki, alakok = [], {r['sorkulcs']: r['cikk_alak'] for r in L}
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
                   re.sub(r'\s+', ' ', t[max(0, h[0] - 60):h[1] + 60]) if h else '']
                  + (mondatresz(r['sorkulcs'], t, alakok) if ott else ['a_thayernel', '', '']))
        assert ott or r['cikk_alak'].endswith(' (a Thayernél: %s)' % O.szam(n)), r['sorkulcs']
    fej = ['sorkulcs', 'a_143_kozott', 'harom_azonos', 'karoli_mar_ott', 'ugyanabban_a_szakaszban', 'thayer_szam', 'karoli',
           'dontott_alak', 'magyar_reszlet', 'minta', 'mondatresz_ma', 'mondatresz_uj']
    felhasznalt = {k for _, u in MONDAT for k in re.findall(r'G\d+:\d+', u)} | set(NYITOTT)
    assert felhasznalt == {x[0] for x in ki if x[3]}, felhasznalt ^ {x[0] for x in ki if x[3]}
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
