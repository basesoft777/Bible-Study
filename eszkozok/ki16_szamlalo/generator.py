"""KI16.1 — a 7 generátor-ok lapszöveg-számlálója (F241 D53, `naplok/F241_KI16_TERV_2026-12-21.md` 3. pont).

A számláló a KÉSZ LAP SZÖVEGÉT (`lexikon/<ID>_TUDOMANYOS.md`) olvassa soronként, nem a táblát és nem a generátort:
az ok MINDEN előfordulását keresi, nem csak a vizsgalista idézeteit (`naplok/KI16_meres/ki15_leletek.tsv`, a teljességi
mérce). A minta az ok oka szerint készült (a hiba a generátorban vagy a sablonban van), nem a vizsgalista szövege szerint;
a találat a lapon valódi hiba legyen: ahol a lap maga nem bizonyítja a hibát, ott nincs találat (ez az álnegatív kockázat,
okonként lent). Kimenet: `talalatok(lap_id, szoveg)` -> [(ok_id, sor_szam (1-tol), idezet)], tiszta függvény.

Közös szabály: a HTML-megjegyzések (`<!-- ... -->`, a kimenetben rejtett proveniencia-szöveg) a keresésnél üresek
(a sorszám megmarad); a találat idézete a lap sora vagy mondata, whitespace-egységesítve.

Az okok (hiba alakja · a minta oka · kizárt álpozitív-osztály · az álnegatív kockázat)

KI-ATLAG (`lapgen/megjelenites/md/kizart.py:138,145`)
  Hiba alakja: a 3. szakasz „A motívum minden helyére átlagosan N vizsgált vers jut.” mondatának N-je nem az 1.3 pont
  „Megvizsgált versek összesen” számából számolódik, hanem `egyen+csoport+nyitva`-ból (a bent lévő versek nélkül):
  HAMART 1784/49 = 36 a 1840/49 = 38 helyett.
  Minta: a mondat N-jét a lap saját 1.3 táblájából újraszámolja: T = „Megvizsgált versek összesen” sor, H = „A motívumhoz
  tartozik” sor „<H> igehely” része; várt = round(T/H). Találat, ha N != várt (a generátor is `round`-ot használ), vagy ha a
  mondat áll, de T vagy H nem olvasható ki (ellenőrizhetetlen átlag-állítás: a hibakapu inkább zajos, mint néma).
  Kizárt álpozitív: a helyes N-ű mondat (a javítás után is a lapon maradhat); ha a mondat nem áll a lapon (TEREMT-001:
  KIZART_ATLAG_HATAR alatt nincs), nincs találat.
  Álnegatív kockázat: ha a javítás az 1.3 tábla szövegét átírja, a mondat ellenőrizhetetlenné válik és találat lesz
  (ez szándékos: a számláló és a kapu együtt igazodik).

EREDET-SZURO (`lapgen/bemenet/szo_eredet.py:41,99-104`)
  Hiba alakja: „Thayer megjegyzést fűz hozzá, de abból az eredet nem olvasható ki biztosan.” (`Hallgatas.SZURT`), holott a
  Thayer-szócikk nyelvi bevezetője a lapon ugyanott megnevezi az eredetet: a `_GOROG_ELEJE` a zárójel elején csak
  vesszős felsorolást enged, a kötőszavas („κατά és ἄρα, vö. …”, angolul „and”/„or”) alakot nem, pedig az a Strong
  származtatását (κατα, αρα) szó szerint megerősíti.
  Minta: a „**szó (átírás)** · eredete: Strong szerint: <szavak> · Thayer megjegyzést fűz hozzá …” sor; a lemmához tartozó
  „##### G… — <szó (átírás)> · Thayer-szótár” fejezet első „A szócikk nyelvi bevezetője.” sorának első zárójele; találat, ha
  ez kötőszó (és/vagy/and/or) nélküli vagy kötőszavas görög szavak felsorolásával kezdődik, amelynek legalább egy kötőszava
  van, a felsorolást vessző/pontosvessző/zárás követi, és a szavak (ékezet és kisbetű nélkül) pontosan a Strong-származtatás
  szavai.
  Kizárt álpozitív: az a Thayer-megjegyzés, amelynek zárójele nem szólista (pl. „ἐπικαταράομαι átkot mondani …”,
  „a ὁ βύσσος = βυθός szóból”), vagy amely nem a Strong szavait adja: ott a „nem olvasható ki biztosan” igaz. Az LSJ- és a
  Strong-változat (Az LSJ megjegyzést …; Strong megjegyzést …) sem találat: a lapon nincs forrás, amelyből a hiba igazolható.
  Álnegatív kockázat: az a Thayer-fej, amely más (nem a fenti) okból szűrődik ki, itt nem számít.

F-TART (`adat/lapgen_sablonok.tsv:476` <- `lapgen/megjelenites/md/kartya.py:159`)
  Hiba alakja: „Csak egy verstartomány részeként idézi, jelentésponthoz nem köthető: <hely>.” (`s4.p2.helyein.tartomany`),
  holott ugyanaz a kártya „ⓘ Megjegyzés: <hely>: a BDB a helyet nem önállóan idézi, hanem a <szakasz> szakaszban az …
  verstartomány belsejében” sorral megnevezi a szakaszt: a hely a tartományon át jelentésponthoz köthető.
  Minta: a mondat (két találat-sor: maga a mondat, és a mondatot a lapon megcáfoló „Megjegyzés” sor, a mondatot követő
  legközelebbi, ugyanarra a helyre; ha nincs, a lap első ilyen sora). A mondat versei vesszővel, pontosvesszővel vagy
  „és”-sel választódnak el, és a könyvnév nélküli rövid alak az előző elem könyvnevét örökli („1Móz 4:26, 12:8” -> 12:8
  = 1Móz 12:8; „Sof 1:3; Ez 2:1”); a Megjegyzés-sor listajeles („- *ⓘ …”) is lehet. A Megjegyzés-sor önmagában nem találat: csak a
  cáfolt mondat mellett az (a mondat javítása után nem marad hiba).
  Kizárt álpozitív: a „Megjegyzés” sor mondat nélkül; a tartományt a lábjegyzetben/megjegyzésben említő szöveg
  („csak az 1Kir 18:24–25 tartományban idézi”); a KU6-ba sorolt „—” cella.
  Álnegatív kockázat: ha a javított mondat más szavakkal ugyanezt mondja, a számláló nem látja (a javított alak a
  „jelentésponthoz nem köthető” szó nélkül áll).

OSHL-BDB (`lapgen/bemenet/szo_eredet.py:216-224`)
  Hiba alakja: „A BDB szerint a gyöke: <gyök>” — de a gyök az OSHL adata (`Forras.BDB_GYOK` az OSHL-sorból), és a lap
  4.7 pontja a BDB-szócikkből mást ad: HAMART 2061 „gyök (√): דם”, 2107 „A BDB szerint a gyöke: אדם”.
  Minta: „A BDB szerint a gyöke: <R>” sor és ugyanazon szó (félkövér „szó (átírás)”) „gyök (√): <Y>” sora a lapon; találat,
  ha R mássalhangzó-váza (nikud, kantilláció nélkül, véglegesek egységesítve) nincs a Y héber szavainak vázai között
  (ha Y-ban nincs héber szó, akkor ha a két szöveg eltér). Ha a BDB-szócikk héber gyököt ad, az állított gyök pedig
  nem héber („A BDB szerint a gyöke: ismeretlen”), az is eltérés, tehát találat.
  Kizárt álpozitív: ahol a BDB-gyök és az állított gyök megegyezik (שֵׁם: „ismeretlen” mindkét helyen); ahol a lapon a szóhoz
  nincs „gyök (√)” sor, a mondat nem cáfolható (a forrásnév-tévesztés ott is fennállhat; ez az álnegatív kockázat).

LXX-TOCSALAD (`lapgen/bemenet/hatastortenet.py:396`, `lapgen/szamitas/hatastortenet.py:393`)
  Hiba alakja: „Septuaginta: a vizsgált verseken kívüli N versből M versben (P%) is ez a szó áll” — az M a szócsaládé
  (a ἁμαρτ-/ἀδικ- tőcsalád minden lemmájával), a mondat egy szót állít („ez a szó”); a „szócsalád” változat csak több
  lemmánál jelenik meg.
  Minta: a Septuaginta-oszlop egyetlen görög lemmát mutató, „is ez a szó áll” mondatú sora; ugyanazon héber szó 4.6
  „A legerősebben társuló szavak” sora a lapon ugyanennek a görög lemmának a Septuaginta-beli versszámát (X; az az egész
  Septuagintára, a vizsgált versekkel együtt, szó szerint a lemmára) adja; találat, ha M > X (a szó szerinti előfordulás
  nem érhet el M verset).
  Kizárt álpozitív: M <= X (γῆ: 188 a 200-ból); több lemmás sor (az más változat); ha a lemma nincs a 4.6 felsorolásban, a
  szám nem cáfolható. Álnegatív kockázat: a tőcsalád-szám olyan, hogy M <= X, mégis több szóé: ezt a lapból nem lehet
  bizonyítani.

LXX-TOKEN (`lapgen/szamitas/lxx.py:203`)
  Hiba alakja: az 5. szakasz (Ókori fordítások, LXX-híd) „Igehely (Károli) | Septuaginta-igehely | Héber kulcsszó | …”
  táblájának héber tokenje nem a formula tokenje: a vers két azonos lemmájú tokenjéből az utolsót adja (`utolso=True`):
  Jóel 2:32 `קֹרֵֽא (kóré)` a formula `יִקְרָ֛א (jikrá)` helyett.
  Minta: a tábla sorának héber tokenjét összeveti ugyanannak az igehelynek a 3. szakasz igehely-táblájában
  („| [<vers>](#ige-…) | <szöveg> — <HÉBER (átírás)>; … |”) szereplő héber tokenjeivel (mássalhangzó-váz); találat, ha
  egyikkel sem egyezik ÉS valamelyikkel ugyanaz a gyök. „Ugyanaz a gyök” (betű-alapú, a lap nem ad a tokenhez lemmát,
  a számláló tiszta függvény): a nyers vázak (a végleges ם ך ן megtartva) törzsei egyeznek: legfeljebb 3 névelő/elöljáró-
  előtag (ו ה ב כ ל מ) lehántva, utána legfeljebb egy végződés (ה ת תי תם נו ך ו ים ות ין ם) lehántva, a törzs legalább 3
  betű; a törzsben a ו/י magánhangzó-betű nélküli alak is törzs (ארור ~ ארורה ~ ארר; קרא ~ קראתי). A tökéletlen ige
  előtagját (י ת א נ) csak akkor hántja le, ha a hosszabb token így (a névelő/elöljáró lehántása után) 4+ betű és a
  lehántott törzs egyezik a másik, rövidebb és előtag nélküli token törzsével (קרא ~ יקרא ~ ויקרא).
  Más gyökű szó ugyanabban a versben nem találat (HAMART: אֲרוּרָה az igehely-táblában álló הָֽאֲדָמָה mellett; אדם ~ האדמה,
  mert a ם végleges, az אדמ-é nem; השמים ~ מים, mert a ש nem előtag). Kivétel: véletlen egybeesés lehetséges, ha két
  különböző szó törzse a lehántás után betűre azonos (pl. az ה végződés lehántása); a valódi lapokon ez nem fordult elő.
  Álnegatív kockázat (gyenge gyökök): III-ה: עָשָׂה ~ וַיַּעַשׂ; I-נ: נָתַן ~ וַיִּתֵּן; üreges: שׂוּם ~ וַיָּשֶׂם (a törzsek
  nem egyeznek: a lehántás nem állítja vissza a hiányzó gyökbetűt); a ש előtagú (שֶׁ-) alak és a két végződés együtt
  (pl. ים + személyrag) sem; a végleges betű miatt a ragozott és a ragtalan alak sem egyezik (שלום ~ שלומו).
  Kizárt álpozitív: az az igehely, amely az igehely-táblában nincs meg (nincs mivel összevetni); a nikud, a hangsúly és a
  véglegesek különbsége.

NEV-DOMAIN (`lexikon_general.py:680-681`, `nyilt_mag_export.py:47,54`, `nevelo.py`, `nyilt_mag_szovegek.py`)
  Hiba alakja: a lap a lexikon nevét vagy domainjét nem a „Biblia-Lexikon” (angolul „Bible Lexicon”) és a biblialex.org
  alakban írja (a „Hogyan idézd” sor; korábban „Logosz-lexikon”, logoszlexikon.hu).
  Szabály (KI22.17): (a) a „**Hogyan idézd.**” bekezdésben a dőlt kiadványcím csak a fenti két név, a webcímek hosztja csak
  biblialex.org vagy doi.org lehet; (b) bárhol: „lex”-et tartalmazó hoszt vagy domain, amely nem biblialex.org; (c) a régi
  „Logosz-lexikon” névalak bárhol. Egy sor egy lelet.
  Kizárt álpozitív: a „logosz” szó önmagában, a fájlnevek (a domain-vizsgálat ismert végződésekre szűkül), a HTML-megjegyzés.
  Álnegatív kockázat: séma nélküli domain a felsoroltaktól eltérő végződéssel; nem dőlt, nem a régi alakú téves cím.
"""
import argparse
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

OK_IDK = ('KI-ATLAG', 'EREDET-SZURO', 'F-TART', 'OSHL-BDB', 'LXX-TOCSALAD', 'LXX-TOKEN', 'NEV-DOMAIN')
LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')

_HEBER = '\u0590-\u05ff\ufb1d-\ufb4f'
_GOROG = '\u0370-\u03ff\u1f00-\u1fff'
_SZAMKAR = r'\d \u00a0\u202f'          # a számjegy és a ezres tagoló (szóköz, nbsp, keskeny nbsp)
_HEBER_RX = re.compile('[%s]+' % _HEBER)
_GOROG_RX = re.compile('[%s]{2,}' % _GOROG)
_VEGLEGES = str.maketrans('ךםןףץ', 'כמנפצ')
_KOTOSZO = r'(?:és|vagy|and|or)'


# --- közös segédek -------------------------------------------------------------------------------------------------

def _komment_nelkul(szoveg):
    """A HTML-megjegyzések üresek, a sorok száma marad."""
    return re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), szoveg, flags=re.S)


def _egysor(s, hossz=220):
    return re.sub(r'\s+', ' ', s).strip()[:hossz]


def _szam(s):
    szamjegyek = re.sub(r'\D', '', s)
    return int(szamjegyek) if szamjegyek else None


def _heber_vaz(s):
    """A héber szöveg mássalhangzó-váza: nikud, kantilláció és egyéb jel nélkül, véglegesek egységesítve."""
    d = unicodedata.normalize('NFD', s)
    return ''.join(c for c in d if '\u05d0' <= c <= '\u05ea').translate(_VEGLEGES)


def _gorog_norm(s):
    d = unicodedata.normalize('NFD', s)
    return ''.join(c for c in d if not unicodedata.combining(c)).lower().replace('ς', 'σ')


def _cimke_nelkul(s):
    return re.sub(r'<[^>]+>', '', s)


# --- KI-ATLAG ------------------------------------------------------------------------------------------------------

_ATLAG_RX = re.compile(r'A motívum minden helyére átlagosan (\d[%s]*?) vizsgált vers jut\.' % _SZAMKAR)
_OSSZES_RX = re.compile(r'\*\*Megvizsgált versek összesen\*\*[ \t]*\|[ \t]*\*\*([%s]+)\*\*' % _SZAMKAR)
_HELYEK_RX = re.compile(r'\*\*A motívumhoz tartozik\*\*[ \t]*\|[ \t]*\*\*[%s]+\*\*[ \t]*\|[ \t]*(\d[%s]*?)[ \t]*igehely'
                        % (_SZAMKAR, _SZAMKAR))


def _ki_atlag(sorok, szoveg):
    ossz = _OSSZES_RX.search(szoveg)
    helyek = _HELYEK_RX.search(szoveg)
    t = _szam(ossz.group(1)) if ossz else None
    h = _szam(helyek.group(1)) if helyek else None
    vart = round(t / h) if t and h else None
    ki = []
    for i, sor in enumerate(sorok):
        for m in _ATLAG_RX.finditer(sor):
            n = _szam(m.group(1))
            if vart is None or n != vart:
                ki.append(('KI-ATLAG', i + 1, _egysor(m.group(0))))
    return ki


# --- EREDET-SZURO --------------------------------------------------------------------------------------------------

_SZURT_THAYER = 'Thayer megjegyzést fűz hozzá, de abból az eredet nem olvasható ki biztosan.'
_ERED_SOR_RX = re.compile(r'^\*\*(?P<szo>[^*]+)\*\* · eredete: (?P<farok>.*)$')
_STRONG_SZAVAK_RX = re.compile(r'Strong szerint: (?P<sz>[^·]+?)(?: · |$)')
_BEVEZETO = '**A szócikk nyelvi bevezetője.**'
_FEJEZET_RX = re.compile(r'^#{4,6} ')
_GSZO = '[%s]{2,}' % _GOROG
_LISTA_RX = re.compile(r'^(?:(?:from|a|az)\s+)?(?P<l>' + _GSZO + r'(?:(?:\s*,\s*|\s+' + _KOTOSZO + r'\s+)' + _GSZO
                       + r')*)\s*(?:,|;|$)')


def _elso_zarojel(szoveg):
    """A szöveg első zárójeles csoportja (egymásba ágyazott zárójellel), a zárójelek nélkül; None, ha nincs."""
    kezd = szoveg.find('(')
    if kezd < 0:
        return None
    szint = 0
    for j in range(kezd, len(szoveg)):
        if szoveg[j] == '(':
            szint += 1
        elif szoveg[j] == ')':
            szint -= 1
            if szint == 0:
                return szoveg[kezd + 1:j]
    return szoveg[kezd + 1:]


def _thayer_bevezeto(sorok, szo):
    """A `szo` Thayer-fejezetének első nyelvi bevezető sora (a következő fejezetig), None, ha nincs."""
    fej = re.compile(r'^#{4,6} G\d+ — %s · Thayer-szótár' % re.escape(szo))
    for i, sor in enumerate(sorok):
        if fej.match(sor):
            for j in range(i + 1, len(sorok)):
                if _FEJEZET_RX.match(sorok[j]):
                    return None
                if sorok[j].startswith(_BEVEZETO):
                    return sorok[j][len(_BEVEZETO):]
            return None
    return None


def _eredet_szuro(sorok, szoveg):
    ki = []
    for i, sor in enumerate(sorok):
        if _SZURT_THAYER not in sor:
            continue
        m = _ERED_SOR_RX.match(sor)
        if m is None:
            continue
        s = _STRONG_SZAVAK_RX.search(m.group('farok'))
        if s is None:
            continue
        strong = {_gorog_norm(w) for w in _GOROG_RX.findall(s.group('sz'))}
        if not strong:
            continue
        bev = _thayer_bevezeto(sorok, m.group('szo').strip())
        if bev is None:
            continue
        zarojel = _elso_zarojel(_cimke_nelkul(bev))
        if zarojel is None:
            continue
        lista = _LISTA_RX.match(zarojel.strip())
        if lista is None or not re.search(r'\s%s\s' % _KOTOSZO, lista.group('l')):
            continue
        if {_gorog_norm(w) for w in _GOROG_RX.findall(lista.group('l'))} != strong:
            continue
        ki.append(('EREDET-SZURO', i + 1, _egysor(m.group('szo') + ': ' + _SZURT_THAYER + ' [Thayer: (' + lista.group('l') + ')]')))
    return ki


# --- F-TART --------------------------------------------------------------------------------------------------------

_TART_RX = re.compile(r'Csak egy verstartomány részeként idézi, jelentésponthoz nem köthető: (?P<v>[^<\n]*?)\.(?=\s|$|<)')
_MEGJ_RX = re.compile(r'^[\s>\-]*\*ⓘ Megjegyzés: (?P<v>[^:\n]+:\d+): a BDB a helyet nem önállóan idézi')


_VERS_TELJES_RX = re.compile(r'^(?P<konyv>.+?)\s+(?P<hely>\d+:\d+(?:[-–]\d+)?)$')
_VERS_ROVID_RX = re.compile(r'^\d+:\d+(?:[-–]\d+)?$')


def _versek_listaja(lista):
    """A mondat versei teljes alakban: a vessző, a pontosvessző és az „és” választ el; a könyvnév nélküli rövid alak
    („1Móz 4:26, 12:8” -> „12:8”) az előző elem könyvnevét, a csak versszámos („1Kir 18:24, 26”) a könyvét és fejezetét
    örökli."""
    ki, konyv, fejezet = [], None, None
    for elem in re.split(r'\s*(?:,|;|\sés\s)\s*', lista.strip()):
        elem = elem.strip()
        if not elem:
            continue
        if elem.isdigit():
            if konyv and fejezet:
                ki.append('%s %s:%s' % (konyv, fejezet, elem))
            continue
        if _VERS_ROVID_RX.match(elem):
            if konyv:
                ki.append('%s %s' % (konyv, elem))
                fejezet = elem.split(':')[0]
            continue
        m = _VERS_TELJES_RX.match(elem)
        if m:
            konyv = m.group('konyv')
            fejezet = m.group('hely').split(':')[0]
            ki.append(elem)
    return ki


def _f_tart(sorok, szoveg):
    megj = {}
    for i, sor in enumerate(sorok):
        m = _MEGJ_RX.match(sor)
        if m:
            megj.setdefault(m.group('v').strip(), []).append(i)
    ki, latott = [], set()
    for i, sor in enumerate(sorok):
        for m in _TART_RX.finditer(sor):
            ki.append(('F-TART', i + 1, _egysor(m.group(0))))
            for vers in _versek_listaja(m.group('v')):
                lehet = megj.get(vers, [])
                if not lehet:
                    continue
                utana = [j for j in lehet if j > i]
                j = utana[0] if utana else lehet[0]
                if j not in latott:
                    latott.add(j)
                    ki.append(('F-TART', j + 1, _egysor(sorok[j])))
    return ki


# --- OSHL-BDB ------------------------------------------------------------------------------------------------------

_BDB_GYOK_RX = re.compile(r'^\*\*(?P<szo>[^*]+)\*\* · .*?A BDB szerint a gyöke: (?P<gyok>.+?)(?: · |$)')
_GYOK_V_RX = re.compile(r'^\*\*(?P<szo>[^*]+)\*\* · .*?gyök \(√\): (?P<gyok>.+?)(?: · |$)')


def _oshl_bdb(sorok, szoveg):
    bdb_sajat = {}
    for sor in sorok:
        m = _GYOK_V_RX.match(sor)
        if m:
            bdb_sajat.setdefault(m.group('szo').strip(), m.group('gyok').strip())
    ki = []
    for i, sor in enumerate(sorok):
        m = _BDB_GYOK_RX.match(sor)
        if m is None:
            continue
        sajat = bdb_sajat.get(m.group('szo').strip())
        if sajat is None:
            continue
        allitott = m.group('gyok').strip()
        vazak = [_heber_vaz(t) for t in _HEBER_RX.findall(sajat)]
        vazak = [v for v in vazak if v]
        if vazak:
            r = _heber_vaz(allitott)
            tehat_eltero = r not in vazak   # az üres váz („ismeretlen” stb.) is eltér a BDB héber gyökétől
        else:
            tehat_eltero = _egysor(allitott) != _egysor(sajat)
        if tehat_eltero:
            ki.append(('OSHL-BDB', i + 1, _egysor('A BDB szerint a gyöke: %s | a BDB-szócikk: gyök (√): %s' % (allitott, sajat))))
    return ki


# --- LXX-TOCSALAD --------------------------------------------------------------------------------------------------

_LXX_MONDAT_RX = re.compile(r'Septuaginta: a vizsgált verseken kívüli (?P<nn>\d[%s]*?) versből (?P<x>\d[%s]*?) versben '
                            r'\((?P<p>\d+)%%\) is ez a szó áll' % (_SZAMKAR, _SZAMKAR))
_TARS_SOR_RX = re.compile(r'^\*\*(?P<h>[^*]+)\*\*(?:<sup[^>]*>[^<]*</sup>)?: a Septuaginta [\d \u00a0\u202f]+ versében szerepel')
_TARS_LISTA_RX = re.compile(r'A legerősebben társuló szavak: (?P<l>.*)$')
_TARS_TAG_RX = re.compile(r'(?P<g>[%s]+)(?:\s*\([^)]*\))?\s*:\s*(?P<n>\d[%s]*?)\s*vers' % (_GOROG, _SZAMKAR))


def _tars_szamok(sorok):
    """{héber szó: {normalizált görög lemma: versszám}} a 4.6 „A legerősebben társuló szavak” soraiból."""
    ki = {}
    for sor in sorok:
        m = _TARS_SOR_RX.match(sor)
        if m is None:
            continue
        szoveg = re.sub(r'<sup[^>]*>.*?</sup>', '', sor)
        szoveg = re.sub(r'\(\[[^\]]*\]\([^)]*\)\)', '', szoveg)
        lista = _TARS_LISTA_RX.search(szoveg)
        if lista is None:
            continue
        d = ki.setdefault(m.group('h').strip(), {})
        for t in _TARS_TAG_RX.finditer(lista.group('l')):
            d.setdefault(_gorog_norm(t.group('g')), _szam(t.group('n')))
    return ki


def _lxx_tocsalad(sorok, szoveg):
    tars = None
    ki = []
    for i, sor in enumerate(sorok):
        if 'is ez a szó áll' not in sor or not sor.lstrip().startswith('|'):
            continue
        m = _LXX_MONDAT_RX.search(sor)
        if m is None:
            continue
        cellak = [c.strip() for c in sor.strip().strip('|').split('|')]
        if len(cellak) < 5:
            continue
        heber = cellak[0].split(' — ')[0].split('<br>')[0].strip()
        lemmak = _GOROG_RX.findall(re.split(r'\d+/\d+', cellak[3])[0])
        lemmak = [w for w in lemmak]
        if len(lemmak) != 1:
            continue
        if tars is None:
            tars = _tars_szamok(sorok)
        x = tars.get(heber, {}).get(_gorog_norm(lemmak[0]))
        mm = _szam(m.group('x'))
        if x is not None and mm is not None and mm > x:
            ki.append(('LXX-TOCSALAD', i + 1, _egysor('%s: %s | a 4.6 pont szerint %s: %d vers' % (heber, m.group(0), lemmak[0], x))))
    return ki


# --- LXX-TOKEN -----------------------------------------------------------------------------------------------------

_LXX_FEJ_RX = re.compile(r'^\|\s*Igehely \(Károli\)\s*\|\s*Septuaginta-igehely\s*\|\s*Héber kulcsszó\s*\|')
_IGEHELY_SOR_RX = re.compile(r'^\|\s*\[(?P<v>[^\]]+)\]\(#ige-[^)]*\)\s*\|(?P<c>[^|]*)\|')
_TOKEN_ATIRASSAL_RX = re.compile(r'([%s]+)[\s\u200e\u200f]*\(' % _HEBER)


_ELOTAG = 'והבכלמ'                  # névelő, kötőszó, elöljárók (a ש, a tökéletlen ige előtagjai és mások nem)
_IMPERFEKT = 'יתאנ'                 # a tökéletlen igeragozás előtagja: csak a rövidebb, előtag nélküli társsal egyezve
_VEGZODES = ('תי', 'תם', 'נו', 'ים', 'ות', 'ין', 'ה', 'ת', 'ך', 'ו', 'ם')   # a nyers váz végbetűivel (ם, ך, ן végleges)


def _vaz_nyers(s):
    """A héber szöveg mássalhangzó-váza a végleges betűk megtartásával (az אדם ≠ אדמה megkülönböztetéséhez)."""
    d = unicodedata.normalize('NFD', s)
    return ''.join(c for c in d if '\u05d0' <= c <= '\u05ea')


def _torzsek(vaz, max_elotag=3):
    """A nyers váz lehetséges törzsei: legfeljebb `max_elotag` névelő/elöljáró-betű lehántva, utána legfeljebb egy gyakori
    végződés (ה, ת, תי, תם, נו, ך, ו, ים, ות, ין, ם) lehántva; minden törzs legalább 3 betű. A törzsből a ו/י
    magánhangzó-betű nélküli alak is törzs (ארור ~ ארר)."""
    ki = set()
    for k in range(0, max_elotag + 1):
        if k and vaz[k - 1] not in _ELOTAG:
            break
        t = vaz[k:]
        if len(t) < 3:
            break
        alakok = {t}
        for v in _VEGZODES:
            if t.endswith(v) and len(t) - len(v) >= 3:
                alakok.add(t[:-len(v)])
                break
        for a in alakok:
            ki.add(a)
            kemeny = a[0] + a[1:].replace('ו', '').replace('י', '')
            if len(kemeny) >= 3:
                ki.add(kemeny)
    return ki


def _azonos_gyok(a, b):
    """Ugyanannak a gyöknek két tokenje (nyers vázak): a törzseik egyeznek, vagy az egyik (hosszabb) token tökéletlen
    előtagját (י ת א נ; legalább 4 betű marad az előtag után is: 1+3) lehántva a másik, EGYÉB ELŐTAG NÉLKÜLI rövidebb token
    törzsével egyezik (קרא ~ יקרא, קרא ~ ויקרא). Más gyökű szó nem egyezik (אדם ~ האדמה: a ם végleges, az אדמ nem az;
    השמים ~ מים: a ש nem előtag)."""
    if _torzsek(a) & _torzsek(b):
        return True
    for x, y in ((a, b), (b, a)):
        if len(y) >= len(x):
            continue
        for k in range(0, 3):
            if k and x[k - 1] not in _ELOTAG:
                break
            xk = x[k:]
            if len(xk) >= 4 and xk[0] in _IMPERFEKT and _torzsek(xk[1:], 0) & _torzsek(y, 0):
                return True
    return False


def _lxx_token(sorok, szoveg):
    igehely = {}
    for sor in sorok:
        m = _IGEHELY_SOR_RX.match(sor)
        if m:
            v = igehely.setdefault(m.group('v').strip(), set())
            for t in _TOKEN_ATIRASSAL_RX.findall(m.group('c')):
                if _vaz_nyers(t):
                    v.add(_vaz_nyers(t))
    ki = []
    benn = False
    for i, sor in enumerate(sorok):
        if _LXX_FEJ_RX.match(sor):
            benn = True
            continue
        if not benn:
            continue
        if not sor.lstrip().startswith('|'):
            benn = False
            continue
        cellak = [c.strip() for c in sor.strip().strip('|').split('|')]
        if len(cellak) < 5 or set(cellak[0]) <= set('-: '):
            continue
        tokenek = [_vaz_nyers(t) for t in _TOKEN_ATIRASSAL_RX.findall(cellak[2])]
        tokenek = [t for t in tokenek if t]
        formula = igehely.get(cellak[0])
        if not tokenek or not formula:
            continue
        if any(t in formula for t in tokenek):
            continue
        if any(_azonos_gyok(t, f) for t in tokenek for f in formula):   # ugyanaz a gyök, más token (nem más szó a versben)
            ki.append(('LXX-TOKEN', i + 1, _egysor('%s | Septuaginta-táblázat: %s | az igehely-táblában: %d másik token' % (cellak[0], cellak[2], len(formula)))))
    return ki


# --- NEV-DOMAIN ----------------------------------------------------------------------------------------------------

_NEV_REGI_RX = re.compile(r'logosz[ \-\u2010\u2011]?lexikon', re.I)
_NEV_CIMEK = ('Biblia-Lexikon', 'Bible Lexicon')
_NEV_HOSZT = 'biblialex.org'
_HOGYAN_HOSZTOK = (_NEV_HOSZT, 'doi.org')
_HOGYAN_ELEJE = '**Hogyan idézd.**'
_DOLT_RX = re.compile(r'(?<![*\w])\*(?![*\s])([^*]+?)(?<!\s)\*(?![*\w])')
_URL_RX = re.compile(r'https?://([^\s/\)\]<>"”,;|?#]+)', re.I)
_DOMAIN_RX = re.compile(r'(?<![\w.\-])((?:[^\W_](?:[\w\-]*[^\W_])?\.)+'
                        r'(?:hu|com|org|net|eu|info|io|app|dev|de|uk|me|co|bible|online|page|site|xyz))(?![\w\-])', re.I)


def _hoszt(h):
    return h.rsplit('@', 1)[-1].split(':', 1)[0].rstrip('.').lower()


def _nev_domain(sorok, szoveg):
    ki = []
    for i, sor in enumerate(sorok):
        helyek = []      # (kezdet, veg)
        helyek += [m.span() for m in _NEV_REGI_RX.finditer(sor)]
        for rx in (_URL_RX, _DOMAIN_RX):
            helyek += [m.span(1) for m in rx.finditer(sor)
                       if 'lex' in _hoszt(m.group(1)) and _hoszt(m.group(1)) != _NEV_HOSZT]
        if sor.lstrip().startswith(_HOGYAN_ELEJE):
            helyek += [m.span(1) for m in _DOLT_RX.finditer(sor) if m.group(1).strip() not in _NEV_CIMEK]
            helyek += [m.span(1) for m in _URL_RX.finditer(sor) if _hoszt(m.group(1)) not in _HOGYAN_HOSZTOK]
        if helyek:
            a, b = min(helyek)
            ki.append(('NEV-DOMAIN', i + 1, _egysor(sor[max(0, a - 60):b + 60])))
    return ki


# --- a nyilvános interfész -----------------------------------------------------------------------------------------

def talalatok(lap_id, szoveg):
    """(ok_id, sor_szam (1-tol), idezet) a lap teljes szövegére; tiszta függvény (nincs fájl, háló, DB)."""
    szoveg = unicodedata.normalize('NFC', szoveg).replace('\r\n', '\n')
    tiszta = _komment_nelkul(szoveg)
    sorok = tiszta.split('\n')
    ki = []
    for fn in (_ki_atlag, _eredet_szuro, _f_tart, _oshl_bdb, _lxx_tocsalad, _lxx_token, _nev_domain):
        ki.extend(fn(sorok, tiszta))
    ki.sort(key=lambda t: (t[1], OK_IDK.index(t[0])))
    return ki


# --- CLI -----------------------------------------------------------------------------------------------------------

def _lap_szoveg(mappa, lap):
    ut = os.path.join(mappa, 'lexikon', '%s_TUDOMANYOS.md' % lap)
    if not os.path.isfile(ut):
        return None
    with open(ut, encoding='utf-8') as f:
        return f.read()


def _vizsgalista(ut):
    with open(ut, encoding='utf-8') as f:
        sorok = [s.rstrip('\n') for s in f if s.strip() and not s.startswith('#')]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]


def main(argv=None):
    ap = argparse.ArgumentParser(description='KI16.1: a 7 generátor-ok lapszöveg-számlálója')
    ap.add_argument('--elonezet', required=True, help='a mappa, amelyben lexikon/<ID>_TUDOMANYOS.md van')
    ap.add_argument('--lap', nargs='*', help='a vizsgált lapok (alap: a négy lap, amely megvan)')
    ap.add_argument('--tsv', help='a találatok TSV-je: lap, sor, ok_id, idezet')
    ap.add_argument('--proba-ki15', help='a vizsgalista (ki15_leletek.tsv): a modul okainak minden sorára MEGTALÁLT / ÁLNEGATÍV')
    ap.add_argument('--ok', help='csak ennek az oknak a sorai és összege (az utolsó kiírt egész az ok összege a vizsgált lapokon); ismeretlen azonosítóra hibával (2) áll meg; a --proba-ki15-tel együtt tiltott (2)')
    a = ap.parse_args(argv)
    if a.ok is not None and a.proba_ki15:
        ap.error('az --ok és a --proba-ki15 együtt tiltott (a próba nem szűr az okra: a visszatérési kód minden okból számolódik)')
    if a.ok is not None and a.ok not in OK_IDK:
        print('HIBA: ismeretlen ok: %s (a modul okai: %s)' % (a.ok, ', '.join(OK_IDK)), file=sys.stderr)
        return 2
    lapok = a.lap or [l for l in LAPOK if _lap_szoveg(a.elonezet, l) is not None]
    if not lapok:
        print('HIBA: nincs lap a mappában: %s' % a.elonezet, file=sys.stderr)
        return 2
    mind, szamok = {}, {}
    for lap in lapok:
        szoveg = _lap_szoveg(a.elonezet, lap)
        if szoveg is None:
            print('HIBA: hiányzik a lap: %s' % lap, file=sys.stderr)
            return 2
        mind[lap] = talalatok(lap, szoveg)
        for ok in OK_IDK:
            szamok[(ok, lap)] = sum(1 for t in mind[lap] if t[0] == ok)
    for ok in ((a.ok,) if a.ok else OK_IDK):
        for lap in lapok:
            print('%s\t%s\t%d' % (ok, lap, szamok[(ok, lap)]))
    if a.ok:
        print('OSSZES\t%s\t%d' % (a.ok, sum(szamok[(a.ok, lap)] for lap in lapok)))
    else:
        print('OSSZES\t-\t%d' % sum(len(v) for v in mind.values()))
    if a.tsv:
        with open(a.tsv, 'w', encoding='utf-8', newline='') as f:
            f.write('lap\tsor\tok_id\tidezet\n')
            for lap in lapok:
                for ok, sor, idezet in mind[lap]:
                    f.write('\t'.join((lap, str(sor), ok, idezet.replace('\t', ' '))) + '\n')
    kod = 0
    if a.proba_ki15:
        print('--- proba-ki15 (ok_id, lap, lelet, sor_ki14, ítélet) ---')
        for r in _vizsgalista(a.proba_ki15):
            if r['ok_id'] not in OK_IDK:
                continue
            lap = r['lap']
            if lap not in mind:
                szoveg = _lap_szoveg(a.elonezet, lap)
                mind[lap] = talalatok(lap, szoveg) if szoveg is not None else None
            if mind[lap] is None:
                print('%s\t%s\t%s\t%s\tÁLNEGATÍV (a lap hiányzik)' % (r['ok_id'], lap, r['lelet'], r['sor_ki14']))
                kod = 1
                continue
            hely = {sor for ok, sor, _ in mind[lap] if ok == r['ok_id']}
            kell = [int(x) for x in re.split(r'\s*,\s*', r['sor_ki14'].strip())]
            itelet = 'MEGTALÁLT' if all(s in hely for s in kell) else 'ÁLNEGATÍV'
            if itelet != 'MEGTALÁLT':
                kod = 1
            print('%s\t%s\t%s\t%s\t%s' % (r['ok_id'], lap, r['lelet'], r['sor_ki14'], itelet))
    return kod


if __name__ == '__main__':
    sys.exit(main())
