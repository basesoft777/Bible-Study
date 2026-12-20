# F241 dokumentum/adat konzisztenciavizsgálat — 2026-12-18

## Modellproveniencia, lépésenként

| Lépés | Tényleges modell az eszközhívási proveniencia alapján | Forrás |
|---|---|---|
| 1. Állításleltár | gpt-6.1-sol; high | A főmenetet indító, a szülő által közölt eredeti hívás: `collaboration.spawn_agent({task_name:"konzisztencia_sol_high", model:"gpt-6.1-sol", reasoning_effort:"high", fork_turns:"none", ...})`. |
| 2. Egyeztetés és történeti ítélet | gpt-6.1-sol; high | Ugyanaz a főmenet és ugyanaz az explicit modellű indító hívás. |
| 3. Vak második olvasat | gpt-5.6-luna; high | E főmenet tényleges hívása: `collaboration.spawn_agent({task_name:"vak_luna", model:"gpt-5.6-luna", reasoning_effort:"high", fork_turns:"none", ...})`; további tisztázások ugyanennek az ágensnek. |
| 4. Szöveg-/állapotjavaslat és összesítés | gpt-6.1-sol; high | A főmenet; a Luna-vélemények utáni felülvizsgálattal. |

A modellnevek forrása az explicit eszközhívás, nem a válaszadó szöveges önbevallása. Astra-hívás nem történt ebben a vizsgálatban.

## Eredmény

247 forráshelyhez kötött állításelőfordulás: **209 egyezik, 13 ellentmond, 22 elavult, 3 nem_eldontheto**. Egy mondat több külön tényt hordozhat; az ismétlődő tény külön dokumentumhelyen külön sor. A 13 ellentmondás és 22 elavulás összesen **35 javaslatsort** kapott.

| Dokumentum | egyezik | ellentmond | elavult | nem_eldontheto | összesen |
|---|---:|---:|---:|---:|---:|
| IRANY.md | 20 | 0 | 0 | 0 | 20 |
| naplok/F241_IRANYITAS.md | 81 | 1 | 6 | 2 | 90 |
| naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md | 49 | 6 | 10 | 0 | 65 |
| naplok/F241_C5_LISTA_2026-12-14.md | 41 | 4 | 6 | 1 | 52 |
| naplok/F241_orkesztrator_atado_2026-12-15.md | 18 | 2 | 0 | 0 | 20 |
| **Összesen** | **209** | **13** | **22** | **3** | **247** |

## Adatmérce és történeti módszer

Az élő `adat/kiadasok.tsv:3–9` **négy külön kiadott lapot** tartalmaz: HAMART-001 (legnagyobb kiadás: 2), ISTENTISZT-001 (1), ALVIL-001 (2), ANTROP-001 (2). TEREMT-001-nek nincs kiadássora. A `git log --all -S TEREMT-001 -- adat/kiadasok.tsv` üres eredménye sem mutat korábbi TEREMT-kiadássort. A kiadásjegyzék novemberi sorai a vizsgált decemberi állítások előtt is léteztek.

A TEREMT-001 befagyasztása: `adat/lap_befagyasztas.tsv:3`, DT816, 2026-11-12, új cikként nulláról készül újra. Küszöbe: `adat/lap_kuszob.tsv:10`, 5 fő előfordulás, igen. A hat küszöbös lap ALVIL-001, ANTROP-001, HAMART-001, ISTENTISZT-001, TEREMT-001, TEREMT-002 (`adat/lap_kuszob.tsv:3–11`). Az azonosítókat a `motivumok.tsv` törzstáblával is egyeztettem. A kiadási, befagyasztási és küszöbállapot három külön mező: az ALVIL/ANTROP korábbi kiadását a befagyasztás nem törli.

Az okok állapotát és számait az `adat/hibaokok.tsv`, a pontosságot/teljességet és név szerinti nyitott számot az `adat/szamlalo_meresek.tsv` adja. Számlálót és lapgenerálást nem futtattam. A mérés hatókörét és a korábbi/mai számok különbségét megtartottam; a mérési hiba és a név szerint eldöntetlen tétel nem azonos.

A fájlnév dátuma helyett a sor `git blame --line-porcelain` eredményét, a D-szakasz saját idejét és szükség szerint `git show <commit>:<adatfájl>` pillanatképeit használtam. A 61 külön PR-nál `gh pr view <szám> --json state,mergedAt,createdAt,closedAt` futott; a #1251 utódhoz külön read-only lekérdezés. A 10:40 CET szálállapotot történeti pillanatképként kezeltem. A később bővült C5 H27a-sor 14:56Z időpontját külön vizsgáltam.

Az átadó nincs a main fájlrendszeri példányában: a vizsgált példány a `claude/f241-orkesztrator-atado-1215:naplok/F241_orkesztrator_atado_2026-12-15.md` git-objektum, 71 sor. A sorhivatkozások erre vonatkoznak.

## Ellentmondások, a kiadás és C5 szempontjából előresorolva

1. **TEREMT-001 kiadottnak nevezése — A096, A102, A149, A150, A168.** `F241_IRANYITAS.md:363` (K50), kiadás utáni lista `:15`, C5-lista `:5,7,96`. A kiadásjegyzékben nincs TEREMT-sor. A C5 saját helyzettáblája (`:19`) ezt helyesen közli, ezért a dokumentumon belüli következetlenség is látszik. Javaslat: kiadatlan korábbi kézi lapként megnevezni; a mérés lapkörét megtartani.
2. **Már eldöntött C5-kör várakozóként — A146, A202.** Kiadás utáni lista `:360`, átadó `:29`. D32 a kört 2026-12-14 11:39:08Z-kor rögzítette (git b20d17b05), az érintett sorok később keletkeztek. A tényleges C5-jóváhagyás továbbra is vár; a C5-T2 feltételes későbbi prózakérdését nem minősítem lezártnak.
3. **Pontcím-PR várható jelölése a lezárás után — A161.** C5-lista `:66`: #1224 ⏳. A #1224 10:13:35Z-kor merge nélkül lezárult; utódja #1251 14:54:59Z-kor beolvadt. A sor 14:56:31Z-kor került be, így már hozzáadásakor sem aktuális.
4. **K57 várakozó állapotának tévesen elavultnak nevezése — A204.** Átadó `:29`. K49/K54/K55 lezárható, K57 végső futása és újraalapozása a következő C5-höz kötött; a vizsgált döntések nem zárják le.
5. **Már beolvadt PR-ok merge-sorban — A237, A238.** Kiadás utáni lista `:476–477`: #1247/#1248. Beolvadásuk 09:47:32Z/09:51:26Z, a sorok első hozzáadása 11:54:19Z ugyanazon a napon.
6. **Két mérési állapot összecsúszása — A106, A107.** Kiadás utáni lista `:41,45`: 1 hiba + 20 nyitott. Git f637d83e9: 0 + 20; a085a2c29: 1 + 17; 0719fa7bd és DT1212: 1 + 18. A két sor keltekori adattáblája 1 + 17. Az 1 + 20 együttállást a történet nem igazolja.

## Elavult részek és eldöntetlen állítások

Az elavult 22 sor között a K49/K54/K55 táblás `var` állapota; a korábbi PR-nélküli és nyitott állapotok; a pontcím 0,67 → elfogadott 0,28 és 190 → 231 nyitott; a gondolatjel régi 12 → 0 mérője és négy korábbi vakfoltja; a Károli ág 258 → 16, majd integrációkor 247 → 18 értékei szerepelnek. A régi, kifejezetten pillanatképként keltezett sorokhoz a javaslat jelenlegi állapotot jelző kiegészítést ad, nem írja át utólag a történeti tényt.

A három `nem_eldontheto`:
- **A043, irányítás `:304`**: a kapu tényleges referenciafeloldása kódbizonyíték nélkül nem dönthető el a kiadási táblából; általános kapuleírás is lehet.
- **A097, irányítás `:364`**: a történeti kérdés SECE 227-es példaszámát a vizsgált korabeli törzsadat nem igazolja; ma 226 a név szerint nyitott.
- **A166, C5-lista `:88`**: a K50 melletti ✅ lehet a hivatkozott javítások beolvadása; önmagában nem bizonyítja a szerkesztői C5-kérdés lezárását.

Az A012 „két kiadott” a közvetlenül kijelölt két C5-lapra utalhat; az A136 csak a C5-listában nevezett két kiadott lapot számolja. Az A173 „új kiadás” jövőbeli megjelenést is jelenthet, ugyanabban a mondatban a kiadássor hiányát helyesen közli. Ezeket nem minősítettem formális kiadási ellentmondásnak.

## Vak ellenőrzés és felülvizsgálat

A Luna friss kontextussal csak a kijelölt állítást, környezetét, az adatsorokat és történeti dátumokat kapta. Nem kapott 2. TSV-t, összesítőt vagy főmeneti ítéletet, és nem közöltem vele, hogy mely ítéletcsoportból származnak. A később feltárt négy további eset (A106/A107/A146/A202) ugyanígy külön vak bemenetként ment. Összesen 17 ID-t nézett; külön 3. fájl nem készült.

| Eset | Luna végső második olvasata | Főmenet végső felülvizsgálata |
|---|---|---|
| A012, A136 | egyezik a pontosított hatókörben | Elfogadva; az eredeti túl tág olvasat visszavonva. |
| A043 | nem_eldontheto | Elfogadva; hiányzó kódbizonyítékból nem következtetek kiadási tényre. |
| A173 | egyezik | Elfogadva; a jövőbeli „új” nem bizonyít korábbi kiadást. |
| A150, A161, A168, A204, A237, A238 | a szűkített tényrész és dátumok alapján ellentmond | A pontosított olvasat után egyező végső ítélet. Az első olvasat a környező, igaz vagy eljárási részt is mérlegelte. |
| A096, A102, A149 | ellentmond | Egyező ítélet. |
| A146, A202 | ellentmond, a körkérdésre szűkítve | Egyező ítélet; maga a C5-jóváhagyás továbbra is vár. |
| A106, A107 | elavult: a 20 nyitott korábban létezett | **Eltérés fennmaradt.** A teljes kijelölt állítás 1 hiba + 20 nyitott, nem pusztán a 20-as részszám. Keltekor 1 + 17 állt; a korábbi 20 nyitott 0 hibával szerepelt. A kért időbeli definíció szerint a főmenet ellentmond ítéletet tart fenn. |

## Kimenetek és ellenőrzés

- `KULSO_CODEX_konzisztencia_1_allitasok_2026-12-18.tsv`: 247 ítélet nélküli, szó szerinti kivonat.
- `KULSO_CODEX_konzisztencia_2_itelet_2026-12-18.tsv`: 247 végső ítélet, sorhelyes adat- és történeti bizonyítékkal.
- `KULSO_CODEX_konzisztencia_4_javaslat_2026-12-18.tsv`: 35 tényjavítási javaslat; a kérdéssoroknál új táblás állapot.
- Ez az összesítő.

Az 1. TSV 247 egyedi ID-jéhez pontosan egy ítélet tartozik. Minden idézet legfeljebb 25 szó, és a megadott forrássor szó szerinti részlete; az ági átadó is ellenőrizve. A 4. TSV minden ellentmond/elavult sort lefed; a javaslatok tényleges alkalmazása nem történt meg. A szerkesztő idézeteihez és döntéseihez nem nyúltam. Csak a négy engedélyezett új fájl készült; nem volt commit, push vagy fetch.
