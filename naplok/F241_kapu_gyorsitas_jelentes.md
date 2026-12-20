# F241-D35 — a push előtti kapu gyorsítása és a gép sorának rövid sávja (jelentés)

**Mért lelet:** a teljes push előtti kapu gyorsulása 0 (a teljes kapu minden kihagyható lépést futtat, mint a mainen). A külső (DeepSeek-csapat) állítás, hogy „a biztonság nem csökken” és „kód −14%”, két független Opus-ellenőrzésen (5 kör) nem állt meg: az import-bizonyítás modulillesztése soha nem talált (a „kód −14%” ebből a hibából jött), és a teljes kapu szűkítése (F291) három körben háromszor hagyott ki valódi bemenetet. A javított import-bizonyítás után a 842 kódfájlból 823-nál csak az osztálykapu hagyható ki. A nyereség: a rövid sáv (alapból zárva) és a pontosabb részleges/gyors mód.

*Gazda: claude-opus-5-5 (kért: claude-opus-5-5). Ág: `claude/f241-kapu-gyorsitas`. Alap: a szerkesztő, 2026-12-19: „Igen, hozza előre”, majd „Pedig ez nagyobb javitás” (az orkesztrátor közvetítésével: a teljes kapu-gyorsítás egy PR-ban, a két kapu után, soron kívül). Az F291 kivételét és a mérés elhagyását az orkesztrátor jóváhagyta („a döntésed áll … A falidő-mérést nem kérem, mert konstrukcióból 0-t adna”).*

## 1. A menet

1. **A külső kód:** `naplok/KULSO_DEEPSEEK_kapu_gyorsitas_2026-12-17.diff`; a mentéssel (`D:\Claude\kulso_mentes_2026-12-19\kapu_t4_push_elott.diff`, ill. a `fo_munkafa_eszkozok.diff` `gepsor.py`/`teszt_gepsor.py` hunkjai) bájtra egyező. *(proveniencia: scope=manual | forras=a fő munkafa naplói és a mentés | ts=2026-12-19)*
2. **A rövid sáv** (`835d19838`): a külső kód és a gazda kiegészítése (az `allapot` és a `leszed` a `.rovid` jegyet is látja).
3. **A `push_elott.py` gyorsítása** (`13aafe83f`): F290 (import-bizonyítás) és F291 (a teljes kapu szűkítése).
4. **1. javítókör** (`b0534bb9b`): a modulillesztés a teljes úttal; zárójeles és `\`-es import; nem literál dinamikus betöltés → minden lépés; új kódfájl → minden lépés; pozitív bizonyító tesztek.
5. **2. javítókör** (`212cb19b4`): a szülőcsomagok `__init__.py`-ja is függőség; az adat- és forrásréteg minden lépést érint; a rövid sáv E1–E4 lelete.
6. **Az F291 kivétele** (`40e4d0cbe`): a teljes kapu ismét minden lépést futtat; a részleges leképezés E18-rései javítva; R1 teszt.
7. **Teljes push előtti kapu** a `40e4d0cbe`-n: 0 HIBA.
8. **Falidő-mérés:** nem futott. A teljes kapu lépésválasztása a mainnel azonos, a mérés konstrukcióból 0 különbséget adna (az orkesztrátor nem kérte).

## 2. Független ellenőrzés — push_elott, 1. ellenőrzés

ELTÉRÉS: 4 tétel

Ellenőrzött: a `13aafe83f` commit (`eszkozok/push_elott.py`, `eszkozok/teszt_push_elott.py`) a `D:\Claude\Bible-Study\f241-kapu-gyorsitas` munkafán. A modellem `claude-opus-5-5`; kért modellt a megbízás nem adott meg.

A biztonsági állítás nem áll meg. A 3. pont szerinti hiba miatt az E1, a teszt-kinyer és az osztálykapu kimarad akkor is, ha a saját kódjuk függősége változik.

**Ami rendben van:**
- `python eszkozok/teszt_push_elott.py` → „Minden teszt zöld.”
- `python eszkozok/push_elott.py --ci-egyezes` → „RENDBEN: a push_elott.py lépéslistája és a workflow egyezik.”
- `git diff --stat 835d19838 13aafe83f -- .github/` → üres, tehát a CI nem változott.
- A `ZOLD_VERZIO` 3-ról 4-re nőtt, így a régi jegyzés érvénytelen.
- Törölt, átnevezett vagy típusváltó fájlnál minden lépés fut: a diff `--no-renames`, a D/R/T állapot teljes kaput ad (`push_elott.py:426`).
- Az `eszkozok/` alatti nem .py fájl egyik mintára sem illeszkedik, ezért ott is minden lépés fut.
- A main beolvasztása vagy rebase után a jegyzett fejtől számolt diff a main változásait is tartalmazza; ha az a commit már nincs meg, a diff olvashatatlan, és minden lépés fut.
- Zöld jegyzés csak tiszta fán készül, `--lepes` és `--gyors` nélkül; a bukott lépés jegyzése törlődik (`push_elott.py:1583`, `:1292-1296`).

**1. `push_elott.py:317-329` (`_kod_talal_modul`) — a modulnév soha nem illeszkedik, ha a fájl útja az `eszkozok/`-tól pontosan a modulnév.**
- A hiba: az `elemei` listában a `rel` már az `eszkozok/` előtag nélkül áll (`:342`). Ezért a `rel == 'eszkozok/'+p+'.py'` soha nem igaz. Az `endswith('/'+p+'.py')` pedig csak mélyebben fekvő, véletlenül azonos nevű fájlra talál.
- A következmény: az `import gate`, `import general`, `from lapgen import hibafajta` és minden más közvetlen import láthatatlan.
- Bizonyíték: `P._kod_talal_modul('lapgen.hibafajta', [('eszkozok/lapgen/hibafajta.py','lapgen/hibafajta.py','hibafajta.py')])` → `set()`. Ugyanez a `gepsor` modullal → `set()`.
- Valódi fájlpárok:
  - Az `ellenoriz.py:45` `import gate as GATE` sora (és a `general`, `szerep_karoli`, `olvasoi_kapu`, `szerep_kizart`, `dontes_allapot`, `proza_1a`, `lapgen/bemenet/vizsgalt` import) miatt az E1 lépés eredménye ezektől a fájloktól függ. A leképezés szerint ezek egyike sem érinti az E1-et: a `kod_lepesei` mindegyikre `'E1' in …` → `False`.
  - A `sablon_osztalykapu.py:72-74` importálja a `lapgen/hibafajta.py`, `lapgen/szoveg.py` és `lapgen/megjelenites/md/iro.py` fájlt. Mégis: `_kod_adj['eszkozok/sablon_osztalykapu.py']` = csak saját maga, és `kod_lepesei('eszkozok/lapgen/hibafajta.py')` → az `L_OSZTALY` nincs benne (`False`).
- A teljes kapuban is kimarad: `P.teljes_lepesek({}, 'f'*40, 'e'*40, None, lambda a,b:[('M','eszkozok/gate.py')])` → `['E18','E38-E39','teszt-kapuk','teszt-szabaly']`, az E1 nincs benne. A `lapgen/hibafajta.py`-ra ugyanez az eredmény, az osztálykapu nincs benne.
- Súlyosság: **biztonságot csökkent.** A 835d19838-as szülőben a teljes kapu minden lépést futtatott (`futo = set(LEPES_AZON)`).

**2. `push_elott.py:281` — a zárójeles, többsoros import nem ad tokent.**
- A `[\w*,]+` nem illeszkedik a `(` jelre, így a modul neve sem kerül a hivatkozások közé.
- Bizonyíték: `P._kod_hivatkozasok('from lapgen.szoveg import (Horgony, Igehely,\n    Kezi)\n')` → `[]`. Valódi előfordulás: `sablon_osztalykapu.py:74`.
- A változóval hívott `importlib.import_module(nev)` sem ad `None`-t, holott a docstring (`:275`) azt állítja: „a nem statikusan kifejtett hivatkozás … `None`-t ad”. Csak az `exec`/`eval` és a relatív import ad `None`-t.
- Súlyosság: **biztonságot csökkent** (az 1. pont javítása után is álnegatívot hagy).

**3. A tesztek a kihagyás tényét igazolják, a helyességét nem (`teszt_push_elott.py` 10a1 szakasza, 506-520. sor).**
- Egyik teszt sem állítja, hogy egy lépés saját szkriptjének függősége érinti a lépést (például `hibafajta.py` → osztálykapu, `gate.py` → E1). Ezért az 1. pont hibája zölden átmegy.
- A `feladatok.py` → {E18, E38-E39, teszt-kapuk, teszt-szabaly} egyezés véletlenül igaz. Mind a 842 kódfájl legalább erre a négy lépésre képeződik le: 796 fájl pontosan erre, 37 az E1-gyel, 7 a teszt-kinyerrel, 2 az osztálykapuval együtt. Az ok a 3 exec/eval-os fájl, amely mindenre hivatkozónak számít (`teszt_arculat.py`, `vps_uzenet_or.py:146`, `teszt_tervezo.py`), nem az import-felismerés.
- Gyakorlatilag tehát csak az E1, a teszt-kinyer és az osztálykapu szűkül, és pontosan ezeknél hibás a térkép.
- Súlyosság: **biztonságot csökkent** (nincs bizonyító teszt).

**4. `push_elott.py:1375-1376` (F291) és a commitüzenet — az „ismeretlen esetben minden lépés fut” állítás két ponton nem igaz.**
- (a) Az ág első teljes futásakor, zöld jegyzés nélkül, a kapu már nem futtat mindent: a merge-base-től számolt diffre szűkít. Azt nem ellenőrzi, hogy a main CI-je azon a commiton zöld volt-e.
- (b) A commitüzenet szerint az új fájlnál minden lépés fut. A kapu viszont a munkafát olvassa, ahol az új (A állapotú) fájl már létezik, így a gráfban benne van. Bizonyíték: `P.erintett_lepesek([('A','eszkozok/gepsor.py')])[0]` → 4 lépés, nem mind a 7.
- A teszt (`:516`) csak nem létező útra igazolja a „minden lépés” esetet.
- Súlyosság: (a) **biztonságot csökkent** a helyi kapuban (a CI teljes marad); (b) a teszt és az állítás eltér.

**Sorrend súlyosság szerint:** 1 > 2 > 3 > 4a > 4b.

**Javítási irány (nem javítottam):**
- A `rel`-t az `eszkozok/` előtaggal kell összevetni.
- A zárójeles importot fel kell dolgozni.
- Nem literál útvonalú dinamikus betöltésnél (`import_module` változóval, `spec_from_file_location` nem .py-literállal) `None`-t kell adni.
- Pozitív teszt kell: `gate.py` → E1, `lapgen/hibafajta.py` → osztálykapu.
- A javítás után a `ZOLD_VERZIO`-t újra emelni kell, mert a hibás térképpel írt v4-es jegyzések érvénytelenek.

## 3. Független ellenőrzés — push_elott, 2. ellenőrzés

ELTÉRÉS: 2 tétel

A `b0534bb9b` javítás után két új álnegatív maradt; mindkettőnél az osztálykapu marad ki. A teszt és a CI-egyezés zöld.

- `python eszkozok/teszt_push_elott.py` → „Minden teszt zöld.”
- `python eszkozok/push_elott.py --ci-egyezes` → „RENDBEN: a push_elott.py lépéslistája és a workflow egyezik.”

**Az előző négy lelet:**
- **(1) OK.** A `_kod_talal_modul` most a teljes úttal vet össze. A `gate.py` → E1 és a `lapgen/hibafajta.py` → osztálykapu teszttel bizonyított.
- **(2) OK.** A zárójeles, a többsoros és a `\`-es import tokent ad. A nem literál `import_module`/`reload`/`__import__`, a `spec_from_file_location`, a `SourceFileLoader`, a `load_source`, a `run_path` és a `run_module` mind `None`-t ad. Ezt a 10a1 szakasz teszteli.
- **(3) OK.** A pozitív bizonyító tesztek bekerültek: függőség → lépés.
- **(4b) OK.** Az új (A) kódfájl mind a 7 lépést érinti (`push_elott.py:441-443`, teszt van rá). A `ZOLD_VERZIO` 5.
- **(4a) Az indok magában megáll.** A main csak zöld CI-vel kap merge-et, és a CI teljes marad. Ezzel azonban a leképezés hiányai (lásd 2.) mostantól a teljes kapuban is kihagyást okoznak.

**1. Új: `push_elott.py:333-341` (`_kod_talal_modul`) — a szülőcsomagok `__init__.py`-ja nem függőség.**
- A hiba: a `from lapgen.megjelenites.md.iro import KeszSor` (`sablon_osztalykapu.py:73`) betöltésekor a Python lefuttatja a `lapgen/megjelenites/__init__.py` és a `lapgen/megjelenites/md/__init__.py` fájlt is. A térkép csak a levél-modult veszi függőségnek.
- Bizonyíték: `kod_lepesei` → `L_OSZTALY in …` a `lapgen/megjelenites/__init__.py`-ra, a `lapgen/megjelenites/md/__init__.py`-ra és a `lapgen/szamitas/__init__.py`-ra egyaránt `False`.
- Ma a két `megjelenites` `__init__.py` 0 bájtos, ezért a kár akkor jön, ha valaki kódot ír beléjük.
- Súlyosság: **biztonságot csökkent** (kis valószínűséggel).
- Javítás: a dotted token minden előtagja (`lapgen`, `lapgen.megjelenites`, `lapgen.megjelenites.md`) legyen függőség, és kerüljön mellé pozitív teszt.

**2. Új, az F291 hozza át a teljes kapuba: `push_elott.py:218` (adat-minta) — az osztálykapu bemenete hiányzik a leképezésből.**
- A `sablon_osztalykapu.py:78-80` olvassa a `konkordancia/Konyv_normalizalo_tabla.tsv` és az `adat/olvasoi_nevtabla.tsv` táblát. Az `adat/`, `konkordancia/` minta lépései között viszont nincs `L_OSZTALY`.
- Bizonyíték: `P.erintett_lepesek([('M','adat/olvasoi_nevtabla.tsv')])` → `['E1','E38-E39','teszt-kapuk','teszt-kinyer']`. `P.teljes_lepesek({}, 'f'*40, 'e'*40, None, lambda a,b: [('M','adat/olvasoi_nevtabla.tsv')])` → az osztálykapu nincs benne (`False`). A `Konyv_normalizalo_tabla.tsv`-re ugyanez az eredmény.
- A régi hiba ez (F276), a részleges módé, de a 835d19838-ban a teljes kapu még mindent futtatott (`futo = set(LEPES_AZON)`, 1186. sor). Most a teljes kapu is kihagyja az osztálykaput, holott a bemenete változott.
- Súlyosság: **biztonságot csökkent** a helyi kapuban (a CI teljes marad).
- Javítás: a két táblát vegye fel a sablontábla-sor (`:232`) mintája, és kerüljön mellé teszt.

**Sorrend súlyosság szerint:** 2 > 1. A 2. tétel ma is valódi bemenetváltozásnál hagy ki lépést. Az 1. tétel csak akkor, ha az üres `__init__.py` fájlokba kód kerül.

Nem javítottam, nem commitoltam; a teljes kaput nem futtattam.

## 4. Független ellenőrzés — push_elott, 3. ellenőrzés

ELTÉRÉS: 1 tétel

A `212cb19b4` két javítása teljes, de a teljes kapu ma is kihagyja az E18-at, amikor csak napló, terv vagy döntés/nyitott tétel változik, holott a feladatkövető ezeket olvassa. Ez egy tétel, négy fájlcsoporttal.

- `python eszkozok/teszt_push_elott.py` → „Minden teszt zöld.”
- `python eszkozok/push_elott.py --ci-egyezes` → „RENDBEN: a push_elott.py lépéslistája és a workflow egyezik.”

**A két előző lelet javítása (OK):**
- **Szülőcsomagok `__init__.py`-ja:** a `_kod_adj` (`push_elott.py:369-372`) a pontozott modulnév minden előtagját függőségnek veszi. Teszt bizonyítja: a `lapgen/megjelenites/__init__.py` és a `lapgen/megjelenites/md/__init__.py` változása az osztálykaput érinti.
- **Adat- és forrásréteg:** a minta (`push_elott.py:221`) most minden lépést érint. A teszt mindkét kapura bizonyítja (`erintett_lepesek` és `teljes_lepesek`) három táblán: `olvasoi_nevtabla`, `Konyv_normalizalo_tabla`, `kovetelmenyek`.
- A két régi teszt igazítása helyes: a hiányos leképezést rögzítették.

**1. A szűkebb minták kihagyják az E18 valódi bemeneteit (`push_elott.py:224, 231-233`).**

Az E18 lépés `feladatok.py ellenoriz` hívása (`feladatok.py:855`, `:951-952`, `:614-615`) ezeket olvassa:

| fájlcsoport | hol olvassa | a minta lépései |
|---|---|---|
| `MUNKATERV.md` | `terv_mutato_hibak`, `TERVEK` (`:358`, `:467-473`) | „gyökér-dokumentumok”: üres |
| a `naplok/` minden `.md` fájlja | `javaslat_mutato_hibak`, `os.walk(naplok)` (`:584-600`) | „naplók”: üres |
| `DONTESEK.md`, `NYITOTT_FELADATOK.md` | `_dontes_azonositok` (`:368-376`), `_nyitott_azonositok` (`:515-518`), a javaslat-mutató állapotellenőrzésében (`:557-558`) | „nyilvántartások”: csak E1 |
| `dontesek/uj/*.md`, `nyitott/uj/*.md` | ugyanezek a függvények (`:371`; a `:515`-ös docstring: „és a nyitott/uj/ helyőrzői”) | üres |

Bizonyíték:
```
P.teljes_lepesek({}, 'f'*40, 'e'*40, None, lambda a,b: [('M', d)])
```
| `d` | eredmény |
|---|---|
| `MUNKATERV.md` | `[]` |
| `naplok/F255_javaslat.md` | `[]` |
| `DONTESEK.md` | `['E1']` |
| `NYITOTT_FELADATOK.md` | `['E1']` |
| `dontesek/uj/claude-x.md` | `[]` |
| `nyitott/uj/claude-x.md` | `[]` |

- A következmény: ha egy ág csak egy hibás `JAVASLAT-MUTATO` vagy `TERVELEM-MUTATO` táblát hoz a `naplok/` alá vagy a `MUNKATERV.md`-be, a teljes kapu kihagyja az E18-at. A 835d19838-ban a teljes kapu mindent futtatott.
- A hiba régi (a részleges mód leképezése), de az F291 a teljes kapura is kiterjeszti, ugyanúgy, mint az előző 2. leletnél.
- Súlyosság: **biztonságot csökkent** a helyi kapuban (a CI teljes marad).

**Javítási irány (nem javítottam):**
- Az E18 kerüljön be a „nyilvántartások”, a „gyökér-dokumentumok” (legalább a `MUNKATERV.md`) és a „naplók, PR-onkénti tételek” minta lépései közé. Ez utóbbiban legalább a `naplok/`, a `dontesek/` és a `nyitott/` .md fájljaira kell, ha a `.claude` és az `archivum` szűk maradhat.
- Kerüljön mellé pozitív teszt a fenti hat fájlra.
- Ha a minta lépései változnak, a `ZOLD_VERZIO`-t emelni kell.
- Az E18 szűkítésének haszna így a briefeken és a szabályfájlokon (CLAUDE, CSAPDAK, MUNKAMENET, BRIEF_SABLON) marad. Ott az E18 már most is fut.

**Nem néztem:**
- Az E1 (`ellenoriz.py`) és a `naplok/` kapcsolata rendben: az olvasott .tsv ismeretlen útvonal, a study-mappák `naplok/` alkönyvtára az adat-mintára esik, így mindkettő teljes kaput ad.
- A teszt-kapuk tesztjei a gyökér- és szabályfájlok közül nem végigellenőrzöttek (például a `teszt_indulo_teher` a `CLAUDE.md`-t). Ezek NEM ELLENŐRIZHETŐK ebben a körben.

Nem javítottam, nem commitoltam; a teljes kaput nem futtattam.

### Válasz a 3. ellenőrzéshez (a gazda, `40e4d0cbe`)

A leképezési rés harmadszor jött elő, és a további bemenetek (a „Nem néztem” pont) ellenőrizhetetlenek. A brief feltétele („a biztonság nem csökkenhet”) szerint az F291 kimaradt: a teljes kapu ismét minden kihagyható lépést futtat. A javasolt E18-javítás a részleges leképezésbe került (nyilvántartások: E1, E18; naplók/PR-onkénti tételek/parancsok: E18; gyökér-dokumentumok: E18), tesztekkel. A `ZOLD_VERZIO` 5 marad: a 4–5-ös változattal zöld jegyzés nem keletkezett (a változat nincs a mainen). Az újraellenőrzések kerete (2) ezzel kimerült; ez a változás a biztonságos irányba mozdít (kivétel és szűkítés-javítás).

## 5. Független ellenőrzés — rövid sáv, 1. ellenőrzés

ELTÉRÉS: 4 tétel
Ellenőrzött tartomány: `origin/main...835d19838`, ág `claude/f241-gepsor-rovid`, két változott fájl: `eszkozok/gepsor.py` és `eszkozok/teszt_gepsor.py`. Brief nincs, a tétel F241-D35. Ezen a modellen futottam: Opus 5.5 (`claude-opus-5-5`).

**Amit rendben találtam (kódolvasással és futtatással):**
- **1. Alapérték = régi viselkedés.** Hiányzó vagy hibás beállításnál a `rovid_helyek_szama` 0-t ad (`gepsor.py:150-165`). Ilyenkor a `Sor.__init__` a `self.rovid`-ot még a `hatul` és a `kizarolagos` kiértékelése előtt False-ra állítja (`:476-480`). Így az utótag `.jegy`, a mód `rendes`, a kizárólagosság és a hátsó jelzés megmarad. Eltérés a régitől csak a jegy új `'rovid': false` mezője, és hogy a `hatul` most `bool`. Egy szélső eset: `{"rovid_helyek": true}` értéke 1, mert `int(True)` = 1. Ez apróság.
- **2. Holtpont nincs.** A `jegyek()` alapból csak a `.jegy` utótagot nézi (`:305`). A `_hatul_akadaly` a `.jegy` és `.hatul` jegyeket nézi (`:608-609`), a rövid ág csak a `.rovid` jegyeket (`:554`). A rövid jegy tehát senkit nem tart fel, és őt sem tartja fel más sáv. A régi kódú példány sem látja a `.rovid` jegyet. A halott rövid jegyet a rövid várók törlik (`:557`), a `leszed` is (`:794-798`).
- **3. A `.jegy` szűkítés egyenértékű a régivel.** Az `allapot` régen csak `.jegy` és `.hatul` jegyeket adott, ezért a `not endswith('.hatul')` és az `endswith('.jegy')` ugyanazt a halmazt adja (`:598`, `:771`, `:785`, `:879`). A `rovid_varakozok` egyezik az `elottem` rövid ágával, ha a sáv nyitva van (helyek ≥ 1): az olvashatatlan és a más gépről jött jegyet mindkettő élőnek veszi. A külső fogyasztó, a `gepsor_var.py:62` most a rövid jegyeket is látja; ez helyes.
- **5. Tesztek és kapuk.** `python eszkozok/teszt_gepsor.py`: „Ran 90 tests in 40.990s / OK”. A UTF-8 wrapper megvan (`gepsor.py:103-106`, `teszt_gepsor.py:28-31`). A `csv` modult egyik fájl sem használja (`grep -n "import csv|csv\."`: nincs találat). A `futtat.py --valtozott eszkozok/gepsor.py eszkozok/teszt_gepsor.py --diff-alap origin/main --diff-fej HEAD` 0-s kóddal lépett ki, de csak a kimenet utolsó 25 sorát láttam (`| tail -25`). Az E52-ig 0 találat, az E51-ben 7 figyelmeztetés `adat/szamlalo_meresek.tsv`-re, ami a diffen kívül esik. A korábbi szabályok kimenetét és a `futtat.py` saját kilépési kódját nem láttam, a pipeline a `tail` kódját adta. A kapuk eredménye ezért **nem ellenőrizhető**. CI-futás erre az ágra nincs (`gh run list --branch claude/f241-gepsor-rovid`: `[]`).
- A `code-review` skill (`medium`) ugyanezt a három kódhibát adta (E1–E3); mindet kódolvasással igazoltam.

**Eltérések, súlyossági sorrendben:**

**E1 – közepes – `gepsor.py:480` (és `:479`).**
- Mi a hiba: nyitott sávnál a `--rovid --kizarolagos` a kizárólagosságot szó nélkül elejti (`self.kizarolagos = bool(kizarolagos) and not self.rovid`). A `--rovid --hatul` ugyanígy elejti a hátsó jelzést.
- Következmény: egy lapgen-osztályú futás egy másik kizárólagos futás mellett indulhat. Ez sérti a `CLAUDE.md` Munkamód 7. pontját („Egyszerre egy lapgen-tesztfutás”). Ugyanaz a parancs zárt sávnál kizárólagos marad, a viselkedés tehát a gép beállításától függ.
- Ugyanez a rés másképp is nyitva van: `futtat --rovid -- python eszkozok/lapgen/tesztek/futtat.py` alatt a belső `Sor(kizarolagos=True)` csak FIGYELEM-sort ír (`:486-491`), és elindul. A rövid sáv ráadásul a `helyek` korlátot sem nézi.
- A `main` nem utasítja el a kapcsoló-párt (`:851`), és nincs rá teszt.

**E2 – közepes/alacsony – `gepsor.py:451`, `:772`, `:786`, `:881`.**
- Mi a hiba: a `leszed` és az `allapot` a **hívó** saját `rovid_helyek_szama()`-ja szerint dönti el, melyik rövid jegy vár. A futó jegy a saját indulásakori értékét használta (`:475`), és ezt a jegy nem tárolja. Zárt sávnál a `max(1, 0)` miatt csak az első jegy számít futónak.
- Forgatókönyv: a futók `PARDES_SOR_ROVID_HELYEK=2` beállítással indultak, a `leszed` pedig változó nélkül fut, vagy közben csökkent a `gepsor.json` értéke. Ekkor a második, **futó** rövid jegy várónak minősül. Az ellenőrzés a `:805` sorban újra elvégzi a vizsgálatot, de ugyanazzal a hibás számmal, és törli a jegyfájlt. Így egy harmadik rövid futás indulhat, az `allapot` pedig „r2. vár”-t mutat egy futó jegyre.
- Ez sérti a kért 3. pontot („a `leszed` futó rövid jegyet nem töröl”). A rendes sávban ugyanez a minta már korábban is megvolt (`helyek_szama`), de a rövid sávban a `max(1, …)` és a változó gépenkénti, nem jegyenkénti olvasása új.

**E3 – alacsony – `gepsor.py:583` (`_valtja`) és `:598` (`_elavult_futok_jelzese`).**
- Mi a hiba: mindkettő kihagyja a `.rovid` jegyeket. Újabb `.rovid` jegy nem váltja ki a régebbi várakozó jegyet (sem `.rovid`, sem `.jegy`), és a futó régi rövid jegyről nem jön figyelmeztetés.
- Ugyanakkor egy újabb `.jegy` vagy `.hatul` jegy kiváltja a várakozó `.rovid` jegyet, mert a rövid `Sor` `_valtja`-ja azokat nézi. A szabály tehát aszimmetrikus.
- Ez eltér a docstringben leírt szabálytól („újabb élő `futtat` jegy kerül …”). Következmény: ugyanarra a munkafára két futás megy le, az elavult is. Zárt sávnál nincs hatása, ezért nem biztonsági hiba, de nyitott sávnál hiba. A 4. kérdésre a válaszom: nyitott sávnál hiba, alapból zárt sávnál elfogadható.

**E4 – alacsony – `teszt_gepsor.py:635-761`, `gepsor.py:836`.**
- Bizonyító teszt hiányzik: az E1–E3 esetekre, a `_valtja` rövid ágára, a `leszed --futo` rövid jegyére és az eltérő helyszámmal futó `leszed`-re.
- A `main allapot` tesztje csak megszámolja az „r” betűvel kezdődő sorokat, a „r. fut” / „r2. vár” besorolást nem nézi.
- A `leszed --futo` a leállított rövid jegyet `rendes` módként naplózza (`:836`), a mód tehát hibás a naplóban.

Fájlt nem írtam, semmit nem javítottam, nem commitoltam és nem pusholtam. A lapgen-tesztsort nem futtattam. Érintett fájlok: `D:\Claude\Bible-Study\f241-gepsor-rovid\eszkozok\gepsor.py`, `D:\Claude\Bible-Study\f241-gepsor-rovid\eszkozok\teszt_gepsor.py`.

## 6. Független ellenőrzés — rövid sáv, 2. ellenőrzés

ELTÉRÉS: 1 tétel (alacsony súlyú, nem blokkoló)
Újraellenőrzés, Opus 5.5 (`claude-opus-5-5`): a `212cb19b4` commit `eszkozok/gepsor.py` és `eszkozok/teszt_gepsor.py` része, a `D:\Claude\Bible-Study\f241-kapu-gyorsitas` munkafán. Parancs: `git show 212cb19b4 -- eszkozok/gepsor.py eszkozok/teszt_gepsor.py`. `python eszkozok/teszt_gepsor.py` → „Ran 97 tests in 44.380s / OK”.

**Az E1–E4 javítása (kódolvasással igazolva):**
- **E1 – javítva.**
  - Ha a hívás egyszerre kér rövid és kizárólagos vagy hátsó futást, a rövid kérés elesik, a kizárólagos és a hátsó jelzés megmarad (`gepsor.py:484-489`).
  - A `main` a kapcsolópárt a sorba állás előtt 2-es kóddal elutasítja (`:940-942`). Teszt: `test_rovid_nem_ejti_el_a_kizarolagost_es_a_hatsot`.
  - A rövid jegy alatt futó kizárólagos folyamat most `aktiv=True`, és saját `.jegy` jegyével beáll a sorba (`:501-505`).
  - **Holtpont nincs:**
    - a rendes nézés csak `.jegy` jegyet lát (`jegyek()`, `:305`), a külső `.rovid` jegyet nem;
    - a `.jegy` és a `.hatul` tartója soha nem vár `.rovid` jegyre, így körkörös várakozás nem alakulhat ki;
    - önmagára sem várhat: a belső folyamat külön pid-del, külön jegynévvel áll be, és az `elottem` a saját jegyénél megáll (`:582-583`);
    - a belső jegy alatti további beágyazott futás (a TARTVA már `.jegy`) nem áll sorba;
    - a zár-védelem érvényben marad, mert a `ZAR_TARTVA` vizsgálat az `aktiv=True` beállítás után jön (`:506-508`).
  - Ami ezzel jár, de nem holtpont: amíg a belső futás egy hosszú kizárólagosra vár, a külső rövid hely foglalt marad, így a többi rövid jegy addig vár.
  - Teszt: `test_rovid_jegy_alatt_a_kizarolagos_futas_sorba_all`.
- **E2 – javítva.**
  - Minden jegy a saját `rovid_helyek` értékét tárolja (`:539`).
  - A `rovid_varakozok` a jegyben tárolt értékkel sorol (`:453-459`). Ez egyezik az `elottem` rövid ágával, amely a saját `self.rovid_helyek` értékével számol (`i >= h` ⇔ `len(elotte) >= h`).
  - A mező nélküli, régi jegynél a hívó értéke érvényes, a `bool` értéket kizárja.
  - Tesztek: `test_rovid_varakozo_a_jegy_sajat_helyszamaval`, `test_rovid_futo_masik_helyszammal_sem_torlodik`, `test_allapot_besorolja_a_rovid_futot_es_varot` (ez már a pontos „r. fut” / „r2. vár” szöveget nézi).
- **E3 – javítva.**
  - A `_valtja` a `.rovid` utótagot is bejárja (`:598`).
  - Az `_elavult_futok_jelzese` a `.rovid` jegyeket is nézi, a rövid sáv várakozóit a `self.rovid_helyek` alapján zárja ki (`:613-617`).
  - A kiváltás most mindkét irányban működik.
  - Teszt: `test_uj_rovid_jegy_kivaltja_a_regi_varakozot`.
- **E4 – javítva.**
  - A `leszed --futo` a leállított jegy módját utótag szerint naplózza (`:853-854`).
  - Teszt: `test_rovid_futo_leallitasa_rovid_modkent_naplozva`.

**A megmaradt eltérés:**
- **R1 – alacsony – `teszt_gepsor.py`.** Az E3 második felére, a `.rovid` futó jegyről szóló „elavult FUTÓ jegy” figyelmeztetésre nincs bizonyító teszt. Az egyetlen ilyen teszt (`test_futo_elavult_jegyet_nem_allitja_le_csak_jelez`, `:1047-1052`) `.jegy` jegyet használ.
  - Parancs: `grep -n "elavult FUTÓ|_elavult_futok_jelzese" eszkozok/teszt_gepsor.py` → csak az 1051. sor.
  - A kód kódolvasás szerint helyes; csak a bizonyítás hiányzik.

**Megjegyzés, nem eltérés:** a rövid jegy alatt futó, nem kizárólagos belső folyamat továbbra sem áll sorba. Ilyen a `general.py:1974`, a 3–4 GB-os lapgenerálás. Ez a régi újrabelépési szabály, a rövid sáv memóriakeretét a `rovid_helyek` adja. Szándékos-e, azt a rövid sáv tervezett használata (E28 / F217) dönti el.

Nem javítottam, nem commitoltam, nem pusholtam.

### Válasz a 2. ellenőrzéshez (a gazda, `40e4d0cbe`)

Az R1 javítva: `test_futo_elavult_rovid_jegyrol_is_jelez` (`teszt_gepsor.py` 98/98). A megjegyzés (a rövid jegy alatti nem kizárólagos lapgenerálás) a bekapcsolás előtti kérdés: a `rovid_helyek` értékét és a rövid sáv használatát a bekapcsoló (az orkesztrátor, a VPS-en) a gép memóriájához méri.

## 7. Zárás

- Kész: a rövid sáv (`gepsor.py --rovid`, alapból zárva, javított láthatósággal és kizárólagos-védelemmel); az F290 import-bizonyítás a részleges és a gyors módban (javítva); a részleges leképezés E18- és adatréteg-rései javítva; az F291 kivéve.
- Tesztek: `teszt_gepsor.py` 98/98; `teszt_push_elott.py` zöld; `push_elott.py --ci-egyezes` RENDBEN; teljes push előtti kapu a `40e4d0cbe`-n: 0 HIBA.
- Mérés: a teljes kapu gyorsulása konstrukcióból 0, a falidő-mérés nem futott (az orkesztrátor nem kérte).
- Ötlet (egy sor, nem munka): a valódi gyorsításhoz lépésenkénti, mért bemenet-leltár kell (minden kihagyható lépés minden olvasott fájlja, kapuval); csak ezzel lehetne a teljes kaput biztonságosan szűkíteni.
- Nyitott: a rövid sáv bekapcsolása a VPS-en (az orkesztrátor, a merge után).
