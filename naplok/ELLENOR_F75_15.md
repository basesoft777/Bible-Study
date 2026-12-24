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

## B. TM2.4, 15. menet, `genezis/1Moz_4v25-5v32_bovitett.md` — PR #1490

**Ítélet: RENDBEN**

| Pont | Eredmény | Hely | Parancs / indok |
|---|---|---|---|
| Leletek és párjaik | OK | 126., 205. sor | Az audit RÉSZBEN-lelete („néhány értelmező”) és az irányítófájl két kiegészítése javítva. A párja, az önellenőrzés névsora is: Westermann kikerült, Gill és VanderKam bekerült. Hamilton marad, mert a 124. és a 172. sorban áll. |
| Kivétel | OK | – | 0 találat a verziósoron kívül. A „lásd a 3. pont ⚠️ alpontjait” (178.) és a „lásd a ⚠️ pontnál” (60.) meglévő helyre mutat. |
| Nevek és nézetek | OK | 126. sor | A forráslap 6a pontjával szóról szóra összevetve. Gill: annyi évet élt, ahány nap van egy évben. *Cambridge Bible*: Enmeduranki és a napisten. VanderKam: a papi szerző ismerte a hagyományt, a jelképes 365 Samas tiszteletéhez fűzi. A másodlagosság ki van mondva (Orlov összefoglalása, az intertextual.bible idézetében). |
| Elutasító oldal kihagyva | OK | – | Az irányítófájl TM2.4 sora szerint: ha nincs forrás, kimarad. A forráslap 6b szerint Westermann és Hamilton nem igazolt. |
| Számok | OK | 126. sor | 365: `lekerdez.py karoli "1Móz 5:23"`: „háromszáz hatvanöt esztendő”. Új Strong-szám nincs. |
| Sod | OK | 118. sor | Nem változott, és a 365-re nem épül. A „tanulmány a számra nem épít következtetést” mondat igaz: a szám máshol csak életkorként áll (55. sor). |
| Hatókör, verziósor, `TÖRLÉS-SZÁNDÉKOS`, írási jog | OK | 3–7. sor; `02fe5164d` | Minden sor leletre vagy a kivételre vezethető vissza. Auditban rendben lévő olvasat nem került ki. A v2 változatlan. |
| Nyelv | OK | 126. sor | Értelmes, hibátlan; angol csak műcímben áll. |

**Látott, a hatókörön kívüli:**
- **Ténybeli hiba, döntést kér:** a „meghala” az 5. fejezetben nyolcszor áll, nem tízszer. Helyek: 96. sor („A formula tízszer ismétlődik”), 106. („tízszeri”), 118. (Sod: „tíz ismétlődése”). Bizonyíték: `lekerdez.py scan H4191 --szakasz "1Móz 5"`: 5:5, 8, 11, 14, 17, 20, 27, 31, `n=8 | ts=2026-12-23T17:26Z`. A menet szabályosan csak jelezte. Az érv (Énokh a kivétel) nyolccal is megáll, a javítás három szócsere.
- 150. és 193. sor: a *laqach* 967, ill. 965; ma 966 szó, 909 igehely. 192. sor: a *hithalek* 1548; ma 1549 szó, 1349 igehely.
- 159. sor környéke: angol „state-of-being” (a naplóban is áll).
- `dontesek/uj/f75-tm2-4.md`: a sor eggyel kevesebb oszlopú, mint a másik két PR döntéssora (hiányzik az érintett fájlok oszlopa). A main-en mindkét alak előfordul, a CI zöld.
