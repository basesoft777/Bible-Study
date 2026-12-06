# F241 Z16 — átadó a 8. gazdától (2026-12-05, a lapok után; megállás az integrátor átolvasásáig)

**Állapot:** az integrátori átolvasás (1) része kész és pusholva (02690a7c), a #75 átmeneti alakja (9ea04919) is; a lapgen-tesztsor ezen a fejen **584 / 0 bukás**; végső generálás + visszaesés-kapu (a main 4e8cece0 alaplapjaihoz) + számlálók mindhárom lapon RENDBEN; a lapok a `~/jegyzetek/218c/lapok/`-ban (`FORRAS.txt`: 9ea04919). Részletek, leletek: `naplok/F241_Z16_jelentes.md` 6c és 7. pont (7–8.).

Ág: `claude/f241-z16-teremt001-javitokor`. Modell: claude-opus-5-5 (kért: Opus). Gép: VPS. Irányadó: ez az átadó, a jelentés 6c, a 7. átadó „Munkamód” és 8. pontja, a döntésfájl „a 8. gazdának” szakasza (md5 ed30b62b…).

## Leválasztás
A (2) csomag (a HAMART-001 két nagy táblájának okonkénti csoportosítása, a TSK-szavazatok döntése mind a három lapon, a #75 végleges alakja) **nem kezdődött el** — a döntésfájl leválasztási szabálya szerint a Z16 PR az (1)-gyel megy, a (2) a következő PR. Előkészítés a (2)-höz (a jelentés 6c):
- Kódtérkép: a betűjeles jegyzetet a `munkaszo.tabla_jegyzetek` teszi a kész lapra (`fo.py:139`), mondatonként (≥ 8 szó, ≥ 3 cella egy oszlopban); a `md/kizart._tabla` és a `md/kereszthiv._minosites` sima táblát ír. A 3. szakasz `TablaSor.ok` `None`, ha az indoklás maga mondja ki az okot (`ok_ismetles`): a csoportosításhoz az `Ok.cimke` megőrzése kell (`bemenet/vizsgalt.vizsgalt_sorok`, `szamitas/kizart.szamit`). Csoportfej a táblán kívül: minden altáblának saját fejléc + elválasztó sor kell (különben a `tabla_ismetlesek`/`tabla_jegyzetek` nem ismeri fel).
- TSK: a szavazat-szöveg kulcsai: `s6.hatokor`, `s6.utalas.tsk`, `s6.min.bevezeto`, `s6.min.parok.nincs`, `s6.min.par.tsk`, `s6.miert.tsk.alacsony`, `s6.miert.szavazat`, `s6.miert.tartomany`. A 15 alatti sorok okát az adat adja: `archivum/HAMART-001/Bun_kovetkezmenyeinek_gyuruzese_kereszthivatkozas_naplo.md` 3/d és 4/b (a nyolc fő igehely mind a 141 TSK-sora, küszöb nélkül, a Q2 szerint); a sor-modellben a `Miert.karoli_is` is megvan.
- 56 cella „Strong-szám a szó helyett” a HAMART-001 3. szakaszában (`alakosztaly._B_STRONGOK`): a táblaátírásba illik (a 7. pont 8.).

## Nyitott kérdések az integrátornál (a záró üzenetben is)
1. **#75 átmeneti alakja (a jelentés 7. pont 7.):** a döntés betűje (a TEREMT-001-en marad) GK-05 miatt motívumlistával nem valósítható meg, a „minden sorra igaz” tartalmi ítélet. Megvalósítva az (a) út: a mondat csak akkor áll a táblák fölött, ha minden sor vele zárul → egyik lapon sem áll fölötte. Alternatívák: (b) adatjegy a motívumhoz, (c) `GK05_KIVETEL`. A SendMessage a kérdéssel elment, kézbesítése nem visszaigazolt.
2. 56 cella (fent).

## Hátra (az integrátor jelzése után)
1. Az integrátor a lapon átolvassa a javított mondatokat (`naplok/F241_Z16_mondatok.md`, a `dontes=var` sorok; új kulcsok: `s5.osszesites.esetek.tovabba/.csak/.fuggoben_szamozas`, `s9.osz.bevezeto.egy(.egyverses)`, `s9.osz.meres.*`, `s9.osz.forditas.*`, `s9.usz.bevezeto.egy(.elter)`, `s9.tanu.bevezeto.kozepkori`). Ha a #75-re (b)/(c) jön: kis commit + újragenerálás.
2. A 7. átadó 8. pontja (push_elott 4 bukott lépése: E26 helyőrző-alak átnevezése minden hivatkozással, `test_szabalyok.py`, F232 olvasó-tesztek; az E46-ot a 02690a7c-ben újragenerált TERKEP rendezi, ellenőrizendő), `push_elott.py` 0 HIBA, PR (első sor: Mérce · Állapot · Következő · Akadály), `/code-review high`, független ellenőr, „Zárás” — **csak az integrátor jelzésére**.
3. Utána a (2) külön PR-ként.

## Munkamód (a 7. átadó szerint, kiegészítve)
- Alaplapok: a main 4e8cece0 lapjai a 7. gazda scratchpadjában voltak, én onnan másoltam; ha elvesztek, `git worktree add --detach <scratch>/alap 4e8cece0` + gen.sh.
- A gépsorban egy másik session `push_elott.py`-ja ~1 óráig tartott; a generálás ~25 perc várakozás után indult.

Mérőmintát nem nyitottam meg; a javító nem méri a saját munkáját.
