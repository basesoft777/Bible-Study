# F241-KI0: a kiadási terv feladatgráfként a tervtáblában, futtatóval (2026-12-19)

**Mért lelet:** 34 új tervsor (241 KI0–KI21, KI0b, KI1b, KI2b, KU1–KU9; a KI0b elvetve) és 12 régi sor rendezve (10 `elvetve`, 2 `kesz`). A futtató a mai állapotot adja: 7 kész, 3 fut, 1 szabad (KI6), 1 szerkesztői döntésre vár (KU5), 21 vár, 1 elvetve. Tesztek: `teszt_terv_futtat` 54/54, `teszt_inditas_fugges_or` 25/25, `E45Teszt` 26/26 (a rossz példák buknak), `teszt_brief_lezaras` 31/31, `teszt_feladatok` 300/300. A független ellenőr az első körben ELTÉRÉS: 8-at adott, az újraellenőrzés RENDBEN.

*Gazda: claude-opus-5-5 (a modell-ellenőrzés egyezett); kód: Sonnet-alágens (claude-sonnet-5-5); ág `claude/f241-ki0-terv-futtato-4713d9`. Lapgen nem futott. A futtatói kimenet: `python eszkozok/terv_futtat.py allapot` és `szabad --cimzett …` | scope=a 241-es szál KI/KU sorai | forras=adat/terv_lepesek.tsv × gh pr view × git (origin/main 046523791) | ts=2026-12-19T20:05+01:00.*

**Alap:** a szerkesztő, 2026-12-19: „Igen, elfogadom” (D40); „Kevesebb improvizáció. hasonló kellene mint a deepseek harness agent teams”; a kérdésre „A KI0 a tervtáblát feladatgráfként, futtatóval együtt építse meg?”: „Igen, futtatóval”. Bővítések: „Igen, a szerepszerződések kerüljenek a futtatóba”; a DeepSeek-csapat elemeire „vegyük át”, majd a KI0b-re „akkor hagyjuk teljesen”.

## Mi készült
- `adat/terv_lepesek.tsv`: új oszlopok `fugg`, `kesz_merce`, `szerep` (SEMA 2.79); a `sorrend` új értéke `kiadas_utan`.
- E45 (`eszkozok/ellenorzes/szabalyok.py`): a `fugg` hibái (nem létező lépés, önhivatkozás, kör, `kesz` sor nem kész előfeltétellel, `nyitott` sor elvetett előfeltétellel); `kesz_merce` és `szerep` kötelező az új sorokon; a régi, 6 oszlopos alap-tábla elfogadott.
- `eszkozok/terv_futtat.py` (`allapot`, `szabad`, `--keszenlet`, `--mind`, `--offline`, `--json`; a szál elhagyható): élő állapot a PR-ból és az ágból (MERGED/OPEN, ág fej-egyezése, első-szülő szabály, 24 órás frissesség, `ismeretlen` gh-hibánál); a szabad lépésre a `start_session` mezői a `/gazda-indit` vázában, a szerepszerződéssel.
- `adat/szerep_szerzodesek.tsv` (SEMA 2.103; a 2.102-t közben a bemenet-teljesség kivételtáblája kapta): hat szerep és a közös sor. A modell egyetlen helye a `eszkozok/modell_szerepek.json` marad, a szerződés csak tükör; eltérésnél a teszt bukik.
- Bekötés: a `Függés:` sor `241 KI<n> — Függés: …` alakú; az `eszkozok/inditas_fugges_or.py` a táblából elutasítja a nem létező, a kész vagy elvetett lépést és a nem teljesült függést. A `.claude/commands/gazda-indit.md` 5. pontja és a `.claude/commands/terv-futtat.md` (kapitányi menet, automatikus következő lépés, készenléti indítás).

## Eltérés a terv szövegétől, soronként (az orkesztrátor technikai döntései, ill. a szerkesztő szava)
| sor | a terv | a táblában | forrás |
|---|---|---|---|
| KI12 `fugg` | „(D39: bevitel után)” | KI3,KI7,KI8 | az orkesztrátor, 2026-12-19 |
| KI14 `fugg` | KI1, KI2b, KI3, KI5–KI13 | KI3,KI5,KI7,KI8,KI9,KI10,KI11,KI12 (a KI1 a KI5-ön, a KI6 a KI8-on át marad) | D40 6., az orkesztrátor kódolása |
| KI1, KI6, KI13 `kesz_merce` | — | + „a D40 6. szerint a friss lap után is beolvadhat” | ugyanaz |
| KU5 `fugg` | „az áttervezés” | üres (`szerep=szerkesztő`) | az orkesztrátor |
| KI1 | fut | `kesz`, PR #1286 | gh: MERGED |
| KI1b | mérce: falidő-pár | `kesz`, a mérés elmaradt, az eredeti mondat a sorban | a szerkesztő elé vitt döntés (az orkesztrátor közlése) |
| KI0b | — | új sor, `elvetve` | „akkor hagyjuk teljesen” |
| KI8, KI12, KI13, KI21, KU2, KU3 `kesz_merce` | — | + a D40 megfelelő pontja (7., 3., D31-korlát, 2., 5.) | D40 |
| P5, Z20–Z23, Z20a–e | — | `elvetve` (D40, terv 3.16) | az orkesztrátor |
| Z1, Z24 | — | `kesz` | terv 3.16 |

**A `szerep` leképezése:** S → `szerkesztő` (KI20, KI21, KU2, KU3 a D40 5. miatt, KU5, KU7, KU9); G → `gazda`; csak O, de munkás lépés → `gazda`; amit a terv az orkesztrátornak ad → `orkesztrátor` (KI1b, KU6, KU8).

**Nyitva maradt régi sorok** (a sorsuk tartalmi döntés, a futtató alapból nem mutatja őket): P6a, P6b, P6, Z3, Z4, Z5, Z6, Z7, Z9, Z10, Z11, Z14, Z15, Z24a.

## Javaslatok (nem írtam át)
- **D42 4. (Sonnet a végrehajtó lépésnek):** a táblában minden munkás lépés `gazda`. Ezek közül tisztán végrehajtó jellegű a KI14 (friss lap generálása) és a KU1 (`regresszio.py` futtatás); javaslat: `szerep=kódoló`. A többi mérlegelő gazda marad.
- **A KI15 bemenete a KI2b,** de a KI14 függéséből a D40 6. szerint kikerült. Javaslat: a KI15 `fugg`-ja legyen `KI14,KI2b`; ez tartalmi változás, a szerkesztőé.
- **A KU5 most „szerkesztői döntésre vár”,** mert nincs tervlépés-függése (az áttervezés mód és idő a szerkesztőé, D38).
- **Workflow-forgatókönyv** (a futtató menetének automatizálása): csak javaslat, hatókörön kívül.

## Korlátok
- A kész-mérce gépi része csak a PR- és az ágállapot. A mércék szöveges részét (számok, ellenőri RENDBEN) a futtató nem méri; a kapitány a gazda KÉSZ-e után állítja `kesz`-re.
- Az `ag_info` a távoli refet olvassa elsőként; a helyi, pusholatlan commit a frissességnél nem látszik (az ellenőr mellékmegjegyzése).
- A hook a táblát olvassa, gh-t nem hív; az élő PR-állapotot a futtató sora hordozza („KIx kész (PR #N MERGED)”).

## Futtató kimenete (szó szerint)

```
Szál: 241 · 2026-12-19 20:04 · origin/main 046523791

| lépés | állapot | szerep | leírás |
|---|---|---|---|
| KI0 | fut (ág claude/f241-ki0-terv-futtato-4713d9) | gazda | A D39 és ez a terv a main-en. |
| KI0b | elvetve | gazda | A tervfuttató második része a DeepSeek-csapat mintájára: kísérletszám a tervtáblában, és háromállású ellenőri ítélet a… |
| KI1 | kész | gazda | Kapu-gyorsítás (PR). |
| KI1b | kész | orkesztrátor | A rövid sáv bekapcsolása a VPS-en és az első valódi falidő-mérés. |
| KI2 | kész | gazda | A doku-bevitel (#1281): a 13 konzisztencia-javítás, a köztes fájlok kiköltöztetése, a SECE-fájlok átnevezése, a héber… |
| KI2b | fut (ág claude/f241-kiadas-hamart-ist) | gazda | Generátoroldali ellenőrzőlista és közös olvasói kérdés. |
| KI3 | kész (élő: PR #1280 MERGED) | gazda | Károli 1: a szótövező öt köre (#1280). |
| KI4 | kész | gazda | Adat 1: SECE (#1282). |
| KI5 | kész (élő: ág claude/f241-ket-kapu beolvadt az origin/main-be) | gazda | Két kapu: bemenet-teljesség és üres szakasz, figyelmeztető módban, 6 kivétellel. |
| KI6 | szabad | gazda | Károli 2: a K54-számlálójavítás és a K54-mérések bevitele. |
| KI7 | kész (élő: PR #1283 MERGED) | gazda | Adat 2: a BDB elírt igehelyei (#1283). |
| KI8 | vár (KI6) | gazda | Károli 3: héber szórend (HEBER-SORREND-MAGYAR-ATRENDEZ). |
| KI9 | fut (ág claude/f241-istentiszt-b40) | gazda | ISTENTISZT-001 B40: a két vitatott pont szakirodalmi sora. |
| KI10 | vár (KI8) — PR #1267 nyitott | gazda | A #1267 befejezése (vonzat-jegyzet a glossza helyén, H7121). |
| KI11 | vár (KI8) — PR #1269 nyitott | gazda | A #1269 befejezése (BDB-GLOSSZA-ELSO-ALANY, H8074). |
| KI12 | vár (KI8) | gazda | Próza: az igazolt hamis állítások javítása. |
| KI13 | vár (KI6, KI8, KI11) | gazda | A K54 bukó módja. |
| KI14 | vár (KI8, KI9, KI10, KI11, KI12) | gazda | Egyszeri friss lap a HAMART-001-re és az ISTENTISZT-001-re. |
| KI15 | vár (KI14) | gazda | Egyszeri kettős átolvasás (Opus + Codex) és hibacsaládok forrással. |
| KI16 | vár (KI15) | gazda | Javítás okonként (D20), a családlistából. |
| KI17 | vár (KI16) | gazda | Újragenerálás és csak a hibahelyek újranézése. |
| KI18 | vár (KI17) | gazda | K57 (a)(b): a B19 gépi újraalapozása és a kiadási módú száraz futás. |
| KI19 | vár (KI18) | gazda | A C5-lista frissítése. |
| KI20 | vár (KI19) | szerkesztő | Az összevont C5: a szerkesztő nézése. |
| KI21 | vár (KI20) | szerkesztő | Kiadás: a HAMART-001 3. és az ISTENTISZT-001 2. kiadása. |

Kiadás után

| lépés | állapot | szerep | leírás |
|---|---|---|---|
| KU1 | vár (KI21) | gazda | K57 (c): a B19 referenciája az új kiadott HAMART-lapra. |
| KU2 | vár (KI21) | szerkesztő | A 106 új biztos BDB-jelölt második keze. |
| KU3 | vár (KI21) | szerkesztő | ALVIL-001: a lánc („D: Zsolt 6–141”) a kritériumba (a gazdáé); a visszhang-kinyerés a 15 versre; a B38/B39 hiány (a… |
| KU4 | vár (KI21) | gazda | TEREMT-001: szakaszonkénti összevetés a 12-02-i műtermékkel. |
| KU5 | szerkesztői döntésre vár | szerkesztő | ANTROP-001: az írási folyamat áttervezése, utána nulláról (hét lépés … C5). |
| KU6 | vár (KI21) | orkesztrátor | A kiadás utáni lista (a–an, 40 tétel) rendezése: az előrehozott tételek jelölése (a → KI8; d → KI4; e → KI13; an →… |
| KU7 | vár (KI21) | szerkesztő | BDB-ZAROJEL-MEGJELENITES (l): WIP, a lezárási távolságról S dönt, ha folytatódik. |
| KU8 | vár (KU5) | orkesztrátor | A `hash_or` `bukik`-ra vált a 218c lezárásakor (az ANTROP után; nem ennek a kiadásnak a része). |
| KU9 | vár (KI21) | szerkesztő | F241-K33: a 9.7 LXX-sorváltozat (ISTENTISZT, kárá), D7-mintaként. |

Összesen: elvetve: 1, fut: 3, kész: 7, szabad: 1, szerkesztői döntésre vár: 1, vár: 21
```

```
Szál: 241 · 2026-12-19 20:05 · origin/main 046523791

### 241 KI6
`title`:
```
Gazda (241 KI6) · indult 2026-12-19 20:05
```
`model`:
```
claude-opus-5-5
```
`effort`:
```
medium
```
`context`:
```
fresh
```
`use_worktree`:
```
false
```
`prompt`:
```
alap: a szerkesztő, 2026-12-19: „Igen, elfogadom” (a kiadásig vezető terv, naplok/F241_IRANYITAS.md D40); a lépés: 241 KI6 (adat/terv_lepesek.tsv).
Szerep: gazda, kért modell claude-opus-5-5 — első lépés a CLAUDE.md modell-ellenőrzése.
Címzett: minden KÉRDÉS/ÁLLAPOT/KÉSZ ide megy: local_9a80bda5-d7c7-43a4-b834-f40b742ad08a. Az üzenet alakja: MUNKAMENET.md „Alágens-brief, visszajelzés és üzenet az orkesztrátornak”; a tartalmi kérdés az indítóé.
Munkafa: új worktree a D: alatt, origin/main-ről: git worktree add -b claude/f241-ki6 "D:\Claude\Bible-Study\f241-ki6" origin/main; a fő munkafában nem szerkesztesz.
241 KI6 — Függés: main-en kell: KI3 kész (PR #1280 MERGED); lapot generál: nem; ütközik: T-csoport: KI8 (vár), KI11 (vár), KI13 (vár).
Feladat: Károli 2: a K54-számlálójavítás és a K54-mérések bevitele. A héber szórend és a Károli-ok számlálója pontosan mér, és ez a K54 bukó módjának (KI13) előfeltétele. Kész-mérce: a héber szórend számlálója 49 → 8, pontossága 1,00; a Károlié 18 → 133, teljessége 1,00 (összesítő 16. sor). Az ellenőr RENDBEN, a CI zöld. · lapgen: nem (lapra nem hat) · ki dönt: G (Károli-gazda); O (merge). A szerkesztő: „Javítás PR-ban” · függés: KI3 (ugyanaz a `folt_szamlalo.py`; az átadó szerint „szigorúan sorban”) · a bemenet repón kívül van (3.22): bevitelkor a repóba · ütközési csoport: T · a D40 6. szerint a friss lap után is beolvadhat. Bemenet és részletek: naplok/F241_KIADASI_TERV_2026-12-19.md, „KI6” pont.
Szerződés (gazda):
- Bemenet: a tervlépés sora
- Kimenet (kész): egy PR, zöld CI, ellenőri RENDBEN, a PR első sora Mérce · Állapot · Következő · Akadály
- Tilos: merge, hatókörbővítés, tartalmi döntés
- Jelent: KÉRDÉS / ÁLLAPOT / KÉSZ a kapitánynak
- Hivatkozás: CLAUDE.md „Git”, „Döntés az integrátoron át”; MUNKAMENET.md „Szereposztás”
- Közös: modell-ellenőrzés elsőként (CLAUDE.md „Modell-ellenőrzés”); magyarul; commit UTF-8 fájlból; push csak a saját claude/… ágra (CLAUDE.md „Git”); a küszöbnél átadó a repóba (CLAUDE.md „Munkamód” 10.)
Menet: a kódolás alágensben, kifejezett model: sonnet; független ellenőr Opus (fuggetlen-ellenor, model: opus) a base..head diffre; ELTÉRÉS-nél javítókör, utána újraellenőrzés a különbségre; a körkorlát az /elteres K-szabálya.
Merge nem a tiéd: zöld CI és RENDBEN után KÉSZ az indítónak, a PR-ral.
Kontextus: a küszöbnél (600 ezer / kisebb ablak 80%-a) handoff a repóba, az utódot az indító indítja.
Megállás: a terv tartalmának bármely változtatása (lépés, sorrend, függés, kész-mérce) a szerkesztőé — eltérést nem javítasz, hanem jelzed; kiadott lap (C5).
```
`background`:
```
A 241-es kiadási terv lépése (D40). Futó lépések most: KI0, KI2b, KI9. Állapot: python eszkozok/terv_futtat.py allapot 241.
```

### 241 KU5
A szerkesztő elé: ANTROP-001: az írási folyamat áttervezése, utána nulláról (hét lépés … C5). — kész-mérce: mérce nincs a tervben · ki dönt: S (mód és idő) · függés: az áttervezés (nem tervlépés)
```

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 8 tétel
Modell: Opus 5.5 (claude-opus-5-5), egyezik a kérttel. Vizsgált fej: af53e3b19. Az ellenőrzés közben az ágat valaki újraalapozta be3942bcd-re (98caeed02; a `git range-diff` szerint a 11 commit tartalma azonos), és rákerült a 2174c3fa7 is. A munkafában közben nem commitolt módosítások is megjelentek. A 2174c3fa7 nem tárgya ennek az ellenőrzésnek. CI-futás nincs (`gh run list --branch …` → `[]`). A `futtat.py --valtozott <8 fájl> --diff-alap origin/main --diff-fej HEAD` futás eredménye: E45 0, HIBA 0, E51 8 figyelmeztetés (ezek nem ennek a diffnek a leletei).

1. **Az indító-kapu minden gazdaindítást elutasítana.** `eszkozok/terv_futtat.py:497` ezt a sort írja: `Függés: 241 KI3 (adat/terv_lepesek.tsv); main-en kell: …`. A kapu (`eszkozok/inditas_fugges_or.py:27`, a main-en és a `claude/f241-inditas-fugges-49217b` ágon is ugyanez) mintája: `Függés\s*:(?=[\s*_`]*main-en\s+kell)`. Ez csak akkor illeszkedik, ha a `Függés:` után rögtön a `main-en kell` jön. Így a kapu „hiányzik a `Függés:` sor” üzenettel elutasít. A teszt ezt nem fogja meg: a `teszt_terv_futtat.py:29` a regex régi másolatán (`SOR_MINTA`) ellenőriz, nem magán a kapumodulon. A 2174c3fa7 a sort `241 KI3 — Függés: main-en kell:` alakra írja át; ezt nem ellenőriztem.
2. **Egy teszt bukik az új alapon.** `python eszkozok/teszt_terv_futtat.py` → 49 tesztből 1 bukik: `test_effort_also_hatar` (`teszt_terv_futtat.py:425`). Oka: a D42 (431499ca0, már az alapban) az orkesztrátor `effort_min` értékét medium-ra tette, a teszt pedig high-ot vár. Az E45-tesztek rendben: `python -m unittest …E45Teszt` → 26 OK. A rossz példák valóban buknak (nem létező lépés, önhivatkozás, kör, kesz/nyitott előfeltétel, szerep, új sor üres mezővel).
3. **gh-hiba után hamis „szabad”.** `terv_futtat.py:323–324` → `:397`: ha a gh-hívás hibázik, az `elo()` None-t ad, és a nyitott PR-ú lépés `szabad` lesz, kész indító mezőkkel. Csak egy figyelmeztetés jelzi.
4. **Hamis „kész”.** `terv_futtat.py:340–343`: ha az ágnak bármikor volt beolvadt PR-ja (`gh pr list --head <ág> --state merged`), a lépés kész lesz, akkor is, ha az ágon azóta újabb, be nem olvadt munka van.
5. **Beragadt „vár”.** `terv_futtat.py:325–337`: egy MERGED és egy merge nélkül lezárt (CLOSED) PR esetén a lépés `vár` marad, nem lesz kész, és vele a ráépülő lépések is állnak.
6. **Nem létező ágra mutató prompt.** `terv_futtat.py:481–484`: a Munkafa-sor „meglévő ág”-at ír akkor is, ha a `hivatkozas`-ban álló ág nem létezik (`ag_info` → `van: False`).
7. **KU3 szerepe eltér a leképezéstől.** `adat/terv_lepesek.tsv:69`: a KU3 `szerep` mezője `szerkesztő`, pedig a terv szerint „ki dönt: G”, és a (g) leképezés szerint ez `gazda`. (A D40 5. a szerkesztő elé viszi; ha ez a szándék, jelölni kell eltérésként.)
8. **KI0 rossz ütközési csoportban.** `adat/terv_lepesek.tsv:42`: a KI0 `kesz_merce` mezője „ütközési csoport: P”-t mond. A terv 2. szakasza szerint a KI0 független, a P-csoportba csak az opcionális KI0s tartozik. Ez hamis „ütközik” sort ad a promptba.

Rendben találtam:
- A többi 32 KI/KU sor függése egyezik a tervvel (a megengedett b–e eltérésekkel), és a leírások, kész-mércék is hűek.
- P5, Z20–Z23, Z20a–e `elvetve`; Z1, Z24 `kesz`.
- PR-állapotok `gh pr view`-val: #1281, #1282, #1283, #1286 MERGED; #1280 OPEN.
- Nincs `csv`-modul a diffben; a `reconfigure` megvan.
- A `terv-futtat.md` és a SEMA 2.79/2.102 hivatkozik, nem másol szabályt, és a kóddal egyezik.
- A commitok trailerei Opus vagy Sonnet (kódoló alágens).
- `allapot` élőben: 5 fut, 5 kész, 22 vár.
- `szabad --cimzett X`: csak a KU5 szabad, szerkesztői lépés, start_session nélkül.

Súlyossági sorrend: 1 > 2 > 3 = 4 > 5 > 6 > 7 = 8. A 3–6. tétel a `code-review` (medium) leletéből származik; mindegyiket a kód olvasásával magam is igazoltam. A skill felvetette, hogy a futtató nem tartja be az ütközési csoportot és a session-korlátot; ezt elvetettem, mert a terv 2. szakasza szerint csak a merge sorosodik.

### Válasz az 1. ellenőrzéshez

1–2. javítva (a bekötés-commit: a Függés-sor `241 KI<n> — Függés: …` alakú, a teszt a beolvadt hook `vizsgal()`-ját hívja; az effort-teszt a D42 előtti állapotot másolatban állítja elő). 3–6. javítva a javítókörben. 7. elvetve: a KU3 `szerkesztő` szerepe a D40 5. pontja miatt áll („az ALVIL-001 visszhangja: a kiadás után, költségbecsléssel a szerkesztő elé”); az orkesztrátor a leképezést ezzel a kivétellel jóváhagyta. 8. elvetve: a KI0 a séma-bővítést is hordozza (`adat/SEMA.md`, `szabalyok.py`), ezért a P-csoport igaz.

## Független ellenőrzés — 2. ellenőrzés

RENDBEN
Modell: Opus 5.5 (claude-opus-5-5). Ellenőrzött különbség: `6ecd8eaf9..db1de0ae8`, a fej db1de0ae8, a munkafa tiszta. Mind a 6 javított lelet javítva van, új eltérést nem találtam.
1. A Függés-sort a kapu elfogadja. A futtató ezt írja: `241 KI6 — Függés: main-en kell: KI3 kész (PR #1280 MERGED); lapot generál: nem; ütközik: T-csoport: …` (`terv_futtat.py:539`), és erre a hook `FUGGES_JELZO` mintája illeszkedik. A `teszt_inditas_fugges_or.py` `test_a_valodi_tabla_es_a_futtato_kimenete` tesztje a valódi táblán a hook `vizsgal()`-ját futtatja: OK. A `teszt_terv_futtat.py` `test_fuggeskor_*` tesztjei is a `H.vizsgal`-t hívják.
2. A `test_effort_also_hatar` zöld. A teszt a D42 előtti `effort_min=high` állapotot másolatban állítja elő (`magas`), ezért a valódi JSON nem kell hozzá. A teszt nem lett gyengébb.
3. gh/git-hiba vagy offline mód esetén a lépés `ismeretlen`, nem `szabad` (`_ismeretlen`, `elo()`). Teszt: `test_gh_hiba_ismeretlen_nem_szabad`.
4. Ha az ág feje eltér a beolvadt PR `headRefOid`-jától, a lépés `fut`/`áll`, nem kész. Teszt: `test_ag_beolvadt_pr_de_azota_uj_commit`.
5. Ha van legalább egy MERGED PR és nincs nyitott, a lépés kész. Teszt: `test_merged_es_closed_pr`.
6. Nem létező ágnál a Munkafa-sor az új worktree parancsát adja, a hivatkozott ágnévvel. Teszt: `test_nem_letezo_ag_uj_worktree_alak`.
7–8. Az elvetést tudomásul veszem a D40 5. pontja, illetve a KI0 séma-bővítése alapján.
A hook-bővítést átnéztem. Elutasítja a nem létező, a kész és az elvetett lépést, valamint a nem teljesült függést. A hivatkozás nélküli sort a régi szabály szerint kezeli, tábla nélkül átengedi, és gh-t nem hív. Készenléti módban csak a lépés létezését és nem-kész voltát nézi. Mindegyik esetre van teszt.
Tesztek:
- `python eszkozok/teszt_terv_futtat.py`: 54 OK
- `python eszkozok/teszt_inditas_fugges_or.py`: 25 OK
- `E45Teszt`: OK
Élő futás:
- `allapot`: a KI3 kész (#1280 MERGED); a KI5 kész, mert a `claude/f241-ket-kapu` feje (09b9ba325) azonos a #1291 MERGED fejével; a KI6 szabad.
- `szabad --keszenlet`: „Nincs készenléti lépés”. Ez helyes: a KI8 egyetlen hiányzó függése a KI6, és az `szabad`, nem `fut`.
Kisebb megjegyzés, nem eltérés: az `ag_info` továbbra is a távoli refet olvassa elsőként, ezért a helyi, még nem pusholt commitokat nem látja. Ez a code-review egyik mellékleletéből jön, a 6 javított tétel között nem szerepelt.

## Független ellenőrzés — 3. ellenőrzés

ELTÉRÉS: 1 tétel
Ellenőrzött fej: fc8e936dc, alap: 4f5af5ed0, munkafa tiszta. Az (a) és a (c) rendben; a (b)-ben a szöveg helyes, de a D44-hivatkozás üres (1.).

1. **A D44-re és a `pr-kor.md` 3. pontjára mutató hivatkozás üres.** A `terv_futtat.py:543` Menet-sora és az `adat/szerep_szerzodesek.tsv` két sora (`gazda`, `független ellenőr`) a „D44”-re és a `.claude/commands/pr-kor.md` 3. pontjára hivatkozik.
   - Az `F241_IRANYITAS.md`-ben D44 sem az ágon, sem a main-en nincs (`git grep -n D44 origin/main -- naplok/F241_IRANYITAS.md .claude/commands/pr-kor.md` → nincs találat).
   - A `pr-kor.md:14` (3. pont) ma is minden diffre Opus-ellenőrt ír.
   - A `claude/f241-d44-kockazat` ágnak nincs saját commitja (a feje 4f5af5ed0 = origin/main), PR-ja sincs.
   - Ezért a `független ellenőr` sor `bemenet` mezője most magát a szabályt hordozza (a három eset szövegét), nem hivatkozást. Ez ütközik a „szabályt nem másol” elvvel (SEMA 2.103).
   - Javaslat: előbb a D44 kerüljön a main-re (`F241_IRANYITAS.md` D44 és a `pr-kor.md` 3. pontja), utána ez a PR; a szerződéssorban akkor elég a hivatkozás.

(a) A SEMA-számozás rendben.
- A #1291 2.102-es szakasza (`bemenet_teljesseg_kivetelek.tsv`) változatlan: a main és a HEAD szakaszszövegét összevetettem, a különbség üres.
- A miénk 2.103 (`SEMA.md:3453`). A `terv-futtat.md:13` és a `szerep_szerzodesek.tsv:1` 2.103-ra mutat.
- A megmaradt 2.102-hivatkozások (`ellenorzes.yml:304`, `push_elott.py:189`, `DONTESEK.md` DT1222, `bemenet_teljesseg_kivetelek.tsv:1`) jogosan a kivétel-táblára mutatnak.
- A 3.11 kapulista egyezik: a `python eszkozok/ellenorzes/szabalyok.py --kapulista` kimenete és a SEMA blokkja közt csak a két jelölősor tér el.

(b) A három eset szövege helyes a Menet-sorban és a `független ellenőr` sorban is: dokumentum/konfiguráció → csak CI és gépi kapuk; adat → Sonnet mintával; kód/kapu/generátor → Opus; vegyes diffnél a szigorúbb. Az ellenőr `modell` mezője `opus`, ez egyezik a json-tükörrel. Az új `test_menet_sor_es_szerzodes_kockazat_szerint` és a json-tükör-teszt zöld.

(c) A fejen mindkét tesztsor zöld: `python eszkozok/teszt_terv_futtat.py` → OK, `python eszkozok/teszt_inditas_fugges_or.py` → OK.

### Válasz a 3. ellenőrzéshez

1. Az orkesztrátorra vár (a beolvasztás sorrendje): a D44-et és a `pr-kor.md` 3. pontját az orkesztrátor saját PR-ban viszi be (`claude/f241-d44-kockazat`), és ezt kérte: „te a szerződésben arra hivatkozz”. A három eset szövegét is ő kérte a szerződéssorba („A szerződések ellenőr-sorát … igazítsd erre a három esetre”). A #1294 a D44-PR után olvadjon be; akkor a hivatkozás él. A teljes kapu a fc8e936dc-n: 0 HIBA.
