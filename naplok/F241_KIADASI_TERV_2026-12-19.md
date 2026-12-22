# F241 — a kiadásig vezető terv (2026-12-19)

**Jóváhagyva:** a szerkesztő, 2026-12-19, a kérdésre „Elfogadod a tervet a hét javaslatommal?”: „Igen, elfogadom”. A hét döntés és a terv státusza: `naplok/F241_IRANYITAS.md` D40. Az élő lépésállapot a tervlépés-táblában (`adat/terv_lepesek.tsv`, 241 KI/KU), ez a fájl a jóváhagyott tervezet pillanatképe. A lenti „Mért lelet” sor és a 3. szakasz a jóváhagyás előtti állapotot írja (pl. a D39 azóta a main-en van, #1284).

**Mért lelet:** 24 lépés a kiadásig (KI0–KI21, KI1b, KI2b): 2 kész, 6 fut, 16 vár vagy nyitott. A becsülhető kritikus út kb. 16–20 session-óra (×1,7-tel), 5 lépés nem becsülhető. 9 kiadás utáni, már döntött tétel (KU1–KU9). 22 ellentmondás vagy lyuk, ebből 8 a szerkesztő döntését kéri. A legnagyobb lyuk: **a D39 nincs a main-en**, csak egy helyi, pusholatlan ágon.

*scope=a lent nevezett források a 2026-12-19 kb. 16:40 CET-i állapotban (origin/main `4dc58eeca`, a #1282 és a DT1220 után) | forras=`CLAUDE.md`, `IRANY.md`, `naplok/F241_IRANYITAS.md` D19–D38 és „Nyitott kérdések” (origin/main), a D39 a `claude/f241-d39-sorrend` ágról (`e8d083423`, helyi, nincs push), `adat/terv_lepesek.tsv`, `adat/SEMA.md` 2.79, `eszkozok/ellenorzes/szabalyok.py` E45, `archivum/F241_C5_LISTA_2026-12-14.md`, `naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md`, `naplok/F241_KULSO_FELADATOK_OSSZESITO_2026-12-19.md`, `naplok/F241_orkesztrator_atado_2026-12-19.md`, `gh pr list`, `git log`, `git branch -r`, `list_sessions` | ts=2026-12-19T16:40+01:00*

*Csak olvasó tervező írta (claude-opus-5-5). Kódot, adatot, követett fájlt nem írt. Új külső modelles kört nem javasol (a szerkesztő, 2026-12-19: „egyszeri alkalom volt. és igy végtelen történet lesz”). Új hibakeresést sem nyit, csak a D39 egyszeri kettős átolvasását. Tartalmi kérdést (határ, lapmondat) nem dönt el, csak megjelöl.*

**Mi ez.** A kiadás tárgya a HAMART-001 (3. kiadás) és az ISTENTISZT-001 (2. kiadás), az összevont C5 után. Az ANTROP-001 nincs benne: az írási folyamat áttervezéséig áll (D38). A lépések a D39 sorrendjét követik (a szerkesztő, 2026-12-19: „Igen, így menjen”). A függés és a kész-mérce lépésenként rögzítve van, így bármelyik orkesztrátor újratervezés nélkül indíthatja a következő szabad lépést. Szabad lépés: `vár` vagy `nyitott` állapotú, és minden `függ`-je kész.

**Azonosító.** **KI** (kiadás) és **KU** (kiadás után), nem „K”: a „K<n>” már foglalt. Az F241-K1–K58 a kérdések azonosítója, a K54 és a K57 pedig élő lépésnév. A `eszkozok/feladatok.py` tervsor-mintája (`JAVASLAT_TERVSOR`) a „241 K54”-et tervsornak olvasná. A KI/KU alak illeszkedik erre a mintára és az E45 `lepes` mezőjére is.

**Jelek.** Ki dönt: **S** = szerkesztő · **O** = orkesztrátor · **G** = gazda. Lapgen: **igen** = lapgen-osztályú futás (gépenként egyszerre egy, D25/D31); „lapra hat” = a változás a lap szövegét módosítja. Állapot ma: kész · fut · vár (bemenete még nincs kész) · nyitott (nincs gazdája vagy ága). Becslés: mért alap → ×1,7.

---

## 1. Lépéslista

### Áttekintés

| ID | lépés | függ | állapot ma | ×1,7 becslés (session-óra) |
|---|---|---|---|---|
| KI0 | D39 és e terv a main-en | — | vár | 0,5–1,5 |
| KI1 | kapu-gyorsítás (PR) | — | fut | 0,85–1,7 |
| KI1b | rövid sáv a VPS-en + valódi falidő-mérés | KI1 | vár | ~2 |
| KI2 | doku-bevitel (#1281) | — | **kész** | — |
| KI2b | generátoroldali ellenőrzőlista (napló-PR) | — | fut (kész az ágon) | 0,3 |
| KI3 | Károli 1: szótövező (#1280) | — | fut | 0,85–1,7 |
| KI4 | adat 1: SECE (#1282) | — | **kész** | — |
| KI5 | két kapu (bemenet-teljesség, üres szakasz) | KI1 | fut | 0,85–1,7 |
| KI6 | Károli 2: K54-számlálójavítás + K54-mérések | KI3 | nyitott | 1,9–3,4 |
| KI7 | adat 2: BDB-hivatkozások (#1283) | — | fut | 0,5–1,2 |
| KI8 | Károli 3: héber szórend | KI6 | nyitott | 1,9–3,4 |
| KI9 | ISTENTISZT-001 B40 | — | fut | 0,5–0,85 |
| KI10 | #1267 vonzat/H7121 befejezése | KI3, KI7, KI8 | vár | 3,2 |
| KI11 | #1269 H8074 befejezése | KI3, KI7, KI8 | vár | 3,2 |
| KI12 | próza: igazolt hamis állítások | (D39: bevitel után) | nyitott | nem becsülhető (1,7–3,4/lap tájékoztató) |
| KI13 | K54 bukó mód | KI6, KI7, KI8, KI11 | vár | 0,85 + nem becsülhető |
| KI14 | egyszeri friss lap (2 lap) | KI1, KI2b, KI3, KI5–KI13 | vár | 0,5–0,85 |
| KI15 | egyszeri kettős átolvasás + családlista | KI14 | vár | ≥5,1 |
| KI16 | javítás okonként (D20) | KI15 | vár | nem becsülhető |
| KI17 | újragenerálás, csak a hibahelyek újranézése | KI16 | vár | nem becsülhető |
| KI18 | K57 (a)(b): B19-újraalapozás + kiadási száraz futás | KI17 | vár | 1,7 |
| KI19 | C5-lista frissítése | KI18 | vár | nem becsülhető |
| KI20 | összevont C5: a szerkesztő nézése | KI19 | vár | a szerkesztő ideje |
| KI21 | kiadás | KI20 | vár | nem becsülhető |

### 0. fázis — a terv a repóba

**KI0 — A D39 és ez a terv a main-en.** Ezzel a gazdák a jóváhagyott sorrendet a saját szabályuk szerint, az `origin/main`-ről olvassák (`F241_IRANYITAS.md` 7–13. sor).
- **bemenet:** `claude/f241-d39-sorrend` (`e8d083423`; worktree `D:/Claude/Bible-Study/f241-d39-sorrend`, nincs push); ez a tervezet; a B40-pont javítása (lásd 3.2).
- **függ:** —
- **kész-mérce:** `git show origin/main:naplok/F241_IRANYITAS.md` tartalmazza a „### D39” szakaszt, javított B40-ponttal. Az `adat/terv_lepesek.tsv`-ben ott állnak a KI- és KU-sorok, és az E45 zöld. A régi P/Z sorok rendezve (3.16).
- **lapgen:** nem. **ki dönt:** S (a terv jóváhagyása); O (doku-PR és merge).
- **állapot ma:** vár. **hivatkozás:** D39, DT1063 (közös mag), SEMA 2.79.
- **becslés:** 0,3–0,9 → 0,5–1,5. Gyenge alap: a #1281 (csak dokumentum, de 229 fájlmozgatással) indítástól merge-ig 0,9 óra volt.
- **opcionális KI0s:** a séma-bővítés (4. szakasz). Ez kódot érint (`szabalyok.py`, SEMA), és ütközik a KI5-tel a `SEMA.md`-n, ezért a KI5 után. Mért alap nincs; durván 1–1,5 → 1,7–2,6.

### 1. fázis — a bevitel, generálás nélkül (D38 (1), D39 1.)

**KI1 — Kapu-gyorsítás.** A push előtti kapu csak a változáshoz tartozó lépéseket futtatja, és a gépsornak lesz rövid sávja; a lapgen-osztályú futások így gyorsabban sorra kerülnek.
- **bemenet:** `naplok/KULSO_DEEPSEEK_kapu_gyorsitas_2026-12-17.md` + `.diff`; ág `claude/f241-kapu-gyorsitas` (5 commit, 15:40–16:16, helyi, nincs push, 14 committal a main mögött); fájlok: `eszkozok/push_elott.py`, `eszkozok/gepsor.py` és a tesztjeik.
- **függ:** — (a D38 szerint a kódos PR-ok közül elsőként olvad be; ütközési csoport P: a KI5 utána rebase-el).
- **kész-mérce:** CI zöld. A `teszt_push_elott.py` és a `teszt_gepsor.py` zöld; teszt igazolja, hogy ismeretlen esetben minden lépés fut. A független Opus-ellenőr RENDBEN, a „biztonság nem csökken” állításra külön is (D38).
- **eltérés a D38-tól:** az ág kivette az F291-et (`40e4d0cbe`: „a teljes kapu szűkítése (F291) kivéve”). Ez hatókör-szűkítés, O hagyja jóvá (3.4).
- **lapgen:** nem. **ki dönt:** G (kapuk-gazda, local_ea40bc59); O (merge, és a körkorlát: két javítókör már lefutott).
- **állapot ma:** fut. **hivatkozás:** D38 „A kapu-gyorsítás előre”.
- **becslés:** maradék 0,5–1 → 0,85–1,7. Alap: a SECE-gazda 2026-12-19-én 15:25-ös indítástól a 16:33-as merge-ig 1,1 óra.

**KI1b — A rövid sáv bekapcsolása a VPS-en és az első valódi falidő-mérés.**
- **bemenet:** a KI1 merge-e. **függ:** KI1.
- **kész-mérce:** a VPS gépsorán a `--rovid` él. Egy mért falidő-pár (előtte/utána) a teljes kapura, mert az összesítő szerint „valódi falidő-mérés nincs” (`F241_KULSO_FELADATOK_OSSZESITO_2026-12-19.md` 17. sor).
- **lapgen:** igen (egy teljes kapu, mérésként). **ki dönt:** O (D38: „a rövid sáv bekapcsolása a VPS-en a merge után az orkesztrátoré”).
- **állapot ma:** vár. **becslés:** ~1,2 (egy teljes kapu kb. 60 perc, `IRANY.md` 11. kivétel, + beállítás) → ~2.

**KI2 — A doku-bevitel (#1281).** **Kész:** beolvadt 2026-12-19 15:20Z (a 13 konzisztencia-javítás, a köztes fájlok kiköltöztetése, a SECE-fájlok átnevezése, a héber szórend kérdésfájlja).

**KI2b — Generátoroldali ellenőrzőlista és közös olvasói kérdés.** Az ANTROP-001 két olvasói naplójából kiszűrt 27 hibacsalád, családonként egy példahellyel; ezen megy végig a KI15 két olvasója.
- **bemenet:** `naplok/KIADAS_ANTROP-001_atolvasas.md`, `naplok/KULSO_CODEX_ANTROP-001_atolvasas_2026-12-14.md`; ág `origin/claude/f241-kiadas-hamart-ist` (`5b538f352`, pusholva, PR nincs).
- **függ:** —
- **kész-mérce:** a `naplok/F241_KIADAS_HIBACSALADOK_2026-12-19.md` A. része (L1–L27) és a `naplok/KIADAS_atolvasas_olvaso_kerdes_2026-12-19.md` a main-en, csak napló-PR-ban (D38).
- **lapgen:** nem. **ki dönt:** G (Kiadás-HAMART-ISTENTISZT gazda, local_370b9a5a, VPS); O (merge).
- **állapot ma:** fut (az ágon kész, PR nincs). **hivatkozás:** D35 „Kivétel: generátoroldali ellenőrzőlista”, D38.
- **becslés:** 0,2 → 0,3.

**KI3 — Károli 1: a szótövező öt köre (#1280).** A Károli-szavak szótári alakja helyes lesz; a lapon a 4.10 szólistája változhat.
- **bemenet:** `naplok/KULSO_CODEX_karoli_bevitel_2026-12-18.diff`.
- **függ:** — (ütközési csoport T: `adat/hibaokok.tsv`, `adat/javitosor_ok.tsv`, `eszkozok/folt_szamlalo.py`).
- **kész-mérce:** a `folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK --teljes` értéke 1 004 (3 008-ból); `teszt_hibrid_szotari_alak.py` 109/109, `teszt_folt_szamlalo.py` 53/53. Az E51 a figyelmeztető módban 1,00 / 0,24-et ad, elfogadás nincs. A #1282 után keletkezett ütközés feloldva. Az ellenőr újraellenőrzése RENDBEN, a CI zöld.
- **lapgen:** nem (lapra hat: a 4.10). **ki dönt:** G (Károli-gazda, local_7d9f3c35, Opus); O (merge).
- **állapot ma:** fut (PR nyitott; a #1282 beolvadása után CONFLICTING). **hivatkozás:** D37, D24 (a mérce a teljes lexikon).
- **becslés:** maradék 0,5–1 → 0,85–1,7 (alap: mint a KI1-nél).

**KI4 — Adat 1: SECE (#1282).** **Kész:** beolvadt 2026-12-19 16:33 CET (DT1220). Mérce: a SECE-HEBER-BETUCSERE nyitott tételei 226 → 171, a sece_homonim 18 → 14, a G2928 = לָאַט (a szerkesztő: „לָאַט”).

**KI5 — Két kapu: bemenet-teljesség és üres szakasz, figyelmeztető módban, 6 kivétellel.** Gépileg megfogja azt a hibát, amely az ANTROP-001 9. szakaszát üresen hagyta.
- **bemenet:** a DeepSeek két kapuja; a kivétellista (a szerkesztő: „Elfogadom”); ág `claude/f241-ket-kapu` (2 commit, a javítókör 16:30-kor, helyi, nincs push).
- **függ:** KI1 (P-csoport: `push_elott.py`, `.github/workflows/ellenorzes.yml`; rebase).
- **kész-mérce:** 15 teszt zöld; a mutációs mérés 4/4; az ANTROP-001 visszhang-hiányát jelzi. A `.gitignore`-ban az `.agent-teams/`. Az ellenőr az E1–E8 javítása után újraellenőrzött, RENDBEN; a CI zöld.
- **lapgen:** nem. **ki dönt:** G (kapuk-gazda); O (merge).
- **állapot ma:** fut. **hivatkozás:** D35 (a két hiányzó kapu), D37.
- **becslés:** maradék 0,5–1 → 0,85–1,7.

**KI6 — Károli 2: a K54-számlálójavítás és a K54-mérések bevitele.** A héber szórend és a Károli-ok számlálója pontosan mér, és ez a K54 bukó módjának (KI13) előfeltétele.
- **bemenet:** `D:\Claude\kulso_mentes_2026-12-19\` (repón kívül); a fő munkafán követetlen `naplok/K54_meres/*__2026-12-18.tsv` (7 fájl).
- **függ:** KI3 (ugyanaz a `folt_szamlalo.py`; az átadó szerint „szigorúan sorban”).
- **kész-mérce:** a héber szórend számlálója 49 → 8, pontossága 1,00; a Károlié 18 → 133, teljessége 1,00 (összesítő 16. sor). Az ellenőr RENDBEN, a CI zöld.
- **lapgen:** nem (lapra nem hat). **ki dönt:** G (Károli-gazda); O (merge). A szerkesztő: „Javítás PR-ban”.
- **állapot ma:** nyitott (ág nincs). **hivatkozás:** D37, átadó 2. pont.
- **becslés:** 1,1–2 → 1,9–3,4. Alap: a SECE-PR 1,1 óra; a Károli-PR 0,7 óra alatt jutott el a PR-ig, plusz egy ellenőri kör.

**KI7 — Adat 2: a BDB elírt igehelyei (#1283).** A szótári magyar szöveg hibás igehely-hivatkozásai javulnak (a próbaeset: Zsolt 13:8 → 13:3).
- **bemenet:** a DeepSeek és az API kétkezes kimenete; ág `claude/f241-bdb-hivatkozas-javitas`.
- **függ:** — (T-csoport).
- **kész-mérce:** 307 sor a B78-ban (`adat/szotar_hu_javitas.tsv`) és a `javitosor_ok.tsv`-ben; az új számláló (BDB-HIVATKOZAS-STRONG-NINCS, figyelmeztető) 7 393 → 7 199. Az E49 zöld, az ellenőr RENDBEN, a CI zöld.
- **a mérce mozgott:** 466 (összesítő) → 341 → 307 (ág). Az új ok a két kiadandó lapon 70 (HAMART) + 124 (ISTENTISZT) maradékot mutat (3.20).
- **lapgen:** nem (lapra hat: a BDB szótári szöveg a lapon). **ki dönt:** G (Bevitel-adat végrehajtó, local_2e8f4f78); O (merge).
- **állapot ma:** fut (PR nyitott 15:33Z óta). **becslés:** maradék 0,3–0,7 → 0,5–1,2.

**KI8 — Károli 3: héber szórend (HEBER-SORREND-MAGYAR-ATRENDEZ).** A BDB-kártya magyar szövegében a héber szópár sorrendje a forrásét követi.
- **bemenet:** a DeepSeek kódjavaslata (C1-vezérlőjel, lánc; 49 → 44), két kézi javítósor, a H1980/17 kézi döntése.
- **függ:** KI6 (a 41 álriasztás a számlálójavítással tűnik el).
- **kész-mérce:** `hibaok_szamlalo.py --ok heber_sorrend_magyar_atrendez`: a számlálójavítás után 8 → 0, vagy név szerint nyitott (D22). A 15 beágyazott sor külön marad. A lapi hatás a két lapon mérve (`bdb_rovidites._sorrend_csere` minden BDB-kártyán fut). Az ellenőr RENDBEN.
- **lapgen:** nem (hogy lapra hat-e, mérni kell). **ki dönt:** G; a H1980/17 az átadó szerint S (a jellege nem tisztázott, 3.18).
- **állapot ma:** nyitott. **hivatkozás:** kiadás utáni lista a), D31, D38.
- **becslés:** 1,1–2 → 1,9–3,4 (a KI6-hoz hasonlóan).

**KI9 — ISTENTISZT-001 B40: a két vitatott pont szakirodalmi sora.** A lap „Vitatott pontok” része forrást kap: a Róm 10:13 egy lektorált forrást, a 2Móz 34:5 egy hiány-sort.
- **bemenet:** `naplok/F241_ISTENTISZT_B40_kereses_2026-12-19.md`; ág `claude/f241-istentiszt-b40` (`ccdaae4e5`, helyi).
- **függ:** — (de a KI14 előtt be kell olvadnia: a B40 a GK-27 lenyomatának bemenete, C5-lista 7. szakasz).
- **kész-mérce:** az `adat/vitatott_forrasok.tsv`-ben +2 sor; a második kéz `jo`; az ellenőr RENDBEN; a KI5 bemenet-teljesség kapuja az ISTENTISZT-001-en 0 hiányt ad.
- **lapgen:** nem (lapra hat). **ki dönt:** a szerkesztő már döntött: „Igen, most” (a kérdés: „Pótoljuk most a két forrássort, hogy a friss lapra már rákerüljenek?”). G (Szakirodalom-gazda, local_6d976c47); O (merge).
- **állapot ma:** fut (a második kéz fut). **becslés:** maradék 0,3–0,5 → 0,5–0,85.

### 2. fázis — a friss lap előtt, párhuzamosan (D39 2.)

**KI10 — A #1267 befejezése (vonzat-jegyzet a glossza helyén, H7121).**
- **bemenet:** az ág (`f851549f0`), `naplok/F241_vonzat_ALLAPOT_2026-12-14.md`.
- **függ:** a lapot érintő bevitel: KI3, KI7, KI8 (a KI4 kész). A D38 (2) és a D39 2. szerint az újramérés a friss main-en megy.
- **kész-mérce:** a main beolvasztva (53 committal mögötte). Újramérve: 10 egység × 3 nézet javul, 0 romlás. A teljes kapu zöld, az ellenőr a különbségre RENDBEN, a draft kész állapotú, a CI zöld.
- **lapgen:** igen. **ki dönt:** G (D38: VPS); O (merge).
- **állapot ma:** vár (draft, CONFLICTING). **hivatkozás:** D34 „Parkoló PR-ok”, D38, D39.
- **becslés:** 1,9 → 3,2. Alap: a #1266 PR-nyitástól merge-ig 1,9 óra volt, teljes kapuval és ellenőrrel.

**KI11 — A #1269 befejezése (BDB-GLOSSZA-ELSO-ALANY, H8074).** Ugyanígy. A mérce: a nyitott tételek 122 → 31; 91 egység × 3 nézet, ebből 90 javulás, 1 semleges, 0 romlás. A HAMART H8074 „elpusztul, Támárról” → „elpusztul”. A `hibaokok.tsv` sora miatt a T-csoportba tartozik. A KI10-zel nincs közös fájlja, a két lépés két gépen párhuzamosan mehet. Becslés: 3,2.

**KI12 — Próza: az igazolt hamis állítások javítása.** A két lap kézi prózájából kikerülnek az adattal igazoltan hamis állítások.
- **bemenet:** `naplok/KULSO_CLAUDEAPI_allitas_harmadik_2026-12-16.md` (18 tételből 13 futott le: 6 igazolt, 5 hamis, 2 vitatott; nem futott le: K15, K24, K108, K97, K111); a két Codex-előmérés; `motivumok/HAMART-001.md`, `motivumok/ISTENTISZT-001.md`.
- **függ:** a D39 szerint a bevitel után; a bemenetében független (2. szakasz).
- **kész-mérce:** az 5 hamis állítás a forrásban javítva. A próza egy kézben, egy modellel készül, és a gazdája az egész prózát olvassa (`CLAUDE.md`). A `proza_allitas.py` újrafuttatva (a `naplok/ALLITAS_*.md` generált; ma a fő munkafán módosítva áll), az 5 tétel már nem `ELTÉR`. A mondatváltozások listája a KI19-be kerül. Az ellenőr RENDBEN.
- **lapgen:** nem (lapra hat; a próza a GK-27 lenyomatának B47 bemenete). **ki dönt:** G (próza-gazda, **nincs kijelölve**); a hamis mondat helyére jövő új mondatot O hagyja jóvá (D19), S a C5-ön látja.
- **állapot ma:** nyitott. **hivatkozás:** D35 (állítás-újraellenőrzés), D39 2. és „Nincs új külső kör”.
- **becslés:** nem becsülhető megbízhatóan. A legközelebbi eset (az ANTROP-001 próza-javítása, #1265) PR-ideje 15 perc, a munka kezdete nincs naplózva. Tájékoztatásul 1–2 óra laponként → 1,7–3,4.

**KI13 — A K54 bukó módja.** A számláló-pontossági kapu ezentúl buktat: pontatlan számlálóval egy ok sem lehet „kész”.
- **bemenet:** `adat/szamlalo_meresek.tsv`, `adat/hibaokok.tsv`, `adat/kapu_modok.tsv`.
- **függ:** KI6 (D39), és minden számlálót változtató PR előtte: KI7, KI8, KI11.
- **kész-mérce:** az E51 (`eszkozok/szamlalo_pontossag.py`) bukó módban 0 HIBA-t ad; a `kapu_modok.tsv` `szamlalo_pontossag` sora `bukik`. A küszöb alatti okokon „elfogadott pontosság” sor áll (D31) vagy javított számláló.
- **előfeltétel, amelynek nincs gazdája (3.5):** ma bukó módban HIBA lenne
  - 3 nyitott ok 0-s számlálóval: BDB-KONYVFELOLDAS, THAYER-FORRAS-OCR, SECE-HEBER-BETUCSERE (`szamlalo_pontossag.py` 406. sor);
  - a küszöb alatti mérések: SECE-HEBER 0,36 (n=20), LAPON-BELUL 0,00/0,00, VERSSZAM teljesség 0,00.
- **lapgen:** nem (lapra nem hat). **ki dönt:** O (D39: technikai); az „elfogadott pontosság” sor D31 szerint egy záró kör után.
- **állapot ma:** vár. **becslés:** a tiszta átállás 0,5 → 0,85; a bukó számlálók javítása nem becsülhető, mert a számuk a KI6 után derül ki.

### 3. fázis — egy friss lap, egy kettős átolvasás (D39 3.)

**KI14 — Egyszeri friss lap a HAMART-001-re és az ISTENTISZT-001-re.**
- **bemenet:** a main a KI1–KI13 után; a feje rögzítve.
- **függ:** KI1, KI2b, KI3, KI5–KI13 (a KI2 és a KI4 kész).
- **kész-mérce:** a két lap a rögzített main-hash-en generálva, kilépési kód 0, gépsoron. A D20/D23 számlálók a lapokon (`d23_szamlalok.py --elonezet`, `hibaok_szamlalo.py` lapmérés) 0-t adnak, vagy név szerint nyitottak. A KI5 két kapuja a két lapon 0 találatot ad. A lap helye a naplóban áll.
- **lapgen:** igen (egy futás). **ki dönt:** G (Kiadás-gazda, VPS); a jelet O adja (D38).
- **állapot ma:** vár. **becslés:** 0,3–0,5 → 0,5–0,85. Alap: az ANTROP gyors próbájában (#1270) a generálás 33,6 mp volt, plusz a számlálók.

**KI15 — Egyszeri kettős átolvasás (Opus + Codex) és hibacsaládok forrással.**
- **bemenet:** a KI14 két lapja; a KI2b (L1–L27, közös kérdés).
- **függ:** KI14.
- **kész-mérce:** laponként két olvasói napló. Minden lelet besorolva: család (forrással igazolva, ok és réteg: generátor / adat / próza), nem hiba, vagy B19-zaj (nem tárgy, D39). A `F241_KIADAS_HIBACSALADOK_2026-12-19.md` B. része a main-en, csak napló-PR-ban.
- **lapgen:** nem. **ki dönt:** G; a családlistát O fogadja el; a tartalmi lelet (próza, határ) S-hez jelölve.
- **állapot ma:** vár. **hivatkozás:** D34, D35, D39 3.
- **becslés:** az Opus-átolvasás laponként kb. 1,5 óra. Mért: az ANTROP-001-en a friss lap 18:22-kor, a 90 helyes napló 19:53-kor (2026-12-14); a Codex ezzel párhuzamosan, 20:08-ig futott. Két lap és a családlista: legalább 3 óra → legalább 5,1. A forrással igazolás az ANTROP-on reggelig húzódott, ezért ez alsó határ.

**KI16 — Javítás okonként (D20), a családlistából.**
- **bemenet:** a KI15 családlistája. **függ:** KI15.
- **kész-mérce:** családonként az ok javítva (generátor vagy adat). Az ismétlődő család számlálót kap (`hibaokok.tsv`), amely 0-t ad, vagy „elfogadott pontosság” / név szerint nyitott tétel (D22; D31: egy záró kör + egy újramérés). 0 romlás, az ellenőr RENDBEN. Új lapmondat csak D7-mintával kerül S elé; a próza-lelet a próza gazdájához megy. A C5-H3 (a) („minden megromlott test”) adatjavítása is itt megy, a C5-lista ajánlása szerint.
- **lapgen:** igen (PR-onként teljes kapu). **ki dönt:** O okonként indít; S: új lapmondat (D7), határ.
- **állapot ma:** vár. **becslés:** nem becsülhető. A D39 szerint a méretét a bevitel utáni családlista adja, és az ANTROP-001 nem mérce: „Jobbat várok.”

**KI17 — Újragenerálás és csak a hibahelyek újranézése.**
- **függ:** KI16 (minden PR bent).
- **kész-mérce:** a KI15 minden lelete javítva, elvetve egy sor indokkal, vagy név szerint nyitott (S-re vár). Hibahely-tábla: hely, előtte, utána, rendben-e (`/kiadas` 3/b). Új keresés nincs (D39).
- **lapgen:** igen. **ki dönt:** O. **állapot ma:** vár. **becslés:** nem becsülhető (a lelet számától függ).

### 4. fázis — a kiadás (D39 4.)

**KI18 — K57 (a)(b): a B19 gépi újraalapozása és a kiadási módú száraz futás.**
- **bemenet:** a main a KI17 után; az eszközök készek (`eszkozok/lapgen/ujraalapoz.py`, `regresszio.py`).
- **függ:** KI17.
- **kész-mérce:** `ujraalapoz.py --id HAMART-001` üres engedélytáblával. A `regresszio.py --id HAMART-001 --teljes` szakaszos eltéréslistát ad (a B19 csak a HAMART-001-et méri, D25). A prózasorok ítélete O-é, független olvasó alágenssel (D25 (3)). A kiadási módú száraz futás mindkét lapon egyetlen BUKÁS-t ad: a GK-27 hiányzó átnézés-sorát.
- **lapgen:** igen. **ki dönt:** O (a C5-előkészítő high, D31).
- **állapot ma:** vár. **hivatkozás:** D25 (1), F241-K57, `naplok/jegyzetek_2026-12-14/local_795138f1-4f20-4234-8977-5fdb74366796/K54_K57_TERV.md` (2).
- **becslés:** 1 → 1,7. Ez a terv becslése (futtatás kb. 0,5 óra + a prózaítélet), nem mérés.

**KI19 — A C5-lista frissítése.**
- **bemenet:** `archivum/F241_C5_LISTA_2026-12-14.md`; a KI18 eltéréslistája; a KI3–KI17 lapváltozásai.
- **függ:** KI18.
- **kész-mérce:** minden ⏳ sor lezárva. Minden olvasó által látható változás forrással: a bevitel, a #1267/#1269, a próza, a B40, a KI16 okai. A TEREMT-001 (D32) és az ANTROP-001 (D38) kikerül. A C5-T1 (D32) és a C5-H2 (D31 (C), `c9abf4325`) döntöttként szerepel. A nyitott kérdések ajánlással: C5-H1, C5-H3 (b), C5-I1, C5-I2, C5-K1 és az újak. A számok a KI18-ból jönnek.
- **lapgen:** nem. **ki dönt:** G (C5-előkészítő); a formai/tartalmi besorolás O-é (D25 (3)).
- **állapot ma:** vár (a lista 2026-12-14-i). **becslés:** nem becsülhető megbízhatóan; az első változat munkaideje nincs naplózva.

**KI20 — Az összevont C5: a szerkesztő nézése.**
- **bemenet:** a KI18 commitja (a lapok) és a KI19 listája. **függ:** KI19.
- **kész-mérce:** a szerkesztő szó szerinti jóváhagyó szavai laponként (a C5-K1 alakja szerint) és a válaszai a C5-kérdésekre. Ha egy válasz a GK-27 valamelyik kézi bemenetét változtatja (B02, B04, B40, B47 …), a lépés visszamegy a KI16/KI18-ra (ELAVULT).
- **ki dönt:** S. **állapot ma:** vár. **becslés:** a szerkesztő ideje, session-órában nem mérhető.

**KI21 — Kiadás.**
- **bemenet:** a KI20 szavai. **függ:** KI20.
- **kész-mérce:**
  - laponként egy sor az `adat/lap_atnezesek.tsv`-ben (SEMA 2.48, `ki=felhasználó`, szó szerinti idézet);
  - a kiadási módú generálás 0 BUKÁS-sal megy át (a GK-27 is);
  - a `/kiadas` 5/b visszaesés-kapuja (DT952) rendben, vagy indokolt elfogadási sorral;
  - az `adat/kiadasok.tsv`-ben a HAMART-001 3. és az ISTENTISZT-001 2. kiadása; a változásjegyzék a C5-listából, a `proza_modell` a tényleges név;
  - az `adat/lap_befagyasztas.tsv` két sora feloldva;
  - teljes kapu és CI zöld;
  - merge a szerkesztő nézése után (DT1127, C5).
- **lapgen:** igen. **ki dönt:** S (a kiadás); O (végrehajtás, merge).
- **állapot ma:** vár. **becslés:** nem becsülhető. Az utolsó kiadás (2026-11-12) futásideje nincs naplózva, és nincs mérve, hány elfogadási sort kér a visszaesés-kapu az ISTENTISZT régi szerkezetén.

### Kiadás után — már döntött tételek

| ID | tétel | függ | ki dönt | forrás |
|---|---|---|---|---|
| KU1 | K57 (c): a B19 referenciája az új kiadott HAMART-lapra. Mérce: `regresszio.py --id HAMART-001 --teljes --mod kiadas` → 0 engedély nélküli sor | KI21 | O | kiadás utáni lista z); F241-K57 |
| KU2 | A 106 új biztos BDB-jelölt második keze | KI21 | S, ha fizetős API (a mód nyitott, 3.12) | D39 5.; átadó 3. pont 5. |
| KU3 | ALVIL-001: a lánc („D: Zsolt 6–141”) a kritériumba (a gazdáé); a visszhang-kinyerés a 15 versre; a B38/B39 hiány (a kivétellista 2 valódi hiánya) | KI21 | G; a mód nyitott (3.12) | D37, D39 5., összesítő 52. sor |
| KU4 | TEREMT-001: szakaszonkénti összevetés a 12-02-i műtermékkel | KI21 | O | D35, D39 5. |
| KU5 | ANTROP-001: az írási folyamat áttervezése, utána nulláról (hét lépés … C5) | az áttervezés | S (mód és idő) | D35, D38 |
| KU6 | A kiadás utáni lista (a–an, 40 tétel) rendezése: az előrehozott tételek jelölése (a → KI8; d → KI4; e → KI13; an → KI5; q részben → KI7; n részben → KI3; z → KU1); a k) (a generátor felkommentezése) jóváhagyott munka | KI21 | O | D31 „A halasztás elve”, „A generátor felkommentezése” |
| KU7 | BDB-ZAROJEL-MEGJELENITES (l): WIP, a lezárási távolságról S dönt, ha folytatódik | KI21 | S (az l) 1. pontja) | D31, kiadás utáni lista l) |
| KU8 | A `hash_or` `bukik`-ra vált a 218c lezárásakor (az ANTROP után; nem ennek a kiadásnak a része) | KU5 | O | `IRANY.md` 1. pont; `adat/kapu_modok.tsv` |
| KU9 | F241-K33: a 9.7 LXX-sorváltozat (ISTENTISZT, kárá), D7-mintaként | KI21 | S (új lapmondat) | kiadás utáni lista ab) |

*A D39 5. pontjának „ISTENTISZT-001 B40-hiánya” tétele kikerül innen: a szerkesztő „Igen, most” szava a kiadás elé hozta (KI9).*

---

## 2. Párhuzamossági térkép

**Keretek.**
- Két gép (helyi, VPS), gépenként egyszerre egy lapgen-futás (D25: „Maradjon egy”; D31: „Helyi gépen is menjen lapgen”).
- Egyszerre legfeljebb öt dolgozó session (D38).
- A közös táblát író ágak sorban olvadnak be, rebase-zel (D37). A munka ettől még párhuzamos az ágakon; csak a merge sorosodik (rebase + kapu + merge, kb. 0,3–0,5 óra PR-onként).

**Írási ütközési csoportok** (a fájllista a `git diff --name-only` szerint, az ágak mai fején):
- **T** (`adat/hibaokok.tsv`, `adat/javitosor_ok.tsv`, `eszkozok/folt_szamlalo.py`): KI3, KI6, KI7, KI8, KI11, KI13 (a KI4 már bent).
- **P** (`eszkozok/push_elott.py`, `.github/workflows/ellenorzes.yml`, `adat/SEMA.md`): KI1, KI5, és az opcionális KI0s.
- **Független**: KI0 (`naplok/F241_IRANYITAS.md`), KI2b (napló), KI9 (`adat/vitatott_forrasok.tsv`), KI12 (`motivumok/*.md` + generált `naplok/ALLITAS_*`), KI10 (`szotari_glossza.py`, `olvaso_szerver/blokkok.py`).
- A KI10 és a KI11 közt nincs közös fájl.

**Most (1. fázis) egyszerre mehet:** KI0, KI1, KI2b, KI3, KI5 (munka), KI7, KI9. A KI6 munkája a KI3 ágára épülhet, a merge-e a KI3 után jön. A merge sorrendje: P-csoportban a KI1, aztán a KI5; T-csoportban ahogy elkészülnek. A D38 rögzített sorrendje (doku → Károli 1 → adat 1 → …) írási ütközést véd, nem bemeneti függést. Ma már nem is így ment: a #1282 a #1280 előtt olvadt be (3.3).

**A 2. fázisban egyszerre:** KI10 ∥ KI11 (két gépen), KI12, KI13 (a KI11 után a T-csoportban).

**A 3–4. fázis sorban megy** (KI14 → KI21); egyetlen párhuzamos rész a KI15 két olvasója.

**Kritikus út (a D39 sorrendje szerint):** KI3 → KI6 → KI8 → KI11 → KI13 → KI14 → KI15 → KI16 → KI17 → KI18 → KI19 → KI20 → KI21. A becsülhető része kb. 16–20 session-óra (×1,7-tel): 0,85–1,7 + 1,9–3,4 + 1,9–3,4 + 3,2 + 0,85 + 0,5–0,85 + ≥5,1 + 1,7. Ehhez jön a KI16, a KI17, a KI19, a KI21, a KI13 javításai és a szerkesztő ideje.

**Rövidítési lehetőség (kérdés a szerkesztőnek, mert a sorrend a D39-é):**
1. A KI12 bemenete független a beviteltől, és nem ütköző fájlt ír. Ha most indul, nem kerül a kritikus útra. Ma nincs gazdája.
2. A KI6 (számláló) és a KI13 (kapumód) nem változtatja a lapot. A KI8 csak akkor, ha a két lapon mért hatása nem 0. Ha ezek a friss lap után olvadnak be, nem kell újragenerálni, így a szerkesztő 2026-12-19-i szava („Nehogy beolvasztás előtt újra generáljuk a lapokat”) teljesül. A kritikus út KI3 → KI11 → KI14 → … lenne, kb. 4,5–7,5 session-órával rövidebb.

---

## 3. Ellentmondások és lyukak

Mindegyik nyitott, amíg a jelölt döntéshozó nem dönt; feltételezéssel nincs kitöltve.

1. **A D39 nincs a main-en.** Csak a `claude/f241-d39-sorrend` helyi ágon áll (`e8d083423`, nincs push). A gazdák a `git show origin/main:naplok/F241_IRANYITAS.md` szabály szerint (a fájl 7–13. sora) nem látják. → KI0; **O**.
2. **A D39 B40-pontja elavult.** A D39 utolsó pontja: „Az ISTENTISZT-001 B40-hiánya a kiadás után” (technikai, O). Utána a szerkesztő: „Igen, most” (`naplok/F241_ISTENTISZT_B40_kereses_2026-12-19.md` 3. sor, a `claude/f241-istentiszt-b40` ágon). A B40 a GK-27 lenyomatának bemenete (C5-lista 7. szakasz), ezért a friss lap előtt kell bent lennie. → a D39 szövegét a merge előtt javítani; **O**.
3. **A D38 merge-sorrendje nem teljesült, és nem is függés.** A D38 szerint előbb a kapu-gyorsítás, utána doku → Károli 1 → adat 1 → kapuk 1 → … A valóságban a #1281 15:20Z-kor, a #1282 15:33Z-kor olvadt be, a kapu-gyorsítás (helyi) és a #1280 előtt. A sorrend az írási ütközést (közös táblák) védi. A tervben ütközési csoport (T, P) áll helyette, a D27 „merge, amint egy PR kész” elve szerint. → **O** (technikai).
4. **A kapu-gyorsítás hatóköre szűkült.** A D38 (1) része az F291 (a teljes kapu tartalomalapú szűkítése). Az ág `40e4d0cbe` commitja ezt kivette („a teljes kapu szűkítése (F291) kivéve; E18-rések a részleges leképezésben”). A mért nyereség (kb. 20%, összesítő 17. sor) ezzel változhat. → **O** jóváhagyja vagy visszakéri, a PR leírásában indokkal.
5. **A K54 bukó módja: két szabály és egy gazdátlan előfeltétel.**
   - A D39 szerint „ha valamelyik nem [megy át], a számláló javul, a kapu nem enged”; ennek nincs körkorlátja.
   - A D31 „Nem végtelen történet” szerint okonként egy záró kör és egy újramérés jár, a küszöb alatti ok „elfogadott pontosság” sorral zárul. A D31 a szerkesztő szava, a D39 K54-pontja O technikai döntése; a tervben a D31 korlátja érvényes.
   - Előfeltétel, gazda nélkül: 3 `nyitott` ok 0-s számlálóval (BDB-KONYVFELOLDAS 640 → 0, THAYER-FORRAS-OCR 311 → 0, SECE-HEBER-BETUCSERE 338 → 0; `adat/hibaokok.tsv`) bukó módban HIBA (`eszkozok/szamlalo_pontossag.py` 406. sor). A D22 szerint ezek `kesz` + név szerinti nyitott tétel volnának.
   → **O**.
6. **A „K57” két jelentésben áll.**
   - (a) Az F241-K57 kérdés: a B19 újraalapozása (`F241_IRANYITAS.md` 403. sor).
   - (b) A „K57-futás”: kiadás előtti kapufutás a végső main-en (D28, D33, D34; `naplok/F241_K57_ANTROP-001_2026-12-14.md`), (a)(b)(c) bontással a `K54_K57_TERV.md`-ben.
   - A D39 4. pontja („a B19 gépi újraalapozása (D25), K57”) két lépésnek írja.
   - A tervben: KI18 = K57 (a)(b) + a kiadási száraz futás, KU1 = K57 (c). → **O** (névhasználat).
7. **„Egyszer generáljuk” vs. a további generálások.** A D39 célja: „egyszer generáljuk és egyszer olvassuk át”. Mégis kell legalább még három generálás: a javítás utáni hibahely-újranézés (D39 3.), a K57 (b) és a kiadási módú generálás (C5-lista 7. szakasz 2., 4.). A tervben ez úgy áll: egy átolvasásra szánt generálás, a többi ellenőrző vagy kiadó. → **S** erősítse meg (a D39 az övé).
8. **A generátor kész-mércéje ebben a kiadásban nincs számmal rögzítve.**
   - A D31/D32 szerint a mérce „a hat küszöbös lap” látható hibamentessége. A kiadás azonban két lapot olvas: az ALVIL-001 és a TEREMT-002 nem generálható (kiadás utáni lista ak)), az ANTROP áll (D38), a TEREMT-001 összevetése a kiadás utánra került (D39 5.).
   - Az `IRANY.md` 1. pontja szerint „A javító kiadás és a kiadott lapok újragenerálása vár, amíg az okszámlálók le nem mennek”. A main-en ma 9 ok `nyitott` (pontcim 90, HEBER 49, KAROLI 18 / a teljesen 1 004, LAPON-BELUL 1, VERSSZAM 1, sece_homonim 1 …); a KI7 egy újat hoz.
   - Javasolt, de nem eldöntött alak: „minden ok `kesz`, vagy `nyitott` név szerinti listával / elfogadott pontossággal (D22, D31); a két lap családlistáján 0 javítatlan lelet”. → **S**.
9. **A próza-javításnak (KI12) nincs gazdája, és nyitott a hatóköre.**
   - Az átadó szerint „a prózagazdának (a dosszié nélkül)”, de ilyen session nincs (`list_sessions`).
   - A harmadik ítélet 18 tételből 13-at futtatott; az 5 le nem futott (K15, K24, K108, K97, K111) és a 2 vitatott tétel sorsáról a D39 hallgat („az igazolt hamis állításokra szorítkozik”).
   - A D35 a házon belüli állítás-ellenőr (F2) újrafutását írta elő a mai adaton; ezt a Codex-előmérés és az Opus-ítélet váltotta ki, kimondva nem.
   → **O** (a gazda kijelölése, a 7 tétel: a saját állítás-ellenőr alágens nem külső kör).
10. **A `/kiadas` 3. lépése és a D39.** A `/kiadas` 3. lépése (modelles lektor a jelölt helyeken; Opus high, D33) és a D39 „új keresés a kiadási út egyszeri kettős átolvasásán kívül nem nyílik” mondata nem fér össze. A KI12 változtat a prózán, amely a D35 szerint már két lektori körön átment. → **S**: lefut-e a lektor ebben a kiadásban.
11. **A D30 (4) „Codex-minta” és a D39.** A D30 (4) Codex-mintát kért a HAMART-001 K57-eltéréslistájából a C5 előtt (a kiadás utáni lista (C) táblájában C21 „Codex-minta”); ez a D39 „nincs új külső kör” szabályával ütközik. → **O**: elvetve, a D39-re hivatkozva (vagy **S**, ha kétséges).
12. **A KU2 és a KU3 végrehajtási módja nyitott.** Az átadó szerint mindkettő külső modellel menne (Anthropic API, DeepSeek/Codex). A D39 („egyszeri alkalom volt”) után a mód nyitott; fizetős API esetén a pénz a szerkesztőé. → **S**.
13. **A fő munkafa nem tiszta, és a K54-mérések gazdátlanok.**
   - A D37 szerint a fő munkafa „visszaállítva”; az összesítő 37. sora szerint a visszaállítás „a szerkesztő szavára vár”.
   - A mai `git status` mutatja: 2 módosított generált napló (`naplok/ALLITAS_HAMART-001.md`, `…ISTENTISZT-001.md`); 7 követetlen K54-mérés (`naplok/K54_meres/*__2026-12-18.tsv`; az összesítő szerint „a mérés bevihető”, gazdája nincs); 5 `KULSO_DEEPSEEK_SECE_*` (a doku-PR átnevezte); `pardes.db.bak-20261213`.
   - Az összesítő „Nyitott” listája (59–64. sor) elavult: a 2–4. pontot ugyanott a „Meghozva” rész eldönti, az 1-et a D37, az 5-öt a D39.
   → **O** (a K54-mérések a KI6-ba, az ALLITAS-naplók a KI12-be).
14. **A C5-lista elavult részei.**
   - A fejléc és a 4. szakasz a TEREMT-001-gyel számol; a D32 szerint nem része a kiadásnak.
   - A D32 „Teendő” (az ANTROP a C5-listába) a D38 után tárgytalan.
   - A C5-H2 (K37) eldöntve és bent van (D31 (C), `c9abf4325`), a lista 6. szakasza mégis kérdésként tárgyalja.
   → KI19; **O**.
15. **A D35 szakaszonkénti összevetésének nincs lépése.** A D35 („ISTENTISZT mint mérce”) szakaszonkénti gépi összevetést írt elő a HAMART lapján (hiányzó / üres / vékony szakasz); a D39 sorrendjében ennek nincs lépése. A KI5 két kapuja fedi a hiányzó és az üres szakaszt, a „vékonyat” nem. → **O**: elvetve egy sor indokkal, vagy a KI14 mércéjébe.
16. **A tervlépés-tábla 2026-12-06 óta nem követi a döntéseket.**
   - A P5 (TEREMT-001 kiadása, hash-mérce frissítése) a D32/D39 után másként áll.
   - A Z20–Z23 (mondatfajtánkénti módszer, táblára cserélés, záró olvasás) a DT1123, a D20 és az F241-K7 („Igen, így”, a Z22 „ezzel nem indul”) óta nem az út.
   - A Z1 (B76, HAMART–TEREMT-002) a #1241-gyel kész; a Z24 (közös mag) a `naplok/F241_IRANYITAS.md`-vel kész.
   - A `sorrend=utana` jelentése („a próbalap után”, `E45_SORRENDEK`) a DT1028 és a D38 óta üres.
   - Az E45 az `elvetve`-hez DT-számot vagy a szerkesztő idézőjeles mondatát kéri; a D-szakasz nem elég.
   → KI0; **O** a forrásidézetekkel; ahol nincs idézet, **S**.
17. **A „K” előtag ütközik.** A „K” a kérdés-azonosítókkal (F241-K1–K58) és a K54/K57 lépésnevekkel ütközik, és a `feladatok.py` `JAVASLAT_TERVSOR` regexe a „241 K54”-et tervsornak venné. → KI/KU; **O**.
18. **A H1980/17 (héber szórend) döntéshozója.** Az átadó a szerkesztőre teszi („Nyitott, a szerkesztőé” 3.); hogy adatjavítás (O) vagy tartalmi kérdés (S), nincs eldöntve. → **S/O**.
19. **A KAROLI-SZOTARI-ALAK mércéje mozgott.** A `hibaokok.tsv` 247 → 18-at ad alapmódban, a #1280 3 008 → 1 004-et `--teljes` módban (a D24 „teljes lexikon” mércéje). Egy sorban két alap áll. A kiadásban ez név szerint nyitott ok marad (D24: „a csapat-ág PR-ját nem tartja vissza”). → csak jelzés; a KI19 írja le.
20. **A BDB-javítás száma mozgott, és a #1283 új okot hoz.**
   - A javítások száma 466 (összesítő 10. sor) → 341 → 307 (#1283; „159 kimarad, bontás a döntésfájlban”).
   - Az új ok (BDB-HIVATKOZAS-STRONG-NINCS) a két kiadandó lap Strongjain 70 (HAMART) + 124 (ISTENTISZT) maradékot mér. Nincs eldöntve, hogy ezek látható hibák-e, és hogy a kiadás előtt nullázni kell-e. → **O** (mérés a KI14-ben), kiadási feltételként **S** (3.8).
21. **A függés két forrásból jönne.** Párhuzamosan épül a `claude/f241-inditas-fugges-49217b` (`inditas_fugges_or.py`: az indító prompt szabad szövegű `Függés:` sora). A tervtábla `fugg` oszlopa (4. szakasz) nélküle egy második forrás volna. → **O**: a `Függés:` sor a `241 KI<n>` lépésre hivatkozzon, és a hook a táblából ellenőrizzen.
22. **A KI6 bemenete repón kívül van** (`D:\Claude\kulso_mentes_2026-12-19\`). A `terv_bemenetek.tsv` (E45B) csak repón belüli utat fogad el, így a bemenet átadáskor elveszhet (ez volt az F249 oka). → **O**: bevitelkor a repóba.

---

## 4. Séma-javaslat: `adat/terv_lepesek.tsv` (SEMA 2.79, E45)

**Mit nem bír el ma.** Hat oszlop van: `szal lepes leiras allapot hivatkozas sorrend`.
- Függésnek nincs mezője.
- Kész-mércének nincs mezője.
- A `sorrend` csak `''` vagy `utana` lehet („a próbalap után”, `E45_SORRENDEK`), ennek a jelentése elavult.
- A „következő szabad lépés” ezért nem olvasható ki gépileg; ezt az orkesztrátor rakja össze a D-szakaszokból. Ez a szerkesztő kifogása.

**A legkisebb bővítés: két új oszlop a sor végén és egy új `sorrend`-érték.**

| oszlop | tartalom |
|---|---|
| `fugg` | vesszővel elválasztott lépés-azonosítók ugyanabban a szálban (pl. `KI3,KI7`), üres, ha nincs. PR-szám nem kerül ide, mert a PR állapota `gh` nélkül nem ellenőrizhető; a PR a `hivatkozas`-ba megy. |
| `kesz_merce` | mérhető mondat: szám, zöld kapu, ellenőri RENDBEN, vagy a szerkesztő szava |
| `sorrend` (bővítve) | `''` · `utana` (régi) · `kiadas_utan` |

Az `allapot` nem kap `fut` értéket. A napi állapot nem kerül a táblába (`IRANY.md` 1. pont: „napi állapotsor ide nem kerül”); hogy egy lépés fut-e, azt a `gh`/`git` mutatja.

**Az E45 (`eszkozok/ellenorzes/szabalyok.py` 4109–4290) új ellenőrzései:**
- Fejléc: az `E45_OSZLOPOK` 8 elemű lesz. A `_e45_sorok` már üressel tölti ki a rövidebb sort, ezért a régi 34 sor átírás nélkül érvényes marad; elég a fejléc.
- `fugg`, HIBA, ha:
  - nem létező (`szal`, `lepes`)-re mutat;
  - önmagára mutat;
  - kör van benne;
  - egy `kesz` sor nem `kesz` lépésre mutat (a kész lépés előfeltétele nem lehet nyitott);
  - egy `nyitott` sor `elvetve` lépésre mutat (újra kell kötni).
- `kesz_merce`: kötelező (nem üres) minden olyan sorban, amely a `base_ref` tábláján még nem állt. A régi sorok mentesülnek, visszamenőleges kitöltés nem kell. Push-eseménynél, alap nélkül, nem fut (mint a törölt-lépés ellenőrzése).
- `sorrend`: `E45_SORRENDEK += ('kiadas_utan',)`.
- A bemenet a meglévő `adat/terv_bemenetek.tsv`-ben (E45B, SEMA 2.82) marad, új oszlop nem kell. A repón kívüli bemenet ott is HIBA (3.22).
- A lapgen és a „ki dönt” nem kap oszlopot: szövegként a `kesz_merce`-ben áll, mert kapu nem ellenőrizné.

**Gépi kiolvasás (javaslat, nem kapu):** egy sor a meglévő eszközökben (pl. a `feladatok.py` tervsor-olvasója mellett): `nyitott` lépés, amelynek minden `fugg`-ja `kesz` → szabad. Ez adja a 21. pont `Függés:` sorát is.

**A SEMA 2.79 szövege** a `lepes` leírásában még „`P1`–`P5` …, `Z1`–`Z13`” alakot ír; a KI/KU előtaggal frissül.

---

## 5. Session-óra becslés: az alapok

| lépés | mért alap | forrás | ×1,7 |
|---|---|---|---|
| bevitel-PR kész külső kimenetből (KI1, KI3, KI5, KI7 maradéka) | 1,1 óra indítástól merge-ig (SECE); 0,9 óra (doku, 229 fájlmozgatással) | `list_sessions` címe (indult 15:25) + `gh` mergedAt (#1282 15:33Z, #1281 15:20Z) | a maradék 0,5–1,7 |
| új bevitel-PR ellenőri körrel (KI6, KI8) | 0,7 óra a PR-ig (Károli, 15:25 → 16:05) + egy ellenőri kör | `list_sessions`, #1280 createdAt | 1,9–3,4 |
| generátor-PR befejezése teljes kapuval és ellenőrrel (KI10, KI11) | 1,9 óra PR-nyitástól merge-ig | #1266 (15:22Z → 17:17Z, 2026-12-14) | 3,2 |
| friss lap + számlálók (KI14) | 33,6 mp generálás (VPS, gyors próba) | `naplok/F241_K57_ANTROP-001_2026-12-14.md` | 0,5–0,85 |
| modelles átolvasás laponként (KI15) | kb. 1,5 óra (Opus), a Codex párhuzamosan | ANTROP-001: friss lap 18:22 → napló 19:53, Codex 20:08 (2026-12-14) | ≥5,1 a két lapra a családlistával |
| teljes kapu (KI1b, KI10, KI11, KI16, KI21) | 60 perc (a lapgen-tesztsor 18 perc) | `IRANY.md` 11. kivétel | a lépésekben |
| B19-újraalapozás (KI18) | **tervbecslés**, nem mérés: futtatás kb. 0,5 óra | `K54_K57_TERV.md` (2) | 1,7 |

**Nem becsülhető, és miért:**
- **KI12:** a próza-javítás munkaideje nincs naplózva, csak a PR-ideje.
- **KI13 javításai:** a bukó számlálók száma a KI6 után derül ki.
- **KI16:** a családlista mérete; a D39 szerint az ANTROP-001 nem mérce.
- **KI17:** a lelet számától függ.
- **KI19:** az első C5-lista munkaideje nincs naplózva.
- **KI20:** a szerkesztő ideje.
- **KI21:** az utolsó kiadás futásideje nincs naplózva, és nincs mérve, hány elfogadási sort kér a visszaesés-kapu az ISTENTISZT régi szerkezetén.
- **KI0s:** nincs mért E45-módosítás.
