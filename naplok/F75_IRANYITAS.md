# F75: a tanulmány-szál irányítása és kapitány-átadó

*Kelt: 2026-12-23 13:20. Írta: a tanulmány-szál 1. kapitánya (`claude-opus-5-6`), 303 ezer tokennél. A cseréről a szerkesztő szól. Az állás a tábláé (`adat/terv_lepesek.tsv`, 75-ös szál), a rend a tervé (`naplok/F75_TERV_2026-12-23.md`, a 0. szakasz az irányadó); itt csak az áll, ami azokban nincs.*

## Felhatalmazás

- A szerkesztő, 2026-12-23: „Igen, induljon a 22 task így, egy új kapitány irányitása alatt”; a külön sessionökre, a későbbi hullámokra és a felhőre: „Igen, indítsd mindet”.
- Az app csak a szerkesztő itteni szava után enged sessiont indítani, vagy a saját sessionök végét jelző fordulóban. Másik session vagy háttérfeladat indította fordulóban elutasít. Egy új kapitánynak a szerkesztőtől újra kell kérnie az indítási szót.

## Nyitott, a szerkesztőre vár (TS1)

Az öt vitás értelmezés (DT1239–DT1243) íve 13:00-kor eléje került: `naplok/TANULMANY_JAVITAS_T0.md`, 1. oldal. Válasz még nincs. A 3. kérdéssel együtt kérdeztem: az 1Móz 1:2–2:3 három sora ugyanazt a téves *bará*-állítást ismétli, az auditban nincs benne; a „mind az ajánlás szerint” ezt is a TM3.3 hatókörébe veszi. A TM3.1–TM3.3 és a TM4.1 a válaszra vár.

## A nevesített tanítók kikerülnek (a szerkesztő, 2026-12-23)

„Változás: A tanitókat - ahogy a lexikon cikkból is kivesszük”. Előzmény: a lexikonlapon 2026-11-08 óta nincs nevesített tanítói rész (DT643, DT1034). Ugyanaz a határ áll itt is:

1. **Ki kerül ki:** a `sablonok/PaRDeS_tanitok_lista.md` minden neve (Prince, Hagin, Copeland, Capps, Wigglesworth, Osborn és a többiek), a tanításuk ismertetése, a rájuk mutató forrássor, a keresési napló, a hiányjelzés és a „nyitott kérdés” is. Név nélkül, átfogalmazva sem marad bent a tanításuk.
2. **Ki marad:** a szövegmagyarázók és tudósok (Wenham, Westermann, Hamilton, Kidner stb.), a rabbinikus és az egyházatyai hangok, Kálvin, Luther.
3. **Az Alkalmazás pont nem maradhat üres.** Ahol az egész a tanítóra épült, a sablon alapértelmezése lép be: a három záró kérdésre a tanulmány saját Peshat/Remez/Drash/Sod megállapításaiból jön rövid válasz, új értelmezés nélkül. Ahol marad saját szöveg, ott csak törlés van.
4. **Vitás pontnál** a tanító nem képviselő. Ha más képviselőnek nincs forrása: „képviselő nem azonosítva”.
5. A korábbi verziósorok (történet) változatlanok; az új verziósor megnevezi a kivételt. A menetnapló felsorolja a törölt helyeket sorszámmal.
6. **Ellenőrzés:** a lista neveire futtatott keresés a tanulmányban a verziósorokon kívül 0 találat.

Érintett 20 tanulmány: a 16-ból 14 (az `1Moz_16` és az `1Moz_2v8-25` nem), ezeket a saját menetük végzi el; és hat olyan, amelyhez a terv nem nyúlt, ezek a TM5 taskjai:

| Task | Tanulmány | Mit kíván | Függ |
|---|---|---|---|
| TM5.1 | `genezis/1Moz_12v1-20_bovitett.md` | az Alkalmazás három tanítóra épül: új, saját válaszok | TG1.1 |
| TM5.2 | `genezis/1Moz_3v7-24_bovitett.md` | tanítói rész ki; ha az Alkalmazás kiürül, saját válasz | TG1.1 |
| TM5.3 | `genezis/1Moz_3v1-6_bovitett.md` | tanítói rész ki; ha az Alkalmazás kiürül, saját válasz | TG1.1 |
| TM5.4 | `ujszovetseg/Rom_8v10_bovitett.md` | az Alkalmazás Prince-re épül: új, saját válaszok | TL1.1 |
| TM5.5 | `genezis/1Moz_7v1-24_bovitett.md` és `genezis/1Moz_8v1-22_bovitett.md` | egy-egy „nyitott kérdés” sor törlése | TL1.1 |

Írható: a tanulmány, a `naplok/TANULMANY_JAVITAS_TM5-<n>.md`, a `dontesek/uj/<ágnév>.md`; az ellenőr jelentése `naplok/ELLENOR_F75_TM5-<n>.md`. Opus, medium, felhő.

A **TG2.1** ugyanezt a sablonoldalon végzi el: a 2. sablon Alkalmazás pontjából kikerül a nevesített tanítói lehetőség és az ötlépéses keresési módszer, a `PaRDeS_gyorsreferencia.md` két megfelelő helye is; a saját megállapításokból adott válasz marad az egyetlen út. A tanítói lista archiválása és a 4. sablon hivatkozása a TG2.1 naplójába kerül, utófeladatként.

## A menetek indításakor kötelező kiegészítés

Az indító prompt erre a szakaszra mutasson.

| Task | Amit a terv nem tud |
|---|---|
| TM1.2 (1Móz 14) | A krisztofánia-olvasat mellől Derek Prince kikerül (fent, 4. pont), ezért a T0 5. esetének Prince-t említő kész mondata nem használható: a „képviselő nem azonosítva” alak marad belőle. A Sod nem változik. Ha a szerkesztő az 5. kérdésre mást mond, az külön kis menet. |
| TM2.2 (1Móz 10–11) | Walton nem az etiológiai oldal képviselője (forráslap 4d). A név a forrás szerinti helyre kerül; az etiológiai oldalé Greenstein. A „hetven nép” szó szerinti oldalának nincs modern képviselője: ezt ki kell mondani. |
| TM2.4 (1Móz 5) | A „főként népszerű, nem akadémiai irodalomban” megszorítás nem áll meg (forráslap 6). Westermann és Hamilton elutasítása nem igazolt: a nevük csak akkor maradhat, ha forrás kerül mellé. |
| TM2.1 (1Móz 4) | Westermann jelképes Nód-olvasata nem igazolt (forráslap 3b). |
| TM2.3 (1Móz 13) | A „fent idézett református igehirdetői hagyomány” visszautalás üres; a 2Krón 1:9 mint bizonyíték nem igazolt (forráslap 5). |
| TM4.1 (1Móz 9:1-17) | Wenham és Westermann a rossz oldalon áll; a cáfolat másodlagos forrás (Stander), ezt jelölni kell. Az Ágoston-hivatkozás sérült (170. sor): csak naplózandó. |
| minden TM | A másodlagos forrást a szöveg is másodlagosként nevezi meg. A döntés-helyőrző a terv betűje; ha az E26 foglaltnak jelzi, a kétszerezett betű (pl. `gg`). |

## A felhő, mért tények (TK1.1, 2026-12-23)

- Innen indítható: `start_session`, `target: "cloud"`. A modell `claude-opus-5-6` volt; a session a környezet adta ágnéven dolgozott (`claude/youthful-meitner-8cb96x`), nem `claude/f75-…` néven.
- A PR-t maga megnyitotta. A teljes kapu kb. 7 perc.
- Innen kap üzenetet, de vissza nem tud írni (HTTP 401). A kérdését és az eredményét a `mcp__claude-code-remote__list_events` adja; a session-azonosító a fordulóvégi jelzésben áll.

## Folyamatban

- **TL1.1** (`claude/f75-tl1-1`, fej `4a014170c`): a kód kész, a kapitány átnézte; független ellenőr fut, a jelentése a `naplok/ELLENOR_F75_TL1-1.md`-be kerül. Utána ugyanaz a gazda viszi a TG1.1-et.
- A helyi gazdabriefek a session-jegyzetmappában: `BRIEF_TL1-TG1.md`; a TD1.1 és a TD2.1 lezárult.
- Ötórás keret: 80% fölött nincs új indítás.
