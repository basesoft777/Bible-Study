# 241 KI22.14 — minőségőr

Lelet a `23692f109` alapon: a Biblia 146 023 BDB- és 55 489 Thayer-hivatkozást igazol; az ismert alakok aránya héber 89,5572%, görög 88,0299%. A független ellenőri kör 9 eltérést talált (7 hamis OK, 2 hamis HIBA), mind a 9-et javítottam, esetenként teszttel.

Proveniencia: `scope=23692f109712 | forras=eszkozok/minoseg/minoseg.py rogzit | ts=2026-12-22` (a számok: `alap.tsv`).

## Hívás a KI22.2-nek és a láncoknak

    python eszkozok/minoseg/minoseg.py ellenoriz --lanc <név>

Kilépési kód: 0 = minden mérce teljesül · 1 = sérül (vagy a vak minta hiányos) · 2 = nem futtatható. Egy futás kb. 30–45 mp.

## Menet egy láncnál

1. A beírás ELŐTT külön `rogzit`, csak az örökölt párokkal: az első futás kiírja a pontos parancsot (`--elfogad "lánc:mérő=érték"`, M2 táblánként: `lancon_kivul:M2:<tábla>=érték`), az `--indok` kötelező. Ami pótolható (friss vak minta, hiányzó naplósor), azt előbb pótold, ne fogadd el. A napló commitolva, `--naplo` nélkül. A meg nem nevezett vagy eltérő értékű bukás megállít, az alapfájl nem változik.
2. A lánc naplót ír: `naplok/BEOLVASZTAS/<lánc>/*.tsv`.
3. `minta --lanc <lánc> --iro <író>`: a `vak_<lánc>.tsv` `itelet` (`jo` / `hiba`) és `itelo` mezőjét nem az író tölti ki.
4. `ellenoriz --lanc <lánc>`. Ha a lánc a minta után még ír, a mintát törölni és újrasorsolni kell.
5. Listánként: beírás, commitolt napló, friss vak minta, `ellenoriz --lanc <lánc>`, majd `rogzit` csak a saját párral (Thayer: `thayer:M3=…`). A hiányzó vagy elavult mintát (M4) mintával zárd, ne elfogadással: a rögzítés után a beírt sorokra a minta nem kérhető számon.

## Naplóalak

A közös beolvasztó (KI23.1) `naplo.tsv`-jét az őr közvetlenül olvassa (`tabla`, `kulcs` = `oszlop=érték|…`). Az alakot a `claude/f241-ki23-1-beolvaszto` ág `5a4ca57e8` fejéről vettem; az ág még nincs beolvasztva. A generált `bdb_vers_jelentes`, `bdb_szakasz_hu`, `thayer_vers_jelentes` sorai a forrásban naplózott Strongokra naplózottnak számítanak.

Kiegészítő fájl ugyanabban a mappában (amit a beolvasztó nem ír):

| Oszlop | Tartalom |
|---|---|
| `fajl` | repó-relatív út |
| `kulcs` | a tábla kulcsoszlopai `\|`-jellel (`KULCSOSZLOPOK`); a kulcs eleje is jó |
| `indok`, `elveszett_vers` | igazolt hivatkozás elvesztésénél, hivatkozásonként egy sor |

Fejléc-változás: `#fejlec`. Törölt tábla: `#torolt`. Az író: a beolvasztó naplójában nincs `iro` oszlop, ezért `minta --lanc <lánc> --iro <név>`.

## Mi mért

A `konkordancia/` és az `adat/` szótári táblái (`MERT_ADAT_RX`). A többi változott fájlt a futás név szerint kiírja, de nem méri.

## A számok és a terv eltérése

A terv 5. pontjának mérőszkriptjét a repóban nem találtam.

| Mérce | Terv | Ez az eszköz |
|---|---|---|
| Igazolt BDB-hivatkozás | 138 355 | 146 023 |
| Igazolt Thayer-hivatkozás | 55 503 | 55 489 |
| Héber ismert alak | 86,4% | 89,6% |
| Görög ismert alak | 92,45% | 88,0% |

Az őr a lánc előtti és utáni értéket ugyanazzal a szabállyal méri. A BDB-nél a 7 668 hivatkozásos eltérés okát nem derítettem ki.

## Szóegyezés (a kapitány kérése)

M5 csak egész szavas, egy versen belüli párt fogad el (teszt: W1–W4, H7451 „רעה מַעֲשֵׂה”). A `bdb_forras_javitas` `valodi_sorrend` sorai nem tanúk. Talált hiba: az előkomponált U+FB2A/U+FB2B betűnél a `folt_szamlalo.py` szótördelője kettévágja a héber szót; az őr NFC-vel kikerüli, a `folt_szamlalo.py` (fájlkörön kívül) változatlan.

## Amit az őr nem lát

- M1 a `bdb_vers_jelentes` / `thayer_vers_jelentes` táblából mér. Ha egy lánc a szöveget írja, de a táblát nem generálja újra, az M1 nem jelez.
- M1 szócikkenként és versenként darabot számol: ha ugyanazon a Strongon belül egy hivatkozás helyet cserél egy másikkal, nem jelez.
- M3 összesített arány: egy javított szó elfedhet egy elrontottat.
- M5 a Macula egy versen belüli, egész szavas szomszédpárjait ismeri, az idézett verset nem nézi: a mindkét rendben igazolt csere a vak mintára marad. Versen átnyúló vagy nem bibliai fordulat új rendje HIBA.
- `#fejlec`-nél az új oszlop tartalmát, a törölt oszlop elvesztését nem méri.
- M4 a korábbi láncok mintájánál csak a meglétet és az ítéletet nézi, a frissességet nem.
- A teszt nincs bekötve a `push_elott.py`-ba és a CI-ba (a fájlkörön kívül van).
