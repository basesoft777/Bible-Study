#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szotar_kisero.py -- F241: a szótári beírások kísérőtáblái. A szótárszöveget, a beolvasztót és a naplókat NEM írja.

  terkep     azon_terkep.tsv: a napló melyik `csere` sora melyik listasorból lett (a sorrend dönt; öt mező, ok, tanúk,
             proveniencia, indok egyezzen, az ismétlődő soroknál a `pozicio` is). Sorlista (kh, hid) a saját naplójával;
             az elutasított sorok `--elutasitott LISTA=FÁJL`-lal maradnak ki. A `par` értéke azonosító, `-` (nincs
             KI23.x scope), `nincs_par` vagy `nem_egyertelmu`.
  potlas     a beolvasztó saját alakú térképéből (azon_terkep.tsv) kimaradt `csere` sorok kísérőtáblája: listasorhoz
             kötve, a visszavontak `visszavont` jelöléssel (a naplót és az azon_terkep.tsv-t nem írja)
  koteg      koteg.tsv: beadott listánként egy sor (a gépi mezőket számolja, a kézieket paraméterből veszi);
             generátorból jövő változáshoz `--generator --lanc --commit` (naplóazonosító nélkül)
  nyitott    nyitott_egyseges.tsv: a láncok nyitott-fájljai egy alakban (a beállítás JSON-ja írja le az alakokat)
  parok      az előforduló `lanc` + `ok` + csoport párok a dontes_terkep.tsv kitöltéséhez (döntésszámot nem tölt ki)
  ellenoriz  kapu: minden `csere` naplósornak pontosan egy térképsora, a térkép a naplóhoz és a listaváltozathoz tartozik
             (hash), minden párnak sora a dontes_terkep.tsv-ben, létező döntésazonosítóval (D, DT, helyőrző). A
             beolvasztó `bdb_pr/azon_terkep.tsv` alakját is elfogadja (abban nincs hash: a kimenet kimondja).

Kilépési kód: 0 rendben, 1 a kapu (`ellenoriz`) hiányt talált, 2 hiba (eltérés, hiányzó mező, rossz alak).
A `--ref REF` kapcsolóval a listát, a naplót és az ítéleteket `git show REF:út` olvassa (munkafa nélkül).
"""
import argparse
import collections
import hashlib
import json
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OT_MEZO = ('tabla', 'kulcs', 'mezo', 'regi', 'uj')
TERKEP_FEJ = ('naplo_azon', 'lista_fajl', 'lista_sor', 'elofordulas', 'cella_hash', 'csoport_vagy_lista_azon', 'par',
              'itelet_fajl', 'itelet_azon')
KOTEG_FEJ = ('lanc', 'task', 'lista_fajl', 'lista_blob_sha', 'sorok', 'alap_commit', 'beiro_commit', 'naplo_azon_elso',
             'naplo_azon_utolso', 'iro_modell', 'ellenor_jelentes', 'vak_itelet_fajlok', 'nyitott_fajlok', 'tiltolista',
             'tanu_allapot')
KEZI_MEZOK = ('task', 'iro_modell', 'ellenor_jelentes', 'vak_itelet_fajlok', 'nyitott_fajlok', 'tiltolista',
              'tanu_allapot')
NYITOTT_FEJ = ('nyitott_azon', 'lanc', 'szotar', 'tabla', 'kulcs', 'mezo', 'regi', 'javasolt_uj', 'elvetett_uj', 'ok_kod', 'ok_szoveg',
               'tanuk', 'forras_fajl', 'forras_sor', 'cella_hash', 'helyezheto', 'elofordulas')
PAR_FEJ = ('lanc', 'ok', 'csoport', 'darab', 'dontesszam', 'mondat_helye')
BDB_PR_TERKEP_FEJ = ('vegleges_azon', 'korabbi_azon')                    # a beolvasztó saját alakja
SORLISTA_MEZOK = ('azon', 'muvelet', 'tabla', 'regi', 'uj', 'sor_hash')  # a kh és a híd sorlistája
VISSZAVONT = 'visszavont'                  # a térkép lista_fajl értéke a listasor nélküli, visszavont cseréknél
SORNAPLO_LANC = {'karoli_kh': 'kh', 'lxx_hid': 'hid'}                    # a sornapló láncneve -> a döntéstérképé


class Hiba(Exception):
    pass


# ---------------------------------------------------------------------------
# Olvasás, írás
# ---------------------------------------------------------------------------
def bajtok_olvas(ut, ref=None, gyoker=GYOKER):
    if ref:
        r = subprocess.run(['git', '-C', gyoker, 'show', '%s:%s' % (ref, ut.replace('\\', '/'))], capture_output=True)
        if r.returncode != 0:
            raise Hiba('nem olvasható: %s:%s' % (ref, ut))
        return r.stdout
    teljes = ut if os.path.isabs(ut) else os.path.join(gyoker, ut)
    try:
        with open(teljes, 'rb') as f:
            return f.read()
    except OSError as e:
        raise Hiba('nem olvasható: %s (%s)' % (ut, e))


def tsv_bont(bajtok, nev):
    """(fejléc, [(fizikai sorszám, {oszlop: érték})], fejléc előtti `#` sorok). A `#` és az üres sor kimarad."""
    sorok = bajtok.decode('utf-8-sig').split('\n')
    fej, adat, megj = None, [], []
    for n, s in enumerate(sorok, 1):
        s = s.rstrip('\r')
        if not s:
            continue
        if fej is None:
            if s.startswith('#'):
                megj.append(s)
            else:
                fej = s.split('\t')
            continue
        if s.startswith('#'):
            continue
        m = s.split('\t')
        if len(m) != len(fej):
            raise Hiba('%s %d. sor: %d mező (%d kell)' % (nev, n, len(m), len(fej)))
        adat.append((n, dict(zip(fej, m))))
    if fej is None:
        raise Hiba('%s: nincs fejléc' % nev)
    return fej, adat, megj


def tsv_olvas(ut, ref=None, gyoker=GYOKER, kell=()):
    fej, adat, megj = tsv_bont(bajtok_olvas(ut, ref, gyoker), ut)
    hianyzik = [o for o in kell if o not in fej]
    if hianyzik:
        raise Hiba('%s: hiányzó oszlop: %s' % (ut, ', '.join(hianyzik)))
    return fej, adat, megj


def tsv_ir(ut, fej, sorok, elosorok=()):
    ki = list(elosorok) + ['\t'.join(fej)]
    for s in sorok:
        m = [str(s.get(o, '')) for o in fej]
        if any(c in x for x in m for c in '\t\r\n'):
            raise Hiba('%s: tab vagy sortörés egy cellában' % ut)
        ki.append('\t'.join(m))
    mappa = os.path.dirname(os.path.abspath(ut))
    os.makedirs(mappa, exist_ok=True)
    with open(ut, 'wb') as f:
        f.write(('\n'.join(ki) + '\n').encode('utf-8'))


def naplo_olvas(ut, ref, gyoker):
    """(lánc, alap, a `csere` sorok) a beolvasztási naplóból. A sornapló `kulcs`-át kibontja."""
    _fej, adat, megj = tsv_olvas(ut, ref, gyoker, ('azon', 'lanc', 'fajta', 'ok') + OT_MEZO)
    mezok = dict(x.split('=', 1) for x in (megj[0] if megj else '').split(' | ')[1:] if '=' in x)
    cserek = [r for _n, r in adat if r['fajta'] == 'csere']
    lanc = mezok.get('lanc') or (cserek[0]['lanc'] if cserek else '')
    # `sajat_sornaplo` két alakú: sorlista-kulcsos (kh, hid) és sima cellakulcsos (versszam)
    if mezok.get('fajta') == 'sajat_sornaplo' and (lanc in SORNAPLO_LANC or
                                                   any('lista_azon' in kulcs_bont(r['kulcs']) for r in cserek)):
        for r in cserek:
            k = kulcs_bont(r['kulcs'])
            if 'lista_azon' not in k or 'sor_hash' not in k:
                raise Hiba('%s: %s: hibás sornapló-kulcs: %s' % (ut, r['azon'], r['kulcs']))
            r.update(lista_azon=k['lista_azon'], sor_hash=k['sor_hash'], muvelet=r['mezo'])
    return SORNAPLO_LANC.get(lanc, lanc), mezok.get('alap', ''), cserek


def visszavontak(ut, ref, gyoker):
    """{visszavont `csere` azonosító: a visszavonás-sor azonosítója} a naplóból."""
    _fej, adat, _m = tsv_olvas(ut, ref, gyoker, ('azon', 'fajta', 'vonatkozik'))
    return {x: r['azon'] for _n, r in adat if r['fajta'].startswith('visszavon')
            for x in re.findall(r'[A-Za-z0-9_]+-\d+', r['vonatkozik'])}


def commit_azonosito(gyoker, ref):
    """A ref (ág, címke, rövid hash) teljes commit-azonosítója: az ág törlése után is olvasható."""
    kod, ki = _git(gyoker, 'rev-parse', '--verify', ref + '^{commit}')
    if kod:
        raise Hiba('nincs ilyen commit: %s' % ref)
    return ki


def csere_hash(cserek):
    """A napló `csere` sorainak ujjlenyomata (a később hozzáfűzött visszavonás nem változtatja meg)."""
    h = hashlib.sha1()
    for r in cserek:
        h.update(('\t'.join('%s=%s' % (k, r[k]) for k in sorted(r)) + '\n').encode('utf-8'))
    return h.hexdigest()


def lista_olvas(ut, ref, gyoker):
    """(sorok, sorlista-e) egy beadott listából."""
    fej, adat, _m = tsv_olvas(ut, ref, gyoker)
    sorlista = 'muvelet' in fej
    hianyzik = [o for o in (SORLISTA_MEZOK if sorlista else OT_MEZO) if o not in fej]
    if hianyzik:
        raise Hiba('%s: hiányzó oszlop: %s' % (ut, ', '.join(hianyzik)))
    return adat, sorlista


# ---------------------------------------------------------------------------
# Listasor tulajdonságai
# ---------------------------------------------------------------------------
_SCOPE_RX = re.compile(r'scope=([^|]*?)\s*(?:\||$)')
_KOD_RX = re.compile(r'KI23\.\d+ (\S+)')


def scope(r):
    m = _SCOPE_RX.search(r.get('proveniencia', ''))
    return m.group(1) if m else ''


def csoport(r):
    """A KI23.x scope csoportkódja, ennek híján a tanú-előtag (`ATEMELT::x`, `ALAKI`, a tanú neve); különben `-`."""
    m = _KOD_RX.match(scope(r))
    if m:
        return m.group(1)
    elso = r.get('tanuk', '').split(' ;; ')[0].strip()
    reszek = elso.split('::')
    if reszek[0] == 'ATEMELT':
        return '::'.join(reszek[:2])
    return reszek[0] or '-'


def cella_hash_sorbol(r):
    if r.get('cella_hash', '') not in ('', '-'):
        return r['cella_hash']
    m = re.search(r'cella_sha1=([0-9a-f]{40})', r.get('proveniencia', ''))
    return m.group(1) if m else '-'


def kulcs_bont(kulcs):
    ki = {}
    for resz in kulcs.split('|'):
        o, jel, e = resz.partition('=')
        if jel:
            ki[o] = e
    return ki


# ---------------------------------------------------------------------------
# terkep
# ---------------------------------------------------------------------------
def _itelet_kulcs_sorbol(tipus, r):
    k = kulcs_bont(r['kulcs'])
    if tipus == 'strong_sorszam':
        if 'szakaszok' not in r['tabla'] or 'strong' not in k or 'sorszam' not in k:
            return None
        return (k['strong'], k['sorszam'], r['regi'], r['uj'])
    if tipus == 'xml_id':
        return k.get('xml_id')
    return k.get('Strong_padded')


def iteletek_betolt(utak, ref, gyoker):
    """[(út, típus, {tartalmi kulcs: [ítéletazonosító]})]; a típus a fejlécből látszik."""
    ki = []
    for ut in utak:
        fej, adat, _m = tsv_olvas(ut, ref, gyoker)
        oszl = set(fej)
        if {'strong', 'sorszam', 'regi', 'uj'} <= oszl:
            tipus, kulcs = 'strong_sorszam', lambda s: (s['strong'], s['sorszam'], s['regi'], s['uj'])
        elif 'xml_id' in oszl:
            tipus, kulcs = 'xml_id', lambda s: s['xml_id']
        elif 'strong' in oszl:
            tipus, kulcs = 'strong', lambda s: s['strong']
        else:
            raise Hiba('%s: az ítéletfájl kulcsa nem ismert (strong+sorszam+regi+uj, xml_id vagy strong kell)' % ut)
        index = collections.defaultdict(list)
        for n, s in adat:
            index[kulcs(s)].append(s.get('azon') or s.get('tetel') or 'sor%d' % n)
        ki.append((ut, tipus, index))
    return ki


def _elter_mezok(r, naplo):
    """A listasor és a naplósor eltérő mezői."""
    if 'muvelet' in r:                                                   # sorlista és sornapló
        ki = [m for m in ('tabla', 'muvelet', 'regi', 'uj', 'sor_hash') if r[m] != naplo.get(m, naplo.get('mezo'))]
        if r['azon'] != naplo.get('lista_azon'):
            ki.append('lista_azon')
    else:
        ki = [m for m in OT_MEZO if r[m] != naplo[m]]
    for m in ('ok', 'tanuk', 'proveniencia'):
        if m in r and m in naplo and r[m] != naplo[m]:
            ki.append(m)
    if 'indok' in r and 'indok' in naplo and naplo['indok'] != r['indok'] \
            and not naplo['indok'].startswith(r['indok'] + ' | régi alak próbája: '):
        ki.append('indok')
    return ki


_ELOF_RX = re.compile(r'(\d+)/(\d+)')


def _ujra_letrehozta(sorok, i, j, regi):
    """Az i. és j. listasor (egy cella, azonos öt mező) között egy másik sor újra előállította-e a régi alakot."""
    cella = tuple(sorok[i][m] for m in ('tabla', 'kulcs', 'mezo'))
    for r in sorok[i + 1:j]:
        if 'muvelet' not in r and tuple(r[m] for m in ('tabla', 'kulcs', 'mezo')) == cella \
                and r['uj'].count(regi) > r['regi'].count(regi):
            return True
    return False


def _ismetlodo_ellenor(parok):
    """Az azonos cellán azonos cserét kérő sorok kötését a napló `pozicio`-ja igazolja; különben Hiba.
    parok: [((lista, sorszám, listasor), naplósor)] a napló sorrendjében."""
    csop = collections.defaultdict(list)
    sorok = [r for (_u, _n, r), _naplo in parok]
    for hanyadik, ((ut, n, r), naplo) in enumerate(parok):
        if 'muvelet' not in r:
            csop[tuple(r[m] for m in OT_MEZO)].append((hanyadik, ut, n, r, naplo))
    for tagok in csop.values():
        for i, (h_i, ut_i, n_i, r_i, naplo_i) in enumerate(tagok):
            for h_j, ut_j, n_j, r_j, naplo_j in tagok[i + 1:]:
                if r_i == r_j:
                    continue                                             # teljesen azonos sorok: felcserélhetők
                if _ujra_letrehozta(sorok, h_i, h_j, r_i['regi']):
                    continue                                             # visszatérő régi alak: a k/n nem vethető össze
                hely = '%s %d. sor és %s %d. sor (napló: %s, %s)' % (ut_i, n_i, ut_j, n_j, naplo_i['azon'],
                                                                     naplo_j['azon'])
                mi = _ELOF_RX.fullmatch(r_i.get('elofordulas', ''))
                mj = _ELOF_RX.fullmatch(r_j.get('elofordulas', ''))
                try:
                    pi, pj = int(naplo_i['pozicio']), int(naplo_j['pozicio'])
                except (KeyError, ValueError):
                    pi = pj = None
                if not mi or not mj or pi is None:
                    raise Hiba('nem egyértelmű kötés (nincs k/n vagy `pozicio`): %s' % hely)
                ki, ni = int(mi.group(1)), int(mi.group(2))
                kj, nj = int(mj.group(1)), int(mj.group(2))
                if r_i['regi'] in r_i['uj']:
                    jo = nj >= ni and ki != kj and (kj > ki) == (pj > pi)
                else:
                    jo = nj < ni and (kj >= ki) == (pj >= pi)
                if not jo:
                    raise Hiba('nem egyértelmű kötés: az `elofordulas` (%s, %s) és a napló `pozicio` (%d, %d) nem illik '
                               'össze: %s' % (r_i['elofordulas'], r_j['elofordulas'], pi, pj, hely))


def elutasitott_kivesz(listak, elutasitottak, ref, gyoker):
    """elutasitottak: ['LISTA=FÁJL']. -> (listák a kihagyott sorok nélkül, {lista: kihagyott darab}, fejléc-rész)."""
    ki, db, leiras = dict(listak), collections.Counter(), []
    for par in elutasitottak or []:
        lista, jel, ut = par.partition('=')
        if not jel or lista not in ki:
            raise Hiba('az --elutasitott alakja LISTA=FÁJL, a LISTA egy --lista érték: %s' % par)
        fej, adat, _m = tsv_olvas(ut, ref, gyoker, OT_MEZO + ('okkod',))
        if not adat:
            raise Hiba('%s: üres elutasított-fájl' % ut)
        kozos = [o for o in fej if o != 'okkod' and all(o in r for _n, r in ki[lista])]
        kert = collections.Counter(tuple(r[o] for o in kozos) for _n, r in adat)
        for kulcs, hany in kert.items():
            talalat = [(n, r) for n, r in ki[lista] if tuple(r[o] for o in kozos) == kulcs]
            if len(talalat) != hany:
                raise Hiba('%s: %d elutasított sorra %d listasor illik (%s): %s'
                           % (ut, hany, len(talalat), 'nem egyértelmű' if talalat else 'nincs ilyen',
                              ' | '.join(kulcs[:3])))
            kesz = {n for n, _r in talalat}
            ki[lista] = [(n, r) for n, r in ki[lista] if n not in kesz]
        db[lista] += len(adat)
        leiras.append('%s=%s:%d' % (lista, ut, len(adat)))
    return [(ut, ki[ut]) for ut, _a in listak], db, ';'.join(leiras)


def _magyar_tabla(r):
    return 'forditasok' in r['tabla'] or 'szakasz_hu' in r['tabla']


def parositas(mind, csere_sorok):
    """{index: a pár naplóazonosítója, `nincs_par` vagy `nem_egyertelmu`} a KI23.x scope-ú sorokra."""
    ki, pontos, scopeok = {}, collections.defaultdict(list), collections.defaultdict(list)
    for i, (_ut, _n, r) in enumerate(mind):
        if _KOD_RX.match(scope(r)):
            pontos[(scope(r), r['regi'], r['uj'])].append(i)
            scopeok[scope(r)].append(i)

    def parba(idx):
        if len(idx) == 2 and sum(_magyar_tabla(mind[i][2]) for i in idx) == 1:
            a, b = idx
            ki[a], ki[b] = csere_sorok[b]['azon'], csere_sorok[a]['azon']

    for idx in pontos.values():
        parba(idx)
    for idx in scopeok.values():            # a versjelölés nyelvenként eltérhet: a scope egy angol + egy magyar sora
        if not any(i in ki for i in idx):
            parba(idx)
    for idx in scopeok.values():
        for i in idx:
            if i not in ki:
                masik = any(_magyar_tabla(mind[j][2]) != _magyar_tabla(mind[i][2]) for j in idx)
                ki[i] = 'nem_egyertelmu' if masik else 'nincs_par'
    return ki


def terkep_epit(listak, csere_sorok, iteletek):
    """listak: [(út, [(sorszám, sor)])]; csere_sorok: a napló `csere` sorai. Sorban halad; eltérésnél Hiba."""
    mind = [(ut, n, r) for ut, adat in listak for n, r in adat]
    for i, ((ut, n, r), naplo) in enumerate(zip(mind, csere_sorok)):
        elter = _elter_mezok(r, naplo)
        if elter:
            raise Hiba('eltérés: %s %d. sor <-> napló %s (%d. csere-sor): nem egyezik: %s'
                       % (ut, n, naplo['azon'], i + 1, ', '.join(elter)))
    if len(mind) != len(csere_sorok):
        if len(mind) > len(csere_sorok):
            ut, n, _r = mind[len(csere_sorok)]
            hely = 'az első napló nélküli listasor: %s %d. sor' % (ut, n)
        else:
            hely = 'az első lista nélküli naplósor: %s' % csere_sorok[len(mind)]['azon']
        raise Hiba('eltérés: a listákban %d sor, a naplóban %d csere-sor; %s' % (len(mind), len(csere_sorok), hely))
    _ismetlodo_ellenor(list(zip(mind, csere_sorok)))

    par = parositas(mind, csere_sorok)

    # ítélet: a tartalmi kulcs az ítéletfájlban és a listákban is pontosan egyszer áll
    listaszam = []
    for _ut, tipus, _index in iteletek:
        listaszam.append(collections.Counter(_itelet_kulcs_sorbol(tipus, r) for _u, _n, r in mind))

    ki = []
    for i, ((ut, n, r), naplo) in enumerate(zip(mind, csere_sorok)):
        fajlok, azonok = [], []
        for (iut, tipus, index), szam in zip(iteletek, listaszam):
            k = None if 'muvelet' in r else _itelet_kulcs_sorbol(tipus, r)
            if k is not None and len(index.get(k, ())) == 1 and szam[k] == 1:
                fajlok.append(iut)
                azonok.append(index[k][0])
        ki.append({'naplo_azon': naplo['azon'], 'lista_fajl': ut, 'lista_sor': n,
                   'elofordulas': r.get('elofordulas', '') or '-',
                   'cella_hash': r['sor_hash'] if 'muvelet' in r else cella_hash_sorbol(r),
                   'csoport_vagy_lista_azon': csoport(r), 'par': par.get(i, '-'),
                   'itelet_fajl': '; '.join(fajlok) or '-', 'itelet_azon': '; '.join(azonok) or '-'})
    return ki


def terkep(a):
    if a.ref:
        a.ref = commit_azonosito(a.gyoker, a.ref)
    listak = [(ut, lista_olvas(ut, a.ref, a.gyoker)[0]) for ut in a.lista]
    lanc, _alap, cserek = naplo_olvas(a.naplo, a.ref, a.gyoker)
    if not cserek:
        raise Hiba('%s: nincs `csere` sor' % a.naplo)
    listahash = ';'.join('%s@%s' % (ut, hashlib.sha1(bajtok_olvas(ut, a.ref, a.gyoker)).hexdigest()) for ut in a.lista)
    listak, kihagyva, leiras = elutasitott_kivesz(listak, a.elutasitott, a.ref, a.gyoker)
    sorok = terkep_epit(listak, cserek, iteletek_betolt(a.itelet or [], a.ref, a.gyoker))
    tsv_ir(a.ki, TERKEP_FEJ, sorok,
           ['# GENERÁLT: eszkozok/szotar_kisero.py terkep | lanc=%s | naplo=%s | ref=%s | csere_sha1=%s | listak=%s | '
            'elutasitott=%s' % (lanc, a.naplo, a.ref or '-', csere_hash(cserek), listahash, leiras or '-')])
    par = collections.Counter(s['par'] if s['par'] in ('-', 'nincs_par', 'nem_egyertelmu') else 'par' for s in sorok)
    print('térkép: %d sor (%d lista); elutasított, kihagyva: %d; pár: %d; nincs_par: %d; nem_egyertelmu: %d; '
          'ítélethez kötve: %d; %s'
          % (len(sorok), len(listak), sum(kihagyva.values()), par['par'], par['nincs_par'], par['nem_egyertelmu'],
             sum(s['itelet_fajl'] != '-' for s in sorok), a.ki))
    return 0


# ---------------------------------------------------------------------------
# potlas
# ---------------------------------------------------------------------------
def potlas_epit(cserek, fedett, visszavont, listak, naplo_ut):
    """A térképből kimaradt `csere` sorok: visszavont, vagy pontosan egy listasor. listak: [(út, [(sorszám, sor)])]."""
    index = collections.defaultdict(list)
    for ut, adat in listak:
        for n, r in adat:
            index[tuple(r[m] for m in OT_MEZO)].append((ut, n, r))
    ki, elhasznalt = [], set()
    for naplo in cserek:
        azon = naplo['azon']
        if azon in fedett:
            continue
        alap = {'naplo_azon': azon, 'csoport_vagy_lista_azon': csoport(naplo), 'par': '-'}
        if azon in visszavont:
            ki.append(dict(alap, lista_fajl=VISSZAVONT, lista_sor='-', elofordulas='-', cella_hash='-',
                           itelet_fajl=naplo_ut, itelet_azon=visszavont[azon]))
            continue
        jeloltek = [(ut, n, r) for ut, n, r in index.get(tuple(naplo[m] for m in OT_MEZO), [])
                    if (ut, n) not in elhasznalt and not _elter_mezok(r, naplo)]
        if not jeloltek:
            raise Hiba('%s: se listasorhoz nem köthető, se visszavont nincs' % azon)
        if any(r != jeloltek[0][2] for _u, _n, r in jeloltek):
            raise Hiba('%s: nem egyértelmű listasor: %s' % (azon, ', '.join('%s %d. sor' % x[:2] for x in jeloltek)))
        ut, n, r = jeloltek[0]
        elhasznalt.add((ut, n))
        ki.append(dict(alap, lista_fajl=ut, lista_sor=n, elofordulas=r.get('elofordulas', '') or '-',
                       cella_hash=cella_hash_sorbol(r), itelet_fajl='-', itelet_azon='-'))
    maradt = ['%s %d. sor' % (ut, n) for ut, adat in listak for n, _r in adat if (ut, n) not in elhasznalt]
    if maradt:
        raise Hiba('%d listasor egyik kimaradt naplósorhoz sem köthető; az első: %s' % (len(maradt), maradt[0]))
    return ki


def potlas(a):
    if a.ref:
        a.ref = commit_azonosito(a.gyoker, a.ref)
    listak = [(ut, lista_olvas(ut, a.ref, a.gyoker)[0]) for ut in a.lista]
    lanc, _alap, cserek = naplo_olvas(a.naplo, a.ref, a.gyoker)
    if not cserek:
        raise Hiba('%s: nincs `csere` sor' % a.naplo)
    _fej, adat, _m = tsv_olvas(a.alap_terkep, a.ref, a.gyoker, BDB_PR_TERKEP_FEJ)
    fedett = {r['vegleges_azon'] for _n, r in adat}
    sorok = potlas_epit(cserek, fedett, visszavontak(a.naplo, a.ref, a.gyoker), listak, a.naplo)
    listahash = ';'.join('%s@%s' % (ut, hashlib.sha1(bajtok_olvas(ut, a.ref, a.gyoker)).hexdigest()) for ut in a.lista)
    db = sum(s['lista_fajl'] == VISSZAVONT for s in sorok)
    tsv_ir(a.ki, TERKEP_FEJ, sorok,
           ['# GENERÁLT: eszkozok/szotar_kisero.py potlas | lanc=%s | naplo=%s | ref=%s | csere_sha1=%s | listak=%s | '
            'alap_terkep=%s' % (lanc, a.naplo, a.ref or '-', csere_hash(cserek), listahash, a.alap_terkep)])
    print('pótlás: %d sor; listasorhoz kötve: %d; visszavont: %d; %s' % (len(sorok), len(sorok) - db, db, a.ki))
    return 0


# ---------------------------------------------------------------------------
# koteg
# ---------------------------------------------------------------------------
def _git(gyoker, *args, bemenet=None):
    r = subprocess.run(['git', '-C', gyoker] + list(args), capture_output=True, input=bemenet)
    return r.returncode, r.stdout.decode('utf-8', errors='replace').strip('\r\n')    # a sorvégi tab a sor része


def _rel(ut, gyoker):
    if os.path.isabs(ut):
        ut = os.path.relpath(ut, gyoker)
    return ut.replace('\\', '/')


def _beiro_commit(gyoker, ref, nrel, lrel, elso, blob):
    """A legfrissebb commit, amely a napló `elso` sorát mai alakjában beírta, a lista pontos változatával."""
    def sor(rev):
        kod, ki = _git(gyoker, 'show', '%s:%s' % (rev, nrel))
        if kod:
            return None
        return next((x.rstrip('\r') for x in ki.split('\n') if x.startswith(elso + '\t')), None)

    mai = sor(ref) if ref else None
    if not ref:
        with open(os.path.join(gyoker, nrel), 'rb') as f:
            mai = next((x.rstrip('\r') for x in f.read().decode('utf-8-sig').split('\n') if x.startswith(elso + '\t')),
                       None)
    kod, ki = _git(gyoker, 'log', '--format=%H', '-G^%s\t' % elso, ref or 'HEAD', '--', nrel)
    if kod or not ki:
        raise Hiba('nincs beíró commit: a(z) %s azonosító a naplóban még nincs commitolva' % elso)
    for c in ki.split('\n'):
        kod, beirt = _git(gyoker, 'rev-parse', '%s:%s' % (c, lrel))
        if not kod and beirt == blob and sor(c) == mai and sor(c + '^') != mai:
            return c
    raise Hiba('a beadott lista pontos változata nincs a beíró commitban: %s' % lrel)


def _koteg_hozzafuz(a, sor):
    meglevo = []
    if os.path.exists(a.ki):
        fej, adat, _m = tsv_olvas(a.ki, None, a.gyoker)
        if tuple(fej) != KOTEG_FEJ:
            raise Hiba('%s: a meglévő fejléc eltér' % a.ki)
        meglevo = [r for _n, r in adat]
        if any(r['lanc'] == sor['lanc'] and r['lista_fajl'] == sor['lista_fajl']
               and r['beiro_commit'] == sor['beiro_commit'] for r in meglevo):
            raise Hiba('%s: ennek a listának ezzel a beíró committal már van sora: %s' % (a.ki, sor['lista_fajl']))
    tsv_ir(a.ki, KOTEG_FEJ, meglevo + [sor])
    print('köteg: %s | %s | %s sor | beíró %s'
          % (sor['lanc'], sor['lista_fajl'], sor['sorok'], sor['beiro_commit'][:12]))


def koteg(a):
    hianyzik = [m for m in KEZI_MEZOK if not (getattr(a, m) or '').strip()]
    if hianyzik:
        raise Hiba('hiányzó kézi mező (ha nincs ilyen, `-` adandó meg kifejezetten): %s'
                   % ', '.join('--' + m.replace('_', '-') for m in hianyzik))
    lrel = _rel(a.lista, a.gyoker)
    if a.generator:                                     # generátorból jövő változás: nincs napló és térkép
        if not a.lanc or not a.commit or a.naplo or a.terkep:
            raise Hiba('--generator: --lanc és --commit kell, --naplo és --terkep nem adható')
        kod, commit = _git(a.gyoker, 'rev-parse', '--verify', a.commit + '^{commit}')
        if kod:
            raise Hiba('nincs ilyen commit: %s' % a.commit)
        kod, blob = _git(a.gyoker, 'rev-parse', '%s:%s' % (commit, lrel))
        if kod:
            raise Hiba('a lista nincs a commitban: %s' % lrel)
        kod, alap = _git(a.gyoker, 'rev-parse', commit + '^')
        if kod:
            raise Hiba('a commitnak nincs szülője: %s' % a.commit)
        if _git(a.gyoker, 'rev-parse', '%s:%s' % (alap, lrel)) == (0, blob):
            raise Hiba('a commit nem változtatta a listát: %s' % lrel)
        lista, _s = lista_olvas_barmilyen(a.lista, commit, a.gyoker)
        sor = {'lanc': a.lanc, 'lista_fajl': a.lista, 'lista_blob_sha': blob, 'sorok': len(lista), 'alap_commit': alap,
               'beiro_commit': commit, 'naplo_azon_elso': '-', 'naplo_azon_utolso': '-'}
    else:
        if not a.naplo or not a.terkep:
            raise Hiba('--naplo és --terkep kell (generátorhoz --generator)')
        lanc, alap, cserek = naplo_olvas(a.naplo, a.ref, a.gyoker)
        if not alap:
            raise Hiba('%s: a napló fejlécében nincs `alap=`' % a.naplo)
        if not cserek:
            raise Hiba('%s: nincs `csere` sor' % a.naplo)
        lista, _s = lista_olvas_barmilyen(a.lista, a.ref, a.gyoker)
        _fej, terkepsorok, megj = tsv_olvas(a.terkep, None, a.gyoker, TERKEP_FEJ)
        mezok = _fejmezok(megj)
        kihagyva = sum(int(x.rsplit(':', 1)[1]) for x in mezok.get('elutasitott', '-').split(';')
                       if x != '-' and x.startswith(a.lista + '='))
        sajat = [r for _n, r in terkepsorok if r['lista_fajl'] == a.lista]
        if len(sajat) + kihagyva != len(lista):
            raise Hiba('%s: %d listasor, a térképben ehhez a listához %d sor és %d elutasított'
                       % (a.lista, len(lista), len(sajat), kihagyva))
        if not sajat:
            raise Hiba('%s: a listának nincs beírt sora' % a.lista)
        ismert = {r['azon'] for r in cserek}
        idegen = [r['naplo_azon'] for r in sajat if r['naplo_azon'] not in ismert]
        if idegen:
            raise Hiba('a térkép azonosítója nincs a naplóban: %s' % idegen[0])
        if a.ref:
            kod, blob = _git(a.gyoker, 'rev-parse', '%s:%s' % (a.ref, lrel))
        else:
            kod, blob = _git(a.gyoker, 'hash-object', os.path.join(a.gyoker, lrel))
        if kod:
            raise Hiba('a lista blob-hash-e nem számolható: %s' % a.lista)
        elso, utolso = sajat[0]['naplo_azon'], sajat[-1]['naplo_azon']
        beiro = _beiro_commit(a.gyoker, a.ref, _rel(a.naplo, a.gyoker), lrel, elso, blob)
        sor = {'lanc': lanc, 'lista_fajl': a.lista, 'lista_blob_sha': blob, 'sorok': len(lista), 'alap_commit': alap,
               'beiro_commit': beiro, 'naplo_azon_elso': elso, 'naplo_azon_utolso': utolso}
    for m in KEZI_MEZOK:
        sor[m] = getattr(a, m).strip()
    _koteg_hozzafuz(a, sor)
    return 0


def lista_olvas_barmilyen(ut, ref, gyoker):
    """Sorszámláláshoz: bármely alakú lista."""
    _fej, adat, _m = tsv_olvas(ut, ref, gyoker)
    if not adat:
        raise Hiba('%s: üres lista' % ut)
    return adat, None


def _fejmezok(megj):
    return dict(x.split('=', 1) for x in (megj[0] if megj else '').split(' | ')[1:] if '=' in x)


# ---------------------------------------------------------------------------
# nyitott
# ---------------------------------------------------------------------------
_MEZO_RX = re.compile(r'\{([A-Za-z0-9_]+)\}')


def _sablon(minta, sor, hely):
    def cserel(m):
        if m.group(1) not in sor:
            raise Hiba('%s: nincs `%s` oszlop' % (hely, m.group(1)))
        return sor[m.group(1)]
    return _MEZO_RX.sub(cserel, minta)


# A láncok mai nyitott-fájljainak alakja (a `--beallitas` JSON-ja ugyanezt a szerkezetet követi). `szuro`: csak a megadott
# értékű sorok nyitottak; `kizar`: a másik fájlban álló (már írható) sorok nem nyitottak; `kapcsol`: hiányzó oszlopok
# egy másik fájlból, a kulcsminta egyezésével. A kiszűrt sorok száma a kimenetben megjelenik.
_NAPLOK = 'naplok/BEOLVASZTAS/'
_BDB_EN = 'adat/bdb_szakaszok.tsv'


def _en(ha):
    return {'ha': ha, 'tabla': _BDB_EN, 'kulcs': 'strong={strong}|sorszam={n}', 'mezo': 'szoveg'}


def _hu_ford(ha, jelentes='sz{n}'):
    return {'ha': ha, 'tabla': 'adat/forditasok.tsv',
            'kulcs': 'szotar=BDB|strong={strong}|jelentes_szam=%s|mezo=forditas_hu' % jelentes, 'mezo': 'forditas_hu'}


def _hu_szakasz(ha):
    return {'ha': ha, 'tabla': 'adat/bdb_szakasz_hu.tsv', 'kulcs': 'strong={strong}|sorszam={n}', 'mezo': 'szoveg_hu'}


_SZAM, _TELJES = r'(?:sz)?(?P<n>\d+)', 'teljes'
# A `…/forditas_hu` sorszámú sor a magyar fordítástáblára mutat, a puszta szám az angol szakasztáblára.
_BDB_SORSZAM = [_en({'sorszam': _SZAM}), _hu_ford({'sorszam': _SZAM + '/forditas_hu'}),
                _hu_ford({'sorszam': _TELJES + '/forditas_hu'}, _TELJES)]


def _nyelves(oszlop, nyelvoszlop=None, angol='angol', magyar='magyar'):
    """Jelöltek a `bdb_pr` nyitott-fájljaihoz; `nyelvoszlop` nélkül mindkét nyelv jelölt."""
    def ha(minta, ertek):
        h = {oszlop: minta}
        if nyelvoszlop:
            h[nyelvoszlop] = ertek
        return h
    return [_en(ha(_SZAM, angol)), _hu_ford(ha(_SZAM, magyar)), _hu_szakasz(ha(_SZAM, magyar)),
            _hu_ford(ha(_TELJES, magyar), _TELJES)]


def _bdb_pr(nev, helyek, **mezok):
    return {'fajl': _NAPLOK + 'bdb_pr/nyitott_%s.tsv' % nev, 'lanc': 'bdb_pr', 'szotar': 'BDB', 'helyek': helyek,
            'mezok': mezok}


ALAP_BEALLITAS = [
    {'fajl': _NAPLOK + 'tobbi/lsj_zaras.tsv', 'lanc': 'lsj', 'szotar': 'LSJ', 'szuro': {'allapot': ['nyitott']},
     'kapcsol': [{'fajl': _NAPLOK + 'tobbi/lsj_csere.tsv', 'kulcs': {'kulcs': 'Strong_padded={strong}'},
                  'mezok': ['regi', 'uj', 'tanuk']}],
     'mezok': {'tabla': 'konkordancia/LSJ_teljes.tsv', 'kulcs': 'Strong_padded={strong}', 'mezo': 'Teljes_szocikk',
               'regi': '{regi}', 'javasolt_uj': '{uj}', 'ok_kod': '{tipus}', 'ok_szoveg': '{ok}', 'tanuk': '{tanuk}'}},
    {'fajl': _NAPLOK + 'tobbi/lxx_kiserolap.tsv', 'lanc': 'lxx', 'szotar': 'LXX',
     'kizar': {'fajl': _NAPLOK + 'tobbi/lxx_irhato.tsv', 'oszlop': 'xml_id'},
     'mezok': {'tabla': '{tabla}', 'kulcs': 'xml_id={xml_id}', 'mezo': 'gorog_strong', 'regi': '{regi}',
               'javasolt_uj': '{uj}', 'ok_kod': '{allapot}', 'ok_szoveg': '{ok}', 'tanuk': '{tanu_csaladok}'}},
    {'fajl': _NAPLOK + 'thayer/nyitott_nev_szerint.tsv', 'lanc': 'thayer', 'szotar': 'Thayer',
     'kapcsol': [{'fajl': _NAPLOK + 'thayer/valtozaslista.tsv', 'kulcs': {'azon': '{azon}'},
                  'mezok': ['tabla', 'kulcs', 'mezo', 'tanuk', 'cella_hash', 'elofordulas']}],
     'mezok': {'tabla': '{tabla}', 'kulcs': '{kulcs}', 'mezo': '{mezo}', 'regi': '{regi}', 'javasolt_uj': '{uj}',
               'ok_kod': '{osztaly}', 'ok_szoveg': '{ok}', 'tanuk': '{tanuk}', 'cella_hash': '{cella_hash}',
               'elofordulas': '{elofordulas}'}},
    {'fajl': _NAPLOK + 'bdb_igehely/nyitott.tsv', 'lanc': 'bdb_igehely', 'szotar': 'BDB', 'helyek': _BDB_SORSZAM,
     'mezok': {'regi': '{regi}', 'javasolt_uj': '{uj}', 'ok_kod': '{csoport}', 'ok_szoveg': '{ok}',
               'tanuk': '{tanuk}', 'elofordulas': '{hanyadik}'}},
    {'fajl': _NAPLOK + 'bdb_igehely/csere/kimaradt.tsv', 'lanc': 'bdb_igehely', 'szotar': 'BDB', 'helyek': _BDB_SORSZAM,
     'mezok': {'regi': '{regi}', 'javasolt_uj': '{uj}', 'ok_kod': '{csoport}', 'ok_szoveg': '{ok}'}},
    {'fajl': _NAPLOK + 'bdb_jel/csere/ki23_7_nyitva.tsv', 'lanc': 'bdb_jel', 'szotar': 'BDB',
     'mezok': {'tabla': _BDB_EN, 'kulcs': 'strong={strong}|sorszam={szakasz}', 'mezo': 'szoveg',
               'ok_szoveg': '{mi} | {ok}'}},
    {'fajl': _NAPLOK + 'bdb_jel/atvaltas_nyitott.tsv', 'lanc': 'bdb_jel', 'szotar': 'BDB',     # sorszam: a hivatkozásé
     'kapcsol': [{'fajl': 'adat/bdb_vers_jelentes.tsv', 'kulcs': {'strong': '{strong}', 'sorszam': '{sorszam}'},
                  'mezok': ['szakasz_sorszam']}],
     'mezok': {'tabla': _BDB_EN, 'kulcs': 'strong={strong}|sorszam={szakasz_sorszam}', 'mezo': 'szoveg',
               'regi': '{nyers}', 'ok_kod': '{vers_feloldas}', 'ok_szoveg': 'MT {mt_vers} | Károli {karoli_vers}'}},
    {'fajl': _NAPLOK + 'bdb_jel/jel_nyitott.tsv', 'lanc': 'bdb_jel', 'szotar': 'BDB',
     'mezok': {'tabla': '{tabla}', 'kulcs': '{kulcs}', 'mezo': '{mezo}', 'regi': '{regi}', 'javasolt_uj': '{uj}',
               'ok_kod': '{csoport}', 'ok_szoveg': '{csoport}', 'tanuk': '{tanu}', 'cella_hash': '{cella_hash}',
               'elofordulas': '{elofordulas}'}},
    _bdb_pr('cserek', _nyelves('szakasz', 'nyelv'), regi='{mai_alak}', javasolt_uj='{javasolt_alak}',
            elvetett_uj='{elvetett_alak}', ok_kod='{osztaly}', ok_szoveg='{ok}', tanuk='{tanu_idezet}'),
    _bdb_pr('kieg', _nyelves('szakasz', 'nyelv', 'angol|angol, magyar', 'magyar|angol, magyar'), regi='{mai}',
            javasolt_uj='{javasolt}', ok_szoveg='{ok}', tanuk='{tanu}'),
    _bdb_pr('konyvfeloldas', _nyelves('szakasz'), regi='{hibas_alak}', elvetett_uj='{javitott_alak}',
            ok_kod='{itelet}', ok_szoveg='{ok}'),
    _bdb_pr('kotesek', _nyelves('hely', 'nyelv', 'en', 'hu'), regi='{mai_alak}', elvetett_uj='{elvetett_kotes}',
            ok_szoveg='{ok}'),
    # a `…/szakasz_hu` cella a generált bdb_szakasz_hu-é: a javítás helye a forrása, a forditasok.tsv
    _bdb_pr('rafe', [_en({'cella': _SZAM, 'nyelv': 'angol'}), _hu_ford({'cella': _SZAM + '/szakasz_hu'}),
                     _hu_ford({'cella': _SZAM + '/szakasz_hu'}, _TELJES),
                     _hu_ford({'cella': _SZAM + '/forditas_hu'}), _hu_ford({'cella': 'teljes/forditas_hu'}, _TELJES)],
            regi='{mai_alak}', ok_kod='rafe', ok_szoveg='{regi_megjelenites} | db={db}'),
    _bdb_pr('szorend_atrendez', _nyelves('szakasz', 'hibas_oldal', 'angol|-', 'magyar|-'), regi='{hibas_alak}',
            javasolt_uj='{helyes_alak}', ok_kod='{itelet}', ok_szoveg='{indok}'),
]


_FORRAS_TABLA_RX = re.compile(r'(?:adat|konkordancia)/[A-Za-z0-9_]+\.tsv')


def _forras_helyek(j):
    """A származtatott tábla egy helyének megfelelői a forrásában; ismeretlen származtatott táblára üres."""
    tabla, kulcs, _mezo = j
    k = kulcs_bont(kulcs)
    if tabla == 'adat/thayer_szakaszok.tsv' and 'strong' in k:
        return [('konkordancia/Thayer_teljes.tsv', 'Strong_padded=%s' % k['strong'], 'Teljes_szocikk')]
    if tabla == 'adat/bdb_szakasz_hu.tsv' and 'strong' in k and 'sorszam' in k:
        return [(h['tabla'], _sablon(h['kulcs'], dict(k, n=k['sorszam']), tabla), h['mezo'])
                for h in (_hu_ford({}), _hu_ford({}, _TELJES))]
    return []


class Tablak:
    """Céltáblák cellakeresése kulcs szerint; a táblát egyszer olvassa be."""

    def __init__(self, gyoker):
        self.gyoker, self.tar, self.index = gyoker, {}, {}

    def _tabla(self, ref, tabla):
        if (ref, tabla) not in self.tar:
            self.tar[(ref, tabla)] = tsv_olvas(tabla, ref, self.gyoker)
        return self.tar[(ref, tabla)]

    def szarmazott(self, ref, tabla):
        """A fejléc szerint a tábla a repó egy másik táblájából generált (`# GENERÁLT` + `# forras: …adat|konkordancia…tsv`).
        A külső adathalmazból importált tábla (nincs ilyen `forras:` sora) nem az: oda a beolvasztó közvetlenül ír."""
        megj = self._tabla(ref, tabla)[2]
        return bool(megj) and megj[0].startswith('# GENERÁLT') and \
            any(m.startswith('# forras:') and _FORRAS_TABLA_RX.search(m) for m in megj)

    def keres(self, ref, tabla, kulcs, mezo):
        """(állapot, cellaszöveg): `egy`, `nincs` vagy `tobb` sor illik a kulcsra. Hiányzó vagy rossz tábla: Hiba."""
        k = kulcs_bont(kulcs)
        if not k:
            raise Hiba('%s: hibás kulcs: %r' % (tabla, kulcs))
        t = self._tabla(ref, tabla)
        hianyzik = [o for o in [mezo] + list(k) if o not in t[0]]
        if hianyzik:
            raise Hiba('%s: a céltáblában nincs oszlop: %s' % (tabla, ', '.join(hianyzik)))
        oszlopok = tuple(sorted(k))
        index = self.index.get((ref, tabla, oszlopok))
        if index is None:
            index = collections.defaultdict(list)
            for _n, r in t[1]:
                index[tuple(r[o] for o in oszlopok)].append(r)
            self.index[(ref, tabla, oszlopok)] = index
        talalat = index.get(tuple(k[o] for o in oszlopok), [])
        if len(talalat) == 1:
            return 'egy', talalat[0][mezo]
        return ('tobb' if talalat else 'nincs'), None

    def cella(self, ref, tabla, kulcs, mezo):
        """A cella szövege, ha a kulcs pontosan egy sorra illik; különben None."""
        return self.keres(ref, tabla, kulcs, mezo)[1]


def _elofordulas_db(szoveg, resz):
    db, p = 0, szoveg.find(resz)
    while p >= 0:
        db, p = db + 1, szoveg.find(resz, p + 1)
    return db


def _jeloltek(b, teljes, hely):
    """A sorra illő céltábla-jelöltek [(tábla, kulcs, mező)]; `helyek` nélkül a `mezok` egyetlen helye."""
    if 'helyek' not in b:
        m = [_sablon(b['mezok'][x], teljes, hely) or '-' if x in b['mezok'] else '-' for x in ('tabla', 'kulcs', 'mezo')]
        return [] if '-' in m else [tuple(m)]
    ki = []
    for h in b['helyek']:
        ertekek = dict(teljes)
        for oszlop, minta in h.get('ha', {}).items():
            if oszlop not in teljes:
                raise Hiba('%s: nincs `%s` oszlop' % (hely, oszlop))
            talalat = re.fullmatch(minta, teljes[oszlop])
            if not talalat:
                break
            ertekek.update(talalat.groupdict())
        else:
            ki.append((h['tabla'], _sablon(h['kulcs'], ertekek, hely), h['mezo']))
    return ki


def _adatsor_szam(bajtok):
    """Független sorszámlálás az ellenőrzéshez: nem üres, nem `#` sorok a fejléc nélkül."""
    return sum(1 for s in bajtok.decode('utf-8-sig').split('\n') if s.rstrip('\r') and not s.startswith('#')) - 1


def nyitott_fajl(b, gyoker, tablak):
    """Egy beállítás-tétel: (kimeneti sorok, beolvasott, kiszűrt)."""
    for m in ('fajl', 'lanc', 'szotar', 'mezok'):
        if m not in b:
            raise Hiba('beállítás: hiányzó `%s`' % m)
    ref, fajl = b.get('ref'), b['fajl']
    bajtok = bajtok_olvas(fajl, ref, gyoker)
    _fej, adat, _m = tsv_bont(bajtok, fajl)
    beolvasott = _adatsor_szam(bajtok)

    kapcsolatok = []
    for kk in b.get('kapcsol', []):
        kfej, kadat, _m = tsv_olvas(kk['fajl'], kk.get('ref', ref), gyoker)
        hianyzik = [o for o in list(kk['kulcs']) + kk['mezok'] if o not in kfej]
        if hianyzik:
            raise Hiba('%s: hiányzó oszlop: %s' % (kk['fajl'], ', '.join(hianyzik)))
        index = collections.defaultdict(set)
        for _n, r in kadat:
            index[tuple(r[o] for o in kk['kulcs'])].add(tuple(r[o] for o in kk['mezok']))
        kapcsolatok.append((kk, index))

    kizar, kizar_oszlop = set(), None
    if 'kizar' in b:
        kz = b['kizar']
        kizar_oszlop = kz['oszlop']
        _f, kadat, _m = tsv_olvas(kz['fajl'], kz.get('ref', ref), gyoker, (kizar_oszlop,))
        kizar = {r[kizar_oszlop] for _n, r in kadat}

    ki, kiszurt = [], 0
    for n, sor in adat:
        if any(sor.get(o) not in ertekek for o, ertekek in b.get('szuro', {}).items()) or \
                (kizar_oszlop and sor[kizar_oszlop] in kizar):
            kiszurt += 1
            continue
        teljes = dict(sor)
        for kk, index in kapcsolatok:
            talalat = index.get(tuple(_sablon(v, sor, '%s %d. sor' % (fajl, n)) for v in kk['kulcs'].values()), set())
            ertekek = next(iter(talalat)) if len(talalat) == 1 else ['-'] * len(kk['mezok'])
            for o, e in zip(kk['mezok'], ertekek):
                teljes.setdefault(o, e)
        hely = '%s %d. sor' % (fajl, n)
        u = {}
        for m in ('regi', 'javasolt_uj', 'elvetett_uj', 'ok_kod', 'ok_szoveg', 'tanuk', 'cella_hash', 'elofordulas'):
            u[m] = _sablon(b['mezok'][m], teljes, hely) if m in b['mezok'] else '-'
            u[m] = u[m] or '-'
        if u['javasolt_uj'] == u['elvetett_uj']:                   # elvetett alak nem lehet javaslat
            u['javasolt_uj'] = '-'
        u.update(nyitott_azon='%s:%s:%d' % (b['lanc'], os.path.splitext(os.path.basename(fajl))[0], n),
                 lanc=b['lanc'], szotar=b['szotar'], forras_fajl=fajl, forras_sor=n, helyezheto='nem')
        # származtatott (generált) tábla nem célhely: a javítás a forrásába kerül
        jeloltek = []
        for j in _jeloltek(b, teljes, hely):
            jeloltek += _forras_helyek(j) if tablak.szarmazott(b.get('tabla_ref', ref), j[0]) else [j]
        jeloltek = list(dict.fromkeys(jeloltek))
        talalatok, tobbsoros = [], False       # (jelölt, cellaszöveg, a régi alak darabszáma)
        for j in jeloltek:
            if u['regi'] == '-':
                break
            allapot, szoveg = tablak.keres(b.get('tabla_ref', ref), *j)
            tobbsoros = tobbsoros or allapot == 'tobb'
            if szoveg is not None and _elofordulas_db(szoveg, u['regi']):
                talalatok.append((j, szoveg, _elofordulas_db(szoveg, u['regi'])))
        # egyértelmű csak az egy jelölt egy előfordulása; az előfordulás-sorszám a kimenetben marad, a jel kimondott
        if tobbsoros or len(talalatok) > 1 or (talalatok and talalatok[0][2] > 1):
            u['helyezheto'] = 'nem_egyertelmu'
        elif talalatok:
            u['helyezheto'] = 'igen'
        if len(talalatok) == 1:
            u['cella_hash'] = hashlib.sha1(talalatok[0][1].encode('utf-8')).hexdigest()
        valasztott = [t[0] for t in talalatok] or jeloltek
        valasztott = list(dict.fromkeys(valasztott))        # helyenként egy elem mindhárom oszlopban, azonos sorrendben
        for i, m in enumerate(('tabla', 'kulcs', 'mezo')):
            u[m] = ' ;; '.join(j[i] for j in valasztott) or '-'
        ki.append(u)
    if len(ki) + kiszurt != beolvasott:
        raise Hiba('%s: elveszett sor: beolvasott %d, kimenet %d, kiszűrt %d' % (fajl, beolvasott, len(ki), kiszurt))
    return ki, beolvasott, kiszurt


def elvetett_kivesz(sorok):
    """Amit bármelyik sor ugyanazon a helyen elvetett, az egyik sorban sem javaslat; az alak az `elvetett_uj`-ba kerül."""
    def helyek(s):
        return zip(s['tabla'].split(' ;; '), s['kulcs'].split(' ;; '))
    elvetett = {(t, k, s['regi'], s['elvetett_uj']) for s in sorok if s['elvetett_uj'] != '-' for t, k in helyek(s)}
    for s in sorok:
        if s['javasolt_uj'] != '-' and any((t, k, s['regi'], s['javasolt_uj']) in elvetett for t, k in helyek(s)):
            s['elvetett_uj'], s['javasolt_uj'] = s['javasolt_uj'], '-'


def nyitott(a):
    if a.beallitas:
        beallitas = json.loads(bajtok_olvas(a.beallitas, None, a.gyoker).decode('utf-8-sig'))
    else:
        beallitas = {'fajlok': ALAP_BEALLITAS}
    refek = dict(x.partition('=')[::2] for x in a.ref_lanc or [])
    lancok = {b['lanc'] for b in beallitas['fajlok']}
    if set(refek) - lancok:
        raise Hiba('a --ref-lanc ismeretlen láncot nevez meg: %s' % ', '.join(sorted(set(refek) - lancok)))
    valasztott = [dict(b, ref=refek.get(b['lanc'], b.get('ref'))) for b in beallitas['fajlok']
                  if not a.lanc or b['lanc'] in a.lanc]
    if not valasztott:
        raise Hiba('nincs a --lanc kapcsolóhoz tartozó beállítás')
    tablak, mind = Tablak(a.gyoker), []
    for b in valasztott:
        sorok, be, kiszurt = nyitott_fajl(b, a.gyoker, tablak)
        mind += sorok
        db = collections.Counter(s['helyezheto'] for s in sorok)
        print('%s: beolvasott %d | kiszűrt %d | kimenet %d | helyezhető %d | nem egyértelmű %d | nem %d'
              % (b['fajl'], be, kiszurt, len(sorok), db['igen'], db['nem_egyertelmu'], db['nem']))
    elvetett_kivesz(mind)
    azonok = collections.Counter(s['nyitott_azon'] for s in mind)
    if any(v > 1 for v in azonok.values()):
        raise Hiba('ismétlődő nyitott_azon: %s' % azonok.most_common(1)[0][0])
    tsv_ir(a.ki, NYITOTT_FEJ, mind, ['# GENERÁLT: eszkozok/szotar_kisero.py nyitott | beallitas=%s | ref-lanc=%s'
                                       % (a.beallitas or 'beépített', ' '.join(a.ref_lanc or []) or '-')])
    db = collections.Counter(s['helyezheto'] for s in mind)
    print('összesen: %d sor, helyezhető %d, nem egyértelmű %d, nem %d; %s'
          % (len(mind), db['igen'], db['nem_egyertelmu'], db['nem'], a.ki))
    return 0


# ---------------------------------------------------------------------------
# parok, ellenoriz
# ---------------------------------------------------------------------------
def parok_sorok(parok):
    return [{'lanc': lanc, 'ok': ok, 'csoport': cs, 'darab': db, 'dontesszam': '', 'mondat_helye': ''}
            for (lanc, ok, cs), db in sorted(parok.items())]


def parok(a):
    szamlalo = collections.Counter()
    for forras in a.forras:
        reszek = forras.split('=', 2)
        if len(reszek) != 3 or not reszek[0] or not reszek[2]:
            raise Hiba('a --forras alakja LANC=REF=ÚT (REF lehet üres): %s' % forras)
        lanc, ref, ut = reszek
        _fej, adat, _m = tsv_olvas(ut, ref or None, a.gyoker, ('ok',))
        for _n, r in adat:
            szamlalo[(lanc, r['ok'], csoport(r))] += 1
    tsv_ir(a.ki, PAR_FEJ, parok_sorok(szamlalo),
           ['# GENERÁLT: eszkozok/szotar_kisero.py parok | forras: %s' % ' ; '.join(a.forras)])
    print('párok: %d (%d sorból); %s' % (len(szamlalo), sum(szamlalo.values()), a.ki))
    return 0


_D_RX = re.compile(r'^### (D\d+)\b', re.M)
_DT_RX = re.compile(r'^\| *(DT\d+) *\|', re.M)
_HELYORZO_RX = re.compile(r'^\| *(DT-F\w+) *\|', re.M)


def dontes_azonositok(gyoker):
    """A létező döntésazonosítók: F241_IRANYITAS D-szakaszai, DONTESEK.md DT-sorai, dontesek/uj helyőrzői."""
    def szoveg(ut):
        teljes = os.path.join(gyoker, ut)
        if not os.path.isfile(teljes):
            return ''
        with open(teljes, 'rb') as f:
            return f.read().decode('utf-8-sig')
    ki = set(_D_RX.findall(szoveg('naplok/F241_IRANYITAS.md'))) | set(_DT_RX.findall(szoveg('DONTESEK.md')))
    uj = os.path.join(gyoker, 'dontesek', 'uj')
    if os.path.isdir(uj):
        for f in sorted(os.listdir(uj)):
            if f.endswith('.md'):
                ki |= set(_HELYORZO_RX.findall(szoveg('dontesek/uj/' + f)))
    return ki


def dontes_hibak(dontesek, ismert):
    """(érvényes párok halmaza, hibaszövegek). Érvényes: minden megadott azonosító létezik, és a pár nem ellentmondó."""
    van, hibak, latott = set(), [], {}
    for d in dontesek:
        kulcs = (d['lanc'], d['ok'], d['csoport'])
        ertek = (d['dontesszam'].strip(), d['mondat_helye'].strip())
        if latott.setdefault(kulcs, ertek) != ertek:
            hibak.append('ellentmondó döntéssorok: %s | %s | %s' % kulcs)
        azonok = [x.strip() for x in ertek[0].split(',') if x.strip()]
        rossz = [x for x in azonok if x not in ismert]
        if not azonok or ertek[0] == '-':
            hibak.append('döntésazonosító nélkül: %s | %s | %s' % kulcs)
        elif rossz:
            hibak.append('nem létező döntésazonosító (%s): %s | %s | %s' % ((', '.join(rossz),) + kulcs))
        else:
            van.add(kulcs)
    ellentett = {tuple(h.split(': ', 1)[1].split(' | ')) for h in hibak if h.startswith('ellentmondó')}
    return van - ellentett, hibak


def ellenoriz_adat(naplok, terkepsorok, van):
    """naplok: [(lánc, csere sorok)]; van: a döntéssel fedett párok.
    Visszaad: (térkép nélküli, többszörös, idegen azonosítók, hiányzó párok)."""
    terkep_db = collections.Counter(r['naplo_azon'] for r in terkepsorok)
    naplo_azonok = [r['azon'] for _l, cserek in naplok for r in cserek]
    nelkul = [x for x in naplo_azonok if terkep_db[x] == 0]
    tobb = sorted({x for x in naplo_azonok if terkep_db[x] > 1}
                  | {x for x, v in collections.Counter(naplo_azonok).items() if v > 1})
    ismert = set(naplo_azonok)
    idegen = sorted(x for x in terkep_db if x not in ismert)
    hiany = collections.Counter()
    for lanc, cserek in naplok:
        for r in cserek:
            kulcs = (lanc, r['ok'], csoport(r))
            if kulcs not in van:                        # térképsortól függetlenül
                hiany[kulcs] += 1
    return nelkul, tobb, idegen, hiany


def terkep_betolt(ut, naplok, gyoker):
    """Egy térképfájl sorai; a mi alakunknál a napló- és a lista-ujjlenyomatnak a mai tartalommal egyeznie kell."""
    fej, adat, megj = tsv_olvas(ut, None, gyoker)
    if tuple(fej) == BDB_PR_TERKEP_FEJ:
        if not any(lanc == 'bdb_pr' for lanc, _a, _c in naplok):
            raise Hiba('%s: a bdb_pr alakú térkép csak a bdb_pr naplóval ellenőrizhető' % ut)
        print('megjegyzés: %s a beolvasztó saját alakja, napló- és lista-hash nincs benne: nem ellenőrzött' % ut)
        return [{'naplo_azon': r['vegleges_azon']} for _n, r in adat]
    if tuple(fej) != TERKEP_FEJ:
        raise Hiba('%s: ismeretlen térképfejléc' % ut)
    mezok = _fejmezok(megj)
    if 'csere_sha1' not in mezok or 'listak' not in mezok:
        raise Hiba('%s: a térkép fejlécében nincs napló- és lista-hash; újra kell építeni' % ut)
    illo = [c for _l, _a, c in naplok if csere_hash(c) == mezok['csere_sha1']]
    if not illo:
        raise Hiba('%s: elavult térkép: egyik megadott napló `csere` sorai sem egyeznek a hash-sel' % ut)
    ref = None if mezok.get('ref', '-') == '-' else mezok['ref']
    listak = {}
    for par in mezok['listak'].split(';'):
        lista, _j, sha = par.rpartition('@')
        if hashlib.sha1(bajtok_olvas(lista, ref, gyoker)).hexdigest() != sha:
            raise Hiba('%s: elavult térkép: a lista változott: %s' % (ut, lista))
        listak[lista] = sha
    csoportok = {r['azon']: csoport(r) for r in illo[0]}
    sorok = [r for _n, r in adat]
    vissza = None
    for r in sorok:
        if r['lista_fajl'] == VISSZAVONT:
            if vissza is None:
                vissza = visszavontak(mezok['naplo'], ref, gyoker)
            if vissza.get(r['naplo_azon']) != r['itelet_azon']:
                raise Hiba('%s: `visszavont` jelű sor, de a napló szerint nincs így visszavonva: %s'
                           % (ut, r['naplo_azon']))
        elif r['lista_fajl'] not in listak:
            raise Hiba('%s: a sor listája nincs a fejlécben: %s' % (ut, r['lista_fajl']))
        if r['naplo_azon'] not in csoportok or csoportok[r['naplo_azon']] != r['csoport_vagy_lista_azon']:
            raise Hiba('%s: a térképsor nem illik a naplóhoz: %s' % (ut, r['naplo_azon']))
    return sorok


def ellenoriz(a):
    naplok = []
    for ut in a.naplo:
        lanc, alap, cserek = naplo_olvas(ut, a.ref, a.gyoker)
        if not cserek:
            raise Hiba('%s: nincs `csere` sor: nincs mit ellenőrizni' % ut)
        naplok.append((lanc, alap, cserek))
    terkepsorok = []
    for ut in a.terkep:
        terkepsorok += terkep_betolt(ut, naplok, a.gyoker)
    dontesek = [r for _n, r in tsv_olvas(a.dontes, None, a.gyoker,
                                          ('lanc', 'ok', 'csoport', 'dontesszam', 'mondat_helye'))[1]]
    van, rossz = dontes_hibak(dontesek, dontes_azonositok(a.gyoker))
    csak = [(lanc, c) for lanc, _a, c in naplok]
    nelkul, tobb, idegen, hiany = ellenoriz_adat(csak, terkepsorok, van)
    for cim, lista in (('térképsor nélküli csere-sor', nelkul), ('többszörös azonosító', tobb),
                       ('a naplóban nem álló térképsor', idegen)):
        if lista:
            print('HIBA: %d %s: %s' % (len(lista), cim, ', '.join(lista[:10])))
    for x in rossz:
        print('HIBA: %s' % x)
    if hiany:
        print('HIBA: %d pár döntéssor nélkül (lánc | ok | csoport | sorok):' % len(hiany))
        for (lanc, ok, cs), db in sorted(hiany.items()):
            print('  %s | %s | %s | %d' % (lanc, ok, cs, db))
    if a.ki:
        tsv_ir(a.ki, PAR_FEJ, parok_sorok(hiany))
    if nelkul or tobb or idegen or hiany or rossz:
        return 1
    print('rendben: %d csere-sor, mindnek egy térképsora és döntéssora' % sum(len(c) for _l, c in csak))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description='A szótári beírások kísérőtáblái (F241).')
    p.add_argument('--gyoker', default=GYOKER, help='a repó gyökere (alap: a szkripté)')
    al = p.add_subparsers(dest='parancs', required=True)
    s = al.add_parser('terkep')
    s.add_argument('--lista', action='append', required=True, help='beadott lista, a beadás sorrendjében ismételhető')
    s.add_argument('--naplo', required=True)
    s.add_argument('--itelet', action='append', help='vak vagy kézi ítéletfájl (ismételhető)')
    s.add_argument('--elutasitott', action='append', metavar='LISTA=FÁJL', help='a beolvasztó elutasított-fájlja')
    s.add_argument('--ref')
    s.add_argument('--ki', required=True)
    s = al.add_parser('potlas')
    s.add_argument('--naplo', required=True)
    s.add_argument('--alap-terkep', required=True, help='a beolvasztó azon_terkep.tsv-je')
    s.add_argument('--lista', action='append', required=True, help='a térképből kimaradt sorok listái (ismételhető)')
    s.add_argument('--ref')
    s.add_argument('--ki', required=True)
    s = al.add_parser('koteg')
    for x in ('--lista', '--ki'):
        s.add_argument(x, required=True)
    for x in ('--naplo', '--terkep', '--lanc', '--commit'):
        s.add_argument(x)
    s.add_argument('--generator', action='store_true', help='generátorból jövő változás: nincs napló, commit kell')
    s.add_argument('--ref')
    for m in KEZI_MEZOK:
        s.add_argument('--' + m.replace('_', '-'), dest=m)
    s = al.add_parser('nyitott')
    s.add_argument('--beallitas', help='JSON; nélküle a beépített fájlonkénti beállítás')
    s.add_argument('--lanc', action='append', help='csak ezek a láncok (ismételhető)')
    s.add_argument('--ref-lanc', action='append', metavar='LANC=REF', help='a lánc fájljai `git show REF:út`-tal')
    s.add_argument('--ki', required=True)
    s = al.add_parser('parok')
    s.add_argument('--forras', action='append', required=True, metavar='LANC=REF=ÚT')
    s.add_argument('--ki', required=True)
    s = al.add_parser('ellenoriz')
    s.add_argument('--naplo', action='append', required=True)
    s.add_argument('--terkep', action='append', required=True)
    s.add_argument('--dontes', required=True)
    s.add_argument('--ref')
    s.add_argument('--ki', help='a hiányzó párok TSV-je')
    a = p.parse_args(argv)
    try:
        return {'terkep': terkep, 'potlas': potlas, 'koteg': koteg, 'nyitott': nyitott, 'parok': parok, 'ellenoriz': ellenoriz}[a.parancs](a)
    except (Hiba, ValueError, KeyError, OSError) as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
