# F241 KI23.9 — átadó a következő gazdának (2026-12-23, 15:10; claude-opus-5-6)

**Állapot:** a BDB javítórétege az adatban van, az első végső beírás kész (`5138a4a60`, `4a140624f`), a két generált tábla utána újraépült (`5fda403e8`). Egy javító beírás van hátra: a próbamásolaton készül, a VALÓDI táblák a kapitány merge-jelzéséig nem írhatók. PR nincs.

## Hol mi van
- Ág `claude/f241-ki23-9-bdb`, munkafa `~/wt-f241-ki23-9-bdb` (VPS). Célág: `claude/f241-egyadat-gyujto` (friss feje a jelzéskor `eefb2e1ae`; a beírás után ezt kell behozni, a maint nem).
- Próbamásolat: `~/wt-ki23-9-proba` (leválasztott, `49b52832d` + a lista). A kapu eszköze: `~/wt-ki23-9-atemelt` (#1456, `b512d53b1`). Mindkettő a miénk, a végén törlendő.
- Kapitány: `local_98f69cea-6ca5-4c7f-bc80-f1c8fb3cd215`. A VPS-ről a SendMessage nem ér át: a KÉRDÉS/ÁLLAPOT/KÉSZ a záró üzenet elején álljon.
- Kapitányi iratok: `~/.pardes/briefek/`: `KI23_9_brief.md`, `EJSZAKAI_KOZOS.md` (4., 11., 14–16.), `ATEMELT_1456_jelentes.md`, `_2.md`, `_3.md`, `ATEMELT_1456_bukok_2.tsv`, `_3.tsv`.
- A javító beírás megbízása: `javito_brief.md` (ugyanitt), a későbbi kapitányi pontokkal együtt lent.

## Döntések (forrás: a szerkesztő, a kapitányon át)
1. 2026-12-23 „igen”: a már élő BDB-javítás marad, ha a csoportja mintája legalább 98%-ban jó. Marad: szórend, kötőjel, mém–pé, átírás, egyéb, csak mássalhangzós egyezés, valódi igehelycsere. Nyers, név szerint nyitva: a rés–dálet-, B78- és hivatkozáscsere, amelyet sem a Sefaria az adott helyen, sem az idézett vers nem igazol; az ellentmondó hely, ahol a vers nem az új alakot igazolja; a vak minták rontott sorai (31 + 4).
2. 2026-12-23 „mehet” (D79): a „[…]” jelek visszakerülnek, két kivétellel: ahol a Sefaria ugyanott folyamatos szöveget mutat, és a 4 ismert hamis jel (H2498, H7139, H5471, H5953); a magyar jel ott is kikerül. Más helyen a jel marad (a gazda korábbi 9 külön kivétele csak Sefaria-idézettel áll).
3. Kapitányi: javítás csak szó szerinti Sefaria- vagy versidézettel; a létező célvers önmagában nem igazolás; harmadik alak csak két tanúval (Sefaria ugyanott + idézett vers); csak törlő csere (szám, könyvnév, szó kiesik) igazolással sem mehet át, nyers marad.
4. Beírási rend: egy lista → próbamásolat → listán kívüli változás 0, szabályok és tesztek nem rosszabbak → valódi tábla azonos sha256-tal.
5. Egy Opus-kör (`fuggetlen-ellenor`, `model: opus`), újraellenőrzés nélkül; a javítást teszt igazolja. Ha hibás adat juthat be, és teszt nem igazolja: a kapitány dönt.
6. A 21 nem `irhato` fájl engedélyezve; további fájl előtt kérdezni kell.
7. A 12 álefes kötés kötőjellel áll (a gazda döntése az 1. pont alapján, a kapitánynak jelezve).

## Mi megy a listába (a futó alágens dolga, `listak/vegso_valtozasok_2.tsv`)
A 277 újraítélt helyből megfordult 21 (`atolvasas.tsv`, `/n` azonosító); harmadik alakok két tanúval; H5307 sz4; a nem létező versre mutató 13 hivatkozás; angol–magyar pár egyezése; a kapu 414 bukó sora (`bukok_3`); jelhelyek (H3594 a „Persian”, H1992 a „(one form)” után); H2450 → 5Móz 16:19 („judges”/„bírák”); a tiltólista bővítése; kieg_*.tsv naplósorok a minőségőrnek. Cél a próbamásolaton: 0 bukó sor, 0 tiltólistás találat.
A gazda hibája, hogy ne ismétlődjön: a rövid alak („Isa”) helyét pozícióval kell megadni, nem szövegkereséssel (`archivum/bdb_egyreteg/valodi_hely.py`).

## Mért számok
- Az első beírás: angol 2045/2045, magyar 567/567, listán kívüli 0. Napló akkor: 50 918 élő csere.
- A versjelentés 162 054 sora megvan; új oszlop `szakasz_sorszam`. A 23 „másik szócikk” példahelyből 23 új a jó (H7235 16, H5945 5, H5204 1, H1167 1).
- Gyakoriságszám az olvasóban: 738-ból 699 a nyers helyén, 39 máshol, mind jó szón.
- Sefaria-szórend a TAHOT ellen: 88 / 21 038 = 0,42% ellentétes.
- Vak minták: `dontes_elokeszites.md`, `vak/`; utólagos 150-ből 4 rontott (B78 3, rés–dálet 1); jelek: szócikk nélküli 50-ből 2 hamis, nem illeszthető 50-ből 3 hamis és 2 nem dönthető.
- Átolvasás: 1202 csere, 1237 hely (`atolvasas.tsv`).
- BDB-KONYVFELOLDAS 201 → 296 az első beírás után; a javító beírás után újramérendő. HEBER-SORREND-MAGYAR-ATRENDEZ 0 → 6, tételes ítélet kell.

## A 15 lelet
Lezárt: 1, 2, 3, 4, 6, 11, 12, 13, 14 (a lekérdezés), 15; 5: a tesztek lent; 7: a KI23.7-é; 8: a rafés helyek név szerint nyitva; 9: nem írható fájl, név szerint a PR-be (`lexikon_hivatkozasok.tsv` `szoveg_en`, a szakasztábla nélküli 9 Strong); 10: rögzített minták a naplóból, a CI-bekötés másik ágé. A végleges táblázat a `leletek.md`-be kerül (ma az induló állapotot mutatja).

## Tesztek az első beírás után
Zöld: egyreteg, hu_illeszt, rovidites, szotari_gerinc (a H0127 várt alakja igazítva), ellenoriz_13, hibaok, gyokerok, angol_javitott, ki16 teszt_adat, forditas_kapuk, f270_b; `ellenoriz.py` 0. Régi bukás (a gyűjtőágon is): szakasz_bemenet f128f; bdb_vers_jelentes 2; general_ellenorzo; f212_cs3; lektor_kerdesek.
Más feladat (tiltott mappa): `teszt_illesztes` 5; `teszt_tervor` (strong-index, `sqlite_epit.py`); `teszt_folt_kapu` 1 és `folt_kapu.py` 3 HIBA (CI-lépés, a gyűjtő-PR előtt kell); `teszt_adatmero`; `teszt_beolvaszto` z3. Nyitott kérdés: `teszt_beolvaszto` q1, q2 („regi 0-szer áll a cellában”): az okát az alágens nézi.
Törölt tesztek (50 eset) és csendes nullák: `naplok/F241_KI23_9_torolt_tesztek.md` (6 átkerült, 12 tárgytalan, 20 pótolva, 12 nyitott; a nyitottak a végső szövegen zárandók).
Nem futott: lapot generáló tesztek, adatbázisos olvasótesztek.

## Hátra, sorrendben
1. Az alágens próbajelentése; hibás tételek rendezése. 2. A kapitány merge-jelzése (#1456) → valódi beírás, hash-egyezés. 3. `git merge origin/claude/f241-egyadat-gyujto`. 4. `hu_illeszt.py --ts`, `bdb_vers_jelentes.py --ts`, SEMA 2.31 számai, hibaokok számai. 5. Tesztek, `ellenoriz.py`. 6. Négy szám: `teszt_azonossag.py --negy-szam bdb_pr` egyben 30 perc alatt sem futott le, üres kimenettel: részekre bontva, vagy leírni, mi mérhető. 7. Minőségőr (`minta --lanc bdb_pr`, vak ítélet más ítélővel; az M5 a #1456-tal). 8. Lenyomat: `beolvaszt.py lenyomat <napló>` → `atemelt_naplok.tsv`. 9. Opus-kör; külön kérdései: a törölt tesztek lefedettsége; nincs-e csendes nulla a megszűnt tábla miatt; a „S a nyerset írja, a vers dönt” helyek. 10. Próbafésülés commit nélkül: gyűjtőág + #1456 + ág. 11. `naplok/F241_KI23_9_jelentes.md` (első sora a mért lelet), `leletek.md`, draft PR a gyűjtőágra („[ELLENŐRZŐ]” előtaggal, az első sor Mérce · Állapot · Következő · Akadály), benne a tiltott mappák listája; KÉSZ.

## A KI23.5-nek átadandó mellékleletek
H0413 „1Sám 15:22” (Jób 15:22); H5704 „Ez 19:14” (Ezsd 9:14); me-257, 339, 386 szomszédos hivatkozásai; H7122 „53” (5 + „3”); H1320 „RS_k” elveszett „k”; H2015 sz6 „יֲמֹרָה”; a harmadik alakok két tanú nélkül (`nyitott_cserek.tsv`).

## Gyors kapu az `acd74edf2` fejen: 4 bukott lépés, ezért az ág NINCS feltöltve
Napló: `gyors_kapu_acd74edf2.log` (ugyanitt; kb. 15 perc, háttérben futtatandó).
1. **E2–E39:** E5: a SEMA 2.30 és 2.31 átírt címsorához „TÖRLÉS-SZÁNDÉKOS:” jelölés kell; E16: a PR címe „[ELLENŐRZŐ]” előtaggal; E27: 11 mutató a megszűnt fájlokra (`NYITOTT_FELADATOK.md:155`, F12, F128, F129, F133, F197, F202 … briefek `olvas` mezője). Az utóbbi fájlok nincsenek az `irhato` körben: kapitányi engedély kell.
2. **F218 mérce hash-őr:** a mérce bemenete (B17, `adat/bdb_forras_javitas.tsv`) hiányzik; a mérce mérőfájl, kapitányi döntés kell, ki igazítja.
3. **teszt_tervor:** a strong-index külön feladat. 4. **teszt_folt_kapu:** a törölt tábla, külön kis feladat.
A `cd18f0280` commit az alágensé: szerinte a szigorított kapu a próbamásolaton zöld; a zárójelentése még nem érkezett meg.
