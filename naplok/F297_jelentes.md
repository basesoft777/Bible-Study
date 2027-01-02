# F297 — ANTROP-001: jelentés

**Mért lelet (AN1, 2027-01-02): a szópárra 0 új igehely; nyolc kötelező bemenet hiányzik: hatra pótlás (ebből kettő a meglévő tanulmányokból), kettőre kivétel a javaslat; a szerkesztő válaszára vár (AS1).**

*Modell: claude-opus-5-6 (gazda), a kód Sonnet-alágensben. Adattábla nem változott.*

## Az ellenőrző keresés a 2026-11-03-i méréshez képest
| Háló | Akkor | Most | Eltérés |
|---|---|---|---|
| szópár (héber és görög szöveg) | 71 | 71 | 0 új, 0 kiesett |
| Károli-szó (lélek, lelki, szellem, szellemi) | 1072 | 1088 | lent |
| szótárak (BDB, Thayer) | 1359 | 1364 | 11 új, 6 kiesett; a szótári versszámok javítása óta |

- **Károli-háló.** Az első mai futás 1056 verset adott, mert a `teljesseg_meres.py` `karoli_egyezik` a nagybetűs szótári alakot („Lélek”) nem egyeztette a „lélek” szóval: 32 vers esett ki (pl. Luk 1:15, ApCsel 4:8). Javítva, tesztelve. A „lelkiismeret” három helye (1Tim 3:9, 2Tim 1:3, ApCsel 23:1) helyesen marad kint.
- **Hatás más cikkre:** HAMART-001 485 → 485, ISTENTISZT-001 96 → 96, TEREMT-001 136 → 136, ALVIL-001 368 → 368 vers; új és eltűnt vers 0.
- **A közös besoroló** mind az 1088 verset elszámolta: motívumszó 845, rokon 228, lexéma nélkül 15. A 33 jelölt döntése és a határ nem változott.

## A nyolc hiányzó bemenet
**Javítva (2027-01-02, a szerkesztő: „lehet az adat gyűjtés hiány”; „a cikkirás menete nem változott tartsd be”):** az első kérdéslap a motívumkapcsolatnál és a közel-keleti háttérnél nem nézte a tanulmányokat; az új alap: `naplok/ANTROP_FOLYT/AS1_FORRASOK.md`.

`naplok/ANTROP_FOLYT/bemenet_javaslat.tsv`; a szerkesztőnek: `naplok/ANTROP_FOLYT/AS1_KERDESEK.md`. Az alap a 2026-12-17-i besorolás (`naplok/KULSO_CODEX_kivetel_2_besorolas_2026-12-17.tsv`), a mai adaton újranézve. A hatástörténet ára: kb. 21 modellsor két kézzel és hat verspár tanúkeresése; pénz 0, kb. 1–2 gépi óra a szakirodalommal (becslés, nem mért).

## Ami nyitva maradt
1. **Adathiba a cikk hat szaván (KU21.1).** A tárolt mérésben (2026-12-23–28) 1 hiba (BDB-ZAROJEL, H5315) és több mint száz eldöntetlen jelölt áll; a BDB-VERSHIV és az L12-BETUCSERE mérése elavult. A végleges számot a KU21.1 mérője adja; az AN1 mércéje (0 vagy igazolt kivétel) addig nem teljesül.
2. **A `teszt_karoli_halo.py` két osztálya bukik a main-en is** (`Naplo`; `Probahelyek`: 277 a várt 256 helyett). Nem ettől az ágtól; a KU23.2 ellenőrzője, ott rendezendő.

## Új ellenőrző
`python eszkozok/teszt_cikk_elszamolas.py <ID>`: a 297-es terv ellenőrző parancsa eddig nem létező fájlra mutatott. Bármely küszöbös motívumra fut, azonosító nincs a kódban; az ANTROP-001-en RENDBEN.

*Proveniencia: scope=ANTROP-001, három háló | forras=eszkozok/teljesseg_meres.py --kollokacio --rokon G4151=G4152,G5590=G5591; naplok/ANTROP_FOLYT/ | ts=2027-01-02T16:45Z*
