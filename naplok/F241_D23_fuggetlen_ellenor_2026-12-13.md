# F241-D23 — független ellenőrzés (2026-12-13)

Ellenőr: `fuggetlen-ellenor` alágens, modell `claude-opus-5-5` (a független ellenőr modellje Opus, F296, szerkesztői döntés 2026-12-13). Tartomány: `3782bd545..55ed34d3b` (11 commit), szint `teljes`. Lapok: `D:\Claude\scratch-d23\uj2\lexikon\` (javított generátor), `D:\Claude\scratch-d23\fej\` (javítás előtti).

**Eredmény: ELTÉRÉS: 7 tétel.**

## Eltérések súlyossági sorrendben

1. **Hamis olvasói tartalom, ISTENTISZT 4.14** (uj2 1050., 1059–1063. sor): a „**Hamis párhuzam** (a magyar kulcsszó áll, de az eredetiben nem a motívum szava)” címke és a lista feje („… a hozzá tartozó eredeti szó nem”) hamis: a 18 versből 17-ben a קָרָא áll (pl. Jób 27:10). Csak az összegző M7-mondat javult; a számláló nem méri.
2. **A K3 új ellentmondása, HAMART** (uj2 658., 680., 692., 695. sor): a „A szó áll, de általános használatban” kategória leírása („A lánc szava áll a versben, de köznapi értelemben”) 611 olyan versre is vonatkozik, amelynek saját sora „… szava áll bennük, de a lánc egyik szava sem” (רַע, אָלָה, אָבַל). A KATEGORIA-számláló (a) ága ezt nem méri.
3. **Az M7 „szókapcsolata” fordulata a HAMART egyszavas kulcsszavainál** (uj2 2226. sor) félrevezető (אֲדָמָה, אָרַר); a következő mondat „nem a motívum szava”-ként definiál. A szerkesztőre vár.
4. **CI-kapuk:** E26 — az ág `y` utótagú F241-döntéshelyőrzője a main-en már kiosztott név (DT1123, más tartalommal); a határkérdés nyitott tételének helyőrzője definíció nélküli hivatkozás. E46 — a `TERKEP.md` elavult.
5. **E17:** a sablontábla +10 sora bontási napló nélkül.
6–7. **Számláló-vakfoltok:** a LAPON-BELUL (b) csak a „**Hamis párhuzam** nincs” mintát keresi (az 1. pontot nem látja); a KATEGORIA (a) a K3 után az ellentmondást nem méri (2. pont). Megjegyzés: a HELYSZAM (c) az M1 `.helyek` alakját nem méri (ma hibát nem rejt).

## Rendben (OK)

Gyökérok-javítás minden kódváltozásnál (nem lapszintű folt); a sablonsorok és a döntések egyeznek (M1, M2, M3, M5, M6 betűre; az M5 folytatása, az M3 egyes száma, az M7 „A Károliban {n} vers” alakja és a K4 alanyesete dokumentált és indokolt); az adatjavítás csak a szándékolt sorokat érinti, provenienciával; a D22 maradéka név szerint nyitott (TEREMT 896; H0423 a beemeléskor; H7121 Hós 4:4 nem eldönthető, `scan H7121 --szakasz "Hós 4:1-4:19"` → n=0); az M2 „49 helye közül 48” és a K55-mondatok igazak; tesztek: `teszt_futtat.py --diff` exit 0, a változott lapgen-tesztek zöldek; kézi prózához és kiadott laphoz nem nyúlt.

## A gazda javítása

- 4: az `y` utótagú helyőrző → `DT-F241zy` (döntésfájl, sablontábla, konfig, tesztek); a határkérdés nyitott tétele törölve (lezárva: integrátori döntés, 2026-12-13 — a határ meglévő döntéseken áll, DT478; a Sir 3:55 már csoportosan kizárt); a `TERKEP.md` újragenerálva (`lapgen_terkep.py --ir`).
- 1–3, 6–7: szöveg- és címkekérdés — minta az integrátornak (D7), a számlálók a döntés után igazodnak.

## A CI-javítókör ellenőrzése (2026-12-13, az utód gazda köre)

Ellenőr: `fuggetlen-ellenor`, modell `claude-opus-5-5`. Tartomány: `31d1ce1ac..170448ae8` (6 commit: E1 proveniencia-cellák, F244 helyőrző-hivatkozás, K55 névelő, 4.14 „mögött”, DT-F241zzl, F282 helyszám 15/25/6, DT-F241zzm). Szint `teljes`.

**Eredmény: ELTÉRÉS: 4 tétel, mind alacsony súlyú.** Az 1–7. állításból 5 teljesen igazolt. A helyi `futtat.py --valtozott` kilépési kódja 0, az `ellenoriz.py` 0 sértést ad, az osztálykapu és a tesztje zöld. Nem ellenőrizhető: a „mögött” pontos 16-os száma (a B54-párosítás nem kérdezhető le), valamint a lap nélküli 6 motívum.

1. **E17:** a sablontábla a main-hez képest +13 sor, bontási napló nélkül (az ágon korábbról). → `naplok/F241_D23_sablon_bontas.md` (gépi, kulcsonkénti lista).
2. **Az `s4.p6.szo.ures.helyek` ismert sora** az n=0 kaput rossz helyre tette. → Javítva: a kapu a `szamitas/lxx.py`-ban van (KapuHiba: „nincs sora az 5. szakaszban”).
3. **A `0d52c9412` üzenete és kódkommentje** túlállított: a régi szűrés a kulcsos kombinációk tagjait zárta ki, nem „minden szót”, és a „nem állhat” állítás nem igazolt. → A komment javítva: megnevezi a két alapot (TAHOT/TAGNT, ill. B54), és kimondja a feltevést. A commitüzenet a push előtti ágon sem íródik át: ez a sor helyesbíti.
4. **A DT-F241zzm forrásmezője** idézet nélküli volt. → Az orkesztrátor szava bekerült. Az „orkesztrátor” szóhasználat a D26 szerint helyes.
