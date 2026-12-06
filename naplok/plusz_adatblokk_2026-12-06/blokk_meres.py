"""Plusz-adatblokk felmérés (2026-12-06): célzott mérések a kártyákhoz és a kártya nélküli adatokhoz.

Csak olvas. A pardes.db-t a hívó adja (friss építés a mai main adatából); a pardes.db-be be nem töltött
konkordancia-táblákat (Targum, Vulgata, Glossa, egyházatyák, rabbinikus index, szövegváltozat, BDB rokon írások,
Macula görög, LXX-többlet) közvetlenül olvassa, `split('\t')`-vel.
Használat: python blokk_meres.py <pardes.db>
"""
import os
import sys
import sqlite3
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
con = sqlite3.connect('file:%s?mode=ro' % sys.argv[1], uri=True)
q = lambda s, *a: con.execute(s, a).fetchall()
OSZ_KONYV = {r[0] for r in q('select kk_kod from konyv where cast(sorrend as int) <= 38')}
OSZ_N = sum(1 for (v,) in q('select igehely from vers') if v.rsplit(' ', 1)[0] in OSZ_KONYV)
USZ_N = q('select count(*) from vers')[0][0] - OSZ_N


def be(rel):
    sorok = [s for s in open(os.path.join(GY, rel), encoding='utf-8').read().split('\n') if s and not s.startswith('#')]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]


def osz(v):
    return (v or '').rsplit(' ', 1)[0] in OSZ_KONYV


KAROLI_VERS = {r[0] for r in q('select igehely from vers')}


def versfed(versek):
    """A Károli-versek közül hányat ér el (a Károliban nem létező versszám kimarad, pl. eltérő számozás)."""
    versek = set(versek) & KAROLI_VERS
    o = {v for v in versek if osz(v)}
    u = {v for v in versek if v and not osz(v)}
    return '%d ÓSZ-vers (%.1f%%), %d ÚSZ-vers (%.1f%%)' % (len(o), 100 * len(o) / OSZ_N, len(u), 100 * len(u) / USZ_N)


def pct(a, b):
    return '%d / %d = %.1f%%' % (a, b, 100.0 * a / b if b else 0)


print('## Alap: Károli-versek: ÓSZ %d, ÚSZ %d' % (OSZ_N, USZ_N))
H_STRONG = {r[0] for r in q("select distinct strong from token_strong where strong like 'H%' and strong < 'H9000'")}
G_STRONG = {r[0] for r in q("select distinct strong from token_strong where strong like 'G%'")}
print('A szövegben előforduló Strong: H %d (H9xxx előtagok nélkül), G %d' % (len(H_STRONG), len(G_STRONG)))

# --- 1. Szövegváltozat (T9): a Károli szava olyan görög szón, amely az NA28-ban nincs
print('\n## 1. Szövegváltozat')
V = be('konkordancia/TAGNT_valtozatok.tsv')
print('TAGNT_valtozatok sor: %d; %s; jelentésváltozat=igen: %d' % (
    len(V), versfed({r['igehely'] for r in V}), sum(1 for r in V if r.get('jelentesvaltozat') == 'igen')))
print('típus:', dict(Counter(r['tipus'] for r in V)))
A = be('konkordancia/SBLGNT_apparatus.tsv')
print('SBLGNT_apparatus sor: %d; %s' % (len(A), versfed({r['igehely'] for r in A})))
tr_only = {}
for ig, so, kk in q("select igehely, sorszam, kritikai_kiadas from token_eredeti where nyelv='G'"):
    ed = kk.replace('»1', '').replace('»2', '').split('+')
    if 'NA28' not in ed and 'TR' in ed:
        tr_only[(ig, int(so))] = kk
print('görög szó, amely a TR-ben megvan, az NA28-ban nincs: %d (%d versben)' % (len(tr_only), len({k[0] for k in tr_only})))
hu_tr = set()
for ig, hs, es in q('select igehely, hu_sorszam, er_sorszam from token_par'):
    if (ig, int(es)) in tr_only:
        hu_tr.add((ig, int(hs)))
print('Károli-szó, amely ilyen görög szóhoz párosul: %d, %d versben (%s)' % (
    len(hu_tr), len({k[0] for k in hu_tr}), pct(len({k[0] for k in hu_tr}), USZ_N)))
na_only = sum(1 for (kk,) in q("select kritikai_kiadas from token_eredeti where nyelv='G'")
              if 'NA28' in kk and 'TR' not in kk)
print('fordítva: NA28-ban van, a TR-ben nincs (a Károliból hiányzó kritikai szó): %d' % na_only)

# --- 2. Ókori fordítások és kommentárok versenként
print('\n## 2. Targum, Vulgata, Glossa')
T = be('konkordancia/Targum_PD.tsv')
print('Targum_PD sor %d; targum: %s; %s' % (len(T), dict(Counter(r['targum'] for r in T)), versfed({r['igehely'] for r in T})))
VU = be('konkordancia/Vulgata_Clementina.tsv')
print('Vulgata sor %d; %s' % (len(VU), versfed({r['igehely'] for r in VU})))
GL = be('konkordancia/Glossa_Ordinaria.tsv')
print('Glossa sor %d; %s; karakter: %d' % (len(GL), versfed({r['igehely'] for r in GL}), sum(len(r['jegyzet']) for r in GL)))
print('Glossa könyvenként (az első 10):', Counter(r['igehely'].rsplit(' ', 1)[0] for r in GL).most_common(10))

# --- 3. Egyházatyák és rabbinikus index
print('\n## 3. Egyházatyák, rabbinikus index')
AT = be('konkordancia/Tanu_atyak_index.tsv')
MU = be('konkordancia/Tanu_atyak_mu.tsv')
print('Tanu_atyak_index sor %d; atya %d; mű %d; %s' % (len(AT), len({r['atya'] for r in AT}), len({r['mu_id'] for r in AT}),
                                                      versfed({r['igehely_kezdet'] for r in AT})))
print('Tanu_atyak_mu sor %d; kategória: %s' % (len(MU), Counter(r['atya_kategoria'] for r in MU).most_common(6)))
RB = be('konkordancia/Tanu_rabbinikus_index.tsv')
print('Tanu_rabbinikus sor %d; %s; kategória: %s' % (len(RB), versfed({r['igehely_kezdet'] for r in RB}),
                                                     Counter(r['kategoria'] for r in RB).most_common(8)))
print('visszhang_tanuk (kártya: t.visszhang_tanuk) forrás szerint:', q('select forras, count(*) from visszhang_tanuk group by 1'))

# --- 4. LXX-többlet, BDB rokon írások, Macula görög
print('\n## 4. Egyéb kártya nélküli konkordancia-táblák')
LT = be('konkordancia/LXX_tobblet_szakaszok.tsv')
print('LXX_tobblet_szakaszok sor %d; Statusz: %s; Karoli_allapot: %s' % (
    len(LT), dict(Counter(r['Statusz'] for r in LT)), dict(Counter(r['Karoli_allapot'] for r in LT))))
BR = be('konkordancia/BDB_rokon_irasok.tsv')
print('BDB_rokon_irasok sor %d; Strong %d; nyelv: %s' % (len(BR), len({r['strong'] for r in BR}), Counter(r['nyelv'] for r in BR).most_common(8)))
MG = be('konkordancia/Macula_gorog.tsv')
print('Macula_gorog sor %d; kiadás: %s; %s' % (len(MG), dict(Counter(r['kiadas'] for r in MG)), versfed({r['karoli'] for r in MG})))
print('Macula_gorog: van angol glossza: %d; morf: %d' % (sum(1 for r in MG if r['gloss']), sum(1 for r in MG if r['morf'])))

# --- 5. Nyelvtani szavak
print('\n## 5. Nyelvtani szavak')
GR = {r[0]: r[1] for r in q('select strong, kategoria from grammatikai_strongok')}
nh = ng = th = tg = 0
for (s,) in q('select strong from token_strong'):
    if s.startswith('H'):
        th += 1
        nh += s in GR
    else:
        tg += 1
        ng += s in GR
print('grammatikai_strongok: H %d, G %d; kategória: %s' % (sum(1 for s in GR if s[0] == 'H'), sum(1 for s in GR if s[0] == 'G'),
                                                         dict(Counter(GR.values()))))
print('token-arány: héber %s (H9xxx előtagokkal együtt), görög %s' % (pct(nh, th), pct(ng, tg)))
h9 = sum(1 for (s,) in q("select strong from token_strong where strong >= 'H9000' and strong like 'H%'"))
print('héber H9xxx nyelvtani előtag-token: %d' % h9)

# --- 6. Kártyák mai magyar lefedése (a hu_pct frissítése)
print('\n## 6. Magyar lefedés')
F = defaultdict(set)
for sz, s in q("select szotar, strong from forditasok where forditas_hu != '' or 1"):
    F[sz].add(s)
gh = {r[0] for r in q("select distinct strong from glosszak_heber_hu where glossza_hu != ''")}
print('glosszak_heber_hu: %s a szövegben előforduló héber Strongból' % pct(len(gh & H_STRONG), len(H_STRONG)))
tb = {r[0] for r in q('select distinct strong from tbesh')}
print('tbesh Strongjai, amelyhez magyar glossza van: %s' % pct(len(tb & gh), len(tb)))
tg_hu = {r[0] for r in q("select distinct strong from forditasok where szotar='TBESG'")}
print('görög rövid magyar jelentés (TBESG): %s a szövegben előforduló görög Strongból' % pct(len(tg_hu & G_STRONG), len(G_STRONG)))
for sz, osszes, nyelv in (('BDB', 'bdb', 'H'), ('Thayer', 'thayer', 'G'), ('LSJ', 'lsj', 'G'), ('UBS_DBH', 'ubs_dbh_jelentesek', 'H'),
                          ('UBS_DNTG', 'ubs_dntg_jelentesek', 'G'), ('SDBH', 'sdbh_domenek', 'H'), ('SDGNT', 'sdgnt_domenek', 'G')):
    n = q('select count(distinct strong) from %s' % osszes)[0][0]
    print('%s magyarul: %s Strong' % (sz, pct(len(F[sz]), n)))
tw = q('select count(*) from tw_szocikkek')[0][0]
print('tW szócikk: %d; magyar sor: %d Strong' % (tw, len(F['tW_szocikkek'])))
nt = q('select count(distinct tema_id) from nave_basokant')[0][0]
nh_ = q("select count(distinct tema_id) from nave_tema_hu where magyar != ''")[0][0]
print('Nave téma: %s magyar címmel' % pct(nh_, nt))
# igealak magyar feloldása: a héber token, amelynek minden kódbetűje a magyar kulcsban van
kodok = {(r[0], r[1]) for r in q("select pozicio, kod from morf_kulcs_heber where jelentes_hu != ''")}
print('morf_kulcs_heber: %d kód, magyarral %d' % (q('select count(*) from morf_kulcs_heber')[0][0], len(kodok)))
mt = q("select count(*) from token_macula where morf != ''")[0][0]
print('héber token igealak-kóddal (Macula): %d / 475 911' % mt)
print('görög igealak magyar feloldása: nincs tábla (a TAGNT/Macula görög kód angol)')
print('TIPNR: név %d; H %d, G %d Strong; %s' % (q('select count(distinct nev) from tipnr')[0][0],
      q("select count(distinct strong) from tipnr where strong like 'H%'")[0][0], q("select count(distinct strong) from tipnr where strong like 'G%'")[0][0],
      versfed({r[0] for r in q('select distinct igehely from tipnr')})))
print('Károli–Strong pár: %s sor' % q('select count(*) from token_par')[0][0])
print('LXX szóillesztés (token_macula lxx_szo): %s' % pct(q("select count(*) from token_macula where lxx_szo != ''")[0][0], 475911))
print('BSB angol szó: %d sor, %s' % (q('select count(*) from bsb')[0][0], versfed({r[0] for r in q('select distinct igehely from bsb')})))
print('KJV+Strong: %d sor, %s' % (q('select count(*) from kjv')[0][0], versfed({r[0] for r in q('select distinct igehely from kjv')})))
print('\n# proveniencia: scope=plusz-adatblokk célzott mérések | forras=friss pardes.db (main @ 602b8afc, '
      'eszkozok/sqlite_epit.py --mod teljes) + konkordancia/{TAGNT_valtozatok,SBLGNT_apparatus,Targum_PD,Vulgata_Clementina,'
      'Glossa_Ordinaria,Tanu_atyak_index,Tanu_atyak_mu,Tanu_rabbinikus_index,LXX_tobblet_szakaszok,BDB_rokon_irasok,Macula_gorog}.tsv'
      ' | ts=2026-12-06')
