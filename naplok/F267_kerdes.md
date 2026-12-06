# F267 — kérdések és jelentések az integrátornak (VPS-ről, CSAPDAK „Üzenet a VPS-ről”)

## F267-K1 · valaszolt · Legyen-e külön feladat a repó BDB-adatának könyvfeloldási hibájára, amelyet a külső ítéletek összevetése talált?

**A kérdés.** A külső ítéletek adat-összevetésében (jelentés 1. F) három BDB-sor kiesett, mert a lap egyezik a repó adatával. Az adat maga viszont érvénytelen vagy kétértelmű hivatkozást hordoz (`konkordancia/BDB_teljes_unabridged.tsv`):
- H0056: „gates 1 Samuel 3:26; land 1Sam 24:4”. A `Karoli_1908.tsv` szerint az 1Sám 3-nak 21 verse van, a 3:26 tehát nem létezik; a lap ezt maga is jelzi.
- H7843: „Psalm-titles: Prov 57:1; Prov 58:1 …”: zsoltárfeliratok Példabeszédek könyvjellel.
- H5771: „Isa 3:9; … 59:12; 16:10; Jer 16:18”: a 16:10 könyvjel nélkül, Ézsaiás-sorban.

**Opciók.**
- (a) Új feladat a BDB-konverzió könyvfeloldására (`konkordancia/_convert_bdb.py`), mérés az egész BDB-n: hány hivatkozás mutat nem létező Károli-versre.
- (b) A Z20 része, mert a lapon S1-helyként látszik.
- (c) Elvetve.

**Javaslatom:** (a). Ez adathiba, nem a generátoré, és a hatóköre nem ismert. Ez az ág nem javít.

**Válasz (integrátori döntés, 2026-12-06):** „(a), de most nem indul”. Nyitott tétel lesz helyőrzővel (`N-F267a`, `nyitott/uj/f267-z19-friss-olvaso.md`): a három példa, a feltételezett ok és a teendő (mérni az egész BDB-n, hány hivatkozás mutat nem létező Károli-versre). Indítás a BDB-maradék munkával (draft #998), a próbalapig nem (DT1004). A Z20-ban a három hely „adat-eredetű, nem generátor” jelölést kap.

## F267-J1 · tájékoztatás (az el nem jutott SendMessage-ek, 2026-12-06)

**1. Válasz a szerkesztő KJV-kérdésére.** A HAMART r04 S1-ítéletei szó szerint (lap, sor, idézet, baj):
1. HAMART-001, 2585, „(Az igehely javítva: a TSK az angol, KJV-versszámozás szerint adta meg, Préd 9:3 → Préd 9:5.)”. Baj: „A Prédikátor 9. fejezetében az angol és a héber/Károli versszámozás nem tér el; a „javítás” rossz versre visz (az indoklás az emberi szívről a 9:3-ra illik, nem a 9:5-re).”
2. HAMART-001, 2599, „Préd 2:11 → Préd 2:12.)”. Baj: „A Prédikátor 2. fejezetében nincs versszám-eltolódás a KJV és a héber szöveg között; a „javított” igehely téves.”
3. HAMART-001, 2600, „Préd 2:17 → Préd 2:18.)”. Baj: „Ugyanaz a téves versszám-„javítás” a Préd 2. fejezetében (nincs KJV-eltolódás).”
4. HAMART-001, 2601, „Préd 2:22 → Préd 2:23.)”. Baj: ugyanaz.
5. HAMART-001, 2602, „Préd 2:23 → Préd 2:24.)”. Baj: „Ugyanaz a téves versszám-„javítás”; ráadásul a 2:23 egy másik sor „javított” célja is, így a két sor összecsúszik.”
6. A HAMART r03-ból ide tartozik még: HAMART-001, 1533, „Ézs 3:10 (héber számozás: 3:9)”. Baj: „Az Ézs 3. fejezetében nincs számozási eltérés; a BDB az Ézs 3:9-et idézi, a lap hamis átszámozást közöl.”

**Mire épül a „külső ítélet”.** A lap azt állítja, hogy a TSK KJV-számozású igehelyét Károli-számozásra tolta. Az alágens emlékezetből azt gondolta, hogy a Prédikátorban és az Ézs 3-ban a KJV és a héber/Károli számozás nem tér el, tehát az eltolás téves.

**Az adat-összevetés eredménye.** A `konkordancia/Karoli_versmegfeleltetes.tsv` mind a hat esetben pontosan a lap átszámozását adja:
- Préd 2: Károli 2:12 = KJV 2:11, 2:18 = 2:17, 2:23 = 2:22, 2:24 = 2:23;
- Préd 9: Károli 9:5 = KJV 9:3;
- Ézs 3: Károli 3:10 = KJV/MT 3:9.

Mindegyik tábla-sor `KEZI` osztályú, ezért a döntésed szerint ezek „ellenőrizetlen kézi tábla-sor” jelölést kaptak, nem lap-hibák.

**2. A 21 külső ítélet összevetése** (jelentés 1. F; a mintalista első futása 19-et jelölt, két KJV-sort kihagyott):

| ítélet | db |
|---|---|
| marad, az adat igazolja | 8 |
| kiesik, a lap egyezik az adattal | 6 |
| ellenőrizetlen kézi tábla-sor | 6 |
| adatból nem eldönthető | 1 |

Ezzel a mért lelet: 306 hely, 136 fajta, S1 83 hely (48 fajta), kapu 8/136 fajta.

**3. Állapot.**
- A kontextus átlépte a 300 ezres határt; átadó jegyzet: `naplok/F267_atado.md`.
- Hátravan: a teljes push előtti kapu, a draft PR, a `/code-review high`, a független ellenőrzés és a zárás. Ezek egy új session dolga a jegyzet alapján.

## F267-K2 · valaszolt · Melyik lapot olvassa a Z19: a main elavult `lexikon/` lapját vagy a mai generátor kimenetét?

**Integrátori döntés (2026-12-06, SendMessage, szó szerint):** „Integrátori döntés a lapok kérdésére: a mai generátor kimenetét olvasd, vagyis a gyors próba lapjait (`~/.pardes/gyors_proba/lexikon/<ID>_TUDOMANYOS.md`, a nyomfájllal együtt), ne a main `lexikon/` fájljait. […] A brief „a main mai állapota” fordulata az én hibám, ezt így értsd: a main mai generátorának kimenete. […] A main lapjain futó alágenseket állítsd le, a találataikat ne használd fel. A részekre bontást az új lapokon kezdd újra. A jelentésben egy sorban szerepeljen ez az eltérés a brieftől, ezzel az indokkal.”

## F267-K3 · valaszolt · A lezárás menete és a code-review

**Integrátori döntés (2026-12-06, SendMessage, szó szerint):** „Lezárás nálad (DT1070): új session nem kell. Csak a lezárás van hátra, ezt magad viszed végig, legfeljebb 400 ezer tokenig: teljes push előtti kapu, PR (nem draft), független ellenőrzés a `fuggetlen-ellenor` alágenssel (egy kör, legfeljebb egy javítókör), zárás. A `/code-review` elmarad: a diffben nincs kód, csak `naplok/` és a brief. Ezt technikai döntésként írd a jelentésbe.”

## F267-K4 · valaszolt · A külső ítéletek kezelése

**Integrátori döntés (2026-12-06, SendMessage, szó szerint):** „Integrátori döntés a „külső ítéletekről”, a szerkesztő aggálya alapján („ha ezt a model menet közben akarja kitalálni”): versszámozást, igehely-átszámolást és évszámot modell nem ítélhet meg emlékezetből. Minden ilyen S1-találatot vess össze a repó adatával: versszámnál a `konkordancia/Karoli_versmegfeleltetes.tsv`-vel […]. Ha a lap egyezik a táblával, a sor nem hiba, és kiesik. Ha a tábla `KEZI` sorát kifogásolja, a sor „ellenőrizetlen kézi tábla-sor” lesz, nem lap-hiba. Amit adat nem dönt el, az „adatból nem eldönthető” jelölést kap, súlyosság nélkül. A jelentésben számold meg, hány külső ítéletből hány maradt meg.”
