# F241 — kapitányi átadó (2026-12-22, délután)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_8bf486e4 kapitány, 300 ezer token fölött. Az előd átadója: `naplok/F241_kapitany_atado_2026-12-22.md`. A döntések: `naplok/F241_IRANYITAS.md` D56. A terv: `naplok/F241_EGYADAT_TERV_2026-12-22.md`; a bemenete: `naplok/F241_EGYADAT_BEMENET_2026-12-22.md`.* <!-- atado-tortenet -->

## A lényeg
- **Az egységes terv elfogadva.** A szerkesztő, 2026-12-22: „Igen, elfogadom a tervet, mehet a repóba”. 11 lépés, 37 tasksor (a 3.3 változás után); a végigjátszásban 0 indíthatatlan, 0 kör, 0 írásütközés.
- **Még semmi nem indult belőle.** Az ütemezőre várunk („közben az ütemező kapjon eslőbséget”): a KU14.1 új `vegrehajtas` oszlopa után kerülnek a sorok az `adat/terv_taskok.tsv`-be, és akkor indulnak.
- **Az ütemezővel egyeztetve:** a `tartalom` a 16. oszlop, a KU14.1 fejlécváltásában (specifikáció: az ő jegyzetmappájában, `tartalom_oszlop_spec.md`); a mért Workflow-futás a KU14.2, a KI22.3-on. A KU14.2 sorát ők veszik fel `fugg` = KU14.1-gyel, **a KI22.3-at mi tesszük hozzá** a saját soraink PR-jában.

## Az utód első lépései
1. Az ütemező-kapitány (local_047eee65, független) jelzésére: a két TSV-blokk (a terv A és B melléklete) beírása, E45T, doku- helyett adat-PR.
2. Az első, előfeltétel nélküli taskok: KI22.1, KI22.2, KI22.12, KI22.13, KI22.14, KI23.1, KI16.5. Adatot nem írnak. A KI22.9 az ütemező KU12.7-jére vár, a KI22.3, a KI23.9 és a KI26.1 a KU14.1-re.
3. Indítás előtt a függések újramérése az élő táblán.

## Futó és álló szálak
| Szál | Session | Állás |
|---|---|---|
| mérő, `claude/f241-ki16-7-mero` | local_c0e4a7fe | a kód kész, 10 commit nincs pusholva; a helyi gépsorban 12:45 óta vár; utána push, PR, Opus-kör |
| kapu, #1378 (`359bed37c`) | local_897d48e6, megállt | a mérőre vár; átadója az ágon: `naplok/F241_KI16K_atado2_2026-12-22.md`. Utód kell: main beolvasztása, egy engedélyezett mérés, teljes `push_elott` | <!-- atado-tortenet -->
| BDB, `claude/f241-bdb-egyreteg` (`cd1ebe1f3`) | local_ab6a3f3a, megállt | a KI23.9 bemenete; `naplok/F241_BDB_egyreteg_diagnozis_2026-12-22.md`, `…_kotesek_…`, `…_opus_kor_…` |
| #1355 | local_52894e18, megállt | áll; a K-INDOK és az USZ-ONOMA része a KI16.7, a 34 kézi sor a KI24.2 bemenete |
| #1349 (`6df296884`) | ugyanő | **nem olvad be:** előbb az adat, a próza utána; a tartalma a KI16.8 bemenete |
| `claude/f241-hatar-teszt` | Sonnet-alágens | a main-en bukó `BdbJelekFeloldasa` tesztjavítása; a gépsorban vár, PR még nincs |
| KI18.1 kiadás-gazda | local_74a5c474 | készenlétben |

A megállt BDB-gazdák (local_3479876d, local_de7c8de8, local_ef72d953, local_ab6a3f3a) archiválása csak a szerkesztő szavára.

## A kapitány mai döntései (a felhatalmazással)
- A `--ki18-kapu` szigorú marad: `lap` és `lista` hatókör is bukás. A KI16.6–KI16.8 csak teljes hatókörű számlálóval kész.
- BDB-ZAROJEL: nyitott, igazolt kivétel nincs.
- A lap „sajtóhiba” jelzése az `eredet` mezőből jöhet, tartalmat nem cserél.
- A nyers BDB-TSV archívum. A hibás angol igehelyek külön taskban javulnak (KI23.5).
- Az értelmes, de rossz helyen álló angol Thayer-szó mérhetetlen hibafajta: az ok leírása néven nevezi, a kapunak ez elég; a számláló a teljes adaton fut.

## Nyitott ügyek
- **`.claude/commands/lap-javit.md` 60. és 62. sora** a megszűnő BDB-javítótáblára mutat. A szerkesztő a 62. sor átírására igent mondott a BDB-gazdának; a gazda a közvetlen szavát kérte. A 60. sorra nincs engedély. A KI23.9-cel együtt rendezendő.
- **49 bevitt magyar igehely-javítás gyanús** (B78, a main-en is): KI23.5, a nyers hely áll vissza.
- **A tanúarchívum** (`D:\pardes_tanu\bdb\api`, 8292 fájl) egy gépen van, mentés nélkül: KI22.9.
- **#998** lezárása: a zárójeles része a KU17.2; előbb a tartalma átnézendő.
- A terv vizuális térképe a szerkesztő privát oldala, kézzel frissül: https://claude.ai/artifact/3b5PDJAj2AovsLAWXno8Fx

## Tanulságok
1. A terv előtt a kész munkát kell megkeresni a naplókban: a smoke-visszakövetést, a Sefaria-archívumot és a be nem vitt ítéleteket a szerkesztő kérdései hozták elő.
2. Digitális szöveg nem tanú attól, hogy nyomtatott mű: előbb mérni kell. A „2625-ből 2 rossz” szám a keresés pontosságát mérte, nem a szövegét.
3. Ami az adatból dolgozik, az az adat után jön; átolvasandó lap egyszer készül, a végén.
4. Amikor valami tervre vár, azonnal nézd meg, melyik futó munka veszti el az értelmét. Ma négy BDB-gazda telt meg, részben olyan kódon, amelyről a terv még döntött.
5. Mérőtask csak akkor kell, ha későbbi döntésen változtat; a 3.3 hatot ezért vett ki vagy vont össze.
6. A „kész” előtt a tervező utolsó válaszát is meg kell várni.
