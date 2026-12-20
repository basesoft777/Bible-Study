# F241-D20 vonzat-jegyzet (PR #1267, piszkozat) — állapot a heti keret nullázódásáig (2026-12-14)

**Szerkesztői ütemezés (az orkesztrátor közvetítésével, 2026-12-14):** „heti reset után” — a HAMART- és ISTENTISZT-kiadással együtt.

## Kész
- Kód: `eszkozok/szotari_glossza.py` `vonzat_jegyzet_le` a `bdb_olvasoi_glossza` kimenetén; az olvasó-szerver (`olvaso_szerver/blokkok.py` `_szk_glossza`) üres új glosszánál a régi címet mutatja.
- Mérés (lapi, a main 53f61da02 és az ág kódja ugyanazon a bemeneten): 10 egység × 3 nézet, mind javulás; ítélet: `naplok/F241_pontcim_lapi_valtozasok.tsv` (30 sor, `manual:claude-opus-5-5 (gazda)`).
- Független ellenőr (1 kör, ELTÉRÉS: 5) → javítókör (8eb32358f): nevek (H3460, H5838), H7651/5 fejléc, olvasó-szerver pótcím, proveniencia, teszt/docstring.
- Tesztek: `teszt_f270_b` OK. CI a d044b76f-n zöld volt.

## Hiányzik
1. `git merge origin/main` (a `naplok/F241_pontcim_lapi_valtozasok.tsv` ütközhet a #1266 soraival: unió) és újramérés (`pontcim_mero.py --lapi --pillanatkep` a main és az ág kódján, `osszevet`).
2. Teljes kapu: `python eszkozok/gepsor.py futtat -- python eszkozok/push_elott.py --helyi-lapgen` (a lassú `teszt_szintek.py` kötelező: a `szotari_glossza.py` a `LASSU_LEFEDETT` listán).
3. A javítókör újraellenőrzése a különbségre (8eb32358f), ha az orkesztrátor kéri.
4. C5: a kiadott ISTENTISZT-001-en a H7121 Qal/6/g „a dolgot jelölő ל +” → „a dolgot jelölő ל” (a C5-listába).
5. Követő tétel: az olvasó-szerver pótcíme (`szokartya_szoveg.elso_tagmondat`) a héber eltávolítása után csonkot ad („2 +?”).
