ELTÉRÉS: 2 tétel

**Független ellenőrzés — 2. ellenőrzés, F241-KU6.1, csak a különbségre.** Forrás: `dontesek/uj/f241-minimax-dontes-hivatkozas-2.md`, az 1. ellenőrzés jelentése és a kapitány négy kérdése.
Tartomány: `40cffde2f5d7e2ca8502a72ef0feb8246aede1b1..3706b29ce39acc931b97a21dedf8b108f466d387` (`f5793e4a6`, `0be1d499b`, a `111b0f366` összefésülés, `3706b29ce`). Szintet a bemenet nem adott; `teljes` szerint néztem. A behozott `f2eebd974` tartalmát a megbízás szerint nem ellenőriztem.
Tényleges modell: `claude-opus-5-6`; a kért modell `opus`: egyezik.

A rontáspróbák saját ideiglenes ritka klónban futottak, saját `origin/main` hivatkozással és valódi merge-commitokkal. A klónt és a szkripteket utána töröltem. A munkafa végig tiszta, a feje `3706b29ce`.

## Válasz a négy kérdésre
1. **A három hamis piros megszűnt, és a kapu nem lazult.** Mindháromnak van próbája, és a régi kódon mindhárom bukik. Az új hiány, a nem létező azonosító, a kézzel bővített lista és az elavult listasor továbbra is bukik, a CI összefésült fáján is. A javításnak viszont van egy mellékhatása a mérce mintáin (1. eltérés).
2. **A szűkülés pontosan a két megnevezett sor** (N223, N238). A döntéssor, a jelentés és a kapu egyaránt 473-at mond. Az átadóban 475 maradt (2. eltérés).
3. **Igen.** Az `f2eebd974`-hez képest 40 lapgen-fájl 80 sora tér el, mind csak `# ok:` megjegyzés; az összefésülés kézi beavatkozás nélküli, a main kódja megmaradt.
4. **A mondat ellenőrizhető része igaz.** Egy félmondata a PR leírásáról szól, PR pedig még nincs.

## Táblázat
| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | – | `claude-opus-5-6`; a három új commit társszerző-sora Sonnet 5.6, Sonnet 5.6, Opus 5.6; adattábla `modell` mezője a saját diffben nincs |
| 1/a archivált N-tétel | OK | `eszkozok/teszt_ok_hivatkozas.py:339` | az N284 sora az archívumba téve: új kód exit 0, régi kód exit 1 (`_alakok`); CI-fán ugyanez. Mindkét fájlból törölve: exit 1, (a) és (b) |
| 1/b lemaradt ág | OK | `teszt_ok_hivatkozas.py:997` | a main listája egy sorral szűkebb, az ág nem nyúlt hozzá: új kód exit 0; régi kód 475-ös alapon exit 1, (d) `_csupasz_kivetel` |
| 1/c a mainnel jött PR | OK | `teszt_ok_hivatkozas.py:373` | a main behozva az ágra, `# ok: #99901`: új kód exit 0; régi kód exit 1, „#99901: nincs ilyen beolvadt PR”; CI-fán a régi is zöld volt |
| 1/d a próbák a régi kódon | OK | `teszt_ok_hivatkozas.py`, `_alap_probak` | a hat új próba a `40cffde2f` kódján: 4 HIBA (mind a három javítás, és a bővítés az ág alapjához mérve), 2 OK (nem létező N és PR). Az új kódon 6 OK |
| 1/e önteszt | OK | – | `--onteszt --alap HEAD`: „39 eset, 0 hibás”; egyezik a jelentéssel. A CI-be továbbra sincs bekötve |
| 1/f új hiány | OK | – | lemaradt ágon és CI-fán is exit 1, (a) |
| 1/g nem létező azonosító | OK | – | DT-[nem létező], N99999, D999, KU99.9, #999999, GK-99z, F241-K999: mind exit 1, (a) és (b); az N99999 CI-fán is. Létező PR, amely nem ezt a fájlt módosította: exit 1 |
| 1/h kézzel bővített lista | OK | – | lemaradt ágon, a main behozása után és CI-fán is exit 1, (d). A mainen már kivett sor visszavétele: exit 1, (d), CI-fán is |
| 1/i elavult listasor | OK | – | ágon és CI-fán is exit 1, (c); nem létező függvényre mutató sor: exit 1, (c) és (d) |
| **1/j a rögzített minták** | **ELTÉRÉS 1** | `teszt_ok_hivatkozas.py:340`, `elso40`, `masodik40` | `--alap ku6-1-alap2 --lista elso40` és `masodik40`, összevetve az `itelet_2_proba_2026-12-29.tsv` 80 függvényével: régi kód 80/80, új kód 33/80 |
| 2/a a szűkülés | OK | `eszkozok/ok_hivatkozas_nyitott.tsv` | a két lista `diff`-je: csak `Licencek.megjeloles_mondatok` és `regresszio.py::szamlalok`; `--lista mind`: „van N223”, „van N238”; az archívumban a 759. és a 936. sor |
| 2/b ugyanaz a szám | OK | döntéssor; `jelentes_2026-12-29.md:3`; `--ci` | mindhárom 473; `--ci`: „ZÖLD (hivatkozas nelkul 473, listan 473, 0 hiba)”; a 719 szabályfüggvény és a 33 `NINCS` is egyezik |
| **2/c az átadó** | **ELTÉRÉS 2** | `naplok/F241_KU6_1_gazda_atado_2026-12-29.md:19` | „Nyitva marad: 475 szabályfüggvény (`eszkozok/ok_hivatkozas_nyitott.tsv`)”; a hivatkozott fájl 473 sor |
| 3/a csak megjegyzés | OK | `eszkozok/lapgen/`, 40 fájl | AST (sor- és oszlopszámmal), megjegyzés nélküli tokensor, sorok száma: 0 eltérés; 80 sor, 47 hivatkozás és 33 `NINCS`, mind `def` sor végén |
| 3/b az összefésülés | OK | `111b0f366` | `git merge-tree --write-tree 0be1d499b f2eebd974`: `b6968640…`, azonos a commit fájával, tehát ütközés és kézi módosítás nem volt |
| 3/c a main kódja | OK | – | a lapgenen kívül az `f2eebd974`-hez képest 2 módosított fájl (`ellenorzes.yml`, `push_elott.py`: csak a kapu bekötése) és 9 új; törölt fájl nincs |
| 4/a „az E55 nem méri” | OK | `eszkozok/ellenorzes/szabalyok.py:5423`, `:5445` | a szabály csak `minimax` címkére vagy `MiniMax-feladat` kezdetű leírásra mér. A valódi commitokon: jelöletlen PR-ral 0 találat, jelölttel 1 (`c4537cc9f`) |
| 4/b „a 80 sorból 11-et és a kaput Claude írta” | OK | – | `git blame` a `# ok:` sorokra: MiniMax-commitok 28 + 8 + 33 = 69, `c4537cc9f` (Sonnet 5.6, Opus 5.6) 11; a kapufájl minden commitja Claude-jelölésű |
| 4/c „a commitok MiniMax-jelölése megmarad” | OK | – | `13ddd6de0`, `287c74dc9`, `a8ff6458b`: `MiniMax-M4` társszerző-sor. Squash-beolvasztásnál külön figyelni kell rá |
| 4/d „ezt a PR leírása kimondja” | NEM ELLENŐRIZHETŐ | – | `gh pr list --head claude/f241-minimax-dontes-hivatkozas-2`: üres, PR még nincs |
| code-review (`medium`) | lefutott, 3 lelet | – | egyet saját méréssel igazoltam (1. eltérés); kettő igazolt, de régi korlát: 1. és 2. megjegyzés |
| A1 | OK | `jelentes_2026-12-29.md:5` | a szám mellett áll `scope/forras/ts` sor |
| A2 | OK | – | a 473 függvény valóban hivatkozás nélküli; az N223 és az N238 valóban archivált |
| A3–A5 | nem érintett | – | a saját diffben nincs motívum, lexikon, tanulmány vagy forrás |
| A6 / CI-jelentés | NEM ELLENŐRIZHETŐ | – | az ág nincs pusholva, a fejre nincs CI-futás; a teljes kapu és az E56 újramérése a megbízás szerint a VPS-en fut |
| bekötés | OK | `ellenorzes.yml`, `push_elott.py:182`, `:1559` | `python eszkozok/push_elott.py --ci-egyezes`: „RENDBEN” az összefésülés után is; a `K31` a kilépési feltételben áll |
| lista 1: törölt sorok | OK | – | 2 listasor (a két megnevezett); törölt fájl 0 |
| lista 2: kulcslefedettség | OK | – | a kapu 473 hiánya = a lista 473 sora |
| lista 3: a nulla-diff hatóköre | OK | – | a lapgen kódjára szól (AST, tokenek), az `f2eebd974`-hez mérve; generált lapot nem mértem |
| lista 4: adattáblák | OK | – | `git diff --numstat f2eebd974 3706b29ce -- adat konkordancia lexikon motivumok`: 0 fájl, Δ = 0. A tartomány többi `adat/` változását a behozott main adja, azt nem néztem |
| lista 5: tiltások | OK | – | a lapgen kódja nem változott, a lista nem bővült |

## Az eltérések, súlyossági sorrendben
1. **A „rögzített” két 40-es minta elmozdult.** A mérce az első és a második 40 függvényt a hivatkozás nélküliekből sorsolja, rögzített maggal. Az archivált N-tételek elfogadása ezt a halmazt két taggal szűkíti, ezért a sorsolás mást ad: a megmért 80 függvényből már csak 33 jön vissza. A próba (36 és 33 jó) így a leírt parancsokkal nem ismételhető, pedig a fájl fejléce és a feladatszöveg rögzített mintát mond. A CI-kaput ez nem érinti, és a 80 függvény neve az ítélettáblában megvan. Javítás: a két minta az ítélettáblából vagy külön rögzített listából jöjjön. Ha a szál zárása után ez már nem kell, a fejléc mondja ki, hogy a kapcsolók a mért mintát nem adják vissza.
2. **Az átadó elavult számot mond.** Az átadó 19. sora 475 nyitott függvényt ír, és a 473 soros listára hivatkozik. Javítás: egy szám.

## Megjegyzések (nem eltérés)
1. **Előtagos fejű N-tétel:** a kapu csak a `**N…` kezdetű tételt ismeri fel. Az archívumban 198, a nyitott listában 42 tétel feje más (`**ÚJ (…) — N-F85a: …`, `**LEZÁRVA (…) — N60 — …`), ezekre a kapu „nincs a jegyzékben” hibát ad (N60, N13, N-F85a: exit 1). Régi korlát, ma egyetlen lapgen-hivatkozást sem érint. A `brief_lezaras.py` a szám mögé írja a LEZÁRVA jelet, tehát az N284 rendes lezárása zöld marad. Kézzel `**LEZÁRVA (…) — N284` alakra írva viszont bukik.
2. **Listán álló függvény, amely még be nem olvadt PR-t említ:** amikor az a PR beolvad, és a fájlt módosította, a listasor elavul, és a kapu (c)-vel bukik a mainen is. A régi kód ugyanezt tette. Új benne annyi, hogy a lemaradt ág már egy `git fetch` után is piros.
3. **Az első beolvasztásig a (d) nem mér:** az `origin/main`-en még nincs lista, ezért a kapu „(d) kimarad” sort ír. A 473 sor helyességét most a (c) és a fenti összevetés adja.
4. **A jelentés AST-mondata** a `ku6-1-alap2` alaphoz mér. Az összefésülés után a lapgen a main változásai miatt attól már eltér; a mai érvényes viszonyítás az `f2eebd974`.
5. **Az 1. ellenőrzés maradványa:** az ideiglenes mappában ott áll a korábbi `proba` klón és négy szkript. Nem az enyém, nem töröltem.

*A naplóba mentéskor egyetlen csere történt: a próba kitalált, ötjegyű döntésszáma helyett „DT-[nem létező]” áll (E26), 1 helyen.*
