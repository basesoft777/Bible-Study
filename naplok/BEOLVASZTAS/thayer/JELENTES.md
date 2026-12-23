# 241 KI23.4 — a Thayer-javítás előkészítése (2026-12-23)

**Mért lelet:** 3093 magyar és 313 angol csere áll a teljes változáslistán; ebből 2066 magyar és 159 angol írható ma tanúkapun át, 875 szakasz szövege viszont ezután is eltérne a mai cikktől, tehát a „futó javító lépés 0” mérce új döntések nélkül nem érhető el.

`scope=F241-KI23.4 előkészítés, másolaton | forras=naplok/BEOLVASZTAS/thayer/{valtozaslista,osz_szamozas,vak_kiertekel}.py (adat: bf3ead404; a gyűjtőág eefb2e1ae fején a Thayer-sorok bájtra azonosak) | ts=2026-12-23`

Adattábla nem változott. A 0. pont rendben: a KI23.9 ága (`5fda403e8`) egyetlen Thayer-sort sem változtat, az `adat/forditasok.tsv`-ben sem.

## 1. A terv számai
| Tétel | Várt | Mért |
|---|---|---|
| angol beszúrás | 15 | 15 |
| kézi javítósor (B78) | 708 | 708 (401 `[ET]`, 151 kiesett igehely, 101 zárójel, 18 héber betű, 37 egyéb) |
| Filemon-hely | 134 | 134, de 1 hamis (4. pont) |
| kiesett igehely | 66 + 85 | 66 + 85 |
| hamis „:1” versszám | 13 + 2 | 13 + 2 |
| téves ókori név + téves idézet a mai cikkben | 8 + 2 | 8 + 2, és 6 új (4. pont) |
| eltérő szakasz | 1932 + 114 | 1932 + 114 = 2046 (1916 más szövegű, 130 a cikkből hiányzik) |
| a mai cserék száma | 3866 | 3866 |

Listán kívüli változás: 0.

## 2. A változáslista (`valtozaslista.tsv`), magyar
| Osztály | Sor | Írható | Nem írható, ok |
|---|---|---|---|
| idézőjel (alaki) | 897 | 854 | 43: megváltoztatná a glosszát |
| névalak (alaki) | 636 | 635 | 1 függő sor |
| `[ET]` (alaki) | 401 | 401 | |
| zárójel-szóköz (alaki) | 4 | 4 | |
| Filemon | 134 | 128 | 5: a szó nincs mindkét tanúnál; 1 hamis |
| versszám | 13 | 13 | |
| pótlás a jelzőből | 66 | 18 | 42 döntésre, 6 nem dönthető el |
| „[…]” jel | 85 | 0 | 85: a látszó szöveg jóváhagyása |
| árva „>” törlése | 342 | 0 | nincs tanú |
| héber szórend | 316 | 0 | egy tanúcsalád vagy nincs tanú |
| zárójel (B78) | 101 | 10 | 91: nincs két tanú |
| héber betű (B78) | 18 | 3 | 15 |
| egyéb (B78) | 37 | 0 | 37 |
| kétséges név | 43 | 0 | 43 |

Angol: 128 Filemon, 13 versszám, 18 pótlás írható; a 15 beszúrás nyitott (tanú nélkül), 82 „[…]” döntésre, 3-nak nincs egyértelmű angol párja.

- **Kieső jelek:** `kieso_jelek.tsv`. **Kieső hivatkozás:** 1 (G1944, „3:12 (… 3:13)” → „3:12–13”), megváltozott 150, új 66 (`kieso_hivatkozasok.tsv`).
- **Elavuló hash:** 242 sort a beolvasztó magától követ, 14 már az új; 12 elavul: 11 eleve elavult állapotú, 1 élő: G4151 6. szakasz.
- **Glossza a mai cikkhez képest:** az írható sorokkal 28 eltérés: 18 csak idézőjel-alak, 8 eltűnik (a nem írható zárójelsorok miatt), 1 új, 1 rövidül. Minden sorral, a 43 idézőjelcsere nélkül: 19 (18 csak jel, 1 rövidül). A mérce (0) a szavakra így teljesíthető, a jelalakra nem.

## 3. Vak minta (hat Opus-ítélő, `vak/`; az osztályt és a gépi választ nem látták)
| Csoport | Minta | Az új a jobb |
|---|---|---|
| Filemon, magyar, **teljes sokaság** | 134 | 133 (99,2%) |
| héber szórend, **teljes sokaság** | 316 | 311 (98,4%) |
| `[ET]`, árva „>”, zárójel (B78), „[…]”, pótlás | 50–50 | 100% |
| héber betű 18, versszám 13, beszúrás 15, zárójel-szóköz 4 | mind | 100% |
| kétséges név | 43 | 42 (1: Platón *Szophista*) |
| névalak | 50 | 47; 3 „egyforma” (Aelianus/Ailianosz), hibás 0 |
| idézőjel | 50 | 46; 2 „egyforma”, 2-nél a szomszéd idézet párja régi jelben marad |
| egyéb (B78) | 37 | 34; G1188 és G1105 rossz csere, G4750 mindkét alakja hibás |

- **A régi alak hibás-e:** az idézőjelnél 46-ból csak 11, a névalaknál 47-ből 20 esetben: ezek egységesítések, nem hibajavítások.
- **A 66 jelző-javaslat:** 60 igazolt, 6 nem dönthető el, hamis 0. Fajtánként: görög kifejezés után 18/18, puszta hivatkozás után 12/13, megjegyzés után 30/35. A kapitány 98%-os szabályával 18 írható.
- **Korlát:** két ítélő fájllistát kért a `vak/` mappáról (neveket látott, tartalmat nem). A nyomtatott Thayert senki nem látta. A pótlásnál a minta a régi („, ;”) alakhoz mér, ezért a pótlás helyességét csak a 66-os ítélet igazolja.

## 4. Új leletek
1. **Hamis Filemon:** G1487, 55. szakasz: a szöveg az εἴτε-ről szól (Fil 1:18), a tábla Filemonnak veszi, mert a címszó (εἰ) ott is áll. A tanúkapu ezt átengedte; a listában most nyitott. A hiba az `adat/thayer_vers_jelentes.tsv`-ben ma is él.
2. **Platón *A szofista* helyett Szophoklész:** G0823, G1243, G1365, G1624. Az LSJ mind a négy lapszámot „Pl. Sph.”-ként adja. Az angol forrásban is „Sophocles” áll. A mai cikk is így írja.
3. **Még két hamis hely a mai normalizálóból:** G5288 (modern műcím: „Index graecit. Demosthenes”), G4264 („Szophoklész-tól”).
4. **A 15 beszúrás szövege összetapad** („πρωιearly”, „νοι1Co”), és a görög szó vége csonka (πρωΐ, νοΐ). Beíráskor szóköz kell; a csonka betű külön tétel.
5. **Maradó hibák jó csere mellett** (12 héber pontozás vagy betű, pl. Zsolt 33:20 הכה → חכה): a `valasz_4.tsv`, `valasz_5.tsv` `jobb_hibatlan=nem` sorai.

## 5. A Thayer ószövetségi versszámozása (csak mérés)
- **5719 ószövetségi hivatkozás; 952 áll olyan versen, ahol a számozások eltérnek.** Ezekből 422 a Septuaginta számát adja, 197 nem dönthető el, a többi héber, angol vagy egybeeső szám.
- **Eltérés a Károlitól:** 485 biztos, 164 kétes. Jelöletlen: 470 biztos és 164 kétes.
- **Az olvasó ma 477 helyen másik versre visz** (476 biztos). Példa: G5207 „Zsolt 28:1” a 28. zsoltárra mutat, a Thayer a Károli 29:1-et idézi. További 192 helyen a cél nem dönthető el.
- **Az ok:** a `vers_jelentes.py` a Thayer számát átváltás nélkül veszi Károli-számnak.
- **Második olvasóhiba:** a „, 3Móz 13:17” 3-asát a `blokkok.py:2478` folytatásversnek olvassa, és a következő hivatkozást elnyeli: 556 hely az egész Thayerben, ebből 147 ószövetségi. Egysoros javítással 555 visszajön.
- **Küszöbös cikkek:** látszó eltérő szám: HAMART-001 1 (G5356, Zsolt 102:4 → 103:4), ANTROP-001 2 (G4151, Zsolt 50:13 → 51:13, 105:33 → 106:33), ISTENTISZT-001 0 biztos, 3 kétes (G1941, Zsolt 3:2, 6:2, 7:2); ALVIL-001 0; a két TEREMT-cikkben nincs Thayer-szócikk. Rossz versre kötött példahely: 0.
- **Átváltás a D80 mintájára:** megoldható, a Thayer szövege nem változik. 551 `karoli_vers` változna: 485 biztos, 66 a zsoltárszabályból (Zsolt 10–146 Septuaginta-számozású: 316/321 = 98,4%, de csak a zárójeles kettős számok nélkül; velük 93,4%). A 192 kétes olvasói helyből 69 dől el, 123 kétes marad; a Jeremiás-szabály 80,6%, ezért nem használható.
- **Minta a zsoltárokon kívül:** 136 biztos téves helyből 40, mind jó (egy olvasó, nem vak). A kapitány 9 zsoltárhelye és a gazda 8 vegyes helye szintén jó.
- **Hova való:** a KI23.4-be. Ott írható a `thayer_vers_jelentes.tsv`, a `thayer_jelolt/`, a `lapgen/` és az `olvaso_szerver/`; a KI23.7 az első kettőt nem írhatja.

## 6. Kérdések
**A szerkesztőnek:**
1. **Maradhatnak a Thayer már élő javításai két tanú nélkül, ha a vak minta legalább 98%-uknál jónak találta őket?** (A BDB-nél ezt a D76 engedte.) Javaslat: igen, a héber szórend 311 jónak ítélt sorára, az árva „>” 342, a zárójel 91, a héber betű 15, az egyéb 34 és a kétséges név jónak ítélt soraira, valamint a 15 angol beszúrásra. Nem kerül be a rossznak vagy eldönthetetlennek ítélt sor. „Nem” esetén ezek a cikkből eltűnnek, vagy a futó javítóréteg marad.
2. **Jó így a hiány jele és a magyarázata?** A helyen „[…]”, a szócikk végén egyszer: „A […] helyen a forrásszövegből kiesett egy igehely.” Javaslat: igen.
3. **Javítsuk most, a kiadás előtt a Thayer zsoltárszámait is?** A szöveg nem változna; a cikk a Károli-számot írná, mellette a Septuagintáét, az olvasó a jó versre vinne. Javaslat: igen, a KI23.4 külön lépéseként; a kétes helyeken nincs átváltás és nincs link.
4. **Írhatunk Platón *A szofista* című művére javított utalást a négy Szophoklész-helyen?** Egy tanú (LSJ) igazolja, az angol forrás is téves. Javaslat: igen, ezen a négy helyen.

**A kapitánynak:**
5. **A 66 pótlásból** a „nem dönthető el” hibának számít-e a 98%-os szabályban? Javaslat: nem; ekkor a 60 igazolt sor írható (hamis egy sem volt), a 6 eldönthetetlen „[…]” jelet kap. Szigorúan 18 írható, 48 kap jelet.
6. **Glossza:** a 43 idézőjelcsere megváltoztatná 34 szakasz glosszáját, ezért maradjon ki név szerint. A 18 csak jelalakban eltérő glossza ne számítson változásnak. Javaslat: mindkettő igen.
7. **A második olvasóhiba** (elnyelt hivatkozás) a KI23.4-ben javuljon-e, külön commitban? Javaslat: igen, független a 3. kérdéstől.
8. **A két nyitott hamis versszám** (G2007, G2409) „[…]” jelet nem kap, mert ott nem hiány van, hanem téves szám. Javaslat: név szerint nyitva.
