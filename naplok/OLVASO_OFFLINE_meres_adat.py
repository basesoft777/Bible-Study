"""Offline-terv mérése, 2. rész: a letölthető csomagok adatmérete tömör (nem HTML) alakban
(OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30).

A `pardes.db`-t csak olvassa (`mode=ro`); a lexikon-fájlokat a repóból olvassa; az FTS5-próbaindexet a megadott ideiglenes
könyvtárba (repón kívülre) építi, és utána törli. Minden csomagot három alakban mér: nyers UTF-8, gzip -9, xz (lzma, preset 9;
a brotli felső becslésének helyettesítője, mert a brotli-modul nincs telepítve). A csomag-alak egy lehetséges tömör formátum
(soronként egy vers vagy szócikk, tabulátorral), nem végleges specifikáció.

Futtatás (Windowsról, a repó gyökeréből):
  python naplok/OLVASO_OFFLINE_meres_adat.py --db C:/Users/bases/Desktop/Bible-Study/pardes.db \
      --ideiglenes <scratchpad> --kimenet naplok/OLVASO_OFFLINE_meres_adat.tsv
"""
import argparse
import glob
import gzip
import lzma
import os
import sqlite3
import statistics
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def meret(b):
    return len(b), len(gzip.compress(b, 9)), len(lzma.compress(b, preset=9))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True)
    ap.add_argument('--ideiglenes', required=True)
    ap.add_argument('--kimenet', required=True)
    a = ap.parse_args()
    con = sqlite3.connect('file:%s?mode=ro' % a.db, uri=True)
    epites = dict(con.execute("select kulcs, ertek from meta where kulcs='epites_ts'").fetchall()).get('epites_ts', '?')
    ts = time.strftime('%Y-%m-%dT%H:%M:%S')
    sorok = []

    def ir(csomag, kulcs, db, b, forras, megj=''):
        n, g, x = meret(b)
        prov = 'scope=%s | forras=%s (pardes.db epites_ts=%s) | ts=%s' % (csomag, forras, epites, ts)
        sorok.append((csomag, kulcs, db, n, g, x, megj, prov))
        return n, g, x

    # könyvsorrend
    konyvek = [k for (k,) in con.execute('select konyv from vers group by konyv order by min(sorrend)')]

    # --- 1. Károli 1908 szöveg (könyvenként és egészben) -------------------------------------------------------------
    egesz = []
    konyv_gz = []
    for k in konyvek:
        sorok_k = ['%s\t%s' % (ig.rsplit(' ', 1)[1], sz or '') for ig, sz in
                   con.execute('select igehely, karoli_szoveg from vers where konyv=? order by sorrend', (k,))]
        b = ('\n'.join(sorok_k) + '\n').encode('utf-8')
        egesz.append(b)
        konyv_gz.append((k, ir('karoli_szoveg', k, len(sorok_k), b, 'vers.karoli_szoveg')[1]))
    ir('karoli_szoveg', 'EGESZ', sum(1 for _ in con.execute('select 1 from vers')), b''.join(egesz), 'vers.karoli_szoveg',
       'konyvenkent_gzip_min=%d (%s); max=%d (%s); median=%d' % (
           min(konyv_gz, key=lambda x: x[1])[1], min(konyv_gz, key=lambda x: x[1])[0],
           max(konyv_gz, key=lambda x: x[1])[1], max(konyv_gz, key=lambda x: x[1])[0],
           statistics.median(g for _, g in konyv_gz)))

    # --- 2. Károli + szónkénti Strong-párosítás (a koppintható szóhoz) ---------------------------------------------
    egesz = []
    utolso = None
    sor = []
    db = 0
    for ig, szo, st in con.execute("select t.igehely, t.szo, coalesce(t.strong,'') from token_karoli t join vers v on v.igehely=t.igehely "
                                   "where t.oldal='hu' order by v.sorrend, t.sorszam"):
        if ig != utolso and utolso is not None:
            egesz.append(' '.join(sor))
            sor = []
        utolso = ig
        sor.append('%s|%s' % (szo, st) if st else szo)
        db += 1
    egesz.append(' '.join(sor))
    ir('karoli_strong_tokenek', 'EGESZ', db, ('\n'.join(egesz) + '\n').encode('utf-8'), 'token_karoli (oldal=hu)',
       'szo|strong versenként; a sima szöveg helyett, nem mellette')

    # --- 3. modernizált Károli ----------------------------------------------------------------------------------------
    b = ('\n'.join(sz or '' for (sz,) in con.execute('select m.szoveg from szoveg_modern m join vers v on v.igehely=m.igehely order by v.sorrend')) + '\n').encode('utf-8')
    ir('modern_karoli_szoveg', 'EGESZ', None, b, 'szoveg_modern')

    # --- 4. eredeti nyelvű szöveg (alak + Strong + kiejtés) -----------------------------------------------------------
    for nyelv in ('H', 'G'):
        egesz = []
        utolso = None
        sor = []
        db = 0
        for ig, alak, st, kie in con.execute('select t.igehely, t.alak, t.strong_lanc, t.kiejtes from token_eredeti t join vers v on v.igehely=t.igehely '
                                             'where t.nyelv=? order by v.sorrend, t.sorszam', (nyelv,)):
            if ig != utolso and utolso is not None:
                egesz.append(' '.join(sor))
                sor = []
            utolso = ig
            sor.append('%s|%s|%s' % (alak, st, kie or ''))
            db += 1
        egesz.append(' '.join(sor))
        ir('eredeti_tokenek', nyelv, db, ('\n'.join(egesz) + '\n').encode('utf-8'), 'token_eredeti', 'alak|strong|kiejtés versenként')

    # --- 5. alap szókártya: Strong-szótár + rövid magyar glossza --------------------------------------------------------
    hu = {}
    for st, gl in con.execute("select strong, group_concat(glossza_hu, '; ') from glosszak_heber_hu where coalesce(glossza_hu,'')<>'' group by strong"):
        hu[st] = gl
    for st, gl in con.execute("select strong, forditas_hu from forditasok where szotar='TBESG' and allapot<>'elavult'"):
        hu.setdefault(st, gl)
    sorok_s = []
    for st, szoto, kie, szf, jel in con.execute('select strong, szoto, kiejtes, szofaj, jelentes from strong_szotar order by strong'):
        sorok_s.append('\t'.join(x or '' for x in (st, szoto, kie, szf, jel, hu.get(st, ''))))
    ir('alap_szotar', 'EGESZ', len(sorok_s), ('\n'.join(sorok_s) + '\n').encode('utf-8'),
       'strong_szotar + glosszak_heber_hu + forditasok(TBESG)', 'szótő, kiejtés, szófaj, angol rövid jelentés, magyar glossza')

    # --- 6. teljes szótárak (zárt / fizetős jelöltek) ---------------------------------------------------------------
    def tabla_szoveg(sql):
        return ('\n'.join('\t'.join(str(x or '') for x in r) for r in con.execute(sql)) + '\n').encode('utf-8')
    ir('bdb', 'angol_szakaszok', None, tabla_szoveg('select strong, sorszam, utvonal, szoveg from bdb_szakaszok order by strong, sorszam'), 'bdb_szakaszok')
    ir('bdb', 'magyar_szakaszok', None, tabla_szoveg('select strong, sorszam, utvonal, szoveg_hu from bdb_szakasz_hu order by strong, sorszam'), 'bdb_szakasz_hu')
    ir('bdb', 'vers_jelentes', None, tabla_szoveg('select strong, sorszam, karoli_vers, utvonal from bdb_vers_jelentes order by strong, sorszam'), 'bdb_vers_jelentes')
    ir('thayer', 'angol_szakaszok', None, tabla_szoveg('select strong, sorszam, utvonal, szoveg from thayer_szakaszok order by strong, sorszam'), 'thayer_szakaszok')
    ir('thayer', 'magyar', None, tabla_szoveg("select strong, jelentes_szam, mezo, forditas_hu from forditasok where szotar='Thayer' and allapot<>'elavult' order by strong"), 'forditasok(Thayer)')
    ir('lsj', 'teljes', None, tabla_szoveg('select strong, teljes_szocikk from lsj order by strong'), 'lsj')
    ir('ubs', 'dbh+dntg', None, tabla_szoveg('select strong, lexid, domen, definicio_rovid, definicio_hosszu, glosszak from ubs_dbh_jelentesek union all '
                                             'select strong, lexid, domen, definicio_rovid, definicio_hosszu, glosszak from ubs_dntg_jelentesek'), 'ubs_dbh_jelentesek+ubs_dntg_jelentesek')

    # --- 7. motívumcikkek és tanulmányok ----------------------------------------------------------------------------
    fajlok = sorted(glob.glob(os.path.join(REPO, 'lexikon', '*_TUDOMANYOS.md')))
    egesz = []
    for f in fajlok:
        with open(f, 'rb') as fh:
            b = fh.read()
        egesz.append(b)
        ir('motivumcikk', os.path.basename(f), 1, b, 'lexikon/' + os.path.basename(f) + ' (a repó mai állapota)')
    ir('motivumcikk', 'EGESZ', len(fajlok), b''.join(egesz), 'lexikon/*_TUDOMANYOS.md')
    b = ('\n'.join(sz for (sz,) in con.execute('select szoveg from tanulmany_szoveg order by 1')) + '\n').encode('utf-8')
    ir('igeszakasz_tanulmany', 'EGESZ', con.execute('select count(*) from tanulmany_szoveg').fetchone()[0], b, 'tanulmany_szoveg')

    # --- 8. keresőindex: FTS5 a Károli-szövegre, és Strong → versek index ---------------------------------------------
    ut = os.path.join(a.ideiglenes, 'fts_proba.db')
    if os.path.exists(ut):
        os.remove(ut)
    f = sqlite3.connect(ut)
    f.execute("create virtual table k using fts5(szoveg, tokenize='unicode61 remove_diacritics 2')")
    f.executemany('insert into k(rowid, szoveg) values(?, ?)', con.execute('select sorrend, karoli_szoveg from vers'))
    f.commit()
    f.execute("insert into k(k) values('optimize')")
    f.commit()
    f.execute('vacuum')
    f.close()
    with open(ut, 'rb') as fh:
        b = fh.read()
    ir('kereso_index', 'fts5_karoli_szoveg_tartalommal', None, b, 'FTS5 unicode61 remove_diacritics=2 a vers.karoli_szoveg-re',
       'SQLite-fájl a szöveggel együtt (a csomagban a szöveg helyett állhat)')
    f = sqlite3.connect(ut)
    f.execute('drop table k')
    f.execute("create virtual table k using fts5(szoveg, content='', tokenize='unicode61 remove_diacritics 2')")
    f.executemany('insert into k(rowid, szoveg) values(?, ?)', con.execute('select sorrend, karoli_szoveg from vers'))
    f.commit()
    f.execute("insert into k(k) values('optimize')")
    f.commit()
    f.execute('vacuum')
    f.close()
    with open(ut, 'rb') as fh:
        b = fh.read()
    ir('kereso_index', 'fts5_karoli_csak_index', None, b, 'FTS5 contentless a vers.karoli_szoveg-re', 'csak az index, a szöveg külön csomagban')
    os.remove(ut)
    idx = {}
    for st, s in con.execute("select t.strong, v.sorrend from token_karoli t join vers v on v.igehely=t.igehely where t.oldal='hu' and coalesce(t.strong,'')<>''"):
        idx.setdefault(st, set()).add(s)
    b = ('\n'.join('%s\t%s' % (st, ','.join(str(x) for x in sorted(v))) for st, v in sorted(idx.items())) + '\n').encode('utf-8')
    ir('kereso_index', 'strong_versek', len(idx), b, 'token_karoli (oldal=hu)', 'Strong → versek sorszáma (Strong-keresés offline)')

    # --- 9. összevetés: a teljes adatbázis ----------------------------------------------------------------------------
    sorok.append(('referencia', 'pardes.db', None, os.path.getsize(a.db), '', '', 'a teljes olvasói adatbázis (minden forrás, minden index)',
                  'scope=fajlmeret | forras=%s | ts=%s' % (a.db, ts)))

    with open(a.kimenet, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\t'.join(('csomag', 'kulcs', 'db', 'nyers_bajt', 'gzip9_bajt', 'xz9_bajt', 'megjegyzes', 'proveniencia')) + '\n')
        for s in sorok:
            fh.write('\t'.join('' if x is None else str(x) for x in s) + '\n')
    for s in sorok:
        if s[1] in ('EGESZ', 'pardes.db') or s[0] in ('bdb', 'thayer', 'lsj', 'ubs', 'kereso_index', 'eredeti_tokenek'):
            print('%-24s %-34s nyers %8.2f MB  gzip %7.2f MB  xz %s' % (s[0], s[1], s[3] / 1e6, (s[4] or 0) / 1e6 if s[4] != '' else 0,
                                                                         ('%.2f MB' % (s[5] / 1e6)) if s[5] != '' else '-'))
    print('kész:', a.kimenet)


if __name__ == '__main__':
    main()
