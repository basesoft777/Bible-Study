# A gyors kapu két bukott lépésének oka (2026-12-25, claude-opus-5-6)

**Mért lelet: a 25 HIBA-sorból 20 a miénk (E9, a vak kérdőívek angol „sense” szava), 5 a gyűjtőágé vagy a hívásé (F244: 1, E56: 3, E16: 1).**

proveniencia: scope=push_elott.py --gyors F244 és E2–E39 lépése, a kapu hívásával egyező kapcsolókkal | forras=WT 85135503d; alap 479c336ca (merge-base origin/main) és e303e18a7 (a gyűjtőág rögzített feje) | ts=2026-12-25

A kapu a commitot méri (`alap..HEAD`), a beírt táblákat nem: a zárólista a klónt előbb visszaállítja a `718006871`-re. A bukás ezért nem a 10 098 cserétől függ. A mért fej óta a `bdb_igehely` hat fájlja változott, a vak kérdőívek nem.

## 1. F244 helyőrző-átírás: a gyűjtőág hibája
- `naplok/F241_KI23_18_jelentes.md` 83. és 128. sora a már kiosztott `DT-F131z` helyőrzőt idézi (DT445). <!-- szamkiosztas-kihagy -->
- A két sor a KI23.18-cal került a gyűjtőágra (`c753ff55a`, `d89f9e39f`). A lépés a mi commitjaink nélkül, az `e303e18a7`-en is bukik; csak a mi diffünkre (`--alap e303e18a7`) zöld.
- Az `--ir` nem jó javítás: másolaton futtatva a 128. sorból „DT445 → DT445” lett, a 83. sor idézete pedig hamis.
- **Javítás (közös fájl, a gyűjtőág gazdájáé):** a két sor végére `<!-- szamkiosztas-kihagy -->`. Szimulálva: 0 átírandó. Az E26 (a CI megfelelője) ma is 0 találat.

## 2. E2–E39: három szabály
| szabály | találat | kié | csak a mi diffünkön |
|---|---|---|---|
| E9 | 20 | **miénk** | 20 |
| E56 | 3 (F1, F3, F6) | gyűjtőág | 1 (F1) |
| E16 | 1 | a hívásé és a gyűjtőágé | 0 |

**E9** („angol sense”): a vak kérdőívek a BDB angol szövegét idézik, idézetjel nélkül. Mappa: `naplok/BEOLVASZTAS/bdb_igehely/vak/`.

| fájl | sor |
|---|---|
| kerdoiv_igehely1.md | 52, 780 |
| kerdoiv_kor2_szorend2.md | 3, 178 |
| kerdoiv_kor2_szorend3.md | 325 |
| kerdoiv_o1.md | 242 |
| kerdoiv_o2.md | 101, 465 |
| kerdoiv_o3.md | 185, 333 |
| kerdoiv_o4.md | 81, 271, 412, 489 |
| kerdoiv_szorend1.md | 206, 402 |
| kerdoiv_szorend2.md | 129, 556 |
| kerdoiv_szorend3.md | 206, 619 |

**Javítás (a mi mappánk):** a 20 sor elé `> ` (blockquote). Az E9 az idézett angol forrásszöveget így kizárja (`eszkozok/ellenorzes/szabalyok.py` 622–624. sor, D11). Másolaton mérve 20 → 0; a szöveg nem változik.

**E56** (lapszintű hibaszám): a mért fej (`a5e02be`) óta a gyűjtőág változtatta a lapbemenetet (F1) és a mérőt (F3, F6: `eszkozok/ki16_szamlalo/adat.py`). A mi commitjaink nélkül mérve is mind a három áll. Javítás: újramérés (`lap_hibaszam.py --generalj`, `--meres`, `--alap-ujramer`), a gyűjtőág gazdájáé; lapot generál, ezért nem futtattam. A táblák beírása után amúgy is újra kell mérni.

**E16** (ellenőrző önmódosítása): a main-hez mért diffben benne van a gyűjtőág `eszkozok/ellenoriz.py` és `szabalyok.py` változása, a PR-cím pedig üres, mert a klón leválasztott fejű és az ágnak nincs PR-je. Javítás: a zárólista `--pr-cim "[ELLENŐRZŐ] …"` kapcsolója. A gyűjtőágra nyíló PR-t nem érinti: a saját diffünkön 0 találat.

## Mi marad a mi javításunk után
A 20 `> ` után az E2–E39 lépés továbbra is piros az E56 miatt, az F244 pedig a gyűjtőág két sora miatt. A teljes kaput a javítással nem futtattam újra.
