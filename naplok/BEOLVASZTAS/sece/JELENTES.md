# 241 KI23.2: SECE-próbalánc, jelentés (2026-12-22)

**Mért lelet:** a 107 SECE-javításból 100 maradt az adatban (97 változatlanul, a G2309 és a G3474 csak az első cserével, a G0093 `אַוָּה` más alakkal), 7 sor eredeti alakja visszaállt. Ok: a tanúkapu csak azt nézte, hogy az új szó valódi megfelelő-e, a régi alakot nem vizsgálta.

Modell: a gazda, a vak ítélő, a második kéz és az ellenőr `claude-opus-5-6`; a csere-lista szkriptje és a két teszt `claude-sonnet-5-6` (alágens).

## A tíz vitatott sor

Két független Opus-kéz (`vak_itelet.tsv`, `masodik_kez.md`) mind a tíznél egyezett; a kapitány döntött (2026-12-22).

| Sor | Csere volt | Végállapot | Ok |
|---|---|---|---|
| G2048 | בָּמָה → שַׁמָּה | eredeti | Ez 36:2 בָמוֹת ~ ἔρημα |
| G4383 | פֵּאָה → פָּנֶה | eredeti | Jer 9:25, 25:23, 49:32 (MT) פֵאָה ~ πρόσωπον |
| G1658 | שַׂר → חֹר | eredeti, nem eldönthető | Jer 29:2 שָׂרֵי ~ ἐλευθέρου, csak a szórendből |
| G1410 | יָאַל → יָכֹל | eredeti | Jer 5:4 נוֹאֲלוּ ~ οὐκ ἐδυνάσθησαν |
| G4128 | גֹּבַהּ → רָבָה | eredeti | Zsolt 10:4 גֹבַהּ ~ πλῆθος |
| G1588 | בְּרִי → בָּרַר | eredeti | Jób 37:11 (MT) בְּרִי ~ ἐκλεκτόν |
| G4133 | עִם → אִם | eredeti, nyitott | 5Móz 32:39 עִמָּדִי ~ πλήν |
| G2309 | עָוָה ×2 → אָוָה ×2 | az első csere él, a második elem nyitott | egyetlen אָוָה-hely (Jób 23:13); a második valószínűleg אָבָה |
| G3474 | שָׂכַל ×2 → סָכָל ×2 | az első csere él, a második elem nyitott | egyetlen סָכָל-hely (Jer 5:21) |
| G0093 | אַוָּה → אָוֶן | אַוָּה → עַוָּה | Ez 21:32 (MT) első két szava עַוָּה ~ ἀδικίαν; Macula és TAHOT (Ez 21:27) |

**Nyitott jelöltek, hozzáadás nem történt.** Igazolt, de a listáról hiányzó megfelelők: G2048 שַׁמָּה, G1410 יָכֹל, G4128 רָבָה, G1588 בָּרַר, G0093 אָוֶן, G2309 אָבָה, G3474 כְּסִיל. A vak ítélő ezeket is említette: G0998 עָזַר, G2062 רָמַשׂ, G2083 רָעָה (ige), G3727 שְׁבוּעָה. Írásmód: G1192, G1193 עוֹר (a SECE-ben másutt a holam a vav előtt áll).

**Tanulság a KI23.11-nek:** a régi alakot is meg kell keresni a görög szó helyein, a Strong nélküli Macula-soroknál és az LXX szövegében is. A második kéz következtetése (nem dokumentált tény): a SECE hibája többnyire azonos hangzású szavak cseréje (א/ע). A 100 élő cseréből 17 nem ilyen (pl. נוּם → נוּס, שָׂרָה → שָׂדֶה), ezeket a vak ítélő jónak találta; a hangzás tehát jelzés, nem mérce. A két azonos listaelem külön bizonyítandó.

## A 13 „tanú nélküli” sor

Keresési hiba volt, mind a 13-hoz van Macula- és TAHOT-tanú. A gépi keresés betűre pontos szótári alakot várt: 9 sornál a TAHOT hangsúlyjele, a többinél más írásmód (G2827), más szótári alak (G2928, G4133) vagy eltérő versszám (G0455) miatt nem talált. Közülük a tartalmi ítéleten kettő bukott (G0093, G4133), a többi 11 megmaradt.

## Mérések

| Mérés | Eredmény |
|---|---|
| Kulcsoszlopot író csere | 0 a 109-ből |
| A mai fájl az alapból és az ítéletből újraszámolva | bájtra azonos; 95 változott sor, 100 élő csere |
| Négy szám | angol 100/100, cikk 100/100, olvasó 100/100; magyar réteg a SECE-ben nincs |
| A cikk megfelelő-listája, 14 197 szócikk | a 107 csere után 0 eltérés; a végállapotban csak a tíz fenti szócikk |
| Lapgen-tesztsor a végső SECE-adaton (`7a0685cde`) | 1278 teszt, 0 bukás; a később módosult licenc- és ítélettáblát olvasó négy tesztfájl külön is zöld |
| Visszajátszás, utómérés | rendben, a tanúkapun bukott: 0 |
| `SECE-HEBER-BETUCSERE` | előtte hiba 1, nyitott 38; utána hiba 1 (G3568), nyitott 39 (G4133) |
| `sece_homonim` | előtte 1, utána 3: G0246–H0758 és G2549–H7451 eddig rejtve volt; ítéletük a KI23.11-é |

## Az első Opus-kör 8 eltérése (`ellenor.md`)

1. `sece_homonim` 1 → 3: beírva, név szerint.
2. Négy naplóindok a szó másik előfordulását idézte: a sorok visszavonva és helyes indokkal újra beadva, az adat bájtra azonos.
3. `adat/lexikon_hivatkozasok.tsv` (G0994 régi listája) és 6. az adatmérő összesítője: a gyűjtő-PR előtti újragenerálás és újramérés rendezi.
4. `adat/licencek.tsv`: a SECE_G hash-e frissítve.
5. `adat/sece_betucsere_itelet.tsv` G2928: árva sor (a kulcsa a régi alak). A táblának nincs lezáró szabálya, ezért marad; a KI23.11 viszi.
7. A csere-lista szkriptje már megáll, ha a tanúszó csak mássalhangzóban egyezik.
8. Az `utomeres` nincs a CI-ben, pedig a 100 cserét csak az védi: külön PR, a gyűjtő-PR előtt kötelező (a kapitányé).

## A különbség Opus-köre (`ellenor_kulonbseg.md`)

Az adat, a napló, a teszt és a számlálók rendben; 6 eltérés, mind e jelentés szövegében vagy az utánkövetésben. Lent javítva.

## A végső vak minta (`vak_minta_jelentes.md`)

Új, független Opus-ítélő: 150 sorból 150 jó, 0 hiba. Mind a 100 élő cserénél külön vizsgálta, hogy hibás volt-e a régi alak: valódi megfelelést egyiknél sem talált. Az ítéleteket ő írta be a `naplok/MINOSEG_meres/vak_sece.tsv`-be.

## Korlátok és nyitott pontok

- **Kódolás, nyitott:** 12 új elem שׁ/שׂ betűje bontott alakú (U+05E9 + pont), a SECE_G többi elemében egybeírt (U+FB2A, U+FB2B). A két alak kanonikusan egyenértékű, a javítótáblában is a bontott állt, ezért a cikk nem változik; nyers, normalizálás nélküli összevetésnél viszont eltér. Érintett: G0161, G0163, G0447, G0994, G1282, G2062, G2380, G2896, G2933, G2983, G3727, G4907. Az egységesítés külön, alaki tétel.
- A görög–héber párosítást a legtöbb sornál csak a Macula mondja ki; a TAHOT a héber szót igazolja (D62 6.).
- Sok jónak ítélt sor egyetlen Macula-tokenen áll.
- A betöltő (`szotari.py` B82) és az üres tábla megmaradt; a törlésük a KI26.1.
- **Laphatás: várhatóan 0.** A lap SECE-táblát csak a motívum saját szavaihoz ír, és a tíz megváltozott szócikk a kilenc motívum egyikének sem saját szava (mérés: `ellenor_kulonbseg.md` 1.). A G0093 és a G4133 a HAMART-001 lapján a héber szavak görög megfelelőjeként áll, a SECE_H-ból, amely nem változott. Teljes lapgenerálás ezt nem igazolta.
- A G2309 és a G3474 nyitott második elemét a számláló nem mutatja (S1: a javított alak már a listán áll); csak az ítélettábla és ez a jelentés tartja nyilván.
- Az ítélettábla G2309-sorának „29 Macula-pár” száma 28 Strong-számos és 1 Strong nélküli helyből áll (1Kir 20:8 MT).
- A számláló betűpár-listája az `adat/sece_javitas.tsv` 8ff35640a állapotából származik; a tábla ma üres, a párok a kódban állnak.
- **A KI23.11 leírásában ma nem szerepel** a G0246–H0758, a G2549–H7451, a G2928 árva sora és a G2309, G3474, G4133, G1658 nyitott eleme, és az írható listáján nincs rajta a `sece_homonim_itelet.tsv` és a `hibaokok.tsv`; a kiegészítés a kapitányé.
