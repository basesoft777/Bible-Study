# D20 — THAYER-ZAROJEL-SZETES (177) és BDB-ZAROJEL (598): gépi osztályozás és gyökér-javítási pont

scope=folt_szamlalo --ok THAYER-ZAROJEL-SZETES / BDB-ZAROJEL, teljes adat (adat/forditasok.tsv, adat/bdb_szakasz_hu.tsv, adat/bdb_szakaszok.tsv, B78 cseréivel) | forras=saját elemző szkriptek (scratchpad: elemzes.py, fb2.py, th2.py, th3.py, d.py), a számláló importjával | ts=2026-12-12

Mérés: a számláló 177 és 598 (a futás megerősítette). A repóban semmi nem módosult.

## 1. THAYER-ZAROJEL-SZETES (177 találat, 147 `sz<n>` sorban)

| Kategória | db | Kulcs-példa |
|---|---|---|
| „>” maradvány írásjel előtt (`>;` `>,` `>.`) | 173 | G4151 sz13, G1097 sz10, G0015 sz4 |
| szóköz a zárójel belső oldalán (`( x )`) | 4 | G1335 sz2 („( Sir 6:34 )”), G2317 sz2, G5101 sz9 |
| egyéb | 0 | |

Mechanizmus (mért):
- A „>” mind a 173 esetben az **angol forrásban is megvan** (thayer_szakaszok.tsv: 344 „>” és 0 „<”). A nyers `konkordancia/lexikonok_nyers/Thayer.lexicon`-ban is „…Act 22:5</ref>,24> Rec.” áll: a nyitó „<” a digitalizálásban/HTML-kezelésben elveszett, a záró „>” maradt. Tehát **nyers forrás-jelenség**, nem fordítási hiba; a fordítás szó szerint átvitte. A nyitó jel helye a forrásból nem állítható vissza determinisztikusan.
- A 4 „( x )” az angol forrásban is szóközös (forrás); a fordítás megtartotta.
- A 177-ből nincs fordítási eredetű.
- Mellékleletek: a „>” összesen 342 db a magyarban, ebből 173 áll írásjel előtt (a számláló csak ezt fogja); a maradék 169 „>” (pl. „Act 22:5,24> Rec.”, szóköz előtt) ugyanennek a jelenségnek a számlálón kívüli példája.
- A számláló nem fogja a Thayer-sorok általános zárójel-párosságát: 487 Thayer-Strongon páratlan a szócikk-szintű zárójel (578 sz-sor); ebből 17 Strong angol oldala kiegyensúlyozott (fordítási veszteség), pl. G4151, G2281, G2192, G3779, G0599. Az ANTROP-001 lapon két ilyen helyen látszik (434. és 577. sor: G4151 sz6, G5590 sz8 szövege). Ez nem a 177 része; külön okként kellene felvenni.

## 2. BDB-ZAROJEL (598 Strong)

A számláló szócikk-szinten mér (a Strong szakaszai sorszám szerint összefűzve), ezért a **(a) szakaszhatár-vágás eleve 0 a 598-ban**: 267 Strongnak van olyan szakasza, amely külön páratlan, de a szócikk szintjén kiegyensúlyozott, ezek nem szerepelnek a találatok között (pl. H0003, H0178, H0256). A szakaszoló (bont.py) tehát nem okolható a 598-ért.

Osztályozás (kölcsönösen kizáró; a sorrend: d, majd az angol `bdb_szakaszok.tsv` összevetése):

| Kategória | db | Kulcs-példa |
|---|---|---|
| (d) álpozitív: felsorolás-/utalásjel `b)` `l)` `8b)` `90)` a zárójelen belül, a jelek eltávolítása után kiegyensúlyozott | 61 | H0153 („K^§ 60, l))”), H0749 („K^§ 57 b) 7))”), H0873 („K^§ 11, 8b)]”) |
| (c) a nyers forrás is páratlan, azonos számú „(” és „)” a magyarban és az angolban | 474 | H0001, H0006, H0026, H0045, H0047 |
| (b) a magyarban hiányzik/többlet, az angol szócikk kiegyensúlyozott: fordítási veszteség | 5 | H0734, H4197, H4984, H6285, H7723 |
| (c2) a nyers is páratlan, de a magyar zárójelszáma eltér az angoltól: forrás + fordítási eltérés | 58 | H0266, H0702, H0784, H0314, H1696 |
| összesen | 598 | |

Megjegyzések:
- A (d) 61-ből 57-ben az angolban is ugyanaz az eltérés (az utalásjel a BDB nyomtatott alakja: „K^§ 57 b) 7))”), 4-ben (H2399, H4955, H5074, H6789) a magyar zárójelszáma eltér az angoltól; ezekre külön ellenőrzés kell, mielőtt a számláló szűkíthető.
- A zárójelszám-eltérés (a magyar és az angol „(”/„)” db-ja nem azonos) összesen 67 Strongon (63 nem-d + 4 d). Csak ezek lehetnek fordítási eredetűek.
- (c) bizonyított mechanizmusa (H0001): a nyers DictBDB.json-ban és a BDB.lexicon-ban a nem latin írású szó (arab, etióp) `<img src="getImage.php…">`-ként áll, és a hozzá tartozó záró „)” sehol nincs („Ethiopic <img/> Aramaic אַבָּא, — absolute…”). Az angol szakasztáblában ebből „Arabic , S…”, a magyarban „arab […]” lett. Forrás-digitalizálási veszteség; a záró zárójel helye gépileg nem állapítható meg (a „(” ~271 esetben többlet, ~134-ben a „)”).
- A mintát nem ellenőriztem minden (c) Strongra; a H0001-en kívül csak a magyar–angol zárójelszám-azonosság bizonyítja a forrás-eredetet (531 Strong: 474 + 57).

## 3. Gyökér-javítási pont

THAYER:
- Determinisztikus normalizálás elég a **4 szóközös** esetre (`\( ([^()]{1,80}) \)` → `(\1)`), és a „>” eltávolítása/jelölése is gépiesíthető, de a „>” a **nyers forrásból hiányzó „<”** párja (info-veszteség); a gyökérhely a nyers → `Thayer_teljes.tsv` konverzió, de a „<” ott nem hozható vissza, ezért a kezelés szerkesztői döntés (törölni a „>”-t? vagy „<” pótlása a hivatkozás-csoport elejére?). A szabály gépi helye a lánc végén:
  - számláló oldala: `eszkozok/folt_szamlalo.py:80-92` (`thayer_hu`, a B78 cseréivel) és `:203-207` (a regex);
  - lapgen oldala: `eszkozok/lapgen/bemenet/gerinc.py:648` (`thayer_fa`), a javítás hívása kb. a 664. sorban (`jav.javit('Thayer', …)`), `eszkozok/lapgen/bemenet/szotar_javitas.py:38-57` (`SzotarHuJavitas.javit`);
  - a B78-tábla (`adat/szotar_hu_javitas.tsv`) ma 670 Thayer- és 757 BDB-sort tartalmaz; 145 „>”-sor kézi javítása = 145+ B78-sor, sorszerű és kétszer sérülékeny (a „pontosan egyszer” kapu), ezért a **szabály a szotar_javitas.py-ba, a `javit` mellé** (mindkét helyen, a számlálóéval azonos alakkal) a gazdaságosabb. Az `adat/forditasok.tsv` egyszeri gépi átírása nem ajánlott: a DT28 és a forrástábla gyorsítótár-hash (`forras_hash`) miatt.
- Nem kérdés, hogy szűkíteni nem szabad: a „>” valódi nyers maradvány, nem álpozitív.

BDB:
- A szakaszoló nem a hiba (a): `eszkozok/bdb_jelolt/bont.py` és `hu_illeszt.py` szakaszhatára a szócikk-szintű mérést nem érinti.
- (c) 474 + (c2) 58 = 532 Strong: a forrásból hiányzó „)”/„(” pótlása Strongonként kézi (a hely a szövegből és a nyersből ítélendő), a meglévő mechanizmus: `adat/bdb_forras_javitas.tsv` `zarojel`/`javitva` sorai (ma 4 db; feldolgozás `eszkozok/bdb_rovidites.py:183-205`, `zarojel_javitasok`/`zarojel_javit`, hívás `eszkozok/lapgen/bemenet/gerinc.py:612` és `:760`; ez az angol és a magyar alakot külön sorban kezeli) vagy a B78 (`adat/szotar_hu_javitas.tsv`). Gépi, determinisztikus szabály nincs: nincs információ a pár helyéről.
- (d) 61: a számláló szűkítése csak itt védhető (utalás-/felsorolásjel a zárójelen belül, mindkét oldalon azonos); előbb a 4 eltérő számú Strong (H2399, H4955, H5074, H6789) külön ellenőrzése kell. A lapgen `nyersjel_hibak`-ja (`szotar_javitas.py:97-117`) ugyanazzal a `zarojel_hibak`-kal mér, így a szűkítést mindkét helyen azonosan kell tenni, különben a kiadási kapu megbukik.
- Újrafordítás: **nem szükséges tömegesen**. A fordítási eredetű (zárójelszám-eltérő) halmaz 67 Strong (5 tiszta fordítási veszteség: 62 `forditasok.tsv` sor; 58 vegyes: 329 sor; 4 a d-ben). Ezek B78-javító sorokkal (a hiányzó/felesleges zárójel pótlása) kezelhetők; újrafordítás csak ott kellene, ahol a szakasz mondatszerkezete sérült, ez a 67-nél nem derült ki (kézi átnézés kell; felső korlát: a 67 Strong érintett szakaszai, kb. 391 fordítási sor). Pénz-/keretkérdés tehát legfeljebb ennek a felső korlátnak a töredékénél merülne fel.

## 4. A négy előnézet (D20-generator-s8-20261212/lexikon/*_TUDOMANYOS.md)

- „( x )” alakú Thayer-minta: 0 mind a négyben.
- „>” maradvány írásjel előtt: ANTROP-001 18, HAMART-001 56, ISTENTISZT-001 20, TEREMT-001 29 (összesen 123); ez a Thayer-ok látható következménye.
- Páratlan zárójel soronként: összesen 18 jelzés, ebből 16 a lábjegyzet-/forráskolofon sortöréséből adódó álpozitív (az „UBS (…” a 76–78. sorban, a zárójel a következő sorban zár; mind a négy lapon azonos), fájl-szinten kiegyensúlyozott. Valódi páratlan: ANTROP-001 434. és 577. sor, mindkettő Thayer-eredetű (G4151 sz6, G5590 sz8; ezek a THAYER-ZAROJEL-SZETES-ben nem szerepelnek, az általános Thayer-zárójel hibához tartoznak). BDB-eredetű páratlan zárójel az előnézeteken nem látszik.
- A 18 jelzés pontos leltára: ANTROP-001: 76 nyito, 77 zaro, 77 nyito, 78 zaro, 434 nyito, 577 nyito; a másik három lapon a kolofon-sortörés 4-4 jelzése (HAMART 78–80, ISTENTISZT 78–80, TEREMT 80–82).
