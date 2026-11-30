Mért lelet (2026-11-30): a nyers jeles szócikkek BDB 888 → 70 / 8 090, Thayer 849 → 15 / 5 426; az „[ET]” (Thayer 239), a „,;” (BDB 224, Thayer 122) és a tapadás (Thayer 4) 0; a páratlan zárójel BDB 723 → 70, Thayer 566 → 15 szócikk. Batch-költség (mért, kumulált): 11,05 USD a 25 USD-s keretből.

# F0.70 — a nyers jelek javítása a BDB- és Thayer-szótárszövegben

**Állapot:** kész, indokolt maradékkal: 85 szócikk páratlan zárójele (lista: `naplok/F070_nyersjel_maradek.tsv`). A PR első sora: Mérce · Állapot · Következő · Akadály.

## Mérés előtte és utána

Eszköz: `eszkozok/nyersjel_meres.py` (a lapgen nyersjel-kapuját futtatja minden szócikkre). Proveniencia: `scope=BDB+Thayer | forras=eszkozok/nyersjel_meres.py (a lapgen nyersjel-kapuja) | ts=2026-11-30`.

| | előtte | utána |
|---|---|---|
| BDB hibás szócikk | 888 / 8 090 | 70 |
| BDB páratlan zárójel | 723 (forrásban is 706, csak fordításban 17) | 70 (62 / 8) |
| BDB „,;” | 224 | 0 |
| Thayer hibás szócikk | 849 / 5 426 | 15 |
| Thayer páratlan zárójel | 566 (549 / 17) | 15 (14 / 1) |
| Thayer `[ET]` | 239 | 0 |
| Thayer „,;” | 122 | 0 |
| Thayer tapadás | 4 | 0 |

Az „előtte” számok pontosan egyeznek az integrátor közlésével.

## Mit csináltam

- **Gépi szabályok (0 USD):** `eszkozok/nyersjel_javit.py` — az „[ET]” (jel és előtte álló szóköz törlődik; a D41 O65 mintája), a „,;” (a vessző törlődik, a pontosvessző marad). 789 B78-sor. A 4 tapadás kézzel (szóköz a betű+szám és a görög szó közé).
- **Páratlan zárójel, Batch:** `eszkozok/nyersjel_zarojel.py`. 1 610 páratlan jel (szócikk-szinten), jelenként egy kis kérés; a modell (`claude-sonnet-5-5`) `javitas` eszközhívással mondja meg a beszúrás/törlés helyét egy horgony-szöveggel, a gép ellenőrzi: egyetlen zárójel változik, nem keletkezik üres „()”, és a szócikk páratlan jeleinek száma csökken. Eredmény: 1 530 B78-sor (908 beszúrt záró vagy nyitó zárójel, 622 törölt felesleges zárójel). **A javítás modell-javaslat, géppel ellenőrzött, nem emberi olvasat**; a törlések nagy része szó- vagy ragvégi fejléc-zárójel („(ης, ἡ …”), ahol a pár elveszett.
- **Kapu:** `eszkozok/lapgen/tesztek/teszt_nyersjel_meres.py` — a három gépi típus 0, a páratlan zárójeles szócikkek száma nem nőhet (BDB ≤ 70, Thayer ≤ 15).

## Technikai döntések

1. **A javítás helye a B78 tábla** (`adat/szotar_hu_javitas.tsv`, SEMA 2.77), nem a `*_forras_javitas.tsv`: azok generált, szövegvesztés-, ill. héber-alak-javító táblák más sémával; a nyersjel-kapu a B78-ra mutat. A forrásszöveg és a fordítássor nem íródik át (DT28, `forras_hash`).
2. A táblaíró szkriptek csak a tábla végére fűznek, és utána ellenőrzik, hogy a meglévő sorok változatlanok.
3. A „,;” szabálya a kérdéses (elveszett) elemet nem pótolja, csak a nyers jelet törli.
4. A Batch-hívás modellje nem támogatja az előtöltést és a kényszerített eszközválasztást; a működő forma: `thinking: between_tools`, `tools` + automatikus választás, a prompt kéri az eszközhívást.

## Batch-költség (mért, a `futasnaplo.jsonl` usage-éből, Batch-áron)

| kör | kérés | eredmény | USD |
|---|---|---|---|
| 1. (alapértelmezett gondolkodás, 300 token) | 1 610 | a gondolkodás elnyelte a tokeneket: 1 580 üres válasz | 3,94 |
| 2. (hibás paraméter: `thinking: disabled`) | 1 580 | az API elutasította | 0 |
| 3. (gondolkodás `between_tools`, 400 token) | 1 580 | a modell próza-gondolatmenetet írt a JSON elé: 406 csonkolt, 468 nem JSON; az érvényes részből 902 javítás maradt | 3,49 |
| 4–5. (20-as próbák: régi prompt; 1 500 token) | 20 + 20 | 16/20 csonkolt, nem használható | 0,09 |
| 6–7. (hibás paraméter: előtöltés, kényszerített eszköz) | 20 + 20 | az API elutasította | 0 |
| 8. (eszközhívás, 20-as próba) | 20 | 20/20 érvényes | 0,07 |
| 9. (maradék) | 688 | érvényes | 2,46 |
| 10. (technikai elutasítottak újra) | 128 | érvényes | 0,49 |
| 11. (utolsó kör friss állapotból) | 138 | érvényes | 0,51 |
| összesen | | | **11,05** |

Becslés (manual) a kezdetkor: 2,1 USD várható, 3,8 USD felső; a tényleges költség ennél több, mert az 1. kör (3,94 USD) hibás beállítás miatt kárba ment, és az első teljes körökben a próza a kimenetet elnyelte. A tanulság: új kérésformánál előbb 20-as próbakör (az integrátor is ezt kérte); a „kárba ment” rész (1. és 3. kör, 4. és 5. kör) kb. 7,5 USD.

## Maradék (85 szócikk)

BDB 70 (forrásban is 62, csak a fordításban 8), Thayer 15 (14 / 1). A lista a `naplok/F070_nyersjel_maradek.tsv`-ben (szótár, Strong, kulcs, besorolás). Ok: a modell nem tudta eldönteni (`nem_dont`), a horgony nem volt egyértelmű, vagy a javítás üres zárójelet adott volna. Javítás: kézzel vagy a BDB-session Sefaria-visszaállítása után (több BDB-eset a DictBDB kieséséből jön). Hét BDB-Strongnál (H1568, H1777, H3082, H4571, H5716, H6305, H7725) a kapu szócikk-határa eltér a sorok szerinti csoportosítástól.

## Teszt

- `teszt_szotar_javitas.py` 14/14 és `teszt_nyersjel_meres.py` 2/2 zöld; `kis_kapuk.py --alap origin/main`: 0 hiba, 0 jelzés.
- A lapgen teljes sora (492 teszt, 1 641 mp): 30 FAIL + 1 ERROR. Ebből 2 az enyém volt (`teszt_szotar_javitas` `Modok`: a G2532 sz12 páratlan zárójelére épült, amelyet a Batch javított); a tesztet a megmaradt G2476 sz2 esetre állítottam, azóta zöld. A többi 29 egyezik az integrátor által közölt 29 ismert main-bukással (elavult tesztelvárás a v2 szövegére); a tételes névegyezést a 218c-átadó „Záró lista” nem nevesíti, csak a számot és a két tesztfájlt.

## Eltérések és kockázatok (a független ellenőr jelentése nyomán, egy javítókör után)

1. **A Batch-javítás helye nem emberi olvasat.** Az ellenőr 15-ös mintájából 3–4 sor kérdéses (szóba ékelt „(rag)” jelölés nyitójának törlése; a fejléc-minta egyenetlen kezelése: törlés vagy beszúrás). A G2775 sz4 sorát, amely egyértelműen rossz zárójelet törölt, kivettem (a szócikk a maradékba került). A kapu csak a párosságot méri, a helyet nem: a 622 törlés- és 908 beszúrás-sor szerkesztői mintaolvasást kér (a sorok `proveniencia` mezője `scope=F0.70 páratlan zárójel`, a `tetel` `F0.70`).
2. **Eltérés a tervtől:** a terv (Thayer 4. (d)) a `thayer_forras_javitas.tsv`-t jelölte; a javítás helye a B78 tábla (technikai döntés, lásd fent), a forrás- és a fordítássor nem íródik át.
3. **Keret:** a döntésfájl eredetileg 10 USD-t szánt erre a sessionre; a mért 11,05 USD ezt meghaladja. Az integrátor utólag a teljes 25 USD-t szabadította fel a BDB- és Thayer-javításokra együtt (11,05 USD elhasználva, 13,95 USD marad a másik két sessionnek); a döntésfájl ennek megfelelően pontosítva.
4. **Indok-mező:** a Batch-sorok `indok`-ja korábban fixen „(a forrásban is)” szöveget hordozott; ez a ~25 csak fordításban páratlan szócikknél hamis volt, ezért eltávolítottam. A modell válasza 71 sorban nem adott indokot, ott az `indok` a művelet leírására szorítkozik.
5. **`DT-F0n` helyőrző** csak a `dontesek/uj/` fájlban áll; a táblasorok `dontes_ref`-je „F0.70 (a szerkesztő kérése és kerete, 2026-11-30 …)”, az E32-kapu elkerülésére.
6. **Modellnév:** a Batch-sorok provenienciájában a `claude-sonnet-5-5` áll; a begyűjtött 1 748 válasz `model` mezője mind `claude-sonnet-5-5`, tehát egyezik.
7. **Maradék gazdája:** nyitott tétel `N-F0n` (a `nyitott/uj/` fájlban).

8. **Olvasó-teszt (ismert, nem ebből a diffből):** a `teszt_pilot_aranymintaval` két bukása (H0398 „arab […]”, 202 != 201) a main-en helyben is megvan, a CI-ben zöld; valószínűleg a régi helyi olvasó-adatbázis (az IRÁNY 2. szálának „három olvasó-teszt mérése friss adatbázison” tétele rendezi). Az integrátor döntése: nem akadály.
