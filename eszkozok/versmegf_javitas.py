"""F117 (VERSMEGF_JAVITAS): a konkordancia/Karoli_versmegfeleltetes.tsv A–D′ osztályú javítása (DT-F117a–e).

A szabály egy helyen él (F91-minta, DT-F117a): a verziózott kézi bemenet a konkordancia/Karoli_versmegfeleltetes_javitas.tsv,
ez a modul alkalmazza. A naplok/KAROLI_KK4_tabla_veglegesit.py az F91-javítás (eszkozok/f91_versmegf_javit.py) UTÁN
importálja és a `javit()`-ot hívja.

A `javit(sorok)`:
  * a bemenet minden sorát alkalmazza: ha a Károli-versnek van sora a táblában, felülírja (`felulir`), ha nincs, pótolja (`potol`);
    a tábla `forras` mezője `szoveg_osszevetes_f117`, a `megjegyzes` a bemenetéből jön (benne a felülírt sor régi értéke);
  * a sorokat a KK4 rendezése szerint (az `igehely_karoli` karakterlánc-sorrendje) illeszti be;
  * a fejlécbe F91-mintájú jegyzetsort tesz (a szabály rögzített dátumával; idempotens);
  * HALMAZ-ŐR (`halmaz_or`, F117.8 (8)): a KÉSZ kimeneti sorokat függetlenül újraolvassa és a bemeneti táblával veti
    össze: a javító kulcsokon kívül minden adatsor bájtra azonos, sor nem törlődik, idegen kulcs nem jelenik meg, a
    nem-F117 fejlécsorok és az oszlopfej változatlan; eltérésnél HalmazOrHiba (megállás, a tábla nem íródik ki);
  * üres sor a tábla belsejében: kimondott hiba (UresSorHiba); a záró üres sor (a fájlvégi sorvég) megengedett.
A bemenet ellenőrzése (`betolt`): 7 oszlop; egyedi kulcs; `forras` = szoveg_osszevetes_f117 vagy macula_mt_f146; osztály-szabály
(DT-F117b, DT-F117e): KJV: igehely_kjv = Károli-szám, igehely_mt üres; MT: igehely_mt = Károli-szám ≠ igehely_kjv; KEZI:
igehely_kjv ≠ Károli-szám, kitöltött igehely_mt ≠ Károli-szám (új kombináció, DT-F117e); `;`-os KJV-érték nincs (DT-F91c).
F146 (DT398): a `forras=macula_mt_f146` sorokban a KEZI a Károli = KJV ≠ MT esetet is jelenti (a Jóel 2:28–3:21 → MT 3:1–4:21):
kitöltött igehely_mt ≠ Károli-szám, az igehely_kjv lehet a Károli-szám. Az F146-soroknak saját fejléc-jegyzetük van.

F241 (KI23.13): a versszám-javítás (`forras=ket_tanu_f241`) NEM a javítótáblában él, hanem kizárólag a fő táblában, a
naplok/BEOLVASZTAS/versszam/naplo.tsv csere-naplóval. A `naplo_or(sorok)` a kész táblát ellenőrzi (tábla = javítótábla +
napló): (a) a javítótábla minden sora áll, kivéve amit élő naplósor ír; (b) minden élő (vissza nem vont) naplósor `uj`
értéke áll a cellában; (c) a `ket_tanu_f241` sorok halmaza pontosan a napló élő verseié. A `javit()` éles hívása
(javitas=None) a halmaz-őr után a kimeneten hívja: a KK4-lánc (naplok/KAROLI_KK4_tabla_veglegesit.py) újrafuttatása a
napló sorai nélkül írás ELŐTT megáll, nem ír vissza némán régi számot.

KI23.3 (kapitányi döntés, 2026-12-23): a javítótábla sorai mind bent vannak a fő táblában, a javítótábla kiürülhet. A
védelmet ezért a ZÁR tartja (naplok/BEOLVASZTAS/tobbi/versmegf_zar.tsv; előállító: versmegf_zar.py mellette), a
`naplo_or` (d) pontja: a zár minden kulcsa áll a táblában, és a teljes sorának SHA-1-e egyezik, kivéve amit élő naplósor ír
(ott a (b) pont véd). Hiányzó, üres vagy hibás alakú zárfájl: HalmazOrHiba. Az (a) pont addig véd, amíg a javítótábla nem
üres. Üres javítótáblával a `javit()` a fejlécsorokat (a `# F117` és `# F146` jegyzetet is) változatlanul hagyja. A KK4-lánc
a kanonikus táblát többé nem írhatja (a generátor az elején megáll).

Önállóan: python eszkozok/versmegf_javitas.py   (csak mér: a repó tábláján a javítás hatása; nem ír)
Írás '\\t'.join, olvasás split('\\t') (a csv modul tilos).
"""
import hashlib
import os
import re
import sys
from collections import Counter

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLA = os.path.join(ROOT, 'konkordancia', 'Karoli_versmegfeleltetes.tsv')
JAVITAS = os.path.join(ROOT, 'konkordancia', 'Karoli_versmegfeleltetes_javitas.tsv')
NAPLO = os.path.join(ROOT, 'naplok', 'BEOLVASZTAS', 'versszam', 'naplo.tsv')
ZAR = os.path.join(ROOT, 'naplok', 'BEOLVASZTAS', 'tobbi', 'versmegf_zar.tsv')
ZAR_FEJ = ['igehely_karoli', 'forras', 'sor_hash']
ZAR_DB = 436   # a zárolt javítósorok száma; a csonka zárfájl így hibás alakúnak számít
FORRAS_F241 = 'ket_tanu_f241'
FORRAS = 'szoveg_osszevetes_f117'
FORRAS_F146 = 'macula_mt_f146'
# Rögzített időbélyeg: a SZABÁLY dátuma (a DT-F117a–e döntéseié), nem a futásé; így a generátor kimenete determinisztikus.
TS = '2026-10-18'
TS_F146 = '2026-10-28'   # a DT398 dátuma
JEGYZET_ELO = '# F117 javítás'
JEGYZET_F146 = '# F146 javítás'
JEGYZETEK = (JEGYZET_ELO, JEGYZET_F146)
FEJ = ['igehely_karoli', 'igehely_kjv', 'igehely_mt', 'osztaly', 'forras', 'megjegyzes']
_VERS = re.compile(r'^(.+) (\d+:\d+)$')


class HalmazOrHiba(AssertionError):
    """A javító bemenet kulcsain kívüli változás (F117.8 (8))."""


class UresSorHiba(AssertionError):
    """Üres sor a tábla belsejében (F117.8 (8))."""


def _bont(lines):
    """-> (nem-F117 fejlécsorok, oszlopfej, {kulcs: sor}); kettős kulcsnál és belső üres sornál hiba."""
    sorok = list(lines)
    while sorok and sorok[-1] == '':
        sorok.pop()                      # a fájlvégi sorvég (záró üres sor) megengedett
    fej, oszlop, adat = [], None, {}
    for i, ln in enumerate(sorok):
        if ln == '':
            raise UresSorHiba('üres sor a tábla belsejében (%d. sor)' % (i + 1))
        if ln.startswith('#'):
            if not ln.startswith(JEGYZETEK):
                fej.append(ln)
            continue
        if oszlop is None:
            oszlop = ln
            continue
        k = ln.split('\t')[0]
        if k in adat:
            raise HalmazOrHiba('kettős kulcs: %s' % k)
        adat[k] = ln
    return fej, oszlop, adat


def _fejezetek(sorok):
    """A javított fejezetek felsorolása fejezetenkénti sorszámmal, kulcsrendben: „Hós 12: 14 sor, Jóel 2: 5 sor”."""
    db = Counter(_VERS.match(k).group(1) + ' ' + _VERS.match(k).group(2).split(':')[0] for k in sorok)
    return ', '.join('%s: %d sor' % (f, db[f]) for f in sorted(db))


def halmaz_or(be_sorok, ki_sorok, jav_kulcsok):
    """A valódi halmaz-őr: a kimenet (ki_sorok) a bemenethez (be_sorok) képest csak a jav_kulcsok soraiban térhet el."""
    bf, bo, ba = _bont(be_sorok)
    kf, ko, ka = _bont(ki_sorok)
    jav = set(jav_kulcsok)
    if bf != kf:
        raise HalmazOrHiba('a nem-F117 fejlécsorok változtak')
    if bo != ko:
        raise HalmazOrHiba('az oszlopfej változott: %r -> %r' % (bo, ko))
    torolt = [k for k in ba if k not in ka]
    if torolt:
        raise HalmazOrHiba('sor törlődött: %s' % torolt[:5])
    idegen = [k for k in ka if k not in ba and k not in jav]
    if idegen:
        raise HalmazOrHiba('a javító bemeneten kívüli új kulcs: %s' % idegen[:5])
    valt = [k for k in ba if k not in jav and ka[k] != ba[k]]
    if valt:
        raise HalmazOrHiba('a javító bemeneten kívüli sor változott: %s' % valt[:5])
    hiany = [k for k in jav if k not in ka]
    if hiany:
        raise HalmazOrHiba('a javító bemenet sora hiányzik a kimenetből: %s' % hiany[:5])
    return len(ka)


def betolt(path=JAVITAS):
    """-> {igehely_karoli: (igehely_kjv, igehely_mt, osztaly, forras, megjegyzes)}, ellenőrzéssel."""
    out = {}
    fej = None
    with open(path, encoding='utf-8') as f:
        for s in f:
            s = s.rstrip('\n').rstrip('\r')
            if not s or s.startswith('#'):
                continue
            p = s.split('\t')
            if fej is None:
                fej = p
                assert fej == FEJ + ['proveniencia'], 'a javító bemenet fejléce: %s' % fej
                continue
            assert len(p) == 7, 'oszlopszám: %r' % s[:80]
            kk, kjv, mt, osz, forras, megj, prov = p
            m = _VERS.match(kk)
            assert m, 'igehely: %r' % kk
            kar = m.group(2)
            assert kk not in out, 'kettős kulcs: %s' % kk
            assert forras in (FORRAS, FORRAS_F146), '%s: forras=%s' % (kk, forras)
            assert kjv and ';' not in kjv, '%s: igehely_kjv=%r' % (kk, kjv)
            assert prov.startswith('scope='), '%s: proveniencia' % kk
            if osz == 'KJV':
                assert kjv == kar and mt == '', '%s: KJV-szabály' % kk
            elif osz == 'MT':
                assert mt == kar and kjv != kar, '%s: MT-szabály' % kk
            elif osz == 'KEZI' and forras == FORRAS_F146:
                assert mt and mt != kar, '%s: KEZI-szabály (DT398)' % kk
            elif osz == 'KEZI':
                assert kjv != kar and mt and mt != kar, '%s: KEZI-szabály (DT-F117e)' % kk
            else:
                raise AssertionError('%s: ismeretlen osztály %r' % (kk, osz))
            out[kk] = (kjv, mt, osz, forras, megj)
    return out


def _naplo_elo(path):
    """-> {igehely_karoli: {mező: uj}} a napló élő (vissza nem vont) `csere` sorai és származtatottaik szerint."""
    with open(path, encoding='utf-8') as f:
        sorok = [s.rstrip('\n').split('\t') for s in f if s.strip() and not s.startswith('#')]
    fej = sorok[0]
    sorok = [dict(zip(fej, p)) for p in sorok[1:]]
    halott = {s['vonatkozik'] for s in sorok if s['fajta'] == 'visszavonas'}
    elo, ki = set(), {}
    for s in sorok:
        if s['fajta'] == 'csere' and s['azon'] not in halott:
            elo.add(s['azon'])
        elif not (s['fajta'] == 'szarmaztatott' and s['vonatkozik'] in elo):
            continue
        ki.setdefault(s['kulcs'].partition('=')[2], {})[s['mezo']] = s['uj']
    return ki


def sor_hash(sor):
    """A tábla egy teljes sorának (sorvég nélkül) SHA-1-e, UTF-8."""
    return hashlib.sha1(sor.encode('utf-8')).hexdigest()


def zar_betolt(path=None):
    """-> {igehely_karoli: (forras, sor_hash)}; hiányzó, üres vagy hibás alakú zárfájlnál HalmazOrHiba."""
    path = ZAR if path is None else path

    def hiba(mi):
        return HalmazOrHiba('napló-őr: a versmegfeleltetés zárfájlja %s: %s' % (mi, path))

    try:
        with open(path, encoding='utf-8', newline='') as f:
            sorok = f.read().split('\n')
    except FileNotFoundError:
        raise hiba('hiányzik')
    except UnicodeDecodeError:
        raise hiba('hibás alakú (nem UTF-8)')
    if sorok == ['']:
        raise hiba('üres')
    if sorok.pop() != '' or not sorok or not sorok[0].startswith('# GENERÁLT'):
        raise hiba('hibás alakú (hiányzó záró sorvég vagy # GENERÁLT fejléc)')
    adat = [s for s in sorok if not s.startswith('#')]
    if not adat or adat[0].split('\t') != ZAR_FEJ:
        raise hiba('hibás alakú (oszlopfej)')
    ki = {}
    for s in adat[1:]:
        p = s.split('\t')
        if (len(p) != 3 or not _VERS.match(p[0]) or p[0] in ki or p[1] not in (FORRAS, FORRAS_F146)
                or not re.fullmatch('[0-9a-f]{40}', p[2])):
            raise hiba('hibás alakú (sor: %r)' % s[:80])
        ki[p[0]] = (p[1], p[2])
    if len(ki) != ZAR_DB:
        raise hiba('hibás alakú (%d sor a várt %d helyett)' % (len(ki), ZAR_DB))
    return ki


def naplo_or(sorok, path=None, javitas=None, zar=None):
    """A napló-őr a kész táblán (sorvég nélküli sorok): tábla = javítótábla + zár + napló. Eltérésnél HalmazOrHiba."""
    path = NAPLO if path is None else path
    if not os.path.exists(path):
        raise HalmazOrHiba('hiányzik a versszám-napló: %s' % path)
    elo = _naplo_elo(path)
    jav = betolt() if javitas is None else javitas
    zarolt = zar_betolt(zar)
    _fej, _oszlop, nyers = _bont(sorok)
    adat = {k: ln.split('\t') for k, ln in nyers.items()}
    hibas = {k for k, v in jav.items() if k not in elo and adat.get(k, [])[1:6] != list(v)}                      # (a)
    hibas |= {k for k, cellak in elo.items()
              if k not in adat or any(adat[k][FEJ.index(m)] != u for m, u in cellak.items())}                    # (b)
    hibas |= {k for k, p in adat.items() if p[4] == FORRAS_F241} ^ set(elo)                                      # (c)
    hibas |= {k for k, (_f, h) in zarolt.items() if k not in elo and (k not in nyers or sor_hash(nyers[k]) != h)}  # (d)
    if hibas:
        raise HalmazOrHiba(
            'napló-őr: a tábla eltér a javítótábla + zár + versszám-napló állapottól %d versnél (%s …). A régi versszámok '
            'visszaírása tilos; a sor (a generáló lánc átállása) a KI23.3-é. Napló: naplok/BEOLVASZTAS/versszam/naplo.tsv'
            % (len(hibas), ', '.join(sorted(hibas)[:5])))
    return len(elo)


def javit(lines, javitas=None, ts=TS, naplo=print):
    """A tábla sorai (sorvég nélkül) -> az új sorok listája. Halmaz-őrrel; éles hívásnál (javitas=None) napló-őrrel."""
    jav = betolt() if javitas is None else javitas
    fejsorok, oszlop, _ = _bont(lines)     # belső üres sor: UresSorHiba (nem hagyjuk el szó nélkül)
    assert oszlop is not None and oszlop.split('\t') == FEJ, 'a tábla fejléce: %r' % oszlop
    adat = [ln for ln in lines if ln and not ln.startswith('#') and ln != oszlop]
    regi = {}
    for ln in adat:
        k = ln.split('\t')[0]
        assert k not in regi, 'kettős kulcs a táblában: %s' % k
        regi[k] = ln
    kulcsok = [ln.split('\t')[0] for ln in adat]
    assert kulcsok == sorted(kulcsok), 'a tábla nincs igehely_karoli szerint rendezve'

    uj = dict(regi)
    stat = Counter()
    for k, (kjv, mt, osz, forras, megj) in jav.items():
        sor = '\t'.join([k, kjv, mt, osz, forras, megj])
        if k in regi:
            stat['felulir' if regi[k] != sor else 'valtozatlan'] += 1
        else:
            stat['potol'] += 1
        uj[k] = sor
    uj_adat = [uj[k] for k in sorted(uj)]

    f117 = {k: v for k, v in jav.items() if v[3] == FORRAS}
    f146 = {k: v for k, v in jav.items() if v[3] == FORRAS_F146}
    db = Counter(v[2] for v in f117.values())
    jegyzet = (JEGYZET_ELO + ' (DT-F117a–e): az A–D′ osztályú táblahibák javítása a verziózott kézi bemenetből '
               '(konkordancia/Karoli_versmegfeleltetes_javitas.tsv, %d sor: KJV %d, MT %d, KEZI %d); a Károli↔KJV pár a '
               'versenkénti szöveg-összevetésből (naplok/F117_itelet.tsv), az igehely_mt a TAHOT↔Macula-MT levezetésből '
               '(naplok/F117_mt_levezetes.tsv); ÚJ KOMBINÁCIÓ (DT-F117e): osztaly=KEZI kitöltött igehely_mt-vel = a Károli-szám '
               'eltér a KJV-től és az MT-től is; forras=%s | forras=eszkozok/versmegf_javitas.py | ts=%s (a szabály dátuma, nem a futásé)'
               % (len(f117), db['KJV'], db['MT'], db['KEZI'], FORRAS, ts))
    jegyzetek = [jegyzet]
    if f146:
        jegyzetek.append(
            JEGYZET_F146 + ' (DT398; F241.Z16: a Jób 41, a 4Móz 30 és a Hós 12 versszámozása): a Károli = KJV ≠ MT fejezetek MT-megfeleltetése '
            '(%s) a verziózott kézi bemenetből '
            '(konkordancia/Karoli_versmegfeleltetes_javitas.tsv, %d sor, mind KEZI); ÚJ ESET: osztaly=KEZI kitöltött igehely_mt-vel '
            'akkor is, ha a Károli-szám = a KJV-szám ≠ az MT-szám; az igehely_mt a TAHOT↔Macula-MT mérésből (naplok/F146_mt_felmeres.tsv); '
            'forras=%s | forras=eszkozok/versmegf_javitas.py | ts=%s (a szabály dátuma, nem a futásé)'
            % (_fejezetek(f146), len(f146), FORRAS_F146, TS_F146))
    if jav:
        ki = fejsorok + jegyzetek + ['\t'.join(FEJ)] + uj_adat
    else:                                  # kiürült javítótábla: a meglévő jegyzetsorok a helyükön maradnak
        ki = [ln for ln in lines if ln.startswith('#')] + ['\t'.join(FEJ)] + uj_adat
    halmaz_or(lines, ki, jav.keys())       # a valódi halmaz-őr a kész kimeneten (F117.8 (8))
    if javitas is None:
        naplo_or(ki, javitas=jav)          # F241: a javítótáblán kívül élő versszám-javítás nem veszhet el
    naplo('javítás (F117+F146): felülír %d, pótol %d, változatlan %d | tábla: %d -> %d adatsor' % (
        stat['felulir'], stat['potol'], stat['valtozatlan'], len(regi), len(uj_adat)))
    pv = [l for l in uj_adat if ';' in l.split('\t')[1]]
    assert not pv, '`;`-os igehely_kjv a táblában: %s' % pv[:3]
    return ki


def rows(path):
    with open(path, encoding='utf-8', newline='') as f:
        data = f.read()
    return data.split('\n')


if __name__ == '__main__':
    sorok = rows(TABLA)
    if sorok and sorok[-1] == '':
        sorok = sorok[:-1]
    uj = javit(sorok)
    print('mérés: %d -> %d sor (nem ír)' % (len(sorok), len(uj)))
