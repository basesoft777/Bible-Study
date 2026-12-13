# F241-D20 — THAYER-IDEZOJEL-ANGOL audit

**Dátum:** 2026-12-11  
**Hatókör:** a 779 idézőjel-jelölt, valamint a négy mérőmotívum saját Strong-listájával vett metszet.  
**Módszer:** fix seed 20261211 szerinti 10 jelöltet vetettem össze a nyers Thayer-bejegyzéssel és magyar fordítással; külön, teljesen ellenőriztem a 9 saját-Strong metszet kulcsait, valamint a külső előnézetben látható példákat.

## Eredmény

- A Thayer szerepe a mátrixban 2. („Mélységi szócikk”), tehát kiegészítő szótári háttér. A 779-es szám a regex-jelöltek száma, nem bizonyított hiba.
- Saját Strong-scope metszet: 9 jelzéssor 6 Strong/szN kulcson — HAMART G5351 sz2 (2); ANTROP G5590 sz6 (1), G4151 sz6 (1), G4151 sz13 (3), G4152 sz6 (1), G5591 sz4 (1). ISTENTISZT és TEREMT esetén 0. A G4151 sz13-ban három idézőjel-jelzés van: `'norma'`, `'Geist Gottes,'` és `'Isten Szelleme'`.
- A tíz véletlen jelölt mind a négy motívum scope-ján kívül volt. A kilenc scope-beli kulcsot ezért külön ellenőriztem a nyers forrás és a magyar fordítás alapján: az idézőjelhatárok egyeznek, és az előnézetek átveszik az idézőjeleket.
- Példák: HAMART G5351-ben `'elpusztult'`/`'tönkretenni'`, ANTROP G5590-nél `‘Or lives’`, G5591-nél `‘Or natural, Or animal’`, G4151-nél `'szféra'` és `'Geist Gottes,' 'Isten Szelleme'`. Ezek a nyers Thayer idézetjelölését követik; a mérő angol aposztróf idézőjeleket jelöl meg magyar tipográfiai jel helyett.

## Következtetés

A mintában nem találtam tartalmi fordítási vagy szeletelési hibát, és nincs bizonyított generátorhiba. A megmaradó kérdés tipográfiai: van-e érvényes, általános projektszabály a külső szótári idézetek magyar idézőjelezésére. A hibaokmérő jelölteinek kézi átírása önmagában nem alap arra, hogy a forrást vagy a generátort módosítsuk. Nem változtattam adatot vagy kódot.

**Bizonyítékkorlát:** 10/779 mintajelölt + 9/9 saját-scope kulcs; a teljes csoport nincs soronként auditálva. Ez nem ad hibaarányt.

*Proveniencia: scope=THAYER-IDEZOJEL-ANGOL 10/779 és 9 saját-scope kulcs | forrás=nyers Thayer HTML; adat/forditasok.tsv; külső motívum-előnézetek | seed=20261211 | ts=2026-12-11.*

