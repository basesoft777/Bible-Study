# MEGFELELO_KINYER — az N183 és az N181 javítása

**Mért lelet:** 15 123 Károli-vers — ennyi kap Targum-szöveget a Targum-könyvek 15 144 verséből, és a tábla mind az 53 alakos Targum-sora gépileg egyezik (előtte 47); az `lxx` parancs mind a 23 őrzött LXX-sort (22 `modell`, 1 `kezi`) változatlanul hagyja (előtte a 22 `modell`-sort gépire cserélte).

- **Modell:** Claude Opus 5.6 (`claude-opus-5-6`); kért: Opus.
- **Ág, alap:** `claude/jolly-cerf-36fw9t`, alap: origin/main `b457de2` (a feladat tervezésekor `0c7341c4d`).
- **A szerkesztő szava, 2026-12-23:** „Olyan kell ami nem ütkőzik. És egy ülésben a felhőben lemegy”; „Kérem a felhős promptot”. Az ülést a szerkesztő indította, kivételként az `IRANY.md` szünete alól.
- **Proveniencia:** scope=a Targum_PD.tsv 26 könyvének Károli-versei és az adat/visszhang_megfelelok.tsv targum-, vulgata- és lxx-sorai (HAMART-001, ISTENTISZT-001, TEREMT-001) | forras=konkordancia/Targum_PD.tsv + Karoli_1908.tsv + Karoli_versmegfeleltetes.tsv + LXX_versificacios_terkep.tsv (eszkozok/f17/macula_kk.py karoli_mt_terkep) + adat/visszhang_megfelelok.tsv | ts=2026-12-23
- **Nyitott PR-ok:** a kezdéskor nyitott 12 PR egyike sem írta a két kódfájlt.

## Mi javult

- **N183** (`c191885`): `ORZOTT_KINYERES = ('kezi', 'modell')`. Két helyen dönt: az ilyen pár kimarad a gépi kinyerésből (`orzott`), és a sora az `uj` szűrőjében megmarad.
- **N181** (`b83892e`): a `targum_karoli_kulcson` az Onkelos és a Jonatan sorait is a Károli-kulcsra vezeti. Két kivétel:
  - Tízparancsolat: a forrás négy parancsot egy versbe von, ezért a 2Móz 20:13-tól és az 5Móz 5:17-től a Targum-vers `max(kezdet, v − 3)`. A két szakasz mind a 35 vizsgált verse (2Móz 20:11–26, 5Móz 5:15–33) szemre összevetve a Károlival egyezik.
  - Ézs 9: kimarad, mert a `Karoli_versmegfeleltetes.tsv` itt egy verssel eltolt (N-F146a). Az adat nem változott.
- **Szöveg nélkül maradt 21 vers:** az Ézs 9:1–20 és a Zak 3:2 (a térképen nincs MT-párja: `terkep_egyik_sem_eltolodas_gyanu`).
- 667 Károli-vers szövege tér el a nyers Targum-táblában azonos számon álló verstől, vagy ott nincs ilyen szám.

## Teszteredmény

| állapot | `eszkozok/teszt_visszhang.py` |
|---|---|
| az alap, az új tesztek nélkül | 25 teszt, zöld |
| az új tesztek a javítatlan kódon | 30 teszt, 12 bukás |
| az N183 után | 30 teszt, 9 bukás (mind N181) |
| az N181 után | 30 teszt, zöld |

A 12 bukás a javítatlan kódon:

- `lxx`, három motívum: a 22 `modell`-sor egyike sem maradt meg (HAMART-001 3, ISTENTISZT-001 14, TEREMT-001 5); kettős kulcs nem volt.
- alakos Targum-sorok: 6 nem egyezett, mind ISTENTISZT-001 (1Kir 18:24, 18:25, 18:26, 2Kir 5:11, Jóel 2:32, Sof 3:9).
- kulcspárok: mind a 7 hibás; a 2Móz 20:17 más vers szövegét adta, a többi hiányzott.
- hiányzó versek: 9311 vers tért el a várt hiánylistától (főleg a Jonatan könyvei).

A Vulgata Zsolt 116:4, 116:13 és 116:17 tesztje már a javítatlan kódon is zöld volt; őrteszt, nem bukott.

`megfelelo_kinyer.py ellenoriz`: 285 sor, 0 hiba. Az `adat/` és a `konkordancia/` érintetlen; a kinyerő `lxx` és `beolvas` parancsa élesben nem futott.

## Code-review

A `/code-review high` egy leletet adott.

1. **Hat Károli-vers egy másik vers szövegét is megkapja** (1Móz 5:31, 50:22; 2Móz 35:15, 37:13; 5Móz 23:24, 23:25). A lelet igaz: a Károli mind a hatnál csak a térkép listájának első MT-versét adja. **A szerkesztőre vár (N-F194tobbmtvers)**, itt nem javítva: a feladat kifejezetten az összefűzést írta elő, és a térkép javítása vagy a versválasztás a hatókörön kívüli döntés. A táblában ma nincs Targum-sor e hat versre, ezért hamis egyezés ma nem áll elő.

## Mi nem futott

- `python eszkozok/teszt_futtat.py --fajl teszt_megfelelo_kinyer`: a felhőben nincs `pardes.db`, a futtató ezért megállt. **Helyben pótlandó.**

## Ami nyitva marad

- Az ISTENTISZT-001 kilenc ellenőrizetlen sorának (6 Targum, 3 Vulgata) `beolvas`-a, külön adatlépésben (N181).
- Az Ézs 9 az N-F146a után (N181).
- A hat több-verses Károli-vers (N-F194tobbmtvers).
