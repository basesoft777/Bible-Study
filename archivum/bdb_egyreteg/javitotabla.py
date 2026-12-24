#!/usr/bin/env python
"""ARCHÍV, egyszeri helyreállítás (F241-KI23.9, D szál; a kapitány döntése, 2026-12-23): a BDB egyrétegű átállásakor
törölt `adat/szotar_hu_javitas.tsv` sorok besorolása és a javítótábla helyreállítása.

Törlődni csak az a sor törlődhet, amelynek a javított alakja a saját cellájában igazoltan benne áll; a többi eredeti
alakban, bájtra azonosan visszakerül. A cella a lapgenerátoré (`lapgen.bemenet.gerinc._bdb_hu_javitott`):
`adat/bdb_szakasz_hu.tsv` (`strong`, `sorszam` = a javítósor `kulcs`-a), a sorok a tábla rendjében, pontos egyezéssel.

Bemenet: `--gyoker G` (git-munkafa). A törölt halmaz: az `--alap` BDB-sorai, amelyek a `--torolt` állapot táblájában
nincsenek (így `--ir` után újrafuttatva ugyanazt adja). Osztályok: `benne` (törölve marad), `visszakerul`, `nyitott`.
A visszakerülő sor tiltólista-ütközése (`elutasitott_cserek.tsv`) a tiltás oka szerint (a kapitány döntése, 2026-12-23;
`tiltolista_csoport` oszlop): `A` csak a két tanú hiánya, ellentétes tanú nélkül → visszakerül; `B` tanú mutatja, hogy a
javított alak hibás (cáfolt átolvasás, vak mintában rontott, harmadik alak) → `nyitott`, a tanú idézetével; `C` az ok a
naplókból nem derül ki → visszakerül, gazda KI23.5; `–` nincs ütközés. A kézzel visszaellenőrzött kivételek: `KEZI`.

A kapitány két későbbi listája felülírja a csoportosítást: `vak/konyvszam_itelet.tsv` (a cáfolt könyv- és versszámsorok
vak ítélete, `sorsa`), `vesszo_javitosorok.tsv` (ahol a „, ;” helyére nem került „[…]” jel, a sor visszakerül). A
mai szöveghez rövidített sorok: `ROVIDITETT`; az ok nélkül álló sorok ok_id-je: `OK_POTLAS`.

  (alap) csak besorolás és összesítő · --ir a három fájl kiírása G-be
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import argparse
import collections
import difflib
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ALAP = 'bf3ead404'
TOROLT = 'c396f465a'
JAVITAS = 'adat/szotar_hu_javitas.tsv'
OKOK = 'adat/javitosor_ok.tsv'
HIBAOKOK = 'adat/hibaokok.tsv'
CELLAK = 'adat/bdb_szakasz_hu.tsv'
BDB_PR = 'naplok/BEOLVASZTAS/bdb_pr/'
BESOROLAS = BDB_PR + 'javitotabla_besorolas.tsv'
TILTO = BDB_PR + 'elutasitott_cserek.tsv'
JEL = '[…]'
# Kézzel visszaellenőrzött sorok: a napló okmezője ellentétes tanút mond, de a tanú a javítósor cseréjét nem cáfolja.
_ZAROJEL = 'a tanú a javítósor cseréjét (a csukó zárójel helyreállítását) igazolja; a kifogás a sor nem érintett részére szól'
_IGEVERS = ('a Sefaria a nyomtatott mű alakját írja, az idézett vers viszont a nyers alakot cáfolja (átolvasás: igazolt): '
            'a javított alakot tanú nem mondja hibásnak')
MEGJEGYZES = 'a hibás alak a mai szöveghez rövidítve (F241-KI23.9)'
# (Strong, kulcs): (a régi hosszú sor hibás alakjának vége, a mai cellára illő rövid alak mintája, törlendő jel, ok_id)
ROVIDITETT = {('H8415', '5'): ('; de itt', r'\S+,; de itt', ',', 'L12-BETUCSERE')}
OK_POTLAS = {('H8415', '10'): 'pontcim', ('H6340', '7'): 'pontcim'}
_IGEVERS_HELYEK = {('H2174', '4'), ('H5871', '4'), ('H7084', '2'), ('H7597', '2'), ('H8040', '3'), ('H8275', '2'),
                   ('H8559', '5')}
KEZI = {k: ('A', _ZAROJEL) for k in (
    ('H0702', '11', '(וְׅ'), ('H2168', '4', '(יֵעָדֵרׅ'), ('H2534', '11', '(ת־ִיׅ'), ('H3203', '3', '(וּׅ'),
    ('H4260', '2', '(פניוׅ'), ('H4714', '6', '(הׅ'), ('H5771', '6', '(לׅ'), ('H7354', '2', '(ֿׅ'),
    ('H7523', '3', '(צ־ַחׅ'))}
KEZI[('H0558', '2', None)] = ('A', _ZAROJEL)
# DT-F241kibdbf 1.: a szövegben visszavont könyvcsere; a Sefaria a régi könyvet írja, a vers az újat igazolja.
KEZI.update({k: ('A', 'a Sefaria a régi könyvet írja, a célvers az újat igazolja: a szöveg nyers, a sor a javítótáblában marad '
                 '(DT-F241kibdbf 1.)') for k in (
    ('H7230', '3', '3Móz 27:16'), ('H7243', '4', 'Ezsd 10:14'), ('H8045', '6', '2Kir 14:16'))})
KORNYEZET = 12


def git_szoveg(gyoker, ref, ut):
    return subprocess.run(['git', '-C', gyoker, 'show', '%s:%s' % (ref, ut)], capture_output=True,
                          check=True).stdout.decode('utf-8')


def fajl(gyoker, ut):
    with open(os.path.join(gyoker, ut), encoding='utf-8', newline='') as f:
        return f.read()


def tabla(szoveg):
    """(fejlécig tartó sorok, [(nyers sor, dict)])."""
    sorok = szoveg.split('\n')
    i = next(n for n, s in enumerate(sorok) if s and not s.startswith('#'))
    fej = sorok[i].split('\t')
    return sorok[:i + 1], [(s, dict(zip(fej, s.split('\t')))) for s in sorok[i + 1:] if s and not s.startswith('#')]


def cellak(szoveg):
    return {(d['strong'], d['sorszam']): d['szoveg_hu'] for _s, d in tabla(szoveg)[1]}


def fedetlen(t, hibas, javitott):
    """A hibás alak azon előfordulásai, amelyek nem egy javított alakon belül állnak."""
    if not javitott or hibas not in javitott:
        return t.count(hibas)
    return t.count(hibas) - t.count(javitott) * javitott.count(hibas)


def mag(hibas, javitott):
    """(közös előtag hossza, közös utótag hossza) — a csere magja."""
    n = min(len(hibas), len(javitott))
    e = 0
    while e < n and hibas[e] == javitott[e]:
        e += 1
    u = 0
    while u < n - e and hibas[-1 - u] == javitott[-1 - u]:
        u += 1
    return e, u


def lekepez(a, b, kezd, veg):
    """Az `a` [kezd, veg) részének megfelelő részlet `b`-ben (karakterszintű illesztés)."""
    if a == b:
        return b[kezd:veg]
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()

    def hely(p, vege):
        for tag, i1, i2, j1, j2 in ops:
            if (i1 < p <= i2) if vege else (i1 <= p < i2):
                if tag == 'equal':
                    return j1 + p - i1
                return j2 if vege else j1
        return len(b) if vege else 0
    return b[hely(kezd, False):hely(veg, True)]


def osztaly(elotte, t, hibas, javitott):
    """(osztály, ok) egy törölt sorra. `elotte`: az alap cellája a sor alkalmazása előtt (a hibás alak benne pontosan
    egyszer áll); `t`: a mai cella a sor helyén (a korábbi sorokkal javítva)."""
    utana = elotte.replace(hibas, javitott)
    p = elotte.find(hibas)
    e, u = mag(hibas, javitott)
    bal = max(p + e - KORNYEZET, 0)
    jo = utana[bal:p + len(javitott) - u + KORNYEZET]
    rossz = elotte[bal:p + len(hibas) - u + KORNYEZET]
    n_t = t.count(hibas)
    darab = fedetlen(t, hibas, javitott) <= fedetlen(utana, hibas, javitott) and (
        not javitott or t.count(javitott) >= utana.count(javitott))
    if darab and jo in t and (rossz not in t or rossz in jo):
        return 'benne', 'a javított alak a környezetével a cellában áll'
    if n_t == 0:
        hely = lekepez(elotte, t, max(p - KORNYEZET, 0), p + len(hibas) + KORNYEZET)
        if hely.count(JEL) > elotte[max(p - KORNYEZET, 0):p + len(hibas) + KORNYEZET].count(JEL):
            return 'nyitott', 'a helyre „[…]” jel került (D79), a régi sor nem kell; a helyén: „%s”' % hely[:160]
    if darab and n_t == 0:
        return 'benne', 'darabra: a javított alak megvan, a hibás nincs (a környezete átírva)'
    if darab and not (n_t == 1 and fedetlen(t, hibas, javitott)):  # a hibás alak a javítotton belül áll
        resz = lekepez(utana, t, p, p + len(javitott))
        if resz == javitott:
            return 'benne', 'a javított alak a helyén áll (a környezete átírva)'
        return 'nyitott', 'a darabszám egyezne, de a helyén más áll: „%s”' % resz[:120]
    if n_t == 1:
        if hibas.count(JEL) > javitott.count(JEL):
            return 'nyitott', 'D79: a sor visszatett „[…]” jelet venne ki'
        return 'visszakerul', 'a hibás alak a mai cellában pontosan egyszer áll'
    resz = lekepez(elotte, t, max(p - KORNYEZET, 0), p + len(hibas) + KORNYEZET)
    jel = 'D79-jel áll a helyén; ' if JEL in resz and JEL not in rossz else ''
    if n_t == 0:
        return 'nyitott', '%sa hibás alak nem illik (0); a helyén: „%s”' % (jel, resz[:160])
    return 'nyitott', '%sa hibás alak %d-szer áll (a lapgen megállna)' % (jel, n_t)


def csere_sav(t, p, regi, uj):
    """(kezdet, vég, új szöveg) a `t` p helyén álló regi→uj csere magjára."""
    e, u = mag(regi, uj)
    return p + e, p + len(regi) - u, uj[e:len(uj) - u]


def tilto_utkozes(t, hibas, javitott, tiltott):
    """[(fajta, ok)] — a `t` cellán a hibas→javitott sor beírná-e a tiltólista valamely (regi, uj, ok) cseréjét."""
    if t.count(hibas) != 1:
        return []
    p = t.find(hibas)
    a1, a2, a_uj = csere_sav(t, p, hibas, javitott)
    ki = []
    for regi, uj, ok in tiltott:
        if not regi:
            continue
        q = t.find(regi)
        while q >= 0:
            b1, b2, b_uj = csere_sav(t, q, regi, uj)
            if (a1, a2, a_uj) == (b1, b2, b_uj):
                ki.append(('azonos', ok))
                break
            if a1 <= b1 and b2 <= a2 and (a1, a2) != (b1, b2) and b_uj and b_uj in a_uj:
                ki.append(('tartalmazza', ok))
                break
            if max(a1, b1) < min(a2, b2):
                ki.append(('átfedő', ok))
                break
            q = t.find(regi, q + 1)
    return ki


def tsv_dict(gyoker, ut):
    try:
        return [d for _s, d in tabla(fajl(gyoker, ut))[1]]
    except FileNotFoundError:
        raise SystemExit('hiányzó bemenet: %s' % ut)


class Tanuk:
    """A tiltás okának forrásai: átolvasás, nyitott cserék, vak minták (ítélet + kulcs)."""

    def __init__(self, gyoker):
        atolv = tsv_dict(gyoker, BDB_PR + 'atolvasas.tsv')
        self.azon = {d['azon']: d for d in atolv}
        self.magyar = collections.defaultdict(list)
        self.naploazon = collections.defaultdict(list)
        for d in atolv:
            if d['nyelv'] == 'magyar':
                self.magyar[d['strong']].append(d)
            for n in d['naplo_azonok'].split(';'):
                self.naploazon[n.strip()].append(d)
        self.nyitott = collections.defaultdict(list)
        for d in tsv_dict(gyoker, BDB_PR + 'nyitott_cserek.tsv'):
            if d['nyelv'] == 'magyar':
                self.nyitott[(d['strong'], d['mai_alak'], d['elvetett_alak'])].append(d)
        self.vak = {}
        for nev in sorted(os.listdir(os.path.join(gyoker, BDB_PR + 'vak'))):
            if not nev.endswith('_kulcs.tsv'):
                continue
            itelet = {d['vak_azon']: d for d in tsv_dict(gyoker, BDB_PR + 'vak/' + nev.replace('_kulcs', '_itelet'))}
            for d in tsv_dict(gyoker, BDB_PR + 'vak/' + nev):
                if d['vak_azon'] in itelet:
                    self.vak[d['naplo_azon']] = itelet[d['vak_azon']]['bizonyitek']

    def csoport(self, strong, kulcs, t, hibas, javitott, utkozesek):
        """(csoport, indok). `utkozesek`: a sorral ütköző tiltólista-bejegyzések [(regi, uj, ok)]."""
        atolv, vak, harmadik, ismeretlen = [], [], False, []
        for regi, uj, ok in utkozesek:
            talalt = False
            m = re.search(r'átolvasás (\S+?)(?=[;:]| \(|$)', ok)
            if m and m.group(1) in self.azon:
                atolv.append(self.azon[m.group(1)])
                talalt = True
            for d in self.magyar.get(strong, ()):
                if d['nyers_alak'] == regi and d['javitott_alak'] == uj:
                    atolv.append(d)
                    talalt = True
            for n in self.nyitott.get((strong, regi, uj), ()):
                atolv.extend(self.naploazon.get(n['naplo_azon'], ()))
                if n['ok'].startswith('a vak mintában rontott'):
                    vak.append(self.vak.get(n['naplo_azon'], n['ok']))
                    talalt = True
                harmadik = harmadik or n['ok'].startswith('harmadik alak')
            if 'vak mintában rontott' in ok and not vak:
                vak.append(ok)
            harmadik = harmadik or ok.startswith('harmadik alak')
            if not talalt and not ok.startswith(('saját igazolás nélkül', 'harmadik alak')):
                ismeretlen.append(ok)
        # a tiltólistán nem szereplő, de ugyanezt a cserét elvető átolvasás
        for d in self.magyar.get(strong, ()):
            if d['eredmeny'] == 'cafolt' and any(f == 'azonos' for f, _o in tilto_utkozes(
                    t, hibas, javitott, [(d['nyers_alak'], d['javitott_alak'], '')])):
                atolv.append(d)
        kezi = KEZI.get((strong, kulcs, hibas)) or KEZI.get((strong, kulcs, None))
        if kezi:
            return kezi
        cafolt = [d for d in atolv if d['eredmeny'] == 'cafolt'
                  and not d['megjegyzes'].startswith('a tanú a nyers rövidítést írja')]
        if cafolt:
            d = cafolt[0]
            return 'B', 'átolvasás %s cáfolt: tanú %s: „%s” (%s)' % (d['azon'], d['tanu'], d['idezet'], d['megjegyzes'])
        if vak:
            return 'B', 'vak mintában rontott: „%s”' % vak[0]
        if harmadik:
            return 'B', 'harmadik alak (tiltólista / nyitott_cserek)'
        if not utkozesek:
            return '–', ''
        if ismeretlen:
            return 'C', 'az ok a naplókból nem derül ki: %s' % ismeretlen[0]
        if any(d['eredmeny'] == 'igazolt' for d in atolv):
            if (strong, kulcs) in _IGEVERS_HELYEK:
                return 'A', _IGEVERS
            return 'A', 'csak a két tanú hiánya (az átolvasás a javított alakot igazolta); ellentétes tanú nincs'
        return 'A', 'csak a két tanú hiánya; ellentétes tanú nincs'


def listak(gyoker):
    """({(Strong, kulcs, régi, új): sorsa} a könyvszám-ítéletből, {(Strong, kulcs, hibás, javított)} a vesszőlistából)."""
    konyvszam = {(d['strong'], d['kulcs'], d['nyers'], d['javitott']): (d['sorsa'], d['eredmeny'], d['indok'])
                 for d in tsv_dict(gyoker, BDB_PR + 'vak/konyvszam_itelet.tsv')}
    vesszo = {(d['strong'], d['kulcs'], d['hibas_alak'], d['javitott_alak'])
              for d in tsv_dict(gyoker, BDB_PR + 'vesszo_javitosorok.tsv')}
    return konyvszam, vesszo


def konyvek(gyoker):
    nevek = set()
    for s in fajl(gyoker, 'konkordancia/Konyv_normalizalo_tabla.tsv').split('\n')[1:]:
        m = s.rstrip('\r').split('\t')
        if len(m) < 2:
            continue
        nevek.update(m[:2])
        if len(m) > 3:
            nevek.update(x.strip() for x in m[3].split(',') if x.strip())
    nevek.update(('Gen Exod Lev Num Deut Josh Judg Ruth Sam Kings Chron Ezra Neh Esth Job Psalm Prov Eccl Song Isa Jer '
                  'Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom Cor '
                  'Gal Eph Phil Col Thess Tim Tit Heb Jas Pet Jude Rev Zsolt Zsolt.').split())
    return re.compile(r'(?<![^\W\d_])(?:%s)(?![^\W\d_])|\d+[:,]\d+' %
                      '|'.join(map(re.escape, sorted(filter(None, nevek), key=len, reverse=True))))


def gazda(rx, hibas, javitott):
    return 'KI23.5' if rx.findall(hibas) != rx.findall(javitott) else 'KI23.7'


def sor_kulcs(d):
    return '|'.join((d['szotar'], d['strong'], d['kulcs'], d['hibas_alak']))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--gyoker', required=True)
    ap.add_argument('--alap', default=ALAP)
    ap.add_argument('--torolt', default=TOROLT)
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    g = a.gyoker

    fej, alap_sorok = tabla(git_szoveg(g, a.alap, JAVITAS))
    torolt_utan = {s for s, _d in tabla(git_szoveg(g, a.torolt, JAVITAS))[1]}
    torolt = {s for s, d in alap_sorok if s not in torolt_utan and d['szotar'] == 'BDB'}
    mai_fej, mai_sorok = tabla(fajl(g, JAVITAS))
    mai_sorok = [(s, d) for s, d in mai_sorok if not d['indok'].endswith(MEGJEGYZES)]  # a szkript saját sorai
    megtartott = [(s, d) for s, d in mai_sorok if s not in torolt]
    alap_halmaz = {s for s, _d in alap_sorok}
    hianyzik = [s for s, _d in alap_sorok if s not in torolt and s not in {m for m, _x in megtartott}]
    if hianyzik:
        raise SystemExit('a mai táblából a törölt halmazon kívüli alapsor is hiányzik: %r' % hianyzik[:3])
    ujak = [(s, d) for s, d in megtartott if s not in alap_halmaz]

    # a sorrend: az alapé; a mai új sorok a végén (ott állnak ma is)
    if ujak and [s for s, _d in megtartott[-len(ujak):]] != [s for s, _d in ujak]:
        raise SystemExit('a mai új sorok nem a tábla végén állnak — a sorrendet kézzel kell eldönteni')
    megtartott_halmaz = {s for s, _d in megtartott}

    alap_cella = cellak(git_szoveg(g, a.alap, CELLAK))
    mai_cella = cellak(fajl(g, CELLAK))
    tiltott = collections.defaultdict(list)
    for _s, d in tabla(fajl(g, TILTO))[1]:
        m = re.match(r'szotar=BDB\|strong=(H\d{4})\|', d['kulcs'])
        if d['tabla'] == 'adat/forditasok.tsv' and m:
            tiltott[m.group(1)].append((d['regi'], d['uj'], d['ok']))
    rx = konyvek(g)
    tanuk = Tanuk(g)
    konyvszam, vesszo = listak(g)
    latott_konyvszam, latott_vesszo = set(), set()
    rovid_sorok = []

    alap_fut, mai_fut = dict(alap_cella), dict(mai_cella)
    eredmeny, ki_sorok = [], []

    def alkalmaz(fut, k, d, hol):
        t = fut.get(k)
        if t is None or t.count(d['hibas_alak']) != 1:
            raise SystemExit('%s: a sor nem alkalmazható: %s' % (hol, sor_kulcs(d)))
        fut[k] = t.replace(d['hibas_alak'], d['javitott_alak'])

    for s, d in alap_sorok:
        k = (d['strong'], d['kulcs'])
        elotte = alap_fut.get(k) if d['szotar'] == 'BDB' else None
        if s in torolt:
            t = mai_fut.get(k)
            if elotte is None or elotte.count(d['hibas_alak']) != 1:
                raise SystemExit('az alap állapotán sem alkalmazható: %s' % sor_kulcs(d))
            utod = [u for _x, u in ujak if (u['strong'], u['kulcs']) == k and u['szotar'] == 'BDB' and
                    difflib.SequenceMatcher(None, u['hibas_alak'], d['hibas_alak'], autojunk=False).ratio() > 0.8]
            if t is None:
                o, ok = 'nyitott', 'nincs ilyen cella'
            elif utod:
                o, ok = 'nyitott', 'utódsor áll a mai táblában (%s): a csere nem vész el' % utod[0]['tetel']
            else:
                o, ok = osztaly(elotte, t, d['hibas_alak'], d['javitott_alak'])
            cs = '–'
            negyes = (d['strong'], d['kulcs'], d['hibas_alak'], d['javitott_alak'])
            if negyes in konyvszam:
                latott_konyvszam.add(negyes)
            if negyes in vesszo:
                latott_vesszo.add(negyes)
            if o == 'visszakerul':
                utk = []
                for regi, uj, tok in tiltott.get(d['strong'], ()):
                    if tilto_utkozes(t, d['hibas_alak'], d['javitott_alak'], [(regi, uj, tok)]):
                        utk.append((regi, uj, tok))
                cs, indok = tanuk.csoport(d['strong'], d['kulcs'], t, d['hibas_alak'], d['javitott_alak'], utk)
                if utk:
                    ok += '; tiltólista: %s' % utk[0][2]
                if negyes in vesszo:
                    ok += '; vesszo_javitosorok: nincs tanú kiesett szóra, a sor visszakerül'
                elif negyes in konyvszam:
                    sorsa, eredmeny_vak, miert = konyvszam[negyes]
                    if sorsa.startswith('visszakerül'):
                        cs, ok = 'A', ok + '; könyvszám-vakítélet (%s): %s' % (eredmeny_vak, sorsa)
                    else:
                        cs, o, ok = 'B', 'nyitott', 'könyvszám-vakítélet (%s): %s; %s' % (eredmeny_vak, sorsa, miert)
                elif cs == 'B':
                    o, ok = 'nyitott', indok
                elif cs != '–':
                    ok += '; %s' % indok
            elif o == 'nyitott' and k in ROVIDITETT and d['hibas_alak'].endswith(ROVIDITETT[k][0]):
                _veg, minta, torlendo, ok_id = ROVIDITETT[k]
                talalat = re.findall(minta, t)
                if len(talalat) != 1:
                    raise SystemExit('a rövidített sor mintája nem pontosan egyszer illik: %s %r' % (k, talalat))
                uj = dict(d, hibas_alak=talalat[0], javitott_alak=talalat[0].replace(torlendo, '', 1),
                          indok=d['indok'] + '; ' + MEGJEGYZES)
                nyers = '\t'.join(uj.values())
                alkalmaz(mai_fut, k, uj, 'mai')
                ki_sorok.append(nyers)
                rovid_sorok.append((uj, ok_id))
                ok = 'helyette rövidített sor áll a táblában: „%s” → „%s”' % (uj['hibas_alak'], uj['javitott_alak'])
            elif o == 'nyitott' and not utod and t is not None and 'jel került' not in ok and (
                    'nem illik (0)' in ok or 'más áll' in ok):
                ok = 'javított hely: harmadik (vagy átrendezett) alak áll a szövegben; ' + ok
            if o == 'visszakerul':
                alkalmaz(mai_fut, k, d, 'mai')
                ki_sorok.append(s)
            eredmeny.append((d, o, ok, 'KI23.5' if cs == 'C' else gazda(rx, d['hibas_alak'], d['javitott_alak']), cs))
        elif s in megtartott_halmaz:
            ki_sorok.append(s)
            if d['szotar'] == 'BDB':
                alkalmaz(mai_fut, k, d, 'mai')
        if d['szotar'] == 'BDB':
            alkalmaz(alap_fut, k, d, 'alap')
    for s, d in ujak:
        ki_sorok.append(s)
        if d['szotar'] == 'BDB':
            alkalmaz(mai_fut, (d['strong'], d['kulcs']), d, 'mai')

    for k, v in (('konyvszam_itelet', set(konyvszam) - latott_konyvszam), ('vesszo_javitosorok',
                                                                              vesszo - latott_vesszo)):
        print('%s: a törölt sorok között nem talált: %d %s' % (k, len(v), sorted(v)[:5]))
    vissza_vesszo = sum(e[1] == 'visszakerul' and (e[0]['strong'], e[0]['kulcs'], e[0]['hibas_alak'],
                                                   e[0]['javitott_alak']) in vesszo for e in eredmeny)
    print('vesszőlista visszakerült: %d / %d' % (vissza_vesszo, len(vesszo)))
    print('törölt sor:', len(torolt), '| osztály:', dict(collections.Counter(e[1] for e in eredmeny)))
    print('tiltólista-csoport:', dict(collections.Counter(e[4] for e in eredmeny)),
          '| osztály × csoport:', sorted(collections.Counter((e[1], e[4]) for e in eredmeny).items()))
    print('javított hely (harmadik alak a szövegben):', sum(e[2].startswith('javított hely') for e in eredmeny))
    print('gazda osztályonként:', sorted(collections.Counter((e[1], e[3]) for e in eredmeny).items()))

    # az ok-sorok
    ok_alap = fajl_ok = None
    ok_alap = git_szoveg(g, a.alap, OKOK).split('\n')
    fajl_ok = fajl(g, OKOK).split('\n')
    vissza = {sor_kulcs(d) for d, o, *_ in eredmeny if o == 'visszakerul'}
    ki_ok = [s for s in fajl_ok if s]
    benn = set(ki_ok)
    elozo = None
    uj_ok = 0
    for s in ok_alap:
        m = s.split('\t')
        if len(m) < 3 or m[0] != JAVITAS:
            continue
        if s not in benn and m[1] in vissza:
            hely = ki_ok.index(elozo) + 1 if elozo else next(
                (i for i, x in enumerate(ki_ok) if x.startswith(JAVITAS + '\t')), len(ki_ok))
            ki_ok.insert(hely, s)
            benn.add(s)
            uj_ok += 1
        if s in benn:
            elozo = s
    potlas = [('|'.join((d['szotar'], d['strong'], d['kulcs'], d['hibas_alak'])), okid) for d, okid in rovid_sorok]
    potlas += [(sor_kulcs(d), OK_POTLAS[(d['strong'], d['kulcs'])]) for _s, d in ujak
               if (d['strong'], d['kulcs']) in OK_POTLAS]
    kulcsok = {s.split('\t')[1] for s in ki_ok if s.startswith(JAVITAS + '\t')}
    for kulcs, okid in potlas:
        if kulcs not in kulcsok:
            utolso = max(i for i, s in enumerate(ki_ok) if s.startswith(JAVITAS + '\t'))
            ki_ok.insert(utolso + 1, '\t'.join((JAVITAS, kulcs, okid)))
            print('pótolt ok-sor:', kulcs, okid)
    okidk = {s.split('\t')[0] for s in fajl(g, HIBAOKOK).split('\n')}
    hiany = {s.split('\t')[2] for s in ki_ok if s.startswith(JAVITAS + '\t')} - okidk
    print('visszakerülő ok-sor:', uj_ok, '| ok nélkül (az alapban sem volt):',
          len(vissza - {s.split('\t')[1] for s in ki_ok if s.startswith(JAVITAS + '\t')}),
          '| hiányzó ok_id:', sorted(hiany) or 'nincs')
    if hiany:
        raise SystemExit('a hibaokok.tsv-ből ok_id hiányzik — kézzel pótlandó')
    print('javítótábla:', len(mai_sorok), '->', len(ki_sorok))

    if a.ir:
        def ir(ut, sorok):
            with open(os.path.join(g, ut), 'w', encoding='utf-8', newline='') as f:
                f.write('\n'.join(sorok) + '\n')
        ir(JAVITAS, mai_fej + ki_sorok)
        ir(OKOK, ki_ok)
        ir(BESOROLAS, ['# F241-KI23.9: a törölt BDB-javítósorok besorolása (alap: %s). | forras=archivum/bdb_egyreteg/'
                       'javitotabla.py | ts=2026-12-23' % a.alap,
                       'strong\tkulcs\thibas_alak\tjavitott_alak\ttetel\tosztaly\tok\tgazda\ttiltolista_csoport'] +
           ['\t'.join((d['strong'], d['kulcs'], d['hibas_alak'], d['javitott_alak'], d['tetel'], o,
                       ok.replace('\t', ' ').replace('\n', ' '), gz, cs)) for d, o, ok, gz, cs in eredmeny])
        print('kiírva')


if __name__ == '__main__':
    main()
