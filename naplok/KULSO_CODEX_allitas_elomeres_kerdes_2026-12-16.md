# Feladat a Codexnek — állítás-előmérés a HAMART-001 és az ISTENTISZT-001 prózáján, a mai adaton (többlépcsős), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („Jöhet egy új feladat ha több lépcsős egyben add ki. Codex-ben fog menni.”, 2026-12-16). Alap: `naplok/F241_IRANYITAS.md` D35, „A HAMART-001 és az ISTENTISZT-001 nem nulláról”. A próza novemberi, az adat és a generátor azóta változott. „Ha a próza és a mai adat között nagy az eltérés, a nulláról írás kérdése mérésre alapozva a szerkesztő elé kerül.” Ez a feladat ezt a mérést adja.*

*Ez **előmérés, nem a kiadás F2-lépése**. A hivatalos állítás-ellenőrzés modellje a szabály szerint Opus (`.claude/agents/allitas-ellenor.md`). Az eredményed azt dönti el, mennyi munka vár ránk, és melyik tételeken. A kimeneted adat, nem döntés.*

**Javasolt modell:**
- fő menet: `gpt-6.3-astra`, `effort=high`;
- az 5. lépés második keze: alágensben **`gpt-6-luna`**; a fejlécbe a tényleges neve kerül.

## Munkamód — kötelező

- Minden, amit írsz, **magyarul**.
- **Csak olvasol**, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. Kivétel: ha az 1. lépés szkriptje a saját generált fájlját (`naplok/ALLITAS_<ID>.md`) írja felül, az megengedett, mert az generált fájl, újrafuttatással frissül. Más fájlt nem módosítasz; adattáblába nem írsz; prózát nem írsz át.
- **Nem commitolsz, nem pusholsz, ágat nem váltasz.**
- **TSV-olvasás:** `split('\t')`, a `csv` modul alapbeállítással nem használható. Héber, görög vagy magyar szöveget tartalmazó kódot ne futtass inline: írd fájlba, a repón kívül.
- **Kétirányú tilalom:** emlékezetből sem igazolsz, sem cáfolsz. Ami nem a repó adatából vagy egy lekérdezésből jön, az „nem eldönthető”.

## 1. lépés — friss K-lista a mai adaton

Futtasd az `eszkozok/proza_allitas.py`-t a két motívumra (a használat a docstringjében áll), a mai `main` állapotán. Jegyezd fel a commitot (`git rev-parse --short HEAD`).

A régi listák: `naplok/ALLITAS_HAMART-001.md` (113 K-tétel) és `naplok/ALLITAS_ISTENTISZT-001.md` (62). Ha a szkript ezeket felülírja, előtte a régit másold a repón kívülre, mert a 3. lépésben kell.

## 2. lépés — minden K-tétel ítélete

Az ítélet szabályai a `.claude/agents/allitas-ellenor.md`-ben állnak:
- a hét kötelező kérdés: Ki? · Mit? · Sorrend? · Hány? · Kvantor? · Egy versből a csoportra? · A lap másik helye?;
- az ítélet: igazolt · hamis · vitatott · nem eldönthető;
- a bizonyítéktípus;
- „Ami nem hiba”.

Ezeket pontosan kövesd. A szerep-, modell- és íróeszköz-pontok ott a Claude-ügynökre szólnak, nem rád.

Olvashatod: `motivumok/<ID>.md`, `adat/elofordulasok.tsv`, `adat/kapcsolatok.tsv`, `konkordancia/` (TAHOT, TAGNT, Karoli_1908, BDB, Thayer), `eszkozok/lekerdez.py`.

## 3. lépés — összevetés a korábbi ítéletekkel

Korábbi ítélet:
- `naplok/ALLITAS_ISTENTISZT-001_atnezes.md`;
- a HAMART-001-re a régi listán álló gépi és kézi ítéletek, és ha van, a lektori napló: `naplok/KIADAS_HAMART-001_lektor.md`.

Tételenként: **új** (a régi listán nem volt) · **eltűnt** · **változott ítélet** · **változatlan**. A változásnál add meg az okot, ha az adatból látszik: melyik adatsor vagy tábla változott.

## 4. lépés — az eltérés mértéke

Motívumonként:
- hány K-tétel van;
- ebből hány hamis és hány vitatott;
- hány ilyen új vagy változott ítélet a régihez képest;
- melyik szakaszban sűrűsödnek (a forrás `RÉS` neve szerint).

Egy mondatban: a próza **javítható** (a hamis tételek helyben javíthatók), vagy az eltérés olyan széles, hogy a **nulláról írás kérdése** felmerül. Ez javaslat, a döntés a szerkesztőé.

## 5. lépés — második kéz a hamis tételeken (alágens, más modell)

Egy alágensben, **`gpt-6-luna`-val**, csak a 2. lépésben **hamis** ítéletű tételeket ítéltesd meg újra, vakon:
- az alágens a K-tételt, a verset és az adatot kapja, az első ítéletet és indokát nem;
- ugyanaz a hét kérdés és ugyanaz a négy ítélet.

Az egyezést és az eltérést te vezeted fel. Amelyik tételen eltér a két kéz, az „vitatott (két kéz eltér)” lesz.

## Kimenet

| fájl | tartalom |
|---|---|
| `naplok/KULSO_CODEX_ALLITAS_HAMART-001_elomeres_2026-12-16.md` | a HAMART-001 2–3. lépése: K-tételenként az ítélet, a hét válasz, a bizonyíték, és az összevetés a régivel |
| `naplok/KULSO_CODEX_ALLITAS_ISTENTISZT-001_elomeres_2026-12-16.md` | ugyanez az ISTENTISZT-001-re |
| `naplok/KULSO_CODEX_ALLITAS_elomeres_osszesito_2026-12-16.md` | fejléc; a 4. lépés táblája és mondata; az 5. lépés egyezése; „Amit nem tudtam eldönteni” |

A fejléc:

```
KÜLSŐ VÉLEMÉNY (Codex, állítás-előmérés, csak olvasó) | modell=<a tényleges modell> | effort=<szint> | masodik_kez=<az alágens tényleges modellje> | commit=<HEAD> | ts=<ÉÉÉÉ-HH-NNTÓÓ:PP>
```

A K-tétel ítéletsorának alakja (a 2. lépés fájljaiban):

```
### K<n> — <igehely(ek)> — <igazolt | hamis | vitatott | nem eldönthető>
Állítás: „<a mondat, legfeljebb 30 szó>”
Ki? <igen/nem/n.a.> · Mit? … · Sorrend? … · Hány? … · Kvantor? … · Csoport? … · Másik hely? …
Bizonyíték: <típus> — <fájl:sor vagy lekérdezés és eredménye>
Indok: <egy-két mondat; hamisnál a hibát mutató idézet>
Régihez képest: <új | eltűnt | változott: <régi> → <új>, ok | változatlan>
```
