#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""proza_allitas.py -- F200: a lexikonlap értelmező prózájának versre hivatkozó állításai a vers és az adat mellett.

A kézi forrás (`motivumok/<ID>.md`) értelmező réseiből (`<!-- RÉS-KEZDET: … -->` … `<!-- RÉS-VÉGE: … -->`) és a
motívum `adat/elofordulasok.tsv`-sorainak `kapcsolodas` prózájából kigyűjti a versre hivatkozó mondatokat
(igehely-felismerés a `konkordancia/Konyv_normalizalo_tabla.tsv` szerint), és ahol lehet, gépileg ellenőrzi őket:

- **szójelenlét** („a föld szava nélkül”, „a föld szava … áll”, „más héber szóval”): a vers TAHOT/TAGNT Strong-sorai;
- **szópár** (a forrásban a „szópárja (…; …)” felsorolás, a feloldás a `gerinc_elem` + a vers Strong-sorai):
  mindkét szó a versben áll-e;
- **szám** („47 helyet”, „hat újszövetségi helyén”, „a szó 211 versben áll”): az `adat/elofordulasok.tsv` sorai,
  illetve a TAHOT/TAGNT versszáma;
- **idézet** (`„…”`, legalább három szó): a Károli 1908 szövege, az olvasói kapu egyeztetésével
  (`olvasoi_kapu.karoli_egyezik`, az E34-gyel azonos tűréssel).

F206 (a HAMART-001 lektori körének két ismétlődő hibaosztálya, ⚑ jelzéssel a kézi listán):

- **kapcsolat-állítás** („utal vissza”, „visszatér”, „visszhangzik”, „felidézi”): a hely kapcsolat-sora
  (`adat/kapcsolatok.tsv`, a motívum sorai; kapcsolat-adat nélküli motívumon a próba nem fut). A `kapcsolodas`-sornál ⚑, ha a helynek nincs kapcsolat-sora, vagy egyik
  sora sem `magas` bizonyosságú; a rés mondatánál ⚑, ha a megnevezett (a motívumban álló) helynek nincs
  kapcsolat-sora;
- **hatókör**: a mondat egy helycsoport (a motívum, az újszövetségi … helyei) minden helyére a lánc szavát állítja,
  miközben a csoportban tematikus hely is van (a `gerinc_elem` `tematikus:` kezdetű: a lánc szava nélkül áll).

Ahol az állítás nem gépies (ki az alany, mi telik meg mivel, mire utal vissza), az ellenőrzési listára kerül: az
állítás, a Károli-vers és a héber/görög sor egymás mellett, a gépi jelzésekkel (⚑: a magyar szó a versben más
héber/görög szót fordít, mint a lánc szava; a szó nincs a versben). A listát az állítás-ellenőr (F2,
`.claude/agents/allitas-ellenor.md`) ítéli, állításonként; az eszköz modellt nem hív. Egy K-tétel = egy állítás (a
mondat), a benne idézett igehelyekkel.

F224.4 (a cikkírás új menete; az ISTENTISZT-001 mérése, 2026-11-15: a kinyerés hézaga) — három új K-fajta, csak a rés
mondatain:

- **szám + kapcsolat/erősség** („három kapcsolat erős”, „hét helyéből ötben”): a kapcsolat-tábla (`adat/kapcsolatok.tsv`)
  sorai bizonyosság szerint, illetve a bekezdés felsorolt igehelyei; ha a mondat száma nem egyezik a tábla azonos
  bizonyosságú sorainak számával, ELTÉR-jellegű JELENTÉS;
- **belső utalás** („l. 10. szakasz”, „a Vitatott pontok tárgyalja”): a célpont (a forrás vagy a generált lap címsora)
  létezik-e; ha nem, ELTÉR-jellegű JELENTÉS;
- **„nem dönti el”** típusú mondat: a pont igehelyei (a bekezdésből) és a lap más mondatai, amelyek ugyanezekre a
  helyekre támaszkodnak (a bíráló és az F2 7. kérdése: a lap két helyének ellentmondása).

Az új fajták soha nem adnak gépi ELTÉR-ítéletet: az E41 HIBA-szintje és hatóköre nem változik; a `--kapu` a régi
sorait változatlanul írja, és motívumonként külön JELENTÉS-sort ad az ELTÉR-jellegű új tételekre (a HIBA-szintre
emelés javaslata: N-F224a). A régi K-tételek számozása nem változik: az új fajta, amely régi K-tétel nélküli mondaton
áll, a régiek után kap számot.

F224.14 (N-F224c; az F224.13 próbájának két kinyerési hézaga) — két további új K-fajta:

- **idézeten túl**: a mondat Károli-idézete gépileg egyezik, de a mondat az idézeten és az igehelyen kívül is állít
  (legalább `IDEZET_MARADEK_MIN` tartalmi szó: „ugyanaz a formula áll Illés és a Baál prófétáinak szájában, és a vers
  maga kimondja …: „…””); eddig az ilyen mondat kézi tétel nélkül maradt;
- **szabály-mondat**: a rés igehely nélküli mondata, amely a motívum határát mondja ki („Ide az a hely tartozik,
  amelyben …”, „… nem tartozik ide”); bizonyíték: a gerinc-szavak sorrendje a motívum minden helyén, a többségtől
  eltérő helyek név szerint.

F224.15 (a C-futás ISTENTISZT-hibái: a hibát a mondaton kívüli adat hordozza) — a kézi lista minden K-tétele alatt
„Mondaton kívüli adat”: a hely funkció-mezője (csak a hely saját adatsor-tételénél, N-F224f); szótári hivatkozásnál a szótár (BDB/Thayer vers-jelentés tábla) versei a
motívum helyeire, az elutasított és a nyitott jelöltekre és a többire bontva; a gerinc-szavak környezete az angol
tükörfordításban (ki beszél, ki cselekszik, kinek a neve); a lap más mondatai ugyanarról a forrásról (Targum, LXX,
Vulgata, BDB, Thayer, szövegkiadás); Targum-hivatkozásnál a Targum sora. Ítéletet nem ad; az F2 bemenete.

Kimenet: `naplok/ALLITAS_<ID>.md` (soronként: állítás | vers | gépi ítélet: egyezik / ELTÉR / kézi | bizonyíték).
Kapu-szint: egy motívumra futtatva JELENTÉS (a kilépőkód 0; `--szigoru`: 1, ha van ELTÉR-sor).

**`--kapu` (F200.7, E41, HIBA; N-F200d, DT-F200e):** minden `motivumok/<ID>.md` kézi forráson, amely új formájú, az ELTÉR-sor
(gépi ítélet) HIBA: a kilépőkód 1. A kézi ellenőrzési lista (⚑) és a „kézi” sorok JELENTÉS maradnak. Új formájú a forrás,
ha a próza a 10-es sablon szerint készült: a lánc szavait megnevezi (a `Szokeszlet` nem üres), vagy a forrás NAPLÓ-sora
a `10_PaRDeS_U3_proza_prompt_sablon.md`-re hivatkozik. A régi formájú forrás (a lánc szava nincs megnevezve: N-F200c)
kimarad, és a kimenet ezt soronként kimondja (az ELTÉR-sorainak száma tájékoztatásul áll, nem gátol). A mérés és az ok:
`naplok/F200_HIBA_SZINT_MERES.md`.

**KI22.12 (próza-frissesség, az E41 része):** az `adat/proza_forras.tsv` (`id, allitas, forrasfajl, kulcs, hash`) egy
prózaállítást a mögötte álló adatsorokhoz köt: a `kulcs` `*` (az egész fájl) vagy `oszlop=érték & …` (csak `.tsv`).
A `hash` sha256: `.tsv` forrásnál a fejlécsor és a talált (a `*` kulcsnál: minden nem `#`, nem üres) sorok, rendezve —
a sorrend és a `#` sor változása nem jelez; más fájlnál (`*`) minden nem üres sor, a fájl sorrendjében (a `#` is). A
`--kapu` a motívumsorok után külön szakaszban méri: a változott vagy eltűnt forrássor („újra egyeztetendő”), az árva
állítás (a mondat a `motivumok/<ID>.md` `<!-- … -->` megjegyzésein kívül, szóhatáron már nem áll), az önmagára a táblára
hivatkozó sor, a kikommentelt (tabot tartalmazó `#`) adatsor és a hibás tábla HIBA; a hiányzó tábla és a sor nélküli új
formájú motívum „NINCS MÉRVE” (nem bukik). Korlát: a táblából hiányzó állítást a kapu nem jelzi, ha a motívumnak más sora
van. A hash-t kézzel nem írjuk: `--frissesseg-ir <bemenet.tsv>` (`id, allitas, forrasfajl, kulcs`) számolja, és csak a megnevezett sorokhoz nyúl.

`--lektor <fájl>`: összevetés egy lektori kérdéslistával (`naplok/KIADAS_<ID>_lektor.md` szerkezet): a pontossági
tételek (a „Mi a gond” sor az 1. vagy a 4. kérdést nevezi) közül hányat fog meg gépileg, hányat tesz kézi listára,
hányat nem lát. Ez a jelentés első sora.

**`--tanulmany <fájl>` (F205 M3, a brief 2. szakaszának 8. pontja):** az igeszakasz-tanulmány prózája és a 2. sablon
4/b. pontjának igehelyenkénti jelölt blokkjai a motívumforrás helyett; új ellenőrző logika nincs, csak új bemenet. A
próza a rések szabályai szerint kerül egységekbe, a blokk olvasói szövegei (a `tanulmany_kinyer.py` elemzője és
`olvasoi_szovegek`-e, importálva) a blokk saját igehelyére szólnak, mint a `kapcsolodas`-próza. A motívum-környezet
(adatsorok, kapcsolat- és jelölt-sorok) egyetlen motívumé: a blokkok egyetlen motívuma, vagy a `--motivum ID`. Több
blokkmotívumnál a `--motivum` kötelező (a számpróba alapja nem lehet az összevont darabszám; a futás motívumonként
megy), és a más motívum blokkja kimarad. A blokk
alaki hibáját (a kinyerő megállási okai) a jelentés fejléce sorolja; a hibás fejlécű blokk és a hibás pont kimarad,
a hiányos blokk meglévő szövege a próbákon megy át. Ismert korlát: a
tanulmány könyvnév nélküli helyei („(12:6)”) nem igehelyek a felismerés számára. Kimenet:
`naplok/ALLITAS_TANULMANY_<fájlnév>.md`. A tanulmány nem része a `--kapu`-nak (E41).

A TSV-k olvasása `split('\t')` (CLAUDE.md); a `karoli_strong/parok_<könyv>.tsv` párosítás modell-kimenet (javaslat,
SEMA 2.20): csak bizonyítékként és jelzésként áll, ítélet nem épül rá.

CLI:
    python eszkozok/proza_allitas.py --kapu                       # E41 (a CI-ben): minden új formájú forrás, ELTÉR = 1
    python eszkozok/proza_allitas.py --frissesseg-ir <bemenet.tsv>   # KI22.12: hash írása a megnevezett sorokra
    python eszkozok/proza_allitas.py --kapu --frissesseg-tabla <út>  # alapértelmezés: adat/proza_forras.tsv
    python eszkozok/proza_allitas.py HAMART-001
    python eszkozok/proza_allitas.py HAMART-001 --lektor naplok/KIADAS_HAMART-001_lektor.md
    python eszkozok/proza_allitas.py HAMART-001 --kimenet <fájl> --szigoru
    python eszkozok/proza_allitas.py --tanulmany genezis/1Moz_8v20-22_bovitett.md [--motivum HAMART-001]
"""
import argparse
import datetime
import hashlib
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(ESZKOZOK)
if ESZKOZOK not in sys.path:
    sys.path.insert(0, ESZKOZOK)

import lekerdez as L  # noqa: E402  (parse_range, in_range)
import olvasoi_kapu as OK  # noqa: E402  (normal_szoveg, karoli_egyezik, IDEZET_RX)
import heber_kiejtes as HK  # noqa: E402  (kiejt: az átírás feloldása)
import strong_util as SU  # noqa: E402  (F62: az egyetlen Strong-normalizáló)
from general import tanulmany_jelolt_e  # noqa: E402  (DT803)

KONK = os.path.join(ROOT, 'konkordancia')
ADAT = os.path.join(ROOT, 'adat')
T_NORMAL = os.path.join(KONK, 'Konyv_normalizalo_tabla.tsv')
T_KAROLI = os.path.join(KONK, 'Karoli_1908.tsv')
T_TAHOT = os.path.join(KONK, 'TAHOT_kivonat.tsv')
T_TAGNT = os.path.join(KONK, 'TAGNT_kivonat.tsv')
T_ELOF = os.path.join(ADAT, 'elofordulasok.tsv')
T_KAPCS = os.path.join(ADAT, 'kapcsolatok.tsv')
T_GRAMM = os.path.join(ADAT, 'grammatikai_strongok.tsv')
D_PAROK = os.path.join(ADAT, 'karoli_strong')

UJSZ_KONYVEK = ('Mt', 'Mk', 'Luk', 'Ján', 'ApCsel', 'Róm', '1Kor', '2Kor', 'Gal', 'Ef', 'Fil', 'Kol', '1Thessz',
                '2Thessz', '1Tim', '2Tim', 'Tit', 'Filem', 'Zsid', 'Jak', '1Pét', '2Pét', '1Ján', '2Ján', '3Ján',
                'Júd', 'Jel')
ADAT_KONYV = {'JSir': 'Sir'}  # a magyar kulcsú konkordancia-táblák a „Sir” alakot használják (lekerdez.py, DT25)

SZAMSZAVAK = {'egy': 1, 'két': 2, 'kettő': 2, 'három': 3, 'négy': 4, 'öt': 5, 'hat': 6, 'hét': 7, 'nyolc': 8,
              'kilenc': 9, 'tíz': 10, 'tizenegy': 11, 'tizenkét': 12, 'tizenkettő': 12, 'tizenhárom': 13,
              'tizennégy': 14, 'tizenöt': 15, 'húsz': 20}
BETU = 'a-zA-ZáéíóöőúüűÁÉÍÓÖŐÚÜŰ'
GOROG = 'Ͱ-Ͽἀ-῿'


# ---------------------------------------------------------------------------
# TSV (split('\t'), nem csv)
# ---------------------------------------------------------------------------
def tsv_dict(ut):
    """A '#' kezdetű megjegyzéssorok után a fejléc, majd a sorok dictként."""
    fej = None
    with open(ut, 'r', encoding='utf-8') as f:
        for sor in f:
            sor = sor.rstrip('\n').rstrip('\r')
            if fej is None:
                if sor.startswith('#') or not sor.strip():
                    continue
                fej = sor.split('\t')
                continue
            if not sor or sor.startswith('#'):
                continue
            mezok = sor.split('\t')
            yield dict(zip(fej, mezok + [''] * (len(fej) - len(mezok))))


def strong_norm(s):
    """A Strong-szám SEMA 1.2 alakja az F62 normalizálóval (`strong_util`), a betűutótag nélkül (a motívum adata
    utótag nélküli); a G-kiegészítő kód (G + öt számjegy) megmarad. Nem Strong-szám (átírás, „tematikus:”): ''."""
    try:
        n = SU.strong_normalizal((s or '').split('+')[0].strip(), utotag='megtart')
    except ValueError:
        return ''
    return re.sub(r'(?<=\d)[A-Za-z]+$', '', n)


def ascii_konyv(konyv):
    """A karoli_strong fájlnevek könyvalakja: ékezet nélkül, kis-nagybetű megtartva (1Móz → 1Moz)."""
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', konyv) if not unicodedata.combining(c))


def nfc(s):
    import unicodedata
    return unicodedata.normalize('NFC', s or '')


def ekezet_nelkul(s):
    return OK.ekezet_nelkul(s.lower())


# ---------------------------------------------------------------------------
# Igehely-felismerés
# ---------------------------------------------------------------------------
def konyv_alakok():
    """{forrás-alak: magyar rövidítés} a normalizáló táblából (a magyar rövidítés maga is alak)."""
    alakok = {}
    for d in tsv_dict(T_NORMAL):
        hu = d.get('Magyar rövidítés', '').strip()
        if not hu:
            continue
        alakok[hu] = hu
        for a in d.get('Forrás-alakok', '').split(','):
            a = a.strip()
            if a and re.match(r'^[0-9]?[%s]+$' % BETU, a):
                alakok[a] = hu
    alakok.setdefault('Sir', 'JSir')
    return alakok


class Igehelyek:
    def __init__(self):
        self.alakok = konyv_alakok()
        konyv_rx = '|'.join(sorted((re.escape(a) for a in self.alakok), key=len, reverse=True))
        self.fo = re.compile(r'(?<![%s0-9])(%s)\s+(\d+):(\d+)(?:\s*[-–]\s*(\d+)(?::(\d+))?)?(?![0-9:])'
                             % (BETU, konyv_rx))
        self.folyt = re.compile(r'^(\s*(?:,|;|\s+és)\s*)(?:(%s)\s+)?(\d+):(\d+)'
                                r'(?:\s*[-–]\s*(\d+)(?::(\d+))?)?(?![0-9:])' % konyv_rx)

    @staticmethod
    def _alak(konyv, c, v, v2, c2v):
        if v2 and c2v:
            return '%s %s:%s-%s:%s' % (konyv, c, v, v2, c2v)
        if v2:
            return '%s %s:%s-%s' % (konyv, c, v, v2)
        return '%s %s:%s' % (konyv, c, v)

    def csoportok(self, szoveg):
        """[(kezdet, vég, [igehely, ...])]: egy csoport egy felsorolás („Ez 7:23, 8:17, 12:19”)."""
        ki, poz = [], 0
        while True:
            m = self.fo.search(szoveg, poz)
            if not m:
                break
            konyv = self.alakok[m.group(1)]
            refek = [self._alak(konyv, m.group(2), m.group(3), m.group(4), m.group(5))]
            veg = m.end()
            while True:
                f = self.folyt.match(szoveg[veg:])
                if not f:
                    break
                if f.group(2):
                    konyv = self.alakok[f.group(2)]
                refek.append(self._alak(konyv, f.group(3), f.group(4), f.group(5), f.group(6)))
                veg += f.end()
            ki.append((m.start(), veg, refek))
            poz = veg
        return self._konyv_nelkuliek(szoveg, ki)

    # F239 U4b (E41): a könyv nélküli versszám („a Jób 41:31 … helyén …, a 41:32-ben a tehóm”) a mondat előző
    # igehelyének könyvét örökli; könyves igehely nélkül (a mondat elején) nem igehely
    KONYV_NELKUL = re.compile(r'(?<![%s0-9:./–-])(\d+):(\d+)(?:\s*[-–]\s*(\d+))?(?![0-9:])' % BETU)

    def _konyv_nelkuliek(self, szoveg, csoportok):
        if not csoportok:
            return csoportok
        ki = list(csoportok)
        for m in self.KONYV_NELKUL.finditer(szoveg):
            if any(k <= m.start() < v for k, v, _ in csoportok):
                continue
            elozo = [c for c in csoportok if c[1] <= m.start()]
            if not elozo:
                continue
            konyv = elozo[-1][2][-1].rsplit(' ', 1)[0]
            ki.append((m.start(), m.end(), [self._alak(konyv, m.group(1), m.group(2), m.group(3), None)]))
        return sorted(ki, key=lambda c: c[0])


# ---------------------------------------------------------------------------
# Adatforrások
# ---------------------------------------------------------------------------
class Adat:
    def __init__(self):
        self.karoli = {}          # 'Ez 7:23' -> szöveg
        self.konyv_versek = {}    # 'Ez' -> [(fej, vers, kulcs)]
        for d in tsv_dict(T_KAROLI):
            k = d.get('Igehely', '')
            try:
                konyv, fej, vers = L.parse_igehely(k)
            except ValueError:
                continue
            self.karoli[k] = d.get('Károli-szöveg (teljes vers)', '')
            self.konyv_versek.setdefault(konyv, []).append((fej, vers, k))
        self.gramm = {strong_norm(d.get('strong', '')) for d in tsv_dict(T_GRAMM)}
        self.szavak = {}          # vers -> [(strong, szótő, jelentés)]
        self.parok = {}           # vers -> [(hu_szo, strong)]
        self.parok_poz = {}       # vers -> [(hu_sorszam, hu_szo, strong)]
        self.strong_versszam = {}
        self.angol = {}           # vers -> [(strong, angol tükörfordítás)] (F224.15: ki a beszélő, ki a cselekvő)

    def versek(self, igehely):
        """Az igehely (vers vagy tartomány) Károli-kulcsai sorrendben; [] ha nem oldható fel."""
        try:
            rng = L.parse_range(igehely)
        except ValueError:
            return []
        konyv = rng[1]
        adat_konyv = ADAT_KONYV.get(konyv, konyv)
        rng = (rng[0], adat_konyv) + tuple(rng[2:])
        return [k for fej, vers, k in self.konyv_versek.get(adat_konyv, []) if L.in_range(rng, adat_konyv, fej, vers)]

    def betolt_szavak(self, versek, strongok_szamlalasra=()):
        """A TAHOT/TAGNT sorai a kért versekre; a megadott Strong-számok versszáma a teljes táblán."""
        kell = set(versek)
        szamlalt = set(strongok_szamlalasra)
        for ut in (T_TAHOT, T_TAGNT):
            if not os.path.exists(ut):
                continue
            versek_strong = {}
            for d in tsv_dict(ut):
                k = d.get('Igehely', '')
                s = strong_norm(d.get('Strong-szám', ''))
                if s in szamlalt:
                    versek_strong.setdefault(s, set()).add(k)
                if k in kell:
                    self.szavak.setdefault(k, []).append((s, d.get('Szótő', ''), d.get('Rövid jelentés', '')))
                    self.angol.setdefault(k, []).append((s, d.get('Angol tükörfordítás', '')))
            for s, vs in versek_strong.items():
                self.strong_versszam[s] = len(vs)

    def betolt_parok(self, versek):
        konyvek = {}
        for k in versek:
            konyvek.setdefault(k.rsplit(' ', 1)[0], set()).add(k)
        for konyv, vs in konyvek.items():
            ut = os.path.join(D_PAROK, 'parok_%s.tsv' % ascii_konyv(konyv.replace('JSir', 'Sir')))
            if not os.path.exists(ut):
                continue
            for d in tsv_dict(ut):
                k = d.get('vers', '')
                if k in vs:
                    self.parok.setdefault(k, []).append((d.get('hu_szo', ''), strong_norm(d.get('strong', ''))))
                    self.parok_poz.setdefault(k, []).append((d.get('hu_sorszam', ''), d.get('hu_szo', ''),
                                                             strong_norm(d.get('strong', ''))))

    def strongok(self, versek):
        return {s for k in versek for s, _, _ in self.szavak.get(k, [])}

    def karoli_szoveg(self, versek):
        return ' '.join(self.karoli.get(k, '') for k in versek)

    def heber_sor(self, versek):
        """Tartalmi szavak: átírás (szótő) Strong 'jelentés' — a grammatikai Strong-számok nélkül."""
        darabok = []
        for k in versek:
            for s, szoto, jel in self.szavak.get(k, []):
                if not s or s in self.gramm or s.startswith('H90') or s.startswith('H99'):
                    continue
                # héberül a magyaros kiejtés (a héber írás nélkül, a jelentés rövidebb), görögül a szótő
                nev = (HK.kiejt(szoto) or szoto) if s.startswith('H') else szoto
                darabok.append('%s %s ‘%s’' % (nev, s, jel))
        return ' · '.join(darabok)


# ---------------------------------------------------------------------------
# A motívum szókészlete: magyar szó -> Strong (a forrás saját megnevezéseiből)
# ---------------------------------------------------------------------------
def tovek(szo):
    """Egyszerű magyar tövek a mondatbeli kereséshez (föld → föld; átok → átok, átk; romlás → roml)."""
    szo = szo.lower()
    t = {szo}
    if len(szo) > 5:
        t.add(szo[:-2])
    for ve in ('ság', 'ség'):
        if szo.endswith(ve) and len(szo) > 6:
            t.add(szo[:-3])
            t.add(szo[:-4])
    m = re.match(r'^(.*[^aáeéiíoóöőuúüű])([aáeéoóöő])([^aáeéiíoóöőuúüű])$', szo)
    if m and len(szo) >= 4:
        t.add(m.group(1) + m.group(3))   # átok → átk
    return {x for x in t if len(x) >= 3}


def to_rx(tovek_):
    return re.compile(r'(?<![%s])(?:meg|el)?(?:%s)' % (BETU, '|'.join(sorted(map(re.escape, tovek_), key=len,
                                                                                    reverse=True))), re.I)


class Szokeszlet:
    """A lánc szavai: {magyar_szo: {'strong', 'atiras', 'rx'}}; a szópárok: [(kifejezés, [strong, strong], rx-ek)]."""

    def __init__(self, forras, elof_sorok, adat):
        self.atiras = {}   # átírás (ékezet nélkül) -> Strong
        for m in re.finditer(r'\b([HG]\d{4})\s+—\s+[^\s(]+\s+\(([^)]+)\)', forras):
            self.atiras[ekezet_nelkul(m.group(2).strip())] = m.group(1)
        # a motívum verseinek héber szavai: kiejtés -> Strong (az átírás feloldása, ha a fejléc nem adja)
        self.vers_kiejtes = {}
        for d in elof_sorok:
            for k in adat.versek(d.get('igehely', '')):
                for s2, szoto, _ in adat.szavak.get(k, []):
                    if s2.startswith('H') and not s2.startswith('H90'):
                        self.vers_kiejtes.setdefault(ekezet_nelkul(HK.kiejt(szoto)), s2)
        self.szavak = {}
        rx = re.compile(r'(?<![%s])(?:a|az)\s+([%s]+(?:\s+és\s+[%s]+)?)(?:\s+(?:igéje|szava))?\s+\(([%s\']+)\)'
                        % (BETU, BETU, BETU, BETU))
        for m in rx.finditer(forras):
            s = self.atiras.get(ekezet_nelkul(m.group(2))) or self.vers_kiejtes.get(ekezet_nelkul(m.group(2)))
            if not s:
                continue
            for hu in re.split(r'\s+és\s+', m.group(1)):
                self._felvesz(hu, {s}, m.group(2))
        # görög: „az átkozott (ἐπikatáratos, …)”, „a romlás szócsaládja (φθείρω, …)” -> a motívum sorainak G-számai
        g_lemma = {}
        for d in elof_sorok:
            for s in re.findall(r'G\d{4}', d.get('strong', '') + ' ' + d.get('gerinc_elem', '')):
                for k in adat.versek(d.get('igehely', '')):
                    for s2, szoto, _ in adat.szavak.get(k, []):
                        if s2 == s:
                            g_lemma[nfc(szoto)] = s
        grx = re.compile(r'(?<![%s])(?:a|az)\s+([%s]+)(\s+szócsaládja)?\s+\(([%s]+),\s*([%s]+)\)'
                         % (BETU, BETU, GOROG, BETU))
        for m in grx.finditer(nfc(forras)):
            lemma = m.group(3)
            ss = {g_lemma[lemma]} if lemma in g_lemma else set()
            if m.group(2):   # szócsalád: az előtag nélküli tő első két betűje
                to = _gorog_to(lemma)[:2]
                ss |= {v for k, v in g_lemma.items() if _gorog_to(k).startswith(to)}
            if ss:
                self._felvesz(m.group(1), ss, m.group(4))
        self.szoparok = self._szoparok(forras, elof_sorok, adat)

    def _felvesz(self, hu, strongok, atiras):
        hu = hu.strip().lower()
        if not hu:
            return
        if hu in self.szavak:
            self.szavak[hu]['strongok'] |= set(strongok)
            self.szavak[hu]['atiras'] += ', ' + atiras
        else:
            self.szavak[hu] = {'strongok': set(strongok), 'atiras': atiras, 'rx': to_rx(tovek(hu))}

    def _szoparok(self, forras, elof_sorok, adat):
        m = re.search(r'szópárja\s+\(([^)]+)\)', forras)
        if not m:
            return []
        # a gerinc_elem szópárjai: 'H6975+H1863', 'málé+chámász' -> Strong-párok (átírás a vers szavaiból)
        jeloltek = {}
        for d in elof_sorok:
            g = d.get('gerinc_elem', '')
            if '+' not in g or g.startswith('tematikus'):
                continue
            versek = adat.versek(d.get('igehely', ''))
            par = []
            for tag in g.split('+'):
                s = strong_norm(tag)
                if not s:
                    s = self.atiras.get(ekezet_nelkul(tag))
                if not s:
                    for k in versek:
                        for s2, szoto, _ in adat.szavak.get(k, []):
                            if s2.startswith('H') and ekezet_nelkul(HK.kiejt(szoto)) == ekezet_nelkul(tag):
                                s = s2
                if s:
                    par.append(s)
            if len(par) == 2:
                hu_szavak = {}
                for k in versek:
                    for hu, s2 in adat.parok.get(k, []):
                        if s2 in par:
                            hu_szavak.setdefault(s2, set()).add(hu.lower())
                jeloltek.setdefault(tuple(par), {}).update(
                    {s: jeloltek.get(tuple(par), {}).get(s, set()) | v for s, v in hu_szavak.items()})
        ki = []
        for kif in m.group(1).split(';'):
            kif = kif.strip()
            szavak = [w for w in re.findall(r'[%s]+' % BETU, kif.lower()) if w not in ('és', 'a', 'az')]
            if len(szavak) != 2:
                continue
            legjobb, pont = None, 0
            for par, hu in jeloltek.items():
                p = 0
                for w in szavak:
                    p += max([_kozos_elotag(w, h) for s in par for h in hu.get(s, set())] or [0])
                    lex = self.lanc_szo(w)
                    if lex and lex['strongok'] & set(par):
                        p += 5
                if p > pont:
                    legjobb, pont = par, p
            if legjobb:
                ki.append((kif, list(legjobb), [to_rx(tovek(w)) for w in szavak]))
        return ki

    def lanc_szo(self, szo):
        for hu, d in self.szavak.items():
            if d['rx'].match(szo):
                return d
        return None


def sj(d):
    return '+'.join(sorted(d['strongok']))


def _gorog_to(lemma):
    import unicodedata
    s = ''.join(c for c in unicodedata.normalize('NFD', lemma.lower()) if not unicodedata.combining(c))
    for elo in ('δια', 'κατα', 'επι', 'απο', 'συν'):
        if s.startswith(elo) and len(s) > len(elo) + 3:
            return s[len(elo):]
    return s


def _kozos_elotag(a, b):
    a, b = re.sub(r'^meg', '', a), re.sub(r'^meg', '', b)
    n = 0
    while n < min(len(a), len(b)) and a[n] == b[n]:
        n += 1
    return n if n >= 3 else 0


# ---------------------------------------------------------------------------
# Kinyerés: rések és a kapcsolodas
# ---------------------------------------------------------------------------
class Egyseg:
    """Egy ellenőrzési egység: egy mondat (rés) vagy egy adatsor kapcsolodas-prózája."""

    def __init__(self, forras, hely, szoveg, alap_ref=None, fejezet_strong=None):
        self.forras, self.hely, self.szoveg = forras, hely, szoveg
        self.alap_ref, self.fejezet_strong = alap_ref, fejezet_strong


MONDATHATAR = re.compile(r'(?<=[.!?])\s+(?=[„(*]?[A-ZÁÉÍÓÖŐÚÜŰ0-9])')


def mondatok(bekezdes):
    reszek, akt = [], ''
    for darab in MONDATHATAR.split(bekezdes):
        akt = (akt + ' ' + darab).strip() if akt else darab
        # rövidítés vagy igehely-szám után nem zárunk („vö.”, „1Móz 3:17.” után nagybetűs mondat igen)
        if re.search(r'(?:\bvö|\bkb|\bpl|\bi\.e|\bi\.sz)\.$', akt):
            continue
        reszek.append(akt)
        akt = ''
    if akt:
        reszek.append(akt)
    return reszek


def res_egysegek(md_ut):
    with open(md_ut, 'r', encoding='utf-8') as f:
        sorok = f.read().split('\n')
    egysegek, res, fejezet_strong = [], None, None
    for i, sor in enumerate(sorok, 1):
        m = re.match(r'<!--\s*RÉS-KEZDET:\s*([\w]+)\s*-->', sor.strip())
        if m:
            res, fejezet_strong = m.group(1), None
            continue
        if re.match(r'<!--\s*RÉS-VÉGE', sor.strip()):
            res = None
            continue
        if res is None:
            continue
        s = sor.strip()
        if s.startswith('#'):
            fs = re.findall(r'\b([HG]\d{4})\b', s)
            fejezet_strong = fs[0] if len(fs) == 1 else None
            continue
        if not s or s.startswith('<!--') or s.startswith('*Proveniencia') or s.startswith('【') or s.startswith('|'):
            continue
        s = re.sub(r'<!--.*?-->', '', s)
        for mo in mondatok(s):
            egysegek.append(Egyseg('rés:' + res, '%s:%d' % (os.path.basename(md_ut), i), mo,
                                   fejezet_strong=fejezet_strong))
    return egysegek


def kapcsolodas_egysegek(elof_sorok, elof_sorszam):
    ki = []
    for d in elof_sorok:
        szoveg = d.get('kapcsolodas', '').strip()
        if szoveg:
            ki.append(Egyseg('adat:kapcsolodas', 'elofordulasok.tsv:%d' % elof_sorszam[d['igehely']], szoveg,
                             alap_ref=d.get('igehely', '')))
    return ki


# ---------------------------------------------------------------------------
# Ellenőrzés
# ---------------------------------------------------------------------------
class Sor:
    def __init__(self, egyseg, vers, allitas, itelet, bizonyitek, tipus, jelzes=''):
        self.egyseg, self.vers, self.allitas = egyseg, vers, allitas
        self.itelet, self.bizonyitek, self.tipus, self.jelzes = itelet, bizonyitek, tipus, jelzes
        self.kezi_id = None


SZOPAR_ALANY_TAV = 2   # a szópár mellett megnevezett szó legfeljebb ennyi szóra áll a szópártól
FORDULAT_TAV = 80      # a rövid idézett fordulat és a hozzá tartozó igehely-csoport legnagyobb távolsága

ABSZOLUT = re.compile(r'(?<![%s])(?:először|elsőként|egyetlen|mindig|soha|sehol|kizárólag|mindhárom'
                      r'|mind a (?:két|három|négy|öt|hat)|minden előfordulás\w*)(?![%s])' % (BETU, BETU), re.I)
IDEZET_KI = re.compile(r'„[^”]*”|"[^"]*"')
# F206: a kapcsolat-állítás igéi (a lektor 10., 14. tétele; az ellenőr Hab 1:2-tétele): a hely a láncra visszautal,
# a lánc szava visszatér — ez a `kapcsolatok.tsv` sorát kívánja, és annál többet nem mondhat
# (a „visszatérés” főnév tartalmi szó is lehet — „nincs visszatérés az alvilágból” —, ezért nem tartozik ide)
VISSZAUTAL = re.compile(r'(?<![%s])(?:vissza\s?utal\w*|utal\w*\s+vissza|vissza\s?tér(?!és)\w*|tér\w*\s+vissza|visszhang\w*'
                        r'|felidéz\w*)(?![%s])' % (BETU, BETU), re.I)
# F206: helycsoport minden helyére szóló állítás (a lektor 26., 40. tétele): „a motívum hat újszövetségi helyén …”
HELYCSOPORT = re.compile(r'(?<![%s])hely(?:én|ein|eken|ei)(?![%s])' % (BETU, BETU), re.I)
LANC_SZAVA = re.compile(r'(?<![%s])(?:lánc|motívum)\w*\s+(?:\w+\s+)?szav(?:a|ai|ait|át)(?![%s])' % (BETU, BETU), re.I)
TEMATIKUS_KIMONDVA = re.compile(r'tematikus|(?:lánc|motívum)\w*\s+(?:\w+\s+)?szav\w*\s+nélkül', re.I)


VONATKOZO = re.compile(r'^[\s),]*(?:ahol|amely\w*|ami\w*|aki\w*|mely\w*)(?![%s])[^,;]*[,;]?' % BETU, re.I)


def zaradek_sajat(zaradek):
    """Az előző igehely-csoportra visszautaló vonatkozó mellékmondat („…(Ézs 24:5-6), ahol az átok más héber szóval
    …, a”) nem a következő csoport állítása: a záradék eleje a mellékmondat végéig levágva."""
    m = VONATKOZO.match(zaradek)
    return zaradek[m.end():] if m else zaradek


def zaradek_vege(zaradek):
    """A záradék utolsó tagmondata (a ; : — utáni rész), legfeljebb 120 karakter: az implicit szó-jelzés ablaka."""
    vege = re.split(r'[;:—]', zaradek)[-1]
    return vege[-120:]


NEGALT = re.compile(r'(?:a|az)\s+([%s]+)\s+szav(?:a|ai)\s+nélkül' % BETU, re.I)
MAS_SZO = re.compile(r'\bmás\s+(?:héber\s+|görög\s+)?(?:kulcs)?szó(?:val|t)?\b', re.I)
POZITIV = re.compile(r'(?<!\bnem\s)(?:a|az)\s+([%s]+)\s+szava\b(?!\s+nélkül)' % BETU, re.I)
# F241-KU6-KIS-ao: a tagadott szójelenlét nem jelenlét-állítás. A „nem a X szava” alak a POZITIV találat szavára vagy a
# lánc szavára („a föld szava itt az erec, nem a lánc szava”) szól: az ilyen találat nem ad ELTÉR-t.
NEGALT_SZOJELENLET = re.compile(r'\bnem\s+(?:a|az)\s+([%s]+)\s+szav(?:a|ai)\b' % BETU, re.I)
SZAM_RX = re.compile(r'(?<![%s0-9])(\d{1,3}(?:[  ]\d{3})+|\d+|%s)(?:-[aoeö]t)?\s+((?:[%s-]+\s+){0,2}?)'
                     r'(hely\w*|vers\w*|igehely\w*)\b' % (BETU, '|'.join(sorted(SZAMSZAVAK, key=len, reverse=True)),
                                                           BETU), re.I)
SAJAT_FORDITAS = re.compile(r'saját fordítás|sajat forditas|szó szerint:|ford\.\s*:', re.I)   # = E34_JELOLES
JELENTES_GLOSSZA = re.compile(r'(?<![%s])(?:jelentés\w*|jelenti|értelemben|glossz\w*|BDB|Thayer|LSJ|UBS)(?![%s])'
                              % (BETU, BETU), re.I)
RESZHALMAZ = re.compile(r'(?<![%s])(?:közül|csak|ebben|ezekben|amely\w*|ahol)(?![%s])' % (BETU, BETU), re.I)
SZAM_ELIDALT = re.compile(r'(\d+)-[aoeö]t\s+(?:a|az)\s+(Genezisből|Ószövetség többi könyvéből|Újszövetségből)')
# F224.4: az új K-fajták
UJ_FAJTAK = ('szám-kapcsolat', 'belső utalás', 'nem dönti el')
JELENTES_JEL = 'JELENTÉS (ELTÉR-jellegű, F224.4)'
_SZAMSZO = r'(\d+|%s)' % '|'.join(sorted(SZAMSZAVAK, key=len, reverse=True))
KAPCS_SZAM = re.compile(r'(?<![%s0-9])%s\s+((?:[%s-]+\s+){0,2}?)kapcsolat\w*' % (BETU, _SZAMSZO, BETU), re.I)
EROSSEG = {'erős': 'magas', 'szoros': 'magas', 'magas': 'magas', 'közepes': 'közepes', 'gyenge': 'alacsony',
           'laza': 'alacsony', 'alacsony': 'alacsony'}
EROSSEG_RX = re.compile(r'(?<![%s])(erős|szoros|magas|közepes|gyenge|laza|alacsony)(?:\w*)' % BETU, re.I)
HELYBOL = re.compile(r'(?<![%s0-9])%s\s+(?:[%s]+\s+)?hely\w*?ből\s+%s' % (BETU, _SZAMSZO, BETU, _SZAMSZO), re.I)
LAPRESZ = ('Kivonat', 'Miért fontos', 'Peshat', 'Remez', 'Drash', 'Sod', 'Vitatott pont', 'Módszertan', 'Értelmezés',
           'Nyitott kérdés', 'Előfordulás', 'Szótári háttér', 'Hatástörténet')
BELSO_SZAM = re.compile(r'(?:(?<![%s])(?:l\.|lásd|vö\.)\s*(?:a\s+|az\s+)?(?:lap\s+)?(\d+(?:/[a-z])?)\.(?:\s*(?:szakasz|pont)\w*)?'
                        r'|(?<![%s0-9])(\d+(?:/[a-z])?)\.\s+(?:szakasz|pont)\w*)' % (BETU, BETU), re.I)
BELSO_NEV = re.compile(r'(?:(?<![%s])(?:l\.|lásd|vö\.)\s*(?:a\s+|az\s+)?(%s)\w*'
                       r'|(?<![%s])(?:a|az)\s+(%s)\w*\s+(?:tárgyal|részletez|kifejt|bemutat|sorol)\w*)'
                       % (BETU, '|'.join(LAPRESZ), BETU, '|'.join(LAPRESZ)), re.I)
NEM_DONT = re.compile(r'(?<![%s])(?:nem\s+dönti\s+el|nem\s+dönt(?![%s])|nyitva\s+hagy\w*|nem\s+foglal\s+állást'
                      r'|eldöntetlen\w*)' % (BETU, BETU), re.I)
UGYANARRA_MAX = 8   # a „nem dönti el” mondat mellé legfeljebb ennyi más mondat kerül a lapról
# F224.14 (N-F224c): két új K-fajta — az idézettel lefedett mondat többletállítása, az igehely nélküli szabály-mondat
UJ_FAJTAK = UJ_FAJTAK + ('idézeten túl', 'szabály-mondat')
SZABALY = re.compile(r'(?<![%s])(?:ide\s+(?:az?|azok)\s+(?:a\s+)?hely\w*\s+tartoz\w*|(?:nem\s+)?tartoz\w*\s+ide)(?![%s])'
                     % (BETU, BETU), re.I)
IDEZET_MARADEK_MIN = 3   # ennyi tartalmi szó az idézeten és az igehelyen kívül: a mondat többet állít az idézetnél
IDEZET_TOLTO = {'akkor', 'amely', 'amelyben', 'ahogy', 'amint', 'ezért', 'ezt', 'ezzel', 'így', 'írja', 'itt', 'ott',
                'mondja', 'mondta', 'pedig', 'szerint', 'szól', 'szöveg', 'szövege', 'vers', 'versben', 'verse', 'vagyis',
                'károli', 'károlinál', 'fordítás', 'fordításában', 'ahol', 'hogy', 'mint', 'ugyanígy', 'így'}
# F224.15: a mondaton kívüli, az állítást hordozó adat a K-tétel mellé (az F224.13 C-futásának ISTENTISZT-hibái után)
T_JELOLT = os.path.join(ADAT, 'jeloltek.tsv')
T_BDB_VJ = os.path.join(ADAT, 'bdb_vers_jelentes.tsv')
T_THAYER_VJ = os.path.join(ADAT, 'thayer_vers_jelentes.tsv')
T_TARGUM = os.path.join(KONK, 'Targum_PD.tsv')
FORRASNEV = re.compile(r'(?<![%s])(Targum\w*|Onkelos\w*|LXX|Septuaginta\w*|görög\s+fordítás\w*|Vulgat\w*|BDB|Thayer\w*'
                       r'|kritikai\s+(?:szöveg)?kiad\w*|Textus\s+Receptus\w*)' % BETU, re.I)
SZOTAR_RX = re.compile(r'(?<![%s])(?:BDB|Thayer\w*|szócikk\w*|szótár\w*)(?![%s])' % (BETU, BETU), re.I)
TORA = ('1Móz', '2Móz', '3Móz', '4Móz', '5Móz')
TUKOR_ABLAK = 5        # a gerinc-szavak előtt és után ennyi szó az angol tükörfordításból
KONTEXTUS_VERS_MAX = 6  # versenkénti kontextus-sor legfeljebb ennyi versre egy K-tételben
MAS_MONDAT_MAX = 3     # a lap más mondatai ugyanarról a forrásról
SZOTAR_MAS_MAX = 12    # a szótári besorolás „más” verseiből ennyi név szerint


def forrasnev_kulcs(s):
    s = s.lower()
    if s.startswith(('targum', 'onkelos')):
        return 'Targum'
    if s.startswith(('lxx', 'septuaginta', 'görög')):
        return 'LXX'
    if s.startswith('vulgat'):
        return 'Vulgata'
    if s.startswith('bdb'):
        return 'BDB'
    if s.startswith('thayer'):
        return 'Thayer'
    return 'szövegkiadás'


_TABLA_CACHE = {}


def szotar_versek(ut, strongok):
    """A szótári vers-jelentés tábla sorai a kért Strong-számokra: strong -> [(utvonal, karoli_vers)] (gyorsítótárral)."""
    kulcs = (ut, frozenset(strongok))
    if kulcs not in _TABLA_CACHE:
        ki = {}
        if os.path.exists(ut):
            for d in tsv_dict(ut):
                s = strong_norm(d.get('strong', ''))
                if s in strongok and d.get('karoli_vers'):
                    ki.setdefault(s, []).append((d.get('utvonal', ''), d['karoli_vers']))
        _TABLA_CACHE[kulcs] = ki
    return _TABLA_CACHE[kulcs]


def utvonal_illik(utvonal, kod):
    """A szótári jelentés kódja („2.c”) a tábla útvonalán („Qal/2/c”) — a kód az útvonal végén áll."""
    ut = '/' + utvonal.strip('-/ ')
    return bool(kod) and ut.endswith('/' + kod.strip().replace('.', '/'))


STRONG_SZAM = re.compile(r'\b(?:szó|ige)\b[^.;]*?\b(\d{1,3}(?:[  ]\d{3})*|\d+)\s+versben\s+áll')


def neg_ervenyes(szoveg, neg, kezdet, zaradek):
    """A „X szava nélkül” tagadás erre a csoportra szól-e: a záradékban áll, vagy előtte, és a kettő között
    (a zárójeles igehely-csoportokat leszámítva) nincs vessző és záró zárójel (más tagmondat, zárójeles betét)."""
    if neg.end() > kezdet:
        return False
    kozte = re.sub(r'\([^()]*\)', '', szoveg[neg.end():kezdet])
    return ',' not in kozte and ')' not in kozte


HEBER = '֐-׿'
# F239 U4b (E41): az igehely ragja az idézet előtt („…148:7-ben „mély vizek””, „…9:8-ban a „föld színéről””), és a
# ragos igehelyek felsorolása („8:7-ben, a Jób 38:30-ban és a Zsolt …”)
# az idézet-minta a szóközt az idézethez veszi; rag nélkül is köt, ha semmi sem áll köztük („a Jób 41:31 „mély vizet””)
RAGOS_KOZ = re.compile(r'^(?:-[%s]{1,4})?(?:\s+(?:a|az))?\s*$' % BETU)
RAGOS_FELSOROLAS = re.compile(r'^-[%s]{1,4}\s*(?:,|\s+és)\s+(?:a|az)\s+$' % BETU)


def zarojeles(szoveg, csop):
    """A csoport zárójelben áll-e („… vizét (Zsolt 33:7), és …”)."""
    return szoveg[:csop[0]].rstrip().endswith('(') and szoveg[csop[1]:].lstrip().startswith(')')


def szo_glossza(szoveg, kezdet):
    """F239 U4b (E41): az idézet egy nyitott zárójelen belül áll, amely eredeti nyelvű (görög vagy héber) szóval
    kezdődik, és az idézet előtt csak a szó (és átírása) áll vesszővel: „(βυθός, „a tenger mélye”)” — glossza."""
    nyit = szoveg.rfind('(', 0, kezdet)
    if nyit < 0 or ')' in szoveg[nyit:kezdet]:
        return False
    elotag = szoveg[nyit + 1:kezdet]
    return bool(re.search('[%s%s]' % (GOROG, HEBER), elotag)) and bool(re.match(r'^[^„"]{1,60},\s*$', elotag))


def szam_ertek(s):
    s = s.lower().replace(' ', '').replace(' ', '')
    return int(s) if s.isdigit() else SZAMSZAVAK.get(s)


class Ellenor:
    def __init__(self, mid, adat, szk, elof_sorok, igeh, kapcsolatok=()):
        self.mid, self.adat, self.szk, self.elof, self.igeh = mid, adat, szk, elof_sorok, igeh
        self.sorok = []
        # F206: a motívum kapcsolat-sorai versenként (a tartomány minden verse a sor tagja)
        self.kapcs = {}
        for d in kapcsolatok:
            for vege in ('forras_igehely', 'cel_igehely'):
                for k in adat.versek(d.get(vege, '')):
                    self.kapcs.setdefault(k, []).append(d)
        self.szamok = self._szamok()
        self.motivum_versek = [k for d in elof_sorok for k in adat.versek(d['igehely'])]
        # F224.4: a lap összes egysége (a „nem dönti el” mondat párjaihoz) és a belső utalás lehetséges célpontjai
        self.egysegek = []
        self.cimek = []
        self.kapcs_sorok = list(kapcsolatok)
        # F224.15: a motívum jelöltjei (a kizárt helyek a szótári besorolás mellé) és a gerinc-szavak Strong-számai
        self.jeloltek = []
        self.gerinc_strongok = {strong_norm(x) for d in elof_sorok
                                for x in re.findall(r'[HG]\d{3,4}[a-z]?', d.get('gerinc_elem', '') + ' ' + d.get('strong', ''))}
        self.elof_vers = {}
        for d in elof_sorok:
            for k in adat.versek(d['igehely']):
                self.elof_vers.setdefault(k, d)

    def _szamok(self):
        def versszam(sorok):
            return len({k for d in sorok for k in self.adat.versek(d['igehely'])})

        def konyv(d):
            return d['igehely'].rsplit(' ', 1)[0]
        osszes = self.elof
        csop = {
            'összes': osszes,
            'Genezis': [d for d in osszes if konyv(d) == '1Móz'],
            'Ószövetség többi': [d for d in osszes if konyv(d) != '1Móz' and konyv(d) not in UJSZ_KONYVEK],
            'ószövetségi': [d for d in osszes if konyv(d) not in UJSZ_KONYVEK],
            'újszövetségi': [d for d in osszes if konyv(d) in UJSZ_KONYVEK],
            'tematikus': [d for d in osszes if d.get('gerinc_elem', '').startswith('tematikus')],
        }
        # F200.7: a „lexikai” minősítés a tematikus (a lánc szava nélküli) helyek nélküli csoport („öt lexikai
        # újszövetségi helyén” + „a hatodik tematikus”): a gépi ítélet a csoport lexikai részére szól
        for k in ('összes', 'Genezis', 'Ószövetség többi', 'ószövetségi', 'újszövetségi'):
            csop[k + ' lexikai'] = [d for d in csop[k] if not d.get('gerinc_elem', '').startswith('tematikus')]
        return {k: (len(v), versszam(v)) for k, v in csop.items()}

    def _szam_csoport(self, kornyezet):
        k = kornyezet.lower()
        if 'tematikus' in k or 'szavai nélkül' in k:
            return 'tematikus'
        if 'genezis' in k:
            csop = 'Genezis'
        elif 'többi' in k and 'ószövetség' in k:
            csop = 'Ószövetség többi'
        elif 'újszövetség' in k:
            csop = 'újszövetségi'
        elif 'ószövetség' in k or re.match(r'\s*héber(?:\s*$|\s+(?:\S+-)?(?:vers|hely))', k):
            # F239 U4b (E41): „a motívum 35 héber versének”: a héber versek az ószövetségi csoport
            csop = 'ószövetségi'
        else:
            return None
        return csop + ' lexikai' if re.search(r'(?<![%s])lexikai(?![%s])' % (BETU, BETU), k) else csop

    # --- egység feldolgozása
    def egyseg(self, e):
        szoveg = e.szoveg
        csoportok = self.igeh.csoportok(szoveg)
        szoveg_refek = [r for _, _, rs in csoportok for r in rs]
        if e.alap_ref:
            # az adatsor prózája a sor saját versére szól; a benne említett más versek csak az idézethez jelöltek
            idezet_refek = [e.alap_ref] + [r for r in szoveg_refek if r != e.alap_ref]
            vizsgalt = [(len(szoveg), len(szoveg), [e.alap_ref], szoveg)]
        else:
            idezet_refek = szoveg_refek
            vizsgalt, elozo = [], 0
            for kezdet, veg, refek in csoportok:
                zaradek = szoveg[elozo:kezdet] if kezdet > elozo else szoveg[max(0, kezdet - 200):kezdet]
                if elozo:
                    zaradek = zaradek_sajat(zaradek)
                vizsgalt.append((kezdet, veg, refek, zaradek))
                elozo = veg
        lefedett = set()   # a vers, amelyre az egész állítás egy idézet (gépi ítélet született)
        self._idezetek(e, szoveg, idezet_refek, lefedett)
        if not e.alap_ref:
            self._fordulat(e, szoveg, csoportok, self.motivum_versek)
        self._szamok_ell(e, szoveg, [(k, v) for k, v, _ in csoportok])
        abszolut = ABSZOLUT.search(IDEZET_KI.sub(' ', szoveg))
        visszautal = VISSZAUTAL.search(IDEZET_KI.sub(' ', szoveg))
        if e.forras.startswith('rés:'):
            self._hatokor(e, szoveg)
            self._uj_fajtak(e, szoveg)
            if not szoveg_refek:
                self._szabaly(e, szoveg)
        if not vizsgalt:
            if abszolut and e.forras.startswith('rés:'):
                self.sorok.append(Sor(e, '–', szoveg, 'kézi', '⚑ kizárólagos vagy egyetemes állítás („%s”) '
                                      'igehely nélkül: lekérdezéssel igazolandó, vagy olvasatként jelölendő'
                                      % abszolut.group(0), 'kézi', jelzes='⚑'))
            return
        neg = NEGALT.search(szoveg)
        mas = MAS_SZO.search(szoveg)
        mas_csoport = None
        if mas:
            elotte = [c for c in vizsgalt if c[1] <= mas.start() and mas.start() - c[1] < 80]
            mas_csoport = elotte[-1][0] if elotte else None
        for i_cs, (kezdet, veg, refek, zaradek) in enumerate(vizsgalt):
            # F206: a rés mondatában a kapcsolat-ige a csoport saját záradékára szól (előtte vagy közvetlenül utána,
            # a következő csoportig, tagmondat-határon belül), nem a mondat egészére
            utana = szoveg[veg:vizsgalt[i_cs + 1][0]] if i_cs + 1 < len(vizsgalt) else szoveg[veg:]
            sajat_ige = (e.alap_ref or VISSZAUTAL.search(IDEZET_KI.sub(' ', zaradek))
                         or VISSZAUTAL.search(IDEZET_KI.sub(' ', re.split(r'[;:.]', utana)[0])))
            for ref in refek:
                versek = self.adat.versek(ref)
                if not versek:
                    self.sorok.append(Sor(e, ref, szoveg, 'kézi', 'az igehely nem oldható fel a Károli-táblán',
                                          'feloldás'))
                    continue
                strongok = self.adat.strongok(versek)
                jelzesek = []
                n0 = len(self.sorok)
                # negatív szójelenlét: a tagadás a záradékban, vagy előtte, tagmondat-határ nélkül
                if neg and (e.alap_ref or neg_ervenyes(szoveg, neg, kezdet, zaradek)):
                    self._negalt(e, ref, versek, strongok, neg.group(1), szoveg)
                if mas and (e.alap_ref or mas_csoport == kezdet or mas.group(0) in zaradek_vege(zaradek)):
                    mas_zaradek = zaradek + ' ' + szoveg[veg:mas.end()] if mas.start() >= veg else zaradek
                    self._mas_szo(e, ref, versek, strongok, mas_zaradek, szoveg, idezet_refek)
                # pozitív szójelenlét a záradékban
                for m in POZITIV.finditer(zaradek):
                    d = self.szk.lanc_szo(m.group(1))
                    if not d or (neg and neg.group(1) == m.group(1)):
                        continue
                    # F241-KU6-KIS-ao: a tagmondatban később álló „nem a X szava” a találat szavára vagy a lánc szavára
                    # szól: a mondat épp a hiányt mondja ki, ez nem jelenlét-állítás (nem ad ELTÉR-t)
                    tagmondat = (re.split(r'[;.]', zaradek[:m.start()])[-1]
                                 + re.split(r'[;.]', zaradek[m.start():])[0])
                    if any(w.lower() in (m.group(1).lower(), 'lánc')
                           for w in NEGALT_SZOJELENLET.findall(tagmondat)):
                        continue
                    van = bool(d['strongok'] & strongok)
                    nev = self._megnevezett_szo(szoveg[m.end():m.end() + 40], versek)
                    if not van and nev:
                        # F200.7: a mondat a szót maga is megnevezi („az átok szava áll (álá)”): a megnevezett átírás
                        # a vers szavai közt áll-e (a lánc szótára az adott szót nem feltétlenül hozza)
                        van = bool(nev[1] & strongok)
                        self.sorok.append(Sor(e, ref, szoveg, 'egyezik' if van else 'ELTÉR',
                                              'a mondat szerint a %s szava a versben áll, és megnevezi: %s (%s); '
                                              'TAHOT/TAGNT: %s' % (m.group(1), nev[0], '+'.join(sorted(nev[1])) or '–',
                                                                   'áll' if van else 'NEM áll')
                                              if van else
                                              'a mondat szerint a %s szava (%s, %s; megnevezve: %s) a versben áll; '
                                              'TAHOT/TAGNT: NEM áll' % (m.group(1), d['atiras'], sj(d), nev[0]),
                                              'szójelenlét'))
                        continue
                    self.sorok.append(Sor(e, ref, szoveg, 'egyezik' if van else 'ELTÉR',
                                          'a mondat szerint a %s szava (%s, %s) a versben áll; TAHOT/TAGNT: %s'
                                          % (m.group(1), d['atiras'], sj(d), 'áll' if van else 'NEM áll'),
                                          'szójelenlét'))
                # szópár
                for kif, par, rxek in self.szk.szoparok:
                    if all(rx.search(zaradek) for rx in rxek):
                        hiany = [s for s in par if s not in strongok]
                        if hiany:
                            self.sorok.append(Sor(e, ref, szoveg, 'ELTÉR', 'szópár „%s” (%s): a versből hiányzik: %s'
                                                  % (kif, '+'.join(par), ', '.join(hiany)), 'szópár'))
                            continue
                        alany = self._szopar_alany(zaradek, rxek, versek, par)
                        if alany is None:
                            self.sorok.append(Sor(e, ref, szoveg, 'egyezik', 'szópár „%s” (%s): mindkét szó a versben '
                                                  'áll' % (kif, '+'.join(par)), 'szópár'))
                        else:
                            hu, elfogadott, jeloltek, talalt = alany
                            self.sorok.append(Sor(
                                e, ref, szoveg, 'egyezik' if talalt else 'ELTÉR',
                                'szópár „%s” (%s) a „%s” szóval: a versben a szópár mellett álló szavak: %s; a „%s” '
                                '(%s) %s' % (kif, '+'.join(par), hu, ', '.join(
                                    '%s (%s)' % (x, self._atiras(versek, x)) for x in jeloltek) or '–', hu,
                                    ', '.join(sorted(elfogadott)), 'köztük áll' if talalt else 'NEM áll köztük'),
                                'szópár'))
                # implicit lánc-szó: a záradék végének magyar szava a versben más szót fordít, vagy nincs a versben
                jelzesek += self._implicit(zaradek if e.alap_ref else zaradek_vege(zaradek), versek, strongok, ref)
                if abszolut and (e.alap_ref or abszolut.group(0) in zaradek):
                    jelzesek.append('⚑ kizárólagos vagy egyetemes állítás („%s”): lekérdezéssel igazolandó, vagy '
                                    'olvasatként jelölendő' % abszolut.group(0))
                if visszautal and sajat_ige:
                    jelzesek += self._kapcsolat(visszautal.group(0), ref, versek, bool(e.alap_ref))
                uj = self.sorok[n0:]
                if any(s.itelet == 'ELTÉR' for s in uj) and not jelzesek:
                    continue   # a gépi ELTÉR már javítást kér
                if ref in lefedett and not jelzesek:
                    # az állítás maga a (megegyező) Károli-idézet — hacsak a mondat az idézeten túl is nem állít
                    # (F224.14, N-F224c 1.: „ugyanaz a formula áll Illés és a Baál prófétáinak szájában, és …: „…””)
                    maradek = self._idezeten_tul(szoveg)
                    if maradek:
                        self.sorok.append(Sor(e, ref, szoveg, 'kézi', '⚑ az idézet a vers szövege (Károli 1908: '
                                              'egyezik), de a mondat az idézeten túl is állít a versről: „%s” — ez a '
                                              'rész kézi' % maradek, 'idézeten túl', jelzes='⚑'))
                    continue
                egyezo = [s.tipus + ': ' + s.bizonyitek for s in uj if s.itelet == 'egyezik']
                self.sorok.append(Sor(e, ref, szoveg, 'kézi', '; '.join(jelzesek + [
                    'gépileg egyezik, de az állítás ennél több — ' + x for x in egyezo]), 'kézi',
                    jelzes='⚑' if jelzesek else ''))

    def _megnevezett_szo(self, utana, versek):
        """F200.7: a „… szava áll (átírás)” alak zárójeles átírása: (átírás, a vers azonos kiejtésű szavainak
        Strong-számai). None, ha a szó után nincs közvetlen zárójeles, héber átírásnak látszó megnevezés."""
        m = re.match(r"\s*(?:(?:áll|szerepel)\s*)?\(([%s']+)\)" % BETU, utana)
        if not m:
            return None
        atir = ekezet_nelkul(m.group(1))
        s = set()
        for k in versek:
            for s2, szoto, _ in self.adat.szavak.get(k, []):
                if s2.startswith('H') and ekezet_nelkul(HK.kiejt(szoto)) == atir:
                    s.add(s2)
        for k in (self.szk.atiras.get(atir),):
            if k and any(k in {x for x, _, _ in self.adat.szavak.get(v, [])} for v in versek):
                s.add(k)
        return m.group(1), s

    def _kapcsolat(self, ige, ref, versek, sajat):
        """F206: kapcsolat-állítás („utal vissza”, „visszatér”) a hely kapcsolat-sorai mellett. A `kapcsolodas`-sor
        (`sajat`) a saját helyéről állít: ⚑, ha nincs kapcsolat-sora, vagy egyik sem `magas`; a rés mondata több helyet
        sorol: ott csak a kapcsolat-sor nélküli hely kap ⚑-t."""
        if not self.kapcs:
            return []   # a motívumnak nincs kapcsolat-adata: adathiány, nem a mondat hibája
        if not sajat and not set(versek) & set(self.motivum_versek):
            return []   # a motívumon kívüli hely (pl. a nyitott kérdések visszatérő formulája): nincs kapcsolat-adata
        sorok = []
        for k in versek:
            sorok += [d for d in self.kapcs.get(k, []) if d not in sorok]
        if not sorok:
            return ['⚑ kapcsolat-állítás („%s”), de a(z) %s helynek nincs kapcsolat-sora: a mondat a versben álló közös '
                    'szót mondja ki, visszautalást nem' % (ige, ref)]
        if sajat and not any(d.get('bizonyossag', '') == 'magas' for d in sorok):
            return ['⚑ kapcsolat-állítás („%s”); a kapcsolat-adat: %s: a mondat nem mondhat többet a mért közös szónál'
                    % (ige, '; '.join('%s → %s, %s, %s' % (d.get('forras_igehely', ''), d.get('cel_igehely', ''),
                                                          d.get('tipus', ''), d.get('bizonyossag', ''))
                                      for d in sorok))]
        return []

    # --- F224.4: az új K-fajták (kézi tétel; gépi ELTÉR soha, l. a modul docstringjét)
    def _uj_fajtak(self, e, szoveg):
        tiszta = IDEZET_KI.sub(' ', szoveg)
        self._szam_kapcsolat(e, szoveg, tiszta)
        self._belso_utalas(e, szoveg, tiszta)
        if NEM_DONT.search(tiszta):
            self._nem_donti_el(e, szoveg)

    def _refek_lazan(self, szoveg):
        """Igehelyek a pont címéből is („**Az 1Móz 4:26: kezdet …**”, „A 2Móz 33:19 és 34:5: …”): a cím utáni kettőspont
        és az „és” felsorolás az igehely-felismerést megtöri; csak az új K-fajtákhoz (a régi próbák változatlanok)."""
        t = re.sub(r'(\d+:\d+(?:-\d+)?):(?=\s)', r'\1', szoveg)
        t = re.sub(r'(\d+:\d+(?:-\d+)?)\s+és\s+(?=\d+:\d+)', r'\1, ', t)
        return [r for _, _, refek in self.igeh.csoportok(t) for r in refek]

    def _bekezdes_refek(self, e):
        """Az egység bekezdésének (azonos forrássor) igehelyei, sorrendben."""
        ki = []
        for x in (self.egysegek or [e]):
            if x.hely == e.hely and x.forras == e.forras:
                for r in self._refek_lazan(x.szoveg):
                    if r not in ki:
                        ki.append(r)
        return ki

    def _szam_kapcsolat(self, e, szoveg, tiszta):
        for m in KAPCS_SZAM.finditer(tiszta):
            ertek = szam_ertek(m.group(1))
            if ertek is None:
                continue
            ero = EROSSEG_RX.search(tiszta[max(0, m.start() - 30):m.end() + 30])
            if not self.kapcs_sorok:
                biz = 'szám + kapcsolat: a motívumnak nincs kapcsolat-sora (adat/kapcsolatok.tsv): kézi'
                jel = ''
            else:
                szamlalo = {}
                for d in self.kapcs_sorok:
                    b = d.get('bizonyossag', '').strip() or '–'
                    szamlalo[b] = szamlalo.get(b, 0) + 1
                tabla = ', '.join('%s %d' % (k, v) for k, v in sorted(szamlalo.items()))
                if ero:
                    kat = EROSSEG[ero.group(1).lower()]
                    n = szamlalo.get(kat, 0)
                    if n != ertek:
                        biz = ('%s: a mondat %d „%s” kapcsolatot mond, az adat/kapcsolatok.tsv (id=%s) %d „%s” '
                               'bizonyosságú sort ad (a tábla: %s, összesen %d); csoport vagy kapcsolat?'
                               % (JELENTES_JEL, ertek, ero.group(1), self.mid, n, kat, tabla, len(self.kapcs_sorok)))
                        jel = '⚑'
                    else:
                        biz = ('szám + kapcsolat: a mondat %d „%s” kapcsolatot mond, a tábla %d „%s” sort ad (%s); '
                               'a tartalom kézi' % (ertek, ero.group(1), n, kat, tabla))
                        jel = ''
                else:
                    if ertek != len(self.kapcs_sorok):
                        biz = ('%s: a mondat %d kapcsolatot mond, az adat/kapcsolatok.tsv (id=%s) %d sort ad (%s)'
                               % (JELENTES_JEL, ertek, self.mid, len(self.kapcs_sorok), tabla))
                        jel = '⚑'
                    else:
                        biz = 'szám + kapcsolat: a tábla %d sort ad (%s); a tartalom kézi' % (len(self.kapcs_sorok),
                                                                                              tabla)
                        jel = ''
            self.sorok.append(Sor(e, '–', szoveg, 'kézi', ('⚑ ' if jel else '') + biz, 'szám-kapcsolat', jelzes=jel))
        for m in HELYBOL.finditer(tiszta):
            osszes, resz = szam_ertek(m.group(1)), szam_ertek(m.group(2))
            if osszes is None or resz is None:
                continue
            refek = self._bekezdes_refek(e)
            self.sorok.append(Sor(e, '–', szoveg, 'kézi',
                                  '⚑ szám + részhalmaz („%s”): a mondat %d helyből %d-t mond; a bekezdés felsorolt '
                                  'igehelyei (%d): %s — a darabszám a felsorolással egyeztetendő'
                                  % (m.group(0), osszes, resz, len(refek), ', '.join(refek) or '–'),
                                  'szám-kapcsolat', jelzes='⚑'))

    def _cel_letezik(self, cel):
        c = cel.lower()
        # a lap szakaszai („## 10. …”) előbb, a mélyebb címsorok és a félkövér bekezdés-címek utána
        rendezett = sorted(self.cimek, key=lambda x: 0 if re.match(r'#{1,3}\s', x) else 1)
        for cim in rendezett:
            t = re.sub(r'^#+\s*', '', cim).strip().lower()
            if re.match(r'\d', c):
                if re.match(r'%s(?![0-9/])[.\s]' % re.escape(c), t + ' '):
                    return cim
            elif c in t:
                return cim
        return None

    def _belso_utalas(self, e, szoveg, tiszta):
        celok = []
        for m in BELSO_SZAM.finditer(tiszta):
            celok.append((m.group(0), m.group(1) or m.group(2)))
        for m in BELSO_NEV.finditer(tiszta):
            celok.append((m.group(0), m.group(1) or m.group(2)))
        for kif, cel in celok:
            if not self.cimek:
                self.sorok.append(Sor(e, '–', szoveg, 'kézi', 'belső utalás („%s”): a forrásnak és a lapnak nincs '
                                      'címsor-adata: kézi' % kif.strip(), 'belső utalás'))
                continue
            talalt = self._cel_letezik(cel)
            if talalt:
                self.sorok.append(Sor(e, '–', szoveg, 'kézi', 'belső utalás („%s”): a célpont létezik (%s); hogy '
                                      'ott valóban az áll-e, kézi' % (kif.strip(), talalt.strip()), 'belső utalás'))
            else:
                self.sorok.append(Sor(e, '–', szoveg, 'kézi', '⚑ %s: belső utalás („%s”), de a célpont („%s”) '
                                      'sem a forrás, sem a generált lap címsorai között nem áll'
                                      % (JELENTES_JEL, kif.strip(), cel), 'belső utalás', jelzes='⚑'))

    def _nem_donti_el(self, e, szoveg):
        refek = self._bekezdes_refek(e)
        versek = {k for r in refek for k in self.adat.versek(r)}
        tarsak = []
        for x in self.egysegek:
            if x is e or not x.forras.startswith('rés:') or x.hely == e.hely:
                continue
            xv = {k for r in self._refek_lazan(x.szoveg) for k in self.adat.versek(r)}
            if versek & xv:
                tarsak.append(x)
        sor = ('⚑ „nem dönti el” típusú mondat; a pont igehelyei (a bekezdésből): %s. A lap más mondatai ugyanezekre '
               'a helyekre (%d): ' % (', '.join(refek) or '–', len(tarsak)))
        sor += ' · '.join('%s (%s): „%s”' % (x.hely, x.forras, rovid(x.szoveg, 140)) for x in tarsak[:UGYANARRA_MAX])
        if len(tarsak) > UGYANARRA_MAX:
            sor += ' · … (+%d)' % (len(tarsak) - UGYANARRA_MAX)
        if not tarsak:
            sor += 'nincs'
        self.sorok.append(Sor(e, '–', szoveg, 'kézi', sor + '. A kérdés: dönt-e a lap másutt, amit itt nyitva hagy?',
                              'nem dönti el', jelzes='⚑'))

    # --- F224.14 (N-F224c): az idézeten túli állítás és az igehely nélküli szabály-mondat
    def _idezeten_tul(self, szoveg):
        """A mondat az idézeten és az igehelyeken kívül: ha legalább IDEZET_MARADEK_MIN tartalmi szót mond, a maradék
        (rövidítve), különben ''."""
        t = IDEZET_KI.sub(' … ', szoveg)
        for kezdet, veg, _ in sorted(self.igeh.csoportok(t), reverse=True):
            t = t[:kezdet] + ' ' + t[veg:]
        t = re.sub(r'\([^)]*\)', ' ', t)
        szavak = [w for w in re.findall(r'[%s]+' % BETU, t) if len(w) >= 3 and w.lower() not in IDEZET_TOLTO]
        if len(szavak) < IDEZET_MARADEK_MIN:
            return ''
        return rovid(re.sub(r'\s+', ' ', t).strip(' ,.;:'), 200)

    def _szabaly(self, e, szoveg):
        """Igehely nélküli szabály-mondat („Ide az a hely tartozik, amelyben a hívás igéjét a név követi …”): a szabály
        a motívum minden helyén ellenőrizhető. Bizonyíték: a gerinc-szavak sorrendje helyenként (a TAHOT/TAGNT
        szósora), a többségi sorrendtől eltérő helyek név szerint."""
        if not SZABALY.search(IDEZET_KI.sub(' ', szoveg)):
            return
        sorrend = {}
        for d in self.elof:
            gs = []
            for x in re.findall(r'[HG]\d{3,4}[a-z]?', d.get('gerinc_elem', '')):
                if strong_norm(x) not in gs:
                    gs.append(strong_norm(x))
            if len(gs) < 2:
                kulcs = 'egy gerinc-szó (%s)' % (gs[0] if gs else d.get('gerinc_elem', '') or '–')
            else:
                szavak = [s for k in self.adat.versek(d['igehely']) for s, _, _ in self.adat.szavak.get(k, [])]
                poz = {g: szavak.index(g) for g in gs if g in szavak}
                kulcs = (' → '.join(sorted(poz, key=poz.get)) if len(poz) == len(gs)
                         else 'nem áll mind a versben (%s)' % '+'.join(gs))
            sorrend.setdefault(kulcs, []).append(d['igehely'])
        if not sorrend:
            return
        rendezett = sorted(sorrend.items(), key=lambda kv: -len(kv[1]))
        tobbseg = rendezett[0][0]
        darabok = ['%s: %d hely' % (tobbseg, len(rendezett[0][1]))]
        darabok += ['%s: %s' % (k, ', '.join(v)) for k, v in rendezett[1:]]
        self.sorok.append(Sor(e, '–', szoveg, 'kézi', '⚑ szabály-mondat igehely nélkül: a motívum minden helyére szól '
                              '(%d hely); a gerinc-szavak sorrendje a versekben (TAHOT/TAGNT): %s — a szabály minden '
                              'helyen ellenőrzendő, a többségtől eltérő helyek elöl' % (len(self.elof), '; '.join(darabok)),
                              'szabály-mondat', jelzes='⚑'))

    # --- F224.15: a mondaton kívüli, az állítást hordozó adat (a jelentés K-tétele alá)
    def kontextus(self, e, versek_rendben):
        """Az F2 bemenete a K-tétel mellé: (1) a hely funkció-mezője (a lapon a hely mellett álló állítás; csak a hely
        saját adatsor-tételénél, N-F224f); (2) a szótári
        besorolás, ha a mondat szótárra hivatkozik: a szótár versei a motívum helyeire, az elutasított jelöltekre és a
        többire bontva; (3) a gerinc-szavak környezete az angol tükörfordításban (ki beszél, ki cselekszik, kinek a
        neve); (4) a lap más mondatai ugyanarról a forrásról (Targum, LXX, BDB …); (5) a Targum sora, ha a mondat
        a Targumra hivatkozik. Ítéletet nem ad."""
        ki = []
        refek = [v for v in versek_rendben if v and v != '–']
        if e.alap_ref and e.alap_ref not in refek:
            refek.insert(0, e.alap_ref)
        kulcsok = []
        for r in refek:
            for k in self.adat.versek(r):
                if k not in kulcsok:
                    kulcsok.append(k)
        # (1) funkció-mező — csak a hely saját adatsor-tételénél (N-F224f): egy hibás funkció-mező így egy K-tételen
        # jelenik meg, nem minden olyan tételen, amely a verset idézi
        if e.alap_ref:
            d = self.elof_vers.get((self.adat.versek(e.alap_ref) or [None])[0])
            if d and d.get('funkcio', '').strip():
                # a 🔍-t is tartalmazó funkció-mező mellé a CI E2-szabálya proveniencia-sort kér: az adatsor saját ts-e
                m_ts = re.search(r'ts\s*=\s*([^\s|)]+)', d.get('proveniencia', '') or '')
                ts = m_ts.group(1) if m_ts else '-'
                ki.append('Funkció-mező (a lapon a hely mellett), %s: %s (proveniencia: scope=adat/elofordulasok.tsv '
                          '(id=%s, igehely=%s) | forras=funkcio mező | ts=%s)'
                          % (d['igehely'], d['funkcio'].strip(), d.get('id', ''), d['igehely'], ts))
        szoveg = e.szoveg
        # (2) szótári besorolás
        if SZOTAR_RX.search(szoveg):
            ki += self._szotar_kontextus(szoveg, kulcsok)
        # (3) a gerinc-szavak környezete az angol tükörfordításban
        n = 0
        for k in kulcsok:
            szavak = self.adat.angol.get(k, [])
            idx = [i for i, (s, _) in enumerate(szavak) if s in self.gerinc_strongok]
            if not idx:
                continue
            n += 1
            if n > KONTEXTUS_VERS_MAX:
                ki.append('Angol tükörfordítás: … (további versek)')
                break
            ablak = szavak[max(0, idx[0] - TUKOR_ABLAK):idx[-1] + TUKOR_ABLAK + 1]
            ki.append('Angol tükörfordítás (TAHOT/TAGNT, a gerinc-szavak körül), %s: %s' % (
                k, ' '.join(('[%s]' % a if s in self.gerinc_strongok else a) for s, a in ablak if a)))
        # (4) a lap más mondatai ugyanarról a forrásról
        termek = {forrasnev_kulcs(m.group(1)) for m in FORRASNEV.finditer(szoveg)}
        if termek:
            sajat = set(kulcsok)
            jeloltek = []
            for x in self.egysegek:
                if x is e or not x.forras.startswith('rés:') or x.szoveg == szoveg:
                    continue
                xt = {forrasnev_kulcs(m.group(1)) for m in FORRASNEV.finditer(x.szoveg)}
                kozos = termek & xt
                if not kozos:
                    continue
                xv = {k for r in self._refek_lazan(x.szoveg) for k in self.adat.versek(r)}
                jeloltek.append((0 if xv & sajat else 1, x, sorted(kozos)))
            jeloltek.sort(key=lambda t: t[0])
            for _, x, kozos in jeloltek[:MAS_MONDAT_MAX]:
                ki.append('A lap más mondata ugyanarról a forrásról (%s), %s: „%s”' % (', '.join(kozos), x.hely,
                                                                                       rovid(x.szoveg, 220)))
            # (5) a Targum sora
            if 'Targum' in termek:
                ki += self._targum_kontextus(kulcsok)
        return ki

    def _szotar_kontextus(self, szoveg, kulcsok):
        kombok = []
        for d in self.elof:
            kod, s, sz = d.get('jelentes_szam', '').strip(), strong_norm(d.get('strong', '')), d.get('lexikon_szotar', '')
            if kod and s and sz and (sz, s, kod) not in kombok:
                kombok.append((sz, s, kod))
        if not kombok:
            return []
        sajat = set(kulcsok)
        # a mondat szótára (BDB: héber, Thayer: görög), ha csak az egyiket nevezi meg
        bdb, thayer = bool(re.search(r'BDB', szoveg)), bool(re.search(r'Thayer', szoveg))
        if bdb != thayer:
            kombok = [c for c in kombok if c[1].startswith('H' if bdb else 'G')]
        illo = [c for c in kombok if c[1] in szoveg
                or re.search(r'(?<![\w.])%s(?![\w]|\.\w)' % re.escape(c[2]), szoveg)]
        if not illo:
            illo = [c for c in kombok if any(self.elof_vers.get(k) and strong_norm(self.elof_vers[k].get('strong', ''))
                                             == c[1] for k in sajat)]
        jelolt = {}
        for d in self.jeloltek:
            for k in self.adat.versek(d.get('igehely', '')):
                jelolt[k] = d.get('dontes', '').strip()
        motivum = set(self.motivum_versek)
        ki = []
        for sz, s, kod in illo[:3]:
            ut = T_THAYER_VJ if s.startswith('G') else T_BDB_VJ
            versek = []
            for utvonal, kv in szotar_versek(ut, {s}).get(s, []):
                if utvonal_illik(utvonal, kod) and kv not in versek:
                    versek.append(kv)
            if not versek:
                ki.append('Szótári besorolás (%s %s, %s): a vers-jelentés táblában nincs sor ezzel a kóddal' % (sz, s, kod))
                continue
            mot = [v for v in versek if v in motivum]
            elut = [v for v in versek if v not in motivum and jelolt.get(v) == 'elutasítva']
            nyitva = [v for v in versek if v not in motivum and jelolt.get(v) and jelolt.get(v) != 'elutasítva']
            mas = [v for v in versek if v not in motivum and v not in jelolt]
            hianyzo = [d['igehely'] for d in self.elof if strong_norm(d.get('strong', '')) == s
                       and d.get('jelentes_szam', '').strip() == kod
                       and not set(self.adat.versek(d['igehely'])) & set(versek)]
            ki.append('Szótári besorolás (%s %s, %s; adat/%s): %d vers — a motívum helye %d; elutasított jelölt %d%s; '
                      'nyitott jelölt %d%s; más %d%s; a motívum e kódú helyei közül a táblában nem áll: %s' % (
                          sz, s, kod, os.path.basename(ut), len(versek), len(mot), len(elut),
                          ' (%s)' % ', '.join(elut) if elut else '', len(nyitva),
                          ' (%s)' % ', '.join(nyitva) if nyitva else '', len(mas),
                          ' (%s%s)' % (', '.join(mas[:SZOTAR_MAS_MAX]), ' …' if len(mas) > SZOTAR_MAS_MAX else '')
                          if mas else '', ', '.join(hianyzo) or '–'))
        return ki

    def _targum_kontextus(self, kulcsok):
        kell = [k for k in kulcsok if k.rsplit(' ', 1)[0] in TORA]
        if not kell or not os.path.exists(T_TARGUM):
            return []
        ki = []
        for d in tsv_dict(T_TARGUM):
            if d.get('igehely') in kell and d.get('szoveg'):
                ki.append('Targum (%s), %s: %s' % (d.get('targum', ''), d['igehely'], d['szoveg']))
                if len(ki) >= KONTEXTUS_VERS_MAX:
                    break
        return ki

    def _hatokor(self, e, szoveg):
        """F206: helycsoport minden helyére szóló szó-állítás („a motívum hat újszövetségi helyén a motívum szava …”),
        miközben a csoportban tematikus (a lánc szava nélküli) hely is van, és a mondat ezt nem mondja ki."""
        tiszta = IDEZET_KI.sub(' ', szoveg)
        m = HELYCSOPORT.search(tiszta)
        if not m or not LANC_SZAVA.search(tiszta) or TEMATIKUS_KIMONDVA.search(tiszta):
            return
        elotte = tiszta[max(0, m.start() - 60):m.end()]
        csop = self._szam_csoport(elotte)
        if csop is None and re.search(r'\b(?:a lap|a motívum)\b', elotte, re.I):
            csop = 'összes'
        if csop is None or csop == 'tematikus':
            return
        tem = [d['igehely'] for d in self._csoport_sorai(csop) if d.get('gerinc_elem', '').startswith('tematikus')]
        if tem:
            self.sorok.append(Sor(e, '–', szoveg, 'kézi', '⚑ hatókör: a mondat a(z) %s helyek mindegyikére a lánc '
                                  'szavát állítja, de köztük tematikus hely is van, ahol a lánc szava nem áll (%s): a '
                                  'mondat nevezze meg a kivételt, vagy szűkítse a csoportot' % (csop, ', '.join(tem)),
                                  'hatókör', jelzes='⚑'))

    def _csoport_sorai(self, csop):
        def konyv(d):
            return d['igehely'].rsplit(' ', 1)[0]
        lexikai = csop.endswith(' lexikai')
        csop = csop[:-len(' lexikai')] if lexikai else csop
        sorok = {
            'összes': self.elof,
            'Genezis': [d for d in self.elof if konyv(d) == '1Móz'],
            'Ószövetség többi': [d for d in self.elof if konyv(d) != '1Móz' and konyv(d) not in UJSZ_KONYVEK],
            'ószövetségi': [d for d in self.elof if konyv(d) not in UJSZ_KONYVEK],
            'újszövetségi': [d for d in self.elof if konyv(d) in UJSZ_KONYVEK],
        }[csop]
        return [d for d in sorok if not d.get('gerinc_elem', '').startswith('tematikus')] if lexikai else sorok

    def _tartalmi(self, s):
        return bool(s) and s not in self.adat.gramm and not s.startswith('H90') and not s.startswith('H99')

    def tartalmi_sor(self, versek):
        """A versek Strong-sorai sorrendben, a grammatikai és az előtag-/toldalék-számok nélkül."""
        return [s for k in versek for s, _, _ in self.adat.szavak.get(k, [])
                if s and s not in self.adat.gramm and not s.startswith('H90') and not s.startswith('H99')]

    def _elfogadott(self, d, hu_rx_lista, versek):
        """Egy magyar szó elfogadott Strong-számai a versben: a lánc szava és a Károli-párosítás szerinti szó."""
        elf = set(d['strongok'])
        for k in versek:
            for husz, s in self.adat.parok.get(k, []):
                if s and self._tartalmi(s) and any(rx.match(husz.lower()) for rx in hu_rx_lista):
                    elf.add(s)
        return elf

    def _szopar_alany(self, zaradek, szopar_rxek, versek, par):
        """A szópár mellett megnevezett lánc-szó (pl. „a föld megtelt erőszakkal”): a héber szórendben a szópár két
        szava mellett (előttük és utánuk két-két szó, köztük) áll-e. None, ha a záradék ilyen szót nem nevez meg."""
        lanc = {x for d in self.szk.szavak.values() for x in d['strongok']}
        if not (set(par) & lanc):
            return None   # névszói szópár (tövis és bogáncs): nincs alanya, a próba az igei szópárra szól
        nev = None
        tokok = [t.lower() for t in re.findall(r'[%s]+' % BETU, zaradek)]
        par_poz = [i for i, t in enumerate(tokok) if any(rx.match(t) for rx in szopar_rxek)]
        for i, t in enumerate(tokok):
            if i in par_poz or not any(abs(i - j) <= SZOPAR_ALANY_TAV for j in par_poz):
                continue
            for hu, d in self.szk.szavak.items():
                if d['rx'].match(t) and not (d['strongok'] & set(par)):
                    nev = (hu, d)
                    break
            if nev:
                break
        if not nev:
            return None
        hu, d = nev
        elfogadott = self._elfogadott(d, [d['rx']], versek)
        sor = self.tartalmi_sor(versek)
        jeloltek, talalt = [], False
        for i, s2 in enumerate(sor):
            if s2 != par[1]:
                continue
            js = [j for j in range(max(0, i - 3), min(len(sor), i + 4)) if sor[j] == par[0] and j != i]
            if not js:
                continue
            j = min(js, key=lambda x: abs(x - i))
            lo, hi = min(i, j), max(i, j)
            kor = [sor[x] for x in range(max(0, lo - 2), min(len(sor), hi + 3)) if x not in (i, j)]
            jeloltek += [x for x in kor if x not in jeloltek]
            talalt = talalt or bool(set(kor) & elfogadott)
        if not jeloltek:
            return None
        return hu, elfogadott, jeloltek, talalt

    def _fordulat(self, e, szoveg, csoportok, motivum_versek):
        """Kétszavas idézett fordulat („föld színéről”): a motívum versei közül abban, ahol a Károli egymás mellett
        hozza, a Károli-párosítás adja a két szó tartalmi Strong-számát; a fordulathoz tartozó igehely-csoport (utána, vagy
        előtte, legfeljebb FORDULAT_TAV karakterre) verseiben ezek szomszédosak-e a héber szórendben."""
        for m in OK.IDEZET_RX.finditer(szoveg):
            idez = m.group(2) or m.group(3)
            szavak = OK.normal_szoveg(idez or '').split()
            if szavak and szavak[0] in ('a', 'az'):
                continue   # F200.7: névelős idézet („a földről”) nem kétszavas fordulat: az előtag-egyeztetés a névelőre
                # bármely „a…” szót találna (a fordulat-minta „a”+„föld…” = az átok szava + a föld)
            if len(szavak) != 2:
                continue
            utana = [c for c in csoportok if 0 <= c[0] - m.end() <= FORDULAT_TAV]
            elotte = [c for c in csoportok if 0 <= m.start() - c[1] <= FORDULAT_TAV]
            # F200.7: a legközelebbi igehely-csoport (az „1Kir 13:34-ben és az Ámós 9:8-ban a „föld színéről” fordulattal,
            # az 1Kir 14:15-ben …” a fordulat előtti helyekre szól, nem a következő felsorolásra); döntetlennél a követő
            if utana and elotte:
                csop = utana[0] if utana[0][0] - m.end() <= m.start() - elotte[-1][1] else elotte[-1]
            else:
                csop = utana[0] if utana else (elotte[-1] if elotte else None)
            # F239 U4b (E41): a magyar igehely-jelölés iránya. (1) Ragos igehely közvetlenül az idézet előtt („a Zsolt
            # 148:7-ben „mély vizek””) az idézet helye, a ragos felsorolással együtt („az 5Móz 8:7-ben, a Jób 38:30-ban
            # és a Zsolt 148:7-ben”). (2) Zárójeles igehely az előző tagmondatot zárja: ha az idézet előtti csoport
            # zárójeles, és utána zárójeles csoport következik, az idézet az utóbbié.
            ragos = elotte and RAGOS_KOZ.match(szoveg[elotte[-1][1]:m.start()])
            egyertelmu = bool(ragos)
            if ragos:
                lanc = [elotte[-1]]
                for c in reversed(elotte[:-1]):
                    if not RAGOS_FELSOROLAS.match(szoveg[c[1]:lanc[0][0]]):
                        break
                    lanc.insert(0, c)
                csop = (lanc[0][0], lanc[-1][1], [r for c in lanc for r in c[2]])
            elif elotte and utana and zarojeles(szoveg, elotte[-1]) and zarojeles(szoveg, utana[0]):
                csop, egyertelmu = utana[0], True
            if not csop:
                continue
            # a minta a csoport nyelvének (héber / görög) motívumverseiből; az egyszavas minta („mély vizek” = tehóm)
            # csak egyértelmű nyelvtani kötésnél (ragos vagy zárójeles igehely), különben a kétszavas, mint eddig
            nyelv = self._nyelv(csop[2][0])
            minta = self._fordulat_minta(szavak, [k for k in motivum_versek if self._nyelv(k) == nyelv],
                                         egy_szo=egyertelmu)
            if not minta:
                continue
            # „… is áll (A, B, C)”: minden versre szól; különben (pl. „… kerül a következmény alá (A, B, C)”)
            # a felsorolás tagonként értendő, és elég, ha a fordulat a csoport egyik versében áll
            koztes = szoveg[m.end():csop[0]] if csop[0] >= m.end() else ''
            mindre = bool(re.search(r'(?<![%s])(?:áll|állnak|szerepel|szerepelnek|visszatér|olvasható)(?![%s])'
                                    % (BETU, BETU), koztes))
            eredm = []
            for ref in csop[2]:
                versek = self.adat.versek(ref)
                if not versek:
                    continue
                sor = self.tartalmi_sor(versek)
                eredm.append((ref, sor, self._fordulat_van(sor, minta)))
            if not mindre and any(v for _, _, v in eredm):
                eredm = [x for x in eredm if x[2]]
            for ref, sor, van in eredm:
                hiany = [x for x in minta if x not in sor]
                masik = None if van else self._fordulat_minta(szavak, self.adat.versek(ref))
                if masik and set(masik) != set(minta):
                    # F239 U4b (E41): a fordulat a vers Károli-szövegében áll, de ott más szavakat fordít („a Jób 41:31
                    # „mély vizet” mondó helyén szintén a mecólá áll”): a mondat épp ezt mondhatja — kézi, nem ELTÉR
                    self.sorok.append(Sor(e, ref, '„%s”' % idez, 'kézi',
                                          '⚑ a „%s” a vers Károli-szövegében áll, de itt %s fordítja, nem a motívum '
                                          'helyeinek %s szavait: a mondat ezt állítja-e — kézi' % (
                                              idez, '+'.join('%s (%s)' % (x, self._atiras(self.adat.versek(ref), x))
                                                             for x in masik),
                                              '+'.join(minta)), 'fordulat', jelzes='⚑'))
                    continue
                nevek = '+'.join('%s (%s)' % (x, self._atiras(motivum_versek, x)) for x in minta)
                if len(minta) == 1:
                    biz = 'a „%s” a motívum verseiben egy szót fordít (%s); a versben %s' % (
                        idez, nevek, 'áll' if van else 'NEM áll')
                else:
                    biz = 'a „%s” szavai (%s) a héber szórendben %s' % (
                        idez, nevek, 'egymás mellett állnak' if van else 'NEM állnak egymás mellett' + (
                            ' (a versből hiányzik: %s)' % ', '.join(hiany) if hiany else ''))
                self.sorok.append(Sor(e, ref, '„%s”' % idez, 'egyezik' if van else 'ELTÉR', biz, 'fordulat'))

    @staticmethod
    def _nyelv(ref):
        return 'G' if ref.rsplit(' ', 1)[0] in UJSZ_KONYVEK else 'H'

    def _fordulat_minta(self, szavak, motivum_versek, egy_szo=True):
        """A két magyar szó tartalmi Strong-száma a versekben, ahol a Károli egymás mellett hozza: két szám, vagy egy,
        ha a két magyar szó egyetlen eredeti szót fordít („mély vizek” = tehóm). F239 U4b (E41): a versek többségi
        mintája (döntetlennél a korábbi vers), nem az első előtag-egyezés — a „mély viz…” előtag az Ézs 51:10
        „mélység vizeit” (tehóm+maj) szópárját is hozza, holott a motívum hét versében a „mély vizek” egyetlen tehóm.
        `egy_szo=False`: csak a kétszavas minta, az első versből (a korábbi viselkedés)."""
        elotag = [w[:4] for w in szavak]
        jeloltek = []
        for k in motivum_versek:
            szavankent = {}
            for poz, hu, s in self.adat.parok_poz.get(k, []):
                szavankent.setdefault(poz, [OK.normal_szoveg(hu), []])[1].append(s)
            rend = [szavankent[p] for p in sorted(szavankent, key=lambda x: int(x) if x.isdigit() else 0)]
            for x in range(len(rend) - 1):
                if rend[x][0].startswith(elotag[0]) and rend[x + 1][0].startswith(elotag[1]):
                    a = [s for s in rend[x][1] if self._tartalmi(s)]
                    b = [s for s in rend[x + 1][1] if self._tartalmi(s)]
                    if a and b and a[0] != b[0]:
                        if not egy_szo:
                            return [a[0], b[0]]
                        jeloltek.append((a[0], b[0]))
                    elif a and b and egy_szo:
                        jeloltek.append((a[0],))
        if not jeloltek:
            return None
        return list(max(jeloltek, key=lambda j: (jeloltek.count(j), -jeloltek.index(j))))

    def _fordulat_van(self, sor, minta):
        """A minta a vers tartalmi Strong-sorában: két szám egymás mellett, vagy az egy szám."""
        if len(minta) == 1:
            return minta[0] in sor
        return any(set(sor[x:x + 2]) == set(minta) for x in range(len(sor) - 1))

    def _implicit(self, zaradek, versek, strongok, ref):
        """A záradék lánc-szavai (magyar alak szerint) a vers Strong-sorai mellett: ⚑ jelzések."""
        nyelv = 'G' if ref.rsplit(' ', 1)[0] in UJSZ_KONYVEK else 'H'
        jelzesek, latott = [], set()
        parok = [p for k in versek for p in self.adat.parok.get(k, [])]
        for tok in re.findall(r'[%s]+' % BETU, zaradek):
            tok_l = tok.lower()
            illo = [(hu, d) for hu, d in self.szk.szavak.items() if d['rx'].match(tok_l)]
            if not illo:
                continue
            elfogadott = {s for _, d in illo for s in d['strongok'] if s.startswith(nyelv)}
            if not elfogadott:
                continue   # a lánc szava ezen a nyelven nincs megnevezve (pl. a „föld” az Újszövetségben)
            hu = illo[0][0]
            if hu in latott or elfogadott & strongok:
                latott.add(hu)
                continue
            latott.add(hu)
            nev = ', '.join(sorted(elfogadott))
            masik = sorted({s for husz, s in parok if s and s not in self.adat.gramm and not s.startswith('H90')
                            and any(d['rx'].match(husz.lower()) for _, d in illo)})
            if masik:
                jelzesek.append('⚑ a „%s” itt %s, nem a lánc szava (%s)'
                                % (hu, ', '.join('%s (%s)' % (s, self._atiras(versek, s)) for s in masik), nev))
            else:
                jelzesek.append('⚑ a lánc „%s” szava (%s) nincs a versben' % (hu, nev))
        return jelzesek

    def _atiras(self, versek, s):
        for k in versek:
            for s2, szoto, _ in self.adat.szavak.get(k, []):
                if s2 == s:
                    return HK.kiejt(szoto) if s.startswith('H') else szoto
        return '?'

    def _negalt(self, e, ref, versek, strongok, szo, szoveg):
        if szo.lower() == 'lánc':
            van = sorted({s for d in self.szk.szavak.values() for s in d['strongok'] & strongok})
            self.sorok.append(Sor(e, ref, szoveg, 'ELTÉR' if van else 'egyezik',
                                  'a mondat szerint a lánc szavai nincsenek a versben; TAHOT/TAGNT: %s'
                                  % (('áll: ' + ', '.join(van)) if van else 'egyik sem áll'), 'szójelenlét'))
            return True
        d = self.szk.lanc_szo(szo)
        if not d:
            return False
        van = bool(d['strongok'] & strongok)
        self.sorok.append(Sor(e, ref, szoveg, 'ELTÉR' if van else 'egyezik',
                              'a mondat szerint a %s szava (%s, %s) nincs a versben; TAHOT/TAGNT: %s'
                              % (szo, d['atiras'], sj(d), 'ÁLL' if van else 'nem áll'), 'szójelenlét'))
        return True

    def _mas_szo(self, e, ref, versek, strongok, zaradek, szoveg, osszes_ref):
        """„más (héber) szóval”: (a) a záradék lánc-szava nem áll a versben; (b) idézett mondat szavai más versben."""
        for hu, d in self.szk.szavak.items():
            if d['rx'].search(zaradek):
                van = bool(d['strongok'] & strongok)
                self.sorok.append(Sor(e, ref, szoveg, 'ELTÉR' if van else 'egyezik',
                                      'a mondat szerint itt más szó áll, nem a %s (%s, %s); TAHOT/TAGNT: %s'
                                      % (hu, d['atiras'], sj(d), 'a lánc szava ÁLL' if van else 'nem áll'),
                                      'szójelenlét'))
                return True
        # (b): az idézett mondat (más vers) tartalmi szavai: ha mind a versben állnak, a „más szó” nem igaz
        for m in OK.IDEZET_RX.finditer(szoveg):
            idez = m.group(2) or m.group(3)
            if not idez or len(OK.normal_szoveg(idez).split()) < 3:
                continue
            for forras_ref in osszes_ref:
                fv = self.adat.versek(forras_ref)
                if forras_ref == ref or not OK.karoli_egyezik(idez, OK.normal_szoveg(self.adat.karoli_szoveg(fv))):
                    continue
                idez_szavak = set(OK.normal_szoveg(idez).split())
                tart = sorted({s for k in fv for hu, s in self.adat.parok.get(k, [])
                               if s and s not in self.adat.gramm and not s.startswith('H90')
                               and set(OK.normal_szoveg(hu).split()) & idez_szavak})
                kozos = [s for s in tart if s in strongok]
                if tart and 2 * len(kozos) >= len(tart):   # az idézet tartalmi szavainak legalább fele közös
                    self.sorok.append(Sor(e, ref, szoveg, 'ELTÉR',
                                          'a mondat szerint itt más szó áll, mint a(z) %s idézetében; a(z) %s idézett '
                                          'szavai közül itt is áll: %s' % (forras_ref, forras_ref,
                                                                           ', '.join('%s (%s)' % (s, self._atiras(
                                                                               fv, s)) for s in kozos)),
                                          'szójelenlét'))
                    return True
        return False

    def _idezetek(self, e, szoveg, refek, lefedett):
        if SAJAT_FORDITAS.search(szoveg):
            return   # az E34 jelölése (DT614): a mondat idézete saját fordítás
        for m in OK.IDEZET_RX.finditer(szoveg):
            if m.group(1):
                continue   # zárójeles glossza: nem versidézet (E34)
            if JELENTES_GLOSSZA.search(szoveg[max(0, m.start() - 40):m.start()] + ' ' + szoveg[m.end():m.end() + 25]):
                continue   # szótári jelentés idézőjelben („néven nevezni” jelentésben): nem versidézet
            if szo_glossza(szoveg, m.start()):
                continue   # „(büthosz, βυθός, „a tenger mélye”)”: az eredeti nyelvű szó glosszája, nem versidézet
            idez = m.group(2) or m.group(3)
            if not idez or len(OK.normal_szoveg(idez).split()) < 3:
                continue
            if not refek:
                continue
            talalt = None
            for ref in refek:
                versek = self.adat.versek(ref)
                if versek and OK.karoli_egyezik(idez, OK.normal_szoveg(self.adat.karoli_szoveg(versek))):
                    talalt = ref
                    break
            if talalt:
                self.sorok.append(Sor(e, talalt, '„%s”' % idez, 'egyezik', 'Károli 1908: az idézet a vers szövege',
                                      'idézet'))
                if len(refek) == 1:
                    lefedett.add(talalt)
            else:
                self.sorok.append(Sor(e, ', '.join(refek), '„%s”' % idez, 'ELTÉR',
                                      'Károli 1908: az idézet a mondat egyik versének szövegével sem egyezik '
                                      '(a mondat versei: %s)' % ', '.join(refek), 'idézet'))

    def _szamok_ell(self, e, szoveg, ref_szakaszok=()):
        for m in SZAM_ELIDALT.finditer(szoveg):
            csop = {'Genezisből': 'Genezis', 'Ószövetség többi könyvéből': 'Ószövetség többi',
                    'Újszövetségből': 'újszövetségi'}[m.group(2)]
            self._szam_sor(e, szoveg, int(m.group(1)), 'hely', csop, m.group(0))
        for m in SZAM_RX.finditer(szoveg):
            ertek = szam_ertek(m.group(1))
            if ertek is None or any(k <= m.start() < v for k, v in ref_szakaszok):
                continue
            fonev = 'vers' if m.group(3).lower().startswith('vers') else 'hely'
            # gépi ítélet csak a motívum egészére vagy egy minősített részére szóló számra: a „lap”/„motívum” alany
            # legfeljebb négy szóval előtte, részhalmazt jelző szó nélkül („A motívum hat újszövetségi helyén”);
            # minden más szám kézi (pl. „a motívum helyei közül csak ebben a két versben”, „a motívum ívét két … vers”)
            elotte = szoveg[max(0, m.start() - 60):m.start()]
            alany = re.search(r'\b(?:a lap|a motívum)((?:\s+[^\s.;:,]+){0,4})\s*$', elotte, re.I)
            if alany and RESZHALMAZ.search(alany.group(1)):
                alany = None
            if alany and alany.group(1).strip() and not re.match(r'^\s*\d', alany.group(1)) and \
                    not re.search(r'(?<![%s])(?:sorol|ad|áll|tartalmaz)' % BETU, alany.group(1)):
                alany = None   # a szám és az alany között más bővítmény áll („a motívum ívét két … vers”)
            csop = self._szam_csoport(m.group(2)) if alany else None
            if csop is None and alany:
                kovet = re.split(r'[,;:.(]', szoveg[m.end():m.end() + 80])[0]
                csop = self._szam_csoport(kovet) or 'összes'
            if csop is None:
                if e.fejezet_strong and fonev == 'vers':
                    continue   # a Strong-szám versszáma külön (STRONG_SZAM)
                self.sorok.append(Sor(e, '–', m.group(0), 'kézi',
                                      'szám; a viszonyítási alap a mondatból nem állapítható meg (a motívum adata: '
                                      '%d hely, %d vers)' % self.szamok['összes'], 'szám'))
                continue
            felsorolt = self._utana_felsorolt(e, szoveg, m.end(), csop) if alany else []
            hely_n, vers_n = self.szamok[csop]
            if felsorolt and len(felsorolt) == ertek and ertek < (vers_n if fonev == 'vers' else hely_n):
                # F239 U4b (E41): „a motívum két ószövetségi helyén …”, és a bekezdés utána pontosan két ilyen helyet
                # sorol (Jón 2:6, Zsolt 71:20): a szám a felsorolt helyeké, nem a csoport egészéé — kézi, nem ELTÉR
                self.sorok.append(Sor(e, '–', m.group(0), 'kézi',
                                      '⚑ a szám a bekezdés utána felsorolt %d helyére szólhat (%s), nem a csoport '
                                      'egészére (%s: %d hely, %d vers): a mondat részhalmazt mond-e — kézi'
                                      % (ertek, ', '.join(felsorolt), csop, hely_n, vers_n), 'szám', jelzes='⚑'))
                continue
            self._szam_sor(e, szoveg, ertek, fonev, csop, m.group(0))
        if e.fejezet_strong:
            for m in STRONG_SZAM.finditer(szoveg):
                ertek = szam_ertek(m.group(1))
                n = self.adat.strong_versszam.get(e.fejezet_strong)
                if ertek is None or n is None:
                    continue
                self.sorok.append(Sor(e, '–', m.group(0), 'egyezik' if n == ertek else 'ELTÉR',
                                      '%s a TAHOT/TAGNT teljes táblán %d versben áll' % (e.fejezet_strong, n),
                                      'szám'))

    def _utana_felsorolt(self, e, szoveg, poz, csop):
        """A mondat `poz` utáni részének és a bekezdés következő mondatainak a motívumhoz és a `csop` csoporthoz
        tartozó igehelyei, sorrendben, ismétlés nélkül."""
        szovegek = [szoveg[poz:]]
        if e in self.egysegek:
            i = self.egysegek.index(e)
            szovegek += [x.szoveg for x in self.egysegek[i + 1:] if x.hely == e.hely and x.forras == e.forras]
        ki = []
        for t in szovegek:
            for _, _, refek in self.igeh.csoportok(t):
                for r in refek:
                    d = next((self.elof_vers[k] for k in self.adat.versek(r) if k in self.elof_vers), None)
                    if d is None or r in ki:
                        continue
                    konyv = r.rsplit(' ', 1)[0]
                    ujsz = konyv in UJSZ_KONYVEK
                    alap = csop.replace(' lexikai', '')
                    illik = {'összes': True, 'Genezis': konyv == '1Móz', 'Ószövetség többi': not ujsz and konyv != '1Móz',
                             'ószövetségi': not ujsz, 'újszövetségi': ujsz}.get(alap, False)
                    if illik:
                        ki.append(r)
        return ki

    def _szam_sor(self, e, szoveg, ertek, fonev, csop, allitas):
        hely, vers = self.szamok[csop]
        valos = vers if fonev == 'vers' else hely
        self.sorok.append(Sor(e, '–', allitas, 'egyezik' if valos == ertek else 'ELTÉR',
                              'adat/elofordulasok.tsv (id=%s), %s: %d hely, %d vers' % (self.mid, csop, hely, vers),
                              'szám'))


# ---------------------------------------------------------------------------
# Lektori összevetés
# ---------------------------------------------------------------------------
def lektor_tetelek(ut):
    with open(ut, 'r', encoding='utf-8') as f:
        szoveg = f.read()
    tetelek = []
    for m in re.finditer(r'^\*\*(\d+)\.\s+(.*?)\*\*\s*$(.*?)(?=^\*\*\d+\.|^## |\Z)', szoveg, re.M | re.S):
        test = m.group(3)
        vonatkozik = re.search(r'Erre vonatkozik:(.*)', test)
        gond = re.search(r'Mi a gond:(.*)', test)
        tetelek.append({'szam': int(m.group(1)), 'cim': m.group(2).strip(),
                        'vonatkozik': vonatkozik.group(1) if vonatkozik else '',
                        'gond': gond.group(1) if gond else ''})
    return tetelek


def lektor_pontossagi(t):
    return bool(re.search(r'\b[14]\.\s+(?:és\s+\d\.\s+)?kérdés|\b\d\.\s+és\s+[14]\.\s+kérdés', t['gond']))


NEM_LATJA_FORRAS = 'nem látja (a forrásban van, gépi tétel nélkül)'
NEM_LATJA_GENERALT = 'nem látja (nem a forrás prózája: generált blokk)'


def lektor_darabok(t):
    """A tétel „Erre vonatkozik” idézetei (a beágyazott „…” idézőjelekkel együtt), normalizált darabokra bontva."""
    darabok = []
    for idez in re.split(r'”\s*/\s*„', t['vonatkozik']):
        m = re.search(r'„(.*)”', idez)
        if not m:
            continue
        for d in re.split(r'…|\.\.\.', m.group(1)):
            n = OK.normal_szoveg(d)
            if len(n) >= 20:   # rövid darab (egy fordulat) sok egységre illene: csak a mondatnyi idézet azonosít
                darabok.append(n[:60])
    return darabok


def lektor_illeszt(t, sorok, egysegek):
    """A tétel idézett szövegrészeit tartalmazó egységek ítéletei -> (eredmény, sorok)."""
    darabok = lektor_darabok(t)
    if not darabok:
        return NEM_LATJA_GENERALT, []
    talalat = [s for s in sorok if any(d in OK.normal_szoveg(s.egyseg.szoveg) for d in darabok)]
    if not talalat:
        if any(any(d in OK.normal_szoveg(e.szoveg) for d in darabok) for e in egysegek):
            return NEM_LATJA_FORRAS, []
        return NEM_LATJA_GENERALT, []
    if any(s.itelet == 'ELTÉR' for s in talalat):
        return 'gépi', talalat
    if any(s.itelet == 'kézi' and s.jelzes for s in talalat):
        return 'kézi ⚑', talalat
    if any(s.itelet == 'kézi' for s in talalat):
        return 'kézi', talalat
    return 'nem látja (gépileg egyezik)', talalat


# ---------------------------------------------------------------------------
# Jelentés
# ---------------------------------------------------------------------------
def rovid(s, n=240):
    """A gépi tábla állítás-cellája: a hosszú mondat eleje (a teljes mondat a forrás során, a hely oszlop szerint)."""
    s = (s or '').replace('\n', ' ')
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + ' …'


def cella(s):
    return (s or '').replace('|', '¦').replace('\n', ' ')


def jelentes(mid, ell, adat, lektor=None, scope_forras='', egysegek=(), forras_leiras=None):
    sorok = ell.sorok
    kezi = [s for s in sorok if s.itelet == 'kézi']
    # kézi azonosító: egységenként és versenként egy
    kulcsok = {}
    # F224.4: előbb a régi fajták egységei (a K-számozás a régi tételeken nem változik), utána az új fajta, amely régi
    # tétel nélküli mondaton áll
    # F224.14: három szint — a régi fajták, az F224.4 fajtái, az F224.14 fajtái —, így egyik korábbi K-szám sem mozdul
    def szint(x):
        return 0 if x.tipus not in UJ_FAJTAK else (2 if x.tipus in ('idézeten túl', 'szabály-mondat') else 1)
    for s in sorted(kezi, key=szint):
        k = id(s.egyseg)   # egységenként egy tétel: a mondat egyszer, alatta versenként a bizonyíték
        if k not in kulcsok:
            kulcsok[k] = 'K%d' % (len(kulcsok) + 1)
    for s in kezi:
        s.kezi_id = kulcsok[id(s.egyseg)]
    elter = [s for s in sorok if s.itelet == 'ELTÉR']
    egyez = [s for s in sorok if s.itelet == 'egyezik']
    ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
    ki = []
    if lektor:
        tet = [t for t in lektor_tetelek(lektor) if lektor_pontossagi(t)]
        eredm = [(t, *lektor_illeszt(t, sorok, egysegek)) for t in tet]
        def db(x):
            return sum(1 for _, r, _ in eredm if r == x)
        nem = db(NEM_LATJA_FORRAS) + db(NEM_LATJA_GENERALT) + db('nem látja (gépileg egyezik)')
        ki.append('**Próba a lektor %d pontossági tételén (%s): gépileg megfogja %d, kézi listára teszi %d '
                  '(ebből ⚑ jelzéssel %d), nem látja %d (ebből %d generált blokkban áll, nem a forrás prózájában; '
                  '%d a forrásban gépi tétel nélkül; %d-nál a gépi ítélet „egyezik”).**'
                  % (len(tet), os.path.basename(lektor), db('gépi'), db('kézi') + db('kézi ⚑'), db('kézi ⚑'),
                     nem, db(NEM_LATJA_GENERALT), db(NEM_LATJA_FORRAS), db('nem látja (gépileg egyezik)')))
        ki.append('')
    ki.append('# ALLITAS %s — a próza versre hivatkozó állításai' % mid)
    ki.append('')
    ki.append('<!-- GENERÁLT: eszkozok/proza_allitas.py — kézzel nem szerkesztendő; újrafuttatással frissül. -->')
    ki.append('')
    ki.append('Forrás: %s. Kapu-szint: JELENTÉS. Gépi ítélet: **egyezik** / **ELTÉR** / **kézi** (az ellenőrzési '
              'listán, `K<n>`). A ⚑ gépi jelzés a kézi sorban: a magyar szó a versben más héber/görög szót fordít, '
              'mint a lánc szava, vagy a lánc szava nincs a versben.'
              % (forras_leiras or '`motivumok/%s.md` értelmező rései és az `adat/elofordulasok.tsv` `kapcsolodas` '
                                  'mezője (id=%s)' % (mid, mid)))
    ki.append('')
    ki.append('Összesen: %d gépi sor (ELTÉR %d, egyezik %d), %d kézi tétel (ebből ⚑ %d).'
              % (len(elter) + len(egyez), len(elter), len(egyez), len(kulcsok),
                 len({s.kezi_id for s in kezi if s.jelzes})))
    ki.append('')
    if lektor:
        ki.append('## Összevetés a lektorral')
        ki.append('')
        ki.append('A pontossági tétel: a lektor „Mi a gond” sora az 1. (az igehely maga) vagy a 4. kérdést nevezi. '
                  'Illesztés: a tétel idézett szövegrésze az ellenőrzési egység szövegében.')
        ki.append('')
        ki.append('| Lektor | Hely | Eredmény | Sorok |')
        ki.append('|---|---|---|---|')
        for t, r, ts_ in eredm:
            hiv = ', '.join(sorted({(s.kezi_id or s.itelet) + ('⚑' if s.jelzes else '') for s in ts_
                                    if s.itelet != 'egyezik'}))
            ki.append('| %d | %s | %s | %s |' % (t['szam'], cella(t['cim'][:70]),
                                                 r, cella(hiv)))
        ki.append('')
    ki.append('## Gépi ítéletek')
    ki.append('')
    ki.append('| # | Hely | Állítás | Vers | Gépi ítélet | Bizonyíték |')
    ki.append('|---|---|---|---|---|---|')
    n = 0
    for s in elter + egyez:
        n += 1
        ki.append('| %d | %s (%s) | %s | %s | %s | %s: %s |'
                  % (n, s.egyseg.hely, s.egyseg.forras, cella(rovid(s.allitas)), cella(s.vers),
                     '**ELTÉR**' if s.itelet == 'ELTÉR' else 'egyezik', s.tipus, cella(s.bizonyitek)))
    ki.append('')
    ki.append('## Ellenőrzési lista (kézi)')
    ki.append('')
    ki.append('Minden tételnél a kérdés: azt mondja-e a vers (a Károli és a héber/görög sor szerint), amit az '
              'állítás neki tulajdonít — az alany, a tárgy, a szó és a kapcsolat. A ⚑ tételek elöl. Egy K-tétel = '
              'egy állítás (a mondat), a benne idézett igehelyekkel; az ítélet az állítmányra szól, állításonként '
              '(az állítás-ellenőr, `.claude/agents/allitas-ellenor.md`).')
    ki.append('')
    rendezett = sorted(kulcsok.items(), key=lambda kv: (0 if any(s.jelzes for s in kezi if s.kezi_id == kv[1])
                                                        else 1, int(kv[1][1:])))
    for eid, kid in rendezett:
        tag = [s for s in kezi if s.kezi_id == kid]
        e = tag[0].egyseg
        versek_rendben = []
        for s in tag:
            if s.vers not in versek_rendben:
                versek_rendben.append(s.vers)
        ki.append('### %s%s · %s (%s) · %s' % (kid, ' ⚑' if any(s.jelzes for s in tag) else '', e.hely, e.forras,
                                                 ', '.join(versek_rendben)))
        ki.append('')
        ki.append('> %s' % e.szoveg.replace('\n', ' '))
        ki.append('')
        for vers in versek_rendben:
            versek = adat.versek(vers) if vers != '–' else []
            bizonyitek = [s.bizonyitek for s in tag if s.vers == vers and s.bizonyitek]
            if not versek and not bizonyitek:
                continue
            ki.append('- **%s**' % vers)
            if versek:
                ki.append('  - Károli: %s' % adat.karoli_szoveg(versek))
                ki.append('  - Héber/görög: %s' % (adat.heber_sor(versek) or '–'))
            for b in bizonyitek:
                ki.append('  - Gépi: %s' % b)
        # F224.15: a mondaton kívüli adat (az F2 bemenete; ítélet nélkül)
        kont = ell.kontextus(e, versek_rendben) if hasattr(ell, 'kontextus') else []
        if kont:
            ki.append('- **Mondaton kívüli adat** (a mondat része ezekhez is mérendő: a funkció-mező is állítás a '
                      'helyről; ki beszél, ki cselekszik; a szótár és a lap más mondata)')
            for x in kont:
                ki.append('  - %s' % x)
        ki.append('')
    ki.append('(proveniencia: scope=%s | forras=eszkozok/proza_allitas.py; TAHOT_kivonat.tsv, TAGNT_kivonat.tsv, '
              'Karoli_1908.tsv, Targum_PD.tsv, adat/elofordulasok.tsv, adat/jeloltek.tsv, adat/bdb_vers_jelentes.tsv, '
              'adat/thayer_vers_jelentes.tsv, adat/karoli_strong/parok_*.tsv (modell-kimenet, javaslat: '
              'csak jelzés) | ts=%s)' % (scope_forras, ts))
    return '\n'.join(ki) + '\n'


def cimsorok(*szovegek):
    """F224.4: a belső utalás lehetséges célpontjai: a forrás és a generált lap címsorai, valamint a félkövér
    bekezdés-címek („**Peshat — …**”, „**Az 1Móz 4:26: …**”)."""
    ki = []
    for t in szovegek:
        for sor in (t or '').split('\n'):
            s = sor.strip()
            if s.startswith('#'):
                ki.append(s)
            else:
                m = re.match(r'\*\*([^*]{2,120})\*\*', s)
                if m:
                    ki.append(m.group(1))
    return ki


def elof_beolvas(elof_ut, idk):
    """A motívum(ok) `elofordulasok.tsv`-sorai és a sorszámuk (igehely -> fájlsor)."""
    elof_sorok, elof_sorszam = [], {}
    sorszam = 0
    with open(elof_ut, 'r', encoding='utf-8') as f:
        fej = None
        for sor in f:
            sorszam += 1
            sor = sor.rstrip('\n').rstrip('\r')
            if sor.startswith('#') or not sor:
                continue
            if fej is None:
                fej = sor.split('\t')
                continue
            d = dict(zip(fej, sor.split('\t')))
            if d.get('id') in idk:
                elof_sorok.append(d)
                elof_sorszam[d['igehely']] = sorszam
    return elof_sorok, elof_sorszam


def futtat(mid, md_ut=None, elof_ut=T_ELOF, lap_ut=None, jelolt_ut=None):
    md_ut = md_ut or os.path.join(ROOT, 'motivumok', '%s.md' % mid)
    with open(md_ut, 'r', encoding='utf-8') as f:
        forras = f.read()
    elof_sorok, elof_sorszam = elof_beolvas(elof_ut, {mid})
    egysegek = res_egysegek(md_ut) + kapcsolodas_egysegek(elof_sorok, elof_sorszam)
    lap_ut = lap_ut or os.path.join(ROOT, 'lexikon', '%s_TUDOMANYOS.md' % mid)
    lap = ''
    if os.path.exists(lap_ut):
        with open(lap_ut, 'r', encoding='utf-8') as f:
            lap = f.read()
    ell, adat, szk = ellenoriz_egysegek(mid, {mid}, forras, egysegek, elof_sorok, lap, jelolt_ut)
    return ell, adat, szk, len(egysegek)


def ellenoriz_egysegek(mid, idk, forras, egysegek, elof_sorok, lap='', jelolt_ut=None):
    """A kinyert egységek ellenőrzése a vers és az adat mellett (a motívum- és a tanulmány-mód közös része): a
    versek adata, a szókészlet a forrás megnevezéseiből, a motívum(ok) kapcsolat- és jelölt-sorai, a címsorok."""
    adat = Adat()
    igeh = Igehelyek()
    versek = set()
    for e in egysegek:
        for _, _, refek in igeh.csoportok(e.szoveg):
            for r in refek:
                versek.update(adat.versek(r))
        if e.alap_ref:
            versek.update(adat.versek(e.alap_ref))
    for d in elof_sorok:
        versek.update(adat.versek(d['igehely']))
    fej_strongok = {e.fejezet_strong for e in egysegek if e.fejezet_strong}
    adat.betolt_szavak(versek, fej_strongok)
    adat.betolt_parok(versek)
    szk = Szokeszlet(forras, elof_sorok, adat)
    kapcsolatok = [d for d in tsv_dict(T_KAPCS) if d.get('id') in idk] if os.path.exists(T_KAPCS) else []
    ell = Ellenor(mid, adat, szk, elof_sorok, igeh, kapcsolatok)
    ell.egysegek = egysegek
    jelolt_ut = jelolt_ut or T_JELOLT
    # DT803: a tanulmány-jelölt döntése nem a hely döntése (szótári besorolás: „elutasított/nyitott jelölt”)
    ell.jeloltek = [d for d in tsv_dict(jelolt_ut) if d.get('id') in idk and not tanulmany_jelolt_e(d)] \
        if os.path.exists(jelolt_ut) else []
    ell.cimek = cimsorok(forras, lap)
    for e in egysegek:
        ell.egyseg(e)
    return ell, adat, szk


# ---------------------------------------------------------------------------
# F205 M3: tanulmány-mód (`--tanulmany`) — új bemenet, új ellenőrző logika nélkül
# ---------------------------------------------------------------------------
TANULMANY_VALTOZAT = re.compile(r'^\*v\d+\b')   # a tanulmány fejléc-changelogja („*v4 — 2026.09.03 (…)*”)


def tanulmany_egysegek(md_ut, motivum=None):
    """(egységek, blokkok, blokk_hibák): az igeszakasz-tanulmány prózája és a jelölt blokkok olvasói szövegei.
    `motivum` megadásakor a más (érvényes azonosítójú) motívum blokkja kimarad: annak szövege más lánc szavaira szól.

    A próza a rések szabályai szerint (`res_egysegek`): mondatonként, a címsor egyetlen Strong-száma a fejezet
    Strong-ja, a táblázat-, megjegyzés-, proveniencia- és kódblokk-sor kimarad; kimarad a fejléc-changelog és a
    blokkok belseje is. A blokk (2. sablon 4/b.; az elemzés a `tanulmany_kinyer.blokkok_elemez`, importálva) olvasói
    szövegei (`tanulmany_kinyer.olvasoi_szovegek`: funkció, a negatív próba indoklása, a jelentéspont olvasata és
    eltérés-indoka, a vita és a visszhang mondata) a blokk saját igehelyére szólnak (`alap_ref`), mint az adatsor
    `kapcsolodas`-prózája. Mindkét fajta `rés:` forrású egység: a rés-próbák (hatókör, az F224 fajtái) rajtuk is
    futnak."""
    import tanulmany_kinyer as TK  # noqa: E402  (csak a tanulmány-mód: a blokk-elemző és az olvasói szövegek)
    with open(md_ut, 'r', encoding='utf-8') as f:
        szoveg = f.read()
    nev = os.path.basename(md_ut)
    blokkok, blokk_hibak = TK.blokkok_elemez(szoveg)
    egysegek, fejezet_strong, kod, blokkban = [], None, False, False
    for i, sor in enumerate(szoveg.replace('\r\n', '\n').split('\n'), 1):
        s = sor.strip()
        if s.startswith('```'):
            kod = not kod
            continue
        if kod:
            continue
        if TK.BLOKK_KEZDET.match(sor):
            blokkban = True
            continue
        if sor == TK.BLOKK_VEGE:
            blokkban = False
            continue
        if blokkban:
            continue
        if s.startswith('#'):
            fs = re.findall(r'\b([HG]\d{4})\b', s)
            fejezet_strong = fs[0] if len(fs) == 1 else None
            continue
        if not s or s.startswith('<!--') or s.startswith('*Proveniencia') or s.startswith('【') \
                or s.startswith('|') or TANULMANY_VALTOZAT.match(s):
            continue
        s = re.sub(r'<!--.*?-->', '', s)
        for mo in mondatok(s):
            egysegek.append(Egyseg('rés:tanulmány', '%s:%d' % (nev, i), mo, fejezet_strong=fejezet_strong))
    for b in blokkok:
        if motivum and TK.MOTIVUM_ID.match(b['motivum']) and b['motivum'] != motivum:
            continue
        for p in b['pontok']:
            for pont, t in TK.olvasoi_szovegek({'pontok': [p]}):
                for mo in mondatok(t.strip()):
                    egysegek.append(Egyseg('rés:blokk-' + pont.replace(' ', '_'), '%s:%d' % (nev, p['sor']), mo,
                                           alap_ref=b['igehely']))
    return egysegek, blokkok, blokk_hibak


def tanulmany_motivumok(blokkok):
    """A blokkok fejlécének érvényes motívum-azonosítói (az `új` és a `—` kimarad), sorrendben."""
    import tanulmany_kinyer as TK  # noqa: E402
    ki = []
    for b in blokkok:
        m = b.get('motivum', '')
        if TK.MOTIVUM_ID.match(m) and m not in ki:
            ki.append(m)
    return ki


class TobbMotivum(ValueError):
    """A blokkok több motívumot neveznek meg, és nincs `--motivum`: a szám- és a kapcsolat-próba viszonyítási alapja
    nem egyértelmű (az összevont darabszám egyik motívumé sem), ezért a futás motívumonként megy."""


def futtat_tanulmany(md_ut, motivum=None, elof_ut=T_ELOF, jelolt_ut=None):
    """(ell, adat, szk, egységszám, motívumok, blokk_hibák). A motívum-környezet (az adatsorok, a kapcsolat- és a
    jelölt-sorok, a lánc szavai) egyetlen motívumé: a megadott `motivum`, vagy a blokkok egyetlen motívuma. Több
    blokkmotívumnál `motivum` nélkül `TobbMotivum`; motívum nélkül a próbák a vers adatára szűkülnek (a szám- és a
    kapcsolat-próbának nincs viszonyítási alapja)."""
    with open(md_ut, 'r', encoding='utf-8') as f:
        forras = f.read()
    egysegek, blokkok, blokk_hibak = tanulmany_egysegek(md_ut, motivum)
    if motivum:
        idk = [motivum]
    else:
        idk = tanulmany_motivumok(blokkok)
        if len(idk) > 1:
            raise TobbMotivum('a blokkok több motívumot neveznek meg (%s): a futás motívumonként megy, '
                              '`--motivum <ID>`-vel' % ', '.join(idk))
    elof_sorok, _ = elof_beolvas(elof_ut, set(idk))
    mid = '+'.join(idk) or '–'
    ell, adat, szk = ellenoriz_egysegek(mid, set(idk), forras, egysegek, elof_sorok, '', jelolt_ut)
    return ell, adat, szk, len(egysegek), idk, blokk_hibak


U3_JELOLES = '10_PaRDeS_U3_proza_prompt_sablon'   # az új formájú (10-es sablon szerinti) forrás NAPLÓ-sorában áll
FORRAS_ID = re.compile(r'^([A-Z]+-\d{3})\.md$')


def uj_formaju(forras, szk):
    """F200.7: a forrás a 10-es sablon szerint készült-e: a lánc szavait megnevezi (a próbák szókészlete nem üres), vagy
    a NAPLÓ-sora a 10-es sablonra hivatkozik. A régi formájúnál (N-F200c) a szókészlet üres: a gépi ítélet ott a
    fordulat- és a számpróbára szűkül, az ELTÉR-sorai jórészt jelöletlen saját fordítások idézőjelben."""
    return bool(szk.szavak) or U3_JELOLES in forras


# ---------------------------------------------------------------------------
# KI22.12: próza-frissesség (`adat/proza_forras.tsv`) — az E41 része
# ---------------------------------------------------------------------------
FRISS_TABLA = 'adat/proza_forras.tsv'
FRISS_BEMENET_FEJ = ['id', 'allitas', 'forrasfajl', 'kulcs']
FRISS_FEJ = FRISS_BEMENET_FEJ + ['hash']
FRISS_HASH = re.compile(r'[0-9a-f]{64}')
FRISS_MEGJEGYZES = ('# Próza-frissesség (241 KI22.12, E41). Írja: eszkozok/proza_allitas.py --frissesseg-ir; '
                    'a hash-t kézzel nem írjuk.')


class FrissHiba(ValueError):
    """Egy frissesség-sor vagy a tábla hibája (a szövege az ok)."""


def _egy_szokoz(s):
    return ' '.join(s.split())


def _szohataron(reszlet, szoveg):
    """A `reszlet` szóhatáron áll-e a `szoveg`-ben (bármelyik előfordulása); számjeggyel kezdődő / végződő részletnél a
    `.`, `,` vagy szóköz mögötti további számjegy is ugyanaz a szám („áll 5” nem egyezik az „áll 5 700”-zal)."""
    minta = r'(?<!\w)%s(?!\w)' % re.escape(reszlet)
    if reszlet[:1].isdigit():
        minta = r'(?<!\d[., ])' + minta
    if reszlet[-1:].isdigit():
        minta += r'(?![., ]\d)'
    return re.search(minta, szoveg) is not None


def _olvas(ut, kodolas='utf-8-sig'):
    """A fájl szövege sorvég-átalakítás nélkül; hiányzó, olvashatatlan vagy nem UTF-8 fájl: FrissHiba."""
    try:
        with open(ut, 'r', encoding=kodolas, newline='') as f:
            return f.read()
    except UnicodeDecodeError:
        raise FrissHiba('a fájl nem UTF-8: %s' % ut)
    except (OSError, ValueError) as h:
        raise FrissHiba('a fájl nem olvasható: %s (%s)' % (ut, getattr(h, 'strerror', None) or h))


def _tabla_sorok(szoveg, fejlec):
    """(sorok, adat, kikommentelt): a `split('\\n')` sorai (a `\\r` megmarad), az adatsorok [(index, mezők)] a fejléc
    után, és a fejléc utáni, tabot tartalmazó '#' sorok (kikommentelt adatsor, ugyanígy). A többi '#' és az üres sor
    kimarad; rossz vagy hiányzó fejléc: FrissHiba."""
    sorok = szoveg.split('\n')
    adat, kikommentelt, fej = [], [], False
    for i, sor in enumerate(sorok):
        s = sor.rstrip('\r').lstrip('\ufeff')
        if not s.strip():
            continue
        if s.startswith('#'):
            if fej and '\t' in s:
                kikommentelt.append((i, s.lstrip('# ').split('\t')))
            continue
        if not fej:
            if s.split('\t') != fejlec:
                if fejlec == FRISS_BEMENET_FEJ and 'hash' in s.split('\t'):
                    raise FrissHiba('a bemenetben nem állhat hash oszlop (a hash-t a gép számolja)')
                raise FrissHiba('rossz fejléc (a várt: %s)' % ', '.join(fejlec))
            fej = True
            continue
        adat.append((i, s.split('\t')))
    if not fej:
        raise FrissHiba('hiányzó fejléc (a várt: %s)' % ', '.join(fejlec))
    return sorok, adat, kikommentelt


class Frissesseg:
    """A forrásfájlok olvasása (futásonként egyszer) és egy sor hash-e."""

    def __init__(self, gyoker, mappa, tabla_ut=None):
        self.gyoker, self.mappa = gyoker, mappa
        self.tabla = os.path.realpath(tabla_ut) if tabla_ut else None
        self._szoveg = {}    # út -> szöveg | FrissHiba
        self._sorok = {}     # út -> (fejlécsor | None, oszlopok, sorok, mezőkre bontott sorok)
        self._proza = {}     # id -> a motívumforrás egyszóközös szövege

    def szoveg(self, ut):
        if ut not in self._szoveg:
            try:
                self._szoveg[ut] = _olvas(ut)
            except FrissHiba as h:
                self._szoveg[ut] = h
        if isinstance(self._szoveg[ut], FrissHiba):
            raise self._szoveg[ut]
        return self._szoveg[ut]

    def allitas_all(self, mid, allitas):
        if mid not in self._proza:
            ut = os.path.join(self.mappa, mid + '.md')
            if '/' in mid or '\\' in mid or not os.path.isfile(ut):
                raise FrissHiba('hiányzó motívumforrás: motivumok/%s.md' % mid)
            self._proza[mid] = _egy_szokoz(re.sub(r'<!--.*?-->', ' ', self.szoveg(ut), flags=re.S))
        if not _szohataron(_egy_szokoz(allitas), self._proza[mid]):
            raise FrissHiba('árva állítás: a mondat nincs a motivumok/%s.md-ben' % mid)

    def _forras(self, rel):
        if '\\' in rel or rel.startswith('/') or re.match(r'[A-Za-z]:', rel) or '..' in rel.split('/'):
            raise FrissHiba('rossz út (repó-relatív, „/” elválasztó, „..” nélkül)')
        ut = os.path.join(self.gyoker, *rel.split('/'))
        if os.path.realpath(ut) == self.tabla:
            raise FrissHiba('önhivatkozás: a forrásfájl maga a frissesség-tábla')
        if ut not in self._sorok:
            if not os.path.isfile(ut):
                raise FrissHiba('hiányzó forrásfájl')
            sorok = [s.rstrip('\r\n') for s in self.szoveg(ut).split('\n')]
            if rel.lower().endswith('.tsv'):
                sorok = [s for s in sorok if s.strip() and not s.startswith('#')]
                fej, sorok = (sorok[0], sorok[1:]) if sorok else (None, [])
                oszlopok = fej.split('\t') if fej is not None else []
                self._sorok[ut] = (fej, oszlopok, sorok, [s.split('\t') for s in sorok])
            else:
                self._sorok[ut] = (None, None, [s for s in sorok if s.strip()], None)
        return self._sorok[ut]

    def darabok(self, rel, kulcs):
        """A hash-elt sorlista: `.tsv`-nél a fejléc és a rendezett talált sorok, másnál a nem üres sorok."""
        fej, oszlopok, sorok, mezok = self._forras(rel)
        if kulcs != '*':
            if oszlopok is None:
                raise FrissHiba('rossz kulcs: feltételes kulcs csak .tsv forrásnál állhat')
            feltetelek = []
            for tag in kulcs.split(' & '):
                oszlop, jel, ertek = tag.partition('=')
                if not jel or not oszlop:
                    raise FrissHiba('rossz kulcs: értelmezhetetlen feltétel: „%s”' % tag)
                if oszlop not in oszlopok:
                    raise FrissHiba('rossz kulcs: ismeretlen oszlop: „%s”' % oszlop)
                feltetelek.append((oszlopok.index(oszlop), ertek))
            sorok = [s for s, m in zip(sorok, mezok)
                     if all((m[i] if i < len(m) else '') == v for i, v in feltetelek)]
        if not sorok:
            raise FrissHiba('a forrássor eltűnt (0 talált sor): újra egyeztetendő')
        # .tsv: az átrendezés nem változás; más fájlnál a sorrend is tartalom
        return [fej] + sorted(sorok) if oszlopok is not None else sorok

    def hash(self, rel, kulcs):
        return hashlib.sha256('\n'.join(self.darabok(rel, kulcs)).encode('utf-8')).hexdigest()

    def szamol(self, mezok, latott):
        """Egy sor (id, állítás, forrásfájl, kulcs[, hash]) alaki és forrás-próbái; visszatér: a számolt hash."""
        kulcsszam = len(FRISS_BEMENET_FEJ)
        if any(not m.strip() for m in mezok):
            raise FrissHiba('üres mező')
        kulcs = tuple(mezok[:kulcsszam])
        if kulcs in latott:
            raise FrissHiba('ismételt kulcs (id + állítás + forrásfájl + kulcs)')
        latott.add(kulcs)
        if len(mezok) > kulcsszam and not FRISS_HASH.fullmatch(mezok[kulcsszam]):
            raise FrissHiba('rossz alakú hash (64 kisbetűs hex jegy)')
        mid, allitas, rel, felt = kulcs
        self.allitas_all(mid, allitas)
        return self.hash(rel, felt)


def _sor_hiba(sorszam, mezok, ok):
    mid, allitas, rel, kulcs = (list(mezok) + [''] * 4)[:4]
    return '  - **HIBA** %s | sor %d | „%s” | %s | %s | %s\n' % (mid or '–', sorszam, rovid(allitas, 80), rel or '–',
                                                                kulcs or '–', ok)


def frissesseg(motivumok=(), gyoker=None, tabla_ut=None, mappa=None, kimenet=None):
    """A frissesség-szakasz kiírása. `motivumok`: az új formájú motívumok (sor nélkül „NINCS MÉRVE”). `tabla_ut` None:
    nincs tábla megadva — a `kapu()` adja meg a valódit; itt nincs alapértelmezés, hogy az ideiglenes mappával hívó
    (teszt) ne a valódi táblát mérje. Visszatér: (hibák száma, a mért sorok száma, a nem mért motívumok száma)."""
    gyoker = gyoker or ROOT
    mappa = mappa or os.path.join(gyoker, 'motivumok')
    kimenet = kimenet or sys.stdout
    kimenet.write('\n### Próza-frissesség (KI22.12)\n\n')
    if tabla_ut is None or not os.path.exists(tabla_ut):
        nev = FRISS_TABLA if tabla_ut is None else os.path.relpath(tabla_ut, gyoker).replace(os.sep, '/')
        kimenet.write('FRISSESSÉG: NINCS MÉRVE — nincs %s%s\n' % (
            nev, ' megadva (saját motívummappánál a tábla csak megadva mérődik)' if tabla_ut is None else ''))
        return 0, 0, len(motivumok)
    try:
        _, adat, kikommentelt = _tabla_sorok(_olvas(tabla_ut), FRISS_FEJ)
    except FrissHiba as h:
        kimenet.write('  - **HIBA** %s: %s\n' % (os.path.basename(tabla_ut), h))
        return 1, 0, len(motivumok)
    fr, latott, hibak, szamok = Frissesseg(gyoker, mappa, tabla_ut), set(), 0, {}
    for i, mezok in kikommentelt:
        hibak += 1
        kimenet.write(_sor_hiba(i + 1, mezok, 'kikommentelt adatsor (törlendő vagy visszaállítandó)'))
    for i, mezok in adat:
        friss = szamok.setdefault(mezok[0], [0, 0])   # id -> [friss, hibás]
        try:
            if len(mezok) != len(FRISS_FEJ):
                raise FrissHiba('rossz mezőszám (%d, a várt %d)' % (len(mezok), len(FRISS_FEJ)))
            if fr.szamol(mezok, latott) != mezok[4]:
                raise FrissHiba('eltérő hash, a forrássor megváltozott: újra egyeztetendő')
            friss[0] += 1
        except FrissHiba as h:
            friss[1] += 1
            hibak += 1
            kimenet.write(_sor_hiba(i + 1, mezok, h))
    for mid, (jo, rossz) in sorted(szamok.items()):
        kimenet.write('- %s: %d állítás-sor friss%s\n' % (mid or '–', jo, ', %d hibás' % rossz if rossz else ''))
    if not adat and not kikommentelt:
        kimenet.write('FRISSESSÉG: NINCS MÉRVE — a tábla üres (csak fejléc)\n')
    nem_mert = [m for m in motivumok if m not in szamok]
    for mid in nem_mert:
        kimenet.write('- %s: FRISSESSÉG NINCS MÉRVE — nincs sora a táblában\n' % mid)
    return hibak, len(adat), len(nem_mert)


def frissesseg_ir(bemenet_ut, tabla_ut=None, gyoker=None, mappa=None, kimenet=None):
    """`--frissesseg-ir`: a bemenet (`id, allitas, forrasfajl, kulcs`) sorainak hash-e gépből. Csak a megnevezett sorok
    változnak (a többi bájtra azonos); bármely hibánál semmit nem ír. Visszatér: kilépőkód (0 / 1)."""
    gyoker = gyoker or ROOT
    mappa = mappa or os.path.join(gyoker, 'motivumok')
    tabla_ut = tabla_ut or os.path.join(gyoker, *FRISS_TABLA.split('/'))
    kimenet = kimenet or sys.stdout
    hibak = []
    try:
        _, bemenet, _ = _tabla_sorok(_olvas(bemenet_ut), FRISS_BEMENET_FEJ)
    except FrissHiba as h:
        bemenet, hibak = [], ['  - **HIBA** bemenet: %s\n' % h]
    if os.path.exists(tabla_ut):
        try:
            # 'utf-8' (nem -sig) és sorvég-átalakítás nélkül: az érintetlen sorok bájtra azonosak maradnak
            sorok, meglevo, kikommentelt = _tabla_sorok(_olvas(tabla_ut, 'utf-8'), FRISS_FEJ)
            hibak += ['  - **HIBA** tábla, sor %d: kikommentelt adatsor\n' % (i + 1) for i, _ in kikommentelt]
        except FrissHiba as h:
            sorok, meglevo = [], []
            hibak.append('  - **HIBA** tábla: %s\n' % h)
    else:
        sorok, meglevo = [FRISS_MEGJEGYZES, '\t'.join(FRISS_FEJ), ''], []
    hely = {}
    for i, mezok in meglevo:
        if len(mezok) != len(FRISS_FEJ):
            hibak.append('  - **HIBA** tábla, sor %d: rossz mezőszám (%d)\n' % (i + 1, len(mezok)))
        elif tuple(mezok[:4]) in hely:
            hibak.append('  - **HIBA** tábla, sor %d: ismételt kulcs\n' % (i + 1))
        else:
            hely[tuple(mezok[:4])] = (i, mezok[4])
    fr, latott, uj_hashek = Frissesseg(gyoker, mappa, tabla_ut), set(), []
    for i, mezok in bemenet:
        try:
            if len(mezok) != len(FRISS_BEMENET_FEJ):
                raise FrissHiba('rossz mezőszám (%d, a várt %d)' % (len(mezok), len(FRISS_BEMENET_FEJ)))
            uj_hashek.append((tuple(mezok), fr.szamol(mezok, latott)))
        except FrissHiba as h:
            hibak.append(_sor_hiba(i + 1, mezok, h))
    if hibak:
        kimenet.write(''.join(hibak))
        kimenet.write('FRISSESSÉG-ÍRÓ: %d hiba; semmit nem írtam.\n' % len(hibak))
        return 1
    ujak, erintett, hozzaadott, jelentes_sorok = list(sorok), set(), [], []
    for kulcs, h in uj_hashek:
        nev = '%s | „%s” | %s | %s' % (kulcs[0], rovid(kulcs[1], 60), kulcs[2], kulcs[3])
        if kulcs not in hely:
            hozzaadott.append('\t'.join(kulcs + (h,)))
            jelentes_sorok.append('új: %s' % nev)
            continue
        i, regi = hely[kulcs]
        if regi == h:
            jelentes_sorok.append('változatlan: %s' % nev)
            continue
        veg = '\r' if sorok[i].endswith('\r') else ''
        mezok = sorok[i].rstrip('\r').split('\t')
        mezok[4] = h
        ujak[i] = '\t'.join(mezok) + veg
        erintett.add(i)
        jelentes_sorok.append('frissítve: %s (%s → %s)' % (nev, regi[:12], h[:12]))
    if erintett or hozzaadott:
        if any(a != b for i, (a, b) in enumerate(zip(sorok, ujak)) if i not in erintett) or len(sorok) != len(ujak):
            kimenet.write('FRISSESSÉG-ÍRÓ: egy érintetlen sor megváltozott volna; semmit nem írtam.\n')
            return 1
        if hozzaadott:
            if ujak[-1] == '':
                ujak.pop()
            ujak += hozzaadott + ['']
        ideiglenes = '%s.tmp.%d' % (tabla_ut, os.getpid())
        try:
            with open(ideiglenes, 'w', encoding='utf-8', newline='') as f:
                f.write('\n'.join(ujak))
            if os.path.exists(tabla_ut):
                os.chmod(ideiglenes, os.stat(tabla_ut).st_mode & 0o7777)
            os.replace(ideiglenes, tabla_ut)
        except OSError as h:
            kimenet.write('FRISSESSÉG-ÍRÓ: a tábla nem írható (%s); semmit nem írtam.\n' % h)
            return 1
        finally:
            if os.path.exists(ideiglenes):
                os.remove(ideiglenes)
    kimenet.write(''.join(x + '\n' for x in jelentes_sorok))
    return 0


def kapu(mappa=None, elof_ut=T_ELOF, kimenet=sys.stdout, tabla_ut=None, gyoker=None):
    """E41 (HIBA): az új formájú kézi forrásokon az ELTÉR-sor hiba, és (KI22.12) a próza-frissesség hibája is.
    A frissesség táblája: `tabla_ut`; ha nincs megadva, a valódi (`<gyoker>/adat/proza_forras.tsv`) — de csak akkor, ha
    a `mappa` sincs megadva: a saját (ideiglenes) mappával hívó a valódi táblát nem méri, a kimenet „NINCS MÉRVE”.
    Visszatér: az ELTÉR-sorok (az új formájúakon) és a frissességi hibák összege."""
    gyoker = gyoker or ROOT
    if tabla_ut is None and mappa is None:
        tabla_ut = os.path.join(gyoker, *FRISS_TABLA.split('/'))
    mappa = mappa or os.path.join(gyoker, 'motivumok')
    uj_formajuak = []
    kimenet.write('## Próza-állítás kapu (E41, HIBA)\n\n*Az ELTÉR-sor (gépi ítélet) HIBA az új formájú kézi forrásokon; '
                  'a kézi lista (⚑) és a „kézi” sorok jelentés. A régi formájú forrás kimarad (N-F200c).*\n\n')
    hibak = 0
    for nev in sorted(os.listdir(mappa)):
        m = FORRAS_ID.match(nev)
        if not m:
            continue
        mid, ut = m.group(1), os.path.join(mappa, nev)
        with open(ut, 'r', encoding='utf-8') as f:
            forras = f.read()
        ell, _, szk, n_egyseg = futtat(mid, ut, elof_ut)
        elterek = [s for s in ell.sorok if s.itelet == 'ELTÉR']
        egyezik = sum(1 for s in ell.sorok if s.itelet == 'egyezik')
        if not uj_formaju(forras, szk):
            kimenet.write('- %s: régi formájú forrás (a lánc szava nincs megnevezve, nincs 10-es sablon szerinti '
                          'NAPLÓ-sor): nem mérve; tájékoztatásul ELTÉR %d, egyezik %d\n' % (mid, len(elterek), egyezik))
            continue
        hibak += len(elterek)
        uj_formajuak.append(mid)
        kimenet.write('- %s: új formájú; ELTÉR %d, egyezik %d, kézi sor %d\n' % (
            mid, len(elterek), egyezik, sum(1 for s in ell.sorok if s.itelet == 'kézi' and s.tipus not in UJ_FAJTAK)))
        for s in elterek:
            kimenet.write('  - **HIBA** %s | %s | „%s” | %s | %s\n' % (
                mid, s.egyseg.hely, rovid(s.allitas, 120).replace('\n', ' '), s.vers, rovid(s.bizonyitek, 200)))
        for s in ell.sorok:
            if s.tipus in UJ_FAJTAK and JELENTES_JEL in s.bizonyitek:
                kimenet.write('  - JELENTÉS %s | %s | „%s” | %s\n' % (
                    mid, s.egyseg.hely, rovid(s.allitas, 120).replace('\n', ' '), rovid(s.bizonyitek, 240)))
    friss_hibak, mert, nem_mert = frissesseg(uj_formajuak, gyoker, tabla_ut, mappa, kimenet)
    if not mert and not friss_hibak:
        friss = 'a próza-frissesség NINCS MÉRVE'
    else:
        friss = 'frissességi hiba: %d' % friss_hibak
        if nem_mert:
            friss += ', %d új formájú motívumon a frissesség NINCS MÉRVE' % nem_mert
    if not hibak and not friss_hibak:
        kimenet.write('\nE41: nincs ELTÉR-sor az új formájú forrásokon; %s.\n' % friss)
    else:
        kimenet.write('\nE41 HIBA: %d ELTÉR-sor; %s; a részletek fent — a forrás javul (vagy az eszköz, teszttel), a gépi '
                      'ítélet nem írható felül; a frissességi hibánál az állítás újra egyeztetendő, utána '
                      '`--frissesseg-ir`.\n' % (hibak, friss))
    return hibak + friss_hibak


def main_tanulmany(a):
    """F205 M3: `--tanulmany <fájl>` — a jelentés ugyanaz a szerkezet, a forrás leírása és a cím a tanulmányé."""
    ut = a.tanulmany
    nev = os.path.splitext(os.path.basename(ut))[0]
    try:
        ell, adat, szk, n_egyseg, idk, blokk_hibak = futtat_tanulmany(ut, a.motivum)
    except TobbMotivum as h:
        print('HIBA: %s' % h, file=sys.stderr)
        return 2
    kimenet = a.kimenet or os.path.join(ROOT, 'naplok', 'ALLITAS_TANULMANY_%s.md' % nev)
    rel = os.path.relpath(os.path.abspath(ut), ROOT).replace(os.sep, '/')
    motiv = ', '.join(idk) if idk else 'nincs (a blokkok nem neveznek meg motívumot; szám- és kapcsolat-próba nélkül)'
    leiras = ('`%s` prózája és igehelyenkénti jelölt blokkjai (2. sablon 4/b.; a blokkok olvasói szövegei a blokk '
              'igehelyére szólnak); motívum-környezet: %s' % (rel, motiv))
    if blokk_hibak:
        leiras += ('; **%d blokk-hiba** (a hibás fejlécű blokk és a hibás pont kimarad; a kinyerő, '
                   '`eszkozok/tanulmany_kinyer.py`, megáll rajta): %s' % (len(blokk_hibak), ' · '.join(cella(h) for h in blokk_hibak)))
    scope = '%s (próza + blokkok), motívum-környezet: %s, %d egység' % (rel, ', '.join(idk) or '–', n_egyseg)
    szoveg = jelentes(nev, ell, adat, a.lektor, scope, ell.egysegek, forras_leiras=leiras)
    with open(kimenet, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
    elter = sum(1 for s in ell.sorok if s.itelet == 'ELTÉR')
    print('%s: %d egység; motívum-környezet: %s; blokk-hiba: %d' % (nev, n_egyseg, ', '.join(idk) or '–',
                                                                  len(blokk_hibak)))
    print('ELTÉR: %d, egyezik: %d, kézi sor: %d -> %s' % (
        elter, sum(1 for s in ell.sorok if s.itelet == 'egyezik'), sum(1 for s in ell.sorok if s.itelet == 'kézi'),
        kimenet))
    if szoveg.startswith('**Próba'):
        print(szoveg.split('\n', 1)[0])
    return 1 if (a.szigoru and elter) else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('id', nargs='?', help='motívum-azonosító, pl. HAMART-001 (`--kapu` nélkül kötelező)')
    ap.add_argument('--kapu', action='store_true', help='E41: minden új formájú forrás; ELTÉR-sorra 1-es kilépőkód')
    ap.add_argument('--frissesseg-ir', metavar='BEMENET',
                    help='KI22.12: a bemenet (id, allitas, forrasfajl, kulcs) sorainak hash-e a frissesség-táblába')
    ap.add_argument('--frissesseg-tabla', metavar='ÚT',
                    help='a frissesség-tábla (--kapu, --frissesseg-ir; alapértelmezés: adat/proza_forras.tsv)')
    ap.add_argument('--forras', help='a kézi forrás útja (alapértelmezés: motivumok/<ID>.md)')
    ap.add_argument('--lektor', help='lektori kérdéslista az összevetéshez (naplok/KIADAS_<ID>_lektor.md szerkezet)')
    ap.add_argument('--kimenet', help='a jelentés útja (alapértelmezés: naplok/ALLITAS_<ID>.md)')
    ap.add_argument('--szigoru', action='store_true', help='1-es kilépőkód, ha van ELTÉR-sor')
    ap.add_argument('--tanulmany', metavar='FÁJL',
                    help='F205: igeszakasz-tanulmány (próza + jelölt blokkok) a motívumforrás helyett')
    ap.add_argument('--motivum', metavar='ID',
                    help='a tanulmány-mód motívum-környezete (alapértelmezés: a blokkok egyetlen motívuma; több '
                         'blokkmotívumnál kötelező, a futás motívumonként megy)')
    a = ap.parse_args(argv)
    if a.frissesseg_ir == '' or a.frissesseg_tabla == '':
        ap.error('a --frissesseg-ir és a --frissesseg-tabla nem kaphat üres értéket')
    if a.frissesseg_ir is not None:
        if a.id or a.kapu or a.tanulmany or a.motivum:
            ap.error('a --frissesseg-ir mellett nem áll motívum-azonosító, --kapu, --tanulmany és --motivum')
        return frissesseg_ir(a.frissesseg_ir, a.frissesseg_tabla)
    if a.kapu:
        if a.tanulmany or a.motivum or a.id:
            ap.error('a --kapu mellett nem áll motívum-azonosító, --tanulmany és --motivum')
        return 1 if kapu(tabla_ut=a.frissesseg_tabla) else 0
    if a.frissesseg_tabla is not None:
        ap.error('a --frissesseg-tabla csak a --kapu és a --frissesseg-ir mellett áll')
    if a.tanulmany:
        if a.id or a.forras:
            ap.error('a --tanulmany mellett nem áll motívum-azonosító és --forras')
        return main_tanulmany(a)
    if a.motivum:
        ap.error('a --motivum csak a --tanulmany mellett áll')
    if not a.id:
        ap.error('motívum-azonosító kell (vagy --kapu, vagy --tanulmany)')
    ell, adat, szk, n_egyseg = futtat(a.id, a.forras)
    kimenet = a.kimenet or os.path.join(ROOT, 'naplok', 'ALLITAS_%s.md' % a.id)
    scope = 'motivumok/%s.md (rések) + adat/elofordulasok.tsv kapcsolodas (id=%s), %d egység' % (a.id, a.id, n_egyseg)
    szoveg = jelentes(a.id, ell, adat, a.lektor, scope, ell.egysegek)
    with open(kimenet, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
    elter = sum(1 for s in ell.sorok if s.itelet == 'ELTÉR')
    print('%s: %d egység; lánc-szavak: %s; szópárok: %s' % (
        a.id, n_egyseg, ', '.join('%s=%s' % (k, sj(v)) for k, v in szk.szavak.items()),
        '; '.join('%s=%s' % (k, '+'.join(p)) for k, p, _ in szk.szoparok)))
    print('ELTÉR: %d, egyezik: %d, kézi sor: %d -> %s' % (
        elter, sum(1 for s in ell.sorok if s.itelet == 'egyezik'), sum(1 for s in ell.sorok if s.itelet == 'kézi'),
        kimenet))
    if szoveg.startswith('**Próba'):
        print(szoveg.split('\n', 1)[0])
    return 1 if (a.szigoru and elter) else 0


if __name__ == '__main__':
    sys.exit(main())
