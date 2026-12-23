**Mért lelet:** 61 tétel — ennyi helyen jelöl ugyanaz az újszövetségi versszám részben vagy egészen más szöveget a Károliban és a KJV-ben; 13 versszám alatt teljesen más vers áll (Ján 1:39–50 és 2Kor 13:13).

# N-F114a — az újszövetségi versszámozás tartalmi eltolódása (Károli 1908 ↔ KJV)

*2026-12-23 · szerep: mérő · tényleges modell: `claude-opus-5-6` · ág: `claude/gifted-tesla-xlcny1` · alap: main `7ca5a61`*

`proveniencia: scope=ÚSZ, 27 könyv, 7952 közös versszám | forras=Karoli_1908.tsv + KJV_teljes_szoveg.tsv (jelzéshez még: TAGNT_kivonat.tsv, KJV_Strongs_teljes.tsv, Karoli_KH_MEK_versszerkezet.tsv, adat/karoli_strong/szavak_*.tsv) | eszkoz=naplok/USZ_VERSSZAM/meres.py | ts=2026-12-23`

## 1. Eredmény

| Osztály | Tétel | Mit jelent |
|---|---|---|
| egész vers | 17 | a szövegrész önálló vers az egyik oldalon: Ján 1:39–51 (13), 2Kor 13:12–13 (2), 3Ján 1:15, Jel 12:18 |
| összevonás | 4 | a Károli-tábla utolsó verse két KJV-verset tartalmaz: ApCsel 19:40, Róm 3:30, Róm 8:38, 1Kor 3:22 |
| részleges | 35 | a vershatár máshol van; egy szó vagy egész tagmondat a szomszéd versben áll |
| bevezető szó | 5 | csak a „mondván:” áll a határ másik oldalán |

A tételes lista az `eltolodasok.tsv`: Károli-hely, KJV-hely, a két szövegrész szó szerint, a TAGNT határa, bizonyosság. A határ helye mind a 61 tételnél biztos, mert mindkét szövegben olvasható. Bizonytalan csak négy összevonás oka (3. pont).

A legnagyobb eltérések:

- **Ján 1:38–51.** A KJV 1:38 a Károliban két vers, ezért a Károli 1:40–1:50 mindenhol az eggyel kisebb számú KJV-vers. A Károli 1:39 a KJV 1:38 második fele, a Károli-tábla 1:51-e a KJV 1:50 és 1:51 együtt. Az F114 ezt nem vehette észre, mert a fejezet mindkét oldalon 51 vers.
- **2Kor 13:12–14.** A Károli 13:12 = KJV 13:12–13, a Károli 13:13 = KJV 13:14.
- **ApCsel 24:2–3.** Tertullus beszédének eleje a KJV-ben a 24:2-ben, a Károliban a 24:3-ban áll.
- **Hosszabb tagmondat kerül át:** Mt 15:5–6, Luk 7:18–19, ApCsel 11:25–26, ApCsel 13:32–33, 2Kor 2:12–13, 2Kor 5:14–15, 2Kor 8:13–14, 2Kor 11:8–9, Fil 3:13–14, Tit 1:3–4, Zsid 1:1–2, Zsid 10:22–23, Jel 18:16–17.

A TAGNT nem egységes tanú: 38 tételnél a KJV határát követi, 22-nél a Károliét, egynél (2Kor 8:13) egyikét sem.

## 2. Ítélet az F114 tíz helyéről és a gyanús helyekről

| Hely | Ítélet | Bizonyosság |
|---|---|---|
| 1Kor 3:23 (csak KJV) | a szöveg megvan a Károli-tábla 3:22 végén | biztos; az ok valószínűleg táblahiba (3. pont) |
| 2Kor 13:14 (csak KJV) | = Károli 13:13 | biztos |
| ApCsel 19:41 (csak KJV) | = a Károli 19:40 vége | biztos |
| Róm 3:31 (csak KJV) | a szöveg megvan a Károli-tábla 3:30 végén | biztos; az ok valószínűleg táblahiba |
| Róm 8:39 (csak KJV) | a szöveg megvan a Károli-tábla 8:38 végén | biztos; az ok valószínűleg táblahiba |
| 3Ján 1:15 (csak Károli) | = a KJV 1:14 második fele | biztos |
| Jel 12:18 (csak Károli) | = a KJV 13:1 első fele | biztos |
| Luk 6:41 (csak Károli) | **nem eltérés:** mindkét szövegtáblában megvan, azonos tartalommal | biztos |
| Luk 17:36 (csak Károli) | **nem eltérés:** ugyanaz | biztos |
| Mk 9:43 (csak Károli) | **nem eltérés:** ugyanaz | biztos |
| **Jel 13:1** | a KJV 13:1 = Károli 12:18 + 13:1; a Károli 13:1 a KJV-vers második fele | biztos |
| Róm 16 vége (gyanús volt) | 16:19–27 versenként azonos, nincs eltolódás | biztos |

A Luk 6:41, a Luk 17:36 és a Mk 9:43 azért látszott hiánynak, mert az F114 a `KJV_Strongs_teljes.tsv` verseit számolta, és abban ez a három vers Strong-címke híján nem szerepel. A `KJV_teljes_szoveg.tsv`-ben mindhárom megvan, így a valódi vershalmaz-eltérés 5 + 2, nem 5 + 5.

## 3. Nyitott, a szerkesztő vagy a táblagazda elé

1. **Négy helyen valószínűleg a `Karoli_1908.tsv` von össze két verset, nem a kiadás:** Róm 3:30, Róm 8:38, 1Kor 3:22, Ján 1:51. A MEK-kiadás versszerkezete ezeknél eggyel több verset ad (31, 39, 23, 52). A MEK szövege nincs a repóban, ezért ezt nem bizonyítottam. Ha így van, a Róm 3, a Róm 8 és az 1Kor 3 eltérése a tábla javításával megszűnik, és nem kell a megfeleltető táblába; a Ján 1 eltolódása megmarad. Nem javítottam.
2. **Luk 23:** a MEK 57 verset ad, a Károli-tábla és a KJV 56-ot. A két szövegtábla utolsó versei azonos tartalmúak. Hogy a MEK hol vág, innen nem látszik.

## 4. Módszer és megbízhatóság

A `meres.py` nyolcféle gépi jelzést ad (vershalmaz, MEK-versszám, szófordítási illeszkedés a szomszéd vershez, tulajdonnév, magyar–görög párosítás, KJV–görög Strong-számok, vershossz). Külön szám-jelzés nincs. A jelzés 618 verset és 705 vershatárt jelölt. Mindet elolvastam: a határ két oldalán, mindkét nyelven kilenc-kilenc szót, az eltolódottaknál a teljes érintett szövegrészt. Az ítéletek a `hatar_iteletek.tsv`-ben állnak: 60 eltolódás, 645 téves jelzés.

| Ellenőrzés a nem jelzett szövegen | Eltolódás | 95%-os felső korlát |
|---|---|---|
| 40 véletlen vers, teljes szöveggel (mag 1908) | 0 | 7,2% (7341 versből legfeljebb kb. 530) |
| 260 véletlen vershatár, öt-öt szóval (mag 1909) | 0 | 1,1% (6825 határból legfeljebb kb. 80) |

**A 40-es minta egyedül gyenge bizonyíték**, ezért tettem mellé a 260-asat. A lista tehát nem bizonyítottan teljes. Leginkább egy-két szavas átcsúszás maradhatott ki; a Róm 1:29–30 egyetlen szavát is csak gyenge jelzés fogta meg.

**Menet közben javított jelzés:** az első változat a Zsid 10:22–23-at nem jelezte a fordítási illeszkedésből, mert a ritka szavak magából az elcsúszott versből tanultak hamis párt. A javítás után csak a két irányban és legalább két versben látott szópár számít. Ez a jelzett versek számát 292-ről 597-re emelte (a Strong-jelzéssel 618).

Négy hely szövegeltérés, nem számozás, ezért nincs a 61 között: Mk 15:3 (a „but he answered nothing” csak a KJV-ben), Luk 19:26, Róm 9:23 és Zsid 10:17 (rövid többlet csak a Károliban).

## 5. Mit érint

`proveniencia: scope=TSK_kereszthivatkozasok.tsv és adat/elofordulasok.tsv sorai az 55 érdemi tétel 97 versszámán | forras=ugyanezek a táblák | ts=2026-12-23`

- **TSK:** 4294 sor forrása vagy célja esik a 97 érintett versszám valamelyikére (2020 forrás, 2329 cél). Ez felső korlát: a részleges eltolódásnál a hivatkozás többnyire a helyes versre mutat. A 13 teljesen más tartalmú versszámon 211 forrás- és 268 célsor áll; ezek azonossággal átvéve rossz Károli-versre visznek.
- **Motívumadat:** egy sor érintett, a HAMART-001 Róm 8:21. Ott csak az „Azzal a reménységgel” áll a KJV-ben az előző versben.

A megfeleltető tábláról (DT197) ez a jelentés nem dönt.

## 6. A felhős munka első próbája

**Indulás.** A session 09:58:03-kor jött létre (UTC). A repó lekérése 09:58:04 és 09:58:45 között futott, tehát kb. 41 másodperc. Az első parancs 09:58:53-kor indult, így a létrehozástól a munka kezdetéig kb. 50 másodperc telt el. A klón sekély; a `.git` 252 MB, a teljes munkafa 1,4 GB.

**A környezet.**

- Megvolt: Python 3.13.18, `numpy`, `yaml`, `gh`, `node`, és a projekt Claude-hookjai is futottak (a kontextus- és válaszméret-jelzések megjöttek).
- Eltérés: a CI Python 3.11-et használ, itt 3.13 van.
- Hiányzott: git-hook nincs telepítve (csak a minták). A `gh` itt csak REST-hívást enged, a `gh pr …` parancsokat nem.
- A MEK szövege nincs a repóban, ezért maradt nyitva a 3. pont.

**Kapuk.** A push előtti teljes kapu (`push_elott.py`) a felhőben is lefut, kb. 5 és fél perc alatt, de a munkamenet sekély klónja kevés hozzá. Két lépés hamisan bukott miatta:

- E27: két régi commitot (`1f420a7c`, `bfd94bdb`) nem létezőnek látott; ezeket külön le kellett kérni.
- `teszt_lepes_jelzes.py`: az F231 2026-11-22-i commitjait kereste a main naplójában.

A fájltartalom nélküli mélyítés (`--filter=tree:0`) zsákutca volt: attól a `teszt_akadaly_szemle.py` bukott el időtúllépéssel. A megoldás egy külön, szűretlen klón 2026-11-20-ig visszamenő előzménnyel; ez 46 másodperc alatt készült el, a `.git` mérete 337 MB. **Javaslat:** a felhős klón ilyen mélységű legyen. A kapu végső futása ebben a klónban történt; az eredménye a PR leírásában áll.

Kimaradt a helyszám-kapu (F282), mert a diff nem érinti a lapot. Külön független ellenőr nem futott.

**Kontextus.** A 300 ezres küszöböt a jelölt határok elolvasása lépte át. A feladat zárólépésénél jártam, és a kérés a befejezés volt, ezért nem írtam külön átadót.

## 7. Fájlok

`eltolodasok.tsv` (a 61 tétel) · `hatar_iteletek.tsv` (705 ítélet) · `minta_iteletek.tsv` (40 + 260) · `jelzesek.tsv`, `minta40_szoveg.tsv`, `minta260_hatar.tsv` (gépi kimenet) · `meres.py` (kb. 1 perc)

## 8. Összevetés a TAGNT zárójeles jelöléseivel (a kapitány, 2026-12-23, `claude-opus-5-6`)

`proveniencia: scope=a TAGNT 48 KJV- és egyéb jelölésű csoportja és 4 NA-helye | forras=naplok/F22_TAGNT_zarojeles_sorok.md + konkordancia/TAHOT_TAGNT_README.md + Karoli_1908.tsv + KJV_teljes_szoveg.tsv | ts=manual (ítélet, 2026-12-23)`

A felhős menet ezt a két listát nem kapta meg, ezért az összevetés független próba. A listán kívüli eltolódásokról nem mond semmit.

| Lista | Hely | Szerepel a 60 tétel között | Nincs köztük, és a két szöveg határa azonos | Kimaradt |
|---|---|---|---|---|
| KJV- és egyéb jelölés | 48 | 17 | 30 | 1 |
| NA-jelölés | 4 | 3 | 1 (ApCsel 13:39) | 0 |

**A kimaradt hely az 1Thessz 2:12:** az „És kérve kértünk” a KJV-ben a 2:11-ben áll („and charged every one of you”). Ez lett az U61. Gépi jelzés nem volt rá, és egyik mintába sem esett bele; az F90 döntése (README, „Egy csoport szétvágva”) már ismerte.

**Mit jelent:** a lista valóban nem teljes, ahogy a 4. pont is mondja; az ismert helyek közül egy rövid átcsúszás maradt ki. A megfeleltető tábla előtt a rövid átcsúszásokra külön keresés kell. A 4. pont ítéletszámai (60 eltolódás, 645 téves jelzés) és az 5. pont hatásszámai (55 érdemi tétel, 97 versszám) az U61 nélkül értendők.
