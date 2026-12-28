# F241-KI23.26 — a Thayer kiesett szövege és számlálói (DT-F241dmb, DT-F241dmc, DT-F241dmi)

**Hibajavítás (ok):** 1; folt (kézi sor/kivétel): 16

**Mért lelet:** a nyers lexikonhoz képest 390 szakasz 452 helyén hiányzott szöveg; 12 szakasz 18 helye pótolva, 434 hely nyitott (N-F241uui).

*Modell: claude-opus-5-6. Alap: `f880649f8`, ág: `j2-thayer`. Proveniencia: `scope=adat/thayer_szakaszok.tsv, 17 220 sor × konkordancia/lexikonok_nyers/Thayer.lexicon | forras=python eszkozok/folt_szamlalo.py --ok THAYER-TSV-SZOVEGVESZTES, ill. THAYER-MODULCIMKE-SZOVEG | ts=2026-12-28`.*

- **Ok:** a nyers modulban a „<” helyenként nem címkét nyit; a szűrő a mögötte álló szöveget eldobta (16 hely). A szűrő (`thayer_jelolt/bont.py` `sima`) és a javítótábla generátora javítva; a G4404 és a G4406 címszóneve is pótolva.
- **Beírás:** 18 angol és 18 magyar csere, 6 `modell`-bővítés a közös beolvasztón, név szerinti engedéllyel; az egyetlen tanú a nyers lexikon. A kapu a pótláson túl semmit nem enged (`eszkozok/beolvaszto/README.md`).
- **Számláló:** a teljes szakaszt a lexikonnal veti össze: a KI23.4 előtt 15, a pótlás előtt 18, ma 0. A csere nyers oldala is számít (DT-F241dmt 1.): a hiány helyén álló „[…]”, „()”, „?” jelez; új találat a teljes adaton 0.
- **Nyitott:** a modul saját címkéiben álló 292 címszónév, 131 évszám és 11 igehely külön ok, `THAYER-MODULCIMKE-SZOVEG`.
- **Kivételek:** 13 névalak- és 2 idézőjel-hely név szerint a számlálóban, 1 sor (G4723) az OCR-ítélettáblában.
- **Nem független mérés:** a két új számláló mérőtábláját ugyanaz a végrehajtó írta.
- **G2671 `teljes`:** a magyar követi a javított angolt; a sor `elavult` marad (a szakaszonkénti fordítás váltotta fel, SEMA 2.14), a `forras_hash`-e a mai cellára (`767bf498…`) nem frissült: a beolvasztó `forras_hash`-t csak származtatott sorral ír.
- **Utómérés (2026-12-28, `f138cb4e5`):** `ketlap` 122 csere, 0 bukott, RENDBEN; `thayer_potlas` 42 csere, 0 bukott, RENDBEN; a `thayer` láncé e sor írásakor még futott, eredménye nincs.
- **G2671 naplója (DT-F241dmu 2.):** a `42917c865` napló nélküli cseréje a beolvasztón át pótolva (`ketlap-00130`): a cella a javítás előtti alakjából újra beírva, bájtra a mai szöveg; a korábbi naplósorok változatlanok.
