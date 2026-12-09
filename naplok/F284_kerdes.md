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

## F241-K29 (`var`, 2026-12-09) — a vegyes „TSK és Károli” cellák (ISTENTISZT, 21 sor) igazolatlan forráshelye; a javítókör korlátja betelt

**F241-K29: a 3. ellenőrzés szerint az ISTENTISZT 21 „A Treasury of Scripture Knowledge és a Károli-fordítás kereszthivatkozása innen: …” cellájából 7-et egyik tábla sem igazol, 10-et csak az egyik; a forráshelyet ez az ág tette ki (F284.4), a javítókör korlátja (2/2) betelt — kiterjed-e a DT-F284b ezekre, és egy szűk 3. körben vagy az F285-ben javuljon?**

`scope=ISTENTISZT-001, TSK_KAROLI fajtájú minősítési sorok (21) | forras=a 3. ellenőrzés (naplok/F284_jelentes.md „Független ellenőrzés — 3. ellenőrzés” 1. tétel): eszkozok/lekerdez.py tsk és karoli a hat forráshelyre | ts=2026-12-09`

- Mindkét tábla igazolja (4): 1Kor 6:11, Róm 2:10, Róm 2:11, Zsid 12:28.
- Csak a TSK (5): ApCsel 2:38, Mk 16:15, Mk 16:16, ApCsel 10:34, ApCsel 10:35.
- Csak a Károli-KH (5): Gal 4:6, Róm 2:6–2:9 (az 1Pét 1:17-ből); Gal 1:23.
- Egyik sem (7): 1Sám 13:13, 13:14, Zsolt 89:21, 89:22 (az ApCsel 9:14-ből); Jón 1:5 (az ApCsel 22:16-ból); 1Móz 3:15 (a Róm 10:14-ből); a Károli-oldalon csak nem megerősített sor van.

Előtte (az alapon) ezek a sorok forráshely nélkül álltak („nem derül ki, honnan”); az F284.4 a forrás-mező helyének kiolvasását javította, így a jelölt-adat csoportszintű „TSK/Károli-KH <hely>” forráshelye került a lapra.

**Javaslat (a tervezőé):**
- **(A) ajánlott — a DT-F284b (1) kiterjesztése, egy szűk, az integrátor engedélyezte 3. javítókörben az F284-ben:** a cella címkéje a ténylegesen igazoló gyűjteményt mondja, a meglévő sablonsorokkal: mindkettő → a mai „TSK és Károli” mondat; csak TSK → a „TSK utalása innen: …” mondat (szavazattal, a DT-F284b szerint); csak Károli-KH → a „Károli-fordítás kereszthivatkozása innen: …” mondat; egyik sem → a forráshely nélküli „TSK és Károli” alak (a mai alap alakja), a 7 sor lelet. Új lapmondat nem kell; ha mégis, ⛔. Utána 4. ellenőrzés csak e kör tartományán.
- **(B)** — az F284 a mostani állapotban zár (a merge az integrátoré, mert a független ellenőr nem zárt eltérés nélkül; DT1127), és a fenti javítás az F285 első tételei közé kerül a G7 mellé. A három próbalap nincs kiadva, de a 7 hamis forráshely addig a main-en generált lapon állna.

A 3. ellenőrzés 2. tétele (a „Negatív és nulla szavazat” lelet forrás-sora) mechanikus; a korlát miatt nem javítottam, az (A)-ban együtt megy.
