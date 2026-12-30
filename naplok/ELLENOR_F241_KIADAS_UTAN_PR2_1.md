ELTÉRÉS: 2 tétel

Brief: `KIADAS_UTAN_gazda_brief.md`, „2. PR” szakasz. Tartomány: `1994fb027..7ee5efda4`, ág `claude/f241-kiadas-utan-tobbi`. PR és CI-futás a fejre még nincs. Szintet a bemenet nem adott, a teljes listát vettem.
Modell: kért `opus`, tényleges `claude-opus-5-6`; egyezik.

## Eltérések

1. **Az ág ütközik az 1. PR mai fejével, és a `nulladiff.sh` régi, hibás változatát hordozza.** A `12b445e68` az 1. PR-ban külön commitként (`86eff2dce`) áll, és ott az `eed6fe44a` (22:49) tovább javította. `git merge-tree --write-tree origin/claude/f241-kiadas-utan-eszkozok 7ee5efda4`: CONFLICT az `eszkozok/nulladiff.sh`-ban (4 hely) és az `eszkozok/teszt_general_atallt.py`-ban (4 hely). Az előző fejjel (`0104568ee`) az összeolvasztás még tiszta volt.
   - Az itteni változatban csak `set -u` áll (79. sor), a `lap_allapot` pedig `python … | tr -d '\r'` alakú. Ha a Python elszáll, a `tr` 0-t ad, a `|| exit 2` nem lép életbe, és a szkript mérés nélkül is RENDBEN-t írhat. Az 1. PR-ban ezt a `set -o pipefail` rendezi.
   - Teendő: az 1. PR merge-e után a két fájlnál az 1. PR változata maradjon. Ha az itteni marad, a javítás elvész.
2. **Az N-F241uvp egyik állítása nem igaz.** A tétel szerint a `teszt_visszhang_kapu.py`-t a push előtti kapu nem futtatja. Futtatja: a `teszt_futtat.py:70` (`GYORS_FUGGO`) hat bemenethez köti (köztük az `olvasoi_kapu.py`, a `lexikon_general.py` és maga a `lexikon/HAMART-001_TUDOMANYOS.md`), és a `push_elott.py:1643` ezek változásakor elindítja. A CI-re az állítás igaz. A tétel két „új tesztfájlja” közül a `teszt_atallt_lap_eszkozok.py` ezen az ágon nincs meg, csak az 1. PR-ban; az 1. PR merge-e után a mondat helyes.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | – | `claude-opus-5-6`; mind a 10 commit `Co-Authored-By` sora Claude Opus 5.6 |
| (1) E56, valós adaton | OK | `eszkozok/lap_hibaszam.py:1160` | `lap_hibaszam.py --kapu --alap origin/main`: „F1: számkiosztás miatt felmentve … adat/lapgen_sablonok.tsv”. Az E56 ettől még BUKÁS (1), mert mérőfájl is változott (`ellenoriz.py`, `general.py`, `olvasoi_kapu.py`); ez a bejelentett, későbbi újramérés |
| (1) 1. megkötés: csak a `dontes` oszlop | OK | `lap_hibaszam.py:97`, `:278` | a csere csak ezen az indexen fut, a teljes fájlnak utána egyeznie kell; a fejlécet betűre ellenőrzi |
| (1) 2. megkötés: teljes azonosító | OK | `HELYORZO_RX` | `test_bukik_elotag_azonosito` |
| (1) 3. megkötés: origin/main naplója, a mért fej óta | OK | `uj_szamparok` | a halmazkülönbség csak új sort ad; kétértelmű helyőrző kimarad; csak az ágon álló pár és hiányzó origin/main bukik (külön próbák) |
| (1) 4. megkötés: minden más eltérés újramér | OK | `csak_szamkiosztas` | szigorú UTF-8, sorvég és megjegyzéssor is számít; más lapbemenet ugyanilyen cseréje bukik |
| (1) A `dontes` nem kerül a lapra | OK | `lapgen/bemenet/nyelv.py:182` | a `SablonSor` a kulcs, mondat, paraméterek, szakasz, eredet mezőt kapja, a `dontes`-t nem. A tábla más olvasóinál (`ures_szakasz`, `olvasoi_kapu`, `hibaok_szamlalo`, `lexikon_general`) kereséssel sem találtam a `dontes` oszlop olvasását |
| (1) Megkerülhető-e | OK, utat nem találtam | – | a párhoz a main naplójába kell írni; `teszt_lap_hibaszam.py`: 148 teszt, OK |
| (2) E5 a kiadási lapcommiton | OK | `szabalyok.py:359` | `futtat.py --diff-alap 2d55f7674 --diff-fej 4b43117fc`: „E5 (0 talalat)” |
| (2) E5 új sor nélkül | OK | – | a régi kódon a CI-futás 52603566125 naplójában 33 lapsor („torolt cimsor”). Az új kódon a fordított diff (`4b43117fc..2d55f7674`, nincs új kiadás-sor): „E5 (HIBA: 70)”, tehát a mentesség nem általános |
| (2) Mentesíthet-e fölöslegesen | OK, két szűk réssel | `szabalyok.py:359` | (a) a mentesség nem csak a gépi commitra szól: ha egy PR új kiadás-sort hoz, vagy a sor már a mainen van, de a lap még nem íródott újra, a kézzel törölt lapcímsor sem jelez. Az Action a lapot újraírja, így ilyen szerkesztés nem marad a lapon. (b) fájlonként mér: ha egy kiadás a `_KIZARASOK.md`-t nem változtatja, annál a mentesség a következő lapcommitig nyitva marad. Ma ilyen fájl nincs (a négy lapfájl utolsó commitja `4b43117fc`; ALVIL, ANTROP: nincs újabb sor). A döntés (DT-F241dpc) szövegével mindkettő egyezik |
| (3) `ellenorzes.yml` | OK | `ellenorzes.yml:48`, `:187` | az őr kódja outputba megy; a záró lépés `always()`, üres kódnál is bukik; `continue-on-error` egyiken sincs. Az összegző job a `failure`, `cancelled`, `skipped` eredményre is bukik. Zöldre vezető utat nem találtam. Push-on az őr eddig sem futott |
| (4) V4 | OK | `olvasoi_kapu.py:1658` | a régi minta csak `LXX: ugyanaz a szó`-ra illett, a „Septuaginta:” alakot nem láthatta; az új próba ezt adja be |
| (4) V6 | OK | `olvasoi_kapu.py:1760`, `:1804` | a küszöb 3 azonos mondat. A próba három sorából a régi kód csak kettőt vont össze, tehát ott nem jelzett |
| (4) A19, a régi ellenőrzés | OK | `lexikon_general.py:5378` | hat cellánál rövidebb sort átugrik, a mai tábla ötoszlopos: üresen teljesült |
| (4) A19, az új próba futása | NEM ELLENŐRIZHETŐ | `lapgen/tesztek/teszt_lxx.py:97` | lapgen-teszt, ezen a gépen tilos. Olvasva: a 21 és a 15 sort egyenként rontja, rontás nélkül tisztát vár, és a darabszámot is rögzíti |
| (4) `teszt_kesz_lap_hamart.py` | OK | – | soronként összevetve a `1994fb027`-tel. Egy próba tűnt el (`test_a19_egy_forras`), amely üresen teljesült; pótlása a `teszt_lxx.py`-ban. A többi átírt állítás a mai szöveget köti, több helyen szigorúbban (összegek egyezése, 6 pár és 8 hely). Apró lazulás: a fejléc négy bekezdését külön keresi, a sorrendjüket nem |
| (4) `teszt_visszhang_kapu.py` | OK | – | az arany minta már nem lehet üres (legalább 8, ill. 10 sor); minden szabályhoz van rontás, a V4–V7-hez a valódi táblasoron is |
| (5) Nyitott tételek | ELTÉRÉS (2.) | `nyitott/uj/f241-kiadas-utan-tobbi.md` | igaz: uvo (`push_elott.py:1526` előbb, `:1550` utóbb), uvr (`lexikon_v2_migracio.py:282`, `f127_res_eles.py:61`), uvt (H7121 3, 16, 20 és H7451 5: `nyers`), uvu (nincs H8034–Ézs 56:6 sor), uvv (`lapgen_sablonok.tsv:1196`: `var`). uvs: a forrásokkal egyezik, két helye a mai táblában megvan (H7549/2, H6307/3); a többit nem mértem. uvq: NEM ELLENŐRIZHETŐ, nem néztem végig |
| (5) A három ellenőri jelentés | OK | `naplok/ELLENOR_F241_KIADAS_1–3.md` | `git hash-object --no-filters`: `50183f76…`, `6bd407c0…`, `1ea69088…`; a forrás, a munkafa és a commit páronként azonos |
| (6) Lapfájl, `adat/` | OK | – | `git diff --name-only … -- lexikon nyilt_mag generalt_proba adat`: csak `adat/ismert_helyi_bukasok.tsv` |
| Brief: hash-őr, címsor, E56, jelentések, régi hibák, `teszt_f212_cs3`, `test_karoli_f85_es_tahot` | OK | – | mind a diffben. A hibahely-tábla, a hash-mérce és az E56-mérés bejelentetten később jön |
| 12b445e68 és a többi commit | ELTÉRÉS (1.) | `nulladiff.sh:79`, `:153` | l. fent; a commit tartalmát egyébként nem néztem |
| Döntések (dpa–dpd) | OK | `dontesek/uj/f241-kiadas-utan-tobbi.md` | a kóddal egyeznek; a helyőrzők az origin/mainen nem szerepelnek |
| A1, A2 | OK | – | a nyitott tételek `manual` jelölésűek; A2-höz l. az (5) sort |
| A3–A6 | nem érintett | – | tanulmány, motívumforrás, lapszöveg nem változott |
| code-review (medium) | lefutott | `nulladiff.sh:181` | egy lelet (a `pipefail` hiánya); a kódban ellenőriztem, az 1. tétel része |
| CI | nincs futás | – | `gh run list --branch …-tobbi`: üres. A teljes `futtat.py`-t a saját diffre nem futtattam, az E1–E56 ítélete a CI-re vár |

## Tesztek (saját futás)

| teszt | eredmény |
|---|---|
| `teszt_lap_hibaszam.py` | 148 teszt, OK |
| `ellenorzes/tesztek/test_szabalyok.py` | 446 teszt, OK |
| `teszt_workflow_szetosztas.py` | 28 teszt, OK |
| `teszt_kesz_lap_hamart.py` | 66 teszt, OK |
| `teszt_visszhang_kapu.py` (WSL) | 31 teszt, OK |
| `teszt_f212_cs3.py` | 24 teszt, OK |
| `teszt_bdb_vers_jelentes.py` (WSL) | 68 teszt, OK |
| lapgen-tesztsor, `teszt_general_atallt.py` | nem futott (tilos, ill. a másik ellenőré) |

## Kötelező ellenőrzőlista

1. Törölt sorok: adatban 1 (`ismert_helyi_bukasok.tsv`, a `test_karoli_f85_es_tahot` sora; a teszt zöld). Próba: 1 törölt (`test_a19_egy_forras`).
2. Kulcstartomány: a diff nem érint Strong-kulcsos táblát.
3. Nulla-diff: csak annyit igazoltam, hogy a commitolt lapok nem változtak. Azt nem, hogy az új generátor ma bájtra ezeket adja; lap itt nem készült.
4. Sorszám: `adat/ismert_helyi_bukasok.tsv` −1; más `.tsv` nem változott. Bontási napló nem kell.
5. A brief tiltásai: `push_elott.py` érintetlen (nyitott tétel lett belőle); törlés nincs; lap- és adattartalom nem javult.

## Megjegyzések (nem eltérés)

- A `teszt_bdb_vers_jelentes.py` mind a 68 próbája zöld, a listában mégis áll még három ismert bukása (`test_maganyos_ii_fo_tagolas`, `test_regi_oszlopok_bajtra_azonosak`, `test_h1004_nincs_hamis_folytatas`). Ezek a sorok elavultnak látszanak.

Súlyossági sorrend: 1. (merge előtt rendezendő), 2. (egy mondat javítása).
