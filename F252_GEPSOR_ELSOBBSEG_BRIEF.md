---
feladat: 252
cim: Az ötödik kivétel: a gép sora a generátoré (--elore, várakozási napló, 300-as csere, doku-push sor nélkül) és a három kiegészítő
kod: GEPSOR_ELSOBBSEG
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: SYSTEMS
allapot: fut
alap: origin/main
merce_vakfolt: a tesztek a sor sorrendjét, a napló sorait, a hook-üzenet szövegét és a doku-push sor nélküli útját mérik, azt nem, hogy a gazda valóban kevesebbet vár-e (ezt csak a várakozási napló mutatja meg a következő napokban); az akadály-jelentés a naplóból és az átiratokból számol, a cserék okát csak az átadók szövegéből látja
szerkeszto_szava: „Igen, most (Javasolt)” / „Döntésfájl-jelzés, Kontextus-bontás, Saját integrátori ütem” (2026-12-01, chat; DT1020)
ad: a 218c-gazda futása a gép sorában minden váró elé kerül (futót nem szakít meg); a sor naplózza a várakozást; a 250 ezres hook-üzenet nem hív cserére (csere 300-nál); a csak dokumentumot érintő push nem áll sorba; a döntésfájl növekedését hook jelzi a futó fordulóban; kontextus-bontó és gépi akadály-jelentő szkript az integrátor napi kétszeri ütemezett futásához
kovetkezo: PR1 (csomag), PR2 (kiegészítők); mindkettőn /code-review high és független ellenőr; merge-kérés az integrátornak; az ütemezett feladatot az integrátor hozza létre merge után
olvas: [naplok/FABLE_VALASZ_LASSITOK_2026-12-01.md, eszkozok/gepsor.py, eszkozok/kontextus_figyelo.py, eszkozok/push_elott.py]
ir: [eszkozok/gepsor.py, eszkozok/teszt_gepsor.py, eszkozok/kontextus_figyelo.py, eszkozok/teszt_kontextus_figyelo.py, eszkozok/push_elott.py, eszkozok/teszt_push_elott.py, eszkozok/dontes_figyelo.py, eszkozok/teszt_dontes_figyelo.py, eszkozok/hook_indito.py, eszkozok/kontextus_bontas.py, eszkozok/akadaly_szemle.py, eszkozok/teszt_akadaly_szemle.py, .github/workflows/ellenorzes.yml, MUNKAMENET.md, naplok/F252_jelentes.md]
fugg: []
---

# F252_GEPSOR_ELSOBBSEG_BRIEF.md — A gép sora a generátoré

*FELADATOK #252 · Modell: opus · v1 · 2026.12.01*

## 1. Cél
A DT1020 (ötödik kivétel a DT1004 alól) végrehajtása. A Fable-tanácsadó szerint (`naplok/FABLE_VALASZ_LASSITOK_2026-12-01.md`) a próbalapig a fő lassító a gép közös sora: a 218c-gazda futásai 40–80 percet várnak más munkák kapufutásai mögött; mellette a 250 ezres hook-üzenet miatt a sessionök 300 helyett 250 ezernél cserélnek, és a lassítókról nincs mért adat.

## 2. Hatókör
Benne (PR1, a Fable 2. rész „Hiányzó” 2., 3., 5., 6. pontja):
1. `gepsor.py futtat --elore`: a jegy a futó mögé, minden váró elé kerül; futót nem szakít meg; a régi kódú példányokkal is működik (a sorrend a fájlnév). Csak a 218c-gazda használja; a sor kiírja; a próbalap után kikerül.
2. A gép sorának várakozási naplója (jegy, belépés, indulás, vége, worktree).
3. A 250 ezres hook-üzenet: „döntések fájlba; a munka 300 ezerig folytatható, csere csak ott” + teszt.
4. A csak dokumentumot érintő push sor nélkül fut (a `RESZLEGES_LEKEPEZES` üres vagy csak E18-as sora); az E28 és a lapgenerálás soha nem indul sor nélkül + teszt. Közös fájl a #976-tal (F251.1): arra rebase-elve, vagy külön kis PR.

Benne (PR2, a kiegészítők):
5. Döntésfájl-jelzés: PostToolUse-hook a `kontextus_figyelo.py` mintájára, a felhasználói `~/.claude/settings.json` indítóján át; konfigurálható út; hibánál csendben 0.
6. `eszkozok/kontextus_bontas.py`: az átiratból eszközönként a visszaadott méret és a várakozó fordulók száma.
7. `eszkozok/akadaly_szemle.py`: gépi akadály-jelentés (várt percek, cserék és okuk, ismétlődő bukások).

Nincs benne: az ütemezett feladat létrehozása (az integrátoré, merge után); a felhasználói `settings.json` módosítása a szerkesztő jóváhagyása nélkül; az (A) közös gyorsítótár; az `eszkozok/lapgen/` bármely fájlja.

## 3. Elfogadási feltételek
Két (vagy a (4) külön PR-jával három) PR zöld CI-vel, `/code-review high` és független ellenőri szakasszal a `naplok/F252_jelentes.md`-ben; a jelentés első sora a mért lelet számmal. Kapufutás csak `--hatul`.

## 4. Döntésnapló
- 2026-12-01 (integrátor, a felhasználó felhatalmazásával): indítás brief nélkül; alap: DT1020, a szerkesztő szava szó szerint: „Igen, most (Javasolt)”; a kiegészítőkre: „Döntésfájl-jelzés, Kontextus-bontás, Saját integrátori ütem”. A brief az első PR-ba kerül.
- 2026-12-01 (integrátor, a felhasználó felhatalmazásával): a befogadás két tartalmi pontja (a szerkesztő szava, a vakfolt) jóváhagyva; kiegészítés: a jelentés első sora kimondja, hogy a hatás (kevesebb várakozás a gazdánál) a várakozási napló első napjai után mérhető, és ezt az integrátor méri az akadály-szemlében. A „csak dokumentum” feltétel: a forrásréteg `.md`-i (`motivumok/`, `tematikus_lezart/`, `genezis/`, `ujszovetseg/`, `melyelemzesek/`, `motivumlog/`) soha nem tartozhatnak bele; teszt igazolja.
- 2026-12-01 (integrátori megfigyelés, technikai döntés a sessioné): az elsőbbségi futás vége után 180 mp türelmi idő, amíg hátsó jegy nem indul (a gazda két futása közé 21:56-kor egy hátsó kapu csúszott be).
