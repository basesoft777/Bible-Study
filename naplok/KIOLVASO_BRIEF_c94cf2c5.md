# A kiolvasó-session indítási adatai (241 P6a) — az integrátor local_c94cf2c5 előkészítése

start_session: initiation `user_asked` (csak a szerkesztő saját üzenetére), title „241 P6a: a szó eredetének közös kiolvasója (VPS)”, name `szoeredet-kiolvaso`, context `fresh`, preset `BibliaLex`, use_worktree true, branch_name `szoeredet-kiolvaso`, model `claude-sonnet-5-5`, effort `medium`.

## background
Biblialex motívumlexikon (magyar repó, basesoft777/Bible-Study); minden fájl, commit és válasz magyarul, a szerkesztőt tegezzük. A szerkesztő 2026-12-04-én döntött (DT-F241za, „Minden együtt / két gépes”): az ANTROP-001 (a generátor próbája, előről írva; görög motívum: πνεῦμα/ψυχή, egy ószövetségi hely, 1Móz 2:7) előtt elkészül a szó eredetének közös kiolvasója (Fable 1., 4–6. javaslat), majd rá építve a DT-F241w generátor-PR (külön session). A döntés, a Fable-válasz és a mérések a #1014 PR ágán vannak (`origin/claude/integrator-doku-edd44f`; ha a #1014 bent van, a main-en). Az integrátor a helyi gépen fut; a VPS-ről küldött SendMessage-et az app visszatartja.

## prompt
alap: DT-F241za (a szerkesztő, 2026-12-04, szó szerint: „Minden együtt / két gépes”), a tervtábla 241 P6a lépése.

1. Modell-ellenőrzés a `CLAUDE.md` szerint (kért: Sonnet, medium). Olvasd: `CLAUDE.md`, `CSAPDAK.md` „Két gép”, „Shell”, „TSV-olvasás”; a bemenetek (a #1014 ágáról `git show origin/claude/integrator-doku-edd44f:<út>`, vagy a main-ről, ha a #1014 bent van): `naplok/FABLE_VALASZ_NYELVI_HATTER_2026-12-04.md` (a teljes szakmai alap), `dontesek/uj/integrator-doku-edd44f.md` (DT-F241za), `dontesek/uj/busy-nightingale-b2ac85.md` (DT-F241v, DT-F241w, DT-F241z), `naplok/NYELVI_HATTER_ANTROP_HATAS_2026-12-04.md`, `naplok/BDB_GYOKFEJLEC_ELLENORZES_2026-12-04.md`, `naplok/GYOKKOTES_AR_MERES_2026-12-04.md`.
2. Brief: a `/befogad`-dal `F<nn>_SZOEREDET_KIOLVASO_BRIEF.md` (nehéz kör, független ellenőrrel), utána végrehajtás.
3. Feladat (a Fable 1., 4., 5., 6. javaslata): egy közös kiolvasó függvény a szó eredetére, determinisztikusan a `konkordancia/` tábláiból, és egy KÜLÖN alparancs az `eszkozok/lekerdez.py` mellett (a `scan` kimenete nem változik). Forrásonként külön sor, rangsor és alapértelmezett forrás nélkül: Strong-származtatás (egy lépés; „from” és „compare” szétválasztva, csak a „from” származtatás), BDB-gyökfejléc / OSHL-gyök és -család; görögül Strong, Thayer-fej, LSJ, a család szótári alak (lemma, ékezet nélkül) szerint, egyforrásúként jelölve. Címke: „közös gyök”, nem „egyezik”; a hallgatás kiírva („… nem negatív lelet”); családtagok versszámmal, versek nélkül, tulajdonnév jelölve, nem kiszűrve. A gyökcsalád NEM jelölt, nem megy a `jeloltek.tsv`-be (DT-F241z). Proveniencia-sor minden futásnál az `adat/auditok.tsv`-be. Tesztek: H2416, H5315, G4151, G5590, H8415, a mérésekben álló számokkal. A generátort (`eszkozok/lapgen/`) NEM írod (az a P6b).
4. Kapuk: `push_elott.py --reszleges` a venv Pythonjával, gépsoron; push lépéshatáronként; PR a main-re (első sor: Mérce · Állapot · Következő · Akadály); a végén `fuggetlen-ellenor`, jelentés a `naplok/F<nn>_jelentes.md`-be. Merge-et nem csinálsz.
5. Tartalmi kérdésnél állj meg: a kérdés a záró üzeneted ELSŐ mondata, a teljes szöveg az ágadon a `naplok/`-ban, pusholva. Technikai kérdést magad döntesz.

Kész: a PR zöld CI-vel, a független ellenőr jelentése az ágon, a záró üzeneted első mondata a lelet számmal és a PR-szám.
