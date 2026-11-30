"""Offline-terv mérése, 3. rész: mi az alapszótár, és mennyi magyar van benne (OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30, „Mi az alapszótár?”).

Az integrátor kérdése (a szerkesztőtől, 2026-11-30): „Nincs tisztázva - mi az alapszótár?”. A szkript a szókártya alapmezőinek
lefedettségét méri Strong-számonként, héber és görög külön, két halmazon: (1) a Strong-szótár minden száma, (2) a bibliai
szövegben ténylegesen előforduló számok (`token_strong`). A kártya fejsorának alapjelentését a mai olvasó saját függvénye
(`blokkok.alapjelentes`, DT-F213a tartalék-sorrend) adja, így a „magyar / angol / nincs” arány az, amit az olvasó ma mutat.
Utána méri a javasolt ingyenes alapszótár-csomagot (fejsor + alapjelentés), és a „BDB/Thayer rövid jelentés” egy lehetséges
alakját (a fejsor és a legfelső szintű jelentéspontok első 120-120 karaktere) magyarul és angolul.

Csak olvas; a kimenet a megadott TSV. Futtatás a WSL venv-jével (a jinja2 miatt), az olvasó-szerver könyvtárából:
  ~/pardes/eszkozok/olvaso_szerver/.venv/bin/python ../../naplok/OLVASO_OFFLINE_meres_alapszotar.py --db ~/pardes/pardes.db \
      --kimenet /tmp/offline_alapszotar.tsv
"""
import argparse
import gzip
import os
import re
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

SZERVER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'eszkozok', 'olvaso_szerver')
sys.path.insert(0, os.path.abspath(SZERVER))

import adatbazis  # noqa: E402
import blokkok  # noqa: E402
import hozzaferes  # noqa: E402
import oldalak  # noqa: E402

FELSO = re.compile(r'^(fej|-/\d+/-)$')      # a fejsor és a legfelső szintű jelentéspontok útvonala (pl. `fej`, `-/3/-`)


def gz(b):
    return len(gzip.compress(b, 9))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True)
    ap.add_argument('--kiadas', default='kereskedelmi')
    ap.add_argument('--kimenet', required=True)
    a = ap.parse_args()
    ts = time.strftime('%Y-%m-%dT%H:%M:%S')
    gyar = oldalak.OldalGyar(adatbazis.Adatbazis(a.db, a.kiadas), hozzaferes.Hozzaferes.betolt())
    con = gyar.con()
    prov = 'scope=alapszotar_lefedettseg kiadas=%s | forras=%s (meta.epites_ts=%s) | ts=%s' % (a.kiadas, a.db, gyar.kozos.meta.get('epites_ts', '?'), ts)

    szotar = {s: (szoto, kie, szf, jel) for s, szoto, kie, szf, jel in
              con.execute('select strong, szoto, kiejtes, szofaj, jelentes from strong_szotar')}
    szovegben = {s for (s,) in con.execute('select distinct strong from token_strong') if s}
    gl_h = {s for (s,) in con.execute("select distinct strong from glosszak_heber_hu where fo='igen' and coalesce(glossza_hu,'')<>''")}
    gl_g = {s for (s,) in con.execute("select distinct strong from forditasok where szotar='TBESG' and mezo='glosszak_hu' "
                                      "and coalesce(allapot,'')<>'elavult' and coalesce(forditas_hu,'')<>''")}
    tbesg_en = {s for (s,) in con.execute("select strong from tbesg where coalesce(gloss,'')<>''")}
    bdb_hu = {s for (s,) in con.execute("select distinct strong from bdb_szakasz_hu where coalesce(szoveg_hu,'')<>'' and utvonal not in ('cim')")}
    bdb_en = {s for (s,) in con.execute("select distinct strong from bdb_szakaszok where coalesce(szoveg,'')<>''")}
    th_hu = {s for (s,) in con.execute("select distinct strong from forditasok where szotar='Thayer' and coalesce(allapot,'')<>'elavult' and coalesce(forditas_hu,'')<>''")}
    th_en = {s for (s,) in con.execute("select distinct strong from thayer_szakaszok where coalesce(szoveg,'')<>''")}

    sorok = []
    alap_csomag = []
    for nyelv in ('H', 'G'):
        mind = sorted(s for s in szotar if s.startswith(nyelv))
        for halmaz_nev, halmaz in (('strong_szotar', mind), ('szovegben', [s for s in mind if s in szovegben])):
            n = len(halmaz)

            def ar(pred):
                k = sum(1 for s in halmaz if pred(s))
                return k, n

            mezok = [
                ('szoto', ar(lambda s: bool(szotar[s][0]))),
                ('kiejtes', ar(lambda s: bool(szotar[s][1]))),
                ('szofaj', ar(lambda s: bool(szotar[s][2]))),
                ('angol_rovid_jelentes (Strong-szótár)', ar(lambda s: bool(szotar[s][3]))),
                ('magyar_glossza', ar(lambda s: s in (gl_h if nyelv == 'H' else gl_g))),
            ]
            if nyelv == 'G':
                mezok.append(('angol_glossza (TBESG)', ar(lambda s: s in tbesg_en)))
                mezok.append(('thayer_angol', ar(lambda s: s in th_en)))
                mezok.append(('thayer_magyar', ar(lambda s: s in th_hu)))
            else:
                mezok.append(('bdb_angol', ar(lambda s: s in bdb_en)))
                mezok.append(('bdb_magyar', ar(lambda s: s in bdb_hu)))
            for mezo, (k, nn) in mezok:
                sorok.append((nyelv, halmaz_nev, mezo, k, nn, '%.1f' % (100.0 * k / nn if nn else 0), prov))

        # az olvasó fejsor-alapjelentése a teljes Strong-szótárra (a mai függvény, minden forrás engedve)
        forras_db = {}
        forras_db_szov = {}
        for s in mind:
            K = oldalak.Kontekst(con, gyar.kozos, strong=s)
            try:
                al = blokkok.alapjelentes(K, True, True, True)
            except Exception as ex:        # mért hiba, nem állítja meg a mérést
                al = {'szoveg': '', 'nyelv': 'hiba:%s' % type(ex).__name__, 'forras': 'hiba'}
            kulcs = 'nincs' if not al else '%s/%s' % (al['nyelv'], al['forras'])
            forras_db[kulcs] = forras_db.get(kulcs, 0) + 1
            if s in szovegben:
                forras_db_szov[kulcs] = forras_db_szov.get(kulcs, 0) + 1
            szoto, kie, szf, _ = szotar[s]
            alap_csomag.append('\t'.join((s, szoto or '', kie or '', szf or '', (al or {}).get('szoveg', '') or '', (al or {}).get('nyelv', '') or '')))
        for kulcs, k in sorted(forras_db.items(), key=lambda x: -x[1]):
            sorok.append((nyelv, 'strong_szotar', 'fejsor_alapjelentes=' + kulcs, k, len(mind), '%.1f' % (100.0 * k / len(mind)), prov))
        nsz = sum(forras_db_szov.values())
        for kulcs, k in sorted(forras_db_szov.items(), key=lambda x: -x[1]):
            sorok.append((nyelv, 'szovegben', 'fejsor_alapjelentes=' + kulcs, k, nsz, '%.1f' % (100.0 * k / nsz if nsz else 0), prov))
        print(nyelv, 'fejsor:', forras_db, flush=True)

    # csomagméretek
    b = ('\n'.join(alap_csomag) + '\n').encode('utf-8')
    sorok.append(('*', 'csomag', 'alapszotar_fejsor (szótő, kiejtés, szófaj, alapjelentés + nyelve)', len(b), gz(b), 'nyers/gzip bájt', prov))

    def rovid(sql, nev):
        egy = {}
        for s, ut, sz in con.execute(sql):
            if FELSO.match(ut or '') and sz:
                egy.setdefault(s, []).append(sz.strip()[:120])
        bb = ('\n'.join('%s\t%s' % (s, ' | '.join(v)) for s, v in sorted(egy.items())) + '\n').encode('utf-8')
        sorok.append(('*', 'csomag', nev, len(bb), gz(bb), 'nyers/gzip bájt; %d szó' % len(egy), prov))
    rovid('select strong, utvonal, szoveg_hu from bdb_szakasz_hu order by strong, cast(sorszam as integer)', 'bdb_rovid_magyar (fejsor + felső jelentéspontok, 120 kar.)')
    rovid('select strong, utvonal, szoveg from bdb_szakaszok order by strong, cast(sorszam as integer)', 'bdb_rovid_angol (fejsor + felső jelentéspontok, 120 kar.)')
    rovid('select strong, utvonal, szoveg from thayer_szakaszok order by strong, cast(sorszam as integer)', 'thayer_rovid_angol (fejsor + felső jelentéspontok, 120 kar.)')

    with open(a.kimenet, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(('nyelv', 'halmaz', 'mezo', 'van', 'osszes', 'szazalek', 'proveniencia')) + '\n')
        for s in sorok:
            f.write('\t'.join(str(x) for x in s) + '\n')
    for s in sorok:
        print('\t'.join(str(x) for x in s[:6]))


if __name__ == '__main__':
    main()
