# B17 (`pontcim`) — besorolási útmutató a 478 soros leltárhoz

*DT-F241tm6. Leltár: `naplok/F241_D20_B17_glossza_nelkul_leltar_2026-12-11.tsv` (478 adatsor; kulcs: `strong` + `sorszam`, a `bdb_szakasz_hu.tsv` sora). Sávfájlok: `sav_AAA_BBB.md` ebben a mappában (HU = B18 `szoveg_hu`, EN = `adat/bdb_szakaszok.tsv` `szoveg`, kulcs strong+bdb_id+sorszam; plusz a megelőző 3 szakasz HU-eleje). Proveniencia: scope=B17-leltár 478 sor | forras=naplok/F241_D20_B17_glossza_nelkul_leltar_2026-12-11.tsv + adat/bdb_szakaszok.tsv + adat/bdb_szakasz_hu.tsv | ts=2026-12-12.*

## A kérdés

Minden leltársor egy BDB-szakasz, amelynek kibontott pontcíme ma **jelentés nélkül** jelenik meg (a generátor `_szakasz_glossza` lánca és a `szotar_szakasz_cimke.tsv` sem ad glosszát). A kérdés soronként: **ennek a szakasznak van-e saját, a forrásban (HU, ill. EN) kimondott jelentése, amelynek a címben kellene állnia?**

Döntési sorrend: (1) van-e a szakasz HU-szövegében a szakasz *saját* jelentését kimondó magyar szövegrész (glossza)? (2) ha nincs: van-e az EN-ben? (3) ha egyikben sincs: csak alak/igehely/utalás van, vagy a jelentés csak értelmezéssel nyerhető ki?

## A négy kategória

### `hiba` — jelentés nélküli pontcím, holott a szakasznak van saját glosszája

A szakasz szövege szó szerint kimond egy jelentést, amely **a szakasz címszavára, törzsére vagy a szakaszt meghatározó héber kifejezésre** vonatkozik (igeneves vagy főnévi kifejezés, felsorolt szinonimák, `= X` egyenértékesítés, kérdő/határozói fordítás). Helye mindegy: a morfológiai alaklista végén, igehely után, `=` után, pontosvessző vagy kettőspont után, zárójeles előtag után. Akkor is hiba, ha a HU-ból hiányzik, de az EN-ben megvan (forrásréteg-hiba, `S7`).

Példák (161–320):
- **174. H3372/21 Pi'el** — „… participium többes szám מְיָָֽרְאִים Neh 6:9, 14 **megijeszteni, rémíteni**, tárgyesettel”: a glossza az alaklista végén, igehely után áll (S1).
- **182. H3498/3 Qal** — „Qal participium הַיּוֺתֵר 1Sám 15:15 **a maradék** .”: a glossza a héber alak + igehely után (S2).
- **181. H3478/11 e.** — „׳יִשׂ **= a világiak, a papokkal stb. szemben** (késői): …”: egyenlőségjel utáni glossza (S3).
- **214. H4100/24 b.** — „מֶה יַעַן Hag 1:9 **mi miatt ?**”: a szakaszt meghatározó kifejezés fordítása (S2).

### `alak_szerkezeti` — a szakasznak nincs saját jelentése; a jelentés nélküli cím helyes

A szakasz csak alaklista (perfectum/imperfectum/participium… igehelyekkel, gyakorisággal), igehelylista, puszta héber kifejezés + igehelyek fordítás nélkül, szövegkritikai megjegyzés, utalás (`l. Qal 4`, `vö.`), vagy üres/csak jelet tartalmazó sor („1”). Sem HU-ban, sem EN-ben nincs saját glossza; a jelentés a szülő- vagy alszakaszban áll.

Példák:
- **163. H3201/4 Qal** — teljes alaklista igehelyekkel és gyakorisággal; az EN is csak alakokat ad.
- **167. H3220/14 d.** — „עַדיָֿם מִיָּם Ámós 8:12; Zak 9:10; …”: héber kifejezés igehelyekkel, fordítás nélkül (EN ugyanígy).
- **176. H3414/10 b.** — „b. Neh 10:3, talán=12:34.” (az `=` itt igehely-azonosítás, nem jelentés).
- **184. H3499/3 1** — a szöveg csak „1”.

### `kontextusfuggo` — van jelentéstartalom, de nem önálló glossza; csak értelmezéssel lenne cím

- a jelentés **csak teljes versfordításban** (véges igés mondat, idézett igehely-fordítás) jelenik meg, a szakasz maga nem mondja ki (a BDB itt a törzsnél sem ad glosszát);
- **használati leírás**, amely a szülőszakasz glosszáját szűkíti („emberről”, „mindkét szülőről”, „a lemenő határról”), saját jelentés nélkül;
- vitatott/alternatív értelmezések felsorolása, amelyből nem egyetlen jelentés áll elő.

Példák:
- **170. H3335/11 Niph'al** — „Niph`al perfectum … Ézs 43:10 előttem nem formáltatott (teremtetett) isten.”: csak versfordítás; EN ugyanígy.
- **161. H3198/13 Niph'al** — két versfordítás („jöjjetek hát és vitatkozzunk együtt”, „ott egy egyenes ember vitatkozhatna vele”), saját glossza nélkül.
- **175. H3381/22 f.** — „a (valahonnan vagy valahová) lemenő határról Józs 16:3 …”: a szülő „lemenni” jelentésének használati köre.
- **197. H3651/19 c.** — egymással versengő értelmezések („egyesek szerint … vagy (De) …”).

**Határ a `hiba` felé:** rövid, nem mondatszerű kifejezés-fordítás (főnévi/igeneves szerkezet, kérdőszó) a szakaszt meghatározó héber kifejezés után → `hiba` (pl. 201 „a pálmafák kéz alakú ágai”, 195 „harci szekereinek felszerelése”). Véges igés, mondatszerű fordítás → `kontextusfuggo`. Ha a mondatszerű fordítás mellett a szakasz *külön* is kimond egy glosszát (pl. 207 „lakik, megmarad, a sasról”), az `hiba`.

### `nem_eldontheto`

Akkor, és csak akkor, ha a HU és az EN együtt sem dönti el (pl. az EN-sor nem ugyanaz a szakasz, a HU sérült, a szövegrész glossza volta kétséges a fenti határ szerint is). Gyenge vagy asszociatív anyaggal nem töltjük ki: bizonytalan sor → `nem_eldontheto`, indokkal.

## Eldöntött határesetek (az első 478 sor után, a pontcim-tag döntése)

1. **Véges igés fordítás:** az EN alakja dönt. Ha az EN nem véges, alanytalan glossza („be washed”, „bow down”, „made to possess”), akkor `hiba`. Ha az EN személyes névmást, alanyt vagy versre szabott tárgyat hoz („they shall be scattered”, „mass themselves against me”), akkor `kontextusfuggo`. A bővítmény nélküli imperativus-fordítás `hiba` („hajolj le”, „jöjjetek közel!”).
2. **Alakcímke a szakasz elején** („többes szám: urak”, „hímnemű főnév barát”, „perfectum fogságba esik”): `hiba`, `S5`, nem S6.
3. **`=`:** ha a szakasz címszavának vagy meghatározó kifejezésének jelentését vagy utalt dolgát adja, akkor glossza („= Jeruzsálem”, „= isteni név”). Ha igehelyet vagy párhuzamos szöveget azonosít („= Ézs 37:3”, „talán=12:34”), vagy egy másik héber kifejezést, akkor nem glossza.
4. **Ha a HU és az EN szakaszhatára eltér** (a HU-sor alaklista-maradék, mert a „1. egyes szám” jelet szakaszjelnek vették): az EN-szakasz saját tartalma dönt. Ha az EN-ben glossza áll, akkor `hiba`, `S7`; ha csak használati leírás, akkor `kontextusfuggo`; ha csak alak, akkor `alak_szerkezeti`. Az indokba írd be: „téves horgony”.
5. **Alalak jelentése** (a „= gyermek” csak a passzív participiumra vonatkozik), ha a szakasz saját tartalma használati leírás: `kontextusfuggo`.
6. **Mindkét nyelven csonka vagy sérült sor**, görög egyenértékes magában, tulajdonnév enciklopédikus leírása: `nem_eldontheto`.

## A `hiba` szerkezeti címkéje (a gyökérok-elemzéshez)

Minden `hiba` sorhoz egy címke: hol áll a glossza, és miért nem vette ki a lánc.

| címke | a glossza helye |
|---|---|
| S1 | morfológiai alaklista végén/közben, igehely után (`… Neh 6:9, 14 megijeszteni`) |
| S2 | héber alak vagy kifejezés + igehely(ek) után (`הַיּוֺתֵר 1Sám 15:15 a maradék`) |
| S3 | `=` után (`׳יִשׂ = a világiak`), a szakasz elején vagy közben |
| S4 | héber kifejezés után, igehely előtt (`… X: jelentés`, `+ elöljáró`), ahol a vágó minta elvágja |
| S5 | pontosvessző/kettőspont/alakcímke után a szakasz közepén (`imperfectum; megerősíttetni`) |
| S6 | zárójeles vagy használati előtag után a szakasz elején (`a. (az anya gyermeket,) …`) |
| S7 | forrásréteg: az EN-ben van glossza, a HU-ból hiányzik vagy eltér |
| S8 | egyéb (indokban leírva) |

## Kimenet (sávonként egy TSV, UTF-8, tabulátor, fejléccel)

(Az új jelölteknél, az `uj_sav_*.md` fájloknál a `sor` mező az `U<n>` azonosító.)

`sor	strong	sorszam	besorolas	szerkezet	glossza_idezet	indok`

- `besorolas`: `hiba` / `alak_szerkezeti` / `kontextusfuggo` / `nem_eldontheto`
- `szerkezet`: csak `hiba`-nál (S1–S8), máskor üres
- `glossza_idezet`: `hiba`-nál a HU szó szerinti részlete (S7-nél az EN részlete `EN:` előtaggal); máskor üres
- `indok`: egy mondat, a döntő bizonyítékkal (HU/EN)
- tabulátor és sortörés a mezőkben tilos.
