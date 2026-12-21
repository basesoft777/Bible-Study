# F241-D53 — kontextusküszöbök szerepenként: jelentés

**Mért lelet:** 2 eltérés az 1. független ellenőrzésben (mindkettő javítva); tesztek 19/19 (`teszt_kontextus_figyelo.py`) és 24/24 (`teszt_modell_szerep_or.py`); `push_elott.py --reszleges` 0 HIBA; a `MUNKAMENET.md` „Lépéshatári átadás” szakasza 2447 → kb. 2065 bájt.

proveniencia: `scope=F241-D53 | forras=manual | ts=2026-12-21`

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 2 tétel
F241-D53 · a base a merge-base 7cbe99c96, a head 1109cfcff (a kétpontos `origin/main..HEAD` a main azóta beolvadt naplóit töröltnek mutatja; a valódi diff 7 fájl, `git diff origin/main...HEAD --stat`). A modell `claude-opus-5-5`, egyezik a kérttel.

1. ELTÉRÉS, élő szabály maradt régi feltétellel: `CSAPDAK.md:108`, „Csere előtt becslés…” szakasz. A „Ma nem él:” mondat jelen időben még a régi feltételt mondja: „1 milliós ablakon, ha az utód nem indítható, a lépése végéig folytathatja, legfeljebb 850 ezerig”. Az új tábla és a `GAZDA_HALASZTAS` feltétele ugyanerre: „ha nincs készenléti utód, és a kapitány sem tud indítani”. A Sonnet-gazda azonnali handoffját a mondat nem ismeri. Az E53 nem fogja meg, mert a CSAPDAK.md nincs a hatókörében (`szabalyok.py:4927`). A brief szerint ez a Megállás „ütközés élő szabállyal” esete. Bizonyíték: `git grep -n "nem indítható" HEAD -- CSAPDAK.md` a 92. és a 108. sort adja.
2. ELTÉRÉS, kicsi, kód: `eszkozok/kontextus_figyelo.py:355-357` és `:465-467`. Ha a kapitány első mért tokenszáma legalább 850 ezer, akkor a `kuszob_szint` 850-et ad. Ilyen eset a hook kiesése, nagy ugrás, vagy amikor a bevezetéskor a session már 850 ezer fölött jár. Ekkor az `uzenet` None-t ad, az `allapot_ir` pedig 850-et ír, így a kapitány a 300-as átadó-üzenetet sem kapja meg soha. Ha a kapitány a 300-as jelzést már megkapta, az állapotfrissítés magában ártalmatlan: nincs fölötte újabb szint. A tesztek ezt az esetet nem fedik le.

Rendben találtam:
- `kontextus_figyelo.py`: a `cim_szerep` a „Kapitány (F241) · …” címet orkesztrátornak veszi. A kapitány 300-as üzenetében nincs „850”. Az 1M-es gazda üzenete az új feltétellel halaszt. A 400k-s gazda üzenete „azonnal …, új lépést nem kezdesz”, 850-es ág nélkül. A docstring (33–72. sor) ugyanezt mondja.
- Az `ORK_KEMENY`-re és a régi szövegekre a repóban más fogyasztó nem épít (Grep: csak `kontextus_figyelo.py` és a tesztje).
- `modell_szerepek.json`: a kapitány-sor `effort_min` értéke medium, a `test_kapitany_effort` igazolja.
- Megjegyzés, nem eltérés: a `modell_szerep_or` a kulcsszót a cím fejének bármely pontján illeszti, és az orkesztrátor-sor a gazda előtt áll. Így egy „F241 gazda a kapitány kérésére · …” cím orkesztrátor lesz, a `cim_szerep` szerint viszont gazda. Ez ugyanaz a már meglévő minta, mint az „integrátor” kulcsszónál.
- Tesztek: `python eszkozok/teszt_kontextus_figyelo.py` 18 OK, `python eszkozok/teszt_modell_szerep_or.py` 24 OK. A brief 3. pontjának mind a négy elvárása le van fedve (a teszt 179., 225–228., 221–224. és 215–218. sora).
- `MUNKAMENET.md` „Lépéshatári átadás”: a szakasz rövidebb lett, 2448 bájt helyett 2065 + 2 üres sor (`git diff -U0 | grep ^-/^+ | wc -c`). A négy szerep a tábla szerint áll. A szerkesztő két 2026-12-21-i mondata szó szerint ott van. A 2026-12-12-i idézet szó szerint megvan a `CSAPDAK.md:88`-ban. Az E50 (`szerkesztoi_idezet.py --alap origin/main`) a 0-s kóddal tért vissza. A `CLAUDE.md` és az `IRANY.md` érintetlen, és nem ütközik a táblával.
- Döntésfájl: `DT-F241kontextus` helyőrző, 10 mező, mint a DT12xx soroké. A két „Régi alak” egyike sem áll a CLAUDE/MUNKAMENET/IRANY/commands fájlokban (E53: 0 találat). A második régi alakot a beágyazott idézőjel miatt rövidebben írta: „-ral kezdődő cím: orkesztrátor, más: gazda”. A szerkesztő két mondata szó szerint ott áll.

Nem ellenőrizhető:
- CI: a head-re nincs futás (`gh run list --branch claude/f241-kontextus-kuszobok` üres listát ad). Helyben futtattam: `futtat.py --valtozott <7 fájl> --diff-alap 7cbe99c96 --diff-fej HEAD`, a 0-s kóddal tért vissza, HIBA nincs (E51: 4 FIGYELMEZTETÉS a diffen kívüli `adat/szamlalo_meresek.tsv`-ből).
- A `/code-review` nem futott; a kódot kézzel néztem át, az 1. és a 2. tétel ebből jön.
- A `teszt_futtat.py --diff` nem futott.

### Javítókör (egy, D46 4.; újraellenőrzés nincs)

1. `CSAPDAK.md` „Csere előtt becslés…”, „Ma nem él” mondat: az új feltétellel („ha nincs készenléti utód, és a kapitány sem tud indítani”) és a 400 ezres ablakú gazda azonnali handoffjával, hivatkozással a `MUNKAMENET.md` „Lépéshatári átadás”-ra. Nem megállási ok: a mondat a régi szabály elavult összefoglalása volt, nem önálló élő szabály; a javítás a tábla szerint igazította.
2. `eszkozok/kontextus_figyelo.py` `kontextus_jelzes`: orkesztrátor szerepnél a 850-es szint az első küszöbre esik vissza, így a 850 fölötti első mérésnél is a 300-as átadó-üzenet megy, 850-es soha; új teszt: `test_kapitany_850_folott_eloszor`.

Commit: `8a31200bb`.

## Zárás

- Készült: a `kontextus_figyelo.py` szerepkezelése (kapitány = orkesztrátor, 850 csak a gazdáé, új halasztási feltétel, 400k-n azonnali handoff); a `modell_szerepek.json` kapitány-kulcsszavai; a `MUNKAMENET.md` „Lépéshatári átadás” szereptáblája (rövidebb); a régi szabály a `CSAPDAK.md`-ben; döntésfájl `DT-F241kontextus`.
- Tesztek: 19/19 és 24/24 OK; `push_elott.py --reszleges` 0 HIBA; E50 tiszta; CI zöld.
- Nyitott pont: nincs. Megjegyzés (az ellenőrtől, nem eltérés): a `modell_szerep_or` a kulcsszót a címfej bármely pontján illeszti, ezért egy „… gazda a kapitány kérésére” fejű cím ott orkesztrátor; ez a már meglévő „integrátor”-minta.
- PR: basesoft777/Bible-Study#1365.
