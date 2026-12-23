---
feladat: 274
cim: A B38 négy elavult rokon nyelvi sora a BDB írott alakjával, a H7121 arámi jelzésével (F241-K12), két kis F270-utómunkával
kod: B38IRAS
tipus: feladat
allapot: lezarva
ag: claude/f274-b38-iras
fazis: folyamat
munka: adat
modell: opus
sav: CONTENT
alap: 9af8dc0f
merce_vakfolt: a független ellenőr a négy (öt) sor alakját a B24 és a BDB-szöveg ellenében méri, a rokon nyelvi alak nyelvészeti helyességét (pl. a vokalizációt) nem; a lapon csak a három motívum (ISTENTISZT, HAMART) látszik, más motívum lapját a sorok nem érintik
szerkeszto_szava: „Igen, indítsd” (2026-12-07, chat az integrátoron át)
ad: a B38 (adat/visszhang_megfelelok.tsv) négy elavult sorában (ISTENTISZT H7121 arab; HAMART H2554 arab, H6087 etióp, H6087 arab) az írott alak a B24 / BDB-szöveg szerint áll, ellenőrzés- és provenienciamezővel, és a H7121 arámi „romlott” jelzése a mai BDB-szöveghez igazodik; a lap 4.8 rokon nyelvi táblájában a négy sor írott alakkal jelenik meg; az s4.p7.csalad.gorog sablonsor döntésmezője a jóváhagyást mondja; a VPS két helyi olvasó-bukása illeszkedik az ismert helyi bukások listájára
kovetkezo: "lezárva"
olvas: [adat/visszhang_megfelelok.tsv, konkordancia/BDB_rokon_irasok.tsv, adat/SEMA.md, naplok/F270_kerdes.md, naplok/F270_jelentes.md]
ir: [adat/visszhang_megfelelok.tsv, adat/lapgen_sablonok.tsv, adat/ismert_helyi_bukasok.tsv, naplok/F274_jelentes.md, nyitott/uj/f274-b38-iras.md]
fugg: []
nem_fugg: [292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1091 (fe8f6e039) beolvadt; naplok/F274_jelentes.md: a B38 elavult sorai cserélve. A brief és a FELADATOK.md állapotmezője elavult."
---

# A B38 négy elavult sora a BDB írott alakjával (F241-K12)

*FELADATOK #274 · Modell: opus · v1 · 2026.12.07 · alap: F241-K12 válasza (`naplok/F241_IRANYITAS.md`, az integrátor döntése), DT919 (adatjavítás: független ellenőr egyszer) · gép: VPS · előzmény: F270 HF41 (a generátor a hamis „írás nélkül” megjegyzést már nem írja; az alak a cellába nem került be).*

## 1. Cél

A B38 négy sora a BDB-szöveg 2026-12-01-i Sefaria-frissítése előtt készült, és üres `alak` mezővel áll, holott a BDB-szöveg és a B24 (`konkordancia/BDB_rokon_irasok.tsv`) írott alakot ad:

| motívum | Strong | nyelv | a B24 / BDB írott alakja |
|---|---|---|---|
| ISTENTISZT | H7121 | arab | قَرَأَ (és القُرْآنُ) |
| HAMART | H2554 | arab | حَمِسَ |
| HAMART | H6087 | etióp | ዐጸበ |
| HAMART | H6087 | arab | غَضِبَ |

(A H6087 arab sorához a B24 egy másik szócikkből, BDB07521 עָצַב², is ad عَضَبَ alakot: az nem ide tartozik.) Vele: a H7121 arámi sorának „romlott” jelzése a mai B18-ra igaz („קְלרא”), a B24 Sefaria-kontextusa a helyes „קְרָא , ܩܪܳܐ” alakot mutatja (`naplok/F270_kerdes.md` „Talált hibák” 3. sor).

## 2. Hatókör

**Benne van:**
- a négy B38-sor `alak` (és ha a tábla szabálya kéri, `kiejtes`) mezője, a megjegyzés frissítése, új `ellenorzes`- és `proveniencia`-érték (`adat/SEMA.md` a B38 oszlopairól);
- a H7121 arámi sor „romlott” jelzésének rendezése: ha a B24 a helyes alakot adja, a sor alakja abból, a jelzés megszűnik; ha a két forrás ellentmond, a jelzés marad, és a megjegyzés megnevezi az ellentmondást;
- **F270-utómunka (az integrátor döntése, 2026-12-07):** az `adat/lapgen_sablonok.tsv` `s4.p7.csalad.gorog` sorának `dontes` mezője „javaslat, jóváhagyásra vár …” → „szerkesztői döntés (az integrátor, 2026-12-07; F241-K9 2.)”;
- **F270-utómunka:** a VPS két helyi olvasó-bukása (`teszt_tetelmerce` #22, `teszt_sebesseg`): ha a #22 sora csak a feltétel vagy a minta illesztésén múlik, a meglévő sor javul; a sebességhez VPS-feltételű új sor, `megmert` = bbb78f91 (`eszkozok/ismert_helyi_kapu.py` szabálya szerint).

**Nincs benne:** a generátor kódja (az F270 HF41 kész); más B38-sor; a BDB-szöveg vagy a B24 módosítása; a K11 halasztott táblaterve.

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés; az ág a friss `origin/main`-ből.
2. A négy sor és a H7121 arámi sor mai állapota (B38, B24, BDB-szöveg), proveniencia-sorral. A B38 oszlopszabálya (`adat/SEMA.md`).
3. Az adatjavítás: a sorok összevetése írás előtt és után (`split('\t')`, csak az öt sor változhat; minden más sor bájtra azonos), külön commit.
4. Gyors próba a gép sorában: a 4.8 rokon nyelvi táblájának négy sora írott alakkal; a HF41 `IRAS_NELKUL` kapu 0; a visszaesés-kapu mindhárom lapon.
5. A két utómunka, külön commitban; az `ismert_helyi_kapu.py --kapu` zöld.
6. Független ellenőr egyszer (DT919): az öt sor a B24 és a BDB-szöveg ellenében; az eltérés `/elteres` szerint. ⛔ Tartalmi kérdés (pl. melyik alak a helyes, ha a két forrás ellentmond) az integrátorhoz.
7. Jelentés (`naplok/F274_jelentes.md`), `push_elott.py`, PR; merge az integrátoré.

## 4. Elfogadási feltételek

- Az öt B38-sor változott, más sor bájtra azonos (a szkript összevetése a jelentésben).
- A lapon a négy rokon nyelvi sor írott alakkal áll; az `IRAS_NELKUL` kapu 0; a visszaesés-kapu nem romlik.
- A független ellenőr jelentése a `naplok/F274_jelentes.md`-ben; eltérés nincs, vagy javítva.
- A `s4.p7.csalad.gorog` döntésmezője a jóváhagyást mondja; az `ismert_helyi_kapu.py --kapu` zöld, a VPS-en a #22 és a sebesség ismert helyi bukásként minősül.
- A jelentés első sora: `**A szerkesztő szava:** „Igen, indítsd” — a mért eredmény: …`.

## 5. Döntésnapló

- 2026-12-07, az integrátor (local_13c2d1eb): „indulhat a K12 adatlépés”; a két utómunka ugyanebbe a körbe.
- 2026-12-07, az integrátor (local_98e56ad9): a befogadás mehet; a szám a `kovetkezo_szam --tavoli --foglal` szerint (274); a végrehajtás ugyanebben a sessionben fut, a befogadás után — egyszeri kivétel a `/befogad` „külön session” szabálya alól a gazda-vonalon (a K12 háttere a gazdánál van); a mérce vakfoltja elfogadva (hibajavítás, nem határkérdés).
- 2026-12-07, a gazda (technikai, DT920): az `olvas` mezőből kimaradt az `adat/ismert_helyi_bukasok.tsv` és az `eszkozok/ismert_helyi_kapu.py`: az előbbi az `ir`-ben áll (a #245-tel kizárás), az olvasásuk a levezetett 274 → 245 élen át függési kört zárt (#243 ↔ #245 ↔ #246 ↔ #251 ↔ #270 ↔ #274).
