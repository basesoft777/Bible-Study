# Kódolási feladat 3: összetapadt és elcsúszott kötésű héber szavak (F241 KI23.5, a KI23.9 nyitott listái)
Munkafa: `/home/biblialex/wt-f241-ki23-5-szal`, mappa: `naplok/BEOLVASZTAS/bdb_igehely/`. Új fájlok: `kotes.py`, `kotes_osszes.tsv`, `vak/kulcs_kotes.tsv`. Mást NE módosíts (egy másik alágens épp az `igehely.py`, `szorend.py`, `valtozas.py`, `csere_ir.py` fájlokban dolgozik), adattáblát ne írj, ne commitolj. Környezet: `export PARDES_TANU_BDB=$HOME/tanu_archivum/pardes_tanu/bdb/api KI235_SCRATCH=$HOME/.pardes/ki23_5 KI235_TS=2026-12-24`. TSV: `split('\t')`, `csv` tilos. Héber szöveget tartalmazó kód fájlba. A segédek: `kozos.py` (`macula`, `sefaria`, `sima`, `helyek`, `magyar_par`, `ir`, `strongok`). A teljes futás kb. 1 perc legyen.

Bemenet (`naplok/BEOLVASZTAS/bdb_pr/`): `nyitott_kotesek.tsv`, `nyitott_rafe.tsv`, és a `nyitott_cserek.tsv` `vers_szokoz` / `maqqef` osztályú sorai. A `mai_alak`-ban egy rafe (U+05BF) maradt az eltűnt maqqéf (U+05BE) vagy szóköz helyén, rendszerint egy betűvel elcsúszva (`אֶלהַֿנְּחָלֹת` = `אֶל־הַנְּחָלֹת`). Az ott álló `regi_megjelenites` / `elvetett_kotes` NEM javaslat, gyakran hibás.

Helyenként (a cella mai szövegében, angol szakasz + magyar párja):
1. A futam mássalhangzós váza (a rafe és a pontozás nélkül). A Sefaria ugyanazon Strong szócikkeiben olyan egymás melletti szavakat keress (maqqéffel vagy szóközzel elválasztva), amelyek összefűzött váza ezzel azonos; lehetőleg a hely szomszédos hivatkozásánál.
2. A szócikkben a helyhez tartozó idézett versben (a hely utáni első, vagy a zárójel előtti hivatkozás; ennek híján a szakasz többi verse) ugyanezek a szavak egymás mellett állnak-e, ugyanazzal a szóhatárral.
3. Új alak: a mai betűk és pontozás, a rafe törölve, a szóhatáron maqqéf, ha a Sefaria maqqéfet ír, különben szóköz. A rövidítőjel (׳) és minden más karakter változatlan. A betűk sora nem változhat.
Döntés: `két tanú` (1. és 2. ugyanazt a határt adja), `csak Sefaria`, `csak vers`, `ellentmondó`, `nincs tanú`, `a mai szövegben nem áll`. Csak a `két tanú` csoport (`KOT`) lehet írható; a többi név szerint nyitott. A valódi rafe (begadkefat betűn, összetartozó szóban, pl. `אַבְדָֿ֑ן`) nem javítandó: ha a Sefaria egy szónak írja, `a mai jó, valódi rafe`.
`kotes_osszes.tsv`: `nyelv, strong, sorszam, hanyadik, mai, uj, dontes, csoport, sefaria_fajl, sefaria_idezet, vers_hely, vers_idezet, magyar_allapot, forraslista`.

`python kotes.py huz`: 50 tételes vak minta a `KOT`-ból (mag 20261224) + 12 kontroll (ismert jó maqqéfes szópár, ahol a másik alak rossz helyen vágott), `$KI235_SCRATCH/kotes/kerdoiv.md`: szócikk, környezet ⟦ ? ⟧ jellel, 1)/2) alak véletlen sorrendben (az egyik a mai, a másik az új; a mai rafés alakot úgy írd, hogy az összetapadás látsszon), idézett vers. Kulcs: `vak/kulcs_kotes.tsv`.

Jelentés magyarul, tömören: darabszám döntésenként és nyelvenként, 10 véletlen `két tanú` sor teljes kiírással, és minden eltérésed a specifikációtól.
