Modell: `claude-opus-5-6`. F75 TM2.2, a 8. menet: `genezis/1Moz_10v1-11v32_bovitett.md` — menetnapló (2026-12-23)

*Brief: `naplok/F75_MENET_BRIEF.md`; terv: `naplok/F75_TERV_2026-12-23.md` 9.2; felülíró: `naplok/F75_IRANYITAS.md`; források: `naplok/TANULMANY_JAVITAS_FORRASLAP.md` 4. szakasz. Ág: `claude/f75-tm2-2`. A sorszámok a javítás előtti állapoté (`f24cdf84a`). A tanulmánynak nincs naplója a `genezis/naplok/` alatt.*

## A leletek

| # | Lelet | Forrás | Hely | Állapot |
|---|---|---|---|---|
| 1 | „Hetven nép”: egyik oldalnak sincs megnevezett képviselője | audit, 5. pont (ELTÉRÉS) | 127. sor | **javítva**: Day a jelképes, Augustinus a szó szerinti oldalon, a saját számával (73, pontosabban 72) |
| 2 | Az 1. lelet párja: a Peshat és a Drash a jelképes, hetvenes számot vita-jelzés nélkül állítja | saját keresés a teljes fájlban | 90. és 110. sor | **javítva**: a Peshat vitatottnak jelöli és a 4. pontra utal; a Drashból a „70 nép” kikerült |
| 3 | Nyelvzavar: az egyik oldal név nélkül; Walton a rossz oldalon áll | audit, 5. pont (RÉSZBEN); irányítás, TM2.2 sora | 126. sor | **javítva**: Walton a történeti alap, Greenstein az etiológiai oldal képviselője; a név nélküli „hagyományos/fiatal-föld nézet” kikerült |
| 4 | `Jób 38:41` a Károliban `Jób 39:3` | audit, 3. pont | 121. sor | **javítva** |
| 5 | Az „Alkalmazás és tanítványság” rész és a nevesített tanítók | irányítás, 1–2. szabály | 203–218. sor | **javítva**: az egész rész törölve |
| 6 | Nimród azonosítása, (c) olvasat: „kritikai ellenvetés”, képviselő nélkül | irányítás, 3. szabály | 122. sor | **javítva**: az olvasat törölve, a (d) jele (c) lett |
| 7 | Az önellenőrzés névsora a 3. lelet régi állapotát írja le | a 3. lelet párja | 244. sor | **javítva**: Greenstein, Day és Augustinus is szerepel |

**Mérleg: 7 lelet, 7 javítva, 0 meghagyva.** Döntés: DT-F75n (`dontesek/uj/f75-tm2-2.md`). A Sod nem változott; a kivételek egyetlen érvet vagy Sod-állítást sem döntenek meg.

## Mi változott, és miért

- **1–2. Hetven nép.** A két oldal neve a forráslap 4a. és 4b. pontjából való. Augustinus nem vitázik a jelképes olvasattal, és nem hetvenet számol; a tanulmány mindkettőt kimondja. Modern, a szó szerinti olvasat mellett érvelő képviselőt a forráslap nem talált, ezért ilyet a szöveg nem állít. A „hetvenre szokás számolni” fordulat a forráslap mellékletére épül (Sperber, *Encyclopaedia Judaica*: a 70 a tábla megszámlálásán alapuló hagyomány, a szöveg nem mond összeget).
- **3. Nyelvzavar.** A forráslap 4d. pontja szerint a tanulmány Walton-mondata a forrás ellentéte volt. Az „egyetlen, csodás történelmi esemény” olvasatnak csak szervezeti oldal (Answers in Genesis) a képviselője, ez nem használható; a történeti oldalt ezért Walton szűkebb állítása adja.
- **6. A (c) olvasat** (Nimród mint Sargon és Naram-Szín hagyományának összeolvadása) név nélküli „kritikai ellenvetés” volt. Az irányítás 3. szabálya szerint kimarad, ahogy a TM1.4 (c) olvasata is. Az audit nem jelezte. Más mondat nem épül rá. Vele kikerült a Speiser-azonosítás (Tukulti-Ninurta I) említése is, mert csak a cáfolat tárgyaként állt ott. **A kapitány figyelmébe.**

## Törölt helyek (irányítás, 6. pont)

- 6. szakasz, „Alkalmazás és tanítványság”: a három kérdés-válasz; a „Nevesített tanítói szemszögek” alrész (Derek Prince; Kenneth Copeland a CRI-kritikával; Charles Capps); a „Forráskritikai összegzés”.
- 3. szakasz: a Nimród-azonosítások (c) olvasata; a nyelvzavar pontjában a „hagyományos/fiatal-föld nézet” és a „nem-konkordista irány” mondata.

A korábbi verziósorok változatlanok. A törölt részre mutató „lásd …” nem maradt.

## Lekérdezések

- `lekerdez.py karoli "Jób 39:3"` (a holló-vers): `scope=range:Jób 39:3 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=2 | ts=2026-12-23T17:08Z` (az n a kereszthivatkozásoké)
- `lekerdez.py scan H6718 --szakasz "Jób 39:3"` (a *cajid* ott áll): `scope=range:Jób 39:3 | forras=TAHOT_kivonat.tsv | strong=H6718 | n=1 | ts=2026-12-23T17:10Z`
- `lekerdez.py scan H6718 --szakasz "Jób 38:41"`: `scope=range:Jób 38:41 | forras=TAHOT_kivonat.tsv | strong=H6718 | n=0 | ts=2026-12-23T17:08Z`
- `lekerdez.py karoli "1Móz 46:27"` („hetven lélek”) és `karoli "2Móz 24:1"` („vénei közül hetvenen”): `forras=Karoli_1908.tsv+… | ts=2026-12-23T17:08Z`; mindkét párhuzam áll.
- A 7. szakasz számai szó-előfordulások (nem igehelyek), egységesen; ellenőrizve `scan`-nel (2026-12-23T17:08–17:09Z), az egy eltérés (H0259) a javítókörben javítva.
- A vitatott pontok szövege: `manual`, a forráslap alapján. A négy forrásoldalt ebben a sessionben nem nyitottam meg: a felhő hálózati szabálya nem engedi (403).

## Javítókör (2026-12-23)

Alap: a #1492 kommentje, „Besorolás (a 3. kapitány)”. A sorszámok a `428b487db` állapotéi.

| Pont | Hely | Állapot |
|---|---|---|
| 1. A verziósor a Drashról valótlant állított | 4. sor | **javítva**: „a Peshat erre utal, a Drashból a hetvenes szám kikerült” |
| 2. A *Christian Research Institute* két említése | 126. és 188. sor | **javítva**: mindkettő kikerült, a „felekezeti hovatartozástól függetlenül” is |
| 3. A *cúd* (H6679) bizonyítékai | 123. és 147. sor | **javítva**: az 1Sám 24:11 kikerült; a „jellemzően” helyett: tizenöt igehelyből kilenc emberre irányul, négy állatvadászat |
| 4a. „Négy kereszthivatkozás” | 170. sor | **javítva**: öt |
| 4b. „ziggurat” | 127. sor | **javítva**: „zikkurat”, a sorban mindkétszer |
| 4c. A H0259 száma | 217. sor | **javítva**: 971 |

- **A 3. pont megállási feltétele nem teljesült.** A kilenc igehely (Ez 13:18, 13:20, Péld 6:26, Jer 16:16, Zsolt 140:12, Jób 10:16, JSir 3:52, 4:18, Mik 7:2) az 1Sám 24 nélkül is megvan. A tanulmány csak jelentésmező-rokonságot állít, nem azonos jelentést, ezért a Nimród-érv szűkebb lett, de áll. A két fennmaradó igehely (Jób 39:1, az oroszlán prédája; Józs 9:12, útravaló) egyik csoportba sem került. A besorolás a Károli-szöveg alapján: `manual`.
- A megérintett sorok alaki javítása (D8): `Gen 10:9` → `1Móz 10:9`, a צוד és a שָׂפָה אֶחָת kiejtése, `H259`, `H258` → négyjegyű.
- A 170. sor felsorolása továbbra is négy kapcsolatot nevez meg, a *migdal*–12:2 kimarad belőle; a besorolás csak a számot kérte.

Lekérdezések:
- `scan H6679` (15 igehely, 18 szó-előfordulás): `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H6679 | n=15 | ts=2026-12-23T17:33Z`
- `scan H6658 --szakasz "1Sám 24:12"`: `scope=range:1Sám 24:12 | forras=TAHOT_kivonat.tsv | strong=H6658 | n=1 | ts=2026-12-23T17:33Z`; `scan H6679 --szakasz "1Sám 24:12"`: `scope=range:1Sám 24:12 | forras=TAHOT_kivonat.tsv | strong=H6679 | n=0 | ts=2026-12-23T17:33Z`
- `scan H0259` (740 igehely, 971 szó-előfordulás): `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0259 | n=740 | ts=2026-12-23T17:33Z`

## Észrevett, nem javított

- 3. szakasz, a 10:32 idézete („ezekből váltak ki a népek”) nem a Károli 1908 szövege („ezektől szaporodának el a népek”).
- A 3/d szakasz az 5. és a 6. között áll, előtte kettős elválasztóval; a Szemiramisz-anyag kétszer szerepel.
- Az önellenőrzés utolsó sora a motívumnapló v27→v28 frissítését várja; elavult.

## Ellenőrzés

- A verziósorokon kívül a tanítói lista nevei, az „Alkalmazás” és a „képviselő nem azonosítva”: 0 találat (szkriptes keresés, `manual`).
- A megérintett sorokon E8, E9 és E13: 0 találat; az E12 csak az új verziósor dátumát jelzi, mint a korábbiaknál.
