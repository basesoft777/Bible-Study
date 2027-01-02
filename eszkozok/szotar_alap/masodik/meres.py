"""F241-KU28.9: a modell-ítélet mérése a végleges alapon (a mért tanú számai).

meres.py <W> <T> ar <api> | epit <api> | kuld | allapot | ert [ki] | osszesit [ki]

T: munkamappa (tetelek.json, keresek.json, batchek.tsv, a válaszok). `ar`: a teljes alap ítéletének várható ára; `epit`: hat
fajta × 80 sor és 40 csali, a két korábbi mintával átfedés nélkül; `kuld`: egy Message Batch, a PLAFON alatt; `allapot`: kilépés 0,
ha kész (9, ha nem); `ert`: hozam, csalik, költség, két vak munkalap és a kulcsuk; `osszesit`: a két ellenőri ítélettáblából
a mérési napló (MERES.md) a `mert_tanuk.tsv` szabálya szerint. `ki`: kimeneti mappa (alapból naplok/SZOTAR_ALAP/masodik).
Adattáblát nem ír. TSV: split/join."""
import collections
import datetime
import json
import os
import random
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alap as AL  # noqa: E402
import cserelista as CS  # noqa: E402
import kerdes as K  # noqa: E402
import proba100 as P  # noqa: E402
B, I = AL.B, AL.I

FAJTAK = ('kodtoredek', 'kotojel', 'rovidites_jel', 'betucsere', 'szorend', 'egyeb')
MAG, N_FAJTA, N_CSALI = 20261235, 80, 20          # 20 elrontott javítás és 20 elrontott jó szöveg
N_ELL = 54                                        # fajtánként ennyi elfogadott sor megy ellenőrzésre (a két lapra fele-fele)
PLAFON = 2.0                                      # USD, a mérésre
AR_MINTA = 40                                     # ennyi véletlen kérés tokenszámlálása a teljes árhoz
INDOK_NYERESEG = 18.7                             # token/tétel: a próba átlag 18 szavas indokai tizenkét szóra vágva
PROBA_REV = '16d0e22c3'                           # a 100 soros próba commitja (az akkori alap.tsv-hez)
LAP_SZAKASZ, LAP_VERS = 1500, 6                   # az ellenőr bővebb környezetet lát, mint a modell
ITELETEK = ('A', 'B', 'egyik_sem', 'nem_eldontheto')
KULCS = ('tid', 'lap', 'fajta', 'uj_betu', 'lelet', 'strong', 'sorszam', 'mai', 'uj', 'bizonyitek', 'indok')
ELLENOR = ('tid', 'itelet', 'jobb', 'indok')
EREDMENY = ('tid', 'csoport', 'fajta', 'lelet', 'strong', 'sorszam', 'mai', 'uj', 'itelet', 'bizonyitek', 'indok')
FEJ = """# F241-KU28.9: vak ellenőrzés, %d. lap (%d tétel)

A Brown–Driver–Briggs (BDB) digitális szövegének egyes helyei. Mindegyik helyhez két szövegváltozat tartozik: az egyik a mai szöveg, a másik egy javaslat; hogy melyik melyik, nem látszik, a sorrend véletlen. **A kulcsot (`meres_kulcs.tsv`), a `meres_itelet.tsv`-t és a másik lapot a saját ítéletek előtt nem szabad megnyitni.**

Tételenként: melyik a **hibátlan** szótári szöveg a ⟦HELY⟧ helyén? Betűről betűre kell nézni: héber magánhangzójel, dágés, maqqéf, összetapadt szavak, zárójelpár, szórend, a szomszéd szakasz szélén már ott álló szó, a BDB rövidítései, számok, átírásjelek. A versek (TAHOT) és a Sefaria szövege bizonyíték, de nem mérce: a szótár rövidíthet vagy más alakot is írhat, a Sefaria tévedhet.

Kimenet: `%s`, tabbal tagolt UTF-8, első sora: `%s`, utána tételenként egy sor.
- `itelet`: `A` vagy `B` (ez a változat hibátlan, a másik hibás); `egyik_sem` (mindkettőben van hiba); `nem_eldontheto` (az adatból nem dönthető el, vagy mindkettő egyformán jó).
- `jobb`: csak `egyik_sem` esetén `A` vagy `B`, a kevésbé hibás; ha egyforma, és minden más esetben `-`.
- `indok`: egy rövid magyar mondat, tabulátor nélkül.

*proveniencia: scope=a modell által elfogadott sorok a rögzített magú mintából (mag=%d) | forras=eszkozok/szotar_alap/masodik/meres.py ert; TAHOT, Sefaria-BDB helyi archívum | ts=%s*
"""


def ma():
    return datetime.date.today().isoformat()


def kimenet_atlag(T):
    """a 100 soros próba mért kimeneti tokenje tételenként, a tizenkét szavas indok számlálóval mért megtakarításával"""
    be = kim = n = 0
    for s in open(T + '/batchek.tsv').read().split('\n'):
        for l in open('%s/%s.jsonl' % (T, s.split('\t')[0]), encoding='utf-8').read().split('\n') if s else ():
            if l and json.loads(l)['result']['type'] == 'succeeded':
                m = json.loads(l)['result']['message']
                kim += m['usage']['output_tokens']
                n += ''.join(z.get('text', '') for z in m['content']).count('"itelet"')
    return kim / n - INDOK_NYERESEG


def tokenek(ker):
    """[bemeneti token] kérésenként, a szolgáltató számlálójával (nem kerül pénzbe)"""
    import concurrent.futures
    with concurrent.futures.ThreadPoolExecutor(K.SZALAK) as p:
        return list(p.map(lambda x: I.api('POST', '/count_tokens', json=I.torzs(K.MODELL, x)).json()['input_tokens'], ker))


def ar(be, kim):
    return (be * K.AR_ELO[0] + kim * K.AR_ELO[1]) / 2e6


def teljes_ar(W, API, T):
    A = AL.Alap(W, API)
    sorok = AL.t(W + AL.KI + 'alap.tsv')
    K.epit(T, [K.tetel(A, r) for r in sorok])
    ker = json.load(open(T + '/keresek.json', encoding='utf-8'))
    m = random.Random(MAG).sample(ker, min(AR_MINTA, len(ker)))
    be = sum(tokenek(m)) / sum(len(x['szoveg']) for x in m) * sum(len(x['szoveg']) for x in ker)
    kim = kimenet_atlag(os.path.dirname(T.rstrip('/')) + '/kerdes') * len(sorok)
    print('teljes ítélet: %d tétel, %d kérés, bemenet %.0f, kimenet %.0f token, %.2f USD' % (len(sorok), len(ker), be, kim, ar(be, kim)))


def volt(W):
    """a 420-as és a 100-as minta jelzései (a csalik alapjai is)"""
    ki = {r['lelet'] for r in AL.t(W + '/naplok/SZOTAR_ALAP/itelet/itelet.tsv')}
    regi = {r['lelet'] for r in AL.t(W + AL.KI + 'proba100.tsv')}
    s = [x.split('\t') for x in subprocess.run(['git', '-C', W, 'show', PROBA_REV + ':' + AL.KI[1:] + 'alap.tsv'], capture_output=True,
                                               check=True).stdout.decode('utf-8').split('\n') if x and x[0] != '#']
    return ki | {i for x in s[1:] if x[0] in regi for i in x[1].split(';')} | {i.split('+')[0] for i in regi}


def epit(W, API, T):
    A = AL.Alap(W, API)
    regi = volt(W)
    sorok = [r for r in AL.t(W + AL.KI + 'alap.tsv') if not regi & set(r['leletek'].split(';'))]
    rng = random.Random(MAG)
    minta = []
    for f in FAJTAK:
        S = [r for r in sorok if r['fajta'] == f]
        print(f, 'húzható', len(S))
        minta += rng.sample(S, N_FAJTA)
    huzott = {r['id'] for r in minta}
    cs = P.csalik(A, [r for r in sorok if r['id'] not in huzott], rng, N_CSALI)
    assert len(minta) == N_FAJTA * len(FAJTAK) and len(cs) == 2 * N_CSALI

    def egy(r, uj, csoport, fajta):
        c, s = A.cel[r['strong'], r['sorszam']], int(r['kezdet'])
        e = s + len(r['regi'])
        b, j = max(0, s - LAP_SZAKASZ), min(len(c), e + LAP_SZAKASZ)
        return dict(K.tetel(A, r, uj), csoport=csoport, fajta=fajta, strong=r['strong'], sorszam=r['sorszam'], leletek=r.get('leletek', ''),
                    lap=dict(szakasz=('…' if b else '') + c[b:s] + '⟦HELY⟧' + c[e:j] + ('…' if j < len(c) else ''),
                             versek=['%s: %s' % v for v in K.versek(A, r, c, s, e, uj, LAP_VERS)]))
    tetelek = [egy(r, r['uj'], 'minta', r['fajta']) for r in minta] + [
        egy(r, x, 'csali', 'jo_szoveg' if r['id'][0] == 'C' else 'elrontott_javitas') for r, x in cs]
    rng.shuffle(tetelek)
    K.epit(T, tetelek)
    be = sum(tokenek(json.load(open(T + '/keresek.json', encoding='utf-8'))))
    kim = kimenet_atlag(os.path.dirname(T.rstrip('/')) + '/kerdes') * len(tetelek)
    json.dump(ar(be, kim), open(T + '/becsles.json', 'w'))
    print('csali', dict(collections.Counter(x['fajta'] for x in tetelek if x['csoport'] == 'csali')),
          'bemenet %d, várt kimenet %.0f token, várt ár %.2f USD' % (be, kim, ar(be, kim)))


def kuld(T):
    """egy Batch a megválaszolatlan kérésekre; a hiányzó válaszokat egy második hívás pótolja"""
    if os.path.exists(T + '/batchek.tsv'):
        K.epit(T, json.load(open(T + '/tetelek.json', encoding='utf-8')))
    elif json.load(open(T + '/becsles.json')) > PLAFON:
        sys.exit('a várt ár a plafon fölött')
    n = len(json.load(open(T + '/keresek.json', encoding='utf-8')))
    if n:
        I.halozat(T, 'kuld', [K.MODELL, 0, n])


def lap_tetel(x, a, b):
    ki = ['## %s (%s)' % (x['tid'], x['cimszo']), '']
    if x['elozo']:
        ki += ['> **Az előző szakasz vége:** …' + x['elozo'], '']
    ki += ['> **Szakasz:** ' + x['lap']['szakasz'], '']
    if x['koveto']:
        ki += ['> **A következő szakasz eleje:** ' + x['koveto'] + '…', '']
    ki += ['- A: `%s`' % a, '- B: `%s`' % b, '', '**Versek (TAHOT):**', ''] + (['- ' + v for v in x['lap']['versek']] or ['- nincs'])
    return '\n'.join(ki + ['', '**Sefaria (tévedhet):** ' + (x['sefaria'] or 'nincs'), ''])


def ert(W, T, KI):
    tetelek = json.load(open(T + '/tetelek.json', encoding='utf-8'))
    V = K.valaszok(T)
    hiany = [x['tid'] for x in tetelek if V[x['tid']][2] == 'nincs érvényes válasz']
    print('tétel', len(tetelek), 'válasz nélkül', len(hiany), '(pótlás: `kuld`, majd `allapot`)' if hiany else '')
    for f in ('elrontott_javitas', 'jo_szoveg'):
        S = [x for x in tetelek if x['csoport'] == 'csali' and x['fajta'] == f]
        at = [x for x in S if V[x['tid']][0] == 'elfogad']
        print('csali, %s: elutasítva %d/%d' % (f, len(S) - len(at), len(S)))
        for x in at:
            print('   ÁTMENT', x['tid'], x['cimszo'], repr(x['mai']), '->', repr(x['uj']), V[x['tid']][1:])
    rng = random.Random(MAG + 1)
    lapok, kulcs = ([], []), []
    print('| fajta | minta | elfogadva | hozam | ellenőrzésre |')
    for f in FAJTAK:
        S = [x for x in tetelek if x['csoport'] == 'minta' and x['fajta'] == f]
        E = sorted((x for x in S if V[x['tid']][0] == 'elfogad'), key=lambda x: x['tid'])
        m = rng.sample(E, min(N_ELL, len(E)))
        for i, x in enumerate(m):
            lapok[i % 2].append(x)
        print('| %s | %d | %d | %.0f%% | %d%s |' % (f, len(S), len(E), 100 * len(E) / max(1, len(S)), len(m),
                                                    '' if len(m) >= B.MERT_VAK_MIN else ' (%d alatt: nem lehet tanú)' % B.MERT_VAK_MIN))
    os.makedirs(KI, exist_ok=True)
    for i, S in enumerate(lapok, 1):
        rng.shuffle(S)
        ki = [FEJ % (i, len(S), 'naplok/SZOTAR_ALAP/masodik/meres_ellenor_%d.tsv' % i, '\\t'.join(ELLENOR), MAG, ma())]
        for x in S:
            betu = rng.choice('AB')
            ki.append(lap_tetel(x, *((x['uj'], x['mai']) if betu == 'A' else (x['mai'], x['uj']))))
            kulcs.append(dict(x, lap=i, uj_betu=betu, bizonyitek=V[x['tid']][1], indok=V[x['tid']][2]))
        open('%s/meres_lap_%d.md' % (KI, i), 'w', encoding='utf-8', newline='').write('\n'.join(ki).rstrip() + '\n')
        print('%d. lap: %d tétel' % (i, len(S)), dict(collections.Counter(x['fajta'] for x in S)))
    pro = '# proveniencia: scope=alap.tsv, hat fajta × %d sor és %d csali, mag=%d | forras=%s Message Batches (szotar_alap/masodik/meres.py) | ts=%s\n' % (
        N_FAJTA, 2 * N_CSALI, MAG, K.MODELL, ma())
    I.tsv(KI + '/meres_kulcs.tsv', KULCS, kulcs, pro)
    I.tsv(KI + '/meres_itelet.tsv', EREDMENY, [dict(x, itelet=V[x['tid']][0], bizonyitek=V[x['tid']][1], indok=V[x['tid']][2]) for x in tetelek], pro)
    _be, _kim, usd = K.koltseg(T)
    n = len(AL.t(W + AL.KI + 'alap.tsv'))
    print('a teljes ítélet ára a mért költségből: %d sor, %.2f USD' % (n, usd / len(tetelek) * n))


def osszesit(KI):
    """a két ellenőri táblából fajtánként (helyes, összes, rontás), és a mérési napló; „helyes”: az ellenőr szerint az új alak hibátlan"""
    kulcs = AL.t(KI + '/meres_kulcs.tsv')
    it, baj = {}, []
    for lap in ('1', '2'):
        kell = {r['tid'] for r in kulcs if r['lap'] == lap}
        for r in AL.t(KI + '/meres_ellenor_%s.tsv' % lap):
            ures = r.get('jobb') or '-'
            if r['tid'] not in kell or r['tid'] in it or r['itelet'] not in ITELETEK or ures not in ('A', 'B', '-'):
                baj.append('%s. lap, %s: ismeretlen vagy ismételt tétel, vagy hibás ítélet (%s)' % (lap, r['tid'], r['itelet']))
            it[r['tid']] = r['itelet'], ures, r.get('indok', '')
        baj += ['%s. lap, %s: nincs ítélet' % (lap, x) for x in sorted(kell - set(it))]
    if baj:
        sys.exit('HIBA\n' + '\n'.join(baj))
    F, hibas = {f: [0, 0, 0] for f in FAJTAK}, []
    for r in kulcs:
        betu, jobb, indok = it[r['tid']]
        helyes = betu == r['uj_betu']
        rontas = not helyes and (betu in 'AB' or betu == 'egyik_sem' and jobb in 'AB' and jobb != r['uj_betu'])
        x = F[r['fajta']]
        x[0], x[1], x[2] = x[0] + helyes, x[1] + 1, x[2] + rontas
        if not helyes:
            hibas.append((r['fajta'], r['tid'], r['lelet'], r['strong'], 'rontás' if rontas else 'nem eldönthető' if betu == 'nem_eldontheto' else
                          'nem tökéletes', r['mai'], r['uj'], indok))
    jo = [f for f, (h, o, r) in F.items() if o >= B.MERT_VAK_MIN and h * 100 >= B.MERT_FAJTA_KUSZOB[f] * o and r <= B.MERT_RONTAS_MAX]
    while True:                                 # az összesített aránynak is minden bent maradó fajta küszöbe fölött kell állnia
        H, O = sum(F[f][0] for f in jo), sum(F[f][1] for f in jo)
        rossz = [f for f in jo if H * 100 < B.MERT_FAJTA_KUSZOB[f] * O]
        if not rossz:
            break
        jo.remove(min(rossz, key=lambda f: F[f][0] / F[f][1]))
    ki = ['# F241-KU28.9: a modell-ítélet mérése (a mért tanú alapja)', '',
          '**Mért lelet: a két vak ellenőr %d elfogadott sorból %d-et talált hibátlannak; a hat fajtából %d felel meg (%s).**' % (
              len(kulcs), sum(x[0] for x in F.values()), len(jo), ', '.join(jo) or '–'), '',
          '*proveniencia: scope=meres_kulcs.tsv %d sora (mag=%d) | forras=meres_ellenor_1.tsv, meres_ellenor_2.tsv, vak A/B ítélet; meres.py osszesit | ts=%s*' % (
              len(kulcs), MAG, ma()), '',
          '„Helyes”: az ellenőr szerint a javaslat hibátlan; a nem tökéletes és a nem eldönthető sor nem helyes. „Rontás”: az ellenőr a mai szöveget tartja jónak vagy jobbnak. '
          'A modell a Sefaria-részletet is látta. Emberi ellenőrzés és nyomtatott BDB nem volt.', '',
          '## Fajtánként', '', '| fajta | helyes/minta | küszöb | rontás | megfelel |', '|---|---|---|---|---|']
    ki += ['| %s | %d/%d | %d%% | %d | %s |' % (f, h, o, B.MERT_FAJTA_KUSZOB[f], r, 'igen' if f in jo else 'nem') for f, (h, o, r) in F.items()]
    ki += ['', '## A jegyzéksorok számpárjai', '',
           '`helyes/osszes` (a megfelelő fajták mintáinak összege; külön, a teljes anyagon végzett mérés nincs): %s. '
           'A `fajta_*` és a `vak_*` pár a fajta fenti sora.' % ('%d/%d' % (H, O) if O else 'nincs'), '', '## Rontássorok (gépi)', '']
    ki += ['rontas:\t%s\t%d/%d\t%d' % (CS.tanu_nev(f), *F[f]) for f in FAJTAK if F[f][1]]
    ki += ['', '## A nem helyes sorok', '', '| fajta | tétel | jelzés | Strong | ítélet | mai | javaslat | indok |', '|---|---|---|---|---|---|---|---|']
    ki += ['| ' + ' | '.join(y.replace('|', '/') for y in x) + ' |' for x in sorted(hibas)]
    open(KI + '/MERES.md', 'w', encoding='utf-8', newline='').write('\n'.join(ki) + '\n')
    for f, (h, o, r) in F.items():
        print(f, '%d/%d' % (h, o), 'rontás', r, 'MEGFELEL' if f in jo else 'nem felel meg')
    print('összesen (a megfelelő fajták) %d/%d' % (H, O))
    return F, jo, (H, O)


def main(W, T, p, *arg):
    if p in ('ar', 'epit'):
        {'ar': teljes_ar, 'epit': epit}[p](W, arg[0], T)
    elif p == 'kuld':
        kuld(T)
    elif p == 'allapot':
        I.halozat(T, 'allapot', [])
    elif p == 'ert':
        ert(W, T, arg[0] if arg else W + AL.KI.rstrip('/'))
    elif p == 'osszesit':
        osszesit(arg[0] if arg else W + AL.KI.rstrip('/'))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(*sys.argv[1:])
