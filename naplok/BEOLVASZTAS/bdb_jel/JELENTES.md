**Mért: a végleges C (`381f9bd0e`, 10 057 csere) után a teljes lánc egyben lefutott, az átváltással az első helyen: az átváltás 233 táblasort javít, a négy lista 4 + 2 + 17 424 + 293 csere, 0 elutasított; az utómérés mindkét módja és a visszajátszás zöld. A közös tesztekben 12 eset bukik újonnan, mert a várt értékük a csere előtti állapotot rögzíti.**

# F241 KI23.7 — a héber versszámok átváltása és a szótári jelek (claude-opus-5-6, 2026-12-26)
Alap: a gyűjtőág `894f6db08` feje és a C lista végleges feje (`381f9bd0e`), helyi próbaklónon. Éles tábla nem változott. Az előkészítés jelentése lent, csak a címek szintje más.

Nyitott kérdés: van

## 1. A sorrend (D80, D114)
A lánc (`ujrafuttat.sh`) sorrendje: átváltás → elavult B78-sorok, a H6307 visszavonása → kivételek, H0423 → rövidítőjelek → „[…]” jelek. Minden csere technikailag ment; a megcserélt lépések előbb külön, aztán az egész lánc egyben futott.
- **Az átváltás saját commit és napló** (`atvaltas_tabla.tsv`, `atvaltas_cikk.tsv`, `atvaltas_nyitott.tsv`, `atvaltas.log`). A `bdb_szakaszok`, a `bdb_szakasz_hu`, a `forditasok` és a versmegfeleltetés sha256-ja a lánc bemenetéhez mérve változatlan; eltérésnél a lánc megáll.
- Elavult B78-sor a C után nincs (0): a C saját foltja kivette őket.

## 2. A négy lista (`csere/`; a fejlécben az alap: `381f9bd0e`)
| lista | lánc | csere | elutasított |
|---|---|---|---|
| `ki23_7_kivetelek.tsv` (H3334) | ki23_7 | 4 | 0 |
| `h0423_szorend.tsv` | ki23_7h | 2 | 0 |
| `rovidites_jel.tsv` | ki23_7j | 17 424 | 0 |
| `kieses_jel.tsv` | ki23_7k | 293 | 0 |

- A rövidítőjelek minden csoportja és nyelve eléri a mércét (legalább 50 vak ítélet, 98%; `MERES.md`), a G0 soronkénti ítélettel. A kapufolt lenyomata: `bf32e1ede21d96cad98275491c211d2295cf6ca4`.
- A H6808 magyar sora és a H8034 két sora a listán van.

## 3. Az átváltás mércéje
Táblasor 233 (171 eltérő, 62 azonos számmal); biztos hiba 29 → 5 (a lovas helyek); kétértelmű 225 → 47; hiányjel Károli-páros helyen 20 → 0; a független elemző szerint 8409 szám jó, 0 eltérő; a próbasértések mind buknak.
- **240 → 233:** a 8 téves sor és a H3823 kimaradt, a H1431/58 a javított számmal visszakerült, a H8539 (a C írta át 2Móz 5:7-ről Préd 5:7-re) új. A H6045 átváltása a C által javított 5:13-ról megy.
- Egy új hiányjel: H8100 „24:26” (a C névvel nyitott helye).

**A 8 téves sor:**
| sor | a végleges C-ben | átváltás |
|---|---|---|
| H1431/58 | Én 5:13, javítva | igen |
| H3045/107 | Hós 13:4, javítva | igen |
| H6440/26, 27 | 2Móz 34:29, 34:35, javítva | igen (a szám azonos) |
| H8127/53 | Én 5:14, javítva | igen |
| H0269/35 | a szöveg javítva (Én 5:1, 2), a példahely-tábla sora ma is 5:12, mert a javítatlan szócikkszövegből készül | névvel nyitva |
| H4671/7 | Hós 13:8, nem javult | névvel nyitva |
| H8382/5 | Én 5:2, nem javult | névvel nyitva |

## 4. Az X11 vak mintája a végleges C után
- A populáció 543 → 541, új hely nincs. A két kiesett: H8334/12 (ma nem két jeles hely), és a H8034 17. helye, amely vakon nem igazoltként amúgy is névvel nyitott.
- 58 hely áll megváltozott cellában, a közvetlen környezete mindegyiknek azonos. A minta 174 tételéből 19 ilyen; 17-nek az egész olvasott környezete változatlan.
- **Kettőt néztem újra** (`x11_erintett.tsv`): H7965, 5. hely („שׁ׳ מִפָּ֑חַד”, Jób 21:9) és egy kontroll (H2403, 8. hely, „על ח׳”). A változás mindkettőnél egy távolabbi szó, az ítélet áll. Ez az újranézés nem volt vak: a korábbi választ láttam. Az arány változatlan (angol 50/50, magyar 49/50).

## 5. A négy szám (a közös zárólista mérőjével)
Jó hely / mérhető hely, a nem jó sorok név szerint: `negy_szam_pirosak.log`; a többi `-` (a hely a másik nyelvben vagy az olvasóban nem jelenik meg).

| lánc | angol | magyar | cikk | olvasó | állapot |
|---|---|---|---|---|---|
| ki23_7 | 2/2 | 2/2 | 0/0 | 2/2 | rendben |
| ki23_7h | 1/1 | 1/1 | 0/0 | 0/1 | 1 nem mérhető sor (H0423; a cella „אָלָתִי, אָלָתוֺ 24:41”, jó) |
| ki23_7j | 8149/8190 | 9178/9234 | 0/0 | 12 668/13 345 | 774 nem jó sor |
| ki23_7k | 174/174 | 119/119 | 0/0 | 131/133 | 2 nem mérhető sor (H2008, H0646) |

- **A ki23_7j 774 sora:** 757 nem mérhető (a rövid „׳י” → „י׳” csere környezete többször áll, vagy a megjelenítő a szomszédos jelet is átírja), 17 „romlott” jelű. A 17 mérőkiírását egyenként megnéztem (H0068, H0430, H3999, H4310, H4693, H5158, H5262, H6664, H7307, H7592): a tábla a listának megfelel (utómérés); a mérőt a kiírás szerint a szomszédos, még nyitott jel futás közbeni javítása vagy az egymás mellé kerülő jelek tévesztik meg, de az olvasó képét szemmel nem néztem. A H0430 (ISTENTISZT-001) és a H7307 (ANTROP-001) a próbalapon szemmel nézendő.
- A ki23_7j száma az első teljes futásé; a másodikéval a két szótári tábla, a szakasztábla és a példahely-tábla bájtra azonos. Az első futásban a cikk egyetlen nem renderelhető szava a H0558 volt: javítva (7. pont).
- **Minőségőr** (a C-hez mérve): M1 0 → 1 tétel (8 igazolt hely; a példái mind az átváltás `atvaltas_tabla.tsv`-ben álló sorai: a régi, eggyel elcsúszott Károli-vers esett ki); M2 3 → 7 (az átváltás és a címketábla saját táblái, naplón kívül); M4 7 → 11 (a négy új lánc vak mintája más helyen áll: `vak/`, `MERES.md`); M5 szórend 8436 → 8440 (H3053/2, H6419/7: a jel helye miatt mást lát szópárnak; H3334/4: a két tanús kivételcsere, ugyanazon a kulcson).

## 6. Tesztek, az alaphoz mérve
A mért kör 128 tesztfájl (a közös zárólista kiválasztója szerint, a beolvasztó tesztjei külön: mind a 141 zöld). 97 átment, 31 bukott. A 31-ből 23 fájl bukó esetei a C-beírt alapon ugyanígy buknak; a többi új tétele:

| teszt | új bukó eset | ok |
|---|---|---|
| `bdb_jelolt/teszt_bont.py` | `test_a_javitott_alak_a_tablaban_all`, `test_a_nyitott_cserek_a_mai_alakkal_allnak`, `test_a_nyitott_magyar_cserek_a_mai_alakkal_allnak` | várt érték: 12 nyitott hely rögzített „mai alakja” (H3963, H6133, H6285, H8089, H8611, H3372, H8312, H6307); 11-nél csak a jel helye más, a H6307-nél a visszavont „[…]” |
| `teszt_bdb_egyreteg.py` | `test_a_betujavitas_a_szovegben_all`, `test_a_rafe_maqqef_a_szovegben_all`, `test_h8611_a_nyers_szorend_all` | várt érték: ugyanez (H6133, H8611), és 10 rafe-hely környezete a `nyitott_rafe.tsv`-ben |
| `teszt_bdb_zaras.py` | `test_ir_ketszer_futtatva_nem_duplikal`, `test_lista_alkalmazva`, `test_rv_av_kezi_javitasok`, `test_szellem_tabla_nagybetus_helyei` | várt érték: a rögzített szöveg a régi jelhelyet írja (H5307, H5117, H3847, H8033: „׳י” helyett „י׳”) |
| `olvaso_szerver/teszt_angol_javitott.py` | `test_a_javitasok_az_angol_szovegben` | várt érték: H6133, ugyanaz a hely |
| `lapgen/tesztek/teszt_alaklista_glossza.py` | `test_nev_szerinti_kivetel_a_regi_kimenet` | a H3334 kódbeli kivételét keresi, amely döntés szerint adatba került; a cím a kártyán megjelenik |

**Ez 12 eset: a várt értékük elavult.** Rajtuk kívül:
- `lapgen/tesztek/teszt_szotar_javitas.py`, `test_minden_sor_egyszer_illeszkedik` (H0558) és `teszt_bdb_vers_jelentes.py`, `test_javitasok_szama_a_teljes_tablan` (H8206): valódi hiba volt, javítva (7. pont); a végleges futáson a `teszt_szotar_javitas.py` zöld, a `teszt_bdb_vers_jelentes.py`-ből csak az alapon is bukó `test_karoli_f85_es_tahot` maradt (a C-n még kettő bukott).
- `teszt_elszamolas.py`: a most született listafájlok nincsenek besorolva; a beírás után a közös nyilvántartásban frissítendő, mint a C-nél.
- `teszt_push_elott.py`, egy eset (F272): a helyi klónban nincs `origin/main`; a tartalomtól független.
- `teszt_tervor.py`, `test_sema_egyezik_az_adatbazissal`: a C-n is bukik (régebbi adatbázis), nálunk egy második eltéréssel: az `olvaso_elrejt.patch` óta az olvasó a `szotar_hu_javitas` táblát is használja, ezért a tárolt séma frissítendő (`--sema-ment`), amikor a beírás után új adatbázis épül.
- `teszt_bdb_zaras.py` sor–kapu bukásai: a C-n 20 049, a végállapoton 20 101. Az 52 új mindegyike `1_gorog_heber`, és a cella csak a jel helyében tér el: a kapu a javított magyart a javítatlan nyers forráshoz méri, ahogy a C-nél is.

## 7. Útközben javítva, mert a mi cserénk rontotta volna el
- **H8206, 1. jelentés** (`folt/egyes_jel.patch`): a „1. ׳שׁ” → „1. שׁ׳” csere után a példahely-tábla két helye (1Krón 7:15; 7:12) a fejbe esett volna, mert a felismerő az előre összetett „שׁ” betűt nem ismerte. A folttal pontosan ez a két sor áll vissza, más nem változik.
- **H0558/2 javítósora** (`folt/h0558_javitosor.patch`): a hibás alakja a régi jelhelyet hordozta („(׳י volt”), ezért a lapgen megállt volna. A hibás és a javított alak is az új jelhelyet kapta.
- `folt/cimke.patch`: csak a környezete igazodott. `teszt_gerinc.patch`: archívumban; a KI23.5 foltja ugyanazt a tesztet már szigorúbb, név szerinti helyre kötötte, nélküle is zöld.
- A lánc minden írás után újraépíti a származtatott táblákat, mert a négy szám az alap-commitot is rendereli.

## 8. Nyitott helyek
- Rövidítőjel: 4014 (`csere/rovidites_nyitva.tsv`); „[…]”: 163 (`csere/kieses_nyitva.tsv`); név szerint: `csere/ki23_7_nyitva.tsv` (H3334/8, H8415/10–11, H6340/7, H3051/16, H8130/2, H5265/10, H6808/2, H6307/3); átváltás: 58 sor (`atvaltas_nyitott.tsv`), ebből 3 Károli-vers nélkül; H3823/3, H0269/35, H4671/7, H8382/5.
- **A négy lapra eső, nem írható helyek** (`LAP_NEVSOR.md`, `lap_nevsor.tsv`), zárójelben a motívum szavain: HAMART-001 266 (38), ISTENTISZT-001 654 (60), TEREMT-001 10 (10), ANTROP-001 87 (23). A 8 korábban téves sorból a H6440 esik lapra (HAMART-001, említett szó), és az javítva van.

## 9. Kérdés a kapitánynak
**A várt értékek foltja:** 12 eset azért bukik, mert a teszt a csere előtti állapotot rögzíti (6. pont). Elkészüljön-e a KI23.5 `tesztek_varthato.patch`-ének mintájára, soronként igazolva, vagy a zárólista név szerinti kivételként kezelje? Javaslat: folt, mert a főpróba kapuja a többletet bukottnak veszi. A tesztekhez nem nyúltam.

## 10. Leletek másnak (nem munka)
- A közös `zarolista.py` `bdb_jel` lánca még a régi sorrendet írja, a rövidítőjelek listáját nem ismeri, a kieséslánc nevét `kieses`-nek veszi (nálunk `ki23_7k`), és a kivezetett `teszt_gerinc.patch`-et kéri: a KI23.27 előtt igazítandó.
- H3334: a kézi szakaszcím adatból most a kártyán is megjelenik („szűkös, szorongatott…”), előtte a kártya „köt vagy felköt”-et írt; a négy lap szava nem.

## 11. Nem ellenőrzött
- Lap nem készült, a zárólista nem futott. A négy szám nem mérhető soraiból csak a „romlott” jelűeket néztem meg egyenként.
- Független Opus-kör ezekre a listákra nem futott.

*Proveniencia: scope=a teljes BDB, angol és magyar | forras=ujrafuttat.sh (veg3), meres7.py (zarolista.py@894f6db08), lap_nevsor.py, x11_erintett.py | ts=2026-12-26*

---

# Az előkészítés jelentése (2026-12-23–25)

**Mért: az átváltás 240 táblasort javít (a terv 171-et írt); a biztos hiba 32 → 5 (csak a lovas helyek), a kétértelmű 232 → 48, a „nincs ilyen vers” jel Károli-páros helyen 22 → 0. A jeleknél 20 796 hely írható tanúval, 15 348 név szerint nyitva.**

## F241 KI23.7 — írás nélküli előkészítés (claude-opus-5-6, 2026-12-23)
Alap: `refs/mentes/f241-ki23-9-bdb` (`2a50d003b`). Tábla, konkordancia és kód nem változott; minden próba másolaton futott. A számokat a mappa szkriptjei állítják elő, a listák első sorában a bemenetek hash-ével.

### 1. A héber versszámok (D80)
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

### 2. Jelek és kivételek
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

### 3. Kérdések a kapitánynak
1. Elfogadod a 240 soros mércét, vagyis a B csoportot és a hatodik kivételt (H1980)? Javaslat: igen.
2. Ki viszi be a `mero.patch`-et? Az `eszkozok/azonossag/` nem írható a KI23.7-ben. Javaslat: a KI23.9, mert ott romlott el.
3. Bővül-e a KI23.7 írhatója a beolvasztó `belso_fejek` javításával? Javaslat: igen, teszttel.
4. Elég-e a rövidítőjelnél a címszó mint tanú (a beolvasztó mai tanúi közt nincs ilyen)? Javaslat: külön alaki osztály, a vak minta alapján.
5. A H1802, H3051, H3334 és H0423 egy tanús sorait a VPS-en lévő Sefaria-szöveggel megnézzük-e? Javaslat: igen, a beírás előtt.
6. Hol álljon a H3334 kézi címe és a H7451 kézi igazolása? Javaslat: mindkettő a `szotar_szakasz_cimke.tsv` mintájára adatba, addig a kód marad.
7. A H2398, H6045, H3254 és az öt új hiányjel mehet-e a KI23.5 listájára? Javaslat: igen.

### 4. Kérdések a szerkesztőnek
1. Két héber szónál (a „mélység”, H8415, és a H6340) a szócikk végére a következő szócikkek utalója csúszott át; ezt a lap ma elrejti. Töröljük végleg a szótár szövegéből, vagy maradjon benne, elrejtve? (Javaslat: maradjon elrejtve, amíg az angol szöveg is hordozza.)
2. Sok helyen egy kettőzött vessző vagy üres zárójel mutatja, hogy a forrásból kiesett egy szó, és a lap ezt ma nyomtalanul eltünteti. Kapjanak ezek a helyek is „[…]” jelet, ahol a kiesés igazolható? (Javaslat: igen, de csak igazolt helyen.)
