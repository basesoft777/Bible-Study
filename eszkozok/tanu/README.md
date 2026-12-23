# tanu — kéttanús BDB-lista és tanúarchívum (F241 KI22.9, D56)

`python eszkozok/tanu/tanu.py {igehely|szorend|hash|hash-tavoli|hash-osszevet}` a repó gyökeréből.
Ellenőrző: `python eszkozok/tanu/teszt_tanu.py`. Az eszköz adatot nem ír, az archívumból csak olvas.

## Tanúk

| Tanú | Fajta | Mire |
|---|---|---|
| `SEFARIA_BDB` | gépi szöveg, repón kívül (`D:\pardes_tanu\bdb\api`) | csak jelez |
| `TAHOT` | szerkesztett | igehely: a szócikk szava a hivatkozott versben (MT → Károli: `bdb_vers_jelentes`) |
| `MACULA_HEBER` | szerkesztett | szórend: a szavak egymás után, szóhatárral |

`beirhato=igen` csak ha mindkét tanú `igazol`, és egyik sem `cafol`. A tanúmező alakja a `KI23.1` beolvasztóé
(`NEV::hely::itelet::idezet`, ` ;; `).

**A Sefaria szövege a repóba nem kerül** (`D:\pardes_tanu\bdb\LICENC.txt` 5.): a követett listákban a SEFARIA_BDB idézete `sha256:…`
lenyomat. A `KI23.1` beolvasztónak betű szerinti idézet kell: `python eszkozok/tanu/tanu.py <igehely|szorend> --idezettel <repón kívüli mappa>`.

## Szabályok

**Igehely** (`naplok/TANU_meres/igehely.tsv`; bemenet: a 652-es angol lista az alap commitról és `kiegeszito_igehely.tsv`):
a Sefaria **ugyanazon a ponton** (a szomszédos hivatkozások egyeznek) az új helyet idézi; a TAHOT-ban a szó az új versben
áll, a régiben nem. Célpont csak az a hivatkozás, amelyik ma a régi könyvben oldódik fel; `elofordulas` = hányadik.
Osztályok: `ket_tanu`, `ellentmondo`, `gyanus_magyar`, `mas_helyet_idez`, `vegyes`, `kivetel` (`kivetel_igehely.tsv`).

**Szórend** (`szorend.tsv`; bemenet: az `adat/bdb_forras_jelolt.tsv` `heber_sorrend` / `jelolt_marad` sorai az alap
commitról): a Sefaria szócikkében egyetlen, a maitól eltérő rend áll; a Macula szóhatáros próbáján a javasolt rend megvan,
a mai nincs (a mai rend a toldalék leválasztásával sem). Beírható csak, ha az igazoló verset a szócikk idézi, egynél több a
teljes szó, és nincs `akadaly` (`nem_idezett`, `kotojel`, `rovidites_jel`). Kihagyásjeles futam nem mérhető.

**A terv 202 soros halmaza:** `python eszkozok/tanu/terv202.py` újraméri a terv módszerével (teljes szócikk, teljes
megfordítás; TAHOT a szócikk verseiben), és a `naplok/TANU_meres/szorend_202.tsv`-be írja a közös, kiesett és új sorokat.

**Regressziós próba:** `teves_proba.tsv` (az ellenőr által hibásnak talált sorok); egyikük sem lehet beírható.

## Alap és korlátok

- Alap: `cd1ebe1f3` (a `claude/f241-bdb-egyreteg` ága, még nincs a main-en). A sorok a `KI23.9` utáni adatra
  vonatkoznak; írás előtt a `regi` alak egyezését a fogyasztónak ellenőriznie kell. Újrafuttatáshoz a commit kell.
- Archívum vagy alap commit nélkül a teszt a forrás-ellenőrzést kiírva kihagyja; a teszt nincs a CI-ben.
- A Macula és a TAHOT ugyanarra a héber alapszövegre épül (Westminster): a héber szórendre egy tanúnak számít.
- A nem mért osztályok nem javaslatok.

## bdb_szabaly.py (F241 KI22.16): betűcsere és versszám a nyers BDB-ben

`python eszkozok/tanu/bdb_szabaly.py [--ir] [--ts D] [--minta N --mag M --jel J]`, a Sefaria-archívummal
(`PARDES_TANU_BDB`); nélküle 2-es kilépés, írás nélkül. Kimenet: `naplok/TANU_meres/bdb_szabaly_{l12,vershiv}.tsv`; a
Sefaria szövege helyett csak lenyomat áll bennük. Teszt: `teszt_bdb_szabaly.py`.

- **L12:** a mai alak váza a Sefaria szócikkében sehol, a cserélt alak ugyanazon a helyen ott van (±3 szón belül közös
  szomszéd), a Biblia-oldal a közeli hivatkozásokból dől el. Számít: `egy_csere`, `ket_csere`, `alak_biblia`; jelölt:
  `ketiv` (a szó mellett `Kt` áll), `betoldas`, `csak_sefaria`, `slot_nelkul`.
- **VERSHIV:** `pont` (a Sefaria ugyanazon a ponton ugyanabban a könyvben más verset idéz, a Strong csak az újban áll);
  `futam` (a hivatkozás melletti héber futam a versben nem áll, a fejezet más versében igen, ±2 versen túl; két vagy több
  szónál egyetlen célvers, egy szónál csak a szócikk Strongjának alakjával és legfeljebb három célverssel; tanú: a Sefaria
  ugyanazt a hibás helyet vagy a célverset idézi). A zárójeles futam a felsorolás utolsó tagjáé; `)` utáni hivatkozásnak nincs
  előtte álló futama. Jelölt: `pont_ketes`, `futam_tanu_nelkul`, `szamozas` (Tízparancsolat: 5Móz 5:17-től és 2Móz
  20:13-tól a +3 versre álló cél számozási eltérés). A `regi` MT-számozású (a
  `bdb_vers_jelentes` `mt_vers`-e), az `uj` is az, ha a megfeleltetés egyértelmű. A más könyvet idéző helyek nem ide
  tartoznak (`BDB-KONYVFELOLDAS`); számuk a tábla fejlécében áll.
- **Lefedettség (a fejlécben):** `nincs_szocikk`: hivatkozás, amelynek Strongjához a Sefariában nincs BDB-szócikk;
  `nincs_pont`: van szócikk, de a `pont` próbához a hely nem azonosítható (nem bontható a mai vers, nincs egyező
  szomszédú link) vagy a ponton több eltérő vers áll. Ezeken a `pont` próba nem futott le (a `futam` igen, tanú nélkül).
- **`bdb_szabaly_nem_hiba.tsv`** (kézi): a tévesnek ítélt számító sorok (`ok_id, strong, poz, alak, indok`); az adatmérő
  `nem_hiba` állapottal hozza, nem számítja.

