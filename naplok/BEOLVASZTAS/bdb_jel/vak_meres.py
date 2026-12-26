"""vak_meres.py — a vak lapok kiértékelése és a mérési napló (`MERES.md`), a kódágtól függetlenül.

  python vak_meres.py --ertekel       # a 6–7. lap válaszai -> vak/eredmeny_jel4.tsv (utána: jelek.py)
  python vak_meres.py                 # a jelek.py listáiból: MERES.md, pótlás_kell.tsv
A (csoport, nyelv) aránya: helyes / (helyes + vakon nem igazolt); csak a mai jelöltek számítanak (az X11/X13-mal kizárt nem)."""
import argparse
import collections
import datetime
import os
import re
import shutil
import sys

import vak_iteletek as VI
from kozos import ITT, ir, szotarak

VAK, KI = os.path.join(ITT, 'vak'), os.path.expanduser('~/.pardes/ki23_5/vak7')
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--ertekel', action='store_true')
a = p.parse_args()
EN = 'adat/bdb_szakaszok.tsv'


def ertekel():
    K = szotarak(VAK, 'kulcs_jel4.tsv')
    A = {}
    for lap in sorted({k['lap'] for k in K}):
        n = lap[3:]
        hova = os.path.join(VAK, 'valasz_j%s.tsv' % n)
        if not os.path.exists(hova):
            shutil.copyfile(os.path.join(KI, 'valasz_%s.tsv' % n), hova)
        A.update({r['azon']: r for r in szotarak(VAK, 'valasz_j%s.tsv' % n)})
    if set(A) != {k['azon'] for k in K}:
        sys.exit('HIBA: a válaszok és a kulcs azonosítói eltérnek')
    fej = ['azon', 'csoport', 'nyelv', 'kontroll', 'helyes', 'valasz', 'egyezik', 'kulcs', 'elofordulas', 'regi', 'uj', 'kornyezet']
    jo = collections.Counter()
    with open(os.path.join(VAK, 'eredmeny_jel4.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(fej) + '\n')
        for k in K:
            v = A[k['azon']]['valasz']
            e = 'igen' if v == k['helyes'] else 'nem'
            jo[(k['kontroll'], e)] += 1
            f.write('\t'.join([k['azon'], k['csoport'], k['nyelv'], k['kontroll'], k['helyes'], v, e, k['kulcs'], k['elofordulas'],
                               k['regi'], k['uj'], k['kornyezet']]) + '\n')
    print('lap6–7: új %d/%d, kontroll %d/%d' % (jo[('nem', 'igen')], jo[('nem', 'igen')] + jo[('nem', 'nem')],
                                               jo[('igen', 'igen')], jo[('igen', 'igen')] + jo[('igen', 'nem')]))


def meres():
    V = VI.iteletek()
    helyes, hibas, osszes = collections.Counter(), collections.Counter(), collections.Counter()
    nyelv = lambda t: 'angol' if t == EN else 'magyar'  # noqa: E731
    for r in szotarak(ITT, 'jel_valtozasok.tsv'):
        if r['csoport'] not in ('G0', 'G1', 'G2', 'G3', 'JAHVE'):
            continue
        g = (r['csoport'], nyelv(r['tabla']))
        osszes[g] += 1
        it = V.get((r['kulcs'], r['elofordulas'], r['regi'], r['uj']))
        helyes[g] += bool(it and it[1] == r['kornyezet'] and it[0])
    rossz_sorok = []
    for r in szotarak(ITT, 'jel_nyitott.tsv'):
        m = re.match(r'X12: vakon nem igazolt \((\w+)\)', r['csoport'])
        if m:
            g = (m.group(1), nyelv(r['tabla']))
            hibas[g] += 1
            osszes[g] += 1
            rossz_sorok.append([m.group(1), nyelv(r['tabla']), r['kulcs'], r['elofordulas'], r['regi'], r['uj'], r['kornyezet']])
    md, potlas = [], []
    for g in sorted(osszes):
        h, o = helyes[g], helyes[g] + hibas[g]
        kell = max(0, min(50, osszes[g]) - o)
        all_ = 'n/a' if not o else '%.1f%%' % (100.0 * h / o)
        all_merce = o > 0 and h * 100 >= 98 * o and kell == 0
        md.append('| %s | %s | %d | %s %s: %d/%d | %s | %d | %s |' % (g[0], g[1], osszes[g], g[0], g[1], h, o, all_, kell,
                                                               'eléri' if all_merce else 'nem éri el'))
        potlas.append([g[0], g[1], osszes[g], o, h, kell])
    kontroll = [r for f in ('eredmeny_jel4.tsv', 'eredmeny_jel2.tsv') for r in szotarak(VAK, f) if r['kontroll'] == 'igen']
    # a kapu (`beolvaszt.py` `_minta_baj`, `_itelt`) ezeket a sorokat szó szerint keresi ebben a naplóban
    mintak = ['\t'.join(('minta:', 'rovidites_jel', ny, cs, '%d/%d' % (h, o))) for cs, ny, _j, o, h, _k in potlas if cs != 'G0']
    g0 = ['\t'.join(r[o] for o in ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'itelet'))
          for r in szotarak(ITT, 'alaki_iteletek.tsv')]
    with open(os.path.join(ITT, 'MERES.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# KI23.7 — a rövidítőjel-csoportok vak mintái (a `vak_meres.py` állítja elő; kézzel nem szerkeszthető)\n\n'
                '# proveniencia: scope=G0–G3 és JAHVE, angol és magyar, a jelek.py mai listája | forras=vak/eredmeny_jel*.tsv + '
                'jel_valtozasok.tsv + jel_nyitott.tsv | ts=%s\n\n'
                '| csoport | nyelv | jelölt hely | helyes/ítélt | arány | pótlandó | mérce (≥98%%, ≥50 vagy mind) |\n'
                '|---|---|---|---|---|---|---|\n%s\n\nKontroll (1–4. és 6–7. lap): %d/%d.\n'
                'Korlát: az X11 kizárást az 1–4. lap 13 hibájából vezettük le; a korábbi lapok sorai a csoportok újraosztása (JAHVE, '
                'címsor-tanú) után is számítanak, ha ugyanazon a helyen, azonos környezettel állnak.\n'
                '\n## Mintasorok (a kapu kötött alakja)\n\n```\n%s\n```\n'
                '\n## G0 helyek soronkénti vak ítéletei (tabla, kulcs, mezo, elofordulas, regi, uj, itelet)\n\n```\n%s\n```\n'
                % (datetime.date.today(), '\n'.join(md), sum(r['egyezik'] == 'igen' for r in kontroll), len(kontroll), '\n'.join(mintak), '\n'.join(g0)))
    ir('potlas_kell.tsv', 'G0–G3 és JAHVE', ['csoport', 'nyelv', 'jelolt', 'itelt', 'helyes', 'potlando'], potlas, 'vak_meres.py')
    ir('vakon_nem_igazolt.tsv', 'a mai jelöltek közül vakon nem igazolt (nyitva)',
       ['csoport', 'nyelv', 'kulcs', 'elofordulas', 'regi', 'uj', 'kornyezet'], rossz_sorok, 'vak_meres.py')
    print('\n'.join(md))
    print('vakon nem igazolt, nyitva: %d sor' % len(rossz_sorok))


ertekel() if a.ertekel else meres()
