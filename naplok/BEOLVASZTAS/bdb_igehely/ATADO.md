# F241 KI23.5 + KI23.7 (C szál) — átadó a következő gazdának (2026-12-25, claude-opus-5-6)

**Csere oka:** a gazda kontextusa a 480 ezres megállásnál jár (a kapitány döntése). A korábbi átadó a git-előzményben (`2fb9d64d1`).
- Ág: `claude/f241-ki23-5-szal`, munkafa `~/wt-f241-ki23-5-szal` (VPS). Alap: a gyűjtőág **rögzített** feje `e303e18a7`; további mozgó alapot ne kövess (kapitány). A három lista foltjainak egymásra illesztését (A → B → C) más végzi.
- Brief: `~/.pardes/briefek/SZAL_C_utod_brief.md`, `SZAL_C_brief.md` („A lista szerződése”), `KI23_5_dontesek.md`, `KI23_7_dontesek.md`. A kapitány címe mindig a brief fejlécében.
- Környezet: `PARDES_TANU_BDB=/home/biblialex/tanu_archivum/pardes_tanu/bdb/api`, `KI235_SCRATCH=<saját mappa a repón kívül>`, `KI235_TS=<nap>`, `KI235_ALAP=$HOME/.pardes/ki23_5/utod/j5/proba9/alap` (enélkül a `teszt_ki235.py` f tétele `FileNotFoundError`-ral bukik).
- Éles táblába írás nincs, lapgenerálás nincs, merge nincs. Nehéz futás: `python3 eszkozok/gepsor.py futtat --leiras "…" -- …`. Lemez: 4 GB szabad hely alá ne menj.

## Hol tart a KI23.5
1. **Kész, pusholva (`83aec7205`):** az Opus-kör (`ELLENOR_KI23_5.md`) hét tétele; 9818 csere, `teszt_ki235.py`. A gazda az új 24 helyet egyenként elolvasta.
2. **Vakfolt** (kapitányi döntés: két tanúval felvehető, külön commitban): 6433 hely esett ki szó nélkül; 118 új és 27 korábbi jelöltet két független Opus-olvasó mind elolvasott: 120 igazolt, a 14 rossz kontroll mind elutasítva; 28 összetapadt vagy kétes hely harmadik olvasóval: 24 igazolt, 3 pontosítva, 1 nyitott (H5162 sz4). Bizonyíték: `vak/*vakfolt*` (`0eb08802b`). A listába felvéve, lent.
3. **A #1515 zárólistájának leletei, a KÉSZ feltétele** (`~/.pardes/zarolista_1515/C3.txt`, a 9772-es listán futott):
   - besorolatlan és romlott hely nem maradhat (28 + 36 a saját, 53 szócikk a beépített összevetésben; a H7451 az első, a HAMART-001 kulcsszava);
   - a `regi_proba` nem héber cserénél (ma 1812 sor): a mérés egy commitolt TSV-be kerül, és a mező arra mutat; a pontos alak: `~/.pardes/zarolista_1515/REGI_PROBA_ALAK.md`. A beolvasztóhoz ne nyúlj; a héber cseréknél marad a `gepi`. A nem mérhető sor névvel nyitott;
   - a szűrő leletei (`ELLENOR_1515_2.md` 4. pont, ugyanott). Álriasztás, nem kell vele foglalkozni: a 9 összetapadás (régi hiba) és a 86 egybetűs tanúidézet-gyanú. Valódi: a 22 kettőzött könyvnév (a `83aec7205` javította, a szűrővel újramérendő), a 109 nyitott sor (a `83aec7205` rendezte az árvákat, újramérendő), a 16 „nincs benne a szám” tanúidézet;
   - `JELENTES.md` 53. és 63. sora régi kérdéseket hordoz: újraírandó, „Nyitott kérdés: nincs” sorral, ha igaz.
   - **A leletek besorolva** (`zaro/OSSZEFOGLALO.md`, Sonnet-alágens, a 10 094-es készülő listán; független ellenőrzés nem volt). A listába viendő, utána új próba:
     1. **Kihagyásjel:** 57 angol + 57 magyar szórendcserénk elhagyja a „֗֗֗” jelet, ahol a Sefaria „…”-t ír (`zaro/kihagyasjel.tsv`; 30 sorban a jel helye kézi). Kapitányi kérdés, a válaszig nyitva; a gazda javaslata: a jel maradjon meg a Sefaria szerinti helyén.
     2. `regi_proba`: `zaro/regi_proba_meres.py` és `.tsv` a lánc mappájába kerül, a `csere_ir.py` erre mutató mezőt írjon; 2092 sorból 2069 `hibas`, 23 `nem_merheto` (`zaro/regi_proba_nyitott.tsv`): névvel nyitott. Kivétel előtt a könyvnév-kísérőket a szomszéd cserével együtt nézd.
     3. `nyitott.tsv`: 8 sor (H3781/2, H4557/3 valódi okkal; H0834/24, H5656/7 törlendő; H6586/5, H6471/8 régi/új frissítendő).
     4. Fajtánkénti szám: beépített összevetés 56 szócikk = 43 jó változás + 13 kihagyásjel; saját összevető 46 hivatkozássor mind jó, 24 hébersor jó + 10 kihagyásjel; kettőzött könyvnév 0; tanúidézet 16 és próbahely 374 mind álriasztás.
     5. H7451: a szórendcsere jó; az „אושׁ רע” (helyesen „אִישׁ רע”) a csere előtt is megvolt. Ilyen, nem általunk okozott betűhiba még 9 helyen (név szerint az összefoglalóban): betűcsere csak két tanúval, különben nyitva.
4. A KÉSZ-ben áll: a végleges lista fájlja és commitja, a vakfolt számai a négy lapra név szerint, a fajtánkénti számok.

## A vakfolt felvétele KÉSZ (külön commit; Sonnet-kódoló, teljes próba az `e303e18a7` alapon)
- **10 094 csere** = 9818 + 276 (134 tétel, angol és magyar); 4 régi sor helyett 4 javított (H1121 sz20, H5526 sz9: hamis tartomány). A próbán 0 elutasított, 139 beolvasztó-teszt, utómérés mindkét módban, visszajátszás és összevetés zöld (igazolatlan 0; 6 sor a `kieg_m1.tsv` szerint indokolt).
- A 6433 kiesett hely: 144 javítva, 232 név szerint nyitva, 5 elvetve, 6052 javaslat nélkül (`igehely_kiesett.tsv`). A négy lapra bekerült: HAMART-001 7, ISTENTISZT-001 5, ANTROP-001 2, TEREMT-001 0; nyitott 3, 9, 2, 0 (`lap` oszlop).
- Megnézendő: a `regi_itelet.tsv` két új kézi ítélete (H0352, H3701) és a K14 kísérő „Lev”-je; a `valtozas.py` feloldás-ellenőrzése a vakfolt cseréit nem vizsgálja (a generátor ellenőrzi).
- Próbaklón, KI23.5 beírva: `~/.pardes/ki23_5/utod/j5/proba9/klon` (a `k5`-re támaszkodik, az nem törölhető). A 3. pont javításai után újrafuttatandó: `proba.py --megall-hu` → `szotar_folt.py` → `proba.py`; csak az az állapot a KI23.7 bemenete.
- A `folt_ir.py` a mások által átírt `test_y4` sornál nem áll meg; az A lista foltjával nem próbált.

## KI23.7: mi kész, mi van hátra
- **„[…]” jel:** vak minta lezárva (`bdb_jel/vak/MERES_kieses2.md`: valódi 112/112, a kontrollok ismétlése mind elutasítva). Lista: `kieses_csere.py`; a mostani `csere/kieses_*.tsv` a proba8-állapoté, a végső állapoton újrafut. Kapufolt: `folt/kieses_kapu.patch` (a `KIESES_LISTA_SHA1` a végső futás után a foltban átírandó). A hét jel nélküli cella név szerint nyitva, a négy lapra egy sem esik.
- **Rövidítőjelek:** `jel_csere.py` a kapu saját szabályával számol; a próbán 17 427 sor, 0 elutasított, 4013 nyitott (a négy lapra 296). Kapitányi szabályok: egy lánc; kötött mintasor; G0 csak soronkénti ítélettel; geresre ható saját tartalmi csere mezőjébe jel nem mehet. A négy lapra eső nyitott sorokat a kapitánynak név szerint meg kell írni.
- **Kérdéses 539 hely (X11):** a KI23.5 szórendcseréje a szomszéd jelet már rendbe tette, ezért ma írhatónak számít. Külön vak minta kell (angol 50, magyar 50, 98%); bukás esetén nyitva.
- **A lánc egy paranccsal** (a KI23.5-tel beírt klónon; 60–90 perc, induláskor 10 GB szabad hely; egyben még nem futott végig, a kivételek és az átváltás lépése az új alapon nem próbált):
  `python3 eszkozok/gepsor.py futtat --leiras "KI23.7 végső" -- bash naplok/BEOLVASZTAS/bdb_jel/ujrafuttat.sh <beírt klón> <üres mappa a repón kívül>`
- Utána: Opus-kör a KI23.7 és a „[…]” listára, a négy szám, a minőségőr, a #1515 zárólistája a javított eszközzel, `JELENTES.md` mindkét mappában, `lap_nyitott.py` újrafuttatása.
- Nyitva: H6307 sz3 magyar „arab […]” (a hamis jel párja-e), H8130 sz2 korábbi etióp jele rossz helyen, H6808 sz2 magyar, H5265 sz10.

## A négy szám és a minőségőr (a 9694-es listán mérve)
198 piros kiírás soronként: 193 mérési korlát, 2 a lista hiánya (H1624 javítva, H8313 sz5 nyitva), 3 nem eldönthető (`pirosak/pirosak.tsv`). H2398: a cikk jelöletlen héber számot ír, az átváltás után újramérendő. H6903: a rövidítőjel helye az olvasóban szemmel nézendő. Minőségőr: M1 két helye a `kieg_m1.tsv`-ben megokolva; M2, M4, M5 a lista előtt is hibás volt, a miénk hozzátesz (7 kulcs, 1 vak minta, 4728 kulcs); a Macula ellen szóló 179 szópár mind jó (`pirosak/m5_itelet.tsv`).

## Csapdák
- Két, ugyanabba a mappába író alágens külön klónt kapjon (`git clone -s`), a kész fájlokat a gazda másolja az ágra.
- Az angol cella összevont שׁ/שׂ jelet (U+FB2A/B) használ, a magyar felbontottat: összevetni csak kanonikusan szabad (`kozos.py` `kan_helyek`, `atir`).
- Az `igehely.py` a `csere/ki23_5.tsv`-t olvassa: új csere után újra kell futtatni, a számok zárását maga ellenőrzi.
- `KI235_SCRATCH/vak` alatt ne álljon `valasz_*.tsv`. Az olvasó-szerver tesztje csak a `python eszkozok/teszt_futtat.py --gyors` úton.

## Klónok (`~/.pardes/ki23_5/`, a végén törlendők)
`utod/k5`, `utod/j5` (a beírt próbaklón a KI23.7 bemenete), `utod/k7` (a jellista próbaállapota), `utod/zaro`, `utod/ikrek`, `utod/pirosak`, `proba8`. A `tilto7` az előd előtti maradék, tartalmát nem néztem végig.

## Bemenet a KI23.21-hez (szakaszolás): nyitott soraink üres vagy elcsúszott magyar szakasszal (2026-12-24)
A `nyitott.tsv` 132 sorát néztem át a `proba9` állapotán (9772 csere beírva; ott 1208 üres magyar cella). A KI23.7 listáit nem.
- **H1696 sz25** (szórend: מִשְׁפָּטִים וַתְּדַבֵּר): a `bdb_szakasz_hu` sz25 cellája üres, a magyar szövege a sz24 végén áll („Megjegyzés. — …”).
- **H8104 sz6** (15:16 → 2Sam 20:3): a sz6 cellája üres, a magyar szövege a sz5-ben áll („3 vége), עַל személy …”). A csere párja ezért nem volt azonosítható.
- H5676 sz6: a cella szintén üres, de a sor nem emiatt nyitott (vak ítélet: nem biztos).

**Nem szakaszhiba, hanem a mi keresőnk hibája volt** 19 „a magyar pár nem található” sor (összevont és felbontott שׁ/שׂ): a `83aec7205` javította.
