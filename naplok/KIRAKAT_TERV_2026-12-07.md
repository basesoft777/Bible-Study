# A Biblialex kirakata: terv (2026-12-07)

**Lelet:** a két saját Károli–Strong szóillesztés (Zenodo, CC BY 4.0) és a magyar BDB (8 099 Strong) és Thayer (5 426 Strong) ma sehol nem látszik a Biblialex nevéhez kötve. A kirakat ezt pótolja, olvasó nélkül, a generátor mellett: kb. **25–41 session-óra, kb. 3–8 USD** (becslés, `manual`). Benne van a BDB/Thayer-adatjavítás maradéka, a szabályos jelentéspont-javítás (mérve: héber 49,8 → 64,1%, görög 47,5 → 84,8%), a görög glossza magyarul és két teljes fejezet szakasz-nézetben (Jónás 1 a BDB-vel, Máté 12 a Thayerrel).

**Állapot: terv, nem indult.** A szerkesztő, 2026-12-07: „mentsük egyenlőre tervként de részletekkel”. Az indításhoz két szerkesztői szó kell (7. pont).

*Az integrátor (local_52ae495f, `claude-opus-5-5`, kért: Opus high) terve a szerkesztővel folytatott 2026-12-07-i egyeztetés alapján. Proveniencia: a mért arányok `naplok/PLUSZ_FELMERES_HEBER_GOROG_2026-12-06.md` „Hová jutunk” táblája (scope=ÓSZ/ÚSZ minden szó | forras=`naplok/plusz_felmeres_2026-12-06/plusz_meres2.py` | ts=2026-12-06); a #998 maradéka a PR leírásából és az ágon álló `naplok/F081_atado_6.md`-ből; a glossza-hiány `NYITOTT_FELADATOK.md` N177 (ts=2026-11-12); a Thayer-munkák óraszáma `naplok/THAYER_KIADVANY_ALLAPOT.md` 6.; minden más óraszám és a glossza ára becslés (`manual`). Kódot, adatot, döntéssort nem írtam.*

## 1. A szerkesztő szavai (2026-12-07, szó szerint, sorrendben)

- „A fő van két saját strongos károli ami saját munka, ráadásul nyilt licenszként közzé téve , van bdb és thayer forditás - amiból mi semmi nem mutatunk a "márkánkhoz" kötve. Más meg nyugodtan felhasználhatja a strong párositást. vagyis még fent sem vagyunk a a térképen”
- „ez már az 1.1?”; „az 1.0 adatot nem lehet változtatni?”
- „kellene egy rész a thayerre is”
- „egy teljes rész kellene mindkettőből. bemene még a bdb-thayer adatjavitás, és a rövid párosítás javitás és a görög glosza. igy hogy fest?”
- A „rövid párosítás javítás” pontosítása (a pluszfelmérés artifactjából idézve): „Csak szabállyal (nyelvtani szavak külön; a YHWH-fordulatok, mint a „Seregek Ura”; az „és lőn” alak) 0 USD, kb. 2,6 óra héber 49,8 → 64,1%, görög 47,5 → 84,8%”
- „egy korábbi verzióban az is volt hogy a gyakori szavakra meg rövid glosza áll”
- „mentsük egyenlőre tervként de részletekkel”

## 2. A cél és a haszon

- **Megtalálhatóság a márka alatt:** a biblialex.org-on egy oldal mondja meg, mi a Biblialex, és innen tölthető le a két szóillesztés a kötelező hivatkozási sorral. Aki a CC BY-os adatot használja, a Biblialexre hivatkozik.
- **A fordításunk látszik, de nem adjuk oda:** két teljes fejezet szavanként, magyar BDB-, ill. Thayer-jelentéssel; a teljes szótár nem nyilvános (a minta egy részlet, DT976 szelleme szerint).
- **A kötet (PDF) kirakata is:** a Jónás 1 a Jónás-kötet ingyenes mintája lehet.
- **Az olvasó nem változik:** a kirakat statikus oldal, nem az olvasó része; az olvasó a karcsú ajánlás (`naplok/OLVASO_KARCSU_AJANLAS_2026-12-07.md`) szerint jön.

## 3. A lépések

### K1. A BDB- és Thayer-adatjavítás maradéka (10–16 session-óra, 0 USD)

Az alap a draft #998 (F0.81 D; megállítva 2026-12-03-án a szerkesztő szavára) és az ágon álló átadó. A Batch nem kell; a javítás kézzel, a javítótáblán át (B78, `adat/szotar_hu_javitas.tsv`), mintaolvasás után, a DT995 szerint (igazolatlan beszúrás nem marad; az integrátor döntése, 2026-12-03).

| # | tétel | becslés |
|---|---|---|
| K1.1 | A #998 frissítése a main-re, zöld CI, merge | 0,5–1 óra (Sonnet) |
| K1.2 | A 46 fordítási hiba és az 52 „eltér a forrástól” szakasz kézi mintaolvasása és javítása (`naplok/F0.81_D_zarojel_besorolas.tsv`) | 3–5 óra |
| K1.3 | N258 (2): a `bdb_jp_sefaria.tsv` két sora; a Sefaria-gyorsítótár (`D:\pardes_tanu`) a helyi gépen van, ezért helyben fut (`bdb_sefaria_tanu.py tabla --ts 2026-11-16`) | 0,5 óra |
| K1.4 | N257 (1) H4673 („biztos”, `bdb_vers_jelentes.py`); H7969 („20 32Ki 12:7”); H1788 sz3 magyar szakasz-megfeleltetése | 1–2 óra |
| K1.5 | Filemon/Júdás hivatkozás-feldolgozás (Thayer) | kb. 2 óra |
| K1.6 | Thayer-terminológia egységesítése (v1–v5 sorok, gépi csere, ahol szabály van) | kb. 3 óra |
| K1.7 | Fogyasztók: minden olvasó (bdb/thayer vers-jelentés, szótár-kártya, kötet) az új táblát olvassa; a nyersjel-mérés újra | 1–2 óra |

Kész, ha: a nyersjel-mérés (`eszkozok/nyersjel_meres.py`) nem romlik, a 98 sor mind javítva vagy egy sor indokkal elvetve, a #998 bent.

### K2. Szabályos jelentéspont-javítás (kb. 2,6 session-óra, 0 USD)

A pluszfelmérés H1 + G1 lépése és két szabály (`PLUSZ_FELMERES_HEBER_GOROG_2026-12-06.md` 3–4.):
- **Nyelvtani szavak külön:** a 16 héber (H0853, H0413, H5921, H0834, H3588, H3808, H3605, H4480, H5973, H0854, H0518, H3651, H1571, H0408, H2009, H6440) és a 28 görög funkciószó nyelvtani szerepet és rövid glosszát kap, nem „közelítő” pontot. Határeset: a *kōl* és a *lōʾ* (a lista javaslat; a gazda dönti el, és a jelentésébe írja).
- **YHWH-fordulatok:** a H3068 a szomszédos szó szerint a BDB fordulat-pontjára kerül (pl. „Seregek Ura”, „az Úr angyala”).
- **Az „és lőn” alak:** a narratív *wayhî* (H1961) szabállyal leválik.

Mérve (2026-12-06): a vershez illő jelentést vagy nyelvtani szerepet kapó szavak aránya héberül 49,8 → **64,1%**, görögül 47,5 → **84,8%**. **A Károli–Strong párosításhoz nem nyúl** (a vers–jelentéspont rétegen dolgozik), ezért a DT997-tel (a párosítás a JOHD-beküldésig nem változik) nem ütközik.

### K3. A görög glossza magyarul (2–4 session-óra, kb. 3–8 USD)

- **Hiány (N177):** a görög szó alapjelentése 5 334 Strong-számon angol; magyarul 269 kész (a héber mind a 8 718 kész, `glosszak_heber_hu`).
- **Mód:** a héber glossza-fordítás (F121, #140) mintája, Batch API-kereten, nem a heti kereten (a szerkesztő, 2026-12-03, a BDB/Thayer-maradék megállításakor: „megállitjuk , azt gondoltam a batch keretet fogysztja majd nem a hetit”). Az ár a Thayer-fordítás mért 112,59 USD-jából, a rövid szöveg arányában becsülve; mérés nincs.
- **Kapu:** minden sor proveniencia-sorral (`scope | forras | ts`); a terminológia a Thayer-fordítás szójegyzékéhez igazodik; mintaolvasás 50 soron.
- **Fogyasztók:** a szókártya, a kötet görög ága és a kirakat az új táblát olvassa (K1.7 mintájára ellenőrizve).
- **Fizetős fordítás:** az `IRANY.md` „Rád vár” sora szerint a görög rövid jelentések fordítása a szerkesztő döntésére vár; ez a terv ezt kéri (7. pont).

### K4. A kirakat (10–18 session-óra, 0 USD)

**Hely:** a biblialex.org kezdőlapja (statikus HTML a VPS nginx-én, a Cloudflare mögött); az átirányítás beállítása a szerkesztő lépése (`IRANY.md` „Rád vár”).

**Tartalom:**
1. Rövid bemutatkozás: mi a Biblialex (saját kereszthivatkozás-rendszer, motívumlexikon; a nyilvános szóhasználat: nincs „termék”, a név Biblialex, a PaRDeS nem név).
2. **A két szóillesztés letöltése** a Zenodo-DOI-val (Károli 1908 – Strong és modernizált Károli – Strong, DT863), és a kötelező hivatkozási sor: „Biblialex, Károli–Strong szóillesztés, DOI …”.
3. **Jónás 1 szakasz-nézetben** (BDB) és **Máté 12 szakasz-nézetben** (Thayer; benne a 38–41. vers, Jónás jele, így a két minta egymásra utal).
4. Forrás- és licencsor minden blokk alatt (a mai blokk-regiszter mintájára).

**Szavanként a sorrend:**
1. Ha a szótár ezt a verset egy jelentéspont alatt idézi, vagy a szócikknek egy pontja van: az a pont áll ott.
2. Ha nyelvtani szó: a nyelvtani szerepe.
3. Minden más szónál (nagyrészt a gyakori szavak): a **rövid glossza**, „rövid jelentés” jelöléssel, hogy ne keverhető össze a versre szóló ponttal; a teljes szócikk egy kattintásra. Ahol magyar nincs: „angol eredeti” jelölés (DT991).

Indok a 3. sorra: a közelítő szavak 80,2%-a (héber), ill. 93,3%-a (görög) a 100 leggyakoribb Strong-számra esik (pluszfelmérés 2.1); a #900 ritka-szavas kötete és az olvasóterv 2.2-es sora ugyanezt a rendet követi. Az arányt ezzel a szabállyal még nem mértük: a K4 építése megméri (kb. 0,5 óra), a szám nem kerül az oldalra.

**Kapuk:** a kirakat minden szavának van a fenti három közül egy (üres sor nem marad); a forrássor minden blokk alatt; fizetős blokk-azonosító nem kerül az oldalra; a két fejezet versszáma a Károli-számozás szerint, a versmegfeleltető táblával (`konkordancia/Karoli_versmegfeleltetes.tsv`; a Jónás 1 a Károliban 16 vers, mint a héberben, a KJV 1:17-e a Károliban 2:1).

**Gép:** helyi gép, lapgenerálás nélkül; a gép sorát nem foglalja.

### K5. A Biblialex név az 1.0 Zenodo-rekordján (kb. 0,5 óra előkészítés; a szerkesztő lépése)

- A Zenodón a közzétett fájl nem változtatható, a metaadat igen, új verzió és új DOI nélkül: a cím és a leírás a Biblialex névvel, a kapcsolódó linkek közé a biblialex.org. A Zenodo a hivatkozási javaslatot a metaadatból képezi.
- A csomag belsejében lévő hivatkozási sor és README a régi marad; ezek az 1.1-gyel frissülnek, amely a validáció után megy ki (DT997). A Biblialex név külön verziót nem kap.
- Az integrátor előkészíti a beírandó címet, leírást és linket; a szerkesztő a saját fiókjából írja be (külső közlés).

## 4. Sorrend és szálak

K1 → K2 → K3 → K4; a K5 bármikor, a szerkesztő idejében.
- A K1 és a K3 más táblát ír (a K1 a BDB/Thayer javítótábláit, a K3 a `forditasok` görög glosszasorait), de a fogyasztók ellenőrzése közös, ezért egymás után mennek, egy vagy két sessionben (Opus tervez, Sonnet ír).
- A K2 a vers–jelentéspont réteget írja, amelyet a K4 olvas: a K4 előtt.
- Szál: a generátor mellett a második (az `IRANY.md` legfeljebb 2 szála); lapgen-osztályú futás nincs.

## 5. Ami nem része

| nem része | miért |
|---|---|
| A gépi besorolás (H2/G2, kb. 90–100 + 20–30 USD; héber kb. 94–96%, görög kb. 97%) | a kirakathoz a 3. szabály (rövid glossza) elég; a teljes vers nézethez később, a szerkesztő pénzügyi döntésével |
| A szócikk nélküli szavak pótlása (H3/G3, 3,4 + 1,7 óra) | csak ha a két fejezeten hiány látszik: a héber szavak 2,8%-ának nincs BDB-szócikke (pl. H5921 *ʿal*); a K4 kapuja megmutatja |
| Szövegváltozat a vers nézetben (G4) | a szakasz-nézet második köre, ha a szerkesztő kéri |
| Az olvasó | `naplok/OLVASO_KARCSU_AJANLAS_2026-12-07.md` |
| A repóbeli teljes névcsere (N220) | a próbalap után (DT1050); a kirakat csak a saját oldalán és a Zenodo-metaadatban használja a nevet |

## 6. Ár összesen

| lépés | session-óra | pénz |
|---|---|---|
| K1 BDB/Thayer-adatjavítás | 10–16 | 0 USD |
| K2 szabályos jelentéspont-javítás | kb. 2,6 | 0 USD |
| K3 görög glossza | 2–4 | kb. 3–8 USD |
| K4 kirakat | 10–18 | 0 USD |
| K5 Zenodo-metaadat | kb. 0,5 (előkészítés) | 0 USD |
| **együtt** | **kb. 25–41** | **kb. 3–8 USD** |

A szerkesztő ideje: a két döntés, a K5 beírása (kb. fél óra), a kirakat átnézése (kb. 1 óra).

## 7. Ami az indításhoz kell (a szerkesztőé)

1. **Kivétel az `IRANY.md` sorából** („az ANTROP-001 próbalapig csak a generátor fut”, DT1004): a kirakat a generátor mellett, második szálként.
2. **A görög glossza fizetős fordítása** (N177; kb. 3–8 USD, Batch).

A K5 a szerkesztő saját lépése, bármikor.

## 8. Kockázat és amit nem mértem

- A K1 óraszáma a kézi mintaolvasáson múlik (98 sor); a #998 átadója ennél pontosabb számot nem ad.
- A glossza ára becslés; a K3 első lépése egy 100 soros próba, a valós árral.
- A rövid glossza a görögben a K3 nélkül angol lenne: a K4 a K3-ra épül.
- A kirakat a mai adatból épül; ha a kötet verssorrendes generátora addig elkészül, a K4 arra ül, és rövidebb.
