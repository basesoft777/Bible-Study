# KI16.7 — írás nélküli előkészítés (D83): átadó

**Mért lelet:** a Károli-háló 94 régi sorából 143 új sor lesz (89 a régi kulcson marad, 54 új kulcsú), 5 régi sor megszűnik. 137 sor szövege kész, 6 sor (11 vers) nyitva. Az `adat/` nem változott. Az ellenőrző: 0 hiba, 11 jelzés; a 12 bukó próba mind bukik.

scope=a Károli-háló 94 összesítő sora (HAMART-001, TEREMT-001, ALVIL-001) | forras=naplok/INDOK_ITELET/karoli_sorlista.jsonl, adat/jeloltek.tsv (gyűjtőág, 43711bf17), TAHOT/TAGNT_kivonat, Karoli_1908 | ts=2026-12-24

| | HAMART-001 | TEREMT-001 | ALVIL-001 | összesen |
|---|---|---|---|---|
| régi sor | 62 | 27 | 5 | 94 |
| új sor | 77 | 35 | 31 | 143 |
| vers (mind egyszer) | 237 | 95 | 291 | 623 |

Versek: 381 biztos, 231 bizonytalan, 11 nyitott. A régi sorok 646 verselőfordulásából 23 ismétlés esett ki; vers nem veszett el.

## Fájlok
- `csere.tsv`: a cserelista. `sorsa`: `megmarad` / `uj` / `megszunik`. A `nyitott` mező, ha nem üres, a beírás előtt szót kér.
- `pr1355_atvitel.tsv`: a #1355 átviendő 20 sora (17 csere, 3 új sor). A ⇥ a tabulátor.
- `arva_olvasoi_indoklasok.tsv`: 73 sor az `adat/olvasoi_indoklasok.tsv`-ben, amely a csere után árva.
- `keszit.py`, `ellenoriz.py` (`--proba`: bukó próba).

## Nyitott helyek, név szerint
**A. Egyik jóváhagyott minta sem illik rá (11 vers; `uj_indoklas` üres):**
- HAMART-001 Ján 7:49 (774. sor): a Textus Receptusban a motívum szava, az ἐπικατάρατος áll; a tagadó minta hamis volna. A mai egyedi mondat maradhat.
- HAMART-001 Ján 19:5, Mk 15:17 (776. sor): a „tövis” alatt a motívumnak nincs keresett görög szava.
- ALVIL-001 Ez 26:20, Ez 31:14, Ez 32:23, Ez 32:24 (731. sor), Ján 11:31 (732.), Bír 21:2, 2Kir 20:3 (733.): egy versben két-három lexéma; a minta egyet nevez meg.
- ALVIL-001 Mk 7:26 (734. sor): „síro-fenicziai”, téves találat.

**B. A minta illik rá, de olyan mondat esik ki, amelyet a kérdéscsomag nem tett fel:**
- HAMART-001 Mt 7:16 (783. sor): a vers a 775. sorban marad a jóváhagyott megjegyzéssel, ezért a saját sora megszűnne; azt a szerkesztő 2026-12-07-i „igen”-je állította be (DT1114, DT1118).
- TEREMT-001 Ézs 44:27 (959. sor): a „Septuaginta többlete” mondat; az elutasítási ok címkéje is megváltozna.
- TEREMT-001 Jób 41:31 (949. sor): a görög fordítás ἄβυσσος szaváról szóló mondat.

**C. Eltérés a jóváhagyott szövegtől:** a g) pont (TEREMT-001 Ez 26:20, 5 vers) „»mélység«, illetve »mély«” alakjából a »mély« kimaradt, mert az öt vers egyikében sem áll (Ez 26:20, 31:14, 31:16, 32:18, 32:24: mind „mélység”).

## Amit a beírónak tudnia kell
1. **Az elutasítási ok címkéje elromlana 9 HAMART-sorban** (745, 761, 770, 771, 777, 784, 786, 787, 802): az új mondatban álló „chámász” az `elutasitasi_okok.tsv` 119-es mintájára illik, amely megelőzi az összesítő sorokét (121). Hamis címke lenne: „az erőszak szava más használatban…”. A mintát a beírással egy commitban kell szűkíteni.
2. **A 73 árva olvasói indoklás** a lapgenerálást megállítja (B76-kapu); a beírással együtt törlendő. A lapon ma ezek a szövegek állnak.
3. **A blokklistákat bontani kell** (`naplok/F123_teljesseg_HAMART-001_blokkok.tsv`, `…_ALVIL-001_blokkok.tsv`, `naplok/F239_U1_TEREMT-001_teljesseg_blokkok.tsv`): az `uj_forras_kereses` új blokk-kulcsai (`<régi>/<Strong>`, `<régi>/bizonytalan`, `<régi>/nyitva`) és versszámai a `versek` mező szerint értendők. Bontás nélkül a taglista nem igazolható.
4. A `regi_sor` a mai sorszám; a beírás kulcsra menjen, ne sorszámra. Előtte `ellenoriz.py`: a régi szövegek sha1-ét a mai táblához méri.
5. A lap „Más szó áll a versben, nem a motívum lexémája:” kezdete nem ezekből a sorokból jön, hanem a címkéből; a kérdéscsomag szerint az új mondat ezt is kiváltja, ez generátor- vagy sablonkérdés.

## A készítő döntései
- **Több sorban álló versek (21):** a megtartó sor és az oka a `keszit.py` `MARAD` táblájában. Az Ézs 34:13 a סִיר (szír) meglévő sorába (766.) kerül, nem új sorba. Megszűnő sorok: 767, 778, 783, 800, 953.
- **A megnevezett motívumszavak** a D77 szerint, a `motivumok.tsv` kritériumából: átok: אָרַר, ἐπικατάρατος, κατάρα; romlás: שָׁחַת, φθείρω, φθορά; erőszak: חָמָס; tövis: קוֹץ; TEREMT: תְּהוֹם, ἄβυσσος; ALVIL: שְׁאוֹל, ᾍδης. Egynyelvű csoportnál csak a versek nyelvének szavai. Az átok, a tövis és az ALVIL szavai a kérdéscsomagban nem szerepeltek név szerint. A Mt 11:12 a h) pont mintájára a חָמָס szót kapta.
- **A magyar szó:** átoknál, erőszaknál, tövisnél a csoport neve (a b), e), h) pont szerint), másutt a versben álló szó alapalakja.
- Dán 2:22: „arámi” a „héber” helyett. A H6009 a mai sor עָמַק (ámak) alakját tartja; a TAHOT szótöve עָמֹק.
- **A „biztos” gépi egyezés** (a párosítás modell-kimenet); kézi olvasás a Zsolt 10:7 és az Ézs 24:4.

## A #1355 átvitele
Minden régi sor bájtra egyezik a gyűjtőágéval, ütközés nincs. A három kért tábla: `jeloltek.tsv` 3 csere (1Kir 14:15–16, 2Kir 17:22–23, 1Móz 41:52), `elutasitasi_okok.tsv` 2 csere + 1 új sor, `lapgen_sablonok.tsv` 7 csere. Két függő tábla a DT-F241ksb szerint: `olvasoi_nevtabla.tsv` 3 csere + 1 új, `nyilt_kodkonyv.tsv` 2 csere + 1 új. Átviendő még: `dontesek/uj/f241-ki16-7-adat.md` (a ksb, ksd, ksg, ksj tétel), és a `teszt_f280_g1.py` 278. sorának várt szövege. A BDB- és Thayer-tételek nincsenek benne. A #1349 (próza) nem volt a feladat tárgya, és szintén nincs a gyűjtőágon.

Lapgenerálás és teljes kapu nem futott.
