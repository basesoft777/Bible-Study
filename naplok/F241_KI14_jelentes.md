# F241-KI14: egyszeri friss lap a HAMART-001-re és az ISTENTISZT-001-re (2026-12-21)

**Mért lelet:** a három lap (HAMART-001, ISTENTISZT-001 és a TEREMT-001 regressziós próbaként) a rögzített `743417bc8` main-fejen, egy gépsor-futásban generálva, laponként 0-s kilépési kóddal. Kiadási módban mindhárom lap a GK-27-en BUKIK; ez az egyetlen BUKÁS, és várt volt. A korábbi B-ok (HAMART-001, 2 TEREMT-002-hely) megszűntek: 0 motívumazonosító-találat. A D23-számlálók a két lapon 0-t adnak. A D20-számlálók közül a `szotari_jel` 5 helyet talál (HAMART 3, ISTENTISZT 2), a többi 0. A KI5 két kapuja közül a bemenet-teljesség 0-t ad. **Az üres szakasz kapu 6 HIBA-t ad (laponként 3), így a mérce ezen a ponton nem teljesül.** Olvasásom szerint mind a 6 a kapu álpozitívja (4. szakasz); a döntés a kapitányé.

*Gazda: claude-opus-5-5 (a modell-ellenőrzés egyezett). Ág: `claude/f241-ki14`. A lapgen csak a VPS-en futott (biblialex-vps, leválasztott munkafa `~/wt-ki14` a `743417bc8`-en, `gepsor.py futtat --kizarolagos`); a helyi gépen nem futott. Kódot és adatot ez a lépés nem írt, a diff csak ez a napló.*

**Alap:** a szerkesztő, 2026-12-19: „Igen, elfogadom” (D40); 2026-12-21: „mehet, indítsd a KI14-gazdát”; a kiadási módú futásra és a TEREMT-próbára 2026-12-20: „Igen, mindhárom” (mind a kapitány továbbításában).

Proveniencia: scope=HAMART-001, ISTENTISZT-001, TEREMT-001 (+ ANTROP-001 csak a D20-lapméréshez) | forras=VPS `~/wt-ki14` @ 743417bc8470dc12cccae1b265e5a9ed3da1caf0; `lapgen_gyors_proba.py`, `kiadas_meres.py` (a 2026-12-13-i felmérés szkriptje, változatlanul), `d23_szamlalok.py --elonezet`, `hibaok_szamlalo.py --lap-kimenet`, `ures_szakasz.py --kapu`, `bemenet_teljesseg.py` | ts=2026-12-21T08:50–09:00 (VPS-idő, CET).

## 1. A lap helye

A lapok helye a VPS-en `~/.pardes/ki14/lap/lexikon/` (a 218a szerint a repón kívül), a helyi másolat `D:\Claude\scratch-ki14\`. A futás naplója a VPS-en `~/ki14/futas.log`, a nyers mérések a `~/.pardes/ki14/` alatt: `talalatok.tsv`, `kiadas/meres.json`, `d23.json`, `hibaok.tsv`.

| Lap | sor | sha256 |
|---|---|---|
| HAMART-001_TUDOMANYOS.md | 3292 | `236aec7baae8656e87c57456d414508a726a05dfe4675b70b710d2f69d490b51` |
| HAMART-001_KIZARASOK.md | 480 | `a81069a550ea09420891137c635cd0c9d3ffc3dc1c75d9d2b5f403e438bfa36c` |
| ISTENTISZT-001_TUDOMANYOS.md | 1641 | `6d96c131221f01366dd1bdb21d805425ee3bbcceec21b7a35da74b4899bc0947` |
| ISTENTISZT-001_KIZARASOK.md | 307 | `28c668f673bc3712157b5228da5a21f71120208e2e90bcd487d7c7dd1b47e937` |
| TEREMT-001_TUDOMANYOS.md | 1331 | `0c1cdc56eafa1ef11ca69d8eb33908f5cdd448179ce69b282102fcf8c303e940` |
| TEREMT-001_KIZARASOK.md | 86 | `1f7b5fee205c44bf9d43bf12db4a5dc7ea6b842a56699fba476af385b7225be3` |

Generálási idő: TEREMT 37,2 mp, HAMART 40,6 mp, ISTENTISZT 31,7 mp. A teljes futás 129 mp, várakozás nélkül (a gép sora üres volt).

**A 2026-12-19-i friss laphoz mérve** (`~/.pardes/f241_kiadas_hamart_ist/`) a HAMART-001-en 27 sor változott (3292 → 3292 sor), az ISTENTISZT-001-en 20 sor ment ki és 28 jött be (1633 → 1641). Ez a KI7–KI12 lapi hatása, a KI15 diff-alapú olvasásának bemenete.

## 2. Kiadási mód (`fo.lap_keszit`, `Mod.KIADAS`)

| Lap | munka mód | nyersjel | motívumazonosító | ismétlés (figyelmeztetés) | kiadási mód |
|---|---|---|---|---|---|
| TEREMT-001 | rendben | 0 | 0 | 23 | BUKÁS: GK-27, nincs érvényes átnézés-sor (273564b04934) |
| HAMART-001 | rendben | 0 | **0** (12-13: 2) | 101 | BUKÁS: GK-27, nincs érvényes átnézés-sor (bb495db47586) |
| ISTENTISZT-001 | rendben | 0 | 0 | 29 | BUKÁS: GK-27, változás a jóváhagyott ee33a8608b71 óta (DT933 (1)) |

- **A GK-27 várt** (a mérce szerint). A kódban sorrendben az első BUKÁS; a mögötte álló kapuk (a nyersjel, a kriterium- és a munkaszó-kapu, a motívumazonosító) munka módban mindhárom lapon tiszták. A GK-27 után tehát nincs további BUKÁS. A GK-27 a C5-é (az átnézés-sor a szerkesztői nézés után); a KI16 családlistáján ok-sorként áll, kódjavítást nem kér.
- **A B ok (TEREMT-002 nyers azonosítója, HAMART-001, 2 hely) megszűnt:** a `motivum_id` 0, a D23 `MOTIVUM-HIV-AZONOSITO` a lapon 0.
- Az ismétlés-figyelmeztetések száma (23 / 101 / 29) betűre azonos a 2026-12-13-i felméréssel; ezek nem buktatnak.

## 3. A TEREMT-001 regressziós próbája

- **A kiadott lapfájlok nem változtak:** a `lexikon/{TEREMT,HAMART,ISTENTISZT}-001_TUDOMANYOS.md`-n 2026-12-12 óta nincs commit, a VPS-munkafa a futás után tiszta (`git status`: 0 sor), a generátor repón kívülre írt.
- **A kiadási mód kimenetele azonos a 2026-12-13-ival:** GK-27, nyersjel 0, motívumazonosító 0, ismétlés 23.
- **A hibafajta-kapu a TEREMT-en:** 1 SZAMKEZDET (`d13.bent.miert.egy`) és 1 SZAM_EGYEZTETES (`s8.lelet.egy.nyitott`). A két lapon ugyanez a két sablonkulcs-család áll, betűre ugyanazokkal a találatokkal, mint a 2026-12-19-i friss futásban (HAMART 1 + 3, ISTENTISZT 1 + 2): ismert, változatlan.
- **A `lapgen_gyors_proba.py` kilépési kódja 1.** Ennek két oka van, és egyik sem regresszió. (a) A fenti ismert hibafajta-találatok. (b) Az `--osszevet` ELTÉR-je: a repó `lexikon/` lapjai a régi generátor kimenetei (pl. TEREMT 910 sor az új 1331-ével szemben), a KIZARASOK- és a naplófájl ott nincs. A lapok generálása laponként 0-val lépett ki.
- **A D23 `LAPON-BELUL-ELLENTMOND`** a TEREMT-en 1 találatot ad (896. sor). Az ok név szerint nyitott, a `hibaokok.tsv` `utana` értéke 1, vagyis nem új; a két lapon 0.

## 4. A KI5 két kapuja a két lapon

- **Bemenet-teljesség (`bemenet_teljesseg.py`): 0 HIBA a két lapon.** A HAMART-001 minden kötelező bemenete `rendben`; az ISTENTISZT-001-nél két `kivétel` áll (B67, B50), a HAMART-001-nél egy (B50), a többi `rendben`. A teljes repóra a kapu 23 HIBA-t ad, de mind más motívumon: ANTROP-001, ALVIL-001, TEREMT-001, TEREMT-002.
- **Üres szakasz (`ures_szakasz.py --kapu`): 6 HIBA, a mérce ezen a ponton NEM teljesül.**

| Lap | sor | szakasz |
|---|---|---|
| HAMART-001 | 114 | 1.1. A keresés tárgya |
| HAMART-001 | 1273 | 4.7. Versenkénti jelentés (görög) |
| HAMART-001 | 2127 | 4.8. Versenkénti jelentés (héber) |
| ISTENTISZT-001 | 114 | 1.1. A keresés tárgya |
| ISTENTISZT-001 | 624 | 4.7. Versenkénti jelentés (görög) |
| ISTENTISZT-001 | 995 | 4.8. Versenkénti jelentés (héber) |

  Olvasásom szerint mind a 6 álpozitív. A szakaszok nem üresek. Az 1.1 adatot hordozó bekezdés: hivatkozás, 8 héber szó, 5 görög szó, 3 szópár. A 4.7/4.8 szavanként egy sort hoz Stronggal, helyszámmal és szó-lap-linkkel. A kapu ezeket a sorokat azért veszi bevezetőnek, mert sablonmondatból állnak. Ez a KI5-jelentés E6-tétele („Az adatot hordozó sablonok bevezetőnek számítanak”, `naplok/F241_ket_kapu_jelentes.md`), amely akkor „ma 0 eset” volt. A kapu figyelmeztető módban fut, a lapgent nem állítja meg. **A kaput nem javítottam**: hatókörön kívül esik, és a mérce változtatása a szerkesztőé. Javaslat: a KI16 generátor-/kapucsomagjába mint `ures_szakasz` álpozitív-ok (adathordozó sablonsor), vagy a mérce szerkesztői pontosítása. A döntés a kapitányé.

## 5. A D20/D23 számlálók a lapokon

- **`d23_szamlalok.py --elonezet` (a 9 ok):** a két lapon minden ok 0. A TEREMT-en a `LAPON-BELUL-ELLENTMOND` 1 (l. 3.). A `VERSSZAM-ELIRAS-IDEZET` táblaszáma 1, a lapon 0 (név szerint nyitott: H7121 Hós 4:4).
- **`hibaok_szamlalo.py --lap-kimenet`:** a lapmérés a négy egyeztetett előnézetet kéri, ezért az ANTROP-001 is generálódott. Ez egy második, 37 mp-es gépsor-futás volt ugyanazon a fejen, csak a számláló kedvéért; a KI14 lapjai ezzel nem változtak. Lapon nem 0 egyetlen ok maradt:
  - **`szotari_jel`: lap 9, ebből a két lapon 5**, név szerint: HAMART-001 1561. sor „We” ×3 (az Ámós 5:12, a Hós 4:8 és az 1Móz 4:7 BDB-szövegében: „We Kl. Proph.”, „vö. We”, „l. We Prol.”); ISTENTISZT-001 831. sor „Jastr” ×1 és „Dy” ×1. Az ok a `hibaokok.tsv`-ben `kesz` (tábla 0), a lapon mégis feloldatlan rövidítés áll. **→ KI16 családlista** (adat- vagy megjelenítési réteg; a lánc mentén a KI15/KI16 igazolja).
  - Minden más ok lapszáma 0 vagy nem lapmért (`pontcim` 681 jelölt, a pontcim-lapjelölt 0; `sece_homonim` tábla 1, lap nem mért; a `BDB-GLOSSZA-ELSO-ALANY` tábla 31).

## 6. A kapitányi kiegészítés tételei (D51, a kiadás-gazda átadója 2. pont)

**Számláló-valódiak a két lapon, okonként**, a 2026-12-20-i mérő TSV-k (`naplok/K54_meres/*__2026-12-20.tsv`) VALÓDI/MEGTALÁLT tételei, a friss lap szövegén keresve (szkript: `D:\Claude\scratch-ki14\valodiak.py`, `metszet.py`):

| Ok | igazolt valódi a mintában | ebből a két lapon | megjegyzés |
|---|---|---|---|
| BDB-GLOSSZA-ELSO-ALANY | 12 (a teljes, 31-es listából) | **0** | a 12 Strong egyike sem áll a két lapon |
| SECE-HEBER-BETUCSERE | 3 (20-as minta) | **0** | G3860, G0114, G4863 nincs a lapon. A teljes számlálólistából (171 nyitott sor) 35 sor G-száma áll a lapon (HAMART 20, ISTENTISZT 15), de egyiknél sem áll egy sorban a G-szám mellett a SECE-héber alak: a lapon látható betűcsere-hely 0 |
| BDB-HIVATKOZAS-STRONG-NINCS | 3 VALÓDI + 3 MEGTALÁLT (H5221) | **0** | A teljes listából (7184) 114 találat Strongja áll a lapon (HAMART 48, ISTENTISZT 66; a terv 3.8-as mérése 70 + 124 volt). Ebből **14** helynél a hivatkozott hely szövege is a lapon áll, ezek név szerint jelöltek, nem ellenőrzöttek: HAMART H0127 1Móz 22:18, H0127 1Móz 26:4, H2403 3Móz 5:1, H2403 Ézs 1:18, H2555 Zsolt 18:3, H6440 Mik 1:13, H6895 Jer 51:2, H7324 Zsolt 35:8, H7451 1Krón 2:8, H7451 2Móz 11:2, H7843 5Móz 4:28, H8074 Jer 2:19; ISTENTISZT H2142 2Móz 20:2, H8034 Náh 1:2. A minta pontossága 3/20, ezért a 14-ből várhatóan kevés valódi. **→ KI15 (forrás-igazolás) / KI16**; a kiadási feltétel a szerkesztőé (terv 3.8) |

- **A 16 Károli-álnegatív (N320) a friss lapon: 0 látható hibahely.** A 16 alakból egyetlen áll a lapon, a „lánczot” (HAMART-001 528. sor), de az az Ez 7:23 Károli-idézete („Készítsd a lánczot…”), nem szótári alak. Megegyezik az előd mérésével.
- **G0332 („tisztán bibliai és egyházi szó”): a két lapon nem áll** (sem a G0332, sem a „tisztán bibliai”, sem az „egyházi szó”), ezért kézi címke nem kell.

## 7. A KI16 családlistájára menő tételek (D51)

1. GK-27 (mindhárom lap): ok-sor, a C5-é; kódot nem kér.
2. `szotari_jel` 5 hely a két lapon (5. szakasz).
3. `ures_szakasz` álpozitív, 6 hely (4. szakasz), ha a kapitány így dönt.
4. BDB-HIVATKOZAS-STRONG-NINCS: 14 név szerinti jelölt (6. szakasz), a KI15 forrás-igazolása után.
5. Ismert, nem új: a hibafajta-kapu SZAMKEZDET + SZAM_EGYEZTETES (HAMART 1 + 3, ISTENTISZT 1 + 2), változatlan a 12-19-i futáshoz képest.

## 8. Eltérés a menettől

- Kódolás nem volt, ezért alágens sem futott. A szkriptek csak olvasnak, és a repón kívül állnak.
- Két gépsor-futás volt egy helyett: a második (ANTROP-001, 37 mp) csak a `hibaok_szamlalo.py` négylapos előnézet-feltétele miatt kellett. A KI14 két lapja és a TEREMT egy futásban készült.
- Az ellenőrzés kockázat szerint (D44): a diff csak napló, ezért csak CI és gépi kapuk.
