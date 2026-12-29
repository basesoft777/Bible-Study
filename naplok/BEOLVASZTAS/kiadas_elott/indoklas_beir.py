#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""indoklas_beir.py — az elutasított jelöltek indoklásának cseréje az `adat/jeloltek.tsv`-ben, kész listából (F241, a kiadás előtt).

    python naplok/BEOLVASZTAS/kiadas_elott/indoklas_beir.py LISTA.tsv [--ref "…"] [--frissites UT] [--ir]

A lista TAB-tagolt, fejléce `tetel, mai, uj`; a `tetel` = motívum-ID, szóköz, igehely (`HAMART-001 Jer 20:3`). A `mai` a teljes
`indoklas` mező, betűre; pontosan egy elutasított sorra kell illenie. Alapértelmezés a próba; bármely hibánál semmi nem íródik.
Csak az `indoklas` és a `dontes_ref` (a végére a `--ref` szövege) változik: a döntés, a kulcs és a többi mező nem.
Hiba: helyőrző (DT-F…, N-F…) vagy belső jel az új szövegben (az `ellenoriz.py` 29. szabálya), be nem sorolható ok (28. szabály).
Kiírja, ha az elutasítási ok címkéje változik (`adat/elutasitasi_okok.tsv`): az a lap összesítőjét is átírja, ezért döntést kér.
A `--frissites` fájlba az `adat/proza_forras.tsv` érintett állításai kerülnek: elolvasás után `proza_allitas.py --frissesseg-ir`."""
import argparse
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GYOKER = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
import olvasoi_kapu as K  # noqa: E402
import szerep_kizart as SZKZ  # noqa: E402

TABLA = os.path.join(GYOKER, 'adat', 'jeloltek.tsv')
FORRAS = os.path.join(GYOKER, 'adat', 'proza_forras.tsv')
REF = 'a szerkesztő, 2026-12-28: „Igen, nézessük át” (az indoklás szövege manual)'
HELYORZO = re.compile(r'\b(?:DT|N)-F\d')


def olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('lista')
    ap.add_argument('--ref', default=REF)
    ap.add_argument('--frissites', help='ide írja a próza-frissesség érintett sorait (id, allitas, forrasfajl, kulcs)')
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    nyers = olvas(TABLA)
    veg = '\r' if any(s.endswith('\r') for s in nyers) else ''
    fi = next(i for i, s in enumerate(nyers) if s.strip() and not s.startswith('#'))
    fej = nyers[fi].rstrip('\r').split('\t')
    o = {n: fej.index(n) for n in ('id', 'igehely', 'dontes', 'indoklas', 'dontes_ref')}
    lista = [s.rstrip('\r').split('\t') for s in olvas(a.lista) if s.strip() and not s.startswith('#')]
    hibak, valtozas, okv = [], {}, []
    if not lista or lista[0] != ['tetel', 'mai', 'uj']:
        raise SystemExit('HIBA: a lista fejléce nem `tetel, mai, uj`')
    if HELYORZO.search(a.ref):
        hibak.append('a --ref helyőrzőt hordoz: %s' % a.ref)
    for r in lista[1:]:
        if len(r) != 3 or not all(x.strip() for x in r) or r[1] == r[2]:
            hibak.append('hibás listasor: %s' % ' | '.join(r)[:160])
            continue
        tetel, mai, uj = r
        mid, _, hely = tetel.partition(' ')
        jo = [i for i, s in enumerate(nyers) if i > fi and s.strip() and not s.startswith('#')
              for m in [s.rstrip('\r').split('\t')]
              if len(m) == len(fej) and (m[o['id']], m[o['igehely']], m[o['dontes']], m[o['indoklas']]) == (mid, hely, 'elutasítva', mai)]
        if len(jo) != 1:
            hibak.append('%s: %d elutasított sorra illik (1 kell)' % (tetel, len(jo)))
            continue
        if jo[0] in valtozas:
            hibak.append('%s: kétszer szerepel a listában' % tetel)
            continue
        jelek = [nev for rx, nev in K.BELSO if rx.search(uj)] + (['helyőrző'] if HELYORZO.search(uj) else [])
        if jelek:
            hibak.append('%s: belső jel az új szövegben: %s' % (tetel, ', '.join(jelek)))
        minta = SZKZ.okok(mid, os.path.join(GYOKER, 'adat', 'elutasitasi_okok.tsv'))
        regi_ok, uj_ok = SZKZ.elutasitas_oka(mai, minta), SZKZ.elutasitas_oka(uj, minta)
        if not uj_ok:
            hibak.append('%s: az új szöveg oka nem sorolható be (elutasitasi_okok.tsv)' % tetel)
        elif regi_ok != uj_ok:
            okv.append('%s: %s → %s' % (tetel, regi_ok, uj_ok))
        m = nyers[jo[0]].rstrip('\r').split('\t')
        m[o['indoklas']] = uj
        m[o['dontes_ref']] = ' · '.join(x for x in (m[o['dontes_ref']], a.ref) if x)
        valtozas[jo[0]] = ('\t'.join(m) + (veg if nyers[jo[0]].endswith('\r') else ''), mid, hely)
    kulcsok = {'id=%s & igehely=%s' % (m, h) for _, m, h in valtozas.values()} | {'id=%s' % m for _, m, _h in valtozas.values()}
    erintett = [m[:4] for s in olvas(FORRAS) if not s.startswith('#') for m in [s.rstrip('\r').split('\t')]
                if len(m) > 4 and m[2] == 'adat/jeloltek.tsv' and m[3] in kulcsok]
    print('csere: %d | hiba: %d | okváltás: %d | érintett próza-állítás: %d' % (len(valtozas), len(hibak), len(okv), len(erintett)))
    for nev, x in (('HIBA', hibak), ('OKVÁLTÁS', okv), ('PRÓZA', ['%s | %s' % (e[3], e[1]) for e in erintett])):
        for s in x:
            print('  %s %s' % (nev, s))
    if hibak:
        print('semmi nem íródott')
        return 1
    if a.frissites:
        with open(a.frissites, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join('\t'.join(s) for s in [['id', 'allitas', 'forrasfajl', 'kulcs']] + erintett) + '\n')
    if not a.ir:
        print('próba: semmi nem íródott')
        return 0
    uj_sorok = [valtozas[i][0] if i in valtozas else s for i, s in enumerate(nyers)]
    elter = [i for i, (x, y) in enumerate(zip(nyers, uj_sorok)) if x != y]
    if len(uj_sorok) != len(nyers) or elter != sorted(valtozas):
        raise SystemExit('HIBA: a listán kívüli sor is változna; semmi nem íródott')
    with open(TABLA, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(uj_sorok))
    print('írva: %d sor' % len(elter))
    return 0


if __name__ == '__main__':
    sys.exit(main())
