# F284 — kérdés az integrátornak

## F241-K28 (`var`, 2026-12-09) — G7: a Kolofon-megjelölések címkéi nincsenek a mintaívben

**F241-K28: a G7 (mintaív 5.1) a mintaív szövege szerint nem valósítható meg új lapszöveg nélkül; kérem a címkék jóváhagyását, és hogy az F284 a G7 nélkül záruljon (a G7 az F285-be megy).**

`scope=TEREMT-001, HAMART-001, ISTENTISZT-001 Kolofonja (TUDOMANYOS) és az adat/licencek.tsv kotelezo_megjeloles mezője, a konfig.KOLOFON_MEGJELOLES kulcsai | forras=a gyors próba ~/.pardes/f284/alap (f430c2bc) és a licencleltár mondatokra bontva, a bemenet/alap.py határa szerint (a tervező szkriptje) | ts=2026-12-09`

### A helyzet (mérve)

A mintaív 5.1 szabálya: „adatkészletenként egy sor, a forrás nevével (a Kolofon forrástáblájának neve), az adatkészlet megjelölései összevonva”. A három példa címkéje viszont ennek ellentmond:

- „lxx-morph” és „STEPBible-adatok” nem forrástábla-név (a forrástáblában: „Septuaginta szövege”, „Septuaginta versszintű szópárjai”, „STEPBible héber szövege (TAHOT)” stb.).
- A példa nem adatkészletenként, hanem a **licencadó** szerint von össze: az „lxx-morph:” sor két mondata két különböző adatkészleté (`LXX_versszintu_parok`/`Karoli_versmegfeleltetes`, ill. `LXX_OS`); a „STEPBible-adatok:” mondatai öt adatkészletből jönnek.

A lapon 13 idézett megjelölés-mondat áll (a három saját mondatú forráson — LSJ, TWOT, tW — túl), hordozó adatkészlettel:

| mondat (eleje) | hordozó adatkészletek | címke a mintaívben |
|---|---|---|
| lxx-morph, © Seth Kushniryk … | Karoli_versmegfeleltetes, LXX_versszintu_parok | „lxx-morph” |
| LXX morphology data by Seth Kushniryk … | LXX_OS | „lxx-morph” |
| Data created by www.STEPBible.org … | Karoli_versmegfeleltetes, LXX_versszintu_parok, TAHOT, TBESH, TBESG | „STEPBible-adatok” |
| Refer others to github.com/STEPBible … | TBESH, TBESG | „STEPBible-adatok” |
| (You MAY make changes yourself …) | TBESH, TBESG | — (a példából kimaradt) |
| Országos Széchényi Könyvtár, MEK 00161 | Karoli_KH_javitott | „Károli-fordítás (1908)” |
| (UBS Dictionary of Biblical Hebrew …) | UBS_DBH | — |
| (UBS Dictionary of New Testament Greek …) | UBS_DNTG | — |
| For attribution purposes, credit the Open Scriptures Hebrew Bible Project. | Strong_szotar | — |
| For attribution purposes, credit the Open Scriptures Septuagint Project. | Strong_szotar, LXX_OS | — |
| SBL Greek New Testament, Copyright 2010 … | SBLGNT_apparatus | — |
| MACULA Hebrew Linguistic Datasets … | Macula_heber | — |
| Sefaria, CC BY … | Tanu_rabbinikus_index | — |

Hét mondatnak a mintaív nem ad címkét, és a három megadott címke közül kettő nem a szabály szerinti forrástábla-név. Ez új lapszöveg, ezért ⛔ (brief 3.; D7).

### Javaslat (a tervezőé)

**(A) ajánlott — a licencadó szerinti összevonás, a mintaív példái szerint.** A három jóváhagyott címke marad, a többi a forrástábla neve, ahol egy licencadóhoz egy sor tartozik:

- *Károli-fordítás (1908):* MEK-mondat
- *lxx-morph:* a két Kushniryk-mondat
- *STEPBible-adatok:* a három STEPBible-mondat (a „You MAY …” is)
- *UBS Dictionary of Biblical Hebrew:* · *UBS Dictionary of New Testament Greek:* (forrástábla-nevek)
- *Open Scriptures:* a két „credit the Open Scriptures …” mondat (**új címke**: a licencadó neve, mint az „lxx-morph”)
- *SBL Greek New Testament apparátusa:* · *MACULA héber nyelvi adatkészlet (Biblica):* · *Sefaria kapcsolat-adata:* (forrástábla-nevek)

A bevezető sor a szerkesztő pontosítása: „**A licencek előírt forrásmegjelölései** (a licencadó szövegével, eredeti nyelven):”. A megjelölés szövege szó szerint marad. A címkék a sablontáblába kerülnek (jóváhagyási hivatkozással); a mondat→címke hozzárendelés technikai (a tervező dönti el): a licencleltár mondatai és egy konfig-tábla, hiányzó címkénél a generátor megáll (nincs csendes visszaesés).

**(B)** — adatkészletenként, a forrástábla nevével, a mintaív szabálya szerint: a STEPBible-mondat öt sorban ismétlődne, az „lxx-morph” és a „STEPBible-adatok” címke nem jelenne meg. Nem ajánlott.

### A második kérdés: az F284 zárása a G7 nélkül

A G7 a lapon 4 élő hely (`kolofon.megjeloles`: TEREMT 3, HAMART 1). Az F284 többi része (K25, G4, G5, G8) kész, commitolva (5598ba5f … 44eedc52).

`scope=a három lap, TUDOMANYOS | forras=eszkozok/lapgen_helyszam.py a gyors próbákon: ~/.pardes/f284/alap (f430c2bc, külön munkafa) és ~/.pardes/f284/g8 (23e7270f: K25+G4+G5+G8) | ts=2026-12-09T14:35`

| lap | alap élő | G7 nélkül élő | igazoltan eltűnt | „nem igazolt” lett |
|---|---|---|---|---|
| TEREMT-001 | 22 | 18 | 4 | 0 |
| HAMART-001 | 129 | 109 | 20 | 0 |
| ISTENTISZT-001 | 21 | 11 | 9 | 1 |
| összesen | 172 | 138 | **33** | 1 |

A G7 nélkül tehát **33 ≥ 30** (D13; a „nem igazolt” hely nem számít, F241-K27). A „nem igazolt” hely (ISTENTISZT 1Móz 25:21, „nem derül ki, honnan”) a lapon kézzel nézve javult — a cella közös jegyzetbe került: „(f) A Károli-fordítás kereszthivatkozása innen: az ApCsel 2:21.” —, a helyszám a jegyzetet nem igazolja. A G4, G5, G8 egyetlen helye sem maradt élő; a K25-nél a három lap betűre változatlan, az ANTROP-001 bemenet-felmérése `hiba összesen: 0`.

Ajánlás: az F284 a G7 nélkül zár (teljes kapu, független ellenőr, PR a DT1127 szerint), a G7 a válasz után az F285 (B csomag) első tételeként megy, ugyanazon a vonalon. Így a válaszra várás nem tartja fel a kész négy okcsoportot.

Kérdés a szerkesztőnek (javaslat, egy mondatban): „A Kolofon-megjelöléseket licencadónként, a fenti címkékkel (A) kéred, és mehet-e a G7 a B csomagba?”
