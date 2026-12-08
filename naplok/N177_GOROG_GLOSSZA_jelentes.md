N177: 5 332 görög (TBESG) rövid jelentés magyarul (a 100 soros próba + 5 232 sor), 2,68 USD valós áron (Batch API, plafon 8 USD); a 160 soros mintaolvasásban 0 egyértelmű hiba, 3 vitatható; a gépi kapu 27 sort buktatott (javító kör után mind átment), a rendszeres ellenőrzés további 14 sort javíttatott kézzel.

# N177 — a görög rövid jelentések magyar fordítása (jelentés)

*Futtató: Sonnet 5.5 (`claude-sonnet-5-5`), a fordítás modellje is `claude-sonnet-5-5` (Batch API). Dátum: 2026-12-08. Alap: a szerkesztő, az integrátoron át: „ez már most indulhat batch apin” (fizetős fordítás jóváhagyása).*

## Mért lelet

| Mérés | Érték |
|---|---|
| a fogyasztók által olvasott görög Strong (`Strong_szotar.tsv`, `G####`, TBESG-ben van) | 5 601 |
| ebből magyar rövid jelentés a futás előtt | 269 |
| ebből hiányzott (angol maradt) | **5 332** |
| lefordítva | **5 332** (próba 100 + teljes futás 5 232) |
| a `bukottak.tsv`-be került (kétszer bukott) | **0** |
| valós ár | próba 0,0538 USD + teljes 2,6250 USD = **2,6788 USD** (a `futasnaplo.tsv`-ből; plafon 8 USD) |
| a becslés (manual) | 10,18 USD a régi kimeneti becsléssel (350 token/egység); a mért 52 token/egység után 2,86 USD |
| a futás után a tábla | 5 601 `TBESG | rovid | glosszak_hu` sor, mind `claude-sonnet-5-5` / `sonnet` |

A fogyasztók igazolása (élő lekérdezés egy ideiglenes `sqlite_epit.py --mod minta` adatbázison, 5 601 sor): `lekerdezesek.glossza_gorog_hu` (G0034 → „nyáj”, G0826 → „látni”, G2956 → „cirénei”, G0284 → „Aminadáb”), `lexikon_general.rovid_jelentes` (a kötet görög ága: ugyanazok, `van_magyar=True`), `blokkok.alapjelentes` (a szókártya alapjelentése) mind a 5 629 görög `strong_szotar`-soron: 5 601 magyar glossza, 2 angol, 26 nincs (összetett Strong-kulcs vagy nincs TBESG-sor).

## Mi volt meg előbb

A 2026-11-12-i mérés (`F213_alapjelentes_meres.py`: 5 334 angol, 269 magyar) a mai táblán 5 332 hiányzót ad (két sor eltérése: a mérés a szótárban lévő, de TBESG-sor nélküli összetett kulcsokat is számolta). A 269 meglévő sort (F121.21, F161) a lánc nem érintette; `--felulir` nincs.

## A lánc és a technikai döntések (DT920: a session dönt)

- **Lánc:** `glossza_api_koteg.py` (F161): `szaraz` → `bekuld --plafon` → `begyujt` → `kapuz` → `javit` → `rogzit` → `beir`; prompt `glossza v2`, a meglévő kapuk és a Károli/terminológia-mankó változatlanul; 20 egység / kérés, effort high.
- **Új lista-előállító:** `eszkozok/glossza_gorog_lista.py` (a #121 lista alakjában, a teljes táblára; a forrás ugyanabból a `forras_szoveg` feloldóból).
- **Gyorsítás:** `glossza_lexikon_forditas.karoli_alakok_strongra` minden híváskor újraolvasta a 133 `parok_*.tsv`-t (~2 mp / Strong; a `szaraz` 5 232 egységre 79 perc volt). Egyszeri Strong-index (`_karoli_index`), a kimenet Counter-ben azonos; a 100 soros próba kérései bájtra azonosak maradtak (ellenőrizve), a két glossza-teszt zöld.
- **Becslés-állandó:** `KI_EGYSEG` 350 → 70 (mért: 52 kimeneti token / egység gondolkodással); csak a plafon-előbecslést érinti, a kérés bájtjait nem.
- **Menetjelek:** `N177a` (próba), `N177b` (teljes futás); a sorok megjegyzése tartalmazza a `scope | forras | ts` proveniencia-sort és a kérés azonosítóját.

## Kapu

A próbán 99/100 átment, 1 bukott (zárójel-betoldás) → a javító kör után 100/100. A teljes futáson 5 205/5 232 ment át elsőre, 27 bukott (a kapu: `G1_elemszam` 17, `5_terminologia` (`see` → `l.`) 4, `4_formazas` (zárójel) 5, `G2_angol` 1) → a javító kör (23 kérés, 0,07 USD) után mind átment. A mankó-jelzés 194 sor (190 + a 4 a próbán): tulajdonnév-index kisbetű (népnevek, melléknevek: a magyarban kisbetűs, helyes), szójegyzék-ütközés (az egyenérték más jelentésű szóra áll; többjelentésű angol szó), Károli-eltérés; mind átnézve és elfogadva, kivéve az alábbi kézi javításokat.

## Mintaolvasás

160 sor (a 100 soros próba teljes egészében + 60 véletlen sor a teljes futásból, mag 7) és a rendszeres ellenőrzések (a 27 javított sor, minden „nagybetűs forrás → kisbetűs fordítás” sor, minden `l.` sor): **0 egyértelmű hiba a mintában**; 3 vitatható (G4216 „folyó által elsodort” a `flooded`-re, G3608 „lepedők” a `bandages`-re, G4953 „megegyezés szerinti jel”): a hívó döntheti el, hogy kellenek-e.

A rendszeres ellenőrzések 14 sort hibásnak mutattak, ezeket kézzel javítottam (`naplok/N177_kezi_javitasok.tsv`; a sor megjegyzése őrzi a régi alakot és az okot):
- 4 sor: a kötelező terminológia `see` → `l.` az ige „to see” egységén hibásan érvényesült, a javító kör „l.”-t adott (G0826, G0991, G1227, G2334 → látni …); ez a terminológia-kapu hibája a „to see” alakra (nyitott tétel, lent).
- G3131 `manna` → „manna” (a `G2_angol` kapu a magyar szót is angol maradéknak vette, a javító kör „mennyei kenyér”-et adott, ez nem hű).
- G4016 → „felöltöztetni” (a javító kör visszaható alakot adott).
- G2956 → „cirénei” (a p1 többes alak volt).
- 7 tulajdonnév nagy kezdőbetűvel: G0284 Aminadáb, G0300 és G0301 Ámós, G4460 Ráháb, G4466 Reú, G4471 Ráma, G5329 Pérec.

## Nyitott (nem csináltam)

1. A terminológia-kapu `see` → `l.` kulcsa az igére (`to see`) is kötelezőt ír elő; a „to see” sorok csak kézzel mennek át. Javaslat: a kulcsot „see” utalásra szűkíteni (külön tétel, a terminológia a szerkesztőé).
2. A `G2_angol` kapu a magyarban is létező, a forrással azonos alakú szót (`manna`) elbuktatja; kivétellista kellene.
3. A 3 761 kiterjesztett (G6xxx–G9xxx, LXX-extra) TBESG-sort a fogyasztók nem olvassák (nincs `strong_szotar`-soruk); nem fordítottam.
4. A 3 vitatható sor a fenti listában.
