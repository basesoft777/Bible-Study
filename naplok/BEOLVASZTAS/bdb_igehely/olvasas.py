"""olvasas.py — a KI23.5 teljes egyenkénti olvasásának kérdőíve és kiértékelése (F241; adattáblát nem ír).

  python olvasas.py huz       négy kérdőív a KI235_SCRATCH/vak mappába (repón kívül), a kulcs a vak/kulcs3.tsv-be
  python olvasas.py ertekel   a KI235_SCRATCH/vak/valasz_o1..4.tsv és a kulcs alapján vak/itelet_olvasas.tsv és vak/eredmeny3.tsv
  python olvasas.py huz4      4. kör: a régi alak próbáján `nem_eldontheto` szórendek két kérdőíven (KI235_SCRATCH/vak4), a
                              kulcs a vak/kulcs4.tsv-be; ahol már van `igazolt` ítélet, a `regi_itelet.tsv`-be kerül a sor
                              (előtte: csere_ir.py)
  python olvasas.py ertekel4  a KI235_SCRATCH/vak4/valasz_r1..2.tsv és a kulcs alapján vak/itelet_regi.tsv és vak/eredmeny4.tsv;
                              a még meg nem válaszolt sor kimarad

Tételek: SZSH (mind), SZ160 (a kiesett 160 két tanús sorai), SZ7 (a már javított, de a Sefaria szerint más rendű sorok, amelyek a
mai szövegben is állnak) és 30 kontrollsor, ahol a mai alak a jó. Az olvasó nem látja, melyik a mai alak, sem a csoportot, sem a
tanút. A `huz` meglévő kulcsot nem ír felül."""
import collections
import glob
import os
import random
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import G, ITT, MAKKEF, SCRATCH, TS, helyek, ir, itt, macula, pv, st, szakaszok, tsv
# a `kozos` az archivum/bdb_egyreteg mappát a keresési út elejére teszi, és ott is van `vak_minta.py`: a helyi legyen elöl
sys.path.insert(0, ITT)
from szorend import B, IRASJEL, LATIN, ZAROJEL, akadaly, atomok, atrendez, lap, mai_alak, vizsgal  # noqa: E402
from vak_minta import LEMMA, kornyezet, rendben, vers  # noqa: E402

VAK = os.path.join(SCRATCH, 'vak')
MAG = 20261224
LAPSZAM = 4
KONTROLL = 30
KULCS_FEJ = ['azon', 'csoport', 'strong', 'sorszam', 'regi', 'uj', 'jo_valasz', 'helyes', 'hanyadik']
# a JELENTES.md hét „új lelete” (Strong, szakasz) és az akkori mai alak
HET = [('H1144', '3', 'יְהוּדָה וּב׳ בֵּית'), ('H3563', '2', 'בְּיַד י׳ כ׳ זָהָב'), ('H4634', '4', 'אֱלּהִים חַיִּים מ׳'),
       ('H5923', '2', 'ע׳ עָלָה עֲלֵיהֶם'), ('H6285', '5', 'קֵדְמָה פ׳'), ('H6607', '2', 'שַׁעַר בֵּית י׳ פ׳'),
       ('H6666', '7', 'משׁפט וצ׳ עשׂה')]
LISTA = 'naplok/BEOLVASZTAS/bdb_igehely/'


def teljes_vers(v):
    """A vers teljes szövege (a `vak_minta.vers` 420 jelnél vág, itt a teljes kell)."""
    # a Siralmak a hivatkozásokban `JSir`, a Macula-táblákban `Sir`
    w = macula().get(('Sir', v[1], v[2]) if v[0] == 'JSir' else v)
    return '%s: %s' % (st(v), ' '.join(''.join(m[2] for m in x) for x in w)) if w else vers(v)


def kovetkezo_hivatkozas(strong, sorszam, alak, hanyadik):
    """A szócikkben (akár egy későbbi szakaszban) a futam után álló első hivatkozás (könyv, c, v), vagy None."""
    s, ofs, refs = lap(strong)
    a, b = ofs[sorszam]
    fl = B.lapit(alak)
    p = a - 1
    for _ in range(hanyadik):
        p = s.find(fl, p + 1)
    if p < 0 or p >= b:
        return None
    x = next((x for x in refs if x['poz'] >= p + len(fl)), None)
    return (x['konyv'], x['c'], x['v']) if x else None


def versblokk(d):
    """A tétel versei: a következő hivatkozás elöl, utána a többi idézett vers."""
    kov = kovetkezo_hivatkozas(d['strong'], d['sorszam'], d['mai'], int(d['hanyadik']))
    ki = ['A szócikkben a hely utáni következő hivatkozás: ' + (teljes_vers(kov) if kov else 'nincs')]
    tobbi = [pv(x) for x in dict.fromkeys([d['idezett_vers'], d['vers_hely']]) if x and x != '-']
    ki += ['Idézett vers: ' + teljes_vers(v) for v in tobbi if v and v != kov]
    return '\n'.join(ki)


def het_tetel():
    """SZ7: a mérés eltérő sorai a hét szócikkben. → (sorok, kimaradtak oka)"""
    elt = itt('szorend_meres_eltero.tsv')
    jav = [h for h in tsv('archivum/bdb_egyreteg/bdb_forras_javitas.tsv') if h['hiba'] == 'heber_sorrend' and h['allapot'] == 'javitva']
    ki, kimaradt = [], []
    for strong, sorszam, alak in HET:
        szoveg = szakaszok()[strong][sorszam]['szoveg']
        L = [d for d in elt if d['strong'] == strong and d['sorszam'] == sorszam]
        if not L:
            if alak in szoveg:
                ok = 'az alak áll, de a mérés eltérő listájában nincs benne'
            else:
                ok = 'az alak a mai szövegben már nem áll'
                if any(h['strong'] == strong and h['sorszam'] == sorszam and h['javitott_alak'] == alak
                       and h['forras_alak'] in szoveg for h in jav):
                    ok += ' (a javítás előtti alak áll: visszaállítva)'
            kimaradt.append((strong, sorszam, alak, ok))
            continue
        for d in L:
            F = d['mai']
            if F not in szoveg:
                kimaradt.append((strong, sorszam, F, 'az alak a mai szövegben már nem áll'))
                continue
            if {'mai', 'mindketto'} & set(d['versek'].split('/')):
                kimaradt.append((strong, sorszam, F, 'az idézett vers a mait is igazolja: ' + d['versek']))
                continue
            J = ' '.join(reversed(F.split()))
            r = vizsgal(strong, sorszam, F, J, 1)
            if not r.get('uj') or r.get('jelek') is None:
                kimaradt.append((strong, sorszam, F, 'a vizsgal nem ad új rendet: ' + r['d']))
                continue
            uj, akad = atrendez(F, r['uj'], r['jelek'], J)
            if not uj or uj == F:
                kimaradt.append((strong, sorszam, F, 'az új alak nem állítható elő: ' + (akad or akadaly(F, r) or 'azonos a maival')))
                continue
            ki.append(dict(strong=strong, sorszam=sorszam, mai=F, uj=uj, hanyadik=1, idezett_vers=r['idezett'], vers_hely=r['Vhely']))
    return ki, kimaradt


def kontroll(r, tiltott, db=KONTROLL):
    """Ismert jó, legalább 3 szavas sorok, ahogy a `vak_minta.huz` kontrollja: a Sefaria és a vers is a mai rendet igazolja."""
    J = [h for h in tsv('archivum/bdb_egyreteg/bdb_forras_javitas.tsv') if h['hiba'] == 'heber_sorrend' and h['allapot'] == 'javitva']
    r.shuffle(J)
    ki, lat = [], set(tiltott)
    for h in J:
        if len(ki) == db:
            break
        if h['sorszam'] not in szakaszok().get(h['strong'], {}):
            continue
        F, k, _ = mai_alak(szakaszok()[h['strong']][h['sorszam']]['szoveg'], h['javitott_alak'], int(h['elofordulas'] or 1))
        if not F or IRASJEL.search(F) or ZAROJEL.search(F) or LATIN.search(F) or len(atomok(F)) < 3:
            continue
        if (h['strong'], h['sorszam'], F) in lat or len({x[0] for x in atomok(F)}) < 2:
            continue
        q = vizsgal(h['strong'], h['sorszam'], F, ' '.join(reversed(F.split())), k)
        if q['S'] == 'mai' and q['V'].startswith('mai'):
            lat.add((h['strong'], h['sorszam'], F))
            ki.append(('KONTROLL-SZ', dict(strong=h['strong'], sorszam=h['sorszam'], mai=F, hanyadik=k, uj='(kontroll)',
                                           idezett_vers=q['idezett'], vers_hely=q['Vhely'])))
    if len(ki) < db:
        raise SystemExit('HIBA: csak %d kontrollsor van %d helyett' % (len(ki), db))
    return ki


def huz():
    kulcsut = os.path.join(ITT, 'vak', 'kulcs3.tsv')
    if os.path.exists(kulcsut):
        raise SystemExit('HIBA: a %s már megvan; nem írom felül' % kulcsut)
    r = random.Random(MAG)
    SZ = itt('szorend_osszes.tsv')
    szsh = [d for d in SZ if d['csoport'] == 'SZSH']
    sz160 = [d for d in SZ if d['ki229'] == 'kiesett_160' and d['dontes'] == 'két tanú' and d['uj']]
    sz7, kimaradt = het_tetel()
    osszes = [('SZSH', d) for d in szsh] + [('SZ160', d) for d in sz160] + [('SZ7', d) for d in sz7]
    tiltott = {(d['strong'], d['sorszam'], d['regi']) for f in ('vak/kulcs.tsv', 'vak/kulcs2.tsv') for d in itt(f)}
    tiltott |= {(d['strong'], d['sorszam'], d['mai']) for _, d in osszes}
    osszes += kontroll(r, tiltott)
    r.shuffle(osszes)
    kulcs, lapok = [], [[] for _ in range(LAPSZAM)]
    for n, (cs, d) in enumerate(osszes):
        k, F = int(d['hanyadik']), d['mai']
        if len(helyek(szakaszok()[d['strong']][d['sorszam']]['szoveg'], F)) < k:
            raise SystemExit('HIBA: az alak nem áll a mai szövegben: %s %s %s' % (d['strong'], d['sorszam'], F))
        if cs == 'KONTROLL-SZ':
            # a = mai, b = a szavak egy véletlen, a maitól eltérő sorrendje
            a = ' '.join(w.replace(G, '') + (G if G in w else '') for w in F.replace(MAKKEF, ' ').split())
            szavak = a.split()
            b = a
            while b == a:
                b = ' '.join(r.sample(szavak, len(szavak)))
            helyes = 'mai'
        else:
            a, b = rendben(d['uj'], F), ' '.join(d['uj'].replace(MAKKEF, ' ').split())
            helyes = 'uj'
        if a == b:
            raise SystemExit('HIBA: a két alak azonos: %s %s %s' % (d['strong'], d['sorszam'], F))
        lapsz = n % LAPSZAM
        az = 'O%d%03d' % (lapsz + 1, len(lapok[lapsz]) + 1)
        csere = r.random() < 0.5
        x, y = (b, a) if csere else (a, b)
        jo = ('1' if csere else '2') if helyes == 'uj' else ('2' if csere else '1')
        lapok[lapsz].append('### %s\nSzócikk: %s — %s\nHely: …%s…\n1) %s\n2) %s\n%s\n' % (
            az, d['strong'], LEMMA.get(d['strong'], ''), kornyezet(d['strong'], d['sorszam'], F, k, 200, 160), x, y, versblokk(d)))
        kulcs.append([az, cs, d['strong'], d['sorszam'], F, d['uj'] if helyes == 'uj' else '(kontroll)', jo, helyes, k])
    os.makedirs(VAK, exist_ok=True)
    for n, L in enumerate(lapok):
        ut = os.path.join(VAK, 'kor3_olvasas%d.md' % (n + 1))
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(L))
        print('  ', ut, len(L))
    kulcs.sort()
    ir('vak/kulcs3.tsv', 'a teljes egyenkénti olvasás kulcsa, mag %d; olvasónak nem adható' % MAG,
       ['adat/bdb_szakaszok.tsv', LISTA + 'szorend_osszes.tsv', LISTA + 'szorend_meres_eltero.tsv'], KULCS_FEJ, kulcs)
    print('  csoportok:', dict(sorted(collections.Counter(x[1] for x in kulcs).items())))
    print('  a hétből kimaradt: %d' % len(kimaradt))
    for x in kimaradt:
        print('    %s/%s %s — %s' % x)


def valaszok(K):
    """A négy válaszfájl sorai azonosító szerint; hiány, ismeretlen vagy kettőzött azonosító és rossz érték: megállás."""
    V, hiba = {}, []
    for n in range(1, LAPSZAM + 1):
        ut = os.path.join(VAK, 'valasz_o%d.tsv' % n)
        if not os.path.exists(ut):
            raise SystemExit('HIBA: hiányzó válaszfájl: ' + ut)
        for d in tsv(ut):
            if not {'azon', 'valasz', 'biztos', 'masik_is_jo', 'indok'} <= set(d):
                raise SystemExit('HIBA: hiányos fejléc: ' + ut)
            d = {k: v.strip() for k, v in d.items()}
            a = d['azon']
            if a not in K:
                hiba.append('ismeretlen azonosító: %s (%s)' % (a, ut))
            elif a in V:
                hiba.append('kettőzött azonosító: %s' % a)
            elif d['valasz'] not in ('1', '2', 'egyik_sem', 'nem_dont'):
                hiba.append('érvénytelen válasz: %s: %r' % (a, d['valasz']))
            V[a] = d
    hiba += ['hiányzó azonosító: %s' % a for a in K if a not in V]
    if hiba:
        raise SystemExit('HIBA (%d):\n  ' % len(hiba) + '\n  '.join(hiba[:40]))
    return V


def ertekel():
    K = collections.OrderedDict((d['azon'], d) for d in itt('vak/kulcs3.tsv'))
    if not K:
        raise SystemExit('HIBA: nincs vak/kulcs3.tsv (előbb: huz)')
    V = valaszok(K)
    for n in range(1, LAPSZAM + 1):
        nev = 'valasz_o%d.tsv' % n
        with open(os.path.join(VAK, nev), encoding='utf-8') as g, \
                open(os.path.join(ITT, 'vak', nev), 'w', encoding='utf-8', newline='\n') as h:
            h.write(g.read().replace('\r\n', '\n'))
    c, ki = collections.Counter(), []
    for a, k in K.items():
        v, cs = V[a], k['csoport']
        x, biztos, masik = v['valasz'], v['biztos'].lower(), v['masik_is_jo'].lower()
        e = 'jó' if x == k['jo_valasz'] else 'ellene' if x in ('1', '2') else 'egyik sem' if x == 'egyik_sem' else 'nem dönt'
        c[cs, 'minta'] += 1
        c[cs, e] += 1
        c[cs, 'a másik is elfogadható'] += e == 'jó' and masik.startswith('igen')
        c[cs, 'bizonytalan'] += biztos != 'igen'
        if k['helyes'] == 'mai':
            continue
        it = 'igazolt' if e == 'jó' and biztos == 'igen' and masik == 'nem' else 'nyitva'
        ind = 'olvasó: %s; biztos: %s; a másik is jó: %s; %s' % (e, biztos or '-', masik or '-', v['indok'])
        ki.append([cs, k['strong'], k['sorszam'], k['regi'], k['uj'], it, ind, a])
    bem = ['adat/bdb_szakaszok.tsv', LISTA + 'vak/kulcs3.tsv']
    ir('vak/itelet_olvasas.tsv', 'a teljes egyenkénti olvasás ítélete a kulccsal összevetve', bem,
       ['csoport', 'strong', 'sorszam', 'regi', 'uj', 'itelet', 'indok', 'azon'], ki)
    o = ['minta', 'jó', 'ellene', 'egyik sem', 'nem dönt', 'a másik is elfogadható', 'bizonytalan']
    csoportok = sorted({k['csoport'] for k in K.values()})
    ir('vak/eredmeny3.tsv', 'csoportonkénti eredmény a teljes olvasásból, a kontrollsorokkal', bem,
       ['csoport'] + o, [[g] + [c[g, x] for x in o] for g in csoportok])
    for g in csoportok:
        print('  ', g, {x: c[g, x] for x in o if c[g, x]})
    print('  ítélet:', dict(collections.Counter((x[0], x[5]) for x in ki)))
    for a, k in K.items():
        if k['helyes'] == 'mai' and V[a]['valasz'] != k['jo_valasz']:
            print('  kontroll eltér:', a, k['strong'], k['sorszam'], k['regi'], '|', V[a]['valasz'], '|', V[a]['indok'])


# ---------------------------------------------------------------- 4. kör: a régi alak próbája
VAK4 = os.path.join(SCRATCH, 'vak4')
MAG4 = 20261225
LAPSZAM4 = 2
KONTROLL4 = 12
# a szabály szerint a lapon álló sor, amelynél nem a próba `nem_eldontheto`, hanem a megnézhető hely hiányzik
KULON4 = {('H6985', '2')}


def meglevo_iteletek():
    """{(strong, sorszam, régi, új): (azonosító, indok)} a korábbi vak körök `igazolt` egyenkénti ítéletei."""
    mondat = {d['azon']: d['indok'] for f in sorted(glob.glob(os.path.join(ITT, 'vak', 'valasz_[0-9]*.tsv'))) for d in tsv(f)}
    ki = {}
    for f in ('vak/itelet_olvasas.tsv', 'vak/itelet_vak.tsv'):
        for d in itt(f):
            if d['itelet'] != 'igazolt' or not d['csoport'].startswith('SZ'):
                continue
            ind = d['indok']
            if ind == 'vak olvasó: jó' and mondat.get(d['azon']):
                ind += '; ' + mondat[d['azon']]
            ki.setdefault((d['strong'], d['sorszam'], d['regi'], d['uj']), (d['azon'], ind))
    return ki


def nem_eldontheto():
    """A `csere/kimaradt.tsv` szórend-sorai, amelyeknél a régi alak próbája kézi ítéletet kér."""
    import csere_ir as CI
    JI = {(d['csoport'], d['strong'], d['sorszam'], d['regi'], d['uj']): d for d in CI.jelolt_index().values()}
    ki = []
    for x in itt('csere/kimaradt.tsv'):
        kulon = (x['strong'], x['sorszam']) in KULON4 and x['ok'].startswith('kézi ítélet kell')
        if x['csoport'].startswith('SZ') and (x['ok'].startswith('regi_proba_nem_eldontheto') or kulon):
            d = JI[x['csoport'], x['strong'], x['sorszam'], x['regi'], x['uj']]
            ki.append(dict(d, mai=d['regi'], hanyadik=d['k']))
    return ki


def huz4():
    kulcsut = os.path.join(ITT, 'vak', 'kulcs4.tsv')
    if os.path.exists(kulcsut):
        raise SystemExit('HIBA: a %s már megvan; nem írom felül' % kulcsut)
    r = random.Random(MAG4)
    J, regi, lapra = nem_eldontheto(), meglevo_iteletek(), []
    kezi = {(d['strong'], d['sorszam'], d['regi'], d['uj']) for d in itt('regi_itelet.tsv')}
    uj_sorok = []
    for d in J:
        k = (d['strong'], d['sorszam'], d['mai'], d['uj'])
        if k in kezi:
            continue
        if k in regi:
            az, ind = regi[k]
            uj_sorok.append(list(k) + ['vak olvasó %s' % az, TS, ind.replace('|', ';')])
        else:
            lapra.append((d['csoport'], d))
    tiltott = {(d['strong'], d['sorszam'], d['regi']) for f in ('vak/kulcs.tsv', 'vak/kulcs2.tsv', 'vak/kulcs3.tsv')
               for d in itt(f)}
    tiltott |= {(d['strong'], d['sorszam'], d['mai']) for d in J}
    osszes = lapra + kontroll(r, tiltott, KONTROLL4)
    r.shuffle(osszes)
    kulcs, lapok = [], [[] for _ in range(LAPSZAM4)]
    for n, (cs, d) in enumerate(osszes):
        k, F = int(d['hanyadik']), d['mai']
        if len(helyek(szakaszok()[d['strong']][d['sorszam']]['szoveg'], F)) < k:
            raise SystemExit('HIBA: az alak nem áll a mai szövegben: %s %s %s' % (d['strong'], d['sorszam'], F))
        sima = lambda t: ' '.join(w.replace(G, '') + (G if G in w else '') for w in t.replace(MAKKEF, ' ').split())
        if cs == 'KONTROLL-SZ':
            a = sima(F)
            szavak, b = a.split(), a
            while b == a:
                b = ' '.join(r.sample(szavak, len(szavak)))
            helyes = 'mai'
        else:
            # egyesített (szórend + betűcsere) sornál a betű is más: a mai alak a saját betűivel áll
            a = sima(F) if d.get('betu') else rendben(d['uj'], F)
            b, helyes = ' '.join(d['uj'].replace(MAKKEF, ' ').split()), 'uj'
        if a == b:
            raise SystemExit('HIBA: a két alak azonos: %s %s %s' % (d['strong'], d['sorszam'], F))
        lapsz = n % LAPSZAM4
        az = 'R%d%03d' % (lapsz + 1, len(lapok[lapsz]) + 1)
        csere = r.random() < 0.5
        x, y = (b, a) if csere else (a, b)
        jo = ('1' if csere else '2') if helyes == 'uj' else ('2' if csere else '1')
        lapok[lapsz].append('### %s\nSzócikk: %s — %s\nHely: …%s…\n1) %s\n2) %s\n%s\n' % (
            az, d['strong'], LEMMA.get(d['strong'], ''), kornyezet(d['strong'], d['sorszam'], F, k, 200, 160), x, y, versblokk(d)))
        kulcs.append([az, cs, d['strong'], d['sorszam'], F, d['uj'] if helyes == 'uj' else '(kontroll)', jo, helyes, k])
    os.makedirs(VAK4, exist_ok=True)
    for n, L in enumerate(lapok):
        ut = os.path.join(VAK4, 'lap%d.md' % (n + 1))
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(L))
        print('  ', ut, len(L))
    kulcs.sort()
    ir('vak/kulcs4.tsv', 'a 4. vak kör (a régi alak próbája) kulcsa, mag %d; olvasónak nem adható' % MAG4,
       ['adat/bdb_szakaszok.tsv', LISTA + 'csere/kimaradt.tsv'], KULCS_FEJ, kulcs)
    if uj_sorok:
        with open(os.path.join(ITT, 'regi_itelet.tsv'), 'a', encoding='utf-8', newline='\n') as f:
            f.write(''.join('\t'.join(x) + '\n' for x in uj_sorok))
    print('  nem_eldontheto szórend: %d; a lapra: %d; meglévő igazolt ítéletből kézi: %d; kontroll: %d'
          % (len(J), len(lapra), len(uj_sorok), KONTROLL4))


def ertekel4():
    K = collections.OrderedDict((d['azon'], d) for d in itt('vak/kulcs4.tsv'))
    if not K:
        raise SystemExit('HIBA: nincs vak/kulcs4.tsv (előbb: huz4)')
    V, hiba = {}, []
    for n in range(1, LAPSZAM4 + 1):
        nev = 'valasz_r%d.tsv' % n
        ut = os.path.join(VAK4, nev)
        if not os.path.exists(ut):
            print('  hiányzó válaszfájl (a sorai kimaradnak):', ut)
            continue
        for d in tsv(ut):
            if not {'azon', 'valasz', 'biztos', 'masik_is_jo', 'indok'} <= set(d):
                raise SystemExit('HIBA: hiányos fejléc: ' + ut)
            d = {k: v.strip() for k, v in d.items()}
            a = d['azon']
            if a not in K or a in V:
                hiba.append('ismeretlen vagy kettőzött azonosító: %s (%s)' % (a, ut))
            elif d['valasz'] not in ('1', '2', 'egyik_sem', 'nem_dont'):
                hiba.append('érvénytelen válasz: %s: %r' % (a, d['valasz']))
            V[a] = d
        with open(ut, encoding='utf-8') as g, open(os.path.join(ITT, 'vak', nev), 'w', encoding='utf-8', newline='\n') as h:
            h.write(g.read().replace('\r\n', '\n'))
    if hiba:
        raise SystemExit('HIBA (%d):\n  ' % len(hiba) + '\n  '.join(hiba[:40]))
    c, ki = collections.Counter(), []
    for a, k in K.items():
        cs, v = k['csoport'], V.get(a)
        if not v:
            c[cs, 'hiányzik'] += 1
            continue
        x, biztos, masik = v['valasz'], v['biztos'].lower(), v['masik_is_jo'].lower()
        e = 'jó' if x == k['jo_valasz'] else 'ellene' if x in ('1', '2') else 'egyik sem' if x == 'egyik_sem' else 'nem dönt'
        c[cs, 'minta'] += 1
        c[cs, e] += 1
        if k['helyes'] == 'mai':
            continue
        it = 'igazolt' if e == 'jó' and biztos == 'igen' and masik == 'nem' else 'nyitva'
        ind = 'olvasó: %s; biztos: %s; a másik is jó: %s; %s' % (e, biztos or '-', masik or '-', v['indok'])
        ki.append([cs, k['strong'], k['sorszam'], k['regi'], k['uj'], it, ind, a])
    bem = ['adat/bdb_szakaszok.tsv', LISTA + 'vak/kulcs4.tsv']
    ir('vak/itelet_regi.tsv', 'a 4. vak kör ítélete a kulccsal összevetve', bem,
       ['csoport', 'strong', 'sorszam', 'regi', 'uj', 'itelet', 'indok', 'azon'], ki)
    o = ['minta', 'jó', 'ellene', 'egyik sem', 'nem dönt', 'hiányzik']
    csoportok = sorted({k['csoport'] for k in K.values()})
    ir('vak/eredmeny4.tsv', 'csoportonkénti eredmény a 4. körből, a kontrollsorokkal', bem,
       ['csoport'] + o, [[g] + [c[g, x] for x in o] for g in csoportok])
    print('  ítélet:', dict(collections.Counter(x[5] for x in ki)))
    for a, k in K.items():
        if a in V and (k['helyes'] == 'mai' and V[a]['valasz'] != k['jo_valasz']):
            print('  kontroll eltér:', a, k['strong'], k['sorszam'], V[a]['valasz'], '|', V[a]['indok'])


if __name__ == '__main__':
    AGAK = {'huz': huz, 'ertekel': ertekel, 'huz4': huz4, 'ertekel4': ertekel4}
    if len(sys.argv) != 2 or sys.argv[1] not in AGAK:
        raise SystemExit('használat: python olvasas.py huz|ertekel|huz4|ertekel4')
    AGAK[sys.argv[1]]()
