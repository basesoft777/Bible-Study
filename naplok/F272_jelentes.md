# F272 — jelentés: a döntésfájl tartalma szerint döntő lapgen-kapu

**A szerkesztő szava:** „Igen, készüljön” (a kérdés: „Elkészítsük a döntésfájlt tartalom szerint néző kaput?”) — a mért eredmény: a #1074 diffjén (`1ca64f06^..1ca64f06`: `A dontesek/uj/f241-d6-utem.md`, `M naplok/F241_IRANYITAS.md`) a `lap_erintes` `(False, [])`, a `dokumentum_diff` `(True, '2 dokumentumfájl')`; alap nélkül ugyanez `(False, 'a lap bemenetét érinti')` volt. A lapgen-tesztsor tehát a csak helyőrző-döntést hozó diffen nem indul.

*Alap: `0c7cd0bb` · modell: claude-sonnet-5-5 · szint: könnyített, 1 kör · ág: `claude/f272-dontesfajl-kapu`*

## 1. Mit csináltam

- `eszkozok/push_elott.py`: a `lap_erintes`, a `lapgen_teszt_kell`, a `dokumentum_diff` és a `lapgen_helyben_megall` kapott `alap` (és `fej`, alap `HEAD`) paramétert; a hívók (`sorban`, `kapu`: helyi megállás, `--gyors` ág, F217-döntés, F251-feltétel) átadják az `alap`-ot és a `fej`-et.
- A B51 útvonalait a `adat/lapgen_bemenetek.tsv` B51 sorából veszi (`_bemenet_mintak(gyoker, 'B51')`), nem kézzel írtam be.
- Ismert alapnál a B51-fájl alap- és fejváltozatát (`git show <ref>:<út>`) a lapgen sorfelismerőjének másolatával (`b51_kulcsok`) bontja `{kulcs: (érvényes, utód, dátum)}`-ra. A fájl akkor érinti a lapot, ha egy változott (új, törölt vagy módosult) kulcs végleges számú (`^DT\d+[a-z]{0,2}$`), vagy ha egy változott kulcsra a fejváltozat bármely B51-fájljában (`git ls-tree -r`, a jegyzék mintái) `FELÜLÍRVA → <kulcs>` mutat. Változott kulcs nélkül (pl. prózaszerkesztés) nem érint.
- Alap nélkül, ismeretlen alapnál, törölt vagy olvashatatlan fájlnál: érinti (a mai viselkedés).
- A docstring „A döntésfájl … a lap bemenete” mondata az új szabályra javítva. A lapgen fájljaihoz nem nyúltam.
- Tesztek: `eszkozok/teszt_push_elott.py` `dontesfajl_teszt()` (ideiglenes git-repó a valódi jegyzékkel): (a) új `DT-F…` sor új fájlban: nem érint, a `dokumentum_diff` igaz; (b) `DT272` dátumváltozása: érint; (c) `FELÜLÍRVA → DT-F…` célkulcs változása: érint (másik fájlból mutatva is); (d) alap nélkül és ismeretlen alapnál: érint; (e) a három regex és az `⛔` jel egyezik a `lapgen.bemenet.alap` mintáival; továbbá: prózaszerkesztés nem érint, új és törölt végleges sor érint, törölt fájl érint, változatlan nem érint. A meglévő tesztek zöldek (`python eszkozok/teszt_push_elott.py`: 19 új RENDBEN-sor, bukás 0).

## 2. Technikai döntések (DT920)

- A regexek másolata a `push_elott.py`-ban (nem import), mert a lapgen importja nehéz és a lapgen fájljához nem nyúlhatok; az egyezést a teszt őrzi.
- Az utódcél-halmaz a lapgen szemantikáját követi: csak érvénytelen (`⛔`) soron álló `FELÜLÍRVA → …` számít.
- Ismert korlát: a `git diff --name-only` (a kapu `fajlok` listája) átnevezés-felismeréssel a régi útvonalat nem listázza; egy B51-fájlból máshová áthelyezett végleges sor így nem látszana. Ritka, a kapu többi része is ezt a listát használja; nem változtattam rajta.

## 3. Kapu

- `python eszkozok/push_elott.py --gyors`: 0 HIBA (az első futás két E18-hibát adott: a jelentés első sora nem idézte a kérdést is, és a brief `nem_fugg` listájában a nem létező #252 állt; mindkettő javítva, a #252 kikerült a brief fejlécéből).
- Teljes `python eszkozok/push_elott.py` (fej `7e5ba77e`): 0 HIBA, 43 RENDBEN-sor; a lapgen-tesztsor (F251 `--futtat`) nem indult, a `--helyi-lapgen` nem kellett.
- Megjegyzés az integrátornak: a FELADATOK.md #259 (B51_DOKU_PUSH) ugyanezt a témát érinti; az átfedést nem vizsgáltam.

## Code-review

`/code-review high` a #1075-ön (2026-12-07, az integrátor, fej `5efa2aad`): 4 lelet, mind nit. A code-review a független ellenőrzés után futott (pótlás), mert a brief a szintet tévesen könnyítettnek írta.

1. Az alapban nem létező, de a fejben érvénytelen (⛔) vagy utódos új kulcs nem érintett, pedig a régi generátor a felülíróra cserélné: javítva (F272.5), teszt: új `DT-F…` sor ⛔ + `FELÜLÍRVA → DT1080` érint.
2. A `_git_szoveg` és a `_fej_utod_celok` subprocess-hívásai `errors='replace'` nélkül, az `erinti` törzse kivételkezelés nélkül (a „hibánál igen” ígéret): javítva (F272.5), teszt: nem létező gyökér érint.
3. A regex-egyezés tesztje a `dontes_allapot.py` `SOR_RX`/`UTOD_RX` mintáit nem vetette össze: javítva (F272.5).
4. A brief 2. pontja nem említette a meglévő és az új-érvénytelen sor esetét: javítva (F272.5).

## Független ellenőrzés (1. kör)

ELTÉRÉS: 4 tétel (az ellenőr modellje: claude-fable-5-2)

1. Biztonság: a régi generátor (`lexikon_general.py` `_DT_RX`, `dontes_allapot.py`) a lapszövegben álló `DT-F…` helyőrzőt is feloldja, ezért egy meglévő helyőrző-sor ⛔/FELÜLÍRVA-változása a lapszöveget változtathatja. Besorolás: javítandó. Javítva: `_B51Valtozas.erinti` minden, az alapban már létező kulcs változására (módosult vagy törölt sor) érint; csak az alapban nem létező új `DT-F…` kulcs nem, kivéve végleges szám vagy utódcél. A docstring (59–64. sor) kimondja az okot.
2. Folyamati: a CI-t az integrátor a push után nézi. Besorolás: folyamati, nem e PR dolga.
3. Hatókör: a brief `ir` listájából hiányzott az `IRANY.md`, az `F259_B51_DOKU_PUSH_BRIEF.md` és az új döntésfájl. Javítva: a lista kiegészítve; a `dontesek/uj/f272-dontesfajl-kapu.md` létrejött (`DT-F272a`), az IRANY tizedik kivételében a „DT-F272a” megjelölve.
4. Tesztek: hiányzott (i) a nem üres utódcél-halmaz melletti, nem célzott új `DT-F…` sor esete, és (ii) a `sorban()`/`kapu()` alap-átadása. Javítva: (i) és a meglévő `DT-F…` sor ⛔-re váltása és törlése új teszt (`dontesfajl_teszt`); (ii) a `sorban()` tesztje rögzíti, hogy a `dokumentum_diff` nem üres `alap`-ot kap. A `kapu()` alap-átadására nincs olcsó teszt (a függvény a teljes kapu: git, fetch, ~40 lépés), ezt a futtatott teljes kapu fedi.

Újramérés az új kóddal (`1ca64f06^..1ca64f06`): `lap_erintes` `(False, [])`, `dokumentum_diff` `(True, '2 dokumentumfájl')`. A `python eszkozok/teszt_push_elott.py`: 23 F272-sor RENDBEN, bukás 0.

## Integrátori döntés a második körről

A teljes szint két ellenőrzési kört enged; a második nem fut (az integrátor, 2026-12-07, technikai döntés). Ok: az 1. kör és a code-review minden lelete a biztonságos irányba szűkített, tesztekkel (`teszt_push_elott.py`: 26 F272-sor zöld), a teljes `push_elott.py` 0 HIBA a `463fa47e` fejen, lapgen-tesztsor nélkül; a maradék kockázat (a lapgen jövőbeli más olvasása) a `merce_vakfolt` mezőben áll.
