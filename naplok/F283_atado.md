# F283 — átadó jegyzet (lépéshatári csere, 2026-12-09)

*Átadó: a helyi F283-session (claude-opus-5-5), kb. 300 ezer tokennél (CLAUDE.md „Munkamód” 10.). Ág: `claude/f283-indoklas-olvasoi`, a fej `7930ee25` (pusholva). Worktree: `D:\Claude\Bible-Study\upbeat-payne-677491`. Az utód első lépése: modell-ellenőrzés (kért: opus).*

**A szerkesztő szava (a brief `szerkeszto_szava` mezője, szó szerint):** „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” (2026-12-09, chat az integrátoron át)
**A mintaív jóváhagyása:** „Igen, mehet” (2026-12-09, a szerkesztő az integrátoron át; DT-F283d).

## Ami kész

- **Mintaív:** `naplok/F283_MINTAIV.md`. Döntések: `dontesek/uj/f283-indoklas-olvasoi.md`, DT-F283a–d.
- **A 64 sor és a javított sor:**
  - 64 új B76-sor és 1 javított (`33cd40dc38a5`, „ábad” → „ávad”) az `adat/olvasoi_indoklasok.tsv`-ben.
  - Bontás: M1 54, M2 5, M3 4, M4 1.
  - A sorépítő szkript a repón kívül, a csoport közös jegyzetmappájában van: `sorok.py`, mellette a mérő `meres.py`.
  - A `sorok.py` bemenetei a régi scratchpadben vannak (`hamart_egyedi.tsv`, `lemmak.tsv`, a session scratchpadje). Újraépíthetők a jelentés 1.1 pontja szerint, de a javításhoz nem kellenek: kézzel is mehet.
- **Kapu és teszt:**
  - A kapu: `eszkozok/lapgen/bemenet/olvasoi_indok.py`, `olvasoi_hibak()`, `egyversu()`; a `lapra()` és a B76-betöltés hívja.
  - Teszt: `eszkozok/teszt_f283_indoklas.py` (9/9), felvéve az `ellenorzes.yml`-be és a `push_elott.py` listájába.
- **Mérés** (a jelentés 1.5 pontja): HAMART HF49 59 → 0, HF89 31 → 0, HF52 1 → 0. A TEREMT- és az ISTENTISZT-lap csak a `ts=b:` jelölőben változott.
- **Jelentés:** `naplok/F283_jelentes.md`. Az 1. szakasz a menet; a 2. az 1. független ellenőrzés szó szerint („ELTÉRÉS: 7 tétel”), külön commitban.

## Nyitott pontok

1. **A VPS-tesztsor.** A teljes `push_elott.py` a lapgen-tesztsorral a VPS-en fut, a `14db97fc` fejen, külön worktree-ben: `/home/biblialex/f283_proba`, detached. A log: `/home/biblialex/f283_proba_push_elott.log`.
   - Az eredményt olvasd ki, és írd a jelentés 1.6 pontjába.
   - A worktree-t a zárás után a gazda checkoutjának érintése nélkül szedd le: `git worktree remove /home/biblialex/f283_proba`.
2. **Code-review** (`teljes` szint, F251; `feladatok.py ellenoriz` méri). A `/code-review high` nem futott a független ellenőr előtt.
   - Most kell lefuttatni.
   - A jelentésben „Code-review” szakasz kell a 2. szakasz elé. A leleteinek sorsa: javítva, vagy elvetve egy sor indokkal.
3. **Az ellenőr ELTÉRÉS-tételeinek javítóköre** (`/elteres`; szint `teljes`, 2 kör; takarékosan: egy javítókör a cél). A javasolt besorolás:
   - **(2) 3Móz 22:25, `0d05c574abcc`:** javítandó. A versben `מָשְׁחָת` (H4893b, TAHOT) áll; az alak és a kiejtés ehhez kell, a kiejtés `heber_kiejtes.kiejt('מָשְׁחָת')`-ből. A mintaív 1. példája is ezt a hibát hordozza: a mintaívben egy sorral jelezni kell (talált hiba, nem a minta elve változik).
   - **(3) Zsolt 35:8, `0c847491977f`:** javítandó: `שׁוֹאָה` (H7722b, „pusztulás”), kiejtése gépi.
   - **Mind az 54 M1-szótári alak újraellenőrzése.** Előtte még:
     - a TAHOT/TAGNT bővített Strong-száma a sor igehelyén (a/b változat),
     - a TBESH/TBESG lemmája erre a bővített számra.

     A mostani `lemmak.tsv` az alap-Strong első TBES-sorát vette; ebből jött a két hiba.
   - **(5) Mik 7:4 + Péld 15:19, `7eb00fcea0d9`:** az „Ez a vers egy másik Károli-szó keresésében is előkerül.” csoportsoron áll. Előbb nézd meg a `jeloltek.tsv`-ben, melyik vers szerepel a másik csoportban (a sor igehelye Mik 7:4). Utána nevezd meg: „A Mik 7:4 …”.
   - **(4) A többes szám kapuja szűk:** szándékos, és a brief HF89-meghatározását követi. A tágítás a TEREMT-001 jóváhagyott DT1111-sorait buktatná: egyversű soron „a tehóm és az ἄβυσσος a versekben nem áll”. Ez is egyversű többes szám, csak a lábjegyzetbe kerül.
     - Javaslat: elvetve egy sor indokkal.
     - A TEREMT-sorok külön, az integrátor döntésével.
     - Az egyversű „a versekben nem áll” a HAMART új soraiban nincs: az M1 egyes számot ír.
   - **(1) E46, a `TERKEP.md` elavult:** a brief határa szerint a `lapgen/` más fájlja nem változhat. A térkép generált, a `python eszkozok/lapgen_terkep.py --ir` írja. Ez az integrátor kérdése, `SendMessage`-dzsel: a javaslat, hogy a térkép az ágon újragenerálódik (az E46 különben piros).
   - **(6) A2:**
     - a brief `allapot` mezője legyen `fut`, majd a PR-nál a `kovetkezo` frissüljön;
     - a `naplok/F283_kerdes.md` állapota „eldöntve (DT-F283a–d)”;
     - a bontás (M1 54, M2 5, M3 4, M4 1) a jelentés Zárásába.
   - **(7) `adat/SEMA.md` 2.74 „Kapuk”:** egy mondat az F283-kapuról (Strong-szám; egyversű többes szám, az „Összesítő sor N versre” előtag szerint).
   - **Megfigyelés, Mt 7:16 `55f848b150a6` (DT1113):** még a régi „„tövis”-csoport szava (tövis)” alakot viseli. A DT-F283d M1 elve szerint egységesíthető, de a 64 sor határán kívül esik: az integrátor kérdése, az E46-tal egy üzenetben.
4. **A javítás után:**
   - újragenerálás a gép sorában: `python eszkozok/gepsor.py futtat --kizarolagos -- python eszkozok/lapgen_gyors_proba.py --kimenet ~/.pardes/f283_uj2 --tsv …`;
   - mérés: a `meres.py`-vel, majd az `/elteres` újraellenőrzése;
   - a VPS-en a `push_elott.py` újra (ha a kód változott);
   - jelentés-Zárás.
5. **PR:**
   - címe `[ELLENŐRZŐ]` előtaggal (E16), a PR-t a session nyitja, a merge az integrátoré;
   - a PR előtt `gh pr list --head claude/f283-indoklas-olvasoi` külön hívásban;
   - commit: UTF-8 fájlból, `F283.<n>: …`.

## Kapcsolat

Az integrátor: `local_162b810f-ee7a-41f2-9179-e36d27b6e060`; az `origin/main` `naplok/F241_IRANYITAS.md` fejléce az irányadó.

## Az integrátor döntése a két határkérdésben és a kapuról (2026-12-09, DT-F283e)

1. A `TERKEP.md` az ágon újragenerálódik: `python eszkozok/lapgen_terkep.py --ir`. Ez gépi lenyomat, nem lépi túl a brief határát.
2. A Mt 7:16-sor (`55f848b150a6`) ebben a PR-ban egységesül, a DT-F283d M1-elve szerint („szócsaládjába tartozó szó”, a vers szerinti szám).
3. A többes-szám kapu tágítása (a fenti 3. pont (4) tétele) **nincs elvetve.** Előbb a TEREMT-001 érintett DT1111-sorait kell megnézni.
   - Ha a lapon egy versről valóban többes számban beszélnek (pl. „a tehóm és az ἄβυσσος a versekben nem áll” egyversű soron, lábjegyzetben is), akkor a sorok javulnak, és a kapu ebben a PR-ban tágul („a versekben”, „a versek nem tartoznak” stb.).
   - Ha a kapu tévesen jelezne, egy sor indokkal elvetjük.

A cserét az integrátor jóváhagyta, és az utódot ő indítja; ez a session rögzítve marad.

## Az utód állapota (2026-12-09, a lezárás előtt; a 300 ezres határnál)

*Utód: local F283-session (claude-opus-5-5), worktree `D:\Claude\Bible-Study\focused-hugle-8739af`, a fej `aaceeec2` (pusholva).*

- Kész: a javítókör (1. kör) és a 2. ellenőrzés tételének javítása (DT-F283e–g), N-F283a; a jelentés 3–5. szakasza.
- Vár: az integrátor átnézi a DT-F283f/g sorait (régi → új alakban elküldve).
- Vár: a VPS `push_elott` (`/home/biblialex/f283_proba2`, a fej `aaceeec2`, log: `/home/biblialex/f283_proba2_push_elott.log`, a gépsor 3. helyén). A worktree-t a futás után le kell szedni: `git worktree remove /home/biblialex/f283_proba2`.
- Hátra: a Zárás kiegészítése (a VPS-eredmény, `lezarva_osszegzes`), a brief fejléce (`allapot: lezarva`, `pr`), a PR `[ELLENŐRZŐ]` előtaggal; az első sor: Mérce · Állapot · Következő · Akadály (HAMART HF49 59 → 0, HF89 31 → 0, HF52 1 → 0). A merge az integrátoré.
