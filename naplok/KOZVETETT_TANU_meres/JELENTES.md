# Közvetett tanú a BDB eldöntetlen jelzéseire — mérés, 2026-12-22

Modell: claude-opus-5-6. Csak olvasó mérés az origin/main `46148146e` állapotán; repófájl nem változott.
*proveniencia: scope=naplok/ADATMERO_meres/jeloltek.tsv L11-SORREND (19 269), BDB-HIVATKOZAS-STRONG-NINCS (7183), L12 pe/mem és rés/dálet (467 a 470-ből) | forras=e mappa szkriptjei: l11.py, l11b.py, l11c.py, vegso.py, hiv.py, hivb.py, l12.py, fuggetlen.py | ts=2026-12-22*

**Mért lelet: van közvetett tanú. Írható 4048 szórend, 408 (+44) igehely és 38 betűcsere; ellentmond 128 szórend és 126 igehely; betűnél 0. A 19 269 szórend-jelzésből csak 9038 valódi szórend-kérdés, 8619 csupán a ׳ jel helye.**

## 1. A szórend-jelzések szétválasztása (gépi szabály)
Szabály: a mai alak és a javaslat mássalhangzó-szavainak sorozata azonos-e.

| Osztály | Darab |
|---|---:|
| egyetlen rövidítés, csak a ׳ helye | 5290 |
| több szó, a rend azonos, csak a ׳ helye | 3329 |
| **valódi szórend-kérdés** (8798 + 240, ahol a sorozat azonos, de a Sefaria más rendet ad) | **9038** |
| sziglum, írásjel, rövidítésjel nélküli egyetlen szó | 1499 |
| a két alak szavai nem vethetők össze | 113 |

A KI22.6 mintája (30-ból 10 jelhely) a teljes állományon 45%. Jelhely-szabály: „a ׳ a betűk után áll”. A Sefaria-BDB-ben 23 930 esetből 1 kivétel; a mi sorainkon 10 eltérés 7224-ből (0,14%). Sziglum és zárójel nélkül 8491 sor javítható így. Ez géppel újraszámolható alaki javítás (D59), tanú nem kell hozzá.
A lenti tanúmérés a 8798 soron futott; a 240 rejtett soron nem.

## 2. Független-e a Sefaria-BDB? Igen, külön digitalizálás; a nyomtatott mű közös.
| Próba | Eredmény |
|---|---|
| a mi igazolt פ/מ hibáink a Sefariában | 35 a 3532-ből (ebből 33-nál a jó alak is ott áll) |
| a mi igazolt ר/ד hibáink | 5 a 102-ből |
| nálunk nem létező héber alak, egy betűre a hivatkozott vers szavától | 1031-ből 822-nél a Sefaria a jót írja, 90-nél ugyanazt. A megnézett 12 közösből a legtöbb a mű saját alakja (kritikai jel, más olvasat), nem gépi hiba |
| fordítva: a Sefaria hibás alakja | 354-ből 135-nél nálunk jó, 107-nél közös |
| szókincs | a Sefariában megvan az arab és szír szó, a nyomtatott rövidítés (Jb, ψ), nálunk nincs |

Következmény: a gépi hibára független tanú; **a mű saját tévedésére nem**. A BDB.lexicon viszont közös eredetű a miénkkel, nem tanú.
Korlát: a Sefaria szövegének keletkezését nem ismerjük; a tanújegyzékben `gepi`, a terv szkennelt eredetűként kezeli.

## 3. Tanúk a szórendnél (8798)
| Tanú | Dönt: javasolt / harmadik rend / a mai | Mért tévedés |
|---|---|---|
| (a) a kifejezés utáni vers (első hivatkozás) | 1117 / 267 / 68 | javasolt, írásjel nélkül: 10/945 = 1,1%; harmadik rend: 6,5%; **„a mai jó”: 73% téves** |
| (a2) a lánc további versei; (a3) a közvetlenül előtte álló vers | 402/25/31; 103/7/5 | 0,9%; 0% (0/80) |
| (b) Sefaria-BDB | 4570 / 622 / 97 | ismert jó soron 44/13 681 = 0,32% (zárójeles soron 60%, ezért kizárva) |
| (c) a BDB saját párhuzama | 360 / 23 / 29 | nem tanú: a párhuzam rendjét ugyanaz a bibliai próba adta; csak 65 olyan helyet érint, ahol más nem dönt |

A vers tévedését a Sefariához, a Sefariáét a már igazolt (`javitva`) sorokhoz mértem. Az ismert jó halmazt a TAHOT választotta ki, ezért a versre nézve nem független.
**Kontroll:** a következő vers 8798-ból 50-szer (1,1% a mérhetőkön), véletlen vers 1-szer dönt.
**Miért téved a vers „a mai jó” irányban:** a BDB szótári rendbe teszi az idézetet (הלך בגולה, a versben ובגולה לא הלך). Ezért a vers a mai alakot nem igazolhatja.
**Szemre:** 30 vers-ítélet: 27 jó, 3 rossz (mind írásjeles: H4753, H1293, H4222; a szűkítés kizárja). 30 csak-Sefaria: 29 jó, 1 bizonytalan (H5360/4). 20 harmadik rend: 20 jó. 16 csak-vers: 16 jó. Az ellentmondókból 20: legalább 17-ben a Sefaria a jó.

| Eredmény | Darab | Írható |
|---|---:|---:|
| Sefaria + vers egyezik, csere | 1350 | 1314 |
| csak a Sefaria, csere | 3735 | 2592 (ebből 274 harmadik rend; 1114 csak szócikkszinten azonosított) |
| csak a vers, csere | 142 | 142 |
| a mai alak jó | 90 | – |
| tanúk ellentmondanak (`l11_ellentmondo.tsv`) | 128 | 0 |
| gyenge vers-jel | 55 | 0 |
| eldöntetlen | 3298 | 0 |

Nem írható csere 1179: írásjel 932, sziglum 123, zárójel 62, eltérő ׳ 62. Ezek szemre többnyire jók, de az alakjuk géppel nem állítható elő biztosan.
A KI22.9 293 sorából 7 nálam ellentmondó: beírás előtt nézendő.

**Mellékes lelet, valódi hiba:** a DT445 `valodi_sorrend` 222 sorából 87-nél a Sefaria a megfordított rendet írja; a 16 megnézettből legalább 14 egyértelműen hibás ma (pl. „אדם תור”, „אמת עשׂה”). Lista: `valodi_sorrend_gyanus.tsv`.

## 4. Hivatkozás, ahol a szó nincs a versben (7183)
| Ítélet | Darab |
|---|---:|
| **hiba, két tanú:** a Sefaria ugyanott más helyet ír, és ott a szó áll | **408** |
| gyanús, egy tanú: a kiírt héber szó és a címszó egyetlen számcsere-helyen áll együtt | 44 |
| a mai jó: Sefaria + a kiírt héber alak a versben | 840 |
| a mai jó: Sefaria + rokon szó | 1695 |
| a mai jó: csak a Sefaria | 1568 |
| a mai jó: csak a kiírt héber alak | 461 |
| ellentmondó: a Sefaria mást ír, a vers a mait igazolja / a szó az új helyen sincs | 27 / 99 |
| gyenge: csak rokon szó | 490 |
| nyitott; nem mérhető | 1351; 200 |

- A 408-ból 407 **nincs a 652-es listán**. Fajta: vers 269, fejezet 62, könyv 61, több 16. Többnyire kiesett számjegy (Péld 14:3 → 14:13). Szemre 22/22 jó.
- Tévedés: ismert jó hivatkozáson a Sefaria 15/3740 = 0,4%-ban ír mást (4000-es minta).
- Kiírt héber alak: véletlen versen 0,3%, ismert hibás helyen 0/265. Rokon szó: 4,9% és 1,1%; magában ezért gyenge.
- Számcsere magában: 13 rossz 140-ből (9%), nem tanú. A kiírt héber szóval együtt 1 rossz 31-ből (3,2%); kis próba. Könyvcsere: 8 rossz 20-ból, nem használható.
- Az angol jelentés egyezését és a TSK-t nem mértem döntő tanúként; a TSK a nyitottak 96%-ánál ad valamilyen párhuzamot, tehát nem szűr.
- „A mai jó” itt azt jelenti: a nyomtatott mű is ezt írja. 57 helyen a mű maga gyanús (H1004 3Móz 18:19, helyesen 18:9). Ezt jelölni kell, nem átírni.

## 5. Betűcsere (467)
| | mai jó | csere | ellentmond |
|---|---:|---:|---:|
| vers + Sefaria | 24 | 9 | 0 |
| csak Sefaria | 135 | 20 | – |
| csak vers | 17 | 9 | – |

Nyitott 253. Ismert jó halmaz: Sefaria 2/2583 (0,08%) és 0/1672, vers 6/1634 (0,37%) és 0/1148. Kontroll, véletlen vers: 6% (egybetűs rövidítések; ezeknél a verset nem számítom tanúnak). 30 tétel szemre: ellentmondást nem találtam. A 470-ből 3 átírás-sor nem héber betűcsere, nem mértem.

## 6. Független-e egymástól a TAHOT és a Macula?
Nem: ugyanazt a héber alapszöveget tagolja, itt **egy tanú**. A `tanuk.tsv` ma két családnak veszi (`stepbible`, `macula`), tehát a beolvasztó kettőnek számolná. Szövegalakra és szórendre közös család kell.

## 7. Az írási feltétel gépi szabályként
**Szórend.** Írható, ha mind igaz:
1. a mai alak pontosan az adott előforduláson áll, és a szavak sorozata eltér az új rendtől;
2. a futamban nincs zárójel, írásjel, sziglum;
3. S = a Sefaria azonos szókészletű ablakainak rendje, mindenütt ugyanaz (a következő hivatkozásban egyezők elsőbbséggel); V = a futam utáni első hivatkozás, a lánc és a közvetlenül előtte álló vers rendje (szavanként legfeljebb 2 szó köz, a ׳ a címszóra oldva);
4. S vagy V ad új rendet, és egyik sem ad mást. Ha csak V szól: csak a javasolt rend fogadható el;
5. „a mai jó” ítéletet V egyedül nem ad;
6. a ׳ jelek száma és (a javasolt rendnél) helye a Sefariáéval egyezik.

**Igehely.** Írható, ha a Sefaria szomszédos hivatkozásokkal azonosított pontján más hely áll, ott a címszó (vagy aliasa) megvan, a mai versben és ±1 szomszédjában nincs, és sem rokon szó, sem a kiírt héber alak nem igazolja a mait.
**Betű.** Írható, ha a hivatkozott versben vagy a Sefaria szócikkében csak a másik betűs alak áll, és a másik tanú nem a mait igazolja; vers csak legalább 3 betűs alaknál.

**A legkisebb tévedés szűkítése:** két tanú (1314 + 408 + 9): a D56-ot ma is teljesíti. Egy tanúnál a 2. és a 6. pont, és a ponton azonosított Sefaria-hely (1478 a 2592-ből). A ponthoz kötés az ismert jó soron nem csökkentette a tévedést (0,73%, szócikkszinten 0,59%, zárójelesekkel együtt), csak a hely azonosítását biztosítja.

## 8. Mi kell hozzá
- Két tanú: 1314 szórend, 408 igehely, 9 betű. A D56 szerint írható.
- Egy tanú, a vers: 142 szórend, 44 igehely, 9 betű. A szerkesztő „elég” szava ezt fedi.
- Egy tanú, a Sefaria: 2592 szórend, 20 betű. Ez **nem közvetett tanú, hanem ugyanannak a műnek másik gépi szövege**; a D56 („az egyik szerkesztett adat”) és a tanújegyzék (`gepi`: csak második tanú) ma kizárja. Kifejezett szabálydöntés és a beolvasztó módosítása kell.

## 9. Nem ellenőrzött
- Vak, tőlem független minta nem készült; a szemre vett tételeket én néztem. A kért 30 tétel helyett a két tanús igehelyből 22-t, a számcseréből 12-t, a többi hivatkozás-osztályból 8–10-et néztem.
- Az írható sorok új alakja nincs legenerálva (maqqéf, ׳ áthelyezés); a listában betűrend áll.
- A magyar szövegre gyakorolt hatást nem mértem. A BDB-ág (KI23.9) elkészülte után a sorokat újra kell illeszteni.
- 905 szórend-jelzés szócikke nincs a helyi Sefaria-archívumban; lekéréssel ezek egy része eldönthető.

Fájlok: `l11_dontes.tsv`, `l11_irhato.tsv`, `l11_ellentmondo.tsv`, `hiv_sorok.tsv`, `l12_sorok.tsv`, `valodi_sorrend_gyanus.tsv`.
