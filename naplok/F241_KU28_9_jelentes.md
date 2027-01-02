# F241-KU28.9: a magyar BDB szótárjavításának 2. adagja

**Hibajavítás (ok):** 2; folt (kézi sor/kivétel): 9

**Mért lelet: mit lát mostantól jobban az olvasó a magyar BDB-ben.** Három példa:

1. **Az idézett mondat a Biblia sorrendjében áll (הָלַךְ, „menni”, 1Móz 25:32, Ézsau: „íme, én halálra menek”).** Volt: לָמוּת הוֺךֵלךְ אָנֹכִי חִנֵּה. Lett: הִנֵּה אָנֹכִי הוֺלֵךְ לָמוּת. A szavak fordított sorrendben álltak, kettő el is volt írva.
2. **A magyarázat arról a szóról szól, amelyről szólnia kell (הָלַךְ, Jer 3:6).** Volt: „a אֶל és לְַ összetévesztésére l. ezeket a szavakat”. Lett: „a אֶל és עַל összetévesztésére”. A rossz szóval a mondatnak nem volt értelme.
3. **A nehezen olvasható idézet felismerhető (אֱלֹהִים, Ámós 4:11, „ahogyan Isten elpusztította Sodomát”).** Volt: סדם את אלתים כמהפכת. Lett: כמהפכת אלהים את סדם.

A számok: a 2. adagban 7260 angol és 5759 magyar csere ment be; ezután 157 angolul maradt szó, tizennégy csere hét név szerint jóváhagyott helyen, és hét csere öt magyar szócikkben (DT-F241dqa). A magyar szakasztáblában a main-hez képest 2676 szócikk 4909 sora változott; ebből 604 eddig üres sor kapta vissza a szövegét, amely a szomszéd sorban állt (10 maradt nyitva).

*proveniencia: scope=adat/bdb_szakasz_hu.tsv, origin/main fba875282 és az ág feje, soronként | forras=soronkénti összevetés; adat/bdb_szakasz_hu.tsv H1980 31, 14; H0430 15 | ts=2027-01-02*

## A szerkesztő döntése: a két kiadott lap változása (nem végrehajtva)

Soronként, a lap mai szövegéhez képest. A dátumbélyegen kívül más nem változik.

| lap | hely | volt | lesz | mit lát az olvasó |
|---|---|---|---|---|
| HAMART-001 | 1728. sor, a rossz (רַע) szócikkének fejcíme | „A BDB-szótár 8032. szócikke (H7451: 1. szócikk a 3 közül)” | „A BDB-szótár 8032. szócikke · I. רַע (H7451: 1. szócikk a 3 közül)” | a fejcím megnevezi, melyik szóról szól |
| ISTENTISZT-001 | 838. sor, a név (שֵׁם) szócikke, négy hely | לְשׁ׳, kétszer בְּשׁ׳, שׁ׳ (a sin betű egybeírt kódjele) | ugyanaz, a betű és a pont külön kódjellel | semmit: a betű ugyanúgy néz ki, csak a keresés és a másolás egységesebb |

Az ISTENTISZT-001 teljesség-mérése 392 verset ír a szótárak idézőhelyeire, „a 2026. december 28-i mérésé”-nek nevezve. Ez igaz marad. Ma újramérve 393 volna: a H7121 egyik hivatkozása eddig a nem létező 1Kir 19:26-ra mutatott, most az 1Kir 1:26-ra (Nátánt nem hívták meg). A lap prózájához nem nyúltunk; a következő teljesség-mérés hozza.

*proveniencia: scope=a két kiadott lap teljes szövege, kiadás mód | forras=python eszkozok/general.py --cel lexikon2 --mod kiadas (VPS, Python 3.11), soronkénti összevetés a lexikon/ lapjaival | ts=2027-01-02*

## Az öt magyar szócikk (DT-F241dqa, javítva)

| szócikk | volt | lett |
|---|---|---|
| H5953 sz7 | vö. arab l. ) | vö. arab V.) |
| H8400 sz2 | vö. arab ragozás, l. infinitivus | vö. arab V. ragozás infinitivus |
| H5471 sz2 | ἔ Αἰγύπτῳ; Ζωαν | ἐν Αἰγύπτῳ; Σωαν |
| H4761 sz2 | olv. מַרְאשֵׁיכֶם, 13:8 (head-tiresAV:m RV), olv. מֵרָאשֵׁיכֶם | olv. מֵרָאשֵׁיכֶם |
| H5920 sz23 | שָׁת,, 1Móz 41:33; פָּקִיד,, stb. | שָׁת, 1Móz 41:33; פָּקִיד, stb. |

A H5920 23. szakaszában a felsorolt héber igék sorrendje a magyarban ma is eltér az angolétól („így נתן היה-lel, שָׁת”, az angolban „with שָׁת, היה, נתן”). A döntés nem szólt róla, ezért nem javítottuk.

*proveniencia: scope=forditasok.tsv öt cellája | forras=eszkozok/beolvaszto/beolvaszt.py, lánc zart_hely_hu, utómérés RENDBEN | ts=2027-01-02*

## Talált hibák a lezárás közben

- **Javítva:** az üres sorok feltöltése 11 helyen szó vagy jel közepére tett határt, és az összefűzés szóközt illesztett bele (H6440 „hely határozószóként”; H3201, H3389, H6963 és társaik fejében a kiszűrt „_193” jel „_ 193” lett volna). Az ok a `hu_illeszt.py`-ban javítva, teszttel; az összefűzött szöveg változatlan.
- **Nem hiba:** a pontcím-számláló 684-ről 709-re nőtt. Ez jelöltszám, soronként számol; a lap és az olvasó a pont sorait összefűzi. Összefűzve a main-hez képest öt cím eltűnt, mind rossz töredék volt („val összetéve”), és öt új van, köztük „csatornát hasít az esőnek” (H6385). A `hibaokok.tsv` `pontcim` sorának 90-es értéke már a main-en is elavult volt.
- **E49, folt: 9.** Kilenc régi kézi javítósor kulcsa (szakaszszám vagy hibás alak) eltolódott; új javítás nincs köztük, a meglévő okokhoz kötve.
- **E41:** öt lapállítás forrássora változott (H0127: egy szóköz; H7121: a fenti hivatkozás), tételenként újraegyeztetve, mind igaz.
- A vers–jelentés tábla 100 változott sorából 54 versváltozás, 46 egyéb (`okkod`, `utvonal`, `bizonyossag`, `szakasz_sorszam`).

*proveniencia: scope=teljes BDB-szakasztábla, origin/main és az ág | forras=eszkozok/hibaok_szamlalo.py, folt_szamlalo.py, bdb_tagolas.szocikkek + kartya_lap._szakasz_glossza összevetése, folt_kapu.py, proza_allitas.py --kapu | ts=2027-01-02*

## Nyitva

188 igehely egyetlen tanúval javítatlan marad (N-F241uya), tíz magyar sor üres, mert a határa nem dönthető el.

