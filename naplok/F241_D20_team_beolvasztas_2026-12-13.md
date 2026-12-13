# F241-D20 csapat-ág beolvasztása a Thayer–BDB-ág után — 2026-12-13

Mért lelet: az egyesített ágon 16 okból 9 kész (0), 7 nyitott; BDB-ZAROJEL 598 → 24, a három Thayer-ok (IDEZOJEL, NEVALAK, ZAROJEL-SZETES) a normalizálóval 0, `szotari_jel` 72 → 0; a kiadott lapokon 7 tartalmi változás (TEREMT-001 1, HAMART-001 5, ISTENTISZT-001 1), új hibafajta-kapu találat 0.

Ág: `claude/f241-d20-team-merge-c414d6`, a Thayer–BDB fejére (`63787c4fd`) beolvasztva a csapat-ág (`origin/claude/f241-d20-team`, `e03abf6e9`) és a csapat CI-ága (`claude/f241-d20-team-ci`, `a6f32a838`, a VPS-ről). Gazda: helyi session (Opus 5.5). Az ütközések feloldása a merge-commit üzenetében.

## Okonként, az egyesített fán (`folt_kapu.py --futtat --minden`: mind RENDBEN)

| ok | előtte → utána | állapot | megjegyzés |
|---|---|---|---|
| BDB-KONYVFELOLDAS | 640 → 8 | nyitott | 279 kivétel (Thayer–BDB, DT-F241ah, DT-F241ai) |
| THAYER-FORRAS-OCR | 323 → 133 | nyitott | |
| THAYER-NEVALAK-ANGOL | 678 → 0 | kész | a normalizálóval (K39) |
| THAYER-ZAROJEL-SZETES | 179 → 0 | kész | a normalizálóval (K42) |
| THAYER-SZORA | 19 → 0 | kész | |
| THAYER-IDEZOJEL-ANGOL | 780 → 0 | kész | a normalizálóval (K46) |
| BDB-ROVIDITES-NYERS | 1 → 0 | kész | |
| BDB-ZAROJEL | 598 → 24 | nyitott | 497 kivétel; a csapat K47-utalásjel-szűkítése után elavult 36 kivétel törölve; a 24 találat név szerint a számláló kimenetében |
| SECE-HEBER-BETUCSERE | 338 → 0 | nyitott | 226 nem eldönthető, név szerint (DT-F241tma) |
| KAROLI-SZOTARI-ALAK | 7 → 0 | nyitott | a mérce a teljes Károli-lexikon (2847; DT-F241tmm, N-F241tma) |
| pontcim | – → 693 | nyitott | jelölt, nem hibaszám; 190 nyitott |
| sece_homonim | – → 82 | nyitott | 13 nyitott |
| SECE-HOMONIM-G1311-H2254 | 1 → 0 | kész | |
| SECE-HOMONIM-ALSOR | 4 → 0 | kész | |
| szotari_jel | 72 → 0 | kész | a csapat 2 maradéka (G0647 sz4, G3857 sz2) a Thayer–BDB két B78-sora; a brief 2-t várt, a mért 0 |
| gondolatjel_nem_jelentes | 12 → 0 | kész | |

Tesztek: `teszt_hibaok_szamlalo` 35, `teszt_folt_szamlalo` 30, `teszt_thayer_normalizalo` 11, `teszt_sece_javitas` 17, `teszt_folt_kapu` 18, `teszt_hibrid_szotari_alak` 11 OK; `teszt_szotari_gerinc` EXIT 0.

## C5-lista: a kiadott lapok változása a main-hez képest

Módszer: `lapgen_gyors_proba.py` a main kódjával (`07d90813a`) és az integrációs fejjel (`5412b362a`), helyben, a gépsorban; soronkénti, majd szónkénti összevetés. A generált blokkfejlécek forráslistája és hash-e nem tartalom (TEREMT 15, HAMART 18, ISTENTISZT 18 ilyen sor). A hibafajta-kapuk mindkét oldalon 2/4/4 (régi találatok, új nincs).

- **TEREMT-001** (G0012, a szócikk nyelvi bevezetője): „Euripides” → „Euripidész” (Thayer-normalizáló, K39).
- **HAMART-001** (G5351, nyelvi bevezető): „szóra;” → „fordítására használja;” (K41); „'elpusztult'” → „„elpusztult””, „'tönkretenni'” → „„tönkretenni”” (K46).
- **HAMART-001** H7843 Hoph'al, a rendben és az összegzésben: „elrontott, tönkretett, forrásról” → „elrontott, tönkretett” (K47, DT-F241tmg).
- **HAMART-001** 4.10 „erőszak”: az „erőszakosság” és az „erőszakossággal” sorrendje cserélődik (B55).
- **HAMART-001** 4.11: a kulcsszó-mondat két száma (1951 → 1952, 2543 → 2548); hamis párhuzam 2066 → 2067 (új: 5Móz 31:4 „földjökkel”, B55; az 5Móz-sor 163 → 164 vers).
- **ISTENTISZT-001** (2. jelentéspont): „שֵׁם נִקְרָא (sém nikrá)” → „נִקְרָא שֵׁם (nikrá sém)” (Thayer fordított héber szórend, K40).

C5: a szerkesztőé. A TEREMT-001 és az ISTENTISZT-001 kiadott lapja szerkezetileg régebbi (`naplok/F241_D20_team_2026-12-12.md` „C5-lista”); ez a lista az azonos kóddal generált régi és új lapot veti össze.

## Független ellenőr (opus, `fa9b2873a..9b3b5ad30`): ELTÉRÉS: 7 tétel — javítókör

1. E26: a csapat `DT-F241tm<szám>` alakú helyőrzői (1–12) érvénytelenek → `DT-F241tma–tml`, minden hivatkozással (42 fájl). Javítva.
2. E43: `motivumok/TEREMT-002.md` — a NAPLO-blokk Kivonat-résen kívülre mozgatása (`f1c671c69`) visszhang-sor nélkül érinti a rést → a main állapota vissza; a mozgatás a rés gazdájánál, a visszhang-sorok után mehet (nyitott). Javítva (visszaállítással).
3. E9: 11 angol BDB-sor a `pontcim` sávjegyzeteiben → idézetsor (`> EN …`). Javítva.
4. KAROLI: a szerkesztő döntése (2026-12-13: „Igen, a teljes lexikon”) a döntésfájlba (DT-F241tmm), a számláló bővítése nyitott tétel (N-F241tma). Javítva.
5. KAROLI proveniencia `scope= | forras= | ts=` alakban. Javítva.
6. SEMA 2.96 belső hivatkozása (2.93 → 2.95) és a csapatjelentés SEMA-számai. Javítva.
7. A csapatjelentés C5-sora: a G0012 a TEREMT-001-en. Javítva.

A CI-ellenőrzés (`eszkozok/ellenorzes/futtat.py`, PR-mód) a javítókör után a csapat-oldalon tiszta. Marad, a Thayer–BDB-oldalról, a Thayer–BDB PR-jában rendezendő: E26 (a `DT-F241y` és az `N-F241a` a main-en már áll), E32 (`DT-F241ah` string-literálban, `eszkozok/bdb_jelolt/forras_javit.py`), és a `thayer_jelolt/teszt_bont.py` `test_ellenoriz` (elavult `adat/thayer_szakaszok.tsv`); jelezve a Thayer–BDB utódjának.

## Nyitott

- A TEREMT-002 NAPLO-blokkjának mozgatása (lásd 2.).
- N-F241tma (KAROLI-számláló a teljes lexikonra).
- A BDB-ZAROJEL 24 maradéka: sem kivétel, sem utalásjel; besorolatlan.
- A B19-mérce (referencia-tábla) frissítése: külön kis PR a generátor-PR után (D24).
