*A 241 generátor-gazda 5 (claude-opus-5-5) írta a vegrehajto-sonnet alágensnek, az F284 eredménye után, a gazdacsere előtt (DT1124); a tervező gazda ezzel indítja az F285-öt (a `<MUNKAFA>` helyére az új munkafa útja).*

# F285: az enyhe kör B csomagja (G7 + G6 + G11 + egyedi + adat): a kód

- **Munkafa:** `<MUNKAFA>` (új munkafa a main-ről, az F284 merge-e után).
- **Ág:** `claude/f285-b-csomag`. Ágat ne válts, ne rebase-elj, ne pusholj, PR-t ne nyiss.
- **Brief:** `F285_B_CSOMAG_BRIEF.md`.
- **A jóváhagyott mondatok:** `naplok/F280_MINTAIV.md` 5. (G7), 8. (G11), 9. (egyedi) és 10. szakasz (DT1120); a G7 címkéi: `naplok/F241_IRANYITAS.md` F241-K28 (1) (a szerkesztő: „Igen, az A szerint”). Ezeket olvasd el teljesen.
- **Szerepek:** te írod a kódot, a tervező (Opus) ellenőriz. Minden fájl, commit és válasz magyarul.

Első lépés: írd ki a tényleges modellnevedet. A kért modell Sonnet; ha nem Sonnet vagy, állj meg.

## Szabályok

- Héber, görög vagy magyar szöveget tartalmazó kódot ne futtass inline (`bash -c`, heredoc); írd fájlba a saját scratchpadedbe.
- TSV: olvasás `split('\t')`, írás `'\t'.join()`; a `csv` modul tilos. Python: `/home/biblialex/Bible-Study/.venv/bin/python`.
- Commit: `git -c i18n.commitEncoding=UTF-8 commit -F <utf8-fájl>`, `F285.<n>: …`, a végén a saját tényleges modelled Co-Authored-By sora. Tételenként egy commit.
- A `nyilt_mag/`-ot állítsd vissza (`git checkout -- nyilt_mag/`), ne commitold.
- **Ne nyúlj:** `eszkozok/lapgen/bemenet/olvasoi_indok.py`, `adat/olvasoi_indoklasok.tsv` (F283), `lexikon/`, `.github/workflows/`; az `eszkozok/lapgen/alakosztaly.py`-hoz csak az F283 (#1135) merge-e után.
- A teljes `push_elott.py`-t és a teljes lapgen-tesztsort ne futtasd (a tervező egyszer, a végén).
- **A mondat betűre a mintaívé.** Ha a megvalósításhoz a mintaívben nem szereplő mondat vagy változat kellene, ⛔ állj meg, és írd meg a mondatmintával. A mintaívben nem szereplő *változatnál* (a három lapon nem előforduló kombináció) a generátor `KapuHiba`-val álljon meg, ne találgasson (DT-F284b (3)).
- A sablontábla új vagy szövegében változó sorának `dontes` mezője: `szerkesztői döntés (a szerkesztő, 2026-12-08: „jóváhagyom”; F241-K23 (1), DT1120, az integrátoron át)`; a G7 címkesoraié: `szerkesztői döntés (a szerkesztő, 2026-12-09: „Igen, az A szerint”; F241-K28 (1), az integrátoron át)`. Mintaívben nem szereplő sorra jóváhagyási szó nem kerülhet (D12).
- Új teszt közvetlenül futtatható legyen (`if __name__ == '__main__': unittest.main()` a fájl végén).

## Mérés: minden gyors próba külön munkafában

A gyors próba a futás idején olvassa a munkafát; ezért **minden próba a commitjából készített külön munkafában fut** (`git worktree add --detach ~/.pardes/f285/<név>_munkafa <commit>`), a mérés után `git worktree remove --force`. Az **alap** a kiinduló fejen: `~/.pardes/f285/alap` — ezt a tervező futtatja és méri, te ne.

```
cd ~/.pardes/f285/<név>_munkafa && python3 eszkozok/gepsor.py futtat --kizarolagos --leiras "F285 gyors próba <név>" -- /home/biblialex/Bible-Study/.venv/bin/python eszkozok/lapgen_gyors_proba.py --kimenet ~/.pardes/f285/<név>
```

A helyszámot a tervező méri (`eszkozok/lapgen_helyszam.py --lapok … --hely-tsv …`).

## Menet

| sorrend | tétel | mintaív | teendő | kapu | commit |
|---|---|---|---|---|---|
| 1 | **G7** | 5.1; F241-K28 (1) | Licencadónként egy sor, a bevezető: „**A licencek előírt forrásmegjelölései** (a licencadó szövegével, eredeti nyelven):”. Címkék: *Károli-fordítás (1908)* (MEK-mondat); *lxx-morph* (a két Kushniryk-mondat); *STEPBible-adatok* (a „Data created by …”, a „Refer others …” és a „You MAY …” mondat); *UBS Dictionary of Biblical Hebrew*; *UBS Dictionary of New Testament Greek*; *Open Scriptures* (a két „credit the Open Scriptures …” mondat); *SBL Greek New Testament apparátusa*; *MACULA héber nyelvi adatkészlet (Biblica)*; *Sefaria kapcsolat-adata*. A mondat → címke hozzárendelés technikai (konfig-tábla a `konfig.KOLOFON_MEGJELOLES` mellett), a címkék szövege sablonsor. A megjelölések szövege szó szerint; a saját mondatú forrás (LSJ, TWOT, tW) változatlan. Hiányzó címkénél a generátor megáll. A mondatok listája: `naplok/F284_kerdes.md` F241-K28 táblája. | lap-diff; teszt: minden lapon álló megjelölés-mondat címkét kap, a licenckapu (N223) változatlan | F285.1 |
| 2 | **G6** | 10. (HF76–HF79) | ELŐBB MÉRD a 4.2 kártya jelentésfájának okát (szülőpont, futam-összevonás, félkövér); ha nem a mintaív szerinti, ⛔ kérdés, a csomag többi része megy | saját kapu a kész lapon (a fa szintjei és a félkövér) | F285.2 |
| 3 | **G11** | 8.1–8.2 | ELŐBB MÉRD a szabályt (ahol a BDB a helyet maga idézi az adott pont alatt, a „bizonytalan” elmarad); a 8.2 második tagmondata a mérés után véglegesedik: ha a mérés mást mutat, ⛔ mondatmintával | saját kapu | F285.3 |
| 4 | **egyedi** | 9.1–9.7 | fajtánként a mintaív szerint; a 9.3 és 9.6 új változatai a három lapon nem jelennek meg (teszt szintetikus kitöltéssel) | osztálykapu vagy lap-diff | F285.4–… |
| 5 | **szövegváltozás nélküli** | 10. (HF63, HF127, HF128) | a mintaív 10. táblája szerint | lap-diff | külön commit |
| 6 | **adat** | 10. (G10: HF132, HF133; HF56; HF82, HF95, HF116) | Az adatjavítás `manual` provenienciával, a tábla saját rendjében; írás előtt a sorok összevetése az eredetivel (`CLAUDE.md` „TSV-olvasás”). **Csak a brief `ir` listájában álló táblához nyúlhatsz** (`adat/visszhang_tanuk.tsv`); más tábla (BDB-gyök, szótő, kiejtés, Thayer) ⛔: írd meg, melyik sor és mi a javasolt érték | lap-diff | tételenként |

Mindegyik tételnél: kód → kapu (`sablon_osztalykapu.py --kapu --alap origin/main`; az elavult ismert sort az `--ismert-ir` törli) → a változott tesztfájlok közvetlenül → gyors próba külön munkafában → commit. Ha a `lapgen_terkep.py --ellenoriz` eltér, `--ir`, külön commit.

## Ismeret az F284-ből

- A TSK-tábla (`konkordancia/TSK_kereszthivatkozasok.tsv`) KJV-kulcsú; a Károli-kulcs a `konkordancia/Karoli_versmegfeleltetes.tsv`-n át (`bemenet/kereszthiv.py` `_megfeleltetes`; pl. a Károli Préd 9:5 = KJV 9:3).
- A lapon minden „… kereszthivatkozása innen: X” cella X-ét a megnevezett tábla igazolja; ezt gépi kapu védi (`szamitas/kereszthiv._forras_kapu`, DT-F284c). Ha a kódod ezt megsérti, a generálás bukik.
- A G8-szavazat a TSK-táblából jön, nem a jelölt-sor forrás-mezőjéből (DT-F284b).
- A HF83 (motívum-azonosító a 6. szakasz indoklásában) az F283 területe.
- Az F284 első teljes kapuja ezeken bukott; minden commit előtt futtasd: `cd eszkozok/lapgen/tesztek && /home/biblialex/Bible-Study/.venv/bin/python -m unittest teszt_szerkezet` (GK-01: bemenetenként pontosan egy `b<nn>_` függvény, a segédfüggvény neve ne kezdődjön így; GK-05: motívumazonosító a kódban, kommentben sem; GK-08a: `szamitas/` és `megjelenites/` alatt nincs `.join()` és f-string, a `raise` sorban a `%`-formázás megengedett), és `/home/biblialex/Bible-Study/.venv/bin/python eszkozok/ellenorzes/kis_kapuk.py --alap origin/main` (K2: minden változott `eszkozok/**/*.py`-ba, a tesztekbe is, UTF-8 wrapper).

## A végén

- Egy összesítő gyors próba a végső fejen, külön munkafában (`~/.pardes/f285/vege`), és várd meg; ha a generálás bukik, ⛔.
- **Osztálykapu:** új 0, elavult 0, jóváhagyás nélküli új sor 0.
- **A kiadott HAMART-lap** (`lexikon/`) nem változhat; ha a változás a régi generátort is érintené, ⛔.

## A válaszod

Tételenként: a commit hash; mi változott (fájl:sor); a kapu és a teszt kimenete; a G6 és G11 mérése; a ⛔-pontok. A végén: a briefen kívül talált hibák; a gyors próbák munkafái és kimenetei.
