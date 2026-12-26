# KI16.7 — futólap a főpróba beírásához (2026-12-26)

**Mért lelet:** a szótári cserelista 47 cseréje (22 cella) a próbán hiánytalanul beíródott: elutasított 0, nem talált 0. A #1355 20 sora mind beírható, és velük 4 átsorolási sor. Az `ellenoriz.py` a 99f624faf-on 0 hibát ad. **A D94 megjegyzése a lapon hamis számot adna, ha a kód nem változik (lent, 1. pont).**

*scope=naplok/KI16_7_ELOKESZITES/ listái | forras=eldobható klón: 99f624faf + B b72d64789, C 381f9bd0e, KI23.7 142d2655b listái (31 194 csere, szövegcserével); `beolvaszt.py` éles menete a klónon | modell=claude-opus-5-6 | ts=2026-12-26*

## Előfeltétel
- A B, a C és a KI23.7 mind a négy listája beírva és commitolva; a `D:/pardes_tanu/bdb/api` elérhető (máshol: `PARDES_TANU_BDB`).
- **A KI24.2 listája** (`claude/f241-ki24-2-elokeszites`, `javitas/lista.tsv`) a #1355 ugyanezen helyeit is tartalmazza: a kettő közül csak az egyik írható be.

## Parancsok, sorrendben
1. **Fájlok átvitele:**
   `git checkout origin/claude/f241-ki16-7-elokeszites -- naplok/KI16_7_ELOKESZITES naplok/KI16_meres/KI16_7_1355_besorolas.tsv dontesek/uj/f241-ki16-7-elokeszites.md`
   `git checkout origin/claude/f241-ki16-7-adat -- dontesek/uj/f241-ki16-7-adat.md` (DT-F241ksa–ksj; a ksj-t a DT-F241kelod módosítja)
   A `naplok/KI16_meres/` alatti fájl változására a lapszintű hibaszám kapuja (E56) újramérést kér; a zárómérésnél ez úgyis fut.
2. **A lista friss-e:** `python naplok/KI16_7_ELOKESZITES/csere_keszit.py --gyoker .`, majd `git diff --exit-code naplok/KI16_7_ELOKESZITES/csere/`. Várt: „csere: 47 | 36 + 2 + 1 + 8 | cella: 22”, eltérés nincs. Ha egy régi alak nem pontosan egyszer áll, a szkript név szerint megáll.
3. **Szótári próba:** `python eszkozok/beolvaszto/beolvaszt.py beolvaszt naplok/KI16_7_ELOKESZITES/csere/ki16_7.tsv --lanc ki16_7` (kb. 1 perc). Várt: csere 47, változott cella 22, elutasított 0.
4. **Szótári beírás:** ugyanez `--ir` kapcsolóval; commit a naplóval (`naplok/BEOLVASZTAS/ki16_7/naplo.tsv`) együtt.
5. **Kizárások, ellenőrzés írás előtt:** `python naplok/KI16_7_ELOKESZITES/ellenoriz.py`. Várt: hiba 0, jelzés 3. Beírás után szükségszerűen hibát ad.
6. **A Károli-háló** (`csere.tsv`, `okok_csere.tsv`, `blokk_csere.tsv`, `arva_olvasoi_indoklasok.tsv`) egy commitban, az `ATADO.md` táblája szerint. Kész beíró szkript nincs. A sorszámok a 99f624faf-ra jók: **a 7. pont előtt** írandó, mert az új sort szúr az `elutasitasi_okok.tsv`-be. Várt: 89 csere, 54 új, 5 törölt sor; 2 minta; 504 blokk-csere és 23 törlés; 74 árva sor törlése.
7. **A #1355 sorai:** `python naplok/KI16_7_ELOKESZITES/beir_1355.py`, majd `--ir`. A teljes régi sor szerint illeszt, sorszám szerint soha. Várt: csere 21, új sor 3, hiba 0.
8. **Teszt várt szövege:** `eszkozok/lapgen/tesztek/teszt_f280_g1.py` 278. sora: `git diff 6050369ec 8efb1a9b5 -- eszkozok/lapgen/tesztek/teszt_f280_g1.py | git apply`.

## Utána újragenerálandó
- `python eszkozok/bdb_jelolt/hu_illeszt.py --ts <nap>` (magyar szakasztábla), majd `python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts <nap>` (versenkénti tábla). A hét érintett héber szón mérve ez a lista a versenkénti tábla egyetlen vers-sorát sem változtatja; ott minden eltérés a C listáé és az átváltásé.
- `beolvaszt.py utomeres` és `visszajatszas` a `ki16_7` naplóval együtt; a lapok a végén.

## A szótári lista darabszámai
| Csoport | Csere | Megjegyzés |
|---|---|---|
| a #1355 14 héber helye, angol és magyar cella | 36 | 28 volna; az 5., 8., 16., 19. sor két lépésben megy (előbb a rend, aztán a betű), mert egyben a beolvasztó régi-alak próbája elutasítja |
| Thayer G2671 (D93) | 2 | a D93 szövegével, szó szerint |
| H8034 megjegyzése (D94) | 1 | a 2., 36., 40. sor helyett; az angol cella nem változik |
| a két lap ismert helyei | 8 | H2403: „מפני ח׳” (Zsolt 38:4), „Jób 13:23 (a versben kétszer)”, „Zsolt 51:4”; H7121: „1Kir 1:9, 26”; mind angolul és magyarul |

## Az ISTENTISZT-001 1Móz 41:52 sora (M2) — beírható
A szerkesztő, 2026-12-26: „Igen, mehet az új szöveg” (DT-F241kelod). A 133., 134., 146–148. sor a `pr1355_atvitel.tsv`-ben `atviheto`. Vele megy a **Zsolt 80:19** átsorolása a 2Móz 31:2 csoportjába (DT-F241keloe):

| Hely | Volt | Lesz |
|---|---|---|
| `adat/jeloltek.tsv`, 1Móz 41:52 (két helyen a sorban) | 21 vers | 20 vers |
| `adat/jeloltek.tsv`, 2Móz 31:2 (két helyen a sorban) | 12 vers | 13 vers |
| `naplok/F123_teljesseg_ISTENTISZT-001_blokkok.tsv`, Zsolt 80:19 | kulon_kontextus | besem_JHVH_nelkul |
| `naplok/F123_teljesseg_ISTENTISZT-001.md`, 2. szakasz táblája | 12; 21 | 13; 20 |

A hat blokk együtt 470 vers marad; az `ellenoriz.py` méri. A `naplok/F123_ISTTELJ_meres.py` újrafuttatása a gépi osztályt írná vissza, ezért ne fusson. A `naplok/F194_teljesseg_ISTENTISZT-001*` (20 és 11 vers) külön, korábbi mérés, nem változik. A `nyilt_angol.tsv` két angol sora (21, ill. 12 vers) már a mai magyar szövegre sem szól (elavult `forras_hash`); az angol szöveg külön munka.

## Nyitva, név szerint — kódsor kell, nem adat
1. **H8034, a D94 megjegyzése.** Az adatba a szerkesztő szövege kerül. A KI23.7 héber–Károli átváltása (D80) viszont a megjegyzés számait is átírja, és a lapon ez állna: „1Móz 32:8 (héber számozás: 32:9) [helyesen 32:27 (héber számozás: 32:28); a héber számozásban 32:28 (héber számozás: 32:29)]”. Ez hamis. Javaslat: az `atvaltott()` függvény (`eszkozok/lexikon_general.py` és `eszkozok/lapgen/bemenet/kartya.py`, a KI23.7 foltja után) a `[helyesen …]` zárójelben álló számot is hagyja békén: `or re.search(r'\[helyesen [^\]]*$', szoveg[max(0, m.start() - 60):m.start()])`. A `lexikon_general.py` függvényén próbálva: „1Móz 32:8 (héber számozás: 32:9) [helyesen 32:28; a héber számozásban 32:29]”. **E nélkül a D94 cseréje ne kerüljön lapra.**
2. **H2555, 1Krón 12:17.** Mindkét cella ma is 12:17, ezért csere nincs. A BDB itt a Károlival egyező számot írja (a Sefaria is 12:17; a חָמָס a TAHOT-ban és a „gonoszság” a Károliban a 12:17-ben áll), az átváltás mégis 12:16-ot tesz a lapra. Javaslat: egy sor a KI23.7 kivételtáblájába (`bdb_vers_jelentes.py`, `KAROLI_SZAMU_HELY`): `('H2555', '1Krón 12:17'): 1`. Ugyanezt kérte a KI24.2 előkészítése is; a próbája itt nem futott.
3. **H0127, רֶמֶס → רֶמֶשׂ (22. sor):** a listán van, a DT-F241ksc döntése szerint. A Sefaria BDB-szövege is רֶמֶס-t ír, tehát a szótár saját alakja lehet; tanúként `nem_dont` jelöléssel áll a sorban.
4. **ISTENTISZT-001, Ézs 40:26: nem került át**, a kizárt 1Móz 41:52-csoportban marad. A 2Móz 31:2 csoportjának indoka („a név után … névmási rag vagy más név”) rá nem igaz: a TAHOT-ban „לְכֻלָּם בְּשֵׁם יִקְרָא” áll, a „név” után sem rag, sem név. A mai csoportja felsorolása („elnevezés, »nevéről neveztetik« vagy külön mondatrész”) sem illik rá pontosan: „nevén szólítja”. Az Eszt 2:14 („בְּשֵׁם”, rag és név nélkül) ugyanilyen, és már most a 2Móz 31:2 csoportjában áll. Kapitányi döntés kell: az indok bővítése, vagy marad.
5. **H8034 sz9, Ámós 4:13:** csak a betű javul (צְבָאוֺת); a futam széthullott rendje és zárójele marad.
