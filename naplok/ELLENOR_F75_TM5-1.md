RENDBEN

*Kivágás a közös ellenőri jelentésből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

## Közös rész

- **Modell:** kért `opus` (`.claude/agents/fuggetlen-ellenor.md`), tényleges `claude-opus-5-6`: egyezik. A négy menetnapló is `claude-opus-5-6`-ot ír, a commitok `Co-Authored-By` sora egyezik vele.
- **Szint:** teljes. Alap mind a négynél `c539d2e42` (a `git merge-base origin/main <fej>` ugyanezt adja).
- **Mérce:** `naplok/F75_MENET_BRIEF.md`, `naplok/F75_IRANYITAS.md`, `naplok/F75_INDITAS_HULLAM2.md`, `F75_TANULMANY_JAVITAS_BRIEF.md` 2. szakasz, az audit sorai, `naplok/TANULMANY_JAVITAS_FORRASLAP.md`, a terv 9.2 sorai.
- **Mit olvastam:** a teljes diffeket; a B, C, D tanulmány teljes szövegét a fejen; az A három tanulmányából a teljes törölt részt, a körülötte álló szakaszokat, a Sodot, a fájlvégeket, és kereséssel a többit.
- **CI (`gh pr checks`):** bukott job egyik PR-on sincs. Az utolsó lekéréskor a `feladatkovetes` a #1491-en és a #1492-n még futott, minden más zöld (az `allo-draft` kihagyott). A `futtat.py`-t ezért nem futtattam újra.
- **Kódos diff nincs:** a `code-review` skill nem futott. **Adattábla:** `git diff --numstat c539d2e42..<fej> -- '*.tsv'` mind a négynél üres, a sorszám-változás 0, bontási napló nem kell.
- **Korlát:** a külső weboldalakat nem nyitottam meg. A nevek és nézetek ellenőrzése a forráslaphoz mérve történt, nem az eredeti művekhez.
- **Tanítói keresés:** a tanítói lista minden neve (az óvatosságra intő és a mérlegelés alatti nevek is), „alkalmazás”, „tanítványság”, „nem azonosítva”, „sok kommentátor”, a hat fejen `git show <fej>:<fájl> | grep -noE`. A verziósorokon kívül egyetlen névtalálat van: `1Moz_3v7-24:143` „O. Palmer Robertson”, amely a „Roberts” minta álpozitívja (református teológus).

| PR | Ítélet | Tétel |
|---|---|---|
| #1489 | RENDBEN | 0 |
| #1490 | RENDBEN | 0 |
| #1491 | RENDBEN | 0 |
| #1492 | ELTÉRÉS | 1 |

## A. TM5.1, csak törlés (1Moz_3v1-6, 1Moz_3v7-24, 1Moz_12v1-20) — PR #1489

**Ítélet: RENDBEN**

| Pont | Eredmény | Hely | Parancs / indok |
|---|---|---|---|
| Csak törlés | OK | a három tanulmány | `git diff -U0 c539d2e42..c3c2d1476`: fájlonként egy hozzáadott sor (a 3. sor, a verziósor) és egyetlen összefüggő törölt blokk. Más mondat nem változott. |
| Törölt sorok bontva | OK | – | 3v1-6: 19 sor (négy tanító, forrásmegjegyzés, három saját pont). 3v7-24: 21 sor (három saját pont, a „Kiegészítő megjegyzés” három tanítóval). 12v1-20: 28 sor (három saját pont, három tanító). Összesen 68, a napló darabszámai egyeznek. |
| Minden törlendő hely törölve | OK | – | A közös rész keresése szerint a verziósorokon kívül 0 találat. |
| Üres vagy rossz „lásd …” | OK | `3v1-6:136`, `3v7-24:209`, `12v1-20:169` | Mindhárom a 3. szakasz meglévő ⚠️ pontjaira mutat. A törölt részre a `git grep` a main más `.md` fájljaiban sem talált hivatkozást (a `naplok/` és az `archivum/` nélkül keresve). |
| Épült-e rá érv vagy Sod | OK | `3v1-6:78-79`, `3v7-24:135-137`, `12v1-20:107-109` | Egyik Sod sem hivatkozik a törölt részre. |
| Régi verziósorok, új verziósor | OK | 3. sorok | A régiek változatlanok, az új megnevezi a törlést. |
| `TÖRLÉS-SZÁNDÉKOS` | OK | `b5cc88ad2` | A sor megvan. |
| Írási jog | OK | – | Csak a három tanulmány és `naplok/TANULMANY_JAVITAS_TM5-1.md`. |
| A napló számai | OK | napló, utolsó pont | `lekerdez.py scan`: H5175 28 igehely / 31 szó; H4196 338 / 401; H0779 52 / 63; H1288 289 / 330. Mind egyezik. |

**Látott, a hatókörön kívüli:**
- `1Moz_3v1-6:130`: a szerző „tudatos irodalmi eszközöket alkalmaz” (az *árúm* és az *arummim* szójátéka), képviselő nélkül. Ugyanezt az állítást a #1491 a 2:8-25-ből kivette, így a két tanulmány eltérően beszél róla. A #1491 naplója is jelzi; a TZ1 listájára való.
- A menetnapló többi észrevétele megáll: az *Adapa*-mítoszhoz kötött kígyó, az elavult „0. pont” önellenőrzés, és a 3:7-24 végén a lezárt kérdést nyitottnak mutató „Emberi döntést igényel” bekezdés.
