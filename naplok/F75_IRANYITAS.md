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

- **A TL1.1 és a TG1.1 bent van** (#1470, #1471; ellenőri jelentés: `naplok/ELLENOR_F75_TL1-1.md`, `naplok/ELLENOR_F75_TG1-1.md`). A regiszter 1660 → 1663 hivatkozás: régi nem veszett el, a három új (1Móz 3:1, 3:10, 3:11) helyes; a 2. kapitány elfogadta.
- **A TZ1 listájára:** az E8 mintáin kívül 17 régi versalak maradt a tanulmányokban („1Mózes N” 5, „Gen N:N” 12 helyen); a tételes lista az `ELLENOR_F75_TG1-1.md` 2. kérdésénél.
- A helyi gazdabriefek a session-jegyzetmappában: `BRIEF_TL1-TG1.md`; a TD1.1, a TD2.1 és a TK1.1 lezárult.
- Ötórás keret: 80% fölött nincs új indítás.

## A kapitánycsere

1. Az utód készenlétben olvas, és semmit nem indít, ír, pushol vagy merge-el az előd „ÁTVESZED” üzenetéig. Az üzenet megadja az élő PR-okat, az ellenőr eredményét és a futó gazdát.
2. A csere pillanatában az előd a TL1.1/TG1.1 gazdájának megírja az új címzettet; a felhős sessionök nem írnak vissza, azokat az utód olvassa.
3. Az utód első dolga a szerkesztőtől kérni az indítási szót a saját sessionjében, mert az app csak így enged új menetet indítani.
4. Az előd sessionjét, munkafáit és a gazdákét az utód nem archiválja és nem takarítja a szerkesztő szava nélkül.

**A következő lépések sorrendje:** a szerkesztő indítási szava után a felhőben, legfeljebb négy egyszerre: TM1.1, TM1.2, TM1.4, TM1.5, TM1.3, TG2.1, TM2.1–TM2.7, TM5.1, TM5.2; helyben, legfeljebb kettő: TM4.1, TM3.1–TM3.3. Végül az ellenőrkörök és a TZ1.

**Tanulság:** a kapu és a push két külön hívás; a kapu kimenetét szűrő csővezeték elnyeli a kilépési kódot.
