# F241 — kapitányi átadó (2026-12-22, késő este, h)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_0019c9f9-6d3b-4684-8119-da0d53215316 kapitány. A csere a szerkesztő szavára: „mehet” (2026-12-22). Döntések: `naplok/F241_IRANYITAS.md` D56–D62.*

## Állás
Az adatjavítási terv 31 taskjából 6 `kesz`: KI22.1, KI22.8, KI22.12, KI22.13, KI22.14, KI23.1. A gyűjtőág `claude/f241-egyadat-gyujto` létrejött (munkafa: `D:/Claude/Bible-Study/f241-egyadat-gyujto`, ez a kapitányé); szabálya: `EJSZAKAI_KOZOS.md` 11. pont.

## Élő szálak
| Task | Session | Állás | Teendő |
|---|---|---|---|
| KI22.2 | local_63252a8d-7f5d-4d40-a40e-e10bcf42bdfe (helyi) | #1412; két vak próba bukott (4/5, 5/7) hamis „jó”-val; most az egész verses versszám-összevetést építi be | új fej után a két kör vak helyei és a 23-as gyanús lista lefuttatása (lent), utána teljes kapu, merge, `kesz` |
| KI22.3 | local_5b45d617-3f4f-4f7a-9302-bc0d54414fc0 (helyi) | dolgozik, egy Workflow-futása volt jóváhagyva | KÉSZ → merge, `kesz` |
| KI22.6 | local_459e7908-1e22-4755-bb16-8a5eb101c623 (VPS) | az L11 számlálóját szűkíti (új 30-as minta, 0,80 a küszöb), egy lapgenerálás a végleges fejen | KÉSZ → merge, `kesz` |
| KI22.9 | local_96e7aa94-339d-44b1-9f55-58f60f8316db (helyi) | #1415, a teljes kapu a helyi gépen fut | KÉSZ → merge, `kesz` |
| KI23.10 | local_f68f7143-d8bc-400e-8428-d76955e5a0fc (VPS) | 241 sorból 10 csere; a 151 kiesett elemre méri a két módszert (98%) | KÉSZ → merge a mainre, `kesz` |
| KI23.12 | local_1d2de155-2832-4e81-9dc6-480c454862d0 (helyi) | elindult; első PR a visszavonás, a második a mért tanú (D62) | KÉSZ → merge a mainre; `kesz` a másodiknál, de a KI23.9 az elsőre vár: mérlegeld |
| KI23.13 | local_668e86be-45c5-418f-9770-493c083bf3cd (VPS) | versszámozás, elindult; PR a gyűjtőágra | KÉSZ → merge a gyűjtőágra, `kesz` a main táblájában |
| KI22.11 | local_8418ffb1-fefd-485c-9617-0ef3103cab9e (VPS) | vár: KI22.2 | – |
| KI23.2 | local_bc7f28c1-ffc3-410c-a8ae-b17b4e41f19e (VPS) | vár: KI22.2, KI22.6 | próbalánc: ha bukik, a többi lánc nem indul |
| KI23.9 | local_4f5f579f-e0b0-443a-9437-bf69fca7fe04 (VPS) | vár: KI22.9, KI23.2, KI23.12, KI23.13 | – |
| KI23.11 | local_bb2c6d89-7260-4914-9b81-71eb90664316 (VPS) | vár: KI22.3, KI23.2 | – |
| KI23.3 | local_4ec9a5ec-6ac1-4025-9858-c7628f315283 (VPS) | vár: KI23.9, KI23.11 | az LSJ-döntés előtte kell |
| KI23.14 | local_ab67edb9-be72-47d4-a8f8-6243dd35656e (VPS) | vár: KI22.6, KI23.10 | – |
| Tervező | local_8bf486e4-ae15-4c91-8212-000af43e2a07 `aecadae879e784dc2` alágense | szabad | tervkérdésnél ide, a session továbbítja |

A várakozó parancsok 12 óra után lejárnak (kb. reggel 8); a lejártat üzenettel kell újraindítani.

## Az író kapitány alágensei (az eredményt az író továbbítja)
- A határ-teszt javítása, utána a #1378 (KI16-K) merge-e.
- E26-gyorsítás, #1409: a teljes kapu a VPS-en; utána draft ki, zöld CI, merge (az alágens nem olvaszt be).
- D62 tábla- és naplóPR (`claude/f241-d62-mert-tanu`).
- Jobb digitális Thayer-forrás keresése: `THAYER_FORRASKERESES.md` a jegyzetmappában; letölteni csak a szerkesztő igenjével.

## Tartós tudnivalók
- **Jegyzetmappa (J):** `side-session-notes/local_088f545b-1e43-4322-992f-f3d5076f8c54`: `REGGELI_JELENTES_jegyzet.md` (gyűjtőjegyzet, minden döntéssel), `briefek/` (a VPS-en `~/.pardes/briefek/`), `kozvetett_tanu/`.
- **Vak helyek:** J `vakproba_KAPITANYI/` (JELENTES és várt értékek); a KI22.2 gazdájának NEM adhatók ki.
- **Indítás:** új sessiont az app csak abban a körben enged, amelyet a szerkesztő itteni üzenete indított. Ilyenkor előre indíts mindent, ami várakozhat. Kártya VPS-re nem tehető ki. A prompt legfeljebb 1500 karakter, `alap:`, `Függés:`, `Menet:` sorral; gazda = opus, mérő = sonnet.
- **Keret:** a 90%-os korlát megszűnt; 95%-nál mentés és megállás, amíg a szerkesztő nem állítja vissza. 20:18-kor heti 83%.
- **Ellenőrzés:** csomagonként egy független kör; merge, tábla- és doku-PR alágensben; `kesz` azonnal.
- **Gyűjtőágra merge** a kapitányé, a saját munkafájából; más ágra a push-őr nem enged.
- **VPS-figyelő:** `python eszkozok/vps_uzenet_or.py --var` háttérben, minden jelzés után újra; ébresztő 45 percenként.

## Reggeli jelentésbe, a szerkesztőre vár
- LSJ: 292 szócikk egyetlen tanúval (Perseus); a KI23.3 előtt kell.
- KI26.3: a nyolc lapfüggő ok „teljes” hatóköre minden generálható lap legyen-e.
- A „kikövetkeztetett” jelölés olvasói szövege a Thayer pótolt igehelyeinél.
- A #1399 régi ága: törlés. A #1403 (a feladatlista takarítása): merge.
- A Sefaria-szöveget a 98%-os szabály alapján vettem tanúnak; a szerkesztőnek jeleztem, külön válasz nem jött.
