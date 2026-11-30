Mért lelet (2026-11-30, A4): a Thayer hibás szócikkei (páratlan zárójel) 15 → 6 / 5 426; 9 szócikk kézzel javítva (9 B78-sor, `tetel` F0.71), 6 indokkal nem.

# F0.71 — A4: a Thayer 15 maradék páratlan zárójele

Proveniencia: `scope=Thayer | forras=eszkozok/nyersjel_meres.py | ts=2026-11-30`. A javítás az `adat/szotar_hu_javitas.tsv`-ben (B78), a forrás- és a fordítássor változatlan.

Javítva (9 szócikk; a gépi mérés 15 → 6): G0021 sz4 (a „(ῶ,” digitalizálási maradék), G0467 sz4 („(…]” → „[…]”), G2225 sz5 (az üres „()” helyén záró), G2775 sz4 és G4277 sz4 és G4750 sz2 (a görög szó légzőjel-maradéka „(”), G3720 sz2 (elveszett záró), G5259 sz7 (egy felesleges záró csak a fordításban), G5456 sz4 (elveszett záró).

Nem javítva, indokkal (6 szócikk): G2758 sz3 (a forrás maga csonkol: „… bővebb kifejtését ebben” — a hiányzó hivatkozást nem töltöm ki); G4551 sz2 és G1967 sz2 (a „)” egy szír szó átírásának betűje: „)rYPS”, „)NYM” — az L8 árva-írásjel-feladat része, B); G1909 sz16 (a forrásban is egy nyitó nélküli „))”, a hiányzó nyitó helye nem eldönthető); G2476 sz2 (négyes záró-sorozat „(41))))” a forrásban is; az elveszett nyitók helye nem eldönthető); G3788 sz2 (a „επι( (vagy απο()” légzőjel-maradékának javítása a lapgenerátor megjelenítés előtti zárójel-javításával ütközne: „téve))”; külön vizsgálat kell). Kapu: `teszt_nyersjel_meres` plafon Thayer 15 → 6.

# F0.71 — A2: terminológia-egységesítés (v1–v5 sorok)

Mért lelet: a Thayer élő `sz<N>` sorai közül 2 714 hordoz régebbi `terminologia_verzio`-t (v3 50, v4 333, v5 2 331; v6 14 505); a mai teljes terminológiára (az 5. kapu, `forditas_kapuk.ellenoriz_terminologia`, szakaszonként a `thayer_szakaszok.tsv` angol szövegével) **21 sor sérül**, és ezek közül **nincs valódi hiba**: az „e see → l.” 7 sorában az angol *see* ige („you see”); az „etc.” 5 sora angol idézetben (A. V./R. V.-szöveg) áll; a „Sept.” 2 sora Aiszkhülosz *Septem*-ének rövidítése; a „soul” 2 sora, az „accusative” („Tárgyesettel” ragozott alak), a „marginal reading” (R. V.-idézet), a „the Spirit” 3 sora („Isten Szelleme”, „a szellem”) kontextusfüggő és a döntés szerint rendben. Gépi csere tehát nincs mit végezzen; szabály-hiány nem is került elő. **Javaslat az integrátornak:** a `terminologia_verzio` mező történeti jelölés (a fordítás idejének verziója), a sort nem írom át (javítótábla-elv); a verzió-elmaradás mérőszám (ellenoriz.py 14. szabály) olvasandó úgy, hogy a 2 714 régebbi sorból 2 693 (99,2%) tiszta a v6 ellen. A 5 `teljes` pilot-sor (G1941, G1944, G5590, G0282, G4151; v1/üres) a kézi aranyminta-előzmény, nem élő szakasz.

# F0.71 — A3: apróságok a Thayer 4. pontjából

- **Ján 1 Károli-pár (e) 7.:** a 70,9% oka valódi adathiány: a `parok_*.tsv`-ben **34 ÚSZ-versnek nincs egyetlen párja sem** (Ján 16, 2Kor 6, ApCsel 4, Róm 2, Fil 2, Zsid 2, 1Kor 1, Gal 1); a Ján 1-ben a **38–51. vers** (14 vers), továbbá Ján 2:8 és 4:30. Nem versszámozási eltérés. A javítás a Károli–Strong pár-pipeline (f22) újrafuttatása e 34 versre (kis Batch); nem végeztem, jelzem az integrátornak (külön tétel, nem a Thayer-állapot tárgya).
- **Üres `modell` (1 sor):** a G1941 `teljes` kézi pilot-sor; a modellnevet nem találom ki (üres marad, kézi sor).
- **114 TAGNT-Strong külön szócikk nélkül:** a kötetgenerátor feladata (a fő címszóra utal), most adatjavítás nincs.
- **`licencek.tsv` BDB sor DT978→DT966:** már javítva a main-en.
