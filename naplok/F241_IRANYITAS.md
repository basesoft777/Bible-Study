# F241 — irányítás: a generátor gazdáinak szóló döntések és a gazdák nyitott kérdései

*A koordináció közös magja (DT1063; a szerkesztő, 2026-12-06: „Igen, a közös mag”). Szabály: `MUNKAMENET.md` „Az integrátor munkarendje”, „Koordináció”. Ez a fájl váltja a repón kívüli döntésfájlt (`INTEGRATOR_DONTESEK_218c.md`) és annak VPS-re másolt példányát (`~/jegyzetek/`); a lezárt Z16-szakaszok nem kerültek át, a Z16 bent van (PR #1029, tervtábla 241 Z16 `kesz`).*

**Hogyan.** Az integrátor írja, kis, csak dokumentumot érintő PR-ral a main-re; a gazda ágára integrátori commit nem kerül. A gazda indításkor, minden lépéshatáron és commit előtt az `origin/main`-ből olvassa:

```
git fetch origin && git show origin/main:naplok/F241_IRANYITAS.md
```

és a fájl **aktuális állapotát** hajtja végre (a visszavont sort nem). A lépések sorrendje és állapota: `adat/terv_lepesek.tsv`, 241 Z17–Z24; a módszer: `IRANY.md` 1. pont, DT1053, DT1064, DT1065.

**Kérdés a gazdától.** Az ágára kerül (jelentés vagy átadó a `naplok/`-ban, pusholva), azonosítóval (`F241-K<n>`, a sorszám a lenti tábla következő száma) és `var` állapottal; első mondata a köre záró üzenetének első mondata. Az integrátor felveszi a lenti táblába, és ott válaszol (`valaszolt`, a válasszal és a szerkesztő szavával, ha van). A tartalmi kérdésre várva a gazda azon a ponton nem lép tovább (`MUNKAMENET.md` „A4 és B5”).

## Érvényes döntések a következő gazdának

*Jogalap mindegyiknél: a szerkesztő, 2026-11-30: „a jóváhagyottból jött hiba : te hagyod jóvá!”, ill. a sorban idézett szava.*

### D1 — a javítási módszer váltása a Z16 után (DT1053; átvéve 2026-12-05-ről)
- **A szerkesztő döntése, 2026-12-05:** „Igen, így” (a kérdés: „Áttérjünk az összevont módszerre a mostani javítókör után?”); a géphez: „ezek a vps-n mennek”. Források: `naplok/FABLE_VALASZ_JAVITASI_MODSZER_2026-12-05.md`, `naplok/KULSO_JAVITASI_MODSZER_2026-12-05/OSSZEVETES.md`; `IRANY.md` 1. pont.
- **A következő gazda (a VPS-en):** előbb brief (`/befogad`), utána: (A) a generátor minden kiírt mondat forrását (sablonkulcs, értékek, hely a végső szövegben) mellékfájlba jegyzi, a lapra nem kerül, a kimenet bájtra nem változik (visszaesés-kapu méri); leltár-szkript kulcs × értékosztály szerint (tervtábla Z17, Z18); (B) a kész lapot néző hibafajta-kapuk (mondatkezdő számjegy, névelő szám és rövidítés előtt, nagybetűs névelő mondat közben, Strong-szám a szó helyett, ismétlés), a Tartalomjegyzékre, Jelmagyarázatra, Kolofonra is, generálás nélkül is futtathatóan; a három lapon bukik, a többi küszöbös motívumon jelez. A és B egy újragenerálással. Az átolvasást (Z19) nem a gazda végzi.
- **Pontosítva 2026-12-06-án (DT1064; a szerkesztő mindhárom pontra: „igen”):** a forrásnyommal együtt elkészül a gyors próba (a három lap egy menetben, kb. 1,5–2 perc), a teljes kör csak a végén; a javítás hibafajtánként: drága modell tervez és ellenőriz, olcsó modell írja a kódot; egy modell egyszer megírja a mondatminták egy-, több- és nullaelemes változatát; a jóváhagyás a lapon látott mondatra szól, változásig érvényes; „minden”, „csak” állítás csak a szám igazolásával. A táblára cserélés a megállási pontnál dől el (DT1065; Z21, Z22).

### D2 — a (2) csomag tartalma az új módszer lépéseiben (átvéve 2026-12-05-ről)
- **A (2) csomag nem indul külön tételkörként;** a tartalma az új módszer lépéseibe kerül: a nyelvi kapu a hibafajtánkénti kapuk közé (D1 (B), Z20), a Strong-számos cellák és a táblák a hibafajtánkénti javításba. A szerkesztő „Igen, most” szava érvényes, a helye változik.
- **A teljes lapot néző nyelvi kapu** — a szerkesztő, 2026-12-05 (erre a javaslatra: a hibák csoportokban kerülnek elő, mert csak a kész lapon látjuk őket; egy, a teljes generált lapot néző nyelvi ellenőrzés egy futással megtalálná a hasonlókat): „Igen, most”. Kapu a három lap teljes generált szövegére (a szótári idézet, BDB/Thayer-szöveg kivétel): a/az névelő a szám és a könyvrövidítés előtt („az 1Móz”, „az 5.”), mondat közepén nagybetűs névelő („száma A 2”), mondatkezdő számjegy (a Z16-ban készült kapu kiterjesztése, ha még csak sablonszintű). A kapu a küszöböt elért többi motívumon is fusson, ha a lapjuk elkészül. Amit a kapu talál, az ugyanabban a lépésben javul; a pontos szöveg olvasói mondat. A csoportosítás (DT1062), a TSK-döntés és a Strong-számos cellák a hibafajtánkénti javításban. Utána az integrátor a lapon olvas át.

### D3 — a Z20 sorrendje a Z19 után (az integrátor, 2026-12-06)
- **A szerkesztő szava, 2026-12-06:** „Mehet a Z20 a gazdának”. Bemenet: a Z19 alapmérése (`naplok/F267_jelentes.md`, `naplok/F267_hibafajtak.tsv`; #1047): 309 hibás hely 134 hibafajtában, ebből 86 súlyos (S1) hely 48 fajtában. A számok forrása a hibafajta-tábla `sulyossag`, `forras` és `osszes` oszlopa (az integrátor számolása, 2026-12-06).
- **A körök sorrendje** (egy kör = egy brief, egy PR, könnyített zárással, DT1064 (1); a gazda körönként az `origin/main`-ből olvassa ezt a szakaszt):
  1. **HF01 és a nem bibliai sorrendű igehelyek családja** (HF02, HF113, HF130): 13 + 14 hely, ebből 21 S1; mindkettő saját, a kész lapot néző kapuval. Brief: `F269_HIBAFAJTA1_BRIEF.md`.
  2. **A 4. szakasz számokat felmondó mondatai** (`s4.*`): 27 S1-hely 21 fajtában. Ez a kör adja a megállási pont (Z21) mérését arról, hogy a mondatfajtánkénti javítás vagy a táblára cserélés (Z22) a rövidebb út; a brief a 1. kör mért ára után készül.
  3. **A kézi próza S1-helyei** (`proza:*`; 23 hely 12 fajtában, ebből 3 hely külső ítéletből): nem a generátor útján javul, hanem a forrásrétegben, a próza gazdájánál (`CLAUDE.md` „Rétegek”); a gazda nem nyúl hozzá.
  4. **A zajos kapuk szűkítése** (Z20e): az ISMETLES 49 találatából 49, az ALLITAS_SZAM 42-ből 39 zaj a Z19-ben; addig a javító e két kapu találatát a lapon való ellenőrzés nélkül nem veszi hibának (F241-K1 válasza).
- **Nem a Z20-ban:** a BDB-hivatkozás rossz könyvre oldása (`idezet:B18`, 4 S1-hely) adathiba, a BDB-maradékkal javul (N280).
- **Kérdés a gazdától** e szakasz szerint és a fenti „Kérdés a gazdától” bekezdés útján (ágon fájl + a záró üzenet első mondata; VPS: `CSAPDAK.md` „Üzenet a VPS-ről”).

## Nyitott kérdések

| azonosító | dátum | kérdező (ág) | kérdés (röviden; a teljes szöveg az ágon) | állapot | válasz |
|---|---|---|---|---|---|
| F241-K1 | 2026-12-06 | a tervező gazda (`claude/f241-z17-mondatnyom`, #1035; `naplok/F266_jelentes.md` „Kérdés az integrátornak”) | A hibafajta-kapuk határa: (1) „minden”, „csak” szám nélkül az adatszakaszban találat, a Jelmagyarázatban és a Kolofonban nem; (2) az ismétlés-kapu a szótári idézetet nem méri, minden más idézetet igen; (3) a pontra végződő sorszám nem elemszám | valaszolt | Mindhárom jóváhagyva a mai alakban; a #1035 így ment be (a kapuk listát adnak, nincsenek bekötve). Az integrátor mintája a friss futásból (181 találat; fajtánként minden harmadik, legfeljebb 6): valódi a STRONG_SZO (65, egyetlen kézi prózamezőből: `proza:indoklas_kh`), a NEVELO_SZAM (7, egy sablonsorból: `kz.forrassorok.bevezeto`) és a SZAM_EGYEZTETES; vegyes az ISMETLES (a soronként ismételt jegyzet valódi, a blokkonként ismételt magyarázat súlyát a Z19 sorolja); zajos az ALLITAS_SZAM (6 mintából legfeljebb 1 adatállítás; a szám gyakran ugyanabban a táblasorban áll, vagy statikus magyarázat). Ezért: az ALLITAS_SZAM szűkítése a 241 Z20e sorában, a Z19 sorolása után; addig a javító a találatát nem veszi hibának a lapon való ellenőrzés nélkül. A mintából becsült valódi arány (kb. 100–110 a 181-ből) nem mérés; a mérés a Z19. |
