Mért lelet: bevitt javítás 15 sor a #1169-ben (N256 9 tapadt jelentésszám, N257 4 hamis „[…]”, N258 1; a H2205 az ellenőri kör után „2Chr” alakkal); héber `jelolt_marad` 19 271 sorból 12 536 héber futam, ebből **54 jelenik meg generált lapon** (20 Strong), megítélve 54 (modell: `forras` 2, `javasolt` 24, `egyik_sem` 10, nincs jelölt vers 18), **gépileg igazolva és `javitva` 1** (H2403, 2Móz 21:19); külső költség: **OpenRouter 0,0466 USD** (72 hívás, `naplok/BDB_MARADEK_koltseg.tsv`; a korábbi 0,0057 USD ezen kívül), **Anthropic Batch 0 USD**. `scope=adat/bdb_forras_javitas.tsv + lexikon/ + generalt_proba/ | forras=eszkozok/bdb_heber_jelolt_lapon_meres.py, eszkozok/bdb_heber_jelolt_itelet.py | ts=2026-12-10`

# BDB-maradék, 2026-12-10 (a BDB-maradék végrehajtója, Sonnet 5.5)

## 1. PR #1169 — a #998 kész javításai
A #998 nyolc commitjából hét átvéve (cherry-pick -x; a main-beolvasztó commit kihagyva). Az `adat/bdb_vers_jelentes.tsv` ütközését a generátor újrafuttatása oldotta (`--ts 2026-11-10`). A #878 állapota (felmérés 43. sor): beolvasztva 2026-11-30. A független ellenőr 5 eltérést talált; egy javítókör: a H2205 „2Chronicles” → „2Chr” (a feloldó a hosszú nevet nem ismerte, az 5:2 és „, 4” hamis 1Kir-versre oldódott; most 2Krón 5:2), a #878-sor utolsó oszlopa, N-F081a (H1788 sz3), N-F081b (H7969). Nem javítva, az integrátornak: a `bdb_szakasz_hu.tsv` fejléc-hash-ének egyezése a mai mainnel (az ellenőr szerint a main is elavult). A régi #998 drafton hivatkozás-megjegyzés; nem töröltem.

## 2. PR #1171 — héber szórend
(a) Mérés: `eszkozok/bdb_heber_jelolt_lapon_meres.py` (szó szerinti NFD-előfordulás a `lexikon/` és `generalt_proba/` 80 lapján; a sziglumsorok, pl. „ᵑ6 ᵐ5”, nem héber futamok, kiszűrve). A tételek: `naplok/BDB_HEBER_JELOLT_LAPON_2026-12-10.tsv`.
(b) Ítélet: `eszkozok/bdb_heber_jelolt_itelet.py`; a bemenet a forrás- és a javasolt alak, a futam összes szavát tartalmazó TAHOT-versek (legfeljebb 4). A kért `google/gemini-2.5-flash` ma 404 (a provider megszűnt), technikai döntés: `google/gemini-3-flash-preview`, gondolkodás kikapcsolva.
(c) Igazolás: `javitva` csak ha a modell által megnevezett versben a javasolt alak egybefüggően áll, a forrásé nem, és más jelölt versben nem. A modell ítélete így csak jelölt.
10-es kézi minta (1 igazolt + 9 véletlen, seed 7): egyezik 4 (H2403, H7585, H6975, H8034), a modell téved 3 (H7121: az „אָמַר … לֵאמֹר” szavak nem szomszédosak; H2403 „מגני ח׳”; H2416: az indok önellentmondó), nem eldönthető 3 (`egyik_sem`, nincs vers a modellnek). Vagyis a modell ítéletében nem lehet megbízni gépi kapu nélkül; a kapu nélkül kb. 4/7 egyezés volt az eldönthető esetekre.
Következmény: a `jelolt_marad` tételek többsége (a „nem dönt” osztály) a héber Bibliával nem igazolható szövegegyezéssel; ezt további modellhívás nem javítja.

## 3. Páratlan zárójelek és L8 — mérve, nincs PR
- **Zárójelek:** a #1169 `F0.81_D_zarojel_besorolas.tsv` (1 436 szakasz) szerint 1 338 szakaszhatár-műtermék, 52 az angolhoz képest eltérő, 46 fordítási hiba, **gépileg igazolt 0**; a DT995-szabály csak a hiányzó „)” 8 esetére alkalmazható. A külső modell tehát nem hozna igazolható javítást; PR nem készült. Kérdés az integrátornak: a 8 eset kézi, gépi kapus javítása megéri-e külön PR-t.
- **L8:** a Sefaria teljes kör már lefutott (`naplok/F0.81_B_jelentes.md` 5. pont: 1 152 jelölő cserélve, 2 479 `[…]` maradt, 1 258 nincs illeszkedés, 1 040 nincs Sefaria-sor). Ahol nincs elsődleges forrás, a jelölés marad (CLAUDE.md 3. szabály); modell nem találja ki. Új Sefaria-futás nem indult.

## Költség
OpenRouter 0,0466 USD (a keret 10 USD-ből), Anthropic Batch 0 USD. A kulcsok értéke sehol nem szerepel.
