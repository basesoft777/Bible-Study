# 218c gazda 15 — az ANTROP-001 próbalap (P4): elakadás a bemenet-kapun, és átadó (2026-12-03)

*Író: `claude-opus-5-5` (kért: Opus). Session: VPS (`biblialex-vps`), gazda 15. Ág: `claude/218c-antrop-probalap` (alap: main dacc97f6). Indítás: az integrátor (local_4b031570), 2026-12-03, a #995 merge-e után.*

**Mért lelet:** az ANTROP-001 próbalapja nem készült el. A generátor 1,3 mp után, a bemenet-ellenőrzésnél megállt (kilépési kód 1):

> `BUKÁS (ANTROP-001): B05: a Strong-keresés forrássora nem nevezi meg a mért Strong-halmazt; a pillanatkép frissessége nem igazolható: futtasd újra a teljesség-mérést`

- **Parancs:** `gepsor.py futtat -- python eszkozok/general.py --cel lexikon2 --mod munka --id ANTROP-001 --kimenet <scratchpad>`. A gép sorában 298 mp-et várt; a kimenet üres.
- **Az ok:** a B05 bemenet (`adat/lapgen_bemenetek.tsv:28` → `naplok/F123_teljesseg_ANTROP-001.tsv`, `# GENERÁLT: eszkozok/teljesseg_meres.py ANTROP-001`) a 2026-11-03-i mérés pillanatképe (a972767c). A `strong` háló proveniencia-sora (`scope=TAHOT-teljes+TAGNT-teljes: egy versben (G4151|G4152)+(G5590|G5591) | (H5315)+(H2416) | … | ts=2026-11-03T08:50Z`) még nem tartalmazza a `strong=…` mezőt. Ezt a frissességi kapu kéri (`eszkozok/lapgen/bemenet/dontes.py:172–195`, `_MERT_STRONG_RX = strong=([\w+]+)`). A kapu későbbi, mint a mérés; a HAMART-001, az ISTENTISZT-001 és a TEREMT-001 mérése már az új alakban van, az ANTROP-001-é nem.
- **Generátorhibának nem látszik:** a kapu a szándéka szerint működik, és elavult bemenetből nem készít lapot. Ez a próbalap első lelete: egy befagyasztott motívum bemenete a generátor mai bemenet-kapuin nem megy át.

## Döntés kell (az integrátor)
A „javítás nélkül” (IRANY 1.) szabály kérdése: **szabad-e a próbalap előtt újrafuttatni az `eszkozok/teljesseg_meres.py ANTROP-001`-et?** Ez frissíti a generált `naplok/F123_teljesseg_ANTROP-001.tsv`-t, de lehet, hogy az új mérés más találatszámot ad.
- (a) **Igen:** ez a bemenet frissítése, nem a lap javítása. A mérés az ágon commitolódik, és az eltérése (versszám hálónként, régi és új) a jelentésbe kerül. Utána a próbalap generálása, kapuk, mérés.
- (b) **Nem:** a próbalap eredménye ez a bemenet-BUKÁS, és a többi bemenet-kapu sorsa nem látszik. Ekkor hasznos lehet egy mérés, amely a B05-öt átmenetileg kihagyja, hogy a többi kapu leletei is látsszanak. Ehhez viszont kódhoz kell nyúlni, ezért nem javaslom.

## Átadó (a kontextus elérte a 250 ezres küszöböt; csere a lépéshatáron)
- **A gazda 15 kész munkája:**
  - #992 (F241.Z8: Z8, N266, N267), merge 2e5852f8.
  - #995 (KOLOFON_NEM_URES, D57), merge dacc97f6.
  - A jelentés: `naplok/F241_jelentes.md` „F241.Z8” és „F241.Z8 utóélete”; a döntések: `naplok/F241_dontesek.md` D56, D57.
- **VPS-környezet:**
  - A teljes olvasó-adatbázis: `/home/biblialex/pardes/pardes.db` (a main b0dbafb5-ből, 1135,7 MB). A main változásakor frissítendő; az integrátor írja a csapdák közé.
  - Az olvasó-teszthez a `~/Bible-Study/.venv/bin/python` kell (Flask); a `push_elott` így fut: `PARDES_DB=/home/biblialex/pardes/pardes.db ~/Bible-Study/.venv/bin/python eszkozok/push_elott.py`.
  - A 3.11-es Python: `~/py311/bin/python`.
- **Az utód első lépése:** az integrátor fenti döntése szerint (a) vagy (b). Ha (a): `python eszkozok/teljesseg_meres.py ANTROP-001` a gép sorában, összevetés a régi pillanatképpel. Utána a generálás, majd a kapuk: `olvasoi_kapu.py ANTROP-001 --lexikon-konyvtar <ki>/lexikon --reszletes`, és a `visszaeses_kapu.py ANTROP-001 --uj <lap>` a mostani `lexikon/ANTROP-001_TUDOMANYOS.md`-hez képest. Végül a próbalap a `generalt_proba/ANTROP-001_probalap/` alá (precedens: `generalt_proba/*_proba/`).
- **Csapda:**
  - Magyar szöveget tartalmazó kódot ne futtass inline heredocból.
  - A `push_elott` alatt ne szerkeszd a munkafát.
  - Az integrátor üzenete a VPS-ről csak a záró üzenet első mondatán és az ágon át jut el; a `~/jegyzetek/218c/GAZDA15_UZENETEK.md`-t is olvassa.
  - Kevés a keret (a heti keret 72%-a elfogyott), ezért takarékosan.

## Az (a) újramérés eredménye (2026-12-03, a B05 döntése után; az integrátor, local_4b031570)

**Mért lelet:** az újramérés nem oldja fel a B05-öt. A mai `teljesseg_meres.py` szópár módban (`--kollokacio`) a Strong-forrássorba nem írja a `strong=…` mezőt (`eszkozok/teljesseg_meres.py:259–260`, a `prov_strong` a kollokációs ágban), csak az egyszavas ágban (`:264–265`). A B05 frissességi kapuja (`eszkozok/lapgen/bemenet/dontes.py:188–191`) ezért szópár módú motívumon a mai eszközzel sem mehet át. Az ANTROP-001 az egyetlen ilyen motívum a négy közül, így ez kód- és kapuhiány, nem elavult adat. A döntés 4. feltétele szerint a kódhoz nem nyúltam, és az új mérést nem commitoltam: a B05 bemenete mindkét alakban ugyanúgy bukik, a mérés pedig 8 mp alatt reprodukálható.

- **Parancs** (az eredeti paraméterekkel, a `naplok/F123_teljesseg_ANTROP-001.md` fejléce szerint; a gép sorában; a kimenet a scratchpadbe ment, mert a `--ki` a kézzel írt `.md`-t is felülírná): `teljesseg_meres.py ANTROP-001 --kollokacio --rokon G4151=G4152,G5590=G5591 --karoli-szavak "lélek,lelki,szellem,szellemi" --ki <scratch>/F123_teljesseg_ANTROP-001`. Futásidő 8,1 mp, 0,8 GB.
- **Az új Strong-forrássor:** `scope=TAHOT-teljes+TAGNT-teljes: egy versben (G4151|G4152)+(G5590|G5591) | (H5315)+(H2416) | forras=TAHOT_kivonat.tsv+TAGNT_kivonat.tsv | n=71 | ts=2026-12-03T10:38Z`. Nincs benne `strong=`.
- **Hálónkénti versszám, régi (2026-11-03) → új:**
  - strong: 71 → 71, a halmaz azonos.
  - karoli: 1072 → 1072, a halmaz azonos.
  - szotar: 1357 → 1359. **A találathalmaz változott (külön lelet):** új a Filem 1:25, a Júd 1:19 és a Júd 1:20; kiesett a Fil 1:25. A Fil 1:25 → Filem 1:25 könyvnév-javításnak látszik, a két Júdás-vers a szótári vers-jelentés tábláinak azóta bővült adatából jön. Egyiket sem ellenőriztem.
- **A sorállapotok változása** (az azóta hozott jelölt-döntések miatt): E 20 → 29, J 37 → 49, ELTÉRÉS 2443 → 2424; 408 sor különbözik az első öt oszlopban.

## Döntés kell (az integrátor), a próbalap továbbra is áll
A B05 szópár módban nem teljesíthető. A lehetőségek, mind kódváltozás, ezért nem az én döntésem:
- (1) A `teljesseg_meres.py` kollokációs ága is írja a `strong=<a szópár Strongjai>` mezőt; utána újramérés és próbalap.
- (2) A B05 kapu a szópár módú forrássort a `scope` mező páralakjából ellenőrizze.
- (3) A próbalap eredménye ez a bemenet-BUKÁS marad.

Az (1) egysoros eszközjavítás, a kapu változatlan marad, és a mérés eredménye nem változik, csak a forrássor. Ezt javaslom; külön kis PR-ban, a próbalap előtt.

## A P4a állása és a gazda 16 átadója (2026-12-03, a gazda 15 kontextusa a 300 ezres határon)
- **Döntés:** D58, az (1) változat (az integrátor, local_eda3dad8).
- **Megvalósítás:** [PR #1001](https://github.com/basesoft777/Bible-Study/pull/1001), ág `claude/218c-p4a-strong`, fej `d27ef6470028226758f7479729a006d1c11ba9d6` (a main 78af4e0c-ről). A `push_elott` 0 HIBA (venv, `PARDES_DB=~/pardes/pardes.db`). A CI-t még nem néztem, merge-kérés még nincs.
- **Tartalom:** a `teljesseg_meres.py` `strong_forrassor` függvénye mindkét módban írja a `strong=` mezőt. Új teszt: a valódi ANTROP-001 szópár-forrássor átmegy a `b05_teljesseg`-en. Eredmény: `futtat.py dontes.Pillanatkep` 4 OK, `teszt_teljesseg_meres.py` 11 OK.
- **A gazda 16 lépései:**
  1. A PR #1001 zöld CI-je, merge-kérés az integrátornak a fej SHA-jával.
  2. A merge után a main behúzása erre az ágra (`claude/218c-antrop-probalap`).
  3. Újramérés a gép sorában (a parancs fent, „Az (a) újramérés eredménye”). Csak a `.tsv` kerüljön a `naplok/F123_teljesseg_ANTROP-001.tsv` helyére, mert a `--ki` a kézzel írt `.md`-t is felülírná. Utána commit.
  4. A próbalap javítás nélkül (`general.py --cel lexikon2 --mod munka --id ANTROP-001`, a gép sorában), utána a kapuk (`olvasoi_kapu.py`, `visszaeses_kapu.py`). A lap a `generalt_proba/ANTROP-001_probalap/` alá.
  5. A jelentésben az első lelet a B05-BUKÁS marad, változatlanul; a szótár-háló halmazváltozása (Fil 1:25 → Filem 1:25, Júd 1:19, 1:20) külön lelet, ellenőrizetlenként.
- **Takarítás:** az ideiglenes P4a-worktree a merge után eltávolítandó: `git worktree remove /tmp/claude-1001/-home-biblialex-Bible-Study--claude-worktrees-218c-zaro-lista-111532/af885602-27fc-4bdc-8ae6-04faecbb13dc/scratchpad/p4a`.
- **A VPS-üzenetek:** `~/jegyzetek/218c/GAZDA15_UZENETEK.md`.
