#!/usr/bin/env python
"""A vak minta kiértékelése (241 KI23.4): vak/valasz_<n>.tsv × vak/kulcs.tsv × valtozaslista.tsv, és a 66 jelző-javaslat.

  python naplok/BEOLVASZTAS/thayer/vak_kiertekel.py [--ellenoriz]

Kimenet: vak/eredmeny.tsv (csoportonként), vak/rontott.tsv (ahol nem az új alak a jobb), vak/jelzo66_eredmeny.tsv;
ha a vak/valasz_4.tsv és valasz_5.tsv is megvan, a `hu:heber_sorrend` és `hu:filemon` teljes sokaságára (minta és
maradék, `vak/kulcs_teljes.tsv`) vak/eredmeny_teljes.tsv és vak/rontott_teljes.tsv.
"""
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
VAK = os.path.join(ITT, 'vak')


def olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip() and not x.startswith('# ')]
    return [dict(zip(s[0], r + [''] * (len(s[0]) - len(r)))) for r in s[1:]]


def tabla(scope, fej, sorok, forras='vak/valasz_*.tsv, vak/kulcs.tsv'):
    return ('# GENERÁLT: naplok/BEOLVASZTAS/thayer/vak_kiertekel.py — kézzel nem szerkesztendő\n'
            '# scope=%s | forras=%s | ts=2026-12-23\n' % (scope, forras)
            + '\n'.join('\t'.join(str(x) for x in r) for r in [fej] + sorok) + '\n')


def szazalek(a, b):
    return '%d,%d%%' % divmod(a * 1000 // b, 10) if b else '-'


TELJES_OSZTALYOK = ('hu:heber_sorrend', 'hu:filemon')
FORRAS_TELJES = 'vak/valasz_1..5.tsv, vak/kulcs.tsv, vak/kulcs_teljes.tsv, valtozaslista.tsv'


def valasz_olvas(reszek, kulcs):
    valaszok = {}
    for n in reszek:
        for r in olvas(os.path.join(VAK, 'valasz_%d.tsv' % n)):
            if r['sorszam'] in valaszok or r['sorszam'] not in kulcs:
                raise SystemExit('HIBA: ismétlődő vagy ismeretlen sorszám: %s' % r['sorszam'])
            valaszok[r['sorszam']] = r
    hiany = sorted(set(kulcs) - set(valaszok), key=int)
    if hiany:
        raise SystemExit('HIBA: válasz nélküli sor: %d (%s…)' % (len(hiany), hiany[0]))
    return valaszok


def itel(k, v, s):
    regi = k['melyik_a_regi'].strip()
    if regi not in ('A', 'B') or v['jobb'] not in ('A', 'B', 'egyforma', 'nem_eldontheto'):
        raise SystemExit('HIBA: ismeretlen érték: %s %r %r' % (s, regi, v['jobb']))
    return 'uj' if v['jobb'] == {'A': 'B', 'B': 'A'}[regi] else 'regi' if v['jobb'] == regi else v['jobb']


def szamol(c, itelet, v):
    c['minta'] += 1
    c[itelet] += 1
    if itelet == 'uj':
        c['regi_hibas'] += v['masik_hibas'] == 'igen'
        c['hibatlan'] += v['jobb_hibatlan'] == 'igen'


def teljes(ki):
    hianyzo = [n for n in (4, 5) if not os.path.exists(os.path.join(VAK, 'valasz_%d.tsv' % n))]
    if hianyzo:
        print('teljes sokaság: kihagyva, hiányzik a valasz_%s' % ', valasz_'.join(map(str, hianyzo)))
        return
    minta = {r['sorszam']: r for r in olvas(os.path.join(VAK, 'kulcs.tsv'))}
    maradek = {r['sorszam']: r for r in olvas(os.path.join(VAK, 'kulcs_teljes.tsv'))}
    allapot = {r['azon']: r['allapot'] for r in olvas(os.path.join(ITT, 'valtozaslista.tsv'))}
    reszek = (('minta', minta, valasz_olvas((1, 2, 3), minta)), ('maradek', maradek, valasz_olvas((4, 5), maradek)))
    cs, rontott, azonok = collections.defaultdict(collections.Counter), [], collections.Counter()
    for resz, kulcs, valaszok in reszek:
        for s, k in sorted(kulcs.items(), key=lambda x: int(x[0])):
            if k['osztaly'] not in TELJES_OSZTALYOK:
                continue
            v = valaszok[s]
            itelet = itel(k, v, s)
            azonok[k['azon']] += 1
            for r in (resz, 'teljes'):
                szamol(cs[k['osztaly'], r], itelet, v)
            if itelet != 'uj':
                rontott.append([s, k['azon'], k['osztaly'], resz, itelet, allapot[k['azon']], v['alap'], v['indok']])
    teljes_sor = sum(1 for a in azonok if azonok[a] == 1)
    if teljes_sor != len(azonok):
        raise SystemExit('HIBA: a minta és a maradék átfed')
    ossz = sum(1 for r in olvas(os.path.join(ITT, 'valtozaslista.tsv'))
               if r['nyelv'] + ':' + r['osztaly'] in TELJES_OSZTALYOK and r['regi'])
    if ossz != len(azonok):
        raise SystemExit('HIBA: a minta és a maradék nem a teljes sokaság: %d / %d' % (len(azonok), ossz))
    ki['eredmeny_teljes.tsv'] = tabla(
        'a két osztály teljes sokasága (minta + maradék)',
        ['csoport', 'resz', 'sor', 'uj_jobb', 'arany', 'regi_jobb', 'egyforma', 'nem_eldontheto', 'uj_jobb_es_regi_hibas',
         'uj_hibatlan'],
        [[o, r, c['minta'], c['uj'], szazalek(c['uj'], c['minta']), c['regi'], c['egyforma'], c['nem_eldontheto'],
          c['regi_hibas'], c['hibatlan']] for (o, r), c in sorted(cs.items())], FORRAS_TELJES)
    ki['rontott_teljes.tsv'] = tabla('a teljes sokaságban ahol nem az új alak a jobb',
                                     ['sorszam', 'azon', 'osztaly', 'resz', 'itelet', 'allapot', 'alap', 'indok'],
                                     rontott, FORRAS_TELJES)
    print(ki['eredmeny_teljes.tsv'])
    print('rontott sor a teljes sokaságban: %d' % len(rontott))


def main():
    kulcs = {r['sorszam']: r for r in olvas(os.path.join(VAK, 'kulcs.tsv'))}
    valaszok = valasz_olvas((1, 2, 3), kulcs)
    cs, rontott = collections.defaultdict(collections.Counter), []
    for s, k in sorted(kulcs.items(), key=lambda x: int(x[0])):
        v = valaszok[s]
        itelet = itel(k, v, s)
        c = cs[k['nyelv'] + ':' + k['osztaly'] if 'nyelv' in k else k['osztaly']]
        szamol(c, itelet, v)
        if itelet != 'uj':
            rontott.append([s, k['azon'], k['osztaly'], itelet, v['alap'], v['indok']])
    ki = {'eredmeny.tsv': tabla('vak minta csoportonként', ['csoport', 'minta', 'uj_jobb', 'arany', 'regi_jobb', 'egyforma',
                                                            'nem_eldontheto', 'uj_jobb_es_regi_hibas', 'uj_hibatlan'],
                                [[o, c['minta'], c['uj'], szazalek(c['uj'], c['minta']), c['regi'], c['egyforma'],
                                  c['nem_eldontheto'], c['regi_hibas'], c['hibatlan']] for o, c in sorted(cs.items())]),
          'rontott.tsv': tabla('ahol nem az új alak a jobb', ['sorszam', 'azon', 'osztaly', 'itelet', 'alap', 'indok'], rontott)}
    j = {r['sorszam']: r for r in olvas(os.path.join(VAK, 'jelzo66_valasz.tsv'))}
    jk = olvas(os.path.join(VAK, 'jelzo66_kulcs.tsv'))
    if {r['sorszam'] for r in jk} != set(j):
        raise SystemExit('HIBA: a 66 sor nem teljes: %d válasz' % len(j))
    mezok = list(jk[0])
    ki['jelzo66_eredmeny.tsv'] = tabla('66 jelző-javaslat', mezok + ['itelet', 'mas_jelolt', 'indok'],
                                       [[r[m] for m in mezok] + [j[r['sorszam']]['itelet'], j[r['sorszam']]['mas_jelolt'],
                                                                 j[r['sorszam']]['indok']] for r in jk])
    teljes(ki)
    rossz = 0
    for nev, t in ki.items():
        ut = os.path.join(VAK, nev)
        if '--ellenoriz' in sys.argv:
            jo = os.path.exists(ut) and open(ut, encoding='utf-8', newline='').read().replace('\r\n', '\n') == t
            rossz += not jo
            print('%s: %s' % (nev, 'azonos' if jo else 'ELTÉR'))
        else:
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(t)
    print(ki['eredmeny.tsv'])
    print(collections.Counter(r['itelet'] for r in j.values()))
    return 1 if rossz else 0


if __name__ == '__main__':
    sys.exit(main())
