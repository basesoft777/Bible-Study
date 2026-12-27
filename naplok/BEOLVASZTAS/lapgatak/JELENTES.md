# A lapgenerálást megállító helyek a beírások után (F241-KI23.26, claude-opus-5-6, 2026-12-27)

**Mért lelet: a TEREMT-001 a foltok után elkészül. Az ALVIL-001-nek a beírások három új akadályt adtak, mindhárom javítva; a lap így sem készül el, mert a beírások előtt sem készült el: a kézi Kivonata a kritériumot ismétli. A kilenc lapból a beírások előtt négy volt generálható, a foltok után ugyanaz a négy, új bukás nincs.**

`scope=mind a kilenc motívum | forras=VPS, eldobható klón: 99f624faf, ismert8-klon utan_* címkék, a nyolcadik lista (31fa0105a) | ts=2026-12-27` · Az ágon éles adat, kód és próza nem változott.

## 1. Lapok (`generalhato.tsv`)
| Lap | Előtte (`99f624faf`) | A hét beírás után | Nyolc beírás és a foltok után |
|---|---|---|---|
| HAMART-001, ISTENTISZT-001, ANTROP-001 | igen | igen | igen |
| TEREMT-001 | igen | **nem** | igen |
| ALVIL-001 | **nem** | nem | nem, csak a régi okból |
| TEREMT-002, HODIT-001, KIRALY-001, MENNY-001 | nem | nem | nem, ugyanabból az okból |

- A nyolcadik lista leírása (`BEIRAS.md` 7. 1.) szerint az ALVIL-001 a `99f624faf`-en jó: **ez nem igaz**, a mérésben ott is megáll.
- A main nézetgenerálása ezeken **nem áll meg**: mind a kilenc lap be van fagyasztva (`adat/lap_befagyasztas.tsv`), a `generalt_nezetek.py` egyiket sem generálja. A hiba a záró mérésben (`lap_hibaszam.py --generalj`) és a TEREMT-001 összevetésében látszana.

## 2. Okok és foltok
| Folt | Lépés | Ok | Javítás |
|---|---|---|---|
| `01_adatok_teremt_masolat` | `adatok`, a `beir_karoli_halo.py` után | A lista az `F239_U1_TEREMT-001_teljesseg_blokkok.tsv`-t javítja, a generátor viszont a másolatát olvassa (`F123_teljesseg_TEREMT-001_blokkok.tsv`, B06). A szám és a taglista jó, a másolat maradt a régi: a 36 csoportos sorból 18 tagjait nem találta. | A másolat a meglévő szkripttel újra elkészült (`python naplok/F239_U3_teljesseg_masolat.py`); a folt ennek a kimenete. |
| `02_adatok_alvil_olvasoi_alak` | `adatok`, utána | (a) A Ján 11:31 és az Mk 7:26 egyverses sora a régi, többes számú szöveget kapta (F283-kapu). (b) Az új indoklások már nem a „más szó a Károli-fordításban” címkével kezdődnek, ezért a cella a címkét is kiírja, de annak nem volt cellakezdő alakja. | (a) Két olvasói mondat az `olvasoi_indoklasok.tsv`-be; a döntésnapló szövege marad (a KI16.7 döntése: az ALVIL-001 nyolc nyitott verse a mai szöveggel marad). (b) Egy `ok_cella` sor: „Más szó a Károli-fordításban”. |
| `03_adatok_teszt` | `adatok`, a két folt után | – | Négy teszt lapgenerálás nélkül: minden motívum minden csoportos sorát igazolja a generátor saját listája; a másolat a forrása; minden kiírt indoklás átmegy az olvasói kapun; minden kiírt oknak van cellakezdő alakja. A javítás nélkül buknak. |
| `04_jel_kiemeles_cime` | `jel`, a KI23.7 1. kódja (`d0066aeed`) után | **Nem a jellista:** a hiba már előtte, a `utan_jel2` állapoton megvan. Az átváltás (D80) a teljes verstáblát használja, és a kiemelés címét (`<mark title="Jób 17:15">`) is a szótár hivatkozásának olvasta. A címben a motívum Károli-verse áll; ha ilyen szám a héberben is van, újra átváltotta volna. Hat hely, mind a seól kártyáján: Jób 17:15 (3), Jób 17:12 (2), Préd 9:12 (1). | A jelölés saját szövege nem hivatkozás, a generátor átugorja. A régi generátorban (`lexikon_general.py`) ugyanez némán rossz címet írt, ott is javítva. Három teszt, a javítás nélkül buknak. |
| `06_adatok_alvil_forrassor` | bármikor, nem a beírásokhoz tartozik | A `motivumok/ALVIL-001.md` egy forrássora mintát nevez fájl helyett (`LXX_OS/*.tsv`). Régi hiba. | A lekérdezés által olvasott 38 fájl, név szerint. |

- **Versek tételes igazolása:** `teremt_csoportok.tsv` (96 vers, 36 sor) és `alvil_csoportok.tsv` (291 vers, 31 sor). A szám és a taglista mindenütt egyezik; a motívum szava (a szópár-tábla szerint) egyik versben sem áll. Ahol a sor egy szót nevez meg, a szópár 58, illetve 219 versnél igazolja; a TEREMT-001 hét „nem” sora nem a javított sorok közül való, és a mondatuk nem állít szópárt.
- **Sorrend:** a 01–04. és a 06. folt az `utan_proza` állapotra ütközés nélkül felmegy, utána a nyolcadik lista is hiba nélkül beíródik (29 csere, 13 új sor). A 04. után a `72a520e5a` tisztán átvehető. A `TERKEP.md` a foltokban nincs benne: a 03., a 04. és az 05. után `python eszkozok/lapgen_terkep.py --ir`.
- **Új lenyomat a `VART_ALLAPOT.tsv`-hez** az `okok` lépéstől: `olvasoi_indoklasok` 27 sor, `9b320c7f17c88b9a6b2f0fd10be8be680333cab6`; `olvasoi_nevtabla` az `okok` után 339 sor, `0eb15b15a8e0c46210133e2b65fdea9519985cbd`. A TEREMT-másolatot a tábla ma nem méri.

## 3. Tesztek
A nyolc beírás után 12 érintett lapgen-tesztfájl és a három új: 265 teszt, 4 bukás. **Mind a négy a foltok nélkül is megvan** (260 teszt, ugyanaz a 4), tehát a beírásoké:

| Teszt | Ok |
|---|---|
| `teszt_szocikkek` `test_a_helyek_szama_az_elofordulas_sorokbol`, `test_a_szamok_a_2_tabla_ubs_cellajabol` | a várt érték a κατάρα második helye előtti (a nyolcadik lista kódja) |
| `teszt_szerkezet` `test_gk08a_…` | a nyolcadik lista kódja a `szotari_nave.py:105`-ben tiltott módon rak össze szöveget |
| `teszt_dontes` `test_gk21_…` | a várt 27 ok a hét beírás után 28, a nyolcadik után 29 |

Nem futott: a teljes lapgen-tesztsor és a teljes kapu.

## 4. Nyitva
1. **Két új olvasói mondat jóváhagyásra** (02. folt; az ALVIL-001 lapja be van fagyasztva):
   - Ján 11:31: „Itt a »sírhoz« a görög μνημεῖον (mnémeion), a »sírjon« a görög κλαίω (klaió) fordítása.”
   - Mk 7:26: „Itt a »síro-fenicziai« népnév áll, nem a »sír« szó.”
2. **ALVIL-001:** a Kivonat harmadik bekezdése a kritérium 28 részletét ismétli. Ez próza, a saját cikktervébe való; nem nyúltam hozzá.
3. **A nyolcadik lista gazdájának:** a 3. pont négy bukó tesztje.

## 5. JAVASLAT, nincs elfogadva: a 4.9 szakasz héber sorai (`folt/05_proza_49_heber_JAVASLAT.patch`)
**Mért lelet: a HAMART-001 lapján 16 helyről hamis, hogy „a szótár nem rendel jelentést”, 8 mondatban; az ISTENTISZT-001 lapján 0. A javítás után a HAMART-001-en pontosan ez a 8 mondat változik, a többi elkészülő lapon semmi.**

**Ok:** a lap egy sorban egy kulcsszót tart. Ha a versben a motívum másik szava is áll, a generátor annak a jelentését a sor cellájában keresi, ott nincs, és ezt a szótár hiányának mondja. Az UBS héber szótára mind a 16 helyen egy jelentést ad. **Javítás:** ilyenkor ugyanabból a szótárból kérdezi le a szót; a görög megoldás (a nyolcadik lista „16. sor” kódja) általánosítva, két teszttel. **Lépés:** `proza`, az `ismert_lap` foltjai után.

| Szó | Hamis helyek (igehely) | Régi | Új |
|---|---|---|---|
| אָבַל (ával) | Jer 23:10 | 3 ószövetségi hely: 2 helyen egy jelentés, 1 helyhez a szótár nem rendel jelentést | 3 ószövetségi hely: 3 helyen egy jelentés |
| אֲדָמָה (adámá) | 1Móz 4:10-11, 5:29, 12:3; 5Móz 28:18; Ez 12:19 | 15 ószövetségi hely: 10 helyen egy jelentés, 5 helyhez a szótár nem rendel jelentést | 15 ószövetségi hely: 15 helyen egy jelentés |
| אָרַר (árar) | 1Móz 3:17, 5:29 | 6 ószövetségi hely: 4 helyen egy jelentés, 2 helyhez a szótár nem rendel jelentést | 6 ószövetségi hely: 6 helyen egy jelentés |
| חַטָּאת (chattát) | Hós 10:8 | 2 ószövetségi hely: 1 helyen egy jelentés, 1 helyhez a szótár nem rendel jelentést | 2 ószövetségi hely: 2 helyen egy jelentés |
| חָמָס (chámász) | 1Móz 6:11 | 13 ószövetségi hely: 12 helyen egy jelentés, 1 helyhez a szótár nem rendel jelentést | 13 ószövetségi hely: 13 helyen egy jelentés |
| עִצָּבוֹן (iccávón) | 1Móz 3:17 | 3 ószövetségi hely: 2 helyen egy jelentés, 1 helyhez a szótár nem rendel jelentést | 3 ószövetségi hely: 3 helyen egy jelentés |
| רַע (ra) | 1Móz 8:21; Jer 6:7, 12:4, 23:10 | 5 ószövetségi hely: 1 helyen több lehetséges jelentés, 4 helyhez a szótár nem rendel jelentést | 5 ószövetségi hely: 4 helyen egy jelentés, 1 helyen több lehetséges jelentés |
| שָׁחַת (sáchat) | 1Móz 6:13 | 8 ószövetségi hely: 6 helyen egy jelentés, 1 helyen több lehetséges jelentés, 1 helyhez a szótár nem rendel jelentést | 8 ószövetségi hely: 7 helyen egy jelentés, 1 helyen több lehetséges jelentés |

A teljes sorok szó szerint és helyenként az UBS jelentése: `hamis_helyek_49.tsv`. A 4.9 következtetés-mondata nem változik.

**Más lapok:** ISTENTISZT-001, TEREMT-001, ANTROP-001: 0 változó sor. A ma nem generálható lapok közül a KIRALY-001 egy (1Móz 14:18-20), a MENNY-001 három helye (1Móz 6:4 kétszer, 4Móz 13:34) ilyen; az ALVIL-001, a TEREMT-002 és a HODIT-001 egy sem.

**Amit tudni kell a döntéshez:** a 4.9 bevezetője azt írja, hogy a versenkénti jelentést a 2. táblázat mutatja. A táblázat soronként csak a kulcsszó jelentését adja, a 16 hely jelentése ott ezután sem olvasható; a görög κατάρα Gal 3:13-as helyénél már a nyolcadik lista után is így lesz.

**Új lelet, a folt nem érinti:** a TEREMT-001 „2 helyhez a szótár nem rendel jelentést” mondata is hamis (Jób 38:16, 38:30: az UBS a tehómot mindkét versben hivatkozza), ugyanígy a MENNY-001-en a Jób 38:7. Az ok más: a verstábla ezeket a sorokat kézi azonosításként jelöli (`kezi_identitas_javitas`), a héber szám mezője üres, és a generátor ezt számozás-eltérésnek veszi. A mainen is megvan. `egyeb_ures_helyek_49.tsv`.
