"""F241-KU28.9 (E): a teljes lánc próbája 100 soron: proba100.py <W> <api> <T> valaszt | ert <másolat>

valaszt: útanként rétegzett 100 sor és 10 csali, kérések a T-be (a hívás: kerdes.py). ert: az elfogadott sorok listája a
MÁSOLATBA, a kapu közvetlen próbája írás nélkül. A mért tanú sorai a másolatban IDEIGLENESEK (koholt mérési számok, csak a
kapu alaki útjának próbájára); a munkafa jegyzékét nem érinti."""
import collections
import json
import os
import random
import re
import shutil
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alap as AL  # noqa: E402
import cserelista as CS  # noqa: E402
import kerdes as K  # noqa: E402
B, HK, M = AL.B, AL.HK, AL.M

MAG, N, UT_MIN, CSALI = 20261234, 100, 12, 5
UTAK = ('sima', 'kezi', 'osszevont', 'tahot', 'hu_heber', 'hu_latin', 'hu_sorszam')
PLAFON = 0.95                           # USD, az egész próbára
MERES = 'naplok/SZOTAR_ALAP/masodik/IDEIGLENES_MERES.md'


def utak(r, L):
    """a sor összes útja: a listakészítés útja, a kézi ítélet, a magyar pár útjai"""
    return {r['ut']} | ({'kezi'} if r['kezi'] != '-' else set()) | L.utak.get(r['id'], set())


def csalik(A, sorok, rng, n=CSALI):
    """[(alap-sor, elrontott javaslat)]: `n` elrontott javaslat és `n` ma jó (nem jelzett, Sefariával egyező) hely elrontva"""
    ki, rossz = [], set()
    for r in rng.sample(sorok, len(sorok)):
        x = M.ront(r['uj'], rng)
        if len(ki) < n and x and HK.szavak(x, True) not in (HK.szavak(r['uj'], True), HK.szavak(r['regi'], True)):
            ki.append((r, x))
    jelzett = {(r['strong'], r['sorszam']) for r in A.L.values()}
    kulcsok = [k for k in A.cel if k not in jelzett and len(A.cel[k]) > 120]
    for k in rng.sample(kulcsok, len(kulcsok)):
        c, rids = A.cel[k], A.par(k[0])[1]
        w = [m.span() for m in re.finditer(r'\S+', c)]
        for i in rng.sample(range(2, len(w) - 2), min(8, max(0, len(w) - 4))):
            s, e = w[i]
            a = HK.szavak(c[s:e], True)
            if not a or not M.HEB.search(c[s:e]) and (len(rossz) < n * 3 // 5 or not re.search('[a-z]{4}', c[s:e])) or not \
                    A.kereso.keres(rids, HK.szavak(c[:s], True)[-2:] + a + HK.szavak(c[e:], True)[:2], True):
                continue
            x = M.ront(c[s:e], rng)
            if x and HK.szavak(x, True) != a:
                ut, kezi, helyek = A.proba(k[0], c, s, c[s:e], x)
                rossz.add(k)
                ki.append((dict(id='C%d' % len(ki), strong=k[0], sorszam=k[1], kezdet=s, regi=c[s:e], uj=x, helyek='; '.join(helyek or ()),
                                kezi='; '.join(kezi[:6]) or '-', sefaria_idezet=AL.I.sef_reszlet(A.E, rids, c, s, e, A.sefcache)), x))
                break
        if len(rossz) == n:
            return ki


def valaszt(W, API, T):
    A = AL.Alap(W, API)
    sorok = AL.t(W + AL.KI + 'alap.tsv')
    L = CS.epit(A, sorok, {r['id']: ('-', '-') for r in sorok}, collections.defaultdict(lambda: '0.0'), proba=False)
    print('felmérés, ha minden sor elfogadott: angol', len(L.angol), 'magyar', len(L.magyar))
    print('magyar kimarad', dict(collections.Counter(x[2] for x in L.kihagyott).most_common()))
    halmaz = {r['id']: utak(r, L) for r in sorok}
    print('utak a teljes alapon', dict(collections.Counter(u for v in halmaz.values() for u in v).most_common()))
    rng = random.Random(MAG)
    kevert = rng.sample(sorok, len(sorok))
    elozo = json.load(open(T + '/tetelek.json', encoding='utf-8')) if os.path.exists(T + '/tetelek.json') else []
    volt = {x['lelet'] for x in elozo if x['csoport'] == 'minta'}
    kevert.sort(key=lambda r: r['id'] not in volt)          # újraépített alapnál a már húzott minta marad
    valasztott, db = {}, collections.Counter()
    ritka = collections.Counter(u for v in halmaz.values() for u in v)
    for u in sorted(UTAK, key=lambda u: ritka[u]):
        for r in kevert:
            if db[u] >= UT_MIN:
                break
            if u in halmaz[r['id']] and r['id'] not in valasztott:
                valasztott[r['id']] = r
                db.update(halmaz[r['id']])
    for r in kevert:
        if len(valasztott) < N:
            valasztott.setdefault(r['id'], r)
    tetelek = [dict(K.tetel(A, r), csoport='minta', fajta=r['fajta'], utak=sorted(halmaz[i])) for i, r in valasztott.items()]
    tetelek += [x for x in elozo if x['csoport'] == 'csali'] or [
        dict(K.tetel(A, r, x), csoport='csali', fajta='-', utak=[]) for r, x in csalik(A, [
            r for r in sorok if r['id'] not in valasztott], rng)]
    rng.shuffle(tetelek)
    K.epit(T, tetelek)
    print('minta', dict(collections.Counter(u for x in tetelek for u in x['utak'])), dict(collections.Counter(x['fajta'] for x in tetelek)))


def masolatba(W, C, L):
    """a lista, az ítélettábla és az ideiglenes tanúsorok a másolatba; -> a lista útja"""
    shutil.copy(W + '/eszkozok/beolvaszto/beolvaszt.py', C + '/eszkozok/beolvaszto/beolvaszt.py')
    os.makedirs(C + AL.KI, exist_ok=True)
    for ut in ('kerdes.py',):
        os.makedirs(C + '/eszkozok/szotar_alap/masodik', exist_ok=True)
        shutil.copy(W + '/eszkozok/szotar_alap/masodik/' + ut, C + '/eszkozok/szotar_alap/masodik/' + ut)
    AL.I.tsv(C + '/' + CS.ITELET_UT, CS.EREDMENY, [dict(zip(CS.EREDMENY, x)) for x in L.eredmeny],
             '# proveniencia: scope=próba | forras=%s élő ítélet (kerdes.py) | ts=%s\n' % (K.MODELL, CS.DATUM))
    fajtak = [f for f in B.MERT_FAJTA_KUSZOB if f not in ('kieses', 'igehely')]
    naplo = ['# IDEIGLENES, KOHOLT SZÁMOK a próbamódhoz; mérés nem történt', 'teljes 60/60', '']
    ut = C + '/' + B.MERT_UT
    alapsorok = [x for x in open(ut, encoding='utf-8').read().split('\n') if x and not x.startswith('OPUS_ITELET_')]
    uj = []
    for f in fajtak:
        naplo.append('rontas:\t%s\t60/60\t0' % CS.tanu_nev(f))
        for hu in (False, True):
            uj.append('\t'.join(dict(
                nev=CS.tanu_nev(f, hu), csalad='opus_itelet', magaban='igen',
                magaban_eleg='D62 (IDEIGLENES próba, F241-KU28.9) | %s | „Mehet mindhárom”' % CS.DATUM,
                tabla=AL.lista.FORD if hu else AL.lista.BDB, mezo='forditas_hu' if hu else 'szoveg', hibafajta=f, jel='-',
                kuszob=str(B.MERT_FAJTA_KUSZOB[f]), ut=CS.ITELET_UT, kulcs_oszlop='kulcs', idezet_oszlopok='uj,indok',
                szkript='eszkozok/szotar_alap/masodik/kerdes.py', meres_naplo=MERES, helyes='60', osszes='60', fajta_helyes='60',
                fajta_osszes='60', vak_helyes='60', vak_osszes='60', megjegyzes='IDEIGLENES')[o] for o in B.MERT_OSZLOPOK))
    open(ut, 'w', encoding='utf-8', newline='').write('\n'.join(alapsorok + uj) + '\n')
    open(C + '/' + MERES, 'w', encoding='utf-8', newline='').write('\n'.join(naplo) + '\n')
    csere = os.path.dirname(C.rstrip('/')) + '/ossz.tsv'
    oszl = AL.lista.OSZLOPOK
    open(csere, 'w', encoding='utf-8', newline='').write(
        '\t'.join(oszl) + '\n' + ''.join('\t'.join(r[o] for o in oszl) + '\n' for r in L.angol + L.magyar))
    return csere


def ert(W, API, T, C):
    t0 = time.time()
    A = AL.Alap(W, API)
    tetelek = json.load(open(T + '/tetelek.json', encoding='utf-8'))
    V = K.valaszok(T)
    atment = [x['tid'] for x in tetelek if x['csoport'] == 'csali' and V[x['tid']][0] == 'elfogad']
    print('csali elutasítva %d/%d' % (sum(x['csoport'] == 'csali' for x in tetelek) - len(atment),
                                      sum(x['csoport'] == 'csali' for x in tetelek)), 'átment:', atment)
    minta = {x['lelet']: x for x in tetelek if x['csoport'] == 'minta'}
    jo = {i: V[x['tid']][1:] for i, x in minta.items() if V[x['tid']][0] == 'elfogad'}
    sorok = [r for r in AL.t(W + AL.KI + 'alap.tsv') if r['id'] in jo]
    L = CS.epit(A, sorok, jo, collections.defaultdict(lambda: '100.0'))
    csere = masolatba(W, C, L)
    cserek = B.tsv_sorok(B.fajl_bajtok(csere), B.CSERE_OSZLOPOK, 'ossz.tsv', zaro=B.CSERE_ZARO)
    uj, elut = B.cserek_alkalmazasa(B.Allapot(B.Tablak(C)), cserek, AL.LANC, 1, B.Jegyzek.betolt(C))
    elut_id = collections.defaultdict(list)
    for r, ok in elut:
        elut_id[re.search(r'KU28\.9 (\S+):', r['indok']).group(1), 'magyar' if r['tabla'] == AL.lista.FORD else 'angol'].append(ok)
    print('angol sor', len(L.angol), 'magyar sor', len(L.magyar), 'kapun elutasítva', len(elut))
    for k, v in elut_id.items():
        print('  ', k, v)
    print('listán kimarad', dict(collections.Counter(x[1:] for x in L.kihagyott)))
    print('| út | kapott | modell elfogadta | listasor | kapu elutasította |')
    for u in UTAK:
        S = [i for i, x in minta.items() if u in x['utak']]
        oldal = 'magyar' if u.startswith('hu_') else 'angol'
        lst = {r['_id'] for r in (L.magyar if oldal == 'magyar' else L.angol)}
        print('| %s | %d | %d | %d | %d |' % (u, len(S), sum(i in jo for i in S), sum(i in lst for i in S),
                                              sum((i, oldal) in elut_id for i in S)))
    for f in sorted({x['fajta'] for x in minta.values()}):
        S = [i for i, x in minta.items() if x['fajta'] == f]
        print('fajta', f, len(S), 'elfogadva', sum(i in jo for i in S))
    o = [dict(x, itelet=V[x['tid']][0], bizonyitek=V[x['tid']][1], indok=V[x['tid']][2], utak=';'.join(x['utak'])) for x in tetelek]
    AL.I.tsv(W + AL.KI + 'proba100.tsv', ('tid', 'csoport', 'fajta', 'utak', 'lelet', 'cimszo', 'mai', 'uj', 'itelet', 'bizonyitek', 'indok'), o,
             '# proveniencia: scope=100 sor és 10 csali az alap.tsv-ből, mag=%d | forras=%s élő hívás (proba100.py, kerdes.py) | ts=%s\n' % (
                 MAG, K.MODELL, CS.DATUM))
    be, kim, _usd = K.koltseg(T)
    n = len(AL.t(W + AL.KI + 'alap.tsv'))
    print('teljes ítélet (%d csere) Batch-áron: %.2f USD' % (
        n, (be * K.AR_ELO[0] + kim * K.AR_ELO[1]) / 2e6 / len(K.I.valaszok(T)[K.MODELL]) * n))
    print('idő %.0f mp' % (time.time() - t0))


if __name__ == '__main__':
    W, API, T, p = sys.argv[1:5]
    valaszt(W, API, T) if p == 'valaszt' else ert(W, API, T, sys.argv[5])
