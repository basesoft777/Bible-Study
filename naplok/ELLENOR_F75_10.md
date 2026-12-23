ELTÉRÉS: 2 tétel

*Kivágás a közös ellenőri jelentésből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

## Közös rész

| pont | eredmény | hely | parancs / indok |
|---|---|---|---|
| 0. modell | OK | – | Tényleges modell: Opus 5.6 (`claude-opus-5-6`), kért: `opus`. Mindhárom menetnapló és a tartalmi commitok `Co-Authored-By` sora Opus 5.6-ot mond; a futtató session modelljét ezen túl nem tudom igazolni. |
| CI | OK (#1483, #1484) · NEM ELLENŐRIZHETŐ (#1488) | – | `gh pr checks`: #1483 és #1484 minden jobja `pass` (`allo-draft` kihagyva), a head egyezik (`ede39e9f2`, `54b02b0e0`). #1488 (`d824ca235`): bukott job nincs, az utolsó lekérdezéskor a `feladatkovetes` és az `ellenorzes` még futott. |
| írási jog (9.2 `irhato`) | OK | – | `git diff --numstat`: PR-onként csak a saját tanulmány és a saját menetnapló. Döntésfájl nincs, mert új döntés nem született. |
| adattáblák Δ | OK | – | `git diff --numstat <tartomány> -- 'adat/*.tsv' 'konkordancia/*.tsv'`: mindhárom PR-ban 0 fájl, Δ = 0; bontási napló nem kell. |
| nulla-diff hatóköre | OK | – | A nulla az adattáblákra, a motívumnaplóra, a sablonokra és a többi tanulmányra igaz; a három tanulmány szövegére nem. |
| kulcstartomány | OK | – | Kulcsszósor nem törlődött és nem jött új; a #1488-ban csak a Strong-számok alakja változott. |
| code-review | nem fut | – | A diffben csak `.md` van. |
| ⛔ (⭐-küszöb, valódi vita) | nincs | – | Egyik PR sem emel motívumszámot. A #1483 a 120 évnél „valószínűbbnek” mondja a haladékot, a szövegben megadott érvvel; ez a Peshatban eddig is így állt. |

**A kivétel keresése mindhárom fejen:** `git grep -nE "<a tanítói lista nevei>|Alkalmazás|nem azonosítva|lásd |Lásd " <head> -- <tanulmány>`. A verziósorokon kívül a tanítói nevekre, az „Alkalmazás és tanítványság”-ra és a „képviselő nem azonosítva”-ra 0 találat. Minden megmaradt „lásd …” élő helyre mutat.

**Nem futtattam:** a `tanulmany_ellenorzes.py`-t. A munkafa a main, a fej változatához másolatot kellett volna írnom. Az érintett számokat külön lekérdeztem. A forráslap külső oldalait sem nyitottam meg újra; a mérce a forráslap szövege.

## C. TM2.5, 10. menet, `genezis/1Moz_16_bovitett.md` — PR #1488

**Ítélet: ELTÉRÉS: 2 tétel**

1. **A Sod új levezetése olyan Peshat-jelenetre mutat, amely a mondat egyik szavát cáfolja.** `genezis/1Moz_16_bovitett.md:108`: „A pusztai, **névtelen**, kitaszított állapot lesz az a hely, ahol a legmélyebb istenismeret megnyílik: a Peshat második jelenetében az Úr angyala a pusztai forrásnál keresi fel Hágárt.”
   - *Bizonyíték:* ugyanaz a jelenet a 87. sorban: „személyesen, **névvel szólítja meg** ("Hágár, Szárai szolgálója")”. A „névtelen” szó régi, de a menet ezt a mondatot írta át, és most kötötte a Peshathoz. A menet az ellentmondást látta (napló, „Észrevett, nem javított”), és bent hagyta.
   - *Javaslat:* a „névtelen, ” törlése: „A pusztai, kitaszított állapot lesz az a hely …”.
2. **A Mózes-levezetés idézete nem azt igazolja, amit a mondat állít.** Ugyanott, 108. sor: „Mózes csipkebokra (2Móz 3:2-6) is **pusztai helyszínű**: Mózes a juhokat „**a pusztán túl**” hajtva jut a Hórebhez (2Móz 3:1)”.
   - *Bizonyíték:* `karoli "2Móz 3:1"`: „hajtá a juhokat a pusztán túl és juta az Isten hegyéhez, Hórebhez”. Az idézet pontos, de az olvasónak azt mondja, hogy a hely a pusztán túl van, nem benne. A Remez (95. sor) a 2Móz 3:2-6-ot az Úr angyala teofánia-mintázataként hozza, pusztáról nem beszél, így onnan sem pótolható. Az állítás maga igaz: `karoli "ApCsel 7:30"`: „megjelenék néki a Sínai hegy pusztájában az Úrnak angyala csipkebokornak tüzes lángjában”.
   - *Javaslat:* „A Remez teofánia-mintázatából Mózes csipkebokra (2Móz 3:2-6) is pusztai helyszínű: az ApCsel 7:30 szerint az Úr angyala „a Sínai hegy pusztájában” jelent meg neki.”

| kérdés | eredmény | hely | bizonyíték |
|---|---|---|---|
| 1. leletek | OK | – | Az audit két lelete, az öt Strong-szám és a kivétel elszámolva. A 4. szakaszban nincs Illés- vagy Krisztus-párhuzam, amelyet a feltételhez kellene igazítani. |
| 2. kivétel | OK | 112., 169. | l. közös rész. Az 1Móz 14-re mutató utalás törlése indokolt: a main `1Moz_14_bovitett.md`-jében „krisztof” csak a verziósorban áll. |
| 3. nevek | OK | 112. | Új név nincs, a vita két oldala szó szerint a régi. |
| 4. számok | OK | 54., 55., 57., 184., 185. | H0410 a 16:13-ban n=1, H0883 a 16:14-ben n=1, H0875 az 1Móz 16-ban n=1. Háromnál rövidebb vagy nullázatlan szám: `git grep -noE "\bH[0-9]{1,3}\b"` 0 találat. A H0875 lekérdezése csak a menetnaplóban áll, a tanulmány NAPLO-sora nem említi; az érték nem változott, ezért nem tétel. |
| 5. Sod | ELTÉRÉS (1., 2. tétel) | 108. | Illés és Krisztus helyesen feltételes, és a szöveg kimondja, hogy a P/R/D nem szól róluk. Az 1Kir 19:8-9 és a Mt 4:1 a repó Károli-szövegével egyezik. |
| állapotmondat | OK | 193. | Mind az öt elem a motívumnapló „Kulcsszavak részletesen” szakaszában áll (`motivumlog/PaRDeS_motivumok.md:448, 453, 457, 460, 463`); az `adat/motivumok.tsv` 9 motívuma között egyik sincs. |
| 6. hatókör | OK | – | Törölt: az Alkalmazás rész (3 kérdés-válasz), az elavult jegyzet (cím és 5 tétel), 1 félmondat a 112. sorban, a táblasorok régi alakja. A v2 sor változatlan. `TÖRLÉS-SZÁNDÉKOS` megvan (`9e8725bc4`). A 184–185. sor kiejtés-pótlása az E13 miatt jogos. |
| 7. magyar szöveg | OK | 108., 112., 193. | Értelmes, angol szó nélkül; a 108. sor utolsó mondata hosszú, de helyes. |

**Látott, a hatókörön kívüli:**
- 13. sor: az *inná* „16:6-ban és 16:11-ben” tér vissza; `scan H6031 --szakasz "1Móz 16"`: 16:6 és 16:9. Hamis versszám olvasói szövegben, naplózva; ugyanez áll a motívumnapló 131., 343. és 458. sorában is.
- 184. sor: H0410 = 240, a mai érték 241 szó. Naplózva.
- 123. sor: a 2Móz 3:2 idézete eltér a repó Károli-szövegétől („nem emésztetnék” helyett „nem emésztetik vala”). Naplózva.
- 125. sor: „az első és a második” eset, miközben a Remez az 1Móz 22:11-18-at is hozza. Naplózva.
