"""Offline-terv mérése, 1. rész: a mai olvasó által renderelt lapok mérete (OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30).

Mit mér (csak olvas, a repóba nem ír; a kimenet a megadott TSV):
- minden fejezet-lap (`OldalGyar.fejezet_lap`, alapréteg), könyvenként: nyers bájt és gzip -9;
- szókártyák (`szo_fragment`) seedelt mintán, héber és görög külön, blokkonként (a `_blokk_lista` lehallgatásával),
  és a teljes Strong-állományra felszorozva;
- verspanelek (`vers_resz`, minden fül) seedelt mintán, blokkonként, a versek számára felszorozva;
- a tanulmány-lapok (`tanulmany_lap`) mind.

Futtatás (a WSL venv-jével, mert a jinja2/Flask csak ott van; a DB a WSL-natív példány, csak olvasva):
  cd eszkozok/olvaso_szerver && ~/pardes/eszkozok/olvaso_szerver/.venv/bin/python ../../naplok/OLVASO_OFFLINE_meres_lapok.py \
      --db ~/pardes/pardes.db --kiadas kereskedelmi --minta 250 --kimenet /tmp/offline_lapok.tsv
"""
import argparse
import gzip
import os
import random
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

SZERVER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'eszkozok', 'olvaso_szerver')
sys.path.insert(0, os.path.abspath(SZERVER))

import adatbazis  # noqa: E402
import hozzaferes  # noqa: E402
import oldalak  # noqa: E402

SEED = 20261130


def gz(b):
    return len(gzip.compress(b, 9))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True)
    ap.add_argument('--kiadas', default='kereskedelmi')
    ap.add_argument('--minta', type=int, default=250)
    ap.add_argument('--kimenet', required=True)
    ap.add_argument('--fejezetek', default='mind', help="'mind' vagy 'nem'")
    a = ap.parse_args()
    ts = time.strftime('%Y-%m-%dT%H:%M:%S')
    prov = 'scope=olvaso_lapok kiadas=%s | forras=%s (meta.epites_ts=%%s) | ts=%s' % (a.kiadas, a.db, ts)
    hozz = hozzaferes.Hozzaferes.betolt()
    gyar = oldalak.OldalGyar(adatbazis.Adatbazis(a.db, a.kiadas), hozz)
    prov = prov % gyar.kozos.meta.get('epites_ts', '?')
    szint = hozz.szint()
    sorok = []          # (csoport, kulcs, db, nyers, gzip, megjegyzes)

    # --- 1. fejezet-lapok ---------------------------------------------------------------------------------------------
    if a.fejezetek == 'mind':
        t0 = time.time()
        ossz_n = ossz_r = ossz_g = 0
        konyv_gz = []
        for kk, slug, nev, _ in gyar.kozos.konyvek:
            n = r = g = 0
            egyben = []
            for fej, _ in gyar.kozos.fejezet_szam[kk]:
                html = gyar.fejezet_lap(slug, fej, None, oldalak.ALAP_RETEG, szint, '', '', '/%s/%d' % (slug, fej)).encode('utf-8')
                n += 1
                r += len(html)
                g += gz(html)
                egyben.append(html)
            kg = gz(b''.join(egyben))           # a könyv egy csomagban (a lapok közti ismétlés is tömörül)
            sorok.append(('fejezet_lap', slug, n, r, g, 'konyv_egy_csomagban_gzip=%d' % kg))
            konyv_gz.append(kg)
            ossz_n += n
            ossz_r += r
            ossz_g += g
            print('%s: %d fejezet, %.1f MB nyers, %.2f MB gzip (lapon), %.2f MB gzip (könyv egyben) [%.0f s]'
                  % (slug, n, r / 1e6, g / 1e6, kg / 1e6, time.time() - t0), flush=True)
        sorok.append(('fejezet_lap', 'OSSZESEN', ossz_n, ossz_r, ossz_g, 'konyvenkent_egyben_gzip=%d' % sum(konyv_gz)))

    con = gyar.con()
    # --- 2. szókártyák mintán, blokkonként ----------------------------------------------------------------------------
    elfogott = []
    eredeti = gyar._blokk_lista

    def lehallgat(oldal, K, sz):
        r = eredeti(oldal, K, sz)
        elfogott.extend((b.id, len(h.encode('utf-8'))) for b, h in r)
        return r
    gyar._blokk_lista = lehallgat

    rnd = random.Random(SEED)
    for nyelv in ('H', 'G'):
        mind = [s for (s,) in con.execute("select strong from strong_szotar where strong like ? order by strong", (nyelv + '%',))]
        minta = rnd.sample(mind, min(a.minta, len(mind)))
        elfogott.clear()
        r = g = ok = 0
        for s in minta:
            try:
                h = gyar.szo_fragment(s, szint).encode('utf-8')
            except oldalak.NemTalalhato:
                continue
            ok += 1
            r += len(h)
            g += gz(h)
        szorzo = len(mind) / ok if ok else 0
        sorok.append(('szokartya_minta', nyelv, ok, r, g, 'strong_osszes=%d; becsult_osszes_nyers=%d; becsult_osszes_gzip=%d'
                      % (len(mind), r * szorzo, g * szorzo)))
        blokk = {}
        for bid, n in elfogott:
            blokk.setdefault(bid, [0, 0])
            blokk[bid][0] += 1
            blokk[bid][1] += n
        for bid, (db, n) in sorted(blokk.items(), key=lambda x: -x[1][1]):
            sorok.append(('szokartya_blokk', '%s:%s' % (nyelv, bid), db, n, '', 'becsult_osszes_nyers=%d' % (n * szorzo)))
        print('szókártya %s: %d minta, átlag %.1f KB nyers, %.1f KB gzip' % (nyelv, ok, r / max(ok, 1) / 1e3, g / max(ok, 1) / 1e3), flush=True)

    # --- 3. verspanelek mintán, blokkonként ---------------------------------------------------------------------------
    versek = [ig for (ig,) in con.execute('select igehely from vers order by sorrend')]
    minta = rnd.sample(versek, min(a.minta, len(versek)))
    elfogott.clear()
    r = g = ok = 0
    for ig in minta:
        kk, hely = ig.rsplit(' ', 1)
        f, v = hely.split(':')
        if kk not in gyar.kozos.slug:
            continue
        try:
            html = gyar.vers_fragment(gyar.kozos.slug[kk], int(f), int(v), szint).encode('utf-8')
        except oldalak.NemTalalhato:
            continue
        ok += 1
        r += len(html)
        g += gz(html)
    szorzo = len(versek) / ok if ok else 0
    sorok.append(('verspanel_minta', 'mind', ok, r, g, 'vers_osszes=%d; becsult_osszes_nyers=%d; becsult_osszes_gzip=%d'
                  % (len(versek), r * szorzo, g * szorzo)))
    blokk = {}
    for bid, n in elfogott:
        blokk.setdefault(bid, [0, 0])
        blokk[bid][0] += 1
        blokk[bid][1] += n
    for bid, (db, n) in sorted(blokk.items(), key=lambda x: -x[1][1]):
        sorok.append(('verspanel_blokk', bid, db, n, '', 'becsult_osszes_nyers=%d' % (n * szorzo)))
    print('verspanel: %d minta, átlag %.1f KB nyers, %.1f KB gzip' % (ok, r / max(ok, 1) / 1e3, g / max(ok, 1) / 1e3), flush=True)
    gyar._blokk_lista = eredeti

    # --- 4. tanulmány-lapok -------------------------------------------------------------------------------------------
    try:
        tidk = [t for (t,) in con.execute('select tanulmany_id from tanulmany_szoveg order by 1')]
    except Exception:
        tidk = []
    for tid in tidk:
        try:
            h = gyar.tanulmany_lap(tid, oldalak.ALAP_RETEG, szint, '/tanulmany/' + tid).encode('utf-8')
        except oldalak.NemTalalhato:
            continue
        sorok.append(('tanulmany_lap', tid, 1, len(h), gz(h), ''))

    with open(a.kimenet, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# ' + prov + '\n')
        f.write('\t'.join(('csoport', 'kulcs', 'db', 'nyers_bajt', 'gzip_bajt', 'megjegyzes')) + '\n')
        for s in sorok:
            f.write('\t'.join(str(x) for x in s) + '\n')
    print('kész:', a.kimenet)


if __name__ == '__main__':
    main()
