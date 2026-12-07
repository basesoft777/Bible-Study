# F273 — lépéshatári átadó (2026-12-07)

Ok: az átadó session kontextusa kb. 304 ezer token volt, a cserehatár fölött (KONTEXTUS-KAPU). A jóváhagyás után, a javítás előtti lépéshatáron áll meg. Az utód a brief modelljén fusson (opus; a próza mindhárom forrása claude-opus-5-5).

**A szerkesztő szava:** „párhuzamosan” (2026-12-07, a prózai súlyos hibák javításáról, a generátorral párhuzamosan) / „Igen, maradjon kizárva” (2026-12-07, a Mt 7:16-ról); mindkettő az integrátoron át.

## Hol áll

- Ág: `claude/proza-s1-bee183` (worktree: `.claude/worktrees/proza-s1-bee183`), alap: `origin/main` b3220321. A szám lefoglalva (`kovetkezo_szam --foglal`: 273).
- Commitolva: `F273_PROZA_S1_BRIEF.md` (a `feladatok.py ellenoriz` 0 hiba; `nem_fugg: [123, 239, 241]` a függési kör ellen), `dontesek/uj/proza-s1-bee183.md` (DT-F273a, DT-F273b), ez az átadó.
- **Kész:** 1–3. lépés. Modell-ellenőrzés (egyezik). Alapmérés: gyors próba a gép sorában, 9af8dc0f, kimenet `~/.pardes/proza_s1_alap`: a 23 hely **mind** megvan (a Jób 16:18 ugyanazt az indokot hordozza, ezért 24 találat). Minták és döntések az integrátortól jóváhagyva.
- **Hátra:** 4–5. lépés: a javítások beírása, újragenerálás, mérés, kapuk, jelentés, független ellenőr, PR.

## A jóváhagyott szöveg — egyetlen forrás

`~/.pardes/proza_s1_mintak.md` (a repón kívül, a VPS-en). M1–M13, mindegyiknél hely, mai szöveg, új szöveg, ok, a B76-soroknál a hash. Az integrátor jóváhagyása (local_13c2d1eb, 2026-12-07): „M1–M7, M9–M12: jóváhagyva a mintafájl szövegével”, két kiegészítéssel:

1. **M8:** a „három olyan szóét is” számát vesd össze a 11-12-i mérés szókörével (`naplok/F123_teljesseg_HAMART-001.tsv` proveniencia: strong=G1311+G1944+G2671+G5351+G5356+H0056+H0127+H0423+H0779+H2403+H2555+H6093+H6975+H7451+H7843). Ha a kóc (H6975) önállóan szerepelt, és a lapon nem lánc-szóként áll → „négy”, és a magában álló tövis is a felsorolásba; ha a szópár részeként számít → marad a három. Az átadó előzetes olvasata (nem ellenőrizve, az utód döntse el és írja a jelentésbe egy sorban): a H1863 (dardar) nincs a szókörben, a kóc tehát a szópár keresőszavaként áll benne; a lap 1.2 pontja a kócot a motívum szavai között sorolja, ezért marad a „három”.
2. **M13 (Mt 7:16, `adat/jeloltek.tsv` 783. sor):** a záró mondat cserélendő: „A kritérium szava nélkül a versek nem tartoznak a motívumba.” → „A láncra való visszautalás nélkül a vers nem tartozik a motívumba.” A záró mondat nem generált: a sor indokában áll; a `vizsgalt.indoklas_bontas` csak az „A felhasználó döntése (…) szerint blokk-kizárás.” mondatot vágja le (`_SZERKESZTOI_ZARO_RX`), tehát soronként cserélhető. Az „ezek nem a lánc szavai” fordulat kimarad (az integrátor elfogadta).

## A beírás módja (technikai)

- **B76 (`adat/olvasoi_indoklasok.tsv`):** oszlopok `id, indoklas_hash, olvasoi_indoklas, proveniencia, dontes_ref`. A kulcs a lapra kerülő rész hash-e: `lapgen.bemenet.olvasoi_indok.lathato_reszek()` és `indok_hash()`; blokksornál a „Összesítő sor N versre (…): ” eleje és a szerkesztői záró mondat nélkül. A hash-eket kiíró szkript: `~/.pardes/proza_s1_hashek.py` (`.venv/bin/python`-nal). Két meglévő sor módosul (0d526a2af112, 4753114e192c), új sorok: TEREMT 4 (bcfd3770dec0, b916ea0cb8dc, 3c098e61bebb, eb65eec728b6), HAMART 6 (bea46dd5b2e3 ra, 597559f31e6d álá, 60b97f63703d ával, 23230d3e60d2 kóc, 42e46855a1c5 Jób 16:18/31:38, 099514cdd0aa tövis-kép). `dontes_ref`: DT-F273a. A betöltő kapuja árva hash-re és belső szóra megáll.
- **A döntésnapló helyesbítése (M12, M13):** a döntés marad; az új indok után „ | helyesbítve: F273 (DT-F273a/b, 2026-12-07; manual); a régi indok: „…”” — az első „ | ” utáni rész nem kerül a lapra. Az M12 új indokai a „tematikus párhuzam” mintán át a 92-es okcsoportba sorolnak (`adat/elutasitasi_okok.tsv`); ha a generálás „be nem sorolható indoklás”-sal megáll, a szöveg mintája a hiba. A M12 sorai: 383 (Jób 1:21), 388 (Zsolt 90:3), 387 (Zsolt 104:2).
- **Kézi adatmezők:** `elofordulasok.tsv` HAMART-001 Jel 19:2 `kapcsolodas` (M2); `kapcsolatok.tsv` 61. és 87. sor `funkcio` (M3; az `indoklas` végére proveniencia-toldás); `kiadasok.tsv` ISTENTISZT-001 1. kiadás `valtozas` (M10). TSV-t `split('\t')`-tel, írás előtt sorösszevetéssel (CLAUDE.md).
- **Forrás:** `motivumok/TEREMT-001.md` 17. sor (M11), `motivumok/HAMART-001.md` 59. sor (M7), 139. sor (M8 három helye) és a 143. proveniencia-sor (a 11-12-i mérés: strong n=1392, ts=2026-11-12T18:20Z; szótár n=1073), `motivumok/ISTENTISZT-001.md` 61. sor (M9). Mindhárom forrás elejére egy `【NAPLO: F273 …】` sor (claude-opus-5-5 helyett az utód tényleges modellneve). Az átadó mindhárom forrást végigolvasta; az utódnak is végig kell olvasnia, mielőtt belenyúl (CLAUDE.md „Rétegek”).

## Mérés és kapuk

- Újragenerálás: `python eszkozok/gepsor.py futtat --kizarolagos --leiras "F273 javított" -- /home/biblialex/Bible-Study/.venv/bin/python eszkozok/lapgen_gyors_proba.py --kimenet ~/.pardes/proza_s1_uj --tsv ~/.pardes/proza_s1_uj_talalat.tsv` (kb. 2 perc). Az alap kapuszáma: 29/109/41 (TEREMT/HAMART/ISTENTISZT; `~/.pardes/proza_s1_alap.log`); a javítás után ez nem nőhet.
- A 23 hely mérése: `python ~/.pardes/proza_s1_meres.py ~/.pardes/proza_s1_uj` (az alapon: mind 1/1, a tehómé 6/6). A jelentés első sora: hány hely tűnt el a 23-ból.
- Lapon nézni: a HAMART 1.3 „mező füve” csoport 6 → 3 vers, a „csak tematikus párhuzam” csoport +3; a Mt 7:16 új indoka; a 6. szakasz tövis-kép lábjegyzete (a B76 ott is hat-e: ha nem, az generátoros ok, a jelentésbe).
- Ténymérések szkriptje: `~/.pardes/proza_s1_tenyek.py` (Jel 11:18 igéje, a tövis–bogáncs pár az ÚSZ-ben, az adámá 12 verse, a három zsoltár/Jób-vers szavai).

## A jelentésbe (a D3 bekezdése — a generátoros ok, nem javítandó)

A HAMART-001 lapján háromféle szólista áll: (1) a 4. szakasz áttekintő táblája („A motívumot 10 héber szó … hordozza”) az `adat/elofordulasok.tsv` `strong` mezőjéből épül, a tematikus helyek (gerinc_elem = `tematikus:…`) Strong-számaival együtt, így a ra‘ (1Móz 6:5), az álá (Ézs 24:5-6, Jer 23:10) és az ával (Hós 4:1-3, Jer 12:4) a motívum szavai közé kerül; (2) az 1.2 pont „A motívum szavai” felsorolása a kócot és a dardart is hozza, a ra‘-t, az álát és az ávalt nem; (3) a negatív kritérium (`adat/motivumok.tsv`) hat héber és három görög szót, a szópárokat külön. A modul a lapgen szótári szakasza (szocikkek) és a döntési út 1.2 pontja — a pontos fájlt az utód a `eszkozok/lapgen/TERKEP.md`-ből nevezze meg (újratérképezni tilos). Az M6 a próza felől oldja az ellentmondást. Az integrátor adja tovább a gazdának.

## Egyéb leletek a jelentésbe (nem javítva, egy sorral)

- A HAMART Módszertan „Két szó, amely kikerült” bekezdése 573 ra‘-verset mond, a lap ra‘-blokkja 571-et (S2-szintű, a próza más bekezdése; a szerkesztőre/integrátorra).
- Az `adat/nyilt_angol.tsv` a Jób 16:18/31:38 régi indokának angol alakját hordozza (f84f1082f6543409); a B76-csere után elavulhat.
- A 9 verses „tövis|G0173” blokk lapi képviselője a Mt 7:16, „(l) A motívum saját szava a versekben nem áll” lábjegyzettel; marad (az ἄκανθα egymagában nem a motívum szava).

## Zárás

Jelentés: `naplok/F273_jelentes.md` (`BRIEF_SABLON.md` „Jelentés”). Független ellenőr egyszer (szint: teljes, legfeljebb 2 javítókör). `python eszkozok/ellenorzes/elojavit.py --ir` minden commit előtt; push és PR a `push_elott.py` 0 HIBA-ja után; a PR-ban a lapon látott mondatokat az integrátor még egyszer nézi; merge az integrátoré.
