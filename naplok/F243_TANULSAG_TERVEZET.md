# F243 tanulságfájl-tervezet (2026-11-30, claude-opus-5-5) — jóváhagyásra az integrátornak

Alap: a brief 5. szakasza; a 73 memóriafájl szabályonkénti grep-igazolása (3 Sonnet-subagent, a TSV-k: scratchpad igazolas1–3.tsv, a táblába csak név/besorolás/szabályhely kerül). Eltérés az 5. szakasztól: a ~60 tanulság-sor nem fér 30 sorba/4000 bájtba, ezért az integrátori szabályok és a cikk-/lapmenet tapasztalati szabályai a repóba, a MUNKAMENET.md-be kerülnek (nem mindig betöltött fájl; a MEMORY.md egy sora rájuk mutat). A python.exe-lista helyett a CSAPDAK a gepsor.py-ra mutat (a gépsor kiváltotta; a 'más session folyamatát nem állítod le' és a TaskStop-csapda marad).

## 1. Új MEMORY.md (24 sor, 3128 bájt)

```
# Tanulságfájl (F243, 2026-11-30) — legfeljebb 30 sor, 4000 bájt
Új sor csak akkor, ha a tanulságnak nincs szabályhelye és gépi kapuja. Részlet: `archivum/<név>.md` (ARCHÍV, csak kérdésre).

- Gondolat, tényközlés, részválasz nem jóváhagyás; a külön kért elem külön tétel marad (csak-a-kert-lepes).
- Kérdés a szerkesztőnek olvasói mondattal: mi a feladat, mit ad neki; azonosító csak zárójelben (kerdes-olvasoi-mondattal).
- Indítás előtt a meglévő ág és worktree; push előtt a PR-állapot külön hívásban; „bekerült” csak `merge-base --is-ancestor` után (ag-es-worktree-ellenorzes).
- Rögzített és „Útravaló” csoportbeli sessiont soha nem archiválsz, törölsz, worktree-jét sem takarítod; előtte `list_sessions` pinned+group (pinned-session-vedett).
- Hiba okát a teljes láncban keresd (nyers forrás, konverzió, tábla, feldolgozó), mielőtt kimondod (hiba-oka-es-javitasi-szint).
- Felmérés hibaállítása csak élő lekéréssel és elsődleges forrással, külön kérdés: hiba vagy várt állapot; hiányzó magyar helyén angol: nem hiba (felmeres-allitas-ellenorzes).
- Talált hibalista minden lelete továbbmegy; „X rendezi” csak igazolva; visszaesés külön sor; az elvárt szöveg nem a mai kimenet másolata (hibanaplo-mechanizmus).
- Beküldött terv minden pontja tételbe; „kész” csak a pontlista végigellenőrzése után (terv-pontjai-nyomon-kovetve).
- Javított vagy fordított adatnál te ellenőrzöd, hogy minden fogyasztó az újat olvassa (proaktiv-elofeltetel-es-figyeles).
- Közös fájlt író ágak sorban; próza és lektor egyszer, a végleges generátoron (parhuzamos-munka-tanulsag).
- Új adatfeldolgozó lánc előtt rövid felmérés: van-e kész nyílt forrás (kulso-forras-es-eszkoz).
- Régi fájlt nem törlünk: `git mv` az `archivum/` alá, ARCHÍV fejléccel, hivatkozás ugyanabban a commitban (regi-fajl-archivalas).
- Mérési becslés ×1,7, csak ahol szám kerül a lapra (takarekos-biztos-irany).
- Fable a közös heti keretből: előtte `get_usage`, 99%-nál megállás (fable-kreditbol).
- Kevesebb forduló: több olvasás egyszerre, nagy fájlból csak a kellő szakasz; szálcserénél `/handoff` (allapot-a-pr-ban).
- Design-vásznon a mockup a cél, a szerver-keretek igazodnak hozzá (design-vaszon-mockup-irany).
- Nyilvános szövegben nincs „termék”; „szerkesztői döntés”; GitHub-URL helyett helyőrző; a név Biblialex, a PaRDeS nem név és nem cím (nyilvanos-szoveg-szohasznalat, github-nem-kanonikus-forras, lexikon-neve-es-keretezes).
- Nyílt adatmagba csak saját generált fájl; a kód nem nyílt; nyílt kódot vagy doktori fokozatot kívánó támogatás kizáró (nyilt-adat-kozles, technologia-nem-nyilt, doktori-ut-kizarva).
- Integrátorként, cikk- és lapmenetben: `MUNKAMENET.md` „Az integrátor munkarendje”, C) „Menetszabályok az új cikkhez” 8–10.
- Csapdák (zárfájl, WSL, nehéz futás): `CSAPDAK.md`.
- Háttér, állapot, azonosítók (ORCID, f86, lektor, visszhang, olvasó-tervek, ütemezés): `archivum/`, csak kérdésre.
```

## 2. MUNKAMENET.md, új alszakasz a „Futó és következő szálak” után

### Az integrátor munkarendje

*A memóriából áthelyezve (F243, 2026-11-30); a szerkesztő korábbi szavai a memória-archívum nevezett fájljaiban. A döntési jogkör: `CLAUDE.md` „Döntés az integrátoron át”.*

- **Helye.** Az integrátor felső szintű, rögzített session (detach, pin); cserénél az új első lépése ez, és az azonosítóját megírja a futó munkasessionöknek. Nem hajt végre: munkát saját worktree-ben induló sessionnek ad, a szerkesztő szavát szó szerint idézi. Felmérés és folyamatkérdés rövid, külön sessionben fut, az eredmény fájlba kerül, az integrátor a fájlt olvassa; közvetítő session nincs. (integrator-fo-session, feladatkozpontu-orkesztracio, szerepek-szetvalasztva)
- **Sessionindítás.** Minden indításnál kifejezett modell és effort (alap: medium; high csak értelmező prózához, határhoz, tervezéshez; gépi munka Sonnet); a kártyás indítás az integrátor modelljét örökli, ezért utána `set_session_model` és effort. A befogadás és az új adag új sessionbe megy. Indítás előtt: ír-e közös fájlt futó ággal, hoz-e új adatot (a fogyasztók átkötése egy sessionben), hány átnézést szül; párhuzamosítás csak független munkánál. Üzenet-indította fordulóban az alkalmazás csak kártyát enged: az előre látható következő lépés sessionjét a szerkesztő fordulójában indítod, készenlétben, jelre üzenettel. (session-inditas, session-bontas-kockazat, keszenleti-session)
- **Figyelés.** Válasz előtt a main CI-je, a nyitott PR-ok CI-je és a futó menetek utolsó commitja; egy órája nem commitoló, tétlen sessiont megkérdezel. Előfeltétel-térkép előre; fázisváltáskor a teljes következő kört magadtól ajánlod. Köztes „fut/vár” jelzésre egysoros válasz, eszközhívás nélkül; a munkasession csak végeredményt, döntést vagy elakadást jelez; nagy naplót nem olvasol. Ha egy session átadásra jelöli magát, a folytató még aznap elindul. (proaktiv-elofeltetel-es-figyeles, orkesztrator-keret-takarekossag, irany-ritkan-roviden)
- **Merge.** Zöld CI a pusholt fejen (`--match-head-commit`), a PR nyitott pontjai elolvasva; draft vagy ellenőrzésre váró PR nem megy be; közös fájlú PR-ok sorrendben; lapot újrageneráló második PR előtt újragenerálás; merge után a main CI-je, piros main-re azonnal zöldítő PR. (dontes-tovabbitas-ablak, feladatkozpontu-orkesztracio)
- **Döntés és közlés.** Az átvett döntést a chatben is kiírod (kérdés, döntés, ok, melyik session). Munkánként egy végső átnézés kerül a szerkesztő elé, benne az addigi döntések táblában. Az `IRANY.md`-sor és a kész-mérce pontos azonosítóval, móddal és a döntés dátumával áll; fejből írt sort előbb az eredeti döntéssel veted össze. A „Rád vár” sort csak élő ellenőrzés (repó, `gh`, fájl) után írod; elé vitt tételnél előbb: mi ez, miért kell. Állapotért a PR első sorát olvasod, a sessiont nem kérdezed. (dontes-tovabbitas-ablak, feladatkozpontu-orkesztracio, irany-pontos-megnevezes, integrator-ne-magyaraztass, allapot-a-pr-ban)
- **Eszköz és keret.** Workflow (ultracode) csak nagy, szétosztható olvasó átnézésre, prózára soha; előtte keretbecslés és írásban, miért nem elég egy szkript; 60% heti keret fölött nincs workflow; az összegző bemenetét nem csonkolod. Egy 5+ lépéses vagy hibából kilábaló eljárás harmadik előfordulásánál skill vagy parancs lesz belőle, előbb a szerkesztőnek mutatva. (feladatkozpontu-orkesztracio, workflow-koltseg, skill-factory)

## 3. MUNKAMENET.md C) „Menetszabályok az új cikkhez”, új 8–10. pont

8. **A cikk-session kontextusa** (a memóriából, F243). Mintának kivonat, a scan- és hálókimenet fájlba (a fő szálba csak összesítő); az U1 olcsóbb modellel. A menet előtt a forma és a döntések megvannak; futás közben nem bővítünk, a leletet gyűjtjük; lépésenként mérjük az időt és a keretet. (cikk-session-kontextus-takarekos, kovetkezo-cikk-menetrend)
9. **A prózát író session a kiadásig megmarad**, takarításkor sem archiváljuk; döntései indoklással fájlban élnek, hogy elvesztése után új session átvehesse. Régi lapot nem generálunk újra régi hibával: motívumonként a teljes folyamaton megy át; a beavatkozás szintjét (cikk, egy kéz, generátor) az integrátor dönti. Lapot érintő diff jóváhagyása előtt három kérdés: érvényes-e minden hivatkozott döntés, aktuális-e a szám, olvasói-e a szöveg; az „adatból jön” csak a származást igazolja. Mintához (aranylaphoz) mérés előtt a minta teljességét ellenőrizd. (lezaras-rogzitett-lepesszam, lap-menet-szintje, lap-jovahagyas-elott, aranyminta-elobb)
10. **Fordítás.** Fordítási hibát elvként kezelünk: a héber–görög pár ugyanazt a magyar szót kapja (rangsor: terminológiatábla, Károli, BDB-fordítás, szótár). Új cikk hiányzó szótári fordítása a cikk menetében, előfizetői keretből, `vegrehajto-sonnet`-tel, változatlan prompttal. (forditas-nyelvkozi-egyseg, forditas-keret-es-menet)

## 4. CSAPDAK.md, két új szakasz

## Párhuzamos futások — a más session folyamata és a zárfájl

*Szabály: `CLAUDE.md` „Munkamód” 7. (egyszerre egy lapgen-tesztfutás; más session folyamatát soha nem állítod le).*

**A nehéz futás és a más session folyamata.** Egy lapgen-tesztfutás (`eszkozok/lapgen/tesztek/futtat.py`, a HAMART-regresszió, a push előtti kapu lapgen-része) 3–4 GB, ezért a gép sorában fut (`eszkozok/gepsor.py`, `MUNKAMENET.md` „Az ellenőrzés lépései” 5.); a korábbi kézi `python.exe`-lista helyett ez. Csak a saját, név szerint ismert pid-et állítod le; a `TaskStop` a `push_elott.py` gyermekfolyamatait nem öli meg, ezért a saját gyermeket pid és parancssor szerint azonosítod. Memóriahiánynál sem állítasz le más folyamatot: az integrátornak szólsz. *Mért kár (2026-11-22): a párhuzamos teljes tesztkör és push előtti kapu `MemoryError`-t adott; a tömeges `python.exe`-leállítás egy másik session (F235) tesztfutását is megszakította.*

**A zárfájl (`~/.pardes/ellenorzes.zar`) törlése.** Elavult zárat csak akkor törölsz, ha a törlés pillanatában benne álló pid nem él. Egy hívásban kiolvasod a pid-et és megnézed, él-e (`Get-Process -Id`); a törlés a következő hívásban jön, közvetlenül előtte újraolvasva. Élő pidnél a törlés tilos, várni kell; ha mégis törlés történt, jelezd. *Mért kár (2026-11-21, F218a): a saját árva futás leállítása után azonnali törlés; közben a független ellenőr `futtat.py`-ja átvette a zárat, így az ő élő zárja tűnt el, és a futása egy ideig zár nélkül ment.*

## WSL-indítás — a szerver és a tesztek

*Szabály: `CLAUDE.md` „Shell” (az olvasó-szerver tesztjei csak `teszt_futtat.py`-val).*

Az olvasó-szerver és a tesztjei a WSL `pardes` disztribúcióban futnak (ott van a projekt venv-je). Két csapda, mindkettő élesben okozott hibát (2026-10-14/15):

1. **`PARDES_DB` mindig a natív példányra** (`~/pardes/pardes.db`). Nélküle a teszt a `/mnt/c/…/pardes.db`-t olvassa véletlen hozzáféréssel: 45+ perc a natív ~2 perc helyett (l. „Az olvasó-szerver tesztjei”). A kód és a `konkordancia/` a `/mnt/c`-ről olvasva gyors (#100, DT-F100a (c)).
2. **`wsl -d pardes -e bash -lc "…"`, nem `wsl … -- bash -lc`**: a `--` a WSL alapértelmezett shelljén át adja tovább a parancsot, amely a `$VALTOZO`-kat előre, üresre fejti ki.

Az asztali parancsikonok (belső 8765, nyilvános 8766, kereskedelmi 8768) az `eszkozok/olvaso_szerver/indit.sh`-t hívják (#100: régi példány leállítása, DB-szinkron `meta.epites_ts` szerint, `--ujratolt`). Feltétel: a fő checkout a `main`-en álljon, különben a régi indításra esnek vissza; merge után ezt ellenőrizd.

## 5. Archívba szabály nélkül (háttér/állapot/elavult)
befogadasra-var, f86-dontesek-2026-10-28, kulso-lektor, lexikon-ag-lezaras-2026-11-08 (szabályai sablonban/kapuban), olvaso-felmeresek-nyitva, olvaso-ketnyelvu-jegyzek, orcid, pilot-a-latvany-mercéje (elavult: az olvasó újraépül), utemezes-2026-11-11 (az IRANY felülírta), visszhang-reteg-terv (3 szabálya szabályhelyen).
