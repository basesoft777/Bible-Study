# A Fable-tanácsadó válasza: a statikus olvasó terve

*Fable 5.2 (claude-fable-5-2), alügynökként, 2026-11-30; csak olvasott. A szerkesztő kérdése: „akkor a saját lap gyásunk sem sok lépés?”, „küld át fablebe m,it javasol?”. proveniencia: scope=a menetfájl, a két statikus felmérés, a lassúságmérés, az architektúra-vélemény, `export.py`, `oldalak.py`, `alkalmazas.py` 140–230, `sablonok/alap.html`, `sablonok/fejezet.html`, `statikus/olvaso.js`, `IRANY.md` | forras=repó, `claude/integrator-1130-ejjel-53e2c3` @ b5b5e63a | ts=2026-11-30. Saját mérés nem futott; minden óraszám becslés (`manual`). Vélemény, nem döntés.*

**Legfontosabb javaslat:** a statikus gyártót ne a mai olvasóra építsük meg most, hanem az újraírás 2. lépésében; előtte egy rövid, csak mérő próbaépítés döntse el a nyitott számokat. A „2,5–4 óra” a vázra igaz, a kész, kitehető statikus olvasóra nem.

## Tényleg ennyi-e a lépés?

Az öt lépés helyes, a váz (URL-lista, párhuzamos író, nginx `try_files`) belefér a 2,5–4 órába; a projekt ×1,7-es szorzójával 4–7 óra, és a lenti hiányokkal is ennyi várható. Ami hiányzik:
- **A kattintás élő marad (a legnagyobb hiány).** A fejezetlap minden szava `/<könyv>/<fej>/<vers>?szo=…&ful=szo` címre mutat, a kliens `/r/szo/` és `/r/vers/` töredéket kér (`olvaso.js`); melegen 125–234 ms, hidegen a szó-lapé 9–10 s. A statikus lap így csak az első megnyitást gyorsítja, a szóra koppintást nem: a töredékeket is ki kell írni, vagy a Flask mögé DB-előolvasás és az N230–N232 indexek kellenek.
- **A „bájtra azonos” kapu így nem megy át:** az élő lap láblécében ág, commit és figyelmeztetés áll (`alap.html` 146), az exportban a `lablec` `None`; az `export.py` alapértelmezése a `belso` kiadás (szintváltóval, tervező móddal). A kapu azonos kiadáson, lábléc nélkül hasonlítson, vagy normalizáljon.
- **Hivatkozás-ellenőrzés:** kapu, amely a kimenet minden belső hivatkozását fájlra vagy élő útvonalra oldja fel; többet ér a bájtazonosságnál.
- **Fejlécek:** a CSP-t, a `nosniff`-ot és a `Referrer-Policy`-t ma a Flask teszi rá (`alkalmazas.py` 200–205); statikus fájlnál az nginxnek kell, különben csendben eltűnnek.
- **404:** hibrid kiszolgálásnál a Flask adja, de a nem létező címek hideg DB-t érnek; egy előre kiírt hibalap az nginxben olcsó.
- **Újraépítés adatváltozáskor:** laponkénti növekmény nem javasolt. A mai gyorsítótár-kulcs (DB-kulcs, sablon- és kódverzió, arculat-hash) legyen az építés jegyzéke: ha változik, teljes újraépítés új könyvtárba, majd atomi csere, az előző megtartásával. A 8 folyamatos építés ütközik az „egyszerre egy nehéz futás” szabállyal; memóriaigénye nem mért.
- **Gyorsítótár-ürítés:** a HTML rövid lejáratot kapjon, a `/statikus/*` fájlok tartalomhasht a nevükben (ma `no-cache`), telepítéskor egy teljes Cloudflare-ürítés.
- **Telepítés:** nincs leírva, hol épül (helyben és másolás, vagy a VPS-en), az előtömörítés (`gzip_static`-hoz `.gz` fájl kell) és a helyigény (kb. 1,2 GB nyers, vers-lapokkal a többszöröse).
- **Lapszám:** a második felmérés 13 525 szó-lapot ír, a mérés 14 347-et; az URL-lista kapuja előtt tisztázandó.

## Sorrend

Csak az újraírásban: nincs kinek gyorsítani (az olvasó nincs kint a VPS-en, melegen 25–275 ms); a „sablonfüggetlen gépezet” csak félig igaz (az író és a kapu váza átvihető, a nehezebb fele — réteg, paraméterek, töredékek, vers-címek — a mai sablonokhoz és URL-sémához kötődik, a navigációt pedig nulláról írjuk); az IRÁNY szerint ez nem „nagyon indokolt”. **Most egy dolgot érdemes:** egy 5000 lapos, repón kívüli próbaépítést a meglévő `export.py`-val (kb. 1 óra), amely megméri az építési időt, a memóriát és a helyigényt.

## A három nyitott kérdés

- **Vers-lap: fejezet + horgony, külön lap nélkül.** A vers-cím ma a teljes fejezetlapot adja nyitott panellel, tehát 31 102 fejezetméretű fájl lenne (becslés: 2–3 GB nyers, +1,7 óra építés). A cím maradjon stabil: az nginx a fejezetfájlt adja, a panelt a kliens nyitja; ára, hogy JavaScript nélkül a vers-panel nem nyílik. Hogy a panel tartalma statikus töredék vagy élő, a töredék tömörített mérete és a vers-megnyitások aránya dönti el (egyik sincs mérve).
- **Interlineáris kapcsoló: a böngészőben, de nem a mai lapon.** Az `il` réteg ma más HTML-t és plusz lekérdezéseket jelent. Az újraírásban a csempék adata fejezetenként külön statikus fájl, amelyet a kapcsoló tölt be; a választás `localStorage`-ban, süti és `Vary: Cookie` nélkül. Ha a mai olvasót fagyasztanánk, az `il` maradjon élő.
- **Cloudflare + nginx átmenetnek: most nem.** Nincs kint mit gyorsítani; a VPS-re kerüléskor viszont az nginx lemezgyorsítótára és a tömörítés olcsó és hasznos.

## Fizetős blokk és mélység

- Fájlba kerülhet minden, ami az ingyenes szinten látszik (Károli, navigáció, alapszótár), mindhárom mélységgel; a mélység a böngészőben csak rejt és mutat, a túl nagy „teljes” külön statikus töredékből töltődik.
- Fájlba nem kerülhet semmilyen fizetős tartalom, rejtve, JSON-ban vagy megjegyzésben sem: a helyén azonosítós helyőrző, a tartalmat az API adja jogosultság-ellenőrzés után, `private, no-store` fejléccel.
- Az építés rögzítetten a nyilvános szinten és kiadáson fusson, ne a `belso`-n (a meglévő `_latszik` szűrés megoldja, ha a szint jó).
- Kapu: a kimenetben a fizetős blokkok azonosítóit keresse; találatnál az építés álljon meg.
- Előfeltétel: a mélység csak akkor lehet tisztán megjelenítés, ha a jogosultság határa blokkhatárra esik; ezt a tervezőtábla kitöltése dönti el.

## Gyorsabb vagy olcsóbb út

- A mért baj a hideg lemezolvasás, nem a lapgyártás; a VPS-en két olcsó lépés nagyrészt elviszi: a DB előolvasása induláskor (1,18 GB, elég memória kell hozzá) és az N230–N232 indexek (a meleg időt harmadára-felére). Becslés 1–2 óra; a megmaradó élő útvonalaknak amúgy is kell.
- Előmelegített nginx lemezgyorsítótár: az URL-listát bejáró előmelegítővel közel ugyanazt adja, mint a fagyasztás, a paraméteres változatokat is kezeli; az offline csomaghoz és statikus tárhelyhez viszont nem ad fájlokat, ezért csak átmenet.
- Olcsóbb kész eszköz nincs; a második felmérés következtetése (saját író a meglévő lapgyárra) megáll.

| Nyitott kérdés | Mi döntené el |
|---|---|
| építési idő, memória, helyigény | az 5000 lapos próbaépítés |
| statikus fájl kiszolgálási ideje valódi hálón | mérés a VPS-en |
| szóra koppintás és vers-megnyitás aránya | forgalmi adat; kiadás előtt nem mérhető |
| hideg idő a VPS lemezén | a mai hideg szám WSL-vendégben készült, nem valódi hideg SSD-olvasás |

## Javaslattábla (F255)

*Az F255 illesztette be, a fenti szöveg változatlan; az állapot forrása a repó (origin/main 65f4080f), a bizonyíték nélküli és a bizonytalan sor `N-F255a`: döntésre vár; lista: `naplok/F255_fable_javaslatok_bizonyitek_nelkul.md`.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot | bizonyíték |
| --- | --- | --- | --- |
| S1 | A statikus gyártó ne most, a mai olvasóra épüljön, hanem az újraírás 2. lépésében. | lezárva: 03ce66a6 (halasztva az újraírásba) | `naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md` 37. sor; IRANY „Rád vár” |
| S2 | Most egy 5000 lapos, repón kívüli próbaépítés mérje az építési időt, a memóriát és a helyigényt. | DT1007 (nyitva hagyva) | DT1007: „az 5 000 lapos próba dönti el”; 03ce66a6 |
| S3 | A szóra koppintás is legyen gyors: a töredékek is kiíródnak, vagy DB-előolvasás és indexek kellenek. | N-F255a (S3) | bizonytalan: a DT1007 a panelt a kliensbe teszi, a töredék sorsa nyitott |
| S4 | A „bájtra azonos” kapu azonos kiadáson, lábléc nélkül hasonlítson, vagy normalizáljon. | N-F255a (S4) | nincs bizonyíték |
| S5 | Kapu oldja fel a kimenet minden belső hivatkozását fájlra vagy élő útvonalra. | N-F255a (S5) | nincs bizonyíték |
| S6 | Az nginx tegye rá a biztonsági fejléceket, és legyen előre kiírt 404-lap. | N-F255a (S6) | nincs bizonyíték |
| S7 | Adatváltozáskor teljes újraépítés új könyvtárba, atomi cserével, nem laponkénti növekmény. | N-F255a (S7) | bizonytalan: a DT1007 építéskulcsa csak részben fedi |
| S8 | Rövid HTML-lejárat, tartalomhash a statikus fájlnevekben, telepítéskor teljes Cloudflare-ürítés. | N-F255a (S8) | nincs bizonyíték |
| S9 | A telepítés legyen leírva: hol épül, előtömörítés, helyigény. | N-F255a (S9) | nincs bizonyíték |
| S10 | Az URL-lista kapuja előtt tisztázandó a szó-lapok száma (13 525 vagy 14 347). | N-F255a (S10) | bizonytalan: az eltérést senki nem oldotta fel |
| S11 | Nincs külön vers-lap: fejezetfájl + horgony, a panelt a kliens nyitja. | DT1007 (3) | DT1007: „a szó- és verspanel a böngészőben nyílik” |
| S12 | Az interlineáris réteg külön statikus fájl, a választás `localStorage`-ban, süti nélkül. | N-F255a (S12) | bizonytalan: a DT1007 csak a sütimentességet fedi |
| S13 | Cloudflare + nginx átmenetnek most ne; csak a VPS-re kerüléskor. | N-F255a (S13) | nincs bizonyíték |
| S14 | Fizetős tartalom semmilyen formában nem kerülhet fájlba; az API adja jogosultság-ellenőrzés után. | DT1007 (4) | DT1007: „a fizetős blokk csak az API-ból jön” |
| S15 | Az építés nyilvános szinten fusson, és kapu keresse a kimenetben a fizetős blokkok azonosítóit. | N-F255a (S15) | nincs bizonyíték |
| S16 | Előfeltétel: a jogosultság határa essen blokkhatárra (a tervezőtábla dönti el). | N-F255a (S16) | nincs bizonyíték |
| S17 | A VPS-en DB-előolvasás és az N230–N232 indexek; előmelegített nginx-gyorsítótár átmenetként. | N230, N232; az nginx-rész: N-F255a (S17) | N-F76n, N230–N232 (régebbiek a válasznál); az nginx-részre nincs bizonyíték |
<!-- /JAVASLAT-MUTATO -->
