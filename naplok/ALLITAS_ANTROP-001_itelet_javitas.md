# ALLITAS ANTROP-001 — F2 újraítélet a javítás után (csak a megváltozott állítások)

*2026-12-14 · F241-D32, a próza javítása után (`naplok/KIADAS_ANTROP-001_javitas.md`) · a hívó: a próza-gazda, `claude-opus-5-5` · az ellenőr: `allitas-ellenor` subagent, kifejezett `model: opus` (Opus 5.5), friss kontextus · bemenet: a `motivumok/ANTROP-001.md` és az `adat/elofordulasok.tsv` a `dde06cd56` állapoton; a K-számok a `naplok/ALLITAS_ANTROP-001_itelet.md`-ből, N1–N6 új állítás · az ellenőr a javítási naplót, a lektor-listát és a döntésfájlt nem olvasta. Az alábbi ítélet az ellenőr kimenete, tömörítve: a tételsorok ítélete és indoka változatlan.*

## Összesítés

| ítélet | darab |
|---|---:|
| igazolt | 29 (K2, K6, K9, K10, K11, K15, K19, K21, K30, K33, K34, K35, K36, K41, K42, K44, K46, K49, K50, K51, K52, K54, K58, K62; N1, N2, N3, N4, N6) |
| hamis | 0 |
| vitatott | 2 (K23, N5) |
| nem eldönthető | 1 (K43) |
| összesen | 32 |

- **Hamis:** 0. A korábbi hét hamis tétel (K9, K11, K15, K42, K46, K49, K52) a mai szövegen mind igazolt.
- **A hívó kérdése (DT-F241za):** a vers tényállítása és a lap olvasata minden ítélt helyen elválik (Kivonat N1, Helyek rendje N2, Drash K50/K51, Vitatott pont K52/N5, adatsor K49/K62). Ellentmondó helypárt az ellenőr nem talált.

## A nem igazolt tételek

| K | Állítás | Ítélet | Az ellenőr indoka | A próza-gazda besorolása |
|---|---|---|---|---|
| K23 | „A két sor a héber költészet párhuzamos szerkezetét követi, amelyben a második sor gyakran ugyanazt mondja más szóval; ezért itt kérdés …” | vitatott | A javított rész rendben van: a „gyengébb” kikerült, a belső utalás célpontja nyitva hagyja a kérdést. A „héber költészet” és a „gyakran” műfaji értelmezés; az adat nem zárja ki, de nem is igazolja. | elvetve: a párhuzamos szerkezet a TAGNT-ben látszik, a műfaji besorolás a mondatban értelmezésként áll, és ugyanezt a lap Nyitott kérdések 1. pontja is mondja (az első F2-ben K45: igazolt). |
| N5 | A Vitatott pont három érve és „A Thayer megjegyzi, hogy a hármas felosztás a görög gondolkodásban is ismert volt.” | vitatott | A tényrész pontos (G5590: „the trichotomy or threefold division of human nature by the Greeks … 1Th 5:23; Heb 4:12”). A harmadik érv mellől viszont hiányzik, hogy a Thayer G4151 2 ugyanebben a felsorolásban a lapon kizárt Fil 1:27-et is hozza. | javítva (hiányzó hely): „a πνεῦμα szócikkében ennek példája az 1Thessz 5:23 (ugyanabban a felsorolásban a Zsid 4:12 és a lapon kizárt Fil 1:27 is áll)”. |
| K43 | „a 2026. novemberi mérés 1 072 ilyen verset talált. Ezek közül azok, amelyekben a görög szópár is áll, mind a lapon vagy a kizárt helyek között vannak” | nem eldönthető | A második tagmondat igaz (a görög szópár 10 verse mind a lapon vagy a kizártak között). Az 1 072 a novemberi tábla-állapoton készült, és a repó adatában nincs. | elvetve: a szám a mérés dátumához és a mérési naplóhoz kötve áll (`naplok/F123_teljesseg_ANTROP-001.md`, a lektor szerint egyezik); a lelet nem függ tőle. |

**Mellékes megfigyelés (az ellenőré, nem ítélt tétel):** a „Peshat — az ember tagolása” cím olvasat-jelölő nélkül áll. A próza-gazda besorolása: elvetve, mert a cím a jóváhagyott 2. változat része („a cím marad”), és a bekezdés törzse tényszerű („a mondat három tagot sorol fel”, „Egyik hely sem rendszerez”).

## Az igazolt tételek (rövid indok)

| K | Indok |
|---|---|
| K2 | 1Thessz 5:23: három főnév, mindegyik saját névelővel; Zsid 4:12: ἄχρι μερισμοῦ, Károliban „megoszlásáig”. |
| K6 | Az ok egyezik a `jeloltek.tsv:18` indoklásával. A Fil 1:27-ben két datívusz áll egy igéhez, a Luk 1:46–47-ben két ige két alannyal. |
| K9 | A rokon-lekérdezés hat elutasított helyéből öt a felsorolásban áll; a hatodik (Júd 1:19-20) egy bent lévő hely ismétlése. |
| K10 | A Thayer szövege szerint: „used indiscriminately … also recognized a threefold distinction … 1Th 5:23”. |
| K11 | A Thayer szövege szerint: „Heb 4:12; … Phi 1:27 (… μία καρδία)”, majd „τό πνεῦμα τίνος, … Lukei. 47 …”. |
| K15 | Thayer G5591 b, és a két vers saját szövege. |
| K19 | A hatókör kimondva; a 11 helyből csak az 1Kor 15:45-ben áll „szellem”. |
| K21, K46 | A nefes és a rúah 8 versben áll együtt; a Septuagintában ezekből 5-ben áll ψυχή és πνεῦμα is. |
| K30, K36, K54 | A „határ”, a „csak” és a „nem az ember” kikerült; a Károli-idézet betű szerint egyezik. |
| K33 | A 44–46. versek: a σῶμα a 44.-ben, a sorrend a 46.-ban (ἔπειτα). |
| K34, K35 | Mindkét olvasat leírásának tényrésze helytálló (Thayer G3311, G4151). |
| K41, K42 | A héber háló H5315+H2416 (61 vers); az 1Kir 1:29-ben eskü-formula áll. |
| K44 | Az egyenként elbírált kizártak közül három TR-többlet. |
| K49, K62 | A tény és a lap olvasata elválik; a „csak” kikerült. |
| K58 | A sor a saját Thayer-jelentéséhez (G5591 b) igazodik. |
| K50, K51, K52 | Az utalások célpontja ugyanazt mondja; a korábbi ellentmondó helyek eltűntek. |
| N1–N4, N6 | Az olvasat jelölve; a csoportszámok (2+2+3+4=11) és a kritérium (`motivumok.tsv:8`) egyezik; a G3311-idézet pontos. |

(proveniencia: scope=ANTROP-001 F2 újraítélet, 32 tétel (K2, K6, K9, K10, K11, K15, K19, K21, K23, K30, K33, K34, K35, K36, K41, K42, K43, K44, K46, K49, K50, K51, K52, K54, K58, K62, N1–N6), a dde06cd56 állapoton; 13 olvasó lekérdezés (Thayer_teljes G4151, G5590, G3311, G5591; TAHOT H5315+H2416 = 61, H5315+H7307 = 8; TAGNT TR-szópár = 10, TR-többlet = 3; LXX_OS 8 vers, kettős = 5; Karoli_1908; adat/jeloltek, motivumok, auditok); az `eszkozok/lekerdez.py` nem futott, a repóba az ellenőr nem írt | forras=modell:claude-opus-5-5 (Opus 5.5; a próza modellje azonos) | ts=2026-12-14T16:30Z)
