#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lapgen_leltar.py -- F266 Z18: a mondatfajta-leltár (a #241 Z17-Z18 lépése).

A lapgenerátor kimenetéből (a lap mellé írt `<ID>_nyom.tsv`, lásd `lapgen/nyom.py`) leltárt készít arról, hogy a három
próbalapon (TEREMT-001, HAMART-001, ISTENTISZT-001) melyik sablonból, milyen értékosztállyal hány mondat áll a lapon.

    python eszkozok/lapgen_leltar.py [KIMENET] [--id ID ...] [--ki DIR]

    KIMENET   a generált lapok könyvtára (alap: ~/.pardes/gyors_proba; benne lexikon/<ID>_*.md és <ID>_nyom.tsv);
              ilyet a `lapgen_gyors_proba.py` ír
    --ki DIR  a leltár könyvtára (alap: a repó naplok/); ide kerül: F266_leltar.md, F266_leltar.tsv (a mondatfajták)
              és F266_leltar_hiany.tsv (lista kulcs szakasz megjegyzes); mindhármat felülírja

Fogalmak:
  * Mondatfajta = (sablonkulcs, a hívás `osztaly` mezője, pl. `n=1,m=tobb`, vagy `-`). Csak a lapon álló előfordulás
    számít (a nyomfájl `hely` sora, mindkét nézetben). A kézi próza (`proza:`) és az idézet (`idezet:`) külön, rövid
    összesítésben szerepel.
  * Hibák: a `lapgen.hibafajta` találatai, amelyek helye a mondatfajta egy előfordulásába esik (a legbelső sablonhívás
    adja a mondatfajtát, akkor is, ha a találat kulcsa a benne álló `proza:…` / `idezet:…` forrás).
  * Proveniencia: mindhárom fájl elején `scope=… | forras=… | ts=…` (a `.tsv`-kben `# `-es első sor); a scope `@git:` jele
    a leltárat adó kód (`eszkozok/lapgen`, `eszkozok/lapgen_leltar.py`) utolsó commitja, `-dirty` utótaggal, ha a munkafa
    ezeken eltér; nem a HEAD.
  * Négy hiánylista (a lapon nem megjelenő, de várt mondatok): (a) a sablontábla kulcsai, amelyeket a három lap egyike
    sem hívott meg; (b) a meghívott, de egyik lapra sem került kulcsok (a horgony- vagy proveniencia-célúak külön);
    (c) a lapon álló szám- vagy listaparaméteres kulcsok, amelyeknek valamely paraméteréből a `0` / `1` / `tobb`
    osztály valamelyike egyik lapon sem fordult elő (a Z20 jelöltjei: nem mind lehetséges változat); (d) a lapra nem
    került sablonhívások száma kulcsonként (a (b) csak a lapon sehol nem álló kulcsot mutatja; a (d) a máshol a lapon
    álló kulcsok eldobott, felülírt hívásait is: `F266_leltar.tsv` `lapra_nem_kerult` oszlop, a `hiany.tsv` `d` sorai).
  * Lefedettség (DT1065: „minden kiírt mondatnak van nyoma”): a lap látható (proza / sablon / idézet / horgony fajtájú,
    nem szóköz) karaktereinek száma, és ebből a nyomtartományon kívüliek.

Könnyű futás (csak fájlokat olvas; a hibafajta-kapu másodpercek alatt lefut), sor nélkül is mehet.
"""
import argparse
import collections
import datetime
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LAPOK = ('TEREMT-001', 'HAMART-001', 'ISTENTISZT-001')
NEZETEK = ('TUDOMANYOS', 'KIZARASOK')
ALAP_KIMENET = os.path.join('~', '.pardes', 'gyors_proba')
SABLONTABLA = os.path.join(ROOT, 'adat', 'lapgen_sablonok.tsv')
OSZTALYOK = ('0', '1', 'tobb')            # a számos paraméterek osztályai (a `neg` nem várt változat)
SZAMOS_TIPUSOK = ('szam', 'tizedes', 'lista')   # a típus előtagja: a nyom a listát `lista(<elemtípus>)` alakban írja
LATHATO_FAJTAK = ('proza', 'sablon', 'idezet', 'horgony')
PELDA_HOSSZ = 120
URES = '-'


def cella(ertek, hossz=None):
    """TSV-cella: tab és sortörés szóközre cserélve, üres helyett `-`, opcionálisan rövidítve."""
    szoveg = str(ertek).replace('\t', ' ').replace('\r', ' ').replace('\n', ' ').strip()
    if hossz and len(szoveg) > hossz:
        szoveg = szoveg[:hossz - 1] + '…'
    return szoveg or URES


def md_cella(ertek, hossz=None):
    return cella(ertek, hossz).replace('|', '\\|')


def sablontabla_be(ut=SABLONTABLA):
    """{kulcs: {'mondat', 'parameterek', 'szakasz'}} a sablontáblából, a tábla sorrendjében."""
    ki = {}
    with open(ut, encoding='utf-8', newline='') as f:
        for sor in f.read().split('\n'):
            if not sor or sor.startswith('#'):
                continue
            c = sor.split('\t')
            if c[0] == 'kulcs' or len(c) < 4:
                continue
            ki[c[0]] = {'mondat': c[1], 'parameterek': c[2], 'szakasz': c[3]}
    return ki


KOD_UTAK = ('eszkozok/lapgen', 'eszkozok/lapgen_leltar.py')   # a leltár tartalmát adó kód (a generátor és ez a szkript)


def git_rovid():
    """A leltárt adó kód jelzése: a `KOD_UTAK` utolsó commitjának rövid hash-e (nem a HEAD-é), `-dirty` utótaggal, ha a
    munkafa e fájlokon eltér a commitoltól; git nélkül `?`."""
    try:
        hash_ = subprocess.run(['git', '-C', ROOT, 'log', '-1', '--format=%h', '--'] + list(KOD_UTAK),
                               capture_output=True, text=True, check=True).stdout.strip()
        if not hash_:
            return '?'
        valtozott = subprocess.run(['git', '-C', ROOT, 'status', '--porcelain', '--'] + list(KOD_UTAK),
                                   capture_output=True, text=True, check=True).stdout.strip()
        return hash_ + ('-dirty' if valtozott else '')
    except (OSError, subprocess.CalledProcessError):
        return '?'


def proveniencia(lapok, kimenet, ts=None, git=None):
    """A leltár proveniencia-sora (`scope=… | forras=… | ts=…`; az `adat/SEMA.md` 1.5 alakja); a scope a lapok és a leltárat
    adó kód utolsó commitja."""
    ts = ts or datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    git = git or git_rovid()
    return ('scope=%s@git:%s | forras=%s/lexikon/*_nyom.tsv, adat/lapgen_sablonok.tsv | ts=%s'
            % (','.join(lapok), git, kimenet.replace(os.path.expanduser('~'), '~'), ts))


# --- betöltés ---------------------------------------------------------------------------------------------------------
def betolt(kimenet, azonositok, sablon):
    """{lap: (lapok, hivasok, hibak)}: a megírt fájlokból. `lapok` {nézet: kész sorok}, `hivasok` {azonosító: NyomHivas},
    `hibak` {nézet: [Talalat]}."""
    from lapgen import hibafajta, nyom
    sablonok = {k: v['mondat'] for k, v in sablon.items()}
    from lapgen_gyors_proba import konyvek_be
    konyvek = konyvek_be()
    ki = {}
    for azon in azonositok:
        utak = {n: os.path.join(kimenet, 'lexikon', '%s_%s.md' % (azon, n)) for n in NEZETEK}
        utak = {n: u for n, u in utak.items() if os.path.exists(u)}
        nyom_ut = os.path.join(kimenet, 'lexikon', '%s_nyom.tsv' % azon)
        if not utak or not os.path.exists(nyom_ut):
            raise FileNotFoundError('nincs lap vagy nyomfájl: %s (%s)' % (azon, kimenet))
        lapok, hivasok = nyom.olvas(nyom_ut, utak)
        ki[azon] = (lapok, hivasok, {n: hibafajta.talalatok(s, sablonok, konyvek) for n, s in lapok.items()})
    return ki


# --- a leltár számítása -----------------------------------------------------------------------------------------------
def _cimsorok(sorok):
    """Soronként az aktuális (legközelebbi előző, a sort is beleértve) `#`-címsor szövege."""
    aktualis, ki = '', []
    for sor in sorok:
        t = sor.szoveg
        if t.startswith('#') and t.lstrip('#')[:1] in (' ', '\t'):
            aktualis = cella(t.lstrip('#').strip(), 40)
        ki.append(aktualis)
    return ki


def _fajta_nev(f):
    return getattr(f, 'value', f)


def felmer(adatok, sablon):
    """A leltár adatai az `adatok` ({lap: (lapok, hivasok, hibak)}) és a sablontábla alapján. Visszatér: szótár."""
    lapok_nev = list(adatok)
    mondatfajta = {}        # (kulcs, osztály) -> {'db': Counter(lap), 'szakaszok': Counter, 'hivo': Counter, 'hibak': Counter, 'pelda': ...}
    prozak = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))   # fajta ('proza' / 'idezet') -> kulcs -> Counter(lap)
    meghivott = collections.defaultdict(list)                 # sablonkulcs -> [NyomHivas] (minden hívás, a lapon kívül is)
    lapon_hivott = collections.defaultdict(list)              # sablonkulcs -> [NyomHivas] a lapon álló előfordulásokhoz
    lapon_azon = set()                                        # (lap, hívás-azonosító): a lapra került sablonhívás
    mind_hivas = collections.defaultdict(list)                # sablonkulcs -> [(lap, NyomHivas)]
    lefedettseg = {}
    for lap, (lapok, hivasok, hibak) in adatok.items():
        for h in hivasok.values():
            if h.fajta == 'sablon':
                meghivott[h.kulcs].append(h)
                mind_hivas[h.kulcs].append((lap, h))
        fed = collections.Counter()
        for nezet, sorok in lapok.items():
            cimek = _cimsorok(sorok)
            elofordulasok = collections.defaultdict(list)   # sor -> [(kezdet, veg, NyomHivas)]
            for n, sor in enumerate(sorok, start=1):
                for kezdet, veg, h, _jel in sor.nyom:
                    if h.fajta == 'sablon':
                        kulcs = (h.kulcs, h.osztaly or URES)
                        m = mondatfajta.setdefault(kulcs, {'db': collections.Counter(), 'szakaszok': collections.Counter(),
                                                           'hivo': collections.Counter(), 'hibak': collections.Counter(),
                                                           'pelda': None})
                        m['db'][lap] += 1
                        if cimek[n - 1]:
                            m['szakaszok'][cimek[n - 1]] += 1
                        m['hivo'][h.hivo] += 1
                        if m['pelda'] is None:
                            m['pelda'] = ('%s_%s' % (lap, nezet), n, cella(sor.szoveg[kezdet:veg], PELDA_HOSSZ))
                        lapon_hivott[h.kulcs].append(h)
                        lapon_azon.add((lap, h.id))
                        elofordulasok[n].append((kezdet, veg, h))
                    else:
                        prozak[h.fajta][h.kulcs][lap] += 1
            for t in hibak.get(nezet, ()):
                if t.kulcs == URES:
                    continue
                # a találat kulcsa a helyet fedő legbelső hívás (lehet `proza:…` / `idezet:…` is): a mondatfajta a helyet
                # fedő legbelső SABLONhívás
                jeloltek = [e for e in elofordulasok.get(t.sor, ()) if e[0] <= t.oszlop - 1 < e[1]]
                if not jeloltek:
                    continue
                e = min(jeloltek, key=lambda x: x[1] - x[0])
                mondatfajta[(e[2].kulcs, e[2].osztaly or URES)]['hibak'][t.fajta] += 1
            # lefedettség: a látható (nem szóköz) karakterek fajtánként, és a nyomtartományon kívüliek
            for n, sor in enumerate(sorok, start=1):
                cimke = [None] * len(sor.szoveg)
                for kezdet, veg, f in sor.tartomanyok:
                    nev = _fajta_nev(f)
                    if nev in LATHATO_FAJTAK:
                        for i in range(kezdet, min(veg, len(cimke))):
                            cimke[i] = nev
                fedett = [False] * len(sor.szoveg)
                for kezdet, veg, _h, _j in sor.nyom:
                    for i in range(kezdet, min(veg, len(fedett))):
                        fedett[i] = True
                for i, nev in enumerate(cimke):
                    if nev and not sor.szoveg[i].isspace():
                        fed[nev, 'ossz'] += 1
                        if not fedett[i]:
                            fed[nev, 'nyom_nelkul'] += 1
        lefedettseg[lap] = fed
    # (a) a sablontábla kulcsai, amelyeket egyetlen lap sem hívott meg
    a_lista = [(k, v['szakasz']) for k, v in sablon.items() if k not in meghivott]
    # (b) meghívott, de egyik lapra sem került kulcs
    b_lista = []
    for k, hivasok_ in meghivott.items():
        if k in lapon_hivott:
            continue
        mashol = sorted({j for h in hivasok_ for j in h.jel.split(',') if j in ('horgony', 'prov')})
        hivo = collections.Counter(h.hivo for h in hivasok_).most_common(1)[0][0]
        b_lista.append((k, sablon.get(k, {}).get('szakasz', '?'), mashol, hivo, len(hivasok_)))
    # (d) a lapra nem került sablonhívások kulcsonként (a lapon máshol álló kulcsnál is: a (b) csak a sehol sem álló kulcsot
    # mutatja); a hívás akkor „nem került a lapra”, ha egyetlen nézetben sincs `hely` sora
    nem_lapon = {}
    for k, hivasok_ in mind_hivas.items():
        db = sum(1 for lap, h in hivasok_ if (lap, h.id) not in lapon_azon)
        if db:
            nem_lapon[k] = db
    d_lista = [(k, sablon.get(k, {}).get('szakasz', '?'), db, len(mind_hivas[k]),
                collections.Counter(h.hivo for lap, h in mind_hivas[k] if (lap, h.id) not in lapon_azon).most_common(1)[0][0])
               for k, db in nem_lapon.items() if k in lapon_hivott]
    # (c) szám- vagy listaparaméteres kulcs, amelynek valamely paraméteréből hiányzik osztály
    c_lista = []
    for k, hivasok_ in lapon_hivott.items():
        param = collections.defaultdict(set)
        for h in hivasok_:
            for nev, tipus, _sz, osztaly in h.ertekek:
                if tipus.startswith(SZAMOS_TIPUSOK) and osztaly:
                    param[nev].add(osztaly)
        for nev, latott in param.items():
            hianyzo = [o for o in OSZTALYOK if o not in latott]
            if hianyzo:
                c_lista.append((k, sablon.get(k, {}).get('szakasz', '?'), nev, sorted(latott), hianyzo))
    return {'lapok': lapok_nev, 'mondatfajta': mondatfajta, 'prozak': prozak, 'a': a_lista, 'b': b_lista, 'c': c_lista,
            'd': d_lista, 'nem_lapon': nem_lapon,
            'lefedettseg': lefedettseg, 'lapon_kulcsok': set(lapon_hivott)}


# --- kiírás -----------------------------------------------------------------------------------------------------------
def _sorrend(sablon):
    """(szakasz-sorrend, kulcs-sorrend) a sablontábla sorrendjében."""
    szakaszok, kulcsok = {}, {}
    for k, v in sablon.items():
        szakaszok.setdefault(v['szakasz'], len(szakaszok))
        kulcsok[k] = len(kulcsok)
    return szakaszok, kulcsok


def _fajtak_rendezve(adat, sablon):
    szakasz_sor, kulcs_sor = _sorrend(sablon)
    nagy = 10 ** 6
    def rendez(e):
        kulcs, osztaly = e
        sz = sablon.get(kulcs, {}).get('szakasz', '?')
        return (szakasz_sor.get(sz, nagy), kulcs_sor.get(kulcs, nagy), kulcs, osztaly)
    return sorted(adat['mondatfajta'], key=rendez)


def tsv_sorok(adat, sablon, prov=None):
    """A mondatfajta-tábla sorai; `prov` esetén az első sor a `# `-es proveniencia-sor."""
    lapok = adat['lapok']
    fej = ['kulcs', 'szakasz', 'osztaly'] + lapok + ['osszes', 'lapszakaszok', 'hibak', 'hivo', 'pelda_lap', 'pelda_sor',
                                                       'pelda', 'lapra_nem_kerult']
    ki = ['\t'.join(fej)]
    for kulcs, osztaly in _fajtak_rendezve(adat, sablon):
        m = adat['mondatfajta'][kulcs, osztaly]
        hibak = ','.join('%s:%d' % (f, d) for f, d in sorted(m['hibak'].items())) or URES
        szakaszok = ';'.join(c.replace(';', ',') for c, _d in m['szakaszok'].most_common(3)) or URES
        pelda_lap, pelda_sor, pelda = m['pelda']
        sor = [kulcs, sablon.get(kulcs, {}).get('szakasz', '?'), osztaly] + [str(m['db'][l]) for l in lapok]
        sor += [str(sum(m['db'].values())), szakaszok, hibak, m['hivo'].most_common(1)[0][0], pelda_lap, str(pelda_sor),
                pelda, str(adat['nem_lapon'].get(kulcs, 0))]
        ki.append('\t'.join(cella(c) for c in sor))
    return (['# ' + prov] if prov else []) + ki


def hiany_sorok(adat, prov=None):
    ki = (['# ' + prov] if prov else []) + ['\t'.join(('lista', 'kulcs', 'szakasz', 'megjegyzes'))]
    for kulcs, szakasz in adat['a']:
        ki.append('\t'.join(cella(c) for c in ('a', kulcs, szakasz, 'egyik lap sem hívta meg')))
    for kulcs, szakasz, mashol, hivo, db in adat['b']:
        jegyz = ('nem szövegként áll (%s); ' % '+'.join(mashol) if mashol else 'nincs a lapon; ') + 'hívó: %s; hívás: %d' % (hivo, db)
        ki.append('\t'.join(cella(c) for c in ('b', kulcs, szakasz, jegyz)))
    for kulcs, szakasz, nev, latott, hianyzo in adat['c']:
        ki.append('\t'.join(cella(c) for c in ('c', kulcs, szakasz, 'paraméter: %s; látott: %s; hiányzik: %s'
                                                % (nev, ','.join(latott), ','.join(hianyzo)))))
    for kulcs, szakasz, db, ossz, hivo in adat['d']:
        ki.append('\t'.join(cella(c) for c in ('d', kulcs, szakasz, 'a kulcs máshol a lapon áll; lapra nem került hívás: '
                                                '%d az összes %d-ből; hívó: %s' % (db, ossz, hivo))))
    return ki


def _lefedettseg_sorok(adat):
    sorok = ['| lap | fajta | látható karakter | nyom nélküli | nyom nélküli % |', '|---|---|---:|---:|---:|']
    for lap in adat['lapok']:
        fed = adat['lefedettseg'][lap]
        lap_ossz = [0, 0]
        for f in LATHATO_FAJTAK:
            o, n = fed[f, 'ossz'], fed[f, 'nyom_nelkul']
            lap_ossz[0] += o
            lap_ossz[1] += n
            sorok.append('| %s | %s | %d | %d | %s |' % (lap, f, o, n, ('%.2f' % (100.0 * n / o)) if o else '-'))
        sorok.append('| %s | **összesen** | %d | %d | %s |' % (lap, lap_ossz[0], lap_ossz[1],
                                                           ('%.2f' % (100.0 * lap_ossz[1] / lap_ossz[0])) if lap_ossz[0] else '-'))
    return sorok


def lefedettseg_osszeg(adat):
    """(látható, nyom nélküli) az összes lapon."""
    o = n = 0
    for lap in adat['lapok']:
        for f in LATHATO_FAJTAK:
            o += adat['lefedettseg'][lap][f, 'ossz']
            n += adat['lefedettseg'][lap][f, 'nyom_nelkul']
    return o, n


def md_szoveg(adat, sablon, kimenet, ts=None, git=None):
    lapok = adat['lapok']
    prov = proveniencia(lapok, kimenet, ts, git)
    szakasz_sor, _k = _sorrend(sablon)
    fajtak = _fajtak_rendezve(adat, sablon)
    kulcsok = {k for k, _o in fajtak}
    eloford = {l: sum(m['db'][l] for m in adat['mondatfajta'].values()) for l in lapok}
    o, n = lefedettseg_osszeg(adat)
    ki = ['# F266 Z18: a lapgenerátor mondatfajta-leltára', '',
          '*%s*' % prov, '',
          '## Összesítés', '',
          '- mondatfajta (sablonkulcs × értékosztály): **%d**; sablonkulcs a lapokon: **%d** (a sablontáblában: %d)'
          % (len(fajtak), len(kulcsok), len(sablon)),
          '- a lapon álló sablon-előfordulás laponként: %s' % ', '.join('%s %d' % (l, eloford[l]) for l in lapok),
          '- (a) egyik lap által sem hívott kulcs: **%d**; (b) meghívott, de lapra nem került kulcs: **%d**; '
          '(c) hiányzó osztályú számos paraméter: **%d**; (d) a lapra nem került sablonhívás: **%d** hívás, **%d** kulcson '
          '(ebből **%d** kulcs máshol a lapon áll)'
          % (len(adat['a']), len(adat['b']), len(adat['c']), sum(adat['nem_lapon'].values()), len(adat['nem_lapon']),
             len(adat['d'])),
          '- lefedettség: %d látható karakterből %d (%.2f%%) esik nyomtartományon kívülre' % (o, n, 100.0 * n / o if o else 0.0),
          '', '## Hogyan olvasd', '',
          'A leltár a lapot nem helyettesíti: a lapot a helyén olvasd, a leltár azt mondja meg, hogy a lap egy-egy mondata '
          'melyik sablonból készült, és milyen értékosztállyal (`n=1`: egy; `n=tobb`: több; `0`: nulla; `-`: nincs '
          'számos paraméter). Egy sor egy mondatfajta; a `T/H/I` oszlop a három lapon (%s) álló előfordulások száma. '
          'A `hibák` a `lapgen.hibafajta` kapuinak találatai, amelyek ezen a mondatfajtán állnak (fajta:db); a példa a '
          'lapról vett első előfordulás. A hiánylistákat a Z19 olvasója a „mi nem jelenik meg a lapokon” kérdéshez, '
          'a Z20 a hiányzó egy-, több- és nullaelemes változatok jelöltjeihez használja.' % ', '.join(lapok), '']
    ki += ['## Mondatfajták szakaszonként', '']
    szakaszok = collections.OrderedDict()
    for kulcs, osztaly in fajtak:
        szakaszok.setdefault(sablon.get(kulcs, {}).get('szakasz', '?'), []).append((kulcs, osztaly))
    fej = '| kulcs | osztály | %s | hibák | példa |' % '/'.join(l.split('-')[0][:1] for l in lapok)
    for sz, tagok in szakaszok.items():
        ki += ['### szakasz: %s (%d mondatfajta)' % (sz, len(tagok)), '', fej, '|---|---|---|---|---|']
        for kulcs, osztaly in tagok:
            m = adat['mondatfajta'][kulcs, osztaly]
            hibak = ', '.join('%s:%d' % (f, d) for f, d in sorted(m['hibak'].items())) or '-'
            ki.append('| `%s` | %s | %s | %s | %s |' % (kulcs, md_cella(osztaly), '/'.join(str(m['db'][l]) for l in lapok),
                                                       md_cella(hibak), md_cella(m['pelda'][2], 80)))
        ki.append('')
    ki += ['## (a) A sablontábla kulcsai, amelyeket a három lap egyike sem hívott meg', '']
    csop = collections.OrderedDict()
    for kulcs, sz in sorted(adat['a'], key=lambda e: szakasz_sor.get(e[1], 10 ** 6)):
        csop.setdefault(sz, []).append(kulcs)
    ki += ['- szakasz %s: %s' % (sz, ', '.join('`%s`' % k for k in ks)) for sz, ks in csop.items()] or ['(nincs)']
    ki += ['', '## (b) Meghívott, de egyik lapra sem került kulcsok', '']
    ki += ['Nem szövegként állnak (horgony vagy proveniencia-célú): nem hiányoznak.', '']
    nem_szoveg = [e for e in adat['b'] if e[2]]
    for k, sz, mashol, hivo, db in nem_szoveg:
        ki.append('- `%s` (szakasz %s) — %s; hívó: %s; hívás: %d' % (k, sz, '+'.join(mashol), hivo, db))
    if not nem_szoveg:
        ki.append('(nincs ilyen kulcs)')
    ki += ['', 'Nincs a lapon (valódi hiány):', '']
    van = False
    for k, sz, mashol, hivo, db in adat['b']:
        if not mashol:
            van = True
            ki.append('- `%s` (szakasz %s) — hívó: %s; hívás: %d' % (k, sz, hivo, db))
    if not van:
        ki.append('(nincs)')
    ki += ['', '## (c) Szám- vagy listaparaméteres kulcsok, amelyeknek egy osztálya egyik lapon sem fordult elő', '',
           'Az osztályok: `0`, `1`, `tobb`. Ezek a nulla-, egy- és többelemes változat **jelöltjei** a Z20-hoz; '
           'nem mind lehetséges (egy paraméter eleve lehet csak többelemes, vagy a nullaelemes eset a kulcsot nem hívja meg): '
           'a lehetőségről a Z20 dönt.', '']
    if adat['c']:
        ki += ['| kulcs | szakasz | paraméter | látott | hiányzó |', '|---|---|---|---|---|']
        for k, sz, nev, latott, hianyzo in adat['c']:
            ki.append('| `%s` | %s | %s | %s | %s |' % (k, sz, nev, ', '.join(latott), ', '.join(hianyzo)))
    else:
        ki.append('(nincs)')
    ki += ['', '## (d) A lapra nem került sablonhívások kulcsonként (a lapon máshol álló kulcsokra)', '',
           'A (b) csak a lapon sehol nem álló kulcsot mutatja; ez a lista azokat a kulcsokat, amelyeknek a lapon áll '
           'példánya, de egyes hívásaik (a generátor eldobta, felülírta, vagy másik helyre tette) nem kerültek a lapra. '
           'A `hívás` a nyomfájl `hivas` sorainak száma, laponként összesítve; a `lapra nem került` az, amelyiknek egyik '
           'nézetben sincs `hely` sora.', '']
    if adat['d']:
        ki += ['| kulcs | szakasz | lapra nem került | összes hívás | hívó |', '|---|---|---:|---:|---|']
        for k, sz, db, ossz, hivo in sorted(adat['d'], key=lambda e: (-e[2], e[0])):
            ki.append('| `%s` | %s | %d | %d | %s |' % (k, sz, db, ossz, md_cella(hivo, 60)))
    else:
        ki.append('(nincs)')
    ki += ['', '## Kézi próza és idézet (külön összesítés, a lapon álló előfordulások kulcsonként)', '']
    for fajta, cim in (('proza', 'Kézi próza (`proza:`)'), ('idezet', 'Idézet (`idezet:`)')):
        tabla = adat['prozak'].get(fajta, {})
        ki += ['### %s: %d kulcs, %d előfordulás' % (cim, len(tabla), sum(sum(c.values()) for c in tabla.values())), '',
               '| kulcs | %s |' % ' | '.join(lapok), '|---|%s|' % '|'.join('---:' for _ in lapok)]
        for k in sorted(tabla):
            ki.append('| `%s` | %s |' % (k, ' | '.join(str(tabla[k][l]) for l in lapok)))
        ki.append('')
    ki += ['## Lefedettség (DT1065: minden kiírt mondatnak van nyoma)', '',
           'Látható karakter: a fajta-térkép szerint proza, sablon, idézet vagy horgony fajtájú, nem szóköz karakter '
           '(mindkét nézetben). „Nyom nélküli”: egyetlen nyomtartomány sem fedi.', ''] + _lefedettseg_sorok(adat) + ['']
    return '\n'.join(ki)


def main(argv=None):
    ap = argparse.ArgumentParser(description='A lapgenerátor mondatfajta-leltára (F266 Z18).')
    ap.add_argument('kimenet', nargs='?', default=ALAP_KIMENET)
    ap.add_argument('--id', nargs='+', default=list(LAPOK))
    ap.add_argument('--ki', default=os.path.join(ROOT, 'naplok'))
    a = ap.parse_args(argv)
    kimenet = os.path.expanduser(a.kimenet)
    sablon = sablontabla_be()
    try:
        adatok = betolt(kimenet, a.id, sablon)
    except (OSError, ValueError) as hiba:
        print('HIBA: %s' % hiba, file=sys.stderr)
        return 2
    adat = felmer(adatok, sablon)
    os.makedirs(a.ki, exist_ok=True)
    ts = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    git = git_rovid()
    prov = proveniencia(adat['lapok'], kimenet, ts, git)
    kiirando = (('F266_leltar.md', md_szoveg(adat, sablon, kimenet, ts=ts, git=git)),
                ('F266_leltar.tsv', '\n'.join(tsv_sorok(adat, sablon, prov)) + '\n'),
                ('F266_leltar_hiany.tsv', '\n'.join(hiany_sorok(adat, prov)) + '\n'))
    for nev, szoveg in kiirando:
        with open(os.path.join(a.ki, nev), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg if szoveg.endswith('\n') else szoveg + '\n')
        print('megírva: %s' % os.path.join(a.ki, nev))
    o, n = lefedettseg_osszeg(adat)
    print('mondatfajta: %d | kulcs a lapon: %d | (a) %d | (b) %d | (c) %d | (d) %d hívás / %d kulcs (máshol a lapon: %d) '
          '| lefedettség: %d látható, %d nyom nélküli'
          % (len(adat['mondatfajta']), len(adat['lapon_kulcsok']), len(adat['a']), len(adat['b']), len(adat['c']),
             sum(adat['nem_lapon'].values()), len(adat['nem_lapon']), len(adat['d']), o, n))
    return 0


if __name__ == '__main__':
    sys.exit(main())
