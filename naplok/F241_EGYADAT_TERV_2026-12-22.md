# F241 — egységes adatjavítási terv (2026-12-22)

*Öt részből áll, együtt egy terv. Ütközésnél a sorrend: 0/c (3.4), 0/b (3.3), 0/a (3.2), I. (3.1), II. (3). **A végrehajtandó sorok az `adat/terv_taskok.tsv`-ben és az `adat/terv_lepesek.tsv`-ben állnak; a II. rész A) és B) táblája a 3.3 állapota.** Összeépítette a kapitány (local_8bf486e4), tartalmi átírás nélkül. Állapot: **elfogadva** (a szerkesztő, 2026-12-22: „Igen, elfogadom a tervet, mehet a repóba”); utána a 3.3 változás épült be, a szerkesztő észrevételére („szeritem az majdnem felesleges feledat”). Végrehajtás nem indult.*

**A szerkesztő döntései, 2026-12-22, szó szerint: „ezek elfogadva”, az 1. pont utóbb módosítva.**
1. Szkennelt szövegből nem javítunk, a nyomtatott Thayer nem töltődik le („de ezek ugyanúgy scenneltek: valószinű több a hiba nem kevesebb”; „Ettől nem javulás várható hanem rosszabb adatminőség”).
2. Az első Workflow-próba a KI22.3 (szűkítve kb. 4,3 USD listaáron), előfizetésből; a futás jóváhagyása taskonként a szerkesztőé.
3. Ha egy kiesett szó nem pótolható, a hiány látszik; a szövegét a szerkesztő hagyja jóvá mintán.
4. A nyomtatott könyv saját tévedését jelöljük, nem javítjuk; csak ha bizonyított.
5. A versszámozás javítása a kiadás után megy. (Felülírva: D60.)
6. Fizetős külső visszakövetés most nincs.

# 0/c. rész

# Változáslista 3.4: a négy szám mérője és a próbahelyek

*A tervező (Claude Opus 5.6, `claude-opus-5-6`), 2026-12-22. Fájlt nem írtam. A próbahelyeket a main adatán (`c666ad894`), a kiadott lapokon és a helyi olvasó-adatbázison ellenőriztem.*

**A szerkesztőnek:** a mérő eddig is benne volt a tervben, de ezt a mérőt is egy modell írja, és semmi nem ellenőrizte, hogy jól mér. Mostantól csak akkor kész, ha az itt felsorolt, ma ismert hibákat mind megtalálja, a jó helyekre pedig nem jelez.

**Két pontosítás a javasolt helyekhez**
- **H0056:** a BDB szerint Ézs 3:26, a Károliban ez **3:27** (a szó a TAHOT Károli-számozású kivonatában is ott áll). A mérő mindkét számot várja, különben jónak venne egy rossz versre mutató hivatkozást.
- **A négy hely ma nem egyformán rossz.** A lapgenerátor négy próbahelyet futás közben már javít, ezért ott a „cikk” szám ma is jó, miközben az adat, az olvasó és a kiadott lap hibás. Ezt a különbséget a mérőnek látnia kell.

## 1. Próbahelyek
R = ma rossz, J = ma jó, – = nem értelmezhető.

| # | Hely | Ma rossz | Helyes | Tanú | Angol | Magyar | Cikk, lap nélkül | Kiadott lap | Olvasó |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BDB H0056 | 1Sám 3:26 (nincs ilyen vers) | Ézs 3:26, Károli 3:27 | TAHOT, Macula | R | R | J | R (HAMART 1375. sor) | R |
| 2 | BDB H7843 | Péld 57:1 (nincs ilyen fejezet) | Zsolt 57:1 | TAHOT: „al-tashét” a feliratban, H0516 számon | R | R | J | R (HAMART 1835.) | R |
| 3 | BDB H8034 | 26:35 | 26:25 (1Móz) | TAHOT: a szó csak a 26:25-ben áll | R | R | nem mértem | R, de a lap jelzi (ISTENTISZT 805., 134.) | R |
| 4 | BDB H0423 | 24:11 | 24:41 (1Móz) | TAHOT: a szó csak a 24:41-ben áll | R | R | J | R (HAMART 1464.) | R |
| 5 | Thayer G2671 | Verfiuchung | Verfluchung | német szó, felismerési hiba | R | R | J | R (HAMART 1132.) | R |
| 6 | Thayer G0890 | Phi 1:11, Fil 1:11 | Filem 1:11 | TAGNT: a szó a Filem 1:11-ben áll, a Fil 1:11-ben nem | R | R | – | – | R |
| 7 | Thayer G1214 | Phi 1:24, Fil 1:24 | Filem 1:24 | TAGNT, ugyanígy | R | R | – | – | R |
| 8 | SECE G2671 | עָלָה | אָלָה | Macula: 2 hely a H0423-mal, a H5927-tel egy sem | R | – | nem mértem | nem találtam meg | R |
| 9 | SECE G0092 | חָמַם | חָמָס | Macula 2Sám 22:49; két egyező ítélet | R | – | – | – | R |
| 10 | LSJ G0153 | „This entry is a name…” helykitöltő szöveg | a Perseus szócikke (αἰσχύνω) | Perseus-LSJ | R | – | – | – | **J** |

- **„–” okkal:** a SECE és az LSJ sornál a magyar számot nem értelmeztem, mert az angol–görög–héber adat javul; a 6., 7., 9. és 10. szó nem szava a két kiadandó cikknek.
- **Az olvasó oszlopa** a BDB- és Thayer-soroknál az olvasót tápláló táblák értéke. Az angol BDB-nél az olvasó futás közben is cserél; a megjelenített alakot a mérőnek a megjelenítő függvényből kell vennie. A helyi adatbázis 12-13-i.
- **A 10. sor** azért kell, mert ott az adat rossz, az olvasó jó: a mérő ne vegye egynek a kettőt.

**Jó helyek, amelyekre nem jelezhet:** H8034 1Móz 13:4 és 21:33 (a 3. hely mellett állnak); H0056 Ézs 33:9 és 24:4; H0423 1Móz 24:41.

## 2. Hogy a mérő ne magát igazolja
1. A lista a `naplok/F241_EGYADAT_probahelyek.tsv` fájlba kerül, a kapitány írja. A KI22.2 `irhato` mezőjében nincs benne, a mérő szerzője nem módosíthatja.
2. A teszt a `c666ad894` rögzített állapotán fut, ezért később is érvényes: ott minden „R” helyen hibát kell jeleznie, a jó helyeken nem.
3. **Vakpróba:** a kész mérőt a kapitány öt további hellyel próbálja ki a 455 igazolt igehelyből, amelyeket a szerző nem ismer. Ha egyet elvét, a task nem kész.

## 3. Módosuló tasksorok

| Task | Mező | Új érték |
|---|---|---|
| KI22.2 | termek | „Láncanként négy szám és a minőségőr eredménye; hiányzó vagy eltérő számnál bukik. A rögzített próbahelyeken az ismert hibát mind jelzi, a jó helyeket nem; az öt vak hely is egyezik.” |
| KI22.2 | ellenorzo | `python eszkozok/azonossag/teszt_azonossag.py --probahelyek naplok/F241_EGYADAT_probahelyek.tsv` |
| KI23.2, .3, .4, .5, .7, .9, .11, KI24.2 | termek, vége | „; a cikk száma a megjelenítő függvényekből, lap nélkül.” |
| KI24.3 | termek, vége | „; a próbahelyek és a naplózott helyek a kész gépi lapon ugyanazt adják, mint lap nélkül.” |
| KI26.3 | termek, vége | „; ugyanez a visszaigazolás a végső mérésen, az olvasó friss adatbázisán is.” |
| KI18.1 | termek, vége | „; ugyanez az egyetlen végleges lapon.” |
| KU15.1 | ellenorzo | `python eszkozok/azonossag/teszt_azonossag.py --negy-szam versszam --elobb eszkozok/versmegf_javitas.py` |
| KU16.1 | termek, vége | „; négy szám: a két szótári szám nem értelmezhető, mert a Károli-szótári alak nem szótárszöveg.” |
| KU16.1 | ellenorzo | `python eszkozok/azonossag/teszt_azonossag.py --negy-szam karoli_alak --elobb eszkozok/teszt_folt_szamlalo.py` |
| KU18.1 | termek, vége | „; a homonim-alsorokra négy szám.” |
| KU18.1 | ellenorzo | `python eszkozok/azonossag/teszt_azonossag.py --negy-szam homonim --elobb eszkozok/teszt_hibaok_szamlalo.py` |

- **KU18.1: igen, kell,** de csak a `sece_homonim_alsor.tsv` miatt, mert az adat. A mondatsablon nem adat; azt a lap mérője és a próza-egyeztetés fedi.
- **`--elobb`:** előbb a régi ellenőrzőt futtatja, és annak hibájánál is bukik. Azért kell, mert egy task csak egy ellenőrző parancsot kaphat. A KI22.2 része.
- **A beszámolóban** a cikk száma mindig így álljon: „lap nélkül mérve”, a KI24.3 után „kész lapon visszaigazolva”.

`irhato`, `fugg` és `tartalom` nem változik, ezért a körmentesség ellenőrzése érvényben marad.

**Nem ellenőriztem:** a „lap nélkül” oszlop J értékeit futással; a javítótábla sorából következtettem rájuk. A KI22.2 első futása igazolja.

### Critical Files for Implementation
- C:\Users\bases\Desktop\Bible-Study\naplok\F241_EGYADAT_TERV_2026-12-22.md
- C:\Users\bases\Desktop\Bible-Study\adat\bdb_szakaszok.tsv
- C:\Users\bases\Desktop\Bible-Study\adat\forditasok.tsv
- C:\Users\bases\Desktop\Bible-Study\adat\szotar_hu_javitas.tsv
- C:\Users\bases\Desktop\Bible-Study\eszkozok\olvaso_szerver\blokkok.py

# 0/b. rész

# Változáslista 3.3: kevesebb mérőtask, a mért futás a KI22.3-on

*A tervező (Claude Opus 5.6, `claude-opus-5-6`), 2026-12-22. Az elfogadott tervhez (`egyseges_terv_taskok.tsv`, 43 sor). Fájlt nem írtam.*

**Eredmény:** 43 tervsorból 37 marad. A KI22.15 kikerül, és még öt task megszűnik vagy beolvad, mert külön nem változtatna későbbi döntésen. Az elfogadott elvek nem változnak.

**Körmentesség,** a KU14.2 `fugg` mezője KU14.1,KI22.3: 48 nyitott task (a KI16-, KI18- és KU12-sorokkal), 32 hullám, 0 indíthatatlan, 0 közös írás sorrend nélkül, 0 tartalmi sértés. Ellenpróba: ha a mért futás a KU14.1 feltétele maradna, 33 task nem indulhatna.

## 1. A szókötések: egyszerű szabály, minta nélkül
**Szerkesztett tanú nincs hozzá.** A Macula 39 fájljában összesen 1 kötőjel áll, a TAHOT 1874 jeléből egy kötött szópár sem olvasható ki.

**Van viszont jobb bizonyíték: a saját nyers szövegünk.** A forrás a kötőjel helyén a két szót egybeírja, és a határ melletti betűre rafe-jelet tesz (F105, `bdb_rovidites.py:221`). A kötőjel visszaírása ezért jelátírás: betű és szórend nem változik.

| A csak Sefariával igazolt kötés | A nyersben ott a határjel | Nincs ott |
|---|---|---|
| a szópár nincs a Bibliában (3564) | **3296: marad** | 268: nyers alak, nyitott |
| a Bibliában csak fordítva áll (70) | **65: marad** | 5: nyers alak, nyitott |

- **Szabály:** a kötés marad, ha a nyers határjele és a Sefaria kötése egybeesik; különben a nyers alak áll vissza.
- **Ára:** 273 nyitott hely (124 angol, 149 magyar), a már nyitott 87 és 107 mellett.
- **Ha mind a 3564 visszaállna,** a szöveg rosszabb lenne a mainál: 3296 helyen egybeírt szó állna, amelyet a mai lapgenerátor futás közben már kötőjellel ír.
- A 3.2-ben írt „a 70 fordított kötés visszaáll” ezzel módosul.

## 2. A mérőtaskok átnézése
Mérce: változtat-e későbbi döntésen vagy beíráson.

| Task | Döntés | Miért |
|---|---|---|
| KI22.15 | **kikerül** | A 455 igehelyet és a 202 szórendet a Biblia igazolja, a kötéseket az 1. pont szabálya dönti el. A 202 vak ellenőrzése a KI22.14-é. |
| KI22.4 | **beolvad: KI22.1** | Ugyanannak a mérőnek négy további szabálya, egy futás. |
| KI22.5 | **kikerül** | Kilenc lapot generálna, de a kiadás előtt csak kettőről döntünk. A négy további lap a KU20.1-ben kerül sorra. |
| KI22.10 | **beolvad: KI22.9** | Hash-lista és másolás, önálló döntés nélkül. |
| KI23.8 | **beolvad: KI23.5** | 202 szórend külön láncot nem ér meg. |
| KI26.2 | **beolvad: KI26.3** | Két egymás utáni zárómérés. |
| KI22.3 | **szűkül: csak SECE** | Az igehely-részt a kéttanús szabály gépileg eldönti (l. lent). |
| KI22.7 | **szűkül** | Csak a két kiadandó cikket érintő tételek; a többi a saját KU-taskjában kerül sorra. |
| KI22.9 | **szűkül** | Csak igehely és szórend; a zárójelre és a kieső szóra úgyis 0 beírás megy. |
| KI22.1, .2, .6, .8, .11–.14 | marad | Kapu, láncvégi próba vagy beírandó lista készül belőlük. |

**A KI22.3-ból kikerülő igehelyek:** ahol a két tanú ellentmond, a mai adat marad, nyitottként. A 49 gyanús magyar javításnál a nyers hely áll vissza, név szerint. Ára: ezeken a helyeken olyan hivatkozás marad, amelyet a Biblia nem igazol.

## 3. A mért futás: KI22.3
- **Tartalom:** a 171-es SECE-lista be nem vitt 48 szava (54 sor) és legfeljebb négy további szó második olvasata. A G0683, G0948 és G1459 már vitatott, náluk ez a harmadik.
- **Haszna:** ez dönti el, mit írhat be a KI23.11.
- **Korai lehet:** forrása a lezárt ítélettábla, a bíró a Macula. A 48 szó egyike sem szerepel a 107 SECE-javításban vagy a 35 LXX-javításban, ezért a láncok nem avítják el.
- **Helye:** a 3. hullám, közvetlenül a KU14.1 után.

| Task | `vegrehajtas` | Alap |
|---|---|---|
| KI22.3 | `javaslat:workflow-olvaso lepes=2 alagens=3 perc=90 keret=10M` | 2 Sonnet-ellenőr és 1 Opus. Mért átlag: 3,48M token (n=6) és 2,78M (n=22), együtt 9,7M, kb. 4,3 USD listaáron. Sorok: ugyanezen a listán négy ellenőr 171-et ítélt meg. |
| KI24.1 | `javaslat:workflow-olvaso lepes=2 alagens=3 perc=90 keret=10M` | A két cikken L11, L12, BDB-VERSHIV együtt 49 sor. Javaslatírásra nincs mért alap, az ítéleté áll itt. |
| KU17.1 | `javaslat:workflow-olvaso lepes=2 alagens=5 perc=120 keret=17M` | Csak az első, mintás kör; a teljes halmaz nem fér a plafonba. A további körök a KI22.3 mért soraránya után, külön jóváhagyással. |

Minden más task: `gazda`. **Idő:** a mért átlag 24 és 17 perc, de egy ellenőr 108 percig futott; ilyen kiugrásnál a 90 perces korlát leállítja a futást.

## 4. Teljes új sorok
```
241	KI22.1	Közös adatmérő: minden szótári sort egyszer olvas, minden szabályt alkalmaz; a Thayer jelei szerkesztett adatokkal, mind a 17 220 szakaszon.	Egységes jelölttábla; a mai számok reprodukálva; a Thayer mérhetetlen hibafajtája néven nevezve.	nyitott		gazda	sonnet/high	Meglévő számlálók egységesítése.	python eszkozok/adatmero/teszt_adatmero.py	eszkozok/adatmero/,naplok/ADATMERO_meres/,naplok/THAYER_BELSO_meres/		201k:KU11	-	gazda	-
241	KI22.3	A SECE be nem vitt ítéleteinek második olvasata visszakövetéssel (adat → tanú); bizonyíték a Macula görög–héber párja a megadott helyen.	Soronként ítélet; csak kétszer igazolt sor mehet a KI23.11-be.	nyitott		mérő	sonnet/high	Soronkénti ítélet, Opus-ellenőrrel; a KU14.2 mért futása.	python eszkozok/adatmero/teszt_adatmero.py --itelet naplok/JELOLT_ITELET	naplok/JELOLT_ITELET/	KI22.1,KU14.1	201k:KU11	-	javaslat:workflow-olvaso lepes=2 alagens=3 perc=90 keret=10M	naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv
241	KI22.7	A régi adat- és laptételek közül a két kiadandó cikket érintők mai állapota a javított adaton.	Tételenként kész vagy nyitott; adat-, generátor- vagy prózatétel.	nyitott		mérő	sonnet/high	Kis, önálló ellenőrzések.	python eszkozok/adatmero/teszt_adatmero.py --tetelek naplok/REGI_TETELEK_meres	naplok/REGI_TETELEK_meres/	KI22.1,KI23.11	201k:KU11	-	gazda	adat/bdb_szakaszok.tsv,adat/thayer_szakaszok.tsv,konkordancia/SECE_G_teljes.tsv
241	KI22.9	Kéttanús lista: BDB-igehely és szórend a Sefaria és a héber Biblia szerint; az archívum hash-listája és másolata; az ellenőr utasításában az adat → tanú szint.	Beírható csak a két tanúval igazolt sor; a két másolat hash-e egyezik.	nyitott		mérő	sonnet/high	Kész módszer egy eszközben.	python eszkozok/tanu/teszt_tanu.py	eszkozok/tanu/,naplok/TANU_meres/,naplok/TANU_ARCHIVUM/,.claude/agents/szamlalo-ellenor.md	KU12.7	201k:KU11	-	gazda	-
241	KI23.5	BDB-igehelyek és szórend, csak két tanúval: a 652-ből 455, a kész ítéletek igazolt sorai, legfeljebb 202 szórend; a 49 gyanús magyar javítás vissza; H7725, H5462, H4480.	Igazolt, de be nem vitt sor 0; négy szám; a szórend vak mintáján 0 hiba.	nyitott		gazda	opus/high	Kész ítéletek beírása, egy író.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam bdb_igehely	adat/bdb_szakaszok.tsv,adat/bdb_szakasz_hu.tsv,adat/bdb_vers_jelentes.tsv,adat/bdb_forras_jelolt.tsv,adat/forditasok.tsv,adat/hibaokok.tsv,adat/hibaok_kivetel.tsv,naplok/BEOLVASZTAS/bdb_igehely/	KI22.9,KI22.11,KI23.4	201k:KU11	-	gazda	naplok/TANU_meres/,naplok/ELSZAMOLAS_meres/
241	KI26.3	Zárómérés: adatbázis-építés, teljes egyezésmérés, jelentés, végső lapmérés, az L11-lista újragenerálása.	A --ki18-kapu 0; naplok/F241_EGYADAT_jelentes.md első sora az eltérések száma.	nyitott		mérő	sonnet/high	Gépi futás és jelentés.	python eszkozok/teszt_lap_hibaszam.py	eszkozok/lap_hibaszam.py,eszkozok/teszt_lap_hibaszam.py,adat/lap_hibaszam_kivetelek.tsv,adat/lap_hibaszam.tsv,naplok/KI16_meres/lapmeres/,naplok/KI16_meres/adat/,naplok/F241_EGYADAT_jelentes.md	KI26.4,KI22.11	201k:KU11	vps-lapgen	gazda	-
```
A KI22.3-nál a KI22.1 is függés, mert az ellenőrző parancsa ott készül. Kört nem zárhat: a KI22.1-nek nincs függése, és egy hullámmal a KU14.1 előtt kész.

## 5. További mezők

| Task | Mező | Új érték |
|---|---|---|
| KI22.6 | fugg | `KI22.1,KI22.8,KI22.13` |
| KI22.14 | termek, vége | „; a beírt szórend vak mintája a Biblia ellen, 0 hiba.” |
| KI23.9 | fugg | `KI22.9,KI23.2,KU14.1` |
| KI23.9 | tartalom | `-` |
| KI23.9 | termek, a kötésekről | „a nyers határjelével igazolt kötés marad; a többi nyers alakon, név szerint nyitott” |
| KI23.10 | fugg | `KI22.1,KI23.9` |
| KI23.11 | fugg | `KI22.3,KI23.7` |
| KI24.1 | fugg | `KI22.1,KI23.11` |
| KI24.1, KU17.1 | vegrehajtas | l. 3. pont |
| KU20.1 | termek, vége | „; a négy lap generálhatósága lemérve.” |

A `naplok/TANU_MINTA/` hivatkozásai megszűnnek; a `naplok/THAYER_BELSO_meres/` marad, a KI22.1 írja. A KI22 lépés kész-mércéjében a felsorolás: KI22.1–.3, .6–.9, .11–.14.

**Az elfogadott Workflow-döntéshez:** a szerkesztő kb. 17 dolláros próbát fogadott el a hibajelöltekre. Ez ugyanaz a task, szűkebb tartalommal, kb. 4,3 dollárért.

**Nem ellenőriztem:** hány sort bír meg egy ellenőr 90 perc alatt; ezt méri a KU14.2.

### Critical Files for Implementation
- C:\Users\bases\Desktop\Bible-Study\eszkozok\bdb_rovidites.py
- C:\Users\bases\Desktop\Bible-Study\naplok\F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv
- C:\Users\bases\Desktop\Bible-Study\adat\terv_taskok.tsv
- C:\Users\bases\Desktop\Bible-Study\.claude\agents\szamlalo-ellenor.md
- C:\Users\bases\Desktop\Bible-Study\naplok\KU12_meres\task_kontextus.tsv

# 0/a. rész

# Változáslista 3.2: a szkennelt tanú nem ír adatba

*A tervező (Claude Opus 5.6, `claude-opus-5-6`), 2026-12-22. A 3. változattal és a 3.1 listával együtt érvényes; ahol eltér, ez az irányadó. Fájlt nem írtam, semmit nem töltöttem le.*

**A szerkesztőnek igaza van, és a mérés is ezt mutatja.** Ha a BDB-t a Sefaria szövege szerint javítanánk, a hivatkozásoknál minden negyedik eldönthető eltérésben rontanánk. Ezért:
- a szkennelt Thayer kikerül a tervből, letöltés nincs;
- a Sefaria egyedül nem írhat adatot, csak a héber Bibliával együtt;
- minden lánc után mérjük, hogy a minőség nem romlott.

**Körmentesség a mentett tasksorokon:** 53 nyitott task, 35 hullám, 0 indíthatatlan, 0 közös írás sorrend nélkül, 0 tartalmi sértés. Letöltéstől egy task sem függ.

## 1. Amit rosszul írtam

| Állítás | Valójában |
|---|---|
| „2625 döntésből 2 rossz” | **Csak azt méri, hogy a módszer a jó helyet találja-e meg a szövegben,** és csak olyan hivatkozáson, amelyet a Sefaria már eleve egyezően idéz. Számjegyre, héber betűre, szórendre nem érvényes. |
| „nyomtatott BDB” | A Sefaria digitális szövege. Hogy nyers gépi felismerés vagy átnézett kiadás, nem ellenőrzött; a repó egyik szkriptje OCR-hibahatárúnak írja (`bdb_sefaria_csere.py`). Szkennelt eredetűként kezelem. |
| 3090 szórend, 370 zárójel szkripttel beírható | Visszavonva, l. 2. pont. |
| A nyomtatott Thayer az 1. tanú | Átnézett digitális kiadásról akkor sem tudtam; az archive.org-azonosítót a #1355 forrássorából vettem. |

## 2. Mire jó a Sefaria? Bíró: a héber Biblia

| Mire | Mért eredmény | Következmény |
|---|---|---|
| Igehely, ahol eltér a miénktől | a Sefaria jó 947, **a miénk jó 340**, egyik sem 262, mindkettő 68 | csak a Bibliával együtt ír. A 340-ből 151 számozási különbség is lehet. |
| Héber betű | bibliai alak: Sefaria 87,0%, a mi gondozott szövegünk 86,4%, a nyers 82,5% | nem jobb a miénknél: betűt nem javít |
| Szórend, ahol más rendet ír | a Biblia 202-nél igazolja, **34-nél a mai rendet igazolja**, 3206-nál nem dönt | legfeljebb a 202 írható be, a minta után |
| Zárójel, kieső arab vagy etióp szó | nincs független bíró | 0 beírás, nyitott marad |

A szórend sora a mai BDB-ágon, írásjelhatár nélkül mért; ezért 3442 az összeg.

**Kihatás a már kész munkára**
- **A 652 angol igehelyből 455-öt két tanú igazol.** 49-nél a Sefaria a régi helyet idézi, és az új helyen a szó sem áll: ott a már bevitt magyar javítás is gyanús, visszaellenőrizendő. A maradék 148 vegyes, tételesen a KI23.5-be megy.
- **A BDB-ág 7976 szókötésének csak a Sefaria a tanúja.** Ebből 4342 szópár a Bibliában is így áll egymás mellett, 70 csak fordítva, 3564 nem található. A 70 visszaáll a nyers alakra; a 3564 a mintára vár, küszöb alatt szintén visszaáll. A mi bibliai táblánk alig jelöl kötőjelet, ezért a szópár rendjét igazolja, a kötést magát nem.

## 3. A tanúk fajtái és szabálya

| Fajta | Nálunk | Mire használható |
|---|---|---|
| Oldalkép | nincs | egy-egy helyre, emberi nézéssel, külön szerkesztői engedéllyel; a terv nem épül rá |
| Gépi vagy tisztázatlan szöveg | Sefaria-BDB; a saját BDB és Thayer szövegünk is (a „Verfiuchung” tipikus felismerési hiba) | csak jelez |
| Szerkesztett adat | TAHOT, TAGNT, Macula, Perseus-LSJ, MEK-Károli | bíró |

- **Beírás csak két független tanúval.** Az egyik mindig szerkesztett adat.
- **Ellentmondásnál a mai adat marad,** nyitott tételként.

**Jobb Thayer-kiadás:** nem tudok ilyenről. A repóban két példány van, de ugyanaz a szöveg: 5426 szócikkből 5419 egyezik, tehát egymást nem igazolják. Forrásuk Eliran Wong modulja, Tim Morton (Bible Analyzer) formázásával. A gépen fájlnév szerint kerestem, más nincs. A két kereskedelmi kiadást nem ellenőriztem, a terv nem használja. Az Abbott-Smith-alapú TBESG megvan a repóban, de más szótár.

## 4. A Thayer teljes mérése szkennelt szöveg nélkül
A `THAYER-OCR` számlálója minden szakaszra (17 220) ezeket a jeleket méri:

| Jel | Ma | Bíró |
|---|---|---|
| Újszövetségi hivatkozás, a szó nincs a versben | 3425 | TAGNT |
| Nem újszövetségi vagy nem létező hivatkozás | 5751, szétválogatandó | Károli, LXX, TAHOT |
| Ismeretlen görög alak | 6345 szó, 3734 szakasz; klasszikus szerzők szavai is | TAGNT, LXX, LSJ, Macula |
| Kieső elem jele | 580 hely, 456 szakasz | belső jel |
| Páratlan zárójel; Filemon Filippiként | 486 szó; 134 hely | belső jel; TAGNT |
| Héber alak | 125 megítélve, 1 nyitott | Macula, TAHOT |

A jelek száma jelölt, nem hibaszám; a visszakövetés dönt.

- **A kapu nem enyhül:** a számláló a teljes adaton fut.
- **Ami mérhetetlen marad:** az értelmes angol szó rossz helyen, bármilyen jel nélkül. Ezt az ok leírása néven nevezi. Hogy a kapuhoz ez így elég-e, a kapitány dönti el.

**A két lapon álló hely (G2671) szkennelt szöveg nélkül is javítható:** a hiányzónak látszó szavak a mai szövegben megvannak, csak egy sorral elcsúsztak.
- Ma: „opposed to εὐλογία *to being cursed* … ἐγγύς, near by God, i. e. to being given up”.
- Helyreállítva: „opposed to εὐλογία … near *to being cursed* by God, i. e. to being given up”. Szó nem kerül hozzá.
- A Zsid 6:8 görög szövege és a mondat folytatása igazolja. A „Verfiuchung” → „Verfluchung” nyelvi elírás.
- A #1355 két sorának indoka erre cserélendő, az archive.org-hivatkozás kikerül.

## 5. A minőség nem romolhat: új kész-feltétel minden láncra

| Ellenőrzés | Mérce |
|---|---|
| A Biblia által ma igazolt hivatkozások | BDB 138 355, Thayer 55 503: egy sem veszhet el naplózott ok nélkül |
| Naplón kívüli szöveg | bájtra azonos |
| Ismert alakok aránya | héber 86,4%, görög 92,45%: nem csökkenhet |
| Vak minta 150 megváltoztatott sorból, más ítéli, mint aki írta | új hiba 0 |

Ha bármelyik sérül, a láncot visszavonjuk. Ez a négy szám mellé kerül, ugyanabban a parancsban.

**A tanú küszöbe, előre rögzítve (KI22.15):** osztályonként 150 véletlen sor, bíró a héber Biblia. Beírás csak 0 hibánál; ez kb. 2%-os felső hibakorlátot jelent. Egy hibánál az osztályból 0 sor kerül be.

## 6. Taskok

**Új és újraírt sorok (a KI22.4 a régi helyébe lép)**
```
241	KI22.4	A teljes Thayer mérése a meglévő, szerkesztett adatokkal: hivatkozás, görög és héber alak, kieső elem, zárójel.	Jelölttábla mind a 17 220 szakaszra, bíróval; a mérhetetlen hibafajta néven nevezve.	nyitott		mérő	sonnet/high	Gépi összevetés, visszakövetéssel.	python eszkozok/adatmero/teszt_adatmero.py --ok THAYER-OCR	naplok/THAYER_BELSO_meres/	KI22.1	201k:KU11	-	gazda	-
241	KI22.14	Minőségőr: a láncok előtti ismert jó állapot rögzítése és az utána-ellenőrzés.	Láncanként: igazolt hely nem veszett el, naplón kívül bájtazonos, arány nem csökkent, vak minta 0 hiba.	nyitott		mérő	sonnet/high	Gépi összevetés rögzített mintával.	python eszkozok/minoseg/teszt_minoseg.py	eszkozok/minoseg/,naplok/MINOSEG_meres/		201k:KU11	-	gazda	-
241	KI22.15	A Sefaria pontosságának mintája a héber Biblia ellen: szórend, szókötés, igehely.	Osztályonként 150 sor ítélete; küszöb alatt az osztály nem írhat adatot.	nyitott		mérő	opus/high	Forráskritikai ítélet, visszakövetéssel.	python eszkozok/adatmero/teszt_adatmero.py --itelet naplok/TANU_MINTA	naplok/TANU_MINTA/	KI22.9	201k:KU11	-	gazda	naplok/TANU_meres/
```

**Módosuló mezők**

| Task | Mező | Új érték |
|---|---|---|
| KI22.2 | termek, vége | „; a négy szám mellett a minőségőr eredménye.” |
| KI22.3 | leiras | a „tanú döntéseinek pontossága” rész a KI22.15-be kerül; marad a 119 ellentmondó igehely, a 49 gyanús magyar javítás és a SECE 48 szavának második keze |
| KI22.9 | termek | „Soronként mindkét tanú: Sefaria és Biblia; egytanús sor nem javaslat.” |
| KI22.10 | leiras | „A meglévő tanúarchívum megőrzése: hash-lista, másolat a második gépre.” Letöltés nincs; az 1948 szó a KI22.15 eredményéig áll. |
| KI23.1 | termek, vége | „; egytanús vagy ellentmondó cserét elutasít.” |
| KI23.2 | fugg, hozzá | `KI22.14` |
| KI23.5 | leiras, vége | „; csak két tanúval igazolt sor (a 652-ből 455); a 49 gyanús magyar javítás visszaellenőrizve.” |
| KI23.8 | leiras | „Két tanúval igazolt BDB-hibák a teljes adaton: legfeljebb 202 szórend és a KI23.5 után maradt igehelyek.” A 3090, a 370 és a 71 kikerül. |
| KI23.8 | tartalom, hozzá | `naplok/TANU_MINTA/` |
| KI23.9 | fugg, hozzá | `KI22.15` |
| KI23.9 | tartalom | `naplok/TANU_MINTA/` |
| KI23.9 | termek, vége | „; a 70 fordított kötés nyers alakon, a 3564 igazolatlan a minta szerint.” |
| KI23.10 | fugg és tartalom, hozzá | `KI22.4`; `naplok/THAYER_BELSO_meres/` |
| KI24.1 | tartalom | `naplok/THAYER_TANU/` helyett `naplok/THAYER_BELSO_meres/` |
| KI24.2 | leiras, vége | „; a G2671 a saját szövegéből helyreállítva.” |
| KU17.1 | leiras, vége | „; a Biblia által el nem döntött szórend és a visszaállított kötések.” |
| KU17.2 | leiras | a BDB-rész 149 helyett 519 |
| KU17.3 | termek | „Két tanúval pótolva, vagy a hiány láthatóan jelölve.” |

A KI22.6 továbbra is a KI22.4-re vár, de az már csak a KI22.1-től függ.

**Döntések:** az elfogadott hatból az 1. (letöltés) tárgytalan; a többi áll, újat nem kérek.

**A 3.1 lista könyvfeloldási táblájához:** a H5462-t és a H7725-öt két tanú igazolja, beírható. A H8319-nél a Sefaria idéz 3Móz 2:15-öt, a nyomtatottat nem láttuk: a szerző tévedése ezért nem bizonyított, ott a mai, a Biblia által igazolt JSir 2:15 marad.

## 7. Amit ez a javításból elvesz
A kiadás előtt kevesebb BDB-hiba javul, mint a 3. változatban ígértem: a szórend-maradék nagy része, a zárójelek és a kieső szavak nyitottak maradnak, láthatóan. Cserébe egyik lánc sem írhat be olyat, amit szerkesztett adat nem igazol.

**Nem ellenőriztem:** a Sefaria-szöveg keletkezését; a 340 esetből hány a valódi hiba és hány a számozási különbség; a 3564 kötést egyenként.

### Critical Files for Implementation
- C:\Users\bases\Desktop\Bible-Study\eszkozok\olvaso_szerver\bdb_sefaria_tanu.py
- C:\Users\bases\Desktop\Bible-Study\konkordancia\TAHOT_kivonat.tsv
- C:\Users\bases\Desktop\Bible-Study\adat\thayer_szakaszok.tsv
- C:\Users\bases\Desktop\Bible-Study\adat\bdb_szakaszok.tsv
- C:\Users\bases\Desktop\Bible-Study\adat\hibaokok.tsv

# I. rész

# Változáslista az egységes terv 3. változatához (3.1)

*A tervező (Claude Opus 5.6, `claude-opus-5-6`), 2026-12-22. A 3. változattal együtt ez a teljes terv; ami itt nincs, változatlan. Fájlt nem írtam. A sessionöm korábban tömörült.*

**A változások négy dolgot érintenek:** a visszakövetés lett a közös ítélő módszer, a BDB új alapra került, a nyitott könyvfeloldási tételek taskot kaptak, és két állításomat javítom.

**Ellenőrzés a mentett fájlod sorain, ezekkel a változásokkal:** 51 nyitott task, 35 hullám, 0 indíthatatlan, 0 közös írás sorrend nélkül, 0 tartalmi sértés.

## 1. A 3. változat hibái, amelyeket javítok

| Hol | Azt írtam | Valójában |
|---|---|---|
| 7. pont 6., 13. megfelelési sor, KI23.6 | a smoke három vakfoltja nyitva van | **Mindhárom javítva 2026-12-12 óta** (`72f449a27`, a mainen). A 200-as vágás megmaradt (`szoveg.py:682`, `:693`), de igehelyre és igehelylistára nem vonatkozik. A pontosvesszős listát a mérő bontja. A könyvnév-ellenőrzőt a commit leírása szerint javították, ezt külön nem mértem. |
| A te döntéseid, 3. és 7. | KU12/KU14 előrehozása; #998 | Nem szerkesztői kérdés. A KU12.6, KU12.7 és KU14.1 előre jön, a #998 a kapitányé. **Hat döntés marad: 1, 2, 4, 5, 6, 8.** |

## 2. A visszakövetés mint közös ítélő módszer
Új mérce nem készül. Két szint, egy TSV-alak: `lap sor csoport itelet reteg bizonyitek`.

| Szint | Menet | Forrás |
|---|---|---|
| lap → adat | a lap sora → sablon → kimeneti ág → bemeneti mező; számnál újraszámlálás | `.claude/agents/szamlalo-ellenor.md` (már ezt írja le), a két smoke-napló |
| adat → tanú | a szócikk helye → az idézett alak → a tanú helye | `naplok/F241_D20_konyvfeloldas_visszakovetes_2026-12-13.md` |

- **Bizonyíték:** az idézett alak, a láncszomszéd (a horgonymódszer is ez) és az egyetlen token a könyvben. **A puszta Strong-egyezés nem az.**
- Ezért a 376 hivatkozásnál a horgony a bizonyíték. Az, hogy a szó az új helyen áll, csak ellenpróba.
- Az ügynök utasítása ma csak az első szintet írja le; a másodikat a KI22.9 teszi hozzá.

## 3. A BDB új alapja: `cd1ebe1f3`

| Mérés | Régi | Új |
|---|---|---|
| Szórend-jelölt | 19 269 | **19 211** |
| – a tanú más rendet ír | 3115 | **3090** |
| – a mai rend jó | 46 | **92** |
| – kettős; nincs benne; nem mérhető; nincs meg | 46; 7939; 7032; 1091 | 46; 7911; 6976; 1096 |
| „Valódi sorrend” sor | 222 | 221 (a 71 ellentmondót nem mértem újra) |
| Elveszett és kapott hivatkozás | 545 és 434 | **változatlan**; a H7451 négy szakasza ma is 0-ra esik |
| Nyitott kötés | – | 87 angol, 107 magyar; 144-nek van szócikke a gépi tanúban, 50-nek nincs |

A 412 kötés jó; a szósor rendje a KI23.8-ba tartozik, ahol a tanú dönt, egyébként a KU17.1-be.

## 4. A könyvfeloldás 8 nyitott tétele és a két láncmaradék

| Tétel | A BDB-ágon | A nyomtatott (Sefaria) | Sorsa |
|---|---|---|---|
| H3063 Jóel 4:30 | angol és magyar 4:20 | 4:20 | kész |
| H5186 2Sám 9:15 | 19:15 | 19:15 | kész |
| H5930 2Móz 29:28 | 29:18 mindkettőben | 29:18 | kész |
| H1369 „10:17” | Préd 10:17 | Préd 10:17 | kész |
| H5591 „, 12” | Jón 1:12 | Jón 1:12 | kész |
| H7725 3Móz 5:33 | angol 5:23; **a magyarban egy 5:33 maradt** | 5:23 | KI23.5 |
| H5462 Préd 12:14 | **mindkettőben hibás** | 12:4 | KI23.5 |
| H4480 1Sám 24:28 | **a feloldás már 14:28, a magyar szöveg 24:28** | nem találom | KI23.5: tanú nélkül a nyers alak áll vissza, nyitott |
| H7760 Jób 40:40 | az angolban 40:40; magyar „Jób 40:40” alakot nem találtam | csak „Job 40” | KI24.1 vagy KU17.1 |
| H8319 3Móz 2:15 | JSir 2:15 mindkettőben | **a nyomtatottban is 3Móz 2:15 a hivatkozás** | a szerző tévedése: a 6. döntés szerint, KI23.5 |

A „kész” az ágra igaz; a mainen a BDB beolvadásával lesz az.

## 5. A 4.2 „egyiket sem idézi” ellentmondás
**Nem áll fenn, task nem kell.** A `kartya.py` választója ma a `pont_nelkul` listát is nézi (F241-K38, DT1147), és külön lapkapu figyeli (`IDEZI_ELLENTMONDAS`). A kódból olvastam ki, friss lapon nem próbáltam.

## 6. A „zajos” jelzések helye
A 118 jelzésből 2 valódi generátorhiba volt, ezért nem hagyhatók el. Külön generálás nem kell hozzájuk:
- **KI24.3:** az első, adat utáni gépi lapon minden jelzés (`ISMETLES`, `ALLITAS_SZAM` is) visszakövetve. A valódi hibák a KI25.1 bemenete.
- **KI26.4:** a második gépi lapon csak az új vagy megváltozott jelzések. Ha itt új valódi hiba van, a javítása egy további gépi generálást kér.

A szerkesztő továbbra is egy lapot olvas át, a KI18.1 után.

## 7. Módosuló taskmezők

| Task | Mező | Új érték |
|---|---|---|
| KI22.3 | leiras | „Mintás ítélet visszakövetéssel (adat → tanú): a tanú döntéseinek pontossága osztályonként, a 119 ellentmondó igehely, a SECE 48 szavának második keze. Bizonyíték az idézett alak, a láncszomszéd, az egyetlen token; a Strong-egyezés nem.” |
| KI22.8 | termek | „A számok változatlanok; adat-PR nem érint mérőfájlt; a teszt adatváltozás után nem bukik a régi L11-lista hash-én.” |
| KI22.9 | leiras, vége | „; az ellenőr ügynök utasításában az adat → tanú szint.” |
| KI22.9 | irhato | `eszkozok/tanu/,naplok/TANU_meres/,.claude/agents/szamlalo-ellenor.md` |
| KI22.9 | fugg | `KU12.7` (közös fájl; volt: üres) |
| KI22.10 | termek, vége | „; a kötésmaradék 50 tanú nélküli sorának szavai is.” |
| KI23.5 | leiras, vége | „; a könyvfeloldás négy maradéka: H7725, H5462, H4480, H8319.” |
| KI23.6 | leiras | „Egy közös megjelenítő modul; várt és tényleges darabszám a nyomfájlban.” |
| KI23.6 | termek | „A két megjelenítés eltérése 0; elveszett illesztés a nyomban látszik.” |
| KI23.8 | leiras | 3115 helyett 3090 szórend |
| KI23.9 | leiras | „A BDB-ág befejezése a `cd1ebe1f3` fejről: a `bdb_szakasz_hu` és a `bdb_vers_jelentes` újragenerálása, a bukó tesztek, a 15 lelet nyitott része, stabil szakaszkulcs, E19, naplók a közös formában; az L11-lista kikerül az ágból.” |
| KI23.9 | termek | „Elveszett illesztés 0; tanú ellen szóló kötés 0; a 87 és 107 nyitott kötés név szerint; négy szám.” |
| KI24.1 | leiras | „Javaslat visszakövetéssel (adat → tanú) a küszöbös cikkek szavaira, ahol a szkript nem döntött; köztük a nyitott kötések és a H7760, ha a cikkek szavára esnek.” |
| KI24.3 | termek, vége | „; minden smoke-jelzés visszakövetve, a zajosak is.” |
| KI24.3 | irhato, hozzá | `naplok/VISSZAKOVETES/adat/` |
| KI25.1 | tartalom, hozzá | `naplok/VISSZAKOVETES/adat/` |
| KI26.3 | leiras, vége | „; az L11-lista újragenerálása.” |
| KI26.3 | irhato, hozzá | `naplok/KI16_meres/adat/` |
| KI26.4 | termek, vége | „; az új vagy megváltozott smoke-jelzések visszakövetve.” |
| KI26.4 | irhato, hozzá | `naplok/VISSZAKOVETES/generator/` |
| KU17.1 | leiras | „A tanúval el nem döntött jelöltek, visszakövetéssel (adat → tanú): 2789 hivatkozás, a szórend maradéka, 87 angol és 107 magyar kötés, 3442 Thayer-hivatkozás.” |

**Az L11-listáról:** mérőfájl, ezért az E56 F6 nem engedi egy PR-ban a lapbemenettel. A BDB-ág ma írja: vissza kell állítani a main állapotára, és az adat után a KI26.3 készíti újra. A `ki16_szamlalo/teszt_adat` négy bukását a KI22.8 oldja meg.

**A D) táblázatba:** KI22.3, KI24.1, KU17.1 kész bemenete a szamlalo-ellenor ügynök és a három D20-napló; KI24.3, KI26.4: `lapgen_gyors_proba.py` és a 118 jelzés korábbi ítéletei (`naplok/F241_D20_okszamlalo_jelentes.md`, 309. sortól).

## 8. A 2. pont alapja és elavulása
A BDB-alap `0f45c235b` helyett `cd1ebe1f3`; a többi fej változatlan (kapu `359bed37c`, mérő `b518436dd`). Az „elavul, ha a kötésjavításon túl más is változik” sor erre a fejre érvényes.

**Nem ellenőriztem:** a BDB-ág tesztjeit (az átadó számait vettem át); az Opus-kör 15 leletéből melyik zárult le a kötésjavítással, ezt a KI23.9 első lépése méri.

### Critical Files for Implementation
- C:\Users\bases\Desktop\Bible-Study\.claude\agents\szamlalo-ellenor.md
- C:\Users\bases\Desktop\Bible-Study\naplok\F241_D20_konyvfeloldas_visszakovetes_2026-12-13.md
- C:\Users\bases\Desktop\Bible-Study\adat\bdb_szakaszok.tsv
- C:\Users\bases\Desktop\Bible-Study\eszkozok\lapgen\bemenet\gerinc.py
- C:\Users\bases\Desktop\Bible-Study\eszkozok\lapgen_gyors_proba.py

# II. rész

# Egységes terv, 3. változat: egy adat, egy szabály, a próza az adat után

*A tervező (Claude Opus 5.6, `claude-opus-5-6`), 2026-12-22. A 2. változat helyébe lép; csak annak C) mellékletére hivatkozom. A sessionöm tömörült. Fájlt, ágat, PR-t nem hoztam létre és nem módosítottam; handoffot sem írtam, mert a szerepem csak olvasó.*

**A bemeneti fájl 13 pontja**

| Pont | Hol | Teljesül? |
|---|---|---|
| 1 célok | 1., 13. | igen |
| 2 kész munka | 5., 6., D) | igen |
| 3 futó munka | 2., 11. | igen |
| 4 mai tanulságok | 6., 8., 13. | igen; a gazdák telítődésére kisebb taskok, de méretükre nincs mért alap |
| 5 forma | A), B) | igen; a teljes E45T-szabályt nem futtattam |
| 6 a réteg kérdése | 3. | igen: az adatba írunk |
| 7–8 sorrend | 8., 10. | igen |
| 9 lap csak a végén | 9. | igen; ezért változott a merge-út |
| 10–11 illesztési hiba | 7. | igen; a külső visszakövetés a te döntésed |
| 12 szombati csomagok | 6. | igen; két csomag átvezetése nem mért |
| 13 smoke-vakfoltok | 7. | a 200 karakteres vágás ma is a kódban van; a másik kettőt a naplóból veszem |

## 1. A szerkesztőnek
Előbb a teljes adat javul, egy közös ágon. Utána jön a generátor és a mondatminta, majd a kézi próza, végül egyetlen lap, amelyet át kell olvasni. Az adatláncok alatt nem készül lap.

A nyomtatott BDB szövege megvan a gépen, ezért sok hibát szkript dönt el. A már kész, de be nem vitt ítéletek a kiadás előtt kerülnek be. Az ár: a kiadásig 24 egymásra épülő task van; a 2. változat 11 új kódtaskot számolt egymás után.

**A te döntéseid**

| # | Kérdés | Ajánlás |
|---|---|---|
| 1 | Letölthető-e a nyomtatott Thayer (1889, archive.org) és a Sefariáról hiányzó 1948 BDB-szó? | Igen. **A Thayer nélkül a kiadás áll:** a kapu minden okra teljes mérést kér. |
| 2 | Mehet-e Workflow-val a mintás ítélet (KI22.3)? | Igen, kb. 17 USD listaáron. |
| 3 | A KU12.6, KU12.7 és KU14.1 jöhet-e a kiadás elé? | Igen, közös fájljuk van a KI23.9-cel. Nemmel is végigfut a terv. |
| 4 | Ha egy szó kiesett, és nincs tanú, látsszon-e a hiány? | Igen, a mintát te hagyod jóvá. |
| 5 | A versszámozás javítása (892 sor) jöhet-e a kiadás után? | Igen: a két cikken 0 ilyen sor van. |
| 6 | A szerző saját, nyomtatott tévedését javítjuk vagy jelöljük? | Jelöljük, a szöveg marad. |
| 7 | A #998 elvethető? | Igen, ütközik a mainnel. |
| 8 | Fizetős külső visszakövetés mintán? | Csak az egyszeri gépi lapon. Ár erre nincs mérve; a BDB-nél 519 tétel 1,20 USD volt. |

## 2. Mire épül, és mi avítja el
Alap: main `9b525aefd` (az origin/main `34f7f5bc7`, átadófájl), BDB `0f45c235b`, #1355 `8efb1a9b5`, #1349 `5f4635b0f`, ütemező `90424a333`. **Két ág elmozdult a rögzítés óta:** a kapu most `359bed37c` (az Opus-kör kódjavítása is), a mérő `b518436dd` (csak napló és mérés).

| Esemény | Elavul |
|---|---|
| A BDB-ágon a kötésjavításon túl más is változik | KI23.9, az 5. pont BDB-számai |
| A `lap_hibaszam.py` F1 vagy F6 szabálya változik | a 9. pont |
| A KU14.1 más fejlécet vezet be | B) két utolsó oszlopa |
| A nyomtatott Thayer olvashatatlan | KI22.4, KI22.6; ekkor te döntesz a kiadásról |
| Bármely adatlánc a próza lezárása után | KI16.8 újra |

## 3. Az út: a javítás az adatba íródik

| Szempont | (a) az adatba | (b) közös tábla és építő lépés |
|---|---|---|
| Átállítandó olvasó | nincs új: mindenki ugyanazt a fájlt olvassa | a magyar szövegnek második példány kell; a `forditasok.tsv`-t 43 fájl olvassa |
| Karbantartás | 0 élő réteg | a BDB-nél 25 147 élő sor |
| Illesztés | egyszer fut | minden építéskor; a Thayer 708 sorából 33 már ma sem illik a nyers fordításra |
| Új nyers forrás | az import külön egyesít | ezért volna jó, de a SECE, LSJ, Thayer nyerse szeptember óta 1 commit |
| Visszavonás | naplósoronként, eszköz kell hozzá | sortörlés és építés |
| BDB | már így készült | újra kellene kezdeni |

**Az (a) az egységes út; a BDB-n irányt nem kell váltani.** A (b) előnyét a KI23.1 adja hozzá: egy naplóforma, soronkénti visszavonás, és próba, hogy import + napló = adat. A két szöveget összeillesztő helyek száma mindkét úton azonos: a BDB-ágon legalább 31 fájl olvassa a nyerset és a gondozott szöveget is.

**Cikkre szabott réteg:** a lapgenben és az olvasóban nincs cikkazonosítóra épülő feltétel. Hat ilyen feltétel van: három az adatbázis önpróbájában, három mérőben vagy jelentésben; szöveget egyik sem javít. Szónként kézi kivétel hét van a kódban (`bdb_vers_jelentes.py:82`, `:122`): KI23.7.

## 4. Rétegek és okok

| Réteg | Mért hatás | Task |
|---|---|---|
| `sece_javitas` | 107 | KI23.2 |
| `bdb_forras_javitas`, `bdb_igehely_javitas`, `bdb_rovidites` hat függvénye, `bdb_hiv_javit` | 25 147; 7; 9594 szakasz; 4073 sor | KI23.9 |
| `lsj_`, `lxx_strong_javitas`; KH-javítás | 1024; 234 token; 23 979 | KI23.3 |
| Károli-versmegfeleltetés javítása | 436-ból 436 már a fő táblában | törlés, KI23.3 |
| `thayer_forras_javitas`, a B78 Thayer-sorai, a normalizáló négy lépése, Filemon | 15; 708; 269, 565, 649, 250; 134 | KI23.4 |
| A B78 öt BDB-sora, jelsorrend, írásjelek, geres, rafe, H3334, kódbeli kézi kivételek | 5; 4801; 7–1219; 7177; 1090; 1; 7 | KI23.7 |
| Siglák, `^`, ketív/keré, „párhuzam” | 6792; 738 és 736; 2977 | marad, egy közös modulban: KI23.6 |
| Szótövező- és kiejtéskivétel, SECE-alsor | 366; 33; 71 | marad: nyelvi szabály vagy tartalom |

| Nyitott ok | Mért | Zárja |
|---|---|---|
| BDB-KONYVFELOLDAS | 0, 1 nyitott | KU17.1 |
| THAYER-FORRAS-OCR | 0, 1 nyitott (G3474) | KI23.4, KU17.1 |
| SECE-HEBER-BETUCSERE | 1 | KI23.11 |
| KAROLI-SZOTARI-ALAK | 1004 | KU16.1 |
| pontcim; BDB-GLOSSZA-ELSO-ALANY; sece_homonim | 90; 31; 1 | KU18.1; a homonim KI23.11 is |
| LAPON-BELUL-ELLENTMOND | 1 | KU20.1 |
| VERSSZAM-ELIRAS-IDEZET | 2 | KI23.7, KI24.2 |
| BDB-HIVATKOZAS-STRONG-NINCS | 7183 jelölt | KI23.5, KI23.8, KU17.1 |
| K-INDOK; USZ-ONOMA | 4; 3 lapsor | KI16.7 |
| PROZA-TENY; THAYER-OCR | 2; 2 lapsor | KI16.8; KI24.2 |
| L11; L12; BDB-VERSHIV | HAMART 23, 5, 1; ISTENTISZT 9, 9, 2 | KI23.8, KI24.2 |
| Új: ILLESZTES-ELVESZETT | l. 7. | KI22.13, KI23.9 |

## 5. Tanúk
**Sorrend szótáranként**

| Szótár | 1. tanú | 2. tanú | Hiányzik |
|---|---|---|---|
| BDB | Sefaria (`D:\pardes_tanu\bdb\api`, 8292 fájl, 176 MB, 6489 szó) | `BDB.lexicon`: a héber sorrendre nem jó, gépiesen fordít; versre a TAHOT | 1948 szó a 8090-ből |
| Thayer | nyomtatott 1889, `greekenglishlexi00grimuoft` | TAGNT; a `Thayer.lexicon` ugyanaz a digitalizálás | az egész; mérete a repóból nem tudható |
| LSJ | Perseus (CC BY-SA 4.0, 283 629 390 bájt, fájlonkénti hash a naplóban) | – | 732 szónak nincs szócikke |
| SECE | a Macula görög–héber párja | TAHOT, BDB, TBESH | – |
| Szövegtáblák | Károli 1908 ↔ MEK 00161; TAHOT, TAGNT ↔ Macula; LXX_OS ↔ Macula | `karoli_variancia.tsv`, SBLGNT-apparátus | – |

**Mit dönt el szkripttel a Sefaria?** A horgonymódszer 3345 ismert jó hivatkozásból 2625-öt tudott eldönteni, ebből 2-t rosszul.

| Halmaz | Eldöntve | Marad |
|---|---|---|
| 7183 hivatkozás | **4018-at a nyomtatott is így idéz, nem elütés**; 376 más helyre mutat, és a szó ott áll | 104 más hely, a szó ott sincs; 2536 nem dönt; 149 nincs a listában |
| 652 angol igehely | 376 igazolja a javításunkat | **119-nél mást mond a horgony**, 157 nem dönt |
| 519 zárójel | 370 szót párosan ír | 51 részben, 42 ott is páratlan, 56 nincs meg |
| 19 269 szórend | 3115 más rend, 46 a mai jó | 46 kettős, 7939 nincs benne, 7032 nem mérhető, 1091 nincs meg |
| 2472 kieső szó | 1270-nél van elég szó a szócikkben; a mai szigorú szkript 0-t illeszt | 146 kevesebb, 459 nincs, 597 nincs meg |

**Két figyelmeztetés**
- A gazda 4445-ös száma a puszta betűvázból jött. Írásjelhatárral 3115; a már javított sorokon ez 10 729 egyezés 9 ellenében.
- A 222 „valódi sorrend” sorból 71-nél a nyomtatott az ellenkezőjét írja: ezek újranyitandók.

**Szabály:** a letöltött archívum marad, a javítás a gondozott adatba megy, a naplósor megnevezi a tanút. „Nyitott” csak az, amit minden elérhető tanú sem dönt el, a megnézettek felsorolásával. A szerző saját tévedése külön osztály (6. döntés).

## 6. Mért, de be nem vitt eredmények
„Nem hasonlítható”: a hivatkozásban nincs könyvnév.

| Csomag | Ítélet | Az adatban | Hiányzik | Task |
|---|---|---|---|---|
| BDB kétkezes | 466 | B78: 328; 138 okkal kimaradt | **angol: 155 ma is hibás**; magyar a BDB-ágon: 33; 153 nem hasonlítható | KI23.5 |
| BDB biztos (KU2) | 106 | magyar 61, angol 63 már jó | 27 magyar, 26 angol; a többi tételes | KI23.5, a horgony a második kéz |
| BDB valószínű | 525 | magyar 241, angol 262 | 101 magyar, 73 angol; a többi tételes | KI23.5, KU17.1 |
| SECE betűcsere, külső | 52 | 48 | G1578, G1765; a G1856, G3624 a DT1220 szerint nyitott | KI23.11 |
| **SECE, a 171-es lista** | **56 valódi, 50 szó** | **2 szó** | **48 szó** | KI23.11, előtte második kéz |
| SECE homonim | 5 | 3 | G1386, G1404 | KI23.11 |
| Károli-szótövező | öt kör | bent (#1280) | 1004 | KU16.1 a maradéklistákról |
| Két kapu, K54, szórend, kapu-gyorsítás, kivétellista | – | bent (#1291, #1292, #1299, #1286; 6 sor) | – | – |
| Dokumentum-ellentmondások | 35 | a jelentés bent; az átvezetés nem mért | ? | KI22.11 |
| Állítás-előmérés, két cikk | – | nem mért | a próza bemenete | KI16.8 |
| ALVIL lánca és visszhangja; ANTROP-lista | döntve (DT1216) | 0 visszhangsor | mind | KU20.1 |
| Thayer-OCR | 125 | 124 nem hiba | G3474 | KU17.1 |
| Pontcím | 883, ebből 289 hiba | nem mért | ? | KI22.11, KU18.1 |

**Válasz a szerkesztőnek („megvoltak, mégsem vittük át?”):** igen. A bevitt BDB-javítás csak a magyar javítótáblába került; az angol szövegbe nem, és az olvasó azt a táblát nem olvassa.

**Thayer, LSJ, SECE külső mérése:** a Thayerről három mintás felmérés van (`naplok/F241_D20_THAYER_*_2026-12-11.md`, 10–10 tétel); a modellt az olvasott részben nem nevezik meg. Az LSJ-ről csak a Perseus-összevetés van. Kerestem még: `naplok/KULSO_*`, `DONTESEK.md`, a D: és az E: meghajtó néhány mappája; más nem volt.

**Kapu:** a KI22.11 minden ítélettáblán végigviszi az ítélet → angol → magyar → cikk → olvasó számot; a KI26.1-től elszámolatlan lezárt mérés HIBA.

## 7. Az illesztési hiba mint külön típus
**Bizonyíték, hogy lap nélkül is látszik:** a lapgen saját illesztőjét mind a 36 621 BDB-szakaszra lefuttattam, 4,5 mp alatt.
- A mainről a BDB-ágra váltva 545 hivatkozás elveszti a szócikkét, 434 kap.
- A H7451 négy szakasza 23, 32, 48 és 44-ről 0-ra esik.
- A mainen is 8822 szakaszkezdetet nem talál, csendben (köztük a 15 karakternél rövidebbek).

| Ismert eset | Gyors próba (három cikk) | Lap nélküli próba |
|---|---|---|
| H7451 | bájtösszevetéssel eltérést jelezne, okot nem | **igen** |
| E19 az ágon | nem | nem; a CI-teszt fogja (12-ből 5 bukik) |
| 23 `jp_illesztes` álriasztás | nem | igen, a kétes sorok számából |
| A B78 nem illeszkedik | csak a cikk szavain, ott hangos hiba | igen (Thayer: 33) |
| Szórend és B78 kötött sorrendje | nem, az olvasót nem látja | igen (1932 szakasz) |

Az első oszlop a kód leírásából következik, a gyors próbát nem futtattam.

**Megoldás**
1. Leltár függvényszinten (KI22.13). Ismert helyek: `gerinc.py:341`, `:358`; `lexikon_general.py:3358`; `szotar_javitas.py:44`; `kartya.py:197`, `:405`; `hu_illeszt.py:275`, `:337`, `:557`; `bdb_vers_jelentes.py:363`, `:451`; `lekerdezesek.py:280`, `:975`.
2. Stabil kulcs: a `bdb_vers_jelentes.tsv` sora hordozza a szakasz azonosítóját; a lapgen nem keres a nyersben (KI23.9).
3. Hangos hiba: a B78 mintájára minden illesztő megáll vagy számol.
4. Próba minden szóra, minden lánc után, várt és tényleges darabszámmal.
5. Saját ok: `ILLESZTES-ELVESZETT`.
6. A smoke három vakfoltja (`szoveg.py:693`, pontosvesszős lista, csak az első könyv) és a várt/tényleges sor a nyomfájlban: KI23.6.

## 8. Sorrend: a tartalmi függés is függés
**A tervben:** új oszlop, `tartalom` (miből vesz számot, verset vagy jelentést), a `vegrehajtas` oszloppal egy fejlécváltásban (KU14.1, az ütemező-kapitánnyal egyeztetve). Az E45T meglévő útvonal-összevetése kap egy új párt: ha B írja, amiből A tartalmat vesz, A csak B után állhat. Kivétel: ha A termékét egy későbbi task már felhasználta, mielőtt B ír.

**A prózán, ma:** az E41 a HAMART-on 119 állítást egyeztet gépileg, 251 kézi; az ISTENTISZT-en 39 és 138; eltérés 0. A PROZA-TENY csak két ismert mondatot keres. A próza forrássorai adatfájlt a HAMART-on 21 tételből 8-ban, az ISTENTISZT-en 23-ból 20-ban neveznek meg; ezekből 8, ill. 15 forrása azóta változott.

**Új kapu (KI22.12):** `adat/proza_forras.tsv` = állítás, forrásfájl, kulcs, a sorok hash-e. Ha a hash változik, az állítás „újra egyeztetendő”, és a lap nem adható ki. A meglévő E41 része, új CI-lépés nem kell.

**A szabály helye:** a `MUNKAMENET.md` „A kutatási menet sorrendje” szakasza, egy mondat, régi szöveg rövidítésével (KI26.1).

**#1349:** a „573 → 571” forrása az `adat/jeloltek.tsv`, amelyet a KI16.7 ír, ezért újra egyeztetendő. Az 1Kir 18:24 magyarázata tartalmilag áll, de a BDB-idézet alakja és a forrásútja elavul. A lapmérés sorai eldobandók. **A PR ne olvadjon be; a tartalma a KI16.8 bemenete.** A mérő-PR így nem vár rá.

**#1355:** a három jóváhagyott mondatminta és a K-INDOK megmarad (KI16.7), a 34 kézi sor a KI24.2-be megy.

## 9. Merge-út: közös gyűjtőág
A 2. változat választása megfordul, mert az E56 F1 minden main-re menő lánc-PR-nál új generálást kér.

| | Láncanként a main-re | **Gyűjtőág** |
|---|---|---|
| Lapbemenetet író beolvadás a mainbe | 15 | **2** |
| Gépidő (271 mp generálás, 2145–2573 mp kapu, 168 mp CI) | 10,8–12,6 óra | **1,4–1,7 óra** |
| Hiba felismerése | a lánc végén | a lánc végén, adatszinten |
| Visszavonás | egy merge | egy merge az ágon |

- **Láncanként:** gyors kapu (medián 54 mp), tesztek, tanú elleni utómérés (ellentmondás 0), azonosságpróba, illesztési próba, négy szám, Opus-kör. A gyors kapun az egyetlen várt bukás az E56 F1.
- **Köztes generálás a láncok alatt: 0, a próbaláncnál is.** A 7. pont szerint a négy adatszintű esetet a lap nélküli próba fogja.
- **Gépi generálás összesen legfeljebb 4,** olvasó nélkül: KI16.5–KI22.6 (egy ágon, egy mérés), KI24.3, KI26.4, KI26.3. **Átolvasandó lap: 1 (KI18.1).**
- **Beolvadás az ágra** helyi merge-dzsel, draft PR-ral, mert drafton a CI nem fut. Hogy a `kesz --pr` ezt elfogadja-e, a KI23.1 próbálja ki.

**Próbalánc: SECE (KI23.2).** Várt: a cikkeken 0 változás, az olvasóban csak a 107 sor. Ha bármi más változik, a többi lánc nem indul, és a beolvasztó újratervezendő.

| Megáll, ha | Lánc |
|---|---|
| tanú nélküli csere maradt; az 52 rossz kötés nem 0; a 831-es hely nem 26:25 | KI23.9 |
| a szóeredet az ismert 39 szón kívül változik; a KH nem 23 979 | KI23.3 |
| a glosszaváltozás nem 0; a lap és az olvasó 1932 eltérése nem 0 | KI23.4 |
| a négy szám bármelyike hiányzik vagy nem egyezik | mind |

## 10. Körmentesség
Memóriában futó szimuláció, 61 csomópont: 40 hullám, **0 indíthatatlan, 0 közös írás sorrend nélkül, 0 tartalmi sértés**; a 3. döntés nemleges válaszára is 0 indíthatatlan. Ellenpróba: a prózát a láncok elé téve 13 tartalmi sértés; a számlálót a láncok után kötve 38 indíthatatlan. A KI24.3 és a KI26.4 a szimulációban két merge-csomópont volt.

| Hullám | Mi |
|---|---|
| 1–2 | döntések; mérő-PR, #1378, #1368; KI22.1, .2, .4, .5, .9–.13; KI23.1; KU12.6, KU12.7 |
| 3–5 | KI16.5 → KI22.8 → KI22.6; KU14.1, KU12.8 |
| 6–11 | KI23.2 → KI23.9 → KI23.3 mellett KI23.10 → KI23.4 → KI23.5 → KI23.7 |
| 12–17 | KI22.3 → KI23.8 → KI23.11 → KI22.7 mellett KI24.1 → KI24.2 → KI24.3 |
| 18–24 | KI23.6 → KI16.6 → KI25.1 → KI16.7 → KI16.8 → KI26.1 → KI26.4 |
| 25–31 | KI26.2 → KI26.3 → KI16.9 → KI18.1 → KI19 → a szerkesztő nézése → kiadás |
| 32–40 | KU15.1 → KU16.1 → KU19.1 → KU17.1–17.3 → KU18.1 → KU18.2 → KU20.1 |

**Megtalált kör:** a KI16.6–KI16.8 ellenőrzője ma generált lapot kér, a lap viszont csak utánuk készül. Ezért lap nélküli ellenőrzőt kapnak; a lapon a KI26.3 és a `--ki18-kapu` zárja őket. Ha a KI22.6 szerint valamelyik ok lap nélkül nem mérhető, egy ötödik gépi generálás kell a KI25.1 elé.

## 11. A futó munka és a korábban tervbe vett javítások

| Szál | Teendő |
|---|---|
| mérő | mehet PR-ba a mai mainre mérve |
| kapu, #1378 | a mérő után egy újramérés |
| BDB | a kötések után megáll; a 15 lelet és a négy szám a KI23.9 |
| #1349, #1355 | 8. pont |
| #1368 | az ütemezőé |

**Kiadás utáni lista, 53 tétel**

| Hová | Tételek |
|---|---|
| kész (9) | a, e, g, m, o, ad, av, aw, ax |
| KI22.1; KI22.6 | as, at, au; r, s, t, ap |
| KI23.4; KI23.7; KI23.11; KI26.1; KI26.3 | v, w; q; d, aq; az; ba |
| KU16.1; KU17.1; KU17.2; KU18.1; KU20.1 | n; h, ar; l; b, c, p, af, al, am; ac, ae, ak, an |
| meglévő lépés | z (KU1), ab (KU9), ay (KU12, KU14) |
| külön, okkal (13) | f, u ötlet; aa, x, ah olvasó; i, y üzemeltetés; j, k, ag, ai, aj, ao folyamat |

**Nyitott tervsorok, 31**

| Hová | Sorok |
|---|---|
| kész-jelölés kell | P6a, P6b, Z9 |
| KI23.5 (előrehozva) | KU2 |
| KU17.2; KU20.1 | KU7; KU3, KU4, P6, Z11, Z14, Z15 |
| minden lánc része | Z7 |
| külön, folyamat | Z3, Z4, Z5, Z6, Z10, Z24a |
| kiváltva | KU6 |
| marad | KU1, KU5, KU8, KU9, KU10, KU12, KU14, KI16, KI18, KI19, KI20, KI21 |

**Nyitott PR-ok, 11:** #1349, #1355, #1378, #1368 fent; #998 elvetendő; #762, #763 JOHD, a beküldésig a Károli–Strong adat nem változik; #980, #981, #1181, #1065 folyamat.
**`NYITOTT_FELADATOK.md`:** 537 tétel, 270 adat vagy lap (C melléklet), 267 más.
**`IRANY.md`:** versszámozás KU15.1; kieső arab és etióp szavak KU17.3.

## 12. Két gép, Workflow, idő

| Gép | Munka |
|---|---|
| helyi | minden adatírás, KI22.9, KI22.10 (a tanú csak itt van), KI22.3, KI24.1 |
| VPS | KI16.5, KI22.5, a két nagy merge kapuja és mérése, KI26.3, KI18.1 |

- **Sessionök:** az 1. hullámban két gazda párhuzamosan (mérőeszközök; tanú és beolvasztó), háttér-kódolókkal. A 6. hullámtól egy adatíró gazda, mert a láncok közös fájlt írnak; mellette csak a KI23.10, KI22.7 és KI24.1 futhat.
- **Tanúarchívum (KI22.10):** hash-lista a repóba, tartalom nem (a Sefaria-szöveget a `LICENC.txt` szerint nem visszük be); másolat a második gépre; a VPS csak a belőle készült eredménytáblát olvassa.
- **Workflow:** csak az olvasó ítélethez (KI22.3, KI24.1, KU17.1). A mérés közös szkript, 2–20 mp okonként. A KI22.3 korlátja: 10 Sonnet, 2 Opus, 110 perc. A KI24.1 és a KU17.1 létszáma ennek eredményétől függ.
- **Munkamegosztás:** a DeepSeek gépies, héber–görög adatra; magyar szöveg megítélésére nem.
- **Idő:** 24 × 48,5 perc = kb. 19,4 óra, plusz a gépidő. Az alap más taskok átlaga (kódoló 31,1 perc, n=20; ellenőr 17,4, n=22); e taskokra nincs mért alap.

## 13. Módosuló szabályok és a kész-feltétel

| Mai | Új |
|---|---|
| DT1163, N296: az olvasó nyers Thayert mutat | a javítottat |
| SEMA 2.34, 2.38, 2.73, 2.75, 2.77, DT333, DT650, DT875: a javítás külön tábla vagy kód | az adatban |
| DT1204, K39, K42, K46: futó normalizáló | az eredménye az adatban; DT1159 (0 glosszaváltozás) marad |
| `IRANY.md`: egy lépés = egy PR a mainre; merge csak zöld CI-vel | a gyűjtőágra a helyi gyors kapu elég; a mainre teljes kapu és CI |
| KI16.7: hat ok | két ok zárja; a többi láncban |
| KU2, KU12, KU14 a kiadás után | előtte (a 3. döntés szerint) |

**Kész egy adattask,** ha négy szám egyezik: hány hiba tűnt el az angol és a magyar adatból, hány hely jó a cikkeken és az olvasóban; ahol egy szám nem értelmezhető, ott az indok áll. Gépi: a task ellenőrzője a `--negy-szam` parancs, és a `kesz` az ellenőrzőt már ma lefuttatja (`terv_futtat.py:1316`). Új kapu nem kell.

**Kész a terv,** ha 0 a javítótábla és a futó javító lépés, 0 az elveszett illesztés, 0 az elszámolatlan ítélet és az egyeztetetlen prózaállítás, és a két cikken mind a 14 ok 0 vagy igazolt, jelölt kivétel.

**Nem ellenőriztem:** a VPS állapotát; a heti keretet; a nyomtatott Thayer olvashatóságát; hogy mind a 14 ok lap nélkül mérhető-e; a 3115 szórend és a 376 hivatkozás kézi mintáját (KI22.3); a BDB-gazda most készülő kötésjavítását.

## A) `terv_lepesek.tsv`
A KI18 `fugg` mezője `KI16,KI26`.
```
241	KI22	Közös mérés: adatmérő, azonosság, tanú, illesztés, elszámolás, próza-frissesség, számlálókötés.	nyitott				a KI22.1–KI22.3, KI22.6–KI22.9, KI22.11–KI22.14 kész; mind a 14 KI16-ok teljes hatókörű	gazda
241	KI23	Egy adat, közös gyűjtőágon, láncanként; a közös megjelenítés az adat után.	nyitott				futó javító lépés 0; láncanként négy egyező szám, tanú elleni ellentmondás 0	gazda
241	KI24	Tanúval igazolt javaslatok a küszöbös cikkek szavaira, majd az adat egy merge-ben a mainre.	nyitott				a két cikk szavain az L11, L12, BDB-VERSHIV, THAYER-OCR 0 vagy igazolt kivétel	gazda
241	KI25	A két kiadandó cikken látszó régi generátor-tételek.	nyitott				a KI22.7 listájáról 0 látszik	gazda
241	KI26	Zárás: kapuk, üres táblák törlése, generátor és próza a mainre, jelentés, végső mérés.	nyitott				javítótábla 0; a próbasértés bukik; a --ki18-kapu 0-val lép ki	gazda
241	KU15	Versszámozás: 892 eltérés, 547 kézi és 93 azonossági sor.	nyitott		kiadas_utan	KI21	igazolatlan sor 0	gazda
241	KU16	A Károli-szótövező maradéka.	nyitott		kiadas_utan	KU15	1004 → 0 vagy név szerint nyitott	gazda
241	KU19	A többi adatlánc: TBESG, TBESH, LXX, kiejtés, TIPNR, Nave, SECE-maradék.	nyitott		kiadas_utan	KU16	láncanként számláló és elszámolt maradék	gazda
241	KU17	A tanú által el nem döntött jelöltek, zárójelek, kieső elemek.	nyitott		kiadas_utan	KU19	minden jelölt javítva, elvetve vagy nyitott a megnézett tanúkkal	gazda
241	KU18	Generátor- és lapmondat-hibák, majd mind a hat cikk prózájának egyeztetése.	nyitott		kiadas_utan	KU17	okonként 0 vagy név szerint nyitott; egyeztetetlen állítás 0	gazda
241	KU20	A négy további küszöbös cikk újrakészítése.	nyitott		kiadas_utan	KU18	mind a négy generálható, kapuzöld	gazda
```

## B) `terv_taskok.tsv`
Két új utolsó oszlop: `vegrehajtas`, `tartalom` (`-` = gépi, újrafuttatható).

**Módosuló sorok**
- KI16.5, KI22.8, KI22.6: egy ágon, egy méréssel.
- KI16.6: `fugg` KI23.6; ellenőrző `python eszkozok/adatmero/teszt_adatmero.py --ok KI-ATLAG,EREDET-SZURO,F-TART,OSHL-BDB,LXX-TOCSALAD,LXX-TOKEN,NEV-DOMAIN`.
- KI16.7: `fugg` KI25.1; `--ok K-INDOK,USZ-ONOMA`; `irhato` `adat/jeloltek.tsv,adat/elutasitasi_okok.tsv,adat/elofordulasok.tsv,adat/lapgen_sablonok.tsv,adat/olvasoi_nevtabla.tsv,adat/nyilt_kodkonyv.tsv,adat/hibaokok.tsv,adat/szamlalo_meresek.tsv,adat/lap_hibaszam_kivetelek.tsv`; `tartalom` a szótári adat és `eszkozok/lapgen/`.
- KI16.8: `fugg` KI22.12,KI16.7; `--ok PROZA-TENY`; `irhato` `motivumok/HAMART-001.md,motivumok/ISTENTISZT-001.md,adat/proza_forras.tsv`; `tartalom` a szótári adat, `adat/jeloltek.tsv,adat/elofordulasok.tsv,adat/lapgen_sablonok.tsv,eszkozok/lapgen/`. Teljes próza–adat egyeztetés, a #1349 tartalmával.
- KI16.9: `fugg` KI26.3.
```
241	KI22.1	Közös adatmérő: minden szótári sort egyszer olvas, minden szabályt alkalmaz; a Thayer jelei szerkesztett adatokkal, mind a 17 220 szakaszon.	Egységes jelölttábla; a mai számok reprodukálva; a Thayer mérhetetlen hibafajtája néven nevezve.	nyitott		gazda	sonnet/high	Meglévő számlálók egységesítése.	python eszkozok/adatmero/teszt_adatmero.py	eszkozok/adatmero/,naplok/ADATMERO_meres/,naplok/THAYER_BELSO_meres/		201k:KU11	-	gazda	-
241	KI22.2	Azonosságpróba és a négy szám: angol, magyar, cikk, olvasó, lap nélkül, a megjelenítő függvények hívásával.	Láncanként négy szám; hiányzó vagy eltérő számnál bukik; a négy szám mellett a minőségőr eredménye.	nyitott		gazda	sonnet/high	A két megjelenítő út kész függvényekkel hívható.	python eszkozok/azonossag/teszt_azonossag.py	eszkozok/azonossag/,naplok/AZONOSSAG_meres/		201k:KU11	-	gazda	-
241	KI22.3	A SECE be nem vitt ítéleteinek második olvasata visszakövetéssel (adat → tanú); bizonyíték a Macula görög–héber párja a megadott helyen.	Soronként ítélet; csak kétszer igazolt sor mehet a KI23.11-be.	nyitott		mérő	sonnet/high	Soronkénti ítélet, Opus-ellenőrrel; a KU14.2 mért futása.	python eszkozok/adatmero/teszt_adatmero.py --itelet naplok/JELOLT_ITELET	naplok/JELOLT_ITELET/	KI22.1,KU14.1	201k:KU11	-	javaslat:workflow-olvaso lepes=2 alagens=3 perc=90 keret=10M	naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv
241	KI22.6	Minden hibaok teljes hatókörű, lap nélkül is futó számlálóra kötve; az illesztési ok felvétele.	A szűk hatókörű KI16-ok 0.	nyitott		mérő	sonnet/high	Kész mérőre kötés.	python eszkozok/teszt_hibaok_szamlalo.py	adat/hibaokok.tsv,adat/hibaok_kivetel.tsv,adat/szamlalo_meresek.tsv,adat/javitosor_ok.tsv,adat/lap_hibaszam.tsv,naplok/KI16_meres/lapmeres/	KI22.1,KI22.8,KI22.13	201k:KU11	vps-lapgen	gazda	-
241	KI22.7	A régi adat- és laptételek közül a két kiadandó cikket érintők mai állapota a javított adaton.	Tételenként kész vagy nyitott; adat-, generátor- vagy prózatétel.	nyitott		mérő	sonnet/high	Kis, önálló ellenőrzések.	python eszkozok/adatmero/teszt_adatmero.py --tetelek naplok/REGI_TETELEK_meres	naplok/REGI_TETELEK_meres/	KI22.1,KI23.11	201k:KU11	-	gazda	adat/bdb_szakaszok.tsv,adat/thayer_szakaszok.tsv,konkordancia/SECE_G_teljes.tsv
241	KI22.8	A lapmérő leválasztása a javítótáblákról; az L11-listát adatlánc nem írja.	A számok változatlanok; adat-PR nem érint mérőfájlt; a teszt adatváltozás után nem bukik a régi L11-lista hash-én.	nyitott		mérő	sonnet/high	Kis, teszttel fedett változás.	python eszkozok/ki16_szamlalo/teszt_adat.py	eszkozok/ki16_szamlalo/,naplok/KI16_meres/adat/,adat/lap_hibaszam.tsv,naplok/KI16_meres/lapmeres/	KI16.5	201k:KU11	vps-lapgen	gazda	-
241	KI22.9	Kéttanús lista: BDB-igehely és szórend a Sefaria és a héber Biblia szerint; az archívum hash-listája és másolata; az ellenőr utasításában az adat → tanú szint.	Beírható csak a két tanúval igazolt sor; a két másolat hash-e egyezik.	nyitott		mérő	sonnet/high	Kész módszer egy eszközben.	python eszkozok/tanu/teszt_tanu.py	eszkozok/tanu/,naplok/TANU_meres/,naplok/TANU_ARCHIVUM/,.claude/agents/szamlalo-ellenor.md	KU12.7	201k:KU11	-	gazda	-
241	KI22.11	Elszámolás: minden ítélettábla az adatig, a cikkig és az olvasóig.	Táblánként ítélet, bevitt, hiányzó, okkal kimaradt; maradék 0.	nyitott		mérő	sonnet/high	Kulcsos összevetés.	python eszkozok/elszamolas/teszt_elszamolas.py	eszkozok/elszamolas/,naplok/ELSZAMOLAS_meres/	KI22.2	201k:KU11	-	gazda	-
241	KI22.12	Próza-frissesség: az állítás forrássorának hash-e; változásnál „újra egyeztetendő”.	Próbaváltozásra az E41 bukik.	nyitott		gazda	sonnet/high	A meglévő E41 bővítése.	python eszkozok/teszt_proza_allitas.py	eszkozok/proza_allitas.py,eszkozok/teszt_proza_allitas.py		201k:KU11	-	gazda	-
241	KI22.13	Illesztési leltár és lap nélküli próba minden szóra.	Függvényenként várt és tényleges darabszám; a H7451 esete reprodukálva.	nyitott		mérő	sonnet/high	A lapgen saját illesztője hívható.	python eszkozok/illesztes/teszt_illesztes.py	eszkozok/illesztes/,naplok/ILLESZTES_meres/		201k:KU11	-	gazda	-
241	KI22.14	Minőségőr: a láncok előtti ismert jó állapot rögzítése és az utána-ellenőrzés.	Láncanként: igazolt hely nem veszett el, naplón kívül bájtazonos, arány nem csökkent, vak minta 0 hiba; a beírt szórend vak mintája a Biblia ellen, 0 hiba.	nyitott		mérő	sonnet/high	Gépi összevetés rögzített mintával.	python eszkozok/minoseg/teszt_minoseg.py	eszkozok/minoseg/,naplok/MINOSEG_meres/		201k:KU11	-	gazda	-
241	KI23.1	Közös beolvasztó: csere csak megnevezett tanúval, egy naplóforma, soronkénti visszavonás, utómérés, visszajátszás; száraz próba a Thayeren.	A próbán 1932 szakasz egyezik; tanú nélküli csere elutasítva; a gyűjtőág kész-jelölése kipróbálva; egytanús vagy ellentmondó cserét elutasít.	nyitott		gazda	sonnet/high	A BDB-ág beolvasztói a minta.	python eszkozok/beolvaszto/teszt_beolvaszto.py	eszkozok/beolvaszto/		201k:KU11	-	gazda	-
241	KI23.2	Próbalánc: a 107 SECE-javítás az adatban, a réteg kiürítve.	A cikkeken 0 változás, az olvasóban csak a 107 sor; négy szám.	nyitott		gazda	opus/high	Ez dönti el, jó-e a módszer.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam sece	konkordancia/SECE_G_teljes.tsv,konkordancia/SECE_H_teljes.tsv,adat/sece_javitas.tsv,adat/javitosor_ok.tsv,adat/hibaokok.tsv,eszkozok/lapgen/bemenet/szotari.py,eszkozok/folt_szamlalo.py,naplok/BEOLVASZTAS/sece/	KI22.2,KI22.6,KI22.13,KI23.1,KI22.14	201k:KU11	-	gazda	-
241	KI23.9	A BDB-ág befejezése a `cd1ebe1f3` fejről: a `bdb_szakasz_hu` és a `bdb_vers_jelentes` újragenerálása, a bukó tesztek, a 15 lelet nyitott része, stabil szakaszkulcs, E19, naplók a közös formában; az L11-lista kikerül az ágból.	Elveszett illesztés 0; tanú ellen szóló kötés 0; a 87 és 107 nyitott kötés név szerint; négy szám; a nyers határjelével igazolt kötés marad, a többi nyers alakon, név szerint nyitott.	nyitott		gazda	opus/high	A diagnózis kész, a javítás tételes.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam bdb_pr	adat/bdb_szakaszok.tsv,adat/bdb_szakasz_hu.tsv,adat/bdb_vers_jelentes.tsv,adat/bdb_forras_jelolt.tsv,adat/bdb_forras_javitas.tsv,adat/bdb_igehely_javitas.tsv,adat/forditasok.tsv,adat/szotar_hu_javitas.tsv,adat/javitosor_ok.tsv,adat/hibaokok.tsv,adat/hibaok_kivetel.tsv,adat/SEMA.md,eszkozok/bdb_jelolt/,eszkozok/bdb_rovidites.py,eszkozok/bdb_konyvfeloldas_javit.py,eszkozok/bdb_konyvketto_javit.py,eszkozok/bdb_rokon_kieses.py,eszkozok/bdb_sefaria_csere.py,eszkozok/lapgen/,eszkozok/olvaso_szerver/,eszkozok/lexikon_general.py,eszkozok/ellenoriz.py,eszkozok/hibaok_szamlalo.py,eszkozok/ellenorzes/szabalyok.py,archivum/,naplok/BEOLVASZTAS/bdb_pr/	KI22.9,KI23.2,KU14.1	201k:KU11	-	gazda	-
241	KI23.3	LSJ, LXX, versmegfeleltetés és Károli-kereszthivatkozás egy adatba.	1024, 234, 436 tétel elszámolva; megerősített hivatkozás 23 979; négy szám.	nyitott		gazda	sonnet/high	Kulcsos cserék mért darabszámmal.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam tobbi	konkordancia/,adat/lsj_forras_javitas.tsv,adat/lxx_strong_javitas.tsv,adat/kulso/lxx_bridge.tsv,adat/javitosor_ok.tsv,adat/hibaokok.tsv,eszkozok/lapgen/,eszkozok/olvaso_szerver/,eszkozok/sqlite_epit.py,eszkozok/szo_eredet.py,eszkozok/folt_szamlalo.py,eszkozok/hibaok_szamlalo.py,naplok/BEOLVASZTAS/tobbi/	KI23.9	201k:KU11	-	gazda	-
241	KI23.10	Thayer-diagnózis: 151 elveszett elem, 36 glossza, 66 kötött sorrendű és 33 nem illeszkedő sor.	Soronként döntés, tanú, várt új alak.	nyitott		gazda	opus/high	A diagnózis külön a javítástól.	python eszkozok/beolvaszto/teszt_beolvaszto.py --terv naplok/THAYER_DONTESEK	naplok/THAYER_DONTESEK/	KI22.1,KI23.9	201k:KU11	-	gazda	adat/thayer_szakaszok.tsv,adat/thayer_vers_jelentes.tsv,adat/forditasok.tsv,adat/thayer_forras_javitas.tsv,adat/szotar_hu_javitas.tsv,naplok/THAYER_BELSO_meres/
241	KI23.4	Thayer: 15 beszúrás, 708 javítósor, négy normalizáló lépés, 134 Filemon-hely.	Lap és olvasó eltérése 1932 → 0, glosszaváltozás 0; négy szám.	nyitott		gazda	opus/high	A glossza tartalmi ítéletet kér.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam thayer	adat/thayer_szakaszok.tsv,adat/thayer_vers_jelentes.tsv,adat/thayer_forras_javitas.tsv,adat/forditasok.tsv,adat/szotar_hu_javitas.tsv,adat/javitosor_ok.tsv,adat/hibaokok.tsv,eszkozok/thayer_jelolt/,eszkozok/lapgen/,eszkozok/olvaso_szerver/,eszkozok/szotari_glossza.py,eszkozok/szo_eredet.py,eszkozok/sqlite_epit.py,eszkozok/ellenoriz.py,eszkozok/folt_szamlalo.py,eszkozok/hibaok_szamlalo.py,eszkozok/lexikon_general.py,naplok/BEOLVASZTAS/thayer/	KI23.3,KI23.10	201k:KU11	-	gazda	naplok/THAYER_DONTESEK/
241	KI23.5	BDB-igehelyek és szórend, csak két tanúval: a 652-ből 455, a kész ítéletek igazolt sorai, legfeljebb 202 szórend; a 49 gyanús magyar javítás vissza; H7725, H5462, H4480.	Igazolt, de be nem vitt sor 0; négy szám; a szórend vak mintáján 0 hiba.	nyitott		gazda	opus/high	Kész ítéletek beírása, egy író.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam bdb_igehely	adat/bdb_szakaszok.tsv,adat/bdb_szakasz_hu.tsv,adat/bdb_vers_jelentes.tsv,adat/bdb_forras_jelolt.tsv,adat/forditasok.tsv,adat/hibaokok.tsv,adat/hibaok_kivetel.tsv,naplok/BEOLVASZTAS/bdb_igehely/	KI22.9,KI22.11,KI23.4	201k:KU11	-	gazda	naplok/TANU_meres/,naplok/ELSZAMOLAS_meres/
241	KI23.7	BDB-jelek és maradék kivételek: öt javítósor, jelsorrend, írásjelek, H3334, H0423, hét kódbeli kézi kivétel.	Futó BDB-javítás 0; négy szám.	nyitott		gazda	opus/high	Szabály és adat együtt.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam bdb_jel	adat/bdb_szakaszok.tsv,adat/bdb_szakasz_hu.tsv,adat/bdb_vers_jelentes.tsv,adat/forditasok.tsv,adat/szotar_hu_javitas.tsv,adat/szotar_szakasz_cimke.tsv,adat/javitosor_ok.tsv,adat/hibaokok.tsv,adat/hibaok_kivetel.tsv,adat/kapcsolatok.tsv,eszkozok/bdb_jelolt/,eszkozok/bdb_rovidites.py,eszkozok/lapgen/,eszkozok/olvaso_szerver/,eszkozok/sqlite_epit.py,naplok/BEOLVASZTAS/bdb_jel/	KI23.5	201k:KU11	-	gazda	-
241	KI23.11	A SECE be nem vitt ítéletei: 48 szó, G1578, G1765, G1386, G1404.	Igazolt, de be nem vitt SECE-ítélet 0; négy szám.	nyitott		gazda	sonnet/high	Kétkezes ítélet beírása.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam sece_itelet	konkordancia/SECE_G_teljes.tsv,konkordancia/SECE_H_teljes.tsv,adat/sece_betucsere_itelet.tsv,adat/sece_homonim_alsor.tsv,adat/hibaokok.tsv,naplok/BEOLVASZTAS/sece_itelet/	KI22.3,KI23.7	201k:KU11	-	gazda	naplok/JELOLT_ITELET/
241	KI24.1	Javaslat visszakövetéssel (adat → tanú) a küszöbös cikkek szavaira, ahol a szkript nem döntött; köztük a nyitott kötések és a H7760, ha a cikkek szavára esnek.	Javaslattábla szó szerinti tanúval, a megnézett tanúkkal.	nyitott		mérő	sonnet/high	Szétosztható olvasás.	python eszkozok/adatmero/teszt_adatmero.py --itelet naplok/JAVASLAT	naplok/JAVASLAT/	KI22.1,KI23.11	201k:KU11	-	javaslat:workflow-olvaso lepes=2 alagens=3 perc=90 keret=10M	adat/bdb_szakaszok.tsv,adat/thayer_szakaszok.tsv,adat/forditasok.tsv,naplok/THAYER_BELSO_meres/,naplok/JELOLT_ITELET/
241	KI24.2	Az elfogadott javaslatok, a #1355 34 sora, a régi adattételek és az ISTENTISZT kézi versszámsora az adatba; a G2671 a saját szövegéből helyreállítva.	A két cikk szavain az L11, L12, BDB-VERSHIV, THAYER-OCR 0 vagy igazolt kivétel; négy szám.	nyitott		gazda	opus/high	Egy író, tartalmi felelősséggel.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam javitas	adat/licencek.tsv,adat/thayer_szakaszok.tsv,adat/thayer_vers_jelentes.tsv,adat/bdb_szakaszok.tsv,adat/bdb_szakasz_hu.tsv,adat/bdb_vers_jelentes.tsv,adat/forditasok.tsv,adat/hibaokok.tsv,adat/hibaok_kivetel.tsv,konkordancia/Karoli_versmegfeleltetes.tsv,naplok/BEOLVASZTAS/javitas/	KI22.7,KI24.1	201k:KU11	-	gazda	naplok/JAVASLAT/,naplok/REGI_TETELEK_meres/
241	KI24.3	Az adat a mainre: teljes kapu, egy gépi generálás, összevetés olvasó nélkül.	Nem várt eltérés 0; CI zöld; minden smoke-jelzés visszakövetve, a zajosak is.	nyitott		gazda	opus/high	Egy merge, egy mérés.	python eszkozok/lap_hibaszam.py --kapu --alap origin/main --elonezet-gyoker D:/Claude/scratch-ki16	adat/lap_hibaszam.tsv,naplok/KI16_meres/lapmeres/,naplok/VISSZAKOVETES/adat/	KI24.2	201k:KU11	vps-lapgen	gazda	-
241	KI23.6	Egy közös megjelenítő modul; várt és tényleges darabszám a nyomfájlban.	A két megjelenítés eltérése 0; elveszett illesztés a nyomban látszik.	nyitott		gazda	opus/high	Két fogyasztó közös szabálya.	python eszkozok/azonossag/teszt_azonossag.py	eszkozok/szotar_megjelenites.py,eszkozok/lapgen/,eszkozok/olvaso_szerver/,adat/hibaokok.tsv	KI24.3	201k:KU11	-	gazda	-
241	KI25.1	A két cikken látszó régi generátor-tételek.	A KI22.7 listájáról 0 látszik.	nyitott		gazda	opus/high	Lapmondat és szabály együtt.	python eszkozok/azonossag/teszt_azonossag.py	eszkozok/lapgen/,eszkozok/szotari_glossza.py,adat/lapgen_sablonok.tsv,adat/hibaokok.tsv	KI16.6	201k:KU11	-	gazda	adat/bdb_szakaszok.tsv,adat/thayer_szakaszok.tsv,adat/forditasok.tsv,naplok/REGI_TETELEK_meres/,naplok/VISSZAKOVETES/adat/
241	KI26.1	Kapuk: nincs javítás betöltés és megjelenítés között, nincs cikkazonosítós feltétel, nincs elszámolatlan mérés; üres táblák törlése; a sorrend-szabály helye.	Minden próbasértés bukik; javítótábla 0.	nyitott		gazda	opus/high	A névre kereső kapu a függvényt nem látja.	python eszkozok/teszt_folt_kapu.py	eszkozok/ellenorzes/szabalyok.py,eszkozok/folt_kapu.py,eszkozok/teszt_folt_kapu.py,.github/workflows/ellenorzes.yml,adat/SEMA.md,CSAPDAK.md,MUNKAMENET.md,adat/datasetek.tsv,adat/lapgen_bemenetek.tsv,adat/szotar_hu_javitas.tsv,adat/thayer_forras_javitas.tsv,adat/lsj_forras_javitas.tsv,adat/lxx_strong_javitas.tsv,adat/sece_javitas.tsv,konkordancia/Karoli_versmegfeleltetes_javitas.tsv	KI16.8,KU14.1	201k:KU11	-	gazda	-
241	KI26.4	A generátor és a próza a mainre: teljes kapu, egy gépi generálás.	Nem várt eltérés 0; CI zöld; az új vagy megváltozott smoke-jelzések visszakövetve.	nyitott		gazda	opus/high	Egy merge, egy mérés.	python eszkozok/lap_hibaszam.py --kapu --alap origin/main --elonezet-gyoker D:/Claude/scratch-ki16	adat/lap_hibaszam.tsv,naplok/KI16_meres/lapmeres/,naplok/VISSZAKOVETES/generator/	KI26.1	201k:KU11	vps-lapgen	gazda	-
241	KI26.3	Zárómérés: adatbázis-építés, teljes egyezésmérés, jelentés, végső lapmérés, az L11-lista újragenerálása.	A --ki18-kapu 0; naplok/F241_EGYADAT_jelentes.md első sora az eltérések száma.	nyitott		mérő	sonnet/high	Gépi futás és jelentés.	python eszkozok/teszt_lap_hibaszam.py	eszkozok/lap_hibaszam.py,eszkozok/teszt_lap_hibaszam.py,adat/lap_hibaszam_kivetelek.tsv,adat/lap_hibaszam.tsv,naplok/KI16_meres/lapmeres/,naplok/KI16_meres/adat/,naplok/F241_EGYADAT_jelentes.md	KI26.4,KI22.11	201k:KU11	vps-lapgen	gazda	-
241	KU15.1	A versszámozás eltérései és kézi sorai, szöveggel igazolva.	892, 547 és 93 sor elszámolva; négy szám.	nyitott		gazda	opus/high	Számozási rendek közti döntés.	python eszkozok/versmegf_javitas.py	konkordancia/,adat/bdb_vers_jelentes.tsv,adat/thayer_vers_jelentes.tsv,eszkozok/versmegf_javitas.py,eszkozok/tsk_kulcs.py,adat/hibaokok.tsv,naplok/BEOLVASZTAS/versszam/		201k:KU11	-	gazda	-
241	KU16.1	A Károli-szótövező maradéka, az öt külső kör listáiról.	1004 → 0 vagy név szerint nyitott.	nyitott		gazda	sonnet/high	Szabály és teszt.	python eszkozok/teszt_folt_szamlalo.py	adat/szoto/,eszkozok/szoto/,adat/hibaokok.tsv	KU15.1	201k:KU11	-	gazda	-
241	KU19.1	A többi adatlánc maradéka és a hiányzó számlálók.	Láncanként számláló és elszámolt maradék; négy szám.	nyitott		gazda	sonnet/high	Kis, önálló adatjavítások.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam lancok	konkordancia/,adat/forditasok.tsv,adat/kiejtes_szabalyok.tsv,adat/kiejtes_kivetelek.tsv,adat/hibaokok.tsv,naplok/BEOLVASZTAS/lancok/	KU16.1	201k:KU11	-	gazda	-
241	KU17.1	A tanúval el nem döntött jelöltek, visszakövetéssel (adat → tanú): 2789 hivatkozás, a szórend maradéka, 87 angol és 107 magyar kötés, 3442 Thayer-hivatkozás; a Biblia által el nem döntött szórend és a visszaállított kötések.	Mind javítva, elvetve vagy nyitott a megnézett tanúkkal; négy szám.	nyitott		gazda	opus/high	Szétosztható olvasás, egy író.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam jeloltek	adat/bdb_szakaszok.tsv,adat/bdb_szakasz_hu.tsv,adat/bdb_vers_jelentes.tsv,adat/bdb_forras_jelolt.tsv,adat/thayer_szakaszok.tsv,adat/thayer_vers_jelentes.tsv,adat/forditasok.tsv,adat/hibaokok.tsv,adat/hibaok_kivetel.tsv,naplok/BEOLVASZTAS/jeloltek/	KU19.1	201k:KU11	-	javaslat:workflow-olvaso lepes=2 alagens=5 perc=120 keret=17M	konkordancia/
241	KU17.2	Páratlan zárójelek maradéka: BDB 519, Thayer 486.	Tanúval javítva vagy név szerint nyitott; négy szám.	nyitott		gazda	sonnet/high	Szöveg és tanú összevetése.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam zarojel	adat/bdb_szakaszok.tsv,adat/bdb_szakasz_hu.tsv,adat/bdb_vers_jelentes.tsv,adat/thayer_szakaszok.tsv,adat/forditasok.tsv,adat/hibaokok.tsv,adat/hibaok_kivetel.tsv,naplok/BEOLVASZTAS/zarojel/	KU17.1	201k:KU11	-	gazda	-
241	KU17.3	Kieső elemek pótlása: 580 Thayer-jel, 2472 BDB-jel (1270-hez van szó a tanúban); utána a kiadás utáni adat a mainre.	Két tanúval pótolva, vagy a hiány láthatóan jelölve.	nyitott		gazda	opus/high	Forráskritikai pótlás.	python eszkozok/azonossag/teszt_azonossag.py --negy-szam kieses	adat/thayer_szakaszok.tsv,adat/thayer_vers_jelentes.tsv,adat/bdb_szakaszok.tsv,adat/bdb_szakasz_hu.tsv,adat/bdb_vers_jelentes.tsv,adat/forditasok.tsv,adat/hibaokok.tsv,naplok/BEOLVASZTAS/kieses/,adat/lap_hibaszam.tsv,naplok/KI16_meres/lapmeres/	KU17.2	201k:KU11	vps-lapgen	gazda	-
241	KU18.1	Generátor- és lapmondat-hibák: pontcím, glossza, homonim, régi laptételek.	Okonként 0 vagy név szerint nyitott.	nyitott		gazda	opus/high	Lapmondat és szabály együtt.	python eszkozok/teszt_hibaok_szamlalo.py	eszkozok/lapgen/,eszkozok/szotari_glossza.py,adat/lapgen_sablonok.tsv,adat/olvasoi_nevtabla.tsv,adat/pontcim_itelet.tsv,adat/sece_homonim_alsor.tsv,adat/hibaokok.tsv	KU17.3	201k:KU11	-	gazda	adat/bdb_szakaszok.tsv,adat/thayer_szakaszok.tsv,adat/forditasok.tsv,konkordancia/
241	KU18.2	Próza–adat egyeztetés mind a hat cikken.	Egyeztetetlen állítás 0.	nyitott		gazda	opus/high	Értelmező próza, egy kézben.	python eszkozok/teszt_proza_allitas.py	motivumok/,adat/proza_forras.tsv,adat/lap_hibaszam.tsv,naplok/KI16_meres/lapmeres/	KU18.1	201k:KU11	vps-lapgen	gazda	adat/bdb_szakaszok.tsv,adat/thayer_szakaszok.tsv,adat/forditasok.tsv,konkordancia/,adat/lapgen_sablonok.tsv,eszkozok/lapgen/
241	KU20.1	Az ALVIL, ANTROP, TEREMT-001 és TEREMT-002 újrakészítésének bemenete.	Mind a négy generálható; a visszhang- és olvasói sorok megvannak; a négy lap generálhatósága lemérve.	nyitott		gazda	opus/high	Értelmező próza és határ, a szerkesztő jóváhagyásával.	python eszkozok/azonossag/teszt_azonossag.py	motivumok/,lexikon/,adat/lap_befagyasztas.tsv,adat/visszhang_megfelelok.tsv,adat/visszhang_tanuk.tsv,adat/olvasoi_indoklasok.tsv,adat/kiadasok.tsv,adat/lap_hibaszam.tsv,naplok/KI16_meres/lapmeres/	KU18.2	201k:KU11	vps-lapgen	gazda	adat/bdb_szakaszok.tsv,adat/thayer_szakaszok.tsv,adat/forditasok.tsv,konkordancia/,eszkozok/lapgen/,adat/lapgen_sablonok.tsv
```

## C) A 270 tétel: csak a változás a 2. változathoz
- 1073 N252 (KU17.3): 2472 jel, 1270-hez van szó a tanúban.
- 1074 N253, 1076 N255: a BDB-rész tanús 370 szava KI23.8, a többi KU17.2.
- 1127 N307: KI23.11. 1126 N306: a homonim KI23.11 is.
- A KU19.1-csoport a KU17 elé, a KU18.1-csoport utána kerül; a két cikken látszó adattétel KI24.2, a generátor-tétel KI25.1, a prózatétel KI16.8.

## D) Mi van már kész hozzá

| Task | Kész bemenet, vagy „kerestem, nincs” |
|---|---|
| KI22.1, KI22.6 | `folt_szamlalo.py`, `hibaok_szamlalo.py`, `ki16_szamlalo/`; K54-mérések |
| KI22.2 | a megjelenítő függvények; mért alap: 1932 szakasz |
| KI22.3 | `naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv`; a DeepSeek vak próbája 60/60 |
| KI22.4 | nincs (gép: D:, E: néhány mappája; repó); az archive.org-azonosító a #1355-ben |
| KI22.5, KI26.3, KI18.1 | `lap_hibaszam.py`, gépsor |
| KI22.7 | a 2. változat C) melléklete |
| KI22.8 | BDB-ág, `ki16_szamlalo/adat.py` |
| KI22.9, KI22.10 | `bdb_sefaria_tanu.py`, `bdb_sefaria_csere.py`, `adat/bdb_jp_sefaria.tsv` (161 245 sor), `naplok/KULSO_DEEPSEEK_BDB_*` |
| KI22.11 | minden `KULSO_*` és ítélettábla; `naplok/F241_BDB_kihagyott_2026-12-19.tsv` |
| KI22.12, KI16.8 | `proza_allitas.py` (E41), a próza forrássorai, #1349, `KULSO_CODEX_ALLITAS_*` |
| KI22.13 | `lapgen_gyors_proba.py`, `lapgen/nyom.py`, a két D20 smoke-napló |
| KI23.1, KI23.9 | a BDB-ág beolvasztói és naplói; `BDB_egyreteg_atado_3.md`, `BDB_egyreteg_opus_kor_3.md` |
| KI23.2, KI23.11 | `adat/sece_javitas.tsv`; #1282; DT1220 |
| KI23.3 | `lsj_forras_javitas.tsv`, `naplok/LSJ_PERSEUS_OSSZEVETES_2026-11-24.md` |
| KI23.4, KI23.10 | `thayer_normalizalo.py`, `adat/thayer_ocr_itelet.tsv`, három D20-felmérés, DT1203, DT1204 |
| KI23.5, KI23.8 | `BDB_ANGOL_IGEHELY_MARADEK_2026-12-22.tsv`, a 466, 106, 525 ítélet, `BDB_egyreteg_meres_3\` |
| KI23.6, KI23.7 | `bdb_rovidites.py`; közös modul: nincs |
| KI24.1, KI24.2, KI16.7 | #1355 |
| KI25.1, KI16.6, KI26.1 | a mérő-ág lapsorai; `folt_kapu.py`; elszámolási kapu: nincs |
| KI24.3, KI26.4, KI26.2 | gépsor, `sqlite_epit.py` |
| KU15.1 | `versmegf_javitas.py`, a felmérés 1001 sora |
| KU16.1 | `KULSO_CODEX_karoli_*`: 1381 maradéksor, 60 besorolt ok; #1280 |
| KU17.1–17.3 | a KI22.9 maradéka; `BDB_rokon_irasok.tsv` (4013 sor); `BDB_ZAROJEL_d_meres.md` |
| KU18.1 | `adat/pontcim_itelet.tsv` (883), `KULSO_CODEX_pontcim_2026-12-14.md` |
| KU19.1 | TBESH-nyers a gépen; más: nem kerestem láncanként |
| KU18.2, KU20.1 | E41 a régi formájú forrásokra csak tájékoztat; DT1216, `KULSO_DEEPSEEK_ALVIL_*`, `KULSO_DEEPSEEK_ANTROP-001_*` |

### Critical Files for Implementation
- C:\Users\bases\Desktop\Bible-Study\adat\bdb_szakaszok.tsv
- C:\Users\bases\Desktop\Bible-Study\adat\forditasok.tsv
- C:\Users\bases\Desktop\Bible-Study\eszkozok\lapgen\bemenet\gerinc.py
- C:\Users\bases\Desktop\Bible-Study\eszkozok\olvaso_szerver\bdb_sefaria_tanu.py
- C:\Users\bases\Desktop\Bible-Study\eszkozok\proza_allitas.py

# III. rész — a 2. változat C) melléklete (a 270 tétel besorolása)

*Erre a 3. változat C) pontja hivatkozik; ahol a taskszám eltér, a II. rész C) pontja az irányadó.*

## C) A 270 adat- és laptétel
Alak: a `NYITOTT_FELADATOK.md` sora, azonosító. „mért:” = most ellenőrizve; jelöletlen = nem mértem újra, a KI22.7 méri.

**KI23, kiadás előtt (17):** 74 N-F131f; 214 N-F107a; 489 N22; 801 N81; 804 N84; 850 N-F177a; 877 N122; 943 N162; 966 N176; 971 N178 (mért: 11 fájl nevezi meg a nyerset); 1004 N192; 1005 N193; 1006 N194; 1063 N242; 1066 N245; 1068 N247 (mért: 234 token); 1116 N296 (mért: 1932)

**KI19, a kiadási lista (6):** 57 N-F156b; 58 N85; 59 N87; 991 N-F220f; 1047 N221; 1065 N244

**Kész, lezárandó (15):** mért: 173 N-F63c (HAMART-rész); 212 N-F11d; 685 N-F08a; 954 N-F203b (17 220 hash egyezik); 1077 N256 (1 maradt, az N294); 1085 N264 (a BDB-ágon); 1120 N300 (helyi adatbázis); 1124 N304; 1130 N310; 1138 N318; 1178 (két ANTROP-sor). A tétel saját szövege szerint: 195 N-F09d; 772 N-F38a; 913 N156; 1162 N-F150a

**KU15.1, kiadás után (37):** 81 N-F146a (mért: 892); 83 N-F142a; 101 N-F148b; 118 N-F76j; 120 N-F76k; 134 N-F91a; 148 N-F99d; 149 N-F99e; 150 N-F79b; 152 N-F87a; 167 N-F54a; 177 N-F85b; 181 N-F85f; 185 N-F85a; 202 N-F114a; 203 N-F114b; 204 N-F117b; 205 N-F117c; 206 N-F117a; 207 N-F120a; 208 N-F120b; 210 N-F117d (mért: mind az 5 sor hiányzik); 417 N17; 532 N28; 672 N46; 738 N-F21; 751 N-F17a; 757 N-F35a; 760 N-F41a; 764 N-F41d; 767 N-F41g; 769 N-F41h; 789 N49; 791 N50; 828 N-F123tc; 901 N-F191b; 1159 (Károli 1908, két eltolódás)

**KU16.1, kiadás után (11):** 67 N-F94j; 68 N-F94k; 135 N-F94h; 136 N-F94g; 137 N-F94f; 139 N-F94a; 142 N-F94d; 909 N149; 1122 N302; 1135 N315 (mért: öt példa jó); 1140 N320

**KU17, kiadás után, a két lapon látszó rész előtte (57):** 55 N-F149b; 69 N-F131c; 75 N-F131g; 215 N-F107b (mért: 585 szó szakaszsor nélkül); 216 N-F107c; 256 N-F12a (mért: 9 jelölt); 701 N-F46a (mért: 779 sor a listán); 775 N-F38b; 793 N51; 809 N89 (mért: 69); 810 N90 (mért: Seól 22, Seol 38); 811 N91; 818 N98; 819 N111; 820 N112; 821 N113; 842 N-F176b; 854 N99; 858 N103; 859 N104 (mért: áll); 861 N106; 868 N109; 874 N119; 878 N123; 881 N125; 882 N126; 899 N142; 904 N144; 905 N145; 906 N146; 922 N-F197a; 923 N-F197b; 933 N-F207a (mért: hiányzik); 936 N-F207d; 947 N166; 948 N167; 949 N168; 953 N-F203a; 986 N-F220a; 1023 N212; 1024 N213; 1049 N224; 1050 N225 (mért: 9 szó); 1072 N251; 1073 N252 (mért: 2480); 1074 N253 és 1076 N255 (mért: 531 és 486); 1075 N254; 1078 N257; 1079 N258; 1100 N280; 1101 N281; 1113 N293 (mért: áll); 1114 N294 (mért: áll); 1115 N295; 1117 N297; 1118 N298

**KU18.1, ugyanazzal a szabállyal (65):** 60 N86; 70 N-F131d; 87 N-F55b; 89 N-F55c; 93 N59; 97 N61; 104 N-F148e; 105 N-F123c; 159 N-F65b; 249; 250; 251; 252; 258 N-F12c; 261 N-F12f; 262 N-F12g; 263 N-F12h; 264 N-F12i; 653 N-F33a; 693 N-F08b; 808 N88; 826 N-F123ta; 827 N-F123tb; 841 N-F176a; 848 N-F178a; 849 N-F178b; 867 N108; 893 N137; 895 N138; 896 N139; 921 N-F183c; 926 N-F200a; 927 N-F200b; 932 N-F206b; 942 N161; 944 N163; 968 N-F212a; 970 N-F212c; 973 N179; 981 N185; 982 N186; 1000 N188; 1003 N191; 1007 N195; 1008 N197; 1019 N208; 1020 N209; 1021 N210; 1025 N214; 1026 N215; 1027 N216; 1039 N219; 1060 N235; 1061 N236; 1069 N248; 1081 N260; 1086 N265; 1104 N284; 1106 N286; 1111 N291; 1125 N305 (mért: 31); 1126 N306 (mért: 1 és 14); 1131 N311; 1168 N-F152c; 1171 N-F152f

**KU19.1, kiadás után (42):** 77 N-F131v; 78 N-F131w; 129 N-F93a; 131 N-F93c; 133 N-F91b; 141 N-F94c; 164 N-F65a; 168 N-F62a; 189 N-F09a; 191 N-F09b; 197 N-F09e; 240; 483 N21 és 1179 (mért: 13 nullázatlan sor); 530 N45; 538 N31; 569 N35; 579 N36; 616 N39; 629 N40; 635 N41; 644 N42; 754 N-F17b; 787 N48; 806 N86 (második); 807 N87; 900 N-F191a; 903 N-F191d; 955 N-F203c; 956 N-F203d; 961 N171; 964 N174; 965 N175; 967 N177 (mért: 5601 szónak van magyar sora); 976 N181; 977 N182; 979 N184; 1070 N249; 1071 N250; 1093 N273; 1098 N278; 1127 N307 (mért: 1)

**KU20.1, kiadás után (20):** 172 N-F63b; 447 N18; 509 N25; 547 N32; 812 N92; 813 N93; 815 N95; 816 N96; 817 N97; 823 N115; 824 N-F181a; 846 N-F123hb; 916 N-F196b; 1083 N262; 1108 N288; 1109 N289; 1136 N316 és 1137 N317 (mért: 0 ALVIL-sor); 1165 N-F160b; 1167 N-F152b

**Ellenőrző szám:** 17 + 6 + 15 + 37 + 11 + 57 + 65 + 42 + 20 = **270**; 270 + 267 = **537** a forrásban, 537 besorolva. Kiadás utáni lista: 53 / 53. Tervsorok: 31 / 31. Nyitott okok: 17 / 17. Nyitott PR-ok: 11 / 11.
