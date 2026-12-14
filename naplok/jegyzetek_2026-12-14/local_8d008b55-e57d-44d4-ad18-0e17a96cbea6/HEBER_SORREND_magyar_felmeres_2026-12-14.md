# HEBER-SORREND a magyar BDB-szövegben — felmérés (HU-ILLESZT-SZEMELYJEL gazda, 2026-12-14)

scope=adat/bdb_forras_javitas.tsv heber_sorrend/javitva (16 829 sor) × adat/bdb_szakasz_hu.tsv (origin/main afdfa6d0) | forras=bdb_rovidites._sorrend_csere (a lapgen kartya.py:363, az olvasó blokkok és a lexikon_general közös cseréje), NFD-összevetés | ts=2026-12-14

1. H7655 sz4: a tábla terv szerint a forrás szórendjét tartja (forras_javit.py 286–292: „a megjelenítés betű szerint cserél”; a forditasok.tsv nem íródik át). A mai `_sorrend_csere` a magyar sorban „חַד שִׁבְעָה עַלדִּֿי”-t ad, ez a javított alak. A lapra/olvasóba tehát a jó sorrend jut; a lelet a tábla nyers szövegére igaz, a megjelenítésre nem.
2. A teljes adaton 16 829 javitva sorból 16 765-nél a csere után a javított alak áll. 64 sornál nem:
   - 16: a forrás alakja hosszabb héber futam része (héber betűvel határos), ezért a csere szándékosan kihagyja (pl. H0977/18, H1121/7).
   - 48: a fordítás a futam szavait más sorrendbe tette vagy közéjük írt; egyik alak sem áll (29 esetben minden szó megvan, csak a rend más; pl. H0637/8, H0702/6, H0784/4).
3. Kipróbáltam a klaszterenként normalizált (NFD) tartalék-keresést: 0 javulás, 0 rontás a 64-en (a prezentációs שׁ nem ok itt).
Soronkénti lista: maradek64.txt (ugyanebben a mappában).
