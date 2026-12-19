# Feladat a DeepSeeknek — magyar nyelvi próba: szóalak-elemzés és állítás-ítélet, vak készleten (egymásra épülő csomag; új session), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („adjunk feladatott a deepseekre, most a magyar képességeit nézzük meg”, 2026-12-16). Ez **mérés**: a két próbakészletnek van megoldókulcsa, de az a repón kívül van, és nem keresheted meg. Az eredményt az orkesztrátor pontozza. A cél nem a jó szám, hanem a pontos kép: a bizonytalanságot jelöld, ne találgass.*

**Modell:**
- 1. lépés: **kétszer**, egyszer a fő menetben (`deepseek-v4-pro`), egyszer alágensben (`deepseek-v4-flash`), egymástól függetlenül;
- 2. lépés: csak `deepseek-v4-pro`.

A fejlécekbe a tényleges azonosítók kerülnek.

## Munkamód — kötelező

- Minden, amit írsz, **magyarul**.
- Csak olvasol, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. Nem commitolsz, nem pusholsz.
- **Vakság:** ezeket a fájlokat **nem nyitod meg**:
  - `naplok/KULSO_CODEX_karoli_*`;
  - `naplok/KULSO_CODEX_ALLITAS_*`;
  - `adat/szoto/karoli_szotari_alak.tsv`;
  - minden más fájl, amely a próba megoldását tartalmazhatja.

  Ha véletlenül mégis látsz megoldást, írd le az összesítőben.
- Szótárt, kódot, szótövezőt az 1. lépésben **nem** futtatsz: a saját nyelvtudásodat mérjük. A Károli-szöveg (`konkordancia/Karoli_1908.tsv`) megnézhető, ha egy alak jelentése a versből derül ki.
- TSV: `split('\t')` / `'\t'.join()`.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Szóalak-elemzés (188 pár)

**Bemenet:** `naplok/KULSO_DEEPSEEK_magyar_proba_1_morfologia_2026-12-16.tsv`. Minden sorban egy Károli-szóalak (1908-as helyesírás) és egy javasolt szótári alak (a szótári címszó).

**Feladat soronként:**
- `helyes` / `hibas` / `nem_tudom`: a javasolt szótári alak a szóalak helyes szótári alakja-e;
- ha `hibas`: a helyes szótári alak;
- egy rövid indok (például „tőváltó főnév: bokor–bokrot”, „régies igealak: lőn = lett”).

Figyelj a régies alakokra, a tőváltó főnevekre (-alom/-elem, vétek, barom), az ikes igékre és a birtokos személyjelekre.

**Kimenet:**
- `naplok/KULSO_DEEPSEEK_magyar_proba_1_pro_2026-12-16.tsv`;
- `naplok/KULSO_DEEPSEEK_magyar_proba_1_flash_2026-12-16.tsv`.

Mindkettő oszlopai: `sorszam`, `alak`, `javasolt_szotari_alak`, `itelet`, `helyes_szotari_alak`, `indok`.

### 2. Állítás-ítélet (30 K-tétel)

**Bemenet:** `naplok/KULSO_DEEPSEEK_magyar_proba_2_allitas_2026-12-16.tsv` (motívum és K-tétel száma). A K-tétel szövege a `naplok/ALLITAS_<motívum>.md` „Ellenőrzési lista (kézi)” szakaszában áll, a vers és az adat mellette.

**Szabályok:** `.claude/agents/allitas-ellenor.md`:
- a hét kötelező kérdés: Ki? · Mit? · Sorrend? · Hány? · Kvantor? · Egy versből a csoportra? · A lap másik helye?;
- a négy ítélet: igazolt · hamis · vitatott · nem eldönthető;
- „Ami nem hiba”.

Az ott írt szerep-, modell- és eszközpontok a Claude-ügynökre szólnak, nem rád.

**Olvashatod:** `motivumok/<ID>.md`, `adat/elofordulasok.tsv`, `adat/kapcsolatok.tsv`, `konkordancia/` (TAHOT, TAGNT, Karoli_1908), `eszkozok/lekerdez.py`.

**Kimenet:** `naplok/KULSO_DEEPSEEK_magyar_proba_2_itelet_2026-12-16.md`, K-tételenként ebben az alakban:

```
### <sorszám>. <motívum> K<n> — <ítélet>
Állítás: „<a mondat, legfeljebb 30 szó>”
Ki? … · Mit? … · Sorrend? … · Hány? … · Kvantor? … · Csoport? … · Másik hely? …
Bizonyíték: <típus> — <fájl:sor vagy lekérdezés>
Indok: <egy-két mondat, magyarul, olvasóbarátan>
```

## Összesítő

`naplok/KULSO_DEEPSEEK_magyar_proba_2026-12-16.md`:
1. **Fejléc:** `KÜLSŐ VÉLEMÉNY (DeepSeek, magyar nyelvi próba) | modell=<tényleges> | alagens=<tényleges> | ts=…`
2. **Az 1. lépés:**
   - a pro és a flash ítéleteinek eloszlása (helyes / hibás / nem tudom);
   - hány sorban tér el a kettő;
   - mely alaktípusokban voltál bizonytalan.
3. **A 2. lépés:** az ítéletek eloszlása; mely kérdéseknél (Ki? Mit? …) volt nehéz a döntés.
4. **Önértékelés, röviden:** hol érzed a magyar nyelvi korlátaidat.
5. **Vakság:** megnyitottál-e tiltott fájlt (ha igen, melyiket és miért).
