# F241 · A #1243 utáni lapi glosszaváltozás — állapot (WIP, a kiadás utáni listán)

**Mért lelet:** a #1243 (HU-ILLESZT-SZEMELYJEL) 168 lapi glosszaváltozást okoz, mind a 15 érintett Strongban (H1869 H2142 H4191 H5221 H5493 H5750 H5922 H5927 H7126 H7592 H7646 H7760 H7911 H7931 H8354). A main kapuján ebből 66 ítélet nélküli sor maradt, és 6 sor romlásra gyanús. A hat küszöbös lap (`adat/lap_kuszob.tsv`) egyikén sem látszik a változott egységek se régi, se új glosszája: a Strongok ott csak a szólistában állnak.

scope=a teljes BDB-pontcím lapi kimenet (7 nézet) | forras=python eszkozok/pontcim_mero.py --lapi --pillanatkep, ugyanazon a mai kódon a #1243 előtti (91a486bc^1) és a mai `bdb_szakasz_hu.tsv`-vel, majd --alap/--uj összevetés; kapu: --alap naplok/F241_pontcim_lapi_alap.tsv --valtozasok naplok/F241_pontcim_lapi_valtozasok.tsv --kapu | ts=2026-12-14

Döntés (orkesztrátor, a szerkesztő szabálya szerint): „mivel nem érinti a küszöbös lapokat a kiadás utánra halasztjuk. De legyen minden felmérve besorolva.” A munka WIP, PR nélkül.

## Az ok

A #1243 óta a lapgen kódja nem változott, és a tábla csak a #1243 40 sorában tér el; a változás oka tehát a #1243. A szöveg most a helyes szakaszban áll, de a glosszaszabály (`eszkozok/szotari_glossza.py` `bdb_olvasoi_glossza`, a hívó `eszkozok/lapgen/bemenet/kartya_lap.py` `_szakasz_glossza` / `_bdb_utoszuro`) az új szakaszkezdetek egy részéből rossz glosszát ad.

## A romlásra gyanús sorok (összegzés nézet)

| Egység | Régi | Új | Ok | Javasolt teendő |
|---|---|---|---|---|
| H5221 Hiph'il/1/a | megütni | szó szerint | a vezető használati címke („szó szerint:”) lett a glossza | szabály: a kettőspont előtti 1–2 szavas címke nem glossza |
| H8354 Qal/1/a | inni vizet, bort stb | emberről | ugyanaz („emberről:”) | ugyanaz a szabály |
| H5922 -/1/a | -on | on | egy lépés levágja a rag kötőjelét | a „-<rag>” alak megőrzése |
| H5927 Hoph'al/2 | felvétetni valamibe, bevezettetni valamibe | … , 3. hímnemű egyes szám | záró alaktani adat a glossza végén | a `_ZARO_ALAKTANI_ADAT` a lánc végére |
| H5927 Hoph'al/3 | bemutattatni | (üres) | a fordítás a „3 3masculine”-t „33.”-ra vonta össze, a jel nem egyezik | B78-javítósor („33.” → „3.”), saját okkal (egyedi) |
| H1869 Qal/3 | tapos, menetel, előmenetel | présben | a régi a Qal 1 glosszája volt rossz helyen (hamis); az új a zárójelnél csonka („3 présben (bor- vagy olajprésben) tapos”) | javulás, a csonkaság külön szabálykérdés |
| H7911 Qal/1 | elfelejt | alany ember | a szakasz saját szövege („subject man,”) használati címke | üres glossza; a szabály kérdése |
| H7126 Pi'el/2 | közeledtetni, közel hozni | időben | a forrás is „in time”; a régi más szakaszé volt | javulás / semleges |

Javulás (a régi más szakasz szövegéből jött): H2142 Hiph'il/1, H5221 Hoph'al/2, H5493 Qal/4, H1869 Hiph'il/1.

## A 66 ítélet nélküli sor

A main kapujának kimenete; mind a 15 Strongban (H1869 12, H5221 10, H7126 7, H4191 4, H7760 4, H7911 4, H5750 3, H5922 3, H5927 3, H7646 3, H8354 3, H5493 3, H2142 3, H7592 2, H7931 2). A teljes változáslista (168 sor, gépi előbesorolással): `naplok/F241_pontcim_glossza_1243_valtozasok_2026-12-14.tsv`. Besorolásuk (javulás / semleges / romlás, az EN-forrás szerint) a kiadás utáni kör első lépése, a szabályjavítás és egy újramérés után.

## Mérési megjegyzés

Az „előtte” pillanatképben a H7760 egységei HIBA-t adnak (`BemenetHiba: B78 … 5Móz 45:7`). Ez mérési műtermék: a régi táblán már az új B78-kulcs (4) áll. A mainen nincs ilyen hiba.

## Ami kész, ami nem

- Kész: az ok igazolása, a 168 változás és a romlás-gyanúk listája, a küszöbös lapok ellenőrzése.
- Nincs kész: a glosszaszabály javítása (a Sonnet-kör a keret miatt leállítva, kódot nem írt), a 66 sor ítélete, a H5927 Hoph'al/3 javítósora, a kapu 0-ra hozása.
