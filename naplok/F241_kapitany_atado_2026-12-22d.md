# F241 — kapitányi átadó (2026-12-22, 17:10)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_67e23cdb kapitány, 300 ezer tokennél. A cserét a szerkesztő szava indítja; addig ez a session vezet. A döntések: `naplok/F241_IRANYITAS.md` D56.*

## Élő szálak (a KI22 és a KI23 első taskjai)
| Task | Session | Gép | Állás 17:10-kor |
|---|---|---|---|
| KI22.1 | local_57b6bb1b | helyi | a kódoló ír; a `pontcim` 681/90 eltérésének oka a KÉSZ-be kerül |
| KI22.2 | local_63252a8d | helyi | a kódoló ír; a próbahely-lista javítása a #1394 |
| KI22.9 | local_96e7aa94 | helyi (a tanúarchívum csak itt van) | dolgozik |
| KI22.13 | local_6ca02925 | helyi | dolgozik; a KI22.14 már nem az övé (üzenetben megkapta) |
| KI23.1 | local_e55dd6a2 | helyi | a kódoló ír |
| KI22.12 | local_1348d2de | VPS | a kódoló ír; az `adat/proza_forras.tsv`-t a KI16.8 hozza létre, itt csak kód és teszt |
| KI22.14 | local_57208905 | VPS | #1393, CI fut |
| KI22.8 | local_cc6917b3 | VPS | készenlétben; a #1391 és a #1392 beolvadása után kell neki jelezni |
| KI16.7-M | local_d9f6c774 | helyi | #1392, CI zöld, a teljes kapu a VPS-en fut |

A briefek: a közös jegyzetmappában (`local_e0ec1327…`, `KI22_*_brief.md`, `KI23_1_brief.md`), a VPS-en a `~/.pardes/briefek/` alatt.

## Beolvasztásra vár (a merge a kapitányé: zöld CI, zöld teljes kapu)
1. **#1391** (KI16.5 `kesz`, 37 becslés): CI zöld, a teljes kapu a VPS-en fut (`~/.pardes/tabla_ki16_kesz/push_elott.log`; munkafa: `~/wt-tabla-ki16-kesz`).
2. **#1392** (a javított mérő): újraellenőrzés nincs (D46 4.). A beolvadása után három jelzés megy: a KI22.8-nak indulás; a local_d9f6c774-nek az Opus 9. követő PR-ja (`adat/hibaokok.tsv` három sora 38/14/3, `szamlalo_meresek.tsv:44-46`); a #1378 kapugazdájának (local_897d48e6), hogy húzza rá a main-t (a CI-je ma piros).
3. **#1393** (KI22.14) és **#1394** (próbahely-lista és ez az átadó).

## A kapitány hátralévő dolgai
- **KI22.2 vakpróba:** öt további hely a 455 igazolt igehelyből, amelyet a gazda nem ismer (terv 3.4, 2. pont). A `c666ad894` szakasztábláján előbb ellenőrizendő mind az öt, mert a lista két sora is téves volt.
- **Következő tábla-PR:** a kész taskok `kesz` jelölése; a KI16.8 `irhato` mezője kapja meg az `adat/SEMA.md`-t (az új tábla leírása miatt). A KI16.6 nem jelölhető: a D56 óta a KI23.6-ra vár.
- **KI16.5 típusú kész-jelöléshez** a mért lapok a `D:/Claude/scratch-ki16` alatt vannak (fej: 83e3c3c); a régiek: `D:/Claude/scratch-ki16_1f615d2`.
- **KI22.3** a KI22.1 után: előbb a szerkesztő Workflow-jóváhagyása, a mondata doku-PR-ral a sorba.
- **Gépelosztás a következőkre:** VPS: KI22.6, KI22.11; helyi: az adatláncok a KI23.2-től, KI22.3, KI24.1.

## Buktatók
- A `start_session` prompt legfeljebb 1500 karakter; a brief fájlba megy.
- Másik session jelzésére az app nem enged új szálat indítani, csak kártyát; a szerkesztő szavára indul.
- A `terv_futtat.py` indító szövege a D40-re és a régi kiadási tervre mutat; a D56-ot és a `naplok/F241_EGYADAT_TERV_2026-12-22.md`-t kézzel kell beírni.
- A mérő effortját (`high`) indítás után külön kell beállítani.
