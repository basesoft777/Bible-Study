# A plusz-felmérés javítási terve — állás 2026-12-13 (a plusz-felmérés sessionje, worktree gallant-pare-7fc426)

## Hol van
- Dokumentum (Claude Doc): https://claude.ai/artifact/2FUyEe2EPHBdjUN1VWnnqe — rev 20. Docs connector: ref node `ba96333b-ebdc`, engine `prose`, container `{"kind":"project","id":"0a1ec9ce-151b-490a-b087-972f8474e731"}`. A 7. pont: „Hová jutunk” tábla, 1–5. lépés, 7.1 (leggyakoribb héber szavak szabálya), 7.2 (6–12. lépés); 8. / 8.1 rangsor; 2.3 szónézet pluszja (SZ1–SZ8); 6.4 szónézet-példa.
- Naplók (main): `naplok/PLUSZ_FELMERES_HEBER_GOROG_2026-12-06.md` (3–4. pont: H1–H3, G1–G4 árral, haszonnal, kockázattal; 7. pont; „Hová jutunk”; szónézet-példa), szkriptek `naplok/plusz_felmeres_2026-12-06/` (`plusz_meres2.py`: `HFUNK` 16, `GFUNK` 28 nyelvtani Strong; `szonezet_pelda.py`); `naplok/PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md` (82 adatkártya, 11 új kártya; `szo.nyelvtani` 126 Strong: 61 H, 65 G). PR-ok: #1055, #1057, #1060, #1062, #1065 (#1065 állapotát nézd meg).
- Átadó: `PLUSZ_FELMERES_ATADO_2026-12-06.md` (ugyanebben a mappában).

## Mért végállapot egy mércén (a szócikkel bíró szavak hány %-a kap vershez illő jelentést, vagy — nyelvtani szónál — szerepet)
| Állapot | Héber | Görög | Ár |
|---|---|---|---|
| Ma | 49,8% | 47,5% | — |
| Csak szabállyal (nyelvtani szavak külön) | 64,1% | 84,8% | 0 USD, kb. 2,6 óra ×1,7 |
| Gépi besorolással (próba után) | kb. 94–96% [becslés] | kb. 97% [becslés] | próba 1–2 USD; teljes H 90–100, G 20–30 USD |
A 64,1 / 84,8 csak a nyelvtani szavaké ((137 783 + 46 506) / 287 485; (54 269 + 63 999) / 139 532). A YHWH-fordulatok („Seregek Ura”) és a *wayhî* („és lőn”), a *bēn*-szerkezetek szabálya e fölé jön, **nem mérve**.

## Mi történt 2026-12-12-én
- A szerkesztő (szó szerint): „F241-D20 Thayer- és BDB-javítókör okonként sessionnak küldd el végesse el a sessonjében ez a szakaszt: Csak szabállyal (nyelvtani szavak külön; a YHWH-fordulatok, mint a „Seregek Ura”; az „és lőn” alak)	0 USD, kb. 2,6 óra	héber 49,8 → 64,1%, görög 47,5 → 84,8%” — elküldve a `local_280eb5df…` sessionnek (megkapta). Nyitott definíciós kérdés: a nyelvtani lista 16 + 28 (plusz-mérés) vagy 126 (adatblokk-kártya) Strong; határeset *kōl*, *lōʾ* — a szerkesztőé.
- A görög rövid magyar jelentés (N177) **kész**: #1111, 5 332 sor, 2026-12-08; a dokumentum öt elavult „hiányzik” helye javítva (rev 20).
- A BDB/Thayer-maradék (#998 szövegjavítás, 12-03-án megállítva) a #1171-gyel bekerült (tartalmát nem ellenőriztem). Ez **nem** a jelentéspont-besorolás: az sosem indult (a #900 3.2; a `naplok/BDB_KIADVANY_ALLAPOT.md` 8. nyitott döntése: „A kötethez nem; a kirakat építésekor 1–2 USD-s próba”). A 12-03-i megállítás oka („azt gondoltam a batch keretet fogysztja majd nem a hetit”) a gépi besorolásra is áll: előtte el kell dönteni a keretet.

## Ami vár (mind 0 USD, ×1,7; a main-en 12-06 óta egyiknek sincs nyoma, git log-gal nézve)
1. Szövegváltozat-blokk: 2 857 Károli-szó TR-olvasaton, 1 580 ÚSZ-vers (19,9%) — kb. 5 óra; 3-as érték.
2. Nyelvtani szavak megjelenése a versben — kb. 2,5 óra (a szabályos lépés látható része).
3. Szócikk nélküli szavak: héber 8 327 (*ʿal* 5 774, *zeh*, *qōdeš*, *māqôm*; N281), kézi igazolás 3,4 óra; görög 114 Strong (με → ἐγώ) 1,7 óra.
4. Görög igealak magyarul: `konkordancia/Macula_gorog.tsv` (275 520 sor) betöltése + feloldás — kb. 5 óra.
5. Szónézet-kiegészítés: a BDB idézett alakja a Károli szavával (`t.bdb_karoli`, 62 526 sor) 1,7 óra; szókapcsolatok (571 936 Strong-pár) 2,5 óra.
6. Septuaginta-többlet: 106 jelölt (`konkordancia/LXX_tobblet_szakaszok.tsv`) — 2,5 óra.
7. Ókori fordítások és értelmezők (lexikonlap réteg): Targum 2,5, Vulgata 1,7, Glossa 1,7, egyházatyák 5, rabbinikus 4 óra.
A szerkesztőnél: a fizetős fordítások (Nave 25 USD; SDBH/SDGNT ≤ 85 / 44; UBS ≤ 165 / 118); a gépi besorolás pénze és kerete; az új blokkok rétege (ingyenes / előfizetői).
