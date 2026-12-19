# Feladat a DeepSeek Prónak — az ALVIL-001 visszhang-megfelelői: lánc, Targum, Vulgata, BDB rokon nyelvek (egymásra épülő csomag), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („készits elő új feledatot, ha több egymásra épülő van egyben add ki”, 2026-12-16). Alap: `naplok/F241_IRANYITAS.md` D35, „bemenet-teljesség”: minden küszöbös motívumra a kötelező bemenetek, köztük a visszhang-adat (`adat/visszhang_megfelelok.tsv`, B38) legalább egy sora. Az ALVIL-001 küszöbös (`adat/lap_kuszob.tsv`), és ma 0 sora van. A kimeneted **kinyerés, nem végleges adat**: a táblába az orkesztrátor tölti be, egy másik kéz ellenőrzése után (`adat/SEMA.md` 2.53, „Két kéz”).*

## Munkamód — kötelező

- **Csak olvasol**, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. Más fájlt nem hozol létre, nem módosítasz, nem törölsz; **adattáblába (`adat/`, `konkordancia/`) nem írsz**, és a `megfelelo_kinyer.py`-t sem futtatod írással. Segédszkriptet a repón kívül, ideiglenes mappában futtathatsz.
- **Nem commitolsz, nem pusholsz, ágat nem váltasz.**
- **TSV-olvasás:** soronként `split('\t')`, írásnál `'\t'.join()`; a Python `csv` modulja alapbeállítással elrontja ezeket a táblákat. A `#`-kal kezdődő sor megjegyzés.
- Az alak **szó szerint** a forrás versszövegéből jön, mert az ellenőrzés gépileg összeveti vele. Amit nem találsz, annak üres az alakja, és a `megjegyzes` kimondja. Hiányt nem töltesz ki sejtéssel.
- **A magyar szöveg** (a `jelentes` és a `megjegyzes`) legyen rövid és egyszerű: 1–4 szavas jelentés, egymondatos megjegyzés. Minden sorhoz írd meg az angol jelentést is a `jelentes_angol` oszlopba; a magyart az ellenőr ehhez méri.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. A lánc levezetése

A lánc-szavakat és a láncverseket a generátor vezeti le a motívumadatból. A szabály a kódban áll, ezt olvasd el és alkalmazd az adatra (a kódot ne módosítsd, és ne futtasd a teljes generátort):

- `eszkozok/lapgen/szamitas/nyelvi_hatter.py`: `_lanc_szavak`
- `eszkozok/lapgen/bemenet/motivum.py`: `lanc_mag`
- a szabály szöveges leírása: `adat/SEMA.md` 2.53, „A lánc honnan jön”; `sablonok/6_PaRDeS_lexikon_oldal_sablon.md`, „A 4.11 visszhang-blokk szabályai”

Az adat: az `adat/elofordulasok.tsv` ALVIL-001 sorai (74 sor; oszlopok: `pardes_szint`, `gerinc_elem`, `strong`), a motívum kritériuma (`motivumok/ALVIL-001.md`), a héber szöveg (`konkordancia/TAHOT_kivonat.tsv`) és a Károli-versek (`konkordancia/Karoli_1908.tsv`).

**Kimenet:** `naplok/KULSO_DEEPSEEK_ALVIL_lanc_2026-12-16.tsv`, oszlopai: `strong`, `igehely` (Károli-alak, pl. `1Móz 37:35`), `indok` (melyik szabályág adta).

Ha a szabály két úton is olvasható, vagy a lánc üres, **itt állj meg**, és az összesítőbe írd le, mit találtál. Üres lánc is lehet helyes eredmény.

### 2. Targum és Vulgata megfelelők (a lánc minden versére)

Minden (`strong`, `igehely`) párra keresd meg a versben azt a szót, amellyel az ókori fordító a lánc szavát visszaadja:

- **Targum** (arámi): `konkordancia/Targum_PD.tsv`
- **Vulgata** (latin): `konkordancia/Vulgata_Clementina.tsv`

Mintának nézd meg a HAMART-001 meglévő sorait az `adat/visszhang_megfelelok.tsv`-ben, és a módszer leírását: `naplok/F178_jelentes.md`, valamint az ellenőri jelentések, `naplok/ELLENOR_F178.md` és `naplok/ELLENOR_F178_2.md`. Ezekből látszik, mit kifogásolt az ellenőr.

- `alak`: a versben álló szó, betűre (két előfordulás ` · `-tal elválasztva);
- `lemma`: a szótári alak;
- `betoldas`: `igen`, ha a fordítás olyan láncversbe teszi a szót, ahol a héberben nincs; különben `nem`.

### 3. BDB rokon nyelvi háttér (lánc-szavanként egyszer)

A lánc-szó BDB-szócikkéből a rokon nyelvi alakok:
- a szócikk: `konkordancia/BDB_teljes_unabridged.tsv`;
- a rokon írások: `konkordancia/BDB_rokon_irasok.tsv`;
- minta: a HAMART-001 `forras = bdb` sorai.

A `lemma` itt a nyelv neve (arab, asszír, szír …). Csak az kerül be, ami a szócikkben áll.

**A LXX-oszlop nem a te feladatod:** azt a `megfelelo_kinyer.py lxx` gépileg állítja elő.

## A 2–3. lépés kimenete

`naplok/KULSO_DEEPSEEK_ALVIL_visszhang_kinyert_2026-12-16.tsv`. Oszlopai az `adat/visszhang_megfelelok.tsv` oszlopai, ugyanebben a sorrendben, a végén egy további oszloppal:

```
motivum	strong	igehely	forras	alak	lemma	kiejtes	jelentes	betoldas	megjegyzes	kinyeres	modell	ellenorzes	proveniencia	jelentes_angol
```

- `motivum` = `ALVIL-001`; `forras`: `targum` · `vulgata` · `bdb` (a `bdb` sornál az `igehely` üres);
- `kiejtes`: üres (gépi);
- `kinyeres` = `modell`; `modell` = a tényleges modellazonosítód; `ellenorzes`: üres (az ellenőr tölti);
- `proveniencia`: `scope=ALVIL-001 lánc-szó <strong> <igehely> | forras=<Targum_PD.tsv | Vulgata_Clementina.tsv | BDB_teljes_unabridged.tsv> | ts=<ÉÉÉÉ-HH-NN>`.

## Összesítő

`naplok/KULSO_DEEPSEEK_ALVIL_visszhang_2026-12-16.md`:
1. Fejléc: `KÜLSŐ VÉLEMÉNY (DeepSeek Pro, csak olvasó, kinyerés) | modell=… | ts=…`
2. A lánc: lánc-szavak, láncversek száma, melyik szabályág adta; ha megálltál, miért.
3. Számok: sorok forrásonként; üres alakú sorok és az okuk; betoldások.
4. A bizonytalan sorok, egy-egy mondattal.
