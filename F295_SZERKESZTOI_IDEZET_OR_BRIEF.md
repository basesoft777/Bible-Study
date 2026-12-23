---
feladat: 295
cim: Szerkesztői-idézet-őr — a szerkesztő szó szerinti mondatát rövidítés nem érintheti
kod: SZERKESZTOI_IDEZET_OR
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: 212659d2e
merce_vakfolt: a kapu csak a szerkesztőhöz kötött, idézőjeles mondatot látja; a jelöletlenül átvett vagy átfogalmazva rögzített kérés kiesését nem veszi észre
szerkeszto_szava: „ilyen ne történhet meg hogy a saját szavaimat karcsúsitod” (2026-12-10, chat, az integrátoron át)
ad: gépi kapu (új E-kód, CI-ben és a push előtt) bukik, ha egy szabályfájlból a szerkesztő szó szerinti idézete kiesik vagy megváltozik, és máshol nem marad meg hivatkozással; a tanulságfájlt helyi ellenőrzés őrzi ugyanezzel a szabállyal; CSAPDAK-szakasz a mért kárral
kovetkezo: "lezárva"
olvas: [CLAUDE.md, IRANY.md, MUNKAMENET.md, CSAPDAK.md, DONTESEK.md, BRIEF_SABLON.md, naplok/F243_memoria_tabla.md, eszkozok/ellenorzes/szabalyok.py, eszkozok/ellenorzes/futtat.py, eszkozok/push_elott.py]
ir: [eszkozok/ellenorzes/szabalyok.py, eszkozok/ellenorzes/futtat.py, eszkozok/ellenorzes/tesztek/test_szabalyok.py, eszkozok/szerkesztoi_idezet.py, adat/SEMA.md, CSAPDAK.md, naplok/F295_jelentes.md, dontesek/uj/, nyitott/uj/]
fugg: []
nem_fugg: [123, 156, 243, 245, 246, 249, 251, 264, 277, 279, 292, 294]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): nem lesz rá szükség: A te szavaidat védi, de a mai célhoz nem ad."
---

# F295_SZERKESZTOI_IDEZET_OR_BRIEF.md — Szerkesztői-idézet-őr

*FELADATOK #295 · Modell: sonnet · v1 · 2026.12.10*

*Az integrátor indította (local_9b379ab5) a szerkesztő szavára (2026-12-10 kb. 08:40, szó szerint): „ilyen ne történhet meg hogy a saját szavaimat karcsúsitod”. Szabályhiány (DT944/DT952): megszüntetése gépi kapuval megy.*

## 1. Mért kár

A szerkesztő 11-03-i kérése („ez nagy hiba”; tartalma: a generált hibát a generátorban javítsd, és kapuval őrizd, ne laponként foltozd) a 11-30-i F243 karcsúsításkor félig kiesett a tanulságfájlból. A ≤30 soros plafon miatt kb. 60 tanulság 24 sorba került. Az F243 ellenőrzése (D1) a szabály **nevét** grep-pelte, nem a tartalmát (`naplok/F243_memoria_tabla.md` 22. sor), a jóváhagyás soronkénti összevetés nélkül történt. Utána 12-09-én a lapi mérce laponkénti foltra ösztönzött.

## 2. Feladat

1. **Gépi kapu, „szerkesztői-idézet-őr”** (új E-kód, a kapurendszerbe kötve, CI-ben is). Bukik, ha egy diff egy szabályfájlból (`CLAUDE.md`, `IRANY.md`, `MUNKAMENET.md`, `CSAPDAK.md`, `DONTESEK.md`, `naplok/F*_IRANYITAS.md`, a briefek) kivesz vagy megváltoztat egy szerkesztőhöz kötött, szó szerinti „…” idézetet. Nem bukik, ha az idézet szó szerint, teljes egészében megmarad máshol a repóban, és a régi hely hivatkozik rá. Az idézet felismerése és a „szerkesztőhöz kötött” határ technikai döntés (DT920). A hamis riasztás és a hamis átengedés arányát a mai repón méri.
2. **A tanulságfájl** (felhasználói memóriamappa `MEMORY.md` és `archivum/`; repón kívül) ugyanígy védett: helyi ellenőrző szkript ugyanazzal a szabállyal. Beállítás-módosítás (hook) kérdés az integrátornak.
3. **`CSAPDAK.md`**: új szakasz a mért kárral és a szerkesztő szavával, „Szabály / Gépi kapu” alakban; a „Hol áll egy szabály” táblába is.
4. **Mindig betöltött fájl** (DT952) csak elkerülhetetlenül, régi szöveg rövidítésével; a szöveget előbb az integrátor kapja.

## 3. Mérce

- a kapu tesztjei: kivett/átírt idézet → bukik; áthelyezett, szó szerint megmaradt és hivatkozott idézet → átmegy;
- a mai repón: hány szerkesztői idézetet lát a kapu, hány hamis riasztást ad (a teljes történeten visszajátszva is);
- zöld CI, a kapu a CI-ben és a `push_elott.py`-ban fut.

## 4. Kész

Zöld CI, kapu bekötve és tesztelve, CSAPDAK-szakasz bent, a tanulságfájl helyi ellenőrzése működik vagy kérdésként az integrátornál; a PR nyitva; `naplok/F295_jelentes.md`. Független ellenőr egyszer. Merge-et nem kér.

## 5. Ne ütközz

Az F294 folt-kapu (local_d4b8407a, új E-kapu) párhuzamos: az E-kódot és a kapu-regisztert (`adat/SEMA.md` 3.11) merge előtt az origin/main-nel összevetni.
