# Csapdák — a CLAUDE.md szabályainak indoklása és részletei

*A `CLAUDE.md` minden kérésben betöltődik, ezért ott csak a szabály magja áll, egy-két sorban (F189, 2026-11-11; F243). Az indoklás, a mért kár és a részletek itt vannak; a feladathoz kötött szabály a „Hol áll egy szabály” szerinti célfájlban. Ha egy szabály a `CLAUDE.md`-ben és itt is áll, és a kettő eltér, a `CLAUDE.md` az irányadó. Ezt a fájlt akkor nyisd meg, ha a szabály oka vagy a részlete kell.*

## Hol áll egy szabály

*A `CLAUDE.md` „Ezt olvasd, ezt ne” táblájának utolsó sora mutat ide (egy szabály, egy hely; F184).*

- lapszabály → `sablonok/6_PaRDeS_lexikon_oldal_sablon.md`;
- forrás- és cikkszabály → `sablonok/9_PaRDeS_motivum_forras_sablon.md`, a próza promptja `sablonok/10_PaRDeS_U3_proza_prompt_sablon.md`;
- adatszabály → `adat/SEMA.md` (a gépi kapuk listája: 3.11, generált);
  - generált vagy adathiba javítása: az ok javul, nem a lap (javítósor csak okhoz kötve, számlálóval) → ez a fájl, „Az ok javul, nem a lap”; gép: E49, táblák: `adat/SEMA.md` 2.88–2.89;
  - a küszöb alatti lexikonmotívumokkal nem foglalkozunk (DT1036) → `adat/SEMA.md` 2.85, gép: E47;
- munkamenet-lépés → `MUNKAMENET.md` (a lépés és a hivatkozás, a szabály szövege nem); a munkamenet részletszabályai (rövid sávok, szereposztás, átadás, talált hiba) is ott;
- push csak a saját `claude/…` ágra (a `main`-re és más ágra soha; `--force` csak `--force-with-lease`) → gép: a `git push` előtti hook `eszkozok/push_or.py` (teszt: `eszkozok/teszt_push_or.py`; döntés: DT1196, a saját ágra pusholás joga és a kapu);
- ellenőrzőt érintő PR címe „[ELLENŐRZŐ]” előtagú → gép: `szabalyok.py` E16 és a `gh pr create|edit` előtti hook `eszkozok/pr_cim_or.py`; a session címe indulás-időpontos → `eszkozok/session_cim_or.py`;
- a független ellenőr (és az állítás-ellenőr) subagent mindig Opus (a szerkesztő, 2026-12-13) → gép: az `Agent|Task` előtti hook `eszkozok/ellenor_modell_or.py` (más `model`-nél elutasít; teszt: `eszkozok/teszt_ellenor_modell_or.py`); a kódos diffnél az első lépés a `/code-review` `medium` (`.claude/agents/fuggetlen-ellenor.md`, menet 3. pont);
- az alágens-hívás `model` családja az agent-definíció (`.claude/agents/<név>.md` `model:`) családja (a szerkesztő, 2026-12-14: „Elleneőrizd hogy a modell kiválasztás - az alágensekben is - megfelel e a szabályoknak”) → gép: ugyanaz a hook, `eszkozok/ellenor_modell_or.py` (eltérő családnál elutasít a helyes névvel; teszt: `eszkozok/teszt_ellenor_modell_or.py`);
- a `hibaok-kereso` írástilalmát az eszközlistája adja (Read, Grep, Glob; Bash nélkül; `.claude/agents/hibaok-kereso.md`); szöveges Bash-szűrő nem lehet biztonsági határ (a #1210 négy Opus-köre);
- kontextus-küszöb (kapitány és gazda: 300 ezer, lépéshatáron, átadó; D42, D45; a szerkesztő, 2026-12-20) → gép: a PostToolUse- és PreCompact-hook `eszkozok/kontextus_figyelo.py` (ablaktábla: `eszkozok/kontextus_ablak.json`; teszt: `eszkozok/teszt_kontextus_figyelo.py`); a szöveg: `MUNKAMENET.md` „Lépéshatári átadás”; átmenetileg 500 ezernél kötelező csere (a szerkesztő, 2026-12-23) → gép: `eszkozok/kemeny_csere_or.py` (teszt: `eszkozok/teszt_kemeny_csere_or.py`), kapcsoló: `adat/kapu_modok.tsv` `kemeny_csere`;
- külső modell (Codex) csak olvasó bírálatra (a szerkesztő, 2026-12-13) → ez a fájl, „Külső modell (Codex) — csak olvasó bírálat”; gép: `eszkozok/codex_biralat.py` és a Bash/PowerShell előtti hook `eszkozok/codex_or.py` (tesztek: `eszkozok/teszt_codex_biralat.py`, `eszkozok/teszt_codex_or.py`; döntés: DT1201);
- a session modellje és minimális ablaka szerepenként (a szerkesztő, 2026-12-13) → `eszkozok/modell_szerepek.json` (az egy hely); gép: a `start_session` előtti hook `eszkozok/modell_szerep_or.py` (teszt: `eszkozok/teszt_modell_szerep_or.py`);
- a gazdaindítás előtti függés-ellenőrzés (main-en kell / lapot generál / ütközik; a szerkesztő, 2026-12-19: „Igen, készüljön”) → `.claude/commands/gazda-indit.md` 5. pont; ügynök: `.claude/agents/inditas-tervezo.md`; gép: a `start_session` előtti hook `eszkozok/inditas_fugges_or.py` (teszt: `eszkozok/teszt_inditas_fugges_or.py`);
- munkamenet-szintű szabály → `CLAUDE.md`; brief-, jelentés- és helyőrző-szabály → `BRIEF_SABLON.md`;
- döntés → `DONTESEK.md` (a döntés, nem a szabály teljes szövege);
- session-üzenet az orkesztrátornak (első szó `ÁLLAPOT:`/`KÉSZ:`/`KÉRDÉS:`, 2/2/6 sor; a szerkesztő, 2026-12-13) → `MUNKAMENET.md` „Koordinációs munkafolyamat (F296)”, indok: `CSAPDAK.md` „Üzenetforgalom” (gépi kapu nincs);
- a szerkesztő szó szerinti mondata nem rövidíthető, a tanulságfájlban sem → `CSAPDAK.md` „A szerkesztő mondata nem rövidíthető”, gép: E50;
- új dataset, licenc → `Rendszerfejlesztesi_playbook.md` 2. pont; rendszer-átalakítás → `ATALAKITASI_TERV.md.md` (fázisok: 6. szakasz).

Máshol csak hivatkozás áll.

## Shell — miért fájlból fut a héber/görög/magyar kód

*Szabály: `CLAUDE.md` „Shell”.*

Ok: a transzliterációk aposztrófjai (*Pi'él*, *Nif'ál*, *Hif'íl*, *bené ha-elohim*)
**törik a shell idézőjelezését**. A hiba nem a kódban jelenik meg, hanem parse-hibaként
(`unexpected EOF while looking for matching`), tehát a szkript **el sem indul** — és ha
egy `&&`-lánc közepén áll, a lánc korábbi tagjai már lefutottak. Ugyanez vonatkozik a
heredocra is: az idézett határoló (`<<'EOF'`) sem véd meg minden esetben.

```bash
# HELYES: fájlba írás, majd futtatás
python eszkozok/valami.py
```

Ez a magyar kimenetre is áll: `PYTHONIOENCODING=utf-8` nélkül a Windows-konzol
`cp1250` kódlapja `UnicodeEncodeError`-t dob a héber és görög karakterekre.

Ezt ne a hívóra bízd: minden `eszkozok/*.py` a docstringje után, az importok után
ráteszi magára a wrappert —

```python
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
```

— így a szkript csupasz `python eszkozok/valami.py` hívásra is helyes. A
`PYTHONIOENCODING` ezután tartalék, nem előfeltétel.

(Az őr az importblokk *után* álljon, ne előtte — ha az `import sys` a wrapper
alatt van, a wrapper `sys.`-használata `NameError`-ral bukik, mielőtt bármi
lefutna. Dokumentált eset: `lekerdez.py`, `grammatikai_strongok_general.py`,
`tahot_lefedettseg_ellenoriz.py`, l. `F4_BRIEF.md` „Tétel E".)

**Várakozó hurok: `pgrep -f` csak karakterosztályos mintával (F279).** A `pgrep -f` a teljes parancssort illeszti, a hurkot futtató `bash -c` parancssora pedig a mintát is tartalmazza: `while/until pgrep -f "futtat.py"` önmagát találja, és soha nem ér véget. *Mért kár (2026-12-08): a VPS-en a generátor-gazda (F278) alügynöke 10 ilyen háttérhurkot indított (2 perc – 34 óra, 0% CPU; élő ellenőrzés 08:11Z), és 08:16Z-kor újabb indult (`until ! pgrep -f "futtat.py regresszio"`).* Helyette: PID-re várj (`while kill -0 <pid> 2>/dev/null; do sleep 30; done`), vagy `[f]uttat.py` alakú mintát használj, vagy a figyelt parancsot indítsd `run_in_background`-dal. Gépi kapu: `eszkozok/pgrep_hurok_or.py`, PreToolUse-hook a Bash-hívásra (projekt `.claude/settings.json`; helyben a felhasználói `~/.claude/settings.json` `pgrep_hurok_indito.py` indítója, mert az asztali app a projekt-hookot helyben nem futtatja; a VPS-en a projekt-hook fut, és a felhasználói `~/.claude/settings.json` is hívja a `pgrep_hurok_indito.py` VPS-változatát, amely a main-ből nem merge-elt worktree-ben a mellé másolt `~/.claude/hooks/pgrep_hurok_or.py`-t futtatja: a kapu kódjának változásakor ezt a másolatot frissíteni kell; a szerkesztő, 2026-12-08: „Igen, kösd be”); teszt: `eszkozok/teszt_pgrep_hurok_or.py`. Vakfolt: csak a parancs szövegét látja, a szkriptfájlba rejtett vagy változóból épített mintát nem fogja; a hurok törzsében álló `pgrep -f` nem számít; az `[f]uttat.py` sem segít, ha a parancs máshol a nyers `futtat.py` szöveget is tartalmazza.

**Alágens ne várjon 5 percnél tovább (F241).** A prompt-gyorsítótár 5 perc után lejár; *mért kár (48 óra alatt): 140 teljes újratöltés, az összfogyasztás kb. 24%-a*, egymás után fűzött 3 perc alatti sleep-ekből. Gépi kapu: `eszkozok/varakozas_or.py` (alágensenként összesen 10 perc, egy sleep legfeljebb 240 mp; a hosszú futás háttérben menjen; teszt: `eszkozok/teszt_varakozas_or.py`).

## Az olvasó-szerver tesztjei

*Szabály: `CLAUDE.md` „Shell”.*

Az olvasó-szerver tesztjei (`eszkozok/olvaso_szerver/teszt_*.py`) csak `python eszkozok/teszt_futtat.py` hívással futnak (Windowsról és WSL-ből is, `--gyors`: a lassú `teszt_szintek.py` nélkül): a WSL venv-jét és a WSL-natív `~/pardes/pardes.db`-t választja, kiírja, melyik adatbázist nyitotta meg, és figyelmeztet, ha az a `/mnt/c` alatt van; `PARDES_DB` nélküli kézi futtatás a `/mnt/c`-ről 45+ perc (#100, DT160).

## Párhuzamos futások — a más session folyamata és a zárfájl

*Szabály: `CLAUDE.md` „Munkamód” 7. (egyszerre egy lapgen-tesztfutás; más session folyamatát soha nem állítod le).*

**A nehéz futás és a más session folyamata.** Egy lapgen-tesztfutás (`eszkozok/lapgen/tesztek/futtat.py`, a HAMART-regresszió, a push előtti kapu lapgen-része) 3–4 GB, ezért a gép sorában fut (`eszkozok/gepsor.py`, `MUNKAMENET.md` „Az ellenőrzés lépései” 5.); a korábbi kézi `python.exe`-lista helyett ez. Csak a saját, név szerint ismert pid-et állítod le; a `TaskStop` a `push_elott.py` gyermekfolyamatait nem öli meg, ezért a saját gyermeket pid és parancssor szerint azonosítod. Memóriahiánynál sem állítasz le más folyamatot: az integrátornak szólsz. *Mért kár (2026-11-22): a párhuzamos teljes tesztkör és push előtti kapu `MemoryError`-t adott; a tömeges `python.exe`-leállítás egy másik session (F235) tesztfutását is megszakította.*

**A zárfájl (`~/.pardes/ellenorzes.zar`) törlése.** Elavult zárat csak akkor törölsz, ha a törlés pillanatában benne álló pid nem él. Egy hívásban kiolvasod a pid-et és megnézed, él-e (`Get-Process -Id`); a törlés a következő hívásban jön, közvetlenül előtte újraolvasva. Élő pidnél a törlés tilos, várni kell; ha mégis törlés történt, jelezd. *Mért kár (2026-11-21, F218a): a saját árva futás leállítása után azonnali törlés; közben a független ellenőr `futtat.py`-ja átvette a zárat, így az ő élő zárja tűnt el, és a futása egy ideig zár nélkül ment.*

## A kontextus-plafon története

*Szabály: `CLAUDE.md` „Munkamód” 10. (a szerkesztő, 2026-12-12: „nem kell átadót irni csak az én kérésemre 600 ezernél kérek figyelmeztetést ez általános szabály”; 2026-12-13: „az integrátotnál, a gazdák cserélnek”). A régi, felváltott szabály szerkesztői mondatai itt állnak szó szerint (E50); hivatkozik rájuk: `MUNKAMENET.md` „Lépéshatári átadás”, `IRANY.md` „Így dolgozunk”.*

A kötelező csere kb. 300 ezer tokennél: a szerkesztő, 2026-11-30: „300 ezernél”; „Igen, mindenkinél”. A lezárási kivétel: a szerkesztő, 2026-12-06: „Igen, 400-ig” (ha a határnál már csak a lezárás van hátra, a session maga fejezi be, legfeljebb 400 ezerig). A hook (`eszkozok/kontextus_figyelo.py`) ezek helyett egyetlen figyelmeztetést ad: 2026-12-12-től 600 ezernél, 2026-12-20 óta 300 ezernél, lépéshatáron (D45; a szerkesztő: „Igen, 300 ezer lépéshatáron”). A 2026-12-10-i szó az integrátorra felülírta a 2026-11-30-i „300 ezernél”-t (amelynek oka: 150 ezernél „nagyon kevés munka fér bele”): a szerkesztő, 2026-12-10: „nem cserélünk integrátort 300k nál, semmi sem igazolja ennek létjogosultságát , csak a szétesé koordinációt tapasztalom és a karcsúsitás sem hozta a várt eredményt, minden minőségromlással járt”; ezt a 2026-12-19-i „elfogadom az összes pontot” (F241-D42) írta felül. A 2026-12-10-i koordináció szétesett; a D45 ellenszere a tervtábla, a rövid átadó és a lépéshatár.

Szerepenként (F241-D42, D45, 2026-12-19–21; felváltotta az F241-D53, `MUNKAMENET.md` „Lépéshatári átadás”): az orkesztrátor 300 ezernél átadót írt (a szerkesztő, 2026-12-19: „elfogadom az összes pontot”; korábban csak figyelmeztetés, átadó csak kérésre, 2026-12-12). A gazda 300 ezer után a tervlépést befejezte, handoffot írt; ha az utód nem indítható volt („az appban csak a szerkesztő kattintására indul, és ő nincs jelen”), az 1 milliós ablakú gazda a lépése végéig folytathatta, legfeljebb 850 ezerig, 850-nél kemény jelzéssel (a szerkesztő, 2026-12-13: „mehet mind a négy”); az orkesztrátor kártyán javasolta az utódot. Kisebb ablakra a szerkesztő, 2026-12-13: „Kezelnünk kell az eltérő kontextus ablakot is. A gazdák handoffja jól működött egy auto compactal nem kellene tudást vesziteni”. A szerepet a session címe adta (a szerkesztő, 2026-12-13: „az orkesztrátor nevében benne van”), de csak az „Orkesztrátor”-ral (vagy „Integrátor”-ral) kezdődő cím volt orkesztrátor; mért kár (2026-12-21): a „Kapitány (F241) · …” című session KONTEXTUS-300 sora „Gazda:”-val kezdődött, a gazda-üzenetet és a 850-es halasztást kapta.

## Az átadó önálló

*Szabály: ez a szakasz (egy hely); a `MUNKAMENET.md` „Lépéshatári átadás” csak hivatkozik rá (F264, F265; a szerkesztő, 2026-12-05: „Igen, most”).*

*2026-12-12 óta (`CLAUDE.md` „Munkamód” 10., `CSAPDAK.md` „A kontextus-plafon története”): csere és átadó csak a szerkesztő kérésére van, 2026-12-13 óta a gazda küszöbénél is (`MUNKAMENET.md` „Lépéshatári átadás”); az alábbi, a 300 ezres cserehatárra és a 400 ezres sávra épülő szabályok (becslés, brief az átadás előtt) csak ilyen kérésnél érvényesek, küszöb nélkül. A hook már nem kér becslést; az átadó tartalmi követelményei maradnak.*

**Az átadó önálló (E48).** Mért (2026-12-05): a Z16 7. átadója a 6. és az 5. átadóra utalt vissza munkautasításként („Irányadó: …, a 6. átadó, az 5. átadó »Munkamód« szakasza”), így minden új gazda egyre hosszabb láncot olvasott be; aznap 9 gazda dolgozott a Z16-on, 8 átadó készült 10:47–17:28 között. Az induló teher minden sessionben kb. 100–120 ezer token (mérve 2026-11-30), a lánc ezt növeli. Szabály: az átadó a szükséges munkamódot maga tartalmazza; a jelentésre (`naplok/F<nn>_jelentes.md`) és a döntésfájlra hivatkozni szabad, másik átadóra nem. Gépi kapu: **E48** (HIBA, fájlszintű) a diffben érintett `naplok/*atado*` fájlra (kis- és nagybetűvel): bukik, ha másik átadó fájlnevét, sorszámos („a 6. átadó”) vagy általános („az előző/korábbi átadó”) utalást talál; a fejlécsor és a saját sorszám („ez a 8. átadó”) nem számít; történeti utalás a sor végén `<!-- atado-tortenet -->` jelölővel. Hatóköre: csak az az átadó, amelynek első commitja 2026-12-06 00:00 (helyi idő) utáni (az integrátor, 2026-12-05): a régi átadókat nem kell átírni. A kapu a hivatkozás alakját méri, azt nem, hogy az átadó tartalmilag teljes-e.

**A csere alapmódja (2026-12-13).** Csere (kontextus-csere, lépéshatári átadás) esetén az előd (1) megírja a repóbeli átadó jegyzetet (kanonikus), és (2) meghívja a `handoff:handoff` skillt, amely egy rövid, az ághoz kötött mutatót ír a repóbeli jegyzetre; az utód ugyanazon az ágon induláskor automatikusan megkapja, a mutató tartalmat nem ismétel. A szerkesztő szava: „Igen, legyen ez a cserék alapmódja / de ellenőrizzük a hatékonyságot”. **Mérés** a következő három cserénél (az első a Thayer–BDB-gazdáé, 2026-12-13), az integrátor végzi: a betájolás költsége (az utód tokenje az első érdemi lépésig), az utód kérdéseinek száma az elődhöz és az integrátorhoz, az átadóból kimaradt és utólag pótolt tények. A szabály a mérés után marad vagy változik (`F241-K56`, `var`).

**Eszközillesztés az átadóban.** Minden átadó röviden rögzíti, hogy a következő engedélyezett lépéshez melyik skillt/parancsot, meglévő agentet vagy plugint választotta, vagy miért marad önálló a végrehajtás; ha az eszköz már dolgozott, a tényleges használatot jelzi; delegálásnál a szerepet és az átadott kimenetet is megnevezi. Az utód az `IRANY.md`, az aktív brief/KOV és a tényleges környezete alapján ellenőrzi, hogy ez a választás továbbra is illik-e; csak változott hatókör vagy környezet esetén mérlegeli újra. Pluginlista hiányában „nem ellenőrizhető” állapotot ír, nem következtet a hiányára. Ez az adat az átadó része, nem utalás egy korábbi átadóra.

**A brief az átadás előtt készül.** Mért (2026-12-09): a módszerváltás öt briefjét az integrátor a 300 ezres cserehatárnál az utódra akarta hagyni, aki csak az átadó összefoglalójából írta volna meg, pedig minden tény (a négy vélemény, a mért számok, a szerkesztő szava) az ő kontextusában volt. Szabály: ha egy döntés után brief vagy indítás jár, azt az a session írja meg, amelynek kontextusában a döntés anyaga van, a csere előtt, a plafon fölött is (legfeljebb 400 ezerig); az átadó a kész briefre hivatkozik, nem a tartalmát foglalja össze (a szerkesztő, 2026-12-09: „a jövőben nem adunk át úgy szerepet , hogy a kontextusban ott van minden infó, de átadás után egy összefoglalóból irjuk meg a brifet”; DT1124). Gépi kapu nincs: a kontextus a session állapota, nem a repóé.

**Csere előtt becslés a hátralévő munkáról.** Mért (2026-12-09): az F283 kb. 300 ezer tokennél cserét kért egy javítókör előtt (7 eltérés, 54 szótári alak újranézése, PR), az integrátor a hátralévő munka tokenigényének megkérdezése nélkül jóváhagyta; az utód indulása kb. 100–120 ezer token betöltés, mielőtt bármit javítana, és ami az átadóba nem került, azt újra elő kell keresnie. Szabály: a cserehatár és a 400 ezer között a csere-jelzés tartalmazza a hátralévő munka becsült tokenigényét és azt, hogy van-e benne új értelmező munka; az integrátor csere előtt ezt kérdezi meg, ha a jelzésből hiányzik. 100 ezer alatt és új értelmező munka nélkül a 400 ezerig folytatást ajánlja a szerkesztőnek; különben a csere marad (az integrátor, 2026-12-09: „Legközelebb csere előtt megkérdezem a sessiont, hány token kell a hátralévő munkához. Ha 100 ezer alatt van, és nincs benne új értelmező munka, a 400-ig folytatást ajánlom neked.”; a szerkesztő: „ez szabály”; DT1125). Ma nem él: a 300/400 ezres sáv 2026-12-12-én megszűnt („A kontextus-plafon története”); 2026-12-13 óta a gazda a küszöbnél (2026-12-20 óta 300 ezer, lépéshatáron; D45) handoffot ír és cserél; 2026-12-21 óta szerepenként (F241-D53): az 1 milliós ablakú gazda, ha nincs készenléti utód, és a kapitány sem tud indítani, a lépése végéig folytathatja, legfeljebb 850 ezerig, a 400 ezres ablakú (Sonnet) azonnal handoffot ír (`MUNKAMENET.md` „Lépéshatári átadás”); a `kontextus_figyelo.py` becslést nem kér.

**Elavuló saját futás ki a gépsorból (`gepsor.py leszed`).** Mért (2026-12-05): a VPS-en a Z16 8. gazdájának generálása kb. 24 percet (15:55–16:19) várt a 7. gazda két futása mögött, amelyek eredményét a következő gazda úgyis újrafuttatta. Átadás előtt a session leveszi a saját elavuló jegyeit: `python eszkozok/gepsor.py leszed` (a hívó munkakönyvtárának várakozó jegyei), `--futo` a saját futó folyamatot is leállítja (csak ha a pid él és az indulási idő a jegyé; más munkakönyvtár és más gép jegyéhez soha nem nyúl: `CLAUDE.md` Munkamód 7.). A fejmozduláskor a várakozó jegy magától kilép (kód 4, `gepsor.py` „Fej-kötés”, DT1183; a `futtat` és a `Sor` jegye is kötött, azaz a teljes kapu és a lapgen-futtató is; a futót nem állítja le, az `allapot` „[ELAVULT FEJ]”-t jelez). Az átadó-írás menete: a leszedés az átadó utolsó lépése előtt, a kimenete az átadóba kerül (mi lett levéve).

**Az előd leválik (integrátor-csere).** Mért (2026-12-07): az előd integrátor által indított sessionök (F273, F275) a csere után is az elődnek jelentettek, mert az app a kör végét az indítónak küldi, és a briefjükben az előd azonosítója állt; az F273 három kérdése így az előd továbbításával, késve jutott el. Szabály: a csere végén az előd minden élő gyerekének egy sorban megírja az utód azonosítóját és indulási idejét, `detach_session`-nel leválasztja őket (különben a jelentésük továbbra is hozzá menne); rögzítve marad, és nem archiválja magát; integrátor-sessiont a csere során senki nem archivál, az elődét az utód sem (a szerkesztő, 2026-12-07: „archiváld vissza és ne archiválják magukat”, a pontosításra: „nem archivál semmit”; a 52ae495f-et a csere után visszaállítottuk és újra rögzítettük; DT1087); az utód első doku-PR-ja az azonosítóját és indulási idejét a szál irányító fájljának fejlécébe írja (`naplok/F241_IRANYITAS.md`), a VPS-session onnan címez. A szerkesztő, 2026-12-07: „Igen, vezessük be így”. Gépi kapu nincs: a session-kapcsolat az app állapota, nem a repóé. Kivétel az indítás pillanata: 48 óra alatt 241 üres ébredés jött a kapitányok fordulóiból, az összfogyasztás 6,3%-a (mért, 2026-12-27), ezért a kapitány, ha kapitányt indít, azonnal leválasztja (gépi kapu: `eszkozok/kemeny_csere_or.py`).

## Az ok javul, nem a lap

*Szabály: ez a szakasz (egy hely); gép: E49 (`eszkozok/folt_kapu.py`), táblák: `adat/SEMA.md` 2.88–2.89 (F294; a szerkesztő, 2026-12-10: „Igen, vidd be”).*

**A szabály.** Generált vagy adathibát az okán javíts (generátor, tábla); javítósor csak okhoz kötve, számlálóval igazolva; laponkénti folt nincs. Hibánál előbb a teljes láncot nézed (nyers forrás → konverzió → tábla → generátor), és ott javítasz, ahol a hiba keletkezik. A leltározott javítótáblák (B78 `szotar_hu_javitas.tsv`, a Thayer-, BDB-, LSJ-, LXX-javítótáblák, a kiejtési kivételek, a Károli-versmegfeleltetés javítósorai) és a kódbeli javítószótárak (`eszkozok/lapgen/` `*_JAVITAS*`/`*_KIVETEL*`, a `karoli_szotari_alak` kivételei) új sora csak akkor mehet be, ha az `adat/javitosor_ok.tsv` egy okhoz köti, és az ok az `adat/hibaokok.tsv`-ben áll a számlálóval (a parancs, amely az ok **minden** előfordulását a teljes adaton, ill. minden generált lapon megszámolja), az előtte és utána mért számmal. Egy-egy javítósor csak akkor elég, ha a számláló szerint a hiba máshol nem fordul elő (`egyedi`); különben az ok javul (a generátor vagy a tábla), nem a látott hely. A mérce sem lehet a „próbalapon látható helyek száma”: az a laponkénti foltot jutalmazza. Hatály: a kapu merge-e utáni új sorok; a régi sorokat nem kell visszamenőleg bekötni. A prózajavítás (`adat/lap_javitasok.tsv`, `/lap-javit`) nem tartozik ide.

**Hatókör és kézi sor (KI16-K; a szerkesztő, 2026-12-22: „Védjük ki!”; „de akkor az adatban kellene javitani”; „nem egyedi eltéréssel egy motivum cikken”).** Listás vagy lapra szűkített számláló nem igazolja a kész állapotot. Kézi sor előtt álnegatív-próba. A kivétel nem nulla: külön szám, csak igazolt forrás-egyedi hibára. Javítóréteg nincs: a javítás a forrásadatban áll, a nyerset csak az import olvassa. Gépileg: a számláló hatóköre (`teljes` / `lap` / `lista`) a `hibaokok.tsv` mezője, a `kesz` és az `egyedi` csak `teljes`-sel áll, a `kesz` maradéka 0; a javítótáblák és kódbeli javítószótárak leltára befagyasztva; a meglévő sor javító mezőjének módosítása is kötésköteles; a kivételsor osztályát (`forras-egyedi`) a független ellenőr adja; a jelentés első sora „Hibajavítás (ok): N; folt (kézi sor/kivétel): M” (`BRIEF_SABLON.md` „Jelentés”). Azt, hogy a nyers forrást más ne olvassa, ma kapu nem méri. Kapu: E49.

**Mért kár (2026-12-22, KI16).** A KI16-számlálók egy része csak a már ismert hibás alakok rögzített listáját kereste, és csak a kiadandó lapon (az L12: 11 alakos lista, mert a teljes szűrés 4396 jelöltet adna); a kézi javítás után ezért 0-t mutatott: körben forgó mérés, a hibajavítás foltozásba csúszott. A kézi sorok kódba írt listákban álltak: 46 a main-en (az első d59682016, 2026-10-28), a #1355 újabb 34-et hozott volna; a `hibaok_kivetel.tsv` 717 sor. A hatókör-felmérés (2026-12-22) szerint a 46 ok számlálójából 16 `teljes`, 13 `lap`, 17 `lista`, és 20 `kesz` ok számlálója nem volt `teljes`; a BDB-ZAROJEL 519 kivétellel állt `kesz`-en; a 46 kézi sorból 22 `rendszer` osztályú (a független ellenőr besorolása).

**Mért kár (2026-11-03).** A `hu_illeszt.py` a szakaszos BDB-fordítást összefűzte és újraszabdalta: a `bdb_szakasz_hu.tsv` 98 Strongnál elavult volt, 7 416-nál hiányzott (DT574). Az arany lapon és az ALVIL-on ezt korábban kézi sorokkal foltoztuk (H7585, H2416 sz14), a generátorhoz nem nyúltunk; minden más lapon a hiba csendben maradt. A szerkesztő: „ez nagy hiba”.

**Mért kár (2026-12-09/10, éjjel).** A 12-09-i mérce (DT1123, DT1126: a három próbalapon látható helyek száma) és a helylistás briefek a látott helyek foltozására ösztönöztek. Egy éjszaka alatt (`claude/f241-okonkent`, 8e42e1157, 66e467616): 7 egyedi Thayer-javítósor a B78-ban, egy SECE-javítás egy helyre (`_SECE_JAVITAS`, egy kulcs), kézi B78-sorok egyenként. A folt-kapu próbafuttatása ezen az ágon 334 ok nélküli új kulcsot talál (331 B78-sor, köztük a 3aaaee4ee 322 könyvfeloldási sora, amely táblaszintű, egy okhoz köthető javítás; 1 SECE-, 2 kivételszótár-kulcs). A szerkesztő, 2026-12-10: „de én sosem ezt kértem , hanem hogy a generátor javuljon”; „több mint egy hete ezt kértem , miért nem ezt történt?”

**Miért esett ki (F243, 2026-11-30).** A szabály a memóriában állt („generált hibát a generátorban javíts és kapuval őrizd, nem laponként foltozd”). Az F243 karcsúsításakor a tanulságfájl sorplafonja (≤30 sor) miatt a sora csak a „teljes lánc” felét tartotta meg (`naplok/F243_TANULSAG_TERVEZET.md`: „Hiba okát a teljes láncban keresd …”), és az F243 ellenőrzése a szabály nevét grep-pelte, nem a tartalmát (`naplok/F243_memoria_tabla.md` 22. sor: a név megvan, tehát „igazolt”). A szabálynak nem volt sem szabályhelye, sem gépi kapuja. Tanulság: szabályt csak tartalom szerint lehet áthelyezettnek igazolni, és a szabály addig él, amíg kapu védi.
## A szerkesztő mondata nem rövidíthető

*Szabály: ez a szakasz (egy hely); a mindig betöltött fájlokban nem áll újabb bekezdés (DT952), a kapu a diffet méri (F295; a szerkesztő, 2026-12-10: „ilyen ne történhet meg hogy a saját szavaimat karcsúsitod”).*

**Szabály.** A szerkesztő szó szerinti mondata („…” idézőjelben, a szerkesztőre mutató szóval: „a szerkesztő”, „a te szavad”) rövidítéskor, átfogalmazáskor és archiváláskor nem változhat és nem eshet ki. Ha a hely szűk, a mondat a szabályhelyére költözik, változatlanul, a régi hely pedig hivatkozik rá. A tanulságfájl (a felhasználói memóriamappa) ugyanígy védett. A szerkesztő szavát csak a szerkesztő javíthatja; az elírás javítása is az ő szava.

**Mért kár.** A szerkesztő 11-03-i kérése („ez nagy hiba”): a generált hibát a generátorban javítsd és kapuval őrizd, ne laponként foltozd. A 11-30-i karcsúsításkor (F243) a tanulságfájl legfeljebb 30 soros plafonja miatt kb. 60 tanulság 24 sorba került, és ez a kérés félig kiesett. Az ellenőrzés (D1) a szabály **nevét** kereste (`naplok/F243_memoria_tabla.md`, 22. sor: a név a szabályhelyen áll), nem a tartalmát, és a jóváhagyás soronkénti összevetés nélkül történt. Utána, 12-09-én a lapi mérce laponkénti foltra ösztönzött.

**Gépi kapu (E50, `eszkozok/szerkesztoi_idezet.py`).** HIBA, ha a diff a védett szabályfájlokból (`CLAUDE.md`, `IRANY.md`, `MUNKAMENET.md`, `CSAPDAK.md`, `DONTESEK.md`, `naplok/F*_IRANYITAS.md`, a briefek) a szerkesztőhöz kötött idézetet kivesz vagy megváltoztat. Átmegy, ha az idézet szó szerint, teljes egészében megmarad másik fájlban, és a régi hely új szövege hivatkozik arra a fájlra (többször nevezi meg, mint a régi; törölt fájlnál elég, hogy az idézet máshol megvan). Felismerés: „…” idézet legalább 3 szóból és 15 karakterből, előtte ugyanabban a sorban 100 karakteren belül „szerkesztő” (a szerkesztőbizottság nem), „a te szavad / mondatod / kérésed”, vagy 85 karakteren belül „felhasználó” (a régi szóhasználat). Nem méri: a jelöletlenül átvett vagy átfogalmazva rögzített kérést, a több sorra tört idézetet, az eredeti idézés hűségét. Mért arányok: `naplok/F295_jelentes.md`.

**A tanulságfájl helyi őre.** `python eszkozok/szerkesztoi_idezet.py --memoria <memóriamappa>` a mappa `.szerkesztoi_idezetek.json` főkönyvéhez méri a mai állapotot (ugyanaz a szabály: kiesett vagy megváltozott idézet HIBA, kivéve ha máshol szó szerint megvan, és a régi hely új hivatkozást vett fel rá); a `--rogzit` csak rendben lévő állapotot ír vissza a főkönyvbe. A memóriamappát író lépés előtt és után futtatandó; hook-ként bekötése beállítás-módosítás, az integrátor dönt róla.

## Külső modell (Codex) — csak olvasó bírálat

*Szabály: ez a szakasz (egy hely); a mindig betöltött fájlokban nem áll róla bekezdés (DT952).*

**A szerkesztő mondata.** A szerkesztő, 2026-12-13 este: „Telepítsd a Codex CLI-t, csak olvasó bírálatra”.

**Mért tény (2026-12-14, az orkesztrátor élő próbája).** A `codex exec --sandbox read-only -C <mappa>` a mappán KÍVÜLI fájlt is elolvassa (`..\kint\jelzo.txt` → „OLVASHATÓ”): a read-only csak az írást korlátozza, az olvasást nem. A Codex tehát a mappán kívül is OLVASHAT; a rendszer ezt nem akadályozza meg, csak csökkenti és jelzi.

**Wrapper.** A Codex egyetlen engedett használata: `python eszkozok/codex_biralat.py --kerdes <utf8-fájl> --fajl <repó-relatív út> [--fajl …] [--ki <.md>] [--modell <név>] [--effort <szint>]`. Legfeljebb 10 fájl, a kérdésfájllal együtt összesen legfeljebb 200 KB, különben megáll; tiltólista (`.env*`, `*secret*`, `*token*`, `*.key`, `auth.json`, `linkek_kuldeshez.txt`, `settings.local.json`, `.git` alatti bármi) esetén szintén, a kérdésfájl nevére is. A `--modell` csak `[A-Za-z0-9._-]+`, az `--effort` csak low/medium/high/xhigh/max/ultra lehet. A fájlokat friss ideiglenes mappába másolja a repón kívül, és ott futtatja: `codex exec --sandbox read-only --ephemeral --skip-git-repo-check --json`; a kérdés elé rögzített fejléc kerül (csak olvasó, magyarul, állításonként fájl:sor, kitekintés tilos). Alapérték: `-m gpt-6.1-sol -c model_reasoning_effort=high`, astra-modellt a burkoló elutasít (a szerkesztő, 2026-12-16) (a gép `~/.codex/config.toml`-jához nem nyúlunk). A kimenet alapból `naplok/KULSO_CODEX_<dátum>_<ÓÓPP>_<név>.md` (meglévőt nem ír felül), fejléce: `KÜLSŐ VÉLEMÉNY (Codex, csak olvasó) | modell=… | effort=… | fajlok=… | ts=…`, utána a válasz szó szerint (az `-o` fájlból); az ideiglenes mappa és a válaszfájl a végén törlődik. Windowson a `shutil.which`-csel feloldott shim mögötti node-belépési pontot hívja.

**Napló, nem megelőzés.** A `--json` JSONL-eseményekből a wrapper csak a végrehajtott parancs szövegét vizsgálja (`command`/`cmd`/`argv` kulcs; nem a kimenetet, nem az ügynök üzenetét, a shell futtatható fájljának útját kiveszi); jelez: a mappán kívülre mutató abszolút, `~`- és `..`-os útvonalat, az önálló `..`-t (`cd ..` is), a `%VAR%`, `$env:`, `$HOME` használatát és a meghajtóváltást (`D:`). Ha bármi jelez, a kimeneti fájl fejlécébe `KIFELÉ-OLVASÁS: <jelek>` sor kerül, és a wrapper 3-as kóddal lép ki (a válasz megmarad; nem nulla codex-kilépésnél a jelek a hibaüzenetben szerepelnek). Ha az eseményekből 0 értelmezhető van (vagy nem JSON a kimenet), a fejlécben `NAPLÓ-HIÁNY:` sor áll. **Ismert vakfoltok:** (1) heurisztika, nem teljes; (2) az eseményséma nem dokumentált, a kulcsnevek (`command`, `cmd`, `argv`) feltételezettek; (3) a parancson belül összeállított útvonal (változó, kódolás, szkript) nem látszik; (4) a nem parancsként jelentett olvasás (belső eszköz) nem látszik; (5) a parancs szövege nem bizonyítja, hogy a Codex ténylegesen olvasott, és fordítva; (6) a sima nem-`..`-os relatív út a mappán belülinek számít. Az éles próba szerint a rögzített fejléc-utasítást a Codex betartja (2026-12-14: „A megadott fájl a munkamappán kívül található, ezért nem olvastam el.”), de ez viselkedés, nem garancia. A garancia tehát: csak a kért részlet van a mappában, a fejléc tiltja a kitekintést, és a napló jelzi, ha mégis megtörtént; megakadályozni nem tudja.

**Kapu.** A `codex_or.py` (PreToolUse, Bash és PowerShell) fail-closed: ha a parancsszövegben bárhol áll a `codex` önálló szó (kis-nagybetű független; a `codex_or.py`, `teszt_codex_or.py`, `codex-biralat` nem az), DENY, kivéve: `python eszkozok/codex_biralat.py …` cső, `;`, `&`, `$(`, backtick, `<<`, sortörés nélkül; pontosan `codex --version`, `codex login status`, `codex --help`; egyszerű `grep`/`rg`/`Select-String`/`git grep|log|show|diff|status|add|commit|push`/`gh` parancs ugyanezen elválasztók és `git -c`/alias nélkül (hogy a PR-címben vagy commit-üzenetben szerepelhessen a Codex). Bármely feldolgozási hibánál is DENY (ha a nyers bemenetben szerepel a `codex`). A kapu NEM biztonsági határ, csak a véletlen közvetlen hívást fékezi (a szándékos kerülőt, pl. összefűzött szót nem akadályozza).

**Vállalás.** A repóból csak a kérdéshez szükséges fájl(részlet) kerül a mappába, a teljes repó soha (a kód nem nyílt); a kifelé olvasás fenti kockázata miatt a mappába csak olyan fájl kerülhet, amelynek kiadása vállalható. Ez külső közlés: a wrappert a szerkesztő szavára vagy a feladat kifejezett kérésére futtatjuk.

**Státusz.** A külső vélemény adat, nem döntés: az állításait a forráson ellenőrizni kell, és a döntést a szokásos úton hozza meg az integrátor vagy a szerkesztő.

## Két gép — a helyi gép és a VPS

*Szabály: `MUNKAMENET.md` „Az integrátor munkarendje”, „Két gép”.*

**A gépek.** A helyi Windows-gép: egy lapgen-futásra 3–4 GB jut; ha mellette más nehéz futás is ment, lefagyott. A VPS (`biblialex-vps`, az app `BibliaLex` környezete, `/home/biblialex/Bible-Study`): 8 vCPU, 15 GB RAM, 16 GB swap; a lapgen-tesztsor egyben 21,8 perc, csúcs 14,7 GB, fájlonként legfeljebb 6,66 GB (`naplok/VPS_BEALLITAS_2026-12-02.md`). Mindkét gépnek saját gépsora van (`~/.pardes/gepsor/`); a sor gépenként véd, a két gép között nem. A sor annyi futást enged egyszerre, ahány helyet a gép beállítása ad (`PARDES_SOR_HELYEK` vagy `~/.pardes/gepsor.json` `{"helyek": N}`; alap 1: a helyi gépen egy, mert egy lapgen-futás mellett más nehéz futás lefagyasztotta; a VPS-en 3, mert a 15 GB RAM és a 16 GB swap mellett a túllépés lassulást okoz, kill nem várható: F254, a szerkesztő 2026-12-03-i szavára), de a lapgen-osztályú (kizárólagos) futásból, a lapgen-tesztsorból (csúcs 14,7 GB) és a lapgen-tesztsort futtató teljes kapuból gépenként mindig csak egy megy.

**A lapgen-tesztsor próbája a VPS-en.** A helyi `push_elott.py` megáll, ha a diff a lapgen-tesztsort is futtatná (`lapgen_teszt_kell`), és kiírja a VPS-parancsot (`ssh biblialex-vps`, `/home/biblialex/Bible-Study`, a `.venv` Pythonja; az ágat előbb pusholni kell); a gyors próba és a dokumentum-diff nem áll meg; felülírás: `--helyi-lapgen` (az integrátor szavára). *Mért kár (2026-12-05): a számozás-javító session próbája helyben futtatta a lapgen-tesztsort kb. 9:19–10:55 között (3–4 GB, egy mag), mellette egy másik próba is futott.*

**A VPS futtatókörnyezete.** Három Python van: a rendszeré (Flask nélkül), a `~/Bible-Study/.venv` (3.12, Flask-családdal, `requests`, `simplemma`, `pillow`) és a `~/py311` (3.11, mint a CI; a commitolt generált lap ebből jön). A `push_elott.py`-t a venv Pythonjával futtasd: ha a diff az olvasó-tesztek bemenetét érinti, az F232 lépés Flaskot és adatbázist kér. Az olvasó teljes adatbázisa a repón kívül, közös helyen van: `PARDES_DB=/home/biblialex/pardes/pardes.db` (teljes mód, a main `b0dbafb5`-ből, 2026-12-03; 1,1 GB, 131 tábla, 158 mp építés). A minta módú adatbázis nem elég, mert 15 tábla csak teljes módban épül, és a `teszt_tervor.py` sématesztje bukik rajta. Ha az `adat/` vagy az `eszkozok/sqlite_epit.py` sémája változik, a gép sorában építsd újra: `gepsor.py futtat -- ~/Bible-Study/.venv/bin/python eszkozok/sqlite_epit.py --mod teljes --gyoker <main-fa> --kimenet /home/biblialex/pardes/pardes.db`. *Mért kár (2026-12-03): a gazda 15 egy kapujavítása két teljes kapufutásnyit (kb. 1 óra) állt, mert a session nem tudott a venvről és a teljes adatbázisról (`naplok/F241_jelentes.md`, D57).* A kapu: `eszkozok/db_friss_or.py`, a `push_elott.py` teljes kapujának első lépése (a gép sorába állás és a lapgen-tesztsor előtt, a `PARDES_DB` sémáját veti össze a tárolt sémával); elavult adatbázisnál (mért kár 2026-12-14: a 2026-12-03-i DB a `vers_szabaly_pont` táblával és indexeivel szemben, ezért a teljes kapu 35 perc után bukott) a kapu indulásakor megáll, és kiírja az újraépítő parancsot.

**A kontextusfigyelő hook.** A helyi gépen a projekt `.claude/settings.json` és a felhasználói `~/.claude/settings.json` (indítón át) is hívja; a 2026-11-30-i „a projekt-hook helyben nem fut” lelet elavult (a #1197 projekt-hookja 2026-12-13-án élőben blokkolt), a régi hiba oka valószínűleg a PATH vagy a munkakönyvtár volt. A kettős futás ellen a szkript idempotens (DT1168). A VPS-en a felhasználói indító fut (az app meghívja, igazolva 2026-12-02 19:57), és a `python-is-python3` óta a projekt-hook is.

**Üzenet a VPS-ről.** A VPS-session `SendMessage`-ét az app a helyi integrátornál visszatartja (nem kapja meg a küldő jogosultsági módját). A VPS-session kérdése ezért a köre záró üzenetének első mondatába kerül (az app ennek első 400 karakterét hozza), a teljes szöveg az ágára (átadó vagy jelentés a `naplok/`-ban), pusholva, azonosítóval és `var` állapottal; a válasz a szál irányító fájljában, a main-en (`naplok/F<nn>_IRANYITAS.md`), amelyet a gazda az `origin/main`-ből olvas (DT1063; `MUNKAMENET.md` „Az integrátor munkarendje”, „Koordináció”). Így egy elveszett értesítés nem tünteti el a kérdést. A VPS `~/jegyzetek/` mappája (`scp`-vel másolt döntésfájl, 2026-12-02 – 2026-12-06) megszűnt. *Mért kár (2026-12-02): a gazda 15 besorolási javaslata visszatartva állt, az integrátor a naplóból olvasta ki.*

**A VPS-üzenet helyi őre (F277).** Mért hiba (az integrátor, 2026-12-07): a VPS-sessionök `SendMessage`-üzenete a helyi gépen futó integrátorhoz soha nem ér át; a VPS-naplókban 33 „delivery: unconfirmed” és 17 „undelivered” eredmény van, a címzett naplójában az üzenet nincs meg (VPS→VPS és helyi→VPS működik). Az asztali app hibája, nálunk nem javítható; a megkerülés a helyi `eszkozok/vps_uzenet_or.py`: ssh-n át, a VPS-en futó kis Python-darabbal kiolvassa a naplókból a `local_` címzettnek küldött, nem „delivered” üzeneteket (kivonat: idő, küldő napló, címzett, tárgy, az üzenet első 1500 karaktere), és új találatnál 3-as kilépési kóddal kilép. A látott üzenetek azonosítói a repón kívüli állapotfájlban vannak (`%LOCALAPPDATA%\Biblialex\vps_uzenet_or_latott.txt`). Futtatás az integrátornál: induláskor egyszer `python eszkozok/vps_uzenet_or.py --kezdo` (a régi találatokat látottnak jelöli), majd háttérben `python eszkozok/vps_uzenet_or.py --var` (5 percenként néz; a kilépés ébreszti az integrátort; újraindítás a kiírt üzenetek elolvasása után); egyszeri átnézés: `--egyszer`. A `--var` és a `--kezdo` a VPS-sessionök befejezett köreit is jelenti (`--kor-vege`; a fő szál `end_turn` záró szövege, az utolsó 24 óra napló, az első 600 karakter), mert ami eddig átért, az az app automatikus körvégi jegyzete volt (mért: napi 12–25 db 12-01 és 12-06 között), és az megszűnik, ha a VPS-session leválik az indítójáról. Három egymás utáni ssh-hiba: 2-es kilépés. A teljes üzenet a küldő ágán/jelentésében van; az őr csak jelez.

## WSL-indítás — a szerver és a tesztek

*Szabály: `CLAUDE.md` „Shell” (az olvasó-szerver tesztjei csak `teszt_futtat.py`-val).*

Az olvasó-szerver és a tesztjei a WSL `pardes` disztribúcióban futnak (ott van a projekt venv-je). Két csapda, mindkettő élesben okozott hibát (2026-10-14/15):

1. **`PARDES_DB` mindig a natív példányra** (`~/pardes/pardes.db`). Nélküle a teszt a `/mnt/c/…/pardes.db`-t olvassa véletlen hozzáféréssel: 45+ perc a natív ~2 perc helyett (l. „Az olvasó-szerver tesztjei”). A kód és a `konkordancia/` a `/mnt/c`-ről olvasva gyors (#100, DT-F100a (c)).
2. **`wsl -d pardes -e bash -lc "…"`, nem `wsl … -- bash -lc`**: a `--` a WSL alapértelmezett shelljén át adja tovább a parancsot, amely a `$VALTOZO`-kat előre, üresre fejti ki.

Az asztali parancsikonok (belső 8765, nyilvános 8766, kereskedelmi 8768) az `eszkozok/olvaso_szerver/indit.sh`-t hívják (#100: régi példány leállítása, DB-szinkron `meta.epites_ts` szerint, `--ujratolt`). Feltétel: a fő checkout a `main`-en álljon, különben a régi indításra esnek vissza; merge után ezt ellenőrizd.

## TSV-olvasás — miért nem használható a `csv` modul

*Szabály: `CLAUDE.md` „TSV-olvasás”.*

A `csv.reader` / `csv.DictReader` / `csv.writer` ezeken a fájlokon adatot ront, mert a
mezők szabad magyar szöveget tartalmaznak idézőjelekkel, a `csv` pedig ezt
idézés-szintaxisnak veszi. Két külön kár, és külön is jelentkeznek:

| | Mit csinál | Mért hatás az `elofordulasok.tsv`-n |
|---|---|---|
| **olvasás** (`csv.reader`) | az idézőjellel kezdődő mezőről leszedi az idézőjeleket | **79 mező, 79 soron** — mind a `kapcsolodas` oszlopban |
| **írás** (`csv.writer`) | a `"` jelet tartalmazó mezőt körülidézi és belül duplázza | **127 sor** változna egyetlen körúttól |

Az olvasási kár akkor is megtörténik, ha a szkript nem ír vissza semmit — a `gate.py`
és a `lekerdez.py` ma is megcsonkított `kapcsolodas`-értéket lát. Ez eddig nem
számított, mert egyik sem dolgozik ezzel a mezővel; **a generátornak viszont számítani
fog**: a `kapcsolodas` idézőjelei határolják el a szó szerinti igeidézetet a
magyarázattól, és 79 igehelynél némán eltűnnének a generált motívumnaplóból.

*Miért ez a legveszélyesebb a három csapda közül:* a shell-hibánál a szkript el sem
indul, a `cp1250`-nél a kimenet dobja el magát — itt viszont **minden hibátlanul
lefut**, és a kár csendben a kanonikus táblában marad. A hiba nem ott jelentkezik,
ahol keletkezik.

Egyik mező sem tartalmaz tabot, tehát a szétvágás egyértelmű.

## Adatkorlátok

*Szabály: `CLAUDE.md` „Adat-tár” (F243: a korlátok részlete onnan áthelyezve).*

- **KJV:** a `KJV_Strongs_teljes.tsv` (eBible, #19) teljes; az ASV nem használható (a teljes fájl forráshibás, N29/D7). A régi `KJV_/ASV_Strongs_*.tsv` csak Genezis, Exodus, Példabeszédek — a #48 vezeti ki.
- **SDBH / SDGNT** (szemantikai domének, **CC BY-SA 4.0**) az ÓSZ szókincsének kb. 90%-át fedik — **üres `domen`-eredmény nem negatív lelet**, és a domén támasz, nem a mező-hipotézis helyettesítője.
- **STEPBible-alak:** a `Karoli_kereszthivatkozasok.tsv`, a `Karoli_Strong_kivonat.tsv` és a `TIPNR_kivonat.tsv` `Gen.1.1` alakú; köztük és a projekt alakja (`1Móz 3:16`) között a `konkordancia/Konyv_normalizalo_tabla.tsv` konvertál — normalizálás nélkül néma nem-találatot kapsz, nem hibát.
- **TAHOT:** l. a következő szakaszt.

## A TAHOT-kivonat mért állapota (F85)

**`TAHOT_kivonat.tsv`: a mért állapot (F85, 2026.10.09).** Fejezet-szinten nincs hiány (`eszkozok/tahot_lefedettseg_ellenoriz.py`): a Zsolt 88/89/140/142-t, az 1Móz 32-t és a Jóel 3-at az F2 pótolta (2026.09.14), a Jób 41-et az F84 (332 sor, `naplok/F84_jelentes.md`); a Jób 40:1–5 nem hiányzik. Az `Igehely` kulcs az F85.6 óta (versszintű átkulcsolás, 337 vers, 6 330 sor) maga a **Károli-vers**, amelynek a héber szövegét a sor hordozza: a korábbi eltolások (Jób 40 +5, fejezethatáron és fejezeten belül Préd 2, Hós 2/12, Ézs 9, Dán 4, Én 6, 2Móz 36, 4Móz 30, Péld 12, …) megszűntek (`naplok/F85_jelentes.md`, `naplok/F85_igazolas.md`). A versszintű kulcs-összevetés (Károli-vers ↔ TAHOT-kulcs, teljes ÓSZ: 23 204 kulcs, 0 Károli-vers nélküli TAHOT-kulcs, 0 TAHOT-sor nélküli ÓSZ-Károli-vers) naplózva: `naplok/F85_kulcsosszevetes.md`. Két tudnivaló: ahol a Károli két TAHOT-verset egy versbe vont (9 hely), mindkét vers a közös Károli-kulcson áll (a vershatár: `f22/versosszevonas.tsv`); a fájlsorrend nem Károli-sorrend (áthelyezett blokkok), ezért kulcs szerint olvass.

## Git — miért fájlból megy a commit-üzenet, és miért tétel-szintű

*Szabály: `CLAUDE.md` „Git”.*

A granularitás **tétel-szintű, nem fázis-szintű**: az `F3` nem egy commit, hanem `F3.0:`,
`F3.1:`, `F3.2:` … külön-külön. Ok: a piszkozatot termelő lépéseknél a commit a validálás
visszapontja, és a `git log --oneline` csak így marad olvasható.

Az üzenet **mindig UTF-8 fájlból megy, soha nem inline `-m`-mel**:

```bash
git -c i18n.commitEncoding=UTF-8 commit -F commit_uzenet.txt
```

Két ok. Egy: a Windows-konzol `cp1250` kódlapja az inline `-m` ékezeteit elnyelheti —
ugyanaz a kockázat, amit a fenti shell-szakasz a szkriptekre rögzít. Kettő, és ez a
fontosabb: a fájlba írt üzenet szem előtt van íráskor, tehát az ékezetek kitétele nem
múlik a gépelési kényelmen. Az ékezetlen üzenet ugyanis nem kozmetikai kérdés — kiüti a
`GitHub_feltoltesi_workflow.md`-ben rögzített célt, a `git log --grep` tartalmi
kereshetőségét: a `--grep="betöltés"` nem találja meg a „betoltes"-t.

## A régi generátor tényei (`general.py`)

*Áthelyezve a `MUNKAMENET.md` „Generátor-tények” szakaszából (F251, DT944 ellentételezés); az `ELESITHETO` listája a kód szerint javítva.*

- `ELESITHETO = {naplo, index, nyitott, lexikon, lexikon_regi, torzscikk}` (`eszkozok/general.py`): ezek a `general.py --cel`
  értékek írhatók közvetlenül éles fájlba (`--ir`).
- A `naplok` és a `study` cél **nem élesíthető**: csak a `--kimenet` könyvtár alá termel próbát, `--ellenoriz`-nél PIROS marad.
- A ⭐ 3+ küszöb-számítás a `general.py`-ban él (`fo_elofordulas_csoportok()` + `render_naplo_kuszob()`), nem a `gate.py`-ban
  és nem a `lekerdez.py`-ban. A küszöb-összevetést és a kilépési kódot a `kuszob.py` adja (F8.4).

## Agent Teams a desktop appban (mérés, 2026-12-12)

*Szabály: `MUNKAMENET.md` „Koordinációs munkafolyamat (F296)”.*

**Mért (2026-12-12).** A desktop app (Code fül, helyben és SSH-n is) a Claude Code-ot vezérelt módban indítja (`--input-format stream-json --output-format stream-json`); a dokumentáció szerint „Agent teams … are available in the CLI, not in Desktop.” (https://code.claude.com/docs/en/desktop.md, „What's not available in Desktop”), és „Spawning teammates also requires an interactive session. In non-interactive mode with the `-p` flag, including Agent SDK sessions, Claude doesn't spawn teammates, and a subagent that Claude names runs as an ordinary subagent even with agent teams enabled.” (https://code.claude.com/docs/en/agent-teams.md). Próba: a desktopból indított VPS-sessionben a `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` élt, de csapat nem jött létre; a névvel indított tagok közönséges háttér-alágensként futottak, egymásnak és a vezetőnek üzenni tudtak. A VPS terminálján interaktívan indított CLI-ben a csapat létrejött (`~/.claude/teams/<session>/config.json`, a tagok be- és kiléptek, a leállítás elfogadva), de a tagok in-process futottak (`"backendType": "in-process"`); külön folyamathoz a tmux-os `teammateMode` kell (nem próbálva). A terminálban futó CLI-sessionnel a desktopos integrátor nem tud üzenetet váltani. Következmény: a desktop-sessionökben a „Team” a vezető névvel indított, egymásnak üzenő alágenseit jelenti (könnyített mód); valódi Agent Teams csak terminálban, interaktív CLI-ben, és akkor az integrátorral az egyeztetés csak repófájlon át megy. A Teams-funkciót a közös `.claude/settings.json`-ba továbbra se kapcsold be.

## Üzenetforgalom

**Mért kár (2026-12-13).** Az előd orkesztrátor kontextusa 15 és 19 óra között óránként kb. 14 ezer, 19 órától óránként kb. 120 ezer tokennel nőtt (489 → 727 ezer két óra alatt; tömörítés nem volt; az átirat usage-mezőiből). 19:00 után a karakterben mért tartalom kb. fele (49%) beérkező szöveg volt (alágens-jelentés, app-állapotblokk, session-üzenet, értesítés); a növekmény kb. 40%-át az átirat nem bontja tételesen (valószínűleg a nem látható gondolkodási token és az üzenetkeret). A szerkesztő tömörségi kérése (D27) csak a döntésnaplóban állt, a gazdák nem olvasták.

**Szabály:** `MUNKAMENET.md` „Koordinációs munkafolyamat (F296)”, „Alágens-brief, visszajelzés és üzenet az orkesztrátornak”.
