Modell: `claude-opus-5-6`. F74 TG2.1: az alap sablon kivezetése — menetnapló (2026-12-23)

**Mért lelet:** 9 tételből 8 kész; 1 a kapitány válaszára vár: az alap sablon három mondata nincs meg a Tanulmány sablonban. A Tanulmány sablonban a verziósorokon kívül 0 „alap sablon” és 0 nevesített tanító maradt, a kötelező szakaszok listája változatlan.

*Brief: `F74_TANULMANY_JAVITAS_GEPI_BRIEF.md` 2. (2.) és 3. (4.) pont; terv: `naplok/F75_TERV_2026-12-23.md` 9.2, TG2.1; irányítás: `naplok/F75_IRANYITAS.md`, TG2.1 bekezdés. Ág: `claude/f74-tg2-1`. Döntés: DT-F74d (a brief `b` betűje az E26 szerint foglalt).*

## A tételek

| # | Tétel | Hely | Állapot |
|---|---|---|---|
| 1 | „megegyezik az alap sablon Alapkérdések pontjával” | 2. sablon, 1. pont | **kész**: saját szöveg; a háttér-kérdés korlátja és a műfajlista az alap sablonból, szó szerint |
| 2 | „mint az alap sablonban”, három hely | 2. sablon, 6. pont | **kész**: Hermeneutika és Történelmi kontextus szó szerint; a Bibliai nyelvek zárójeles mondata a 2. pontra mutat |
| 3 | Az Alkalmazás pont és a tanítói keresés módszere | 2. sablon, 6. pont | **kész**: kivéve, a helyén semmi |
| 4 | Kire lehet hivatkozni (DT1244) | 2. sablon, 6. pont „Vitatott pontok jelzése”; a 3. pont ide mutat | **kész** |
| 5 | A hosszú könyvnevű címsor-példák | 2. sablon, „Első címsor …” pont, 3 példa | **kész**: rövid könyvnév; a regiszter mindhármat értelmezi |
| 6 | A gyorsreferencia megfelelő helyei | 39–41., 157–163., 175. sor (a régi állapoté) | **kész** |
| 7 | Az alap sablon archívumba | `archivum/sablonok/1_PaRDeS_alap_sablon.md` | **kész**: a fejléc alatt bájtra azonos az eredetivel |
| 8 | A rá mutató briefek | `F37_TANULMANY_ELLENORZES_BRIEF.md` (`ir`), `F125_GERINC_KARTYA_SZOVEG_BRIEF.md` (`olvas`, `ir`) | **kész**: az új út áll bennük |
| 9 | Nem hivatkozott normatív mondat az alap sablonban (a brief ⛔ pontja) | lent | **kérdés** |

## ⛔ Kérdés: az alap sablon három mondata

A két sablon minden szakaszát összevetettem. A terminológiai és a konfliktuskezelési szabályok megvannak a 2. sablonban, a záró önellenőrzés ott részletesebb. A PaRDeS-rétegek leírásában három mondat hiányzik onnan, és egyik sem tartozik a hivatkozott négy helyhez:

1. **Remez:** „(Teszt: ha a mondat "tehát", "ez azt jelenti" típusú következtető szó nélkül is megáll pusztán párhuzam-megnevezésként, jó helyen van.)” A 2. sablon csak annyit mond: „következtetés nélkül”.
2. **Drash:** „a Peshat és Remez felismeréseiből milyen teológiai igazság vagy erkölcsi tanítás következik.” A 2. sablon nem mondja ki, hogy a Drash az előző két rétegre épül.
3. **Peshat:** „a mondat/szakasz logikai szerkezete, kulcsszavak elsődleges jelentése”. A 2. sablon a szerzőt, a címzettet és a nyelvtani-kontextuális elemzést nevezi meg.

**Ajánlás:** mindhárom kerüljön át szó szerint a 2. sablon 3. pontjába. Egyik sem mond ellent a mai szövegnek, és az első a rétegfegyelem egyetlen gyakorlati próbája. A válaszig a 2. sablonban nem állnak; az archívumban megvannak, tehát nem vesztek el.

## Ellenőrzés

- Az E20 szakaszlistája a régi és az új sablonból azonos (10 szakasz); a 23 tanulmányon az E20-találat 0.
- `eszkozok/teszt_tanulmany_kinyer.py`: 29 teszt, mind zöld (a 4/b. pont mintáját is olvassa).
- Keresés a 2. sablonban és a gyorsreferenciában a tanítói lista neveire: 0 találat. Az „Alkalmazás” a verziósorokon kívül egy helyen áll: a gyorsreferencia tematikus sorában, mert a 4. sablont írja le.

## Törölt helyek

- 2. sablon, 6. pont: „Alkalmazás és tanítványság” (3 kérdés), a „Forrás” bekezdés, a tanítói keresés öt lépése.
- Gyorsreferencia: az Alkalmazás pont két sora, az „Alkalmazás pont — nevesített külső tanítói forrás” szakasz, a tematikus sorból a tanítókra utaló rész.

## Utófeladat (nem ennek a menetnek az írható útja)

- `sablonok/PaRDeS_tanitok_lista.md`: archiválandó. Ma a 2. sablon megszűnt Alkalmazás pontjára és tanítói módszerére hivatkozik.
- `sablonok/4_PaRDeS_tematikus_sablon.md` 5. pontja „a Tanulmány sablon logikája szerint” kezdetű, és ez a hivatkozás üresre mutat; a P7, a Q5 és a tanítói módszer is itt áll.
- `.claude/agents/fuggetlen-ellenor.md` A5 pontja a jóváhagyott tanítói listát kéri számon; a DT1244 után tárgytalan.
- `GitHub_feltoltesi_workflow.md` könyvtárfája (14. sor) még a régi helyen mutatja az alap sablont.
- `F74_TANULMANY_JAVITAS_GEPI_BRIEF.md` `olvas` és `ir` mezője a régi utat tartalmazza; ezt a briefet csak a kapitány írja.
- `naplok/CI_E5_teszt.py` (régi, egyszeri próba) a régi utat keresi, ezért újrafuttatva megállna.
