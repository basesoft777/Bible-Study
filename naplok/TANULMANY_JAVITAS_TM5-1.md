Modell: `claude-opus-5-6` (gazda, felhő; a kért modell Opus 5.6, egyezik)

# F75 TM5.1: Alkalmazás-rész és nevesített tanítók törlése három tanulmányból — menetnapló (2026-12-23)

*Ág: `claude/f75-tm5-1`. Alap: a szerkesztő, 2026-12-23: „Igen, indítsd mindet”; „Mehet”. Brief: `naplok/F75_MENET_BRIEF.md`; felülíró: `naplok/F75_IRANYITAS.md` „Tanítók, Alkalmazás, hivatkozható hangok” (DT1244). A három tanulmány a brief hét tiszta tanulmánya közül való: az auditban nincs ELTÉRÉS- vagy RÉSZBEN-soruk. Kereszthivatkozás-naplójuk nincs a `genezis/naplok/` alatt.*

## A leletek

| # | Tanulmány | Lelet | Állapot |
|---|---|---|---|
| 1 | `1Moz_3v1-6` | 6. szakasz: „Alkalmazás és tanítványság”, benne négy nevesített tanító, a forrás-megbízhatósági megjegyzés és a három saját kérdés | javítva: törölve |
| 2 | `1Moz_3v7-24` | 6. szakasz: „Alkalmazás és tanítványság”, a három saját kérdés | javítva: törölve |
| 3 | `1Moz_3v7-24` | 6. szakasz: „Kiegészítő megjegyzés — nevesített tanítói szemszög” alszakasz, benne három nevesített tanító és a tematikus felhasználást ajánló zárómondat | javítva: törölve |
| 4 | `1Moz_12v1-20` | 6. szakasz: „Alkalmazás és tanítványság”, a három saját kérdés | javítva: törölve |
| 5 | `1Moz_12v1-20` | 6. szakasz: „Alkalmazás — nevesített tanítók szemszögéből”, benne három nevesített tanító és a forrásmegjegyzések | javítva: törölve |

**Mérleg: 5 lelet, 5 javítva, 0 meghagyva.** Új mondat a tanulmányokba nem került, csak a verziósor. Új döntés nem született, ezért a `za` helyőrző nem kelt el.

## Törölt helyek (irányítás, 6. pont)

- **`1Moz_3v1-6`, 19 sor:** Derek Prince (*Unbelief Was the Root of the Fall*, *The Sin of Independence*), Kenneth Hagin, Charles Capps, Kenneth Copeland; a Copelandnak tulajdonított „Sátán három hazugsága” forrásjegyzete; a „Saját meglátásokból” három pontja.
- **`1Moz_3v7-24`, 21 sor:** a három saját kérdés; a kiegészítő megjegyzés Kenneth Hagin, Derek Prince és Charles Capps szemszögével, a Capps-forráshiány jegyzetével és a zárómondattal.
- **`1Moz_12v1-20`, 28 sor:** a három saját kérdés; Derek Prince, Kenneth Copeland és Charles Capps szemszöge a forrássorokkal és a keresési jegyzettel.

## Hatásvizsgálat a teljes fájlokon

- **Érv és Sod:** egyik Sod, Drash vagy vitatott pont sem hivatkozik a törölt részre, tehát egy sem dőlt meg. A hivatkozás fordított irányú volt: a tanítói szöveg hivatkozott a Sodra és a Drashra.
- **„Lásd …” hivatkozás:** a törölt részre egyik sem mutat. A 6. szakasz „Vitatott pontok jelzése” sora mindhárom helyen a 3. szakasz meglévő ⚠️ pontjára mutat.
- **Önellenőrző sorok:** a „nevesített képviselők” ott a vitatott pontok tudósait jelenti, ezért maradt.
- **A tanulmány-regiszter** hivatkozás-sora 1678-ról 1657-re csökkent, a törölt részek igehelyeivel (`manual`, az `eszkozok/tanulmany_regiszter.py` kimenete a törlés előtt és után).
- **Keresés a verziósorokon kívül:** a tanítói lista nevei, az „Alkalmazás és tanítványság” és a „képviselő nem azonosítva”: 0 találat (`manual`, szkriptes keresés).

## Észrevett, nem javított (a TZ1 listájára)

- **`1Moz_3v7-24`, 3. szakasz, Sod:** az „asszony magva” „egyetlen, konkrét utódra mutat” kijelentő módban áll, pedig a 3. vitatott pont szerint az egyéni olvasat vitás. A 4. szakaszban a Róm 16:20 ⇒ jele és a „tudatosan visszhangozza” ugyanígy jelzés nélküli.
- **`1Moz_3v7-24`, fájlvégi megjegyzés:** a címe *arummim*-ot ír a 3:7 *erumím* szavára (a TG1.1 naplójában is áll); az „Emberi döntést igényel” bekezdés nyitottnak mutatja a lezárt kérdést.
- **`1Moz_3v1-6`, 6. szakasz:** az élet növényét elrabló kígyó az *Adapa*-mítoszhoz van kötve; a jelenet a Gilgames-eposzé (`manual`, a repóban nincs rá forrás).
- **`1Moz_3v1-6`, záró önellenőrzés:** „0. pont aktiválva (1Móz 5 és 10-11 korábbi tanulmányok alapján)”; ezt a v4 verziósor már helytelennek mondta.
- **7. szakaszok, „Teljes-előfordulás” oszlop:** a számok szó-előfordulások, nem igehelyek, és az oszlop ezt nem mondja ki. Négy szón mérve (szó / igehely): H5175 31 / 28, H4196 401 / 338, H0779 63 / 52, H1288 330 / 289. Az igehelyek: `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5175 | n=28 | ts=2026-12-23T17:13Z`; ugyanígy `strong=H4196 | n=338`, `strong=H0779 | n=52`, `strong=H1288 | n=289`, azonos `ts`. A szó-szám a tábla Strong-jelölésének darabszáma (`manual`).
