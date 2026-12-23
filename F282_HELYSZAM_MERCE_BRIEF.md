---
feladat: 282
cim: A lapon látható hibahelyek gépi száma (az új mérce) és a G2 lezárása (241 Z20, DT-F241y 1. lépés)
kod: HELYSZAM_MERCE
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
allapot: lezarva
ag: claude/f282-helyszam-merce
alap: e43de6aa
merce_vakfolt: a lista után keletkezett új hibahelyet a szám nem látja (a Z19 helylistát követi); azt csak a záró friss olvasás (F286) hozza
szerkeszto_szava: „túl keveset javult” / „tarthatatlan hogy órákig tartó folyamatok során csak néhány hiba tűnik el, valahol rossz a módszer” / „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” (2026-12-09, chat az integrátoron át)
ad: egyetlen, gépileg számolt, laponként csak fogyó szám a lapon látható élő hibahelyekről, lap × forrásosztály szerint; minden generátor-PR első sora ezt mondja, és a CI veti össze
kovetkezo: "lezárva"
olvas: [naplok/F241_IRANYITAS.md, naplok/KULSO_MODSZER_2026-12-09/OSSZEVETES.md, naplok/KULSO_MODSZER_2026-12-09/fable_valasz.md, naplok/S2S4_FELMERES_2026-12-07.md, naplok/F267_olvasoi_talalatok.tsv, naplok/F267_hibafajtak.tsv, naplok/F267_jelentes.md, eszkozok/lapgen_gyors_proba.py, eszkozok/lapgen/hibafajta.py, eszkozok/lapgen/TERKEP.md]
ir: [naplok/F282_jelentes.md, naplok/F282_kerdes.md, eszkozok/lapgen_helyszam.py, eszkozok/teszt_lapgen_helyszam.py, adat/lapgen_helyszam.tsv, eszkozok/lapgen_gyors_proba.py, eszkozok/push_elott.py, dontesek/uj/f282-helyszam-merce.md]
fugg: []
nem_fugg: [241, 245, 246, 251, 256, 263, 270, 278, 280, 283, 284, 285, 286, 291, 292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1143 (9d20704f1); eszkozok/lapgen_helyszam.py és teszt_lapgen_helyszam.py a CI-ben (ellenorzes.yml:637). A brief és a FELADATOK.md állapotmezője elavult."
---

# A lapon látható hibahelyek gépi száma (az új mérce)

*FELADATOK #282 · Modell: opus (tervez és ellenőriz), a kódot a `vegrehajto-sonnet` írja · v1 · 2026.12.09 · a #241 szál Z20 lépése, a módszerváltás 1. lépése (DT-F241y) · a 241 generátor-gazda 4 (VPS) · **becslés** (manual): 1–2 session-óra*

## 1. Cél

A szerkesztő a gyors próba „hibafajta-találat” számát kapta mérceként (T/H/I 31/103/40 → 28/102/33), pedig az csak őr: kb. 59 találata prózahiba (HAMART `STRONG_SZO`), kb. 90 két zajos detektor (`ISMETLES`, `ALLITAS_SZAM`), csak kb. 22 a kör célja. A kör valódi mércéjét (a Z19 helylistáján eltűnt hibahely) senki nem számolta. Ez a feladat egy számot ad: a három lapon a lapon látható, még élő hibahelyek száma, gépileg, a helylistából.

## 2. Hatókör

**Benne van:**
- **A G2 lezárása:** a `claude/f280-g2` PR-ja (F280) a teljes kapu után megnyílik; a merge az integrátoré. A PR első sora már az új számot is mondja, ha a szkript addigra kész; ha nem, a gazda „blokk” számát (5/11/6) és azt, hogy a hellyel még nincs egyeztetve.
- **A szkript** (`eszkozok/lapgen_helyszam.py`): a Z19 helylistából (`naplok/F267_olvasoi_talalatok.tsv`, fajták: `naplok/F267_hibafajtak.tsv`) és a mai három lapból (a gyors próba kimenete) megmondja, melyik hely él még. Minden fajtához egy „javítva, ha …” feltétel (pl. a jóváhagyott új mondat áll a lapon; a régi szöveg nem áll). Kimenet: `adat/lapgen_helyszam.tsv`, lap × forrásosztály (sablon / indoklás-mező / próza / adat / ismeretlen) × súlyosság, plusz az összes.
- **A kapu:** a szám laponként csak fogyhat (növekedés: HIBA, kivéve `jóváhagyta: DT…` sorral); a generátor-PR első sorának „Mérce” mezője egyezik a szkript kimenetével. A `push_elott.py`-ban és a gyors próbában fut; a CI-bekötést (workflow) az integrátor végzi a helyi gépről (a VPS workflow-fájlt nem pusholhat).
- **A zajos detektorok** (`ISMETLES`, `ALLITAS_SZAM`) kikerülnek a gyors próba összegéből (a találatuk megmarad a kimenetben, külön sorban); a `SZAMKEZDET` zajtalálata is.
- **Visszamérés:** a G1+G9 és a G2 hatása helyben (nem blokkban): hány hely tűnt el laponként; a gazda blokkszámának (9/24/12, 5/11/6) és a helyszámnak az egyeztetése a jelentésben.

**Nincs benne:** a hibák javítása (F283–F285); új hibafajta-detektor.

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés; a `naplok/F241_IRANYITAS.md` az `origin/main`-ből (indításkor, lépéshatáron, commit előtt).
2. A G2 PR (F280) megnyitása, ha még nincs; a merge az integrátoré.
3. A szkript és a teszt (ismerten rossz és ismerten helyes példán is: Z20d); a mai szám mérése a main-en (a G2 után is).
4. A kapu bekötése a `push_elott.py`-ba és a gyors próbába; a zajos detektorok ki az összegből.
5. ⛔ Ha egy fajta „javítva, ha …” feltétele nem dönthető el gépileg (pl. csak olvasással), az kérdés (`F241-K<n>`, `var`), nem becslés.
6. Zárás: a teljes `push_elott.py` egyszer a végső fejen; független ellenőr egyszer; jelentés (`naplok/F282_jelentes.md`, első sor: a mai szám laponként, és a G1+G9, G2 mért helyhozama); PR; merge az integrátoré. Utána a CI-bekötés az integrátortól.

## 4. Elfogadási feltételek

- `adat/lapgen_helyszam.tsv` a main-en, a szkript és a teszt zöld; a mai szám laponként és forrásosztályonként a jelentés első sorában.
- A kapu: növekedésnél bukik, fogyásnál átmegy; a PR első sorának mércéje és a szkript kimenete egyezik.
- A gyors próba összege a zajos detektorok nélkül jelenik meg; a régi kapuk találata nem nő.

## 5. Döntésnapló

| dátum | döntés | ki |
|---|---|---|
| 2026-12-09 | indítás az integrátor briefje szerint (DT-F241y, 1. lépés) | az integrátor (local_a7d847a4) |
