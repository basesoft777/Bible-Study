# F241 — kapitányi átadó (2026-12-22, éjjel, j)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_80cb1342-74eb-4267-861e-1ed81d3cc97d kapitány. A csere a szerkesztő szavára: „Cserélj” (2026-12-22). Döntések: `naplok/F241_IRANYITAS.md` D56–D65. Az (i) átadó elavult; ez az irányadó.*

## Állás
`kesz` 9 a kiadás előtti taskokból (KI22.1, .2, .8, .9, .12, .13, .14, KI23.1, .10); a terv a D65-tel 31-ről 34-re nő. Ma este beolvadt még: #1378 (foltozás elleni kapu, KI16-K), #1419, #1422 (D62), #1425 (D63), #1429 (D64), #1430. Gyűjtőág: `claude/f241-egyadat-gyujto`, munkafa `D:/Claude/Bible-Study/f241-egyadat-gyujto` (a kapitányé); szabálya: `EJSZAKAI_KOZOS.md` 11. pont.

## Élő szálak
| Task | Session | Állás | Teendő |
|---|---|---|---|
| KI22.6 | local_459e7908-1e22-4755-bb16-8a5eb101c623 (VPS) | #1428, CI zöld, teljes kapu a sorban | KÉSZ → merge; `kesz` csak a D65-PR után (az írja át a mércéjét). SIETŐS: hat szál vár rá |
| KI22.3 | local_5b45d617-3f4f-4f7a-9302-bc0d54414fc0 (helyi) | a teljes kapuja 20:26 óta a helyi gépen | KÉSZ → merge, `kesz` |
| KI23.12 | local_1d2de155-2832-4e81-9dc6-480c454862d0 (helyi) | #1423, 1. PR (visszavonás): a teljes kapu és az Opus-kör a végső fejre a PR leírásába kell; 2. PR: a mért tanú | KÉSZ → merge a mainre; `kesz` a 2. PR-nál |
| KI23.13 | local_668e86be-45c5-418f-9770-493c083bf3cd (VPS) | #1427 draft, a gyűjtőágra; átépít: a 924 javítás csak a fő táblában él, a javítótáblába nem kerül | KÉSZ → a gyűjtőágba előbb a friss main, utána merge; `kesz` a main táblájában |
| KI22.11 | local_8418ffb1-fefd-485c-9617-0ef3103cab9e (VPS) | a KI22.2 kész, magától indul | KÉSZ → merge, `kesz` |
| KI23.2 | local_bc7f28c1-ffc3-410c-a8ae-b17b4e41f19e (VPS) | vár: KI22.6 | próbalánc: ha bukik, a többi lánc nem indul |
| KI22.17, KI22.18 | local_8da43104-5942-4ff5-ba42-066e6c03ee2f, local_e54da3f9-c93a-4bc4-877a-b5c7cbccaf2a (VPS) | várnak: KI22.6 | a KI22.18 a 20 soros próba és a mért ár után megáll, a kapitány dönt |
| KI23.14 | local_ab67edb9-be72-47d4-a8f8-6243dd35656e (VPS) | vár: KI22.6 | KÉSZ → merge, `kesz`; a THAYER-OCR jelenkénti pontosságát is méri (D65) |
| KI22.16 | local_82a82234-8110-405d-94dd-2bbef5e9ba17 (VPS) | vár: KI22.6, KI23.14 | – |
| KI23.9 | local_4f5f579f-e0b0-443a-9437-bf69fca7fe04 (VPS) | vár: KI23.2, KI23.12, KI23.13 | – |
| KI23.11 | local_bb2c6d89-7260-4914-9b81-71eb90664316 (VPS) | vár: KI22.3, KI23.2 | – |
| KI23.3 | local_4ec9a5ec-6ac1-4025-9858-c7628f315283 (VPS) | vár: KI23.9, KI23.11 | az LSJ-döntés előtte kell |
| Tervező | local_8bf486e4-ae15-4c91-8212-000af43e2a07 alágense | szabad | tervkérdés ide |

Végzett: KI22.2, KI22.9, KI23.10. A várakozó parancsok 12 óra után lejárnak (a régiek reggel 8 körül, a KI22.16–.18 fél 10 körül); a lejártat üzenettel kell újraindítani.

## Az író kapitány futó alágensei (az eredményt továbbítja)
- **D65 tábla-PR** (`claude/f241-d65-hatokor`): magától olvaszt be; addig más tábla-PR nem mehet.
- **Thayer-jelző** (J `thayer_jelzo/JELENTES.md`): letöltés és mérés; a beírás a KI23.4-ben, csak TAGNT-igazolással és 98%-os kontrollal; a gazdájának a `KI23_4_elozmeny.md`-be írandó.

## A szerkesztőre vár (reggel)
- A nyitva maradó Thayer-hiányok olvasói jele: „[…]” egyszeri magyarázattal (javaslat), jelöletlenül, vagy eltüntetve; a jelző mérése után, a megmaradt számmal.
- A szótárcikkek jelöletlen héber versszámai: 26 valódi, 238 kétértelmű; a lista a KI23.13 jelentésében.
- LSJ: 292 szócikk egyetlen tanúval (Perseus); a KI23.3 előtt.
- KU7 (a BDB páratlan zárójeleinek megjelenítése) lezárása; a szerkesztő 12-14-én: „Igen, javítsuk”; a Tervező a lezárást javasolja.
- #1399 régi ága: törlés. #1403: merge.

## Tartós tudnivalók
- **J** = `side-session-notes/local_088f545b-1e43-4322-992f-f3d5076f8c54`: `REGGELI_JELENTES_jegyzet.md` (minden döntéssel), `briefek/` (a VPS-en `~/.pardes/briefek/`); a gazdák indulásakor átadandó: `KI23_4_elozmeny.md`, `KI23_5_elozmeny.md`, `D62_szabaly.md`.
- A cikkírásban az adatmérés helye (a teljes scan után, a minősítés előtt) csak javaslat a KU22.1-nek („csak javaslatként”).
- **A foltozás elleni kapu él:** új javítósor és kivétel nem mehet be; aki kér ilyet, annak a javítás az adatba való.
- **Továbbított szerkesztői szó** az átiratban ellenőrizendő (`origin: human`), mielőtt írás múlik rajta.
- **A KI23.4 előtt:** a KI23.14 átsorolása érintette-e a KI23.10 tételeit.
- **Keret:** 95%-nál mentés és megállás. 21:35-kor heti 88%, 5 órás 68%.
- **VPS-figyelő:** `python eszkozok/vps_uzenet_or.py --var --perc 3` háttérben, minden jelzés után újra; ébresztő 45 percenként.
- **Indítás:** új sessiont az app csak a szerkesztő itteni üzenete utáni körben enged; ha az auto mód őre elutasít, a szerkesztőt kell kérdezni.
- **Merge előtt** a PR leírásában álljon a végső fejre az Opus-kör és a teljes kapu eredménye; a zöld CI nem elég.
- Takarítandó: `D:/Claude/Bible-Study/vakproba3` és `vakproba4`.
- A reggeli jelentés fél oldal, a jegyzetből. A szerkesztőnek közérthetően, példával írj; azonosító önmagában nem elég.
