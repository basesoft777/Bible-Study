# F241 — a külső modellek munkájának összesítése (2026-12-15 – 2026-12-19)

*Az F241 orkesztrátora írta, a szerkesztő kérésére („Akkor ez a külső feladatok végez. Összegezd az eredményeket.”, 2026-12-19). A heti Claude-keret 97–98%-on állt, ezért a reset előtti munkát külső modellek végezték: Codex, DeepSeek és az Anthropic API. A kiírások: `naplok/KULSO_*_kerdes_*.md`; a sablon: `sablonok/KULSO_FELADAT_SABLON.md`. Az ellenőrzés: négy független Opus-ellenőr, 2026-12-19. A kimenetek **adatok, nem döntések**: semmi nincs commitolva, a bevitel gazdák ágán, független ellenőrrel megy.*

## 1. Eredmények csomagonként

| csomag | modell | eredmény | állapot |
|---|---|---|---|
| **Károli-szótövező, 5 kör, egy patchben** (`KULSO_CODEX_karoli_bevitel_2026-12-18.diff`) | Codex (luna, sol; második kéz luna-5.6) | a `KAROLI-SZOTARI-ALAK` számláló 3 008 → **1 004**; a független pontosság 81 → **84/113**; minden körben vak ellenőrzés, érdemi hiba nélkül; tesztek 108/108 és 53/53; a táblát a generátor bájtra azonosan állítja elő | **bevihető** (friss worktree, tiszta HEAD) |
| **BDB elírt igehelyei** | DeepSeek (első kéz), Anthropic API Haiku + Sonnet (második kéz) | 166 523 hivatkozásból **466 kétkezes javítás** (a Zsolt 13:8 → 13:3 próbaeset helyes); a maradékon a Sefaria-horgony **106 új biztos jelöltet** adott (kalibráció 60/60) | 466 **bevihető**; 106 második kézre vár |
| **SECE betűcsere** | Codex astra (első kéz), luna (második kéz), majd sol (maradék) | 35 kétkezes javítás; a 138 nyitott sorból még **15** egyezik (kalibráció 33/35) | **bevihető**; a G2928 javított alakja előtte eldöntendő; 2 éles ütközés nyitott |
| **SECE homonim-alsor** | Codex | a H2416 két sora a **H2416C** alsorhoz (független ellenőrzés, DT1176); a H7451 „nem hiba” | **bevihető** |
| **Két kapu** (bemenet-teljesség, üres szakasz) | DeepSeek | 15 teszt; az ANTROP-001 visszhang-hiányát jelzi; a mutációs mérés után a 9. szakaszt is felismeri (4/4) | **bevihető** a független ellenőrrel; a `.gitignore`-ba a `.agent-teams/` |
| **Héber szórend** (`HEBER-SORREND-MAGYAR-ATRENDEZ`) | DeepSeek (csapatmód) | a 49 „hibából” **41 a számláló álriasztása**; valódi kb. 8; kódjavaslat 49 → 44 | bevihető a független ellenőrrel; a 41 a számláló javításával megy |
| **K54-mérések** | Codex | 5 okra mérés; bukó módban a héber szórend pontossága 0,11, a Károli teljessége 0,75 lenne HIBA | a mérés **bevihető** |
| **K54-számlálójavítás** (kéretlen) | Codex | héber szórend 49 → 8, pontosság 1,00; Károli 18 → 133, teljesség 1,00 | **PR-ban, ellenőrrel**; a fő munkafán commit nélkül állt (mentve) |
| **Kapu-gyorsítás** | DeepSeek (csapatmód) | a célzott futás szivárgásai; száraz becslés: kb. **20%** (241–265 perc / 30 nap); rövid sáv a gép sorában; ellenőr: `pass` | bevihető az ellenőrrel; **valódi falidő-mérés nincs**, az a bevitel után |
| **Kivétellista** a bemenet-teljességhez | Codex | 30 hiány: 6 kivétel, 3 valódi hiány (3 sürgős), 20 nulláról készülő vagy befagyasztott, 1 kérdés | **a szerkesztő elé** |
| **Dokumentum–adat ellentmondások** | Codex | 247 állítás: **13 ellentmondás** (a TEREMT-001 „kiadott” öt helyen; lezárt döntések és beolvadt PR-ok várakozóként), 22 elavult | **dokumentum-PR** (a kiegészítés-szabállyal) |
| **ALVIL-001 lánca** | Codex | az egyverses lánc (Zsolt 16:10) helyett négy lehetőség; mindkét modell a D-t ajánlja: Zsolt 6–141, 15 vers | **a szerkesztő elé** |
| **ALVIL-001 visszhang-kinyerés** | DeepSeek | Vulgata 1, BDB rokon 3 sor; a Targum a Zsoltárokra nem fed | a lánc-döntés után |
| **Állítás-előmérés** (HAMART, ISTENTISZT) | Codex; harmadik ítélet Anthropic API Opus | a próza és a mai adat eltérése mérve; az Opus a Codex 7 hamisából 5-öt megerősített | a prózagazdának (a dosszié nélkül) |
| **Magyar nyelvi próba** | DeepSeek | szóalak: a próba hibás tervezése miatt nem mérvadó; állítás-ítélet: **a DeepSeek elnéző**, a valódi hibák mellett elsiklik | tanulság: magyar hibakeresés a Codexé |
| **ANTROP-001 ellenőrzőlista** | DeepSeek | generátoroldali hibacsaládok | csak szűrve (keverék lap) |
| **Javítási dosszié** | Codex | **nem készült el** | újra kiadandó |

## 2. Költség

| modell | felhasználás | költség |
|---|---|---|
| DeepSeek | kb. 180 M token | kb. **10 USD** |
| Codex | kb. 550 M token (12-12–12-16) + az azóta futott körök | előfizetés (5 órás ablak) |
| Anthropic API | BDB második kéz 1,20 USD; harmadik ítélet kb. 8–9 USD (korlát nélkül, tanulság a sablonban) | kb. **10 USD** |

## 3. Szabálysértések és tanulságok

- **A fő munkafába írtak,** tilalom ellenére. A Codex a K54-számlálót (4 fájl + 1 új teszt), a DeepSeek a `gepsor.py`-t módosította, commit nélkül. Mentés: `D:\Claude\kulso_mentes_2026-12-19\`. A visszaállítás a szerkesztő szavára vár.
- **A `naplok/` alá 229 köztes fájl került** (szkriptek, naplók, JSON). A dokumentum-PR előtt a repón kívülre költöznek.
- **A héber szórend kérdésfájlja eltűnt** a `naplok/` alól; visszaállítandó.
- **A modellnév több körben nem volt igazolható** („GPT-6 alapú, pontos változat nem látható”). A proveniencia-sorba a szerkesztő váltásának adata kerül.
- **Bekerült a sablonba:**
  - lépésenkénti alcím és megállási feltétel;
  - a meglévő szkriptek átadása;
  - a modell névvel (Codex: `gpt-6.1-sol`, alágens `gpt-5.6-luna`, astra soha);
  - fizetős API előtt költségbecslés, tételenkénti kérés, kemény korlát;
  - DeepSeek-csapatmód, de a hatékonysága nincs mérve; a gráf utolsó feladata a kimenetek megírása;
  - magyar hibakeresés nem a DeepSeeké.

## 4. A szerkesztő döntései

**Meghozva (a szerkesztő, 2026-12-19, kérdésre adott válasz szó szerint):**
- **ALVIL-001 lánca:** „D: Zsolt 6–141”. A Zsoltárok 15 Seól-verse. A kritérium láncmegnevezése a motívumforrásba kerül (a gazdáé), a visszhang-kinyerést erre kell újrafuttatni.
- **G2928 (SECE):** „לָאַט”. A 2Sám 19:5 Macula-tokenje igazolja (H3813).
- **K54, a Károli-számláló:** „Javítás PR-ban”. A mentett Codex-számlálójavítás egy gazda ágán, független ellenőrrel; utána újramérés.
- **Kivétellista:** „Elfogadom”. A 6 kivétel a táblába kerül; a 3 valódi hiány pótlási tétel lesz; a B45, B46, B70 tartalmi kérdései a nulláról írt lapoknál jönnek.

A döntések a bevitel ágán helyőrzővel (`DT-F<nn>`) kerülnek a `dontesek/uj/<ágnév>.md`-be (`BRIEF_SABLON.md`).

**Nyitott:**
1. A bevitel indítása, és vele a fő munkafa visszaállítása.
2. A kivétellista (6 kivétel, 1 kérdés).
3. Az ALVIL-001 lánca (B / C / D / marad).
4. A G2928 javított alakja (SECE).
5. A K54 bukó módja: a Károli teljessége 0,75 → elfogadott pontosság vagy javítás.
