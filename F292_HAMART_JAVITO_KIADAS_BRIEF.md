---
feladat: 292
cim: A kiadott HAMART-001 javító kiadása — a 20 igazolt hamis S1 hely (F286) javítása, soron kívül
kod: HAMART_JAVITO_KIADAS
tipus: feladat
fazis: folyamat
munka: ertelmezo
modell: opus
sav: CONTENT
allapot: lezarva
ag: claude/f292-hamart-javito-kiadas
alap: c4fdaf44
merce_vakfolt: az S1-ítélet az F286 olvasójáé és három alágensé, élő lekéréssel; a nem S1 új helyeket (F286) ez a feladat nem javítja
szerkeszto_szava: „de a hamart már úgyis ki lett adva” / „Igen, soron kívül” (2026-12-09, chat az integrátoron át)
ad: a kiadott HAMART-001 lapon nincs igazolt hamis S1 állítás; javító kiadás változásjegyzékkel a kolofonban
kovetkezo: "lezárva"
olvas: [naplok/F286_jelentes.md, naplok/F286_olvasoi_talalatok.tsv, naplok/F291_jelentes.md, naplok/F241_IRANYITAS.md, lexikon/HAMART-001_TUDOMANYOS.md, lexikon/HAMART-001_KIZARASOK.md, motivumok/HAMART-001.md, .claude/commands/kiadas.md, .claude/commands/lap-javit.md, eszkozok/lapgen/TERKEP.md, tematikus_lezart/HAMART-001*, tematikus_lezart/naplok/HAMART-001*]
ir: [naplok/F292_jelentes.md, naplok/F292_kerdes.md, motivumok/HAMART-001.md, eszkozok/lapgen/, eszkozok/lapgen/tesztek/, adat/, lexikon/HAMART-001_TUDOMANYOS.md, lexikon/HAMART-001_KIZARASOK.md, dontesek/uj/f292-hamart-javito-kiadas.md]
fugg: [291]
nem_fugg: []
lezarva_osszegzes: "KU6-takarítás (2026-12-22): összevonva: F292_HAMART_JAVITO_KIADAS_BRIEF.md: a menet a D19 okonkénti javításba olvadt; a kiadás a 241 KI18–KI21 (HAMART-001 3. kiadás, adat/terv_lepesek.tsv:66, nyitott). A kiadott lap addig befagyasztva (adat/lap_befagyasztas.tsv)."
---

# A kiadott HAMART-001 javító kiadása (soron kívül)

*FELADATOK #292 · Modell: opus, egy kézben (a próza miatt) · v1 · 2026.12.09 · az integrátor (local_b40a6dd8) briefje · **becslés** (manual): 3–5 session-óra*

## 1. Cél és ok

Az F286 friss olvasása szerint a HAMART-001 lapon 20 S1 hely igazoltan hamis (a repó adata cáfolja; `naplok/F286_jelentes.md` 9.). Az integrátor mérése szerint ebből **17 szó szerint áll a kiadott lapon** (`lexikon/HAMART-001_TUDOMANYOS.md`, a `general.py --cel lexikon` = az új generátor korábbi állapota). A szerkesztő: „de a hamart már úgyis ki lett adva”; a kérdésre („Javítsuk a kiadott HAMART 17 hamis állítását soron kívül, egy javító kiadással az F291 után?”): „Igen, soron kívül”. Hamis olvasói tartalom nem vethető el (`CLAUDE.md` Munkamód 5.).

## 2. Hatókör — a 20 hely (HAMART, F286-sorszám, osztály, kulcs)

| hely | osztály | kulcs | szakasz | baj (F286 9.) |
|---|---|---|---|---|
| 457 | próza | `proza:kapcsolodas` | 2.1 | a 7. sor kizárja a szövetségi átkot, az adat az 5Móz 28:18-at felveszi |
| 662 | próza | `proza:ok_leiras_cella` | 3 | Luk 12:33 nem a test enyészetének példája |
| 939 | indoklás-mező | `proza:indoklas_kh` | 3 | Róm 8:20–21 viszonya fordítva |
| 3077 | próza | `proza:ertelmezes` | 10 | Ezékielnél négy tárgy, nem három |
| 675 | sablon | `k3.csoport.cim.vers` | 3 | „182 eset” — a tábla 176 sor |
| 954 | sablon | `s4.bevezeto` | 4 | „10 héber szó … hordozza” — három szó nem lexéma |
| 964, 965, 967, 969, 972 | adat (B10) | `idezet:B10` | 4 Áttekintés | a szó helyszáma a fő-szó mezőből, nem a TAHOT szerint (K10) |
| 968, 970 | ismeretlen | — | 4 Áttekintés | ugyanaz (chattát, iccávón) |
| 1094 | adat (B14) | `idezet:B14` | 4.2 görög | Thayer-elírás (כְּלָלָה → קְלָלָה) |
| 1200, 1216 | adat (B15) | `idezet:B15` | 4.5 görög | rossz homonima / rossz Strong-szám |
| 1335, 1480, 1804 (2) | adat (B18) | `idezet:B18` | 4.2 héber | BDB könyv- és versfeloldás (1Sám→Ézs, 26:29→26:19, Ézs 36:10→2Kir 18:25, Péld→Zsolt) |

Az okot a lánc minden pontján keresd (nyers forrás → konverzió → tábla → generátor); a javítás ott, ahol a hiba keletkezik. Ha egy ok a három lapon túl hat (pl. a BDB könyvfeloldás), az a javítás része, a hatás számával és 10 mintával a jelentésben; kiadott lapot a HAMART-on kívül nem változtathat (`generalt_nezetek.py --ellenoriz`), különben ⛔.

**Nincs benne:** az F286 többi új (nem S1, vagy nem igazolt hamis) helye; a TEREMT és az ISTENTISZT S1-ei (a kiadott változatukban szó szerint nem állnak; a K35 szerint a szerkesztőre várnak).

## 3. Lépések (⛔)

0. Modell-ellenőrzés; az F291 bent (`--is-ancestor`). A motívumot egészben olvasod (KONTEXTUS 3.): `motivumok/HAMART-001.md`, a kiadott `lexikon/HAMART-001_TUDOMANYOS.md` és `_KIZARASOK.md`.
1. Helyenként okmérés (jelentés 1. tábla): ok, javítási pont, várható eredmény. Küszöb: mind a 20 eltűnik, vagy indokolt sorral marad (pl. a forrás hűen idézett hibája jelöléssel) — indokolt marad csak a szerkesztő döntésével (⛔).
2. Javítás: próza a `motivumok/HAMART-001.md`-ben (egy kéz, egy modell; az értelmezést nem írod át, csak a hamis állítást); sablon és generátor az `eszkozok/lapgen/`-ben; adat a javító- vagy kivételtáblában, `manual` provenienciával, újragenerálással. Új lapmondat ⛔: a régi → új a szerkesztő elé (mintaív).
3. A kiadás a `.claude/commands/kiadas.md` szerint (2. kiadás: próza-lefedettség, lektor a jelölt helyeken, kiadásszám és változásjegyzék a kolofonban). A kiadott lap a mai generátorból újragenerálódik: a jelentés sorolja, mi változik még a lapon az F283–F291 javításaiból (szakaszonként szám és minta), mert ez is a kiadás része.
4. Zárás: gyors próba, helyszám, célzott tesztek, adatállítás-kapu, egy független ellenőrzés (a 20 helyre és a kiadott lap diffjére), legfeljebb egy javítókör, teljes kapu egyszer. PR; a PR törzsében a kiadott lap régi → új mondatai, mindegyik mellett az igazoló tábla vagy sor.
5. **⛔ C5:** a kiadás a szerkesztő nézése után megy be: a PR-t az integrátor viszi elé (régi → új lista); merge csak a jóváhagyása után.

## 4. Döntésnapló

| dátum | döntés | ki |
|---|---|---|
| 2026-12-09 | felvétel soron kívül, az F291 után; a 20 igazolt hamis S1 hely; kiadás a C5 szerint a szerkesztő nézésével | a szerkesztő („Igen, soron kívül”), az integrátoron át (local_b40a6dd8) |
| 2026-12-09 | a menet beolvad a teljes F286-lista okonkénti javításába (egy gazda-lánc, reggelig); a kiadás (C5) a végén; a 3–4. lépés önálló menete helyett az F241 D19 | a szerkesztő („reggelre legyen javitva a generátor és az oldalak”), az integrátoron át (local_b40a6dd8, local_4ac5f7b6) |
