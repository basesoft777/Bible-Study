# F241-D20 Thayer–BDB gazda — átadó, 2026-12-13 (Opus 5.5, kontextuscsere ~400 ezernél)

Ág: `claude/f241-d20-thayer-bdb-9b0c2c`, munkafa `D:\Claude\Bible-Study\f241-d20-thayer-bdb-9b0c2c`, **rebase-elve az `origin/main`-re** (`eab5848f5`; azóta a main 2 committal előrébb), pusholva (force-with-lease után normál push). PR nincs. A részletes történet: `naplok/F241_D20_okszamlalo_jelentes.md` utolsó szakaszai; döntések: `dontesek/uj/f241-d20-thayer-bdb-9b0c2c.md` (DT-F241t … DT-F241ah), nyitott: `nyitott/uj/…` (N-F241ab). A session jegyzetmappája (mérések, tervezetek, spec): `C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_3067497c-3492-4566-a4d7-d23553ad0de3\`.

## Okonként (élő, a fejen; `python eszkozok/folt_szamlalo.py --ok <OK>`)

| ok | érték | állapot |
|---|---|---|
| THAYER-SZORA | 0 | kész (K41) |
| THAYER-FORRAS-OCR | 133 | nyitott: 131 bizonyítatlan ismeretlen alak (arámi, plene, név; 7 nem eldönthető) + 2 nem javítható futam (G1909 sz41, G2476 sz6) |
| THAYER-IDEZOJEL-ANGOL | 779 (normalizálva 0) | a csapat normalizálójára vár (`origin/claude/f241-d20-team` `462b69d35`); a számláló be van kötve (`thayer_hu` → `normalizal`, `--nyers`); amíg a modul nincs a fában, kiírja: „normalizáló: nincs … — nyers mérés” |
| THAYER-NEVALAK-ANGOL | 533 (normalizálva 0) | ugyanaz |
| THAYER-ZAROJEL-SZETES | 177 (normalizálva 0) | ugyanaz |
| BDB-KONYVFELOLDAS | 7 + 279 kivétel | nyitott 7: H8319 Lev 2:15 (tartományos Targum-idézet), H3063 Joel 4:30, H4480 1Sám 24:28, H5186 2Sám 9:15, H5930 2Móz 29:28, H7725 3Móz 5:33, H7760 Jób 40:40 |
| BDB-ZAROJEL | 61 + 533 kivétel | a csapat K47-szűkítésével (merge után) várhatóan 24 + 497; 36 kivétel elavul (törlendő a csapat-ág merge-ekor) |
| szotari_jel | 7645 (tág számláló) | a K48 két „We”-helye javítva; a szűkített 0 a csapat-ág mérése |

A `hibaokok.tsv` IDEZOJEL/NEVALAK/ZAROJEL-SZETES `utana` értéke a csapat-ág merge-e után, a modullal mérve frissítendő.

## KONYVFELOLDAS (DT-F241ah) — a 34 maradék
16 javítható → 15 bent (`hivatkozas_kezi` a `eszkozok/bdb_jelolt/forras_javit.py` `KEZI_HIVATKOZAS` listáján + B78, `bizonyitek=idezetegyezes+szamozas`), H8319 nyitott. 12 bizonyított álpozitív: 8 a számláló `konyvfeloldas_szukit` szabályával kiesik, 4 név szerinti kivétel. 6 nyitott. **Figyelem:** 6 bevitt sor (H1369, H1389, H5193, H5462, H5591, H7043) glossza-alapú „idézet” (a szenzus-szó, a héber fej a célversben igazolt) — a döntés idézetegyezést kér: a független visszakövetés ítélje meg, szükség esetén vond vissza. Tételes lista: jegyzetmappa `BDB_KONYVFELOLDAS_34.md`.

## Próba-rebase tanulsága
Egyetlen ütközés: `adat/hibaokok.tsv` `szotari_jel` sora. Megoldás: a main sora marad (ott mér a számláló), hozzá a saját proveniencia-toldás; a main `utana` mezője üres volt, ezért a K48-as B78-sorokra a folt-kapu HIBA-t adott → `utana=7645` mérésből (külön commit). A `folt_szamlalo.py` nem ütközött. A `push_elott.py` CI-egyezése a `teszt_folt_szamlalo.py`-t kérte a lépéslistára (pótolva).

## Nyitott döntések / ismert bukások
- A 6 glossza-alapú KONYVFELOLDAS-sor (fent).
- `eszkozok/bdb_jelolt/teszt_bont.py` `test_hivatkozas_kezi` a 15 új tuple miatt bukik (a teszt várt listáját frissíteni kell); `test_allapotok`, `test_hivatkozas_sorok`, `test_nezet_csak_jovahagyott_elteres` a régi táblán is bukik (örökölt, nem vizsgálva).
- A `bdb_forras_javitas.tsv` hash-e változott: az `adat/bdb_vers_jelentes.tsv` fejléc-hash és kimenetei újragenerálandók (ellenőrizd a generálót és az E-kaput).
- `teszt_sqlite_epit.py` `test_11_res_forras_egyezes` örökölt hiba; a közös `pardes.db` újraépítése (K45 tábla + index) nincs kész, a `teszt_tervor` sémateszt helyben piros.

## Pontos következő lépések
1. Független visszakövetés (Sonnet): a 15 KONYVFELOLDAS-javításból véletlen 5 sor (idézet + számozás), plusz a 6 glossza-alapú sor ítélete.
2. `teszt_bont.py` `test_hivatkozas_kezi` igazítása; a `bdb_vers_jelentes.tsv` újragenerálása, ha a kapu kéri.
3. Végleges rebase az `origin/main`-re (2 új main-commit).
4. VPS-kapu: `ssh biblialex-vps`, munkafa `/home/biblialex/.pardes/thayer_bdb/kapu` (detached; `git checkout --detach <fej>`), `nohup .venv/bin/python eszkozok/gepsor.py futtat --kizarolagos --leiras "Thayer-BDB PR-kapu" -- .venv/bin/python eszkozok/push_elott.py --alap origin/main --helyi-lapgen --pr-cim "[ELLENŐRZŐ] …"`, napló `/home/biblialex/.pardes/thayer_bdb/kapu.log`. Egy futás a `0d0749fa6`-on most fut (az átadó előtti fej) — eredménye tájékoztató, a végleges fejen újra kell.
5. Független ellenőr (`fuggetlen-ellenor`) a teljes diffen; legfeljebb egy javítókör.
6. C5-lista a PR-ba: a kiadott lapok változása (a K40 G1941 sz4 szórend az ISTENTISZT-en; a KONYVFELOLDAS-hivatkozások; a K41 „szóra” mondatok) — a négylapos próbával mérve a helyi gépsoron.
7. PR „[ELLENŐRZŐ]” előtaggal (a workflow-fájlt érinti); merge nem a gazdáé. PR-sorrend: generátor (bent) → Thayer–BDB → csapat.

*Proveniencia: scope=claude/f241-d20-thayer-bdb-9b0c2c, a fejen | forras=folt_szamlalo.py, folt_kapu.py, kis_kapuk.py, alágens-jelentések | ts=2026-12-13.*
