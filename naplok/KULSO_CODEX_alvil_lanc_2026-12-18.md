# ALVIL-001 — döntés-előkészítő összesítő, 2026-12-18

## Tényleges modellek, lépésenként

| Lépés | Modell | Azonosítás forrása |
|---|---|---|
| 1. Kódból és adatból független újralevezetés | gpt-6.1-sol | A főmenetet végző alágens indításának `spawn_agent` konfigurációja: `model=gpt-6.1-sol` |
| 2. Opciók és számbecslés | gpt-6.1-sol | Ugyanazon főmenet futtatási konfigurációja; a számlálások helyi Python `-B` futások |
| 3. Vak második vélemény | gpt-5.6-luna | Saját `spawn_agent` hívás: `task_name=alvil_vak_luna`, `model=gpt-5.6-luna`, `fork_turns=none`; a modell válasza is ezt nevezte meg |
| 3. Összevetés és összesítő | gpt-6.1-sol | A főmenet indítási konfigurációja |

A részletes opciók: [KULSO_CODEX_alvil_lanc_2_lehetosegek_2026-12-18.md](KULSO_CODEX_alvil_lanc_2_lehetosegek_2026-12-18.md). Csak ez a két új napló készült; kritériumátírás, határdöntés, commit és push nincs. DeepSeek-eredményt nem olvastam. A szülőutakon és az érintett alkönyvtárakban nem találtam alkalmazható AGENTS.md-t. Mindkét célfájl hiányzott a munka kezdetén.

## A döntés alapja

**A motívum meghatározásának szoros kivonata** (`motivumok/ALVIL-001.md`, Kivonat; az `adat/motivumok.tsv` meghatározásmezője jelenleg üres): a halottak birodalmát követi a héber seól és az újszövetségi hádész előfordulásain át. A Seol minden ember közös végállomása, ahol elnémul a dicséret, mégsem esik kívül Isten hatalmán: ő levisz és felhoz. Ívének két ószövetségi ígérete Zsolt 16:10 és Hós 13:14; újszövetségi idézésük ApCsel 2:27, 31 és 1Kor 15:55. A görög szó az ÓSZ-fordításban összeköti a két szövetséget; a Jelenésekben a halottak birodalmának kulcsai Krisztusnál vannak, végül a tűz tavába vettetik. Azonosságtípus: lexikai.

**A negatív kritérium pontos szövege** (`adat/motivumok.tsv`, ALVIL-001):

> A versben a héber szövegben a שְׁאוֹל (seól), az Újszövetségben a Károli alapszövege (TR) szerint a ᾍδης (hadész) szó áll; ahol a kritikai kiadások ettől eltérnek, a lap jelöli (1Kor 15:55). Ahol a Károli sírt, koporsót, poklot vagy mélységet ír, de az eredetiben más szó áll (a temetkezési sír, a verem, a pusztulás helye, a görög tartarosz), az nem tartozik ide; a תְּהוֹם (tehóm) és az ἄβυσσος (abüsszosz) kozmikus mélysége sem.

## 1. lépés — egyezik az újralevezetés

**Eredmény: H7585, kizárólag Zsolt 16:10. Eltérés nincs, a következő lépés elvégezhető.**

1. Az előfordulástábla 74 ALVIL-001 sorában a `gerinc_elem` és a `strong` egyaránt 64 H7585 és 10 G0086 értéket ad. A sorok közül az egyetlen héber Strongból álló hordozó H7585; a görög elem nem lesz héber lánc-szó.
2. A negatív kritérium nem nevezi meg a láncot a `lanc_mag` által olvasott szerkezettel. Az első Peshat-részszintű sor Zsolt 16:10; ebben a könyvben a Peshat-fejezettartomány 16–16. A további Peshat-részszintű sorok más könyvekben állnak (ApCsel 2:27, 31; Luk 16:23; Jel 6:8), ezért a tartományt nem bővítik.
3. E tartományból a saját motívumversek és a TAHOT-beli H7585 helyei közös halmaza egyetlen vers: Zsolt 16:10. A TAHOT ragozott alakja `שְׁא֑וֹל`; a Károli: „Mert nem hagyod lelkemet a Seolban; nem engeded, hogy a te szented rothadást lásson.” A naplózás nélküli `lekerdez.py scan H7585 --szakasz 'Zsolt 16:10'` ezt 1 verssel, 1 tokennel igazolta.

A levezetés forrása a sablon „A 4.11 visszhang-blokk szabályai” 0. pontja és hiánymondatai, a SEMA 2.53 „A lánc honnan jön”, valamint `_lanc_szavak` és `lanc_mag` a kijelölt kódhelyeken. A lánc nem a kinyerő tábla soraiból és nem a héber szó összes előfordulásából származik. A jelenlegi egyverses állapot fennmaradásához is kifejezett szerkesztői szó szükséges.

## 2. lépés — a rögzített lehetőségek

| Opció, megnevezés | Láncversek száma | Visszhangblokk ÓSZ-adatsorai | Becsült Targum / Vulgata / LXX forrás–vers hely | Kockázat |
|---|---:|---:|---|---|
| A — az egyverses lánc marad | 1 | 1 | 1 hiányjelzés / 1 / 1; összesen 3, ebből 2 vizsgálható | Nincs több versen mérhető láncbeli azonosság; Hós 13:14 és Zsolt 49:16 a láncon kívül. Kritériumütközés: 0. |
| B — az 1Móz 37–44 lánca | 4 | 1 | 4 / 4 / 4; összesen 12 | Mindkét központi ígéret kimarad a láncból; a gyászformulára összpontosít. Kritériumütközés: 0, mert a „sír/koporsó” mögött mind a négy versben H7585 áll. |
| C — a Zsolt 16–49 lánca | 6 | 1 | 6 hiányjelzés / 6 / 6; összesen 18, ebből 12 vizsgálható | Értelmező fejezethatár; a gonoszok sorsát is tartalmazza; Hós 13:14 és a későbbi zsoltári helyek kimaradnak a láncból. Kritériumütközés: 0. |
| D — a Zsolt 6–141 lánca | 15 | 1 | 15 hiányjelzés / 15 / 15; összesen 45, ebből 30 vizsgálható | Széles, könyvön belüli lexikai sor, nem egy elbeszélés; nagyobb vizsgálati munka; Hós 13:14 és a többi könyv helyei kimaradnak a láncból. Kritériumütközés: 0. |

**A táblázat minden opciónál 1 H7585-sort, benne 3 összesített fordításcellát jelent; a 3 / 12 / 18 / 45 becslés ezzel szemben forrás × vers munkacella.** Nem kinyert vagy ellenőrzött megfelelők darabszáma, és nem az `n/N` arányszám előrejelzése. Kódhely: `eszkozok/lapgen/szamitas/hatastortenet.py:422` és `:494`; ókori kinyerési sor vagy lánc hiányában `:417` szerint a blokk elmarad, így az 1 sor szerkezeti becslés. Az esetleges betoldássorok és az ÚSZ-ág ezen felüliek, számukat nem becsültem.

Az Onkelos a zsoltári helyeket nem fedi; ezeknél a szabály szerinti Targum-hiánymondat kell, és nem számítanak a Targum nevezőjébe (`hatastortenet.py:434`). A genezisi 4 Targum-hely csak a könyvi lefedettség alapján tervezhető. A Vulgata/LXX számai szintén tervezett vizsgálati helyek; a forrás megléte és a szómegfelelés nincs itt tanúsítva. Kinyerés nélkül „a megfelelő kinyerése még nem történt meg”; ellenőrizetlen sorral „nincs ellenőrzött adat”; ellenőrzött, alak nélküli sorral „nincs megfelelő szó”.

**Pontos javasolt szövegek és láncversek:**

- **A:** „A szó lánca egyverses marad: Zsolt 16:10.” Láncverse: Zsolt 16:10.
- **B:** „A szó az 1Móz 37–44 láncára négy versben tartozik (37:35, 42:38, 44:29, 44:31).” Láncversek: 1Móz 37:35; 42:38; 44:29; 44:31.
- **C:** „A szó a Zsolt 16–49 láncára hat versben tartozik (16:10, 18:6, 30:4, 31:18, 49:15–16).” Láncversek: Zsolt 16:10; 18:6; 30:4; 31:18; 49:15; 49:16.
- **D:** „A szó a Zsolt 6–141 láncára tizenöt versben tartozik (6:6, 9:18, 16:10, 18:6, 30:4, 31:18, 49:15–16, 55:16, 86:13, 88:4, 89:49, 116:3, 139:8, 141:7).” Láncversek ugyanezek, a 49:15 és 49:16 külön vers.

A megfogalmazások a HAMART-001 és TEREMT-001 kritériumaiban ténylegesen használt „… láncára” szerkezetet követik; az ISTENTISZT-001 nem tartalmaz ilyen tartománymegnevezést. Egyik opció sem jelent új motívumvers-felvételt vagy kizárást. A fejezetköz saját, H7585-öt tartalmazó motívumversei kerülnek a láncba, közbeeső szó nélküli versek nem. A C hat verse hét, a D tizenöt verse tizenhat H7585-tokent tartalmaz; a munkacellát versenként számoljuk.

## 3. lépés — vak második vélemény és összevetés

Az opciófájl létrehozása után, a Luna indítása előtt a saját D-javaslatomat az irányító szálnak küldött üzenetben rögzítettem. Luna `fork_turns=none` mellett csak a fenti négy opciót, a meghatározás szoros kivonatát és a pontos negatív kritériumot kapta; az első kéz ajánlását, a beszélgetés előzményeit és más fájlok eredményeit nem. Eszközhasználatot és fájlolvasást nem kértünk tőle. A válasz a kapott opciók szerkesztői mérlegelése, nem független adataudit.

**Saját javaslat — gpt-6.1-sol:** D, mert a lexikai azonosságot az összes zsoltári H7585-helyen, a jelenlegi Zsolt 16:10 horgony megtartásával, tematikus válogatás nélkül mutatja meg.

**Vak javaslat — gpt-5.6-luna:** D, mert a teljes zsoltári seól-anyag a halottak helye, az ítélet, a kiáltás, a szabadulás és az isteni jelenlét használatait együtt őrzi meg.

**Egyezés:** mindkét kéz D-t ajánlja a lexikai azonossághoz; egyik sem állítja, hogy ez a teljes ÓSZ–ÚSZ ívet vagy mindkét központi ószövetségi ígéretet lefedné. **Eltérés/kiegészítés:** az első választásban nincs eltérés; Luna C-t külön tartalékként megnevezi egy sűrített teológiai ívhez, az első kéz nem adott tartalék sorrendet. A határ ettől még nem eldöntött: a `lanc_mag` jelenlegi szerkezete egy könyvet és fejezetközt olvas, ezért többkönyves láncot egyik opció sem biztosít.

## Kérdés a szerkesztőnek

A halottak birodalmának motívumához melyik láncot választod: A — maradjon a Zsolt 16:10 egyverses lánca, B — az 1Móz 37–44 négy verse, C — a Zsolt 16–49 hat verse, vagy D — a Zsolt 6–141 tizenöt verse?
