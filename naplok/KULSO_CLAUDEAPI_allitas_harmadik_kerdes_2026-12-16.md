# Feladat a harnessnek (Anthropic API) — harmadik, független ítélet 18 állításon, ahol a Codex és a DeepSeek eltért (egymásra épülő csomag), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („jöjjön egy harmadig itélet”, 2026-12-16). Előzmény: a HAMART-001 és az ISTENTISZT-001 prózájának állítás-előmérése. Ugyanarra a 30 állításra a Codex (`gpt-6.3-astra`) és a DeepSeek (`deepseek-v4-pro`) csak 13 esetben ítélt egyformán. Ahol a Codex hamisnak ítélt egy állítást, a DeepSeek szinte mindig igazoltnak. Ez a feladat dönti el, ki látta jól. A te ítéleted lesz a harmadik, és a kettő ítéletét **nem látod**.*

**Modell:** `claude-opus-5-5`, `effort=high`. A hivatalos állítás-ellenőr modellje is Opus (`.claude/agents/allitas-ellenor.md`).

**Keret:** legfeljebb **5 USD**. A válaszok `usage` mezőiből számold, az Opus 5.5 díja 4 / 20 USD millió bemeneti / kimeneti tokenenként. 4 USD-nél fejezd be a folyamatban lévő tételt, és állj meg. A rendszerprompt és az állandó bemenet gyorsítótárazása ajánlott.

## Munkamód — kötelező

- Magyarul írsz.
- Csak olvasol, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. Nem commitolsz, nem pusholsz.
- **Vakság:** ezeket **nem nyitod meg**:
  - `naplok/KULSO_CODEX_ALLITAS_*`;
  - `naplok/KULSO_DEEPSEEK_magyar_proba_*`;
  - minden más fájl, amely e tételek korábbi ítéletét tartalmazza.

  Ha véletlenül mégis látsz egyet, írd le az összesítőben.
- A szabályok **pontosan** a `.claude/agents/allitas-ellenor.md` szerint:
  - a hét kötelező kérdés minden tagmondatra;
  - a négy ítélet: igazolt · hamis · vitatott · nem eldönthető;
  - a bizonyítéktípus;
  - „Ami nem hiba”;
  - a kétirányú tilalom: emlékezetből sem igazolsz, sem cáfolsz.

  Az ottani szerep-, modell- és eszközpontok a Claude Code-ügynökre szólnak; te a bemenetet és az adatot kapod, és a lekérdezéseket a harness eszközeivel futtatod.

## A tételek (ebben a sorrendben)

| # | motívum | K-tétel |
|---|---|---|
| 1 | HAMART-001 | K106 |
| 2 | ISTENTISZT-001 | K59 |
| 3 | HAMART-001 | K83 |
| 4 | ISTENTISZT-001 | K23 |
| 5 | HAMART-001 | K137 |
| 6 | HAMART-001 | K68 |
| 7 | ISTENTISZT-001 | K49 |
| 8 | HAMART-001 | K45 |
| 9 | ISTENTISZT-001 | K15 |
| 10 | HAMART-001 | K7 |
| 11 | HAMART-001 | K80 |
| 12 | HAMART-001 | K24 |
| 13 | ISTENTISZT-001 | K75 |
| 14 | HAMART-001 | K136 |
| 15 | ISTENTISZT-001 | K63 |
| 16 | HAMART-001 | K108 |
| 17 | HAMART-001 | K97 |
| 18 | HAMART-001 | K111 |

A K-tétel szövege a `naplok/ALLITAS_<motívum>.md` „Ellenőrzési lista (kézi)” szakaszában áll, a verssel, a héber vagy görög sorral és a „Mondaton kívüli adattal” együtt.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Bemenet-előkészítés (kód, modell nélkül)

Tételenként gyűjtsd ki:
- a K-tétel teljes blokkját a `naplok/ALLITAS_<motívum>.md`-ből;
- a motívum forrásának (`motivumok/<ID>.md`) azon mondatait, amelyek ugyanarra az igehelyre vagy pontra vonatkoznak; ez a 7. kérdés adata;
- az `adat/elofordulasok.tsv` és az `adat/kapcsolatok.tsv` érintett sorait.

**Megállás:** ha egy K-tétel nem található a fájlban, jelöld, és lépj a következőre.

### 2. Ítélet tételenként (`claude-opus-5-5`)

A hét kérdés tagmondatonként, és a lekérdezések. A lekérdező: `python eszkozok/lekerdez.py`, például `scan <Strong>`, `kollokacio <Strong> <Strong>`, `karoli <igehely>`. A TAHOT-, TAGNT- és Károli-sorok: `konkordancia/`. Az ítélet bizonyítékkal.

### 3. Önellenőrzés

Ahol az ítéleted „hamis”, idézd szó szerint a hibát mutató bizonyítékot. Ahol „igazolt”, nézd meg még egyszer a 4. (Hány?) és az 5. (Kvantor?) kérdést a teljes korpuszon, ne csak a motívum sorain. Itt szokott elsikkadni a hiba.

## Kimenet

`naplok/KULSO_CLAUDEAPI_allitas_harmadik_2026-12-16.md`, tételenként:

```
### <#>. <motívum> K<n> — <igazolt | hamis | vitatott | nem eldönthető>
Állítás: „<a mondat, legfeljebb 30 szó>”
Ki? … · Mit? … · Sorrend? … · Hány? … · Kvantor? … · Csoport? … · Másik hely? …
Bizonyíték: <típus> — <fájl:sor vagy lekérdezés és eredménye>
Indok: <egy-két mondat; hamisnál a hibát mutató idézet>
```

## Összesítő (ugyanannak a fájlnak az elején)

1. **Fejléc:** `KÜLSŐ VÉLEMÉNY (Anthropic API, harmadik ítélet) | modell=<tényleges> | effort=<szint> | koltseg_usd=<a usage-ből> | ts=…`
2. **Az ítéletek eloszlása.**
3. **Mely kérdéseknél** (Ki? Mit? …) dőlt el a „hamis” ítélet.
4. **Vakság:** megnyitottál-e tiltott fájlt.

Az összevetést a korábbi két ítélettel az orkesztrátor végzi.
