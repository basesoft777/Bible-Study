# F241-KI16.7: a #1355 adatsorai a gyűjtőág és a három lista mellett (frissítés, írás nélkül)

**Javítva, 2026-12-26 (D115):** a „döntést kérő helyek” közül a H6975 sz3 és a H8034 sz8 két tanúval eldőlt, a 32:9 → 32:29 csere kimarad (D94). Az írandó szöveg: `naplok/KI16_7_ELOKESZITES/csere/ki16_7.tsv`; a menet: `naplok/KI16_7_ELOKESZITES/FOPROBA_BEIRAS.md`.

**Mért lelet:** a #1355 150 adatsorából 1 már kész a gyűjtőágon (a), 14-et az A/B/C lista elvégez (b), 44 még kell (c), 90 tárgytalan (d), 1 ellentmond (e).

scope=a #1355 (6050369ec..8efb1a9b5) adat/ adatsorai | forras=gyűjtőág 894f6db08; A=claude/f241-ki23-3-szal cb1f5a418, B=claude/f241-ki23-4-szal bcd4d4146, C=claude/f241-ki23-5-szal cae4241b7; konkordancia/TAHOT_kivonat.tsv | modell=claude-sonnet-5-6 | ts=2026-12-26

Soronkénti tábla: `naplok/KI16_7_ELOKESZITES/KI16_7_1355_besorolas.tsv`. Az előző előkészítés (`naplok/KI16_7_ELOKESZITES/`) változatlanul érvényes a Károli-hálóra; a 20 tartalmi sor átvitelét (`pr1355_atvitel.tsv`) a 894f6db08 fejen újra ellenőriztem: a 17 régi sor bájtra egyezik, a 3 új sor nincs a gyűjtőágon.

| Csoport | a | b | c | d | e |
|---|---|---|---|---|---|
| BDB-javítósorok (34) | 1 | 12 | 20 | 0 | 1 |
| vers_jelentés (2) és magyar BDB/Thayer javítósor (4) | 0 | 2 | 4 | 0 | 0 |
| jelöltek, okok, sablonok, névtábla, kódkönyv (20) | 0 | 0 | 20 | 0 | 0 |
| javítósor-okok, kivételek, mérési sorok (90) | 0 | 0 | 0 | 90 | 0 |

## (e) és a döntést kérő helyek
- **H6975 sz3 (e):** a C lista „gyenge: a vers a mait” ítélettel hagyja, a #1355 megcseréli „קוֺצִים בְּאֵשׁ”-t. A TAHOT (Zsolt 118:12) szerint „כְּאֵשׁ קוֹצִים”: a #1355 sorrendje jó, de a ב mindkét változatban hibás (כ kell).
- **H8034 sz8 hosszú futam (c):** a #1355 új szövege kétes; a 2Móz 20:24-ben „אַזְכִּיר אֶת שְׁמִי” áll, שָׁם nincs, a „מאת” hibás alak marad.
- **Három új sor** (elutasitasi_okok 127, névtábla, kódkönyv): a tartás („új kézi sor és kivételsor nem kerülhet be”) rájuk vonatkozik-e.
- **ÚSZ-ONOMA kivétel** (d a tartás miatt): szerkesztői döntést (1.2 A) kódol; nélküle az ok 1 marad.
- Külön hibák, amelyeket a #1355 sem javít: H2555 „וִיפֵהַ” (Zsolt 27:12: וִיפֵחַ); H7451 sz14 „רע” qamaca a C lista után hiányzik; a Thayer G2671 angol cellája és „teljes” magyar cellája.

## A beírás sorrendje és korlátok
- A (c) sorok az A, B, C lista **után** írandók (a B és C sorok cella-hash-hez kötöttek). A H8034 32:9 → 32:29 HU cella két #1355-sorban is szerepel: egyszer írandó.
- A javított helyek `adat/bdb_forras_jelolt.tsv` jelölt sorai elavulnak; a `bdb_vers_jelentes.tsv` és a `bdb_szakasz_hu.tsv` újragenerálandó.
- A H8034 sz8 és sz9 magyar szakaszcellája üres a `bdb_szakasz_hu.tsv`-ben; a magyar cél ezért a `forditasok.tsv` „teljes” cellája.
- A cseresorokat a gyűjtőág celláira egyszerű szövegcserével próbáltam, nem a beolvasztóval; a C lista alapja e303e18a7. Lapgenerálás és teljes kapu nem futott.
- A #1355 kódja (`forras_javit.py`, `bdb_rovidites.py`) a gyűjtőágon archívumban van; átviendő még a `dontesek/uj/f241-ki16-7-adat.md` és a `teszt_f280_g1.py` várt szövege.
- Ha a B lista új fejet kap, a 37–38. sort kell újra nézni.
