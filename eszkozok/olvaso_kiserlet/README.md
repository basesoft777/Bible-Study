# Kísérleti olvasófelület (F281): terv és adatszerződés

A feladat: `F281_OLVASOKISERLET_BRIEF.md`. Ez a fájl a megvalósítás terve; a kivonat, a kapu és a felület ehhez igazodik.
Az olvasó-szervert (`eszkozok/olvaso_szerver/`) és az `adat/` tábláit a kísérlet csak olvassa.

## Fájlok

| Fájl | Szerep |
|---|---|
| `jegyzek.py` | az elemek jegyzéke (kártyák, lekérdezések, formák, vitatottak), a naplókból gépi olvasással, kézi másolás nélkül |
| `kivonat.py` | a Jónás 1 adata; `python eszkozok/olvaso_kiserlet/kivonat.py --db <pardes.db>` → `naplok/f268_kiserlet/adat.json` |
| `kapu.py` | a gépi kapu az `adat.json`-on és (ha van) a `kiserlet.html`-en; kilépés 0 / 1 |
| `epit.py` + `sablon.html` | `naplok/f268_kiserlet/kiserlet.html` (egy fájl, szerver nélkül nyílik) |
| `../teszt_olvaso_kiserlet.py` | a kapu tesztje, a `push_elott.py` listájában |

A `pardes.db` építése (nem verziózott, a repón kívülre): `python eszkozok/gepsor.py futtat --hatul --leiras "F281 db" -- python eszkozok/sqlite_epit.py --mod teljes --kimenet <út>`.

## Az elemjegyzék forrásai

- **Kártyák (134):** név és „mit kap az olvasó”: `naplok/F268_KULSO_BESOROLAS_2026-12-08/kerdes_szoveg.md` „A 134 kártya”; csoport (kell / nem_kell / kerdes), indok, nyelv: `naplok/F268_OLVASO_TERV.md` 2.8–2.10; cím a `blokkok.REGISZTER`-ből, ahol van. **Kiemelt (12):** `naplok/PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md` 2.1, az új kettő nélkül.
- **Lekérdezések (29):** `F268_OLVASO_TERV.md` 3b; csoport: olvaso (21), mockup (1), lexikonlap (6), kizart (1).
- **Formák:** a 47 FM-elem (uo. 3.; marad 36, nem_kell 10, mockup 1) és az F1–F21 (`OLVASO_FELULET_STATIKUSAN_2026-12-01.md` 2.). Az F-sorok közül a megjelenítési mód önálló kapcsoló; ami FM-elemmel azonos, arra a `megfelel` mező mutat (F7→FM26, F9→FM28, F1→FM30, F15→FM31, F2→FM35, F6→FM36).
- **Vitatott (19 kártya, 6 lekérdezés, 18 elem):** `OSSZEVETES.md`, `OSSZEVETES2.md` táblái; elemenként a mi besorolásunk és a három modell ítélete az indokkal.
- Két további kártya nem a 134 része, hanem a szerkesztő 2026-12-08-i kérése: `kiserlet.lxx_elem`, `kiserlet.szolap_link`; alapállásban ki.

A darabszámokat a `jegyzek.py` ellenőrzi; eltérésnél hibával megáll.

## `adat.json`

```
meta        proveniencia, ts, adat_commit, db_epites_ts, kivonat_parancs
elemek      kartyak[], lekerdezesek[], formak[]: id, nev, leiras, csoport, indok, nyelv (hu|en|vegyes),
            hatokor (vers|szo|fejezet|keres|lexikon), alap (be/ki), kiemelt, vitatott {mi, modellek[]}
versek[]    ig, v, szoveg,
            hu[]    n, s (szó), i, e (karakterhely a szövegben)
            el[]    n, a (alak), k (kiejtés), s (Strong), gl (magyar rövid jelentés), gl_forras, mf (nyelvtani sor), kod (Macula-kód,
                    a felületre nem kerül), g (az írott szó csoportja), szab (szokás szerint nincs bekötve), nyt (nyelvtani elem),
                    nev (tulajdonnév), lxx, lxx_s, gyak, ritka,
                    jp {o: bdb_idezi | egy_jelentes | rovid | nyelvtani | nincs_szocikk, szoveg, utvonal}
            parok[] [hu_n, el_n]
strongok    {H…/G…: lemma, kiejtes, hu, gyak, ritka, nev}
blokk       {kartya_id: {hatokor, adat: {<ig> | <strong> | <strong>@<ig> | fejezet: html | null}}}
valasz      {lekerdezes_id: ugyanez a szerkezet}
kwic        {strong: ossz, sorok[] (legfeljebb 60): ig, alak, mf, karoli, lxx, szoveg}
celvers     {ig: Károli-szöveg}: a hivatkozás-előnézethez
parhuzamos  {ig: karoli, modern, heber, lxx, kjv, bsb}
kalauz      kulcsszavak, nevek, ritka_szavak, sajat_hivatkozas, versszam_elteres, kh_ossz, tsk_ossz
konyvek[]   kk, nev, fejezetek, mufaj
ismert_hibak[]  strong | kartya, ig, leiras, forras
```

`null` = lefutott, nincs találat: a felület „nincs adat ehhez a fejezethez”-t ír. Hiányzó kulcs = hiba, a kapu elbuktatja.

## Szabályok

1. **Magyar mező:** `gl` az `adat/glosszak_heber_hu.tsv` `glossza_hu` oszlopa (`fo=igen`), előtagnál is (H9001…). A TAHOT `tukor` és `rovid_jelentes` oszlopa angol: magyar mezőbe nem kerülhet. Ezért a `vers.heber_csempe`, a `vers.eredeti` és a `vers.tipnr` saját rendereléssel készül, nem a szerver HTML-jéből. Csak angol forrásnál a kártya `nyelv`-e `en`, és a felületen „angol eredeti” áll.
2. **Jelentéspont (DT1099):** ha a BDB a verset idézi: a pont; ha a szó ritka (< 50) és egyjelentésű: a magyar jelentés (a `gl`; a szócikk szövege nem, mert nyelvtani fejrésszel kezdődik); máshol a magyar rövid jelentés „rövid jelentés” címkével. Ha a pont szövegében nyelvtani szakszó áll (Qal, perfectum, participium, consecutivum vagy más igetörzs neve), a mező a rövid jelentésre esik vissza, és a `meta.jp_visszaeses` számolja; szöveget csendben nem vágunk.
3. **Nyelvtani sor:** `karoli_strong_morf.heber(kod, arami_vers(ig))`, a kód a Macula `morf` oszlopa. Ha nincs kód vagy a fordító `None`-t ad, az `mf` üres, és a kapu buktat.
4. **Írott szó:** `szocsoport.heber_csoport`. **Pár:** a `token_par` / `token_karoli`; pár nélkül `szab` (H9009, H0853, H9012, H9013) vagy „—”.
5. **Blokk-HTML:** a `blokkok.blokk_html` kimenete, tisztítva: csak `class`, `lang`, `dir`, `open`, `data-strong`, `data-ig` attribútum marad; a szerver-hivatkozásból `data-strong` / `data-ig` lesz. A görög szó-kártyák a fejezet LXX-szavaihoz tartoznak (107 görög Strong).
6. **BDB-kártya:** `<strong>` kulcson kiemelés nélkül; `<strong>@<ig>` kulcson csak ott, ahol a BDB a verset idézi.
7. **Lexikon-szakaszok, motívumkártyák:** Jónás 1-ben nincs motívumhely, ezért `null`; ezt a kivonat az `elofordulasok`-ból és a `kapcsolatok`-ból számolja, nem beírja.
8. **Kártya táblából:** Targum, Vulgata, Glossa, atyák, rabbinikus: a `konkordancia/` TSV-iből; `split('\t')`. A `vers.verslancok`-hoz nincs tábla: `null`.
9. **Ismert hiba:** H0591 „flotta”, H2088 szócikk nélkül, az ALVIL-001 üres kivonata (`naplok/F268_JAVITAS_2026-12-08.md` 5.); a kivonat ellenőrzi, hogy a hiba a mai adatban fennáll-e, és ha nem, `megszunt: true`.

## A felület

- Fejléc, vezérlősáv (asztalon bal oldalt, telefonon alsó lap) négy csoporttal: Adatblokkok, Lekérdezések, Formák, Vitatott; csoportonként a „nem kell”, ill. „lexikonlap és kizárt” elemek külön kapcsoló alatt; kereső a listában; a 12 kiemelt jellel.
- Blokkonként formaválasztó: a versben · oldalpanel · felugró kártya · interlineáris sor · fül · lenyíló.
- Középen a fejezet; a kiválasztott vers alatt a héber folyószöveg, a héber kártyasor és a magyar kártyasor. Az öt összevonás mintája: `git show origin/claude/johd-validacio-70cc1f:eszkozok/karoli_strong_validacio_sablon.html`, CSS 57–115., JS 418–447. és 483–575. sor (`kapcs_jelol`, `kifejezes`, `rajzol`).
- A szó-blokkok a kiválasztott szóhoz, a vers-blokkok a kiválasztott vershez tartoznak. A nagy blokkok a HTML-ben gzip + base64 alakban állnak, a böngésző `DecompressionStream`-mel nyitja.
- Arculat: `arculat.css_blokk` tokenjei és a szükséges `olvaso.css`-szabályok; világos és sötét téma.
- **Export:** `{sema: 1, ts, adat_commit, elemek: [{id, csoport, be, forma, alap, vitatott}]}`; másolás, letöltés, visszatöltés; a választás `localStorage`-ban, `try/catch`-csel.

## Mért alap (2026-12-24, a 2026-12-13-i `pardes.db`-n; próba, nem a kivonat száma)

16 vers, 99 héber és 107 görög Strong. A blokkok HTML-je tisztítás nélkül: vers 1,2 MB, héber szó 10,3 MB (ebből a BDB-kártya 6,5), görög szó 7,1 MB (ebből a magyar Thayer 3,4).
