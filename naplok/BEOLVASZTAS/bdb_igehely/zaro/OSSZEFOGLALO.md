# KI23.5 — a zárólista (C3.txt) leletei, ítélet (2026-12-25, claude-sonnet-5-6)

Alap: a bővített lista (`utod/k5/…/csere/ki23_5.tsv`, 10 094 csere) és a beírt próbaklón (`utod/j5/proba9/klon`, még futó próba közben olvasva).
Adattábla, repó, commit nem változott; csak ide írtam.

## Számok
| fajta | jelzett | eredmény |
|---|---|---|
| beépített BDB-összevetés | 53 szócikk (mai listán 56: +H0082, H2908, H3701) | 56 ítélve: 43 jó változás, 13 szócikkben kihagyásjel-vesztés |
| saját összevető (hivatkozás) | 28 romlott + 36 besorolatlan (mai listán 46 sor) | mind jó változás |
| saját összevető (héber) | 34 sor (mai `heber.tsv` 32 sor, több futammal) | 24 jó, 10 kihagyásjel-vesztés |
| regi_proba, nem héber | 1804 (mai listán 2092) | 2069 `hibas`, 23 `nem_merheto`, 0 `jo` |
| kettőzött könyvnév | 22 | 22 javítva, 0 maradt (6 gyanú: a lista előtt is így állt) |
| nyitott lista (C3 109) | 109 | 106 rendben; H3781/2 gépi szöveg; H4671/7, H8382/5 álriasztás |
| nyitott lista (mai, 343 sor) | — | 8 javítandó sor (lent) |
| tanúidézet „nincs benne a szám” | 16 (mai listán 32 sor) | mind álriasztás (vers-tanú vagy a Sefaria-sor kiírja) |
| összetapadt 9 / egybetűs 86 | — | álriasztás (kapitány); a 9 régi szóközhiány |
| próbahely nincs a cellában | 374 (mai 351) | mind álriasztás |

## Jó változás, indok
- Elveszett hivatkozások: héber (MT) számozásra váltás, a régi számú versben a szó nincs, az újban van (a 32 gépi besorolást külön ellenőriztem).
- H1330/2, H2389/5: az alap régi B78-javítósora tippelt rosszul; a Sefaria a mi számunkat írja.
- H4803, H5262, H0352: a régi hely véletlenül tanúsított; a Sefaria az újat adja.
- H7451 (HAMART-001): a két jelzett futam szórendje jó; a „אושׁ רע” betűhibája megelőző (lent).

## Javítandó 1 — a csere elhagyta a „֗֗֗” kihagyásjelet (a Sefaria „…”-t ír)
Jelzett szócikkek: H0518/7, H1945/2, H1961/19, H1980/21, H2896/27, H3588/4, H3605/17, H3651/12, H4605/11, H5414/29, H5414/30, H5704/7, H5750/7, H5920/45.
Jó alak soronként: `osszevet_itelet.tsv` (`javitas`), pl. «אִם ֗֗֗ עֲשִׂיתֶם», «אל ֗֗֗ אל ֗֗֗ על».
Ugyanez a teljes listán 57 angol + 57 magyar sor (`kihagyasjel.tsv`; 30 sorban a jel helye kézi).
A `szorend.py` a jelet kihagyásjelzőként olvassa: ha a törlés szándékos volt, ezt a kapitány döntheti el.

## Javítandó 2 — megelőző (nem a cserénk okozta) hiba a mozgatott szövegben, en és hu
- H7451/14 «אושׁ רע» → «אִישׁ רע»
- H0113/3 «אֲרוֺן כָּל־הָאָרֶץ» → «אֲדוֺן כָּל־הָאָרֶץ»
- H3068/21 «יהוה שׁלים» → «יהוה שׁלוֺם»
- H1288/8 «מברכך ברוך» → «מברכיך ברוך»
- H1984/23 «בָּאֱלִלִים» → «בָּאֱלִילִים»
- H4672/5 «הָיִתִי» → «הָיִיתִי»
- H7965/6 «לְמקֵשׁ» → «לְמוֺקֵשׁ»
- H8138/7 «קוּמִי וְהִשְׁתַּנִּית» → «קוּמִי נָא וְהִשְׁתַּנִּית»
- H0413/14 «אֶל וְ֗֗֗אֶל …» → «וַיַּמְלִכֵהוּ אֶל ֗֗֗ וְאֶל ֗֗֗ וְאֶל ֗֗֗ וְעַל ֗֗֗ וְעַל ֗֗֗ וְעַל»
- H1980/21 «הָ֗֗֗לוֺךְ» → «הֹלֵךְ ֗֗֗ הָלוֺךְ וִיְקַלֵּל»

## Javítandó 3 — nyitott lista (mai `nyitott.tsv`)
- H3781/2: az ANGOL cellában מ/פ hiba. en «׳בְּכ יַהֲלֹמוּן וְכַילַמּוֺת» → «בְּכ׳ וְכַילַפּוֺת יַהֲלֹמוּן»; hu «׳בְּכ יַהֲלֹמוּן וְכַילַפּוֺת» → ugyanez.
- H4557/3: a MAGYAR cellában הַמִּסְמָּר. hu «וגו דִּבְרֵי בְּמִסְפַּר הַמִּסְמָּר עָלָה ׳לֹא» → «לֹא עָלָה הַמִּסְפָּר בְּמִסְפַּר דִּבְרֵי וגו׳».
- H0834/24 (1 sor), H5656/7 (3 sor): elavult, a lista már átírta → törlendő.
- H6586/5: regi «מְּשִׁעִים», uj «פְּשִׁעִים»; H6471/8: regi «מ׳ חֲמִישִׁית», uj «פ׳ חֲמִישִׁית».
- `zarolista.py` NYITOTT_KELL: H4671/7 → H4671/2, H8382/5 → H8382/4 (a nyitott listán így állnak).

## regi_proba — a mezőalak (REGI_PROBA_ALAK.md szerint)
`hibas::<hely>::nem_keresheto: merve: naplok/BEOLVASZTAS/bdb_igehely/regi_proba_meres.tsv#<sorkulcs>`
- A mai kapu mind a 2092 soron átengedi (`mezo_proba.py`); a puszta `gepi` mind a 2092-n elutasított (nem változik héber szó).
- TSV: `regi_proba_meres.tsv`; szkript: `regi_proba_meres.py` (a lánc mappájába másolandó, a TSV-vel commitolandó; kétszer futtatva bájtazonos; az `adat/`-ot a lista `alap` commitjából olvassa).
- `sorkulcs` = sha1(tabla, kulcs, mezo, elofordulas, regi, uj) első 16 jele. A `csere_ir.py`-nak ezt kell a mezőbe írnia.
- A 9818-as lista 1816 sorából: 1802 `hibas`, 10 `nem_merheto`, 4 a bővített listán más alakban áll.
- A „kísérő könyvnév” sorok mérése: a végállapot e sor nélkül ↔ a végállapot.

## Nem mérhető (névvel nyitott, 23 sor; `regi_proba_nyitott.tsv`)
- angol: H8100/2, H2574/2, H0817/6, H1653/2, H3605/14, H3808/18, H4853/8, H0352/4, H1706/2, H5061/5, H3701/15
- magyar: H8100/2, H6440/teljes, H2574/2, H0622/teljes, H5927/teljes, H5971/23, H6912/teljes, H7122/4, H0352/4, H5061/teljes, H4026/3, H4672/31
- A szabály szerint a `nem_merheto` sor nem maradhat a listán. Vigyázat: a könyvnév-kísérő sorok (pl. H1653/2) kivétele a szomszéd cserét érintheti; H0352 és H4853 kézi ítélettel (`…::kezi:`) tartható.

## Nyitva / amit nem néztem
- A próba a mérés alatt még futott; végleges zöld állapotát nem ellenőriztem. A javítások beírása után új próba és zárólista kell.
- A Sefaria-egyezést a jelzett helyeken néztem; a 114 kihagyásjeles sort egyenként nem olvastam el.

## Fájlok (ebben a mappában)
`osszevet_itelet.tsv`, `regi_proba_meres.tsv` + `.py`, `regi_proba_nyitott.tsv`, `szuro_itelet.tsv`, `kihagyasjel.tsv`
