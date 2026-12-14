**Találtam S1-es romláskockázatokat.** Az alábbi ellenpéldák statikus kódelemzésből következnek, a jelenlegi adatállományon ténylegesen bekövetkezett romlást a mellékelt diff és jelentés alapján nem lehet igazolni. A gazda utolsó javításait független harmadik kör sem ellenőrizte (`pontcim_gazda_jelentes_2026-12-13.md:7`).

## S1 – Romláskockázat

1. **Mérhetetlen rövidülés.** `kartya.py:165–166,194–196` (`@@ +155,76`), `pontcim_mero.py:103–122` (`@@ +1,138`), `hibaok_szamlalo.py:327–328` (`@@ +313,26`), `adat/pontcim_itelet.tsv:847` (`@@ +837,53`) — A H0639/5 aranya „harag”, így egy „— harag, főleg isteni harag” alakú helyes régi glossza „harag”-ra rövidülése esetén a mérő pontos találatot, a számláló megoldott sort jelezne.

2. **Meghatározó mellékmondat elvesztése.** `kartya.py:165,194–196` (`@@ +155,76`), `teszt_alaklista_glossza.py:202` (`@@ +63,198`) — A „— nép, amelynek nyelve dadogó” gondolatjeles jelöltből az `amelynek` miatt csak „nép” marad, pedig a teszt kifejezetten megőrzendőnek tekinti a teljes meghatározást, de csak a későbbi tisztítót vizsgálja.

3. **Helyes névutós glossza törlése.** `szotari_glossza.py:525,570–571` (`@@ +409,268`), `kartya_lap.py:407–414,423–425` (`@@ +357,146`) — Az „a víz felett” glosszát az `_vf_alany_ige` múlt idejű mondatnak minősíti, mert a „felett” `fel` kezdetű és `ett` végű, majd az elsődleges ág üresre állítja, tartalékpróba nélkül.

4. **Másik jelentés kiválasztása.** `kartya.py:168–169,214–227` (`@@ +155,76`) — A „— a szövetség ládája; — láda” bemenet első, pontosabb jelöltjét az új névelőtilalom elutasítja, így a ciklus a második, általánosabb jelentést választhatja.

5. **Ige téves levágása példaszóként.** `kartya_lap.py:440–442,451–462` (`@@ +357,146`) — A „keres, kutat Zsolt 1:1” tartalékjelöltből a `_PELDA_RAG` levágja a „kutat” igét, mert `at` végű, és az `_IGEI_VEG` nem ismeri fel igeként.

6. **Jelentéshordozó vonzat elvesztése.** `szotari_glossza.py:658–660` (`@@ +409,268`), `kartya_lap.py:392` (`@@ +357,146`) — A „letérni az útról” tartalékglosszát a `ni` és `ról/ről` végződésekre épülő szabály „letérni”-re rövidíti, akkor is, ha a vonzat a meghatározás része.

7. **Rossz előfordulás alapján törölt glossza.** `kartya_lap.py:486–497` (`@@ +357,146`) — A `_zarojelnel_csonka` dokumentációjával ellentétben `find()` az első előfordulást nézi, ezért egy korábbi „a város (falai) mellett” szövegrész miatt a későbbi, önálló „a város” glosszát is törölheti.

## S2 – Mérési hibák

8. **Hamis glossza is megoldott.** `hibaok_szamlalo.py:325–330` (`@@ +313,26`), `pontcim_mero.py:116–127` (`@@ +1,138`) — A B17 minden nem üres `hiba` ítéletű sort megoldottnak számol, még akkor is, ha a másik mérő `HIBA_ELTER` eredményt ad rá, így a 97-es hibaszám tartalmi álnegatívokat enged.

9. **Kimaradó régi sorok.** `pontcim_mero.py:41–51,92–103` (`@@ +1,138`), `hibaok_szamlalo.py:276–277,285–287` (`@@ +254,25`, `@@ +284,7`) — Mindkét előszűrő kizárja a kézi címkés `(strong, utvonal)` párokat, a mérő pedig kizárólag az aktuális kulcsokon iterál, ezért az alapállapotból teljesen kieső sorok glosszavesztését sem jelzi.

10. **Üres aranyból hamis részleges egyezés.** `pontcim_mero.py:61–62,120–124` (`@@ +1,138`) — Ha az indoklásból a `glossza: …;` minta nem olvasható ki, az arany üres lesz, és az `'' in norm(g)` miatt bármely nem üres kimenet `HIBA_RESZ` besorolást kap.

11. **Zárójeles álpozitív és álnegatív.** `hibaok_szamlalo.py:652–659` (`@@ +647,13`) — A szóhatár nélküli keresés egy külső „hozzáteszi” részszavával elfedheti a kizárólag zárójelben álló „hozzátesz” találatot, miközben bármely szabályosan lezárt `)` vagy `]` önmagában egyensúlyhibát eredményez.

## S3 – Egyéb hibák és kivételek

12. **Hibás Unicode-tartomány.** `kartya.py:163` (`@@ +155,76`), `kartya_lap.py:440` (`@@ +357,146`), `szotari_glossza.py:971` (`@@ +946,63`) — A `[֐-׿יִ-ﭏ]` tényleges második tartománya `U+05B4–U+FB4F`, ezért például a gondolatjelet és a hárompontjelet is héber karakterként kezeli, a szándékolt `U+FB1D–U+FB4F` helyett.

13. **Többszavas zárójel kétszeri feldolgozása.** `szotari_glossza.py:868–881` (`@@ +833,52`) — A `ki.extend(tok[n:j])` után a `continue` csak egy tokennel lépteti az `enumerate` ciklust, ezért a „néz (szó szerint) tovább” zárójelének belső tokenjeit újra feldolgozza.

14. **Elérhetetlen rövidítéság.** `szotari_glossza.py:789,811–813` (`@@ +782,35`) — A `t0 == 'l' and t.startswith('l.')` feltétel teljesíthetetlen, mert a `strip(',;:')` a pontot meghagyja, így az ígért „l. fent” és „l. lent” átugrása nem működik.

15. **A négy kivétel kulcsszinten helyesen lehatárolt.** `kartya_lap.py:364–378` (`@@ +357,146`), `adat/javitosor_ok.tsv:623–626` (`@@ +620,7`) — Pontosan a négy felsorolt `(bdb_id, utvonal)` párra, kizárólag címke nélküli BDB-ágon hatnak, de az azonos kulcsot esetleg megosztó más Strong-sorokat semmi sem különbözteti meg.

**Bírálói döntés:** a 0 romlás követelménye a jelenlegi mérésből nem igazolható, különösen az 1., 8. és 9. tétel miatt.