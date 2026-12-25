**A kapitány döntött (2026-12-25): H6808 sz2 és H6307 sz3 beírható, H8130 sz2 és H5265 sz10 névvel nyitva marad. A H6808 átmegy a kapun; a H6307-nek a mai kapun nincs útja.**

# F241 KI23.7 — a négy nyitott hely (claude-opus-5-6, 2026-12-25)

| Hely | Mai alak | Javasolt alak | Bizonyíték | Mi hiányzott a döntésig |
|---|---|---|---|---|
| H6307 sz3, magyar | „az arab […] földrajz” | „az arab földrajz” | A jelet ugyanaz a commit (`dd1db877a`, F240.L8) írta a magyar és az angol cellába, egyetlen listasorból (`H6307 3 arab glossza`). Az angol párja kapitányi döntéssel hamis. A mondat a jel nélkül teljes: „Arabic geography”. | szó arra, hogy az angol jel visszavonása a magyar párjára is áll |
| H8130 sz2, angol és magyar | „Ethiopic […] hate is );”, „etióp […] gyűlöl )” | „Ethiopic hate is […] );”, „etióp gyűlöl […] )” | Sefaria-BDB (`7dcc27f61c8706c68f3786963b27542b.json`): „Ethiopic hate is ጸልአ: );”: a kiesett szó a „hate is” után áll. | egy tanú van; a jel áthelyezése nem új jel, a zárt egytanús lista alakja nem fedi |
| H6808 sz2, magyar | „arab […] (, ) hajlik, dől” | „arab […] ([…], […]) hajlik, dől” | Sefaria-BDB (`18735900c519ed4c468b526ce6742833.json`): „Arabic صَغَا (و, ى) incline, lean”. Az angol párja ugyanezzel a tanúval a listán van (`kieses_jel.tsv`). | szó arra, hogy a magyar sor az angollal együtt mehet |
| H5265 sz10, angol és magyar | „׳נ י מֵאֵת ׳רוּחַ” | „נ׳ רוּחַ מֵאֵת י׳” | Két tanú: Sefaria-BDB (`69771597677c82432a8242913ece2044.json`): „נ׳ רוּחַ מֵאֵת י׳ Nu 11:31”; TAHOT 4Móz 11:31: „ר֜וּחַ נָסַ֣ע … מֵאֵ֣ת יְהוָ֗ה” (a „מֵאֵת יהוה” sorrendje és a szavak). | a KI23.5 „ellentmondó” ítélete (`szorend_osszes.tsv`): a versben a רוּחַ az ige előtt áll, a BDB idézete az igét hozza előre |

- A H6808 sz2 végén a „compare also );” / „vö. is );” mögül is kiesett egy arab szó (Sefaria: „cf. also صَغِىَ”). Ezt a kieséslista ma nem hordozza.
- A H5265 magyar szövege a szócikk „teljes” cellájában áll, külön szakaszfordítása nincs.
- A négy szó egyike sem áll a négy lapon, és az előfordulás-tábláikban sincs (mérve: `lexikon/*_TUDOMANYOS.md`, `adat/elofordulasok.tsv`, 0 találat).

*Proveniencia: scope=H5265, H6307, H6808, H8130 | forras=próbaklón j5/proba9 adat/bdb_szakaszok.tsv, adat/forditasok.tsv; Sefaria-BDB archívum; TAHOT_kivonat.tsv; git dd1db877a | ts=2026-12-25. A javasolt alakok: manual.*

## A döntés után (szövege: `~/.pardes/briefek/KI23_7_dontesek.md`)
- **H6808 sz2, magyar: beírható, a kapun átmegy.** Próba a KI23.5 előtti táblán: a lista 293 sor, 0 elutasított. A mérés gépi úton nem talált angol párt, ezért a pár név szerint van megadva (`kieses_proba_meres.py` `NEV_SZERINTI_PAR`, egyetlen elem). A mappában álló lista még a 292 soros; a lánc írja újra. A „vö. is );” mögötti szó névvel nyitva.
- **H6307 sz3, magyar: a törlés eldöntve, de nem beírható.** Visszavonható naplósora nincs (a jel a napló alapja előtt került be), cserének nincs elfogadott tanúja: `tanu_nelkul: nincs számító igazolás`. A BDB saját szövege nem számít tanúnak, a Sefaria-archívumban a szócikk nem áll. A szabályos út a kapu bővítése (egyelemű, lenyomattal rögzített lista a visszavont angol jel magyar párjára); ehhez külön döntés kell.
- **H8130 sz2, H5265 sz10: névvel nyitva** (`csere/ki23_7_nyitva.tsv`).
