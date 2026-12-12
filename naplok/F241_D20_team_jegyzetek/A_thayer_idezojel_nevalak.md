# D20: THAYER-IDEZOJEL-ANGOL és THAYER-NEVALAK-ANGOL — pontosság, lánc, gyökérpont (csak olvasó felmérés)

proveniencia: scope=THAYER-IDEZOJEL-ANGOL (779) + THAYER-NEVALAK-ANGOL (677), a teljes találathalmaz, 17 220 Thayer-szakasz (B78 utáni magyar szöveg) | forras=python eszkozok/folt_szamlalo.py (thayer_hu, thayer_angol) + a scratchpad szkriptjei: `C:\Users\bases\AppData\Local\Temp\claude\s\513276596537\scratchpad\a_idez.py … a_idez6.py, a_nev.py … a_nev4.py, a_lap.py, a_lap2.py, a_lanc.py` | ts=2026-12-12 | modell=claude-sonnet-5-5
A számlálók újramérve: THAYER-IDEZOJEL-ANGOL 779, THAYER-NEVALAK-ANGOL 677 (egyezik a megbízással).

## 0. Fő lelet (két mondatban)
1. **Az idézőjel-ok nem hiba, hanem szerkesztői döntés következménye:** a DT537 (`DONTESEK.md` 579. sor, orkesztrátor, 2026-11-02, (a) pont) kimondja, hogy a Thayer forrás aposztrófos `'…'` idézete a fordításban aposztrófos MARAD (prompt `forditas/prompt_v5_2.md` 3. pont), a forrás `"…"` idézete lesz `„…”` (301 Thayer-sorban megvan). A találat tehát a kapuval és a prompttal egyező kimenet; az „ok” csak a D20-mérce (gépi számláló 0) miatt hiba, tartalmilag nincs fordítási tévedés. A javítás a DT537 (a) módosítása, azaz szerkesztői/integrátori döntés.
2. **A névalak-ok kétharmad–háromnegyed része valódi, de a számláló túl tág:** 677-ből ~533 klasszikus szerzőnév angol alakban (a repóban a magyar alak máshol 100–1500-szor áll), ~144 viszont nem szerzőnév: 124+2 az E. A. Sophocles modern szótára („Sophocles' Lexicon”, „Sophocles professzor”, Ellendt „Lex. Sophocles”), 17 modern lexikon latin/angol címe (`Lex. Homer`, `Lex. Polybius`).

## 1. THAYER-IDEZOJEL-ANGOL (779)

### 1.1 Pontosság: a detektor (`(?<![\w’'])'[^'\n]{2,60}'(?![\w])`) pár-szinten tiszta
Gépi vizsgálat az összes 779 találaton (`a_idez4.py`): nyitó-záró pár; szóköz a szélén 1 (G0061 sz4, a nyitó ' után szóköz, de valódi idézet); zárójel-egyensúlyhiány, birtokos-/elíziós aposztróf, csak írásjel: 0. **Aposztróf-álpozitív: 0 / 779** (a `Winer's`, `ἐφ'`, `κατ'` alakokat a lookbehind/lookahead már kizárja). Nincs mire szűkíteni a mintát: nincs bizonyított álpozitív.

A 779 szerkezete (`a_idez5.py`; a forrás = `thayer_szakaszok.tsv` angol szövege):

| kategória | db | példa (kulcs) |
|---|---|---|
| B. fordított magyar szöveg, az angol forrásban más szöveg áll (glossza / idézet fordítása), magyar | 583 | 'rendezett csatasor' (G5010 sz5); 'elpusztult' (G5351 sz2); 'nagy zajjal' (G4739 sz2) |
| B. fordított, de angol/német vagy tipikusan angolos szó is van benne | 14 | 'a hegy fia' (G5207 sz6) |
| B. fordított, görög/héber betűkkel kevert | 4 | 'ayin ע szigmává ς' (G1007 sz2) |
| A. a forrásban azonos alakban áll (nem fordított): angol szöveg vagy cím (R. V. széljegyzet, mű- és fejezetcím) | 81 | 'Or lives' (G5590 sz6); 'Critical Notes' (G1097 sz12); 'to hold on,' (G4981 sz2) |
| A. azonos a forrással, nem angol: német/latin/átírás/fordítatlan egyszavas | 92 | 'Geist Gottes,' (G4151 sz13); 'ibi ut sint omnia parata' (G2443 sz21); 'fust' (G4435 sz2) |
| A. azonos a forrással, görög | 5 | 'κώμην Κεφαρνωμην' (G2584 sz2) |
| összesen | 779 | A = 178 (nem fordított idegen szöveg), B = 601 (fordított) |

Szakasz-szint: 562 szakasz hordoz találatot; 537 szakaszon a forrás és a magyar szöveg `'…'`-párjainak száma azonos (DT537 szerint), 22 szakaszon a magyar többet ad (a fordító a forrás `` `…' `` vagy tört párját párosította), 3-on kevesebbet. Tehát a forrás szerinti jelölés megmarad, nem a fordító találja ki.

Nem az idézőjel-ok része, de a javítandó halmazhoz tartozik (a számláló nem látja): 62 hosszabb (61–400 karakteres) `'…'` pár, 54 backtick-nyitású `` `…' `` pár, 27 toldalékos záróval (`'x'ban`), kb. 100+ további törött pár; összesen a valódi „angol idézőjeles” szöveg kb. 920–950 hely. A számláló 779-e tehát alsó becslés; a nulla-mérce teljesítéséhez a számlálót és a javítást együtt kell bővíteni, különben a javítás a szomszédos 100+ helyet nem fogja, és a számláló mégis 0 lesz (néma hiány).

A magyar „…” a Thayer-szövegben 319 jel (301 szakasz), a `”` 319; `“` 0; ASCII `"` 72 (ezek a 301-ből nem tűntek el: magyarul `„` + `”`, a 72 a forrás páratlan jele, DT537 4. pont). Az aposztróf összes 4219, ebből 2661 nem a detektoré: 1709 szón belüli (`Winer's Grammar`, `WH's Appendix`, `Alex.'s Kitto`), 798 szó utáni (`ἀφ'`, `κατ'`), 124 szó előtti (nyitó, `'azoknak, akik …`), 30 egyéb.

### 1.2 Lánc: hol keletkezik
1. Nyers: `konkordancia/lexikonok_nyers/Thayer.lexicon` (6012 `'`, 213 `` ` ``, `&quot;`/`&#39;` 0) és `konkordancia/Thayer_teljes.tsv` (5547 `'`, 56 `` ` ``, 710 `"`): Thayer saját ASCII-jelölése (`'…'` glossza/idézet, `"…"` idézet). Itt keletkezik a jel.
2. `adat/thayer_szakaszok.tsv` (angol, bont.py; 551 szakaszban 767 `'…'`-pár) — szöveget nem módosít.
3. Fordítás: `eszkozok/thayer_jelolt/forditas.py` 8. és 52. sor → `forditas/prompt_v5_2.md` 269–282. sor („Kiegészítő szabály (v5.2) — idézőjelek”): `"…"` → `„…”`, `'…'` marad. Eredmény: `adat/forditasok.tsv` (`szotar=Thayer`, `jelentes_szam=sz<n>`). A 8. kapu (`8_idezojel`) csak `"`//2 + `“` + `«` párokat számol a forrásban, a fordítás minden `„` és `»` jelét — ezért DT537 az aposztrófot nem cseréli.
4. B78 `adat/szotar_hu_javitas.tsv` (1428 sor): pontos egyezésű csere, csak foltok; idézőjelet nem normalizál.
5. Lapgen bemenet: `eszkozok/lapgen/bemenet/gerinc.py:648–670` `thayer_fa()`; a B78 itt érvényesül a 664. sorban (`hu = jav.javit('Thayer', strong_kod, kulcs, f[0])`). Ez az **egyetlen** hely, ahol a lapgen a Thayer `forditas_hu`-t olvassa (`forditasok.nyers('Thayer', …)`: gerinc.py:661–662; kereséssel ellenőrizve). A javított szöveg `Forrasszoveg`-ként (jegyzek.py:354) megy tovább: kártya, glossza, 2.1 tábla ugyanazt látja.
6. Megjelenítés: szótári kártya (4.2) szó szerinti idézete, markdown; nincs további tipográfiai szűrő.

A mérés tükre: `eszkozok/folt_szamlalo.py:80–93` `thayer_hu()` (ugyanazt a B78-cserét alkalmazza a `forditasok.tsv`-n, 91. sor), a két ok 196–228. sor.

### 1.3 Gyökér-javítási pont
- **Javasolt:** `eszkozok/lapgen/bemenet/gerinc.py:664`, közvetlenül a `jav.javit(...)` után: egy determinisztikus Thayer-tipográfiai normalizáló (új modul pl. `eszkozok/lapgen/bemenet/thayer_tipografia.py`, a B78 `SzotarHuJavitas` mellé), amely a `'…'`/`` `…' `` párokat `„…”`-re cseréli, védelemmel az elízióra/birtokosra (`\w'`), a páratlan jelre és a beágyazásra (belül `»…«`). Egy hely, egy szöveg: a kártya, glossza és tábla ugyanazt kapja; a szakaszhatáron átnyúló idézet (nincs pár) érintetlen marad, és külön lista kell róla.
- **Nem a `forditasok.tsv`/prompt:** ott a cserét a 8. kapu és a `forras_hash`-sor megtörné (DT537 indoka), és 17 220 sort kellene újraírni. A prompt v5.2 módosítása csak az új fordításokra hat.
- **Számláló:** a `folt_szamlalo.thayer_hu()` ugyanazt a normalizálót hívja a `javit` után (91. sor), különben a 779 nem csökken; a normalizálót a két helyről közös modul adja (ne másolat).
- **Nincs meglévő tipográfiai normalizáló** a Thayer-ágon (kerestem: `eszkozok/lapgen`, `szotari_glossza.py` — csak `„…”`-t *olvas* (`_IDEZET_RX`, 165. sor), nem ír; a `bdb_jelolt/hu_illeszt.py`, `bont.py` találatai máshoz tartoznak). A BDB-oldalon nincs mit átvenni.
- **Fontos következmény:** a `szotari_glossza._IDEZET_RX` `„([^„”]{3,400})”` mintája a kártya glosszáit a `„…”`-ből szedi; a ' → „ csere ezt a mintát is érinti (új idézetek kerülhetnek a glosszába) — a normalizálás után a kártyát újra kell mérni.

### 1.4 Az olvasó látja-e (D20-generator-s8-20261212, 4 előnézet)
A `lexikon/*_TUDOMANYOS.md` négy fájlban összesen **8** Thayer-eredetű `'…'` idézet látszik (a többi 17+4+3 találat `'\t'` kódrészlet, nem Thayer): ANTROP-001: 'szféra' (434. sor), 'norma', 'Geist Gottes,', 'Isten Szelleme' (459. sor), 'Or lives' (569), 'Or natural, Or animal' (619); HAMART-001: 'elpusztult', 'tönkretenni' (1119). ISTENTISZT-001 és TEREMT-001: 0. Az olvasó tehát lapon legfeljebb pár idézetet lát (szótári kártya Thayer-szövege); a 779-ből a lapokra ennyi jut. Az aposztróf-használat egyébként a lapokon: 26/126/27/10 `'`, magyar `„`: 96/396/174/246.

## 2. THAYER-NEVALAK-ANGOL (677)

### 2.1 A találatok megoszlása névalakonként (`a_nev.py`)
Diodorus 176 (170 szakasz), Sophocles 168, Aelian 65, Demosthenes 59, Aristophanes 38, Euripides 37, Strabo 34, Theophrastus 29, Aeschylus 23, Homer 16, Pindar 15, Hesiod 7, Lucian 4, Polybius 3, Xenophon 1, Thucydides 1, Aristotle 1; 17 különböző alak, 549 szakasz. (A lista 21 névből áll: Herodotus, Plutarch, Isocrates, Epictetus stb. 0 találat.)

### 2.2 Kategóriák (`a_nev2.py`, `a_nev4.py`)
| kategória | db | megjegyzés |
|---|---|---|
| klasszikus szerzőnév folyó szövegben/forráshelyen (`Sophocles Antig. 1204`, `Diodorus 18, 46`, `Aelian v. h. 5, 4`) | ~533 | valódi: ezek magyarul állnának |
| E. A. Sophocles modern szótára / Ellendt `Lex. Sophocles` („Sophocles' Lexicon”, „Sophocles Glossary”, „Sophocles professzor”, „Sophocles pedig Lex.-ében”) | 126 | NEM szerzőnév a klasszikus értelemben: 19. századi lexikográfus (Thayer irodalmi hivatkozása); angolul marad (a sigla-tábla a modern szerzőket `változatlan`-nak veszi) |
| modern lexikon latin címe (`Ebeling, Lex. Homer` 13, `Lex. Polybius` 3, `Lex. Euripides` 1) | 17 | cím, nem névalak; `thayer_sigla.tsv` 91. sor: `Lex.` = „Lexicon a műcímben”, változatlan |
| összesen | 677 (+0 egyéb) | 533 + 126 + 17 = 676, +1 határeset |

Szűkített detektor: `(?<!Lex\. )(?<!Lexicon )\b(NEVEK)\b(?!'?s? ?,? ?(Lexicon|Glossary|Lex\b|Gloss))(?! \(Lexicon)` → 535 (ebben még 2 modern „Sophocles” van: G2443 sz18, G4608 sz2; a szűkített minta alsó becslése 533). Álpozitív a bizonyított 142–144 hely (valódi példák: G3521 sz3 `Sophocles' Lexicon, a címszónál`; G5501 sz2 `Ebeling, Lex. Homer`; G3825 sz3 `Ellendt, Lex. Sophocles`; G4097 sz2 `Sophocles' Glossary`). A szűkítés a számláló pontosságát 79%-ról ~100%-ra viszi.

### 2.3 Létezik-e magyar névalak-tábla
- **Igen, részben:** `adat/thayer_sigla.tsv` (SEMA 2.37): 16 `antik szerző` és 13 `modern szerző` sor, `magyar_alak` oszloppal; a `thayer_jelolt/thayer_kapuk.py` 16. kapuja (`16_sigla`, gátoló) fordításkor ellenőrzi a **besorolt** sorokat. Szerepel: Xenophon→Xenophón, Herodotus→Hérodotosz, Homer→Homérosz, Polybius→Polübiosz, Lucian→Lukianosz, Thucydides→Thuküdidész, Aristotle→Arisztotelész, Plutarch→Plutarkhosz, Plato→Platón, Philo→Philón, Josephus→változatlan, Athen.→Athénaiosz. **Hiányzik** (a találatok 11 névalakja): Aeschylus, Sophocles, Euripides, Diodorus, Aelian, Demosthenes, Aristophanes, Strabo, Theophrastus, Pindar, Hesiod — ezek 100%-ban a táblán kívüli nevek (a 6 benne lévő névnek összesen 7 találata van: Homer 3 + `Lex. Homer` miatt, Xenophon, Thucydides, Aristotle 1-1: a kapu ablakán kívül esők).
- A `adat/terminologia.tsv` a Xenophon/Herodotus/`from Homer down` sorokat adja (DT26 #22). Önálló exonima- vagy stílusszabály a `CSAPDAK.md`-ben, `adat/SEMA.md`-ben nincs (grep `exonim`, `nevalak`, `szerzőnév`: csak 2.37 és a 916. sor idézőjeles megjegyzése).
- A magyar alakok a Thayer-szövegben már használatban vannak, így a cél-alak adott: Aiszkhülosz 396, Euripidész 226, Szophoklész 250 (a tragikus), Diodórosz 250, Aelianus 98, Démoszthenész 177, Arisztophanész 248, Sztrabón 72, Theophrasztosz 87, Pindarosz 206, Hésziodosz 99, Lukianosz 259, Homérosz 1552 stb. (a repóban a Latin/magyar alak elhasonlása a gyakoribb; a 677 maradék). A detektor listáján kívül is van nem magyarított latinos alak: Dionysius 72, Herodian 38, Suidas 32, Hesychius 28, Eusebius 32, Cicero 92 (ez magyarul is Cicero), Antoninus 45, Caesar 26, Ignatius 49, Justin 23, Lysias 23, Alciphron 16, Tacitus 16, Aeschines 15 stb. — a számláló (és a javítás) ezeket nem látja; ha az „ok” a szerzőnév-egységesség, a hatókör kb. 700 további hely.

### 2.4 Szerkesztői döntés a külső szótári idézetek idézőjeléről/szerzőneveiről
- Idézőjel: **DT537** (2026-11-02, orkesztrátor; `F07_THAYER_ELES_BRIEF.md` 231. sor) — az aposztrófos idézet marad. A szerkesztő saját szava nincs.
- Szerzőnév: prompt `forditas/prompt_v5.md` 153. sor, 7. szabály („Szerzőnevek egységesen: Philón, Josephus, Tertullianus, Plutarkhosz; a terminológia az irányadó”), DT26 #22 (a szerkesztő jóváhagyása a Xenophón/Hérodotosz alakra, 2026.10.01), `thayer_sigla.tsv` magyar_alak-sorok (modell-javaslat, `besorolas_proveniencia`).
- `origin/main:naplok/F241_IRANYITAS.md`: a 28. sor a teljes lapot néző nyelvi kapuból **kiveszi** a „szótári idézet, BDB/Thayer-szöveg”-et; a 127. sor („A mérce: okonként egy gépi számláló… ok kész, ha 0”) a D20-mérce forrása. Az idézőjelről vagy szerzőnévről a szótári idézetben külön döntés ott nincs (grep: „idézőjel”, „névalak”, „THAYER-”).

### 2.5 Gyökér-javítási pont a névalakra
- Itt is `gerinc.py:664` után (ugyanaz a hely): egy kulcs→magyar név táblával (új adat `adat/thayer_nevalak.tsv` vagy a `thayer_sigla.tsv` új típusa), szóhatáros cserével és kontextus-védelemmel (nem cserélendő: `Sophocles'?s? (Lexicon|Glossary|Lex)`, `Lex. <név>`, `Sophocles professzor`, `Lex.-ében`). Szabály: az 11 hiányzó alak magyar párja + a védelem; ami a `thayer_sigla.tsv`-ben már van (6 név), azok a találatai (7 db) ugyanazzal a táblával mennek.
- A tábla soraihoz a magyar alakot a szerkesztő hagyja jóvá (a tábla tartalma lapra kerül: Aiszkhülosz vs. Aeschylus; Szophoklész vs. Sophocles; Diodórosz/Diodórosz Szikuliosz).
- Számláló: `folt_szamlalo.py:191` `NEVEK` + a 196. sor mintája a védelemmel bővüljön; a mérés ugyanarra a normalizálóra támaszkodjon.

## 3. D20-előnézetek névalakja (`a_lap.py`)
Négy `TUDOMANYOS.md`-ben összesen **5** angol névalak: ANTROP-001: Euripides (Hec. 571), Sophocles' Lexicon (modern, nem cserélendő), Strabo 1, 3, 5, Aelian v. h. 1, 32; TEREMT-001: Euripides (Phoen. 1632); HAMART-001 és ISTENTISZT-001: 0. Valódi, cserélendő: 4, modern lexikon: 1.

## 4. Szerkesztői/integrátori döntést igénylő kérdések (a javítás tartalmat ír a lapra)
1. **Idézőjel (DT537 (a) felülírása):** a Thayer `'…'` idézetei (601 fordított + 178 idegen nyelvű) a lapon legyenek-e `„…”`? Ha igen, a DT537 (a)-t új döntés váltja; döntendő a 178 nem fordított idegen szöveg (angol/német/latin) jelölése (`„…”` vagy dőlt), és a beágyazás (`»…«`).
2. **Névalak-tábla:** a 11 hiányzó szerzőnév magyar alakja (a szerkesztő jóváhagyása; a javasolt: Aiszkhülosz, Szophoklész, Euripidész, Diodórosz, Aelianus, Démoszthenész, Arisztophanész, Sztrabón, Theophrasztosz, Pindarosz, Hésziodosz).
3. **E. A. Sophocles és `Lex. <név>` címek:** maradjon-e angolul (javaslat: igen, ezek modern szerző/műcím; a számláló szűkítése).
4. **Hatókör:** a 700 további latinos szerzőnév (Dionysius, Herodian, Suidas…) és a ~100+ detektoron kívüli idézőjeles pár a D20 része-e, vagy külön ok. Enélkül a számláló 0, a lap mégis vegyes marad.
