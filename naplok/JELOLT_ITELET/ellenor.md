ELTÉRÉS: 3 tétel

Brief: 241 KI22.3 (Workflow-futás, F241 D54). Tartomány: a munkafa `46148146e08f9601f7126f399eb93a497e7171b4` alaphoz képest (HEAD ugyanez, nincs commit). Munkafa: `D:/Claude/Bible-Study/f241-ki22-3-sece-itelet`.

**Eredmény.** Az 56 sorból 43-ban mondott mindkét kéz `hiba`-t ugyanarra a héber lemmára. Ebből 40 megállt a saját lekérdezésen, 3 nem mehet tovább: `G2478 עָצָב`, `G3860 עָנָה`, `G4169 מָן`. A maradék 13 sor eltérő vagy nyitott, nem döntöttem el.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért: `opus`; tényleges: `claude-opus-5-6` |
| 0. modell, olvasó b | OK | `wf/olvaso_b.md` utolsó sor | `claude-sonnet-5-6`-ot ír magáról; az első kéz betűcsere-sorai `claude-sonnet-5-5`, a két homonim-sor külső `gpt-codex` |
| 0. modell, olvasó a | NEM ELLENŐRIZHETŐ | `wf/olvaso_a.md` | sem modellnév, sem proveniencia-sor nincs benne; a `modell` mezőt a futás naplójából kell venni, nem másolással |
| (1) követett fájl nem változott | OK | – | `git status --porcelain`: 0 sor; `git diff --stat 46148146e`: üres; HEAD = alap |
| (1) vak második olvasat | NEM ELLENŐRIZHETŐ | `wf/bemenet_a.tsv`, `bemenet_b.tsv` | a bemenet csak `kulcs` és `fajta` oszlop; hogy az olvasók nem nyitották-e meg a `probe/elso.tsv`-t, a jelentésekből nem látszik |
| (2) tanú-token létezik, 43 sor | OK | `konkordancia/Macula_heber_*.tsv` | `macula.py --repo . --token <G> <H>` minden párra, a maradék tokenek `xml_id` szerint; mind megvan. Üres `gorog_strong`: G3182 (ISA 34:5, JER 31:14), G3700-as címke: G3708 (ISA 40:5); az LXX_OS `strong` mezője ezeknél G3182, ill. G3708, a pár tehát jó |
| (2) `G2478 עָצָב` → עָצַם | **ELTÉRÉS** | `konkordancia/Macula_heber_Daniel.tsv` o270060210051 | A javaslat rossz szóra mutat. A SECE_H H6091 görög listája: θεός, ἰσχυρός, κλαυθμός, μέγας. Mind a négy a Dán 6:21-ben áll, az arám עֲצִיב (H6088, SECE-alak עֲצַב) versében: Theodotion `φωνῇ ἰσχυρᾷ`, OG `φωνῇ μεγάλῃ μετὰ κλαυθμοῦ`. A H6088 szócikkben nincs görög lista. A SECE-alak forrása így nagy valószínűséggel H6088, nem a Dán 11:23 עָצַם igéje (H6105, saját görög listával) |
| (2) `G4169 מָן` → מִי | **ELTÉRÉS** | `konkordancia/Macula_heber_Daniel.tsv` o270030150352 | A SECE-alak védhető. Dán 3:15: arám `וּמַן הוּא אֱלָהּ` = OG `καὶ ποῖος θεὸς` (LXX_OS G4169). A מָן a SECE_H-ban H4479 („who?”) címszava is. A Macula a מַן-t a καὶ-hoz, a ποῖος-t a הוּא-hoz köti, ezért nem adott találatot; olvasó_b csak a manna-jelentést (H4478) nézte |
| (2) `G3860 עָנָה` → אָנָה | **ELTÉRÉS** | `konkordancia/Macula_heber_Ezsaias.tsv` o230250050111 | A tanú (2Móz 21:13 אִנָּה = παρέδωκεν) valós, de a SECE-alak LXX-olvasatként védhető: Ézs 25:5 `עָרִיצִים יַעֲנֶה` (עָנָה, H6031) ~ `ἀνθρώπων ἀσεβῶν, οἷς ἡμᾶς παρέδωκας`. A Macula itt a תַּכְנִיעַ-hoz köti az igét, tehát a pár nem bizonyított, de nem is zárható ki. Egyik kéz sem említi; olvasó_b csak a H6030 helyeit sorolta |
| (2) a többi 40 közös hiba | OK | l. a lista a táblázat után | Vers-metszet a SECE-alak héber Strongja (Macula) és a görög Strong (LXX_OS) között: ahol van közös vers, ott a görög szó más héber szót fordít (pl. 1Móz 3:22 ἐκτείνῃ = יִשְׁלַח; Mik 5:7 διέλθῃ = עָבַר; Józs 18:17 B καταβήσεται = וְיָרַד) |
| (2) független megerősítés | OK | `konkordancia/SECE_H_teljes.tsv` | A javasolt szó SECE_H-szócikkéből hiányzik a görög lista, a hasonló hangzásúéban pedig ott vannak a megfelelői. Például H7369 רָחֵק: ἐπιφέρω (1Móz 1:2), ἐπιποθέω, σαλεύω = רָחַף; H1362 גָּבָהּ: ἀφορίζω, ἵστημι, ὁρίζω = גָּבַל; H2974 יָאַל: ὄφελος, ὠφελέω = יָעַל; H3318 יָצָא: στρώννυμι = יָצַע |
| eltérő sorok (6) | nem döntöttem el | – | `G2064 עָוָה`, `G2597 רָדַף`, `G2729 אָזַר`, `G2799 בָרַךְ`, `G1386 רְמִיָּה` (b: nem_hiba); `G1404 תַּנִּין` (első kéz H8577N, b: H8577M) |
| nyitott sorok (7) | nem döntöttem el | – | `G0444 אֵיד`, `G1994 חָשַׁב`, `G2064 יָאַשׁ`, `G2347 מְגוּרָה`, `G2597 נָדַד`, `G2992 זֵר`, `G3936 שָׁקַל` |
| részjelentések számai | OK | `wf/olvaso_a.md`, `wf/olvaso_b.md` | a: 25 + 0 + 3 = 28; b: 19 + 5 + 4 = 28 |
| `teszt_adatmero.py --itelet` | NEM ELLENŐRIZHETŐ | – | `naplok/JELOLT_ITELET/` még nincs; a gazda futtatja az összeállítás után |
| A1–A6, G/D pontok | nem alkalmazható | – | nincs diff; a task-briefben nincs G/D pont; tartalmi réteg nem változott |
| code-review, CI | nem alkalmazható | – | nincs kódos diff és nincs commitolt head |
| Kötelező 1. kiszűrt/törölt sor | OK | – | 0 törölt sor; 56 kulcs be (28 + 28), 56 ítélet ki |
| Kötelező 2. lefedettség | OK | – | mind az 56 kulcs szerepel az első kéz táblájában és pontosan egy olvasónál |
| Kötelező 3. nulla-diff hatóköre | OK | – | a munkafa követett és követetlen fájljaira igaz; a scratchpadra nem vonatkozik |
| Kötelező 4. adattáblák Δ | OK | `adat/`, `konkordancia/` | minden táblában Δ = 0 |
| Kötelező 5. ⛔ pontok | OK | – | a futás alatt követett fájl nem változott |

**Nem mehetnek tovább (súlyosság szerint):**
1. `G2478 עָצָב`: a javaslat hibás adatot írna be; a valószínű helyes szó עֲצַב / עֲצִיב (H6088, Dán 6:21).
2. `G4169 מָן`: a mai alak jó, Dán 3:15 (OG) igazolja.
3. `G3860 עָנָה`: Ézs 25:5 miatt a mai alak nem zárható ki.

**Igazolt közös hibák (40):** G0101 מוּת, G0114 אָמַר, G0308 אָרַג, G0654 שָׁוָה, G0683 גָּאַל, G0683 נָתַשׁ, G0700 עָנָה, G0746 עַז, G0863 נָתַשׁ, G0868 גָּאַל, G0948 גָּאַל, G1157 רֹאשׁ, G1330 עוּר, G1330 רָמַס, G1459 נָתַשׁ, G1529 זִיו, G1578 מוּת, G1614 חָיָה, G1614 נָתַשׁ, G1632 נָתַשׁ, G1765 סוּר, G1806 עָבַד, G1863 חָתַם, G1911 נָתַשׁ, G1943 שָׂכָר, G2073 עָטָה, G2400 עָטָה, G2476 גָּבָהּ, G2513 שַׁחַת, G2597 יָצָא, G2902 אָנַק, G3182 רָבָה, G3306 עָרַךְ, G3568 עָטָה, G3708 נָלָה, G4088 מָרָא, G4160 יָאַל, G4360 גָּאַל, G4531 רָחֵק, G4863 עָצָר.

**Gyengébb alap a 40-en belül:** G0654, G1330 עוּר és G1614 חָיָה: a görög szabad fordítás vagy eltérő olvasat. A SECE-alaknak viszont egyiknél sincs saját helye.

**Módszer és korlát.** A `macula.py` mellett csak olvasó `awk`/`grep`/`join` szűrést is futtattam a `konkordancia/` tábláin; ez a szokásos parancskörömön túlmegy, fájlt nem írt. A vers-metszet a Károli-kulcson fut. A Károli-kulcs nélküli LXX-verseket fejezet:vers egyezéssel néztem meg, új párt nem adtak; ez a pótlás a számozásban eltolódott versekre nem teljes. A Dán 6:21, a Dán 3:15 és az Ézs 25:5 magyarázata értelmezés (`manual`), a szövegek lekérdezésből valók.

scope=konkordancia/{Macula_heber_*,LXX_OS,SECE_G_teljes,SECE_H_teljes,TBESH} | forras=f241-ki22-3-sece-itelet munkafa, 46148146e | ts=2026-12-22 | modell=claude-opus-5-6
