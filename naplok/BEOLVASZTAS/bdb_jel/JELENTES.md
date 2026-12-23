**Mért: az átváltás 240 táblasort javít (a terv 171-et írt); a biztos hiba 32 → 5 (csak a lovas helyek), a kétértelmű 232 → 48, a „nincs ilyen vers” jel Károli-páros helyen 22 → 0. A jeleknél 20 796 hely írható tanúval, 15 348 név szerint nyitva.**

# F241 KI23.7 — írás nélküli előkészítés (claude-opus-5-6, 2026-12-23)
Alap: `refs/mentes/f241-ki23-9-bdb` (`2a50d003b`). Tábla, konkordancia és kód nem változott; minden próba másolaton futott. A számokat a mappa szkriptjei állítják elő, a listák első sorában a bemenetek hash-ével.

## 1. A héber versszámok (D80)
| Mérce | Terv | Mért | Ok |
|---|---|---|---|
| változó táblasor | 171 | **240** | 170 a tervé (a 171-ből a H1980 kimarad), 70 új: B csoport |
| biztos hiba | 31 → 5 | **32 → 5** | a KI23.9 állapotán eggyel több; a maradék pontosan az öt lovas hely |
| kétértelmű | 238 → 47 | **232 → 48** | soronként: `ketertelmu_maradek.tsv` (főleg „v.6:19” alakú utalás és az 1Krón 6, 12) |
| hiányjel Károli-páros helyen | 0 | **22 → 0** | |
| a cikkben változó szám vagy jel | – | 537 hely, 337 szócikk | `atvaltas_cikk.tsv` |

- **B csoport (70 sor):** a verstábla azonos számot igazol, a mai tábla mégsem. 22 sor eggyel kisebb, másik versre mutat (1Móz 50:23, 5:32; 2Móz 35:16), 48 üres (Hós 13, Én 5, 2Móz 35, Ézs 4, Eszt 3:14, Zsolt 13:2). A terv csak a kitöltött verstábla-cellákat számolta. A Károli szövege igazolja: az 50:23-ban áll „látá József Efraimtól harmad ízben való fiait”.
- **Hatodik név szerinti kivétel:** H1980 „Eccl 5:1”. A BDB itt az angol számot írja (az Isten házához menni); ez már a Károli 5:1. Tanú: TAHOT és a vak olvasó.
- **A terv tartaléka önmagában rontott volna.** A felismerő a „JSir” könyvnevet nem ismerte, ezért a Siralmak száma az előző könyvé lett („Zak 9:9; JSir 2:13” → Zakariás szerinti átváltás). A biztos hiba és a kétértelmű száma ezt nem mutatta. A „JSir” felvételével 284 téves hiányjel is eltűnik a mai cikkekből, túlnyomórészt a Siralmak verseinél.
- További javítás a felismerőben: a „19:20, 1. egyes szám” nem vers; a „9:21, 7” helyett „9:21, 10:7” áll, ha a fejezet más; a „van d. H.”, Baer, Ginsburg számát a tartalék nem írja át.
- **Független próba:** a mérő saját elemzője szerint a 8398 átváltott számból 8383 jó, 0 eltérő, 15 ismeretlen könyvű (előtte 28 eltérő). A szöveg a számokon kívül nem változott.
- **Próbasértések:** mind buknak (`probasertes.py`).
- **Vak minta:** 50-ből 49 egyezik; az egy eltérésnél (H2543, Neh 7:68) az olvasó a felsorolt öszvéreket nézte, a hely a szamaraké. A 18 olvasandóból 13 jó; a H1980 kivétel lett; a H2398 (Préd 5:4), H6045 (Préd 5:12) és H3254 (4Móz 25:19) száma már a BDB-ben hibásnak látszik (KI23.5); a H3053 nem dönthető.
- Motívum helyére eső új sor: 0. A HAMART-001 hat kétértelmű helye rendeződik.
- **A B csoport mind a 48 üres soránál a szó a TAHOT szerint nem áll a versben** (ezért maradtak üresen; többnyire funkciószavak és rokon alakok): a szám átváltása biztos, a hivatkozás tartalmát nem ellenőriztem.
- Nyitott: három sor Károli-vers nélkül (4Móz 26:1; 1Krón 12:5 kétszer), összevont versek második fele (`atvaltas_nyitott.tsv`).
- Öt új hiányjel olyan helyen, ahol a felismerő most már látja a számot, de a könyvöröklés vagy a szótár száma hibás: H1697 19:13, H1984 Péld 31:38, H7843 Sir 30:11 (Sirák, nem Siralmak), H8100 24:26, H8414 45:19.

**A mérő a KI23.9 után némán nullát ad.** Az `azonossag/meres.py` a megszüntetett `kartya.forrasjavitas`-t hívja: mind a 8090 cikk hibára fut, a kimenet mégis „jelöletlen héber szám 0”. Javítása: `folt/mero.patch` (1% hiba fölött a mérő megáll).

**Tesztek a másolaton:** `teszt_f270_b` 29 és a `F182KaroliSzamozas` 3 esete zöld. `teszt_bdb_vers_jelentes`: a két bukás (`regi_oszlopok`, `f85_es_tahot`) az alapon is megvan; a harmadik hiba hiányzó naplófájl a másolatban. `teszt_kartya`: 7 hiba a szűkített másolat hiányzó fájljaitól; egyet a folt nélkül is lefuttattam, ott is bukik. A teljes fán a beíró gazdának kell futtatnia.

## 2. Jelek és kivételek
| Csoport | angol | magyar | állapot |
|---|---|---|---|
| rövidítőjel a szó végére (G0–G3), címszó- vagy Jahve-tanúval | 9782 | 10 859 | írható |
| szóköz a záró zárójel előtt | 78 | 73 | írható |
| pontozás jelsorrendje | 2 | 2 | írható, látszatra azonos |
| rövidítőjel tanú nélkül, vagy ütköző szabállyal (N0–N3, X1, X2) | 2131 | 2376 | nyitva |
| írásjelek (X3, X6–X10) | 3102 | 3442 | nyitva |
| rafe, belső számláló (X4, X5) | 1768 | 2529 | nyitva |

- **A tervbeli 4801 / 7–1219 / 7177 / 1090 nem állítható elő újra:** a meghatározásuk nincs a repóban. A fenti számok a mai futó szabályokból jönnek.
- **Az írásjelek törlése nem írható adatba.** A kettőzött vessző többnyire két héber szó közül csúszott ki, vagy kiesett szót jelez; a törlés a nyomot is eltüntetné (D79).
- **Két élő szabály ütközik:** a lapé és az olvasóé 14 angol és 15 magyar helyen más szóhoz teszi a rövidítőjelet.
- **Vak minta:** G0, G1, G2, G3 és a szóköz 30-ból 30; a két jelsorrend-tétel nem dönthető (azonos kép).
- **Kivételek (`kivetelek.tsv`):** 11 sor javaslat, 23 nyitva, 1 már kész.
  - Írható: H8085 két helye; H0423 24:11 → 24:41 (angol); H7913 9:8 → 9:18; H7804 3:13 → 3:15.
  - A hét kódbeli kivételből kettő ma fölösleges: H5591, H7585. Kettő az adatjavítással kiesik: H7913, H7804. Nyitva: H1802, H3051 (egy tanú), H7451 (a kivétel nélkül kétes jelet kap).
  - H3334 és a H0423 szórendjei: az idézett vers igazolja vagy valószínűsíti, második tanú nincs.
- **`belso_fejek`:** 47 cella, 54 fej, mind a jelére mutat. A jel-változások 15 cellát érintenek, 0 tolódik el. A beolvasztó a pozíciót csak a `bdb_pr` láncnak követi (`fej_lep`); más lánc beír, és az utómérés bukik. Javaslat: `folt/beolvaszt_belso_fejek.patch`, **nem próbált**; teszt kell hozzá és írási jog az `eszkozok/beolvaszto/`-ra.

## 3. Kérdések a kapitánynak
1. Elfogadod a 240 soros mércét, vagyis a B csoportot és a hatodik kivételt (H1980)? Javaslat: igen.
2. Ki viszi be a `mero.patch`-et? Az `eszkozok/azonossag/` nem írható a KI23.7-ben. Javaslat: a KI23.9, mert ott romlott el.
3. Bővül-e a KI23.7 írhatója a beolvasztó `belso_fejek` javításával? Javaslat: igen, teszttel.
4. Elég-e a rövidítőjelnél a címszó mint tanú (a beolvasztó mai tanúi közt nincs ilyen)? Javaslat: külön alaki osztály, a vak minta alapján.
5. A H1802, H3051, H3334 és H0423 egy tanús sorait a VPS-en lévő Sefaria-szöveggel megnézzük-e? Javaslat: igen, a beírás előtt.
6. Hol álljon a H3334 kézi címe és a H7451 kézi igazolása? Javaslat: mindkettő a `szotar_szakasz_cimke.tsv` mintájára adatba, addig a kód marad.
7. A H2398, H6045, H3254 és az öt új hiányjel mehet-e a KI23.5 listájára? Javaslat: igen.

## 4. Kérdések a szerkesztőnek
1. Két héber szónál (a „mélység”, H8415, és a H6340) a szócikk végére a következő szócikkek utalója csúszott át; ezt a lap ma elrejti. Töröljük végleg a szótár szövegéből, vagy maradjon benne, elrejtve? (Javaslat: maradjon elrejtve, amíg az angol szöveg is hordozza.)
2. Sok helyen egy kettőzött vessző vagy üres zárójel mutatja, hogy a forrásból kiesett egy szó, és a lap ezt ma nyomtalanul eltünteti. Kapjanak ezek a helyek is „[…]” jelet, ahol a kiesés igazolható? (Javaslat: igen, de csak igazolt helyen.)
