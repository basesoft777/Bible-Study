#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pontcim_mero.py -- F241-D20, `pontcim` ok: a BDB-szakaszglossza szabályváltozásának mérése a teljes táblán.

A B17 (jelentés nélküli pontcím) javítása a generátor glosszaszabályában (`kartya_lap._szakasz_glossza`) történik. Ez a
mérő a szabály kimenetét a TELJES `adat/bdb_szakasz_hu.tsv` minden jelölhető során (illesztett, nem üres, nem cím/fej,
kézi címke nélkül) összeveti
  (1) a pontcím-ítélettáblával (`adat/pontcim_itelet.tsv`): a `hiba` ítéletű sornak glosszát kell kapnia (az ítélet
      indoklásának „glossza: X” része az arany), a nem-hiba ítéletű sornak (`alak_szerkezeti`, `kontextusfuggo`,
      `nem_eldontheto`) nem;
  (2) egy alapállapot-pillanatképpel (`--alap`): az ítélettáblán kívüli sor glosszája nem változhat némán;
  (3) a lapgen részlet-kapujával (`kartya_lap.reszletek`): a glossza a forrás szó szerinti részlete legyen.

Futtatás (a repó gyökeréből):
    python eszkozok/pontcim_mero.py --pillanatkep <ki.tsv>        # alapállapot mentése
    python eszkozok/pontcim_mero.py --alap <alap.tsv> [--reszlet]  # mérés az alaphoz képest

LAPI MÓD (`--lapi`): a fenti soronkénti mérő a `bdb_szakasz_hu.tsv` SORAIN mér, a lap viszont a `(bdb_id, utvonal)` szerint
ÖSSZEVONT szakaszt glosszázza (B78-javítás, zárójel-javítás, `kartya_fa`). A lapi mód pontosan a lap bemenetét és hívását
használja (`gerinc.kartya_fa` -> `_szakasz_glossza` az összecsukott futamra, `_kibontott_cim` (a main-en még
`bdb_olvasoi_glossza`/`_bdb_morfo_glossza`) a kibontott szakasz címére), így a régi (main) és az új kód kimenete egységenként (`strong|bdb_id|utvonal`) összevethető
(a Codex és az Opus lelete: a soronkénti mérés az összevont egységek változását nem látta).
    python eszkozok/pontcim_mero.py --lapi --pillanatkep <ki.tsv>
    python eszkozok/pontcim_mero.py --lapi --alap <regi.tsv> [--uj <uj.tsv>] --valtozasok <valt.tsv> [--kapu]
NÉZETEK (`--nezetek`, vesszős lista; alapértelmezés mind a 7): a lap minden glossza-hívása, nem csak az összegzés és a kibontott cím.
  BDB:    osszegzes, kibontott, token (a 2. tábla token-jelentése), fej (a szócikk fej-glosszája; kulcs `strong|bdb_id|fej`);
  Thayer: thayer_osszegzes, thayer_kibontott, thayer_fej (a G-Strongok `thayer_fa`-ja; kulcs `strong|thayer|utvonal`).
A régi (csak két nézetes) pillanatképek olvashatók: az összevetésnél csak a MINDKÉT oldalon szereplő nézetek számítanak (a
nézetkészletet a fájl sorai adják), a hiányzó nézetet a stdout kiírja. A Thayer-nézetekre nincs pontcim-ítélet (az ítélettábla
BDB-sorokat tartalmaz): az egység-ítélet üres, így ítéletet kérnek (nem gépi); ez így helyes.
A változásokat gépi előbesorolás (`gepi`) látja el; az ítéletet (javulas / semleges / romlas) az ember adja, és a
`--valtozasok` fájlban megőrződik, ha a (kulcs, nezet, regi, uj) négyes változatlan.
"""
import argparse
import inspect
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESZKOZOK = os.path.join(GYOKER, 'eszkozok')
ADAT = os.path.join(GYOKER, 'adat')
sys.path.insert(0, ESZKOZOK)


def tsv(ut):
    with open(ut, encoding='utf-8') as f:
        return [s.rstrip('\n').split('\t') for s in f if not s.startswith('#')]


def jelolheto_sorok(csak_illeszkedik=False):
    """[(strong, sorszam, jel, hu, (bdb_id, utvonal))]: a lapgen B18-ja minden kategóriát olvas (`gerinc.b18_bdb_szakasz_hu`), ezért alapból
    minden nem üres, nem cím/fej, kézi címke nélküli sor; `csak_illeszkedik`: a `pontcim_jeloltek` előszűrője (a
    független ellenőr S1-lelete, F241-D20: a csak illesztett sorokra szűkített mérés 468 lapi változást nem látott)."""
    cimke = {(s[1], s[3]) for s in tsv(os.path.join(ADAT, 'szotar_szakasz_cimke.tsv'))[1:] if len(s) > 3 and s[0] == 'BDB'}
    sorok = tsv(os.path.join(ADAT, 'bdb_szakasz_hu.tsv'))
    i = {k: n for n, k in enumerate(sorok[0])}
    ki = []
    for s in sorok[1:]:
        if len(s) <= i['szoveg_hu'] or (csak_illeszkedik and s[i['kategoria']] != 'illeszkedik') or not s[i['szoveg_hu']].strip():
            continue
        ut = s[i['utvonal']]
        if ut.startswith(('cim', 'fej')) or (s[i['strong']], ut) in cimke:
            continue
        ki.append((s[i['strong']], s[i['sorszam']], s[i['jel']], s[i['szoveg_hu']], (s[i['bdb_id']], ut)))
    return ki


def itelet():
    """{(strong, sorszam): (itelet, arany_glossza)}"""
    ki = {}
    for s in tsv(os.path.join(ADAT, 'pontcim_itelet.tsv'))[1:]:
        if len(s) < 7:
            continue
        m = re.search(r'glossza:\s*(.*?);\s', s[6] + ' ')
        ki[(s[0], s[1])] = (s[5], m.group(1).strip() if m else '')
    return ki


def norm(g):
    return re.sub(r'\s+', ' ', (g or '').lower()).strip(' ,;:.')


# --- lapi mód: a lap összevont egységei (strong|bdb_id|utvonal) ------------------------------------------------------

BDB_NEZETEK = ('osszegzes', 'kibontott', 'token', 'fej')
THAYER_NEZETEK = ('thayer_osszegzes', 'thayer_kibontott', 'thayer_fej')
NEZETEK = BDB_NEZETEK + THAYER_NEZETEK
STRONG_HIBA = {'HIBA': BDB_NEZETEK, 'HIBA:thayer_fa': THAYER_NEZETEK}   # a Strong-szintű hibasor nézete -> a csoportja

ITELETEK = ('javulas', 'semleges', 'romlas', '')
VALT_FEJLEC = ('kulcs', 'nezet', 'jel', 'regi', 'uj', 'gepi', 'itelet', 'indok', 'forras')
PILL_FEJLEC = ('kulcs', 'nezet', 'jel', 'glossza', 'hu')
GEPI_TIPUSOK = ('HIBA', 'KULCS_CSAK_REGI', 'KULCS_CSAK_UJ', 'URESRE_NEMHIBA', 'URESBOL_ARANY', 'URESRE', 'URESBOL',
                'ROVIDULES', 'HOSSZABBODAS', 'CSERE')


def szokoz(x):
    """Tab és újsor szóközre (a TSV-cella épségéért)."""
    return re.sub(r'[\t\r\n]', ' ', x or '')


def besorol(regi, uj, egyseg_itelet):
    """(gepi, itelet, indok, forras) két eltérő glosszára. `egyseg_itelet`: az egység sorai
    [(strong, sorszam, itelet_vagy_None, arany)]; `None` itélet = az ítélettáblában nincs a sor."""
    regi, uj = regi or '', uj or ''
    if regi and not uj:
        sorok = list(egyseg_itelet)
        if sorok and all(it is not None for _s, _n, it, _a in sorok) and all(it != 'hiba' for _s, _n, it, _a in sorok):
            return ('URESRE_NEMHIBA', 'javulas', 'az egység minden sora nem-hiba ítéletű (%s)'
                    % ', '.join(sorted({it for _s, _n, it, _a in sorok})), 'gepi')
        return 'URESRE', '', '', ''
    if uj and not regi:
        for st, sz, it, arany in egyseg_itelet:
            if it == 'hiba' and norm(arany) and norm(arany) == norm(uj):
                return 'URESBOL_ARANY', 'javulas', 'arany: %s (%s/%s)' % (arany, st, sz), 'gepi'
        return 'URESBOL', '', '', ''
    if norm(uj) != norm(regi) and norm(uj) in norm(regi):
        return 'ROVIDULES', '', '', ''
    if norm(uj) != norm(regi) and norm(regi) in norm(uj):
        return 'HOSSZABBODAS', '', '', ''
    return 'CSERE', '', '', ''


def egyseg_sorok(sorok_ut=None):
    """{(strong, bdb_id, utvonal): [(strong, sorszam)]} az `adat/bdb_szakasz_hu.tsv` sorairól (oszlopnevek a fejlécből)."""
    sorok = tsv(sorok_ut or os.path.join(ADAT, 'bdb_szakasz_hu.tsv'))
    i = {k: n for n, k in enumerate(sorok[0])}
    ki = {}
    for s in sorok[1:]:
        if len(s) <= i['utvonal']:
            continue
        ki.setdefault((s[i['strong']], s[i['bdb_id']], s[i['utvonal']]), []).append((s[i['strong']], s[i['sorszam']]))
    return ki


def osszevet(alap_sorok, uj_sorok, itelet_map, egyseg_map, meglevo=()):
    """A két oldal összevetése. `alap_sorok`, `uj_sorok`: {(kulcs, nezet): (jel, glossza, hu)}; `itelet_map`:
    {(strong, sorszam): (itelet, arany)}; `egyseg_map`: {(strong, bdb_id, utvonal): [(strong, sorszam)]}; `meglevo`: a
    korábbi valtozasok-fájl sorai (9 mező). Vissza: (valtozasok [9 mezős sorok], megorzott, elavult)."""
    ref = {}
    for r in meglevo:
        r = list(r) + [''] * (9 - len(r))
        if r[8] != 'gepi' and r[6]:
            ref[(r[0], r[1], r[3], r[4])] = (r[6], r[7], r[8])
    ki, hasznalt = [], set()
    for kulcs_nezet in sorted(set(alap_sorok) | set(uj_sorok)):
        kulcs, nezet = kulcs_nezet
        ar, ur = alap_sorok.get(kulcs_nezet), uj_sorok.get(kulcs_nezet)
        regi = ar[1] if ar else ''
        uj = ur[1] if ur else ''
        hib = nezet.startswith('HIBA')
        if ar and ur and regi == uj and not hib:
            continue
        jel = (ur or ar)[0]
        indok = forras = itelet = ''
        if hib:
            gepi = 'HIBA'
        elif not ar:
            gepi = 'KULCS_CSAK_UJ'
        elif not ur:
            gepi = 'KULCS_CSAK_REGI'
        else:
            egyseg = []
            for st, sz in egyseg_map.get(tuple(kulcs.split('|', 2)), []):
                it = itelet_map.get((st, sz))
                egyseg.append((st, sz, it[0] if it else None, it[1] if it else ''))
            gepi, itelet, indok, forras = besorol(regi, uj, egyseg)
        k4 = (kulcs, nezet, regi, uj)
        if k4 in ref:
            itelet, indok, forras = ref[k4]
            hasznalt.add(k4)
        ki.append([kulcs, nezet, jel, regi, uj, gepi, itelet, indok, forras])
    return ki, len(hasznalt), len(ref) - len(hasznalt)


def ervenytelen_itelet(valtozasok):
    """A nem megengedett `itelet` értékű sorok."""
    return [r for r in valtozasok if r[6] not in ITELETEK]


def kapu_hibak(valtozasok):
    """A `--kapu` elbukó sorai: ítélet nélküli vagy romlás."""
    return [r for r in valtozasok if r[6] in ('', 'romlas')]


def osszegzo_sorok(valtozasok, nezetek=NEZETEK):
    """[(előtag, szöveg)]: összesen és az összevetett nézetenként (`osszegzes:`, ..., ha van, `HIBA`)."""
    def sor(rs):
        g = {}
        for r in rs:
            g[r[5]] = g.get(r[5], 0) + 1
        it = {t: sum(1 for r in rs if r[6] == t) for t in ('javulas', 'semleges', 'romlas')}
        return '; '.join(['valtozas=%d' % len(rs)] + ['gepi_%s=%d' % (t, g[t]) for t in GEPI_TIPUSOK if t in g]
                         + ['itelet_%s=%d' % kv for kv in it.items()]
                         + ['itelet_nelkul=%d' % sum(1 for r in rs if not r[6])])
    ki = [('', sor(valtozasok))]
    for nev in tuple(nezetek) + ('HIBA',):
        if nev == 'HIBA':
            rs = [r for r in valtozasok if r[1] in STRONG_HIBA]
        else:
            rs = [r for r in valtozasok if r[1].split(':')[-1] == nev]
        if rs or nev != 'HIBA':
            ki.append((nev + ': ', sor(rs)))
    return ki


def nezetkeszlet(sorok):
    """Az oldalon szereplő nézetek (a fájl sorai adják; a `HIBA:<nézet>` sor is a nézethez tartozik)."""
    return {n.split(':')[-1] for _k, n in sorok} & set(NEZETEK)


def kozos_szuro(sorok, kozos):
    """A pillanatkép sorai a közös nézetekre szűkítve; a Strong-szintű hibasor (`HIBA`, `HIBA:thayer_fa`) a csoportja szerint."""
    def megtart(nezet):
        if nezet in STRONG_HIBA:
            return bool(set(STRONG_HIBA[nezet]) & kozos)
        return nezet.split(':')[-1] in kozos
    return {kn: v for kn, v in sorok.items() if megtart(kn[1])}


def nezet_nevek(szoveg, ap=None):
    """A `--nezetek` vesszős listája kanonikus sorrendben; ismeretlen nevre hiba."""
    kert = [x.strip() for x in szoveg.split(',') if x.strip()]
    rossz = [x for x in kert if x not in NEZETEK]
    if rossz or not kert:
        msg = 'ismeretlen vagy üres --nezetek (%s); megengedett: %s' % (','.join(rossz), ','.join(NEZETEK))
        if ap:
            ap.error(msg)
        raise ValueError(msg)
    return tuple(n for n in NEZETEK if n in kert)


def olvas_pillanatkep(ut):
    """{(kulcs, nezet): (jel, glossza, hu)}"""
    ki = {}
    for s in tsv(ut)[1:]:
        s = s + [''] * (5 - len(s))
        ki[(s[0], s[1])] = (s[2], s[3], s[4])
    return ki


def ir_pillanatkep(ut, sorok):
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(PILL_FEJLEC) + '\n')
        for (kulcs, nezet) in sorted(sorok):
            jel, gl, hu = sorok[(kulcs, nezet)]
            f.write('\t'.join((kulcs, nezet, szokoz(jel), szokoz(gl), szokoz(hu))) + '\n')


def lapi_strongok():
    sorok = tsv(os.path.join(ADAT, 'bdb_szakasz_hu.tsv'))
    i = sorok[0].index('strong')
    return sorted({s[i] for s in sorok[1:] if len(s) > i and s[i]})


def thayer_strongok():
    """A Thayer-szakaszok Strongjai (`adat/thayer_szakaszok.tsv` `strong` oszlopa), rendezve."""
    sorok = tsv(os.path.join(ADAT, 'thayer_szakaszok.tsv'))
    i = sorok[0].index('strong')
    return sorted({s[i] for s in sorok[1:] if len(s) > i and s[i]})


def _hiba_szoveg(e):
    return szokoz('%s: %s' % (type(e).__name__, e))


def _nezet(ki, kulcs, nezet, jel, hu_t, fv):
    """Egy nézet kiszámítása; a hiba `HIBA:<nézet>` sor (nem nyelhető el)."""
    try:
        ki[(kulcs, nezet)] = (jel, szokoz(fv() or ''), hu_t)
    except Exception as e:  # noqa: BLE001
        ki[(kulcs, 'HIBA:' + nezet)] = (jel, _hiba_szoveg(e), hu_t)


def lapi_szamol(strongok=None, nezetek=NEZETEK):
    """A lap bemenetén és hívásain élőben számolt egységek: ({(kulcs, nezet): (jel, glossza, hu)}, hibás Strongok száma).
    `nezetek`: a számolt nézetek (alapból mind a 7). A BDB-nézetek a `strongok` (alapból a `bdb_szakasz_hu.tsv` Strongjai),
    a Thayer-nézetek a `thayer_strongok()` körén futnak. A Thayer `forditasok` objektuma ugyanaz, amelyet a lapgen épít
    (`ubs.b14_forditasok(b)`, a jegyzék-bemenetből; ugyanaz a `b`, mint a gerincé), a szakaszok a `gerinc.thayer_fa`-ból jönnek."""
    import szotari_glossza
    from lapgen.bemenet import jegyzek, gerinc as gerinc_be
    from lapgen.bemenet import kartya_lap as KL
    kk_param = 'kk' in inspect.signature(KL._szakasz_glossza).parameters   # a régi (main) generátoron nincs kk
    kk_arg = lambda kk: (kk,) if kk_param else ()   # noqa: E731
    token_fv = getattr(gerinc_be, 'szakasz_token_glossza', None)   # a módosított generátoron van; a main-en nincs
    nezetek = set(nezetek)
    b = jegyzek.Bemenet(GYOKER)
    g = gerinc_be.gerinc(b)
    ki, hibas = {}, 0
    cimke_nezetek = ('osszegzes', 'kibontott', 'token')
    bdb = [n for n in BDB_NEZETEK if n in nezetek]
    if bdb:
        strongok = strongok if strongok is not None else lapi_strongok()
        for n, strong in enumerate(strongok):
            if n and n % 500 == 0:
                print('  ... BDB %d/%d Strong' % (n, len(strongok)), file=sys.stderr)
            try:
                fa, _elnyelt = g.kartya_fa(strong)
            except Exception as e:      # noqa: BLE001 -- nem nyelhető el némán: HIBA-sor
                hibas += 1
                ki[('%s|*|*' % strong, 'HIBA')] = ('', _hiba_szoveg(e), '')
                continue
            for sz in fa:
                fej = sz.get('fej')
                if 'fej' in nezetek and fej and fej[2]:
                    _nezet(ki, '%s|%s|fej' % (strong, sz['bdb_id']), 'fej', fej[1] or '', szokoz(fej[2]),
                           lambda: (gerinc_be.fej_glossza_szocikk(sz['bdb_id'], fej[2]) if hasattr(gerinc_be, 'fej_glossza_szocikk')
                                    else gerinc_be._fej_glossza(fej[2])))   # a fej: a név szerinti kivétellel; a main: a régi hívás
                for kk, jel, hu, _en, _kat in sz['szakaszok']:
                    kulcs = '%s|%s|%s' % (strong, kk[0], kk[1])
                    hu_t = szokoz(hu)
                    try:
                        cimke = g.cimke_nyers('BDB', strong, kk)
                    except Exception as e:  # noqa: BLE001 -- címke nélkül a címkét használó nézetek nem számolhatók
                        for nezet in cimke_nezetek:
                            if nezet in nezetek:
                                ki[(kulcs, 'HIBA:' + nezet)] = (jel, _hiba_szoveg(e), hu_t)
                        continue
                    if 'osszegzes' in nezetek:
                        _nezet(ki, kulcs, 'osszegzes', jel, hu_t,
                               lambda: KL._szakasz_glossza(jel, cimke, hu, False, *kk_arg(kk)))
                    if 'kibontott' in nezetek:
                        def kibontott():
                            if cimke:
                                return cimke
                            if hasattr(KL, '_kibontott_cim'):     # a fej: a lap saját függvénye (a név szerinti kivétellel)
                                return KL._kibontott_cim(jel, hu, False, kk)
                            cim = KL.szotari_glossza.bdb_olvasoi_glossza(jel, '', hu)   # a main: ugyanez a lánc, a bevezetés előtt
                            return cim or KL._bdb_morfo_glossza(jel, hu)
                        _nezet(ki, kulcs, 'kibontott', jel, hu_t, kibontott)
                    if 'token' in nezetek:
                        _nezet(ki, kulcs, 'token', jel, hu_t,
                               (lambda: token_fv(jel, cimke, hu, kk)) if token_fv
                               else (lambda: szotari_glossza.bdb_olvasoi_glossza(jel, cimke, hu)))
    th = [n for n in THAYER_NEZETEK if n in nezetek]
    if th:
        from lapgen.bemenet import ubs
        forditasok = ubs.b14_forditasok(b)
        th_strongok = thayer_strongok()
        for n, strong in enumerate(th_strongok):
            if n and n % 500 == 0:
                print('  ... Thayer %d/%d Strong' % (n, len(th_strongok)), file=sys.stderr)
            try:
                fa, _elnyelt = g.thayer_fa(strong, forditasok)
                szocikk = fa[0]
            except Exception as e:      # noqa: BLE001
                hibas += 1
                ki[('%s|*|*' % strong, 'HIBA:thayer_fa')] = ('', _hiba_szoveg(e), '')
                continue
            fej = szocikk.get('fej')
            if 'thayer_fej' in nezetek and fej and fej[2]:
                _nezet(ki, '%s|thayer|fej' % strong, 'thayer_fej', fej[1] or '', szokoz(fej[2]),
                       lambda: szotari_glossza.thayer_fej_glossza(fej[2]))
            for kk, jel, hu, _en, _kat in szocikk['szakaszok']:
                kulcs = '%s|thayer|%s' % (strong, kk[1])
                hu_t = szokoz(hu)
                try:
                    cimke = g.cimke_nyers('Thayer', strong, kk)
                except Exception as e:  # noqa: BLE001
                    for nezet in ('thayer_osszegzes', 'thayer_kibontott'):
                        if nezet in nezetek:
                            ki[(kulcs, 'HIBA:' + nezet)] = (jel, _hiba_szoveg(e), hu_t)
                    continue
                if 'thayer_osszegzes' in nezetek:
                    _nezet(ki, kulcs, 'thayer_osszegzes', jel, hu_t,
                           lambda: (KL._szakasz_glossza(jel, cimke, hu, True, *kk_arg(kk)) if hu is not None else ''))

                if 'thayer_kibontott' in nezetek:
                    def th_kibontott():
                        if hu is None:
                            return ''
                        if cimke:
                            return cimke
                        if hasattr(KL, '_kibontott_cim'):
                            return KL._kibontott_cim(jel, hu, True, kk)
                        return szotari_glossza.thayer_glossza(jel, '', hu)
                    _nezet(ki, kulcs, 'thayer_kibontott', jel, hu_t, th_kibontott)
    return ki, hibas


def lapi_main(a, ap):
    if a.reszlet or a.csak_illeszkedik:
        ap.error('a --lapi mód nem használja a --reszlet és --csak-illeszkedik kapcsolókat')
    nezetek = nezet_nevek(a.nezetek, ap)
    if a.pillanatkep:
        ki, hibas = lapi_szamol(nezetek=nezetek)
        ir_pillanatkep(a.pillanatkep, ki)
        egysegek = len({k for k, _n in ki if not k.endswith('|*|*')})
        print('egyseg=%d; sor=%d; hibas_strong=%d; nezetek=%s' % (egysegek, len(ki), hibas, ','.join(nezetek)))
        for nev in nezetek:
            print('  %s: %d sor' % (nev, sum(1 for _k, n in ki if n.split(':')[-1] == nev)))
        return 0
    if not (a.alap and a.valtozasok):
        ap.error('a --lapi mód: --pillanatkep <ki> VAGY --alap <regi> --valtozasok <valt>')
    alap = olvas_pillanatkep(a.alap)
    if a.uj:
        uj, hibas = olvas_pillanatkep(a.uj), None
    else:
        uj, hibas = lapi_szamol(nezetek=nezetek)
    hibas_db = hibas if hibas is not None else sum(1 for k, n in uj if n in STRONG_HIBA)
    n_alap, n_uj = nezetkeszlet(alap), nezetkeszlet(uj)
    kozos = n_alap & n_uj
    print('nezet_csak_alapban=%s; nezet_csak_ujban=%s; osszevetett_nezetek=%s' % (
        ','.join(n for n in NEZETEK if n in n_alap - n_uj) or '-', ','.join(n for n in NEZETEK if n in n_uj - n_alap) or '-',
        ','.join(n for n in NEZETEK if n in kozos) or '-'))
    alap, uj = kozos_szuro(alap, kozos), kozos_szuro(uj, kozos)
    meglevo, megjegyzes = [], []
    letezett = os.path.exists(a.valtozasok)
    if letezett:
        meglevo = [s + [''] * (9 - len(s)) for s in tsv(a.valtozasok)[1:]]
        with open(a.valtozasok, encoding='utf-8') as f:     # a fájl eleji `#` (proveniencia) sorai megmaradnak
            for s in f:
                if not s.startswith('#'):
                    break
                megjegyzes.append(s.rstrip('\n'))
    # a nem összevetett nézetek meglévő sorai érintetlenül maradnak (a szűkebb `--nezetek` nem veszít ítéletet)
    # a `HIBA:<nézet>` sor a nézetéhez, a Strong-szintű `HIBA` sor minden mért nézethez tartozik (a független ellenőr 3. köre: a régi
    # HIBA-sor különben a megtartottak közé került, a tartós hibánál kétszer íródott ki, a megszűnt hibánál bennragadt)
    def mert(nezet):
        return nezet == 'HIBA' or (nezet[5:] if nezet.startswith('HIBA:') else nezet) in kozos
    megtartott = [r for r in meglevo if not mert(r[1])]
    meglevo = [r for r in meglevo if mert(r[1])]
    valt, megorzott, elavult = osszevet(alap, uj, itelet(), egyseg_sorok(), meglevo)
    rossz = ervenytelen_itelet(valt)
    if rossz:
        print('HIBA: nem megengedett itelet (%s):' % '/'.join(x or '(üres)' for x in ITELETEK), file=sys.stderr)
        for r in rossz[:50]:
            print('  %s|%s itelet=%r' % (r[0], r[1], r[6]), file=sys.stderr)
        return 1
    with open(a.valtozasok, 'w', encoding='utf-8', newline='\n') as f:
        for m in megjegyzes:
            f.write(m + '\n')
        f.write('\t'.join(VALT_FEJLEC) + '\n')
        for r in sorted(valt + megtartott, key=lambda r: (r[0], r[1])):
            f.write('\t'.join(szokoz(x) for x in r) + '\n')
    if letezett:
        print('megorzott=%d' % megorzott)
        print('elavult_itelet=%d' % elavult)
    print('hibas_strong=%d' % hibas_db)
    for elotag, szoveg in osszegzo_sorok(valt, [n for n in NEZETEK if n in kozos]):
        print(elotag + szoveg)
    if a.kapu:
        if hibas_db or n_alap != n_uj:
            print('KAPU: a mérés nem teljes (hibás Strong: %d; csak az egyik oldalon mért nézet: %s)'
                  % (hibas_db, ','.join(sorted(n_alap ^ n_uj)) or '-'))
            return 1
        rossz = kapu_hibak(valt)
        if rossz:
            print('KAPU: %d ítélet nélküli vagy romlás sor (legfeljebb 50):' % len(rossz))
            for r in rossz[:50]:
                print('  %s\t%s\t%s\titelet=%s' % (r[0], r[1], r[5], r[6] or '(nincs)'))
            return 1
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pillanatkep')
    ap.add_argument('--alap')
    ap.add_argument('--reszlet', action='store_true', help='soronkénti lista')
    ap.add_argument('--csak-illeszkedik', action='store_true', help='csak a B17-jelölhető (illesztett) sorok')
    ap.add_argument('--lapi', action='store_true', help='a lap összevont egységein mér (strong|bdb_id|utvonal)')
    ap.add_argument('--uj', help='--lapi --alap: kész új pillanatkép (különben élőben számol)')
    ap.add_argument('--valtozasok', help='--lapi --alap: a változások TSV-je (az ítéletek megőrződnek)')
    ap.add_argument('--nezetek', default=','.join(NEZETEK), help='--lapi: a mért nézetek vesszős listája (alap: mind a 7)')
    ap.add_argument('--kapu', action='store_true', help='--lapi: 1-es kilépés ítélet nélküli vagy romlás sornál')
    a = ap.parse_args()
    if a.lapi:
        sys.exit(lapi_main(a, ap))
    if a.uj or a.valtozasok or a.kapu or a.nezetek != ','.join(NEZETEK):
        ap.error('--uj, --valtozasok, --kapu, --nezetek csak --lapi móddal')
    from lapgen.bemenet import kartya_lap as KL
    sorok = jelolheto_sorok(a.csak_illeszkedik)
    import inspect
    kk_param = 'kk' in inspect.signature(KL._szakasz_glossza).parameters   # a régi (main) generátoron nincs kk
    ki = {(st, sz): (KL._szakasz_glossza(j, None, hu, False, *((kk,) if kk_param else ())) or '')
          for st, sz, j, hu, kk in sorok}
    if a.pillanatkep:
        with open(a.pillanatkep, 'w', encoding='utf-8', newline='\n') as f:
            f.write('strong\tsorszam\tglossza\n')
            for (st, sz), g in ki.items():
                f.write('\t'.join((st, sz, g)) + '\n')
        print('pillanatkép: %d sor' % len(ki))
        return
    alap = {}
    if a.alap:
        alap = {(s[0], s[1]): (s[2] if len(s) > 2 else '') for s in tsv(a.alap)[1:]}
    it = itelet()
    hu = {(st, sz): h for st, sz, j, h, _kk in sorok}
    db = dict(hiba_ures=0, hiba_pontos=0, hiba_resz=0, hiba_elter=0, hiba_arany_nelkul=0, forditott=0, kivul_valtozott=0,
              belul_valtozott=0, nem_reszlet=0, uj_glossza=0, eltunt_glossza=0, kiesett_alapbol=0, uj_kulcs=0)
    sorlista = []
    # a mérés kulcskészlete az alap és a mai kulcsok uniója: az alapból kieső sor glosszavesztése is látszik (külső bírálat 9.)
    for k in sorted(set(alap) - set(ki)):
        db['kiesett_alapbol'] += 1
        sorlista.append(('KIESETT_ALAPBOL', k, '', alap[k]))
    if alap:
        for k in sorted(set(ki) - set(alap)):
            db['uj_kulcs'] += 1
            sorlista.append(('UJ_KULCS', k, ki[k], ''))
    for k, g in ki.items():
        if g and not KL.reszletek(g[:-1] if g.endswith('…') else g, hu[k]):
            db['nem_reszlet'] += 1
            sorlista.append(('NEM_RESZLET', k, g, ''))
        regi = alap.get(k)
        if regi is not None and regi != g:
            if not regi:
                db['uj_glossza'] += 1
            elif not g:
                db['eltunt_glossza'] += 1
            elif k not in it:
                db['kivul_valtozott'] += 1
        t = it.get(k)
        if t is None:
            if regi is not None and regi != g:
                sorlista.append(('KIVUL_VALTOZOTT', k, g, regi))
            continue
        ite, arany = t
        # az ítélettáblán belüli sor változása az alaphoz képest is listázódik (az arany-egyezés a romlást nem mutatja:
        # külső bírálat 1. és 8.)
        if regi is not None and regi != g:
            db['belul_valtozott'] += 1
            sorlista.append(('BELUL_VALTOZOTT:' + ite, k, g, regi))
        if ite == 'hiba':
            if not g:
                db['hiba_ures'] += 1
                sorlista.append(('HIBA_URES', k, '', arany))
            elif not norm(arany):
                db['hiba_arany_nelkul'] += 1           # az üres arany nem adhat részleges egyezést (külső bírálat 10.)
                sorlista.append(('HIBA_ARANY_NELKUL', k, g, ''))
            elif norm(g) == norm(arany):
                db['hiba_pontos'] += 1
            elif norm(g) in norm(arany) or norm(arany) in norm(g):
                db['hiba_resz'] += 1
                sorlista.append(('HIBA_RESZ', k, g, arany))
            else:
                db['hiba_elter'] += 1
                sorlista.append(('HIBA_ELTER', k, g, arany))
        elif g:
            db['forditott'] += 1
            sorlista.append(('FORDITOTT:' + ite, k, g, ''))
    print('; '.join('%s=%d' % kv for kv in db.items()))
    if a.reszlet:
        for tip, k, g, arany in sorted(sorlista):
            print('%s\t%s|%s\t%r\t%r' % (tip, k[0], k[1], g, arany))


if __name__ == '__main__':
    main()
