# F241 KI23.5 + KI23.7 (C szál) — átadó a következő gazdának (2026-12-24, claude-opus-5-6)

**Állapot:** a KI23.5 listája a próbamásolaton kész (9772 csere, 0 elutasított; l. „Az 1. futó rész eredménye”); a KI23.7 kódolója még fut. Adattábla nem változott, PR nincs, független Opus-kör nem volt. **Csere oka:** a gazda kontextusa 600 ezer token (a plafon 300 ezer), ezért új munkát nem kezdett.

- Ág: `claude/f241-ki23-5-szal`, munkafa `~/wt-f241-ki23-5-szal` (VPS), alap: gyűjtőág af58be493. A gyűjtőágat csak a kapitány kérésére hozd be.
- Brief: `~/.pardes/briefek/SZAL_C_brief.md`; döntések: `KI23_5_dontesek.md`, `KI23_7_dontesek.md` (ugyanott) és `dontesek/uj/f241-ki23-5-szal.md`. Kapitány: local_276ec4b4-5641-4c95-ae98-12babdfc07db.
- Környezet: `PARDES_TANU_BDB=/home/biblialex/tanu_archivum/pardes_tanu/bdb/api`, `KI235_SCRATCH=~/.pardes/ki23_5`, `KI235_TS=<nap>`.
- Specifikációk és egyszeri szkriptek: `spec/`. A kódolás Sonnet-alágensé, az olvasás friss Opus-olvasóé.

## Mi fut az átadáskor (a jelentésük e fájl végére kerül)
1. **Tiltólista és kapufolt** (`spec/spec_tilto.md`, próba: `~/.pardes/ki23_5/proba9`): a 38 tiltósor és a H3051/16 a fő listába, a magyar mért tanú csak elfogadott angol párral, a foltok a `claude/f241-ki23-18-bdb-kod` (#1513) tetejére.
2. **KI23.7 új kör** (próba: `proba8`): Sirák–Siralmak a felismerőben, az átcsúszott utaló elrejtése az olvasóban (D97), a gerinc-teszt elavult esete, H0423 szórendje, H6307 sz3 hamis jelének visszavonása, a jellista a kivételek UTÁN, a rövidítőjelek beadható listája, új vak lap (`~/.pardes/ki23_5/vak7/lap6.md`).
3. **A négy szám** a KI23.5 előző listáján: `~/.pardes/ki23_5/negy_szam1.log` (kb. 1 óra; csak tájékoztató, a végső listán újra kell).

## Hátra, sorrendben
1. A két kódoló eredményének ellenőrzése, commit. `proba7`, `proba8`, `proba9`, `proba`, `proba_tilto`: eldobható klónok, a végén törlendők (a mieink).
2. A `lap6.md` (és ha van, `lap7.md`) friss, vak Opus-olvasóval; utána az `alaki_mintak.tsv` foltja (G0–G3 és a Jahve-csoport, nyelvenként ≥50 sor, ≥98%).
3. **„[…]” jel** (a szerkesztő: „Igen, minta után”): a minta KÉSZ, mindhárom nyelv átment: arab 49/50, szír 50/50, etióp 6/6 (mind olvasva), kontroll 16/16 (`bdb_jel/vak/kulcs_kieses.tsv`, `valasz_k1.tsv`, `valasz_k2.tsv`). Nyitva: H6808 sz2 magyar, a „vö. is )” hely (K1002). Írandó: a beadható csere-lista (csak jel, a szó nem), és a kapu foltja az egytanús jelre, zárt listával és bukó próbával, a KI23.18 kódja fölé. Az olvasók jelzése: ahol egyetlen „[…]” áll két kiesett szó mellett (H1992, H7114-féle helyek, gyökbetűk zárójelben), a pontot és a jelet össze kell számolni; ne legyen dupla jel.
4. A KI23.7 egy paranccsal (`ujrafuttat`) a KI23.5 VÉGSŐ próbamásolatán. Sorrend: KI23.5 → kivételek és H0423 → átváltás → jelek → „[…]”. 0 elavult, 0 elutasított, utómérés archívummal és nélküle.
5. `osszevet_ki235.py` a végső állapoton (mérce: 0 romlott), `lap_nyitott.py` újra, a négy szám a végső állapoton.
6. `JELENTES.md` (mindkét mappában) újraírása: a mostani az 1. előkészítésé, a számai elavultak. A `bdb_pr/nyitott_*.tsv` érintett sorai a beíráskor törlendők, különben a `teszt_bdb_egyreteg` „elavult tétel” hibát ad.
7. Független Opus-kör (`fuggetlen-ellenor`, model: opus) az egész listára, egyszer; a javítást teszt igazolja. Külön kérdései: a `_HU` pár kapuja; a zárt lista lenyomata; a magyar könyvöröklés; a 22 sor, ahol a vak lap fa-sorrendű verset mutatott; a kézi KEZI-sorok.
8. KÉSZ a kapitánynak. A valódi beírás nem ennek a szálnak a dolga.

## Eredmények, amelyekre építeni lehet
- **Vak olvasás:** 320 szórend (309 igazolt, 11 nyitva; kontroll 30/30); 101 régi alak (89 sor + 12 kontroll: 83 igazolt, 6 nyitva; kontroll 12/12); rövidítőjel 414 tétel (G1–G3 299/300, G0 62/74, kontroll 40/40), a szűkítés után 40/40.
- **Két tanús igehely:** a Sefaria KIÍRT száma a tanú, nem a link célja (H3947). A mait író sorok név szerint nyitva.
- **Verssorrend:** a Macula-táblák 781 versben mondattani sorrendben állnak; a `kozos.macula()` már szósorszám szerint rendez. A `kotes.py` ezzel nem futott újra (egy új jelölt: H1961/17).
- **Magyar könyvöröklés:** a könyvnévcsere után a puszta számok rossz könyvet örökölnének; a `valtozas.py` és a `csere_ir.py` állító ellenőrzése védi.
- **A 98 régi `teljes` magyar sor** maradhat: a közös összefűző mind a 98-nál a szakaszos fordítást adja.
- **Javítósorok:** H1330, H1612, H2389 helyén a cserénk a jó (Sefaria + vers), a régi javítósor téves volt.
- **A hét ellentmondó szórend:** H1144 írható, H6666 nyitva; a másik öt mai alakja már más.

## Csapdák
- `KI235_SCRATCH/vak` alatt ne álljon `valasz_*.tsv`: a `vak_minta.py ertekel` különben csak azokat olvassa, és kiüríti az `itelet_vak.tsv`-t. A `huz` parancsok felülírják a kulcsot.
- H6213/15 (Jób 32:23) nyitva marad: a „Ginsb; 32:22 van d. H.” szembeállítás miatt.
- A Sirák „Sir” rövidítése a táblákban a Siralmak neve is.
- Lapgenerálás nincs; az olvasó-szerver tesztje csak a `python eszkozok/teszt_futtat.py --gyors` úton.

## A négy szám a KI23.5 előző listáján (9694 csere, `proba/klon`; `negy_szam_elozetes.log`)
| Szám | Jó / mérhető | Nem mérhető |
|---|---|---|
| angol | 5700/5712 | 3982 |
| magyar | 5694/5707 | 3987 |
| cikk | 878/880 | 8814 |
| olvasó | 8322/8493 | 1201 |

NEM tiszta, és a minőségőr is SÉRÜL (4 mérce, kilépési kód 1); a soronkénti elemzés NEM történt meg. Amit a kiírás mutat:
- Az olvasó bukásainak többsége „a hely környezete látszik, a hely nem mérhető be”; ez mérési korlát lehet, nem igazoltam.
- „A régi hivatkozás még áll” (H0410, H0730, H0842, H2940, H3985, H4910, H5057): a héber számozásra váltó sorok; valószínűleg a Károli-alak marad látható, de egyenként nézendő.
- A cikk két bukása valódi jelölt: H2398 (Préd 5:5) és H6086 (1Kir 5:24), jelöletlen héber vagy rossz Károli-szám; a KI23.7 átváltása után újramérendő.
- A minőségőr M5-féle „a Biblia nem igazolja az új szórendet” listája a szótári, nem idézett szósorokra is szól; a KI23.9-nél ismert piros volt, de itt nincs összevetve az alappal.
A mérés a gépen kb. 45 perc; a végső listán, a KI23.7 után újra kell.

## Új kérés a kapitánytól (local_ca2628c4, 2026-12-24; a szerkesztő: „Igen, készüljön el a négy táblázat”)
A négy kísérőtábla szkriptje nála készül (`claude/f241-szotar-kiserotablak`); a cserék tartalma nem változik. Az utód teendője, mert az átadáskor a két mappában még kódoló dolgozott:
1. `nyitott.tsv`: három új oszlop a `valtozas.py`-ból: `tabla`, `nyelv`, `cella_hash`. Amelyik cellát a gép nem találja, ott `-`; kézzel ne keresd.
2. A KI23.7 jellistája beolvasztó-alakban: `ok` = a csoportkód (G0–G3, I1, J1), az `indok` megnevezi a döntést (DT-F241kibdcc, KI23_7 4. pont), az `elofordulas` `k/n` alakú. (Nézd meg, hogy az alaki kapu ezt az `ok`-ot elfogadja-e.)
3. A KÉSZ-ben a végleges listák fájlja és commitja: a közös beírásba pontosan ez a változat kerül.

## A rövidítőjelek: a kapitány kérése a KI23.18 ellenőrzése után (local_ca2628c4, 2026-12-24)
A kódág (#1513) 1fe0d343b fejét a független ellenőr 9 eltéréssel visszaadta. **A beadható jellistát és az `alaki_mintak.tsv` foltját csak a kapitány jelzése után, a JAVÍTOTT fejre építsd.** A KI23.5 listáját nem érinti, de a kapufolt (`spec/spec_tilto.md` 3.) ugyanerre az ágra készül: a javított fejen újra illesztendő és tesztelendő.
1. G0: soronkénti vak ítélet az új `eszkozok/beolvaszto/alaki_iteletek.tsv`-ben (tabla, kulcs, mezo, elofordulas, regi, uj, itelet, naplo); a csoportminta nem elég.
2. A Jahve-tanús sorok önálló csoportja `JAHVE`, nyelvenként saját mintával; a G1–G3 korábbi mintája rájuk nem érvényes.
3. A tanúmezőben `DT-F131z` helyett DT445.
4. Az X11 hely (két elcsúszott jel) akkor sem írható, ha a szomszédos jel javítása után már nem X11: 106 angol, 127 magyar.
5. Címszó-tanú csak a lemma vagy a szócikk fő címsora; a `bekezdes` és `alcimszo` fej-sor nem. 19 angol és 20 magyar hely emiatt nyitott.
6. A mintanapló minden aránya mellett a csoport és a nyelv; egy bukó mintasor a csoportot megállítja.

**A 6–7. vak lap kész** (193 új tétel + 20 kontroll, `bdb_jel/vak/kulcs_jel4.tsv`, `valasz_j6.tsv`, `valasz_j7.tsv`): Jahve-csoport G1J 34/34 angol, 41/41 magyar, G2J 45/45 és 43/43; G1 16/17 és 11/11; G3 1/1 és 1/1; kontroll 20/20. Az egy eltérés H5265 (׳נ, X11-minta), nyitva. A szűkítések (4., 5.) után újra kell számolni, csoportonként és nyelvenként megvan-e az 50.

## Az 1. futó rész eredménye: tiltólista, magyar pár, H3051 (KÉSZ)
A számok a kódoló alágenséi (Sonnet 5.6), a gazda csak a naplót és a sorszámot nézte meg; független ellenőrzés nem volt.
- **`csere/ki23_5.tsv`: 9772 csere** (9694 + 72 tiltólistás + 6 a H3051/16-ból), 0 elutasított; utómérés RENDBEN archívummal és nélküle; 124 beolvasztó-teszt zöld; magyar könyvöröklés 0; nem illő javítósor 2 (az alapé). Az összevetésben nincs új romlás-jelölt.
- **Tiltólista:** mind a 38 jelölt lekerült (37 tiltósor), két tanúval, soronként ellenőrizve (`csere/tilto_kerdes.tsv`, `dontes`). H4148 sz4 (Ez 1:2 → Péld 1:2): a Sefaria a ponton csak „1:2”-t ír, a könyvet a bekezdés eleje („in Proverbs”) adja; az Opus-kör nézze meg. H6213/15 nyitva.
- **Kimaradt 5 jelölt:** H6213/15, és a H1931 sz13, H4758 sz5 a kísérőjével (nincs Sefaria-idézet).
- **Kapufolt:** `folt/beolvaszt_egyenkent.patch` (a magyar pár a `par=<angol kulcs>#<k/n>#<hash>` jelből, a kapu maga méri; teszt: `test_y3f_magyar_par_kapu`). **Az 1fe0d343b fejre épült: a javított #1513-fejen újra illesztendő és tesztelendő.**
- **Újragenerálás:** az alapklón kell (`~/.pardes/ki23_5/proba9/alap`, vagy `KI235_ALAP`). Sorrend: `csere_ir` → `folt_ir` → `tilto_folt` → `proba --megall-hu` → `szotar_folt` → `proba`. A `proba9`-et ezért ne töröld.
- Visszavonásnál az angol és a magyar pár együtt vonandó vissza, különben az utómérés bukik.

## A független Opus-kör: NEM történt meg (2026-12-24)
A kapitány kérésére elindítva, de az ellenőr a kontextus-kapu jelzésére (651 ezer token, az indító session átirata) a felderítés után megállt; egyetlen pontot sem vizsgált. A feladatszöveg kész: `spec/opus_kor.md`; friss sessionből, elölről indítandó. A `JELENTES.md` és a négy szám ezen a listán (9772) is elavult.
