# Akadémiai keresés az ISTENTISZT-001 két vitatott pontjához (F241, B40)

Dátum: 2026-12-19. Kinyerő modell: claude-opus-5-5. Alap: a szerkesztő, 2026-12-19, a kérdésre „Pótoljuk most a két forrássort, hogy a friss lapra már rákerüljenek?”: „Igen, most”. Séma: `adat/SEMA.md` 2.58. A pontok címe a `motivumok/ISTENTISZT-001.md` „⚠️ Vitatott pontok” részéből, betűre egyeztetve (záró pont nélkül).

Az OpenAlex-lekérdezések alapformája: `https://api.openalex.org/works?search=<kifejezés>&per-page=8`, a teljesszöveges szűrőé: `https://api.openalex.org/works?filter=fulltext.search:<kifejezés>&per-page=10`. A Crossref-é: `https://api.crossref.org/works?query.bibliographic=<kifejezés>&rows=8`. A DOAB REST-végpont (`https://directory.doabooks.org/rest/search?query=Exodus%2034`, illetve `...query=Romans%2010%3A13`) mindkét hívásra **HTTP 403**-at adott, ahogy az F183-ban is, ezért DOAB-találat nincs. Teljes szöveget egyik műnél sem olvastam; az ítélet az API-ban elérhető absztrakton alapul. Ahol nincs absztrakt, a műről nem állítok semmit.

## 1. A 2Móz 34:5: ki kiált a néven

**Eredmény: a kérdésről szóló, lektorált forrást, amelyről olvasható absztrakt van, nem találtam; ez hiány-sor.**

Lekérdezések és találatszámok (2026-12-19):
- OpenAlex `search`: „Exodus 34:5 proclaimed the name of the LORD subject Moses or YHWH” (1128); „Exodus 34:5 who called on the name” (59039, zaj); „Exodus 33:19 34:5-6 proclamation of the divine name” (5704); „wayyiqra beshem Exodus 34:5 subject ambiguity” (0); „Moses called upon the name of the Lord Exodus 34:5 Vulgate” (1162); „Ex 34,5 Name Jahwe ausrufen Subjekt Mose” (1); „theophany Exodus 34:5-7 divine self-proclamation name” (486).
- OpenAlex `fulltext.search`: „"Exodus 34:5" Moses subject proclaimed” (14); „"Exod 34:5" "name of the LORD" Moses called” (9).
- Crossref `query.bibliographic`: „Exodus 34:5 proclaimed the name of the LORD”; „Exodus 34:5-6 subject of wayyiqra Moses YHWH”; „qara beshem YHWH Exodus 34 proclaim name”; „Moses invoked the name of the LORD Exodus 34:5”; egy további Crossref-hívás HTTP 429-et kapott.

Megnézett, el nem fogadott találatok:
- Surls, Austin: „The Divine Name Defined: Exodus 33:12–23 and 34:5–9”, in `Making Sense of the Divine Name in the Book of Exodus`, Penn State University Press (Eisenbrauns) 2017, 116–161, DOI 10.1515/9781575064840-009 (és 10.5325/j.ctv1bxh1m2.11). Tudományos kiadó, a cím szerint pontosan a két helyet tárgyalja, de **zárt, és sem az OpenAlexben, sem a Crossrefben nincs absztrakt**; hogy a 34:5 kiáltójáról mit mond, nem olvastam. Nem jelölt; teljes szöveggel ez a legjobb nyom.
- Desousa, Joel D.: „An Examination Of The Phrase Qara Besem Yhwh”, TREN, DOI 10.2986/tren.001-0216: disszertáció, nem lektorált, absztrakt nélkül.
- Peckham, John: „Show Me Your Glory: A Narrative Theology of Exodus 33:12–34:10…” (2016, teljesszöveges találat): DOI és absztrakt nincs, a lektoráltság nem igazolható.
- Bosman 2013 (Scriptura, a 34:6–7 a Tizenkét próféta könyvében), Jones 2025 (Hebrew Studies, 2Móz 32–34 és 4Móz 11), Ellul 2026 (Religions, János és a Kivonulás könyve): a témáról szólnak, a 34:5 kiáltójáról nem.

## 2. A Róm 10:13 „Ura”: az Úr Jóel könyvében, vagy Jézus

**Eredmény: van a kérdésről szóló, lektorált, nyílt elérésű forrás: Span–Rochester–van Rensburg 2020.**

Lekérdezések és találatszámok (2026-12-19):
- OpenAlex `search`: „Romans 10:13 What Is the Name of the Lord” (126256, az első három találat a kérdésről szól); „Romans 10:13 Joel 2:32 Lord Jesus Yahweh” (1090); „Yahweh texts Paul christology kyrios Joel calling on the name” (36).
- Crossref `query.bibliographic`: „Romans 10:13 What Is the Name of the Lord”; „Joel 2:32 Romans 10:13 kyrios Jesus YHWH”.
- Rekordok: `https://api.openalex.org/works/doi:<DOI>` és `https://api.crossref.org/works/<DOI>` a három jelöltre.

Jelöltek:
1. **Span, A. Tim – Rochester, Stuart T. – van Rensburg, Fika J.: „Rendering the Divine Name in Romans 10:13”**, *In die Skriflig / In Luce Verbi* 54/1 (2020), DOI https://doi.org/10.4102/ids.v54i1.2560. Lektorált folyóirat (AOSIS), nyílt elérés: igen (OpenAlex: gold). Az absztrakt szerint George Howard tételét vizsgálják (az újszövetségi idézetekben eredetileg a tetragrammaton állt, a másolók cserélték κύριος-ra); próbaesetként a Róm 10:13 Jóel 2:32 (3:5)-idézetét elemzik, hogy kire vonatkozik az „Úr”, és a szövegösszefüggés és a nyelvtan alapján Jézusra jutnak; Howard tételét nem tartják meggyőzőnek. **Ítélet: a kérdésről szól, választott forrás.** Az absztrakt olvasható, és a következtetést kimondja.
2. Rowe, C. Kavin: „Romans 10:13: What Is the Name of the Lord?”, *Horizons in Biblical Theology* 22/1 (2000) 135–173, DOI 10.1163/187122000x00081. Lektorált, a cím pontosan a kérdés, de zárt, és absztrakt nincs; amit állít, nem olvastam. Nem választott.
3. Block, Daniel I.: „Who Do Commentators Say "The Lord" Is? The Scandalous Rock of Romans 10:13”, in *On the Writing of New Testament Commentaries*, Brill 2013, 173–192, DOI 10.1163/9789004232921_010. Tudományos kiadó, a kérdésről szól, zárt; az absztrakt a kérdést felveti (mit jelent Pálnál az Úr nevére utalás, hogyan alkalmazza a Jóel-próféciát Jézus halálára és feltámadására), de a választ nem mondja ki. Nem választott, mert az egymondatos összefoglalóhoz a következtetés kellene.
- Csak a témáról: Oliver 2015 (HTS, a Róm 10:5–13 kiazmusa), Bernard 2024 (Religions, Pál krisztológiája a korinthusi levelekben).

## Jelentés

- 2Móz 34:5: hiány-sor. A legközelebbi nyom Surls 2017, 5. fejezete, absztrakt nélkül.
- Róm 10:13: forrás-sor, Span–Rochester–van Rensburg 2020 (DOI 10.4102/ids.v54i1.2560, nyílt).
- DOAB: HTTP 403.
- A második kéz (claude-sonnet-5-5, Sonnet-alágens; a kinyerővel azonos modell nem lehet ellenőr, a beolvasó szabálya szerint, az orkesztrátor technikai döntése, 2026-12-19) mindkét sort `jo`-nak ítélte, saját lekérdezésekkel. Megjegyzése szerint az absztrakt óvatosabb („a jelek Jézusra mutatnak”), mint a kinyert mondat („arra jutnak”); a mondatot a beolvasás előtt ehhez igazítottam („szerintük a szövegösszefüggés és a nyelvtani jelek arra mutatnak”). Ez az ítélet irányába szűkít, nem ad hozzá.
- Beolvasás: `python eszkozok/szakirodalom_kinyer.py beolvas naplok/F241_ISTENTISZT_B40_kinyert.tsv --ellenor claude-sonnet-5-5 --atnezes naplok/F241_ISTENTISZT_B40_atnezes.tsv`; `ellenoriz`: 9 sor, 0 hiba; a táblában csak a két új sor változott.
- A kinyert sorok: `naplok/F241_ISTENTISZT_B40_kinyert.tsv`; a második kéz ítélete: `naplok/F241_ISTENTISZT_B40_atnezes.tsv`.
