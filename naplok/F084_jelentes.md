# F0.84 — jelentés: az E26 helyőrző-kapu ismerje el a nyitott PR-ra mutató main-beli hivatkozást (D49 (A))

**Mért lelet:** a #820 (`ce14e1ef`, ágazási pont `fe37880b`) E26-találata a javítás előtt 8, utána 4 (helyben, `fo_ref=origin/main`; a CI-s `mas_prok`-ágat nem futtattam); a D49-es négy találat (négy `F239`-helyőrző: „a main-en már áll”) megszűnt, a maradék 4 másik hiba: a #820 saját négy sora egy már kiosztott, definíció nélküli régi névre (`N-F240a`, azóta `N249`) hivatkozik. <!-- szamkiosztas-kihagy --> **Ezért a brief (1) pontja nincs teljesen teljesítve: a #820 a kapujavítással is kap 4 E26-HIBÁT**, amit a #820 gazdájának kell javítania (végleges szám vagy kihagy-jelölés); nem D49-eset.

## Mit változtattam

`eszkozok/ellenorzes/szabalyok.py`: új `e26_main_hivatkozas_erre_a_pr_re_mutat`; az `e26_helyorzo_utkozes` „a main-en már áll” ága kihagyja a helyőrzőt, ha mind teljesül:

1. a PR a helyőrzőt a saját `dontesek/uj/` vagy `nyitott/uj/` fájljában definiálja;
2. a main-en (`fo_ref`) nincs definíciója;
3. az ágazási ponton a helyőrző sehol nem állt (a main-beli hivatkozások mind az ágazás után kerültek fel). Az ágazási pont a PR **definiáló commitjából** számolódik (`merge-base fo_ref <def-commit>`), ezért ha a PR közben a main-t beolvasztotta, a jogos eset nem bukik újra.

Változatlanul HIBA: a main még ki nem osztott fájljában álló definíció; másik nyitott PR helyőrzője (`mas_prok`); az ágazáskor már a main-en álló hivatkozás; definíció nélküli hivatkozás; a fő `DONTESEK.md`-ben definiált helyőrző; végleges szám ágon. A `hely` paraméter kikerült (nem használtuk).

## Technikai döntés: nincs időrendi feltétel

Első változatban a definíció szerzői idejét a main-beli hivatkozáséhoz kötöttem. A valós #820-on megbukott: egy definíciós commit 2683 másodperccel későbbi, mint a main-beli brief-hivatkozás, pedig a hivatkozás jogos. A feltétel ezért kikerült.

## Maradék kockázat (az integrátor döntése)

A kivétel tágabb, mint a #904 → #913 előtti kapu: átmegy az ágazás után a main-re került, de **más PR-ra vagy elavult névre** szánt hivatkozás is, ha a vizsgált PR az egyetlen definiáló (újrahasznált, már kiosztott név; régi alapról ágazó PR; PR nélküli ág helyőrzője). A korábbi `test_valodi_sorrend_arva_hivatkozas_a_mainen_utana_definicio` pontosan ezt bukta, ezért törölve. A két PR közös neve továbbra is bukik a CI-ben (`mas_prok`), helyben nem. Rebase után az ágazási pont a rebase-elt commitból számolódik, tehát a már a main-en álló hivatkozás újra bukik (a hibaüzenet tanácsa: frissítsd az ágat).

## Tesztek

`test_szamkiosztas.py`, `E26HelyorzoUtkozesTeszt`: a `_agak` új `fo_elobb`, `beolvaszt` paramétert kapott; új tesztek: jogos eset (DT és N), main-beolvasztás utáni jogos eset, ágazáskor már álló hivatkozás, a main ki nem osztott definíciója, másik nyitott PR, fő fájlban definiált helyőrző, végleges szám ágon.

## Helyi tesztfutás

`teszt_futtat.py --gyors`: négy fájl bukott (`teszt_angol_javitott`, `teszt_bdb_vers_jelentes`, `teszt_blokkfej`, `teszt_pilot_aranymintaval`); egyik sem importálja az E26-kódot. A `teszt_bdb_vers_jelentes` az `origin/main` állapotán is ugyanúgy bukik (2 hiba + 2 hibaüzenet), a `teszt_pilot_aranymintaval` az integrátor szerint a main-en is bukik helyben; a kapu a CI.
