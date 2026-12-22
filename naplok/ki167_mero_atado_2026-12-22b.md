# KI16.7-M — mérő-gazda átadó, 2. (2026-12-22, a Sonnet 5.5 gazda 1. cseréje; D45)

Szerep: mérő-gazda; kért modell claude-sonnet-5-5 (első lépés: modell-ellenőrzés). Címzett: a kiadás-kapitány, **local_e0ec1327-3526-477d-8b1c-6af763f3dffd**. Munkafa `D:\Claude\Bible-Study\f241-ki16-7-mero-9b0cdb`, ág `claude/f241-ki16-7-mero` (PR még NINCS, push még NINCS). Olvasd előbb: `naplok/ki167_mero_atado_2026-12-22.md` (1. átadó), a `naplok/F241_KI16_jelentes.md` „KI16.7-M” szakasza, a brief (`…\side-session-notes\local_6d5da992-e3c7-4d6f-9096-937cfdd20c81\KI16_7_mero_res_brief.md`). <!-- atado-tortenet -->

## Mi kész (commitolva helyben)
- Mérő (1. átadó): versszintű TAHOT-ellenőrzés, L11-kulcs; 42 teszt (`teszt_adat.py`), `teszt_generator.py` 53, `teszt_proza.py` 26. <!-- atado-tortenet -->
- E56 F3 mérőváltozásnál (kapitányi döntés: az (a) változat): `lap_hibaszam.py`: `mero_hash` (mérőfájlok + `MERO_BEMENETEK`: TAHOT_kivonat, Konyv_normalizalo_tabla), `--alap-ujramer` (írja `naplok/KI16_meres/lapmeres/alap_<alapfej7>_<mero7>.tsv` ÉS a gép írta `…_lista.tsv`-t; a kapu a kettőt veti össze), `--fej` csak HEAD. Opus 1–3. kész. `teszt_lap_hibaszam.py` T3MeroValt 10 teszt OK (a teljes fájl 105+ teszt, ~9 perc: háttérben futtasd).
- Opus 9–11. részben: jelentés 9 hely; `dontesek/uj/claude-f241-ki16-7-mero.md` (DT-F167M1); E56-leírás + SEMA 3.11 újragenerálva.

## Hátra (a kapitány 2026-12-22-i döntése: mind a 11 tétel javítandó EGY javítókörben, a PR megnyitása ELŐTT)
1. **Opus 4–8., számlálóhibák (`eszkozok/ki16_szamlalo/adat.py`), mindegyikhez teszt a valódi példával, kivétellistát NEM bővítesz:**
   - 4. L11 álpozitív: 12 `valodi_sorrend` kulcs üres `kivetel_vers`-szel (`adat.py:~284`, `epit_l11` `felvesz(kj…)`; a javított kulcsot a `tanu` nem ismeri): „ראש פתנים” (5Móz 32:33, Jób 20:16), „ימי הפורים” (Eszt 9:28) helyes sorrend, nem találat.
   - 5. BDB-VERSHIV: a `lexikon/ANTROP-001_TUDOMANYOS.md:745` Jób 41:13 találat (`adat.py --elonezet . --lap ANTROP-001`: 1); a szöveg a 41:21-ben áll (8 versnyi számozási eltérés, `_ELTERES_SZAMOZAS = 2`): nem hiba.
   - 6. BDB-VERSHIV: `65:11-15` és `65:11, 15` csak az első verset nézi (`_konyv_re`, `_refek`); a normalizálóban nem szereplő könyv (Sir, Bölcs, 1Makk; ANTROP-lap) versszámát az előző könyvhöz köti.
   - 7. L12: a היא helyes, de a TAHOT ketívje הוא (1Móz 2:12, 3:12): `_L12_CSERE` י/ו horgonnyal álpozitív; a rögzített listán álló alak (pl. עְבָאוֺת) hivatkozott, horgonyos futamban kétszer számolódik (`talalatok`).
   - 8. L11 álnegatív: csak a futam utáni első hivatkozást nézi (`_kovetkezo_ref`): „רעה מַעֲשֵׂה 1Móz 40:17; Préd 8:11” nem találat, a Préd 8:11 egyedül igen.
2. **Opus 9.:** `adat/hibaokok.tsv:44-46` és `adat/szamlalo_meresek.tsv:44-46` elavult tárolt szám (33/11/2): a végleges mérés után frissítsd (az `alap_*.tsv` összege: 38/14/3 az 5 sor növekményével; a 4–8. javítás után újra a mért szám); a `szamlalo_pontossag.py --futtat` egyezést kell mutasson.
3. **Mérés és a kapu:** a kapitány a mai main E56-mérését külön PR-ban végzi a VPS-en (az ő PR-ja írja `adat/lap_hibaszam.tsv`-t és egy új `lapmeres/` listát; utána `git merge origin/main`, és a javított mérővel újramérsz). Menet: (a) a 4–8. javítás commitja, mérő változatlan innentől; (b) main beolvasztása; (c) a VPS-lapgen egyszerre egy: `~/ki16_lapmeres.sh <név> <ág>` (előtte push, lásd lent) VAGY helyben `python eszkozok/gepsor.py futtat --kizarolagos --leiras … -- python eszkozok/general.py --cel lexikon2 --id <ID> --kimenet D:/Claude/scratch-ki16-7-mero/head_elonezet/lap` a négy lapra (HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001), a `FEJ` fájl a HEAD hash-e; (d) `python eszkozok/lap_hibaszam.py --meres --elonezet-gyoker <mappa> --fej HEAD`; (e) az alap lapjai (D:/Claude/scratch-ki16, 1f615d2, sha egyezik az alap táblájával; ha az alap tábla-fej a kapitány PR-ja után változik, az ÚJ alap lapjai kellenek, a kapitány adja) → `python eszkozok/lap_hibaszam.py --alap-ujramer --alap-elonezet-gyoker <alap lapjai> --alap origin/main --fej HEAD` (a mérő fájljai commitolva kell legyenek); (f) commit; `lap_hibaszam.py --kapu --alap origin/main --elonezet-gyoker <mappa>` ZÖLD kell.
4. **Kapu, push, PR:** `python eszkozok/push_elott.py --reszleges` (köztes) majd a végső fejen a teljes (≈10 perc futás + gépsor-várakozás; a gépsorban a VPS-lapgent és a #1349 push_elott-je is áll). A kapitány a CI-vel együtt elfogadja a teljes kapu helyett a részlegest, ha csak naplómozgatás/main-merge változott a teljes zöld óta. Utána push, PR (cím tétel-azonosítóval), `ccd_pr get_status`/`bind_pr`, KÉSZ a kapitánynak a PR-számmal; a KÉSZ első sora: „Hibajavítás (ok): N; folt (kézi sor/kivétel): M” (N = a számlálókban általános szabállyal javított ok: BDB-VERSHIV, L12, L11 = 3, plusz a kapu F3-szabálya; M = a rögzített listában maradt 6 L12-alak + 1 BDB-mondat, kézi sor 0, kivételsor 0; ellenőrizd).
5. **A második Opus-kör:** a `/elteres` szerint legfeljebb 1 újraellenőrzés a javítókör után (`fuggetlen-ellenor`, model opus, a base..head diffre, helyi, a push előtt indítható).

## Buktatók (az átadóból hiányzott, utólag pótolva — K56)
- A munkafa CRLF-es (autocrlf): szkriptes foltozáskor `open(p, encoding='utf-8')` (univerzális újsor) és `newline=''` írás; a `git grep`/`grep -c $'\r'` megtévesztő.
- Windows-python nem érti a `/d/…` utat stdin-szkriptben; használj `D:/…`-t. Heber-szöveges kódot fájlból futtass.
- `naplok/KI16_meres/` alá (a lapmeres/ és a vizsgálólista kivételével) tett fájl MÉRŐFÁJL (`mero_e`): megváltoztatja a mérő hash-ét és az E56 F1-et. Az ellenőr-TSV-k ezért a `naplok/ki167_mero_ellenor/`-ben vannak.
- Az F3-ra nincs kivételtábla (csak F4-re); ezért kellett a gépi újramérés.
- A `push_elott.py --lepes E2-E39` az E28 „commitolt ≠ újragenerált nézet” jelzést is kiír (JELENTES, nem hiba).
- Más session jegyét nem bántod; a sajátodat `python eszkozok/gepsor.py leszed` (a futó háttérfeladat előtte állítandó le).

## K56-mérés (ez a gazda; becslés, nem gépi mérés)
- Az első érdemi lépésig (a HEAD-előnézet generálásának elindításáig) elhasznált kontextus ≈ 45 ezer token (becslés).
- SendMessage-kérdés: 1 (az F3-kérdés; a kapitány döntött).
- Az átadóból hiányzó, utólag pótolt tények: (1) a HEAD-előnézet generálásának parancsa és a `FEJ` fájl szerepe; (2) hogy az F3-ra nincs kivétel; (3) hogy a `naplok/KI16_meres/` alatti minden fájl mérőfájl; (4) a CRLF/`/d/`-út buktató; (5) hogy az `alap_*.tsv` mellé gép írta találatlista kell (Opus 1.).
