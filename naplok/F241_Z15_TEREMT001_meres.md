# F241 Z15 — a TEREMT-001 112 tételének újramérése a végleges generátoron (2026-12-05)

**Nyers lelet (a hibaszámot az integrátor számolja): a 112 tételből 62 megszűnt, 40 megmaradt, 10 átfogalmazva él (a mérőminta nem találja, a lapon ugyanaz a hiba más szavakkal áll), 0 nem mérhető. Vagyis 50 tétel él ma is valamilyen alakban. Mechanizmusonként (megszűnt / megmaradt / átfogalmazva él):**

| mechanizmus | megszűnt | megmaradt | átfogalmazva él | össz. |
|---|---|---|---|---|
| M-ADAT-ÁTVITEL | 4 | 0 | 0 | 4 |
| M-BELSŐSZÓ | 9 | 17 | 4 | 30 |
| M-HOZZÁRENDELÉS | 1 | 1 | 0 | 2 |
| M-KÉSZÍTŐI-MONDAT | 3 | 1 | 3 | 7 |
| M-KÉTFORRÁS | 11 | 2 | 0 | 13 |
| M-NYERS | 10 | 3 | 0 | 13 |
| M-RÁRAKÓDÁS | 14 | 6 | 1 | 21 |
| M-RÖGZÍTETT-UTALÁS | 2 | 2 | 0 | 4 |
| M-SABLON-ILLESZTÉS | 8 | 8 | 2 | 18 |
| **össz.** | **62** | **40** | **10** | **112** |

*Író: `claude-sonnet-5-5` (kért: Sonnet). Proveniencia: `scope=TEREMT-001 lexikon2, a main 97330695 fején (a P6b, #1018 bent), nincs kerülő, 1329 soros lap | forras=eszkozok/general.py --cel lexikon2 --id TEREMT-001 --kimenet <repón kívül> a VPS ~/py311 Pythonjával, PARDES_DB=/home/biblialex/pardes/pardes.db, a gép sorában; mérőminták: naplok/218c_meres_gy1/meres_218c_gy1_tetelenkent.tsv (83) + a Z12 mérés naplok/F241_Z12_TEREMT001_nyers.tsv; a lap tisztított (HTML-megjegyzések nélküli) változatán kulcsszavas visszakeresés és szakaszonkénti kézi olvasás | ts=2026-12-05`.*

- Nyers tábla: `naplok/F241_Z15_TEREMT001_nyers.tsv` (a Z12 tábla oszlopai + `z15_eredmeny`, `z15_db`, `z15_modszer`, `z15_indok`).
- Csak mérés történt: generátort, adatot, prózát, sablont nem javítottam.

## Módszer és korlátok

1. **Generálás.** A lap a main fején készült (a gép sorában, 41 mp, kimenet `/tmp/…`, nem a repóban). A generátor 52 „ismétlődő szósor” figyelmeztetést írt (alább, az új lelet 1. pontja).
2. **Minta (56 tétel `minta`):** a 83 ellenőrzött mintából a 112-n belüliek közül 83-ra a mérőminta futott a tisztított lapon (`z15_db`); 56 tételnél a minta eredménye a végső, 27-nél (`kézi`, minta-felülírás) a lap olvasása ellentmond, vagy nincs minta.
3. **Kézi (56 tétel `kézi`).** Ezek: a korábban nem mért 29 (O4 O13 O18 O20 O21 O27 O30 O32 O34 O36 O42 O43 O44 O51 O52 O56 O66 O70 O74 O75 O76 O77 O83 O84 O88 O91 O93 O94 O105) és 27 minta-felülírás vagy megjegyzéses tétel (az indok a `z15_indok` oszlopban).
4. **A „megszűnt” szemrevételezése (D53).** A minta szerint megszűnt 63 tételből 15-nél a lapon átfogalmazva vagy ugyanúgy élt a hiba (O10 O24 O38 O39 O46 O58 O60 O71 O85 O89 O99 O103 O108 O109 O114); a minta szerint megmaradt 20-ból 3-nál nem él a hiba (O25 O104 O115: a [1]/[1,1] mintaszám az egyetlen, kívánt előfordulás, nem kettőzés). **Nem soronként olvastam mind a 112 helyet:** a lap 1–12. szakaszát és a Kolofont szakaszonként (a 2.1 igehelyblokkok kivételével, abból egy blokkot mintaként), a tételek kulcsszavaira pedig visszakeresést futtattam. Ahol a tétel leírása nem adott kulcsszót (pl. nyelvtani csonka mondatok az O22, O63, O80–O81 esetében), a minta eredményét fogadtam el, és a `z15_indok` ezt kimondja („minta nem talál, a lapon kulcsszavas visszakereséssel sem”). Ez a 48 egyező „megszűnt” tételre vonatkozik, nem erősebb állítás.
5. **Mechanizmusonkénti végszám a minta-felülírás után** a fenti táblázat. A hibaszám-számítás (mi számít hibának a 112-ből: a 40 megmaradt, vagy a 50 él) az integrátoré; az „átfogalmazva él” tételek egy része (O60, O71, O85, O109) lehet olvasónak szóló, tervezett fenntartás is, a besorolás az integrátoré.

## Eredmény tételenként (rövid lista)

- **Megszűnt (62):** O1 O6 O9 O11 O12 O15 O16 O17 O19 O20 O22 O23 O25 O26 O27 O28 O30 O31 O35 O36 O40 O41 O47 O48 O50 O53 O54 O55 O56 O59 O61 O62 O63 O64 O65 O67 O68 O69 O72 O73 O75 O76 O79 O80 O81 O84 O91 O92 O93 O94 O95 O96 O97 O100 O102 O104 O106 O111 O112 O115 O116 O118.
- **Megmaradt (40):** O2 O3 O4 O10 O13 O14 O18 O21 O24 O29 O32 O33 O34 O37 O42 O43 O44 O49 O51 O52 O57 O58 O66 O70 O74 O77 O78 O82 O83 O86 O88 O90 O101 O105 O108 O110 O113 O114 O117 O119.
- **Átfogalmazva él (10):** O38 O39 O46 O60 O71 O85 O89 O99 O103 O109.
- **Nem mérhető:** nincs.
- **Megjegyzéses „megszűnt” (a tétel megszűnt, de rokon jelenség áll):** O9 (a 72. sor a `kozlemeny/PARDES_RECEPCIOS_KERET.md`-re linkel), O12 (a 78. sor angol feloldása más, mint a Kolofon neve), O16 (a dőlt technikai sorok a Jelmagyarázat szerint tervezettek), O116 (a „hangerő” magyarázattal áll).
- **Z12-höz képest:** a Z12 szerint legfeljebb 50 megszűnt / legalább 33 maradt / 29 nem mért; ma 62 / 50 él (40 + 10), 0 nem mért. A Z13 6 „átfogalmazva élő” tétele közül ma O10 megmaradt, O47 O48 O73 O112 megszűnt, O71 átfogalmazva él (a hat közül az O10 és az O71 él).

## Új lelet a 112-n kívül (javítás nélkül; a besorolás az integrátoré)

1. **52 ismétlődő szósor figyelmeztetés** a generátor saját kimenetében (a legnagyobb: a 3. szakasz kizárási indokai ismétlődnek, 563–592. sor, 18–39 szó, legfeljebb 29 sorra kiterjedően; a 2. szakasz „a jelentés rövid megnevezése itt nem szerepel” sorai; a 4.8 „ehhez a helyhez itt nem szerepel szótári jelentés”). Az O49 (29 sor végi mondat) ebbe tartozik; a többi sablon-ismétlés nem szerepel tételként a 112-ben.
2. **A 4.8 Nave-témák bevezetője** „a motívum helyeinek jelentős részét érintik” — a lista „zsoltárok” (2 vers a 156-ból, 1,3%) és „föld” (2/104, 1,9%) témát is hoz: a bevezető ígérete és a táblázat eltér (új M-KÉTFORRÁS-szerű).
3. **A Hatástörténet tábla első sora** „Jel 8:11”-et hoz a Gabalai Szeverianosz-láncban, miközben a motívum helye Jel 9:11 (a tanúadat forrása a Chain Lineage Browser; nem ellenőriztem a forrást; a lap „Jel 8:11”-et közöl).
4. **Az 5. szakasz „Igehely (Károli) / Septuaginta-igehely”** oszlopában „Zsolt (Septuaginta) 35:7”-szerű alak áll (a könyvnév közé zárójeles megjegyzés ékelődik, 12 sor).
5. **A 10. szakasz Róm 10:7 pontja** „Az tény, hogy Pál…” — a névelő hibás („Az a tény”); ez kézi (forrás-) próza, nem generátor.
6. **A Jób 38:16/38:30 UBS-cellájában** a „..)” dupla pont és a nagybetűs „Ehhez” a pontosvessző után (az O38 átfogalmazott alakja; a hiba külön alakja: dupla pont, nagybetű).

## Nyers adat a mérő mellé

- A `z15_db` az eredeti 83 minta darabszámát adja a mai lapon (egy rész a Z12 `z12_db`-vel azonos, ez a minta stabilitását mutatja; különbség: O12 [1,2]→[0,0], O28 [1,1]→[0,1], O31 [1,1]→[0,1], O35 [1,1]→[0,1], O41 [3,1]→[0,1], O53 [1]→[0], O100 [1,1]→[0,1] — a különbség a mai main javításainak (a 2. gyökér és a P6a/P6b) lehet a hatása; az okot nem vizsgáltam. A mintaszám csökkenése több tételnél (O25 [2]→[1], O104 [2,3]→[1,1], O115 [2,2]→[1,1]) a kettőzés megszűnése).
- A mérőeszköz (`naplok/kulso_atnezes/meres.py`) a `meres_batch_*` mappákból olvasná a mintákat, ezek nincsenek a repóban; a mintákat a `naplok/218c_meres_gy1/meres_218c_gy1_tetelenkent.tsv` `minta` oszlopából futtattam, ugyanazzal a `re.M` logikával (több részes mintánál mind>0 = „hiba megvan”). A minta nélküli vagy hibás mintájú (O74) tételek kézi olvasással.
