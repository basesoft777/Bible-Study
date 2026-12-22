# F241 — kapitányi átadó (2026-12-22, 18:40)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_b10cb128 kapitány, 300 ezer tokennél. A csere a szerkesztő szavára történik; addig ez a session vezet. Döntések: `naplok/F241_IRANYITAS.md` D56 és utána.*

## Szálak
| Task | Session | Állás | Teendő |
|---|---|---|---|
| KI22.1 | local_57b6bb1b (helyi) | dolgozik, PR nincs | KÉSZ → merge, `kesz`; a KI22.3 és a KI22.6 erre vár |
| KI22.2 | local_63252a8d (helyi) | az ellenőr 8 eltérését javítja, köztük 2 kritikus hamis „jó” | csak akkor KÉSZ, ha ezek teszttel fedettek; utána a vak próba a kapitányé |
| KI22.9 | local_96e7aa94 (helyi, 330 ezer token fölött) | maga viszi végig, tiszta új ágon | a szórend kerete 202, amíg a 293-mal nincs név szerinti összevetés |
| KI22.13 | local_85826cc4 (helyi) | #1401, CI zöld; a teljes kapu hátravan | KÉSZ → merge, `kesz` |
| KI23.1 | local_e55dd6a2 (helyi) | #1398 draft, 10 eltérés javítása; a naplóalak illeszkedése a minőségőrhöz | KÉSZ → merge, `kesz` |
| KI16-K | local_897d48e6 (helyi, 300 ezer token fölött) | #1378; a négy lap generálása mérésre engedélyezve, egyszer, a #1404 után | a #1404 merge-éről szólni kell neki |
| KI22.3 (helyi), KI22.11, KI22.6, KI23.2 (VPS) | local_5b45d617, local_8418ffb1, local_459e7908, local_bc7f28c1 | várakozó módban, a `kesz` jelölést figyelik; high effort, auto mód | a `kesz` jelölés indítja őket |
| E26-gyorsítás | az író kapitány alágense | ág `claude/f241-e26-gyorsitas`, az összevetés fut | utána Opus-ellenőr, teljes kapu, merge |

A KI22.14 (#1393) és a KI22.8 (#1404) KÉSZ; a merge és a `kesz` alágensnél.

## Tartós tudnivalók
- **Indítás:** új szálat az app csak a szerkesztő ebben a sessionben írt szavára enged; más session üzenetére vagy háttérjelzésre csak kártya. Az elutasítást nem kerüljük meg.
- **Effort:** a saját szintnél magasabbat indításkor nem lehet adni; indítás után `set_session_effort` (jóváhagyó kártya).
- **Ellenőrzés:** csomagonként egy független kör, újraellenőrzés nincs, a javítást teszt igazolja (D46 4.).
- **Merge, tábla- és doku-PR** mindig alágensben (a szerkesztő); a `kesz` jelölés a várakozók kioldója, ezért minden merge után azonnal.
- **VPS-üzenet** nem ér ide: `python eszkozok/vps_uzenet_or.py --var` háttérben, minden jelzés után újra.
- **Ébresztő:** 45 percenként: szálak, PR-ok, VPS-üzenetek, keret. 90% heti keret fölött új szál nem indul; 95%-nál minden szál ment és megáll.
- Közös éjszakai brief és `var_kesz.sh`: VPS `~/.pardes/briefek/`; helyben az író jegyzetmappájában (`local_088f545b…/briefek/`).

## A szerkesztőre vár
- A #1399 régi ága (Sefaria-idézet a történetben): törlés.
- A #1403 (a feladatlista takarítása) merge-e.
- A további szálak (KI22.7, KI23.9, KI23.10 …) előre indítása várakozó módban; a KI24.1 Workflow-futása.

## Buktató
- A KI22.2 vak próbahelyei a gazdának nem adhatók ki; a próba előtt a helyek héber és Károli-számozását össze kell vetni, mert a jelöletlen héber szám a cikkben hibának számít.
- A reggeli jelentés gyűjtőjegyzete: a `local_088f545b…` jegyzetmappa `REGGELI_JELENTES_jegyzet.md` fájlja.
