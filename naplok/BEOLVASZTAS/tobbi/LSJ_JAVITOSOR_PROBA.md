# A 255 beírandó LSJ-csere javítósora: törlés vagy új hash (száraz próba)

**Lelet: mind a két úton felépül az `lsj` tábla, és bájtra a mai (5522 sor, 0 eltérés); de a törléssel a lapgenerátor 18 szülőszócikk-jelzést elveszít, és a 27 tesztből 8 bukik, az új hash-sel 0 jelzés vész el és 27/27 zöld. Ajánlás: a 255 sor maradjon, új `modul_hash`-sel.**

`scope=lsj_csere_irhato.tsv 255 sora (237 perseus_csere, 18 perseus_szulo) és lsj_potszoveg_csere.tsv 652 sora, ideiglenes másolaton | forras=naplok/BEOLVASZTAS/tobbi/lsj_javitosor_proba.py | ts=2026-12-24` · mérte: claude-opus-5-6

Parancs: `python naplok/BEOLVASZTAS/tobbi/lsj_javitosor_proba.py <ideiglenes mappa>` (kb. 1 perc). Éles tábla nem változott.

## A változatok

| | javítósor | `lsj` tábla | `--ellenoriz` | lapgen `szulo()` a 18 szülőnél | olvasó (907 szó) | `teszt_lsj_forras_javit.py` |
|---|---|---|---|---|---|---|
| mai fa | 1024 | 5522 sor | 0 hiba | 18 jelzés | – | 27/27 |
| **B** beírva, a javítótábla változatlan | 1024 | **nem épül fel** (G0111, `modul_hash`) | 255 hiba | 255 `BemenetHiba` | – | 3 bukik |
| **T** a 255 sor törölve | 769 | bájtra a mai | 0 | **0 jelzés** | 0 eltérés | **8 bukik** |
| **H** a 255 sor új hash-sel | 1024 | bájtra a mai | 0 | 18 jelzés | 0 eltérés | 27/27 |
| **V** 237 törölve, a 18 szülő új hash-sel | 787 | bájtra a mai | 0 | 18 jelzés | 0 eltérés | 8 bukik |

A 652 kiürítéssel együtt (ott a hash `e3b0c44298fc1c14`) a T és a H eredménye ugyanez.

## Rámegy-e egy csere kétszer?

Nem, egyik úton sem.

- Az `alkalmaz` a cellát lecseréli, nem hozzáfűz. A 255 sorra háromszor egymás után futtatva a H-ban is 0 eltérő cella; megkettőzött jelzés 0, megkettőzött szócikk 0.
- A beírt cellában a csere-lista `regi` szövege 0/255 helyen áll, így a lista második beadásának nincs mire illeszkednie. (A beolvasztót magát nem futtattam.)
- Ha a cella később megváltozik, a H-ban a hash megállítja az építést; a T-ben ez az őr a 255 sorra megszűnik.

## Miért a H

1. A 18 jelzést a lapgen a javítótábla `jelzes` mezőjéből veszi (`bemenet/nyelvi_hatter.py`, `szulo`), nem a cellából.
2. A `--keszit` mind az 1024 sort újraírja: a T után a 255 törölt sor visszakerülne, a H-val a kimenete sorra és hash-re a tábla (1024/1024). A valódi Perseus-XML-lel is (l. lent).
3. A folt-kapu a H-ban 0 új, 0 módosult és 0 eltűnt sort lát (a `modul_hash` kísérő oszlop).
4. A 652 sor ugyanígy marad; így egy szabály van mind a 907-re.

**A H ára:** a javítótábla nem ürül ki. A KI26.1 „javítótábla 0” célja előtt a 18 jelzésnek új hely kell, és a `--keszit` és a 8 teszt is rendezendő. Ez a KI26.1 dolga, nem a beírásé.

## Teendő a beíráskor

A cellákkal **egy lépésben** az `adat/lsj_forras_javitas.tsv` 255 sorában `modul_hash` = az új cella lenyomata: `lsj_forras_javit.modul_hash(uj)`, ahol `uj` a `lsj_csere_irhato.tsv` mezője.
A 18 szülőnél az `uj` a jelzést is tartalmazza, ezért a hash a teljes cellára számolandó, nem a `szoveg` mezőre. Utána `python eszkozok/lsj_forras_javit.py --ellenoriz` és a 27 teszt.

## Mellékes lelet a beírásról (a H/T választástól független)

A nyers cellát olvasó `szo_eredet.py` (LSJ-fej zárójele) a 255-ből 32 szónál mást ad (8 helyett 29 szónál talál zárójelet), a `lexikon_general.lsj_csonk` 35 helyett 0-t. A 32 szó egyike sem áll
az `elofordulasok`, a `motivumok` vagy a `lexikon_hivatkozasok` táblában. Név szerint: G0153 G0455 G0499 G0611 G0664 G0680 G0905 G0998 G1097 G1595 G1766 G1888 G2041 G2159 G2255 G2292 G2461 G2560 G2571
G2774 G2947 G3016 G3062 G3359 G3539 G3627 G4511 G4754 G5072 G5150 G5320 G5493.

## A valódi Perseus-XML-lel (utólag, 2026-12-24)

Az XML az első méréskor még nem volt a gépen; azóta ott van (27/27 fájl, SHA-256 egyezik): `D:/Claude/scratch/perseus_lexica_1c34cdf/CTS_XML_TEI/perseus/pdllex/grc/lsj`.

- `szaraz_proba.py lsj --ellenoriz`: mind a 7 lista 0 eltérés.
- A `keszit` a 255 beírt cellával, és a 652 kiürítettel együtt is, **bájtra a H út tábláját adja** (1024 sor, `ellenoriz` 0 hiba). A T út 255 törölt sorát mind visszaírná.

## Méretlen

- Lapgenerálás, teljes db-építés, a beolvasztó és a négy szám nem futott.
