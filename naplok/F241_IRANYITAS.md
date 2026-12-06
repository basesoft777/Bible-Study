# F241 — irányítás: a generátor gazdáinak szóló döntések és a gazdák nyitott kérdései

*A koordináció közös magja (DT-F241ko; a szerkesztő, 2026-12-06: „Igen, a közös mag”). Szabály: `MUNKAMENET.md` „Az integrátor munkarendje”, „Koordináció”. Ez a fájl váltja a repón kívüli döntésfájlt (`INTEGRATOR_DONTESEK_218c.md`) és annak VPS-re másolt példányát (`~/jegyzetek/`); a lezárt Z16-szakaszok nem kerültek át, a Z16 bent van (PR #1029, tervtábla 241 Z16 `kesz`).*

**Hogyan.** Az integrátor írja, kis, csak dokumentumot érintő PR-ral a main-re; a gazda ágára integrátori commit nem kerül. A gazda indításkor, minden lépéshatáron és commit előtt az `origin/main`-ből olvassa:

```
git fetch origin && git show origin/main:naplok/F241_IRANYITAS.md
```

és a fájl **aktuális állapotát** hajtja végre (a visszavont sort nem). A lépések sorrendje és állapota: `adat/terv_lepesek.tsv`, 241 Z17–Z24; a módszer: `IRANY.md` 1. pont, DT1053, DT-F241rv, DT-F241mp.

**Kérdés a gazdától.** Az ágára kerül (jelentés vagy átadó a `naplok/`-ban, pusholva), azonosítóval (`F241-K<n>`, a sorszám a lenti tábla következő száma) és `var` állapottal; első mondata a köre záró üzenetének első mondata. Az integrátor felveszi a lenti táblába, és ott válaszol (`valaszolt`, a válasszal és a szerkesztő szavával, ha van). A tartalmi kérdésre várva a gazda azon a ponton nem lép tovább (`MUNKAMENET.md` „A4 és B5”).

## Érvényes döntések a következő gazdának

*Jogalap mindegyiknél: a szerkesztő, 2026-11-30: „a jóváhagyottból jött hiba : te hagyod jóvá!”, ill. a sorban idézett szava.*

### D1 — a javítási módszer váltása a Z16 után (DT1053; átvéve 2026-12-05-ről)
- **A szerkesztő döntése, 2026-12-05:** „Igen, így” (a kérdés: „Áttérjünk az összevont módszerre a mostani javítókör után?”); a géphez: „ezek a vps-n mennek”. Források: `naplok/FABLE_VALASZ_JAVITASI_MODSZER_2026-12-05.md`, `naplok/KULSO_JAVITASI_MODSZER_2026-12-05/OSSZEVETES.md`; `IRANY.md` 1. pont.
- **A következő gazda (a VPS-en):** előbb brief (`/befogad`), utána: (A) a generátor minden kiírt mondat forrását (sablonkulcs, értékek, hely a végső szövegben) mellékfájlba jegyzi, a lapra nem kerül, a kimenet bájtra nem változik (visszaesés-kapu méri); leltár-szkript kulcs × értékosztály szerint (tervtábla Z17, Z18); (B) a kész lapot néző hibafajta-kapuk (mondatkezdő számjegy, névelő szám és rövidítés előtt, nagybetűs névelő mondat közben, Strong-szám a szó helyett, ismétlés), a Tartalomjegyzékre, Jelmagyarázatra, Kolofonra is, generálás nélkül is futtathatóan; a három lapon bukik, a többi küszöbös motívumon jelez. A és B egy újragenerálással. Az átolvasást (Z19) nem a gazda végzi.
- **Pontosítva 2026-12-06-án (DT-F241rv; a szerkesztő mindhárom pontra: „igen”):** a forrásnyommal együtt elkészül a gyors próba (a három lap egy menetben, kb. 1,5–2 perc), a teljes kör csak a végén; a javítás hibafajtánként: drága modell tervez és ellenőriz, olcsó modell írja a kódot; egy modell egyszer megírja a mondatminták egy-, több- és nullaelemes változatát; a jóváhagyás a lapon látott mondatra szól, változásig érvényes; „minden”, „csak” állítás csak a szám igazolásával. A táblára cserélés a megállási pontnál dől el (DT-F241mp; Z21, Z22).

### D2 — a (2) csomag tartalma az új módszer lépéseiben (átvéve 2026-12-05-ről)
- **A (2) csomag nem indul külön tételkörként;** a tartalma az új módszer lépéseibe kerül: a nyelvi kapu a hibafajtánkénti kapuk közé (D1 (B), Z20), a Strong-számos cellák és a táblák a hibafajtánkénti javításba. A szerkesztő „Igen, most” szava érvényes, a helye változik.
- **A teljes lapot néző nyelvi kapu** — a szerkesztő, 2026-12-05 (erre a javaslatra: a hibák csoportokban kerülnek elő, mert csak a kész lapon látjuk őket; egy, a teljes generált lapot néző nyelvi ellenőrzés egy futással megtalálná a hasonlókat): „Igen, most”. Kapu a három lap teljes generált szövegére (a szótári idézet, BDB/Thayer-szöveg kivétel): a/az névelő a szám és a könyvrövidítés előtt („az 1Móz”, „az 5.”), mondat közepén nagybetűs névelő („száma A 2”), mondatkezdő számjegy (a Z16-ban készült kapu kiterjesztése, ha még csak sablonszintű). A kapu a küszöböt elért többi motívumon is fusson, ha a lapjuk elkészül. Amit a kapu talál, az ugyanabban a lépésben javul; a pontos szöveg olvasói mondat. A csoportosítás (DT1062), a TSK-döntés és a Strong-számos cellák a hibafajtánkénti javításban. Utána az integrátor a lapon olvas át.

## Nyitott kérdések

| azonosító | dátum | kérdező (ág) | kérdés (röviden; a teljes szöveg az ágon) | állapot | válasz |
|---|---|---|---|---|---|
