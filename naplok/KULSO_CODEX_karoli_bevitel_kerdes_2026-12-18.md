# Feladat a Codexnek — a Károli-szótövező köreinek bevitel-előkészítése: egy patch, teljes tesztfutás, CI-kapuk (egymásra épülő csomag), 2026-12-18

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („még 2 codex feladatot”, 2026-12-18). A `KAROLI-SZOTARI-ALAK` körei négy (esetleg öt) egymásra épülő diffben állnak a `naplok/` alatt. A reset után egy gazda viszi be őket. Ez a feladat úgy készíti elő a bevitelt, hogy a gazdának már csak alkalmaznia, ellenőriznie és commitolnia kelljen.*

**Modell:** fő menet **`gpt-6.1-sol`**; alágens nem kell. Astrát ne használj. A fejlécbe a tényleges modell kerül, a forrással.

## A diffek, ebben a sorrendben

1. `naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff`
2. `naplok/KULSO_CODEX_karoli_tovalto_2026-12-16.diff`
3. `naplok/KULSO_CODEX_karoli_ragos_2026-12-16.diff`
4. `naplok/KULSO_CODEX_karoli_4kor_2026-12-17.diff`
5. `naplok/KULSO_CODEX_karoli_5kor_2026-12-17.diff`: **csak ha létezik**, és az összesítője (`…_5kor_2026-12-17.md`) szerint befejezett, zöld kör. Különben négy diffel dolgozol, és ezt jelölöd.

A `_v1`, `_v2` változatokat ne használd.

## Meglévő szkriptek

| mi | hol |
|---|---|
| a tesztfuttató | `python eszkozok/teszt_futtat.py` (`--gyors`), lásd `CLAUDE.md` „Shell” |
| a push előtti kapu | `python eszkozok/push_elott.py --reszleges` (csak olvasó részleges futás; **teljes kaput ne indíts**, az a gép sorát egy órára lefoglalja) |
| a CI kapulistája | `.github/workflows/ellenorzes.yml`: a változott fájlokra futó lépések |
| a tábla generátora | `eszkozok/szoto/szotari_alak_epit.py` → `adat/szoto/karoli_szotari_alak.tsv` |
| a számláló | `python eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK [--teljes]` |
| a pontosságmérés | `eszkozok/szoto/meres.py` |
| a hibaok-sor szabálya | `adat/hibaokok.tsv`, `adat/SEMA.md` 2.88; a folt-kapu: `eszkozok/folt_kapu.py` |

## Munkamód — kötelező

- Magyarul írsz. A repóban követett fájlt nem módosítasz. Repón kívüli másolatban (`git worktree` **nélkül**, sima másolat vagy `git archive HEAD`) dolgozol. A repóba csak a `naplok/` alatti új fájlok kerülnek. Nem commitolsz, nem pusholsz.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Alkalmazhatóság a mai HEAD-re

A másolatban a diffeket sorban alkalmazd: `git apply --check`, majd `git apply`. Diffenként jegyezd fel:
- sikerült-e;
- ütközött-e a mai `main`-nel (a diffek a `2ce83781c` HEAD-re készültek, azóta a `main` mozdulhatott);
- ha igen, melyik fájl melyik részén.

**Megállás:** ütközésnél ne oldd fel találgatva. Írd le pontosan, és állj meg.

### 2. Egy összevont patch

Az alkalmazás után készíts **egyetlen** összevont diffet a mai HEAD-hez képest: `naplok/KULSO_CODEX_karoli_bevitel_2026-12-18.diff`.

Benne:
- a kód;
- a tesztek;
- a számláló kiterjesztése (`--teljes`);
- az újragenerált `adat/szoto/karoli_szotari_alak.tsv` (a generátorral, kézi szerkesztés nélkül).

Mellé egy fájl- és sorstatisztika.

### 3. Teljes tesztfutás és a CI-kapuk

A másolatban:
- `python eszkozok/teszt_futtat.py` (teljes, nem `--gyors`);
- a két szótövező-teszt és a számláló tesztje;
- a CI azon lépései, amelyek a változott fájlokra futnak (az `ellenorzes.yml`-ből): UTF-8 `reconfigure`, `csv`-tilalom, a generált fájl fejléce, a folt-kapu (E49) stb.;
- `push_elott.py --reszleges`.

Lépésenként az eredmény. **Ha a folt-kapu új javítósort vagy hibaok-frissítést kér,** készítsd el a javasolt `adat/hibaokok.tsv`-sort (az `utana` érték, a proveniencia a tényleges modellekkel, köreként). Ez is a diffbe kerül, de külön jelölve.

**Megállás:** ha bármelyik teszt vagy kapu elbukik, ne javíts; írd le, és állj meg.

### 4. Végső mérés

- `--teljes` és motívumszavak: előtte (a mai HEAD) és utána;
- `meres.py`: előtte és utána.

Ezek a számok az összesítő elejére és a javasolt hibaok-sorba kerülnek.

## Összesítő

`naplok/KULSO_CODEX_karoli_bevitel_2026-12-18.md`:
1. **Fejléc** a modellel.
2. **Melyik diff ment be,** ütközések.
3. **A tesztek és a kapuk** lépésenként.
4. **A számok** előtte és utána.
5. **A gazdának:**
   - a javasolt commit-bontás (egy vagy több commit, tétel-azonosítóval: `F241: …`);
   - a PR-leírás vázlata;
   - a proveniencia-sorok;
   - és hogy mit futtasson még a gépen (a teljes kaput a gép során át).
