# KI16.7 — írás nélküli előkészítés (D83): átadó

**Javítva, 2026-12-26 (D115, az egyetlen javítókör):** a beírás menete és a várt számok: `FOPROBA_BEIRAS.md`. A szótári cserelista: `csere/ki16_7.tsv` (készítő: `csere_keszit.py`). A #1355 sorai a teljes régi sor szerint íródnak (`beir_1355.py`); a szerkesztő M2-döntése után mind beírható (DT-F241kelod–keloh).

**Mért lelet:** a Károli-háló 94 régi sorából 143 új sor lesz (89 a régi kulcson marad, 54 új kulcsú), 5 régi sor megszűnik. 138 sor új szövege kész, 1 sor szövege változatlan (Ján 7:49), 4 ALVIL-sor (8 vers) nyitva. Az ellenőrző: 0 hiba, 3 jelzés; a 28 bukó próba mind bukik. Az `adat/` nem változott.

scope=a Károli-háló 94 összesítő sora (HAMART-001, TEREMT-001, ALVIL-001) | forras=naplok/INDOK_ITELET/karoli_sorlista.jsonl, adat/jeloltek.tsv (gyűjtőág, 43711bf17), TAHOT/TAGNT_kivonat, Karoli_1908 | ts=2026-12-24

| | HAMART-001 | TEREMT-001 | ALVIL-001 | összesen |
|---|---|---|---|---|
| régi sor | 62 | 27 | 5 | 94 |
| új sor | 77 | 35 | 31 | 143 |
| vers (mind egyszer) | 237 | 95 | 291 | 623 |

Versek: 384 biztos, 230 bizonytalan, 1 változatlan, 8 nyitott. A régi sorok 646 verselőfordulásából 23 ismétlés esett ki; vers nem veszett el.

Döntések: D77, D102 és `dontesek/uj/f241-ki16-7-elokeszites.md` (DT-F241keloa, kelob, keloc). A D102 2026-12-24-én még nem volt a gyűjtőágon, csak a kapitány iránynaplójában.

## Amit a beírónak egy commitban kell megtennie
Bármelyik kimarad, a lap hibás címkét kap, vagy a lapgenerálás megáll.

| # | Tábla | Mit | Kész lista |
|---|---|---|---|
| 1 | `adat/jeloltek.tsv` | 89 sor cseréje, 54 új sor, 5 sor törlése (767, 778, 783, 800, 953) | `csere.tsv` |
| 2 | `adat/elutasitasi_okok.tsv` | a 119-es (HAMART-001) és a 99-es (TEREMT-001) minta; nélkülük 10 sor hamis címkét kap | `okok_csere.tsv` |
| 3 | `adat/olvasoi_indoklasok.tsv` | 74 árva sor törlése; nélküle a B76-kapu megáll | `arva_olvasoi_indoklasok.tsv` |
| 4 | a három blokklista (`naplok/F123_teljesseg_HAMART-001_blokkok.tsv`, `…ALVIL-001_blokkok.tsv`, `naplok/F239_U1_TEREMT-001_teljesseg_blokkok.tsv`) | 504 kulcscsere, 23 sor törlése | `blokk_csere.tsv` |

- **Sorrend:** előbb `python naplok/KI16_7_ELOKESZITES/ellenoriz.py` a gyűjtőág akkori fején. A régi sorok sha1-ét méri; ha hibát ad, a `keszit.py` futtatandó újra. A sorszámok maiak: egy menetben, egyszerre kell alkalmazni, törlésnél hátulról előre.
- **Az új sor mezői:** `igehely` = `uj_igehely`, `forras_kereses` = `uj_forras_kereses`, `indoklas` = `uj_indoklas`, `karoli_szo` = `uj_karoli_szo`; a többi mező a régi sorból. A `dontes_ref` végére a D77, a D102 és a megfelelő helyőrzős döntés jele kerül.
- **Beírás után az `ellenoriz.py` szükségszerűen hibát ad** (a régi szöveg már nincs ott); a beírást a tábla és a lista egyezésével kell mérni.
- **Amit még nézni kell:** a `naplok/INDOK_ITELET/karoli_halo.py`, a `teszt_ellenoriz_36.py`, a `teszt_ellenoriz_37_38.py` és a `teszt_szerkezet.py` a blokklistákat olvassa; a hatást nem mértem.
- **Az ALVIL-001 két egyverses nyitott sora** (Ján 11:31, Mk 7:26) a mai, többes számú szöveggel megállítaná az ALVIL-lap generálását (F283-kapu). Ha az ALVIL most nem készül, az öt ALVIL-sor (730–734) beírása a blokklistájával együtt kihagyható.
- A lap „Más szó áll a versben, nem a motívum lexémája:” kezdete a címkéből jön, nem ezekből a sorokból; a kérdéscsomag szerint az új mondat ezt is kiváltja. Ez generátor- vagy sablonkérdés, itt nincs megoldva.

## Nyitva, név szerint
- ALVIL-001 Ez 26:20, Ez 31:14, Ez 32:23, Ez 32:24 (731. sor), Ján 11:31 (732.), Bír 21:2, 2Kir 20:3 (733.): egy versben két-három lexéma; a minta egyet nevez meg.
- ALVIL-001 Mk 7:26 (734. sor): „síro-fenicziai”, téves találat.

A nyolc vers a mai szöveget tartja; csak az előtag versszáma igazodik a szűkebb sorhoz.

## A készítő döntései
- **Több sorban álló versek (21):** a megtartó sor és az oka a `keszit.py` `MARAD` táblájában. Az Ézs 34:13 a סִיר (szír) meglévő sorába (766.) kerül.
- **A megnevezett motívumszavak** a D77 szerint, a `motivumok.tsv` kritériumából: átok: אָרַר, ἐπικατάρατος, κατάρα; romlás: שָׁחַת, φθείρω, φθορά; erőszak: חָמָס; tövis: קוֹץ; TEREMT: תְּהוֹם, ἄβυσσος; ALVIL: שְׁאוֹל, ᾍδης. Egynyelvű csoportnál csak a versek nyelvének szavai. Az átok, a tövis és az ALVIL szavai a kérdéscsomagban nem szerepeltek név szerint. A Mt 11:12 a h) pont mintájára a חָמָס szót kapta.
- **A magyar szó:** átoknál, erőszaknál, tövisnél a csoport neve (a b), e), h) pont szerint), másutt a versben álló szó alapalakja.
- **Jób 41:31:** a „mély” szót a מְצוֹלָה fordításaként én olvastam (a párosítás is ezt adja); ezért a sora a Mik 7:19, Neh 9:11, Zsolt 68:23 és Zsolt 107:24 csoportja lett, a Jón 2:4 és a Zak 10:11 külön, bizonytalan sor.
- Dán 2:22: „arámi” a „héber” helyett. A H6009 a mai sor עָמַק (ámak) alakját tartja; a TAHOT szótöve עָמֹק.
- **A „biztos” gépi egyezés** (a párosítás modell-kimenet); kézi olvasás a Zsolt 10:7, az Ézs 24:4 és a Jób 41:31.

## A #1355 átvitele (`pr1355_atvitel.tsv`, 20 sor; a ⇥ a tabulátor)
Minden régi sor bájtra egyezik a gyűjtőágéval, ütközés nincs. A három kért tábla: `jeloltek.tsv` 3 csere (1Kir 14:15–16, 2Kir 17:22–23, 1Móz 41:52), `elutasitasi_okok.tsv` 2 csere + 1 új sor, `lapgen_sablonok.tsv` 7 csere. Két függő tábla a DT-F241ksb szerint: `olvasoi_nevtabla.tsv` 3 csere + 1 új, `nyilt_kodkonyv.tsv` 2 csere + 1 új. Átviendő még: `dontesek/uj/f241-ki16-7-adat.md` (a ksb, ksd, ksg, ksj tétel), és a `teszt_f280_g1.py` 278. sorának várt szövege. A BDB- és Thayer-tételek nincsenek benne. A #1349 (próza) nem volt a feladat tárgya, és szintén nincs a gyűjtőágon.

Fájlok: `keszit.py` (a listák), `ellenoriz.py` (`--proba`: bukó próba). Lapgenerálás és teljes kapu nem futott.
