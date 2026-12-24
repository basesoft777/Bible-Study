"""listak.py — (1) a tervező 1102 és a KI23.21 1161 sorának soronkénti összevetése okkal (`elteres_1102_1161.tsv`); (2) a K2 kapu név
szerinti listája az üres magyar cellákról (`eszkozok/bdb_jelolt/ures_magyar_lista.tsv`). F241-KI23.21. Futtatás: python listak.py NAP
"""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
sys.path[:0] = [os.path.join(GYOKER, 'eszkozok', 'bdb_jelolt'), os.path.join(GYOKER, 'eszkozok')]
import bdb_folytatas as F  # noqa: E402
import folytatas_jelolt as J  # noqa: E402


def olvas(rel):
    return J.tabla_olvas(os.path.join(GYOKER, *rel.split('/')))


def k(x):
    return x['strong'], x['sorszam']


def main():
    ts = sys.argv[1]
    szak = {k(r): r for r in olvas(J.TABLA)}
    jel = {k(x): x for x in olvas(J.JELOLTEK)}
    ki21 = {k(x): x for x in olvas(J.KI23_21)}
    terv = {k(x): x['tipus'] for x in olvas(J.TERVEZO)}
    hamis = {kk for kk, x in ki21.items() if x['osztaly'] == 'hamis'}
    ki, c = [], collections.Counter()
    for kk in sorted((set(terv) | hamis) - (set(terv) & hamis), key=lambda x: (x[0], int(x[1]))):
        r, p = szak[kk], szak[(kk[0], str(int(kk[1]) - 1))]
        if kk in terv:
            hol, o = 'csak_tervezo', ki21.get(kk, {}).get('osztaly', 'nincs_a_listan')
            ok = {'utalosor': 'önálló utalósor („X see Y”): a tervező szabálya csak a kezdőjelet nézte',
                  'valodi_bekezdes': 'a KI23.21 szerint valódi bekezdés vagy új címszó; a kezdőjel magában nem bizonyíték',
                  'hamis_ellenorzendo': 'a KI23.21 is hamisnak gyanítja, de ellenőrzendőnek hagyta'}.get(o, 'a KI23.21 osztálya: ' + o)
        else:
            hol = 'csak_ki23_21'
            if r['jelolo'] != 'bekezdes':
                ok = 'a tervező csak `bekezdes` jelölőjű sort számolt (ez: %s)' % r['jelolo']
            elif not re.match(r'^[a-z,;)\]\d]', r['szoveg']):
                ok = 'a sor törzsnévvel, nagybetűvel vagy héberrel nyit; a tervező szabálya csak számot és kisbetűt nézett'
            elif re.match(r'^\d', r['szoveg']):
                ok = 'a szám után nem írásjel áll; a tervező szabálya írásjelet kért'
            elif re.search(r'[.;—:!?]\)?$', p['szoveg'].strip()):
                ok = 'az előző sor írásjellel zárul; a tervező szabálya nyitott mondatvéget kért'
            else:
                ok = 'a tervező egyik szabálya sem illik rá'
        j = jel.get(kk)
        itelet = '%s%s' % (j['osztaly'], '' if j['ok'] == '-' else ' (%s)' % j['ok']) if j else 'nincs a jelöltek közt'
        c[hol, ok, itelet] += 1
        ki.append('\t'.join((kk[0], kk[1], hol, terv.get(kk, '-'), ki21.get(kk, {}).get('osztaly', '-'), itelet, ok,
                             F.teljes_szoveg(p)[-50:].strip(), r['szoveg'][:60].strip())))
    print('közös %d, eltérő %d' % (len(set(terv) & hamis), len(ki)))
    for x, n in c.most_common():
        print('  %4d  %s' % (n, ' | '.join(x)))
    J._ir(os.path.join(ITT, 'elteres_1102_1161.tsv'),
          ['# proveniencia: scope=a két lista szimmetrikus különbsége | forras=%s + %s + %s | ts=%s' % (J.TERVEZO, J.KI23_21, J.JELOLTEK, ts),
           'strong\tsorszam\thol\ttervezo\tki23_21\titelet\tok\telozo_vege\teleje'] + ki)
    # K2
    hatar = {k(x): x for x in olvas('naplok/F241_KI23_21/hatar_lista.tsv')}
    hu = {k(r): r for r in olvas('adat/bdb_szakasz_hu.tsv')}
    beirva = F.OSZLOP in next(iter(szak.values()))
    okok = {'utalosor': 'önálló utalósor; a magyar az előző sorban áll', 'cimszo_folytatas': 'a címszó folytatása; a magyar az előző sorban áll',
            'valodi_bekezdes': 'valódi bekezdés jelölő nélkül; a magyar az előző sorban áll', 'megjegyzes': 'megjegyzés jelölő nélkül; a magyar az előző sorban áll',
            'jeloletlen_igeto': 'jelöletlen igetörzs; a magyar az előző sorban áll', 'valodi_alcimszo': 'alcímszó; a magyar az előző sorban áll',
            'valodi_szakasz': 'valódi szakasz; a magyar az előző sorban áll', 'hamis': 'folytatás, de a jelhez nincs elég bizonyíték; a magyar az előző sorban áll',
            'hamis_ellenorzendo': 'folytatásgyanús, ellenőrzendő; a magyar az előző sorban áll'}
    ki, c = [], collections.Counter()
    for kk, r in szak.items():
        h = hu.get(kk)
        if h is None or h['szoveg_hu'].strip() or r['utvonal'] == 'cim' or r.get(F.OSZLOP):
            continue
        j = jel.get(kk)
        if j and j['osztaly'] in F.JELEK and not beirva:
            allapot, fajta, ok = F.VARHATO, 'folytatas', 'a `folytatas` jel beírása megszünteti'
        elif kk in hatar and hatar[kk]['uj_hossz'] not in ('', '0'):
            allapot, fajta, ok = F.VARHATO, 'hatar', 'a határ helyretétele (tábla-újragenerálás) megszünteti'
        else:
            fajta = ki21.get(kk, {}).get('osztaly', '')
            allapot, ok = F.NYITOTT, okok.get(fajta, '')
            if not ok:
                raise SystemExit('indok nélküli üres cella: %s %s (%s)' % (kk + (fajta,)))
        c[allapot, fajta] += 1
        ki.append('\t'.join((kk[0], kk[1], allapot, fajta, ok)))
    print('üres magyar cella címsor nélkül: %d; %s' % (len(ki), dict(c)))
    J._ir(os.path.join(GYOKER, *F.URES_LISTA_UT.split('/')),
          ['# proveniencia: scope=az üres `szoveg_hu` cellák, címsor nélkül | forras=adat/bdb_szakasz_hu.tsv + %s + %s | ts=%s | GENERÁLT: '
           'naplok/F241_KI23_21_JELOLES/listak.py' % (J.JELOLTEK, J.KI23_21, ts), '\t'.join(F.LISTA_OSZLOPOK)] + ki)


if __name__ == '__main__':
    main()
