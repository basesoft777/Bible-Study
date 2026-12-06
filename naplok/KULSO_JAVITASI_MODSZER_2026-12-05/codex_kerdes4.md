<!-- proveniencia: scope=a koordináció megtartása a javítás alatt | forras=OpenRouter openai/gpt-5.3-codex (kért: openai/gpt-5.3-codex), provider=OpenAI | ts=2026-12-05T22-21-47 -->
# Kérdés a kódolásra szánt csúcsmodellnek: a koordináció megtartása

**Ajánlás egy mondatban:** zárjátok le azonnal a „mi az igaz állapot?” kérdést egyetlen repóbeli állapotgéppel (tervlépés + döntés + aktív session), különben a következő 15–30 órát adminisztrációs zaj fogja megenni, nem a generátorjavítás.

## 1) Legnagyobb szétesési kockázatok (rangsor)

### 1. Szétkent, egymásnak ellentmondó igazságforrások
- A terv hivatalos táblája (`adat/terv_lepesek.tsv`) a 241 szálon Z15-nél megáll; Z16 és a ma eldöntött módszerlépések nincsenek benne. [T] (`adat/terv_lepesek.tsv`, 241 sorok)
- Közben az iránylap már új módszert ír 15–30 óra / 4–5 regenerálás becsléssel. [T] (`IRANY.md`, „Átállás az új lapgenerátorra… Z16 után…”)
- A tényleges irányító döntések külön, repón kívüli fájlban élnek. [T] (feladatleírás + „A gazdáknak szóló döntésfájl…”)
- **Következtetés:** nincs egyetlen kanonikus állapot, ezért a sessionök nem ugyanabból indulnak; ez a #1 szétesési forrás. [K]

### 2. Kézi, törékeny döntés-disztribúció (scp + md5 + 3. sor)
- Integrátor-azonosító és érvényes szakasz egy repón kívüli fájl 3. sorában, kézi másolással VPS-re, md5 ellenőrzéssel. [T] (feladatleírás; integrátor-átadó első blokk)
- A `MUNKAMENET.md` viszont explicit azt írja: „repón kívüli jegyzet nincs.” [T] (`MUNKAMENET.md`, „Két gép”)
- **Következtetés:** már most szabály-önellentmondás van; egyetlen elgépelés/elmulasztott scp rossz gazdát futtat rossz briefen. [K]

### 3. Átadási churn + túl sok integrátorcsere
- Z16: 9 gazda-session + 8 átadó. [T] (feladatleírás; `naplok/F241_Z16_ATADO_1–8.md`)
- Integrátor ma 3 csere; átállás alatt 23 integrátor-session. [T] (feladatleírás; döntésfájl 3. sor)
- **Következtetés:** ilyen churn mellett csak gépi kényszer működik; „olvassa el az átadót” típusú fegyelem nem skáláz. [K]

### 4. Kommunikációs késleltetés a két gép között
- VPS `SendMessage` visszatartva; kérdés csak a záróüzenet első 400 karakterében jut át, teljes szöveg az ágon. [T] (`CSAPDAK.md`, „Üzenet a VPS-ről”; feladatleírás)
- Esemény-indított fordulóban nem lehet új sessiont indítani. [T] (feladatleírás; `MUNKAMENET.md`, „Sessionindítás”)
- **Következtetés:** kérdés/akadálykezelés ciklusideje mesterségesen nő, nő a félreindítás esélye. [K]

### 5. Operatív túlterhelés az iránylapon
- 40 soros limit mellett a „Futó szálak” egyetlen bekezdése ~5000 bájt, 8 kivétellel. [T] (feladatleírás; `IRANY.md`)
- **Következtetés:** az iránylap elvesztette „gyors eligazító” funkcióját; már maga a koordinációs artefaktum is zajforrás. [K]

---

## 2) A 4 javaslat bírálata

### 1) Új módszer lépései a tervlépés-táblába, állapottal, PR-ral
**Verdikt: IGEN.**  
Indok: ez azonnal helyreállítja a kanonikus futási sorrendet; most pont ez hiányzik. [K]  
Megjegyzés: kötelező legyen lépés-azonosító a PR-ban, és CI bukjon, ha nincs vagy nem létező lépésre hivatkozik. [K]

### 2) Döntések repón belül (`dontesek/uj`, `naplok`), repón kívüli jegyzet helyett
**Verdikt: IGEN.**  
Indok: ez már le is van írva szabályként. [T] (`MUNKAMENET.md`, „Két gép”: „repón kívüli jegyzet nincs”)  
A mostani scp+md5 folyamatot ki kell dobni, mert csak hibacsatorna. [K]

### 3) Egyszerre egy generátor-író; következő gazda csak beolvasztásig készenlétben
**Verdikt: IGEN, MÓDOSÍTVA.**  
Indok: elv helyes, de nem elég kimondani. [K]  
Kell egy gépi zár (lock), különben megint szokásjog marad. [K]

### 4) PR első sora fix státusszal + napi egy irány-lap sor
**Verdikt: MÓDOSÍTVA.**  
- PR első sor: **IGEN**, de gépi ellenőrzéssel (template + CI lint). [K]  
- Napi IRANY-sor: **NEM** így; az IRANY már túlterhelt. [T] (5000 bájt/8 kivétel)  
Helyette auto-generált napi állapotfájl legyen külön (`naplok/ALLAPOT_NAPI.md`). [K]

---

## 3) Mi hiányzik (csak nem-emlékezet alapú), és mit hagynék el

### Hiányzó mechanizmusok

1) **Egyetlen kanonikus futásállapot-fájl a repóban**  
`adat/futas_allapot.yaml` (aktív lépés, owner session ID, gép, blokkerek, stop-criterion státusz). [K]  
- CI ellenőrizze sémát és hogy az aktív lépés létezik a `terv_lepesek.tsv`-ben. [K]

2) **Állapotátmenet-kapu a tervlépésekhez**  
- Script: csak megengedett átmenet (`nyitott -> folyamatban -> kesz/elvetve`). [K]  
- PR merge csak akkor, ha a PR hivatkozik lépésre és az átmenet szabályos. [K]

3) **Generátor-író lock**  
`adat/generator_lock.json` (branch, session, timestamp). [K]  
- CI bukjon, ha másik nyitott PR is módosítja a lapgen-kritikus fájlokat lock nélkül. [K]

4) **Stop-point kapu (20 óra / 2. lap)**  
A ma nyitott kérdést (megállási pont) ne szövegben kezeljétek, hanem mérhető mezőkkel a futásállapotban; threshold elérésekor „mandatory review” címke/merge-stop. [K]

### Mit hagynék el most azonnal

- **Repón kívüli döntésfájl + scp + md5**: teljesen. [K]
- **IRANY-ba ömlesztett kivétel-halmaz**: csak policy maradjon ott, futási részletek menjenek tervlépésbe/naplóba. [K]
- **Dupla státuszolás átadóban + IRANY-ban + ad-hoc chatben**: kanonikus a tervlépés + futásállapot + PR fej. [K]

---

## 4) Végrehajtás 5 lépésben (sorrend, költség, nyereség)

1) **Tervlépés-rendbetétel (Z16 + új módszer + stop-point sorok felvétele)**  
**Ár:** 1.5–2.5 session-óra  
**Nyereség:** azonnal egyértelmű lesz, mi fut, mi következik, mi lett elvetve; csökken a félreindítás. [K]

2) **Repón kívüli döntéscsatorna lekapcsolása, repóbeli döntésfájl kötelezővé tétele**  
**Ár:** 2–3 óra  
**Nyereség:** megszűnik az scp/md5 emberi hibaútvonal; visszakereshető, auditálható döntéslánc. [K]

3) **PR-kapu: kötelező fej („Mérce · Állapot · Következő · Akadály”) + lépés-ID ellenőrzés**  
**Ár:** 1.5–2 óra  
**Nyereség:** az integrátornak nem kell átadó-vadászat; állapot gépileg olvasható. [K]

4) **Generátor-lock bevezetése (egy író ténylegesen, nem csak szabályként)**  
**Ár:** 2–3 óra  
**Nyereség:** kizárjátok a párhuzamos, konfliktusos lapgen-írást; kevesebb újragenerálás-veszteség. [K]

5) **IRANY karcsúsítás + napi auto-státusz külön fájlba**  
**Ár:** 1–2 óra  
**Nyereség:** az IRANY újra olvasható lesz; napi követhetőség marad, de nem keveredik a stratégiai szabállyal. [K]

**Összesen:** kb. 8–12.5 session-óra.  
Ez kevesebb, mint egy rosszul koordinált 4–5 regenerálásos kör rejtett vesztesége. [K]
