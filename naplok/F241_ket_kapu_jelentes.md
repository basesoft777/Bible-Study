# F241-D35 — két kapu: bemenet-teljesség és üres szakasz (jelentés)

**Mért lelet:** 30 hiányzó (küszöbös motívum × kötelező bemenet) pár a mai adaton, ebből 6 a szerkesztő által elfogadott kivétel, 24 marad jelezve (3 valódi hiány, 20 nulláról készülő vagy befagyasztott lap, 1 döntéskérő); az üres szakasz kapu a 17 lapon 0 üres és 4 jelzett hiányt talál. A külső (DeepSeek) kód a független ellenőrzésen 8 eltérést adott, ebből a kiváltó esetet érintő hiba (E5: a puszta alcím tartalomnak számított) a javítókörben javítva.

*Gazda: claude-opus-5-5 (kért: claude-opus-5-5). Ág: `claude/f241-ket-kapu`. Alap: a szerkesztő, 2026-12-19: „Igen, indítsd” (a bevitel); a kivétellistáról: „Elfogadom”.*

## 1. A menet

1. **A DeepSeek két köre** (`naplok/KULSO_DEEPSEEK_ket_kapu_eredmeny_2026-12-16.md`, `…_ket_kapu_2_eredmeny_2026-12-16.md`): a kódrész (`eszkozok/bemenet_teljesseg.py`, `eszkozok/ures_szakasz.py` és tesztjeik) `git apply`-jal; az első diff hibás fejlécű `adat/SEMA.md`-hunkja helyett a 2.102 kézzel, a jóváhagyott állapothoz igazítva. *(proveniencia: scope=manual | forras=a fő munkafa `naplok/KULSO_DEEPSEEK_ket_kapu_2026-12-16.diff`, `…_2_2026-12-16.diff` | ts=2026-12-19)*
2. **Kivétellista** (`adat/bemenet_teljesseg_kivetelek.tsv`, 6 sor): a Codex tervezetéből (`naplok/KULSO_CODEX_kivetel_4_tervezet_2026-12-17.tsv`), a lágy kötőjelek nélkül, `DT-F241btk` döntéshivatkozással. A 3 valódi hiány: N-F241btka–c; a bukó mód előtti finomítás: N-F241btkd.
3. **Kiegészítések a külső kódhoz:** érvénytelen kivételsor (fejléc, üres mező, döntésre nem mutató `dontes_ref`, kettős kulcs) HIBA és nem takar; elavult kivétel figyelmeztetés.
4. **CI:** a két kapu a `gyokerok` jobban figyelmeztető (jelentés) módban, nem bukik; a tesztek a `feladatkovetes` jobban és a `push_elott.py` lépéslistáján (`--ci-egyezes`: RENDBEN). A bukó módra (`--kapu`) váltás külön döntés.
5. **Javítókör** a független ellenőr után (E1–E8, l. lent és a `e3e079371` commit).
6. **Teljes push előtti kapu** (a 494848410-on): egyetlen HIBA az E16 (a PR-cím „[ELLENŐRZŐ]” előtagja), a többi lépés RENDBEN.

## 2. Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 8 tétel
F241-D35 „két kapu”, origin/main...494848410 (merge-base 2ce83781c). Modell: claude-opus-5-5. A szint nincs megadva, ezért a teljes listát néztem; a diffben nincs tartalmi réteg. Kódos diff, ezért a `/code-review medium` lefutott; a leletei közül csak a saját paranccsal igazoltakat vettem át.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0 modell | OK | – | a session modellje claude-opus-5-5; a menet nem írt `modell` mezőt |
| 1 szabály, mai adat | OK | `eszkozok/bemenet_teljesseg.py` | `python eszkozok/bemenet_teljesseg.py`: 24 HIBA, 6 kivétel (24+6=30, egyezik a DT-F241btk számával), kilépési kód 0, `--kapu`-val 1. Az ANTROP-001 B38 és B39 HIBA, vagyis a kiváltó bemenethiány fennakad. A 6 küszöbös motívum oszlopértékeit `git show HEAD:<tábla> \| cut \| uniq -c` paranccsal számoltam (B38, B39, B40, B45, B46, B50, B67, B70, B76): mind egyezik a kimenettel |
| E1 üres tábla | ELTÉRÉS (közepes) | `bemenet_teljesseg.py:159-163, 233` | Motívumoszlopnak csak az az oszlop számít, amelynek van azonosító alakú értéke. Ha a tábla 0 adatsoros, a bemenet a `nem_motivumonkenti` listára kerül, és egy motívumra sem ad HIBA-t. Ez éppen a D35-ös eset (pl. a `visszhang_tanuk.tsv`-ben csak a fejléc marad). Az SEMA 2.102 a felismerést csak az oszlopnévhez köti, a kód eltér tőle |
| E2 hiányzó fájl | ELTÉRÉS (közepes) | `bemenet_teljesseg.py:230-232, 333` | Ha egy kötelező, aktív bemenet fájlja hiányzik, a bemenet `nem_eldontheto` lesz. A `van_hiba` ezt nem nézi, ezért `--kapu`-val is 0 a kilépési kód, és a CI összefoglalóját szűrő grep sem mutatja |
| E3 `*` sor | ELTÉRÉS (alacsony) | `bemenet_teljesseg.py:242` | A `*` sor minden motívumnál számít, az `allapot` mezőt a kód nem nézi. `git show HEAD:adat/funkcio_kapcsolok.tsv`: `SZPA_JOIN * felfuggesztve`, ezért a TEREMT-002 B53 értéke 3 (2 aktív sor + 1 felfüggesztett). Az `elutasitasi_okok.tsv`-ben 15 `*` sor van, így a B56 soha nem bukhat |
| E4 kettős kulcs | ELTÉRÉS (alacsony) | `bemenet_teljesseg.py:126-129`; `teszt_bemenet_teljesseg.py` | Kettős kulcsnál a második sor HIBA, de az első továbbra is eltakarja a hiányt. A gazda állítása szerint „nem takar”. A kettős kulcsra nincs teszt (a 10 tesztben nem szerepel) |
| 2 üres szakasz, mai lapok | OK | `eszkozok/ures_szakasz.py` | `python eszkozok/ures_szakasz.py`: 17 lap, 708 sablonmondat, 0 üres, 4 jelzett_hiany, kilépési kód 0 |
| E5 a kiváltó eset | ELTÉRÉS (magas) | `ures_szakasz.py:184`; `lapgen/megjelenites/md/hatastortenet.py:387, 401, 449` | A mai generátor a 9. szakaszba mindig kiírja a `### Ókori értelmezők` alcímet (a `_tanuk` mindig lefut). Az alcím a szülőnél tartalomnak számít, így a csak bevezetőből álló 9. szakasz nem HIBA. Az alszakasz `s9.tanu.nincs` mondata miatt csak jelzett_hiany lesz. A `test_ures_szakasz_hiba` alcím nélküli műlapon igazol, nem a valódi kimeneten. A friss lap nincs a repóban, ezért ez kódolvasásból levont következtetés |
| E6 sablon-illesztés | ELTÉRÉS (alacsony; ma 0 eset) | `ures_szakasz.py:82-90, 111-112` | Az adatot hordozó sablonok bevezetőnek számítanak (`s9.osz.szopar.kovet`, `e2.ubs.mt`: `{elem} *(… {vers})*`; a teszt 86-91. sora ezt kifejezetten elvárja). A `NINCS_SZAVAK` részsztring-egyezéssel működik, ezért nem hiányt mondó sablont is hiánynak vesz: `s4.p7.labjegyzet` („nem közöl”), `s4.p14.modszer`. Ezt `git show HEAD:adat/lapgen_sablonok.tsv \| grep` paranccsal igazoltam. A code-review további ures_szakasz-leletei (`<!--` utáni tartalom, kódblokkon belüli `#`, UnicodeDecodeError) igazolatlanok: NEM ELLENŐRIZHETŐ |
| 3 kivétellista | OK | `adat/bemenet_teljesseg_kivetelek.tsv` | Összevetettem a tervezettel (`naplok/KULSO_CODEX_kivetel_4_tervezet_2026-12-17.tsv`, `cut -f1-3`): a 6 kulcs és indok egyezik, a lágy kötőjelek száma 0 (a tervezetben 2 volt). Mind a 6 sorban `dontes_ref=DT-F241btk` és `scope=manual` proveniencia. Új tábla, +6 sor (<10) |
| 4 döntés és nyitott tétel | OK | `dontesek/uj/f241-ket-kapu.md:1`, `nyitott/uj/f241-ket-kapu.md:1-3` | A helyőrzők illeszkednek az `szabalyok.py:1448-1449` E26-mintájára. Mindkét idézet („Elfogadom”, „Igen, indítsd”) szó szerint áll. A 3 nyitott tétel (ALVIL B38, B39; ISTENTISZT B40) egyezik a besorolással |
| 4 idézet | NEM ELLENŐRIZHETŐ | `nyitott/uj/f241-ket-kapu.md:1` | A „D: Zsolt 6–141” idézet (`git grep "Zsolt 6"`) a repóban sehol máshol nem fordul elő, a forrása nem igazolható |
| 5 CI | OK, egy ELTÉRÉS-sel (E7) | `ellenorzes.yml:304-325`; `push_elott.py:144-191` | A lépés `continue-on-error: true`, `set +e`, `exit 0`, és a `gyokerok` jobban áll. `push_elott.py --ci-egyezes`: „RENDBEN: … egyezik” |
| E7 a teszt jobja | ELTÉRÉS (alacsony) | `ellenorzes.yml:628-631` | A tesztek a `feladatkovetes` jobban futnak (az 538. sortól), nem a `tesztek_2`-ben (366-466). A gazda állítása téves, a futást ez nem érinti |
| 5 CI-futás | NEM ELLENŐRIZHETŐ | – | `gh run list --branch claude/f241-ket-kapu`: `[]`, a head-re nincs futás. A teljes kaput a kérés szerint nem futtattam |
| 6 tesztek | OK | – | `teszt_bemenet_teljesseg.py`: 10 teszt, OK; `teszt_ures_szakasz.py`: 8 teszt, OK. A 4 új .py fájlban megvan az UTF-8 wrapper, a `csv` modult egyik sem importálja |
| 7 naplók | OK (titok); ELTÉRÉS (E8) | `naplok/KULSO_*` | A titokmintákra (sk-, ghp_, api_key, token=, secret, password, C:\Users) futtatott `grep` 0 találatot adott |
| E8 hivatkozás | ELTÉRÉS (alacsony) | `dontesek/uj/f241-ket-kapu.md:1` | A döntés a `naplok/F241_ket_kapu_jelentes.md` fájlra hivatkozik, de `git ls-files` szerint az ágon nincs ilyen. Az 5 DeepSeek-naplóra csak egymásból mutat hivatkozás (`git grep -l`), a proveniencia-lánc tehát a jelentésfájl megírásáig nyitott |

A CI-figyelmeztetésre kiírt mai 24/6 eredmény helyes. A kapuknak viszont mindkét irányban vannak vak foltjai: a legsúlyosabb az E5, mert a mai generátorral a kiváltó üres 9. szakasz nem HIBA lenne. Utána az E1 és az E2, mindkettő a bukó módra váltás előtt javítandó, és az E1 az SEMA 2.102 szövegét is érinti.

### Besorolás és javítás (a gazda, `e3e079371`)

- **E1, E2, E3, E4:** javítva, tételenként bizonyító teszttel (`teszt_bemenet_teljesseg.py` 14 teszt).
- **E5:** javítva. A szakaszt a kapu az alszakaszaival együtt ítéli meg, a puszta alcím nem tartalom (teszt: üres alcím → a szülő HIBA). Az ellenőr konkrét esete (alcím + `s9.tanu.nincs` mondat) szándékosan jelzett hiány marad, mert a lap kimondja a hiányt; hogy a hiány oka bemenethiány, azt az 1. kapu fogja (az ANTROP-001 B38/B39 HIBA). Ezt a SEMA 2.102 rögzíti.
- **E6:** a bukó módra váltás előttre nyitott tétel (N-F241btkd), mert ma 0 esetben hat, és a finomításhoz sablononként kell döntés.
- **E7:** a korábbi commitüzenet téves állítása; a PR-leírás a helyeset mondja.
- **E8:** ez a fájl.
- **Az idézet:** kivéve a nyitott tételből.

## 2b. Független ellenőrzés — 2. ellenőrzés

RENDBEN
Újraellenőrzés a `e3e079371` (javítás) és a `f97ab644e` (jelentés) commiton; a HEAD a f97ab644e3c8, a munkafa tiszta. Modell: claude-opus-5-5.

| pont | eredmény | bizonyíték |
|---|---|---|
| tesztek | OK | `teszt_bemenet_teljesseg.py`: 14 teszt, OK. `teszt_ures_szakasz.py`: 11 teszt, OK |
| CI-egyezés | OK | `push_elott.py --ci-egyezes`: „RENDBEN: … egyezik” |
| 1. kapu, mai adat | OK | `bemenet_teljesseg.py`: 24 hiányzó, 0 hibás kivételsor, 0 nem eldönthető, 6 kivétel. Kilépési kód 0, `--kapu`-val 1. A 24 HIBA-sor tételesen azonos az 1. ellenőrzésben kapottal |
| E1 | OK | `bemenet_teljesseg.py` `motivum_oszlopok`: a `motivum…`, `id_a`, `id_b` oszlop a fejléc alapján is motívumoszlop. Az `id` oszlopé csak akkor, ha az értéke motívumazonosító, egyébként az `ures_id_tabla` dönt, és a bemenet nem eldönthető. A kötelező bemenetek közül névvel csak a `visszhang_megfelelok`, `visszhang_tanuk`, `vitatott_forrasok` (`motivum`) és a `motivum_kapcsolatok` (`id_a`/`id_b`) érintett (a fejléceket `git show` paranccsal néztem), mind valódi azonosítóoszlop, ezért új álpozitív nincs. Teszt: `test_ures_motivumoszlopos_tabla_hiba` |
| E2 | OK | `van_hiba` most a `nem_eldontheto` listát is nézi. A kiírás `HIBA  nem_eldontheto …`, ezt a CI-összefoglaló `^(HIBA\|…` grepje is elkapja. Teszt: `test_ures_id_tabla_es_hianyzo_fajl_nem_eldontheto_hiba` |
| E3 | OK | A kötelező, oszlopos táblák közül csak a `funkcio_kapcsolok.tsv`-ben van `allapot` oszlop (9 aktiv, 1 felfuggesztve, 4 kivetel sor). A TEREMT-002 B53 értéke 3-ról 2-re csökkent, a felfüggesztett `SZPA_JOIN *` sor már nem számít |
| E4 | OK | A kétszer álló kulcs egyik sora sem takar (`latott - ketszer`), ez az SEMA 2.102-ben is így áll. Teszt: `test_ketszer_allo_kulcs_egyik_sora_sem_takar` |
| E5 | OK | `ures_szakasz.py` `lap_ellenoriz`: alulról összegzi az alszakaszokat, a puszta alcím már nem tartalom. A mai eredmény változatlan: 17 lap, 0 üres, 4 jelzett_hiany, a jelzett szakaszok ugyanazok, új álpozitív nincs. A korábbi rés (alcím → tartalom) lezárult: `test_ures_alcim_nem_tolti_meg_a_szulot` |
| E5 elvetése | megáll | A mai generátorral a kiváltó szerkezet (bevezető, `### Ókori értelmezők`, `s9.tanu.nincs`) jelzett hiány, nem HIBA. A bemenethiányt az 1. kapu fogja: az ANTROP-001 B38 és B39 ma is HIBA (sor 56, 74). A visszhangblokk hiányát a lap maga nem mondja ki; ezt csak az 1. kapu fedi, és csak addig, amíg a motívum küszöbös és nincs rá kivétel |
| E6–E8, idézet | OK | Az N-F241btkd nyitott tétel bekerült. A `naplok/F241_ket_kapu_jelentes.md` létezik (f97ab644e, +58 sor). A „Zsolt 6” idézetre a `git grep` a `nyitott/` alatt nem talál, kikerült |

Két apró kozmetikai maradék, egyik sem eltérés:
- `eszkozok/ures_szakasz.py:208`: halott `if True:` ág.
- `eszkozok/bemenet_teljesseg.py:47`: a `DONTES_REF_RX` megjegyzése a `NEM_ELO_ALLAPOT` fölé került (a konstans az 50. sorban áll).

A head-re nincs CI-futás, mert a kérésre csak a helyi parancsok futottak. A `bemenet_teljesseg.py` kimenetét ideiglenes fájlba irányítottam, hogy szűrni tudjam: `C:\Users\bases\AppData\Local\Temp\claude\s\254665388333\scratchpad\bt.txt`. Repófájlt nem írtam.

### A két kozmetikai maradék

Javítva (`7f66c7ad5`).

## 3. Zárás

- Kész: a két kapu (figyelmeztető módban), a 6 kivétel, a SEMA 2.102, a DT-F241btk, az N-F241btka–d.
- Tesztek: `teszt_bemenet_teljesseg.py` 14/14, `teszt_ures_szakasz.py` 11/11; `push_elott.py --ci-egyezes` RENDBEN.
- Mai eredmény: 24 hiány, 6 kivétel; 17 lap, 0 üres, 4 jelzett hiány.
- Nyitott: a bukó mód (külön döntés, előtte N-F241btkd); a 3 valódi hiány pótlása (N-F241btka–c).
