# F241 — kapitányi átadó (2026-12-22, 17:20)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_67e23cdb kapitány, 300 ezer tokennél. A cserét a szerkesztő kérte (2026-12-22: „Mehet a csere”). A döntések: `naplok/F241_IRANYITAS.md` D56.*

## Élő szálak (a KI22 és a KI23 első taskjai)
| Task | Session | Gép | Állás 17:20-kor |
|---|---|---|---|
| KI22.1 | local_57b6bb1b-3c34-4ef7-a1cf-945ffbb0d3f1 | helyi | a kódoló ír; a `pontcim` 681/90 eltérésének oka a KÉSZ-be kerül |
| KI22.2 | local_63252a8d-7f5d-4d40-a40e-e10bcf42bdfe | helyi | a kódoló ír; a javított próbahely-lista a main-en (#1394) |
| KI22.9 | local_96e7aa94-339d-44b1-9f55-58f60f8316db | helyi (a tanúarchívum csak itt van) | dolgozik |
| KI22.13 | local_6ca02925-50e5-4ff9-9b8b-ef7116f404c0 | helyi | dolgozik; a KI22.14 már nem az övé (üzenetben megkapta) |
| KI23.1 | local_e55dd6a2-d5c4-41d6-a95f-251537794f0a | helyi | a kódoló ír |
| KI22.12 | local_1348d2de-267d-4fff-a5b2-2a3817eb5df9 | VPS | #1395, CI zöld, az Opus-ellenőr és a teljes kapu hátravan; az `adat/proza_forras.tsv`-t a KI16.8 hozza létre, itt csak kód és teszt |
| KI22.14 | local_57208905-72e2-41a0-becc-ee67de4f21d2 | VPS | #1393, CI zöld, az Opus-ellenőr és a teljes kapu hátravan |
| KI22.8 | local_cc6917b3-0fb1-4ad6-9ba8-e9250be33bc0 | VPS | megkapta az indulási jelet; a végső mérése előtt húzza be a main-t |
| KI16.7-M | local_d9f6c774-6b7a-4e50-b61e-5d8412088a4c | helyi | a #1392 bent; most a követő PR-t írja (`adat/hibaokok.tsv` három sora 38/14/3, `szamlalo_meresek.tsv:44-46`) |

A briefek: a közös jegyzetmappában (`local_e0ec1327…`, `KI22_*_brief.md`, `KI23_1_brief.md`), a VPS-en a `~/.pardes/briefek/` alatt.

## Beolvasztásra vár (a merge a kapitányé: zöld CI, zöld teljes kapu)
- **Ma beolvadt:** #1391 (KI16.5 `kesz`), #1392 (a javított mérő), #1394 (próbahely-lista, D56).
- **Sorban** (lezárt ellenőri kör is kell; dokumentum-PR-on a CI adja a teljes kaput): #1393, #1395, utána a mérő követő PR-ja.
- **#1378** (a foltozást kizáró kapu; gazdája local_897d48e6-b07f-4483-987e-fec0cc85e89d, áll): a CI-je piros (`e2_e37`). Ugyanazokat a táblákat írja, mint a mérő követő PR-ja, ezért annak a beolvadása után kell szólni, hogy húzza be a main-t.
- **Nem olvad be:** #1349 (a tartalma a KI16.8 bemenete, D56).

## Első lépések
1. Modell-ellenőrzés (`claude-opus-5-6`).
2. Cím közlése a táblázat kilenc sessionjével: „a kapitány mostantól <id>; minden KÉRDÉS/ÁLLAPOT/KÉSZ oda megy”.
3. `python eszkozok/terv_futtat.py szabad 241 --taskok`, és a nyitott PR-ok állása.
4. A kész PR-ok beolvasztása: `python eszkozok/merge_kesz.py <PR>`; utána a felszabaduló taskok indítása (D56: külön sorrend-kérdés nélkül).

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
- A jegyzet-leltár (`jegyzet_leltar.py --kapu`) 304 kinti fájlt jelez; ezek korábbi sessionök jegyzetei, nem e csere maradékai.
- Heti keret 17:15-kor: 76%, december 26-án indul újra.
- Futó háttérfolyamat ettől a sessiontől nincs.
