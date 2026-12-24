#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: visszavonható sornapló — sor törlése, beszúrása, módosítása olyan táblában, ahol a cellacsere (a közös
beolvasztó) nem elég: a Károli-kereszthivatkozás nyers táblája és az LXX-híd (adat/kulso/lxx_bridge.tsv).

    python naplok/BEOLVASZTAS/tobbi/sornaplo.py [proba] LISTA [--naplo UT]     nem ír (alapértelmezett mód)
    python …/sornaplo.py lista kh  [--ki UT]                                   a sorlista előállítása
    python …/sornaplo.py lista hid --tokenek FAJL [--ki UT]                    (FAJL: xml_id oszlopos TSV)
    python …/sornaplo.py tokenek [--ki UT]                                     a mai híd-tokenlista (πρωι, LXX_OS igazol)
    python …/sornaplo.py alkalmaz LISTA NAPLO [--ir]                           napló + tábla (--ir nélkül próba)
    python …/sornaplo.py ellenoriz NAPLO                                       tábla = alap + élő naplósorok, bájtra
    python …/sornaplo.py visszavon NAPLO AZON|mind --indok "…" [--ir]
    python …/sornaplo.py ujramer LISTA [--tokenek FAJL]                        a mai fán a helyek és hash-ek állnak-e
Mindenhol: `--gyoker MAPPA` (a tábla gyökere; alapértelmezés a repó; más gyökérnél a `lista` `--ki`-t kér).

FORMÁTUM. Lista: `#` fejlécsor (`tabla=`, `alap_sha256=`, `alap_sorok=`, `alap=<commit>`), oszlopfej, TSV-sorok. A napló a
közös beolvasztó naplóalakja (`beolvaszt.Naplo`), saját sornaplóként: `# BEOLVASZTÁSI NAPLÓ | lanc=… | alap=… |
fogyasztó nem olvassa | fajta=sajat_sornaplo | orzo=eszkozok/teszt_sornaplok.py | tabla=… | alap_sha256=… | alap_sorok=…`;
oszlopai a közös `NAPLO_OSZLOPOK`: `mezo` = a művelet, `kulcs` = `hely=…|sor_hash=…|lista_azon=…`, `pozicio` = 0,
`fajta` = `csere` vagy `visszavonas`, `azon` = `<lánc>-00001`. A régi és az új
sor JSON-karakterláncként áll (tab = `\\t`), így tab nélküli és visszaalakítható. `hely`: a sor sorszáma az ALAP-fájlban
(1 = az első sor, az oszlopfej); beszúrásnál `N.k` = az alap N. sora után a k. helyen. `sor_hash`: a régi sor (beszúrásnál
az új sor) SHA-1-e. Az alap a naplóból és a mai táblából visszafejthető (git nem kell); a tábla = alap + az élő
naplósorok. Visszavonás: a fordított művelet új sora (`vonatkozik` = a visszavont azonosító); a napló csak bővül.
TSV-olvasás split('\\t'), írás '\\t'.join (a csv modul nélkül).
"""
import argparse
import collections
import hashlib
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path.insert(0, os.path.join(ROOT, 'eszkozok'))

SAJAT = 'naplok/BEOLVASZTAS/tobbi/sornaplo.py'
TS = '2026-12-23'
LISTA_CIM = '# GENERÁLT: ' + SAJAT
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'
ORZO = 'eszkozok/teszt_sornaplok.py'
LANCNEV = {'kh': 'karoli_kh', 'hid': 'lxx_hid'}
LISTA_OSZLOPOK = ('azon', 'muvelet', 'tabla', 'hely', 'regi', 'uj', 'sor_hash', 'ok', 'tanuk', 'indok', 'proveniencia')
# a közös naplóalak (beolvaszt.NAPLO_OSZLOPOK; a teszt összeveti)
NAPLO_OSZLOPOK = ('azon', 'lanc', 'fajta', 'tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'ok', 'tanuk', 'indok',
                  'proveniencia', 'vonatkozik')
INVERZ = {'sor_torles': 'sor_beszuras', 'sor_beszuras': 'sor_torles', 'sor_modositas': 'sor_modositas'}
KH_FEJ = ['Igehely', 'Kapcsolódó igehely', 'Kapcsolódó igehely magyar megjelenítése']
HID_FEJ = ['hebrew_strong', 'greek_strong', 'count']
KISEROLAP = 'naplok/BEOLVASZTAS/tobbi/lxx_kiserolap.tsv'


class Hiba(Exception):
    pass


# -- alapok ----------------------------------------------------------------------------------------------------------

def sha1(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def kod(s):
    return json.dumps(s, ensure_ascii=False)


def dekod(s):
    """'' -> None (nincs sor); különben a JSON-karakterlánc, sorvég nélkül."""
    if not s:
        return None
    try:
        v = json.loads(s)
    except ValueError:
        raise Hiba('rosszul kódolt sor: %s' % s[:80])
    if not isinstance(v, str) or '\n' in v or '\r' in v:
        raise Hiba('rosszul kódolt sor: %s' % s[:80])
    return v


def tabla_ut(gyoker, rel):
    if not rel or os.path.isabs(rel) or '..' in rel.split('/'):
        raise Hiba('a tábla útja relatív legyen: %r' % rel)
    return os.path.join(gyoker, *rel.split('/'))


def olvas_bajt(ut):
    with open(ut, 'rb') as f:
        return f.read()


def olvas_tabla(ut):
    """-> (sorok sorvég nélkül, sorvég). Csak egységes sorvégű, záró sorvéges fájl."""
    s = olvas_bajt(ut).decode('utf-8')
    if not s.endswith('\n'):
        raise Hiba('%s: nincs záró sorvég' % ut)
    sorok = s[:-1].split('\n')
    eol = '\r\n' if all(x.endswith('\r') for x in sorok) else '\n'
    if eol == '\r\n':
        sorok = [x[:-1] for x in sorok]
    if any('\r' in x for x in sorok):
        raise Hiba('%s: vegyes sorvég' % ut)
    return sorok, eol


def tabla_bajt(sorok, eol):
    return ''.join(x + eol for x in sorok).encode('utf-8')


def ir_atomi_elokeszit(ut, adat):
    tmp = ut + '.sornaplo.tmp'
    with open(tmp, 'wb') as f:
        f.write(adat)
    return tmp


def tsv_olvas(ut):
    """(fejlécsorok, oszlopnevek, [dict]) egy `#` fejlécű TSV-ből."""
    szoveg = olvas_bajt(ut).decode('utf-8')
    cimek, oszlop, ki = [], None, []
    for n, s in enumerate(szoveg.split('\n'), 1):
        if not s:
            continue
        if oszlop is None and s.startswith('#'):
            cimek.append(s)
        elif oszlop is None:
            oszlop = s.split('\t')
        else:
            m = s.split('\t')
            if len(m) != len(oszlop):
                raise Hiba('%s: a %d. sor mezőszáma hibás' % (ut, n))
            ki.append(dict(zip(oszlop, m)))
    if oszlop is None:
        raise Hiba('%s: nincs oszlopfej' % ut)
    return cimek, oszlop, ki


def fejmezok(cim):
    return dict(x.split('=', 1) for x in cim.split(' | ')[1:] if '=' in x)


def sorok_szoveg(oszlopok, sorok):
    for s in sorok:
        if any('\t' in s[o] or '\n' in s[o] or '\r' in s[o] for o in oszlopok):
            raise Hiba('tab vagy sortörés egy mezőben: %s' % s['azon'])
    return ''.join('\t'.join(s[o] for o in oszlopok) + '\n' for s in sorok)


# -- a sorműveletek magja --------------------------------------------------------------------------------------------

def hely_bont(e):
    """-> (N, k); törlésnél és módosításnál k = None."""
    r = e['hely'].split('.')
    vart = 2 if e['muvelet'] == 'sor_beszuras' else 1
    if len(r) != vart or not all(x.isdigit() for x in r):
        raise Hiba('%s: hibás hely: %r' % (e['azon'], e['hely']))
    return int(r[0]), (int(r[1]) if vart == 2 else None)


def szetvalogat(bejegyzesek, n):
    """-> ({N: törlés}, {N: módosítás}, {N: {k: beszúrás}}); ütköző hely: Hiba. `n`: az alap sorainak száma."""
    torol, modosit, beszur = {}, {}, collections.defaultdict(dict)
    for e in bejegyzesek:
        m = e['muvelet']
        if m not in INVERZ:
            raise Hiba('%s: ismeretlen művelet: %r' % (e['azon'], m))
        regi, uj = dekod(e['regi']), dekod(e['uj'])
        if (regi is None) != (m == 'sor_beszuras') or (uj is None) != (m == 'sor_torles'):
            raise Hiba('%s: a régi / új sor nem illik a művelethez (%s)' % (e['azon'], m))
        if sha1(uj if m == 'sor_beszuras' else regi) != e['sor_hash']:
            raise Hiba('%s: elavult vagy hibás sor_hash' % e['azon'])
        hely, k = hely_bont(e)
        if m == 'sor_beszuras':
            if not 0 <= hely <= n:
                raise Hiba('%s: a hely a táblán kívül: %s' % (e['azon'], e['hely']))
            if k in beszur[hely]:
                raise Hiba('%s: ezen a helyen már áll beszúrás: %s (%s)' % (e['azon'], e['hely'], beszur[hely][k]['azon']))
            beszur[hely][k] = e
        else:
            if not 1 <= hely <= n:
                raise Hiba('%s: a hely a táblán kívül: %s' % (e['azon'], e['hely']))
            if hely in torol or hely in modosit:
                raise Hiba('%s: az alap %d. sorát már törli vagy módosítja: %s'
                           % (e['azon'], hely, (torol.get(hely) or modosit.get(hely))['azon']))
            (torol if m == 'sor_torles' else modosit)[hely] = e
    return torol, modosit, beszur


def alkalmaz_sorok(alap, bejegyzesek):
    """alap + bejegyzések -> a tábla sorai. A régi sornak az alap megnevezett sorával egyeznie kell."""
    torol, modosit, beszur = szetvalogat(bejegyzesek, len(alap))
    for hely, e in list(torol.items()) + list(modosit.items()):
        if alap[hely - 1] != dekod(e['regi']):
            raise Hiba('%s: elavult: az alap %d. sora más: %r' % (e['azon'], hely, alap[hely - 1][:80]))
    ki = []
    for i in range(len(alap) + 1):
        if i and i not in torol:
            ki.append(dekod(modosit[i]['uj']) if i in modosit else alap[i - 1])
        if i in beszur:
            ki.extend(dekod(beszur[i][k]['uj']) for k in sorted(beszur[i]))
    return ki


def visszafejt(mai, elo, n):
    """A mai tábla és az élő naplósorok -> az alap sorai."""
    torol, modosit, beszur = szetvalogat(elo, n)
    alap, p = [], 0

    def vesz(vart=None):
        nonlocal p
        if p >= len(mai) or (vart is not None and mai[p] != vart):
            raise Hiba('a tábla eltér a naplótól a %d. soránál: %r' % (p + 1, (mai[p] if p < len(mai) else '')[:80]))
        p += 1
        return mai[p - 1]

    for i in range(n + 1):
        if i:
            if i in torol:
                alap.append(dekod(torol[i]['regi']))
            elif i in modosit:
                vesz(dekod(modosit[i]['uj']))
                alap.append(dekod(modosit[i]['regi']))
            else:
                alap.append(vesz())
        if i in beszur:
            for k in sorted(beszur[i]):
                vesz(dekod(beszur[i][k]['uj']))
    if p != len(mai):
        raise Hiba('a tábla eltér a naplótól: %d többletsor a végén' % (len(mai) - p))
    return alap


# -- lista és napló --------------------------------------------------------------------------------------------------

def lista_olvas(ut):
    cimek, oszlop, sorok = tsv_olvas(ut)
    if not cimek or not cimek[0].startswith(LISTA_CIM) or tuple(oszlop) != LISTA_OSZLOPOK:
        raise Hiba('%s: nem sorlista (fejléc)' % ut)
    fej = fejmezok(cimek[0])
    if not all(fej.get(x) for x in ('tabla', 'alap_sha256', 'alap_sorok', 'alap')):
        raise Hiba('%s: a fejlécből hiányzik a tabla / alap_sha256 / alap_sorok / alap' % ut)
    if any(s['tabla'] != fej['tabla'] for s in sorok):
        raise Hiba('%s: idegen tábla egy sorban' % ut)
    if len({s['azon'] for s in sorok}) != len(sorok):
        raise Hiba('%s: ismétlődő azonosító' % ut)
    fej['lista'] = cimek[0].split(' | ')[0].rsplit(' lista ', 1)[-1]
    return fej, sorok


def naplo_olvas(ut):
    """-> (fejléc-mezők, sorok a belső alakban: a közös naplóoszlopokból a `mezo` a művelet, a `kulcs` bontva)."""
    cimek, oszlop, sorok = tsv_olvas(ut)
    if not cimek or not cimek[0].startswith(NAPLO_CIM) or tuple(oszlop) != NAPLO_OSZLOPOK:
        raise Hiba('%s: nem sornapló (fejléc)' % ut)
    fej = fejmezok(cimek[0])
    if fej.get('fajta') != 'sajat_sornaplo' or not all(fej.get(x) for x in ('lanc', 'alap', 'tabla', 'alap_sha256',
                                                                             'alap_sorok')):
        raise Hiba('%s: nem saját sornapló, vagy hiányos a fejléce' % ut)
    ki = []
    for n, s in enumerate(sorok, 1):
        if s['azon'] != '%s-%05d' % (fej['lanc'], n) or s['lanc'] != fej['lanc']:
            raise Hiba('%s: a %d. naplósor azonosítója hibás: %s' % (ut, n, s['azon']))
        if s['fajta'] != ('visszavonas' if s['vonatkozik'] else 'csere'):
            raise Hiba('%s: %s: a fajta nem illik a `vonatkozik` mezőhöz' % (ut, s['azon']))
        k = dict(x.partition('=')[::2] for x in s['kulcs'].split('|'))
        if set(k) != {'hely', 'sor_hash', 'lista_azon'}:
            raise Hiba('%s: %s: hibás kulcs: %r' % (ut, s['azon'], s['kulcs']))
        ki.append(dict(azon=s['azon'], muvelet=s['mezo'], tabla=s['tabla'], hely=k['hely'], regi=s['regi'], uj=s['uj'],
                       sor_hash=k['sor_hash'], ok=s['ok'], tanuk=s['tanuk'], indok=s['indok'],
                       proveniencia=s['proveniencia'], lista_azon=k['lista_azon'], vonatkozik=s['vonatkozik']))
    return fej, ki


def naplo_sor(lanc, e):
    """A belső alak -> a közös naplóoszlopok."""
    return dict(azon=e['azon'], lanc=lanc, fajta='visszavonas' if e['vonatkozik'] else 'csere', tabla=e['tabla'],
                kulcs='hely=%s|sor_hash=%s|lista_azon=%s' % (e['hely'], e['sor_hash'], e['lista_azon']),
                mezo=e['muvelet'], pozicio='0', regi=e['regi'], uj=e['uj'], ok=e['ok'], tanuk=e['tanuk'],
                indok=e['indok'], proveniencia=e['proveniencia'], vonatkozik=e['vonatkozik'])


def elok(sorok):
    """Az élő (nem visszavonás, és vissza nem vont) naplósorok."""
    halott = {s['vonatkozik'] for s in sorok if s['vonatkozik']}
    return [s for s in sorok if not s['vonatkozik'] and s['azon'] not in halott]


def allapot(gyoker, naplo):
    """A napló és a tábla egyeztetése: -> (fej, sorok, élő, alap, mai, eol); eltérésnél Hiba."""
    fej, sorok = naplo_olvas(naplo)
    if any(s['tabla'] != fej.get('tabla') for s in sorok):
        raise Hiba('a naplóban idegen tábla')
    mai, eol = olvas_tabla(tabla_ut(gyoker, fej.get('tabla')))
    elo = elok(sorok)
    alap = visszafejt(mai, elo, int(fej['alap_sorok']))
    if sha256(tabla_bajt(alap, eol)) != fej['alap_sha256']:
        raise Hiba('a visszafejtett alap ujjlenyomata eltér: a táblát a naplón kívül módosították')
    if alkalmaz_sorok(alap, elo) != mai:
        raise Hiba('a tábla eltér az alap + élő naplósorok eredményétől')
    return fej, sorok, elo, alap, mai, eol


def helyet_keres(e, alap, hashek):
    """Üres `hely` törlésnél / módosításnál: a sor_hash egyetlen előfordulása; kettőzött sornál Hiba."""
    if e['hely']:
        return e
    if e['muvelet'] == 'sor_beszuras':
        raise Hiba('%s: beszúrásnál a hely kötelező' % e['azon'])
    talalat = hashek.get(e['sor_hash'], [])
    if len(talalat) != 1:
        raise Hiba('%s: %s: %d egyező sor (%s)' % (e['azon'], 'kétértelmű hely' if talalat else 'elavult hash',
                                                   len(talalat), ', '.join(map(str, talalat[:5]))))
    return dict(e, hely=str(talalat[0]))


def tervez(gyoker, lista_ut, naplo=None, lanc=None, orzo=None):
    """A lista alkalmazásának terve, írás nélkül: -> (tabla_rel, uj_naplosorok, uj_bajt, fej, mai_sorszam, uj_sorszam)."""
    lfej, lsorok = lista_olvas(lista_ut)
    rel = lfej['tabla']
    nfej = None
    if naplo and os.path.exists(naplo):
        nfej, regi_sorok, elo, alap, mai, eol = allapot(gyoker, naplo)
        if nfej['tabla'] != rel:
            raise Hiba('a napló másik táblához tartozik: %s' % nfej['tabla'])
    else:
        mai, eol = olvas_tabla(tabla_ut(gyoker, rel))
        regi_sorok, elo, alap = [], [], mai
    if sha256(tabla_bajt(alap, eol)) != lfej['alap_sha256'] or len(alap) != int(lfej['alap_sorok']):
        raise Hiba('elavult lista: a tábla alapja nem az, amelyből a lista készült (ujramer)')
    hashek = collections.defaultdict(list)
    for i, s in enumerate(alap, 1):
        hashek[sha1(s)].append(i)
    lanc = (nfej or {}).get('lanc') or lanc or LANCNEV.get(lfej['lista'], lfej['lista'])
    ujak = []
    for n, e in enumerate(lsorok, 1):
        e = helyet_keres(e, alap, hashek)
        ujak.append(dict(e, azon='%s-%05d' % (lanc, len(regi_sorok) + n), lista_azon=e['azon'], vonatkozik=''))
    uj = alkalmaz_sorok(alap, elo + ujak)
    fej = {'tabla': rel, 'alap_sha256': lfej['alap_sha256'], 'alap_sorok': lfej['alap_sorok'], 'lanc': lanc,
           'alap': (nfej or lfej)['alap'], 'orzo': (nfej or {}).get('orzo') or orzo or ORZO}
    return rel, ujak, tabla_bajt(uj, eol), fej, len(mai), len(uj)


def naplo_bovit(naplo, fej, ujak):
    elo = ''
    if not os.path.exists(naplo):
        os.makedirs(os.path.dirname(os.path.abspath(naplo)), exist_ok=True)
        elo = ('%s | lanc=%s | alap=%s | fogyasztó nem olvassa | fajta=sajat_sornaplo | orzo=%s | tabla=%s | '
               'alap_sha256=%s | alap_sorok=%s\n%s\n') % (NAPLO_CIM, fej['lanc'], fej['alap'], fej['orzo'], fej['tabla'],
                                                        fej['alap_sha256'], fej['alap_sorok'],
                                                        '\t'.join(NAPLO_OSZLOPOK))
    with open(naplo, 'ab') as f:
        f.write((elo + sorok_szoveg(NAPLO_OSZLOPOK, [naplo_sor(fej['lanc'], e) for e in ujak])).encode('utf-8'))


def kiir(gyoker, rel, naplo, fej, ujak, bajt):
    ut = tabla_ut(gyoker, rel)
    if os.path.abspath(naplo) == os.path.abspath(ut):
        raise Hiba('a napló nem lehet maga a tábla')
    tmp = ir_atomi_elokeszit(ut, bajt)
    try:
        naplo_bovit(naplo, fej, ujak)
        os.replace(tmp, ut)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def bontas(sorok):
    c = collections.Counter(s['muvelet'] for s in sorok)
    return ', '.join('%s %d' % (k, c[k]) for k in INVERZ)


def cmd_proba(a):
    rel, ujak, _b, _f, regi_db, uj_db = tervez(a.gyoker, a.lista_ut, a.naplo)
    print('próba: %s: %d sorművelet (%s); a tábla %d -> %d sor (oszlopfejjel); semmi nem íródott'
          % (rel, len(ujak), bontas(ujak), regi_db, uj_db))


def cmd_alkalmaz(a):
    rel, ujak, bajt, fej, regi_db, uj_db = tervez(a.gyoker, a.lista_ut, a.naplo, a.lanc, a.orzo)
    if not ujak:
        print('üres lista, nincs teendő')
        return
    print('%s: %d sorművelet (%s); %d -> %d sor' % (rel, len(ujak), bontas(ujak), regi_db, uj_db))
    if not a.ir:
        print('próba: semmi nem íródott (--ir)')
        return
    kiir(a.gyoker, rel, a.naplo, fej, ujak, bajt)
    print('beírva; napló: %s (%s … %s)' % (a.naplo, ujak[0]['azon'], ujak[-1]['azon']))


def cmd_ellenoriz(a):
    fej, sorok, elo, alap, mai, _e = allapot(a.gyoker, a.naplo)
    print('rendben: %s = alap (%d sor, %s) + %d élő naplósor (összes: %d) = %d sor, bájtra'
          % (fej['tabla'], len(alap), fej['alap_sha256'][:12], len(elo), len(sorok), len(mai)))


def visszavonas_sorok(sorok, azon, indok, lanc):
    if not indok.strip() or '\t' in indok or '\n' in indok or '\r' in indok:
        raise Hiba('az indok kötelező, tab és sortörés nélkül')
    elo = {s['azon']: s for s in elok(sorok)}
    if azon == 'mind':
        cel = list(elo.values())
        if not cel:
            raise Hiba('nincs élő naplósor')
    else:
        x = next((s for s in sorok if s['azon'] == azon), None)
        if x is None:
            raise Hiba('nincs ilyen naplósor: %s' % azon)
        if x['vonatkozik']:
            raise Hiba('%s: visszavonás sora nem vonható vissza (a lista alkalmazható újra)' % azon)
        if azon not in elo:
            raise Hiba('%s: már vissza van vonva' % azon)
        cel = [x]
    return [dict(s, azon='%s-%05d' % (lanc, len(sorok) + n), muvelet=INVERZ[s['muvelet']], regi=s['uj'], uj=s['regi'],
                 ok='VISSZAVONAS', tanuk='', indok=indok, proveniencia='manual', vonatkozik=s['azon'])
            for n, s in enumerate(cel, 1)]


def cmd_visszavon(a):
    fej, sorok, elo, alap, mai, eol = allapot(a.gyoker, a.naplo)
    ujak = visszavonas_sorok(sorok, a.azon, a.indok, fej['lanc'])
    halott = {s['vonatkozik'] for s in ujak}
    uj = alkalmaz_sorok(alap, [s for s in elo if s['azon'] not in halott])
    print('%s: %d naplósor visszavonása; %d -> %d sor' % (fej['tabla'], len(ujak), len(mai), len(uj)))
    for s in ujak[:5]:
        print('  %s <- %s %s hely=%s %s' % (s['azon'], s['vonatkozik'], s['muvelet'], s['hely'],
                                          (s['regi'] or s['uj'])[:70]))
    if not a.ir:
        print('próba: semmi nem íródott (--ir)')
        return
    kiir(a.gyoker, fej['tabla'], a.naplo, fej, ujak, tabla_bajt(uj, eol))
    print('visszavonva: %s (%d naplósor)' % (a.azon, len(ujak)))


# -- a listák előállítása --------------------------------------------------------------------------------------------

def bejegyzes(muvelet, tabla, hely, regi, uj, ok, tanuk, indok, proveniencia):
    return dict(muvelet=muvelet, tabla=tabla, hely=hely, regi='' if regi is None else kod(regi),
                uj='' if uj is None else kod(uj), sor_hash=sha1(uj if regi is None else regi), ok=ok, tanuk=tanuk,
                indok=indok, proveniencia=proveniencia)


def git_fa(gyoker):
    """A `gyoker`, ha maga egy git-munkafa gyökere; különben a repó (git nélküli táblamásolat: a repó története a tanú,
    a tartalom egyezését az `alap_commit` a `gyoker` fájljával méri)."""
    r = subprocess.run(['git', '-C', gyoker, 'rev-parse', '--show-toplevel'], capture_output=True)
    sajat = r.returncode == 0 and os.path.realpath(r.stdout.decode('utf-8').strip()) == os.path.realpath(gyoker)
    return gyoker if sajat else ROOT


def alap_commit(*relek, gyoker=ROOT):
    """A megnevezett táblákat utoljára módosító commit a `gyoker` fa történetében (a lista alapja). Ha egy tábla a
    `gyoker` fában eltér a commitban állótól (nem commitolt módosítás), Hiba."""
    fa = git_fa(gyoker)

    def git(*argv):
        r = subprocess.run(['git', '-C', fa] + list(argv), capture_output=True)
        if r.returncode:
            raise Hiba('git %s: %s' % (' '.join(argv), r.stderr.decode('utf-8', 'replace').strip()))
        return r.stdout
    sha = git('log', '-1', '--format=%H', '--', *relek).decode().strip()
    if not sha:
        raise Hiba('nincs commit a táblákra: %s' % ', '.join(relek))
    for rel in relek:
        if git('show', '%s:%s' % (sha, rel)) != olvas_bajt(tabla_ut(gyoker, rel)):
            raise Hiba('%s: a tábla eltér az utolsó módosító commitban állótól' % rel)
    return sha


def lista_szoveg(nev, rel, alap, eol, sorok, scope, forras, elotag, tovabbi='', commit='0' * 40):
    cim = '%s lista %s | tabla=%s | alap_sha256=%s | alap_sorok=%d | alap=%s%s | scope=%s | forras=%s | ts=%s' % (
        LISTA_CIM, nev, rel, sha256(tabla_bajt(alap, eol)), len(alap), commit, tovabbi, scope, forras, TS)
    for n, s in enumerate(sorok, 1):
        s['azon'] = '%s-%05d' % (elotag, n)
    return cim + '\n' + '\t'.join(LISTA_OSZLOPOK) + '\n' + sorok_szoveg(LISTA_OSZLOPOK, sorok)


def kh_lista(gyoker):
    """-> (szöveg, összegzés). Törlés: kettőzött és nem megerősített sor; beszúrás a tábla végére: `mek_sorok()`."""
    import karoli_kh_szuro as K
    rel = os.path.relpath(K.NYERS, K.GYOKER).replace(os.sep, '/')
    alap, eol = olvas_tabla(tabla_ut(gyoker, rel))
    if alap[0].split('\t') != KH_FEJ:
        raise Hiba('%s: váratlan oszlopfej' % rel)
    javitott_rel = os.path.relpath(K.JAVITOTT, K.GYOKER).replace(os.sep, '/')
    jav = {}
    for s in olvas_bajt(K.JAVITOTT).decode('utf-8').split('\n'):
        m = s.rstrip('\r').split('\t')
        if len(m) == 6 and not s.startswith('#') and m[0] != 'igehely':
            jav[(m[0], m[1])] = m
    sorok, latott, marad, db = [], {}, 0, collections.Counter()
    for n, s in enumerate(alap[1:], 2):
        r = dict(zip(KH_FEJ, s.split('\t')))
        k = K.kulcs(r)
        j = jav.get(k)
        if k in latott:
            db['KH_KETTOZOTT'] += 1
            sorok.append(bejegyzes(
                'sor_torles', rel, str(n), s, None, 'KH_KETTOZOTT', 'HunKar',
                'kettőzött kulcs (%s -> %s): az alap %d. sora az első példány, ez a második; DT707' % (k + (latott[k],)),
                'scope=%s | forras=%s lista kh | ts=%s' % (rel, SAJAT, TS)))
            continue
        latott[k] = n
        if j is None:
            raise Hiba('%s %d. sora nincs a javított táblában (nincs ítélet): %s -> %s' % ((rel, n) + k))
        if K.elfogad(*k):
            marad += 1
            continue
        ok = 'KH_' + j[2].upper()
        db[ok] += 1
        sorok.append(bejegyzes('sor_torles', rel, str(n), s, None, ok, 'HunKar+MEK',
                               'DT650: szint=%s; forras=%s; %s' % (j[2], j[3], j[4]), j[5]))
    sorszam = 0
    for r in K.mek_sorok():
        k = K.kulcs(r)
        if k in latott or not K.elfogad(*k):
            continue
        latott[k] = 0
        sorszam += 1
        j = jav[k]
        db['KH_MEK_UJ'] += 1
        sorok.append(bejegyzes('sor_beszuras', rel, '%d.%d' % (len(alap), sorszam), None,
                               '\t'.join(r[o] for o in KH_FEJ), 'KH_MEK_UJ', 'MEK',
                               'DT650, DT651: csak a MEK-ben álló, megerősített sor; %s' % j[4], j[5]))
    szoveg = lista_szoveg('kh', rel, alap, eol, sorok, '%s × %s' % (rel, javitott_rel),
                          'eszkozok/karoli_kh_szuro.py (egyedi, elfogad, mek_sorok)', 'kh',
                          commit=alap_commit(rel, gyoker=gyoker))
    ossz = 'kh: alap %d adatsor; törlés %d (%s), beszúrás %d; marad %d; utána %d adatsor' % (
        len(alap) - 1, len(sorok) - sorszam, ', '.join('%s %d' % x for x in sorted(db.items()) if x[0] != 'KH_MEK_UJ'),
        sorszam, marad, marad + sorszam)
    return szoveg, ossz


def tokenek_olvas(ut):
    _c, oszlop, sorok = tsv_olvas(ut)
    if 'xml_id' not in oszlop:
        raise Hiba('%s: nincs xml_id oszlop' % ut)
    ki = collections.OrderedDict((r['xml_id'], r) for r in sorok)
    if len(ki) != len(sorok):
        raise Hiba('%s: ismétlődő xml_id' % ut)
    return ki


def hid_szamol(gyoker, tokenek):
    """Az `L.bridge_sorok` szabálya (küszöbbel), de csak a `tokenek` xml_id-i kapnak javítást.
    -> (bridge_sorok kimenete, Counter((héber, görög): előjeles token-változás))."""
    import lxx_strong_javitas as L
    konk = os.path.join(ROOT, 'konkordancia')
    jt = L.javitasok(ROOT)
    latott, delta = set(), collections.Counter()

    def csak_a_lista(konk_, jt_):
        for f in L.macula_fajlok(konk_):
            for r in L.tsv(f)[1]:
                x = r.get('xml_id', '')
                if x not in tokenek:
                    yield r, L.strong_g(r.get('gorog_strong')), False
                    continue
                g, jv = L.javit(r.get('gorog_lxx', ''), r.get('gorog_strong', ''), jt_)
                if not jv or x in latott:
                    raise Hiba('%s: a token nem javítható (nincs rá szabály, a javítás már be van írva, vagy az xml_id '
                               'nem egyedi)' % x)
                latott.add(x)
                h = (r.get('strong') or '').strip()
                if h:
                    delta[(h, L.strong_g(r.get('gorog_strong')))] -= 1
                    if g:
                        delta[(h, g)] += 1
                yield r, g, jv

    eredeti = L.macula_tokenek
    L.macula_tokenek = csak_a_lista
    try:
        ki = L.bridge_sorok(gyoker, konk, jt)
    finally:
        L.macula_tokenek = eredeti
    if len(latott) != len(tokenek):
        raise Hiba('a Maculában nincs meg: %s' % ', '.join(sorted(set(tokenek) - latott)[:5]))
    return ki, delta


def hid_lista(gyoker, tokenek_ut):
    import lxx_strong_javitas as L
    rel = L.BRIDGE.replace(os.sep, '/')
    alap, eol = olvas_tabla(tabla_ut(gyoker, rel))
    if alap[0].split('\t') != HID_FEJ:
        raise Hiba('%s: váratlan oszlopfej' % rel)
    tokenek = tokenek_olvas(tokenek_ut)
    ujsorok, delta = hid_szamol(gyoker, tokenek)
    uj = collections.OrderedDict(((r['hebrew_strong'], r['greek_strong']), r['count']) for r in ujsorok)
    tsha = sha256(olvas_bajt(tokenek_ut))
    prov = 'scope=%s × %d token (sha256 %s) × konkordancia/Macula_heber_*.tsv | forras=%s lista hid ' \
           '(L.bridge_sorok) | ts=%s' % (rel, len(tokenek), tsha[:12], SAJAT, TS)
    tanuk = ' ;; '.join(sorted({r.get('tanuk') or 'manual' for r in tokenek.values()}))

    def sor(muv, hely, regi, ujs, ok, k, db):
        return bejegyzes(muv, rel, hely, regi, ujs, ok, tanuk,
                         'héber %s, görög %s: %s -> %s (a listázott tokenek különbsége %+d)'
                         % (k[0], k[1], db[0], db[1], delta.get((k[0], L.strong_g(k[1])), 0)), prov)

    sorok, latott = [], set()
    for n, s in enumerate(alap[1:], 2):
        m = s.split('\t')
        k = (m[0], m[1])
        if k in latott:
            raise Hiba('%s: kettőzött kulcs: %s %s' % ((rel,) + k))
        latott.add(k)
        if k not in uj:
            sorok.append(sor('sor_torles', str(n), s, None, 'HID_ELTUNIK', k, (m[2], '0')))
        elif uj[k] != m[2]:
            sorok.append(sor('sor_modositas', str(n), s, '\t'.join((k[0], k[1], uj[k])), 'HID_MODOSUL', k, (m[2], uj[k])))
    sorszam = 0
    for k, db in uj.items():
        if k not in latott:
            sorszam += 1
            sorok.append(sor('sor_beszuras', '%d.%d' % (len(alap), sorszam), None, '\t'.join((k[0], k[1], db)),
                             'HID_UJ', k, ('0', db)))
    szoveg = lista_szoveg('hid', rel, alap, eol, sorok, '%s × %d token × konkordancia/Macula_heber_*.tsv'
                          % (rel, len(tokenek)), 'eszkozok/lxx_strong_javitas.py bridge_sorok', 'hid',
                          ' | tokenek=%d | tokenek_sha256=%s' % (len(tokenek), tsha),
                          commit=alap_commit(rel, gyoker=gyoker))
    # önellenőrzés: a lista alkalmazása pontosan a bridge_sorok kimenete, sorrenddel
    vart = [alap[0]] + ['\t'.join((r['hebrew_strong'], r['greek_strong'], r['count'])) for r in ujsorok]
    if alkalmaz_sorok(alap, sorok) != vart:
        raise Hiba('a híd-lista alkalmazása nem adja a bridge_sorok kimenetét')
    ossz = 'hid: %d token; alap %d adatsor; %s; utána %d adatsor' % (
        len(tokenek), len(alap) - 1, bontas(sorok), len(ujsorok))
    return szoveg, ossz


def lista_keszit(gyoker, nev, tokenek_ut):
    if nev == 'kh':
        return kh_lista(gyoker)
    if not tokenek_ut:
        raise Hiba('a híd-listához --tokenek kell')
    return hid_lista(gyoker, tokenek_ut)


def cmd_lista(a):
    if not a.ki and os.path.realpath(a.gyoker) != os.path.realpath(ROOT):
        raise Hiba('más --gyoker mellett a --ki kötelező')
    ki = a.ki or os.path.join(ITT, '%s_sorlista.tsv' % a.nev)
    szoveg, ossz = lista_keszit(a.gyoker, a.nev, a.tokenek)
    with open(ki, 'wb') as f:
        f.write(szoveg.encode('utf-8'))
    print(ossz)
    print('kiírva: %s' % ki)


def tokenek_szoveg():
    """A mai híd-tokenlista: a lxx_kiserolap.tsv azon πρωι sorai, ahol az LXX_OS ugyanabban a Károli-versben, ugyanazon
    az alakon csak a helyes Strongot adja (a lxx_os_tanu.py logikája)."""
    import lxx_strong_javitas as L
    ix, _ = L.lxx_os_index(os.path.join(ROOT, 'konkordancia'))
    _c, _o, sorok = tsv_olvas(os.path.join(ROOT, *KISEROLAP.split('/')))
    ki = []
    for r in sorok:
        if r['alak_norm'] != 'πρωι':
            continue
        strongok = {s for k in r['karoli'].split(';') for (s, _l) in ix.get(k, {}).get(r['alak_norm'], {})}
        if strongok == {r['uj']}:
            tanuk = '+'.join(['LXX_OS'] + (['TAGNT'] if 'stepbible' in r['tanu_csaladok'] else []))
            ki.append((r['xml_id'], r['karoli'], r['regi'], r['uj'], tanuk))
    cim = '# GENERÁLT: %s tokenek | scope=%s (alak_norm=πρωι) × konkordancia/LXX_OS/*.tsv | forras=sornaplo.py ' \
          '(LXX_OS: azonos vers és alak, csak a helyes Strong) | ts=%s' % (SAJAT, KISEROLAP, TS)
    fej = ('xml_id', 'karoli', 'regi', 'uj', 'tanuk')
    return cim + '\n' + ''.join('\t'.join(r) + '\n' for r in [fej] + ki), len(ki)


def cmd_tokenek(a):
    szoveg, n = tokenek_szoveg()
    if not a.ki:
        sys.stdout.write(szoveg)
        return
    with open(a.ki, 'wb') as f:
        f.write(szoveg.encode('utf-8'))
    print('%d token; kiírva: %s' % (n, a.ki))


def cmd_ujramer(a):
    fej, sorok = lista_olvas(a.lista_ut)
    mai, eol = olvas_tabla(tabla_ut(a.gyoker, fej['tabla']))
    halmaz = set(mai)
    hibak = []
    for e in sorok:
        if e['muvelet'] == 'sor_beszuras':
            if dekod(e['uj']) in halmaz:
                hibak.append('%s: a beszúrandó sor már a táblában áll' % e['azon'])
        elif not e['hely'].isdigit() or not 1 <= int(e['hely']) <= len(mai) or sha1(mai[int(e['hely']) - 1]) != e['sor_hash']:
            hibak.append('%s: a(z) %s. sor hash-e nem egyezik' % (e['azon'], e['hely']))
    alap_all = sha256(tabla_bajt(mai, eol)) == fej['alap_sha256']
    print('%s: %d sorművelet; alap-ujjlenyomat %s; elavult sor %d' % (
        fej['tabla'], len(sorok), 'egyezik' if alap_all else 'ELTÉR', len(hibak)))
    for h in hibak[:10]:
        print('  ' + h)
    egyezik = None
    if fej['lista'] == 'kh' or (fej['lista'] == 'hid' and a.tokenek):
        szoveg, _ossz = lista_keszit(a.gyoker, fej['lista'], a.tokenek)
        egyezik = szoveg.encode('utf-8') == olvas_bajt(a.lista_ut)
        print('újragenerálva a mai fán: %s' % ('bájtra azonos' if egyezik else 'ELTÉR'))
    else:
        print('újragenerálás kihagyva (híd-listánál: --tokenek)')
    if hibak or not alap_all or egyezik is False:
        raise Hiba('a lista a mai fán nem áll')


# -- parancssor ------------------------------------------------------------------------------------------------------

def parancssor():
    kozos = argparse.ArgumentParser(add_help=False)
    kozos.add_argument('--gyoker', default=ROOT)
    ap = argparse.ArgumentParser(description='Visszavonható sornapló (törlés, beszúrás, módosítás).')
    al = ap.add_subparsers(dest='mod', required=True)

    def mod(nev, fv):
        p = al.add_parser(nev, parents=[kozos])
        p.set_defaults(fv=fv)
        return p

    p = mod('proba', cmd_proba)
    p.add_argument('lista_ut')
    p.add_argument('--naplo')
    p = mod('lista', cmd_lista)
    p.add_argument('nev', choices=('kh', 'hid'))
    p.add_argument('--tokenek')
    p.add_argument('--ki')
    p = mod('tokenek', cmd_tokenek)
    p.add_argument('--ki')
    p = mod('alkalmaz', cmd_alkalmaz)
    p.add_argument('lista_ut')
    p.add_argument('naplo')
    p.add_argument('--lanc', help='a napló lánca (alap: kh -> karoli_kh, hid -> lxx_hid)')
    p.add_argument('--orzo', help='az őrző teszt (alap: %s)' % ORZO)
    p.add_argument('--ir', action='store_true')
    p = mod('ellenoriz', cmd_ellenoriz)
    p.add_argument('naplo')
    p = mod('visszavon', cmd_visszavon)
    p.add_argument('naplo')
    p.add_argument('azon')
    p.add_argument('--indok', required=True)
    p.add_argument('--ir', action='store_true')
    p = mod('ujramer', cmd_ujramer)
    p.add_argument('lista_ut')
    p.add_argument('--tokenek')
    return ap, al


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    ap, al = parancssor()
    if argv and argv[0] not in al.choices and not argv[0].startswith('-'):
        argv.insert(0, 'proba')
    a = ap.parse_args(argv)
    try:
        a.fv(a)
    except (Hiba, OSError, UnicodeDecodeError) as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
