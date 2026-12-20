# KI16: MiniMax-próbaterv a tiszta kódcsaládokra (sablon 12., röviden)

*Utóirat (2026-12-20): a kiadás előtti lezárási szabály (D51) óta a KI16-ban csak a két kiadandó lapon látszó hiba javul; a Thayer-fejglossza teljes kódjavítása (#1317 és a B0-9, 1457 Strong) a KU6-ra került, egy külön MiniMax-gazdához (a szerkesztő: „mehet 1/2”). Ez a terv a besorolás és a keret szabályaként marad érvényben.*

*Jóváhagyva: DT-F241ki16mm (a szerkesztő, 2026-12-20: „igen, mindhárom javaslatod szerint”).*

*A KI16-gazda (claude-opus-5-5), 2026-12-20. Alap: a kapitány üzenete (a szerkesztő, 2026-12-20: „igen, szólj a KI16-gazdának, de tervvel és mérésekkel”); minta: a KU11-próbaterv. Ez terv, a szerkesztő jóváhagyásáig MiniMax nem indul.*

## Röviden
- **Mit kapunk:** a KI16 családlistájának tiszta kódhibái (generátor, determinisztikus kimenet) okonként egy-egy javítást a MiniMax-M4-től. A Claude-oldal írja előre a piros elfogadási teszteket és a kérdésfájlt, majd integrál és ellenőriz.
- **Ma még nincs bontható lista:** a B0 mind gazdánál van (B0-1/2 bent; B0-3/4/5 #1317; B0-7/8 olvasó-csonk; B0-6 nálam, egysoros). A tényleges bontás a KI15 családlistájából jön; a lista érkezése után ezt a táblát töltöm ki, és a kitöltött tábla megy a kapitány elé, mielőtt az első futás indul.
- **Ár:** családonként 0,45–0,75 Claude-oldali session-óra (×1,7: 0,8–1,3), a csak Claude-os út 0,6–1,0 órájával (×1,7: 1,0–1,7) szemben. Hat családnál 2,7–4,5 óra (×1,7: 4,6–7,7) szemben 3,6–6 órával (×1,7: 6,1–10,2). A megtakarítás szerény, mert a legnagyobb tétel, a teszt mindkét úton a miénk.

## 1. Bontás okonként: mi megy a MiniMaxra
**MiniMaxra csak az a család megy, amelyre mind a négy igaz:**
1. az ok a kódban van (generátor vagy olvasó), adat és próza nem változik;
2. a helyes kimenet ítélet nélkül eldönthető (formai szabály: elválasztó, írásjel, címszint, igehely-alak, rendezés);
3. a javítás egy fájlon belül, egy megnevezett függvényben marad;
4. a hiba legalább kétsoros, nem egysoros.

**Nálam (Claude) marad:** ami lapra kerülő glosszát vagy prózát mérlegel (mi a meghatározás, mi a jó címke; pl. B0-3/4/5, L8, L9, L14), ami adat- vagy forráshiba (L12, L13), ami egysoros (B0-6), és ami több fájlon vagy rétegen át megy.

**Jelölt családok az A-listából** (`naplok/F241_KIADAS_HIBACSALADOK_2026-12-19.md`), ha a KI15 megerősíti őket a friss lapon: L16 címszint és ütköző alpontszám, L18 hiányzó szóköz, L19 könyvnév nélküli igehely, L20 kolofon-cellák, L24 szóismétlés egy cellában, L27 egyenes idézőjel, L7 tartomány-végpontok. Határesetek, amelyeknél a besorolás az okkeresésen múlik: L1, L2, L21, L23. Ami a friss lapon nem jön elő, az nem kerül sorra (csak a hiányt mérjük).

## 2. Mérce okonként (a futás előtt kész)
- Elfogadási teszt a meglévő tesztfájl mellé (`eszkozok/lapgen/tesztek/teszt_ki16_<ok>.py`), a lapról vett valós esettel és egy nem-esettel. Futás előtt a javítatlan kódon **pirosnak kell lennie**; ha nem az, a teszt nem mér, és nem indul futás.
- Számláló: `python eszkozok/hibaok_szamlalo.py --ok <OK>`, előtte és utána; az ismétlődő család új számlálót kap (D22), a `adat/hibaokok.tsv`-sor a PR utolsó commitjába (E49).
- Ahol a pontcímet érinti: `python eszkozok/pontcim_mero.py --lapi --alap <előtte> --valtozasok <tsv>`, 0 romlással.
- A meglévő tesztek zöldek: a lapgen-tesztek és a `python eszkozok/teszt_futtat.py --gyors`. A lapgen-futás a KI18-ban, a VPS-en.

## 3. Keret és megállás (a KU11 mintájára)
- **Futásszám:** családonként egy írófutás és legfeljebb két javítókör (`exec --continue`, a bukó tesztek kimenetével). Összesen legfeljebb 3 × a családok száma futás. A kvótát nem mérjük, a szerkesztő követi.
- **Hívás:** `mcode exec --cwd <klón> --model minimax/MiniMax-M4 --effort high --permission smart --max-steps 30 --timeout 25m --file <előszó> --file <kérdés_<ok>> -o <válasz_<ok>>`; javítókör `--max-steps 15 --timeout 15m`.
- **Párhuzam (D50):** családonként saját terminálfül, saját eldobható klón (`D:\Claude\Bible-Study\mm-ki16-<ok>`, a KU11 K0-lépésével: detached fej, remote nélkül, `CLAUDE.md` törölve) és saját kimeneti fájl; két család csak akkor fut párhuzamosan, ha nincs közös fájljuk.
- **Megállás, javítókör nélkül:** ha az engedélyezett függvényen vagy fájlon kívül bármi módosul, vagy ha a tesztfájl módosul. **Megállás két javítókör után:** ha egy elfogadási teszt még piros, vagy egy meglévő teszt bukik. Mindkét esetben a család a tesztekkel és a kérdésfájllal Sonnet-kódolóhoz megy, az ok a jelentésbe kerül.
- **Ellenőrzés minden futás után (én):** `git status --porcelain` és `git diff --name-only <K0>` az engedélyezett halmazon belül; a hunkok a megnevezett függvényben; a tesztek a 2. pont szerint.

## 4. Ellenőr és integráció
- **Független ellenőr: Opus** a MiniMax-diffre, csomag-PR-onként egy körrel (D46: rétegenként egy csomag). Indok: a szerző nem Claude (a KU11-terv indoka). A kérdései: a javítás az okot fogja-e vagy csak a tesztesetet; van-e új alulvágás vagy túlvágás a teljes adaton (a számláló és a pontcím-mérő kimenete alapján); a TSV-olvasás `split('\t')`-tel megy-e.
- **Integráció:** a klón diffje `claude/f241-ki16-<csomag>` ágra, a D: alatti worktree-be; a commit megnevezi, hogy a kódot a MiniMax-M4 írta. Gyors kapu, CI, KÉSZ a kapitánynak. A generált lapot érintő PR merge-e a kapitányé.

## 5. Mérések a jelentésbe (`naplok/F241_KI16_jelentes.md`), okonként
futások száma · falidő · javítókörök · elfogadási tesztek (piros előtte / zöld utána) · számláló előtte → utána · pontcím-romlás · meglévő tesztek · az ellenőr leleteinek száma · Claude-oldali tényleges session-óra (a csak Claude-os becsléssel szemben). Az első sor a mért lelet, számmal.

## 6. Kérdések a szerkesztőnek
1. **Besorolás:** rendben-e az 1. pont négy feltétele? Ezek döntik el, mi megy a MiniMaxra.
2. **Indulás:** a futás a kitöltött tábla után indul (a KI15 után); a kitöltött táblát még egyszer megnézed, vagy a kapitány jóváhagyása elég?
3. **Futásszám:** elfogadod-e a családonkénti egy írófutást és legfeljebb két javítókört?
