# F241-KU28.7: a Sefariával igazolt BDB-javítások beírása

**Mért lelet: a `tart` listán 8787 javítássorból (angol 5082, magyar 3705) a várt beírás 7503, az elutasított 1284; a 7509-es első írásban 2 javítás hibás zárójelet tett a szövegbe.**

*proveniencia: scope=claude/f241-ku28-7-beiras, próba-másolaton és listán mérve | forras=lista.py, ellenoriz.py, teszt_bont.py, teszt_bdb_vers_jelentes.py, elutasitott.tsv | ts=2026-12-30*

## Beírva (a zaras.sh tölti ki a naplóból)
{{BEIRT}}

## A zaras.sh lépései
```
{{ZARAS}}
```

## Kihagyva a listából (`kihagyott.tsv`, `tart` változat)
- Angol 451: nincs megnézhető igehely 125, maqqéf-vesztés 93, kódtöredék 85, átfedés 49, ékezet-eltérés 36, ellenőr 18, szám-törlés 13, összetapad 11, egyéb 21.
- Magyar 579: a régi alak nem pontosan egyszer 422, nem csak héber/szám/könyvnév 133, már beírva 11, tiltólista 8, élő sor tanúja 4, elutasított sorra épül 1.
- Elutasított 1284: `regi_proba_nem_eldontheto` 1171 (angol 610, magyar 561; a régi alak ott áll a megnézett versben), `mert_par` 113 (magyar). Kizárva marad.
- 51 javítás angolja beíródik, a magyar párja nem (elutasítva); ott a két nyelv eltér, pótolandó. (Az ellenőr 52-t mondott.)

## Kivéve ebben a körben
- Rossz pontozás (olvasás): L01947, L11786, L01371.
- L10547 (H5414 61): a `(Ges^§ 53u)` fölös nyitó zárójele elvette a 61. sor `zarojel` jelét (K1); a Sefaria: `(or Qal pass. Ges§ 53 u)`. Ez volt a 10 utómérés-bukás egyetlen oka.
- L03473 (H1980 21): fölös záró zárójel (`a diminishing);`).
- Valószínűleg helyes, de gátló kapu bukik rajtuk (`ellenoriz.py`): L00941, L02516, L10909 (50. szabály, névlista), L11041 (49. szabály, „Jonah 2Kin”). A névlista bővítése döntés.

## Elutasítás-vizsgálat (független ellenőr, két 60-as olvasat)
- Elutasított angol: 58 jó / 2 nem tökéletes / 0 rossz. Átengedett angol: 58 / 2 / 0.

## Nyitott, döntést kér
1. `teszt_bont.py`: 45 javítás felülírja a 2026-12-22-i napló javított alakját (a `FELULIRT` listát kellene bővíteni), az L11902 (H5973) pedig egy nyitott magyar helyet. A javítások a Sefaria szerint helyesek. `bash zaras.sh tart`: maradnak, a 2 teszt piros. `bash zaras.sh kivesz`: a 46 kikerül (angol 5036, magyar 3657, beírás 7409).
2. `teszt_bdb_vers_jelentes.py`: a `REGI_OSZLOPOK_SHA256` rögzített érték az adatváltozástól elavul; a teszt megjegyzése szerint az újrageneráláskor naplóval együtt frissítendő. Nem nyúltam hozzá.
3. A CI ezt a két tesztet a munkafolyamat-fájl szerint nem futtatja; helyben pirosak.
4. Lapot és `pardes.db`-t nem generáltam.

## Korlát
A tanú a Sefaria-BDB: a Sefaria saját hibáit semmi nem méri, nyomtatott BDB-t nem láttunk. A 3000 körüli magyar sort senki nem olvasta el. A pontozás eltérése a gépi tanún nem bukik.
