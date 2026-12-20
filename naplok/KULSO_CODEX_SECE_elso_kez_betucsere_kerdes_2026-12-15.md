# Feladat a DeepSeek Prónak — a SECE 226 „nem eldönthető” betűcsere-gyanújának ítélete független tanúval, 2026-12-15

*Átnevezve 2026-12-19-én (régi név: `KULSO_DEEPSEEK_SECE_betucsere_kerdes_2026-12-15.md`): a fájlt nem a DeepSeek, hanem a Codex írta (a kiírás hibás névhasználata); a tartalom változatlan, csak a hivatkozások igazodtak.*

*Kiadta: az F241 orkesztrátora, a szerkesztő szavára („Igen, készítsd”, 2026-12-15). Alap: `naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md` d) pont, SECE-HEBER-BETUCSERE: „a 226 nem eldönthető független szótári tanúval vagy marad”. A kimeneted **ítéletjavaslat, nem javítás**: adattáblába (`adat/sece_betucsere_itelet.tsv`, `adat/sece_javitas.tsv`) az orkesztrátor visz be sort, ellenőrzés után.*

## A probléma

A SECE (Strong-alapú görög–héber szótár) görög szócikkei felsorolják a szó héber megfelelőit. Egy számláló azokat a héber elemeket jelölte meg, amelyek **egy betűben eltérnek** attól a héber lemmától, amelyhez a Macula a görög szót a szövegben ténylegesen illeszti. Ez lehet a SECE forráshibája (betűcsere), de lehet ártatlan eltérés is.

- **Valódi hiba (példa):** κατάρα (átok, G2671). A SECE-ben עָלָה („felmenni”) áll, de a helyes megfelelő אָלָה („átok”). Ez már javítva van: `adat/sece_javitas.tsv`.
- **Nem hiba (példa):** G0049. A SECE חַטָּאָה, a Macula חטאת; a kettő ugyanannak a szónak (H2403) szótári alakváltozata. Ilyen sorok: `adat/sece_betucsere_itelet.tsv`, `nem_hiba` ítélettel.

A táblában **226 sor** maradt `nem_eldontheto` ítélettel. Ezekről kell döntést javasolni.

## Munkamód — kötelező

- A kimeneti fájlok szövege **magyarul**; a héber és a görög szó eredeti írással.
- **Csak olvasol**, és pontosan **két új fájlt** írsz (a 2. részhez további kettőt, l. ott):
  - `naplok/KULSO_CODEX_SECE_elso_kez_betucsere_itelet_2026-12-15.tsv`
  - `naplok/KULSO_CODEX_SECE_elso_kez_betucsere_2026-12-15.md` (összesítés)
- A repóban más fájlt nem hozol létre, nem módosítasz, nem törölsz; **adattáblába (`adat/`, `konkordancia/`) nem írsz**. Segédszkriptet a repón kívül, ideiglenes mappában futtathatsz.
- **Nem commitolsz, nem pusholsz, ágat nem váltasz.**
- **TSV-olvasás:** a táblák tabulátorral tagoltak, idézőjel-kezelés nélkül. Soronként `split('\t')`, írásnál `'\t'.join()`; a Python `csv` modulja alapbeállítással elrontja őket. A `#`-kal kezdődő első sor megjegyzés.
- **Egy ítélet csak tanúval áll meg.** A saját nyelvtudásod támpont, nem tanú: ha csak arra épül, a javaslat `NEM_ELDONTHETO`, és az indoklásba kerül, hogy „(saját tudás)”. A gyenge vagy asszociatív egyezés nem tanú. Az üres eredmény elfogadható.

## Bemenet

| mi | fájl |
|---|---|
| a 226 nyitott sor (`itelet = nem_eldontheto`) és a 48 lezárt `nem_hiba` minta | `adat/sece_betucsere_itelet.tsv` (oszlopai: `adat/SEMA.md` 2.96) |
| a SECE görög és héber kötete (a teljes szócikk) | `konkordancia/SECE_G_teljes.tsv`, `konkordancia/SECE_H_teljes.tsv` |
| a Macula versszintű héber illesztése | `konkordancia/Macula_heber_*.tsv`, `konkordancia/Macula_gorog.tsv` |
| a LXX és a héber szöveg versszintű együtt-előfordulása, Strong-szinten (nem szóillesztés!) | `konkordancia/LXX_versszintu_parok.tsv` (oszlopok: `heber_strong`, `igehely`, `lxx_igehely`, `gorog_strong`, `proveniencia`; a héber alakot a Strong-szám TAHOT- vagy BDB-lemmájából kapod) |
| a héber szó léte és jelentése | `konkordancia/BDB_teljes_unabridged.tsv` (README mellette), `konkordancia/TAHOT_kivonat.tsv` |
| a már javított SECE-forráshibák | `adat/sece_javitas.tsv` |
| kalibráció: 20 sor korábbi ítélete (a 226-ból vett minta) | `naplok/K54_meres/SECE-HEBER-BETUCSERE__2026-12-14.tsv` (a 3. oszlop pl. `G0455 קָרָא ~ קרע` = strong, SECE-alak ~ Macula-alak; a 5. oszlop az ítélet: `VALÓDI` / `ÁLPOZITÍV` / `NEM ELDÖNTHETŐ`) |

## Lépések

1. **Kalibráció, vakon.** Előbb a kalibrációs fájl 20 sorát ítéld meg úgy, hogy az ottani ítéletet nem nézed. Utána vesd össze vele, és az eltérést írd az összesítőbe. A korábbi mérés szerint valódi hiba volt a G0455 (קרא→קרע), a G5166 (ערה→ארה), a G0880 és a G3474. Ha a módszered ezeket nem találja meg, javíts rajta, mielőtt a 226-ra ráengednéd.
2. **Minden nyitott sorra** (226) a három ítélet egyike:
   - **VALODI:** a SECE-alak betűcsere vagy elírás. Tanú kell rá. Erős tanú, ha a LXX versszintű párjaiban a görög Strong-szám a Macula-alak héber Strong-számával sok versben áll együtt, a SECE-alakéval pedig soha vagy csak elszigetelten (ez együtt-előfordulás, nem illesztés: egy-két közös vers nem tanú); vagy ha a SECE-alak jelentése (BDB) nem fér a görög szó jelentéséhez, a Macula-alaké igen. Add meg a javított alakot pontozással, ahogy a SECE írná.
   - **ALPOZITIV:** a SECE-alak helyes, csak a számláló jelezte. Nevezd meg az osztályát:
     - `alakvaltozat`: azonos Strong-szám, írás- vagy szótári változat;
     - `nevmasi_toldalek`: névmási toldalék a Macula-oldalon;
     - `lxx_szovegvaltozat`: a LXX más héber szöveget követ;
     - `mas_alakban_benne`: a SECE-lista a Macula-alakot másik elemként már tartalmazza;
     - `onallo_szo`: két külön, egyaránt valós megfeleltetés;
     - `egyeb`: rövid leírással.
   - **NEM_ELDONTHETO:** nincs elég tanú. Írd le, milyen tanú döntené el.
3. **Ellenőrizd**, hogy egyik VALODI sor sem szerepel már az `adat/sece_javitas.tsv`-ben. Ha mégis, `allapot = mar_javitva`.

## A TSV oszlopai

```
strong	sece_alak	macula_alak	javasolt_itelet	alpozitiv_osztaly	javitott_alak	tanuk	indoklas	bizonyossag	allapot	proveniencia
```

- `strong`, `sece_alak`, `macula_alak`: bájtra az `adat/sece_betucsere_itelet.tsv` sorából, hogy a sor visszakereshető legyen.
- `javasolt_itelet`: `VALODI` · `ALPOZITIV` · `NEM_ELDONTHETO`
- `tanuk`: forrás és szám, alakja (a számok helyén a mért érték): `LXX_versszintu_parok: G2671~H0423 <n> vers, G2671~H5927 <m> vers; BDB: אָלָה curse`
- `bizonyossag`: `biztos` · `valoszinu`
- `allapot`: `uj` · `mar_javitva`
- `proveniencia`: `scope=sece_betucsere_itelet.tsv nem_eldontheto 226 | forras=<a ténylegesen használt fájlok> | modell=<a tényleges modellazonosítód> | ts=<ÉÉÉÉ-HH-NNTÓÓ:PP>`

Az első sor a fejléc, utána pontosan 226 adatsor, a forrástábla sorrendjében.

## Az összesítő (`.md`) tartalma

1. Fejléc: `KÜLSŐ VÉLEMÉNY (DeepSeek Pro, csak olvasó) | modell=… | ts=…`
2. A kalibráció: a 20 soron hány egyezés és hány eltérés; az eltérések egy-egy sorban; megtaláltad-e a négy ismert valódi hibát.
3. Számok: VALODI / ALPOZITIV (osztályonként) / NEM_ELDONTHETO; biztos / valószínű.
4. A VALODI sorok listája: görög szó, SECE-alak → javított alak, egy sor tanú.
5. Módszer röviden: melyik tanút hogyan használtad, és mit nem tudtál kezelni.
6. „Amit nem tudtam eldönteni”: a NEM_ELDONTHETO sorokból mintázatként (ne soronként).

---

# 2. rész — a SECE homonim-alsor 18 nyitott gyanúja (kiegészítés 2026-12-16)

*A szerkesztő kérésére („készits elő újabb feladatot”, majd: „ez nem jobb lett volna egy sece feledatként kezelni?”) a SECE-feladat második része. Alap: `naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md` c) pont; a H2416 két sora a DT1176 szerint független ellenőrzést kér, ez az. A munkamód és a tanúszabály a fentivel azonos. Az 1. rész után kezdd.*

## A probléma

Egy héber Strong-szám alatt néha több, egymástól független szó (homonima) áll; a TBESH ezeket alsorokra bontja (pl. H2254A „to pledge”, H2254B „to destroy”). A görög szó szótári kártyája a héber megfelelő jelentését **egy alsorból**, alapból a fő alsorból veszi. Ha a görög szó egy másik alsor szavának felel meg, az olvasó rossz jelentést lát.

Egy számláló 18 görög–héber párt jelölt meg, amelynél a Macula-tokenek glosszája egy **nem fő** alsorra mutat. Ezekről kell eldönteni, melyik alsor a görög szó valódi megfelelője.

- **Javított példa:** G1311 (διαφθείρω) | H2254 → H2254B („to destroy”); tanú: Mik 2:10 és Préd 5:5 Macula-tokenje. Ilyen sor: `adat/sece_homonim_alsor.tsv` (séma: `adat/SEMA.md` 2.92).
- **Lezárt „nem hiba” sorok:** `adat/sece_homonim_itelet.tsv`, `itelet = nem_hiba` (47 sor, séma: `adat/SEMA.md` 2.97), mintának.

## A 18 nyitott sor (`adat/sece_homonim_itelet.tsv`, `itelet = nem_eldontheto`)

`gorog_strong` · `heber_strong` · gyanús alsor:

G0167 H2930 H2930B · G0458 H6090 H6090B · G1228 H6862 H6862B · G1386 H7423 H7423B · G1404 H8577 H8577N · G1587 H2186 H2186B · G2342 H2416 H2416D · G2374 H5592 H5592A · G2934 H2416 H2416E · G0092 H7451 H7451B · G0093 H7451 H7451B · G2556 H7451 H7451B · G1411 H6635 H6635H · G2462 H6571 H6571A · G2347 H6862 H6862B · G2347 H6887 H6887C · G0447 H8173 H8173A · G0601 H6544 H6544A

Ha a tábla ettől a listától eltér, a tábla az irányadó; az eltérést írd az összesítőbe.

**Ami már ismert (ezeket is vakon ítéld meg, csak utána vesd össze):**
- a G2556 | H7451 a szerkesztői kör szerint `nem_hiba`;
- a H2416 két sora (G2342, G2934) egy korábbi vizsgálat szerint a **H2416C** alsorhoz tartozna, nem a táblában jelölt D/E-hez;
- egy mérés a G1404-et, a G1587-et és a G2342-t valódi hibának találta.

Ha az ítéleted eltér, indokold: éppen ez a független ellenőrzés értéke.

## További bemenet (a fentieken túl)

| mi | fájl |
|---|---|
| a héber alsorok és jelentésük | `konkordancia/TBESH.txt` (README: `konkordancia/TBESH_TBESG_README.md`) |
| a nyitott sorok, a lezárt minták, a javított kapcsolatok | `adat/sece_homonim_itelet.tsv`, `adat/sece_homonim_alsor.tsv` |

## Lépések

1. Minden sorra gyűjtsd ki:
   - a héber Strong-szám alsorait a TBESH-ből;
   - azokat a Macula-tokeneket, ahol a görög és a héber szó együtt áll (vers, héber alak, glossza);
   - a görög szó SECE-meghatározását.
2. Döntsd el, melyik alsor felel meg a görög szónak a **tokenek többségén**:
   - **VALODI:** a görög szó nem a fő alsorhoz tartozik. Add meg a helyes alsort (`H####X`), és legalább egy token-tanút.
   - **ALPOZITIV:** a fő alsor a helyes.
   - **NEM_ELDONTHETO:** kevés vagy ellentmondó token; írd le, mi döntené el.
3. Ha a görög szó mindkét homonimát fordítja, és a tokenek megoszlanak, az `ALPOZITIV`, `megosztott` jelöléssel. A kártyáról nem te döntesz, csak jelzed.

## Kimenet (két további új fájl)

- `naplok/KULSO_CODEX_SECE_elso_kez_homonim_itelet_2026-12-16.tsv`, oszlopai:
  ```
  gorog_strong	heber_strong	gyanus_alsor	javasolt_itelet	helyes_alsor	token_tanuk	tokenszam_alsoronkent	indoklas	bizonyossag	ismerttel_egyezik	proveniencia
  ```
  - `token_tanuk`: legfeljebb 3, pl. `MIC 2:10!9 <héber alak> „<glossza>”`
  - `tokenszam_alsoronkent`: pl. `H2254A:0; H2254B:2`
  - `ismerttel_egyezik`: `igen` · `nem` · `nincs_ismert`
  - `proveniencia`: `scope=sece_homonim_itelet.tsv nem_eldontheto 18 | forras=<a ténylegesen használt fájlok> | modell=<a tényleges modellazonosítód> | ts=<ÉÉÉÉ-HH-NNTÓÓ:PP>`
- `naplok/KULSO_CODEX_SECE_elso_kez_homonim_2026-12-16.md`, az összesítő:
  1. fejléc;
  2. számok (VALODI / ALPOZITIV, ebből `megosztott` / NEM_ELDONTHETO; biztos / valószínű);
  3. a VALODI sorok: a kártyán ma álló jelentés → a helyes alsor jelentése, egy token-tanú;
  4. összevetés az „ismert” pontokkal, soronként egy mondat;
  5. módszer, és amit nem tudtál kezelni.
