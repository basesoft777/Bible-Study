# KÉSZ — KI16.1–KI16.3 (mérő-gazda, Sonnet 5.5, 2026-12-21)

Vizsgalista: 34 sor, mind MEGTALÁLT (generátor 12 + adat 20 + próza 2). Az I26 az 1442-es helyével áll (kapitányi döntés); az 1444 megjegyzéssel (állandó lábjegyzet, :887), a vizsgalista-fájlhoz nem nyúltunk. A lapok: `D:/Claude/scratch-ki14/lap` (KI14-előnézet). Számlálók a KI14-lapon: generátor 18 / adat 55 / próza 2 találat.

## #1351 KI16.1 — fej dca7bd606 — CI 10 zöld
- Lelet (Opus-ellenőr): LXX-TOKEN betű-részsorozat álpozitív (אָדָם/הָאֲדָמָה) + gyenge gyök álnegatív, OSHL-BDB nem héber állított gyök kimarad, F-TART rövid versalak/pontosvessző nem párosít.
- Javítás: 8a8b551e8 (mindhárom), dca7bd606 (LXX-TOKEN ragok/előtagok: ארור~ארורה, קרא~קראתי találat; השמים~מים nem).
- Bizonyíték: 49 teszt zöld; `--proba-ki15` 12/12; szamlalo-ellenor végső mérés: pontosság 18/18 (VALÓDI 18, ÁLPOZITÍV 0), teljesség 15/15, ÁLNEGATÍV 0 (TSV: `D:\Claude\scratch-ki16\ellenorzes\KI16-1_generator_vegso.tsv`). Két vizsgalistán kívüli új hely: TEREMT 1232, ANTROP 1359 NEV-DOMAIN; ANTROP 283 KI-ATLAG (157 helyett 158).
- Nyitott kockázat (KU6): az igehely-tábla tartománykulcsú sorait (`1Móz 4:10-11`) a LXX-TOKEN nem bontja versekre (9 HAMART-sor; ma nincs kimaradt hiba); gyenge gyökök (III-ה, I-נ, üreges) és ש-előtag álnegatívok, a modulfejben dokumentálva; F-TART tanú-sor (1418, 784, 848) szigorú olvasatban nem önálló hiba (pár = egy lelet).

## #1352 KI16.2 — fej 9e2f4e558 — CI 10 zöld
- Lelet: (mérés) USZ-ONOMA 1444 lábjegyzet-álpozitív + `.ures` változat álnegatív; L11 `mindket_alak` álpozitívok (`בח ׳דבק`, `׳וְשׁ אַרְצָה`); K-INDOK H6 és L12 `מפגי` álnegatív; kulcslista sha-ellenőrzés hiányzott. Végső mérés: a gépi „előre álló” L11-kizárás szivárgott (mintán 5/56 = 8,9% erős hibás kizárás; a 253-ban ≥11 hibás).
- Javítás: 64844b7b0 (USZ 1442/884/1041/.ures, H6, `מפגי`, `lista_friss` sha rc 3), a717dd44e (szűkítés), 9e2f4e558 (a gépi kizárás ALAPBÓL KI, opcionális `--kizar-elore` mögött; kizárás csak a kézi lista).
- Bizonyíték: 26 teszt zöld; `--proba-ki15` 20/20 (I26: 1442); szamlalo-ellenor (64844b7b0): pontosság 51/51 VALÓDI (ÁLPOZITÍV 0, NEM ELDÖNTHETŐ 4), teljesség 28/28; találat 28/22/4/1 = 55 (HAMART/ISTENTISZT/TEREMT/ANTROP).
- **A kapu kivételei (kizárási lista, `naplok/KI16_meres/adat/l11_kizart_kezi.tsv`, 4 kulcs, soronként):**
  1. `בח ׳רבק` — 2Kir 3:3: a TAHOT-vers sorrendje a lap sorrendje (בְּחַטֹּאות … דָּבֵק); csak a rövidítésjel (׳) csúszott el, megfordítás nem igazolt.
  2. `׳וש ארצה` — 1Móz 38:9: וְשִׁחֵת אַרְצָה a lap sorrendje; csak a rövidítésjel csúszott el.
  3. `׳מש מטה` — Péld 15:24: מִשְּׁאוֺל מָטָּה a lap sorrendje (a committolt lexikon/ két igazolt esetének egyike).
  4. `׳הש רים` — Jer 49:9: הִשְׁחִיתוּ דַּיָּם a lap sorrendje (ugyanaz).
  Mind szamlalo-ellenor ítélet (2026-12-21), TAHOT-igazolt.
- Nyitott (KU6): (a) L11: a forrássor 5689 kulcsából a mért szivárgás miatt nincs gépi kizárás; a jelolt_marad sorok ~10%-a helyes sorrendű (NEM mind fordított) — a kulcslista a KI16.7 javítójának a hatókörét adja (a lapon 19/9/4/1 találat, a vizsgalistán 7); (b) NEM ELDÖNTHETŐ L11-találatok: `בִשׁ ׳קָרָנו` (Zsolt 75:2), `הָאֲדֻמָּה בַּמְּעָרָה` (konjektúra, a TAHOT-ban nincs), `לוֺ עָשָׂח-val` (a TAHOT mindkét sorrendet tartalmazza), `ת מַעְיְנוֺת ׳רַבָּה` (leggyengébb VALÓDI); (c) THAYER-OCR H12 NEM ELDÖNTHETŐ (a nyomtatott Thayer nincs a repóban; a minta marad a vizsgalista miatt); (d) `lista_friss` csak a bdb_forras_javitas.tsv sha-ját veti össze (a TAHOT, a BDB-szöveg, a bdb_vers_jelentes.tsv változását nem); (e) az L12 megerősített lista (11 alak, részben kézi eredet), nem általános szűrő.

## #1353 KI16.3 — fej d9911f6a8 — CI 10 zöld
- Lelet (Opus-ellenőr): a modulfej igazolatlannak írta az I22-t („א׳ = más isten”) — a kapitány döntése szerint az I22 régi mondata HAMIS (a BDB 4. jelentése egy isten nevén hívást idéz); szöveg szerinti duplikátumszűrés elnyelte a második előfordulást.
- Javítás: d9911f6a8 (a modulfej a döntést rögzíti; span-alapú szűrés).
- Bizonyíték: 21 teszt zöld; `--proba-ki15` 2/2 (H37 3145, I22 1086), `--adat-ellenorzes` (571, 71) EGYEZIK; szamlalo-ellenor: H37 VALÓDI (lap 681. sora is 571-et ír; az 573 az F123 elavult értéke), pontosság 1/1.
- Újraellenőrzés a javított különbségre: RENDBEN (Opus-ellenőr).
