# 218c gazda 7 — a Z13 B-kötegének kiegészítése (2026-12-01)

*Író: `claude-opus-5-5` (kért: Opus), a 218c generátor-gazda 7. utódja. Ág: `claude/218c-z13-egy-hely-2` (a `claude/218c-z13-egy-hely` cf2db6bf-je + friss main 089a9ab7).*

A 18 B-kérdést (javaslattal) az előd már elküldte: `218c_Z13_felmeres_2026-12-01.md` „(B)”. Ez a kiegészítés három pontot tesz hozzá; a B-tételek így 20-an vannak, az A-tételek 9-en.

## 19. O76 — átsorolva A-ból B-be (az előd döntése, technikai)
Ha a „nincs hozzárendelés” hely nem számít kétértelműnek (`szocikkek.py:242`), akkor egyszavas, csupa-nincs esetben a „mind egyértelmű” lelet hamis lenne. Új szöveg kell a „nincs hozzárendelés” esetre.
**Javaslat:** az O75-tel (12. kérdés) együtt, egy helyszintű egy/több/nincs számlálással és háromágú leletszöveggel: „{egy} helyen egy jelentés, {tobb} helyen több, {nincs} helyen nincs hozzárendelés”.

## 20. O100 — átsorolva A-ból B-be (technikai ok, az én döntésem)
A felmérés A-javítása (a láncon kívüli arány az LXX-versmodell teljes részhalmazából, 27/32) a 9. szakasz jelentésszűrőjét elhagyná. A 9. szakasz lábjegyzete (`s9.osz.lab`) viszont kimondja: „a héber szó láncon kívüli ószövetségi verseiben (a láncbeli jelentéssel)”. Szűrő nélkül ez a mondat hamis, tehát új szöveg kell. Ez a 14. kérdés, ezért együtt mennek.
**Javaslat:** a szűrő maradjon, de a BDB-jelentésszámból (`bdb_vers_jelentes`) számoljon, ne angol tőből. Így a lábjegyzet igaz marad, és az 5. szakasszal való eltérés oka kimondható. A második lehetőség: a szűrő elmarad, és a lábjegyzetből kiesik a „(a láncbeli jelentéssel)”; ekkor a szám 27/32, mint az 5. szakaszban.

## 21. O12 — a lap alakja (tájékoztatás, nem kérdés, hacsak nem kifogásolod)
A D54 szerint a Jelmagyarázat a névtábla `irod_szotar` soraiból jön. A névtábla két külön sort tart: „TBESH (Translators … for Hebrew)” és „TBESG (Translators … for Greek)”. A lapon ezért a két név vesszővel áll: „TBESH (Translators Brief lexicon of Extended Strongs for Hebrew), TBESG (Translators Brief lexicon of Extended Strongs for Greek)”. Az összevont, per-jeles alak („TBESH/TBESG (… Hebrew/Greek)”) nem a névtábla sora, és csak kódbeli szövegösszevonással állna elő. Ha mégis ezt kéred, egy új névtábla-sor kell hozzá.

## Talált hiba a Z13 határán túl (egy sor, a te döntésed)
A „Tyndale Brief Lexicon …” hamis feloldás a nyílt adatmag kódkönyvében is áll: `adat/nyilt_kodkonyv.tsv` 97. sor és `nyilt_mag/kodkonyv.tsv` 126. sor, továbbá a régi generátorban (`eszkozok/lexikon_general.py` 5780–5782; ez archiválandó). A DT1004 miatt nem javítom; **javaslat:** a próbalap után egy kis adat-PR-ban.
