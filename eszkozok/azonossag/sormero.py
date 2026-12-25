#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: négy szám azokra a láncokra, amelyeknek az adata nem szótártábla: `lxx` (a Macula-token görög Strongja), `lxx_hid`
(`adat/kulso/lxx_bridge.tsv`) és `karoli_kh` (`konkordancia/Karoli_kereszthivatkozasok.tsv`).

A rétegek: nyers (a mai fájl), adatbázis (a `sqlite_epit` saját tábla-építői), cikk (a cikket adó függvény) és olvasó (az
olvasó saját render-függvénye). Ítélet: `J` jó, `R` a régi érték látszik, `H` hiányzik vagy nem mérhető (bukás), `-` nem
értelmezhető, okkal. A naplót a `naplo.py` olvassa, a napló `alap` commitjának tábláját a git adja.

`lxx_hid`: a nyers réteg mércéje a beírás utáni nyers tábla. A fogyasztói rétegek (adatbázis, cikk, olvasó) a híd-táblát
a `lxx_strong_javitas` rétegen át kapják, ezért ott a várt érték a beírás utáni táblából és a még beíratlan, élő
javítótábla-tokenek hatásából számolódik (a `bridge_sorok` szabálya, itt külön számolva, nem a fogyasztó kimenetéből).
A nyers táblától eltérést okozó nyitott tokeneket a kimenet név szerint kiírja.

A lánc a naplója táblája szerint kerül ide (`illik`); minden más lánc a `naplo.py` ágán marad.

A megjelenítő függvényeket a mérő külön folyamatban a `--gyoker` fájából importálja:
    python eszkozok/azonossag/sormero.py --gyoker DIR      (a feladat JSON-ban a stdin-en)

TSV-olvasás split('\\t') (a csv modul nélkül).
"""
import argparse
import collections
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

_ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _ITT)
sys.path.append(os.path.dirname(_ITT))      # lxx_strong_javitas (a javítótábla szabálya)
import naplo  # noqa: E402

LXX_TABLA = 'konkordancia/Macula_heber_'
HID_TABLA = 'adat/kulso/lxx_bridge.tsv'
KH_TABLA = 'konkordancia/Karoli_kereszthivatkozasok.tsv'
RETEGEK = (('nyers', 'nyers'), ('adatbazis', 'adatbázis'), ('cikk', 'cikk (lap nélkül mérve)'), ('olvaso', 'olvasó'))
OLVASO_HID_DB = 10          # `blokkok._f_lxx_bridge`: a lista eleje
HIBA_SOR_MAX = 50
CIKK_LXX_NINCS = ('a cikk LXX-blokkjai nem a Macula-token görög Strongját olvassák (LXX_OS, lxx_dontesek, '
                  'LXX_versszintu_parok); a Macula-pár a cikkbe csak a lxx_bridge összesítésén át jut (lxx_hid)')


class Hiba(Exception):
    pass


# -- a napló ---------------------------------------------------------------------------------------------------------

def lanc_fajtaja(sorok):
    """'lxx' | 'lxx_hid' | 'karoli_kh' | None a napló sorainak táblája (és mezője) szerint; vegyes naplónál None."""
    if not sorok:
        return None
    t = {r['tabla'] for r in sorok}
    if all(x.startswith(LXX_TABLA) for x in t) and {r['mezo'] for r in sorok} == {'gorog_strong'}:
        return 'lxx'
    if t == {HID_TABLA}:
        return 'lxx_hid'
    if t == {KH_TABLA}:
        return 'karoli_kh'
    return None


def naplo_sorok(fajlok, lanc):
    alap, sorok = None, []
    for f in fajlok:
        a, s = naplo.naplo_olvas(f, lanc)
        alap = alap or a
        sorok += s
    return alap, sorok


def illik(gyoker, lanc, fajlok=None):
    """Ide tartozik-e a lánc. Hibás vagy hiányzó naplónál hamis: azt a `naplo.negy_szam` ága jelenti."""
    fajlok = naplo.naplo_fajlok(gyoker, lanc) if fajlok is None else fajlok
    try:
        return lanc_fajtaja(naplo_sorok(fajlok, lanc)[1]) is not None
    except (naplo.NaploHiba, OSError):
        return False


def elo_sorok(sorok):
    """Az élő (vissza nem vont) csere-sorok."""
    halott = {r['vonatkozik'] for r in sorok if r['fajta'] == 'visszavonas'}
    return [r for r in sorok if r['fajta'] == 'csere' and r['azon'] not in halott]


def _dekod(s):
    if not s:
        return None
    v = json.loads(s)
    if not isinstance(v, str):
        raise naplo.NaploHiba('rosszul kódolt sor: %s' % s[:80])
    return v


def _tabla_sorok(szoveg):
    return [x.rstrip('\r') for x in szoveg.lstrip('﻿').split('\n') if x.rstrip('\r')]


def _fajl(gyoker, rel):
    with open(os.path.join(gyoker, *rel.split('/')), encoding='utf-8-sig', newline='') as f:
        return f.read()


# -- a számláló ------------------------------------------------------------------------------------------------------

class Szamok:
    def __init__(self):
        self.szam = {n: [0, 0, collections.Counter()] for n, _c in RETEGEK}
        self.hibak = []
        self.megjegyzesek = []

    def jegyez(self, reteg, azon, jegy, ok=''):
        sz = self.szam[reteg]
        if jegy == '-':
            sz[2][ok] += 1
            return
        sz[1] += 1
        if jegy == 'J':
            sz[0] += 1
        else:
            self.hibak.append('%s %s: %s %s' % (reteg, azon, jegy, ok))

    def kimenet(self):
        rendben, ki = not self.hibak, []
        for nev, cim in RETEGEK:
            jo, n, okok = self.szam[nev]
            sor = '%s %d/%d' % (cim, jo, n)
            if okok:
                sor += '; `-` %d: %s' % (sum(okok.values()), ', '.join('%s (%d)' % x for x in sorted(okok.items())))
            elif not n:
                rendben = False
                sor += '; nem mért és nincs ok'
            ki.append(sor)
        ki += self.megjegyzesek[:HIBA_SOR_MAX]
        if len(self.megjegyzesek) > HIBA_SOR_MAX:
            ki.append('… és még %d nyitott token' % (len(self.megjegyzesek) - HIBA_SOR_MAX))
        ki += self.hibak[:HIBA_SOR_MAX]
        if len(self.hibak) > HIBA_SOR_MAX:
            ki.append('… és még %d hiba' % (len(self.hibak) - HIBA_SOR_MAX))
        return rendben, ki


# -- ítéletek ----------------------------------------------------------------------------------------------------------

def egy_ertek(kapott, uj, regi):
    """Egy megjelenített érték: az új -> J, a régi -> R, más vagy semmi -> H."""
    if kapott == uj:
        return 'J', ''
    if kapott == regi:
        return 'R', 'a régi érték látszik: %r' % (regi,)
    return 'H', 'sem az új, sem a régi: %r (várt %r)' % (kapott, uj)


def nyers_itelet(mai, vart, regi, uj):
    """Sorműveletre: a mai fájl sorainak száma a naplóból visszajátszott várt számmal (`mai`, `vart`: Counter)."""
    if regi is not None and mai[regi] > vart[regi]:
        return 'R', 'a törölt vagy lecserélt régi sor még áll: %r' % regi[:80]
    if uj is not None and mai[uj] < vart[uj]:
        return 'H', 'az új sor hiányzik: %r' % uj[:80]
    if regi is not None and mai[regi] < vart[regi]:
        return 'H', 'a régi sorból kevesebb áll a vártnál: %r' % regi[:80]
    return 'J', ''


def kh_itelet(muvelet, volt, kell, van):
    """`volt` / `kell`: a réteg szűrője szerint a sor a beírás előtt / után a fogyasztónál áll-e; `van`: a mai állapot."""
    if muvelet == 'sor_beszuras':
        if not kell:
            return '-', 'a beszúrt sor nem MEK-megerősített: a fogyasztó nem kapja'
        return ('J', '') if van else ('H', 'a beszúrt sor nem látszik')
    if kell:
        return '-', 'a törölt sor kulcsát a fogyasztó más sorból (MEK vagy megmaradt sor) is kapja'
    if not volt:
        return '-', 'a törölt sor nem MEK-megerősített: a fogyasztó eddig sem kapta'
    return ('R', 'a törölt sor még látszik') if van else ('J', '')


def lista_itelet(lista, g, uj, regi, vart_benne):
    """Híd-lista ({görög Strong: darab}): a görög szó darabja; ha nem fér be, `-` csak akkor, ha a várt listában sem áll."""
    if g in lista:
        return egy_ertek(lista[g], uj, regi)
    if vart_benne:
        return 'H', 'a sor a listából hiányzik, pedig a várt tábla szerint benne kell lennie'
    return '-', 'a sor nem fér a listába (a legnagyobb darabszámúak látszanak)'


def hid_lista(vart_sorok, heber, limit, kizart=()):
    """A várt táblából a héber szó listája: {görög: darab}, darab szerint csökkenő, `kizart` nélkül, `limit` elemig."""
    sorok = sorted(((int(c), g) for h, g, c in vart_sorok if h == heber and g not in kizart), key=lambda x: (-x[0], x[1]))
    return {g: c for c, g in sorok[:limit]}


# -- a három lánc ----------------------------------------------------------------------------------------------------

def mer_lxx(gyoker, sorok, olvaso, mero, sz):
    cellak, info = {}, {}
    tablak = {}
    for r in sorok:
        if r['fajta'] == 'szarmaztatott':
            continue
        kulcs = naplo.kulcs_bont(r['kulcs'])
        if r['tabla'] not in tablak:
            tablak[r['tabla']] = naplo.Tabla(olvaso(r['tabla']), r['tabla'])
        t = tablak[r['tabla']]
        i = t.keres(kulcs)
        ck = (r['tabla'], i, r['mezo'])
        if ck not in cellak:
            cellak[ck] = naplo.Cella(t.cella(i, r['mezo']))
        cellak[ck].lep(int(r['pozicio']), r['regi'], r['uj'], r['azon'] if r['fajta'] == 'csere' else None)
        info[r['azon']] = (ck, kulcs.get('xml_id', ''))
    elemek = [(r['azon'],) + info[r['azon']] for r in elo_sorok(sorok)]
    if not elemek:
        raise Hiba('nincs élő csere a naplóban (N = 0)')
    mai = {}
    for azon, ck, xml in elemek:
        if ck[0] not in mai:
            mai[ck[0]] = naplo.Tabla(_fajl(gyoker, ck[0]), ck[0])
    teny = mero(gyoker, {'lanc': 'lxx', 'xml': sorted({x for _a, _c, x in elemek}),
                         'ertekek': sorted({v for _a, c, _x in elemek for v in (cellak[c].alap, cellak[c].szoveg)})})
    norm = teny['norm']
    for azon, ck, xml in elemek:
        c = cellak[ck]
        regi, uj = c.alap, c.szoveg
        cim = '%s %s' % (azon, xml)
        t = mai[ck[0]]
        try:
            most = t.cella(t.keres({'xml_id': xml}), ck[2])
            sz.jegyez('nyers', cim, *egy_ertek(most, uj, regi))
        except naplo.NaploHiba as x:
            sz.jegyez('nyers', cim, 'H', str(x))
        e = teny['tokenek'].get(xml)
        sz.jegyez('cikk', cim, '-', CIKK_LXX_NINCS)
        if e is None:
            sz.jegyez('adatbazis', cim, 'H', 'a token nincs a token_macula táblában')
            sz.jegyez('olvaso', cim, 'H', 'a token nincs a token_macula táblában')
            continue
        sz.jegyez('adatbazis', cim, *egy_ertek(e['db'], norm[uj], norm[regi]))
        if not e['igehely']:
            sz.jegyez('olvaso', cim, '-', 'a tokenhez nincs Károli-vers: a vers LXX-nézetében nem jelenik meg')
        elif e['olvaso'] is None:
            sz.jegyez('olvaso', cim, 'H', 'a vers LXX-nézete a tokenre nem ad sort')
        else:
            van = set(e['olvaso'])
            if norm[regi] in van:
                sz.jegyez('olvaso', cim, 'R', 'a régi Strong látszik: %s' % norm[regi])
            else:
                sz.jegyez('olvaso', cim, *(('J', '') if norm[uj] in van else ('H', 'az új Strong nem látszik: %s' % norm[uj])))


def _sorok_valtozas(sorok):
    """[(azon, muvelet, régi sor vagy None, új sor vagy None)] az élő naplósorokból."""
    ki = [(r['azon'], r['mezo'], _dekod(r['regi']), _dekod(r['uj'])) for r in elo_sorok(sorok)]
    if not ki:
        raise Hiba('nincs élő csere a naplóban (N = 0)')
    return ki


def _alap_es_vart(olvaso, rel, elemek):
    alap = collections.Counter(_tabla_sorok(olvaso(rel)))
    vart = collections.Counter(alap)
    for _a, _m, regi, uj in elemek:
        if regi is not None:
            vart[regi] -= 1
        if uj is not None:
            vart[uj] += 1
    return alap, +vart


def nyitott_tokenek(gyoker):
    """A mai fa még beíratlan, élő javítótábla-tokenjei: ([(xml_id, héber, nyers görög, javított görög)], a javítás utáni
    (héber, görög) darabszámok minden Macula-tokenre)."""
    import lxx_strong_javitas as LXJ
    nyitott, teljes = [], collections.Counter()
    try:
        jt = LXJ.javitasok(gyoker)
        for f in LXJ.macula_fajlok(os.path.join(gyoker, 'konkordancia')):
            for r in LXJ.tsv(f)[1]:
                h = (r.get('strong') or '').strip()
                g, javitva = LXJ.javit(r.get('gorog_lxx', ''), r.get('gorog_strong', ''), jt)
                if not h:
                    continue
                if g:
                    teljes[(h, g)] += 1
                if javitva:
                    nyitott.append((r.get('xml_id', ''), h, LXJ.strong_g(r.get('gorog_strong')), g))
    except (OSError, ValueError) as x:
        raise Hiba('a javítótábla-réteg nem olvasható: %s' % x)
    return nyitott, teljes


def hid_fogyasztoi(tabla_sorok, nyitott, teljes):
    """{(héber, görög): darab}: a híd-tábla sorai a nyitott tokenek hatásával (a `bridge_sorok` szabálya)."""
    import lxx_strong_javitas as LXJ
    delta = collections.Counter()
    for _x, h, regi, uj in nyitott:
        delta[(h, regi)] -= 1
        if uj:
            delta[(h, uj)] += 1
    ki, latott = {}, set()
    for h, g, c in tabla_sorok:
        k = (h, LXJ.strong_g(g))
        latott.add(k)
        if int(c) + delta[k] > 0:
            ki[k] = int(c) + delta[k]
    for k, d in delta.items():
        if k not in latott and d > 0 and teljes[k] >= LXJ.BRIDGE_KUSZOB:
            ki[k] = teljes[k]
    return ki


def mer_hid(gyoker, sorok, olvaso, mero, sz):
    elemek = _sorok_valtozas(sorok)
    alap, vart = _alap_es_vart(olvaso, HID_TABLA, elemek)
    mai = collections.Counter(_tabla_sorok(_fajl(gyoker, HID_TABLA)))
    nyers_vart = [s.split('\t') for s in vart.elements() if s.startswith('H')]
    nyitott, teljes = nyitott_tokenek(gyoker)
    kell = hid_fogyasztoi(nyers_vart, nyitott, teljes)
    volt = hid_fogyasztoi([s.split('\t') for s in alap.elements() if s.startswith('H')], nyitott, teljes)
    vart_sorok = [(h, g, c) for (h, g), c in kell.items()]
    heberek = sorted({x.split('\t')[0] for _a, _m, r, u in elemek for x in (r, u) if x})
    nyers_kell = {(h, g): int(c) for h, g, c in nyers_vart}
    elter = {k for k in set(kell) | set(nyers_kell) if kell.get(k) != nyers_kell.get(k)}
    for xml, h, g_regi, g_uj in sorted(nyitott):
        if h in heberek and ((h, g_regi) in elter or (h, g_uj) in elter):
            sz.megjegyzesek.append('nyitott token (a fogyasztói várt érték eltér a nyers táblától): %s %s %s -> %s'
                                   % (xml, h, g_regi, g_uj or '(nincs görög)'))
    teny = mero(gyoker, {'lanc': 'lxx_hid', 'heberek': heberek})
    for azon, _muv, regi, uj in elemek:
        sorpar = (uj or regi).split('\t')
        heber, g = sorpar[0], sorpar[1]
        cim = '%s %s %s' % (azon, heber, g)
        sz.jegyez('nyers', cim, *nyers_itelet(mai, vart, regi, uj))
        u, r = kell.get((heber, g)), volt.get((heber, g))
        db = teny['db'].get(heber, {})
        sz.jegyez('adatbazis', cim, *egy_ertek(db.get(g), u, r))
        gr = teny['grammatikai']
        kizart = () if heber in gr else set(gr)
        for reteg, limit, ki in (('cikk', teny['cikk_max'], kizart), ('olvaso', OLVASO_HID_DB, ())):
            lista = teny[reteg].get(heber, {})
            if u is None and g not in lista:
                sz.jegyez(reteg, cim, '-', 'a várt számítás szerint a pár nem áll')
            else:
                sz.jegyez(reteg, cim, *lista_itelet(lista, g, u, r, g in hid_lista(vart_sorok, heber, limit, ki)))


def mer_kh(gyoker, sorok, olvaso, mero, sz):
    elemek = _sorok_valtozas(sorok)
    alap, vart = _alap_es_vart(olvaso, KH_TABLA, elemek)
    mai = collections.Counter(_tabla_sorok(_fajl(gyoker, KH_TABLA)))

    def par(s):
        m = s.split('\t')
        return m[0], m[1]
    muveletek = []
    for azon, _muv, regi, uj in elemek:
        sz.jegyez('nyers', azon, *nyers_itelet(mai, vart, regi, uj))
        if regi is not None:
            muveletek.append((azon, 'sor_torles', par(regi)))
        if uj is not None:
            muveletek.append((azon, 'sor_beszuras', par(uj)))
    teny = mero(gyoker, {'lanc': 'karoli_kh', 'parok': sorted({p for _a, _m, p in muveletek}),
                         'alap': sorted({par(s) for s in alap if '\t' in s}),
                         'vart': sorted({par(s) for s in vart if '\t' in s})})
    adat = {tuple(p): v for p, v in teny['parok']}
    for azon, muv, p in muveletek:
        e = adat.get(p)
        cim = '%s %s -> %s' % (azon, p[0], p[1])
        for reteg in ('adatbazis', 'cikk', 'olvaso'):
            if e is None:
                sz.jegyez(reteg, cim, 'H', 'a mérő a sorra nem adott tényt')
            elif e[reteg] is None:
                sz.jegyez(reteg, cim, '-', 'a hivatkozás nem képezhető le')
            else:
                sz.jegyez(reteg, cim, *kh_itelet(muv, *e[reteg]))


MEROK = {'lxx': mer_lxx, 'lxx_hid': mer_hid, 'karoli_kh': mer_kh}


def negy_szam(gyoker, lanc, mero=None, olvaso_gyar=None, fajlok=None):
    """(rendben-e, kimeneti sorok), mint a `naplo.negy_szam`. `mero`: (gyoker, feladat) -> tények a mai fáról."""
    olvaso_gyar = olvaso_gyar or (lambda sha: naplo.git_olvaso(gyoker, sha))
    fajlok = naplo.naplo_fajlok(gyoker, lanc) if fajlok is None else fajlok
    if not fajlok:
        return False, ['hiányzó napló: %s/%s/naplo.tsv' % (naplo.NAPLO_MAPPA, lanc)]
    try:
        alap, sorok = naplo_sorok(fajlok, lanc)
        if not sorok:
            return False, ['üres napló (N = 0)']
        fajta = lanc_fajtaja(sorok)
        if fajta is None:
            return False, ['naplóhiba: a sorműveleti mérő ezt a táblát nem méri: %s'
                           % ', '.join(sorted({r['tabla'] for r in sorok})[:5])]
        sz = Szamok()
        MEROK[fajta](gyoker, sorok, olvaso_gyar(alap), mero or kulso_mero, sz)
        if not sum(n for _j, n, _o in sz.szam.values()):
            return False, ['a mérő 0 elemet vizsgált']
        return sz.kimenet()
    except Hiba as e:
        return False, [str(e)]
    except naplo.NaploHiba as e:
        return False, ['naplóhiba: %s' % e]


def kulso_mero(gyoker, feladat):
    r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--gyoker', gyoker],
                       input=json.dumps(feladat, ensure_ascii=False).encode('utf-8'), capture_output=True,
                       env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    if r.returncode:
        raise RuntimeError('a sormérő hibával állt le:\n%s' % r.stderr.decode('utf-8', 'replace')[-3000:])
    return json.loads(r.stdout.decode('utf-8').rstrip().split('\n')[-1])


# -- a tények a `--gyoker` fájából (külön folyamat) ------------------------------------------------------------------

def _epito(gy, mit):
    """Csak a kért táblákat építő `sqlite_epit.Epito` memória-adatbázison (a saját tábla-építő metódusaival)."""
    import sqlite3
    import sqlite_epit as S

    class Szuk(S.Epito):
        def licenc_ellenorzes(self, nev, lic):
            return nev in mit and S.Epito.licenc_ellenorzes(self, nev, lic)

        def _lxx_os_fajlok(self):
            return iter(())

        def _nave_vers(self, os_sorok):
            pass

    e = Szuk(gy, os.path.join(gy, '_sormero_nem_irt.db'), 'teljes')
    e.con = sqlite3.connect(':memory:')
    _f, licencek = S.G.tsv_beolvas(os.path.join(e.adat, 'licencek.tsv'))
    e.licencek = {r['dataset']: r for r in licencek}
    e.konyvek = S.Konyvek(S.G.tsv_beolvas(os.path.join(e.konk, 'Konyv_normalizalo_tabla.tsv'))[1])
    karoli = S.G.tsv_beolvas(os.path.join(e.konk, 'Karoli_1908.tsv'))[1]
    e.vi = S.VersIndex(karoli)
    e.minta = None
    return e, S


def _kontextus(con, ig=None):
    import oldalak

    class Kozos:
        slug, nyelvtani, licenc = {}, set(), {}
    return oldalak.Kontekst(con, Kozos(), ig=ig)


def tenyek_lxx(gy, feladat):
    import blokkok
    import lekerdezesek as q
    e, S = _epito(gy, {'token_macula'})
    e._olvasoi_tablak()
    con = e.con
    norm = {v: (S.strong_normalizal(v) if v else None) for v in feladat['ertekek']}
    tokenek = {}
    for xml in feladat['xml']:
        r = con.execute('SELECT igehely, lxx_strong FROM token_macula WHERE xml_id=?', (xml,)).fetchall()
        if len(r) != 1:
            continue
        ig, st = r[0]
        olv = None
        if ig:
            K = _kontextus(con, ig)
            m = [x for x in q.macula(con, ig) if x['xml_id'] == xml]
            html = blokkok._r_macula_gorog(m, K) if m else None
            olv = re.findall(r'href="/szo/([HG]\d{4}[A-Z]?)"', str(html)) if html else None
        tokenek[xml] = {'igehely': ig, 'db': st, 'olvaso': olv}
    return {'norm': norm, 'tokenek': tokenek}


def tenyek_hid(gy, feladat):
    import blokkok
    import bdb_adatblokk as B
    import lekerdezesek as q
    tablak = ('lxx_bridge', 'strong_szotar')      # a render-függvény a szótárból veszi a szótőt
    e, S = _epito(gy, set(tablak))
    for nev in tablak:
        so = next(x for x in S.KONKORDANCIA_ALTALANOS if x[0] == nev)
        e._altalanos_betolt(so[0], so[1], so[2], so[3], so[4])
    con = e.con
    db, cikk, olvaso = {}, {}, {}
    for h in feladat['heberek']:
        db[h] = {g: int(c) for g, c in con.execute('SELECT greek_strong, count FROM lxx_bridge WHERE hebrew_strong=?', (h,))}
        sor = B.szakasz_lxx(h, 'mero')[1]
        cikk[h] = {'G%04d' % int(n): int(c) for n, c in re.findall(r'G(\d+) [^,;]*?×(\d+)', sor)}
        K = _kontextus(con)
        K.strong = h
        d = blokkok._f_lxx_bridge(K)
        html = str(blokkok._r_lxx_bridge(d, K)) if d else ''
        olvaso[h] = {}
        for tr in re.findall(r'<tr>(.*?)</tr>', html, re.S):
            td = [re.sub(r'<[^>]+>', '', x) for x in re.findall(r'<td>(.*?)</td>', tr, re.S)]
            if len(td) == 4:
                olvaso[h][td[0]] = int(td[3])
    return {'db': db, 'cikk': cikk, 'olvaso': olvaso, 'cikk_max': B.LXX_MAX, 'grammatikai': sorted(B.grammatikai())}


def tenyek_kh(gy, feladat):
    import blokkok
    import lekerdezesek as q
    import karoli_kh_szuro as K
    from markupsafe import Markup
    from lapgen import bemenet
    from lapgen.bemenet import kereszthiv as KZ
    e, _S = _epito(gy, {'kh', 'tsk', 'tipnr'})
    e._kereszthivatkozasok()
    con = e.con
    db_van = {tuple(x) for x in con.execute('SELECT step_nyers, cel_step_nyers FROM kh')}
    mek = {(r['Igehely'], r['Kapcsolódó igehely']) for r in K.mek_sorok()}
    alap, vart = {tuple(p) for p in feladat['alap']}, {tuple(p) for p in feladat['vart']}
    b = bemenet.Bemenet(gy)
    szint, lapmek = KZ.b72_karoli_kh_javitott(b)
    lapmek = {(f, c) for f, c, _m in lapmek}
    lap = KZ._karoli_kh_epit(b).sorok
    lap_van = {(f, c) for f, v in lap.items() for c, _m in v}

    def db_szuro(p, forras):
        return (p in forras or p in mek) and bool(K.elfogad(*p))

    def lap_szuro(p, forras):
        return (p in forras or p in lapmek) and szint.get(p) == KZ._MEGEROSITETT

    def olv_kulcs(p):
        fo = e.konyvek.step_igehely(p[0])
        cel = e.konyvek.step_tartomany(p[1])
        return None if fo is None or cel is None else (fo, cel[0], cel[1])

    olv_alap, olv_vart = set(), set()
    kulcs = {}
    for p in alap | vart | mek:
        kulcs[p] = olv_kulcs(p)
        if kulcs[p] is not None:
            if db_szuro(p, alap):
                olv_alap.add(kulcs[p])
            if db_szuro(p, vart):
                olv_vart.add(kulcs[p])
    listak = {}

    def olv_van(k):
        fo = k[0]
        if fo not in listak:
            kk = _kontextus(con, fo)
            d = q.kh(con, fo)
            listak[fo] = (str(blokkok._r_kh(d, kk)) if d else '', kk)
        teljes, kk = listak[fo]
        egy = str(blokkok._r_kh([(k[1], k[2])], kk))
        li = re.search(r'<li>.*</li>', egy, re.S).group(0)
        return li in teljes
    ki = []
    for p in (tuple(x) for x in feladat['parok']):
        k = kulcs[p] if p in kulcs else olv_kulcs(p)
        ki.append([list(p), {
            'adatbazis': [db_szuro(p, alap), db_szuro(p, vart), p in db_van],
            'cikk': [lap_szuro(p, alap), lap_szuro(p, vart), p in lap_van],
            'olvaso': None if k is None else [k in olv_alap, k in olv_vart, olv_van(k)]}])
    return {'parok': ki}


TENYEK = {'lxx': tenyek_lxx, 'lxx_hid': tenyek_hid, 'karoli_kh': tenyek_kh}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', required=True)
    a = ap.parse_args(argv)
    gy = os.path.abspath(a.gyoker)
    feladat = json.loads(sys.stdin.buffer.read().decode('utf-8'))
    sys.path[:] = [p for p in sys.path if os.path.abspath(p or '.') != _ITT]
    for rel in ('eszkozok/lapgen', 'eszkozok/olvaso_szerver', 'eszkozok'):
        sys.path.insert(0, os.path.join(gy, *rel.split('/')))
    os.chdir(gy)
    valodi = sys.stdout
    sys.stdout = sys.stderr          # az importált modulok kiírása nem keveredhet a tényekkel
    ki = TENYEK[feladat['lanc']](gy, feladat)
    valodi.write(json.dumps(ki, ensure_ascii=False) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
