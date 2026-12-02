**Mért lelet (Linux, WSL, Python 3.12.3, 501 teszt): egyben 9 p 2 mp után OOM-kill 7,65 GB csúcsmemóriánál (egy mag, 92% CPU); fájlonként külön folyamatban 22,9 perc, fájlonkénti csúcs 3,2–6,5 GB, 30 bukás (28 FAIL + 2 ERROR; a Windows-alap 29), köztük a hiányzó `.git` miatti kb. 5 [K].**

# VPS-felmérés — a második gép döntéséhez (2026-12-01)

*Készítette: `claude-sonnet-5-5` (a kért modell). A szerkesztő szava (2026-12-01): „mérd fel a VPS-t”. Csak olvasás és mérés; semmi nincs bérelve, regisztrálva vagy telepítve. Jelölés: [M] mért, [I] a repóból igazolt, [K] következtetés. A 3. pont mérése függőben; a jelentés azt pótolja.*

## 1. A mai VPS

- **Ma nincs VPS.** A cél a KVM S (1 vCPU, 2 GB RAM, 20 GB NVMe; DT129), a megrendelése a szerkesztőé (F135 `allapot: nem_indult`, M2 ⛔) [I]. A DT974 szerint a VPS marad, elé ingyenes Cloudflare-gyorsítótár [I]. A szolgáltató neve a repóban nincs rögzítve [I]. SSH-kulcsot nem találtam (`~/.ssh` nincs a gépen), ezért nem is próbáltam belépni [M].
- A tervezett gép **olvasónak való, nem munkagépnek**: 2 GB RAM mellett az 1,18 GB-os `pardes.db` nem fér be a lap-gyorsítótárba, a lapgen-tesztsor 3–4 GB-ja pedig nem fér el rajta [I, K]. Tehát a „második gép” új, a tervezettől független bérlet volna.

## 2. Kell-e adatbázis a lapgen-tesztsornak?

- **Nem.** Az `eszkozok/lapgen/` alatt nincs `sqlite3`, `pardes.db`, `PARDES_DB`, `pardes_eszkozok` és Windows-specifikus útvonal (kód-keresés) [M]. A tesztek a repó TSV-it olvassák (`adat/lapgen_bemenetek.tsv` jegyzék) [I]. A futtató (`lapgen/tesztek/futtat.py`) csak a `gepsor`-t importálja, amelynek POSIX ága van (`~/.pardes/gepsor/`) [I].
- A `pardes.db`-t igénylő ismert bukások (`adat/ismert_helyi_bukasok.tsv`: `teszt_angol_javitott`, `teszt_pilot_aranymintaval`) nem a lapgen-sorban vannak, hanem az `eszkozok/` tesztjei között [I].
- Bemenet: a repó teljes fája. A `git archive HEAD` 1 417 MB [M]; a git-pack 430,7 MiB [M]. A `konkordancia/_nyers/` (≈ 1,85 GB) nem commitolt, és a lapgenhez nem kell [I].
- A főgép 29 öröklött lapgen-bukást és 501 tesztet jelent (≈ 14 elavult elvárás) [I]; a Windows-alapvonal tételes listája a `lapgen_ismert_bukasok.tsv`-ben még nincs bent, a Linux-futással a nevek összevetése a 3. pontban jön.

## 3. A lapgen-tesztsor Linuxon [M]

Környezet: WSL `pardes` (Ubuntu 24.04, Python 3.12.3, 8 szál, 7,7 GB RAM, 2 GB swap), a repó `git archive HEAD`-ből a WSL natív lemezén (nincs `.git`), a gép sorában hátul jegyként, `/usr/bin/time -v`, `PARDES_SOR_TARTVA=1`. A Windows-oldali Python 3.14.7. Más lapgen-futás nem ment egyszerre.

**a) Egy folyamatban, az egész sor (az első kísérlet):** **9 p 2 mp után az OOM-killer kilőtte (signal 9), csúcs 7 647 452 kB RSS**; CPU 92%, tehát **egy mag**. A kb. 501 tesztből ~266 pont készült el (≈ 53%), ebből ~17 perces teljes futás [K]. A memória tehát nem a Windowson mért 3–4 GB: Linuxon az egyben futó sor >7,6 GB-ra nő. **8 GB RAM-on, 2 GB swappal sem fér el** [M]. (Az első indítás egyszer hibás útvonal miatt el sem indult, ezt a sor jelezte; újraindítva.)

**b) Fájlonként külön folyamat (`futtat.py <fájl>`), egymás után:**

| Mérés | Érték |
|---|---|
| tesztek | 501 (33 fájl), kihagyott 5 |
| falióra összesen | **22,9 perc** (a Windows-alap kb. 18 perc egyben [I]); a fájlonkénti ≈ 40 s alapidő a bemenet betöltése, ezt a külön folyamat fájlonként újra fizeti |
| CPU | fájlonként 95–101% = **egy mag**; a több vCPU a lapgenen nem gyorsít [M] |
| csúcsmemória fájlonként | tipikusan 3,2–3,6 GB; **`szocikkek` 6,51 GB, `idezes` 5,24 GB, `kizart` 4,74 GB**, `kolofon` 4,07 GB, `dontesi_ut` 4,01 GB; a kis fájlok 0,02–1,5 GB |
| bukás | **30: 28 FAIL + 2 ERROR** (kolofon 1 hiba + 4 bukás; szotari_nave 1 + 1) |

**Összevetés a Windows-alappal (29 bukás):** a tételes Windows-lista (`lapgen_ismert_bukasok.tsv`) nincs bent, ezért a nevek szerinti összevetést nem tudtam elvégezni [M, hiány]. A számok közel vannak (30 : 29). A 30-ból legalább egy, a `kolofon` `test_valodi_git` hibája és a vele rokon, `git log`-ot hívó `kolofon`-tesztek (köztük `test_a_lap_elkeszul`, `test_gk27_…`, `test_kiadasi_adatok`) a **hiányzó `.git`** miatt bukhatnak: a hiba szövege „not a git repository” [M]; ez az én `git archive`-os másolatomból jön, nem Linux-hiba. A pontos új-bukás-szám ezért a `.git` nélküli tesztek kivétele után kb. 25, de ezt nem futtattam újra [K]. A kérdéses többi bukás (pl. `kartya`, `s9_hatastortenet`, `kapcsolatok`) szövegben mind „elavult elvárás”-típusúnak látszik, de Windowson ugyanazok-e, nem igazolt.

**Következtetés a VPS-hez [K]:** (1) az egyben futtatott sor **8 GB-on nem fut le**, 16 GB már igen (a csúcs >7,65 GB); (2) 8 GB-on a fájlonkénti futtatás lehetséges (legnagyobb csúcs 6,51 GB, a rendszer és a Claude Code ≈ 0,5–1 GB mellett szűk), **4–8 GB swapfile-lal** biztonságosabb; (3) a futásidő egy magon az órajeltől/IPC-től függ: a megrendelt Broadwell E5 v4 magja lassabb a Ryzen 3 3100-nál, a Linux-idő itt 22,9 perc a Ryzen-en, a VPS-en ennél több lesz [K, nem mért]; (4) a lapgen egyszálú, ezért két lapgen-teszt-futás egy 4 vCPU-s gépen elférne CPU-ban, de nem RAM-ban.

## 4. Mi költözhet még

| Munka | Mi kell hozzá | Terhelés | Költözhető? |
|---|---|---|---|
| **Teljes push előtti kapu** | csak `git`; a CI is ugyanazt futtatja `ubuntu-latest`-en (`push_elott.py:735-824`) [I]. `gh` opcionális. | a gép sorában 40+ perc [I] | **igen**, az olvasó-lépés nélkül; az `ellenorzes/futtat.py`-nak van `fcntl` ága [I] |
| **Olvasó tesztjei és mércéje** (N-F232a, DT903) | `pardes.db` (≈ 1,0–1,2 GB, **nem commitolt, licenc miatt nem tehető CI-be**), Flask-venv (`pyproject.toml`, Python 3.12) [I]; `teszt_futtat.py` Windowsról a WSL-be ugrik, Linuxon ez a réteg elmarad [I] | gyors kör ≈ 2 perc natív DB-n; teljes 17–22 perc [I]; a DB építése `--mod teljes`: 135 s Windowson, 96 s natív WSL-en (mért, F120/F101) [I]; a `--mod teljes` futtatása a szerkesztő jóváhagyásához kötött [I] | **igen**, a DB-t ott kell megépíteni (a 1 GB feltöltése helyett is), RAM-igénye nincs dokumentálva |
| **Batch-menetek** (Károli–Strong, BDB, Thayer, glossza) | `PARDES_API` (Anthropic-kulcs, környezeti változó) vagy `OPENROUTER_API_KEY`; USD-plafon kötelező; Windows-függés nincs [I] | hálózat-kötött, a gép terhelése elhanyagolható | **igen**; a `--commit` push-jogot kér |
| **Mérések** | `teher_meres.py`: `gh` bejelentkezés; `m4_meres.py`: `systemd-run`, root, fix `runuser basesoft` [I]; a többi TSV-olvasó | kicsi | **igen**; az `m4_meres.py` felhasználónevét át kell írni; a mérés a leendő éles VPS-korlátot (1 vCPU, 2 GB) utánozza |
| **Ütemezett akadály-jelentés** | nem szkript, hanem az integrátor-session munkarendje (DT1019) [I]; a repó cron-feladatai GitHub Actions-ben vannak, a Claude-ütemezett feladat és a Windows-feladat gép- és Claude-Desktop-függő [I] | — | **a feladat nem költözik** külön munka nélkül; a „mindig fut” csak sima szkriptre igaz (6. pont) [I] |
| **Ágankénti olvasó-előnézet** | `indit.sh` (`wsl`-ből, `git.exe`-vel szinkronizál `/mnt/`-ről), 8775–8779 port, böngésző [I] | üresjárat ≈ 0,8% CPU [I] | **részben**: Linuxon egyszerűsödik, de a megnézéshez SSH-alagút vagy nyilvános port kell |
| **Lapnézet** | tiszta Python (`generalt_nezetek.py`) [I] | a lapgen terhelése | **igen** (lásd a lapgen) |
| **PDF-kötet** | a repóban nincs PDF-előállító kód és eldöntött külső program (2–3 session, még meg nem valósult) [I] | — | **nincs mit költöztetni**; Linuxon a szedőprogramok (pl. LaTeX/WeasyPrint) egyszerűbbek [K] |

Titkok: a kulcsok környezeti változóban vagy a távoli gép saját `gh auth`-jában éljenek, a repóba és a jelentésbe soha nem kerülnek [I: `CLAUDE.md` Munkamód 9.].

## 5. Méretezés és ár

**Terhelési alapok:** a lapgen-tesztsor a repó szerint 3–4 GB RAM [I], de **Linuxon mértem: egyben >7,65 GB (OOM), fájlonként 3,2–6,5 GB csúcs** [M, 3. pont]; egyszerre egy futás (CLAUDE.md Munkamód 7.) [I]; a repó fája ≈ 1,4 GB, a `pardes.db` ≈ 1,2 GB és az építéséhez ideiglenes hely kell [M, I]. A lapgen egyszálú (92–101% CPU) [M], ezért a vCPU-szám nem gyorsítja, az órajel/IPC igen.

**(a) csak a 218c-gazda (lapgen-tesztsor) költözik:** 4 vCPU, **8 GB RAM csak fájlonkénti futtatással és 4–8 GB swapfile-lal** (a legnagyobb fájl 6,5 GB; az egyben futó sor 8 GB-on elbukik [M]; a 16 GB biztos), **SSD-n legalább ≈ 35–50 GB** [K]. Az integrátor becslése (rendszer, repó, 3–4 worktree, Claude Code, Python, tartalék) 20–30 GB; ezt a mérésem támogatja: egy worktree-fa ≈ 1,4 GB, a `.git` ≈ 0,43 GB, a `pardes.db` ≈ 1,2 GB (az építéséhez ideiglenesen még ugyanennyi), tehát 4 worktree ≈ 7–9 GB, a többi a rendszer és a szerszámok [M, K]. A munka SSD-n legyen, ne HDD-n (a 4. pont tesztjei és a DB lemez-érzékenyek: `/mnt`-ről a DB-teszt 45+ perc a natív ~2 helyett [I]). A 35 GB-os csomag szűk, de elég; 50 GB kényelmes; a korábbi „≥ 80 GB” fölös volt. Egyszerre egy lapgen-futás, mellette a session saját folyamata; a Windowshoz képest a fájlonkénti futtatás ≈ 23 perc a Ryzen-en (egyben kb. 17–18), a Broadwell-magon több [K].

**(b) a 4. pont nagy része is:** 8 vCPU, 16 GB RAM, ≥ 320 GB lemez [K]. Indok: a lapgen (egyben >7,65 GB, fájlonként ≤ 6,5 GB [M]) és a push előtti kapu (olvasó-lépéssel, adatbázison) egyszerre ne akadjanak össze a RAM-on; több worktree (egyenként ≈ 1,4 GB) kényelmes. A gép saját FIFO-sora (`gepsor.py`) a VPS-en is rendezi a nehéz futásokat [I].

**Nyilvános árak** (olvasva 2026-12-01-én, a szolgáltatók árlapjairól; havi díj, ÁFA/IPv4 nélkül, ha nincs másként jelölve; **nyers, ellenőrizendő adatok**):

| Szolgáltató / csomag | Mag, RAM, lemez | Havi ár | Megjegyzés | Forrás |
|---|---|---|---|---|
| Hetzner CX33 (megosztott) | 4 vCPU, 8 GB, 80 GB NVMe | € 8,99 nettó | az oldal „jelenleg nem elérhető” felirattal | [hetzner.com/cloud/cost-optimized](https://www.hetzner.com/cloud/cost-optimized) |
| Hetzner CX43 | 8 vCPU, 16 GB, 160 GB | € 16,49 nettó | ugyanígy | ugyanott |
| Hetzner CPX42 (megosztott, AMD) | 8 vCPU, 16 GB, 320 GB | € 59,49 (HEL) / 69,99 (NBG) nettó | a 2026. június 15-i áremelés utáni | [hetzner.com/cloud/regular-performance](https://www.hetzner.com/cloud/regular-performance) |
| Hetzner CCX23 (dedikált vCPU) | 4 vCPU, 16 GB, 160 GB | € 73,49 (HEL) nettó | felső határ, ha egyenletes CPU kell | [hetzner.com/cloud/general-purpose](https://www.hetzner.com/cloud/general-purpose) |
| netcup VPS 1000 G12.5 | 4 vCore, 8 GB, 128 GB SSD | € 14,50 (az oldal szerint 16,68 ÁFÁ-val) | 12 hónapos alapértelmezett szerződés | [netcup.com/en/server/vps](https://www.netcup.com/en/server/vps) |
| netcup VPS 2000 G12.5 | 8 vCore, 16 GB, 256 GB SSD | € 26,92 (30,96 ÁFÁ-val) | ugyanígy | ugyanott |
| Contabo Cloud VPS 4 / VPS 8 | 4 vCPU, 8 GB, 100 GB SSD / 8 vCPU, 24 GB, 300 GB SSD | € 4,40 / € 11,20 | **bizonytalan**: az oldal részben modell-kivonatként érkezett, Black Friday-akció látszik, a CPU-típus nincs megadva | [contabo.com/en/vps](https://contabo.com/en/vps/) |
| **Hostinger KVM 1** (a szerkesztő ajánlata) | 1 vCPU, 4 GB, 50 GB NVMe | 2 219 Ft/hó akciós, 24 hónap előre (53 256 Ft); megújítás 4 839 Ft/hó | az oldalon ÁFA nincs feltüntetve; **a szerkesztőtől átvett adat, nem általam olvasott** | [hostinger.com/hu/vps/claude-code-hosting](https://www.hostinger.com/hu/vps/claude-code-hosting) (2026-12-01) |
| **Hostinger KVM 2** | 2 vCPU, 8 GB, 100 GB NVMe | 3 149 Ft/hó (75 576 Ft); megújítás 6 049 Ft/hó | ugyanígy | ugyanott |
| **Hostinger KVM 4** | 4 vCPU, 16 GB, 200 GB NVMe | 4 439 Ft/hó (106 536 Ft); megújítás 11 299 Ft/hó | az (a) változat mérete | ugyanott |
| **Hostinger KVM 8** | 8 vCPU, 32 GB, 400 GB NVMe | 8 879 Ft/hó (213 096 Ft); megújítás 20 169 Ft/hó | a (b) változat mérete, a kért 16 GB-nál nagyobb | ugyanott |
| **Forpsi „VPS Hosting 4-8 Linux”** (a szerkesztő ajánlata) | 4 vCPU (megosztott CPU, dedikált RAM), 8 GB, 80 GB SSD, 50 TB/hó | 4 200 Ft + ÁFA/hó (bruttó kb. 5 334 Ft) | **átvett adat (az integrátor alügynöke olvasta, 2026-12-01), nem általam**; havi, negyedéves vagy éves számlázás | [forpsi.hu/vps-hosting](https://www.forpsi.hu/vps-hosting/) |
| **Forpsi 8-16 Linux** | 8 vCPU, 16 GB, 160 GB | 7 600 Ft + ÁFA/hó | a (b) változat mérete; ugyanígy átvett | ugyanott |
| **Forpsi 16-32 Linux** | (a további adat nincs átadva) | 15 200 Ft + ÁFA/hó | ugyanígy átvett | ugyanott |

A Forpsi-sorokról (átvett adat): root SSH-hozzáférés van; a disztribúció nincs megnevezve, saját OS-sablon nem tölthető fel; az adatközpont helye nincs feltüntetve; mentés csak külön termékként; a felmondás, a minimális idő, a beállítási díj és a fair use nincs feltüntetve. A „nincs feltüntetve” nem azt jelenti, hogy nincs: rendelés előtt írásban rákérdezendő [K].

**Piackutatás (átvett adat):** az integrátor kereső alügynökének 2026-12-01-i kivonata (forrás-URL-ekkel: `side-session-notes/local_a7084142…/VPS_PIACKUTATAS_2026-12-01.md`), nem általam olvasott. A bruttó forint 1 EUR ≈ 390 Ft és 27% ÁFA mellett számolt, nem az oldalak adata. A fenti Hetzner-, netcup VPS-, Contabo-, Forpsi- és Hostinger-sorokat a kutatás is tartalmazza, azonos adattal. Új sorok:

| Szolgáltató, csomag | vCPU | RAM / lemez | Hely | Nettó / hó | Bruttó / hó [számított] | Feltétel |
|---|---|---|---|---|---|---|
| netcup RS 1000 G12.5 | 4 dedikált | 8 GB / 128 NVMe | Bécs, Nürnberg | 21,73 € (12 hós) | ≈ 10 760 Ft | 1/12/24 hó; az 1 hós ár magasabb, összeg nincs kiírva |
| netcup RS 2000 G12.5 | 8 dedikált | 16 GB / 256 NVMe | ugyanott | 40,70 € (12 hós) | ≈ 20 160 Ft | ugyanígy |
| Hetzner CPX32 (HEL1) | 4 megosztott | 8 GB / 160 | HEL1 | 30,49 € | ≈ 15 100 Ft | óradíj, havi plafon |
| ATW.hu Intel E5-2690v4 | 4 / 8 megosztott | 8/80 · 16/160 NVMe | Budapest (Dataland) | 4 400 / 8 390 Ft | ≈ 5 590 / 10 660 Ft | 1 hó / 3 hó / 1 év |
| ATW.hu AMD EPYC Rome | 4 / 8 megosztott | 8/160 · 16/320 | Budapest | 7 570 / 14 730 Ft | ≈ 9 610 / 18 710 Ft | ugyanígy |
| ATW.hu Ryzen 7950X | 4 / 8 dedikált | 16/120 · 32/240 | Budapest | 22 500 / 45 000 Ft | ≈ 28 580 / 57 150 Ft | ugyanígy |
| Webkomfort (konfigurátor), [webkomfort.hu/vps](https://www.webkomfort.hu/vps) | 4 vCore (konfigurált), KVM; Intel Xeon E5 v4 vagy AMD EPYC Rome választható | 8 GB / a lemezméret nincs megadva; Debian és Ubuntu is van | BIX, Budapest | – | **4 vCore + 8 GB + 35 GB SSD: Intel Xeon E5 v4 4 375 Ft/hó, AMD EPYC Rome 6 642 Ft/hó** (a szerkesztő megerősített adata). Korábbi adat: 15 GB SSD + 100 GB HDD: 5 067 Ft. Az alap 1/2/15 csomag nettó 2 340, bruttó 2 972 Ft | nincs feltüntetve: dedikált-e a mag, a kötöttség, a beállítási díj |
| Syslock Performance VPS | 4 / 8 dedikált | 16/160 · 32/240 | Hetzner-helyek | ár nem derült ki | – | havi |
| OVH VPS-2 / VPS-4 | 4 / 8 | 8/75 · 24/200 | ? | 8,50 / 23,37 USD-tól | – | ÁFA és kötöttség nem derült ki |
| IONOS VPS L+ / XL+ | 4 / 8 | 8/240 · 16/480 | US/UK/DE/ES | 25 / 47 USD | – | havonta felmondható, 30 nap visszafizetés |
| DigitalOcean CPU-Optimized | 4 / 8 dedikált | 8 · 16 | FRA, AMS | 84 / 168 USD | – | túl drága |

A Webkomfort a magyar számlás, budapesti 4/8-asok közül a legolcsóbb a táblában (bruttó kb. 4 300 Ft, szemben az ATW.hu kb. 5 590 Ft-jával és a Forpsi kb. 5 334 Ft-jával). „Az egész tábla legolcsóbbja” nem igaz: a Hetzner CX33 (≈ 4 450 Ft, de most nem rendelhető) és a Contabo VPS 4 (≈ 2 180 Ft, bizonytalan adat) alacsonyabb vagy közel áll [K].

Nem elérhető vagy nem nézett: UpCloud, Vultr (403), Scaleway, Rackhost (csak bejelentkezés), DotRoll, Tárhely.Eu, Webonic, Mhosting. Az alügynök sorrendje (átvett, nem az én ajánlásom): (a) 1. netcup RS 1000, 2. Hetzner CX33, 3. ATW.hu 4/8; (b) 1. netcup RS 2000, 2. Hetzner CX43 / CPX42, 3. ATW.hu EPYC 8/16/320. **Ajánlást a linuxos mérés után adok**; a döntés a szerkesztőé. Rendelés előtt ellenőrizendő: a netcup 1 hós ára és setup díja, az ÁFA országa és a számla, a CPU-steal mérése a próbaidőben (`vmstat 1`, `top` st), a Hetzner elérhetősége, a felmondási feltételek (ATW, Syslock, Forpsi) [I, K].

A Hostinger-sorokról: AMD EPYC, 30 napos pénzvisszafizetés, teljes rendszergazdai hozzáférés, heti mentés. **Nincs adat** a mag megosztott vagy dedikált voltáról, a terhelési korlátról és az operációs rendszerről. A 24 hónapos előre fizetés ~53–213 ezer Ft kötöttség, és a megújítás a mai ár 1,7–2,5-szerese (KVM 4: 4 439 → 11 299 Ft/hó), ezért a valós havi díj a második évtől a megújítási sor [K]. Az „egy kattintásos Claude Code” nem ad pluszt: az asztali app SSH-n maga telepíti a Claude Code-ot, és a Claude-fiók a sajátunk [I]. A forintos és az eurós árak között nem váltok, mert nincs hivatalos árfolyam-forrás ebben a felmérésben.

Összevetve: (a) ≈ € 9–15 / hó, (b) ≈ € 16–27 / hó a megosztott magos csomagoknál [K]; a dedikált magos változat többszörös (CCX23: € 73,49). A megosztott magok sebessége és ingadozása **nem mért**; ezért érdemes az első hónapot havi díjjal, kötöttség nélkül vállalni (a Hetzner óradíjas, a netcup 1 hónapos opciót is ad). Az áremelés-hírek (Hetzner, 2026. június) miatt az árlapot rendeléskor újra kell nézni.

**Eldöntve (szerkesztői döntés, 2026-12-01, az integrátoron át, szó szerint): „maradjon az a változat hogy ide csatoljuk a sessiont”.** Az 1. mód marad: a Claude Code-session az asztali appból fut SSH-n át, az appban látszik, a bejelentkezést az app adja, ezért a helyi gép bekapcsolva marad. Az önálló, CLI-s mód (saját bejelentkezés a VPS-en, `tmux`) nem része a tervnek. A bérlésről a szerkesztő a linuxos mérés után dönt.

**Megrendelve (az új integrátor üzenete, 2026-12-02; az előd döntése érvényes):** Webkomfort, 4 Broadwell vCPU, 8 GB RAM, 35 GB SSD, Ubuntu LTS, 4 375 Ft/hó. Ezt nem én ellenőriztem. Az „semmit nem bérelsz” a felmérés korlátja volt, nem a szerkesztőé; a rendelés a szerkesztő döntése. A 35 GB a fenti 35–50 GB sáv alsó széle, ezért a lemezhasználatot a beállításkor követni kell [K].

## 6. Beállítási lista és becslés

*A döntéshez igazítva: SSH-kapcsolat az appban; a hookok a távoli `~/.claude`-ban; a gazda-döntések üzenetben vagy a repóban mennek, mert a helyi jegyzetmappát (`side-session-notes`) a VPS nem látja. A saját Claude-bejelentkezés a VPS-en és a `tmux` kimarad.*

| Lépés | Tartalom | Munka (session-óra, ×1,7 benne) |
|---|---|---|
| Python-környezet | 3.12 + a két venv (`olvaso_szerver/pyproject.toml`, lapgen); a CI Python 3.11-et használ [I] | 1,0 |
| Repó és adat | `git clone` (pack ≈ 431 MiB), a `konkordancia/_nyers/` nélkül; `pardes.db` helyben építve | 1,5 |
| Adatbázis | `sqlite_epit.py --mod teljes` ≈ 2–3 perc natív lemezen (mért: 96 s WSL, 135 s Windows) [I], de a futtatás a szerkesztő jóváhagyása után | 0,5 |
| `gh` és git | `gh auth login` a szerkesztő bejelentkezésével; push-jog | 0,5 |
| Titkok | `PARDES_API`, `OPENROUTER_API_KEY` a távoli gép környezetében (nem a repóban); GitHub-titkok külön | 0,5 |
| SSH az asztali appban | kulcs jelszó nélkül, `sshd`: SFTP-alrendszer, `MaxSessions` alap; a Claude Code automatikusan települ a `~/.claude/remote/` alá; a helyi hookok és skillek **nem** másolódnak (külön a távoli `~/.claude/`-ba); a bejelentkezés átvitele nincs dokumentálva, lecsatlakozás után a feladat hitelesítési hibával megállhat (az integrátor gyűjtése, forrás: code.claude.com/docs/en/desktop.md) [I] | 1,5 |
| Linux-javítások | `indit.sh` (`git.exe`, `/mnt/`), `m4_meres.py` (`runuser basesoft`), `teszt_futtat.py` WSL-ugrás, a lapgen-bukások Linux-eltérései (a 3. pont mérése után) | 3,0–5,0 |
| **Összesen** | | **≈ 8–10 session-óra** [K, ×1,7] |

**A szerkesztő ideje [K]:** ≈ 1–1,5 óra: bérlés és fizetés (csak ő), SSH-kulcs, `gh` bejelentkezés, `--mod teljes` jóváhagyás; a Claude-bejelentkezést az app adja (az eldöntött mód szerint), a helyi gépnek bekapcsolva kell maradnia. A többi session-munka.

**Kockázatok [K]:** a távoli Claude-bejelentkezés megszakadhat, ezért a „mindig fut” előny a nehéz szkriptekre igaz, a session-vezette munkára korlátosan; a megosztott magok teljesítménye nem mért; a Windows → Linux átállás a lapgen 29 öröklött bukásán túl új eltéréseket is hozhat (3. pont).
