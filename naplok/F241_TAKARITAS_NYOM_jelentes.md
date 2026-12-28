# F241 — az írásjel-takarítás nyoma és a két lap hat helye

**Mért lelet:** 1685 cella — ebből 986-ban utal valódi kiesésre a törölt írásjel (BDB 338, Thayer 648), 577-ben csak a héber írásirány csúsztatta el, 122 alakból nem dönthető el; a két kiadandó lap hat helyéből kettő valódi kiesés.

**Hibajavítás (ok):** 1; folt (kézi sor/kivétel): 0

`scope=minden magyar BDB- és Thayer-szakasz a javítótábla után, a gyűjtőág 33dca8599 tábláin | forras=naplok/F241_TAKARITAS_NYOM/meres.py → takaritas_meres.tsv; Sefaria-BDB (repón kívül) | ts=2026-12-25`

Gazda: claude-opus-5-6. Éles adattáblát nem írtam; a csere-sorok külön listában várnak az egyetlen íróra.

## 1. A takarítás nyoma
- A generálás a lap mellé `<ID>_takaritas.tsv` fájlt ír: szó, szótár, szakasz, ok, a törölt jel, ami maradt, és a környezet két oldalról. A futás kiírja a darabszámot okonként.
- **Öt ok:** `kieses` (üres zárójel, magában álló vagy szóközzel elválasztott kettőzés), `irasirany` (héber szóra tapadó „,,”, „,)”, „;;”), `eldontetlen` (nem héber szóra tapadó jel), `szokoz`, `jel` (kódjel, kapcsos hasábjel).
- **A lap szövege nem változik:** a HAMART-001 és az ISTENTISZT-001 lapja és melléklete az alappal bájtra azonos (hash-ek: 7. pont). A régi és az új takarítás 105 266 bekezdésen (minden cella, irányjellel és anélkül) betűre azonos; 1244 helyen mindkettő ugyanazzal a hibával áll meg.
- **A két lapon** a nyom 2 kiesésre utaló törlést mutat (G1941 5. pont, H8034 fej), mindkettőt az ISTENTISZT-lapon; a HAMART-lapon egyet sem.
- **A nyom hiánytalan:** a törlésekből mind az 1685 cella takarított szövege előáll.
- **Az `irasirany` osztály igazolása** a `BDB.lexicon` helyes sorrendű szövegén: 667 törlésből 592 hely vethető össze, ebből 564 igazolt, 2 ellenpélda (H6798, H8638: ott a tanúban is üres hely áll), a többi géppel nem dőlt el.

| | kiesés | írásirány | eldöntetlen | összesen |
|---|---|---|---|---|
| BDB-cella | 338 | 577 | 92 | 1007 |
| Thayer-cella | 648 | 0 | 30 | 678 |

- **Két cella (H6817/9, H7613/6) írásirány, nem kiesés** (a független ellenőr lelete): a Sefariában ugyanaz a héber szósor fordított rendben, hiány nélkül áll. A „, )” alakból ez nem látszik, ezért a mérőszkript a héber szósor utáni ilyen helyeket a Sefariával veti össze; a 359 BDB-kiesés-törlésből csak ez a kettő változott. A lap melletti `<ID>_takaritas.tsv` továbbra is csak az alakot nézi, tehát e két szónál „kieses”-t írna; a két lapon nincsenek.
- A javítás előtti 988 kiesés-cellából (a listás bontás nem futott újra; a két fenti cella a C nyitott listáján, a `jel_nyitott.tsv`-ben áll) a két futó szál csere-listáin 144 áll (BDB 105, Thayer 39), nyitott listáikon 226 (BDB); **609 Thayer- és 9 BDB-cella egyik listán sincs**.

## 2. A két lap hat helye
Tanúk: `DictBDB.json` (a tábla forrása), `BDB.lexicon` és a Sefaria BDB-szövege; a Thayerhez csak a `Thayer.lexicon`, amelyből a tábla is készült.

| Hely | Valódi kiesés? | Mi történt | Teendő |
|---|---|---|---|
| G1941 sz7 | igen | „(Jóel 2:32-ből ())”: a nyers Thayerben is üres a zárójel. Valószínűleg a héber versszám (3:5) állt benne: a Thayer mind a 12 ilyen helye a Jóel 2:28–32-re mutat, ahol a héber számozás eltér. Szövegtanú nincs, ezért nem pótolható | **átadva a B listának** (a kapitány döntése, 2026-12-25): a Jóel 2:28–32 mind a 12 üres zárójele „([…])” jelet kap ott |
| H8034/2 | igen | két szír szó (Sefaria: ܫܶܡ, ܫܡܳܐ) a „(Kö 512), , ,” helyén; ugyanitt a „שֵׁם,,” csak írásirány | a C láncé (KI23.7, `kieses_jel.tsv`, angol és magyar) |
| H7121/15 | nem | a vessző a két héber szó közül csúszott a végére: helyesen „אָמַר, לֵאמֹר” (`BDB.lexicon`, Sefaria) | a C nyitott listáján; jel nem kell |
| H8034/7 | nem | négytagú héber felsorolás fordított sorrendben, az első vessző a végén: „הִלֵּל, הִזְכִּיר, הוֹדָה, בֵּרַךְ, stb.” (Sefaria) | a C nyitott listáján; jel nem kell |
| H2403/15 | nem | „8:16-17, 9:10-11,)”: a két tanúban „8:16, 17; 9:10, 11)”; igehely nem hiányzik, a vessző fölösleges | a C nyitott listáján; jel nem kell |
| H7451/9 | nem | „יטב טוב,)”: a tanúkban „טוב, יטב)” | a C nyitott listáján; jel nem kell |

**A H2403/15 és a H7451/9 a HAMART-lapon nem látszik:** mindkét szakasz összecsukva áll, a lap csak az első tagmondatát idézi. A kiadott lapon tehát csak az ISTENTISZT-lap négy helye érintett.

A magyar cellákban a kettőzés az angolból öröklődött: a „,)” alak a kapitány mintájában nem szerepelt, a H8034/7 angol megfelelője pedig a 9. sorban van: a „(see קרא 2c)” utalásnál hamis szakaszhatár vágja el az angolt, a magyar egyben maradt (a szakaszoló szál tárgya).

**Mi a többi üres zárójel?** A magyar Thayerben 357 van (a „(; )” alakkal 358): 129 újszövetségi igehely után, 115 név, felirat vagy görög szó után, 67 más ó- vagy deuterokanonikus igehely után, 28 írásjel után (ott maga a hivatkozás is hiányzik), 6 könyvnév nélküli szám után, 12 a Jóel 2:28–32 után (a G2586 sz2-ben „Jóel 2:30 nyomán ()”). A 12 Jóel-helyen kívüli 345-ből egy (G2225 sz5) áll a B listáján, a többi listán sincs. A Jóel-helyek névsora: `joel_ures_zarojel.tsv`.

`scope=minden magyar Thayer-szakasz a javítótábla után | forras=saját számlálás az üres zárójel előtti szövegen, adat/forditasok.tsv | ts=2026-12-25`

**A kiesett elemre nem csak a Jóelnél lehet következtetni** (a korábbi állítás téves volt, a független ellenőr lelete). Az angol Thayerben 136 üres zárójel áll közvetlenül igehely után, és **82-nek van kitöltött párja**: ugyanarra a versre a tábla más helyén a zárójelben ott a szám. A Jóel 12 helyének nincs ilyen párja.
- **Ján 1:38–50: 45 hely** (36 egyetlen vers után, szóközzel; ezt a 36-ot számolta az ellenőr, a többi 9 „1:50()” alakú, vagy felsorolás, tartomány végén áll). A kiesett szám mindig a következő versé; minden versnek van párja, az 1:50-nek is (G3173 sz2 „Joh 1:50(51)”):
  - 1:38 (39): G1320 sz4, G1320 sz7, G2059 sz4, G3306 sz7, G3739 sz12
  - 1:39 (40): G2064 sz2, G2064 sz5, G3306 sz7, G3708 sz4, G3844 sz11
  - 1:40 (41): G1520 sz4, G3708 sz5, G3844 sz6
  - 1:41 (42): G2147 sz5, G3323 sz2, G3778 sz6, G5547 sz3
  - 1:42 (43): G0920 sz2, G4074 sz2, G5207 sz4
  - 1:43 (44): G0190 sz3, G3004 sz35
  - 1:44 (45): G0575 sz17
  - 1:45 (46): G2501 sz7, G3482 sz2, G3551 sz4
  - 1:46 (47): G1510 sz62, G2064 sz5
  - 1:47 (48): G2396 sz3, G3004 sz36
  - 1:48 (49): G0611 sz6, G1097 sz7, G1097 sz12, G3004 sz12, G4159 sz5, G5376 sz4, G5455 sz5
  - 1:49 (50): G3482 sz2 („1:45-49 ()”)
  - 1:50 (51): G3173 sz7, G3708 sz4 (kétszer), G3708 sz5, G3754 sz14, G4100 sz5, G5270 sz2
- **Más vers: 37 hely**, köztük Fil 1:16–17, Jel 2:28, ApCsel 3:20, 2Kor 2:13, Mt 23:13, Mk 6:27. A teljes lista mind a 82 helyről, párral: `ures_zarojel_par.tsv` (`scope=minden Thayer-szakasz | forras=naplok/F241_TAKARITAS_NYOM/ures_zarojel.py | ts=2026-12-25`).
- A pár jelölt, nem javítás; a pótlás nem ennek az ágnak a feladata.

`scope=minden angol Thayer-szakasz, üres zárójel közvetlenül igehely után | forras=naplok/F241_TAKARITAS_NYOM/ures_zarojel.py, adat/thayer_szakaszok.tsv | ts=2026-12-25`

## 3. A csere-sorok próbája
`scope=eldobható klón, a gyűjtőág 43711bf17; a tanúkapu a 33dca8599 beolvasztójával is, azonos eredménnyel | forras=beolvaszt.py beolvaszt/hash, hibaok_szamlalo.py, folt_szamlalo.py, bdb_vers_jelentes.py, lapgen_gyors_proba.py | ts=2026-12-24`

| Sor | Tanúkapu | BDB-IRASJEL-MARADEK | THAYER-ZAROJEL-SZETES | Nyersjel-kapu | Olvasói kapu | A lapon |
|---|---|---|---|---|---|---|
| G1941 sz7 „[…]”, angol és magyar | **elutasítja**, két okból (lent) | 130 → 130 | 0 → 0 | nem jelez | nem jelez | „(Jóel 2:32-ből ([…]))”; a takarítás nem törli |
| H8034/2 (a C szál 2 sora) | a mai kapun **elutasítva**: az angol `egytanus` (a C saját kapufoltja engedi), a magyar `elavult` (a KI23.5 utáni cellára készült) | – | – | nem jelez a mai cellán | – | nem írtam be |
| H7121/20 és H2403/5 (4. pont, 4 sor) | elfogadva, 4 csere | 130 → 130 | 0 → 0 (a BDB-ZAROJEL is: 513 → 513) | nem jelez | nem jelez | H2403/5: a „Jób 14:23 (a Károli-fordításban nincs ilyen vers…)” helyén „Jób 13:23 (a versben kétszer)”; a H7121/20 a lapon nem látszik |

Az olvasói kapu eredménye a próbabeírt és a változatlan lapon azonos (HAMART 0, ISTENTISZT 10 bukás, mind régi). A két lapon a csere-sorokon, a C egy sorának hatásán (H0056) és a `ts`-jelölésen kívül más nem változott.

**Hamis riasztás, a kaput nem tompítottam:** a `kiesesjel` osztály a „[…]” jelet csak két írásjel közt („, ;”) engedi; az üres zárójelbe írt jelre „a jel nem két írásjel közti üres helyen áll”. Ezenkívül a lánc `atemelt_naplok.tsv` sora is hiányzik, ezért a G1941 sora csak a B szál listájával együtt, közös lenyomattal írható be. A szabály szűk bővítését (üres zárójel → „([…])”) a B szál foltsora végzi; a beolvasztóhoz nem nyúltam. A két sor „átadva a B listának” jellel áll: `atadva_b_lista_thayer_kiesesjel.tsv`.

**A „kiesett egy igehely” mondat:** a B szál 10. foltja minden „[…]” jeles Thayer-szócikk végére automatikusan kiírja. A G1941-nél a kiesett elem valószínűleg versszám, de tanú nem igazolja. A mondat ott csak a szerkesztő szavára maradjon.

## 4. A 11 kimaradt példahely
| Hely | Állapot | Tanú |
|---|---|---|
| H0056: 1Sám 3:26 | javul a C listájával → Ézs 3:26 (Károli 3:27) | Sefaria, Macula |
| H7843: Péld 57:1, 58:1, 59:1 | javul a C listájával → Zsolt 57:1, 58:1, 59:1 | Sefaria, Macula |
| H2416: Préd 5:17, 5:19 | javul a C átváltásával → Károli 5:18, 5:20 | verstábla (TAHOT, KJV-Strong); a szótárhely jó (`BDB.lexicon`) |
| H7451: Préd 5:12 (kétszer), 5:15 | javul a C átváltásával → Károli 5:13, 5:16 | ugyanaz; Sefaria is 5:12, 5:15 |
| H2403: Jób 14:23 | nem létező vers; helyesen „Jób 13:23 (kétszer)” | Sefaria „Jb 13:23(×2)”; a Maculában a szó kétszer áll |
| H7121: 1Kir 19:26 | nem létező vers; helyesen „1Kir 1:9, 26” | Sefaria „1 K 1:9, 26”; a szó a Macula és a TAHOT szerint mindkét versben áll |

- Az utolsó kettő a C csere-listáján nincs, csak a nyitott listáján, „eldöntetlen” jellel; ezekre készült a 4 csere-sor (`csere_bdb_igehely.tsv`).
- A C négy sorát próbamásolaton a versjelentésig követtem: mind a négy hely Károli-verset kap.
- **Korlát:** a saját két javításom a szótárszöveget javítja, a versjelentést nem. Ott egy hivatkozásból kettő (illetve kettőből egy) lesz, és a `tabla_hivatkozas_javit` csak azonos darabszámú szakaszt párosít. A két sor tovább „nem létező vers”, tehát a lap példahelyei közül továbbra is kimarad.
- **Sorrend:** a C listája ugyanezt a két magyar cellát is írja (H2403: 16, H7121: 20 sor), ezért a `cella_hash` a C beírása után elavul; a négy sort akkor újra kell hash-elni.

## 5. A két horgonnyal illesztett szakasz
- **H7451/8:** jó. Az angol és a magyar tagról tagra egyezik, a szakasz a 6. ponttal kezdődik, és a 7. előtt ér véget.
- **H8034/11:** jó a szakaszhatár és a fordítás. A héber idézet szórendje fordított („וגו מִבָּנִים …”), ezt a C listája javítja.

## 6. Javaslatok
- **A hibaokok-tábla állapota (a táblát nem módosítottam).** A mérés szintje kerüljön külön mezőbe (`szint`: `tabla` / `lap`), és a `kesz` csak azon a szinten szóljon. Az én mérésem szerint a táblában ma 344 „>” és 403 „[ET]” áll (a javítótábla után 342 és 0), és az olvasó kódja nem hivatkozik a javítótáblára.
  - THAYER-ZAROJEL-SZETES, THAYER-IDEZOJEL-ANGOL: `kesz` → „kész a lapon; a táblában nyitott, a B lista beírásáig”.
  - BDB-ROVIDITES-NYERS: marad `nyitott`, „a lapon 0”.
- **Kell-e a takarítás a szótári idézeten?** Az eredete az F178.4 (15f1e1927): a lapról kivett belső jelek üres zárójeleire készült. A lap saját szövegén maradjon. Az idézetben csak az írásirány okozta kettőzést és a szóközt rendezze; a `kieses` okú törlés kiadási módban álljon meg. A két lapon ehhez ma csak a G1941 sz7 és a H8034/2 jele hiányzik. A lapszöveget ettől nem változtattam.
- **Talált hiba, nem javítva (lapszöveg-döntés):** a „;)” → „)” szabály a görög kérdőjelet is törli, 8 helyen (BDB 4, Thayer 4; pl. G3767 sz4 „τί οὖν σύ;)”); a két lapon nincs ilyen. További 2 helyen (G5456 sz4, G0303 sz4) a görög szó utáni pontosvessző nem kérdőjel: mögötte elem esett ki. A helyek: `gorog_kerdojel.tsv` (`scope=minden magyar BDB- és Thayer-szakasz | forras=naplok/F241_TAKARITAS_NYOM/ures_zarojel.py | ts=2026-12-25`).

## 7. Futások
- **Zöld:** az új `TakaritasNyoma` 6 tesztje; a lapgen öt érintett tesztfájljának 139 tesztjéből 136 (2 kihagyva).
- **Bukik:** `teszt_bemenet` `test_a_mai_pillanatkepek_atmennek` (a várt 8 forrás helyett 7); a gyűjtőágon (33dca8599) ugyanígy bukik, nem ez az ág okozza
- **A próbalapok** a VPS-en készültek; a változatlan adatú lap ott és helyben bájtra azonos. A `lapgen_gyors_proba.py` HAMART 4 és ISTENTISZT 3 találata az alapon is megvan.
- **E2–E39:** egyetlen hiba az E56 F1 (elavult lapszintű mérés), várt.
- **A két lap az alapon (`33dca8599`) és a javítókör kódján (`7b23e3797`), helyben, a gépsorban** (2026-12-25); a `7b23e3797` óta a generátor és az adat nem változott. A lap, a kizárás-melléklet, a forrásnyom és az olvasási napló mindkét motívumnál bájtra azonos. A sha256 az alapon és az új fejen is:

| Lap | sha256 (alap = új fej) |
|---|---|
| `HAMART-001_TUDOMANYOS.md` | `6d5b256a6543b6de1dcb0648732de94e5a80140ea9fd58f6dc06de3612cd0864` |
| `ISTENTISZT-001_TUDOMANYOS.md` | `c57f2172a98db3d729df3a5e9465edfca71beba7653be63c895b8ac5dab40e1c` |

  Parancs mindkét munkafában, `PARDES_DATUM=2026-12-25` mellett, `python eszkozok/gepsor.py futtat --hatul --kizarolagos -- …` alatt: `python eszkozok/general.py --cel lexikon2 --id HAMART-001 --kimenet <repón kívüli mappa>`, majd ugyanez `--id ISTENTISZT-001`-gyel.
- **A bekötés tesztje** (`teszt_kartya.TakaritasBekotes`, kb. 5 mp): zöld, és négy, egyenként bevitt hibánál bukik: a `szocikkek.py` gyűjtősora kivéve; a `fo.py` nem adja tovább a törléseket; a BDB-kártya nem adja át őket; a futam jele rossz.
- **Nem futott:** a teljes lapgen-tesztsor, a teljes helyi kapu, a kiadási módú generálás, független ellenőrzés; a `teszt_bdb_strong_potlas.py` tiltott.
