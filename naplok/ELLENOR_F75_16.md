ELTÉRÉS: 1 tétel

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

## A. TM1.3, 16. menet, `genezis/1Moz_6v1-8_bovitett.md` — PR #1483

**Ítélet: ELTÉRÉS: 1 tétel**

1. **A *yadon*-lelet párja a 2. szakaszban a régi állítást hordozza** (kis súlyú). `genezis/1Moz_6v1-8_bovitett.md:106`: „amely az emberben "marad" vagy "perel" (**a gyök jelentése vitatott**, lásd ⚠️ lent)”.
   - *Bizonyíték:* a menet a 135. sorban ezt írja a helyére: „vitatott, mit jelent az **igealak**”, és a 199. sorban a „gyöke” szót „jelentése”-re cserélte. A 106. sor viszont a javított pontra mutat, és mást mond, mint az. A ⚠️ pontban már nincs vitatott jelentésű gyök: a דין jelentése adott, a „marad” olvasatot a NET jegyzete nem gyökre vezeti vissza. A napló a 2. szakasz megjegyzését „egybehangzónak” mondja; ez erre a félmondatra nem áll.
   - *Javaslat:* „(az igealak jelentése vitatott, lásd ⚠️ lent)”.

| kérdés | eredmény | hely | bizonyíték |
|---|---|---|---|
| 1. leletek | ELTÉRÉS (1. tétel) | 106. | A 4 lelet a naplóban elszámolva; a 199. és a 205. sor igazodott, a 106. nem. |
| 2. kivétel | OK | – | l. közös rész; a 6. szakaszban nincs csonka cím vagy számozási hézag. |
| 3. nevek, nézetek | OK | 136., 137., 141. | Keil–Delitzsch = forráslap 2a; NET Bible, 5. jegyzet = 2b; Josephus 1.3.2 = 2d. A forráslap mindhármat elsődlegesnek mondja, másodlagos jelölés nem kell. A דור gyök elhagyása is a 2b-ből következik. |
| 4. számok | OK | 222., 233. | `lekerdez.py scan H7307`: „348 igehely, 378 szó-előfordulás”; `n=348`. A tanulmány a kettőt külön nevezi meg. H7307 az 1Móz 6:1-8-ban n=1, H1777 a 6:3-ban n=1, `lxx-hid "1Móz 6:3"` n=31, benne G2650: egyezik a naplóval. |
| 5. Sod | OK | 126. | A Sod nem változott, és nem épít sem a *yadon*, sem a 120 év vitájára. A Peshat (114.) mindkét 120 éves olvasatot nyitva hagyja. |
| 6. hatókör | OK | – | Törölt: az Alkalmazás rész (cím és 4 pont), 2 vitatott bekezdés régi alakja, 1 utaló sor, 1 önellenőrző sor, 1 táblasor régi alakja. Mind leletre vagy a kivételre megy vissza. A v2 sor változatlan. `TÖRLÉS-SZÁNDÉKOS` megvan (`ede39e9f2`). |
| 7. magyar szöveg | OK | 135–141. | Értelmes, angol szó csak műcímben áll. |

*A kapitánynak, nem tétel:* a „marad” olvasat egyetlen képviselője a NET Bible fordítói jegyzete, szerző neve nélkül. A forráslap ezt adja, ezért elfogadtam; ha a „szövegmagyarázó vagy tudós” szabályt szigorúan érted, ez a te döntésed.

**Látott, a hatókörön kívüli:**
- 220. sor: H1121 = 4941, a mai érték 4943 szó. 223. sor: H1320 = 269, a mai érték 270 szó. A menet naplózta; igazoltam.
- 239–246. sor: „Motívum-napló frissítésre váró elemek” és „Szólj, ha …”. Naplózva.
- 77. sor: a Károli-idézet vége „legyen tehát az ő ideje száz húsz esztendő”, a repó Károli-szövege (`karoli "1Móz 6:3"`) „legyen életének ideje száz húsz esztendő”. A menet naplójában nincs benne.
