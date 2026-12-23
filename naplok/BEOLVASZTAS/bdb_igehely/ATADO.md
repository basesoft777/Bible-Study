# F241 KI23.5 — átadó a beíró gazdának (2026-12-23)
1. **Előfeltétel:** a KI23.9 beolvadt; a beolvasztó `fej_lep` bővítése kész (18 cella); a JELENTES 6–7. pontjának válaszai megvannak.
2. **Újrafuttatás a beolvadt állapoton:** `python naplok/BEOLVASZTAS/bdb_igehely/futtat.py` (kb. 5 perc; a Sefaria-archívum kell: `PARDES_TANU_BDB`). Előtte a két generált BDB-tábla legyen friss. A számváltozást a listák git-diffje mutatja. A `vak_minta.py huz` és `huz2` ne fusson: felülírja a kulcsot.
3. **Ítéletek:** `itelet_kezi.tsv`, `nevsor_kezi.tsv`, `vak/`; tartalmi kulccsal, tehát megmaradnak. Ami már nem illik: `nyitott.tsv`, „ELÁRVULT ÍTÉLET” (ma 5; a szabály szigorítása miatt). A kérdőívek: `vak/kerdoiv_*.md`, a válaszok: `vak/valasz_*.tsv`.
4. **Csoport kikapcsolása:** `valtozas.py`, `BUKOTT`. Ha a kapitány az IG2SZ-t vagy az IG2K-t nem engedi, ide kerül.
5. **A `valtozas.tsv` még nem beadható.** Hiányzik: `proveniencia`, `regi_proba`, a Sefaria betű szerinti idézete (a repóba nem kerülhet, licenc), a MACULA-tétel szó szerinti idézete a szórendnél. A `csoport`, `ki239_atfedes`, `magyar` oszlop elhagyandó. Egy cella cseréi hátulról előre állnak, a `k/n` a köztes szövegre szól: a sorrend nem cserélhető fel.
6. **A mért tanúk** (`mert_tanuk.tsv`): a számpárok a `*_meres.tsv`-ben. A betűcserénél a vak minta 50 alatt van, a kapu `mert_vak`-kal elutasít, amíg nincs döntés.
7. **Összetartozó sorok:** a KISERO és a fő cseréje együtt írandó; a H3051 három, a H4803 három sora is.
8. **Pótlandó:** a KI23.9 új névsorai (JELENTES 8.), a H1962 visszaírása, a 7 vitatott, már javított szórend.
9. Írás után: `hu_illeszt.py`, `bdb_vers_jelentes.py`, a `bdb_forras_jelolt.tsv` lezárt sorai, utána a KI23.7 listái (az érintett cellák hash-e változik).
