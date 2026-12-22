#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A KI22.11 elszámolás tesztje: (a) teljesség, (b) a táblák újraparszolása a tárolt sorok.tsv-vel, (c) szintetikus és
rontási próbák, (d) valódi próbahelyek a rögzített c666ad894 állapoton. `--teljes`: a teljes újramérés és a tárolt
rétegértékek összevetése (percek). Helyi fájltól nem függ."""
import argparse
import collections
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
    sorok = E.beolvasas(E.REPO, jegy, prof)
    h = E.vesd_ossze(sorok, tarolt)
    all_(not h, 'újraparszolás: %d eltérés, pl. %s' % (len(h), h[:5]))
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
        all_(E.osztalyoz('mar_kezelt', 'negyreteg', list('HHHH'), '') == ('kimaradt', 'mar_kezelt'), 'mar_kezelt üresen')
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


# (e) független próba: javítások, amelyekről a git-történetből (proba.tsv `bizonyitek`) tudható, hogy az adatban
# vannak; a számlálónak látnia kell őket. Az adatállapot a rögzített PROBA_ALLAPOT, így a későbbi javítás nem érinti.
PROBA_ALLAPOT = '035ef16e7'
RANG = {'bevitt/': 6, 'bevitt/' + E.ADATBAN: 5, 'hianyzo/reszben': 4, 'hianyzo/nincs_bevive': 3, 'hianyzo/nem_merheto': 2}


def proba_kulcs_egyezik(s, p):
    norm = E.kulcs_norm
    if p['lanc'] != s.lanc:
        return False
    if s.lanc == 'karoli_lemma':
        return (s.ma, s.helyes) == (p['ma'], p['helyes'])
    if s.lanc == 'homonim':
        heber = s.cellak.get('heber_strong') or (re.findall(r'H\d+', s.cellak.get('sor', '')) or [''])[0]
        return (s.strong, heber) == (p['strong'], p['ma'])
    if s.lanc == 'glossza':
        return (s.strong, s.cellak.get('entry_id'), s.helyes) == (p['strong'], p['ma'], p['helyes'])
    if s.lanc == 'lsj':
        return s.strong == p['strong']
    return (s.strong, norm(s.ma), norm(s.helyes)) == (p['strong'], norm(p['ma']), norm(p['helyes']))


def proba_merj(jegy, prof):
    """[(próbasor, legjobb osztály/alfaj a kulcs összes ítéletsorán)]."""
    import allapot
    probak = E.tsv_dict(os.path.join(ITT, 'proba.tsv'))
    sorok = E.beolvasas(E.REPO, jegy, prof)
    talalt = [[s for s in sorok if proba_kulcs_egyezik(s, p)] for p in probak]
    valasztott = list({s.azon(): s for ss in talalt for s in ss}.values())
    ctx = E.Kornyezet(allapot.gyoker(PROBA_ALLAPOT))
    E.adat_merj(valasztott, ctx)
    E.javitoreteg_merj(valasztott, ctx)
    E.rangsorol(valasztott, E.negyreteg_meres(valasztott, allapot_nev=PROBA_ALLAPOT))
    ki = []
    for p, ss in zip(probak, talalt):
        osztalyok = ['%s/%s' % (s.osztaly, s.alfaj) for s in ss]
        legjobb = max(osztalyok, key=lambda o: RANG.get(o, 0)) if osztalyok else 'nincs ítéletsor'
        ki.append((p, legjobb))
    return ki


def proba_jo(p, kapott):
    if p['jelleg'] == 'kontroll':                     # független forrás szerint nincs bent: nem lehet se bevitt, se részben
        return kapott == p['vart']
    return RANG.get(kapott, 0) >= RANG[p['vart']]


def proba(jegy, prof):
    ered = proba_merj(jegy, prof)
    all_(len(ered) >= 20 and len({p['lanc'] for p, _k in ered}) >= 5, 'próba: kevesebb mint 20 sor vagy 5 lánc')
    rossz = [(p['lanc'], p['strong'], p['ma'], p['vart'], k) for p, k in ered if not proba_jo(p, k)]
    all_(not rossz, 'független próba: %d/%d sor nem látszik, pl. %s' % (len(rossz), len(ered), rossz[:4]))


# (d) valódi próbahelyek a rögzített állapoton: a mérés a c666ad894-en, így az adat későbbi javítása nem érinti
VALODI = {   # (tábla vége, Strong, ma): (osztály, alfaj/okkód)
    ('probahelyek.tsv', 'H0056', '1Sám 3:26'): ('hianyzo', 'nincs_bevive'),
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
    if a.teljes:
        teljes(jegy, prof, tarolt)
    for h in HIBAK:
        print('HIBA: ' + h)
    print('elszámolás-teszt: %s (%d ítéletsor, %d hiba)' % ('OK' if not HIBAK else 'BUKÁS', len(sorok), len(HIBAK)))
    return 1 if HIBAK else 0


if __name__ == '__main__':
    sys.exit(main())
