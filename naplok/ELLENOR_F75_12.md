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

## C. TM2.7, 12. menet, `genezis/1Moz_2v8-25_bovitett.md` — PR #1491

**Ítélet: RENDBEN**

| Pont | Eredmény | Hely | Parancs / indok |
|---|---|---|---|
| Leletek és párjaik | OK | 158., 184., 188. sor | Az Ef 5:31-32 levezetése a Sodban és a 4. szakasz címében, magyarázatában is megvan. Az önellenőrzés (246. sor) ezzel összhangban áll. |
| Levezetés valódi-e | OK | 135., 145. sor | A Peshat tényleg ezt mondja: „2:24: elhagyás, ragaszkodás, egy test”. A Drash is: „teremtési rendelés”, a szülő-gyermek köteléknél „erősebb az új egység”. |
| Feltételes / jelölt Sod | OK | 158. sor | „Pál olvasatában”; „Az 1Móz 2:24 maga erről nem beszél”. Új Sod-tartalom nincs, a régi túlállítás („már itt, a teremtés hajnalán magában hordozza”) kikerült. Az Összegzés (192.) csak az „apostoli »nagy titok« kijelentéséig” megy. |
| Igehelyek | OK | 158., 188. sor | `karoli "Ef 5:31"` az 1Móz 2:24 szövegét idézi. `karoli "Ef 5:32"`: „Felette nagy titok ez: de én a Krisztusról és az egyházról szólok.” |
| Proveniencia-sor | OK | 190. sor | `karoli "1Móz 2:24"`: 4 igehely (Mt 19:5, Mk 10:7, 1Kor 6:16, Ef 5:31), azonos `scope` és `forras`, `n=4`. A 【NAPLO】 alak a main más tanulmányaiban is használt. |
| Kivétel | OK | – | 0 találat a verziósoron kívül; nevesített tanító nem volt. A „lásd fent” (217.) meglévő pontokra mutat. |
| Nyelv | OK | 141., 158., 188. sor | Hibátlan; az új görög szavak mellett ott a kiejtés. |
| Verziósor, `TÖRLÉS-SZÁNDÉKOS`, írási jog | OK | 3–7. sor; `18ac22eda` | A verziósor mindkét tartalmi változást megnevezi, a commit-sor a szójáték-állítást is. |

**Kikerült, az audit által nem kifogásolt olvasat:** a Remezben (141. sor) és a 7. szakasz táblájában (240. sor) a 2:25 és a 3:1 hasonló hangzása mint „sok kommentátor szerint tudatos irodalmi szójáték a narrátor részéről”.
- Képviselője nem volt, a forráslap sem ad.
- Más mondat nem épült rá: a szándékosságra sem a Drash, sem a Sod nem hivatkozik.
- A pont nélküle is kerek: a hangzásbeli közelség mint megfigyelés maradt, a közös gyök továbbra is „nem igazolt”.
- A kivétel az irányítófájl 3. szabályából következik.

**Látott, a hatókörön kívüli:**
- 234. sor: az *ézer kenegdó* „151 / 151”; az *ézer* (H5828) száma 21 (`scan H5828`: 21 igehely, 21 szó), a 151 csak a H5048-é. Hibás szám.
- 82. és 176. sor: az *avad*–*sámar* szentély-olvasat jelzés nélkül áll („Ez nem véletlen szóhasználat”), pedig a Drash ⚠️ (1) vitatottnak mondja.
- 188. sor: a „legközvetlenebb, legexplicitebb újszövetségi visszautalás” régi túlzás: a 2:24-et a Mt 19:5 is szó szerint idézi.
- 194. sor: az „egy test — házasság mint Krisztus-egyház misztériuma” motívumcímke nem kapta meg a „Pál olvasatában” megszorítást. Csak névjavaslat, nem állítás.
- A menetnapló szerint a tábla számai „eggyel vagy néggyel” kisebbek; a H0259-nél az eltérés kettő (969, ma 971).
