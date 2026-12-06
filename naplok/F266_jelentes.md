# F266 — a lapgenerátor mondatforrás-nyoma, gyors próbája, leltára és hibafajta-kapui (241 Z17–Z18): jelentés

**A szerkesztő szava:** „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” — a mért eredmény: a három lap minden látható karakterének (523 217) megvan a forrása (sablonkulcs, értékek, értékosztály, hívó, hely), a lap bájtra azonos (9/9 fájl a main-hez); egy parancs 106 mp alatt generálja és méri a három lapot, generálás nélkül 3 mp alatt; a hét hibafajta-kapu a három lapon 29 / 109 / 43 találattal bukik (a két javítókör után; az első mérés 37 / 123 / 53), mindegyik megnevezi a szöveget adó forrás kulcsát (sablon vagy kézi mező); a leltár 908 mondatfajtát és 757 várt, de meg nem jelenő tételt sorol, és 1 089 lapra nem került hívást 63 kulcson.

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

## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 3 tétel

**Brief:** `F266_MONDATNYOM_BRIEF.md` (az `origin/claude/befogadas-20261206-f266` ágról, fej `6a225338`) · **tartomány:** `9c9199e2..dcf2123c`, a merge (`e8a85ce6`) main-változásai nélkül · 2. ellenőrzés, az 1. javítókör után. Szint: `feladatok.py szint 266` → `NINCS #266`; a diff kapukódot érint, a teljes listát futtattam.

A szerepem parancskorlátja mellett: a fájlok szűrt olvasása `git diff --no-index /dev/null <fájl> | grep/awk/cut` alakban ment. A feladat szerinti scratchpadbe négy segédfájlt írtam (`futtat.txt`, `talalatok_uj.tsv`, `nemlapon.tsv`, `hibak.tsv`); a repóba semmit. A `lapgen_leltar.py`-t nem futtattam (nincs a megengedett parancsok között), a leltárt a nyomfájlokból és a kapu-kimenetből számoltam vissza. Lapgenerálás és lapgen-tesztsor nem futott.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `fable`; tényleges: Fable 5.2 (`claude-fable-5-2`). A diff adattábla `modell` mezőt nem ír. `git log --no-merges 0885c7f0..dcf2123c`: a kódcommitok társszerzője „Claude Sonnet 5.5”, a jelentés-commitoké „Claude Opus 5.5”; egyezik a jelentés leírásával. |
| 1. tétel: E26 | OK | `naplok/F266_jelentes.md:5, 65` | `PARDES_E28_CSAK=NINCS-000 .venv/bin/python eszkozok/ellenorzes/futtat.py --valtozott <a 17 fájl> --diff-alap origin/main --diff-fej HEAD` → kilépés 0, `E26 (0 talalat)`. Csak JELENTES: E25 2, E27 45, E30 6, E34 13. A fejlécben végleges számok állnak; a 65. sor szövege változatlan, a végén a `szamkiosztas-kihagy` jelölés. |
| 1. tétel / 3. CI a pusholt fejen | ELTÉRÉS | `naplok/F266_jelentes.md:117` | `git rev-parse HEAD origin/claude/f241-z17-mondatnyom` → mindkettő `dcf2123c` (pusholva). `gh run list --branch claude/f241-z17-mondatnyom` → `[]`; `gh run list --commit dcf2123c…` → `[]`. A fejre nincs CI-futás, a jelentés „a CI a pusholt fejen fut” állítása nem igazolható. A brief „a CI zöld a pusholt fejen” feltétele nyitott. |
| 3. E28 / E29 | OK (helyi) | – | Ugyanabban a futásban: „E28: nem futott (nincs érintett fájl a változások között)”, `E29 (0 talalat)`. A `NINCS-000` szűkítés semmit nem takart el. |
| 2. tétel: idézetkivétel | OK | `eszkozok/lapgen/hibafajta.py:343–370` | `lapgen_gyors_proba.py --csak-kapu --tsv <scratchpad>/talalatok_uj.tsv`, összevetve a régi `~/.pardes/gyors_proba/talalatok.tsv`-vel. Az öt tisztán idézetszövegű sor (HAMART 1015, 1496, 1643, 1650; ISTENTISZT 685; nyom: `idezet:B14/B18`) már nem találat. A csak idézetben különböző sablonmondatra van teszt (`test_mondat_ismetles_csak_a_nem_idezet_szoveget_meri`). |
| 2. tétel: a javítás mellékhatása | ELTÉRÉS | `eszkozok/lapgen/hibafajta.py:367–368`; `TEREMT-001_TUDOMANYOS.md:687, 807`; `HAMART-001_TUDOMANYOS.md:1354, 1356` | Az „idézet nélkül legalább 6 szó” feltétel nem idézet ismétlést is elnyel. (a) „Felhasználási feltétel: CC BY-SA 4.0.” mindhárom lapon kiesett (TEREMT 687/807, HAMART 1161/1813, ISTENTISZT 577/856). Ez sablonmondat (`s4.p3.bevezeto.*`), a licencnév `idezet:B01` fajtájú paraméter, nem szótári idézet. Ugyanez az ismétlésfajta a megmaradt `s4.p1.bevezeto.gorog` találat. (b) Hat kiesett sor szövege kézi mező (`proza:cimke_hu`), nem idézet: HAMART 1354, 1654, 1746, 1747; ISTENTISZT 538, 667. Azért estek ki, mert a jelentésszám (`idezet:B17`) maszkolása után 6 szó alá kerültek. Ugyanez a fajta a HAMART 1356/1382 és 1357/1386 soron találat maradt, mert hosszabb. A kiesett 14 ISMETLES találatból így 5 idézet és 9 nem idézet; a jelentés ezt nem bontja. |
| 3. tétel: a kulcs a legbelső hívás | OK | `eszkozok/lapgen/hibafajta.py:96–104` | Az új kimenetben a STRONG_SZO kulcsa 65/65 `proza:indoklas_kh`. A régi és az új kimenet között más találat kulcsa nem változott. Teszt: `test_kulcs_a_legbelso_hivas_barmely_fajtaju` (próza, idézet, burkoló). A régi `test_kulcs_a_nyombol` próza-tartománya `(0, len)`-ről `(0, 4)`-re szűkült; ez az új szabályból következik. |
| 3. tétel: a leltár hozzárendelése | OK | `naplok/F266_leltar.tsv` | A `hibak` oszlop összege fajtánként: STRONG_SZO 65 (`s6.indok` 60+5), ISMETLES 40, ALLITAS_SZAM 42, SZAM_EGYEZTETES 15, NEVELO_SZAM 7, SZAMKEZDET 3. Egyezik a friss kapu-kimenettel (11+18+11, 12+14+16, 3+3+9, 1+3+3, 1+1+1). A commitolt leltár tehát a fej kapukódjának felel meg. |
| 4. tétel: (d) szakasz és oszlop | OK | `naplok/F266_leltar.md:9, 1621`; `naplok/F266_leltar_hiany.tsv` | Saját számítás a három nyomfájlból (sablon `hivas` sor `hely` sor nélkül): 1 089 hívás, 63 kulcs; jel szerint 956 `nincs_lapon` + 133 `nincs_lapon,horgony`. A `hiany.tsv`-ben 60 `d` sor. Legnagyobbak: `s6.indok` 88, `s6.miert.forras` 80, `e2.igazolas.heber` 64. Mind egyezik a jelentéssel. |
| 4. tétel: az oszlop értelmezése | megjegyzés | `naplok/F266_leltar.tsv` (14. oszlop) | A `lapra_nem_kerult` kulcsszintű érték, a kulcs minden osztály-során megismétlve. Soronként összeadva 1 601, kulcsonként egyszer 1 086 (= 1 089 − a három (b) kulcs). |
| 5. tétel: zajszűkítés, a kivett szöveg | OK | `eszkozok/lapgen/hibafajta.py:453, 464, 490–508` | A kivett ALLITAS_SZAM találatok laponként: `jm.t03`, `t05`, `t20`, `t23`, `t26`, `kolofon.modszer`, `kolofon.megjeloles.twot`, `d13.osszes.nev`. Mind módszertani szöveg vagy az „összesen” címke; adatállítás nincs köztük. A szakaszcímek illenek a mintára (`## Jelmagyarázat és rövidítések`, `## Kolofon`). A megmaradtak között ott vannak a valódi jelöltek (`fej.motivum`, `s4.p9.kov.szinte`, `s8.hatokor`, `s9.usz.bevezeto.szopar` „osztály 0”). |
| 5. tétel: sorszám-kivétel | OK | `eszkozok/lapgen/hibafajta.py:443–444`; `adat/lapgen_sablonok.tsv` | A három kivett SZAM_EGYEZTETES találat mind „1. szócikk a 2 közül” alakú. A sablontábla 43 sablonja illik a `{nev}.` mintára; mind sorszám, szakaszszám vagy kiadásszám, elemszám nincs köztük. |
| 5. tétel: a „mondaton kívüli ős” szabály | megjegyzés | `eszkozok/lapgen/hibafajta.py:493–505` | A docstring szerint az ős száma „sem nem igazol, sem nem vádol”. A kód szerint ha a mondaton kívüli ősnek van számos paramétere, a mondat nem találat, vagyis hatásában felment. A három lapon ez egy találatot sem vett ki. |
| 6. tétel: proveniencia | OK | `naplok/F266_leltar.md:3`, `F266_leltar.tsv:1`, `F266_leltar_hiany.tsv:1` | Mindhárom fájl első (az `.md`-ben a harmadik) sora `scope=…@git:67e21f55 \| forras=… \| ts=2026-12-06T11:37:27+01:00`. `git log -1 --format=%h -- eszkozok/lapgen eszkozok/lapgen_leltar.py` → `67e21f55`. Sorszámok: `.tsv` 910 (proveniencia + fejléc + 908), `hiany.tsv` 819 (300 + 3 + 454 + 60 + 2). |
| 7. tétel: `ir` lista | OK | a brief fejléce | `git show origin/claude/befogadas-20261206-f266:F266_MONDATNYOM_BRIEF.md`: az `ir` listán szerepel az `eszkozok/teszt_lapgen_leltar.py`. |
| 7. tétel: a hordozó PR | ELTÉRÉS (a tartományon kívül) | `F266_MONDATNYOM_BRIEF.md:13, 24` (befogadó ág) | `gh run view 47639000895 --json headSha,conclusion,jobs`: `headSha` `6a225338`, `failure`, bukott job `e2_e37`. A napló (`--log-failed`) szerint E26 HIBA ×3: a brief a `DT-F241rv`, `DT-F241mp`, `DT-F241kh` helyőrzőre hivatkozik. Ez ugyanaz a hiba, amelyet az 1. tétel a jelentésben javított; a briefben megmaradt. Az `ir`-javítást hordozó #1031 így piros. | <!-- szamkiosztas-kihagy -->
| tesztek | OK | – | `teszt_hibafajta.py` → 44 OK; `teszt_nyom.py` → 25 OK; `teszt_lapgen_leltar.py` → 8 OK. Egyezik a jelentéssel. |
| „az új tesztek a régi kódon buknak” | NEM ELLENŐRIZHETŐ | `naplok/F266_jelentes.md:127` | A régi kódon nem futtattam tesztet. |
| a jelentés számai: kapuk | OK | `naplok/F266_jelentes.md:3, 125` | Friss `--csak-kapu` futás: 28 / 104 / 40; fajtánként SZAMKEZDET 1/1/1, NEVELO_SZAM 1/3/3, NAGYBETU_NEVELO 0/0/0, STRONG_SZO 0/65/0, ISMETLES 11/18/11, SZAM_EGYEZTETES 3/3/9, ALLITAS_SZAM 12/14/16. Az „előtte” a régi kimenetben 213 sor (37/123/53). Összidő 2,7 mp. |
| a jelentés régi szakaszai | megjegyzés | `naplok/F266_jelentes.md:18–31, 35, 50` | A (B) táblázat és a Zárás a javítókör előtti számokat adja „előtte” jelölés nélkül (37/123/53; tesztek 38 és 6; a leltárnál csak (a)–(c)). A (B) forrásaként megnevezett `~/.pardes/gyors_proba/talalatok.tsv` ma is a régi, 213 soros fájl. Az első sor és a javítókör szakasza a friss számot adja. |
| A1 | OK | `naplok/F266_jelentes.md:111` | A javítókör szakaszának van proveniencia-sora; a számai a fenti mérésekkel egyeznek. |
| A2 | OK | – | A javítókör commitjai nem érintik a `NYITOTT_FELADATOK.md`-t és átadó dokumentumot (`git log --no-merges --name-only 0885c7f0..dcf2123c`). |
| A3–A5 | OK (nem érintett) | – | A vizsgált diffben nincs motívum-, lexikon-, tanulmány- vagy adatfájl. |
| A6 | OK | – | E12–E15: 0 találat a helyi futásban. |
| G: a lap bájtra azonos | OK (a diffből) | – | `git diff --numstat 9c9199e2 dcf2123c -- eszkozok/lapgen`: csak `hibafajta.py` és `tesztek/teszt_hibafajta.py` változott; a generálás kódútja érintetlen. Generálást nem indítottam. |
| G: a kapuk nincsenek bekötve | OK | – | Ugyanebből: a `fo.py` a javítókörben nem változott. |
| lapgen-tesztsor | NEM ELLENŐRIZHETŐ | – | Nem futtattam (a gép sora foglalt, a feladat tiltja). A „nincs új bukás a lapgen-tesztsorban” feltétel nyitott. |
| lista 1: törölt sorok | OK | – | `git diff --numstat` a nyolc fájlra: kód 17 + 1 + 23 + 2 törölt sor (átírt sorok), jelentés 3, `leltar.md` 15, `leltar.tsv` 909 (minden adatsor új oszlopot kapott), `hiany.tsv` 0. Adatsor nem tűnt el: 908 mondatfajta előtte és utána. |
| lista 2: kulcstartomány | OK | – | 800 + 300 + 3 = 1 103 sablonkulcs, változatlan; (d) 60 + 3 = 63 kulcs. |
| lista 3: a „nulla-diff” hatóköre | megjegyzés | – | A javítókörben a lapra nézve csak annyi igazolt, hogy a generátor kódja nem változott. A lapfájlok friss bájt-összevetése nem történt; a kapu-kimenet a korábbi `~/.pardes/gyors_proba` lapokon készült. |
| lista 4: adattáblák sorszáma | OK | – | `git diff --numstat origin/main...HEAD -- 'adat/*.tsv' 'konkordancia/*.tsv'` üres: minden tábla Δ = 0. A `naplok/` alatti két `.tsv` nem adattábla: `leltar.tsv` +1 sor (proveniencia), `hiany.tsv` +61 (60 `d` + proveniencia). |
| lista 5: a brief ⛔ pontja | NEM ELLENŐRIZHETŐ | `naplok/F266_jelentes.md:113, 129` | A jelentés a hét tételt `mechanikus`-nak sorolja, és három technikai döntést rögzít (DT920). Hogy a „mi hiba” kérdés (mely „minden”/„csak” mondat marad találat, mi számít idézetnek) ment-e az integrátorhoz, a diffből nem látszik. |

Az eltérések súlyossági sorrendben:

1. **A pusholt fejre (`dcf2123c`) nincs CI-futás.** A jelentés szerint a CI ott fut; a brief „zöld a pusholt fejen” feltétele nem igazolt. Helyben az E26 már 0 találat.
2. **Az ISMETLES új feltétele nem idézet ismétlést is elnyel.** Három sablonmondat-ismétlés (a licencmondat, laponként egy) és hat kézi mezős sor kiesett, miközben két ugyanilyen kézi mezős sor találat maradt. Az idézet fajtájú paraméter itt nem szótári idézet. Hogy a jelentéslista és a szakaszcímke azonos címkéje hiba-e, tartalmi kérdés; a kapu ma szóhossz szerint dönt róla.
3. **A befogadó PR (#1031) piros a `6a225338` fejen**, E26 HIBA ×3 a brief saját helyőrzőin. A tartományon kívül esik, de a 7. tétel javítása ezen az ágon áll.

## 2. javítókör (a 2. ellenőrzés után)

*scope=a 2. ellenőrzés 3 tétele | forras=`naplok/F266_jelentes.md` „Független ellenőrzés — 2. ellenőrzés”, `eszkozok/lapgen_gyors_proba.py --csak-kapu`, a három tesztfájl, `push_elott.py` | ts=2026-12-06*

Kör: 2 / 2 (szint: teljes). Besorolás (DT920): mind a három `mechanikus`; az 1. formai (a zöld CI zárja).

| tétel | mit | commit |
|---|---|---|
| 1. CI a pusholt fejen | a PR megnyitásával a CI a fejen fut; az eredménye a PR-ban | – |
| 2. ISMETLES | az idézetkivétel csak a szótári szöveg idézetére áll (`SZOTARI_IDEZET_KODOK`: B14 Thayer, B17 BDB, B18 BDB magyar), és csak legalább 3 szavas tartományra (a szóközzel elválasztott, betűt tartalmazó szakasz a szó: a „Hiph'il 1”, „Qal 3.b” címke nem szövegidézet); a licencmondat (B01) és a hat címkés sor (HAMART 1354, 1654, 1746, 1747; ISTENTISZT 538, 667) újra találat | d0abaeec, 4f6483c2 |
| 3. #1031 piros | a briefben a kiosztott helyőrzők a végleges számokra írva (`helyorzo_atiras.py --ir`) | 3e7dbf92 (a befogadó ágon) |

Kapuk (T / H / I): ISMETLES 11/18/11 → 12/23/14; a többi változatlan; összesen 28/104/40 → 29/109/43. Mindhárom lap bukik. Tesztek: `teszt_hibafajta` 47, `teszt_nyom` 25, `teszt_lapgen_leltar` 8, zöld. A leltár `hibak` oszlopa fajtánként egyezik a kapu-kimenettel; a többi leltárszám változatlan.

## A brief határán túl javítva

- `eszkozok/ellenorzes/tesztek/test_szabalyok.py` (7dbfe9ed): a push előtti kapuban a `KimenetiCsereTilalomTeszt` bukott, mert a nyom és a kapu három függvénye (`szoveg.py:_hivo` a hívó modulútja, `nyom.py:_cella` a nyomfájl cellája, `hibafajta.py:_nevelo_szam` mérés) csere-hívást tartalmaz. Egyik sem írja a lapot; indokkal az engedélylistára kerültek (DT935: gépies, néhány sor).
- A push előtti kapu E18 jelzése (`FELADATTERKEP.html`, `feladatterkep.json`) a kapu régi alapjából (2346aaca) jön: a befésült main változásait a PR-énak vette; a CI a friss main-hez mér.

## Független ellenőrzés — 3. ellenőrzés

ELTÉRÉS: 2 tétel

Brief: `F266_MONDATNYOM_BRIEF.md` (befogadó ág `origin/claude/befogadas-20261206-f266`, PR #1031, fej `3e7dbf92`) · tartomány: `34dea879..4ecd21a6` (ág `claude/f241-z17-mondatnyom`, PR #1035) · 3. ellenőrzés, a 2. javítókör mércéjével.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | A fejléc `model: fable`, a session tényleges modellje Fable 5.2 (`claude-fable-5-2`). |
| 0. a menet `modell` mezői | NEM ELLENŐRIZHETŐ | `naplok/F266_jelentes.md:5` | `git log --format='%h … %(trailers:key=Co-Authored-By…)' 34dea879..4ecd21a6`: `7dbfe9ed`, `4ecd21a6` Claude Opus 5.5; `d0abaeec`, `4f6483c2` Claude Sonnet 5.5. Ez egyezik a jelentés fejlécével (opus tervez, sonnet kódol), de a munkát végző session tényleges modelljét nem tudom lekérdezni. Adattábla `modell` mezőt a diff nem ír. |
| szint | NEM ELLENŐRIZHETŐ | – | `python eszkozok/feladatok.py szint 266` → `NINCS #266`, kilépés 1 (a feladat ezen az ágon nincs a táblában). A jelentés „szint: teljes” sora alapján a teljes listát vettem. |
| 2. ellenőrzés 1. tétele: CI a #1035 fején | ELTÉRÉS | futás `47640317422` | `gh run view 47640317422 --json headSha,status,conclusion,jobs`: `headSha` = `4ecd21a6…` (egyezik a fejjel), a futás `in_progress`, de az `e2_e37` job már `failure`. Zöld: `tesztek_1`, `tesztek_2`, `titokkereses`, `feladatkovetes`, `gyokerok`; az `e1` még fut. A bukott szabályt nem tudtam megnevezni: `gh run view --job 146052971797 --log` → „logs will be available when it is complete”. |
| 3. CI-jelentés (E1–E37) | NEM ELLENŐRIZHETŐ | – | Befejezett futás a fejre nincs. A `futtat.py`-t nem futtattam, mert az E28 lapgenerálást indíthat, és a megbízás ezt tiltja. |
| 2. tétel: az ISMETLES idézetkivétele (kód) | OK | `eszkozok/lapgen/hibafajta.py:112-140` | `git diff 34dea879 4ecd21a6 -- eszkozok/lapgen/hibafajta.py`: nyommal csak az `idezet` fajtájú, `B14`/`B17`/`B18` kódú, legalább 3 betűs szót tartalmazó tartomány maszkolódik. Nyom nélküli sorban a régi viselkedés marad (minden `Fajta.IDEZET`). |
| 2. tétel: a licencmondat találat | OK | `kapu.tsv:16,104,159` | `.venv/bin/python eszkozok/lapgen_gyors_proba.py --csak-kapu --tsv <scratchpad>/kapu.tsv`: `s4.p3.bevezeto.gorog` „Felhasználási feltétel: CC BY-SA 4.0.” T 687/807, H 1161/1813, I 577/856. |
| 2. tétel: a hat címkés sor találat | OK | `kapu.tsv:113,117,118,119,158,167` | Ugyanaz a futás: HAMART 1354, 1654, 1746, 1747; ISTENTISZT 538, 667, mind ISMETLES. |
| 2. tétel: a tisztán szótári idézet ismétlése nem találat | OK (egységteszt) · NEM ELLENŐRIZHETŐ (valós lap) | `eszkozok/lapgen/tesztek/teszt_hibafajta.py:214-251` | `test_szotari_idezet_ismetlese_helyes` zöld mindhárom kódra. Valós lapon nem igazoltam: a nyomfájlt a feltételezett úton (`~/.pardes/gyors_proba/lexikon/HAMART-001_TUDOMANYOS_nyom.tsv`) nem találtam, a megengedett parancsokkal a könyvtárat nem tudom listázni, a lapot pedig nem olvasom. Hogy a három lapon van-e egyáltalán legalább 3 szavas B14/B17/B18 tartomány ismétlődő mondatban, nem mértem. |
| G/D: „a szótári idézet (BDB/Thayer) kivétel” | OK, megjegyzéssel | `eszkozok/lapgen/hibafajta.py:117` | A 3 szavas küszöb a briefben nem áll; a jelentés megnevezi. A küszöb csak találatot ad hozzá, nem nyel el. A rövid szótári tartomány és a címke megkülönböztetése továbbra is szószám szerint történik; hogy ez tartalmilag jó-e, az integrátor kérdése (brief 3.5 ⛔). |
| a jelentés számai: 29 / 109 / 43 | OK | `naplok/F266_jelentes.md:3,193` | A kapu kimenete: `BUKÁS TEREMT-001: 29`, `HAMART-001: 109`, `ISTENTISZT-001: 43`; a `kapu.tsv` 181 adatsor. |
| a jelentés számai: ISMETLES 12 / 23 / 14 | OK | `naplok/F266_jelentes.md:193` | A `kapu.tsv` ISMETLES sorait megszámolva T 12, H 23, I 14. A növekmény a korábbi 11/18/11-hez +1/+5/+3 = 9, ami a 3 licencmondat és a 6 címkés sor. |
| tesztszámok: 47 / 25 / 8 | OK | – | `.venv/bin/python eszkozok/lapgen/tesztek/teszt_hibafajta.py` → 47 OK; `…/teszt_nyom.py` → 25 OK; `.venv/bin/python eszkozok/teszt_lapgen_leltar.py` → 8 OK. |
| a leltár `hibak` oszlopa egyezik a kapuval | OK | `naplok/F266_leltar.tsv:251,390,391` | A diff három sora: `s4.p3.bevezeto.gorog` ISMETLES:3, `s4.p2.olv.sor.gondolatjel` ISMETLES:3, `s4.p2.olv.sor.szokoz` ISMETLES:5. A `kapu.tsv`-ben ugyanezek a kulcsok 3 / 3 / 5 sorral állnak. A leltár többi sorát nem vetettem össze. |
| 3. tétel: a #1031 E26-ja | ELTÉRÉS | `F266_MONDATNYOM_BRIEF.md:13,24` (befogadó ág) | `gh pr checks 1031`: `e2_e37` fail, `ellenorzes` fail. `gh run view 47640110921 --json headSha,conclusion,jobs`: `headSha` = `3e7dbf92…`, `failure`. A napló három sora: „`HIBA` `F266_MONDATNYOM_BRIEF.md:13` -- a DT1064 szám a main-en még nem létezik. Az ágon helyőrző kell”, ugyanez a 24. sorra DT1065 és DT1067. A javítás a helyőrzőket végleges számra írta, és az E26 most ezeken bukik. |
| a jelentés 3. sora a javítótáblában | ELTÉRÉS (a fenti tétel része) | `naplok/F266_jelentes.md:190` | A sor a `3e7dbf92`-t javításként közli; a CI ugyanezen a commiton piros. |
| engedélylista: `nyom.py:_cella` | OK | `eszkozok/lapgen/nyom.py` | `git diff origin/main 4ecd21a6 -- eszkozok/lapgen/nyom.py`: tabot és sortörést cserél szóközre, a `_sor` hívja a nyomfájl sorához. A lapot nem írja. |
| engedélylista: `szoveg.py:_hivo` | OK | `eszkozok/lapgen/szoveg.py` | Ugyanígy `szoveg.py`-ra: a `.replace(os.sep, '/')` a hívó modul útján fut, a visszatérés `modul:függvény` azonosító. Hogy ez az azonosító csak a nyomba kerül, a hívási helyeken nem követtem végig. |
| engedélylista: `hibafajta.py:_nevelo_szam` | OK | `eszkozok/lapgen/hibafajta.py` | `re.sub(r'\D', '', …)` a kész lap számjegyeiből a várt névelőt veszi, találatlistát ad vissza. A lapot nem írja. |
| `KimenetiCsereTilalomTeszt` | OK | `eszkozok/ellenorzes/tesztek/test_szabalyok.py:2713-2718` | `.venv/bin/python eszkozok/ellenorzes/tesztek/test_szabalyok.py KimenetiCsereTilalomTeszt` → 4 teszt, OK. |
| Diéta 3.: `teszt_futtat.py --diff` | NEM ELLENŐRIZHETŐ | – | `python eszkozok/teszt_futtat.py --diff 34dea879` megállt: „ebben a Pythonban nincs Flask, és a WSL venv sem található”. A lassú tesztekről előtte azt írta, hogy a diff a lefedett fájljaikat nem érinti. A CI `tesztek_1` és `tesztek_2` jobja a fejen zöld. |
| A1 | OK | `naplok/F266_jelentes.md:182` | A javítókör-szakasz proveniencia-sorral áll (`scope=… \| forras=… \| ts=2026-12-06`). |
| A1: az E18-ról szóló mondat | NEM ELLENŐRIZHETŐ | `naplok/F266_jelentes.md:197` | A push előtti kapu a megengedett parancsok körén kívül esik; a „régi alapból (2346aaca) jön” állítást nem mértem. |
| A2 | ELTÉRÉS (a CI- és a #1031-tétel része) | `naplok/F266_jelentes.md:188,190` | Az 1. tételnél „a zöld CI zárja” áll, a 3.-nál a javítás kész; a friss lekérdezés szerint egyik sincs lezárva. |
| A3–A6 | OK (nem érintett) | – | `git diff --numstat 34dea879 4ecd21a6`: 7 fájl, kód, teszt, napló és leltár. Motívum-, tanulmány- vagy lexikonszöveg, nevesített tanító, Remez/Sod nincs benne. Az E12–E15 figyelmeztetéseit befejezett CI híján nem láttam. |
| lista 1.: kiszűrt vagy törölt sorok | OK | – | Találat nem esett ki: az ISMETLES +9 (3 licencmondat, 6 címkés sor), a többi hat fajta összege változatlan (172 + 9 = 181). |
| lista 2.: kulcstartomány | NEM ELLENŐRIZHETŐ | `eszkozok/lapgen/hibafajta.py:112` | A `SZOTARI_IDEZET_KODOK` három kódot sorol. Hogy van-e más szótári forráskód (például az LSJ-é vagy a rövid szótáraké), amelynek idézete így szövegnek számít, nem kérdeztem le. |
| lista 3.: a „nulla-diff” hatóköre | NEM ELLENŐRIZHETŐ | `naplok/F266_jelentes.md:3` | A „lap bájtra azonos (9/9 fájl)” állítás korábbi mérés; ebben a körben lapgenerálás nem futott. A tartomány `hibafajta.py`-változása csak mérőkódot érint, a lapot író modulhoz nem nyúl. |
| lista 4.: adattáblák sorszáma | OK | – | `git diff 34dea879 4ecd21a6 --numstat -- adat konkordancia` → 0 sor, egyetlen `.tsv` sem változott, Δ = 0. A `naplok/F266_leltar.tsv` 4+/4−, a `naplok/F266_leltar_hiany.tsv` 1+/1− (fejléc-időbélyeg és három `hibak` cella), sorszámuk változatlan. |
| lista 5.: a brief ⛔ pontja | OK | brief 3.5 | Egy ⛔ van: „Tartalmi kérdés (mi kerül a lapra, mi hiba) az integrátorhoz.” A javítókör a tételeket `mechanikus`-nak sorolta. A 3 szavas küszöb ennek a határán áll (lásd a G/D sort). |
| a munkafa a fejen áll | OK | – | `git diff 4ecd21a6 HEAD --stat` üres; a kapu és a tesztek a fej kódján futottak. |

Az eltérések súlyossági sorrendben:

1. **A #1035 fején (`4ecd21a6`) az `e2_e37` job megbukott** (futás `47640317422`, a lekérdezéskor még `in_progress`). A bukott szabály a futás végéig nem olvasható ki. Feltevés, nem mérés: a jelentés 5. sora ugyanazt a DT1064, DT1065, DT1067 számot idézi, amelyen a #1031 E26-ja bukik. A futás befejeztével ez a parancs megmondja: `gh run view 47640317422 --log-failed`.
2. **A #1031 a `3e7dbf92` fejen továbbra is piros**, E26 HIBA ×3 a brief 13. és 24. során. A 2. ellenőrzés 3. tétele így nincs javítva: a helyőrzők végleges számra írása az E26 másik ágát váltotta ki. A jelentés javítótáblája ezt késznek közli.

A 2. tétel (ISMETLES) és a brief határán túli engedélylista-bővítés a mérés szerint rendben van; a kapu- és tesztszámok egyeznek a jelentéssel.

A kapu kimenete: `/tmp/claude-1001/-home-biblialex-Bible-Study/3b9ed5ea-cbda-4e8e-b6c4-56921edcba4f/scratchpad/kapu.tsv`

## A 3. ellenőrzés után: zárás

*scope=a 3. ellenőrzés 2 tétele és a push előtti kapu | forras=`gh pr checks 1035`, `gh pr checks 1031`, `eszkozok/lapgen_gyors_proba.py --osszevet` (alapvonal: a main 0885c7f0 munkafájából), `eszkozok/push_elott.py` | ts=2026-12-06*

- A 3. ellenőrzés két tétele formai (CI), új kört nem nyit (`MUNKAMENET.md` „Menet-ellenőrzés” 2.): a #1035 bukott jobja a PR-cím `[ELLENŐRZŐ]` előtagjának hiánya volt (a PR az ellenőrző tesztjét is érinti) — a cím javítva, a CI zöld (9 sikeres, 1 kihagyott); a #1031 E26-ja az ág lemaradásából jött (a DT1064–DT1067 csak az újabb main-en állt) — a main befésülve (eef5dc8b), a CI zöld, a #1031 beolvadt. A javítókör-korlát (2/2) betelt, a 3. ellenőrzés után nincs nyitott ellenőri tétel.
- **A push előtti kapu lapgen-tesztsora 3 új bukást talált** (a gazda lelete, nem az ellenőré): a `teszt_szerkezet` GK-01 (a `hibafajta.py` maga olvasta a könyvtáblát, a `nyom.py` fájlt nyit), GK-02 (a kapu a `munkaszo`/`szoveg` privát neveit importálta) és GK-08a (a `_Sor.belso` metódusnév a tiltott burkolónév). Javítva (F266.19–23, a kódot a `vegrehajto-sonnet` írta): `legbelso` név; a hét segédnév nyilvános (puszta átnevezés); a könyvrövidítéseket a hívó adja a bemeneti rétegből (`b63_konyvek`); a `nyom.py` indokkal a fájlnyitási kivételek közé (a saját mellékfájlját írja és olvassa, forrásadatot nem). A modultérkép újragenerálva (E46).
- Mérés a javítás után: a három lap mindkét nézete és az olvasási napló **bájtra azonos a friss main-en generált alapvonallal (9/9)**; a gyors próba 111,7 mp; a kapuk változatlanul 29 / 109 / 43; a lapgen-tesztsor 1 561 mp, **nincs új bukás**; `teszt_szerkezet` 13, `teszt_hibafajta` 48, `teszt_nyom` 25, `teszt_munkaszo` 24, `teszt_szoveg` 20, `teszt_lapgen_leltar` 8, `test_szabalyok` E16/E46/KimenetiCsere zöld.
- Független ellenőrzés a GK-javításon nem futott (a kör-korlát betelt); mércéje a szerkezeti tesztek, a bájtazonosság és a push előtti kapu. A brief határán túl érintett fájlok (`bemenet/kereszthiv.py` egy importsor, `tesztek/teszt_szerkezet.py` egy kivételsor, `ellenorzes/tesztek/test_szabalyok.py` három engedélysor) a brief `ir` listájára kerültek.
- A brief fejléce: `allapot: fut`, `kovetkezo: Te: [elteres_kor 2/2] merge az integrátortól …`.


## Kérdés az integrátornak (tartalmi, a brief ⛔ pontja: mi hiba)

A kapuk határát három helyen a gazda húzta meg technikai döntéssel; mivel ez azt dönti el, mi számít hibának a lapon, jóváhagyást kér:
1. A „minden”, „csak” és hasonló állítás számos paraméter nélkül az adatszakaszokban találat (a szám nem igazolja), a Jelmagyarázat és a Kolofon módszertani szövegében nem.
2. Az ismétlés-kapu a szótári idézetet (B14 Thayer, B17 BDB, B18 BDB magyar; legalább 3 szó) nem méri; minden más idézet (pl. a licencnév) szövegnek számít, így a háromszor ismétlődő licencmondat és a kézi címkés sorok találatok.
3. A pontra végződő sorszám („1. szócikk a 2 közül”) nem elemszám, a számegyeztetés nem méri.
