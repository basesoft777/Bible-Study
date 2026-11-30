Mért lelet (2026-11-30, A1): a Thayer vers→jelentéspont táblában Filemon és Júdás 0 sora volt; most Filemon 130, Júdás 248 sor (64 431 → 64 679). Oka kettős: a forrásmodul a Filemont tévesen Filippi 1:N-ként linkeli (`bcv(50,1,N)`, 965 hely), a Júdást sima szövegként írja („Jude 1:24”, 242 hely).

# F0.71 — a Thayer- és BDB-kiadvány maradéka (integrátori megbízás, Batch-keretből, felügyelet nélkül)

Alap: `origin/main` (2026-11-30). Modell: claude-sonnet-5-5 (a kért: Sonnet). Lépésenként egy kis PR; ez a jelentés a lépésekkel nő.

## A1 — Filemon és Júdás hivatkozásai vers → jelentéspont

Proveniencia: `scope=Thayer vers_jelentes | forras=eszkozok/thayer_jelolt/vers_jelentes.py, konkordancia/lexikonok_nyers/Thayer.lexicon, konkordancia/TAGNT_kivonat.tsv | ts=2026-11-30`.

- **Júdás:** a forrás-`bcv`-ben a 65. könyv egyszer sem fordul elő, a szövegben a „Jude 1:N” 242-szer áll (sima szöveg). A generátor most e hivatkozást és a jelöletlen láncát (`, v`) is sorrá teszi: **248 sor**, `proveniencia`: `szoveg_hivatkozas`; mind rendelkezik Károli-verssel (`Júd 1:N`). A sorok a szócikk `bcv`-sorai **után** kapnak `sorszam`-ot, hogy a meglévő sorok kulcsa (az aranyminta kulcsa) ne tolódjon.
- **Filemon:** a modul a Filemont Filippi 1:N-ként linkeli (pl. G3685 ὀνίνημι „Phi 1:20”, G2173 „Phi 1:11” — ezek a Filemon 20. és 11. verse). A Filippi 1 és a Filemon is 1 fejezetes-hivatkozású, ezért a szám nem dönt; a generátor a **TAGNT-tal** dönt: ha a szócikk Strongja a Filemon N. versében áll és a Filippi 1:N-ben nem → `Filem` (**130 sor**, `proveniencia`: `filemon_atkulcs`); ha a Filippi 1:N-ben áll és a Filemon N-ben nem → marad Filippi (181 sor); a nem eldönthető (mindkettőben 25 sor, egyikben sem 34 sor: **59 sor**) marad Filippi, a lánc-tag a fej döntését örökli; N > 25 vagy nem 1. fejezet: Filippi (595 sor). **Nyitott kockázat:** a 59 nem eldönthető sor egy része valójában Filemon lehet (pl. G1198, G0888 a Filemon 11–13-ban, a TAGNT más Strong-számmal); nem töltöttem ki gyenge anyaggal.
- **Eszköz:** `eszkozok/thayer_jelolt/vers_jelentes.py` (új: `tagnt_strongok`, `filemon_dontes`, `JUDE_SZOVEG`; a fejléc `# forras:` sora a TAGNT hash-ével bővült). Tábla újragenerálva `--ts 2026-11-30`-cal (a `proveniencia` ts-e minden soron változik, ezért nagy a diff); `--ellenoriz` azonos.
- **Teszt:** `teszt_vers_jelentes.py` 25/25 (új: `test_f071_a1_filemon_es_judas`; a bcv-szám és a teljes sorszám az új sorfajtákra igazítva).
- **Nem érintett:** `eszkozok/olvaso_szerver/manifest_pardes_db.tsv` és `teszt_adat/pardes_meretek.tsv` a pardes.db egy régebbi pillanatképének sorszáma (64 431); a pardes.db újraépítésekor frissül, ebben a lépésben nem nyúltam hozzá.
