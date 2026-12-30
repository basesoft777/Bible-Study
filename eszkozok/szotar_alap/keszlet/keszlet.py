"""A BDB-szótár ismert hibáinak készlete a táblaállapotok különbségéből.

A munkafa gyökeréből fut:

    python eszkozok/szotar_alap/keszlet/keszlet.py --allapotok <mappa> --leltar <db>

Kimenet: naplok/SZOTAR_ALAP/keszlet/. Ugyanarra a bemenetre bájtra azonos.
"""
import argparse
import collections
import difflib
import hashlib
import pathlib
import re
import sqlite3
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

TS = '2026-12-30'
KIMENET = 'naplok/SZOTAR_ALAP/keszlet'
T_EN = 'adat/bdb_szakaszok.tsv'
BETUHIBA = 'naplok/F241_BETUHIBA_nevsor_2026-12-28.tsv'
NEV_FAJL = pathlib.Path(__file__).resolve().parent / 'nev_szerint.tsv'
RETEGEK = (('bdb_en', 'bdb_szakaszok.tsv', 'szoveg'),
           ('bdb_hu', 'bdb_szakasz_hu.tsv', 'szoveg_hu'))
LEPESEK = ('bdb_pr', 'c_lista', 'jel_elso', 'jel_lista', 'ismert', 'ketlap')
GERES = '\u05f3'
KIESES = '[\u2026]'
KOTOK = str.maketrans('', '', '\u05be-\u05bf')


class Hiba(Exception):
    """Bemeneti vagy belső ellenőrzési hiba: nem nulla kilépés."""


def olvas_tsv(ut, kotelezo):
    """TSV beolvasása: a kezdő '#' sorok után az oszlopnév-sor."""
    with open(ut, 'r', encoding='utf-8-sig', newline='') as f:
        sorok = [s[:-1] if s.endswith('\r') else s
                 for s in f.read().split('\n')]
    i = 0
    while i < len(sorok) and sorok[i].startswith('#'):
        i += 1
    if i >= len(sorok) or not sorok[i]:
        raise Hiba('%s: nincs oszlopnév-sor' % ut)
    fejlec = sorok[i].split('\t')
    if any(o not in fejlec for o in kotelezo):
        raise Hiba('%s: hiányzó oszlop' % ut)
    adat = []
    for szam, sor in enumerate(sorok[i + 1:], i + 2):
        if not sor:
            continue
        mezok = sor.split('\t')
        if len(mezok) != len(fejlec):
            raise Hiba('%s:%d: hibás mezőszám' % (ut, szam))
        adat.append(dict(zip(fejlec, mezok)))
    return adat


def olvas_allapot(mappa):
    """Egy állapot cellái: (réteg, strong, sorszam) -> szöveg."""
    cellak = {}
    for reteg, nev, oszlop in RETEGEK:
        ut = mappa / nev
        for sor in olvas_tsv(ut, ('strong', 'sorszam', oszlop)):
            kulcs = (reteg, sor['strong'], int(sor['sorszam']))
            if kulcs in cellak:
                raise Hiba('%s: kétszer szereplő cella: %r' % (ut, kulcs))
            cellak[kulcs] = sor[oszlop]
    return cellak


def olvas_leltar(db):
    """A leltár elemei cellánként és az elemcímek halmaza."""
    ut = pathlib.Path(db).resolve()
    if not ut.is_file():
        raise Hiba('nincs leltár: %s' % db)
    kapcsolat = sqlite3.connect(ut.as_uri() + '?mode=ro', uri=True)
    elemek, cimek = collections.defaultdict(list), set()
    try:
        for cim, reteg, strong, sorszam, n, k, h in kapcsolat.execute(
                'SELECT cim, reteg, strong, sorszam, elemszam, kezdet, hossz '
                "FROM elem WHERE reteg IN ('bdb_en', 'bdb_hu')"):
            elemek[(reteg, strong, int(sorszam))].append(
                (int(k), int(n), int(h)))
            cimek.add(cim)
    finally:
        kapcsolat.close()
    for lista in elemek.values():
        lista.sort()
    return elemek, cimek


def heber_gorog(s):
    """Van-e a szövegben héber vagy görög karakter."""
    return any(0x0590 <= ord(c) <= 0x05FF or 0xFB1D <= ord(c) <= 0xFB4F
               or 0x0370 <= ord(c) <= 0x03FF or 0x1F00 <= ord(c) <= 0x1FFF
               for c in s)


def szon_belul(s, p):
    """A p vágáshely héber vagy görög szó belsejébe esik-e."""
    if not 0 < p < len(s) or s[p - 1].isspace() or s[p].isspace():
        return False
    return heber_gorog(s[:p].split()[-1] + s[p:].split()[0])


def mag(regi, uj, szavakra=False):
    """(közös eleje hossza, régi mag, új mag); szavakra: szóhatárra igazít."""
    hatar = min(len(regi), len(uj))
    e = 0
    while e < hatar and regi[e] == uj[e]:
        e += 1
    while szavakra and e and (szon_belul(regi, e) or szon_belul(uj, e)):
        e -= 1
    v = 0
    while v < hatar - e and regi[-1 - v] == uj[-1 - v]:
        v += 1
    while szavakra and v and (szon_belul(regi, len(regi) - v)
                              or szon_belul(uj, len(uj) - v)):
        v -= 1
    return e, regi[e:len(regi) - v], uj[e:len(uj) - v]


def szavak(darabok):
    """A nem szóköz darabok multihalmaza."""
    return collections.Counter(d for d in darabok if not d.isspace())


def hibahelyek(a, b):
    """A két szöveg eltérései: (kezdet a-ban, régi mag, új mag) sorrendben."""
    x = re.findall(r'\s+|[^\s]+', a)
    y = re.findall(r'\s+|[^\s]+', b)
    szakaszok = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(
            None, x, y, autojunk=False).get_opcodes():
        if tag == 'equal':
            continue
        if szakaszok:
            p = szakaszok[-1]
            koz = x[p[1]:i1]
            if (all(d.isspace() for d in koz)
                    or (len(koz) <= 12
                        and szavak(x[p[0]:i2]) == szavak(y[p[2]:j2]))):
                p[1], p[3] = i2, j2
                continue
        szakaszok.append([i1, i2, j1, j2])
    hely = [0]
    for d in x:
        hely.append(hely[-1] + len(d))
    ki = []
    for i1, i2, j1, j2 in szakaszok:
        regi, uj = ''.join(x[i1:i2]), ''.join(y[j1:j2])
        szorend = (len(regi.split()) > 1
                   and sorted(regi.split()) == sorted(uj.split()))
        e, r, u = mag(regi, uj, szorend)
        ki.append((hely[i1] + e, r, u))
    return ki


def betuk(s):
    """A betűk ékezet és pontozás nélkül."""
    return [c for c in unicodedata.normalize('NFD', s)
            if not unicodedata.combining(c)]


def osztalyoz(regi, uj):
    """A hibahely osztálya gépi alakszabállyal."""
    r, u = ''.join(regi.split()), ''.join(uj.split())
    cr, cu = collections.Counter(r), collections.Counter(u)
    tobb_szo = max(len(regi.split()), len(uj.split())) > 1
    if KIESES in u and KIESES not in r:
        return 'kieses_jel'
    if cr == cu and r:
        if GERES in r and not tobb_szo:
            return 'rovidites_jel'
        if tobb_szo:
            return 'szorend'
    elteres = ''.join((cr - cu) + (cu - cr)) or r + u
    if any(c.isdigit() for c in elteres):
        return 'igehely'
    if r != u and r.translate(KOTOK) == u.translate(KOTOK):
        return 'kotojel'
    if not r:
        return 'beszuras'
    if not u:
        return 'torles'
    br, bu = betuk(r), betuk(u)
    if (br and len(br) == len(bu)
            and all(heber_gorog(c) and c.isalpha() for c in br + bu)
            and 1 <= sum(p != q for p, q in zip(br, bu)) <= 2):
        return 'betucsere'
    return 'egyeb'


def elem_tartomany(elemek, kezdet, hossz):
    """(elem_tol, elem_ig); az elemek (kezdet, elemszam, hossz) rendezve."""
    talalt = []
    if hossz > 0:
        talalt = [n for k, n, h in elemek
                  if k < kezdet + hossz and k + h > kezdet]
    if not talalt:
        elozo = [n for k, n, h in elemek if k < kezdet]
        talalt = [elozo[-1] if elozo else elemek[0][1]]
    return min(talalt), max(talalt)


def uj_sor(kulcs, cella, elemek, kezdet, regi, uj, osztaly, forras, lepes,
           fuggetlen):
    """Egy készletsor; elem vagy ismert hely nélkül cellaszintű."""
    s = {'reteg': kulcs[0], 'strong': kulcs[1], 'sorszam': kulcs[2],
         'elem_tol': None, 'elem_ig': None, 'kezdet': None, 'hossz': None,
         'osztaly': osztaly, 'fuggetlen': fuggetlen, 'szint': 'cella',
         'forras': forras, 'lepes': lepes, 'par': '', 'regi': regi, 'uj': uj,
         'cella': cella}
    if kezdet is not None:
        s.update(kezdet=kezdet, hossz=len(regi))
        # Ha a leltárban a cellának nincs eleme, csak a hely ismert.
        if elemek.get(kulcs):
            tol, ig = elem_tartomany(elemek[kulcs], kezdet, len(regi))
            s.update(elem_tol=tol, elem_ig=ig, szint='elem')
    return s


def lepes_nev(allapotok, kulcs):
    """A cellát változtató lépés neve, több lépésnél 'tobb:i+j'."""
    i = [n for n in range(1, len(allapotok))
         if allapotok[n][kulcs] != allapotok[n - 1][kulcs]]
    if len(i) == 1:
        return LEPESEK[i[0] - 1]
    return 'tobb:' + '+'.join(map(str, i)) if i else ''


def diff_sorok(allapotok, elemek):
    """A 0. és a 6. állapot eltéréseinek sorai, visszaépítéssel ellenőrizve."""
    sorok = []
    for kulcs in sorted(allapotok[0]):
        a, b = allapotok[0][kulcs], allapotok[-1][kulcs]
        if a == b:
            continue
        helyek = hibahelyek(a, b)
        epitett = a
        for k, r, u in reversed(helyek):
            epitett = epitett[:k] + u + epitett[k + len(r):]
        if epitett != b:
            raise Hiba('visszaépítési hiba: %r' % (kulcs,))
        lepes = lepes_nev(allapotok, kulcs)
        sorok += [uj_sor(kulcs, a, elemek, k, r, u, osztalyoz(r, u), 'diff',
                         lepes, 0) for k, r, u in helyek]
    return sorok


def nev_tetelek():
    """A név szerinti és a betűhiba-tételek, rétegenként egy egység."""
    ki = []
    for s in olvas_tsv(NEV_FAJL, ('tetel', 'reteg', 'strong', 'sorszam',
                                  'osztaly', 'regi', 'uj')):
        if s['reteg'] not in ('bdb_en', 'bdb_hu', 'mindketto'):
            raise Hiba('ismeretlen réteg: %r' % s['reteg'])
        for reteg, nev, _ in RETEGEK:
            if s['reteg'] in (reteg, 'mindketto'):
                ki.append(dict(s, reteg=reteg, forras=s['tetel'],
                               tabla='adat/' + nev))
    for s in olvas_tsv(BETUHIBA, ('tabla', 'kulcs', 'mai_alak',
                                  'helyes_alak')):
        if s['tabla'] != T_EN:
            continue
        reszek = dict(r.split('=', 1)
                      for r in s['kulcs'].split('|') if '=' in r)
        ki.append({'reteg': 'bdb_en', 'strong': reszek.get('strong', ''),
                   'sorszam': reszek.get('sorszam', ''), 'tabla': T_EN,
                   'osztaly': 'betucsere', 'regi': s['mai_alak'],
                   'uj': s['helyes_alak'],
                   'forras': pathlib.PurePosixPath(BETUHIBA).name})
    return ki


def nev_sorok(allapotok, elemek):
    """(kötött sorok, nem kötött tételek) a 0. állapoton."""
    sorok, nem_kotott = [], []
    for t in nev_tetelek():
        szam = t['sorszam']
        kulcs = (t['reteg'], t['strong'],
                 int(szam) if szam.isdigit() else None)
        if kulcs not in allapotok[0]:
            nem_kotott.append(dict(t, ok='nincs_cella'))
            continue
        cella, regi, uj = allapotok[0][kulcs], t['regi'], t['uj']
        elso = cella.find(regi) if regi else -1
        kezdet = None
        if (elso >= 0 and cella.find(regi, elso + 1) < 0
                and elemek.get(kulcs)):
            kezdet = elso
            # Üres új alak: ismeretlen, a mag az egész régi.
            if uj:
                e, regi, uj = mag(regi, uj)
                kezdet += e
        sorok.append(uj_sor(kulcs, cella, elemek, kezdet, regi, uj,
                            t['osztaly'], t['forras'],
                            lepes_nev(allapotok, kulcs), 1))
    return sorok, nem_kotott


def parosit(sorok):
    """Azonos cellában törölt és beszúrt azonos szöveg: szórend, közös par."""
    torlesek = collections.defaultdict(list)
    cella = lambda s: (s['reteg'], s['strong'], s['sorszam'])
    for s in sorok:
        if s['forras'] == 'diff' and not s['uj'] and s['regi'].split():
            torlesek[cella(s) + tuple(s['regi'].split())].append(s)
    for s in sorok:
        if s['forras'] == 'diff' and not s['regi'] and s['uj'].split():
            jeloltek = torlesek.get(cella(s) + tuple(s['uj'].split()))
            if jeloltek:
                t = jeloltek.pop(0)
                par = '+'.join(sorted((s['id'], t['id'])))
                for x in (s, t):
                    x.update(osztaly='szorend', par=par)


def ellenoriz(sorok, cimek):
    """Elemcímek és cellaszeletek."""
    for s in sorok:
        if s['kezdet'] is not None:
            if s['cella'][s['kezdet']:s['kezdet'] + s['hossz']] != s['regi']:
                raise Hiba('%s: a cellaszelet eltér a régi alaktól' % s['id'])
        if s['szint'] != 'elem':
            continue
        for n in (s['elem_tol'], s['elem_ig']):
            cim = '%s/%s/%d/%d' % (s['reteg'], s['strong'], s['sorszam'], n)
            if cim not in cimek:
                raise Hiba('%s: nem létező elemcím: %s' % (s['id'], cim))


def proveniencia(scope):
    """A proveniencia-sor; a bemeneti mappa útja nem kerül bele."""
    return ('# proveniencia: scope=%s | forras=állapotok 0-6; leltár; '
            'nev_szerint.tsv; %s | ts=%s' % (scope, BETUHIBA, TS))


def tsv_szoveg(scope, oszlopok, sorok):
    """A kimeneti TSV szövege; tab vagy sortörés mezőben hiba."""
    ki = [proveniencia(scope), '\t'.join(oszlopok)]
    for sor in sorok:
        mezok = ['' if sor[o] is None else str(sor[o]) for o in oszlopok]
        if any(c in m for m in mezok for c in '\t\r\n'):
            raise Hiba('tab vagy sortörés a mezőben: %r' % mezok)
        ki.append('\t'.join(mezok))
    return '\n'.join(ki) + '\n'


def jelentes(sorok, nem_kotott):
    """(JELENTES.md szövege, rövid kiírás sorai)."""
    diff = [s for s in sorok if s['forras'] == 'diff']
    cellak = {(s['reteg'], s['strong'], s['sorszam']) for s in diff}
    elso = ('Készletsor: %d; diffből %d (%d eltérő cellában), név szerint %d; '
            'nem kötött: %d.' % (len(sorok), len(diff), len(cellak),
                                 len(sorok) - len(diff), len(nem_kotott)))
    osztalyok = sorted({s['osztaly'] for s in sorok})
    reteg = collections.Counter((s['osztaly'], s['reteg']) for s in sorok)
    lepes = collections.Counter((s['osztaly'], s['lepes'] or '-')
                                for s in sorok)
    lepesek = sorted({l for _, l in lepes})
    fugg = collections.Counter(s['szint'] for s in sorok if s['fuggetlen'])
    fuggsor = ('regi_fuggetlen sorok: %d (elem: %d, cella: %d)'
               % (sum(fugg.values()), fugg['elem'], fugg['cella']))
    elemtelen = ('Elem nélküli cellák diff-sorai (cella szint): %d'
                 % sum(s['szint'] == 'cella' for s in diff))
    md = [elso, '', '## Osztály × réteg', '',
          '| osztály | bdb_en | bdb_hu |', '|---|---|---|']
    md += ['| %s | %d | %d |' % (o, reteg[o, 'bdb_en'], reteg[o, 'bdb_hu'])
           for o in osztalyok]
    md += ['', '## Osztály × lépés', '',
           '| osztály | %s |' % ' | '.join(lepesek),
           '|---' * (len(lepesek) + 1) + '|']
    md += ['| %s | %s |' % (o, ' | '.join(str(lepes[o, l]) for l in lepesek))
           for o in osztalyok]
    md += ['', fuggsor, '', elemtelen, '', '## Módszer', '',
           'A hibahelyek a 0. és a 6. állapot cellaszövegének darabonkénti '
           'különbségéből jönnek. Az osztályt gépi alakszabály adja, a lépést '
           'a cellát változtató állapotátmenetek. A név szerinti tételek a 0. '
           'állapoton kötődnek, egyszeri előfordulásnál elemhez, különben '
           'cellához.', '', proveniencia('BDB ismert hibák jelentése'), '']
    rovid = [elso, 'Osztály: bdb_en/bdb_hu; lépések']
    rovid += ['  %s: %d/%d; %s' % (
        o, reteg[o, 'bdb_en'], reteg[o, 'bdb_hu'],
        ', '.join('%s %d' % (l, lepes[o, l]) for l in lepesek if lepes[o, l]))
        for o in osztalyok]
    rovid += [fuggsor, elemtelen]
    return '\n'.join(md), rovid


def futtat(mappa, leltar):
    """A teljes gyűjtés; a kimenetet csak sikeres ellenőrzés után írja."""
    allapotok = [olvas_allapot(pathlib.Path(mappa) / str(i))
                 for i in range(len(LEPESEK) + 1)]
    if any(a.keys() != allapotok[0].keys() for a in allapotok):
        raise Hiba('az állapotok cellakulcsai eltérnek')
    elemek, cimek = olvas_leltar(leltar)
    nevek, nem_kotott = nev_sorok(allapotok, elemek)
    sorok = diff_sorok(allapotok, elemek) + nevek
    sorok.sort(key=lambda s: (
        s['reteg'], s['strong'], s['sorszam'],
        -1 if s['kezdet'] is None else s['kezdet'],
        -1 if s['hossz'] is None else s['hossz'],
        s['forras'], s['regi'], s['uj']))
    for i, s in enumerate(sorok, 1):
        s['id'] = 'K%05d' % i
        s['regi_fuggetlen'] = s['fuggetlen']
        s['cella_sha1'] = hashlib.sha1(s['cella'].encode('utf-8')).hexdigest()
    parosit(sorok)
    ellenoriz(sorok, cimek)
    fajlok = {
        'keszlet.tsv': tsv_szoveg(
            'BDB ismert hibák készlete',
            ('id', 'reteg', 'strong', 'sorszam', 'elem_tol', 'elem_ig',
             'kezdet', 'hossz', 'osztaly', 'regi_fuggetlen', 'szint',
             'forras', 'cella_sha1', 'lepes', 'par'), sorok),
        'keszlet_valasz.tsv': tsv_szoveg(
            'a készlet régi és új alakjai', ('id', 'regi', 'uj'), sorok),
        'nem_kotott.tsv': tsv_szoveg(
            'nem kötött sorok',
            ('forras', 'tabla', 'strong', 'sorszam', 'osztaly', 'ok', 'regi',
             'uj'), nem_kotott),
    }
    fajlok['JELENTES.md'], rovid = jelentes(sorok, nem_kotott)
    ki = pathlib.Path(KIMENET)
    ki.mkdir(parents=True, exist_ok=True)
    for nev, szoveg in fajlok.items():
        with open(ki / nev, 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)
    print('\n'.join(rovid[:45]))


def main(argv=None):
    """Parancssori belépő."""
    p = argparse.ArgumentParser(description='BDB ismert hibák készlete')
    p.add_argument('--allapotok', required=True, help='a 0..6 almappák helye')
    p.add_argument('--leltar', required=True, help='a leltár SQLite fájlja')
    a = p.parse_args(argv)
    try:
        futtat(a.allapotok, a.leltar)
    except (Hiba, OSError, sqlite3.Error, ValueError) as h:
        print('HIBA: %s' % h, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
