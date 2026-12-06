# F269 — kérdések az integrátornak (241 Z20, 1. kör)

*A tervező gazda (claude-opus-5-5), ág: `claude/f269-hibafajta1`. Út: `naplok/F241_IRANYITAS.md` „Kérdés a gazdától”; a választ a „Nyitott kérdések” táblában várom, a main-en. A lapok: a gyors próba kimenete a VPS-en (`~/.pardes/f269/alap` = a main 3bbc9f9a, `~/.pardes/f269/uj` = az ág), proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py --osszevet | ts=2026-12-06`.*

## F241-K2 — a javított lapszöveg jóváhagyása (a brief ⛔ 4. pontja) · `var`

**Kérdés:** jóváhagyod-e a három javított hibafajta új lapszövegét? Új sablonmondat nincs, a jóváhagyott mondatok szövege változatlan; a lapon csak az alábbi helyek változnak.

1. **HF01** (`e2.jelentes.cimke`, TEREMT-001, 2. Előfordulások, 14 sor: a Z19 13 helye és az Ez 26:19). A címke nélküli BDB-szakasz glosszájából elmarad a záró vonatkozó mellékmondat, mert az a szakasz első példájának (Ez 26:19) leírása, nem a jelentésé.
   - régi: `| 2Móz 15:5 | hullámok — … | (mély) tenger, amely elborítja Tírust · 2 | …`
   - új: `| 2Móz 15:5 | hullámok — … | (mély) tenger · 2 | …`
   - A szabály: ha a maradék üres, vagy csak egy „-ról/-ről” végű szó, a cella a meglévő `e2.jelentes.nincs_cimke` mondatra esik; a három lapon ilyen nincs. A jóváhagyott (B16) címke, pl. „a megművelt föld, amely táplál”, nem változik.
2. **HF02** (`k3.miert.teljesseg.halo.csoport`, `k3.miert.teljesseg.csoport`; 3. Kizárt). A csoportsor helye eddig a döntésnapló-sor igehelye volt, az adat szerint „a blokk egy verse”, gyakorlatilag a szövegként első tag. Mostantól a csoport bibliai sorrend szerinti első verse áll ott, így a jóváhagyott „… versből itt csak az első szerepel” mondat igaz. Érintett sorok: HAMART-001 20, TEREMT-001 8, ISTENTISZT-001 0.
   - régi: `| 1Kir 1:52 | (k) a közös ok alapján kizárt 571 versből itt csak az első szerepel | …`
   - új: `| 1Móz 2:17 | (a) a közös ok alapján kizárt 571 versből itt csak az első szerepel | …`
   - Mellékhatás: a tábla kánoni rendben áll, ezért a sorok helye és a lábjegyzetbetűk (a), (b), … sorrendje is változik. A HAMART 130 táblasora így tér el, a szövegük betűjelen és helyen túl változatlan.
3. **HF113** (`d13.egyen.torzs`, 1. Döntési út „Mi esett ki”; HAMART 18 lista, ISTENTISZT 5). Csak a sorrend változik, bibliaira:
   - régi: `Versek: Jób 14:1, Jób 21:17, Jób 5:6, Jób 5:7, Préd 1:13, Préd 1:14, Préd 1:2, …, Zsolt 127:2, Zsolt 90:7, Zsolt 90:9.`
   - új: `Versek: Jób 5:6, Jób 5:7, Jób 14:1, Jób 21:17, Zsolt 90:7, Zsolt 90:9, Zsolt 127:2, Préd 1:2, Préd 1:3, Préd 1:13, …`

## F241-K3 — a Siralmak „Sir” rövidítése az adatban (HF130) · `var`

**Kérdés:** a HAMART-001 adatában a Siralmak könyve „Sir” rövidítéssel áll a normalizáló tábla „JSir” alakja helyett. Javíttassuk az adatot (javaslat), vagy maradjon a mai állapot, amelyben a hely a tábla végére kerül, és az új `IGEHELY_KONYV` kapu jelez?

- A lapon (HAMART-001, 3. Kizárt): `| Sir 3:47 |` és `| Sir 2:8 |` a Jelenések után, fordított rendben; az 1.3-as „fizikai pusztítás” verslistájában „… Jer 51:25, Sir 2:8”. Az `IGEHELY_KONYV` 3 találata a javított lapon ez a három hely; a többi két lapon 0.
- Az ok: `adat/jeloltek.tsv` 2 sora (HAMART-001 `Sir 3:47`, `Sir 2:8`; ugyanitt 1 sor `JSir` alakkal), és az F123 csoportlisták (B06): `naplok/F123_teljesseg_HAMART-001_blokkok.tsv` 13, `…ANTROP-001…` 12, `…ISTENTISZT-001…` 8, `…ALVIL-001…` 3 sor „Sir”. A tartalom a Siralmaké (H7612 csak JSir 3:47-ben áll; a JSir 2:8 a gyászoló föld helye, `LXX_kivonat_Siralmak` forrással).
- A generátor nem javíthatja: a „Sir” a normalizáló táblában nem forrás-alak, és nem is lehet az, mert a Thayer-adatban (`adat/thayer_vers_jelentes.tsv`, 18 sor) a „Sir” Sirák könyve lehet. Kódbeli álnév tilos (GK-17).
- **Javaslat:** külön, kis adat-PR: a `jeloltek.tsv` 2 sorában és a négy F123-listában a „Sir” „JSir”-re cserélve (gépies csere, a sorok száma előtte és utána mérve), utána a gyors próba. A határ a tiéd, mert a `naplok/` F123-listái egy lezárt feladat kimenetei.
