# F241 — kapitányi átadó (2026-12-22, este, g)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_0019c9f9-6d3b-4684-8119-da0d53215316 kapitány, 300 ezer tokennél. Döntések: `naplok/F241_IRANYITAS.md` D56–D59.*

## Kész a main-en
KI22.1, KI22.8, KI22.12, KI22.13, KI22.14, KI23.1; D59.

## Élő szálak
| Task | Session | Állás | Teendő |
|---|---|---|---|
| KI22.2 | local_63252a8d-7f5d-4d40-a40e-e10bcf42bdfe (helyi) | #1412; a minőségőr bekötve; a vak próba 4/5, egy hamis „jó” a hiányos Károli-megfeleltetés miatt, visszaadva | a javítás után ÚJ vak helyeken próba (Opus-alágens, a várt érték a futás előtt rögzítve); csak utána KÉSZ, merge, `kesz` |
| KI22.3 | local_5b45d617-3f4f-4f7a-9302-bc0d54414fc0 (helyi) | dolgozik; egy Workflow-futása jóváhagyva | KÉSZ → merge, `kesz` |
| KI22.6 | local_459e7908-1e22-4755-bb16-8a5eb101c623 (VPS) | a KI22.1 `kesz` jelölése indítja; nyolc ok csak lapelőnézettel mérhető, név szerint lapfüggő | KÉSZ → merge, `kesz` |
| KI22.9 | local_96e7aa94-339d-44b1-9f55-58f60f8316db (helyi) | ág `claude/f241-ki22-9-tanu-2`; új PR és teljes kapu hátra | KÉSZ → merge, `kesz` |
| KI16-K | local_897d48e6-b07f-4483-987e-fec0cc85e89d (helyi) | #1378, fej d4cc01f0d; a teljes kapu a VPS-en futott; az ágat nem mozdítja | KÉSZ → merge |
| KI23.1 követő | local_e55dd6a2-d5c4-41d6-a95f-251537794f0a (helyi) | ág `claude/f241-ki23-1-alaki-osztaly`; a D59 alaki osztálya és a Thayer 3866 cseréjének besorolása | KÉSZ → merge |
| KI22.11 | local_8418ffb1-fefd-485c-9617-0ef3103cab9e (VPS) | vár: KI22.2 | – |
| KI23.2 | local_bc7f28c1-ffc3-410c-a8ae-b17b4e41f19e (VPS) | vár: KI22.2, KI22.6; 13 sorhoz nincs két tanú | – |
| KI23.9 | local_4f5f579f-e0b0-443a-9437-bf69fca7fe04 (VPS) | vár: KI22.9, KI23.2 | az alapágat és a PR célágát kérdezni fogja (közös gyűjtőág, D56) |
| KI23.10 | local_f68f7143-d8bc-400e-8428-d76955e5a0fc (VPS) | vár: KI22.1, KI23.9 | a tervmódosítás után csak a KI22.1 kell: üzenettel indítható |
| KI23.3 | local_4ec9a5ec-6ac1-4025-9858-c7628f315283 (VPS) | vár: KI23.9 | a tervmódosítás új függéseit meg kell kapnia |
| E26-gyorsítás | az író kapitány alágense | #1409; a lelet javítása és a teljes kapu fut | draft ki, zöld CI, merge |
| Tervező | local_8bf486e4-ae15-4c91-8212-000af43e2a07 `aecadae879e784dc2` alágense | a KU15.1 besorolásán dolgozik, a kötegelt írással egy listában | a válasza a local_0019c9f9 címre jön |

## Tartós tudnivalók
- **Indítás:** közvetlenül; kártya csak akkor, ha a közvetlen indítás nem megy (a szerkesztő, 2026-12-22: „Kártyával”, „ha nem indulna”). A prompt legfeljebb 1500 karakter, `alap:`, `Függés:` és `Menet:` sorral, a `model` mező kötelező; a brief a VPS `~/.pardes/briefek/` mappájában.
- **Keret:** a 90%-os korlát megszűnt (D59). 95%-nál a szálak mentenek és megállnak, amíg a szerkesztő vissza nem állítja a keretet.
- **Ellenőrzés:** csomagonként egy független kör; merge, tábla- és doku-PR alágensben; merge után azonnal `kesz`.
- **VPS-figyelő:** `python eszkozok/vps_uzenet_or.py --var` háttérben, minden jelzés után újra; `--kezdo` nem. Ébresztő 45 percenként.
- Gyűjtőjegyzet: a `local_088f545b…` jegyzetmappa `REGGELI_JELENTES_jegyzet.md` fájlja; mellette `KOTEGELT_IRAS_felmeres.md` és `KOTEGELT_IRAS_tervezo_velemeny.md`.

## Szerkesztői szavak, amelyek még nincsenek a döntésnaplóban
- A hiányos Károli–héber versmegfeleltető táblára, 2026-12-22: „ezt is fel kell venni ebbe a javitó körbe”: a KU15.1 a kiadás elé kerül. A tervmódosító PR-ban D60-ként rögzítendő.
- A kötegelt írásról: „te dem kell visszairni mindnet egyszerre , kötegelve is mehet”; „A tervező agánsnek is küld el véleményezésre , mert változtat atervben”.

## A szerkesztőre vár
- A kötegelt írás tervmódosítása (KI23.12, KI23.13, enyhített függések), és a KI23.10 egy ultracode-futása.
- KI23.3 előtt: az LSJ 292 szócikkéhez csak egy tanú van (Perseus); a D56 szerint nem írható.
- KI26.3: a nyolc lapfüggő ok „teljes” hatóköre minden generálható lap legyen-e.
- A #1399 régi ága: törlés. A #1403 (a feladatlista takarítása): merge.
