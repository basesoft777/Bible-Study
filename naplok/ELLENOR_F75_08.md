ELTÉRÉS: 1 tétel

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

## D. TM2.2, 8. menet, `genezis/1Moz_10v1-11v32_bovitett.md` — PR #1492

**Ítélet: ELTÉRÉS: 1 tétel**

1. **A verziósor olyan változást állít, amely nem történt meg** (kis súlyú).
   - Hely: `genezis/1Moz_10v1-11v32_bovitett.md:4`.
   - Idézet: „a »hetven nép« vitatott pontja megnevezett képviselőkkel [John Day; Augustinus, a saját számával], **a Peshat és a Drash erre utal**”.
   - Bizonyíték: a Peshatban van utalás (92. sor: „vitatott (l. ⚠️ 4. pont)”), a Drashban nincs. Ott a „70 nép” helyére „a népek táblázata” került (112. sor), hivatkozás nélkül. A menetnapló 2. lelete helyesen írja: „a Drashból a »70 nép« kikerült”.
   - Javaslat: „a Peshat erre utal, a Drashból a hetvenes szám kikerült”. A tanulmány szövegén nem kell változtatni.

| Pont | Eredmény | Hely | Parancs / indok |
|---|---|---|---|
| Leletek és párjaik | OK | 92., 112., 123., 128., 129., 229. sor | Mind a hét elszámolva. A hetvenes szám jelzés nélkül máshol nem áll; a „70 nép” és a `Jób 38:41` a fejen 0 találat. |
| Kivétel | OK | – | A v6 és v8 verziósoron kívül 0 találat. A Nimród-olvasatok betűzése folytonos: (a), (b), (c); a régi (d)-re senki nem hivatkozott. |
| Walton | OK | 128. sor | Forráslap 4d: szilárd történeti alap, zikkurat, a Kr. e. 4. évezred vége, lehetségesen helyi nyelvzavar. A jó oldalon áll. |
| Greenstein | OK | 128. sor | Forráslap 4d: „egyebek mellett” etiológiai; a megszorítás megmaradt. |
| Day, Augustinus | OK | 129. sor | Forráslap 4a és 4b: 70 nép- és városnév Nimród epizódja nélkül; 73, pontosabban 72; Augustinus a jelképes olvasattal nem vitázik. |
| Másodlagos forrás | OK | – | Mind a négy a forráslapon elsődleges, jelölés nem kell. |
| Igehelyek | OK | 123., 129. sor | `karoli "Jób 39:3"`: a holló-vers; `scan H6718 --szakasz "Jób 39:3"` n=1, `"Jób 38:41"` n=0. `karoli "1Móz 46:27"`: „hetven lélek”; `"2Móz 24:1"`: „vénei közül hetvenen”. |
| Sod | OK | 116–118. sor | Nem változott; a hetvenes számra és a nyelvzavar történetiségére nem épül. |
| Peshat / 4. szakasz | OK | 92. sor, 133–170. sor | A Peshat vitatottnak jelöli a jelképes olvasatot, a 4. szakaszban a hetvenes szám nem szerepel. |
| Régi verziósorok, `TÖRLÉS-SZÁNDÉKOS`, írási jog | OK | `cbb3a3398` | A v7 és a v6 változatlan. A `TÖRLÉS-SZÁNDÉKOS` sor csak az Alkalmazás részt és a tanítókat nevezi meg, a Nimród-olvasatot a commit törzse; az `e1` job zöld. |
| Nyelv | OK | 92., 112., 128., 129. sor | Értelmes, nyelvtanilag hibátlan; angol csak műcímben áll. |

**Kikerült, az audit által nem kifogásolt olvasat:** a Nimród-azonosítások régi (c) pontja (Sargon és Naram-Szín hagyományának összeolvadása).
- Az olvasatnak nem volt képviselője („kritikai ellenvetés”). A benne említett Speiser a bírált Tukulti-Ninurta-azonosításé volt, az ő említése is kikerült.
- Más mondat nem épült rá. A Szemiramisz-megjegyzés (126. és 188. sor) Sargonra és Ninurtára hivatkozik, ezek az (a) és a (b) pontban megmaradtak.
- A pont nélküle is kerek.

**Látott, a hatókörön kívüli:**
- **Kérdés a kapitánynak (a gazda is feltette):** a *Christian Research Institute* a 126. és a 188. sorban a „modern kutatás” példája. Szervezet, nem tudós; az irányítófájl 3. szabályának szelleme szerint nem hivatkozható. A cáfolat a kronológián áll, a két zárójeles említés nélkül is megmarad. Ajánlás: kivenni.
- 123. és 147. sor: `1Sám 24:11`; a repó számozásában 24:12, és az ige H6658, nem H6679 (`scan … --szakasz "1Sám 24:12"`: H6658 n=1, H6679 n=0). A bizonyítékként felsorolt hely tehát nem a *cúd* igéé.
- 123. sor: a *cúd* „jellemzően emberre” áll, de az 1Móz 27:3, 27:5, 27:33 és a 3Móz 17:13 is H6679, állatvadászatra (`scan H6679`: 15 igehely, 18 szó).
- 170. sor: „négy kereszthivatkozás”, de öt áll a szakaszban.
- 127. sor „ziggurat”, 128. sor „zikkurat”: kétféle írásmód egymás mellett; a magyar alak a „zikkurat”.
- 217. sor: a H0259 száma 969, ma 971 szó.
