# Az összes kész bemenet a futólap ágán (F241-KI23.26, claude-opus-5-6, 2026-12-27)

**Mért lelet: a futólap minden bemenete egy ágon áll, a lapgátak foltjaival együtt; `foproba.py fejek`: besorolatlan 0; a kódcommitok és a foltok a lépések sorrendjében mind felmennek (hiba 0). Az `ismert` lépés a H8104-gyel végigment: 27 csere, 10 cella, 0 elutasított, hét napló utómérése két módban RENDBEN, visszajátszása EGYEZIK. Két előre nem látott megállást találtam, mindkettő javítva: a négy szám mérője a TBESG-soron, az olvasói kapu a H8034 egy sorának régi ujjlenyomatán. A beírások négy bukó lapgen-tesztje javítva. A teljes száraz menet nem futott.**

`scope=a futólap-ág bemenetei; az ismert, a jeloles és a proza lépés írása, az ismert mérése eldobható VPS-klónon | forras=foproba.py, teszt_beirok.py, allapot.py, zarolista.py --bdb-olvaso, negy.py | ts=2026-12-27`

## 1. Átvezetett bemenetek
| Szál | Fej | Hol áll |
|---|---|---|
| foltsor | `73149d5a8`, 38 commit | csak a VPS repójában (helyi ág) |
| adat-okok | `6485141de` (a foltsor ágán); a négy lista sorszáma és a záró sorok változatlanok, a `csere.tsv` 34 sora tér el a DT564 miatt; a `karoli_halo_regi.tsv` újraszámolva bájtra a régi | ugyanott |
| nyolcadik lista | `31fa0105a` és az `utofolt/ismert_osszeillesztes.patch` | távoli ág; a folt ezen az ágon |
| olvasói kapu | `f5036b9fc`; `63ed8f5e1` és `f5036b9fc` az `elo` lépésben, `529ff7994` (H9004) a `jeloles` kódjával, az adat előtt | csak a VPS repójában |
| lapgátak | `320d429d8`, 3 commit (4. pont) | távoli ág |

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

A döntéssor a nyolcadik lista döntésfájljában áll, a folttal. A 4.9 szerkesztői döntésének sora külön fájl (`dontesek/uj/f241-foproba-futolap.md`): az `elo` lépés teszi be (`utofolt/dontes_futolap.patch`), mint minden más szál döntésfájlját. Magán a futólap-ágon nem állhat, mert a döntésfájl lapbemenet: a kapu (E56) a lapok újramérését kérné, és az csak a beírt adaton lehet kész.

## 3. Két lelet, amely az éles menetet megállította volna
1. **A négy szám az `ismert` lépésben.** Az azonossági mérőnek nincs mérője a TBESG fordítás-soraihoz, ezért az egész lánc „SÉRÜL” volt, szám nélkül. A `negy.py` a G1093 sorát kiveszi, és a cellát közvetlenül méri (az alap cellája a cserével = a mai cella). Mért eredmény: angol 16/16, magyar 16/16, cikk 4/4, olvasó 25/25, TBESG-cella 1/1. A közös mérőhöz (`eszkozok/azonossag`) nem nyúltam; a zárólista saját hívása erre a láncra ma is megállna.
2. **H8034 az olvasói kapun (átnézésre).** A `jeloles` 74 hivatkozásos, VÁRT ítéletű jelzésének új az ujjlenyomata (`d0bbfb63fd1ab330` → `b58b0c7a740c2b32`), mert a nyolcadik lista ugyanezt a bekezdést javítja. A régi és az új bekezdéspárt szavanként összevetettem: csak a 191., a 193. és a 195. sor elfogadott cseréi térnek el, a jelzés száma ugyanaz. Az ítéletet ezért átvittem; új ítélet nem készült.

A H8104 pótlása utáni jelzés ujjlenyomata a mérésen is `66f7d382102cd89d`, ahogy a javaslat előre jelezte; az `ismert` lépésben a szó nem jelez. A 354 jelzésből új 0, nem jelentkező listasor 0. A lista két sora és a hozzá tartozó teszt egy foltban áll (`utofolt/olvaso_ismert_h8104.patch`).

## 4. A lapgátak és a négy bukó lapgen-teszt
| Folt | Hol | Megjegyzés |
|---|---|---|
| 04, a kiemelés címe | `jel`, az átváltás kódja után | – |
| 01, a TEREMT-másolat | `adatok`, a két kizárási lista után | nem foltként: a meglévő szkript fut, és a kimenete bájtra a folté, különben megáll |
| 02, 06, 03 | `adatok`, a 01 után | a két ALVIL-mondat elfogadva (a kapitány, 2026-12-27) |
| 05, a 4.9 héber sorai | `proza`, a nyolcadik lista foltjai után | elfogadva (a szerkesztő, 2026-12-27: „Igen, kerüljön be”); mérve: a HAMART-001 lapján pontosan a `hamis_helyek_49.tsv` 8 mondatpárja változik, a másik három lapon és a négy kizárási mellékleten 0 sor |

A lapgen-térkép minden kódfolttal egy commitban újul meg. A mért táblák közé a TEREMT-másolat is bekerült (28 tábla); a két olvasói tábla új lenyomata saját mérésből azonos a lapgátak ágáéval.

| Bukó teszt | Megoldás |
|---|---|
| `teszt_szocikkek`, kettő | a saját számlálás a görög szót is a TAGNT-ből számolja. **Tételesen:** a két mintalapon egyetlen ilyen hely van, a κατάρα a Gal 3:13-ban (kétszer), az ἐπικατάρατος sorában; ezt új teszt rögzíti |
| `teszt_dontes` gk21 | 27 → 29 ok, a 242 vers nem változik. **Tételesen:** a „föld gyásza” öt verse egy ok helyett három alatt áll (Jer 14:2, Jóel 1:10; Jer 12:11, Ámós 1:2; Hós 10:5); a teszt a versekre is állít |
| `teszt_szerkezet` gk08a | a Nave-altétel döntéskulcsát a bemeneti réteg rakja össze (`nave.py`, `altetel_kizart`); a kiírt szöveg nem változik |

**A foltsor két ismeretlen okú bukása** (`teszt_dontes` melléklet-szerkezet, `teszt_szotari_nave` gk21): a beírt végállapoton mindkettő zöld, tehát az adat nélküli ág állapotából jöttek.

## 5. Várt számok és lenyomatok
- `vart.tsv`: `ismert_szotar` 27 csere, 10 cella; `ismert_lap` 29 csere, 15 új sor, 1 mondat, 1 új fájl, 15 fájl. Az adat-okok sorai az új fejen változatlanok.
- `vart_allapot_futolap.tsv`: az `ismert` 28 táblája, a `jeloles` megváltozó sorai, az `okok` két olvasói táblája, és a TEREMT-másolat minden lépésben. Az `elo` lépés a `VART_ALLAPOT.tsv`-be fűzi.
- **Keresztpróba:** a H8104 sorait a pótlás előtti állapotra visszacserélve a nyolcadik lista gazdájának mind a 17 + 17 lenyomata kijön. Tehát a bővítés a táblákban csak a H8104 sorait változtatta. A jelölés 710 jel.

## 6. Köztes push helyett mentés
A `zaras` eddig minden lépés után kapu nélkül tolt ki: a VPS-en nincs push előtti git-horog. Most a lépés zárása a láncot egy git bundle-ba menti (`<munka>/mentes.bundle`; a próbán 24 MB). Push egyetlen helyen van, a `foproba.py kitol` módban: lezárt lánc, tiszta fa, zöld teljes kapu (`push_elott.py --teljes`); piros kapunál nem tol ki.

## 7. A teljes száraz menet
```
cd ~/wt-f241-foproba-futolap && nohup bash naplok/BEOLVASZTAS/foproba/szaraz_menet.sh ~/.pardes/f241_szaraz > /dev/null 2>&1 &
```
Eldobható klón, tiltott push, lépésenként egy hely a gép sorában; napló: `~/.pardes/f241_szaraz/menet.log`. Az ítéletek helyén kimondott próbaérték áll (`--probaitelet`), a mért minőségőr-párok a `munka/parok_uj.tsv`-be kerülnek. **9 GB szabad hely kell hozzá.**

## 8. Próbák
| Próba | Eredmény |
|---|---|
| `foproba.py fejek` a commitolt fejen | 0-s kód; foltsor 38/38, olvasói kapu 3/3, lapgátak 3/3, besorolatlan 0; 33 adatfolt mind megvan |
| minden kódcommit és folt a lépések sorrendjében, adatbeírás nélkül | hiba 0 |
| `elo` végig, a valós minőségőrrel, a jóváhagyott kilenc párral | KÉSZ; új pár nincs; 12 perc |
| `ismert` írása | 27 csere, 10 cella, 0 elutasított; 2 soros csere |
| `ismert` mérése: utómérés két módban, visszajátszás (`ismert_szotar`, `thayer`, `bdb_igehely`, `bdb_pr`, `ki23_7j`, `ki23_7k`, `ki16_7`) | 7 × 2 RENDBEN, 7 EGYEZIK; 37 perc |
| `ismert`: olvasói összevetés, lenyomat | új jelzés 0; 27 tábla, eltérő 0 |
| `jeloles` írása, olvasói összevetés | 710 jel; 354 ismert, új 0; `teszt_bdb_folytatas.py` és a régi oszlopok tesztje zöld |
| `proza` írása próbaítélettel | mindkét fél a várt záró sorral; 63 állítás vár valódi újraolvasásra; `egyesit.py --konyv Ézs` rendben |
| `teszt_beirok.py` | 18/18 zöld (öt új: a szál foltja, a várt állapot, köztes push nincs, `kitol`, próbaítélet) |
| lapgen-tesztek a végállapoton, a javított foltokkal | 12 fájl: 250/250 zöld; a 4.9 foltjával újra három fájl: 72/72 zöld |
| `teszt_olvaso_bdb.py`, `teszt_beir_ismert.py` | 8/8 és 5/5 zöld |
| `teszt_f241_ki23_26_ismert.py`, `teszt_resek.py` a próza után | 23/23 zöld |
| lapgenerálás a végállapoton (`lap_hibaszam.py --generalj`) | HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001 elkészült; a többi öt a régi okból nem (`lapgatak/JELENTES.md` 1.) |

A saját klónom törölve; más munkamappájához nem nyúltam.

**Részleges kapu** (`push_elott.py --reszleges --alap a67097356`, a VPS-en, az `1d3baf040` fejen): 0 HIBA.

## 9. Nem ellenőrzött
*(A lista a száraz menet előtti állapot. A teljes száraz menet 2026-12-28-án lezárult, értékei a `FUTOLAP.md` 4. pontjában.)*
- A teljes száraz menet, az `a`, `b`, `c`, `jel` és `adatok` lépés írása az új kódsorral. A próba a foltsor klónjának adat-okok utáni állapotából indult (27/27 lenyomat), ahová a DT749-et kézzel írtam be.
- A `jeloles` teljes utómérése; csak az írás, a lenyomat, az olvasói összevetés és két teszt futott.
- A vak minta, a `rogzit` és a párok gyűjtése az `elo` lépésen túl; a `kitol` csak kis próbarepón.
- Az elkészült négy lap tartalma: csak azt mértem, hogy a lap elkészül. Az olvasói kártyákat böngészőben nem néztem.
- A lapgátak foltjai a végállapoton futottak, nem a saját lépésükben; a felmenetelüket lépésenként a sorrendpróba mérte.
- A H8104 magyarját és a két angol címkét nem ítéltem meg, csak bájtra átvettem.
- Független ellenőr ezt az összeillesztést nem nézte.

## 10. Nyitott
1. A H8034 átvitt ítélete a kapitány átnézésére vár (3. pont 2.).
