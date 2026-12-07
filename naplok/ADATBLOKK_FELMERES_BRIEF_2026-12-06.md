# Átadó + brief — a teljes plusz felmérése a 82 adatkártyán, a tervezőtábla bővítésével (2026-12-06)

Indító: a plusz-felmérés sessionje (worktree gallant-pare-7fc426), kontextus-plafon fölött, ezért új session.

## A szerkesztő szavai (szó szerint, sorrendben)
- „ez az összes plusz: vizsgáld meg az összes elérhető adat blokkot”
- „az adatblokkok szerintem megvannak egy artifactban”
- „de ezzel növekedne az adatblokk lista is?”
- „Igen, új sessionben, bővítéssel”

## Mi van meg
- Plusz-dokumentum (Claude Doc): https://claude.ai/artifact/2FUyEe2EPHBdjUN1VWnnqe — rev 13. Docs connector: ref node `ba96333b-ebdc`, engine `prose`, container `{"kind":"project","id":"0a1ec9ce-151b-490a-b087-972f8474e731"}`. Szerkezete a #900-at (`naplok/BDB_KIADVANY_TOBBLET_2026-11-30.md`) követi: 1. versenytárs-térkép, 2. többlet T1–T9, 3. kötetek, 4. vers–jelentéspont tábla, 5. gyenge pont, 6. kirakat, 7. javítási terv (+ „Hová jutunk”), 8. rangsor, 9. nem mért.
- Napló: `naplok/PLUSZ_FELMERES_HEBER_GOROG_2026-12-06.md` (#1055, #1057 merge-elve; #1060 nyitott: „Hová jutunk” számok). Szkriptek: `naplok/plusz_felmeres_2026-12-06/*.py`.
- **Blokk-tervezőtábla** (artifact, a szerkesztőé): https://claude.ai/artifact/TLL6q6XUeSRyLis2Qu1r9o, slug `d5408205-4f10-48c2-9b77-f76f1cd8d8c2`, fájlok `index.html` + `kartyak.json` (122 kártya: vers 41, szo_h 21, szo_g 16, kereses 4, lexikon 40 = HAMART-lap fejezetei → **82 adatkártya**). Mezők: id, tipus, oszlop, mai_hely, cim_hu, cim_en, forras, jelleg, tablak, minta, hu_pct, hu_megj, licenc, b, hu_allapot, hu_ok, en_lathato, en_ok, jog, kerdes. Állapot: 2026-11-23 — a `hu_pct` több helyen elavult (pl. Thayer-szócikk 6,5%, azóta teljes): élő lekérdezéssel frissítendő, nem átvenni.

## A mérce (a T1–T9-é; a szerkesztőnek így magyaráztam)
Kártyánként öt sor: (1) mit kap az olvasó, egy olvasói mondat; (2) mennyi van belőle számmal, héber/görög külön (lefedés %, ahol mérhető pontosság) — élő lekérdezés; (3) megkülönböztet-e: megvan-e máshol (angolul ingyen web, magyarul, kötet, szoftver) — igen/részben/nem + indok, webes összevetéssel; (4) megjeleníthető-e: licenc, réteg (ingyenes/előfizetői) — a kártyából, a `adat/licencek.tsv`-vel egyeztetve; (5) munka, ha nincs kész: session-óra ×1,7, USD ×1,7. Rangsor: érték 1–3 (mit ad a ma ingyen elérhetőhöz képest) és kész adat. Fontos: a mi többletünk **lexikon-mélységű**, nem szótári (a szerkesztő javítása: a glosszás olvasói szótár és a magyar szótár nem mélyebb versenytárs, csak elérhetőbb).

## A bővítés (kártya nélküli adat; csak nevek alapján, kártyán `grep`-pel ellenőrizve)
- Szövegváltozat: `konkordancia/TAGNT_valtozatok.tsv`, `SBLGNT_apparatus.tsv` (= T9) — nincs kártya.
- Targum (`Targum_PD`), Vulgata (`Vulgata`), Glossa Ordinaria (`Glossa`): csak a HAMART-lap szövegében, adatblokként nem.
- Egyházatyák és rabbinikus index (`Tanu_atyak_index`, `Tanu_atyak_mu`, `Tanu_rabbinikus_index`) — nincs.
- OpenBible-kereszthivatkozás (`adat/datasetek.tsv`: openbible_crossrefs), Chain Lineage — nincs.
- A versre érvényes jelentéspont (`bdb_vers_jelentes`, `thayer_vers_jelentes`) csak a szócikk-kártyák `tablak` mezőjében: önálló vers-blokk kell, a forrás jelölésével („a szótár idézi” / „gépi besorolás” / „közelítő”); a nyelvtani szavak megjelenése (`szo.nyelvtani` ma csak szűrés).
- A teljes kör: vesd össze az `adat/datasetek.tsv` és a `konkordancia/*.tsv` listáját a kártyák `tablak` mezőjével; a fenti lista nem teljes körű.

## Számok, amelyekre építhetsz (2026-12-06, a naplóból)
Héber minden szó 49,8%, ritka <50 94,4%; görög 47,5%, ritka 94,9%; csak szabállyal 64,1% / 84,8%; Károli-pár 95,9% / 95,3%; LXX 78,6%, héber háttér 91,4%; szövegváltozat 11 777 sor; BDB vak 94,0%, Thayer vak 98,0%.
