# F241-D20 — forrás- és adatmaradék (2026-12-12)

KAROLI-SZOTARI-ALAK: 6 → 0 (`python eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK`); SECE-HEBER-BETUCSERE: a 796-ból 31 javítósor-tervezet tiszta Macula-bizonyítékkal, 3 lexikai jelölt, 53 helyesírási változat kizárva, 279 nem eldönthető; TEREMT-002: 3 megállás adatként javítva; ALVIL-001: 4 sor `külön sor` jelet kapott (DT-F241fm). A két lap újramérése nem futott.

Modell: claude-opus-5-5 (főszál); alágensek: Sonnet. Állapot: részleges, az integrátor átszervezése (2026-12-12) miatt a lépéshatáron megállva.

## 1. SECE-HEBER-BETUCSERE (796)

- Az integrátor mérése (minta, Wilson-intervallum): kb. 173 hiba; S1 (412) és S3 (18) 0 hiba; S2 (366) kb. 47% hiba. Gyökérok: `konkordancia/SECE_G_teljes.tsv` forrásadat-hibája, szabállyal nem javítható.
- Az S2-ből gépi elvvel (א/ע pár, a SECE-alak a listában, egyetlen Macula-jelölt, Macula n≥2): 31 sor → `naplok/F241_D20_sece_javitas_tervezet_2026-12-12.tsv` (oszlopok: `gorog_strong, hibas_alak, javitott_alak, ok, bizonyitek`; a bizonyíték lekérdezés-proveniencia a `konkordancia/Macula_heber_*.tsv`-ből).
- 3 sor (G0999, G2664, G4907) csak az integrátori mintaítélettel: `naplok/F241_D20_sece_javitas_lexikai_jeloltek_2026-12-12.tsv`, külön, döntésre.
- Kizárva 53 helyesírási változat (י/ו, ת/ה); nem eldönthető 279 (48 א/ע n=1, 2 többjelöltes, 229 gépi bizonyíték nélkül).
- Ütközés a `_SECE_JAVITAS`-szal (`eszkozok/lapgen/bemenet/szotari.py:275`, egy kulcs: G2671): nincs.
- Specifikáció a generátor-gazdának (`adat/sece_javitas.tsv`-be költöztetés): a `szotari.py` a `gorog_strong|hibas_alak → javitott_alak` leképezést a táblából töltse, ugyanazzal az NFC-normalizálással és strip-pel, mint a `szotari.py:300` körül, a szócikk-szétbontás után cserélve; a számláló (`eszkozok/folt_szamlalo.py:254`) ugyanezt a táblát olvassa, különben a sorok nem csökkentik a 796-ot; E49: soronként `javitosor_ok.tsv`-sor (`kulcs` = `G0685|עָלָה`), a `hibaokok.tsv` SECE-sorának `allapot`-ja nem lehet `egyedi`.

## 2. KAROLI-SZOTARI-ALAK (6 → 0)

- Okok: 5 tulajdonnév (`baálnak`, `refaimnak`, `seolban`, `seolnak`, `sálemben`) a `to()` névága csak nagybetűs alakra futott; 1 (`torkában`) a `TOVALTO`-ból hiányzó `tork→torok`.
- Javítás szabályként (`eszkozok/szoto/hibrid.py`): `TOVALTO` + `'tork': 'torok'`; kisbetűs névág négy feltétellel (a nagybetűs iker mondatbelsőben gyakoribb; a tő kisbetűvel nem áll; a tő nagybetűvel legalább olyan gyakori; a köznévi ág nem változtatott).
- Teljes-adat hatás: a kiadott táblában 11 alak változott, mind szándékolt (köztük `sátánnak→Sátán`), 0 nem szándékolt. A `adat/szoto/karoli_szotari_alak.tsv` újragenerálva (`eszkozok/szoto/szotari_alak_epit.py`, 66 824 sor, ±12 sor a fejléc-hash-sel).
- Teszt: `eszkozok/szoto/teszt_hibrid_szotari_alak.py` (6 teszt, zöld; a HEAD-kódon 3 bukik). CI-be nincs bekötve.
- Észrevett, nem javított: `Lévita→Lévit` (nagybetűs), `torokkal` (`-kkal` hasonulás); a `javitosor_ok.tsv` `ragadománynyal` kivétele szabállyal kiváltható volna.

## 3. TEREMT-002 (három megállás)

1. `adat/res_forras.tsv` 76. sor (`tanitoi`) törölve: a `bemenet/motivum.py:221` minden `tanitoi` sort kézi forráshoz köt; lapgen-megjelenítője nincs, és a SEMA szerint a rés sor nélkül nem renderel (a TEREMT-001, HAMART-001, ISTENTISZT-001-nek sincs ilyen sora).
2. `motivumok/TEREMT-002.md`: a `【NAPLO: F12.6 …】` blokk a `RÉS-VÉGE: kivonat` után (`szamitas/eleje.py:53`); a próza bájtra azonos.
3. `adat/jeloltek.tsv` 280–298: a 19 csupasz `scan H8414` forrásmező mellé a tényleges `python eszkozok/lekerdez.py scan H8414` futás proveniencia-sora; a 19 találat halmaza gépileg egyezik a 19 sor igehelyeivel. (A 66 TEREMT-002-sorból 19-ben áll `scan H8414`; a többi más forrásra hivatkozik.)

## 4. ALVIL-001

A szerkesztői döntés (DT-F241fm) szerint a 705, 716, 723, 729. sor `forras_kereses` mezőjébe `; külön sor` került; minden más mező és sor változatlan.

## 4b. SECE homonima-utómunka (tervezet; az `adat/`-ba nem került)

- A 68 gyanús pár: 49 bizonyított alsor-választás (ebből 15 H2896B: a 562 Macula H2896-tokenből 0 „pleasant”, az alapértelmezett H2896A egyiket sem tanúsítja), 10 nem homonima-keveredés, 9 nem eldönthető (G2374, G1386: a tokenek és a SECE-definíció ütköznek, szerkesztői szabálykérdés). A 68-on kívüli 9 párból 3 bizonyított. Ítéleti szabály: bizonyított, ha a Macula-tokenek egységesen egy alsort mutatnak, és a SECE-G-definíció nem cáfolja; KJV csak másodtanú. → `naplok/F241_D20_sece_homonim_parok_itelet_2026-12-12.tsv`.
- G1941–H7760: „put” = H7760H („helyezni: adni”), 3 Macula-token a „put his name there” képletben (`konkordancia/Macula_heber_Deuteronomium.tsv#DEU 12:21!9`, `#DEU 14:24!17`, `konkordancia/Macula_heber_Kronikak_2.tsv#2CH 6:20!13`; a `gorog_strong` mező üres, ezért tűnt token nélkülinek); gyenge bizonyíték, döntésre. H7761 (arámi): nem eldönthető.
- B81-tervezet: 53 sor az `adat/sece_homonim_alsor.tsv` oszloprendjével, proveniencia az `indok` végén, a meglévő 5 sorral ütközés nélkül → `naplok/F241_D20_sece_homonim_b81_javasolt_2026-12-12.tsv`. Független ellenőrzés még nem futott rajta, ezért nem emeltük be.
- „Vagy”-sorok vakfoltja: a négy lap 10 „vagy”-sorából 8-ban 18 jelölt. Ok: a vizsgálat (G,H)-pár szinten dolgozik, a generátor a SECE szóalak-listájából minden homográf Strongot kiír (`eszkozok/lapgen/szamitas/szotari_sece.py:150-175`), a B81 csak pontos (G,H) kulcsra talál (`bemenet/szotari.py:329-348`). B81-sor nem segít; jelölt-szintű tanú kell (18-ból 10-nek van) → `naplok/F241_D20_sece_homonim_vagy_jeloltek_2026-12-12.tsv`. A tanú nélküli jelölt elhagyása szabálymódosítás, szerkesztői döntés.
- Észrevétel: a H2896 B15 `fo=igen` alapértelmezettje B15-szintű kérdés, nem párszintű.

## 5. Árva munka (csak olvasva; ajánlás, végrehajtás nélkül)

- (a) A fő munkafa `eszkozok/thayer_jelolt/teszt_bont.py` +9 sora (`test_g5356_schott_ad_loc_utan_uj_pont`; `git log --all -S` üres) változatlanul átvéve, az ágon zöld (7f4f8a8fb). A fő munkafa példánya érintetlen; sorsáról a szerkesztő dönt (az ág beolvasztása után eldobható). A teljes `teszt_bont.py`-ban a `Javitas.test_forras_javit_ellenoriz` bukik (`ELTÉR: adat/thayer_forras_javitas.tsv`); ez az ág diffjától független (66baab292..HEAD a Thayer-adatot és -kódot nem érinti), a Thayer–BDB-session területe.
- (b) `E:/Claude/Bible-Study/thayer-a10-075149`: a commitolatlan `forditas/thayer_api/adag710/` (8 fájl) a lemondott, duplikált `adag710`-indítás (main `THAYER_ELES_naplo.md` 160–162); a main-en a valódi futás 24 fájlja áll, a közös fájlok hash szerint azonosak, `begyujtve_*` nincs. A staged `naplok/THAYER_ELES_bukottak_kezi.md` a 19 kétszer bukott Strong kézi listája, sehol nincs meg, de a `THAYER_ELES_dontesek.md` D2 szerint a munka kész (23/23). Ajánlás: mindkettő eldobható; ha a történeti nyom kell, `git mv` az `archivum/` alá ARCHÍV fejléccel.
- (c) `kwt`, `mwt`: nem találhatók (`git worktree list`, `.git/worktrees`, Temp, `git fsck --unreachable` üres). Ajánlás: útvonal vagy merge-hash nélkül nincs mit megtartani.
- (d) `betu-szin-valaszto-a1599e`: 6 commit (`git cherry main`: mind `+`), PR nincs, távoli tárolóban sincs; az F268 S12 szerint nem merge-eljük, a hasznosat átültetjük. Ajánlás: megtartani (egyetlen példány, rögzített session), a szerkesztő szavára pusholni vagy archív taggel menteni. `competent-murdock-2598f0` (ág `nervous-kare-local`, a main őse): 27 generált fájl elavult újragenerálása. Ajánlás: eldobható a szerkesztő jóváhagyásával. `f275-sablon-osztalykapu-c7f27a`: mindkét commit patch-egyenértékű a main-nel (`git cherry`: `-`), a PR #1081 beolvasztva, a main-en újabb változat áll. Ajánlás: eldobható a szerkesztő jóváhagyásával.

## Nyitott

- A két lap újramérése (helyi gépsor) nem futott.
- SECE homonima: a 53 B81-tervezetsor független ellenőrzése és beemelése; a G1941–H7760H, a G2374/G1386 és a „vagy”-jelöltek szabálya szerkesztői kérdés.
- Független ellenőrzés nem futott.
