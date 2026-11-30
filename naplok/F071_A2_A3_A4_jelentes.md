Mért lelet (2026-11-30, A4): a Thayer hibás szócikkei (páratlan zárójel) 15 → 6 / 5 426; 9 szócikk kézzel javítva (9 B78-sor, `tetel` F0.71), 6 indokkal nem.

# F0.71 — A4: a Thayer 15 maradék páratlan zárójele

Proveniencia: `scope=Thayer | forras=eszkozok/nyersjel_meres.py | ts=2026-11-30`. A javítás az `adat/szotar_hu_javitas.tsv`-ben (B78), a forrás- és a fordítássor változatlan.

Javítva (9 szócikk, 10 B78-sor; a gépi mérés 15 → 6): G0021 sz4 (a „(ῶ,” digitalizálási maradék), G0467 sz4 („(…]” → „[…]”), G2225 sz5 (az üres „()” helyén záró), G2775 sz4 és G4277 sz4 és G4750 sz2 (a görög szó légzőjel-maradéka „(”), G3720 sz2 (az elveszett záró a „πρωϊνός” után: a független ellenőr javítása szerint, nem a „25))” után), G5259 sz7 és G2476 sz2 (két helyen egy felesleges záró csak a fordításban; a G2476-ot a független ellenőr mutatta meg).

Nem javítva, indokkal (6 szócikk): G2758 sz3 (a forrás maga csonkol: „… bővebb kifejtését ebben” — a hiányzó hivatkozást nem töltöm ki); G4551 sz2 és G1967 sz2 (a „)” egy szír szó átírásának betűje: „)rYPS”, „)NYM” — az L8 árva-írásjel-feladat része, B); G1909 sz16 (a forrásban is egy nyitó nélküli „))”, a hiányzó nyitó helye nem eldönthető); G5456 sz4 (az elveszett záró helye nem eldönthető: a „II. 3)” után vagy a szakasz végén; a független ellenőr szerint a korábbi javítás a hivatkozásokat a közbevetésbe vonta, ezért visszavontam); G3788 sz2 (a „επι( (vagy απο()” légzőjel-maradékának javítása a lapgenerátor megjelenítés előtti zárójel-javításával ütközne: „téve))”; külön vizsgálat kell). Kapu: `teszt_nyersjel_meres` plafon Thayer 15 → 6.

# F0.71 — A2: terminológia-egységesítés (v1–v5 sorok)

Mért lelet: a Thayer élő `sz<N>` sorai közül 2 714 hordoz régebbi `terminologia_verzio`-t (v3 50, v4 333, v5 2 331; v6 14 505); a mai teljes terminológiára (az 5. kapu, `forditas_kapuk.ellenoriz_terminologia`, szakaszonként a `thayer_szakaszok.tsv` angol szövegével) **21 sor sérül**, és ezek közül **nincs valódi hiba**: az „e see → l.” 7 sorában az angol *see* ige („you see”); az „etc.” 5 sora angol idézetben (A. V./R. V.-szöveg) áll; a „Sept.” 2 sora Aiszkhülosz *Septem*-ének rövidítése; a „soul” 2 sora, az „accusative” („Tárgyesettel” ragozott alak), a „marginal reading” (R. V.-idézet), a „the Spirit” 3 sora („Isten Szelleme”, „a szellem”) kontextusfüggő és a döntés szerint rendben. Gépi csere tehát nincs mit végezzen; szabály-hiány nem is került elő. **Javaslat az integrátornak:** a `terminologia_verzio` mező történeti jelölés (a fordítás idejének verziója), a sort nem írom át (javítótábla-elv); a verzió-elmaradás mérőszám (ellenoriz.py 14. szabály) olvasandó úgy, hogy a 2 714 régebbi sorból 2 693 (99,2%) tiszta a v6 ellen. A 5 `teljes` pilot-sor (G1941, G1944, G5590, G0282, G4151; v1/üres) a kézi aranyminta-előzmény, nem élő szakasz.

# F0.71 — A3: apróságok a Thayer 4. pontjából

- **Ján 1 Károli-pár (e) 7.:** a 70,9% oka valódi adathiány: a `parok_*.tsv`-ben **34 ÚSZ-versnek nincs egyetlen párja sem** (Ján 16, 2Kor 6, ApCsel 4, Róm 2, Fil 2, Zsid 2, 1Kor 1, Gal 1); a Ján 1-ben a **38–51. vers** (14 vers), továbbá Ján 2:8 és 4:30. Nem versszámozási eltérés. A javítás a Károli–Strong pár-pipeline (f22) újrafuttatása e 34 versre (kis Batch); nem végeztem, jelzem az integrátornak (külön tétel, nem a Thayer-állapot tárgya).
- **Üres `modell` (1 sor):** a G1941 `teljes` kézi pilot-sor; a modellnevet nem találom ki (üres marad, kézi sor).
- **114 TAGNT-Strong külön szócikk nélkül:** a kötetgenerátor feladata (a fő címszóra utal), most adatjavítás nincs.
- **`licencek.tsv` BDB sor DT978→DT966:** már javítva a main-en.

## A független ellenőr (fuggetlen-ellenor) körének ELTÉRÉS-listája és átvezetése
1. G2476 sz2: a „nem javítva” indok hamis volt (az angolban „(41)))”, „(38)))”, a magyarban négy záró) → javítva két sorral. 2. G3720 sz2: a beszúrt záró a „πρωϊνός” után kell → a sor átírva. 3. G5456 sz4 (azonos bizonytalanság, mint a G1909): a javítás visszavonva, a szócikk a forrás állapotában marad. Az indok „légzőjel-maradék” szava (G2775, G4277) nem igazolható — csak az `indok` mezőt érinti, a javítás tartalma helyes.
**Az A2 21 sora (szakasz, kulcs, term):** G5590 sz5 soul; G4151 sz6 the Spirit; G1510 sz22, sz24 see; G1510 sz64 the Spirit; G3778 sz20 see; G3361 sz20 Sept.; G0575 sz27 marginal reading; G2443 sz21 etc.; G1492 sz2, sz13, sz15 see; G4198 sz4 etc.; G2476 sz14 etc.; G4561 sz4 Sept.; G4396 sz12 the Spirit; G0165 sz8 etc.; G2288 sz4 soul; G5457 sz4 see; G3398 sz8 etc.; G2596 sz11 accusative. Parancs: az 5. kapu (`forditas_kapuk.ellenoriz_terminologia`) a `thayer_szakaszok.tsv` angol szövegével és a `forditasok.tsv` magyar sorával.
Új mérés: Thayer hibás szócikk 6 / 5 426 (G1909, G1967, G2758, G3788, G4551, G5456).
