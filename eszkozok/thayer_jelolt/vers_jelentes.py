#!/usr/bin/env python
"""A Thayer igehely-hivatkozásai jelentésponthoz kötve (F132 M2; FELADATOK #132; DT-F132b (2)).

Minden `<ref onclick="bcv(k,f,v)">` egy sor, a szócikkön belüli sorrendben: a könyvszám (1–66) a
`konkordancia/Konyv_normalizalo_tabla.tsv` k-adik adatsorán át Károli-rövidítés; a `karoli_vers` a `Karoli_1908.tsv`
`Igehely` kulcsa, ha ilyen vers van (különben üres: kitöltés nélkül); a `szakasz` és az `utvonal` a hivatkozást tartalmazó
bekezdésé (`thayer_jelolt/bont.py` szerkezete, a `thayer_szakaszok.tsv` `strong` + `sorszam` kulcsa). ÚSZ-helyen a számozás
egyezik; az ÓSZ-hivatkozások (LXX-utalás) Károli-megfelelője csak a vers létezését méri, átkulcsolás nincs (a naplóban mérve).

A `bcv`-jelölt hivatkozás mellett a közvetlenül utána (`</ref>` után) álló, a forrásban jelöletlen folytatás is sor
(„Act 9:14</ref>,21; 22:16”: a 9:21 és a 22:16; ELLENOR_SZOTARI_GERINC 2., a BDB-s DT382 (A) mintájára): `,v` ugyanabban a
fejezetben, `; c:v` ugyanabban a könyvben, amíg a lánc tart; a verstartomány (`-v`) nincs kibontva. A lánc csak közvetlenül a
`</ref>` után indulhat, és megszakad, ha a szám után könyvnév jön („, 2 Esdr. 10:2”) vagy a szám után kettőspont áll
(„, 34:”). Az ilyen sor proveniencia-forrása `(fejléc, folytatas)`.

Nem bibliai mű (F203, N124; a BDB DT166 (1) `nem_bibliai` mintája): ha a hivatkozás egy nyitott zárójelben áll, amely egy
`NEM_BIBLIAI_MU` szerinti nem bibliai művel kezdődik („(cf. Ascensio Isa. (edited by Dillmann) Luk 7:23; Luk 8:18, Luk 8:25,
etc.)”, G0027: a forrás `bcv`-je a mű fejezet:versét Lukácsnak jelöli), a sor megmarad (a `sorszam` és a nyers koordináta
változatlan), de a `karoli_vers` üres, és a proveniencia `nem_bibliai`: a fogyasztók (lap, olvasó, teljesség-mérés) a
`karoli_vers`-en át keresnek, így bibliai helyként nem jelenik meg.

Versszám-átváltás (241 KI23.4): az `adat/thayer_versszam_atvaltas.tsv` (SEMA 2.NN) sorai `strong` + `sorszam` kulccsal,
a mai szám (`thayer_szam`) ellenőrzésével; eltérésnél és fel nem használt sornál megállás. A `konyv`, `fejezet`, `vers` csak a
`hamis_vers` és a `hamis_filemon` fajtánál változik, a többinél csak a `karoli_vers`; a változást a proveniencia jelzi.

Módok: (alap) írás · --meres · --ellenoriz (a fájl fejlécének --ts-ével újragenerál és bájtra összevet).
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import argparse
import collections
import datetime
import hashlib
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
if ITT not in sys.path:
    sys.path.insert(0, ITT)
import bont  # noqa: E402

GYOKER = bont.GYOKER
KONYV_UT = os.path.join(GYOKER, 'konkordancia', 'Konyv_normalizalo_tabla.tsv')
KAROLI_UT = os.path.join(GYOKER, 'konkordancia', 'Karoli_1908.tsv')
KI_UT = os.path.join(GYOKER, 'adat', 'thayer_vers_jelentes.tsv')
TAGNT_UT = os.path.join(GYOKER, 'konkordancia', 'TAGNT_kivonat.tsv')
ATVALT_UT = os.path.join(GYOKER, 'adat', 'thayer_versszam_atvaltas.tsv')
# fajta -> a proveniencia jele
ATVALT_JEL = {'szamozas': 'atvaltas', 'nincs_link': 'nincs_link', 'hamis_vers': 'hamis_vers_javitva',
              'hamis_filemon': 'hamis_filemon_javitva'}

FEJLEC = ['strong', 'sorszam', 'szakasz', 'konyv', 'fejezet', 'vers', 'karoli_vers', 'utvonal', 'proveniencia']
# A Karoli_1908.tsv a Siralmakat „Sir”-nek írja, a könyvtábla „JSir”-nek (a bdb_vers_jelentes.py KAROLI_KONYV mintája):
# a `konyv` a könyvtábla alakja, a `karoli_vers` a Károli-szöveg kulcsa.
KAROLI_KONYV = {'JSir': 'Sir'}
BCV = re.compile(r'<ref\b[^>]*\bonclick="bcv\((\d+),(\d+),(\d+)\)"[^>]*>')
REF = re.compile(r'<ref\b')
REF_VEG = re.compile(r'</ref>')
# a jelöletlen folytatás (ELLENOR_SZOTARI_GERINC 2.): a lánc közvetlenül a `</ref>` után; a szám után nem állhat számjegy,
# kettőspont (a „34:” fejezetszám vagy írásjel, kétértelmű) vagy könyvnév + szám („2 Esdr. 10:2”, „1 Samuel 21”)
_UTANA = r'(?![\d:])(?!\s*[A-Za-z][A-Za-z.]*\s*\d)'
FOLYT_VERS = re.compile(r'\s*,\s*(\d{1,3})' + _UTANA)
FOLYT_FEJEZET = re.compile(r'\s*;\s*(\d{1,3}):(\d{1,3})' + _UTANA)
FOLYT_TARTOMANY = re.compile(r'\s*[-–]\s*\d{1,3}' + _UTANA)


# F0.81 A1: a Júdás-hivatkozások a forrásmodulban jelöletlen, sima szövegek („Jude 1:24”; bcv(65,…) egyszer sincs), a Filemon-
# hivatkozások pedig tévesen Filippi 1:N-ként linkeltek (bcv(50,1,N), „Phi 1:20”; bcv(57,…) egyszer sincs). A Júdás-szöveg
# a szócikk bcv-sorai UTÁN kap sort (a meglévő sorok `sorszam`-a, amelyre az aranyminta kulcsol, nem tolódik el); a Filemon
# a TAGNT-tal dől el: ha a szócikk Strongja a Filemon N. versében áll és a Filippi 1:N-ben nem, a sor Filemon.
JUDE_SZOVEG = re.compile(r'(?<![\w.])Jude\s+(\d+):(\d+)')
FILIPPI_K, FILEMON_K = 50, 57
FILEMON_MAX_VERS = 25


def _lemma_norm(sz):
    """A görög szótő összevetési alakja: ékezet-, hehezet- és kisbetű-független."""
    import unicodedata
    t = unicodedata.normalize('NFD', sz or '')
    return ''.join(c for c in t if not unicodedata.combining(c)).lower().replace('ς', 'σ')


_LEMMA_RX = re.compile(r'entry="([^"]+)"')


def tagnt_strongok(ut=TAGNT_UT):
    """{(könyv, fejezet, vers): {Strong és `L:<szótő>`}} csak a Filippi és a Filemon verseire (a TAGNT `Igehely` kulcsa:
    „Filem 1:11”). A szótő a Strong-számtól független tartalék (más Strong-szám a TAGNT-ban: F0.81 A1 ellenőri lelet)."""
    ki = collections.defaultdict(set)
    for r in tsv_sorok(ut)[1:]:
        m = re.match(r'(Fil|Filem) (\d+):(\d+)$', r[0])
        if m:
            k = (m.group(1), int(m.group(2)), int(m.group(3)))
            ki[k].add(r[1])
            if len(r) > 4 and r[4]:
                ki[k].add('L:' + _lemma_norm(r[4]))
    return ki


def szocikk_szoto(d):
    """A szócikk címszavának görög alakja (az első `entry=` a fejsorban), összevetési alakban."""
    m = _LEMMA_RX.search(d[:600])
    return 'L:' + _lemma_norm(m.group(1)) if m else ''


def filemon_dontes(tg, sp, fej, vers, szoto=''):
    """'filemon' / 'filippi' / '' (nem eldönthető): a Strong (tartalékként a szótő) melyik helyen áll a TAGNT-ban."""
    if fej != 1 or vers > FILEMON_MAX_VERS:
        return ''
    kulcsok = {sp, szoto} - {''}
    a = bool(kulcsok & tg.get(('Filem', 1, vers), set()))
    b = bool(kulcsok & tg.get(('Fil', 1, vers), set()))
    if a and not b:
        return 'filemon'
    if b and not a:
        return 'filippi'
    return ''


# F203 (N124): a zárójel elején álló nem bibliai mű (zárt lista; új elem a korpusz átnézése után kerül ide)
NEM_BIBLIAI_MU = re.compile(r'\(\s*(?:cf\.\s*)?(?:Ascensio Isa\.)')


def nem_bibliai(raw, poz):
    """Igaz, ha a `poz`-on álló hivatkozás egy olyan nyitott kerek zárójelben áll, amely nem bibliai művel kezdődik (F203)."""
    tk = bont._takar(raw)
    nyitott = []
    for i, ch in enumerate(tk[:poz]):
        if ch == '(':
            nyitott.append(i)
        elif ch == ')' and nyitott:
            nyitott.pop()
    return any(NEM_BIBLIAI_MU.match(tk, p) for p in nyitott)


def folytatasok(raw, poz, fejezet):
    """[(fejezet, vers)]: a `poz`-on (a `</ref>` vége) induló jelöletlen folytatás-lánc; tartomány-kibontás nélkül."""
    ki, q, f = [], poz, fejezet
    t = FOLYT_TARTOMANY.match(raw, q)
    if t:
        q = t.end()
    while True:
        m = FOLYT_VERS.match(raw, q)
        if m:
            ki.append((f, int(m.group(1))))
        else:
            m = FOLYT_FEJEZET.match(raw, q)
            if not m:
                break
            f = int(m.group(1))
            ki.append((f, int(m.group(2))))
        q = m.end()
        t = FOLYT_TARTOMANY.match(raw, q)
        if t:
            q = t.end()
    return ki


def atvaltas_tabla(ut=ATVALT_UT):
    """{(strong, sorszam): sor-dict} a versszám-átváltás táblájából (a `#` sorok nélkül)."""
    s = [r for r in tsv_sorok(ut) if not r[0].startswith('#')]
    return {(d['strong'], d['sorszam']): d for d in (dict(zip(s[0], r)) for r in s[1:])}


def atvalt(sorok, tabla, kk):
    """A táblát a sorokra alkalmazza (helyben). ValueError: eltérő szakasz vagy mai szám, ismeretlen fajta, nem létező
    Károli-vers, vagy fel nem használt táblasor."""
    felhasznalt = set()
    for s in sorok:
        kulcs = (s[0], s[1])
        t = tabla.get(kulcs)
        if t is None:
            continue
        nev, mai = '%s:%s' % kulcs, '%s %s:%s' % (s[3], s[4], s[5])
        if t['fajta'] not in ATVALT_JEL:
            raise ValueError('%s: ismeretlen fajta: %s' % (nev, t['fajta']))
        if s[2] != t['szakasz'] or mai != t['thayer_szam']:
            raise ValueError('%s: a sor (szakasz %s, %s) nem egyezik a táblával (szakasz %s, %s)'
                             % (nev, s[2], mai, t['szakasz'], t['thayer_szam']))
        if t['karoli_vers'] and t['karoli_vers'] not in kk:
            raise ValueError('%s: nem létező Károli-vers: %s' % (nev, t['karoli_vers']))
        jel = s[8]
        if t['fajta'].startswith('hamis_'):
            s[3], fv = t['thayer_uj'].rsplit(' ', 1)
            s[4], s[5] = fv.split(':')
        if t['fajta'] == 'hamis_filemon':
            jel = jel.replace(', filemon_atkulcs', '')
        s[6] = t['karoli_vers']
        s[8] = jel.replace(') | ts=', ', %s) | ts=' % ATVALT_JEL[t['fajta']], 1)
        felhasznalt.add(kulcs)
    if set(tabla) - felhasznalt:
        raise ValueError('fel nem használt átváltás-sor: %s' % sorted(set(tabla) - felhasznalt)[:10])


def tsv_sorok(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return [s.rstrip('\r').split('\t') for s in f.read().split('\n') if s.rstrip('\r')]


def konyvek(ut=KONYV_UT):
    """könyvszám (1-től, a tábla adatsorainak sorrendje) -> Károli-rövidítés."""
    s = tsv_sorok(ut)
    i = s[0].index('Magyar rövidítés')
    return {n: r[i] for n, r in enumerate(s[1:], 1)}


def karoli_kulcsok(ut=KAROLI_UT):
    s = tsv_sorok(ut)
    i = s[0].index('Igehely')
    return {r[i] for r in s[1:]}


def kod_hash():
    h = hashlib.sha256()
    for ut in (os.path.abspath(__file__), os.path.join(ITT, 'bont.py'), os.path.join(ITT, 'kulcs.py')):
        with open(ut, 'rb') as f:
            h.update(f.read().replace(b'\r\n', b'\n'))
    return h.hexdigest()


def general(ts, tabla=None):
    """(sorok, stat). `tabla`: a versszám-átváltás (`atvaltas_tabla()`); None: a mai `adat/` tábla; {}: átváltás nélkül."""
    lex = bont.lexikon_beolvas()
    kv = konyvek()
    kk = karoli_kulcsok()
    tg = tagnt_strongok()
    sorok, stat = [], collections.Counter()

    def sor(sp, n, sz_i, konyv, f, v, nb, utvonal, jel, i_folyt):
        kar = '%s %d:%d' % (KAROLI_KONYV.get(konyv, konyv), f, v) if konyv else ''
        if kar not in kk or nb:
            kar = ''
        return [sp, str(n), str(sz_i), konyv, str(f), str(v), kar, utvonal,
                'scope=%s | forras=thayer_jelolt/vers_jelentes.py (fejléc%s) | ts=%s' % (sp, jel, ts)], kar

    for sp, (topic, d) in lex.items():
        n = 0
        stat['ref_nem_bcv'] += len(REF.findall(d)) - len(BCV.findall(d))
        szerk = list(enumerate(bont.szerkezet(d), 1))
        szoto = szocikk_szoto(d)
        for sz_i, x in szerk:
            bek_dnt = ''  # a bekezdés-szintű öröklés elvetve: az aranyminta V189 (G1198) szerint nem megbízható (F0.81 A1)
            for m in BCV.finditer(x['raw']):
                k, f0, v0 = (int(g) for g in m.groups())
                nb = nem_bibliai(x['raw'], m.start())
                vege = REF_VEG.search(x['raw'], m.end())
                lanc = folytatasok(x['raw'], vege.end(), f0) if vege else []
                fej_dontes = ''
                for i, (f, v) in enumerate([(f0, v0)] + lanc):
                    kk_szam = k
                    atkulcs = ''
                    if k == FILIPPI_K:
                        dnt = filemon_dontes(tg, sp, f, v, szoto)
                        if i == 0:
                            if not dnt and f == 1 and v <= FILEMON_MAX_VERS:
                                dnt = bek_dnt
                            fej_dontes = dnt
                        elif not dnt:
                            dnt = fej_dontes
                        if dnt == 'filemon':
                            kk_szam, atkulcs = FILEMON_K, ', filemon_atkulcs'
                        stat['filemon_dontes_' + (dnt or 'eldonthetetlen')
                             if (v <= FILEMON_MAX_VERS and f == 1) else 'filippi_egyeb'] += 1
                    konyv = kv.get(kk_szam, '')
                    n += 1
                    resz = 'usz' if kk_szam >= 40 else 'osz'
                    s, kar = sor(sp, n, sz_i, konyv, f, v, nb, x['utvonal'],
                                 (', folytatas' if i else '') + (', nem_bibliai' if nb else '') + atkulcs, i)
                    stat[resz] += 1
                    if i:
                        stat['folytatas'] += 1
                    if nb:
                        stat['nem_bibliai'] += 1
                    elif not konyv:
                        stat['ismeretlen_konyv'] += 1
                    elif not kar:
                        stat['nincs_karoli_' + resz] += 1
                    if kk_szam == FILEMON_K:
                        stat['filemon_sor'] += 1
                    if not konyv:
                        s[3] = str(kk_szam)
                    sorok.append(s)
        # F0.81 A1: a jelöletlen Júdás-hivatkozások („Jude 1:24”) a szócikk bcv-sorai után
        for sz_i, x in szerk:
            for m in JUDE_SZOVEG.finditer(x['raw']):
                f0, v0 = int(m.group(1)), int(m.group(2))
                lanc = folytatasok(x['raw'], m.end(), f0)
                for i, (f, v) in enumerate([(f0, v0)] + lanc):
                    n += 1
                    konyv = kv.get(65, '')
                    s, kar = sor(sp, n, sz_i, konyv, f, v, False, x['utvonal'],
                                 ', szoveg_hivatkozas' + (', folytatas' if i else ''), i)
                    stat['usz'] += 1
                    stat['jud_szoveg'] += 1
                    if not kar:
                        stat['nincs_karoli_usz'] += 1
                    sorok.append(s)
    atvalt(sorok, atvaltas_tabla() if tabla is None else tabla, kk)
    stat['sor'] = len(sorok)
    return sorok, stat


def fajl_szoveg(sorok, ts):
    fej = ['# GENERÁLT: eszkozok/thayer_jelolt/vers_jelentes.py --ts %s — kézzel nem szerkesztendő (F132; séma: adat/SEMA.md, thayer_vers_jelentes.tsv).' % ts,
           '# forras: konkordancia/lexikonok_nyers/Thayer.lexicon@%s (a bcv-koordináta, a szerkezet és a `</ref>` utáni '
           'jelöletlen folytatás, DT384) + '
           'konkordancia/Konyv_normalizalo_tabla.tsv@%s + konkordancia/Karoli_1908.tsv@%s + konkordancia/TAGNT_kivonat.tsv@%s '
           '(F0.81 A1: Filemon-átkulcsolás) + adat/thayer_versszam_atvaltas.tsv@%s (241 KI23.4) + kód@%s'
           % (bont.sha256_fajl(bont.LEX_UT)[:12], bont.sha256_fajl(KONYV_UT)[:12], bont.sha256_fajl(KAROLI_UT)[:12],
              bont.sha256_fajl(TAGNT_UT)[:12], bont.sha256_fajl(ATVALT_UT)[:12], kod_hash()[:12]),
           '\t'.join(FEJLEC)]
    return '\n'.join(fej + ['\t'.join(s) for s in sorok]) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ts')
    ap.add_argument('--meres', action='store_true')
    ap.add_argument('--ellenoriz', action='store_true')
    a = ap.parse_args()
    ts = a.ts or (bont.fajl_ts(KI_UT) if a.ellenoriz and os.path.exists(KI_UT) else None) or datetime.date.today().isoformat()
    sorok, stat = general(ts)
    print('F0.81 A1: %s' % dict((k, v) for k, v in sorted(stat.items()) if k.startswith(('filemon', 'jud', 'filippi'))))
    print('sor: %d (ebből jelöletlen folytatás %d); ÚSZ %d, ÓSZ %d; Károli-vers nélkül: ÚSZ %d, ÓSZ %d; ismeretlen könyv %d; '
          'nem bibliai mű %d; bcv nélküli <ref>: %d'
          % (stat['sor'], stat['folytatas'], stat['usz'], stat['osz'], stat['nincs_karoli_usz'], stat['nincs_karoli_osz'],
             stat['ismeretlen_konyv'], stat['nem_bibliai'], stat['ref_nem_bcv']))
    if a.meres:
        return 0
    szoveg = fajl_szoveg(sorok, ts)
    if a.ellenoriz:
        with open(KI_UT, encoding='utf-8', newline='') as f:
            if f.read() != szoveg:
                print('ELTÉR: %s' % KI_UT)
                return 1
        print('azonos: %s' % KI_UT)
        return 0
    with open(KI_UT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
    print('írva: %s' % KI_UT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
