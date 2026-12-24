"""osszevet.py — a versszám-átváltás (D80) előtti és utáni fa összevetése: a táblasorok és a cikkszöveg tételes listái.

  python osszevet.py --elotte <fa> --utana <fa> --kep-elotte a.json --kep-utana b.json
Kilépési kód: 0, ha a mérce (a terv 4. szakaszának 1., 2., 4., 5. pontja, és a 3. az újramért számmal) teljesül; különben 1."""
import argparse
import collections
import json
import os
import re
import sys

from kozos import cella_hash, fajl_hash, ir, szotarak, tabla

VJ = 'adat/bdb_vers_jelentes.tsv'
MEZOK = ('karoli_vers', 'vers_feloldas', 'okkod')
LOVAK = {('H0705', 'Neh 7:68'): 1, ('H5483', 'Neh 7:68'): 1, ('H6505', 'Neh 7:68'): 2, ('H7651', 'Neh 7:68'): 1}
# az első öt: a hely száma már a Károlié (H1980: a BDB az angol számot írja); a többi: név szerint nyitott szám (OLVASAS_70)
KIVETEL = {**LOVAK, ('H1980', 'Préd 5:1'): 1,
           ('H0269', 'Én 5:12'): 1, ('H3823', 'Én 5:6'): 1, ('H4671', 'Hós 13:8'): 1, ('H8382', 'Én 5:2'): 1}
VALTOZATLAN = ['adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/forditasok.tsv',
               'konkordancia/Karoli_versmegfeleltetes.tsv']
NINCS = '*(a Károli-fordításban nincs ilyen vers; a hivatkozás a szótárból származik)*'
# egy szám a cikkben: a kiírt szám, a héber eredetije és a hiány jele
SZAM = re.compile(r'(?P<ki>\d{1,3}(?:\s?:\d{1,3})?)(?P<hz> \(héber számozás: (?P<h>\d+:\d+)\))?(?P<n> %s)?' % re.escape(NINCS))


def nyers(szoveg):
    """(a cikk szövege a számok helyén a szótár vers-számával, [(kiírt, héber, hiányjel, kezdet, a szótár száma)]). A vessző utáni
    folytatás („10”) és a fejezettel kiírt alakja („10:7 (héber számozás: 10:10)”) ugyanaz a hely."""
    ki, poz, szamok = [], 0, []
    for m in SZAM.finditer(szoveg):
        a = re.sub(r'\s', '', m.group('ki'))
        a0 = m.group('h') or a
        ki.append(szoveg[poz:m.start()] + '#' + a0.rsplit(':', 1)[-1])
        poz = m.end()
        szamok.append((a, m.group('h') or '', bool(m.group('n')), m.start(), a0))
    return ''.join(ki) + szoveg[poz:], szamok


def tahot(gyoker):
    d = collections.defaultdict(set)
    for r in szotarak(gyoker, 'konkordancia/TAHOT_kivonat.tsv'):
        m = re.match(r'H0*(\d+)', r['Strong-szám'])
        if m:
            d[r['Igehely']].add(int(m.group(1)))
    return d


def fo():
    p = argparse.ArgumentParser(description=__doc__)
    for x in ('elotte', 'utana', 'kep-elotte', 'kep-utana'):
        p.add_argument('--' + x, required=True)
    p.add_argument('--vj-utana', help='más utána-tábla (próbasértéshez)')
    p.add_argument('--csak-merce', action='store_true', help='listát nem ír (próbasértéshez)')
    a = p.parse_args()
    global ir
    if a.csak_merce:
        ir = lambda *x: None  # noqa: E731
    hibak, scope = [], 'a teljes BDB, 8090 szócikk'
    fej, e = tabla(a.elotte, VJ)
    fej2, u = tabla(os.path.dirname(a.vj_utana), os.path.basename(a.vj_utana)) if a.vj_utana else tabla(a.utana, VJ)
    if fej != fej2 or len(e) != len(u):
        raise SystemExit('HIBA: a tábla fejléce vagy sorszáma változott')
    i = {n: k for k, n in enumerate(fej)}
    T = tahot(a.elotte)
    forras = 'osszevet.py + ' + ', '.join('%s@%s' % (r, fajl_hash(a.elotte, r)[:12]) for r in [VJ] + VALTOZATLAN)

    def van(strong, vers):
        return 'igen' if int(re.match(r'H0*(\d+)', strong).group(1)) in T.get(vers, ()) else 'nem'
    # --- 1. a táblasorok
    sorok, lovak, csop = [], collections.Counter(), collections.Counter()
    motiv = collections.defaultdict(set)
    for r in szotarak(a.elotte, 'adat/elofordulasok.tsv'):
        for s in re.findall(r'H\d{4}', r['strong']):
            for v in re.findall(r'\S+ \d+:\d+', r['igehely']):
                motiv[(s, v)].add(r['id'])
    for x, y in zip(e, u):
        kul = [n for n in fej if x[i[n]] != y[i[n]]]
        if (x[0], x[i['mt_vers']]) in KIVETEL and x[i['szurt']] != '1':
            lovak[(x[0], x[i['mt_vers']])] += 1
            if kul:
                hibak.append('lovas hely változott: %s' % x[:8])
        if not kul:
            continue
        if set(kul) - set(MEZOK):
            hibak.append('tiltott mező változott: %s %s' % (x[:5], kul))
        mt = x[i['mt_vers']]
        cs = 'A: a verstábla eltérő számot ad' if y[i['vers_feloldas']] == 'atkulcsolt_verstabla' else 'B: a verstábla azonos számot ad'
        csop[cs] += 1
        kr, ku = x[i['karoli_vers']], y[i['karoli_vers']]
        ures = '\t'.join(x)
        sorok.append([cs, x[0], x[i['sorszam']], x[i['poz']], x[i['nyers']], mt] +
                     sum(([x[i[n]] or '—', y[i[n]] or '—'] for n in MEZOK), []) +
                     [van(x[0], kr or mt), van(x[0], ku), ', '.join(sorted(motiv.get((x[0], ku), ()))) or '—', cella_hash(ures)])
    if dict(lovak) != KIVETEL:
        hibak.append('a név szerinti kivételek száma: %s' % dict(lovak))
    ir('atvaltas_tabla.tsv', scope, ['csoport', 'strong', 'sorszam', 'poz', 'nyers', 'mt_vers', 'karoli_regi', 'karoli_uj',
                                    'feloldas_regi', 'feloldas_uj', 'okkod_regi', 'okkod_uj', 'tahot_a_regi_versben',
                                    'tahot_az_uj_versben', 'motivum_helye', 'sor_hash'], sorok, forras)
    # az utána-tábla minden sora a verstábla szerint áll-e (a generátortól független számítás)
    kit, azonos = {}, set()
    for r in szotarak(a.elotte, 'konkordancia/Karoli_versmegfeleltetes.tsv'):
        k = r['igehely_karoli'].rsplit(' ', 1)[0]
        if r['igehely_mt']:
            kit['%s %s' % (k, r['igehely_mt'])] = r['igehely_karoli']
        elif 'NYITOTT' not in r['megjegyzes']:
            azonos.add(r['igehely_karoli'])
    nyitott = []
    for y in u:
        mt = y[i['mt_vers']]
        if y[i['szurt']] == '1' or not mt or y[i['vers_feloldas']] in ('usz', 'nem_letezo_vers') or (y[0], mt) in KIVETEL:
            continue
        mt = re.sub('^JSir ', 'Sir ', mt)
        cel = kit.get(mt) or (mt if mt in azonos else '')
        if cel and cel != y[i['karoli_vers']]:
            hibak.append('a verstábla mást mond: %s → %s, a verstábla: %s' % (y[:3] + [mt], y[i['karoli_vers']] or '—', cel))
        elif not cel:
            nyitott.append([y[0], y[i['sorszam']], y[i['nyers']], mt, y[i['karoli_vers']] or '—', y[i['vers_feloldas']]])
    ir('atvaltas_nyitott.tsv', scope, ['strong', 'sorszam', 'nyers', 'mt_vers', 'karoli_vers', 'vers_feloldas'], nyitott,
       forras + ' (a két maszoréta verset fedő Károli-versek második fele: naplok/BEOLVASZTAS/versszam/osszevont_versek.tsv)')
    # --- 2. a szöveg és a verstábla
    for r in VALTOZATLAN:
        if fajl_hash(a.elotte, r) != fajl_hash(a.utana, r):
            hibak.append('változott: %s' % r)
    # --- 3–5. a cikkszöveg
    with open(a.kep_elotte, encoding='utf-8') as f:
        ke = json.load(f)
    with open(a.kep_utana, encoding='utf-8') as f:
        ku_ = json.load(f)
    valt, fajta = [], collections.Counter()
    for st in sorted(ke['cikk']):
        r1, s1 = nyers(ke['cikk'][st])
        r2, s2 = nyers(ku_['cikk'][st])
        if r1 != r2 or len(s1) != len(s2):
            hibak.append('a cikk szövege a számokon kívül is változott: %s' % st)
            continue
        for p1, p2 in zip(s1, s2):
            if ':' in p1[4] and ':' in p2[4] and p1[4] != p2[4]:
                hibak.append('a szótár száma változott: %s %s → %s' % (st, p1[4], p2[4]))
            if p1[:3] == p2[:3]:
                continue
            f = ('a folytatás fejezetszámmal' if p1[1] and p1[1] == p2[1] and p2[0].endswith(':' + p1[0]) else 'téves hiányjel helyett Károli-szám' if p1[2] and p2[1] else 'hiányjel eltűnt' if p1[2] else
                 'új hiányjel' if p2[2] else 'új átváltás' if not p1[1] and p2[1] else 'más Károli-szám' if p1[1] != '' and p2[1]
                 else 'átváltás elmaradt')
            fajta[f] += 1
            t = ku_['cikk'][st]
            valt.append([f, st, p1[0], p1[1] or '—', 'igen' if p1[2] else 'nem', p2[0], p2[1] or '—', 'igen' if p2[2] else 'nem',
                         re.sub(r'\s+', ' ', t[max(0, p2[3] - 60):p2[3] + 60]), cella_hash(ke['cikk'][st])])
    ir('atvaltas_cikk.tsv', scope, ['fajta', 'strong', 'kiirt_regi', 'heber_regi', 'hianyjel_regi', 'kiirt_uj', 'heber_uj',
                                   'hianyjel_uj', 'kornyezet_uj', 'cikk_hash'], valt, forras)
    # 4. hiányjel ott, ahol van Károli-pár
    jel_par = {}
    for nev, k in (('elotte', ke), ('utana', ku_)):
        db, ossz = [], 0
        for st, t in k['cikk'].items():
            konyv = None
            for m in re.finditer(r'(?:(?<!\w)([1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,6})\s)?(\d+:\d+)(?: \(héber számozás: [^)]*\))?( %s)?' %
                                 re.escape(NINCS), t):
                konyv = m.group(1) or konyv
                if m.group(3):
                    ossz += 1
                    par = k['par'].get('%s %s' % (konyv, m.group(2)))
                    if par and par != [m.group(2)]:
                        db.append((st, '%s %s' % (konyv, m.group(2)), ', '.join(par)))
        jel_par[nev] = (ossz, db)
    if jel_par['utana'][1]:
        hibak.append('hiányjel Károli-páros helyen: %s' % jel_par['utana'][1])
    # 3. a mérő sorai
    biztos = lambda k: [x for x in k['szamozas']['sorok'] if not x[5]]  # noqa: E731
    kettos = lambda k: [x for x in k['szamozas']['sorok'] if x[5]]  # noqa: E731
    maradek = collections.Counter((x[0], '%s %d:%d' % tuple(x[1:4])) for x in biztos(ku_))
    if dict(maradek) != LOVAK:
        hibak.append('a biztos hiba maradéka nem pontosan a lovas helyek: %s' % dict(maradek))
    elter = [x for x in ku_['atvaltas_rossz'] if x[4]]
    if elter:
        hibak.append('a kiírt Károli-szám a független elemző szerint nem a héber szám párja: %d hely, pl. %s' % (len(elter), elter[:2]))
    ir('ketertelmu_maradek.tsv', scope, ['strong', 'szam', 'karoli_par', 'tahot_a_szamon', 'tahot_a_paron', 'kornyezet'],
       [[x[0], '%s %d:%d' % tuple(x[1:4]), ', '.join(x[4]), van(x[0], '%s %d:%d' % tuple(x[1:4])),
         ', '.join(van(x[0], '%s %s' % (x[1], c)) for c in x[4]), kornyezet(ku_['cikk'][x[0]], x)] for x in kettos(ku_)], forras)
    print('táblasor: %d (%s)' % (len(sorok), '; '.join('%s: %d' % c for c in sorted(csop.items()))))
    print('  a szó a TAHOT szerint (régi vers / új vers): %s' % dict(collections.Counter((s[0][0], s[12], s[13]) for s in sorok)))
    print('  motívum helyére eső sor: %d' % sum(1 for s in sorok if s[14] != '—'))
    print('biztos hiba: %d → %d; kétértelmű: %d → %d; más kiadás száma: %d → %d' % (
        len(biztos(ke)), len(biztos(ku_)), len(kettos(ke)), len(kettos(ku_)), ke['szamozas']['kiadas'], ku_['szamozas']['kiadas']))
    print('hiányjel a cikkekben: %d → %d, ebből Károli-páros helyen: %d → %d' % (
        jel_par['elotte'][0], jel_par['utana'][0], len(jel_par['elotte'][1]), len(jel_par['utana'][1])))
    print('változó szám a cikkekben: %d (%s), %d szócikkben' % (len(valt), dict(fajta), len({v[1] for v in valt})))
    print('a verstábla szerint nem dönthető táblasor (összevont vers második fele): %d, ebből Károli-vers nélkül: %d' % (
        len(nyitott), sum(1 for x in nyitott if x[4] == '—')))
    for h in hibak[:12]:
        print('HIBA:', h)
    print('MÉRCE: %s' % ('BUKIK, %d tétel' % len(hibak) if hibak else 'teljesül'))
    return 1 if hibak else 0


def kornyezet(t, x):
    fv = '%d:%d' % (x[2], x[3])
    m = re.search(r'(?<!\d)%s(?!\d)(?! \(héber)' % re.escape(fv), t) or re.search(r'(?<!\d)%d:' % x[2], t)
    return re.sub(r'\s+', ' ', t[max(0, m.start() - 70):m.start() + 50]) if m else '—'


if __name__ == '__main__':
    sys.exit(fo())
