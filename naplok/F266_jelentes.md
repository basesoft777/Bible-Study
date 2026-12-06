# F266 — a lapgenerátor mondatforrás-nyoma, gyors próbája, leltára és hibafajta-kapui (241 Z17–Z18): jelentés

**A szerkesztő szava:** „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” — a mért eredmény: a három lap minden látható karakterének (523 217) megvan a forrása (sablonkulcs, értékek, értékosztály, hívó, hely), a lap bájtra azonos (9/9 fájl a main-hez); egy parancs 106 mp alatt generálja és méri a három lapot, generálás nélkül 3 mp alatt; a hét hibafajta-kapu a három lapon 28 / 104 / 40 találattal bukik (az 1. javítókör zajszűkítése után; előtte 37 / 123 / 53), mindegyik megnevezi a szöveget adó forrás kulcsát (sablon vagy kézi mező); a leltár 908 mondatfajtát és 757 várt, de meg nem jelenő tételt sorol, és 1 089 lapra nem került hívást 63 kulcson.

*FELADATOK #266 · a #241 Z17–Z18 lépése · alap: DT1053, DT1064, DT1065, DT1067, a szerkesztő döntései az integrátoron át · brief: `F266_MONDATNYOM_BRIEF.md` (befogadó PR #1031) · ág: `claude/f241-z17-mondatnyom` · gép: VPS · modell: claude-opus-5-5 tervez és ellenőriz, a kódot a `vegrehajto-sonnet` alágens írta (DT1064 (3)).*

## 1. A menet

**(A) Mondatforrás-nyom (Z17).** *scope=TEREMT-001, HAMART-001, ISTENTISZT-001 | forras=`eszkozok/general.py --cel lexikon2`, a main 053bbb51 és az ág b3dbd09a | ts=2026-12-06*
- A nyom a `sablon()`-ban keletkezik (a `Sablonok.__call__` is ide fut), a `proza()` és az `idezet()` is ad nyomot; a `Lathato` mellé kötött `(kezdet, vég, Hivas)` tartományok, az egyenlőségbe nem számítanak. A beágyazott sablon határa az `_osszevon` után is megmarad (a külső modellek javaslata szerint a hívásnál, a végső pozíció a lapíróban).
- A lapot utólag átíró három lépés a nyomot is eltolja: a `mondatzaro` pontja, az `_idezet_vedve` visszaperjele, a tábla-oszlopbeli ismétlés jegyzetbe költöztetése (`athelyezett`, `vagott` jel). A lapra nem került hívás a nyomfájlban `nincs_lapon` jellel áll.
- A nyomfájl a lap mellé kerül (`<ID>_nyom.tsv`: `hivas`, `hely`, `fajta` sorok); a `nyom.olvas` a lapot és a nyomot visszaolvassa, elavult nyomnál hibát ad.
- Mérés: a három lap mindkét nézete és az olvasási napló bájtra azonos (cmp, 9/9; a main 053bbb51-en és a rebase után a 2346aaca-n generálthoz is). Hívás 4 772 / 14 456 / 6 076, ebből a lapra nem került 1 072 / 2 246 / 1 149; `vagott` 88 / 637 / 143, `athelyezett` 10 / 192 / 55; a nyomfájl 1,35 / 4,27 / 1,80 MB; a generálás ideje nem nőtt (43,4 / 53,2 / 47,0 s; alap 47,4 / 53,1 / 46,6 s).

**Gyors próba (DT1064 (2)).** *scope=a három lap | forras=`eszkozok/lapgen_gyors_proba.py --osszevet ~/jegyzetek/f266/alap2` (a 2346aaca munkafájából generált alapvonal) | ts=2026-12-06*
- Egy folyamatban, a gép sorában: összidő 106,2 mp (a sorral 1 p 48 mp); laponként kb. 31–40 mp generálás, a kapuk 0,4–0,8 mp. Generálás nélkül (`--csak-kapu`) 2,7 mp. A próba kizárólagosan fut (technikai döntés: a lapgen-tesztsor 14,7 GB-os csúcsa mellett a gépet swapba vinné).

**(B) Hibafajta-kapuk.** *scope=a három lap mindkét nézete | forras=`lapgen/hibafajta.py`, `~/.pardes/gyors_proba/talalatok.tsv` | ts=2026-12-06*

| fajta | TEREMT-001 | HAMART-001 | ISTENTISZT-001 |
|---|---|---|---|
| SZAMKEZDET (a Z16 kapuja a tábla mondatszerű celláira is) | 1 | 1 | 1 |
| NEVELO_SZAM („A 1.2. pontban”, „mind a 575 verse”) | 1 | 3 | 3 |
| NAGYBETU_NEVELO | 0 | 0 | 0 |
| STRONG_SZO (a 3. szakasz „a H… szót fordítja” cellái) | 0 | 65 | 0 |
| ISMETLES | 12 | 27 | 15 |
| SZAM_EGYEZTETES („száma 1; közülük 0”, „1 vers, mind”) | 3 | 5 | 10 |
| ALLITAS_SZAM („minden”, „csak” szám nélkül; az integrátor kiegészítése) | 20 | 22 | 24 |
| összesen | 37 | 123 | 53 |

A kapuk listát adnak, a generálásba nincsenek bekötve (a mai lapokon bukniuk kell; a javítás a Z20). A zajt a gazda a lapon nézte és öt körben szűkíttette (a sablonszövegben álló cellahatár, a zárójeles részszám, az ezres tagolás, a félkövér alcím, a tagadott állítás, a százalékos paraméter); a „nagybetűs névelő” így a három lapon 0, a tesztpéldákon fog. Vakfolt: az `ALLITAS_SZAM` a `tobb` osztályú számnál nem tudja, hogy az állítás a számra igaz-e. Tesztek: `teszt_hibafajta` 38 (fajtánként ismert rossz és jó példa).

**Leltár (Z18).** *scope=a három lap | forras=`eszkozok/lapgen_leltar.py`, a gyors próba nyomfájljai, `adat/lapgen_sablonok.tsv` | ts=2026-12-06*
- `naplok/F266_leltar.md` (olvasói), `.tsv` (gépi), `_hiany.tsv`: 908 mondatfajta (sablonkulcs × értékosztály), 800 sablonkulcs a lapokon (a táblában 1103); a lapon álló sablon-előfordulás 2 504 / 8 860 / 3 345.
- Várt, de meg nem jelenő: (a) 300 kulcsot egyik lap sem hívott; (b) 3 kulcs meghívott, de lapra nem került (`s9.osz.forditas.*`); (c) 454 számos vagy listás paraméter, amelynek valamely osztálya (0 / 1 / több) egyik lapon sem fordult elő — ezek a Z20 egy-, több- és nullaelemes változatainak jelöltjei.
- Lefedettség (DT1065 mércéje): 523 217 látható karakterből 0 nyom nélküli.

## Code-review

`/code-review high` az `origin/main...HEAD`-en (a 0ba19e8f fejen), 5 lelet, mind javítva (7d246587):
1. (fontos) a lista típusjele (`lista(<elemtípus>)`) a kapukban nem számított számos paraméternek — javítva, előtag szerint;
2. (fontos) a leltár (c) listája ugyanezért kihagyta a listákat — javítva (301 → 454 sor);
3. (fontos) az `ALLITAS_SZAM` csak a legbelső sablontartományt nézte, a beágyazott névsablon hamis „nincs szám”-ot adott — javítva, kifelé keres;
4. (apró) a gyors próba a generálás kapuhibáján összeomlott — javítva, bukott lapként jelenti;
5. (apró, CLAUDE.md) a könyvtármodul importkor átállította a stdout-ot — javítva, a wrapper kikerült a `hibafajta.py`-ból.

## Zárás

- Kész: a nyom (A), a gyors próba, a hét kapu (B), a leltár; a lap bájtra azonos; a modultérkép újragenerálva (E46).
- Tesztek: `teszt_nyom` 25, `teszt_hibafajta` 38, `teszt_lapgen_leltar` 6, `teszt_szoveg` 20, `teszt_munkaszo` 24 zöld; a teljes push előtti kapu (benne a lapgen-tesztsor) eredménye a PR-ban.
- Nyitott, a Z20-ba (az integrátor tervsorai szerint): a kapuk találatainak javítása hibafajtánként; a Z20a–c sorok (a Z16-ból maradt (2) csomag, a túlterhelt sablon kettébontása, a jóváhagyás kötése) a Z20 tervezésénél kerülnek a briefbe.
- Tartalmi kérdés az integrátornak: a #1031 két jóváhagyandó pontja (a szerkesztő szava és a mérce vakfoltja), a brief fejlécében.

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 7 tétel

**Brief:** `F266_MONDATNYOM_BRIEF.md` (az `origin/claude/befogadas-20261206-f266` ágról olvasva) · **tartomány:** `origin/main...HEAD` = `2346aaca..bd62764e`. A fej az ellenőrzés közben `7d246587`-ről `bd62764e`-re lépett; az új commit csak a `naplok/F266_jelentes.md`-t hozza, azt tartalmilag nem olvastam. Szint: `feladatok.py szint 266` → `NINCS #266`; a diff generátorkódot érint, ezért a teljes listát futtattam.

A szerepem parancskorlátja miatt három kért lépés másképp futott vagy elmaradt: a `cmp` helyett `git diff --no-index --quiet`, a saját szkript helyett `git diff --no-index … | awk` szűrő (fájlt nem írtam), a `--csak-kapu` futtatása elmaradt.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért modell: `fable`; tényleges: Fable 5.2 (`claude-fable-5-2`). A diff adattábla `modell` mezőt nem ír; a hét commit társszerző-sora „Claude Opus 5.5” (`git log origin/main..HEAD`), a brief `modell: opus`. |
| 3. CI | ELTÉRÉS | `naplok/F266_jelentes.md:5` | `gh run list --commit 7d246587…` → `[]`; az ágnak nincs távoli párja, a fejre nincs CI-futás. Helyi futás: `PARDES_E28_CSAK=NINCS-000 python eszkozok/ellenorzes/futtat.py --valtozott <a diff 17 fájlja> --diff-alap origin/main --diff-fej HEAD` → kilépés 1, **E26 HIBA: 3**. A jelentés 5. sora a `DT-F241rv`, `DT-F241mp`, `DT-F241kh` helyőrzőre hivatkozik, amelyek már kiosztott számok (DT1064, DT1065, DT1067); a kapu javítása: `helyorzo_atiras.py --ir`. A többi szabály 0 találat vagy csak JELENTES (E25: 2, E27: 45, E30: 3, E34: 13). | <!-- szamkiosztas-kihagy -->
| 3. E28 | OK | – | A fenti futásban: „E28: nem futott (nincs érintett fájl a változások között)”. A szűkítés (`NINCS-000`) ezért nem takart el semmit; a nehéz futás tilalma miatt állítottam be. |
| G1 lap bájtra azonos | OK | `~/.pardes/gyors_proba/lexikon/`, `~/jegyzetek/f266/alap2/lexikon/` | `git diff --no-index --quiet <alap2> <gyors_proba>` a 9 fájlra (3 lap × `_TUDOMANYOS.md`, `_KIZARASOK.md`, `_olvasasi_naplo.tsv`): mind `exit=0`. `git diff 247336a8..HEAD --stat`: csak `hibafajta.py`, `teszt_hibafajta.py`, `lapgen_gyors_proba.py`, `lapgen_leltar.py`, `teszt_lapgen_leltar.py` és a naplók változtak. A generálás kódútja (`szoveg.py`, `iro.py`, `munkaszo.py`, `fo.py`, `nyom.py`, `konfig.py`) a 247336a8 óta érintetlen. |
| G1 a két könyvtár eredete | NEM ELLENŐRIZHETŐ | – | Hogy az `alap2` valóban a main `2346aaca` generálása, a `gyors_proba` pedig az ágé, lekérdezéssel nem igazolható; generálást nem indítottam. |
| G2 minden látható karakternek van nyoma | OK | `naplok/F266_leltar.md:10`, `:1695–1711` | A leltár: 523 217 látható karakterből 0 nyom nélküli. Saját számítás a nyomfájlból (awk a `fajta` és `hely` sorokon): TEREMT-001 és ISTENTISZT-001 mind a négy fajtáján `fedetlen=0`; a horgony 2365, ill. 1976 karakter, egyezik a leltárral. A TEREMT-001 fő nézet mind az 1331 sorában a fajta-tartományok összege egyenlő a sorhosszal (eltérés 0). |
| G2 hatókör | megjegyzés | `eszkozok/lapgen_leltar.py:52` | A „látható” csak a proza, sablon, idezet és horgony fajta. A `jeloles` fajtába eső olvasott jel (a jegyzet „(a)” betűjele, a pótolt mondatzáró pont) nem számít bele; TEREMT fő nézet: 8787 karakter. |
| G3 felülírt és elmaradó hívás a nyomfájlban | OK | `TEREMT-001_nyom.tsv`; `TEREMT-001_TUDOMANYOS.md:565, 596, 598` | TEREMT: `hivas` 4772 (`lapon` 3700, `nincs_lapon` 1072), `hely`-jel `vagott` 79, `athelyezett,vagott` 9, `athelyezett` 1. A lapon: az 565. sor 14–79 szakasza „(a) a közös ok alapján kizárt 6 versből…” (`vagott`), az 596. sor 4–72 „A motívum szavainak teljes bibliai keresése (a Károli magyar szava).” (`athelyezett,vagott`), az 598. sor a (b) jegyzet. A hely mindháromnál a tényleges szöveget fedi. |
| G3 elmaradó hívás a leltárban | ELTÉRÉS | `naplok/F266_leltar.md:9`, `eszkozok/lapgen_leltar.py:186–193` | A (b) lista kulcsszintű: 3 kulcs. A három nyomfájlban 956 `nincs_lapon` sablonhívás áll 51 kulcson. Ebből 953 hívás (48 kulcs) olyan kulcsé, amely máshol a lapon áll, ezért a leltárban sem darabszámként, sem listában nem látszik (`s6.indok` 88, `s6.miert.forras` 80, `e2.igazolas.heber` 64). A brief 2. pontja „a lapra nem került hívások” listáját kéri. |
| G4 egy parancs, találatszámok | OK (műtermékből) | `~/.pardes/gyors_proba/talalatok.tsv` | A fájl 213 adatsora: TEREMT-001 37 (2–38. sor), HAMART-001 123 (39–161.), ISTENTISZT-001 53 (162–214.). Egyezik a megadott számokkal. |
| G4 saját `--csak-kapu` futás | NEM ELLENŐRIZHETŐ | `eszkozok/lapgen_gyors_proba.py` | Nem futtattam: nincs a megengedett parancsaim között. Kódolvasás szerint `--tsv` nélkül nem ír fájlt. A `hibafajta.py` a 247336a8 után változott (`7d246587`: lista-típus javítás), így nem igazolt, hogy a `talalatok.tsv` a fej kódjával készült. A mért idő sem ellenőrizhető. |
| G5 jó és rossz példa fajtánként | OK | `eszkozok/lapgen/tesztek/teszt_hibafajta.py` | `python eszkozok/lapgen/tesztek/teszt_hibafajta.py` → 38 teszt OK; `teszt_nyom.py` → 25 OK; `python eszkozok/teszt_lapgen_leltar.py` → 6 OK. Mind a hét fajtának van rossz és jó esete. Az `-m unittest lapgen.tesztek.…` alak `ModuleNotFoundError: kozos` hibát ad; a fájl közvetlenül fut. |
| G5 minták: valódi hiba | OK | `TEREMT-001_TUDOMANYOS.md:140, 145`; `talalatok.tsv:38, 50, 160, 213` | SZAMKEZDET: „\| 43 igehely; egyes hivatkozások…” (cella eleji szám). SZAM_EGYEZTETES: „— 1 vers, mind csoportosan”. NEVELO_SZAM (7 db): „A 1.2. pontban”, „mind a 575 verse”, „A 51 vers”. Kulcs mindegyiknél van. NAGYBETU_NEVELO: 0 találat mindhárom lapon. |
| G5 idézet-kivétel az ISMETLES-ben | ELTÉRÉS | `eszkozok/lapgen/hibafajta.py:337–340`; `HAMART-001_TUDOMANYOS.md:1015, 1037` | Az 1015. sor nyoma: 4–7 `idezet:B16`, 8–50 `idezet:B14`; a sablon csak a „- ” jel. A kapu mégis ISMETLES-t ad (sorok: 1015, 1037), mert elég egy SABLON karakter, a szavakat pedig a teljes szövegből veszi. Az `s4.p2.olv.sor.*` kulcscsaládon 13 ilyen találat van (HAMART 10, ISTENTISZT 3); egyet néztem meg nyommal. A brief: „a szótári idézet (BDB/Thayer) kivétel”. A `test_idezet_kivetel` csak a teljesen idézet sort fedi. |
| G5 a megnevezett kulcs nem a forrás | ELTÉRÉS | `eszkozok/lapgen/hibafajta.py:84–89`; `HAMART-001_TUDOMANYOS.md:695` | A 695. sor „a H4893 szót fordítja” szövege a nyom szerint `proza:indoklas_kh` (kézi mező, 68–159), szülője `s6.indok`. A találat kulcsa `s6.indok`, mert a kapu csak `sablon` fajtájú hívást vesz kulcsnak. Mind a 65 STRONG_SZO találat (HAMART) így áll. A javítás helye a kézi mező, nem a sablon; a találat ezt nem mutatja. |
| G5 zaj | ELTÉRÉS | `eszkozok/lapgen/hibafajta.py:421–423, 354–355` | ALLITAS_SZAM: 66 találatból legalább 33 nem adatállítás. Jelmagyarázat-sor 18 (`jm.t03`, `t05`, `t20`, `t23`, `t26`: „Remez — csak felismerés…”), Kolofon 6, az „összesen” összegcímke 9 (`összes\w*` illik rá: „Megvizsgált versek összesen”). SZAM_EGYEZTETES: sorszámra 3 találat („1. szócikk a 2 közül”, `i=1`). Valódi jelölt például: `fej.motivum` „amely minden helyén áll”, `s4.p9.kov.szinte` „szinte mindenütt egyértelmű”. |
| G6 leltár és nyomfájl | OK | `naplok/F266_leltar.tsv`, `naplok/F266_leltar.md:8, 22–23` | Sablon-`hely` sorok: 2504 / 8860 / 3345, egyezik. `s6.indok`: 36 / 275 (256+19) / 76. `cim.szamozott`: 159 / 155 / 150 (14+145, 14+141, 14+136). `d13.bent.miert`: 1/1/1. 800 + 300 + 3 = 1103, a sablontábla sorainak száma. A STRONG_SZO 60+5 a `talalatok.tsv`-vel egyezik. |
| G6 hiánylisták | OK, megjegyzéssel | `naplok/F266_leltar_hiany.tsv` | (a) 300, (b) 3, (c) 454. A (c) sorszám-paramétert is elemszámként kezel (`cim.szamozott` `sorszam`: hiányzik 0); a leltár maga „jelölt”-nek nevezi. A (b) lista szűkségét l. fent. |
| G6 / A1 proveniencia | ELTÉRÉS | `naplok/F266_leltar.md:3` | A sor megvan (`scope=…@git:0ba19e8f \| forras=… \| ts=2026-12-06T11:12:37+01:00`). A leltárt azonban a `7d246587` kódjával (lista-típus javítás) generálták újra: `git diff 0ba19e8f..HEAD --stat` a három leltárfájlt változottnak mutatja. A megjelölt commit kódja ezt a tartalmat nem adja. A két `.tsv`-ben nincs proveniencia-sor. |
| A2 | OK | – | A diff nem érinti a `NYITOTT_FELADATOK.md`-t és átadó dokumentumot. |
| A3–A5 | OK (nem érintett) | – | `git diff --stat origin/main...HEAD`: nincs motívum-, lexikon-, tanulmány- vagy adatfájl; generált kimenet nincs a diffben. |
| A6 | OK | – | E12–E15: 0 találat a fenti futásban. |
| A7 kódszabályok | OK | `eszkozok/lapgen_gyors_proba.py:39–42`, `eszkozok/lapgen_leltar.py:38–41`, `eszkozok/teszt_lapgen_leltar.py:17–20` | A stdout-wrapper a docstring és az importok után áll. A TSV-olvasás mindenhol `split('\t')`, `csv` modul nincs. Szöveg és commit magyar. |
| A7 a kapuk nincsenek bekötve | OK | `eszkozok/lapgen/fo.py:15, 247` | A `fo.py` diffje csak a `nyom`-ot és a `nyom_gyujtes`-t importálja. A `hibafajta`-t a diffben csak a `lapgen_gyors_proba.py`, a `lapgen_leltar.py` és a tesztek importálják. |
| brief `ir` mezője | ELTÉRÉS | `eszkozok/teszt_lapgen_leltar.py` | A fájl nincs az `ir` listán. A `naplok/F266_leltar*` kimenetet a brief 3/4. lépése megnevezi. |
| brief ⛔ (5. lépés) | NEM ELLENŐRIZHETŐ | – | A diffben tartalmi döntés nincs (a lap bájtra azonos, javítás nem történt). Hogy ment-e kérdés az integrátorhoz, a diffből nem látszik. |
| lapgen-tesztsor, `teszt_futtat.py --diff` | NEM ELLENŐRIZHETŐ | – | Nem futtattam: nehéz futás, a gép sora foglalt. Az „nincs új bukás a lapgen-tesztsorban” feltétel így nyitott, különösen hogy a `fo.futtat` minden generálásnál új `<ID>_nyom.tsv` fájlt ír a lap mellé. |
| lista 1: törölt sorok | OK | – | `git diff --stat origin/main...HEAD`: 17 fájl, 5813 beszúrás, 38 törlés; a törlések a hat módosított kódfájl átírt sorai, adatsor nem törlődött. |
| lista 2: kulcstartomány | OK | `adat/lapgen_sablonok.tsv` | 1103 sablonkulcs = 800 a lapon + 300 meg nem hívott + 3 lapra nem került. |
| lista 3: a „nulla-diff” hatóköre | megjegyzés | – | Érvényes: a három lap két nézete és az olvasási napló, a 247336a8-as futás kimenetén. Nem érvényes: más motívum lapja, a kiadási mód, és a `<ID>_nyom.tsv` (új fájl, nincs mihez mérni). |
| lista 4: adattáblák sorszáma | OK | – | `git diff --numstat origin/main...HEAD -- 'adat/*.tsv' 'konkordancia/*.tsv'` üres: minden tábla Δ = 0. |
| lista 5: „Nincs benne” pontok | OK | – | Javítás a lapon nincs (bájtra azonos), a kapuk nincsenek bekötve. |

Az eltérések súlyossági sorrendben:

1. **E26 HIBA ×3** a `naplok/F266_jelentes.md:5`-ben, és a fejre nincs CI-futás; a „CI zöld a pusholt fejen” feltétel ma nem teljesül.
2. **Az ISMETLES kapu idézetszöveget mér** (`hibafajta.py:337–340`): 13 találat a szótári jelentéslistákon, a brief idézet-kivétele ellenére.
3. **A találat kulcsa a burkoló sablon, nem a forrás**: 65 STRONG_SZO találat `s6.indok` néven fut, holott a szöveg a `proza:indoklas_kh` kézi mezőből jön.
4. **A leltár nem mutatja a lapra nem került hívásokat**, ha a kulcs máshol megjelenik: 953 hívás, 48 kulcs.
5. **Zaj**: az ALLITAS_SZAM találatainak legalább fele statikus módszertani szöveg vagy az „összesen” címke; a SZAM_EGYEZTETES sorszámot is elemszámnak vesz.
6. **A leltár proveniencia-sora** (`@git:0ba19e8f`) nem azt a kódot jelöli, amely a commitolt tartalmat adta; a két `.tsv`-ben nincs proveniencia.
7. **Az `ir` listán kívüli fájl**: `eszkozok/teszt_lapgen_leltar.py`.

Apróság, nem tétel: a `eszkozok/lapgen_gyors_proba.py:11–12` docstringjében kettőzött „a / a szabály”.

## 1. javítókör (az 1. ellenőrzés után)

*scope=az 1. ellenőrzés 7 tétele | forras=`naplok/F266_jelentes.md` „Független ellenőrzés — 1. ellenőrzés”, `eszkozok/lapgen_gyors_proba.py --csak-kapu`, `lapgen/tesztek/teszt_hibafajta.py`, `teszt_nyom.py`, `eszkozok/teszt_lapgen_leltar.py` | ts=2026-12-06*

Kör: 1 / 2 (szint: teljes). Besorolás (a gazda technikai döntése, DT920): mind a hét tétel `mechanikus`, `tartalmi` és `teves` nincs. A kódot a `vegrehajto-sonnet` alágens írta (claude-sonnet-5-5), a gazda átnézte és a 2. tételt egyszer visszaadta.

| tétel | mit | commit |
|---|---|---|
| 1. E26 | a fejlécben a végleges számok (DT1064, DT1065, DT1067); az ellenőri szakasz helyőrzőt idéző sora gépi `<!-- szamkiosztas-kihagy -->` jelölést kapott, a szövege változatlan (előzmény: a 218C átadó, `accd0e37`); a CI a pusholt fejen fut | 0df1008d, cb6871a4 |
| 2. ISMETLES | a mondat-ismétlés kulcsa a teljes mondat (idézettel), feltétele, hogy az idézet kimaszkolása után is legalább 6 szó és sablonkarakter maradjon: az idézetszöveg ismétlése nem jelez, a csak idézetben különböző sablonmondat sem (az első, maszkolt kulcsú javítás ezt hamisan azonosnak vette: 27 → 35, ezért visszaadva) | 32d18121, 67e21f55 |
| 3. kulcs | a találat kulcsa a helyet fedő legbelső hívás, bármely fajtájú (`proza:…`, `idezet:…` is): a 65 STRONG_SZO találat kulcsa `proza:indoklas_kh`; a leltár a hibát a legbelső sablonhíváshoz rendeli | 97fe7ed4 |
| 4. leltár | (d) szakasz és `lapra_nem_kerult` oszlop: 1 089 lapra nem került hívás 63 kulcson (956 `nincs_lapon` + 133 horgonyjelű), ebből 60 kulcs máshol a lapon áll; legnagyobbak `s6.indok` 88, `s6.miert.forras` 80, `e2.igazolas.heber` 64 | 5db0ec41, 57d200e9 |
| 5. zaj | ALLITAS_SZAM: a mondaton kívüli ős számos paramétere nem igazol és nem vádol; a Jelmagyarázat és a Kolofon számos paraméter nélküli statikus szövege nem találat; az „összesen” címke kimarad (az „összes” marad). SZAM_EGYEZTETES: a pontra végződő sorszám nem elemszám | 5b96eb6a |
| 6. proveniencia | a leltár `@git:` jele a tartalmat adó kód (`eszkozok/lapgen`, `lapgen_leltar.py`) utolsó commitja, eltérő munkafánál `-dirty`; mindhárom leltárfájl első sora proveniencia-sor | 564df4fe, 57d200e9, 8674bbdd |
| 7. `ir` | a brief `ir` listáján a `eszkozok/teszt_lapgen_leltar.py` is (a befogadó ágon, #1031) | 6a225338 |

Kapuk a három lapon (T / H / I), előtte → utána: SZAMKEZDET 1/1/1 → 1/1/1; NEVELO_SZAM 1/3/3 → 1/3/3; NAGYBETU_NEVELO 0/0/0 → 0/0/0; STRONG_SZO 0/65/0 → 0/65/0; ISMETLES 12/27/15 → 11/18/11; SZAM_EGYEZTETES 3/5/10 → 3/3/9; ALLITAS_SZAM 20/22/24 → 12/14/16; összesen 37/123/53 → 28/104/40. Mindhárom lap bukik. A generátor nem változott, a lap bájtra azonos marad.

Tesztek: `teszt_hibafajta` 44, `teszt_nyom` 25, `teszt_lapgen_leltar` 8, zöld (fajtánként ismert rossz és ismert helyes példa; a 2., 3. és 5. tétel új tesztjei a régi kódon bukó példák).

Technikai döntések (DT920): (1) a számos paraméter nélküli „minden”/„csak” mondat az adatszakaszokban találat marad (a szám nem igazolja; pl. `s4.p9.kov.szinte`, `fej.motivum`), csak a Jelmagyarázat és a Kolofon módszertani szövege kivétel; (2) a `d12.osszesen.nev` („Összesen, minden vers egyszer számolva”) „minden” szava találat marad; (3) a main befésülve (e8a85ce6), a generátort nem érinti.
