# F241 — átadó: a számláló-szűkítés gazdája → az utód MiniMax-gazda (2026-12-20)

**Ok:** a kontextus elérte a 300 ezret (D45). A folyamatban lévő lépés (PR #1330) lezárva, ez lépéshatári átadó. Az utódot a kapitány (`local_1d45591b-…`) indítja; minden KÉRDÉS, ÁLLAPOT és KÉSZ hozzá megy.

## Ami kész: PR #1330 (`claude/f241-szamlalo-szukites`, worktree `D:\Claude\Bible-Study\f241-szamlalo-szukites`)
- A SECE-HEBER-BETUCSERE `BETUPAR`-szűkítése. A kódot a MiniMax-M4 írta: 1 futás, 12,5 perc, 0 javítókör. A nyitott tételek száma 171 → 38, a pontosság 0,94. A kieső 23 valódi a kiadás utáni lista aq) tételében áll.
- A BDB-GLOSSZA-ELSO-ALANY szűkítése megállt (holdout 0,67, n=3). A kapitány döntése: KU6, ítéletes útként.
- Jelentés: `naplok/F241_SZAMLALO_SZUKITES_jelentes.md`. Merge-et a kapitánytól kérünk, de a PR még nem RENDBEN.

## NYITOTT: a #1330 javítóköre (az utód első lépése)
Az 1. ellenőrzés eredménye ELTÉRÉS: 4 tétel; a jelentésben szó szerint áll, utána a besorolás. A 2–4. lelet javítva. **Az 1. lelet nyitott:** sorrend- és `break`-vakfolt a MiniMax-kódban (`eszkozok/folt_szamlalo.py` `sece_betucsere_jeloltek`). A BETUPAR-döntés a `sorted(gorog_lemmak[g])` első egybetűs szomszédján múlik, ezért a G3568 עָטָה ~ עתה (ט/ת, valódi) kiesik, mert az עשה áll elöl.
- Mérés (`D:\Claude\scratch-szuk\sece\szomszed.py`): 11 jelöltnek van későbbi, engedett párú szomszédja: G0654, G0851, G0868, G0996, G1272, G1808, G2270, G2983, G3568, G4531, G5329. 8-at az első szomszéd S1-re ejt, 3-at BETUPAR-ra (G0851 סָלַח: צלח előtt שלח; G0996 אָזַר: אשר előtt עזר; G3568).
- **A kapitány döntése (2026-12-20): az (i) hatókör** — csak a BETUPAR-ág néz tovább a szomszédokon (G0851, G0996, G3568: 3 új találat), a MiniMax javítja; a 8 S1-ágú jelölt a kiadás utáni lista aq) tételében, külön kérdésként. A CI draft PR-on „skipped”: a merge előtt egyszer állítsd ready-re a CI-hez (a KU11-gazda mintája). Az utódot az új kapitány indítja. A korábbi kérdés, hatókör-változatokkal: (i) szűk javítás: csak a BETUPAR-ág néz tovább a szomszédokon, és így 3 új találat jön; vagy (ii) az S1-ág is, és így legfeljebb 11 jön. Ítélete csak a G3568-nak van (VALÓDI); a többi új találat ítéletet kíván, amelyet a szabály szerint a MiniMax ad, a Sonnet visszanéz. A mérő TSV-t és a `szamlalo_meresek.tsv` SECE-sorát (n = utana + nyitott) ehhez kell igazítani; a G3568 új kulcsa (`G3568, עָטָה, עתה`) nincs az ítélettáblában, ezért hiba (utana) lesz, nem nyitott.
- Utána: a gazda megírja a mércét, vagyis a piros tesztet a `teszt_ki_sece_betucsere.py`-ba (többszomszédos szintetikus eset + a T6 élő elvárása). A javítás a MiniMaxé, javítókörként (`mcode exec --cwd D:\Claude\Bible-Study\mm-szuk-sece --continue` vagy új futás; a klón fejét előbb a PR fejéhez igazítsd). Végül újraellenőrzés a különbségre (`/elteres` K: ez az 1. javítókör).
- Kaparék, nem a repóban: `D:\Claude\scratch-szuk\` (sece: 171-es ítélet részei, segédszkriptek; glossza: felosztás, szabály). Eldobható klón: `D:\Claude\Bible-Study\mm-szuk-sece`. Előszó és kérdésfájl: a kapitány jegyzetmappájában, `szuk\`.

## Az utód két feladata (a szerkesztő: „igen, indítsd mindkettőt”; a kapitány három üzenete, 2026-12-20)
A két munka a kiadás útján kívül van (KU6), lapot nem generál. Párhuzamosan futhat, mindegyik saját fülön, saját klónban és saját kimenettel (D50). Merge-et a kapitánytól kérsz.

**Szabály** (a szerkesztő, 2026-12-20: „most a minimax gazda elvégzi a feledatokat semmi nem marad a minimaxnak”; a kapitány döntése): a gazda csak előkészít. Ez a klón, a bemenet, a futtatható mérce, és fájlban a `/goal` szövege és a budget. A MiniMax kimenetét ellenőrizteti, és a hibát javítókörként a MiniMaxnak adja vissza. Kódot, javítósort vagy ítéletet maga nem ír; kivétel csak a mérce saját hibája (pl. a K0-teszt).

**A munkamód** (a szerkesztő: „A codex ott teljesitett jobban ahol a claude előkészitette a feladatot és a codex a kliensen keresztül promtot kapott. És a prompt goal lett — ez konkrétan a tartalmi itéletekre vonatkozott”):
- A Claude-oldal előkészít: klónt a fejen, a bemeneti fájlokat a klónban, és a kész, futtatható tesztet vagy ellenőrző parancsot. Előre nem írja meg a munkát a MiniMax helyett.
- **Tartalmi ítélet** (a 40 Strongos minta, a SECE-javítósorok helyessége): a MiniMax TUI-jában, `/goal <cél>` és `/goal budget=…` alakban (a headless `mcode exec` és az `mcode acp` ezt nem támogatja; forrás: agent.minimax.io/docs/cli/features.md, workflows.md, automation.md). A gazda a `/goal` szövegét és a budgetet fájlba írja, a szerkesztő adja be. Futás közben `/steer`. A cél mérhető kész-feltétel: mi legyen igaz a végén, mely fájlba, milyen TSV-alakban; plusz a határok. Lépéslista nem kell.
- **Kód:** maradhat `mcode exec` (a KU11- és a #1330-minta: előszó + kérdésfájl, `--effort high --permission smart`; további opciók: `--prompt-mode work|coding`, `--output-schema`, `--append-system-prompt-file`). Itt a tesztek a mérce.
- **Visszanézés:** egy Sonnet-ellenőr kb. 20 tételt néz vissza. A jelentésbe külön sor kerül: a MiniMax-ítélet és a Sonnet egyezése (n, egyező, eltérő).
- **Jelentés okonként:** MiniMax-futások, falidő, javítókörök, cél-prompt igen/nem (összevethetően a KU11-gyel), az ellenőr leletei, a Claude-oldal session-órája.

**1. #1317 + a teljes B0-9** (`eszkozok/szotari_glossza.py` `_thayer_fej_glossza`; egy ágon, egymás után; a #1317 merge-ére nem kell várni)
- #1317: draft. Ág `claude/f241-ki16-thayer-cimkek`, worktree `D:\Claude\Bible-Study\f241-ki16-thayer-cimkek`; a mainhez képest 2 kódfájl tér el.
- Bemenet, a közös mappában (`local_f0d3ff1f-…`): `KI16_1317_Opus_ellenor.md` (E1–E7), `KI16_B0-9_MiniMax_probaterv.md`, `KI16_cimszo_atugras.tsv` (1457; a #1317 után újramérendő), `KI16_1317_fej_osszevet.tsv`.
- A kapitány szabályai (D7):
  - (a) az „átvitt értelemben”, „képletesen”, „metonímiával”, „különösen”, „innen” darab nem fejglossza: a következő darab jön, különben csak az alak;
  - (b) a „tulajdonképpen” darab marad, kivéve a gondolatjeles etimológiai magyarázatot (G3056: ne „gyűjtés”);
  - (c) a G3113 („a későbbi görögben”), a G2326 („…összegyűjtéséről, uo”) és a G1577 csonkja javítandó, csonk nem lehet;
  - a zaj (G0018, G0042) kiszűrve.
- Mérce:
  - a #1317 meglévő tesztjei, plusz az E1–E7-ből írt, előtte piros tesztek;
  - változás-összevetés a teljes Thayer-táblán;
  - 40 Strongos kézi minta, amelyet a MiniMax ítél (TUI `/goal`); egy Sonnet-ellenőr 20-at visszanéz.
- Ellenőr: Opus (a lap szövege változik).
- A #1324 öt kézi címkéje (G2692, G3061, G3077, G1312, G0862) akkor vehető ki, ha a szabály ugyanazt adja (a T1-teszt tartalmazza őket). A G0332-t a KI16-gazda (`local_64abcd5a-…`) nézi a KI18 lapján.

**2. A SECE valódi betűcsere-hibáinak javítása** (az 56 VALÓDI a 171-es ítéletből: `naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv`; ebből 23 a #1330 aq) tétele, a párszabályon kívül)
- A MiniMax javítósort ír az `adat/sece_javitas.tsv` meglévő alakjában (`strong forras_alak javitott_alak indoklas proveniencia`), forrással és proveniencia-sorral (`scope=… | forras=… | ts=…`). A kulcs a nyers SECE-alak, ahogy a forrásban áll (B82; a ש gyakran prezentációs U+FB2A/FB2B: a nyers alakot másold, ne NFC-t).
- Figyelem: az ellenőrök szerint több helyen a helyes alak NEM a Macula-lemma (G3182 רוה, G3568 עתה, G2597 רדה, G3708 גלה); a javított alakot tételenként kell eldönteni. Bizonytalan tétel nem kerül be, hanem a jelentésbe megy.
- Mérce: a számláló az érintett helyeken 0 (`python eszkozok/folt_szamlalo.py --ok SECE-HEBER-BETUCSERE`; a nyitott lista a javított tételekkel fogy). A javított sor kikerül az `adat/sece_betucsere_itelet.tsv`-ből (a 2026-12-19-i bevitel mintája: `hibaokok.tsv` SECE-sor proveniencia). Sonnet-mintaellenőr kb. 20 sorra, a forrással (D44 adat). A `szamlalo_meresek.tsv` SECE-sorának `nyitott` mezője és a mérő TSV n-je a javítás után igazítandó (n = utana + nyitott).
- Függés: a #1330-nak bent kell lennie (a számláló BETUPAR-ága és a mérő TSV).

## Csapdák (ebben a menetben mérve)
- Az ellenőri TSV-k a héber alakot átírhatják (NFC, felbontott ש): várt listát mindig a függvény nyers kimenetéből generálj.
- A `szamlalo_meresek.tsv` `elfogadva` mezőjének bármely változása a diff-kapu (E51 B) szerint friss mérő TSV-t kíván; döntés-feljegyzésnek a `hibaokok.tsv` proveniencia-mezője való.
- A `.github/workflows/ellenorzes.yml`-t érintő PR címe `[ELLENŐRZŐ]`-vel kezdődik (E16, hook).
- A `korpusz.py`-féle szkript, amely `os.chdir(GYOKER)`-rel fut, relatív kimeneti úttal a munkafába ír: abszolút utat adj.
