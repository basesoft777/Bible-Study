# A három szótári lista javítóköreinek tanulságai (F241, 2026-12-25)

**Mért lelet:** a 241-es szál KI23–KI26 lépéseinek 27 tervsorából 24-nél üres volt a gépigény rovat, és öt kötelező lépésnek (a gyűjtőág teljes tesztsora, a három lista zárólistája, a próbalap) nem volt saját sora. A szerkesztő mondata: „Ezek eléggé alapvető hibák. A tervtáblában nem volt pontos leírása a feladatoknak.”

A kiesett időt okonként senki nem mérte; ez a napló ilyen számot nem ad.

| Ok | Mi történt | Mi hiányzott a tervből | Mi lesz másként |
|---|---|---|---|
| Az ellenőrző eszköz csak a végén futott valódi listán | A zárólista öt hibája ekkor derült ki (#1526); az LSJ/LXX- és a Thayer-listán a futást meg kell ismételni. | A KI23.20 bukó próbákat kért, valódi listán végigfutást nem. | Listánként saját sor (KI23.23–KI23.25), „valódi láncon” feltétellel. |
| Kapitányi döntés a forrás kiírása nélkül | Két döntés visszavonva: a H5057 versszáma (a tábla héber számot tárol, a kapitány Károli-számnak olvasta) és három görög szó ψ betűje (hamis indok). | A tábla versszámozása sem a sorban, sem a sémában nem állt. | A bemenet rovat kimondja a versszámozást; versszámot érintő döntéshez a tárolt szám és a héber vers kiírása kell. |
| A darabszám többször változott | A BDB-lista 10 098, 10 060, majd 10 062 csere; a Thayer-lista 3367, majd 3369. Minden változás új próbabeírást kért. | Mikor végleges a lista, és mi történik, ha utána változik. | Változás csak az ok megnevezése után; a megállás rovat ezt előírja. |
| A foltok mozgó gyűjtőághoz készültek | A Thayer-lista 10. és 16. foltját újra kell készíteni; a KI23.5 és a KI23.7 tesztfoltja ütközik (H1802). | A folt célágának rögzített feje. | A bemenet a fejet nevezi meg, az indító kiírja; a futás alatt a gyűjtőágra nincs merge. |
| A hely és a keret nem volt előre megnézve | 12-25 délelőtt 4,1 GB volt szabad a VPS-en, 23:26-kor 14 GB; az ötórás keret kora délután 95%-on állt. | A helyigény és a keretigény. | Mindkettő külön rovat, és indítás előtt gép méri (`terv_futtat.py indulhat`). |

## Mit változtat ez a PR
- `adat/terv_inditas.tsv`: a hátralévő feladatok indítási adatai (bemenet változattal, lépések, hely, keret, megállás). A kész-feltétel a `terv_taskok.tsv`-ben marad, hogy egy adat egy helyen álljon.
- `adat/terv_taskok.tsv`: öt új sor (KI23.22–KI23.26); a KI23.3 ezekre vár. Négy már beolvadt feladat (KI23.9, KI23.15, KI23.18, KI23.20) kész állapotú, a PR-számával. A többi sor változatlan.
- Az E45 kapu és a futtató a hiányos feladatot nem engedi indítani.

## Ami ezzel nincs megoldva
- A hely- és keretszámok becslések; mérés csak a próbalapról van (a menet 1,65 GB, a tartalékkal együtt kb. 6 GB).
- A forrás kiírását döntés előtt gép nem ellenőrzi, csak a feladat szövege írja elő.
- A `kiadas_utan` és a KU-sorok indítási adata nincs kitöltve; ezek addig nem indíthatók.
