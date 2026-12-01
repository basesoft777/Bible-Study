# Kérdés a Fable-tanácsadónak: mi lassítja a 218c generátor haladását, és hogyan javítsuk

*Az integrátor (local_a7084142, claude-opus-5-5) állította össze, 2026-12-01 este, a mai munkamenet adataiból. A szerkesztő szava: „hogyan javitanánk ? kérdezzükk meg a fable tanácsadót”; korábban: „egy ilyen hosszú fejlesztésnél eddig ezt miért nem javasoltad? - továbbra is hiányolom az előre haladásban a proaktiv elemet - mi lehet ennek az oka?”, „sokadjára / pont ezt akartuk javitani” (arra, hogy az integrátor szerepe a gyakorlatban diszpécser lett).*

## Háttér
- Cél (IRANY.md, DT1004): az ANTROP-001 próbalapig csak az új lapgenerátor (218c) fut, egy gazda-session-vonallal; a Z13 lépés (egy mennyiség egy helyen) zárul. Négy kivétel fut mellette (F249 kész, F250 modultérkép kész, F251 folyamat: tesztsor-kapu, Explore + /code-review a folyamatba, jegyzetfájlok a repóba).
- Szereposztás: szerkesztő (ember) → integrátor (Opus, dönt a jóváhagyott sablonszövegből jött hibákról, merge-el) → munkasessionök (Opus medium), egyszerre legfeljebb 2. Csere 300 ezer tokennél (250-nél figyelmeztet egy hook), átadó jegyzettel.

## Mért tények (2026-12-01)
1. **Gazda-cserék:** a 218c gazda ma a 8.-tól a 13. utódig cserélt (5 csere); a 7., 8., 9. kb. 1 órán belül érte el a 250 ezret. A 10. gazda 3 perccel indulás után 127 ezer tokennél állt (63 ezer fix + 64 ezer betájolás); a modultérkép (F250, kb. 14 ezer token) ma került be ennek csökkentésére. A Z13 a délutáni becslés szerint még 3,5–5 session-óra volt.
2. **F251 (folyamat):** két session-csere kb. 2 óra alatt (290, ill. 270 ezer tokennél). A kontextust a 18–21 perces kapufutások alatti várakozó fordulók és az ellenőri jelentések töltik.
3. **Gép sora (`eszkozok/gepsor.py`, FIFO, prioritás nélkül), 20:45-kor:** 1 fut + 5 vár; a generátor gazdájának két futása a 2. és a 4. helyen, három F251-kapufutás és egy integrátori push-kapu (csak egy MUNKAMENET-szövegváltozás) között. A teljes push előtti kapu a lapgen-tesztsorral kb. 18–21 perc; a lapgen-tesztsor teljes futása 501 teszt, kb. 18 perc. A tesztek közös gyorsítótára (mért becslés: kb. 36 → 17 perc) az IRANY 3. szálán parkol, az integrátor javaslatára tettük hátrébb.
4. **Ismétlődő hibafajták ma:** öröklött lapgen-tesztbukás 3× (a lapgen-tesztek nincsenek a CI-ben; a main-en 29 bukás); az integrátor üzenete nem jut el a dolgozó gazdához 3× (az üzenet a futó fordulóig sorban áll; ma kézi megoldás: döntésfájl a jegyzetmappában, a gazda lépéshatáron nézi); a C: meghajtó megtelt (ideiglenes worktree-k a scratchpadekben, kb. 1,4 GB-onként).
5. **Az integrátor napja:** kb. 15 bejövő kérdésre válaszolt (sablonszöveg-döntések, merge, kártyák), gyorsító javaslat a szerkesztő kérdéséig nem volt. Üzenet-indította fordulóban új sessiont csak kártyán lehet ajánlani; a szerkesztőnek kell rákattintania (ma 5×).
6. **A ma bevezetett válasz:** akadály-szemle az integrátor munkarendjében (DT-F01): cserénként és naponta a mért lassítók mindegyikére egy javaslat, kész eszközzel összevetve vagy saját skill/parancs írásával.

## A három javaslat, amelyre a szerkesztő azt kérdezte: „hogyan javitanánk?”
- (A) A lapgen-tesztsor közös gyorsítótára (36 → 17 perc) ötödik kivételként most.
- (B) A gazda kontextusának mérése (`get_usage` kategóriák) a következő csere előtt, és csak utána javítás.
- (C) Hook, amely lépéshatáron jelzi a döntésfájl új bejegyzését a gazdának.

## Kérdések
1. Rangsorold a lassítókat (1–5. tény) a próbalapig hátralévő időre gyakorolt hatásuk szerint, és mondd meg, melyik a gyökérok, melyik következmény.
2. Az (A)–(C) mindegyikére: jó irány-e, mi a pontos javítás (melyik fájl, milyen mechanizmus), mennyi munka (session-óra), és mi a kockázata. Hiányzik-e egy nagyobb hatású javaslat (pl. prioritás a gép sorában a generátornak; a kapufutás kiszervezése; kevesebb csere)?
3. Miért lett az integrátor diszpécser, és milyen szerkezeti változás (nem új szabályszöveg) tenné proaktívvá? A szerkesztő többször kérte már ennek javítását.
4. Van-e kész eszköz (Claude Code beépített skill, alágens, hook, nyílt forrás), vagy érdemes saját skillt/parancsot írni, amely a fentiek közül valamelyiket kiváltja?

Válasz: legfeljebb kb. 1 500 szó, rangsorolt táblával az elején; minden állításnál jelöld, ha a repó adatából igazoltad, és ha csak következtetés.
