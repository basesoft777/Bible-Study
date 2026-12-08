# F280 — kérdések az integrátornak

## F241-K23 (`var`, 2026-12-08) — a mintaív kész, és a main CI-bukásának oka: lapváltozás a kiadott HAMART-lapon

**F241-K23: a mintaív kész: `naplok/F280_MINTAIV.md`.** Két rész: (1) a mintaív a szerkesztő elé (D7, D8 3.); (2) a main CI-bukásának igazolt oka és a javítás két útja: (a) a lap nem változik (ajánlott, technikai), (b) a kiadott HAMART-lap változik (a lap-diff betűre lent, C5).

### (1) A mintaív (D7)

61 sablonsor 38 jóváhagyandó tételben (45 meglévő sor szövege változik, 16 új változatsor; 9 tétel számsemleges), okcsoportonként (G1, G2, G4, G5, G7, G8, G9, G11, egyedi), a három lap valós értékeivel; mellette 10 szövegváltozás nélküli javítás és a javítási sorrend.

Döntést kér, a mondatok előtt: **G3 (a 4. szakasz kettős 4.x számozása)** — (A) a számozás marad (jóváhagyott szerkezet, Z13 O70), a hivatkozás megnevezi a nyelvi részt („a héber rész 4.2. pontja”), ajánlott; vagy (B) folytonos számozás (görög 4.1–4.7, héber 4.8–4.15, közös 4.16–4.18). A mintaív (A) szerint készült.

Kiemelt: az 1.3 nem csak alaki: a „A kapcsolatok között tartalmi kapcsolat is van, nem csak szövegközelség.” (TEREMT 8. szakasz) **hamis**, mert a kapcsolattípus csak „szomszédos” vagy „közös igehely” lehet (`adat/SEMA.md` 2.33). A 9.3 a K17/K19-ben jóváhagyott HF48-mondatot bontja két mondatra (a csonkaság, HF88, csak így szűnik meg).

Kérdés a szerkesztőnek (javaslat, egy mondatban): „Jóváhagyod a mintaív mondatait, és a 4. szakasz számozásánál az (A) utat (a hivatkozás nevezi meg a nyelvi részt)?”

### (2) A main CI-bukásának oka (igazolva)

`scope=friss klón, 2f0dca03 (a #1102 merge-e), Python 3.11 (~/py311), lexikon/HAMART-001 TUDOMANYOS és KIZARASOK | forras=generalt_nezetek.lap_ujragen a szamkiosztas.py --ir előtt és után (a lap dátuma rögzítve); szkriptek: a gazda scratchpadje (ci_repro.py, lj_proba.py) | ts=2026-12-08`

**A lánc (mérve):**
1. A szamkiosztás előtt a lap bájtra azonos a commitolttal (TUDOMANYOS, KIZARASOK: nincs eltérés).
2. A `szamkiosztas.py --ir` tíz helyőrzőt oszt ki (a `DT-F241ic` és a #1086 `DT-F273a…i` helyőrzője kap végleges számot); a `jeloltek.tsv` 22 cseréje közt a HAMART-001 hat sorának `dontes_ref` mezője: pl. a Jób 16:18-é `DT683 · DT-F273c` → `DT683 · <a DT-F273c végleges száma>`.
3. A régi generátor (`eszkozok/szerep_kizart.py` `nyom_lapra`, és a 6. szakasz jelölt-táblája a `lexikon_general.py`-ben) a döntés nyomából a **helyőrzőt kihagyja** (a lapon helyőrző nem állhat, `ellenoriz.py` 21. szabály (i)). Helyőrzős állapotban a hat sor jegyzete így csak a sor cellájában már álló forrást ismétli („Forrás: TSK-ajánlás (1Móz 4:11).”), és a `tablajegyzet.ismetlo_jegyzet` (F212 I4) elhagyja; feloldott állapotban a jegyzet „…; szerkesztői döntés.” lesz, nem ismétlő, ezért megjelenik.
4. Az eltérés tehát nem csak DT-szám: az `orzes_sertes` (`generalt_nezetek.py` 359.) nem írja ki a lapot, a K01/E39 a régi lapon bukik. A KIZARASOK azonos dátummal azonos (ott csak a dátumszabály változtat).

**Mit jelent:** a generátor kimenete a döntés számozásától függ, pedig nem szabadna. Két helyes javítás van; a lap-diff a második esetén áll elő.

**(a) ajánlott — a csak döntésre utaló jegyzet ismétlő, a lap nem változik.** A feloldott jegyzet („Forrás: TSK-ajánlás (1Móz 4:11); szerkesztői döntés.”, „Forrás: csoportos kizárás, 9 vers; szerkesztői döntés.”) a sor cellájához csak annyit tesz, hogy szerkesztői döntés; a 3. és a 6. szakasz táblájának minden sora az (elutasítva + indok). Az F212 I4 szabálya (a csak a sort ismétlő jegyzet elmarad) ezért a „; szerkesztői döntés” végződést nem tekinti új adatnak (`tablajegyzet.ismetlo_jegyzet`: a végződés levágása után ugyanaz a három minta). Így a helyőrzős és a feloldott állapot lapja várhatóan azonos, a kiadott HAMART-lap nem változik, és a main futása a PR merge-e után zöld; C5-nézés nem kell (a várakozás nem mérés: a megvalósítás a két állapot lapját bájtra összeveti, és ha eltérés marad, megáll). Mérve: a repó egyetlen commitolt lapján sincs ma „…; szerkesztői döntés.” végű jegyzet (`lexikon/*_TUDOMANYOS.md`, 0 találat), tehát más lapot sem érint. Kapu: teszt, amely a hat sor jegyzetét helyőrzős és feloldott döntésnyommal állítja elő, és a két lapszöveg egyezését méri; mellette a CI maga.

**(b) — a jegyzet megjelenik, lapváltozás (C5).** A `nyom_lapra` a helyőrzőt nem hagyja ki, hanem „szerkesztői döntés”-ként írja, és a `generalt_nezetek._dt_norm` a „szerkesztői döntés”-t és a DT-számot egy jelre normalizálja; a kiadott lap lapjavítás-sorokkal változik. A lap-diff betűre (a kiadott `lexikon/HAMART-001_TUDOMANYOS.md` látható szövege; a többi eltérés a 3. és a 6. szakasz jegyzetjeleinek átszámozása, szövegük nem változik):

3\. szakasz, a tábla hat sora kap jegyzetjelet (a cella szövege változatlan): Jób 16:18 és Jób 31:38 („TSK-ajánlás az 1Móz 4:11 helyről, 4, 2 szavazat”) → 3.1; Ján 19:2 („…a csoportosan kizárt 9 vers közül az első”) → 3.5; Mt 7:16 („…1 vers közül az első”) → 3.6; 1Krón 7:22 („…25 vers közül az első”) → 3.8; 1Kir 8:31 („…15 vers közül az első”) → 3.9. A jegyzetlista új sorai:
- „3.1 Forrás: TSK-ajánlás (1Móz 4:11); szerkesztői döntés.”
- „3.5 Forrás: csoportos kizárás, 9 vers; szerkesztői döntés.”
- „3.6 Forrás: csoportos kizárás, 1 vers; szerkesztői döntés.”
- „3.8 Forrás: csoportos kizárás, 25 vers; szerkesztői döntés.”
- „3.9 Forrás: csoportos kizárás, 15 vers; szerkesztői döntés.”
- (átszámozva, szöveg változatlan: 3.1 → 3.2, 3.2 → 3.3, 3.3 → 3.4, 3.4 → 3.7, 3.5 → 3.10, 3.6 → 3.11)

6\. szakasz, Minősítés: a Jób 16:18 és a Jób 31:38 sora jegyzetjelet kap (6.1); új sor: „6.1 Forrás: TSK-ajánlás (1Móz 4:11); szerkesztői döntés.” Mellette a Kolofon két dátuma és a láthatatlan hash-sorok (K14 (1)).

Az (a) mellett szól, hogy a jegyzet az olvasónak új adatot nem ad, a lap nem változik, és a CI szerkesztői nézés nélkül zöldül; a (b) mellett, hogy a döntés nyoma a lapon jegyzetként is látszana. Ha az (a)-t választod, az integrátor döntése elég (technikai: a lap nem változik); a (b) lapváltozás, a szerkesztő nézi (C5). Hamis lapjavítás-sor egyik úton sem készül.

Addig a main `feladatok-frissites` futása piros marad (a #1104 utáni futás is). A gazda a (2) válaszáig a CI-javítást nem kezdi, a mintaív válaszáig sablonsort nem ír.

**Válasz a (2)-re** (az integrátor, local_9045ea14, 2026-12-08; technikai, DT920): az (a) út (DT-F280a); a kérdés száma F241-K23 (a K22 az elődé). Az (1) a szerkesztő elé megy; addig sablonsor nem készül.
