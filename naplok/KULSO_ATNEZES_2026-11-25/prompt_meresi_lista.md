Magyarul dolgozz. Mérési listát készítesz. Egy lapgenerátor egy próbalapján (TEREMT-001, mellékelve a generált Markdown: `TEREMT-001_TUDOMANYOS.md`) 112 hibát találtak (mellékelve: tételazonosító, rövid leírás, mechanizmus; és egy korábbi forrásmérés, amely tételenként megmondja, melyik blokkszöveg és melyik sablonsor/mező a forrás). A generátort javítani fogják; utána a lapot újragenerálják, és tételenként meg kell állapítani, hogy a hiba megszűnt-e.

Feladat: mind a 112 tételre egy GÉPI ellenőrzés, ha lehet:
- `minta`: Python-regex (re.MULTILINE), amely a MELLÉKELT lapon a hibás szöveget/szerkezetet megtalálja; a hiba akkor szűnt meg, ha az új lapon nincs találat (vagy a darabszám kisebb). Legyen elég szűk, hogy ne találjon jó szöveget, és elég tág, hogy a hiba kis átfogalmazás után is fogható legyen (pl. a belső szó maga, nem az egész mondat).
- `vart_db_regi`: hány találatot ad a minta a mellékelt (régi) lapon — számold meg pontosan a mellékelt szövegen.
- Ha a hiba szerkezeti (ismétlés, ellentmondás két blokk között), adj két mintát `minta|||minta2` alakban, és írd le a feltételt (pl. „mindkettő találat = hiba”).
- Ha gépileg nem ellenőrizhető (tartalmi ítélet kell), `minta` = `KÉZI`, és egy mondat, mit kell kézzel nézni.

Kimenet: kizárólag TSV, fejléccel, minden tételre egy sor, a bemenet sorrendjében:
`tetel_azonosito	tipus(szoveg/szerkezet/kezi)	minta	vart_db_regi	feltetel_vagy_kezi_teendo`
A mezőkben tabulátor és sortörés nem lehet. Ne találj ki szöveget, amely a lapon nem áll.
