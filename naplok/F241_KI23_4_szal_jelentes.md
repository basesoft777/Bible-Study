# F241 KI23.4 — a Thayer-lista próbamásolaton (B szál, 2. pont)

**Hibajavítás (ok):** 3341; folt (kézi sor/kivétel): 15

**Mért lelet:** a 3341 csere elutasítás nélkül beíródik, az utómérés `RENDBEN`, az olvasó szövegében 0 romlott hely van. A beírás még nem zárható le: 14 fordítássor `forras_hash`-ét ma nem lehet a naplóval összhangban javítani (3. pont).

`scope=241 KI23.4, eldobható klón, alap ffed6c030 (benne a beolvadt #1511) | forras=naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv, folt/01–14 | ts=2026-12-24`

Gazda: claude-opus-5-6; a foltok kódja: két claude-sonnet-5-6 alágens. Az ágon adattábla nem változott, valódi jegyzéksor nem készült.

## 1. A lista
| Mérce | Eredmény |
|---|---|
| csere / ebből átemelt / alaki / származtatott | 3341 / 1031 / 1895 / 288 |
| változott cella, elutasított sor | 2460, 0 |
| utómérés; Sefaria-archívum nélkül; a BDB-naplóval együtt | mindhárom `RENDBEN` (archívum nélkül 59 egyedi idézet szövege nincs ellenőrizve) |
| szórendsor elfogadó vak ítélettel | 309-ből 309 |
| „[…]” sor, amelynek görög tanúversében a címszó áll | 10-ből 10 |
| név szerint nyitva | 68 (`nyitott_nev_szerint.tsv`) |

- A lista sorai az előkészítés óta nem változtak. A szkript a javítótábla sorszámát most a 4f6b7d45d commitból veszi, mert a KI23.9 BDB-sorokat vett ki ugyanabból a táblából, és a sorszámok elcsúsztak.
- A két listafeltételt a `lista_feltetelek.py` méri.
- A próba lenyomata nem használható a valódi beíráshoz; azt a valódi alapon kell kiszámolni.

## 2. A foltok (`naplok/BEOLVASZTAS/thayer/folt/`)
A beírás commitja után, ebben a sorrendben: `git am --keep-cr naplok/BEOLVASZTAS/thayer/folt/*.patch`. Friss klónban kipróbálva.

| Folt | Tartalom |
|---|---|
| 01 | a lapgen Thayer-normalizálója és a `thayer_proba.py` az archívumba |
| 02 | a javítótábla 708 Thayer-sora kikerül |
| 03 | a 15 beszúrás `beolvasztva` állapotot kap, hogy ne kerüljön be kétszer; a tábla marad, mert az olvasó teljes angol szócikke a nyers forrásból készül |
| 04 | SEMA és jegyzékek |
| 05–07, 11 | a versszámok külön táblája (`adat/thayer_versszam_atvaltas.tsv`), a generátor és az újragenerált tábla: 609 sor változik (589 átváltás, 6 link nélkül, 13 hamis „:1”, 1 hamis Filemon) |
| 08 | a cikk a Károli-számot írja, mellette a Thayerét (463 szakasz) |
| 09 | az olvasó nem nyeli el a „, 3Móz 13:17” alakú hivatkozást: a magyar linkek száma 64075 → 64628 |
| 10 | „A […] helyen a forrásszövegből kiesett egy igehely.” a 72 szócikk végén, egyszer |
| 12 | a jegyzékteszt a `thayer` sorral |
| 13 | a hibaokok új számai és a 15 beszúrás oka (`THAYER-TSV-SZOVEGVESZTES`, 15 → 0) |
| 14 | a hat nyitott szórendhely a számláló tesztjében, az új ok az adatmérőben |

A 07 csak a beírás utáni szöveggel együtt helyes: 14 versszámnál a szöveg és a tábla egyszerre változik.

## 3. Nyitott kérdés: a 14 fordítássor lenyomata
- **A helyzet:** a 15 beszúrásból 14 helyen szóköz került a szöveg elé, ezért a `forras_hash` már nem egyezik. A sorok és az új értékek: `forras_hash_14.tsv`.
- **Ha marad a régi érték:** az `ellenoriz.py` 13. szabálya 14 sértést ad.
- **Ha kézzel átírjuk:** az `utomeres` bukik („a munkafa nem egyezik az alap commit + napló szerinti alakkal”); kipróbálva.
- **Javaslat:** a beolvasztó `forras_hash_potlas` pótló sora, amely ma csak a BDB-láncnál él, a `thayer` profilban is éljen, erre a 14 sorra. A beolvasztó kódjához nem nyúltam.

## 4. Az olvasói összevetés
`scope=17 220 magyar és 17 220 angol szakasz | forras=osszevet_thayer.py --alap ffed6c030 → olvasoi_osszevetes.tsv | ts=2026-12-24`

- Eltérő szakasz: a mai cikkhez képest 295, a mai olvasóhoz képest 1971, az angolban 251.
- Romlott hely: 0. A 102 jelzett hely mindegyike rögzített döntéshez kötött, soronként az okkal: 35 név szerint nyitott, 11 a mai cikk hamis cseréje, 21 csak jelben tér el, 33 a mai cikkel azonos, 1 tartománnyá vont hivatkozás, 1 egy szóval korábban vágott glossza.

## 5. A négy lap nyitott helyei (D98)
`scope=85 nyitott hely (68 szöveg, 11 + 2 versszám, 4 kiírás) × a négy lap szavai | forras=nyitott_negy_lap.py → nyitott_negy_lap.tsv | ts=2026-12-24`

- **A lapok saját görög szavain (gerinc és perem): 0.**
- A kész lapokon máshol említett szavakon 7: G0091 sz9, G2038 sz7, G2007 (HAMART-001); G2250 sz5 (ISTENTISZT-001); G4160 sz20 (HAMART-001, ANTROP-001); G5207 sz9 és sz10 (ISTENTISZT-001, ANTROP-001). A TEREMT-001-en nincs.

## 6. Amit a közös írónak tudnia kell
- A naplónak és a foltoknak egy PR-ban kell bemenniük: a SEMA és az elszámolás a `thayer/naplo.tsv`-re hivatkozik.
- A beírás után a `thayer_szakaszok.tsv` nem generálható újra a nyers forrásból; a `bont.py` ezért nem írja felül.
- A cikkben ki nem írható vagy kettőzve maradó számok: G1096 (Zsolt 68:23, két sor), G2620, G3863, G3886. További 6 helyen a „(Ps. …)” zárójel ugyanazt a számot ismétli; a szótár szövege a D84 3. pontja szerint nem változik.
- A hibaokok maradéka szándékos: 6 szórend, 9 modern szerző vagy műcím, 41 idézőjel, 1 „szóra”.
- Talált, nem javított hiba: a `folt_szamlalo.py --lista` elszáll, mert egy számlálónak nincs leírása; a mai kódban is így van.

## 7. Négy szám és tesztek
`scope=thayer lánc, a beírt és foltozott klón (d707f66a4 alaptartalma) | forras=python eszkozok/azonossag/teszt_azonossag.py --negy-szam thayer | ts=2026-12-24`

| Négy szám | Jó / mérhető | A maradék |
|---|---|---|
| angol | 506/646 | 135 névalak vagy héber szó az angolban változatlan (az angol szöveget nem magyarítjuk), 4 változatlan hivatkozás a törölt „>” mellett, 1 a G4314, ahol az angol „Phm 1:13” a szövegben áll |
| magyar | 3254/3254 | – |
| cikk (lap nélkül) | 3177/3224 | 39 nem mérhető be, 4 helyen a cikk a kettős vesszőt eltünteti, 4 helyen a versszám kiírása változtat a szövegen |
| olvasó | 3201/3341 | ugyanaz a 140, mint az angolnál |

- **A cikk és az olvasó eltérése** 1932-ről 592 szakaszra csökkent: 462 helyen más a szöveg (a kiírt példák mind az új versszám-kiírásból jönnek), 130 további fej-szakasz ma is hiányzik a cikkből (generátorkérdés, régi). A tervsor „1932 → 0” mércéje a versszám-döntés (D84 3.) előtti.
- **A minőségőr mind az öt mércén bukik.** A Thayer részéről:
  - M1: 1 hely, a szándékosan visszavett hamis Filemon (G1487).
  - M2: a foltok táblái (javítótábla, beszúrások, versszámok) naplón kívül változnak; a közös írónak kiegészítő naplót kell melléjük írnia.
  - M3: az ismert görög alakok aránya 88,0299% → 88,0252%; a 15 beszúrás görög szavait gyanítom, nem mértem.
  - M4: a lánc vak mintája a minőségőr alakjában nem készült el; a saját vak ítéletek a `vak/` mappában vannak.
  - M5: 3736 sor; a kiírt példák mind BDB-sorok, a Thayer részét külön nem mértem.

**Tesztek a beírt, foltozott klónon**
`scope=alap ffed6c030 ↔ beírt klón, ugyanazon a gépen | forras=az egyes tesztfájlok, eszkozok/teszt_futtat.py --gyors | ts=2026-12-24`

- **Zöld:** a beolvasztó mind a 116 tesztje; `teszt_minoseg`, `teszt_folt_kapu`, `teszt_folt_szamlalo` (a 14. folttal), `teszt_bont`, `teszt_vers_jelentes`, `teszt_ellenoriz_13`, `teszt_hibaok_szamlalo`; a három új tesztfájl; `kapu_versszam.py --alap` (609 változott sor, rendben).
- **Az alapon is ugyanígy bukik:**
  - az olvasó 9 tesztje: `teszt_angol_javitott` 2, `teszt_olvaso_szerver` 2, `teszt_szokartya_egyseges` 1, `teszt_tervor` 1, `teszt_tetelmerce` 3 (és a jegyzékben álló ismert helyi bukások);
  - `teszt_adatmero`: ugyanaz a 14 állítás;
  - `teszt_lanc`: 1 állítás (17220 a várt 17219 helyett).
- **`teszt_elszamolas`:** az alapon is 4 hiba, de a tárolt sorok eltérése 1789-ről 1868-ra nőtt; a beírás után a tárolt eredményt újra kell futtatni.
- **Korlát:** az olvasó tesztjei a gép 2026-12-13-i adatbázisán futottak, nem a beírt adaton. Az új kódot mérik, a beírt szöveget nem; azt az olvasói összevetés (4. pont) méri. A beírás után az olvasó adatbázisát újra kell építeni, és a teszteket azon futtatni.
- A 14. folt után csak a `teszt_folt_szamlalo` futott újra.

## Zárás
- Kész: a lista, a 14 folt, az összevetés, a négy lap névsora.
- Nyitott: a 3. pont; a független Opus-kör.
- Nem futott: az olvasó tesztjei a beírt adatból épített adatbázison, lapgenerálás, a lapgen tesztjei (a saját `teszt_thayer_versszam.py` kivételével), teljes kapu, CI, `/code-review`.
