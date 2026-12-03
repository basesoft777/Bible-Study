# F252 jelentés — a gép sora: várakozási napló és a csak dokumentumot érintő push sor nélkül (szűkített változat)

**Mért lelet:** 10/100 — a main utolsó 100 PR-merge-diffjéből 10 lett volna csak dokumentum-diff (a teljes kapu sor nélkül, F217-lapgenerálás nélkül futott volna), 81 kódot vagy adatot is érint, 6 töröl, 3 csak a döntésfájl (`dontesek/uj/*.md`, B51 lapbemenet) miatt áll sorba; a várakozási napló e session két teljes kapufutását rögzítette (0 mp várakozás, 13,1 és 18,5 perc futás). A tényleges hatást (kevesebb várakozás a 218c-gazdánál) ez a jelentés nem méri: azt az integrátor a napló első napjai után méri (`python eszkozok/gepsor.py naplo --nap N`).

## Alap és határ
Brief nélküli indítás. Alap: DT1020, a szerkesztő 2026-12-02-i szűkítésével: „Igen, szűkítve” (DT-F01, `dontesek/uj/integrator-f252-szukites.md`; `IRANY.md` „Futó szálak”, ötödik kivétel). Most csak a sor várakozási naplója és a csak dokumentumot érintő push sor nélküli útja megy be. Az `--elore` elsőbbség (a türelmi idővel) és a három kiegészítő (#981) a próbalap után jön. A #980 nyitva marad; a leírása elején áll, mi ment át ide, és mi maradt ott.

## A menet
- Ág `claude/f252-szukitett-4a54aa`, a main 80e0ba99-ről.
- **Doku-push út:** a helyi `claude/f252-doku-push` ág d2611679 commitja cherry-pickkel került át. Két kétoldali hozzáadásos ütközés volt a `push_elott.py`-ben (leírás, függvények), egy a `teszt_push_elott.py`-ben; a #976 F251 lapgen-tesztsor része mindhárom helyen érintetlen maradt. Ezt a független ellenőr a d2611679 diffjével sorról sorra összevetette.
- **Várakozási napló:** kézi port a #980 `gepsor.py`-jából (b8c50593, 6cd78212), az `--elore` elsőbbség, az `_elore_ido`, a türelmi idő (`_elore_turelem`, `PARDES_SOR_ELORE_TURELEM_MP`) és az `elore` jegymező nélkül. Mód: `rendes`/`hatul`. A port és a #980 közti diff csak az elsőbbséget és a türelmi időt hagyja ki. A naplóteszteket az `elore` nélkül vettem át, és egy hátsójegy-teszttel bővítettem.
- `MUNKAMENET.md` „Menet-ellenőrzés” 5.: a naplóparancs és a csak dokumentumot érintő kapu egy mondatban. A halott jegy kezeléséről szóló mondat hivatkozássá rövidült (DT944).
- Tesztek: `teszt_gepsor.py` 29/29 OK, `teszt_push_elott.py` zöld. Helyi teljes kapu a gép sorában (`push_elott.py`): 0 HIBA a 77dce7e1-en (13,1 perc) és a 3782fcdd-n (18,5 perc). A végső fejen a kapufutás a PR-leírásban áll.

## Technikai döntések (DT920)
1. **A 250 ezres hook-üzenet nem jött át** (`kontextus_figyelo.py`). A napló nem függ tőle; a `MUNKAMENET.md` „Keret” szabálya („250 ezernél figyelmeztet, 300 ezer a csere”) már ma áll; a szűkített `IRANY.md`-sor csak a két elemet sorolja fel. Ha kell, a #980-ból jön.
2. **Átültetés:** a doku-pushnál cherry-pick (egy commit, kétoldali ütközés), a naplónál kézi port: a #980 egy commitban keveri az elsőbbséget és a naplót.
3. **A döntésfájlra nincs kivétel.** A `dontesek/uj/*.md` a lap bemenete (`adat/lapgen_bemenetek.tsv` B51: a lapon a döntés dátuma áll), ezért az ilyen diff sorba áll. A biztonságos irány marad; a 100 PR-ból 3-at érint (a mért leletben).
4. **`--reszleges`/`--lepes`:** csak dokumentum-diffnél ezek is kihagyják az F217-et (lapot nem generálnak). Ez most a fájl leírásában áll; külön teszt nincs rá, mert a `kapu()` lépései nem bonthatók ki mock nélkül.
5. **A napló első fejléce:** két egyidejű első író második fejlécét az olvasó kihagyja. A fejléc nincs verziózva: ha a #980 a próbalap után új oszlopot hoz, a régi fájlt át kell nevezni, különben a `naplo_olvas` üreset ad (a #980 jegyzetébe).

## Code-review
`/code-review high` az `origin/main...77dce7e1` tartományon: 4 lelet, mind javítva (`3782fcdd`):
1. `MUNKAMENET.md` 5.: a mindig betöltött fájl régi mondat rövidítése nélkül bővült (CLAUDE.md, DT944/DT952). Javítva: a halott jegyről szóló mondat hivatkozás lett.
2. `push_elott._e28_indulna`: minden hívás a `sys.path` elejére szúrta az `ellenorzes` könyvtárat. Javítva: egyszer, a végére.
3. `gepsor.naplo_olvas`: két egyidejű első író esetén a második fejléc adatsorként jelent meg. Javítva, teszttel.
4. `teszt_gepsor`: az írási hiba tesztje a fájljogosultságon múlt (root alatt nem éri el a hibaágat). Javítva: kikényszerített `OSError`, és a fájl nem keletkezik.

## Független ellenőr
`fuggetlen-ellenor` (Fable 5.2) a `80e0ba99..3782fcdd` diffen: `ELTÉRÉS: 3 tétel`; a többi pont OK. Benne: nincs `--elore`- vagy türelmiidő-nyom; a doku-út nem indít lapgenerálást sor nélkül; a forrásréteg .md-i soha nem „csak dokumentum”; az F251-rész sértetlen. A `teszt_futtat.py --diff` kilépési kódja 0, új bukás nincs. Egy javítókör:
1. **A teszt neve mást állított, mint a valódi viselkedés** (a „döntésfájl: sor nélkül” eset hamis `lap_fn`-nel ment át, a valódi B51 sorba állítja). Javítva: a tesztben a döntésfájl helyett parancsfájl áll, és egy valódi `lap_erintes`-sel futó eset igazolja, hogy a döntésfájl sorba áll. A kivétel kérdése: technikai döntések, 3.
2. **Hiányzott ez a jelentés.** Javítva.
3. **A doku-út `--reszleges`/`--lepes` módban is hat, dokumentálatlanul.** Javítva: a leírásban (technikai döntések, 4.).
Megjegyzésként: a napló fejléce nincs verziózva (technikai döntések, 5.). A „Kapufutás csak `--hatul`” pont nem ellenőrizhető: a két kapufutás rendes jegy volt; a sor üres volt, a napló szerint 0 mp-et vártak, és mögéjük állt egy másik worktree F217-futása.

## Az integrátornak
- A hatás mérése a napló első napjai után: `gepsor.py naplo --nap N`. A 218c-gazda várt percei a doku-PR-ok sor nélküli futása előtt és után.
- Ha a döntésfájlos doku-PR-oknak is sor nélkül kell futniuk (a 100-ból 3), az a B51 lapbemenet szűkítése (pl. csak a `DONTESEK.md` számozott sorai). Ez tartalmi kérdés, itt nem nyúltam hozzá.
