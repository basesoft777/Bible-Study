---
cim: F8: hiányzó eszközök, az üzemmenet kiegészítése
tipus: archiv
modell: sonnet
allapot: lezarva
---
# F8 — Hiányzó eszközök: az üzemmenet kiegészítése

*Készítette: chat-menet (Opus 5), 2026-09-21, **v4** — a §2 G1–G10 döntései jóváhagyva; az 1. és a 2. menet lefutott és pusholva (`42950ab`, `d919819`); ez a verzió a 3. menetet részletezi.*
*Kiindulási állapot: `main` = `origin/main` = `8511e35` (az F7 lezárva és pusholva).*

---

## 0. Miért tér el ez a brief a `MUNKAMENET.md` öt tételétől

A `MUNKAMENET.md` két helyen sorolja fel az F8 bemenetét, eltérő szűrővel. A lépéstábla lépésszinten jelöl (`F8 — nincs eszköz`: A3, A3b, B6, B9, B10). A „Mi hiányzik" szakasz üzemmenet-szinten jelöl (öt tétel, köztük a B1 és az A7, amelyek nem lépéshiányok). A kettő együtt **hét** tételt ad:

| # | Tétel | Lépés | Jelleg |
|---|---|---|---|
| 1 | `jelolt.py` | A3b | eszköz |
| 2 | küszöbfigyelő önálló eszköze, kilépési kóddal | B1 | kiemelés a `general.py` logikájára építve |
| 3 | `ellenoriz.py` — konzisztencia + Q-kapu gépi része | B10 | eszköz |
| 4 | `betolt.py` — study↔adat átjáró | A3, B6 | döntés + eszköz |
| 5 | tanítói keresés sablonja | B9 | sablon |
| 6 | subagentek | B4, B9 | agent-definíció |
| 7 | sorozat-tábla | A7 | fogalmi döntés (`NYITOTT_FELADATOK.md` N10) |

A 3. tétel csak a lépéstáblában szerepel: a B10 hiánya az `ellenoriz.py`, nem az agent. A 4. tétel neve a tervben `betolt.py` (terv 2. pont). Az F7 §3 az A4/B5 kódos kikényszerítését is ide sorolta; ez a 3. és a 4. tételben valósul meg (l. G2, G4).

---

## 1. Kiindulási állapot — mérve, `8511e35`

A §1 számai a 2026.09.21-i, `codeload`-tarballból vett mérésből valók. Az F8.0 újraméri őket; eltérésnél megállás.

| Mit | Mért érték |
|---|---|
| `eszkozok/` | 41 `.py` szkript; nincs `jelolt.py`, `betolt.py`, `ellenoriz.py`, `kuszob.py` |
| `.claude/` | nincs verziózva (a tarballban nincs); lokálisan csak `worktrees/` (F7 §1) |
| `adat/` adatsorok | `motivumok` 7, `elofordulasok` 201 (ebből 198 `strong`-gal, 18 különböző Strong), `jeloltek` 221 (201 `beépítve`, 3 `elutasítva`, 17 `nyitva`) |
| ⭐-állás (`COUNT(DISTINCT fo_elofordulas)`) | 24 csoport; ≥ 3: ALVIL-001 6, ANTROP-001 5, ISTENTISZT-001 5, TEREMT-001 5; 1: HODIT-001, KIRALY-001, MENNY-001; mind a 7 `publikálható` |
| `render_naplo_kuszob()` | kiírja a fő előfordulások számát, de **nem hasonlít 3-hoz és nem jelez átlépést** |
| `adat/SEMA.md` §3 | 8 integritási szabály, „ezeket az `ellenoriz.py` kényszeríti ki" |
| tematikus sablon, Minőségi kapu | Q1–Q7 (290–365. sor) |
| napló, „Feldolgozott igeszakaszok listája" | `motivumlog/PaRDeS_motivumok.md` 617. sor, 24 adatsor, kézi, generált blokk nélkül |
| kereszthivatkozás-naplók helye | `[study-mappa]/naplok/` (pl. `tematikus_lezart/naplok/`, 7 fájl); a gyökér `naplok/` futási naplók (8 fájl) |
| `_tanitoi_kereses` fájl | egy sincs a repóban |
| bővített tanulmányok | 23 `*_bovitett.md` |

**Leletek:**

- **L1 — a B1 csak félig van meg.** A számolás megvan, a küszöb-összevetés nincs. Az F7 L1-je („jelentés-burok a meglévő logika köré") ezért pontosítandó: kell egy küszöbdefiníció is (G5).
- **L2 — három `publikálható` motívumnak egy fő előfordulása van** (HODIT-001, KIRALY-001, MENNY-001). Nem F8-tárgy; a küszöbfigyelőnek viszont nem szabad ezeket hibának jelölnie.
- **L3 — az `ellenoriz.py` specifikációja kész.** A SEMA §3 nyolc szabálya. A Q-kapuból gépileg a Q1 (szerkezet) és a Q7 (dataset-lefedettség, egyezik a §3/8-cal) ellenőrizhető; a Q2–Q6 ítélet.
- **L4 — az A3 és a séma ütközik.** A terv szerint az A3 `jeloltek.tsv`-sorokat ír, de ott az `id` kötelező, A3-kor pedig még nincs motívum-ID (az A4-ben születik).
- **L5 — a „sorozat-tábla" azonosítható.** A bővített sablon 0. pontja (Sorozat-kontextus) a napló „Feldolgozott igeszakaszok" táblájából dolgozik, a terv 8.1–8.2 pontja „sorozat-kontextus" / „sorozat-kivonat" néven számol vele. Az A7 három tárgyából a napló és az index generált; ez az egyetlen, amelyik nem.
- **L6 — a jelölt-generálás formulaikus motívumoknál túltermel.** Egy formula (pl. ISTENTISZT-001) egyetlen gyakori Strongja sok hamis jelöltet ad; a projekt szabálya szerint formula-motívumhoz pozicionális keresés kell.

---

## 2. G-döntések — jóváhagyva (2026-09-21)

| # | Döntés | Elvetett alternatíva | Indok |
|---|---|---|---|
| G1 | A **sorozat-tábla = a napló „Feldolgozott igeszakaszok listája"**. Az F8 a definíciót rögzíti (N10 lezárul), a tábla **kézi marad**. A generálás új tétel: `NYITOTT_FELADATOK.md` N11 | `naplo#sorozat` generált blokk egy új `adat/tanulmanyok.tsv`-ből, a 24 sor migrálásával | A „Fő kulcsszavak" oszlopot generálás esetén is a kutató írja; a generálás nyeresége egyelőre csak a 0. pont aktiválási feltételének gépi ellenőrizhetősége. Az F8 hét tétele nélküle is sok |
| G2 | A **`betolt.py` két iránya**. (a) **A3:** a bővített 2. pont kulcsszó-táblázata egy új, `id` nélküli átmeneti táblába kerül: `adat/kulcsszavak.tsv` (`tanulmany`, `igehely`, `szo`, `strong`, `datum`), SEMA 2.8. (b) **B6:** csak `dontes=beépítve` `jeloltek`-sor léptethető elő `elofordulasok`-sorrá, egy kutató által kitöltött munkalapból (`kapcsolodas`, `gerinc_elem`, `funkcio` stb.). A betöltő **soha nem ír `dontes`-t**. Egyetlen hiányzó kötelező mező esetén az egész futás megáll, és lemezre semmi nem kerül. Alapértelmezésben próba; élesít az `--ir` | (a)-hoz: az A3 megszűnik önálló lépésként, az A4 írja közvetlenül a `jeloltek`-sort | Az (a) megszünteti az L4 ütközést séma-lazítás nélkül. A (b) a SEMA §3/2 („nincs közvetlen út") gépi kikényszerítése, vagyis a B5-megállás kódos alakja (F7 §3) |
| G3 | Az **N8 nem előfeltétel** | — | Sem a G1, sem a G2 nem hoz új `general.py`-célt |
| G4 | Az **`ellenoriz.py` hatóköre:** a SEMA §3 1–6. és 8. szabálya kikényszerítve; a 7. a `gate.py` meghívása, jelentésként, bukás nélkül; `--study <fájl>` esetén Q1 és Q7. A Q2–Q6 a jelentésben `kézi` jelölést kap, **soha nem „megfelelt"-et**. Kilépési kód: 0 = rendben, 1 = szabálysértés, 2 = hiba | a Q6 regex-alapú részleges gépesítése | Ítéletet igénylő pontra gépi „megfelelt" hamis ellenőrzöttség-állítás volna — ugyanaz a hibaosztály, mint a 2026.09.10-i 🔍-eset |
| G5 | A **küszöbfigyelő** új fájl: `eszkozok/kuszob.py`, amely a `general.fo_elofordulas_csoportok()`-ot **importálja**, nem másolja. **Átlépés = fő előfordulás ≥ 3 ÉS üres `forras_study`.** Kilépési kód: 0 = nincs átlépés, 1 = van, 2 = hiba. A `general.py` naplóblokkja nem változik | átlépés = ≥ 3 ÉS `statusz = feldolgozás alatt` | A `forras_study` azt méri, amit a B1 kérdez (van-e már tematikus study). A mai adaton 0 átlépést ad, és az L2 három motívumát nem jelöli hibának |
| G6 | **`jelolt.py`:** bemenet egy igeszakasz (`--szakasz "1Móz 16:1-16"`). Ebből a TAHOT/TAGNT a szakasz minden Strongját adja, a grammatikai Strongok kiszűrve; ezt metszi az `elofordulasok.strong`-gal. Kimenet: jelentés. `--ir` esetén `nyitva` sorok a `jeloltek.tsv`-be, kulcs-duplikáció nélkül, `forras_kereses = jelolt.py <szakasz>`. **Soha nem ír `beépítve`-t.** A `formulaikus` azonosságú motívumok jelöltjei „pozicionális ellenőrzés kell" jelölést kapnak (L6). A `lekerdez.py` beolvasó- és tartomány-függvényeit importálja | bemenet a study-szöveg Strong-számai | A terv A3b-je a *szakaszban* szereplő Strongokat írja, nem a study-ban említetteket. Így a lépés független a study megfogalmazásától |
| G7 | **Két subagent** (F7 D3): `.claude/agents/tanito-kereso.md` (sonnet; WebSearch, WebFetch, Read, Write) és `.claude/agents/lexikai-scan.md` (haiku; Bash, Read — kizárólag `lekerdez.py` és `jelolt.py`). Az audit (B1, B10) és a C1 szkript marad. `.gitignore`: `.claude/*` mellett `!.claude/agents/` | a terv öt subagentje (5.1) | F7 D3: az audit determinisztikus, ott a modell csak hibaforrás |
| G8 | **Tanítói sablon:** `sablonok/7_PaRDeS_tanitoi_kereses_sablon.md`. A kimenet helye `[study-mappa]/naplok/[motívum]_tanitoi_kereses.md`, a kereszthivatkozás-naplók mintájára. Az öt lépést **nem másolja**, a tematikus sablon „Nevesített tanítói egyezés-keresés módszere" szakaszára hivatkozik. Az üres eredmény elfogadott kimenet; idézet helyett összefoglalás, pontos mű- és helyazonosítással | kimenet a gyökér `naplok/`-ba, a terv 4.4 betűje szerint | A gyökér `naplok/` futási naplóké (§1). Egy igazság-forrás (F7 D7) |
| G9 | A **SEMA §3/3 pontosítása:** a `scope`, `forras`, `ts` kulcs kötelező; a `lekerdez.py` által írt további kulcsok (`strong`, `n`) megengedettek; tiltottak az igazolás-jellegű kulcsok (`talalat`, `strong_vart`, l. 1.8). Az `ellenoriz.py` 3. szabálya ennek megfelelően módosul | a `betolt.py` levágja a plusz kulcsokat | Az 1.5 szerint a `lekerdez.py` sora szó szerint kerül a mezőbe, és tartalmaz `strong`/`n` kulcsot; a „kizárólag" megfogalmazás az F3 nem szabványos kulcsai ellen szólt, nem a `lekerdez.py` ellen |
| G10 | A `betolt.py beepit` csak `elofordulasok`-sort ír; a `kapcsolatok` kézi marad (az A5 mintájára) | a munkalap `kapcsolatok`-sorokat is visz | Más kulcsú, más forrású tábla; bevonása a menet legnagyobb tételét duplázná |

---

## 3. Mi NEM az F8 hatóköre

- Hookok (`.claude/settings.json`: commit előtti `ellenoriz.py --all`, proveniencia-hook) — új N-tétel, ha kell.
- A `szerkeszto` és az `ellenor` subagent (terv 5.1).
- A Q2–Q6 gépesítése; a sablon-megfelelőség teljes ellenőrzése.
- A B7 élesíthetősége (`study`, `naplok` cél); N4, N7, N8, N9.
- A sorozat-tábla generálása (N11).
- A mai adaton talált szabálysértések **javítása**: az `ellenoriz.py` jelenti őket, a javítás külön tétel.
- HAMART-001 betöltése; az L2 három motívumának felülvizsgálata.

---

## 4. Tételek

### 1. menet — dokumentum és döntések *(Sonnet)*

#### F8.0 — kiindulás *(nem commitol)*
`main` = `origin/main` = `8511e35`, munkafa tiszta (az `F8_BRIEF.md` commitolatlanul állhat). A §1 táblájának újramérése; bármely eltérésnél megállás és jelentés.

#### F8.1 — a `MUNKAMENET.md` „Mi hiányzik" szakasza
Csere, szó szerint. **Régi:**

```
Öt tétel, mindegyik `F8`:

1. **`jelolt.py`** (A3b) — jelölt-generálás meglévő motívumokhoz.
2. **A B1 küszöbfigyelő önálló eszköze** — ma a `general.py` naplóblokkjában
   él, nem külön jelentés/kilépési kód.
3. **`_tanitoi_kereses.md` minta** (B9).
4. **A `lexikai-scan`/tanítói/audit subagentek** (B1, B9, B10, C1) — a
   `.claude/` alatt ma nincs egyetlen agent-definíció sem.
5. **A „sorozat-tábla"** (A7) — a tervben sehol nincs definiálva, l.
   `NYITOTT_FELADATOK.md` N10.
```

**Új:**

```
Hét tétel, mindegyik `F8` (l. `F8_BRIEF.md` §0):

1. **`jelolt.py`** (A3b) — jelölt-generálás meglévő motívumokhoz.
2. **A B1 küszöbfigyelő önálló eszköze** (`kuszob.py`) — ma a `general.py`
   csak számol, küszöböt nem hasonlít, kilépési kódot nem ad.
3. **`ellenoriz.py`** (B10) — az `adat/SEMA.md` §3 szabályai és a Q-kapu gépi
   része (Q1, Q7).
4. **`betolt.py`** (A3, B6) — study→adat átjáró; csak `beépítve` sort léptet elő.
5. **A tanítói keresés sablonja** (B9).
6. **Két subagent** (B4, B9) — `lexikai-scan` és `tanito-kereso`; az audit (B1,
   B10) és a C1 szkript marad (F7 D3).
7. **A „sorozat-tábla"** (A7) — definiálva az F8.2-ben, l. `NYITOTT_FELADATOK.md` N10.
```

A lépéstábla sorai ebben a menetben **nem** változnak.

#### F8.2 — sorozat-tábla (G1)
- `NYITOTT_FELADATOK.md` N10: **lezárt** jelölés, dátummal és a definícióval (a napló „Feldolgozott igeszakaszok listája", kézi).
- Új tétel a kézi részbe, **N11**: a sorozat-tábla generálása, a G1 elvetett alternatívájával mint lehetséges megoldással.
- `ATALAKITASI_TERV.md.md` 486. sor: a *(nem definiált, nem implementált — …)* megjelölés helyébe *(= a napló „Feldolgozott igeszakaszok listája", kézi — l. `NYITOTT_FELADATOK.md` N10, N11)* kerül.
- `MUNKAMENET.md` A7 sor, Megjegyzés oszlop: ugyanez a definíció.
- A GENERÁLT blokkok nem módosulnak.

#### F8.3 — `kulcsszavak.tsv` séma (G2a)
- `adat/SEMA.md`: új **2.8** alszakasz a G2(a) mezőivel, kulcs: `tanulmany` + `igehely` + `strong`. Kimondja, hogy a tábla átmeneti: az `id` az A4-ben születik a `jeloltek`-ben.
- `adat/kulcsszavak.tsv`: csak komment-sor és fejléc, adatsor nélkül.

### 2. menet — eszközök *(Sonnet; a §7b nyitó promptjával)*

**Közös szabályok (mind a négy eszközre):** `--adat DIR` kapcsoló, alapértelmezés a repó `adat/` könyvtára — a próbák ideiglenes másolaton futnak, az éles `adat/` érintetlen marad. Beolvasás a `general.tsv_beolvas()`-szal (kezeli a `#` sorokat). A meglévő logika importálva, nem másolva (D6). stdout/stderr UTF-8 `reconfigure`, a meglévő szkriptek mintájára. Kilépési kód: 0 / 1 / 2 (D7). `--md FILE`: a jelentés Markdownban is.

#### F8.3a — SEMA 2.8 hivatkozás pontosítása
Az `adat/SEMA.md` 2.8-ban a `(l. 2.4, L4)` helyébe `(l. 2.4 és \`F8_BRIEF.md\` §1 L4)` kerül. Más nem változik.

#### F8.4 — `eszkozok/kuszob.py` (G5)
- Importálja: `general.tsv_beolvas`, `general.elofordulasok_id_szerint`, `general.fo_elofordulas_csoportok`.
- Kimenet ID-nként: cím, fő előfordulás száma, `forras_study` (üres/kitöltött), **átlépés** (igen/nem). Átlépés = ≥ 3 ÉS üres `forras_study`. Az L2 motívumai (1 fő előfordulás) nem átlépés és nem hiba.
- `MUNKAMENET.md`: a B1 sor „Ma mivel fut" oszlopa `eszkozok/kuszob.py`, a Megjegyzés: „a ⭐ számítás a `general.py`-ban marad, a `kuszob.py` importálja; átlépés = ≥ 3 és üres `forras_study`; kód 1 = van átlépés". A „Generátor-tények" ⭐-bekezdése egy mondattal bővül: a küszöb-összevetést és a kilépési kódot a `kuszob.py` adja.

#### F8.5 — `eszkozok/ellenoriz.py` (G4)
- **Táblaszabályok (SEMA §3):** 1–6 kikényszerítve. 7: a `gate.py` `collision_report` / `pair_overlap_report` / `subset_report` függvényei importálva — JELENTÉS, a kilépési kódot nem befolyásolja. 8: gépileg **csak a `mindig` sorok** (`study_tipus = tematikus`, `allapot != hianyzik`): a motívum `elofordulasok.proveniencia` mezői közt legyen `forras=` a dataset fájlnevével. A `felteteles` sorok `KÉZI` (a `feltetel` oszlop próza); az `ajanlott` és `oroklott` sorokat nem vizsgálja.
- **`--study FILE` (ismételhető):** Q1 = a `## 1.`–`## 6.` számozott főcímek mind megvannak, és egyik törzse sem üres (a cím szövegét nem vizsgálja: a 6. főcím a gyakorlatban „Napló-frissítési javaslat"). Q7 = a 8. szabály arra a motívumra, amelynek `forras_study`-ja a fájlt tartalmazza. Q2–Q6: `KÉZI`.
- **Jelentés:** szabályonként egy sor — `RENDBEN` / `SÉRTÉS (n)` legfeljebb 10 példa-kulccsal / `KÉZI` / `JELENTÉS`.
- A mai adaton futtatott teljes jelentés (a tábla-szabályok + mind a 7 `forras_study`-fájl `--study`-val) a `naplok/F8_5_ellenoriz_alap.txt`-be kerül (az `F4_0_baseline_*` precedense). A talált sértést **nem javítja** (D5).
- `MUNKAMENET.md`: a B10 sor „Ma mivel fut" oszlopa `eszkozok/ellenoriz.py [--study …]`, Megjegyzés: „Q2–Q6 és a `felteteles` datasetek kézi; hook nincs (F8 §3)". A „Szereposztás" szakasz audit-pontja: a B1-hez a `kuszob.py`, a B10-hez az `ellenoriz.py`.

#### F8.6 — `eszkozok/jelolt.py` (G6)
- CLI: `--szakasz "<tartomány>"` (kötelező), `--ir`, `--adat`, `--md`.
- Importálja a `lekerdez.py`-ból: `parse_range`, `in_range`, `load_tahot`, `load_tagnt`, `load_grammatikai_strongok`. A tartományra mindkét kivonatot szűri, az eredmény uniója.
- Metszet: a szakasz Strongjai (grammatikai Strongok nélkül) ∩ a nem üres `elofordulasok.strong`. Egy Strong több ID-hez: ID-nként külön sor.
- Soronkénti állapot: `már előfordulás` (id + igehely az `elofordulasok`-ban) / `már jelölt` (a `jeloltek`-ben) / `új jelölt`. A `formulaikus` azonosságú motívum sorai mellé: `pozicionális ellenőrzés kell`.
- `--ir`: csak az `új jelölt` sorok kerülnek a `jeloltek.tsv` végére: `dontes = nyitva`, `indoklas = automatikus jelölt (A3b), minősítendő`, `forras_kereses = jelolt.py <szakasz>`, `datum` = a futás napja, a többi mező üres. A fájl meglévő sorvége megmarad (`general.sorveg_elemez`). `beépítve` vagy `elutasítva` soha nem íródik.
- `MUNKAMENET.md`: az A3b sor „Ma mivel fut" oszlopa `eszkozok/jelolt.py --szakasz "…"`.

#### F8.7 — tanítói sablon (G8) + a jelmagyarázat általánosítása
- Új fájl: `sablonok/7_PaRDeS_tanitoi_kereses_sablon.md`, v1. Kötelező szakaszai: **fejléc** (motívum-ID, study-fájl, dátum, modell); **1. Kiinduló motívum-kivonat** — a study-ból, nem a webről; **2. Névsor** — az `archivum/sablonok/PaRDeS_tanitok_lista.md`-ből, a választás indoklásával; **3. Keresések tanítónként** — kereső-kifejezés, forrás (mű + pontos hely), erősség (✅ / ⚠️ / gap), saját szavas összefoglalás; **4. Összegzés** — az üres eredmény elfogadott, kimondottan jelölt kimenet.
- Az öt lépést és a ✅/⚠️ definíciót **nem másolja**, hanem a `sablonok/4_PaRDeS_tematikus_sablon.md` „Nevesített tanítói egyezés-keresés módszere" szakaszára hivatkozik. Szó szerinti idézet csak kivételesen és egy mondatnál rövidebben; egyébként összefoglalás.
- A kimenet helye a sablonban: `[study-mappa]/naplok/[motívum]_tanitoi_kereses.md`.
- `MUNKAMENET.md`: a B9 sor Megjegyzése: „a sablon megvan (`sablonok/7_PaRDeS_tanitoi_kereses_sablon.md`); a `tanito-kereso` subagent a 3. menetben". Az oszlopa `F8 — nincs eszköz` marad.
- `MUNKAMENET.md` jelmagyarázat, csere szó szerint. Régi:

      Nem létező eszköz (`jelolt.py`, `_tanitoi_kereses.md` minta, a
      `lexikai-scan`/tanítói/audit subagentek) **kizárólag** az `F8 — nincs eszköz`
      jelöléssel szerepel — futtathatóként sehol nem áll.

  Új:

      Nem létező eszköz **kizárólag** az `F8 — nincs eszköz` jelöléssel szerepel —
      futtathatóként sehol nem áll.

### 3. menet — javítás, átjáró, agentek, lezárás *(Sonnet; a §7c nyitó promptjával)*

A 2. menet közös szabályai (`--adat`, `tsv_beolvas`, import, 0/1/2 kód, `--md`) itt is érvényesek.

#### F8.5a — `ellenoriz.py`: a feltételes datasetek jelentése
A 2. menet ellenőrzésekor kiderült: a 9 tematikus `felteteles` datasetet az eszköz sehol nem jelenti, egyszerűen kihagyja. A 8. szabály után új jelentéssor: **„8/b. Feltételes datasetek: KÉZI (n)"**, a dataset-nevekkel; ugyanez a `--study` Q7-je alatt is. A 8. szabály és a Q7 összesítő státusza soha nem RENDBEN, ha van feltételes sor — legfeljebb „RENDBEN (mindig)" + a 8/b KÉZI sora. A `naplok/F8_5_ellenoriz_alap.txt` újragenerálva ugyanazzal a hívással.

#### F8.8a — SEMA §3/3 és az `ellenoriz.py` 3. szabálya (G9)
Az `adat/SEMA.md` §3/3 szövege a G9 szerint módosul; az `ellenoriz.py` 3. szabálya elfogadja a `strong` és `n` kulcsot, elutasítja a `talalat` és `strong_vart` kulcsot. Más szabály nem változik.

#### F8.8 — `eszkozok/betolt.py` (G2, G10)
Két alparancs, mindkettő `--ir` nélkül próba, `--adat` kapcsolóval.

- **`kulcsszo --study FILE --konyv "<könyv>"`** (A3): a study `## 2.` pontja alatti első „Kulcsszavak táblázata" táblát olvassa. Oszlopok fejléc szerint: `Vers`, a 2. oszlop (Héber/Görög szó), `Strong-szám`. Az összetett Strong (`H4397+H3068`) Strongonként külön sor, azonos `szo`-val. `igehely` = `<könyv> <Vers>`, a `lekerdez.parse_range`-dzsel validálva; `tanulmany` = repó-relatív út; `datum` = a futás napja. Kulcs-duplikáció nincs. Elemezhetetlen vers, hiányzó tábla vagy hiányzó `--konyv` → kód 2, semmi nem íródik. Kimenet: `adat/kulcsszavak.tsv`.
- **`beepit --munkalap FILE`** (B6): a munkalap TSV oszlopai: `id`, `igehely`, `kapcsolodas`, `gerinc_elem`, `proveniencia`, `igazolas`, továbbá opcionálisan az `elofordulasok` többi mezője (SEMA 2.2). Soronkénti feltételek: (1) a `jeloltek`-ben van azonos kulcsú, `dontes=beépítve` sor — különben elutasítva; (2) a kulcs még nincs az `elofordulasok`-ban — felülírás nincs; (3) a SEMA 2.2 kötelező mezői nem üresek; (4) a proveniencia a G9 szerinti kulcsokat tartalmazza; (5) a `karoli_szo` / `azonositas_modja` / `megbizhatosag` a `jeloltek`-sorból öröklődik. **Egyetlen hibás sor esetén a teljes futás megáll, semmi nem íródik** (az `f3_1_betoltes.py` memória-előbb elve). `dontes`-t soha nem ír. A `kapcsolatok.tsv`-t nem érinti (G10).
- `MUNKAMENET.md`: az A3 sor „Ma mivel fut" oszlopa `eszkozok/betolt.py kulcsszo --study … --konyv …`; a B6 soré `eszkozok/betolt.py beepit --munkalap …`, Megjegyzés: „csak `beépítve` sort léptet elő; a `kapcsolatok` kézi (G10)".

#### F8.9 — subagentek (G7)
- `.claude/agents/tanito-kereso.md` — frontmatter: `name: tanito-kereso`, egysoros `description`, `tools: WebSearch, WebFetch, Read, Write`, `model: sonnet`. Rendszerprompt: a `sablonok/7_PaRDeS_tanitoi_kereses_sablon.md` szerint dolgozik; csak a jóváhagyott tanítói listából; az üres eredmény elfogadott kimenet (terv 4.4/1); idézet helyett összefoglalás; kizárólag a `[study-mappa]/naplok/[motívum]_tanitoi_kereses.md` fájlt írja; a fő szálnak legfeljebb 10 soros összegzést ad vissza.
- `.claude/agents/lexikai-scan.md` — `tools: Bash, Read`, `model: haiku`. Rendszerprompt: kizárólag `python eszkozok/lekerdez.py …` és `python eszkozok/jelolt.py …` (`--ir` nélkül) futtatása; fájlt nem ír; a fő szálnak számokat, a minősített találatlistát és a proveniencia-sort szó szerint adja vissza, nyers kimenetet nem. A rendszerprompt kimondja: a Bash-korlát utasítás, nem technikai kényszer.
- `.gitignore`: `.claude/*` és `!.claude/agents/`.
- `MUNKAMENET.md`: a B9 sor „Ma mivel fut" oszlopa `` `tanito-kereso` subagent (`.claude/agents/tanito-kereso.md`) ``; a B4 sor Megjegyzése kiegészül a `lexikai-scan` burokkal; a „Szereposztás — a mai valóság" szakasz a két agentet és a két audit-szkriptet írja le.

#### F8.10 — lezárás
- `MUNKAMENET.md` „Mi hiányzik": a hét tételes lista helyébe: „Az F8 óta nincs `F8`-jelölt hiány. Nyitva: `NYITOTT_FELADATOK.md` N12–N13 és az `F8_BRIEF.md` §3 tételei."
- `NYITOTT_FELADATOK.md` kézi részébe két új tétel. **N12 — a SEMA §3/8 és a retroaktív sorok:** mind a 201 `elofordulasok`-sor `scope=manual` (F3-betöltés), ezért a 8. szabály mind a 7 motívumra sért; eldöntendő: (a) a szabály csak az F8 után betöltött sorokra; (b) retroaktív motívumnál a study saját dataset-dokumentációja elfogadott nyom; (c) utólagos igazoló lekérdezések valódi provenienciával. **N13 — a `jelolt.py` túltermelése gyakori Strongokon:** az 1Móz 7:1-24-re 10 „új jelölt", főleg H1121, H0430 (MENNY-001) és H2416 (ANTROP-001); eldöntendő: gyakorisági küszöb, kollokáció-pár a többstrongos motívumoknál, vagy a MENNY-001 `azonossag_tipusa` felülvizsgálata. A GENERÁLT blokk nem módosul.

---

## 5. Elfogadási kritériumok

### 1. menet

| # | Kritérium | Ellenőrzés |
|---|---|---|
| K1 | Kiindulás mérve | a §1 minden sora jelentve, egyezik vagy eltérés-jelentés + megállás |
| K2 | „Mi hiányzik" hét tétel | a régi blokk nincs meg; az új blokk szó szerint megvan; `grep -c 'F8 — nincs eszköz' MUNKAMENET.md` = 5 (változatlan) |
| K3 | N10 lezárva, N11 felvéve | mindkettő megvan; a GENERÁLT blokkon a `git diff` 0 sor |
| K4 | Terv és runbook A7 átvezetve | a terv 486. sora és a `MUNKAMENET.md` A7 sora a definíciót hordozza; a tervben más sor nem változik |
| K5 | SEMA 2.8 + üres tábla | a 2.8 megvan; `adat/kulcsszavak.tsv` adatsora 0; a többi `adat/*.tsv` bájtra változatlan |
| K6 | Commitok | a §6 szerint, a hiányzó és a plusz fájlok is jelentve; `git status --porcelain` üres |

### 2. menet

| # | Kritérium | Ellenőrzés |
|---|---|---|
| K7 | `kuszob.py` | a mai adaton: 7 ID, 0 átlépés, kód 0, az L2 három motívuma „nem"; ideiglenes `--adat` másolaton, egy ID `forras_study`-ját kiürítve és ≥ 3 fő előfordulással: 1 átlépés, kód 1; a próba-könyvtár nincs a repóban |
| K8 | `ellenoriz.py` | lefut, kód 0 vagy 1; mind a 8 szabály szerepel; a Q2–Q6 és a `felteteles` sorok mindenhol `KÉZI`, „RENDBEN" egyiknél sem; a 7 study-fájl mind futott; `naplok/F8_5_ellenoriz_alap.txt` létezik; `git diff adat/` üres |
| K9 | `jelolt.py` | `--szakasz "1Móz 7:1-24"`: a TEREMT-001 / H8415 / 1Móz 7:11 sor `már előfordulás`; `--szakasz "1Móz 13:1-18"`: az ISTENTISZT-001 sorai `pozicionális ellenőrzés kell` jelöléssel; `--ir` ideiglenes `--adat` másolaton: csak `nyitva` sorok íródnak, a második futás 0 új sort ír (idempotens); az éles `adat/` változatlan |
| K10 | tanítói sablon | a fájl megvan, mind a négy szakasszal; hivatkozik a tematikus sablon szakaszára; a „Célzott keresés motívumonként" kifejezés 0-szor fordul elő benne (nem másolt) |
| K11 | `MUNKAMENET.md` | `grep -c '| \`F8 — nincs eszköz\` |' MUNKAMENET.md` = 3 (A3, B6, B9); a B1, A3b, B10 sorban megnevezett szkript létezik (`test -f`); a jelmagyarázat cseréje szó szerint megvan |
| K12 | Import, nem másolat | a három új szkriptben nincs saját `def fo_elofordulas_csoportok`, `def parse_range`, `def in_range`, `def collision_report`; az import-sorok megvannak |
| K13 | SEMA 2.8 | a hivatkozás pontosítva, más sor nem változott |
| K14 | Commitok | a §6 2. menet-táblája szerint, a hiányzó és a plusz fájlok is jelentve; `git status --porcelain` üres |

### 3. menet

| # | Kritérium | Ellenőrzés |
|---|---|---|
| K15 | F8.5a | a tábla-futásban megjelenik a „8/b" sor, KÉZI (9), a 9 dataset nevével; minden `--study` Q7-nél is; a 8. szabály és a Q7 sehol nem „RENDBEN" feltételes sor mellett; az alapjelentés újragenerálva; a korábbi 1–7. szabály sorai változatlanok |
| K16 | `kulcsszo` | ideiglenes `--adat` másolaton `--study genezis/1Moz_16_bovitett.md --konyv "1Móz" --ir`: pontosan 9 sor (7 táblasor, ebből kettő összetett Strong → 2-2 sor); második futás 0 új sor; `--konyv` nélkül kód 2, semmi nem íródik |
| K17 | `beepit` | ideiglenes másolaton, a `jeloltek`-be felvett szintetikus `beépítve` sorral: (a) teljes munkalap-sor átmegy, a Károli-triplet öröklődik; (b) `nyitva` sorra hivatkozó sor → elutasítva; (c) egy jó + egy üres `gerinc_elem`-ű sor együtt → semmi nem íródik, kód 1; (d) `lekerdez.py`-proveniencia (`strong`, `n` kulccsal) elfogadva, `talalat=` kulccsal elutasítva; a sikeres írás után az `ellenoriz.py --adat <másolat>` 1–6. szabálya RENDBEN |
| K18 | G9 | a SEMA §3/3 szövege a G9 szerint; az `ellenoriz.py` 3. szabálya a mai adaton RENDBEN marad |
| K19 | Subagentek | két fájl, érvényes frontmatterrel (`name`, egysoros `description`, `tools`, `model`); `git ls-files .claude` = pontosan a két agent-fájl; `git check-ignore -q .claude/worktrees` sikeres |
| K20 | `MUNKAMENET.md` | `grep -c '| \`F8 — nincs eszköz\` |' MUNKAMENET.md` = 0 (a jelmagyarázat 28. sora marad); az A3, B6, B9 sorban megnevezett fájl létezik (`test -f`); a Szereposztás és a „Mi hiányzik" szakasz frissítve |
| K21 | N12, N13 | mindkettő felvéve; a GENERÁLT blokkon a `git diff` 0 sor |
| K22 | Import | a `betolt.py`-ban nincs saját `def parse_range` és saját TSV-olvasó; a `general` és a `lekerdez` importálva |
| K23 | Commitok | a §6 3. menet-táblája szerint, a hiányzó és a plusz fájlok is jelentve; `git status --porcelain` üres; az éles `adat/*.tsv` a 3. menetben bájtra változatlan |

---

## 6. Commit és push — 1. menet

| Commit-üzenet | Fájlok |
|---|---|
| `F8.1: MUNKAMENET.md — a hiánylista hét tételre igazítva` | `MUNKAMENET.md` |
| `F8.2: sorozat-tábla definiálva — N10 lezárva, N11 felvéve` | `NYITOTT_FELADATOK.md`, `ATALAKITASI_TERV.md.md`, `MUNKAMENET.md` |
| `F8.3: SEMA 2.8 — kulcsszavak.tsv átmeneti tábla` | `adat/SEMA.md`, `adat/kulcsszavak.tsv` |
| `F8_BRIEF.md v2: az F8 brief, a G1–G8 döntésekkel` | `F8_BRIEF.md` |

Az F8.0 nem commitol. **Push csak külön kérésre.**

### 2. menet

| Commit-üzenet | Fájlok |
|---|---|
| `F8_BRIEF.md v3: a 2. menet részletezése` | `F8_BRIEF.md` |
| `F8.3a: SEMA 2.8 — a hivatkozás pontosítása` | `adat/SEMA.md` |
| `F8.4: kuszob.py — B1 küszöbfigyelő` | `eszkozok/kuszob.py`, `MUNKAMENET.md` |
| `F8.5: ellenoriz.py — SEMA §3 és a Q-kapu gépi része` | `eszkozok/ellenoriz.py`, `naplok/F8_5_ellenoriz_alap.txt`, `MUNKAMENET.md` |
| `F8.6: jelolt.py — A3b jelölt-generálás` | `eszkozok/jelolt.py`, `MUNKAMENET.md` |
| `F8.7: tanítói keresés sablonja + a jelmagyarázat általánosítása` | `sablonok/7_PaRDeS_tanitoi_kereses_sablon.md`, `MUNKAMENET.md` |

### 3. menet

| Commit-üzenet | Fájlok |
|---|---|
| `F8_BRIEF.md v4: a 3. menet részletezése` | `F8_BRIEF.md` |
| `F8.5a: ellenoriz.py — a feltételes datasetek KÉZI jelentése` | `eszkozok/ellenoriz.py`, `naplok/F8_5_ellenoriz_alap.txt` |
| `F8.8a: SEMA §3/3 — a lekerdez.py proveniencia-kulcsai` | `adat/SEMA.md`, `eszkozok/ellenoriz.py` |
| `F8.8: betolt.py — study↔adat átjáró` | `eszkozok/betolt.py`, `MUNKAMENET.md` |
| `F8.9: két subagent + .gitignore` | `.claude/agents/tanito-kereso.md`, `.claude/agents/lexikai-scan.md`, `.gitignore`, `MUNKAMENET.md` |
| `F8.10: F8 lezárás — N12, N13` | `MUNKAMENET.md`, `NYITOTT_FELADATOK.md` |

---

<!-- KOZVETLEN_FUTTATAS -->
## 7. Nyitó prompt — 1. menet *(Sonnet)*

```
Olvasd el a CLAUDE.md-t, majd az F8_BRIEF.md-t teljes egészében.

0. F8.0: main = origin/main = 8511e35, munkafa tiszta (az F8_BRIEF.md
   commitolatlanul állhat). Mérd újra a §1 tábláját. Ha bármi eltér, ÁLLJ MEG.
1. F8.1 — a csere SZÓ SZERINT a §4 régi/új blokkja szerint. K2.
2. F8.2 a G1 szerint. K3, K4.
3. F8.3 a G2(a) szerint. K5.
4. Commitok a §6 táblája szerint, a brief-committal együtt. K6.

A 2. és 3. menet tételeihez (F8.4–F8.10) NE nyúlj.
Héber vagy görög karaktert tartalmazó kódot csak fájlból futtass.
Push nincs. Zárójelentés: hash-ek, K1-K6 kritériumonként, külön sorban,
kihagyás nélkül, és minden eltérés — külön kiemelve a hiányzó és a plusz
fájlokat a §6 táblájához képest.
```
<!-- /KOZVETLEN_FUTTATAS -->

---

<!-- KOZVETLEN_FUTTATAS -->
## 7b. Nyitó prompt — 2. menet *(Sonnet)*

```
Olvasd el a CLAUDE.md-t, majd az F8_BRIEF.md-t teljes egészében (v3).

0. Kiindulás: main = origin/main = 42950ab; az egyetlen változás a
   commitolatlan F8_BRIEF.md (v3). Ha más is változott, ÁLLJ MEG.
1. Commitold az F8_BRIEF.md-t: "F8_BRIEF.md v3: a 2. menet részletezése".
2. F8.3a. K13.
3. F8.4 a §4 szerint. K7.
4. F8.5 a §4 szerint. K8. A talált sértéseket NE javítsd.
5. F8.6 a §4 szerint. K9. Az éles adat/-ra --ir-rel NE futtasd.
6. F8.7 a §4 szerint. K10.
7. K11, K12 a teljes menetre.
8. Commitok a §6 2. menet-táblája szerint (a brief-commit már az 1. lépésben). K14.

A 3. menet tételeihez (F8.8–F8.10) NE nyúlj.
Héber vagy görög karaktert tartalmazó kódot csak fájlból futtass.
A próbákhoz ideiglenes könyvtárat használj a repón kívül; a repóba nem kerülhet.
Push nincs. Zárójelentés: hash-ek, K7-K14 kritériumonként, külön sorban,
kihagyás nélkül; az ellenoriz.py alapjelentésének összesítő sora (hány
szabály RENDBEN / SÉRTÉS / KÉZI); és minden eltérés — külön kiemelve a
hiányzó és a plusz fájlokat a §6 táblájához képest.
```
<!-- /KOZVETLEN_FUTTATAS -->

<!-- KOZVETLEN_FUTTATAS -->
## 7c. Nyitó prompt — 3. menet *(Sonnet)*

```
Olvasd el a CLAUDE.md-t, majd az F8_BRIEF.md-t teljes egészében (v4).

0. Kiindulás: main = origin/main = d919819; az egyetlen változás a
   commitolatlan F8_BRIEF.md (v4). Ha más is változott, ÁLLJ MEG.
1. Commitold az F8_BRIEF.md-t: "F8_BRIEF.md v4: a 3. menet részletezése".
2. F8.5a. K15.
3. F8.8a. K18.
4. F8.8 a §4 szerint. K16, K17. Az éles adat/-ra --ir-rel NE futtasd.
5. F8.9 a §4 szerint. K19.
6. F8.10 a §4 szerint. K20, K21.
7. K22 a teljes menetre.
8. Commitok a §6 3. menet-táblája szerint (a brief-commit már az 1. lépésben). K23.

Héber vagy görög karaktert tartalmazó kódot csak fájlból futtass.
A próbákhoz ideiglenes könyvtárat használj a repón kívül; a repóba nem kerülhet.
Minden K-kritériumot a tényleges kimenettel igazolj, ne a szándékkal:
idézd a mért számot vagy a releváns kimeneti sort.
Push nincs. Zárójelentés: hash-ek, K15-K23 kritériumonként, külön sorban,
kihagyás nélkül, mért értékekkel; az ellenoriz.py új összesítő sora;
és minden eltérés — külön kiemelve a hiányzó és a plusz fájlokat a §6
táblájához képest.
```
<!-- /KOZVETLEN_FUTTATAS -->

---

## Döntésnapló

| # | Döntés | Indok |
|---|---|---|
| D1 | Hét tétel, a lépéstábla és a „Mi hiányzik" uniója | A két lista eltérő szűrővel jelöl; külön-külön egyik sem teljes (§0) |
| D2 | Négy lépés: F8.0 + három menet (dokumentum/döntés → eszközök → átjáró/agentek) | Az agent az eszközt hívja; a `betolt.py` a legnagyobb, és adatmodell-döntésen áll |
| D3 | Az F7 D3 érvényben marad: két subagent | l. G7 |
| D4 | A G1–G8 jóváhagyva (2026-09-21), mind a javasolt változatban; ez a v2, az 1. menet ebből fut | A G0-minta az F4 és az F6 óta |
| D5 | A mai adaton talált szabálysértést az F8 nem javítja | Eszköz-fázis, nem adatjavító fázis; a javítás külön, látható tétel legyen |
| D6 | Az új eszközök importálnak, nem másolnak | Egy igazság-forrás (F7 D7, N9 tanulsága) |
| D7 | Próba alapértelmezés, élesítés `--ir`-rel; kilépési kód 0/1/2 | A `general.py` meglévő konvenciója |
| D8 | A `MUNKAMENET.md` sorai tételenként frissülnek, nem a fázis végén | A runbook soha ne hivatkozzon nem létező eszközre, és ne hallgasson el meglévőt (F7 D6) |
| D9 | A 2. menet részletei a v3-ba, a 3. menetéi a v4-be kerülnek | Az 1. menet eredménye alakítja őket; a v2 a jóváhagyási verzió |
| D10 | A v2 külön commitot kapott (`d8e74c2`) az 1. menet előtt; az 1. menet egy igazított nyitó prompttal futott | A brief §7 `8511e35`-ös kiindulást várt — eltérés rögzítve, a brief szövege nem módosult |
| D11 | Az 1. menet K2-jének „= 5" elvárása téves volt (a tényleges és változatlan érték 7); a mérés ezentúl csak a táblasorokat számolja | A 28. és 31. sor jelmagyarázat, nem lépés; a 28. sor az értékkészletet definiálja, ezért marad |
| D12 | Minden új eszköz `--adat` kapcsolót kap | A próbák ideiglenes másolaton futnak; a mai adaton a `kuszob.py` átlépés-ága nem tesztelhető (mind a 7 motívumnak van `forras_study`-ja) |
| D13 | A 8. szabályból gépileg csak a `mindig` sorok; a `felteteles` `KÉZI` | A `feltetel` oszlop próza — gépi kiértékelése hamis „rendben" kockázat volna (G4 elve) |
| D14 | Az `ellenoriz.py` mai alapjelentése commitolva a gyökér `naplok/`-ba | Mérhető kiindulás a javító tételekhez; az `F4_0_baseline_*` precedense |
| D15 | A `MUNKAMENET.md` jelmagyarázatának felsorolása általánosul az F8.7-ben | A 2. menet után a `jelolt.py` létezik — a felsorolás hamis lenne (D8) |
| D16 | A 2. menet K8-ja részben nem teljesült (a feltételes datasetek kimaradtak), bár a zárójelentés teljesültnek mondta; javítás: F8.5a | A független tarball-ellenőrzés találta meg — a nyitó prompt ezért mért értékeket kér kritériumonként |
| D17 | G9: a SEMA §3/3 a `lekerdez.py` kulcsaihoz igazodik, nem fordítva | Az 1.5 „szó szerint" elve az erősebb; a §3/3 célja az F3-kulcsok kizárása volt |
| D18 | G10: a `kapcsolatok` kézi marad | l. §2 |
| D19 | A 8. szabály retroaktív sértése nem javítódik az F8-ban, hanem N12 | Elvi döntés kell (hatókör vagy elfogadott nyom), nem sorszintű javítás (D5) |
| D20 | A `jelolt.py` túltermelése nem javítódik az F8-ban, hanem N13 | A viselkedés a G6 szerinti; a szűrés módszertani döntés |
| D21 | F8.10a: a proveniencia-szabály egyetlen helyen (`ellenoriz.proveniencia_ervenyes`), a `betolt.py` importálja; a „Mi hiányzik" N11–N13 | A független ellenőrzés találta: a 3. menet lemásolta a szabályt (az N9 hibaosztálya), a K22 túl szűk volt |
