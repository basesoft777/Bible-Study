# Munkamenet — a tanulmánytól a lexikon-oldalig

*Készült: F7 (chat-menet, Sonnet), 2026-09-20, a mérés forrása `F7_BRIEF.md` §1.*

## Mire való, mire nem

Ez a fájl az `ATALAKITASI_TERV.md.md` 7. pontjának („Az új munkamenet") 23
lépését rögzíti egy táblában, lépésenként: ki végzi, mi a kimenete, és **ma**
mivel fut. Nem specifikáció-forrás — a lépések tartalmát és sorrendjét a terv
7. pontja adja, ez a fájl csak a mai üzemi állapotot vetíti rá.

**Ami itt NEM szerepel, csak hivatkozásként:** a 4.6 motívum-gate négy kérdése
(azonosság hordozója, negatív kritérium, funkció-különbség, részhalmaz) — l.
`CLAUDE.md`, „Új motívum-ID kiosztása — négy kérdés, kötelezően"; ez a fájl nem
másolja. A kutatási protokoll lépéseinek sorrendje viszont itt áll, a B) szakasz
elején („A kutatási menet sorrendje”; F243: a `CLAUDE.md`-ből áthelyezve).

*Szóhasználat (DT-F26a): a „tanulmány” az igeszakasz-tanulmány (kézi forrás), a
„motívumcikk” a `motivumok/[ID].md`-ből generált nézet.*

## A „ma mivel fut" oszlop értékei

Az oszlop kizárólag három alakot vehet fel:
1. **konkrét, ma létező parancs** — a hivatkozott szkript/cél ma is fut, `test -f`-fel ellenőrizve;
2. **kézi** — a lépés emberi/kutatói munka, nincs is szüksége eszközre;
3. **`F8 — nincs eszköz`** — a terv „végrehajtó" szerepet ír elő, de a hozzá tartozó eszköz (script, subagent, minta) ma nem létezik.

Nem létező eszköz **kizárólag** az `F8 — nincs eszköz`
jelöléssel szerepel — futtathatóként sehol nem áll.

## A) szakasz — tanulmány: a motívum felismerése

| # | Lépés | Ki | Kimenet | Ma mivel fut | Megjegyzés |
|---|---|---|---|---|---|
| A1 💎 | a szakasz feldolgozása, PaRDeS-kifejtés | kutató | tanulmány prózája | kézi | drága modell (l. lent) |
| A2 💎 | 2. pont kulcsszó-táblázata | kutató | kulcsszavak, Strong-számmal | kézi | drága modell |
| A2b 💎 | igehelyenkénti jelölt blokkok: a motívumtól független pontok (jelentéspont, vita, visszhang, versszámozás) | kutató | a tanulmány 4/b. pontjának blokkjai, a fejlécben `motivum: —` | kézi | a blokk alakja, az `üres` szabály és a sorrend: `sablonok/2_PaRDeS_bovitett_sablon.md` 4/b.; a versszámozás az ÓSZ-ben lekérdezésből jön, proveniencia-sorral (F205, DT803) |
| A2c | szakasz-fordítás: a szakasz Strong-szavainak hiányzó szótári fordítása egy kötegben | végrehajtó | Strong-lista a meglévő fordítási láncok bemenetére | `python eszkozok/szakasz_forditas.py --szakasz "…" --ki <repón kívüli mappa>` | a BDB-, a Thayer- és a TBESG-lánc állapota a `forditasok.tsv`-ből; a kimenet a Thayer-lánc `--strongok` és a glossza-lánc `--lista` bemenete, a BDB-listát a lánc adag-sorrendjébe kézzel kell felvenni; fordítás és API-hívás nem fut (a fordítás a láncok saját menete, a `forditas_vedelem.py` őre érvényes sort nem fordít újra) |
| A3 | a kulcsszó-táblázat sorainak kiírása a táblába | végrehajtó | `kulcsszavak.tsv` sorok | `eszkozok/betolt.py kulcsszo --study … --konyv …` | átmeneti tábla, `id` nélkül (SEMA 2.8); a motívum-ID az A4-ben, a `jeloltek.tsv`-ben születik |
| A3b | jelölt-generálás meglévő motívumokhoz → **gerinc-kártya** (a vak olvasás után) | végrehajtó (`gerinc_kartya.py`) | automatikus jelöltlista | `python eszkozok/gerinc_kartya.py --szakasz "…" --osszevet <tanulmány>` | az A1–A2 kártya nélkül készül (A4 torzítás); a kártya csak jelölt, `--ir` csak `új` sort ír `nyitva`-val, a kiszűrt és a `szuretlen_tag` sor soha nem íródik be; a `jelolt.py` régi kimenete megmarad |
| A3c | kártya ↔ kulcsszó-táblázat összevetés | végrehajtó (`gerinc_kartya.py --osszevet`) + kutató | két lista a kereszthivatkozás-naplóba, üresen is (explicit „üres” jelöléssel) | `python eszkozok/gerinc_kartya.py --szakasz "…" --osszevet <tanulmány>` | az „olvasás talált, kártya nem” lista az A4 ⛔ bemenete. Ha a `kulcsszavak.tsv`-ben nincs sor a tanulmányhoz, az összevetés nem végezhető el (az A3 még nem futott); a kártya ezt kiírja, a listák nem töltendők ki |
| A4 💎 ⛔ | motívum-felismerés: új ID vagy meglévő ID új előfordulása | kutató javasol + **ember dönt** | `motivumok.tsv` + `elofordulasok.tsv` | kézi | **kötelező megállási pont — l. lent** |
| A4b 💎 | igehelyenkénti jelölt blokkok: funkció és negatív próba; a fejléc `motivum` és `gerinc` mezője | kutató | a 4/b. blokkok kitöltve | kézi | csak az A4 ⛔ döntése után (a vak olvasás sorrendje); a negatív próba a `motivumok.tsv` `folerendelt_fogalom` mezőjéhez mér (`sablonok/2_PaRDeS_bovitett_sablon.md` 4/b.) |
| A4c | versállítás-ellenőrzés a tanulmány prózáján és blokkjain, a próza lezárása előtt | végrehajtó | ELTÉR-sorok a jelentésben (`naplok/ALLITAS_TANULMANY_<fájlnév>.md`) | `python eszkozok/proza_allitas.py --tanulmany <tanulmány>` | F205 M3; a motívum-környezet a blokkok egyetlen motívuma, vagy `--motivum <ID>` (több blokkmotívumnál kötelező, motívumonként egy futás); JELENTÉS-szint (`--szigoru`: ELTÉR-nél 1); az ELTÉR-sor a tanulmányban javul, nem a cikkben |
| A4d | kinyerés: a blokkokból jelölt-sorok az `adat/jeloltek.tsv`-be | végrehajtó | `jeloltek.tsv` sorok (`dontes=nyitva`, `manual`) + kinyerési jelentés | `python eszkozok/tanulmany_kinyer.py <tanulmány>` | F205 M3; alapból száraz futás, `--ir` ír; a jelölt-sorokról a döntés a B5-ben vagy a motívum menetében születik; az adatszabály: `adat/SEMA.md` 2.4 |
| A5 | 3/b pont kereszthivatkozásai | kutató + végrehajtó | `kapcsolatok.tsv` | `eszkozok/lekerdez.py tsk` / `eszkozok/lekerdez.py karoli` | a lekérdezés fut; a `kapcsolatok.tsv`-be írás kézi; minden futás proveniencia-sora → `adat/auditok.tsv` (`id`, `lepes`, `proveniencia`, `datum`), 0 találatnál is; a `lexikai-scan` által visszaadott sor ugyanígy |
| A6 💎 | előrejelzett motívum rögzítése (státusz = *előrejelzett*) | kutató | `motivumok.tsv` | kézi | drága modell |
| A6b | új ID esetén a 4.6 gate négy kérdésének megválaszolása | kutató + ember | `motivumok.tsv` mezői | kézi | `eszkozok/gate.py` az ütközés-/részhalmaz-jelentést adja (4. kérdés támpontja), a döntést nem helyettesíti |
| A7 | motívumnapló, index, sorozat-tábla újragenerálása | végrehajtó | generált fájlok | `eszkozok/general.py --cel naplo --ir` és `--cel index --ir` | a sorozat-tábla = a napló „Feldolgozott igeszakaszok listája", kézi (l. N10, N11, `ATALAKITASI_TERV.md.md` A7); csak a napló és az index rész generált; F217 óta a main-en az Action futtatja (`eszkozok/generalt_nezetek.py --ir`, a jegyzék, `adat/generalt_nezetek.tsv` szerint), az ág nem commitolja |

## B) szakasz — küszöbátlépés és tematikus study

### A kutatási menet sorrendje

*A `CLAUDE.md` „Kutatási menet” részlete (F243). A sorrend maga a védelem a hígulás ellen: a gerincet mindig le kell
vezetni, és a levezetést dokumentálni kell — akkor is, ha üres az eredmény.*

1. **gerinc-metszet** (közös Strong-halmaz, `adat/grammatikai_strongok.tsv` szűréssel) — B2;
2. **szemantikai mező-hipotézis** — az egyetlen *generatív* lépés; a mező-szavak a naplóba kerülnek — B3;
3. **teljes ÓSZ/ÚSZ scan** · 4. **kollokáció** (szópár egy versben) · 5. **igealak-ellenőrzés** · 6. **LXX-híd** — B4;
7. *(kivezetve)* nevesített tanító — a B9 sor szerint új futása nincs.

Az 1. és a 3–6. lépés determinisztikus: CLI-ből fut, tehát mindig lefut. Minden előfordulás-sornak meg kell tudnia
nevezni, **melyik gerinc-elemen lóg** (`gerinc_elem`; az üres mezőt az `ellenoriz.py` gerinc-elem szabálya jelzi). Ha nem
tudja, a `jeloltek.tsv`-ben marad; a jelöltből előfordulás csak a B5 döntése után lesz.

| # | Lépés | Ki | Kimenet | Ma mivel fut | Megjegyzés |
|---|---|---|---|---|---|
| B1 | küszöbfigyelő jelzi a ⭐ 3+ átlépést | audit | jelentés | `eszkozok/kuszob.py` | a ⭐ számítás a `general.py`-ban marad, a `kuszob.py` importálja; átlépés = ≥ 3 és üres `forras_study`; kód 1 = van átlépés |
| B2 | gerinc-metszet + grammatikai szűrés | végrehajtó | kivonat | `eszkozok/lekerdez.py gerinc` | a grammatikai szűrés (`adat/grammatikai_strongok.tsv`) be van építve; minden futás proveniencia-sora → `adat/auditok.tsv` (`id`, `lepes`, `proveniencia`, `datum`), 0 találatnál is; a `lexikai-scan` által visszaadott sor ugyanígy |
| B3 💎 | szemantikai mező-hipotézis | kutató | mező-szavak listája | kézi | drága modell — a menet egyetlen generatív lépése |
| B4 | teljes scan + kollokáció + igealak + LXX-híd | végrehajtó | jelölt-halmaz provenienciával | `eszkozok/lekerdez.py scan` / `kollokacio` / `igealak` / `lxx-hid` | mind a négy parancs fut, mindegyik saját provenienciát ír; burkoltan a `lexikai-scan` subagent (`.claude/agents/lexikai-scan.md`) is futtathatja; minden futás proveniencia-sora → `adat/auditok.tsv` (`id`, `lepes`, `proveniencia`, `datum`), 0 találatnál is; a `lexikai-scan` által visszaadott sor ugyanígy |
| B5 💎 ⛔ | jelöltek minősítése | **ember** + kutató javaslattal | `jeloltek.tsv` kitöltve | kézi | **kötelező megállási pont — l. lent** |
| B6 | beépített sorok átvezetése | végrehajtó | `elofordulasok` + `kapcsolatok` | `eszkozok/betolt.py beepit --munkalap …` | csak `beépítve` sort léptet elő; a `kapcsolatok` kézi (G10) |
| B7 | study 1. pont, kereszthivatkozás-napló, index generálása | végrehajtó | generált fájlok | `eszkozok/general.py --cel study`; `--cel naplok`; `--cel index --ir` | a `study` és a `naplok` cél **nem élesíthető** — csak `--kimenet` alá termel próbát; kizárólag az `index` írható közvetlenül élesen; F217 óta az `index` blokkot a main-en az Action írja (`eszkozok/generalt_nezetek.py --ir`) |
| B8 💎 | 2-5. pont megírása | kutató | PaRDeS-próza | kézi | drága modell |
| ~~B9~~ | *(kivezetve, F178.4, 2026-11-08)* nevesített tanítói menet | — | — | — | A lexikonlapról a nevesített tanítói rész kikerült (F178.4, a felhasználó jóváhagyásával: „minden itteni javaslatod a lexikon ág lezárására”); új tanítói menet nem indul. A sablon archív jelöléssel megmarad (`sablonok/7_PaRDeS_tanitoi_kereses_sablon.md`), a meglévő tanítói fájlok archívumként. A recepció helye a visszhang-réteg (a lap 9. Hatástörténet szakasza, DT766; korábban a 4.11 blokk). |
| B10 | Q-kapu + konzisztencia-ellenőrzés | audit | jelentés | `eszkozok/ellenoriz.py [--study …]` | Q2–Q6 és a `felteteles` datasetek és a 8/c kézi; hook nincs (F8 §3) |

## C) szakasz — lexikon-oldal

**A cikkírás menete (F224, 2026-11-15; a lépés szabálya a hivatkozott helyen, itt csak a sorrend):** A · igeszakasz-blokkok (C-ia) → B · bizonyítéklap (C-bl) → C · érvvázlat és érvnapló (C-ev) → D · bíráló (C-bi) → határ (C-h; az időzítése a C-h sorban és a 10-es sablon előfeltételében, l. N204) → a 9. Hatástörténet adata (C-vh; a lánc a határ után véglegesedik, ezért a határ után és a próza előtt fut) → E · próza (C-w) → F1 · a próza-állítás gépi része (C-a ELTÉR-sorai) → F2 · állítás-ellenőr (C-a) → gépi kapuk a generált lapon (C-g, C-o) → F3 · lektor (C-k, a `/kiadas` 3. lépése) → 3/b · olvasói átolvasás (C-k, a `/kiadas` 3/b. lépése) → a felhasználó (C-v) → 1 javítókör → 1. kiadás (C5). A mérés: C-sz.

| # | Lépés | Ki | Kimenet | Ma mivel fut | Megjegyzés |
|---|---|---|---|---|---|
| C-ia | A · igeszakasz-blokkok | az író (Opus), egyszer | a tanulmány igehelyenkénti blokkjai, jelöltként, az `adat/jeloltek.tsv`-n át, döntéssel | kézi; a kinyerés: `MUNKAMENET.md` A-szakasz | A szabály (a hat blokk, a szakaszhatár független indokkal, név csak forrással, a pótolt blokk jelölése, a funkció szakaszbeli szerepe): `sablonok/2_PaRDeS_bovitett_sablon.md` 4/b. pont. A blokk jelölt és támasz, nem ítélet: a cikk és a bizonyítéklap csak eldöntött jelölt-sort vesz át. |
| C-bl | B · bizonyítéklap | gép | a kulcsversek együttállásai és jelöltjei, gyakorisági alapvonallal, ítélet nélkül | `python eszkozok/bizonyiteklap.py` | Az eszköz: `eszkozok/bizonyiteklap.py`; a kimenet (`naplok/BIZONYITEK_<ID>.md`) formája: `adat/SEMA.md` 2.71. |
| C-ev | C · érvvázlat és érvnapló | az író (Opus) | `naplok/ERVNAPLO_<ID>.md`: állítás, érvtípus, bizonyíték vagy „lekérdezendő”, döntés | kézi | A szabályhely: `sablonok/9_PaRDeS_motivum_forras_sablon.md`, érvnapló-szakasz (F224.6). A vitás pont egy helyen, az érvnaplóban él. |
| C-bi | D · bíráló | `biralo` subagent (Sonnet; a modell a szerepfájl `model` mezője) | `naplok/BIRALAT_<ID>.md` (a hívó menti) | a `biralo` subagent (`.claude/agents/biralo.md`) | Az érvvázlat után, a próza előtt, a lap minden vitatott pontján. A kérdések, a korlát és a kimenet: a szerepfájl. Az elutasított tételek a lektorhoz (C-k) és a felhasználóhoz is eljutnak. |
| C-sz | a mérőtábla és a küszöbök | a menet (minden lépés után) | `naplok/SZIVARGAS_<ID>.tsv` | kézi | Minden pontossági hiba egy sor: hol fogták meg (F1 / F2 / D / határ / visszhang / F3 / 3/b / felhasználó / kiadás után). A tábla formája: `adat/SEMA.md` 2.72. **Küszöbök (a felhasználó jóváhagyása, 2026-11-15):** a felhasználóig jutó pontossági hiba legfeljebb az összes 10%-a, súlyos 0; az F2 „nem eldönthető” ítélete legfeljebb 15%; a vak minta az F2 „igazolt” tételeiből 10%, legalább 5 tétel (a felfüggesztés szabálya: `.claude/commands/kiadas.md` 3. lépés). Költség: lépésenként a heti keret %-a. |
| C0 ⛔ | szótári szócikkek emelése: új motívum vagy előfordulás után a lexikon minden Thayer/BDB Strong-számának teljes szócikke magyarul (F28_EMELES_BRIEF.md E7, D48) | végrehajtó (Opus) + **ember** a szúrópróbánál | `adat/forditasok.tsv` `teljes` sorok (`opus`, a jóváhagyottak `kezi`) | `eszkozok/emeles.py lista` (a `kimarad=nem` sorok a hiányzók; új vagy megváltozott forrás-hash is ide kerül), majd szócikkenként `emeles.py prompt` / `helyorzo` → fordítás (`vegrehajto-opus` subagent, `.claude/agents/vegrehajto-opus.md`) → `emeles.py ellenoriz` (javítóréteg + kapuk) → `rogzit` → `beir --allapot opus`; szúrópróba: `emeles.py minta` + `naplo_nezet` | az F28 E4–E5 folyamata: kapuhibánál egy önújrapróba, utána `naplok/EMELES_bukottak.tsv`; a szúrópróba (10%, de legalább 5, rétegzetten) **kötelező megállási pont**, 20% fölötti kifogásnál prompttétel. A CI E19 HIBA-t ad, ha egy Thayer/BDB `lexikon_hivatkozasok`-sorhoz nincs `opus`/`kezi` fordítás. A forrássablonba (#23) nem került hivatkozás: a #23 még nem indult |
| C-x | szakaszcímke (⛔ csak eltérésnél) | végrehajtó + kutató eltérésnél | `jelentes_szam`-ból levezetett szótári szakasz és címke | `python eszkozok/szakasz_cimke_levezet.py ellenoriz --id [ID]` | Az előfordulás-sorok `jelentes_szam`-ából a szótári szakaszt és a címkét a `python eszkozok/szakasz_cimke_levezet.py ellenoriz --id [ID]` vezeti le. Jelzés nélkül az `--ir` rögzíti. Jelzésnél (a szótár példahelye más pontra mutat, két pont, üres mező, nincs útvonal, tagolatlan szócikk, minősítő) a menet megáll, és a kutató dönt; kitöltés nem gyenge vagy asszociatív anyaggal történik. |
| C-y | fordítás a lap előtt | végrehajtó | `adat/forditasok.tsv` | `python eszkozok/glossza_lexikon_forditas.py lista --id [ID]` | A lap generálása előtt a `python eszkozok/glossza_lexikon_forditas.py lista --id [ID]` listázza a lap fordítatlan szótári egységeit. A hiányzókat a #121 eszköze és kapui rögzítik az `adat/forditasok.tsv`-be. Ami a lapon fordítatlan marad, `(fordításra vár)` jelölést kap. A gépi mérése nyitott (N-F148a: a 21. szabály (iii) pontja nem lett SÉRTÉS-szabály); addig `python naplok/F148_meres.py --forditas`. |
| C1 | lexikon TUDOMÁNYOS szakaszainak + a törzscikk generálása (render) | végrehajtó | generált fájlok | `eszkozok/general.py --cel lexikon --ir`; `eszkozok/general.py --cel torzscikk --ir` | RENDER_BRIEF.md v5 (2. menet, R2.3) óta mind a 8 motívum lexikonoldalán a 10 generált blokk MELLETT a rések (felsorolásuk: `adat/SEMA.md` 2.12) is generáltak: `adat/res_forras.tsv` + a tanulmány/napló `<!-- RÉS-KEZDET/VÉGE -->` jelölői közötti törzse, vagy (`alatamasztas`-nál, 0-kapcsolatú motívumoknál és KIRALY-001-nél) egy adatból vezetett mondat alapján (G1/G2/G16). A `_TORZSCIKK.md` a lexikonoldalból renderel ("render a renderből", G7) — nem önálló lépés. F217 óta a lapot a main-en az Action generálja és commitolja (`eszkozok/generalt_nezetek.py --ir`); az ág a lapot csak a születésekor commitolja, utána helyben `generalt_nezetek.py --ir --id [ID]` (nem commitolandó) vagy `--gyoker <könyvtár>` adja az átnézéshez |
| C2 💎 | a rések megírása **a tanulmányban**, nem a lexikonoldalon | kutató | tanulmány-rés (a tematikus tanulmány vagy a kereszthivatkozás-napló `<!-- RÉS-KEZDET/VÉGE -->` jelölői között) | kézi | drága modell — a rések: `adat/SEMA.md` 2.12. **A lexikonoldal kézzel nem szerkeszthető** (RENDER_BRIEF.md G4); a `ellenoriz.py` 11. szakasza SÉRTÉSnek jelzi az eltérést |
| C3 💎 | ~~lexikon OLVASHATÓ megírása~~ — MEGSZŰNT (2026.09.21, felhasználói döntés): a lexikon-oldal egyetlen változata a _TUDOMANYOS.md | kutató | kézi fájl | kézi | drága modell; az első (ISTENTISZT-001) átemelve a pilotból, a többi a célvonal-döntéstől függ |
| C-z | a próza-lefedettségi lista átnézése a lezárás előtt | végrehajtó | napló | `python eszkozok/proza_lefedettseg.py <ID>` | A tanulmány vagy a lap lezárása előtt a végrehajtó lefuttatja a `python eszkozok/proza_lefedettseg.py <ID>` parancsot (lefedettség: a próza által meg nem nevezett előfordulás, kapcsolat, motívumközi kapcsolat, nyitott jelölt; egyenetlenség: blokkonként a karakter/elem, küszöb: 150 karakter alatt „kevés”, a blokk-medián 4×-ánál távolabb „egyenetlen”, legalább 3 elem; a gyűjtő mondat külön kategória; DT471). A kimenet a naplóba kerül; a „kész” állapot feltétele, hogy a lista üres vagy minden tétele indokolt. |
| C-w | a próza gazdája | értelmező | prózafeladat | kézi | Ha a motívum adata érdemben változik (új előfordulás, új kapcsolat, új jelölt-döntés), a lezárás előtt **kötelező egy értelmező prózafeladat**: ő nézi át a C-z listáját, és a prózát kiegészíti. Az adatot író feladat nem zárhat le prózafeladat nélkül. **Új cikknél** (és 2. kiadásnál, ha a próza újraíródik) a próza nulláról, egy kézből, a `sablonok/10_PaRDeS_U3_proza_prompt_sablon.md` promptjával készül (F178.3; a HAMART-001 mint arany). **U2/U3 szétválasztás** (F178.2): `sablonok/9_PaRDeS_motivum_forras_sablon.md` 4. pont, „A HAMART-001 mint arany”, 1. szabály. **Az U3 előfeltétele (DT940; minden új cikknél és minden integrátornál):** (1) a szerkesztőre tartozó pont (határ, negatív kritérium, új ID; a határ-ellenőr és a bíráló ilyen pontjai) nincs nyitva; (2) az átadó jegyzet a szerkesztő döntéseit szó szerint tartalmazza (a szava, dátum, igehelyek, indok, a bírálat fájlja), hivatkozás nem elég; (3) az U3 első lépése a beíró szkript újrafuttatása és összevetés: a jelölt-, kapcsolat- és Nave-sorok pontosan a döntéseket tükrözik, ez a jelentésbe kerül; prózát csak utána ír, egy Opus-menetben, mindent elolvasva (a plafon a menet végén, „Lépéshatári átadás”); (4) a próza előtti adat (a 9. Hatástörténet adata, C-vh: visszhang 1–2, két kézzel) kész és ellenőrzött; ha a brief U1-be sorolja, de a lánc a határ után véglegesedik, a határ után fut, és az U3 csak utána indul (DT942). **Gépi kapu: E43** (HIBA): a diff nem írhat prózai rést (`RÉS-KEZDET`…`RÉS-VÉGE`) a nem kiadott motívum `motivumok/<ID>.md` forrásában, amíg a motívumnak nincs ellenőrzött sora az `adat/visszhang_megfelelok.tsv`-ben és az `adat/visszhang_tanuk.tsv`-ben is; a kiadott motívum javítása (`/lap-javit`) kivétel. |
| C-a | állítás-ellenőrzés a próza után (F1 gépi rész, F2 állítás-ellenőr) | F1: a próza gazdája (az ELTÉR-sorok javítása); F2: az `allitas-ellenor` subagent (Opus, DT879; a függetlenséget a friss kontextus és a vak bemenet adja, a modell-függetlenséget a lektor, DT880) minden K-tételt állításonként ítél (F224) | `naplok/ALLITAS_<ID>.md`; `naplok/ALLITAS_<ID>_itelet.md` (a hívó menti) | `python eszkozok/proza_allitas.py <ID>`; utána az `allitas-ellenor` subagent (`.claude/agents/allitas-ellenor.md`) | Az U3 (C-w) után, a lap újragenerálása és a gépi kapuk (C-g) előtt, **a lektor (C-k) előtt** (F200, DT785): a próza versre hivatkozó állításai a vers szövege és az adat mellett. A lépés és a javítás szabálya: `sablonok/10_PaRDeS_U3_proza_prompt_sablon.md`, „Állítás-ellenőrzés”. Kapu-szint: egy motívumra futtatva JELENTÉS (a kilépőkód 0); a CI-ben az **E41 HIBA**: az ELTÉR-sor (gépi ítélet) az új formájú kézi forrásokon (`python eszkozok/proza_allitas.py --kapu`), a kézi lista (⚑) jelentés marad (F200.7, DT853). Az ELTÉR-sor a forrásban javul, nem a lapon. Az F2 ítéletei közül a „hamis” a próza gazdájához megy, a „vitatott” és a „nem eldönthető” a lektorhoz (C-k; a vak minta: `.claude/commands/kiadas.md` 3. lépés). |
| C-vh | a 9. Hatástörténet adata: a visszhang 1 (ÓSZ-ág, a korábbi 4.11) és a visszhang 2 (ÚSZ-ág, tanúréteg) kinyerő táblái | Targum, Vulgata, tanúsorok: modell (Sonnet) + **másik kéz** ellenőrzi; LXX: gépi | `adat/visszhang_megfelelok.tsv` (SEMA 2.53); a visszhang 2 táblái a #183 szerint (`adat/visszhang_tanuk.tsv`) | `python eszkozok/visszhang/megfelelo_kinyer.py beolvas <kinyert.tsv> --ellenor <a tényleges modellnév> --atnezes <átnézés.tsv>`; `… lxx --motivum [ID]`; `… ellenoriz` | F178.5 (DT639, DT645, DT646, DT648). A lánc (lánc-szavak, láncversek) a motívumadatból jön, a generátor vezeti le, nem a kinyerés választja; a szabály: `sablonok/6_PaRDeS_lexikon_oldal_sablon.md` „A 4.11 visszhang-blokk szabályai” 0. pont. A kinyerő ezekre a (lánc-szó, láncvers) párokra emeli ki a megfelelőt (a hiányzó párok: a visszhang-blokk „kinyerése még nem történt meg” cellái). A kinyerés és az ellenőrzés két kézzel, soronkénti átnézés-bemenettel: `adat/SEMA.md` 2.53 „Két kéz”. A LXX-oszlop és az alapvonal gépi; a BDB rokon nyelvi háttere (`forras=bdb`) ugyanebben a lépésben. **Hol történik:** új cikknél a próza (C-w) előtt, a motívum lezárásának menetében; a meglévő lapoknál a motívumonkénti lezárás (#10) lépése — addig a blokk kimondja, hogy a Targum- és a Vulgata-megfelelő kinyerése még nem történt meg (nem kitöltés). Kapu: olvasói kapu VISSZHANG (a V-alszabályok: `adat/SEMA.md` 3.11). **A visszhang 2** (DT766, DT767; mindkét rész az 1. kiadás feltétele): az ÚSZ-ág és a tanúréteg kinyerése ugyanebben a lépésben, két kézzel, mint a visszhang 1-nél; a források és a Glossa szabálya: `sablonok/6_PaRDeS_lexikon_oldal_sablon.md` „A 9. Hatástörténet szabályai” 2–5. pont. A visszhang 2 eszközei (F183): `eszkozok/visszhang/tanu_kinyer.py` (beolvas / cl / ellenoriz; a tanúsorok, SEMA 2.57), `eszkozok/visszhang/chain_lineage.py` (tényadat-lekérdezés), `eszkozok/visszhang/glossza_import.py` (a Glossa Ordinaria), `eszkozok/szakirodalom_kinyer.py` (a vitatott pontok szakirodalma, SEMA 2.58). A sorrendet gépi kapu védi: **E43** (a C-w sor szerint a próza nem előzheti meg az ellenőrzött visszhang-sort). |
| C-g | gépi kapuk a generált lapon | végrehajtó | napló; a kapuk kimenete | `python eszkozok/ellenoriz.py` (24. és 25. szabály); `python eszkozok/proza_1a.py [ID] --reszletes`; `python eszkozok/muhely_allapot.py --motivum [ID]` (6. kapu) | A próza (C-w) és a lap újragenerálása (C1) után, a lektor (C-k) előtt (B06; a határ-ellenőrzés helye: a C-h sor). Feltétel: a `sablonok/6_PaRDeS_lexikon_oldal_sablon.md` Minőségi kapujának L8 pontja (24. és 25. szabály, új cikknél a teljesség-mérés, olvasói kapu); a C-z listája üres vagy indokolt. Bukásnál a próza gazdája javít (C-w), nem a kapu-futtató; a C-h csak zöld gépi kapuk után indul (DT546). |
| C-h ⛔ | határ-ellenőrzés a lezárás előtt | gépi rész: végrehajtó; modelles rész: `hatar-ellenor` subagent (Sonnet, F224.12), **a felhasználó indítja, minden futás előtt az ő jóváhagyásával** (kreditből fizetendő, a havi csomagba nem fér; DT546); döntés: **ember** | `naplok/HATAR_<ID>.md` (Gépi rész, Modelles rész) | `python eszkozok/motivum_hatar.py --motivum [ID]`; utána a `hatar-ellenor` subagent (`.claude/agents/hatar-ellenor.md`) | A motívum adatának és prózájának elkészülte (C-z, C-w) után, a lezárás (C5) előtt. A gépi rész determinisztikus (részhalmaz; negatív kritérium a beépített soron). A modelles rész friss kontextusú második vélemény (következetlen határ, hígulás). A `hatar-ellenor`-t a felhasználó indítja, a `/kiadas` lektorával (C-k) egy menetben is. Egyik sem javít, mindkettő kérdést ad; a kérdések a Kiadóba (felület) kerülnek (C-l). A határ-kérdés (`forras=hatar`) a lezárást blokkolja (Feed 5. kapu). **Kötelező, és minden sor-változás után újrafuttatandó** (F178.1): a frissesség szabálya és jele `sablonok/9_PaRDeS_motivum_forras_sablon.md` 4. pont, „A HAMART-001 mint arany”, 2. szabály (`ellenoriz.py` 39., Feed 5). Az U2/U3 szétválasztás miatt (C-w) a C-h a próza előtt is lefut, ha a határt és a prózát egy session viszi. |
| C-l ⛔ | döntések a Kiadóban (felület) | **ember** | `naplok/LEKTOR_<ID>.tsv` (`valasz`, `allapot`) | `python eszkozok/lektor_kerdesek.py --motivum [ID]`; a felület: `python eszkozok/lektor_felulet/epit.py <kimenet.html> --motivum [ID]` | A motívum ellenőrző kérdései (határ, lektor, próza-lefedettség, próza-javaslat) egy sémában, motívumonként egy táblában; a döntések helye a Kiadó (felület; F157). A választ az átvezető feladat viszi az adatba (a `jeloltek.tsv`-n át) vagy a prózába (C-w). A megválaszolt határ-kérdés nem nyitott (Feed 5. és 7. kapu). |
| C-o | olvasói kapu (Feed 9) | végrehajtó | a kapu jelentése | `python eszkozok/olvasoi_kapu.py` (a Feed 9. kapuja: `python eszkozok/muhely_allapot.py --motivum [ID]`) | A gépi kapuk (C-g) után, a lektor (C-k) és a vizuális átnézés (C-v) előtt; a közös javítókör után újra (B06, DT738). A lektor Kiadó-tételei (C-l) a C-v-ben dőlnek el, a javítókör vezeti át őket. A 2026-11-02-i lap-átvilágítás gépesíthető olvasói hibaosztályait méri (belső jelölés és régi pontszám az olvasói prózában, egyenes idézőjel, átírás- és rövidítés-egység, BDB-szövegtisztaság, Kivonat ↔ adat számszerű egyezés, kolofon-teljesség stb.). Feltétel: 0 BUKÁS. A DT497 (3) visszavonásával (DT547) ez a Feed 9. kapuja; bukásnál vissza a C-w-re. |
| C-v ⛔ | a szerkesztő nézése: a próza és a nyitott döntések | **ember** | a jóváhagyás rögzítve (`naplok/F123_atnezes_<ID>.md` vagy a feladat naplója: dátum, szó szerinti idézet, a nézési csomag azonosítója) és egy sor az `adat/lap_atnezesek.tsv`-ben (SEMA 2.48, DT554); a jóváhagyás tárgya a próza és a döntések (a kézi rész, DT933), nem a lap bájtjai — a GK-27/T9 kapu ezt a sort olvassa | a nézési csomag: a próza (Kivonat, Értelmezés, Vitatott pontok, az igehelyek alatti mondatok és funkciók), a nyitott döntések rövid, tételes listája (határ, negatív kritérium, új ID, és amit a lektor vagy a 3/b nyitva hagyott), és a változáslista arról, mi lett javítva | A szerepek (a szerkesztő 2026-11-23: „nem elvárható hogy 200 oldalt elolvassak / a próza minőségét tudom megítélni, mást nem nagyon”, majd „küldd”): a **szerkesztő** a prózát és a nyitott döntéseket nézi, szúrópróbát a generált blokkokból csak ha akar; a számokat, hivatkozásokat, darabszámokat, a szerkezetet és a lap–adat egyezést a **gépi kapuk** (C-g, C-o) mérik; a generált részeket olvasóként a **3/b** (friss olvasó-ágens) nézi, a listája a javítókörhöz megy, a szerkesztőhöz csak a tartalmi döntést kívánó tétel; a **lektor** (C-k) listája a próza mellett. A jóváhagyás nélkül nincs 1. kiadás; kifogásnál vissza a C-w-re, utána újra C-g és C-o. |
| C5 ⛔ | lezárás: Feed 9/9, 1. kiadás, verzió-emelés | végrehajtó + **ember** (jóváhagyás) | `adat/kiadasok.tsv` 1. kiadás sora; `adat/motivumok.tsv` `statusz_verzio` + `statusz_datum`; a lap újragenerálva | `python eszkozok/muhely_allapot.py --motivum [ID]`; a két tábla sora kézzel (SEMA 2.46, 2.1); a lapot a merge után a main-en az Action generálja (`eszkozok/generalt_nezetek.py --ir`, F217); átnézéshez helyben `generalt_nezetek.py --ir --id [ID]` (nem commitolandó) | **Kész** = a Feed (`muhely_allapot.py`, F156) mind a 9 kapuja zöld (a 9. az olvasói kapu, C-o; DT547), és a felhasználó vizuális átnézése (C-v) rögzítve; a kapuk pontosítása: DT-F156b (`naplok/MUHELY_FEED_STASH_naplo.md`). **Lezárás** = az 1. kiadás sora az `adat/kiadasok.tsv`-ben (`kiadas=1`; a `proza_modell` a tényleges modellnév vagy `manual`, DT492) és a `motivumok.tsv` verzió-emelése (`statusz_verzio` +1, `statusz_datum` a lezárás napja; az állapot `publikálható` marad; minta: ISTENTISZT-001 v4, DT486). Mindkét tábla írása előtt soronkénti összevetés az eredetivel. Utána a lap újragenerálódik, hogy a kolofon a kiadás sorát mutassa: F217 óta a merge után a main-en az Action generálja és commitolja (a kiadott lap az új `kiadasok.tsv`-sorral változhat, E28 (4)), a PR nem. A lezárás feltétele a lektor listája (C-k, a `/kiadas` 1–3. lépése) és az egy közös javítókör („A lezárás menete motívumonként”, B06); a lektor tételei közül a javítókörben meg nem oldottak nem akasztják, a 2. kiadás bemenetei. **A tanítói rés kivezetése (DT643, lépcsős):** a motívum `tanitoi` sora az `adat/res_forras.tsv`-ből és a tanítói fájlja (`motivumok/naplok/<ID>_tanitoi_kereses.md`, ha van: `git mv` az `archivum/<ID>/` alá, ARCHÍV fejléccel, a NYITOTT_FELADATOK.md és a briefek `olvas` mezőjének hivatkozásaival együtt) a lap e lépésbeli újragenerálásával **egy commitban** kerül ki; a régi lap a teljes folyamaton kívül nem változik. Az utolsó motívum után e fájl C) szakaszának rés-sora („A rések mai állapota”) és a SEMA 2.12 „kilenc rés” mondata „nyolc rés”. |
| C-k | `/kiadas` — a lektor az 1. kiadás előtt, utána a 2. kiadás bemenete | a felhasználó indítja | `naplok/KIADAS_<ID>_lista.md`, `naplok/KIADAS_<ID>_lektor.md`; a Kiadó (felület) `forras=lektor` kérdései | `/kiadas [ID]` (`.claude/commands/kiadas.md`) | **Az 1. kiadás előtt** (B06, DT738) a gépi kapuk (C-g, C-o) után fut: az 1–3/b. lépése adja a lektor listáját az átnézéshez (C-v; a 3/b olvasói átolvasás is, DT824), a 4. a közös javítókör, az 5. az 1. kiadás sora (C5); „A lezárás menete motívumonként”. Ami a javítókörben nem oldódik meg, a lezárást nem akasztja (DT486; DT-F156i): a kimenetéből jövő kérdések (`forras=lektor`, `forras=proza_lefedettseg`) a következő kiadás bemenetei, a Feed 7. kapuja nem számolja őket blokkolónak, és „2. kiadáshoz: N kérdés”-ként mutatja. A 2. kiadásban a próza gazdája (C-w) javít, a `/kiadas` 5. lépése új `kiadasok.tsv`-sort ír; a kisebb, helyi javítás útja a C-j (`/lap-javit`). |
| C-j | `/lap-javit` — interaktív lapjavítás, emberi lektorálás | a felhasználó indítja; a parancs (Opus) javasol, **a felhasználó hagy jóvá** | `adat/lap_javitasok.tsv` (SEMA 2.49); a javított forrás; a kolofon „Emberi lektorálás” sora | `/lap-javit [ID]` (`.claude/commands/lap-javit.md`); előnézet: `python eszkozok/lap_javit_proba.py --id [ID] --csere <tmp>/csere.tsv --kimenet <tmp>/proba` | Bármikor, kiadott és nem kiadott lapon (DT599). A felhasználó idézettel rámutat egy helyre; a parancs osztályoz: **próza** (helyben javaslat, írás a forrásba csak jóváhagyás után), **adat** (a `jeloltek.tsv`-n át), **forrás** (a BDB/Thayer javítótábláján át), **generátor** (`N-F…` tétel, külön session). A `gond` zárt: homályos, pontatlan, szakszó, ellentmond az adatnak. A végén újragenerálás, olvasói kapu, `ellenoriz.py` és régi/új lista; kiadott lapnál új `kiadasok.tsv`-sor és új átnézés (C-v), mindkettő csak a felhasználó szavával. A parancs nem commitol. |
| C4 | commit/push, `main` merge | végrehajtó + ember | — | kézi | git-parancsok a `CLAUDE.md` „Git” szabálya szerint; nincs önálló script |

💎 = a kilenc, drága modellt igénylő lépés (A1, A2, A4, A5 — a kutatói rész, A6, B3, B8, C2, C3). ⛔ = kötelező emberi megállási pont.

**A lezárás menete motívumonként** (2026-11-02, DT546, DT547; a sorrend 2026-11-11 óta a követelménylista B06 döntése szerint, DT738 — a felhasználó, 2026-11-10: „pedig jó lenne látni a lektor által találtakat”, a sorrendről: „mindegyik véthető”). A lezárás előtti lépések sorrendje kötött:

1. **gépi kapuk — feltétel** (C-g): C-x, C-y → C-vh (a 9. Hatástörténet adata) → C1 → C-z, C-w → C-a (állítás-ellenőrzés, a lektor előtt) → 24. és 25. szabály, Feed 6, új cikknél a teljesség-mérés; **olvasói kapu** (C-o, Feed 9): 0 BUKÁS. A **határ-ellenőrzés** (C-h ⛔, Feed 5) e pont végére kész, a mai beépített sorokon; ha a határt és a prózát egy session viszi, a próza (C-w) előtt fut (a C-h sor);
2. **a lektor előbb fut** (C-k, a `/kiadas` 1–3/b. lépése: lefedettség, egyenetlenség, a `lektor` subagent a prózát író modelltől eltérő modellel, **és a 3/b olvasói átolvasás** (DT824): minta-kapu és friss kontextusú olvasó a teljes renderelt lapon, a generált blokkokkal együtt; 1. kiadásnál teljes lap, későbbinél a változott blokkok), és **csak listát ad**, nem javít; a lista a lektor-felületre (Kiadó, C-l) kerül. A cikkbrief ellenőrző lépése (U4) mindkettőt felsorolja;
3. **a felhasználó átnézése a lektor listájával együtt** (C-v ⛔): a renderelt lapot (lapnézet, privát artifact, világos téma) és a lektor tételeit egy felületen nézi, és tételenként dönt; rögzítve;
4. **egy közös javítókör** (a `/kiadas` 4. lépése) a prózát író sessionben, ugyanazzal a kézzel (C-w; a helyi javítás útja a C-j `/lap-javit`); utána a gépi kapuk újra zöldek;
5. **változáslista**: a felhasználó a javított lapon a javítókör változásait nézi (nem új, teljes átnézés). Mivel a lap változott, a jóváhagyása új `adat/lap_atnezesek.tsv`-sorba kerül a javított lap commitjával (`adat/SEMA.md` 2.48 „Érvényesség”); enélkül a Feed 9. kapuja piros. Utána az orkesztrátor kérdése: „Kiadható-e az 1. kiadás?”;
6. **1. kiadás** (C5) csak a felhasználó szavával: Feed zöld, `kiadasok.tsv`-sor (a `/kiadas` 5. lépése), verzió-emelés, a lap újragenerálása.

A lépésszám cikkenként rögzített (DT566, a felhasználó jóváhagyásával, 2026-11-02: „mehet”; a lektor helye a DT738, B06 szerint): egy teljes átnézés és egy közös javítókör, második nincs (a változáslista jóváhagyása nem új átnézési kör). A `/kiadas` az 1. kiadásnál tehát nem utólagos kör: az 1–3. lépése a 2. pont, a 4. a közös javítókör, az 5. az 1. kiadás sora. Ami a javítókörben nem oldódik meg, és ami az 1. kiadás után derül ki (a Kiadó (C-l) nyitva maradt kérdései, későbbi észrevétel), az a **2. kiadás bemenete**. A **határ-ellenőrzés** (C-h) az 1. pontban kész, nem a 2. kiadás bemenete (`sablonok/9_PaRDeS_motivum_forras_sablon.md` 4. pont, „A HAMART-001 mint arany”, 1–2. szabály). A régi lektori kérdések (az elavult prózáról) nem ellenőrzési lépés; lezárásuk: az 5. menetszabály lent. Egy lépés csak az előző zöldje után indul; gépi bukásnál vissza a próza gazdájához (C-w). A **C-k** (`/kiadas`) az 1. kiadás után is bármikor indítható; akkor a 2. kiadás bemenete. A hátralévő 8 motívumnál ez a #123 új cikk-menetének vége (`F123_MIGRACIO2_BRIEF.md` 3. szakasz, U4–U6), a #10 a lapok lezártságát méri (`F10_LEXIKON_LEZARAS_BRIEF.md`). Az ISTENTISZT-001 1. kiadása e sorrend előtt készült; hogy a 9. kapu és a C-v rá hogyan vonatkozik, azt a #10 zárómérése rögzíti, vagy ⛔ a felhasználó elé teszi.

**Menetszabályok az új cikkhez** (DT585, az orkesztrátor döntése a felhasználó felhatalmazásával: »az orkesztrátor vegye magához a döntéseket és hozza is meg« (2026-11-03); az ALVIL-001 új cikkének tanulsága):

5. **A régi lektori kártyák** (a Kiadón az elavult prózáról feltett kérdések) a Kiadó-lépésben „az újraírás okafogyottá tette” jelöléssel zárulnak, az orkesztrátorral egyeztetve; a **határkártyákra** (`forras=hatar`) a felhasználó dönt, ezeket nem zárja le a menet.
6. **A lapnézet** a C-v-hez: `python C:\Users\bases\pardes_eszkozok\epit_nezet.py lexikon/<ID>_TUDOMANYOS.md <scratchpad>\x.html <commit>`, **privát** artifactként, mindig világos témával; a link az `eszkozok/lektor_felulet/lapnezetek.tsv`-be kerül. A menet a renderelt lapot maga is megnyitja és átnézi, mielőtt kész-nek jelzi.
7. **Átnézés és kiadás csak a felhasználó szavával.** Az `adat/lap_atnezesek.tsv` sora és az 1. kiadás (`adat/kiadasok.tsv`) csak a felhasználó szó szerinti jóváhagyásával íródik. Hogy egy későbbi lapváltozás érvényteleníti-e az átnézést: `adat/SEMA.md` 2.48 „Érvényesség” (DT665).
8. **A cikk-session kontextusa** (a memóriából, F243). Mintának kivonat, a scan- és hálókimenet fájlba (a fő szálba csak összesítő); az U1 olcsóbb modellel. A menet előtt a forma és a döntések megvannak; futás közben nem bővítünk, a leletet gyűjtjük; lépésenként mérjük az időt és a keretet. (cikk-session-kontextus-takarekos, kovetkezo-cikk-menetrend)
9. **A prózát író session a kiadásig megmarad**, takarításkor sem archiváljuk; döntései indoklással fájlban élnek, hogy elvesztése után új session átvehesse. Régi lapot nem generálunk újra régi hibával: motívumonként a teljes folyamaton megy át; a beavatkozás szintjét (cikk, egy kéz, generátor) az integrátor dönti. Lapot érintő diff jóváhagyása előtt három kérdés: érvényes-e minden hivatkozott döntés, aktuális-e a szám, olvasói-e a szöveg; az „adatból jön” csak a származást igazolja. Mintához (aranylaphoz) mérés előtt a minta teljességét ellenőrizd. (lezaras-rogzitett-lepesszam, lap-menet-szintje, lap-jovahagyas-elott, aranyminta-elobb)
10. **Fordítás.** Fordítási hibát elvként kezelünk: a héber–görög pár ugyanazt a magyar szót kapja (rangsor: terminológiatábla, Károli, BDB-fordítás, szótár). Új cikk hiányzó szótári fordítása a cikk menetében, előfizetői keretből, `vegrehajto-sonnet`-tel, változatlan prompttal. (forditas-nyelvkozi-egyseg, forditas-keret-es-menet)

## A4 és B5 — kötelező megállási pont

**A4** és **B5** nem azért állási pont, mert az ügynök autonóm, hanem mert a
2026.09.11-i modell-összehasonlításban *mindkét* ág átlépett egy besorolási
döntési ponton anélkül, hogy jelezte volna: a Sonnet-ág némán követte a
motívumnapló 5:29-re vonatkozó döntését, az Opus-ág némán felülírta — egyik
sem kérdezett (`ATALAKITASI_TERV.md.md` 520. sor). A menet ezen a két ponton
**megáll és kérdez**, akkor is, ha a válasz nyilvánvalónak látszik.

**Hogyan készítsd elő a döntést (bármely ⛔ pontnál).** A megálló feladat a `DONTESEK.md`-be (az ágon: a `dontesek/uj/<ágnév>.md` PR-fájlba, `BRIEF_SABLON.md` „Új döntés és nyitott tétel”) tételt nyit; a döntést a felhasználó hozza. Ha a döntés előkészítéséhez erősebb modell kell (például Opus), azt egy **külön sessionben vagy a chatben** végezd, a [`DONTES_KERDES_SABLON.md`](DONTES_KERDES_SABLON.md) kérdéssablonjával: az Opus javaslatot ad, nem dönt, és a végrehajtó/orkesztrátor modellje (a brief `modell:` sora) ettől nem változik. A döntés egy mondat és az opció száma a tétel „Döntés” oszlopában (🟡 → 🟢); a következő `/kovetkezo` a 2. lépésben onnan folytatja.

## Szereposztás — a mai valóság

A terv 5.1 pontja hat szerepet ír le (fő szál, `lexikai-scan` subagent,
`tanito-kereso` subagent, `szerkeszto` subagent, `ellenor` subagent, ember).
Az F8.9 óta két subagent van definiálva a `.claude/agents/` alatt
(`settings.json` továbbra sincs); a `szerkeszto` és az `ellenor` subagent
nem F8-tárgy (`F8_BRIEF.md` §3). A négy érintett szerep ma:

- **audit (B1, B10)** — nem subagent, hanem szkript-szerep: a B1-hez a
  `kuszob.py`, a B10-hez az `ellenoriz.py` (F7 D3 — az audit determinisztikus,
  a modell csak hibaforrás volna).
- **`lexikai-scan` (B2, B4)** — `.claude/agents/lexikai-scan.md`, haiku;
  kizárólag `lekerdez.py`/`jelolt.py` futtatása, fájlt nem ír.
- **`tanito-kereso` (B9, kivezetve: F178.4; archív: N327)** — `archivum/agents/tanito-kereso.md`, sonnet; a
  `sablonok/7_PaRDeS_tanitoi_kereses_sablon.md` (archív) szerint dolgozott, kizárólag a
  `[study-mappa]/naplok/[motívum]_tanitoi_kereses.md` fájlt írta. Új futása nincs.
- **végrehajtó (`/kovetkezo`, `/elteres`)** — alapesetben maga a session, subagent nélkül, ha a tényleges
  modellje egyezik a brief `modell` mezőjével (DT736: a brief egyszer olvasódik). Ezekben a parancsokban a `vegrehajto-*`
  subagent csak eltérő modellnél (ha a felhasználó nem kér új sessiont), csomagmódban és `külső:<név>`
  briefnél fut; a szabály: `.claude/commands/kovetkezo.md` 6. lépés. A `fuggetlen-ellenor` mindig subagent
  (friss kontextus kell hozzá).
- **Modell-ellenőrzés szerepenként** (a `CLAUDE.md` „Modell-ellenőrzés” részlete, F243). A kért modell: a briefet
  végrehajtó session és a végrehajtó subagent esetén a brief fejlécének `modell` mezője; a független ellenőrnél a saját
  subagent-fájlja `model` mezője (nem a briefé); kapu: `eszkozok/ellenor_modell_or.py`). A session-szerepenkénti modell és minimális ablak egyetlen helye `eszkozok/modell_szerepek.json`, a `start_session` előtti kapu `eszkozok/modell_szerep_or.py`; a brief `modell` mezője elsőbb; az orkesztrátor effortja: lásd „Sessionindítás”; a cím szerepe ahhoz igazodik. `külső:<név>` briefnél: `.claude/commands/kovetkezo.md` 6. lépés.

- **Az integrátor döntése a sessionnek fájlban él, nem üzenetben** (2026-11-23; a szerkesztő: „mehet”). Az integrátor a futó
  sessionnek szóló döntést (tartalmi döntés, lépésrend, egy korábbi döntés visszavonása) teljes szövegével és sorszámmal (`D1`, `D2`, …)
  küldi; a session első lépésként szó szerint beírja az ág döntésfájljába: `naplok/<tétel>_dontesek.md` (briefes menetben
  `F<nn>`, gyors sávon az ág neve a `claude/` nélkül). Egy sor: sorszám, dátum, kérdés – döntés – indok, a szerkesztő szava,
  ha van, és a visszavont sor sorszáma („visszavonja: D<n>”). A session **a fájl aktuális állapotát hajtja végre**, nem az
  üzenetek érkezési sorrendjét: végrehajtás előtt megnézi, jött-e újabb integrátori üzenet, és ha igen, előbb azt is beírja;
  a visszavont sort nem hajtja végre. Lépéshatáron és commit előtt újraolvassa; az átadó jegyzet hivatkozik rá, így session-
  és integrátor-cserénél sem vész el. A `DONTESEK.md`-be menő döntés ezen felül a `dontesek/uj/<ágnév>.md`-be is kerül
  (`BRIEF_SABLON.md` „Új döntés és nyitott tétel”). Az előre látható lépésrend a briefbe kerül, nem menet közbeni üzenetbe. *(Eset: a TEREMT-001 U2-je, #820:
  a sorrenden kívül érkező döntések miatt a seól-kapcsolat és a Nave-sorok be-, majd kikerültek; a #810 F231.19-e: egy később
  visszavont sémadöntés végrehajtva, 2026-11-23.)*
- **Kiinduló állapot:** a brief `alap:` mezője (`feladatok.py ellenoriz` kéri, `feladatok.py alap <n>` összeveti a mai
  main-nel); brief nélkül, üzenettel indított sessionnél az indító üzenet első sora `alap: …` (DT952; eset: a tervezőtábla).

### Futó és következő szálak

*A `CLAUDE.md` „Munkamód” 4. pontjának részlete (DT936; F243).* A szálak száma nincs korlátozva (a szerkesztő, 2026-12-13: „Feloldom a két munkafolyamatos korlátozást”); új szál csak
független bemenet és nem ütköző írás mellett indul (`IRANY.md`). **Az `IRANY.md` „Következő szálak” sorrendje felhatalmazás:** ha egy szál lezárul, az integrátor kérdés
nélkül indítja a sorban következőt (session indítása, a `/befogad` egyeztetése), és a beszámolójában utólag megmondja, mit
indított és miért. A szerkesztő szava csak irányváltáshoz (új sor vagy más sorrend az `IRANY.md`-ben), pénzhez, külső
közléshez és végleges törléshez kell. A `CLAUDE.md` „Munkamód” 1., 2. és 6. pontja a kéretlen tartalomra vonatkozik
(szöveg, tétel, döntés, új ötletből munka), nem az `IRANY.md`-ben már szereplő munka továbbvitelére. Új feladat a
`/befogad`-dal kerül be; a jóváhagyás az `IRANY.md`-ben szereplő munkánál az integrátoré, új irányú munkánál a
felhasználóé. Tartalmi döntésnél tétel a `DONTESEK.md`-be (ágon: a `dontesek/uj/<ágnév>.md`-be), majd megállás („A4 és B5”).

### Koordinációs munkafolyamat (F296)

```mermaid
flowchart TD
  I[Igény és forrás] --> K[KOV követelmény]
  K --> B[Brief és mérce]
  B --> D[Függés, írási terület, kapacitás]
  D --> U[Eszközillesztés: skill, agent, plugin, Team]
  U --> X[Végrehajtás és bizonyíték]
  X --> C{Kell sessionváltás?}
  C -->|igen| A[Önálló átadó és forrásellenőrzés]
  A --> X
  C -->|nem| E[Független ellenőrzés és kapuk]
  E --> P{Készül PR?}
  P -->|igen| M[Review, merge, main-ellenőrzés]
  P -->|nem| L[Helyi jelentés és lezárás]
  M --> L
```

| Szakasz | Felelős | Kötelező kimenet / megállás |
|---|---|---|
| 1. Igény | integrátor; szerkesztői döntésnél a szerkesztő | szó szerinti igény és forrás; `KOV-…` cél/korlát/elfogadás/bizonyíték; mérce-vakfolt. Eltérő vagy többértelmű cél: brief nem indul. |
| 2. Brief | integrátor | alap, hatókör, olvas/ír, függés, munkafajta, modell/effort, megállási pontok, mérés és következő lépés. `/befogad` ad végleges feladatszámot; a generált `FELADATOK.md`-t a session nem szerkeszti. |
| 3. Kiosztás | integrátor | egy gazda; fájlgazdák, függőségek, gépsor és kapuk; az eszközillesztés rövid indoka (skill/parancs, meglévő agent, plugin, Team vagy önálló végrehajtás). A munkasessionek száma nincs korlátozva (a szerkesztő, 2026-12-13); párhuzamosítás csak független bemenet és nem ütköző írás mellett. |
| 4. Végrehajtás | gazda | változás és mérés az eredeti követelmény-ID-hez kötve; technikai döntés indokkal naplózva; briefhatárt vagy szerkesztői döntést érintő kérdésnél megállás, `F<nn>-K<n>`/DT/N azonosítóval. |
| 5. Folytatás vagy átadás | gazda, irány integrátor | aktuális állapot, következő engedélyezett lépés és hátralévő munka tokenbecslése; az eszközillesztés eredménye és indoka. Csere előtt kész brief/indítási csomag, önálló átadó, forráshivatkozások, nyitott kérdések. Döntésanyagot nem rekonstruálhat az utód pusztán összefoglalóból (DT1124). Az automatikus tömörítés és szerepspecifikus küszöb az aktív döntés szerint marad. |
| 6. Ellenőrzés | független ellenőr; integrátor a tartalmi döntés gazdája | diff + követelmény/bizonyíték ellenőrzése; minden lelet javítva, indokkal elvetve vagy döntésre állítva. Gépi kapu csak a ténylegesen mért feltételt igazolja. |
| 7. Merge és lezárás | gazda vagy integrátor, a `CLAUDE.md` szerint | a pontos PR-fej CI-je, lezárt review és nyitott pontok; merge után main-ellenőrzés; első jelentéssor az eredeti igényre felel, a végén költség, mérés, becslés és maradék. |

**Szerephatár.** A szerkesztő őrzi az irányt, a felhasználói célt és a fenntartott döntéseket. Az integrátor felveszi és ütemezi a munkát, a döntési csatornát vezeti, tartalmi kérdésben az érvényes felhatalmazás szerint dönt, és a szerkesztőnek mérésre épülő ajánlást ad. A gazda felel a brief eredményéért, a saját ágáért és jelentéséért. Az író alügynök csak határolt részfeladatot kap, nem módosíthatja a célt. A független ellenőr nem írja át az ellenőrzött diffet; jelentése szó szerint kerül a feladatjelentésbe.

**Célőrző proaktivitás.** Az elfogadott brief teljes célja a felhatalmazás, nem csak az aktuális részlépés. Ezt a gazda közvetlenül a projekt szabályából követi, függetlenül attól, hogy a munkát a `/kovetkezo` parancs indította-e; többlépéses KOV/brief esetén a `.claude/skills/celorzo/SKILL.md` eljárását is alkalmazza. Minden mérföldkőnél az eredeti KOV-igényt és elfogadási pontot veti össze az állapottal; ha a briefen belül van még szükséges lépés, azt megnevezi, és végrehajtja újabb „mehet” kérése nélkül. Ha a következő lépés új hatókört, tartalmi/fenntartott döntést vagy a briefben nem engedélyezett visszafordíthatatlan műveletet igényel, megáll: röviden közli a bizonyítékot, az ajánlott döntést és a várható költséget. Így a „csak a kért lépés” szabály nem szakítja szét a már engedélyezett teljes feladatot; az új ötlet továbbra sem lesz önálló munka.

**Eszközillesztés és párhuzamosítás — minden integrátor- és gazda-sessionben, indításkor és átadás után.** A szabály nem függ a `/kovetkezo` használatától. Az `IRANY.md`, az aktív brief/KOV és az előző átadó beolvasása után, érdemi végrehajtás előtt az integrátor vagy a gazda azonosítja a következő engedélyezett lépést, majd ellenőrzi, van-e hozzá illő projekt-skill vagy parancs, meglévő célagent, illetve a jelenlegi Claude Code-menetben ténylegesen elérhető beépített eszköz vagy plugin. Ezzel együtt minden érdemi feladatnál bontsa fel a munkát elemzési, végrehajtási és ellenőrzési részekre, és **aktívan keresse a valóban független, párhuzamosítható munkacsomagokat**; ne várjon arra, hogy a felhasználó külön kérje a delegálást. Párhuzamosítson alágensekkel vagy Team-tagokkal, ha a várható falióra-időnyereség indokolja a külön kontextus, indítás, átadás és egyeztetés költségét. Ne bontson mesterségesen soros, szorosan függő vagy közös fájlt író munkát; ilyen esetben röviden rögzítse, miért célszerű az önálló végrehajtás. A feladat leírása szerint használja az illő, már elérhető eszközt; ne csak a prompt közvetlen említésére várjon. A választást röviden közli az indítás/kiosztás során, és átadáskor rögzíti: **választott eszköz és feladatköre / vagy „önálló végrehajtás” / az illeszkedés oka / várható előny és lényeges többletköltség**. Ha nincs illő eszköz, ezt indokkal mondja ki, és az engedélyezett munkát folytatja. A repo konfigurációja önmagában nem bizonyítja, hogy egy személyes vagy fiókszintű plugin telepítve van; elérhetetlen pluginlistánál az állapot „nem ellenőrizhető”, nem „nincs”.

**Alágens-brief, visszajelzés és üzenet az orkesztrátornak.** Minden alágens csak a részfeladatához szükséges célt, fájlokat/adatokat, korlátokat, függéseket és elfogadási feltételeket kapja meg; a teljes projektelőzményt ne másoljuk át, ha arra nincs szüksége. A főágens kontextusába az alágens rövid, döntésre alkalmas eredménye kerüljön: **következtetés vagy elvégzett változtatás / ellenőrizhető bizonyíték (fájl, sorszám, mérés vagy parancs eredménye) / nyitott akadály vagy függés / szükséges következő lépés**. Nyers napló, teljes fájlkimenet és a döntéshez szükségtelen részletek maradjanak az eredeti fájlban vagy artefaktumban; az alágens adjon pontos hivatkozást, és kérésre vagy vitás eredménynél csak a releváns részletet emelje át. A tömörítés nem hagyhatja el a döntéshez szükséges bizonyítékot, bizonytalanságot vagy hibát. A főágens őrzi a teljes célt, a függéseket és az elfogadási feltételeket, összeveti az alágensek eredményeit, és az összesített munkát ellenőrzi. Az orkesztrátornak küldött session-üzenet (gazda és minden más session; a szerkesztő, 2026-12-13: „A sessionok által küldött statusz üzenetek tömörebbek legyenek!”, „legyen ténylegesen szabály”, és a két pontra (az üzenetszabály és az orkesztrátori alágens-jelentés legfeljebb 5 sora) külön is: „szabály!”) első szava `ÁLLAPOT:`, `KÉSZ:` vagy `KÉRDÉS:`; az állapot és a kész-jelzés legfeljebb 2 sor (kb. 300 karakter), állapot csak változáskor megy; a kérdés legfeljebb 6 sor, ajánlással; a hosszabb anyag a közös jegyzetmappába kerül, az üzenetben csak az útvonala. Az orkesztrátor alágens-briefjében a jelentés legfeljebb 5 sor. Gépi kapu nincs (a szerkesztő: „most nem csinálunk kaput. de legyen ténylegesen szabály”, és a helyre: „MUNKAMENET.md-be”); ok és mérés: `CSAPDAK.md` „Üzenetforgalom”.

Az eszközválasztás a brief és az `IRANY.md` felhatalmazásán belül marad. Soros, szorosan függő vagy egyetlen fájlra korlátozott munkánál az egy gazda az alap; határolt elemzésre, kódolásra vagy ellenőrzésre meglévő alügynök való, ha a brief/rá hatályos döntés engedi. Agent Teamet akkor válasszon, ha legalább két elkülöníthető munkacsomag párhuzamosítható, és a tagok közti közvetlen egyeztetés érdemi; az egyíró-szabály, a munkamenetkorlát és az engedélyezés változatlan. Plugint csak akkor vegyen igénybe, ha a jelenlegi környezetben ténylegesen elérhető és olyan képességet ad, amelyet a projekt eszközei nem fednek le. Új, tartós agent-szerepet csak ismétlődő, stabil feladatkörnél javasoljon; új telepítést, konfigurációt vagy hatókörön kívüli szerepet ne kezdjen el engedély nélkül.

**Modellbontás — elsőként az alügynöki út.** A F241 DT1064 már jóváhagyta a magasabb ítélőképességű Opus tervező/ellenőrző és az olcsóbb Sonnet kódoló szétválasztását (`naplok/F241_IRANYITAS.md`, „D9” és DT1064); az F285 külön engedélyezett kivételként maga kódolt. Generátorjavításnál ezért az Opus maradjon a tartós kódterületet ismerő gazda: használja a kanonikus modultérképet, rögzítse a gyökérokot, a függéseket, az írandó fájlokat és az elfogadási próbát, majd ezt a szűk végrehajtói csomagot adja a Sonnet alügynöknek. A Sonnet csak a kijelölt fájlokat módosítsa; az Opus a kódot és a bizonyítékot ellenőrizze, a feladat szerinti független review pedig külön marad. Így az Opusnak nem kell minden gépi kódírást maga végeznie, és a Sonnet nem kezd teljes, ismételt repo-feltérképezéssel. A rövid átadó továbbra is költség, ezért a feladat össztokenjét mérni kell; megtakarítás automatikusan nem állítható.

**Agent Teams alkalmassága — a több szál koordinációs terhére célzott kiegészítés.** A F241 generátor munkájánál több gazdamenet ugyanazt a nagy kódfelületet tanulta újra, majd részletes átadókban rögzítette az állapotot (`naplok/F241_GAZDA5_atado_2026-12-09.md`, `naplok/F241_GAZDA6_atado_2026-12-09.md`; az F241 irányítás 2026-12-06-i tömörítésvesztési esete). A szerkesztő repo-n kívüli tapasztalata szerint több szál mellett az integrátori kontextus gyorsan megtelt és sok tokent vitt el; a heti mérés külön igazolja az integrátor-sessionök jelentős költségét, bár nem méri közvetlenül a Team hatását (`naplok/FOLYAMAT_VS_MUNKA_MERES_2026-12-07.md`). Teamet akkor használj, ha a vezető–Sonnet végrehajtó párosnál több, egymással is egyeztetendő technikai munkaszál van: a kódgazda közvetlenül megosztja a térképet, függéseket és bizonyítékot a fejlesztőkkel, elemzőkkel és tesztelőkkel; ők egymásnak is jelezhetnek. Ez nemcsak az integrátor közvetítését csökkentheti, hanem a valóban független részek párhuzamosításával a feladat falióra szerinti idejét is; ezt az összidő, javítókör és elfogadási pont mérésével kell ellenőrizni. A Team-tagok kontextusa különálló, ezért az első kódgazda tudása nem válik automatikusan közössé; a kódtérkép, az explicit átadás és az egyfájlos írásgazda továbbra is szükséges. Egyetlen soros, egy fájlos javításnál maradjon Opus→Sonnet alügynöki bontás vagy egy gazda.

Az integrátor marad a team lead, a cél, a KOV-követelmények, az ütemezés, a felhasználói döntések és a lezárás gazdája. A társak közvetlenül egyeztethetnek technikai függésről és eredményről; minden üzenet nevezze meg a brief/KOV azonosítót, az érintett fájlt vagy mérési bizonyítékot és a következő lépést. A tartalmi határ, a brief bővítése és a fenntartott döntés továbbra is az integrátori/szerkesztői útvonalon megy (`CLAUDE.md`, „Döntés az integrátoron át”). Minden fájlnak egy írója van; az auditor nem lehet az adott változtatás szerzője. A Team létszámát a kiosztott, valóban független részek határozzák meg, nem a szereptábla sorainak száma.

Az Agent Teams kísérleti és alapból kikapcsolt Claude Code-funkció. A projekt közös `.claude/settings.json` fájljában ne kapcsold be automatikusan: a bekapcsolás a szokásos alügynök-delegálást is Teamként indíthatja, és a Team külön sessionök miatt többlettokenbe kerül. Ha a brief megfelel a fenti feltételeknek, az integrátor interaktív CLI-indításnál (terminálban, nem a desktop appból) engedélyezze a funkciót, kérjen névvel és elkülönített írási területtel Team-tagokat, és ellenőrizze, hogy ténylegesen Team jött létre. Ha a részek nem választhatók szét, maradjon az egygazdás menet vagy a már dokumentált subagent/csomagmód.

**Mért (2026-12-12):** a desktop app nem indít Agent Teamet; részlet: `CSAPDAK.md` „Agent Teams a desktop appban”.

**Átadásmérés.** Az összehasonlítás mérési korlátai, mezői és futtatása az F296 briefben és a SEMA 2.91-ben vannak; ezt a pilotot nem kell minden munkamenetben betölteni.

### Az integrátor munkarendje

*A három feladat: DT1066 (a szerkesztő, 2026-12-06: „Igen, így”); a döntési jogkör: `CLAUDE.md` „Döntés az integrátoron át”.*

Az integrátor felső szintű, rögzített session (detach, pin; a címe „Orkesztrátor · indult ÉÉÉÉ-HH-NN ÓÓ:PP (<előd> után)”, a szerkesztő, 2026-12-07: „integrátor cserénél a session nevébe legyen beirva az mikor idndult”; minden Claude által elnevezett session címében az indulás időpontja áll, a szerkesztő, 2026-12-13: „Ne integrátor név legyen a sessionban hanem orkesztrátor . A session nevében legyen benne az inditás időpontja: ez szabály.”; kapu: `eszkozok/session_cim_or.py`). Nem hajt végre és nem közvetít: a munkát saját worktree-ben induló session végzi; az állapot a PR első sorában (Mérce · Állapot · Következő · Akadály), a tervlépés-táblában és a szál irányító fájljában él (lent, „Koordináció”). Három feladata van:

1. **A szerkesztő szeme.** Minden lépés végén maga olvassa az eredményt: a lapon, a helyén az új mondatokat, a mérést, a változás lényegét, nem a session összefoglalóját. A megállási pont mérését (DT1065) a javítótól függetlenül ő végzi. A „Rád vár” sort és a szerkesztő elé vitt állítást csak élő ellenőrzés (repó, `gh`, fájl) után írja.
   - **Követelmény-nyomvonal (F296).** Indításkor a brief minden `KOV-…` sorát összeveti a szerkesztő szó szerinti mondatával: cél, kötelező korlát, elfogadás és bizonyíték. Minden lépéshatárnál az állapotot és a következő bizonyítékot az azonosítóhoz köti; lezáráskor a független ellenőr külön kimondja, hogy az eredmény a célmondatot teljesíti-e. A gépi ellenőrzés csak azt igazolja, hogy a nyomvonal minden állomása jelen van és azonosítóval hivatkozott; tartalmi megfelelést nem állapít meg.
2. **Az út őre.** Minden lépéshatáron: a legrövidebb úton vagyunk-e, és mennyibe került a lépés a becsléshez képest (session-óra, újragenerálás). A becslés másfélszeresénél vagy visszatérő hibafajtánál megáll, külső átnézést kér (három külső modell, körönként kb. 0,5–1 USD; minta: `naplok/KULSO_JAVITASI_MODSZER_2026-12-05/kerdes4.py`), és ajánlással megy a szerkesztő elé. **Akadály-szemle** (DT1019; `python eszkozok/akadaly_szemle.py`) cserénként és naponta: a mért lassítók mindegyikére egy javaslat, kész eszközzel összevetve vagy saját skill, parancs írásával (az 5+ lépéses vagy hibából kilábaló eljárás a harmadik előfordulásnál); az integrátor-átadó „Javaslat a lassúság ellen” szakasza.
3. **Döntés-előkészítő.** A szerkesztő elé egy ajánlás megy árral és haszonnal, nem lehetőséglista; a szerkesztő szavát szó szerint idézi. A technikai és az `IRANY.md`-n már álló kérdést maga dönti el, és utólag jelzi (kérdés, döntés, ok, melyik session). Munkánként egy végső átnézés kerül a szerkesztő elé, benne az addigi döntések táblában. Az `IRANY.md`-sor pontos azonosítóval, móddal és a döntés dátumával áll; fejből írt sort előbb az eredeti döntéssel vet össze.

Nincs figyelőkör és nincs közvetítés, kötegelve dolgozik (DT1085; a szerkesztő, 2026-12-07: „Igen, mehet”; mért: az integrátor a keret 36,2%-a, `naplok/FOLYAMAT_VS_MUNKA_MERES_2026-12-07.md`): csak a szerkesztő szava és a sessionök eredményt hozó jelentése (PR, kérdés, megállás) ébreszti, a CI háttérfigyelése jelez; köztes „fut / vár” jelzésre nem válaszol, a várakozás alügynökön megy; az általa indított session a körét csak eredménnyel zárja, a saját várakozását háttérben tölti; a brief akkora, hogy egy sessionbe férjen (a kontextus-figyelmeztetés 300 ezernél: „Lépéshatári átadás”), a vizsgálat és a nyers kimenet alügynökön (lent, „Keret”); állapotért a PR első sorát olvassa, a sessiont nem kérdezi; egy órája nem commitoló, tétlen sessiont megkérdez. Az azonosítóját nem küldi körbe: ami a sessionnek szól, a repóban van.

- **Koordináció** (DT1063). A több sessionen átívelő vonal (a generátor gazdái) döntései és nyitott kérdései szálanként egy fájlban, a main-en: `naplok/F<nn>_IRANYITAS.md` (ma: `naplok/F241_IRANYITAS.md`). Az integrátor kis, csak dokumentumot érintő PR-ral írja és olvasztja be; a gazda ágára integrátori commit nem kerül. A gazda indításkor, lépéshatáron és commit előtt az `origin/main`-ből olvassa (`git fetch origin && git show origin/main:naplok/F241_IRANYITAS.md`), és a fájl aktuális állapotát hajtja végre. A gazda kérdése az ágára kerül (jelentés vagy átadó a `naplok/`-ban, pusholva) azonosítóval (`F<nn>-K<n>`) és `var` állapottal, első mondata a köre záró üzenetének első mondata; az integrátor a fájl „Nyitott kérdések” táblájába veszi, és ott válaszol (`valaszolt`). Repón kívüli döntésfájl, VPS-re másolás nincs. Az egy ágon futó session döntésfájlja (`naplok/<tétel>_dontesek.md`, fent „Szereposztás”) marad.
- **Sessionindítás.** Kifejezett modell és effort (alap: medium; high csak értelmező prózához, határhoz, tervezéshez, az orkesztrátor (kapitány) legalább medium efforttal megy, a mérlegelést igénylő tervezést tiszta kontextusú alágens (Opus, xhigh; a szerkesztő, 2026-12-20: „legyen mindig extra effor a tervező”) végzi (a szerkesztő, 2026-12-19: „elfogadom az összes pontot”; F241-D42; ez felülírja a 2026-12-13-i szót: „Oreksztrátor mindig high.”; ez felülírja a 2026-12-10-i szót: „semmi nem igazoljan a magasabb szintet”; gépi kapu: `eszkozok/modell_szerep_or.py`, `effort_min`; a 2026-11-30-i „ez új integrátorok mindig high effortal induljanak” szót is felülírja a D42); ahol lehet, olcsóbb modell dolgozik — a szerkesztő, 2026-12-10: „takarékoskondjunk a tokennel, ahol lehet olcsóbb modell dolgozzon”; gépi munka Sonnet vagy Haiku); a kártyás indítás az integrátor modelljét örökli, utána `set_session_model` és effort. Futó session modelljét nem váltjuk: a váltás után a teljes kontextus gyorsítótár nélkül töltődik be újra (mért, 2026-12-10: három váltás kb. 560 ezer token; a szerkesztő: „átállitáskor a teljes kontextus beolvssa újra, meglehet ez pazarlás volt, és nem hoztad elém”). Az olcsóbb modell az indításkor vagy a következő sessionnél jön; futó sessionnél csak árbecsléssel, a szerkesztő szavára. Indítás előtt: ír-e közös fájlt futó ággal, hoz-e új adatot (a fogyasztók átkötése egy sessionben), hány átnézést szül. Üzenet-indította fordulóban csak kártya indítható: az előre látható következő sessiont a szerkesztő fordulójában indítja, készenlétben.
- **Két gép** (DT1022; tények: `CSAPDAK.md` „Két gép”). A gépválasztás az integrátoré, munkafajta szerint: lapgent vagy teljes kaput futtató session a VPS-en (`BibliaLex` környezet), a többi a helyi gépen; nehéz futás mindkét gépen csak a gép sorában (a VPS-en 3 hely, lapgen-osztályúból gépenként egy; F254). A commitolt generált lap a VPS Python 3.11-es futásából jön. A VPS-session lépéshatáronként pushol, átadója és döntésfájlja az ágon van. Ha a VPS 15 percig nem érhető el, a munka a pusholt fejről a helyi gépen folytatódik. Ha a diff a lapgen-tesztsort is futtatná, a helyi `push_elott.py` megáll és a VPS-re utal (felülírás: `--helyi-lapgen`; a szerkesztő, 2026-12-05: „igy legyen”).
- **Merge** (a gazda a saját PR-ját is, a `CLAUDE.md` „Git” feltételeivel; DT1127). Zöld CI a pusholt fejen (`--match-head-commit`), a PR nyitott pontjai elolvasva; draft vagy ellenőrzésre váró PR nem megy be; közös fájlú PR-ok sorrendben; lapot újrageneráló második PR előtt újragenerálás; merge után a main CI-je, piros main-re azonnal zöldítő PR. Gépi végrehajtása alügynökön át, nem az integrátor kontextusában (DT1071; l. „Keret”): `python eszkozok/merge_kesz.py <PR>` (egy kimeneti sor; kilépési kód 0 bent, 1 nem olvasztott, 2 hívási hiba; #1039).
- **Keret** (a szerkesztő, 2026-11-30: „csináljuk meg”). A kontextus-plafont az `eszkozok/kontextus_figyelo.py` hook jelzi (egy szint, 300 ezer, a kapitánynak és a gazdának egyaránt: F241-D42, D45; a `PARDES_CSERE_KUSZOB` környezeti változóval felülírható). Merge-kérésnél `get_usage` a küldőre, naponta egyszer `keret_meres.py`. A munkasessionek száma nincs korlátozva (a szerkesztő, 2026-12-13); a párhuzamosság feltétele a független bemenet és a nem ütköző írás. PR-frissítés, CI-javítás, batch, és az integrátor gépi lépései (CI-várás és merge, jegyzet-leltár és doku-PR, helyőrző-átírás, archiválás): Sonnet vagy Haiku. Alügynökön megy, és csak az eredménysor vagy a következtetés jön vissza, nyers kimenet nem: az integrátor gépi lépése (DT1071), és minden felmérés, olvasás, elemzés is (DT1109); a sessionlistát az integrátor csak szűrve kéri (`linked`, `limit`), nagy fájlból csak a kellő szakaszt olvassa (DT1110; a kettőre a szerkesztő, 2026-12-08: „menjen a két szabály az új integrátorhoz”). Workflow csak a terv taskjára, a szerkesztő taskonkénti jóváhagyásával (D54): a tervező a terv írásakor a task `vegrehajtas` mezőjében javasolja keretbecsléssel és lépés-, alágens- és időkorláttal, a szerkesztő mondata szó szerint a sorba kerül, a `workflow_jovahagyas_or.py` hook a jóváhagyás nélküli indítást elutasítja (a szerkesztő saját kérésére kijárat: `PARDES_WORKFLOW_SZABAD=1`, csak ő állítja); prózára soha; minden Workflow-s task után mérés (`keret_meres.py --taskok --ki naplok/KU14_meres/task_kontextus.tsv`).

## Kontextus-őrzés (F32, KONTEXTUS)

Az ISTENTISZT-001 pilot minősége abból jött, hogy egyetlen összefüggő tematikus
tanulmány volt az alap, amelyet egy kéz írt gondolatmenetként, és minden későbbi
lépés ebből renderelt. A munka három fajtája:

- **adat** (import, szótárfordítás, LXX-megfelelő, licenctábla, Károli–Strong, CI,
  szkript): a motívum átlátása nem kell hozzá; csomagmód, modellkiosztás és
  subagent szabadon használható.
- **ertelmezo** (tematikus tanulmány, kereszthivatkozás-napló, értelmezés, kivonat,
  a jelentéstartomány kiválasztása a D50 szerint, a `motivumok/[ID].md` kézi forrása).
- **folyamat** (szabály, sablon, orkesztrátor): csomagolható, ha nem ír motívumfájlt.

A fejléc `munka` mezője (`BRIEF_SABLON.md`) jelöli; a négy szabály:

1. **Az értelmező réteg egy kézben készül.** Egy motívum értelmező rétegének prózáját
   egy brief írja, egy modellel (`DONTESEK.md` DT-F32b: az értelmező modell; jelenleg `opus`).
   Nem kerül csomagba, és nem osztható író subagentekre. A session-határ megengedett:
   ha a kontextus nem fér el, a folytató session ugyanazt a briefet viszi tovább, és a
   3. szabály szerint az egészet olvassa.
   - *Kivétel:* csak olvasó subagent (például `fuggetlen-ellenor`, audit-szkript)
     értelmező menetben is futhat. Író subagent nem futhat.
   - A csomagmódba `munka: adat`, valamint motívumfájlt nem író `munka: folyamat`
     feladat kerülhet.
2. **A forrásdokumentum próza-elsőbbségű.** A `motivumok/[ID].md` összefüggő érvelés
   markerekkel, amelyekből a generátor kinyeri az adatot; nem adatséma, amelybe
   prózamezők vannak beszúrva. Az `adat/SEMA.md` a kinyerést írja le, nem a dokumentum
   szerkezetét. A forrássablon (`9_PaRDeS_motivum_forras_sablon.md`) szakaszsorrendet
   és markereket adhat, mezőhatárokat nem.
3. **Aki motívumba ír, az egészet olvassa.** Ha egy feladat `ir` listájában
   `motivumok/[ID]`, `tematikus_lezart/[ID]*` vagy `lexikon/[ID]*` szerepel, az `olvas`
   listájának kötelezően tartalmaznia kell a motívum teljes tematikus tanulmányát és
   kereszthivatkozás-naplóját. A javító körökre is érvényes. A `feladatok.py`
   ellenőrzi (`ellenoriz`, `fuggesek`; szabályleírás: `naplok/KONTEXTUS_szabalyok.md`).
4. **A lánc próbája megelőzi a szerkezet véglegesítését.** A B-szerkezet forrássablonja
   (#23 M1) csak akkor véglegesíthető, ha (a) egy motívum teljes értelmező rétege a fenti
   szabályok szerint elkészült, és (b) az eredmény hozza az ISTENTISZT-001 mércéjét
   (L1–L7 + a DT2 két rés-szabálya, a #10 szerint; DT68 (2), DT74 (5)). A próba helye: `DONTESEK.md` DT-F32a.

A csomagba sorolást a `python eszkozok/feladatok.py csomag <id> …` ellenőrzi; a
`/kovetkezo` csomagjavaslat előtt kötelezően futtatja.

### Lépéshatári átadás

*A `CLAUDE.md` „Munkamód” 10. részlete; szerepenként a szerkesztő, 2026-12-21: „Csináld meg a szabályokat. E szerint működjön!” és „Adjuk át ezt is egy gazdának” (F241-D53). A korábbi alakok és a szerkesztő mondatai: `CSAPDAK.md` „A kontextus-plafon története”.* Automatikus csere nincs, a végrehajtó subagenteknél sem (`IRANY.md` „Így dolgozunk”).

| szerep | átadás | kemény határ |
|---|---|---|
| kapitány/orkesztrátor (Opus, 1M) | 300 ezernél átadó a repóba (csak a tervtáblában nem álló élő ügyek), csere a szerkesztő szavára, az utód a tervtáblából indul; a csere oka a költség: minden forduló a teljes kontextust olvassa | nincs; a 850 nem rá szól |
| gazda (Opus, 1M) | 300 ezer után az első lépéshatáron (PR kész, KÉSZ elküldve) handoff (`/csere` alapmód), szól a kapitánynak, aki utódot indít; lépés közepén nem cserél | 850 ezer (állj meg a lépés végén; a tömörítés kb. 970 ezernél); odáig csak akkor megy, ha a kapitány nem tud utódot indítani, a handoffot ekkor is a küszöbnél írja |
| mérő/kódoló gazda (Sonnet, 400k) | 300 ezernél azonnal handoff, új lépést nem kezd | a tömörítés kb. 368 ezernél (kb. 68 ezer tartalék) |
| alágens | nincs; a jelentés rövid, a részlet fájlba (lent, „Alágens-brief, visszajelzés és üzenet az orkesztrátornak”) | — |

Átmenetileg, amíg a `kemeny_csere` kapcsoló (`adat/kapu_modok.tsv`) `bukik`, a kapitánynak és a gazdának 500 ezer a kötelező határ (`eszkozok/kemeny_csere_or.py`), a kapitány pedig 300 ezernél az átadó után elindítja az utódját, aki jel nélkül átveszi a munkát (a szerkesztő, 2026-12-27: „az utódnak nem kell várnia átvétel üzenetre , eztc töröld”); az előd onnantól nem indít és nem ír, csak továbbít (`.claude/commands/csere.md` „Csere-utód”).

Gép: `kontextus_figyelo.py` (jelzés `KONTEXTUS-<küszöb>`; a szerep a session címéből: „Kapitány”, „Orkesztrátor” vagy „Integrátor” kezdetű cím orkesztrátor, más cím gazda, cím nélkül mindkettőnek szól (a régi címszabály: `CSAPDAK.md`); PreCompact-utasítás és SessionStart-emlékeztető; ablaktábla: `eszkozok/kontextus_ablak.json`; DT1168). Az „egy kéz” (K1) egy modell, amely az egész prózát olvassa, nem egy session. Cserénél az előd a végén leválik. **A csere alapmódja** (2026-12-13): repóbeli átadó + `handoff:handoff`-mutató (`CSAPDAK.md` „Az átadó önálló”; `F241-K56`).

*Ha a szerkesztő átadót kér:* minden döntés indoklással fájlba kerül; a tervlépés bemenete az `adat/terv_bemenetek.tsv` (SEMA 2.82; E45), az átadó a táblára hivatkozik. Csere előtt `python eszkozok/jegyzet_leltar.py --kapu` (nyitott ágon `--alap HEAD`): a jegyzetmappában maradt tartalmi fájl a `naplok/`-ba megy, vagy indokkal az `adat/jegyzet_leltar_kivetelek.tsv`-be (SEMA 2.84; F251). Átadó: E48, `gepsor.py leszed`; `CSAPDAK.md` „Az átadó önálló”.

## Rövid sávok

*A `CLAUDE.md` „Git” rövid-sáv sorának teljes szabálya (DT886, DT919; F243: a `CLAUDE.md`-ből áthelyezve). A nehéz kör
(brief, `/befogad`, független ellenőr, javítókör, teljes push előtti kapu) ott kötelező, ahol tartalmat véd; a látható
olvasóhibát nem ez a kör javítja. Ez a szabály lépést vesz el, nem ad hozzá.*

- **Design (DT886)** — két fokozat, mindkettő az ágas előnézetben (8775–8779) jóváhagyott lappal; a 8765 a `main` tükre, oda
  meg nem nézett változás nem kerül.
  - *Apró igazítás* (`DESIGN-APRO`): a diff csak az `eszkozok/olvaso_szerver/statikus/*.css` és az
    `eszkozok/olvaso_szerver/konfig/arculat.json` fájlt érinti. Brief, `/befogad` és független ellenőr nélkül megy: ág →
    előnézet → a felhasználó élőben igazíttat → commit `DESIGN-APRO: …` előtaggal → PR → zöld CI → merge. A PR leírásában
    áll a felhasználó által nézett commit hash-e; merge csak akkor, ha ez a PR feje (a jóváhagyás utáni commit új nézést
    kér). Ha a diff más fájlt is érint, a menet nem `DESIGN-APRO`, hanem új funkció.
  - *Új funkció*: vászon csak változatok közti döntéshez; a brief a vászon-döntésből előre készül, egy `/befogad`-dal, a
    letöltési engedéllyel együtt; a független ellenőr csak a kódot nézi (a kinézetet a felhasználó hagyta jóvá az
    előnézetben); a nézett hash szabálya itt is áll. A merge után a tükör újraindítása az orkesztrátor lépése.
- **Gyors sáv az olvasóra (`OLVASO-GYORS`, DT919):** a diff csak az `eszkozok/olvaso_szerver/` alatti fájlokat érinti (kód,
  sablon, statikus fájl, mérce); adatot (`adat/`, `konkordancia/`, `lexikon/`), generátort (`eszkozok/lapgen/`,
  `eszkozok/lexikon_general.py`) és adatbázis-építést (`eszkozok/sqlite_epit.py`) nem. Brief, `/befogad`, független ellenőr
  és javítókör nélkül megy: ág → javítás → `python eszkozok/push_elott.py --reszleges` (az olvasó gyors tesztjeivel) →
  ágas előnézet → a felhasználó megnézi → commit `OLVASO-GYORS: …` előtaggal → PR → zöld CI → merge. A nézett hash
  szabálya (DT886) itt is áll. Ha a diff más fájlt is érint, a menet nem gyors sáv. Az újonnan észlelt olvasóhiba nem
  N-tétel, hanem gyors sávos javítás; N-tétel csak akkor lesz belőle, ha a javítás nem fér a gyors sávba.
- **A nehéz kör helye (DT919):** a független ellenőr, a javítókör és a teljes push előtti kapu az adatot, a generátort, a
  lapon megjelenő prózát vagy az adatbázis-építést érintő menetben kötelező. Briefes menetben is elmarad a független
  ellenőr és a javítókör, ha a diff (a brief fejlécén, a jelentésen és a `naplok/` fájljain túl) a gyors sáv határán belül
  marad; az ágas előnézet és a felhasználó nézése nem marad el (`.claude/commands/kovetkezo.md` 9. lépés).

## Menet-ellenőrzés: előjavítás, ellenőrzési szint, lassú tesztek, helyi zár (F188)

*A brief-menetek (`/kovetkezo`, `/elteres`) ellenőrzési lépései. Ez a kanonikus helyük (DT722); a parancsok és az ügynökök csak hivatkoznak ide. A gépi részletek a hivatkozott szkriptek docstringjében állnak.*

### Talált hiba

*A `CLAUDE.md` „Munkamód” 5. pontjának részlete (DT935; F243).* Minden talált hiba sorsa: javítva / elvetve egy sor
indokkal / a szerkesztőre vár; „majd egyszer” tétel nincs. Ugyanazon a területen (a futó munka fájljában vagy moduljában) talált, döntést nem kérő hiba a futó PR-ban javul, nem lesz külön tétel (szerkesztői döntés, 2026-12-04, DT1047). Ami helyben javítható, és nem kell hozzá tartalmi döntés, azt
ugyanabban a menetben javítod; a brief fájllistája ebben nem határ. A brief határán kívüli gépies, apró javítást (nincs
tartalmi döntés, néhány sor, más futó ág fájljához nem nyúl) kérdés nélkül elvégzed, külön commitban, és a jelentésben
„A brief határán túl javítva” alatt felsorolod. Ami ennél nagyobb, arról azonnal kérdezel, nem csak a jelentésbe írod; a
jelentés „nem javítottam” tételének az integrátor még aznap gazdát ad, vagy kijavíttatja. Hamis vagy félrevezető olvasói
tartalom nem vethető el.

### Az ellenőrzés lépései

1. **Előjavítás a commit előtt (T3).** A végrehajtó minden commit előtt futtatja: `python eszkozok/ellenorzes/elojavit.py --ir`. A szkript a diff által érintett fájlokon dolgozik. Gépiesen javítja az E32 zárójeles helyőrzőjét és az E8 adatidézet-formázását, a többit jelzi, és a jelzést a végrehajtó javítja. Az E5-nél jelzett törlésnél a végrehajtó dönt a szándékról. Ha a törlés szándékos: `--e5-jelol --ir --commit-uzenet-fajl <üzenetfájl>`. Hogy mit javít és mit jelez, azt a szkript docstringje írja le.
2. **Ellenőrzési szint (T5).** A szint a brief meglévő `munka` és `ir` mezőjéből jön, új fejlécmező nincs. Levezetés: `python eszkozok/feladatok.py szint <nn>` (befogadáskor `--extra <fejlécfájl>`).

   | Szint | Mikor | Független ellenőr | Javítókör |
   |---|---|---|---|
   | `teljes` (alapértelmezés) | minden feladat, amely nem könnyített: `munka: ertelmezo`; régi fejléc `ir` nélkül; üres `ir`; az `ir` bármely eleme, amely nincs a könnyített listán (adat, motívum, lexikon, forrás, sablon, nyílt adatkészlet, új mappa, szkript), glob vagy perjel nélküli könyvtárnév; és mindig az olvasói kimenetet előállító kód (`eszkozok/olvaso_szerver/`, `eszkozok/olvaso_pilot/`, `lexikon_general.py`, `olvasoi_kapu.py`, `nyilt_mag_export.py`, `*general*.py`) | a teljes ellenőrzőlista | legfeljebb 2 |
   | `konnyitett` | csak ha az `ir` **minden** eleme a szűk, kifejezett listára esik: dokumentáció és koordináció (a `naplok/` szöveges `*.md` fájljai — a `.py`, `.tsv` és minden más nem —, `dontesek/uj/`, `nyitott/uj/`, `*_BRIEF.md`, a folyamat-dokumentumok), teszt (`teszt_*` / `test_*`, `tesztek/`), CI és parancs (`.claude/`, `.github/`, `eszkozok/ellenorzes/`, `feladatok.py`); a lista egyetlen helye: `eszkozok/feladatok.py` `SZINT_KONNYITETT_*` és `SZINT_OLVASOI_*` (DT721 (c)) | a könnyített lista (`.claude/agents/fuggetlen-ellenor.md`, „Ellenőrzési szint”); kód nélküli dokumentum-PR-on nincs (D44: `/pr-kor` 3.) | legfeljebb 1 |
   | `gyors` | nem brief-feladat: a lexikonlap szövegszintű javítása, amely a `/lap-javit` 7. pontjának mind a négy feltételét teljesíti (F209) | nincs | nincs (piros CI: rendes útra) |

   A `gyors` szint szabálya és menete a `/lap-javit` 7. pontjában áll (`.claude/commands/lap-javit.md`); a PR-on a CI teljes egészében kötelező. A `feladatok.py szint` ezt nem vezeti le (N159).

   **Kivétel: a rövid sávok.** A `teljes` sor olvasóikód-feltétele (`eszkozok/olvaso_szerver/`) a rövid sávra nem
   vonatkozik: a `DESIGN-APRO` és az `OLVASO-GYORS` diff, valamint az a briefes menet, amelynek diffje a gyors sáv határán
   belül marad, független ellenőr és javítókör nélkül megy (DT886, DT919; „Rövid sávok”, `/kovetkezo` 9. lépés).

   - **Minden szinten megmarad:**
     - a PR teljes CI-je (E1–E37; a szint egyetlen szabályt sem kapcsol ki);
     - a modell-ellenőrzés;
     - a brief minden G/D pontja és ⛔ pontja;
     - az adattáblák sorszám-változása (E17, DT3), ha a diff `adat/` vagy `konkordancia/` táblát érint;
     - a proveniencia (A1) minden adatállításnál;
     - a `teves` besorolás csak saját lekérdezéssel.

     A könnyített szint két dolgot hagy el: a tartalmi A3–A6 pontokat (a diffben nincs tartalmi réteg) és a második kört.
   - **Eszkaláció.** Ha az ellenőr könnyített szinten tartalmi réteget vagy olvasói kimenetet talál, a teljes listára vált, és ezt a jelentésben egy önálló, sor eleji sor gépileg jelzi (`SZINT-ESZKALÁCIÓ: konnyitett → teljes`), bárhol a jelentésben. A `/elteres` a javítókör-korlátot a levezetett szint és az eszkaláció nagyobbikából veszi (K = 2); gépi olvasás: `python eszkozok/feladatok.py szint <nn> --jelentes <fájl>`.
   - **A formai tétel nem nyit új kört.** Akkor nincs újraellenőrzés, ha egy javítókör minden tétele `mechanikus` és formai: CI-szabály szerinti formai hiba, amelyet az előjavító javított, vagy amelyet a CI zöldje igazol. Ilyenkor a zöld CI zárja a kört, és a körszámláló nem nő. Tartalmi vagy adatot érintő tétel mindig újraellenőrzést kap.
3. **Lassú tesztek csak érintettség esetén (T4).** Futtatás: `python eszkozok/teszt_futtat.py --diff origin/main`. A lassú olvasó-szerver tesztek (`teszt_arculat.py`, `teszt_szintek.py`) csak akkor futnak, ha a diff a lefedett fájljaikat érinti; a lista egy helyen áll: `eszkozok/teszt_futtat.py` `LASSU_LEFEDETT` (az olvasó-szerver és importfüggései, köztük az `eszkozok/olvaso_pilot/`; a `teszt_szintek`-nél az `adat/` és a `konkordancia/` is). A CI ezeket a teszteket nem futtatja, ezért ha a diff érinti őket, helyben kötelező futtatni; ha nem érinti, a futás kiírja, melyik tesztet nem futtatta, és miért. A szabály a végrehajtóra és a független ellenőrre is vonatkozik.
   - **3a.** A független ellenőr a generált kimenetet nem olvassa (DT742); hatókör és kivétel: `.claude/agents/fuggetlen-ellenor.md` „Hatókör”.
4. **Egyszerre egy helyi teljes ellenőrzés (zár).** Az `eszkozok/ellenorzes/futtat.py` és az `eszkozok/teszt_futtat.py` helyi futása közös fájlzárat vesz (`~/.pardes/ellenorzes.zar`, a worktree-k között közös); foglalt zárnál vár, a halott vagy 120 percnél régebbi zárat átveszi (DT723). A részletek egy helyen: `futtat.py` `HelyiZar`.
5. **A gép sora a nehéz futásokra.** A lapgen-futás és a teljes push előtti kapu a gép közös FIFO-sorában fut (`eszkozok/gepsor.py`, `~/.pardes/gepsor/`); kézi „szabad” jelre nem kell várni. A sor gépenként alap 1 futást enged, a lapgen-osztályú (`--kizarolagos`) futásból mindig csak egyet (F254). A teljes `push_elott.py` magától beáll (kizárólagosan, ha a lapgen-tesztsort is futtatja); a lapgen tesztjei kézzel így: `python eszkozok/gepsor.py futtat --kizarolagos --leiras "<mi fut>" -- python eszkozok/lapgen/tesztek/futtat.py`. Diagnosztika és mérés `futtat --hatul`-lal: csak akkor indul, ha senki nem vár. A csak dokumentumot érintő teljes kapu sor nélkül fut (F252). **A teljes kapu PR-onként egyszer fut** (F276): munka közben `--gyors`, köztes pushhoz `--reszleges`, a teljes a PR végső fején, merge előtt (csak dokumentum-PR-on a gyors próba, a teljes kaput a CI adja, `--teljes` kényszeríti); a részleges mód a lapgen-tesztsort csak az utolsó zöld futása óta változott fájlokra futtatja újra, a sablontábla puszta szövegváltozásán (csak a `mondat` oszlop) helyette az osztálykapu fut (`push_elott.py` leírása). Ki fut, ki vár: `python eszkozok/gepsor.py allapot`; mennyit vártunk: `gepsor.py naplo`; a halott jegy kezelése és az elavult fejű jegy: a `gepsor.py` leírása (»Fej-kötés«). A sort mindig a zár előtt veszed, soha nem a zár alatt.
6. **`/code-review high` a nehéz kör PR-ján (F251).** A levezetett `teljes` szinten, a `fuggetlen-ellenor` előtt fut; minden lelet javítva vagy egy sor indokkal elvetve, és a jelentésben az ellenőri szakasz előtt „Code-review” szakasz áll (gépi: `feladatok.py ellenoriz`, a 251-es feladattól).

## Generátor-tények

- Az új lapgenerátor (`eszkozok/lapgen/`) gazdája induláskor a `python eszkozok/lapgen_terkep.py` kimenetét
  (`eszkozok/lapgen/TERKEP.md`, E46) olvassa, a kódot csak célzottan. A próbakimenet (`--kimenet`) repón kívülre megy; a
  `generalt_proba/` verziózott, a `lexikon/` alá a generátor nem ír (`eszkozok/lapgen/fo.py`).
- A kódot az `Explore` alágenssel olvassa, pontos kérdéssel (melyik függvény, melyik kulcs, melyik lapszakasz); a teljes
  fájlt csak a szerkesztendő részre nyitja meg (F251).
- A régi `general.py` tényei (élesíthető célok, a ⭐ 3+ küszöb helye): `CSAPDAK.md` „A régi generátor tényei”.

## C) szakasz — a lexikon-generálás tényleges hatóköre

A terv 462. sora (F6-szakasz) és a C1/C2 sor korábban „0-8. szakasz
generálva"-t és „9. szakasz = Nyitott kérdések"-et állított — ez azóta a
LEXV2_2 (v2 oldalszerkezet) és a RENDER_BRIEF.md v4 (1. menet) miatt kétszer
is módosult. **Ma érvényes állapot** (`sablonok/6_PaRDeS_lexikon_oldal_sablon.md`
v3, `eszkozok/lexikon_general.py`):

- **generált** szakaszok (10 blokk, `general.py --cel lexikon`): Tartalomjegyzék,
  Jelmagyarázat, 1. Előfordulások, 1/b. Kizárt és vizsgált helyek, 2. Szótári
  háttér, 3. LXX-fordítói döntések, 4. Kereszthivatkozások, 5. Kapcsolatok,
  8. Irodalom és idézés, Kolofon.
- **rés** (hét, `res_blokkok_alkalmaz()`, RENDER_BRIEF.md G1–G4): `kivonat`,
  `2b`, `miert_fontos`, `minosites`, `alatamasztas`, `ertelmezes`,
  `modszertan` — fejlécsoruk a `adat/res_forras.tsv`-ből, törzsük vagy a
  motívum tematikus tanulmányából/kereszthivatkozás-naplójából
  (`forras=tanulmany`), vagy — csak a 0-kapcsolatú motívumok
  `alatamasztas` résénél, és a KIRALY-001 `alatamasztas` résénél —
  a `res_forras.tsv`-be előre rögzített, adatból vezetett mondatból
  (`forras=adat`, G16/D26, RENDER_BRIEF.md D28). A `forras=lap` a
  RENDER_BRIEF.md 2. menetének végére (R2.3) megszűnt: mind az 56 sor
  `tanulmany` vagy `adat` forrású (`adat/res_forras.tsv`). A lexikonoldal
  ezeket a szakaszokat is a generátorral kapja; **kézzel csak a
  tanulmányban szerkeszthetők** (G4). A lexikonoldal első sora fájl-szintű
  gépi jelölést hordoz (`<!-- GENERÁLT: general.py --cel lexikon | rések:
  [forras_study] -->`, R2.5) — nem tévesztendő össze a 10 blokk saját
  GENERÁLT-KEZDET/VÉGE jelölésével.
- a **törzscikk** (`lexikon/[ID]_TORZSCIKK.md`, `general.py --cel torzscikk`)
  a lexikonoldalból renderel, önálló kézi rész nélkül (G7); a törzscikk
  a 【NAPLO...】 folyamat-jelölő blokkokat és a fájl-szintű GENERÁLT-sort
  is eltávolítja (K9: egyik sem jelenhet meg a törzscikkben).
- **A rések mai állapota** (a `CLAUDE.md`-ből áthelyezve, F243; a fenti „hét rés” a RENDER_BRIEF 2. menetének állapota):
  a `lexikon/[ID]_TUDOMANYOS.md` nyolc rése `kivonat`, `2b`, `miert_fontos`, `minosites`, `alatamasztas`, `ertelmezes`,
  `tanitoi`, `modszertan` (a `tanitoi` a DT276 óta, kivezetés alatt, DT643: motívumonként, a teljes folyamat
  lapgenerálásával; az `alkalmazas` rést kivezettük, DT756). A fejlécsoruk az `adat/res_forras.tsv`-ből, a törzsük a
  motívum tematikus tanulmányából (migrált motívumnál a forrásából), a tanítói fájljából vagy a kereszthivatkozás-naplójából
  (`<!-- RÉS-KEZDET: [rés] --> … <!-- RÉS-VÉGE: [rés] -->` jelölők közül) generálódik — csak ott szerkeszthetők, a
  lexikonoldalon nem (RENDER_BRIEF.md G1/G4). A `2b` opcionális: adat nélkül nem áll a lapon (DT597).

## Mi hiányzik az üzemmenetből ma

Az F8 óta nincs `F8`-jelölt hiány. Nyitva: `NYITOTT_FELADATOK.md` N11, N13, N15 és
az `F8_BRIEF.md` §3 tételei. (N14 lezárva, 2026.09.21.)

A következő igeszakasz kiválasztását a gépi, ütemezett prioritási térkép támogatja (`naplok/GERINC_TERKEP.md`, `eszkozok/gerinc_terkep.py`, GitHub Action); csak jelölt-sűrűséget mutat, a kiválasztás a tanulmány előtt történik.
