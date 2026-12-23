# MEGFELELO_KINYER — az N183 és az N181 javítása

**Mért lelet:** 15 124 Károli-vers — ennyi kap Targum-szöveget a Targum-könyvek 15 144 verséből, és a tábla mind az 53 alakos Targum-sora gépileg egyezik (előtte 47); az `lxx` parancs mind a 23 őrzött LXX-sort (22 `modell`, 1 `kezi`) változatlanul hagyja (előtte a 22 `modell`-sort gépire cserélte).

- **Modell:** Claude Opus 5.6 (`claude-opus-5-6`); kért: Opus.
- **Ág, alap:** `claude/jolly-cerf-36fw9t`, alap: origin/main `b457de2` (a feladat tervezésekor `0c7341c4d`).
- **A szerkesztő szava, 2026-12-23:** „Olyan kell ami nem ütkőzik. És egy ülésben a felhőben lemegy”; „Kérem a felhős promptot”. Az ülést a szerkesztő indította, kivételként az `IRANY.md` szünete alól.
- **Proveniencia:** scope=a Targum_PD.tsv 26 könyvének Károli-versei és az adat/visszhang_megfelelok.tsv targum-, vulgata- és lxx-sorai (HAMART-001, ISTENTISZT-001, TEREMT-001) | forras=konkordancia/Targum_PD.tsv + Karoli_1908.tsv + Karoli_versmegfeleltetes.tsv + LXX_versificacios_terkep.tsv (eszkozok/f17/macula_kk.py karoli_mt_terkep) + adat/visszhang_megfelelok.tsv | ts=2026-12-23
- **Nyitott PR-ok:** a kezdéskor nyitott 12 PR egyike sem írta a két kódfájlt.

## Mi javult

- **N183** (`c191885`): `ORZOTT_KINYERES = ('kezi', 'modell')`. Két helyen dönt: az ilyen pár kimarad a gépi kinyerésből (`orzott`), és a sora az `uj` szűrőjében megmarad.
- **N181** (`b83892e`): a `targum_karoli_kulcson` az Onkelos és a Jonatan sorait is a Károli-kulcsra vezeti. Kivételek:
  - Tízparancsolat: a forrás négy parancsot egy versbe von, ezért a 2Móz 20:13-tól és az 5Móz 5:17-től a Targum-vers `max(kezdet, v − 3)`. A két szakasz mind a 35 vizsgált verse (2Móz 20:11–26, 5Móz 5:15–33) szemre összevetve a Károlival egyezik.
  - Pótlás (javítókör, `810e7b8`): a 4Móz 29:39, a Hós 1:11 és a Hós 11:11 két MT-verset von össze (`f22/versosszevonas.tsv`), a térkép csak az elsőt adja; a Zak 3:2 az azonos számú Targum-verset kapja.
  - Több MT-vers a térképen: az első marad, a további csak akkor, ha egyetlen Károli-versnek sem az első párja (javítókör).
  - Ézs 9: kimarad, mert a `Karoli_versmegfeleltetes.tsv` itt egy verssel eltolt (N-F146a). Az adat nem változott.
- **Szöveg nélkül maradt 20 vers:** az Ézs 9:1–20.

## Teszteredmény

| állapot | `eszkozok/teszt_visszhang.py` |
|---|---|
| az alap, az új tesztek nélkül | 25 teszt, zöld |
| az új tesztek a javítatlan kódon | 30 teszt, 12 bukás |
| az N183 után | 30 teszt, 9 bukás (mind N181) |
| az N181 után | 30 teszt, zöld |
| a javítókör tesztjei az `5759c298` fejen | 33 teszt, 12 bukás |
| a javítókör után (`810e7b8`) | 33 teszt, zöld |

A 12 bukás a javítatlan kódon:

- `lxx`, három motívum: a 22 `modell`-sor egyike sem maradt meg (HAMART-001 3, ISTENTISZT-001 14, TEREMT-001 5); kettős kulcs nem volt.
- alakos Targum-sorok: 6 nem egyezett, mind ISTENTISZT-001 (1Kir 18:24, 18:25, 18:26, 2Kir 5:11, Jóel 2:32, Sof 3:9).
- kulcspárok: mind a 7 hibás; a 2Móz 20:17 más vers szövegét adta, a többi hiányzott.
- hiányzó versek: 9311 vers tért el a várt hiánylistától (főleg a Jonatan könyvei).

A Vulgata Zsolt 116:4, 116:13 és 116:17 tesztje már a javítatlan kódon is zöld volt; őrteszt, nem bukott.

`megfelelo_kinyer.py ellenoriz`: 285 sor, 0 hiba. Az `adat/` és a `konkordancia/` érintetlen; a kinyerő `lxx` és `beolvas` parancsa élesben nem futott.

## Code-review

A `/code-review high` egy leletet adott.

1. **Hat Károli-vers egy másik vers szövegét is megkapta** (1Móz 5:31, 50:22; 2Móz 35:15, 37:13; 5Móz 23:24, 23:25). **Javítva** a javítókörben. Az első körben nyitva maradt, mert a feladat az összefűzést írta elő.

## Javítókör (a #1499 ellenőri jelentése)

A PR kommentjében álló független ellenőrzés 3 eltérést talált; a javítást a felügyelő kapitány kérte, a szerkesztő közvetített szavával (2026-12-23: „Igen”; a kérdés: „Maradjon a hat versnél csak a vers saját Targum-szövege?”).

| eltérés | eredmény |
|---|---|
| hat vers idegen szöveget is kap | javítva: 6 → 0 |
| csonka szöveg: 4Móz 29:39, Hós 1:11, Hós 11:11 | javítva |
| Zak 3:2 kimarad | javítva |
| Ézs 64:1 eleje az MT 63:19 végén áll | nyitott tétel (N-F194ezshatvannegy) |

- Szöveget kapó vers: 15 123 → 15 124. Pontosan a tíz érintett vers szövege változott, minden más kulcsé azonos az `5759c298` fejével.
- **Az ok, pontosítva:** latin vagy görög összevonás csak az 1Móz 5:31, 50:22 és a 2Móz 35:15 esetében áll. Az 5Móz 23:24–25-nél két alternatív számozási sor adódik össze, a 2Móz 37:13-nál egy csak a latinnal egyező sor. A közös gyökér a `karoli_mt_terkep`, amely a térkép minden használható sorát összefűzi; ez itt nem változott (N-F194tobbmtvers).

## Mi nem futott

- `python eszkozok/teszt_futtat.py --fajl teszt_megfelelo_kinyer`: a felhőben nincs `pardes.db`, a futtató ezért megállt. **Helyben pótlandó.**

## Ami nyitva marad

- Az ISTENTISZT-001 kilenc ellenőrizetlen sorának (6 Targum, 3 Vulgata) `beolvas`-a, külön adatlépésben (N181).
- Az Ézs 9 az N-F146a után (N181).
- **Az `lxx` éles futása előtt szűrendő:** az újrafuttatás ÚSZ-i helyekre új gépi LXX-sorokat is felvenne (HAMART-001 6, TEREMT-001 9, ISTENTISZT-001 0). Ez a régi kódban is így volt, a viselkedés nem változott; a leírás most kimondja.
- A közös térképfüggvény (N-F194tobbmtvers) és az Ézs 64:1 (N-F194ezshatvannegy).
