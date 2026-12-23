# 241 KI23.11: a két vak olvasó és a beírás előtti Opus-ellenőr válaszai (kivonat az alágensek zárójelentéséből, 2026-12-23)

**Lelet: a négy külön tételnél (G0402, G2192, G0246, G2549) a három kéz ítélete egyezik; a 41 sorból az ellenőr 40-et engedett, a G4088-at nem.**

| Tétel | Vak olvasó A (`claude-sonnet-5-6`) | Vak olvasó B (`claude-sonnet-5-6`) | Opus-ellenőr (`claude-opus-5-6`) |
|---|---|---|---|
| G0402 עָלַע | hiba, javaslat עָלָה (4Móz 16:24) | hiba, javaslat עָלָה, egyértelmű | mehet; a régi alak egyetlen helye (Jób 39:33) φύρονται |
| G2192 עָמַד | hiba, javaslat עֻמָּה (Ez 10:19; 11:22; 48:13, 18, 21) | hiba, javaslat עֻמָּה, „de ez nem egyértelmű” (עִמָּד is szóba jött, ἔχω-tanú nélkül) | mehet, „kis maradék bizonytalansággal”; az עִמָּד kiesik |
| G0246–H0758 | „H0758I („Syria”) igazolt, gyenge alapon”; a G, H és J személynév | „egy alsor igazolt, H0758I („Syria”), egyetlen token alapján” | „a H0758G kizárható. A TBESH szerint a G Sém fia (1Móz 10:22)”; az egyetlen pár 2Kir 8:28, ez a H0758I |
| G2549–H7451 | nem eldönthető a C és az I között; „a melléknévi A, H és a B alsor tehát kizárható” | a רָעָה csoport igazolt, a C és I között nem eldönthető; „az A, H (melléknév) és B (hímnemű főnév) kiesik” | „nem H7451B”; a helyes alsor a H7451C (`fo=igen`), a C és az I között az alak nem dönt |

A gépi próba 12 megállított soránál az ellenőr minden közös verset elolvasott; az indokai szó szerint a `kezi_itelet.txt`-ben állnak. Az ellenőr vaksága a G0402-nél és a G2192-nél nem volt teljes (az új alakot és a „két vak olvasó: hiba” szöveget látta), a G2549-nél egy keresésben megjelent a `naplok/F241_IRANYITAS.md` 277. sora.

A szkript négy lelete (Strong nélküli LXX-szó, eltérő pontozás, saját tanúhely, beégetett forrásszöveg) javítva, teszt: `teszt_csere_keszit.py`.

scope=G0402, G2192, G0246–H0758, G2549–H7451 és 41 csere-sor | forras=a KI23.11 három alágensének zárójelentése | ts=2026-12-23
