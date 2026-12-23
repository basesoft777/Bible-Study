#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F205 M6 (TK1.1): a motívumcikkek soronkénti késői leleteinek alapvonala, csak naplóból.

Futtatás a repó gyökeréből: python naplok/F205_meres/alapvonal.py
Olvas: a lektori és a határ-naplók, kezi_tetelek.tsv, adat/elofordulasok.tsv, adat/lap_javitasok.tsv.
Ír: naplok/F205_meres/{leletek,osszesito,sorok}.tsv. Eltérő tételszámnál vagy hiányzó részletnél megáll.

Szabály: egy lelet arra a mai igehely-sorra esik, amelynek versét a lelet szövege megnevezi
(összehasonlító említés is számít). Amelyik lelet sort nem nevez meg, a „sor nélkül” oszlopban marad.
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GYOKER = Path(__file__).resolve().parents[2]
KI = Path(__file__).resolve().parent
CIKKEK = ['HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ALVIL-001', 'ANTROP-001', 'TEREMT-002',
          'HODIT-001', 'KIRALY-001', 'MENNY-001']
PONTOK = ['hatarkerdes', 'hatarvaltozas', 'jelentespont', 'forditas', 'vita_visszhang', 'versszam', 'lektor']
CSILLAG, SZAM, KERDES = r'^\*\*(\d+)\.', r'^(\d+)\. \*\*', r'^\*\*K(\d+)[ —(]'
# (cikk, pont, fájl, első sor, utolsó sor, tételminta, várt tételszám, csak ezek a tételszámok)
TEREMT_KERDES = {6, 8, 9, 10, 11, 12, 15, 17, 18, 20, 21, 22, 23, 24, 25, 27, 28, 29, 30, 36, 38, 41, 44}
FORRASOK = [
    ('HAMART-001', 'lektor', 'KIADAS_HAMART-001_lektor.md', 9, 239, CSILLAG, 46, None),
    ('ISTENTISZT-001', 'lektor', 'KIADAS_ISTENTISZT-001_lektor.md', 5, 31, SZAM, 15, None),
    ('ISTENTISZT-001', 'lektor', 'KIADAS_ISTENTISZT-001_lektor_2kiadas.md', 7, 42, SZAM, 22, None),
    ('TEREMT-001', 'lektor', 'KIADAS_TEREMT-001_lektor.md', 25, 184, CSILLAG, 23, TEREMT_KERDES),
    ('ALVIL-001', 'lektor', 'KIADAS_ALVIL-001_lektor.md', 7, 55, SZAM, 28, None),
    ('ANTROP-001', 'lektor', 'KIADAS_ANTROP-001_lektor.md', 11, 102, SZAM, 10, {1, 3, 4, 9, 10, 11, 13, 16, 17, 18}),
    ('TEREMT-002', 'lektor', 'KIADAS_TEREMT-002_lektor.md', 9, 32, SZAM, 13, None),
    ('HAMART-001', 'hatarkerdes', 'HATAR_HAMART-001.md', 45, 75, KERDES, 6, None),
    ('ISTENTISZT-001', 'hatarkerdes', 'HATAR_ISTENTISZT-001.md', 51, 75, KERDES, 5, None),
    ('ISTENTISZT-001', 'hatarkerdes', 'HATAR_ISTENTISZT-001.md', 96, 110, KERDES, 3, None),
    ('TEREMT-001', 'hatarkerdes', 'HATAR_TEREMT-001.md', 40, 70, KERDES, 5, None),
    ('ALVIL-001', 'hatarkerdes', 'HATAR_ALVIL-001.md', 44, 48, KERDES, 1, None),
    ('ALVIL-001', 'hatarkerdes', 'LEKTOR_ALVIL-001.tsv', 3, 4, r'^hatar:ALVIL-001:mK(\d+)', 2, None),
    ('ANTROP-001', 'hatarkerdes', 'HATAR_ANTROP-001.md', 45, 61, KERDES, 2, None),
    ('TEREMT-002', 'hatarkerdes', 'HATAR_TEREMT-002.md', 48, 57, KERDES, 2, None),
]
# Más rövidítés ugyanarra a könyvre a naplókban.
ALNEV = {'Mat': 'Mt', 'Mát': 'Mt', 'Lk': 'Luk', 'Jób': 'Jób'}


def tsv(ut):
    sorok = [s for s in ut.read_text(encoding='utf-8').split('\n') if s and not s.startswith('#')]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]


def versek(igehely):
    """'Gal 3:13-14' -> {('Gal', 3, 13), ('Gal', 3, 14)}"""
    m = re.fullmatch(r'(\S+) (\d+):(\d+)(?:-(\d+))?', igehely)
    if not m:
        sys.exit(f'Ismeretlen igehely-alak: {igehely!r}')
    a, b = int(m[3]), int(m[4] or m[3])
    return {(m[1], int(m[2]), v) for v in range(a, b + 1)}


KONYVEK = sorted({s['igehely'].split(' ')[0] for s in tsv(GYOKER / 'adat/elofordulasok.tsv')}
                 | {'Mk', 'Ján', 'Kol', 'Ef', 'Zak', 'Mal', 'Jer', 'Neh', 'Eszt', 'Józs', 'Bír', '1Krón', '2Krón',
                    '2Kor', '2Tim', '1Tim', '1Pét', '2Pét', '1Ján', 'Jak', 'Fil', '3Móz', '4Móz', '2Sám', '1Sám',
                    'Dán', 'Ámós', 'Náh', 'Préd', 'Én', 'Jóel', 'Abd', 'Agg', 'JSir', 'Filem', 'Tit',
                    '1Thessz', '2Thessz', '2Kir'} | set(ALNEV), key=len, reverse=True)
HELY = re.compile(r'(?:(?<![\w])(' + '|'.join(map(re.escape, KONYVEK)) + r')\.? )?(?<![\d:.])(\d{1,3}):(\d{1,3})'
                  r'(?:[-–](\d{1,3})(?![\d:]))?((?:(?:, | és |/)\d{1,3}(?![\d:]))*)')
KONYV = re.compile(r'(?<!\w)(' + '|'.join(map(re.escape, KONYVEK)) + r')\.? (?=\d)')


def emlitett(szoveg):
    """A szövegben megnevezett versek; a könyv nélküli „8:21” az utolsó könyvre vonatkozik."""
    szoveg = re.sub(r'`[^`]*`', ' ', szoveg)                       # fájl:sor, kód
    szoveg = re.sub(r'\S+\.(?:md|tsv|py):[\d, –-]+', ' ', szoveg)
    ki, konyv = set(), None
    for m in HELY.finditer(szoveg):
        elozo = [k[1] for k in KONYV.finditer(szoveg, 0, m.start())]
        konyv = m[1] or (elozo[-1] if elozo else None)
        if not konyv:
            continue
        k, f, a = ALNEV.get(konyv, konyv), int(m[2]), int(m[3])
        b = int(m[4]) if m[4] else a
        if a <= b <= a + 40:
            ki |= {(k, f, v) for v in range(a, b + 1)}
        # „14, 21” csak emelkedő versfelsorolás lehet
        for v in map(int, re.findall(r'\d+', m[5] or '')):
            if v > b:
                ki.add((k, f, v))
    return ki


def tetelek(fajl, tol, ig, minta):
    sorok = (GYOKER / 'naplok' / fajl).read_text(encoding='utf-8').split('\n')
    akt, ki = None, []
    for n in range(tol, ig + 1):
        s = sorok[n - 1]
        m = re.match(minta, s)
        if m:
            akt = [int(m[1]), n, []]
            ki.append(akt)
        elif re.match(r'#{1,6} ', s):
            akt = None
        if akt:
            akt[2].append(s)
    return [(a, b, '\n'.join(c)) for a, b, c in ki]


def main():
    sorok = defaultdict(list)
    for s in tsv(GYOKER / 'adat/elofordulasok.tsv'):
        sorok[s['id']].append(s['igehely'])
    leletek, mert = [], set()

    def ra_eso(cikk, helyek):
        return [h for h in sorok[cikk] if versek(h) & helyek]

    for cikk, pont, fajl, tol, ig, minta, vart, csak in FORRASOK:
        t = [x for x in tetelek(fajl, tol, ig, minta) if csak is None or x[0] in csak]
        if len(t) != vart:
            sys.exit(f'{fajl}: {len(t)} tétel, várt {vart}')
        mert.add((cikk, pont))
        for sz, n, szoveg in t:
            leletek.append((cikk, pont, str(sz), 1, ra_eso(cikk, emlitett(szoveg)), f'naplok/{fajl}:{n}', ''))
    for k in tsv(KI / 'kezi_tetelek.tsv'):
        talalat = [i for i, s in enumerate((GYOKER / k['forras']).read_text(encoding='utf-8').split('\n'), 1)
                   if k['reszlet'] in s]
        if not talalat:
            sys.exit(f"A részlet nincs a forrásban: {k['forras']}: {k['reszlet']}")
        mert.add((k['cikk'], k['pont']))
        helyek = [] if k['sorok'] == '—' else k['sorok'].split(';')
        if k['db'] != '0':
            ma = [h for h in helyek if h in sorok[k['cikk']]]
            leletek.append((k['cikk'], k['pont'], k['lelet'], int(k['db']), ma, f"{k['forras']}:{talalat[0]}",
                            ', '.join(h for h in helyek if h not in ma)))

    def ir(nev, fej, adat):
        szoveg = f'# GENERÁLT: python naplok/F205_meres/alapvonal.py; kézzel ne szerkeszd.\n' + '\t'.join(fej) + '\n'
        szoveg += ''.join('\t'.join(map(str, a)) + '\n' for a in adat)
        (KI / nev).write_text(szoveg, encoding='utf-8', newline='\n')

    ir('leletek.tsv', ['cikk', 'pont', 'lelet', 'db', 'mai_sorok', 'forras', 'mar_nem_sor'],
       [(c, p, l, d, ';'.join(s) or '—', f, r or '—') for c, p, l, d, s, f, r in leletek])

    ossz = []
    for c in CIKKEK:
        for p in PONTOK:
            if (c, p) not in mert:
                ossz.append((c, len(sorok[c]), p) + ('nincs mérés',) * 4)
                continue
            r = [x for x in leletek if x[0] == c and x[1] == p]
            ossz.append((c, len(sorok[c]), p, sum(x[3] for x in r), sum(x[3] for x in r if not x[4]),
                         sum(len(x[4]) for x in r), len({h for x in r for h in x[4]})))
    ir('osszesito.tsv', ['cikk', 'mai_sorszam', 'pont', 'lelet', 'ebbol_sor_nelkul', 'lelet_sor_par', 'erintett_sor'], ossz)

    # Soronként: a két minden kiadott cikknél mért csatorna, plusz a többi együtt.
    szam = Counter((x[0], h, x[1]) for x in leletek for h in x[4])
    ir('sorok.tsv', ['cikk', 'igehely'] + PONTOK + ['ossz'],
       [(c, h, *[szam[c, h, p] if (c, p) in mert else 'nincs mérés' for p in PONTOK], sum(szam[c, h, p] for p in PONTOK))
        for c in CIKKEK if (c, 'lektor') in mert for h in sorted(sorok[c], key=sorok[c].index)])

    for o in ossz:
        print(*o, sep='\t')
    print()
    for c in CIKKEK:
        if (c, 'lektor') in mert:
            n = [sum(szam[c, h, p] for p in PONTOK) for h in sorok[c]]
            print(c, 'sor', len(n), 'pár', sum(n), 'átlag', round(sum(n) / len(n), 2), 'érintett', sum(x > 0 for x in n),
                  'legtöbb', max(n), [h for h in sorok[c] if sum(szam[c, h, p] for p in PONTOK) == max(n)])
    print('\nlap_javitasok.tsv (külön, nem adódik a fentihez):')
    j = tsv(GYOKER / 'adat/lap_javitasok.tsv')
    for c in CIKKEK:
        r = [x for x in j if x['id'] == c]
        if r:
            p = [ra_eso(c, emlitett(x['hely'])) for x in r]
            print(c, 'javított hely', len(r), 'sort nevez meg', sum(bool(x) for x in p), 'érintett sor', len({h for x in p for h in x}))


if __name__ == '__main__':
    main()
