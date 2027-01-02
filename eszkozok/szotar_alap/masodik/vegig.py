"""F241-KU28.9 (terv 8–9. lépés): az ítélet utáni teljes lánc egy parancsban, alapból próba egy másolaton.

  python -u eszkozok/szotar_alap/masodik/vegig.py <W> <api> <T> --valaszok <mappa> [--hianyos] [--igehely-nelkul] [--ir]
  python -u eszkozok/szotar_alap/masodik/vegig.py <W> <api> <T> --mind             # felmérés: mintha minden csere elfogadott volna

T: munkamappa (a másolat, a listák, a naplók). Lépések: az elfogadott ítéletek; tanúsorok a MERES.md számaival; cserelista
(kettőzés-szűrővel, magyar párral, a két tanús igehelyekkel); tilto_elo.py, amíg van ütközés; a beolvasztó próbamódja a
másolaton; összesítő (osszesito.md). Az utolsó sor `KILEPES <kód>`: 0 rendben, 1 a kapu elutasított sorokat, 2 hiba.
`--ir`: a hibátlan próba után ugyanez a W-ben, írással és utóméréssel; `--mind`-del és hiányzó válasszal nem fut. A commit és a
származtatott táblák (hu_illeszt.py, bdb_vers_jelentes.py, vers_szabaly_pont.py) utána külön lépés. TSV: split/join."""
import collections
import json
import os
import re
import shutil
import subprocess
import sys
import time
import traceback

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alap as AL  # noqa: E402
import cserelista as CS  # noqa: E402
import igehelyek as IG  # noqa: E402
import kerdes as K  # noqa: E402
B, lista = AL.B, AL.lista
MERES = 'naplok/SZOTAR_ALAP/masodik/MERES.md'
MAGABAN = 'D62 (mért tanú; az F241-KU28.8 döntése: elég a modell ítélete, ha a próba eléri a típus korlátját) | 2026-12-30 | „Igen, elég”'
MAX_ELUT = 10                                   # százalék: efölött a `--ir` nem ír


class Megall(Exception):
    pass


def meres_szamok(naplo):
    """({fajta: (helyes, összes)}, (helyes, összes)) a MERES.md rontássoraiból; csak a küszöbét elérő fajta"""
    F = {}
    for nev, h, o, r in re.findall(r'^rontas:\tOPUS_ITELET_([A-Z_]+)\t(\d+)/(\d+)\t(\d+)\r?$', naplo, re.M):
        F[nev.lower()] = int(h), int(o), int(r)
    jo = {f: x[:2] for f, x in F.items() if x[1] >= B.MERT_VAK_MIN and x[0] * 100 >= B.MERT_FAJTA_KUSZOB[f] * x[1] and x[2] <= B.MERT_RONTAS_MAX}
    m = re.search(r'`helyes/osszes`.*?: (\d+)/(\d+)\.', naplo)
    ossz = tuple(map(int, m.groups())) if m else (0, 0)
    if not jo or ossz != tuple(map(sum, zip(*jo.values()))):
        raise Megall('a MERES.md összesített számpárja (%d/%d) nem a megfelelő fajták összege' % ossz)
    return jo, ossz


def tanusorok(jo, ossz):
    """a `mert_tanuk.tsv` sorai: fajtánként az angol és az azonos mérésű `_HU` pár"""
    ki = []
    for f, (h, o) in jo.items():
        for hu in (False, True):
            ki.append(dict(
                nev=CS.tanu_nev(f, hu), csalad='opus_itelet', magaban='igen', magaban_eleg=MAGABAN, tabla=lista.FORD if hu else lista.BDB,
                mezo='forditas_hu' if hu else 'szoveg', hibafajta=f, jel='-', kuszob=str(B.MERT_FAJTA_KUSZOB[f]), ut=CS.ITELET_UT,
                kulcs_oszlop='kulcs', idezet_oszlopok='uj,indok', szkript='eszkozok/szotar_alap/masodik/kerdes.py', meres_naplo=MERES,
                helyes=str(ossz[0]), osszes=str(ossz[1]), fajta_helyes=str(h), fajta_osszes=str(o), vak_helyes=str(h), vak_osszes=str(o),
                megjegyzes='a(z) %s magyar párja: ugyanaz a mérés, a magyar cella az angol hely párja' % CS.tanu_nev(f) if hu else
                'claude-opus-5-6 soronkénti ítélete; két vak ellenőr (ugyanaz a modell) elfogadott sorokon; a „teljes” a megfelelő fajták mintaösszege; '
                'nyomtatott BDB-vel senki nem vetette össze (MERES.md)'))
    return ki


def ellenor_hibas(W):
    """a mérésben az ellenőr szerint nem hibátlan javaslatok (jelzés-azonosítók): az ítélettől függetlenül kimaradnak"""
    n = W + AL.KI
    it = {r['tid']: r['itelet'] for lap in '12' for r in AL.t('%smeres_ellenor_%s.tsv' % (n, lap))}
    return {r['lelet'] for r in AL.t(n + 'meres_kulcs.tsv') if it[r['tid']] != r['uj_betu']}


def elfogadott(sorok, T, rossz, jo):
    """({id: (bizonyíték, indok)}, {ok: darab}) a válaszmappából; csak a mai alap-sorral azonos kérdés válasza számít"""
    db, ki, V = collections.Counter(), {}, K.valaszok(T)
    kerdes = {(x['lelet'], x['mai'], x['uj']): V[x['tid']] for x in json.load(open(T + '/tetelek.json', encoding='utf-8'))
              if x.get('csoport') != 'csali'}
    for r in sorok:
        v = kerdes.get((r['id'], r['regi'], r['uj']))
        ok = 'nincs_valasz' if v is None or v[2] == 'nincs érvényes válasz' else 'modell_elutasitotta' if v[0] != 'elfogad' else \
            'ellenor_szerint_nem_hibatlan' if r['id'] in rossz else 'fajta_nem_felel_meg' if r['fajta'] not in jo else 'elfogadva'
        db[ok] += 1
        if ok == 'elfogadva':
            ki[r['id']] = v[1:]
    return ki, db


def masolat(W, C):
    """a W mai állapota (a HEAD és a még nem commitolt fájlok) a C másolatban; meglévő másolat frissül"""
    git = lambda d, *a: subprocess.run(['git', '-C', d, *a], check=True, capture_output=True).stdout.decode('utf-8')
    W = os.path.abspath(W)
    jel = C + '/.git/ku28_vegig'
    if not os.path.exists(C):
        subprocess.run(['git', 'clone', '-q', '--shared', W, C], check=True)
        open(jel, 'w').close()
    if not os.path.exists(jel):
        raise Megall('a másolat helyén idegen mappa áll: ' + C)
    git(C, 'fetch', '-q', W, 'HEAD')
    git(C, 'reset', '-q', '--hard', 'FETCH_HEAD')
    git(C, 'clean', '-fdq')
    for x in git(W, '-c', 'core.quotepath=off', 'status', '--porcelain', '-uall', '--no-renames').split('\n'):
        if x and os.path.isfile(W + '/' + x[3:]):
            os.makedirs(os.path.dirname(C + '/' + x[3:]), exist_ok=True)
            shutil.copy(W + '/' + x[3:], C + '/' + x[3:])


def listak(A, sorok, valasz, meres, igehelyek, csere, T, W):
    """a cserelista; a tiltólistával ütköző sor kiesik (angolnál a párjával), és a lista újraépül, amíg van ütközés"""
    hu_kint, kint, kizar = CS.hu_kint(W), [], T + '/kizar.tsv'
    sorok = [r for r in sorok if r['id'] in valasz] + igehelyek
    valasz = dict(valasz, **{r['id']: ('TAHOT és Sefaria', 'két független tanú igazolja') for r in igehelyek})
    while True:
        A.rov = AL.Rovidites(A)
        L = CS.epit(A, sorok, valasz, meres, hu_kint=hu_kint)
        with open(csere, 'w', encoding='utf-8', newline='') as g:
            g.write('\t'.join(lista.OSZLOPOK) + '\n' + ''.join('\t'.join(r[o] for o in lista.OSZLOPOK) + '\n' for r in L.angol + L.magyar))
        open(kizar, 'w').close()
        AL.tilto_elo.main(W, csere, kizar)
        talalt = {tuple(x.split('\t')[:2]) for x in open(kizar, encoding='utf-8').read().split('\n') if x}
        if not talalt:
            return L, kint
        kint += sorted(talalt)
        hu_kint |= {i for i, _o in talalt}
        sorok = [r for r in sorok if (r['id'], 'angol') not in talalt]


def tanuk_ir(G, L, jo, ossz):
    """az ítélettábla és a tanúsorok a G gyökerű repóba; a meglévő jegyzéksorok változatlanok"""
    AL.I.tsv(G + '/' + CS.ITELET_UT, CS.EREDMENY, [dict(zip(CS.EREDMENY, x)) for x in L.eredmeny],
             '# proveniencia: scope=a beírásra benyújtott, a modell által elfogadott sorok | forras=%s Message Batches (masodik/kerdes.py), '
             'cserelista.py | ts=%s\n' % (K.MODELL, CS.DATUM))
    ut = G + '/' + B.MERT_UT
    regi = open(ut, encoding='utf-8', newline='').read()
    uj = ['\t'.join(r[o] for o in B.MERT_OSZLOPOK) for r in tanusorok(jo, ossz)]
    bent = [x for x in regi.split('\n') if x.startswith('OPUS_ITELET_')]
    if bent and bent != uj:
        raise Megall('a jegyzékben más számú OPUS_ITELET_ sorok állnak: bevezetett sor mérése nem módosítható')
    if not bent:
        with open(ut, 'w', encoding='utf-8', newline='') as g:
            g.write(regi.rstrip('\n') + '\n' + '\n'.join(uj) + '\n')


def futtat(naplo, *parancs):
    with open(naplo, 'w', encoding='utf-8') as g:
        kod = subprocess.run([sys.executable, '-u', *parancs], stdout=g, stderr=subprocess.STDOUT,
                             env=dict(os.environ, PYTHONIOENCODING='utf-8')).returncode
    return kod, open(naplo, encoding='utf-8', errors='replace').read()


def beolvaszt(G, csere, elut, naplo, *kapcsolo):
    """(kilépési kód, a napló szövege, az elutasított sorok)"""
    if os.path.exists(elut):
        os.remove(elut)
    kod, ki = futtat(naplo, G + '/eszkozok/beolvaszto/beolvaszt.py', 'beolvaszt', csere, '--lanc', AL.LANC, '--elutasitott', elut, *kapcsolo)
    return kod, ki, AL.t(elut) if os.path.exists(elut) else []


def osszesito(L, elut, valasz_db, kint, jo):
    """a rövid összesítő sorai"""
    C = collections.Counter
    oldal = lambda r: 'magyar' if r['tabla'] == lista.FORD else 'angol'
    be = {'angol': L.angol, 'magyar': L.magyar}
    ki = ['| oldal | listasor | a kapu elutasította | beírható |', '|---|---|---|---|']
    for o, S in be.items():
        n = sum(oldal(r) == o for r in elut)
        ki.append('| %s | %d | %d (%.1f%%) | %d |' % (o, len(S), n, 100 * n / max(1, len(S)), len(S) - n))
    sor = lambda nev, c: '- %s: %s' % (nev, ', '.join('%s %d' % x for x in C(c).most_common()) or 'nincs')
    ki += ['', sor('ítélet', valasz_db), sor('angol sor fajtánként', C(r['ok'] for r in L.angol)), sor('magyar sor fajtánként', C(r['ok'] for r in L.magyar)),
           sor('magyar pár útja', C(u for v in L.utak.values() for u in v))]
    for o in be:
        ki.append(sor('a listán kimarad, ' + o, C(x[2] for x in L.kihagyott if x[1] == o)))
        ki.append(sor('a kapu elutasította, ' + o, C(r['okkod'].split(':')[0] for r in elut if oldal(r) == o)))
    return ki + [sor('tiltólista miatt kiesett', C(o for _i, o in kint)), '- megfelelt fajta: ' + ', '.join(jo)]


def main(W, API, T, *arg):
    t0 = time.time()
    ora = lambda *x: print('[%4.0f mp]' % (time.time() - t0), *x, flush=True)
    mind, ir = '--mind' in arg, '--ir' in arg
    if mind == ('--valaszok' in arg) or mind and ir:
        raise Megall('pontosan az egyik kell: --valaszok <mappa> vagy --mind (ez utóbbi nem írhat)')
    os.makedirs(T, exist_ok=True)
    C = T + '/masolat'
    jo, ossz = meres_szamok(open(W + '/' + MERES, encoding='utf-8').read())
    sorok = AL.t(W + AL.KI + 'alap.tsv')
    if mind:
        valasz, db = {r['id']: ('felmérés', 'felmérés, nem ítélet: minden sor') for r in sorok}, {'felmérés, minden sor': len(sorok)}
    else:
        valasz, db = elfogadott(sorok, arg[arg.index('--valaszok') + 1], ellenor_hibas(W), jo)
    ora('ítélet', dict(db))
    if db.get('nincs_valasz') and (ir or '--hianyos' not in arg):
        raise Megall('%d cserének nincs érvényes válasza (próbához: --hianyos; írás így nincs)' % db['nincs_valasz'])
    if ir and subprocess.run(['git', '-C', W, 'status', '--porcelain', '-uno'], capture_output=True, check=True).stdout.strip():
        raise Megall('íráshoz tiszta munkafa kell')
    A = AL.Alap(W, API)
    elavult = [r['id'] for r in sorok if AL.sha(A.cel[r['strong'], r['sorszam']]) != r['cella_sha1']]
    if elavult:
        raise Megall('az alap elavult, %d cella más: alap.py újra' % len(elavult))
    ig = [] if '--igehely-nelkul' in arg else IG.jeloltek(W)
    masolat(W, C)
    ora('másolat kész; igehely-jelölt', len(ig))
    csere = T + '/ossz.tsv'
    L, kint = listak(A, sorok, valasz, {f: '%d.%d' % divmod(h * 1000 // o, 10) for f, (h, o) in jo.items()}, ig, csere, T, W)
    ora('lista: angol', len(L.angol), 'magyar', len(L.magyar))
    tanuk_ir(C, L, jo, ossz)
    kod, naplo, elut = beolvaszt(C, csere, T + '/elutasitott.tsv', T + '/proba.log')
    ora('beolvasztó próbamód: kilépés', kod)
    if kod not in (0, 1) or not naplo.startswith('csere:'):
        print(naplo[-1500:])
        raise Megall('a beolvasztó megállt (proba.log)')
    print(naplo.split('\n')[0])
    ki = osszesito(L, elut, db, kint, jo)
    with open(T + '/osszesito.md', 'w', encoding='utf-8', newline='') as g:
        g.write('\n'.join(ki) + '\n')
    AL.I.tsv(T + '/kihagyott.tsv', ('id', 'oldal', 'ok'), [dict(zip(('id', 'oldal', 'ok'), x)) for x in L.kihagyott], '')
    print('\n'.join(ki))
    if ir:
        if len(elut) * 100 > MAX_ELUT * len(L.angol + L.magyar):
            raise Megall('a kapu a sorok %d%%-ánál többet utasított el: nincs írás' % MAX_ELUT)
        tanuk_ir(W, L, jo, ossz)
        kod2, naplo, elut2 = beolvaszt(W, csere, W + AL.KI + 'elutasitott.tsv', T + '/iras.log', '--ir')
        ora('írás: kilépés', kod2, naplo.split('\n')[0])
        if kod2 != kod or len(elut2) != len(elut):
            raise Megall('az írás nem a próba eredményét adta (iras.log)')
        kod3, naplo = futtat(T + '/utomeres.log', W + '/eszkozok/beolvaszto/beolvaszt.py', 'utomeres', W + '/naplok/BEOLVASZTAS/%s/naplo.tsv' % AL.LANC)
        ora('utómérés: kilépés', kod3)
        if kod3:
            raise Megall('az utómérés bukott (utomeres.log)')
    return kod


if __name__ == '__main__':
    try:
        kod = main(*sys.argv[1:])
    except Megall as e:
        print('MEGÁLLT:', e)
        kod = 2
    except Exception:
        traceback.print_exc(file=sys.stdout)
        kod = 2
    print('KILEPES %d' % kod, flush=True)
    sys.exit(kod)
