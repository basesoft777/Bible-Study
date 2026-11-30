# F07.A10 kapujavítások — jelentés (2026-11-30)

**Mért lelet:** a `9_tagolas` utalás-maszk magyar oldala a forrás-oldali lezárás tükre lett: az A10/D2 hat mért esete (G1607, G0101, G1437, G2532, G3361, G3778) átmegy; a regresszió (0 USD) 46 530 érvényes BDB- és Thayer-soron (BDB 29 311, Thayer 17 219) **RENDBEN→SÉRTÉS 0**, SÉRTÉS→RENDBEN 2 (G3778 sz10; BDB H2498 sz6, mindkettő valódi utalás-maszk javulás). A hetedik eset (G4183) szakasz-összevonás, nem maszk-eset: változatlanul kézi.

*(proveniencia: `scope=adat/forditasok.tsv érvényes BDB+Thayer sz-sorai, régi (HEAD) és új forditas_kapuk.ellenoriz_tagolas, szakaszonként | forras=eszkozok/forditas_kapuk.py (0 USD) | ts=2026-11-30`; a mért esetek a `forditas/thayer_api/adag7*/kapu_eredmeny*.jsonl` `vegleges` mezői)*

## (b) G1473 sz3 — bontó
`bont.py` `angol_en_glossza`: az egyedüli `I.` bekezdés, ha az előző bekezdés vesszőre végződik („personal pronoun,”), az angol „I” glossza, nem romai fej. A korpuszon egyetlen találat (G1473); a valódi egyedüli `I.` fejek (G0907, G4862) mondatzáró pont után állnak, változatlanok. Következmény (a repó F203 általános módja szerint): a `thayer_szakaszok.tsv` csak a G1473-nál változik (sz2 + sz3 → egy szakasz, a 3–9 → 3–8 újraszámozás); a `forditas_atkulcsol.py --regi-rev HEAD --ir` 6 sort átkulcsolt (bájtazonos hash), az összefűzött sz2 a régi sz2 + sz3 („…személyes névmás, én.”) szó szerinti összefűzése — új fordítás és API-hívás nincs; a sort kézzel `sonnet` állapotra emeltem az új forrás-hash-sel, `manual` proveniencia-jelöléssel a `megjegyzes`-ben. Újragenerált, tőle függő táblák (csak fejléc/sorszám): `thayer_forras_javitas.tsv`, `thayer_sigla.tsv`, `thayer_vers_jelentes.tsv` (a G1473 sorszámai). Tesztek: `teszt_bont.py` `AngolEnGlossza` (4); a szakaszszám 17 220 → 17 219 (`teszt_lanc.py`); az aranyminta T127 útvonala `I/2/-` → `-/2/-` a tesztben (`ARANY_FELULIR`), a kézi aranyminta-tábla érintetlen.

## (c) `16_sigla` — `New T.` / `Old T.`
`thayer_kapuk.py` `_LANC_ELOTT`: a `New ` / `Old ` utáni `T` (G3051: „of the New T.”) nem kiadás-sigla. Tesztek: `teszt_lanc.py` `test_kapu_new_t_old_t_nem_sigla` (pozitív: az önálló, `Gen. T`, `Newton T` stb. T továbbra is sigla; negatív-irány: az önálló T hiánya a New T. mellett is SÉRTÉS).

## (d) `9_tagolas` utalás-maszk (DT620 feltételei)
`forditas_kapuk.py`: `_UTAL_H_LEZAR` (a magyar oldal lezárása, a `_UTAL_LEZAR` tükre: és/alatt/alább,lent,fent/a,az/sub/végén,elején kivétel; a névelő utáni szabad szó is szabad szó); a forrás-oldali bevezető nagybetűs `See`/`Cf` is; az `examples` kitöltő szó (G3361). Tesztek: `teszt_forditas_kapuk.py` `TagolasUtalasHuTukor` (6 mért eset pozitív + az utalás melletti valódi jelölő elhagyása negatív; maszk-határesetek).

## CI-javítások (az integrátor jelzésére)
- **F218 hash-őr:** a mérce három bemenete szándékosan változott; a `naplok/F218_referencia.tsv` négy sora frissítve (sha256 és méret, LF-normalizált bájtokon), okonként: B20 `adat/thayer_szakaszok.tsv` és B20 `adat/thayer_forras_javitas.tsv` (#917 (b): a G1473 újrabontása, ill. a bontó kódhash-e a fejlécben), B21 `adat/thayer_vers_jelentes.tsv` (ugyanaz, a G1473 sorszámai), B18 `adat/bdb_szakasz_hu.tsv` (lent). A HAMART-001 lap regressziós futását **nem** futtattam (a #914 mintáját követtem: csak a megnevezett sorok változnak); ha a lap Thayer-bemenete érintett, a regresszió az integrátor kapuja.
- **E1 26. szabály (4 BDB-sor):** a `hu_illeszt.py` importálja a `forditas_kapuk.py`-t (a magyar oldali jelölőfelismerés), ezért a (d) maszk-változás jogosan érinti; `hu_illeszt.py --ts 2026-11-11` újragenerálta a `bdb_szakasz_hu.tsv`-t: 5 sor változott (H3427 sz18, H3782 sz19, H3956 sz7, H9009 sz11: `horgonnyal` → `illeszkedik`; csak a besorolás és a jelölőmező). `ellenoriz.py`: SÉRTÉS 0.

## Nem e tétel
- `teszt_forditas_vedelem.py` `LaponAll.test_rontott_masolat_jelez` (G1311): régebbi (az ellenőri jelentés is jelezte).
