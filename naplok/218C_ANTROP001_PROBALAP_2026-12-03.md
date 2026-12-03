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
