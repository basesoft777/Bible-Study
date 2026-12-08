# F278 — kérdések az integrátornak (a generátoros S1-maradék)

*A tervező gazda (claude-opus-5-5, VPS), ág: `claude/f278-s1-maradek`. Út: `naplok/F241_IRANYITAS.md` „Kérdés a gazdától”; a választ a „Nyitott kérdések” táblában várom, a main-en. A lapok: a main mai állapota (`~/.pardes/f278/alap`, a gyors próba ed9230cd-n; a szövegek egyeznek a `~/.pardes/f274/uj2`-vel), proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py, a gazda okkereső alágenseinek mérése (a generátor függvényei a valódi bemeneten) | ts=2026-12-07`.*

## F241-K17 — mintaív (D7): a 3. kör új és átfogalmazott lapmondatai · `valaszolt`

**Kérdés:** jóváhagyod-e az alábbi mondatokat (mindegyik minden változatában, a három lap valódi kitöltésével)? Kód és sablonsor csak a jóváhagyás után készül. A szövegváltozás nélküli három javítás (HF42: „Ezek 15” → „Ezek 16 ószövetségi versében”; HF47: az 1Kir 18:24 a 9. szakasz LXX-oszlopába; HF16 (b): a tartomány-sor hamis „nem egyértelmű” jelölése elmarad) mintát nem kér, ezek közben készülnek.

### 1. HF15 — 1.3 tábla, „A motívumhoz tartozik” sor (`d13.bent.miert`)
Ma feltétel nélkül: „20 igehely; egyes hivatkozások több verset fognak át.” — az ISTENTISZT 20 helye mind egyetlen vers. Mérve: ISTENTISZT 20 hely / 20 vers / 0 több verses; TEREMT 43 / 44 / 1 (Jel 9:1-2); HAMART 49 / 56 / 6.
- **nulla** (új: `d13.bent.miert.egyverses`), ISTENTISZT: `20 igehely, mindegyik egyetlen vers.`
- **egy** (új: `d13.bent.miert.egy`), TEREMT: `43 igehely; közülük egy több verset fog át.`
- **több** (a mai sor számmal; átfogalmazott: `d13.bent.miert`), HAMART: `49 igehely; közülük 6 több verset fog át.` — vagy marad a mai: `49 igehely; egyes hivatkozások több verset fognak át.`

### 2. HF19 — 1.2 tábla, a háló címkéje (az `adat/olvasoi_nevtabla.tsv` két új sora)
Ma: „| A szavak minden előfordulása | 204 | A motívum héber és görög szavai a teljes Ó- és Újszövetségben |” — a 204 együttes keresés (egy versben H7121 + H8034, ill. G1941 + G3686; a kárá egymagában 687 versben áll). Az együttes keresés a B05 forrássorából ismerhető fel; ugyanígy az ANTROP-001.
- ISTENTISZT (új: `halo strong_egyutt`, `halo_leiras strong_egyutt`): `| A szavak együttes előfordulása | 204 | A teljes Ó- és Újszövetség versei, amelyekben a motívum héber, ill. görög szavai együtt állnak |`
- TEREMT, HAMART: változatlan (`A szavak minden előfordulása`).

### 3. HF43 — 6. szakasz, Minősítés (`s6.min.parok`, átfogalmazva)
Ma: „**Külső megerősítés** (6 pár):” — a lista 6 utalás (két gyűjtemény, két irány), de 4 különböző helypár. Mérve: HAMART 6 utalás / 4 helypár, ISTENTISZT 9 / 5, TEREMT 3 / 3.
- HAMART: `**Külső megerősítés** (6 utalás, 4 helypár):`
- ISTENTISZT: `**Külső megerősítés** (9 utalás, 5 helypár):`
- TEREMT: `**Külső megerősítés** (3 utalás, 3 helypár):`
- egy (a három lapon nincs): `**Külső megerősítés** (1 utalás, 1 helypár):`; nulla: a mai `s6.min.parok.nincs` (már „utalás”-t mond), változatlan.
- Kisebb változat, ha a helypár nem kell: `**Külső megerősítés** (6 utalás):`

### 4. HF44, HF45 — 9. szakasz, a tanútábla bevezetője (`s9.tanu.bevezeto`, `.kozepkori`)
Ma rögzített lista minden lapon: „Az itt szereplő hagyományok: görög, latin, szír, rabbinikus.” — a lista a konfigé, nem a tábláé. A javítás: a táblában ténylegesen szereplő hagyományok, a konfig sorrendjében, „és”-sel.
- több, ISTENTISZT: `Az itt szereplő hagyományok: görög és latin.`
- több, TEREMT (`.kozepkori`): `Az itt szereplő hagyományok: görög, latin és rabbinikus.`
- több, HAMART: `Az itt szereplő hagyományok: görög, latin, szír és rabbinikus.`
- egy (új: `s9.tanu.bevezeto.egy`; a három lapon nincs): `Az itt szereplő hagyomány: latin.`
- nulla: a bevezető helyett csak a meglévő `s9.tanu.nincs` mondat (a három lapon nincs).

### 5. HF46 — 9. szakasz, a tanúk száma (`s9.tanu.db`)
Ma: HAMART „A motívum 6 helyén 9 értelmező tanú szerepel.” (a tábla 10 sort sorol: Jeromos két sorban), TEREMT „… 11 helyén 9 …” (11 sor, Jeromos három sorban). A `{n}` a különböző tanúneveket számolja (F241.Z13 óta), a bevezető a sort nevezi tanúnak.
- **B változat (ajánlás)** — egyezésnél a mai mondat, eltérésnél új (`s9.tanu.db.ismetlodo`):
  - HAMART: `A táblázat a motívum 6 helyéhez 10 tanút sorol fel, 9 értelmezőtől.`
  - TEREMT: `A táblázat a motívum 11 helyéhez 11 tanút sorol fel, 9 értelmezőtől.`
  - ISTENTISZT (változatlan): `A motívum 2 helyén 2 értelmező tanú szerepel.`
- **A változat** (szöveg nélkül): a szám a sorok száma — HAMART „6 helyén 10”, TEREMT „11 helyén 11”; ez a Z13 szándékát visszafordítja.

### 6. HF48 — 9. szakasz, a Vulgata-mondat (`s9.usz.mit.reszben.szopar` és testvérei)
Ma (ISTENTISZT): „… a formula azon 12 ószövetségi versében, ahol a görög fordításban ugyanez a görög szócsalád áll, 11 versben …” — a szomszédos LXX-oszlop 14 (a HF47 után 15) verset sorol; a 12 a latinul ellenőrzött versek száma (a Zsolt 116:4 és 116:13 Vulgata-sora ellenőrizetlen). A javítás: a `{db}` a görög szócsalád verseinek száma, és ha van ellenőrizetlen latin vers (k ≥ 1), a mondat kimondja.
- k ≥ 2 (új változat a `reszben`, `egyezo` és `.szopar` kulcsra), ISTENTISZT: `A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használja; a formula azon 15 ószövetségi versében, ahol a görög fordításban ugyanez a görög szócsalád áll, 12 versben (2 vershez itt nincs ellenőrzött latin adat): a latin szóválasztás a két szövetség között csak részben egyezik.`
- k = 1: `… 12 versben (egy vershez itt nincs ellenőrzött latin adat): …`
- k = 0: a mai mondat (HAMART „5 … 2”, TEREMT „3”), változatlan.
- (A pontos számok a HF47 javítása után a gyors próbán mérve kerülnek a lapra; a 15 és a 12 az okkereső mérése.)

## F241-K18 — tartalmi és adatkérdések (nem mondatszöveg) · `valaszolt`

1. **HF16 (a), adat (B14):** a G2671 (κατάρα, „átok”) UBS-jelentésének magyar fordítása a `adat/forditasok.tsv`-ben a G1944-é („átkozott; elátkozott”, melléknév), mert a két angol glossza betűre azonos (Louw–Nida 33.474 és 33.475). A HAMART 2. táblájában a Zsid 6:7-8 sorában ez áll. Javaslat: „átok alá vetett dolog; ami átkozott” (`manual` provenienciával). Jóváhagyod, vagy más szöveget kérsz? (Az adatkapu ötlete: azonos `forras_hash`, több Strong, eltérő `definicio_hu` — ma pontosan ez az 1 csoport.)
2. **Az ellenőrizetlen versek a 9. szakasz számaiban** (a fajta nélküli S1-mérés, I:1411): a Targum-cella „צְלָא (celá) · 5/13” nevezője az ellenőrizetlen verseket is számolja (az ellenőrzöttekre 5/7), a Vulgata-mondat (HF48) viszont kihagyja. Egy szabály kell: a nevező az ellenőrzött versek száma legyen (és a cella mondja ki a hiányt), vagy marad? Ez nem e kör hatóköre (az integrátor kikötése (2)); javítás csak a döntésed után.
3. **A tanútábla „kor” oszlopa** (a fajta nélküli S1-mérés, H:3056/3061): adat (`adat/visszhang_tanuk.tsv`, B39); két forrás keveredik (HCF: a szerző halálának éve; a Chain Lineage-é nem mért), ezért Damaszkuszi János „7. sz.”, Jeromos két kommentárja fordított századdal. Adatfeladat, forrással: melyik körbe?

## A K18 válasza (az integrátor, local_149610fb, 2026-12-07; technikai) · `valaszolt`

(1) A G2671 33.474 glosszája: „átkozott dolog; ami átok alatt áll”, `manual`, ebben a körben, külön commitban; vele a kapu (azonos `forras_hash`, több Strong, eltérő `definicio_hu` → jelzés). (2) Egy szabály: a nevező mindenhol az ellenőrzött versek száma, és ahol van ellenőrizetlen vers, a mondat vagy a cella kimondja (a HF48 mintája szerint); a Targum-cella új alakja D7-mintaként (`F241-K19`); a javítás ebben a körben, a minta jóváhagyása után. (3) A tanútábla „kor” oszlopa: külön kis adatlépés az F278 után, a K12 mintájára; nem ebben a körben. A K17 a szerkesztőnél; a jóváhagyásáig a mondatos javításokhoz kód nem készül.

## F241-K19 — mintaív (D7): a 9. szakasz cellája, ha van ellenőrizetlen vers (`s9.cella.resz` és új változata) · `valaszolt`

**Kérdés:** jóváhagyod-e a cella új alakját? A K18 (2) szabálya: a nevező az ellenőrzött versek száma, az ellenőrizetlen versek külön, kimondva. A három lapon csak az ISTENTISZT kárá-sorának két cellája érintett; a HAMART és a TEREMT cellái változatlanok (mérve: a két lapon nincs „itt nincs ellenőrzött adat” cella).

- **Targum, ISTENTISZT** (több ellenőrizetlen vers):
  - ma: `צְלָא (celá) · 5/13; 8 versben: 2Móz 33:19: קְרָא (kerá); 2Móz 34:5: קְרָא (kerá); 1Kir 18:24: itt nincs ellenőrzött adat; 1Kir 18:25: itt nincs ellenőrzött adat; 1Kir 18:26: itt nincs ellenőrzött adat; 2Kir 5:11: itt nincs ellenőrzött adat; Jóel 2:32: itt nincs ellenőrzött adat; Sof 3:9: itt nincs ellenőrzött adat; Zsolt 116:4, Zsolt 116:13, Zsolt 116:17: nincs Targum-forrás (…)`
  - új: `צְלָא (celá) · 5/7; két versben más szó: 2Móz 33:19: קְרָא (kerá); 2Móz 34:5: קְרָא (kerá); hat vershez itt nincs ellenőrzött adat: 1Kir 18:24, 1Kir 18:25, 1Kir 18:26, 2Kir 5:11, Jóel 2:32, Sof 3:9; Zsolt 116:4, Zsolt 116:13, Zsolt 116:17: nincs Targum-forrás (…)`
- **Vulgata, ISTENTISZT** (több ellenőrizetlen vers):
  - ma: `*invoco* · 12/16; négy versben: 2Móz 33:19: *voco*; Zsolt 116:4: itt nincs ellenőrzött adat; Zsolt 116:13: itt nincs ellenőrzött adat; Zsolt 116:17: itt nincs ellenőrzött adat`
  - új: `*invoco* · 12/13; egy versben más szó: 2Móz 33:19: *voco*; három vershez itt nincs ellenőrzött adat: Zsolt 116:4, Zsolt 116:13, Zsolt 116:17`
- **egy ellenőrizetlen vers** (a három lapon nincs; sablon): `… · 12/13; egy versben más szó: 2Móz 33:19: *voco*; egy vershez itt nincs ellenőrzött adat: Zsolt 116:4`
- **nulla ellenőrizetlen vers** (változatlan), HAMART: `*labor* · 2/3; egy versben más szó: 3:16: *ærumna*`; TEREMT: `תְּהוֹמָא (tehómá) · 3/3`
- **csak ellenőrizetlen vers** (a cellában nincs ellenőrzött vers; a három lapon nincs): a cella `itt nincs ellenőrzött adat` (a meglévő `s9.lxx.hianyzo` mintájára: `hat vershez itt nincs ellenőrzött adat`), arány nélkül.
- A „más szó” címke a meglévő („egy versben más szó”) mintája; a mai „8 versben” / „négy versben” címke az ellenőrizetlen verseket is beszámolta.
- Mellékhatás: a sor „Mit mutat” mondata és a 9. szakasz összegző mondatai, ha a cella arányára épülnek (a gyors próbán mérve, a jóváhagyás után).

## F241-K17 pontosítás a 6. ponthoz (HF48), a HF47 javítása után mérve · a K21 2. pontja

A HF47 (F278.A-2) után az ISTENTISZT LXX-oszlopa 15 verset sorol; a Vulgata-mondat mai számai 13 (a latinul ellenőrzött versek a 15-ből) és 12 (*invoco*). A K18 (2) szabálya szerint a nevező az ellenőrzött versek száma, és a mondat kimondja az ellenőrizetlent. A K17 6. pontjának mintája („azon 15 … 12 versben”) ezzel nem egyezett; a pontosított minta:
- k ≥ 2, ISTENTISZT: `A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használja; a formula azon 15 ószövetségi versében, ahol a görög fordításban ugyanez a görög szócsalád áll, a 13 ellenőrzött latin versből 12-ben (2 vershez itt nincs ellenőrzött latin adat): a latin szóválasztás a két szövetség között csak részben egyezik.`
- k = 1: `… a 14 ellenőrzött latin versből 13-ban (egy vershez itt nincs ellenőrzött latin adat): …`
- k = 0: a mai mondat, változatlan (HAMART „azon 5 … 2 versben”, TEREMT „3”).

## A K17/K19 válasza (a szerkesztő, 2026-12-07: „Igen, mindet”; az integrátoron át) · `valaszolt`

Az ajánlott változatban: a HF15 „több” változata számmal, a HF43 a hosszabb („6 utalás, 4 helypár”), a HF46 a B változat, a K19 a kérdésfájl alakjában. A HF48 a 6. pont pontosított alakjában (a K18 (2) szabálya szerint; a gazda, technikai). A „12-ben” ragos szám, a „két versben más szó” és a „hat vershez” alakhoz kiegészítő táblasorok kellettek (F278.5: névtábla számszó 6–10, `szamrag`, `s9.cimke.mas.tobb`); új mondat nincs.

## F241-K21 — (1) a kiadott HAMART-001 lap lapjavítása a B14 miatt; (2) a HF48 pontosított mondata · `valaszolt`

*(Az ágon előbb „F241-K20” számon állt; a main-en a K20 az F273-é, ezért K21; a független ellenőr jelezte.)*

**(1) Lapjavítás:**

**Kérdés:** a K18 (1) adatjavítása (G2671 33.474: „átkozott dolog; ami átok alatt áll”) a kiadott `lexikon/HAMART-001_TUDOMANYOS.md`-n (a régi generátor, `general.py`, Python 3.11) két helyet változtat; a PR-on az E28 ezt csak új `adat/lap_javitasok.tsv`-sorral engedi. Lapjavításként menjen-e, ebben a PR-ban (az F274 / K13 mintájára)?
- 2. tábla, Zsid 6:7-8 sor: `… | G2671 | átkozott; elátkozott [ⓘ](/szo/G2671) *(lehetséges, nem egyértelmű)* | …` → `… | G2671 | átkozott dolog; ami átok alatt áll [ⓘ](/szo/G2671) *(lehetséges, nem egyértelmű)* | …`
- 4.2, a κατάρα UBS-domén sora: `… · 33.474 átkozott; elátkozott` → `… · 33.474 átkozott dolog; ami átok alatt áll`
- A velejárók (a K14 szerint): a Kolofon „Generálva” dátuma, a „Szerkesztői átnézés és javítás” záró dátuma, a KIZARASOK dátuma, hash-megjegyzések.
- A kiadott lapon a „(lehetséges, nem egyértelmű)” jelölés marad: a régi generátor saját logikája (a HF16 (b) az új lapgenerátorban javult).
- Az ISTENTISZT-001 befagyasztott, a TEREMT-001-nek nincs kiadott lapja: ott az E28 nem mér.

**(2) A HF48 mondata:** a K17 6. pontjának pontosított alakja (fent, a HF47 után mért számokkal) a jóváhagyáskor nem volt az originen (a push a kapun megállt), így a jóváhagyás („mind a hat a kérdésfájl alakjában”) a régi mintára szólt („azon 15 … 12 versben (2 vershez …)”). A lapon most a pontosított alak áll, mert a K18 (2) szabálya (a nevező az ellenőrzött versek száma) ezt kéri: `A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használja; a formula azon 15 ószövetségi versében, ahol a görög fordításban ugyanez a görög szócsalád áll, a 13 ellenőrzött latin versből 12-ben (2 vershez itt nincs ellenőrzött latin adat): a latin szóválasztás a két szövetség között csak részben egyezik.` Jóváhagyod ezt az alakot (D7), vagy a régi minta menjen?

**(3) A main F275-ös sablon-osztálykapuja az új sorokon** (a main befésülése után, 8191599d): a `s9.usz.mit.reszben.szopar.hiany` rögzített névelőjét („a {ell}”) a gazda `{ell|a}`-ra javította (a lapon a „a 13” nem változik; 1, 5, 1000 esetén „az”). Marad négy új találat a jóváhagyott `d13.bent.miert*` sorokon, a kapu szintetikus próbáiból:
- `d13.bent.miert`, `.egy`, `.egyverses` SZAM_EGYEZTETES `helyek=0` / `helyek=1` mellett (pl. „0 igehely; közülük 2 több verset fog át.”) — a generátor ilyet nem hív (a motívumnak legalább egy helye van, a „közülük n” ág n ≥ 2, az „egy” ág a több verses hely mellett legalább 2 helyet jelent);
- `d13.bent.miert.egyverses` SZAM_VALTOZAT: „{helyek} igehely, mindegyik egyetlen vers.” egy helyre is „mindegyik” — ez egyhelyes motívumnál valódi (ma nincs ilyen motívum).
A kapu az ismert-listát csak jóváhagyási hivatkozással bővíti. Kérdés: (a) a három SZAM_EGYEZTETES-találat zajként (lehetetlen kombináció) kerüljön-e az ismert-listára a K17 jóváhagyására hivatkozva, és (b) az egyhelyes eset kapjon-e saját mondatot (pl. `d13.bent.miert.egyverses.egy`: „1 igehely, egyetlen vers.” — új mondat, D7), vagy az is az ismert-listára?

## A K21 válasza (az integrátor, local_5ab5a3dd, 2026-12-08; a main `naplok/F241_IRANYITAS.md` K21 sora) · `valaszolt`

(1) Lapjavításként, ebben a PR-ban (a szerkesztő, 2026-12-08: „Igen, mindkettő”); előbb a main befésülése (#1086), utána az újragenerálás Python 3.11-gyel. (2) A pontosított alak jóváhagyva (a jóváhagyott mintából jött javítás: az integrátoré). (3) A három zajos találat az ismert-listára; az egyhelyes mondat a három lapon nem jelenik meg, ezért az ismert-listára „enyhe kör bemenete” jelöléssel, és a jelentésben külön sor. Végrehajtva: F278.10–F278.13 (DT-F278a az ágon).
