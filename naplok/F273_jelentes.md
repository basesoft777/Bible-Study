# F273 — a három próbalap kézi prózájának súlyos (S1) hibahelyei a forrásrétegben (241 Z20, 3. kör): jelentés

**A szerkesztő szava:** „párhuzamosan” / „Igen, maradjon kizárva” — a mért eredmény: a Z19 23 prózai S1-helyéből a friss lapon **23 javítva, 0 maradt** (16 helyen az azonosító kifejezés eltűnt a lapról, 7 helyen a kifejezés a javított mondat része maradt, de a hibás állítás nincs a lapon); a munka a generátor-gazdával párhuzamosan, csak a forrás- és az adatrétegben folyt, a lapgen kódjához nem nyúlt. A Mt 7:16 kizárva maradt, a helyesbített indokkal a lapon. A három lap generálása hibaüzenet nélkül fut; a hibafajta-kapuk találatszáma **29/104/41** (TEREMT/HAMART/ISTENTISZT; az alap 29/109/41), egy kapunál sem nőtt.

*Session: claude-opus-5-5 (a brief modellje opus, egyezik; a próza mindhárom forrása claude-opus-5-5-tel készült). Ág: `claude/proza-s1-bee183`, alap b3220321. Az előző session a lépéshatáron adta át (`naplok/F273_atado.md`); ez a jelentés a 4–5. lépést írja le.*

## 1. A menet

### 1.1 A beírás (4. lépés)

A jóváhagyott szöveg egyetlen forrása a mintafájl (`~/.pardes/proza_s1_mintak.md`, M1–M13; az integrátor jóváhagyása: DT-F273a, a szerkesztőé: DT-F273b). A szövegtől sehol nem tértem el; az integrátor két kiegészítése:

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
| M12 (HF20), Jób 1:21, Zsolt 90:3, Zsolt 104:2 | `jeloltek.tsv` `indoklas` (383., 387., 388. sor) | a döntésnapló helyesbítése: új indok, „ \| helyesbítve: F273 …; a régi indok: „…”” |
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
- **Angol alak:** az `adat/nyilt_angol.tsv` a Jób 16:18/31:38 régi indokának angol alakját hordozza (f84f1082f6543409); a B76-csere után elavulhat.
- **A G0173-blokk:** a 9 verses „tövis|G0173” blokk lapi képviselője a Mt 7:16 („… a G0173 szót fordítja; (l) (m)”): az indok a lapon Strong-számot hordoz (a STRONG_SZO kapu már az alapon is fogta), és ugyanannál az igehelynél áll a helyesbített G5146-sor is (mindkét sor már az alapon is ott állt). A sor tartalmilag igaz (az ἄκανθα egymagában nem a motívum szava), ezért marad; a Strong-szám olvasói alakja B76-sort kívánna (új szöveg, minta nélkül nem írtam).
- **Az okcsoport címkéje a Mt 7:16-nál:** a helyesbített sor a generált „Más szó áll a versben, nem a motívum lexémája:” címke alatt áll, holott az új indok szerint a tövis és a bogáncs görög szava a versben áll; a címke a blokk kulcsából jön (generátoros; a minta ezt előre jelezte, az integrátor elfogadta).
- **Az 577 és a 42:** a HAMART Módszertan „Hogyan készült a lista” bekezdése mostantól a 11-12-i szókeresés számát (1 392) adja, a mondat második fele (577 vers általános használatban, 42 együttállás-találat) a 11-05-i blokkmérésből való; a 11-12-i szókörrel nem mértem újra (nem a 23 közül).

## Code-review

(A `/code-review high` leletei: l. alább, a futás után.)

## Zárás

(A független ellenőrzés után.)
