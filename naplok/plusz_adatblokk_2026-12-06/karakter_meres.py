"""Plusz-adatblokk felmérés (2026-12-06): a még nem fordított források szövegmérete (karakter), a fordítási költség becsléséhez.

Mérce: a Thayer magyar fordítása (#909, #917) mért költsége 112,59 USD a Thayer angol szövegére (a `thayer` tábla szöveg-
oszlopai); ebből USD / millió karakter, és a becslés ×1,7. Csak olvas.
Használat: python karakter_meres.py <pardes.db>
"""
import os
import sys
import sqlite3
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
con = sqlite3.connect('file:%s?mode=ro' % sys.argv[1], uri=True)


def kar(tabla, kizar=('strong', 'proveniencia', 'forras_hash', 'id')):
    cols = [r[1] for r in con.execute('pragma table_info("%s")' % tabla)]
    szov = [c for c in cols if c not in kizar]
    n = 0
    for sor in con.execute('select %s from "%s"' % (','.join('"%s"' % c for c in szov), tabla)):
        n += sum(len(str(x or '')) for x in sor)
    return n, szov


def kar_tsv(rel, oszlop):
    sorok = [s for s in open(os.path.join(GY, rel), encoding='utf-8').read().split('\n') if s and not s.startswith('#')]
    fej = sorok[0].split('\t')
    i = fej.index(oszlop)
    return sum(len(s.split('\t')[i]) for s in sorok[1:])


th, _ = kar('thayer')
rata = 112.59 / (th / 1e6)
print('Thayer angol szöveg: %d karakter; mért költség 112,59 USD → %.1f USD / millió karakter' % (th, rata))
for t in ('bdb', 'ubs_dbh_jelentesek', 'ubs_dntg_jelentesek', 'sdbh_domenek', 'sdgnt_domenek', 'lsj', 'tw_szocikkek', 'tbesg',
          'tbesh', 'sece_h', 'sece_g', 'mcged'):
    n, szov = kar(t)
    print('%s\t%d karakter\tbecslés %.0f USD (×1,7: %.0f USD)\toszlopok: %s' % (t, n, n / 1e6 * rata, n / 1e6 * rata * 1.7, ','.join(szov)[:90]))
nave = sum(len(r[0] or '') for r in con.execute('select distinct tema from nave_basokant'))
cimke = sum(len(r[0] or '') for r in con.execute('select distinct cimke from nave_basokant'))
print('nave témanév %d karakter, alcímke %d karakter → %.1f USD (×1,7: %.1f)' % (nave, cimke, (nave + cimke) / 1e6 * rata,
      (nave + cimke) / 1e6 * rata * 1.7))
for rel, o in (('konkordancia/Glossa_Ordinaria.tsv', 'jegyzet'), ('konkordancia/Targum_PD.tsv', 'szoveg'),
               ('konkordancia/Vulgata_Clementina.tsv', 'szoveg')):
    n = kar_tsv(rel, o)
    print('%s\t%d karakter\tbecslés %.0f USD (×1,7: %.0f USD)' % (rel, n, n / 1e6 * rata, n / 1e6 * rata * 1.7))
print('# proveniencia: scope=fordítandó szövegméret | forras=friss pardes.db (main @ 602b8afc) + konkordancia/{Glossa_Ordinaria,'
      'Targum_PD,Vulgata_Clementina}.tsv; a ráta a THAYER_KIADVANY_ALLAPOT 112,59 USD-jából | ts=2026-12-06')
