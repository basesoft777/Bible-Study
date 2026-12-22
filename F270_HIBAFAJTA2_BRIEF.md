---
feladat: 270
cim: A hibafajtánkénti javítás második köre: a 4. szakasz számokat felmondó mondatai, részmérés-ponttal (241 Z20, 2. kör)
kod: HIBAFAJTA2
tipus: feladat
allapot: lezarva
ag: claude/f270-hibafajta2
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
alap: b9aca513
merce_vakfolt: a kapu és a lap újraolvasása csak a javított hibafajtákat méri; hogy a javított mondat más motívum lapján vagy más értékosztályban új hibát szül-e, azt a kapuk más motívumokon csak jelzik, az olvasó nem látja; a részmérés-pont után a maradék 14 fajta addig változatlan hibás marad a lapon, amíg az integrátor a folytatásról nem dönt
szerkeszto_szava: „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” / „Mehet a Z20 a gazdának” (2026-12-06, chat az integrátoron át)
ad: a 4. szakasz számokat felmondó mondatainak 27 súlyos (S1) helye közül az első szakasz 7 hibafajtájának 13 helye eltűnik a három lapról, mindegyik a kész lapot néző saját kapujával; a lapon a Siralmak „JSir” alakban jelenik meg; a jelentés a megállási ponthoz (Z21) kész mérést ad arról, hogy a maradék 14 fajtához a mondatfajtánkénti javítás vagy a táblára cserélés (Z22) a rövidebb út
kovetkezo: "lezárva"
olvas: [naplok/F267_jelentes.md, naplok/F267_hibafajtak.tsv, naplok/F267_olvasoi_talalatok.tsv, naplok/F269_jelentes.md, naplok/F241_IRANYITAS.md, eszkozok/lapgen/TERKEP.md, adat/lapgen_sablonok.tsv, eszkozok/lapgen/hibafajta.py, konkordancia/Konyv_normalizalo_tabla.tsv, eszkozok/szotari_glossza.py, adat/visszaeses_elfogadas.tsv]
ir: [eszkozok/lapgen/, adat/lapgen_sablonok.tsv, eszkozok/lapgen/tesztek/, eszkozok/lapgen/TERKEP.md, adat/visszaeses_elfogadas.tsv, konkordancia/Konyv_normalizalo_tabla.tsv]
fugg: [269]
nem_fugg: [291, 292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1076 (bbb78f910) beolvadt; naplok/F270_jelentes.md: a 13 S1-hely javult. A lap szerkesztői nézése az összevont C5-be (241 KI20) tartozik. A brief és a FELADATOK.md állapotmezője elavult."
---

# A hibafajtánkénti javítás második köre (241 Z20, 2. kör)

*FELADATOK #270 · Modell: opus · v1 · 2026.12.06 · a #241 szál Z20 lépése, 2. kör (`naplok/F241_IRANYITAS.md` D3 2.; `adat/terv_lepesek.tsv`) · alap: DT1053, DT1063, DT1064, DT1065 · gép: VPS (`MUNKAMENET.md` „Az integrátor munkarendje”, „Két gép”) · a terv és az ellenőrzés opus (a gazda), a kódot a `vegrehajto-sonnet` írja, mint az F269-ben (a modultérkép „Munkamegosztás” bekezdése) · minta: `F269_HIBAFAJTA1_BRIEF.md`, `naplok/F269_jelentes.md` (#1058) · **becslés:** fix kb. 1 session-óra (két generálás, jelentés, ⛔ kérdés) + fajtánként kb. 15–20 perc; az 1. szakasz (7 fajta) kb. 3 session-óra, a teljes kör felső becslése kb. 6–8 session-óra (az 1. kör 1,6 órája nem fajtánként arányos: benne vannak a fix költségek és egy fölösleges teljes lapgen-tesztsor; az integrátor javítása, 2026-12-06)*

## 1. Cél

A Z19 alapmérése (`naplok/F267_hibafajtak.tsv`) szerint a 4. szakasz számokat felmondó mondataiban (`forras` = `s4.*`) 49 hibafajta 69 helye áll, ebből **27 súlyos (S1) hely 21 fajtában** (a tábla újraszámolva, 2026-12-06; egyezik a D3 számával). A kör a 21 S1-fajtát veszi hatókörbe, de egy **⛔ részmérés-ponttal**: az első szakasz (7 fajta) után a gazda megáll, és a megállási pont (Z21) mérését adja. Ebből dönti el az integrátor, hogy a maradék 14 fajta mondatfajtánként javul, vagy a számokat felmondó mondatok táblára, illetve rövid címkére cserélődnek (Z22).

A kör három kis tétele is ide tartozik, mind az első szakaszban:

- az F241-K6 („Sir” → „JSir” a lapon);
- az F241-K5 (a 4 elavult elfogadási sor);
- az F241-K4 (a H8034 „folyóé” mérése).

## 2. Hatókör

**Benne van — 1. szakasz (a részmérés-pontig):**
- A súlyosság és a helyek száma szerint az első 7 S1-fajta. Az 1 helyes fajták közül azok kerültek be, amelyek forráskulcsa egy már kiválasztott fajtáéval közös. A 7 fajta 13 helyet ad:

  | fajta | hely | forráskulcs |
  |---|---|---|
  | HF07 | 3 | `s4.p2.helyein.nem_idezi` |
  | HF11 | 2 | `s4.p14.hamis.cim` |
  | HF12 | 2 | `s4.p2.helyein.csoport` |
  | HF13 | 2 | `s4.p6.szo` |
  | HF14 | 2 | `s4.p6.szo.nincs_par` |
  | HF32 | 1 | `s4.p6.szo` |
  | HF33 | 1 | `s4.p6.szo.nincs_par` |

  Ha a javítás egy közös forráskulcson további helyet is megszüntet, a mérésben az is számít, de nem célja a szakasznak. Ilyen lehet egy S1-hely (pl. HF34) vagy egy enyhébb, azonos kulcsú hely (pl. HF60, HF91).
- **F241-K6:** a „Sir” → „JSir” fordítás a lapgen bemeneti rétegében, a könyvtáblán (`konkordancia/Konyv_normalizalo_tabla.tsv`) át, kódbeli álnév nélkül (GK-17). Az adat (`jeloltek.tsv`, F123-listák, Károli) nem változik.
  - A táblához csak akkor nyúlsz, ha a fordítás új bejegyzést kér (pl. a „Forrás-alakok” oszlopban). Előtte megméred a tábla minden fogyasztóját (a BDB-eszközök is olvassák, és máshol a „Sir” Sirák lehet).
  - Ha a táblaváltozás más fogyasztót érint, az ⛔: kérdés az integrátornak.
  - A `claude/f269-sir-jsir` ág (1ff0918f, a kérdés-commit, `naplok/F269_kerdes.md`) beolvad ennek a körnek az ágába.
- **F241-K5:** a 4 elavult sor törlése az `adat/visszaeses_elfogadas.tsv`-ből (TEREMT ANGOL_SOR, HAMART ANGOL_SOR és VISSZHANG, ISTENTISZT ANGOL_SOR). Külön commitban megy, a visszaesés-kapuval előtte és utána mindhárom lapon; a jelentésbe a kimenet első sora kerül.
- **F241-K4:** a H8034 „folyóé” mintájának mérése a 4.2-es kártyán a három lapon. A mérés tárgya: hány helyen ad a BDB-glossza első tagmondata példaleírást, és ugyanez a hiba áll-e az olvasó szókártyáján is.
  - A jelentés hibafajtaként sorolja, saját sorral a `naplok/F267_hibafajtak.tsv` mintájára.
  - A javítás csak akkor kerül ebbe a körbe, ha a mérés kicsi, és a közös `eszkozok/szotari_glossza.py`-t nem érinti. Különben javaslat a következő körre.
- Minden javított hibafajtához egy kész lapot néző kapu kell (`eszkozok/lapgen/hibafajta.py`), egy ismerten rossz és egy ismerten helyes tesztesettel (Z20d). A kapu a Tartalomjegyzékre, a Jelmagyarázatra és a Kolofonra is fut.
- A mondatminták egy-, több- és nullaelemes változata, ahol a javított sablonnak számos paramétere van (DT1064 (3)).

**Benne van — 2. szakasz (csak az integrátor döntése után, a döntés szerinti úton):**
- A maradék 14 S1-fajta (HF26–HF31, HF34–HF41), vagy azok táblára cserélése a Z22 szerint, ha az integrátor (a szerkesztő elé vitt ajánlással) így dönt.

**Nincs benne.**
- Az `s4.*` enyhébb (S2–S4) fajtái célként: 28 fajta, 42 hely. Csak akkor tűnnek el, ha a fenti javítás mellékesen fedi őket.
- A kézi próza S1-helyei (D3 3., a próza gazdájánál).
- A zajos kapuk szűkítése (Z20e, D3 4.).
- A BDB-hivatkozás rossz könyvre oldása (N280).
- Bármilyen adatcsere a „Sir” ügyben (F241-K6).

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés (a gazda: opus; az alágens: sonnet, saját ellenőrzéssel). Indításkor és minden lépéshatáron a gazda az `origin/main`-ből olvassa a `naplok/F241_IRANYITAS.md`-t, és az aktuális állapotát hajtja végre. A `claude/f269-sir-jsir` ág beolvasztása a kör ágába.
2. Alapvonal: gyors próba a main lapján, a gép sorában (`lapgen_gyors_proba.py`, a kapuk a három lapon), és a visszaesés-kapu a három lapra (a K5 „előtte” mérése).
3. **K5** külön commitban: a 4 sor törlése, utána a visszaesés-kapu a három lapon.
4. **K4** mérés: a „folyóé” minta helyeinek száma a három lapon és az olvasó szókártyáján, a hibafajta sorolása. Javítás csak a 2. szakasz „Benne van” feltétele szerint.
5. Hibafajtánként, az 1. szakasz 7 fajtáján és a **K6**-on:
   - a forráskulcs és az ok megkeresése a modultérképből és a nyomból (a gazda);
   - terv (a gazda) → kód (`vegrehajto-sonnet`) → kapu a tesztjével;
   - fajtánként feljegyezve: a kezdés és a befejezés ideje, az újragenerálások száma, és hogy a fajta közös gyökérre megy-e vissza egy másikkal.
6. Gyors próba a javított lapon, a gép sorában:
   - a javított fajták kapuja 0 találatot ad;
   - az `IGEHELY_KONYV` a HAMART-001-en 3 → 0;
   - a Sir 3:47 és a Sir 2:8 Károli-szövege megvan a lapon;
   - a többi kapu találata nem nő.
7. ⛔ **Részmérés-pont (Z21-mérés).** A gazda megáll, és a jelentésben a Z21-hez kész alakban adja:
   - a fajtánkénti árat (session-óra, újragenerálás);
   - a közös gyökeret a fajták közt (ha a számot felmondó mondatok egy közös sablon- vagy számítási okra mennek vissza, az a többi fajta árát csökkenti);
   - a visszatérő hibafajtát (régi fajta új helyen, vagy javítás után újra);
   - becslést a maradék 14 fajtára mindkét úton: mondatfajtánként, illetve táblára cserélve (Z22).

   A kérdés a `naplok/F241_IRANYITAS.md` „Kérdés a gazdától” útján megy: `naplok/F270_kerdes.md` az ágon, pusholva, `F241-K<n>` azonosítóval és `var` állapottal; első mondata a köre záró üzenetének első mondata (VPS: `CSAPDAK.md` „Üzenet a VPS-ről”). A folytatásról az integrátor dönt; a táblára cserélés irányt érint, ezért a szerkesztő elé megy ajánlással. Addig a gazda nem lép tovább.
8. ⛔ **A javított lapszöveg jóváhagyása:** a javított sablonsor lapon látható új mondatát (helyenként egy-egy példával, a régivel szemben) az integrátor hagyja jóvá (a szerkesztő, 2026-11-30: „a jóváhagyottból jött hiba : te hagyod jóvá!”). Ugyanabba a kérdésfájlba kerül, ugyanazon az úton, mint a 7. lépés.
9. A 2. szakasz csak az integrátor válasza után, a válasz szerinti úton indul. Szakaszonként ugyanaz a menet (5–6., a lapszöveg jóváhagyása 8. szerint).
10. Zárás:
    - visszaesés-kapu a három lapra;
    - lapgen-tesztsor a gép sorában, kizárólagosan, csak a PR előtt egyszer;
    - csak dokumentumot érintő commit (jelentés, kérdésfájl, brief-fejléc) után teljes kapu nem fut. Ha a részleges kapu ismeretlen útvonalat jelez, és ezért teljes kaput indítana, a gazda nem futtatja le, hanem a jelentésben megnevezi az útvonalat. A kapu hibája külön tétel, nem e kör munkája (az 1. körben egy ilyen fölösleges teljes tesztsor futott);
    - CI, PR.

    Ha az integrátor a 7. lépésnél a kör lezárását kéri, a zárás az 1. szakasszal történik, és a 2. szakasz új briefbe kerül.

    **Könnyített zárás** (DT1064 (1)), a jelentésben rögzítve:
    - független ellenőr nem fut, mert a lapok nem kiadhatók;
    - ellenőrzés nélkül marad a kód független átnézése és a javított lap friss szemmel való olvasása;
    - helyette mér: a gazda soronkénti diff- és lapösszevetése a main lapjához, a kész lapot néző kapuk, a visszaesés-kapu és az integrátor lapnézése a PR-on; a záró teljes lapolvasás a Z23-ban jön, külön sessionnel.

## 4. Elfogadási feltételek

- Az 1. szakasz 7 fajtájának 13 helye közül egy sem maradt a három lapon (a Z19 helylistáján és a kapuval mérve, számmal). A 2. szakasz után a döntés szerinti fajták helyei ugyanígy.
- Az `IGEHELY_KONYV` kapu a HAMART-001-en 0 (a main lapján 3). A Sir 3:47 és a Sir 2:8 Károli-szövege megvan. Az adatfájlok (`jeloltek.tsv`, F123-listák, Károli) bájtra változatlanok.
- Az `adat/visszaeses_elfogadas.tsv` 4 sora törölve, külön commitban. A visszaesés-kapu előtte és utána mindhárom lapon fut, a kimenet első sora a jelentésben.
- A K4-mérés száma és a sorolás a jelentésben, egy sorban azzal, hogy a szókártyát érinti-e.
- Az új kapuk a mai main lapján bukanak a Z19 helyein, és a javított lapon átmennek. A tesztjükben ismert rossz és ismert jó példa áll.
- A többi kapu találatszáma nem nő. A visszaesés-kapuban nincs indokolatlan romlás, a lapgen-tesztsorban nincs új bukás, és a CI zöld a pusholt fejen.
- **A jelentés első sora a mért lelet:** hány S1-hely tűnt el, és a kör ára a becsléshez képest (1. szakasz kb. 3 session-óra; a fix és a fajtánkénti rész külön). Benne van a Z21-mérés kész alakban (3. lépés 7.), és a könnyített zárás rögzítése.
- Ha a táblából számolt hely- vagy fajtaszám eltér a briefben állótól (27 S1-hely, 21 fajta; az 1. szakasz 13 hely, 7 fajta), a jelentés a tábla számát írja, és az eltérést jelzi.

## 5. Döntésnapló

- 2026-12-06, az integrátor (local_11b27ef9), a brief írásakor: „a brief mind a 21 S1-fajtát a kör hatókörébe veszi, de ⛔ részmérés-ponttal”; az első kb. 7 fajta után megállás a Z21-méréssel; a K6, a K5 és a K4-mérés az első szakaszba; a folytatásról az integrátor dönt, a táblára cserélés a szerkesztő elé megy ajánlással. Ok: a teljes kör első becslése (kb. 19 session-óra) egymagában elérte volna a Z21 kb. 20 session-órás megállási pontját (DT1065).
- 2026-12-06, az integrátor, becslésjavítás (a szerkesztő jelezte, hogy rosszul számolunk): „az 1. kör 1,6 órája nem fajtánként arányos”; „A ×1,7 sem a mért árra jön.” Az új becslés: fix kb. 1 óra + fajtánként kb. 15–20 perc, az 1. szakasz kb. 3, a teljes kör kb. 6–8 session-óra; a részmérés-pont ⛔ marad. Előírás: csak dokumentumot érintő commit után teljes kapu nem fut (3. lépés 10.).
- Az 1. szakasz fajtáinak kiválasztása (a 6. és 7. fajta a közös forráskulcs szerint): a brief írójáé, technikai (DT920).
- A technikai döntések (a javítás helye, a kapu mintája) a jelentésbe kerülnek (DT920). A mondatszöveg az integrátoré (3. lépés 8.), a folytatás iránya szintén (3. lépés 7.).
