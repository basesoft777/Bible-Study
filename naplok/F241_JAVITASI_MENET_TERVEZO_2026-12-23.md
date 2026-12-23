# F241 — a javítási menet felülvizsgálata: a Tervező válasza

- **Forrás:** friss, tiszta kontextusú Tervező (Opus), a válasz változtatás nélkül, a vonal alatt.
- **Dátum:** 2026-12-23.
- **Jóváhagyás** (a szerkesztő, szó szerint): „Igen, álljunk át” (F241-D83; az öt javaslat a 4. szakaszban).

---

*Tervező: tényleges modell Claude Opus 5.6 (`claude-opus-5-6`), a kért opusszal egyezik. Alap: origin/main 2c5ca7f32, 2026-12-23 kb. 12:15. Csak olvastam.*

## 1. Ajánlás egy mondatban
A terv sorrendje és az adatszabályok maradjanak; az eszközök és a kapuk körüli menetet szűkítsük, és minden adatlánc a KI23.3 mintájára, előkészítéssel induljon.

**Ahol a kép mást mutat, mint a megadott tények:**
- **A #1450 három köre eltér egy érvényes döntéstől.** A D46 4. pontja ezen a szálon csomagonként egy ellenőri kört ír elő, újraellenőrzés nélkül; a javítást teszt igazolja.
- **A KI23.9 már nem próbamásolaton áll.** A végleges beírás a saját ágán van (5138a4a60, 12:06; 5fda403e8, 12:15).
- **A hátralévő munka szinte teljesen soros.** A 21 nyitott KI-taskból 19 egyetlen függési láncon áll (a `fugg` mezőkből számolva); az első, a KI23.11, már csak jelölésre vár. Több szál ezen keveset segít.

## 2. Mi működött
1. **Vak ítélet beírás körül.** A KI23.2-ben 107 tanús cseréből 10-et hibásnak talált, a KI23.9-ben a 98% alatti csoportokat szűrte ki.
2. **Előkészítés írás nélkül.** A KI23.3 száraz próbája a beírás előtt hozta elő a kérdéseit; mind eldőlt, mielőtt a lánc sorra került.
3. **Első ellenőri kör kódon.** A #1450-ben 7, a #1439-ben 10 eltérés, köztük téves zöld és kettős beírás lehetősége.
4. **Mérés olyan listával, amelyet a mérő nem ismer.** A #1458-ban 52-ből 51 jó; a KI22.2 vak próbái hamis „jó” ítéleteket fogtak.

## 3. Hol ment el a munka
| # | Ok | Bizonyíték | Jelleg |
|---|---|---|---|
| 1 | A védőeszköz maga lett javítandó | #1450: 7 → 3 → 2 eltérés, 20 commit; a 3. kör mindkét tétele az előző javításból jött, a `kesz` parancs ritka git-eseteiről | mért |
| 2 | Változó adathoz kötött teszt | legalább 5 eset: `test_q1`/`q2`, Mik 5:1 (KI23.13), SECE-lista (KI23.11), BDB-tesztek (KI23.9), #1447 | mért |
| 3 | A terv száma vagy szabálya nem állt meg a teljes anyagon | szókötés 273 helyett 12; szórend 202 helyett 293; a „[…]” 1171 helye | mért (naplóból) |
| 4 | Koordináció | 12-22. 14:00 UTC óta 68 beolvadt PR-ból 35 átadó, döntés- vagy `kesz`-PR (cím szerinti besorolás, ±3) | mért |
| 5 | Kapitánycsere | 12-22. este és 12-23. 11:35 között 8 kapitány; a betanulás 116–158 ezer token a 300 ezerből | mért |
| 6 | Kapuidő | négy teljes helyi kapu 12-22-én: 43–53 perc | mért |

**Következtetés:** az 1. és a 2. ok a legsúlyosabb, mert a közös láncot állítja meg. A 4. ok PR-jai egyenként többnyire 3–4 perc alatt bementek; az áruk a kapitány fordulóiban van, ezt nem mértem.

## 4. Mit csináljunk másképp

**1. Az elszámolás tesztje ne legyen minden PR kapuja.**
- **Miért sürgős:** a #1450 a `teszt_elszamolas.py`-t a CI-be köti, amint a #1447 bent van. A teszt új ítéletfájlnál bukik, és a tárolt sorokat a mai adathoz méri újra. A hátralévő láncok viszont pont az adatot és a javítótáblákat írják; a KI23.9 a `bdb_forras_javitas.tsv`-t teljesen kiüríti. A piros ezért várhatóan láncról láncra visszatér (a kódból olvasva, nem futtattam).
- **Változás:** a #1450 menjen be, ahogy van. A kettő közül később beolvadó PR vegye ki ezt a sort az `adatvedelem_tesztek.py`-ból. Az elszámolás a KI23.5 előtt és a KI26.3-ban fusson újra, ott buktasson.
- **Érinti:** KI22.11, KI23.9, .3, .4, .5, .7, KI24.2, KI26.3.
- **Ár:** egysoros változás, a #1447 amúgy is szükséges kapujával.
- **Elhagyja:** a jegyzék utánírását minden új fájlnál.
- **Bevált, ha:** a következő két lánc nem kér jegyzékjavítást.
- **Korábban:** nem találtam nyomát.

**2. Vissza az egy ellenőri körhöz, próbafésüléssel.**
- **Változás:** kódnál egy Opus-kör. Második csak akkor, ha a lelet szerint hibás adat juthat be, és azt teszt nem tudja igazolni. A `kesz` parancs ritka esetei nem ilyenek. Merge előtt az érintett tesztek a célággal és a gyűjtőággal összefésülve is lefutnak.
- **Érinti:** #1456, #1447, KI23.6, KI16.6, KI25.1, KI26.1.
- **Ár:** PR-onként egy rövid tesztfutás.
- **Kiváltja:** a 2–3. kört. A #1450 2. köre talált valódi hibát is (`test_q1` a gyűjtőágon); ezt a próbafésülés is megfogta volna, ahogy a #1447 és a #1454 ütközését is.
- **Bevált, ha:** a #1456 egy körrel zár, és a gyűjtőágon utána nincs új piros.
- **Korábban:** az egy kör döntés (D46), de nem tartottuk be; a próbafésülés eddig csak átadói tanács.

**3. A maint csak a kapitány vigye a gyűjtőágba.**
- **Változás:** a gazda ága a gyűjtőágból indul, és csak azt hozza be. A közös éjszakai szabály 11. pontjának „a friss main legyen beolvasztva az ágadba” mondata kikerül; ez okozta a KI23.11 elutasított `kesz` jelölését. A KI23.9 után a gyűjtőágon egyszer fusson le a teljes kapu, merge és lapgenerálás nélkül.
- **Érinti:** KI23.3, .4, .5, .7, KI24.2, KI24.3. A KI23.9 már behozta a maint (12:09), ott a #1450 javítása kell.
- **Ár:** egy mondat, és egy 40–60 perces VPS-futás.
- **Elhagyja:** a „behozott fájl” esetek többségét; a KI24.3 előtt korán mutatja a hibát.
- **Bevált, ha:** a KI23.3 és a KI23.4 `kesz` jelölése elsőre átmegy.
- **Korábban:** nem; a köztes lapgenerálást a terv elvetette, ez nem az.

**4. Minden adatlánc első lépése a KI23.3-féle előkészítés.**
- **Változás:** írás előtt, másolaton: (a) a terv számainak újramérése, eltérésnél az új szám a mérce; (b) a szabály teljes változáslistája, külön a kieső jelekkel, hivatkozásokkal és elavuló hash-ekkel; (c) vak minta csoportonként; (d) minden szerkesztői kérdés egyszerre.
- **Érinti:** a KI23.4 előkészítése most indulhat, csak naplóba: egy korábbi tervezői mérés szerint a BDB-ág a Thayer-fordítást nem változtatja. A KI23.5 és a KI23.7 a KI23.9 után, a KI24.2 a KI24.1 után.
- **Ár:** láncanként egy előkészítő szakasz; a KI23.3-nál kb. másfél óra telt el az első és az utolsó commit között.
- **Kiváltja:** a beírás közbeni megállást és az utólagos visszaállítást.
- **Bevált, ha:** a KI23.4 beírása közben nincs új szerkesztői kérdés, és a listán kívüli változás 0.
- **Korábban:** részben. Az előre készített listákról a tervező 5–7% időnyereséget becsült; itt is a kevesebb megállás a cél, nem a nagy gyorsulás.

**5. Kevesebb tábla-PR.**
- **Változás:** a következő tábla-PR a hátralévő adatláncok `irhato` mezőjébe egyszerre írja be a visszatérő fájlokat (`hibaokok.tsv`, `hibaok_kivetel.tsv`, `licencek.tsv`, `SEMA.md`, a lánc saját tesztjei és ítélettáblái). Utána tábla-PR csak akkor, ha indulni kész task vár rá, különben kapitányonként egy.
- **Érinti:** KI23.3–KI24.2. A közös fájlok miatt az E45 sorrendjét újra kell futtatni.
- **Ár:** egy amúgy is esedékes PR bővítése.
- **Kiváltja:** a D66, D67 és D70 típusú utólagos bővítéseket.
- **Bevált, ha:** a következő két lánc nem kér `irhato`-bővítést, és a koordinációs PR-ok aránya egyharmad alá megy.
- **Korábban:** a kötegelt merge döntés (D42), a tábla-PR-okra nem érvényesült.

## 5. Mit ne változtassunk
- **Két tanú, 98%, vak minta:** ezek fogták meg a hibákat. A „[…]” esete azt mutatja, hogy a kieső jeleket is számolni kell, nem azt, hogy a küszöb rossz.
- **Gyűjtőág, egyetlen végleges lap:** a láncankénti main-merge a terv mérése szerint 10,8–12,6 óra gépidő volna 1,4–1,7 helyett.
- **Egy adatíró egyszerre:** a láncok közös fájlokat írnak.
- **A #1450-et ne írjuk újra és ne bontsuk szét:** fejezzük be.
- **Ne készüljön új koordinációs eszköz a kiadásig.**

## 6. A szerkesztőnek
A javítás iránya jó, a sorrendet nem érdemes felforgatni. A szótári hibákat az ellenőrzések tényleg megfogják, és a rossz javítások nagy részét még időben visszavettük. A munka jelentős része viszont nem a szótárakra ment, hanem az ellenőrző eszközök javítására, újraellenőrzésére és az átadásokra. Ezért egy ellenőrzési kör legyen a szabály, ahogy korábban már eldöntötted. Az egyik új ellenőrzés csak a fontos pontokon fusson, különben minden szótárjavításnál fölöslegesen megállítana. A következő szótáraknál előbb másolaton nézzük meg a teljes változást, és egyszerre hozzuk eléd a kérdéseket. Nagy gyorsulást nem ígérek, mert a hátralévő lépések egymásra épülnek; kevesebb megállást várok.

**Kérdés:** kipróbáljuk-e egyetlen kapitánynál, hogy 300 ezer helyett 400 ezer tokennél cseréljen? Ma a keretének 40–50%-a a betanulásra megy el. Az ára, hogy a végén minden lépése drágább. Javaslatom: igen, egy próbára, méréssel.

## 7. Bizonytalan
- Tesztet nem futtattam; az 1. javaslat várható pirosa a kód olvasásából következik.
- A VPS gépsorának naplóját nem láttam; a 40–60 perc az orkesztrátoré, a 43–53 perc a helyi gépé.
- A KI23.9 számait (1171, 1246, 683) nem mértem újra, és a 12:06-os beírás eredményét sem ellenőriztem.
- Azt, hogy a BDB-ág a Thayert nem érinti, a korábbi tervező a régebbi fejen mérte; a KI23.4 előkészítése ezzel kezdjen.
- A tokenfogyasztást szerepenként nem mértem.
- A `MUNKAMENET.md`-t és az `IRANY.md`-t csak részben olvastam; a #1450 kódját csak a jelentésekből és a tesztfuttatójából ismerem.

### Critical Files for Implementation
- C:\Users\bases\Desktop\Bible-Study\eszkozok\adatvedelem_tesztek.py (még csak a #1450 ágán)
- C:\Users\bases\Desktop\Bible-Study\eszkozok\elszamolas\teszt_elszamolas.py (még csak a #1447 ágán)
- C:\Users\bases\Desktop\Bible-Study\adat\terv_taskok.tsv
- C:\Users\bases\Desktop\Bible-Study\naplok\F241_IRANYITAS.md
- C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_088f545b-1e43-4322-992f-f3d5076f8c54\briefek\EJSZAKAI_KOZOS.md