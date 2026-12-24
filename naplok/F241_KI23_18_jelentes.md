# F241 KI23.18 — C1: a BDB maradékának beolvasztó-kódja: jelentés

**Mért lelet:** a `jel_valtozasok.tsv` (C ág, ad8756879) 17 745 sorából az üres mintatáblával 0 megy be; csoportonkénti vak mintát feltételezve 17 582 megy be, 163 nem (151 I1 és 4 J1 nem rövidítőjel-sor, 8 G1 a jelet a szó belsejébe tenné); a 14 488 nyitott sorból egy sem megy be.

*Gazda: claude-sonnet-5-6 (kódoló alügynök). Alap: a szerkesztő, 2026-12-24: „Igen, induljon a három szál, a négy ág is feltölthető”; alapcommit 43711bf17.*

## Mi készült (`eszkozok/beolvaszto/`)
1. **`ALAKI::rovidites_jel`** (KI23_7 4. pont): a C ág `jelek.py` szabályának másolata; G0–G3, csak címszó- vagy Jahve-tanúval (DT445); X1, X2, X11 (két elcsúszott jel) és X13 (új: a jel a szó belsejébe kerülne) nem megy be. Csoportonként és táblánként csak akkor lép, ha az `alaki_mintak.tsv`-ben legalább 50 soros, 98%-os vak minta áll naplóval. A tábla üres. (Az ellenőr 9 eltérése utáni szabályok: lent, „Javítókör”.)
2. **`fej_lep`** (3. pont): bármely lánc `szoveg`-írását követi; a kiírás megáll, ha egy írt szakasz `belso_fejek` mezője a végső szövegben nem a jelére mutat.
3. **Visszavonási hash** (KI23_5 utolsó pontja): ha a fordítás a visszavonás előtt a szakaszéval egyezett, és a hash-ét a lánc egyetlen sora sem írta, `ok` = `forras_hash_visszavonas` származtatott sor követi a szakaszt. A rögzített naplók visszajátszása nem változik. A H6307 sz3 (`bdb_pr-28193`) visszavonása írás nélkül kipróbálva ezt a sort adja; adatba nem került.
4. **Versszám-felismerő:** a C ágon kész (`bdb_jel/folt/atvaltas.patch`), nem írtam meg újra; a kódomra ráillik.

Bukó próbák: `test_zd1`, `test_zd2`, `test_zd3` a régi kódon buktak; az X11, az X13 és a G2 próbasora a szűkítés előtt bukott.

## Mérés
- `teszt_beolvaszto.py` 121 teszt és `teszt_minoseg.py` zöld (hat részben, párhuzamosan).
- `utomeres` (bdb_pr, sece, sece_itelet, versszam; Sefaria-archívummal) a régi és az új kódon bájtra azonos, RENDBEN.
- Eldobható klón (D:, törölve): a KI23.5 listája a C ág foltjaival az új kód tetején 9468 sor, 0 elutasított; utána a jel-lista próbája, visszajátszás egyezik, `belso_fejek` baj 0.

## A C ágnak
- `bdb_jel/folt/beolvaszt_belso_fejek.patch`: **nem alkalmazandó**, a 2. tétel váltja. `mero.patch`: tartalma már a gyűjtőágon van. A többi folt (`beolvaszt_egyenkent`, `mert_tanuk`, `atvaltas`, `cimke`) a kódomra ráillik.
- A `jelek.py`-ben is megvan az X13 hibája (8 G1 sor a listában, pl. „׳נַ֫חַלשׂ” típus: a jel a szó belsejébe kerülne): ezek nyitottba teendők.
- A címszót a `fej` sorokból a geresh nélkül olvasom; a `jelek.py` a geresnél megáll, ezért a lánc saját cseréi után a tanú a sorrendtől függhetne.

## Nem futott
Lapgen-teszt, lapgenerálás, teljes push előtti kapu, CI; PR nem nyílt. A `bdb_jel` csere-TSV-je és a H6307 visszavonása nincs beírva.

## Javítókör: a független ellenőr 9 eltérése (kapitányi döntésekkel)

**Mért lelet:** a 9 eltérés mindegyikére van próba (`test_ze1`–`test_ze9`); mind a 9 bukik az 1fe0d343b kódján (viselkedésen) és zöld az újon.

*Gazda: claude-sonnet-5-6 (kódoló alügynök). Alap: a szerkesztő, 2026-12-24: „Rendben, folytasd a kiadás előkészítését”.*

| # | Döntés | Megvalósítás | Próba |
|---|---|---|---|
| 1 | G0 soronkénti ítélet | új `alaki_iteletek.tsv` (ma üres); pontosan egy egyező `igazolt` sor, amelyet a megnevezett napló tartalmaz | `test_ze1` |
| 2 | Jahve külön csoport | `JAHVE` kód, saját mintasor; a G1–G3 mintája nem engedi be és fordítva; G0 helyzetben a G0 szabálya | `test_ze2` |
| 3 | X1/X2/X11/X13 a lánc előtti szövegen is | az alapszöveg besorolása a geres sorszáma szerint; eltérő gereszámnál, ha az alapban van tiltott hely, a cella egy helye sem írható | `test_ze3` |
| 4 | fej-jel | érintett jel többször áll: megállás a hely megnevezésével; a változatlan részen álló jel eltolódik; visszavonás a csere előtti értéket állítja vissza, a visszaállító sor nélküli napló utómérése bukik | `test_ze4` |
| 5 | mintakapu | számhatáros arány; a csoport, a nyelv és az arány egy naplósorban; bármely hibás vagy bukó mintasor megállít | `test_ze5` |
| 6 | kettőzött geres | `_R_LAP` nem illeszkedik, ha a betű után geres áll | `test_ze6` |
| 7 | címszó-tanú | csak Strong-lemma és `jelolo` = fej sor | `test_ze7` |
| 8 | tanú visszavonása | a visszavonás megáll, megnevezi a függő sorokat; a többi lánc naplóit is nézi | `test_ze8` |
| 9 | DT445 | a tanúszöveg és a README | `test_ze9` |

## A 7. tétel mérése (a mai BDB-táblákon, csak olvasva)
39 hely veszti el a tanúját (angol 19: G1 9, G2 4, G3 6; magyar 20: G1 9, G2 4, G3 7). Strong szerint: H5666 (angol 7, magyar 7), H5920 (4, 4), H2011 (2, 2), H0953, H4522, H6223, H7336, H7708, H9004, H9005 (mindkét nyelven 1–1), H6435 (magyar 1). Tanús helyek az új szabállyal (angol / magyar): G0 27 / 33, G1 5075 / 5628, G2 1213 / 1320, G3 1123 / 1237, JAHVE 2101 / 2365. Ezek a tanús helyek; beírásukhoz továbbra is minta, ill. ítélet kell.

## Viselkedésváltozás, amelyet a kapitánynak tudnia kell
- `test_zd3` két sora módosult a döntéseknek megfelelően: a bukó mintasor (49/49, 48/50) most kilépés 2 (korábban 1), az X11 próbasor JAHVE mintát is kap; a tesztrepó mérési naplója a csoportot és a nyelvet is megnevezi. Teszt nem lazult.
- A 4. tételnél a cserén kívüli vagy a csere változatlan elején/végén álló jel a helyére tolódik, akkor is, ha többször áll (ott nincs kétértelműség).
- A `szabaly` tanúmezőben a C szál listája a döntésszám helyén még a régi helyőrzős szöveget használja; a kód csak a DT445-öst adja (a csere `tanuk` mezője `ALAKI::rovidites_jel`, ezért beadott sort ez nem érint).

## Korlátok
- A C ág 17 745 soros listájának fenti számait (17 582 be / 163 nem) a javítás után nem mértem újra: a JAHVE, a G0-ítélet, a lánc előtti tiltás és a címszó-szűkítés csökkentheti.
- A lánc előtti szöveg a lánc alapcommitja. Ha egy másik lánc javítása már az alapban van, a tiltás azt nem látja.
- A `alaki_mintak.tsv` csak bővül, és egy bukó sor megállít: hibásan felvett sort csak a kapitány döntésével lehet kivenni.

## Nem futott
Lapgen-teszt, lapgenerálás, teljes push előtti kapu. Adattábla nem íródott.
