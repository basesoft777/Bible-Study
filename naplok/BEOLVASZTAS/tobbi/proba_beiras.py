#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3 (241 A szál): az LSJ, az LXX, a versmegfeleltetés és a Károli-kereszthivatkozás teljes beírása egy lépéssorban.

    python naplok/BEOLVASZTAS/tobbi/proba_beiras.py [--gyoker MAPPA]          csak az előfeltételek (nem ír)
    python naplok/BEOLVASZTAS/tobbi/proba_beiras.py [--gyoker MAPPA] --ir     beírás + gépi ellenőrzés
    … --foltok-fent     a foltok már a fában állnak (a főpróba foltsora, F241-KI23.26): az 1. lépés kimarad, de a két kötelező
                        tanúsornak a beolvasztó két tanútáblájában kell állnia

Minden bemenet a `--gyoker` fájából jön, a listák és a `folt/*.patch` is. Eltérő alapnál semmi nem íródik: minden
listatábla bájtra a lista `alap=` commitjában álló legyen, a két javítótábla a mai állapotban, a naplóhelyek üresek, a
foltok EGYÜTT alkalmazhatók (egy bemenetben: az egymást átfedő foltok is kibuknak; alkalmazás mind vagy semmi). A
kimenet determinisztikus (a futás idejét semmi nem írja be).

A foltok az 1. lépés: a `folt/a_tanuk.patch` nélkül a beolvasztó a 249 LSJ- és a 89 LXX-cserét (338) mind
`tanu_ismeretlen` okkal utasítja el; az előfeltétel-ellenőrzés név szerint megköveteli.

Lépések: 1. foltok · 2. LSJ-csere (közös beolvasztó) · 3. LSJ-kiürítés (saját sornapló) · 4. a módosuló javítósorok
(`lsj_javitosor_valtozas.tsv`), a `lsj_forras_javitas` `modul_hash` és a hibás Perseus-alakok (előtag, szóköz) javítása
a javítótáblában (KI23.3) · 5. LXX-csere (közös beolvasztó) és a híd (saját sornapló) · 6. versmegfeleltetés javítótáblájának
kiürítése · 7. Károli-kereszthivatkozás (saját sornapló) · 8. utómérés és a két őr. A közös beolvasztón kívüli
változásokat a lánc mappájának `kieg.tsv`-je (`fajl`, `kulcs`) sorolja fel a minőségőrnek.

Beírni csak tiszta (commitolt) fán lehet. Ha a beírás az első írás után bármely okból megáll, a futás hangosan jelzi,
hogy a fa félig írt, kiírja a visszaállítás parancsait, és nem nulla kóddal zárul.

TSV-olvasás split('\\t'), írás '\\t'.join (a csv modul nélkül).
"""
import argparse
import glob
import hashlib
import os
import subprocess
import sys
import traceback

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))

T = 'naplok/BEOLVASZTAS/tobbi'
LSJ = 'konkordancia/LSJ_teljes.tsv'
LSJ_MEZO = 'Teljes_szocikk'
LSJ_JAV = 'adat/lsj_forras_javitas.tsv'
HID = 'adat/kulso/lxx_bridge.tsv'
KH = 'konkordancia/Karoli_kereszthivatkozasok.tsv'
VM_JAV = 'konkordancia/Karoli_versmegfeleltetes_javitas.tsv'
LISTAK = ('lsj_csere_irhato.tsv', 'lsj_potszoveg_csere.tsv', 'lxx_csere_irhato.tsv', 'hid_sorlista.tsv',
          'kh_sorlista.tsv')
# a közös író futása előtt ezek a fájlok nem létezhetnek
UJ_FAJLOK = ('naplok/BEOLVASZTAS/lsj/naplo.tsv', 'naplok/BEOLVASZTAS/lsj/kieg.tsv',
             'naplok/BEOLVASZTAS/lsj_uritett/naplo.tsv', 'naplok/BEOLVASZTAS/lsj_uritett/kieg.tsv',
             'naplok/BEOLVASZTAS/lxx/naplo.tsv', 'naplok/BEOLVASZTAS/lxx_hid/naplo.tsv',
             'naplok/BEOLVASZTAS/lxx_hid/kieg.tsv', 'naplok/BEOLVASZTAS/versmegf_javitas/kieg.tsv',
             'naplok/BEOLVASZTAS/karoli_kh/naplo.tsv', 'naplok/BEOLVASZTAS/karoli_kh/kieg.tsv')
NAPLOK = ('lsj', 'lsj_uritett', 'lxx', 'lxx_hid', 'karoli_kh')
VM_DB = 436
VALTOZAS = T + '/lsj_javitosor_valtozas.tsv'
KELL_FOLT = 'a_tanuk.patch'      # enélkül minden csere `tanu_ismeretlen`
KELL_TANUK = ('PERSEUS_XML', 'LXX_OS')      # a foltnak ezt a két tanúsort kell hozzáadnia


class Allj(Exception):
    pass


def folt_tanusorok_hianya(adat):
    """A foltból hiányzó, kötelező tanúsorok nevei (hozzáadott sor: `+NÉV<TAB>…`); üres foltnál mind."""
    hozzaadott = [s[1:].split(b'\t')[0] for s in adat.split(b'\n') if s.startswith(b'+') and b'\t' in s]
    return [n for n in KELL_TANUK if n.encode('ascii') not in hozzaadott]


def tanusorok_hianya_a_faban(g):
    """`--foltok-fent`: a kötelező tanúsorok közül a `mert_tanuk.tsv`-ben és a `tanuk.tsv`-ben sem álló nevek."""
    van = {s.split('\t')[0] for nev in ('mert_tanuk.tsv', 'tanuk.tsv')
           for s in bajt(g, 'eszkozok/beolvaszto/' + nev).decode('utf-8').split('\n') if '\t' in s}
    return [n for n in KELL_TANUK if n not in van]


def ut(g, rel):
    return os.path.join(g, *rel.split('/'))


def bajt(g, rel):
    with open(ut(g, rel), 'rb') as f:
        return f.read()


def ir_bajt(g, rel, adat):
    os.makedirs(os.path.dirname(ut(g, rel)), exist_ok=True)
    tmp = ut(g, rel) + '.proba.tmp'
    with open(tmp, 'wb') as f:
        f.write(adat)
    os.replace(tmp, ut(g, rel))


def git(g, *argv):
    r = subprocess.run(['git', '-C', g] + list(argv), capture_output=True)
    if r.returncode:
        raise Allj('git %s: %s' % (' '.join(argv), r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout


def futtat(g, *argv):
    """Egy eszköz a `g` fájából; nem nulla kód: Allj. -> a kimenet."""
    r = subprocess.run([sys.executable, '-B', ut(g, argv[0])] + list(argv[1:]), cwd=g, capture_output=True,
                       env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    ki = (r.stdout + r.stderr).decode('utf-8', 'replace')
    print('$ %s\n%s' % (' '.join(argv), ki.rstrip()), flush=True)
    if r.returncode:
        raise Allj('a lépés %d kóddal állt le: %s' % (r.returncode, argv[0]))
    return ki


def beolvaszt(g, nev, lanc):
    """Egy csere-lista a közös beolvasztóval; elutasított sornál a beolvasztó semmit nem ír, és a lépés megáll."""
    ki = futtat(g, 'eszkozok/beolvaszto/beolvaszt.py', 'beolvaszt', '%s/%s' % (T, nev), '--lanc', lanc, '--ir',
                '--gyoker', g)
    if 'elutasított: 0' not in ki:
        raise Allj('%s: elutasított sor' % nev)


def foltok_bemenet(foltok):
    """Az összes folt egy bemenetben. A `git apply` több fájlargumentummal folt-onként ír és ellenőriz (a `--check` nem
    látja, hogy két folt ugyanazt a részt írja, az alkalmazás pedig félig marad); egy bemenetben mind vagy semmi."""
    ki = []
    for p in foltok:
        with open(p, 'rb') as f:
            b = f.read()
        ki.append(b if b.endswith(b'\n') else b + b'\n')
    return b''.join(ki)


def foltok_git(g, foltok, *argv):
    """`git apply` az összefűzött foltokra; -> a lefutott folyamat."""
    return subprocess.run(['git', '-C', g, 'apply'] + list(argv) + ['-'], input=foltok_bemenet(foltok),
                          capture_output=True)


def moduljai(g):
    """A `g` fa eszközei (a foltok után importálandó)."""
    for rel in ('eszkozok', 'eszkozok/beolvaszto', 'eszkozok/minoseg'):
        sys.path.insert(0, ut(g, rel))
    import beolvaszt
    import lsj_forras_javit
    import minoseg
    return beolvaszt, lsj_forras_javit, minoseg


def lista_sorok(B, g, nev, oszlopok=None):
    rel = '%s/%s' % (T, nev)
    return B.tsv_sorok(bajt(g, rel), oszlopok or B.CSERE_OSZLOPOK, nev, zaro=B.CSERE_ZARO)


def fej_alap(g, nev):
    """-> (alap commit, a lista táblái). A sorlistánál a tábla a fejlécben áll, a csere-TSV-nél a `tabla` oszlopban."""
    sorok = bajt(g, '%s/%s' % (T, nev)).decode('utf-8').split('\n')
    mezok = dict(x.split('=', 1) for x in sorok[0].split(' | ')[1:] if '=' in x)
    if not mezok.get('alap'):
        raise Allj('%s: a fejlécben nincs `alap=`' % nev)
    adat = [s for s in sorok if s and not s.startswith('#')]
    i = adat[0].split('\t').index('tabla')
    return mezok['alap'], sorted({s.split('\t')[i] for s in adat[1:]})


def jav_sorok(g):
    """-> (a `lsj_forras_javitas.tsv` sorai '\\n'-nel vágva, {strong: sorindex}, a `modul_hash` oszlop indexe)."""
    sorok = bajt(g, LSJ_JAV).decode('utf-8').split('\n')
    fej_i = next(i for i, s in enumerate(sorok) if s and not s.startswith('#'))
    fej = sorok[fej_i].split('\t')
    index = {s.split('\t')[0]: i for i, s in enumerate(sorok) if i > fej_i and s}
    return sorok, index, fej.index('modul_hash')


def lsj_cellak(g):
    sorok = bajt(g, LSJ).decode('utf-8').split('\n')
    fej = sorok[0].rstrip('\r').split('\t')
    i, j = fej.index('Strong_padded'), fej.index(LSJ_MEZO)
    ki = {}
    for s in sorok[1:]:
        m = s.rstrip('\r').split('\t')
        if len(m) > j:
            ki[m[i]] = m[j]
    return ki


def lsj_strongok(g):
    """(az LSJ-csere Strongjai, a kiürítés Strongjai) a listákból."""
    ki = []
    for nev in ('lsj_csere_irhato.tsv', 'lsj_potszoveg_csere.tsv'):
        adat = [s for s in bajt(g, '%s/%s' % (T, nev)).decode('utf-8').split('\n') if s and not s.startswith('#')]
        i = adat[0].split('\t').index('kulcs')
        ki.append([s.split('\t')[i].partition('=')[2] for s in adat[1:]])
    return ki


def javitosor_valtozas(g):
    """A módosuló javítósorok a mai táblára illesztve: -> (a tábla sorai, {strong: (sorindex, új mezők)}). A mai sor
    sha1-e a lista `regi_sor_hash` mezője kell legyen (sorvég nélkül), különben Allj."""
    if not os.path.exists(ut(g, VALTOZAS)):
        raise Allj('hiányzik: %s' % VALTOZAS)
    adat = [s.rstrip('\r') for s in bajt(g, VALTOZAS).decode('utf-8').split('\n') if s and not s.startswith('#')]
    fej = adat[0].split('\t')
    sorok, index, _h = jav_sorok(g)
    ki = {}
    for s in adat[1:]:
        m = dict(zip(fej, s.split('\t')))
        strong = m['strong']
        if strong not in index or \
                hashlib.sha1(sorok[index[strong]].rstrip('\r').encode('utf-8')).hexdigest() != m['regi_sor_hash']:
            raise Allj('%s: a javítótábla mai sora nem a lista `regi_sor_hash` sora' % strong)
        ki[strong] = (index[strong], [m[o] for o in fej[:-1]])
    return sorok, ki


def valtozas_beir(g):
    sorok, ki = javitosor_valtozas(g)
    for i, mezok in ki.values():
        sorok[i] = '\t'.join(mezok) + ('\r' if sorok[i].endswith('\r') else '')
    ir_bajt(g, LSJ_JAV, '\n'.join(sorok).encode('utf-8'))
    print('lsj_forras_javitas: %d sor cserélve: %s' % (len(ki), ' '.join(sorted(ki))))


def elofeltetelek(g, foltok_fent=False):
    baj = []
    for nev in LISTAK:
        alap, tablak = fej_alap(g, nev)
        for rel in tablak:
            if git(g, 'show', '%s:%s' % (alap, rel)) != bajt(g, rel):
                baj.append('%s: a(z) %s eltér a lista alapjától (%s)' % (nev, rel, alap[:12]))
    # a beolvasztó-naplók és a kiürítés naplójának `alap`-ja a fa HEAD-je: ott az LSJ-tábla a mai legyen
    if git(g, 'show', 'HEAD:' + LSJ) != bajt(g, LSJ):
        baj.append('a(z) %s nem commitolt állapotban áll' % LSJ)
    for rel in UJ_FAJLOK:
        if os.path.exists(ut(g, rel)):
            baj.append('már létezik: %s' % rel)
    sys.path.insert(0, ut(g, 'eszkozok'))
    import lsj_forras_javit as LJ
    sorok, index, h = jav_sorok(g)
    cellak = lsj_cellak(g)
    for strong in sum(lsj_strongok(g), []):
        if strong not in index:
            baj.append('%s: nincs javítósor' % strong)
        elif sorok[index[strong]].split('\t')[h] != LJ.modul_hash(cellak[strong]):
            baj.append('%s: a javítósor `modul_hash` értéke nem a mai celláé' % strong)
    try:
        javitosor_valtozas(g)
    except Allj as e:
        baj.append(str(e))
    try:
        futtat(g, '%s/versmegf_zar.py' % T, '--ellenoriz')
    except Allj as e:
        baj.append(str(e))
    adat = [s for s in bajt(g, VM_JAV).decode('utf-8').split('\n') if s and not s.startswith('#')]
    if len(adat) - 1 != VM_DB:
        baj.append('%s: %d adatsor a várt %d helyett' % (VM_JAV, len(adat) - 1, VM_DB))
    foltok = [] if foltok_fent else sorted(glob.glob(os.path.join(glob.escape(ut(g, T + '/folt')), '*.patch')))
    if foltok_fent:
        hiany = tanusorok_hianya_a_faban(g)
        if hiany:
            baj.append('--foltok-fent: a beolvasztó tanútábláiban nem áll: %s' % ', '.join(hiany))
    elif not os.path.exists(ut(g, '%s/folt/%s' % (T, KELL_FOLT))):
        baj.append('hiányzó folt: %s/folt/%s (nélküle minden csere `tanu_ismeretlen`)' % (T, KELL_FOLT))
    else:
        hiany = folt_tanusorok_hianya(bajt(g, '%s/folt/%s' % (T, KELL_FOLT)))
        if hiany:
            baj.append('a %s/folt/%s nem adja hozzá a tanúsort: %s' % (T, KELL_FOLT, ', '.join(hiany)))
    if foltok_fent:
        pass
    elif not foltok:
        baj.append('nincs folt: %s/folt/' % T)
    else:
        r = foltok_git(g, foltok, '--check')
        if r.returncode:
            baj.append('a foltok nem alkalmazhatók: %s' % r.stderr.decode('utf-8', 'replace').strip())
    if baj:
        raise Allj('eltérő alap, semmi nem íródott:\n  ' + '\n  '.join(baj))
    return foltok


def kiurit(B, g, alap):
    """A kiürítések: cellánként visszavonható sor a közös naplóalakban (`fajta=sajat_sornaplo`)."""
    lanc = 'lsj_uritett'
    t = B.Tablak(g).tabla(LSJ)
    sorok = []
    for n, r in enumerate(lista_sorok(B, g, 'lsj_potszoveg_csere.tsv'), 1):
        i = t.keres(r['kulcs'])
        cella = t.cella(i, LSJ_MEZO)
        if (r['tabla'], r['mezo'], r['uj'], r['ok']) != (LSJ, LSJ_MEZO, '', 'lsj_potszoveg_torles') or \
                cella != r['regi'] or B.cella_hash(cella) != r['cella_hash']:
            raise Allj('%s: a kiürítő sor elavult vagy nem kiürítés' % r['kulcs'])
        t.ir(i, LSJ_MEZO, '')
        sorok.append(dict({o: r[o] for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'tanuk', 'indok',
                                             'proveniencia')},
                          azon=B.azonosito(lanc, n), lanc=lanc, fajta='csere', pozicio='0', vonatkozik=''))
    fej = '%s | lanc=%s | alap=%s | fogyasztó nem olvassa | fajta=%s | orzo=eszkozok/teszt_sornaplok.py\n%s\n' % (
        B.NAPLO_CIM, lanc, alap, B.SAJAT_SORNAPLO, '\t'.join(B.NAPLO_OSZLOPOK))
    naplo = B.Naplo.ertelmez(fej.encode('utf-8'), lanc).bovitve(sorok)
    ir_bajt(g, LSJ, t.bajtok())
    ir_bajt(g, 'naplok/BEOLVASZTAS/%s/naplo.tsv' % lanc, naplo.bajtok)
    print('LSJ-kiürítés: %d cella, elutasított: 0' % len(sorok))


def modul_hashek(LJ, g, strongok):
    sorok, index, h = jav_sorok(g)
    cellak = lsj_cellak(g)
    for strong in strongok:
        m = sorok[index[strong]].split('\t')
        m[h] = LJ.modul_hash(cellak[strong])
        sorok[index[strong]] = '\t'.join(m)
    ir_bajt(g, LSJ_JAV, '\n'.join(sorok).encode('utf-8'))
    print('lsj_forras_javitas: %d sor új `modul_hash` értékkel' % len(strongok))


def kieg(M, g, lanc, rel, regi, uj, csak=None):
    """A lánc `kieg.tsv`-je: a tábla megváltozott kulcsai a minőségőr kulcsképzésével."""
    r_ls, u_ls = M.sorok(regi), M.sorok(uj)
    k = M.kulcsolo(M.kulcsoszlopok(rel, r_ls, u_ls))

    def csoport(ls):
        d = {}
        for s in ls[1:]:
            if s:
                d.setdefault(k(s), []).append(s)
        return d
    rc, uc = csoport(r_ls), csoport(u_ls)
    kulcsok = [x for x in list(rc) + [x for x in uc if x not in rc] if rc.get(x) != uc.get(x)]
    if csak is not None:
        kulcsok = [x for x in kulcsok if x in csak]
    if not kulcsok:
        raise Allj('%s: nincs változás a(z) %s táblában' % (lanc, rel))
    fajl = 'naplok/BEOLVASZTAS/%s/kieg.tsv' % lanc
    elo = bajt(g, fajl) if os.path.exists(ut(g, fajl)) else b'fajl\tkulcs\n'
    ir_bajt(g, fajl, elo + ''.join('%s\t%s\n' % (rel, x) for x in kulcsok).encode('utf-8'))
    print('%s/kieg.tsv: %s, %d kulcs' % (lanc, rel, len(kulcsok)))


def elotag_javitas(g, strongok):
    """KI23.3: a javítótábla `szoveg` és `indoklas` mezőjében ugyanaz az előtag- vagy szóköz-javítás, ami a csere-listában
    áll (különben a javítótábla a beírt cella helyére a hibás szöveget tenné vissza)."""
    import lsj_elotag as EL
    sorok, index, _h = jav_sorok(g)
    fej = next(s for s in sorok if s and not s.startswith('#')).split('\t')
    i, j = fej.index('szoveg'), fej.index('indoklas')
    erintett = sorted(set(EL.javitasok()) & set(strongok))
    for strong in erintett:
        m = sorok[index[strong]].split('\t')
        m[i], m[j] = EL.javit(strong, m[i]), EL.indoklas(strong, m[j])
        sorok[index[strong]] = '\t'.join(m)
    ir_bajt(g, LSJ_JAV, '\n'.join(sorok).encode('utf-8'))
    print('lsj_forras_javitas: előtag vagy szóköz javítva %d sorban: %s' % (len(erintett), ' '.join(erintett)))


def jav_cella_egyezes(g, strongok):
    """A beírt cella a javítótábla szövege (jelzéssel): a `sqlite_epit` az `lsj` tábla építésekor ezt teszi a helyére."""
    sorok, index, _h = jav_sorok(g)
    fej = next(s for s in sorok if s and not s.startswith('#')).split('\t')
    i, j = fej.index('szoveg'), fej.index('jelzes')
    cellak = lsj_cellak(g)
    elter = []
    for strong in strongok:
        m = sorok[index[strong]].split('\t')
        if (m[j] + ' ' if m[j] else '') + m[i] != cellak[strong]:
            elter.append(strong)
    if elter:
        raise Allj('a javítótábla szövege eltér a beírt cellától: %d Strong: %s' % (len(elter), ' '.join(elter[:20])))
    print('javítótábla = beírt cella: %d/%d' % (len(strongok), len(strongok)))


def beir(g, foltok):
    if foltok:
        r = foltok_git(g, foltok)
        if r.returncode:
            raise Allj('a foltok nem alkalmazhatók: %s' % r.stderr.decode('utf-8', 'replace').strip())
    print('foltok: %s' % (', '.join(os.path.basename(p) for p in foltok) or 'már a fában (--foltok-fent)'))
    B, LJ, M = moduljai(g)
    beolvaszt(g, 'lsj_csere_irhato.tsv', 'lsj')
    csere_s, urit_s = lsj_strongok(g)
    # `alap` = HEAD (mint a beolvasztónál): a négy szám a régi állapotot ezen a fán méri, ehhez kell az olvasó kódja is
    if urit_s:
        kiurit(B, g, git(g, 'rev-parse', 'HEAD').decode('ascii').strip())
    else:       # üres lista: a lánc kimarad, napló nem készül; a kiürült cellát az őr (`teszt_sornaplok.py`) napló nélkül is bukásnak veszi
        print('LSJ-kiürítés: 0 cella, elutasított: 0 (üres lista, a lánc kimarad)')

    regi_jav = bajt(g, LSJ_JAV)
    valtozas_beir(g)
    modul_hashek(LJ, g, csere_s + urit_s)
    elotag_javitas(g, csere_s)
    uj_jav = bajt(g, LSJ_JAV)
    kieg(M, g, 'lsj', LSJ_JAV, regi_jav, uj_jav, csak=set(csere_s))
    if urit_s:
        kieg(M, g, 'lsj_uritett', LSJ_JAV, regi_jav, uj_jav, csak=set(urit_s))

    beolvaszt(g, 'lxx_csere_irhato.tsv', 'lxx')
    regi = bajt(g, HID)
    futtat(g, '%s/sornaplo.py' % T, 'alkalmaz', '%s/hid_sorlista.tsv' % T, 'naplok/BEOLVASZTAS/lxx_hid/naplo.tsv',
           '--ir', '--gyoker', g)
    kieg(M, g, 'lxx_hid', HID, regi, bajt(g, HID))

    regi = bajt(g, VM_JAV)
    sorok = regi.decode('utf-8').split('\n')
    fej_i = next(i for i, s in enumerate(sorok) if s and not s.startswith('#'))
    ir_bajt(g, VM_JAV, ('\n'.join(sorok[:fej_i + 1]) + '\n').encode('utf-8'))
    print('versmegf javítótábla: %d adatsor törölve (a fejléc és a megjegyzések maradtak)'
          % sum(1 for s in sorok[fej_i + 1:] if s))
    kieg(M, g, 'versmegf_javitas', VM_JAV, regi, bajt(g, VM_JAV))

    regi = bajt(g, KH)
    futtat(g, '%s/sornaplo.py' % T, 'alkalmaz', '%s/kh_sorlista.tsv' % T, 'naplok/BEOLVASZTAS/karoli_kh/naplo.tsv',
           '--ir', '--gyoker', g)
    kieg(M, g, 'karoli_kh', KH, regi, bajt(g, KH))


def ellenoriz(g):
    naplok = ['naplok/BEOLVASZTAS/%s/naplo.tsv' % n for n in NAPLOK if n != 'lsj_uritett' or lsj_strongok(g)[1]]
    for n in naplok:
        futtat(g, 'eszkozok/beolvaszto/beolvaszt.py', 'utomeres', n, '--archivum-nelkul', '--gyoker', g)
    jav_cella_egyezes(g, lsj_strongok(g)[0])
    futtat(g, '%s/versmegf_zar.py' % T, '--ellenoriz')
    futtat(g, 'eszkozok/lsj_forras_javit.py', '--ellenoriz')
    futtat(g, 'eszkozok/teszt_sornaplok.py')


def valtozasok(g):
    """-> (a fa módosított követett fájljai, a nem követett (új) fájljai), a `.gitignore` szerintiek nélkül."""
    modositott, uj = [], []
    for x in git(g, 'status', '--porcelain', '-uall', '-z', '--no-renames').decode('utf-8').split('\0'):
        if x:
            (uj if x.startswith('??') else modositott).append(x[3:])
    return modositott, uj


def felig_irt(g):
    """A megállt beírás után: mi változott, és mivel állítható vissza (a futás tiszta fáról indult)."""
    try:
        modositott, uj = valtozasok(g)
    except (Allj, OSError) as e:
        print('FIGYELEM: A FA FÉLIG ÍRT LEHET, és az állapota nem olvasható (%s): git -C "%s" status' % (e, g),
              file=sys.stderr)
        return
    if not modositott and not uj:
        print('a fa nem változott (a megállás az első írás előtt történt)', file=sys.stderr)
        return
    print('\n!!! FIGYELEM: A FA FÉLIG ÍRT — a beírás nem zárult le (%d módosított, %d új fájl). NE COMMITOLD.\n'
          'Visszaállítás:' % (len(modositott), len(uj)), file=sys.stderr)
    if modositott:
        print('  git -C "%s" checkout -- %s' % (g, ' '.join(modositott)), file=sys.stderr)
    if uj:
        print('  git -C "%s" clean -f -- %s' % (g, ' '.join(uj)), file=sys.stderr, flush=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', default=ROOT)
    ap.add_argument('--ir', action='store_true', help='beírás (nélküle csak az előfeltételek)')
    ap.add_argument('--foltok-fent', action='store_true', help='a foltok már a fában állnak; az alkalmazásuk kimarad')
    a = ap.parse_args(argv)
    g = os.path.abspath(a.gyoker)
    irasban = False
    try:
        foltok = elofeltetelek(g, a.foltok_fent)
        print('előfeltételek rendben (%d folt)' % len(foltok))
        if not a.ir:
            print('próba: semmi nem íródott (--ir)')
            return 0
        modositott, uj = valtozasok(g)
        if modositott or uj:
            raise Allj('beírni csak tiszta (commitolt) fán lehet, semmi nem íródott: %s' % ', '.join((modositott + uj)[:10]))
        irasban = True
        beir(g, foltok)
        ellenoriz(g)
    except BaseException as e:          # a megszakítás és a váratlan kivétel is hagyhat félig írt fát
        if isinstance(e, Allj):
            print('ÁLLJ: %s' % e, file=sys.stderr)
        else:
            traceback.print_exc()
        if irasban:
            felig_irt(g)
        return 1
    print('KÉSZ: a beírás és a gépi ellenőrzés rendben')
    return 0


if __name__ == '__main__':
    sys.exit(main())
