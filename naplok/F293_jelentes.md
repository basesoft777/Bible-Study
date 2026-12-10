# F293 — második záró friss olvasás (leállítva): jelentés

**Mért lelet:** az F286-alapvonal 186 helyéből **88-nak az idézete eltűnt** a mai lapról (T/H/I 5/52/31). A 8 részből 7 elkészült. Ezekben a friss olvasók **185 sort** adtak, mind átment az idézet-ellenőrzésen (0 kiesett). A jelölt sorokból **37 egyezik** az alapvonal egy-egy helyével („maradt”; egy közülük külső tudáson múlik), **120 új**, látható hely (44 S1, ellenőrizetlen), **28 új hely külső tudáson múlik**. A látható hibahelyek végső száma laponként (előtte 22/110/53 → utána) **nem készült el**, mert a mérés leállt.

**A szerkesztő szava:** „nem tartom indokoltnak az olvasást, ha láthatóan több hiba van az adatban” (az integrátoron át, local_4ac5f7b6). Az integrátor erre leállította a mérést: a futó olvasót leállítottam, újat nem indítottam. Az S1-ellenőrzés és a nem jelölt helyek kézi nézése nem futott.

`scope=TEREMT-001, HAMART-001, ISTENTISZT-001 (TUDOMANYOS), a claude/f241-okonkent e925080c fejéből (a PR nincs bent; az integrátor rögzítette) | forras=lapgen_helyszam.py --general a gépsorban (--kizarolagos, kilépés 0) → ~/.pardes/f293/fej; 7 friss opus olvasó alágens az F286 módszerével; naplok/F293_olvasoi_talalatok.tsv (371 sor) | ts=2026-12-10`

*Session: Záró olvasó 2 (claude-opus-5-5, VPS; a kért modell opus, egyezik) · indító: az integrátor (local_b40a6dd8, majd local_4ac5f7b6) · brief nélkül, az integrátor üzenete szerint · ág: `claude/zaro-olvasas-2`, PR nincs.*

## 1. Ami kész

| lap | alapvonal (F286) | ebből az idézet eltűnt | olvasó jelölte újra („maradt”) | idézet áll, nem jelölt (kézi nézés kellene) | új, látható (S1) | új, külső |
|---|---|---|---|---|---|---|
| TEREMT-001 | 23 | 5 | 6 | 12 | 24 (11) | 4 |
| HAMART-001 | 110 | 52 | 27 | 31 | 69 (27) | 24 |
| ISTENTISZT-001 | 53 | 31 | 4 | 18 (12 az olvasatlan részben) | 27 (6) — csak a 896–1618. sorból | 0 |
| **összesen** | **186** | **88** | **37** | **61** | **120 (44)** | **28** |

- **Az alapvonal** 186 hely, a jelentésben szereplő 185 helyett. Két forrásból áll: az F286-lista látható sorai (a 9 nem hamis S1 és az elvetett sor nélkül, 162), és a mérce 24 élő, nem jelölt helye (F286 jelentés, 3–4. pont). Az egy hely eltérés a T:584: az F286 kézzel bontotta a mérce-párjától, a listában mégis „maradt” áll.
- **Az idézet eltűnt:** a mai lap egyetlen sorában sem áll (`latszo`/`nyers` normalizálással). Ez nem bizonyítja a javítást, csak azt, hogy a szöveg megváltozott. Ha az új szöveg ugyanazt a bajt hordja, azt az olvasó új helyként jelöli.
- **Maradt:** az olvasói sor a mai lapon ±2 soron belül áll az alapvonal-idézettel, és a kettőnek legalább 12 karakteres közös szakasza van (az F286 szabálya). Egy olvasói sor egy alapvonal-helyhez tartozik. A HAMART 27 egyezéséből egy olvasói sor `kulso` alapú.
- **Új:** 120 látható új helyből 116-nak az idézete az F286-kori lapon is szó szerint állt, vagyis az F286 olvasója nem jelölte. Új szöveg 4 helyen van (H 3, T 1).
- **Kulcs:** a `<ID>_nyom.tsv` legbelső `hely`-sora az idézet kezdőpozícióján, ahol nincs ilyen, ott `-`. A forrásosztály a kulcsból jön (`idezet:` → adat, `proza:indoklas*` → indoklás-mező, `proza:` → próza, `-` → ismeretlen, a többi sablon).
- **A mérce** (`lapgen_helyszam.py`, az F267-helylista) a fej lapján élőnek mért 15/26/6 helyet; az F286 idején 16/45/12-t. A mérce vakfoltja (F286, 4. pont) továbbra is fennáll.

## 2. Ami nem készült el

- **Az ISTENTISZT-001 1–895. sorát nem olvasta senki.** Ezt az alágenst a leállításkor állítottam le. Az ISTENTISZT oszlop ezért nem lapszám.
- **Az S1 helyeket nem ellenőriztem élő lekéréssel.** Mind a 44 új S1 az olvasó ítélete. Az F286-ban az új S1-ek 25%-a (36-ból 9) nem bizonyult hamisnak.
- **A 61 „idézet áll, nem jelölt” helyet nem néztem meg kézzel.** Ezeknél nem tudni, hogy javultak-e (mint az F286 K32-mintájú 24 helye), vagy élnek.
- **Végszám nincs.** Ha mind a 61 hely élne, a jelölt 37 + 120 sorral együtt a T és a H jelölt helyszáma 42 (23 → 42), illetve 127 (110 → 127) lenne. Ez felső becslés, nem mérés: a nem hamis S1-ek és a javult helyek ebből még kiesnének.

## 3. A menet (technikai döntések, DT920)

- **Modell:** `claude-opus-5-5`, a kért opus; egyezik. Mind a 8 olvasó alágens opus volt.
- **Lapok:** a rögzített e925080c fej külön munkafában. A futtatás: `python eszkozok/gepsor.py futtat --kizarolagos -- python eszkozok/lapgen_helyszam.py --general --lapok ~/.pardes/f293/fej`, kilépés 0.
- **Bontás:** címsor-határon, részenként legfeljebb 112 ezer karakter. A bontó szkript igazolja, hogy a részek hézag és átfedés nélkül fedik a lapokat:

  | rész | sorok | karakter | állapot |
  |---|---|---|---|
  | TEREMT r01 | 1–907 | 108 573 | kész, 18 sor |
  | TEREMT r02 | 908–1331 | 61 328 | kész, 16 sor |
  | HAMART r01 | 1–643 | 95 248 | kész, 21 sor |
  | HAMART r02 | 644–1663 | 109 972 | kész, 25 sor |
  | HAMART r03 | 1664–2734 | 103 538 | kész, 45 sor |
  | HAMART r04 | 2735–3267 | 62 940 | kész, 28 sor |
  | ISTENTISZT r01 | 1–895 | 109 607 | **leállítva** |
  | ISTENTISZT r02 | 896–1618 | 75 952 | kész, 31 sor |

- **Olvasói utasítás:** a Z19 súlyossága és sorformátuma (`lap, szakasz, sor, idezet, baj, sulyossag, alap`). Az olvasó csak a saját részét és az utasítást nyithatta meg. Egy eltérés az F286-tól: ha ugyanaz a hiba sok sorban ismétlődik, legfeljebb 15 sort adhatott meg. Az F286 utasítása nem maradt fenn, ezt a korlátot én tettem bele.
- **Nem változott:** `eszkozok/`, `lexikon/`, `adat/` és a mérce.

## 4. A lista

`naplok/F293_olvasoi_talalatok.tsv`: az első sor a proveniencia, utána a fejléc. A `tipus` oszlop értékei:
- `olvaso` (185 sor): az `osszevetes` oszlop `maradt:<eredet>:<lap>:<sor>` vagy `uj:regi_szoveg` / `uj:uj_szoveg`.
- `f286_alapvonal` (186 sor): az `osszevetes` oszlop `eltunt:idezet_nincs`, `maradt:olvaso_sor_<n>` vagy `nem_jelolt:kezi`. A `sor` oszlop a mai lap sorait adja, ahol az idézet áll.

## 5. A 44 S1 külső ítélete és a saját ellenőrzés (az integrátor kérésére)

`scope=F293 44 új S1 olvasói gyanú, kivonat naplok/F293_s1_kivonatok.tsv | forras=openrouter:deepseek/deepseek-v4-flash (az integrátor futtatta helyben, 0,0057 USD) | ts=2026-12-10`; a saját ellenőrzés: `naplok/F293_s1_ellenorzes.tsv`, élő lekérés a repó adatából (claude-sonnet-5-5).

**Mért lelet:** a külső modell 44 S1 gyanúból 35-öt jelölt `hamis`-nak, 7-et `igaz`-nak, 2-t `nem eldönthető`-nek. A `hamis` ítéletek 10-es mintájából **6/10 egyezik a repó adatával**, 4/10 nem. A 2 `nem eldönthető` hely mindkettő igazolt hamis.

| minta (35 hamisból 10, egyenletesen szórva) | külső | saját |
|---|---|---|
| H:2381 | hamis | igazolt hamis* |
| H:297 | hamis | igazolt hamis |
| H:1085 | hamis | **nem hamis** |
| H:1441 | hamis | igazolt hamis |
| H:1887 | hamis | igazolt hamis* |
| H:3022 | hamis | igazolt hamis |
| H:3232 | hamis | igazolt hamis |
| I:1427 | hamis | **nem hamis** |
| T:150 | hamis | **nem hamis** (kategória-címke) |
| T:1213 | hamis | **nem hamis** |

\* A lapon az ellentmondás valódi és az adat is igazolja, de a hibás szám a *társ* mondatban áll (H:2381: a jelölt „49” helyes, a hibás a 2193. sor „48”-a; H:1887: a jelölt „17” helyes, a hibás a 965. és 2134. sor „15”-e). A szigorú mérce (a jelölt mondat hamis-e) szerint 4/10; a megengedő (a lapon van a jelzett ellentmondás) szerint 6/10.

- **Pótlás a mintán kívül:** H:1371 igazolt hamis (a 17 helyes, a tábla 15; a modell indoka más volt).
- **A 2 nem eldönthető:** H:3226 és T:1290 igazolt hamis: a forrástábla szakasz-oszlopa nem veszi fel a 10. és 11. szakaszt, pedig azok forrássora (TAHOT, TAGNT) megnevezi a forrást.
- **A modell hibáiról:** a H:1085-nél a tartományos adatsort (`Zsid 6:7-8`) két helynek vette; az I:1427 „a fordulat szavát” a név utáni szóra értette; a T:150 az adat kategória-címkéjét (`bezárt mélység`) a lap verscselekmény-leírásával állította szembe. A T:150 kategória-ítélete (nem hamis) egyezik az F286-éval.

**Okforrás a gazda 9-nek (a minta alapján, javítási ágra bontva):**
- **`kolofon.lista` (sablon): 11 hely.** A Kolofon forrástáblájának szakasz-oszlopa a 7., 10. és 11. szakaszt nem veszi fel, pedig forrássoruk megnevezi a forrást: H:3193, 3202, 3203, 3221, 3224, 3226, 3232 és T:1269, 1287, 1290, 1292. Közvetlenül igazoltam a H:3232, H:3226, H:3221 és T:1290 helyet; a többi ugyanazt a sorszerkezetet viseli. Egy javítás (a szakaszlista számítása) mind a 11-et megszünteti.
- **Számlálás-eltérés (sablon): H:2381 / 2193 (49 ↔ 48), H:1887 / 965 / 2134 / 1371 (17 ↔ 15).** A TAHOT és az adat a 49-et és a 17-et igazolja; a 4.10 „48 igehelyén” és az áttekintő tábla „15” hamis. Kulcsok: `s4.mondatok`, `d12.szo`, `s4.p9.sor.heber`.
- **Adat-eredetű: H:297** (az `elofordulasok.tsv` 1Móz 3:14 `funkcio` mezője, „minden későbbi tagja erre a szóra épül”) és **H:1441** (a BDB-forrás „24:11”-e, `idezet:B18`). A generátor javítása nem szünteti meg: az adat, ill. a BDB-konverzió dolga.
- **H:3022:** a 4.8 táblázat versszűrése kihagyja az 1Móz 9:25-öt (árar, TAHOT H0779), sablonszámítás (`s9`).

**Amit ez nem mutat meg:** a 35 `hamis` közül csak 10-et és az S1 `igaz` 7 helyet nem néztem meg; a 22 többi `hamis` sorára a 6/10 érték becslés, nem mérés. A mintavétel determinisztikus (a 35-ös lista 2., 5., 11., 13., 16., 19., 22., 27., 29., 33. sora), nem véletlen.
