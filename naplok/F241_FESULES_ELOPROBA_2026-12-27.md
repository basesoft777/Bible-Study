**Mért lelet: a fésülés 0 ütközéssel megy (a mainen 25, az ágon 519 változott fájl, közös 2); szabályos PR-címmel a futtató 3 HIBÁT ad, mind az E56 lap-hibaszám kapué. Ebből kettő (F1, F3) az újraméréssel megszűnik, egy (F6: a mérő és a lapbemenet egy PR-ban) az adat beírása után is megmarad, és a végleges kitolást megállítaná. A helyi teljes kapuban egy további biztos piros van: az F244 egy régi helyőrző-hivatkozás miatt.**

# F241: a kiadás előtti egyetlen nagy PR előpróbája

*Gazda, `claude-opus-5-6` (kért: `claude-opus-5-6`, egyezik), felhős session. alap: a szerkesztő, 2026-12-27: „Mehet mind”; „Lokal, VPS, felhőben menjenek a sessionok”. Függés: main-en kell: semmi; lapot generál: nem; ütközik: nem.*

`scope=ág claude/f241-fesules-eloproba, fej ebbff3448 = c57b68f7c (futólap-ág) + 3dbe96419 (origin/main), közös ős 3cd180cb8 | forras=git merge, git merge-tree, eszkozok/ellenorzes/futtat.py, eszkozok/lap_hibaszam.py, a tesztfájlok külön klónokban | ts=2026-12-27`

Javítás nem készült, kaput nem kerültem meg, semmi nem olvadt be. Ez az ág nem olvasztandó.

## 1. A fésülés

| Kérdés | Mért eredmény |
|---|---|
| Ütközés | 0; kézi feloldás nem kellett |
| Változott fájl a közös ős óta | main 25, ág 519, mindkettő 2 |
| `.github/workflows/ellenorzes.yml` | tartalmilag helyes: a main `teszt_varakozas_or.py` lépése (K28, a bukásfeltételben is) és az ág `folt_kapu.py --javitoreteg` lépése is megvan, két külön CI-jobban |
| `eszkozok/push_elott.py` | tartalmilag helyes: mindkét hívás a saját listájában és a futási részben is áll |
| A kettő együtt | `push_elott.py --ci-egyezes`: RENDBEN |

A #1540 az indítás után, 16:41-kor (UTC) beolvadt; az előpróba már ezt a maint tartalmazza.

**A main 25 fájlja közül egy sem lapbemenet és egy sem mérő** (az E56 saját besorolásával mérve). A main mai állapotának befésülése tehát a kész lapmérést nem avítja el. Újabb main-állapotra ezt újra kell mérni.

## 2. Kapuk

### 2.1 A futtató az 519 változott fájlra

| HIBA | Az adathiányból jön? | Mi szünteti meg |
|---|---|---|
| E16: a PR címe nem `[ELLENŐRZŐ]` kezdetű | nem | a cím; szabályos címmel újrafuttatva eltűnt |
| E56 F1: a lapmérés elavult (a mért fej `a5e02be`) | részben: ma is piros, és csak a beírt adaton érdemes mérni | `lap_hibaszam.py --generalj`, `--meres`, a tábla commitja |
| E56 F3: a mérő az alap óta változott, nincs alap-újramérés | nem | `lap_hibaszam.py --alap-ujramer`, a fájl commitja |
| **E56 F6: ugyanaz a diff írja a mérőt és a lapbemenetet** | **nem** | döntés kell, l. 3. |

A többi szabály 0 HIBA, az E26 (számok, helyőrzők) is.

### 2.2 A CI többi lépése az összefésült fán

| Lépés | Eredmény |
|---|---|
| a bukó tesztlista (`push_elott.py` `STATIKUS_HIVASOK`, 66 hívás) | 66 zöld |
| ebből `adatvedelem_tesztek.py` | zöld a CI módjában (`GITHUB_ACTIONS=true`, 513 mp); a Sefaria-archívum nélkül 3061 idézet szövege nincs ellenőrizve |
| F217 generált nézetek | 0-s kód, de mind a kilenc lap befagyasztott, ezért lapot nem generál |
| hash-őr, kis kapuk, E18, ismert bukások két listája, sablon-osztálykapu | zöld; a hash-őr munka módban 39 eltérést jelez, kiadási módban ezek buknak |
| javítóréteg-kapu | figyelmeztető mód, 109 lelet |

A #1532 CI-jében az adatvédelem lépése nem futott le, mert a job már az E18-nál elbukott. Ez az első mérés róla a main mellett.

### 2.3 Csak a helyi teljes kapuban: F244

A `helyorzo_atiras.py` a `naplok/F241_KI23_18_jelentes.md` két sorában a `DT-F131z` helyőrzőt átírja, <!-- szamkiosztas-kihagy --> és a commitig HIBÁT ad. A csere rontana: a „`DT-F131z` → DT445” mondatból „DT445 → DT445” lenne. <!-- szamkiosztas-kihagy --> A két sor idézet, ezért a `szamkiosztas-kihagy` jelölés való rájuk, nem az átírás. A futólap részleges kapuja ezt nem látta, mert az alapja `a67097356` volt, nem a main.

### 2.4 A nem lapgen tesztek a mainhez mérve

Az összefésült fán a CI-listán kívüli, nem lapgen tesztfájlok is lefutottak (141 fájl; a 142. az ágon törölt). A bukókat a mainen is lemértem, és a bukó esetek nevét vetettem össze, nem csak a kilépési kódot. Ezek egyike sem fut a CI-ben.

**Új piros a mainhez képest: 4 fájl. Egyikről sem igazolható, hogy a beírt adat hiányából jön.**

| Fájl | Összefésült fa | main | Ok |
|---|---|---|---|
| `illesztes/teszt_illesztes.py` | 5 | 0 | **nem adathiány:** a `minta/h7451_vers_jelentes.tsv` tesztmintából hiányzik az ágon bevezetett `szakasz_sorszam` oszlop (`KeyError`); az éles táblában megvan. A KI23.9 átadója (`bdb_pr/atado.md`) nyitottként sorolja |
| `teszt_visszhang.py` | 2 | 0 | **nem adathiány:** a már beírt versszámjavítás (KI23.13) a 4Móz 26:1 héber versét 25:19-re tette, ezért a targumi megfeleltetésből kiesik. Próba: a mainbeli sorral a teszt zöld. A naplókban nem találtam róla említést. Hogy az adat vagy a kinyerő hibás-e, **tartalmi kérdés**, nem döntöttem el |
| `adatmero/teszt_adatmero.py` | 14 | 0 | elavult kézi sorok és két, a regiszterből hiányzó ok; az `F241_MEROK_BDB_jelentes.md` ugyanennyit mért. Hogy a beírás megszünteti-e, nem mért |
| `elszamolas/teszt_elszamolas.py` | 4 | 1 | várt: minden adatírásnál bukik, ezért szándékosan nincs a CI-ben (`adatvedelem_tesztek.py`) |

- **A beírt adat hiányából eredő, igazolt piros: 0 a tesztekben, és egy részben a kapukban (E56 F1).** Az indítás feltevése („több kapu szükségszerűen piros”) a foltsor ágára igaz, a futólap-ágra nem: ott a beírást váró kód még nincs fent.
- Mindkét fán azonos bukás: 25 fájl (hiányzó `pardes.db`, windowsos út, régi várt érték); ezt a PR nem rontja.
- A `teszt_zarolista.py` a felhős gép commit-aláírója miatt bukott; aláírás nélkül zöld. A `teszt_heber_sorrend_lefedes.py`-t az ág törölte.

## 3. Ami a végén megállítaná: az F6

A `ZAROMERES.md` 7. pontja szerint az F6 „a mainhez mérve értendő, és ott nem teljesül” (kapitányi döntés, 2026-12-27). **A mérés ennek ellentmond:** a mainhez mérve is teljesül. Két forrása van:

- **ma:** az `eszkozok/ki16_szamlalo/adat.py`, amelyet a `b08b0ca22` módosított;
- **a főpróba után még kettő:** az `elo` lépés felveszi a `2b8a8cf02` commitot, amely a `naplok/KI16_meres/` alá két új fájlt tesz (`KI16_7_1355_besorolas.tsv`, `KI16_7_1355_osszefoglalo.md`). Az E56 ezt a mappát is mérőnek veszi (mindkettőre lemérve).

A `foproba.py kitol` a teljes kaput futtatja, és piros kapunál nem tol ki.

| Út | Mérve | Ára |
|---|---|---|
| A) az `eszkozok/ki16_szamlalo/` a végleges PR-ban a main szerinti marad, a módosítása a kiadás után megy; a két naplófájl a `naplok/KI16_meres/` mappán kívülre kerül | a mai fán az F6 megszűnik, a mérő tesztje zöld (58), az F1 és az F3 marad; a két fájl áthelyezése nincs kipróbálva | egy visszaállító és egy áthelyező commit, a hivatkozásokkal; az `--epit-l11` alapforrása a törölt táblára mutat, ezért addig csak `--forras` megadásával futtatható |
| B) a mérő és a két naplófájl külön PR-ban, előbb a mainre (a kapu saját kijárata) | a mérő tesztje a mainen is zöld (59) | a mainen is friss lapmérés és alap-újramérés kell hozzá (F1, F3), a kiadás előtt |
| C) egyszeri kivétel az F6 alól | – | kapulazítás; nem javaslom |

**Javaslat: A.** A végén kevesebb mérést kér, és a mérő mai működését nem érinti: a módosítás a lista újraépítésének hibaüzeneteiről szól. A döntés a kapitányé vagy a szerkesztőé; én nem választottam.

## 4. A végleges PR előtt, sorrendben

1. **Döntés az F6-ról** (3. pont). Az A út commitjai is csak a `proza` zárása után jöhet: előtte az `elo` lépés őre (2. sor) megállna rajta.
2. **A maint a főpróba előtt nem szabad befésülni.** Az `elo` lépés megáll, ha a `99f624faf` óta a `foproba/` mappán kívül bármi változott; a main 25 fájlja mind ilyen. Ezért ez az előpróba-ág sem lehet a főpróba alapja.
3. A főpróba lánca (`elo` … `proza`) a VPS-en. A felhőből nem futtatható: öt rögzített commit nincs a GitHubon (`73149d5a8`, `f5036b9fc`, `6485141de`, `529ff7994`, `63ed8f5e1`).
4. A `proza` zárása után, a `kitol` előtt: az `origin/main` befésülése. A `kitol` ezt a kód szerint megengedi; futtatva nincs.
5. A két `DT-F131z` sor jelölése (2.3), a `teszt_illesztes.py` mintájának pótlása és a 4Móz 26:1 megítélése (2.4). <!-- szamkiosztas-kihagy -->
6. Zárómérés: `--generalj`, `--meres`, `--alap-ujramer`, a táblák commitja. Utána lapbemenet már nem változhat, különben az F1 újra piros.
7. `foproba.py kitol --munka $M --pr-cim "[ELLENŐRZŐ] F241: …"`. Cím nélkül az E16 megállítja.
8. A mainhez mért `git merge-tree` közvetlenül a merge előtt; ha a main közben lapbemenetet kapott, vissza a 6. ponthoz.

## 5. Nyitott PR-ok

| PR | Ütközés az összefésült fával | Mehet előbb? |
|---|---|---|
| #1540 | – | már bent van |
| #1536 (döntések, terv) | nincs; lapbemenetet nem ír, E56 0 | technikailag igen; a leírása szerint a kapitány dönt róla |
| **#1537** (E26 és `merge_kesz.py`) | nincs; E56 0 | **ne**: a végleges PR-t mérő kaput írja át, és a saját leírása is a két lap kiadása utánra teszi |
| #1541 (`/takaritas`) | nincs; E56 0; CI zöld | igen |

A kérdezetteken túl: a #1525 és a #1510 a főpróba bemenete, önállóan ne menjen a mainre (a mainnel ütköznek, a végleges lánc viszi őket). A #1355, a #1349 és a #998 az összefésült fával is ütközik (12, 4 és 8 fájl), ezért a végleges PR előtt szintén ne.

## 6. Nem ellenőrzött

- A beírt adat állapota: ez az előpróba a beírás nélküli ágon futott. Az adat beírása új pirosat hozhat, ezt innen nem lehet mérni.
- A lapgen-tesztek, a lapgenerálás, a helylista-kapu (F282) és az olvasó-szerver tesztjei (nincs `pardes.db`).
- A `push_elott.py --teljes` egyben; a lépései külön futottak. A `gitleaks` nem futott.
- A `foproba.py kitol` a main befésülése után; csak a kódját olvastam.
- Az öt, GitHubon nem lévő commit: ütköznek-e a mainnel, és írnak-e további mérőfájlt (F6). A letölthető szálak közül mért öt (A, jelölés, nyolcadik lista, lapgátak, a foltsor távoli feje) nem érinti a main 25 fájlját.
- Független ellenőr ezt nem nézte.

## 7. Átadás

A feladat itt lezárul, utód nem kell hozzá. A kontextusőr a 300 ezres jelzést a mérések végén adta; utána új lépés nem indult. Háttérfolyamat nem maradt, a mérőklónok a session ideiglenes mappájában álltak. Ami a kapitányra vár: a 3. pont döntése, és a 4. pont 2. sora a főpróba indítása előtt.
