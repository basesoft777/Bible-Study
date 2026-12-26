#!/usr/bin/env python
"""A minőségőr (minoseg.py) tesztje: próbarepó ideiglenes mappában, minden mércére jó és rossz eset. Az élő adattáblákat nem
olvassa. A `--valodi` kapcsoló a végén a valódi repón is lefuttatja az őrt: adatváltozás nélkül a HEAD ellen 0.

Hívás: python eszkozok/minoseg/teszt_minoseg.py [--valodi]
"""
import io
import os
import re
import subprocess
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)

import minoseg  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

HIBAK = []

BDB = 'adat/bdb_szakaszok.tsv'
BVT = 'adat/bdb_vers_jelentes.tsv'
ALAP = {
    BDB: '# GENERÁLT: x\nstrong\tsorszam\tszoveg\tproveniencia\n'
         'H0001\t1\tאבג דהו szöveg\tscope=H0001 | ts=2026-01-01\nH0002\t1\tאבג\tscope=H0002 | ts=2026-01-01\n',
    BVT: 'strong\tsorszam\tkaroli_vers\tszurt\nH0001\t1\t1Móz 1:1\t0\nH0002\t1\t1Móz 1:2\t0\n',
    'adat/thayer_szakaszok.tsv': 'strong\tsorszam\tszoveg\nG0001\t1\tλόγος\n',
    'adat/thayer_vers_jelentes.tsv': 'strong\tsorszam\tkaroli_vers\nG0001\t1\tMt 1:1\n',
    'adat/hibaokok.tsv': 'ok\tallapot\nA\tnyitott\n',
    'konkordancia/TAHOT_kivonat.tsv': 'Igehely\tStrong-szám\n1Móz 1:1\tH0001\n1Móz 1:2\tH0002\n',
    'konkordancia/TAGNT_kivonat.tsv': 'Igehely\tStrong-szám\tRagozott alak\tSzótő\nMt 1:1\tG0001\tλόγος\tλόγος\n',
    'konkordancia/Macula_heber_Genezis.tsv': 'xml_id\tref\tszo\tlemma\no11\tGEN 1:1!1\tאבג\tאבג\n'
                                            'o21\tGEN 1:1!2\tדהו\tדהו\n',
}


def ir(gy, ut, szoveg):
    t = os.path.join(gy, ut)
    os.makedirs(os.path.dirname(t), exist_ok=True)
    with io.open(t, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


def git(gy, *a):
    subprocess.run(['git', '-C', gy, '-c', 'user.name=t', '-c', 'user.email=t@t'] + list(a), check=True,
                   capture_output=True)


def repo(tmp, nev):
    gy = os.path.join(tmp, nev)
    for ut, sz in ALAP.items():
        ir(gy, ut, sz)
    git(gy, 'init', '-q')
    git(gy, 'add', '.')
    git(gy, 'commit', '-qm', 'alap')
    return gy


def fut(gy, *argv):
    ki = io.StringIO()
    with redirect_stdout(ki), redirect_stderr(ki):
        try:
            kod = minoseg.main(list(argv) + ['--gyoker', gy])
        except SystemExit as e:  # argparse
            kod = e.code
    return kod, ki.getvalue()


def var(nev, felt, reszlet=''):
    print('%s %s' % ('OK  ' if felt else 'HIBA', nev))
    if not felt:
        HIBAK.append(nev)
        print(reszlet)


def csere(gy, ut, mit, mire):
    ir(gy, ut, ALAP[ut].replace(mit, mire, 1))


def naplo(gy, *sorai, lanc='proba'):
    """Naplósorok: fajl, kulcs, indok, elveszett_vers, iro (üres `iro` helyett „iro1”, „-” = valóban üres)."""
    ki = []
    for s in sorai:
        m = (s.split('\t') + [''] * 5)[:5]
        m[4] = '' if m[4] == '-' else (m[4] or 'iro1')
        ki.append('\t'.join(m))
    ir(gy, 'naplok/BEOLVASZTAS/%s/n.tsv' % lanc, 'fajl\tkulcs\tindok\telveszett_vers\tiro\n' + ''.join(s + '\n' for s in ki))


def itel(gy, itelet='jo', itelo='ellenor', lanc='proba'):
    ut = minoseg.minta_ut(gy, lanc)
    with io.open(ut, encoding='utf-8') as f:
        ls = f.read().split('\n')
    for i in range(1, len(ls)):
        if ls[i]:
            m = ls[i].split('\t')
            m[4], m[5] = itelet, itelo
            ls[i] = '\t'.join(m)
    ir(gy, 'naplok/MINOSEG_meres/vak_%s.tsv' % lanc, '\n'.join(ls))


def sima_lanc(gy, lanc='proba'):
    """minta + jó ítélet + ellenoriz a láncra."""
    ut = minoseg.minta_ut(gy, lanc)
    if os.path.exists(ut):
        os.remove(ut)
    fut(gy, 'minta', '--lanc', lanc)
    if os.path.exists(ut):
        itel(gy, lanc=lanc)
    return fut(gy, 'ellenoriz', '--lanc', lanc)


def valt(gy, ut, sz):
    ir(gy, ut, sz)


def uj_repo(tmp, nev, extra=None):
    """Próbarepó rögzített alappal; `extra` = további (vagy felülírt) fájlok az alapban."""
    gy = repo(tmp, nev)
    for ut, sz in (extra or {}).items():
        ir(gy, ut, sz)
    if extra:
        git(gy, 'add', '.')
        git(gy, 'commit', '-qm', 'extra')
    fut(gy, 'rogzit')
    return gy


def maculai(*szavak):
    """Próba-Macula: (vers, szó) párokból, soronként egy szó."""
    return 'xml_id\tref\tszo\tlemma\n' + ''.join('o%d1\tGEN %s!%d\t%s\t%s\n' % (i, v, i, w, w)
                                                for i, (v, w) in enumerate(szavak, 1))


def parok(ki):
    """A `rogzit` által kiírt pontos `--elfogad` értékek."""
    return list(dict.fromkeys(re.findall(r'--elfogad "([^"]+=[^"]+)"', ki)))


def elfogad(*ertekek, indok='ok'):
    return [x for e in ertekek for x in ('--elfogad', e)] + ['--indok', indok]


def rogzit_kiirtakkal(gy, indok):
    """Első futás: a kiírt párok; második: ugyanazokkal. (párok, kód, kimenet)"""
    p = parok(fut(gy, 'rogzit')[1])
    return ([x.split('=')[0] for x in p],) + fut(gy, 'rogzit', *elfogad(*p, indok=indok))


def alapfajl(gy):
    with io.open(os.path.join(gy, minoseg.ALAP_UT), encoding='utf-8') as f:
        return f.read()


def elfogadas(tmp):
    """A `rogzit` elfogadása lánchoz és mérőhöz kötött: a meg nem nevezett bukás megállít, az alap nem változik."""
    th = 'adat/thayer_szakaszok.tsv'
    fej = 'strong\tsorszam\tszoveg\n'
    regi_th = fej + 'G0001\t1\tλόγος\nG0002\t1\tλόγος\n'
    uj_th = fej + 'G0001\t1\tλόγος ξξξ\nG0002\t1\tλόγος\n'

    def proba(nev, mintas=('thayer',), masodik=None, thayer='thayer'):
        """A `thayer` lánc rontja a görög arányt; a `listak` lánc a BDB-t írja (vagy `masodik` a Thayer-táblát)."""
        gy = uj_repo(tmp, nev, {th: regi_th})
        valt(gy, th, uj_th if masodik is None else uj_th.replace('G0002\t1\tλόγος', 'G0002\t1\tλόγος.'))
        naplo(gy, th + '\tG0001', lanc=thayer)
        if masodik is None:
            csere(gy, BDB, 'szöveg', 'uj')
            naplo(gy, BDB + '\tH0001', lanc='listak')
        else:
            naplo(gy, th + '\tG0002', lanc=masodik)
        for lanc in mintas:
            fut(gy, 'minta', '--lanc', lanc)
            itel(gy, lanc=lanc)
        commit(gy)
        return gy

    def commit(gy):
        git(gy, 'add', '.')
        git(gy, 'commit', '-qm', 'lancok')

    def megall(nev, gy, argv, *kell):
        elotte = alapfajl(gy)
        kod, ki = fut(gy, 'rogzit', *argv)
        var(nev, kod != 0 and alapfajl(gy) == elotte and all(k in ki for k in kell), '%d %s' % (kod, ki))

    m3 = 'thayer:M3=2/3'
    jo = elfogad(m3, indok='15 beszúrás')

    gy = proba('e1')
    megall('E1 (a): az idegen lánc M4-bukása megmarad', gy, jo, 'listak:M4', 'nem rögzíthető')
    gy = proba('e2', mintas=('listak',))
    megall('E2 (b): a meg nem nevezett mérő (thayer:M4) megmarad', gy, jo, 'thayer:M4', 'nem rögzíthető')

    gy = proba('e3', mintas=('thayer', 'listak'))
    megall('E3 (c): indok nélkül megáll', gy, ('--elfogad', m3), '--indok')
    megall('E3 (c): üres indokkal megáll', gy, elfogad(m3, indok='  '), '--indok')
    megall('E3: a régi alak megáll, és kiírja a helyeset', gy, ('--elfogad', '15 beszúrás'), '--elfogad LÁNC:Mx', '--indok')
    megall('E3: a régi alak `--indok` mellett sem megy', gy, elfogad('minden'), '--elfogad LÁNC:Mx')
    megall('E3: `--indok` elfogadás nélkül megáll', gy, ('--indok', 'x'), '--elfogad')
    megall('E3: nem bukó mérő megnevezése megáll', gy, elfogad(m3, 'listak:M3=1/1'), 'listak:M3', 'nem bukik')
    megall('V1: érték nélkül megáll, és kiírja a pontos parancsot', gy, elfogad('thayer:M3'), '--elfogad "thayer:M3=2/3"')
    megall('V2: eltérő értéknél megáll', gy, elfogad('thayer:M3=1/3'), 'eltérő érték', '2/3', '1/3')

    kod, ki = fut(gy, 'rogzit', *jo)
    sorai = [s for s in alapfajl(gy).split('\n') if s.startswith('elfogadott_elteres')]
    var('E4 (d): a jó hívás rögzít, csak a megnevezettet írja be; indok, nap, lánc, mérő, érték visszakereshető',
        kod == 0 and len(sorai) == 1 and sorai[0].startswith('elfogadott_elteres thayer:M3\t') and '15 beszúrás' in sorai[0]
        and 'érték: 2/3' in sorai[0] and 'görög (Thayer)' in sorai[0] and 'ts=20' in sorai[0], ki + repr(sorai))
    kod, ki = fut(gy, 'rogzit')
    var('E4: a korábbi elfogadás az újrarögzítés után is az alapfájlban van',
        kod == 0 and sorai and sorai[0] in alapfajl(gy), ki + alapfajl(gy))

    gy = proba('e5', mintas=('thayer', 'listak'), masodik='listak')
    megall('E5: közös táblánál az egyik lánc megnevezése nem elég', gy, jo, 'listak:M3', 'nem rögzíthető')
    kod, ki = fut(gy, 'rogzit', *elfogad(m3, 'listak:M3=2/3'))
    var('E5: mindkettő megnevezve rögzít', kod == 0, ki)

    # elavult vak minta: a lánc a megítélt minta után még ír
    gy = proba('m1', mintas=('thayer', 'listak'))
    valt(gy, th, uj_th.replace('G0002\t1\tλόγος', 'G0002\t1\tλόγος.'))
    naplo(gy, th + '\tG0001', th + '\tG0002', lanc='thayer')
    commit(gy)
    megall('M1: az elavult vak minta megnevezés nélkül nem megy át', gy, (), 'thayer:M4', 'nem a mai változásokra')
    megall('M1: a `thayer:M3` mellett sem', gy, jo, 'thayer:M4', 'nem rögzíthető')

    # érték: ugyanaz a parancs rosszabb adatra nem érvényes
    gy = proba('m2', mintas=('listak',))
    regiek = elfogad(*parok(fut(gy, 'rogzit')[1]))
    valt(gy, th, uj_th.replace('G0002\t1\tλόγος', 'G0002\t1\tξξξ'))
    naplo(gy, th + '\tG0001', th + '\tG0002', lanc='thayer')
    commit(gy)
    megall('V3: a korábban kiírt parancs a romlott adaton megáll', gy, regiek, 'eltérő érték', 'thayer:M3', 'thayer:M4')

    # M2 táblánként
    gy = uj_repo(tmp, 't1')
    csere(gy, BDB, 'szöveg', 'uj')
    csere(gy, 'adat/thayer_szakaszok.tsv', 'G0001\t1\t', 'G0001\t2\t')
    commit(gy)
    megall('T1: a táblát nem nevező `lancon_kivul:M2` megáll', gy, elfogad('lancon_kivul:M2'), 'lancon_kivul:M2:')
    p = parok(fut(gy, 'rogzit')[1])
    bdb = [x for x in p if x.startswith('lancon_kivul:M2:' + BDB + '=')]
    var('T2: táblánként külön pár', len(p) == 2 and len(bdb) == 1, p)
    megall('T3: az egyik tábla megnevezése a másikat nem fedi', gy, elfogad(*bdb),
           'lancon_kivul:M2:adat/thayer_szakaszok.tsv', 'nem rögzíthető')
    csere(gy, BDB, 'szöveg', 'más')
    csere(gy, 'adat/thayer_szakaszok.tsv', 'G0001\t1\t', 'G0001\t2\t')
    commit(gy)
    megall('T4: ugyanannyi, de más változás: eltérő érték', gy, elfogad(*p), 'eltérő érték')

    # a rögzítés megkerülő útjai
    gy = proba('k1', mintas=('thayer', 'listak'))
    megall('K1: `rogzit --naplo` megáll', gy, jo + ['--naplo', 'nincs'], '--naplo')
    ir(gy, 'naplok/BEOLVASZTAS/uj/n.tsv', 'fajl\tkulcs\n%s\tH0002\n' % BDB)
    megall('K2: nem commitolt napló mellett megáll', gy, jo, 'nem commitolt napló')
    gy = proba('k3', mintas=('thayer', 'listak'))
    os.remove(os.path.join(gy, minoseg.ALAP_UT))
    kod, ki = fut(gy, 'rogzit')
    var('K3: törölt alapfájlnál nem rögzít összevetés nélkül', kod != 0 and not os.path.exists(
        os.path.join(gy, minoseg.ALAP_UT)), ki)

    # szóközös láncnév
    gy = proba('n1', mintas=('listak',), thayer='thayer 2')
    nevek, kod, ki = rogzit_kiirtakkal(gy, 'ok')
    var('N1: szóközös láncnév elfogadható', kod == 0 and 'thayer 2:M4' in nevek, '%s %s' % (nevek, ki))

    # naplózott fejlécváltozás M1-bukása a napló láncáé
    gy = uj_repo(tmp, 'f1')
    valt(gy, BVT, ALAP[BVT].replace('karoli_vers', 'mas_oszlop'))
    naplo(gy, BVT + '\t#fejlec')
    commit(gy)
    megall('F1: a `#fejlec` M1-bukása a naplózó láncé', gy, (), 'proba:M1')


def egesz_szo(tmp):
    """A kapitány példája: H7451 „רעה מַעֲשֵׂה” az 1Móz 40:17 „פַּרְעֹה מַעֲשֵׂה” szavaira részszóként egyezne."""
    fej = 'strong\tsorszam\tszoveg\n'
    m = maculai(('40:17', 'פַּרְעֹה'), ('40:17', 'מַעֲשֵׂה'), ('40:18', 'אבג'))

    def proba(nev, regi, uj):
        gy = uj_repo(tmp, nev, {BDB: fej + 'H7451\t1\t%s\n' % regi, 'konkordancia/Macula_heber_Genezis.tsv': m})
        valt(gy, BDB, fej + 'H7451\t1\t%s\n' % uj)
        naplo(gy, BDB + '\tH7451')
        return fut(gy, 'ellenoriz', '--lanc', 'proba')[1]

    ki = proba('w1', 'מַעֲשֵׂה רעה', 'רעה מַעֲשֵׂה')
    var('W1: részszó (רעה a פַּרְעֹה-ban) nem igazol', 'M5 szórend: HIBA' in ki, ki)
    ki = proba('w2', 'מַעֲשֵׂה פַּרְעֹה', 'פַּרְעֹה מַעֲשֵׂה')
    var('W2: egész szavak igazolnak', 'M5 szórend: OK' in ki and 'szórendcsere-sor: 1' in ki, ki)
    # U+FB2B (előkomponált szin): a szó nem eshet ketté, a csere ugyanúgy látszik és igazolható
    elo = 'מַעֲ\ufb2bֵה'
    ki = proba('w3', elo + ' פַּרְעֹה', 'פַּרְעֹה ' + elo)
    var('W3: előkomponált betű nem vágja ketté a szót', 'M5 szórend: OK' in ki and 'szórendcsere-sor: 1' in ki, ki)
    ki = proba('w4', 'אבג מַעֲשֵׂה', 'מַעֲשֵׂה אבג')
    var('W4: vershatáron átnyúló pár nem igazol', 'M5 szórend: HIBA' in ki, ki)


def ellenori_leletek(tmp):
    """A független ellenőri kör 9 lelete (241 KI22.14, D46 4.): mindegyikre a hibás eset."""
    fej = 'strong\tsorszam\tszoveg\n'
    macula = maculai(('1:1', 'אבג'), ('1:1', 'דהו'), ('1:1', 'קרש'))

    # 1: szórendcsere akkor is, ha a sorban más héber szó is változik
    gy = uj_repo(tmp, 'l1', {BDB: fej + 'H0001\t1\tדהו קרש\n', 'konkordancia/Macula_heber_Genezis.tsv': macula})
    valt(gy, BDB, fej + 'H0001\t1\tקרש דהו . אבג\n')
    naplo(gy, BDB + '\tH0001')
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('L1: M5 a kísérő szóváltozás mellett is', 'M5 szórend: HIBA' in ki and 'szórendcsere-sor: 1' in ki, ki)

    # 2: a fordított rendet is igazoló Macula: nem dönthető, kötelezően a mintában
    ket = maculai(('1:1', 'דהו'), ('1:1', 'קרש'), ('1:1', 'דהו'))
    sok = ''.join('H%04d\t1\tszöveg\n' % i for i in range(2, 600))
    gy = uj_repo(tmp, 'l2', {BDB: fej + 'H0001\t1\tדהו קרש\n' + sok, 'konkordancia/Macula_heber_Genezis.tsv': ket})
    valt(gy, BDB, fej + 'H0001\t1\tקרש דהו\n' + sok.replace('szöveg', 'uj'))
    naplo(gy, BDB + '\tH0001', *[BDB + '\tH%04d' % i for i in range(2, 600)])
    kod, ki = sima_lanc(gy)
    with io.open(minoseg.minta_ut(gy, 'proba'), encoding='utf-8') as f:
        minta = f.read()
    var('L2: nem dönthető szórend a mintában', kod == 0 and 'nem dönthető: 1' in ki and '\tH0001|1\t' in minta, ki)

    # 3: M1 hivatkozásszámot mér
    vt = 'strong\tsorszam\tkaroli_vers\tszurt\nH0001\t1\t1Móz 1:1\t0\nH0001\t2\t1Móz 1:1\t0\n'
    gy = uj_repo(tmp, 'l3', {BVT: vt})
    valt(gy, BVT, vt.replace('2\t1Móz 1:1', '2\tMal 4:6'))
    naplo(gy, BVT + '\tH0001')
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('L3: a második idézés elvesztése is HIBA', 'M1 igazolt hely: HIBA' in ki and '2 -> 1' in ki, ki)

    # 4: a minta után beírt változás
    sorai = ''.join('H%04d\t1\tszöveg\n' % i for i in range(1, 201))
    gy = uj_repo(tmp, 'l4', {BDB: fej + sorai})
    valt(gy, BDB, fej + sorai.replace('szöveg', 'uj', 100))
    naplo(gy, *[BDB + '\tH%04d' % i for i in range(1, 201)])
    kod, ki = sima_lanc(gy)
    var('L4: ítélt minta rendben', kod == 0, ki)
    valt(gy, BDB, fej + sorai.replace('szöveg', 'uj', 100).replace('szöveg', 'ELRONTVA'))
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('L4: utána beírt változás elavítja a mintát', kod == 1 and 'nem a mai változásokra' in ki, ki)

    # 5: a második lánc mintája csak a saját soraiból; az első lánc írója ítélhet rajta
    gy = uj_repo(tmp, 'l5', {BDB: fej + sorai})
    elso = sorai.replace('szöveg', 'egy', 190)
    valt(gy, BDB, fej + elso)
    naplo(gy, *[BDB + '\tH%04d' % i for i in range(1, 191)], lanc='egy')
    kod, ki = sima_lanc(gy, 'egy')
    valt(gy, BDB, fej + elso.replace('szöveg', 'ketto'))
    naplo(gy, *['%s\tH%04d\t\t\tiro2' % (BDB, i) for i in range(191, 201)], lanc='ketto')
    fut(gy, 'minta', '--lanc', 'ketto')
    itel(gy, itelo='iro1', lanc='ketto')
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'ketto')
    with io.open(minoseg.minta_ut(gy, 'ketto'), encoding='utf-8') as f:
        n = len([s for s in f.read().split('\n')[1:] if s])
    var('L5: a 2. lánc mintája a saját 10 sora', kod == 0 and n == 10, '%d %s' % (n, ki))
    os.remove(minoseg.minta_ut(gy, 'egy'))
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'ketto')
    var('L5: a korábbi lánc hiányzó mintája HIBA', kod == 1, ki)

    # 6: `iro` nélkül az ítélő függetlensége nem ellenőrizhető
    gy = uj_repo(tmp, 'l6')
    csere(gy, BDB, 'szöveg', 'uj')
    naplo(gy, BDB + '\tH0001\t\t\t-')
    kod, ki = sima_lanc(gy)
    var('L6: üres `iro` HIBA', kod == 1 and 'nincs `iro`' in ki, ki)
    os.remove(minoseg.minta_ut(gy, 'proba'))
    fut(gy, 'minta', '--lanc', 'proba', '--iro', 'gazda')
    itel(gy, itelo='Gazda')
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('L6: a `--iro` író sem ítélhet', kod == 1 and 'maga az író' in ki, ki)
    itel(gy)
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('L6: `minta --iro` pótolja a naplót', kod == 0, ki)

    # 7: a `szotar`-ral kezdődő tábla: pontos kulcs elfogadva, `BDB` egymagában nem fed
    hu = 'adat/szotar_hu_javitas.tsv'
    hsz = 'szotar\tstrong\tkulcs\thibas_alak\tertek\nBDB\tH0001\tk\ta\t1\nBDB\tH0002\tk\ta\t1\n'
    gy = uj_repo(tmp, 'l7', {hu: hsz})
    valt(gy, hu, hsz.replace('a\t1', 'a\t2'))
    naplo(gy, hu + '\tBDB')
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('L7: `BDB` kulcs nem fed', 'M2 bájtazonosság: HIBA' in ki, ki)
    naplo(gy, hu + '\tBDB|H0001|k|a', hu + '\tBDB|H0002')
    kod, ki = sima_lanc(gy)
    var('L7: pontos és `szotar|strong` kulcs elfogadva', kod == 0, ki)
    valt(gy, hu, hsz.replace('a\t1', 'a\t2') + 'BDB\tH0001\tk\ta\t3\n')
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('L7: nem egyedi megváltozott kulcs HIBA', 'nem egyedi' in ki, ki)

    # 8: láncon kívüli adatfájlok nem állítanak meg; a `rogzit` nem nyeli el a romlást
    gy = uj_repo(tmp, 'l8', {'adat/SEMA.md': 'a\n', 'adat/terv_taskok.tsv': 'a\tb\n1\t2\n'})
    valt(gy, 'adat/SEMA.md', 'b\n')
    valt(gy, 'adat/terv_taskok.tsv', 'a\tb\n1\t3\n')
    kod, ki = fut(gy, 'ellenoriz')
    var('L8: SEMA.md és tervtábla nem állít meg', kod == 0 and 'nem mért' in ki, ki)
    csere(gy, BDB, 'szöveg', 'ELRONTVA')
    git(gy, 'add', '.')
    git(gy, 'commit', '-qm', 'romlas')
    kod, ki = fut(gy, 'rogzit')
    var('L8: a rogzit megtagadja a romlott adatot (1)', kod == 1 and 'naplón kívüli' in ki, ki)
    nevek, kod, ki = rogzit_kiirtakkal(gy, 'független javítás a mainen')
    var('L8: megnevezve, indokkal rögzíthető', nevek == ['lancon_kivul:M2:' + BDB] and kod == 0
        and 'független javítás a mainen' in ki, '%s %s' % (nevek, ki))

    # 9: fejlécváltozás és táblatörlés naplózható
    gy = uj_repo(tmp, 'l9', {'adat/bdb_forras_javitas.tsv': 'strong\tsorszam\nH0001\t1\n'})
    valt(gy, BDB, ALAP[BDB].replace('proveniencia\n', 'proveniencia\tkulcs2\n').replace('01-01\n', '01-01\tx\n'))
    os.remove(os.path.join(gy, 'adat/bdb_forras_javitas.tsv'))
    kod, ki = fut(gy, 'ellenoriz')
    var('L9: naplózatlan új oszlop és törlés HIBA', 'M2 bájtazonosság: HIBA' in ki and 'törölt tábla' in ki, ki)
    naplo(gy, BDB + '\t#fejlec', 'adat/bdb_forras_javitas.tsv\t#torolt')
    kod, ki = sima_lanc(gy)
    var('L9: `#fejlec` és `#torolt` naplóval elfogadva', kod == 0, ki)

    # saját pótlás: a rögzítéskor már meglévő naplósor nem enged meg új változást
    gy = uj_repo(tmp, 'l10')
    csere(gy, BDB, 'szöveg', 'uj')
    naplo(gy, BDB + '\tH0001')
    git(gy, 'add', '.')
    git(gy, 'commit', '-qm', 'lanc')
    nevek, kod, ki = rogzit_kiirtakkal(gy, 'a lánc beolvadt')
    var('L10: a minta nélküli lánc megnevezve rögzíthető', nevek == ['proba:M4'] and kod == 0, '%s %s' % (nevek, ki))
    csere(gy, BDB, 'szöveg', 'megint')
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('L10: az alap előtti napló nem érvényes', 'M2 bájtazonosság: HIBA' in ki, ki)


    beolvaszto_naplo(tmp)


def beolvaszto_naplo(tmp):
    """A közös beolvasztó (KI23.1) naplóalakja és a generált tábla."""
    hu = 'adat/bdb_szakasz_hu.tsv'
    husz = 'strong\tsorszam\tszoveg_hu\nH0001\t1\ta\nH0002\t1\ta\n'
    gy = uj_repo(tmp, 'b1', {hu: husz})
    csere(gy, BDB, 'szöveg', 'uj')
    valt(gy, hu, husz.replace('H0001\t1\ta', 'H0001\t1\tb'))
    ir(gy, 'naplok/BEOLVASZTAS/proba/naplo.tsv', '# BEOLVASZTÁSI NAPLÓ | lanc=proba\n'
       'azon\tlanc\tfajta\ttabla\tkulcs\tmezo\tindok\n'
       '1\tproba\tcsere\t%s\tstrong=H0001|sorszam=1\tszoveg\tok\n' % BDB)
    fut(gy, 'minta', '--lanc', 'proba', '--iro', 'gazda')
    itel(gy)
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('B1: beolvasztó-napló és a generált tábla sora elfogadva', kod == 0 and 'megváltozott kulcs: 2' in ki, ki)
    valt(gy, hu, husz.replace('H0002\t1\ta', 'H0002\t1\tb'))
    kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
    var('B2: nem naplózott Strong generált sora HIBA', 'M2 bájtazonosság: HIBA' in ki, ki)


def atemelt_szorend(tmp):
    """A rögzített átemelt napló szórendcseréjét a Macula nélkül is elfogadja; rögzítés nélkül, más cellán, más láncnál nem."""
    sys.path.append(os.path.join(minoseg.REPO, 'eszkozok', 'beolvaszto'))
    import atemelt
    import beolvaszt
    fej = 'strong\tsorszam\tjel\tszoveg\tbelso_fejek\n'
    a, b = 'אבג', 'דהו'
    extra = {BDB: fej + 'H0001\t1\t\tx %s %s y\t\nH0002\t1\t\tx %s %s y\t\n' % (a, b, a, b),
             'adat/forditasok.tsv': 'szotar\tstrong\tentry_id\tjelentes_szam\tmezo\tforras_hash\tforditas_hu\tmegjegyzes\n',
             'eszkozok/beolvaszto/tanuk.tsv': 'nev\tfajta\tcsalad\ttipus\tut\tkulcs_oszlop\tidezet_oszlopok\tkozos_csalad\tmegjegyzes\n'}
    jegyzek = '\t'.join(atemelt.JEGYZEK_OSZLOPOK) + '\n' + '\t'.join(
        (atemelt.LANC, atemelt.NAPLO, '%s', '%s', atemelt.DONTES, atemelt.TILTO, '%s', '%s', '-', '%s', '%s')) + '\n'
    tilto = '\t'.join(atemelt.TILTO_OSZLOPOK) + '\n' + '\t'.join((BDB, 'strong=H0002|sorszam=1', 'szoveg', 'x', 'y', 'ok', 'f')) + '\n'

    def proba(nev, lanc='bdb_pr', rogzit=True, masik=False, tanuk='ATEMELT::szorend'):
        gy = uj_repo(tmp, nev, extra)
        alap = subprocess.run(['git', '-C', gy, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        uj = extra[BDB].replace('%s %s' % (a, b), '%s %s' % (b, a), 2 if masik else 1)
        valt(gy, BDB, uj)
        ut = 'naplok/BEOLVASZTAS/%s/naplo.tsv' % lanc
        ir(gy, ut, '# BEOLVASZTÁSI NAPLÓ | lanc=%s | alap=%s | x\n' % (lanc, alap) + '\t'.join(beolvaszt.NAPLO_OSZLOPOK) + '\n'
           + '\t'.join((lanc + '-00001', lanc, 'csere', BDB, 'strong=H0001|sorszam=1', 'szoveg', '2', '%s %s' % (a, b),
                        '%s %s' % (b, a), 'heber_sorrend', tanuk, 'i', 'manual', '')) + '\n')
        ir(gy, atemelt.TILTO, tilto)
        db_sha = beolvaszt.lenyomat(gy, os.path.join(gy, *ut.split('/'))) if rogzit else ('-',) * 6
        ir(gy, 'eszkozok/beolvaszto/atemelt_naplok.tsv', jegyzek % db_sha)
        return fut(gy, 'ellenoriz', '--lanc', lanc)[1]

    # a tiltólista nem napló: a rajta álló cella naplózatlan átírása HIBA
    gy = uj_repo(tmp, 'at0', extra)
    valt(gy, BDB, extra[BDB].replace('H0002\t1\t\tx', 'H0002\t1\t\ty'))
    ir(gy, atemelt.TILTO, tilto)
    ki = fut(gy, 'ellenoriz', '--lanc', 'bdb_pr')[1]
    var('AT0: a tiltólista sora nem naplózza a cellát', 'M2 bájtazonosság: HIBA (1)' in ki, ki)

    # a `minta` ugyanazt a kivételt kapja, mint az `ellenoriz`: a nem dönthető sor a mintába kerül
    sok = ''.join('H%04d\t1\t\tx%s y\t\n' % (n, '%s') for n in range(1000, 1400))
    alap_bdb = extra[BDB]
    extra[BDB] = alap_bdb + sok.replace('%s', '')
    gy = uj_repo(tmp, 'at6', extra)
    alap = subprocess.run(['git', '-C', gy, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    valt(gy, BDB, alap_bdb.replace('%s %s' % (a, b), '%s %s' % (b, a), 1) + sok.replace('%s', 'z'))
    ut = 'naplok/BEOLVASZTAS/bdb_pr/naplo.tsv'
    nsor = [('H0001', '2', '%s %s' % (a, b), '%s %s' % (b, a), 'heber_sorrend', 'ATEMELT::szorend')] + [
        ('H%04d' % n, '0', 'x', 'xz', 'sef_rend', 'ATEMELT::egyeb') for n in range(1000, 1400)]
    ir(gy, ut, '# BEOLVASZTÁSI NAPLÓ | lanc=bdb_pr | alap=%s | x\n' % alap + '\t'.join(beolvaszt.NAPLO_OSZLOPOK) + '\n' + ''.join(
        '\t'.join(('bdb_pr-%05d' % n, 'bdb_pr', 'csere', BDB, 'strong=%s|sorszam=1' % s, 'szoveg', p, r, u, ok, t, 'i', 'manual', ''))
        + '\n' for n, (s, p, r, u, ok, t) in enumerate(nsor, 1)))
    ir(gy, atemelt.TILTO, tilto)
    ir(gy, 'eszkozok/beolvaszto/atemelt_naplok.tsv', jegyzek % beolvaszt.lenyomat(gy, os.path.join(gy, *ut.split('/'))))
    ki = fut(gy, 'minta', '--lanc', 'bdb_pr')[1]
    itel(gy, lanc='bdb_pr')
    ki2 = fut(gy, 'ellenoriz', '--lanc', 'bdb_pr')[1]
    var('AT6: a minta és az ellenőrzés nem dönthető halmaza azonos', 'M5: 1 szópár' in ki and 'nem dönthető: 1' in ki2
        and 'nem a mai változásokra sorsolt' not in ki2, ki + ki2)
    extra[BDB] = alap_bdb

    ki = proba('at1')
    var('AT1: rögzített átemelt szórendcsere elfogadva', 'M5 szórend: OK' in ki and 'M5: 1 szópár' in ki, ki)
    ki = proba('at2', rogzit=False)
    var('AT2: rögzítés nélkül HIBA', 'M5 szórend: HIBA (1)' in ki, ki)
    ki = proba('at3', lanc='l1', rogzit=False)
    var('AT3: más lánc HIBA', 'M5 szórend: HIBA (1)' in ki, ki)
    ki = proba('at4', masik=True)
    var('AT4: a naplón kívüli második cella miatt nincs kivétel', 'M5 szórend: HIBA (2)' in ki, ki)
    # a `thayer` lánc rögzített naplója ugyanezt a kivételt adja, a saját táblájára
    tp, hu = atemelt.THAYER_PROFIL, 'adat/forditasok.tsv'
    extra2 = dict(extra, **{hu: extra[hu] + 'Thayer\tG0001\tG0001\tsz1\tforditas_hu\th\tx %s %s y\t\n' % (a, b)})
    import atemelt_thayer  # a Thayer-lánc szórendsora zárt listás: a mesterséges sor a próba idejére kerül rá
    vak = atemelt_thayer.VAK_ELFOGADOTT
    atemelt_thayer.VAK_ELFOGADOTT = vak | {atemelt_thayer.vak_lenyomat('G0001', 'sz1', '%s %s' % (a, b), '%s %s' % (b, a))}
    for nev, rogzit, vart in (('at7', True, 'M5 szórend: OK'), ('at8', False, 'M5 szórend: HIBA (1)')):
        gy = uj_repo(tmp, nev, extra2)
        alap = subprocess.run(['git', '-C', gy, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        valt(gy, hu, extra2[hu].replace('%s %s' % (a, b), '%s %s' % (b, a)))
        kulcs = 'szotar=Thayer|strong=G0001|entry_id=G0001|jelentes_szam=sz1|mezo=forditas_hu'
        ir(gy, tp.naplo, '# BEOLVASZTÁSI NAPLÓ | lanc=thayer | alap=%s | x\n' % alap + '\t'.join(beolvaszt.NAPLO_OSZLOPOK) + '\n' + '\t'.join(
            ('thayer-00001', 'thayer', 'csere', hu, kulcs, 'forditas_hu', '2', '%s %s' % (a, b), '%s %s' % (b, a), 'heber_sorrend',
             'ATEMELT::szorend', 'i', 'manual', '')) + '\n')
        ir(gy, tp.tilto, '\t'.join(atemelt.TILTO_OSZLOPOK) + '\n' + '\t'.join((hu, kulcs, 'forditas_hu', 'x', 'z', 'ok', 'f')) + '\n')
        l = beolvaszt.lenyomat(gy, os.path.join(gy, *tp.naplo.split('/'))) if rogzit else ('-',) * 6
        ir(gy, 'eszkozok/beolvaszto/atemelt_naplok.tsv', jegyzek % (('-',) * 6) + '\t'.join(
            (tp.lanc, tp.naplo, str(l[0]), l[1], tp.dontes, tp.tilto, str(l[2]), l[3], '-', '-', '-')) + '\n')
        ki = fut(gy, 'ellenoriz', '--lanc', 'thayer')[1]
        var('%s: a Thayer-napló szórendcseréje (rögzítve: %s)' % (nev.upper(), rogzit), vart in ki, ki)
    atemelt_thayer.VAK_ELFOGADOTT = vak
    ki = proba('at5', tanuk='ATEMELT::mem_pe')
    var('AT5: a tanúkapun bukó átemelt sor HIBA', 'M5 szórend: HIBA (1)' in ki, ki)


def bemeneti_listak(tmp):
    """A beolvasztó bemeneti listái nem naplók: csak a pontos útvonal marad ki, és név szerint kiírva."""
    gy = uj_repo(tmp, 'bemenet')
    sor = 'fajl\tkulcs\n%s\tH0001\n' % BDB
    lista = 'naplok/BEOLVASZTAS/tobbi/lsj_csere.tsv'
    ir(gy, lista, sor)
    csere(gy, BDB, 'אבג דהו', 'אבג קרש')
    ki = io.StringIO()
    with redirect_stdout(ki):
        n = minoseg.naplo_olvas(gy, [minoseg.NAPLO_DIR], 'HEAD')
    var('bemeneti lista: kimarad és név szerint kiírva',
        not n and 'kivétel: beolvasztó-bemeneti lista, nem napló, kimarad: ' + lista in ki.getvalue(), ki.getvalue())
    kod, k = fut(gy, 'ellenoriz')
    var('bemeneti lista: a csak itt álló változás továbbra is M2-hiba', kod == 1 and 'M2 bájtazonosság: HIBA' in k, k)
    for masik in ('naplok/BEOLVASZTAS/tobbi/naplo.tsv', 'naplok/BEOLVASZTAS/lsj/lsj_csere.tsv'):
        os.remove(os.path.join(gy, lista)) if os.path.exists(os.path.join(gy, lista)) else None
        ir(gy, masik, sor)
        with redirect_stdout(io.StringIO()):
            n = minoseg.naplo_olvas(gy, [minoseg.NAPLO_DIR], 'HEAD')
        var('bemeneti lista: %s továbbra is napló' % masik, len(n) >= 1, n)
        os.remove(os.path.join(gy, masik))


def main():
    with tempfile.TemporaryDirectory() as tmp:
        gy = repo(tmp, 'a')
        kod, ki = fut(gy, 'ellenoriz')
        var('alap nélkül nem futtatható (2)', kod == 2, ki)
        kod, ki = fut(gy, 'rogzit')
        var('rogzit', kod == 0 and 'igazolt_hivatkozas_BDB: 2' in ki, ki)
        kod, ki = fut(gy, 'ellenoriz')
        var('változatlan adat: 0', kod == 0, ki)

        csere(gy, BDB, 'ts=2026-01-01', 'ts=2026-02-02')
        csere(gy, 'adat/hibaokok.tsv', 'nyitott', 'kesz')
        kod, ki = fut(gy, 'ellenoriz')
        var('ts= és nem mért tábla változása nem számít, de a neve kiírva', kod == 0 and 'adat/hibaokok.tsv' in ki, ki)

        csere(gy, BDB, 'szöveg', 'javított')
        kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
        var('M2: naplón kívüli változás', kod == 1 and 'M2 bájtazonosság: HIBA' in ki, ki)
        naplo(gy, '%s\tH0001\tok\t\tiro1' % BDB)
        kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
        var('M4: minta nélkül bukik', kod == 1 and 'M2 bájtazonosság: OK' in ki and 'M4 vak minta: HIBA' in ki, ki)
        kod, ki = fut(gy, 'minta', '--lanc', 'proba')
        var('minta elkészül', kod == 0, ki)
        kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
        var('M4: ítélet nélkül bukik', kod == 1, ki)
        itel(gy, itelo='iro1')
        kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
        var('M4: az író nem ítélhet', kod == 1 and 'maga az író' in ki, ki)
        itel(gy, itelet='hiba')
        kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
        var('M4: hiba ítélet bukik', kod == 1, ki)
        itel(gy)
        kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
        var('naplózott, ítélt változás: 0', kod == 0, ki)
        kod, ki = fut(gy, 'minta', '--lanc', 'proba')
        var('a kész mintát nem írja felül (2)', kod == 2, ki)
        csere(gy, BDB, 'szöveg', 'másként')
        kod, ki = fut(gy, 'ellenoriz', '--lanc', 'proba')
        var('M4: elavult minta bukik', kod == 1 and 'nem a mai változásokra' in ki, ki)

        gy = repo(tmp, 'b')
        fut(gy, 'rogzit')
        ir(gy, BDB, ALAP[BDB].split('H0001')[0] + 'H0002' + ALAP[BDB].split('H0002', 1)[1]
           + 'H0001' + ALAP[BDB].split('H0001', 1)[1].split('H0002')[0])
        kod, ki = fut(gy, 'ellenoriz')
        var('M2: puszta sorcsere is bukik', kod == 1 and 'nem bájtazonos' in ki, ki)

        gy = repo(tmp, 'c')
        fut(gy, 'rogzit')
        csere(gy, BVT, '1Móz 1:2', '1Móz 9:9')
        naplo(gy, '%s\tH0002\tok\t\t' % BVT)
        kod, ki = fut(gy, 'ellenoriz')
        var('M1: igazolt hely veszett', kod == 1 and 'M1 igazolt hely: HIBA' in ki, ki)
        naplo(gy, '%s\tH0002\ttéves hely\t1Móz 1:2\t' % BVT)
        kod, ki = fut(gy, 'ellenoriz')
        var('M1: naplózott okkal elfogadott', 'M1 igazolt hely: OK' in ki, ki)

        gy = repo(tmp, 'd')
        fut(gy, 'rogzit')
        csere(gy, BDB, 'אבג דהו', 'אבג קרש')
        naplo(gy, '%s\tH0001\tok\t\t' % BDB)
        kod, ki = fut(gy, 'ellenoriz')
        var('M3: ismert arány csökkent', kod == 1 and 'M3 arány: HIBA' in ki, ki)

        csere(gy, BDB, 'אבג דהו', 'דהו אבג')
        kod, ki = fut(gy, 'ellenoriz')
        var('M5: igazolatlan szórend', kod == 1 and 'M5 szórend: HIBA' in ki and 'szórendcsere-sor: 1' in ki, ki)

        gy = repo(tmp, 'e')
        fut(gy, 'rogzit')
        ir(gy, 'adat/bdb_uj.tsv', 'a\tb\n1\t2\n')
        kod, ki = fut(gy, 'ellenoriz')
        var('M2: új, naplózatlan adatfájl', kod == 1, ki)
        kod, ki = fut(gy, 'rogzit')
        var('rogzit nem rögzít eltérő adaton (2)', kod == 2, ki)

        elfogadas(tmp)
        ellenori_leletek(tmp)
        egesz_szo(tmp)
        atemelt_szorend(tmp)
        bemeneti_listak(tmp)

    if '--valodi' in sys.argv[1:]:
        valodi = minoseg.REPO
        kod, ki = fut(valodi, 'ellenoriz', '--alap', 'HEAD')
        if kod != 0 and minoseg.valtozott_fajlok(valodi, 'HEAD'):
            print('KIHAGYVA valódi repó: nem commitolt adatváltozás van')
        else:
            var('valódi repó a HEAD ellen: 0', kod == 0, ki)

    print('MIND OK' if not HIBAK else 'HIBA: %d' % len(HIBAK))
    return 1 if HIBAK else 0


if __name__ == '__main__':
    sys.exit(main())
