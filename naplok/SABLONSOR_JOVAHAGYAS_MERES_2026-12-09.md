# A lapon megjelenő jóváhagyatlan sablonsorok mérése (DT1126; 2026-12-09)
*Az integrátor (local_b40a6dd8) indította, alügynök mérte, csak olvasással (a VPS ~/.pardes/f286/main nyomai, az origin/main sablontáblája). Az irányadó értelmezés az A (a `var` jóváhagyatlan); a B csak tájékoztató, mert az integrátori jóváhagyás a szerkesztő felhatalmazásán áll (IRANY.md 1. pont: „te hagyod jóvá”).*

Mért lelet: a három próbalap TUDOMÁNYOS nézetében a gépi sablonmondatok (nyomfajta `sablon`) közül jóváhagyatlan sablonkulcsból jön: TEREMT-001 56/502 kulcs (126/2465 hely, 88/706 lapsor), HAMART-001 63/703 kulcs (163/8595 hely, 120/2020 sor), ISTENTISZT-001 53/628 kulcs (146/3153 hely, 94/973 sor); a három lapon együtt 89 különböző jóváhagyatlan kulcs (szigorú értelmezéssel 151).

# Sablonsor-mérés (DT1126): hány gépi mondat jön jóvá nem hagyott sablonsorból

## A jóváhagyás szabálya (SEMA.md 2.67)
Idézet: „`eredet` — a régi generátor szimbóluma, ahonnan a mondat betűre átjött, vagy `uj` (új vagy javított mondat). `dontes` — az `uj` mondat jóváhagyása: a felhasználó szava dátummal, vagy `var` (jóváhagyásra vár).” és „Az `eredet=uj` sorokat a felhasználó hagyja jóvá; a betűre átvett mondat nem igényel jóváhagyást.”

Két értelmezés (a séma nem mondja ki, hogy az integrátor döntése „a felhasználó szava”-e):
- **A (alap):** jóváhagyatlan = `eredet` `uj`-val kezdődik (az `uj (megjegyzés)` alakok is) ÉS `dontes=var`. Minden más sor jóváhagyott, a betűre átvettek is. A `-` dontes-ű `uj` sorok (cim.szamozott, cim.alpont) jóváhagyottnak számítanak.
- **B (szigorú):** `uj` sor jóváhagyott, csak ha a `dontes` szerkesztői szót idéz (`a szerkesztő, …`, `(a szerkesztő, …`). A `var`, a `-` és a „szerkesztői döntés (az integrátor …)” (csak integrátori, szerkesztői idézet nélkül) jóváhagyatlan.

Táblaállapot: `origin/main` `adat/lapgen_sablonok.tsv`, 1159 sor, ebből 552 `uj`-kezdetű eredet, 132 `dontes=var` (ebből 122 pontosan `uj`, 8 `uj (…)`, 2 betűre átvett `_hatter_sorok…` sor — ez utóbbi kettő nem számít jóváhagyatlannak, és a lapokon nem is fut).

## Mérés — TUDOMÁNYOS nézet, `sablon` fajtájú hely (nyom: `hely` sor, `fajta=sablon`)
Egység: „hely” = nyomsor (egy mondat egy lapon), „sor” = különböző lapsorszám (egy sorban több gépi mondat lehet). Kulcs = különböző sablonkulcs.

| Lap | összes kulcs | összes sor | összes hely | A: jóvah.atlan kulcs | A: sor | A: hely | B: jóvah.atlan kulcs | B: sor | B: hely |
|---|---|---|---|---|---|---|---|---|---|
| TEREMT-001 | 502 | 706 | 2465 | 56 | 88 | 126 | 103 | 229 | 386 |
| HAMART-001 | 703 | 2020 | 8595 | 63 | 120 | 163 | 116 | 286 | 481 |
| ISTENTISZT-001 | 628 | 973 | 3153 | 53 | 94 | 146 | 96 | 232 | 394 |

Egyedi kulcs a három lapon együtt: A 89, B 151. Az összes táblabeli kulcs ismert (nincs nyombeli kulcs a táblán kívül).

Egyéb nézet (KIZARASOK): a `kz.forrassorok.kereses` kulcs jóváhagyatlan (`var`), laponként 3 helyen (TEREMT 52, HAMART 267, ISTENTISZT 189 sablonhely közül); más jóváhagyatlan kulcs nincs.

## Megjegyzések
- A jóváhagyatlan helyek többsége kis, ismétlődő mondat: d11.elem.*, e2.igazolas.heber, k3.forras*, kolofon.megjeloles.*, s4.p12.*, d13.egyen.torzs (HAMART 27, ISTENTISZT 12 sor). A teljes lista a `sablonsor_meres.tsv`-ben.
- A B-értelmezés különbsége (+62 kulcs): az integrátor által jóváhagyott `uj` sorok (szerkesztői idézet nélkül) és 2 `-` dontes-ű sor (cim.szamozott, cim.alpont).
- A „hely” nem egyenlő a látható mondatok számával, ha a nyomban egy `hivas` több helyre bomlik; a hely a `hely` nyomsorok száma (az `eszkozok/lapgen_helyszam.py` is így olvassa).

## Proveniencia
scope=TEREMT-001, HAMART-001, ISTENTISZT-001 TUDOMANYOS és KIZARASOK nézet, nyom `fajta=sablon` hely sorai; sablontábla `origin/main:adat/lapgen_sablonok.tsv` | forras=VPS `~/.pardes/f286/main/lexikon/<ID>_nyom.tsv` (main c8237d4e, F285 utáni generátor; másolat a scratchpad `nyom/` mappájában), `adat/SEMA.md` 2.67, szkript `sablonsor_meres.py` | ts=2026-12-09
