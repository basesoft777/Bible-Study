# A minőségőr alapja és az elfogadó parancsok (F241-KI23.26, 2. lépés; D114)

**Mért lelet:** a befagyasztott gyűjtőágon (`99f624faf`) a minőségőr a beírások nélkül is sérül: M1 és M3 rendben; M2 3, M4 3, M5 3736 hiba. A rögzítéshez **kilenc örökölt párt** kell elfogadni, nem hatot. A lenti parancs eldobható klónon 0-s kóddal lefutott.

`scope=99f624faf, alap: 23692f109712 | forras=eszkozok/minoseg/minoseg.py ellenoriz --lanc lsj; rogzit; PARDES_TANU_BDB beállítva | ts=2026-12-26`

## 1. Az alap
| Mérce | Mért | Mi ez |
|---|---|---|
| M1 igazolt hely | rendben (BDB 146 023 → 146 483; Thayer 55 489, változatlan) | – |
| M2 bájtazonosság | 3 hiba, 2 tábla | `bdb_forras_jelolt.tsv`: új tábla napló nélkül, 22 455 kulcs; `szotar_hu_javitas.tsv`: 861 kulcs |
| M3 arány | rendben (héber 89,56% → 93,74%; görög 88,03%, változatlan) | – |
| M4 vak minta | 3 hiba | két láncnak (`bdb_pr`, `listak`) nincs mintafájlja; a harmadik sor csak azt mondja, hogy a megadott láncnak még nincs változása |
| M5 szórend | 3736 hiba | mind a BDB tábláiban |

**A korábbi 4, 8 és 3736 oka:** az a szám az A listával beírt fáé, nem az alapé. Az A hozzáad 1 M2-hibát (a kereszthivatkozás négy kettőzött sora) és 5 M4-hibát (a saját láncai minta nélkül); az M5-höz semmit. Ezért volt mind az öt A-láncon ugyanaz.

**A 3768 és a 3736 oka:** a minőségőr a rögzített átemelt BDB-naplót csak a Sefaria-archívummal tudja igazolni. `PARDES_TANU_BDB` nélkül 32-vel több az M5-hiba (3768), és az elfogadó érték is más (`3768-c9ebc85e`). A vezérszkript a változót beállítja, és archívum nélkül megáll.

## 2. Jóváhagyásra: az elfogadó parancs, szó szerint
Egyszer fut, a főpróba előtt, a főpróba-ágon, a naplómappák átvétele **előtt**. A vezérszkript `elo` lépése ugyanezt adja ki az `elfogadas.tsv`-ből.

```
export PARDES_TANU_BDB=~/tanu_archivum/pardes_tanu/bdb/api
python eszkozok/minoseg/minoseg.py rogzit \
  --elfogad "bdb_pr:M4=90197-fbfdf940" \
  --elfogad "bdb_pr:M5=3736-01e38b64" \
  --elfogad "lancon_kivul:M2:adat/bdb_forras_jelolt.tsv=22455-af543cc8" \
  --elfogad "lancon_kivul:M2:adat/szotar_hu_javitas.tsv=861-344bb727" \
  --elfogad "listak:M4=1112-7022d235" \
  --elfogad "listak:M5=276-c2726cbf" \
  --elfogad "sece:M4=212-4108cde6" \
  --elfogad "versszam:M4=975-63f5a638" \
  --elfogad "versszam:M5=13-b948a3af" \
  --indok "<az elfogadas.tsv `elo` sorainak indokai>"
```

| Pár | Ok |
|---|---|
| `bdb_pr:M4` | a KI23.9 rögzített átemelt naplójának nincs `vak_bdb_pr.tsv` mintája (2105 sor kellene); a saját vak ítéletei a `naplok/BEOLVASZTAS/bdb_pr/vak/` alatt állnak |
| `bdb_pr:M5` | a BDB szórendje a Macula szomszédpárjain kívül; a beírandó listák egyik sort sem írták |
| két `lancon_kivul:M2` | a KI23.9 két táblája naplóalakú sor nélkül változott |
| `listak:M4`, `listak:M5` | a `bdb_pr/listak` segédlistái külön láncnak látszanak; az M5 sorai a `bdb_pr` sorai közt is ott vannak |
| `sece:M4`, `versszam:M4` | **új a hat párhoz képest:** van megítélt mintájuk, de a KI23.11, ill. a KI23.9 később is írta a táblát, ezért elavult. Az `ellenoriz` ezt nem jelzi, a `rogzit` igen |
| `versszam:M5` | 13 sor, a `bdb_pr:M5` része |

**Nem fogadja el:** az értékhez kötött, tehát más adatra ugyanez a parancs megáll. **Amit a jóváhagyás jelent:** ezek a hibák innentől az alap részei, a minőségőr többé nem jelzi őket. Az alternatíva (friss minták: 2105 + 317 + 150 + 165 sor vak ítélete) a főpróba egyik kérdésére sem felel.

**Jóváhagyva:** kapitány (local_fbf4409b), 2026-12-27, a kilenc `elo` sor. **Módja:** az `elfogadas.tsv` `jovahagyta` mezője (név, nap) a kilenc `elo` sorban, commitolva. „-” mellett az éles menet megáll.

## 3. Lépésenként
**A lépésenkénti hívás minta nélkül megáll** (mérve a 6. pontban). Hiányzó, üres vagy részben megítélt mintánál az `ellenoriz` és a `rogzit` is 1-es kódú. Ezért a futólap minden szótári lépés után mintát kér, és a következő lépés csak a rögzítés után indul:

1. vak minta a lépés minden láncára (`lancok.tsv`, `minta` oszlop), commit; a `minta_mind.py` egy méréssel sorsolja mindet, bájtra ugyanazt adja, mint láncanként a `minoseg.py minta --lanc <lánc> --iro claude-opus-5-6`;
2. független ítélet: friss Opus, nem az író; csak az `itelet` (`jo` vagy `hiba`), az `itelo` és a `megjegyzes` mezőt tölti; az `itelo` alakja „fuggetlen-ellenor (vak ítélő; claude-opus-5-6)”, mert az író nevével azonos ítélőt az M4 elutasítja;
3. `rogzit`, csak a lépés saját, jóváhagyott párjával. A `rogzit` minden mércét lemér, ezért külön `ellenoriz` nem kell.

„hiba” ítéletnél a sor visszavonva, név szerint nyitva, az elavult minta újra sorsolva; a lista nem készül újra (D115 3.). Az útja: `javitasok.tsv` és `foproba.py javit` (`FUTOLAP.md` 3.).

**Két buktató, a vezérszkriptben kezelve:**
- A szálak naplómappáiban a beírandó listáknak is van `tabla` és `kulcs` oszlopa, ezért a minőségőr naplónak, külön láncnak (pl. `csere`) olvassa őket: új mintát kérne, és a be nem írt sort is naplózottnak venné (az A foltja csak a `tobbi` mappát veszi ki). Megoldás: a naplómappák átvétele **után**, a beírás előtt egy második `rogzit` fut, elfogadás nélkül; az alapban már álló sor nem számít.
- Ugyanez a szabály a B és a C kiegészítő naplóit (`kieg_m*.tsv`) is hatástalanná tenné. Ezért az `elo` lépés kiveszi őket, és a saját lépésük adja vissza, az adattal együtt.

## 4. Előre látható saját párok
Eldobható klónon, a beírt állapoton mérve; az érték a futás napjától független (a `ts=` dátumot a minőségőr semlegesíti). Ha az éles futás mást mér, a `rogzit` megáll, és új jóváhagyás kell. Mindegyik az `elfogadas.tsv`-ben áll.

| Lépés | Pár = érték | Ok |
|---|---|---|
| `a` | `lancon_kivul:M2:konkordancia/Karoli_kereszthivatkozasok.tsv=13730-693ea8f2` | négy kettőzött sor törlése; a kulcsképzés kettős sort nem tud soronként naplózni; a KI23.3-ban a kapitány elfogadta |
| `b` | `thayer:M3=84228/95678` | görög arány 84228/95678 (88,03%): a 15 beszúrás 90 szavából 75 ismert alak, nélkülük az arány a régi |
| `c` | `bdb_igehely:M5=5890-905be0e0` | szórendsorok, amelyekre a Macula egy versen belül nem ad szomszédpárt; a tanú a Sefaria-BDB és az idézett vers; a Macula ellen szóló 179 pár egyenként átnézve, mind jó |
| `jel` | `ki23_7:M5=3-b1143e29` | H3334/4, a két tanús kivételcsere három táblában |
| `jel` | `ki23_7j:M5=18-dbdcc849` | a jel új helye miatt a mérő más szópárt lát; szórend nem változik: a 17 387 csere egyike sem változtat betűsort (mind megmérve). Nyolc szó, 2–3 táblában: H3053, H5704, H6083, H6419, H6605, H6677, H7218, és a H3334 (a kivételcsere) |
| `jel` | `ki23_7k:M5=2-e712ba57` | a jellista két helye (H5704/5, H6605/3) a „[…]” jel mellett; betűsort a 293 csere sem változtat |
| `ismert` | `ismert_szotar:M1=1-dd893833` | a H8034/9 hivatkozása Ézs 56:5 helyett a helyes Ézs 56:6 |
VEG_PAROK

**Az `adatok`, az `ismert`, a `jeloles` és a `proza` lépésnek nincs sora, mert ott a minőségőrnek még nincs mérése:** a két régi lépés beírt állapotán a `rogzit` futásának a próbákból nincs nyoma (helye a fenti VEG_PAROK), a nyolcadik lista valós beírásán pedig még nem futott (a lap-fele a `proza` lépésben ír egy mért táblát, a `kapcsolatok.tsv`-t). A hiány tehát nem azt jelenti, hogy nem lesz pár. A száraz menet `rogzit` hívása a meg nem nevezett bukást kész párként írja ki, és a `szaraz_menet.sh` a `munka/parok_uj.tsv`-be gyűjti (a lánc próbaértékkel megy tovább; ez nem jóváhagyás); az új sor indokkal, `-` jóváhagyással kerül az `elfogadas.tsv`-be. Az `a`–`jel` hat párját is a kapitány hagyja jóvá, a száraz menet után.

Ami nem elfogadással, hanem naplósorral záródik: a B hat fej-címkéje, az átváltás 233 sorából a más lánc által nem fedettek, a kézi szakaszcím, a jelölés újragenerált sorai (`kieg_ir.py`). A szkript csak a megnevezett táblában ír naplósort, és más naplózatlan változásnál megáll.

## 5. Idő
Egy `rogzit` az `elo` és az `a` lépésben 190–250 mp, 1,7 GB memória. A C után hosszabb, mert a rögzített átemelt naplót minden méréskor visszajátssza a későbbi láncokkal együtt: a C lépés végén kb. 10, a jel-lépésén kb. 21 perc (két mérés egyszerre). Az `alap.tsv` 0,4 MB lesz, mert az elfogadott bukások szövegét is őrzi.

## 6. Mérve eldobható klónon
- A 2. pont parancsa a `99f624faf` klónján: 0-s kód, 241 mp; pár nélkül, ill. nem bukó pár megnevezésével 1-es kód, az alapfájl nem változott.
- A naplómappák utáni második `rogzit` elfogadás nélkül: 0-s kód, 218 mp.
- Az A lépés végigvitele: minta nélkül megállt (10-es kód, „150 / 150 sor vár ítéletre”); próbaítélettel, egyetlen elfogadott párral a `rogzit` 0-s kódú, 239 mp. A próbaítélet nem ítélet: az éles menetben friss Opus adja.
- A `minta_mind.py` hat A-mintája bájtra azonos a láncanként sorsoltakkal; 173 mp a 358 helyett.
