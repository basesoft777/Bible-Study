# KJV-versek pótlása az olvasó adatbázisában (2026-12-28)

**A szerkesztő szava:** „A 17 vers és a 116 felirat bekerül az olvasóba; a BSB-hez nem nyúlok” (a szerkesztő, 2026-12-28, chat): a mért eredmény: mind a 31 102 KJV-vers és a 116 zsoltárfelirat bekerül (kimaradt eddig 133, most 0), és 20 rossz Károli-vers mellett álló KJV-vers a helyére került (12-t ezek közül a független ellenőr talált meg, a Ján 1-ben).

*modell: claude-opus-5-6 · ág: `claude/kjv-versek-potlasa` · alap: `02e6c81a` · brief nélkül, a szerkesztő közvetlen kérésére*

## 1. Mérés: teljes-e a két angol Biblia

| | KJV | BSB |
|---|---|---|
| könyv | 66 | 36 (nincs: 2Sám, Ezsd, Dán, a 27 újszövetségi) |
| vers | 31 102, számozási lyuk és üres vers nélkül, plusz 116 felirat | 21 695 |
| Strong-címke nélküli vers | 3 (Mk 9:43, Luk 6:41, Luk 17:36) | – |

A KJV-Strong réteg a tartalmas héber szavak kb. 97%-át, a görögök kb. 98%-át fedi (a TAHOT, ill. a TAGNT TR-sorai ellen, versenkénti Strong-szám szerint; a hiány egy része eltérő számozás, pl. H1980/H3212). A héber kis szavak szinte mind címke nélkül állnak: H3808 összesen 73, H3605 24, H834 107 címke. **Kis szóra a KJV-ből darabszám vagy hiány nem állítható.** A szűrés kézi szólistával készült, ezért a két arány közelítő.

*proveniencia: scope=66 könyv | forras=KJV_teljes_szoveg.tsv + KJV_Strongs_teljes.tsv + BSB_Strongs.tsv + TAHOT_kivonat.tsv + TAGNT_kivonat.tsv | ts=2026-12-28 | manual: repón kívüli szkript*

## 2. Javítás

- Ok: a `pardes.db` építője a KJV-verset a `Karoli_versmegfeleltetes.tsv`-vel, annak híján azonos számmal helyezte el. A felirat (0. vers), a Károliban összevont vers és az Újszövetség így hely nélkül maradt, 20 vers pedig más tartalmú Károli-vershez került.
- `eszkozok/sqlite_epit.py`: egy közös szabály (`_kjv_cel`) a KJV szövegére és Strong-tábláira; a felirat a Károli-zsoltár 1. verséhez kerül.
- `konkordancia/KJV_karoli_elhelyezes.tsv`: 37 KJV-vers helye szövegösszevetéssel, a Károli-célvers szó szerinti részletével.
- `eszkozok/olvaso_szerver/bibliak.py`: a felirat jelzése „KJV felirat”, nem „KJV 3:0”.
- A közös `Karoli_versmegfeleltetes.tsv` nem változott (más nyitott ágak írják, és a lexikonlapok is olvassák).

Eredmény a teljes próbaépítésen: `kjv` 348 705 → 349 308 sor, `szoveg_kjv` 31 085 → 31 218 sor; a két táblában minden KJV-vers ugyanott áll. Áthelyezve: 1Sám 20:42, 1Kir 22:43, Jób 17:1, Jób 37:1, Péld 12:1, Ézs 64:2, Hós 2:1, Ján 1:39–50, 2Kor 13:13.

KJV-szöveg nélkül maradó Károli-vers: 80 → 9 (Zsolt 51:2, 52:2, 54:2, 60:2; 1Sám 20:43; 1Kir 22:44; Ján 1:39; 3Ján 1:15; Jel 12:18). Ezek szövege a KJV-ben egy szomszédos versben vagy feliratban áll.

*proveniencia: scope=pardes.db teljes építés | forras=eszkozok/sqlite_epit.py --mod teljes, a 2026-12-13-i adatbázissal összevetve | ts=2026-12-28*

## 3. Nem fedi

- Részleges vershatár-eltérés: néhol egy tagmondat a két fordításban szomszédos versben áll (pl. ApCsel 24:2–3, Fil 3:13–14; `naplok/USZ_VERSSZAM/eltolodasok.tsv`). Versszintű elhelyezéssel nem oldható meg.
- A verslap számozás-blokkja a közös versmegfeleltetésből jön: ahol annak nincs sora (pl. 2Kor 13:13, Jób 39:1), a verslap KJV-szavai mellett az eltérő KJV-szám nincs kiírva.
- Az angol cikkek a közös versmegfeleltetést olvasnák, nem ezt a táblát; a cikkíró láncot külön kell rákötni (az N-F114a hiánya ott nyitott marad).
- Az olvasó csak a fő `pardes.db` újraépítése után mutatja a változást.

## 4. Független ellenőrzés (1. kör, 9128fad0)

ELTÉRÉS: 2 tétel

Brief: nincs (a szerkesztő mondata: „KJV-versek pótlása. A 17 vers és a 116 felirat bekerül az olvasóba; a BSB-hez nem nyúlok”) · tartomány: `02e6c81ae..9128fad0d` (HEAD, `claude/kjv-versek-potlasa`) · szint: nem kaptam, `teljes` szerint · CI-jelentés: nem kaptam.

Saját mérőszkriptek (csak olvasnak, `mode=ro`): `C:/Users/bases/.pardes/claude-tmp/claude/s/109951160826/scratchpad/m1.py` … `m6.py`. „Új db” = a munkafa `pardes.db`-je, „régi db” = a fő munkafáé.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `naplok/KJV_VERSEK_POTLASA_2026-12-28.md:5` | kért: `opus`; tényleges: `claude-opus-5-6`. A jelentés és a commit ugyanezt írja. |
| **1. Ján 1:39–50 más tartalmú vers mellett** | **ELTÉRÉS** | `konkordancia/KJV_karoli_elhelyezes.tsv` (hiányzó sorok); `eszkozok/sqlite_epit.py` `_kjv_cel` | `m2.py`, `m3.py` (szótári illeszkedés a szomszéd versekhez), majd a két szöveg elolvasása. A KJV Jhn 1:38 a Károliban két vers (1:38 és 1:39), ezért a KJV 1:39–1:50 (12 vers) az új db-ben is eggyel korábbi Károli-vers mellett áll. Példa: Károli Ján 1:45 „Filep pedig Bethsaidából…” mellett a KJV 1:45 „Philip findeth Nathanael…”. A helyes cél: KJV n → Károli n+1 (n = 39…50); a Károli 1:51 a KJV 1:50 és 1:51 együtt. Az olvasó függvényét futtatva (`m5.py`, `bibliak.fejezet_versek`) a `jel` üres, tehát az olvasó jelzés nélkül, azonos versként mutatja. A Strong-címkék (`kjv` tábla) ugyanígy rossz versnél állnak. A repó ezt már tudta: `naplok/USZ_VERSSZAM/eltolodasok.tsv` U12–U24 („egész vers”, „biztos”), `naplok/USZ_VERSSZAM/jelentes.md` 1. pont. |
| **2. a teszt és a leírás teljességet állít** | **ELTÉRÉS** | `eszkozok/teszt_sqlite_epit.py` `KjvElhelyezes` (docstring, `test_kjv_nelkul_maradt_karoli_versek`, `test_ket_vers_csak_osszevont_karoli_versre_kerul`, a 25-ös sorszám); `naplok/KJV_VERSEK_POTLASA_2026-12-28.md:3` és „Nem fedi” | A docstring szerint minden KJV-vers „azonos tartalmú” Károli-vers mellé kerül; ezt egyik teszt sem méri, és a Ján 1-re hamis. A két zárt halmaz a hibás állapotot rögzíti: javítás után a KJV nélküli versek közé bekerül a Ján 1:39 (8 → 9), az összevontak közé a Ján 1:51 (15 → 16), a tábla 25 → 37 sor. A jelentés 8 rossz helyen álló versről ír; a mérés szerint 20 volt, ebből 12 maradt. A „Nem fedi” ezt nem említi. |
| Kérés: a 25 sor tartalma | OK | `konkordancia/KJV_karoli_elhelyezes.tsv:5-29` | `m1.py`: mind a 25 sornál kiírtam és elolvastam a Károli-verset és a KJV-verset; a tartalom egyezik, a `karoli_szovegresz` mind a 25-ben szó szerint benne van. |
| Kérés: további rossz hely az Ószövetségben és máshol | OK, a Ján 1-en kívül nem találtam | – | `m2.py`–`m4.py`: 31 102 vers ±4 szomszédja fejezethatáron át, továbbá hosszarány; a leképezés végig monoton. Az eltolódás mintája csak a Ján 1-ben jelent meg. A módszer statisztikai: egy-egy magában álló eltérést elnézhet. |
| Részleges vershatár-eltérés (nem hiba, tájékoztató) | OK | – | Azonos szám alatt egy tagmondat a szomszéd versben áll: pl. 1Kir 18:33–34, ApCsel 24:2–3, 2Kor 2:12–13, 5:14–15, 8:13–14, 11:8–9, Ef 3:17–18, Fil 3:13–14 (`m4.py`; ÚSZ-ben a `USZ_VERSSZAM` 35 „részleges” tétele). Versszintű elhelyezéssel nem oldható meg; a „Nem fedi” részbe való. |
| Feliratok | OK | `eszkozok/sqlite_epit.py` `_kjv_cel` | `m2.py`: mind a 116 felirat a Károli-zsoltár 1. verséhez került; a listát elolvastam, a Károli 1. vers mindenhol felirattal kezdődik. |
| `_kjv_jel` | OK | `eszkozok/olvaso_szerver/bibliak.py:138` | `m5.py`: Zsolt 3:1 „KJV felirat”, 3:2 „KJV 3:1”, 66:1 üres, 13:6 „KJV 13:5, 13:6”, Jób 39:1 „KJV 38:39”; mind a 116 felirat helyes jelzést kap. |
| Más fogyasztó | OK | `eszkozok/olvaso_szerver/lekerdezesek.py:431, 1367, 1414, 1418`; `blokkok.py:389` | `grep` a `FROM/JOIN kjv`, `szoveg_kjv`, `kk_lekepezes`, `azonos_feltetelezett` mintákra: csak az olvasó-szerver olvassa a két táblát, az új leképezési módokra senki nem szűr. Az összevont verseknél minden Strong-címke illeszkedik (`m5.py`: 0 elveszett). |
| Verslap, versszám-blokk (tájékoztató) | OK | `eszkozok/olvaso_szerver/blokkok.py:361-368` | `m6.py`: a verslap számozása a `vers_szamozas`-ból jön, amelyet a diff nem érint. A 2Kor 13:13-hoz, Jób 39:1-hez, Préd 12:1-hez, 4Móz 13:1-hez nincs sora, így a verslap „KJV + Strong” blokkja eltérő KJV-vers szavait jelzés nélkül mutatja. A jelentés csak a cikkeket nevezi meg nem fedettként. |
| Jelentés: táblaszámok | OK | `naplok/KJV_VERSEK_POTLASA_2026-12-28.md` 2. | `m1.py`: `kjv` 348 705 → 349 308, `szoveg_kjv` 31 085 → 31 218. `m2.py`: a két tábla minden közös verse azonos helyen (31 215 vers, 0 eltérés); az áthelyezett 8 vers listája egyezik; új: 17 vers + 116 felirat; KJV nélküli Károli-vers 80 → 8, a lista egyezik. |
| Jelentés: a két Biblia teljessége | OK | ugyanott, 1. | `m6.py`: KJV 66 könyv, 31 102 vers, nincs lyuk; címke nélkül Mk 9:43, Luk 6:41, Luk 17:36; BSB 36 könyv, 21 695 vers; H3808 = 73, H3605 = 24, H834 = 107. |
| Jelentés: 97% és 98% Strong-fedés | NEM ELLENŐRIZHETŐ | ugyanott, 1. | Repón kívüli szkript kézi szólistával; nem reprodukálható. A jelentés maga is közelítőnek írja. |
| A BSB érintetlen | OK | – | `git diff --numstat 02e6c81ae..HEAD`: 7 fájl, BSB-fájl vagy BSB-kód nincs köztük. |
| A1 | OK | – | a tábla és a jelentés `manual`, ill. mért forrást jelöl. |
| A2 | ELTÉRÉS nélkül, megjegyzéssel | `NYITOTT_FELADATOK.md:176` (N322) | N322 a Ján 1:51-et is nyitottnak tartja; a jelentés nem hivatkozza (l. 2. tétel). |
| A3–A6 | OK | – | a diffben nincs tanulmány, motívum vagy értelmező réteg. |
| Kötelező 1. (törölt sorok) | OK | – | adatsor nem törlődött; az új db-ből a régihez képest 0 KJV-vers hiányzik (`m2.py`). |
| Kötelező 2. (lefedettség) | OK | – | mind a 31 218 KJV-sor bent van; a helyük a Ján 1-ben hibás (1. tétel). |
| Kötelező 3. (nulla-diff hatóköre) | OK | – | a `Karoli_versmegfeleltetes.tsv` nem változott; ez a cikkekre, a Nave-térképre és a verslap számozására igaz, a `kjv` és `szoveg_kjv` táblára nem. |
| Kötelező 4. (sorszám) | OK | – | `KJV_karoli_elhelyezes.tsv`: 0 → 25 adatsor (új tábla); a bontás a jelentésben: 17 kimaradt + 8 áthelyezett. Más `.tsv` nem változott. |
| Kötelező 5. (⛔) | OK | – | brief nincs; a szerkesztő korlátja (BSB) betartva. |
| CI | NEM ELLENŐRIZHETŐ | – | CI-futás azonosítóját nem kaptam; a teljes kaput és a hosszú tesztet a hívó kérésére nem futtattam. A két tesztfájlt sem futtattam. |
| code-review | OK | – | `medium`, az ágra: lelet nélkül zárt. A Ján 1 hibát nem jelezte. |

Az ELTÉRÉS-ek súlyossági sorrendben:

1. Ján 1:39–50: 12 KJV-vers (szöveg és Strong-címkék) rossz Károli-vers mellett, jelzés nélkül. Javaslat: 12 sor a `KJV_karoli_elhelyezes.tsv`-be (KJV 1:39 → Károli 1:40, …, KJV 1:50 → Károli 1:51). A hiba a diff előtt is megvolt, de a diff épp ezt az osztályt javítja, és teljesnek mondja.
2. A teszt docstringje, zárt halmazai és a jelentés első sora ehhez igazítandó; a „Nem fedi” részbe a részleges vershatár-eltérések és a verslap számozása is beírandó.

**Javítás:** mindkét tétel javítva (12 új sor az elhelyező táblában; a teszt és ez a jelentés igazítva).
