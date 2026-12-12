# F241-D20 — THAYER-NEVALAK-ANGOL audit

**Dátum:** 2026-12-11  
**Hatókör:** a 677 angol szerzőnév-jelölt, valamint a négy mérőmotívum saját Strong-listájával vett metszet.  
**Módszer:** fix seed 20261211 szerinti 10 jelöltet vetettem össze a nyers Thayer-forrással és magyar fordítással; a saját-Strong scope 8 jelzéssorát is egyenként összevetettem.

## Eredmény

- A Thayer szerepe a mátrixban 2. („Mélységi szócikk”), kiegészítő háttér. A 677 regex-jelölt nem hibaszám.
- Saját Strong-scope metszet: 8 jelzéssor 7 Strong/szN kulcson: ANTROP G5590/sz10 (Homer), G4151/sz6 (Euripides), G4152/sz7 (Sophocles és Strabo, két jelzés), G5590/sz8 (Aelian); ISTENTISZT G1941/sz5 (Aristophanes), G1941/sz6 (Diodorus); TEREMT G0012/sz2 (Euripides). HAMART esetén 0.
- A tíz véletlen jelöltben a szerzőnevek szerepelnek a nyers forrás idézeteiben és a magyar sorban; más szerző nevét egyik sem állítja. Ugyanezt mind a nyolc saját-scope jelzésnél ellenőriztem.
- Öt scope-jelzés angol névalakja ténylegesen átkerül az előnézetbe hivatkozásként/citátumként: ANTROP G4151 Euripides, G4152 Sophocles és Strabo, G5590 Aelian; TEREMT G0012 Euripides. Az ANTROP G5590 Homer jelzése a bibliográfiai `Lex. Homer` alakra vonatkozik; ISTENTISZT G1941 sz5/sz6 előfordulása nincs a megjelenített részben. A scope jelzésszáma ezért nem azonos a látható előfordulások számával.

## Következtetés

A talált alakok forrás szerinti szerzőhivatkozások, nem téves tartalmi fordítások vagy szeletelési hibák. A kérdés az angol szerzőnevek magyar exonymára cserélése lenne; ehhez általános bibliográfiai/idézési szabály kellene, mert a jelenlegi generátor a forrás fordítási mezőjét követi. Ez a mérés nem bizonyít generátori gyökérhibát. Nem módosítottam fordítást, forrást vagy generátort.

**Bizonyítékkorlát:** 10/677 véletlen minta + 8/8 saját-scope jelzéssor. A teljes 677-es csoport nincs soronként auditálva; hibaarányt nem becsül.

*Proveniencia: scope=THAYER-NEVALAK-ANGOL 10/677 és 8 saját-scope jelzéssor | forrás=nyers Thayer HTML; adat/forditasok.tsv; négy motívum külső előnézete | seed=20261211 | ts=2026-12-11.*
