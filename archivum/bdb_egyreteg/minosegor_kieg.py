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
PASLM = ('„Paslm <másik könyv>”: a „Paslm” a kapunak nem könyvnév (`ket_konyv` nem illik rá), a „Paslm …” → „Psa” csere '
         'elemet törölne')
SZAM = 'a könyvnév száma ({0}) kiesne, helyette új szám nem áll: a kapu törlésnek méri; engedélyfajta nincs rá'
SZAMCSERE = 'a könyvnév száma cserélődik („{0}”), a kapu eltűnő elemnek méri; engedélyfajta nincs rá (nyitott kérdés)'
HARMADIK = 'két könyvszó helyén egy harmadik állna („{0}”): nem puszta törlés, engedélyfajta nincs rá'
TAPADT = '„{0}”: a tapadt alak a kapunak nem könyvnév; a javítás elemet törölne'
# (strong, Károli-vers): (a korábbi javítás, miért nincs az adatban)
VESZETT = {
    ('H0457', 'Zsolt 97:7'): ('1Chron → Psa', SZAM.format('1Chron 1-e')),
    ('H3063', 'Jóel 3:20'): ('4:30 → 4:20', 'a Sefaria-cikk ugyanott maga is „Jo 4:30”-at ír: a 4:20 számra nincs szöveges tanú'),
    ('H3781', 'Zsolt 74:6'): ('Paslm Jer → Psa', PASLM),
    ('H3782', 'Zsolt 105:37'): ('Paslm 2 Chron → Psa', PASLM),
    ('H3782', 'Zsolt 107:12'): ('Paslm Isa → Psa', PASLM),
    ('H3782', 'Zsolt 109:24'): ('Paslm Isa → Psa', PASLM),
    ('H3782', 'Zsolt 31:11'): ('Paslm Neh → Psa', PASLM),
    ('H3782', 'Zsolt 64:9'): ('Paslm Prov → Psa', PASLM),
    ('H4043', '2Krón 32:5'): ('1Chron → 2Chr', SZAMCSERE.format('1Chron → 2Chr')),
    ('H4136', 'Józs 8:33'): ('Joel Exodus → Josh', HARMADIK.format('Josh')),
    ('H4136', 'Józs 9:1'): ('Joel Exodus → Josh', HARMADIK.format('Josh') + '; a 9:1 a 8:33 könyvét örökli'),
    ('H4136', 'Józs 22:11'): ('Joel Exodus → Josh', HARMADIK.format('Josh') + '; a 22:11 a 8:33 könyvét örökli'),
    ('H4383', 'Zsolt 119:165'): ('Paslm Lev → Psa', PASLM),
    ('H4603', '2Krón 30:7'): ('1Chron → 2Chr', SZAMCSERE.format('1Chron → 2Chr')),
    ('H4709', 'Hós 5:1'): ('(exceptHos Josh → (except Hos', TAPADT.format('exceptHos')),
    ('H5186', 'Jer 51:25'): ('Joel Ex → Jer', HARMADIK.format('Jer')),
    ('H5608', '2Krón 34:13'): ('1Chron → 2Chr', SZAMCSERE.format('1Chron → 2Chr')),
    ('H5656', '4Móz 8:19'): ('2Chron → Num', SZAM.format('2Chron 2-e')),
    ('H5656', '4Móz 8:22'): ('2Chron → Num', SZAM.format('2Chron 2-e') + '; a 8:22 a 8:19 könyvét örökli'),
    ('H5656', '4Móz 18:31'): ('2Chron → Num', SZAM.format('2Chron 2-e') + '; a 18:31 a 8:19 könyvét örökli'),
    ('H5750', '1Móz 43:27'): ('2Chron → Gen (szórenddel)', SZAM.format('2Chron 2-e')),
    ('H5750', '1Móz 45:3'): ('2Chron → Gen', SZAM.format('2Chron 2-e')),
    ('H6981', '1Krón 9:19'): ('Chron Judg → 1Chr', TAPADT.format('Chron')),
    ('H7655', 'Ezsd 7:14'): ('pluralEzra Dan → plural Ezra (szórenddel)', TAPADT.format('pluralEzra')),
    ('H8398', 'Zsolt 96:13'): ('1Chron → Psa', SZAM.format('1Chron 1-e')),
    ('H8398', 'Zsolt 98:7'): ('1Chron → Psa', SZAM.format('1Chron 1-e')),
    ('H8659', '1Kir 10:22'): ('2 Chron → 1Kin', SZAMCSERE.format('2 Chron → 1Kin')),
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
        if r[7] == 'ket_konyv':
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
                          'visszakerült', 'engedélyezett törlés (`ket_konyv`, engedelyezett_torlesek.tsv)'])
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