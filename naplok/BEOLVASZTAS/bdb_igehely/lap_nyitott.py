"""lap_nyitott.py — a négy nulla-mércés lap (F241-D98) szavaira eső nyitott BDB-helyek név szerint (KI23.5 és KI23.7).

A lap szava: `gerinc` = a motívum előfordulás-tábláiban álló héber Strong; `lapon` = a generált tudományos lapon említett Strong.
Kimenet: lap_nyitott.tsv (nyitott helyek), lap_erintett.tsv (a csere/ki23_5.tsv sorai a négy lap szavain); a végén laponként a
szavak névsora a JELENTES.md-hez. Írás a táblákba nincs."""
import collections
import os
import re
import sys

from kozos import REPO, ir, itt, tsv

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
JEL = 'naplok/BEOLVASZTAS/bdb_jel/'
KETTO = 'naplok/BEOLVASZTAS/bdb_pr/'


def szavak():
    ki = collections.defaultdict(dict)
    for d in tsv('adat/elofordulasok.tsv'):
        if d['id'] in LAPOK:
            for s in re.findall(r'\bH\d{4}\b', d['strong']):
                ki[s][d['id']] = 'gerinc'
    for m in LAPOK:
        with open(os.path.join(REPO, 'lexikon', m + '_TUDOMANYOS.md'), encoding='utf-8') as f:
            for s in set(re.findall(r'\bH\d{4}\b', f.read())):
                ki[s].setdefault(m, 'lapon')
    return ki


def st(k):
    m = re.search(r'strong=(H\d+)', k)
    return m.group(1) if m else ''


def nyitottak():
    for d in itt('nyitott.tsv'):
        if not d['ok'].startswith('ELÁRVULT'):
            yield 'KI23.5 nyitott', d['strong'], d['sorszam'], d['regi'], d['uj'], d['ok']
    for d in itt('csere/kimaradt.tsv'):
        yield 'KI23.5 kimaradt', d['strong'], d['sorszam'], d['regi'], d['uj'], d['ok']
    for d in itt('igehely_osszes.tsv'):
        if d['csoport'] == 'nyitott' and not d['dontes'].startswith('a mai'):
            yield 'igehely tanú nélkül', d['strong'], d['sorszam'], d['regi'], d['uj_vers'], d['dontes']
    for d in itt('szorend_osszes.tsv'):
        if d['csoport'] == 'nyitott' and d['mai'] and d['dontes'] not in ('csak_jelhely', 'nem_szorend') and not d['dontes'].startswith('a mai'):
            yield 'szórend nyitott', d['strong'], d['sorszam'], d['mai'], d['uj'], d['dontes'] + (': ' + d['akadaly'] if d['akadaly'] else '')
    for d in itt('kotes_osszes.tsv'):
        if d['csoport'] == 'NYITOTT':
            yield 'kötés nyitott', d['strong'], d['sorszam'], d['mai'], d['uj'], d['dontes']
    for nev in ('jel_nyitott.tsv', 'jel_felretett.tsv'):
        for d in tsv(JEL + nev):
            m = re.search(r'(?:sorszam|jelentes_szam)=([^|]+)', d['kulcs'])
            yield nev[:-4], st(d['kulcs']), ('hu ' if 'forditasok' in d['tabla'] else '') + m.group(1), d['regi'], d['uj'], d['csoport']


SZ = szavak()
ki = [[m, SZ[s][m], s, n, l, r, u, ok] for l, s, n, r, u, ok in nyitottak() for m in SZ.get(s, {})]
ki.sort(key=lambda x: (LAPOK.index(x[0]), x[1], x[2], x[4]))
ir('lap_nyitott.tsv', 'a négy nulla-mércés lap (F241-D98) szavaira eső nyitott helyek', ['adat/elofordulasok.tsv', 'adat/bdb_szakaszok.tsv'],
   ['lap', 'szo_szerepe', 'strong', 'szakasz', 'lista', 'mai', 'javasolt', 'ok'], ki)
for k, n in sorted(collections.Counter((x[0], x[1], x[4]) for x in ki).items()):
    print('  ', n, *k)

ER = [[m, SZ[s][m], s, h, 'magyar' if 'forditasok' in d['tabla'] else 'angol', d['ok'], d['regi'], d['uj']] for d in itt('csere/ki23_5.tsv')
      for s, h in [(st(d['kulcs']), re.search(r'(?:sorszam|jelentes_szam)=([^|]+)', d['kulcs']).group(1))] for m in SZ.get(s, {})]
ER.sort(key=lambda x: (LAPOK.index(x[0]), x[1], x[2]))
ir('lap_erintett.tsv', 'a KI23.5 cseréi a négy nulla-mércés lap (F241-D98) szavain', ['adat/elofordulasok.tsv', 'adat/bdb_szakaszok.tsv'],
   ['lap', 'szo_szerepe', 'strong', 'szakasz', 'nyelv', 'ok', 'regi', 'uj'], ER)
SAJAT = [x for x in ki if x[4] == 'KI23.5 nyitott']
for m in LAPOK:
    for szerep in ('gerinc', 'lapon'):
        for nev, L in (('érintett', ER), ('nyitott', SAJAT)):
            c = collections.Counter(x[2] for x in L if x[:2] == [m, szerep])
            print('MD | %s | %s | %s | %d szó, %d hely | %s' % (m, szerep, nev, len(c), sum(c.values()), ', '.join('%s (%d)' % x for x in sorted(c.items()))))
