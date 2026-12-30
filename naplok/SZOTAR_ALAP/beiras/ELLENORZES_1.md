ELTÉRÉS: 4 tétel

# F241-KU28.7, 1. javításadag: független ellenőrzés

Tartomány: `origin/main` (90bffcca4) .. `d17633380`, munkafa `D:/Claude/Bible-Study/f241-ku28-7-beiras`. Alap: `dontesek/uj/f241-ku28-7-beiras.md`, `f241-kuszob-tipusonkent.md`, `f241-ku28-2-keszlet.md`.
Modell: Opus 5.6 (`claude-opus-5-6`); a kért modell `opus`: egyezik. A szkriptek: `scratchpad/ell1/` (csak olvasnak a munkafából).

*proveniencia: scope=naplo.tsv 7409 csere, adat/forditasok.tsv és adat/bdb_szakaszok.tsv az írás után | forras=ell1/{minta,szuro,pont,ism,futam,dupen,veszt,t4,opk,vj,kiv,lekvesz}.py | ts=2026-12-30*

## A magyar minta (70 csere, mag 20261231, fajtánként arányosan)

| fajta | minta | jó | javít, nem tökéletes | rontás | nem eldönthető |
|---|---|---|---|---|---|
| szorend | 21 | 21 | 0 | 0 | 0 |
| egyeb | 16 | 16 | 0 | 0 | 0 |
| betucsere | 14 | 13 | 1 | 0 | 0 |
| rovidites_jel | 11 | 11 | 0 | 0 | 0 |
| kotojel | 7 | 7 | 0 | 0 | 0 |
| kieses | 1 | 1 | 0 | 0 | 0 |
| **összes** | **70** | **69** | **1** | **0** | **0** |

- Nem tökéletes: sef_opus_bdb-07360 (L00640, H0398) `תּאֹכַלְכֶם`. A betű jó (ב → כ), a hólem az álefen maradt; a Sefaria: `תֹּאכַלְכֶם`. A cella többi alakja is így áll, ezt nem a csere okozta.
- 70-ből 0 rontás 95%-os felső határa kb. 4–5%, ezért a 2983 magyar cserén szűrőket is futtattam. **A szűrő a mintán kívül talált 2 valódi rontást.**
- „Olvasva” itt a cella ±80 jele, az angol pár és a naplóban álló Sefaria-idézet. Nyomtatott BDB nem volt.

## A rontások (a teljes anyag szűréséből)

| hely | napló | mi történt |
|---|---|---|
| L01620, H0875, Én 4:15 | angol 00580 (sorszam=3), magyar 07497 | **Megkettőzött héber idézet.** A csere csak a `מִן־לְבָנוֺן וְנוֺזְלִים` részt vette ki, de a teljes verset írta be. A cella ma: `מַעְיַן גַּנִּים בְּאֵר מַיִם חַיִּים וְנוֺזְלִים מִן־לְבָנוֺן בְּאֵר מַיִם חַיִּים גַּנִּים מַעְיַן.` Az utolsó öt szó a régi, fordított maradék. |
| L09013, H4693, Mik 7:12 | angol 03578 (sorszam=2), magyar 08747 (sz2) | **Megkettőzött héber idézet.** Ma: `וְעָדֶיךָ יָבוֺא לְמִנִּי אַשּׁוּר וְעָרֵי מ׳ וּלְמִנִּי מ׳ וְעַד נָהָר נָהָר וְעַד לְמִנִּי יָבוֺא וְעָדֶיךָ`. A `נָהָר`-tól kezdődő öt szó a régi maradék. |
| L08801, H4605 (sorszam=15), csak angol | 03490 | **Enyhe:** a `b a, b a.` törölve, pedig a naplóban álló Sefaria-idézet tartalmazza (`v. ba, ba. (b) metaph.`). A 14. szakasz vége (`2Chr 34:4: see also`) így a levegőben lóg. |

Javítás: az első kettőnél a `regi` tartományt a maradék öt szóra is ki kell terjeszteni, angolul és magyarul. A harmadiknál a törlést vissza kell venni.
Kapujavaslat a 2. adag előtt: bukjon az a csere, amelynek `uj` alakja olyan (legalább kétbetűs) héber szót hoz be, amely a `regi`-ben nem áll, de a cserével határos héber futamban már ott van. A 7409 cserén ez három angol helyet ad: a két rontást és egy jó helyet (L07931, H4150).

## Ellenőrzött pontok

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0 modell | OK | `.claude/agents/fuggetlen-ellenor.md` fejléc | tényleges: `claude-opus-5-6`. A diff `modell` oszlopot nem változtat (`vj.py`: `forditas_hu`, `forras_hash`, ill. `szoveg`, `belso_fejek`). |
| 1 magyar minta | OK | `naplok/BEOLVASZTAS/sef_opus_bdb/naplo.tsv` | `minta.py 1 70`: 69 / 1 / 0 / 0 |
| 1 magyar, teljes szűrés | **ELTÉRÉS (1)** | `adat/forditasok.tsv` H0875, H4693; `adat/bdb_szakaszok.tsv` ugyanott | `futam.py dup`, `dupen.py`: 2 hely, 4 cella megkettőzött szöveggel |
| 1 angol, tartalomvesztés | **ELTÉRÉS (2)** | `adat/bdb_szakaszok.tsv` H4605 sorszam=15 | `veszt.py`: 42 csere veszít legalább 3 jelet; átnézve 1 rossz (L08801), a többi valódi szemét vagy ismétlés |
| 1 „Sefariával helyben igazolt” sorrend | **ELTÉRÉS (3), kicsi** | H5251 (sorszam=3, ill. sz3), napló 04105 (angol), 08960 (magyar), L10179 | `veszt.py`: az új alak `נָתַתָּה נ׳ … לְהִתְנוֺסֵס`, a Sefaria `נָתַתָּה … נ׳ לְהִתְנוֹסֵס` (Zsolt 60:6). A kihagyásjel rossz helyre került. Javít, de nem tökéletes. |
| 1 további szűrők a magyar oldalon | OK | – | szám vagy nem héber csere 4 (mind jó); zárójel-egyenleg változik 24 (mind jó); betűszám csökken 49 (mind jó); szomszédos ismétlődés: valódi bibliai ismétlés vagy felsorolás |
| 1 pontozás | OK, megjegyzéssel | napló 08087, 08088, 08126, 08127, 09930, 10030, 10031, 10199 | `pont.py`: néhány rövidítés olyan magánhangzót kapott, amely a Sefariában nincs (`כְּח׳`, `בֶּן־ח׳`, `עַל־י׳`). Nyelvileg jó, de az „igazolt” csak a mássalhangzókra áll. A JELENTES „Korlát” része a pontozást megemlíti. |
| 1 angol minta | OK | – | `lato.py`: 45 véletlen angol csere, 0 rontás |
| 2 `_hivatkozas_opkodok` | OK | `eszkozok/olvaso_szerver/bdb_vers_jelentes.py:485` | `opk.py`: a teljes szótár 161 770 hivatkozásán régi és új párosítás. A main tábláján 0 verseltérés, a mai táblán 2 (H1697 Hós 1:1 és Jóel 1:1), mindkettő az új kóddal helyes. |
| 2 ágak és a `par` szűrő | OK | ugyanott, 485–523 | `equal`: könyv is egyezik, nincs hatása. `insert`/`delete`: a hívó eldobja, mint eddig. `replace`: a belső illesztés eltolása jó (i1+a1, j1+b1). Négy szerkesztett eset (javított könyv, örökölt könyv, beszúrt hivatkozás) a régivel azonos eredményt ad. |
| 2 a teszt | OK | `teszt_bdb_vers_jelentes.py:826` | a két eset a hibát és a régi viselkedést is fogja; a `REGI_OSZLOPOK_SHA256` cseréje indokolt: tartalomban egyetlen sor változott (H4264, 1Móz 33:816 → 33:8; `vj.py`) |
| 3 típusonkénti küszöb | OK | `eszkozok/beolvaszto/beolvaszt.py` `MERT_FAJTA_KUSZOB`, `mert_tanuk`, `mert_baj` | 98 alatti érték csak `bdb_szakaszok.tsv`/`szoveg` és a `_HU` pár során engedett, és csak a fajtájához tartozó érték. Más tábla (LSJ, SECE) és a régi sorok maradnak 98-on. A `-` küszöbű sor vak mintája is 98. |
| 3 a régi jegyzéksorok | OK | `mert_tanuk.tsv` | `git diff --numstat`: 12 új, 0 törölt; régi sor nem változott |
| 3 a 12 új sor számai | OK | `mert_tanuk.tsv`, `MERES.md` | 57/60, 57/60, 58/60, 58/60, 56/60, 75/78, összeg 361/378: egyezik a `MERES.md`-vel, a rontássorokkal, a `lista.py` állandóival és a repón kívüli `MINTA_ELLENORZES.md`-vel |
| 3 a „teljes anyag” számpár | OK, megjegyzéssel | `MERES.md` | A 361/378 nem teljes mérés, hanem a hat minta összege; ezt a napló és a jegyzéksor is kimondja. A `kodtoredek`-kel együtt 413/438 = 94,3% volna, a 95% alatt. `szorend` és `egyeb` pontosan a határon (57/60). |
| 3 napló és eredménytábla | OK | `eredmeny.tsv` | `vj.py`: mind a 7409 naplósorhoz van azonos kulcsú, fajtájú és idézetű eredménysor (0 eltérés) |
| 3 az eredménytábla fejléce | **ELTÉRÉS (4), kicsi** | `naplok/SZOTAR_ALAP/beiras/eredmeny.tsv:1` | A fejléc: „a beírt javítások soronkénti eredménye”, de a 8693 sorból 1284 elutasított, be nem írt javítás. A proveniencia-sor pontatlan; elég a fejlécet javítani. |
| 3 gyorsítótárak | OK | `alaki_szabalyok.py` `_blokkok`, `atemelt.py` `_eltero_szoveg` | tiszta függvények; a hívók másolatot kapnak (`list(...)`); a korai kilépés csak azonos szövegen és azonos címszón él |
| 4 KU287, 14 tétel | OK | `eszkozok/teszt_bdb_nyitott_seged.py:141` | `t4.py`: mind a 14 naplóazonosító létezik, az új szöveg a cellában áll, a nyitott alak eltűnt |
| 4 `nyitott_rafe.tsv`, 54 törölt sor | OK | `naplok/BEOLVASZTAS/bdb_pr/nyitott_rafe.tsv` | `t4.py`: mind az 54 sorhoz van beírt csere, amely a raféjeles alakot maqqéfosra cseréli. Nem tesztgyengítés. |
| 4 `teszt_bdb_egyreteg.py` | OK | sor 103, 260 | H3588 `גַּם, גַּם כִּי` és H4634 `אֱלֹהִים`: a Sefaria szerinti alak; a H4634 az új helyes és a régi hibás alakot is nézi |
| 5 JELENTES.md számai | OK | `naplok/SZOTAR_ALAP/beiras/JELENTES.md` | `m.py`, `lekvesz.py`: 7409 = 4426 + 2983; mind a 12 fajtaszám egyezik; 1284 = 1171 (610 + 561) + 113; 8693 = 5036 + 3657; 51 javításnak nincs beírva egy magyar párja; angol kihagyott 451 = 497 − 46 |
| 5 magyar kihagyott | OK, megjegyzéssel | ugyanott | a jelentés 579-et ír (422 + 133 + 11 + 8 + 4 + 1), a fájlban 578 sor áll (421 nem pontosan egyszer). A jelentés szerint a szám egy korábbi (`tart`) változaté. |
| ⛔ kivételek (DT-F241dpq) | OK | `kizar.tsv`, `kihagyott.tsv` | `kiv.py`, `lekvesz.py`: 𝔊 behozatala 0; maqqéf- vagy raféfogyás 0; összetapasztás 0; kizárt, mégis beírt sor 0; a mintában rossznak ítélt, mégis beírt sor 0. Számváltás 86, mindet megnéztem: helyreállítás (`1.c.` → `l.c.`, `Num 11:1`). |
| kiszűrt sorok | OK | – | elutasított 1284, kihagyott 1075 (angol 497, magyar 578), okok a JELENTES szerint |
| nulla-diff hatóköre | OK | – | tartalomban 0 sor: `vers_szabaly_pont`; 1 sor: `bdb_vers_jelentes`. A `bdb_szakasz_hu` 11 462 sora változott; hogy ez csak a két bemenő táblából jön, azt a JELENTES állítja, én nem generáltam újra. |
| táblák sorszáma | OK | `adat/` | Δ = 0 mind az öt táblán: 36 621, 162 054, 3 033, 36 621, 53 340 |
| A1–A6 | OK | – | nincs tanulmány, motívum- vagy értelmező réteg a diffben; a mérés korlátai a jelentésben állnak |
| code-review skill | NEM ELLENŐRIZHETŐ | – | nem futott: a hívó a kódellenőrzést a 2–3. pontra szűkítette, azt kézzel és méréssel végeztem |
| CI a head-re | NEM ELLENŐRIZHETŐ | – | `gh run list --commit d17633380`: nincs futás; PR sincs az ágon. A hívó szerint zöld teszteket nem futtattam újra. |

## Az eltérések súly szerint

1. **Merge előtt javítandó:** két hely, négy cella megkettőzött héber idézettel (L01620 H0875; L09013 H4693). Az olvasó hibás, ismétlődő versidézetet látna, és a csere előtt ilyen ismétlés nem volt.
2. L08801 (H4605, csak angol): a Sefariában is álló hivatkozás törlése, a mondat csonka. Egy sor, ugyanabban a körben javítható.
3. L10179 (angol és magyar): a kihagyásjel rossz helyen. Nem gátol.
4. Az `eredmeny.tsv` fejléce 1284 be nem írt sort is „beírtnak” mond. Nem gátol.

## Amit nem ellenőriztem

- A 2983 magyar cseréből a 70-es mintát és a szűrők által kijelölt sorokat láttam. Aminek a hibája nem hagy géppel látható nyomot (például egy hihető, de téves magánhangzó), az a szűrőn átmehet.
- A Sefaria saját hibáit ez sem méri.
