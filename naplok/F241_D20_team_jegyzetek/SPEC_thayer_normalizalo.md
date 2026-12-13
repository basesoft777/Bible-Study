# SPEC — a Thayer magyar szövegének determinisztikus normalizálója (DT-F241aa K46, DT-F241v K39, DT-F241w K42)

proveniencia: scope=17 220 Thayer-szakasz magyar szövege (`adat/forditasok.tsv` `Thayer`, `sz<n>`, a B78 cseréivel; a K40 sorok már benne) | forras=`eszkozok/folt_szamlalo.py` `thayer_hu` + a scratchpad szkriptjei (`C:\Users\bases\AppData\Local\Temp\claude\s\513276596537\scratchpad\`: `thayer_normalizalo_ref.py` a referencia-implementáció, `s_fin.py` a teljes mérés, `s_ut.py` a példák) | ts=2026-12-12. A repóban semmi nem módosult.

## 0. Mért összkép (a referencia-implementációval, a teljes adaton)

| mérés | előtte | utána |
|---|---|---|
| THAYER-IDEZOJEL-ANGOL (számláló) | 779 | **0** |
| THAYER-NEVALAK-ANGOL (számláló) | 533 | **0** |
| THAYER-ZAROJEL-SZETES (számláló) | 177 | **0** |
| érintett szakasz-szöveg | | 1315 / 17 220 (jel 269, név 464, idézőjel 649; átfedéssel) |
| idempotens (kétszer futtatva ugyanaz) | | igen |
| a B78-nyersjel-kapu és a zárójel-párosság (`nyersjel_talalatok`, `zarojel_hibak`) | 0 hiba | 0 hiba, szakaszonként azonos |

Tartalmi/ellenőrzési kérdések (a gazdának és a szerkesztőnek): a 9. szakasz.

## 1. Hol: a lánc gyökere

**Igazolva:** a lapgen a Thayer `forditas_hu`-t egyetlen helyen olvassa: `eszkozok/lapgen/bemenet/gerinc.py:661–662` (`forditasok.nyers('Thayer', …)`), a B78 cseréje `gerinc.py:664` (`hu = jav.javit('Thayer', strong_kod, kulcs, f[0]) if f and f[0] else None`), a `thayer_fa` (`gerinc.py:648`) adja tovább a szakasz-ötöst (`…, hu, angol, kulcs`; `gerinc.py:667`) és a nyersjel-kaput (`gerinc.py:669–670`). Minden további lapgen-fogyasztó ezt a `fa`-t kapja: `thayer_tagolatlan` (`gerinc.py:675`, fej-glossza, `thayer_fej_forrasszoveg` `:689`), `kartya_lap.py:214/360/565` (`szotari_glossza.thayer_glossza`), `kartya.py:739`. Tehát **egy hívás elég**:

```python
# gerinc.py:664 — közvetlenül a B78 után (a sorrend kötelező, l. 8. szakasz)
hu = jav.javit('Thayer', strong_kod, kulcs, f[0]) if f and f[0] else None
hu = thayer_normalizalo.normalizal(hu) if hu else None          # ÚJ
```

- Mező/szöveg: csak a szakasz-sor magyar szövege (`forditas_hu`, a `fej` és minden `sz<n>` sor). Az angol forrás (`thayer_szakaszok.tsv`), a `forditasok.tsv` és a `forras_hash` nem változik (DT28).
- Új modul: **`eszkozok/lapgen/bemenet/thayer_normalizalo.py`** (csak `re`; a `szotar_javitas.py` mellé; import: `from lapgen.bemenet import thayer_normalizalo` a `gerinc.py:29` mellett). Nyilvános függvény: `normalizal(szoveg) -> str`; a három lépés külön is hívható (`szetesett_jel`, `nevalak`, `idezojel`), a tesztekhez és a számlálóhoz.
- **A számláló ugyanezt hívja** — különben a számláló nem csökken: `eszkozok/folt_szamlalo.py:97` (a `thayer_hu` `javit(…)` sora):
  ```python
  ki[(st, r['jelentes_szam'])] = normalizal(javit(jav, ('Thayer', st, r['jelentes_szam']), r.get('forditas_hu') or ''))
  ```
  az importja a meglévő mintára (`folt_szamlalo.py:301`, `sys.path.insert(0, ITT/eszkozok)` után `from lapgen.bemenet.thayer_normalizalo import normalizal`), függvényen belül. Javasolt kapcsoló: `thayer_hu(gy, nyers=False)` + `--nyers` parancssori jel, hogy az „elotte” érték (779/533/177) reprodukálható maradjon (a számláló a kódot a `ITT`-ből, az adatot a `--gyoker`-ből veszi, így a normalizáló az „elotte” mérést is 0-ra vinné).
- A normalizáló a `thayer_hu`-n át **minden** Thayer-számlálót érinti (`THAYER-FORRAS-OCR`, `-SZORA`, `K40AdatTeszt`): ezek mintái nem tartalmaznak `'`, `>`, névalakot, tehát értékük nem változik (a `teszt_folt_szamlalo.py` futtatandó).
- **Más fogyasztó:**
  - `eszkozok/szotari_glossza.py:165` `_IDEZET_RX = „([^„”]{3,400})”`: a `_idezett_jelentes` (`:168`) az első olyan „…” idézetet veszi glosszának, amelyben nincs görög/héber betű és ≥2 „magyar” szó (az `[A-Za-z…]{2,}` az angolt is annak veszi). A csere után **új „…” idézetek lépnek be**: mérve a `thayer_glossza('', '', hu)` 196 szakaszon változik (felső becslés: jel/címke nélkül; a címke a glosszát felülírja), ebből ≥15 angol jellegű új glossza („the wrong which he hath done”, „in the green tree”, „captain of the temple”). → tartalmi kérdés (9/1.).
  - `eszkozok/olvaso_szerver/lekerdezesek.py:984–989` (`magyar_gorog`) és `:1073` (`forditas_bejegyzesek`) a `forditasok` DB-táblát nyersen olvassa, a B78-at sem alkalmazza (grep: az olvasó-szerverben nincs `szotar_hu_javitas`/`b78`); `blokkok.py:2498–2505` ebből számol glosszát. Az olvasó tehát **nem kap** normalizált szöveget. A feladat köre a lapgen; ha az olvasónak is kell, a hívás a `magyar_gorog` sorain (`lekerdezesek.py:989`) lenne — szerkesztői/integrátori kérdés (9/6.), nem része ennek a specifikációnak.
  - `eszkozok/lexikon_general.py` (régi generátor, `:4096`, `:4246`): nem érintett (nem hívja a `thayer_fa`-t).
  - `adat/thayer_vers_jelentes.tsv`: nincs magyar szövege (mérve: 0 idézőjel-találat), nem érintett.

## 2. A három szabály egy-egy mondatban

- **K46 (idézőjel):** a `'` és a `` ` `` jelet a szövegen belül *nyitóként* (szóköz/szövegkezdet/`( [ „ — –` után, amit nem követ szóköz-végű szövegvég) vagy *záróként* (egyéb helyzet, amit nem követ betű) veremmel párosítjuk; a páros jelek `„…”`-re cserélődnek (egy már nyitott „…” vagy egy külső pár belsejében `»…«`-re); a szón belüli aposztróf, a görög elízió/kerajá, a birtokos többes, a `Név.'s` és minden páratlan jel változatlan marad.
- **K39 (névalak):** a 17 angol szerzőnév (`Aeschylus … Aristotle`) → a táblázat magyar alakja, ha a név nem modern szótár címében/szerzőjeként áll (`NEVALAK_RX` védelem), és a magyar `tól/től/nál/nél` rag változatlanul átvihető a névre tapadva.
- **K42 (elárvult „>”):** minden `>` törlődik, amely közvetlenül nem szóköz előtti-utáni relációjel (`>` előtt nem szóköz, `-`, `=`), és nincs hozzá nyitó `<`; a `( x )` szóközös alak `(x)`-re szűkül.

A **sorrend** a `normalizal`-on belül: `szetesett_jel` → `nevalak` → `idezojel` (a név védelme a nyers `Sophocles'`-ra támaszkodik, az idézőjel-csere ezt nem érinti; mindhárom önállóan idempotens).

## 3. Idézőjel-szabály (K46) — pontosan

**Jelek:** csak U+0027 `'` és U+0060 `` ` `` (a backtick **csak nyitó**, 54 pár). Nem érintett: `’` (3, egy sem idézőjel), `´` (8, görög hangsúlyjel), `ʼ`, `′`, `"`, meglévő `„ ” » «`.

**Szomszéd-osztályok** a jel előtti (`p`) és utáni (`n`) karakterre: `B` szövegkezdet/-vég, `S` szóköz, `G` görög betű (U+0370–03FF, U+1F00–1FFF), `L` egyéb betű (latin, héber…), `D` számjegy, egyébként maga a karakter. A döntési sorrend (a referencia-implementáció `idezojel_parok`-ja szó szerint):
1. `` ` `` → nyitó (verembe).
2. `p ∈ {B, S, (, [, „, —, –}` és `n ≠ B` → **nyitó** (verembe).
3. `p = -` → marad (`el-'Aziriyeh`).
4. `p = L`, `n = L` → marad (szón belüli: `Winer's`, `Philo's`, `WH's`; **1709**). *A „toldalékos zárás” (`'x'ban`) az adatban nem fordul elő betűvel tapadva, csak kötőjellel (`'rá'-hulló`: ez záró, `n = -`).*
5. `p = L`, `n = S`, és a jel előtti szöveg `Sophocles|Harpers|Stephanus|Hesychius|Gesenius|Christus`-ra végződik → marad (birtokos többes: `Sophocles' Lexicon`; **89**).
6. `p = .`, `n = L` → marad (`Alex.'s Kitto`, `Tdf.'s`; **29**).
7. `p = G` és `n ∈ {S , ; . )}`: ha a verem üres, vagy a jel után (szóközök átlépve) görög betű áll → marad (elízió `ἀφ' ὑμῶν`, kerajá `θ'.`, `β'`; **602**); különben záró.
8. `n = L`, `p ≠ L`: ha a verem üres és `p = ,` → **nyitó** (`,'túlbőség,'`); ha a verem üres → marad (kétes); egyébként záró (`rechtweisen,'welche`).
9. egyébként: ha a verem nem üres → **záró** (a verem tetejével párosít); ha üres → marad (kétes).
10. a végén a veremben maradt nyitók maradnak (kétes).

**Csere:** minden pár nyitója/zárója `„`/`”`, ha a nyitó helyén nincs nyitott „…”/külső pár; ha van (meglévő `„` még nem zárt, vagy a külső `'…'` pár belsejében), `»`/`«`. A szám a kimenet-mélység-számláló: a meglévő `„`/`”` is növeli/csökkenti (a 6 kiegyensúlyozatlan szövegnél a mélység 0 alá nem megy). Mérve: **29** belső pár lett »…« (27 meglévő „…” belsejében, 2 `'…'` belsejében: G0386 sz3, G2993 sz2).

**Mért eredmény:** **901 pár** (847 aposztrófos + 54 backtickes; a mai számláló 779-et lát, 122-t nem: hosszú >60 jel, backtick-nyitású, kötőjeles/toldalékos), 649 szöveg; megmaradó jel: 2472 = 1709 szón belüli + 602 görög + 89 birtokos többes + 29 `.'s` + 2 kötőjeles (`el-'Aziriyeh/'Azir`) + **41 kétes**. A számláló mintája (`folt_szamlalo.py:288`, `(?<![\w’'])'[^'\n]{2,60}'(?![\w])`) a normalizált szövegen **0**; egy szigorúbb minta (`(?<![\w’'])['`][^'`\n]{2,400}'(?![\w])`) a nyers szövegen 893, utána 4 (mind kétes: G3904 sz5, G5546 sz2, G0333 sz2, G2960 sz4 — nyitott, záró nélküli `'`). Ajánlás: a számláló mintája maradjon (a normalizáló őre), de a **kétes lista** külön gépi kimenet legyen.

**Pontosság-lelet:** a mai számláló aposztróf-álpozitívja 0/779 (a lookbehind/lookahead elég), a javasolt szabály a többletet (122 pár) is pontosan fogja: a jelölt (hosszú >110 karakteres, többmondatos, belső `'`, `s'`-záró) párokat átnéztem: valódi idézetnek látszanak, téves párt nem találtam (a leghosszabb 324 karakter, G4151 sz13); a teljes 901-et nem olvastam végig.

**A 41 kétes jel (nem cserélődik; kulcs: strong szakasz):** G4160 sz5 (`Winer('s`), G4314 sz17 (záró nyitó nélkül), G1325 sz17, G1492 sz19, G5485 sz4, G3568 sz9, G5610 sz6, G5457 sz9, G3686 sz4, G1427 sz2, G4624 sz4, G5486 sz2, G2836 sz2 (egyetlen backtick), G4327 sz3, G4295 sz6, G4559 sz3, G3308 sz2, G3904 sz5, G3886 sz2, G5287 sz6, G0110 sz2, G3924 sz3, G4451 sz2, G5546 sz2, G0333 sz2, G0817 sz2, G1456 sz2, G2383 sz2, G2960 sz4, G3948 sz4, G0127 sz2, G0466 sz2, G0610 sz2, G1126 sz2, G1493 sz2, G2773 sz2, G3071 sz2 (`('56)` évszám-elízió), G4067 sz2, G4424 sz2 (`d' Acre`), G5436 sz2 (`Phyg'-elus`), G1487 sz27. Jellemzően a forrás elveszett záró vagy nyitó jele (9 db `'Teaching…` nyitó a Didakhé-hivatkozásokon); a hely nem állítható vissza determinisztikusan. Kezelés: marad; ha a szerkesztő kéri, B78-sor (a hiányzó jel pótlásával) — nem része a spec-nek.

**Két döntés-közeli pár:** G1007 sz2 (`az 'ayin ע szigmává ς' cseréjével`) és G1048 sz2 (`az 'ayin ע képviselője a gamma γ'`): a szabály `„ayin ע szigmává ς”` / `„ayin ע képviselője a gamma γ”` alakot ad (a nyitó az `'ayin` átírás-jele, a pár értelmezhető). Ha ez nem kell, két B78-sor.

## 4. Névalak (K39)

**Tábla** (a 17 név; a `adat/thayer_sigla.tsv` `antik szerző` soraiból; az első 11 a K39-tervezet sorai, az utolsó 6 már `besorolt`):

| angol | magyar | forrás |
|---|---|---|
| Aeschylus | Aiszkhülosz | új sor |
| Sophocles | Szophoklész | új sor (a modern E. A. Sophocles-szótár védett) |
| Euripides | Euripidész | új sor |
| Diodorus | Diodórosz | új sor |
| Aelian | Ailianosz | új sor — **vitás, l. 9/2.** (a tervezet: Aelianus) |
| Demosthenes | Démoszthenész | új sor |
| Aristophanes | Arisztophanész | új sor |
| Strabo | Sztrabón | új sor |
| Theophrastus | Theophrasztosz | új sor |
| Pindar | Pindarosz | új sor |
| Hesiod | Hésziodosz | új sor |
| Homer | Homérosz | meglévő `besorolt` |
| Polybius | Polübiosz | meglévő |
| Lucian | Lukianosz | meglévő |
| Thucydides | Thuküdidész | meglévő |
| Xenophon | Xenophón | meglévő |
| Aristotle | Arisztotelész | meglévő |

**Adat (ha a spec kéri, mi írjuk be):** az 11 új sor a `K39_nevalak_sigla_sortervezet.tsv`-ben kész (`C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_3067497c-3492-4566-a4d7-d23553ad0de3\K39_nevalak_sigla_sortervezet.tsv`, 11 sor, séma: SEMA 2.37). Teendő a beíráskor: (1) az `allapot` `javaslat` → `besorolt`, a `besorolas_proveniencia` jóváhagyás-tagja a DT-F241v-re mutat („szerkesztői döntés … 2026-12-12”); (2) az `Aelian` sor `magyar_alak`-ja a 9/2. válasza szerint; (3) a `sigla_gyujt.py --ts` a számoszlopokat írja, a `tipus`, `jelentes`, `magyar_alak`, `allapot`, `besorolas_proveniencia` kézi oszlopokat nem bántja (a fájl fejléke szerint) — beírás után az eszközt egyszer újra kell futtatni a számoszlopokhoz. Következmény: a `16_sigla` fordítási kapu (`thayer_kapuk.py`) a `besorolt` sorokra gátol → a jövőbeli újrafordítás Aiszkhülosz-t kell tartalmazzon (ez a kívánt irány).
**A normalizáló nevei:** **explicit lista (`NEVTABLA`, 17 elem)**, nem a teljes `antik szerző` táblázat: a tábla `Josephus`-ot (744 angol alak, `változatlan`), `Philo`-t (2, de csak `Philo's Lehre`), `Plato`-t (3: `Lex. Plato`, `Jowett's Plato`) és rövidítéseket (`Luc.`, `Cass.`, `Athen.`) is tartalmaz, ezeket a normalizáló nem érintheti. Gépi konzisztencia-teszt: mind a 17 név szerepel a `thayer_sigla.tsv`-ben `besorolt` állapotban, a `magyar_alak` egyezik a `NEVTABLA`-val (így az adat és a kód nem csúszik szét). Ha a gazda a táblát adatként olvassa, új B-azonosító kell az `adat/lapgen_bemenetek.tsv`-be (a B78 sorának mintájára, `lapgen_bemenetek.tsv:74`) és a `naplok/F218_referencia.tsv` `uj_bemenet` sora (a hash-őr, 6. szakasz); a konstans + teszt út ezt megtakarítja.

**Minta (a modern szótár védelme):** a `folt_szamlalo.py:250` `NEVALAK_RX`-szel azonos védelmek, **egy forrásból** (a normalizáló modul exportálja a védelmi mintát, a `NEVALAK_RX` ebből épül, a `teszt_folt_szamlalo.py` `NevalakTeszt` esetei változatlanul zöldek maradjanak):
```
(?<!Lex\. )(?<!Lexicon )\b(NÉV)(?P<rag>tól|től|nál|nél)?\b
(?!'?s? ?,? ?(?:Lexicon|Glossary|Lex\b|Gloss))(?! \(Lexicon)(?! professzor)(?! pedig Lex)
```
Csere: `TABLA[név] + rag`. A mérés a védett helyeket sértetlenül hagyja: 127 `Sophocles` (E. A. Sophocles `Lexicon/Glossary/Lex.`, `professzor`, `Ellendt Lex. Sophocles`), 13 `Lex. Homer`, 3 `Lex. Polybius`, 1 `Lex. Euripides`, 1 `Aristotles Rhet.` (Cope műcím, `\b` nélkül) — a normalizált szövegben a maradék minden `Sophocles|Homer|Polybius|Euripides|Aristotle` ilyen védett környezetben áll (mérve, 0 más).

**Mért:** 533 szó-egész találat (a mai számláló) + **49 ragos** (`Aeschylustól` 22, `Sophoclestől` 7, `Diodorusnál` 4, `Aristophanestől` 4, `Pindartól` 3, `Theophrastusnál` 2, `Euripidestől` 2, `Hesiodtól` 1, `Theophrastustól` 1, `Hesiodnál` 1, `Aeschylusnál` 1, `Aristophanesnél` 1) = **582 csere**, 464 szövegben. A ragos alakokat a mai `\b…\b` minta **nem** látja (nem számítja bele az 533-ba, és `\b` nélkül sem cserélné): ezek „angol tő + magyar rag” hibridek.
**Toldalékszabály (mért, nem tartalmi kérdés):** a rag a névre tapadva változatlan marad (`Aeschylustól → Aiszkhülosztól`, `Diodorusnál → Diodórosznál`, `Sophoclestől → Szophoklésztől`): mind a 49 esetben a rag magánhangzó-illeszkedése már egyezik az új név utolsó magánhangzójával (a magyar alak is -sz végű; `sz+t`, `sz+n` nem hasonul), tehát nincs illeszkedési javítás; más rag (`-ról`, `-hoz`, `-é`…) 0 esetben fordul elő a 17 névnél (mérve: minden `NÉV[betű]*` toldalékos alak az előbbi 12 + az új magyar tövek). Javasolt számláló-bővítés: a `NEVALAK_RX` kapja meg a `(?P<rag>…)?` ágat, így a ragos alakok is mérődnek (elotte 582, utána 0); ha a gazda nem bővíti, a számláló 533 → 0.
**Nem része (jelzem):** a már magyar, de eltérő alakok: `Aelianus` 98 (+`Aelianusnál` 3), `Strabó…` 5, `Pindaros` 3 (a `Pindarosz` 206 mellett) — ezeket a K39 nem említi; az Aelian-kérdéssel együtt döntendő (9/2.).

## 5. A „>” és a zárójel (K42)

**Mért (mind a 17 220 szövegben):** 342 db `>` 268 szövegben, **0 `<`**, 0 `&gt;`, 0 `->`, 0 `=>`, 0 `→`, 0 `>=`. A `>` előtti karakter: számjegy 316, pont 5 (`k.>`, `f>.`), betű 1 (`ψααδα>`) → soha nem szóköz; utána: `;` 138, `)` 89, szóköz 64, `,` 18, `.` 12 (+1 `L.`), betű 10 (`25>k.`), `]` 3, `:` 1, `(` 1. A számláló mintája (`folt_szamlalo.py:264`, `\( [^()]{1,80} \)|>[;,.]`) ebből 173-at fog (138 + 18 + 13 + 4 `.;`), a maradék **169** számlálón kívüli ugyanez a jelenség (a `C_zarojel.md` 173 + 169 egyezik; a K42 döntés mindet törli, a számláló nem látja).
**Szabály:** a `>` törlése, ha (a) közvetlenül előtte nem szóköz és nem `-`, `=` áll (`Che Du > = hírné`, `a > b`, `->`, `=>` marad), és (b) a szövegben nincs hozzá megelőző, lezáratlan `<` (a mai adatban sosem; védelem jövőbeli HTML-re). Mivel a `>` mindig egy nem szóköz karakterhez tapad, törlés után **nincs szóköz-takarítás**: `Ján 5:25>; ἵνα → Ján 5:25; ἵνα`, `8:18> (L T WH → 8:18 (L T WH`, `(Ps. 34:23>) → (Ps. 34:23)`, `[2 Esdras 7:43>] → [2 Esdras 7:43]`, `10:25>k. → 10:25k.`, `13>:) → 13:)`.
**Zárójel-szóköz:** `re.sub(r'\( ([^()\n]{1,80}) \)', r'(\1)', …)` — pontosan a 4 mért hely: G1335 sz2 `( Sir 6:34 )`, G2317 sz2 `( Sir 1:22 )`, G2431 sz2 `( Sir 13:25 )`, G5101 sz9 `( Lachmann, )` → `(Lachmann,)`. Az egyoldali `( L T Tr WH)`, `(vö. )`, `( )` alakok (kb. 400 hely, hiányzó hivatkozás) **nem** tartoznak ide, a szabály nem érinti őket. A zárójel-párosság (`zarojel_hibak`) szakaszonként nem változik (mérve 0 eltérés).

## 6. Elfogadási próba

**Számlálók** (a `folt_szamlalo.py --ok …` a normalizálóval, a K40/B78 sorokkal együtt): THAYER-IDEZOJEL-ANGOL **779 → 0**, THAYER-NEVALAK-ANGOL **533 → 0** (a ragos bővítéssel 582 → 0), THAYER-ZAROJEL-SZETES **177 → 0**. A számlálók után az `adat/hibaokok.tsv` `utana` mezője 0, az `elotte` marad (a 779/533/177 a `--nyers` méréssel igazolható).

**Egységtesztek** (`eszkozok/lapgen/tesztek/teszt_thayer_normalizalo.py`; bemenet → kimenet; mind a referencia-implementációval futtatva):

| bemenet | kimenet |
|---|---|
| `a 'szféra' értelmében` | `a „szféra” értelmében` |
| `(R. V. széljegyzetben: 'Or lives')), Jel` | `(… „Or lives”)), Jel` |
| `Winer's Grammar, 38` · `(Philo's Lehre` | változatlan |
| `ἀφ' ὑμῶν, Jak 4:2` · `(l. alább θ'.), megint` | változatlan |
| `ezért 'a vigasztalás faluja,' (mások szerint 'Náhum faluja' (tulajdonnév))` | `ezért „a vigasztalás faluja,” (mások szerint „Náhum faluja” (tulajdonnév))` |
| ``(`a földi cselekvés köréből kivéve' Westc`` | `(„a földi cselekvés köréből kivéve” Westc` |
| `„hálaadással megszentelni valamit, 'megáldani'”` | `„… »megáldani«”` |
| `'Levél a laodiceaiakhoz (vagy 'a laodiceaiaktól')'` | `„Levél a laodiceaiakhoz (vagy »a laodiceaiaktól«)”` |
| `'rá'-hulló bajok` | `„rá”-hulló bajok` |
| `Alex.'s Kitto, a címszónál` · `(Sophocles' Lexicon …; Stephanus' Thesaurus` | változatlan |
| `Luk 14:6' τί ἐροῦμεν` · `vö. 'Teaching stb. 16, 5; Herm.` | változatlan (kétes) |
| `ti. 'többlet','túlbőség,' (A. V.` | `ti. „többlet”,„túlbőség,” (A. V.` |
| `Euripides, Hec. 571` | `Euripidész, Hec. 571` |
| `Aeschylustól és Hérodotosztól kezdve` | `Aiszkhülosztól és Hérodotosztól kezdve` |
| `Diodorusnál 2, 57` | `Diodórosznál 2, 57` |
| `Sophocles Antig. 1204` | `Szophoklész Antig. 1204` |
| `Ebeling, Lex. Homer, a címszónál` · `Sophocles' Lexicon` · `Sophocles professzor` | változatlan |
| `Zsolt 33:23 (Ps. 34:23>); Jel 1:1` | `Zsolt 33:23 (Ps. 34:23); Jel 1:1` |
| `Ján 5:25>; ἵνα` · `ApCsel 22:6,17> (vö. Winers` | `Ján 5:25; ἵνα` · `ApCsel 22:6,17 (vö. Winers` |
| `ψααδα> helyett` · `Mk 5:19 k.>; Luk` | `ψααδα helyett` · `Mk 5:19 k.; Luk` |
| `Che Du > = hírné` · `a < b > c` | változatlan |
| `( Sir 6:34 )` · `( L T Tr WH)` | `(Sir 6:34)` · változatlan |
| bármely kimenet kétszer normalizálva | azonos (idempotencia, a teljes adaton is) |
| szöveg `'`, `>`, névalak nélkül | bájtra azonos (pl. `ἀφ' ὑμῶν` nélküli sima magyar mondat) |

Adat-konzisztencia teszt: a `NEVTABLA` 17 kulcsa mind `besorolt` sor a `thayer_sigla.tsv`-ben, azonos `magyar_alak`-kal. Számláló-teszt: `teszt_folt_szamlalo.py` `NevalakTeszt` változatlanul zöld.

**Helyszám a négy előnézetben** (`D:/Claude/Bible-Study/D20-generator-s8-20261212/lexikon/*_TUDOMANYOS.md`, a `<…>` HTML/helyőrző és a sor eleji blockquote-jel nélkül mérve):
- idézőjel **8** ✓ (ANTROP-001 6: `'szféra'`, `'norma'`, `'Geist Gottes,'`, `'Isten Szelleme'`, `'Or lives'`, `'Or natural, Or animal'`; HAMART-001 2: `'elpusztult'`, `'tönkretenni'`; ISTENTISZT-001 0; TEREMT-001 0);
- név **5**, ebből cserélődik **4** (ANTROP-001 3: Euripides Hec. 571, Strabo 1, 3, 5, Aelian v. h. 1, 32; TEREMT-001 1: Euripides Phoen. 1632); az 5. a `Sophocles' Lexicon` (ANTROP-001), védett, marad;
- **„>”: a megbízásban szereplő 123 nem igazolódik.** A `>[;,.]` minta az előnézetekben 123-at talál, de ezek **HTML-zárók** (`</mark>;` stb.: 105 db) és **helyőrzők** (`<ID>.tsv,`, `motivumok/<ID>.md,`: a többi 18): az igazi elárvult Thayer-„>” az előnézetekben **4, mind ANTROP-001-ben** (G4151 sz13: `8:18> (L T WH`, `20:28>;`, `12:4,7,8>;` és még egy), HAMART-001 0, ISTENTISZT-001 0, TEREMT-001 0. (ISTENTISZT-001 `Che Du > = hírné` valódi reláció, nem Thayer-elárvult, a szabály nem törli.) A mérés nem a lapon, hanem a Thayer-szakasz-szövegen igazolt: 342 `>`; a lapon a négy előnézet csak 4-et mutat, mert a legtöbb érintett szakasz nem szerepel a próbalapokon.
- zárójel-szóköz `( x )`: 0 mind a négyben.

**Lap-regresszió:** a lapon várt kimenet-eltérés: ANTROP-001 6 idézőjel + 3 név + 4 `>`, HAMART-001 2 idézőjel, TEREMT-001 1 név, + a glossza-hatás (9/1.). A `lapgen/regresszio.py` szakasz-diffje minden eltéréshez `naplok/F218_elteres_engedely.tsv`-sort kér (`kotes=ok`, a DT-F241aa/v/w döntésre mutatva, az `elvart_db` a fenti számok); a fel nem használt és a túlhasznált engedélysor is BUKÁS.

## 7. Kockázat

1. **B78 sorrend (kötelező: előbb B78, aztán a normalizáló) — igazolva.** A B78 `hibas_alak` pontos egyezésű (`szotar_javitas.py:38–47`, „pontosan egyszer”; a `folt_szamlalo.javit` `count == 1`). A 831 Thayer-sorból a normalizálóval **ütköző** `hibas_alak`: 17 apostrofos (`' stb. 11, 3 [ET]`…, a `[ET]` eltávolító sorok), 2 `>`-os (G1941 sz7 `22:16>; Róm 10:13`, G1944 sz2 `… Bölcs 14:8>;`), 3 névalakos (G0012 sz2 `Aeschylus, a Septuaginta (931) 950`, G4893 sz4 `Thucydides8ἅπασιν`, G5356 sz2 `Aeschylus és Hérodotosz óta`), 1 `( x )`-os (G1944 sz2). Ha a normalizáló előbb futna, mind a 23 elavulna (BemenetHiba). A `gerinc.py:664` helye és a `folt_szamlalo.py:97` alakja a B78 *után* hívja: **kötött sorrend, tesztelendő** (egy teszt, amely egy B78 `hibas_alak`-ú sorral futtatja a `thayer_fa`-t). A B78 `javitott_alak` oldalon 16 `'` áll (a `'Teaching'` párok maradéka): a normalizáló ezekből `„Teaching”`-ot csinál (mérve: G1378 sz5, G2963 sz2, G3085 sz2, G4152 sz6 …), ez a kívánt eredmény.
2. **`forras_hash`/8. kapu — érintetlen.** A `forditasok.tsv` egyetlen bájtja sem változik; a `forras_hash` az angol forrásé (soronként). A `8_idezojel` kapu (`eszkozok/forditas_kapuk.py:81–90`) fordításkor a **nyers** fordítást veti össze a forrás `"`//2 + `“` + `«` jelével a `„`+`»` darabszámmal; a normalizált szöveg a kapuhoz nem jut el (a kapu a `forditasok.tsv`-n/API-kötegen fut), így a „…” növekmény (901) nem sérti. **Teendő:** a normalizált szöveget soha nem szabad a fordítási kapuk bemenetének adni (a `thayer_hu` nem adja; `thayer_api_koteg.py`/`forditas_kapuk.py` nyers sorokat olvas).
3. **Lap-regressziós mérce (F218):** az `eszkozok/lapgen/` változása a `hash_or_kapu.py` `ERINTO_ELOTAGOK`-ját érinti (`hash_or` jelenleg `figyelmeztet`, `adat/kapu_modok.tsv`); a `naplok/F218_referencia.tsv` `bemenet` sorai közt `thayer_sigla.tsv` és `szotar_hu_javitas.tsv` **nincs** (csak `thayer_szakaszok.tsv`, `forditasok.tsv`), tehát a tábla-bővítés hash-eltérést nem okoz; a referencia-lap (`lexikon/HAMART-001_TUDOMANYOS.md`) viszont a 2 idézőjel miatt eltér → engedélysor (6. szakasz).
4. **Glossza-mellékhatás** (1. szakasz, 9/1.): a lapon és a kártya-glosszákban az új „…” idézetek új glosszát adhatnak.
5. **Kiegyensúlyozatlan meglévő „…”** (6 szöveg): a mélységszámláló védett (0 alá nem megy), de a belső »…« ott pontatlan lehet; a 29 belső párból egyet sem találtam rossznak (átnézve, nem mind kézzel ellenőrizve).
6. **Olvasó-szerver:** nem kap normalizált szöveget (1. szakasz); a Thayer-kártya az olvasóban a nyers (a B78-at sem alkalmazó) szöveget mutatja, a lap a normalizáltat — ez a B78 óta fennálló eltérés, a K46/K39/K42 nem rontja, de nem is oldja meg.

## 8. A hívás pontos helye — összefoglaló

| hely | teendő |
|---|---|
| új: `eszkozok/lapgen/bemenet/thayer_normalizalo.py` | a modul (referencia-implementáció lent) |
| `eszkozok/lapgen/bemenet/gerinc.py:29` (import) és `:664` | import + egy sor a B78 után |
| `eszkozok/folt_szamlalo.py:97` (`thayer_hu`) | `normalizal(...)` a `javit` köré, `nyers=False` kapcsolóval; `NEVALAK_RX` (`:250`) a közös védelmi mintából |
| `adat/thayer_sigla.tsv` | 11 sor (a K39-tervezetből, `besorolt`) — mi írjuk, ha a spec kéri |
| `naplok/F218_elteres_engedely.tsv` | engedélysorok a lap-eltérésekhez (a gazda a regresszió futtatása után) |
| `adat/hibaokok.tsv` | a három ok `utana` = 0, `allapot` (a gazda) |

## 9. Tartalmi kérdések (a szerkesztőnek, az integrátoron át; a spec addig a jelölt választ használja)

1. **Glossza (K46 mellékhatás):** a „…” csere után a `_idezett_jelentes` az új idézeteket is glosszának veszi: 196 szakasz glosszája változik, köztük ≥15 angol jellegű („the wrong which he hath done”, „captain of the temple”, „in the green tree”). Kérdés: maradjon-e így (az olvasó angol idézetet lát glosszaként), vagy a glossza-kiválasztás kapjon nyelvszűrőt (angol/német/latin szavak kizárása)? Javaslat: szűrő, külön kis tétel (a normalizáló ettől független).
2. **Aelian:** a DT-F241v szövege „Ailianosz és Sztrabón (a görög szerzők görögös alakot kapnak)”, de a meglévő szövegben `Aelianus` 98 (+3 ragos) és `Strabó` 5, `Pindaros` 3 áll, a K39-tervezet `Aelianus`-t javasolt. A spec `Ailianosz`-t ír (a döntés szövege), de ekkor a lapon 65 `Ailianosz` + 98 `Aelianus` keveredik. Kérdés: (a) a tábla `Ailianosz`, és a meglévő `Aelianus`/`Strabó`/`Pindaros` is egységesüljön-e (+1 sor + 3 egyszerű csere-szabály, mérve 101 + 5 + 3 hely), vagy (b) a tábla `Aelianus`, `Sztrabón`?
3. **Beágyazás:** a „…” belső `'…'`-párja `»…«` (29 hely; magyar helyesírási szokás). Elfogadod-e, vagy belül is „…” maradjon?
4. **Idegen nyelvű idézetek** (178: angol/német/latin, nem fordított): a K46 szerint ők is „…” lesznek (a szabály nem szűr nyelvre). Elfogadva, ha a „…” a jelölés, nem a fordítás ténye.
5. **Két `'ayin`-pár** (G1007 sz2, G1048 sz2) és a **41 kétes jel**: marad, vagy B78-sor (a hiányzó jel pótlása)? Javaslat: marad (a lapon nem látszik: a kétes jelek nagy része a lap próbáin kívül esik).
6. **Olvasó-szerver:** kapja-e a normalizált Thayer-szöveget (`lekerdezesek.magyar_gorog`), vagy marad a nyers? (Ugyanez a B78-ra is igaz.)

## 10. Referencia-implementáció (`thayer_normalizalo_ref.py`, a teljes adaton futtatva; ez adja a fenti számokat)

```python
"""Referencia-implementáció: a Thayer magyar szövegének determinisztikus normalizálója (DT-F241v/w/aa)."""
import re

_GOROG = re.compile('[\u0370-\u03ff\u1f00-\u1fff]')

# DT-F241v (K39): angol szerzőnév → magyar alak (adat: adat/thayer_sigla.tsv, `antik szerző`, `besorolt`)
NEVTABLA = {
    'Aeschylus': 'Aiszkhülosz', 'Sophocles': 'Szophoklész', 'Euripides': 'Euripidész', 'Diodorus': 'Diodórosz',
    'Aelian': 'Ailianosz', 'Demosthenes': 'Démoszthenész', 'Aristophanes': 'Arisztophanész', 'Strabo': 'Sztrabón',
    'Theophrastus': 'Theophrasztosz', 'Pindar': 'Pindarosz', 'Hesiod': 'Hésziodosz',
    'Homer': 'Homérosz', 'Polybius': 'Polübiosz', 'Lucian': 'Lukianosz', 'Thucydides': 'Thuküdidész',
    'Xenophon': 'Xenophón', 'Aristotle': 'Arisztotelész',
}
_NEV_RX = re.compile(
    r"(?<!Lex\. )(?<!Lexicon )\b(%s)(?P<rag>tól|től|nál|nél)?\b"
    r"(?!'?s? ?,? ?(?:Lexicon|Glossary|Lex\b|Gloss))(?! \(Lexicon)(?! professzor)(?! pedig Lex)"
    % '|'.join(sorted(NEVTABLA, key=len, reverse=True)))

# birtokos többes számú szótárnevek: `Sophocles' Lexicon`
_TOBBES_NEVEK = ('Sophocles', 'Harpers', 'Stephanus', 'Hesychius', 'Gesenius', 'Christus')


def _osztaly(c):
    if c == '':
        return 'B'
    if c.isspace():
        return 'S'
    if _GOROG.match(c):
        return 'G'
    if c.isalpha():
        return 'L'
    if c.isdigit():
        return 'D'
    return c


def idezojel_parok(t):
    """([(nyitó, záró)], {pozíció: osztály}) — a `'` és a `` ` `` jelek párosítása. A páratlan jel marad."""
    verem, parok, maradt = [], [], {}
    for m in re.finditer("['`]", t):
        i, ch = m.start(), m.group()
        p = _osztaly(t[i - 1] if i else '')
        n = _osztaly(t[i + 1] if i + 1 < len(t) else '')
        if ch == '`':
            verem.append(i); continue
        if p in ('B', 'S', '(', '[', '„', '—', '–') and n != 'B':
            verem.append(i); continue                                    # nyitó
        if p == '-':
            maradt[i] = 'atiras'; continue                               # el-'Aziriyeh
        if p == 'L' and n == 'L':
            maradt[i] = 'szonbelul'; continue                            # Winer's, o'clock
        if p == 'L' and n == 'S' and t[:i].endswith(_TOBBES_NEVEK):
            maradt[i] = 'birtokos_tobbes'; continue                      # Sophocles' Lexicon
        if p == '.' and n == 'L':
            maradt[i] = 'pont_utan'; continue                            # Alex.'s Kitto
        if p == 'G' and n in ('S', ',', ';', '.', ')'):
            if not verem or (t[i + 1:].lstrip()[:1] and _GOROG.match(t[i + 1:].lstrip()[0])):
                maradt[i] = 'gorog_elizio'; continue                     # ἀφ' ὑμῶν, θ'.
        if n == 'L' and p != 'L':
            if not verem and p == ',':
                verem.append(i); continue                                # ,'túlbőség,'
            if not verem:
                maradt[i] = 'kétes'; continue
        if verem:
            parok.append((verem.pop(), i))                               # záró
        else:
            maradt[i] = 'kétes'
    for o in verem:
        maradt[o] = 'kétes'
    return parok, maradt


def idezojel(t):
    parok, _ = idezojel_parok(t)
    jel = {}
    for o, c in parok:
        jel[o], jel[c] = 'o', 'c'
    ki, mely, belso = [], 0, []
    for i, ch in enumerate(t):
        if i in jel:
            if jel[i] == 'o':
                belso.append(mely > 0); ki.append('»' if mely > 0 else '„'); mely += 1
            else:
                ki.append('«' if (belso.pop() if belso else False) else '”'); mely = max(0, mely - 1)
        else:
            if ch == '„':
                mely += 1
            elif ch == '”':
                mely = max(0, mely - 1)
            ki.append(ch)
    return ''.join(ki)


def nevalak(t):
    return _NEV_RX.sub(lambda m: NEVTABLA[m.group(1)] + (m.group('rag') or ''), t)


def szetesett_jel(t):
    """Elárvult „>” törlése (a „<” párja hiányzik); szóközös ( … ) szétesés."""
    ki, nyitott = [], 0
    for i, ch in enumerate(t):
        if ch == '<':
            nyitott += 1
        elif ch == '>':
            elozo = t[i - 1] if i else ''
            if nyitott:
                nyitott -= 1
            elif elozo and not elozo.isspace() and elozo not in '-=':
                continue
        ki.append(ch)
    return re.sub(r'\( ([^()\n]{1,80}) \)', r'(\1)', ''.join(ki))


def normalizal(t):
    return idezojel(nevalak(szetesett_jel(t)))
```

---

## 2. változat (2026-12-12) — az integrátor döntései szerint (DT-F241ab–af); ez felülírja a fenti ellentétes pontokat

1. **Glossza-kinyerés (DT-F241ab):** a normalizálás nem változtathatja meg a glossza-kinyerést. **Elfogadási próba:** a normalizáló előtt és után kinyert `szotari_glossza` minden Thayer-szakaszon (különösen a 196 érintett szakaszon) bájtra azonos; 0 változás. Megoldás (a gazda választja): (a) a `szotari_glossza` a normalizálás ELŐTTI alakból nyer (a `thayer_fa` mindkét alakot hordozza, a glossza a nyerset kapja), vagy (b) a normalizáló a cserélt idézőjelet jelöli (pl. belső jelölő), és a `szotari_glossza:165` a jelölt „…”-t nem veszi glosszának. Nyelvszűrő nincs. Teszt: a 196 szakaszból legalább 3 (köztük egy angol, pl. „the wrong which he hath done”) glosszája a normalizáló bekötése előtt és után azonos.
2. **Névtábla (DT-F241v + DT-F241ac):** a cseretábla a 17 angol alakon túl a régi magyar alakokat is cseréli, mindenhol: `Aelian`/`Aelianus` → **Ailianosz** (a meglévő 98 + 3 ragos „Aelianus” is), `Strabo`/`Strabó`/`Strabón` → **Sztrabón**, `Pindar`/`Pindaros` → **Pindarosz**. A ragos alakok a meglévő ragtapadási szabállyal (pl. „Aelianusnál” → „Ailianosznál”; a magánhangzó-illeszkedést a táblában soronként add meg, ne kódból becsüld). Csak a normalizáló táblájával, kézi átírás nélkül; a jelentés mért darabszámot ad alakonként (előtte/utána).
3. **Belső idézőjel (DT-F241ad):** »…« (29 hely), változatlanul a fenti szabály szerint.
4. **Kétes jelek (DT-F241ae):** a 41 kétes jel és a 2 ʿayin-pár változatlan marad (a normalizáló nem nyúl hozzájuk, B78-sor nincs); a számláló „nem eldönthető” számként külön mutatja őket — a számláló oldalát a Thayer–BDB ág írja.
5. **Olvasó-szerver (DT-F241af):** most nem köti be; nyitott tétel N-F241ab.

**Elfogadás összesen:** THAYER-IDEZOJEL-ANGOL 779 → 0 (+ a „nem eldönthető” külön sor), THAYER-NEVALAK-ANGOL 533 → 0, THAYER-ZAROJEL-SZETES 177 → 0; glossza-változás 0; a négy lap helyszáma: idézőjel 8, név 4 (+ a régi magyar alakok mért száma), „>” 4 (ANTROP); a normalizáló idempotens; a `forditasok.tsv`, a `forras_hash` és a 8. kapu érintetlen.
