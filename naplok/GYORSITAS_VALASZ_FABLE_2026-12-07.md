# Válasz: a lapgenerátor hibajavításának gyorsítása (2026-12-07)

*Modell: Fable 5.2 (claude-fable-5-2). Tanácsadói válasz, csak olvasás. Minden óraszám becslés (`manual`), nem mérés. Olvasott: a kérdés, az S2–S4 felmérés, `naplok/F270_jelentes.md` (idősorok), `eszkozok/push_elott.py` (fejléc), `adat/lapgen_sablonok.tsv` (fejléc, sorszám; origin/main).*

**Mért mellékadat:** a sablontábla a mainen 1106 soros (nem kb. 300), és 52 sor használja már a `{x|a}` névelő-módosítót. Az eszköz tehát megvan, csak nem kötelező.

## 1. A három lépés

**(1) Osztálykapu a sablontáblán, lapgenerálás nélkül (szintetikus kitöltés).**
Egy szkript minden sablonsort kitölt a paramétertípusból képzett próbaértékekkel: `szam` → 0, 1, 2, 5, 1000; `lista` → üres, egy-, többelemű; `lathato` → magán- és mássalhangzós kezdet, héber szó, link. A kimeneten a meglévő `SZAM_EGYEZTETES` és `NEVELO_SZAM` kapu fut. Mellé három statikus szabály:
- változó mező előtt rögzített „a/az” nem állhat, csak `{x|a}`;
- `strong` és azonosító típusú paraméter nyersen nem jelenhet meg, csak a típus megjelenítőjén át (szó + szám);
- oszlop-, tábla- és pontnév a mondatban nem szöveg, hanem hivatkozás (`{fej:kulcs}`, `{pont:kulcs}`), amelyet a generátor ugyanabból az állandóból old fel, mint a táblafejet, és hiányzó célnál megáll.

Ez a G1, G2, G4, G5 és a G3 hivatkozási felét fedi: 33 fajta a 62-ből.
- **Megtakarítás:** kb. 3–4 óra a 9–12-ből. Kiváltja kb. 30 fajtánkénti kapu megírását, és másodpercek alatt fut, a 2 perces próba helyett.
- **Ár:** 3–4 óra egyszer; a futó költség nulla.
- **Kockázat:** a kapu a három lapon túli helyeket is megtalálja (a `leltar_hiany` oszlop ezt előre jelzi), így a teendő nőhet. Védelem: ismert-bukás lista, amely csak fogyhat. A visszaesés kockázata csökken, mert a kapu minden jövőbeli lapot véd, nem csak a három próbalapot.

**(2) Egy mintaív az egész enyhébb körre, kód előtt.**
A G1, G2, G5, G9 kb. 35 sablonsorának régi és új mondata egy táblában, a szintetikus kitöltővel a három lap valós értékein megjelenítve. A szerkesztő egyszer dönt, nem körönként.
- **Megtakarítás:** 1,5–2,5 óra. Egy visszavont mondat a 3. körben kb. 1,2–1,5 órába került; három kör helyett kettő elég, ami kb. 0,5 óra fix részt spórol.
- **Ár:** 0,5–0,7 óra, és a szerkesztő kb. 20 perce.
- **Kockázat:** alacsony. Tanács a mondatokhoz: ahol lehet, számsemleges fogalmazás kell („{n} helyen”, mutató névmás és „mind” nélkül). Így nem kell változatot karbantartani, és kevesebb sor marad, ahol egyeztetés egyáltalán elromolhat.

**(3) Lapdiff-engedélylista a fajtánkénti kapu helyett, és a nehéz kapuk egyszer.**
Csak sablonszöveget érintő változásnál a három lap régi és új változatának diffje teljes bizonyíték. Minden megváltozott sornak egy megnevezett fajtához kell tartoznia; a váratlan sor hiba. Ez erősebb visszaesés-védelem, mint a fajtánkénti kapu, és megírni sem kell.
- **Megtakarítás:** körönként kb. 0,4–0,6 aktív óra, és kb. 1 óra átfutás.
- **Ár:** 1–1,5 óra a diff-eszközre.
- **Kockázat:** a diff csak a három lapot látja; a többit az (1) osztálykapuja fedi. A kettő együtt kell, külön egyik sem elég.

**Összesen:** az enyhébb kör 9–12 helyett kb. 6–8 óra. A 13 súlyos generátoros hely tartalmi hiba, ezeken a szerkezet nem segít: maradjanak gyökérenként, a mai menetben, kb. 3–4 óra.

## 2. Mi hagyható el vagy vonható össze

- **60 perces teljes kapu:** PR-enként egyszer, a végén, a független ellenőrrel és az integrátor nézésével párhuzamosan. Körönként és javítás után ne fusson újra, ha a javítás csak sablonszöveg.
- **18 perces tesztsor:** sablonszöveg-diffnél elég a `teszt_sablontabla.py`, az osztálykapu és a lapdiff. A teljes sor csak akkor kell, ha `.py` vagy paraméterlista változott. A `push_elott.py` érintettségi logikája ezt már tudja; a `LAP_KOD` mintát kell kettébontani (tábla-szöveg, illetve kód).
- **Fajtánkénti új kapu:** S1-nél marad. S2–S4-nél osztálykapu és lapdiff lép a helyére; saját kapu csak annak, amit egyik sem lát (G6, G11).
- **Jelentés:** a hibafajta-sorokat és a „kapu előtte/utána” táblát a lapdiff-eszköz írja ki; a gazda csak a mért leletet és a döntéseket írja. Ez kb. 0,2–0,3 óra körönként.
- **Független ellenőr:** marad, de a sablonszöveg-körben a lapdiffet és az engedélylistát kapja, nem a kódot. A kör így rövid, és a védelem ugyanaz.
- **Nem hagyható el:** a visszaesés-kapu, a 2 perces gyors próba és az integrátor lapnézése.

## 3. Van-e szerkezeti technika

Igen, három szinten.
- **Típusos paraméter és alaktani módosító a motorban** (ICU MessageFormat `plural`/`select` mintája): az egyeztetés a motor dolga, nem a mondat szövegéé. Ez nálatok félig megvan.
- **Kimerítő sablonpéldányosítás teszt gyanánt:** az (1) lépés. Kb. 300–1100 sorra 3–4 óra; ezt ajánlom.
- **Nyelvtani realizáló** (Grammatical Framework, SimpleNLG-típus): a mondat szerkezetből épül, az egyeztetés és a névelő kizárt hibaforrás. Magyarra kevés a kész elem, és minden sablonsort át kellene írni: kb. 25–40 óra, a jóváhagyott mondatok újbóli egyeztetésével. Nem ajánlom: a hibák többsége nem alaktani. A szám–mondat összhang és a rossz pontszám hivatkozási hiba, ezt a feloldott hivatkozás zárja ki; a belső kód kiszivárgását a típus megjelenítője.

A magyar névelőnél a szám kiejtése dönt (az 1, az 5, a 2, az 1000), héber szónál az átírás; a `{x|a}` ezt egy helyen tudhatja.

## Nem mért

A megtakarítások a felmérés és az F270 ütemadataiból számolt becslések. Az osztálykapu várható találatszámát a teljes táblán nem futtattam le; a hatókör emiatt nőhet.
