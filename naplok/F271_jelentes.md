# F271 — jelentés: a KJV Strong-rétegének licence és tiszta forrása (felmérés)

**A szerkesztő szava:** „tisztázzuk a licenszet a kjv kell” / „Igen, most” — a mért eredmény: nyílt licencű, Strong-címkés KJV-t 0 darabot találtam igazolva. A mai réteg a CrossWire moduljából jön, a címkéje „GPL”, a szövege viszont „for any purpose”, és a kettő ellentmond egymásnak. Saját tiszta adatból egy egyszerű módszer a mintán a mai címkék 69,2%-át adja vissza; ahol mindkettő címkéz, 93,1%-os az egyezés. Az ajánlás a saját réteg, ≈ 12–14 session-óra. A jogi bizonyosság kérdése a szerkesztőé.

*Alap: `cc264edf` · modell: claude-opus-5-5 · szint: könnyített, 1 javítókör · kimenet: `naplok/KJV_STRONG_LICENC_FELMERES_2026-12-07.md`*

## 1. A menet

1. **Befogadás.** `/befogad`, egyeztetés az integrátorral. Az integrátori döntés (2026-12-07): „a #271 befogadása a javaslatod szerint mehet; a vakfolt-mondatot elfogadom”. A vakfolt kiegészült: „a jogi bizonyosság kérdése a szerkesztőé, a jelentés után”. A szám lefoglalva (`kovetkezo_szam --foglal`), a brief commitja: `9dc7fd48`.
2. **Meglévő anyag** (nem mértem újra): `KJV_SZOVEG_M0.md`, `FORRASKIVEZETES_M0.md` 6. pont, `ELLENOR_KJV_SZOVEG.md`, `F06_licenc.tsv`, a `licencek.tsv` két KJV-sora, DT-F42d, DT124, DT126, DT210, DT212.
3. **Elsődleges források, élő lekéréssel.**
   - A `kjv.conf` (sha256 a9d97ba9…, azonos a 2026-10-05-ivel).
   - A CrossWire KJV-wiki: új a repóban; két kulcsmondata a GPL-mező előzménye és az ÚSZ-címkék szerzői joga.
   - A GitLab-forrásrepó: nincs LICENSE.
   - Az eBible copr.htm és details.
   - A bf.org: nem olvasható.
   - *proveniencia: a kimeneti fájl 1. pontja, URL-enként; ts=2026-12-07T07:18–07:22Z*
4. **Nyílt jelöltek:** 8 jelölt + 4 repó, élő lekéréssel; egy háttér-ügynök (general-purpose) végezte, a szó szerinti mondatokkal. Igazoltan nyílt, Strong-címkés KJV: 0. *proveniencia: a kimeneti fájl 2. pontja | ts=2026-12-07 | manual*
5. **Mintamérés:** Jón 1–2 + Mk 1, 72 vers, 890 mércecímke. Egyezés 616, lefedés 69,2% (ÓSZ 75,2%, ÚSZ 66,8%); egyezés a mérce által címkézett szavakon 93,1%; hibafajták a kimenet 3.3 pontjában. A szkript a repón kívül fut (felmérés-brief: kód nem kerül a repóba), sha256 6663034…da51. *proveniencia: a kimeneti fájl 3.1 pontja | ts=2026-12-07*
6. **Ajánlás:** saját réteg, ≈ 12–14 session-óra (×1,7); a négy út bizonyossága és ára külön sorban; levél csak a mai réteg megtartásához kell, tervezet nincs.

Technikai döntések (DT920):
- A `CSAPDAK.md` kimaradt az `olvas` listából, mert csak egy szakaszát olvastam. Ezzel az integrátor egyetértett.
- A CrossWire teljes OSIS-fájlját nem töltöttem le, csak az első 20 000 bájtot (az eredet-összevetés 1Móz 1:1–4-en, 34 / 34).
- A mérce a mai GPL-jelölésű réteg, csak belső összevetésre; tanítóadatnak nem használtam.

## 2. Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 5 tétel

**Brief:** `F271_KJV_STRONG_LICENC_BRIEF.md` · **tartomány:** `cc264edf..52c143c1` (2 commit) · **szint:** `konnyitett`, 1 kör

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell (saját) | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `model: fable`; tényleges: `claude-fable-5-2`. Egyezik. |
| 0. Modell (a menet mezői) | NEM ELLENŐRIZHETŐ | `naplok/F271_jelentes.md:5` | A jelentés `claude-opus-5-5`-öt ír, mindkét commit `Co-Authored-By: Claude Opus 5.5` (`git log cc264edf..HEAD`), a brief `modell: opus`. Egymással összhangban vannak; a menet tényleges modelljét nem tudom mérni. Adattábla `modell` mezője nem változott. |
| 3. CI-jelentés | OK (helyi futással) | – | `gh run list --branch claude/kjv-strong-licenc-abb40f` → `[]`, tehát a head-re nincs CI-futás. Magam futtattam: `python eszkozok/ellenorzes/futtat.py --valtozott <a 3 fájl> --diff-alap cc264edf --diff-fej HEAD` → `exit=0`. E2–E48: 0 találat, kivéve E25 (2), E27 (45), E34 (13); ezek közül egy sem a diff fájljára szól (`grep -c "F271\|KJV_STRONG_LICENC"` → 0). E28: „nem futott (nincs érintett fájl)”, szűkítés nem kellett. |
| Kész, ha / hatókör: csak az `ir` és a brief | OK | – | `git diff --name-status cc264edf..HEAD` → 3 új fájl (A): a brief és a két `naplok/` fájl. `git diff --stat … -- adat konkordancia eszkozok lexikon motivumok` → üres. |
| Kész, ha: három kérdés idézettel és provenienciával | OK | `naplok/KJV_STRONG_LICENC_FELMERES_2026-12-07.md:9–90` | Az 1., 2. és 3. pont megvan, szakaszonként proveniencia-sorral. Megszorítás: l. D-proveniencia sor. |
| Kész, ha: minta aránya és hibafajtái; ajánlás és négy út | OK | `…FELMERES…:103–162` | A 3.2, 3.3 és 4. pont megvan; a négy út külön sorban, árral. |
| Brief 2/3. kérdés: „a KJV szavainak hány százaléka” | ELTÉRÉS | `…FELMERES…:3, 99, 110` | A brief a KJV-szavak arányát kéri. A felmérés a mércecímkékhez mér (616 / 890). A KJV-szavakra vetített arány sehol nem áll; a közölt számokból 843 / 1 659 = 50,8% gépi címke, ill. 616 / 1 659 = 37,1% egyező adódna. |
| Jelentés első tartalmi sora | OK | `naplok/F271_jelentes.md:3` | A sor a szerkesztő szavával indul (egyezik a brief `szerkeszto_szava` mezőjével), utána a mért eredmény számmal. `python eszkozok/feladatok.py ellenoriz` → „279 brief, 0 hiba, 1 figyelmeztetés”; a figyelmeztetés az F251-é, az F271 nem szerepel. |
| Minta: mércecímkék száma | OK | `konkordancia/KJV_Strongs_teljes.tsv` | Grep count `^(Jon\.[12]\|Mrk\.1)\.` → 890; `^Jon\.[12]\.` → 258; a különbség 632. |
| Minta: versszám | OK | `konkordancia/KJV_teljes_szoveg.tsv:22655–22681, 24339–24383` | Grep: `Jon.1.` 17 sor, `Jon.2.` 10 sor, `Mrk.1.` 45 sor → 27 + 45 = 72. A sorszám megfelel a KJV fejezethosszainak, `.0` sor nincs köztük. |
| Minta: 1 659 KJV-szó | NEM ELLENŐRIZHETŐ | `…FELMERES…:99` | Szószámláláshoz szkript kellene, ami a megengedett parancsokon kívül esik. |
| Minta: gépi oldal (843, 616, 825/18, 46, 181, a hibafajták darabszáma, 620) | NEM ELLENŐRIZHETŐ | `…FELMERES…:101` | A szkript a repón kívül van (a brief 4. pontja szerint), csak a sha256-ja áll a proveniencia-sorban. A számok a repóból nem reprodukálhatók. |
| Számtan | OK | `…FELMERES…:107–126, 139–143` | 616/890 = 69,21%; 616/662 = 93,05%; 194/258 = 75,19%; 422/632 = 66,77%; 620/890 = 69,66%. 194+422 = 616; 321+522 = 843; 825 = 600+46+179; 18 = 16+0+2; 616+46 = 662; 179+2 = 181; 890−616 = 274 = 185+45+18+21+2+2+1. 7–8 × 1,7 = 11,9–13,6 ≈ 12–14. |
| Minta: példák a mércéből | ELTÉRÉS (apró) | `…FELMERES…:122` | Grep `^(Jon\.1\.(1\|2\|4\|5\|12\|14)\|Mrk\.1\.(2\|5\|6\|8))\t`: egyezik a cry H7121, mighty H1419, out H2904, ship H5600, go H3212, sake H7945, As G5613, prophets G4396, was G2258, my G3450, thy/thee G4675, you G5209, és a „Judæa” írásmód. A Jón 1:1-ben nincs „came” címke. Egy eltérés: `Jon.1.14 4 H577 thee`, a felmérés „you”-t ír (a normalizált alakot, jelölés nélkül). |
| 1.2: 1Móz 1:1–4, 34 címke | OK (saját oldal) / NEM ELLENŐRIZHETŐ (CrossWire-oldal) | `konkordancia/KJV_Strongs_teljes.tsv:6–39` | Grep `^Gen\.1\.[1-4]\t` → 34 sor; „created” = H1254. A CrossWire OSIS-oldalt nem kértem le. |
| 349 308 címke (hivatkozott korábbi mérés) | OK | `naplok/KJV_SZOVEG_M0.md:18–21` | Grep `349.?308` → megvan, „közös 349 308; 0 / 0”. |
| Jónás KJV→MT eltolás | OK | `konkordancia/Karoli_versmegfeleltetes.tsv:16188–16198` | Grep `Jón`: Károli/MT 2:1 ↔ KJV 1:17; 2:2–2:11 ↔ KJV 2:1–2:10. A felmérés 96. sora ezt írja. Megjegyzés: a 16188. sor megjegyzése „újraellenőrizendő a teljes KJV-szövegen (N-F117c)”; a felmérés ezt nem említi. |
| Licencidézetek egyezése a `licencek.tsv`-vel | OK | `adat/licencek.tsv:40` | `git grep -n "KJV_Strongs_teljes" HEAD -- adat/licencek.tsv`. Szó szerint egyezik: `DistributionLicense=GPL`, `TextSource=…`, „The rights to the base text…”, a két Strong-mondat, „Any copyright that might be obtained…”, `Version=3.1`, `SwordVersionDate=2023-07-19`, a kjv.conf sha256 `a9d97ba9…608c`, és az eBible három mondata. A „courtesy…” töredék az 58. sorban teljes alakban megvan. |
| Licencidézetek, amelyek nincsenek a repóban | NEM ELLENŐRIZHETŐ | `…FELMERES…:16, 23, 30–34, 39, 80–88` | A `Description=`, az „It is in this spirit…” mondat, a wiki-mondatok, a conf-mezőleírás, a GitLab-metaadat és a 2. pont táblája webes forrás; a kérés szerint nem kértem le újra. |
| Kitöltött hiány: a saját út licencállítása | ELTÉRÉS | `…FELMERES…:137, 145–146, 159`; `adat/licencek.tsv:34, 58` | A felmérés: „minden komponens licence a repóban szó szerint igazolt (PD, CC0, CC BY 4.0), és külső féltől nem függ”, „a fizetős kiadásban is használható”. A repó sorai ennél szűkebbek: (a) `KJV_teljes_szoveg`: `kereskedelmi=feltetelesen`, „javaslat: kereskedelmi UK-kiadás előtt jogásznak átnézni”. A felmérés a Korona-jogot csak a Jogász-sorban említi, a saját út bizonyosságánál nem. (b) `Karoli_versmegfeleltetes`: licenc „minden jog fenntartva (a saját rész) + CC BY 4.0 (verse_pairs) + … TAHOT”, kötelező megjelölés: lxx-morph (Seth Kushniryk) és STEPBible. A felmérés 146. sora a megjelölést csak „a Macula és a TAGNT miatt” mondja. |
| Kitöltött hiány: a többi licencítélet | OK | `…FELMERES…:53, 83–88`; `adat/licencek.tsv:19, 25, 26` | A bf.org, a Strong 1890, az eng-kjv2006 címkéi és a négy repó „nem igazolt” jelölést kapott. `awk` a licencsorokra: TAGNT CC BY 4.0, BSB_Strongs CC0 1.0, Macula_heber CC BY 4.0, mind `tisztazott`. A három forrásfájl létezik (`git grep -c ""`: 1 096 / 278 167 / 142 097 sor). A `KJV_Strongs_teljes` állapotára a javaslat „marad `tisztazatlan`”. |
| D-proveniencia: minden lekérdezett állítás mellett | ELTÉRÉS (apró) | `…FELMERES…:76, 59`; `naplok/F271_jelentes.md:18` | (a) A 2. pont proveniencia-sora „scope=8 jelölt”, a tábla 9 sora 8 jelöltet és egy négy repóból álló sort hoz; a jelentés „8 jelölt + 4 repó”-t ír. (b) Ugyanez a sor élő lekérést állít (`ts=2026-12-07`), és `manual`-t is; jelöltenként nincs időbélyeg vagy hash, szemben az 1.1 ponttal. A jelentés szerint háttér-ügynök végezte. A `manual` itt nem a „nem futott lekérdezés” jelentésben áll, és ez nincs megmagyarázva. Ugyanez a kettősség az 59. sorban. |
| Integrátori döntés rögzítése | ELTÉRÉS | `MUNKAMENET.md:172–176`; `naplok/F271_jelentes.md:9`; `…FELMERES…:157` | A jelentés szó szerint idéz integrátori döntést („a #271 befogadása a javaslatod szerint mehet; a vakfolt-mondatot elfogadom”), a felmérés pedig „integrátori döntés, 2026-12-07”-re hivatkozik. A szabály szerint ez a `naplok/F271_dontesek.md`-be kerül, sorszámmal. Glob `naplok/F271*` → csak `F271_jelentes.md`; `{dontesek,nyitott}/uj/*kjv*` → nincs. |
| A1 (memória vs. lekérdezés) | OK | `…FELMERES…:5, 65` | „Értelmezés, nem jogi vélemény” a fejben és az 1.3 pont elején. A nem mért részek jelölve (61., 130–132. sor: „nem mértem”). A kivétel a fenti licencállítás. |
| A2 (nyitott tételek) | OK | `DONTESEK.md:210, 288` | Grep `DT126`: „a DT126 nyitott”. A jelentés „Nyitott” tételei (út, levél, jogász, licencsor) a diffben valóban nincsenek eldöntve; a `licencek.tsv` nem változott. |
| A3–A6 | kihagyva: könnyített szint (a diffben nincs tartalmi réteg) | – | A kérés A1–A6-ot nevez meg, a szint `konnyitett` (`python eszkozok/feladatok.py szint 271` → `konnyitett 1 kör`). A diff három dokumentumfájl, tartalmi réteg vagy olvasói kimenetet előállító kód nincs benne, ezért nem eszkaláltam. |
| Lista 1: kiszűrt vagy törölt sorok | OK | – | `git diff --numstat cc264edf..HEAD` → 45/0, 40/0, 162/0. Törölt sor: 0. |
| Lista 2: kulcstartomány-lefedettség | OK | – | A minta teljes: Jón 1:1–17, 2:1–10 és Mk 1:1–45 minden verse megvan a szövegtáblában (17 + 10 + 45 sor). Más kulcstartományt a diff nem érint. |
| Lista 3: a „nulla-diff” hatóköre | OK | `naplok/F271_jelentes.md:35` | A „Nem változott: adat/, konkordancia/, licencek.tsv, generátor” a `--stat` szerint igaz. Nem terjed ki a repón kívüli szkriptre és a „lapgen-teszt nem futott” állításra; az utóbbi NEM ELLENŐRIZHETŐ. |
| Lista 4: adattábla-sorszám | OK | – | `git diff --stat cc264edf..HEAD -- adat konkordancia` → üres. Minden `.tsv` Δ = 0, bontási napló nem kell. |
| Lista 5: a brief „Tilos” pontjai | OK / részben NEM ELLENŐRIZHETŐ | brief 43. sor | Adattábla és `licencek.tsv` nem íródott; generátorfájl és `.py` nincs a diffben; levéltervezet nincs. A lapgen-teszt elmaradása nem mérhető. |
| E26 (végleges szám ágon) | OK | – | `futtat.py`: E26 0 találat; a diff nem ír új DT- vagy N-számot. |

**Az ELTÉRÉS-ek súlyossági sorrendben**

1. **A saját út licencbizonyossága túl erősen áll.** A felmérés szerint minden komponens „PD, CC0, CC BY 4.0” és „külső féltől nem függ”. A `licencek.tsv` szerint a KJV-szöveg kereskedelmi használata `feltetelesen` (UK Korona-jog, jogászi átnézés javasolva). A versmegfeleltetés megjelölési kötelezettsége (lxx-morph, STEPBible/TAHOT) pedig hiányzik a „CC BY-megjelöléssel” mondatból. Ez a fizetős kiadásról szóló ajánlás alapja.
2. **Hiányzik a `naplok/F271_dontesek.md`.** A jelentés integrátori döntést idéz, de a `MUNKAMENET.md` 172–176. sora szerinti döntésfájl nincs az ágon.
3. **A brief a KJV-szavak arányát kérte, a felmérés a mércecímkékét adja.** A KJV-szavakra vetített arány (kb. 50,8% gépi címke) nincs kimondva.
4. **A 2. pont provenienciája pontatlan.** „8 jelölt” áll ott, ahol 8 jelölt és 4 repó van; a sor egyszerre állít élő lekérést és `manual`-t, jelöltenkénti időbélyeg nélkül.
5. **Jón 1:14:** a mérce szava „thee”, a felmérés „you”-t idéz.

A gépi oldal számai (616, 843, a hibafajták) belsőleg hibátlanul összeadódnak, de a repón kívüli szkript miatt nem reprodukálhatók.

### Javítókör (1. és egyetlen, könnyített szint)

Mind az öt tétel javítva, besorolás: valódi eltérés.

1. **A saját út licencbizonyossága.** A felmérés 4. pontja kimondja: a Strong-rétegre a CrossWire engedélye nem kell, de a KJV-szöveg UK-beli Korona-joga (`kereskedelmi=feltetelesen`) mind a négy útnál megmarad. A kötelező megjelölés most mind a négy forrást megnevezi: Macula, TAGNT/TAHOT (STEPBible), lxx-morph.
2. **A döntésfájl.** Elkészült a `naplok/F271_dontesek.md` (D1: az integrátori döntés szó szerint).
3. **A KJV-szavak aránya.** Kimondva az első sorban és a 3.2-es táblában: 843 / 1 659 = 50,8% gépi címke, 616 / 1 659 = 37,1% egyező, a mai réteg maga 890 / 1 659 = 53,6%.
4. **Proveniencia.** A 2. pont sora: „8 jelölt és 4 további repó”, a lekérés módja és a jelöltenkénti hash hiánya kimondva. A `manual` jelentése mindkét helyen megmagyarázva: kézi vezérlésű lekérés, nem a repó lekérdezőeszköze.
5. **Jón 1:14 „thee”.** Javítva, és a „ship” példa is pontosítva: a mérce H5600.

Ezen felül a nyitott N-F117c (a Jón 2:1 versmegfeleltetés) említése bekerült a 3.1 pontba.

Újraellenőrzés nincs: a könnyített szint egy kört enged. A maradékról az integrátor dönt.

Az ellenőr által nem ellenőrizhető pontok: az 1 659 szó és a gépi oldal számai a repón kívüli szkriptből jönnek, a sha256-a rögzítve; a webes idézeteket nem kérte le újra.

## 3. Zárás

- **Elkészült:**
  - a brief (`F271_KJV_STRONG_LICENC_BRIEF.md`);
  - a felmérés (`naplok/KJV_STRONG_LICENC_FELMERES_2026-12-07.md`);
  - a döntésfájl (`naplok/F271_dontesek.md`);
  - egy független ellenőrzés (ELTÉRÉS: 5 tétel) és egy javítókör, mind az öt javítva.
- **Mérés:** 72 vers, 1 659 KJV-szó; 616 / 890 (69,2%) egyező, a KJV-szavakra vetítve 50,8% gépi címke, 93,1% egyezés a közösen címkézett szavakon; 0 igazoltan nyílt kész réteg.
- **Nem változott:** az `adat/`, a `konkordancia/`, a `licencek.tsv` és a generátor; lapgen-teszt nem futott.
- **Nyitott, a szerkesztőé:**
  - melyik utat választjuk;
  - kell-e levél a CrossWire-nek, esetleg a Bible Foundationnek;
  - kell-e jogász.
- **Nyitott, az integrátoré:** a licencsor `forras_hely`-kiegészítése (javaslat a kimenet 4. pontjában); a DT126 a döntés után zárható.
