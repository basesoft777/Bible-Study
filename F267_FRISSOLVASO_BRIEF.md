---
feladat: 267
cim: A három próbalap friss, nem javító átolvasása és a hibafajták súlyosság szerinti sorolása (241 Z19, alapmérés)
kod: FRISSOLVASO
tipus: felmeres
allapot: lezarva
modell: opus
ag: claude/f267-z19-friss-olvaso
pr: 1047
lezarva_osszegzes: "309 hibás hely, 134 hibafajta a három próbalapon (S1 86 hely, 48 fajta); a hét kapu 8 fajtát fog, a 85 kiírt S1-helyből 2-t; 95/176 kapuzaj; a 21 külső ítéletből 11 maradt; N-F267a nyitva (BDB-adat)"
sav: CONTENT
alap: PR #1040 merge-e után
merce_vakfolt: egy olvasás nem talál meg minden hibát, és a súlyosság az olvasó ítélete; a lapra nem került mondatot és a meg nem látott értékosztályt (egy-, nulla-, többelemes változat) az olvasó a lapon nem látja, azt csak a leltár listája mutatja; a sorolás nem mondja meg, mennyibe kerül a javítás
szerkeszto_szava: „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” (2026-12-06, chat az integrátoron át: DT1053 2026-12-05 és DT1064)
ad: a három próbalap hibafajtáinak listája súlyosság szerint, mindegyiknél számmal, helyekkel, a forrás kulcsával és azzal, hogy a hét kapu közül melyik fogja meg (vagy egyik sem) — ebből indul a hibafajtánkénti javítás (Z20)
kovetkezo: "Te: az integrátor a sorolást a lapon szúrópróbával nézi, és ebből ütemezi a Z20 hibafajtáit"
olvas: [lexikon/TEREMT-001_TUDOMANYOS.md, lexikon/HAMART-001_TUDOMANYOS.md, lexikon/ISTENTISZT-001_TUDOMANYOS.md, naplok/F266_leltar.md, naplok/F266_leltar.tsv, naplok/F266_leltar_hiany.tsv, naplok/F266_jelentes.md, naplok/F241_IRANYITAS.md, eszkozok/lapgen_gyors_proba.py, eszkozok/lapgen/hibafajta.py]
ir: [naplok/F267_jelentes.md, naplok/F267_hibafajtak.tsv, naplok/F267_olvasoi_talalatok.tsv]
fugg: [266]
---

# A három próbalap friss átolvasása (241 Z19)

*A #241 szál Z19 lépése (`adat/terv_lepesek.tsv`) · alap: DT1053 (a javítás mondatfajtánként, nem észrevett hibánként), DT1064, DT1065 · gép: VPS (a kapuk a lap mellé írt nyomfájlt olvassák, az a VPS-en van) · modell: opus, medium effort; a lapok olvasása lapszakaszonként friss alágensekben (opus)*

## 1. Cél

A Z17–Z18 (#1035) után minden mondatnak megvan a forrása, és hét hibafajta-kapu fut a kész lapon. Hiányzik az alapmérés: egy friss olvasó, aki nem javított és nem ismeri a kapuk eddigi értékelését, egyszer a helyén végigolvassa a három lapot (TEREMT-001, HAMART-001, ISTENTISZT-001), és súlyosság szerint sorolja a hibafajtákat. Ebből indul a hibafajtánkénti javítás (Z20). Javítás nincs.

## 2. Hatókör

**Benne van.**
- A három lap (`lexikon/<ID>_TUDOMANYOS.md`, a main mai állapota) teljes olvasása a helyén, minden szakaszával (a Tartalomjegyzék, a Jelmagyarázat és a Kolofon is). A szótári idézet (BDB/Thayer szövege) nem hibaforrás, csak ha a lap a szerkezetét rontja el.
- Minden talált hely egy sorban: lap, szakasz, sor, a hibás szövegrész, mi a baj olvasói mondattal, súlyosság (lent).
- A helyek hibafajtába vonása: egy hibafajta = egy forrás (sablonkulcs × értékosztály, kézi prózamező vagy adatmező), a leltárból (`naplok/F266_leltar.md`, `.tsv`) vagy a nyomfájlból. Ahol a forrás nem állapítható meg, az „ismeretlen forrás”, nem találgatás.
- Összevetés a hét kapu találataival: `python eszkozok/lapgen_gyors_proba.py --csak-kapu --tsv <fájl>` (generálás nélkül, kb. 3 mp, gépsor nélkül is futhat). Minden hibafajtánál: melyik kapu fogja meg, vagy egyik sem; a kapu-találat, amely a lapon nem hiba (zaj), külön sorban, számmal, fajtánként.
- A leltár „várt, de meg nem jelenő” listájából (`naplok/F266_leltar_hiany.tsv`) csak a jelzés: mely hibafajtáknál hiányzik a lapon a nulla-, egy- vagy többelemes változat, tehát az olvasás nem látta.

**Súlyosság** (olvasói kár szerint):
- **S1** hamis vagy félrevezető állítás (az olvasó rossz tudást visz el: rossz szám, téves „minden”/„csak”, rossz hivatkozás, összecserélt szó).
- **S2** érthetetlen vagy hiányos hely (nyers kód, belső azonosító, Strong-szám a szó helyén, üres vagy csonka mondat, értelmetlen táblasor).
- **S3** nyelvtani hiba (névelő, egyeztetés, egy-/többelemes alak, rag).
- **S4** zaj (ismétlés, fölösleges mondat, stílus).

**Nincs benne.** Javítás a lapon, a generátorban, a sablontáblában vagy az adatban (Z20); a kapuk módosítása (az ALLITAS_SZAM szűkítése a Z20e); újragenerálás; a hibák javítási árának becslése.

**Függetlenség.** Az olvasó és alágensei a lapok olvasása előtt csak ezt a briefet és a leltár „Hogyan olvasd” szakaszát olvassák. A `naplok/F266_jelentes.md`, a kapuk találatai és a `naplok/F241_IRANYITAS.md` F241-K1 sora (az integrátor mintavételes értékelése) csak az összevetésnél nyílik meg, a saját találatlista lezárása után. A session nem lehet olyan, amely a #241 szálon javított vagy a kapukat értékelte.

## 3. Lépések

1. Modell-ellenőrzés (`CLAUDE.md`). Ág: `claude/f267-z19-friss-olvaso`.
2. A lapok szakaszokra bontása szkripttel (címsorok szerint), legfeljebb kb. 120 ezer karakteres részekre (a HAMART-001 kb. 487 ezer, az ISTENTISZT-001 kb. 243 ezer, a TEREMT-001 kb. 76 ezer karakter). Részenként egy friss opus alágens, azonos utasítással (a 2. pont súlyossága és sorformátuma); egy sor = egy hely, a hely szó szerinti idézetével (legfeljebb 15 szó). Nyers lapszöveg a fő szál kontextusába nem kerül, csak a találatsorok.
3. A találatok egyesítése `naplok/F267_olvasoi_talalatok.tsv`-be (lap, szakasz, sor, idézet, baj, súlyosság, alágens-rész). Az idézet helyének gépi ellenőrzése: minden sor idézete szó szerint megvan a lap jelzett sorában (amelyik nincs, kiesik, a szám a jelentésben).
4. Forrás-hozzárendelés a nyomból (a VPS-en: `~/.pardes/gyors_proba/lexikon/<ID>_nyom.tsv`, ha a lap bájtra azonos a main-ével; ha nem, előbb `--csak-kapu` nélküli gyors próba a gép sorában) és a leltárból; hibafajtába vonás → `naplok/F267_hibafajtak.tsv` (hibafajta, forrás, súlyosság, helyek száma laponként T/H/I, 3 példa helye, a fogó kapu vagy „nincs”, a kapu zaja).
5. Összevetés a kapukkal (2. pont), utána a leltár hiánylistája.
6. Jelentés (`naplok/F267_jelentes.md`, `BRIEF_SABLON.md` „Jelentés”): első tartalmi sora a mért lelet számmal (hány hely, hány hibafajta, súlyosságonként; mennyit fog meg kapu); utána a hibafajták súlyosság, azon belül helyszám szerint; a kapuk zaja fajtánként; amit az olvasás nem látott. Minden „minden”, „csak” állítás számmal.
7. `push_elott.py --gyors`, commit, PR. ⛔ Tartalmi kérdés (mi hiba, mi kerül a lapra) az integrátorhoz.

## 4. Elfogadási feltételek

- Mindhárom lap minden szakaszát olvasta egy alágens (a részek listája a jelentésben, karakterszámmal; a részek együtt lefedik a lapot, szkripttel igazolva).
- Minden találatsor idézete a jelzett helyen szó szerint megvan (gépi ellenőrzés, a kiesett sorok száma).
- Minden hibafajtának van súlyossága, helyszáma laponként, legalább egy helye, forrása vagy „ismeretlen forrás” jelölése, és kapu-oszlopa.
- A kapuk zaja fajtánként számmal; az ALLITAS_SZAM találatainál külön, hány valódi a lapon.
- Nincs változás a `lexikon/`, `eszkozok/`, `adat/` alatt.

## 5. Döntésnapló

A technikai döntések (a részekre bontás határa, a hibafajtába vonás szabálya) a jelentésben (DT920). Ítélet a súlyosságról az olvasóé; a sorrendet az integrátor a lapon szúrópróbával nézi meg.
