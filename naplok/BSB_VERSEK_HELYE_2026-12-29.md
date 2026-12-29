# A Berean-versek (BSB) helye az olvasó adatbázisában (2026-12-29)

**A szerkesztő szava:** „Előbb a Berean. Javítom a Berean-versek helyét, utána egyetlen csere; a KJV-versek addig várnak” (a szerkesztő, 2026-12-29, chat). Mért eredmény: a 21 695 BSB-versből 21 683 kerül a helyére; a javítás előtt 21 042 került volna be, ebből 12 rossz Károli-vershez.

*modell: claude-opus-5-6 · ág: `claude/bsb-versek-helye` · alap: `e500e14ca` · brief nélkül, a szerkesztő közvetlen kérésére*

## 1. Az ok

A `BSB_Strongs.tsv` versszáma nem egységesen héber (MT): az `ellenorizetlen` jelű fejezetek egy része a KJV számozását követi. Az építő minden BSB-verset a `Karoli_versmegfeleltetes.tsv` `igehely_mt` oszlopán át helyezett el. Amióta a main ezt az oszlopot kitöltötte (F241), a KJV-számozású fejezetek versei elcsúsztak: a tartalmi őr 563 olyan verset hagyott ki, amely a 2026-12-13-i adatbázisban megvolt, 12 ismétlődő szövegű vers pedig átment az őrön, és eggyel vagy több verssel odébb került (pl. 3Móz 6:1 → 6:8).

## 2. A javítás

`eszkozok/sqlite_epit.py`, `bsb_kjv_fejezetek`: fejezetenként a tartalom dönti el, melyik számozás áll. Ahol a két szabály más Károli-verset ad, a célvers héber Strong-számainak a BSB-versben meglévő hányada szavaz, a fejezetre összegezve; ha a KJV szerinti cél illik jobban, a fejezet a KJV-versek szabályával (`_kjv_cel`) kerül a helyére, egyenlőségnél az MT marad. A versenkénti őr (`bsb_bizonytalan`) változatlan. A `BSB_Strongs.tsv` és a `Karoli_versmegfeleltetes.tsv` nem változott.

## 3. Mérés (teljes próbaépítés)

| | 2026-12-13-i adatbázis | javítás előtt (e500e14ca) | javítva |
|---|---|---|---|
| elhelyezett BSB-vers | 21 422 | 21 042 | 21 683 |
| `bsb` sor | 275 167 | 269 891 | 278 057 |

A 2026-12-13-i adatbázishoz képest: elveszett 0, más helyre került 0, új 261. A javítás előttihez képest 12 vers kerül vissza a helyére, a többi tábla sorszáma nem változik (a jelentés- és a meta-tábla kivételével).

*proveniencia: scope=pardes.db teljes építés, `bsb` tábla | forras=eszkozok/sqlite_epit.py --mod teljes, három adatbázis összevetve | ts=2026-12-29*

## 4. Nem fedi

- 12 vers továbbra is kimarad, jelentéssorral: Préd 2:25, Hós 2:1, 11:11, 12:1, Ézs 9:19, 64:1, Jób 17:1, 36:33, Péld 12:1, 4Móz 30:1–2, Zsolt 145:13 (BSB-számok). A Károliban összevont vagy a tartalmi küszöböt el nem érő versek.
- A BSB továbbra is 36 könyv; a hiányzó könyvek (2Sám, Ezsd, Dán, Újszövetség) nem tárgya a javításnak.
- Az olvasó a fő `pardes.db` újraépítése után mutatja a változást.
