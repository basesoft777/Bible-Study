# F295 jelentés — szerkesztői-idézet-őr (E50)

**A szerkesztő szava:** „ilyen ne történhet meg hogy a saját szavaimat karcsúsitod” — a mért eredmény: a kapu a mai repón 829 szerkesztői idézetet lát 284 védett fájlban; a 700 utolsó main-beli merge visszajátszásán 3 merge-et jelzett, mindhárom valódi szabálysértés (a szerkesztő mondata kiesett vagy hivatkozás nélkül átkerült), hamis riasztás 0; a mutációs próbán (829 idézet törölve, ill. egy szava cserélve) 0 átengedés.

**Mért lelet:** 829 idézet / 284 védett fájl; visszajátszás 700 merge → 3 jelzett (3 valódi, 0 hamis); mutáció 0/829 törlés és 0/829 szócsere átengedve.

## 1. Mit épült

| Elem | Hol |
|---|---|
| E50 kapu (HIBA, fájlszintű, diff-alapú) | `eszkozok/ellenorzes/szabalyok.py` (`e49_szerkesztoi_idezet`), bekötve `futtat.py`-ban; SEMA 3.11 újragenerálva |
| a mag | `eszkozok/szerkesztoi_idezet.py` (repó-kapu `--alap`, memória-őr `--memoria [--rogzit]`) |
| tesztek | `eszkozok/ellenorzes/tesztek/test_szabalyok.py`, `E50Teszt`, 21 teszt (a meglévő 377 `test_szabalyok`-teszt a javítás után zöld; kivett, átírt, megrövidített idézet → bukik; áthelyezett és hivatkozott → átmegy; hivatkozás nélkül → bukik; törölt fájl; nem védett fájl; memória-főkönyv) |
| szabály, mért kár | `CSAPDAK.md` „A szerkesztő mondata nem rövidíthető”, a „Hol áll egy szabály” tábla új sora |
| döntés | `dontesek/uj/f295-szerkesztoi-idezet-or.md` (DT-F295a, technikai, DT920) |

## 2. A határ és a mérés (az idézet felismerése, hamis riasztás, hamis átengedés)

Felismerés: „…” idézet, legalább 3 szó és 10 karakter; előtte ugyanabban a sorban 100 karakteren belül „szerkesztő” (a szerkesztőbizottság nem) vagy „a te szavad / mondatod / kérésed”, vagy 85 karakteren belül „felhasználó” (a régi szóhasználat); ha a jelzés és az idézet között új mondat kezdődik (`.`, `!`, `?` és nagybetű), az idézet nem a jelzéshez tartozik. Egy idézet akkor veszett el, ha a régi fájlban védett volt, és az új fájlban már szó szerint, „…” között sem áll. Védett fájlok: `CLAUDE.md`, `IRANY.md`, `MUNKAMENET.md`, `CSAPDAK.md`, `DONTESEK.md`, `naplok/F*_IRANYITAS.md`, a briefek.

| Mérés | Eredmény |
|---|---|
| a kapu által látott szerkesztői idézet a mai repón | 829 (DONTESEK.md 445, IRANY.md 53, F241_IRANYITAS 53, F182 brief 29 …), 284 védett fájlban |
| visszajátszás: a 700 utolsó first-parent merge a main-en (2026-11-21-ig), base = `^1`, head = merge | 3 jelzett merge |
| ebből valódi | 3 — `34e0753bb` („Integrátor 150–200 ezer”, IRANY.md és MUNKAMENET.md, sehol nem maradt meg), `936012442` („én egy diffen mit ellenőrizzek. Te feledatod.”, IRANY.md, sehol nem maradt meg), `cc264edf9` („nem akarok visszaesést a régi laphoz képest”, F241_IRANYITAS.md → IRANY.md, a régi hely nem vett fel hivatkozást) |
| hamis riasztás | 0 a végső szabállyal. A közbülső változatok összesen 2 hamis riasztást adtak (a „felhasználó” szó egy MI-nyilatkozati mondat idézete előtt; a „szerkesztőbizottság”); ezeket a kizárás és a mondathatár szüntette meg. **A hangolás ugyanazon a 700 merge-ön történt**, ezért a 0 nem független mérés. |
| hamis átengedés (mutáció: minden idézet törlése, ill. egy szavának cseréje a saját fájljában; a többi fájl a mai) | 0 / 829 törlésnél, 0 / 829 szócserénél. A puszta „megvan máshol és a fájl megnevezi” szabály 388, ill. 384 törlést átengedett volna; ezért kell **új** hivatkozás (az említések száma nő). |
| nem mért / nem lát | a jelöletlenül átvett vagy átfogalmazott kérést (nincs „…”); a több sorra tört idézetet (a védett fájlokban kb. 9 sor, „szó szerint” jelöléssel is); az idézetet, ha a jelzés 100 (felhasználó: 85) karakternél távolabb áll; az eredeti idézés hűségét; a nem védett helyre (`naplok/`, `archivum/`, tesztfájl) hivatkozással átköltöztetett idézet későbbi törlését (ma kb. 114 ilyen sor van 51 nem védett fájlban); a szerkesztő saját javítását az idézetben (a kapunak nincs rá kiútja: a szerkesztő szavát csak ő javíthatja, ezért a javítás az ő döntése, a mondat a régi helyén változatlanul marad) |

**Az F243 karcsúsítás (`da86031df`, PR #887) esete.** A karcsúsító merge a repóban a szerkesztő mondatát („a döntéseket te hozod meg. a sessionok neked küldjék a kérdést”) a `CLAUDE.md`-ből a `DONTESEK.md`-be költöztette; a közbülső változat hivatkozás hiánya miatt jelezte, a végső nem, mert a mondat a `CLAUDE.md`-ben szó szerint megmaradt. A kárt, amelyből a feladat indult (a 11-03-i kérés a tanulságfájlból), a repó-kapu nem fogta volna meg: az a felhasználói memóriamappában esett ki. Azt a 3. pont helyi őre védi.

## 3. A tanulságfájl (felhasználói memóriamappa)

`python eszkozok/szerkesztoi_idezet.py --memoria <memóriamappa>` a mappa `.szerkesztoi_idezetek.json` főkönyvéhez méri a mai állapotot, ugyanazzal a szabállyal (kiesett vagy megváltozott idézet HIBA; átkerülés csak új hivatkozással); `--rogzit` rendben lévő állapotot ír vissza. Baseline rögzítve: 65 fájl, 195 idézet (az `archivum/` és a `MEMORY.md`). Észrevétel: a mai 24 soros `MEMORY.md`-ben csak kevés „…” szerkesztői idézet áll, a legtöbb az `archivum/`-ban; az őr az archívum idézeteit és a MEMORY.md-ből archívumba költözést őrzi.

**Kérdés az integrátornak (beállítás-módosítás, nem saját lépés):** automatikus futtatás hookkal. Javasolt: PostToolUse hook `Write|Edit` illesztővel, amely akkor fut, ha az érintett út a `C:\Users\bases\.claude\projects\C--Users-bases-Desktop-Bible-Study\memory\` alatt van, és lefuttatja `python <repó>\eszkozok\szerkesztoi_idezet.py --memoria <memóriamappa>`-t (bukásnál a hook hibával jelez; a `--rogzit`-et a session a sikeres ellenőrzés után maga futtatja). Addig a memóriát író lépés után a szkript kézzel futtatandó. A hookot nem állítottam be.

## 4. Technikai döntések (DT920)

- E-kód: az F294 folt-kapu is E49-et foglalt, és az ment be előbb (#1170, merge a8b38bd8); az integrátor döntésére (2026-12-10) a kapu E50 lett: a #1172 az origin/main-re rebase-elve, a `szabalyok.py`, `futtat.py`, SEMA 3.11, tesztek, CSAPDAK és ez a jelentés átírva, a közös fájlok ütközése a main javára feloldva.
- A hivatkozás-feltétel az említések számának növekedése (nem a puszta említés): mutáció mérte (fent).
- `nem_fugg` a briefben: a fájlszintű (nem tartalmi) függéseket (szabalyok.py, CSAPDAK.md) a 11 régi briefhez kézzel felülírtam, mert különben függési kör keletkezett.
- A `CLAUDE.md`-hez nem nyúltam.
- Törölt vagy átnevezett védett fájlnál elég, hogy az idézet másik fájlban szó szerint megvan (a régi hely nem hivatkozhat már).
- Elírás-javítás az idézetben is hiba: a szerkesztő szavát csak ő javíthatja (nincs kivételjelölő).

## 5. Folyamat

Modell: a session Opuson indult, menet közben a szerkesztő szavára Sonnetre váltott (az integrátor üzenete); a commitok `Co-Authored-By` sora a tényleges nevet viseli (Sonnet 5.5). Egy ág, egy PR, a befogadás ugyanazon az ágon (`foglalas/F295` az originen lefoglalva). A független ellenőr és a push előtti kapu eredménye a PR-ban.

## 6. A független ellenőr eltérései (egy javítókör)

Az ellenőr 6 eltérést adott; javítva: T1 (a feloldhatatlan ref nem HIBA: a 14 `E27Teszt` zöld, a teljes `test_szabalyok` 377 teszt a javítás előtt 1 bukással, utána zöld), T3 (a mondathatár tesztelve és a CSAPDAK-szakaszban dokumentálva; a pontosvessző nem mondathatár), T4 (a hivatkozás-feltétel és a memória-főkönyv tesztelve; a főkönyv minden említett `.md` nevet számol), T6 („ez nagy hiba” védett: küszöb 10 karakter), T5 (a jelentés commitolva), T7 (a döntéssor szövege, a brief `allapot: fut`). Megjegyzésként elfogadva és a jelentés 2. szakaszában kimondva: a nem védett helyre költöztetett idézet későbbi törlése, a több sorra tört idézet, a távoli jelzés.
