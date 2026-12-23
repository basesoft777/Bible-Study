RENDBEN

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

## B. TM2.6, 11. menet, `genezis/1Moz_2v4-7_bovitett.md` — PR #1484

**Ítélet: RENDBEN**

| kérdés | eredmény | hely | bizonyíték |
|---|---|---|---|
| 1. leletek | OK | 86., 118., 120. | Az audit egy RÉSZBEN-lelete javítva. A 4. szakasz párja feltételes jelölést kapott, a kontraszt két felét szétválasztja. A 63., 122. és 159. sor Pál saját érvelését írja le, helyes maradt. |
| 2. kivétel | OK | 146–150. | l. közös rész; a 146. sor „lásd fent (Wenham vs. Walton …)” hivatkozása élő (80–82. sor). |
| 3. nevek | OK | – | Új név vagy új nézet nincs. |
| 4. számok | OK | 88. | `kollokacio G5590 G2198` n=4 (1Kor 15:45, Jel 20:4, Zsid 4:12, Zsid 10:38); `lxx-hid "1Móz 2:7"` n=25, a vers vége εἰς ψυχὴν ζῶσαν. Az n=25 szó, az n=4 vers; ezt csak a napló mondja ki. A tanulmány egyik számra sem épít állítást, ezért nem tétel. |
| 5. Sod | OK | 72., 86. | A Peshat tényleg azt mondja, hogy az ember „maga vált élőlénnyé a por és az isteni lehelet találkozásában”; a 63. sor tényleg a LXX-kifejezésről és Pálról szól. Az utolsó Ádámra mutató olvasat „Ha …” alakú. Új Sod-tartalom nincs, az új mondatok szűkítenek. |
| 6. hatókör | OK | – | Törölt: az Alkalmazás rész (3 kérdés-válasz) és a tanítói rész (1 motívumsor, 3 tanító), a Sod régi bekezdése, 2 sor a 4. szakaszban. A v1–v4 sorok változatlanok. `TÖRLÉS-SZÁNDÉKOS` megvan (`82d74e7db`). |
| 7. magyar szöveg | OK | 86., 120. | Értelmes, nyelvtanilag hibátlan, angol szó nélkül. |

**Látott, a hatókörön kívüli:**
- **100–102. sor, Jób 10:8-9: hamis lexikai állítás, olvasói szövegben; döntést kér.** „Jób szó szerint ugyanazt a gyökeret (*jacar*) használja”. `scan H3335 --szakasz "Jób 1:1-42:17"`: n=0. A közös szó a „por” (H6083, Jób 10:9, n=1). A menet naplózta, a javaslata jó. A `CLAUDE.md` szerint hamis olvasói tartalom nem vethető el, ezért a TZ1 listájára vagy külön javításba kell kerülnie. A 96. sor bevezetője („lexikailag is közvetlen”) ugyanezt érinti.
- 140. sor: a „toldot” „összesen tízszer”; `scan H8435` a Genezisben 13 igehely. Naplózva.
- 134. sor: angol „later” szó a magyar mondatban („a megtestesülés later teológiai lehetőségét”). A menet naplójában nincs benne.
