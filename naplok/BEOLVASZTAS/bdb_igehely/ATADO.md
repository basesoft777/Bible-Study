# F241 KI23.5 + KI23.7 (C szál) — átadó a következő gazdának (2026-12-24, claude-opus-5-6)

**Állapot:** a KI23.5 listája kész (9772 csere, a próbán 0 elutasított), a KI23.7 előkészítve; független Opus-kör egyikre sem volt. Adattábla nem változott, PR nincs. **Csere oka:** a gazda kontextusa 600 ezer token (a plafon 300 ezer), ezért új munkát nem kezdett.

**bdb_jel/ szabad** (a KI23.7 kódolója végzett, 2026-12-24). Az utód briefje: `~/.pardes/briefek/SZAL_C_utod_brief.md`.

- Ág: `claude/f241-ki23-5-szal`, munkafa `~/wt-f241-ki23-5-szal` (VPS), alap: gyűjtőág af58be493. A gyűjtőágat csak a kapitány kérésére hozd be.
- Brief: `~/.pardes/briefek/SZAL_C_brief.md`; döntések: `KI23_5_dontesek.md`, `KI23_7_dontesek.md` (ugyanott) és `dontesek/uj/f241-ki23-5-szal.md`. Kapitány: local_fb3b42c6-b35f-432f-a1dc-9d645a0f7915 (a brief fejléce az irányadó).
- Környezet: `PARDES_TANU_BDB=/home/biblialex/tanu_archivum/pardes_tanu/bdb/api`, `KI235_SCRATCH=~/.pardes/ki23_5`, `KI235_TS=<nap>`.
- Specifikációk és egyszeri szkriptek: `spec/`. A kódolás Sonnet-alágensé, az olvasás friss Opus-olvasóé.

## Hátra, sorrendben (2026-12-24 este; alágens vagy mérés már nem fut, mindkét mappa az utódé)
1. **A KI23.5 független Opus-köre: a kapitány indítja** (a `proba9` klónt nem szabad törölni vagy írni; `spec/opus_kor.md`; `csere/ki23_5.tsv`, 9772 csere, 8d0ada9f7). Nem vár semmire. A javítást teszt igazolja.
2. **A kapitány jelzése a javított #1513-fejről** (21f957b96 még nem végleges). Utána: a KI23.5 foltjai újraillesztve és tesztelve; a rövidítőjelek beadható listája (`ok` = csoportkód, `indok` = döntés, `k/n`), az `alaki_mintak.tsv` és az `alaki_iteletek.tsv` foltja. Nézd meg, hogy a fej elfogadja-e a JAHVE csoportot és az 50 alatti, teljesen olvasott G0-t (19 angol, 21 magyar).
3. **„[…]” jel** (DT-F241kibdca): a minta kész, mindhárom nyelv átment (arab 49/50, szír 50/50, etióp 6/6, kontroll 16/16; `bdb_jel/vak/kulcs_kieses.tsv`, `valasz_k1.tsv`, `valasz_k2.tsv`). Írandó: a beadható lista (csak jel) és a kapu foltja zárt listával, bukó próbával. Nyitva: H6808 sz2 magyar. Ahol egy „[…]” két kiesett szó mellett áll, a pontokat és a jeleket össze kell számolni, dupla jel ne legyen.
4. **A `nyitott.tsv` három új oszlopa** (tabla, nyelv, cella_hash; hiányzónál `-`).
5. **A KI23.7 a KI23.5 végső állapotán**, egy paranccsal (36 perc, kb. 7 GB):
   `bash naplok/BEOLVASZTAS/bdb_jel/ujrafuttat.sh <próbamásolat> <üres munkamappa a repón kívül>`
   Bemenet: klón, amelyben a KI23.5 be van írva és a kódág benne van, a KI23.7 kivételei még nincsenek (a proba8-ban ez a `96ff448cd` commit). A 9772 soros listán még nem futott; a megállási feltétele nem próbált.
   - A `teszt_gerinc.patch` példája (H3051, Ezsd 7:6) a 9772-es listával valószínűleg elromlik: másik bizonytalan sor kell.
   - A `REGI_OSZLOPOK_SHA256` az adattól függ, újra kell számolni (a foltban a proba8 értéke áll).
   - A H0423 szórendjéhez a `bdb_jel/csere/h0423_mert_szorend_sorok.tsv` sorai a `bdb_igehely/mert_szorend.tsv`-be kellenek; a `csere_ir.py` ezt a táblát újraírja.
6. A végső állapoton: `osszevet_ki235.py` (0 romlott), `lap_nyitott.py`, a négy szám és a minőségőr. Az előzetes mérés nem tiszta (lent).
7. `JELENTES.md` mindkét mappában újraírandó (a mostani az 1. előkészítésé). A `bdb_pr/nyitott_*.tsv` érintett sorai a beíráskor törlendők, különben a `teszt_bdb_egyreteg` „elavult tétel” hibát ad.
8. A KI23.7 és a „[…]” lista Opus-köre, majd KÉSZ a kapitánynak, a végleges listák fájljával és commitjával. A valódi beírás nem ennek a szálnak a dolga.

## A KI23.7 állapota (`proba8`; a kódoló jelentése, független ellenőrzés nem volt)
- Átváltás 232 sor, biztos hiba 29 → 5 (lovas helyek); 4 kivétel + 2 H0423-sor, 0 elutasított; utómérés mindkét módban RENDBEN; visszajátszás egyezik (4 napló), a 17 586 soros jellistában 0 elavult.
- H6307 sz3 angol hamis jele visszavonva (`csere/h6307_visszavonas.md`). **A magyar cellában az „arab […]” ma is áll:** döntendő, hogy az is a hamis jel párja-e.
- Rövidítőjelek, vak minta (`bdb_jel/MERES.md`): G0 19/19 és 21/21, G1 49/50 és 50/50, G2 53/53 és 51/51, G3 50/50 és 50/50, JAHVE 108/108 és 112/112; pótlás nem kell. H5265 sz10 nyitva. Az X11 „szomszéd javítása után már nem X11” száma 85 angol és 103 magyar, nem 106 és 127: az eltérés oka nincs megnézve. I1 (78/73) és J1 (2/2): nincs alaki szabály, félretéve.
- Foltok (`bdb_jel/folt/`): `atvaltas` (a „Sir” mindig Sirák, sosem Siralmak), `olvaso_elrejt` (D97: az olvasó is elrejti a H8415 és a H6340 utalóját; 250 más szócikk bájtra azonos; az utolsó módosítás után a teljes olvasó-tesztcsomag nem futott), `teszt_gerinc`, `cimke`. **Elavult, ne alkalmazd:** `beolvaszt_belso_fejek`, `mero`.
- Régi, a foltoktól független bukások: `teszt_bdb_vers_jelentes` `test_karoli_f85_es_tahot`; az olvasó tesztjeiből `angol_javitott` 1, `olvaso_szerver` 2, `tervor` 1, `tetelmerce` 1. Hogy ezek a gyűjtőágon is buknak-e, vagy a KI23.5 okozza, nincs megnézve.

## Klónok (`~/.pardes/ki23_5/`, a végén törlendők)
`proba9` és `proba8` kell az utódnak; `proba`, `proba7`, `proba_tilto` már törölhető.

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

## Bemenet a KI23.21-hez (szakaszolás): nyitott soraink üres vagy elcsúszott magyar szakasszal (2026-12-24)
A `nyitott.tsv` 132 sorát néztem át a `proba9` állapotán (9772 csere beírva; ott 1208 üres magyar cella). A KI23.7 listáit nem.
- **H1696 sz25** (szórend: מִשְׁפָּטִים וַתְּדַבֵּר): a `bdb_szakasz_hu` sz25 cellája üres, a magyar szövege a sz24 végén áll („Megjegyzés. — …”).
- **H8104 sz6** (15:16 → 2Sam 20:3): a sz6 cellája üres, a magyar szövege a sz5-ben áll („3 vége), עַל személy …”). A csere párja ezért nem volt azonosítható.
- H5676 sz6: a cella szintén üres, de a sor nem emiatt nyitott (vak ítélet: nem biztos).

**Nem szakaszhiba, hanem a mi keresőnk hibája:** 19 „a magyar pár nem található” sorban a magyar szöveg a helyén áll. Az angol cella az összevont שׁ/שׂ jelet (U+FB2A, U+FB2B) használja, a magyar a felbontottat, a `valtozas.py` pedig bájtra hasonlít. A javítókörben javítandó: H0001, H1870, H2490, H2835, H2856, H4188, H4194, H4467, H4605, H5607, H5920, H5973, H6428, H6955, H6957, H7626, H8197, H8415, H8435.
