# 241 KI23.12: gazda-átadó (2026-12-22)

Az előd: Claude Opus 5.6 (`claude-opus-5-6`), a 300 ezres küszöb fölött. Címzett: a kapitány, `local_3a375555-6d90-4ea8-b784-8f47f13b9c3a`. Az utódot a kapitány indítja.

## Mért állapot
- 1. PR: https://github.com/basesoft777/Bible-Study/pull/1423, fej `2edb79eb6`, KÉSZ, merge-re vár. Teljes kapu a VPS-en ezen a fejen: 0 HIBA, 71 lépés RENDBEN (2026-12-22); CI zöld. A kapitány a három megnevezett maradékkal jóváhagyta.
- Tesztek (`python eszkozok/beolvaszto/teszt_beolvaszto.py`, 2026-12-22, helyi gép): 55 teszt, 0 hiba.
- A 2. PR (D62) nincs elkezdve. A kódterve kész: `naplok/F241_KI23_12/kodterv_2.md`.

## Mit tud ma a beolvasztó
- Korábbi lánc sora későbbi lánc után is visszavonható, folytatható és mérhető. Azonos cellánál megáll, és megnevezi, mit kell előbb visszavonni.
- Elavulás-őr: `cella_hash` oszlop, vagy a `proveniencia` `cella_sha1=` értéke (a KI23.10 listái ezt használják). Az elavult sor kiesik, a többi beíródik.
- A használat és a korlátok: `eszkozok/beolvaszto/README.md`.

## Következő lépések (az utódnak)
1. Modell-ellenőrzés: a kért modell `claude-opus-5-6`; a kódolás alágensben (`kodolo-sonnet`, `model: sonnet`).
2. Ha a #1423 bent van: új ág `claude/f241-ki23-12-d62` a friss origin/main-ről, munkafa `D:/Claude/Bible-Study/f241-ki23-12-d62`. Írható: csak `eszkozok/beolvaszto/`; a célág a main.
3. **Első lépés a kapitány feltétele szerint:** a kulcsoszlop-hiba javítása (`kodterv_2.md` 0. szakasz): gépi megállás vagy helyes sorazonosítás, a hibát előállító teszttel. Vele a két alacsony maradék. A reprodukció: `ellenor_3.md` (b) szakasz.
4. A D62 a `kodterv_2.md` 1–6. szakasza szerint; ahol egymásnak ellentmondanak, a későbbi szakasz érvényes. A döntés szövege: `naplok/F241_IRANYITAS.md` D62.
5. Egy független Opus-kör (`fuggetlen-ellenor`, `model: opus`), a javítás után újraellenőrzés a különbségre; utána a teljes kapu a végső fejen a VPS-en; a PR leírásába mindkettő; KÉSZ a kapitánynak.

## Nyitott kérdés (a kapitány dönt)
- **A BDB verses (közvetett) tanúja magában elég-e?** A kapitányi döntés (2026-12-22, `local_80cb1342`) a `BDB_VERS` sort megnyithatónak mondta („elég”), 98%-os küszöb nélkül. A mainre került D62 szövege viszont az „egyedül is elég” mondatot csak a Sefaria BDB-szövegére írja, minden másra a két tanú egyikét. A 2. PR kódolása előtt tisztázandó; a kód mindkettőt tudja, csak a jegyzéksor `magaban` mezője múlik rajta.
- **Ki írja a `mert_tanuk.tsv` méréseit?** A láncoknak (KI23.5, KI23.9) a terv táblájában írási jog kell az `eszkozok/beolvaszto/mert_tanuk.tsv`-re.

## Amit a kód nem mond el
- **A „׳ a betűk után áll” szabály vakon alkalmazva hibát ír.** A „ד ׳בנה” sorban a jel a ד rövidítéséé. Ezért a szabály csak a héber futam első szaván léphet. Mérés: `python naplok/F241_KI23_12/geres_meres.py` (2026-12-22): 9251 hely, 5675 szakasz; a javaslattal 9619-ből 9617 egyezik, a 2 eltérés szóköz. A D62 8491-es száma más számlálás: az a javaslattal bíró sorokat méri.
- **Az újraellenőrzés megérte:** a súlyos hibát (csere rossz sorba) nem az első kör, hanem a javítás ellenőrzése találta meg. A kulcsfeloldás a motor legkényesebb része: ugyanaz a kulcs két állapotban két sort jelenthet.
- A 62 `[ET]`-sor a KI23.10 listáiban hosszabb környezettel áll (`ok=alaki:et_jel`), ezért alaki úton nem adható be; a KI23.4 a szabályból állítja elő újra.
- A tesztsort négy folyamatban futtasd, a tesztnevek szerint bontva: így kb. egy perc, sorosan két és fél.
- Az üzenethossz-hook 1200 karakternél megállít: a részlet fájlba megy.

## Fájlok ebben a mappában
`kodterv_2.md` (a 2. PR terve), `ellenor_1.md`, `ellenor_2.md`, `ellenor_3.md` (a független kör jelentései, változtatás nélkül), `geres_meres.py` (a ׳-szabály mérése, csak olvas).

## Munkafák és futó folyamatok
- `D:/Claude/Bible-Study/f241-ki23-12` (ág `claude/f241-ki23-12-visszavonas`, tiszta, pusholva): a merge után takarítható.
- `D:/Claude/Bible-Study/f241-ki23-12-atado` (ez az ág): a merge után takarítható.
- VPS: `~/wt-ki23-12-kapu` (leválasztott, tiszta; csak a kapuhoz készült): takarítható.
- Futó háttérfolyamat nincs.
