# F241 KI23.5 + KI23.7 (C szál) — átadó a következő gazdának (2026-12-25, claude-opus-5-6)

**Csere oka:** a gazda kontextusa a 480 ezres megállásnál jár (a kapitány döntése). A korábbi átadó a git-előzményben (`2fb9d64d1`).
- Ág: `claude/f241-ki23-5-szal`, munkafa `~/wt-f241-ki23-5-szal` (VPS). Alap: a gyűjtőág **rögzített** feje `e303e18a7`; további mozgó alapot ne kövess (kapitány). A három lista foltjainak egymásra illesztését (A → B → C) más végzi.
- Brief: `~/.pardes/briefek/SZAL_C_utod_brief.md`, `SZAL_C_brief.md` („A lista szerződése”), `KI23_5_dontesek.md`, `KI23_7_dontesek.md`. A kapitány címe mindig a brief fejlécében.
- Környezet: `PARDES_TANU_BDB=/home/biblialex/tanu_archivum/pardes_tanu/bdb/api`, `KI235_SCRATCH=<saját mappa a repón kívül>`, `KI235_TS=<nap>`, `KI235_ALAP=<a munkafa>` (enélkül a `teszt_ki235.py` f tétele `FileNotFoundError`-ral bukik).
- Éles táblába írás nincs, lapgenerálás nincs, merge nincs. Nehéz futás: `python3 eszkozok/gepsor.py futtat --leiras "…" -- …`. Lemez: 4 GB szabad hely alá ne menj.

## A KI23.5 lezárva (2026-12-26)
**A végleges lista 10 057 csere** (a fejlécsorral 10 058 sor); a H2282/5 és a H0817/6 kivéve, névvel nyitva (`JELENTES.md` 1b.). A próbabeírás a `894f6db08` alapon zöld. A beírt próbaklón (`utod/j5/proba9/klon`) ezt az állapotot tartja, ez a KI23.7 bemenete. Az alábbi szakasz a 10 062-es lista korábbi állapotáé; az `eredet`-lépés a közös beírásban nem fut.

## Hol tartott a KI23.5 (2026-12-25, este; a harmadik gazda)
**A kapitány címe: `local_647ca963-b830-4e8a-84c8-3b6ddc8dfc5c`.** Döntések: `KI23_5_dontesek.md`, az utolsó szakasz a legfrissebb.
- **Kész:** a lista (10 062 csere; ítéletek: `JELENTES.md` 1a.), a tesztfolt, `kieg_m2.tsv`, E9, a H5462 döntéssora (`DT-F241kibdcd`), próbabeírás 0 elutasítottal. Nyitott kérdés nincs.
- **A KI23.5 kész:** a zárólista a `1f97e4046`-on futott, minden bukás besorolva (`JELENTES.md` 6.); a független Opus-ellenőrt a kapitány indítja. **Hátra:** az ellenőr leletei, majd a KI23.7 5–6. pontja a kapitány jelére (`~/wt-f241-ki23-7`). A `teszt_gerinc.patch` (KI23.7) a `tesztek_varthato.patch` után nem illik (`teszt_szotari_gerinc.py:1014`, H1802): a KI23.7 elején rendezendő.
- A valódi beírás után közös teendő: az elszámolás nyilvántartása (57 mellékfájl, 54 tárolt sor), a lapszintű hibaszám újramérése (E56).
- Az `eredet_lepes.py` most nem fut: kiadás utáni tétel a beolvasztó javításával.
- Eszközök (`~/.pardes/ki23_5/gazda3/`): `fut.sh` (próba és tesztek; `proba.py --eredet` a lépéssel), `zaro.sh` (a gyűjtőág zárólista-eszköze változtatás nélkül, saját klónokkal, kb. 7 GB), `folt_szam.py` (a cseresorszámok átírása a tesztfoltban, ha a lista változik), `jelentes.py fut.txt lead.txt`. Környezet: `~/.pardes/ki23_5/utod2/env.sh`.
- A `vak_minta.py` újrafuttatása felülírná a kérdőívek `> ` jeleit. A H6471 8. szakasza névvel nyitott, kiadás utánra.

**Az alap hibái, amelyek a listától függetlenül maradnak:** H3701/15 („v.12:17” átváltatlan), H5782/10 („<Bible:Psa 78:38>” látszik), H4136/9 (fordított rend).

**Próba:** `python3 proba.py <munkafa>` `KI235_SCRATCH=~/.pardes/ki23_5/utod/j5` mellett a meglévő klónt állítja vissza, újat nem készít; 4 GB alatt megáll. A klón most a 10 062-es lista beírt állapota, eredet-lépés nélkül.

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
