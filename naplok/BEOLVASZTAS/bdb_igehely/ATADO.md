# F241 KI23.5 + KI23.7 (C szál) — átadó a következő gazdának (2026-12-25, claude-opus-5-6)

**Csere oka:** a gazda kontextusa a 480 ezres megállásnál jár (a kapitány döntése). A korábbi átadó a git-előzményben (`2fb9d64d1`).
- Ág: `claude/f241-ki23-5-szal`, munkafa `~/wt-f241-ki23-5-szal` (VPS). Alap: a gyűjtőág **rögzített** feje `e303e18a7`; további mozgó alapot ne kövess (kapitány). A három lista foltjainak egymásra illesztését (A → B → C) más végzi.
- Brief: `~/.pardes/briefek/SZAL_C_utod_brief.md`, `SZAL_C_brief.md` („A lista szerződése”), `KI23_5_dontesek.md`, `KI23_7_dontesek.md`. A kapitány címe mindig a brief fejlécében.
- Környezet: `PARDES_TANU_BDB=/home/biblialex/tanu_archivum/pardes_tanu/bdb/api`, `KI235_SCRATCH=<saját mappa a repón kívül>`, `KI235_TS=<nap>`, `KI235_ALAP=<a munkafa>` (enélkül a `teszt_ki235.py` f tétele `FileNotFoundError`-ral bukik).
- Éles táblába írás nincs, lapgenerálás nincs, merge nincs. Nehéz futás: `python3 eszkozok/gepsor.py futtat --leiras "…" -- …`. Lemez: 4 GB szabad hely alá ne menj.

## Hol tart a KI23.5 (2026-12-25, 14:30; a zárás folyamatban)
**A kapitány címe: `local_28fae41c-5fad-4b58-8b45-c69e8c334072`.** Az ág, a munkafa és a `j5/proba9/klon` a miénk. Döntések: `~/.pardes/briefek/KI23_5_dontesek.md`, az utolsó szakasz a legfrissebb.

**1. A lista két ponton nyílt meg (kapitányi döntés); más sora nem változhat:**
- H6951 7. szakasz: a kihagyásjel a Sefaria szerinti helyére; ugyanez a minta a teljes listán géppel keresve. Mérés: `kihagyas_tapadt.tsv`.
- Ellentmondó tanúvers: a sor kiesik és névvel nyitott, ha a megnevezett versben ugyanazok a szavak más sorrendben állnak. Mérés: `ellentmondas.py`, `ellentmondas.tsv`. **80-nál több hely, vagy a négy lap szava: megállás, kérdés a kapitánynak.**
- **Mérve (2026-12-25), a lista még nincs átírva:** ellentmond 19 hely, 38 sor; ebből három a HAMART-001 szava (H2403/5 gerinc, H6440/47 és 48), ezért a kapitány válaszáig nem vehetők ki. Jóváhagyandó a `ellentmondas.py` mentő köre is (8 helyet tart meg, köztük a H8034/4-et). Tapadt kihagyásjel 4 hely, 8 sor (H1598/5, H3772/27, H6951/7, H7786/3): a javítás a `kihagyas.javit`-ban, a darabszám-ellenőrzés elé (tapadt jelnél a jelet le kell venni, és a `gepi_hely` helyezi el); még nem próbált.
- Sorrend utána: generátor javítása → `valtozas.py` → `csere_ir.py` → `igehely.py` → `folt_ir.py`, `tilto_folt.py` → `teszt_ki235.py`, `teszt_igehely.py` → commit → próbabeírás. Az új darabszám az új kötött szám.

**2. Az öt közös teszt foltja:** `folt/tesztek_varthato.patch`, soronkénti igazolás `folt/tesztek_varthato_igazolas.tsv` (193 tétel). A lista változása után újra kell mérni. Nyitott leletek:
- **L1, `teszt_bont.py` piros:** a beírás nem frissíti a `bdb_szakaszok.tsv` `eredet` mezőjét (856 átírt szakasz `nyers` jelű marad). Ok: a `beolvaszt.py` `eredet_kovetendo` csak akkor ír, ha az alapban még nincs ilyen oszlop. Kódjavítás kell, a beolvasztó közös fájl.
- **L2, `teszt_bdb_egyreteg.py` piros:** H7126 3. szakasz, a „דֿ רחק וקרב” rafe-ját a régi szabály kötőjelnek olvasná; tanú nem igazolja.
- **D1:** H5462 „Préd 12:14” → „12:4” két tanúval javul, a DT1166/DT1202 viszont névvel nyitottnak mondta. **D2:** H5057 „1Krón 12:28” visszafordítja a KI23.9 „12:27”-ét.
- A `teszt_bdb_zaras.py` 6 tétele az alapon is bukik; az első bukás mögött a lista 217 új sor–kapu bukást hoz (a javított magyar hivatkozás és a javítatlan angol forrás eltérése lehet az ok, soronként nincs ellenőrizve).
- A `zarolista.py` `LANCOK['bdb_igehely']['lepesek']` listájába kell a `('folt', 'folt/tesztek_varthato.patch')` lépés; az eszközt a kapitány javíttatja.

**3. Piros tételek okai:** `pirosak/pirosak_10098.tsv` (25 új sor, egyik sem a lista hibája), `pirosak/minoseg_kulonbseg.tsv`, `zaro/gyors_kapu.md`, `zaro/zarolista_szamhiba.md` (helyesen H4671/2 és H8382/4). Hátra a mi oldalunkon:
- `kieg_m2.tsv` a saját `szotar_hu_javitas.patch` 42 új kulcsához, a `bdb_pr/kieg_m2.tsv` mintájára.
- E9: a tíz `vak/kerdoiv_*.md` 20 sora elé `> ` (sorszámok: `zaro/gyors_kapu.md`).

**4. Zárás:** próbabeírás; a gyűjtőág mai fejéről vett zárólista teljes futása a záró commiton (futtató minta új klón nélkül: `~/.pardes/ki23_5/utod2/eszk/zaro_fut.py`, `proba_lanc.sh`); a 19, az alapon is ugyanígy bukó teszt név szerint a jelentésbe (`~/.pardes/ki23_5/utod2/naplo/z.log`, „az alapon pontosan ugyanez bukik”); `JELENTES.md`; „KÉSZ (241 KI23.5)” az új fejjel. A H6471 8. szakasza névvel nyitott, kiadás utánra.

**Az alap hibái, amelyek a listától függetlenül maradnak:** H3701/15 („v.12:17” átváltatlan), H5782/10 („<Bible:Psa 78:38>” látszik), H4136/9 (fordított rend), H1598/5 (kihagyásjel a szó belsejében).

**Próba:** `python3 proba.py <munkafa>` `KI235_SCRATCH=~/.pardes/ki23_5/utod/j5` mellett a meglévő klónt állítja vissza, újat nem készít; 4 GB alatt megáll. A klón most a régi, 10 098-as lista beírt állapota.

## KI23.7
Érvényes átadó: `claude/f241-ki23-7-szal` ág, `naplok/BEOLVASZTAS/bdb_jel/ATADO.md`.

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
