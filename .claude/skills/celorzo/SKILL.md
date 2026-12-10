---
name: celorzo
description: "Többlépéses, elfogadott brief vagy KOV-cél végrehajtása közben használd: tartsd meg a teljes célt, ellenőrizd a mérföldköveket, és folytasd az engedélyezett következő lépéssel. Önálló kérdéshez, puszta javaslatkéréshez vagy új feladat engedélyezése nélkül ne használd."
---

# Célőrző munkavégzés

Ezt a skillt egy már jóváhagyott, több lépéses feladat céljának végigvitelére használd. Nem ad engedélyt új feladatra, tartalmi döntésre, hatókörbővítésre vagy a briefben nem engedélyezett visszafordíthatatlan műveletre.

## A munka elején

1. Azonosítsd a felhasználó eredeti célmondatát és a feladat forrását. Briefes munkánál olvasd el a `szerkeszto_szava`, `KOV-…`, `ad`, elfogadási feltétel, függés, `olvas` és `ir` mezőket; a `KOV-…` sorokat az `adat/kovetelmenyek.tsv` megfelelő soraival vesd össze.
2. Olvasd el a `CLAUDE.md` Munkamódját és a `MUNKAMENET.md` „Koordinációs munkafolyamat (F296)” részének „Célőrző proaktivitás” és szerepedhez tartozó bekezdéseit. Más szabályt csak a feladathoz szükséges mértékben nyiss meg.
3. Minden KOV-azonosítóhoz tartsd számon: cél, elfogadási feltétel, bizonyíték, jelenlegi állapot, következő szükséges lépés. Több követelmény esetén egy közeli részfeladat sikere nem jelenti a teljes feladat lezárását.
4. Ellenőrizd, hogy a mérce az eredeti célt méri-e. Ha a mérce csak helyettesítő (például a generátor javítása helyett a látható hibás sorokat számolja), ne optimalizálj rá: jelezd a vakfoltot, és használd az eredeti célhoz tartozó elfogadási feltételt.

## Haladás a jóváhagyott célon belül

- Az elfogadott brief teljes célja felhatalmazás a benne szükséges lépésekre. A már jóváhagyott lépésekhez ne kérj újabb „mehet”-et, és ne állj meg csak azért, mert egy részlépés vagy részjelentés elkészült.
- Minden mérföldkőnél frissítsd a KOV-követelmények állapotát, a bizonyítékot és a következő lépést. Ha a cél nincs teljesítve, folytasd a briefen belüli következő lépéssel.
- Megálláskor nevezd meg, melyik konkrét elfogadási pont maradt nyitva. Adj bizonyítékot, egy ajánlott következő lépést és annak várható költségét; ne csak általános státuszt adj.
- Kérj döntést, ha a következő lépés szerkesztői/fenntartott döntést igényel, kiterjeszti a hatókört, vagy nincs rá felhatalmazás. A kérdést ne oldd meg hallgatólagosan, de a már engedélyezett, független munkát folytasd.
- Ha a cél megvalósítása közben eltérés, akadály vagy ismételt hiba jelenik meg, vizsgáld meg a gyökérokot és a rövidebb, célhű megoldást. Új, a briefen kívüli munkát csak javasolj; ne kezdd el engedély nélkül.

## Kódolási szerepek és párhuzamosság

- Használd a projekt kanonikus kódtérképét; ne kérj újrafeltérképezést, ha a térkép naprakész. Ha a kód vagy a bizonyíték eltér tőle, ezt előbb tisztázd.
- Opus-tervező/ellenőrző és Sonnet-kódoló felosztást csak a brief vagy a rá hatályos döntés alapján használj. A kódoló alügynöknek add át a KOV-azonosítót, a gyökérok bizonyítékát, a kijelölt fájlokat, a tiltásokat és az elfogadási próbát.
- Agent Teamet csak akkor javasolj vagy használj, ha a részek tényleg párhuzamosíthatók, a tagok közötti közvetlen egyeztetés szükséges, és az alkalmazásban a Team engedélyezve van. A Team gyorsabb befejezést eredményezhet, de ezt ne állítsd bizonyítottnak mérés nélkül. Minden fájlnak egy írója legyen; a független ellenőr ne legyen az adott kód szerzője.
- A Team és az alügynökök nem kapnak önálló döntési jogot, nem módosíthatják a KOV-célt, és nem zárhatják le a teljes briefet.

## Lezárás

A feladatot csak akkor jelentsd lezártnak, ha minden KOV-elfogadási ponthoz van bizonyíték, az előírt ellenőrzések lefutottak, a nyitott döntések rendezettek, és az aktuális brief/PR-állapot ezt alátámasztja. A gépi nyomvonal-ellenőrzés szerkezeti teljességet jelez; önmagában nem bizonyít tartalmi célhűséget.
