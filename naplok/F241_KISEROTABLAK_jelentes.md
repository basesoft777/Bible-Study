# F241 kísérőtáblák (PR #1514): jelentés

## Az ellenőri jelentés (szó szerint)

ELTÉRÉS: 18 tétel

Tétel: a szótári beírások négy kísérőtáblája, PR #1514. Brief és tervtábla-sor nincs (a hívó közölte). Mérce: a szerkesztő mondata (2026-12-24: „Igen, készüljön el a négy táblázat”) és az `SQL_SZOTARKEZELES_TERV_2026-12-24.md` 0. szakasza.
Tartomány: `origin/claude/f241-egyadat-gyujto` (43711bf17) .. `origin/claude/f241-szotar-kiserotablak` (2b5116272). Szint: teljes.
Bemenő listák: A = `origin/claude/f241-ki23-3-szal` e2e2f142b, B = `f241-ki23-4-szal` 0b3f34160, C = `f241-ki23-5-szal` 8d0ada9f7.
A próbák a rendszer ideiglenes mappájában futottak (`C:/Users/bases/AppData/Local/Temp/claude/s/422928493605/scratchpad/`: `proba.py`, `p2.py`, `m2.py`, `mut.py`); a PR munkafáját nem érintettem.
A fájl:sor a PR fejére szól; a sor nélküli hivatkozás függvénynév.

**A három kérdésre röviden**
- Naplósor nem vész el némán, de rossz listasorhoz köthető némán (2 bizonyított út). Az `ellenoriz` elavult térképet és üres értékű döntést is átenged.
- A térkép 48 sorából rossz vagy pontatlan a kötés: a négy `kh`, a `KISERO`, az `lxx`, az `IG44U` egy szócikke; a mai C-fejen hiányzik a `KEZI44`. A gyanús `thayer` sorok kötése jó.
- A teszt bekötése jó, a CI-ben le is futott.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | – | Tényleges: claude-opus-5-6, a kért is ez. A diff tábláiban `modell` mező nincs; a commitok aláírása Sonnet 5.6 (szkript) és Opus 5.6 (térkép). |
| CI | OK | – | `gh run view 51633402439 --json headSha,status,conclusion`: 2b5116272, completed, success. A `futtat.py`-t ezért nem futtattam. |
| code-review (medium) | lefutott, 12 lelet | – | Csak az áll lent, amit magam is igazoltam. Az egyik leletnél a szám eltér: a `kimaradt.tsv` 3 hibás kulcsú sora a mai C-fejen 0. |
| Teszt bekötése (3. kérdés) | OK | `eszkozok/adatvedelem_tesztek.py` `TESZTEK` | A `FUGGO` üres, tehát a teszt kötelező. CI-napló, `feladatkovetes` munka: „== eszkozok/teszt_szotar_kisero.py”, „8 lépés futott, 0 bukott, 0 hiányzik”. Helyben: 19 teszt, OK. |
| **Szkript: kötés** | | | |
| 1. Azonos öt mezős sorok felcserélve | ELTÉRÉS | `szotar_kisero.py` `terkep_epit` | A listában az 1/2 és a 2/2 sort felcserélve: kód 0, p-00003 → 2/2, p-00004 → 1/2. Második út: az A lista 1/2 sora elutasítva, B-ben újra beadva, a `terkep` csak A-val futtatva: kód 0, két naplósor rossz előfordulást és cella-hash-t kap, a B lista kimarad. A-val és B-vel együtt megáll (kód 2). A napló `pozicio` oszlopát a szkript nem veti össze az előfordulással. Érintett: a C listán 103, a B listán 403 ismétlődő öt mezős sor. |
| 2. Részben elutasított lista | ELTÉRÉS | `terkep_epit` | Nem néma: kód 2, a sort megnevezi. De ilyen listához egyáltalán nem készíthető térkép, mert elutasított-lista nem adható meg; a listából sem vehető ki a sor, mert a `koteg` a beíró commit pontos listáját kéri. A beolvasztónak van ilyen módja (`--elutasitott`). |
| Átrendezett lista, kimaradó sor | OK | `terkep_epit` | Eltérő öt mezőnél megáll, térkép nem íródik (a PR tesztje és a saját próbám is). |
| Származtatott és visszavonás-sor | OK | `naplo_olvas` | Mindkettő kimarad, a 4 `csere` sor 4 térképsort kap. Megjegyzés: a térképen nem látszik, hogy egy cserét később visszavontak. |
| 3. `par` | ELTÉRÉS | `terkep_epit`, „pár” | A valódi C listán 9772 sorból 1558 pár nélkül, köztük IG2 1140, IG2SZ 120, IG44 80. Ebből 1186 sornak pontosan egy angol és egy magyar sora van ugyanazzal a scope-pal. Ok: a szkript azonos `regi` + `uj` értéket kér, az igehely viszont az angolban és a magyarban más alakú („Lev 6:22”, „3Móz 6:22”). A kimenet csak a párosítottak számát írja ki. |
| 4. `kh` és `hid` | ELTÉRÉS | `OT_MEZO`, `terkep`, `ellenoriz` | `terkep` a `kh_sorlista.tsv`-n és a `hid_sorlista.tsv`-n: kód 2, „hiányzó oszlop: kulcs, mezo”. 13 732 + 2 sor nem térképezhető és nem kapuzható, pedig a döntéstérképben van soruk. A szkript leírása nem mondja ki, hogy ezek kívül esnek. |
| **Szkript: kapu** | | | |
| 5. `ellenoriz`, elavult vagy üres térkép | ELTÉRÉS | `ellenoriz_adat` | Csak az azonosítót nézi, az pedig sorszám. Másik tartalommal újraépített napló + régi térkép: kód 0, „rendben: 4 csere-sor”. Nem létező listára mutató térkép: kód 0. Üres napló + üres térkép: kód 0, „rendben: 0 csere-sor”. |
| 6. `ellenoriz`, üres értékű döntés | ELTÉRÉS | `ellenoriz_adat`, `van` | Átmegy (kód 0): `dontesszam` üres és `mondat_helye` = „később”; `dontesszam` = „?”; „nincs”; „D999”. Két egymásnak ellentmondó döntéssor ugyanarra a párra: kód 0. Megfogja (kód 1): mindkét mező üres, szóköz vagy „-”. |
| Hiányos vagy kettőzött térkép, hiányzó döntéssor | OK | `ellenoriz_adat` | Kód 1, a párt kiírja. |
| **Szkript: köteg** | | | |
| 7. Generátorból jövő változás | ELTÉRÉS | `koteg` | A leírás 2. pontja szerint a KI23.7 átváltás 232 sora és a Thayer zsoltárszámai a generátor commitjával ide kerülnek. A `koteg` naplót, `csere` sort és térképet kér, ilyen sor nem vehető fel. |
| 8. Visszavont, majd újraírt napló | ELTÉRÉS | `koteg`, `git log --reverse -S` | Próba: napló beírva, törölve, bővített listával újraírva: kód 2, „a beadott lista pontos változata nincs a beíró commitban”, mert a legelső, visszavont commitot találja meg. Nem néma, de a helyes állapotot elutasítja. |
| **Szkript: nyitott** | | | |
| Be- és kimeneti darabszám | OK | `nyitott_fajl` | Beépített beállítás, A/B/C refekkel: 1024 = 920 kiszűrt + 104; 234 = 89 + 145; 68; 132; 5; 5; 58; 14 488. Összesen 15 005 sor, helyezhető 14 863; sor nem veszett el. |
| 9. „Helyezhető”, de nem egyértelmű | ELTÉRÉS | `nyitott_fajl`, `u['regi'] in szoveg` | A 14 863-ból 4026 sor régi alakja többször áll a cellában (jel_nyitott 4012, nyitott 8, atvaltas_nyitott 5, kimaradt 1), és a kimenetben nincs előfordulás-oszlop. A forrásban megvan (`elofordulas`, ill. `hanyadik`), a szkript elhagyja. Példa: `bdb_igehely:nyitott:12`, 3 hely. |
| 10. Magyar BDB-sor rossz táblára írva | ELTÉRÉS | `_BDB_KULCS` | A `bdb_igehely/nyitott.tsv` 4 sorában a `sorszam` „…/forditas_hu” alakú; a kimenet `adat/bdb_szakaszok.tsv`-t és nem létező kulcsot ír (`helyezheto=nem`). A jó tábla az `adat/forditasok.tsv`. |
| 11. A `bdb_pr` lánc kimarad | ELTÉRÉS | `ALAP_BEALLITAS` | Hat nyitott fájl áll a PR fájában (`naplok/BEOLVASZTAS/bdb_pr/nyitott_*.tsv`), 1775 adatsorral (743, 621, 321, 74, 14, 2). A beépített beállítás nem ismeri őket, és ezt a futás nem jelzi. |
| 12. Elgépelt vagy hiányzó céltábla | ELTÉRÉS | `Tablak.cella` | A tábla nevét elrontva: kód 0, „helyezhető 0”. Az olvasási hiba ugyanúgy látszik, mint a valódi „nem található”. |
| Ítéletfájlok | OK, megjegyzéssel | `iteletek_betolt` | Felismeri: `itelet_vak` (751 kulcs), `itelet_kezi` (69), `lsj_vak_itelet` (274), `lxx_vak_itelet` (80), `be_kezi`. Nem ismeri a `thayer/vak/versszam_itelet.tsv` és a `bdb_jel/vak/itelet_jel.tsv` alakját: hibával megáll, nem néma. |
| `koteg --ki` alapmappája | NEM ELLENŐRIZHETŐ | `koteg` | Kódolvasás: a létezést a futtatás mappájához, az olvasást a repó gyökeréhez méri. Próbával nem igazoltam. |
| **Döntéstérkép (2. kérdés)** | | | |
| 13. Hiányzó pár | ELTÉRÉS | `dontes_terkep.tsv` | `szotar_kisero.py parok` a nyolc listán: 49 pár, a térképben 48. Hiányzik: `bdb_igehely`, `igehely`, `KEZI44` (6 sor, H3051). **Helyes: D86.** A csoport a C ág 8d0ada9f7 commitjával jött (18:23), a PR feje 18:12-es, tehát nem a kapitány mulasztása. A KI24.2 listájának sincs sora, pedig a leírás kb. 4 párt várt. |
| 14. A négy `kh` sor (nem három) | ELTÉRÉS | `dontes_terkep.tsv` | A D56 csak a beírás módjáról szól, a hivatkozások megtartásáról vagy elhagyásáról nem. A lista saját `indok` mezője nevezi meg az alapot. **Helyes:** `KH_KIESIK` és `KH_JELOLT`: DT650; `KH_MEK_UJ`: DT650 és DT651 (egyetlen tanú, a D56 kéttanús szabálya nem is fedné); `KH_KETTOZOTT`: DT707. Mellettük a D56 maradhat a beírás alapjaként. Hely: `DONTESEK.md`. |
| `hid` D56-tal | OK | `dontes_terkep.tsv` | Mindkét sor tanúja LXX_OS + TAGNT, két tanú: ez a D56 „Tanú” pontja. Érdemes hozzáírni: a 89 `lxx` csere következménye. |
| 15. `lxx` | ELTÉRÉS | `dontes_terkep.tsv` | Az indok („a görög–héber párosításra két tanú”) a D62 6. pontja, az pedig a TAHOT és a Macula viszonyáról szól. A 89 sor tanúi mind LXX_OS + TAGNT. **Helyes: D56 (két független tanú)**, ugyanúgy, mint a `hid` sornál. |
| 16. `KISERO` | ELTÉRÉS | `dontes_terkep.tsv` | Az indok téves: nem magyar puszta számokról van szó. Mind a 14 sor angol cella (`adat/bdb_szakaszok.tsv`, pl. H2091 „3:22” → „Exod 3:22”), és mindnek két tanúja van (SEFARIA_BDB + MACULA_HEBER). **Helyes: D62 (két tanú); a fő igehelycsere kísérője.** |
| 17. `IG44U` | ELTÉRÉS | `dontes_terkep.tsv` | A D96 13 szócikket nevez meg; a csoport 12 szócikkéből 11 ezek közül való. A H1984 (Péld 31:38 → 31:28) nincs köztük, két tanúja van. **Helyes: D96, a H1984-re D62.** |
| 18. `IG2K`, `IG2SZ`, `SZ87`, `SZSH`: a mondat helye | ELTÉRÉS | `dontes_terkep.tsv` | A döntésszám (D62) jó, a hely nem elég. `IG2K`, `IG2SZ`: a „kapitányi döntés” helye nincs megadva; ez a `KI23_5_dontesek.md` 1. pontja, a repón kívül. `SZSH`: az egyenkénti olvasás nem a D62-ben áll, hanem ugyanott a 2. pontban. `SZ87`: a 120 sorból 86-nak csak a Sefaria a tanúja, 34-nek kettő; a sorba a D62 „a Sefaria egyedül is elég” pontja is kell. |
| `KOT` | OK | – | 47 sor, mind SEFARIA_BDB + MACULA_HEBER. A D62 a kötést név szerint nem említi; a kéttanús alap a D56. |
| Többi `bdb_igehely`, `bdb_jel` | OK | – | IG2, IG2H, BT2, KEZI, SZ2, SZ7, SZ160 két tanú (D62). SZS és SZV: D62 1. pont. IG44: D86. BTS 13 + BTV 1 = a D95 14 helye. H3334: SEFARIA_BDB + TAHOT. |
| `thayer` `filemon` | OK | – | 256 sor, mind TAGNT + MACULA_GOROG. A D62 a Filemont név szerint nem említi; a kéttanús alap a D56. |
| `thayer` `versszam` | OK | – | 26 sor = 13 hely angolul és magyarul; D78, „13 igazoltan hibás versszám”. |
| `thayer` `ketseges_nev`, `b78:*`, `arva_jel`, `heber_sorrend`, `beszuras` | OK | – | Az átemelt sorok összege 848, a D84 1. pontja „kb. 850”-ről szól; a sorok indoka is ezt a mondatot idézi. |
| `thayer` `b78:heber_betu` TAHOT | OK | – | 3 sor, TAHOT + MACULA_HEBER. A héber szóra a kettő egy tanú volna (D62 6.), de a Macula itt a görög–héber párosítást igazolja (G5310, G1478, G4435), arra kettőnek számítanak. |
| `thayer` `alaki:et_torles` | OK, megjegyzéssel | – | A D62 7. pontja 62 sort említ, a listán 401 áll. A D59 (alaki javítás) is ide írandó. |
| Többi `thayer`, `lsj` | OK | – | `potlas` D65; `jel` D78 és D84 2.; `sofista` D84 4.; `lsj_potszoveg_perseus` D71; `lsj_potszoveg_torles` D71 kiegészítése (656 − 4 = 652). |
| **Kötelező lista** | | | |
| Törölt sorok | OK | – | `git diff --numstat`: +923, −1; az egy törölt sor a `TESZTEK` lista záró sora. |
| Kulcstartomány | ELTÉRÉS, l. 13. | – | 48 a 49 párból. |
| Nulla-diff hatóköre | OK | – | Adattábla, konkordancia, beolvasztó, meglévő napló nem változott. Valódi beírási naplón a `terkep`, az `ellenoriz` és a `koteg` nem futott. |
| Adattáblák sorszáma | OK | – | `adat/` és `konkordancia/` alatt nincs változott fájl, Δ = 0. |
| ⛔ pontok | – | – | Brief nincs. |
| A1 | OK | `dontes_terkep.tsv:1` | A tábla `manual`-nak jelöli magát. A listák commitja nincs benne. |
| A2 | OK, megjegyzéssel | PR-szöveg | „ilyen napló a közös beírásig nincs”: beolvasztó-alakú napló már van a fában (`sece` 114, `sece_itelet` 40, `bdb_pr` 51 611 `csere` sor), próbára használható volna. |
| A3–A6 | nem érintett | – | A diffben tanulmány, motívum és lapszöveg nincs. |

## Az eltérések súly szerint
1. **A kapu hamis zöldet ad:** 5. (elavult térkép), 6. (üres értékű döntés), 1. (néma rossz kötés).
2. **Rossz vagy hiányzó döntés:** 14. (`kh`), 13. (`KEZI44`), 16. (`KISERO`), 17. (H1984), 15. (`lxx`), 18. (a mondat helye).
3. **A leírásból kimaradó láncok és sorok:** 4. (`kh`, `hid`), 11. (`bdb_pr`), 7. (generátoros változás), 2. (elutasított sorú lista).
4. **Félrevezető kimenet:** 9. (4026 nem egyértelmű hely), 3. (1186 pár nélkül maradt sor), 10., 12.
5. **Téves megállás:** 8.

## A javítás (2026-12-24, Sonnet)

**Mért lelet:** a 18 tételből 18 javítva; a bukó próbák a 2b5116272 fejű kódon mind a 18 tételre buktak (41 tesztből 17 bukás, 5 hiba), a javított kódon 41/41 zöld, 5 másodperc; `teszt_adatvedelem_tesztek.py` 5/5 zöld.

`proveniencia: scope=origin/claude/f241-ki23-3-szal@e2e2f142b, f241-ki23-4-szal@72caf7162, f241-ki23-5-szal@96d36d5eb | forras=eszkozok/szotar_kisero.py (parok, nyitott, ellenoriz) és ideiglenes mérőszkript | ts=2026-12-24`

### Tételek

| tétel | javítás |
|---|---|
| 1 | a kötés az `ok`, a tanúk, a proveniencia és az indok egyezését is kéri; az azonos cellát azonosan cserélő soroknál az `elofordulas` (k/n) a napló `pozicio`-jával egyezzen, különben megállás |
| 2 | `--elutasitott LISTA=FÁJL`; nem egyértelmű vagy nem illő elutasított sornál megállás |
| 3 | `par`: azonos scope egy angol és egy magyar sora is pár; a többi `nincs_par` vagy `nem_egyertelmu`, a futás kiírja a számokat |
| 4 | a kh és a híd sorlistája a sornaplóval térképezhető és kapuzható (`karoli_kh` → `kh`, `lxx_hid` → `hid`) |
| 5 | a térkép fejléce a napló `csere` sorainak és a listáknak az ujjlenyomatát hordozza; elavult térkép, hiányzó lista, üres napló: megállás; a `bdb_pr` saját alakja elfogadott, a kimenet kimondja, hogy ott nincs hash |
| 6 | döntésérték csak létező `D`, `DT` vagy helyőrző; ellentmondó döntéssorok: hiba |
| 7 | `koteg --generator --lanc --commit` |
| 8 | a beíró commit a legfrissebb, amely az első naplósort mai alakjában, a lista pontos változatával írta be |
| 9 | több előfordulás, több sor vagy több jelölt: `helyezheto=nem_egyertelmu`; új `elofordulas` oszlop a forrás sorszámával |
| 10 | a `…/forditas_hu` sorszám az `adat/forditasok.tsv`-re mutat |
| 11 | a `bdb_pr` hat nyitott fájlja a beépített beállításban |
| 12 | hiányzó céltábla vagy oszlop: hiba (kilépési kód 2) |
| 13–18 | a döntéstérkép 11 sora javítva, a KEZI44 sora új; a DT650, DT651, DT707, D56, D62, D86, D96 szövege beírás előtt elolvasva |

### Mérés a mai fejeken

- Párok: 49 (27 847 listasorból), a döntéstérképben 49 sor; sor nélküli pár 0, pár nélküli sor 0, érvénytelen döntésazonosító 0.
- `par` a KI23.5 listán (9772 sor): 9400 párban, 79 `nincs_par`, 293 `nem_egyertelmu` (az ellenőrnél 1558 pár nélküli volt).
- Nyitott-tábla: 16 794 sor = 11 998 helyezhető + 4637 nem egyértelmű + 159 nem; elveszett sor 0.
- A pozíció-ellenőrzés a KI23.5 listán szimulált beírással (9772 sor, ebből 103 ismétlődő öt mezős): hamis megállás 0.

### Nyitott az 1. javítás után

A lenti „52 pár” hibás szám volt: a `bdb_pr` naplón 55 pár állt döntéssor nélkül (a kapu a térképsor nélküli sorok három párját eltakarta; 2. kör, Ú9). A lista minden tételét a 2. javítás rendezte vagy lent megnevezi.

- `ellenoriz` a valódi `bdb_pr` naplón 1-es kóddal áll meg: 112 `csere` sornak nincs sora a `bdb_pr/azon_terkep.tsv`-ben, és 52 `bdb_pr` párnak nincs döntéssora. Egyik sem tartozik a 18 tételhez; a kapitány dönt.
- Valódi KI23.3–KI23.5 beírási napló még nincs, ezért a `terkep` és a `koteg` valódi naplón nem futott; a sornaplós út csak mintán.
- A KI24.2 listájának nincs döntéssora (a lista a repón kívül).
- A `KI23_5_dontesek.md` a repón kívül áll; a döntéstérkép három sora erre hivatkozik.
- A `bdb_pr` térképalakban nincs hash, ott az elavulás nem ellenőrizhető.

## A 2. javítás (2026-12-24, Sonnet; a 2. ellenőri kör Ú1–Ú9 tétele)

**Mért lelet:** a 9 tételből 9 javítva; a 11 új próba a baee52aec kódján mind bukik (8 bukás, 3 hiba), a javított kódon 52/52 zöld. A `bdb_pr` naplón a kapu 0-val zár: 51 611 `csere` sor, mindnek egy térképsora és döntéssora.

`proveniencia: scope=origin/claude/f241-ki23-3-szal@34d436c13, f241-ki23-4-szal@72caf7162, f241-ki23-5-szal@83aec7205 | forras=eszkozok/szotar_kisero.py (potlas, ellenoriz, nyitott) és ideiglenes mérőszkript | ts=2026-12-24`

| tétel | javítás |
|---|---|
| Ú1 | a sorlista-kulcsot csak a `kh`, `hid` alakú sornaplón kéri; a `versszam` sima cellakulcsa olvasható |
| Ú2 | a git kimenetéről csak a sortörést vágja le, a sorvégi tab a sor része marad |
| Ú3 | ismétlés csak azonos beíró commitnál; a generátoros út elutasítja a listát nem változtató commitot |
| Ú4 | új `elvetett_uj` oszlop (1138 sor); elvetett alak nem kerül `javasolt_uj`-ba, másik láncból sem |
| Ú5 | a fejléc szerint a repó másik táblájából generált tábla (`# GENERÁLT` + `# forras:` tábla) nem célhely: `bdb_szakasz_hu` → `forditasok.tsv`, `thayer_szakaszok` → `Thayer_teljes.tsv`. A külső adathalmazból importált tábla (pl. Macula) célhely marad |
| Ú6 | a `tabla`, `kulcs`, `mezo` oszlopban helyenként egy elem, azonos sorrendben |
| Ú7 | a térkép (és a pótlás) fejlécébe a feloldott commit-azonosító kerül |
| Ú8 | ha két azonos csere közt egy sor újra előállította a régi alakot, a k/n nem vethető össze, nincs megállás |
| Ú9 | a döntés nélküli párokat minden `csere` soron számolja |

### A `bdb_pr` napló

- Térképsor: a 112 kimaradt sor a `bdb_pr/kisero_terkep.tsv`-ben (új `potlas` parancs): 87 listasorhoz kötve, 25 `visszavont`. A napló és az `azon_terkep.tsv` nem változott.
- Döntéssor: mind az 55 pár sort kapott a `dontes_terkep.tsv`-ben, a sorok `indok` mezője alapján (`manual`): D76, D79, D56, D62, DT-F241kibdba, DT-F241kibdbb, DT-F241kibdbf.

### Nyitott-tábla a mai fejeken

16 776 sor = 12 360 helyezhető + 4294 nem egyértelmű + 122 nem (a baee52aec kódján ugyanezen a bemeneten 12 016 + 4638 + 122).

### Nyitott

- Lezárva (a kapitány, 2026-12-25): a `bdb_pr-35656` és a `bdb_pr-39014` marad, a D62 1. pontja fedi (a BDB eldöntetlen igehelyén az idézett vers egyedül is elég tanú). A régi vers egyiknél sem létezik (3Móz 18:33, 23:47); a H7903 a 3Móz 18:23-ban áll, az állatra vonatkozó idézettel egyezően, a H6133 egyetlen helye a 3Móz 25:47. `scope=H7903, H6133 | forras=konkordancia/TAHOT_kivonat.tsv | ts=2026-12-25`
- A D76 a rés–dálet, B78, hivatkozás és „[…]” csoportban csak az igazolt cserét hagyja meg. A döntéstérkép a napló `indok` mondata alapján rendeli a D76-ot; a BDB-igehelyek egytanús sorára a D62 1. pontja áll (egyértelmű vers, ellentmondó tanú nélkül); más hibafajtára ez nem terjed ki, ott soronként nincs ellenőrizve.
- A pótlás és a térkép a `bdb_pr` saját alakú `azon_terkep.tsv`-jén továbbra sem tud hash-t ellenőrizni.
- A `thayer_szakaszok` helyett a teljes szócikk a célhely, ezért ott a többször álló alak `nem_egyertelmu`.
- Valódi KI23.3–KI23.5 beírási napló még nincs.
- A KI24.2 listájának nincs döntéssora (a lista a repón kívül); a `KI23_5_dontesek.md` a repón kívül áll.
