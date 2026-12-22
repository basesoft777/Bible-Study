#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szamlalo_pontossag.py -- F241-K54: a számláló-pontossági kapu (E51).

Egy okszámláló (`adat/hibaokok.tsv`, `szamlalo`) 0-s vagy kis találatszáma nem bizonyítja, hogy jól számol. A mérés a
`szamlalo-ellenor` agent TSV-je (`naplok/` alatt), fejléce: `lap sor csoport itelet reteg bizonyitek`. Két mód egy
fájlban (a NEM ELDÖNTHETŐ és a NEM IGAZOLT egyik hányadosba sem számít):
  * pontosság (a számláló találatai): `itelet` ∈ {VALÓDI, ÁLPOZITÍV, NEM ELDÖNTHETŐ};
    pontossag = VALÓDI / (VALÓDI + ÁLPOZITÍV);
  * teljesség (az ok ismert forráshelyei, ÁLNEGATÍV mód): `itelet` ∈ {MEGTALÁLT, ÁLNEGATÍV, NEM IGAZOLT};
    teljesseg = MEGTALÁLT / (MEGTALÁLT + ÁLNEGATÍV).
A pontossági sorok száma (VALÓDI + ÁLPOZITÍV + NEM ELDÖNTHETŐ) a számláló találatszáma, azaz `utana + nyitott` (a
`nyitott` a számláló „<ok> nyitott: n” sora szerinti, név szerint nyitott darab: a hiba 0, de a maradék nyitott; a D22
szerinti lezárás), mintavételnél a `meres` mező `n=` értéke. Kizárt sor: amelynek `bizonyitek` mezője
`[BEFAGYASZTOTT]` előtaggal kezdődik (a befagyasztott lap a régi kiadás, nem a mai generátor kimenete; az orkesztrátor, 2026-12-14): ítélettől függetlenül egyik hányadosba és az n-be sem
számít (`kizart` darab); a lapjának (az első `[A-Z][A-Z0-9]*-\\d{3}` azonosító) szerepelnie kell az
`adat/lap_befagyasztas.tsv` `id` oszlopában, különben az állapot-kapu HIBA.

A mérés és az ok kapcsa az `adat/szamlalo_meresek.tsv` (SEMA 2.101): `ok_id meres pontossag teljesseg nyitott elfogadva elfogadva_teljesseg proveniencia`;
a `hibaokok.tsv` sémája nem változik. A kapu két részből áll:
  (A) állapot-kapu: a fej-állapot MINDEN `hibaokok.tsv`-sorára: a `utana` egész; nyitott ok nem 0-s számlálóval nem
      lehet 0 (K54 kapu-döntés 2) -- kivéve, ha a számláló név szerint nyitottat ír (`nyitott` > 0: JELZÉS, következetes,
      D22); kész ok nem lehet >0, és `nyitott` > 0-val FIGYELMEZTETÉS; van mérés-sor, a `nyitott` nemnegatív egész, a mérő
      TSV olvasható, a pontossági sorok száma = a találatszám (`n=`, különben `utana + nyitott`; az `n` nem nagyobb
      ennél), a tárolt hányadosok = az újraszámoltak;
      a pontosság a küszöb alatt HIBA, ha n ≥ `min_n` (kisebb mintán FIGYELMEZTETÉS); `kesz` oknál az ÁLNEGATÍV hely
      HIBA, a 0/0 teljesség nem értelmezett (JELZÉS, K54 kapu-döntés 1); nem `kesz` oknál a teljesség a küszöb alatt
      HIBA, ha k ≥ `min_n`; a `szamlalo_meresek.tsv` sorai: fejléc, egyedi és létező `ok_id`, proveniencia;
  (B) diff-kapu (base..head): a hatályos ok (új sor, változott `szamlalo`, `kesz`-re váltó `allapot`) mérő TSV-je
      szerepel a diffben (friss mérés).
A küszöb (pontosság és teljesség ≥ 0,8, n ≥ 10) szerkesztői döntés: a szerkesztő, 2026-12-13: „Igen, mehet így” (F241-K54).
Elfogadott pontosság (az orkesztrátor döntése, a szerkesztő 2026-12-14-i szava alapján): az `elfogadva` mező `-` (nincs
elfogadás) vagy nem üres szöveg, amely a döntést nevezi meg; ha nem `-`, a küszöb alatti pontosság (n ≥ `min_n`) nem HIBA,
hanem JELZÉS. Csak a pontossági küszöbre hat: a nyitott+0, a kész ok ÁLNEGATÍV-ja, az elavult mérés és a teljesség
szabálya változatlan. Küszöb feletti (vagy nem értelmezhető) pontosságnál az elfogadás felesleges (FIGYELMEZTETÉS).
Elfogadott teljesség (a kapitány, F241 D41, 2026-12-20; DT-F241kielf): az `elfogadva_teljesseg` mező `-` vagy
`elfogadott teljesség <X.XX> (…)`, a zárójelben döntéshivatkozással ÉS `lejárat: N<szám>` résszel; mindig lejárattal. HIBA,
ha az alak rossz, nincs döntéshivatkozás, nincs lejárat, az érték nem egyezik a mérésből újraszámolt teljességgel, vagy a
lejárat lejárt. A lejárat két alakú (mindkét elfogadás-mezőre közös, `lejarat_lejart`): `lejárat: <szál>/<lépés>` (pl.
`241/KU6`): lejárt, ha az `adat/terv_lepesek.tsv` (szal, lepes) sorának `allapot`-a `kesz` vagy `elvetve`, vagy a sor nincs;
`lejárat: N<szám>`: lejárt, ha az `N<szám>` tétel nem nyitott: a `NYITOTT_FELADATOK.md` „## Lezárva” szakasz előtt
nincs olyan listaelem, amely `**N<szám>` jelöléssel kezdődik (`- **N320** — …`), vagy az (bármelyik) `~~`-jel kezdetű vagy az
első sorában „lezárva”, „lezárt” vagy „elvetve” áll (a legszigorúbb értelmezés: a hiányzó tétel és a hiányzó fájl is lejárt).
Ha rendben van, a küszöb alatti teljesség (k ≥ `min_n`, nem `kesz` ok) nem HIBA, hanem JELZÉS; hatástalan (küszöb feletti)
elfogadásnál FIGYELMEZTETÉS. Csak a teljességi küszöbre hat: a kész ok ÁLNEGATÍV-ja, a pontosság, a nyitott+0 és az elavult
mérés szabálya változatlan.
A pontosság elfogadása (`elfogadva`) is kaphat lejáratot (DT-F241kielf): ha van és lejárt, HIBA; ha nincs, az állapot-kapu (A)
FIGYELMEZTETÉST ad (a régi sorok miatt), a diff-kapu (B) viszont HIBÁT, ha egy új vagy megváltozott `elfogadva` nem nevez lejáratot.
A mód az `adat/kapu_modok.tsv` `szamlalo_pontossag` sora: `figyelmeztet` esetén minden HIBA FIGYELMEZTETÉSre
fokozódik le (`[figyelmeztető mód: HIBA lenne]` előtaggal, kilépési kód 0), `bukik` esetén bukik; hiányzó sor: `bukik`.

A `--futtat` (lassú, okonként perc): lefuttatja a `hibaokok.tsv` `szamlalo` parancsát, és a mért értéket a tárolt `utana`-val
és `nyitott`-tal veti össze. NEM fut a CI-ben és nem a push_elott-ban.

Használat:
    python eszkozok/szamlalo_pontossag.py --meres naplok/<f>.tsv [--csoport <ok_id>]   # a mérés újraszámolása
    python eszkozok/szamlalo_pontossag.py --meres naplok/<f>.tsv --sor <ok_id>         # `pontossag<TAB>teljesseg` a táblába
    python eszkozok/szamlalo_pontossag.py --allapot [--ref <ref>]                      # csak (A), a munkafán vagy a ref-en
    python eszkozok/szamlalo_pontossag.py --alap <ref> [--fej HEAD]                    # (A)+(B)
    python eszkozok/szamlalo_pontossag.py --futtat [--ok <ok_id>]                      # a számlálók élő futtatása (lassú)
Kilépési kód: 0 rendben (figyelmeztető módban is), 1 HIBA (csak bukó módban; `--futtat`: eltérés), 2 használati vagy olvasási hiba.
"""
import argparse
import os
import re
import shlex
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HIBAOKOK = 'adat/hibaokok.tsv'
MERESEK = 'adat/szamlalo_meresek.tsv'
KAPU_MODOK = 'adat/kapu_modok.tsv'
BEFAGYASZTAS = 'adat/lap_befagyasztas.tsv'
TERV_LEPESEK = 'adat/terv_lepesek.tsv'
NYITOTT_FELADATOK = 'NYITOTT_FELADATOK.md'
BEFAGYASZTOTT_ELOTAG = '[BEFAGYASZTOTT]'
KAPCSOLO = 'szamlalo_pontossag'
MERES_OSZLOPOK = ('lap', 'sor', 'csoport', 'itelet', 'reteg', 'bizonyitek')
MERESEK_OSZLOPOK = ('ok_id', 'meres', 'pontossag', 'teljesseg', 'nyitott', 'elfogadva', 'elfogadva_teljesseg',
                    'proveniencia')
REGI_MERESEK_OSZLOPOK = tuple(o for o in MERESEK_OSZLOPOK if o != 'elfogadva_teljesseg')   # a bevezetés előtti 7 oszlopos séma
KAPU_MODOK_OSZLOPOK = ('kapcsolo', 'mod', 'meddig', 'szerkeszto_szava', 'datum')
VALODI, ALPOZITIV, NEM_ELDONTHETO = 'VALÓDI', 'ÁLPOZITÍV', 'NEM ELDÖNTHETŐ'
MEGTALALT, ALNEGATIV, NEM_IGAZOLT = 'MEGTALÁLT', 'ÁLNEGATÍV', 'NEM IGAZOLT'
PONTOSSAGI = (VALODI, ALPOZITIV, NEM_ELDONTHETO)
# a teljességi mód saját „nem dönthető” ítélete (az ismert hely ma nem igazolható): egyik hányadosba sem számít, és a
# pontossági sorok száma (n) sem nő tőle
ITELETEK = PONTOSSAGI + (MEGTALALT, ALNEGATIV, NEM_IGAZOLT)
KESZ, NYITOTT = 'kesz', 'nyitott'
NINCS = '-'
KUSZOB = 0.8        # a szerkesztő, 2026-12-13: „Igen, mehet így” (F241-K54)
MIN_N = 10          # alatta a küszöb nem alkalmazható („kis minta”)
HIBA, FIGYELMEZTETES, JELZES = 'HIBA', 'FIGYELMEZTETES', 'JELZES'   # a kapukeret szintnevei (ellenorzes/kozos.py Talalat)
MOD_FIGYELMEZTET, MOD_BUKIK = 'figyelmeztet', 'bukik'
LEFOKOZ_ELOTAG = '[figyelmeztető mód: HIBA lenne] '
_MERES_RX = re.compile(r'^(?P<ut>naplok/\S+\.tsv)(?:\s+n=(?P<n>\d+))?$')
_LAP_ID_RX = re.compile(r'[A-Z][A-Z0-9]*-\d{3}')
_NYITOTT_SOR_RX = re.compile(r'^\S+ nyitott: (\d+)\s*$')
_PROVENIENCIA_RX = re.compile(r'^(manual|scope=.+ \| forras=.+ \| ts=.+)$')
_ELFOGADVA_RX = re.compile(r'^elfogadott pontosság (\d\.\d\d)\b')
_DONTES_RX = re.compile(r'\bDT(?:\d+|-F\d+[a-z]*)\b')
_ELFOGADVA_TELJ_RX = re.compile(r'^elfogadott teljesség (\d\.\d\d)\b')
_LEJARAT_RX = re.compile(r'\blejárat:\s*(N\d+|\d+/[\w-]+)')   # F241-KU6-KIS-ap: a kötőjeles lépés is (241/KU6-b)
_LEZARVA_SZAKASZ_RX = re.compile(r'^##\s+Lezárva\b')
_LEZART_JEL_RX = re.compile(r'lezárva|lezárt|elvetve', re.IGNORECASE)


class MeresHiba(Exception):
    """A mérő TSV vagy a kapcsolótábla nem olvasható (hiányzó fájl, rossz fejléc, ismeretlen ítélet vagy mód)."""


# --- a mérő TSV ---------------------------------------------------------------------------------------------------

def _sorok(szoveg):
    return [s for s in szoveg.replace('\r\n', '\n').split('\n') if s and not s.startswith('#')]


def meres_sorai(szoveg, nev='mérés'):
    """A mérő TSV sorai szótárként (`split('\\t')`); rossz fejléc, ismeretlen ítélet vagy rövid sor MeresHiba."""
    sorok = _sorok(szoveg)
    if not sorok:
        raise MeresHiba('%s: nincs fejlécsor' % nev)
    fej = tuple(sorok[0].split('\t'))
    if fej != MERES_OSZLOPOK:
        raise MeresHiba('%s: a fejléc eltér a várttól (%s): %r' % (nev, '\t'.join(MERES_OSZLOPOK), fej))
    ki = []
    for i, sor in enumerate(sorok[1:], 2):
        mezok = sor.split('\t')
        if len(mezok) != len(MERES_OSZLOPOK):
            raise MeresHiba('%s, %d. sor: %d mező a %d helyett' % (nev, i, len(mezok), len(MERES_OSZLOPOK)))
        r = dict(zip(MERES_OSZLOPOK, mezok))
        if r['itelet'] not in ITELETEK:
            raise MeresHiba('%s, %d. sor: ismeretlen ítélet: %r' % (nev, i, r['itelet']))
        ki.append(r)
    return ki


def meres_beolvas(utvonal):
    if not os.path.isfile(utvonal):
        raise MeresHiba('hiányzik a mérő TSV: %s' % utvonal)
    with open(utvonal, 'rb') as f:
        return meres_sorai(f.read().decode('utf-8'), utvonal)


def _hanyados(szamlalo, nevezo):
    return None if nevezo == 0 else szamlalo / nevezo


def befagyasztott(r):
    """A mérő sor kizárt-e: a `bizonyitek` mezője `[BEFAGYASZTOTT]` előtaggal kezdődik."""
    return r['bizonyitek'].startswith(BEFAGYASZTOTT_ELOTAG)


def lap_azonosito(r):
    """A sor `lap` mezőjének első `[A-Z][A-Z0-9]*-\\d{3}` azonosítója, vagy None."""
    m = _LAP_ID_RX.search(r['lap'])
    return m.group(0) if m else None


def szamol(sorok, csoport=None):
    """A mérés számai: {VALÓDI, ÁLPOZITÍV, NEM ELDÖNTHETŐ, MEGTALÁLT, ÁLNEGATÍV: db, 'n': a pontossági sorok száma,
    'k': MEGTALÁLT + ÁLNEGATÍV, 'kizart': a `[BEFAGYASZTOTT]` sorok száma (egyik számba sem számítanak), 'pontossag',
    'teljesseg': hányados vagy None (a nevező 0)}. `csoport`-tal csak az adott csoport sorai."""
    db = {i: 0 for i in ITELETEK}
    db['kizart'] = 0
    for r in sorok:
        if csoport is None or r['csoport'] == csoport:
            if befagyasztott(r):
                db['kizart'] += 1
                continue
            db[r['itelet']] += 1
    db['n'] = sum(db[i] for i in PONTOSSAGI)
    db['k'] = db[MEGTALALT] + db[ALNEGATIV]
    db['pontossag'] = _hanyados(db[VALODI], db[VALODI] + db[ALPOZITIV])
    db['teljesseg'] = _hanyados(db[MEGTALALT], db[MEGTALALT] + db[ALNEGATIV])
    return db


def okhoz_sorok(ok_id, meres_sorok):
    """Az okhoz tartozó mérés-sorok: több okot fedő mérésnél csak az ok saját csoportja számít, módonként (pontossági és
    teljességi sorok) külön eldöntve: ha egy mód sorai közül egy sem az ok_id csoportjában áll (pl. alcsoport-névvel), az a
    mód egészére szól."""
    pont = [r for r in meres_sorok if r['itelet'] in PONTOSSAGI]
    telj = [r for r in meres_sorok if r['itelet'] not in PONTOSSAGI]
    # a csoport-döntésben a befagyasztott sor is számít: ha az ok saját csoportja csupa befagyasztott sor, nincs visszaesés
    return [r for resz in (pont, telj)
            for r in ([x for x in resz if x['csoport'] == ok_id]
                      if any(x['csoport'] == ok_id for x in resz) else resz)]


def formaz(ertek):
    """A mező alakja: két tizedes (`0.93`), a nem értelmezhető hányados `-`."""
    return NINCS if ertek is None else '%.2f' % ertek


def meres_mezo(szoveg):
    """A `meres` mező: (útvonal, n vagy None); rossz alak ValueError."""
    m = _MERES_RX.match(szoveg.strip())
    if not m:
        raise ValueError('a `meres` mező alakja `naplok/<fájl>.tsv [n=<minta>]`, nem %r' % szoveg)
    return m.group('ut'), (int(m.group('n')) if m.group('n') else None)


def _egyezik(mezo, szamolt):
    if szamolt is None:
        return mezo == NINCS
    try:
        return abs(float(mezo) - round(szamolt, 2)) < 0.0051
    except ValueError:
        return False


# --- fájlolvasás: munkafa vagy git ref ----------------------------------------------------------------------------

def git(root, *args):
    p = subprocess.run(['git', '-C', root] + list(args), capture_output=True)
    if p.returncode != 0:
        raise RuntimeError('git %s: %s' % (' '.join(args), p.stderr.decode('utf-8', 'replace').strip()))
    return p.stdout.decode('utf-8')


def fajl_refnel(root, ref, ut):
    """A fájl szövege a ref-nél; None, ha ott nincs."""
    p = subprocess.run(['git', '-C', root, 'show', '%s:%s' % (ref, ut)], capture_output=True)
    return p.stdout.decode('utf-8') if p.returncode == 0 else None


def olvas(root, ref, ut):
    """A fájl szövege: `ref` nélkül a munkafáról, különben `git show ref:ut`; None, ha nincs."""
    if ref is None:
        teljes = os.path.join(root, *ut.split('/'))
        if not os.path.isfile(teljes):
            return None
        with open(teljes, 'rb') as f:
            return f.read().decode('utf-8')
    return fajl_refnel(root, ref, ut)


def tabla_sorokkal(szoveg):
    """(fejléc-tuple vagy None, [(sorszám a fájlban, [mezők])]): a `#` és az üres sorok kimaradnak, a sorszám a fájlé."""
    fej, ki = None, []
    for i, s in enumerate(szoveg.replace('\r\n', '\n').split('\n'), 1):
        if not s or s.startswith('#'):
            continue
        mezok = s.split('\t')
        if fej is None:
            fej = tuple(mezok)
        else:
            ki.append((i, mezok))
    return fej, ki


def ok_tabla(szoveg):
    """(fejléc, {ok_id: sor}) a `hibaokok.tsv` szövegéből (a sorban `_sor` a fájlbeli sorszám); None szövegre (None, {})."""
    if szoveg is None:
        return None, {}
    fej, sorok = tabla_sorokkal(szoveg)
    if fej is None:
        return None, {}
    ki = {}
    for n, mezok in sorok:
        mezok = mezok + [''] * (len(fej) - len(mezok))
        r = dict(zip(fej, mezok))
        r['_sor'] = n
        ki[r.get('ok_id', '')] = r
    return fej, ki


# --- a kapu módja --------------------------------------------------------------------------------------------------

def kapu_mod(root=None, ref=None):
    """A kapu módja az `adat/kapu_modok.tsv` `szamlalo_pontossag` sora szerint: `figyelmeztet` vagy `bukik`.
    Hiányzó tábla vagy sor: `bukik`. Ismeretlen mód, rossz fejléc vagy kétszer álló kapcsoló MeresHiba."""
    szoveg = olvas(root or ROOT, ref, KAPU_MODOK)
    if szoveg is None:
        return MOD_BUKIK
    fej, sorok = tabla_sorokkal(szoveg)
    if fej is None:
        return MOD_BUKIK
    if fej != KAPU_MODOK_OSZLOPOK:
        raise MeresHiba('%s: a fejléc eltér a várttól: %r' % (KAPU_MODOK, fej))
    talalt = [m for _n, m in sorok if m and m[0] == KAPCSOLO]
    if not talalt:
        return MOD_BUKIK
    if len(talalt) > 1:
        raise MeresHiba('%s: a kapcsoló kétszer áll (%s)' % (KAPU_MODOK, KAPCSOLO))
    mod = talalt[0][1] if len(talalt[0]) > 1 else ''
    if mod not in (MOD_FIGYELMEZTET, MOD_BUKIK):
        raise MeresHiba('%s: ismeretlen mód (%s: %r)' % (KAPU_MODOK, KAPCSOLO, mod))
    return mod


def lefokoz(talalatok, mod):
    """Figyelmeztető módban minden HIBA FIGYELMEZTETESre fokozódik le, `[figyelmeztető mód: HIBA lenne] ` előtaggal.
    A találat 4-es (szint, fájl, sor, üzenet) vagy 5-ös (…, ok_id, üzenet) is lehet; a szint az első, az üzenet az utolsó."""
    if mod != MOD_FIGYELMEZTET:
        return list(talalatok)
    ki = []
    for t in talalatok:
        if t[0] == HIBA:
            t = (FIGYELMEZTETES,) + tuple(t[1:-1]) + (LEFOKOZ_ELOTAG + t[-1],)
        ki.append(t)
    return ki


# --- (A) állapot-kapu ----------------------------------------------------------------------------------------------

def _int(szoveg):
    try:
        return int(szoveg)
    except (TypeError, ValueError):
        return None


def nyitott_ertek(r):
    """A mérés-sor `nyitott` mezője egészként; a rossz alakot a `meresek_tabla` jelzi, itt 0. A `-` (a nyitott a mért
    értékben) is 0: a találatszám ekkor `utana`."""
    return int(r['nyitott']) if re.fullmatch(r'\d+', r.get('nyitott', '')) else 0


def nyitott_a_mertekben(r):
    """A mérés-sor `nyitott` mezője `-`: a számláló mért értéke (`utana`) már tartalmazza a név szerint nyitottat."""
    return r.get('nyitott', '') == NINCS


def elfogadas_rovid(szoveg, hossz=90):
    """Az `elfogadva` szöveg rövidítve (a jelzésbe)."""
    return szoveg if len(szoveg) <= hossz else szoveg[:hossz - 1].rstrip() + '…'


def n_tetel_nyitott(szoveg, azon):
    """Nyitott-e az `N<szám>` tétel a `NYITOTT_FELADATOK.md` szövegében (None: a fájl hiányzik: nem nyitott). Nyitott, ha a
    „## Lezárva” szakasz előtt van `<jel> **<azon>` kezdetű listaelem, és egyik ilyen sem lezárt: nem `~~`-vel kezdődik, és
    az első sorában nincs „lezárva” / „lezárt” / „elvetve”. A legszigorúbb értelmezés: hiányzó tétel = nem nyitott."""
    if szoveg is None:
        return False
    rx = re.compile(r'^\s*[-*]\s+(~~)?\*\*%s\b' % re.escape(azon))
    talalt = []
    for sor in szoveg.replace('\r\n', '\n').split('\n'):
        if _LEZARVA_SZAKASZ_RX.match(sor):
            break
        m = rx.match(sor)
        if m:
            talalt.append(not m.group(1) and not _LEZART_JEL_RX.search(sor))
    return bool(talalt) and all(talalt)


def lepes_lejart(terv_szoveg, szal, lepes):
    """Lejárt-e a `<szál>/<lépés>` lejárat: az `adat/terv_lepesek.tsv` (szal, lepes) sorának `allapot`-a `kesz` vagy `elvetve`,
    vagy a sor (vagy a tábla) nincs."""
    if terv_szoveg is None:
        return True
    fej, sorok = tabla_sorokkal(terv_szoveg)
    if not fej or not {'szal', 'lepes', 'allapot'} <= set(fej):
        return True
    for _n, mezok in sorok:
        r = dict(zip(fej, mezok + [''] * (len(fej) - len(mezok))))
        if r['szal'] == szal and r['lepes'] == lepes:
            return r['allapot'] in ('kesz', 'elvetve')
    return True


def lejarat_lejart(azon, nyitott_szoveg, terv_szoveg):
    """A lejárat (`N<szám>` vagy `<szál>/<lépés>`) lejárt-e; a két szöveg a `NYITOTT_FELADATOK.md` és az `adat/terv_lepesek.tsv`."""
    if '/' in azon:
        szal, lepes = azon.split('/', 1)
        return lepes_lejart(terv_szoveg, szal, lepes)
    return not n_tetel_nyitott(nyitott_szoveg, azon)


def meresek_tabla(szoveg, regi_seme=False):
    """(hibák, {ok_id: (sorszám, sor)}) a `szamlalo_meresek.tsv` szövegéből; hibák: [(szint, sor, ok_id, üzenet)].
    Rossz fejléc esetén a sorokat nem értelmezi (üres szótár, `None` jelzi a fejléchibát a hívónak). `regi_seme=True` (a
    diff-kapu base-e): a 7 oszlopos, `elfogadva_teljesseg` nélküli séma is olvasható; a sorokban a kulcs hiányzik."""
    hibak, sorok = [], {}
    fej, rows = tabla_sorokkal(szoveg)
    if fej is None:
        return [(HIBA, 1, '-', 'nincs fejlécsor')], None
    oszlopok = MERESEK_OSZLOPOK
    if regi_seme and fej == REGI_MERESEK_OSZLOPOK:
        oszlopok = REGI_MERESEK_OSZLOPOK
    if fej != oszlopok:
        return [(HIBA, 1, '-', 'a fejléc eltér a várttól (%s): %r' % ('\t'.join(MERESEK_OSZLOPOK), fej))], None
    for n, mezok in rows:
        if len(mezok) != len(oszlopok):
            hibak.append((HIBA, n, '-', '%d mező a %d helyett' % (len(mezok), len(oszlopok))))
            continue
        r = dict(zip(oszlopok, mezok))
        ok = r['ok_id']
        if ok in sorok:
            hibak.append((HIBA, n, ok, '%s: az ok kétszer áll (a %d. sor már mérte)' % (ok, sorok[ok][0])))
            continue
        if not re.fullmatch(r'\d+', r['nyitott']) and r['nyitott'] != NINCS:
            hibak.append((HIBA, n, ok, '%s: a `nyitott` nem nemnegatív egész és nem `-` (%r)' % (ok, r['nyitott'])))
        if not r['elfogadva'].strip():
            hibak.append((HIBA, n, ok, '%s: az `elfogadva` mező üres (`-` a nincs elfogadás, különben a döntést megnevező '
                                       'szöveg)' % ok))
        if 'elfogadva_teljesseg' in r and not r['elfogadva_teljesseg'].strip():
            hibak.append((HIBA, n, ok, '%s: az `elfogadva_teljesseg` mező üres (`-` a nincs elfogadás, különben a döntést '
                                       'és a lejáratot megnevező szöveg)' % ok))
        if not _PROVENIENCIA_RX.match(r['proveniencia']):
            hibak.append((HIBA, n, ok, '%s: a proveniencia üres vagy rossz alakú (`manual` vagy `scope=… | forras=… | '
                                       'ts=…`): %r' % (ok, r['proveniencia'])))
        sorok[ok] = (n, r)
    return hibak, sorok



def allapot_ellenorzes_reszletes(root=None, ref=None, kuszob=KUSZOB, min_n=MIN_N):
    """(A): a fej-állapot minden `hibaokok.tsv`-sorára: [(szint, fájl, sor, ok_id, üzenet)]. `ref=None`: a munkafa fájljai.
    A mód (figyelmeztet/bukik) itt nem érvényesül."""
    root = root or ROOT
    ki = []
    ok_szoveg = olvas(root, ref, HIBAOKOK)
    if ok_szoveg is None:
        return [(HIBA, HIBAOKOK, 0, '-', 'hiányzik a %s' % HIBAOKOK)]
    _fej, okok = ok_tabla(ok_szoveg)
    mszoveg = olvas(root, ref, MERESEK)
    tabla_hibas, meresek = False, {}
    if mszoveg is None:
        ki.append((HIBA, MERESEK, 0, '-', 'hiányzik a %s: nincs számláló-mérés egyik okra sem' % MERESEK))
    else:
        mhibak, meresek = meresek_tabla(mszoveg)
        for sz, n, ok, u in mhibak:
            ki.append((sz, MERESEK, n, ok, u))
        if meresek is None:
            tabla_hibas, meresek = True, {}
        else:
            for ok, (n, _r) in meresek.items():
                if ok not in okok:
                    ki.append((HIBA, MERESEK, n, ok, '%s: árva mérés: az ok_id nincs a %s-ben' % (ok, HIBAOKOK)))
    bsz = olvas(root, ref, BEFAGYASZTAS)
    befagyasztott_idk = set()
    if bsz is not None:
        _bf, brows = tabla_sorokkal(bsz)
        befagyasztott_idk = {m[0] for _n, m in brows if m}
    mero_cache = {}
    lejarat_szovegek = []

    def lejart(azon):
        if not lejarat_szovegek:
            lejarat_szovegek.append((olvas(root, ref, NYITOTT_FELADATOK), olvas(root, ref, TERV_LEPESEK)))
        return lejarat_lejart(azon, *lejarat_szovegek[0])

    def mero(ut):
        if ut not in mero_cache:
            sz = olvas(root, ref, ut)
            if sz is None:
                mero_cache[ut] = MeresHiba('hiányzik a mérő TSV: %s' % ut)
            else:
                try:
                    mero_cache[ut] = meres_sorai(sz, ut)
                except MeresHiba as hiba:
                    mero_cache[ut] = hiba
        if isinstance(mero_cache[ut], MeresHiba):
            raise mero_cache[ut]
        return mero_cache[ut]

    for ok_id, r in okok.items():
        o_sor = r['_sor']

        def uj(szint, fajl, sor, uzenet, ok_id=ok_id):
            ki.append((szint, fajl, sor, ok_id, '%s: %s' % (ok_id, uzenet)))

        utana = _int(r.get('utana', ''))
        allapot = r.get('allapot', '')
        m_sor, m = meresek.get(ok_id, (None, None))
        ny = nyitott_ertek(m) if m else 0
        if utana is None:
            uj(HIBA, HIBAOKOK, o_sor, 'a számláló értéke nem egész (%r)' % r.get('utana', ''))
        elif allapot == NYITOTT and utana == 0 and ny == 0 and r.get('szamlalo_hatokor', '') in ('lap', 'lista'):
            # KI16-K: a szűk számláló 0-ja nem igazol kész állapotot, ezért az ok nyitott marad; itt a 0 várt érték
            uj(JELZES, HIBAOKOK, o_sor, 'nyitott ok, a `%s` hatókörű számláló 0-ja nem igazolja a kész állapotot (E49)'
               % r['szamlalo_hatokor'])
        elif allapot == NYITOTT and utana == 0 and ny == 0:
            uj(HIBA, HIBAOKOK, o_sor, 'nyitott ok 0-s számlálóval: a számláló vak, vagy az állapot elavult '
                                      '(K54 kapu-döntés 2)')
        elif allapot == NYITOTT and utana == 0:
            uj(JELZES, HIBAOKOK, o_sor, 'hiba 0, %d név szerint nyitott (következetes, D22)' % ny)
        elif allapot == KESZ and utana > 0:
            uj(HIBA, HIBAOKOK, o_sor, 'kész ok nem 0-s számlálóval (%d)' % utana)
        if allapot == KESZ and ny > 0:
            uj(FIGYELMEZTETES, HIBAOKOK, o_sor, 'kész ok név szerint nyitott tétellel (%d)' % ny)
        if tabla_hibas:
            continue
        if ok_id not in meresek:
            uj(HIBA, HIBAOKOK, o_sor, 'nincs számláló-mérés (a %s-ben nincs sora)' % MERESEK)
            continue
        try:
            ut, n = meres_mezo(m['meres'])
        except ValueError as hiba:
            uj(HIBA, MERESEK, m_sor, str(hiba))
            continue
        try:
            sorok = mero(ut)
        except MeresHiba as hiba:
            uj(HIBA, MERESEK, m_sor, str(hiba))
            continue
        ok_sorok = okhoz_sorok(ok_id, sorok)
        for br in ok_sorok:
            if befagyasztott(br):
                lid = lap_azonosito(br)
                if lid is None or lid not in befagyasztott_idk:
                    uj(HIBA, MERESEK, m_sor, 'a [BEFAGYASZTOTT] jelölt sor lapja (%s) nincs a lap_befagyasztas.tsv-ben'
                       % (lid or br['lap']))
        s = szamol(ok_sorok)
        talalatszam = None if utana is None else utana + ny
        if n is not None:
            if s['n'] != n:
                uj(HIBA, MERESEK, m_sor, 'a mérés pontossági sorainak száma %d, a `meres` mező `n=` értéke %d'
                   % (s['n'], n))
            if talalatszam is not None and n > talalatszam:
                uj(HIBA, MERESEK, m_sor, 'a mérés elavult: a minta (n=%d) nagyobb a mai találatszámnál (utana=%d%s)'
                   % (n, utana, ', nyitott=%d' % ny if ny else ''))
        elif talalatszam is not None and s['n'] != talalatszam:
            uj(HIBA, MERESEK, m_sor, 'a mérés elavult vagy hiányos: a mérés %d találatot ítél, a számláló ma %d%s'
               % (s['n'], talalatszam, ' (utana=%d + nyitott=%d)' % (utana, ny) if ny else ''))
        for mezo in ('pontossag', 'teljesseg'):
            ertek = m[mezo] or NINCS
            if not _egyezik(ertek, s[mezo]):
                uj(HIBA, MERESEK, m_sor, 'a `%s` mező %s, a mérésből újraszámolva %s' % (mezo, ertek, formaz(s[mezo])))
        p = s['pontossag']
        elf = m['elfogadva'].strip()
        elf_jo = False
        if elf not in ('', NINCS):
            em = _ELFOGADVA_RX.match(elf)
            if not em:
                uj(HIBA, MERESEK, m_sor, 'az `elfogadva` alakja `elfogadott pontosság <X.XX> (…)`, nem %s'
                   % elfogadas_rovid(elf))
            elif not _DONTES_RX.search(elf):
                uj(HIBA, MERESEK, m_sor, 'az `elfogadva` nem hivatkozik döntésre (`DT<szám>` vagy `DT-F<szám><betűk>`)')
            elif em.group(1) != formaz(p):
                uj(HIBA, MERESEK, m_sor, 'az elfogadott pontosság %s, a mérésből újraszámolva %s'
                   % (em.group(1), formaz(p)))
            else:
                elf_jo = True
                lp = _LEJARAT_RX.search(elf)
                if lp is None:
                    uj(FIGYELMEZTETES, MERESEK, m_sor, 'az elfogadott pontosság lejárat nélküli; a lejáratot a KU6 listáján '
                                                       'kell pótolni')
                elif lejart(lp.group(1)):
                    elf_jo = False
                    uj(HIBA, MERESEK, m_sor, 'az elfogadott pontosság lejárt: a lejárat (%s) nem nyitott (%s / %s)'
                       % (lp.group(1), NYITOTT_FELADATOK, TERV_LEPESEK))
        if p is not None and p < kuszob:
            if s['n'] >= min_n and elf_jo:
                resz = elf[em.end():].strip()
                if resz.startswith('(') and resz.endswith(')'):
                    resz = resz[1:-1].strip()
                uj(JELZES, MERESEK, m_sor, 'elfogadott pontosság %s (n=%d): %s'
                   % (formaz(p), s['n'], elfogadas_rovid(resz)))
            elif s['n'] >= min_n and elf not in ('', NINCS):
                pass        # a rossz `elfogadva`-t fent HIBA jelezte
            elif s['n'] >= min_n:
                uj(HIBA, MERESEK, m_sor, 'a pontosság %s a küszöb (%s) alatt (n=%d)' % (formaz(p), formaz(kuszob), s['n']))
            else:
                uj(FIGYELMEZTETES, MERESEK, m_sor, 'kis minta (n=%d < %d): a küszöb nem alkalmazható (pontosság %s)'
                   % (s['n'], min_n, formaz(p)))
        elif 0 < s['n'] < min_n:
            uj(JELZES, MERESEK, m_sor, 'kis minta (n=%d < %d)' % (s['n'], min_n))
        if (p is None or p >= kuszob) and elf_jo:
            uj(FIGYELMEZTETES, MERESEK, m_sor, 'az elfogadás felesleges (a pontosság %s, nincs küszöb alatt)' % formaz(p))
        k, t = s['k'], s['teljesseg']
        etelj = m['elfogadva_teljesseg'].strip()
        etelj_jo = False
        if etelj not in ('', NINCS):
            tm = _ELFOGADVA_TELJ_RX.match(etelj)
            lj = _LEJARAT_RX.search(etelj)
            if not tm:
                uj(HIBA, MERESEK, m_sor, 'az `elfogadva_teljesseg` alakja `elfogadott teljesség <X.XX> (…)`, nem %s'
                   % elfogadas_rovid(etelj))
            elif not _DONTES_RX.search(etelj):
                uj(HIBA, MERESEK, m_sor, 'az `elfogadva_teljesseg` nem hivatkozik döntésre (`DT<szám>` vagy '
                                         '`DT-F<szám><betűk>`)')
            elif not lj:
                uj(HIBA, MERESEK, m_sor, 'az `elfogadva_teljesseg` nem nevez lejáratot (`lejárat: N<szám>`): az elfogadás '
                                         'mindig lejárattal áll')
            elif tm.group(1) != formaz(t):
                uj(HIBA, MERESEK, m_sor, 'az elfogadott teljesség %s, a mérésből újraszámolva %s' % (tm.group(1), formaz(t)))
            elif lejart(lj.group(1)):
                uj(HIBA, MERESEK, m_sor, 'az elfogadott teljesség lejárt: a lejárat (%s) nem nyitott (%s / %s)'
                   % (lj.group(1), NYITOTT_FELADATOK, TERV_LEPESEK))
            else:
                etelj_jo = True
        if allapot == KESZ:
            if s[ALNEGATIV] > 0:
                uj(HIBA, MERESEK, m_sor, 'kész ok ismert helye ma is áll (ÁLNEGATÍV %d/%d): a számláló vak, a „kész” hamis'
                   % (s[ALNEGATIV], k))
            elif k == 0:
                uj(JELZES, MERESEK, m_sor, 'a teljesség nem értelmezett (0/0: nincs élő ismert hely)')
        elif t is not None and t < kuszob:
            if k >= min_n and etelj_jo:
                resz = etelj[tm.end():].strip()
                if resz.startswith('(') and resz.endswith(')'):
                    resz = resz[1:-1].strip()
                uj(JELZES, MERESEK, m_sor, 'elfogadott teljesség %s (k=%d): %s' % (formaz(t), k, elfogadas_rovid(resz)))
            elif k >= min_n and etelj not in ('', NINCS):
                pass        # a rossz `elfogadva_teljesseg`-et fent HIBA jelezte
            elif k >= min_n:
                uj(HIBA, MERESEK, m_sor, 'a teljesség %s a küszöb (%s) alatt (k=%d)' % (formaz(t), formaz(kuszob), k))
            else:
                uj(FIGYELMEZTETES, MERESEK, m_sor, 'kis minta (k=%d < %d): a küszöb nem alkalmazható (teljesség %s)'
                   % (k, min_n, formaz(t)))
        if etelj_jo and (allapot == KESZ or t is None or t >= kuszob):
            uj(FIGYELMEZTETES, MERESEK, m_sor, 'az elfogadás felesleges (a teljesség %s, nincs küszöb alatt, vagy kész ok)'
               % formaz(t))
    return ki


def allapot_ellenorzes(root=None, ref=None, kuszob=KUSZOB, min_n=MIN_N):
    """(A): [(szint, fájl, sor, üzenet)] a fej-állapot minden okára (a mód nélkül; a szintek HIBA / FIGYELMEZTETES / JELZES)."""
    return [(sz, f, n, u) for sz, f, n, _ok, u in allapot_ellenorzes_reszletes(root, ref, kuszob, min_n)]


# --- (B) diff-kapu -------------------------------------------------------------------------------------------------

def _dontes_nelkul(szoveg):
    """A döntéshivatkozások `DT`-re cserélve: a számkiosztás (DT-F241kelf → DT<nnn>) nem változtatja az elfogadást."""
    return _DONTES_RX.sub('DT', szoveg)


def hatalyos_sorok(regi, uj, regi_meresek=None, uj_meresek=None):
    """A diff-kapu hatálya alá eső okok: új sor, változott `szamlalo`, `kesz`-re váltó `allapot`, vagy a base-hez képest
    megváltozott, nem `-` `elfogadva` vagy `elfogadva_teljesseg` mező (a két mérés-szótár `{ok_id: (sor, sor-dict)}`; hiányuk esetén az utolsó
    feltétel nem érvényesül)."""
    ki = []
    regi_meresek, uj_meresek = regi_meresek or {}, uj_meresek or {}
    for ok_id, r in uj.items():
        elozo = regi.get(ok_id)
        elf = _dontes_nelkul(uj_meresek[ok_id][1]['elfogadva'].strip()) if ok_id in uj_meresek else NINCS
        regi_elf = _dontes_nelkul(regi_meresek[ok_id][1]['elfogadva'].strip()) if ok_id in regi_meresek else None
        etj = (_dontes_nelkul(uj_meresek[ok_id][1].get('elfogadva_teljesseg', NINCS).strip())
               if ok_id in uj_meresek else NINCS)
        # régi sémájú base: az `elfogadva_teljesseg` első bevezetése sémaváltás, nem változás (a kapitány, F241 D41)
        regi_etj = (_dontes_nelkul(regi_meresek[ok_id][1].get('elfogadva_teljesseg', etj).strip())
                    if ok_id in regi_meresek else None)
        if (elozo is None or elozo.get('szamlalo') != r.get('szamlalo')
                or (r.get('allapot') == KESZ and elozo.get('allapot') != KESZ)
                or (elf not in ('', NINCS) and elf != regi_elf)
                or (etj not in ('', NINCS) and etj != regi_etj)):
            ki.append(ok_id)
    return ki


def diff_ellenorzes(alap, fej, root=None, valtozott=None):
    """(B): a hatályos okok mérő TSV-je szerepel-e a base..head diffben: [(szint, fájl, sor, ok_id, üzenet)]."""
    root = root or ROOT
    if valtozott is None:
        valtozott = set(git(root, '-c', 'core.quotePath=false', 'diff', '--name-only', alap, fej).split('\n'))
    _f, uj = ok_tabla(fajl_refnel(root, fej, HIBAOKOK))
    _f, regi = ok_tabla(fajl_refnel(root, alap, HIBAOKOK))
    mszoveg = fajl_refnel(root, fej, MERESEK)
    if mszoveg is None or not uj:
        return []
    mhibak, meresek = meresek_tabla(mszoveg)
    if not meresek:
        return []
    ki = []
    regi_msz = fajl_refnel(root, alap, MERESEK)
    regi_meresek = (meresek_tabla(regi_msz, regi_seme=True)[1] or {}) if regi_msz is not None else {}
    for ok_id, (m_sor, m) in meresek.items():      # új vagy megváltozott `elfogadva` lejárat nélkül (DT-F241kielf)
        elf = m['elfogadva'].strip()
        if (elf not in ('', NINCS) and not _LEJARAT_RX.search(elf)
                and (ok_id not in regi_meresek
                     or _dontes_nelkul(elf) != _dontes_nelkul(regi_meresek[ok_id][1]['elfogadva'].strip()))):
            ki.append((HIBA, MERESEK, m_sor, ok_id, '%s: az új vagy megváltozott `elfogadva` nem nevez lejáratot '
                                                    '(`lejárat: N<szám>` vagy `lejárat: <szál>/<lépés>`)' % ok_id))
    for ok_id in hatalyos_sorok(regi, uj, regi_meresek, meresek):
        if ok_id not in meresek:
            continue        # a hiányzó mérés-sort az (A) jelzi
        m_sor, m = meresek[ok_id]
        try:
            ut, _n = meres_mezo(m['meres'])
        except ValueError:
            continue        # a rossz alakot az (A) jelzi
        if ut not in valtozott:
            ki.append((HIBA, MERESEK, m_sor, ok_id, '%s: a hatályos ok mérése nem friss: a mérő TSV (%s) nem szerepel '
                                                    'a diffben' % (ok_id, ut)))
    return ki


def ellenoriz_reszletes(alap=None, fej=None, root=None, kuszob=KUSZOB, min_n=MIN_N, ref=None):
    """(mód, [(szint, fájl, sor, ok_id, üzenet)]) a mód alkalmazásával. `alap` és `fej` mellett (A) a fej-állapotra +
    (B) a diffre; nélkülük csak (A) a munkafán (vagy a `ref`-en). A ref feloldhatatlansága RuntimeError."""
    root = root or ROOT
    diffes = bool(alap and fej)
    valtozott = set(git(root, '-c', 'core.quotePath=false', 'diff', '--name-only', alap, fej).split('\n')) if diffes else None
    allapot_ref = fej if diffes else ref
    mod = kapu_mod(root, allapot_ref)
    talalatok = allapot_ellenorzes_reszletes(root, allapot_ref, kuszob, min_n)
    if diffes:
        talalatok += diff_ellenorzes(alap, fej, root, valtozott)
    return mod, lefokoz(talalatok, mod)


def ellenoriz(alap=None, fej=None, root=None, kuszob=KUSZOB, min_n=MIN_N):
    """A kapu: [(szint, fájl, sor, üzenet)] a mód alkalmazásával; szintek: HIBA / FIGYELMEZTETES / JELZES.
    Base/head nélkül csak (A) a munkafán."""
    _mod, t = ellenoriz_reszletes(alap, fej, root, kuszob, min_n)
    return [(sz, f, n, u) for sz, f, n, _ok, u in t]


# --- élő futtatás (--futtat) ---------------------------------------------------------------------------------------

def szamlalo_kimenet_ertelmez(kimenet):
    """(mért érték vagy None, nyitott darab): a mért érték az utolsó, önállóan egész számot tartalmazó sor (a `folt_kapu.py
    --futtat` szabálya: a kimenet utolsó egész száma; ha nincs csak számot tartalmazó sor, az utolsó egész szám bárhol);
    a nyitott az `<ok> nyitott: n` sor `n`-je, hiányában 0. CRLF-tűrő."""
    sorok = kimenet.replace('\r\n', '\n').split('\n')
    nyitott = 0
    for s in sorok:
        m = _NYITOTT_SOR_RX.match(s)
        if m:
            nyitott = int(m.group(1))
    onallo = [s for s in sorok if re.fullmatch(r'\s*-?\d+\s*', s)]
    if onallo:
        return int(onallo[-1]), nyitott
    szamok = re.findall(r'-?\d+', kimenet)
    return (int(szamok[-1]) if szamok else None), nyitott


def szamlalo_futtat(root, parancs, idokorlat=1800):
    """(mért, nyitott, üzenet): a számláló parancsa a repó gyökeréből (`shlex.split`, nincs shell); hiba esetén mért None."""
    args = shlex.split(parancs)
    if args and args[0] in ('python', 'python3'):
        args[0] = sys.executable
    try:
        p = subprocess.run(args, cwd=root, capture_output=True, timeout=idokorlat,
                           env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    except subprocess.TimeoutExpired:
        return None, 0, 'időtúllépés (%d mp)' % idokorlat
    except OSError as hiba:
        return None, 0, 'a parancs nem indítható: %s' % hiba
    mert, nyitott = szamlalo_kimenet_ertelmez(p.stdout.decode('utf-8', errors='replace'))
    if p.returncode not in (0, 1) or mert is None:
        return None, nyitott, 'a számláló nem adott számot (kilépési kód %d)' % p.returncode
    return mert, nyitott, ''


def futtat(root=None, ok_id=None, idokorlat=1800, ki=print):
    """A számlálók élő futtatása és az `utana` / `nyitott` tárolt értékével való összevetése. (eltérések száma, okok
    száma); ismeretlen `ok_id` vagy hiányzó tábla MeresHiba. Lassú (okonként perc): nem CI-, nem push_elott-feladat."""
    root = root or ROOT
    _fej, okok = ok_tabla(olvas(root, None, HIBAOKOK))
    if not okok:
        raise MeresHiba('hiányzik vagy üres a %s' % HIBAOKOK)
    if ok_id is not None and ok_id not in okok:
        raise MeresHiba('ismeretlen ok_id: %s' % ok_id)
    mszoveg = olvas(root, None, MERESEK)
    meresek = meresek_tabla(mszoveg)[1] if mszoveg is not None else {}
    meresek = meresek or {}
    eltero = 0
    idk = [ok_id] if ok_id else list(okok)
    for oid in idk:
        r = okok[oid]
        if not r.get('szamlalo'):
            ki('HIBA %s: nincs számláló' % oid)
            eltero += 1
            continue
        tarolt_utana = _int(r.get('utana', ''))
        tarolt_ny = nyitott_ertek(meresek[oid][1]) if oid in meresek else 0
        ny_merteken = oid in meresek and nyitott_a_mertekben(meresek[oid][1])
        mert, ny, uzenet = szamlalo_futtat(root, r['szamlalo'], idokorlat)
        if mert is None:
            ki('HIBA %s: %s' % (oid, uzenet))
            eltero += 1
            continue
        if ny_merteken:
            if mert == tarolt_utana:
                ki('rendben %s: utana=%d (a nyitott a mért értékben)' % (oid, mert))
            else:
                ki('HIBA %s: tárolt utana=%s, mért utana=%d (a nyitott a mért értékben)' % (oid, r.get('utana', ''), mert))
                eltero += 1
        elif mert == tarolt_utana and ny == tarolt_ny:
            ki('rendben %s: utana=%d, nyitott=%d (tárolt = mért)' % (oid, mert, ny))
        else:
            ki('HIBA %s: tárolt utana=%s nyitott=%d, mért utana=%d nyitott=%d' % (oid, r.get('utana', ''), tarolt_ny, mert, ny))
            eltero += 1
    ki('--futtat: %d ok, %d eltérés' % (len(idk), eltero))
    return eltero, len(idk)


# --- CLI ----------------------------------------------------------------------------------------------------------

_SULY = {JELZES: 1, FIGYELMEZTETES: 2, HIBA: 3}


def osszesito(mod, talalatok, ok_idk):
    """Az összesítő sor: okonként a legsúlyosabb szint (a lefokozott HIBA a „HIBA lenne” csoportba)."""
    legrosszabb = {}
    for sz, _f, _n, ok, u in talalatok:
        suly = 3 if (sz == HIBA or LEFOKOZ_ELOTAG in u) else _SULY.get(sz, 0)
        if ok in ok_idk:
            legrosszabb[ok] = max(legrosszabb.get(ok, 0), suly)
    h = sum(1 for v in legrosszabb.values() if v == 3)
    f = sum(1 for v in legrosszabb.values() if v == 2)
    j = sum(1 for v in legrosszabb.values() if v == 1)
    return ('E51 (%s): %d okon HIBA%s, %d okon figyelmeztetés, %d okon jelzés; %d ok rendben, összesen %d'
            % (mod, h, ' lenne' if mod == MOD_FIGYELMEZTET else '', f, j, len(ok_idk) - len(legrosszabb), len(ok_idk)))


def _kiir(mod, talalatok):
    felirat = {FIGYELMEZTETES: 'FIGYELMEZTETÉS', JELZES: 'JELZÉS'}
    for sz, f, n, _ok, u in talalatok:
        print('%s %s:%d %s' % (felirat.get(sz, sz), f, n, u))


def main(argv=None):
    p = argparse.ArgumentParser(description='A számláló-pontossági kapu (F241-K54, E51)')
    p.add_argument('--meres', help='egy mérő TSV újraszámolása')
    p.add_argument('--csoport', help='csak ennek a csoportnak a sorai (--meres mellett)')
    p.add_argument('--sor', metavar='OK_ID', help='a szamlalo_meresek.tsv-be illő `pontossag<TAB>teljesseg` mezők '
                                                 'az ok csoportszűrésével (--meres mellett)')
    p.add_argument('--allapot', action='store_true', help='csak az állapot-kapu (A), a munkafán vagy a --ref-en')
    p.add_argument('--ref', help='az --allapot ref-je (alap: a munkafa)')
    p.add_argument('--alap', help='a kapu alapja (base ref): (A)+(B)')
    p.add_argument('--fej', default='HEAD', help='a kapu feje (alap: HEAD)')
    p.add_argument('--futtat', action='store_true', help='a hibaokok.tsv számlálóinak élő futtatása és az utana/nyitott '
                                                        'összevetése (lassú: nem CI, nem push_elott)')
    p.add_argument('--ok', metavar='OK_ID', help='a --futtat egyetlen okra')
    p.add_argument('--kuszob', type=float, default=KUSZOB, help='pontossági küszöb (alap 0.8)')
    p.add_argument('--min-n', type=int, default=MIN_N, help='a legkisebb nem „kis” minta (alap 10)')
    a = p.parse_args(argv)
    if a.meres:
        try:
            sorok = meres_beolvas(a.meres)
        except MeresHiba as hiba:
            print('HIBA: %s' % hiba)
            return 2
        if a.sor:
            s = szamol(okhoz_sorok(a.sor, sorok))
            print('%s\t%s' % (formaz(s['pontossag']), formaz(s['teljesseg'])))
            return 0
        s = szamol(sorok, a.csoport)
        print('n=%d · VALÓDI %d / ÁLPOZITÍV %d / NEM ELDÖNTHETŐ %d · pontossag=%s · MEGTALÁLT %d / ÁLNEGATÍV %d · '
              'teljesseg=%s' % (s['n'], s[VALODI], s[ALPOZITIV], s[NEM_ELDONTHETO], formaz(s['pontossag']),
                                s[MEGTALALT], s[ALNEGATIV], formaz(s['teljesseg'])))
        print('kizárt (befagyasztott) %d' % s['kizart'])
        if s['n'] and s['n'] < a.min_n:
            print('FIGYELMEZTETÉS: kis minta (n=%d < %d)' % (s['n'], a.min_n))
        return 0
    if a.futtat:
        try:
            eltero, _db = futtat(ROOT, a.ok)
        except MeresHiba as hiba:
            print('HIBA: %s' % hiba)
            return 2
        return 1 if eltero else 0
    if not a.allapot and not a.alap:
        p.error('--meres, --allapot, --alap vagy --futtat kell')
    try:
        if a.alap:
            mod, talalatok = ellenoriz_reszletes(a.alap, a.fej, ROOT, a.kuszob, a.min_n)
            ref = a.fej
        else:
            mod, talalatok = ellenoriz_reszletes(None, None, ROOT, a.kuszob, a.min_n, ref=a.ref)
            ref = a.ref
        _f, okok = ok_tabla(olvas(ROOT, ref, HIBAOKOK))
    except (RuntimeError, MeresHiba) as hiba:
        print('HIBA: %s' % hiba)
        return 2
    _kiir(mod, talalatok)
    print(osszesito(mod, talalatok, set(okok)))
    return 1 if any(t[0] == HIBA for t in talalatok) else 0


if __name__ == '__main__':
    sys.exit(main())
