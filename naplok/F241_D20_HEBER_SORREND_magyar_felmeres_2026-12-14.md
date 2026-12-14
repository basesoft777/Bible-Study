# F241-D20 · A `heber_sorrend` javítás a magyar BDB-szövegben — felmérés (2026-12-14)

**Mért lelet:** 16 829 `heber_sorrend`/`javitva` sorból 64-nél nem jut el a javított szórend a magyar szövegbe a megjelenítési cserén át. Ebből 49 sor valódi hiba: 48-ban a fordítás átrendezte vagy szétírta a futamot, 1-ben (H5769/14) két átfedő pár láncolódása miatt maradt el a csere; 15 sor szándékos kihagyás (beágyazott futam). A H7655 sz4 nincs köztük. A 64 sor 58 Strongja közül kettő (H8034, H1696) Strongja az ISTENTISZT-001 lapnak, de az érintett héber futam egyik kiadott lapon (TEREMT-001, HAMART-001, ISTENTISZT-001) sem áll.

scope=adat/bdb_forras_javitas.tsv heber_sorrend/javitva × adat/bdb_szakasz_hu.tsv (origin/main afdfa6d0) | forras=bdb_rovidites._sorrend_csere + NFD-összevetés; lapok: lexikon/<ID>_TUDOMANYOS.md | ts=2026-12-14

## A kiinduló lelet és a lánc

A H7655-gazda lelete: a `bdb_szakasz_hu.tsv` H7655 sz4 sorában a héber szórend a forrásé („עַלדִּֿי שִׁבְעָה חַד”), holott a `bdb_forras_javitas.tsv` a TAHOT Dán 3:19 alapján a fordítottat igazolja.

A lánc terve (`eszkozok/bdb_jelolt/forras_javit.py`, a „heber_sorrend (N-F131y, DT445)” blokk) szerint a javítótábla a forrás alakját rögzíti, és **a megjelenítés cserél**. A cserét a `bdb_rovidites.heber_sorrend_javit` / `_sorrend_csere` végzi, az angol és a magyar szövegen egyaránt. A `forditasok.tsv` és a `bdb_szakasz_hu.tsv` ezért szándékosan a forrás szórendjét tartja. A cserét hívja:
- a lapgen: `eszkozok/lapgen/bemenet/kartya.py:363`;
- az olvasó: `eszkozok/olvaso_szerver/blokkok.py:987, 1006`;
- a `lexikon_general.py:4657`.

A H7655 sz4 magyar sorára a `_sorrend_csere` a javított „חַד שִׁבְעָה עַלדִּֿי”-t adja. A megjelenítésben tehát nincs hiba, a tábla nyers szövege pedig a terv szerinti állapot. (A magyar sor a שׁ-t prezentációs alakban, U+FB2A-val írja; a csere ennek ellenére talál, mert a `sorrend_javitasok()` párjai így is egyeznek. A NFD-alapú tartalék-keresés próbája a 64 soron 0 javulást és 0 rontást adott.)

## A 64 nem cserélt sor

| Csoport | Sor | Ok | Hiba? |
|---|---|---|---|
| beágyazott | 15 | a csere után is áll a forrás alakja, de minden előfordulása szándékos kihagyás: 14 esetben hosszabb héber futam része (héber betűvel határos), 1 esetben (H3588/8, „גַּם כִּי גַּם”) a javított alakkal átfedő szomszédság | nem hibaszám, a számláló külön mutatja |
| lánc | 1 | H5769/14: a magyar „ע עד ׳חק”-ra előbb a „ע עד” → „עד ע” pár fut, a „ע ׳חק” → „חק ע׳” pár így már nem talál; a forrás alakja nem határos, a csere elmaradt (a független újraellenőrzés lelete) | igen |
| átrendezett | 48 | a fordítás a futam szavait más sorrendbe tette vagy közéjük írt; sem a forrás, sem a javított alak nem áll (az esetek többségében minden szó megvan, csak a rend más; a pontos szám a módszeren múlik, 29–37) | igen |

Példák: beágyazott H0977/18, H1121/7, H1285/26, H1290/2; átrendezett H0637/8, H0702/6, H0784/4, H1980/17.

Számláló: `python eszkozok/hibaok_szamlalo.py --ok heber_sorrend_magyar_atrendez`. Hibaok-sor: `HEBER-SORREND-MAGYAR-ATRENDEZ`, előtte 49, állapota nyitott (48 átrendezett + 1 lánc); a 15 beágyazott sort a számláló külön sorban mutatja, de nem számolja hibának. (Az orkesztrátor „előtte 64”-et kért. A mező értéke azért 49, mert a folt-kapu, E49, a számláló utolsó egész számát veszi mért értéknek.) A javítás külön kör (orkesztrátori döntés, 2026-12-14): soronkénti eldöntést kér, és a kiadott lapokat a mérés szerint nem érinti.
