---
feladat: 259
cim: A csak döntésfájlt érintő push ne álljon a gép sorába (a B51 lapbemenet szűkítése)
kod: B51_DOKU_PUSH
tipus: feladat
fazis: folyamat
modell: opus
sav: SYSTEMS
munka: folyamat
allapot: lezarva
lezarva_osszegzes: kiváltja az F272 (DONTESFAJL_KAPU, PR #1075): a döntésfájl tartalma szerint döntő lapgen-kapu; a csak helyőrző-döntést hozó doku-push sor és lapgen-tesztsor nélkül megy (a szerkesztő, 2026-12-07: „Igen, készüljön”)
alap: PR #1002 merge-e után
merce_vakfolt: a sor nélküli út csak a push idejét rövidíti, azt nem méri, hogy a lap a kihagyott döntéssorokból valóban nem olvas
szerkeszto_szava: „Kell megoldás hogy javaslat , feladat ne essen ki” (2026-12-03, chat, az integrátoron át)
ad: a csak `dontesek/uj/*.md`-t érintő doku-push sor nélkül megy (az F252 mérése szerint 100 PR-ból 3), mert a B51 lapbemenet csak azt olvassa, amiből a lapra dátum kerül
kovetkezo: "Te: tartalmi kérdés, a lap bemenetét érinti, ezért az indításáról a szerkesztő vagy az integrátor dönt; ha indul, brief kell az ANTROP-001 próbalap után (PR #1002 merge-e); forrás: az integrátori átadó „a próbalap utánra” listája, F255"
olvas: [eszkozok/push_elott.py, adat/lapgen_bemenetek.tsv, naplok/F252_jelentes.md]
ir: [eszkozok/push_elott.py]
---

# F259_B51_DOKU_PUSH_BRIEF — csonk

*FELADATOK #259 · csonk-brief: nem végrehajtható, csak a feladat fejlécét hordozza; 2026-12-03; az F255 vette fel az integrátori átadó „a próbalap utánra” listájáról, hogy a tétel a feladatcsatornán legyen, ne átadó-sorként.*

- **Mit ad, ha kész:** a csak `dontesek/uj/*.md`-t érintő doku-push sor nélkül megy (az F252 mérése szerint 100 PR-ból 3), mert a B51 lapbemenet csak azt olvassa, amiből a lapra dátum kerül.
- **Háttér:** Forrás: `naplok/F252_jelentes.md` 18. és 38. sora. Az integrátor döntése (2026-12-03): „most nem; a próbalap utánra feljegyezve”; az ok: kis haszon, a lap bemenetét védő kapuhoz nyúlna, és a próbalapig a folyamatbővítés szünetel (DT1004, DT1023). A javasolt út: a B51 csak a `DONTESEK.md` számozott sorait olvassa.
- **Következő lépés:** brief kell az ANTROP-001 próbalap után.

A valódi briefet a `/befogad` csonk-kitöltése váltja fel, ugyanezen a számon és néven.
