<!-- proveniencia: scope=F280 enyhe kör módszerkérdés | forras=OpenRouter openai/gpt-5.3-codex (kért: openai/gpt-5.3-codex), provider=OpenAI | ts=2026-12-09T09-34-22 -->
# Külső modell válasza: az F280 enyhe kör módszerkérdése

Azonnal váltsatok „hibahely/óra” üzemmódra: nagyobb csomagok, egyetlen kanonikus olvasói hibaszám, PR-onként kötelező nettó csökkenés.

### 1) Hol rossz a módszer? (rangsor)

**1. Rossz mérce került a kirakatba (legnagyobb hiba).**  
- [T] A brief valódi mércéje: a javított okcsoportok hibafajtái tűnjenek el a három lapon az olvasói helylistán mérve, és az ismert-lista csak fogyjon (F280_ENYHE_KOR_BRIEF.md, „4. Elfogadási feltételek”).  
- [T] Ehelyett jelentésként a gyors próba számai mentek fel (TEREMT 31→28, HAMART 103→102, ISTENTISZT 40→33), miközben utólag kiderült, hogy ennek nagy része zaj/prozahiba, nem a kör célja.  
- [K] Ez kommunikációs és irányítási hiba: a csapat nem azt optimalizálta, amit a szerkesztő látni akar („látható hibák tűnjenek el”), hanem egy torz proxyt. Emiatt teljesen jogos a „túl keveset javult” reakció.

**2. Túl kicsi lépés + túl nagy körítés (átfutási idő gyilkos).**  
- [T] A folyamat PR-onként: ág, tesztek, gyors próba, teljes kapu, független ellenőr, javítókör, merge; a teljes kapu PR-onként egyszer kötelező (F280_MINTAIV.md, 11. szakasz; F280_ENYHE_KOR_BRIEF.md, 3. és 7. pont).  
- [T] A 0+1. lépésre elment ~4,2 óra, és még csak a 2. lépés fut; az ellenőr már itt is javítókört kért.  
- [K] Itt nem a kódolási sebesség a fő baj, hanem a tranzakciós költség. Öt külön PR-re ugyanaz a nehéz adminisztráció: rossz csomagolás.

**3. A hatókör nincs összhangban a „látható javulás” elvárással.**  
- [T] Az enyhe körből ki van véve a próza 122 enyhe helye és több, szemre zavaró tétel (F280_ENYHE_KOR_BRIEF.md, „2. Hatókör – Nincs benne”).  
- [K] Ha a szerkesztő a lapon látott hibákat várja eltűnni óránként, de azok egy része eleve nincs a körben, akkor garantált az elégedetlenség.

**4. Folyamat- és szerepterhelés túl nagy (integrátor mint szűk keresztmetszet).**  
- [T] Az integrátor mért terhelése 36,2% volt (MUNKAMENET.md, „Nincs figyelőkör…”, hivatkozott mérés).  
- [K] Túl sok koordinációs súrlódás maradt. A rendszer „biztonságos”, de lassú. Jelen célra (látható gyors javulás) túlbiztosított.

**5. Mellékszál-zavar a kritikus úton.**  
- [T] Közben ANTROP bemenetjavítás is futott, ráadásul 8 egymás utáni futásban jött elő ugyanaz a hiány az első hiányzó sornál megállás miatt.  
- [K] Ez klasszikus throughput-romboló kontextusváltás. A fő kör ciklusidejét rontja.

---

### 2) A négy javaslat minősítése

1) **Új mérce: PR első sora = eltűnt olvasói hibahelyek száma, laponként.**  
**Döntés: IGEN, kötelezően.**  
- [T] Ez illeszkedik a brief eredeti elfogadási logikájához (olvasói helylista) (F280_ENYHE_KOR_BRIEF.md, 4. pont).  
- [K] E nélkül továbbra is félre fogtok jelenteni.

2) **Két zajos detektor szűkítése.**  
**Döntés: IGEN, de ne blokkolja a javítást.**  
- [T] A gyors próba nagy része zaj volt.  
- [K] 1 session-óra jó befektetés, mert visszaadja a jel-zaj arányt, de ez csak „műszerjavítás”, nem fő termelés.

3) **Lépések 3–7 egy körben, egy teljes kapu + egy független ellenőr.**  
**Döntés: MÓDOSÍTVA.**  
- [K] Ne egyben 3–7, hanem **két csomagban** (3–5 és 6–7). Így 5 nehéz kör helyett 2 lesz, de marad visszagörgethetőség. Egyetlen giga-PR túl kockázatos.

4) **Próza 122 helye és HAMART prózahibák külön kérdés, utána.**  
**Döntés: NEM így; MÓDOSÍTVA.**  
- [K] Külön kérdés legyen, de **ne utána**, hanem párhuzamos gyorssávban, saját mércével. Különben a szerkesztő továbbra is azt látja, hogy „alig változik a lap”.

---

### 3) Mit csinálnék másként, hogy óránként sok látható hiba tűnjön el (nem jóindulatra építve)

1. **Egyetlen kanonikus szám:** `OPEN_VISIBLE_ERRORS` (három lap összes nyitott hibahelye az olvasói helylistából, scope-taggel).  
   - Gépi előállítás PR-onként ugyanazzal a scripttel.  
   - PR template-ben kötelező: `előtte -> utána`, lapbontás.

2. **Kapu: „nincs nettó csökkenés = nincs merge”.**  
   - Ha PR scope-ja „javító”, akkor minimum `-N` (pl. -5) kötelező vagy indokolt kivétel döntésfájlban.  
   - Ez automata, nem szöveges ígéret.

3. **Nagyobb javítócsomagok, ritkább nehéz kapu.**  
   - Két bundle a maradékra, nem öt PR.  
   - A gyors teszt megy commitonként, teljes kapu + független ellenőr bundle-végen.

4. **Két külön scoreboard:**  
   - `GENERATOR_NONPROSE_OPEN` (enyhe kör célja)  
   - `PROSE_OPEN` (122 + HAMART próza)  
   Így nem keveritek össze a javulást zajjal.

5. **Mit hagynék el a mostani rendből:**  
   - Elhagynám a lépésenkénti teljes kaput és független ellenőrt.  
   - Elhagynám a gyors próba headline-szerepét (maradjon csak őr).  
   - Elhagynám az ad hoc mellékszál-befolyást a fő körben (ANTROP csak külön, kivéve blocker).

---

### 4) 5 lépéses végrehajtási terv (ár + várható látható hibahely-csökkenés)

> A számok becslések a jelen tényekből; pontos baseline kell az első lépésben.

| Lépés | Tartalom | Ár (session-óra) | Várható eltűnő látható hibahely |
|---|---|---:|---:|
| 1 | Kanonikus mérőscript + PR-sablon + merge-kapu (`OPEN_VISIBLE_ERRORS` kötelező csökkenés) | 1.0 | 0 (mérőrendszer) |
| 2 | Zajos detektorok szűkítése (őrszám tisztítása), gyors próba címkézés: „nem release-mérce” | 1.0 | 0–2 (mellékes) |
| 3 | Bundle A: jelen 2. lépés lezárása + 3–5. lépés egy ágban, egy teljes kapu, egy független ellenőr | 3.0–4.0 | 12–20 |
| 4 | Bundle B: 6–7. lépés + adatlépések egy ágban, egy teljes kapu, egy független ellenőr | 3.0–4.0 | 10–16 |
| 5 | Párhuzamos gyorssáv: próza top-hibák (csak nagy gyakoriságú minták), saját kapuval | 2.0–3.0 | 15–30 |

**Összesen:** kb. **10–13 óra**, várhatóan **37–68** látható hibahely tűnik el a három lapon.  
[K] Ez már olyan tempó, amit a szerkesztő szemmel is „haladásnak” fog látni órás bontásban.

---

Röviden: nem a csapat „lassú”, hanem a mércét rosszul raktátok ki és túl drága tranzakcióra bontottátok a javítást. Ezt most folyamatból kell kigyomlálni, nem még egy motivációs körrel.
