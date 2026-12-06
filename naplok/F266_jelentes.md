# F266 — a lapgenerátor mondatforrás-nyoma, gyors próbája, leltára és hibafajta-kapui (241 Z17–Z18): jelentés

**A szerkesztő szava:** „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” — a mért eredmény: a három lap minden látható karakterének (523 217) megvan a forrása (sablonkulcs, értékek, értékosztály, hívó, hely), a lap bájtra azonos (9/9 fájl a main-hez); egy parancs 106 mp alatt generálja és méri a három lapot, generálás nélkül 3 mp alatt; a hét hibafajta-kapu a három lapon 37 / 123 / 53 találattal bukik, mindegyik a hibás sablonkulcsot is megnevezi; a leltár 908 mondatfajtát és 757 várt, de meg nem jelenő tételt sorol.

*FELADATOK #266 · a #241 Z17–Z18 lépése · alap: DT1053, DT1064 (DT-F241rv), DT1065 (DT-F241mp), DT1067 (DT-F241kh), a szerkesztő döntései az integrátoron át · brief: `F266_MONDATNYOM_BRIEF.md` (befogadó PR #1031) · ág: `claude/f241-z17-mondatnyom` · gép: VPS · modell: claude-opus-5-5 tervez és ellenőriz, a kódot a `vegrehajto-sonnet` alágens írta (DT1064 (3)).*

## 1. A menet

**(A) Mondatforrás-nyom (Z17).** *scope=TEREMT-001, HAMART-001, ISTENTISZT-001 | forras=`eszkozok/general.py --cel lexikon2`, a main 053bbb51 és az ág b3dbd09a | ts=2026-12-06*
- A nyom a `sablon()`-ban keletkezik (a `Sablonok.__call__` is ide fut), a `proza()` és az `idezet()` is ad nyomot; a `Lathato` mellé kötött `(kezdet, vég, Hivas)` tartományok, az egyenlőségbe nem számítanak. A beágyazott sablon határa az `_osszevon` után is megmarad (a külső modellek javaslata szerint a hívásnál, a végső pozíció a lapíróban).
- A lapot utólag átíró három lépés a nyomot is eltolja: a `mondatzaro` pontja, az `_idezet_vedve` visszaperjele, a tábla-oszlopbeli ismétlés jegyzetbe költöztetése (`athelyezett`, `vagott` jel). A lapra nem került hívás a nyomfájlban `nincs_lapon` jellel áll.
- A nyomfájl a lap mellé kerül (`<ID>_nyom.tsv`: `hivas`, `hely`, `fajta` sorok); a `nyom.olvas` a lapot és a nyomot visszaolvassa, elavult nyomnál hibát ad.
- Mérés: a három lap mindkét nézete és az olvasási napló bájtra azonos (cmp, 9/9; a main 053bbb51-en és a rebase után a 2346aaca-n generálthoz is). Hívás 4 772 / 14 456 / 6 076, ebből a lapra nem került 1 072 / 2 246 / 1 149; `vagott` 88 / 637 / 143, `athelyezett` 10 / 192 / 55; a nyomfájl 1,35 / 4,27 / 1,80 MB; a generálás ideje nem nőtt (43,4 / 53,2 / 47,0 s; alap 47,4 / 53,1 / 46,6 s).

**Gyors próba (DT1064 (2)).** *scope=a három lap | forras=`eszkozok/lapgen_gyors_proba.py --osszevet ~/jegyzetek/f266/alap2` (a 2346aaca munkafájából generált alapvonal) | ts=2026-12-06*
- Egy folyamatban, a gép sorában: összidő 106,2 mp (a sorral 1 p 48 mp); laponként kb. 31–40 mp generálás, a kapuk 0,4–0,8 mp. Generálás nélkül (`--csak-kapu`) 2,7 mp. A próba kizárólagosan fut (technikai döntés: a lapgen-tesztsor 14,7 GB-os csúcsa mellett a gépet swapba vinné).

**(B) Hibafajta-kapuk.** *scope=a három lap mindkét nézete | forras=`lapgen/hibafajta.py`, `~/.pardes/gyors_proba/talalatok.tsv` | ts=2026-12-06*

| fajta | TEREMT-001 | HAMART-001 | ISTENTISZT-001 |
|---|---|---|---|
| SZAMKEZDET (a Z16 kapuja a tábla mondatszerű celláira is) | 1 | 1 | 1 |
| NEVELO_SZAM („A 1.2. pontban”, „mind a 575 verse”) | 1 | 3 | 3 |
| NAGYBETU_NEVELO | 0 | 0 | 0 |
| STRONG_SZO (a 3. szakasz „a H… szót fordítja” cellái) | 0 | 65 | 0 |
| ISMETLES | 12 | 27 | 15 |
| SZAM_EGYEZTETES („száma 1; közülük 0”, „1 vers, mind”) | 3 | 5 | 10 |
| ALLITAS_SZAM („minden”, „csak” szám nélkül; az integrátor kiegészítése) | 20 | 22 | 24 |
| összesen | 37 | 123 | 53 |

A kapuk listát adnak, a generálásba nincsenek bekötve (a mai lapokon bukniuk kell; a javítás a Z20). A zajt a gazda a lapon nézte és öt körben szűkíttette (a sablonszövegben álló cellahatár, a zárójeles részszám, az ezres tagolás, a félkövér alcím, a tagadott állítás, a százalékos paraméter); a „nagybetűs névelő” így a három lapon 0, a tesztpéldákon fog. Vakfolt: az `ALLITAS_SZAM` a `tobb` osztályú számnál nem tudja, hogy az állítás a számra igaz-e. Tesztek: `teszt_hibafajta` 38 (fajtánként ismert rossz és jó példa).

**Leltár (Z18).** *scope=a három lap | forras=`eszkozok/lapgen_leltar.py`, a gyors próba nyomfájljai, `adat/lapgen_sablonok.tsv` | ts=2026-12-06*
- `naplok/F266_leltar.md` (olvasói), `.tsv` (gépi), `_hiany.tsv`: 908 mondatfajta (sablonkulcs × értékosztály), 800 sablonkulcs a lapokon (a táblában 1103); a lapon álló sablon-előfordulás 2 504 / 8 860 / 3 345.
- Várt, de meg nem jelenő: (a) 300 kulcsot egyik lap sem hívott; (b) 3 kulcs meghívott, de lapra nem került (`s9.osz.forditas.*`); (c) 454 számos vagy listás paraméter, amelynek valamely osztálya (0 / 1 / több) egyik lapon sem fordult elő — ezek a Z20 egy-, több- és nullaelemes változatainak jelöltjei.
- Lefedettség (DT1065 mércéje): 523 217 látható karakterből 0 nyom nélküli.

## Code-review

`/code-review high` az `origin/main...HEAD`-en (a 0ba19e8f fejen), 5 lelet, mind javítva (7d246587):
1. (fontos) a lista típusjele (`lista(<elemtípus>)`) a kapukban nem számított számos paraméternek — javítva, előtag szerint;
2. (fontos) a leltár (c) listája ugyanezért kihagyta a listákat — javítva (301 → 454 sor);
3. (fontos) az `ALLITAS_SZAM` csak a legbelső sablontartományt nézte, a beágyazott névsablon hamis „nincs szám”-ot adott — javítva, kifelé keres;
4. (apró) a gyors próba a generálás kapuhibáján összeomlott — javítva, bukott lapként jelenti;
5. (apró, CLAUDE.md) a könyvtármodul importkor átállította a stdout-ot — javítva, a wrapper kikerült a `hibafajta.py`-ból.

## Zárás

- Kész: a nyom (A), a gyors próba, a hét kapu (B), a leltár; a lap bájtra azonos; a modultérkép újragenerálva (E46).
- Tesztek: `teszt_nyom` 25, `teszt_hibafajta` 38, `teszt_lapgen_leltar` 6, `teszt_szoveg` 20, `teszt_munkaszo` 24 zöld; a teljes push előtti kapu (benne a lapgen-tesztsor) eredménye a PR-ban.
- Nyitott, a Z20-ba (az integrátor tervsorai szerint): a kapuk találatainak javítása hibafajtánként; a Z20a–c sorok (a Z16-ból maradt (2) csomag, a túlterhelt sablon kettébontása, a jóváhagyás kötése) a Z20 tervezésénél kerülnek a briefbe.
- Tartalmi kérdés az integrátornak: a #1031 két jóváhagyandó pontja (a szerkesztő szava és a mérce vakfoltja), a brief fejlécében.
