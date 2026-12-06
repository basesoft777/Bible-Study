# F241.Z16 — jelentés (a TEREMT-001 javítóköre; az 5–9. gazda)

**Mért lelet (a 9. gazda, 3732c437):** az integrátori lap-átolvasás két új hibafajtája javítva: „száma {n|A}” 3 sablonsorban (a lapon 1 hely: HAMART-001 „száma A 2” → 0), számjeggyel kezdődő generált mondat 10 sablonsorban (a lapon 11 hely: TEREMT-001 2, HAMART-001 5, ISTENTISZT-001 4 → 0); új BUKÁS-kapu a kész lap gépi szövegén (`lapgen.munkaszo.szamkezdet_talalatok`), első futásán 6 téves találat (a BDB-összefoglaló „(3 szakasz)” zárójele), javítva; a lapgen-tesztsor 589 / 0 bukás; a visszaesés-kapu (main 4e8cece0) és a számlálók mindhárom lapon RENDBEN. A lapok nem kiadhatók: a Z16 javítókör lezárása, a kiadás a mondatfajtánkénti javítás (DT1053) után.

**Mért lelet (a 8. gazda, 9ea04919):** az integrátori átolvasás (1) részéből 3 + 7 + 6 hely javítva (#90/#92/#93; a B rész 7 helye; 5 mellékes és a #66), az átolvasás nem látott 56 további „Strong-szám a szó helyett” cella (HAMART-001) a szerkesztőre/integrátorra vár; a lapgen-tesztsor 584 / 0 bukás; a visszaesés-kapu (a main 4e8cece0 alaplapjaihoz) és a független számlálók mindhárom lapon RENDBEN; a (2) csomag leválik (nem kezdődött el), a #75 átmeneti alakja eltér a döntés betűjétől (a TEREMT-001-en sem áll a táblák fölött; 6c).

**A 7. gazda mért lelete:** a lapgen-tesztsor 583 tesztjéből 0 bukik (a 6. gazdánál 18 bukás + 1 kivétel, a 7. gazda első futásán 5); a regresszió független számlálói közül a Z16 szövegcseréi után 3 élt a lapon, most mindhárom lapon mind (14, ill. 15) áll és egyezik; a visszaesés-kapu a beolvasztott main fejének (4e8cece0) alaplapjaihoz mindhárom lapon RENDBEN; a küszöböt elért másik 3 motívum (ALVIL-001, ANTROP-001, TEREMT-002) az ágon ugyanott áll meg, mint a main-en (0 új bukás); 1 talált hiba javítva (ISTENTISZT-001: „igazolja.. H7121:”, 7 hely, a main-en is).

**Az 5. gazda mért lelete:** 99 tábla-oszlop ismétlés a három lapon (TEREMT-001 7, HAMART-001 69, ISTENTISZT-001 23; az integrátori döntés 7 + 8 esetet feltételezett) → 0: 96 tábla alatti jegyzet és 2 „»—«” mondat; a kapu BUKÁS, a három lap átmegy rajta; a visszaesés-kapu mindhárom lapon RENDBEN az alaplapokhoz (main 4592d666); a javítás közben 1 visszaesést találtam és javítottam (az O66 óta az ISTENTISZT-001 Thayer-kártyáján a „Jóel 2:32-ből” kiemelése elveszett).

*FELADATOK #241 · alap: a szerkesztő szava, 2026-12-05: „Igen, mindhárommal” (a Z16 5. gazdája; a 4Móz 30, Hós 12 a PR-ban marad) · a munka: `naplok/F241_Z16_ATADO_4.md` „Hátra” és `~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md` 2026-12-05 „az 5. gazdának” · ág: `claude/f241-z16-teremt001-javitokor` · BRIEF_SABLON „Jelentés”.*

*scope=F241.Z16 5. gazda | forras=a három lap generálása (`general.py --cel lexikon2`, ~/py311, a gépsorban), `visszaeses_kapu.py`, `lapgen/munkaszo.tabla_ismetlesek`, a lapgen-tesztsor | ts=2026-12-05*

**Modell-ellenőrzés.** A session `claude-opus-5-5` (Opus 5.5), a kért modell Opus: egyezik. Gép: VPS. A 6. és a 7. gazda ugyanígy (`claude-opus-5-5`, kért: Opus); a 7. gazda első lépése a main (4e8cece0) beolvasztása volt (3e85fd55).

A szerkesztő tartós szabálya erre a körre: a javító nem lát mérőmintát, és nem méri a saját munkáját; a záró mérést külön session végzi kézi lapolvasással. A 11-25-i gépi listát és a Z15 nyers tábláját nem nyitottam meg.

## 1. Az integrátor két döntése

### (a) „ἄβυσσος-t” — DT-F241zzd
A motívumadat szövege javult, a DT869 kapu nem lazult: `adat/elutasitasi_okok.tsv` TEREMT-001, „a görög fordítás ἄβυσσος-t ír” → „a görög fordítás az ἄβυσσος szót írja”; „nem az ἄβυσσος-t fordítja” → „nem az ἄβυσσος szót fordítja”. **3 sor**, nem 2: a 102. és a 99. sorrendű sor (az egyedi és az összesítő minta) megjegyzése azonos szövegű, mindkettő javult; a 101. sor a „fordítja” alak. A névtábla két `ok_leiras_cella` sora (a cella a megjegyzés kezdőbetű-eltérésű alakja) és a `naplok/F241_Z16_cserek.txt` két O21-sora vele együtt (különben a `F241_Z16_csere.py --ir` visszaírná). Proveniencia: `scope=manual`, a `forras` mezőben a döntésfájl e sora. Szkript: `naplok/F241_Z16_abyssos.py`.

### (b) Azonos mondat egy tábla oszlopában — DT-F241zze
- **A 2. tábla** a döntés szövege szerint: a Jelentés- és az UBS-cellában „—” (`e2.jelentes.nincs_hozzarendeles`, `e2.ubs.nincs_hozzarendeles`), a tábla alatt egyszer: „A »—« jelű helyekhez a szótár nem rendel jelentést.” (új `e2.ures_jel`, `dontes=var`; csak ha a táblában van ilyen cella: `md/elofordulas._ures_jeles`). TEREMT-001: 9 cella; ISTENTISZT-001: 11 cella („H8034: —”).
- **A többi tábla** egy közös lépéssel (`lapgen/munkaszo.tabla_jegyzetek`, a `fo.py` minden nézet kész sorain): ha egy tábla egy oszlopának legalább 3 cellájában ugyanaz a legalább 8 szavas mondat áll (a kapu mérése szerint), a mondat helyén a cellában betűjel („(a)”), a tábla alatt egyszer „(a) <a mondat>”, jegyzetenként külön bekezdésben; a cella többi része marad. A mondat szövege és fajta-térképe változatlan; a cellabeli tagmondat nagy kezdőbetűt és záró pontot kap. Jelölést (link, HTML-címke, dőlt, kódspan) kettévágó mondat nem mozdul (azt a kapu fogja).
- **A kapu BUKÁS** (`munkaszo.kapu`); elfogadási lista: `konfig.TABLA_ISMETLES_ELFOGADOTT` — **üres**: olvasói okból szükséges ismétlést nem találtam.
- **Esetszám** (a javítás előtti mai lapon, a kapu mérése): TEREMT-001 7, HAMART-001 69, ISTENTISZT-001 23. A döntés „TEREMT-001: 7, HAMART-001: 8 eset”-et írt; a HAMART-001 és az ISTENTISZT-001 többi esete ugyanaz a hibafajta (a 3. szakasz okainak táblája, a TSK-tábla, a kapcsolatok táblája, a hatástörténet és a licenc táblája), ezért a döntés szabálya szerint javult. **Integrátori kérdés (1).**
- Jegyzetek a lapon: TEREMT-001 6, HAMART-001 68, ISTENTISZT-001 22 (egy jegyzet több oszlop esetét is lefedheti). A HAMART-001 3. szakaszának okai-táblája alatt 31 jegyzet áll, a TSK-tábla alatt 23; egyes sorokban a cella csak jelet hordoz (pl. „| 5Móz 28:20 | (i) | (j) |”).

**Technikai döntések (DT920):**
- A jel betű, nem felső indexes szám: a „¹” a BDB átírási jelkészletébe tartozik (olvasói kapu BDB_JEL, első próbán 33/168/63 új BUKÁS), a szám a lap számozott lábjegyzetjeleivel („[1]”) keveredne.
- A mondatbontás (a kapué és a javításé közös: `munkaszo.mondat_reszek`) a pont után nem vág rövidítésnél (ill., pl., vö., l., kb., ún., uo., ld., sz., ford., Kr. e./u.) és kisbetűs folytatásnál (a sorszám is: „a 3. pont”). Előtte a HAMART-001 egy mondata az „ill.”-nél kettévált.
- A javítás a kész lap sorain fut (a `Lapiro` nem tud a tábla végéről; a táblákat 10 megjelenítő írja), nem megjelenítőnként.

## 2. Az O66 visszaesése a Thayer-kártyán (javítva)
Az O66 (4. gazda) a kiemelés keresőjét a héber számozásra kulcsolta (`Kornyezet._szotari_alak`: Károli Jóel 2:32 → kereső „Jóel 3:5”), és ezt a Thayer (görög szótár) kártyái is kapták. A Thayer a Károli/angol számozással idéz: az ISTENTISZT-001 Thayer-kártyáján az „ApCsel 2:21 (Jóel 2:32-ből)” Jóel 2:32-je nem volt kiemelve (régi 1 → új 0). Javítás: `Kornyezet.versek(szotar)` — a BDB a héber, a Thayer a Károli-verset keresi; teszt: `teszt_kartya.test_a_thayer_a_karoli_szamozassal_idez`. (Egy köztes próbán a versek egyszer bejárható sorozatként jöttek, és a Thayer-kereső üres lett: a `Kornyezet` most listába gyűjti őket.)

## 3. Régi/új összevetés: a 3. szakasz sorrendje (O52) és az O66 kiemelései
*scope=a három lap, alaplap (main 4592d666, ugyanazzal a generátorral) ↔ az ág feje | forras=a 3. szakasz táblasorainak igehelye; `<mark … title="…">` darabszám címenként | ts=2026-12-05*

| lap | a 3. szakasz táblasorai | azonos halmaz | eltérő pozíció | `<mark>` régi → új | változó kiemelés |
|---|---|---|---|---|---|
| TEREMT-001 | 37 | igen | 30 | 54 → 55 | +1 „a motívum helye: Jób 41:32” (a „Jób 41:32 (héber számozás: 41:24)” idézeten; szándékolt, O66) |
| HAMART-001 | 202 | igen | 186 | 75 → 75 | nincs |
| ISTENTISZT-001 | 63 | igen | 50 | 24 → 24 | nincs (a Thayer-javítás után; előtte −1 Jóel 2:32) |

A sorrend-változás oka: a régi lap a könyvnév betűrendjében sorolt („1Kir”, „1Kor”, „1Móz” …), az új kanonikus rendben (`konyvek.kanoni_kulcs`, O52). A sorok halmaza mindhárom lapon azonos.

## 4. Versmegfeleltetés: Jób 41, 4Móz 30, Hós 12
A 4. gazda javította (DT-F241zzb, DT-F241zzc; 64 KEZI-sor a `konkordancia/Karoli_versmegfeleltetes_javitas.tsv`-ben, tanú: `naplok/F146_mt_felmeres.tsv` és a határversek első héber szava). **A szerkesztő mai szava:** a 4Móz 30 és a Hós 12 javítása a PR-ban marad — „Igen, mindhárommal” (2026-12-05, erre a kérdésre: „Indulhat az 5. gazda, és a 4Móz 30, Hós 12 javítása is maradjon a PR-ban?”). A három fejezet ezzel a DT398 („Igen, csak a Jóel”) döntést **szűkítve módosítja**; a DT398 többi része, az **N-F146a maradéka (kb. 950 sor) nyitott marad**, ehhez nem nyúltam. Az ági döntésfájl DT-F241zzc sora kiegészítve.

## 5. A 4. gazda technikai döntései (DT920; részletesen `naplok/F241_Z16_ATADO_4.md`)
- O82: `szamitas/lxx._Szamito._strong_lemmahoz` (kisbetűs lemma ↔ nagybetűs szótári alak). O66: `bemenet/kartya.kiemel` (kereső, címke), `bdb_pontok`. O78 sablonparamétere, O57 a Minősítésben, O52 a könyvtáblán kívüli könyvvel.
- Kapuk: `lapgen/munkaszo.py` — a belső munkaszó (BUKÁS, 10 szöveg javítva); a tábla-oszlop ismétlés (most BUKÁS, 1. pont).
- Visszaesés-kapu: a Rövidítések „(héber rövid szótár, STEPBible)” alakja; „olvasó tartott hasznosnak”.
- `adat/bdb_vers_jelentes.tsv` (B19) újragenerálva (csak a fejléc-hash). A közös `PARDES_DB`-t nem építettük újra.

## 6. Tesztek és kapuk
*scope=F241.Z16 7. gazda, az ág 23d4058c feje (a main 4e8cece0 beolvasztva) | forras=`eszkozok/lapgen/tesztek/futtat.py` (a gépsorban), `general.py --cel lexikon2`, `visszaeses_kapu.py`, `lapgen/regresszio.szamlalok` | ts=2026-12-05*

- **A teljes lapgen-tesztsor: futott 583, hiba 0, bukás 0, kihagyva 5.** A 6. gazda első futása 18 bukás + 1 kivétel volt (16-ot ő javított, `naplok/F241_Z16_ATADO_6.md`); a 7. gazda első futása 5 bukás:
  - `teszt_regresszio.Szamlalok.test_mindket_lapon_egyeznek` — **valódi lefedettségvesztés, a számlálóban javítva** (09722cae): a független számlálók regexei a Z16 előtti mondatokat keresték, így a lapon csak 3 számláló élt. Most: az 1.3 tábla sorai (`d13.*.nev`; a „Döntésre vár” sor hiánya 0), az 5. szakasz „*Összesen: … eset.*” összegsora (a tagnevek a sablontábla `s5.osszesites.eset.*` soraiból; a nullás tag hiánya 0; a függőben és a számozás miatti eset külön mondata) és az `s5.hid.par` „Ezek {n} ószövetségi versében” mondata, a 6. szakasz `s6.hatokor` mondata. Mindhárom lapon minden számláló áll és egyezik (TEREMT-001 14, HAMART-001 14 + a szópár-számláló „a lapon nem áll”, mint eddig, ISTENTISZT-001 15). Új teszt: `teszt_regresszio.SzamlaloMondatok` (4).
  - `teszt_resek` (a `res.szakirodalom.hiany` alakja) és `teszt_szotari_nave` (az O86 Nave-sora: „— a motívum {n} verse a téma {m} verse közül”): a teszt sorbontása igazítva, az elvárás (3 sor, 7 téma) változatlan.
  - `teszt_szerkezet` GK-01: a számlálók új sablonolvasása (`adat/lapgen_sablonok.tsv`) a regresszió szándékos kivételei közé (a mérce saját olvasással dolgozik).
  - `teszt_kapcsolatok` ×2, `teszt_s9_hatastortenet` 1: avult elvárás. Kettő (`jellegűek`, `1 döntésre vár`) már a main sablonjában sincs: a jóváhagyott `s7.szerk.tulnyomo` és `s8.olvasoi.nincs.nyitott` szövege áll; a harmadik a Z16 `s9.egy.forras` cseréje.
  - `teszt_elofordulas` GK-25: a tábla alatti „»—«” mondat (`e2.ures_jel`, DT-F241zze) a jegyzetek előtt áll; a teszt átlépi.
- **Végső generálás** (23d4058c, a gépsorban): TEREMT-001, HAMART-001, ISTENTISZT-001 kész. **Visszaesés-kapu** a beolvasztott main fejéről (4e8cece0) generált alaplapokhoz: mindhárom lapon RENDBEN („egyik kategóriában sincs több találat, mint a régi lapon”). A tábla alatti jegyzetek száma változatlan: 6 / 68 / 22. Kettős pont („..”) egyik lapon sincs.
- **Jelzés:** a kapu 4 „ELAVULT ELFOGADÁS” sort ír (`adat/visszaeses_elfogadas.tsv`: TEREMT-001, HAMART-001 ×2, ISTENTISZT-001 ANGOL_SOR, ill. VISSZHANG): a main sorai, a növekedés már a main alaplapjában van. Nem ági, nem töröltem (a sorok integrátori döntések); a 7. pontban.
- **A HAMART-001 „2 helyen más motívum azonosítója áll” FIGYELMEZTETÉSE** (a 6. gazda kérdése): nem új, a main alaplapján is megvan (ugyanaz a két TEREMT-002 sor a 7. szakasz táblájában); kiadási módban BUKÁS, a 7. pontban.
- A „N ismétlődő szósor” FIGYELMEZTETÉS a három lapon 20 / 73 / 29 (az alaplapon 52 / 168 / 67).

## 6a. Talált hiba (javítva): kettős pont a 2. tábla jegyzetében
Az ISTENTISZT-001 2. táblájának jegyzeteiben „A STEPBible héber szövege igazolja.. H7121: …” állt (7 jegyzet; a main alaplapján is). Ok: a több szavas (vagy szópáros) sor jegyzete az igazolás ponttal záródó mondatát a `e2.jegyzet.mondatok` „. ” fűzésével tette a szavankénti mondatok elé (és igazolás egyedül is „..”-t adott volna). Javítás (23d4058c): új sablonsor `e2.jegyzet.mondatok.igazolassal` „{igazolas} {mondatok|. }.” (`dontes=var`, a mondatlistán a 116.); az egyedüli igazolás a meglévő `e2.jegyzet.csak_igazolas`. Kapu: a GK-25 tesztje a jegyzetben kettős pontot nem enged. Ugyanaz a hibafajta, mint a gazda 19 „..”-javítása (az integrátor 2026-12-03: a kiadási minimum szerint minden látható hiba javul a három lapon).

## 6b. A küszöböt elért többi motívum (DT-F241zzg)
*scope=`general.py --cel lexikon2`, a main 4e8cece0 fején (friss worktree) és az ág 23d4058c fején, a gépsorban, motívumonként külön napló | forras=a generátor kimenete | ts=2026-12-05*

| motívum | main 4e8cece0 | ág 23d4058c | új bukás az ágon |
|---|---|---|---|
| ALVIL-001 | BUKÁS: „a vizsgálat számai nem egyeznek: 4 kizárt vers többször áll” — nem jutott el a renderig | ugyanez | nincs |
| ANTROP-001 | BUKÁS: „B05: a Strong-keresés forrássora nem nevezi meg a mért Strong-halmazt …” — nem jutott el a renderig | ugyanez | nincs |
| TEREMT-002 | BUKÁS: „B47: a(z) tanitoi rés forrása (motivumok/naplok/TEREMT-002_tanitoi_kereses.md) nem a motívum kézi forrása …” — nem jutott el a renderig | ugyanez | nincs |

Mindhárom a bemeneten áll meg, így a Z16 új kapuiig egyik sem jut el; ezek a motívumok a Z16 javításait nem tudják próbára tenni. A tartalmukat nem javítottam, nem mértem.

## 6c. Az integrátori átolvasás javításai (a 8. gazda)
*scope=F241.Z16 8. gazda; `naplok/F241_Z16_atolvasas.md`, `~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md` (md5 ed30b62b…, „a 8. gazdának”) | forras=`general.py --cel lexikon2` (a gépsorban), `visszaeses_kapu.py`, `lapgen/regresszio.szamlalok`, a lapgen-tesztsor | ts=2026-12-05*

**Leválasztás (a döntésfájl szabálya):** a (2) csomag (a HAMART-001 két nagy táblájának okonkénti csoportosítása, a TSK-szavazatok és a #75 végleges alakja) **nem kezdődött el**: az (1) lezárása és a (3) mellett nem fért a kontextusomba (modellbővítés: az ok címkéje ma elvész, ha az indoklás maga mondja ki; két tábla csoportos megjelenítése; 7 TSK-sablonkulcs; tesztek; több gépsoros generálás). A Z16 PR az (1)-gyel megy, a (2) a következő PR.

**Javítva (02690a7c):**
- **#90/#92/#93** (5. szakasz, összegsor): „*Összesen: 7 egyező, 6 azonos szócsaládba tartozó és 1 eltérő eset, továbbá 20 eset, ahol a görög szó a motívum újszövetségi helyein nem fordul elő. A megfelelő 13 esetben nincs megállapítva, 1 esetben pedig a versszámozás eltérése miatt nincs párosítás.*” A vesszős tag a keret végére került, így az „Összesen” minden esetet összead; új kulcsok: `s5.osszesites.esetek.tovabba`, `.esetek.csak`, `.fuggoben_szamozas`. A `regresszio._lxx_osszesites` tagonként keres (a lefedetlen szám ValueError); teszt: `teszt_regresszio.SzamlaloMondatok`.
- **B rész:** `{mag|a}` („az 1Móz 1–8 szakasz”), „az 1.2. pont teljes szólistája”; egy kulcsszónál külön változat (`s9.osz.bevezeto.egy`, `.egy.egyverses`, a mérés mondata a t/v/l szerint: `s9.osz.meres.mind/resz/sem`); egy szócsaládnál `s9.usz.bevezeto.egy(.elter)`; `{konyv|a}` a `s9.usz.mit.reszben`-ben és (azonos hiba) a `s9.usz.mit.egyezo`-ban; **#26:** „A helyek közül 6 több versre terjed …”, „A Károli-utalások közül 8 (5 helyhez tartozó) nem szerepel …”; **#57:** „A kizárt versek közül a szavak keresése 98 verset és szerkesztői felvetés 2 verset hozott a vizsgálatba.” (a toldalék gondja a „verset” szóval elesik).
- **Mellékesek (a TSK-rész nélkül):** „akárcsak a 9. szakasz”; `e2.ubs_magyarazat` az oszlopfej nevével kezdődik („Az Egyesült Bibliatársaságok szótára szerinti jelentés az Egyesült Bibliatársaságok (UBS) szótárainak …”); #38: „Septuaginta: Rahlfs kiadása (CC BY 4.0)” (`adat/datasetek.tsv` LXX_OS); TEREMT 4.3 ↔ Kolofon: „A szócikkek szövegét ez a szócikk nem idézi, csak a számukat adja meg.” (az első alak, „ez a lap”, ONREF-visszaesést adott a kapun, javítva); HAMART 2Móz 10:7: „az אָבַד (ábad, „elveszni”) szót fordítja” (B76 olvasói alak, DT-F241zza mintája; a csupasz-Strong ismert listájából a H0006 kikerül).
- **#66:** nem kézi próza, hanem generátormondat (`s9.tanu.bevezeto`), ezért javítva: a cím középkori változatával („Ókori és középkori értelmezők”) a bevezető is „Az ókori és középkori értelmezők egyes tanúi …” (`s9.tanu.bevezeto.kozepkori`).

**#75 átmeneti alakja (9ea04919) — eltérés a döntés betűjétől, az integrátornak jelezve:** a döntés szerint a mondat a TEREMT-001-en marad, a másik kettőn lekerül. Az „igaz minden sorra” tartalmi ítélet: a TEREMT-001 3 sora (Jób 42:8, 2Pét 2:4, Jel 21:1) nem hordozza a mondatot, mégis igaz rá. A motívumlista a kódban GK-05 bukás (`teszt_szerkezet.Motivumazonosito`). Ezért a számítható szabály: a mondat csak akkor áll a táblák fölött, ha minden sor indoklása vele zárul; különben a sorokon marad, és a tábla-jegyzet lépés egyszer, a tábla alatt adja. Így egyik lapon sem állít hamisat, de a TEREMT-001-en sem áll a táblák fölött. A (2) csoportosítás felváltja. Ha az integrátor más utat választ (adatjegy a motívumhoz; vagy `GK05_KIVETEL`), az egy kis commit.

**Csak jelentés-sor:**
- **#52** (TEREMT, Jób 38:16 és 38:30: UBS-oszlop ↔ 5. szakasz): adat, ellenőrizve (a 7. gazda), nem javítva.
- **#55, #60:** nem jelenik meg a lapon (holt sablonsor: a #55 a DBH-jelentés miatt, a #60 kulcsát a #107 felülírta).
- **#66:** l. fent (javítva, nem jelentés-sor).

**Talált hiba (a szerkesztőre/integrátorra vár, a (2)-be illik):** a „Strong-szám a szó helyett” nem egy, hanem **57 cella** a HAMART-001 3. szakaszában (a Károli-csoport blokksorai: „ezekben a versekben a H4893 szót fordítja”; `alakosztaly._B_STRONGOK`, az `alakosztaly` ismert eltérése). Egyet (H0006) a döntés szerint javítottam, a többi 56 a (2) táblaátírásába illik.

**Adatlelet a (2) TSK-részéhez:** a HAMART-001 15 alatti szavazatú TSK-sorainak (kb. 90) vizsgálatba kerülését a lapgen semmilyen küszöbbel nem szűri, a döntésnapló sorai. Az ok a motívum régi kereszthivatkozás-naplójában áll (`archivum/HAMART-001/Bun_kovetkezmenyeinek_gyuruzese_kereszthivatkozas_naplo.md` 3/d és 4/b): a nyolc fő igehely mind a 141 TSK-sorát minősítették, küszöb nélkül, a Minőségi kapu Q2 előírása szerint („minden ÚJ igehelyre mutató kereszthivatkozás saját minősítő sort kap”). Az ISTENTISZT-001 „(7 találat)” alakú sorai nem szavazatszámok (`_TALALAT_RX`).

## 6d. A lap-átolvasás új leletei: „száma {n|A}” és a számjeggyel kezdődő mondat (a 9. gazda)
*scope=F241.Z16 9. gazda, az ág 3732c437 feje; `~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md` „a 9. gazdának” (md5 8abea829…) | forras=`general.py --cel lexikon2` (a gépsorban), `visszaeses_kapu.py`, `lapgen/regresszio.szamlalok`, `lapgen/munkaszo.szamkezdet_talalatok`, a lapgen-tesztsor | ts=2026-12-05*

**(i) „száma {n|A}” → „száma {n}”** (`s9.usz.bevezeto.tematikus`, `.szo_nelkul`, `.szopar`): a névelős szám a mondat közepén „száma A 2” lett (HAMART-001, 9. szakasz). Most: „A vizsgált görög szócsaládok száma 2; …”; a három lapon „száma A” 0 hely.

**(ii) Számjeggyel kezdődő generált mondat** (10 sablonsor, `dontes=var`, a mondatlistában `L9ii`):
- `e2.megb.vegyes`: „A helyek közül 38 biztosabban, 5 kevésbé biztosan azonosítható.”; `e2.megb.mind`: „Mind a 20 hely azonosítása biztos.”
- `s5.hid.fuggoben`: „Ez a szócikk 13 vers görög megfelelőjét nem állapítja meg.”; `s5.hid.szamozas`: „A versszámozás eltérése miatt 1 verset ez a szócikk nem párosít.”; `s5.hid.minusz`: „A szónak 1 versben nincs görög megfelelője.”
- `s7.lelet` (`.alacsony`, `.mind_magas`): „A motívum helyei közötti 56 kapcsolat 42 igehelyet köt össze: …”
- `s8.lelet` (`.nyitott`): „A motívumot 3 kapcsolat köti 2 másik motívumhoz (…), mind „szomszédos”; …”

**Kapu (BUKÁS, a javítással együtt, `IRANY.md` 1. szál):** `lapgen.munkaszo.szamkezdet_talalatok` a kész lap minden során (a `kapu` része, a generálás minden lapon futtatja). Mérés: a mondat (`.!?` határ; a pontosvessző utáni tagmondat nem mondat) első számjegye a `SABLON` tartományban. Nem mondat, technikai döntés (DT920): a cím (`#`) és a tábla sora (`|`; a cella nem mondat: „3 versben”); nem szám: a sorszám („2.”), a könyvrövidítés („1Móz”); a nyitó zárójel nem mondatkezdet. A szótári idézet (`IDEZET`) és a kézi próza nem mérődik. Első futás: 6 téves találat (HAMART-001 5, ISTENTISZT-001 1: a BDB-összefoglaló „5. – 7. (3 szakasz): …” zárójeles száma) → a zárójel kivétel, teszttel. Tesztek: `teszt_munkaszo.SzamKezdet` (5). A teljes lapot néző nyelvi kapu többi hibafajtája a DT1053 (B) lépése.

**A push előtti 4 bukott lépés (a 7. átadó 8. pontja):**
- **E26:** a betű után számot tartalmazó nyolc ági helyőrző → `DT-F241zza…zzh` minden hivatkozással (30 fájl); a Z15 hasonló alakú hivatkozása → `DT1048` (a main számkiosztása szerint, ab7a6d5a). A `konkordancia/Karoli_versmegfeleltetes.tsv` átírása elavulttá tette a B19 pillanatképet (`adat/bdb_vers_jelentes.tsv` fejléc-hashe): azonos `--ts`-sel újragenerálva, csak a fejlécsor változott (3732c437).
- **E46:** `TERKEP.md` újragenerálva.
- **`test_szabalyok.KimenetiCsereTilalomTeszt`:** a listán `ismetles.jeloles_nelkul` (a 6. gazda átnevezése) és `munkaszo._ep` (mérés, a lapot nem írja).
- A többi: l. a „push előtt” sort lent.

**`push_elott` (02e975a5, a main 309cd46d beolvasztva):** E16: a PR címe `[ELLENŐRZŐ]` előtagot kap (az ág a `test_szabalyok.py`-t érinti). E26 (a jelentés két sora), E32 (`versmegf_javitas.py` literálja: helyőrző helyett „a Jób 41, a 4Móz 30 és a Hós 12 versszámozása”, a táblában ugyanígy; a B19 fejléc-hashe újra), K6 (a DT-F241zzf sorának „szerkesztői döntést” szava a szerkesztő idézete nélkül → „a szerkesztő döntését”): javítva. **Olvasó-tesztek (F232), nem ágiak:** `teszt_olvaso_javitocsomag.test_3b_thayer_fordites_nelkul_jelzes` és `teszt_tetelmerce.test_t22` (/szo/G0264: „Magyar fordítás nincs · az angol eredeti áll” nem látszik) a main 4e8cece0 worktree-jén is bukik (mérve); `teszt_sebesseg` (Zsolt 119: 363–371 ms > 300; /szo/H7451: 364–367 ms > 250) a gép terhelése alatt. Az ismert helyi bukások listájára (`adat/ismert_helyi_bukasok.tsv`) ok nélkül nem írtam: a 7. pontban. **Utolsó futás (af81f9e4, `--pr-cim`):** 2 HIBA; az F232 olvasó-lépés a fenti három teszttel; a bekötés-összevetés csak azért, mert a worktree-ben nincs `pardes.db` (`PARDES_DB=/home/biblialex/pardes/pardes.db` mellett újrafuttatva: „0 HIBA: ami az alapon látszott, az az ágon is látszik.”, 213 elem). Az F251 lapgen-tesztsor: nincs új bukás. Az olvasói mérce 5/18 oldalon eltér (BDB-szócikkek „[…]” jelölése, nem ági változás), figyelmeztetés; a mérce frissítése jóváhagyáshoz kötött, nem frissítettem.

## 7. Integrátori kérdések és jelzések
1. **A tábla-oszlop ismétlés hatóköre:** a döntés 7 + 8 esetet feltételezett, a mai lapokon 99 volt (a HAMART-001-en 69, az ISTENTISZT-001-en 23); mindet a döntés szabálya szerint javítottam (1. (b)). Kérdés: maradhat-e a jegyzetes alak a HAMART-001 3. szakaszának okai-tábláján (31 jegyzet) és a TSK-tábláján (23 jegyzet), vagy ott más alak (pl. csoportosítás okonként) kell? A mondatlista (`naplok/F241_Z16_mondatok.md`) a jegyzetes alakot nem mutatja, csak a lap. **Az integrátor (2026-12-05, „a 6. gazdának”): egyelőre marad; a végleges alakról a mondatlista lapon való átolvasásakor dönt.** A végső generálás három lapja (23d4058c): `~/jegyzetek/218c/lapok/` (a VPS-en; `_TUDOMANYOS.md`, `_KIZARASOK.md`, `FORRAS.txt`).
2. A Jób 40 üres héber sorai: talált hiba, a szerkesztőre vár (ATADO_3).
3. „rahab” (az indoklás adata) ↔ „rachav” (kiejtéstábla): jelzés (O74, ATADO_3).
4. O10, O44, O71 („A Septuaginta hídja”): kézi próza, jelezve (ATADO_3).
5. **A HAMART-001 „2 helyen más motívum azonosítója áll” (TEREMT-002, a 7. szakasz táblájában):** nem a Z16-ból jön (a main alaplapján is), munka módban FIGYELMEZTETÉS, kiadási módban BUKÁS; a szerkesztőre vár (a lapkiadás előtt).
6. **Elavult elfogadási sorok** (`adat/visszaeses_elfogadas.tsv`, 4 sor): a main sorai, a beolvasztott main alaplapjához mérve már nem növekedést írnak le; nem töröltem (integrátori döntések), a sorok sorsa az integrátoré.
7. **(8. gazda) A #75 átmeneti alakja:** a, b vagy c (6c); javaslat: (a), a (2) felváltja.
8. **(8. gazda) 56 cella „Strong-szám a szó helyett”** a HAMART-001 3. szakaszában (6c): a (2) táblaátírásába?
9. **(9. gazda) Az olvasó-tesztek main-en is bukó Thayer-tétele** (/szo/G0264, `test_3b_…`, `test_t22`) és a terheléses sebesség-teszt: felvegyem-e az `adat/ismert_helyi_bukasok.tsv`-be (ok: még nincs mérve), vagy a `push_elott` olvasó-lépése e nélkül marad HIBA a PR-on? A többi lépés 0 HIBA-ra javítva (6d).

## Code-review
*scope=`/code-review high` az ág egészére (origin/main...f1c1e5a9) | forras=az 5. gazda sessionje | ts=2026-12-05*

7 lelet; **mind a hét javítva** (a 6. gazda, commit 7267e980), egyik sem elvetve:
1. (fontos) `munkaszo`: **javítva.** A kapu és a javítás közös azonossága (`munkaszo._azonossag`: a cellabeli mondat teljes szövege a záró írásjel nélkül, az idézettel és a jelöléssel együtt): amit a javítás két mondatnak lát, azt a kapu sem méri ismétlésnek, így a kapu nem bukhat olyan esetre, amelyet a javítás nem mozdít. Teszt: `teszt_munkaszo.test_csak_idezetben_elter_nem_buktat`.
2. (fontos) `md/elofordulas`: **javítva.** Ha a 2. táblában a két jelentésoszlopon kívül is áll „—” (`jel.nincs`), a tábla alatti mondat megnevezi az oszlopokat: új `e2.ures_jel.oszlop` „A két jelentésoszlop »—« jelű helyeihez a szótár nem rendel jelentést.” (`dontes=var`, a mondatlistán: 114.). A mai három lapon nincs ilyen sor, ott a döntés mondata áll változatlanul. Teszt: `teszt_elofordulas.UresJelOszlop`.
3. (fontos) `kereszthiv.nevelo_felold`: **javítva.** Számnál a sablon névelőszabálya (`szoveg._nevelo`, a kiejtés szerint): „a 10.”, „a 11.”, „a 100.”, „az 1000”. Teszt: `teszt_kereszthiv.NeveloSzammal`.
4. (fontos) `lxx._strong_lemmahoz`: **javítva** a SZOVEG-ágon: a kisbetűs lemma tulajdonnévi (nagybetűs szótári alakú) Strong-számon nem egyező; a társítás-ág nem hordoz Strong-számot (a kiejtése és a lemmája a társítás adata), ott nincs mit szűrni. A mai három lapon a 5. szakasz nem változott (l. 6. pont).
5. (régi) `kartya_lap._szotari_alak`: **javítva.** Ütközésnél (két motívumvers ugyanarra a kereső alakra esik) a versmegfeleltető táblával megfeleltetett vers a címke, a bejárás sorrendjétől függetlenül. Teszt: `teszt_kartya.test_utkozesnel_a_megfeleltetett_vers_a_cimke`.
6. (apró) `hatastortenet._mu_olvasoi`: **javítva.** A csupa nagybetűs cím római száma (II–XXXIX) marad („Homilies on Genesis II”). Teszt: `teszt_s9_hatastortenet.MuCimRomaiSzam`.
7. (apró) `munkaszo._ep`: **javítva.** Az escape-elt karakter (pl. az idézet `\*`-a) nem jelölés. Teszt: `teszt_munkaszo.test_escape_csillag_nem_jeloles`.


Könnyített zárás, a szerkesztő 2026-12-06-i döntésével: a független ellenőr és a kódátnézés elmarad, a lapok nem kiadhatók, a következő lépés minden mondatot a forrásnyommal és a leltárral újraolvas.

## Zárás
Könnyített zárás, a szerkesztő 2026-12-06-i döntésével: a független ellenőr és a kódátnézés elmarad, a lapok nem kiadhatók, a következő lépés minden mondatot a forrásnyommal és a leltárral újraolvas.
