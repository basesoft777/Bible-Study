"""F241-KU28.9 (terv 4. pont, DT-F241dpu): az üres magyar BDB-cellák szövegének helye: ures_hu.py <W> [--tabla <ki.tsv>]

Az üres cella szövege nem hiányzik: az `adat/forditasok.tsv` `teljes` sorában megvan, és az illesztő (hu_illeszt.py) a
szócikk egy előző sorában hagyta. A szkript megkeresi, hol kezdődik ott az üres sor szövege, és elkészíti a betöltő listát
(naplok/SZOTAR_ALAP/masodik/ures_hu.tsv). A betöltés áthelyezés: a szöveg az előző cellából átkerül, nem kettőződik; a Strong
összefűzött magyar szövege karakterre azonos marad (ellenőrizve). Új fordítás nem készül. A határ két tanúja a hu_illeszt.py
`tanu_szakaszok` illesztése (igehely, héber szó); csak az egyértelmű határ `betoltheto`.

Próba: az `adat/bdb_szakasz_hu.tsv` nem íródik (generált tábla, a 26. szabály a generátorral veti össze). `--tabla`: a betöltött
tábla egy másik útra, próbának. TSV: split/join."""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ITT, '..', '..', 'bdb_jelolt'))
import hu_illeszt as HU  # noqa: E402

KI = 'naplok/SZOTAR_ALAP/masodik/ures_hu.tsv'
ROVID = 30                                      # ennél nem hosszabb angol cella: címsor, jel; nem számít hiányzónak
OSZLOPOK = ('strong', 'sorszam', 'allapot', 'ok', 'forras_sorszam', 'hu_kezdet', 'hu_hossz', 'angol_eleje', 'szoveg_hu')
BETU = re.compile(r'[^\W_]')
NYITO = '([{„“'


def cimke_nelkul(s):
    return re.sub(r'<[^>]+>', '', s)


def farok_fej(sorok, i):
    """(az i. sor előtti szöveg az utolsó tanú után, az i. sor szövege az első tanúig); tanú nélküli sornál a teljes szöveg"""
    elott, sajat = (cimke_nelkul('%s %s' % (sorok[j]['jel'], sorok[j]['szoveg'])).strip() for j in (i - 1, i))
    a, b = HU.tanujelek(elott), HU.tanujelek(sajat)
    return elott[a[-1][2]:] if a else elott, sajat[:b[0][1]] if b else sajat, bool(a), bool(b)


def hatar(sorok, i, hu, lo, hi):
    """(az i. sor kezdete a magyar szövegben vagy None, ok). `lo`, `hi`: az előző tanú vége és a következő kezdete"""
    farok, fej, a, b = farok_fej(sorok, i)
    if not b:
        return None, 'a sorban nincs igehely vagy héber szó'
    if not a:
        return None, 'az előző sorban nincs igehely vagy héber szó'
    if lo > hi:
        return None, 'a tanúk sorrendje eltér'
    koz = hu[lo:hi]
    if not BETU.search(fej):                    # a sor tanúval nyit: a nyitó zárójel még az övé
        p = hi
        while p > lo and hu[p - 1] in NYITO:
            p -= 1
        if BETU.search(farok) or not BETU.search(koz):
            return p, 'a sor tanúval nyit'
        return None, 'a két tanú közt a magyarban szöveg áll, az angolban nem'
    if not BETU.search(farok):                  # az előző sor tanúval zár: az utána álló írásjel még az övé
        p = lo
        while p < hi and not BETU.match(hu[p]) and hu[p] not in NYITO:
            p += 1
        return (p, 'az előző sor tanúval zár') if BETU.search(koz) else (None, 'a sor eleje hiányzik a magyarból')
    veg = farok.rstrip()[-1:]                   # mindkét oldalon szöveg: az előző sor záró írásjele, ha a közben egyszer áll
    if veg in '.;:)' and koz.count(veg) == 1 and farok.count(veg) == 1 and veg not in fej:
        p = lo + koz.index(veg) + 1
        while p < hi and hu[p].isspace():
            p += 1
        return p, 'az előző sor záró írásjele („%s”)' % veg
    return None, 'a két tanú közt mindkét sor szövege áll, a határ nem egyértelmű'


def tolt(sorok, hu, sorok_hu):
    """{i: (állapot, ok, forrássor, kezdet, szöveg)} egy Strong üres celláira; `sorok_hu` a tábla sorai (helyben módosulnak)"""
    szak = HU.tanu_szakaszok(sorok, hu)
    ures = [i for i, r in enumerate(sorok_hu) if i and not r['szoveg_hu'] and sorok[i]['szoveg'].strip()]
    kezdet = {i: int(r['hu_kezdet']) for i, r in enumerate(sorok_hu) if r['hu_kezdet'] and r['szoveg_hu']}
    ki, uj = {}, {}
    for i in ures:
        p, ok = hatar(sorok, i, hu, *szak[i])
        elozo = max((x for j, x in list(kezdet.items()) + list(uj.items()) if j < i), default=None)
        koveto = min((x for j, x in kezdet.items() if j > i), default=len(hu))
        if p is not None and (elozo is None or not elozo < p < koveto):
            p, ok = None, 'a határ nem az előző és a következő kitöltött sor közé esik'
        if p is None:
            ki[i] = 'nyitott', ok, '', '', ''
        else:
            uj[i] = p
            ki[i] = 'betoltheto', ok
    minden = sorted({**kezdet, **uj}.items(), key=lambda x: x[1])
    for n, (i, p) in enumerate(minden):
        v = minden[n + 1][1] if n + 1 < len(minden) else len(hu)
        szoveg = hu[p:v].strip().replace('\t', ' ').replace('\n', ' ')
        if i in uj:
            ki[i] += sorok[max(j for j in kezdet if kezdet[j] < p)]['sorszam'], p, szoveg
        elif szoveg != sorok_hu[i]['szoveg_hu'] and not sorok_hu[i]['szoveg_hu'].startswith(szoveg):
            raise AssertionError((sorok[i]['strong'], i))
        sorok_hu[i].update(szoveg_hu=szoveg, hu_kezdet=str(p), hu_hossz=str(len(szoveg)))
    return ki


def main(W, tabla=None):
    csoport = lambda ut: {k: v for k, v in _strongonkent(HU.tabla_sorok(os.path.join(W, 'adat', ut))).items()}
    en, hu_t = csoport('bdb_szakaszok.tsv'), csoport('bdb_szakasz_hu.tsv')
    ford = HU.forditasok(os.path.join(W, 'adat', 'forditasok.tsv'), os.path.join(W, 'adat', 'bdb_szakaszok.tsv'))
    osszeg = lambda sorok: ''.join(''.join(r['szoveg_hu'].split()) for r in sorok)
    elott = HU.hatar_hibak(sum(en.values(), []), sum(hu_t.values(), []))
    ki, rovid = [], 0
    for st, sorok_hu in hu_t.items():
        sorok = en[st]
        assert [r['sorszam'] for r in sorok] == [r['sorszam'] for r in sorok_hu], st
        if all(r['szoveg_hu'] for r in sorok_hu[1:]):
            continue
        regi = osszeg(sorok_hu)
        for i, x in sorted(tolt(sorok, ford[st]['forditas_hu'], sorok_hu).items()):
            if len(sorok[i]['szoveg']) <= ROVID:
                rovid += 1
            ki.append((st, sorok[i]['sorszam'], x[0], x[1], x[2], str(x[3]), str(len(x[4]) or ''), sorok[i]['szoveg'][:60], x[4]))
        assert osszeg(sorok_hu) == regi, 'a Strong magyar szövege változott: ' + st
    with open(os.path.join(W, KI), 'w', encoding='utf-8', newline='') as g:
        g.write('# proveniencia: scope=adat/bdb_szakasz_hu.tsv %d üres cellája, címsor nélkül | forras=adat/forditasok.tsv `teljes` sorai, '
                'hu_illeszt.py tanu_szakaszok; masodik/ures_hu.py | ts=2026-12-30\n' % len(ki))
        g.write('\n'.join('\t'.join(x) for x in [OSZLOPOK] + ki) + '\n')
    hosszu = [x for x in ki if len(next(r['szoveg'] for r in en[x[0]] if r['sorszam'] == x[1])) > ROVID]
    utana = HU.hatar_hibak(sum(en.values(), []), sum(hu_t.values(), []))
    print('üres cella %d, ebből %d jelnél hosszabb angollal %d' % (len(ki), ROVID, len(hosszu)))
    print('  30 fölött:', dict(collections.Counter(x[2] for x in hosszu)), '| rövid:', dict(collections.Counter(x[2] for x in ki if x not in hosszu)))
    for (a, o), n in collections.Counter((x[2], x[3]) for x in hosszu).most_common():
        print('  %4d %s: %s' % (n, a, o))
    print('határkapu hibái a betöltés előtt %d, utána %d; a Strongok összefűzött magyar szövege változatlan' % (len(elott), len(utana)), utana[:3])
    if tabla:
        assert os.path.realpath(tabla) != os.path.realpath(os.path.join(W, 'adat', 'bdb_szakasz_hu.tsv')), 'a generált tábla nem írható'
        with open(tabla, 'w', encoding='utf-8', newline='') as g:
            g.write('\n'.join('\t'.join(x) for x in [HU.FEJLEC] + [[r[o] for o in HU.FEJLEC] for s in hu_t.values() for r in s]) + '\n')


def _strongonkent(sorok):
    ki = collections.OrderedDict()
    for r in sorok:
        ki.setdefault(r['strong'], []).append(r)
    return ki


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[3] if sys.argv[2:3] == ['--tabla'] else None)
