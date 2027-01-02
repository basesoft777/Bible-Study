#!/usr/bin/env python
"""A kész magyar BDB-fordítás illesztése a szakasztáblához (F107, 7. lépés; DT-F107c (d) után).

Bemenet: adat/bdb_szakaszok.tsv (a szakaszok, a `jel` fejekkel), adat/forditasok.tsv (csak olvasva: a BDB-sorok Strongonként a
közös összefűzőn át, `szakasz_bemenet.strong_magyar_sorok`; F128, DT-F128g (a)), eszkozok/forditas_kapuk.py (a magyar oldali jelölő- és törzsnév-felismerés, csak importálva).
Kimenet: adat/bdb_szakasz_hu.tsv (séma: adat/SEMA.md „bdb_szakasz_hu.tsv”). Az adat/forditasok.tsv nem íródik.

Illesztés Strongonként:
  1. a forrás jelölői: a szakasztábla sorainak `jel`-tokenjei — szám, betű, római, zárójeles (a tagolás-kapu jelei), és a törzsnév
     (`T:<az első 4 betű>`, a kapu `torzs_sorozat`-ának alakjában); a magyar oldal jelölői pozícióval (`jelolok_pozicioval`, a
     `TORZS_MINTA` a rag-szabállyal);
  2. mohó, sorrendtartó illesztés: a forrás minden jelölőjét a magyarban a kurzortól keresem; ha nincs meg, a jelölő kimarad (a kurzor
     nem mozdul) — a sor `illeszkedik`, ha a sor összes jelölője megvan;
  3. horgony (a jelölő nem illeszkedett): a sor `szoveg`-ének első fejezet:verse (`\\d+:\\d+`) a magyarban az előző és a következő
     illesztett horgony között — a sor `horgonnyal`; különben `elakad`;
  4. a magyar szakasz a sor horgonyától a következő horgonyig tart; a jelölő nélküli sor (fej utáni bekezdés, cím, fej, alcímszó)
     `jelolo_nelkul`: a szövege az előző szakaszban van (`szoveg_hu` üres), a cím és a fej a magyar szöveg elejét kapja.

Szakaszonként fordított Strong (F123.BDBILL, DT-F123y): az 1–4. lépés nem fut, ha a `sz<n>` sorok a szakasztábla soraival
igazoltan 1:1-ben megfeleltethetők (`szakasz_egyezes`: a felhasznált `sz<n>` sorszámok halmaza = a Strong szakaszainak sorszámai,
és minden `sz<n>` `forras_hash`-e = a szakasz javított szövegének SHA-1-e, `szakasz_bemenet.szakaszok`; a hash a `jel`-et is
fedi). Ilyenkor a sor magyar szövege a saját `sz<n>` sora, a kategória `szakasz`, a horgony `sz<n>`. Ha a megfeleltetés nem
igazolható, a horgonyos illesztés marad, és a `proveniencia` megnevezi az okot (`1:1 nem igazolt: …`).

A Strong-szintű mérés a kiinduló számhoz (355 / 89 / 230, 2026-10-16, `manual`) a kapu szigorú illesztőjével (`_illeszt`, az első nem
talált kötelező jelölőnél megáll) a tábla jelölősorozatán: `illeszkedik` / `tagolatlan` (nincs jelölő) / `elakad`; és a horgonnyal
kiegészítve: `illeszkedik` / `horgonnyal` (minden jelölős sor illeszkedik vagy horgonnyal) / `elakad` / `tagolatlan`.

  (alap) írás · --meres csak számok · --ellenoriz bájtos összevetés · --ts NAP · --hatar-lista UT · --hatar-kapu (F241-KI23.21)
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import argparse
import collections
import datetime
import difflib
import hashlib
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
import bdb_folytatas as FOLY  # noqa: E402
import bont  # noqa: E402
import forditas_kapuk as kapu  # noqa: E402

TABLA = os.path.join(GYOKER, 'adat', 'bdb_szakaszok.tsv')
FORD = os.path.join(GYOKER, 'adat', 'forditasok.tsv')
KI_UT = os.path.join(GYOKER, 'adat', 'bdb_szakasz_hu.tsv')
FEJLEC = ['strong', 'sorszam', 'bdb_id', 'szakasz', 'resz', 'utvonal', 'jel', 'kategoria', 'horgony', 'hu_kezdet', 'hu_hossz',
          'szoveg_hu', 'forditas_forras_hash', 'proveniencia']
REF = re.compile(r'\d+:\d+')


def sha256_bajtok(darabok):
    """Sorvég-független SHA-256 (F128.21, ELLENOR_F128 1.): a `kod_hash` konvenciója szerint \\r\\n → \\n, így a CRLF- és az
    LF-checkout ugyanazt a hash-t adja. A darabhatáron kettévágott \\r\\n-t a visszatartott záró \\r kezeli."""
    h = hashlib.sha256()
    maradek = b''
    for b in darabok:
        b = maradek + b
        if b.endswith(b'\r'):
            b, maradek = b[:-1], b'\r'
        else:
            maradek = b''
        h.update(b.replace(b'\r\n', b'\n'))
    h.update(maradek)
    return h.hexdigest()


def sha256_fajl(ut):
    with open(ut, 'rb') as f:
        return sha256_bajtok(iter(lambda: f.read(1 << 20), b''))


def kod_hash():
    with open(os.path.abspath(__file__), 'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r\n', b'\n')).hexdigest()


# ---------------------------------------------------------------- DT-F107b (d), felhasználó, 2026-10-18: a magyar jelölő-felismerés
# bővítése (a kapu regexei érintetlenek — a forditas_kapuk.py nincs a brief `ir` mezőjében —, a bővítés itt, az illesztőben):
#  (1) törzsnév MINDKÉT oldalon a bontó törzslistájából (a szeletelőével azonos), a forrás alakjában (` ' ʿ ‘ ’), a magyaros alakokkal
#      (Nifal, Hifil, Hofal, Hitpael) és a magyar raggal (kötőjellel is): a kapu `Hithp(?:a(?:el|...))?` mintája a „Hithpa`el”-t nem fogja,
#      az arámi törzseket (Pe`al, Pa`el, Haph`el, Aph`el …) egyáltalán nem; kulcs: a kanonikus név (`Hithpa'el`);
#  (2) betű j-től: csak tagolásjel után („. ”, „; ”, „: ”, „— ”, „) ” vagy a szöveg elején), mert szövegközben rövidítés („l. ott”,
#      „vö.”); a „k.” szám után nem jelölő („632 k.” = és a következő);
#  (3) a kérdőjel utáni szám („+? 1 Gerár”, H0040).
_APO = "[`'ʿ‘’]"
_MAGYAROS = {'Nifal': "Niph'al", 'Hifil': "Hiph'il", 'Hofal': "Hoph'al", 'Hitpael': "Hithpa'el"}
_TORZS_NEVEK = sorted(set(bont.TORZS.split('|')), key=len, reverse=True)
_RAG = sorted(set(kapu._TORZS_RAG_HOSSZU + kapu._TORZS_RAG_ROVID), key=len, reverse=True)
TORZS_HU = re.compile(
    r'(?<![A-Za-zÀ-ž])(' + '|'.join(re.escape(n).replace('`', _APO) for n in _TORZS_NEVEK) + '|' + '|'.join(_MAGYAROS) + r')'
    r'(?:-?(?:' + '|'.join(_RAG) + r'))?(?![A-Za-zÀ-ž])')
BETU_J = re.compile(r'(?:(?<=^)|(?<=[.;:—)] ))([j-z])\.(?=\s)')
KERDO_SZAM = re.compile(r'(?<=\? )(\d{1,2})(?= [^\W\d_])')
#  (4) a kötetszámos siglum (`^` + kis római szám + pont: „Kö^ii.”, „Bö^ii.”) utáni jel a kötet lapszáma, nem jelölő
#      („Kö^ii. 1. 104”, H8034; ISTENTISZT-001 arany lap, 2026-10-29): a forrásoldalon nem félkövér, a magyarban viszont a kapu
#      számjelnek veszi. Csak ez az alak: a szerzői siglum után („Che^Hpt. 2 nyomorúságban”, „So^Kau. 2”, „Dr^Sm. b.”) és a záró
#      zárójel után („RS^149). 5”) a jel valódi jelölő lehet (naplok/ISTENTISZT001_siglum_hatas.py).
SIGLUM_ELOTT = re.compile(r'\^[ivx]+\.\s?$')
#  (5) R2 (F144, DT-F144a): a vesszős kötetszámú siglum („CIS^iv, 1, 37 1. 2”, H0001) utáni számsor sem jelölő — a vessző- és
#      számsor végéig (naplok/BDB_SZAKASZ_HU_JAVITAS_naplo.md, naplok/BDB_SZAKASZ_HU_JAVITAS_M0_hatas.py).
SIGLUM_SOR = re.compile(r'\^[ivx]+,(?:\s?\d+[.,]?)+\s$')
#  (6) F291 (HF76, H7843): az alaktani személyjel („1. egyes szám”, „2. hímnemű többes szám”, az angol „1 singular”,
#      „2masculine plural”) nem jelölő — a forrásoldal a `forditas_kapuk._NYELVTANI` szavaival szűri, a magyar oldal eddig
#      nem, ezért a H7843 Hiph'il 1/2 szakaszhatára a ragozási sorba került. A magyar pár szűkebb, mert a valódi jelölő is
#      kezdődhet számmal és nyelvtani szóval („2 többes szám: urak”, H0113; „7 többes szám חֻקִּים”, H2706; „2. hímnemű
#      főnév”, H0441): csak az 1–3. személy, ragozási sorban (vessző, pontosvessző vagy „+”, ill. igeidő-név után), nem és szám,
#      utána (a „suffixummal”, „cohortativus”, „consecutivummal” után) közvetlenül a héber alak. A szűrés csak akkor él, ha
#      a Strong illesztése tőle nem romlik (nem lesz több elakadt vagy horgonnyal illesztett sor; `strong_illeszt`): ahol a
#      magyar fordítás a valódi jelölőt nem írja ki („Szakmai értelemben 3 présben”, H1869), a szűrés a mohó illesztést a
#      szócikk végéig csúsztatná. (A feltétel a (7) c) pontban pontosított: a szűretlen illesztés személyjelre kötött sorát is
#      rossznak számoljuk, így a szűrés akkor él, ha attól nem lesz több elakadt, horgonnyal illesztett vagy személyjelre kötött sor.)
#  (7) F241 HU-ILLESZT-SZEMELYJEL (2026-12-14): a magyar alaklista személyjele („1. egyes szám”, „3. hímnemű többes szám”) a
#      szakaszhatárt elcsúsztatta (az adat/bdb_szakasz_hu.tsv 21 sora, 14 Strong). Javítások:
#      a) a `NYELVTANI_HU` héber-tartománya a prezentációs alakokat (U+FB1D–FB4F, pl. שׁ/שׂ) is fogja (H7592, H7760, H7911,
#         H7931, H8354);
#      b) a `NYELVTANI_HU_ELOTT` a „suffixummal”, „szám(ú)”, „Qr”, „Kt” után is él (H2142, H5922, H5750);
#      c) a `strong_illeszt` kapcsolója a szűretlen illesztés személyjelre kötött sorát is rossznak számolja
#         (`nyelvtani_poziciok`), így a „nem lesz több elakadt sor” feltétel nem a hamis kötést jutalmazza (H1869);
#      d) szűrt módban a sor nem törzsnév-jelölője nem kötődhet a következő törzsnév-sor törzsnevének forrás szerinti
#         előfordulása mögé (az R3x általánosítása a nem közvetlenül következő törzsnév-sorra; H1869 Qal 3 -> Hiph'il 3, H4191);
#      e) horgony-lépés, csak ha a Strongnak van személyjel-pozíciója: a fejezet:vers horgony jelöltjei közül az első, amely
#         előtt a sor saját jele (nem személyjel) áll az előző szakasz után, a jel „1.a.” alakban is; a saját jel keresése
#         kihagyja a személyjel-pozíciókat; a tartalék-tagolásjel „. ” előtti számtokenre áll (H5221 Hoph'al 1 „1 = ütést
#         kapni”, H7646 „1.a.”, H5927 „33.”). Az alkalmazás indoka: az alaklista ugyanazokat a verseket idézi, ezért a
#         horgony első előfordulása ott nem megbízható.
NYELVTANI_HU = re.compile(r'[123]\.? (?:(?:hímnemű|nőnemű|közös nemű) )?(?:egyes|többes|kettes) számú? '
                          r'(?:(?:suffixummal|cohortativus|consecutivummal) )*[\u0590-\u05FF\uFB1D-\uFB4F]')
NYELVTANI_HU_ELOTT = re.compile(r'(?:[;,+]|perfectum|imperfectum|imperativus|infinitivus|participium|cohortativus|jussivus|'
                                r'suffixummal|számú?|Qr|Kt) $')


def torzs_kulcs(nev):
    """A törzsnév kanonikus kulcsa (a forrás és a magyar oldalon azonos): `Hithpa'el`, `Qal`, `Pe'al`."""
    nev = re.sub(_APO, "'", nev)
    if nev in _MAGYAROS:
        return _MAGYAROS[nev]
    return bont.TORZS_KANON.get(nev.replace("'", '`'), nev)


def forras_jelolok(jel):
    """A sor `jel`-ének illeszthető jelölői, sorrendben: '1', 'a', 'II', '(1)', 'T:Qal'."""
    if not jel:
        return []
    tok, _ = bont.fej_bont('<b>' + jel + '</b>')
    ki = []
    for sz, v in tok:
        if sz == 'szam':
            ki.append(v.rstrip('.'))
        elif sz == 'betu':
            ki.append(v.rstrip('.'))
        elif sz == 'romai':
            ki.append(v.rstrip('.'))
        elif sz == 'zaro':
            ki.append(v)
        elif sz == 'torzs':
            ki.append('T:' + torzs_kulcs(v.rstrip('.')))
    return ki


def magyar_jelolok(hu, nyelvtani=True):
    """A magyar szöveg jelölői pozícióval (a tagolás-kapu jelei + a törzsnevek); `nyelvtani`: a (6) szűrés él-e."""
    ki = list(kapu.jelolok_pozicioval(hu, False))
    for m in TORZS_HU.finditer(hu):
        ki.append((m.start(), 'T:' + torzs_kulcs(m.group(1))))
    for m in BETU_J.finditer(hu):
        if m.group(1) == 'k' and re.search(r'\d\s?$', hu[max(0, m.start() - 3):m.start()]):
            continue
        ki.append((m.start(), m.group(1)))
    for m in KERDO_SZAM.finditer(hu):
        ki.append((m.start(), m.group(1)))
    ki = [(p, j) for p, j in ki if j.startswith('T:') or not (SIGLUM_ELOTT.search(hu[max(0, p - 12):p])
                                                               or SIGLUM_SOR.search(hu[max(0, p - 40):p]))]
    if nyelvtani:
        ki = [(p, j) for p, j in ki if not (j.isdigit() and NYELVTANI_HU.match(hu, p)
                                            and NYELVTANI_HU_ELOTT.search(hu[max(0, p - 14):p]))]
    return sorted(set(ki))


def torzs_index(en_elotte, j):
    """R4 (F144, DT-F144a): hány azonos törzsnév (`T:<kulcs>`) áll az angol forrásban a sor előtt."""
    return sum(1 for m in TORZS_HU.finditer(en_elotte) if 'T:' + torzs_kulcs(m.group(1)) == j)


def forditasok(ut=None, tabla=None):
    """{Strong: {'forditas_hu', 'forras_hash'}} a BDB-sorokból, a közös összefűzőn át (F128, DT-F128a (a), DT-F128g (a):
    `szakasz_bemenet.strong_magyar_sorok`): a szakaszonként fordított Strong szövege a `sz<sorszam>` sorok összefűzése, a
    `forras_hash` ilyenkor a token nélküli forrásnézet (`szakasz_bemenet.nezet`) SHA-1-e; különben a `teljes` sor és a saját
    `forras_hash`-e (a jóváhagyott `kezi` sor elsőbbségével, DT-F128f (3))."""
    import szakasz_bemenet as sb
    with open(ut or FORD, encoding='utf-8', newline='') as f:
        sorok = [s.rstrip('\r') for s in f.read().split('\n') if s and not s.startswith('#')]
    fej = sorok[0].split('\t')
    strongonkent = collections.OrderedDict()
    for s in sorok[1:]:
        d = dict(zip(fej, s.split('\t')))
        if d['szotar'] == 'BDB':
            strongonkent.setdefault('H%04d' % int(re.sub(r'\D', '', d['strong'])), []).append(d)
    ki = {}
    for st, ds in strongonkent.items():
        szoveg, tipus, hasznalt = sb.strong_magyar_sorok(ds)
        if not szoveg:
            continue
        sz11, ok = None, None
        if tipus == 'szakasz':
            szak = sb.szakaszok(st, tabla)
            h = sb.sha1(sb.nezet(szak)) if szak else ''
            sz11, ok = szakasz_egyezes(hasznalt, szak)
        else:
            h = hasznalt[0].get('forras_hash', '')
        ki[st] = {'forditas_hu': szoveg, 'forras_hash': h, 'szakaszonkent': sz11, 'nem_igazolt': ok}
    return ki


def szakasz_egyezes(hasznalt, szak):
    """A `sz<n>` sorok 1:1-es megfeleltetése a szakasztábla soraival (F123.BDBILL, DT-F123y). hasznalt: a közös összefűző
    `sz<n>` sorai (sorszám szerint); szak: `szakasz_bemenet.szakaszok(strong)`. -> ({sorszam: forditas_hu}, None), ha minden
    szakasznak pontosan egy `sz<n>` sora van, és mindegyik `forras_hash`-e a szakasz szövegének SHA-1-e (a hash a
    `jel`-et és az útvonal szövegét is fedi); különben (None, az ok)."""
    import szakasz_bemenet as sb
    if not szak:
        return None, 'nincs a szakasztáblában'
    sorszamok = [sb.sorszam_jelentesbol(r.get('jelentes_szam')) for r in hasznalt]
    if len(set(sorszamok)) != len(sorszamok):
        return None, 'ismétlődő sz<n>'
    forras = dict((x['sorszam'], x) for x in szak)
    if set(sorszamok) != set(forras):
        return None, 'szakaszszám: %d sz<n> / %d szakasz' % (len(sorszamok), len(forras))
    elteres = [n for n, r in zip(sorszamok, hasznalt) if r.get('forras_hash') != forras[n]['hash']]
    if elteres:
        return None, 'forras_hash eltér: %s' % ', '.join('sz%d' % n for n in sorted(elteres)[:5])
    return dict(zip(sorszamok, (r['forditas_hu'] for r in hasznalt))), None


def strong_illeszt(sorok, hu):
    """Soronként (kategória, horgony, hu_kezdet) és a Strong-szintű szigorú / horgonyos kategória. A (6) szűréssel
    (`NYELVTANI_HU`), ha attól nem lesz több rossz sor, különben nélküle (F291, HF76). Rossz sor: elakadt, horgonnyal
    illesztett, vagy (jelölős sor, amely) személyjel-pozícióra (`nyelvtani_poziciok`) kötődik (F241, (7) c))."""
    szurt = _strong_illeszt(sorok, hu, True)
    nyers = _strong_illeszt(sorok, hu, False)
    szemely = nyelvtani_poziciok(hu)

    def rossz(e):
        return sum(1 for r in e[0] if r[0] in ('elakad', 'horgonnyal')
                   or (r[2] is not None and r[2] in szemely and r[0] != 'jelolo_nelkul'))
    return szurt if rossz(szurt) <= rossz(nyers) else nyers


def nyelvtani_poziciok(hu):
    """A magyar szöveg személyjel-pozíciói (F241, (7)): az a számjelölő-pozíció, amelyet a `NYELVTANI_HU` +
    `NYELVTANI_HU_ELOTT` nyelvtani személyjelnek („1. egyes szám …”) minősít, és a szűrés ezért kivesz a jelölők közül."""
    return set(p for p, j in magyar_jelolok(hu, False) if j.isdigit() and NYELVTANI_HU.match(hu, p)
               and NYELVTANI_HU_ELOTT.search(hu[max(0, p - 14):p]))


def _strong_illeszt(sorok, hu, nyelvtani):
    """Egy illesztési menet; `nyelvtani`: a (6) személyjel-szűrés él-e (a visszatérés: `strong_illeszt`)."""
    mj = magyar_jelolok(hu, nyelvtani)
    szemely = nyelvtani_poziciok(hu) if nyelvtani else set()
    # F144, DT-F144a: a forrás szövege a sorok előtt (`jel` + `szoveg`, címkék nélkül) — az R4 / R3x törzsnév-indexéhez
    en_elotte, acc = [], ''
    for x in sorok:
        en_elotte.append(acc)
        acc += ' ' + x['jel'] + ' ' + re.sub(r'<[^>]+>', '', x['szoveg'])
    jelek_l = [forras_jelolok(x['jel']) if x['jelolo'] in ('point', 'section', 'remarks') else [] for x in sorok]

    def elofordulas(j, sor):
        """A `j` törzsnév a magyarban annyiadik előfordulása (mj-index), ahányadik a forrásban a `sor` előtt; None, ha nincs."""
        elof = [t for t in range(len(mj)) if mj[t][1] == j]
        kk = torzs_index(en_elotte[sor], j)
        return elof[kk] if kk < len(elof) else None

    kurzor = 0
    eredmeny = []
    for i, x in enumerate(sorok):
        jelek = jelek_l[i]
        if not jelek:
            eredmeny.append(['jelolo_nelkul', '', None])
            continue
        kovi = next((t for t in range(i + 1, len(sorok)) if jelek_l[t]), None)
        kov = jelek_l[kovi][0] if kovi is not None else None
        poz, k = [], kurzor
        for j in jelek:
            hol = next((t for t in range(k, len(mj)) if mj[t][1] == j), None)
            # R4: a törzsnév a forrás szerinti előfordulás-indexéhez kötődik, ha az a kurzoron vagy utána van
            if j.startswith('T:') and hol is not None:
                h4 = elofordulas(j, i)
                if h4 is not None and h4 >= k:
                    hol = h4
            if hol is None:
                poz = None
                break
            # (7) d): szűrt módban a nem törzsnév-jelölő nem kötődhet a következő törzsnév-sor törzsnevének forrás szerinti
            # előfordulása mögé (az R3x általánosítása a nem közvetlenül következő törzsnév-sorra)
            if nyelvtani and not j.startswith('T:'):
                tk = next((t for t in range(i + 1, len(sorok)) if any(z.startswith('T:') for z in jelek_l[t])), None)
                if tk is not None:
                    tj = next(z for z in jelek_l[tk] if z.startswith('T:'))
                    ht = elofordulas(tj, tk)
                    if ht is not None and k <= ht < hol:
                        poz = None
                        break
            # R3x: a sor első (nem törzsnév) jelölője nem kötődhet a következő sor törzsnév-jelölője mögé (annak a forrás
            # szerinti előfordulása mögé); ilyenkor a sor elakad, és a horgony-lépés kezeli
            if not poz and kov and kov.startswith('T:') and not j.startswith('T:'):
                h3 = elofordulas(kov, kovi)
                if h3 is not None and k <= h3 < hol:
                    poz = None
                    break
            poz.append(mj[hol][0])
            k = hol + 1
        if poz:
            eredmeny.append(['illeszkedik', ' '.join(jelek), poz[0]])
            kurzor = k
        else:
            eredmeny.append(['elakad', ' '.join(jelek), None])
    # horgony a nem illesztett jelölős sorokra: az első fejezet:vers az előző és a következő illesztett pozíció között
    for i, (x, e) in enumerate(zip(sorok, eredmeny)):
        if e[0] != 'elakad':
            continue
        also = max([r[2] for r in eredmeny[:i] if r[2] is not None] or [0])
        felso = min([r[2] for r in eredmeny[i + 1:] if r[2] is not None and r[0] == 'illeszkedik'] or [len(hu)])
        m = REF.search(x['szoveg'])
        if not m:
            continue
        p = hu.find(m.group(0), also + 1 if also else 0)
        jel0 = next((j for j in forras_jelolok(x['jel']) if not j.startswith('T:')), None)

        def sajat_jel(a, b):
            """A sor saját jelének pozíciói a hu[a:b] szakaszban (a személyjel-pozíciók kihagyásával; személyjeles Strongnál
            az „1.a.” alak is)."""
            if not jel0:
                return []
            vege = r'\.?(?=\s|[a-z]\.)' if szemely else r'\.?(?=\s)'
            return [t.start() for t in re.finditer(r'(?<!\S)' + re.escape(jel0) + vege, hu[a:b])
                    if a + t.start() not in szemely]
        # (7) e): személyjeles Strongnál a horgony első előfordulása nem megbízható (az alaklista ugyanazokat a verseket
        # idézi): az első jelölt, amely előtt a sor saját jele áll az előző szakasz után
        if szemely and jel0:
            q = p
            while 0 <= q < felso:
                if q > also and sajat_jel(also, q):
                    p = q
                    break
                q = hu.find(m.group(0), q + 1)
        if 0 <= p < felso and p > also:
            # a szakasz kezdete: a sor saját jelölőjének utolsó előfordulása az előző szakasz és a horgony között (a kapu
            # regexe nem minden helyzetben ismeri fel, pl. „+? 1 Gerár”, H0040); ha nincs, a mondat- vagy tagolásjel után
            eleje = None
            talalat = sajat_jel(also, p)
            if talalat:
                eleje = also + talalat[-1]
            if eleje is None:
                hatar = max(hu.rfind('. ', also, p), hu.rfind('; ', also, p), hu.rfind('— ', also, p))
                eleje = (hatar + 2) if hatar > also else p
                if szemely and hatar > also and hu[hatar] == '.':
                    sz = re.search(r'(?<!\S)\d+$', hu[also:hatar])
                    if sz:
                        eleje = also + sz.start()
            e[:] = ['horgonnyal', m.group(0), eleje]
    szocikkfej_horgony(sorok, eredmeny, hu)
    # Strong-szint, szigorú (a kapu _illeszt-je a tábla jelölősorozatán, törzsnév nélkül, mint a kiinduló mérés)
    a = [j for x in sorok if x['jelolo'] in ('point', 'section', 'remarks')
         for j in forras_jelolok(x['jel']) if not j.startswith('T:')]
    b = kapu.tagolas_sorozat_forditas(hu)
    if not a:
        szigoru = 'tagolatlan'
    else:
        _, hiba = kapu._illeszt(a, b)
        szigoru = 'illeszkedik' if hiba is None else 'elakad'
    kat = [e[0] for e in eredmeny if e[0] != 'jelolo_nelkul']
    if not kat:
        horgonyos = 'tagolatlan'
    elif all(k == 'illeszkedik' for k in kat):
        horgonyos = 'illeszkedik'
    elif all(k in ('illeszkedik', 'horgonnyal') for k in kat):
        horgonyos = 'horgonnyal'
    else:
        horgonyos = 'elakad'
    return eredmeny, szigoru, horgonyos


# F202.1 (C1; N147, N100, K56): szócikkhatár a horgonyos illesztésben. A jelölő nélküli szócikkfej (a sor `bdb_id`-je más, mint
# az előző soré) eddig pozíciót nem kapott, ezért a magyar szövege az előző szócikk utolsó szakaszában maradt (az `ellenoriz.py`
# 27. szabályának jelentése; a mérés előtt 316 sor, 191 Strong). A fej a magyarban a forrás címszavával nyit: a sor eleji
# homonima-szám („II.”), a zárójel („[”) és az első héber szó változatlanul áll a fordításban („II. רַע_126 hímnemű főnév”,
# „[מָּצַץ] ige”, „צחר (a következő √-je”). A horgony ez az előtag: az előző és a következő illesztett pozíció között keresve;
# több találatnál az első, amely előtt tagolásjel („. ”, „; ”, „) ” …) áll, különben az utolsó (a szócikk vége előtti utalás,
# „l. fent IV. צַר”, a következő fej előtt áll). Ha a forrássor nem héber szóval nyit, vagy a magyarban nincs meg, a sor
# változatlan marad (a 27. szabály jelentése megmarad; a kézi javítás helye a fordítás, nem az illesztő).
SZOCIKKFEJ_ELOTAG = re.compile(r'^((?:(?:VI|IV|V|I{1,3})\.\s+)?)(\[?)\s*((?:\([֐-׿יִ-ﭏ]+\))?[֐-׿יִ-ﭏ]+)((?: [֐-׿יִ-ﭏ]+)*)')
SZOCIKKFEJ_HATAR = ('.', ';', ':', '!', '?', ')', ']', '—')
_HB_UTANA = r'(?![֐-׿יִ-ﭏ])'


def szocikkfej_elotag(x):
    """A szócikkfej-sor magyar horgonyának mintái, a hosszabbtól: [(regex, horgony)] — (1) a teljes vezető héber szósor
    („שְׁאֹל שְׁאוֺל”, H7585 BDB8375: a fordítás a két szócikk fejét egy mondatba vonta, és az első szó a szócikk belsejében is
    áll), (2) csak az első szó; üres lista, ha a sor nem héber szóval nyit."""
    m = SZOCIKKFEJ_ELOTAG.match(re.sub(r'<[^>]+>', '', (x.get('jel', '') + ' ' + x.get('szoveg', '')).strip()))
    if not m:
        return []
    romai, zar, szo, tobbi = m.groups()
    eleje = (re.escape(romai.strip()) + r'\s+' if romai else '') + (r'\[\s*' if zar else '')
    cim = (romai.strip() + ' ' if romai else '') + zar
    ki = []
    if tobbi:
        szavak = [szo] + tobbi.split()
        ki.append((re.compile(eleje + r'\s+'.join(re.escape(w) for w in szavak) + _HB_UTANA), cim + ' '.join(szavak)))
    ki.append((re.compile(eleje + re.escape(szo) + _HB_UTANA), cim + szo))
    return ki


def szocikkfej_horgony(sorok, eredmeny, hu):
    """F202.1: a jelölő nélküli szócikkfej-sorok pozíciója (helyben, az `eredmeny` [kat, horgony, poz] elemein). A következő
    fej csak az előző fej horgonya UTÁN kezdődhet (H0520 „III. [אַמָּה]” + „[אַמָּה K^§ 51”: a második nem köthet az első belsejébe).
    A minták a hosszabbtól: az első, amelynek van találata, dönt."""
    vege = {}
    for i, (x, e) in enumerate(zip(sorok, eredmeny)):
        if (e[0] != 'jelolo_nelkul' or e[2] is not None or i < 2 or not x.get('bdb_id')
                or x['bdb_id'] == sorok[i - 1].get('bdb_id')):
            continue
        also = max([vege.get(t, r[2] + 1) for t, r in enumerate(eredmeny[:i]) if r[2] is not None] or [1])
        felso = min([r[2] for r in eredmeny[i + 1:] if r[2] is not None] or [len(hu)])
        for rx, horgony in szocikkfej_elotag(x):
            talalat = [m for m in rx.finditer(hu, also, felso)]
            if not talalat:
                continue
            hatarral = [m for m in talalat if hu[:m.start()].rstrip().endswith(SZOCIKKFEJ_HATAR)]
            m = hatarral[0] if hatarral else talalat[-1]
            e[:] = ['jelolo_nelkul', horgony, m.start()]
            vege[i] = m.end()
            break


# F241-KI23.21: a szakaszhatár két tanúja. A mohó jelölő-illesztés a sor jelét a szócikkfej egy számához is kötheti („H0559 2”:
# a fej 91. karakterén, a valódi 2. pont a 4491.-en), és onnan minden további határ csúszik (H9004: 15 sor). Az igehelyek
# (fejezet:vers) és a héber szavak mássalhangzói a fordításban változatlanul, sorrendben állnak, ezért a teljes szócikken
# illesztve megmondják, hol lehet a határ: az előző sorok utolsó és a sor (vagy a későbbiek) első tanúja között. A kapott
# pozíció csak akkor változik, ha ezen a szakaszon kívül esik, vagy hiányzik, pedig a sor új lap-szakaszt (szócikk +
# útvonal) nyit. Új határ csak egyértelmű helyen: a sor saját jele a szakaszban pontosan egyszer áll, vagy a szócikkfej a
# címszavával (a `hi` tanúval) nyit. Minden más név szerint nyitott (`HATAR_NYITOTT`), a szöveg ott marad, ahol volt.
TANU_JEL = re.compile(r'\d+:\d+|[\u0590-\u05FF\uFB1D-\uFB4F]+')
# az angol sor kereszthivatkozás csonkjával nyit („3c) the outside”, „I. חלל); made”, „9b); …”): a sor nem valódi szakasz, a
# magyar szövege a helyén, az előző sorban van (az ok az import tagolása, `bont.py`; naplok/F241_KI23_21_jelentes.md)
HIV_CSONK = re.compile(r'^\s*[^()]{0,40}\)|^\s*(?:\d+\s?[a-z]?|[a-z])\s*[;,](?=\s)')


def tanujelek(szoveg):
    """A szöveg tanúi: [(jel, kezdet, vég)] — fejezet:vers, ill. héber szó csupasz mássalhangzókkal."""
    ki = []
    for m in TANU_JEL.finditer(szoveg):
        w = m.group(0)
        if not w[0].isdigit():
            w = re.sub('[^\u05D0-\u05EA]', '', w)
            if not w:
                continue
        ki.append((w, m.start(), m.end()))
    return ki


def tanu_szakaszok(sorok, hu):
    """Soronként (lo, hi): a sor magyar kezdete csak ezen a szakaszon belül lehet (a tanúk teljes illesztéséből)."""
    a = [(w, i) for i, x in enumerate(sorok) for w, _k, _v in tanujelek(x['jel'] + ' ' + re.sub(r'<[^>]+>', '', x['szoveg']))]
    b = tanujelek(hu)
    elso, utolso = {}, {}
    for p, q, n in difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], False).get_matching_blocks():
        for d in range(n):
            elso.setdefault(a[p + d][1], b[q + d][1])
            utolso[a[p + d][1]] = b[q + d][2]
    ki, lo = [], 0
    hik = [len(hu)] * (len(sorok) + 1)
    for i in range(len(sorok) - 1, -1, -1):
        hik[i] = elso.get(i, hik[i + 1])
    for i in range(len(sorok)):
        ki.append((lo, hik[i]))
        lo = utolso.get(i, lo)
    return ki


def sajat_jel_helyei(jel, hu, lo, hi):
    """A sor félkövér fejének pozíciói a hu[lo:hi] szakaszon (a gyakoriságszámmal is: „1_109”); a fej minden eleme egymás
    után; ha a fej hivatkozás-maradékkal kezdődik („3b. b.”, H9004), az utolsó eleme. A pontos alak („a.”) elsőbbséget kap a
    pont nélkülivel („a” névelő) szemben; az utalás („B. lent”) nem jelölő."""
    if re.fullmatch(r'\d+[a-z]\.? [a-z]\.', jel):
        jel = jel.split(' ')[-1]
    reszek = [r.rstrip('.') for r in jel.split()]
    if not reszek:
        return []
    for pont in ((r'\.', r'\.?') if jel.endswith('.') else (r'\.?',)):
        rx = (r'(?<![^\s(\[—])' + r'\s+'.join(re.escape(r).replace('`', _APO) + pont for r in reszek)
              + r'(?=[\s_:])(?! (?:lent|fent)\b)')
        hely = [m.start() for m in re.finditer(rx, hu) if lo <= m.start() < hi]
        if hely:
            return hely
    return []


def tanus_hatarok(sorok, eredmeny, hu):
    """A tanúkkal ellentmondó vagy hiányzó határok javítása helyben; vissza: ({sorindex: régi pozíció}, [(sorindex, ok)] nyitva)."""
    szak = tanu_szakaszok(sorok, hu)
    javitott, nyitott = {}, []
    for i in range(2, len(sorok)):
        x, e, (lo, hi) = sorok[i], eredmeny[i], szak[i]
        uj_szakasz = (x.get('bdb_id'), x.get('utvonal')) != (sorok[i - 1].get('bdb_id'), sorok[i - 1].get('utvonal'))
        if lo <= e[2] <= hi if e[2] is not None else not uj_szakasz:
            continue
        if not x['jel'] and HIV_CSONK.match(x['szoveg']):
            if e[2] is None:
                nyitott.append((i, 'az angol sor hivatkozás-csonk'))
                continue
        hely = sajat_jel_helyei(x['jel'], hu, lo, hi)
        if len(hely) == 1:
            javitott[i] = e[2]
            e[:] = ['illeszkedik', ' '.join(forras_jelolok(x['jel'])) or x['jel'], hely[0]]
            continue
        cim = None if x['jel'] else SZOCIKKFEJ_ELOTAG.match(x['szoveg'])
        if not hely and cim:
            for rx, horgony in szocikkfej_elotag(x):
                t = [m.start() for m in rx.finditer(hu, lo) if m.start() <= hi]
                if t:
                    javitott[i] = e[2]
                    e[:] = ['jelolo_nelkul', horgony, t[-1]]
                    break
            if i in javitott:
                continue
        nyitott.append((i, 'a saját jel %d helyen áll a tanúk között' % len(hely) if x['jel'] else 'jelölő nélküli sor'))
    return javitott, nyitott


# F241-KU28.9 (DT-F241dpw): az üres magyar cella szövege az előző sorban áll. A sor kezdetét a két nyelv közös jelei adják:
# előbb a szócikk egymáshoz illesztett igehelyei és héber szavai (`tanujelek`), a köztük maradó résben a fordításban is
# változatlan jelek (szám, alpontbetű, igetörzs, szigla, görög szó, „[…]”), végül a szófaj neve, az írásjelek sora vagy az
# egyetlen mondatvég. Ami így nem egyértelmű, nyitva marad, vagy az `URES_ITELET_UT` soronkénti ítélete dönti el.
# Mérés a szakaszonként fordított Strongok ismert határain: naplok/SZOTAR_ALAP/masodik/FOLYTATAS.md.
URES_ITELET_UT = 'eszkozok/bdb_jelolt/ures_hatar_itelet.tsv'          # strong, sorszam, kezdet_idezet; hiányzó fájl: nincs ítélet
_LATIN = 'A-Za-zÀ-ž'
KOZOS_JEL = re.compile(r'\d+(?:[a-i](?![%s]))?|[%s]+(?:[-&][%s]+)*\^[^\s,;:)]*|ᵐ\d+|[\u0370-\u03ff\u1f00-\u1fff]+|\[…\]|'
                       r'(?<![%s\u0300-\u036f])(?:[bcdghj](?=[\s.):,+])|[ae](?=[.)]))' % ((_LATIN,) * 4))
SZOFAJ = [(re.compile(a), re.compile(b)) for a, b in (
    (r'Note\b', r'Megjegyzés'), (r'Dual\b', r'[Kk]ettős szám'), (r'proper name\b', r'tulajdonnév'), (r'preposition\b', r'elöljáró'),
    (r'(?:verb|vb\.)(?![a-z])', r'ig(?:e|ét|éből|ével)(?![a-zà-ž])'), (r'adverb\b', r'határozó'),
    (r'noun\b', r'(?:(?:hímnemű|nőnemű|közös nemű)(?: (?:egyes|többes) számú)? )?főnév'), (r'adjective\b', r'melléknév'),
    (r'conjunction\b', r'kötőszó'), (r'pronoun\b', r'(?:\w+ )?névmás'), (r'interjection\b', r'indulatszó'))]
_BETU = re.compile(r'[^\W_]')
_NYITOJEL = '([{„“'
_NEVELO = re.compile(r'\W*(?:[Aa]z?)?\W*')
# magyarul a jel UTÁN álló névutó, toldalék: ha a jel mögött ilyen áll, a jel még nem az előző sor vége
_NEVUTO = re.compile(r'\W*(?:szerint|is|után|előtt|alatt|fölött|felett|mellett|helyett|között|közt|miatt|nélkül|ellen|felé|körül|óta|iránt|végett|'
                     r'szó\w*|jegyz\w*|követi\w*|\w+(?:ában|ében|ából|éből|ára|ére))(?!\w)')
_IRASJEL = re.compile(r'[;:()\[\]]|— ')


def angol_szoveg(sorok):
    """(a sorok összefűzött angol szövege címkék nélkül, a sorok kezdete benne)"""
    szoveg, kezdet = '', []
    for x in sorok:
        kezdet.append(len(szoveg))
        szoveg += re.sub(r'<[^>]+>', '', ('%s %s' % (x['jel'], x['szoveg'])).strip()) + ' '
    return szoveg, kezdet


def kozos_jelek(szoveg):
    """[(jel, kezdet, vég)]: a fordításban változatlan jelek; az igetörzs a kanonikus nevén, a magyar rag nélkül"""
    ki = []
    for m in TORZS_HU.finditer(szoveg):
        nev = re.sub(_APO, "'", m.group(1))
        ki.append((_MAGYAROS.get(nev, nev), m.start(), m.end(1)))
    foglalt = [x[1:] for x in ki]
    ki += [(m.group(), m.start(), m.end()) for m in KOZOS_JEL.finditer(szoveg) if not any(a < m.end() and m.start() < b for a, b in foglalt)]
    return sorted(ki, key=lambda x: x[1])


def _jel_elott(s, p):
    while p > 0 and s[p - 1] in _NYITOJEL:
        p -= 1
    return p


def _jel_utan(s, p, gondolatjel):
    """a jel után az előző sorhoz tartozó rész vége: a gyakoriságszám („_57”), a kötőjeles rag és a záró írásjel"""
    m = re.match(r'(?:_\d+)?(?:[,.]?-[a-záéíóöőúüű]+)?', s[p:])
    p += m.end() if m else 0
    while p < len(s) and not _BETU.match(s[p]) and s[p] not in _NYITOJEL and (gondolatjel or s[p] not in '—–'):
        p += 1
    return p


def ures_res(par, h, hossz_en, hossz_hu):
    """(az utolsó tanú vége, a következő kezdete) angolul és magyarul a `h` angol sorhatár körül; None, ha tanúba esik"""
    ae, ah, be, bh = 0, 0, hossz_en, hossz_hu
    for a, b, c, d in par:
        if b <= h:
            ae, ah = b, d
        elif a >= h:
            be, bh = a, c
            break
        else:
            return None
    return ae, ah, be, bh


def ures_hatar(en, hu, h, res):
    """(a `h` angol sorhatár helye a magyar szövegben vagy None, ok)"""
    if res is None:
        return None, 'a sorhatár egy tanú belsejébe esik'
    ae, ah, be, bh = res
    elott, sajat, koz = en[ae:h], en[h:be], hu[ah:bh]
    f, j, k = kozos_jelek(elott), kozos_jelek(sajat), kozos_jelek(koz)
    a, b, fv, je, mod = 0, len(koz), 0, len(sajat), 'tanú'
    nevek = [x[0] for x in f + j]
    if nevek and nevek == [x[0] for x in k]:
        mod = 'jelsor'
        if f:
            a, fv = k[len(f) - 1][2], f[-1][2]
        if j:
            b, je = k[len(f)][1], j[0][1]
    else:
        db_hu, db_en = collections.Counter(x[0] for x in k), collections.Counter(nevek)
        egyedi = {x[0]: x for x in k if db_hu[x[0]] == db_en[x[0]] == 1}
        for x in f:
            if x[0] in egyedi:
                a, fv, mod = egyedi[x[0]][2], x[2], 'egyedi jel'
        for x in reversed(j):
            if x[0] in egyedi:
                b, je, mod = egyedi[x[0]][1], x[1], 'egyedi jel'
        if a > b:
            return None, 'a közös jelek sorrendje eltér'
    elott, sajat, res_hu = elott[fv:], sajat[:je], koz[a:b]
    if not _BETU.search(sajat):
        if be == len(en) and je == len(en) - h:
            return None, 'a sor után nincs közös jel'
        if _BETU.search(elott) or _NEVELO.fullmatch(res_hu):
            return ah + _jel_elott(koz, b), mod + ', a sor jellel nyit'
        return None, 'a jelek közt a magyarban szöveg áll, az angolban nem'
    if not _BETU.search(elott) and (fv or ae):
        if _NEVUTO.match(res_hu):
            return None, 'az előző sor jele után névutó áll'
        if _BETU.search(res_hu):
            return ah + _jel_utan(koz, a, '—' in elott), mod + ', az előző sor jellel zár'
        return None, 'a sor eleje nincs a magyarban'
    szavak = [w for w in re.findall(r'[^\W\d_]+', elott)]
    for angol, magyar in SZOFAJ:
        if re.match(r'\W*' + angol.pattern, sajat) and len(angol.findall(elott + sajat)) == 1:
            m = list(magyar.finditer(res_hu))
            if len(m) == 1 and sum(w.lower() not in ('a', 'az') for w in re.findall(r'[^\W\d_]+', res_hu[:m[0].start()])) <= len(szavak):
                s = m[0].start()
                # a sor saját pontszáma („… l. Be Ry. 3 kötőszó”) a sorral megy, ha az előző sor angolja nem azzal zárul
                sz = re.search(r'(?<=[.;:!?)\]] )(\d{1,2})\.? $', res_hu[:s])
                if sz and not re.search(r'(?<!\d)%s\W*$' % sz.group(1), elott):
                    s = sz.start()
                return ah + _jel_elott(koz, a + s), 'szófajnév'
    irasjel, zaro = list(_IRASJEL.finditer(res_hu)), elott.rstrip()[-1:]
    if zaro and zaro in ';:)]' and _IRASJEL.findall(elott) + _IRASJEL.findall(sajat) == [m.group() for m in irasjel]:
        p = a + irasjel[len(_IRASJEL.findall(elott)) - 1].end()
        return ah + p + len(koz[p:b]) - len(koz[p:b].lstrip()), 'az írásjelek sora'
    if zaro == '.' and re.match(r'\W*[A-Z—\dIVX(]', sajat):
        veg = r'\.\s+(?=[^\W\d_a-zà-žőű]|—|\()'
        m = list(re.finditer(veg, res_hu))
        if len(m) == 1 == len(re.findall(veg, elott + sajat)):
            return ah + a + m[0].end(), 'az egyetlen mondatvég'
    return None, 'a rés mindkét oldalán lefordított szöveg áll'


def tanu_parok(en, hu):
    """[(angol kezdet, vég, magyar kezdet, vég)]: a két szöveg egymáshoz illesztett tanúi"""
    a, b, ki = tanujelek(en), tanujelek(hu), []
    for p, q, n in difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], False).get_matching_blocks():
        ki += [a[p + d][1:] + b[q + d][1:] for d in range(n)]
    return ki


def ures_itelet(ut=None):
    """{(strong, sorszam): a sor magyar szövegének eleje} a soronkénti ítéletekből; hiányzó fájlnál üres"""
    ut = ut or os.path.join(GYOKER, *URES_ITELET_UT.split('/'))
    return {(r['strong'], r['sorszam']): r['kezdet_idezet'] for r in tabla_sorok(ut)} if os.path.isfile(ut) else {}


_LATIN_BETU_SZAM = re.compile('[0-9A-Za-zÀ-ÖØ-öø-ɏḀ-ỿ]')
_SZAMLALO_JEL = re.compile(r'_\d+')


def szo_elejere(hu, p):
    """A határ nem eshet szó vagy jel közepére: a sorok összefűzése szóközt illesztene oda. `_<szám>` jelre eső határ
    ELŐRE lép (a jel az előző sor végén marad, a sor a jel utáni első nem szóköz jellel kezdődik); latin betűre vagy számra
    eső határ a szó (`X-ban`) elejére lép vissza. Írásjelre eső határ, héber betű és mellékjel nem mozdul."""
    for m in _SZAMLALO_JEL.finditer(hu):
        if m.start() <= p < m.end():
            return len(hu) - len(hu[m.end():].lstrip())
    if p < len(hu) and _LATIN_BETU_SZAM.match(hu[p]):
        while p and (hu[p - 1] in '_-' or _LATIN_BETU_SZAM.match(hu[p - 1])):
            p -= 1
    return p


def ures_hatarok(strong, sorok, eredmeny, hu, itelet):
    """Az üres sorok kezdete helyben; vissza: ({sorindex: ok}, [(sorindex, ok)] nyitva). Más sor kezdete nem változik."""
    ures = [i for i in range(2, len(sorok)) if eredmeny[i][2] is None and sorok[i]['szoveg'].strip()]
    if not ures:
        return {}, []
    en, kezdet = angol_szoveg(sorok)
    par, kitoltve, nyitott = tanu_parok(en, hu), {}, []
    for i in ures:
        res = ures_res(par, kezdet[i], len(en), len(hu))
        p, ok = ures_hatar(en, hu, kezdet[i], res)
        idezet = itelet.get((strong, sorok[i]['sorszam']))
        if p is None and res and idezet:
            hely = [m.start() for m in re.finditer(re.escape(idezet), hu) if res[1] <= m.start() <= res[3]]
            p, ok = (hely[0], 'soronkénti ítélet') if len(hely) == 1 else (None, 'az ítélet idézete %d helyen áll' % len(hely))
        if p is not None:
            p = szo_elejere(hu, p)
        elozo = max([e[2] for e in eredmeny[:i] if e[2] is not None], default=0)
        koveto = min([e[2] for e in eredmeny[i + 1:] if e[2] is not None], default=len(hu))
        if p is not None and not elozo < p < koveto:
            p, ok = None, 'a határ nem a két szomszédos kitöltött sor közé esik'
        if p is None:
            nyitott.append((i, ok))
        else:
            eredmeny[i][2] = p
            kitoltve[i] = ok
    return kitoltve, nyitott


URES_NYITOTT = []          # a `general` tölti: (strong, sorszam, ok)
HATAR_NYITOTT = []         # a `general` tölti: (strong, sorszam, ok)


# A határkapu név szerinti kivételei (F241-KI23.21); ma nincs. A H3651 24 és a hivatkozás-csonk hét sora az üres cellák
# rendezése óta (F241-KU28.9, soronkénti ítélet) saját szöveget kap.
HATAR_KIVETEL = frozenset()


def hatar_hibak(sorok_szak, sorok_hu, kivetel=frozenset(HATAR_KIVETEL)):
    """A határkapu (F241-KI23.21) minden soron: [(strong, sorszam, fajta, leírás)]. `ures`: a magyar cella üres, pedig a sor
    új lap-szakaszt (szócikk + útvonal) nyit és van angol szövege; `csuszott`: a sor igehelye vagy héber szava a magyarban
    egy másik lap-szakasz cellájában áll. A címsor és a `kivetel` kimarad; az azonos lap-szakaszon belüli üres folytatás
    nem hiba (a lap a szakaszt összefűzve mutatja)."""
    hu_k = {(r['strong'], r['sorszam']): r for r in sorok_hu}
    strongonkent = collections.OrderedDict()
    for r in sorok_szak:
        if (r['strong'], r['sorszam']) in hu_k:
            strongonkent.setdefault(r['strong'], []).append(r)
    ki = []
    for st, sorok in strongonkent.items():
        sorok = FOLY.utvonal_oroklo(sorok)
        magyar = [hu_k[(st, r['sorszam'])]['szoveg_hu'] for r in sorok]
        szakasz = [(r['bdb_id'], r['utvonal']) for r in sorok]
        a = [(w, i) for i, r in enumerate(sorok) for w, _k, _v in tanujelek(r['jel'] + ' ' + re.sub(r'<[^>]+>', '', r['szoveg']))]
        b = [(w, i) for i, t in enumerate(magyar) for w, _k, _v in tanujelek(t)]
        mashol = {}
        if [x[0] for x in a] != [x[0] for x in b] or [x[1] for x in a] != [x[1] for x in b]:
            for p, q, n in difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], False).get_matching_blocks():
                for d in range(n):
                    i, j = a[p + d][1], b[q + d][1]
                    if szakasz[i] != szakasz[j]:
                        mashol.setdefault(i, (sorok[j]['sorszam'], a[p + d][0]))
        for i, r in enumerate(sorok):
            if r['utvonal'] == 'cim' or (st, r['sorszam']) in kivetel:
                continue
            if i in mashol:
                ki.append((st, r['sorszam'], 'csuszott', 'a(z) %s a magyarban a %s. sorban áll' % (mashol[i][1], mashol[i][0])))
            elif i and not magyar[i].strip() and r['szoveg'].strip() and szakasz[i] != szakasz[i - 1]:
                ki.append((st, r['sorszam'], 'ures', 'új szakasz magyar szöveg nélkül'))
    return ki


def tabla_sorok(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def hatar_lista(regi, uj, ut):
    """A mai tábla és a friss generálás eltérő cellái (F241-KI23.21), egy sor egy cella; állító ellenőrzés: a Strong összefűzött
    magyar szövege szóköz nélkül karakterre azonos (csak a határ mozdul). -> a sorok száma."""
    uj = [dict(zip(FEJLEC, r)) for r in uj]
    if [(r['strong'], r['sorszam']) for r in regi] != [(r['strong'], r['sorszam']) for r in uj]:
        raise ValueError('a tábla és a generálás sorkulcsai eltérnek')
    osszes = [collections.defaultdict(str), collections.defaultdict(str)]
    for o, sorok in zip(osszes, (regi, uj)):
        for r in sorok:
            o[r['strong']] += ''.join(r['szoveg_hu'].split())
    elter = [st for st in osszes[0] if osszes[0][st] != osszes[1][st]]
    if elter:
        raise ValueError('nem csak a határ mozdul: %s' % elter[:5])

    def sha(t):
        return hashlib.sha1(t.encode('utf-8')).hexdigest()
    ki = ['\t'.join(('strong', 'sorszam', 'utvonal', 'regi_kategoria', 'uj_kategoria', 'regi_kezdet', 'uj_kezdet', 'regi_hossz',
                     'uj_hossz', 'regi_sha1', 'uj_sha1', 'uj_eleje'))]
    for a, b in zip(regi, uj):
        if a['szoveg_hu'] != b['szoveg_hu']:
            ki.append('\t'.join((a['strong'], a['sorszam'], a['utvonal'], a['kategoria'], b['kategoria'], a['hu_kezdet'],
                                 b['hu_kezdet'], a['hu_hossz'], b['hu_hossz'], sha(a['szoveg_hu']), sha(b['szoveg_hu']),
                                 b['szoveg_hu'][:80])))
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# proveniencia: scope=a bdb_szakasz_hu.tsv eltérő cellái a javított illesztővel | forras=adat/bdb_szakaszok.tsv@%s + '
                'adat/forditasok.tsv@%s + kód@%s\n' % (sha256_fajl(TABLA)[:12], sha256_fajl(FORD)[:12], kod_hash()[:12]))
        f.write('\n'.join(ki) + '\n')
    return len(ki) - 1


def szocikkhatar_jelentesek(sorok_szak, sorok_hu):
    """A 2.32 szócikkhatáron át elnyelt sorai (az `ellenoriz.py` 27. szabályának mérése minden Strongra, nem csak a lapokéra):
    [(strong, sorszam, bdb_id, az elnyelő sor bdb_id-je, sorszáma)]. `sorok_szak`: a 2.30 sorai (dict), `sorok_hu`: a 2.32-éi."""
    hu_k = {(r['strong'], r['sorszam']): r for r in sorok_hu}
    strongonkent = collections.OrderedDict()
    for r in sorok_szak:
        strongonkent.setdefault(r['strong'], []).append(r)
    ki = []
    for st, sorok in strongonkent.items():
        if len(set(r['bdb_id'] for r in sorok if r['bdb_id'])) < 2:
            continue
        utolso = None
        for r in sorok:
            h = hu_k.get((st, r['sorszam'])) or {}
            if h.get('szoveg_hu'):
                utolso = r
            elif (h.get('kategoria') == 'jelolo_nelkul' and utolso is not None and r['utvonal'] != 'cim'
                  and utolso.get('bdb_id') != r.get('bdb_id')):
                ki.append((st, r['sorszam'], r['bdb_id'], utolso['bdb_id'], utolso['sorszam']))
    return ki


def szakasz_sorok(sorok, sz11):
    """Az igazolt 1:1-es Strong sorai: [(kategória, horgony, hu_kezdet, szoveg_hu)]; a `hu_kezdet` a közös összefűző szövegében
    (a `sz<n>` sorok egy szóközzel) áll."""
    ki, p = [], 0
    for x in sorok:
        n = int(x['sorszam'])
        hu = sz11[n]
        sz = hu.strip()
        ki.append(('szakasz', 'sz%d' % n, p + (len(hu) - len(hu.lstrip())), sz))
        p += len(hu) + 1
    return ki


def general(ts, csak=None, egy_az_egyhez=True, tabla=None, ford_ut=None, hatar_javitas=True):
    """A tábla sorai a mai bemenetből; `csak` (Strong-halmaz) megadásakor csak ezeké — ugyanaz a kód, ugyanaz a kimenet,
    mint a teljes generálás e Strongokra eső sorai (a Strongonkénti illesztés független). `egy_az_egyhez=False`: a
    DT-F123y előtti viselkedés (csak a mérésnek, F123.BDBILL). `tabla`, `ford_ut`: más bemeneti útvonal (az
    `ellenoriz.py` 26. szabálya a saját `adat_dir`-jéből hívja). `hatar_javitas=False`: a két tanú szerinti határjavítás
    (`tanus_hatarok`) nélkül, csak a határlista méréséhez (`folytatas_jelolt.py ujraszamol`)."""
    tab = collections.OrderedDict()
    with open(tabla or TABLA, encoding='utf-8', newline='') as f:
        s = f.read().split('\n')
    fej = s[2].split('\t')
    for x in s[3:]:
        if x:
            d = dict(zip(fej, x.split('\t')))
            tab.setdefault(d['strong'], []).append(d)
    ford = forditasok(ford_ut, tabla)
    ki, stat, sor_stat = [], collections.Counter(), collections.Counter()
    nincs = []
    del HATAR_NYITOTT[:], URES_NYITOTT[:]
    itelet = ures_itelet()
    for st in sorted(ford):
        if csak is not None and st not in csak:
            continue
        if st not in tab:
            nincs.append(st)
            continue
        sorok, hu = tab[st], ford[st]['forditas_hu']
        sz11 = ford[st]['szakaszonkent'] if egy_az_egyhez else None
        if sz11 is not None:
            stat[('szigoru', 'szakasz')] += 1
            stat[('horgonyos', 'szakasz')] += 1
            for x, (kat, horgony, p, szoveg_hu) in zip(sorok, szakasz_sorok(sorok, sz11)):
                sor_stat[kat] += 1
                ki.append([st, x['sorszam'], x['bdb_id'], x.get('szakasz', ''), x['resz'], x['utvonal'], x['jel'], kat, horgony,
                           str(p), str(len(szoveg_hu)), szoveg_hu.replace('\t', ' ').replace('\n', ' '), ford[st]['forras_hash'],
                           'scope=%s | forras=bdb_jelolt/hu_illeszt.py (fejléc; %s 1:1) | ts=%s' % (st, horgony, ts)])
            continue
        jeloles = ''
        if egy_az_egyhez and ford[st]['nem_igazolt']:
            jeloles = '; szakaszos fordítás, 1:1 nem igazolt: %s' % ford[st]['nem_igazolt']
        eredmeny, szigoru, horgonyos = strong_illeszt(sorok, hu)
        # a `folytatas` jelű sor nem nyit szakaszt: a határ a logikai szakasz szerint kell (F241-KI23.21)
        javitott, hatar_nyitva = tanus_hatarok(FOLY.utvonal_oroklo(sorok), eredmeny, hu) if hatar_javitas else ({}, [])
        if sorok[1:] and sorok[1]['utvonal'] == 'fej' and eredmeny[1][2] is None:
            eredmeny[1][2] = 0                         # a fej a magyar szöveg elejét kapja (lent is); az üres sorok ennél később
        kitoltve, nyitva = ures_hatarok(st, sorok, eredmeny, hu, itelet) if hatar_javitas else ({}, [])
        HATAR_NYITOTT.extend((st, sorok[i]['sorszam'], ok) for i, ok in hatar_nyitva if i not in kitoltve)
        URES_NYITOTT.extend((st, sorok[i]['sorszam'], ok) for i, ok in nyitva)
        stat[('szigoru', szigoru)] += 1
        stat[('horgonyos', horgonyos)] += 1
        poziciok = sorted(set([0] + [e[2] for e in eredmeny if e[2] is not None]))
        elozok = []
        for i, (x, e) in enumerate(zip(sorok, eredmeny)):
            kat, horgony, p = e
            if x['sorszam'] in ('1', '2') and kat == 'jelolo_nelkul' and x['utvonal'] in ('cim', 'fej'):
                p = 0 if x['sorszam'] == '1' or x['utvonal'] == 'fej' else None
            if x['sorszam'] == '1':
                p = None                               # a cím: a magyar szövegben nincs külön része
            if x['sorszam'] == '2' and p is None and x['utvonal'] == 'fej':
                p = 0
            if p is not None:
                kov = next((q for q in poziciok if q > p), len(hu))
                szoveg_hu = hu[p:kov].strip()
            else:
                szoveg_hu = ''
            sor_stat[kat] += 1
            ki.append([st, x['sorszam'], x['bdb_id'], x.get('szakasz', ''), x['resz'], x['utvonal'], x['jel'], kat, horgony,
                       '' if p is None else str(p), '' if p is None else str(len(szoveg_hu)),
                       szoveg_hu.replace('\t', ' ').replace('\n', ' '), ford[st]['forras_hash'],
                       'scope=%s | forras=bdb_jelolt/hu_illeszt.py (fejléc%s%s) | ts=%s'
                       % (st, jeloles, ('; szócikkfej a címszónál' if kat == 'jelolo_nelkul' and horgony else '')
                          + ('; határ az igehelyek és a héber szavak szerint' if i in javitott else '')
                          + ('; a sor kezdete: %s' % kitoltve[i] if i in kitoltve else '')
                          + (folytatas_mondat(x, elozok) if FOLY.folytatas_e(x) and not szoveg_hu else ''), ts)])
            elozok.append((x, szoveg_hu))
    return szocikkhatar_kezi(ki, ts), stat, sor_stat, nincs, len(ford)


# F182 javítókör (A17 / K56, DT-F182q; a `bdb_vers_jelentes.JELENTESPONT_KEZI` mintája): tételes, kézi szócikkhatár-javítás.
# A horgonyos illesztés a jelölő nélküli szócikkfej magyar szövegét az előző szócikk utolsó sorában hagyta (az `ellenoriz.py`
# 27. szabályának jelentése). Kulcs: (Strong, a forrássor sorszáma); érték: (a célsor sorszáma — a következő szócikk feje —,
# a fej magyar szövegének horgonya, a horgony előtt álló szavak száma (a héber címszó és a római szám), indok a forrás
# idézetével). A vágás a horgony előtti szavaknál; a célsor üres kell legyen; ha a horgony nem pontosan egyszer áll, a
# generálás megáll (a forrás változott: a tételt újra kell nézni). Az illesztő lánc általános javítása: N-F182f.
# F202.1: az általános szabály (`szocikkfej_horgony`) a három HAMART-tételt (H2403 17→18, H7451 16→18, H7451 21→23) bájtra
# ugyanígy vágja (a `hu_kezdet` is azonos), ezért a tételek kivezetve; a mechanizmus marad annak a szócikkfejnek, amelynek a
# forrássora nem héber címszóval nyit (`teszt_hu_illeszt.Szocikkhatar`).
SZOCIKKHATAR_KEZI = {}


def folytatas_mondat(sor, elozok):
    """A magyar szöveg nélküli folytatássor `proveniencia`-mondata. `elozok`: a Strong megelőző sorai [(sor, szoveg_hu)]. Ha a
    logikai szakaszban (a fő sorig visszafelé) nincs magyar szöveg, a mondat a legközelebbi kitöltött sor számát nevezi meg."""
    hol = 'az előző sorban'
    for x, t in reversed(elozok):
        if t:
            break
        if not FOLY.folytatas_e(x):
            n = next((y['sorszam'] for y, u in reversed(elozok) if u), None)
            if n:
                hol = 'a(z) %s. sorban' % n
            break
    return '; folytatás (%s), a szövege %s' % (sor[FOLY.OSZLOP], hol)


class SzocikkhatarHiba(Exception):
    pass


def szocikkhatar_kezi(ki, ts):
    """A `SZOCIKKHATAR_KEZI` tételei a kész sorokon (helyben): a forrássor szövege a horgony előtti szavaknál kettéválik, a
    második rész a célsor (a következő szócikk feje) szövege; mindkét sor `hu_hossz`-a, a célsor `hu_kezdet`-e és
    `proveniencia`-ja (`scope=manual`) frissül. Részleges generálásnál a hiányzó Strong tétele kimarad."""
    idx = {(r[0], r[1]): r for r in ki}
    for (st, n), (cel, horgony, elotte, _indok) in sorted(SZOCIKKHATAR_KEZI.items()):
        f, c = idx.get((st, n)), idx.get((st, cel))
        if f is None and c is None:
            continue
        if f is None or c is None:
            raise SzocikkhatarHiba('%s: a %s vagy a %s sor hiányzik' % (st, n, cel))
        if f[11].count(horgony) != 1:
            raise SzocikkhatarHiba('%s %s: a horgony (%r) nem pontosan egyszer áll a sorban' % (st, n, horgony))
        if c[11]:
            raise SzocikkhatarHiba('%s %s: a célsor nem üres' % (st, cel))
        eleje = f[11][:f[11].index(horgony)].split(' ')
        vag = len(' '.join(eleje[:len(eleje) - elotte]))
        uj_f, uj_c = f[11][:vag].rstrip(), f[11][vag:].strip()
        kezdet = int(f[9]) + f[11].index(uj_c) if f[9] else ''
        f[10], f[11] = str(len(uj_f)), uj_f
        c[9], c[10], c[11] = str(kezdet), str(len(uj_c)), uj_c
        c[13] = ('scope=manual | forras=bdb_jelolt/hu_illeszt.py SZOCIKKHATAR_KEZI, a %s %s. sorából vágva | ts=%s'
                 % (st, n, ts))
    return ki


def fajl_szoveg(sorok, ts):
    fej = ['# GENERÁLT: eszkozok/bdb_jelolt/hu_illeszt.py --ts %s — kézzel nem szerkesztendő (F107, 7. lépés; séma: adat/SEMA.md, bdb_szakasz_hu.tsv).' % ts,
           '# forras: adat/bdb_szakaszok.tsv@%s + adat/forditasok.tsv@%s (csak olvasva) + eszkozok/forditas_kapuk.py@%s + kód@%s'
           % (sha256_fajl(TABLA)[:12], sha256_fajl(FORD)[:12],
              sha256_fajl(os.path.join(GYOKER, 'eszkozok', 'forditas_kapuk.py'))[:12], kod_hash()[:12]),
           '\t'.join(FEJLEC)]
    return '\n'.join(fej + ['\t'.join(s) for s in sorok]) + '\n'


PROV_TS = re.compile(r' \| ts=[^|]*$')


def kapu_elteresek(adat_dir):
    """Az `ellenoriz.py` 26. szabálya (F123.BDBILL, DT-F123z): a commitolt `bdb_szakasz_hu.tsv` törzse egyezik-e azzal, amit
    a mai `bdb_szakaszok.tsv` + `forditasok.tsv` ad. A fejléc (a bemenetek hash-e) és a
    `proveniencia` `ts=` része nem számít, így a BDB-sort nem érintő `forditasok.tsv`-változás nem bukik. -> az eltérések
    Strongonként (lista; üres = egyezik): a fordítás megvan, de a táblában nincs sora; a tábla sora elavult (kategória, szöveg,
    `forditas_forras_hash` vagy a proveniencia jelölése más); fölös sor."""
    ki_ut = os.path.join(adat_dir, 'bdb_szakasz_hu.tsv')
    if not os.path.exists(ki_ut):
        return ['nincs adat/bdb_szakasz_hu.tsv']
    uj = general('kapu', tabla=os.path.join(adat_dir, 'bdb_szakaszok.tsv'), ford_ut=os.path.join(adat_dir, 'forditasok.tsv'))[0]

    def kulcsolt(sorok):
        d = collections.OrderedDict()
        for x in sorok:
            d.setdefault(x[0], collections.OrderedDict())[x[1]] = tuple(x[:-1]) + (PROV_TS.sub('', x[-1]),)
        return d

    with open(ki_ut, encoding='utf-8', newline='') as f:
        regi = kulcsolt([x.rstrip('\r').split('\t') for x in f.read().split('\n')[3:] if x.strip()])
    uj = kulcsolt(uj)
    hibak = []
    for st, sorok in uj.items():
        if st not in regi:
            hibak.append('%s: van BDB-fordítása, de a bdb_szakasz_hu.tsv-ben nincs sora' % st)
            continue
        elt = [n for n in sorok if regi[st].get(n) != sorok[n]] + [n for n in regi[st] if n not in sorok]
        if elt:
            hibak.append('%s: %d sor elavult vagy eltér (pl. %s)' % (st, len(elt), ', '.join(elt[:5])))
    for st in regi:
        if st not in uj:
            hibak.append('%s: fölös Strong a bdb_szakasz_hu.tsv-ben (nincs BDB-fordítása vagy szakasza)' % st)
    return hibak


RESZLEGES = ' Részleges frissítés:'


def reszleges_szoveg(regi, uj_sorok, csak, ts):
    """A meglévő tábla szövege, amelyben csak a `csak` Strongjainak sorai cserélődnek a friss generálásra (ISTENTISZT-001
    arany lap, 2026-10-29: a H8034 a teljes frissítés előtt). A többi sor bájtra változatlan; a csere Strongjainak
    sorkulcsa (strong + sorszam) azonos kell legyen. Az első fejlécsor a `--ts`-t megtartja, és jelöli a részleges
    frissítést (a bemenetek hash-ével); a `# forras` sor a teljes generálásé marad."""
    if '\r' in regi:
        raise ValueError('a tábla CRLF-es: a részleges csere csak az LF-es (eol=lf) táblán bájthű')
    s = regi.split('\n')
    if not (s[0].startswith('# GENERÁLT:') and s[1].startswith('# forras:') and s[-1] == ''):
        raise ValueError('a tábla fejléce vagy vége nem a várt')
    uj = collections.OrderedDict()
    for r in uj_sorok:
        uj.setdefault(r[0], []).append('\t'.join(r))
    hiany = sorted(set(csak) - set(uj))
    if hiany:
        raise ValueError('a friss generálásban nincs: %s' % hiany)
    test = list(s[3:-1])
    for st, ujak in uj.items():
        idx = [i for i, x in enumerate(test) if x.split('\t', 1)[0] == st]
        if [test[i].split('\t')[1] for i in idx] != [x.split('\t')[1] for x in ujak] or idx != list(range(idx[0], idx[-1] + 1)):
            raise ValueError('%s: a sorkulcsok nem egyeznek a táblával' % st)
        test[idx[0]:idx[-1] + 1] = ujak
    # a korábbi részleges frissítések jelölése megmarad (F144: a H4397, H8034, H9004 a H0001 … előtt); csak az azonos
    # Strong-halmazé cserélődik, így a jelölés ismételhető
    darabok = s[0].split(RESZLEGES)
    lista = ', '.join(sorted(csak))
    elso = darabok[0] + ''.join(RESZLEGES + d for d in darabok[1:] if d.split(' (--strong')[0].strip() != lista)
    jel = ('%s %s (--strong, ts=%s; adat/forditasok.tsv@%s, kód@%s); a többi sor a --ts szerinti generálásé.'
           % (RESZLEGES, lista, ts, sha256_fajl(FORD)[:12], kod_hash()[:12]))
    return '\n'.join([elso + jel, s[1], s[2]] + test + [''])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ts', default=datetime.date.today().isoformat())
    ap.add_argument('--meres', action='store_true')
    ap.add_argument('--ellenoriz', action='store_true')
    ap.add_argument('--strong', default='', help='részleges frissítés: csak ezek a Strongok (vesszővel), a többi sor marad')
    ap.add_argument('--hatar-lista', default='', metavar='UT', help='az eltérő cellák listája; a tábla nem íródik')
    ap.add_argument('--hatar-kapu', action='store_true', help='a határkapu a mai táblán; a tábla nem íródik')
    a = ap.parse_args()
    if a.hatar_kapu:
        hibak = hatar_hibak(tabla_sorok(TABLA), tabla_sorok(KI_UT))
        print('határkapu: %d hiba, %s; név szerinti kivétel: %d' % (len(hibak), dict(collections.Counter(h[2] for h in hibak)), len(HATAR_KIVETEL)))
        for h in hibak[:10]:
            print('  %s %s [%s] %s' % h)
        # a `folytatas` jel után a hivatkozás-csonk kivétele fölöslegessé válhat: név szerint kiírva, a listából kézzel kerül ki
        kell = {h[:2] for h in hatar_hibak(tabla_sorok(TABLA), tabla_sorok(KI_UT), frozenset())}
        print('fölösleges kivétel: %s' % (', '.join('%s %s' % k for k in sorted(HATAR_KIVETEL - kell)) or 'nincs'))
        return 1 if hibak else 0
    csak = set(x.strip() for x in a.strong.split(',') if x.strip()) or None
    sorok, stat, sor_stat, nincs, n = general(a.ts, csak)
    print('Strong (fordítással): %d; a táblában nincs: %d %s' % (n, len(nincs), nincs))
    print('Strong-szint, szigorú (_illeszt, mint a kiinduló 355/89/230): %s' % {k[1]: v for k, v in stat.items() if k[0] == 'szigoru'})
    print('Strong-szint, horgonnyal: %s' % {k[1]: v for k, v in stat.items() if k[0] == 'horgonyos'})
    print('sor: %d; %s' % (len(sorok), dict(sor_stat)))
    if a.meres:
        return 0
    if a.hatar_lista:
        print('eltérő cella: %d -> %s' % (hatar_lista(tabla_sorok(KI_UT), sorok, a.hatar_lista), a.hatar_lista))
        return 0
    if csak:
        with open(KI_UT, encoding='utf-8', newline='') as f:
            regi = f.read()
        if a.ellenoriz:
            tabla = [x for x in regi.split('\n')[3:] if x.split('\t', 1)[0] in csak]
            if tabla != ['\t'.join(r) for r in sorok]:
                print('ELTÉR (%s): %s' % (', '.join(sorted(csak)), KI_UT))
                return 1
            print('azonos (%s): %s' % (', '.join(sorted(csak)), KI_UT))
            return 0
        with open(KI_UT, 'w', encoding='utf-8', newline='\n') as f:
            f.write(reszleges_szoveg(regi, sorok, csak, a.ts))
        print('részlegesen írva (%s): %s' % (', '.join(sorted(csak)), KI_UT))
        return 0
    szoveg = fajl_szoveg(sorok, a.ts)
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
