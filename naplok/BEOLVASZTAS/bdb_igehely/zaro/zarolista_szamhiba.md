# A zárólista rögzített számhibája: H4671/7 és H8382/5 (2026-12-25, claude-opus-5-6)

**Mért lelet: a `NYITOTT_KELL` két eleme hivatkozás-sorszám, nem szakaszszám; a két hely névvel nyitva van (H4671/2, H8382/4), a jelzés téves.**

proveniencia: scope=NYITOTT_KELL két eleme | forras=origin/claude/f241-egyadat-gyujto@1009be17e eszkozok/zarolista.py + nyitott.tsv + adat/bdb_vers_jelentes.tsv + adat/bdb_szakaszok.tsv | ts=2026-12-25

## A hiba helye
`eszkozok/zarolista.py` 1352. sor (gyűjtőág `1009be17e`; bekerült: `01572b0ea`):

- most: `NYITOTT_KELL = {'bdb_igehely': ('H4671/7', 'H8382/5', 'H3190/', 'H6213/15', 'H1931/13', 'H4758/5')}`
- helyesen: `NYITOTT_KELL = {'bdb_igehely': ('H4671/2', 'H8382/4', 'H3190/', 'H6213/15', 'H1931/13', 'H4758/5')}`

A `szuro_nyitott` (1355. sortól) a `strong/szakasz` alakot veti össze a nyitott lista `sorszam` oszlopával, amely a `bdb_szakaszok` szakaszszáma.

## Honnan jön a szám
`~/.pardes/briefek/KI23_5_dontesek.md`, „Új tételek a KI23.7 olvasásából”: „H4671/7 → Hós 13:3; H8382/5 → Én 4:2: … név szerint NYITVA”. Ez a KI23.7 olvasásának (`bdb_jel/OLVASAS_70_JELENTES.md` 27–28. sor) számozása: a `bdb_vers_jelentes.tsv` hivatkozás-sorszáma. Az `ELLENOR_KI23_5.md` 41. sora átvette, az eszköz onnan.

| hely | bdb_vers_jelentes (hivatkozás) | bdb_szakaszok (szakasz) | nyitott.tsv | régi → javasolt |
|---|---|---|---|---|
| H4671 | 7. sor: „Hosea 13:8” | 2 | 70. sor: sorszam 2, angol | Hosea 13:8 → Hosea 13:3 |
| H8382 | 5. sor: „Song 5:2” | 4 (Hiph`il) | 71. sor: sorszam 4, angol | Song 5:2 → Song 4:2 |

A H4671 7. szakasza nem is létezik; a H8382 5. szakasza egy másik szó utalása („תֹּאֲנָה … see III. אנה”).

## Ellenőrzés
A mai `nyitott.tsv`-n a mai hatos listából kettő hiányzik (H4671/7, H8382/5), a javítottból egy sem. A többi négy elem jó. A `teszt_zarolista.py` a `Z.NYITOTT_KELL`-t olvassa, saját másolata a két számról nincs; a tesztet a javítással nem futtattam.

Közös fájl: a zárólista gazdája javítja. A `nyitott.tsv`-t ezért átszámozni nem szabad.
