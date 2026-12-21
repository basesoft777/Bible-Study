KÜLSŐ VÉLEMÉNY (Codex, csak olvasó) | modell=gpt-6.3-astra | effort=high | fajlok=eszkozok/lap_hibaszam.py, eszkozok/teszt_lap_hibaszam.py, naplok/codex_1354/bekotes_diff.txt, naplok/F241_KI16_TERV_2026-12-21.md | ts=2026-12-21T19:55:29+01:00

## Bírálati eredmény

**A kapu több úton is átengedhet hibás PR-t.** A legsúlyosabb rés a mérési adatok együttes kézi módosíthatósága, a hiányos alapmérés elfogadása és a lapbemenetek felismerésének hiányossága. `eszkozok/lap_hibaszam.py:641–645,671–677,697–715,733–737`

## Álnegatív leletek

**Kritikus — F2, kézzel előállítható mérés.** `eszkozok/lap_hibaszam.py:111,579–598,697–715,756–784` — A kapu a proveniencia szövegmintáját és a két fájl számbeli egyezését ellenőrzi. A gépi eredetet nem igazolja. Konkrét bemenet: a `KI-ATLAG/HAMART-001` száma 2-ről 0-ra változik kézzel, a találatlistából ugyanazt a két sort törlik, a proveniencia és a mért fej változatlan. A CI ezt elfogadja. Az újraszámolás csak megadott előnézeti mappával történik. `naplok/codex_1354/bekotes_diff.txt:174–180`

**Kritikus — F1, a régi lap új fejhez rendelhető.** `eszkozok/lap_hibaszam.py:717–731,800–815,824–838` — A `--meres` a megadott commitot feloldja, de a lapok származását nem ellenőrzi. Konkrét bemenet: a PR módosítja a `motivumok/HAMART-001.md` fájlt, majd a szerző a módosítás előtti négy lap mappájával mér az új `HEAD`-re. A gép szabályos táblát és listát ír, a mérési commit után nincs újabb lapbemenet-változás. A kapu zöld lehet.

**Kritikus — F3, hiányzó vagy olvashatatlan alapsor.** `eszkozok/lap_hibaszam.py:137–141,671–677,733–737` — Az alaptábla feldolgozási hibáit eldobja, teljességét nem vizsgálja. Az összehasonlításhoz létező alapsor kell. Konkrét bemenet: a main táblájából hiányzik a `F-TART/TEREMT-001` pár, a PR-ban ugyanennek a száma 100. Az F3 hallgat. Ugyanez történik, ha a feloldható alapból a `git show` nem tudja kiolvasni a táblát. A tényleges növekedés ilyenkor nem igazolt, a mérhetetlen állapot elfogadása viszont igazolt.

**Kritikus — F3, elavult helyi main.** `naplok/codex_1354/bekotes_diff.txt:175–178,216–223`, `eszkozok/teszt_lap_hibaszam.py:724–743` — A sikertelen frissítés csak figyelmeztetés. Feloldhatatlan vagy hiányzó diff-alap esetén a szabály a helyi `origin/main`-re támaszkodik. Konkrét bemenet: a valódi main-en `F-TART/TEREMT-001 = 2`, a helyi régi alapon még nincs alapmérés, a PR-ban 3. A meglévő teszt kifejezetten igazolja, hogy a tartalékalap mellett nincs F3.

**Kritikus — F1 és F6, törölt lapbemenet kiesik.** `eszkozok/lap_hibaszam.py:248–293,344–361,368–380,641–649,724–731` — Az importált modulok és a név alapján felismert adatfájlok halmaza az aktuális munkafából készül. A törölt fájl már nincs benne. Konkrét bemenet: a tesztben szereplő `adat/be.tsv` törlése, miközben a lapkód továbbra is említi, és nincs külön jegyzéksora. A törlés önmagában nem indítja a kaput. Mérőmódosítással és újraméréssel együtt az F6 is elmaradhat. A kiinduló fájlok a tesztben rendelkezésre állnak. `eszkozok/teszt_lap_hibaszam.py:56–57`

**Kritikus — F1 és F6, az importgráf nem teljes.** `eszkozok/lap_hibaszam.py:269–289,368–380` — Az abszolút importok feloldási alapjai között nincs a repó gyökere. Konkrét bemenet: az `eszkozok/lapgen/gen.py` fájlban `from eszkozok.kiejtes import X` áll. Az `eszkozok/kiejtes.py` módosítását a lezárás nem találja meg, ha másik felismert import sem vezet hozzá. A mérővel közös PR így elkerülheti az F6-ot. Az ilyen import tényleges előfordulása a teljes projektben **nem igazolt**.

**Közepes — F1 és F6, túl széles tesztkizárás.** `eszkozok/lap_hibaszam.py:104,368–389`, `naplok/codex_1354/bekotes_diff.txt:52–56` — A tesztfájlnév-minta az összes könyvtárra vonatkozik, még a jegyzék vizsgálata előtt. Konkrét bemenet: `konkordancia/test_forras.tsv` vagy egy aktív jegyzéksorban szereplő `adat/test_szotar.tsv`. Mindkettő kimarad, holott az előbbi könyvtár minden fájlja, az utóbbi pedig az aktív jegyzék alapján lapbemenet.

**Közepes — F1 és F6, bizonyos adatfájlnevek felismerhetetlenek.** `eszkozok/lap_hibaszam.py:107,350–361`, `naplok/codex_1354/bekotes_diff.txt:57–63` — A fájlnévkeresés négy kiterjesztésre és szűk karakterkészletre korlátozódik. Konkrét bemenet: a lapkód név szerint olvassa az `adat/szotar.yaml` vagy `adat/név.tsv` fájlt, amely nincs külön a jegyzékben. A név szerinti felismerés mindkettőt kihagyja. A tényleges projektbeli előfordulás **nem igazolt**.

**Kritikus — F4, a kész állapot eltüntethető.** `eszkozok/lap_hibaszam.py:601–611,678,739–754`, `naplok/codex_1354/bekotes_diff.txt:175–178` — A kész okok kizárólag a vizsgált fej állapotából származnak a CI-ben. A hiányzó vagy hibás fejlécű `hibaokok.tsv` üres készhalmazt eredményez. Konkrét bemenet: a main-en kész `KI-ATLAG` két találatát jóváhagyott kivétel takarja. A PR visszaállítja az okot `nyitott` állapotba, törli a kivételt, majd változatlan számmal újramér. Az F4 és F3 is hallgat. Más szabály megakadályozza-e ezt, **nem igazolt**.

**Kritikus — F5, a jóváhagyó döntés utólag törölhető.** `eszkozok/lap_hibaszam.py:321–340,392–394,641–645,667`, `eszkozok/teszt_lap_hibaszam.py:657–677` — A B51 döntésfájlok sem lapbemenetnek, sem kapufájlnak nem számítanak. Konkrét bemenet: egy érvényes kivétel kizárólag `DT1240`-re hivatkozik, majd egy következő PR kizárólag a `DONTESEK.md` fájlból törli ezt a döntést. Az E56 a döntések ellenőrzése előtt visszatér üres hibajegyzékkel.

**Közepes — F5, tetszőleges értelmetlen idézet elfogadható.** `eszkozok/lap_hibaszam.py:115–117,467–473,559–569` — Puszta idézőjel nélküli szöveg nem elegendő, de a szóellenőrzés egyszerű szóköz szerinti darabolás. Konkrét bemenet: `dontes=-`, `szerkeszto_idezet=„!!!!! !!!!! !!!!!”`, `indok=x`, `proveniencia=manual`, `db=2`. A három írásjelcsoport teljesíti a 15 karakteres és háromszavas vizsgálatot. A séma maga is csak alaki ellenőrzést ígér. `naplok/codex_1354/bekotes_diff.txt:96–99`

**Közepes — F5, létező, de tárgyidegen döntés is elegendő.** `eszkozok/lap_hibaszam.py:113–114,454–464,559–569`, `naplok/codex_1354/bekotes_diff.txt:139` — A kapu kizárólag a döntésazonosító előfordulását ellenőrzi. Konkrét bemenet: a `KI-ATLAG/HAMART-001` kivételéhez `DT-F241kikapu` szerepel. Ez a döntés a kapu működéséről szól, mégis elfogadható egy konkrét laphiba jóváhagyásaként. A teszt ezt zöld esetként rögzíti. `eszkozok/teszt_lap_hibaszam.py:706–707`

**Közepes — F7, szabálytalan döntésmező átmegy.** `eszkozok/lap_hibaszam.py:113,559–575`, `naplok/codex_1354/bekotes_diff.txt:96–104` — A `dontes` mezőben a kód részszöveget keres, a teljes mező alakját nem ellenőrzi. Konkrét bemenet: `dontes=ez nem döntés DT1240 xyz`, létező `DT1240` mellett. Másik példa: `dontes=akármi` és szabályos idézet. Mindkettő elfogadható, pedig a séma döntésazonosítót vagy `-` értéket ír elő.

**Közepes — F1, a bevezetési mentesség túlterjedhet a bevezető PR-on.** `eszkozok/lap_hibaszam.py:680–686`, `eszkozok/teszt_lap_hibaszam.py:616–643` — A mentesség feltétele a közös ősben hiányzó kapufájl. Konkrét bemenet: a kapu beolvasztása előtt elágazott PR később átveszi a kapufájlokat külön commitban, a közös őse továbbra is régi, a mérési táblája csak fejlécet tartalmaz, és módosítja a HAMART-lapot. A mentesség akkor is működhet, amikor a main-en már van kapu és alapmérés.

## Bekötés és hibakód

**Kritikus — az E56 hiányzó saját fájlnál csendben átenged.** `naplok/codex_1354/bekotes_diff.txt:165–173` — Konkrét bemenet: a PR törli az `eszkozok/lap_hibaszam.py` fájlt és módosítja a HAMART-lapot. A szabály `[]` értékkel tér vissza. A külön tesztlépés importálja a kapumodult, ezért a teljes CI átjutása ennél a példánál **nem igazolt**. `eszkozok/teszt_lap_hibaszam.py:26–27`, `naplok/codex_1354/bekotes_diff.txt:9–10`

**Kritikus — hiányzó változáslista esetén nincs ellenőrzés.** `naplok/codex_1354/bekotes_diff.txt:174–178`, `eszkozok/lap_hibaszam.py:632–645` — A szabály a `None` változáslistát üres listává alakítja, ezért a kapu saját diff-számítása sem indul el. Konkrét bemenet: `e56_lap_hibaszam(fajlok=None, diff_alap='origin/main', diff_fej='HEAD', esemeny='pull_request')` érvényes fejjel és tényleges lapváltozással. Az eredmény üres hibajegyzék. Hogy a CI diffhibánál ténylegesen ilyen értéket ad-e át, **nem igazolt**.

**Közepes — a teljes CI hibakódja nem igazolt.** `naplok/codex_1354/bekotes_diff.txt:1–10,178–184,204–223`, `eszkozok/teszt_lap_hibaszam.py:747–754` — A szabály bizonyíthatóan `HIBA` szintű találatokat ad vissza. Az új CI-lépés és a `push_elott` statikus listája a tesztprogramot futtatja. A teszt a `futtat.py` hívását szövegkereséssel ellenőrzi. Konkrét ellenpélda lenne egy olyan `futtat.py`, amely meghívja az E56-ot, de eldobja az eredményt. Ezt a teszt nem zárja ki. A teljes futtató és workflow hiányában a tényleges PR-hibakód **nem igazolt**.

**F3 — teljesen hiányzó alapnál nincs általános csendes átengedés.** `eszkozok/lap_hibaszam.py:632–640,671–677,887–894` — A CLI feloldhatatlan alapnál 2-es kódot ad, sikertelen saját diffnél F1 keletkezik, a CI-ből kapott `alap=None` pedig nem üres mérésnél szintén F1. A sekély CI-klón konkrét beállítása **nem igazolt**. `naplok/codex_1354/bekotes_diff.txt:1–10`

## Álpozitív és platformfüggő esetek

**Közepes — LF/CRLF miatt eltérő laplenyomat.** `eszkozok/lap_hibaszam.py:203–210,766–769,786–795` — A SHA-256 a nyers bájtokra készül. Konkrét bemenet: Linuxon LF-fel mért lap, Windows alatt ugyanaz a szöveg CRLF-fel. Az előnézeti ellenőrzés F2-t, a KI18-egyezés hibát adhat. A TSV-k CRLF-kezelése külön rendben van. `eszkozok/lap_hibaszam.py:185–191`

**Közepes — Git által idézőjelezett ékezetes útvonal.** `eszkozok/lap_hibaszam.py:157–165,180–182,368–380,724–728` — A Git fájllistáit soronként dolgozza fel, az idézőjelezett útvonalakat nem fejti vissza. Konkrét bemenet: a Git a `motivumok/Ábrahám.md` útját idézőjelekkel és oktális escape-ekkel adja vissza. Az út nem kezdődik a várt `motivumok/` előtaggal, így F1 maradhat el. Ez platformfüggő **álnegatív** is lehet. A döntésfájlok hasonló felismerési hibája téves F5-öt okozhat. `eszkozok/lap_hibaszam.py:454–464`

**Apró — UTF-8 BOM-os fejléc elutasítása.** `eszkozok/lap_hibaszam.py:139,185–191,480–485,531–536` — Konkrét bemenet: egyébként helyes, megjegyzés nélküli TSV, amelynek első mezője BOM-mal kezdődő `ok_id`. A fejléc-összehasonlítás F7-et ad. Hogy a projekt megengedi-e a BOM-ot, **nem igazolt**.

**Útvonal-elválasztó — önálló hibát nem találtam** a változott fájlok Windows-os `\` elválasztójának kezelésében. `eszkozok/lap_hibaszam.py:223–224,368–394`, `naplok/codex_1354/bekotes_diff.txt:174`

## Tesztlefedettség

**Mind a hét feltételhez van bukó teszt.** A teljes ág- és integrációs lefedettség nem igazolt. `eszkozok/teszt_lap_hibaszam.py:148–393,720–770`

| Feltétel | Igazolt bukó teszt | Lefedetlen lényeges eset |
|---|---|---|
| F1 | `eszkozok/teszt_lap_hibaszam.py:149–185` | Törölt bemenet, régi lap új fejjel |
| F2 | `eszkozok/teszt_lap_hibaszam.py:203–243` | Együtt módosított tábla és lista |
| F3 | `eszkozok/teszt_lap_hibaszam.py:251–259,440–460` | Hiányzó alapsor, olvashatatlan alaptábla |
| F4 | `eszkozok/teszt_lap_hibaszam.py:271–282,470–485` | Kész állapot visszavonása |
| F5 | `eszkozok/teszt_lap_hibaszam.py:306–317,697–707` | Döntés utólagos törlése, értelmetlen idézet |
| F6 | `eszkozok/teszt_lap_hibaszam.py:333–344,547–556` | Felismeretlen import, törölt lapbemenet |
| F7 | `eszkozok/teszt_lap_hibaszam.py:359–389` | Hibás döntésmező, ténylegesen hibás SHA |

**Apró — félrevezető SHA-teszt.** `eszkozok/teszt_lap_hibaszam.py:372–377` — A `test_bukik_rossz_sha_es_ismeretlen_ok` kizárólag a `PROZA-TENY` azonosítót cseréli `PROZA-X` értékre. A SHA mezőt érintetlenül hagyja.

**A bírálat statikus.** A teszteket nem futtattam, mert ideiglenes fájlokat és Git-repókat írnak. `eszkozok/teszt_lap_hibaszam.py:51–82,88–98,122–124`

---

## Besorolás (a kapitány, 2026-12-21; `codex-biralat` 4. lépés)

*Eltérés a futtatásban:* a hívás a burkoló akkori alapmodelljével (`gpt-6.3-astra`) ment, modell megadása nélkül; a szerkesztő 2026-12-16-i szabálya szerint astra nem kérhető. A burkoló alapértéke ezért `gpt-6.1-sol`-ra változik, az astrát elutasítja (a szerkesztő, 2026-12-21: „Igen, írd át sol-ra”).

*Döntés* (a szerkesztő, 2026-12-21, a gyorsításra: „mehet mindhárom”): a leletek **kapitányra várnak**, és egy külön javító-PR viszi őket (`claude/f241-ki16-4-kapu-codex`, a KI16.5 mérő-utódja), **a KI16.6 beolvasztása előtt**. A #1354 ezzel beolvadhat: a kapu a KI16.5 alapmérés előtt egyetlen lapbemenet-PR-t sem enged át, a javító ágak a KI16.6 előtt nem olvadnak be, így a rés addig nem nyílik ki. A D46 4. egy köre a #1354-en lefutott (Opus, 7 lelet javítva); ez a szerkesztő kifejezetten kért külön bírálata.

| # | lelet | besorolás |
|---|---|---|
| 1 | F2: a tábla és a lista együtt kézzel módosítható | kapitányra vár: a terv mentése a `kesz` sha256-os újraszámolása a kapitány gépén; a javító-PR döntse el, kell-e a CI-ben is ellenőrzés (pl. a lista sha-ja a táblában) |
| 2 | F1: régi lap új fejjel (`--meres` a lapok származását nem nézi) | kapitányra vár → javító-PR |
| 3 | F3: hiányzó vagy olvashatatlan alapsor | kapitányra vár → javító-PR (a hiányzó alapsor bukás, ha a main táblájában van alapmérés) |
| 4 | F3: elavult helyi main tartalékalap | kapitányra vár → javító-PR |
| 5 | F1/F6: törölt lapbemenet kiesik | kapitányra vár → javító-PR |
| 6 | F1/F6: abszolút import (`from eszkozok.…`) | kapitányra vár → javító-PR, előbb mérés: van-e ilyen import a lapgen-láncban |
| 7 | F1/F6: túl széles tesztnév-kizárás | kapitányra vár → javító-PR |
| 8 | F1/F6: adatfájlnév-felismerés (kiterjesztés, ékezet) | kapitányra vár → javító-PR, előbb mérés |
| 9 | F4: a kész állapot visszavonható | kapitányra vár → javító-PR (a main-en kész ok nem válhat nyitottá a kapu bukása nélkül) |
| 10 | F5: a döntés utólag törölhető | kapitányra vár → javító-PR |
| 11 | F5: értelmetlen idézet | kapitányra vár → javító-PR |
| 12 | F5: tárgyidegen DT | kapitányra vár → javító-PR, a teszt 706–707. sora is |
| 13 | F7: a `dontes` mező alakja | kapitányra vár → javító-PR |
| 14 | bootstrap túlterjedhet | kapitányra vár → javító-PR |
| 15 | hiányzó saját fájlnál `[]` | kapitányra vár → javító-PR |
| 16 | `fajlok=None` → nincs ellenőrzés | kapitányra vár → javító-PR |
| 17 | a CI hibakódja nem igazolt | kapitányra vár → javító-PR (egy szándékosan bukó próba a CI-ben vagy teszt a `futtat.py` kimenetére) |
| 18 | álpozitívok: CRLF, idézőjeles ékezetes út, BOM | kapitányra vár → javító-PR |
| 19 | apró: félrevezető SHA-teszt | kapitányra vár → javító-PR |