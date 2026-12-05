Magyarul válaszolj. Egy Python-lapgenerátor tervezője vagy (javaslat, nem kód). Egy korábbi átnézés tíz helyet talált, ahol a generátor ugyanazt a mennyiséget vagy tartalmat több helyen állítja elő („nincs közös hely”: 2a = ugyanaz a mennyiség több külön számítással; 2b = ugyanaz a tartalom több blokkban). A helylista és a generátor teljes kódja mellékelve.

Feladat: mind a tíz helyre egy-egy konkrét, kicsi átalakítási javaslat:
- 2a: hol legyen az EGYETLEN számítás (melyik modul/függvény/adatszerkezet, pl. a lapmodell egy mezője), és melyik hívók olvassák onnan; mi változik a hívóknál.
- 2b: melyik blokk a tartalom EGYETLEN helye, és a többi helyen mi áll helyette (utalás a horgonyra, vagy elhagyás); ha az ismétlés szándékos olvasói összefoglaló, mondd ki, és indokold.
Minden javaslathoz: érintett fájlok/függvények, kockázat (mi romolhat el a lapon), és hogyan ellenőrizhető gépileg utána (pl. a két blokk értéke azonos forrásból jön; a tartalom egy lapon egyszer áll).

Kimenet: Markdown-táblázat: `hely (a lista sorszáma) | gyökér | javaslat | érintett kód | kockázat | gépi ellenőrzés`, utána legfeljebb 10 sor: milyen sorrendben érdemes, és van-e közös minta (pl. egy „lapmodell” réteg), amely több helyet egyszerre old meg. Csak a mellékelt kódban látott nevekre hivatkozz.
