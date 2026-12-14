# A 241-es generátor-gazda utódjának (gazda 4) első tételei — az integrátor (local_faea29c9), 2026-12-08

A szerkesztő jóváhagyásával (2026-12-08: „legyen igy”). A gazda 3 (local_7ff0bc5e) a G1+G9 PR megnyitásáig dolgozik, utána átadót ír; az utód a G1+G9 merge-e után ezekkel kezd, a mintaív 2–7. sora előtt.

**Mért alap (2026-12-08, main `ae72150a`, VPS, csak olvasó):** az ANTROP-001 bemenet-felmérése (a #1002 szkriptjei: `naplok/218C_ANTROP001_bemenet_felmeres.py`, `naplok/218C_ANTROP001_B04_proba.py`, az ág `claude/218c-antrop-probalap`) 2 bukó sort ad a 12-03-i 10 helyett: B04 0 (volt 7), B47 1 (volt 3), új 1.

1. **`ok_cella` névtábla-sor** (`adat/olvasoi_nevtabla.tsv`) a „a két szó nem egy mondatban áll” elutasítási okhoz (`adat/elutasitasi_okok.tsv`), a meglévő sorok mintájára (cellakezdő nagybetű: „A két szó nem egy mondatban áll”). Gépies, új olvasói mondat nincs.
2. **A B05 pillanatképe:** a #1002 ágán újramért `naplok/F123_teljesseg_ANTROP-001.tsv` (a forrássorban `strong=` mezővel) a main-be; a main-en ma a 11-03-i, `strong=` nélküli áll, azzal a B05 újra bukik.
3. **A B47 tisztázása:** az `ertelmezes` rés kézi forrássora nem nevez adatbemenetet. Kérdés: a generátor hibája (tűrnie kellene) vagy a forrásé? A próbalap szabálya „javítás nélkül”; a fagyasztott ANTROP-001 forrásához nyúlni a szerkesztő döntése → az integrátoron át, ajánlással.
4. **Újramérés** az 1–2. után (a megállás további hibát fedhet).
5. **Javaslat a szerkesztő elé (az integrátoron át):** a bemenet-felmérés gépi kapuként, a `eszkozok/lapgen/bemenet/` változásakor (mért: kb. 3 perc, csak olvas). A bekötés módja (CI-lépés vagy `push_elott.py`), ára, mely PR-okon fusson.

**Csapda:** a `adat/olvasoi_nevtabla.tsv`-t a G1+G9 is írhatja: az 1. tétel csak a G1+G9 merge-e után, sorban.

A #1002 lezárva, a mérés eredményével (megjegyzés a PR-on).
