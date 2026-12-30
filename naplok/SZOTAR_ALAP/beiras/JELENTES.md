# F241-KU28.7: a Sefariával igazolt BDB-javítások beírása

**Mért lelet: 8692 benyújtott javítássorból (angol 5035, magyar 3657) 7408 él, 1284 elutasítva; a független ellenőr a 7409 első beírásból 2 megkettőzött idézetet (4 cella) és 2 kisebb hibát talált, ezek javítva; a beírás a versfeloldásban egy hibát okozott volna (H1697: két vers egy helyesen visszaírt „Micah” miatt elcsúszott), ennek az oka javítva.**

*proveniencia: scope=claude/f241-ku28-7-beiras, a beírt adaton mérve | forras=lista.py, ellenoriz.py, teszt_bont.py, teszt_bdb_vers_jelentes.py, elutasitott.tsv, naplo.tsv | ts=2026-12-30*

## Beírva (élő csere a naplóban, a javítókör után)
| fajta | angol | magyar |
|---|---|---|
| szorend | 936 | 897 |
| egyeb | 1557 | 681 |
| betucsere | 671 | 601 |
| rovidites_jel | 633 | 481 |
| kotojel | 564 | 297 |
| kieses | 64 | 26 |
| összesen | 4425 | 2983 |

## Az első beírás futásai (zaras.sh; írás előtti commit a8215885d)
Próba és írás: csere 7409, elutasított 1284. Utómérés RENDBEN; `ellenoriz.py` SÉRTÉS 0; adatvédelem 28 lépés, 0 bukott; `teszt_beolvaszto` 156 teszt, 0 hiba; független összevetés RENDBEN 0.

## Javítókör (a független ellenőr leletei, 2026-12-30)
- L01620 (H0875, Én 4:15) és L09013 (H4693, Mik 7:12): a javaslat a teljes verset adta, a jelzés csak a fordított idézet elejét fedte, a maradék öt szó bent maradt. Angol és magyar visszavonva, bővített tartománnyal újra beírva.
- L08801 (H4605, csak angol): a Sefariában is álló hivatkozást törölte; visszavonva, új csere nincs (`kizar.tsv`). L10179 (H5251, Zsolt 60:6): a kihagyásjel a rövidítés elé került, két nyelven.
- Kapu a 2. adag elé: `szures.py` `kettozes` (teszt: `teszt_szures.py`). A beírt 7409 cserén csak a két rossz helyet fogja; a jó L07931-et (H4150) nem, mert a kettős szó a Sefariában is áll. A teljes medencén még 8 fogás: 6 a beolvasztón amúgy is elbukott, 2 maqqéfvesztés; mind a 8 valódi kettőzés volna.
- „Micah”: a listakészítő nem ismerte ezt az alakot, ezért a Mikeás-versek helyett az előző könyvet nézette meg (256 beírt sor próbája érintett). A helyes verssel újrapróbálva 7 sor (L03513 három, L08413 és L11094 két-két cellája) „nem eldönthető” volna; a Sefaria-idézettel összeolvasva mind jó, bent marad. A listakészítő javítva; két addig kint lévő javítás (L10059, L17523) így a 2. adagba kerülhet.
- Az `eredmeny.tsv` és a `kihagyott.tsv` az első lista a fenti négy sor javításával; a mai `lista.py` ezen felül a 6 kettőzőt kihagyja és a két Mikeás-sort hozza.
- Az ellenőr magyar mintája: 70-ből 69 jó, 1 javít, de nem tökéletes (L00640), 0 rontás. Néhány rövidítés pontozása (pl. `כְּח׳`) a Sefariában nem áll: ott csak a mássalhangzó igazolt.

## Kihagyva az első listából (a számok a `tart` változaté, a `kivesz` további 46 javítást vesz ki)
- Angol 451: nincs megnézhető igehely 125, maqqéf-vesztés 93, kódtöredék 85, átfedés 49, ékezet-eltérés 36, ellenőr 18, szám-törlés 13, összetapad 11, egyéb 21.
- Magyar 579: a régi alak nem pontosan egyszer 422, nem csak héber/szám/könyvnév 133, már beírva 11, tiltólista 8, élő sor tanúja 4, elutasított sorra épül 1.
- Elutasított 1284: `regi_proba_nem_eldontheto` 1171 (angol 610, magyar 561; a régi alak ott áll a megnézett versben), `mert_par` 113 (magyar). Kizárva marad. (Két 60-as olvasat: az elutasított és az átengedett angolból is 58 jó, 2 nem tökéletes, 0 rossz.)
- 51 javítás angolja beíródik, a magyar párja nem (elutasítva); ott a két nyelv eltér, pótolandó. (Az ellenőr 52-t mondott.)

## Kivéve ebben a körben
- Rossz pontozás (olvasás): L01947, L11786, L01371.
- L10547 (H5414 61): a `(Ges^§ 53u)` fölös nyitó zárójele elvette a 61. sor `zarojel` jelét (K1); a Sefaria: `(or Qal pass. Ges§ 53 u)`. Ez volt a 10 utómérés-bukás egyetlen oka.
- L03473 (H1980 21): fölös záró zárójel (`a diminishing);`).
- Valószínűleg helyes, de gátló kapu bukik rajtuk (`ellenoriz.py`): L00941, L02516, L10909 (50. szabály, névlista), L11041 (49. szabály, „Jonah 2Kin”). A névlista bővítése döntés.

## A származtatott táblák
- A három táblát (`bdb_szakasz_hu`, `bdb_vers_jelentes`, `vers_szabaly_pont`) az írás előtti fejen (a8215885d) újragenerálva a proveniencia dátumát leszámítva 0 sor tér el a commitolttól; a mai eltérés tehát csak a két bemenő tábla cseréiből jön.
- `bdb_vers_jelentes`: tartalomban egy sor változott, H4264 „Gen 33:816” → 1Móz 33:8 (addig nem létező vers). `vers_szabaly_pont`: tartalomban 0 sor.
- Hiba és javítása: a H1697-ben a „Micah; Zeph 1:1” → „Micah 1:1; Zeph 1:1” csere után a könyv nélküli párosítás a Hóseás 1:1-et Jóel 1:1-re, a Jóel 1:1-et Mikeás 1:1-re tette. A párosítás most előbb a könyvet is nézi (`_hivatkozas_opkodok`, teszttel); a régi szövegen ez 0 sort változtat.

## Rögzített tesztértékek
- 14 korábban nyitott magyar hely (pl. „הָרִים,;”) a javítással rendeződött: `teszt_bdb_nyitott_seged.py` KU287.
- 54 nyitott rafé-hely (`nyitott_rafe.tsv`) és három rögzített alak (H4634 két helyen, H3588; `teszt_bdb_egyreteg.py`) szintén rendeződött; a zárószkript ezt a tesztet nem futtatta.
- `REGI_OSZLOPOK_SHA256` naplóval frissítve (egy tartalmi sor, a többi a dátum).
- `teszt_bdb_folytatas.py` test_zart_lista: nyolc olvasott folytatássor belseje javult; az ítélet tárgya (az előző sor vége, a sor eleje) betűre azonos, ezért csak a `szoveg_hash` frissült.
- `teszt_folt_szamlalo.py` zárójel-kivétel: 15 szócikk páratlan zárójele a Sefaria szerint helyreállt (soronként megnézve), a 15 elavult kivétel törölve (`adat/hibaok_kivetel.tsv`). A számláló 513-ról 497-re csökkent, új páratlan nincs; az `adat/hibaokok.tsv` `utana` értéke még 513.
- `teszt_olvaso_pilot.py` test_d2_szo_lap_egyezes: nem adathiba és nem rögzített érték; a fő munkafa régi `pardes.db`-jével vet össze. A H7225 és a H0430 cseréit a db szövegére téve az egyezés teljes, tehát a db újraépítése után zöld.

## Kint maradt
- 46 javítás, amely a 2026-12-22-i napló javított alakját írná felül (`kizar.tsv`: `teszt_minta`); a Sefaria szerint helyesek, a 2. adag „végleg kint” listájára mennek.
- Lapot és `pardes.db`-t nem generáltam.

## Korlát
A tanú a Sefaria-BDB: a Sefaria saját hibáit semmi nem méri, nyomtatott BDB-t nem láttunk. A 3000 körüli magyar sort senki nem olvasta el. A pontozás eltérése a gépi tanún nem bukik.
