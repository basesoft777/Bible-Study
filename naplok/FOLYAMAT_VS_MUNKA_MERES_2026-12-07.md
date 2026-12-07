# Folyamat vagy munka? A 12-05-i keret-hét mérése, 2026-12-07

**Lelet: a keretből munka 40,8%, folyamat 39,9% (a maradék 19,3% kétes: felmérés, olvasóterv, próbalap-átolvasás; ha ez mind munka, a munka 60,1%, ha mind folyamat, a folyamat 59,2%); a gépsor-várakozás 12-05 óta 498,9 perc (helyi 72,1 + VPS 426,8), ebből a generátor-gazdára legalább 360,9 perc (72%), legfeljebb 426,8 (86%).**

A szerkesztő kérdése szó szerint: „kellene mérés a folymat több vagy a munka?”

*Proveniencia:* `scope=keret-hét 2026-12-05 (szombat) – 12-07, 501,5 egység, 39 session (üzenet-azonosító szerint deduplikálva helyi + VPS átiratból), kalibráció nélkül: csak arány; gepsor.py naplo 12-05 óta, helyi 99 + VPS 230 sor | forras=eszkozok/keret_meres.py (helyi és VPS futás), saját session-szintű kimenet a scratchpadből (osszesit sessionok + az első `git commit` időpontja), eszkozok/gepsor.py naplo (helyi és VPS), a besorolás a session címe szerinti kézi szabály | ts=2026-12-07`

## 1. Keret

| csoport | egység | arány | session | tartalom |
|---|---|---|---|---|
| Munka | 204,8 | 40,8% | 12 | két generátor-gazda (tervező, VPS; 137,4 egység, az almunkásaikkal együtt), F273 prózai S1 (2), próbalapok S1, F275 (2), Z16 gazda 7–10, F0.81 |
| Folyamat | 200,1 | 39,9% | 19 | 14 „Integrátor-csere” (181,7 egység), „Folyamatjavítások”, „Folyamat: koordináció”, merge-szkript, két takarítás |
| Kétes | 96,7 | 19,3% | 8 | Z19 próbalap-átolvasás 32,8 (ellenőrző olvasás, nem ír); „A pluszunk” héber-görög felmérés 18,3 és „A teljes plusz” adatkártya-felmérés 11,0 (felmérés + tábla); olvasóterv F268 22,5 (terv, döntéstábla); KJV Strong-felmérés 7,4; statikus olvasó mockup 4,7 |

Az integrátor-cserék önmagukban: 181,7 egység, 36,2% (14 session). A 11-28-i hétre mért 35,6% ugyanide esett.

## 2. A cserék betanulása (a munka-sessionök első commitja előtti költség)

- **Mért:** a 12 munka-session közül 10-nél van commit; az első commit előtti egység összesen 39,0 (a munka 19,0%-a, a teljes keret 7,8%). Ebbe az olvasás mellett az első valódi munka is beleszámít, ezért felső korlát a betanulásra.
- **Becslés:** 12 session x 64 ezer token; a 300 ezer tokenes cserék (14 db) átlaga 13,0 egység, tehát kb. 2,8 egység/64 ezer token, vagyis kb. 34 egység (a keret 7%-a). **Ez becslés**, nem mérés; a két érték egybevág.
- Az integrátor-cserék saját betanulása (első commit előtt): 1,0–5,8 egység cserénként, összesen 25,0 egység (mért, 14 session közül 13-nál).

## 3. Gépsor-várakozás (gepsor.py naplo, 2026-12-05T08:44-től 12-07T13:51-ig)

| gép | sor | várt perc | futott perc | megjegyzés |
|---|---|---|---|---|
| helyi | 99 | 72,1 | 308,8 | csak push_elott kapuk |
| VPS | 230 | 426,8 | 1099,4 | 100,0 push_elott kapu, 326,8 gazda-feladat (Z16, lapgen-tesztek, F274, F264/F265/F258 PR 1027) |
| összesen | 329 | 498,9 | 1408,2 | |

- Generátor-gazdára kulcsszó szerint (Z16, Z19, lapgen, F27x, ANTROP, TEREMT, alaplap, gazda, S1) legalább **360,9 perc**; a VPS-en csak gazda- és S1-munka fut, így a felső korlát a VPS egésze, **426,8 perc**.
- Egyetlen tétel a VPS-en a „F264/F265/F258 PR 1027 teljes kapu (hátul)”: 58,6 perc várakozás.

## 4. Ami nem mérhető

- A keret egysége kalibráció nélküli (a heti szorzó nincs), így százalék a heti keretből nem adható, csak arány; az arány a 11-28-i hétével azonos módszerű.
- A sávok szerinti besorolás (a `keret_meres.py` 68,6%-ot „ISMERETLEN” sávba tett) a session címeiből történt; a gazda-sessionök az almunkásaikkal együtt vannak számolva (a VPS-átirat a szülő-session alatt tartja a subagent-üzeneteket), ezért 39 session van a 81 átirat-fájl helyett.
- A betanulás határa (olvasás és az első munka) nem választható szét; a 64 ezer tokenes érték becslés.
- A várakozás okát (kinek a sorában állt) csak a leírás alapján lehet kiolvasni; 6 sorban a várt perc üres (nulla számolva); a helyi sorokban nincs session-azonosító.
- Hogy a szerkesztő várakozása (óra) mennyi, nem szerepel a naplókban.
