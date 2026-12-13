# F241-D20 generátorvonal — átadó, 2026-12-12 este (Opus 5.5 gazda, kontextus-csere)

## Szerep és munkamód

- Az utód a gazda; az integrátor (`local_795138f1-4f20-4234-8977-5fdb74366796`, „Integrátor · indult 2026-12-12 20:38”) nem hajt végre, csak dönt és továbbít. Neki az utód csak eredménnyel ír: kész lépés, döntést kérő kérdés vagy akadály.
- Első lépés a modell-ellenőrzés: a kért modell `opus`.
- Minden olvasás, mérés, kódírás és ellenőrzés alágensben megy (kód: `kodolo-sonnet`; olvasás és mérés: Sonnet vagy Haiku). A főszálba csak a következtetés kerül vissza, fájl:sor bizonyítékkal, kb. 15 sorban. A független részek párhuzamosan futnak.
- Nehéz futás (lapgen, teljes tesztsor, `push_elott`) csak a VPS-en: `ssh biblialex-vps`, worktree `/home/biblialex/wt-f241-d20-okszamlalo` (detached), Python `/home/biblialex/Bible-Study/.venv/bin/python`, a VPS saját `eszkozok/gepsor.py futtat --kizarolagos` sorával. A `bekotesi_leltar` és az olvasó-tesztek a `PARDES_DB=/home/biblialex/pardes/pardes.db` értékkel futnak. A helyi gépsor másé.
- Push a saját ágra megengedett. PR a `main`-re, nem draft, a címben „[ELLENŐRZŐ]” előtaggal (E16). A törzs első sora: Mérce · Állapot · Következő · Akadály. Merge-et nem csinálsz: ha minden zöld, jelezd az integrátornak, a merge a szerkesztőé (DT1127).
- Fájlhatár: az `adat/hibaokok.tsv` (a `szotari_jel` sor kivételével), az `adat/javitosor_ok.tsv` és a BDB/Thayer javítótáblák a Thayer–BDB-ágé. A PR utáni tételek (Thayer-normalizáló, BDB-ZAROJEL, K47, SECE-tábla) a VPS-csapaté (`claude/f241-d20-team`); ezt a PR-t nem bővítjük.

## Állapot

- Munkafa `D:\Claude\Bible-Study\mm-okszamlalo`, ág `claude/f241-d20-okszamlalo`, alap `d8abf2271`. A fej az ezzel az átadóval készülő commit; a legutóbbi pusholt fej `f6731efc3`.
- Minden, ami kész, a jelentésben áll: `naplok/F241_D20_generator_2026-12-12b.md` (commitok, döntések, mérések, nyitott leletek K47–K50, ellenőrzés, commit-proveniencia).

## Hátralévő lépések, sorrendben

1. **F241-K50 (értelmező, határszöveg).** Írd meg az ANTROP-001 határ-bekezdés (`motivumok/ANTROP-001.md:15`) javasolt szövegét az integrátor (b) döntése szerint:
   - a régi szöveg: `git show fcdad130a^:motivumok/ANTROP-001.md`, 15. sor;
   - a TR-mérce, valamint az 1Móz 2:7 és az 1Kor 2:14–15 név szerinti kivétele maradjon;
   - az `adat/motivumok.tsv` ANTROP-001 `negativ_kriterium` mezőjét ismétlő részek helyén rövid utalás álljon a kritériumra, új állítás nélkül;
   - elfogadás: a `lapgen/ismetles.py` `kriterium_egyszer` 12 szavas ablakaiból 0 közös a kritériummal (alágenssel mérve, fájlba írt szkripttel).
   A régi és a javasolt szöveget egymás mellett küldd el az integrátornak; ő viszi a szerkesztő elé. Jóváhagyás előtt nem commitolsz; utána a forrás javul, és jön a lapgen-próba (lásd 3.).
2. **Az `origin/main`-előnézet összevetése.** A VPS-en a `/tmp/D20-main-20261212` (napló: `/tmp/f241d20_mainproba.log`) a `main`-ről készült (TEREMT, HAMART, ISTENTISZT). A végső fej előnézetét vesd össze vele: a kiadott lapok tartalma a `main`-hez képest ne változzon. Ez az integrátor elfogadási feltétele a `b4486418f`-visszavonásra.
3. **Végső fej a VPS-en.** fetch, checkout; teljes lapgen-tesztsor; négylapos próba (az ANTROP-001 is generálódjon); `push_elott.py --alap origin/main` (a tétel-mérce `t22` örökölt, a `main`-en is bukik: az F245 ismert listájára kerüljön-e, az integrátor kérdése).
4. **Push, PR**, a fenti címmel és törzzsel; a PR-leírás hivatkozzon a jelentés proveniencia-táblájára.
5. **`fuggetlen-ellenor`** a `d8abf2271..HEAD` diffre (a visszaállítások, a main-behúzás, a tesztek). Legfeljebb egy javítókör. Utána jelentés az integrátornak.

## Mérési tanulság (a jelentésben is)

- A `b4486418f` visszavonásának hatása cellában mérve 29/22/19 (TEREMT/HAMART/ISTENTISZT), nem a korábbi „64/34/29”.
- Az E44 detektora a „Macula_heber” szó és egy `gorog_strong` oszlopnév együttállására jelez, akkor is, ha a fájl nem olvas Maculát. Ez új ötlet, egy sor: a detektor szűkítése, nem munka.

*Proveniencia: scope=claude/f241-d20-okszamlalo d8abf2271..HEAD | forras=git log; VPS-naplók (/tmp/f241d20_*.log); cmp3.py, cmp4.py (scratchpad) | ts=2026-12-12.*
