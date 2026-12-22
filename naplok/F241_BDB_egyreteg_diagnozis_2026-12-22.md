# BDB egyréteg — 3. átadó (a 2. utód gazda, claude-opus-5-6, 2026-12-22)

Ág `claude/f241-bdb-egyreteg`, fej `0f45c235b`, munkafa `D:\Claude\Bible-Study\zen-goldstine-19fc7b`, tiszta. **Ebben a menetben kód és adat nem változott, commit nincs:** a diagnózis kész, a javítás hátravan.
Érvényes marad: `BDB_egyreteg_utod2_brief.md` (1–6. lépés, majd megállás), `BDB_egyreteg_atado_2.md`. Mérőszkriptek és TSV-k: `BDB_egyreteg_meres_3\` (a repó gyökeréből futnak; `nyom/merleg/ket` argumentuma a main szakasztáblája fájlban, ugyanabba a mappába mentve: `git show origin/main:adat/bdb_szakaszok.tsv`; `mq2` előtt `mq` fut).

## 1. Az 50 változott besorolás: KÉSZ, 50/50 javulás, romlás 0
A main tábláján a hivatkozás könyvneve hibás volt az első helyen (pl. H8415 „Isa 71:20” a „Psa 71:20” helyett), ezért a kereső egy későbbi azonos hivatkozásra ugrott. A javított adaton a helyén találja meg. Bizonyíték: az új hely latin betűs környezete a TSV-ével 1,00 egyezés mind az 50-nél, a régié 0,25–0,47 (`merleg.tsv`). A „romlásnak látszó” sorok (H7916/1, H7101/4–5, H8217/2: fej; H5186/4, H6663/1: Qal/-) a szócikk alaklistájában állnak, nem a jelentés alatt. H7843/100 (Ézs 36:10): a BDB-ben a Hiph'il 1. alatt áll, javulás.
**Mellékhiba, javítandó:** 24 `biztos` sor `ketes` lett, 2 (H1004) kétes oka változott (`ket.py` listája, 26 sor). Ebből 23 `jp_illesztes` álriasztás: a TSV hibás versalakját („Prov 25:11”) keresi a táblában, ahol már „Prov 15:11” áll. Javítás: `tabla_hivatkozas_javit` a párosított tábla-hivatkozás `nyers` alakját is adja tovább (`nyers_tabla`), a `TablaPont.keres` ezt keresse; a kimenet `nyers` mezője marad.

## 2. A Sonnet-kód Opus-átnézése: KÉSZ, 15 tétel
`BDB_egyreteg_opus_kor_3.md`. A két legsúlyosabb: a H7451 négy szakaszának hivatkozásszáma 0-ra esik a HAMART-kártyán, és az E19 TypeErrorral bukik (a CI piros lenne).

## 3. Bukó tesztek, okonként
- `teszt_forditas_kapuk` BdbJavitas, 11: a 7 `javitva` sor átment az adatba, a teszt a valódi táblára épült. A kapu logikája él: a teszt kapjon rögzített 7 soros mintatáblát (a `K._JAVITAS[K.JAVITAS_UT]` cseréje), az elvárt értékek változatlanok. A `forditasok.tsv`-ben `[BDB: …]` jelölés 0.
- `teszt_szakasz_bemenet`: 3 hiba oka az `emeles.py` 957. sorának `relpath`-ja, ha a TEMP más meghajtón van; TEMP=D: mellett ez a 3 elmúlik, és **1 valódi bukás marad**: `test_kezi_regi_sor_dt_f128f` (H8415: `—` és `domen` sorok is vannak a Strong alatt). Oka nincs kivizsgálva; nézd meg, a main-en is bukik-e.
- `teszt_bdb_vers_jelentes`, 2: mindkettő az `adat/ismert_helyi_bukasok.tsv`-ben áll (F240.L8 óta a main-en is bukik; a H0068 pozíciója 3699 → 3703 a main-en is). Nem ennek az ágnak a hibája; a hash-t nem írtam felül.
- `ki16_szamlalo/teszt_adat`, 1: **valódi adathibát jelez**, l. 4. A tesztet nem átírni kell.
- `teszt_bdb_egyreteg`, 1: javítható, l. 5.
- NEM FUTOTT: `teszt_kartya`, `teszt_angol_javitott`, `teszt_olvaso_szerver`, a lapgen-tesztsor, `sqlite_epit`.

## 4. Új lelet: az ág hamis maqqéf-kötéseket írt az adatba
A maqqéf-lépés a fordított szórendű futamokban is kötött: H8478/10 most „כָּל־תַּחַת הַשָּׁמַיִם”, helyesen „תַּחַת כָּל־הַשָּׁמַיִם”; „אֶל־בָּא” a „בָּא אֶל־” helyett. A tanúja lexikai volt (létező szópár bárhol), nem a szócikk szövege.
Az ágon bekerült kötések a szócikk SAJÁT Sefaria-szövege ellen: 4314-ből 3510 igazolt; 804 nem. A 804 a TAHOT szópárjaival és a futam szavainak rendjével tovább bontva:
- 452 TAHOT-szópár, 2 laza egyezéssel igaz: marad;
- **52 biztosan rossz rend** (43 `SEF_MAS_REND` + 9 `tahot_szopar_DE_sef_mas_rend`), a helyes rend a `mq2.tsv` utolsó oszlopában; +1 `sef_tobb_rend` kézzel nézendő;
- 297 `igazolatlan`: végigolvastam, a többségük helyes kötés (tulajdonnév, elütés miatt nem egyezik). Tételesen rossznak látszik:
  - egy szó kettévágva: H0270/2 א־חד, H0309/2 א־חחר, H2223/2, H2691/9, H2695/2 ח־צר, H3068/4, H3135/2, H3270/4, H4098/2 מד־שה, H5006/9, H7602/7;
  - fordított futam: H0270/3, H0874/4 (2), H1004/5, H1916/2, H1121/24, H1980/21, H1984/13, H2015/6, H2022/5, H3041/2, H3045/5, H3383/2, H3559/21, H3611/3, H3655/4, H3722/19, H4480/8, H4480/32, H4931/7, H5719/2, H5920/13, H5920/23, H7186/4, H7307/6, H8210/10, H8389/2, H8415/5, H8503/3.
  Ez a lista szemre készült, nem tanúval.
Javasolt javítás, egyszeri szkripttel (`archivum/bdb_egyreteg/`): ahol a saját Sefaria-szöveg megadja a rendet, az kerül be (a betűcserét külön kezelve, a geres a rövidítés után); ahol a kötés hamis és nincs tanú, a main nyers alakja áll vissza. Ugyanígy a magyar szövegben, a `bdb_forras_jelolt.tsv`-ben (a rendezett sor törlődik, a visszaállított `forras_alak` a nyersé), a `belso_fejek` eltolásaiban; utána `bdb_szakasz_hu`, `bdb_vers_jelentes`, L11-lista újragenerálva.
Az L11-listáról 89 kulcs esett ki, 76 került be (`l11.txt`): 69-nél a futam ugyanaz maradt, csak a maqqéf vonta össze a kulcsot, tehát ezek nem javulások.

## 5. H6910 sz2, H8432 sz2: a tanú igazolja, javítandó
Sefaria BDB: H6910 (Ez 22:20) „קְבֻצַת כֶּסֶף … אֶל־תּוֹךְ כּוּר” (rid BDB08637); H8432 (2Móz 14:23) „ויבאו … אל־תוך הים”. A magyar szövegben ugyanez a két hely.

## 6. Gyakoriságszám az olvasóban: ok megvan, javítás nincs
A `lekerdezesek._szakasz_szovegek` csak a `jel` + `szoveg` mezőt fűzi össze; a szám a `gyakorisag` oszlopban megvan (717 sor, 17-ben kettő), a TSV-ben 716 `_N` áll. A `blokkok._GYAKORISAG_RE` a szóhoz tapadt `_N`-t teszi alsó indexbe. Javítás a lekérdezésben, az oszlopból: `fej` sornál a címszó után, `point` sornál a `jel` után; a helyet a TSV 716 `_N`-jéhez mérd, az eltérőket listázd.

## Szerkesztői / kapitányi kérdés
A régi, nyitott sorrend-maradékból (`heber_sorrend` / `jelolt_marad`) 4445 sornál a saját Sefaria-szöveg egyértelműen más rendet ad, 2752-nél a mai rendet igazolja, 5338 nincs a tanúban, 6726 egyszavas vagy túl hosszú, 8 több rendű. Betűvázon mért gépi szám, kézi mintával nem ellenőrzött. A 4445 beírása hatókörbővítés: nem kezdtem el.

## `lap-javit.md` 62. sora
A kapitány továbbította a szerkesztő engedélyét; a gazda sessionjében a szerkesztő még nem válaszolt, a fájl változatlan. A `bdb_igehely_javitas.tsv` már nem javít (86 `jelolt_marad`, 0 `javitva`). Javasolt sor: „- BDB: közvetlenül az adatban, az `adat/bdb_szakaszok.tsv` (angol) és az `adat/forditasok.tsv` (magyar) érintett sora; az angol sor `eredet` mezője jelzi a javítást; javítótábla nincs;”. A 60. sor ellentmond ennek, arra engedély nincs.

## Hátra, sorrendben
Opus-kör 1., 4., 7., 12., 13. és az átadó 1., 4., 5., 6. pontja (adat, majd kód Sonnet-alágenssel, átolvasva) → újragenerálás → 3. tesztek és a le nem futottak → jelentés, megállás a 7. lépés előtt. Az E19 a #1378 beolvadása után.
