"""nyersjel_zarojel_igazolo.py — a F0.70 beszúrt záró „)” helyének gépi igazolása az angol forrásból (F0.81 C).

A második Batch-kör kapuja megbukott (2/6), ezért a beszúrt záró zárójel csak akkor maradhat, ha a helye az angol forrásból
gépileg igazolt: a beszúrás előtti utolsó szó nyelvfüggetlen (számjegyet, héber vagy görög betűt tartalmaz), a magyar
sorban és az angol forrás-szakaszban is pontosan egyszer áll, és az angol forrásban közvetlenül „)” követi. A beszúrt „(”
nem igazolható így (a horgony a nyitó után áll, a „((” alakok téves igazolást adtak), ezért visszavonandó.

  minta            a 80-as minta címkéin: igazolt sorok címkéi (a rossz és a kérdéses között 0 lehet)
  szur [--ir]      a F0.70 beszúrás-sorok közül a nem igazoltak és a függő sorok visszavonása; --ir nélkül száraz
"""
import argparse
import collections
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nyersjel_zarojel_ellenor as E  # noqa: E402

TABLA = E.TABLA
INV = re.compile(r'[\d֐-׿Ͱ-Ͽἀ-῿]')


def bizonyit(szt, st, k, h, j, t, EN):
    bal, jobb = E.valtozas(h, j)
    be = j[bal:len(j) - jobb]
    if be != ')':
        return False, 'nem záró zárójel'
    p = t.index(h) + bal
    uj = t.replace(h, j)
    en = EN.get((szt, st, k), '')
    if not en:
        return False, 'nincs forrás'
    elo = uj[:p].rstrip().split(' ')[-1] if uj[:p].strip() else ''
    if len(elo) < 2 or not INV.search(elo):
        return False, 'nincs nyelvfüggetlen horgony'
    szo = lambda x: len(re.findall(r'(?<!\w)' + re.escape(elo) + r'(?!\w)', x))   # szóhatáros számlálás
    if uj.count(elo + ')') != 1 or szo(uj) != 1 or szo(en) != 1:
        return False, 'a horgony nem egyedi'
    return (elo + ')' in en), ('igazolt' if elo + ')' in en else 'az angol forrásban nincs „)” a horgony után')


def sorok(tsv_text, minta):
    T, EN = E.texts_()
    L, sor = E.sorok_olvas(tsv_text)
    cimke = E.minta_cimkek(os.path.join(E.GYOKER, 'naplok', 'F070_MINTAOLVASAS_2026-11-30.md')) if minta else {}
    allapot = dict(T)
    darab = collections.Counter((c[0], c[1], c[2]) for _i, c in sor if c[5] == 'F0.70' and 'páratlan zárójel' in c[6] and len(c[4]) > len(c[3]))
    res = []
    for i, c in sor:
        key = tuple(c[:3])
        t = allapot.get(key)
        if t is None or t.count(c[3]) != 1:
            continue
        if c[5] == 'F0.70' and 'páratlan zárójel' in c[6] and len(c[4]) > len(c[3]):
            ok, miért = bizonyit(key[0], key[1], key[2], c[3], c[4], t, EN)
            res.append((i, key, ok, miért, cimke.get(key) if darab[key] == 1 else None))
        allapot[key] = t.replace(c[3], c[4])
    return L, res


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('parancs', choices=('minta', 'szur'))
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    if a.parancs == 'minta':
        txt = subprocess.run(['git', 'show', 'origin/main:adat/szotar_hu_javitas.tsv'], cwd=E.GYOKER, capture_output=True).stdout.decode('utf-8')
        _L, r = sorok(txt, True)
        c = collections.Counter((cm[0][0], ok) for _i, _k, ok, _w, cm in r if cm)
        print('INS sor: %d, igazolt: %d; a minta sorai (címke, igazolt): %s' % (len(r), sum(1 for x in r if x[2]), dict(c)))
        print('a rossz és kérdéses sorok közül igazolt: %d' % sum(v for (cm, ok), v in c.items() if ok and cm in ('rossz', 'kérdéses')))
        return 0
    txt = open(TABLA, encoding='utf-8', newline='').read()
    L, r = sorok(txt, False)
    ig = {i for i, _k, ok, _w, _c in r if ok}
    vissza = {i for i, _k, ok, _w, _c in r if not ok}
    print('F0.70 beszúrás-sor: %d; marad (igazolt): %d; visszavonandó: %d' % (len(r), len(ig), len(vissza)))
    print(collections.Counter(w for _i, _k, ok, w, _c in r if not ok))
    if a.ir:
        open(TABLA, 'w', encoding='utf-8', newline='').write('\n'.join(l for i, l in enumerate(L) if i not in vissza))
    return 0


if __name__ == '__main__':
    sys.exit(main())
