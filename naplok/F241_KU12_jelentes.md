Mért: az első valódi indítás az új módon (G3, a terv 9.4): kézi pótlás 4 → 1, hook-elutasítás 1 → 0, a legnagyobb indító prompt 6057 → 1403 karakter; a KU12 nyolc taskjára 2 független kör jutott (A: 3, B: 6 ELTÉRÉS, mind javítva). Kontextus- és tokenmegtakarítást a KU12 kis kódtaskjaiból nem állítunk.

# F241 KU12 — az ütemező-csomag zárójelentése (KU12.8)

- **Alap:** a szerkesztő, 2026-12-21: „Most csináljuk meg.”; „minden tételét” (D54). Terv: `naplok/F241_KU12_TERV_2026-12-21.md`.
- **Gazda:** G3 (claude-opus-5-5). A kapitány indította (ütemező, `local_047eee65…`) 2026-12-22 13:41-kor. Az utómérés ideje: 2026-12-22.
- **Mérés:** `python eszkozok/keret_meres.py --taskok`, a 2026-12-19-i héten. Eredménye: 61 session és 257 alágens; ebből 194 sor ISMERETLEN, főleg a Kapitány-sessionök és alágenseik, mert a hozzárendelés csak létező kulcsra mutathat. Az utómérés sorai a `naplok/KU12_meres/task_kontextus.tsv`-ben vannak.

## A munkatípus szerinti szétválasztás

A szerkesztő mondata a kapitányon át: „a számok a most futó munka tipusból jönnek”. Ezért a jelentés két részre oszlik:

1. **Az indítás mechanikája** mérhető a KU12-n. Ide tartozik a kézi pótlás, a hook-elutasítás, a kész-jelölés és a független körök száma. Ez a mérés nem függ a munka méretétől.
2. **A kontextus- és tokenmegtakarítás** a KU12-n **nem mérhető**. A KU12 taskjai kicsi, jól körülhatárolt kódtaskok (gazdánként 2–3 task, Sonnet-kódolóval), a „előtte” alap viszont a KI16 nagy, olvasó-mérő munkája volt (gazda-csúcs 612k, ill. ma 651k). A két munkatípus csúcsa és alágens-tokenje nem összevethető. A megtakarítás az első KI16/KI18-típusú, task-táblás indítás mérésével mérhető (a KU14.1 mért futása vagy a KI18.1).

## 1. Az indítás mechanikája — előtte / utána

| mérce | előtte (a terv 2. pontja, 2026-12-21) | utána (G3, a terv 9.4) | forrás |
|---|---|---|---|
| kézi pótlás indításonként | 4 | 1 | utána: egy sor, „a B-kör és a KU12.8”, mert a futtató a csomag-kört és a G-bontást nem ismeri |
| hook-elutasítás (`inditas_fugges_or.py`) | 1 (a 6057 karakteres KI16-prompt) | 0 | a terv 9.4; a `ValodiTablaTeszt` |
| a legnagyobb indító prompt | 6057 karakter | 1403 karakter (a valódi tábla 60 promptja közül, a csere-utótaggal együtt) | `teszt_terv_futtat.py`, KU12.8 |
| utólagos `set_session_effort` | 1, kézzel kitalálva | 1, a futtató kiírja (`Indítás után: … effort: medium`) | a `szabad --taskok` kimenete |
| kész-jelölés | a KI16.3 kétszer téves NEM-et adott (ax) | `kesz 241 KU12.6 --pr 1381` → KÉSZ; `kesz 241 KU12.7 --pr 1382` → NEM, az irható mezőn kívüli 3 fájl miatt (valódi eltérés; a kapitány doku-PR-ja bővíti) | a kapitány üzenete, 2026-12-22 |
| független körök | PR-onként egy kör | csomagonként egy kör: az A csomag (KU12.1–12.3) 1 kör, 3 ELTÉRÉS; a B csomag (KU12.4–12.7) 1 kör, 6 ELTÉRÉS | `KU12_A_ellenor.md`, `KU12_B_ellenor.md` (a közös jegyzetmappában) |
| újraellenőrzés | – | 0, a D46 4. szerint; a javításokat teszt igazolja (`teszt_terv_futtat` 113 → 119, `teszt_negy_kapu` 27 → 31) | #1381, #1382, ez a PR |

**Lelet (9.4):** az indító prompt `alap:` sora a `SZALAK` alapértelmezett D40-mondatát adja („Igen, elfogadom”), nem a lépés saját szerkesztői mondatát. A KU12 saját mondata: D54, „Most csináljuk meg.” Ez a kapitány lelete. A KU12.8-ban nem javítottuk: a kapitány döntése szerint ennek a tasknak az egyetlen kódja a csoportösszeg (lent), ez a javítás tehát hatókörön kívül esik. **Nyitott**, a kapitányra vár.

## 2. A gazdák mért adatai (tájékoztató, megtakarítást nem állítunk)

| gazda | session | taskok | csúcs | betájolás | csúcs − betájolás | a gazdába jutó alágens-jelentés | alágens (db / összes token) |
|---|---|---|---|---|---|---|---|
| G1 | 364efaaa | KU12.1–12.3 | 249 641 | 124 139 | 125 502 | 2 210 token | 6 / 13,4 M |
| G2 | b835f84f | KU12.4, 12.5, 12.7 | 224 398 | 163 770 | 60 628 | 1 596 token | 3 / 15,2 M |
| G3 | 9228599e | KU12.6, B-kör, KU12.8 | 263 865 (a tárolt mérés pillanatában; a session fut) | 138 917 | 124 948 | 2 418 token | 6 / 8,8 M |

- **A csere-pontok tartottak.** A G1 és a G2 a kijelölt csere-pontján lépett ki, a 300k alatt. A G3 a tárolt mérés pillanatában 264k-n állt; a KU12.8 befejezése után sem cserél, a D45 szerint.
- **Az alágens-jelentés:** a KU12.7 (fájlba írás, a gazdához legfeljebb 5 sor) a G3 idején még nem volt a main-en. A B-kör ellenőre ezért a teljes jelentést üzenetben adta vissza, mert nem tudott fájlt írni. A G3 2418 tokenje ezt az egy esetet is tartalmazza. A KU12.7 hatása tehát ezen a csomagon **nem mérhető**.

## 3. A KU12.8-ban javított kód: a csoportösszeg

- **A hiba:** a KU12.6 javítókörében (K2a) a csere-pont terv-csoportja a kész taskokat is beszámította. A valódi táblán a KU12 becslése így 877k lett: a G1–G3-ra már szétosztott csomagot egyetlen gazdaként számolta. A kapitány hibának minősítette: kész vagy elvetett task nem számíthat a gazda becslésébe.
- **A javítás** (`eszkozok/terv_futtat.py`, `terv_csere_pont`): a becslés és a csere-pont a nem kész, nem elvetett taskokra számol; a `fut` és a még nem kész-jelölt `beolvadt` task beleszámít. A nem tiltó `Készenléti utód:` jelző a kész taskokkal együtt nézett tervből jön (`kesz_is`), így a K2a megmarad: a kész gazda után induló utód-lánc jelzést kap. A jelző nem tilt, csak kérdez.
- **Utána:** a valódi táblán a KU12 becslése 341k. Számítás: 139k mért betájolás (4 Gazda-session mediánja) + KU12.6 67k + KU12.7 67k + KU12.8 68k, offline, a táblai állapottal; csere-pont nincs, mert az Opus-gazda a 273k-nál kezdődő KU12.8-at befejezi. Teszt: `test_kesz_task_nem_szamit_a_becslesbe`; `teszt_terv_futtat.py` 118 → 119 OK.

## 4. Nyitott pontok

1. **Az agent_type-kapu élő próbája nem futott.** A #1382 `minimax_iras_or.py`-kapuja a hook-bemenet `agent_type` mezőjére épül. Ennek jelenlétét a Claude Code dokumentációja állítja (hooks, „Common input fields”; sub-agents, `name`). Élőben nem mértük: a G3 sessionjében a hookok a fő munkafából futnak, és a próba a fő munkafa szerkesztését kívánta volna. Az első `fuggetlen-ellenor`-hívás a main-en mutatja meg: egy nem `.md`, illetve a repóba szóló `Write` elutasítása az igazolás.
2. **Az `alap:` sor** a lépés saját mondata helyett a D40-et adja (1. pont, lelet).
3. **A kontextus- és tokenmegtakarítás** a következő task-táblás nagy munkán mérendő (2. pont).
4. **A készenléti utód jelzése** a kész-jelölés előtt (beolvadt) és után (kész) is áll. Gépi nyoma (melyik session az utód) továbbra sincs: a kapitány a `Készenléti utód:` sorra kérdez, nem tilt.

## Ellenőrzés

- `python eszkozok/keret_meres.py --taskok --osszevet naplok/KU12_meres/task_kontextus.tsv`: 318 tárolt sor, 318 újraszámolt sor, 0 eltérés, kilépés 0 (közvetlenül a táblaírás után). A még futó sessionöknél (a G3, a kapitányok, a KU14.1) az eltérés várt: a KU12.4 jelentése szerint a futó session későbbi üzenetei eltérést adnak.
- `python eszkozok/teszt_terv_futtat.py`: 119 OK. `python eszkozok/teszt_inditas_fugges_or.py`: 47 OK.
