ELTÉRÉS: 3 tétel

# F241-KU28.7, javítókör: újraellenőrzés a különbségre

Tartomány: `d17633380..eebfbce61` (2 commit), munkafa `D:/Claude/Bible-Study/f241-ku28-7-beiras`. A bemenet szintet nem adott; a hívó öt pontra szűkítette.
Modell: `claude-opus-5-6`, a kért modell `opus`: egyezik. A szkriptek (`scratchpad/ell2/`) csak olvasnak a munkafából; a munkafa a végén is tiszta.

*proveniencia: scope=d17633380..eebfbce61, a két tábla minden cellája, naplo.tsv 7408 élő csere | forras=ell2/{a,b,c,d,e,f}.py, folt_kapu.py, folt_szamlalo.py, szamlalo_pontossag.py | ts=2026-12-30*

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0 modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | tényleges: `claude-opus-5-6` |
| 1 H0875 sz3 (Én 4:15) | OK | `adat/bdb_szakaszok.tsv:3136`, `adat/forditasok.tsv:2716` | `… וְנוֺזְלִים מִן־לְבָנוֺן.`; a maradék öt szó eltűnt, két nyelven; a Sefaria-idézettel egyezik |
| 1 H4693 sz2 (Mik 7:12) | OK | `bdb_szakaszok.tsv:19488`, `forditasok.tsv:16643` | `… וּלְמִנִּי מ׳ וְעַד נָהָר` és utána a hivatkozás; nincs ismétlés, nincs hiány |
| 1 H4605 sz15 | OK | `bdb_szakaszok.tsv:19110` | az angolban a `b a, b a.` visszakerült; a sor eleje a main-nel azonos. A magyar szöveg nem változott, ott eddig is benne állt. |
| 1 H5251 sz3 (Zsolt 60:6) | OK | `bdb_szakaszok.tsv:21905`, `forditasok.tsv:8299` | `נָתַתָּה … נ׳ לְהִתְנוֺסֵס`, mint a Sefariában |
| 1 más cella | OK | – | `a.py`: 36 621 és 53 340 sor cellánként összevetve; csak ez a négy kulcs változott (`szoveg`, `forras_hash`, `forditas_hu`). A négy `forras_hash` az új szövegre jó. A `bdb_szakasz_hu` csak ennél a négy Strongnál változott; a másik két származtatott táblában csak a fejléc hash-e. |
| 2 `kettozes` szűrő | OK | `szures.py:77` | `b.py`: a 7408 élő cserén 0 fogás; a teszt a két rossz helyet szó szerinti szólistával várja, a hiba visszatérését fogja. `teszt_szures.py`: 5 teszt, OK. |
| 2 a `KEZI` szótár | **ELTÉRÉS (1)** | `szures.py:26` | `python eszkozok/folt_kapu.py --alap origin/main --fej eebfbce61`: **HIBA, kilépési kód 1**: „új kódbeli javítószótár: KEZI; a leltár befagyasztva”. A `d17633380` fejen ugyanez RENDBEN, kód 0. Ez az E49 kapu, a `futtat.py:479` hívja, tehát a PR CI-je ezen bukik. |
| 2 „Micah” | OK, de hiányos: **ELTÉRÉS (2)** | `lista.py:54` | A „Micah” most jól oldódik fel. Ugyanez a hiba más teljes könyvneveknél megmaradt: `Psalm` (392 hivatkozás), `1 Kings` (108), `Numbers` (98), `Cant` (91), `1 Chronicles`, `Ezekiel`, `Leviticus`, `Nehemiah` és mások. Ezeknél a kód az előző könyvet viszi tovább. |
| 2 a (2) hatása a beírt adatra | nincs adathiba | – | `d.py`, `e.py`: 133 élő angol cserénél más vers kerülne a próbába. Újrapróbálva 98 átmegy, 33-ban nem héber szó változik, 2 „nem eldönthető” volna: napló 04287 és 04289 (H5449, `נשֵֹׁא` → `נֹשֵׂא`). Mindkettő a Sefaria szerint jó. A magyar párokat és az elutasított sorokat nem próbáltam újra. |
| 2 teszt-lefedettség | OK, megjegyzéssel | `teszt_szures.py` | A „Micah” javításnak nincs tesztje. A `teszt_szures.py`-t sem a CI, sem más szkript nem hívja (`grep -rn teszt_szures .github eszkozok`), tehát csak kézzel fut. |
| 3 `olvasott_folytatas.tsv`, 8 sor | OK | `folytatas_jelolt.py:62` | `a.py`: az ítélet és az indok mind a 28+2 sorban változatlan, csak 8 hash más. Mind a nyolcnál azonos az előző sor vége (60 jel), és az első eltérés a 34. jel után van (34–776). Az ítélet tárgya nem változott. Nem tesztgyengítés. |
| 3 `hibaok_kivetel.tsv`, 15 törölt sor | OK | – | `a.py`: mind a 15 Strong zárójele a mai angol szövegben párban áll (pl. H3318 230/229 → 230/230). `c.py`: a páratlan szócikkek halmaza 513 → 497, új páratlan 0, elavult kivétel 0. Hét helyet a Sefaria-idézettel is összeolvastam (H0533, H3318, H3800, H3850, H4743, H6371, H7519): mind valódi helyreállítás. Nem tesztgyengítés, a kivétellista szigorodott. |
| 4 `hibaokok.tsv` `utana` = 513 | **ELTÉRÉS (3), kicsi** | `adat/hibaokok.tsv`, BDB-ZAROJEL sor | `folt_szamlalo.py --ok BDB-ZAROJEL`: 497. **Kapu nem bukik rajta:** az E51 a tárolt értéket nézi (`--allapot`: 0 HIBA), az E49 csak új sornál kéri, hogy ki legyen töltve. A tárolt és a mért számot csak a kézi `folt_kapu.py --futtat` és `szamlalo_pontossag.py --futtat` veti össze; egyik sincs a CI-ben. Elavult szám, egy sorban javítható. |
| 5 JELENTES.md számai | OK | `JELENTES.md:3`, `:9–16` | `b.py`: 7415 csere − 7 visszavonás = 7408 = 4425 + 2983; mind a 12 fajtaszám egyezik. `eredmeny.tsv` 8692 = 5035 + 3657; 8692 − 1284 = 7408. Minden élő cseréhez van eredménysor. |
| 5 `eredmeny.tsv` fejléce | OK | `eredmeny.tsv:1` | az első kör 4. lelete javítva |
| a szerző tesztnaplója | OK, megjegyzéssel | `jav1/z_teszt_folt_szamlalo.log` | „FAILED (errors=2)”: mindkettő `WinError 1314`, a gépen nincs jog symlinkhez. Nem a változás okozta; a zárójeles teszt nincs a bukottak közt. |
| táblák sorszáma | OK | `adat/` | `hibaok_kivetel.tsv` 708 → 693 (−15, mind BDB-ZAROJEL); a két fő táblánál 0. A −15 bontása a JELENTES „Rögzített” részében áll. |
| A1–A6 | OK | – | nincs tanulmány, motívum- vagy értelmező réteg a diffben |
| code-review skill | NEM ELLENŐRIZHETŐ | – | nem futott: a hívó takarékos, öt pontra szűkített ellenőrzést kért; a két kódfájlt kézzel és méréssel néztem |
| CI a head-re | NEM ELLENŐRIZHETŐ | – | `gh run list --commit eebfbce61…`: nincs futás. A teljes `futtat.py`-t nem futtattam (hosszú teszt nem kellett); csak az E49 és az E51 kapuját hívtam. |

## Az eltérések súly szerint

1. **Merge előtt javítandó:** a `KEZI` szótár miatt az E49 kapu bukik. Az adat jó, a kód formája tilos. A három helyet nem kódbeli szótár, hanem például a lánc naplómappájában álló, verziózott lista adhatná; átnevezéssel megkerülni nem volna jó. A `teszt_szures.py` a `szures.KEZI`-re hivatkozik, azt is igazítani kell.
2. A 2. adag előtt: a többi teljes angol könyvnév is kerüljön a `lista.py` `KONYV` szótárába, teszttel. Az 1. adag beírt adatát nem rontotta el.
3. Az `utana` értéke 497-re, proveniencia-sorral. Nem gátol.

## Amit nem ellenőriztem

- A 15 törölt kivételből nyolcnál csak a zárójelek számát néztem, a szöveget nem olvastam össze.
- A JELENTES „a teljes medencén még 8 fogás” és „256 beírt sor” állítását nem számoltam újra. A „Micah” hatására az angol oldalon 171 sort mértem; a 256 a magyarral együtt értendő.
