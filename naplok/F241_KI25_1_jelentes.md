# F241-KI25.1 — a két jóváhagyott lapmondat (N137, N149): teszt és PR

**Mért lelet:** 12 helyen áll „a teljes szakaszban … hivatkozás” a két próbalapon (HAMART-001: 9, ISTENTISZT-001: 3); a teljes lapgen-tesztsor az egyesített fejen 1291 tesztből 1 bukást ad (Gk03, az alapon is bukik); a `push_elott.py --gyors` 4 bukott lépést jelez (E56 F1 várt; három lépés az F275 miatt). A PR addig nem olvasztható be, amíg az F275 sablontábla-osztálykapu piros.

**Frissítés (2026-12-25, `a4f0805e0`):** az F275 három bukása megszűnt; a CI-ben csak az E56 F1 (elavult lapmérés) piros. A fenti sor a javítás előtti mérés. A teljes lapgen-tesztsor az új fejen nem futott. A DOI három sora (`naplok/KI25_1/csere_doi.tsv`) még nincs beírva, a közös beírásé. A példa nélküli N149-mondatról a szerkesztő dönt.

`scope=claude/f241-ki25-1-generator bfa0330c6 | forras=eszkozok/lapgen/tesztek/futtat.py, eszkozok/push_elott.py --gyors, a VPS gépsorán át | ts=2026-12-25`

## Ami bekerült

- A gyűjtőág (`claude/f241-egyadat-gyujto`) háromszor behozva (`e303e18a7`, majd `1009be17e`; előtte `33dca8599`), ütközés nélkül. A `TERKEP.md`-t a saját generátora (`lapgen_terkep.py --ir`) a javítás után állította elő.
- Javítás: a `b10_heber_alsorok` segédfüggvény új neve `heber_alsorok`. A B10 bemenet második `b10_` előtagú függvénye volt, ezért a GK-01 teszt (egy bemenet, egy `b<nn>_` függvény) az alaphoz képest új bukást adott.

## Tesztek

| Futás | Fej | Eredmény |
|---|---|---|
| célzott (a hat kért fájl, plusz `szerkezet`, `cimszo_glossza`) | `bfa0330c6` | 212 teszt, 0 bukás |
| teljes lapgen-sor | `9d73425a8` | 1291 teszt, 1 bukás (Gk03), 5 kihagyva |
| `push_elott.py --gyors` | `bfa0330c6` | 4 bukott lépés (lent) |
| `teszt_bemenet` az alapon | `e303e18a7` | 20 teszt, 1 bukás (Gk03) |
| teljes sor az alapon | `dac122067` | 1280 teszt, 1 bukás (Gk03) |

A `bfa0330c6` a `9d73425a8`-hoz képest csak a `zarolista.py`-t és a tesztjét hozza; az `eszkozok/lapgen/` és az `adat/` azonos (`git diff --stat` üres), ezért a teljes sort nem futtattam újra. Egy korábbi teljes futás a `9d73425a8` fejen 247-es kóddal, `futott:` sor nélkül megszakadt (több párhuzamos futás mellett; a rendszernapló nem olvasható, az ok nem igazolt); nem számít eredménynek, megismételtem.

A Gk03 (`test_a_mai_pillanatkepek_atmennek`, `[1, 7, 2] != [1, 8, 2]`) az alapon is bukik; ez a feladat nem érinti.

`scope=eszkozok/lapgen/tesztek/ | forras=futtat.py naplói a VPS-en | ts=2026-12-25`

## A kapu piros pontjai

1. **E56 F1 (várt):** elavult lapmérés.
2. **F275 (nem várt, a KI25.1 saját változása):** az N149 új kulcsa, az `s4.p14.modszer.pelda`, két új találatot ad: `SZAM_EGYEZTETES` és `SZAM_VALTOZAT`. Ugyanez a két lelet a meglévő `s4.p14.modszer` kulcson az `adat/sablon_osztalykapu_ismert.tsv`-ben „valódi” jelöléssel áll. Emiatt három lépés bukik (a kapu, a „csak fogyhat” kapu és a kapu tesztje), és a `sablon_osztalykapu.yml` CI-futás is piros lesz. Nem javítottam: a lista bővítése jóváhagyást kér, a kapu lazítása tiltott.

**Kérdés az orkesztrátornak / a szerkesztőnek:** hogyan legyen zöld az F275? **Lezárva (2026-12-25):** kapitányi döntés, a két kulcs egy lett (`a4f0805e0`); az F275 zöld, az ismert-lista nem változott.

- (a) A szerkesztő jóváhagyja a két sor felvételét az ismert-listára az `s4.p14.modszer.pelda` kulcsra. A mondat a meglévőnek a példával bővített alakja, a hiba nem új. **Javaslat.**
- (b) A példás tagmondat egy kulcson belüli paraméter lesz, így a meglévő ismert sorok fedik. A lapszöveg nem változik, de rögzített magyar szöveg kerül paraméterbe.
- (c) A mondat egyes számú változatot is kap; ez új mondatjóváhagyást kér.

## A hatás a két próbalapon (nem commitolva)

| Lap | „a teljes szakaszban” | régi alak „(N hivatkozás)” | 4.14 módszer-mondat |
|---|---|---|---|
| HAMART-001 | 9 | 2 | a példás változat (`s4.p14.modszer.pelda`: »erőszak« és »erőszakosság«) |
| ISTENTISZT-001 | 3 | 0 | a `.mind` változat („mindegyik szavának van”), az N149 nem érinti |

### H2403, H7451, H7843, H8034

A négy szó összecsukott, számot viselő szakaszai; mindegyiknél a szám megegyezik a szakasz forrásszövegében álló hivatkozások számával. Hamis szakaszhatár okozta csonkítást ezeken nem találtam.

| Szó | Szakasz | Szám a lapon |
|---|---|---|
| H2403 | 1.a | 5 |
| H7451 | nincs számot viselő összecsukott szakasz | — |
| H7843 | Pi'el | 5 |
| H7843 | Hoph'al | 2 |
| H8034 | 5. | 2 |

- A H7843 `Pi'el` száma (5) csak az igetörzs fejszakaszáé; a `Pi'el 1` (34) és a `Pi'el 2` (5) külön szakasz. Ez a BDB tagolása, de az olvasó a „teljes szakaszban” szót az egész törzsre értheti.
- A H2403 1.a szövege az „Elsewhere” szóval végződik, amely az 1.b-hez vezet át; ez a BDB saját szövege.
- A nem számot viselő szakaszok közül néhányban az adat száma eggyel eltér a szövegből regexszel számolttól (H2403 4; H7451 BDB8034 1; H8034 2.b, 2.c, 3). Ezt nem vizsgáltam.

`scope=HAMART-001, ISTENTISZT-001 próbalap; H2403, H7451, H7843, H8034 | forras=eszkozok/general.py --cel lexikon2 (a7d1bc336), a kartya_fa és a hivatkozas_szam lekérdezése | ts=2026-12-24`

## Ami nincs ellenőrizve

- A teljes `push_elott.py` (olvasó-tesztek, F282 helyszám-kapu) nem futott, csak a `--gyors`.
- A próbalapok az `a7d1bc336` fejen készültek; a későbbi commitok (átnevezés, a gyűjtőág lapgent nem érintő változásai) után nem generáltam újra.
- Független ellenőrzés nem volt.
- A tervtábla a KI25.1 gazdájának `opus/high` szerepet ír; a teszt- és PR-lépést `claude-sonnet-5-6` végezte.
