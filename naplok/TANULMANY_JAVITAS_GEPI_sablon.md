Modell: `claude-opus-5-6`. F74 TG2.1: az alap sablon kivezetése — menetnapló (2026-12-23)

**Mért lelet:** 10 tételből 10 kész; ebből az alap sablon öt, a Tanulmány sablonból hiányzó szabályrésze a kapitány válasza után került át (három az első körben, kettő az ellenőr lelete nyomán). A Tanulmány sablonban a verziósorokon kívül 0 „alap sablon” és 0 nevesített tanító maradt, a kötelező szakaszok listája változatlan.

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
| 9 | Nem hivatkozott normatív mondat az alap sablonban (a brief ⛔ pontja) | 2. sablon, 3. pont | **kész**: öt szabályrész szó szerint átvéve |
| 10 | A feltöltési útmutató könyvtárfája és az F74-brief `olvas`, `ir` mezője | `GitHub_feltoltesi_workflow.md`, `F74_TANULMANY_JAVITAS_GEPI_BRIEF.md` | **kész**, a kapitány engedélyével |

## Az alap sablon öt szabályrésze (⛔, eldöntve)

A két sablon minden szakaszát összevetettem. A terminológiai és a konfliktuskezelési szabályok megvannak a 2. sablonban, a záró önellenőrzés ott részletesebb. A PaRDeS-rétegek leírásában öt szabályrész hiányzott onnan (az első összevetés csak az 1–3.-at találta meg, a 4–5.-et a független ellenőr), és egyik sem tartozik a hivatkozott négy helyhez:

1. **Remez:** „(Teszt: ha a mondat "tehát", "ez azt jelenti" típusú következtető szó nélkül is megáll pusztán párhuzam-megnevezésként, jó helyen van.)” A 2. sablon csak annyit mond: „következtetés nélkül”.
2. **Drash:** „a Peshat és Remez felismeréseiből milyen teológiai igazság vagy erkölcsi tanítás következik.” A 2. sablon nem mondja ki, hogy a Drash az előző két rétegre épül.
3. **Peshat:** „a mondat/szakasz logikai szerkezete, kulcsszavak elsődleges jelentése”. A 2. sablon a szerzőt, a címzettet és a nyelvtani-kontextuális elemzést nevezi meg.
4. **Remez:** „csak azonosítás, következtetés vagy alkalmazás nélkül”. A 2. sablon az alkalmazást nem zárta ki.
5. **Sod:** „tudatosan tömör, néhány mondatos”, és a tárgya: „Elrejtett spirituális titok, mélyebb kinyilatkoztatás Isten természetéről vagy országáról”. A 2. sablon a terjedelmet és a tárgyat nem mondta ki; a levezethetőség szabálya ott változatlan.

**Döntés:** a kapitány a PR #1493-ban mind az ötöt elfogadta (2026-12-23: az 1–3. a kérdésre adott válaszban, a 4–5. az ellenőrzés „Besorolás” részében); szó szerint a 2. sablon 3. pontjában állnak.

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
- `.claude/agents/tanito-kereso.md` 3. és 9–10. sora: a tanítói listából dolgozik, a lista archiválásakor üresre mutatna.
- `sablonok/6_PaRDeS_lexikon_oldal_sablon.md` 386–388. sora („Miért fontos ez ma?”): nevesített tanító említését engedi.
- `naplok/CI_E5_teszt.py` (régi, egyszeri próba) a régi utat keresi, ezért újrafuttatva megállna.
