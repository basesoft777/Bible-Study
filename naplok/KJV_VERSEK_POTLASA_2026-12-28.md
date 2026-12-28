# KJV-versek pótlása az olvasó adatbázisában (2026-12-28)

**A szerkesztő szava:** „A 17 vers és a 116 felirat bekerül az olvasóba; a BSB-hez nem nyúlok” (a szerkesztő, 2026-12-28, chat): a mért eredmény: mind a 31 102 KJV-vers és a 116 zsoltárfelirat bekerül (kimaradt eddig 133, most 0), és 8 rossz Károli-vers mellett álló KJV-vers a helyére került.

*modell: claude-opus-5-6 · ág: `claude/kjv-versek-potlasa` · alap: `02e6c81a` · brief nélkül, a szerkesztő közvetlen kérésére*

## 1. Mérés: teljes-e a két angol Biblia

| | KJV | BSB |
|---|---|---|
| könyv | 66 | 36 (nincs: 2Sám, Ezsd, Dán, a 27 újszövetségi) |
| vers | 31 102, számozási lyuk és üres vers nélkül, plusz 116 felirat | 21 695 |
| Strong-címke nélküli vers | 3 (Mk 9:43, Luk 6:41, Luk 17:36) | – |

A KJV-Strong réteg a tartalmas héber szavak kb. 97%-át, a görögök kb. 98%-át fedi (a TAHOT, ill. a TAGNT TR-sorai ellen, versenkénti Strong-szám szerint; a hiány egy része eltérő számozás, pl. H1980/H3212). A héber kis szavak szinte mind címke nélkül állnak: H3808 összesen 73, H3605 24, H834 107 címke. **Kis szóra a KJV-ből darabszám vagy hiány nem állítható.** A szűrés kézi szólistával készült, ezért a két arány közelítő.

*proveniencia: scope=66 könyv | forras=KJV_teljes_szoveg.tsv + KJV_Strongs_teljes.tsv + BSB_Strongs.tsv + TAHOT_kivonat.tsv + TAGNT_kivonat.tsv | ts=2026-12-28 | manual: repón kívüli szkript*

## 2. Javítás

- Ok: a `pardes.db` építője a KJV-verset a `Karoli_versmegfeleltetes.tsv`-vel, annak híján azonos számmal helyezte el. A felirat (0. vers), a Károliban összevont vers és az Újszövetség így hely nélkül maradt, 8 vers pedig más tartalmú Károli-vershez került.
- `eszkozok/sqlite_epit.py`: egy közös szabály (`_kjv_cel`) a KJV szövegére és Strong-tábláira; a felirat a Károli-zsoltár 1. verséhez kerül.
- `konkordancia/KJV_karoli_elhelyezes.tsv`: 25 KJV-vers helye szövegösszevetéssel, a Károli-célvers szó szerinti részletével.
- `eszkozok/olvaso_szerver/bibliak.py`: a felirat jelzése „KJV felirat”, nem „KJV 3:0”.
- A közös `Karoli_versmegfeleltetes.tsv` nem változott (más nyitott ágak írják, és a lexikonlapok is olvassák).

Eredmény a teljes próbaépítésen: `kjv` 348 705 → 349 308 sor, `szoveg_kjv` 31 085 → 31 218 sor; a két táblában minden KJV-vers ugyanott áll. Áthelyezve: 1Sám 20:42, 1Kir 22:43, Jób 17:1, Jób 37:1, Péld 12:1, Ézs 64:2, Hós 2:1, 2Kor 13:13.

KJV-szöveg nélkül maradó Károli-vers: 80 → 8 (Zsolt 51:2, 52:2, 54:2, 60:2; 1Sám 20:43; 1Kir 22:44; 3Ján 1:15; Jel 12:18). Ezek szövege a KJV-ben egy szomszédos versben vagy feliratban áll.

*proveniencia: scope=pardes.db teljes építés | forras=eszkozok/sqlite_epit.py --mod teljes, a 2026-12-13-i adatbázissal összevetve | ts=2026-12-28*

## 3. Nem fedi

- Az angol cikkek a közös versmegfeleltetést olvasnák, nem ezt a táblát; a cikkíró láncot külön kell rákötni (az N-F114a hiánya ott nyitott marad).
- Az olvasó csak a fő `pardes.db` újraépítése után mutatja a változást.
