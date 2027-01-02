#!/usr/bin/env python
"""241 KI23.4: a Thayer versszám-átváltások táblája (`adat/thayer_versszam_atvaltas.tsv`, SEMA 2.NN).

  python naplok/BEOLVASZTAS/thayer/versszam_tabla.py [--ts <nap>] [--ellenoriz]

A futásidejű fogyasztók (vers_jelentes.py, lapgen) csak a generált táblát olvassák; a naplok/ alatti bemeneteket ez a
szkript. Sorai:
  szamozas     `osz_szamozas_atvaltas.tsv` `irhato` + `atvaltas` sorai;
  nincs_link   ugyanott az `irhato` + `nincs_link` sorok (üres karoli_vers);
  hamis_vers   a csereterv `versszam` osztálya (13 hamis „:1” versszám; a be_versszam.tsv a két nyitott G2007, G2409 nélkül);
  hamis_filemon G1487 55. szakasz (a tábla Filem 1:18-at mond, a helyes Fil 1:18).
A `nyitott` és a `valtozatlan` sor nem kerül be. A B minta mondatrészei a `kiiras_minta.tsv` `egyszer` soraiból.
"""
import argparse
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))
sys.path.insert(0, os.path.join(GY, 'eszkozok', 'thayer_jelolt'))
import vers_jelentes as V  # noqa: E402

KI = os.path.join(GY, 'adat', 'thayer_versszam_atvaltas.tsv')
FEJLEC = ['strong', 'sorszam', 'szakasz', 'fajta', 'thayer_szam', 'thayer_uj', 'karoli_vers', 'cikk_alak',
          'mondatresz_ma', 'mondatresz_uj', 'proveniencia']
NYITOTT_HAMIS = ('G2007', 'G2409')
HAMIS_FILEMON = ('G1487', '55', 'Filem 1:18', 'Fil 1:18')


def tsv(nev):
    """[dict] a napló-mappa egy TSV-jéből, `#` sorok nélkül."""
    with open(os.path.join(ITT, nev), encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip('\r') and not x.startswith('#')]
    return [dict(zip(s[0], r + [''] * (len(s[0]) - len(r)))) for r in s[1:]]


def sorok(ts):
    """A tábla sorai (listák) a FEJLEC rendjében."""
    nyers, _stat = V.general(ts, tabla={})
    ix = {(r[0], r[1]): r for r in nyers}
    kk = V.karoli_kulcsok()

    def szam(r):
        return '%s %s:%s' % (r[3], r[4], r[5])

    def keres(strong, szakasz, regi):
        h = [r for r in nyers if r[0] == strong and r[2] == szakasz and szam(r) == regi]
        if len(h) != 1:
            raise SystemExit('%s szakasz %s %s: %d sor (1 kellene)' % (strong, szakasz, regi, len(h)))
        return h[0]

    mondat = {r['sorkulcs']: (r['mondatresz_ma'], r['mondatresz_uj']) for r in tsv('kiiras_minta.tsv')
              if r['minta'] == 'egyszer'}
    ki, latott = {}, set()

    def add(r, fajta, thayer_uj, karoli, cikk, ma=('', '')):
        kulcs = (r[0], r[1])
        if kulcs in ki:
            raise SystemExit('kettős kulcs: %s:%s' % kulcs)
        if karoli and karoli not in kk:
            raise SystemExit('%s:%s: nem létező Károli-vers: %s' % (kulcs + (karoli,)))
        ki[kulcs] = [r[0], r[1], r[2], fajta, szam(r), thayer_uj, karoli, cikk, ma[0], ma[1],
                     'scope=%s:%s | forras=naplok/BEOLVASZTAS/thayer/versszam_tabla.py | ts=%s' % (r[0], r[1], ts)]

    for a in tsv('osz_szamozas_atvaltas.tsv'):
        if not a['allapot'].startswith('irhato') or a['teendo'] not in ('atvaltas', 'nincs_link'):
            continue
        s, n = a['sorkulcs'].split(':')
        r = ix[(s, n)]
        if szam(r) != a['thayer_szam'] or r[6] != a['mai'] or r[2] != a['szakasz']:
            raise SystemExit('%s: a lista (%s, %s) és a tábla (%s, %s) eltér' % (a['sorkulcs'], a['thayer_szam'],
                                                                             a['mai'], szam(r), r[6]))
        m = mondat.get(a['sorkulcs'], ('', ''))
        latott.add(a['sorkulcs'])
        if a['teendo'] == 'atvaltas':
            add(r, 'szamozas', '', a['uj'], a['cikk_alak'], m)
        else:
            add(r, 'nincs_link', '', '', a['cikk_alak'], m)
    if set(mondat) - latott:
        raise SystemExit('B mintás sor a listán kívül: %s' % sorted(set(mondat) - latott))

    hamis = [c for c in tsv('irhato_csereterv.tsv') if c['ok'] == 'versszam' and c['tabla'] == 'adat/forditasok.tsv']
    jegyzek = {(b['strong'], b['nalunk'], b['csv_vers']) for b in tsv('be_versszam.tsv') if b['strong'] not in NYITOTT_HAMIS}
    for c in hamis:
        reszek = dict(x.split('=', 1) for x in c['kulcs'].split('|'))
        s, sz = reszek['strong'], reszek['jelentes_szam'][2:]
        if (s, c['regi'], c['uj']) not in jegyzek:
            raise SystemExit('a csereterv versszám-sora nincs a be_versszam listán: %s %s' % (s, c['regi']))
        jegyzek.discard((s, c['regi'], c['uj']))
        add(keres(s, sz, c['regi']), 'hamis_vers', c['uj'], c['uj'], '')
    if jegyzek:
        raise SystemExit('be_versszam sor a cseretervben nincs: %s' % sorted(jegyzek))

    s, sz, regi, uj = HAMIS_FILEMON
    add(keres(s, sz, regi), 'hamis_filemon', uj, uj, '')
    return [ki[k] for k in sorted(ki, key=lambda k: (k[0], int(k[1])))]


def fajl_szoveg(adatok, ts):
    fej = ['# GENERÁLT: naplok/BEOLVASZTAS/thayer/versszam_tabla.py --ts %s — kézzel nem szerkesztendő (241 KI23.4; '
           'séma: adat/SEMA.md, thayer_versszam_atvaltas.tsv).' % ts,
           '# forras: naplok/BEOLVASZTAS/thayer/{osz_szamozas_atvaltas,kiiras_minta,be_versszam,irhato_csereterv}.tsv '
           '+ a vers_jelentes.py átkulcsolás előtti sorai',
           '\t'.join(FEJLEC)]
    return '\n'.join(fej + ['\t'.join(s) for s in adatok]) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ts')
    ap.add_argument('--ellenoriz', action='store_true')
    a = ap.parse_args()
    ts = a.ts
    if not ts and a.ellenoriz:
        with open(KI, encoding='utf-8') as f:
            ts = f.readline().split('--ts ')[1].split()[0]
    ts = ts or '2026-12-24'
    adatok = sorok(ts)
    db = {}
    for s in adatok:
        db[s[3]] = db.get(s[3], 0) + 1
    print('sor: %d %s; mondatrészes: %d' % (len(adatok), db, sum(bool(s[8]) for s in adatok)))
    szoveg = fajl_szoveg(adatok, ts)
    if a.ellenoriz:
        with open(KI, encoding='utf-8', newline='') as f:
            if f.read() != szoveg:
                print('ELTÉR: %s' % KI)
                return 1
        print('azonos: %s' % KI)
        return 0
    with open(KI, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
    print('írva: %s' % KI)
    return 0


if __name__ == '__main__':
    sys.exit(main())
