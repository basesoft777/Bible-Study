# F273 — a három próbalap kézi prózájának súlyos (S1) hibahelyei a forrásrétegben (241 Z20, 3. kör): jelentés

**A szerkesztő szava:** „párhuzamosan” / „Igen, maradjon kizárva” — a mért eredmény: a Z19 23 prózai S1-helyéből a friss lapon **23 javítva, 0 maradt** (16 helyen az azonosító kifejezés eltűnt a lapról, 7 helyen a kifejezés a javított mondat része maradt, de a hibás állítás nincs a lapon); a munka a generátor-gazdával párhuzamosan, csak a forrás- és az adatrétegben folyt, a lapgen kódjához nem nyúlt. A Mt 7:16 kizárva maradt, a helyesbített indokkal a lapon. A három lap generálása hibaüzenet nélkül fut; a hibafajta-kapuk találatszáma a javítókör után **29/103/41** (TEREMT/HAMART/ISTENTISZT; az alap 29/109/41, az 1. kör 29/104/41), egy kapunál sem nőtt. A független ellenőr 6 eltérése a javítókörben (4. szakasz, DT-F273c) javult.

*Session: claude-opus-5-5 (a brief modellje opus, egyezik; a próza mindhárom forrása claude-opus-5-5-tel készült). Ág: `claude/proza-s1-bee183`, alap b3220321. Az előző session a lépéshatáron adta át (`naplok/F273_atado.md`); ez a jelentés a 4–5. lépést írja le.*

## 1. A menet

### 1.1 A beírás (4. lépés)

A jóváhagyott szöveg egyetlen forrása a mintafájl (`~/.pardes/proza_s1_mintak.md`, M1–M13; az integrátor jóváhagyása: DT-F273a, a szerkesztőé: DT-F273b). A lapra kerülő szövegtől sehol nem tértem el (a nem lapra kerülő részben egy eltérés volt: az M13 „régi indok” idézete a teljes régi mezőt hozta, a mintánál egy mondattal hosszabban; a javítókörben a mintához igazítva, l. 4. szakasz); az integrátor két kiegészítése:

- **M8, „három” vagy „négy”:** marad a **három**. A 11-12-i mérés szóköre (`naplok/F123_teljesseg_HAMART-001.tsv`: strong=…+H0056+…+H0423+…+H6975+H7451+…, n=1392) a kócot (H6975) tartalmazza, a bogáncsot (H1863) nem; a kóc tehát a tövis–bogáncs szópár keresőszavaként áll benne, és a lap 1.2 pontja a kócot a dardarral együtt „A motívum szavai” között sorolja. A három nem lánc-szó: a ra‘ (H7451), az ával (H0056) és az álá (H0423).
- **M13:** a záró mondat cserélve („A láncra való visszautalás nélkül a vers nem tartozik a motívumba.”); a „ezek nem a lánc szavai” fordulat kimaradt.

Rétegenként:

| Hely (hibafajta) | Út | Mi változott |
|---|---|---|
| M1 (HF03, HF10), TEREMT 6 újszövetségi sor | B76 | 2 meglévő sor („nem a tehómé” → „nem az abüsszoszé”, `dontes_ref` DT-F273a, proveniencia-toldás), 4 új sor (bcfd3770dec0, b916ea0cb8dc, 3c098e61bebb, eb65eec728b6) |
| M2 (HF21), HAMART Jel 19:2 | `elofordulasok.tsv` `kapcsolodas` | a Jel 11:18 a rokon διαφθείρω-val; proveniencia-toldás |
| M3 (HF08), HAMART 2 kapcsolat | `kapcsolatok.tsv` `funkcio` (61., 87. sor) | a „mezei vad” kimaradt; az `indoklas` végén proveniencia-toldás |
| M4 (HF09a), Jób 16:18 / 31:38 | B76, új sor 42e46855a1c5 | a 11. szakasz mondatát követő olvasói alak |
| M5 (HF09b), a tövis-kép | B76, új sor 099514cdd0aa | a „kizárólag a Zsid 6:8” helyett a Hós 10:8 és a Zsid 6:8 |
| M6 (HF04), 4 blokksor | B76, új sorok (bea46dd5b2e3, 597559f31e6d, 60b97f63703d, 23230d3e60d2) | a „nem a negatív kritérium lexémája” helyett a szó helye a motívumban |
| M7 (HF23), HAMART H0127 | `motivumok/HAMART-001.md` | a 12 vers és az áttekintő tábla eltérő számolása kimondva |
| M8 (HF06), HAMART Módszertan, 3 hely | `motivumok/HAMART-001.md` + proveniencia-sor | 1 392 / 1 073 vers, a három nem lánc-szó, hat tematikus hely; a proveniencia a 11-12-i mérésre áll át |
| M9 (HF24), ISTENTISZT görög szavak | `motivumok/ISTENTISZT-001.md` | a pontszám helyett a pont neve |
| M10 (HF25), ISTENTISZT Kolofon | `kiadasok.tsv` `valtozas` | a 2026-11-04-i versszám elé „az akkori mérés szerint” |
| M11 (HF22), TEREMT Kivonat | `motivumok/TEREMT-001.md` | 94 a közös csoportban, kettő külön |
| M12 (HF20), Jób 1:21, Zsolt 90:3, Zsolt 104:2 | `jeloltek.tsv` `indoklas` (383., 387., 388. sor) | a döntésnapló helyesbítése: új indok, „ \| helyesbítve (2026.12.07); a régi indok: „…””, a döntés-azonosító a `dontes_ref`-ben (a toldás alakja: 4. szakasz) |
| M13 (DT-F273b), Mt 7:16 | `jeloltek.tsv` `indoklas` (783. sor) | ugyanígy; a döntés (elutasítva) és a `dontes_ref` marad |

Mindhárom forrás elejére egy `【NAPLO: F273 …】` sor került (a teljes forrás elolvasása után). Az adatírás egy szkripttel futott (`split('\t')`, írás előtt sorösszevetés: csak a várt sorok változhattak; 5 fájl, 10 módosított és 10 új sor); minden új B76-hash egy élő döntésnapló-indoklásra mutat (a szkript ellenőrizte, a generálás betöltő kapuja sem állt meg).

*Proveniencia: scope=a 13 minta helyei | forras=~/.pardes/proza_s1_mintak.md (jóváhagyva: DT-F273a, DT-F273b) + adat/jeloltek.tsv, adat/olvasoi_indoklasok.tsv, adat/elofordulasok.tsv, adat/kapcsolatok.tsv, adat/kiadasok.tsv (split('\t')) | ts=2026-12-07 · a kóc a szókörben: scope=naplok/F123_teljesseg_HAMART-001.tsv (proveniencia-oszlop) | forras=split('\t') | n=3 háló (strong 1392, karoli 412, szotar 1073; ts=2026-11-12T18:20Z) | ts=2026-12-07 · a hat tematikus hely: scope=adat/elofordulasok.tsv (HAMART-001, gerinc_elem=tematikus:…) | forras=split('\t') | n=6 | ts=2026-12-07 · a ténymérések: scope=Jel 11:18, Jel 19:2 (G1311, G5351 + G1093); Mt 7:16, Zsid 6:8 (G0173 + G5146); a HAMART genezisi helyei (H0127, n=13); Jób 1:21, Zsolt 90:3, 104:2 (a lánc szavai: 0) | forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv (~/.pardes/proza_s1_tenyek.py) | ts=2026-12-07 · a LXX Hós 10:8: scope=Hós 10:8 | forras=konkordancia/LXX_OS/hosea.tsv (ἄκανθα, τρίβολος) | ts=2026-12-07*

### 1.2 Újragenerálás és mérés

Gyors próba a gép sorában (`eszkozok/gepsor.py futtat --kizarolagos`, `lapgen_gyors_proba.py --kimenet ~/.pardes/proza_s1_uj`, 125,6 mp). A kilépési kód 1; a három „BUKÁS” sor (az alapnapló is mindhárom lapra írja) a hibafajta-kapuk találata, nem generálási hiba; hibaüzenet, „be nem sorolható indoklás” vagy árva B76-sor nincs.

**A 23 hely a friss lapon** (`~/.pardes/proza_s1_meres.py ~/.pardes/proza_s1_uj`; az alapon mind megvolt):

| Hibafajta | Hely | Alap | Friss | A lapon |
|---|---|---|---|---|
| HF03+HF10 | TEREMT 6 újszövetségi sor | 6/6 | 0/6 | mind a hat „nem az abüsszoszé”; „nem a tehómé” csak ószövetségi soron áll |
| HF21 | Jel 19:2 | 1 | 0 | a Jel 11:18 a διαφθείρω-val |
| HF23 | H0127 | 1 | 0 | |
| HF09 ×2 | Jób 31:38; a tövis-kép | 2 | 0 | a 6. szakasz két sora és a (h) lábjegyzet az olvasói alakkal: a B76 a lábjegyzetre is hat |
| HF08 ×2 | két kapcsolat | 2 | 0 | |
| HF06 ×3 | Módszertan | 3 | 0 | |
| HF24 | ISTENTISZT | 1 | 0 | a „Megfelelők a másik nyelven” pont a héber szónál a 4.6., benne a 49 szó |
| HF22 | TEREMT Kivonat | 1 | 1 | a „96 más versben” marad, a mondat kimondja a 94 + 2 bontást |
| HF20 | „a mező füve” csoport | 1 | 1 | a csoport 6 → 3 vers (Zsolt 104:14, 104:15, Róm 14:2); a Jób 1:21, Zsolt 90:3 és 104:2 a „csak tematikus párhuzam, lexikai kapcsolat nélkül” csoportban, a 6. szakaszban az új indokkal |
| HF04 ×4 | kóc, ra‘, álá, ával | 4 | 4 | a szó glosszája marad, az indok az új; a „negatív kritérium lexémalistáján” fordulat ezen a négy soron nincs |
| HF25 | Kolofon | 1 | 1 | a régi versszám „az akkori mérés szerint” jelzéssel |

Tehát **16 hely** kifejezése eltűnt, **7 helyen** a kifejezés a javított mondatban áll; a hibás állítás mind a 23 helyen eltűnt. A Mt 7:16 új indoka a lapon (3. szakasz, a „tövis|G5146” sor): „a versben a tövis és a bogáncs görög szava együtt áll (…), de a vers nem utal vissza a láncra …”.

**Kapuk:** TEREMT 29 → 29, HAMART 109 → 104, ISTENTISZT 41 → 41. A tartalmi összevetés (lap × fajta × kulcs × részlet) szerint a különbség csak sorszám-eltolódás és öt eltűnt STRONG_SZO-találat (a H7451/H7043 kétszer-kétszer az álá- és az ávalsorban, a G5146 a Mt 7:16 régi indokában); új találat nincs.

*Proveniencia: scope=TEREMT-001, HAMART-001, ISTENTISZT-001 _TUDOMANYOS | forras=eszkozok/lapgen_gyors_proba.py (a worktree, a javítás utáni állapot) → ~/.pardes/proza_s1_uj, ~/.pardes/proza_s1_uj_talalat.tsv (174 sor; alap: ~/.pardes/proza_s1_alap_talalat.tsv, 179 sor) | ts=2026-12-07 · a 23 hely: scope=~/.pardes/proza_s1_uj/lexikon | forras=~/.pardes/proza_s1_meres.py | ts=2026-12-07*

## 2. A generátoros ok (D3; a gazdának, nem itt javul)

A HAMART-001 lapján háromféle szólista áll, és nem ugyanazt mondják. (1) A 4. szakasz áttekintő táblája („A motívumot 10 héber szó … hordozza”) a `szamitas/szocikkek.motivum_szavai()` kimenete (megjelenítés: `megjelenites/md/szocikkek.py`, `_attekintes`): az `adat/elofordulasok.tsv` minden sorának `strong` mezőjéből épül, a tematikus helyek (`gerinc_elem` = `tematikus:…`) Strong-számaival együtt, így a ra‘ (1Móz 6:5), az álá (Ézs 24:5-6, Jer 23:10) és az ával (Hós 4:1-3, Jer 12:4, Jer 23:10) a motívum szavai közé kerül. (2) Az 1.2 pont „A motívum szavai” felsorolása a `szamitas/dontesi_ut.py` lánc-szólistája (a hordozó elemek Strong-részei, a tematikus helyek nélkül; megjelenítés: `megjelenites/md/dontesi_ut.py`, `_forrasok`, `d12.szavak`): a kócot és a dardart hozza, a ra‘-t, az álát és az ávalt nem. (3) A negatív kritérium (`adat/motivumok.tsv`) hat héber és három görög szót mond, a szópárokat külön. Az M6 a próza felől oldja az ellentmondást (a blokksor már azt mondja, hogyan áll a szó a motívumban); a gyökér az (1): a tematikus sor Strong-száma nem lánc-szó, a tábla mégis annak számolja. Az integrátor adja tovább a gazdának.

*Proveniencia: scope=eszkozok/lapgen/TERKEP.md (szamitas/szocikkek, md/szocikkek, md/dontesi_ut) + célzott olvasás (szamitas/szocikkek.py motivum_szavai, megjelenites/md/dontesi_ut.py _forrasok, szamitas/dontesi_ut.py) | forras=a lapgen kódja, újratérképezés nélkül | ts=2026-12-07*

## 3. Nem javított leletek (egy sorral, az integrátornak)

- **A ra‘ verseinek száma:** a HAMART Módszertan „Két szó, amely kikerült” bekezdése 573 ra‘-verset mond, a lap ra‘-blokkja 571-et (S2, a próza más bekezdése; nem a 23 közül).
- **Angol alak:** az `adat/nyilt_angol.tsv` a Jób 16:18/31:38 régi indokának angol alakját hordozza (f84f1082f6543409); a javítókörben a döntésnapló indoka is helyesbült (4. szakasz), az angol alak tehát a régi szöveghez tartozik, és a nyílt mag következő építésénél frissítendő.
- **`adat/kiadasok.tsv` 3. sor (ISTENTISZT-001), `forras`:** a „· a valtozas helyesbítve (F273, DT-F273a; …)” toldás nyers mezőnévvel áll; a lap befagyasztott (DT-F273i), a 2. kiadás előtt a DT-F273h (1) szerint kiveendő.
- **Nyílt mag, a helyesbítő toldás — megszűnt (DT-F273h, 5. szakasz):** a toldás kikerült a `jeloltek.indoklas` mezőből, a lenti jelenség már nem áll fenn. Az eredeti tétel: a `nyilt_mag/kizarasok.tsv` a `jeloltek.indoklas` mezőből épül; a helyesbített sorok „ | helyesbítve (2026.12.07); a régi indok: „…”” toldása (a javítókör után 17 sor: Jób 1:21, Zsolt 90:3, 104:2, Mt 7:16, a tövis-kép 11 sora, Jób 16:18, 31:38) a `korabbi_minosites` oszlopba esik. A `nyilt_mag/` generált fájljait ez a PR nem commitolja (G07, a main Actioné).
- **Nyílt mag, a Mt 7:16 angolja (a nyílt mag következő építésére):** a helyesbített indok után a Mt 7:16 angol alakja elvész („gépi fordítás (claude-sonnet-5-5)” → „nincs fordítás”); a fordítás a következő építésnél pótolandó.
- **F232 olvasó-tesztek (DT-F273g):** a `push_elott.py` F232-lépése a VPS-en megáll (nincs Flask, nincs `~/pardes/eszkozok/olvaso_szerver/.venv`): helyi környezeti hiány, nem a PR hibája; a pusholt fejen a CI F232-je dönt.
- **A qalal 71 verse:** a HAMART Módszertan „Két szó, amely kikerült” bekezdése és a lap 71 verses qalal-blokkja (H7043) mellett a „Hogyan készült a lista” bekezdés az M8 után a 11-12-i szókört adja, amelyben a qalal nincs (a régi „két olyan szóét is” még fedte); a 71 vers (és a ra‘ 573 verse) a 11-02-i strong-háló N-F63e-függő listájából való (`naplok/F123_adat_HAMART-001.md` 187. sor, `naplok/F123_adat_HAMART-001_nf63e_fuggo.tsv`; a blokktáblában `halo=nf63e`). A lap nem mondja meg, melyik keresés hozta e verseket (S2-szerű, a próza más bekezdése; nem a 23 közül).
- **Az okcsoport címkéje a Mt 7:16-nál:** a helyesbített sor a generált „Más szó áll a versben, nem a motívum lexémája:” címke alatt áll, holott az új indok szerint a tövis és a bogáncs görög szava a versben áll; a címke a blokk kulcsából jön (generátoros; a minta ezt előre jelezte, az integrátor elfogadta).
- **Az 577 és a 42:** a HAMART Módszertan „Hogyan készült a lista” bekezdése mostantól a 11-12-i szókeresés számát (1 392) adja, a mondat második fele (577 vers általános használatban, 42 együttállás-találat) a 11-05-i blokkmérésből való; a 11-12-i szókörrel nem mértem újra (nem a 23 közül).

## 4. Javítókör (az 1. ellenőrzés 6 tétele; DT-F273c)

*Session: claude-opus-5-5 (a kért modell opus, egyezik); a harmadik session, az átadó (`naplok/F273_atado.md`, „Hátra: a javítókör”) után. Az integrátor (local_98e56ad9) döntései: DT-F273c.*

| Tétel | Döntés | Mi változott |
|---|---|---|
| 1. M6 ra‘ | az átadó új mintája, változatlan szöveggel | B76 bea46dd5b2e3: „… a motívumban csak tematikus helyeken (1Móz 6:5, Jer 12:4, Jer 23:10) vagy a lánc egy másik szava mellett (1Móz 8:21, Jer 6:7) áll.” A lekérdezés igazolja: a H7451 a motívum helyei közül pontosan ezen az öt helyen áll. |
| 2. Mt 7:16, „tövis\|G0173” | új B76-sor, feltétellel | A feltétel teljesül: a G0173 és a G5146 csak a Mt 7:16-ban és a Zsid 6:8-ban áll együtt, a blokk többi 8 versében (Ján 19:2, Luk 6:44, 8:7, 8:14, Mk 4:7, 4:18, Mt 13:22, 27:29) a G5146 nem áll; más vers nem kell a szövegbe. Új B76-sor: d5fe09a76845 (a blokksor lebontott, lapra kerülő része). A lapon a Mt 7:16 két sora már nem mond ellent egymásnak, és a Strong-szám eltűnt a sorból. |
| 3. Nyílt mag | (a) | A döntésnapló M4 (Jób 16:18, 31:38; 400–401. sor) és M5 (a tövis-kép közös indoka, 389–399. sor, 11 vers) indoka az M12 mintájára helyesbült: új indok (a jóváhagyott M4, ill. M5 szövege) + „ \| helyesbítve (2026.12.07); a régi indok: „…””, a `dontes_ref`-ben DT-F273c. A két B76-sor kulcsa újraszámolva (099514cdd0aa → 4c5fe9b95b9c, 42e46855a1c5 → 31e7b17f8c51), a szövegük változatlan. A két nyílt mag-jelenség a 3. szakaszban külön tétel. Az M6 négy blokksorának naplóindoka nem tényszerűen hamis (belső szót hordoz), ezért a D13 (b) szerint marad. |
| 4. A qalal | döntés nélkül | a 3. szakaszba egy sorral. |
| 5. M13 idézet | döntés nélkül, a mintához igazítva | a 783. sor „régi indok” idézete a mintafájl alakjára rövidült („… a versekben nem áll.”); a lapra kerülő rész nem változott. Az 1.1 mondata pontosítva. |
| 6. Code-review | döntés nélkül | a szakasz kitöltve. |

**A toldás alakja (technikai döntés, DT920):** az `ellenoriz.py` 29. szabálya (a jelölt indoklása belső jel nélkül; a teljes mezőt nézi, a „ | ” utáni részt is) a jóváhagyott „helyesbítve: F273 (DT-F273a, 2026-12-07; manual)” alakra 17 sorban SÉRTÉS-t adott. A toldás ezért a repó meglévő alakját követi („ | korábban (…, dátum): …”): „ | helyesbítve (2026.12.07); a régi indok: „…””, a döntés-azonosító (DT-F273a, DT-F273b, DT-F273c) a sor `dontes_ref` mezőjébe került (a meglévő DT683 mellé, „ · ”-tal). A lapra kerülő rész és a régi szöveg betűre változatlan, a B76-kulcsok nem változtak; a 29. szabály ezután RENDBEN.

Az adatírás egy szkripttel futott (`split('\t')`, írás előtt sorösszevetés: a `jeloltek.tsv`-ben csak a 14 várt sor `indoklas` mezője, az `olvasoi_indoklasok.tsv`-ben 3 sor változhatott, 1 új; az oszlopszám változatlan; minden HAMART-001 B76-kulcs élő naplóindoklásra mutat; a két szöveges B76-sor átmegy a szókincs-kapun).

**Újragenerálás és mérés** (gyors próba a gép sorában, `~/.pardes/proza_s1_uj2`, 122,6 mp; mindhárom lap „generálás: … (kilépés 0)”, a „BUKÁS” sorok kapu-találatok): a 23 hely mérése változatlan, **23 javítva, 0 maradt** (16 kifejezés eltűnt, 7 a javított mondatban). Kapuk: **29/103/41** (az előző kör 29/104/41, az alap 29/109/41); a tartalmi összevetés szerint egyetlen különbség: eltűnt a „G0173 szót fordítja” STRONG_SZO-találat; új találat 0. A HAMART-lap tartalmi különbsége az előző körhöz képest pontosan két sor (680.: a ra‘; 805.: a Mt 7:16 G0173-sora); a 6. szakasz (Jób 16:18, 31:38, a tövis-kép) betűre ugyanaz, tehát az újrakulcsolt B76-sorok hatnak. A TEREMT és az ISTENTISZT lapján csak a `ts=b:` hash változott.

*Proveniencia: scope=H7451 × adat/elofordulasok.tsv (HAMART-001) | forras=TAHOT_kivonat.tsv (eszkozok/lekerdez.py scan H7451, n=621) | ts=2026-12-07T12:01Z · scope=G0173+G5146 | forras=TAGNT_kivonat.tsv (lekerdez.py kollokacio, n=2; scan G5146, n=2) | ts=2026-12-07T12:01Z · a blokk 9 verse: scope=naplok/F123_teljesseg_HAMART-001_blokkok.tsv (blokk=tövis\|G0173) | forras=grep | n=9 | ts=2026-12-07 · a lap: scope=TEREMT-001, HAMART-001, ISTENTISZT-001 _TUDOMANYOS | forras=eszkozok/lapgen_gyors_proba.py → ~/.pardes/proza_s1_uj2, ~/.pardes/proza_s1_uj2_talalat.tsv (173 sor) | ts=2026-12-07 · a 23 hely: forras=~/.pardes/proza_s1_meres.py ~/.pardes/proza_s1_uj2 | ts=2026-12-07*

**A push előtti bukások (DT-F273d–g) és a main (F274) után.** A DT-F273f szerint a 4 javított tétel kikerült az `eszkozok/lapgen/alakosztaly.py` ismert-listájából (a `teszt_kapuk.CsupaszStrong` 4/4 zöld). Két lapgen-bukás marad, a HAMART-001 tesztbe rögzített számain (`teszt_dontes` gk21: egyen_okok 26 → 27, az M12 miatt; `teszt_kapcsolatok`: megjegyzések 1 → 2, az M3 toldása miatt): a kérdés az integrátornál (F241-K15, `naplok/F273_atado.md`). A main befésülése (7028b411, benne az F274: fe8f6e03) után újragenerálva (`~/.pardes/proza_s1_uj3`, 121,0 mp, mindhárom lap kilépés 0): **23 javítva, 0 maradt**, kapuk **29/103/41**, a találatok tartalmilag azonosak az előző mérésével; a lapon az előző méréshez képest csak az F274 B38-sorai (HAMART 4.8: ácav, chámasz; ISTENTISZT: kárá) és egy kolofon-dátumsor változott.

*Proveniencia: scope=TEREMT-001, HAMART-001, ISTENTISZT-001 _TUDOMANYOS | forras=eszkozok/lapgen_gyors_proba.py (fej 7028b411) → ~/.pardes/proza_s1_uj3, ~/.pardes/proza_s1_uj3_talalat.tsv; ~/.pardes/proza_s1_meres.py | ts=2026-12-07 · a lapgen-tesztek: scope=teszt_dontes gk21, teszt_kapcsolatok Szamok, teszt_kapuk CsupaszStrong | forras=eszkozok/lapgen/tesztek/futtat.py (~/.pardes/proza_s1_3teszt.log, ~/.pardes/proza_s1_kaputeszt.log) | ts=2026-12-07*

## 5. A lapjavítás (DT-F273d) és a két lapgen-teszt (F241-K15, F241-K20 → DT-F273h)

*Session: claude-opus-5-5 (a kért modell opus, egyezik); a negyedik session, a negyedik átadó után. Munkaidő: kb. 19:15–20:30.*

**Mért lelet:** a kiadott HAMART-001 lapon (régi generátor, Python 3.11) **29 látható hely** változott, pontosan a 29 lapjavítás-sor helye (a 2. ellenőrzés javítása után is 29: a forrássor kiesett, a G0173-blokksor bejött); más látható sor és a Kolofon nem változott. A 23 S1-helyből a kiadott HAMART-lapon mind a 14 HAMART-hely javult (a négy M6-blokksor és a Mt 7:16 „tövis|G0173” blokksora is, adat-javítással; a 2. ellenőrzés után); az ISTENTISZT-lap két helye (HF24, HF25) a befagyasztás miatt a szerkesztőnél van. A lapgen-próba változatlan: **23/23, kapuk 29/103/41**, a 173 találat betűre azonos az előző méréssel.

- **F241-K15** (11c73909): `teszt_dontes` gk21 várt értéke 27, megjegyzéssel; a toldás ki a `kapcsolatok.tsv` 61. és 87. sorából. `futtat.py dontes kapcsolatok`: 34 teszt, OK.
- **Az első próbagenerálás** (nem commitolva) a toldásokból nyolc új olvasói lábjegyzetet hozott, hibás szöveggel (2.17: „Proveniencia:; a kapcsolodas helyesbítve …”, nyers mezőnevekkel; 3.1–3.3, 3.7, 6.1–6.3: „helyesbítve ()”, utána a régi indok), és a négy M6-blokksor nem javult. Kérdés: F241-K19 a repóban, a táblában **F241-K20** (a K19-et a gazda használja).
- **DT-F273h** (587e536b): (1) a toldás kikerül az `elofordulasok.tsv` Jel 19:2-sorának `proveniencia`-jából és a `jeloltek.tsv` 17 sorának `indoklas`-ából; a régi proveniencia marad, a nyom a lapjavítás-sor; a DT-F273c (a) nyílt mag-része ezzel megszűnt. (2) **A mért ok:** a régi generátor a blokksor szövegét a `jeloltek.tsv` `indoklas`-ából veszi, a B76-ot nem olvassa; a négy sor (735., 741., 923., 924.) lebontott része a jóváhagyott M6-szöveg lett (az összesítő eleje és a szerkesztői záró mondat marad), a négy B76-kulcs újraszámolva, a szövegük változatlan. Nyitott tétel nem kell. (4) Új `kiadasok.tsv`-sor nincs (az F274 útja).
- **Lapjavítás-sorok** (585f9fb0): 29 sor az `adat/lap_javitasok.tsv`-be (`regi`/`uj` a lap látható szövege, `javasolta` claude-opus-5-5, `jovahagyta` felhasználó; proveniencia: DT-F273d, F241-K15, F241-K20).
- **A kiadott lap** (1434103f): `python3.11 eszkozok/generalt_nezetek.py --ir --id HAMART-001` a gép sorában; a kimenet betűre azonos a lapjavítás-sorok alapjául szolgáló próbával.
- **ISTENTISZT-001:** a két javítás (M9, M10) az ISTENTISZT-001 2. kiadásában jelenik meg; a befagyasztás marad, a kiadott lap nem változik (DT-F273i; a szerkesztő, 2026-12-07: „Igen, a 2. kiadásban”).

**Nyílt mag (a következő építésre):** az `adat/nyilt_angol.tsv` a négy M6-blokksor régi indoklásának angol alakját hordozza; az új indoklás angolja a nyílt mag következő építésénél pótolandó (a `nyilt_mag/` itt nincs commitolva).

*Proveniencia: scope=lexikon/HAMART-001_TUDOMANYOS.md, _KIZARASOK.md (a 2b23221f és az 1434103f közt) | forras=python3.11 eszkozok/generalt_nezetek.py --ir --id HAMART-001; a látható különbség a `<!-- -->` megjegyzések nélkül, soronként | n=29 | ts=2026-12-07 · a régi generátor forrása: scope=eszkozok/lapgen/bemenet/vizsgalt.py indoklas_bontas × adat/jeloltek.tsv 735, 741, 923, 924 | forras=célzott olvasás és a próbalap | ts=2026-12-07 · a mérés: scope=TEREMT-001, HAMART-001, ISTENTISZT-001 _TUDOMANYOS | forras=eszkozok/lapgen_gyors_proba.py (fej 1434103f) → ~/.pardes/proza_s1_uj4, ~/.pardes/proza_s1_uj4_talalat.tsv (173 sor); ~/.pardes/proza_s1_meres.py | ts=2026-12-07*

## Code-review

A `/code-review high` a 03c280b3-on 6 leletet adott; egy-egy sorral:

1. Az M4–M6 hamis indoka a döntésnaplóban marad (a B76 csak a lapot javítja) → a javítókörben az integrátor döntése (DT-F273c (a)) szerint az M4 és az M5 naplóindoka helyesbült (4. szakasz); az M6 négy blokksorának naplóindoka nem tényszerűen hamis, csak belső szót hordoz, ezért a D13 (b) szerint marad.
2. Az 577/42 a 11-05-i mérésből, a mondat első fele a 11-12-iből → nem javítva, a 3. szakaszban áll, az integrátornak.
3. Kettős `ts=` a Jel 19:2 `proveniencia` mezőjében → nem hiba: két, „ · ”-tal elválasztott proveniencia-sor (a 11-08-i határkör és az F273 helyesbítése), mindegyik a saját `ts=`-ével, a repó többsoros proveniencia-alakja; a `push_elott.py` nem jelez rá.
4. „11 módosított sor” → javítva 10-re (be9c4b71).
5. Az alap kilépési kódja hibásan állt a jelentésben → javítva (be9c4b71).
6. Egymásba ágyazott „…” idézőjelek a helyesbítő toldásban → elvetve: a jóváhagyott minta alakja, nem lapra kerülő rész.

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 6 tétel

**Brief:** `F273_PROZA_S1_BRIEF.md` · **tartomány:** `b3220321..97e782e6` (a tétel saját diffje: `9df15f24..HEAD`, 12 fájl; a többi 6 fájl az origin/main két gépi commitja) · **szint:** teljes (`python eszkozok/feladatok.py szint 273` → `SZINT #273 teljes 2 kör munka: ertelmezo`)

Módszer: a szövegegyezést a `git diff --word-diff` kimenetén szemmel vetettem össze a mintafájllal. A lapot nem generáltam újra: a meglévő `~/.pardes/proza_s1_alap` és `~/.pardes/proza_s1_uj` kimenetet `git diff --no-index`-szel olvastam, a mérőszkriptet nem futtattam, a kifejezéseit magam számoltam meg. A `git diff` kimenetét `grep`/`awk`/`cut` szűrte.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell (saját) | OK | `.claude/agents/fuggetlen-ellenor.md:5` | A fejléc `model: fable`; a session `claude-fable-5-2` (Fable 5.2). Egyezik. |
| 0. Modell (a menet mezői) | NEM ELLENŐRIZHETŐ | `motivumok/HAMART-001.md:15`, `ISTENTISZT-001.md:5`, `TEREMT-001.md:7` | A három `【NAPLO】` sor `claude-opus-5-5`-öt ír, a négy commit `Co-Authored-By: Claude Opus 5.5` (`git log --format='%h %b' b3220321..HEAD`), a brief `modell: opus`. Egymással összhangban; a menet tényleges modelljét a repóból nem lehet igazolni. Adattábla `modell` mezője nem változott. |
| 1. kérdés: lapra kerülő szöveg = minta | OK | `adat/olvasoi_indoklasok.tsv:18,21,26–35`; `adat/elofordulasok.tsv:244`; `adat/kapcsolatok.tsv:61,87`; `adat/kiadasok.tsv:3`; `adat/jeloltek.tsv:383,387,388,783`; `motivumok/HAMART-001.md:61,141,145`; `ISTENTISZT-001.md:63`; `TEREMT-001.md:19` | `git diff --word-diff=plain -U0 b3220321..HEAD -- motivumok/ adat/…` a `~/.pardes/proza_s1_mintak.md` M1–M13 „új” szövegeivel: a lapra kerülő rész mind a 13 mintánál betűre egyezik. M8 „három”, M13 záró mondata az átadó két kiegészítése szerint. |
| 1. kérdés: M13 nem lapra kerülő része | ELTÉRÉS (csekély) | `adat/jeloltek.tsv:783` | A „régi indok” idézete a mintában „…a versekben nem áll.”-nál zárul; a beírt idézet a „A kritérium szava nélkül a versek nem tartoznak a motívumba.” mondatot is hozza. A régi mező teljes szövege ez volt, tehát hűbb idézet, de a jelentés „A szövegtől sehol nem tértem el” mondata így nem pontos. |
| 2. kérdés: a 23 hely a friss lapon | OK | `~/.pardes/proza_s1_uj/lexikon/*_TUDOMANYOS.md` | `git diff --no-index /dev/null <lap> \| grep -c -F '<kifejezés>'`, alap → friss: 16 kifejezés 1 → 0 (a „nem a tehómé” újszövetségi soron 6 → 0; a megmaradt 15 mind ószövetségi sor, 1Móz 2:21 … Dán 2:22). 7 kifejezés marad a javított mondatban: „96 más versben”, a mező füve csoport (6 → 3 vers), a négy glossza, „560 vers, ebből 456” („az akkori mérés szerint” előtaggal). |
| 2. kérdés: HF04 négy sora | OK, megjegyzéssel | friss HAMART-lap 680., 692., 695., 701. sor | Az indok új, de a generált „Más szó áll a versben, nem a motívum lexémája:” címke marad, a 4. szakasz táblája pedig e szavakat továbbra is a motívum szavai közé számolja. Az ellentmondás magyarázva van, nem megszüntetve; ezt a jelentés 2. szakasza kimondja. |
| 2. kérdés: kapuszám | OK | `~/.pardes/proza_s1_alap_talalat.tsv`, `proza_s1_uj_talalat.tsv` | Laponkénti `awk`-számlálás: 29/109/41 → 29/104/41. Fajtánként egyetlen változás: HAMART STRONG_SZO 65 → 60. Sorszám nélküli tartalmi összevetés: 5 eltűnt találat (4× „a H7451 és a H7043 blokkjának mintájára”, 1× „G5146 szót fordítja”), új találat 0. |
| 2. kérdés: a generálás hibátlan | OK | `~/.pardes/proza_s1_uj.log` | Mindhárom lapnál „generálás: … (kilépés 0)”; a három „BUKÁS” sor kapu-találat (29/104/41), az alapnaplóban ugyanígy áll. |
| 3. kérdés: M2 (Jel 19:2) | OK | `adat/elofordulasok.tsv:244` | `lekerdez.py kollokacio G5351 G1093` → n=1 (Jel 19:2); `kollokacio G1311 G1093` → n=1 (Jel 11:18); `lxx-hid "1Móz 6:11"` → G5351 ἐφθάρη + G1093. |
| 3. kérdés: M3 (mezei vad) | OK | `adat/kapcsolatok.tsv:61,87` | `lekerdez.py karoli "1Móz 6:7"` és `"Sof 1:3"`: nincs mezei vad; a `"Hós 4:3"`-ban „a mező vada” áll. |
| 3. kérdés: M4, M5 | OK | `adat/olvasoi_indoklasok.tsv:30,31` | `karoli "Jób 16:18"` (vér), `"Jób 31:38"` (nincs vér); `lxx-hid "Hós 10:8"` → G0173 ἄκανθαι + G5146 τρίβολοι; `kollokacio G0173 G5146` → Mt 7:16, Zsid 6:8. A Hós 10:8 és a Zsid 6:7-8 a motívum helye (`adat/elofordulasok.tsv`, HAMART 39. és 44. sor). |
| 3. kérdés: M6 ra‘ | **ELTÉRÉS** | `adat/olvasoi_indoklasok.tsv:32` (hash bea46dd5b2e3); friss lap 680. sor | „…az 1Móz 6:5 tematikus helyként áll a listán, a többi helyen a szó a lánc egy másik szava mellett áll.” `lekerdez.py scan H7451 --szakasz` a motívum 43 héber helyére: találat 1Móz 6:5, 1Móz 8:21, Jer 6:7, **Jer 12:4, Jer 23:10**. A két Jeremiás-hely tematikus (`gerinc_elem=tematikus:1Móz 3:17`), és bennük a H0779, H0127, H6093, H7843, H2555, H2403, H6975, H1863 mind 0 találat. A mondat tehát két helyre hamis. A hiba a jóváhagyott mintában (M6.1) van, nem a beírásban. |
| 3. kérdés: M6 álá, ával, kóc | OK | `adat/olvasoi_indoklasok.tsv:33–35` | Ugyanez a futás: H0423 csak Ézs 24:6 és Jer 23:10; H0056 csak Hós 4:3, Jer 12:4, Jer 23:10. `kollokacio H6975 H1863` → 1Móz 3:18, Hós 10:8. |
| 3. kérdés: M7 (H0127) | OK | `motivumok/HAMART-001.md:61` | `scan H0127 --szakasz "1Móz 3:1-12:3"` → 22 vers; a motívum helyeire eső 12: 3:17, 3:19, 3:23, 4:10, 4:11, 4:12, 4:14, 5:29, 6:7, 7:4, 7:23, 8:21, és külön a 12:3. `strong=H0127` a Genezisben 9 soron; 4:10-11 és 12:3 `H0779`, 5:29 `H6093`. |
| 3. kérdés: M8 számai | OK | `motivumok/HAMART-001.md:141,145`; `naplok/F123_teljesseg_HAMART-001.tsv` | Hálónkénti sorszám: strong 1392, karoli 412, szotar 1073, `ts=2026-11-12T18:20Z`. A szókör három nem lánc-szava H0056, H0423, H7451; H7043 és H1863 nincs benne. Tematikus hely 6 (1Móz 6:5, Ézs 24:5-6, Hós 4:1-3, Jer 12:4, Jer 23:10, Jel 22:3). A friss lap 1.2 táblája 1 392 / 412 / 1 073. |
| 3. kérdés: M9, M10, M11 | OK | friss ISTENTISZT-lap 892–950. és 143. sor; friss TEREMT-lap 148., 562., 1194. sor | A héber szócikk „4.6. Megfelelők a másik nyelven” pontjában a H7121-nél 49 görög sor (plusz 6 a H8034-nél). Ma 470 csoportosan + 109 egyenként = 579; a 273564b0 lapján „560 verset … 456 verset csoportosan”. TEREMT: a csoport 94 vers, a Módszertan szerint 96 = 94 + Ézs 44:27 + 2Pét 2:4. |
| 3. kérdés: M12, M13 | OK | `adat/jeloltek.tsv:383,387,388,783` | `karoli "Jób 1:21"`, `"Zsolt 90:3"`, `"Zsolt 104:2"`: egyikben sincs fű; a lánc nyolc Strong-száma mindháromban 0 (24 `scan`). `karoli "Mt 7:16"` + a fenti kollokáció. |
| 4. kérdés: Mt 7:16 két szomszédos sora | **ELTÉRÉS** | friss HAMART-lap 805–806. és 878. sor | A 805. sor (a „tövis\|G0173” 9 verses blokk, képviselője a Mt 7:16) lábjegyzete: „(l) A motívum saját szava a versekben nem áll.” A 806. sor ugyanarról a versről: „a versben a tövis és a bogáncs görög szava együtt áll”. Az alapon a két sor egybehangzott, most egymás mellett ellentmond. A DT-F273b éppen ezt a mondatot nevezi hamisnak, a negatív kritérium (`adat/motivumok.tsv`) a szópárt a lánc szópárjaként veszi fel; a jelentés 3. szakasza mégis „tartalmilag igaz”-nak minősíti. A lelet közölt (minta „Mellékhatás”), az értékelése vitatható. |
| 4. kérdés: M8 és a „Két szó, amely kikerült” | **ELTÉRÉS** | `motivumok/HAMART-001.md:141,147`; friss lap 684. sor | A régi mondat („két olyan szóét is … l. lent”) a ra‘-t és a qalalt fedte. Az új szókörben a qalal (H7043) nincs benne, a lenti bekezdés és a 71 verses qalal-blokk viszont marad; így a lap nem mondja meg, melyik keresés hozta ezt a 71 verset. A jelentés csak az 577/42 és az 573/571 gondját sorolja, ezt nem. |
| 4. kérdés: egyéb átírt mondat | OK | friss HAMART-lap 2607–2716. sor | A 6. szakasz (e), (h) lábjegyzete és a Jób 16:18 / 31:38 sor az olvasói alakkal áll; a Jel 12:16 és az Ézs 26:21 „l. a Jób 16:18-nál írt indoklást” utalása továbbra is illik. Az M5 „a motívum helyei közül” megszorítása miatt nem ütközik a Mt 7:16-tal. |
| 5. kérdés: proveniencia | OK | a fenti adatsorok | Minden módosított adatsor toldást kapott (`scope=… \| forras=… \| ts=2026-12-07`, vagy `scope=manual`); a tíz új B76-sor `scope=manual`, `dontes_ref=DT-F273a`. A `jeloltek` új indokai `manual` jelölésűek, bár TAHOT-mérés áll mögöttük (a jelentés proveniencia-sorában); ez alulállítás, nem sérti az 1. szabályt. |
| 5. kérdés: rétegszabály | OK | — | `git diff --name-only 9df15f24..HEAD`: 12 fájl, mind a brief `ir` listáján (plusz a saját brief). `lexikon/`, `nyilt_mag/`, `eszkozok/` alatt a commitokban 0 változás. |
| 5. kérdés: TSV-épség | OK | öt `adat/*.tsv` | A változott sorok oszlopszáma előtte és utána: elofordulasok 20/20, jeloltek 14/14, kapcsolatok 8/8, kiadasok 6/6, olvasoi_indoklasok 5/5. |
| 5. kérdés: helyőrzők | OK | `dontesek/uj/proza-s1-bee183.md:1–2` | DT-F273a, DT-F273b helyőrző alakú; a helyi E26 a `9df15f24` alapról 0 találat. A `b3220321` alapról az E26 2 HIBA-t ad a DT1082-re: az a behúzott main gépi sora, a tartomány műterméke. |
| 6. kérdés: „Generátoros ok” | OK | `eszkozok/lapgen/szamitas/szocikkek.py:308–312`, `megjelenites/md/szocikkek.py` (`_attekintes`), `szamitas/dontesi_ut.py`, `megjelenites/md/dontesi_ut.py` (`_forrasok`, `d12.szavak`) | A megnevezett függvények megvannak. A `motivum_szavai` minden sor `strongok` halmazából épül, a tematikus sorokéval együtt; a lánc-szólista a hordozó elemek Strong-részeiből. A negatív kritérium hat héber és három görög szót mond, a szópárokat külön. A friss lap 121. sora a kócot és a dardart hozza, a ra‘-t, az álát és az ávalt nem. |
| 6. kérdés: „Nem javított leletek” teljessége | **ELTÉRÉS** | `naplok/F273_jelentes.md:72–76`; `nyilt_mag/kizarasok.tsv` (munkafa) | A nyílt mag a `jeloltek.indoklas`-ból épül, nem a B76-ból, és a jelentés erről nem szól. (a) A munkafában újragenerált táblában a négy helyesbített sor „helyesbítve: munkatétel (…); a régi indok: …” toldása a `korabbi_minosites` oszlopba kerül. (b) A Mt 7:16 angol alakja elvész („gépi fordítás (claude-sonnet-5-5)” → „nincs fordítás”). (c) A B76 útján javított hamis mondatok a nyílt magban maradnak: „ezt kizárólag a Zsid 6:8 hozza” 11 soron, „tanúként szólal meg a kiontott vér mellett” 2 soron, „nem a tehómé” 4 újszövetségi TEREMT-soron. A jelentés angol-sora („elavulhat”) ezt nem fedi: a Jób 16:18/31:38 angolja a változatlan, hamis naplóindokkal marad szinkronban. |
| 6. kérdés: a jelentés alakja | ELTÉRÉS (csekély) | `naplok/F273_jelentes.md:78–80` | A „Code-review” szakasz helyőrző („l. alább, a futás után”), holott a be9c4b71 commit szerint a code-review lefutott és két számot javított. |
| G: elfogadási feltételek | OK | `naplok/F273_jelentes.md:3,64–76` | Első tartalmi sor számmal (23/23); a nem javított helyek egy-egy sorral (a fenti két hiánnyal); a generátoros ok egy bekezdésben; a generálás kilépése 0, a kapuszám nem nőtt. |
| D: DT-F273a, DT-F273b | NEM ELLENŐRIZHETŐ (forrás) / OK (alak) | `dontesek/uj/proza-s1-bee183.md` | A forrás alakja szabályos; a 23 hely az alapon megvolt (saját számlálás). Az integrátor jóváhagyása és a szerkesztő „Igen, maradjon kizárva” mondata chatből való, a repóból nem igazolható. |
| A1 | OK | — | Az új indokok versleíró részei a Károlival egyeznek; az értelmező rész `manual`. |
| A2 | OK | `naplok/F273_atado.md`, `naplok/F273_jelentes.md` | `nyitott/uj/` fájl nem készült; az átadó „Hátra” tételei a diff szerint elkészültek. A jelentés öt nyitott lelete a friss lapon megvan (573/571, a G0173-sor, a címke, az 577/42). |
| A3 | OK | `adat/jeloltek.tsv:383,387,388` | A három új indok kimondja: „csak tematikus párhuzam … sem a lánc szava … nem áll a versben”; az M6 a tematikus helyeket annak nevezi. |
| A4, A5 | OK (nem érintett) | — | Remez- és Sod-következtetés nem változott; nevesített tanító nincs a diffben. |
| A6 | OK | — | E12–E15: 0 találat. E34: 13 figyelmeztetés az `adat/elofordulasok.tsv`-re; a három kiírt KIRALY-001 sor, a többi tíz nem íródott ki. A Jel 19:2 idézete a Károliban áll. |
| 3. CI | NEM ELLENŐRIZHETŐ (CI) / helyi futás | — | `gh run list --branch claude/proza-s1-bee183` üres, az ág nincs a távoli repóban. Helyben: `PARDES_E28_CSAK=TEREMT-001,ISTENTISZT-001 python eszkozok/ellenorzes/futtat.py --valtozott <12 fájl> --diff-alap 9df15f24 --diff-fej HEAD` → HIBA 0; E25 2, E27 45, E34 13 jelentés vagy figyelmeztetés. |
| E28 a HAMART-001-re | NEM ELLENŐRIZHETŐ | — | A HAMART-001 nincs befagyasztva, az E28 rá lapgent indítana; a hívó kérésére kihagytam („E28: szűkítve …; kihagyva: HAMART-001; 0 migrált nézet”). A CI teljes E28-a dönti el. |
| Tesztek | nem futott | — | A diff nem érint `*.py` fájlt. |
| Lista 1: kiszűrt, törölt sorok | OK | — | Adatsor nem törlődött (`git diff --numstat`: mind sorcsere, az olvasoi_indoklasok +10). A `dontesek/uj/f241-d7-minta.md` törlése a main gépi commitja. |
| Lista 2: lefedettség | OK | `naplok/F267_hibafajtak.tsv` | 12 fajta, 4+4+3+2+2+2+1+1+1+1+1+1 = 23 hely, mind lefedve M1–M12-vel, plusz M13. A 12 B76-hash mind hat a friss lapon. |
| Lista 3: a nulla-diff hatóköre | OK, megjegyzéssel | `nyilt_mag/` (munkafa) | A nulla-diff a commitokra áll. A munkafában 7 nem commitolt generált fájl módosult (`git diff --numstat`: KIADAS.txt, RELEASE.txt, ELLENORZO_OSSZEG.sha256, METHODS.md, MODSZER.md, elofordulasok.tsv, kizarasok.tsv), új `kiadas_azonosito`-val. A commitba ne kerüljön: a G07 a main Actioné. |
| Lista 4: tábla-Δ a mainhez | OK | `adat/olvasoi_indoklasok.tsv` | +10 sor (24 → 34): TEREMT 4 (M1), HAMART 6 (M4 1, M5 1, M6 4); a bontás a jelentés 1.1 táblájában áll. elofordulasok, jeloltek, kapcsolatok, kiadasok: 0. `konkordancia/`: nincs változás. |
| Lista 5: a brief megállási pontjai | OK / NEM ELLENŐRIZHETŐ | — | A brief, a döntésfájl és az átadó commitja (c0e261af, 12:10) megelőzi a javítást (03c280b3, 12:22). Lapgen-kód, generált fájl és motívumhatár nem változott. A jóváhagyás megtörténte csak a döntésfájlból és az átadóból látszik. |

Az ELTÉRÉS-ek súlyossági sorrendben:

1. **M6 ra‘-mondat:** az új, lapra kerülő állítás a repó adata szerint hamis a Jer 12:4-re és a Jer 23:10-re, és egy 571 verses blokksoron áll. A javításhoz új mintaszöveg kell az integrátortól.
2. **Mt 7:16, 805–806. sor:** a helyesbítés egymás melletti ellentmondást hozott létre; a megmaradt lábjegyzet ugyanaz a mondat, amelyet a DT-F273b hamisnak mond.
3. **Nyílt mag:** a B76 útján javított hamis mondatok ott megmaradnak, a „ | helyesbítve…” toldás a `korabbi_minosites` oszlopba esik, a Mt 7:16 angolja elvész; a jelentés egyiket sem említi.
4. **M8 és a qalal:** a 71 qalal-vers és a „Két szó, amely kikerült” bekezdés az új szókör mellett magyarázat nélkül marad; a jelentés nem sorolja.
5. **M13 idézet:** a „régi indok” idézete egy mondattal hosszabb a mintánál, miközben a jelentés azt írja, sehol nem tért el.
6. **Jelentés:** a „Code-review” szakasz kitöltetlen.

## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 4 tétel

**Brief:** `F273_PROZA_S1_BRIEF.md` · **tartomány:** `4e52fd66..78424764` · **szint:** teljes (`python eszkozok/feladatok.py szint 273` → `SZINT #273 teljes 2 kör munka: ertelmezo`) · *az ellenőr: `fuggetlen-ellenor` (claude-fable-5-2); a jelentést a session menti, rövidítve: az OK-sorok összevonva, az ELTÉRÉS- és a NEM ELLENŐRIZHETŐ-sorok szó szerint.*

A fej az ellenőrzés közben `f3c9ed98`-ról `78424764`-re lépett (DT-F273i). Lapgent, lapgen-tesztet és a HAMART-001 E28-át a kérés szerint nem futtatta.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell (saját) | OK | `.claude/agents/fuggetlen-ellenor.md:5` | `model: fable`; a session `claude-fable-5-2`. |
| 0. Modell (a menet mezői) | NEM ELLENŐRIZHETŐ | `adat/lap_javitasok.tsv:92–120` | A `javasolta` mező és a 16 `F273` commit `claude-opus-5-5` / Opus 5.5; a menet tényleges modellje a repóból nem igazolható. |
| 1. kérdés: a javítókör 1., 3., 4., 5., 6. tétele | OK | `adat/olvasoi_indoklasok.tsv:30–32`, `adat/jeloltek.tsv:389–401, 735, 783` | `lekerdez.py scan H7451` (öt hely, n=1); a 6. tétel megjegyzéssel: a Code-review 1. és 3. pontja a DT-F273h óta nem a végső állapotot írja. |
| 1. kérdés: 2. tétel a kiadott lapon | **ELTÉRÉS** | `lexikon/HAMART-001_TUDOMANYOS.md:911` és `:919`; `adat/jeloltek.tsv:775` | A 911. sor (9 vers, köztük a Mt 7:16): „…a G0173 szót fordítja; a motívum saját szava a versekben nem áll.” A 919. sor az ellenkezőjét mondja. A régi generátor a B76-ot nem olvassa; a 775. naplósor nem változott. |
| 2. kérdés: `teszt_dontes` gk21, `kapcsolatok.tsv` 61., 87. | OK (szöveg) / NEM ELLENŐRIZHETŐ (futás) | `teszt_dontes.py:56–59`; `kapcsolatok.tsv:61,87` | `(4, 26)` → `(4, 27)` megjegyzéssel; csak a `funkcio` változott, toldás nincs. |
| 3. kérdés: a toldások; lebontott rész = B76 | OK | `jeloltek.tsv`, `elofordulasok.tsv:244`, `olvasoi_indoklasok.tsv:32–35` | `git grep` → egyetlen maradék toldás: `adat/kiadasok.tsv:3` (l. lent). |
| 3. kérdés: kulcs = `indok_hash`, nincs árva kulcs | NEM ELLENŐRIZHETŐ (közvetlenül) | `olvasoi_indok.py:30–32` | Az SHA-1 a megengedett parancsokkal nem számolható; közvetett jel: `~/.pardes/proza_s1_uj4.log` kilépés 0, árva sor nincs. |
| 3. kérdés: az ával és az álá helylistája | OK | `jeloltek.tsv:923,924` | `scan H0056`, `H0423`, `H6975`, `H1863`. |
| 4. kérdés: a látható különbség = a lapjavítás-sorok helye; `regi`/`uj` | OK | `lexikon/HAMART-001_*`; `lap_javitasok.tsv:92–120` | Más hunk nincs, a Kolofon nem változott. |
| 4. kérdés: a Módszertan forrássora | **ELTÉRÉS** | `lap_javitasok.tsv:118`; `TUDOMANYOS.md:3079`; `motivumok/HAMART-001.md:145` | A látható sorból eltűnt „a Thayer-szótár”, a proveniencia forrása változatlanul a Thayert is hozza; a lapjavítás-sor ezt javításként rögzíti. Valószínű ok: az M8 a `ts=` után zárójeles megjegyzést tett. |
| 4. kérdés: ISTENTISZT-001 lap | OK | — | Nincs commit rá. |
| 4. kérdés: `jovahagyta` = felhasználó | NEM ELLENŐRIZHETŐ | `lap_javitasok.tsv:92–120` | A szerkesztő „igen”-je (DT-F273d) a DT-F273h előtt szólt; a négy M6-sor, a „27 ok” és a forrássor akkor még nem volt a körben. A C5 szerinti nézés dönti el. |
| 5. kérdés: oszlopszám, proveniencia, commit-üzenetek | OK | hat `adat/*.tsv` | E30: három ékezet-figyelmeztetés (mezőnév, állapotkód). |
| G: a jelentés 5. szakaszának száma | **ELTÉRÉS** | `naplok/F273_jelentes.md:110` | „mind a 18 HAMART-hely”: az `F267_hibafajtak.tsv` szerint T 7, H 14, I 2; a helyes szám 14. |
| D: DT-F273a, DT-F273b ↔ végső állapot | **ELTÉRÉS** (csekély) | `dontesek/uj/proza-s1-bee183.md:1–2,8`; brief 35. sor | „a régi szöveg a mezőben marad”: a fejen már nem igaz, a felülírás nincs jelölve (a DT-F273h csak a DT-F273c-t nevezi). |
| A1, A3–A6 | OK | — | A1 megjegyzéssel: a Jel 19:2 mérésének nyoma a lapjavítás-sorban. |
| A2 | NEM ELLENŐRIZHETŐ | `naplok/F241_IRANYITAS.md:92` | Az ágon a K15 nyitott, a K20 hiányzik (a main változata a hiteles); `nyitott/uj/` nincs, a maradó leletek csak a jelentésben. |
| 3. CI, E28 a HAMART-re, tesztek | NEM ELLENŐRIZHETŐ | — | A fejre nincs CI; helyben `futtat.py --valtozott` (E28 szűkítve) kilépés 0. |
| Lista 1–5 | OK | — | Adatsor nem törlődött; 23 hely lefedve (H 14 lapjavítás-sorral, I 2 a 2. kiadásra); tábla-Δ a mainhez rendben. |

Megjegyzés (nem számolt tétel): az `adat/kiadasok.tsv:3` `forras` mezőjében megmaradt a „· a valtozas helyesbítve (F273, DT-F273a; …)” toldás.

### A négy tétel javítása (a session, technikai döntés, DT920; a DT-F273h (2) mért okának kiterjesztése)

1. **A forrássor:** az M8 proveniencia-sorában a `ts=` utáni zárójeles megjegyzés külön ` · ` szakaszba került (`motivumok/HAMART-001.md`); a régi generátor kimenetén a forrássor betűre a 2b23221f-i (eredeti) alakra állt vissza, „a Thayer-szótár”-ral. A rá vonatkozó lapjavítás-sor törölve (a sor ezen az ágon született, a mainen nem volt).
2. **A „tövis|G0173” blokksor (Ján 19:2, 9 vers, köztük a Mt 7:16):** ugyanaz a mért ok, mint a négy M6-sornál: a `jeloltek.tsv` 775. sorának lebontott része a DT-F273c-ben jóváhagyott B76-szöveg lett, a B76-kulcs újraszámolva (d5fe09a76845 → 55f848b150a6), a szöveg változatlan; új lapjavítás-sor. A kiadott lapon a 911. és a 919. sor már nem mond ellent egymásnak, a Strong-szám eltűnt.
3. **A szám:** 18 → 14.
4. **Döntésfájl:** a DT-F273h kimondja, hogy a DT-F273a és a DT-F273b „a régi szöveg a mezőben marad” részét is felülírja; a brief szövege a menet alatt nem változik (a brief fejlécén kívül), a felülírás helye a döntésfájl.

A megjegyzés (`kiadasok.tsv` toldás): az ISTENTISZT-001 sora; a lap befagyasztott, a 2. kiadásig nem generálódik (DT-F273i); a 2. kiadás előtt ugyanúgy kiveendő — egy sorral a 3. szakaszban. Újraellenőrzés nem futott (az indító kérése: a független ellenőr egyszer); a javítás utáni mérés lent.

## Zárás

**Eredmény:** a 23 prózai S1-hely a lapgen-próbán 23/23 javítva (16 kifejezés eltűnt, 7 a javított mondatban áll), a hibafajta-kapuk 29/103/41 (alap 29/109/41), a main utolsó befésülése (3099b06c) után is, a 173 találat betűre azonos. A kiadott HAMART-001 lapon 29 látható hely változott, mind lapjavítás-sorral (DT-F273d, DT-F273h), új kiadás nélkül; az ISTENTISZT-001 két helye a 2. kiadásban jelenik meg (DT-F273i).

**Független ellenőrzés:** 1. ellenőrzés ELTÉRÉS: 6 tétel (javítva, DT-F273c); 2. ellenőrzés ELTÉRÉS: 4 tétel (javítva, a fenti szakasz). Újraellenőrzés a 2. után nem futott (az indító kérése: egyszer); a javítás utáni mérés: `~/.pardes/proza_s1_uj5` (a 23 hely és a kapuk változatlanok).

**Munkaidő:** 1. session — (az első átadó szerint); 2. session kb. 12:11–12:40; 3. session 13:00–17:15; 4. session kb. 19:15–21:15 (2026-12-07). Modell: claude-opus-5-5 mind a négy sessionben.

**Merge:** a szerkesztő nézése után (C5); nem a menet dolga.
