# Nem létező versre mutató kulcsok: miért volt 164 (1. ellenőri kör) és 144 (eszköz)

`scope=BDB-szótárú ítéletsorok (Strong, igehely) kulcsai: nem létező vers, minden sor kimaradt, javítótáblában nincs | forras=sorok.tsv a 9059448ea commitban és a 2. kör utáni futásból (eszkozok/elszamolas/elszamolas.py), egyszeri összevető szkript | ts=2026-12-23`

**Azonos hatókörrel (minden tábla) a levezetés: 164 − 37 + 9 = 136.** A 144 ennél 8-cal több volt, mert az eszköz csak a BDB-láncokat nézte; a javítás óta az eszköz 136-ot ad (`nem_letezo_vers.tsv`).

- **164:** az 1. ellenőr száma a javítókör előtti adaton, minden táblán, a saját verskészletével (könyv-fejezetenkénti legnagyobb vers). Ugyanazon az adaton az eszköz verskészlete 166-ot ad; a mai adaton a két verskészlet egyezik (136).
- **144:** az eszköz száma a javítókör után, csak a BDB-láncokon.

## A 37 kieső (a javítókör után már nem „minden sora kimaradt, javítótáblán kívül”)

**33: `mar_kezelt` → `hianyzo / mar_kezelt_nincs_bent`** (az 1. kör 4. tétele):
H0251 Jóel 7:10, H0398 3Móz 28:17, H0539 Józs 25:16, H0595 1Móz 81:48, H0821 JSir 19:19, H0854 Jón 11:27, H1931 1Krón 93:2, H1931 1Krón 94:2, H1931 JSir 6:10, H1961 1Kir 23:25, H2063 Eszt 25:12, H3117 Dán 40:4, H3318 Jer 58:8, H3478 1Kir 24:7, H3478 1Kir 24:10, H3588 1Kir 32:29, H3605 1Krón 119:21, H3605 1Krón 145:9, H3808 2Sám 26:1, H3881 1Krón 34:9, H3896 2Sám 31:2, H4100 Bír 33:15, H4421 Bír 22:35, H4686 1Krón 79:2, H5038 Józs 82:9, H5710 Péld 38:19, H6437 Náh 47:3, H6805 Hab 63:1, H6923 Mik 17:3, H7216 1Kir 145:31, H9009 1Kir 59:15, H9009 1Kir 61:7, H9009 1Kir 66:6.

**2: `reszben` lett:** H1932 Ezsd 6:27, H6778 2Sám 12:41.

**2: javítóréteges lett:** H2851 Ez 26:27, H7703 Zak 11:33.

## A 9 új (a `BDB_KONYVFELOLDAS_csere.tsv` tábla, az 1. kör 7. tételével került be)

H1870 2Krón 18:43, H1870 Én 34:2, H2063 2Krón 5:17, H3605 2Krón 21:43, H5104 2Krón 5:26, H5126 Józs 7:27, H5712 2Krón 12:20, H5973 2Krón 16:19, H6440 2Krón 24:51.

## A 144 további 8 kulcsa (csak a szűkebb láncszűrő miatt)

Mindegyiknek van `naplok/F34_M2_csere.tsv` sora (`f34` lánc) `hianyzo / reszben` osztállyal, ezért nem „minden sora kimaradt”:
H0411 5Móz 93:3, H4480 2Sám 74:11, H4480 Jób 76:7, H5650 Ézs 69:14, H7585 Ez 73:23, H7585 Ez 73:25, H9000 Jób 104:25, H9000 Jób 105:34.

## „Csak `nem_igazolt`”: 113 → 11 → 5

Az 1. körben a 164-ből 113 kulcs minden sora `nem_igazolt` volt. A javítókör után a láncszűrt 144-ből 11, mert 111 kulcshoz egy `eldontetlen` sor is tartozik (`eldontetlen` + `nem_igazolt`): 109 esetben a `BDB_KONYVFELOLDAS_csere` táblából, a maradék 2 (H9000) a `maradek_2` ítéletéből. Minden táblával a 136-ból 5: a 11-ből 6 a fenti 8 kulcs közé tartozik.
