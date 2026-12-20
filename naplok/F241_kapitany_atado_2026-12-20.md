# F241 — kapitányi átadó, 2026-12-20 13:40 (rövid: csak a tervtáblában nem álló élő ügyek)

*A D42 300 ezres küszöbénél; a szerkesztő: „Írd meg az átadót, utána cserélünk” (2026-12-20). Az előd: `claude-opus-5-5`, effort medium, `local_28c09830-9f80-4141-a0bd-81a696a659a7`. Ami azóta változott, azt az élő állapot dönti el.*

## Hol kezdj

1. Modell-ellenőrzés (`CLAUDE.md`). Kért: `claude-opus-5-5`, effort medium (D42).
2. `python eszkozok/terv_futtat.py allapot 241` — a tervtábla a valós állapotot mutatja (2026-12-20 13:37: KI0–KI9 kész, KI17 elvetve).
3. `naplok/F241_IRANYITAS.md` D41 (a kapitány célja és a cél módosításának útja), D46 (KI14–KI19 áttervezés), D47 (vitalap). A tervező alágens mindig Opus xhigh (D42 2.).
4. Ez a fájl.
5. Ha a MiniMax kulcs kell: a session környezetében keresd a nevét (`env | cut -d= -f1 | grep -i minimax`), értéket ne írj ki. A kulcs az app „Bible-Study” környezetében van; az előd sessionje korábban indult, ezért nem látta.

## A kritikus út most (élő: `gh pr list`, 2026-12-20 13:37)

| ki | session | mit csinál | mire vársz |
|---|---|---|---|
| kiadás-gazda | `local_f9b9e42e-9e10-44cb-b41c-fe54fa071991` (Opus medium) | KI10: a #1267 rebase-e kész (fej 232a9f055, 12:24), utána VPS-újramérés; majd KI11 (#1269, még a 12-16-i fejen) | KÉSZ a KI10–KI11 csomagra, egy független kör (D43 (2), D46 4.). A #1267 és a #1269 is írja a `naplok/F241_pontcim_lapi_valtozasok.tsv`-t: újramérésük sorban (a gazda tudja) |
| próza-gazda | `local_4ced770b-7d76-4f1a-80e8-5e2901ed1380` (Opus high) | KI12 második rész: #1304 (`claude/f241-ki12-proza`) | KÉSZ; egy független kör, újraellenőrzés nélkül (D46 4.) |

A két gazdát a szerkesztő 2026-12-20-án leválasztotta (top level), a jelentésük SendMessage-dzsel jön: **indulás után üzenj nekik az új címről.**

**A KI12 szerkesztői döntései (2026-12-20, a gazda tudja, a #1302 naplójában is):** a HAMART K106, K68, K45, K80 mondatpárja jóváhagyva („Igen, mehet”); a K106 az `adat/elofordulasok.tsv` 229. sorában is javul, a szóváltozattal: „… és a föld itt az erec, amely nem tartozik a lánc szavai közé …” („Igen, mehet”); az ISTENTISZT K23 marad: „Ez pont egy ellenpélda , szándékkal maradt”; a Zsolt 74:20 `funkcio` mezője is javul („🙏 panasz — a föld erőszakkal telt rejtekhelyei a szövetségre hivatkozó ima tárgya”; „Igen, mehet”, a #1304 független ellenőrének lelete). A #1304-ben a gazda a generátorban is javít (E2: 🔍 proveniencia nélkül): a jelentésében indokolja. `scope=F241 KI12 | forras=manual | ts=2026-12-20` A `proza_allitas.py` álpozitívja („a föld szava” → adámá) a gazda jelentésének „Követő” sorában.

**KI14 (a mai mércebővítés, ez a PR):** a friss lap kiadási módban is fut, és a TEREMT-001 regressziós próbaként benne van (a szerkesztő: „Igen, mindhárom”). Előzmény: a 12-13-i felmérés B-hibája (HAMART-001, 2 `TEREMT-002`-hely) — nem ellenőriztem, javult-e.

## Saját, félbehagyott

- **Ez az ág** (`claude/f241-csere-levalaszt`, munkafa `D:\Claude\Bible-Study\f241-csere-levalaszt`): a `/csere` új 5. lépése (a gyerekek `detach_session`-je; a szerkesztő: „Leválasztottam a gazdákat, mehet a /csere módosítás”), a KI8 kész-jelölése, a KI14 mércebővítése, és ez az átadó. Teendő: PR, CI, `python eszkozok/merge_kesz.py <n>` (dokumentum-PR, D44 1.: Opus-ellenőr nélkül), utána a munkafa és az ág takarítása.
- **A fő munkafán** a két `naplok/ALLITAS_*.md` helyi módosítás generált újrafuttatás (`proza_allitas.py`); a KI12 PR-ja után eldobható (`git checkout --` csak a szerkesztő szavára, mert más session is hozhatta).
- **Takarítás** (`/takaritas`, a szerkesztő igenjére; ma nem kérdeztem újra): a Károli-gazda (`local_7d9f3c35-…`, kilépett) helyi munkafái `D:\Claude\Bible-Study\f241-k54-szamlalojavitas`, `…\f241-heber-sorrend-maradek`, a VPS-en `wt-karoli-bevitel`, `wt-k54-szamlalo`, `wt-heber-maradek`, `wt-main-proba`; a `D:\Claude\Bible-Study\minimax-proba-1295`; a MiniMax-mérő session (`local_967feacb-…`, #1300 bent) archiválható.

## Nyitott, a szerkesztőnél

- **MiniMax M4 xhigh az Opus-ellenőr helyett:** a mérés kész (`naplok/KULSO_MINIMAX_ellenor_proba_2026-12-20.md`, #1300); a szerkesztő: „Még ne”. Nincs döntés, nincs teendő.
- **KU10 (vitalap) és KU11 (task-tábla, dsh-agent-teams minta):** feljegyzés a kiadás utánra; a szerkesztő: „Csak jegyezzük fel. Most ez kiadás előtt ismét viszi a keretet. És soha nem lesz kész a generátor”. Kiadás előtt nem nyúlsz hozzájuk.

## A K56-mérés (ennek a cserének, a beérkező kapitányé)

Első érdemi lépés (a #1292 merge-e) kb. 40–50 ezer tokennél (becslés, a session-számláló nélkül); 0 kérdés az elődhöz; pótolt tények: (1) a #1292 a KI6-ot zárta, nem a KI8-at — az átadó a KI8 kritikus útján említette; (2) a KI2b ága (`claude/f241-kiadas-hamart-ist`) PR nélkül állt, a tábla „fut”-nak mutatta; (3) a KI3, KI5, KI9 a táblában `nyitott` volt beolvadt PR mellett; (4) a fő munkafa két `ALLITAS_*.md` módosítása generált fájl.

## Állapot a cserekor (élő, 2026-12-20 13:37)

- Fő munkafa: `main`, `git status --porcelain` 15 sor (a 13 követetlen és a két `ALLITAS_*.md`, mind a csere előttről; nem a kapitányé, kivéve a két ALLITAS-t).
- Nyitott, ma érintett PR: #1267, #1269 (kiadás-gazda), #1304 (próza-gazda).
- Gépsor (`python eszkozok/gepsor.py allapot`): egy hely, rajta ennek az ágnak a teljes push előtti kapuja (pid 4512, 13:26 óta); más jegy nincs.
- `python eszkozok/jegyzet_leltar.py --kapu --alap HEAD`: 322 fájl, kint 51, eltérő 1 — régi, nem e session jegyzetei; rendezésük nem a kritikus út.
