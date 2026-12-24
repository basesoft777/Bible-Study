# KI23.4-beolvasztó — átadó az utódnak (2026-12-24, claude-opus-5-6)

**Alap:** a szerkesztő, 2026-12-23: „Igen”, erre: „Indíthatom most ezt a két munkát, a BDB-vel párhuzamosan?” (1. A beíró eszköz bővítése a Thayerhez.)
**Állás:** az eszköz kész, az ág `claude/f241-beolvaszto-thayer`, a kód feje `30b69ea3c` (alap: `5341637f0`), **csak ezen a gépen van meg, nincs feltöltve**. Hátravan a rebase, az újramérés és a PR; a jelet a kapitány adja a KI23.9 (#1508) beolvadása után.

## Mi kész
- Láncprofil (`atemelt.PROFILOK`), kilenc osztály tartalmi szabállyal (`atemelt_thayer.py`), a Thayer tiltólistája (10 hely, `uj` = „*”), előre kiszámolt lenyomat (`lenyomat --csere --alap`), a minőségőr mindkét naplót olvassa.
- Mérés az `5341637f0` alapon: 1031 átemelt sor és a teljes, 3341 soros csereterv átmegy, 0 elutasított, `RENDBEN`; 107/107 teszt.
- Próbafésülés 2026-12-23: `30b69ea3c` + `e42b040c5` + `ee70a28d4`: 110/110, `teszt_minoseg.py` és `teszt_folt_kapu.py` (60) zöld. **Az újabb kapura (`a70843af9`) ez nem bizonyíték.**
- Egy Opus-kör, 8 lelet, mind javítva (`8dbeccdc3`); a kapitány szerint második kör nem kell (D83 2.).
- Részletek: `naplok/F241_KI23_4_beolvaszto_jelentes.md`; a beírás menete: `eszkozok/beolvaszto/README.md`, „A Thayer-lánc átemelt sorai”.

## A rebase várható ütközései
Mérve 2026-12-24-én, `git merge-tree`-vel az `a70843af9` ellen, rebase nélkül. Ütközés egy fájlban, két helyen: `eszkozok/beolvaszto/beolvaszt.py`. Mindkettőnél **mindkét oldal marad**:
1. A docstring parancslistája: a KI23.9 `eredet NAPLO [--ir]` sora és a mi `lenyomat NAPLO [--csere CSERE.tsv --alap REF]` sorunk; a régi, kapcsoló nélküli `lenyomat` sor kimarad.
2. `_parser()`: a `lenyomat` ágában a mi `--csere` és `--alap` kapcsolónk, utána külön `elif nev == 'eredet':` ágként a KI23.9 két sora.

A többi közös fájl (README, `atemelt.py`, `atemelt_naplok.tsv`, a két tesztfájl) magától összeállt. Commitonkénti rebase-nél az ütközés helye eltérhet, a feloldás ugyanez.

Nézendő akkor is, ha a git nem jelez:
- `KEZI_FAJTAK` → `HELYET_IGAZOLO` (`2f334d9f3`): a mi diffünk a régi nevet nem használja; rebase után `git grep KEZI_FAJTAK` legyen üres.
- `test_za1` a valódi jegyzék láncait sorolja (`[M.LANC]`); a Thayer-sorral a beíró gazda bővíti, nem ez a PR.
- A KI23.9 új részei (`utomeres --archivum-nelkul`, `eredet`, `vers_strongjai`) és a láncprofil együtt még nem futott.
- A tíz tiltott hely `regi` alakjának az új alap szövegében is állnia kell; ha nem, a kapu „nem áll a nyers szövegben” hibát ad.

## Futtatandó a rebase után
Előbb: `git worktree list`, és az ág feje. Próbamásolat és `TMP`/`TEMP` a `D:/Claude/scratch/` alá, a végén törölni. Teljes kapu és lapgenerálás ezen a gépen nem fut.
1. `python eszkozok/beolvaszto/teszt_beolvaszto.py [TESZTNEV …]`: egyben kb. 12 perc, 5–6 részre osztva, párhuzamosan 8–10. Az `a70843af9`-en 106 teszt áll, ehhez jön a hét `test_zc*`: 113 várható.
2. `python eszkozok/minoseg/teszt_minoseg.py` (1–2 perc) és `python eszkozok/teszt_folt_kapu.py` (párhuzamos terhelés mellett 19 perc volt).
3. A valódi csereterv eldobható klónban (`git clone --shared`, `core.autocrlf false`), soha nem a munkafában. A terv: `git show origin/claude/f241-ki23-4-thayer-elokeszites:naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv`; ellenőrizd, változott-e a 4b9bc5cd2 óta.
   - `python eszkozok/beolvaszto/beolvaszt.py lenyomat naplok/BEOLVASZTAS/thayer/naplo.tsv --csere <terv> --alap <commit>`
   - a klón `atemelt_naplok.tsv`-jébe a `thayer` sor (README 2. lépés; a mezők: `atemelt.THAYER_PROFIL`)
   - `python eszkozok/beolvaszto/beolvaszt.py beolvaszt <terv> --lanc thayer --alap <ugyanaz> --ir`
   - `python eszkozok/beolvaszto/beolvaszt.py utomeres naplok/BEOLVASZTAS/thayer/naplo.tsv`
   - várt: 3341 csere, ebből 1031 átemelt, 0 elutasított, `RENDBEN`. Ha a KI23.9 után egy sor `cella_hash`-e elavult, a csereterv készül újra, nem a hash íródik át.

## Nyitott pontok
- Rebase a friss gyűjtőágra, a fenti mérés, feltöltés, draft PR a `claude/f241-egyadat-gyujto` ágra; mind a kapitány jelére.
- Nem futott: teljes kapu, CI, `/code-review`.
- A valódi jegyzéksor és a beírás a KI23.4 beíró gazdájáé. A `thayer` napló megléte előtt a tiltólistája más láncot nem állít meg.
- 14 fordítássor `forras_hash`-e a beírás után sem a mai szakaszé (az eszköz kiírja); a beíró gazda nézze meg.
- A jelentés 4. pontja (a `teszt_minoseg.py` hibája) azóta a KI23.9 ágán is javítva (`7807b1f12`).
