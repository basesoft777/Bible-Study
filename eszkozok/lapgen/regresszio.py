"""lapgen.regresszio — az új lap összevetése a referenciával (F218a brief 8.1).

    python eszkozok/lapgen/regresszio.py --id <ID> --uj <könyvtár> [--teljes] [--reszletes <fájl>]

Mit ellenőriz:
1. **Bemenet-hash őr.** A `naplok/F218_referencia.tsv` rögzíti a referencialap és a mérce minden
   bemenetének hash-ét (sorvég-normalizált tartalomból). Ha egy hash eltér, a mérés megáll:
   „a mérce bemenete megváltozott”. Az új generátor olvasási naplója (`<ID>_olvasasi_naplo.tsv` a lap
   mellett) is összevetődik a táblával: ha az új generátor olyan fájlt olvasott, amely nincs a táblában,
   vagy más tartalommal olvasta, a mérés megáll. Kivétel a `HASH_OR_KIVETEL` (a B51, N240): a lapon használt
   része a szakasz-diffben mérődik.
   **Mód (F0.76).** A hash-őr módját a központi kapcsolótábla (`adat/kapu_modok.tsv`, `hash_or` sor) adja:
   `figyelmeztet` (munka mód, a 218c lezárásáig): a megváltozott bemenet kiírt FIGYELMEZTETÉS, nem HIBA; `bukik`
   (kiadási mód): HIBA. Csak a hash-őrre hat (push előtti kapu, CI); a regresszió futtatása (`meres`) és az olvasási
   napló összevetése ettől függetlenül megáll (a `meres` hash-lépése is a táblát követi: munka módban figyelmeztet,
   megállást a `naplo_or` ad). A lapkiadás (a diff `adat/kiadasok.tsv`-t vagy `adat/lap_javitasok.tsv`-t ír) vagy
   `--mod kiadas` mindig kiadási mód, a kifejezett `--mod munka` sem puhítja.
2. **Szakasz-diff.** A lap a 2. szintű címsoroknál szakaszokra bomlik; az új lap minden szakasza
   soronként összevetődik a referencia azonos című szakaszával. `--teljes` nélkül a hiányzó szakasz
   „nincs kész” (részleges lap), `--teljes` mellett BUKÁS.
   **Részleges szakasz.** A `RESZLEGES_SZAKASZOK` listában álló szakasz alblokkonként készül el (alblokk: a 3. és
   a 4. szintű címsor alatti rész, és a generált blokk záró jelölője). `--teljes` nélkül az ilyen szakasznak csak
   azok az alblokkjai vetődnek össze, amelyek az új lapon is állnak; a többi „nincs kész”, és a jelentés
   megszámolja. `--teljes` mellett a lista nem számít: a szakasz egésze vetődik össze.
3. **Engedély-összevetés.** Minden diff-sor pontosan egy engedélysorhoz tartozzon
   (`naplok/F218_elteres_engedely.tsv`); az engedélysor tényleges darabszáma egyezzen az elvárttal.
   A fel nem használt és a túlhasznált engedélysor is BUKÁS.

Az engedélyfájl oszlopai: `id` · `fajl` · `szakasz` · `mechanizmus` · `kotes` (`sor` | `minta` | `ok`) · `regi` ·
`uj` · `elvart_db` · `ok`. `sor` kötésnél a `regi` és az `uj` a sor sha256-ának első 16 jegye (`-`: nincs ilyen
oldal, azaz tiszta beszúrás vagy törlés); `minta` kötésnél a `regi` reguláris kifejezés, az `uj` a csere:
a diff-sor akkor illik, ha a minta illik a régi sorra, és a cserével épp az új sort adja.
`ok` kötés (D19, a szerkesztő 2026-11-24): egy szándékos eltérés egy sorban, okonként (az `ok` mezőben a döntés vagy
a tétel azonosítója), soronkénti engedély nélkül. A `regi` és az `uj` oldalanként: `*` bármi (a sor állhat vagy
hiányozhat), `-` nincs ilyen oldal, egyéb reguláris kifejezés, amelynek az adott oldal sorára illenie kell. Az `ok`
sor csak arra a diff-sorra illik, amelyre `sor` vagy `minta` kötésű sor nem; a nem okhoz kötött eltérést a pontos
darabszám (`elvart_db`) és a szakasz jelzi.
**Új séma (F241-K57):** `id` · `fajl` · `szakasz` · `ok_id` · `kotes` (`minta` | `ok`) · `regi` · `uj` · `elvart_db` ·
`dontes_ref` · `proveniencia`; a `sor` kötés megszűnik, az `ok_id` FK az `adat/hibaokok.tsv`-re (a lapgen jegyzékének B83 során át olvassa; ismeretlen ok MerceHiba).
A betöltő a fejlécből ismeri fel a sémát; a régi fájl változatlanul olvasható. Az újraalapozás: `ujraalapoz.py`.

Kilépési kód: 0 rendben, 1 BUKÁS, 2 a mérce nem futtatható (hash-őr, hiányzó fájl).
"""
import argparse
import difflib
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lapgen.dontetlen import dontes_nelkul, hivatkozas, hivatkozott_tagok   # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REFERENCIA_TSV = 'naplok/F218_referencia.tsv'
ENGEDELY_TSV = 'naplok/F218_elteres_engedely.tsv'
REFERENCIA_KONYVTAR = 'lexikon'
NEZETEK = ('TUDOMANYOS', 'KIZARASOK')
ELOSZO = '(a lap eleje)'
ENGEDELY_OSZLOPOK = ('id', 'fajl', 'szakasz', 'mechanizmus', 'kotes', 'regi', 'uj', 'elvart_db', 'ok')
# Az újraalapozás (F241-K57) sémája: okhoz kötött engedély, a soronkénti hash-kötés (`sor`) megszűnik; az `ok_id` FK az
# `adat/hibaokok.tsv`-re. A betöltő a két sémát a fejlécből ismeri fel (`engedelyek_betolt`).
ENGEDELY_OSZLOPOK_UJ = ('id', 'fajl', 'szakasz', 'ok_id', 'kotes', 'regi', 'uj', 'elvart_db', 'dontes_ref',
                        'proveniencia')
UJ_KOTESEK = ('minta', 'ok')
REFERENCIA_OSZLOPOK = ('tipus', 'b_id', 'utvonal', 'sha256', 'meret')
NAPLO_FAJLNEV = '%s_olvasasi_naplo.tsv'   # egyezik a `konfig.NAPLO_FAJLNEV` értékével (teszt őrzi)
NAPLO_OSZLOPOK = ('b_id', 'utvonal', 'sha256')
NEM_FAJL = '-'
# A bemenet-hash őr kivételei (N240, DT920 szerint technikai döntés, S9c): a B51 (`DONTESEK.md`, `dontesek/uj/*.md`)
# minden számkiosztásnál és minden új ág-döntésnél megváltozik, így a fájlszintű hash minden merge után eltörne
# (N200). A lap a B51-ből csak a hivatkozott döntések dátumát és érvényességét olvassa; ha ezek közül bármelyik
# megváltozik, a lap szövege változik, és azt a szakasz-diff méri. A referencia-táblában ezért B51-sor nem áll, és
# az olvasási napló B51-sorai nem vetődnek össze.
HASH_OR_KIVETEL = frozenset({'B51'})
# Ismert, név szerint megadott megszűnés (F241 KI23.9): a javítótábla tartalma beolvadt az utódjába, ezért a fájl
# hiánya munka módban FIGYELMEZTETÉS, nem HIBA. (b_id, megszűnt útvonal) -> az utód útvonala. Csak akkor érvényes, ha a
# jegyzék (`adat/lapgen_bemenetek.tsv`) már nem sorolja fel a megszűnt fájlt, az utódnak ugyanazzal a kóddal sora van a
# referencia-táblában, és az utód fájljában a fejlécen túl adatsor áll; minden más hiány mindkét módban HIBA. Kiadási
# módban ez is HIBA: a referencia-tábla sora a hash-sorok lezáró frissítésekor törlendő, és vele az itteni tétel is.
MEGSZUNT_BEMENET = {('B17', 'adat/bdb_forras_javitas.tsv'): 'adat/bdb_szakaszok.tsv'}
JEGYZEK_TSV = 'adat/lapgen_bemenetek.tsv'
# A hash-őr módja (F0.76; a nyersjel-kapu munka/kiadás mintájára, D43): a központi kapcsolótáblából jön
# (`adat/kapu_modok.tsv`, `kapcsolo` = `hash_or`; `figyelmeztet` = munka mód, `bukik` = kiadási mód), nem a kódból. A
# hiányzó tábla vagy sor kiadási mód (a biztonságos alap). Munka módban a megváltozott bemenet FIGYELMEZTETÉS (kiírt
# fájl és ok, kilépési kód 0), kiadási módban BUKÁS; a kiadás (`/kiadas`, lapkiadás) `--mod kiadas`-szal futtatja, az
# mindig bukik. A visszaesés-kapu (`meres`, a régi laphoz mért kategóriák) és az olvasási napló összevetése (`naplo_or`)
# a módtól függetlenül megállít. VISSZAÁLLÍTÁS: a 218c lezárásakor a tábla `hash_or` sora `bukik`-re vált (és az
# IRANY.md 1. szál jelölője vele; az E44 kapu a kettőt egyezteti), a hash-sorok egyszer, okonként frissülnek.
KAPU_MODOK_TSV = 'adat/kapu_modok.tsv'
KAPU_MODOK_OSZLOPOK = ('kapcsolo', 'mod', 'meddig', 'szerkeszto_szava', 'datum')
HASH_OR_KAPCSOLO = 'hash_or'
MOD_MUNKA, MOD_KIADAS = 'munka', 'kiadas'
KAPU_MOD_ALAK = {'figyelmeztet': MOD_MUNKA, 'bukik': MOD_KIADAS}


class MerceHiba(Exception):
    """A mérce nem futtatható (megváltozott bemenet, hiányzó fájl)."""


def _olvas(utvonal):
    with open(utvonal, 'rb') as f:
        return f.read().replace(b'\r\n', b'\n')


# A mérce fájlműveletei a modulon kívüli hívóknak (az újraalapozó, F241-K57): a lapgenben fájlt csak a bemeneti réteg, a
# regresszió és a belépési pont nyit (GK-01), nyers (`_`) hozzáférés a modulon kívül nincs (GK-02).
def olvas(utvonal):
    """A fájl sorvég-normalizált bájtjai (minden CRLF → LF): a mérce hash-einek alapja."""
    return _olvas(utvonal)


def van_fajl(utvonal):
    return os.path.isfile(utvonal)


def szoveget_ir(utvonal, szoveg):
    """A mérce naplófájljának írása (UTF-8, LF), a könyvtárat is létrehozva."""
    os.makedirs(os.path.dirname(utvonal), exist_ok=True)
    with open(utvonal, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


def _tsv(utvonal, oszlopok):  # ok: NINCS
    sorok = [s for s in _olvas(utvonal).decode('utf-8').split('\n') if s and not s.startswith('#')]
    if not sorok:
        raise MerceHiba('%s: nincs fejlécsor' % utvonal)
    fejlec = tuple(sorok[0].split('\t'))
    if fejlec != oszlopok:
        raise MerceHiba('%s: a fejléc eltér a várttól: %r' % (utvonal, fejlec))
    ki = []
    for sor in sorok[1:]:
        mezok = sor.split('\t')
        mezok += [''] * (len(oszlopok) - len(mezok))
        ki.append(dict(zip(oszlopok, mezok)))
    return ki


def tsv_sorok(utvonal, oszlopok):
    """A mérce egy naplótáblája sorszótárakként (a fejléc kötelezően `oszlopok`; eltérésnél MerceHiba). A modulon
    kívüli hívók (a hash-őr) ezt hívják, nem a belső `_tsv`-t (GK-02)."""
    return _tsv(utvonal, oszlopok)


def sor_hash(sor):
    return hashlib.sha256(sor.encode('utf-8')).hexdigest()[:16]


def kapu_mod(kapcsolo=HASH_OR_KAPCSOLO, gyoker=GYOKER):
    """Egy kapu módja a `adat/kapu_modok.tsv` szerint: `MOD_MUNKA` (`figyelmeztet`) vagy `MOD_KIADAS` (`bukik`).
    Hiányzó tábla vagy sor: kiadási mód. Ismeretlen mód érték vagy kétszer álló kapcsoló MerceHiba."""
    ut = os.path.join(gyoker, *KAPU_MODOK_TSV.split('/'))
    if not os.path.isfile(ut):
        return MOD_KIADAS
    talalt = [sor for sor in _tsv(ut, KAPU_MODOK_OSZLOPOK) if sor['kapcsolo'] == kapcsolo]
    if not talalt:
        return MOD_KIADAS
    if len(talalt) > 1:
        raise MerceHiba('%s: a kapcsoló kétszer áll (%s)' % (KAPU_MODOK_TSV, kapcsolo))
    if talalt[0]['mod'] not in KAPU_MOD_ALAK:
        raise MerceHiba('%s: ismeretlen mód (%s: %r)' % (KAPU_MODOK_TSV, kapcsolo, talalt[0]['mod']))
    return KAPU_MOD_ALAK[talalt[0]['mod']]


def _jegyzek_utvonalai(gyoker):
    """A jegyzék `utvonal` oszlopának útvonalai (`;`-vel tagolva); hiányzó vagy ismeretlen fejű jegyzéknél None."""
    ut = os.path.join(gyoker, *JEGYZEK_TSV.split('/'))
    if not os.path.isfile(ut):
        return None
    sorok = [s.split('\t') for s in _olvas(ut).decode('utf-8').split('\n') if s and not s.startswith('#')]
    if not sorok or 'utvonal' not in sorok[0]:
        return None
    i = sorok[0].index('utvonal')
    return {u.strip() for s in sorok[1:] if len(s) > i for u in s[i].split(';') if u.strip()}


def _van_adatsora(utvonal):  # ok: #1549
    """Igaz, ha a tábla létezik, és a `#`-sorokon, az üres sorokon és a fejlécen túl legalább egy adatsora van."""
    if not os.path.isfile(utvonal):
        return False
    return len([s for s in _olvas(utvonal).split(b'\n') if s.strip() and not s.startswith(b'#')]) > 1


def megszunt_utod(sor, sorok, gyoker=GYOKER):
    """A hiányzó bemenet utódja, ha a megszűnése ismert (`MEGSZUNT_BEMENET`) és teljes; különben None (a hiány HIBA)."""
    utod = MEGSZUNT_BEMENET.get((sor['b_id'], sor['utvonal']))
    if utod is None or not any((s['b_id'], s['utvonal']) == (sor['b_id'], utod) for s in sorok):
        return None
    jegyzek = _jegyzek_utvonalai(gyoker)
    if jegyzek is None or sor['utvonal'] in jegyzek or utod not in jegyzek:
        return None
    return utod if _van_adatsora(os.path.join(gyoker, *utod.split('/'))) else None


def hash_or(gyoker=GYOKER, mod=None):
    """A referencia és a mérce bemeneteinek hash-ellenőrzése. Kiadási módban eltérésnél MerceHiba a fájlok
    listájával; munka módban az eltérés nem hiba (l. `hash_or_reszletes`). Visszaadja az egyező sorok számát."""
    return hash_or_reszletes(gyoker, mod)[0]


def hash_or_reszletes(gyoker=GYOKER, mod=None):
    """(egyező sorok száma, [(b_id, útvonal, ok)] a megváltozott bemenetekről). `mod`: `MOD_MUNKA` / `MOD_KIADAS`;
    elhagyva a `kapu_mod` (a `adat/kapu_modok.tsv` `hash_or` sora). Kiadási módban a megváltozott bemenet MerceHiba; munka módban a lista
    nem üres, és a hívó figyelmeztet. A hiányzó fájl és a kivétel-sor mindkét módban hiba; az ismert megszűnés
    (`MEGSZUNT_BEMENET`) munka módban figyelmeztetés."""
    mod = kapu_mod(HASH_OR_KAPCSOLO, gyoker) if mod is None else mod
    if mod not in (MOD_MUNKA, MOD_KIADAS):
        raise MerceHiba('ismeretlen hash-őr mód: %r' % (mod,))
    elteres, megvaltozott = [], []
    sorok = _tsv(os.path.join(gyoker, *REFERENCIA_TSV.split('/')), REFERENCIA_OSZLOPOK)
    for sor in sorok:
        if sor['b_id'] in HASH_OR_KIVETEL:
            raise MerceHiba('a referencia-táblában a hash-őr kivétele áll (%s %s): a sor törlendő (N240)'
                            % (sor['b_id'], sor['utvonal']))
        teljes = os.path.join(gyoker, *sor['utvonal'].split('/'))
        if not os.path.isfile(teljes):
            utod = megszunt_utod(sor, sorok, gyoker)
            if utod is None:
                elteres.append('%s %s (hiányzik)' % (sor['b_id'], sor['utvonal']))
            elif mod == MOD_MUNKA:
                megvaltozott.append((sor['b_id'], sor['utvonal'], 'megszűnt, beolvadt: %s' % utod))
            else:
                elteres.append('%s %s (megszűnt, beolvadt: %s; a referencia-sor törlendő)'
                               % (sor['b_id'], sor['utvonal'], utod))
            continue
        if hashlib.sha256(_olvas(teljes)).hexdigest() != sor['sha256']:
            if mod == MOD_MUNKA:
                megvaltozott.append((sor['b_id'], sor['utvonal'], 'a hash eltér a referencia-táblától'))
            else:
                elteres.append('%s %s' % (sor['b_id'], sor['utvonal']))
    if elteres:
        raise MerceHiba('a mérce bemenete megváltozott: ' + '; '.join(elteres))
    return len(sorok) - len(megvaltozott), megvaltozott


def naplo_or(motivum, uj_konyvtar, gyoker=GYOKER):  # ok: #729
    """Az új generátor olvasási naplójának összevetése a referencia-táblával: minden olvasott fájlnak a
    táblában kell állnia, ugyanazzal a hash-sel. Hiányzó napló vagy eltérés MerceHiba. Visszaadja az
    összevetett fájlok számát."""
    ut = os.path.join(uj_konyvtar, NAPLO_FAJLNEV % motivum)
    if not os.path.isfile(ut):
        raise MerceHiba('hiányzik az új generátor olvasási naplója: %s' % ut)
    rogzitett = {sor['utvonal']: sor['sha256']
                 for sor in _tsv(os.path.join(gyoker, *REFERENCIA_TSV.split('/')), REFERENCIA_OSZLOPOK)}
    elteres, db = [], 0
    for sor in _tsv(ut, NAPLO_OSZLOPOK):
        if sor['utvonal'] == NEM_FAJL or sor['b_id'] in HASH_OR_KIVETEL:
            continue
        db += 1
        if sor['utvonal'] not in rogzitett:
            elteres.append('%s %s (nincs a referencia-táblában)' % (sor['b_id'], sor['utvonal']))
        elif rogzitett[sor['utvonal']] != sor['sha256']:
            elteres.append('%s %s (más tartalommal olvasva)' % (sor['b_id'], sor['utvonal']))
    if elteres:
        raise MerceHiba('az új generátor olvasott bemenete nincs rögzítve a mércében: ' + '; '.join(elteres))
    return db


_CIMSOR_RX = re.compile(r'^## (?!#)')
# Alblokkonként készülő szakaszok: amíg a szakasz minden alblokkja el nem készül. A „4. Szótári háttér” a 218a S3
# szeletétől az S8b-ig volt részleges (a pontjai több szeletben készültek; az utolsó a „Miért fontos ez a lelet” rés);
# az S8b óta egészben mérődik. A gépezet megmarad a későbbi, alblokkonként készülő szakaszokhoz.
RESZLEGES_SZAKASZOK = ()
_ALBLOKK_RX = re.compile(r'^(?:#{3,4} |<!-- GENERÁLT-VÉGE: )')


def alblokkok(sorok):
    """A szakasz alblokkjai: [(kulcs, sorok)]. Az alblokk a 3. vagy a 4. szintű címsornál, illetve a generált blokk
    záró jelölőjénél kezdődik; a kulcsa (a 3. szintű cím, a kezdősor), a szakasz eleje (None, None)."""
    ki, harmadik = [((None, None), [])], None
    for sor in sorok:
        if _ALBLOKK_RX.match(sor):
            if sor.startswith('### '):
                harmadik = sor
                ki.append(((harmadik, None), []))
            else:
                ki.append(((harmadik, sor), []))
        ki[-1][1].append(sor)
    return ki


def szakaszol(szoveg):  # ok: NINCS
    """A lap szakaszai a 2. szintű címsorok szerint: [(cím, sorok)]; az első a címsor előtti rész."""
    szakaszok = [(ELOSZO, [])]
    sorok = szoveg.split('\n')
    if sorok and sorok[-1] == '':
        sorok.pop()
    for sor in sorok:
        if _CIMSOR_RX.match(sor):
            szakaszok.append((sor[3:].strip(), []))
        szakaszok[-1][1].append(sor)
    return szakaszok


def sor_diff(regi, uj):
    """A két sorlista eltérései: [(régi sor vagy None, új sor vagy None)]."""
    ki = []
    illeszto = difflib.SequenceMatcher(a=regi, b=uj, autojunk=False)
    for muvelet, a1, a2, b1, b2 in illeszto.get_opcodes():
        if muvelet == 'equal':
            continue
        r, u = regi[a1:a2], uj[b1:b2]
        if muvelet == 'replace' and len(r) == len(u):
            ki.extend(zip(r, u))
        else:
            ki.extend((sor, None) for sor in r)
            ki.extend((None, sor) for sor in u)
    return ki


OK_KOTES = 'ok'


def _oldal_illik(minta, sor):
    """Az `ok` kötés egy oldala: `*` bármi, `-` nincs ilyen oldal, egyéb reguláris kifejezés a sorra."""
    if minta == '*':
        return True
    if minta == '-':
        return sor is None
    return sor is not None and bool(re.search(minta, sor))


def _illik(engedely, regi, uj):
    if engedely['kotes'] == 'sor':
        return (engedely['regi'] == (sor_hash(regi) if regi is not None else '-')
                and engedely['uj'] == (sor_hash(uj) if uj is not None else '-'))
    if engedely['kotes'] == 'minta':
        if regi is None or uj is None:
            return False
        minta = re.compile(engedely['regi'])
        return bool(minta.search(regi)) and minta.sub(engedely['uj'], regi) == uj
    if engedely['kotes'] == OK_KOTES:
        return _oldal_illik(engedely['regi'], regi) and _oldal_illik(engedely['uj'], uj)
    raise MerceHiba('ismeretlen kötés az engedélyfájlban: %r (%s)' % (engedely['kotes'], engedely['id']))


def osszevet(fajl, referencia_szoveg, uj_szoveg, engedelyek, teljes=False):
    """Egy nézet összevetése. Visszaad: (szakasz-jelentések, engedély nélküli diff-sorok, használat).

    A szakasz-jelentés: (cím, állapot, diff-sorok száma, engedély nélküliek száma)."""
    regi = dict(szakaszol(referencia_szoveg))
    uj_szakaszok = [(c, s) for c, s in szakaszol(uj_szoveg) if s or c != ELOSZO]
    uj = dict(uj_szakaszok)
    hasznalat = {e['id']: 0 for e in engedelyek}
    jelentes, engedely_nelkul = [], []
    for cim, regi_sorok in szakaszol(referencia_szoveg):
        if cim not in uj:
            if cim == ELOSZO and not teljes:
                continue
            jelentes.append((cim, 'BUKÁS: hiányzik' if teljes else 'nincs kész', len(regi_sorok) if teljes else 0,
                             len(regi_sorok) if teljes else 0))
            if teljes:
                engedely_nelkul.extend((fajl, cim, sor, None) for sor in regi_sorok)
            continue
        nincs_kesz = 0
        if cim in RESZLEGES_SZAKASZOK and not teljes:
            kesz = {kulcs for kulcs, _sorok in alblokkok(uj[cim])}
            regi_al = alblokkok(regi_sorok)
            nincs_kesz = sum(1 for kulcs, _sorok in regi_al if kulcs not in kesz)
            regi_sorok = [sor for kulcs, sorok in regi_al if kulcs in kesz for sor in sorok]
        diff = sor_diff(regi_sorok, uj[cim])
        kint = 0
        for regi_sor, uj_sor in diff:
            jeloltek = [e for e in engedelyek
                        if e['fajl'] == fajl and e['szakasz'] in (cim, '*') and _illik(e, regi_sor, uj_sor)]
            # a soronkénti (`sor`, `minta`) kötés előbb; az okonkénti (`ok`) csak a többire (D19)
            illok = [e for e in jeloltek if e['kotes'] != OK_KOTES] or jeloltek
            if len(illok) == 1:
                hasznalat[illok[0]['id']] += 1
            else:
                kint += 1
                engedely_nelkul.append((fajl, cim, regi_sor, uj_sor))
        allapot = 'egyezik' if not diff else ('engedéllyel' if not kint else 'BUKÁS')
        if nincs_kesz:
            allapot += ' (részleges: %d alblokk nincs kész)' % nincs_kesz
        jelentes.append((cim, allapot, len(diff), kint))
    for cim, sorok in uj_szakaszok:
        if cim not in regi:
            jelentes.append((cim, 'BUKÁS: a referenciában nincs ilyen szakasz', len(sorok), len(sorok)))
            engedely_nelkul.extend((fajl, cim, None, sor) for sor in sorok)
    return jelentes, engedely_nelkul, hasznalat


def _fejlec(utvonal):
    """A tábla fejléce (az első nem megjegyzés sor), tuple-ként; üres táblánál MerceHiba."""
    for sor in _olvas(utvonal).decode('utf-8').split('\n'):
        if sor and not sor.startswith('#'):
            return tuple(sor.split('\t'))
    raise MerceHiba('%s: nincs fejlécsor' % utvonal)


def _bemeneti_reteg():
    """A `lapgen.bemenet` csomag (lusta import: a modul szkriptként is fut, ilyenkor az `eszkozok/` nincs a keresési úton)."""
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    from lapgen import bemenet
    from lapgen.bemenet import hibaok
    return bemenet, hibaok


def hibaok_tabla(gyoker=GYOKER):
    """A hibaok-tábla repó-relatív útvonala a lapgen jegyzékéből (B83); hiányzó jegyzék vagy jegyzéksor MerceHiba."""
    bemenet, _ = _bemeneti_reteg()
    try:
        return bemenet.Bemenet(gyoker).egy_utvonal('B83')
    except bemenet.BemenetHiba as hiba:
        raise MerceHiba('a hibaok-tábla (B83) nem áll a lapgen jegyzékében: %s' % hiba)


def hibaok_azonositok(gyoker=GYOKER):
    """Az `adat/hibaokok.tsv` `ok_id`-jai (az új engedélyséma FK-ja); hiányzó tábla MerceHiba. A táblát a lapgen
    jegyzékének B83 során át olvassa (`bemenet.hibaok.b83_hibaok_azonositok`)."""
    bemenet, hibaok = _bemeneti_reteg()
    try:
        return set(hibaok.b83_hibaok_azonositok(bemenet.Bemenet(gyoker)))
    except bemenet.BemenetHiba as hiba:
        raise MerceHiba('a hibaok-tábla (B83) nem olvasható (hiányzik, vagy hibás a fejléce, ill. egy sora): az új sémájú '
                        'engedély okhoz kötött (%s)' % hiba)


def engedelyek_betolt(gyoker=GYOKER):
    """Az engedélyfájl sorai. Két séma (F241-K57): a régi (`ENGEDELY_OSZLOPOK`, `sor`/`minta`/`ok` kötés) változatlanul;
    az új (`ENGEDELY_OSZLOPOK_UJ`) csak `minta` és `ok` kötést enged, és minden sor `ok_id`-ja az `adat/hibaokok.tsv`-ben
    áll (FK). Az új sémájú sor `ok` kulcsa az `ok_id` (a jelentés és a régi hívók egységesen olvassák)."""
    utvonal = os.path.join(gyoker, *ENGEDELY_TSV.split('/'))
    if not os.path.isfile(utvonal):
        return []
    fej = _fejlec(utvonal)
    if fej == ENGEDELY_OSZLOPOK_UJ:
        sorok = _tsv(utvonal, ENGEDELY_OSZLOPOK_UJ)
        okok = hibaok_azonositok(gyoker) if sorok else set()
        for sor in sorok:
            if sor['kotes'] not in UJ_KOTESEK:
                raise MerceHiba('%s: az új sémában a kötés csak %s lehet, nem %r (%s)'
                                % (ENGEDELY_TSV, '/'.join(UJ_KOTESEK), sor['kotes'], sor['id']))
            if sor['ok_id'] not in okok:
                raise MerceHiba('%s: ismeretlen ok_id (%r, %s): nincs a %s-ben'
                                % (ENGEDELY_TSV, sor['ok_id'], sor['id'], hibaok_tabla(gyoker)))
            sor['ok'] = sor['ok_id']
    else:
        sorok = _tsv(utvonal, ENGEDELY_OSZLOPOK)
    for sor in sorok:
        sor['elvart_db'] = int(sor['elvart_db'])
    return sorok


def meres(motivum, uj_konyvtar, gyoker=GYOKER, teljes=False, hash_ellenorzes=True, hash_mod=None):
    """A teljes mérés egy motívumra. Visszaad egy szótárt a jelentéshez; a `bukas` kulcs a végeredmény."""
    figyelmeztetes = []
    if hash_ellenorzes:
        figyelmeztetes = hash_or_reszletes(gyoker, hash_mod)[1]
        naplo_or(motivum, uj_konyvtar, gyoker)
    engedelyek = engedelyek_betolt(gyoker)
    hasznalat = {e['id']: 0 for e in engedelyek}
    jelentesek, engedely_nelkul = {}, []
    for nezet in NEZETEK:
        fajlnev = '%s_%s.md' % (motivum, nezet)
        uj_ut = os.path.join(uj_konyvtar, fajlnev)
        if not os.path.isfile(os.path.join(gyoker, REFERENCIA_KONYVTAR, fajlnev)):
            if os.path.isfile(uj_ut):
                raise MerceHiba('az új lapnak nincs referenciája: %s' % fajlnev)
            continue
        if not os.path.isfile(uj_ut):
            if teljes:
                raise MerceHiba('hiányzik az új lap: %s' % uj_ut)
            continue
        referencia = _olvas(os.path.join(gyoker, REFERENCIA_KONYVTAR, fajlnev)).decode('utf-8')
        jel, kint, haszn = osszevet(nezet, referencia, _olvas(uj_ut).decode('utf-8'), engedelyek, teljes)
        jelentesek[nezet] = jel
        engedely_nelkul.extend(kint)
        for azonosito, db in haszn.items():
            hasznalat[azonosito] += db
    kesz_szakaszok = {(nezet, cim) for nezet, jel in jelentesek.items() for cim, allapot, _d, _k in jel
                      if allapot != 'nincs kész'}
    engedely_hiba = []
    for e in engedelyek:
        erintett = teljes or any(n == e['fajl'] and (e['szakasz'] in (c, '*')) for n, c in kesz_szakaszok)
        if erintett and hasznalat[e['id']] != e['elvart_db']:
            engedely_hiba.append((e['id'], e['elvart_db'], hasznalat[e['id']]))
    return {
        'jelentesek': jelentesek,
        'engedely_nelkul': engedely_nelkul,
        'hasznalat': hasznalat,
        'engedely_hiba': engedely_hiba,
        'bukas': bool(engedely_nelkul or engedely_hiba),
        'hash_figyelmeztetes': figyelmeztetes,
    }


def jelentes_szoveg(eredmeny):
    sorok = ['FIGYELMEZTETÉS (munka mód, 218c): %s eltér (%s %s)' % (u, b, ok)
             for b, u, ok in eredmeny.get('hash_figyelmeztetes', ())]
    for nezet, jel in eredmeny['jelentesek'].items():
        sorok.append('== %s' % nezet)
        for cim, allapot, diff_db, kint in jel:
            sorok.append('  %-60s %-12s diff-sor: %d, engedély nélkül: %d' % (cim[:60], allapot, diff_db, kint))
    if eredmeny['hasznalat']:
        sorok.append('== engedélysorok (tényleges / elvárt)')
        hibas = {h[0] for h in eredmeny['engedely_hiba']}
        for azonosito, db in sorted(eredmeny['hasznalat'].items()):
            sorok.append('  %s: %d%s' % (azonosito, db, '  ← ELTÉR' if azonosito in hibas else ''))
    for azonosito, elvart, tenyleges in eredmeny['engedely_hiba']:
        sorok.append('BUKÁS: a(z) %s engedélysor elvárt darabszáma %d, a tényleges %d' % (azonosito, elvart, tenyleges))
    sorok.append('EREDMÉNY: %s (engedély nélküli diff-sor: %d)' % (
        'BUKÁS' if eredmeny['bukas'] else 'RENDBEN', len(eredmeny['engedely_nelkul'])))
    return '\n'.join(sorok)


def reszletes_szoveg(eredmeny):
    """Az engedély nélküli diff-sorok teljes listája (fájlba, nem a konzolra)."""
    sorok = []
    for fajl, cim, regi, uj in eredmeny['engedely_nelkul']:
        sorok.append('@@ %s | %s' % (fajl, cim))
        sorok.append('- [%s] %s' % (sor_hash(regi) if regi is not None else '-', regi if regi is not None else ''))
        sorok.append('+ [%s] %s' % (sor_hash(uj) if uj is not None else '-', uj if uj is not None else ''))
    return '\n'.join(sorok) + '\n'


# --- A 8.2/1 független számlálói ----------------------------------------------------------------------------------
# A lapon kimondott számok összevetése a regresszió saját, egyszerű számlálásával az adattáblákból (nem a generátor
# kódjával). A számok a kész lap szövegéből jönnek (a mondatok alakja a sablontáblából), a számlálás a táblákból,
# `split('\t')`-vel.

ELOFORDULAS_TSV = 'adat/elofordulasok.tsv'
JELOLT_TSV = 'adat/jeloltek.tsv'
BLOKK_TSV = 'naplok/F123_teljesseg_%s_blokkok.tsv'
MERES_TSV = 'naplok/F123_teljesseg_%s.tsv'
KONYV_TSV = 'konkordancia/Konyv_normalizalo_tabla.tsv'
TAHOT_TSV = 'konkordancia/TAHOT_kivonat.tsv'
TSK_TSV = 'konkordancia/TSK_kereszthivatkozasok.tsv'
MEGFELELTETES_TSV = 'konkordancia/Karoli_versmegfeleltetes.tsv'
KAROLI_KH_TSV = 'konkordancia/Karoli_KH_javitott.tsv'
LXX_KONYVTAR = 'konkordancia/LXX_OS'
LXX_DONTES_TSV = 'adat/lxx_dontesek.tsv'
LXX_MINUSZ = 'lxx_minusz'
# Az 5. szakasz összegsora (O89, a Z16 óta): „*Összesen: 13 egyező, 2 azonos szócsaládba tartozó és 1 görög
# megfelelő nélküli eset, továbbá 20 eset, ahol a görög szó …*”, utána a függőben maradt és a számozás miatt nem
# párosított eset egy vagy két mondatban; a nullás tag elmarad (a hiányzó tag 0). A tagokat a sablontábla
# `s5.osszesites.eset.*` sorai szerint tagonként keresi (a tag szövegében vessző is lehet, az integrátori átolvasás #90).
_OSSZESITES_RX = re.compile(r'\*Összesen: ([^*\n]+?\.)')
_MEGALLAPITOTT_RX = re.compile(r'Ezek (\d+) ószövetségi versében')
SABLON_TSV = 'adat/lapgen_sablonok.tsv'
# a számláló neve → a sablon kulcsa (az esetfajta; a régi „Összesítés: egyező=…” alak nevei a jelentésben maradnak)
_LXX_TAG = (('egyező', 's5.osszesites.eset.egyezo'), ('ugyanaz a szócsalád', 's5.osszesites.eset.szocsalad'),
            ('eltérő', 's5.osszesites.eset.eltero'), ('pár nélkül', 's5.osszesites.eset.nincs_par'),
            ('LXX-minusz', 's5.osszesites.eset.minusz'))
_LXX_KULON = (('függőben', 's5.osszesites.fuggoben'), ('számozás miatt', 's5.osszesites.szamozas'),
              ('szó nélküli vers', 's5.osszesites.nincs_szo'),
              ('szó nélküli vers', 's5.osszesites.nincs_szo.egy_szo'))
# az 1.3 tábla sorai (a Z16 óta az összeadó mondat helyett, Z13 O20): név → a sablon kulcsa; a „Döntésre vár” sor
# csak nem nulla értékkel áll (a hiányzó sor 0)
_DONTESI_UT_SOR = (('megvizsgált', 'd13.osszes.nev'), ('csoport', 'd13.csoport.nev'), ('egyen', 'd13.egyen.nev'),
                   ('bent', 'd13.bent.nev'), ('nyitva', 'd13.nyitva.nev'))
# A független számlálás ismert, döntésre váró eltérései (motívum, számláló) → a nyitott tétel: a sor „ELTÉR (ismert)”
# jelzést kap, és nem buktat. Csak a megnevezett számra és értékpárra szól (más eltérés BUKÁS marad). Üres: az
# egyetlen tétele (N196) szerkesztői döntéssel (2026-11-23, részenként) megszűnt.
ISMERT_ELTERES = {}
TSK_KUSZOB = 15   # egyezik a `konfig.TSK_SZAVAZAT_KUSZOB` értékével (a régi Votes ≥ 15)
# a 6. szakasz hatókör-mondata (`s6.hatokor`, a Z16 óta)
_KH_RX = re.compile(r'A motívum (\d+) helye közül (\d+) helyhez összesen (\d+) utalás')
OSZ_KONYVEK_SZAMA = 39
_TARTOMANY_RX = re.compile(r'(.+ \d+):(\d+)[-–](\d+)$')
_CSOPORT_RX = re.compile(r'blokk-(?:kizárás|sor)[^:|]*:\s*(\d+) vers')
_LISTA_RX = re.compile(r'\b(blokk|osztaly)=([^),\s]+)')
_HALO_RX = re.compile(r'halo=(\w+)')
_SZAM = r'(\d[\d\u00a0 ]*)'
_OSZ_VERSEK_RX = re.compile(r'A motívum ószövetségi helyei (\d+) versre terjednek')
_IGE_VERSEK_RX = re.compile(r'amelyekben az ige a héber szövegben áll \((\d+) vers\)')
_TABLA_HELY_RX = re.compile(r'^\| \[([^\]]+)\]\(#ige-')


def _sablon(gyoker, kulcs):
    """A sablontábla egy mondata (a lap szövegének mintája; a számot a számláló maga számolja)."""
    for r in _tabla_sorai(os.path.join(gyoker, SABLON_TSV)):
        if r['kulcs'] == kulcs:
            return r['mondat']
    raise KeyError('%s: nincs a sablontáblában' % kulcs)


def _dontesi_ut_tabla(gyoker, szoveg):
    """Az 1.3 tábla számai ({név: szám}); None, ha a tábla nem áll a lapon (a „Döntésre vár” sor hiánya 0)."""
    ertek = {}
    for nev, kulcs in _DONTESI_UT_SOR:
        m = re.search(r'^\| ' + re.escape(_sablon(gyoker, kulcs)) + r' \| \*\*' + _SZAM + r'\*\* \|', szoveg, re.M)
        if m:
            ertek[nev] = _szam(m.group(1))
    if set(ertek) < {'megvizsgált', 'csoport', 'egyen', 'bent'}:
        return None
    ertek.setdefault('nyitva', 0)
    return ertek


def _sablon_minta(gyoker, kulcs, **nevek):
    """Egy sablonmondat regex-mintája: a megnevezett paraméterek helyén számcsoport (a nevük szerint)."""
    minta = re.escape(_sablon(gyoker, kulcs))
    for nev in nevek:
        minta = minta.replace(re.escape('{%s}' % nev), r'(?P<%s>\d+)' % nev)
    return minta


def _lxx_osszesites(gyoker, szoveg):
    """Az 5. szakasz összegsorának számai ({név: szám}, a hiányzó tag 0); None, ha a sor nem áll a lapon.
    Ismeretlen tag (szám, amelyet egyik tag sem fed) ValueError."""
    m = _OSSZESITES_RX.search(szoveg)
    if not m:
        return None
    sor = m.group(1)
    ertek = {nev: 0 for nev, _k in _LXX_TAG + _LXX_KULON}
    fedett = 0
    for nev, kulcs in _LXX_TAG:
        m2 = re.search(r'(?<![\d\w])' + _sablon_minta(gyoker, kulcs, n=1), sor)
        if m2:
            ertek[nev] = int(m2.group('n'))
            fedett += 1
    if fedett != len(re.findall(r'\d+', sor)):
        raise ValueError('5.: ismeretlen tag az összegsorban: %r' % sor)
    egyutt = re.search(_sablon_minta(gyoker, 's5.osszesites.fuggoben_szamozas', f=1, s=1), szoveg)
    if egyutt:
        ertek['függőben'], ertek['számozás miatt'] = int(egyutt.group('f')), int(egyutt.group('s'))
    for nev, kulcs in _LXX_KULON[2:] if egyutt else _LXX_KULON:
        m3 = re.search(_sablon_minta(gyoker, kulcs, n=1), szoveg)
        if m3:
            ertek[nev] = int(m3.group('n'))
    return ertek


def _szam(szoveg):
    return int(re.sub(r'\D', '', szoveg))


def _tabla_sorai(utvonal):
    """Egy tábla sorai szótárként (a fejléc az első nem megjegyzés sor), `split('\\t')`-vel."""
    sorok = [s for s in _olvas(utvonal).decode('utf-8').split('\n') if s and not s.startswith('#')]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]


def _versek(kod):
    m = _TARTOMANY_RX.match(kod.strip())
    if m and int(m.group(2)) <= int(m.group(3)):
        return ['%s:%d' % (m.group(1), v) for v in range(int(m.group(2)), int(m.group(3)) + 1)]
    return [kod.strip()]


def _szakasz_szovege(lap, sorszam):  # ok: NINCS
    kezd = lap.find('\n## %d. ' % sorszam)
    if kezd < 0:
        return ''
    veg = lap.find('\n## ', kezd + 1)
    return lap[kezd:veg if veg >= 0 else len(lap)]


def _szamolt_dontesi_ut(motivum, gyoker, bent):  # ok: DT757, DT1333
    """(csoport, egyen, nyitva) a döntésnaplóból és a csoportlistából: minden vers egyszer számít; a két csoportban
    is álló vers az előbb álló csoportnál; az egyenként elbírált vers, ha a motívumhoz tartozik, nem számít."""
    jeloltek = [r for r in _tabla_sorai(os.path.join(gyoker, JELOLT_TSV))
                if r['id'] == motivum and r.get('jelolt_tipus') == 'elofordulas'
                and r['dontes'] in ('elutasítva', 'nyitva')
                and ' | elvetett_utalas=' not in r['forras_kereses']]   # igazolatlan utalás: nem vizsgált hely
    blokk_ut = os.path.join(gyoker, BLOKK_TSV % motivum)
    lista = _tabla_sorai(blokk_ut) if os.path.isfile(blokk_ut) else []
    kulon = {r['igehely'] for r in jeloltek
             if 'külön sor' in r['forras_kereses'] and not _CSOPORT_RX.search(r['forras_kereses'].split(' | ')[0])}
    latott, csoport, nyitva = set(), 0, 0
    egyen = {}
    for r in jeloltek:
        m = _CSOPORT_RX.search(r['forras_kereses'].split(' | ')[0])
        if m is None:
            for v in _versek(r['igehely']):
                if v not in bent:
                    egyen.setdefault(v, set()).add(r['dontes'])
            continue
        n = int(m.group(1))
        lk, hk = _LISTA_RX.search(r['forras_kereses']), _HALO_RX.search(r['forras_kereses'])
        tagok = None
        if lk and lista:
            tagok = sorted({s['igehely'] for s in lista if s.get(lk.group(1)) == lk.group(2)
                            and (hk is None or 'halo' not in s or s['halo'] == hk.group(1))} - kulon)
            if len(tagok) != n:
                tagok = None
        uj = n if tagok is None else len([t for t in tagok if t not in latott])
        if tagok is not None:
            latott.update(tagok)
        if r['dontes'] == 'nyitva':
            nyitva += uj
        else:
            csoport += uj
    nyitva += sum(1 for d in egyen.values() if 'nyitva' in d)
    meres_ut = os.path.join(gyoker, MERES_TSV % motivum)
    meres = {r['igehely'] for r in _tabla_sorai(meres_ut)} if os.path.isfile(meres_ut) else None
    mind = [r for r in _tabla_sorai(os.path.join(gyoker, JELOLT_TSV))
            if r['id'] == motivum and r.get('jelolt_tipus') == 'elofordulas']
    tagok = hivatkozott_tagok(lista, (hivatkozas(r['forras_kereses']) for r in mind))
    nyitva += len(dontes_nelkul(meres, [r['igehely'] for r in mind] + list(bent), tagok, _versek))
    return csoport, sum(1 for d in egyen.values() if 'nyitva' not in d), nyitva


def _szamolt_kh(gyoker, helyek):  # ok: DT650
    """(hány helyről van utalás, az utalások száma) a TSK-ból (legalább `TSK_KUSZOB` szavazat, a Károli-vers
    KJV-kulcsán, a célvers Károli-megfelelőinként) és a Károli-KH javított táblájának megerősített soraiból; a
    tartomány-igehely nem vizsgálható."""
    konyv = {r['Magyar rövidítés']: r['STEPBible-rövidítés'] for r in _tabla_sorai(os.path.join(gyoker, KONYV_TSV))}
    megf = {r['igehely_karoli']: r['igehely_kjv'] for r in _tabla_sorai(os.path.join(gyoker, MEGFELELTETES_TSV))}
    kjv_karoli = {}
    for karoli, kjv in megf.items():
        kjv_karoli.setdefault(karoli.rsplit(' ', 1)[0] + ' ' + kjv, []).append(karoli)
    tsk = {}
    for r in _tabla_sorai(os.path.join(gyoker, TSK_TSV)):
        tsk.setdefault(r['Igehely'], []).append((r['Kapcsolódó igehely'], int(r['Votes'] or 0)))
    kh = {}
    for r in _tabla_sorai(os.path.join(gyoker, KAROLI_KH_TSV)):
        if r['szint'] == 'megerositett':
            kh.setdefault(r['igehely'], set()).add(r['kapcsolodo'])
    van, osszes = 0, 0
    for hely in helyek:
        if _TARTOMANY_RX.match(hely):
            continue
        konyvnev, fv = hely.rsplit(' ', 1)
        kjv = konyvnev + ' ' + megf.get(hely, fv)
        n = 0
        if hely in kjv_karoli.get(kjv, [hely]):
            n += sum(max(1, len(kjv_karoli.get(cel, [cel]))) for cel, sz in tsk.get(kjv, ()) if sz >= TSK_KUSZOB)
        n += len(kh.get('%s.%s' % (konyv[konyvnev], fv.replace(':', '.')), ()))
        osszes += n
        van += 1 if n else 0
    return van, osszes


def _lxx_egyezo(gyoker, versek, gorog):
    """Az ószövetségi versek közül azok, amelyeknek Septuaginta-szövegében a motívum valamely görög Strong-száma áll
    (a Septuaginta könyvenkénti fájljai, a Károli-kulcson; a generátor kódja nélkül)."""
    ki = set()
    for nev in sorted(os.listdir(os.path.join(gyoker, *LXX_KONYVTAR.split('/')))):
        if not nev.endswith('.tsv'):
            continue
        fej = None
        for sor in _olvas(os.path.join(gyoker, *LXX_KONYVTAR.split('/'), nev)).decode('utf-8').split('\n'):
            if not sor or sor.startswith('#'):
                continue
            mezok = sor.split('\t')
            if fej is None:
                fej = mezok
                if 'igehely_karoli' not in fej or 'strong' not in fej:
                    break          # a könyvtár segédtáblája, nem szövegkönyv
                k, s = fej.index('igehely_karoli'), fej.index('strong')
                continue
            if len(mezok) > s and mezok[k] in versek and re.sub(r'\D', '', mezok[s]) \
                    and int(re.sub(r'\D', '', mezok[s])) in gorog:
                ki.add(mezok[k])
    return ki


def szamlalok(motivum, uj_konyvtar, gyoker=GYOKER):
    """A 8.2/1 számlálói: [(név, a lapon, számolva)]; a lapon nem álló szám None (a mondat a lapon nem szerepel)."""
    lap = _olvas(os.path.join(uj_konyvtar, '%s_TUDOMANYOS.md' % motivum)).decode('utf-8')
    elof = [r for r in _tabla_sorai(os.path.join(gyoker, ELOFORDULAS_TSV)) if r['id'] == motivum]
    osz = {r['Magyar rövidítés'] for r in _tabla_sorai(os.path.join(gyoker, KONYV_TSV))[:OSZ_KONYVEK_SZAMA]}
    ki = []
    # az igehelyek halmaza: a 2. szakasz táblája és az előfordulás-tábla
    helyek = [m.group(1) for m in (_TABLA_HELY_RX.match(s) for s in _szakasz_szovege(lap, 2).split('\n')) if m]
    ki.append(('előfordulás-sorok (2. szakasz)', len(helyek), len(elof)))
    ki.append(('az igehelyek halmaza egyezik (2. szakasz)', int(sorted(helyek) == sorted(r['igehely'] for r in elof)),
               1))
    # a Döntési út összeadása
    bent = []
    for r in elof:
        bent.extend(v for v in _versek(r['igehely']) if v not in bent)
    t = _dontesi_ut_tabla(gyoker, _szakasz_szovege(lap, 1))
    csoport, egyen, nyitva = _szamolt_dontesi_ut(motivum, gyoker, set(bent))
    lapon = [t[k] for k in ('bent', 'csoport', 'egyen', 'megvizsgált', 'nyitva')] if t else [None] * 5
    for nev, a, b in zip(('motívum versei (1.)', 'csoportosan kizárva (1.)', 'egyenként elutasítva (1.)',
                          'megvizsgált versek (1.)', 'döntés nélkül (1.)'),
                         lapon, (len(bent), csoport, egyen, len(bent) + csoport + egyen + nyitva, nyitva)):
        ki.append((nev, a, b))
    # a kereszthivatkozások: hány helyről van utalás, és összesen hány
    m = _KH_RX.search(_szakasz_szovege(lap, 6))
    van, osszes = _szamolt_kh(gyoker, [r['igehely'] for r in elof])
    ki.append(('KH: helyek utalással (6.)', int(m.group(2)) if m else None, van))
    ki.append(('KH: utalások összesen (6.)', int(m.group(3)) if m else None, osszes))
    # az LXX-összesítés: a motívum ószövetségi versei
    osz_versek = [v for v in bent if v.rsplit(' ', 1)[0] in osz]
    m = _OSZ_VERSEK_RX.search(_szakasz_szovege(lap, 5))
    ki.append(('ószövetségi versek (5.)', int(m.group(1)) if m else None, len(osz_versek)))
    # az LXX-összesítés részei (N238): az egyező versek (a Septuaginta-versben a motívum görög szava) és az LXX-minusz
    # (a döntéstábla sora) saját számlálással; az összesítés összege a motívum ószövetségi verseinek száma. A „szócsalád”
    # felosztás a generátor szótő-algoritmusa: azt a számláló nem ismétli meg, csak a megállapított versek számának
    # azonosságát méri a lap saját összesítésével (egyező + szócsalád + eltérő)
    otodik = _szakasz_szovege(lap, 5)
    ertek = _lxx_osszesites(gyoker, otodik)
    if ertek is not None:
        ki.append(('LXX: az összesítés összege (5.)', sum(ertek.values()), len(osz_versek)))
        gorog = {int(t[1:]) for r in elof for t in re.findall(r'\bG\d{1,4}\b', r['strong'] + ' ' + r['gerinc_elem'])}
        egyezo = _lxx_egyezo(gyoker, set(osz_versek), gorog)
        ki.append(('LXX: egyező versek (5.)', ertek.get('egyező'), len(egyezo)))
        minusz = {r['igehely'] for r in _tabla_sorai(os.path.join(gyoker, LXX_DONTES_TSV))
                  if r['tipus'].strip() == LXX_MINUSZ and r['igehely'] in osz_versek and r['igehely'] not in egyezo}
        ki.append(('LXX: LXX-minusz (5.)', ertek.get('LXX-minusz'), len(minusz)))
        m2 = _MEGALLAPITOTT_RX.search(otodik)
        if m2:
            ki.append(('LXX: megállapított = egyező + szócsalád + eltérő + LXX-minusz (5.)', int(m2.group(1)),
                       ertek['egyező'] + ertek['ugyanaz a szócsalád'] + ertek['eltérő'] + ertek['LXX-minusz']))
    # a szópár-lánc: a szópár első (ige) tagja a héber szövegben
    par = next((r['gerinc_elem'].split('+')[0] for r in elof if '+' in r.get('gerinc_elem', '')), None)
    m = _IGE_VERSEK_RX.search(_szakasz_szovege(lap, 9))
    if par is not None or m is not None:
        tahot = {}
        if par is not None:
            halmaz = set(osz_versek)
            for s in _olvas(os.path.join(gyoker, TAHOT_TSV)).decode('utf-8').split('\n')[1:]:
                mezok = s.split('\t')
                if len(mezok) > 1 and mezok[0] in halmaz and mezok[1] == par:
                    tahot[mezok[0]] = True
        ki.append(('a szópár igéje a héber szövegben (9.)', int(m.group(1)) if m else None, len(tahot)))
    return ki


def szamlalo_jelentes(sorok, motivum=None):
    ki, hiba = [], False
    for nev, lapon, szamolt in sorok:
        if lapon is None:
            ki.append('  %-45s a lapon nem áll · számolva: %d' % (nev, szamolt))
            continue
        jo = lapon == szamolt
        ismert = None if jo else ISMERT_ELTERES.get((motivum, nev, lapon, szamolt))
        hiba = hiba or (not jo and ismert is None)
        ki.append('  %-45s lapon: %d · számolva: %d%s' % (
            nev, lapon, szamolt, '' if jo else ('  ← ELTÉR (ismert: %s)' % ismert if ismert else '  ← ELTÉR')))
    ki.append('SZÁMLÁLÓK: %s' % ('BUKÁS' if hiba else 'RENDBEN'))
    return '\n'.join(ki), hiba


def main(argv=None):
    p = argparse.ArgumentParser(description='Az új lap összevetése a referenciával')
    p.add_argument('--id', required=True)
    p.add_argument('--uj', required=True, help='az új generátor kimeneti könyvtára')
    p.add_argument('--teljes', action='store_true', help='a hiányzó szakasz is BUKÁS (teljes lap)')
    p.add_argument('--reszletes', help='az engedély nélküli diff-sorok ebbe a fájlba kerülnek')
    p.add_argument('--hash-mod', '--mod', dest='hash_mod', choices=(MOD_MUNKA, MOD_KIADAS), default=None,
                   help='a hash-őr módja (alap: a kapcsolótábla hash_or sora); munka módban az eltérés figyelmeztetés')
    p.add_argument('--hash-or-nelkul', action='store_true', help='csak fejlesztés közben: a hash-őr kihagyása')
    p.add_argument('--szamlalok', action='store_true',
                   help='csak a 8.2/1 független számlálói (a referencia-diff nélkül; a második mintalap mércéje)')
    a = p.parse_args(argv)
    if a.szamlalok:
        szoveg, hiba = szamlalo_jelentes(szamlalok(a.id, a.uj), a.id)
        print(szoveg)
        return 1 if hiba else 0
    try:
        eredmeny = meres(a.id, a.uj, teljes=a.teljes, hash_ellenorzes=not a.hash_or_nelkul, hash_mod=a.hash_mod)
    except MerceHiba as hiba:
        print('A MÉRCE NEM FUTTATHATÓ: %s' % hiba)
        return 2
    print(jelentes_szoveg(eredmeny))
    if a.reszletes:
        with open(a.reszletes, 'w', encoding='utf-8', newline='\n') as f:
            f.write(reszletes_szoveg(eredmeny))
    return 1 if eredmeny['bukas'] else 0


if __name__ == '__main__':
    sys.exit(main())
