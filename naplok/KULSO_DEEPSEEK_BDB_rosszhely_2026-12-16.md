# KÜLSŐ VÉLEMÉNY (DeepSeek Pro, csak olvasó) | modell=deepseek-v4-pro | ts=2026-12-16T10:20:15+01:00

## Számok
- Hivatkozás, ahol az 1. feltétel (a szó a TAHOT/KJV szerint nincs a versben) teljesül — dedupált: **21015** (nyers előfordulás: 23023)
- Ebből a 2. feltétel is teljesül (`illesztes = nincs` + a horgony közt pontosan egy eltérő `data-ref`): **356**
  - `uj_jelolt`: 337, `mar_kezelt`: 19
  - bizonyosság szerint: `biztos` 286, `valószínű` 70
  - típusonként: konyvnev 39; fejezet 53; vers 259; tobb 5
- Csak az 1. feltétel teljesül (nem jelölt, csak a szám): **20659**

## A leggyakoribb könyvpárok (legalább 3 előfordulás)
- 2Móz→Ez: 4
- Józs→Jóel: 3

## Tíz biztos jelölt mintának
- H6 `21:18` → `Péld 21:28` (vers)
  - mi: /Psa.92.10'>92:10 ; also Prov 19:9 ; 21:18 ; א ׳לָנֶצ
  - Sefaria: href="/Psalms.92.10">92:10 ; also Pr 19:9 ; 21:28 ; לָנֶצַח א׳ <a data-r
- H6 `Ezek 22:17` → `Ez 22:27` (vers)
  - mi: ntry="נְפָשׁוֺת"> נְפָשׁוֺת &#x200E; Ezek 22:17 (strike out ᵐ5</f
  - Sefaria: rtl">אַבֵּד Dt 12:2 + 3 times; cstr. id. Ez 22:27 + etc.; Pt. מְאַבְּדִים <a data-ref="
- H6 `Job 12:13` → `Jób 12:23` (vers)
  - mi: e://2Ki.19.18'>19:18 = Isa 37:19 ; Job 12:13 ; in judgment Deut 11:4 ; <a href='bible
  - Sefaria: II Kings 19:18" href="/II_Kings.19.18">2 K 19:18 = Is 37:19 ; Jb 12:23 ; in judgment <a data-ref="Deuteronomy 11:4" href="/Deuteronomy.11.4"
- H157 `Prov 17:1` → `Péld 17:17` (vers)
  - mi: 0:17 (twice in verse); Job 19:19 ; Prov 17:1 compare 2Sam 19:7 (twice in verse); <a
  - Sefaria: Samuel 20:17" href="/I_Samuel.20.17">20:17 (×2) Jb 19:19 Pr 17:17 cf. 2
- H157 `1Sam 1:23` → `Ézs 1:23` (konyvnev, 1Sám→Ézs)
  - mi: '>Psa 34:13 ; of cupidity Hosea 9:1 ; 1Sam 1:23 ; Eccl 5:9 (twice in verse); of love of
  - Sefaria: ef="Psalms 34:13" href="/Psalms.34.13">ψ 34:13 ; of cupidity Ho 9:1 Is 1:23 Ec 5:9</a
- H157 `4:3` → `Zsolt 4:3` (konyvnev, Mik→Zsolt)
  - mi: ;; object folly, evil, etc., Micah 3:2 ; 4:3 ; Psa 11:5 ;
  - Sefaria: ּאֱהָ֑בוּ Zc 8:17 ; תֶּאֱהָבוּן ψ 4:3 ; Imv. אֱהַב־ <a data-ref="Hosea 3:1" href="/Ho
- H157 `Hosea 4:13` → `Hós 4:18` (vers)
  - mi: a>; Jer 14:10 , especially of idolatry Hosea 4:13 (where strike out <font class='
  - Sefaria: f="/Hosea.12.8">Ho 12:8 Je 14:10 , especially of idolatry Ho 4:18 (where del. הֵבוּ cf. Kö I, p. 395
- H211 `10:11` → `1Kir 10:11` (konyvnev, 2Krón→1Kir)
  - mi: le://2Ch.8.18'>2Chr 8:18 ; gold, almug- (sandal-?) wood &amp; gems 10:11 (twice in verse), compare 9:10 ; probab
  - Sefaria: n.pr. Ophir — א׳ 1 K 10:11 +; אוֹפִ֫ירָה <a data-ref="I Kings 9
- H398 `2Sam 22:26` → `2Sám 2:26` (fejezet)
  - mi: , devour, slay Deut 32:42 ; 2Sam 22:26 ; 11:25 ; 18
  - Sefaria: ֹלָם ). of sword, devour, slay Dt 32:42 2 S 2:26 ; 11:
- H430 `19:15` → `2Kir 19:15` (konyvnev, 1Kir→2Kir)
  - mi: 8.37'>18:37 , 39 (twice in verse); 19:15 (Ephr) Job 2:10 ; <a href='bible://Jer.
  - Sefaria: I Samuel 7:28" href="/II_Samuel.7.28">2 S 7:28 ; 1 K 18:37 ; 2 K 19:15 ; <a data-ref="I Chronicles 17:26" href="/I_Chronicles.17.

## Már kezelt átfedés
- `adat/bdb_igehely_javitas.tsv`: 0 · `adat/szotar_hu_javitas.tsv`: 19 · az 1. rész kimenete: 0 (összesen `mar_kezelt`: 19)

## Amit nem tudtam eldönteni / korlátok
- Az 1. feltételnek megfelelő, `illesztes = nincs`-et kapó, de a horgony által nem egyértelműen feloldott hivatkozás: 6020 (ezeket nem jelöltem, mert a 2. feltétel szigorúan „pontosan egy eltérő data-ref”-et kíván).
- A `strip_niqqud` javítva (NFKD-normalizálás: a שׁ/שׂ stb. bemutató-formák eddig kiestek, ezért a Sefaria-fájlnév md5-je rossz volt; az 1. rész Sefaria-horgony száma ezért alul-becsült lehetett, de az 1. részt nem futtattam újra).
- Az „1Sám 3:26 → Ézs 3:26” típusú könyvnév-elírást a `konyvpar` oszlop rögzíti; a visszatérő párok konverziós láncra utalhatnak.
- Újszövetségi/deuterokanonikus hivatkozás a Sefaria-táblában nem áll, ezért a 2. feltétel ott nem teljesülhet; a TAHOT az ÚSZ-t nem fedi, ezért a feltétel-1 ott csak a KJV-tanúra támaszkodhat.
