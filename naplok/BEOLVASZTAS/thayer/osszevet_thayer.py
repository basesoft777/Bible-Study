#!/usr/bin/env python
"""241 KI23.4: a Thayer olvasó által látott szövegének összevetése egy alap-commit és a mai munkafa között (a
`bdb_pr/megjelenites/osszevet.py` logikája a Thayer tábláira); a romlás-jelölteket tételesen kiírja. Táblát nem ír.

  python osszevet_thayer.py --alap <a beírás előtti commit> --ki MAPPA [--gyoker <a beírt klón>]

Három nézet: `lap` (a mai cikk: B78 + normalizáló az alap commit kódjával), `olvaso` (a nyers magyar), `en` (az angol
szakasz). Romlás: (1) elveszett hivatkozás, amelynek versében a címszó áll (TAGNT); ószövetségi helyen minden elveszett;
(2) a TAHOT-ban igazolt héber futam helyén nem igazolt; (3) több hibajel, mint előtte ([ET], árva „>”, páratlan zárójel,
angol névalak, '…' idézőjel); (4) eltűnt „[…]”; (5) a glossza betű szerint más. A névsorban nyitva hagyott sor
(`nyitott_nev_szerint.tsv`) a `dontes` oszlopban szerepel.
"""
import argparse
import collections
import os
import re
import subprocess
import sys
import types

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
KONYVEK = {}
CV = re.compile(r'(?<![\d:])(\d{1,3}):(\d{1,3})(?!\d)')
KNEV = re.compile(r'(?<![\w.])((?:[1-4]\s?)?[A-ZÁÉÍÓÖŐÚÜŰ][A-Za-záéíóöőúüű]{1,10})\.?\s?$')
EN = {'Mat': 'Mt', 'Mar': 'Mk', 'Joh': 'Ján', 'Act': 'ApCsel', 'Rom': 'Róm', '1Co': '1Kor', '2Co': '2Kor', 'Eph': 'Ef',
      'Phi': 'Fil', 'Col': 'Kol', '1Th': '1Thessz', '2Th': '2Thessz', '1Ti': '1Tim', '2Ti': '2Tim', 'Phm': 'Filem',
      'Heb': 'Zsid', 'Jas': 'Jak', '1Pe': '1Pét', '2Pe': '2Pét', '1Jo': '1Ján', '2Jo': '2Ján', '3Jo': '3Ján', 'Jude': 'Júd',
      'Rev': 'Jel'}
USZ = set(EN.values()) | {'Luk', 'Gal', 'Tit'}
VEG = str.maketrans('ךםןףץ', 'כמנפצ')


def sorok(szoveg):
    s = [x.rstrip('\r').split('\t') for x in szoveg.lstrip('\ufeff').split('\n') if x.strip('\r') and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--alap', required=True)
    ap.add_argument('--ki', required=True)
    ap.add_argument('--gyoker', default=os.path.abspath(os.path.join(ITT, '..', '..', '..')))
    a = ap.parse_args()
    gy = a.gyoker

    def regi(ut):
        r = subprocess.run(['git', '-C', gy, 'show', '%s:%s' % (a.alap, ut)], capture_output=True)
        if r.returncode:
            sys.exit('HIBA: nincs %s:%s' % (a.alap, ut))
        return r.stdout.decode('utf-8')

    def mai(ut):
        with open(os.path.join(gy, ut), encoding='utf-8', newline='') as f:
            return f.read()

    tn = types.ModuleType('norm_alap')
    sys.modules['norm_alap'] = tn
    exec(compile(regi('eszkozok/lapgen/bemenet/thayer_normalizalo.py'), 'norm_alap', 'exec'), tn.__dict__)
    sys.path.insert(0, os.path.join(gy, 'eszkozok'))
    sg_regi = types.ModuleType('sg_alap')
    sg_regi.__file__ = os.path.join(gy, 'eszkozok', 'szotari_glossza.py')
    sys.modules['sg_alap'] = sg_regi
    exec(compile(regi('eszkozok/szotari_glossza.py'), 'sg_alap', 'exec'), sg_regi.__dict__)
    import szotari_glossza as SG

    b78 = collections.defaultdict(list)
    for r in sorok(regi('adat/szotar_hu_javitas.tsv')):
        if r['szotar'] == 'Thayer':
            b78[r['strong'], r['kulcs']].append((r['hibas_alak'], r['javitott_alak']))
    if not b78:
        sys.exit('HIBA: 0 Thayer-sor az alap B78 táblájában')

    def hu(szoveg):
        return {('G%04d' % int(r['strong'][1:]), r['jelentes_szam']): r['forditas_hu'] for r in sorok(szoveg)
                if r['szotar'] == 'Thayer' and r['mezo'] == 'forditas_hu' and re.fullmatch(r'sz\d+', r['jelentes_szam'])}

    def en(szoveg):
        return {(r['strong'], 'sz' + r['sorszam']): ((r['jel'] + ' ' + r['szoveg']).strip(), r['utvonal']) for r in sorok(szoveg)}

    hr, hm = hu(regi('adat/forditasok.tsv')), hu(mai('adat/forditasok.tsv'))
    er, em = en(regi('adat/thayer_szakaszok.tsv')), en(mai('adat/thayer_szakaszok.tsv'))
    if set(hr) != set(hm) or set(er) != set(em) or not hr:
        sys.exit('HIBA: a szakaszok kulcsai eltérnek')
    beszur = {(r['strong'], 'sz' + r['sorszam']): r for r in sorok(regi('adat/thayer_forras_javitas.tsv')) if r['allapot'] == 'javitva'}
    cimke = {(r['strong'], r['szakasz']): r['cimke_hu'] for r in sorok(mai('adat/szotar_szakasz_cimke.tsv'))
             if r['szotar'] == 'Thayer' and r['cimke_hu']}

    for r in sorok(mai('konkordancia/Konyv_normalizalo_tabla.tsv')):
        for x in [r['Magyar rövidítés'], r['STEPBible-rövidítés']] + r.get('Forrás-alakok', '').split(','):
            if x.strip():
                KONYVEK.setdefault(x.strip().replace(' ', ''), r['Magyar rövidítés'])
    KONYVEK.update(EN)
    vers = collections.defaultdict(set)
    for r in sorok(mai('konkordancia/TAGNT_kivonat.tsv')):
        vers[r['Igehely']] |= {'G%04d' % int(n) for n in re.findall(r'G0*(\d+)', r['Strong-szám'])}

    def refs(t):
        ki, k = [], ''
        for m in CV.finditer(t):
            x = KNEV.search(t[max(0, m.start() - 14):m.start()])
            if x and x[1].replace(' ', '') in KONYVEK:
                k = KONYVEK[x[1].replace(' ', '')]
            ki.append('%s %s:%s' % (k or '?', m[1], m[2]))
        return collections.Counter(ki)

    def mss(s):
        return ''.join(c for c in s.translate(VEG) if 'א' <= c <= 'ת')

    tahot = collections.defaultdict(str)
    for r in sorok(mai('konkordancia/TAHOT_kivonat.tsv')):
        tahot[r['Igehely']] += mss(r['Ragozott alak'])
    tahot = '|'.join(tahot.values())
    memo = {}

    def igazolt(f):
        if f not in memo:
            memo[f] = f in tahot
        return memo[f]

    def futamok(t):
        return collections.Counter(x for x in (mss(m) for m in re.findall('[\u0590-\u05ff][\u0590-\u05ff\\s]*', t)) if len(x) > 1)

    nev = re.compile(r'(?<!Lex\. )\b(?:%s)\b' % '|'.join(sorted((x for x, y in tn.NEVALAKOK.items() if x != y), key=len, reverse=True)))

    def hibajel(t):
        c = collections.Counter({'[ET]': t.count('[ET]'), 'árva >': len(re.findall(r'(?<=[^\s\-=])>', re.sub(r'<[^<>]*>', '', t))),
                                 'páratlan zárójel': abs(t.count('(') - t.count(')')), 'angol név': len(nev.findall(t)),
                                 "'…'": len(re.findall(r"(?<!\w)'[^'„”]{2,}?'(?!\w)", t))})
        return c

    def betu(g):
        return re.sub(r'[\W_]+', ' ', g or '').strip()

    def jel_(ut):
        if ut in ('fej', 'tagolatlan', 'cim', ''):
            return ''
        r = ut.split('/')
        return ('%s %s' % (r[0] if r[0] != '-' else '', '.'.join(x for x in r[1:] if x and x != '-'))).strip()

    def glossza(M, k, ut, t):
        g = M.thayer_fej_glossza(t) if ut == 'fej' else M.thayer_glossza(jel_(ut), cimke.get((k[0], ut), ''), t)
        return str(g or '')

    nyitott = collections.defaultdict(set)
    for r in sorok(mai('naplok/BEOLVASZTAS/thayer/nyitott_nev_szerint.tsv')):
        nyitott[r['strong'], r['szakasz']].add(r['osztaly'])
    hamis = collections.defaultdict(set)      # a mai cikk hamis cseréi, amelyek szándékosan nem kerültek az adatba
    for r in sorok(mai('naplok/BEOLVASZTAS/thayer/normalizalo_hamis.tsv')):
        m = re.search(r'strong=(G\d+).*jelentes_szam=(sz\d+)', r['kulcs']) or re.search(r'(G\d{4})\W+(sz\d+)', r['kulcs'])
        if not m:
            sys.exit('HIBA: ismeretlen kulcs: ' + r['kulcs'])
        hamis[m[1], m[2]].add(r['fajta'])
    osszevont = {re.search(r'strong=(G\d+)', r['kulcs'])[1]: r['regi_hivatkozas']
                 for r in sorok(mai('naplok/BEOLVASZTAS/thayer/kieso_hivatkozasok.tsv')) if r['fajta'] == 'kieso'}
    lapszoveg, laphiba = {}, set()
    KOTES = {"'…'": {'alaki:idezojel'}, 'angol név': {'alaki:idezojel', 'alaki:nevalak', 'ketseges_nev'}, 'páratlan zárójel': set(),
             'futam': {'heber_sorrend', 'b78:egyeb'}, 'hivatkozas': {'filemon'}, 'glossza': set(), 'jel': {'jel'}}
    ki, elter = [], collections.Counter()

    def fel(nezet, k, fajta, elott, utan):
        d = nyitott.get(k, set()) & KOTES.get(fajta, set())
        ok = ''
        if d:
            ok = 'név szerint nyitott: ' + ','.join(sorted(d))
        elif fajta in ('angol név', "'…'") and k in hamis:
            ok = 'a mai cikk hamis cseréje nem került az adatba (normalizalo_hamis.tsv)'
        elif fajta == 'glossza (csak jel)':
            ok = 'csak jel tér el (kapitányi döntés 6.)'
        elif nezet == 'olvaso' and fajta == 'glossza' and lapszoveg.get(k) is not None and betu(lapszoveg[k]) == betu(utan):
            ok = 'azonos a mai cikk glosszájával'
        elif fajta == 'glossza' and utan.endswith('…') and betu(tn.nevalak(elott)).startswith(betu(utan)):
            ok = 'ugyanaz a szöveg, a hosszabb magyar névalak miatt egy szóval korábban vágva'
        elif nezet == 'olvaso' and fajta == 'futam' and (k, 'futam') not in laphiba:
            ok = 'azonos a mai cikk szórendjével (vak ítélet elfogadta)'
        elif fajta == 'hivatkozas' and osszevont.get(k[0]) == elott:
            ok = 'tartománnyá vonva, a szövegben áll (kieso_hivatkozasok.tsv)'
        if nezet == 'lap':
            laphiba.add((k, fajta))
        ki.append((nezet, k[0], k[1], fajta, elott, utan, ok))

    for k in sorted(set(hr) | set(er)):
        nezetek = []
        if k in hr:
            t = hr[k]
            for x, y in b78.get(k, ()):
                if t.count(x) != 1:
                    sys.exit('HIBA: a B78 sora nem illik az alapra: %s %s' % k)
                t = t.replace(x, y)
            nezetek += [('lap', tn.normalizal(t) if t else t, hm[k]), ('olvaso', hr[k], hm[k])]
        if k in er:
            t = er[k][0]
            if k in beszur:
                b = beszur[k]
                if t.count(b['elotte']) == 1:
                    t = t.replace(b['elotte'], b['elotte'] + b['javitott_alak'])
            nezetek.append(('en', t, em[k][0]))
        for nezet, x, y in nezetek:
            if str(x) == y:
                if nezet == 'lap' and k in er:
                    lapszoveg[k] = glossza(sg_regi, k, er[k][1], x)
                continue
            elter[nezet] += 1
            A, C = refs(x), refs(y)
            # tartománnyá vagy felsorolássá vont hivatkozás nem veszett el: a záró vers a szövegben áll
            el = [q for q in (A - C).elements() if (q.split(' ')[0] in USZ and k[0] in vers[q]) or q.split(' ')[0] not in USZ]
            uj = list((C - A).elements())
            if el and len(el) > sum(1 for q in uj if q.split(' ')[0] not in USZ or k[0] in vers[q]):
                fel(nezet, k, 'hivatkozas', '; '.join(el), '; '.join(uj))
            fa, fb = futamok(x), futamok(y)
            kj, uf = [f for f in (fa - fb).elements() if igazolt(f)], [f for f in (fb - fa).elements() if not igazolt(f)]
            if kj and uf:
                fel(nezet, k, 'futam', ' | '.join(kj), ' | '.join(uf))
            ha, hb = hibajel(x), hibajel(y)
            for n in hb:
                if hb[n] > ha[n]:
                    fel(nezet, k, n, ha[n], hb[n])
            if x.count('[…]') > y.count('[…]'):
                fel(nezet, k, 'jel', x.count('[…]'), y.count('[…]'))
            if nezet != 'en' and k in er:
                if nezet == 'lap':
                    lapszoveg[k] = glossza(sg_regi, k, er[k][1], x)
                g0, g1 = glossza(sg_regi, k, er[k][1], x), glossza(SG, k, er[k][1], y)
                if g0 != g1:
                    fel(nezet, k, 'glossza' if betu(g0) != betu(g1) else 'glossza (csak jel)', g0, g1)
    os.makedirs(a.ki, exist_ok=True)
    with open(os.path.join(a.ki, 'olvasoi_osszevetes.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: naplok/BEOLVASZTAS/thayer/osszevet_thayer.py --alap %s\n' % a.alap)
        for s in [('nezet', 'strong', 'szakasz', 'fajta', 'elott', 'utan', 'dontes')] + ki:
            f.write('\t'.join(re.sub(r'[\t\r\n]+', ' ', str(x)) for x in s) + '\n')
    print('vizsgált: magyar %d, angol %d szakasz; eltérő: %s' % (len(hr), len(er), dict(elter)))
    for (n, fj, d), db in sorted(collections.Counter((s[0], s[3], s[6]) for s in ki).items()):
        print('%s\t%s\t%s\t%d' % (n, fj, d or 'ROMLOTT', db))
    print('romlott hely: %d' % sum(not s[6] for s in ki))


if __name__ == '__main__':
    main()
