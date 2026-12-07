"""F268.5: a mockup adatkivonata — Jónás 1 (kibontott rész) és Jónás 2 (a saját kereszthivatkozás jele: 2:3, 2:6).

Csak olvas: a friss pardes.db-ből (python eszkozok/sqlite_epit.py --mod teljes, a main adatából) egy JSON-t ír
a mockupnak, és kiírja a mérési pontokat (a közelítő szavak aránya Jónás 1-ben, a részadat mérete).
A jelentéspont-osztályozás a plusz-felmérés szabálya (naplok/plusz_felmeres_2026-12-06/plusz_meres2.py):
pontos = a BDB ezt a verset (Károli-versszámmal) egy jelentéspont alatt idézi; triviális = a szócikknek
legfeljebb egy jelentéspontja van; különben közelítő; a 16 héber funkciószó külön.

Használat: python naplok/f268_mockup/jonas_kivonat.py <pardes.db> <kimenet.json>
"""
import gzip
import json
import re
import sqlite3
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

HFUNK = {'H0853', 'H0413', 'H5921', 'H0834', 'H3588', 'H3808', 'H3605', 'H4480', 'H5973', 'H0854', 'H0518',
         'H3651', 'H1571', 'H0408', 'H2009', 'H6440'}
SZOFAJ = {'verb': 'ige', 'noun': 'főnév', 'adjective': 'melléknév', 'adverb': 'határozószó', 'preposition': 'elöljárószó',
          'conjunction': 'kötőszó', 'pronoun': 'névmás', 'particle': 'partikula', 'article': 'névelő',
          'suffix': 'névmási rag', 'interjection': 'indulatszó', 'numeral': 'számnév', 'prefix': 'előtag'}


def norm(s):
    m = re.match(r'([HG])0*(\d+)', s or '')
    return m.group(1) + m.group(2).zfill(4) if m else None


def rovid(t, n=220):
    t = re.sub(r'\s+', ' ', t or '').strip()
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'


def main(db, ki):
    c = sqlite3.connect(f'file:{db}?mode=ro', uri=True)
    q = lambda s, *a: c.execute(s, a).fetchall()

    # jelentéspont-adatok
    # szócikkenként a fő BDB-bejegyzés (a legtöbb sorú bdb_id), a pontok a sorszám rendjében
    sorok = defaultdict(list)
    for s, bid, sorsz, ut, jel, sz in q("select strong, bdb_id, sorszam, utvonal, jel, szoveg_hu from bdb_szakasz_hu"):
        sorok[(s, bid)].append((int(sorsz) if str(sorsz).isdigit() else 0, ut, jel, sz))
    fo_bid = {}
    for (s, bid), r in sorok.items():
        if s not in fo_bid or len(r) > len(sorok[(s, fo_bid[s])]):
            fo_bid[s] = bid
    pontszam = Counter()
    pont_szoveg = {}
    fej_szoveg = {}
    elso_pont = {}
    for (s, bid), r in sorok.items():
        for sorsz, ut, jel, sz in sorted(r):
            if ut not in ('cim', 'fej'):
                pont_szoveg.setdefault((s, ut), (jel, sz))
        if bid != fo_bid[s]:
            continue
        for sorsz, ut, jel, sz in sorted(r):
            if ut == 'fej':
                fej_szoveg[s] = sz
            elif ut != 'cim':
                pontszam[s] += 1
                elso_pont.setdefault(s, (ut, sz))
    idez = {}
    for s, ut, kv in q("select strong, utvonal, karoli_vers from bdb_vers_jelentes where karoli_vers like 'Jón %' "
                       "and szurt='0' and utvonal not in ('fej','tagolatlan')"):
        idez.setdefault((s, kv), ut)
    frek = Counter()
    for (lanc,) in q("select strong_lanc from token_eredeti where nyelv='H'"):
        for p in (lanc or '').split('+'):
            s = norm(p)
            if s:
                frek[s] += 1
    glossza = {norm(s): g for s, g in q("select strong, glossza_hu from glosszak_heber_hu where fo='igen'")}
    szotar = {norm(s): (sz, sf) for s, sz, sf in q("select strong, szoto, szofaj from strong_szotar")}

    def osztaly(s, v):
        if s in HFUNK:
            return 'funkcio', None
        if (s, v) in idez:
            ut = idez[(s, v)]
            jel, sz = pont_szoveg.get((s, ut), ('', ''))
            return 'pontos', {'utvonal': ut, 'jel': jel, 'szoveg': rovid(sz or fej_szoveg.get(s, ''))}
        if s not in pontszam and s not in fej_szoveg:
            return 'nincs_szocikk', None
        if pontszam[s] <= 1:
            return 'trivialis', {'szoveg': rovid(fej_szoveg.get(s, ''))}
        ut, sz = elso_pont.get(s, ('', ''))
        return 'kozelito', {'utvonal': ut, 'szoveg': rovid(sz)}

    def vers_adat(v, reszletes):
        (szoveg,) = q("select karoli_szoveg from vers where igehely=?", v)[0]
        d = {'igehely': v, 'szoveg': szoveg}
        szam = q("select osztaly, kjv_igehely, mt_igehely from vers_szamozas where igehely=?", v)
        if szam:
            o, kjv, mt = szam[0]
            vsz = v.split(' ')[1]
            d['versszam'] = {'kjv': kjv, 'mt': mt or vsz, 'elter': kjv != vsz or (mt and mt != vsz)}
        # saját kereszthivatkozás: motívum és típusos kapcsolat
        mot = q("select id, pardes_szint, funkcio, strong, karoli_szo from elofordulasok where igehely=?", v)
        kap = q("select forras_igehely, cel_igehely, id, tipus, funkcio, pardes_szint, indoklas from kapcsolatok "
                "where forras_igehely=? or cel_igehely=?", v, v)
        d['sajat'] = {'motivum': [dict(zip(['id', 'szint', 'funkcio', 'strong', 'karoli_szo'], m)) for m in mot],
                      'kapcsolat': [dict(zip(['forras', 'cel', 'id', 'tipus', 'funkcio', 'szint', 'indoklas'], k)) for k in kap]}
        d['kh_db'] = q("select count(*) from kh where igehely=?", v)[0][0]
        d['tsk_db'] = q("select count(*) from tsk where igehely=?", v)[0][0]
        if not reszletes:
            return d
        d['kh'] = [{'tol': a, 'ig': b} for a, b in q("select cel_tol, cel_ig from kh where igehely=?", v)]
        d['tsk'] = [{'cel': a, 'szavazat': b} for a, b in
                    q("select cel_igehely, votes from tsk where igehely=? order by votes desc limit 8", v)]
        d['nevek'] = sorted({n for (n,) in q("select nev from tipnr where igehely=?", v)})
        hu = q("select sorszam, szo, allapot, partner_sorszam, strong from token_karoli where igehely=? and oldal='hu' "
               "order by sorszam", v)
        d['karoli_szavak'] = [{'n': n, 'szo': sz, 'allapot': al, 'par': p, 'strong': norm(s) if s else None}
                              for n, sz, al, p, s in hu]
        mac = defaultdict(list)
        for n, szo, morf, sf, gl in q("select sorszam, szo, morf, szofaj, gloss from token_macula where igehely=? "
                                       "order by xml_id", v):
            mac[n].append({'szo': szo, 'morf': morf, 'szofaj': SZOFAJ.get(sf, sf)})
        er = []
        par_er = {n: p for n, p in q("select sorszam, partner_sorszam from token_karoli where igehely=? and oldal='er'", v)}
        for n, lanc, alak, kiejt, rj in q("select sorszam, strong_lanc, alak, kiejtes, rovid_jelentes from token_eredeti "
                                          "where igehely=? order by sorszam", v):
            reszek = [norm(p) for p in (lanc or '').split('+') if norm(p)]
            fo = next((s for s in reszek if not s.startswith('H9')), None)
            t = {'n': n, 'alak': alak, 'kiejtes': kiejt, 'strong': fo, 'elotag': [s for s in reszek if s.startswith('H9')],
                 'karoli_par': par_er.get(n), 'glossza_hu': glossza.get(fo) if fo else None, 'angol': rj}
            if fo:
                o, p = osztaly(fo, v)
                t['jelentespont'] = {'osztaly': o, **(p or {})}
                t['gyakorisag'] = frek[fo]
                t['ritka'] = frek[fo] < 50
                sz = szotar.get(fo)
                if sz:
                    t['szoto'] = sz[0]
                    t['szofaj'] = sz[1]
            er.append(t)
        d['eredeti'] = er
        d['macula_morf'] = {str(k): v2 for k, v2 in mac.items()}
        d['lxx'] = [{'szo': a, 'lemma': b, 'strong': norm(s)} for a, b, s in
                    q("select szoalak, lemma, strong from lxx_token where karoli_igehely=? order by pozicio", v)]
        return d

    versek1 = [r[0] for r in q("select igehely from vers where konyv='Jón' and fejezet=1 order by vers")]
    versek2 = [r[0] for r in q("select igehely from vers where konyv='Jón' and fejezet=2 order by vers")]
    jon1 = [vers_adat(v, True) for v in versek1]
    jon2 = [vers_adat(v, v in ('Jón 2:3', 'Jón 2:6')) for v in versek2]

    motivumok = {}
    for v in jon1 + jon2:
        for m in v['sajat']['motivum']:
            mid = m['id']
            if mid in motivumok:
                continue
            cim, ui, megh = q("select cim, ui_cimke, meghatarozas from motivumok where id=?", mid)[0]
            helyek = [{'igehely': i, 'funkcio': f, 'szint': sz} for i, f, sz in
                      q("select igehely, funkcio, pardes_szint from elofordulasok where id=? order by rowid", mid)]
            for h in helyek:
                r = q("select karoli_szoveg from vers where igehely=?", h['igehely'].split('-')[0])
                h['szoveg'] = rovid(r[0][0], 140) if r else ''
            kap = [dict(zip(['forras', 'cel', 'tipus', 'funkcio', 'szint', 'indoklas'], k)) for k in
                   q("select forras_igehely, cel_igehely, tipus, funkcio, pardes_szint, indoklas from kapcsolatok where id=?", mid)]
            motivumok[mid] = {'cim': cim, 'ui_cimke': ui, 'kivonat_elso_mondat': rovid(re.split(r'(?<=[.!?])\s', megh or '')[0], 300),
                              'kivonat_forras': 'motivumok.meghatarozas első mondata (a lexikonlap generált kivonata helyett: az ALVIL-001-é ma helyőrző)',
                              'helyek': helyek, 'kapcsolatok': kap}

    # mérési pontok
    oszt = Counter()
    oszt_ritka = Counter()
    for v in jon1:
        for t in v['eredeti']:
            if 'jelentespont' in t:
                o = t['jelentespont']['osztaly']
                oszt[o] += 1
                if t['ritka']:
                    oszt_ritka[o] += 1
    n_szocikk = sum(oszt[k] for k in ('pontos', 'trivialis', 'kozelito'))
    n_funk_kulon = n_szocikk
    meres = {
        'jon1_szavak': dict(oszt),
        'jon1_minden_szo_pontos_triv_pct': round(100 * (oszt['pontos'] + oszt['trivialis']) / (n_szocikk + oszt['funkcio']), 1),
        'jon1_funkcio_kulon_pontos_triv_pct': round(100 * (oszt['pontos'] + oszt['trivialis']) / n_funk_kulon, 1),
        'jon1_kozelito_pct_funkcio_kulon': round(100 * oszt['kozelito'] / n_funk_kulon, 1),
        'jon1_ritka': dict(oszt_ritka),
    }
    kalauz = {
        'jon1': {'versek': len(jon1), 'nevek': sorted({n for v in jon1 for n in v['nevek']}),
                 'sajat_hivatkozas_versek': [v['igehely'] for v in jon1 if v['sajat']['motivum'] or v['sajat']['kapcsolat']],
                 'versszam_elteres': [v['igehely'] for v in jon1 if v.get('versszam', {}).get('elter')],
                 'kh_ossz': sum(v['kh_db'] for v in jon1), 'tsk_ossz': sum(v['tsk_db'] for v in jon1),
                 'ritka_szavak': sorted({(t['strong'], t.get('szoto', ''), t.get('glossza_hu') or '') for v in jon1
                                         for t in v['eredeti'] if t.get('ritka')})},
        'jon2': {'versek': len(jon2),
                 'sajat_hivatkozas_versek': [v['igehely'] for v in jon2 if v['sajat']['motivum'] or v['sajat']['kapcsolat']],
                 'versszam_elteres': [v['igehely'] for v in jon2 if v.get('versszam', {}).get('elter')]},
    }
    ki_adat = {'proveniencia': f'scope=Jón 1, Jón 2 | forras={db} (sqlite_epit.py --mod teljes), naplok/f268_mockup/jonas_kivonat.py | ts=2026-12-07',
               'jon1': jon1, 'jon2': jon2, 'motivumok': motivumok, 'meres': meres, 'kalauz': kalauz}
    s = json.dumps(ki_adat, ensure_ascii=False, indent=1)
    with open(ki, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)
    resz = json.dumps(jon1, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    meres['jon1_reszadat_bajt'] = len(resz)
    meres['jon1_reszadat_gzip_bajt'] = len(gzip.compress(resz, 9))
    print(json.dumps(meres, ensure_ascii=False, indent=1))
    print(json.dumps(kalauz, ensure_ascii=False)[:1500])


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
