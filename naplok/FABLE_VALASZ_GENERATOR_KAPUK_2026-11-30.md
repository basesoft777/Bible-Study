# A Fable-tanácsadó válasza: hova tegyünk kapukat a generátor javításában

*Fable 5.2, alügynökként, 2026-11-30; csak olvasott. A kérdés: `naplok/FABLE_KERDES_GENERATOR_KAPUK_2026-11-30.md` (a kivonatot Sonnet-alügynök gyűjtötte forrással). A szerkesztő kérdése: „a generátor javitás eddigi tapasztalatát küldd át a fable tanácsadónak - hova tehetünk kapukat? van e javaslat”. Ez tanácsadói vélemény, nem döntés; az IRÁNY szerint a 218c-menet új szabály és kapu nélkül megy végig, ezért az új kapuk sorsa a szerkesztőé.*

**A legfontosabb javaslat:** a visszaesés-kapu ne kiadáskor és kézzel fusson, hanem minden lapgen-érintő push előtt, a három lapra, egy paranccsal. A 2.3 hét visszaesés-sorát kézi mérés találta meg utólag; a `.github/workflows/` és a `push_elott.py` keresése szerint a kapu egyikben sem fut.

## 1. Új kapuk rangsora

| # | Kapu | Hol fusson | Mit fogna meg | Költség |
|---|---|---|---|---|
| 1 | Visszaesés-kapu a három lapra a 83 mérőmintával, egy „mérő” parancsban | push előtt, a meglévő feltételes lapgenerálás mellett | a 2.3 mind a hét sorát; a 2.2 öt külön mérését egy lépésre vonja | kicsi; kb. 3 × 45 s generálás |
| 2 | Lapgen-tesztsor „nincs új bukás” kapuval (ismert bukások listája, csak fogyhat) | CI, útvonalszűrővel | 2.4/11 (29 bukás a mainen, D31), 5.5 | kicsi; a 14 elavult elvárás javítása úgyis a záró listán van |
| 3 | Ismeretlen kódérték generáláskor BUKÁS, nem átengedés | generátorban | 2.4/2 (O2, O29, O37) | kicsi |
| 4 | Olvasói szöveg a kódban tilos (ékezetes literál a lapgen kimeneti útvonalán) | forrásnál, CI | 2.4/7; az 1. gyökér 30 maradékából 7+; a régi leltárban 27 | közepes; kivétellista kell |
| 5 | A kapuk sablonkulcsra hivatkozzanak, ne szövegre | forrásnál, teszt | 2.4/8 (KOLOFON hamis BUKÁS 7, `s4.forditasra_var`) | kicsi |
| 6 | A 2. gyökér kapuja (egy mennyiség egy helyről) | generátorban | a 2. gyökér; a #899 után 13 maradt a 21-ből | nem becsülhető (5. pont) |

- A 4. kapu nélkül a szókincs-kapu hiányos: csak a sablon- és névtáblát látja, a kódba írt szöveget nem.
- **A visszaesés-kapu két vakfoltja:** a `kategoriak()` kategóriánként darabszámot hasonlít, így ha egy kategóriában egy hiba megszűnik és egy új keletkezik, RENDBEN-t ad; amit az olvasói kapu nem kategorizál, azt nem látja. Javaslat: a találatok szövegének halmazát is vesse össze, az új elemet FIGYELMEZTETÉS-ként adja (szigorítás).
- Nem ellenőrizve: elfér-e a lapgenerálás a CI-futtatón (3–4 GB); ezért az 1. kapu push elé javasolt.

## 2. Meglévő kapuk

- **Hash-őr:** javítási szakaszban rossz helyen van (7 nap alatt 13 commit a referenciához, az utolsó körben 14 kézi sor). Azt méri, változott-e a bemenet, miközben a munka célja a változás. A haszna a rejtett bemenet-módosítás jelzése (#904), ezt figyelmeztető módban is megadja; blokkolni csak kiadáskor. A #932 iránya jó.
- **Szakasz-diff engedélysorokkal (D19):** a régi HAMART-lap hibáit őrzi, átfed a visszaesés-kapuval; a HAMART kiadása után nyugdíjazásra jelölt (a kódját a tanácsadó nem olvasta).
- **Teljes push előtti kapu:** a gazda háromszor futtatta (E18 függési kör); mért ideje nincs, drágaságáról nem ítélhető. Hiányzó mérés.
- **Független ellenőr (17 futás):** nincs adat arról, hány hibát fogott, amit gépi kapu nem; enélkül nem megítélhető.

## 3. Az IRÁNY működési módja: a kapcsolótábla szükséges, de nem elég

1. **Honnan olvassa a kapu a módot?** Ha `HASH_OR_MOD` környezeti változó, és a kapu nem maga olvassa a táblát, az eltérés újra előállhat; a #932 ellenőrzésénél megnézendő.
2. **Fordított irány:** az E44 a jelölő → tábla egyezést nézi; kell az is, hogy minden táblasornak legyen jelölője, és minden többmódú kapunak sora.
3. **Egy sor kevés:** a szerkesztő mondata a teljes push előtti kapura is vonatkozhat; hogy beletartozik-e, szerkesztői kérdés.
4. **Lejárat:** „a 218c lezárásáig” szöveg, gép nem ellenőrzi; a `/kiadas` induláskor bukjon, ha bármely sor nem szigorú módú.
Jelölő nélküli állapotmondatot gép nem talál meg: maradék kockázat; csökkenti, ha a push előtti kapu első sora kiírja az érvényes módokat.

## 4. Gyorsítás a visszaesés-kapu lazítása nélkül

- Egy mérő parancs (1. kapu) a külön worktree és a két kerülő szkript helyett; a B46/B19 javítása előre.
- ANTROP-001 előmérés most, munka módban (csak a bukáslista, nem a próbalap): az ismeretlen hibafajták akkor derülnek ki, amíg a gazda még a kódban van. A D40-et érinti: integrátori vagy szerkesztői döntés.
- Egy jóváhagyási kör a PR3 P1–P5-re és a HAMART/ISTENTISZT visszaeséseire együtt (a D34–D42 négy külön kört kért).
- A 14 elavult teszt előre, hogy a tesztsor jel legyen, ne zaj.

## 5. A 143/112 ellentmondás

| Forrás | Bontás | Összeg |
|---|---|---|
| IRÁNY | 53 / 30 / 17% (kb. 59 / 34 / 19 tétel) | 112, számítási tábla nélkül |
| D11 | 66 sablon/névtábla, 11 belső mező, 14 nyers, 21 összerakás | 112 |
| D30 (mérhető) | 45 / 21 / 16 | 82 (a mérő 83-at mond) |

A D30-ban a megszűntek összege 24, a bejelentett 25: egy tétel besorolatlan.
- **Biztos:** a sorrend; mindhárom bontásban a sablon/névtábla a legnagyobb (53–59%), az „1. gyökér előbb” döntés áll.
- **Nem dönthető el:** a 2. gyökér mérete (34, 21 vagy 21 + 11), és hogy kell-e az ANTROP előtt; az „51 megszűnt / 32 maradt” a 83-ra szól, nem a 112-re (29 tételnek nincs mérőmintája; a valós maradék 32 és 61 között); a 143 − 112 = 31 nem generátorhiba sorsa nem látszik.
- **A döntő mérés, új generálás nélkül:** a `TEREMT001_generatorhibak_mechanizmus.tsv` 112 sora a mai állapottal összekötve, gyökér × (megszűnt / maradt / nem mérhető) táblában; a 29 mintátlan tétel egyszer kézzel a mai TEREMT-lapon. Amíg ez nincs meg, az IRÁNY százalékait ne használjuk ütemezésre.

*Olvasott fájlok: `IRANY.md` (1. szál), `naplok/F241_dontesek.md` (D11, D30), `eszkozok/visszaeses_kapu.py` (1–90. sor), `eszkozok/push_elott.py` (keresés), `.github/workflows/ellenorzes.yml` (keresés).*

## Javaslattábla (F255)

*Az F255 illesztette be, a fenti szöveg változatlan; az állapot forrása a repó (origin/main 65f4080f), a bizonyíték nélküli és a bizonytalan sor `N-F255a`: döntésre vár; lista: `naplok/F255_fable_javaslatok_bizonyitek_nelkul.md`.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot | bizonyíték |
| --- | --- | --- | --- |
| G1 | A visszaesés-kapu minden lapgen-érintő push előtt fusson a három lapra, egy mérő paranccsal. | #241 (D48 1., Z10: a próbalap után) | `naplok/F241_dontesek.md` D48, D52; `adat/terv_lepesek.tsv` Z10 |
| G2 | A visszaesés-kapu a találatok szövegét is vesse össze, ne csak a kategóriánkénti darabszámot. | #241 (D48 1., Z10) | D48: „Javasolt szigorítás”; nincs megvalósítva, a Z10 része |
| G3 | Lapgen-tesztsor kapu: az ismert bukások listája csak fogyhat. | #251 | Z10b kész (PR #976, 03777d53) |
| G4 | Az ismeretlen kódérték generáláskor bukjon. | #241 (D48 3., Z10) | D48; Z10 nyitott |
| G5 | Olvasói szöveg tilos a kódban a lapgen kimeneti útvonalán, kivétellistával. | N-F255a (G5) | bizonytalan: a 4. kapu kimaradt a D48-ból, kifejezett elvetés nincs |
| G6 | A kapuk sablonkulcsra hivatkozzanak, ne szövegre. | #241 (D48 4., Z10) | D48; részlépés: D57, PR #995 |
| G7 | A 2. gyökér kapuja (egy mennyiség egy helyről) a generátorban. | N-F255a (G7) | bizonytalan: a javítás kész (#983), a kapunak nincs nyoma |
| G8 | A hash-őr javítás közben csak figyelmeztessen, blokkolni kiadáskor. | lezárva: 4ea616b4 (PR #932) | IRANY 1. szál; a válasz előtt megvolt |
| G9 | A szakasz-diff (D19) a HAMART kiadása után nyugdíjazandó. | N-F255a (G9) | nincs bizonyíték |
| G10 | Mérni kell a teljes push előtti kapu idejét és a független ellenőr gépen túli találatait. | N-F255a (G10) | nincs bizonyíték |
| G11 | A kapu a módot maga olvassa a kapcsolótáblából, ne környezeti változóból. | lezárva: 4ea616b4 | `teszt_regresszio.py` 224. sor |
| G12 | Fordított irány: minden táblasornak jelölője, minden többmódú kapunak sora. | N-F255a (G12) | bizonytalan: az E44 csak a jelölő-oldalt fedi |
| G13 | Eldöntendő, hogy a teljes push előtti kapu is a kapcsolótáblába tartozik-e. | N-F255a (G13) | nincs bizonyíték |
| G14 | A `/kiadas` bukjon, ha bármely kapu nem szigorú módban áll; a push előtti kapu írja ki a módokat. | N-F255a (G14) | nincs bizonyíték |
| G15 | ANTROP-001 előmérés most, munka módban (csak a bukáslista). | N-F255a (G15) | nincs bizonyíték |
| G16 | Egy jóváhagyási kör a PR3 P1–P5-re és a HAMART/ISTENTISZT visszaeséseire együtt. | N-F255a (G16) | nincs bizonyíték |
| G17 | A 14 elavult teszt javítása előre, hogy a tesztsor jel legyen. | #241 (D56, Z5); részben lezárva: 8b1e8fbf, cb000a30 | `naplok/F241_dontesek.md` D56 |
| G18 | A 112 sor gyökér × (megszűnt / maradt / nem mérhető) táblája; addig az IRÁNY százalékai ne ütemezzenek. | N-F255a (G18) | bizonytalan: a Z12 mechanizmus szerint bont, 29 tétel nem mért |
<!-- /JAVASLAT-MUTATO -->
