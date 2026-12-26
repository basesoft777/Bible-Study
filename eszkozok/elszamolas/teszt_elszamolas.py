#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A KI22.11 elszámolás tesztje: (a) teljesség, (b) a tárolt sorok.tsv és osszesito.tsv teljes visszaellenőrzése (és a
`bevitt` sorok újramérése), (c) szintetikus és rontási próbák, (d) valódi próbahelyek a rögzített c666ad894 állapoton,
(e) független próba (proba.tsv, git-történetből, pontos egyezéssel), (f) az ellenőri kör 7 tételének és (g) a 2. kör tételeinek próbái.
`--teljes`: a teljes újramérés és a tárolt rétegértékek összevetése (percek). Helyi fájltól nem függ."""
import argparse
import collections
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import elszamolas as E  # noqa: E402
import proba as P  # noqa: E402

HIBAK = []


def all_(felt, mit):
    if not felt:
        HIBAK.append(mit)


def ir(ut, sorok):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join('\t'.join(r) + '\n' for r in sorok))


def valodi_jegyzek():
    return E.jegyzek(os.path.join(ITT, 'tablak.tsv')), E.profilok(os.path.join(ITT, 'profilok.tsv'))


# (a) és (b)
def teljesseg_es_ujraparszolas():
    jegy, prof = valodi_jegyzek()
    h = E.jegyzek_hibak(E.REPO, jegy, prof)
    all_(not h, 'teljesség: %d hiba, pl. %s' % (len(h), h[:3]))
    ut = os.path.join(E.REPO, E.KI_MAPPA, 'sorok.tsv')
    tarolt = E.tsv_dict(ut)
    all_(tarolt, 'üres vagy hiányzó sorok.tsv')
    fej, cellak = E.tsv_tabla(os.path.join(E.REPO, E.KI_MAPPA, 'osszesito.tsv'))
    sorok, h = E.visszaellenorzes(E.REPO, jegy, prof, tarolt, [fej] + [m for _n, m in cellak])
    all_(not h, 'visszaellenőrzés: %d eltérés, pl. %s' % (len(h), h[:5]))
    ossz = E.tsv_dict(os.path.join(E.REPO, E.KI_MAPPA, 'osszesito.tsv'))
    all_(all(r['maradek'] == '0' for r in ossz), 'osszesito: nem 0 maradék')
    for r in ossz:
        ossze = int(r['bevitt']) + int(r['hianyzo']) + int(r['kimaradt'])
        all_(int(r['itelet']) == ossze, 'osszesito: ítélet != bevitt+hiányzó+kimaradt: %s' % r['tabla'])
    cs = collections.Counter(r['tabla'] for r in tarolt)
    for r in ossz[:-1]:
        all_(cs[r['tabla']] == int(r['itelet']), 'osszesito: a sorok.tsv darabszáma eltér: %s' % r['tabla'])
    all_(len(tarolt) == int(ossz[-1]['itelet']), 'osszesito: ÖSSZESEN != sorok.tsv')
    return jegy, prof, sorok, tarolt


# (c)
def szintetikus():
    d = tempfile.mkdtemp(prefix='elszamolas_teszt_')
    try:
        ures_bdb_tablak(d)
        ir(os.path.join(d, 'naplok', 'KULSO_a_itelet.tsv'),
           [['strong', 'ma', 'helyes', 'itelet']] +
           [['H1', 'Gen 1:1', 'Gen 1:2', 'jo'], ['H2', 'Gen 2:1', 'Gen 2:2', 'jo'], ['H3', 'Gen 3:1', 'Gen 3:2', 'jo'],
            ['H4', 'Gen 4:1', 'Gen 4:2', 'jo'], ['H5', 'Gen 5:1', 'Gen 5:2', 'rossz'], ['H6', 'Gen 6:1', 'Gen 6:2', 'valoszinu'],
            ['H7', 'Gen 7:1', 'Gen 7:2', 'valoszinu'], ['H8', 'Gen 8:1', 'Gen 8:2', 'jo'], ['H9', 'Gen 9:1', 'Gen 9:2', 'jo'],
            ['H10', 'Gen 10:1', 'Gen 10:2', 'jo']])
        ir(os.path.join(d, 'naplok', 'KULSO_b_itelet.tsv'),
           [['strong', 'ma', 'helyes', 'itelet']] +
           [['H8', 'Gen 8:1', 'Gen 8:3', 'jo'], ['H9', 'Gen 9:1', 'Gen 9:2', 'vitas'],
            ['H10', 'Gen 10:1', 'Gen 10:2', 'rossz']])
        ir(os.path.join(d, 'naplok', 'x_kerdes.md'), [['# kérdés']])
        ir(os.path.join(d, 'naplok', 'x_dontes.md'), [['| a |'], ['|---|'], ['| b |']])
        prof_ut = os.path.join(d, 'profilok.tsv')
        fej = ['profil', 'lanc', 'itelet', 'terkep', 'szotar', 'strong', 'ma', 'helyes', 'kulcs', 'meres', 'retegek',
               'befagy', 'join', 'md_oszlopok', 'megjegyzes']
        ir(prof_ut, [fej, ['p', 'l', 'itelet',
                           'jo => hiba || rossz => nem_hiba || valoszinu => nem_igazolt || vitas => ellentmondas', '=BDB',
                           'strong', 'ma', 'helyes', 'st:strong ; ref:ma', 'negyreteg', '', '', '', '', '']])
        prof = E.profilok(prof_ut)

        def jegy_sor(f, besorolas, profil='', rang='', ok='ok', szulo='', db=''):
            return {'fajl': f, 'besorolas': besorolas, 'profil': profil, 'rang': rang, 'ok': ok, 'szulo': szulo,
                    'iteletsor': db}
        jegy = [jegy_sor('naplok/KULSO_a_itelet.tsv', 'elszamolt', 'p', '10'),
                jegy_sor('naplok/KULSO_b_itelet.tsv', 'elszamolt', 'p', '20'),
                jegy_sor('naplok/x_kerdes.md', 'kizart'), jegy_sor('naplok/x_dontes.md', 'kizart')]
        fajlok = ['naplok/KULSO_a_itelet.tsv', 'naplok/KULSO_b_itelet.tsv', 'naplok/x_kerdes.md', 'naplok/x_dontes.md']
        jegy[2:3] = []                                     # x_kerdes nem jelölt (a név nem illeszkedik)
        all_(not E.jegyzek_hibak(d, jegy, prof, fajlok), 'szintetikus: a jó jegyzékre hiba: %s'
             % E.jegyzek_hibak(d, jegy, prof, fajlok))
        # rétegek a sorhoz Strong szerint
        retegek = {'H0001': 'JJJJ', 'H0002': 'RJJJ', 'H0003': 'RRRR', 'H0004': 'HHHH', 'H0006': 'JJ-J', 'H0007': 'RRRR',
                   'H0008': 'JJJJ'}

        def mero(sorok):
            return {s.azon(): (list(retegek.get(s.strong, '----')), '') for s in sorok if E.merheto(s)}
        sorok = E.szamol(d, jegy, prof, mero=mero)
        kap = {(s.tabla.split('KULSO_')[1][0], s.strong): (s.osztaly, s.alfaj) for s in sorok}
        vart = {('a', 'H0001'): ('bevitt', ''), ('a', 'H0002'): ('hianyzo', 'reszben'),
                ('a', 'H0003'): ('hianyzo', 'nincs_bevive'), ('a', 'H0004'): ('hianyzo', 'nem_merheto'),
                ('a', 'H0005'): ('kimaradt', 'nem_hiba'), ('a', 'H0006'): ('bevitt', ''),
                ('a', 'H0007'): ('kimaradt', 'nem_igazolt'), ('a', 'H0008'): ('kimaradt', 'felulirta'),
                ('a', 'H0009'): ('kimaradt', 'ellentmondas'), ('b', 'H0008'): ('bevitt', ''),
                ('b', 'H0009'): ('kimaradt', 'ellentmondas'), ('a', 'H0010'): ('kimaradt', 'ellentmondas'),
                ('b', 'H0010'): ('kimaradt', 'nem_hiba')}
        for k, v in vart.items():
            all_(kap.get(k) == v, 'szintetikus: %s: %s, várt %s' % (k, kap.get(k), v))
        # H és „-” soha nem jó
        all_(E.osztalyoz('hiba', 'negyreteg', list('HHHH'), '') == ('hianyzo', 'nem_merheto'), 'H bevittnek számít')
        all_(E.osztalyoz('hiba', 'negyreteg', list('----'), '') == ('hianyzo', 'nem_merheto'), 'csupa - bevittnek számít')
        all_(E.osztalyoz('hiba', 'negyreteg', list('JJHJ'), '') == ('bevitt', E.ADATBAN),
             'az adatban jó, megjelenítés nem mért: nem külön bevitt-alfaj')
        all_(E.osztalyoz('hiba', 'negyreteg', list('HJJJ'), '') == ('hianyzo', 'nem_merheto'), 'H adatréteg bevittnek számít')
        all_(E.osztalyoz('hiba', 'negyreteg', list('-HHH'), '') == ('hianyzo', 'nem_merheto'), 'mért adat nélkül bevitt')
        all_(E.osztalyoz('hiba', 'nincs', list('JJJJ'), '') == ('hianyzo', 'nem_merheto'), 'mérő nélkül bevitt')
        all_(E.osztalyoz('hiba', 'adat:glossza', list('-HHH'), 'J') == ('bevitt', E.ADATBAN), 'adat J nem adatban-bevitt')
        all_(E.osztalyoz('hiba', 'adat:glossza', list('-HHH'), 'H') == ('hianyzo', 'nem_merheto'), 'adat H bevitt')
        all_(E.osztalyoz('hiba', 'negyreteg', list('RRHR'), '', 'szotar_hu_javitas') == ('hianyzo', 'reszben'),
             'javítótáblában bent: nem részben')
        all_(E.osztalyoz('nem_igazolt', 'negyreteg', list('RRJR'), '') == ('hianyzo', 'reszben'),
             'nem igazolt, de bent: eltűnt')
        all_(E.osztalyoz('nem_igazolt', 'negyreteg', list('RRRR'), '') == ('kimaradt', 'nem_igazolt'), 'nem igazolt, nincs bent')
        all_(E.osztalyoz('mar_kezelt', 'negyreteg', list('HHHH'), '') == ('hianyzo', 'mar_kezelt_nincs_bent'),
             'mar_kezelt, mérés szerint nincs bent: nem hiányzó')
        all_(E.osztalyoz('mar_kezelt', 'negyreteg', list('RRHR'), '', 'bdb_forras_javitas') == ('hianyzo', 'reszben'),
             'mar_kezelt, de bent: eltűnt')
        # javítósor-egyezés: igehely, héber szórend, szövegcsere; hamis párok
        e = E.javitas_egyezik
        all_(e('Prov 21:18', 'Péld 21:28', '21:18', '21:28'), 'javítósor: könyv nélküli javítósor')
        all_(e('Lam 9:10', 'Ámós 9:10', 'JSir 9:10', 'Ámós 9:10'), 'javítósor: könyvcsere')
        all_(not e('Préd 12:14', 'Préd 12:4', '12:14', '24:14'), 'javítósor: más csere is egyezik')
        all_(not e('Józs 4:18', 'Jóel 4:18', 'Jer 4:18', 'Jóel 4:18'), 'javítósor: más könyv is egyezik')
        all_(e('אִם־אֵין לוֺ', 'לוֺ אִם־אֵין', 'אִם־אֵין לוֺ', 'לוֺ אִם־אֵין'), 'javítósor: héber szórend')
        all_(not e('אִם־אֵין לוֺ', 'לוֺ אִם־אֵין', 'לוֺ אִם־אֵין', 'אִם־אֵין לוֺ'), 'javítósor: fordított irány is egyezik')
        all_(e('Psalm Psa 34:1', 'Psa 34:1', 'Psalm Psa', 'Psa'), 'javítósor: kettőzött könyvnév')
        all_(e('Dan Dan 3:28', 'Dan 3:28', 'Dan', ''), 'javítósor: kettőzött előtag törlése')
        all_(e('Ez Ezek 16:47', 'Ezek 16:47', 'Ez 1 Chronicles', 'Ezek'), 'javítósor: összetett kettőzött előtag')
        all_(not e('Dan 3:28', 'Dan 3:29', 'Dan', ''), 'javítósor: üres új alak más cserénél egyezik')
        all_(E.osztalyoz('valami', 'nincs', list('----'), '')[0] == 'maradek', 'ismeretlen fajta nem maradék')

        # vesd_ossze: jó, majd rontva
        tarolt = [dict(zip(E.SOR_FEJ, r)) for r in E.sorok_tabla(sorok)[1:]]
        ujra = E.beolvasas(d, jegy, prof)
        all_(not E.vesd_ossze(ujra, tarolt), 'szintetikus: a jó tárolt sorokra hiba: %s' % E.vesd_ossze(ujra, tarolt))
        all_(E.vesd_ossze(ujra, tarolt[1:]), 'rontás: a kihagyott sor nem bukik')
        all_(E.vesd_ossze(ujra, tarolt + tarolt[:1]), 'rontás: a kétszer tárolt sor nem bukik')
        rossz = [dict(r) for r in tarolt]
        rossz[1]['osztaly'], rossz[1]['ok'] = 'bevitt', ''
        all_(E.vesd_ossze(ujra, rossz), 'rontás: a hamis bevitt nem bukik')
        rossz = [dict(r) for r in tarolt]
        rossz[0]['ok'] = 'egyeb'
        all_(E.vesd_ossze(ujra, rossz), 'rontás: az ismeretlen ok nem bukik')

        # 5. tétel: a rontott kimenetet a teljes visszaellenőrzés elkapja
        rontasok(d, jegy, prof, sorok, tarolt, mero)

        # ismeretlen ítéletérték -> maradék
        ir(os.path.join(d, 'naplok', 'KULSO_b_itelet.tsv'),
           [['strong', 'ma', 'helyes', 'itelet'], ['H8', 'Gen 8:1', 'Gen 8:3', 'talan']])
        s2 = E.szamol(d, jegy, prof, mero=mero)
        all_(any(s.osztaly == 'maradek' for s in s2), 'rontás: az ismeretlen ítéletérték nem maradék')
        all_(E.vesd_ossze(E.beolvasas(d, jegy, prof), tarolt), 'rontás: az ismeretlen ítéletérték nem bukik')
        # több cella a fejlécnél -> maradék
        ir(os.path.join(d, 'naplok', 'KULSO_b_itelet.tsv'),
           [['strong', 'ma', 'helyes', 'itelet'], ['H8', 'Gen 8:1', 'Gen 8:3', 'jo', 'plusz']])
        all_(any(s.osztaly == 'maradek' for s in E.szamol(d, jegy, prof, mero=mero)), 'rontás: a többlet cella nem maradék')
        # új, be nem sorolt jelölt fájl -> bukik
        ir(os.path.join(d, 'naplok', 'KULSO_uj.tsv'), [['a'], ['b']])
        all_(E.jegyzek_hibak(d, jegy, prof, fajlok + ['naplok/KULSO_uj.tsv']), 'rontás: a be nem sorolt fájl nem bukik')
        # tartalmi jelölés: itelet oszlop név nélkül is jelölt
        ir(os.path.join(d, 'naplok', 'akarmi.tsv'), [['a', 'itelet'], ['1', 'x']])
        all_(E.jelolt(d, 'naplok/akarmi.tsv'), 'rontás: az ítéletoszlopos tábla nem jelölt')
        # szülő-részhalmaz sérülése
        ir(os.path.join(d, 'naplok', 'KULSO_gy.tsv'), [['strong', 'ma'], ['H99', 'x']])
        all_(E.szulo_hibak(d, 'naplok/KULSO_gy.tsv', 'naplok/KULSO_a_itelet.tsv', 'strong,ma'),
             'rontás: a szülőben nem szereplő sor nem bukik')
    finally:
        shutil.rmtree(d, ignore_errors=True)


def rontasok(d, jegy, prof, sorok, tarolt, mero):
    """A tárolt sorok és az összesítő rontásai mind bukjanak."""
    def ossz(t):
        lanc = {(s.tabla, E.cella(s.sorkulcs())): s.lanc for s in sorok}
        ss = [E.Sor(tabla=r['tabla'], lanc=lanc[(r['tabla'], r['sorkulcs'])], osztaly=r['osztaly'], alfaj=r['ok'],
                    retegek=[r[n] for n in E.RETEGEK], jav=r['javitoreteg'], adat=r['adat']) for r in t]
        return E.osszesito_sorok(ss, jegy)

    jo_ossz = ossz(tarolt)
    all_(not E.visszaellenorzes(d, jegy, prof, tarolt, jo_ossz, mero)[1], 'rontás: a jó kimenetre hiba')

    def rontott(i, **valt):
        t = [dict(r) for r in tarolt]
        t[i].update(valt)
        return t
    i = next(n for n, r in enumerate(tarolt) if r['strong'] == 'H0002')          # hianyzo/reszben (RJJJ)
    hamis = rontott(i, osztaly='bevitt', ok='', angol='J')
    all_(E.visszaellenorzes(d, jegy, prof, hamis, jo_ossz, mero)[1], 'rontás: a hamis bevitt (régi összesítő) nem bukik')
    all_(E.visszaellenorzes(d, jegy, prof, hamis, ossz(hamis), mero)[1],
         'rontás: a következetesen átírt hamis bevitt nem bukik (az újramérés nem fog)')
    kitalalt = rontott(i, javitoreteg='szotar_hu_javitas')
    all_(E.visszaellenorzes(d, jegy, prof, kitalalt, ossz(kitalalt), mero)[1], 'rontás: a kitalált javitoreteg nem bukik')
    atirt = rontott(i, itelet='rossz')
    all_(E.visszaellenorzes(d, jegy, prof, atirt, jo_ossz, mero)[1], 'rontás: az átírt itelet cella nem bukik')
    elcsuszott = [list(r) for r in jo_ossz]
    k = elcsuszott[0].index('bevitt')
    elcsuszott[1][k] = str(int(elcsuszott[1][k]) + 1)
    all_(E.visszaellenorzes(d, jegy, prof, tarolt, elcsuszott, mero)[1], 'rontás: az elcsúszott összesítő nem bukik')


# (f) az ellenőri kör (naplok/ELSZAMOLAS_meres/ellenor.md) próbái, tételenként
def t1_d62(jegy, prof, sorok, tarolt):
    """D62: az írható sor nem marad `kimaradt / nem_igazolt` vagy `eldontetlen`."""
    irhato = {(r['strong'], r['sorszam'], r['elof'], r['mai'])
              for r in E.tsv_dict(os.path.join(E.REPO, 'naplok/KOZVETETT_TANU_meres/l11_irhato.tsv'))}
    t = {(r['tabla'], r['sorkulcs']): r for r in tarolt}
    rossz, db = [], collections.Counter()
    for s in sorok:
        r = t[(s.tabla, E.cella(s.sorkulcs()))]
        c = s.cellak
        d62 = (s.profil == 'szorend_l11' and c.get('dontes') in ('csak Sefaria: csere', 'csak vers: csere')
               and (c.get('strong'), c.get('sorszam'), c.get('elofordulas'), c.get('mai')) in irhato) \
            or (s.profil == 'bdb_kozvetett_hiv' and c.get('dontes', '').startswith('gyanús')) \
            or (s.profil == 'l12_betu' and s.ertek in ('csak_sefaria', 'csak_vers'))
        if d62:
            db[s.profil] += 1
            if r['osztaly'] == 'kimaradt' and r['ok'] != 'felulirta' and r['ok'] != 'ellentmondas':
                rossz.append((s.azon(), r['ok']))
    all_(not rossz, 'D62: %d írható sor kimaradt, pl. %s' % (len(rossz), rossz[:3]))
    all_(db['bdb_kozvetett_hiv'] == 44, 'D62: a közvetett igehely nem 44: %d' % db['bdb_kozvetett_hiv'])
    l12 = collections.Counter(s.ertek for s in sorok if s.profil == 'l12_betu')
    all_((l12['ket_tanu'], l12['csak_sefaria'], l12['csak_vers']) == (9, 20, 9),
         'D62: a betűcsere nem 9 + 20 + 9 (a KOZVETETT_TANU jelentés 38 írható sora): %s' % dict(l12))
    for fajta, vart in (('HHHH', ('hianyzo', 'd62_vak_minta')), ('RRRR', ('hianyzo', 'd62_vak_minta')),
                        ('RRJR', ('hianyzo', 'reszben')), ('JJJJ', ('bevitt', ''))):
        all_(E.osztalyoz('vak_mintara', 'negyreteg', list(fajta), '') == vart, 'D62: %s -> nem %s' % (fajta, vart))


def ures_bdb_tablak(d):
    """A BDB-javítóréteg táblái egy-egy semleges (H9999) sorral: a hiányzó és a csak fejléces tábla hiba."""
    ir(os.path.join(d, 'adat', 'bdb_forras_javitas.tsv'),
       [['strong', 'sorszam', 'forras_alak', 'javitott_alak', 'allapot'], ['H9999', '1', 'x', 'y', 'javitva']])
    ir(os.path.join(d, 'adat', 'szotar_hu_javitas.tsv'),
       [['szotar', 'strong', 'kulcs', 'hibas_alak', 'javitott_alak'], ['BDB', 'H9999', '1', 'x', 'y']])
    ir(os.path.join(d, 'adat', 'bdb_igehely_javitas.tsv'),
       [['strong', 'forras_hivatkozas', 'javitott_hivatkozas', 'allapot'], ['H9999', 'x', 'y', 'javitva']])
    ir(os.path.join(d, 'adat', 'bdb_szakasz_hu.tsv'), [['strong', 'sorszam', 'szoveg_hu'], ['H9999', '1', 'x']])


def bukik(hiv, rel, mit):
    """A `hiv` hibával álljon meg, és a hiba nevezze meg a `rel` táblát."""
    try:
        hiv()
    except (FileNotFoundError, ValueError) as e:
        all_(rel in str(e), '%s: a hiba nem nevezi meg a táblát: %s' % (mit, e))
    else:
        all_(False, '%s: a %s csendben lefut' % (mit, rel))


def fajl_allapot(ut, allapot):
    """'nincs' | 'ures' (0 bájt) | 'fejlec' (csak fejléc) | 'sor' (egy adatsorral)."""
    if os.path.exists(ut):
        os.remove(ut)
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    if allapot != 'nincs':
        ir(ut, {'ures': [], 'fejlec': [['strong', 'a', 'b']], 'sor': [['strong', 'a', 'b'], ['H9999', '1', '2']]}[allapot])


ROSSZ_ALLAPOTOK = ('nincs', 'ures', 'fejlec')


def hianyzo_tabla(jegy, prof, sorok, tarolt):
    """A hiányzó, az üres és a csak fejléces kötelező tábla hiba; csak a név szerint megszűnt tábla hiányozhat, ha minden
    utódja adatsorral áll (kiírt jelzéssel), és csak a név szerint kivett tábla állhat csak fejléccel."""
    d = tempfile.mkdtemp(prefix='elszamolas_hiany_')
    try:
        sys.path.append(os.path.join(E.REPO, 'eszkozok'))
        import folt_kapu
        all_(E.MEGSZUNT_TABLAK == folt_kapu.MEGSZUNT_TABLAK, 'hiány: a folt-kapu és az elszámolás megszűnt táblái eltérnek')
        megszunt = 'adat/bdb_forras_javitas.tsv'
        all_(set(E.MEGSZUNT_TABLAK) == {megszunt}, 'hiány: a megszűnt táblák listája: %s' % sorted(E.MEGSZUNT_TABLAK))
        utodok = folt_kapu.MEGSZUNT_TABLAK[megszunt]

        def ut(rel):
            return os.path.join(d, *rel.split('/'))
        for u in utodok:
            fajl_allapot(ut(u), 'sor')
        ctx, ki = E.Kornyezet(d), io.StringIO()
        with contextlib.redirect_stderr(ki):
            all_(ctx.tabla(megszunt) == [] and ctx.tabla(megszunt) == [], 'hiány: a megszűnt tábla nem üres')
        all_(ki.getvalue().count('JELZÉS') == 1 and megszunt in ki.getvalue(),
             'hiány: a megszűnt tábláról nem pontosan egy jelzés: %r' % ki.getvalue())
        for u in utodok:                                                 # a megszűnt tábla utódai
            for allapot in ROSSZ_ALLAPOTOK:
                fajl_allapot(ut(u), allapot)
                with contextlib.redirect_stderr(io.StringIO()):
                    bukik(lambda: E.Kornyezet(d).tabla(megszunt), u, 'hiány: az utód „%s”' % allapot)
                fajl_allapot(ut(u), 'sor')
        rel = 'adat/nincs_ilyen.tsv'                                     # bármely más tábla, minden hívási úton
        for allapot in ROSSZ_ALLAPOTOK:
            fajl_allapot(ut(rel), allapot)
            for mit, hiv in (('tabla', lambda: E.Kornyezet(d).tabla(rel)),
                             ('index', lambda: E.Kornyezet(d).index(rel, ('a',), 'b')),
                             ('halmaz', lambda: E.Kornyezet(d).halmaz(rel + '#a=b'))):
                bukik(hiv, rel, 'hiány: %s „%s”' % (mit, allapot))
        lsj = 'konkordancia/LSJ_teljes.tsv'
        for allapot in ROSSZ_ALLAPOTOK:
            fajl_allapot(ut(lsj), allapot)
            bukik(lambda: E.Kornyezet(d).lsj('G0001'), lsj, 'hiány: lsj „%s”' % allapot)
        kivett = 'adat/sece_javitas.tsv'
        all_(set(E.CSAK_FEJLECES_LEHET) == {kivett}, 'hiány: a csak fejléces kivételek: %s' % sorted(E.CSAK_FEJLECES_LEHET))
        fajl_allapot(ut(kivett), 'fejlec')
        all_(E.Kornyezet(d).tabla(kivett) == [], 'hiány: a kivett, csak fejléces tábla nem üres')
        for allapot in ('nincs', 'ures'):
            fajl_allapot(ut(kivett), allapot)
            bukik(lambda: E.Kornyezet(d).tabla(kivett), kivett, 'hiány: a kivett tábla „%s”' % allapot)
        import jelentes
        rel = 'naplok/TANU_meres/igehely.tsv'
        for allapot in ROSSZ_ALLAPOTOK:
            fajl_allapot(ut(rel), allapot)
            bukik(lambda: jelentes.kerdesek(d, [], []), rel, 'hiány: jelentés „%s”' % allapot)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def t9_megszunt_jelentes(jegy, prof, sorok, tarolt):
    """A megszűnt javítótábla mellett a jelentés „nem mért”-et ír, nem 0 sort; a régi fán (a tábla megvan) a darabot."""
    import jelentes
    d = tempfile.mkdtemp(prefix='elszamolas_megszunt_')
    try:
        ures_bdb_tablak(d)
        ir(os.path.join(d, 'adat', 'bdb_szakaszok.tsv'), [['strong', 'sorszam', 'szoveg'], ['H9999', '1', 'x']])
        cim, megszunt = '### Nem eldöntött javítósor-megfeleltetés', 'adat/bdb_forras_javitas.tsv'
        regi = '\n'.join(jelentes.masodik_kor_szakasz(d, [], 'scope=%s')).split(cim)[1]
        all_('0 sor:' in regi and 'Tárgytalan' not in regi, 'megszűnt: a meglévő táblánál nincs darab: %s' % regi)
        os.remove(os.path.join(d, *megszunt.split('/')))
        with contextlib.redirect_stderr(io.StringIO()) as ki:
            uj = '\n'.join(jelentes.masodik_kor_szakasz(d, [], 'scope=%s')).split(cim)[1]
        all_('Tárgytalan, nem mért' in uj and '0 sor' not in uj and 'scope=adat/bdb_szakaszok.tsv' in uj,
             'megszűnt: a jelentés nem nevezi meg, hogy nem mért: %s' % uj)
        all_('JELZÉS' in ki.getvalue(), 'megszűnt: nincs jelzés a stderr-en')
    finally:
        shutil.rmtree(d, ignore_errors=True)


def t8_regi_hely(jegy, prof, sorok, tarolt):
    """A kihagyott-listában nem hiba a sor, ha a régi igehely a héber számozásban létezik, és a Strong-szó ott áll."""
    ctx = E.Kornyezet(E.REPO)

    def jo(strong, ma):
        return E.regi_hely_jo(E.Sor(strong=strong, ma=ma), ctx)
    all_(jo('H3207', 'Joel 4:3'), 'régi hely: a jó héber számozású hely nem jó')
    all_(not jo('H0001', 'Joel 4:3'), 'régi hely: más Strong-szóra is jó')
    all_(not jo('H3207', 'Joel 4:99'), 'régi hely: nem létező versre is jó')
    all_(not jo('H3207', '4:3'), 'régi hely: könyv nélküli hivatkozásra is jó')
    ss = [s for s in sorok if s.tabla.endswith('F241_BDB_kihagyott_2026-12-19.tsv')]
    tobbszor = [s for s in ss if s.ertek == 'tobbszor_all_a_szakaszban']
    all_(len(tobbszor) == 3 and all(s.fajta == 'nem_hiba' for s in tobbszor),
         'régi hely: a `tobbszor_all` sorok nem mind „nem hiba”: %s' % [(s.strong, s.ma, s.fajta) for s in tobbszor])
    akadaly = [s for s in ss if s.ertek in ('nem_all_a_magyarban', 'nem_fej_vers_alak')]
    all_(len(akadaly) == 97 and not any(s.fajta == 'nem_hiba' for s in akadaly),
         'régi hely: akadály-sor is „nem hiba”: %d sor' % len(akadaly))


def t2_szakasz(jegy, prof, sorok, tarolt):
    """A javítósor ugyanarra a szakaszra szóljon; a két szakaszolás eltérését a javítótábla számozása oldja fel."""
    d = tempfile.mkdtemp(prefix='elszamolas_szakasz_')
    try:
        ures_bdb_tablak(d)
        ir(os.path.join(d, 'adat', 'bdb_szakaszok.tsv'), [['strong', 'sorszam', 'szoveg'], ['H0001', '2', 'see Gen 1:1'],
                                                        ['H0001', '3', 'see Gen 1:1'], ['H0002', '3', 'see Gen 1:1']])
        ir(os.path.join(d, 'adat', 'bdb_forras_javitas.tsv'),
           [['strong', 'sorszam', 'forras_alak', 'javitott_alak', 'allapot'], ['H0001', '3', 'Gen 1:1', 'Gen 1:2', 'javitva'],
            ['H0002', '3', 'Gen 1:1', 'Gen 1:2', 'javitva']])
        ctx = E.Kornyezet(d)

        def jav(strong, szakasz):
            return E.javitoreteg(E.Sor(strong=strong, szotar='BDB', ma='Gen 1:1', helyes='Gen 1:2', szakasz=szakasz,
                                       cellak={}), ctx)
        all_(jav('H0001', '2') == '', 'szakasz: más szakasz javítósora egyezik')
        all_(jav('H0001', '3') == 'bdb_forras_javitas', 'szakasz: a saját szakasz javítósora nem egyezik')
        all_(jav('H0002', '2') == 'bdb_forras_javitas', 'szakasz: az eltérő számozású sor (ma csak a 3.-ban) nem egyezik')
        ir(os.path.join(d, 'adat', 'bdb_forras_javitas.tsv'),
           [['strong', 'sorszam', 'elofordulas', 'forras_alak', 'javitott_alak', 'allapot'],
            ['H0001', '3', '1', 'Gen 1:1', '', 'jelolt_marad'], ['H0001', '3', '2', 'Gen 1:1', 'Gen 1:2', 'javitva']])
        ctx = E.Kornyezet(d)
        all_(jav('H0001', '3') == '', 'szakasz: a nyitottnak jelölt hely más előfordulás javítósorától bent van')
    finally:
        shutil.rmtree(d, ignore_errors=True)
    t = {(r['strong'], r['ma'], r['tabla'].split('/')[-1]): r for r in tarolt}
    r = t.get(('H0637', 'כִּי אַף', 'szorend.tsv'))
    all_(r and r['javitoreteg'] == '' and r['ok'] != 'reszben', 'szakasz: H0637 5. szakasz a 8. javítósorától részben: %s' % r)


def t3_bdb_mutato(jegy, prof, sorok, tarolt):
    """A KI23.5 mutatója: a `részben` kettébontva; a jelentés mindhárom hiányzó-alfajt kéri."""
    ss = [E.Sor(osztaly='hianyzo', alfaj='reszben', retegek=list(v)) for v in ('RRJR', 'RRRR', 'RRHH')]
    ss.append(E.Sor(osztaly='hianyzo', alfaj='nincs_bevive', retegek=list('RRRR')))
    all_(E.reszben_bontas(ss) == (1, 2), 'mutató: a részben bontása: %s' % (E.reszben_bontas(ss),))
    with open(os.path.join(E.REPO, E.KI_MAPPA, 'JELENTES.md'), encoding='utf-8') as f:
        j = f.read()
    for x in ('a javítóréteg elfedi', 'semelyik mért réteg nem jó', '`nincs_bevive` + `reszben` + `nem_merheto`'):
        all_(x in j, 'mutató: a jelentésben nincs: %s' % x)


def t4_mar_kezelt(jegy, prof, sorok, tarolt):
    """A mérés szerint be nem vitt „már kezelt” hiányzó; a nem létező versek számolhatók."""
    all_(not [r for r in tarolt if r['osztaly'] == 'kimaradt' and r['itelet'] == 'mar_kezelt' and r['ok'] != 'felulirta'],
         'mar_kezelt: maradt kimaradt sor')
    all_(any(r['strong'] == 'H4421' and r['ma'] == 'Judg 22:35' and r['osztaly'] == 'hianyzo' for r in tarolt),
         'mar_kezelt: H4421 Judg 22:35 nem hiányzó')
    v = E.vers_keszlet(E.REPO)
    for k in (('Bír', 22, 35), ('Jer', 58, 8), ('Hab', 63, 1)):
        all_(k not in v, 'vers: a nem létező %s szerepel' % (k,))
    for k in (('Bír', 21, 1), ('Zsolt', 3, 9), ('Jóel', 4, 1), ('Jóel', 3, 1), ('Mt', 1, 1)):
        all_(k in v, 'vers: a létező %s hiányzik' % (k,))
    n = E.nem_letezo_versek(sorok, v)
    all_(('H4421', 'Bír 22:35') in n, 'vers: a H4421 Bír 22:35 nincs a nem létezők közt')


def t6_azonos(jegy, prof, sorok, tarolt):
    """A javítás előtti értékkel azonos javaslat nem hiba és nem bevitt."""
    t = {(r['tabla'], r['sorkulcs']): r['osztaly'] for r in tarolt}      # a tárolt cella csonkolt: a teljes érték számít
    rossz = [s for s in sorok if s.lanc != 'karoli_lemma' and s.ma and t[(s.tabla, E.cella(s.sorkulcs()))] != 'kimaradt'
             and E.elemzo.normalizal(s.ma) == E.elemzo.normalizal(s.helyes)]
    all_(not rossz, 'azonos: %d bevitelre való sorban ma == helyes, pl. %s' % (
        len(rossz), [(s.strong, s.ma[:40]) for s in rossz[:3]]))
    r = [x for x in tarolt if x['strong'] == 'H6994' and x['ma'] == 'Neh 7:65' and x['helyes'] == 'Neh 7:65']
    all_(r and all(x['osztaly'] == 'kimaradt' for x in r), 'azonos: H6994 Neh 7:65 nem kimaradt: %s' % r)
    r = [x for x in tarolt if x['tabla'].startswith('naplok/KULSO_CODEX_karoli_') and x['ma'] == 'hoztok']
    all_(r and all(x['osztaly'] == 'kimaradt' for x in r), 'azonos: a Károli „hoztok” (eddig is „hoz”) bevitt')


def t7_jelolt(jegy, prof, sorok, tarolt):
    """A három korábban kimaradó tábla jelölt, és besorolt."""
    jegyzekben = {j['fajl']: j for j in jegy}
    for f in ('naplok/BDB_KONYVFELOLDAS_csere.tsv', 'naplok/BDB_KONYVFELOLDAS_kezi.tsv',
              'naplok/GLOSSZA_FORDITAS_atnezes.tsv'):
        all_(E.jelolt(E.REPO, f), 'jelölt-szabály: nem jelölt: %s' % f)
        all_(f in jegyzekben, 'jelölt-szabály: nincs a jegyzékben: %s' % f)


# (g) a 2. ellenőri kör (ellenor.md „2. kör”) próbái
def k2_nyitott(jegy, prof, sorok, tarolt):
    """A záró írásjellel nyitott sor mellett az ugyanott álló `javitva` sor számít; a kétséges hely nem döntött."""
    d = tempfile.mkdtemp(prefix='elszamolas_nyitott_')
    try:
        ures_bdb_tablak(d)
        fej = ['strong', 'sorszam', 'elofordulas', 'forras_alak', 'javitott_alak', 'allapot']
        ir(os.path.join(d, 'adat', 'bdb_szakaszok.tsv'), [['strong', 'sorszam', 'szoveg'], ['H9999', '1', 'x']])

        def jav(ma, el, *sorai):
            ir(os.path.join(d, 'adat', 'bdb_forras_javitas.tsv'), [fej] + [['H0001', '5'] + list(x) for x in sorai])
            s = E.Sor(strong='H0001', szotar='BDB', ma=ma, helyes='גד אב', szakasz='5', cellak={'elofordulas': el})
            return E.javitoreteg(s, E.Kornyezet(d))
        marad, kesz = ['1', 'אב גד,', '', 'jelolt_marad'], ['1', 'אב גד', 'גד אב', 'javitva']
        all_(jav('אב גד,', '1', marad, kesz) == 'bdb_forras_javitas', 'nyitott: a záró írásjeles pár javítása nem látszik')
        all_(jav('אב גד,', '', marad, kesz) == 'bdb_forras_javitas', 'nyitott: előfordulás nélkül sem látszik')
        all_(jav('אב גד,', '1', marad, ['2', 'אב גד', 'גד אב', 'javitva']) == '',
             'nyitott: más előfordulás javítósora számít')
        all_(jav('אב גד,', '2', marad, ['2', 'אב גד,', '', 'jelolt_marad'], ['2', 'אב גד', 'גד אב', 'javitva']) == '',
             'nyitott: a kétszer álló, egyszer javított futamot eldöntöttük')
    finally:
        shutil.rmtree(d, ignore_errors=True)
    t = {(r['tabla'].split('/')[-1], r['sorkulcs'].split(' ')[0]): r for r in tarolt}
    vart = [('l11_dontes.tsv', n) for n in (497, 1667, 3342, 5244, 6370, 6400, 7085)] + [('szorend_202.tsv', 93)]
    rossz = [(f, n, t[(f, 'L%d' % n)]['ok']) for f, n in vart if t[(f, 'L%d' % n)]['javitoreteg'] != 'bdb_forras_javitas'
             or t[(f, 'L%d' % n)]['osztaly'] == 'kimaradt']
    all_(not rossz, 'nyitott: %d valódi javított sor kimaradt, pl. %s' % (len(rossz), rossz[:3]))
    ures = [n for n in (2675, 2921, 3701, 5863) if t[('l11_dontes.tsv', 'L%d' % n)]['javitoreteg'] != 'bdb_forras_javitas']
    all_(not ures, 'nyitott: üres javitoreteg: %s' % ures)
    all_(t[('l11_dontes.tsv', 'L6395')]['javitoreteg'] == '', 'nyitott: a H6212 kétséges sort eldöntöttük')
    with open(os.path.join(E.REPO, E.KI_MAPPA, 'JELENTES.md'), encoding='utf-8') as f:
        j = f.read()
    all_('L6395 H6212' in j.split('### Nem eldöntött javítósor-megfeleltetés')[-1].split('\n## ')[0],
         'nyitott: a H6212 kétséges sor nincs megnevezve a jelentésben')


def k2_nem_letezo(jegy, prof, sorok, tarolt):
    """Minden lánc BDB-szótárú sora számít; a tárolt lista a tárolt sorokból újraszámolva egyezik."""
    s = [E.Sor(lanc=x, szotar='BDB', strong='H0001', ma='Gen 99:1') for x in ('f34', 'bdb_igehely', 'kivetel')]
    n = E.nem_letezo_versek(s, {('1Móz', 1, 1)})
    all_(sum(map(len, n.values())) == 3, 'nem létező: a BDB-láncokon kívüli BDB-sor nem számít: %s' % dict(n))
    n = E.nem_letezo_versek(sorok, E.vers_keszlet(E.REPO))
    all_(('H0411', '5Móz 93:3') in n and any(s.lanc == 'f34' for s in n[('H0411', '5Móz 93:3')]),
         'nem létező: a H0411 5Móz 93:3 F34-sora nem számít')
    t = {(r['tabla'], r['sorkulcs']): r for r in tarolt}

    def mind_kimaradt(ss):
        rs = [t[(x.tabla, E.cella(x.sorkulcs()))] for x in ss]
        return all(r['osztaly'] == 'kimaradt' and not r['javitoreteg'] for r in rs)
    vart = {k for k, ss in n.items() if mind_kimaradt(ss)}
    lista = {(r['strong'], r['igehely']) for r in E.tsv_dict(os.path.join(E.REPO, E.KI_MAPPA, 'nem_letezo_vers.tsv'))}
    all_(vart == lista, 'nem létező: a tárolt lista %d, újraszámolva %d kulcs' % (len(lista), len(vart)))


def k2_felulir(jegy, prof, sorok, tarolt):
    """Más szakasz vagy előfordulás sora nem ír felül."""
    def par(sz_a, el_a, sz_b, el_b):
        a = E.Sor(tabla='a', n=1, lanc='l', rang=1, kulcs=('k',), fajta='hiba', elofajta='hiba', szakasz=sz_a,
                  cellak={'elofordulas': el_a})
        b = E.Sor(tabla='b', n=2, lanc='l', rang=2, kulcs=('k',), fajta='hiba', elofajta='hiba', szakasz=sz_b,
                  cellak={'elofordulas': el_b})
        E.felulirasok([a, b])
        return a.fajta
    all_(par('24', '1', '8', '1') == 'hiba', 'felülírás: más szakasz sora felülír')
    all_(par('8', '2', '8', '1') == 'hiba', 'felülírás: más előfordulás sora felülír')
    all_(par('8', '1', '8', '1') == 'felulirta', 'felülírás: a saját hely sora nem ír felül')
    all_(par('8', '1', '', '') == 'felulirta', 'felülírás: hely nélküli sor nem ír felül')
    azon = {s.azon(): s for s in sorok}
    rossz = []
    for s in sorok:
        m = re.match(r'(?:felülírta|ellentmond): (\S+#\d+)', s.indok)
        if m and s.fajta in ('felulirta', 'ellentmondas') and not E.ugyanaz_a_hely(s, azon[m.group(1)]):
            rossz.append((s.azon(), m.group(1)))
    all_(not rossz, 'felülírás: %d sort más hely sora ír felül, pl. %s' % (len(rossz), rossz[:3]))


def k2_jelentes(jegy, prof, sorok, tarolt):
    """Apróságok: nincs `%%` a jelentésben; a kérdések sorrendben számozottak."""
    with open(os.path.join(E.REPO, E.KI_MAPPA, 'JELENTES.md'), encoding='utf-8') as f:
        j = f.read()
    all_('%%' not in j, 'jelentés: `%%` áll benne')
    k = [int(x) for x in re.findall(r'^(\d+)\. ', j.split('## 9. Kérdések a kapitánynak')[1].split('\n## ')[0], re.M)]
    all_(k == list(range(1, len(k) + 1)), 'jelentés: a kérdések számozása: %s' % k)


def lsj_beiras_utan(jegy, prof, sorok, tarolt):
    """KI23.3: a beírt LSJ-cellának a régi (`ma`) alakja a `lsj` / `lsj_uritett` naplóból jön; nem illő naplónál hiba."""
    d = tempfile.mkdtemp(prefix='elszamolas_lsj_')
    try:
        def cellak(g1, g2):
            ir(os.path.join(d, 'konkordancia', 'LSJ_teljes.tsv'),
               [['Strong_padded', 'Teljes_szocikk'], ['G0001', g1], ['G0002', g2]])

        def naplo(lanc, strong, regi, uj):
            ut = os.path.join(d, 'naplok', 'BEOLVASZTAS', lanc, 'naplo.tsv')
            sor = dict(azon=lanc + '-00001', lanc=lanc, fajta='csere', tabla='konkordancia/LSJ_teljes.tsv',
                       kulcs='Strong_padded=' + strong, mezo='Teljes_szocikk', pozicio='0', regi=regi, uj=uj, ok='t',
                       tanuk='-', indok='t', proveniencia='manual', vonatkozik='')
            oszlopok = E.beolvasztasi_naplo.NAPLO_OSZLOPOK
            ir(ut, [['# BEOLVASZTÁSI NAPLÓ | lanc=%s | alap=%s' % (lanc, 'a' * 40)], list(oszlopok),
                    [sor[o] for o in oszlopok]])
        ir(os.path.join(d, 'adat', 'lsj_forras_javitas.tsv'),
           [['strong', 'jelzes', 'szoveg'], ['G0001', '', 'uj jelentes helyes'], ['G0002', '', 'x']])
        cellak('uj jelentes helyes', '')
        all_(E.Kornyezet(d).lsj('G0001') == ('', ''), 'lsj napló nélkül: a beírt cellának nincs régi alakja')
        naplo('lsj', 'G0001', 'uj jelentes hibas', 'uj jelentes helyes')
        naplo('lsj_uritett', 'G0002', 'potszoveg', '')
        ctx = E.Kornyezet(d)
        all_(ctx.lsj('G0001') == ('hibas', 'helyes'), 'lsj beírás után: %s' % (ctx.lsj('G0001'),))
        all_(ctx.lsj('G0002')[0] == 'potszoveg', 'lsj kiürítés után: %s' % (ctx.lsj('G0002'),))
        cellak('kezzel atirt', '')
        try:
            E.Kornyezet(d).lsj('G0001')
            all_(False, 'lsj: a cellára nem illő napló nem hiba')
        except ValueError:
            pass
    finally:
        shutil.rmtree(d, ignore_errors=True)


TETELEK = (lsj_beiras_utan, hianyzo_tabla, t1_d62, t2_szakasz, t3_bdb_mutato, t4_mar_kezelt, t6_azonos, t7_jelolt,    # az 5. a `rontasok`
           k2_nyitott, k2_nem_letezo, k2_felulir, k2_jelentes,
           t8_regi_hely, t9_megszunt_jelentes)


# (e) független próba: javítások, amelyekről a git-történetből tudható, hogy az adatban vannak (proba.py)
def proba(jegy, prof):
    ered = P.merj(jegy, prof)
    all_(len(ered) >= 20 and len({p['lanc'] for p, _k in ered}) >= 5, 'próba: kevesebb mint 20 sor vagy 5 lánc')
    rossz = [(p['lanc'], p['strong'], p['ma'], p['vart'], k) for p, k in ered if not P.jo(p, k)]
    all_(not rossz, 'független próba: %d/%d sor nem látszik, pl. %s' % (len(rossz), len(ered), rossz[:4]))


# (d) valódi próbahelyek a rögzített állapoton: a mérés a c666ad894-en, így az adat későbbi javítása nem érinti
VALODI = {   # (tábla vége, Strong, ma): (osztály, alfaj/okkód)
    # a B78 cseréli (1Sám → Ézs), de a cikk a héber 3:26-ot írja a Károli 3:27 helyett, és a nyers adat rossz
    ('probahelyek.tsv', 'H0056', '1Sám 3:26'): ('hianyzo', 'reszben'),
    ('probahelyek.tsv', 'H8034', '1Móz 26:35'): ('hianyzo', 'nincs_bevive'),    # nincs javítótáblás sora
    ('probahelyek.tsv', 'H0423', '1Móz 24:11'): ('hianyzo', 'reszben'),        # a cikk javítótáblából jó
    ('probahelyek.tsv', 'G0890', 'Fil 1:11'): ('hianyzo', 'nincs_bevive'),
    ('probahelyek.tsv', 'G2671', 'עָלָה'): ('hianyzo', 'reszben'),             # adat/sece_javitas.tsv
    ('probahelyek.tsv', 'G0092', 'חָמַם'): ('hianyzo', 'reszben'),
    ('probahelyek.tsv', 'G0153', 'This entry is a name…'): ('hianyzo', 'reszben'),
    ('probahelyek.tsv', 'H8034', '1Móz 13:4'): ('kimaradt', 'nem_hiba'),
}


def valodi(jegy, prof):
    sorok = E.beolvasas(E.REPO, [j for j in jegy if j['fajl'].endswith('probahelyek.tsv')], prof)
    import allapot
    E.javitoreteg_merj(sorok, E.Kornyezet(allapot.gyoker('c666ad894')))
    E.rangsorol(sorok, E.negyreteg_meres(sorok, allapot_nev='c666ad894'))
    kap = {(s.tabla.split('_')[-1], s.strong, s.ma): (s.osztaly, s.alfaj) for s in sorok}
    for k, v in VALODI.items():
        all_(kap.get(k) == v, 'valódi próbahely %s: %s, várt %s' % (k, kap.get(k), v))


def valodi_tarolt(sorok, tarolt):
    """Kézzel ellenőrzött valódi sorok a tárolt elszámolásban (csak a táblák tartalmától függnek)."""
    def keres(tabla, strong, ma):
        return [r for r in tarolt if r['tabla'].endswith(tabla) and r['strong'] == strong and r['ma'] == ma]
    for tabla, strong, ma, vart in (
            ('sece_besorolas/dontesek.tsv', 'G0093', 'אַוָּה', ('kimaradt', 'felulirta')),
            ('KULSO_CODEX_SECE_elso_kez_betucsere_itelet_2026-12-15.tsv', 'G0093', 'אַוָּה', ('kimaradt', 'felulirta')),
            ('THAYER_DONTESEK/elveszett_elem.tsv', 'G0080', ', ;', ('kimaradt', 'eldontetlen'))):
        r = keres(tabla, strong, ma)
        all_(r and all((x['osztaly'], x['ok']) == vart for x in r),
             'valódi sor %s %s: %s, várt %s' % (tabla, strong, [(x['osztaly'], x['ok']) for x in r], vart))


def teljes(jegy, prof, tarolt):
    sorok = E.szamol(E.REPO, jegy, prof, mero=lambda ss: E.negyreteg_meres(ss, naplo=lambda m: print(m, flush=True)))
    uj = [dict(zip(E.SOR_FEJ, r)) for r in E.sorok_tabla(sorok)[1:]]
    k = {(r['tabla'], r['sorkulcs']): r for r in tarolt}
    elter = [r for r in uj if any(r[f] != k.get((r['tabla'], r['sorkulcs']), {}).get(f) for f in
                                  ('osztaly', 'ok', 'angol', 'magyar', 'cikk', 'olvaso', 'adat'))]
    all_(not elter, 'teljes: %d sor eltér a tárolttól, pl. %s' % (
        len(elter), [(r['tabla'], r['sorkulcs']) for r in elter[:5]]))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--teljes', action='store_true')
    a = p.parse_args()
    jegy, prof, sorok, tarolt = teljesseg_es_ujraparszolas()
    szintetikus()
    valodi(jegy, prof)
    valodi_tarolt(sorok, tarolt)
    proba(jegy, prof)
    for tetel in TETELEK:
        try:
            tetel(jegy, prof, sorok, tarolt)
        except Exception as e:                  # egy tétel próbájának hibája nem nyeli el a többit
            all_(False, '%s: %s: %s' % (tetel.__name__, type(e).__name__, str(e)[:200]))
    if a.teljes:
        teljes(jegy, prof, tarolt)
    for h in HIBAK:
        print('HIBA: ' + h)
    print('elszámolás-teszt: %s (%d ítéletsor, %d hiba)' % ('OK' if not HIBAK else 'BUKÁS', len(sorok), len(HIBAK)))
    return 1 if HIBAK else 0


if __name__ == '__main__':
    sys.exit(main())
