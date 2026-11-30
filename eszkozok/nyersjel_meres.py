"""nyersjel_meres.py — a szótári magyar szöveg nyers jeleinek mérése és besorolása (F0.70, 218c 3. gyökér).

A BDB és a Thayer magyar szakaszszövegében maradt nyers jeleket (páratlan zárójel, „[ET]”, „,;”, betű+szám+görög
tapadás) méri szótáranként és típusonként, pontosan azzal a kapuval, amelyet a lapgenerátor használ
(`lapgen.bemenet.szotar_javitas.nyersjel_hibak`; a B78 javítótábla cseréivel, a megjelenítés előtti zárójel-
javítással). A páratlan zárójelet besorolja: a szócikk angol forrásszövegében is páratlan (`forrasban_is`), vagy csak
a fordításban az (`csak_forditasban`).

Használat:
    python eszkozok/nyersjel_meres.py                      összesítő a két szótárra (proveniencia-sorral)
    python eszkozok/nyersjel_meres.py --szotar Thayer      csak az egyik
    python eszkozok/nyersjel_meres.py --reszlet ut.tsv     a találatok soronként (hely, típus, besorolás)
    python eszkozok/nyersjel_meres.py --plafon ut.json     a mért számok mentése / összevetése (--ellenoriz)

A mérés a repó adatán fut, nem ír a táblákba.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(ESZKOZOK)
sys.path.insert(0, ESZKOZOK)

TIPUSOK = ('ZAROJEL', 'ET', 'VESSZO_PONTOSVESSZO', 'TAPADAS')
_HELY_RX = re.compile(r'^(BDB|Thayer) ([GH]\d{4})(?: (\S+))?: (ZAROJEL|ET|VESSZO_PONTOSVESSZO|TAPADAS)')


def _tipus(sor):
    m = _HELY_RX.match(sor)
    return (m.group(1), m.group(2), m.group(3) or '', m.group(4)) if m else None


def _paros_e(szoveg):
    from lapgen.bemenet.szotar_javitas import zarojel_hibak
    return not zarojel_hibak(szoveg)


def meres(szotarak=('BDB', 'Thayer')):
    """{szótár: {'osszes': n, 'hibas': {Strong: [(típus, kulcs, sor)]}, 'zarojel_besorolas': {Strong: 'forrasban_is'|
    'csak_forditasban'}}} — a gerinc `kartya_fa` / `thayer_fa` kapujával."""
    from lapgen import bemenet
    from lapgen.bemenet import gerinc as gerinc_be
    from lapgen.szamitas import szocikkek as SZ
    from lapgen.szoveg import MotivumId
    b = bemenet.Bemenet(GYOKER)
    g = gerinc_be.gerinc(b)
    forditasok = SZ._Forrasok(b, MotivumId('ISTENTISZT-001')).forditasok
    ki = {}
    for szotar in szotarak:
        if szotar == 'BDB':
            strongok = sorted(g._bdb_sz)
            angol = {s: ' '.join((r.get('szoveg') or '') for r in sorted(g._bdb_sz[s], key=lambda x: int(x['sorszam'])))
                     for s in strongok}
        else:
            szak = g._thayer_szakaszok()
            strongok = sorted(szak)
            angol = {s: ' '.join((r.get('szoveg') or '') for r in sorted(szak[s], key=lambda x: int(x['sorszam'])))
                     for s in strongok}
        hibas, besor = {}, {}
        for s in strongok:
            if szotar == 'BDB':
                g.kartya_fa(s)
            else:
                g.thayer_fa(s, forditasok)
            sorok = g._nyersjel.get((szotar, s), [])
            lista = []
            for sor in sorok:
                t = _tipus(sor)
                if t:
                    lista.append((t[3], t[2], sor))
                else:
                    lista.append(('ZAROJEL', '', sor))
            if lista:
                hibas[s] = lista
                if any(x[0] == 'ZAROJEL' for x in lista):
                    besor[s] = 'csak_forditasban' if _paros_e(angol[s]) else 'forrasban_is'
        ki[szotar] = {'osszes': len(strongok), 'hibas': hibas, 'zarojel_besorolas': besor}
    return ki


def osszesit(m):
    """{szótár: {'osszes', 'hibas_szocikk', 'tipus': {típus: szócikkek száma}, 'zarojel': {besorolás: n}}}"""
    ki = {}
    for szotar, d in m.items():
        tip = {t: 0 for t in TIPUSOK}
        for lista in d['hibas'].values():
            for t in {x[0] for x in lista}:
                tip[t] += 1
        zj = {'forrasban_is': 0, 'csak_forditasban': 0}
        for v in d['zarojel_besorolas'].values():
            zj[v] += 1
        ki[szotar] = {'osszes': d['osszes'], 'hibas_szocikk': len(d['hibas']), 'tipus': tip, 'zarojel': zj}
    return ki


def proveniencia(szotarak):
    try:
        kod = subprocess.run(['git', 'rev-parse', '--short=12', 'HEAD'], cwd=GYOKER, capture_output=True,
                             text=True).stdout.strip()
    except OSError:
        kod = '?'
    return 'scope=%s | forras=eszkozok/nyersjel_meres.py (a lapgen nyersjel-kapuja) | ts=%s | kod@%s' % (
        '+'.join(szotarak), datetime.date.today().isoformat(), kod)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--szotar', choices=('BDB', 'Thayer'))
    ap.add_argument('--reszlet', help='a találatok soronkénti TSV-je ide')
    ap.add_argument('--plafon', help='a mért számok JSON-ja: írja (alapból) vagy --ellenoriz-zel veti össze')
    ap.add_argument('--ellenoriz', action='store_true',
                    help='a --plafon fájlhoz képest egyik szám sem nőhet; nőtt → kilépési kód 1')
    a = ap.parse_args()
    szotarak = (a.szotar,) if a.szotar else ('BDB', 'Thayer')
    m = meres(szotarak)
    ossz = osszesit(m)
    print('# ' + proveniencia(szotarak))
    for szotar, d in ossz.items():
        print('%s: %d / %d szócikk hibás | páratlan zárójel %d (forrásban is %d, csak fordításban %d) | [ET] %d | ,; %d '
              '| tapadás %d' % (szotar, d['hibas_szocikk'], d['osszes'], d['tipus']['ZAROJEL'], d['zarojel']['forrasban_is'],
                                d['zarojel']['csak_forditasban'], d['tipus']['ET'], d['tipus']['VESSZO_PONTOSVESSZO'],
                                d['tipus']['TAPADAS']))
    if a.reszlet:
        with open(a.reszlet, 'w', encoding='utf-8', newline='') as f:
            f.write('szotar\tstrong\tkulcs\ttipus\tbesorolas\treszlet\n')
            for szotar, d in m.items():
                for s, lista in sorted(d['hibas'].items()):
                    for tip, kulcs, sor in lista:
                        bes = d['zarojel_besorolas'].get(s, '') if tip == 'ZAROJEL' else ''
                        f.write('\t'.join((szotar, s, kulcs, tip, bes, sor.replace('\t', ' ').replace('\n', ' '))) + '\n')
    if a.plafon:
        if a.ellenoriz:
            with open(a.plafon, encoding='utf-8') as f:
                regi = json.load(f)
            rossz = []
            for szotar, d in ossz.items():
                r = regi.get(szotar)
                if r is None:
                    continue
                for kulcs, ertek in (('hibas_szocikk', d['hibas_szocikk']),
                                     *(('tipus.' + t, n) for t, n in d['tipus'].items())):
                    kor = r['hibas_szocikk'] if kulcs == 'hibas_szocikk' else r['tipus'][kulcs[6:]]
                    if ertek > kor:
                        rossz.append('%s %s: %d > %d' % (szotar, kulcs, ertek, kor))
            if rossz:
                print('NYERSJEL-VISSZAESÉS: ' + '; '.join(rossz), file=sys.stderr)
                sys.exit(1)
            print('nyersjel-plafon rendben')
        else:
            with open(a.plafon, 'w', encoding='utf-8', newline='') as f:
                json.dump(ossz, f, ensure_ascii=False, indent=1)
                f.write('\n')


if __name__ == '__main__':
    main()
