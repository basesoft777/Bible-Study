# F241-D20 BDB-GLOSSZA-ELSO-ALANY (PR #1269, piszkozat) — állapot a heti keret nullázódásáig (2026-12-14)

**Szerkesztői ütemezés (az orkesztrátor közvetítésével, 2026-12-14):** „heti reset után” — a HAMART- és ISTENTISZT-kiadással együtt.

## Kész
- Kód: `eszkozok/lapgen/bemenet/kartya_lap.py` `_bdb_utoszuro` → `_rol_fo_ag_vagas` (a `_rol_felsorolas_le` a fő ágon, őrrel); új ok és számláló: `hibaok_szamlalo.py --ok BDB-GLOSSZA-ELSO-ALANY` (a main kódján 122, a fejen 31), `adat/hibaokok.tsv` sor.
- Mérés (lapi, a main 53f61da02 és az ág kódja): 91 egység × 3 nézet, 90 javulás, 1 semleges (H3581); ítélet a változástáblában (273 sor). H8074 (HAMART-001) „elpusztul, Támárról” → „elpusztul”, a C5-listában (H27a).
- Független ellenőr (1 kör, ELTÉRÉS: 4) → javítókör (a00e2dfd2): DT1211 a helyőrző helyett (E26), igei levágott tag (H5493) és zárójeles folytatás (H5158) őre, meta-jelző (H3381), C5-lista.

## Hiányzik
1. `git merge origin/main` (a változástábla és a `hibaokok.tsv` ütközhet: unió) és újramérés.
2. Teljes kapu (gépsor, `push_elott.py --helyi-lapgen`) és CI zöldre (a javítókör előtti fejen az E26 miatt piros volt).
3. A javítókör újraellenőrzése a különbségre, ha az orkesztrátor kéri.
4. A 31 nyitott egység: az őr szerint tartalomvesztő vágások; javításuk tételenkénti szabályt kívánna (a számláló első hármat ír ki).
