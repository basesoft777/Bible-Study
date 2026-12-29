# F241: a számkiosztó robot a próza-ujjlenyomatokat is frissíti (2026-12-29)

**Mért lelet:** 43/43 ujjlenyomat — a 2026-12-28-i számkiosztás újrajátszásakor a robot által írt `adat/proza_forras.tsv` bájtra azonos a kézi javításéval (`16e442f1a`).

*Gazda: claude-opus-5-6; kódolás: `kodolo-sonnet` (Sonnet 5.6). Lap nem generálódott, a VPS gépsora nem volt használva.*

**A szabály.** Az `eszkozok/szamkiosztas.py --ir` egy hash-t csak akkor ír át, ha a sor a csere előtt friss volt (az E41 saját számítása szerint), és a hash-elt forrássorok a csere után pontosan a régi sorok számcserélt alakjai. Minden más elavulás piros marad, és `FIGYELMEZTETES` sort kap. Az E41 szabálya nem változott: a `proza_allitas.py`-ban a `hash` viselkedésazonosan ketté lett bontva (`darabok` + `hash`).

**Mérés** (a `3e0fa9e8a` fej ideiglenes másolatán, a teljes, 861 soros táblával):

| Eset | Csere előtt | Frissített | Eltérés a kézi táblától |
|---|---|---|---|
| csak számcsere | 861 friss, 0 hiba | 43 | 0 sor |
| számcsere, és egy `adat/jeloltek.tsv`-sor (HAMART-001, 2Kir 17:22-23) szövege is megváltozott | 5 elavult | 38 | 5 sor: a megváltozott sorra épülők, a régi hash-sel, mind figyelmeztetve |

Proveniencia: scope=proza_forras.tsv teljes tábla a 3e0fa9e8a fejen | forras=`szamkiosztas.py --ir --gyoker <másolat>`, `diff` a 16e442f1a táblájával | ts=2026-12-29.

**Teszt:** `eszkozok/teszt_szamkiosztas_ujjlenyomat.py`, 10 eset, a CI „Szabaly-tesztek (2/2)” lépésében (K30). Mutációs próba: a „friss volt előtte” feltétel nélkül a b) eset bukik, a sorok összevetése nélkül a c) eset.

**Workflow:** a `feladatok.yml` nem változott. A `git add -u` a követett `adat/proza_forras.tsv`-t is felveszi, a robot jogosultsága ugyanaz.

**Korlát:** a frissítés csak a számcserére szól. Ha a futás egy későbbi lépése (generált nézet, brief-lezárás) írna át próza-forrást, az piros maradna; a 2026-12-28-i futásban ilyen nem volt.
