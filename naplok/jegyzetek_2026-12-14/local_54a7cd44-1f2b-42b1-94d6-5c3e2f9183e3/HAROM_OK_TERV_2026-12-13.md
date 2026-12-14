# Három gazda nélküli ok — terv és orkesztrátori döntések, 2026-12-13

*Tervező: Opus csak olvasó alágens (a main 41e51da6a fáján). Mérés: scope=teljes adat | forras=python eszkozok/folt_szamlalo.py --ok <ok> --peldak 200 + csak olvasó lekérdezések a folt_szamlalo függvényeivel | ts=2026-12-13. Mért: BDB-KONYVFELOLDAS 8 (kivétel 279), BDB-ZAROJEL 24 (kivétel 497), THAYER-FORRAS-OCR 133 (131 ismeretlen + 2 fordított). A fájlt az orkesztrátor mentette a tervező jelentéséből.*

## Orkesztrátori döntések (local_5886a615, a szerkesztő távollét-felhatalmazásával: „Vigyed tovább a feladatokat.”)
- **(a) DT1165 mércéje:** kiterjesztve arra az esetre, ha a Maculában egyetlen egykarakteres hivatkozás-változat van, ÉS a szakasz idézett jegye (alak, nyelvtani jegy, szerkezet, együtt álló lexéma, morfológia, tartomány) ott áll: H5186, H3063, H4480, H5930, H7725, H8319 javítandó. **H5462 marad név szerint nyitott** (a DT1166 gyengének ítélte; nem nyitom újra). **H7760: törléses javítás** (a forrás megkettőzte a 40:4-et). → 7 javítás, 1 nyitott.
- **(b) THAYER T4 (A változat):** a normalizáló `heber_sorrend` lépése mehet, a ~136 megfordító B78-sor kivezetésével, **feltétel:** a kivezetett szakaszok régi és új kimenete betűre egyezik; az eltérések név szerinti listája az orkesztrátor elé. Elutasítás esetén B változat.
- **(c) Ítélettábla:** `nem_hiba` (126) / `nem_eldontheto` (G3474, és szükség esetén G1188) mehet; az Opus-ellenőr rétegzett ≥30-as mintán nézi.
- **Sorrend:** BDB-ZAROJEL → BDB-KONYVFELOLDAS → THAYER-FORRAS-OCR, három PR, Sonnet-kódoló, Opus-ellenőr. Indítás: az ötórás keret nullázódása után (2026-12-14 00:00), mert 89%-on állt.

## 1. BDB-KONYVFELOLDAS (8) — mind valódi, a nyers BDB-forrás hivatkozáshibája
| Strong | forrás → cél | bizonyíték |
|---|---|---|
| H5186 | 2Sám 9:15 → 2Sám 19:15 | idézett `וַיַּט`; a pontos alak csak 19:15; 2Sám 9 = 13 vers (szigorú mércével is) |
| H3063 | Jóel 4:30 → 4:20 | nőnemű egyeztetés (`תֵּשֵׁב` Vqi3fs) csak 4:20; Jóel 4 = 21 vers |
| H4480 | 1Sám 24:28 → 14:28 | `אִישׁ מִן` szerkezet; egykarakteres változat csak 14:28 |
| H5930 | 2Móz 29:28 → 29:18 | H5930 + H0352 (kos) együtt csak 29:18 |
| H7725 | 3Móz 5:33 → 5:23 | 3Móz 5 = 26 vers; H7725 csak 5:23, Hif. (Vhq3ms) = a szakasz Hif. pontja |
| H5462 | Préd 12:14 → 12:4 | H5462 + H1817 csak 12:4 — **nyitott marad (DT1166)** |
| H8319 | 3Móz 2:15-16 → JSir 2:15-16 | Targum-tartomány; H8319 JSir 2:15, 2:16 |
| H7760 | „40:4; Jób 40:40” | Jób 40 = 32 vers; megkettőzött hivatkozás → **törlés** |
Javítás (a DT1165 mintája): `eszkozok/bdb_jelolt/forras_javit.py` `KEZI_HIVATKOZAS` (+7; H7760 ha üres cél nem engedett: csak B78-sor `40:4; Jób 40:40,` → `40:4,`), `adat/bdb_forras_javitas.tsv` újragenerálva; B78 (`adat/szotar_hu_javitas.tsv`) a szakaszkulcsokra: H3063 sz11, H4480 sz20, H5186 sz13, H5930 sz2 (környezettel), H7725 sz50, H7760 sz7, H8319 sz2; `hibas_alak` pontosan egyszer a szakaszban; `adat/javitosor_ok.tsv` → BDB-KONYVFELOLDAS; proveniencia `bizonyitek=macula(<jegy>)+egykarakteres-valtozat`. Elfogadás: számláló 0 + 1 név szerint nyitott (H5462); `folt_kapu.py`, `bdb_jelolt/teszt_bont.py`, `teszt_folt_szamlalo.py` zöld. Becslés 3,4 ó. Ismert maradék, nem e hatókör: `bdb_vers_jelentes.tsv` hivatkozásai.

## 2. BDB-ZAROJEL (24)
- 22 a nyers forrásban is páratlan (DT1156 osztálya → `adat/hibaok_kivetel.tsv` +22, BDB-ZAROJEL blokk, Strong-sorrend): H0177, H0605, H1156, H2113, H2338, H3120, H3134, H3458, H3902, H4785, H5089, H5207, H5543, H5903, H6234, H6367, H6517, H6624, H6789, H6810, H7058, H7414.
- 1 álpozitív H7985 (`Belsp` = `Beisp.` OCR): `eszkozok/lapgen/bemenet/szotar_javitas.py` ~76. sor `_UTALAS_LANC`: `Beisp\.` → `Be[il]sp[.,]`; teszt a `eszkozok/lapgen/tesztek/teszt_szotar_javitas_utalasjel.py`-ba (H7985 alak; valódi páratlan „)” a „Belsp” után is hiba marad).
- 1 valódi H4955 sz2 fordítási veszteség: B78 `mint az (fűszerek) égetései; vö. √ 2a)` → `mint a fűszerek égetései (vö. √ 2a)`, +1 `javitosor_ok`.
Elfogadás: 24 → 0, kivétel 519, elavult kivétel nincs; lapgen-tesztek zöld. Becslés 2,5 ó.

## 3. THAYER-FORRAS-OCR (133 + 187 rejtett)
Mind a 133 egyenként nézve: 4 valódi betű-OCR (G3522 sz2 `צוּן`→`צוּם`; G5310 sz4 `אֶלְיון`→`עֶלְיון`; G0603 sz2 `הִתהולֵל`→`הִתְחוֹלֵל`; G0918 sz2 `טָלְמַי`→`תַּלְמַי`), 2 valódi fordított futam (G1909 sz41, G2476 sz6), 1 nem eldönthető (G3474 `מורום`), 126 álpozitív (arámi/targumi 52, rabbinikus 22, binjan-idéző 19, plene/defektív 9, nem használt gyök 10, tulajdonnév 14). Új lelet: a nyers `Thayer.lexicon` a többszavas héber futamokat vizuális (fordított) sorrendben tárolja; a B78 után 187 ilyen futam maradt 156 szakaszban, a számláló ebből 2-t lát; 23 „ismeretlen” is ilyen futamban áll.
- T1 számlálóbővítés (`ok_thayer_forras_ocr`): új `futam` részmérés (≥2 tagú héber futam, betűre egyezik a nyers angol szakasz futamával; palindrom kimarad); a Macula-páros próba csak a nem nyers sorrendűeken. Új alapérték ~318; `hibaokok.tsv` mérőbővítés-proveniencia.
- T2 ítélettábla `adat/thayer_ocr_itelet.tsv` (minta: `sece_betucsere_itelet.tsv`, SEMA 2.96): kulcs `strong|sz|alak`, ítélet `nem_hiba`/`nem_eldontheto`, osztály, indok, dontes_ref, proveniencia; a számláló értelmezi, szigorú fejléccel; új SEMA-szakasz (szám merge-kor).
- T3 4 betűsor a B78-ba, `javitosor_ok` → THAYER-FORRAS-OCR.
- T4 `eszkozok/lapgen/bemenet/thayer_normalizalo.py` 4. lépés `heber_sorrend`: minden ≥2 tagú, szóközzel elválasztott héber futam megfordítva (maqaf-egység és niqqud változatlan; „...”-tal határos kimarad); ugyanebben a PR-ban kivezetve a ~136 megfordító B78-sor (K40 135 + D19 G1941 sz7) a `javitosor_ok`-sorokkal; vegyes sor (pl. G0133) csak a betűcserét tartja. Ok: a B78 a normalizáló előtt fut. Fogyasztók: lapgen (`gerinc.thayer_fa`) és számlálók; az olvasó nem érintett. Kockázat: a glossza a normalizálás előtti szövegből jön (DT1159), külön mérni.
- T5 ítéletek: 126 nem_hiba, G3474 nem_eldontheto; a T4 után ~7 véletlen Macula-egyezés (G0936, G1909 sz44, G1911, G2100, G3992, G4750 sz3) ítélete; a 25 egybetűs és 3 pontokkal határos futam egyenként; G1188 (`יָשַׁב פְּ לִימִין`) nem_eldontheto vagy okhoz kötött B78-sor.
- T6 négylapos próba, egyszerre egy lapgen-futás.
Elfogadás: kivezetett szakaszok kimenete betűre egyezik (eltéréslista, várhatóan G4750 sz3, az orkesztrátorhoz); számláló 0, nyitott 1 (+G1188); `teszt_folt_szamlalo`, `teszt_thayer_normalizalo`, `folt_kapu.py` zöld; Opus-ellenőr ≥30-as rétegzett mintán. B változat: ~185 szkriptelt B78-sor a K40 módszerével. Becslés 10–12 ó.

## 4. Ütközés
- `adat/hibaokok.tsv`: pontcím (13. sor), SECE (14.), D23 (13–14. + új sorok) — mi a 3., 4., 10. sort írjuk; utoljára, rebase után.
- `adat/javitosor_ok.tsv`, `adat/szotar_hu_javitas.tsv`: a többi kör a fájl végére ír → új sorok a saját okblokkba, nem a végére.
- Szabad: `folt_szamlalo.py`, `thayer_normalizalo.py`, `szotar_javitas.py`, `bdb_jelolt/forras_javit.py`, `bdb_forras_javitas.tsv`, `hibaok_kivetel.tsv`. A régi `f241-d20-team-merge-c414d6` worktree nem alap.
- Pontcím glosszaszabálya (`szotari_glossza.py`, `kartya*.py`): nem írjuk; a 9 érintett BDB-szakaszon a pontcím-számláló előtte = utána.
- `adat/SEMA.md`: szakaszszám merge-kor.
Összesen 16–18 session-óra (×1,7). Szerkesztői döntés nem kell (nincs új lapmondat, nincs motívumhatár).
