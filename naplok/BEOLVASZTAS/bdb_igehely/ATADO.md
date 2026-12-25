# F241 KI23.5 + KI23.7 (C szál) — átadó a következő gazdának (2026-12-25, claude-opus-5-6)

**Csere oka:** a gazda kontextusa a 480 ezres megállásnál jár (a kapitány döntése). A korábbi átadó a git-előzményben (`2fb9d64d1`).
- Ág: `claude/f241-ki23-5-szal`, munkafa `~/wt-f241-ki23-5-szal` (VPS). Alap: a gyűjtőág **rögzített** feje `e303e18a7`; további mozgó alapot ne kövess (kapitány). A három lista foltjainak egymásra illesztését (A → B → C) más végzi.
- Brief: `~/.pardes/briefek/SZAL_C_utod_brief.md`, `SZAL_C_brief.md` („A lista szerződése”), `KI23_5_dontesek.md`, `KI23_7_dontesek.md`. A kapitány címe mindig a brief fejlécében.
- Környezet: `PARDES_TANU_BDB=/home/biblialex/tanu_archivum/pardes_tanu/bdb/api`, `KI235_SCRATCH=<saját mappa a repón kívül>`, `KI235_TS=<nap>`, `KI235_ALAP=<a munkafa>` (enélkül a `teszt_ki235.py` f tétele `FileNotFoundError`-ral bukik).
- Éles táblába írás nincs, lapgenerálás nincs, merge nincs. Nehéz futás: `python3 eszkozok/gepsor.py futtat --leiras "…" -- …`. Lemez: 4 GB szabad hely alá ne menj.

## Hol tart a KI23.5 (2026-12-25, a lista lezárása)
**A hat hátralévő pontból öt kész, a próbabeírás zöld; a zárólista összesítője még BUKOTT.** Számok, névsorok, a leletek besorolása: `JELENTES.md`.
- Lista: `csere/ki23_5.tsv`, 10 098 csere; nyitott 338 (`nyitott.tsv`). Sorrend új cserénél: `valtozas.py` → `csere_ir.py` (maga futtatja a `regi_proba_meres.py`-t, és kétszer épít, ha nem mérhető sor van) → `igehely.py` → `folt_ir.py`, `tilto_folt.py` → commit → próba.
- Kihagyásjel: `kihagyas.py`, egyenkénti helyek a `kihagyas_kezi.tsv`-ben. Két tanús kézi csere: `kezi_potlas.tsv`; a felülírt gépi nyitott sor régi alakja a `nyitott_kezi.tsv` `valtja` oszlopában.
- Zárt tanú: `BDB_VERS_IGEHELY_HU`, 54 sor (a kapitány döntése; `folt_ir.py` `ZART_TANUK`).

**Hátra van:**
1. Öt közös tesztfájl várt értéke a beírással elavul (`JELENTES.md` 6.): foltként írandó át, soronként megnézve, hogy a régi érték tényleg a hibás szöveget várja.
2. A négy szám 18, a korábbi magyarázatban nem szereplő piros sora és a minőségőr számai az alaphoz mérve.
3. A gyors kapu két bukott lépésének oka (F244, E2–E39).
4. A H6471 8. szakasz betűhibája két tanúval javítható (Sefaria, Neh 6:5).
5. Független Opus-kör az új sorokra.

**Próba:** `python3 proba.py <munkafa>` `KI235_SCRATCH=~/.pardes/ki23_5/utod/j5` mellett a meglévő klónt állítja vissza, újat nem készít; 4 GB alatt megáll. A klón most a 10 098-as lista beírt állapota: ez a KI23.7 bemenete. Mielőtt írsz bele, nézd meg, nem olvassa-e a KI23.7 `kis_proba.py`-ja.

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
