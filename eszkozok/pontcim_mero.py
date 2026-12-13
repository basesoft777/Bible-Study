#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pontcim_mero.py -- F241-D20, `pontcim` ok: a BDB-szakaszglossza szabályváltozásának mérése a teljes táblán.

A B17 (jelentés nélküli pontcím) javítása a generátor glosszaszabályában (`kartya_lap._szakasz_glossza`) történik. Ez a
mérő a szabály kimenetét a TELJES `adat/bdb_szakasz_hu.tsv` minden jelölhető során (illesztett, nem üres, nem cím/fej,
kézi címke nélkül) összeveti
  (1) a pontcím-ítélettáblával (`adat/pontcim_itelet.tsv`): a `hiba` ítéletű sornak glosszát kell kapnia (az ítélet
      indoklásának „glossza: X” része az arany), a nem-hiba ítéletű sornak (`alak_szerkezeti`, `kontextusfuggo`,
      `nem_eldontheto`) nem;
  (2) egy alapállapot-pillanatképpel (`--alap`): az ítélettáblán kívüli sor glosszája nem változhat némán;
  (3) a lapgen részlet-kapujával (`kartya_lap.reszletek`): a glossza a forrás szó szerinti részlete legyen.

Futtatás (a repó gyökeréből):
    python eszkozok/pontcim_mero.py --pillanatkep <ki.tsv>        # alapállapot mentése
    python eszkozok/pontcim_mero.py --alap <alap.tsv> [--reszlet]  # mérés az alaphoz képest
"""
import argparse
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESZKOZOK = os.path.join(GYOKER, 'eszkozok')
ADAT = os.path.join(GYOKER, 'adat')
sys.path.insert(0, ESZKOZOK)


def tsv(ut):
    with open(ut, encoding='utf-8') as f:
        return [s.rstrip('\n').split('\t') for s in f if not s.startswith('#')]


def jelolheto_sorok(csak_illeszkedik=False):
    """[(strong, sorszam, jel, hu, (bdb_id, utvonal))]: a lapgen B18-ja minden kategóriát olvas (`gerinc.b18_bdb_szakasz_hu`), ezért alapból
    minden nem üres, nem cím/fej, kézi címke nélküli sor; `csak_illeszkedik`: a `pontcim_jeloltek` előszűrője (a
    független ellenőr S1-lelete, F241-D20: a csak illesztett sorokra szűkített mérés 468 lapi változást nem látott)."""
    cimke = {(s[1], s[3]) for s in tsv(os.path.join(ADAT, 'szotar_szakasz_cimke.tsv'))[1:] if len(s) > 3 and s[0] == 'BDB'}
    sorok = tsv(os.path.join(ADAT, 'bdb_szakasz_hu.tsv'))
    i = {k: n for n, k in enumerate(sorok[0])}
    ki = []
    for s in sorok[1:]:
        if len(s) <= i['szoveg_hu'] or (csak_illeszkedik and s[i['kategoria']] != 'illeszkedik') or not s[i['szoveg_hu']].strip():
            continue
        ut = s[i['utvonal']]
        if ut.startswith(('cim', 'fej')) or (s[i['strong']], ut) in cimke:
            continue
        ki.append((s[i['strong']], s[i['sorszam']], s[i['jel']], s[i['szoveg_hu']], (s[i['bdb_id']], ut)))
    return ki


def itelet():
    """{(strong, sorszam): (itelet, arany_glossza)}"""
    ki = {}
    for s in tsv(os.path.join(ADAT, 'pontcim_itelet.tsv'))[1:]:
        if len(s) < 7:
            continue
        m = re.search(r'glossza:\s*(.*?);\s', s[6] + ' ')
        ki[(s[0], s[1])] = (s[5], m.group(1).strip() if m else '')
    return ki


def norm(g):
    return re.sub(r'\s+', ' ', (g or '').lower()).strip(' ,;:.')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pillanatkep')
    ap.add_argument('--alap')
    ap.add_argument('--reszlet', action='store_true', help='soronkénti lista')
    ap.add_argument('--csak-illeszkedik', action='store_true', help='csak a B17-jelölhető (illesztett) sorok')
    a = ap.parse_args()
    from lapgen.bemenet import kartya_lap as KL
    sorok = jelolheto_sorok(a.csak_illeszkedik)
    import inspect
    kk_param = 'kk' in inspect.signature(KL._szakasz_glossza).parameters   # a régi (main) generátoron nincs kk
    ki = {(st, sz): (KL._szakasz_glossza(j, None, hu, False, *((kk,) if kk_param else ())) or '')
          for st, sz, j, hu, kk in sorok}
    if a.pillanatkep:
        with open(a.pillanatkep, 'w', encoding='utf-8', newline='\n') as f:
            f.write('strong\tsorszam\tglossza\n')
            for (st, sz), g in ki.items():
                f.write('\t'.join((st, sz, g)) + '\n')
        print('pillanatkép: %d sor' % len(ki))
        return
    alap = {}
    if a.alap:
        alap = {(s[0], s[1]): (s[2] if len(s) > 2 else '') for s in tsv(a.alap)[1:]}
    it = itelet()
    hu = {(st, sz): h for st, sz, j, h, _kk in sorok}
    db = dict(hiba_ures=0, hiba_pontos=0, hiba_resz=0, hiba_elter=0, hiba_arany_nelkul=0, forditott=0, kivul_valtozott=0,
              belul_valtozott=0, nem_reszlet=0, uj_glossza=0, eltunt_glossza=0, kiesett_alapbol=0, uj_kulcs=0)
    sorlista = []
    # a mérés kulcskészlete az alap és a mai kulcsok uniója: az alapból kieső sor glosszavesztése is látszik (külső bírálat 9.)
    for k in sorted(set(alap) - set(ki)):
        db['kiesett_alapbol'] += 1
        sorlista.append(('KIESETT_ALAPBOL', k, '', alap[k]))
    if alap:
        for k in sorted(set(ki) - set(alap)):
            db['uj_kulcs'] += 1
            sorlista.append(('UJ_KULCS', k, ki[k], ''))
    for k, g in ki.items():
        if g and not KL.reszletek(g[:-1] if g.endswith('…') else g, hu[k]):
            db['nem_reszlet'] += 1
            sorlista.append(('NEM_RESZLET', k, g, ''))
        regi = alap.get(k)
        if regi is not None and regi != g:
            if not regi:
                db['uj_glossza'] += 1
            elif not g:
                db['eltunt_glossza'] += 1
            elif k not in it:
                db['kivul_valtozott'] += 1
        t = it.get(k)
        if t is None:
            if regi is not None and regi != g:
                sorlista.append(('KIVUL_VALTOZOTT', k, g, regi))
            continue
        ite, arany = t
        # az ítélettáblán belüli sor változása az alaphoz képest is listázódik (az arany-egyezés a romlást nem mutatja:
        # külső bírálat 1. és 8.)
        if regi is not None and regi != g:
            db['belul_valtozott'] += 1
            sorlista.append(('BELUL_VALTOZOTT:' + ite, k, g, regi))
        if ite == 'hiba':
            if not g:
                db['hiba_ures'] += 1
                sorlista.append(('HIBA_URES', k, '', arany))
            elif not norm(arany):
                db['hiba_arany_nelkul'] += 1           # az üres arany nem adhat részleges egyezést (külső bírálat 10.)
                sorlista.append(('HIBA_ARANY_NELKUL', k, g, ''))
            elif norm(g) == norm(arany):
                db['hiba_pontos'] += 1
            elif norm(g) in norm(arany) or norm(arany) in norm(g):
                db['hiba_resz'] += 1
                sorlista.append(('HIBA_RESZ', k, g, arany))
            else:
                db['hiba_elter'] += 1
                sorlista.append(('HIBA_ELTER', k, g, arany))
        elif g:
            db['forditott'] += 1
            sorlista.append(('FORDITOTT:' + ite, k, g, ''))
    print('; '.join('%s=%d' % kv for kv in db.items()))
    if a.reszlet:
        for tip, k, g, arany in sorted(sorlista):
            print('%s\t%s|%s\t%r\t%r' % (tip, k[0], k[1], g, arany))


if __name__ == '__main__':
    main()
