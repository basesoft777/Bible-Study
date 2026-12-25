# X11 — az X11-ből kikerült rövidítőjel-helyek vak mintája (a `vak_x11.py ertekel` állítja elő; kézzel nem szerkeszthető)

# proveniencia: scope=az X11-ből kikerült helyek vak mintája, angol és magyar | forras=vak_x11.py ertekel + vak/kulcs_x11.tsv@b42892073b56 + vak/valasz_x*.tsv | ts=2026-12-25

**A populáció 543 helyéből 1 volt maga is régi `ket_jel`-hely** (cellaszomszéd: 538, nem dönthető: 4): a minta túlnyomórészt olyan helyeket mér, amelyek csak a megváltozott cella azonos alakja miatt számítottak X11-nek.

## Kettős mérce (nyelvenként mindkettő kell; küszöb ≥98%; `nem_dont` és `egyik_sem` nem helyes)

- **véletlen**: a véletlen minta, legalább 50 ítélt;
- **kétválasztós**: a véletlen minta valódi szomszéddal versengő tételei + `X11P`, legalább 50 ítélt (vagy mind, ha a még nem ítélt ilyen hely ennél kevesebb).

| nyelv | véletlen: helyes/ítélt | arány | | kétválasztós: helyes/ítélt | arány | | mérce |
|---|---|---|---|---|---|---|---|
| angol | 50/50 | 100.0% | eléri | 50/50 | 100.0% | eléri | **eléri** |
| magyar | 49/50 | 98.0% | eléri | 49/50 | 98.0% | eléri | **eléri** |

## A populáció a másik alak típusa szerint

| nyelv | típus | összes | már ítélt | húzható |
|---|---|---|---|---|
| angol | megelozo | 7 | 0 | 7 |
| angol | kovetkezo | 69 | 3 | 66 |
| angol | jel_helye | 70 | 1 | 69 |
| angol | nem_kepezheto | 0 | 0 | 0 |
| magyar | megelozo | 9 | 0 | 9 |
| magyar | kovetkezo | 198 | 5 | 193 |
| magyar | jel_helye | 190 | 2 | 188 |
| magyar | nem_kepezheto | 0 | 0 | 0 |

## Csoportonként (minta, jelcsoport)

| nyelv | minta | csoport | helyes/ítélt | arány |
|---|---|---|---|---|
| angol | X11P | G1 | 17/17 | 100.0% |
| angol | X11P | G3 | 1/1 | 100.0% |
| angol | X11P | JAHVE | 3/3 | 100.0% |
| angol | X11V | JAHVE | 1/1 | 100.0% |
| angol | veletlen | G1 | 32/32 | 100.0% |
| angol | veletlen | G2 | 1/1 | 100.0% |
| angol | veletlen | G3 | 2/2 | 100.0% |
| angol | veletlen | JAHVE | 15/15 | 100.0% |
| magyar | X11P | G1 | 29/29 | 100.0% |
| magyar | X11P | JAHVE | 2/2 | 100.0% |
| magyar | X11V | G1 | 2/2 | 100.0% |
| magyar | X11V | JAHVE | 1/1 | 100.0% |
| magyar | veletlen | G1 | 27/27 | 100.0% |
| magyar | veletlen | G2 | 1/1 | 100.0% |
| magyar | veletlen | G3 | 4/4 | 100.0% |
| magyar | veletlen | JAHVE | 17/18 | 94.4% |

## Rétegenként (minta, réteg)

| nyelv | minta | reteg | helyes/ítélt | arány |
|---|---|---|---|---|
| angol | X11P | cellaszomszed | 21/21 | 100.0% |
| angol | X11V | bizonytalan | 1/1 | 100.0% |
| angol | veletlen | cellaszomszed | 50/50 | 100.0% |
| magyar | X11P | cellaszomszed | 31/31 | 100.0% |
| magyar | X11V | bizonytalan | 3/3 | 100.0% |
| magyar | veletlen | cellaszomszed | 48/49 | 98.0% |
| magyar | veletlen | valodi | 1/1 | 100.0% |

## A másik alak típusa szerint (`jel_helye`: nincs szomszéd héber szó, a tétel könnyű)

| nyelv | minta | alt_tipus | helyes/ítélt | arány |
|---|---|---|---|---|
| angol | X11P | kovetkezo | 21/21 | 100.0% |
| angol | X11V | jel_helye | 1/1 | 100.0% |
| angol | veletlen | jel_helye | 21/21 | 100.0% |
| angol | veletlen | kovetkezo | 25/25 | 100.0% |
| angol | veletlen | megelozo | 4/4 | 100.0% |
| magyar | X11P | kovetkezo | 30/30 | 100.0% |
| magyar | X11P | megelozo | 1/1 | 100.0% |
| magyar | X11V | kovetkezo | 2/2 | 100.0% |
| magyar | X11V | megelozo | 1/1 | 100.0% |
| magyar | veletlen | jel_helye | 31/31 | 100.0% |
| magyar | veletlen | kovetkezo | 16/17 | 94.1% |
| magyar | veletlen | megelozo | 2/2 | 100.0% |

## Rétegenként, minden minta együtt (nem véletlen minta: tájékoztató)

| nyelv | réteg | helyes/ítélt | arány |
|---|---|---|---|
| angol | valodi | 0/0 | n/a |
| angol | cellaszomszed | 71/71 | 100.0% |
| angol | bizonytalan | 1/1 | 100.0% |
| magyar | valodi | 1/1 | 100.0% |
| magyar | cellaszomszed | 79/80 | 98.8% |
| magyar | bizonytalan | 3/3 | 100.0% |

## Kontroll

| nyelv | helyes/ítélt | arány |
|---|---|---|
| angol | 9/9 | 100.0% |
| magyar | 9/9 | 100.0% |

## Nem egyező tételek (1)

### 1522977e57 — H8034, magyar, veletlen, JAHVE, réteg: cellaszomszed

- hely: `szotar=BDB|strong=H8034|entry_id=H8034|jelentes_szam=teljes|mezo=forditas_hu`, előfordulás 17
- környezet: er 14:7, 21; Ez 20:9, 14; Ézs 48:9; 66:5; Zsolt 25:11; 31:4 és máshol; a ׳שׁ ׳י hatalmas cselekvő, בְּשִׁמְךָ הוֺשִׁיעֵנִי 54:3 (|| בִּגְבוּרָֽתְךָ), vö. 124:8; a ⟦י י⟧-ról ׳מַלְאַךָ ezt mondja: שְׁמִי בְּקִרְבּוֺ 2Móz 23:21 (E); a הַשֵּׁם a 3Móz 24:11-ben valószínűleg írnoki helyettesíté
- 1: י י׳
- 2: י׳ י (a kulcs szerinti)
- válasz: nem_dont
- indok: mindkét י = יהוה (a beszélő י׳ és a מַלְאַךְ י׳), mindkettő jelet kíván; a szakaszból nem dönthető el, melyiké hiányzik
