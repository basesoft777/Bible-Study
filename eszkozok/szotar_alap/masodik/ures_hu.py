"""F241-KU28.9 (terv 4. pont, DT-F241dpw): az üres magyar BDB-cellák rendezése, a hu_illeszt.py `ures_hatarok` szabályának kísérője.

  ures_hu.py <W> lista            minden mai üres cella sorsa a szabállyal (naplok/SZOTAR_ALAP/masodik/ures_hu.tsv) és az azonosság
  ures_hu.py <W> pontossag        a szabály pontossága a szakaszonként fordított Strongok ismert határain, jelenként
  ures_hu.py <W> kerdes <T>       a nyitva maradt határok modellkérdése a T munkamappába, becsült árral; hívás nincs
  ures_hu.py <W> kuld|allapot <T> [plafon]     a kérések küldése (alapból 0,5 USD fölött nem küld), ill. a válaszok begyűjtése
  ures_hu.py <W> itelet <T>       az elfogadott válaszok az `eszkozok/bdb_jelolt/ures_hatar_itelet.tsv`-be

A szöveg az üres sor előtti cellában áll; a rendezés áthelyezés, új fordítás nincs. Adattáblát nem ír: a `bdb_szakasz_hu.tsv`-t
a hu_illeszt.py állítja elő. TSV: split/join."""
import collections
import json
import math
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ITT, '..', '..', 'bdb_jelolt'))
import hu_illeszt as HU  # noqa: E402

KI = 'naplok/SZOTAR_ALAP/masodik/ures_hu.tsv'
ROVID = 30                                      # ennél nem hosszabb angol cella: többnyire utalósor
OSZLOPOK = ('strong', 'sorszam', 'allapot', 'ok', 'hu_kezdet', 'hu_hossz', 'angol_eleje', 'szoveg_hu')
MODELL = 'claude-opus-5-6'
KAR_TOKEN, KI_TOKEN = 1.25, 180                 # a mérési Batch mért aránya: karakter / bemeneti token, kimeneti token / tétel
AR = 2, 10                                      # USD / millió token, Batch
KORNYEZET, ADAG, IDEZET_MIN = 250, 36000, 15
UTASITAS = """A Brown–Driver–Briggs héber–angol szótár szakaszonként tagolt angol szövegéhez kész magyar fordítás tartozik. A magyar szövegben két szomszédos angol szakasz határa nincs megjelölve; te keresed meg. Nem fordítasz és nem javítasz, csak kijelölöd a helyet.
Minden tételnél kapsz:
- <elozo>: az előző angol szakasz vége; <szakasz>: a keresett angol szakasz eleje. A határ a kettő között van, akár mondat vagy zárójel közepén is;
- <magyar>: a két szakaszt átfogó magyar szövegrész; minden lehetséges határ előtt sorszám áll ⟦1⟧, ⟦2⟧ … alakban.
Válaszd azt a sorszámot, amelynél a keresett szakasz magyar megfelelője kezdődik: ami előtte áll, az <elozo> fordítása, ami utána, a <szakasz>-é. Ha a magyar szórend a két szakasz szövegét összekeverte, vagy a hely nem dönthető el biztosan, a "hely" értéke 0.
Válasz: kizárólag egy JSON-tömb, magyarázat és kódkerítés nélkül, minden tételhez egy elemmel:
[{"id":"…","hely":3,"indok":"egy rövid magyar mondat, legfeljebb tizenkét szó"}]"""


def _strongonkent(sorok):
    ki = collections.OrderedDict()
    for r in sorok:
        ki.setdefault(r['strong'], []).append(r)
    return ki


def betuk(sorok):
    """a Strong összefűzött magyar szövege szóköz nélkül"""
    return ''.join(''.join(r['szoveg_hu'].split()) for r in sorok)


def tablak(W):
    ut = lambda nev: os.path.join(W, 'adat', nev)
    en, regi = _strongonkent(HU.tabla_sorok(ut('bdb_szakaszok.tsv'))), _strongonkent(HU.tabla_sorok(ut('bdb_szakasz_hu.tsv')))
    ford = HU.forditasok(ut('forditasok.tsv'), ut('bdb_szakaszok.tsv'))
    uj = _strongonkent(dict(zip(HU.FEJLEC, r)) for r in HU.general('proba', tabla=ut('bdb_szakaszok.tsv'), ford_ut=ut('forditasok.tsv'))[0])
    return en, regi, ford, uj


def lista(W):
    en, regi, ford, uj = tablak(W)
    nyitott = {x[:2]: x[2] for x in HU.URES_NYITOTT}
    ki, db = [], collections.Counter()
    for st, S in regi.items():
        U = uj[st]
        assert [r['sorszam'] for r in S] == [r['sorszam'] for r in U], st
        # semmi nem vész el és nem kettőződik: az új cellák szövege egymás után pontosan a teljes fordítás, és azonos a maival
        assert betuk(U) == ''.join(ford[st]['forditas_hu'].split()) == betuk(S), 'a magyar szöveg eltér: ' + st
        for i, (a, b) in enumerate(zip(S, U)):
            if a['szoveg_hu']:
                assert a['hu_kezdet'] == b['hu_kezdet'] and a['szoveg_hu'].startswith(b['szoveg_hu']) and b['szoveg_hu'], (st, a['sorszam'])
                db['a szöveg vége átkerült a következő sorba'] += a['szoveg_hu'] != b['szoveg_hu']
                continue
            angol = en[st][i]['szoveg']
            if i == 0 or not angol.strip():
                continue
            m = re.search(r'; a sor kezdete: ([^|]*?)\) \| ts=', b['proveniencia'])
            ok = m.group(1) if m else nyitott.get((st, a['sorszam']), 'nem vizsgált sor')
            ki.append((st, a['sorszam'], 'rendezve' if b['szoveg_hu'] else 'nyitott', ok, b['hu_kezdet'], b['hu_hossz'], angol[:60], b['szoveg_hu']))
            db['30 jel fölött' if len(angol) > ROVID else 'rövid angol', ki[-1][2]] += 1
    with open(os.path.join(W, KI), 'w', encoding='utf-8', newline='') as g:
        g.write('# proveniencia: scope=adat/bdb_szakasz_hu.tsv %d üres cellája, címsor nélkül | forras=hu_illeszt.py ures_hatarok az adat/forditasok.tsv '
                '`teljes` sorain; masodik/ures_hu.py | ts=2026-12-30\n' % len(ki))
        g.write('\n'.join('\t'.join(x) for x in [OSZLOPOK] + ki) + '\n')
    hibak = HU.hatar_hibak(sum(en.values(), []), sum(uj.values(), []))
    print('üres cella %d; %s' % (len(ki), dict(db)))
    for (a, o), n in collections.Counter(x[2:4] for x in ki).most_common():
        print('  %4d %s: %s' % (n, a, o))
    print('%d Strong összefűzött magyar szövege betűre azonos a maival és a fordítással; határkapu: %d hiba' % (len(regi), len(hibak)), hibak[:3])


def pontossag(W):
    """a szabály minden belső határon, ahol a valódi hely ismert (a Strong szakaszonként, `sz<n>` sorokban van fordítva)"""
    en, regi, _ford, _uj = tablak(W)
    jo, ossz, nem, minta = collections.Counter(), collections.Counter(), 0, collections.defaultdict(list)
    for st, S in regi.items():
        if S[0]['kategoria'] != 'szakasz' or len(S) < 3:
            continue
        hu, valodi = '', []
        for r in S:
            valodi.append(len(hu))
            hu += r['szoveg_hu'].strip() + ' '
        angol, kezdet = HU.angol_szoveg(en[st])
        par = HU.tanu_parok(angol, hu)
        for i in range(2, len(S)):
            p, ok = HU.ures_hatar(angol, hu, kezdet[i], HU.ures_res(par, kezdet[i], len(angol), len(hu)))
            if p is None:
                nem += 1
                continue
            a, b = sorted((p, valodi[i]))
            ossz[ok] += 1
            jo[ok] += not hu[a:b].strip()
            if hu[a:b].strip():
                minta[ok].append('%s %s: %s‖%s‖%s' % (st, S[i]['sorszam'], hu[max(0, a - 15):a], hu[a:b], hu[b:b + 15]))
    for ok, n in ossz.most_common():
        print('%6d / %6d %5.1f%% %s' % (jo[ok], n, 100 * jo[ok] / n, ok), minta[ok][:3])
    print('összesen %d / %d (%.2f%%); nem dönt %d' % (sum(jo.values()), sum(ossz.values()), 100 * sum(jo.values()) / sum(ossz.values()), nem))


def helyek(hu, a, b):
    """a lehetséges határok az a..b részben: minden szó eleje, a hozzá tapadt nyitó írásjellel"""
    return [m.start() for m in re.finditer(r'\S+', hu) if a <= m.start() <= b]


def tetelek(W):
    en, _regi, ford, _uj = tablak(W)
    ki = []
    for st, sorszam, ok in HU.URES_NYITOTT:
        i = [r['sorszam'] for r in en[st]].index(sorszam)
        hu = ford[st]['forditas_hu']
        angol, kezdet = HU.angol_szoveg(en[st])
        res = HU.ures_res(HU.tanu_parok(angol, hu), kezdet[i], len(angol), len(hu))
        if res is None:
            continue
        a, b = res[1], res[3]
        hely, magyar, elozo = helyek(hu, a, b), '', max(0, a - KORNYEZET)
        for n, p in enumerate(hely, 1):
            magyar += hu[elozo:p] + '⟦%d⟧' % n
            elozo = p
        ki.append(dict(id='%s/%s' % (st, sorszam), ok=ok, hely=hely, hu_sha=HU.sha256_bajtok([hu.encode('utf-8')]),
                       elozo=angol[max(0, kezdet[i] - KORNYEZET):kezdet[i]], szakasz=angol[kezdet[i]:][:KORNYEZET], magyar=magyar + hu[elozo:b + KORNYEZET]))
    return ki


def kerdes(W, T):
    os.makedirs(T, exist_ok=True)
    S, ker, m = tetelek(W), [], ADAG
    for x in S:
        blokk = '<tetel id="%s">\n<elozo>…%s</elozo>\n<szakasz>%s…</szakasz>\n<magyar>…%s…</magyar>\n</tetel>' % (x['id'], x['elozo'], x['szakasz'], x['magyar'])
        if m + len(blokk) > ADAG:
            ker.append([])
            m = 0
        ker[-1].append(blokk)
        m += len(blokk)
    ker = [dict(id='ures-%03d' % i, szoveg='\n'.join(x)) for i, x in enumerate(ker)]
    json.dump(S, open(T + '/tetelek.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(ker, open(T + '/keresek.json', 'w', encoding='utf-8'), ensure_ascii=False)
    be = math.ceil(sum(len(x['szoveg']) + len(UTASITAS) for x in ker) / KAR_TOKEN)
    usd = (be * AR[0] + len(S) * KI_TOKEN * AR[1]) / 1e6
    json.dump(usd, open(T + '/becsles.json', 'w'))
    print('tétel %d, kérés %d, várt bemenet %d, kimenet %d token, várt ár %.3f USD (%s, Batch; a mérési Batch arányaiból, hívás nélkül)' % (
        len(S), len(ker), be, len(S) * KI_TOKEN, usd, MODELL))


def halozat(T, p, plafon):
    import alap as AL
    I = AL.I
    I.UTASITAS, I.AR, I.MAXT = UTASITAS, {MODELL: AR}, 32000
    if p == 'kuld' and json.load(open(T + '/becsles.json')) > plafon:
        sys.exit('a várt ár a plafon fölött')
    I.halozat(T, p, [MODELL, 0, 1000] if p == 'kuld' else [])


def idezet(hu, p, a, b):
    """a `p` helyen kezdődő legrövidebb, legalább IDEZET_MIN jeles szövegrész, amely az a..b kezdőhelyek közt egyszer áll"""
    for n in range(IDEZET_MIN, 200):
        x = hu[p:p + n]
        if sum(a <= m.start() <= b for m in re.finditer('(?=%s)' % re.escape(x), hu)) == 1:
            return x
    return None


def itelet(W, T):
    import alap as AL
    V = AL.I.valaszok(T)[MODELL]
    _en, _regi, ford, _uj = tablak(W)
    ki, db = [], collections.Counter()
    for x in json.load(open(T + '/tetelek.json', encoding='utf-8')):
        st, sorszam = x['id'].split('/')
        hu, o = ford[st]['forditas_hu'], V.get(x['id'], {})
        n = o.get('hely')
        if HU.sha256_bajtok([hu.encode('utf-8')]) != x['hu_sha']:
            db['a magyar szöveg a kérdés óta változott'] += 1
        elif not isinstance(n, int) or not 1 <= n <= len(x['hely']):
            db['a modell nem döntött'] += 1
        else:
            q = idezet(hu, x['hely'][n - 1], x['hely'][0], x['hely'][-1])
            db['ítélet' if q else 'nincs egyedi idézet'] += 1
            ki += [(st, sorszam, q)] if q else []
    with open(os.path.join(W, *HU.URES_ITELET_UT.split('/')), 'w', encoding='utf-8', newline='') as g:
        g.write('# proveniencia: scope=a hu_illeszt.py `ures_hatarok` szabályával nyitva maradt üres sorok | forras=%s Message Batches (szotar_alap/masodik/'
                'ures_hu.py kerdes) | ts=2026-12-30\n' % MODELL)
        g.write('\n'.join('\t'.join(x) for x in [('strong', 'sorszam', 'kezdet_idezet')] + ki) + '\n')
    print(dict(db))


if __name__ == '__main__':
    W, p, *arg = sys.argv[1:]
    if p in ('kuld', 'allapot'):
        halozat(arg[0], p, float(arg[1]) if len(arg) > 1 else 0.5)
    else:
        {'lista': lista, 'pontossag': pontossag, 'kerdes': kerdes, 'itelet': itelet}[p](W, *arg)
