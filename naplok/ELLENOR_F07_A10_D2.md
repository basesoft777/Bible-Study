# ELLENOR_F07_A10_D2 — független ellenőri jelentés (F07: A10 + D2 + D3)

*Ellenőr: `fuggetlen-ellenor` (`claude-fable-5-2`), tartomány `dceb8975..02f0fdac` (ág `claude/thayer-a10`, PR #909), szint `teljes`. A jelentést a hívó session mentette (a szerepfájl szerint); a szöveg az ellenőr válasza, tömörítve a táblázat sorainak lényegére. Ítélet: **ELTÉRÉS 5 tétel**.*

**Igazolt (a bizonyítékokkal az ellenőr jelentésében):** a CI a head-re zöld; `forditasok.tsv`: 505 új sor (mind `sonnet`, `claude-sonnet-5-5`, 2026.11.30, v6), 158 lecserélt sor (mind `elavult`), érvényes sor nem változott, üres 0, dupla kulcs 0; 505/505 `forras_hash` újraszámolva egyezik; teljesség: 5 426 Strong, 17 220 szakasz, 17 220 érvényes `sz<n>` sor, hiányzó/árva/dupla/üres 0; szakaszhatár-újraosztás (G3588, G1487, G2983, G4183) rendben; a kézi javítások 21 Strongon hűek; G3022 `see` kivétel indokolt; `forditas.py` `potol` és `_parok_index` helyes; sigla-tábla: csak a számoszlopok és a `proveniencia` változott; kapuk és `terminologia.tsv` nem változtak; titok 0 találat; futásnapló-költségek egyeznek (112,5903); tesztek zöldek.

## ELTÉRÉS

1. **Közepes — G3051 sz2:** a kézi „mint αἱ γραφαί az Új T.-ben” megfordítja az értelmet (a forrásban a τά λόγια jelöli az Újszövetséget). Javaslat: genitivus, `T` sigla megtartásával.
2. **Közepes — G5056 sz7:** az „és lejjebb” betoldás („down” már a „kezdve”-ben van).
3. **Közepes — költség a dokumentumokban:** a brief `kovetkezo` és a D1 állapotsor 112,5903 USD-t ír; a duplikált indítással a becsült kumulatív 120,9–122,9 USD. Egy mondat mindkét helyre; a plafon pénzkérdés, a szerkesztőé.
4. **Apró — `megjegyzes`:** az A10 négy kézi Strongjának 14 változatlan gépi sora is „kézzel igazította” megjegyzést visel; a D2-sorokban nincs forrás-batch.
5. **Apró — teszthiány:** a `--potol` vegyes esete (érvényes marad, `elavult` íródik) nincs tesztelve.

## A diffen kívül talált (nem számolt tétel)
- `eszkozok/teszt_forditas_vedelem.py` `LaponAll.test_rontott_masolat_jelez` bukik (`('G1311','Thayer','sz3') not found in []`); a G1311 a diffben nem változott, valószínűleg régebbi.
- G1473 sz3: a bontó az „I.” glosszát („én”) üres szövegű jelölőnek vette; a fordítás helyes, a jelölő hibás (bontó, nem e tétel).
- G3051 gyökéroka: a `16_sigla` kapu az „O. T. / N. T.” „T” betűjét siglának veszi (ezért „Új T.-ben”).

## Javítókör (a végrehajtó, 2026-11-30) — l. a naplóban a „Javítókör” bekezdést
