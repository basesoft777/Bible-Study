# KI23.3 A szál — D71 kiterjesztése négy szóra: előkészítés (2026-12-25)

**Lelet: 4 csere-sor előkészítve (G1672, G1673, G1674, G2203), vak ítélet még 0/4; a 249 soros beadandó lista nem változott, és a négy sor a beolvasztó kódjának módosítása nélkül nem vehető fel az engedélylistára.**

`scope=a négy szó | forras=lsj_negy.py (PerseusDL/lexica@1c34cdf, 27/27 XML SHA-256 egyezik; D:/Claude/scratch/perseus_lexica_1c34cdf) | ts=2026-12-25` · modell: claude-sonnet-5-6.

A szerkesztő a D71-et kiterjesztette a négy szóra (2026-12-25, a javaslatra: „Négy görög szó … LSJ-szócikkének javítása egyetlen forrás, a Perseus alapján … Javaslatom: igen.”; a válasza: „a javaslat szerint”). A D71 feltételei változatlanok.

- Sorok: `lsj_negy_csere.tsv` (a 249 sor 12 oszlopa). Vak lap: `lsj_negy_vak_lap.txt`; megoldókulcs: `lsj_negy_vak_kulcs.tsv` (az ítélő nem kapja meg). A régi cella sablonmondat, ezért a másik szöveg csali (közeli másik szó modul-szócikke). Az ítélő a szócikk első 420 karakterét látja.
- A `regi_proba` mező a `regi_proba_meres.tsv` `lsj-G…` soraira mutat; ezek a sorok `lsj_csere_irhato.tsv`-be vétele után a `regi_proba.py --ir` futásával állnak elő.
- A Perseus-azonosító kézi (`manual`). Más tanú ellentmondására külön mérés nem futott.

**Engedélylista.** A lista `folt/` mappája önmagában nem elég, ha a beolvasztó kódja nem változhat: a `LSJ_LISTA_DB, LSJ_LISTA_SHA1 = 292, …` a `eszkozok/beolvaszto/beolvaszt.py` állandója, és eltérő `adat/lsj_forras_javitas.tsv`-nél a futás megáll. Kellene: (1) a javítótábla négy sora `nincs_szocikk` → `perseus_csere` (a lista mappájában, a `lsj_javitosor_valtozas.tsv` útján); (2) a `beolvaszt.py` két állandója 296 kulcsra és az új lenyomatra, a teszteivel. A (2) kerülhetne a `folt/`-ba foltként, de az is a beolvasztó kódjának módosítása (U2). Ha a négy sor meglévő `modszer`-nevet kap, a `lsj_vak` az egész módszer ítéletét hiányosnak látja; új `modszer`-névvel a négy sorra a mért tanú rendes feltételei élnek (a négy új ítéletet a beolvasztó nem olvassa, a `lsj_vak_itelet.tsv` lenyomata zárt), a `sajat` ítéletet tehát a lista összeállítása érvényesíti. Az új `modszer`-nevet a `lsj_forras_javit.py` elfogadja-e: nem ellenőriztem.

---

# KI23.3 A szál — negyedik kör: a harmadik független kör négy eltérése és a sorművelet-mérő (2026-12-25)

**Lelet: a beadandó lista 249 LSJ-csere, 641 LSJ-kiürítés és 89 LXX-csere, névvel nyitott 122 LSJ-sor; a próbabeírás 0 elutasított sorral fut. Az új mérőn a `lxx` és a `karoli_kh` minden mért rétege teljes, a `lxx_hid` fogyasztói rétegei BUKNAK: egy nyitott token miatt az olvasó a híd nyers táblájától eggyel eltérő számot kap (135, a tábla 134).**

`scope=az ág 9b181ded0 fejének eldobható klónja (D:/Claude/tmp/ki233_klon), a `lxx_hid` a javított `sormero.py`-vel | forras=proba_beiras.py --ir, teszt_azonossag.py --negy-szam (gépsor, hátsó hely) | ts=2026-12-25` · modell: claude-sonnet-5-6. Az `adat/` és a `konkordancia/` az ágon nem változott; a beolvasztó kapuja nem változott.

| | harmadik kör | most |
|---|---|---|
| LSJ-csere | 252 | **249** |
| LSJ-kiürítés | 646 | **641** |
| LSJ névvel nyitott | 114 | **122** |
| LSJ `nem_hiba` | 12 | 12 |
| LXX-csere / nyitott | 89 / 145 | 89 / 145 |

## Kapitányi döntések átvezetve (a generáló szkripteken át)

1. **G2908, G2909, G3627:** névvel nyitott (`lsj_zaras.py`, `KEZI_NYITOTT`). A régi cellákban nincs ψ, a csere új hibát vinne a nyers adatba; a jod-olvasatra nincs tanú. Nyitott kérdés ezekről: nincs. A harmadik kör „a modul régi szövege is ψ-t ír” mondata téves volt.
2. **G4894, G0508, G1101, G1383, G2823:** névvel nyitott (`lsj_potszoveg.py`, `KEZI`), a Perseus tárgyalja őket. **Határesetek, kiürítve maradnak (13):** G0959, G1359, G2522, G2653, G2713, G3556, G3574, G3964, G4211, G4567, G4620, G4949, G5082 (mellékalak vagy képzett alak más szócikkben; `manual`, a független kör felsorolása).
3. **Nyitott lelet, a cellák a listán maradnak:** a forrásban hiányzó betű (`⟨*⟩`) négy szónál áll: **G0138, G0414, G1586, G3539**. A Perseus-XML-ből jön, nem átírási hiba, találgatás nélkül nem javítható.

A kézi bemeneti listákból kikerült a kivett sorok kivétele (`lsj_kotojel_kivetel.tsv` 5 sor, `regi_proba_itelet.tsv` 1 sor). `regi_proba`: 338 sor, 323 gépi mérés, 15 kézi ítélet. A mérési tábla provenienciája a ténylegesen olvasott fájlt nevezi meg (`lsj_csere_irhato.tsv`). A `lsj_kotojel.tsv` (151 alak: 123 címszó, 28 átnézett) a Perseus-XML nélkül készült: a gépen nem találtam, a szkript `sorok` függvénye a tárolt címszó-azonosítókból állította elő.

`proba_beiras.py`: az előfeltétel az `a_tanuk.patch` tartalmát is nézi (`PERSEUS_XML` és `LXX_OS` hozzáadott sor); üres folt megállít, teszttel.

## Sorművelet-mérő (`eszkozok/azonossag/sormero.py`)

| lánc | nyers | adatbázis | cikk | olvasó |
|---|---|---|---|---|
| `lxx` | 89/89 | 89/89 | `-` 89 (a cikk nem olvassa a Macula-tokent) | 89/89 |
| `lxx_hid` | 2/2 | **0/2** | **0/1** (`-` 1: nem fér a listába) | **0/2** |
| `karoli_kh` | 13732/13732 | 2652/2652 (`-` 11080) | 2652/2652 (`-` 11080) | 2652/2652 (`-` 11080) |

`karoli_kh` `-`: 11078 törölt sor nem MEK-megerősített (a fogyasztó eddig sem kapta), 2 törölt sor kulcsát más sor is adja. `lsj`: angol 249/249, olvasó 249/249. `lsj_uritett`: angol 641/641, olvasó `-` 641. Mind az öt lánc 1-es kóddal zárul, mert a minőségőr SÉRÜL (3 mérce), ahogy eddig.

A próba a `lxx_hid` mérőjében egy hibát hozott ki (az olvasó renderelője a `strong_szotar` táblát is kéri); javítva, a `lxx_hid` újrafutott. Teszt: `teszt_sormero.py` 16/16 (be nem írt sor, visszaállt régi érték, hiányzó napló, 0 vizsgált elem).

**Nyitott kérdés: nincs (`lxx_hid` lezárva).** Kapitányi döntés: (a) — a mérő a fogyasztói rétegekben (adatbázis, cikk, olvasó) a beírás utáni nyers táblából és a még beíratlan, élő `lxx_strong_javitas`-tokenek hatásából számolja a várt értéket (a `bridge_sorok` szabálya, külön számolva); a nyers réteg mércéje nem változott, az eltérést okozó tokent a kimenet név szerint kiírja (`o020360030212`, H1242 G5459 → G4404). Mérés: nyers 2/2, adatbázis 2/2, cikk 1/1, olvasó 1/1 (cikk és olvasó `-` 1: a G5459-pár a várt számítás szerint nem áll). A lánc kilépési kódja továbbra is 1 a minőségőr SÉRÜL miatt. `teszt_sormero.py` 21/21 (új bukó ellenpéldák: a nyitott token javítása hiányzik; nem nyitott tokenben eltérés; hiányzó javítótábla). `scope=az ág 4d0dce39b fejének eldobható klónja, lxx_hid | forras=proba_beiras.py --ir, teszt_azonossag.py --negy-szam lxx_hid (gépsor, hátsó hely) | ts=2026-12-25` · modell: claude-sonnet-5-6. A fenti lelet-sor és a táblázat `lxx_hid` sora a döntés előtti állapot.

## Ami nem futott

Lapgen, teljes kapu (a push kapuján kívül), `olvaso_osszevet.py`, a minőségőr M4 vak mintája, `lsj_kotojel.py` a Perseus-XML-lel, független ellenőr.

---

# KI23.3 A szál — harmadik kör: a független Opus-kör hét tételének javítása (2026-12-25)

**Lelet: a beadandó lista 252 LSJ-csere, 646 LSJ-kiürítés és 89 LXX-csere; a próbabeírás 0 elutasított sorral és 5/5 RENDBEN utóméréssel fut, az olvasói összevetés 0 romlott hely. A hat „nincs szócikk” szó egyike sem került cserére: a beolvasztó kapuja a Perseust egymagában csak a jóváhagyott 292 szón fogadja el. A zárólista összesítője BUKOTT: a minőségőr az alapon is sérül, és három láncnak nincs négyszám-mérője.**

`scope=641aca8ad3 (az alap: e303e18a7) eldobható klónjai, helyben és a VPS-en | forras=proba_beiras.py, olvaso_osszevet.py, szaraz_proba.py --ellenoriz, zarolista.py (eszközfej: 14ef7309d) | ts=2026-12-25` · modell: claude-opus-5-6. A brief a kódolást Sonnet-alágensre írja: az éjjel megszakadt futás kódját átnéztem és újrateszteltem (a szerző modellje nem rögzült), a reggeli módosításokat Opus írta; ez eltérés a brieftől. Az `adat/` és a `konkordancia/` az ágon nem változott.

| | előző kör | most |
|---|---|---|
| LSJ-csere | 254 | **252** |
| LSJ-kiürítés | 652 | **646** |
| LSJ névvel nyitott | 105 | **114** |
| LSJ `nem_hiba` | 13 | 12 |
| LXX-csere / nyitott | 89 / 145 | 89 / 145 |

254 − 3 (G5071, G3501, G1857) + 1 (G2734) = 252. Az ellenőr állításait javítás előtt a Perseus-XML-ből, a TAGNT-ból és a táblákból újramértem.

## Tételenként

1. **Hibás előtag.** G0211, G0657, G3829 és G5493 javítva két tanúval (`lsj_elotag.tsv`); a G3829 tanúja a TAGNT Luk 10:35 πανδοχεύς, amely a G3830 alatt áll. G5071 névvel nyitott. Új teszt: `lsj_kotojel.py`, `lsj_kotojel_kivetel.tsv`, `teszt_lsj_kotojel.py`: a lista mind a 157 kötőjeles alakjából 124 Perseus-címszó, 33 névvel, indokkal átnézett kivétel, ismeretlen 0. Az ellenőr 38 fennakadt alakjával szemben az én mérésem a 254-es listán 35-öt adott (más kulcsképzés); az öt hibás ugyanaz.
2. **A hat szó.** Mind kikerült a kiürítésből, és mind névvel nyitott (`lsj_potszoveg.py`, `KEZI`).
   - G1672, G1673, G1674, G2203: a Perseus-szócikk egyértelmű, de a szó nincs a D71 szerint jóváhagyott 292 között. A beolvasztó (`LSJ_LISTA_SHA1`) ott a Perseust egymagában nem veszi tanúnak, így csak a TAGNT marad (`egytanus`). Kipróbálva: 4 elutasítás. A kaput nem módosítottam.
   - G2972: a TBESG-lemma ékezete (Κώς) más, ékezet nélkül három szócikk jön.
   - G4218: a πότε szócikke valóban tárgyalja a simuló ποτέ-t („indef. ποτε … enclit. Particle”, eng17#n85971), de az a G4219 szócikke; a szülőszócikk jelzéséhez szerkesztői döntés és vak ítélet kell.
   - Az olvasó hamis mondata („… nincs önálló szócikk”) e hat szónál a beírás után is megmarad, mert a javítótábla sora nem változik.
3. **`regi_proba`.** Mind a 341 sor géppel újraszámolt (`regi_proba.py --ellenoriz`: eltérés 0). 325 sor a `regi_proba_meres.tsv` mérési sorára mutat: 199 egész cella modul-sablon, 14 részleges Strong-mondat, 23 más szócikk (a két fedettség 0,5 alatt), 89 LXX (az LXX_OS a versben az újat adja, a régit egyszer sem). 16 sornál a gép nem dönt, ott névvel adott kézi ítélet áll (`regi_proba_itelet.tsv`). **Következmény:** a G1857 régi cellája ugyanaz a szócikk, torz címszóval; a próba nem „hibás”, ezért névvel nyitott.
4. **G2734.** Szóköz pótolva (`τοῦ -ίζοντος`), a sor visszakerült.
5. **G3501.** Névvel nyitott, a régi cella marad. A régi szöveg 100%-a megvan a νέος és a νεώτερος szócikkében; a csere az egyiket elvenné.
6. **G1735.** Az átíró javítva, teszttel: `5.92.a/` → `5.92.ά`. Az ép anyagban egy sor mérése változik tőle (G0518, `2.121.e/`; a 0,99-es küszöbön 4262 → 4261 „ugyanaz”); a tanú 0,95-ön mért aránya nem változik. Más hely:
   - G1586 `λ⟨*⟩/ξεις`: a forrásban egy betű hiányzik, az ékezetjel ezért maradt; nem javítható találgatás nélkül.
   - **G2908, G2909 (`κρέτ-ψων`, `κάρτ-ψων`) és G3627 (`οἰκτιρ-ψω`):** a forrás Beta-jele `y`, az átíró ψ-nek olvassa; szerintem (`manual`) a nyomtatott LSJ-ben jod (y) áll. A repóban nincs rá tanú; a modul régi cellái nem írnak ψ-t (a negyedik kör a három sort névvel nyitottá tette).
7. **M4, M5, bemeneti listák.** A minőségőr hat fájlt név szerint, pontos útvonallal hagy ki, és kiírja (`BEMENETI_LISTAK`); más lánc és más nevű fájl továbbra is napló, teszttel. M4 a beírás után 9 → 8. **M5:** ugyanazon a fán két szám jön ki. A helyi gépen, ahol a Sefaria-tanúarchívum megvan, 3736 (ezt mérte az ellenőr); a VPS-en, archívum nélkül, 3768 (ezt írta a korábbi jelentés). Archívummal 12 787, nélküle 12 751 szópárt enged át az átemelt napló kivétele: a különbség az archívumra hivatkozó tanúkból jöhet (a helyi, archívum nélküli ellenpróba nem futott le). A lista része mindkettőben 0. Az alapon helyben: M2 3, M4 3, M5 3736; a beírás után M2 4, M4 8, M5 3736. A korábbi „M4 az alapon 2” helyesen 3.
8. **G0633** névvel nyitott.

## Zárólista (`zarolista.py tobbi`, VPS, `--kapu-nelkul`)

ÁTMENT 55, BUKOTT 18, NEM MÉRHETŐ 1, KIHAGYVA 1. Átment: tiszta fa, csere-lista, próbamásolat (14 721 sor, 0 elutasított), utómérés archívum nélkül, olvasói összevetés, négy szám az `lsj` (252/252) és az `lsj_uritett` (646/646) láncra, a négy lap névsora (saját szón 0, említett szón 90 nyitott hely), mind a kilenc szűrő és gyanúlista.

| bukás | ok | a listáé |
|---|---|---|
| négy szám: `lxx`, `lxx_hid`, `karoli_kh` | „nincs mérő ehhez”: a `teszt_azonossag.py` ezt a három táblát nem méri | nem; új mérő kell hozzá |
| minőségőr, mind az öt láncra | M2 4 (3 az alapon, +1 a négy kettőzött KH-sor, elfogadva), M4 8 (hat láncunk mintája + `bdb_pr`, `listak`), M5 | az M4 hat mintája független ítélőt kér |
| 7 teszt | az alapon pontosan ugyanaz bukik (`elszamolas`, `olvaso_pilot`, `olvaso_szerver`, `sebesseg`, `tervor`, `f212_cs3`, `kesz_lap_hamart`) | nem |
| `teszt_futtat.py` | ismert helyi sebességbukás; az alapon más bukik | nincs szétválasztva |
| `teszt_azonossag.py` | az alapon és a beírt fán a kimenet a futásidőt kivéve soronként azonos (a zárólista csak az idő miatt lát eltérést) | nem |
| utómérés archívummal (nem mérhető) | a VPS-en nincs Sefaria-archívum | nem futott le: a helyi gépsorban a lezáráskor még várt |

## A beíró menete

A `folt/a_tanuk.patch` nélkül a beolvasztó mind a 341 cserét elutasítja (`tanu_ismeretlen`). A `proba_beiras.py` ezért az 1. lépésben felteszi, és név szerint megköveteli (hiányánál megáll, teszttel). A foltok az e303e18a7 alapra igazítva.

## Ami nincs ellenőrizve

- Teljes kapu, gyors kapu és lapgenerálás nem futott.
- Az új listára független ellenőr és új vak minta nem volt.
- A 16 kézi ítélet és a 33 kötőjeles kivétel egy modell (claude-opus-5-6) ítélete.

**Nyitott kérdés:** nincs (a negyedik kör eldöntötte: a három sor névvel nyitott).

A szerkesztőre tartozhat, de a listát nem tartja vissza: a D71 kiterjesztése a négy szóra (292 → 296); addig névvel nyitottak.

---

# KI23.3 A szál — javítások a független ellenőr után (kódoló alügynök)

**Lelet: az A–H nyolc pontja javítva; a friss klónos beírás 0 elutasított sor, 5/5 utómérés RENDBEN, de a beírás tartományán a CI E56 szabálya HIBA, és az ellenőr 1., 9., 10. tétele nyitott (döntés).**

`scope=a munkafa (ág claude/f241-ki23-3-szal, HEAD 15605b54c, nem commitolt) és eldobható klónjai | forras=a lent megnevezett szkriptek és tesztek | ts=2026-12-24` · modell: claude-sonnet-5-6. Commit, push, PR nem történt; `adat/*.tsv` és `konkordancia/*.tsv` a munkafában nem változott. A számok: `A_SZAL_PROBA.md`, „Javítások az ellenőr után”.

## Pontonként

| pont (ellenőr) | mi változott | mivel igazolt; bukott-e a javítás nélkül |
|---|---|---|
| A (4.) | `teszt_sornaplok.py` (`a_sornaplok.patch`): napló nélkül a sorlista régi sorainak az alap commit szerinti példányszámban meg kell lenniük | valódi adat: KH- és híd-eset, régi 0, új 1. Egységteszt: a régi őrfüggvényekkel 7 ellenpéldából 5 bukik (az A és a B együtt) |
| B (5.) | `eszkozok/azonossag/naplo.py`: kiürítettnek csak a `lsj_potszoveg_csere.tsv` cellája számít; `teszt_sornaplok.py`: listán kívüli naplósor vagy kiürült cella HIBA | G0026: régi őr 0, új 1; négy szám régi 653/653, új 652/653; új egységteszt a régi `naplo.py`-vel bukik. A valódi 652 cella: 652/652 |
| C (2.) | `a_kereszthiv.patch`: a várt `kihagyott` üres; új `KhKihagyas` (2 teszt, szintetikus adaton) | a beírt klónon a régi teszt 1 bukás a 47-ből, az új 49/49. A két `kihagyott` ág kiiktatásakor mindkét új teszt bukik. A valós adatos kihagyást csak a beírás előtti állapot fedi; utána csak a szintetikus |
| D (3.) | `helyorzo_atiras.py --ir` (4 lista, ELLENOR_A, átadó); `a_tanuk.patch`; a listakészítők (`sornaplo.py`, `szaraz_proba.py`) a végleges számot írják | E26 0 találat; `szaraz_proba.py lxx|versmegf|kh --ellenoriz` 0 eltérés; `ujramer` bájtra azonos (kh, híd) |
| E (6.) | `a_elszamolas.patch`: `Kornyezet.lsj()` a beírás előtti alakot a `lsj` és `lsj_uritett` naplóból forgatja vissza; új `lsj_beiras_utan` tétel | beírt klón: javítás nélkül 1844 eltérés, javítással 1789 (= head). Az új tétel a régi `elszamolas.py`-vel 3 hibát ad |
| F (7.) | `a_sema.patch`: SEMA 2.75 bevezetője és `modul_hash` sora, `karoli_kh_szuro.py` docstringje | szövegmódosítás, teszt nincs |
| G (8.) | `lsj_zaras.py`, `lxx_vak_minta.py`, `lsj_vak_minta.py`, `lsj_potszoveg.py`, `lsj_regi_alak.py`, `szaraz_proba.py`: a tartalom az írásra nyitás előtt készül el; új `teszt_listakeszitok.py` | a régi szkriptekkel 2 bukás (871 646 → 0 és 72 253 → 0 bájt); beírt, nem commitolt klónon három szkript 1-es kóddal áll meg, a listák mérete változatlan |
| H (11.) | `proba_beiras.py`: tiszta fát követel; megállásnál (bármely kivétel, megszakítás is) „A FA FÉLIG ÍRT” és visszaállító parancsok. `sornaplo.py` `alap_commit` a `--gyoker` fát nézi. Új `teszt_proba_beiras.py`, `AlapCommit` teszt | a régi kóddal 5 bukás és 1 hiba. Valódi beírás 60 mp-nél megszakítva: 21 módosított, 5 új fájl; a kiírt két parancs után a fa tiszta. `lista kh --gyoker`: régi `alap=` a repóé, új a megadott fáé |

## Ami nem sikerült, vagy figyelmet kér

1. **E56 HIBA a beírás tartományán** (`8f7d92b36`..beírt fej); beírás nélkül kód 0. Az üzenet korábbi `bdb_*` változásokat nevez meg, de a kaput a beírás váltja ki. A kijárat (`lap_hibaszam.py --generalj`, majd `--meres`) lapgenerálás; nem futtattam. A beírási PR enélkül piros.
2. **Két mondat értelmét vesztette** a `helyorzo_atiras.py --ir` átírásától: `ELLENOR_A.md` 3. tételének sora (a független ellenőr szövege: „az `N249` helyőrzőre hivatkozik, amely már kiosztott szám: N249”) és a `naplok/f241_ki23_3_a_szal_atado_2026-12-24.md` egy sora. Nem írtam át kézzel; a gazda döntése.
3. **`FELADATOK.md`:** az eszköz a generált „kész” blokk egy sorát is átírta; `git checkout`-tal visszaállítottam. A sor a main gépi commitjából jön (`212659d2e`), nem a szál adta hozzá (E26 0 találat), de a `helyorzo_atiras.py --proba` emiatt még 1 fájlt jelez.
4. **`eszkozok/lsj_forras_javit.py` docstringje** még azt mondja, hogy a nyers tábla érintetlen marad; a beírás után nem igaz. A feladat nem nevezte meg, nem módosítottam.
5. **G pont lefedése:** tesztje a `lsj_zaras.py`, a `lxx_vak_minta.py csere` és a `lsj_potszoveg.py` útnak van; a többi átírt írási helynek (`lsj_vak_minta.py`, `lsj_regi_alak.py`, `szaraz_proba.py`, `lxx_vak_minta.py keszit`/`osszesit`) nincs.
6. **Változott viselkedés:** a `proba_beiras.py --ir` nem commitolt (vagy nem követett fájlt tartalmazó) fán nem indul; hiányzó kiürítési listánál a négy szám egy kiürítést sem fogad el.
7. **Nyitott döntések** (ellenőr 1., 9., 10.): G1941 mondata; G1920, G1921, G2607, G4266, G4267 hibás előtagja; G0211, G2436 jelzése; a „MEK nem erősíti meg” mondatok eltűnése.
8. **Változatlanul fennálló:** `teszt_elszamolas.py` 4 HIBA; minőségőr SÉRÜL (a láncoknak nincs vak mintája). Nem futott újra: `olvaso_osszevet.py`, a 46 további CI-teszt, Perseus-ellenőrzés, Sefaria-archívumos utómérés.
9. **Lemezhely:** egy klónozás közben a lemez betelt; csak a saját eldobható klónjaimat töröltem (`/tmp/claude-0/s/840039022662/scratchpad/jav/`), a munkafa nem sérült.
10. **Kontextus:** a session a munka közben egyszer tömörült. A handoff (`/csere`) a gazda dolga; alügynökként nem írtam és nem commitoltam.

## Következő lépés

A gazda: diff-átnézés és commit a szál ágán; döntés a 2. és a 7. pontról; az E56 újramérés ütemezése a beírási PR-hez.

---

# Második kör: a kapitányi döntések (a, b, c) és a minőségőr mércénként

**Lelet: a 255 új cellában 10 hibás előtagú kötőjeles alak volt 10 cellában (a kapitány 5-je és 5 további); 9 javítva két tanúval, 1 (G2734) kiesett a listából és nyitott, ezért az LSJ-csere 254 cella. A friss klónos beírás 0 elutasított sorral és 5 RENDBEN utóméréssel fut, az olvasói összevetés 0 romlott hely. A minőségőr SÉRÜL (M2 4, M4 9, M5 3768), és a mi láncaink vak mintájával sem lesz zöld.**

`scope=a munkafa (ág claude/f241-ki23-3-szal, HEAD 72c5fb35e, nem commitolt) és eldobható klónpárja (beírás előtt: elo, beírás után: uta) | forras=proba_beiras.py, olvaso_osszevet.py, a lent megnevezett tesztek, teszt_azonossag.py --negy-szam, minoseg.py függvényei, push_elott.py --lepes E2-E39 | ts=2026-12-24` · modell: claude-sonnet-5-6. Commit, push, PR a munkafában nem történt; `adat/*.tsv` és `konkordancia/*.tsv` a munkafában nem változott; minőségőr-kód és küszöb nem változott. A session a munka közben egyszer tömörült, és egyszer a session-korlát miatt megállt; a klónpár és minden alábbi szám a folytatás utáni, friss futásból való.

## (a) A „MEK … nem erősíti meg” mondatok

- A mondat a beírás előtt 8 motívumnál áll, 49 helyen, 73 utalással; a beírás után 0 motívumnál. Mindegyik motívum befagyasztott lapú.

| motívum | hely | utalás |
|---|---|---|
| ALVIL-001 | 19 | 26 |
| ANTROP-001 | 3 | 5 |
| HAMART-001 | 5 | 8 |
| HODIT-001 | 2 | 2 |
| ISTENTISZT-001 | 5 | 7 |
| KIRALY-001 | 2 | 2 |
| TEREMT-001 | 11 | 16 |
| TEREMT-002 | 2 | 7 |

`scope=adat/elofordulasok.tsv minden motívuma, lexikon_general kh_index/_kh_elvetett | forras=eszkozok/lexikon_general.py (saját mérőszkript a klónon) | ts=2026-12-24`
- A commitolt lapok közül ma kettőben áll a mondat: `lexikon/HAMART-001_TUDOMANYOS.md:2423`, `lexikon/ISTENTISZT-001_TUDOMANYOS.md:1185` (`scope=lexikon/*.md | forras=grep "nem erősíti meg" | ts=2026-12-24`).
- `olvaso_osszevet.py` szűkítve: a `kh_elvetett` és `kh_lapgen_elvetett` réteg nem „ismert” egészben, csak a 0-ra eső forrásvers-számláló várt; új `lexikon_kh_mondat` réteg, ahol csak a 8 név szerinti lapon eltűnő mondat várt. Új `teszt_olvaso_osszevet.py` (5 teszt); a régi szkripttel 3 bukik.

## (b) A Perseus-forrás hibás előtagjai

**Módszer.** A 255 új cella minden görög–görög kötőjeles alakja (161 alak 143 cellában): előtag = a kötőjel előtti rész; összevetés ékezet- és hosszúságjel nélkül, ς→σ; címszó = a cella első görög szava kötőjel nélkül. 23 alak előtagja nem a címszó eleje (17 cellában): 13 helyes (G0138, G0573, G1097, G2908, G2909, G3778, G4072; igekötős összetétel, morfémahatár, etimológiai tő), **10 hibás, 10 cellában**.

| Strong | hibás → javított | TAGNT-tanú (hely, lemma) |
|---|---|---|
| G0631 | ἀπομαρτύ̆ρ-ττω → ἀπομά-ττω | Luk 10:11, ἀπομάσσω |
| G0948 | βδελύ̆ρ-ττομαι → βδελύ-ττομαι | Róm 2:22, βδελύσσομαι |
| G1920 | ἐπιγενν-γίνομαι → ἐπι-γίνομαι | ApCsel 28:13, ἐπιγίνομαι |
| G1921 | ἐπιγενν-γῑνώσκω → ἐπι-γῑνώσκω | Mt 7:16, ἐπιγινώσκω |
| G2060 | ἑρμην-ᾶν → Ἑρμ-ᾶν | ApCsel 14:12, Ἑρμῆς |
| G2607 | καταγηρ-γῑνώσκω → κατα-γῑνώσκω | Gal 2:11, καταγινώσκω |
| G2695 | κατασυν-σφάττω → κατα-σφάττω | Luk 19:27, κατασφάζω |
| G4266 | προγεωργ-γίνομαι → προ-γίνομαι | Róm 3:25, προγίνομαι |
| G4267 | προγεωργ-γῑνώσκω → προ-γῑνώσκω | ApCsel 26:5, προγινώσκω |

A TAGNT lemmáit a `konkordancia/TAGNT_kivonat.tsv`-ben ellenőriztem, nem a felsorolásból vettem át; a tanú a lista `tanuk` mezőjében áll (`TAGNT::hely::igazol::lemma`), a közös beolvasztó elfogadta (elutasított 0). A javítás után: 254 cella, 159 alak, a címszótól eltérő előtagú 13 alak (mind a helyesek).

**Nyitva: G2734.** A `τοῦ-ίζοντος` alak előtagja a névelő; a `κατοπτρ-` beírása a névelőt is érintené, és a két tanú a névelőt nem dönti el. A sort kivettem a listából; ez az én értelmezésem a „ha valamelyik nem áll meg” szabályról, a kapitány megfordíthatja.

**Hova került a javítás** (hogy az újragenerálás ne hozza vissza): a 9+1 sor adata a `lsj_elotag.tsv` bemeneti listában; `eszkozok/lsj_elotag.py` csak olvassa. Használja: `lsj_zaras.py`, `szaraz_proba.py`, `proba_beiras.py` (javítótábla `szoveg`/`indoklas`, és ellenőrzi: javítótábla = beírt cella, 254/254), `lsj_forras_javit.py --keszit` (`a_szovegek.patch`). Az első változat kódbeli szótár volt; azt a folt-kapu (E49) HIBÁ-val jelezte. Az adat listába vitele a kaput zöldre teszi; ha a gazda ezt is javítórétegnek tekinti, döntés kell. A `lsj_csere.tsv` 9 `uj` celláját ugyanazzal a függvénnyel írtam át (a `szaraz_proba.py` a Perseus-XML hiánya miatt nem futott).

**Nem javítottam, kérdés (a szűk meghatározáson kívül: az előtag a címszó eleje, de csonka vagy hosszú):** G0657 `ἀπό-ττω` (ἀποτά-ττω?), G3829 `παν-χεύς` (πανδο-χεύς?), G5071 `τετρᾰκοσι-κάτιοι` (τετρᾰ-κάτιοι?), G5493 `χείμ-ρρους` (hiányzó α?). Ezek `manual` olvasatok.

**Nem vizsgáltam végig:** a javítótábla 255-ön kívüli `perseus_*` sorai (37; ma is látszanak az olvasónak): 6 Strongon 14 jelölt alak (G0633, G2655, G2792, G2910, G3396, G4668), közülük legalább a G0633 `ἀπονευρ-νίπτω` hibásnak látszik.

## (c) A 4 kettőzött Károli-sor (M2 +1)

Név szerinti kivétel, `ok=KH_KETTOZOTT`, művelet `sor_torles`: `kh-00006` Józs 2:15 → Csel 9,2 · `kh-00018` 1Kir 11:11 → 1Kir 6:12 · `kh-09641` 1Kor 7:4 → 1Kor 7:7 · `kh-09685` 1Kor 12:11 → 1Kor 7:7. Ok: a törölt sor kettőzött kulcsú, a minőségőr a kulcsot soronként nem tudja naplózni. A minőségőrnek nincs név szerinti M2-kivétellistája (csak a teljes alap újrarögzítése `--elfogad`-dal, az lazítás volna); semmit nem vettem fel, a mérce HIBA marad.

## Minőségőr mércénként (lsj és lsj_uritett)

A mérés a rögzített alaphoz (`23692f109712`) képest az egész fát nézi, ezért a `lsj` és `lsj_uritett` láncra ugyanazt adja; a `--lanc` csak azt dönti el, melyik lánc mintájának kell pontosan a mai változásokra sorsoltnak lennie.

| mérce | beírás előtt | beírás után | a mi listánk hibája | alapon is fennáll |
|---|---|---|---|---|
| M1 igazolt hely | 0 | 0 | — | (BDB 1 elveszett hivatkozás naplózott okkal) |
| M2 bájtazonosság | 3 | 4 | +1: a 4 kettőzött KH-sor ((c), elfogadva) | `adat/bdb_forras_jelolt.tsv` 22455 naplón kívüli kulcs és „új tábla napló nélkül”; `adat/szotar_hu_javitas.tsv` 861 kulcs |
| M3 arány | 0 | 0 | — | — |
| M4 vak minta | 2 | 9 | 7 láncnak nincs mintája (nem hiba: független ítélő kell) | `bdb_pr`, `listak` mintája hiányzik |
| M5 szórend | 3768 | 3768 | 0 (a két halmaz tételre azonos) | `bdb_szakasz_hu.tsv` 3685, `forditasok.tsv` 44, `bdb_szakaszok.tsv` 39 |

`scope=elo és uta klón, a minoseg.py mércéi csonkítatlanul | forras=minoseg.py mind_meres (saját mérőszkript, a kód nem módosult) | ts=2026-12-24`. A beírás előtti fán a `--lanc` ezen felül jelzi, hogy a láncnak még nincs naplózott változása; ez a fenti 2-be nincs beleszámolva. A futás kiírja a nem naplóalakú TSV-ket is („figyelem”), ezek nem hibák.

**A lista egy szerkezeti hibája, nem javítva:** a `tobbi/` bemeneti listáinak (`lsj_csere*.tsv`, `lsj_potszoveg_csere.tsv`, `lxx_csere*.tsv`) `tabla` és `kulcs` oszlopa van, ezért a minőségőr naplónak olvassa őket, és `tobbi` nevű láncot képez (995 elem; mind benne van a `lsj`, `lsj_uritett`, `lxx` láncban). Az M2-ben semmit nem takar el (nélkülük is 4), de +1 vak mintát (150 sor) kér. Az oszlopnév a beolvasztó bemeneti alakja, az áthelyezés útvonalakat változtat: a gazda döntése.

## M4: mit kell a független Opus-körnek előállítania

A beírt és commitolt fán (a minta a pontos változáshalmazhoz kötött; bármely későbbi adatváltozás után újra kell sorsolni), láncanként:
`python eszkozok/minoseg/minoseg.py minta --lanc <lánc> --iro claude-sonnet-5-6` (a naplóinkban nincs `iro` oszlop, ezért az `--iro` kötelező).

| lánc | sor | fájl (`naplok/MINOSEG_meres/`) |
|---|---|---|
| `karoli_kh` | 150 | `vak_karoli_kh.tsv` |
| `lsj` | 150 (kb. 650 KB, hosszú cellák) | `vak_lsj.tsv` |
| `lsj_uritett` | 150 | `vak_lsj_uritett.tsv` |
| `lxx` | 89 | `vak_lxx.tsv` |
| `lxx_hid` | 2 | `vak_lxx_hid.tsv` |
| `tobbi` | 150 | `vak_tobbi.tsv` |
| `versmegf_javitas` | 150 | `vak_versmegf_javitas.tsv` |

Formátum (a `minta` adja): `fajl, kulcs, regi, uj, itelet, itelo, megjegyzes, lenyomat, iro`. Az ítélő csak az `itelet` (`jo` vagy `hiba`), `itelo` (nem író: nem a fenti `--iro` érték) és `megjegyzes` mezőt tölti; egyetlen `hiba` is bukás. Ellenőrzés: `minoseg.py ellenoriz --lanc <lánc>`.

**Ettől az M4 még nem lesz zöld:** az eldobható klónon próbaítéletekkel kitöltve a 7 fájlt, az M4-ben pontosan 2 tétel maradt, a `bdb_pr` (2105 soros minta) és a `listak` (317 soros) lánc hiánya; ezek a beírás előtt is hiányoznak, nem a mi láncaink. A próbafájlokat töröltem. A minőségőr egésze az M2 alapon fennálló 3 tétele és az M5 3768 miatt ettől függetlenül SÉRÜL marad.

## Egyéb javítások ebben a körben

- A két értelmét vesztett mondat (`ELLENOR_A.md` 3. tétel, átadó) visszaállítva, `szamkiosztas-kihagy` jelöléssel; az E26-ban a két fájl nem szerepel.
- Folt-átfedés: a README-rész kikerült az `a_szovegek.patch`-ből; a `proba_beiras.py` a foltokat egy bemenetben ellenőrzi és alkalmazza (mind vagy semmi). Új `AtfedoFoltok` teszt (2), a régi szkripttel bukik.
- `lsj_forras_javit.py` docstringje a beírás utáni állapothoz igazítva (`a_szovegek.patch`).
- `teszt_listakeszitok.py` a beírt fán bukott (a `lsj_zaras.py` a már javított javítótáblából vette a nyers Perseus-szöveget); javítva (`lsj_elotag.nyers`), utána 2/2.
- **Döntéssorok átnevezve:** a kért „ka233a–d” végű jelölésekben betű után szám áll, ezt az E26 érvénytelennek veszi (a számkiosztás nem ismerné fel). Az új helyőrzők sorban: a → `DT-F241kaa` (G1941), b → `DT-F241kab` ((a) döntés), c → `DT-F241kac` ((b) döntés), d → `DT-F241kad` ((c) döntés). A beírt `indok`/`indoklas` szövegbe döntésszám nem kerül (E32).

## Ellenőrzések a végleges állapoton (friss beírás a klónon)

| mérés | beírás után |
|---|---|
| `proba_beiras.py --ir` | kód 0; LSJ 254/0, kiürítés 652/0, LXX 89/0, 5 utómérés RENDBEN (a `SEFARIA_BDB` idézet-visszakeresés archívum híján kimarad) |
| `olvaso_osszevet.py` | romlott hely 0. Várt, névvel: a 9 előtagos Strong három LSJ-rétegben, ISTENTISZT-001 (G1941), a 8 lap MEK-mondata, a számlálók 0-ra esése |
| `teszt_sornaplok`, `teszt_sornaplo`, `teszt_kereszthiv` | 10, 11, 49 OK |
| `adatvedelem_tesztek.py` (`GITHUB_ACTIONS=true`), `ellenoriz.py` | kód 0 |
| `teszt_beolvaszto`, `teszt_folt_kapu`, `teszt_versmegf_javitas`, `teszt_karoli_kh_mek`, `teszt_lsj_forras_javit` | 118 (0 hiba), 60, 55, 67, 27 OK |
| `teszt_listakeszitok`, `teszt_azonossag_egyseg`, `teszt_proba_beiras`, `teszt_lsj_elotag`, `teszt_olvaso_osszevet` | 2, 79 (4 kihagyva), 5, 7, 5 OK |
| `lsj_forras_javit.py --ellenoriz`, `versmegf_zar.py --ellenoriz` | kód 0 |
| négy szám, `lsj` / `lsj_uritett` | angol 254/254 és olvasó 254/254 / angol 652/652, olvasó `-` 652; mindkettő 1-es kóddal a minőségőr miatt |
| `teszt_elszamolas.py` | 4 HIBA; teljesség 69; visszaellenőrzés 1791 eltérés (beírás előtt 1789). A +2 a `naplok/LSJ_B_DONTESEK_2026-11-24.tsv` G0631 és G0948 sora: a tárolt `ELSZAMOLAS_meres/sorok.tsv` a hibás előtagot hordozza |
| `helyorzo_atiras.py --proba` | nincs átírandó |
| `push_elott.py --lepes E2-E39` | E26, E32, E49: 0 HIBA; **E16 (1) és E56 (3) HIBA**, mindkettő a változtatásaim előtti `e2e2f142b` commiton is bukik |

## Ami nem sikerült, vagy figyelmet kér

1. A minőségőr nem zöld, és a mi láncaink vak mintájával sem lesz az (M2 alapon 3 + 1, M4 `bdb_pr` és `listak`, M5 3768).
2. G2734 nyitva, a listán kívül; 4 gyanús csonka alak (G0657, G3829, G5071, G5493) és a 255-ön kívüli javítótábla-sorok nincsenek eldöntve.
3. A `tobbi/` bemeneti listáit a minőségőr naplónak olvassa (+150 soros vak minta).
4. `teszt_elszamolas.py` piros (a head-en is), és 2 eltéréssel több; a tárolt elszámolást nem generáltam újra.
5. E16 (a PR címébe `[ELLENŐRZŐ]` kell) és E56 (lapszintű hibaszám-újramérés, lapgenerálás) a beírási PR előtt rendezendő.
6. Nem futott: Perseus-XML-ellenőrzés (`szaraz_proba.py`, nincs XML), Sefaria-archívumos utómérés, az első kör „46 további CI-teszt” köre.
7. Az előtagjavítás adata listába került (E49 miatt), és a döntés-helyőrzők neve megváltozott: mindkettő a gazda jóváhagyását érdemli.

## Következő lépés

A gazda: diff-átnézés és commit; a G2734 és a 4 gyanús alak eldöntése; a független Opus vak minta a commitolt, beírt fára; E16 és E56 a beírási PR-ben.
