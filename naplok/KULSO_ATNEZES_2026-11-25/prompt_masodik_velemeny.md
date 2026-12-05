Magyarul válaszolj. Független második véleményt adsz egy hibabesorolásról. Egy Python-lapgenerátor (adattáblákból és sablonmondatokból magyar lexikonlapot állít elő) próbalapján talált hibák rövid leírását kapod. Minden tételt sorolj be PONTOSAN EGY mechanizmusba az alábbiak közül (ha egyik sem illik, „EGYÉB: <rövid név>” egy mondatos definícióval; ha a leírásból nem dönthető el, „NEM_ELDÖNTHETŐ” és miért).

Mechanizmusok (honnan jön a hibás szöveg/adat, mi rakja össze rosszul):
- M-BELSŐSZÓ: belső munkaszó, kód, mezőnév vagy fájlnév áll a látható szövegben, mert a sablonmondat vagy a névtábla maga tartalmazza.
- M-RÁRAKÓDÁS: ugyanaz a tartalom több blokkban/szakaszban ismétlődik.
- M-SABLON-ILLESZTÉS: az adatérték nyelvtani vagy határeseti igazítás nélkül kerül a sablonmondatba (névelő, rag, szám, üres érték).
- M-KÉTFORRÁS: két blokk ugyanazt a mennyiséget külön számolja, és ellentmondanak.
- M-NYERS: nyers forrásadat (szótár, tanú, fordítás) tisztítás nélkül kerül a lapra.
- M-KÉSZÍTŐI-MONDAT: módszertani, keresésnapló- vagy munkafolyamat-mondat az olvasói szövegben.
- M-ADAT-ÁTVITEL: kézzel írt belső megjegyzés szűretlenül kerül ki egy adatmezőből.
- M-RÖGZÍTETT-UTALÁS: rögzített szakaszszám vagy pont, amely a lapon nem létezik.
- M-HOZZÁRENDELÉS: téves gépi párosítás a bemenetben (rossz szó/szócikk/igehely kötése).

Kimenet: kizárólag TSV (tabulátorral elválasztva), fejléccel: `tetel_azonosito	mechanizmus	bizonyossag(biztos/valoszinu)	indok(1 mondat)` — minden bemeneti tételre egy sor, a bemenet sorrendjében.
