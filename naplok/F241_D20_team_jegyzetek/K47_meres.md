# K47: a `gondolatjel_utani_glossza` tartalék pontossága (4 376 sor)

**Lelet:** a 4 376 tartaléksorból vett 100 elemű véletlen mintában a glossza **11/100** helyes, tiszta jelentés. Ha a hozzátapadt nem-jelentést (szófaj, vonzat, használati megjegyzés, csonk) is elfogadjuk, akkor **39/100**. A Wilson-féle 95%-os intervallum 6–19%, ill. 30–49%. *Proveniencia: scope=adat/bdb_szakasz_hu.tsv (a B78 cseréivel) × adat/bdb_szakaszok.tsv; a 4 376 sor azoknak a BDB-szakaszoknak a halmaza, ahol a `szotari_glossza.bdb_olvasoi_glossza(jel, '', szöveg)` üres, a `kartya.gondolatjel_utani_glossza(szöveg)` nem üres, vagyis a `kartya_lap._szakasz_glossza` ebből a tartalékból ad címet | forras=a jegyzetmappa `K47_gondolatjel_glossza_minta.tsv` táblája (140 sor, ítélettel); a szkriptek a session scratchpadjában vannak: k47_minta.py (seed=47), k47_minta2.py (seed=4747), k47_javaslat.py | ts=2026-12-12.*

Ítéletkategóriák: H = helyes, tiszta jelentés. R = a jelentés benne van, de más is hozzátapad („ige meghajlít, csavar”, „megölel, tárgyesettel”, „karperec, l”). N = nem jelentés („consecutivummal”, „alább”, „csak”, versfordítás-töredék: „darabokra hasítom őket”). Az ítéletet a magyar és az angol BDB-szakasz alapján hoztam, egy kézben (Opus 5.5).

## Bontás ág szerint

A `gondolatjel_utani_glossza` három ága közül az adja a glosszát, amelyik elsőként talál.

| ág | sor a 4 376-ból | minta | H | R | N |
|---|---|---|---|---|---|
| kapu nélküli alak-utáni tartalék (`alak_utani_glossza(hu)` a függvény végén) | 3 867 (88%) | 89 (a 100-ból) | 5 | 25 | 59 |
| gondolatjel / kettőspontos fej | 509 | 11 + 40 pótminta = 51 | 23 | 9 | 19 |

A gondolatjeles ág 51 sorából 9 N a szakasz végi „— csak” csonk (a szöveg a következő szakaszban folytatódik).

## Gyökérok (mért)

1. **A kapu nélküli alak-utáni ág** (`eszkozok/lapgen/bemenet/kartya.py`, `gondolatjel_utani_glossza`, 137. sor: `else (alak_utani_glossza(hu) or '')`). A `kartya_lap._szakasz_glossza` az `alak_utani_glossza`-t csak `alakkal_nyilik` kapuval hívná, a `gondolatjel_utani_glossza` belseje viszont kapu nélkül hívja, és előbb fut. Ez adja a 4 376 sor 88%-át; a mintában ezen az ágon 5/89 a helyes.
2. **Maga az `alak_utani_glossza` túl tág.** A héber szó után álló első kisbetűs futamot veszi („consecutivummal”, „helyett”, „olv”, „így”, „mint”, versfordítás-töredék). A szófaj-előtag („ige …”, „főnév hímnemű …”) is benne marad. Az 1. javítás után a kapus úton ugyanez jön vissza: a P1 után a minta 40 megmaradt értékéből 23 N.
3. **A gondolatjeles ág funkciószó-csonkja:** a „— csak” szakaszvég (9/51).

## A javaslatok mért hatása (ugyanazon a 4 376 soron, a `kartya_lap._szakasz_glossza` teljes útján)

| változat | glosszát kap | a 100-as minta megmaradt értékei | elvesző H / R a 100-ból |
|---|---|---|---|
| ma | 4 376 | H 11, R 28, N 61 | — |
| P1: a `kartya.py` 137. sorának kapu nélküli alak-ága elhagyva | 1 528 | H 9, R 8, N 23 | 2 / 20 |
| P2: P1, és a gondolatjeles ág a „csak”, „olv”, „így”, „stb”, „vö”, „l”, „legvalószínűbben” értéket nem adja | 1 461 | H 9, R 8, N 22 | 2 / 20 |
| P3: P2, és a `_szakasz_glossza` kapus `alak_utani_glossza` hívása sem ad értéket | 441 | H 6, R 3, N 1 | 5 / 25 |

A P3-at a gondolatjeles rétegen is mértem (a pótminta 40 sora): H 17, R 6, N 7, a 10 „csak”-féle N üres lesz. A P3 után megmaradó glosszák becsült pontossága tehát kb. 23/40 tiszta, 32/40 elfogadható. A P3 ára a mintában 5 helyes és 25 részben helyes glossza elvesztése. A sor glossza nélkül marad; az üres érték a CLAUDE.md 3. szabálya szerint elfogadható, a téves jelentés nem.

## A javítás helye

Nem a `szotar_javitas.py`, hanem az `eszkozok/lapgen/bemenet/kartya.py` (`gondolatjel_utani_glossza`, `alak_utani_glossza`) és az `eszkozok/lapgen/bemenet/kartya_lap.py` (`_szakasz_glossza`, 358–368. sor). Ezek nem az én fájljaim, ezért nem javítottam: a mérést és a javaslatot a vezetőnek küldtem. A szófaj-előtag („[lemma] ige meghajlít”) a `szotari_glossza.bdb_olvasoi_glossza` felől is kezelhető (a „normalizalo” fájlja). Ezzel az R sorok egy része tiszta H lenne; ezt nem mértem.

## A javítás (DT-F241tm7, P3) és az újramérés

**Lelet:** a javított kóddal a 4 376 tartaléksorból 441 kap glosszát, 3 935 üres; ez pontosan a P3 mért száma. *Proveniencia: scope=a 4 376 sor (a HEAD-beli `kartya.py` és a még változatlan `szotari_glossza.py` szerint), a valódi `kartya_lap._szakasz_glossza` hívással, monkeypatch nélkül | forras=scratchpad k47_ujra.py | ts=2026-12-12.*

- **Javítás:**
  - `kartya.py`: a `gondolatjel_utani_glossza` végéről kikerült a kapu nélküli `alak_utani_glossza`; bekerült a `_NEM_JELENTES` tiltólista (csak, olv, így, stb, vö, l, legvalószínűbben), a `jo()` feltételében.
  - `kartya_lap.py`: a `_szakasz_glossza` kapus `alak_utani_glossza`-hívása kimaradt.
  - Lap- vagy Strong-specifikus kivétel nincs.
- **A minta újramérése** (tiszta / elfogadható / üres):

  | minta | megmarad | tiszta (H) | elfogadható (H+R) | nem jelentés (N) | üres |
  |---|---|---|---|---|---|
  | véletlen 100 (seed=47) | 10 | 6 | 9 | 1 | 90 |
  | gondolatjeles pótminta (40) | 30 | 17 | 23 | 7 | 10 |
  | együtt | 40 | 23 (= 23/40) | 32 (= 32/40) | 8 | 100 |

  A megmaradt glossza mind változatlan: a régi érték marad, vagy üres lesz.
- **Elvesző glosszák:** a 100-as mintából 5 H és 25 R, tételesen a `K47_elveszo_glosszak.tsv`-ben (Strong, sorszám, jel, régi glossza, javasolt helyes glossza, szöveg). A „normalizalo” megkapta, mert ezek a szófaj-előtagos tétel tesztesetei.
- **Regressziós teszt:** `eszkozok/lapgen/tesztek/teszt_kartya_k47.py`, 3 próba valós szakaszszöveggel. A HEAD-beli `kartya.py`/`kartya_lap.py`-val 2 bukás, a javítással zöld.

## A kiadott lapokon (C5-kérdés a szerkesztőnek)

*Proveniencia: scope=a lapok BDB-Strongjai (TEREMT-001: H8415; HAMART-001: H0056, H0127, H0423, H0779, H2403, H2555, H6093, H6975, H7451, H7843; ISTENTISZT-001: H7121, H8034), minden B18-szakaszuk, régi (HEAD `kartya.py` + a régi kapus alak-hívás) → új `_szakasz_glossza`; a mai munkafa `szotari_glossza.py`-jával (a normalizalo párhuzamos szófaj-javítása már benne van) | forras=scratchpad k47_lapok2.py; a lapszövegben való előfordulás: grep a `lexikon/*_TUDOMANYOS.md` fájlokon | ts=2026-12-12.*

| lap | Strong / szakasz | jel | régi glossza | új | a lapon ma glosszaként látszik? |
|---|---|---|---|---|---|
| TEREMT-001 | H8415/6 | – | határozatlanul | üres | nem (a TEREMT-001 régi szerkezetű lap, nincs ilyen kártyája) |
| HAMART-001 | H0779/3 | Qal | a nap átkozói | üres | nem (csak az idézett szakaszszövegben áll) |
| HAMART-001 | H7843/11 | Hoph`al | elrontott, tönkretett, forrásról | üres | **igen**: a futam summaryja (1838. sor: „Hoph'al — elrontott, tönkretett, forrásról (2 hivatkozás)”); az 1789. sori jelentéslista valószínűleg a nem érintett 276. sori úton készül, és megmarad |
| ISTENTISZT-001 | H7121/27 | a. | így és így nevezni, két tárgyesettel | üres | nem |
| ISTENTISZT-001 | H7121/32 | f. | szerkezettel | üres | nem (a 766. sorban idézetszövegként) |
| ISTENTISZT-001 | H7121/43 | Pu`al | hívatni, alanya megnev | üres | nem (a 777. sorban idézetszövegként) |

Kiürül 6 glossza, ebből a kiadott lapokon ma egy látszik glosszaként (HAMART-001 H7843/11 summary). A régi szótár-állapottal a HAMART-001 H0056/2 „ige gyászolni” is kiürült volna; a normalizalo javítása után ezt a `bdb_olvasoi_glossza` adja („gyászolni”). A pontos lapkép csak lapgen-futással igazolható; ilyet nem futtattam (gépsor, egyszerre egy).

Mellékes lelet: a `kartya_lap.py` 276. sora körüli, a jelentések rendjét adó út ugyanazt a túl tág `alak_utani_glossza`-t hívja, kapuval. Ez a DT-F241tm7 hatókörén kívül esik, nem nyúltam hozzá. Ha ott marad, a HAMART-001 H7843 listaeleme és a summary eltérhet.
