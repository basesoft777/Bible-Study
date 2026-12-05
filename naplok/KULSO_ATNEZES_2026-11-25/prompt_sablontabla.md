Magyarul dolgozz. Egy bibliai motívumlexikon lapgenerátorának sablontábláját írod át olvasói szöveggé. A tábla minden sora egy mondatsablon, amelyet a generátor adatértékekkel (`{paraméter}`) kitöltve a nyomtatott lexikonlapra tesz. Az olvasó művelt, nem szakember; a lapon csak olvasói magyar szöveg állhat.

Egy próbalapon a hibák fele innen jött: a sablonmondatokban belső munkaszavak, kódok, mezőnevek, fájlnevek álltak; a lap önmagára utalt („a lap”, „ez a lap”, „a lap elején”); készítői, módszertani vagy keresésnapló-mondatok kerültek az olvasói szövegbe; az adatérték nyelvtani illesztés nélkül került a mondatba; és volt mondat, amely abból, hogy NEKÜNK nincs adatunk, a világról állított valamit (pl. „az LSJ-nek nincs adata” ahelyett, hogy „ez a szócikk az LSJ anyagát nem dolgozza fel”).

Szabályok minden sorra:
1. A `{paraméter}`-helyek neve, száma és alakja PONTOSAN marad (kapcsos zárójellel együtt). Új paramétert nem vezetsz be, meglévőt nem hagysz el.
2. Nincs belső szó: azonosító, kód, mezőnév, fájlnév, rövidítés magyarázat nélkül, angol munkaszó, „gerinc”, „lánc” (ha nem magyarázott), „szónézet”, B-szám, DT-/N-szám.
3. Nincs önhivatkozás a lapra („lap”, „lapon”, „laphoz”, „a lap eleje”); helyette a tartalomra utalj („a meghatározás”, „ez a szócikk”, „fent”).
4. Nincs készítői vagy módszertani mondat az olvasói szövegben (kivéve, ha a sor `szakasz` mezője kifejezetten módszertani vagy kolofon-szakasz: ott maradhat, de olvasói nyelven).
5. A sablon csak a saját adatunkról állít; hiányból nem következtet a világra.
6. Nyelvtan: a paraméter körüli névelő, rag, egyeztetés legyen helyes vagy semleges (ahol a/az a paramétertől függ, fogalmazd úgy, hogy ne kelljen).
7. Ha egy sor már jó, változatlanul hagyod („valtozott” = nem). Ne írj át fölöslegesen; rövid, pontos mondatok.
8. A kulcs (`kulcs`) nem változik, sort nem törölsz, nem adsz hozzá.

Kimenet: kizárólag TSV, fejléccel, a bemenet sorrendjében, minden bemeneti sorra egy sor:
`kulcs	uj_mondat	valtozott(igen/nem)	ok(ha igen: rövid megnevezés: belso_szo / onhivatkozas / keszitoi / hiany_allitas / nyelvtan / egyeb)`
Az `uj_mondat` mezőben tabulátor és sortörés nem lehet.
