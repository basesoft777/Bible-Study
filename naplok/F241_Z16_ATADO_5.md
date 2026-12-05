# F241 Z16 — átadó az 5. gazdától (2026-12-05, kontextus-csere a 300 ezres cserehatárnál)

**Állapot:** az integrátor két döntése végrehajtva (DT-F241z16d ἄβυσσος; DT-F241z16e tábla-oszlop ismétlés, a kapu BUKÁS), az O66 Thayer-visszaesése javítva, a régi/új összevetés kész; a három lap generálódik, a visszaesés-kapu mindhárom lapon RENDBEN az alaplapokhoz (main 4592d666). `TERKEP.md` újragenerálva. **Hátra:** a `/code-review` 7 lelete, a teljes tesztsor eredménye, push_elott, PR, független ellenőr, a jelentés zárása.

**Integrátor (2026-12-05-i csere óta):** local_7fb5af7e-61f6-40b3-a646-b924d36f69a1 (az előd local_1e4722bc); a döntésfájl csak a 3. sorában (az azonosító) változott, md5 0085fe3f…, a döntések érvényesek. A kérdés továbbra is a kör záró üzenetének első mondatában, teljes szöveg az ágon.

Ág: `claude/f241-z16-teremt001-javitokor` (pusholva). Modell: claude-opus-5-5. Gép: VPS. Az irányadó: ez az átadó és a `naplok/F241_Z16_jelentes.md` (vázlat: 1–5. és 7. pont kész, a „Code-review” leletei felsorolva, a „Független ellenőrzés” és a „Zárás” helyőrző).

## Munkamód (a scratchpad elvész)
- Generálás: `gen.sh <fa> <kimenet> <ID…>` = soronként `PARDES_DB=/home/biblialex/pardes/pardes.db ~/py311/bin/python eszkozok/general.py --cel lexikon2 --id <ID> --kimenet <mappa>`; a gépsorban: `python3 eszkozok/gepsor.py futtat -- <gen.sh> …`. Az alaplapok: `git worktree add --detach <scratch>/alap 4592d666`, majd ugyanígy (az enyém `/tmp/claude-1001/…/scratchpad/alap` worktree-ként áll: `git worktree remove --force` vele).
- Visszaesés-kapu: `~/py311/bin/python eszkozok/visszaeses_kapu.py <ID> --uj <új lap> --regi <alaplap>` (a main `lexikon/`-ja a régi generátoré, ahhoz nem mérünk).
- Régi/új kiemelés- és sorrend-összevetés: a jelentés 3. pontja (`<mark … title>` darabszám címenként; a 3. szakasz táblasorainak igehelye).
- Mondatlista: `python3 naplok/F241_Z16_csere.py --ir` (bemenet: `naplok/F241_Z16_cserek.txt`), utána `python3 naplok/F241_Z16_mondatok_md.py`.

## A munkám (commit f1c1e5a9 + ez)
- (a) `adat/elutasitasi_okok.tsv` 3 TEREMT-001 sor (a 102. és 99. sorrendű azonos szövegű) + névtábla 2 `ok_leiras_cella` + `cserek.txt` 2 O21-sora (`naplok/F241_Z16_abyssos.py`).
- (b) 2. tábla: `e2.jelentes.nincs_hozzarendeles` és `e2.ubs.nincs_hozzarendeles` → „—”, új `e2.ures_jel` (a tábla alatt, ha van ilyen cella: `md/elofordulas._ures_jeles`). Többi tábla: `munkaszo.tabla_jegyzetek` (a `fo.py` minden nézet kész sorain): cellában „(a)”, alatta „(a) <mondat>”; közös mondatbontás `munkaszo.mondat_reszek` (rövidítés és kisbetűs folytatás nem határ); a kapu BUKÁS; elfogadási lista `konfig.TABLA_ISMETLES_ELFOGADOTT` (üres). Esetek a javítás előtt: 7 / 69 / 23; jegyzetek: 6 / 68 / 22.
- O66 Thayer: `Kornyezet.versek(szotar)` (BDB: héber kereső, Thayer: Károli); a `motivum_versek` listába gyűjtve (generátor jön be).
- Döntésfájl: `dontesek/uj/f241-z16-teremt001-javitokor.md` — DT-F241z16c kiegészítve (a szerkesztő „Igen, mindhárommal”, a DT398 szűkítve, N-F146a maradéka nyitott), új DT-F241z16d, DT-F241z16e.
- Tesztek: `teszt_munkaszo` (17 OK, a BUKÁS-ra igazítva + 7 új), `teszt_kartya` (+1: Thayer/BDB kereső; a `HorgonnyalIllesztett` csonkja `versek`-et kapott).

## Hátra (sorrendben)
1. **A `/code-review high` 7 lelete** (a jelentés „Code-review” szakasza): javítás vagy egy sor indok; utána a ReportFindings-állapot nem kell (új session). Az 1. és 7. lelet a BUKÁS-kapu miatt más motívumon generálási hibát okozhat: ezeket javítsd. A 2.-nál a legegyszerűbb: a „—” jegyzet csak a `nincs_hozzarendeles` celláira mutasson (pl. a jel.nincs más jelet kap a 2. táblában), vagy a mondat nevezze meg az oszlopot — ez lapszöveg: új mondat `dontes=var`.
2. A teljes lapgen-tesztsor (`PARDES_DB=… ~/py311/bin/python eszkozok/lapgen/tesztek/futtat.py`, kb. 22 perc, maga áll sorba): az 5. gazda futása a csere előtt indult (eredménye a scratchpadben veszett). A régi szöveget váró tesztek igazítandók (`teszt_kesz_lap_*`, a 2. tábla „—”, a tábla alatti jegyzetek, a kizárt-tábla kanonikus sorrendje).
3. A lapok újragenerálása és a visszaesés-kapu a javítások után; a mondatlista újra.
4. `~/Bible-Study/.venv/bin/python eszkozok/push_elott.py` (a lapgen-tesztsort is futtatja), PR (első sor: Mérce · Állapot · Következő · Akadály), független ellenőr (`fuggetlen-ellenor`, a jelentés „Független ellenőrzés — 1. ellenőrzés” szakaszába szó szerint, külön commitban), a jelentés „Zárás”-a.
5. Záró üzenet: első mondata a PR száma és az integrátori kérdés (a jelentés 7. pontja: a tábla-oszlop ismétlés hatóköre 7+8 helyett 99; a HAMART-001 okai-tábla 31 és TSK-tábla 23 jegyzete maradhat-e).

Mérőmintát (a 11-25-i gépi listát, a Z15 nyers tábláját) ne nyiss meg. A 250-es kontextusjelzés miatt nem cserélünk; a csere 300-nál.
