#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szotar_kisero.py -- F241: a szótári beírások kísérőtáblái. A szótárszöveget, a beolvasztót és a naplókat NEM írja.

  terkep     azon_terkep.tsv: a napló melyik `csere` sora melyik listasorból lett (a sorrend dönt; öt mező egyezzen)
  koteg      koteg.tsv: beadott listánként egy sor (a gépi mezőket számolja, a kézieket paraméterből veszi)
  nyitott    nyitott_egyseges.tsv: a láncok nyitott-fájljai egy alakban (a beállítás JSON-ja írja le az alakokat)
  parok      az előforduló `lanc` + `ok` + csoport párok a dontes_terkep.tsv kitöltéséhez (döntésszámot nem tölt ki)
  ellenoriz  kapu: minden `csere` naplósornak pontosan egy térképsora, minden párnak sora a dontes_terkep.tsv-ben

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
NYITOTT_FEJ = ('nyitott_azon', 'lanc', 'szotar', 'tabla', 'kulcs', 'mezo', 'regi', 'javasolt_uj', 'ok_kod', 'ok_szoveg',
               'tanuk', 'forras_fajl', 'forras_sor', 'cella_hash', 'helyezheto')
PAR_FEJ = ('lanc', 'ok', 'csoport', 'darab', 'dontesszam', 'mondat_helye')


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
    """(lánc, alap, a `csere` sorok) a beolvasztási naplóból."""
    _fej, adat, megj = tsv_olvas(ut, ref, gyoker, ('azon', 'lanc', 'fajta', 'ok') + OT_MEZO)
    mezok = dict(x.split('=', 1) for x in (megj[0] if megj else '').split(' | ')[1:] if '=' in x)
    cserek = [r for _n, r in adat if r['fajta'] == 'csere']
    return mezok.get('lanc') or (cserek[0]['lanc'] if cserek else ''), mezok.get('alap', ''), cserek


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


def terkep_epit(listak, csere_sorok, iteletek):
    """listak: [(út, [(sorszám, sor)])]; csere_sorok: a napló `csere` sorai. Sorban halad; eltérésnél Hiba."""
    mind = [(ut, n, r) for ut, adat in listak for n, r in adat]
    for i, ((ut, n, r), naplo) in enumerate(zip(mind, csere_sorok)):
        elter = [m for m in OT_MEZO if r[m] != naplo[m]]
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

    # pár: ugyanaz a KI23.x scope + régi + új, pontosan egy szótár- és egy fordítássor
    parcsop = collections.defaultdict(list)
    for i, (_ut, _n, r) in enumerate(mind):
        if _KOD_RX.match(scope(r)):
            parcsop[(scope(r), r['regi'], r['uj'])].append(i)
    par = {}
    for idx in parcsop.values():
        if len(idx) == 2 and sum('forditasok' in mind[i][2]['tabla'] for i in idx) == 1:
            a, b = idx
            par[a], par[b] = csere_sorok[b]['azon'], csere_sorok[a]['azon']

    # ítélet: a tartalmi kulcs az ítéletfájlban és a listákban is pontosan egyszer áll
    listaszam = []
    for _ut, tipus, _index in iteletek:
        listaszam.append(collections.Counter(_itelet_kulcs_sorbol(tipus, r) for _u, _n, r in mind))

    ki = []
    for i, ((ut, n, r), naplo) in enumerate(zip(mind, csere_sorok)):
        fajlok, azonok = [], []
        for (iut, tipus, index), szam in zip(iteletek, listaszam):
            k = _itelet_kulcs_sorbol(tipus, r)
            if k is not None and len(index.get(k, ())) == 1 and szam[k] == 1:
                fajlok.append(iut)
                azonok.append(index[k][0])
        ki.append({'naplo_azon': naplo['azon'], 'lista_fajl': ut, 'lista_sor': n,
                   'elofordulas': r.get('elofordulas', '') or '-', 'cella_hash': cella_hash_sorbol(r),
                   'csoport_vagy_lista_azon': csoport(r), 'par': par.get(i, '-'),
                   'itelet_fajl': '; '.join(fajlok) or '-', 'itelet_azon': '; '.join(azonok) or '-'})
    return ki


def terkep(a):
    listak = [(ut, tsv_olvas(ut, a.ref, a.gyoker, OT_MEZO)[1]) for ut in a.lista]
    lanc, _alap, cserek = naplo_olvas(a.naplo, a.ref, a.gyoker)
    sorok = terkep_epit(listak, cserek, iteletek_betolt(a.itelet or [], a.ref, a.gyoker))
    tsv_ir(a.ki, TERKEP_FEJ, sorok,
           ['# GENERÁLT: eszkozok/szotar_kisero.py terkep | lanc=%s | naplo=%s | ref=%s' % (lanc, a.naplo, a.ref or '-')])
    print('térkép: %d sor (%d lista); pár: %d; ítélethez kötve: %d; %s'
          % (len(sorok), len(listak), sum(s['par'] != '-' for s in sorok),
             sum(s['itelet_fajl'] != '-' for s in sorok), a.ki))
    return 0


# ---------------------------------------------------------------------------
# koteg
# ---------------------------------------------------------------------------
def _git(gyoker, *args, bemenet=None):
    r = subprocess.run(['git', '-C', gyoker] + list(args), capture_output=True, input=bemenet)
    return r.returncode, r.stdout.decode('utf-8', errors='replace').strip()


def _rel(ut, gyoker):
    if os.path.isabs(ut):
        ut = os.path.relpath(ut, gyoker)
    return ut.replace('\\', '/')


def koteg(a):
    hianyzik = [m for m in KEZI_MEZOK if not (getattr(a, m) or '').strip()]
    if hianyzik:
        raise Hiba('hiányzó kézi mező (ha nincs ilyen, `-` adandó meg kifejezetten): %s'
                   % ', '.join('--' + m.replace('_', '-') for m in hianyzik))
    lanc, alap, cserek = naplo_olvas(a.naplo, a.ref, a.gyoker)
    if not alap:
        raise Hiba('%s: a napló fejlécében nincs `alap=`' % a.naplo)
    if not cserek:
        raise Hiba('%s: nincs `csere` sor' % a.naplo)
    _fej, lista, _m = tsv_olvas(a.lista, a.ref, a.gyoker, OT_MEZO)
    _fej, terkepsorok, _m = tsv_olvas(a.terkep, None, a.gyoker, TERKEP_FEJ)
    sajat = [r for _n, r in terkepsorok if r['lista_fajl'] == a.lista]
    if len(sajat) != len(lista):
        raise Hiba('%s: %d listasor, a térképben ehhez a listához %d sor' % (a.lista, len(lista), len(sajat)))
    ismert = {r['azon'] for r in cserek}
    idegen = [r['naplo_azon'] for r in sajat if r['naplo_azon'] not in ismert]
    if idegen:
        raise Hiba('a térkép azonosítója nincs a naplóban: %s' % idegen[0])

    lrel, nrel = _rel(a.lista, a.gyoker), _rel(a.naplo, a.gyoker)
    if a.ref:
        kod, blob = _git(a.gyoker, 'rev-parse', '%s:%s' % (a.ref, lrel))
    else:
        kod, blob = _git(a.gyoker, 'hash-object', os.path.join(a.gyoker, lrel))
    if kod:
        raise Hiba('a lista blob-hash-e nem számolható: %s' % a.lista)
    elso, utolso = sajat[0]['naplo_azon'], sajat[-1]['naplo_azon']
    kod, ki = _git(a.gyoker, 'log', '--reverse', '--format=%H', '-S%s\t' % elso, a.ref or 'HEAD', '--', nrel)
    if kod or not ki:
        raise Hiba('nincs beíró commit: a(z) %s azonosító a naplóban még nincs commitolva' % elso)
    beiro = ki.split('\n')[0]
    kod, beirt = _git(a.gyoker, 'rev-parse', '%s:%s' % (beiro, lrel))
    if kod or beirt != blob:
        raise Hiba('a beadott lista pontos változata nincs a beíró commitban (%s): %s' % (beiro[:12], lrel))

    sor = {'lanc': lanc, 'lista_fajl': a.lista, 'lista_blob_sha': blob, 'sorok': len(lista), 'alap_commit': alap,
           'beiro_commit': beiro, 'naplo_azon_elso': elso, 'naplo_azon_utolso': utolso}
    for m in KEZI_MEZOK:
        sor[m] = getattr(a, m).strip()
    meglevo = []
    if os.path.exists(a.ki):
        fej, adat, _m = tsv_olvas(a.ki, None, a.gyoker)
        if tuple(fej) != KOTEG_FEJ:
            raise Hiba('%s: a meglévő fejléc eltér' % a.ki)
        meglevo = [r for _n, r in adat]
        if any(r['lanc'] == lanc and r['lista_fajl'] == a.lista for r in meglevo):
            raise Hiba('%s: ennek a listának már van sora: %s' % (a.ki, a.lista))
    tsv_ir(a.ki, KOTEG_FEJ, meglevo + [sor])
    print('köteg: %s | %s | %d sor | beíró %s' % (lanc, a.lista, len(lista), beiro[:12]))
    return 0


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
_BDB_KULCS = {'tabla': 'adat/bdb_szakaszok.tsv', 'kulcs': 'strong={strong}|sorszam={sorszam}', 'mezo': 'szoveg'}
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
                  'mezok': ['tabla', 'kulcs', 'mezo', 'tanuk', 'cella_hash']}],
     'mezok': {'tabla': '{tabla}', 'kulcs': '{kulcs}', 'mezo': '{mezo}', 'regi': '{regi}', 'javasolt_uj': '{uj}',
               'ok_kod': '{osztaly}', 'ok_szoveg': '{ok}', 'tanuk': '{tanuk}', 'cella_hash': '{cella_hash}'}},
    {'fajl': _NAPLOK + 'bdb_igehely/nyitott.tsv', 'lanc': 'bdb_igehely', 'szotar': 'BDB',
     'mezok': dict(_BDB_KULCS, regi='{regi}', javasolt_uj='{uj}', ok_kod='{csoport}', ok_szoveg='{ok}',
                   tanuk='{tanuk}')},
    {'fajl': _NAPLOK + 'bdb_igehely/csere/kimaradt.tsv', 'lanc': 'bdb_igehely', 'szotar': 'BDB',
     'mezok': dict(_BDB_KULCS, regi='{regi}', javasolt_uj='{uj}', ok_kod='{csoport}', ok_szoveg='{ok}')},
    {'fajl': _NAPLOK + 'bdb_jel/csere/ki23_7_nyitva.tsv', 'lanc': 'bdb_jel', 'szotar': 'BDB',
     'mezok': {'tabla': 'adat/bdb_szakaszok.tsv', 'kulcs': 'strong={strong}|sorszam={szakasz}', 'mezo': 'szoveg',
               'ok_szoveg': '{mi} | {ok}'}},
    {'fajl': _NAPLOK + 'bdb_jel/atvaltas_nyitott.tsv', 'lanc': 'bdb_jel', 'szotar': 'BDB',     # sorszam: a hivatkozásé
     'kapcsol': [{'fajl': 'adat/bdb_vers_jelentes.tsv', 'kulcs': {'strong': '{strong}', 'sorszam': '{sorszam}'},
                  'mezok': ['szakasz_sorszam']}],
     'mezok': dict(_BDB_KULCS, kulcs='strong={strong}|sorszam={szakasz_sorszam}', regi='{nyers}', ok_kod='{vers_feloldas}',
                   ok_szoveg='MT {mt_vers} | Károli {karoli_vers}')},
    {'fajl': _NAPLOK + 'bdb_jel/jel_nyitott.tsv', 'lanc': 'bdb_jel', 'szotar': 'BDB',
     'mezok': {'tabla': '{tabla}', 'kulcs': '{kulcs}', 'mezo': '{mezo}', 'regi': '{regi}', 'javasolt_uj': '{uj}',
               'ok_kod': '{csoport}', 'ok_szoveg': '{csoport}', 'tanuk': '{tanu}', 'cella_hash': '{cella_hash}'}},
]


class Tablak:
    """Céltáblák cellakeresése kulcs szerint; a táblát egyszer olvassa be."""

    def __init__(self, gyoker):
        self.gyoker, self.tar, self.index = gyoker, {}, {}

    def cella(self, ref, tabla, kulcs, mezo):
        """A cella szövege, ha a kulcs pontosan egy sorra illik; különben None."""
        k = kulcs_bont(kulcs)
        if not k:
            return None
        if (ref, tabla) not in self.tar:
            try:
                self.tar[(ref, tabla)] = tsv_olvas(tabla, ref, self.gyoker)
            except Hiba:
                self.tar[(ref, tabla)] = None
        t = self.tar[(ref, tabla)]
        if t is None or mezo not in t[0] or any(o not in t[0] for o in k):
            return None
        oszlopok = tuple(sorted(k))
        index = self.index.get((ref, tabla, oszlopok))
        if index is None:
            index = collections.defaultdict(list)
            for _n, r in t[1]:
                index[tuple(r[o] for o in oszlopok)].append(r)
            self.index[(ref, tabla, oszlopok)] = index
        talalat = index.get(tuple(k[o] for o in oszlopok), [])
        return talalat[0][mezo] if len(talalat) == 1 else None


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
        for m in ('tabla', 'kulcs', 'mezo', 'regi', 'javasolt_uj', 'ok_kod', 'ok_szoveg', 'tanuk', 'cella_hash'):
            u[m] = _sablon(b['mezok'][m], teljes, hely) if m in b['mezok'] else '-'
            u[m] = u[m] or '-'
        u.update(nyitott_azon='%s:%s:%d' % (b['lanc'], os.path.splitext(os.path.basename(fajl))[0], n),
                 lanc=b['lanc'], szotar=b['szotar'], forras_fajl=fajl, forras_sor=n, helyezheto='nem')
        if '-' not in (u['tabla'], u['kulcs'], u['mezo'], u['regi']):
            szoveg = tablak.cella(b.get('tabla_ref', ref), u['tabla'], u['kulcs'], u['mezo'])
            if szoveg is not None and u['regi'] in szoveg:
                u['helyezheto'] = 'igen'
                u['cella_hash'] = hashlib.sha1(szoveg.encode('utf-8')).hexdigest()
        ki.append(u)
    if len(ki) + kiszurt != beolvasott:
        raise Hiba('%s: elveszett sor: beolvasott %d, kimenet %d, kiszűrt %d' % (fajl, beolvasott, len(ki), kiszurt))
    return ki, beolvasott, kiszurt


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
        print('%s: beolvasott %d | kiszűrt %d | kimenet %d | helyezhető %d'
              % (b['fajl'], be, kiszurt, len(sorok), sum(s['helyezheto'] == 'igen' for s in sorok)))
    azonok = collections.Counter(s['nyitott_azon'] for s in mind)
    if any(v > 1 for v in azonok.values()):
        raise Hiba('ismétlődő nyitott_azon: %s' % azonok.most_common(1)[0][0])
    tsv_ir(a.ki, NYITOTT_FEJ, mind, ['# GENERÁLT: eszkozok/szotar_kisero.py nyitott | beallitas=%s | ref-lanc=%s'
                                       % (a.beallitas or 'beépített', ' '.join(a.ref_lanc or []) or '-')])
    print('összesen: %d sor, helyezhető %d; %s' % (len(mind), sum(s['helyezheto'] == 'igen' for s in mind), a.ki))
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


def ellenoriz_adat(naplok, terkepsorok, dontesek):
    """naplok: [(lánc, csere sorok)]. Visszaad: (térkép nélküli, többszörös, idegen azonosítók, hiányzó párok)."""
    terkep_db = collections.Counter(r['naplo_azon'] for r in terkepsorok)
    csop = {r['naplo_azon']: r['csoport_vagy_lista_azon'] for r in terkepsorok}
    naplo_azonok = [r['azon'] for _l, cserek in naplok for r in cserek]
    nelkul = [x for x in naplo_azonok if terkep_db[x] == 0]
    tobb = sorted({x for x in naplo_azonok if terkep_db[x] > 1}
                  | {x for x, v in collections.Counter(naplo_azonok).items() if v > 1})
    ismert = set(naplo_azonok)
    idegen = sorted(x for x in terkep_db if x not in ismert)
    van = {(d['lanc'], d['ok'], d['csoport']) for d in dontesek
           if any(d[m].strip() not in ('', '-') for m in ('dontesszam', 'mondat_helye'))}
    hiany = collections.Counter()
    for lanc, cserek in naplok:
        for r in cserek:
            if r['azon'] not in csop:
                continue
            kulcs = (lanc, r['ok'], csop[r['azon']])
            if kulcs not in van:
                hiany[kulcs] += 1
    return nelkul, tobb, idegen, hiany


def ellenoriz(a):
    naplok = []
    for ut in a.naplo:
        lanc, _alap, cserek = naplo_olvas(ut, a.ref, a.gyoker)
        naplok.append((lanc, cserek))
    terkepsorok = []
    for ut in a.terkep:
        terkepsorok += [r for _n, r in tsv_olvas(ut, None, a.gyoker, TERKEP_FEJ)[1]]
    dontesek = [r for _n, r in tsv_olvas(a.dontes, None, a.gyoker,
                                          ('lanc', 'ok', 'csoport', 'dontesszam', 'mondat_helye'))[1]]
    nelkul, tobb, idegen, hiany = ellenoriz_adat(naplok, terkepsorok, dontesek)
    for cim, lista in (('térképsor nélküli csere-sor', nelkul), ('többszörös azonosító', tobb),
                       ('a naplóban nem álló térképsor', idegen)):
        if lista:
            print('HIBA: %d %s: %s' % (len(lista), cim, ', '.join(lista[:10])))
    if hiany:
        print('HIBA: %d pár döntéssor nélkül (lánc | ok | csoport | sorok):' % len(hiany))
        for (lanc, ok, cs), db in sorted(hiany.items()):
            print('  %s | %s | %s | %d' % (lanc, ok, cs, db))
    if a.ki:
        tsv_ir(a.ki, PAR_FEJ, parok_sorok(hiany))
    if nelkul or tobb or idegen or hiany:
        return 1
    print('rendben: %d csere-sor, mindnek egy térképsora és döntéssora' % sum(len(c) for _l, c in naplok))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description='A szótári beírások kísérőtáblái (F241).')
    p.add_argument('--gyoker', default=GYOKER, help='a repó gyökere (alap: a szkripté)')
    al = p.add_subparsers(dest='parancs', required=True)
    s = al.add_parser('terkep')
    s.add_argument('--lista', action='append', required=True, help='beadott lista, a beadás sorrendjében ismételhető')
    s.add_argument('--naplo', required=True)
    s.add_argument('--itelet', action='append', help='vak vagy kézi ítéletfájl (ismételhető)')
    s.add_argument('--ref')
    s.add_argument('--ki', required=True)
    s = al.add_parser('koteg')
    for x in ('--lista', '--naplo', '--terkep', '--ki'):
        s.add_argument(x, required=True)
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
        return {'terkep': terkep, 'koteg': koteg, 'nyitott': nyitott, 'parok': parok, 'ellenoriz': ellenoriz}[a.parancs](a)
    except (Hiba, ValueError, KeyError, OSError) as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
