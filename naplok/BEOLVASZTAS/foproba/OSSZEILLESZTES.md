# Az összes kész bemenet a futólap ágán (F241-KI23.26, claude-opus-5-6, 2026-12-27)

**Mért lelet: a futólap minden kész bemenete egy ágon áll, `foproba.py fejek`: besorolatlan 0; a kódcommitok és a foltok a lépések sorrendjében mind felmennek (hiba 0). Az `ismert` lépés a H8104-gyel végigment: 27 csere, 10 cella, 0 elutasított, hét napló utómérése két módban RENDBEN, visszajátszása EGYEZIK. Két előre nem látott megállást találtam, mindkettő javítva: a négy szám mérője a TBESG-soron, az olvasói kapu a H8034 egy sorának régi ujjlenyomatán. A lapgátak ága még hiányzik; a teljes száraz menet nem futott.**

`scope=a futólap-ág bemenetei; az ismert, a jeloles és a proza lépés írása, az ismert mérése eldobható VPS-klónon | forras=foproba.py, teszt_beirok.py, allapot.py, zarolista.py --bdb-olvaso, negy.py | ts=2026-12-27`

## 1. Átvezetett bemenetek
| Szál | Fej | Hol áll |
|---|---|---|
| foltsor | `73149d5a8`, 38 commit | csak a VPS repójában (helyi ág) |
| adat-okok | `6485141de` (a foltsor ágán); a négy lista sorszáma és a záró sorok változatlanok, a `csere.tsv` 34 sora tér el a DT564 miatt; a `karoli_halo_regi.tsv` újraszámolva bájtra a régi | ugyanott |
| nyolcadik lista | `31fa0105a` és az `utofolt/ismert_osszeillesztes.patch` | távoli ág; a folt ezen az ágon |
| olvasói kapu | `f5036b9fc`; `63ed8f5e1` és `f5036b9fc` az `elo` lépésben, `529ff7994` (H9004) a `jeloles` kódjával, az adat előtt | csak a VPS repójában |
| lapgátak | nincs még fej (`VART_LAPGATAK`) | a felvétele: `FUTOLAP.md` 6. pont 1. |

**A nyolcadik lista bővítése folt, nem új commit az ő ágán:** a `bemenetek.tsv` új `folt` oszlopa a rögzített fej fájára tesz egy foltot, és minden bájt-összevetés ehhez a fához mér. A lista gazdájának ága így érintetlen.

## 2. A kapitányi döntések
| Döntés | Hol valósul meg |
|---|---|
| H8104 pótlása | az `ismert_szotar` lista 11 új sora (`szotar_keszit.py`); a két cella végső szövege bájtra a jóváhagyott `h8104_javaslat.tsv`-é, különben a készítő megáll. A tábla `eredet` és `megjegyzes` mezője nem változik: a láncban ezt a napló hordozza |
| a két angol címke (K08, K13) | a soros listán, `ismert_lap`: 15 új sor, 15 fájl; a `kodkonyv_javaslat.tsv` megszűnt |
| 138. sor | a sablonsor és a kódfolt: „(a szó {i}. szócikke a {n} közül)” |
| DT749 | `utofolt/bdb_jp_kezi_dt749.patch`, a rögzített címkefolt után; a szám forrása az `adat/szamkiosztas_naplo.tsv` 740. sora (2026-11-11) |
| H6307 kivétele | a foltsor `jel_kivetelek.patch`-e szó szerint, a jellista után |
| E56 F6 | `ZAROMERES.md` 7.: a mainhez mérve értendő; a gyűjtőághoz mérve várt, nem hiba |
| az 1. és a 15. pont | változatlan |

Döntéssor: DT-F241isme (a nyolcadik lista döntésfájljában, a folttal).

## 3. Két lelet, amely az éles menetet megállította volna
1. **A négy szám az `ismert` lépésben.** Az azonossági mérőnek nincs mérője a TBESG fordítás-soraihoz, ezért az egész lánc „SÉRÜL” volt, szám nélkül. A `negy.py` a G1093 sorát kiveszi, és a cellát közvetlenül méri (az alap cellája a cserével = a mai cella). Mért eredmény: angol 16/16, magyar 16/16, cikk 4/4, olvasó 25/25, TBESG-cella 1/1. A közös mérőhöz (`eszkozok/azonossag`) nem nyúltam; a zárólista saját hívása erre a láncra ma is megállna.
2. **H8034 az olvasói kapun (átnézésre).** A `jeloles` 74 hivatkozásos, VÁRT ítéletű jelzésének új az ujjlenyomata (`d0bbfb63fd1ab330` → `b58b0c7a740c2b32`), mert a nyolcadik lista ugyanezt a bekezdést javítja. A régi és az új bekezdéspárt szavanként összevetettem: csak a 191., a 193. és a 195. sor elfogadott cseréi térnek el, a jelzés száma ugyanaz. Az ítéletet ezért átvittem; új ítélet nem készült.

A H8104 pótlása utáni jelzés ujjlenyomata a mérésen is `66f7d382102cd89d`, ahogy a javaslat előre jelezte; az `ismert` lépésben a szó nem jelez. A 354 jelzésből új 0, nem jelentkező listasor 0. A lista két sora és a hozzá tartozó teszt egy foltban áll (`utofolt/olvaso_ismert_h8104.patch`).

## 4. Várt számok és lenyomatok
- `vart.tsv`: `ismert_szotar` 27 csere, 10 cella; `ismert_lap` 29 csere, 15 új sor, 1 mondat, 1 új fájl, 15 fájl. Az adat-okok sorai az új fejen változatlanok.
- `vart_allapot_futolap.tsv`: az `ismert` 27 táblája és a `jeloles` öt megváltozó sora. Az `elo` lépés a `VART_ALLAPOT.tsv`-be fűzi.
- **Keresztpróba:** a H8104 sorait a pótlás előtti állapotra visszacserélve a nyolcadik lista gazdájának mind a 17 + 17 lenyomata kijön. Tehát a bővítés a táblákban csak a H8104 sorait változtatta. A jelölés 710 jel.

## 5. Köztes push helyett mentés
A `zaras` eddig minden lépés után kapu nélkül tolt ki: a VPS-en nincs push előtti git-horog. Most a lépés zárása a láncot egy git bundle-ba menti (`<munka>/mentes.bundle`; a próbán 24 MB). Push egyetlen helyen van, a `foproba.py kitol` módban: lezárt lánc, tiszta fa, zöld teljes kapu (`push_elott.py --teljes`); piros kapunál nem tol ki.

## 6. A teljes száraz menet
```
cd ~/wt-f241-foproba-futolap && nohup bash naplok/BEOLVASZTAS/foproba/szaraz_menet.sh ~/.pardes/f241_szaraz > /dev/null 2>&1 &
```
Eldobható klón, tiltott push, lépésenként egy hely a gép sorában; napló: `~/.pardes/f241_szaraz/menet.log`. Az ítéletek helyén kimondott próbaérték áll (`--probaitelet`), a mért minőségőr-párok a `munka/parok_uj.tsv`-be kerülnek. **9 GB szabad hely kell hozzá**, ma ennél kevesebb van.

## 7. Próbák
| Próba | Eredmény |
|---|---|
| `foproba.py fejek` a commitolt fejen | 0-s kód; foltsor 38/38, olvasói kapu 3/3, besorolatlan 0; 26 adatfolt mind megvan |
| minden kódcommit és folt a lépések sorrendjében, adatbeírás nélkül | hiba 0 |
| `elo` végig, a valós minőségőrrel, a jóváhagyott kilenc párral | KÉSZ; új pár nincs; 12 perc |
| `ismert` írása | 27 csere, 10 cella, 0 elutasított; 2 soros csere |
| `ismert` mérése: utómérés két módban, visszajátszás (`ismert_szotar`, `thayer`, `bdb_igehely`, `bdb_pr`, `ki23_7j`, `ki23_7k`, `ki16_7`) | 7 × 2 RENDBEN, 7 EGYEZIK; 37 perc |
| `ismert`: olvasói összevetés, lenyomat | új jelzés 0; 27 tábla, eltérő 0 |
| `jeloles` írása, olvasói összevetés | 710 jel; 354 ismert, új 0; `teszt_bdb_folytatas.py` és a régi oszlopok tesztje zöld |
| `proza` írása próbaítélettel | mindkét fél a várt záró sorral; 63 állítás vár valódi újraolvasásra; `egyesit.py --konyv Ézs` rendben |
| `teszt_beirok.py` | 18/18 zöld (öt új: a szál foltja, a várt állapot, köztes push nincs, `kitol`, próbaítélet) |
| `teszt_olvaso_bdb.py`, `teszt_beir_ismert.py` | 8/8 és 5/5 zöld |
| `teszt_f241_ki23_26_ismert.py`, `teszt_resek.py` a próza után | 23/23 zöld |

A saját klónom törölve; más munkamappájához nem nyúltam.

**Részleges kapu:** az eredménye a következő commitban.

## 8. Nem ellenőrzött
- A teljes száraz menet, az `a`, `b`, `c`, `jel` és `adatok` lépés írása az új kódsorral. A próba a foltsor klónjának adat-okok utáni állapotából indult (27/27 lenyomat), ahová a DT749-et kézzel írtam be.
- A `jeloles` teljes utómérése; csak az írás, a lenyomat, az olvasói összevetés és két teszt futott.
- A vak minta, a `rogzit` és a párok gyűjtése az `elo` lépésen túl; a `kitol` csak kis próbarepón.
- Lapgenerálás. Az olvasói kártyákat böngészőben nem néztem.
- A H8104 magyarját és a két angol címkét nem ítéltem meg, csak bájtra átvettem.
- Független ellenőr ezt az összeillesztést nem nézte.

## 9. Nyitott
1. A lapgátak foltjai (`FUTOLAP.md` 6. pont 1.). Az `olvasoi_indoklasok.tsv`-t író folt után a `vart_allapot_futolap.tsv` érintett sorai újramérendők.
2. Hely a VPS-en a száraz menethez (9 GB).
3. A H8034 átvitt ítélete a kapitány átnézésére vár (3. pont 2.).
