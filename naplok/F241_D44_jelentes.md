# F241-D44 — jelentés (#1295)

A dokumentum-PR-ok ellenőr nélkül, CI-vel és gépi kapukkal mennek; két új kapu került be: E53 (szabálymaradék) és E54 (vitatott-forrás lenyomat). Az első ellenőri kör 3 valódi eltérést talált, mindhárom javítva; az újraellenőrzés RENDBEN. Tesztek: `test_szabalyok` 409 OK, `teszt_ellenor_modell_or.py` 17 OK.

Alap: a szerkesztő, 2026-12-20, a kérdésre „Vezessük be a kockázat szerinti ellenőrzést?”: „Igen, vezesd be”. Kapitány: `claude-opus-5-5`; kódolás: Sonnet-alágens; ellenőr: `fuggetlen-ellenor` (Opus), a D44 3. esete szerint konkrét kérdésekkel.

## Független ellenőrzés — 1. ellenőrzés

Tartomány: 4f5af5ed0..4293540d1 · szint: teljes · eredmény: `ELTÉRÉS: 3 tétel`

1. (súlyos) E53: a „felülír” sorkivétel túl tág; a `MUNKAMENET.md:262` („600 ezer”) és `:259` („high”) sora a nem kapcsolódó „felülírható” szó miatt mentesült volna — épp a #1288 két mintája.
2. A D44 adat-PR útja nem járt végig: a hook engedte a Sonnetet, de a `.claude/agents/fuggetlen-ellenor.md` 0. pontja modelleltérésnél megállítja az ellenőrt.
3. A `pr-kor.md` 4., 6., 7. lépése és a leírása „(Opus)”-t és kötelező RENDBEN-t írt, ellentmondva a D44 3(a)–(b)-nek; a DT1127 viszonya és a workflow/settings fájlok besorolása nem volt rendezve.

Rendben talált pontok: az E53 többi része (diffbeli döntésfájl, head-alak, figyelmeztetés bejelentés nélkül), az E54 (kulcsváltás, nyers UTF-8 SHA-256, `split('\t')`), a hook (`--proba` futtatások), a `futtat.py` (`--valtozott` a CI-ben), a SEMA 2.58/3.11 és az E37.

Besorolás (a kapitány): mindhárom javítandó. Javítás: `f8042979a` (E53: kivétel csak a „…” idézeten belüli előfordulásra, 4 új teszt), `12b65ee98` (ellenőr-definíció 0. pont; `pr-kor.md` 4., 6., 7. lépés és 3(a); D44: a DT1127 ellenőrhöz kötött marad, ellenőr nélküli dokumentum-PR-t a kapitány olvaszt).

## Független ellenőrzés — 2. ellenőrzés

Tartomány: 4293540d1..12b65ee98 · szint: teljes · eredmény: `RENDBEN`

a) Mindhárom tétel megszűnt. b) Nem idézett maradék nem csúszik át; a sorvégen nyitva maradó és az ASCII-idézet HIBA (biztonságos irány); maradó korlát: ha az elavult szabály maga is „…” idézet, a kapu átengedi; a több sorra tört idézet hamis HIBA-t adhat. c) A `kockázat: adat-minta` sor nélkül nincs Sonnet-út. Helyi `futtat.py --valtozott`: E37 0, E54 0, E53 egy FIGYELMEZTETÉS (e PR szabálysorai `Régi alak` bejelentés nélkül változtak; nem a kapu hibája).

## Követő

- Az E53 maradó korlátja (idézetként álló elavult szabály; több sorra tört idézet) — feljegyzés, nem tétel.
- MiniMax-m4 mint ellenőr: összevető próba ugyanezen az első commiton (a szerkesztő, 2026-12-20: „most teszteljük”, „Csak egy PR-on”); eredménye külön naplóba.
