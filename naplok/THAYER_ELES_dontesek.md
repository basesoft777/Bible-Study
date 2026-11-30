# THAYER_ELES — integrátori döntések (2026-11-30)

*Forrás: az integrátor („Integrátor 2026-11-30 délután (csere)”) üzenete a #888 merge-e után; szó szerint.*

**D1 (2026-11-30)** A 83 hiányos szakaszú Strong újrafordítása (A10) – döntés: indulhat, a #888 merge-e után új ágon a main-ről, Batch API-val, ugyanazzal a menettel – indok: a szerkesztő 120 USD-os összplafonján belül marad (98,79 + 8–11 ≈ 107–110 USD), és a fordítás befejezéséhez tartozik. A szerkesztő szava: „Folytasd a Thayer fordítást batch apival , a szokásos módon egy új sessionban.” Kemény határ: ha a mért kumulatív költség eléri a 115 USD-t, megállsz és szólsz.

**D2 (2026-11-30)** A 19 kétszer bukott Strong – döntés: harmadik gépi próba nincs; ugyanabban az ágban kézzel fordítod őket, `manual` proveniencia, a modell mezőbe a tényleges modellneved; amelyiknél a forrás maga hibás vagy eldönthetetlen, az üres marad, jelölve, és listán jön vissza hozzám – indok: hiányt nem töltünk gyenge anyaggal (CLAUDE.md 3. szabály).

**D3 (2026-11-30)** A `thayer_jelolt/teszt_lanc.py` 2 hibája – döntés: javítva, külön commitban ugyanebben az ágban (a teszt elvárása az adathoz, ha az adat a helyes; ha az adat hibás, szólsz) – indok: talált hiba nem maradhat „majd egyszer”.

## Állapot (végrehajtás)
- D1: **végrehajtva** (2026-11-30): az A10 79 Strongja gépi úton, 4 kézi úton kész; mért 13,8017 USD, kumulatív 112,5903 USD (< 115 kemény határ; a másik session duplikált, lemondott adag710-indításával a becslés szerint ~120,9–122,9 USD, ez az integrátor szerint a szerkesztő 120 USD-s keretét valószínűleg meghaladja; a plafon-döntés a szerkesztőé). A `lista`: mind az 5 426 Strong `kesz`. Napló: `THAYER_ELES_naplo.md` A10.
- D2: **végrehajtva**: a 19 kétszer bukott Strong + az A10 4 bukottja kézzel kész (23/23), üres 0; `manual` proveniencia a `megjegyzes`-ben, `modell` = `claude-sonnet-5-5`. Napló: D2.
- D3: **végrehajtva**, külön commitban: a sigla-tábla számoszlopai gépi frissítve, a Szolista-teszt elvárása az adathoz igazítva (az adat a helyes). Napló: D3.
