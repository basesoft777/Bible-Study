# F75: a tanulmány-szál irányítása és kapitány-átadó

*Kelt: 2026-12-23 13:30. Írta: a tanulmány-szál 1. kapitánya (`claude-opus-5-6`). A csere 400 ezer tokennél (a szerkesztő, 2026-12-23: „Készitsd elő az úk klapitányt készénlétben 400k nálk csere”). Az állás a tábláé (`adat/terv_lepesek.tsv`, 75-ös szál), a rend a tervé (`naplok/F75_TERV_2026-12-23.md`, a 0. szakasz az irányadó); itt csak az áll, ami azokban nincs.*

## Felhatalmazás

- A szerkesztő, 2026-12-23: „Igen, induljon a 22 task így, egy új kapitány irányitása alatt”; a külön sessionökre, a későbbi hullámokra és a felhőre: „Igen, indítsd mindet”.
- Az app csak a szerkesztő itteni szava után enged sessiont indítani, vagy a saját sessionök végét jelző fordulóban. Másik session vagy háttérfeladat indította fordulóban elutasít. Egy új kapitánynak a szerkesztőtől újra kell kérnie az indítási szót.

## A TS1 lezárva (a szerkesztő, 2026-12-23)

Az 1–4. kérdésre: „Mind a négy mehet (Ajánlott)”. Az 5.-re: „csak szövegmagyarázók és tudósok (például Wenham, Westermann), a rabbinikus és az egyházatyai hangokra hivatkozzunk , ha ilyen nincs kihagyjuk az állitást”.

| Menet | Döntés | A kész szöveg helye a `naplok/TANULMANY_JAVITAS_T0.md`-ben |
|---|---|---|
| TM4.1 (1Móz 9:1-17) | feltételes | 1. eset, „Mindenképp” és B |
| TM3.2 (1Móz 15) | marad, projekt-olvasatként jelölve | 2. eset, „Mindenképp” és A |
| TM3.1 (1Móz 1:1) | feltételes, a „soha” állítás javítva | 3. eset, „Mindenképp” és B |
| TM3.3 (1Móz 1:2–2:3) | marad, projekt-olvasatként jelölve, javított számokkal; a három *bará*-mondat is javul (3. eset, „Ugyanez a másik tanulmányban”) | 4. eset, „Mindenképp” és A |
| TM1.2 (1Móz 14) | a Sod marad; a krisztofánia-olvasat állítása kimarad, mert csak tanítói képviselője volt | – |

A T0 kész szövegéből a tanító neve, az Alkalmazás-rész változata és a „képviselő nem azonosítva” alak nem kerül át.

## Tanítók, Alkalmazás, hivatkozható hangok (a szerkesztő, 2026-12-23)

Három mondata: „Változás: A tanitókat - ahogy a lexikon cikkból is kivesszük”; „hagyjuk el az alkalmazás részt is” (a hatókörre: „Mindenhonnan”); „csak szövegmagyarázók és tudósok (például Wenham, Westermann), a rabbinikus és az egyházatyai hangokra hivatkozzunk , ha ilyen nincs kihagyjuk az állitást”. Előzmény: a lexikonlapon 2026-11-08 óta nincs nevesített tanítói rész (DT643, DT1034).

1. **Az „Alkalmazás és tanítványság” rész mind a 23 régi tanulmányból egészében kikerül**, a saját szövegű válaszokkal együtt, és a Tanulmány sablonból is. A rá mutató mondat, címrész („nevesített tanítói alkalmazással”), önellenőrző sor és „nyitott kérdés” is kikerül. A helyére nem kerül semmi.
2. **A nevesített tanítók máshonnan is kikerülnek:** a `sablonok/PaRDeS_tanitok_lista.md` nevei, a tanításuk ismertetése, a forrássoruk és a keresési naplójuk; név nélkül, átfogalmazva sem marad bent.
3. **Hivatkozni csak szövegmagyarázóra, tudósra, rabbinikus vagy egyházatyai hangra lehet.** Ha egy vitás állításnak nincs ilyen, forrással igazolt képviselője, **az állítás kimarad**. A „képviselő nem azonosítva” jelölés ezzel megszűnik (a brief 2. szabálya, a T0 és a forráslap ilyen helyei ennek megfelelően olvasandók). A szervezeti vagy népszerű oldal (pl. Answers in Genesis) nem ilyen hang.
4. Ha a kihagyás a tanulmány egy érvét vagy Sod-állítását megdönti: megállás, kérdés a kapitánynak.
5. A hatókör az audit leletei és a fenti kivétel. A tanulmány többi, tudósra mutató hivatkozását a menet nem ellenőrzi újra.
6. A korábbi verziósorok (történet) változatlanok; az új verziósor megnevezi a kivételt. A menetnapló felsorolja a törölt helyeket. A commit-üzenetbe `TÖRLÉS-SZÁNDÉKOS: …` sor kell (E5).
7. **Ellenőrzés:** a verziósorokon kívül a tanítói lista neveire, az „Alkalmazás és tanítványság”-ra és a „képviselő nem azonosítva”-ra futtatott keresés 0 találat.

A 16 menetes tanulmányban ezt a saját menet végzi el. A hét további tanulmány a TM5: **csak törlés**, ezért egy session többet is vihet; ha új mondat kellene, megáll.

| Task | Tanulmány | Függ |
|---|---|---|
| TM5.1 | `genezis/1Moz_3v1-6_bovitett.md`, `genezis/1Moz_3v7-24_bovitett.md`, `genezis/1Moz_12v1-20_bovitett.md` | TG1.1 |
| TM5.2 | `genezis/1Moz_7v1-24_bovitett.md`, `genezis/1Moz_8v1-22_bovitett.md`, `ujszovetseg/1Thessz_5v23_bovitett.md`, `ujszovetseg/Rom_8v10_bovitett.md` | TG1.1 |

Írható: a tanulmányok, a `naplok/TANULMANY_JAVITAS_TM5-<n>.md`, a `dontesek/uj/<ágnév>.md`; az ellenőr jelentése `naplok/ELLENOR_F75_TM5-<n>.md`. Opus, medium, felhő. Döntésbetű: TM5.1 `za`, TM5.2 `zb`.

A **TG2.1** a 2. sablonból kiveszi az Alkalmazás pontot és a tanítói keresés módszerét, a `PaRDeS_gyorsreferencia.md` megfelelő helyeit is, és a „Vitatott pontok jelzése” ponthoz beírja a 3. szabályt. A tanítói lista archiválása és a 4. sablon hivatkozása a TG2.1 naplójába kerül, utófeladatként. Döntésbetűje `d`: a terv „b” betűje a #74 briefjében már foglalt (E26).

## A menetek indításakor kötelező kiegészítés

Az indító prompt erre a szakaszra mutasson.

| Task | Amit a terv nem tud |
|---|---|
| TM1.2 (1Móz 14) | A krisztofánia-olvasat a „Melkizedek kiléte” pontból és az ismétléséből kikerül, a tudósok olvasata marad. |
| TM2.2 (1Móz 10–11) | Walton nem az etiológiai oldal képviselője, hanem a történeti alapé (forráslap 4d); az etiológiai oldalé Greenstein. Az Answers in Genesis nem használható. A „hetven nép” szó szerinti oldalán Augustinus áll, a saját számával (72–73). |
| TM2.4 (1Móz 5) | A „főként népszerű, nem akadémiai irodalomban” megszorítás nem áll meg (forráslap 6). Westermann és Hamilton elutasítása nem igazolt: ha nincs mellé forrás, az elutasító oldal kimarad. |
| TM2.1 (1Móz 4) | Westermann jelképes Nód-olvasata nem igazolt (forráslap 3b): ha nincs mellé forrás, kimarad. |
| TM2.3 (1Móz 13) | A „fent idézett református igehirdetői hagyomány” visszautalás üres; a 2Krón 1:9 mint bizonyíték nem igazolt (forráslap 5). |
| TM4.1 (1Móz 9:1-17) | Wenham és Westermann a rossz oldalon áll; ezt másodlagos forrás mondja (Stander), jelölni kell. Az Ágoston-hivatkozás sérült (170. sor): csak naplózandó. |
| minden TM | A másodlagos forrást a szöveg is másodlagosként nevezi meg. A döntés-helyőrző a terv betűje; ha az E26 foglaltnak jelzi, a kétszerezett betű (pl. `gg`). |

## A felhő, mért tények (TK1.1, 2026-12-23)

- Innen indítható: `start_session`, `target: "cloud"`. A modell `claude-opus-5-6` volt; a session a környezet adta ágnéven dolgozott (`claude/youthful-meitner-8cb96x`), nem `claude/f75-…` néven.
- A PR-t maga megnyitotta. A teljes kapu kb. 7 perc.
- Innen kap üzenetet, de vissza nem tud írni (HTTP 401). A kérdését és az eredményét a `mcp__claude-code-remote__list_events` adja; a session-azonosító a fordulóvégi jelzésben áll.

## Folyamatban

*Állás: 2026-12-23 17:50, a 2. kapitány átadója.*

- **Bent van:** TL1.1, TG1.1, TM1.1, TM1.4, TM1.5, TM3.1, TM4.1 (#1470, #1471, #1475, #1476, #1473, #1479, #1477), mindegyik független ellenőrrel; a jelentések: `naplok/ELLENOR_F75_*.md`.
- **TM1.2 (#1474, 1Móz 14):** az ellenőr egy tétele és a „kérés nélkül” fordulat a szerkesztő szavára („Mehet”) javítva, `51e0111f7`; a jelentés mentése (`naplok/ELLENOR_F75_02.md`), zöld CI, merge. Az élő állás: `gh pr view 1474`.
- **A második hullám, 13 menet, nem indult el:** az indító szövegek a `naplok/F75_INDITAS_HULLAM2.md`-ben. A szerkesztő a 13-at egyszerre engedte („Mehet”); a terv négyes korlátja erre a hullámra nem áll.
- **Kapitányi döntések:** a regiszter 1660 → 1663 elfogadva; az 1Móz 9:18-29 „Miért Kánaán kap átkot” (c) olvasata képviselő nélkül kimarad; az 1Móz 1:1-ben a Zsid 11:3 görög tagadószava pótolva.
- **A TZ1 listájára:** az E8 mintáin kívül maradt 17 régi versalak (`ELLENOR_F75_TG1-1.md` 2. kérdése); a `tematikus_lezart/Melkizedek_tematikus.md` tanítói hivatkozása és krisztofánia-állítása; a menetnaplók „Észrevett, nem javított” sorai; a H7307 377-es száma az `1Moz_7v1-24`-ben.
- Ötórás keret: 80% fölött nincs új indítás.

## A kapitánycsere

1. A 3. kapitány a szerkesztő maga nyitotta sessionjében indul: az app a másik sessionből indított kapitánynak Remote Control alatt nem enged új sessiont.
2. Első lépése a modell-ellenőrzés, ez a fájl és a `naplok/F75_INDITAS_HULLAM2.md`; utána az élő PR-ok (`gh pr list`), majd a 13 indítás a szerkesztő ottani szavára.
3. **Az ellenőrkör:** egy `fuggetlen-ellenor` (Opus) 3–4 kész PR-t néz, PR-onként külön blokkban. A jelentés PR-onként `naplok/ELLENOR_F75_<menet>.md`, külön commitban a PR ágán, a besorolás a PR kommentjében. Javítás az írónál (a felhős session kap üzenetet), utána a kapitány a különbséget nézi át; új ellenőrkör nincs (F241 D46 4.).
4. **A push-kapu** más session ágára csak akkor enged, ha az ág helyben ki van választva; a helyi gazda ágára a jelentést maga a gazda teszi fel.
5. **A `futtat.py` alapja** mindig a merge-base, nem a mozgó `origin/main` (különben hamis E5). A jelentés-commithoz a teljes kaput nem kell újra futtatni, a CI adja.
6. Merge: `python eszkozok/merge_kesz.py <n>`, háttérben; a CI-t maga várja meg. Az elődök és a gazdák sessionjét, munkafáját a szerkesztő szava nélkül senki nem archiválja és nem takarítja (a VPS-en is áll két munkafa: `~/.pardes/f75-tm3-1`, `~/.pardes/f75-tm4-1`).

**A következő lépések sorrendje:** a #1474 zárása; a 13 menet indítása; ellenőrkörök és beolvasztás; TZ1.

**Tanulság:** a kapu és a push két külön hívás; a kapu kimenetét szűrő csővezeték elnyeli a kilépési kódot.
