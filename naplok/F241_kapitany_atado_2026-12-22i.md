# F241 — kapitányi átadó (2026-12-22, éjjel, i)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_80cb1342-74eb-4267-861e-1ed81d3cc97d kapitány a 300 ezres küszöbnél. A csere a szerkesztő szavára indul. Döntések: `naplok/F241_IRANYITAS.md` D56–D63.*

## Állás
`kesz`: KI22.1, KI22.8, KI22.9 (a D63-PR jelöli), KI22.12, KI22.13, KI22.14, KI23.1. Ma este beolvadt: #1409, #1415, #1421, #1422 (D62). Gyűjtőág: `claude/f241-egyadat-gyujto`, munkafa `D:/Claude/Bible-Study/f241-egyadat-gyujto` (a kapitányé); szabálya: `EJSZAKAI_KOZOS.md` 11. pont.

## Élő szálak
| Task | Session | Állás | Teendő |
|---|---|---|---|
| KI22.2 | local_63252a8d-7f5d-4d40-a40e-e10bcf42bdfe (helyi) | #1412; 3 vak kör, hamis J nincs; a „(név; v.X:Y van d. H)” alak téves R-jét javítja, utána magától indítja a teljes kaput | az új fejen: `git -C D:/Claude/Bible-Study/vakproba4 checkout --detach <fej>`, majd J `vakproba_KAPITANYI/vakproba4/` mappában `python fut.py`; elvárt: a 4. csoportban nincs R; KÉSZ → merge, `kesz` |
| KI22.3 | local_5b45d617-3f4f-4f7a-9302-bc0d54414fc0 (helyi) | dolgozik, Workflow jóváhagyva | KÉSZ → merge, `kesz` |
| KI22.6 | local_459e7908-1e22-4755-bb16-8a5eb101c623 (VPS) | L11 pontossága 0,97; Opus-ellenőr, majd egy lapgenerálás és teljes kapu | KÉSZ → merge, `kesz` |
| KI23.10 | local_f68f7143-d8bc-400e-8428-d76955e5a0fc (VPS) | táblák kész (ab0c345e5): 10 csere, 231 nyitott; kapu és ellenőr fut | KÉSZ → merge a mainre, `kesz` |
| KI23.12 | local_1d2de155-2832-4e81-9dc6-480c454862d0 (helyi) | 1. PR a visszavonás, 2. a mért tanú; a Thayer-sor zárva, a BDB- és a Sefaria-sor nyitható, a 98% az írandó sorok fajtáján is | KÉSZ → merge a mainre; `kesz` a 2. PR-nál (a KI23.9 az 1.-re vár) |
| KI23.13 | local_668e86be-45c5-418f-9770-493c083bf3cd (VPS) | 924 sor beírása, Neh 7:68 nyitott | KÉSZ → merge a gyűjtőágra, `kesz` a main táblájában |
| KI22.11, KI23.2, KI23.9, KI23.11, KI23.3, KI23.14 | local_8418ffb1-fefd-485c-9617-0ef3103cab9e, local_bc7f28c1-ffc3-410c-a8ae-b17b4e41f19e, local_4f5f579f-e0b0-443a-9437-bf69fca7fe04, local_bb2c6d89-7260-4914-9b81-71eb90664316, local_4ec9a5ec-6ac1-4025-9858-c7628f315283, local_ab67edb9-be72-47d4-a8f8-6243dd35656e (mind VPS) | várnak a táblabeli függésre | a várakozó parancs reggel 8 körül lejár; lejártat üzenettel kell újraindítani |
| Tervező | local_8bf486e4-ae15-4c91-8212-000af43e2a07 alágense | szabad | tervkérdés ide |
| Előd | local_0019c9f9-6d3b-4684-8119-da0d53215316 | a határ-teszt (#1419), utána a #1378 merge-ét az ő alágense viszi | nem nyúlni hozzájuk |

KI22.9 (local_96e7aa94-339d-44b1-9f55-58f60f8316db) végzett.

## Futó alágens
A D63 tábla-PR (`claude/f241-d63-uj-cikk-kapu`): KI22.9 `kesz`, KU21/KU21.1, KU5, KU15, KU20, a KI23.5 leírása. Magától olvaszt be; addig más tábla-PR nem mehet.

## A szerkesztőre vár
- A kiadás utáni tíz task beírása (J `KIADAS_UTANI_TASKOK_tervezo.md` és két `.tsv`), a KU7 lezárásával; igen után tábla-PR (D64), csak a különbség.
- A 151 kiesett Thayer-hely olvasói jele: „[…]” egyszeri magyarázattal (javaslat) vagy kiírt szöveg; a KI23.4 előtt kell.
- Thayer-forrás letöltése (Wikisource, GitHub CSV jelzőnek): az előd kérdezte; `THAYER_FORRASKERESES.md`.
- LSJ: 292 szócikk egyetlen tanúval; a KI23.3 előtt. KI26.3: a nyolc lapfüggő ok hatóköre. #1399 régi ága: törlés. #1403: merge.
- A szótárcikkek jelöletlen héber versszámai (41 biztos, 273 kétértelmű): a KI23.13 után újramérendő, a javításuk külön tétel.

## Tartós tudnivalók
- **J** = `side-session-notes/local_088f545b-1e43-4322-992f-f3d5076f8c54`: `REGGELI_JELENTES_jegyzet.md` (minden döntéssel), `briefek/` (a VPS-en `~/.pardes/briefek/`): `KI23_4_elozmeny.md`, `KI23_5_elozmeny.md`, `D62_szabaly.md` a gazdák indulásakor átadandó.
- A vak helyek a KI22.2 gazdájának nem adhatók ki.
- **Szerkesztői szó továbbítva:** az átiratban ellenőrizendő (a küldő session `.jsonl`-je, `origin: human`), mielőtt írás múlik rajta.
- **A KI23.4 előtt:** a KI23.14 átsorolása érintette-e a KI23.10 tételeit; kilenc szócikk-kezdet glosszája név szerinti kivétel.
- **Keret:** 95%-nál mentés és megállás. 20:35-kor heti 84%.
- **VPS-figyelő:** `python eszkozok/vps_uzenet_or.py --var --perc 3` háttérben, minden jelzés után újra; ébresztő 45 percenként.
- **Indítás:** új sessiont az app csak a szerkesztő itteni üzenete utáni körben enged.
- Takarítandó: `D:/Claude/Bible-Study/vakproba3` és `vakproba4` munkafa, a KI22.2 lezárása után.
- A reggeli jelentés fél oldal, a jegyzetből.
