# F241-D20 — THAYER-FORRAS-OCR mintavételes megállapítás

**Dátum:** 2026-12-11  
**Hatókör:** a `THAYER-FORRAS-OCR` okcsoport 321 számlált adattábla-jelöltjéből fix seedű, 10 jelöltes minta, továbbá a négy mérő/próbalap saját Strong-listájával vett metszet.  
**Módszer:** a jelöltet a nyers `konkordancia/lexikonok_nyers/Thayer.lexicon` HTML-lel, a magyar fordítással, a hivatkozott bibliai alakkal és ahol elérhető, a Macula tanúval vetettem össze. A számláló találatát nem tekintettem önmagában hibabizonyítéknak.

## Eredmény

- A 321 jelöltből egyetlen jelölt érinti a négy mérőlap saját Strong-listáját: ISTENTISZT-001 / G1941 / Thayer 4. jelentés. HAMART, TEREMT és ANTROP metszete nulla.
- A G1941 sz4 angol forrásszakaszában és a magyar fordításban ugyanaz a `שֵׁם נִקְרָא` töredék áll. A számláló `fordított` jelzése önmagában nem bizonyít eltérést vagy generátorhibát. A lapútvonalon ez a minta nem igazol javítandó hibát.
- G2288 sz3 nyers idézete `יוּמָת מות`, miközben az idézett 2Móz 21:17 sorrendje `מוֹת יוּמָת`; a Macula sorrendje is `מות` majd `יומת`. Ez erős, forrásszintű sorrendhiba-gyanú. A minta nem bizonyítja, hogy az ok OCR, nem pedig az átvett digitális forrás vagy RTL-kezelés.
- G3326 sz11 nyers idézete `פ עִם גִּלְחַם`; a hivatkozott 1Sám 17:33 és 1Kir 12:24 Macula-alakjai ettől eltérnek (`הִלָּחֵם ... עִמּוֹ`; `תִּלָּחֲמוּ עִם`). Ez valószínű forrásszintű hiba, de a helyes helyreállítás és az OCR-eredet nem bizonyított.
- A többi vizsgált jelölt között volt Macula-lefedettségi álpozitív, Septuaginta-egyenérték, etimológiai pár, rokonalak vagy nem héber idézeti alak. A minta alkalmas hibamechanizmusok és követendő esetek megtalálására, de 10/321 nem reprezentatív hibaarány-becslés.

## Következtetés és teendő

A `THAYER-FORRAS-OCR` 321-es számlálója jelöltmennyiség, nem igazolt hibaszám. A 10-es mintából két további, valószínű forráshibát találtunk, amelyek nem érintik a négy vizsgált lap scope-ját; a lapokon látható G1941 jelölés nem igazolódott hibának. Ez a lelet nem támaszt alá Thayer-szeletelő- vagy lapgenerátor-javítást. G2288 és G3326 forrásszövegének szerkesztői/forrásalapú tisztázása külön adatjavítási döntés lenne, ezért ebben a körben nem módosítottam sem a forrást, sem a fordítást, sem a generátort vagy kiadott lapot.

**Bizonyíték korlátja:** 10/321 fix seedű minta, célzott G1941-ellenőrzéssel; a teljes 321-es lista nincs egyenként auditálva. Az OCR-eredet egyik pozitív gyanúnál sincs bizonyítva.

*Proveniencia: scope=THAYER-FORRAS-OCR 10/321 jelölt + a négy mérőmotívum saját Strong-listája | forrás=eszkozok/folt_szamlalo.py; konkordancia/lexikonok_nyers/Thayer.lexicon; adat/szotar_hu_javitas.tsv; konkordancia/Thayer_teljes.tsv; Macula hivatkozott tokenek | seed=20261211 | ts=2026-12-11.*
