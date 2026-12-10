"""nyersjel_zarojel_zaro_igazol.py — a hiányzó „)” gépi igazolása a szakasz végén (F0.81 BDB-maradék, DT995).

A DT995 szerint a beszúrt „)” csak gépi igazolással maradhat. A `nyersjel_zarojel_besorol.py` 8 `hianyzo_zaro` esetére a kapu:
  1. az angol szakasz páros, a magyar egy „)”-val kevesebbet hordoz (a besorolás szerinti `hianyzo_zaro`);
  2. az angol szakasz az utolsó „(” zárójelét a szakasz végén zárja (a „)” után legfeljebb írásjel és szóköz áll);
  3. a magyar szakasz utolsó „(”-je után álló nyelvfüggetlen tokenek (héber, görög, számjegy) mind megvannak a magyar szakasz farkában,
     és az angol zárójeles rész nyelvfüggetlen tokenjei is mind (egyik sem veszett el a fordításban: a vég nem csonka);
  4. a magyar szakasz az utolsó „(” után nem tartalmaz „)”-t.
Ekkor a „)” a magyar szakasz végére kerül (a záró írásjel elé). Egyébként a sor marad, nincs javítás.

Használat: python eszkozok/nyersjel_zarojel_zaro_igazol.py [--ir]   (az --ir az `adat/szotar_hu_javitas.tsv` végére ír)
"""
import argparse
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)
GYOKER = os.path.dirname(ESZKOZOK)
INV = re.compile(r'[\d֐-׿Ͱ-Ͽἀ-῿]+')
BESOROL = os.path.join(GYOKER, 'naplok', 'F0.81_D_zarojel_besorolas.tsv')
JAVITAS = os.path.join(GYOKER, 'adat', 'szotar_hu_javitas.tsv')


def kapu(hu, en):
    """(javított magyar szöveg, hibas_alak, javitott_alak) vagy (None, indok)."""
    if en.count('(') != en.count(')') or hu.count('(') - hu.count(')') != 1:
        return None, 'nem 1 hiányzó záró'
    ei = en.rfind('(')
    ez = en.find(')', ei)
    if ez < 0 or re.sub(r'[\s.,;:]', '', en[ez + 1:]) != '':
        return None, 'az angol zárójel nem a szakasz végén zár'
    hi = hu.rfind('(')
    farok = hu[hi:]
    if ')' in farok:
        return None, 'a magyar farokban már van „)”'
    ejel = set(INV.findall(en[ei:ez]))
    if not ejel:
        return None, 'nincs nyelvfüggetlen tokenje az angol zárójelnek'
    if not all(t in farok for t in ejel):
        return None, 'a magyar farokból hiányzik nyelvfüggetlen token (csonka vég)'
    vegzod = re.search(r'[\s.,;:]*$', hu).group(0)
    alap = hu[:len(hu) - len(vegzod)] if vegzod else hu
    uj = alap + ')' + vegzod
    hosszu = alap[-40:]
    return (uj, hosszu, hosszu + ')'), ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    import nyersjel_zarojel_ellenor as E
    T, EN = E.texts_()
    ok = []
    for ln in open(BESOROL, encoding='utf-8'):
        p = ln.rstrip('\n').split('\t')
        if len(p) > 5 and p[5] == 'hianyzo_zaro':
            k = (p[0], p[1], p[2])
            r, indok = kapu(T[k], EN[k])
            print('%s %s %s: %s' % (p[0], p[1], p[2], 'IGAZOLT' if r else 'marad (' + indok + ')'))
            if r:
                ok.append((k, r[1], r[2]))
    print('igazolt: %d / 8' % len(ok))
    if a.ir and ok:
        with open(JAVITAS, 'a', encoding='utf-8', newline='\n') as f:
            for (sz, st, kulcs), h, j in ok:
                f.write('\t'.join([sz, st, kulcs, h, j, 'BDB-maradek', 'hiányzó záró „)” a szakasz végén: gépi igazolás (eszkozok/nyersjel_zarojel_zaro_igazol.py, DT995: az angol zárójel a szakasz végén zár, a nyelvfüggetlen tokenek megvannak)',
                                  'DT995', 'manual | scope=%s %s %s | forras=eszkozok/nyersjel_zarojel_zaro_igazol.py | ts=2026-12-10' % (sz, st, kulcs)]) + '\n')
        print('írva: %s' % JAVITAS)


if __name__ == '__main__':
    main()
