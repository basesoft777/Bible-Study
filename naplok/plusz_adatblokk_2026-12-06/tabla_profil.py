"""Plusz-adatblokk felmérés (2026-12-06): a pardes.db minden táblájának profilja.

Táblánként: sorszám; ha van Strong-oszlop: a különböző H/G Strong-szám; ha van igehely-oszlop: a különböző ÓSZ/ÚSZ-vers
(a Károli-kulcs könyvneve szerint; a `konyv` tábla adja, melyik könyv ÓSZ). Az adatbázist a hívó adja (friss építés a mai
main adatából: `python eszkozok/sqlite_epit.py --mod teljes --kimenet <út>`). Csak olvas.
Használat: python tabla_profil.py <pardes.db> > tabla_profil.tsv
"""
import sys
import sqlite3
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

con = sqlite3.connect('file:%s?mode=ro' % sys.argv[1], uri=True)
konyv_cols = [r[1] for r in con.execute('pragma table_info(konyv)')]
sys.stderr.write('konyv oszlopok: %s\n' % konyv_cols)
konyvek = con.execute('select * from konyv').fetchall()
osz = set()
usz = set()
for r in konyvek:
    d = dict(zip(konyv_cols, r))
    rov = d['kk_kod']
    sz = int(d['sorrend'])
    (osz if sz <= 38 else usz).add(rov)  # a sorrend 0-tól számol

STRONG = ('strong', 'Strong', 'strong_padded', 'Strong_padded', 'hebrew_strong', 'heber_strong', 'gorog_strong',
          'greek_strong', 'Strong-szám', 'entry_id')
VERS = ('karoli_vers', 'igehely', 'karoli_igehely', 'vers', 'igehely_karoli', 'mt_vers', 'forras_igehely', 'igehely_kezdet', 'karoli',
        'karoli_vers', 'vers_kulcs', 'hu_igehely')


def konyv_of(v):
    v = (v or '').strip()
    if ' ' not in v:
        return None
    return v.rsplit(' ', 1)[0]


print('tabla\tsor\tstrong_oszlop\tH\tG\tvers_oszlop\tOSZ_vers\tUSZ_vers\toszlopok')
for (t,) in con.execute("select name from sqlite_master where type='table' and name not like 'fts_%' order by name"):
    cols = [r[1] for r in con.execute('pragma table_info("%s")' % t)]
    n = con.execute('select count(*) from "%s"' % t).fetchone()[0]
    sc = next((c for c in STRONG if c in cols), '')
    h = g = ''
    if sc:
        h = g = 0
        for (s,) in con.execute('select distinct "%s" from "%s"' % (sc, t)):
            s = str(s or '')
            if s.startswith('H'):
                h += 1
            elif s.startswith('G'):
                g += 1
    vc = next((c for c in VERS if c in cols), '')
    o = u = ''
    if vc:
        o = u = 0
        for (v,) in con.execute('select distinct "%s" from "%s"' % (vc, t)):
            k = konyv_of(str(v or ''))
            if k in osz:
                o += 1
            elif k in usz:
                u += 1
    print('%s\t%d\t%s\t%s\t%s\t%s\t%s\t%s\t%s' % (t, n, sc, h, g, vc, o, u, ','.join(cols)[:200]))
print('# proveniencia: scope=pardes.db minden táblája | forras=friss építés a main @ 602b8afc adatából '
      '(eszkozok/sqlite_epit.py --mod teljes) | ts=2026-12-06')
