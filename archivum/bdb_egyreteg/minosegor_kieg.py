#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): a minőségőr M1 táblázata és a kiegészítő naplósorok (`kieg_*.tsv`).

    python3 minosegor_kieg.py ELOTTE.json MOST.json --gyoker MAPPA

A két bemenet az elveszett igazolt hivatkozások listája (a minőségőr `igazolt_meres` mérésének név szerinti alakja) a 2.
pont törlései nélkül, ill. azokkal: a tételes indok itt áll, hivatkozásonként; ami nincs indokolva, annál a szkript megáll.
TSV: split / join, csv modul nélkül.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

M = 'naplok/BEOLVASZTAS/bdb_pr/'
VT = 'adat/bdb_vers_jelentes.tsv'
IRO = 'claude-sonnet-5-6'
NINCS_SEF = ('könyvnév-csere (`konyvcsere`): nincs olyan Sefaria-idézet, amelyben a jó könyv és a szám együtt áll '
             '(mindkét tanú kötelező); nyers, nyitva')
# (strong, Károli-vers): (a korábbi javítás, miért nincs az adatban)
VESZETT = {
    ('H3063', 'Jóel 3:20'): ('4:30 → 4:20', 'a Sefaria-cikk ugyanott maga is „Jo 4:30”-at ír: a 4:20 számra nincs szöveges tanú'),
    ('H0457', 'Zsolt 97:7'): ('1Chron → Psa', NINCS_SEF),
    ('H3781', 'Zsolt 74:6'): ('Paslm Jer → Psa', NINCS_SEF),
    ('H4043', '2Krón 32:5'): ('1Chron → 2Chr', NINCS_SEF),
    ('H4603', '2Krón 30:7'): ('1Chron → 2Chr', NINCS_SEF),
    ('H4709', 'Hós 5:1'): ('(exceptHos Josh → (except Hos', NINCS_SEF),
    ('H5656', '4Móz 8:19'): ('2Chron → Num', NINCS_SEF),
    ('H5656', '4Móz 8:22'): ('2Chron → Num', NINCS_SEF + '; a 8:19 könyvét örökli'),
    ('H5656', '4Móz 18:31'): ('2Chron → Num', NINCS_SEF + '; a 8:19 könyvét örökli'),
    ('H5750', '1Móz 43:27'): ('2Chron → Gen', NINCS_SEF),
    ('H5750', '1Móz 45:3'): ('2Chron → Gen', NINCS_SEF),
    ('H6981', '1Krón 9:19'): ('Chron Judg → 1Chr', NINCS_SEF),
    ('H8398', 'Zsolt 96:13'): ('1Chron → Psa', NINCS_SEF),
    ('H8398', 'Zsolt 98:7'): ('1Chron → Psa', NINCS_SEF),
}
SZAM_VISSZA = {'H3678': '2Chron 23:30 → 2Chron 23:20', 'H6133': 'Leviticus 23:47 → Leviticus 25:47',
               'H6659': '2Chron 27:11 → 2Chron 27:1', 'H7903': 'Leviticus 18:33 → Leviticus 18:23',
               'H8393': '2Chron 32:38 → 2Chron 32:28', 'H8622': '2Chron 24:33 → 2Chron 24:23'}


def tsv_ir(ut, megj, fej, sorok):
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(['# ' + megj, '\t'.join(fej)] + ['\t'.join(s) for s in sorok]) + '\n')


def main():
    elotte, most = (json.load(open(p, encoding='utf-8')) for p in sys.argv[1:3])
    gy = sys.argv[sys.argv.index('--gyoker') + 1]
    with open(os.path.join(gy, M, 'engedelyezett_torlesek.tsv'), encoding='utf-8') as f:
        eng = [x.split('\t') for x in f.read().split('\n')[2:] if x]
    torles = {}
    for r in eng:
        if r[7] in ('ket_konyv', 'konyvcsere') and r[0].endswith('szakaszok.tsv'):
            torles.setdefault(r[1].split('|')[0].split('=')[1], []).append('%s → %s' % (r[5], r[6]))
    maradt = {(x[0], x[1], x[3], x[5]) for x in most}
    tabla, kieg = [], []
    for x in elotte:
        st, sorsz, szakasz, vers, nyers, poz = x[:6]
        kulcs = (st, sorsz, vers, poz)
        if kulcs in maradt:
            volt, miert = VESZETT[(st, vers)]
            tabla.append([st, szakasz, vers, volt, '%s → %s (nyers)' % (nyers, x[8]), 'elveszett', miert])
            kieg.append([VT, '%s|%s' % (st, sorsz), IRO, '%s: %s' % (vers, miert), vers])
        elif st in SZAM_VISSZA:
            tabla.append([st, szakasz, vers, SZAM_VISSZA[st], SZAM_VISSZA[st].split('→ ')[1], 'visszakerült',
                          'csak a szám javul, saját tanúval (engedely.py SZAMOK)'])
        else:
            tabla.append([st, szakasz, vers, '; '.join(torles[st]), '; '.join(t.split('→ ')[1] for t in torles[st]),
                          'visszakerült', 'engedélyezett törlés vagy könyvnév-csere (engedelyezett_torlesek.tsv)'])
    mas = maradt - {(x[0], x[1], x[3], x[5]) for x in elotte}
    if mas:
        raise SystemExit('HIBA: új elveszett hivatkozás: %s' % sorted(mas))
    tsv_ir(os.path.join(gy, M, 'm1_hivatkozasok.tsv'), 'A minőségőr M1 elveszett igazolt hivatkozásai, név szerint '
           '(F241-KI23.9). | forras=archivum/bdb_egyreteg/minosegor_kieg.py | ts=2026-12-23',
           ['strong', 'szakasz', 'hivatkozas', 'mi_volt', 'mi_lett', 'sorsa', 'miert'], tabla)
    tsv_ir(os.path.join(gy, M, 'kieg_m1.tsv'), 'Kiegészítő sorok a minőségőrnek (M1): elveszett igazolt hivatkozás, '
           'tételes indokkal (F241-KI23.9).', ['fajl', 'kulcs', 'iro', 'indok', 'elveszett_vers'], kieg)
    m2 = [[VT, '#fejlec', IRO, 'új `szakasz_sorszam` oszlop; a nem fedett kulcsok csak ebben térnek el'],
          ['adat/bdb_forras_javitas.tsv', '#torolt', IRO, 'a javítótábla beolvasztva az adatba, archívumba került (F241-BDB1)']]
    for st, hiv, jo in (('H0479', 'Ezra 16:8', 'Ezsd 6:8'), ('H2597', 'Ezra 16:17', 'Ezsd 6:17'),
                        ('H4427', '2Ki 33:34', '2Kir 23:34'), ('H5002', 'Jer 57:57', 'Jer 51:57'),
                        ('H5046', '1Ki 29:41', '1Kir 2:41'), ('H5377', 'Obad 3:7', 'Abd 1:7'),
                        ('H7223', 'Eccl 17:10', 'Préd 7:10')):
        m2.append(['adat/bdb_igehely_javitas.tsv', '%s|%s' % (st, hiv), IRO, 'a javítás (%s) a szakaszszövegben és a '
                   'fordításban áll, a „[BDB: …]” megjegyzés a forrás alakját idézi; a sor fogyott (F241-BDB1)' % jo])
    tsv_ir(os.path.join(gy, M, 'kieg_m2.tsv'), 'Kiegészítő sorok a minőségőrnek (M2), csak az egyértelmű esetek '
           '(F241-KI23.9).', ['fajl', 'kulcs', 'iro', 'indok'], m2)
    print('M1: %d tétel, ebből visszakerült %d, elveszett %d; M2 sor: %d' % (
        len(tabla), sum(1 for r in tabla if r[5] == 'visszakerült'), len(kieg), len(m2)))


if __name__ == '__main__':
    main()