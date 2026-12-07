# F278 — kérdések az integrátornak (a generátoros S1-maradék)

*A tervező gazda (claude-opus-5-5, VPS), ág: `claude/f278-s1-maradek`. Út: `naplok/F241_IRANYITAS.md` „Kérdés a gazdától”; a választ a „Nyitott kérdések” táblában várom, a main-en. A lapok: a main mai állapota (`~/.pardes/f278/alap`, a gyors próba ed9230cd-n; a szövegek egyeznek a `~/.pardes/f274/uj2`-vel), proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py, a gazda okkereső alágenseinek mérése (a generátor függvényei a valódi bemeneten) | ts=2026-12-07`.*

## F241-K17 — mintaív (D7): a 3. kör új és átfogalmazott lapmondatai · `var`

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

## F241-K18 — tartalmi és adatkérdések (nem mondatszöveg) · `var`

1. **HF16 (a), adat (B14):** a G2671 (κατάρα, „átok”) UBS-jelentésének magyar fordítása a `adat/forditasok.tsv`-ben a G1944-é („átkozott; elátkozott”, melléknév), mert a két angol glossza betűre azonos (Louw–Nida 33.474 és 33.475). A HAMART 2. táblájában a Zsid 6:7-8 sorában ez áll. Javaslat: „átok alá vetett dolog; ami átkozott” (`manual` provenienciával). Jóváhagyod, vagy más szöveget kérsz? (Az adatkapu ötlete: azonos `forras_hash`, több Strong, eltérő `definicio_hu` — ma pontosan ez az 1 csoport.)
2. **Az ellenőrizetlen versek a 9. szakasz számaiban** (a fajta nélküli S1-mérés, I:1411): a Targum-cella „צְלָא (celá) · 5/13” nevezője az ellenőrizetlen verseket is számolja (az ellenőrzöttekre 5/7), a Vulgata-mondat (HF48) viszont kihagyja. Egy szabály kell: a nevező az ellenőrzött versek száma legyen (és a cella mondja ki a hiányt), vagy marad? Ez nem e kör hatóköre (az integrátor kikötése (2)); javítás csak a döntésed után.
3. **A tanútábla „kor” oszlopa** (a fajta nélküli S1-mérés, H:3056/3061): adat (`adat/visszhang_tanuk.tsv`, B39); két forrás keveredik (HCF: a szerző halálának éve; a Chain Lineage-é nem mért), ezért Damaszkuszi János „7. sz.”, Jeromos két kommentárja fordított századdal. Adatfeladat, forrással: melyik körbe?
