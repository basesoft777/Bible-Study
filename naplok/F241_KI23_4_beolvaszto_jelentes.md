# KI23.4 — a beolvasztó bővítése a Thayer átemelt soraira

**Mért lelet:** 1031 átemelt sor — mind átment másolaton (bukó sor nincs), a teljes csereterv 3341 sora is, 0 elutasítottal; a 10 kizárt sor és a G1487 bukik.

`scope=F241-KI23.4 beolvasztó, másolaton (alap: 5341637f0) | forras=origin/claude/f241-ki23-4-thayer-elokeszites (4b9bc5cd2) irhato_csereterv.tsv, eszkozok/beolvaszto/beolvaszt.py 8dbeccdc3 | ts=2026-12-23`

Gazda: claude-opus-5-6. Adattábla nem változott, valódi jegyzéksor nem készült (a beíró gazdáé).

## 1. A nyolc pont
| Pont | Eredmény |
|---|---|
| 1. láncprofil | `atemelt.PROFILOK`: `bdb_pr` és `thayer`; a BDB állandói és szabályai változatlanok |
| 2. két soros jegyzék | láncanként egy sor, kötött sorrendben, a `bdb_pr` kötelező |
| 3. osztályok | kilenc, mind tartalmi szabállyal: `atemelt_thayer.py` |
| 4. `ok` → osztály | `OK_OSZTALY`, egy az egyhez; más párosítás bukik |
| 5. tiltólista | `naplok/BEOLVASZTAS/thayer/elutasitott_cserek.tsv`: 10 hely (8 a 10 kizárt sorból, 2 a G1487), ezeknek a helyükön, változatlan szélekkel kell megmaradniuk (7. pont), a `thayer` napló megléte után más láncról sem |
| 6. lenyomat | `lenyomat <napló> --csere <terv> --alap <commit>` előre kiszámolja; a beírás csak pontosan ezt a naplót engedi |
| 7. minőségőr | az `atemelt_parok` mindkét rögzített naplót olvassa |
| 8. tesztek | `test_zc1`–`test_zc12`, a minőségőrnél AT7 és AT8 |

Átemelt sorok osztályonként: árva jel 342, héber szórend 309, „[…]” 179, zárójel 91, kétséges név 42, egyéb 34, héber betű 15, beszúrás 15, *A szofista* 4.

## 2. Mérések
- **Teljes lánc tiszta másolaton:** tervezett lenyomat kétszer, több mint egy perc különbséggel: azonos. Beírás: 3341 csere, 288 származtatott, 2460 változott cella. Utómérés: 0 bukott, `RENDBEN`.
- **Tiltott helyek:** a beírt másolaton, másik láncról 16 próba; mind „tiltólistás csere él”. A G1487 `Filem`, `Filemon`, `Philem` és `Phm` alakja is, két tanúval.
- **Tesztek:** a beolvasztó 107 tesztje zöld (ebből 100 a régi, változatlan szöveggel); a minőségőr tesztje zöld.

## 3. Amit a beíró gazdának tudnia kell
- A menet: `eszkozok/beolvaszto/README.md`, „A Thayer-lánc átemelt sorai”. Az `--alap` a két lépésnél ugyanaz a commit.
- A jegyzéksorral együtt a `test_za1` várt láncnévsora is bővül.
- A fenti lenyomat próbaérték; a valódi alappal újra kell számolni.
- 14 fordítássor `forras_hash`-e a beírás után sem a mai szakaszé; ezt az eszköz kiírja, az átadó 13 beszúrásos esetet és a G4151-et említi.
- Amíg a `thayer` napló nincs meg, a tiltólistája más láncot nem állít meg.

## 4. Talált hiba
- A `teszt_minoseg.py` az 5341637f0 commiton bukott, mert a tesztjegyzék nem követte az engedélylista három új oszlopát. Itt javítva; a rebase-nél a BDB-lánc esetleges saját javításával ütközhet.

## 5. Az ellenőri kör és a javítás
Egy Opus-kör, 8 lelet, mind javítva (`8dbeccdc3`). Második kör nem volt; a javítást teszt igazolja.

| Lelet | Javítás | Teszt |
|---|---|---|
| 1. a lenyomat a futás percétől függ (blokkoló) | az első napló időbélyege az alap commité | `zc1`, léptetett órával |
| 2. szórend és „szóra” minta | csak összefüggő, tisztán héber szósor; kötött mondatminta | `zc4` |
| 3. héber betű | zárt lista, 15 sor | `zc4` |
| 4. zárójel | szám és szó nem olvadhat össze; egy kivétel név szerint (G2775) | `zc4` |
| 5. „[…]” | a BDB `csak_jelet_ir` szabálya is feltétel | `zc4` |
| 6. kétséges név | zárt lista, 42 hely | `zc4`, `zc5` |
| 7. tiltólista más alakban | a tíz helyen a felsorolt más alakok buknak; a mai szabály: 7. pont | `zc7` |
| 8. elavult jegyzékfejléc | javítva | – |

## 6. Az új alapon mérve (B0, 2026-12-24)
`scope=241 KI23.4 beolvasztó, eldobható klónban (alap: d1f99cf14, benne a gyűjtőág af58be493 feje a beolvadt #1508-cal) | forras=irhato_csereterv.tsv (origin/claude/f241-ki23-4-thayer-elokeszites, a 4b9bc5cd2 óta változatlan), eszkozok/beolvaszto/beolvaszt.py d1f99cf14 | ts=2026-12-24`

- Rebase helyett sima merge, mert az ág már fel volt töltve. Ütközés egy fájlban, két helyen; mindkét oldal megmaradt. A `KEZI_FAJTAK` név a kódban és a táblákban nincs meg, csak két naplófájl szövegében említik.
- Csereterv: 3341 csere, ebből 1031 átemelt és 1895 alaki, 288 származtatott, 2460 változott cella, 0 elutasított; az utómérés `RENDBEN`.
- A BDB- és a Thayer-napló együtt mérve (még a d9f8a2ab5 alapon, azonos kóddal és adattáblákkal): 54952 csere, 0 bukott, `RENDBEN`. Archívum nélkül (`--archivum-nelkul`, üres archívummappával) `RENDBEN (a kimaradt rész nélkül)`; ott 3061 egyedi Sefaria-idézet szövege nincs ellenőrizve.
- Tesztek: a beolvasztó 113 tesztje és a `teszt_minoseg.py` zöld.
- A klón lenyomata próbaérték: a valódi beíráskor újra kell számolni.

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 8 tétel

Brief: `KI23_4_beolvaszto_brief_helyi.md` | tartomány: `5341637f0..3cc80e16c` (egy commit) | szint: teljes, a hívó öt pontjára szűkítve | modell: claude-opus-5-6 (kért: opus) | futtatás: saját klónok a scratch-mappában (`fe/m`, `fe/m2`, `fe/m3`); a munkafa a végén tiszta.

A „másolaton” próbáknál a jegyzéksort a próba a tervezett lenyomattal töltötte ki, ahogy a README menete előírja.

## Leletek, súlyosság szerint

### 1. A tervezett lenyomat percenként más, ezért a README beírási menete nem végezhető el (blokkoló; hibás adat nem jut be)
- **Ok:** a származtatott naplósorok `proveniencia` mezőjében a futás perce áll (`beolvaszt.py:1749` `_most()`, `%Y-%m-%dT%H:%MZ`; használja a `_szarmaztatott_sor`, `:1753`). A valódi csereterv 288 származtatott sort ad. A teljes napló hash-ét rögzítjük, a beírás viszont új perccel állítja elő.
- **Lépés:** `beolvaszt.py lenyomat naplok/BEOLVASZTAS/thayer/naplo.tsv --csere irhato_csereterv.tsv --alap 3cc80e16c`, kétszer egymás után.
- **Kimenet:** 18:24:37Z előtt `sha1=243026da…`, 18:25:08Z előtt `sha1=09adfe46…`, ugyanazzal a `bajt=1368447`-tel. A korábban kapott lenyomatot (`35be37c7…`) a jegyzékbe írva a beírás megáll: `HIBA: atemelt_nincs_rogzitve: … a napló eleje nem a rögzített (hash-eltérés)`, `semmi nem íródott`.
- **Következmény:** a lenyomat, a jegyzéksor és a kb. 40 mp-es beírás ugyanabba a percbe kellene essen. A `test_zc1`–`zc3` ugyanezt a menetet járja végig származtatott sorral, így perchatáron elbukhat. Saját próbasoromban egy hívás így bukhatott el; az okát ott külön nem igazoltam, háromszori ismétlésre nem jött elő.
- **Javaslat:** a tervezet ideje legyen rögzített bemenet, például `--ts`, vagy a `lenyomat --csere` írja ki a kész naplót egy megadott helyre. Másik út: a hash a `ts=` mező nélkül számoljon. Teszt: a `_most` két különböző értékével a tervezet és a beírás is egyezzen.

### 2. `szorend` és `egyeb`: a héber szavak magyar szövegen át is helyet cserélhetnek (hibás adat bejuthat, ha a cseretervbe kerül)
- **Hely:** `atemelt_thayer.py`, `_atrendezes`. Csak azt nézi, hogy a nem héber szavak a helyükön maradnak-e.
- **Lépés (G1105 sz2, valódi cella):** „עָנָן szóra, felhő, 5Móz 4:11, stb., és a עֲרָפֶל” → „עֲרָפֶל szóra, felhő, 5Móz 4:11, stb., és a עָנָן”, `ATEMELT::szorend`. A „felhő” jelentés és az igehely így másik szóhoz kerül.
- **Kimenet:** tervezet 0 elutasított, `--ir`: `írva: 3 fájl`, `utomeres`: `RENDBEN`.
- **A valódi terv nem érintett:** 0 olyan sor van benne, ahol a mozgó héber szavak közt más szöveg áll.
- **Javaslat:** csak összefüggő héber szósor legyen átrendezhető. Ez a mai terv egyetlen sorát sem buktatja.
- **Rokon, enyhébb:** az `egyeb` „szóra” mintája a mondat többi részét nem köti. A „Septuaginta nem a … szóra” és a „Septuaginta utal. Ez vonatkozik a … szóra” is átmegy (egységpróba).

### 3. `heber_betu`: bármely vers bármely szava igazolja, a pontozás pedig szabad (hibás adat bejuthat, ha a cseretervbe kerül)
- **Hely:** `atemelt_thayer.py`, `_heber_betu`.
- **Lépés (G2476 sz6, valódi cella):** „עָמַד” (állni) → „עָבַד” (szolgálni), tanú: `MACULA_HEBER::Hag 2:23::nem_dont::עַבְדִּ` („szolgám”). A versnek nincs köze a szócikkhez, a tanú `nem_dont` ítéletű, és a pontozása is más.
- **Kimenet:** a 2. lelettel együtt beíródott, `utomeres`: `RENDBEN`.
- **Egységpróbán átment még:** אֵל → עַל, לֹא → לוֹ, אָב → אֵם, שָׂדֶה → שֹׁרָּה.
- **A pontozásról a docstring téved:** az `atemelt_irasok` azért hagyja ki a `thayer` láncot, mert „az osztály szabálya … a pontozásra is kiterjed”. Ennél az osztálynál ez nem igaz, és a kihagyás miatt az `utomeres` nem is jelzi.
- **A valódi terv:** 15 sor, mind 14 tanús sora `nem_dont` ítéletű, az egy tanú nélküli a `BETU_ZART` sora.
- **Javaslat:** zárt lista mind a 15 sorra (mint az `EGYEB_ZART`). Ennyi sornál ez egyszerűbb, mint a szabály finomítása.

### 4. `zarojel`: a jel törlése két számot vagy szót összeolvaszthat (hibás adat bejuthat, ha a cseretervbe kerül)
- **Hely:** `atemelt_thayer.py`, `_zarojel` utolsó feltétele. Az „és” miatt elég, ha a zárójel nélküli alak egyezik. Ha a teljes szám a `regi`-ben áll, a szélvizsgálat (`atemelt_szel`) sem veszi észre, mert csak a csere szélét méri.
- **Lépés (G1813, valódi cella, „Jel 3:5 (Ps. 68(69):”):** „68(69” → „6869”, `ATEMELT::zarojel`.
- **Kimenet:** beíródott, `utomeres`: `RENDBEN`. Egységpróbán „nem(csak” → „nemcsak” és „12)3” → „123” is átment.
- **A valódi terv:** egyetlen összeolvadó sor van, „ανα(κεφαλαιόω” → „ανακεφαλαιόω”; ez jó csere.
- **Javaslat:** a számok sora (`atemelt.szamok`) nem változhat. A szóösszeolvadás csak görög szónál vagy név szerint menjen.

### 5. `kiesesjel`: a jel mellett a szóközöket is átírhatja (hibás adat bejuthat, ha a cseretervbe kerül)
- **Hely:** `atemelt_thayer.py`, `_kiesesjel`: minden szóközt kivesz az összevetés előtt.
- **Lépés (G0080, `thayer_szakaszok.tsv`, valódi cella):** „3:10, ;” → „3:1 0, […];”.
- **Kimenet:** beíródott, `utomeres`: `RENDBEN`. Egységpróbán „nem igaz, ;” → „nemigaz, […];” is átment.
- **Javaslat:** a BDB-lánc meglévő szabálya, az `atemelt.csak_jelet_ir` legyen itt is feltétel. A valódi 179 sor mind átmegy rajta (lefuttatva).

### 6. `ketseges_nev`: a modern szerző és a rövidített Platón-hely kizárása hiányos (hibás név bejuthat, ha a cseretervbe kerül)
- **Hely:** `atemelt_thayer.py`, `_MODERN_RX`, `_SZOFISTA_RX`, `hely_baj`. A docstring szerint „Platón művénél és a modern szótárcímnél nem” írhat.
- **Valódi cellák, ahol a `hely_baj` engedne, pedig E. A. Sophocles, a modern szerző áll ott (7):** G2443 sz10, sz10~11 és sz15 („Sophocles, mint fent”), G2443 sz18 („Sophocles professzor”), G3756 sz2 („Sophocles, Hist. of Greek Alphab.”), G4521 sz6 („prof. Sophocles”), G4608 sz2 („Sophocles pedig Lex.-ében”).
- **Egységpróbán átment:** „Plat. Sophocles 222 a”, „Plato, Sophocles 222 a”, „Platón Theait. 1; Sophocles 222 a”.
- **A valódi terv nem érintett:** a 42 sor közt ilyen hely nincs.
- **Javaslat:** a 7 hely név szerint a tiltólistára, vagy a 42 engedett hely zárt listára.

### 7. Tiltólista: a tiltott tartalom más alakban átmegy (hibás adat bejuthat, két tanúval is)
- **G1487, magyar:** „Fil 1:18” → „Filemon 1:18” és „Philem 1:18” átmegy, a `thayer` és az `l1` láncon is, a hamis csere eredeti két tanújával (`TAGNT` és `MACULA_GOROG`, Filem 1:18, εἰ). Kimenet: `csere: 1 … elutasított: 0`. Ez a lenyomat rögzítése után is nyitott út, mert nem átemelt sor.
- **G1487, angol:** a „Filemon”, „Philem” és „Phlm” alak a `tilto_el` közvetlen próbáján átment; teljes láncon nem futtattam.
- **Tiltott szórend harmadik sorrendje:** G2476 („קוּם נִצַּב עָמַד”), G1188 („לִימִין יָשַׁב פְּ”) és G4750 („אֶל־פֶּה דִּבֶּר פֶּה”) `ATEMELT::szorend` sorként a tervezeten 0 elutasítottal átmegy. Ezekre a vak ítélet a nyers alakot tartotta jobbnak vagy egyformának. A lenyomat rögzítése után ez az út zárva van.
- **G1105:** a „szóra” → „fordítására” és „fordításaként” alakot a `tilto_el` nem tekinti tiltottnak; átemelt sorként nem mehet, két tanúval mehetne.
- **Ami bukik:** a felsorolt pontos csere, bővebb környezettel, két lépésre bontva, ponttal („Filem. 1:18”), mindkét láncról.
- **Javaslat:** a listára további sorok a G1487-hez (Filemon, Philem, Phlm). A három szórendhelyen a cella héber szavainak bármely átrendezése legyen tiltott.

### 8. Elavult szöveg a jegyzékben (apró)
- Az `eszkozok/beolvaszto/atemelt_naplok.tsv` fejléce ma is ezt mondja: „Pontosan egy sor.” A kód láncanként egyet, összesen kettőt enged. A `Rogzitett` docstringje („egyetlen sora”, `beolvaszt.py:1977`) ugyanígy régi.
- **Javaslat:** a fejléc a kóddal együtt javuljon, mert a beíró gazda ebbe a fájlba ír.

A 2–6. leletnél közös: rossz sor csak úgy jut be, ha már a lenyomat rögzítése előtt a cseretervben áll. A mai terv ilyen sort nem tartalmaz. A brief viszont osztályonként tartalmi szabályt kér, és a README szerint „ami a szabályon túl változtat, bukik”.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért `opus`, tényleges claude-opus-5-6; a diffben nincs `modell` mező |
| 1. kerülőút | OK | `beolvaszt.py:1075`, `:2534` | A `test_zc*`-tól független próbasor, 4 átemelt sorral. Semmi nem íródott: `iras()` a tervezet eredményén (jegyzék nélkül és kitöltetlennel), fordított sorrend, csak Thayer-sor, hiányzó jegyzék, más `--naplo`, meglévő üres külső és szabványos napló, CRLF-es üres napló, csak a fejléc lenyomata (naplóval és nélküle), `bdb_pr`, `l1`, `Thayer`, `THAYER`, `thayer.`, `thayer2` lánc. Az `--elutasitott` a hibás többletsort kihagyta, a rögzített naplót írta be. A beírás utáni új átemelt sor: `atemelt_uj_csere`. |
| 1. CRLF-re írt kész napló | OK | `beolvaszt.py:2274` | `utomeres`: `RENDBEN`; a hash LF-re számol, a tartalom azonos |
| 1. a beírás menete | ELTÉRÉS | `beolvaszt.py:1749` | 1. lelet |
| 2. `szorend`, `egyeb` | ELTÉRÉS | `atemelt_thayer.py` `_atrendezes` | 2. lelet |
| 2. `heber_betu` | ELTÉRÉS | `atemelt_thayer.py` `_heber_betu` | 3. lelet |
| 2. `zarojel` | ELTÉRÉS | `atemelt_thayer.py` `_zarojel` | 4. lelet |
| 2. `kiesesjel` | ELTÉRÉS | `atemelt_thayer.py` `_kiesesjel` | 5. lelet |
| 2. `ketseges_nev` | ELTÉRÉS | `atemelt_thayer.py` `hely_baj` | 6. lelet |
| 2. `arva_jel`, `folytatas_jele` | OK | `atemelt_thayer.py` `folytatas_jele` | „5>6” bukik. „14:8>f7”, „a > b” és „1Kor 5>k.” átmegy, de csak a „>” tűnik el, szám vagy szó nem változik. |
| 2. `beszuras`, `sofista` | OK | `atemelt_thayer.py` `BESZURASOK`, `SOFISTA` | kódolvasás: hely és szöveg (SHA-1, illetve szó szerint) kötött; `test_zc4` zöld |
| 3. a lista sorai | OK | `elutasitott_cserek.tsv` | összevetés a `valtozaslista.tsv`-vel azonosító szerint: 12 sorból 10 mind az öt mezőben egyezik. A thj-00612 és a thj-02526 csak a `regi`-ben tér el, és mindkettő a nyers cella alakja, a végső alak azonos. Mind a 12 `regi` pontosan egyszer áll a mai cellában. |
| 3. más alak | ELTÉRÉS | `atemelt.py:459` | 7. lelet |
| 4. BDB-lánc | OK | `beolvaszt.py:1011` | A `bdb_pr` ág szabályai a diffben változatlanok; az `atemelt.py`-ból törölt sor nincs (20/0). Az egyetlen látható eltérés a tiltólista-hiba szövege: üres azonosító-lista esetén csak az érintett cella sorait nevezi meg. |
| 4. régi tesztek szövege | OK | `teszt_beolvaszto.py` | `git diff`: 261 új, 0 törölt sor, két blokk (import, a `test_zb4` utáni rész) |
| 4. régi tesztek futása | OK | – | név szerint: `test_za1`, `za2`, `za6`, `za9`, `zb1` zöld; a többi `za`/`zb` tesztet nem futtattam |
| 4. `teszt_minoseg.py` | OK | `teszt_minoseg.py:317` | A mintajegyzék 8 mezőről 11-re bővült, mert a `JEGYZEK_OSZLOPOK` 11 oszlopos; a próbák várt eredménye nem változott. A tesztfájlt nem futtattam. |
| 5. valódi sorok | OK | – | tervezet: `csere: 3341 … elutasított: 0`, ebből átemelt 1031 (arva_jel 342, szorend 309, kiesesjel 179, zarojel 91, ketseges_nev 42, egyeb 34, heber_betu 15, beszuras 15, sofista 4) |
| 5. teljes beírás | OK, feltétellel | – | Csak rögzített órával (`_most` állandóra cserélve a saját klónban) ment át: `írva: 3 fájl`; `utomeres`: 3341 csere, 1895 alaki, 288 származtatott, 1031 átemelt, 0 bukott, `RENDBEN`. Anélkül az 1. lelet miatt megállt. |
| új tesztek | OK | – | `test_zc1`–`test_zc6` név szerint futtatva zöld (az 1. lelet szerinti perchatár-kockázattal) |
| CI | NEM ELLENŐRIZHETŐ | – | az ág a brief szerint nincs feltöltve, a `gh run list` nem ad futást; teljes kapu ezen a gépen tilos |
| code-review | NEM ELLENŐRIZHETŐ | – | nem futott: a hívó a saját próbákat írta elő, öt megadott pontra |
| A1–A6 | nem érintett | – | a diffben nincs lexikonlap, motívum vagy tanulmány |
| kiszűrt vagy törölt sorok | OK | – | adatsor törlése 0; kódban a `beolvaszt.py` 84, a `minoseg.py` 4, a `README.md` 2, a `teszt_minoseg.py` 2 sora cserélődött |
| kulcstartomány | OK | – | a 10 kizárt sor és a G1487 két sora megvan; a nyitott, listán kívüli 56 sor: idézőjel 43, Filemon 10, jel 3; ezeket a brief nem kéri a listára |
| „nulla-diff” hatóköre | OK | – | `git diff --numstat`: `adat/` és `konkordancia/` 0 fájl; a `naplok/` alatt egy új fájl (14 sor) |
| adattábla sorszáma (E17) | OK | – | minden `adat/` és `konkordancia/` tábla: Δ = 0 |
| tiltott lépések | OK | – | adattábla nem változott, valódi jegyzéksor nem készült, a `naplok/BEOLVASZTAS/bdb_pr/` érintetlen |
| `naplok/F241_KI23_4_beolvaszto_jelentes.md` | ELTÉRÉS-ként nem számolva | – | a brief „Kész” sora kéri, a diffben még nincs; feltehetően e kör után készül |

Reprodukáló szkriptek: `C:/Users/bases/AppData/Local/Temp/claude/s/796257004839/scratchpad/fe/` alatt az `a2.py` (egységpróbák), `a3.py` (tiltólista-változatok), `a4.py` (beírás és kerülőutak), `a5.py` (G1487 láncokon), `a6.py` (más sorrendek), `a7.py` (a valódi sorok mérése), `w.py` (rögzített óra). Futtatás a `fe/m2` klón gyökeréből.

## Zárás
- Kész: az eszköz, a tiltólista, a tesztek és a leírás; az ág fel van töltve.
- Az új alapon mérve: 6. pont (2026-12-24); a PR a `claude/f241-egyadat-gyujto` ágra megy.
- A CI a `8d3380ef0` fejen zöld volt (run 51602287147), a `/code-review` a 2. ellenőrzés részeként lefutott.
- Nem futott: teljes kapu; a 7. pont javítása után új független ellenőrzés; a javított fej CI-je a jelentés írásakor még nem ismert.

## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 5 tétel

Brief: F241-KI23.4, B szál 1. pont (B0), #1511 | tartomány: `af58be493..8d3380ef0` | szint: teljes, a hívó négy pontjára szűkítve | modell: claude-opus-5-6 (kért: opus) | futtatás: eldobható klónok a `D:/Claude/scratch/ell1511/` alatt, a végén törölve; a munkafa tiszta.

## Röviden
- **A mérés számai és a tesztek igazak**, saját futással. A mai csereterv egyetlen sorát sem érinti az öt eltérés.
- **A BDB-, a SECE- és a versszám-lánc kapui nem gyengültek:** a négy meglévő napló utómérése az alapon és a fejen szó szerint azonos.
- **Hibás adat két úton juthat be:** a tiltott helyen két tanúval, más láncról is, bármikor (1.); a nyitott mintájú osztályokon csak a `thayer` lenyomatának rögzítése előtt (2–5.).

## Leletek, súlyosság szerint

### 1. A „*” tiltás kikerülhető: a hamis Filemon beírható, ha a régi alak is a cellában marad
- **Hely:** `eszkozok/beolvaszto/atemelt.py:487` (`tilto_el`), ugyanígy `:426` (`azonos_csere`). A kapu csak azt számolja, hányszor áll a `regi` a cellában (`b.count(r) < a.count(r)`); a helyét és a szélét nem nézi.
- **Teljes láncon, valódi cellán (G1487 sz55), az `l1` láncról, két tanúval (TAGNT és MACULA_GOROG, Filem 1:18, εἰ):**
  - „Fil 1:18” → „Filem 1:18”: `tiltólistás csere él`, helyesen bukik;
  - „Fil 1:18” → „Filem 1:18, Fil 1:18”: `elutasított: 0`, `írva: 2 fájl`, az `l1` napló utómérése `RENDBEN`.
- **Egységpróbán a valódi cellán átment még:** „Fil 1:189”, „2Fil 1:18”, „Fil 1:18 (Filem 1:18)”; az angol cellán ugyanezek „Phi” alakkal. A nyolc szórendhelyen a megfordított szósor is átmegy, ha a régi alak zárójelben utána áll.
- **Következmény:** a README („a `regi` bármilyen átírását tiltja”) és a jelentés 5. pontjának 7. sora („a tíz helyen bármilyen átírás bukik”) nem áll. A lenyomat rögzítése után is nyitva marad.
- **Javaslat:** a `regi` helyét és a két szélét kell összevetni, nem a darabszámot; a `test_zc7` kapja meg a fenti négy alakot.

### 2. `egyeb`: a szóköz-minta igehelyet is szétvág
- **Hely:** `atemelt_thayer.py`, `_egyeb`, az utolsó minta.
- **Teljes láncon beíródott, `RENDBEN`:** G5590 „1Móz 9:4” → „1[szóköz]Móz 9:4”; G5356 „2:12a” → „2:12 a”. Tanú és névvel megadott kivétel egyikhez sincs.
- **A mai terv:** 4 ilyen sor van (G4561, G4893, G0804, G1896), igehelyet egyik sem érint.
- **Javaslat:** a 4 sor kerüljön az `EGYEB_ZART` listára, a minta megszűnhet.

### 3. `zarojel`: a megmaradó zárójel másik szóhoz kerülhet
- **Hely:** `atemelt_thayer.py`, `_zarojel`. A jelek sorát és a zárójel nélküli szöveget külön veti össze, a jelek helyét nem.
- **Teljes láncon beíródott, `RENDBEN`:** G5100 sz8~9 „(223) jegyzet)” → „223 (jegyzet)”; G2889 sz5 „(Ján 17:21; Ef 1:4; 1Pét 1:20) (ehhez l” → „Ján 17:21; Ef 1:4; 1Pét 1:20 (ehhez l)”.
- **A mai terv:** mind a 101 `b78:zarojel` sor egyetlen helyen tér el.
- **Javaslat:** legyen feltétel, hogy az `uj` a `regi`-ből egyetlen helyen végzett cserével álljon elő (szóköz nélkül mérve).

### 4. `szorend`: bármely összefüggő héber szósor megfordítható, a kötőjel is átkerülhet
- **Hely:** `atemelt_thayer.py`, `_atrendezes`.
- **Teljes láncon beíródott, `RENDBEN`:** G1941 „teljes” „פ עַל” → „עַל פ”. Erre a helyre nincs vak ítélet, tanú és kivétel.
- **Egységpróbán átment:** „אֶל־פֶּה דִּבֶּר” → „דִּבֶּר־אֶל פֶּה” (a maqqef csak darabra egyezik, más szópárt köt össze).
- **Hasonlóan nyitott az `egyeb` „… szóra” mintája:** a tervben 13 sor. A G1105-nél ugyanezt a cserét a vak ítélet elvetette, ott csak a tiltólista fogja meg.
- **A mai terv:** a 309 szórendsor a vak ítélet teljes sokaságából jön (az előkészítő jelentés 3. pontja szerint; az ítéleteket nem olvastam újra).
- **Javaslat:** zárt lista vagy lenyomat az engedett sorokra, ahogy a `heber_betu`, a `ketseges_nev` és a `beszuras` már működik.

### 5. `kiesesjel`: bármely görög vers elég megnézett tanúnak
- **Hely:** `atemelt_thayer.py`, `_kiesesjel`. A `THAYER` tanú helyének a címszóval egyeznie kell, a `MACULA_GOROG` tanúénak semmivel.
- **Teljes láncon beíródott, `RENDBEN`:** G4151 „teljes” „, ;” → „, […];”, tanú: Filem 1:25, `nem_dont`. A cella és a vers kapcsolatát a kapu nem nézi. Egységpróbán G0001 a Mt 1:1 tanúval is átment.
- **A mai terv:** 179 sorból 10 áll `MACULA_GOROG` tanún, ezeket egyenként nem néztem meg.
- **Javaslat:** a vers álljon a cellában, vagy tartalmazza a címszó Strong-számát.

**A 2–5. közös határa:** a hat rossz próbasor együtt ment át (`csere: 6 … elutasított: 0`, beírás, `RENDBEN`). Jegyzéksor nélkül mind bukott (`atemelt_nincs_rogzitve`), a rögzítés után új átemelt sor nem jöhet. Az egyetlen védelem tehát az, hogy a lenyomatot rögzítő ember a jó cseretervet használja. A docstring osztályonként szigorú szabályt ígér.

## A 8 korábbi eltérés

| Korábbi lelet | Állapot | Teszt |
|---|---|---|
| 1. percfüggő lenyomat | javítva; két futás más percben azonos: `sha1=0296f8f1…`, `bajt=1368447` | `zc1`, léptetett órával |
| 2. szórend magyar szövegen át, „szóra” minta | javítva, az eredeti példák buknak; a maradék: 4. lelet | `zc4` |
| 3. héber betű | javítva, zárt lista | `zc4` |
| 4. összeolvadó szám és szó | javítva, az eredeti példák buknak; a maradék: 3. lelet | `zc4` |
| 5. „[…]” és a szóköz | javítva | `zc4` |
| 6. modern szerző | javítva: a 7 helyből a megpróbált 6 bukik (a sz10~11-et nem próbáltam). „Plat. Sophocles” a 42 engedett helyen belül még átmegy; a terv 42 sora mind átment a kapun | `zc4`, `zc5` |
| 7. tiltott tartalom más alakban | **részben**: a felsorolt alakok buknak, a régi alak megtartásával kikerülhető (1. lelet) | `zc7`, a kerülőutat nem méri |
| 8. elavult jegyzékfejléc | javítva | – |

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért `opus`, tényleges claude-opus-5-6; adattábla `modell` mezője a diffben nem változik |
| 1. az összefésülés két helye | OK | `beolvaszt.py:13`, `:3328` | `git show --remerge-diff d9f8a2ab5 d1f99cf14 -- eszkozok`: csak a parancslista és a `_parser()` ütközött, mindkét oldal megmaradt; a feloldáson kívül kézi változás nincs |
| 1. `KEZI_FAJTAK` | OK | – | `git grep` a `.py` és `.tsv` fájlokon: üres |
| 1. BDB-, SECE-, versszám-lánc | OK | – | `beolvaszt.py utomeres` a `bdb_pr`, `sece`, `sece_itelet`, `versszam` naplóra, az alapon és a fejen: a négy kimenet azonos, mind `RENDBEN`. BDB: 51611 csere, 50722 átemelt, 0 bukott |
| 1. elavulás-őr | OK | `beolvaszt.py` `cserek_alkalmazasa` | hamis `cella_hash`-ű átemelt sor nem megy át. `cella_hash` nélküli sor igen, ezt az eszköz kiírja; a tervben minden sornak van hash-e |
| 1. idegen lánc | OK | `beolvaszt.py:1037` | átemelt sor `bdb_pr`, `l1` és `sece` láncról: `atemelt_uj_csere`, semmi nem íródott |
| 1. tanúkövetelmény | OK | `beolvaszt.py:1881` | a régi alak próbája csak a `thayer` első felvételének átemelt soránál marad el; más sorra változatlan |
| 1. tiltólista, BDB | OK | `atemelt.py:485` | a „*” a BDB listáján közönséges szöveg; a BDB szabálya nem változott |
| 2. tiltólista, Thayer | ELTÉRÉS | `atemelt.py:487`, `:426` | 1. lelet |
| 2. `egyeb` | ELTÉRÉS | `atemelt_thayer.py` `_egyeb` | 2. lelet |
| 2. `zarojel` | ELTÉRÉS | `atemelt_thayer.py` `_zarojel` | 3. lelet |
| 2. `szorend` | ELTÉRÉS | `atemelt_thayer.py` `_atrendezes` | 4. lelet |
| 2. `kiesesjel` | ELTÉRÉS | `atemelt_thayer.py` `_kiesesjel` | 5. lelet |
| 2. `heber_betu`, `ketseges_nev`, `beszuras`, `sofista` | OK | `atemelt_thayer.py` | zárt lista, hely és szöveg (a beszúrásnál SHA-1) kötött |
| 2. `arva_jel` | OK | `atemelt_thayer.py` `hely_baj` | csak egyetlen „>” törölhető, nyitó „<” után nem |
| 3. a 8 korábbi eltérés | 7 javítva, 1 részben | – | fenti táblázat; a részben javított az 1. leletben számolva |
| 4. tesztek | OK | `teszt_beolvaszto.py` | 113 teszt öt párhuzamos részben: 22+23+23+23+22, 0 hiba; `teszt_minoseg.py`: `MIND OK`. A régi tesztek szövege nem változott (298 új, 0 törölt sor) |
| 4. csereterv | OK | – | `lenyomat --csere` kétszer, jegyzéksor, `beolvaszt --ir`, `utomeres` klónban: 3341 csere, 1031 átemelt, 1895 alaki, 288 származtatott, 2460 cella, 0 elutasított, `RENDBEN` |
| 4. átemelt sorok osztályonként | OK | – | a megírt naplóból: 342, 309, 179, 91, 42, 34, 15, 15, 4; egyezik a jelentéssel |
| 4. „54952 csere” együtt | részben igazolva | – | a két napló külön mérve 51611 + 3341 = 54952; együtt nem futtattam |
| 4. 14 fordítássor régi `forras_hash`-sel | OK | – | az eszköz a beíráskor kiírja, a jelentés közli; a beíró gazdára vár |
| CI | OK | – | `gh run view 51602287147`: `headSha` = `8d3380ef0`, `success`, mind a nyolc lépés zöld. A jelentés zárása („Nem futott: … CI”) ezzel elavult |
| code-review | lefutott (`medium`) | – | 5 lelet; mindet saját próbával újramértem, ezekből áll a fenti öt tétel |
| döntések (D56, D62, D78, D82, D84, D91) | OK | `atemelt.py:59` | az átemelt sorok kivétele a D84 1., 2. és 4. pontja; a profil idézetei egyeznek. A D82, a D91 és a versszám-kiírás nem ennek a diffnek a tárgya |
| A1–A2 | OK | – | az átadó nyitott pontjai közül a feltöltés, a PR és a CI azóta kész; a beírás és a valódi jegyzéksor nyitott |
| A3–A6 | nem érintett | – | nincs lexikonlap, motívum vagy tanulmány a diffben |
| kiszűrt vagy törölt sorok | OK | – | adatsor törlése 0; kódban a `beolvaszt.py` 91, a `minoseg.py` 4, a README 2, a jegyzék 1 sora cserélődött |
| kulcstartomány | OK | `elutasitott_cserek.tsv` | mind a tíz tiltott hely `regi` alakja pontosan egyszer áll a mai cellában |
| „nulla-diff” hatóköre | OK | – | `git diff --numstat … -- adat konkordancia`: üres; a `naplok/` alatt három új fájl |
| adattábla sorszáma (E17) | OK | – | minden `adat/` és `konkordancia/` tábla a diffben: Δ = 0 |
| tiltott lépések | OK | `atemelt_naplok.tsv` | a jegyzékben csak a fejléc változott, valódi `thayer` sor nincs; a `naplok/BEOLVASZTAS/bdb_pr/` érintetlen |

## Az eltérések sorrendje
1. A tiltott hely kikerülhető, két tanúval, bármikor, más láncról is.
2. `egyeb`: igehely szétvágása.
3. `zarojel`: a zárójel áthelyezése.
4. `szorend`: megítéletlen megfordítás, kötőjel.
5. `kiesesjel`: a vers nincs a cellához kötve.

## 7. A 2. ellenőrzés javítása (2026-12-24)

**Mért lelet:** mind az öt eltérés javítva; a 3341 soros csereterv a javított kóddal is 0 elutasítottal megy, a lenyomat változatlan (`0296f8f1…`, `bajt=1368447`); az 5. lelet egyik példája (G4151, Filem 1:25) a kapott szabály szerint továbbra is átmegy, mert a vers tartalmazza a G4151-et.

`scope=241 KI23.4 javítókör, eldobható klónban a D: meghajtón (alap: 8d3380ef0 + a javítás) | forras=naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv, vak/{kulcs,kulcs_teljes,valasz_1..5}.tsv, konkordancia/Macula_gorog.tsv | ts=2026-12-24`

| Lelet | Javítás | Próba |
|---|---|---|
| 1. a „*” tiltás kikerülhető | a darabszám helyett a hely és a két szél: `r` betűre azonosan, a szomszéd szó (számaival) változatlan, vagy a két szomszéd szó csak helyet cserélt (`atemelt._helyben_modosult`, `tilto_el` és `azonos_csere`) | `zc8`; `zc7` változatlanul zöld |
| 2. `egyeb` szóköz-minta | a minta megszűnt; G4561, G4893, G0804, G1896 az `EGYEB_ZART` listán (17 sor) | `zc9` |
| 3. `zarojel` | egy helyen, egy zárójel törlése, beírása vagy cseréje, szóköz nélkül mérve | `zc10` |
| 4. `szorend`, „… szóra” | zárt `VAK_ELFOGADOTT` lista (326 lenyomat: Strong, jelentés, `regi`, `uj`) az ítélettáblákból; az `egyeb` héber szórendsorai is ide tartoznak | `zc11`, a lista újraszámolásával |
| 5. `kiesesjel` | `MACULA_GOROG` tanúnál a vers a cellában áll, vagy tartalmazza a címszó Strong-számát | `zc12` |

- Mind az öt új próba (`zc8`–`zc12`) a `8d3380ef0` kódján bukott, a javítotton zöld.
- **Vak ítélet:** a terv 309 `szorend`, 13 „szóra” és 4 héber szórendű `egyeb` sora mind „uj” ítéletű; ítélet nélküli sor nincs.
- **A szél szabálya a terven mérve:** az első, sorrendtartó változat a G3056 sz17 helyen megállította a tervet, mert a tiltott szópár előtti zárójelben a terv jóváhagyott szórendcseréje fut. Ezért mehet a két szomszéd szó egymás közti cseréje.
- **A „*” korlátja:** a szomszéd szón túl beírt új alakot a szabály nem látja; a tiltott hely közvetlen szomszédjában törölt szó bukást ad.
- **A `kiesesjel` korlátja:** a címszót tartalmazó, de a hiány helyéhez nem tartozó verset a szabály nem zárja ki. A G0001 + Mt 1:1 példa bukik, a G4151 + Filem 1:25 nem. A terv 10 `MACULA_GOROG` tanús sora mind átmegy.
- **Meglévő próbák:** a `zc1`–`zc7` és a minőségőr AT7 mesterséges szórendsorai a próba idejére kerülnek a vak listára; a `zc4` `Sept.622γέροντα` esete most bukást vár, az `EGYEB_ZART` mérete 17.

**Mérések**
- `teszt_beolvaszto.py`: 118 teszt öt párhuzamos részben, 0 hiba; `teszt_minoseg.py`: `MIND OK`.
- Csereterv: 3341 csere, 1031 átemelt, 1895 alaki, 288 származtatott, 2460 változott cella, 0 elutasított; az utómérés `RENDBEN`. 14 fordítássor `forras_hash`-e a beírás után sem a mai szakaszé (változatlan).
- `utomeres` a `bdb_pr`, `sece`, `sece_itelet`, `versszam` naplóra a javítás előtt és után: a négy kimenet azonos, mind `RENDBEN`.
- A tíz tiltott hely valódi celláján helyenként hat kerülő alak (átírás, mellé írt alak, tapadó szám elöl és hátul, zárójeles alak mindkét sorrendben): 60 próbából 0 ment át.
- Adattábla, `konkordancia/`, `naplok/BEOLVASZTAS/` és az `atemelt_naplok.tsv` a commitban nem változik.
