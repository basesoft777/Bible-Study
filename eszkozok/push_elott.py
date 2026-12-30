#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
push_elott.py -- F216: helyi kapu push előtt. Ugyanazt futtatja, amit a
`.github/workflows/ellenorzes.yml` bukó lépései (az ág saját fején; a CI a PR és a main összefésült fáján fut, ezért
lemaradt ágnál FIGYELEM jelzi a lemaradást), így a HIBA a push előtt derül ki, nem a CI-ben
(egy piros CI-kör kb. 4 perc és egy session-kör).

A szabály (egy hely): `.claude/commands/kovetkezo.md`, „PUSH ELŐTT” szakasz. A `/kiadas` 6. lépése és a `/lap-javit`
csak hivatkozik rá.

Használat (a repó gyökeréből, az ág commitjai után, push előtt):
    python eszkozok/push_elott.py                      # az alap: a `git merge-base origin/main HEAD`
    python eszkozok/push_elott.py --alap origin/main   # más alap
    python eszkozok/push_elott.py --pr-cim "[ELLENŐRZŐ] ..."   # az E16-hoz (alapból a nyitott PR címe, ha a `gh` látja)
    python eszkozok/push_elott.py --lepes E18          # csak a nevében a szöveget tartalmazó lépések (javítás utáni gyors újrafutás;
                                                       # a push előtti kapu a teljes futás)
    python eszkozok/push_elott.py --reszleges          # F223: csak az érintett lépések (l. lent); ismeretlen fájlnál a teljes kapu
    python eszkozok/push_elott.py --gyors              # munka közbeni gyors próba (cél: legfeljebb 5 perc); NEM push előtti kapu
    python eszkozok/push_elott.py --ci-egyezes         # csak annak ellenőrzése, hogy a lépéslista egyezik a workflow-val
Kilépési kód: 0 = 0 HIBA (push mehet), 1 = van HIBA, 2 = futási hiba.

Részleges mód (F223, `--reszleges`; csak helyi, a CI mindig a teljes futás): kis változásra ne fusson újra a teljes kapu.
Minden lépéshez (LEPES_AZON) a `RESZLEGES_LEKEPEZES` mondja meg, mely változott útvonalak teszik érintetté (egy hely).
Egy lépés akkor fut, ha (1) nincs róla zöld jegyzés, és az ág alapja (origin/main merge-base) óta érintő fájl változott (egyedi `--alap`
esetén zöld jegyzés nélkül minden lépés fut; a main hibája így nem ezen az ágon derül ki, a CI teljes futása az irányadó), vagy (2) az utolsó zöld futása óta
(`git diff <akkori fej> HEAD`; ez a main-behozás utáni változást is tartalmazza) olyan fájl változott, amely a lépés
mintájára illeszkedik. Az E2-E39 (futtat.py) minden változott fájlra fut: maga is diff-hatókörű. Biztonsági szabály: ha egy
változott fájl egyik mintára sem illeszkedik, vagy a fájl törlődött/átneveződött/típust váltott, vagy a jegyzés/diff nem
olvasható, a teljes kapu fut. A jegyzés a `git rev-parse --git-dir` alatti `push_elott_zold.json`; csak tiszta fán, teljes
(nem `--lepes`) futás után frissül, a bukott lépésé törlődik.

Gyors próba (`--gyors`; munka közben, a push előtti kapu helyett soha; egyetlen kivétel: a csak dokumentumot érintő PR, F276 alább): csak a változáshoz kötött ellenőrzések. A változás az utolsó zöld
gyors próba óta (a `.git` alatti `push_elott_gyors.json`; nincs, nem őse a fejnek, vagy az ág alapja (merge-base) nem őse a pontnak, mert a pont után a main-t beolvasztották: az ág teljes
diffje, `gyors_alap`). Fut: az E2–E39 a változott
fájlokra (a diff alapja a gyors pont), a hash-őr, és a `GYORS_LEKEPEZES` szerint érintett lépés (E1, E38–E39, kinyerő-ellenőrzés, E18); a
tesztfájl csak akkor, ha maga változott, vagy a forrása név szerint hivatkozik egy változott `eszkozok/` modulra (`gyors_tesztek`). A
lapgenerálás (F217) csak akkor, ha a diff a generátort vagy a lap bemenetét érinti (`lap_erintes`: a bemeneti jegyzék útvonalai), és
`motivumok/<ID>.md`-nél csak az érintett lapra (`--id`). Az olvasó-tesztek nem futnak (a teljes kapu futtatja). Ismeretlen fájl nem kér
teljes kaput. A zöld jegyzéshez (`--reszleges`) nem nyúl. A push előtt, a PR előtt egyszer: a teljes kapu.

Olvasó-tesztek (F232, DT-F232a (b)): ha az ág az olvasó kódját érinti (`teszt_futtat.py` `_OLVASO_KOD`), a kapu a `teszt_futtat.py --gyors`
móddal fel is futtatja az olvasó gyors tesztjeit (a lassú `teszt_szintek.py` és `teszt_arculat.py` nélkül; a teljes sor a menet saját
futása) és az olvasói mércét (`teszt_olvasoi_merce.py`) a helyi `pardes.db`-n; egy elbukott tesztfájl egyszer újrafut (ingadozás:
jelzés, nem bukás); másodszor is piros: a kapu 1-et ad.
A mérce eltérése figyelmeztetés (a diff a futás kimenetében). Ez a lépés CSAK helyi: a CI-ben nincs teszt-adatbázis (N-F232a).
Gép sora (`eszkozok/gepsor.py`; MUNKAMENET „Menet-ellenőrzés”, 5. pont): a teljes kapu (nem `--reszleges`, nem `--lepes`) egészében a gép
közös FIFO-sorában fut; a részleges és a `--lepes` futás csak a lapot generáló lépéseket (F217 generált nézetek, E2–E39: az E28 is generál)
futtatja a sorban. A sor mindig a helyi ellenőrzés-zár (`ellenorzes.zar`) előtt veendő, soha nem utána.
Lapgen-tesztsor (F251, D48 2. kapu): ha az ág a lapot érinti (`lap_erintes`: a generátor kódja és az általa vagy a tesztjei által
importált `eszkozok/` modul, tranzitívan, `lapgen_fuggosegek`) vagy a kapu fájljai változtak (`lapgen_teszt_kell`), a teljes és a részleges
kapu a gép sorában lefuttatja a lapgen-tesztsort (`lapgen_teszt_kapu.py --futtat`, 501 teszt, mérve kb. 18 perc); új bukás (az
`adat/lapgen_ismert_bukasok.tsv`-n nem álló vagy más okból bukó teszt) HIBA. Csak helyi, a gyors próbában nem fut.
F276 (kapuritkítás, F241 D8 4.): (0) a csak dokumentumot érintő PR-on (`csak_dokumentum_pr`) a teljes kapu helyett a gyors próba fut, a teljes kaput a CI adja
(`--teljes` kényszeríti). (1) a sablontábla (`adat/lapgen_sablonok.tsv`) puszta szövegváltozása (csak a `mondat` oszlop: `sablon_csak_szoveg`) nem
kér lapgen-tesztsort; helyette a `sablon-osztalykapu` lépés fut (osztálykapu, ismert-lista csak-fogyhat, a kapu tesztje; a CI-ben külön workflow,
amelyet a `--ci-egyezes` is egyeztet). A lapot a változás továbbra is érinti (generálás, E28). (2) A részleges módban (nem `--lepes`) a tesztsor a
zöld jegyzés (`F251` kulcs) óta változott fájlokra szűkül (`f251_kell`): dokumentum-commit után nem fut újra.
Csak dokumentumot érintő diff (F252, DT1020; `dokumentum_diff`): ha a diff minden fájlja hozzáadás/módosítás, és a `RESZLEGES_LEKEPEZES`
üres vagy csak E18-as sorára esik, a lap bemenetét nem érinti (`lap_erintes`), és az E28-at sem indítaná (`szabalyok._e28_indul`), a teljes
kapu sor nélkül fut, az F217 lapgenerálása kimarad (a változás nem érinti), az E2–E39 sor nélkül fut. Ha a kapu a fetch után már nem
csak dokumentum-diffet lát, a lapot generáló lépések maguk állnak sorba: lapgenerálás soha nem indul sor nélkül. A CI mindig teljes.
A `--reszleges` és a `--lepes` futás ugyanígy kihagyja az F217-et csak dokumentum-diffnél (a `--gyors` a saját `lap_erintes`-ével).
A döntésfájl (B51: `DONTESEK.md`, `dontesek/uj/*.md`) tartalma szerint érinti a lapot (F272): ismert alapnál a fájl alap- és fejváltozatát a
lapgen sorfelismerőjével bontja kulcsonként (érvényes, utód, dátum); csak akkor érinti, ha végleges számú döntés (`DT<szám>`) változott, vagy
olyan kulcs, amelyre valamely B51-fájl fejváltozatában `FELÜLÍRVA → <kulcs>` mutat; továbbá minden olyan kulcs, amely az alapban már létezett (módosult
vagy törölt sor): a régi generátor (`lexikon_general.py` `_DT_RX`, `dontes_allapot.py`) a lapszövegben álló `DT-F…` helyőrzőt is feloldja, ezért a meglévő
helyőrző-sor változása (pl. ⛔) és az új, de érvénytelen vagy utódos sor is érint. Csak az alapban nem létező, új, érvényes `DT-F…` sor (a tipikus új helyőrző-döntés) nem érinti a lapot. Ismeretlen alap,
olvashatatlan vagy törölt fájl: érinti (a biztonságos irány).
Bekötés-összevetés (OLVASO-GYORS, 2026-11-23): ugyanitt fut a `bekotesi_leltar.py --osszevet <alap>`: HIBA, ha az olvasóban az alapon (merge-base)
látszó blokk, tábla vagy adatkészlet az ágon nem látszik, feltételhez kötött vagy másik fülön áll (`olvaso_szerver/merce/bekotes_kivetel.tsv`: kivétel, indokkal).

A lépéslista (LEPESEK) az egyetlen forrás a helyi futáshoz; a `--ci-egyezes` (a CI-ben is fut) megbukik, ha a
`.github/workflows/ellenorzes.yml` bukó lépései eltérnek tőle: egy Python-hívás hiányzik valamelyik oldalról, vagy egy
állandó argumentumú hívás szövege (pl. `--szigoru`) más, a futási adattól függő hívásokból kötelező argumentum hiányzik,
a `--ci-egyezes` lépés ki van kommentelve, vagy a bukó lépés némítva van (`continue-on-error: true`, `|| true`, nem
szereplő `K<n>` kilépési kód). A CI-ben csak jelentés-lépések (tanulmány-audit, PR-komment)
maradhatnak a lépéslistán kívül (EGYEZES_KIVETEL).
"""

import argparse
import contextlib
import os
import re
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'eszkozok'))
import ideiglenes_hely  # noqa: E402
WORKFLOW = os.path.join(ROOT, '.github', 'workflows', 'ellenorzes.yml')
# F276: a sablontábla osztálykapujának külön workflow-ja (F275); a `--ci-egyezes` ezt is egyezteti a lépéslistával
OSZTALYKAPU_WORKFLOW = os.path.join(ROOT, '.github', 'workflows', 'sablon_osztalykapu.yml')
OSZTALYKAPU_HIVASOK = ['eszkozok/sablon_osztalykapu.py --kapu', 'eszkozok/teszt_sablon_osztalykapu.py']
OSZTALYKAPU_ARGUMENTUMOK = {'eszkozok/sablon_osztalykapu.py': ['--alap']}   # a futási adattól függő (FETCH_HEAD) hívás kötelező argumentuma
PY = sys.executable

# A CI-ben a futtat.py jelentésében a szabályonkénti minta (alap: 3) a HIBA-sorok megjelenítéséhez kevés lehet.
MINTA = '50'

# Állandó argumentumú hívások: a szövegük szó szerint szerepel a workflow-ban (a --ci-egyezes ezt ellenőrzi).
# A `None`-t tartalmazó (futási adattól függő) hívások csak szkript-szinten egyeznek.
STATIKUS_TESZTEK = [
    'eszkozok/ellenorzes/tesztek/test_szabalyok.py',
    'eszkozok/ellenorzes/tesztek/test_tanulmany.py',
    'eszkozok/teszt_ellenoriz_31.py',
    'eszkozok/teszt_ellenoriz_32.py',
    'eszkozok/teszt_ellenoriz_33.py',
    'eszkozok/teszt_ellenoriz_35.py',
    'eszkozok/teszt_gyokerok_kapuk.py',
    'eszkozok/teszt_allitas_adat.py',
    'eszkozok/teszt_hatastortenet.py',
    'eszkozok/teszt_tanulmany_regiszter.py',
    'eszkozok/teszt_proza_allitas.py',
    'eszkozok/teszt_push_elott.py',
    'eszkozok/teszt_gepsor.py',
    'eszkozok/teszt_akadaly_szemle.py',
    'eszkozok/teszt_merge_kesz.py',
    'eszkozok/ellenorzes/tesztek/test_zar.py',
    'eszkozok/ellenorzes/tesztek/test_kis_kapuk.py',
    'eszkozok/teszt_indulo_teher.py',
    'eszkozok/teszt_ismert_helyi.py',
    'eszkozok/teszt_lapgen_teszt_kapu.py',
    'eszkozok/teszt_jegyzet_leltar.py',
    'eszkozok/teszt_brief_lezaras.py',
    'eszkozok/teszt_lepes_jelzes.py',
    'eszkozok/teszt_f280_ismetlo.py',
    'eszkozok/teszt_f280_gyoker.py',
    'eszkozok/teszt_f283_indoklas.py',
    'eszkozok/teszt_generalt_nezetek.py',
    'eszkozok/olvaso_szerver/teszt_tervor.py',
    'eszkozok/teszt_lsj_forras_javit.py',
    'eszkozok/lapgen/tesztek/teszt_sablontabla.py',
    'eszkozok/teszt_kontextus_figyelo.py',
    'eszkozok/teszt_kemeny_csere_or.py',
    'eszkozok/teszt_inditas_fugges_or.py',
    'eszkozok/teszt_negy_kapu.py',
    'eszkozok/teszt_varakozas_or.py',
    'eszkozok/teszt_szamkiosztas_ujjlenyomat.py',
    'eszkozok/teszt_helyorzo_atiras.py',
    'eszkozok/teszt_pgrep_hurok_or.py',
    'eszkozok/teszt_lapgen_helyszam.py',
    'eszkozok/teszt_folt_kapu.py',
    'eszkozok/teszt_szamlalo_pontossag.py',
    'eszkozok/teszt_bemenet_teljesseg.py',
    'eszkozok/teszt_ures_szakasz.py',
    'eszkozok/teszt_hibaok_szamlalo.py',
    'eszkozok/teszt_d23_szamlalok.py',
    'eszkozok/teszt_folt_szamlalo.py',
    'eszkozok/teszt_ki_sece_betucsere.py',
    'eszkozok/szoto/teszt_hibrid_szotari_alak.py',
    'eszkozok/teszt_szotari_gerinc.py',
    'eszkozok/teszt_db_friss_or.py',
    'eszkozok/lapgen/tesztek/teszt_szerkezet.py',
    'eszkozok/teszt_terv_futtat.py',
    'eszkozok/teszt_inditas_fugges_or.py',
    'eszkozok/teszt_terv_taskok.py',
    'eszkozok/tesztek/test_keret_meres.py',
    'eszkozok/teszt_workflow_szetosztas.py',
    'eszkozok/teszt_lap_hibaszam.py',
    'eszkozok/teszt_ideiglenes_hely.py',
    'eszkozok/teszt_szoveg_csere.py',
    'eszkozok/teszt_adatvedelem_tesztek.py',
    'eszkozok/adatvedelem_tesztek.py',
]
STATIKUS_HIVASOK = [
    'eszkozok/ellenorzes/kovetelmeny_kapu.py HAMART-001 --szigoru',
    'eszkozok/ellenorzes/allitas_adat.py --minden --szigoru',
    'eszkozok/proza_allitas.py --kapu',
    'eszkozok/visszhang/tanu_kinyer.py ellenoriz',
    'eszkozok/szakirodalom_kinyer.py ellenoriz',
    'eszkozok/teszt_feladatok.py',
    'eszkozok/indulo_teher.py --kapu',
    'eszkozok/ismert_helyi_kapu.py --kapu',
    'eszkozok/lapgen_teszt_kapu.py --kapu',
    'eszkozok/folt_kapu.py --javitoreteg',
    'eszkozok/teszt_ok_hivatkozas.py --ci',
] + STATIKUS_TESZTEK
# Futási adattól függő hívások (a workflow-ban változókkal): a szkript-útvonal egyezik.
DINAMIKUS_SZKRIPTEK = [
    'eszkozok/ellenorzes/futtat.py',
    'eszkozok/ellenorzes/study_fajlok_szurese.py',
    'eszkozok/ellenoriz.py',
    'eszkozok/feladatok.py',
    'eszkozok/generalt_nezetek.py',
    'eszkozok/lapgen/hash_or_kapu.py',
    'eszkozok/ellenorzes/kis_kapuk.py',
]
# A futási adattól függő hívások kötelező argumentumai (a hívásaik egyikében szerepelniük kell).
DINAMIKUS_ARGUMENTUMOK = {
    'eszkozok/ellenorzes/futtat.py': ['--valtozott', '--diff-alap', '--diff-fej', '--pr-cim', '--esemeny',
                                      '--commit-uzenet-fajl', '--minta'],
    'eszkozok/ellenoriz.py': ['--md'],
    'eszkozok/feladatok.py': ['ellenoriz', '--pr-alap'],
    'eszkozok/generalt_nezetek.py': ['--ir', '--pr-modositott'],
    'eszkozok/lapgen/hash_or_kapu.py': ['--valtozott-lista'],
    'eszkozok/ellenorzes/kis_kapuk.py': ['--alap'],
}
# Csak a CI-ben futó, nem bukó jelentés-lépések.
EGYEZES_KIVETEL = [
    'eszkozok/ellenorzes/tanulmany_audit.py',
    'eszkozok/ellenorzes/pr_komment.py',
    # F241 (SEMA 2.102): figyelmeztető módban, a bukó módra váltás külön döntés
    'eszkozok/bemenet_teljesseg.py',
    'eszkozok/ures_szakasz.py',
]
# A workflow-ban kötelező, a CI-egyezést őrző lépés.
EGYEZES_PARANCS = 'eszkozok/push_elott.py --ci-egyezes'


# ---------------------------------------------------------------------------
# F223: részleges mód -- lépés -> érintő útvonalminták (egy hely)
# ---------------------------------------------------------------------------
# A részleges módban kihagyható lépések azonosítói. Az E2-E39 (futtat.py) és a CI-egyezés nincs köztük: mindig futnak.
L_E1 = 'E1'                       # study-szűrés + ellenoriz.py
L_GYOKEROK = 'E38-E39'            # követelménylista- és állítás-adat kapu
L_TESZT_SZABALY = 'teszt-szabaly'  # test_szabalyok.py, test_tanulmany.py
L_TESZT_KAPU = 'teszt-kapuk'      # teszt_ellenoriz_3x, gyokerok_kapuk, hatastortenet, proza_allitas, push_elott, brief_lezaras
L_TESZT_KINYER = 'teszt-kinyer'   # tanu_kinyer.py / szakirodalom_kinyer.py ellenoriz
L_E18 = 'E18'                     # feladatok.py ellenoriz + tesztjei
L_OSZTALY = 'sablon-osztalykapu'  # F276: a sablontábla osztálykapuja és tesztje (a CI-ben külön workflow: OSZTALYKAPU_WORKFLOW)
LEPES_AZON = (L_E1, L_GYOKEROK, L_TESZT_SZABALY, L_TESZT_KAPU, L_TESZT_KINYER, L_E18, L_OSZTALY)

_MIND = frozenset(LEPES_AZON)
_ADAT_KONYVTAR = (r'(?:adat|konkordancia|lexikon|motivumok|motivumlog|tematikus_lezart|genezis|ujszovetseg|melyelemzesek|'
                  r'nyilt_mag|visszhang|generalt|generalt_proba|forditas|kozlemeny|bovitmenyek|f21p|f22|f172|fp2|nyilt_karoli_strong|'
                  r'nyilt_karoli_modern)')
# (név, minta, az érintett lépések). Egy fájl érintett lépései az illeszkedő sorok uniói; az üres halmaz: csak az E2-E39
# fut (a fájl ismert, és egyetlen kihagyható lépés sem függ tőle). Egyik sorra sem illeszkedő fájl: teljes kapu.
RESZLEGES_LEKEPEZES = [
    # a CI (a workflow) minden lépést érint (magát a kapu által egyeztetett lépéslistát írja át); az `eszkozok/*.py`
    # kódot nem ez a minta, hanem a `kod_lepesei` import-bizonyítás térképezi (a diff bizonyíthatóan nem érintő lépéseit kihagyja)
    ('kód és CI (workflow)', r'^\.github/', _MIND),
    # a sablonokat a generátorok és a kapuk olvassák
    ('sablonok', r'^sablonok/', _MIND),
    # adat és generált/forrás réteg: minden lépés (F290 javítóköre). A korábbi szűkebb lista (E1, E38-E39, kinyerő,
    # kapu-tesztek) nem volt teljes: az E18 (`feladatok.py`: `adat/kovetelmenyek.tsv`, `adat/datasetek.tsv`) és az
    # osztálykapu (`adat/olvasoi_nevtabla.tsv`, `konkordancia/Konyv_normalizalo_tabla.tsv`, a `lapgen` modulokon át
    # további táblák) is olvas innen.
    ('adat- és forrásrétegek', r'^' + _ADAT_KONYVTAR + r'/', _MIND),
    # döntés- és nyitott-tétel-nyilvántartás: az ellenoriz.py hivatkozás-szabályai olvassák
    # (az E18 is: a `feladatok.py` döntés- és nyitott-azonosító ellenőrzése)
    ('nyilvántartások', r'^(?:DONTESEK|NYITOTT_FELADATOK)\.md$', frozenset({L_E1, L_E18})),
    # brieffejlécek, a feladatkövető generált blokkja és térképe (E18: a PR a generált fájlt nem módosíthatja)
    ('briefek', r'^(?:F\d+_[\w]+_BRIEF|FELADATOK)\.md$|^(?:FELADATTERKEP\.html|feladatterkep\.json)$',
     frozenset({L_E18})),
    # a feladatkövető a kontextus-olvasási fájlok méretét/szintjét is méri (feladatok.py KONTEXTUS_OLVAS, SZINT_KONNYITETT_FAJL)
    ('szabályfájlok', r'^(?:CLAUDE|CSAPDAK|MUNKAMENET|BRIEF_SABLON)\.md$', frozenset({L_E18})),
    # dokumentumok: az E18 (`feladatok.py ellenoriz`) olvassa őket -- a naplok/ .md-jeit (javaslat-mutató), a dontesek/uj és
    # nyitott/uj helyőrzőit, a MUNKATERV.md terv-mutatóit --, más kihagyható lépés nem (csak .md; a naplok/ alatti
    # .py/.tsv/.txt fájlt kód tölti be, az ismeretlen: teljes kapu)
    ('naplók, PR-onkénti tételek, parancsok', r'^(?:naplok|dontesek|nyitott|beerkezo|archivum|\.claude/commands|\.claude/agents)/.*\.md$',
     frozenset({L_E18})),
    ('gyökér-dokumentumok', r'^(?:MUNKATERV|README|IRANY)\.md$', frozenset({L_E18})),
    # F276: a sablontábla és az ismert-lista: az osztálykapu (az `eszkozok/` .py kódot az import-bizonyítás térképezi, l. lent)
    ('sablontábla és ismert-lista', r'^adat/(?:lapgen_sablonok|sablon_osztalykapu_ismert)\.tsv$', frozenset({L_OSZTALY})),
]


# ---------------------------------------------------------------------------
# F290 (a push előtti kapu gyorsítása / t4): a "kód és CI" kihatás szűkítése.
# A korábbi `^(?:eszkozok|\.github)/ -> minden lépés` az `eszkozok/` alatti MINDEN kódfájlra minden lépést
# elindított, holott egy lépés eredménye csak a saját szkriptjétől/tesztjétől és az általuk (tranzitívan) importált
# moduloktól függ. Egy `eszkozok/X.py` módosítása így csak azt a lépést érinti, amelynek saját fájlja maga X, vagy
# valamelyik saját fájlja (tranzitívan) hivatkozik X-re; a többi lépés eredménye kód-szinten azonos marad (az E2–E39
# a fájlra úgyis lefut, diff-hatókörű szabályaival). Biztonsági irány (a korábbi viselkedés): ismeretlen/új vagy
# olvashatatlan fájl, a vizsgálat hibája, a `.github/`, valamint az A/M-től eltérő állapot minden lépést futtat.
# ---------------------------------------------------------------------------
LEPES_SAJAT_FAJLOK = {
    L_E1: ('eszkozok/ellenoriz.py', 'eszkozok/ellenorzes/study_fajlok_szurese.py'),
    L_GYOKEROK: ('eszkozok/ellenorzes/kovetelmeny_kapu.py', 'eszkozok/ellenorzes/allitas_adat.py'),
    L_TESZT_SZABALY: tuple(STATIKUS_TESZTEK[:2]),
    L_TESZT_KINYER: ('eszkozok/visszhang/tanu_kinyer.py', 'eszkozok/szakirodalom_kinyer.py'),
    L_E18: ('eszkozok/feladatok.py', 'eszkozok/teszt_feladatok.py'),
    L_OSZTALY: ('eszkozok/sablon_osztalykapu.py', 'eszkozok/teszt_sablon_osztalykapu.py'),
    L_TESZT_KAPU: tuple(STATIKUS_TESZTEK[2:]),
}
_KOD_ADJ_CACHE = {}


def _kod_fajlok(gyoker):
    """Az `eszkozok/**/*.py` fájlok relatív útvonalai (`/` elválasztóval), __pycache__ nélkül."""
    esz = os.path.join(gyoker, 'eszkozok')
    ki = []
    for d, dirs, fs in os.walk(esz):
        dirs[:] = [x for x in dirs if x != '__pycache__']
        for f in fs:
            if f.endswith('.py'):
                ki.append(os.path.relpath(os.path.join(d, f), gyoker).replace('\\', '/'))
    return ki


def _kod_hivatkozasok(forras):
    """A forrás modul- és fájlliterál-hivatkozásai (tokenhalmaz), vagy None a nem statikusan bontható forrásnál; a
    `_kod_adj` a None-t úgy veszi, mintha a fájl minden modulra hivatkozna (a biztonságos irány). None: `exec`/`eval`
    (a lefordítandó kód függősége nem látható), relatív import, és minden dinamikus betöltés, amelynek a célja nem
    szó szerinti modulnév: `importlib.import_module/reload` és `__import__` nem literál argumentummal, valamint a
    fájlútról betöltés (`spec_from_file_location`, `SourceFileLoader`, `runpy`, `imp.load_source`), mert az út
    futás közben áll össze. Az `import`/`from … import` sorok (a zárójeles, többsoros és a `\\`-sel folytatott alak
    is), a literál `import_module('x')` és a `.py`-literálok (például `os.path.join(..., 'bdb_jelolt', 'x.py')`)
    hivatkozásnak számítanak — a többszegmenses útvonal a `_kod_talal_py` utótag-egyezésével, a csupa-egyszegmenses
    (levágott) név a basenévre."""
    if re.search(r'\b(?:exec|eval)\s*\(', forras):
        return None
    if re.search(r'(?m)^[ \t]*(?:from[ \t]+\.\.?(?:[ \t]|$))', forras):
        return None   # relatív (csomagon belüli) import: a hatóköre nem állapítható meg pontosan
    if re.search(r'(?:importlib\.(?:import_module|reload)|\b__import__)\s*\(\s*(?![\'"][\w.]+[\'"]\s*[,)])', forras):
        return None   # nem literál modulnév: a cél futás közben dől el
    if re.search(r'\b(?:spec_from_file_location|SourceFileLoader|load_source|run_path|run_module)\s*\(', forras):
        return None   # fájlútról betöltés: az út futás közben áll össze
    # a sorvégi `\` és a zárójeles (többsoros) `from X import (a, b)` egy sorra
    forras = re.sub(r'\\[ \t]*\r?\n', ' ', forras)
    forras = re.sub(r'(?m)^([ \t]*from[ \t]+[\w.]+[ \t]+import[ \t]*)\(([^)]*)\)',
                    lambda m: m.group(1) + ' ' + re.sub(r'#[^\n]*', ' ', m.group(2)).replace('\n', ' '), forras)
    tok = set()
    for m in re.finditer(r'(?m)^[ \t]*(?:from[ \t]+([\w.]+)[ \t]+import[ \t]+([\w*, \t]+)|import[ \t]+([\w., ]+))', forras):
        if m.group(1):
            tok.add(m.group(1))
            for y in m.group(2).replace('*', '').split(','):
                y = y.strip().split()[0] if y.strip() else ''
                if y:
                    tok.add(m.group(1) + '.' + y)
        else:
            for tag in m.group(3).split(','):
                tag = tag.strip().split(' ')[0]
                if tag:
                    tok.add(tag)
    for mm in re.finditer(r'[\'"]((?:[\w./-]+\.py))[\'"]', forras):
        tok.add(mm.group(1).replace('\\', '/'))
    for mm in re.finditer(r'(?:importlib\.(?:import_module|reload)|__import__)\s*\(\s*[\'"]([\w.]+)[\'"]', forras):
        tok.add(mm.group(1))
    return tok


def _kod_talal_py(lit, elemei):
    """Egy `.py` literálhoz a fájlok (a rel-útvonalak többszegmenses utótagjaként, a csupa-egyszegmensesnél egyedi
    basenévre). A szó-szerinti egymagam-`.py` (például a join-ból ragadó `x.py`) csak akkor talál, ha a basenév
    egyértelmű — ez zárja ki, hogy egy hosszú útvonal részsztringje tévesen „függővé” tegyen másik fájlt."""
    lit = lit[len('eszkozok/'):] if lit.startswith('eszkozok/') else lit
    p = lit.split('/')
    ki = set()
    for f, rel, base in elemei:
        rp = rel.split('/')
        if len(p) == 1:
            if base == p[0]:
                ki.add(f)
        elif len(p) > 1 and len(rp) >= len(p) and rp[-len(p):] == p:
            ki.add(f)
    return ki


def _kod_talal_modul(modul, elemei):
    """Egy dotted modul-tokenhez a fájlok: a modul saját `.py`-ja vagy a csomag `__init__.py`-ja (a teljes rel-útvonal
    saját- vagy utótag-egyezése). A `from X import y` y-ját a hívó `X.y`-ra minősíti, így a token itt mindig egy konkrét
    modul útvonala; a sima `import X` (X egyszegmenses) viszont minden `*/X.py` / `*/X/__init__.py` fájlt lefed —
    a futásidejű sys.path-tól függő pontos feloldás helyett a teljes (konzervatív) halmazt."""
    q = modul[len('eszkozok.'):] if modul.startswith('eszkozok.') else modul
    p = q.replace('.', '/')
    ki = set()
    for f, _rel, _base in elemei:
        # `f` a teljes, `eszkozok/`-os út (a `rel` előtag nélküli: azzal az `eszkozok/<p>.py` alak soha nem egyezne)
        if (f == 'eszkozok/' + p + '.py' or f == 'eszkozok/' + p + '/__init__.py'
                or f.endswith('/' + p + '.py') or f.endswith('/' + p + '/__init__.py')):
            ki.add(f)
    return ki


def _kod_adj(gyoker):
    """A közvetlen kódfüggőség: {A-fájl: azon B-fájlok halmaza, amelyre A hivatkozik}, az önhivatkozással együtt. Az
    `exec`/`eval`-lel vagy relatív importtal szerkesztett kódot (a függősége statikusan nem látható pontosan) úgy veszi,
    mintha minden modulra hivatkozna (a biztonságos irány); egyetlen fájl olvasási hibája hibává teszi az egész gráfot
    (None), a szűkítés ekkor kikapcsol."""
    if gyoker not in _KOD_ADJ_CACHE:
        try:
            fajlok = _kod_fajlok(gyoker)
            elemei = [(f, f[len('eszkozok/'):] if f.startswith('eszkozok/') else f,
                       f.rsplit('/', 1)[-1]) for f in fajlok]
            adj = {}
            for f in fajlok:
                with open(os.path.join(gyoker, f), encoding='utf-8', errors='replace') as fh:
                    ref = _kod_hivatkozasok(fh.read())
                if ref is None:
                    adj[f] = set(fajlok)
                else:
                    deps = set()
                    for tok in ref:
                        if tok.endswith('.py') or '/' in tok:
                            deps |= _kod_talal_py(tok, elemei)
                        else:
                            # a dotted név minden előtagja (a szülőcsomagok `__init__.py`-ja is lefut az importkor)
                            reszek = tok.split('.')
                            for i in range(1, len(reszek) + 1):
                                deps |= _kod_talal_modul('.'.join(reszek[:i]), elemei)
                    adj[f] = deps | {f}
            _KOD_ADJ_CACHE[gyoker] = adj
        except OSError:
            _KOD_ADJ_CACHE[gyoker] = None
    return _KOD_ADJ_CACHE[gyoker]


def _kod_fuggok(fajl, gyoker):
    """A `fajl`-ra (tranzitívan) hivatkozó `eszkozok/` .py fájlok (set), a fájllal együtt. None: új/olvashatatlan fájl."""
    adj = _kod_adj(gyoker)
    if adj is None or fajl not in adj:
        return None
    kerul = {fajl}
    kie = set(adj)
    while kie:
        uj = False
        marad = set()
        for a in kie:
            if adj[a] & kerul:
                kerul.add(a)
                uj = True
            else:
                marad.add(a)
        kie = marad - kerul
        if not uj:
            break
    return kerul


def kod_lepesei(fajl, gyoker=ROOT):
    """Egy `eszkozok/*.py` kódfájl érintett kihagyható lépései (frozenset). A lépés akkor érintett, ha a fájl a saját
    szkriptje/tesztje, vagy egy saját szkript/teszt (tranzitívan) hivatkozik rá. Ismeretlen/új fájl vagy hibás
    vizsgálat: minden lépés (a biztonságos irány)."""
    fajl = fajl.replace('\\', '/')
    kerul = _kod_fuggok(fajl, gyoker)
    if kerul is None:
        return _MIND
    ki = set()
    for l, sajat in LEPES_SAJAT_FAJLOK.items():
        if any(x in kerul for x in sajat):
            ki.add(l)
    return frozenset(ki)


ZOLD_FAJL = 'push_elott_zold.json'
ZOLD_VERZIO = 5   # a RESZLEGES_LEKEPEZES vagy a lépés-azonosítók módosításakor nő: a régi jegyzés érvénytelen


def fajl_lepesei(fajl, lekepezes=None):
    """Egy változott fájl érintett lépései (frozenset), vagy None, ha ismeretlen (egyik mintára sem illeszkedik)."""
    lekepezes = RESZLEGES_LEKEPEZES if lekepezes is None else lekepezes
    fajl = fajl.replace('\\', '/')
    if lekepezes is RESZLEGES_LEKEPEZES and fajl.startswith('eszkozok/') and fajl.endswith('.py'):
        # F290: a kódfájlt az import-bizonyítás térképezi (a szűkítés csak akkor lép, ha a lekérdezés a valódi
        # leképezéssel megy; egy erintett_lepesek(..., lekepezes=<idegen>) hívás nem veszi el a kód útvonalát)
        return kod_lepesei(fajl, ROOT)
    talalt = False
    erintett = set()
    for _nev, minta, lepesek in lekepezes:
        if re.match(minta, fajl):
            talalt = True
            erintett |= set(lepesek)
    return frozenset(erintett) if talalt else None


def erintett_lepesek(valtozasok, lekepezes=None):
    """A változások `[(státusz, útvonal), ...]` alapján (git diff --name-status; az átnevezés/másolás státusza R/C, a törlésé D,
    a típusváltásé T) az érintett lépések halmaza és az indoklás. A halmaz None: teljes kapu kell (ismeretlen fájl vagy nem
    csak hozzáadás/módosítás)."""
    erintett = set()
    for st, fajl in valtozasok:
        if st not in ('A', 'M'):
            return None, 'a(z) %s fájl állapota %s (törlés/átnevezés/típusváltás): teljes kapu' % (fajl, st)
        ln = fajl_lepesei(fajl, lekepezes)
        if (st == 'A' and (lekepezes is None or lekepezes is RESZLEGES_LEKEPEZES) and fajl.replace('\\', '/').startswith('eszkozok/')
                and fajl.endswith('.py')):
            ln = _MIND   # F290: új kódfájl -- a felfedezése (glob, tesztgyűjtés) statikusan nem látszik: minden lépés
        if ln is None:
            return None, 'ismeretlen útvonal (nincs rá minta): %s -- teljes kapu' % fajl
        erintett |= ln
    return erintett, ''


def olvaso_erintett(fajlok):
    """F232: a változott fájlok közül az olvasó kódja (a `teszt_futtat.py` `_OLVASO_KOD` listája: az egy hely; az `adat/` és a
    `konkordancia/` nem: azok változására az olvasó tesztjei nem indulnak, a lassúakat a `--diff` a `LASSU_LEFEDETT` szerint választja)."""
    if os.path.dirname(os.path.abspath(__file__)) not in sys.path:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import teszt_futtat
    ki = []
    for f in fajlok:
        n = f.replace('\\', '/')
        if any(n == e or (e.endswith('/') and n.startswith(e)) for e in teszt_futtat._OLVASO_KOD):
            ki.append(n)
    return ki


def fuggo_tesztek(fajlok):
    """F232 (ELLENOR_F232 1.): azok a gyors tesztfájlok (`teszt_futtat.py` `GYORS_FUGGO`), amelyeknek egy közvetlen bemenete változott,
    de az olvasó kódja nem (ott a `--diff` az egész készletet futtatja). Rendezett lista."""
    if os.path.dirname(os.path.abspath(__file__)) not in sys.path:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import teszt_futtat
    valtozott = {f.replace('\\', '/') for f in fajlok}
    return sorted(t for t, bemenetek in teszt_futtat.GYORS_FUGGO.items() if valtozott & set(bemenetek))


def olvaso_tesztek_futtatasa(fut, nev, argv, py=None):
    """F232 (orkesztrátori döntés, 2026-11-22): az olvasó-tesztek egy lépése ingadozás-védelemmel. Az első futás után minden elbukott
    tesztfájlt (`[teszt_futtat] <fájl>: HIBA`) egyszer újrafuttat (`teszt_futtat.py --fajl`); ha az ismétlés zöld, a kimenet jelzi, hogy
    ingadozott (N-F232c), és a lépés nem bukik; ha másodszor is piros, a lépés bukik. Az újrafuttatás nélküli hiba (pl. környezeti,
    kilépési kód 2, vagy nem azonosítható fájl) azonnal bukik. Visszaad: (kilépési kód, a futások kimenete, ingadozott fájlok listája)."""
    py = py or PY
    n_hibas, n_sor = len(fut.hibas), len(fut.hiba_sorok)
    rc, ki = fut.lepes(nev, argv)
    if rc != 1:
        return rc, ki, []
    bukott = sorted(set(re.findall(r'\[teszt_futtat\] (teszt_\w+\.py): HIBA', ki)))
    if not bukott:
        return rc, ki, []
    print('FIGYELEM: elbukott olvasó-teszt (%s); egyszeri újrafuttatás (ingadozás-védelem, N-F232c)' % ', '.join(bukott))
    del fut.hibas[n_hibas:]
    del fut.hiba_sorok[n_sor:]
    rc2, ki2 = fut.lepes(nev + ' -- újrafuttatás', [py, 'eszkozok/teszt_futtat.py'] + [x for f in bukott for x in ('--fajl', f[:-3])])
    ujra_bukott = set(re.findall(r'\[teszt_futtat\] (teszt_\w+\.py): HIBA', ki2)) if rc2 != 0 else set()
    ingadozott = [f for f in bukott if f not in ujra_bukott] if rc2 != 2 else []
    if ingadozott:
        print('FIGYELEM: INGADOZÓ olvasó-teszt (elsőre piros, az ismétlésre zöld): %s -- a lépés nem áll meg; a teszt javítása az N-F232c.'
              % ', '.join(ingadozott))
    return rc2, ki + ki2, ingadozott


# Gyors próba (`--gyors`): lépés -> a változott útvonalak, amelyek érintik (a kód általános sora nélkül: kódnál csak a lépés saját szkriptje).
GYORS_LEKEPEZES = [
    (L_E1, r'^' + _ADAT_KONYVTAR + r'/|^sablonok/|^(?:DONTESEK|NYITOTT_FELADATOK)\.md$|^eszkozok/(?:ellenoriz\.py|ellenorzes/study_fajlok_szurese\.py)$'),
    (L_GYOKEROK, r'^' + _ADAT_KONYVTAR + r'/|^sablonok/|^eszkozok/ellenorzes/(?:kovetelmeny_kapu|allitas_adat)\.py$'),
    (L_TESZT_KINYER, r'^adat/|^eszkozok/visszhang/|^eszkozok/szakirodalom_kinyer\.py$'),
    (L_E18, r'^(?:F\d+_[\w]+_BRIEF|FELADATOK|CLAUDE|CSAPDAK|MUNKAMENET|BRIEF_SABLON)\.md$|^(?:FELADATTERKEP\.html|feladatterkep\.json)$'
            r'|^eszkozok/(?:teszt_)?feladatok\.py$|^naplok/F\d+_jelentes\.md$'),   # F276: a jelentés alakját az E18 olvassa (Code-review szakasz)
    (L_OSZTALY, r'^adat/(?:lapgen_sablonok|sablon_osztalykapu_ismert)\.tsv$|^eszkozok/(?:teszt_)?sablon_osztalykapu\.py$'
                r'|^eszkozok/lapgen/(?:szoveg|hibafajta)\.py$|^\.github/workflows/sablon_osztalykapu\.yml$'),
]
GYORS_FAJL = 'push_elott_gyors.json'
# a lapgenerátor saját kódja és táblái (a tesztsor-kapu ismert bukásainak listája nem: az a lapot nem változtatja, `lapgen_teszt_kell`);
# a többi bemenet a bemeneti jegyzékből (`adat/lapgen_bemenetek.tsv` `utvonal`), a generátor importált moduljai a `lapgen_fuggosegek`-ből
LAP_KOD = r'^eszkozok/(?:lapgen/|general\.py$|generalt_nezetek\.py$)|^adat/(?:lapgen_(?!ismert_bukasok\.tsv$)|generalt_nezetek\.tsv$)'
# a lapgen-tesztsor kapujának saját fájljai (F251): változásuk a tesztsort futtatja, a lapot nem generálja
LAPGEN_KAPU_FAJLOK = ('eszkozok/lapgen_teszt_kapu.py', 'adat/lapgen_ismert_bukasok.tsv')
# A jegyzék azon sorai, amelyeket csak a regressziós mérce olvas, a lapgenerálás nem: a változásuk nem lapérintés (nem
# kér lapgenerálást és lapgen-tesztsort). B83: a hibaok-tábla (`adat/hibaokok.tsv`, a GK-01 rés, #1208), az engedélyek
# `ok_id`-kulcsa; gyakran változik, a lapra nem hat (`eszkozok/lapgen/bemenet/hibaok.py`).
NEM_LAPBEMENET = ('B83',)
# F276: a sablontábla (a lap gépi mondatai). A `LAP_KOD` az `adat/lapgen_` mintával ezt is kódnak veszi; a tábla puszta szövegváltozása
# (csak a `mondat` oszlop) nem kér lapgen-tesztsort: helyette a sablontábla tesztjei és az osztálykapu (`sablon_osztalykapu.py`) fut.
LAP_SABLON_TABLA = 'adat/lapgen_sablonok.tsv'
SABLON_SZOVEG_OSZLOP = 'mondat'
# a zöld jegyzés kulcsa a lapgen-tesztsorhoz (nem kihagyható lépés-azonosító: csak a részleges mód használja, F276)
F251_KULCS = 'F251'
NAGY_KULCS = 'nagy_elem'   # F241: a kapu könyvtárában nagy elemet hagyó utolsó futás feje (`nagy_adossag`)
_IMPORT_SOR = re.compile(r'^\s*(?:from\s+([\w.]+)\s+import\b|import\s+([\w., ]+))', re.MULTILINE)


def gyors_lepesek(fajlok):
    """A gyors próbában futó kihagyható lépések (set)."""
    ki = set()
    for f in fajlok:
        f = f.replace('\\', '/')
        for l, minta in GYORS_LEKEPEZES:
            if re.search(minta, f):
                ki.add(l)
    return ki


def gyors_tesztek(fajlok, tesztek=None, olvas=None):
    """A gyors próbában futó tesztfájlok: a változott tesztfájl, és az a teszt, amely egy változott `eszkozok/` alatti Python-modult betölt:
    `import M` / `from M import` (csomagon át is), vagy fájlútról, a puszta `'M.py'` névvel (a könyvtárral együtt idézett útvonal adat, nem
    betöltés: pl. egy lépéslista-fixture)."""
    tesztek = STATIKUS_TESZTEK if tesztek is None else tesztek
    olvas = olvas or (lambda t: open(os.path.join(ROOT, t), encoding='utf-8', errors='replace').read())
    valtozott = {f.replace('\\', '/') for f in fajlok}
    modulok = {os.path.splitext(os.path.basename(f))[0] for f in valtozott if f.startswith('eszkozok/') and f.endswith('.py')}
    ki = []
    for t in tesztek:
        if t in valtozott:
            ki.append(t)
            continue
        try:
            forras = olvas(t)
        except OSError:
            ki.append(t)   # nem olvasható: inkább fut
            continue
        if any(re.search(r'(?m)^\s*(?:import|from)\s+(?:[\w.]+\.)?' + re.escape(m) + r'(?![\w])', forras)
               or re.search(r'(?m)^\s*(?:from\s+[\w.]+\s+)?import\s+[\w., ]*(?<![\w.])' + re.escape(m) + r'(?![\w])', forras)
               or re.search(r'[\'"]' + re.escape(m) + r'\.py[\'"]', forras) for m in modulok):
            ki.append(t)
    return ki


def _bemenet_mintak(gyoker=ROOT, kod=None):
    """A bemeneti jegyzék útvonalai regexként (a `<ID>` csoport: a lap azonosítója; a `*` egy útvonaltag). `kod`: csak az adott azonosítójú
    (az első oszlop) bemenet útvonalai."""
    mintak = []
    try:
        with open(os.path.join(gyoker, 'adat', 'lapgen_bemenetek.tsv'), encoding='utf-8') as f:
            sorok = f.read().split('\n')
    except OSError:
        return None
    fej = None
    for sor in sorok:
        if not sor or sor.startswith('#'):
            continue
        mezok = sor.split('\t')
        if fej is None:
            fej = mezok
            continue
        if 'utvonal' not in fej or len(mezok) <= fej.index('utvonal'):
            continue
        if kod is not None and mezok[0] != kod:
            continue
        if kod is None and mezok[0] in NEM_LAPBEMENET:
            continue
        for ut in mezok[fej.index('utvonal')].split(';'):
            ut = ut.strip()
            if not ut or ut == '-':
                continue
            r = re.escape(ut).replace(re.escape('<ID>'), r'(?P<id>[A-Z0-9]+-\d+)').replace(r'\*', r'[^/]*')
            mintak.append(re.compile('^' + r + '$'))
    return mintak


def lapgen_fuggosegek(gyoker=ROOT):
    """F251 (ellenőr 1, 1.): a generátor (`eszkozok/lapgen/`, a tesztjeivel) által importált `eszkozok/` modulok útvonalai, tranzitívan
    (set). Egy import akkor függőség, ha a neve első tagja `eszkozok/<név>.py` vagy `eszkozok/<név>/` csomag (ilyenkor a csomag minden
    `.py`-ja); a függvényen belüli import is számít; a gép sora (`gepsor`) kimarad. Nem látja: a fájlútról vagy `importlib`-bel betöltött modult."""
    esz = os.path.join(gyoker, 'eszkozok')

    def py_fajlok(mappa):
        for d, _, fs in os.walk(os.path.join(gyoker, mappa)):
            if '__pycache__' in d:
                continue
            for f in fs:
                if f.endswith('.py'):
                    yield os.path.relpath(os.path.join(d, f), gyoker).replace('\\', '/')

    def importalt(ut):
        try:
            with open(os.path.join(gyoker, ut), encoding='utf-8', errors='replace') as f:
                forras = f.read()
        except OSError:
            return set()
        nevek = set()
        for m in _IMPORT_SOR.finditer(forras):
            if m.group(1):
                nevek.add(m.group(1).split('.')[0])
            else:
                for tag in m.group(2).split(','):
                    tag = tag.strip().split(' ')[0]
                    if tag:
                        nevek.add(tag.split('.')[0])
        ki = set()
        for n in nevek:
            if not n or n in ('lapgen', 'gepsor'):   # a gép sora (`gepsor`) a lapot és a tesztek eredményét nem változtatja
                continue
            if os.path.isfile(os.path.join(esz, n + '.py')):
                ki.add('eszkozok/%s.py' % n)
            elif os.path.isfile(os.path.join(esz, n, '__init__.py')):
                ki.update(py_fajlok('eszkozok/' + n))
        return ki

    sor = list(py_fajlok('eszkozok/lapgen'))
    latott, ki = set(sor), set()
    while sor:
        for f in importalt(sor.pop()):
            if f not in latott:
                latott.add(f)
                ki.add(f)
                sor.append(f)
    return ki


# F272: a döntésfájl (B51) tartalmi vizsgálata. A minták a `lapgen.bemenet.alap` sorfelismerőjének másolatai (a teszt veti össze őket).
_B51_SOR_RX = re.compile(r'^\|\s*(DT-?F?\d+[a-z]{0,2})\s*\|')
_B51_UTOD_RX = re.compile(r'\*\*FELÜLÍRVA\s*→\s*(DT-?F?\d+[a-z]{0,2})\*\*')
_B51_DATUM_RX = re.compile(r'(20\d\d)[-.](\d\d)[-.](\d\d)')
_B51_ERVENYTELEN_JEL = '⛔'
_VEGLEGES_DONTES_RX = re.compile(r'^DT\d+[a-z]{0,2}$')


def b51_kulcsok(szoveg):
    """A döntésfájl szövegéből {kulcs: (érvényes, utód, dátum)} a lapgen `b51_dontesek` sorfelismerőjével (az utód csak érvénytelen soron)."""
    sorok = {}
    for sor in szoveg.split('\n'):
        m = _B51_SOR_RX.match(sor)
        if not m:
            continue
        cellak = [c.strip() for c in sor.strip().strip('|').split(' | ')]
        allapot = cellak[5] if len(cellak) > 5 else ''
        dontes = cellak[6] if len(cellak) > 6 else ''
        ervenytelen = allapot.startswith(_B51_ERVENYTELEN_JEL)
        utod = _B51_UTOD_RX.search(dontes)
        d = _B51_DATUM_RX.search(sor)
        sorok[m.group(1)] = (not ervenytelen, utod.group(1) if (ervenytelen and utod) else None, d.groups() if d else None)
    return sorok


def _git_szoveg(gyoker, ref, ut):
    """(állapot, szöveg): 'van' + a fájl szövege a `ref`-en; 'nincs' (a fa olvasható, a fájl nincs benne); 'hiba'."""
    r = subprocess.run(['git', 'ls-tree', ref, '--', ut], cwd=gyoker, capture_output=True, encoding='utf-8', errors='replace')
    if r.returncode != 0:
        return 'hiba', ''
    if not r.stdout.strip():
        return 'nincs', ''
    r = subprocess.run(['git', 'show', '%s:%s' % (ref, ut)], cwd=gyoker, capture_output=True, encoding='utf-8', errors='replace')
    return ('van', r.stdout) if r.returncode == 0 else ('hiba', '')


class _B51Valtozas:
    """A B51-fájlok tartalmi változása az `alap` és a `fej` közt. `erinti(fajl)`: érinti-e a változás a lapot (hibánál igen)."""

    def __init__(self, gyoker, alap, fej):
        self.gyoker, self.alap, self.fej = gyoker, alap, fej
        self._utod_celok = None

    def _fej_utod_celok(self, mintak):
        """A fejváltozat minden B51-fájljában (jegyzék szerint) érvénytelen sor utódaként megnevezett kulcsok; None: nem állapítható meg."""
        r = subprocess.run(['git', 'ls-tree', '-r', '--name-only', self.fej], cwd=self.gyoker, capture_output=True, encoding='utf-8', errors='replace')
        if r.returncode != 0:
            return None
        celok = set()
        for ut in r.stdout.splitlines():
            if any(m.match(ut) for m in mintak):
                allapot, szoveg = _git_szoveg(self.gyoker, self.fej, ut)
                if allapot != 'van':
                    return None
                celok.update(u for _, u, _ in b51_kulcsok(szoveg).values() if u)
        return celok

    def erinti(self, fajl, mintak):
        try:
            return self._erinti(fajl, mintak)
        except (OSError, UnicodeError, subprocess.SubprocessError):
            return True   # hibánál a biztonságos irány

    def _erinti(self, fajl, mintak):
        fa, fsz = _git_szoveg(self.gyoker, self.fej, fajl)
        ba, bsz = _git_szoveg(self.gyoker, self.alap, fajl)
        if fa != 'van' or ba == 'hiba':
            return True   # törölt, átnevezett vagy olvashatatlan fájl: a mai viselkedés
        fej_k, alap_k = b51_kulcsok(fsz), b51_kulcsok(bsz)
        valtozott = {k for k in set(fej_k) | set(alap_k) if fej_k.get(k) != alap_k.get(k)}
        if not valtozott:
            return False
        if any(k in alap_k for k in valtozott):
            return True   # a régi generátor a lapszövegben álló `DT-F…` helyőrzőt is feloldja: a meglévő sor változása (módosult, törölt) érint
        if any(not fej_k[k][0] or fej_k[k][1] for k in valtozott if k in fej_k):
            return True   # új, de érvénytelen (⛔) vagy utódos sor: a régi generátor a felülíróra cserélné
        if any(_VEGLEGES_DONTES_RX.match(k) for k in valtozott):
            return True
        if self._utod_celok is None:
            self._utod_celok = self._fej_utod_celok(mintak)
        return self._utod_celok is None or bool(valtozott & self._utod_celok)


_SABLON_HELYORZO_RX = re.compile(r'\{([A-Za-z_]\w*)')


def sablon_csak_szoveg(alap_szoveg, fej_szoveg):
    """F276: igaz, ha a sablontábla két változata csak a `mondat` oszlop szövegében tér el. Változatlan marad: a fejléc és a megjegyzéssorok,
    a sorok száma és sorrendje, minden más oszlop (a kulcs és ezzel a változatjelölő, a paraméterlista, a szakasz, az eredet, a döntés).
    Az új szöveg nem használhat olyan helyőrzőt, amely nincs a sor paraméterei közt és a régi szövegben sem állt (az paraméterlista-
    változás: a sablonmotor a lapgenerálásnál hibázna). Bármi más eltérés, vagy olvashatatlan fejléc: hamis (a tesztsor fut)."""
    a_sorok, f_sorok = alap_szoveg.splitlines(), fej_szoveg.splitlines()
    if len(a_sorok) != len(f_sorok):
        return False
    oszlopok = None
    for a, f in zip(a_sorok, f_sorok):
        if oszlopok is None and a and not a.startswith('#'):
            oszlopok = a.split('\t')   # a fejléc: az első nem megjegyzés sor
            if a != f or SABLON_SZOVEG_OSZLOP not in oszlopok:
                return False
            continue
        if a == f:
            continue
        if oszlopok is None or a.startswith('#') or f.startswith('#'):
            return False
        ak, fk = a.split('\t'), f.split('\t')
        if len(ak) != len(oszlopok) or len(fk) != len(oszlopok):
            return False
        i = oszlopok.index(SABLON_SZOVEG_OSZLOP)
        if any(x != y for j, (x, y) in enumerate(zip(ak, fk)) if j != i):
            return False
        pnevek = {p.split(':')[0].strip() for p in ak[oszlopok.index('parameterek')].split(',')} if 'parameterek' in oszlopok else set()
        if set(_SABLON_HELYORZO_RX.findall(fk[i])) - pnevek - set(_SABLON_HELYORZO_RX.findall(ak[i])):
            return False
    return oszlopok is not None


def sablon_szoveg_valtozas(gyoker, alap, fej):
    """F276: a sablontábla az `alap` és a `fej` közt csak a szövegoszlopában változott-e (olvashatatlan változat: hamis)."""
    a_all, a_sz = _git_szoveg(gyoker, alap, LAP_SABLON_TABLA)
    f_all, f_sz = _git_szoveg(gyoker, fej, LAP_SABLON_TABLA)
    return a_all == 'van' and f_all == 'van' and sablon_csak_szoveg(a_sz, f_sz)


def lapgen_teszt_kell(fajlok, gyoker=ROOT, alap=None, fej='HEAD'):
    """F251: fut-e a lapgen-tesztsor (a push előtti kapu 7. lépése): a lapot érintő diff, vagy a kapu saját fájljai.
    F276: a sablontábla puszta szövegváltozása nem kér tesztsort (ismert `alap` kell az összevetéshez; nélküle a tábla kódnak számít)."""
    fajlok = [f.replace('\\', '/') for f in fajlok]
    if LAP_SABLON_TABLA in fajlok and alap and sablon_szoveg_valtozas(gyoker, alap, fej):
        fajlok = [f for f in fajlok if f != LAP_SABLON_TABLA]
    return lap_erintes(fajlok, gyoker, alap, fej)[0] or any(f in LAPGEN_KAPU_FAJLOK for f in fajlok)


def f251_kell(fajlok, args, alap, fej, gyoker=ROOT, zold=None):
    """F276: kell-e a lapgen-tesztsor ennél a futásnál. A részleges módban (nem `--lepes`) az utolsó zöld tesztsor óta (zöld jegyzés `F251`,
    a mostani fej őse) változott fájlokra szűkül: egy csak dokumentumot érintő commit nem indítja újra a 18–35 perces sort. Jegyzés nélkül,
    nem őse a fejnek, vagy nem olvasható diffnél a teljes alap..fej diff dönt (a korábbi viselkedés)."""
    kell = lapgen_teszt_kell(fajlok, gyoker, alap, fej)
    if not kell or not getattr(args, 'reszleges', False) or getattr(args, 'lepes', None):
        return kell
    if zold is None:
        ut = zold_utvonal()
        zold = zold_beolvas(ut) if ut else {}
    sha = zold.get(F251_KULCS)
    if not sha or sha == fej or git('merge-base', '--is-ancestor', sha, fej)[0] != 0:
        return kell and sha != fej
    rc, valt, _ = git('diff', '--name-only', sha, fej)
    if rc != 0:
        return kell
    return lapgen_teszt_kell([x for x in valt.splitlines() if x], gyoker, sha, fej)


def _e28_indulna(fajlok):
    """Indítaná-e a változás az E28-at (a generált nézetet újragenerálja). Hibánál igen (a biztonságos irány: sorba áll)."""
    try:
        ut = os.path.join(ROOT, 'eszkozok', 'ellenorzes')
        if ut not in sys.path:
            sys.path.append(ut)   # a végére: az `eszkozok/` azonos nevű modulját ne takarja el
        import szabalyok
        return bool(szabalyok._e28_indul(list(fajlok)))
    except Exception:
        return True


def dokumentum_diff(valtozasok, lekepezes=None, lap_fn=None, e28_fn=None, alap=None, fej='HEAD'):
    """(csak dokumentum-e, ok). F252: a `[(státusz, útvonal)]` változás csak dokumentumot érint, ha nem üres, minden fájl hozzáadás vagy
    módosítás, a `RESZLEGES_LEKEPEZES` szerint csak üres vagy E18-as sorra esik, a lap bemenetét nem érinti, és az E28-at nem indítaná.
    Ilyenkor a kapu sor nélkül futhat (lapot nem generál)."""
    lap_fn = lap_fn or lap_erintes
    e28_fn = e28_fn or _e28_indulna
    if valtozasok is None:
        return False, 'a diff nem olvasható'
    if not valtozasok:
        return False, 'nincs változott fájl'
    for st, fajl in valtozasok:
        if st not in ('A', 'M'):
            return False, '%s: állapot %s' % (fajl, st)
        ln = fajl_lepesei(fajl, lekepezes)
        if ln is None or not ln <= {L_E18}:
            return False, '%s: nem csak dokumentum' % fajl
    fajlok = [f for _, f in valtozasok]
    if (lap_fn(fajlok) if alap is None else lap_fn(fajlok, alap=alap, fej=fej))[0]:
        return False, 'a lap bemenetét érinti'
    if e28_fn(fajlok):
        return False, 'az E28-at indítaná'
    return True, '%d dokumentumfájl' % len(fajlok)


# F276 (3): a csak dokumentumot érintő PR: a teljes diff naplok/*.md, gyökérszintű *.md, dontesek/uj/*.md, nyitott/uj/*.md (hozzáadás vagy módosítás)
DOK_PR_MINTA = re.compile(r'^(?:(?:naplok|dontesek/uj|nyitott/uj)/.+|[^/]+)\.md$')


def csak_dokumentum_pr(valtozasok, dok_fn=None):
    """F276 (3): igaz, ha a PR teljes diffje csak ilyen dokumentum (`DOK_PR_MINTA`), és az F252 `dokumentum_diff` szerint sem érinti a lapot, sem az E28-at.
    Ilyenkor a helyi kapu a gyors próba (a változott fájlokra szóló E-kapukkal); a teljes kaput a CI adja, a merge zöld CI-hez kötött."""
    if not valtozasok or any(not DOK_PR_MINTA.match(f.replace('\\', '/')) for _, f in valtozasok):
        return False
    return (dok_fn or dokumentum_diff)(valtozasok)[0]


def lap_erintes(fajlok, gyoker=ROOT, alap=None, fej='HEAD'):
    """(érintett-e a lap, ID-lista vagy None = minden lap). A generátor kódja, az általa importált `eszkozok/` modul (`lapgen_fuggosegek`)
    és a közös bemenet minden lapot érint; a `motivumok/<ID>.md` és az `<ID>`-s bemenet csak a sajátját. A jegyzék olvashatatlan: minden
    lap. A B51 útvonalai (döntésfájlok) ismert `alap`nál tartalom szerint (F272, `_B51Valtozas`); alap nélkül a fájl érinti."""
    mintak = _bemenet_mintak(gyoker)
    if mintak is None:
        return True, None
    b51_mintak = _bemenet_mintak(gyoker, 'B51') or []
    b51 = _B51Valtozas(gyoker, alap, fej) if alap else None
    idk, mind = set(), False
    fuggo = None
    for f in fajlok:
        f = f.replace('\\', '/')
        if f.startswith('eszkozok/') and f.endswith('.py') and not re.search(LAP_KOD, f):
            if fuggo is None:
                fuggo = lapgen_fuggosegek(gyoker)
            if f in fuggo:
                mind = True
                continue
        if re.search(LAP_KOD, f):
            mind = True
            continue
        for m in mintak:
            t = m.match(f)
            if t:
                if b51 and m.pattern in {x.pattern for x in b51_mintak} and not b51.erinti(f, b51_mintak):
                    continue   # F272: a döntésfájl változása nem érinti a lapot (helyőrző-döntés, prózaszerkesztés)
                if 'id' in m.groupindex and t.group('id'):
                    idk.add(t.group('id'))
                else:
                    mind = True
    if mind:
        return True, None
    return bool(idk), sorted(idk)


def gyors_pont(fej):
    """Az utolsó zöld gyors próba feje, ha a mostani fej őse (különben None)."""
    import json
    rc, gitdir, _ = git('rev-parse', '--git-dir')
    if rc != 0:
        return None, None
    ut = os.path.join(gitdir if os.path.isabs(gitdir) else os.path.join(ROOT, gitdir), GYORS_FAJL)
    try:
        with open(ut, encoding='utf-8') as f:
            sha = json.load(f).get('fej')
    except (OSError, ValueError, AttributeError):
        return None, ut
    if not isinstance(sha, str) or git('merge-base', '--is-ancestor', sha, fej)[0] != 0:
        return None, ut
    return sha, ut


def gyors_alap(pont, alap):
    """A gyors próba alapja: a zöld pont, ha az ág alapja (merge-base) a pont őse; különben None (az alap marad).

    Ha a pont után a main-t beolvasztották, az új merge-base nincs a pontban, és a pont..fej tartomány a main
    változásait is hozná: azokat a gyors próba a PR-nak tulajdonítaná (hamis E26/E18). Ilyenkor a mérés az ág
    alapjától megy, amíg egy zöld gyors próba új pontot nem ment."""
    if not pont:
        return None
    return pont if git('merge-base', '--is-ancestor', alap, pont)[0] == 0 else None


def gyors_pont_alapja(fej, alap):
    """A --gyors mérés pontja: (pont, a jegyzőfájl útja); pont None, ha az ág alapjától kell mérni."""
    pont, ut = gyors_pont(fej)
    if pont != fej:
        pont = gyors_alap(pont, alap)   # main-beolvasztás a pont után: az ág alapjától mérünk
    return pont, ut


def zold_utvonal():
    rc, gitdir, _ = git('rev-parse', '--git-dir')
    if rc != 0 or not gitdir:
        return None
    return os.path.join(gitdir if os.path.isabs(gitdir) else os.path.join(ROOT, gitdir), ZOLD_FAJL)


def zold_beolvas(ut):
    """A lépésenkénti zöld jegyzés: {lépés: fej-sha}; üres, ha nincs, olvashatatlan vagy más verziójú."""
    import json
    try:
        with open(ut, encoding='utf-8') as f:
            adat = json.load(f)
    except (OSError, ValueError, TypeError):
        return {}
    if not isinstance(adat, dict) or adat.get('verzio') != ZOLD_VERZIO or not isinstance(adat.get('lepesek'), dict):
        return {}
    return {k: v for k, v in adat['lepesek'].items() if (k in LEPES_AZON or k in (F251_KULCS, NAGY_KULCS)) and isinstance(v, str)}


def zold_ment(ut, jegyzes):
    import json
    with open(ut, 'w', encoding='utf-8') as f:
        json.dump({'verzio': ZOLD_VERZIO, 'lepesek': jegyzes}, f, ensure_ascii=False, indent=1)


def valtozasok_git(honnan, fej):
    """`git diff --name-status` a két commit közt: [(státusz, útvonal)] vagy None, ha nem olvasható (pl. az akkori fej
    már nincs meg). Az átnevezésnél mindkét útvonal sorként, R státusszal áll (teljes kaput kér)."""
    rc, ki, _ = git('diff', '--name-status', '--no-renames', honnan, fej)
    if rc != 0:
        return None
    sorok = []
    for s in ki.splitlines():
        r = s.split('\t', 1)
        if len(r) == 2:
            sorok.append((r[0][:1], r[1]))
    return sorok


def lepesek_futtatasa(zold, fej, valtozasok_fn=valtozasok_git, lekepezes=None, alap=None):
    """Mely lépések futnak. `zold`: {lépés: fej-sha}. Visszaad: (futó lépések halmaza, {lépés: indok}). A lépés fut, ha nincs zöld jegyzése, ha a jegyzett fej
    és a mostani közti változás nem értékelhető (teljes kapu), vagy ha a változás érinti. Zöld jegyzés nélkül az `alap`
    (az ág merge-base-e az origin/main-nel, amelyet a main CI-je már igazolt) a viszonyítási pont; `alap=None`: minden lépés fut."""
    futo = {}
    cache = {}
    for l in LEPES_AZON:
        sha = zold.get(l)
        jegyzetlen = not sha
        if jegyzetlen:
            if not alap:
                futo[l] = 'nincs zöld jegyzés (első futás ezen az ágon)'
                continue
            sha = alap
        if sha == fej:
            continue
        if sha not in cache:
            vk = valtozasok_fn(sha, fej)
            cache[sha] = (None, 'a jegyzett fej (%s) és a mostani közti diff nem olvasható: teljes kapu' % sha[:8]) \
                if vk is None else erintett_lepesek(vk, lekepezes)
        erintett, ok = cache[sha]
        if erintett is None:
            futo[l] = ok
        elif l in erintett:
            futo[l] = ('nincs zöld jegyzés; az ág alapja (%s, origin/main) óta érintő fájl változott' if jegyzetlen
                       else 'a(z) %s óta érintő fájl változott') % sha[:8]
    return set(futo), futo


def git(*args):
    r = subprocess.run(['git'] + list(args), cwd=ROOT, capture_output=True, encoding='utf-8')
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def lemaradas_szama(alap_ref='origin/main'):
    """Hány commit van az `alap_ref`-ben, ami a HEAD-ben nincs (0: naprakész; nem állapítható meg: 0). Figyelmeztetés, nem HIBA."""
    rc, ki, _ = git('rev-list', '--count', 'HEAD..' + alap_ref)
    return int(ki) if rc == 0 and ki.isdigit() else 0


def python_hivasok(szoveg):
    """A workflow szövegéből a `python <eszkozok/...py> <argok>` hívások (megjegyzéssorok nélkül), soronként
    összevonva (a sorvégi `\\` folytatást egy sorrá)."""
    egy = re.sub(r'\\\s*\n\s*', ' ', megjegyzes_nelkul(szoveg))
    return re.findall(r'python\s+(eszkozok/[\w./-]+\.py)([^\n]*)', egy)


def megjegyzes_nelkul(szoveg):
    """A workflow szövege a teljes soros megjegyzések nélkül (a kikommentelt lépés nem számít lépésnek)."""
    ki = []
    for s in szoveg.splitlines():
        if s.lstrip().startswith('#'):
            continue
        m = re.search(r'\s#', s)   # sor végi megjegyzés (`run: # python ...`), ha az idézőjelek előtte párosak
        if m and s[:m.start()].count('"') % 2 == 0 and s[:m.start()].count("'") % 2 == 0:
            s = s[:m.start()]
        ki.append(s)
    return '\n'.join(ki)


def lepesek_szerint(szoveg):
    """A workflow lépései (`- name:` kezdetű blokkok), megjegyzéssorok nélkül; a fejléc nincs benne."""
    return re.split(r'(?m)^\s*- name:', megjegyzes_nelkul(szoveg))[1:]


def osztalykapu_egyezes(szoveg):
    """F276: a sablon-osztalykapu workflow és a push_elott.py osztálykapu-lépései egyezése (a hibák listája): ugyanazok a szkriptek, a
    hívások szövege szó szerint, a kötelező `--alap` argumentum, és a lépés tényleg bukhat (nincs `continue-on-error`, nincs `|| true`)."""
    hivasok = python_hivasok(szoveg)
    egy_szoveg = re.sub(r'\s+', ' ', megjegyzes_nelkul(szoveg))
    vart = {h.split()[0] for h in OSZTALYKAPU_HIVASOK}
    hibak = []
    for sz in sorted({h[0] for h in hivasok} - vart):
        hibak.append('a sablon-osztalykapu workflow-ban van, a push_elott.py osztálykapu-lépésein nincs: %s' % sz)
    for sz in sorted(vart - {h[0] for h in hivasok}):
        hibak.append('a push_elott.py osztálykapu-lépésén van, a sablon-osztalykapu workflow-ban nincs: %s' % sz)
    for h in OSZTALYKAPU_HIVASOK:
        if 'python ' + h not in egy_szoveg:
            hibak.append('a sablon-osztalykapu workflow-ban a hívás szövege eltér: python %s' % h)
    # a sima `--kapu` hívás külön lépés kell legyen (a `--kapu --alap` sor szövege tartalmazza, de feltételes: nem helyettesíti)
    if not any(sz == 'eszkozok/sablon_osztalykapu.py' and '--kapu' in a and '--alap' not in a for sz, a in hivasok):
        hibak.append('a sablon-osztalykapu workflow-ban hiányzik a feltétel nélküli python eszkozok/sablon_osztalykapu.py --kapu lépés')
    for sz, kotelezo in sorted(OSZTALYKAPU_ARGUMENTUMOK.items()):
        argok = ' '.join(a for s_, a in hivasok if s_ == sz)
        for k in kotelezo:
            if not re.search(r'(?<![\w-])' + re.escape(k) + r'(?![\w-])', argok):
                hibak.append('a sablon-osztalykapu workflow-ban a(z) %s hívásából hiányzik: %s' % (sz, k))
    if re.search(r'continue-on-error:\s*true', megjegyzes_nelkul(szoveg)):
        hibak.append('a sablon-osztalykapu workflow bukó lépése nem bukhat (continue-on-error: true)')
    for sz, a in hivasok:
        if re.search(r'\|\|\s*(true|:|exit\s+0)(?!\w)', a):
            hibak.append('a sablon-osztalykapu workflow-ban a hívás kilépési kódja elnémítva (|| true): python %s' % sz)
    return hibak


def ci_egyezes(szoveg=None, osztaly_szoveg=None):
    """A lépéslista és a workflow egyezése (szoveg: a workflow szövege; alap: a fájl). Visszaadja a hibák listáját.
    F276: a sablon-osztalykapu workflow-t is egyezteti (`osztaly_szoveg`; a fájlból olvasva, ha a `szoveg` is a fájlból jön)."""
    if szoveg is None:
        try:
            with open(WORKFLOW, encoding='utf-8') as f:
                szoveg = f.read()
        except OSError as exc:
            return ['a workflow nem olvasható: %s' % exc]
        if osztaly_szoveg is None:
            try:
                with open(OSZTALYKAPU_WORKFLOW, encoding='utf-8') as f:
                    osztaly_szoveg = f.read()
            except OSError as exc:
                return ['a sablon-osztalykapu workflow nem olvasható: %s' % exc]
    hivasok = python_hivasok(szoveg)
    ci_szkriptek = {h[0] for h in hivasok}
    egy_szoveg = re.sub(r'\s+', ' ', megjegyzes_nelkul(szoveg))
    hibak = []
    var = set(DINAMIKUS_SZKRIPTEK) | {s.split()[0] for s in STATIKUS_HIVASOK} | set(EGYEZES_KIVETEL)
    var.add('eszkozok/push_elott.py')
    for sz in sorted(ci_szkriptek - var):
        hibak.append('a workflow-ban van, a push_elott.py lépéslistáján nincs: %s' % sz)
    for sz in sorted((set(DINAMIKUS_SZKRIPTEK) | {s.split()[0] for s in STATIKUS_HIVASOK}) - ci_szkriptek):
        hibak.append('a push_elott.py lépéslistáján van, a workflow-ban nincs: %s' % sz)
    for h in STATIKUS_HIVASOK:
        if 'python ' + h not in egy_szoveg:
            hibak.append('a workflow-ban a hívás szövege eltér: python %s' % h)
    # a futási adattól függő hívások kötelező argumentumai (a hívásaik valamelyikében)
    for sz, kotelezo in sorted(DINAMIKUS_ARGUMENTUMOK.items()):
        argok = ' '.join(a for s_, a in hivasok if s_ == sz)
        for k in kotelezo:
            if not re.search(r'(?<![\w-])' + re.escape(k) + r'(?![\w-])', argok):
                hibak.append('a workflow-ban a(z) %s hívásából hiányzik: %s' % (sz, k))
    # az egyezés-lépés: megjegyzés nélküli szövegben szerepel (a kikommentelt nem számít)
    if not any(sz == 'eszkozok/push_elott.py' and '--ci-egyezes' in a for sz, a in hivasok):
        hibak.append('a workflow-ban nincs egyezés-lépés: python %s' % EGYEZES_PARANCS)
    # a bukó lépés tényleg bukhat
    for lepes in lepesek_szerint(szoveg):
        bukok = [sz for sz, _ in python_hivasok(lepes) if sz not in EGYEZES_KIVETEL]
        if not bukok:
            continue
        nev = lepes.split('\n', 1)[0].strip()
        if re.search(r'continue-on-error:\s*true', lepes):
            hibak.append('a bukó lépés nem bukhat (continue-on-error: true): %s' % nev)
        for sz, a in python_hivasok(lepes):
            if sz not in EGYEZES_KIVETEL and re.search(r'\|\|\s*(true|:|exit\s+0)(?!\w)', a):
                hibak.append('a hívás kilépési kódja elnémítva (|| true): python %s' % sz)
        sorok = lepes.splitlines()
        for kv in sorted(set(re.findall(r'(?m)^\s*(\w+)=\$\?\s*$', lepes))):
            minta = r'\$\{?%s\}?(?!\w)' % re.escape(kv)
            if not any(re.search(minta, s) for s in sorok if not re.match(r'\s*%s=' % re.escape(kv), s)):
                hibak.append('a kilépési kód nem szerepel a feltételben (%s): %s' % (kv, nev))
    # az összegző lépés feltételében mindhárom kilépési kód szerepel
    felt = '\n'.join(s for s in megjegyzes_nelkul(szoveg).splitlines() if s.lstrip().startswith('if ['))
    for kv in ('E2E16_KILEPES', 'E1_KILEPES', 'TESZT_KILEPES'):
        if not re.search(r'\$%s' % kv, felt):
            hibak.append('a bukás-lépés feltételében hiányzik: %s' % kv)
    if osztaly_szoveg is not None:
        hibak.extend(osztalykapu_egyezes(osztaly_szoveg))
    return hibak


TMP_KONYVTAR = None   # a lépések ideiglenes könyvtára (a main() állítja be)


def ideiglenes_konyvtar():
    """A futás saját, jelölt ideiglenes könyvtára; a helyet az `eszkozok/ideiglenes_hely.py` dönti el (a szabály és a mérés ott)."""
    return ideiglenes_hely.sajat_konyvtar(ideiglenes_hely.kis_hely())


def nagy_ideiglenes(tmp, mappak=None):
    """A C:-s ideiglenes mappák nagy elemei (repóklón, munkafa): (a saját futásé: HIBA-sorok, a más folyamatéi: FIGYELEM-sorok)."""
    sajat, mas = [], []
    if os.name != 'nt':
        return sajat, mas
    for mappa in mappak or ideiglenes_hely.MAPPAK:
        if not os.path.isdir(mappa):
            continue
        sajat_nev = None
        try:
            elemek = dict(ideiglenes_hely.felmer_tarazva(mappa))
        except OSError as exc:
            print('FIGYELEM ideiglenes hely: %s nem listázható, a nagy elemek nem ellenőrizhetők (%s).' % (mappa, exc))
            elemek = {}
        if os.path.normcase(os.path.dirname(os.path.abspath(tmp))) == os.path.normcase(os.path.abspath(mappa)):
            sajat_nev = os.path.basename(tmp)
            try:
                elemek[sajat_nev] = ideiglenes_hely.elem_adat(tmp)[0]   # a sajátot frissen mérjük
            except OSError as exc:
                print('FIGYELEM ideiglenes hely: a futás könyvtárát egy lépés törölte (%s).' % exc)
        for nev, meret in ideiglenes_hely.nagy_elemek(elemek):
            (sajat if nev == sajat_nev else mas).append(ideiglenes_hely.nagy_uzenet(mappa, nev, meret))
    return sajat, mas


def nagy_ellenorzes(fut, lepes_eredmeny, tmp, mappak=None):
    """A nagy elemek kiírása a zöld jegyzés ELŐTT; igaz, ha a saját futás könyvtára nagy. Ez HIBA, és a futás egyik lépése sem lehet
    zöld (nem tudni, melyik hagyta ott)."""
    sajat, mas = nagy_ideiglenes(tmp, mappak)
    for u in sajat:
        print('HIBA     ideiglenes hely: %s' % u)
        fut.hibas.append(('ideiglenes hely', 1))
    if sajat:
        for l in lepes_eredmeny:
            lepes_eredmeny[l] = False
    for u in mas:
        print('FIGYELEM ideiglenes hely (más folyamaté): %s' % u)
    return bool(sajat)


def nagy_adossag(zold, futo, indokok):
    """Ha egy korábbi futás nagy elemet hagyott (NAGY_KULCS a jegyzésben), a részleges módban is minden lépés fut: a zöld jegyzés hiánya
    nem elég, mert a diff által nem érintett lépést a részleges mód az ág alapján kihagyná."""
    if NAGY_KULCS not in zold:
        return futo, indokok
    ok = 'a(z) %s fejen a kapu könyvtárában nagy elem maradt: minden lépés fut' % zold[NAGY_KULCS][:8]
    return set(LEPES_AZON), {l: indokok.get(l, ok) for l in LEPES_AZON}


class Futas:
    def __init__(self, szuro=None):
        self.szuro = szuro
        self.hibas = []   # (lépés, kilépési kód)
        self.hiba_sorok = []

    def lepes(self, nev, argv, stdin_szoveg=None, fajlba=None):
        """Egy lépés: stdout+stderr összegyűjtve. Kiírja az állapotot; HIBA esetén a HIBA-sorokat, vagy a kimenet végét."""
        if self.szuro and self.szuro not in nev:
            return 0, ''
        env = dict(os.environ, PYTHONIOENCODING='utf-8')
        if TMP_KONYVTAR:
            env.update(TEMP=TMP_KONYVTAR, TMP=TMP_KONYVTAR, TMPDIR=TMP_KONYVTAR)
        t0 = time.time()
        r = subprocess.run(argv, cwd=ROOT, capture_output=True, encoding='utf-8', errors='replace',
                           input=stdin_szoveg, env=env)
        felirat = '%s [%d mp]' % (nev, time.time() - t0)
        kimenet = (r.stdout or '') + (('\n' + r.stderr) if r.stderr else '')
        if fajlba:
            with open(fajlba, 'w', encoding='utf-8') as f:
                f.write(r.stdout or '')
        if r.returncode == 0:
            print('RENDBEN  %s' % felirat)
        else:
            print('HIBA     %s (kilépési kód: %d)' % (felirat, r.returncode))
            self.hibas.append((nev, r.returncode))
            sorok = kimenet.splitlines()
            hiba = [s for s in sorok if 'HIBA' in s or 'SÉRTÉS' in s or 'FAIL' in s or 'Error' in s or 'Traceback' in s]
            minta = hiba if hiba else sorok[-25:]
            for s in minta[:80]:
                print('   ' + s)
            if len(minta) > 80:
                print('   ... és további %d sor' % (len(minta) - 80))
            self.hiba_sorok.extend(hiba)
        return r.returncode, kimenet


def helyszam_parancs(fajlok, alap, fej, gyors, alap_ref, gyoker=ROOT):
    """F282/E1: a helyszám-kapu parancsa, vagy None, ha nem fut. Nem fut a gyors próbában, és nem fut, ha a diff a lapot nem érinti
    (`lapgen_teszt_kell`, mint az F251). Futáskor maga generálja a lapokat a munkafa saját könyvtárába (`--general --lapok <könyvtár>`)."""
    if gyors or not lapgen_teszt_kell(fajlok, gyoker, alap, fej):
        return None
    import lapgen_helyszam
    return [PY, 'eszkozok/lapgen_helyszam.py', '--general', '--lapok', lapgen_helyszam.munkafa_kimenet(gyoker), '--kapu',
            '--alap-ref', alap_ref]


LAPGEN_VPS_UZENET = (
    'push_elott: MEGÁLL: ez a diff a lapgen-tesztsort is futtatná (F251: 3–4 GB, egy mag, kb. 18 perc), a helyi gépen pedig a lapgen-futás\n'
    'nem megy (két gép: `MUNKAMENET.md` „Két gép”). Futtasd a VPS-en: pushold az ágat, majd\n'
    '  ssh biblialex-vps\n'
    '  cd /home/biblialex/Bible-Study && git fetch origin && git checkout <ág> && git pull --ff-only\n'
    '  ~/Bible-Study/.venv/bin/python eszkozok/push_elott.py\n'
    'Ha szándékosan mégis helyben (az integrátor szavára): --helyi-lapgen.')


def lapgen_helyben_megall(fajlok, args, os_nev=None, alap=None, fej='HEAD'):
    """A lapgen-tesztsort futtató teljes vagy részleges kapu a helyi (Windows-) gépen nem indul, hanem a VPS-re utal (a szerkesztő,
    2026-12-05); a gyors próba nem futtatja a tesztsort, a `--helyi-lapgen` felülírja. Igaz: meg kell állni."""
    if (os.name if os_nev is None else os_nev) != 'nt' or getattr(args, 'helyi_lapgen', False) or args.gyors:
        return False
    if args.lepes and args.lepes not in 'F251 lapgen-tesztsor: nincs új bukás (lapgen_teszt_kapu.py --futtat)':
        return False
    return f251_kell(fajlok, args, alap, fej)


def main():
    ap = argparse.ArgumentParser(description='F216: a CI bukó lépései helyben, push előtt.')
    ap.add_argument('--alap', default=None, help='a diff alapja (alap: git merge-base origin/main HEAD)')
    ap.add_argument('--pr-cim', default=None, help='a PR címe (E16); alap: a nyitott PR címe, ha a gh elérhető')
    ap.add_argument('--lepes', default=None, help='csak a nevében ezt a szöveget tartalmazó lépések futnak (a teljes futás a kapu)')
    ap.add_argument('--reszleges', action='store_true',
                    help='F223: csak az érintett lépések futnak (l. a modul leírását); ismeretlen fájlnál a teljes kapu')
    ap.add_argument('--teljes', action='store_true',
                    help='F276: a csak dokumentumot érintő PR-on is a teljes kapu fusson (alapból a gyors próba; a teljes kaput a CI adja)')
    ap.add_argument('--gyors', action='store_true',
                    help='munka közbeni gyors próba (l. a modul leírását); nem push előtti kapu')
    ap.add_argument('--helyi-lapgen', action='store_true',
                    help='a lapgen-tesztsort a helyi (Windows-) gépen is futtatja (alapból megáll, és a VPS-re utal)')
    ap.add_argument('--ci-egyezes', action='store_true', help='csak a lépéslista és a workflow egyezését ellenőrzi')
    ap.add_argument('--fej-kotes-nelkul', action='store_true',
                    help='a gép sorában a jegy nem köti magát a munkakönyvtár HEAD-jéhez (különben elmozdult fejnél kilép: kód 4)')
    args = ap.parse_args()
    if args.fej_kotes_nelkul:
        os.environ['PARDES_SOR_FEJ_KOTES_NELKUL'] = '1'

    if args.ci_egyezes:
        hibak = ci_egyezes()
        for h in hibak:
            print('HIBA: ' + h)
        if hibak:
            return 1
        print('RENDBEN: a push_elott.py lépéslistája és a workflow egyezik.')
        return 0
    import gepsor
    try:
        return sorban(args)
    except gepsor.ElavultFej as exc:
        print(str(exc), file=sys.stderr)
        return gepsor.ELAVULT_FEJ_KOD


def db_friss_kapu():
    """F241 DB-FRISS-OR: a közös olvasó-adatbázis sémája a gép sora ELŐTT és a nehéz lépések (lapgen-tesztsor) előtt, csak a teljes kapuban
    (ahol a `teszt_tervor.py` is fut). 0: rendben vagy nem mérhető (nincs `PARDES_DB`); 1: a DB elavult; 2: a DB nem olvasható. Nem 0: a kapu megáll."""
    if not os.environ.get('PARDES_DB'):
        return 0
    r = subprocess.run([PY, 'eszkozok/db_friss_or.py'], cwd=ROOT, capture_output=True, encoding='utf-8', errors='replace',
                       env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    print((r.stdout or '') + (r.stderr or ''), end='')
    if r.returncode != 0:
        print('push_elott: MEGÁLL: %s; a sorba állás és a hosszú lépések nem indultak (eszkozok/db_friss_or.py).'
              % ('a DB elavult' if r.returncode == 1 else 'a DB-frissesség nem mérhető'))
    return r.returncode


def sorban(args):
    """A teljes kapu a gép közös sorában (`gepsor.py`); a részleges és a `--lepes` futás csak a lapot generáló lépéseknél áll sorba
    (`lap_sor`). A sorban állás a gyerekfolyamatokra öröklődik (`PARDES_SOR_TARTVA`), így a lépések nem állnak be újra."""
    if args.gyors and (args.reszleges or args.lepes):
        print('HIBA: a --gyors nem kombinálható a --reszleges / --lepes kapcsolóval.', file=sys.stderr)
        return 2
    if args.reszleges or args.lepes or args.gyors:
        return kapu(args)
    rc, alap, _ = git('merge-base', args.alap or 'origin/main', 'HEAD')
    valt_git = valtozasok_git(alap, 'HEAD') if rc == 0 else None
    if rc == 0 and not getattr(args, 'teljes', False) and not args.alap and csak_dokumentum_pr(
            valt_git, lambda v: dokumentum_diff(v, alap=alap)):
        print('push_elott: a PR teljes diffje csak dokumentum (naplok/, gyökér-*.md, dontesek/uj/, nyitott/uj/): gyors próba a teljes kapu helyett '
              '(F276); a teljes kaput a CI adja, a merge zöld CI-hez kötött. Kényszerítés: --teljes.')
        args.gyors = True
        args.dok_pr = True
        return kapu(args)
    dok, ok = dokumentum_diff(valt_git, alap=alap if rc == 0 else None)
    if dok:
        print('push_elott: csak dokumentum-diff (%s): a teljes kapu a gép sora nélkül fut, lapot nem generál (F252).' % ok)
        return kapu(args)
    import gepsor
    rc_d, valt, _ = git('diff', '--name-only', alap, 'HEAD')
    # kizárólagos (gépenként egy ilyen), ha a kapu lefuttatja a lapgen-tesztsort (F251); a diff hibájánál az óvatosabb irány
    ag_alap = alap if rc == 0 else None
    kizarolagos = True if rc_d != 0 else lapgen_teszt_kell([x for x in valt.splitlines() if x], alap=ag_alap)
    if rc_d == 0 and lapgen_helyben_megall([x for x in valt.splitlines() if x], args, alap=ag_alap):
        print(LAPGEN_VPS_UZENET)
        return 3
    rc_db = db_friss_kapu()
    if rc_db != 0:
        return rc_db
    with gepsor.Sor('push_elott.py teljes kapu (%s)' % ROOT, kizarolagos=kizarolagos):
        return kapu(args)


def lap_sor(nev, kizarolagos=False):
    """A lapot generáló lépés sora (a teljes kapuban már sorban áll: akkor nem csinál semmit). A lapgen-tesztsor `kizarolagos`."""
    import gepsor
    return gepsor.Sor('push_elott.py: %s (%s)' % (nev, ROOT), kizarolagos=kizarolagos, fej_kotes=False)   # DT-F296: a futás közbeni fejmozdulás a futót nem szakítja meg; a zöld jegyzés előtti fej-őr védi


def zold_jegyez(zold, lepes_eredmeny, fej, ma_fej_git):
    """A zöld jegyzés frissítése a kapu végén (F223). DT-F296: ha a fej futás közben elmozdult (`ma_fej_git`: a `git('rev-parse', 'HEAD')`
    eredménye), a kapu nem szakad meg, de nem jegyez (a zöld a mozdulás előtti fejhez tartozna), és egy sort ír. Visszaad: jegyzett-e."""
    rc_fej, ma_fej, _ = ma_fej_git
    if rc_fej == 0 and ma_fej and ma_fej != fej:
        print('a fej futás közben elmozdult: %s → %s; zöld jegyzés nem történt' % (fej[:9], ma_fej[:9]))
        return False
    for l, ok in lepes_eredmeny.items():
        if ok:
            zold[l] = fej
        else:
            zold.pop(l, None)
    return True


GENERALT_KEP = None   # F217: a munkapéldány generált fájljainak eredeti állapota (a `_kapu_futas` tölti)


def kapu(args):
    """A kapu futása; a generált fájlok a futás végén, hibával megszakadt futásnál is visszaállnak (F217)."""
    global GENERALT_KEP
    GENERALT_KEP = None
    try:
        return _kapu_futas(args)
    finally:
        if GENERALT_KEP is not None:
            import generalt_nezetek
            generalt_nezetek.visszaallit(GENERALT_KEP, ROOT)


def _kapu_futas(args):

    rc, fej, _ = git('rev-parse', 'HEAD')
    if rc != 0:
        print('HIBA: nem git-munkakönyvtár.', file=sys.stderr)
        return 2
    rc_fetch, _, _ = git('fetch', '-q', 'origin', 'main')
    if rc_fetch != 0:
        print('FIGYELEM: az origin/main nem frissíthető (git fetch); a helyi origin/main elavult lehet, az E56 (lapszintű '
              'hibaszám) növekedés-összevetése és a merge-base ehhez a helyi állapothoz mér.')
    alap_ref = args.alap or 'origin/main'
    rc, alap, hiba = git('merge-base', alap_ref, 'HEAD')
    if rc != 0:
        print('HIBA: a merge-base nem állapítható meg (%s): %s' % (alap_ref, hiba), file=sys.stderr)
        return 2
    lemaradas = lemaradas_szama(alap_ref)
    if lemaradas:
        print('FIGYELEM: az ág %d committal le van maradva az %s-hez képest; a CI a PR és a main összefésült fáján fut '
              '(refs/pull/N/merge), a kapu az ág saját fején. Fésüld be a main-t (merge vagy rebase), és futtasd újra.'
              % (lemaradas, alap_ref))
    rc, nem_commitolt, _ = git('status', '--porcelain')
    if nem_commitolt:
        print('FIGYELEM: nem commitolt változás van; a CI csak a commitokat látja (alap..HEAD), a kapu is azokat.')
    rc, valtozott, _ = git('diff', '--name-only', alap, fej)
    fajlok = [s for s in valtozott.splitlines() if s]
    rc, uzenetek, _ = git('log', '--format=%B', '%s..%s' % (alap, fej))
    pr_cim = args.pr_cim
    if pr_cim is None:
        pr_cim = ''
        try:
            r = subprocess.run(['gh', 'pr', 'view', '--json', 'title', '-q', '.title'], cwd=ROOT,
                               capture_output=True, encoding='utf-8', timeout=30)
            if r.returncode == 0:
                pr_cim = r.stdout.strip()
        except (OSError, subprocess.SubprocessError):
            pass
    print('push_elott: alap %s, fej %s, %d változott fájl, PR-cím: %s' % (alap[:8], fej[:8], len(fajlok), pr_cim or '(nincs)'))
    if not pr_cim:
        try:
            from ellenorzes.szabalyok import e16_ellenorzo_onmodositas
            if e16_ellenorzo_onmodositas(fajlok, ''):
                print('FIGYELEM (E16): a diff érinti az ellenőrzőt, és még nincs nyitott PR: a leendő PR címe „[ELLENŐRZŐ]” előtaggal kezdődjön '
                      '(`gh pr create --title "[ELLENŐRZŐ] …"`; kapu: eszkozok/pr_cim_or.py).')
        except Exception:
            pass
    if lapgen_helyben_megall(fajlok, args, alap=alap, fej=fej):
        print(LAPGEN_VPS_UZENET)
        return 3
    gyors_ut = None
    ag_alap = alap  # F243.8: a kis kapuk (K4 csomag) mindig az ág alapjától mérnek, a --gyors pontjától nem
    if args.gyors:
        pont, gyors_ut = gyors_pont_alapja(fej, alap)
        if pont == fej:
            print('push_elott --gyors: a fej (%s) az utolsó zöld gyors próba óta nem változott; nincs mit futtatni.' % fej[:8])
            return 0
        if pont:
            alap = pont
            rc, valtozott, _ = git('diff', '--name-only', alap, fej)
            fajlok = [s for s in valtozott.splitlines() if s]
            rc, uzenetek, _ = git('log', '--format=%B', '%s..%s' % (alap, fej))
        print('push_elott --gyors: GYORS PRÓBA, nem push előtti kapu; a változás %s óta (%s): %d fájl'
              % (alap[:8], 'az utolsó zöld gyors próba' if pont else 'az ág alapja', len(fajlok)))

    fut = Futas(args.lepes)
    global TMP_KONYVTAR
    ideiglenes_hely.takarit()
    tmp = TMP_KONYVTAR = ideiglenes_konyvtar()

    # F223: mely kihagyható lépések futnak (teljes mód: mind)
    zold_ut = zold_utvonal()
    zold = zold_beolvas(zold_ut) if zold_ut else {}
    futo = set(LEPES_AZON)
    # (Az F291 -- a teljes kapu szűkítése a részleges mód leképezésével -- a független ellenőrzésen nem állt meg: a leképezés
    # több lépés valódi bemenetét nem fedte (az E18 és az osztálykapu adattáblái, a naplók), ezért a teljes kapu minden
    # kihagyható lépést futtat; F241-D35.)
    if args.gyors:
        futo = gyors_lepesek(fajlok) | {L_TESZT_SZABALY, L_TESZT_KAPU}   # a tesztfájlok egyenként szűrve (gyors_tesztek)
        teszt_szuro = set(gyors_tesztek(fajlok))
        print('push_elott --gyors: lépések: %s; tesztek: %s' % (
            ', '.join(l for l in LEPES_AZON if l in futo - {L_TESZT_SZABALY, L_TESZT_KAPU}) or '-',
            ', '.join(os.path.basename(t) for t in STATIKUS_TESZTEK if t in teszt_szuro) or '-'))
    if args.reszleges:
        futo, indokok = lepesek_futtatasa(zold, fej, alap=ag_alap if not args.alap else None)
        futo, indokok = nagy_adossag(zold, futo, indokok)
        if futo:
            print('push_elott: részleges mód, futó lépések: %s' % ', '.join(l for l in LEPES_AZON if l in futo))
            for l in LEPES_AZON:
                if l in futo:
                    print('  %s: %s' % (l, indokok[l]))
        kihagyott = [l for l in LEPES_AZON if l not in futo]
        if kihagyott:
            print('push_elott: kihagyva (nem érinti a változás): %s' % ', '.join(kihagyott))
    lepes_eredmeny = {}   # lépés-azonosító -> True, ha minden alépése futott és rendben volt

    def kihagyhato(azon, nev, argv, **kw):
        """A kihagyható lépés egy alépése: ha az azonosító nem futó, kihagyva; különben fut, és az eredmény a jegyzéshez gyűlik."""
        if azon not in futo:
            return 0, ''
        rc, ki = fut.lepes(nev, argv, **kw)
        if not (args.lepes and args.lepes not in nev):
            lepes_eredmeny[azon] = lepes_eredmeny.get(azon, True) and rc == 0
        return rc, ki

    # 0. a lépéslista egyezik a workflow-val
    for h in ci_egyezes():
        print('HIBA     CI-egyezés: %s' % h)
        fut.hibas.append(('CI-egyezés', 1))
        fut.hiba_sorok.append(h)

    # 0a. F244: a mar kiosztott helyorzo gepi atirasa az agon (a tabla: adat/szamkiosztas_naplo.tsv). Atirja a munkafaban a
    # hozzaadott sorokat es jelenti, mit irt at; HIBA (1), amig az atiras nincs commitolva. A CI megfeleloje az E26 (a hivatkozast
    # megbuktatja, uzenete megnevezi a veglegest es ezt a parancsot): ez a javito lepes helyi, a workflow-ban nincs parja.
    fut.lepes('F244 helyőrző-átírás (helyorzo_atiras.py --ir)', [
        PY, 'eszkozok/helyorzo_atiras.py', '--ir', '--alap', ag_alap, '--fej', fej, '--tabla-ref', alap_ref])

    # 0b. F217: a generált nézetek ideiglenes újragenerálása (mint a CI-ben): a lemezt olvasó kapuk a friss nézeten
    # futnak. A munkapéldány generált fájljai a futás végén visszaállnak (a PR nem commitol generált nézetet).
    sys.path.insert(0, os.path.join(ROOT, 'eszkozok'))
    import generalt_nezetek
    global GENERALT_KEP
    GENERALT_KEP = generalt_nezetek.pillanatkep(ROOT)
    _, modositott, _ = git('diff', '--name-only', '--diff-filter=M', alap, fej)
    modositott_fajl = os.path.join(tmp, 'pr_modositott.txt')
    with open(modositott_fajl, 'w', encoding='utf-8') as f:
        f.write(modositott + '\n')
    dok_diff = False if args.gyors else dokumentum_diff(valtozasok_git(alap, fej), alap=alap, fej=fej)[0]
    lap_kell, lap_idk = lap_erintes(fajlok, alap=alap, fej=fej) if args.gyors else ((False, []) if dok_diff else (True, None))
    if not lap_kell:
        print('KIHAGYVA F217 generált nézetek (%s: a diff nem érinti a generátort és a lap bemenetét)'
              % ('gyors próba' if args.gyors else 'csak dokumentum-diff, F252'))
    else:
        id_arg = [x for i in (lap_idk or []) for x in ('--id', i)]
        with lap_sor('F217 generált nézetek'):
            rc_gen, ki_gen = fut.lepes('F217 generált nézetek (generalt_nezetek.py --ir%s)' % (' ' + ' '.join(id_arg) if id_arg else ''), [
                PY, 'eszkozok/generalt_nezetek.py', '--ir', '--jelentes', os.path.join(tmp, 'generalt_jelentes.md'),
                '--pr-modositott', modositott_fajl] + id_arg)

    # 1. E2-E39 (mindig fut: diff-hatókörű szabályok; az E35/E28 maguk is csak az érintő fájlokra)
    uzenet_fajl = os.path.join(tmp, 'commit_uzenetek.txt')
    with open(uzenet_fajl, 'w', encoding='utf-8') as f:
        f.write(uzenetek + '\n')
    if fajlok:
        # gyors próbában a sor csak akkor kell, ha a diff a lapot érinti (különben az E28 nem generál lapot; a gyors próba ne várjon órákig)
        with (lap_sor('E2-E39') if lap_kell else contextlib.nullcontext()):
            fut.lepes('E2-E39 (futtat.py)', [
                PY, 'eszkozok/ellenorzes/futtat.py', '--valtozott'] + fajlok + [
                '--diff-alap', alap, '--diff-fej', fej, '--pr-cim', pr_cim, '--esemeny', 'pull_request',
                '--commit-uzenet-fajl', uzenet_fajl, '--minta', MINTA])
    else:
        print('RENDBEN  E2-E39 (nincs változott fájl)')
    if args.lepes:
        print('FIGYELEM: részleges futás (--lepes %s); a push előtti kapu a teljes futás.' % args.lepes)

    # 1/b. az új lapgenerátor regressziós mércéjének hash-őre (F218a; mindig fut, maga dönti el, érinti-e a változás)
    lista_fajl = os.path.join(tmp, 'valtozott_fajlok.txt')
    with open(lista_fajl, 'w', encoding='utf-8') as f:
        f.write('\n'.join(fajlok) + '\n')
    fut.lepes('F218 mérce hash-őr (hash_or_kapu.py)', [PY, 'eszkozok/lapgen/hash_or_kapu.py', '--valtozott-lista', lista_fajl,
                                                  '--alap', alap_ref])

    # 1/c. F243: a négy kis kapu a diffen (csv/UTF-8 wrapper, `generalt_proba/` törlése, csomag; a szint jelzés) és a
    # `CLAUDE.md` méretkapuja (mindig fut, gyors)
    fut.lepes('F243 kis kapuk (kis_kapuk.py)', [PY, 'eszkozok/ellenorzes/kis_kapuk.py', '--alap', ag_alap, '--fej', fej])
    fut.lepes('F243 CLAUDE.md méretkapu (indulo_teher.py --kapu)', [PY, 'eszkozok/indulo_teher.py', '--kapu'])
    fut.lepes('F241-KI26.1 javítóréteg-kapu (folt_kapu.py --javitoreteg)', [PY, 'eszkozok/folt_kapu.py', '--javitoreteg'])
    fut.lepes('F241-KU6.1 döntéshivatkozás-kapu (teszt_ok_hivatkozas.py --ci)', [PY, 'eszkozok/teszt_ok_hivatkozas.py', '--ci'])
    # F245: az ismert helyi bukások listája csak csökkenhet (új sor csak a main-en mért bukással; mindig fut, gyors)
    fut.lepes('F245 ismert helyi bukások listája (ismert_helyi_kapu.py --kapu)', [PY, 'eszkozok/ismert_helyi_kapu.py', '--kapu', '--alap', ag_alap])
    # F251: a lapgen ismert bukásainak listája csak a main-en mért bukással bővülhet (mindig fut, gyors)
    fut.lepes('F251 lapgen ismert bukások listája (lapgen_teszt_kapu.py --kapu)', [PY, 'eszkozok/lapgen_teszt_kapu.py', '--kapu', '--alap', ag_alap])

    # 2. E1
    rc, study = kihagyhato(L_E1, 'E1 szűrés (study_fajlok_szurese.py)',
                           [PY, 'eszkozok/ellenorzes/study_fajlok_szurese.py'], stdin_szoveg='\n'.join(fajlok) + '\n')
    study_args = []
    if rc == 0:
        for sor in study.splitlines():
            if sor.strip():
                study_args += ['--study', sor.strip()]
    kihagyhato(L_E1, 'E1 (ellenoriz.py)', [PY, 'eszkozok/ellenoriz.py'] + study_args + ['--md', os.path.join(tmp, 'e1_jelentes.md')])

    # 3. E38-E39 gyökérok-kapuk
    kihagyhato(L_GYOKEROK, 'E39 követelménylista-kapu', [PY, 'eszkozok/ellenorzes/kovetelmeny_kapu.py', 'HAMART-001', '--szigoru'])
    kihagyhato(L_GYOKEROK, 'E38 állítás-adat kapu', [PY, 'eszkozok/ellenorzes/allitas_adat.py', '--minden', '--szigoru'])

    # 4. szabály-tesztek
    for t in STATIKUS_TESZTEK[:2]:
        if args.gyors and t not in teszt_szuro:
            continue
        kihagyhato(L_TESZT_SZABALY, 'teszt: ' + t, [PY, t])
    kihagyhato(L_TESZT_KINYER, 'teszt: eszkozok/visszhang/tanu_kinyer.py ellenoriz', [PY, 'eszkozok/visszhang/tanu_kinyer.py', 'ellenoriz'])
    kihagyhato(L_TESZT_KINYER, 'teszt: eszkozok/szakirodalom_kinyer.py ellenoriz', [PY, 'eszkozok/szakirodalom_kinyer.py', 'ellenoriz'])
    for t in STATIKUS_TESZTEK[2:]:
        if args.gyors and t not in teszt_szuro:
            continue
        kihagyhato(L_TESZT_KAPU, 'teszt: ' + t, [PY, t])

    # 5. feladatkövetés (E18) és tesztjei
    kihagyhato(L_E18, 'E18 feladatok.py ellenoriz', [PY, 'eszkozok/feladatok.py', 'ellenoriz', '--pr-alap', alap])
    if not args.gyors or any(f in ('eszkozok/feladatok.py', 'eszkozok/teszt_feladatok.py') for f in fajlok):
        kihagyhato(L_E18, 'feladatok.py tesztek', [PY, 'eszkozok/teszt_feladatok.py'])

    # 5/b. F276: a sablontábla osztálykapuja (lapgenerálás nélkül, kb. 12 s): a tábla és az ismert-lista (az alaphoz képest csak fogyhat) és
    # a kapu tesztje. A CI-ben külön workflow (`.github/workflows/sablon_osztalykapu.yml`; a `--ci-egyezes` azt is egyezteti).
    kihagyhato(L_OSZTALY, 'F275 sablontábla osztálykapuja (sablon_osztalykapu.py --kapu)', [PY, 'eszkozok/sablon_osztalykapu.py', '--kapu'])
    kihagyhato(L_OSZTALY, 'F275 ismert-lista csak fogyhat (sablon_osztalykapu.py --kapu --alap)',
               [PY, 'eszkozok/sablon_osztalykapu.py', '--kapu', '--alap', ag_alap])
    kihagyhato(L_OSZTALY, 'F275 osztálykapu tesztjei (teszt_sablon_osztalykapu.py)', [PY, 'eszkozok/teszt_sablon_osztalykapu.py'])

    # 5/c. F282: a lapon látható, még élő hibahelyek száma laponként csak fogyhat (`lapgen_helyszam.py --general --kapu`). A lépés MAGA generálja a
    # három lapot egy munkafánként saját könyvtárba (`~/.pardes/helyszam/<munkafa>_<hash>`; a közös, akár napokkal régebbi
    # `~/.pardes/gyors_proba`-t nem méri), és azt méri a commitolt `adat/lapgen_helyszam.tsv`-hez (az alap merge-base-éhez); növekedés csak
    # `jóváhagyta: DT… (lap jóváhagyott száma: N)` jeggyel. CSAK akkor fut, ha a diff a lapot érinti (ugyanaz a feltétel, mint az F251
    # lapgen-tesztsoré: `lapgen_teszt_kell`; a teljes kapu ilyenkor már kizárólagos sorban áll), a gyors próbában KIHAGYVA. Saját feltétele
    # van, nem kihagyható lépés-azonosító. Csak helyi: a CI-ben nincs lap (a workflow-ba csak a teszt kerül: `teszt_lapgen_helyszam.py`).
    parancs = helyszam_parancs(fajlok, alap, fej, args.gyors, alap_ref)
    if parancs:
        with lap_sor('F282 helyszám-kapu'):
            fut.lepes('F282 élő hibahelyek száma laponként csak fogyhat (lapgen_helyszam.py --general --kapu)', parancs)
    else:
        print('KIHAGYVA F282 helyszám-kapu (%s)' % ('gyors próba: a lapgenerálás a teljes kapuban fut' if args.gyors else
                                                    'a diff nem érinti a lapot'))

    # 6. F232 (DT-F232a (b)): az olvasó tesztjei és mércéje helyben, a helyi `pardes.db`-n, ha az ág az olvasó kódját érinti.
    # A CI ezeket nem futtatja (nincs teszt-adatbázis; N-F232a: útvonal-szűrt CI a TSV-ből épített DB-n), ezért ez a kapu az
    # egyetlen védelem: piros olvasó-teszttel az ág nem jut át. Orkesztrátori döntés (2026-11-22): a kapu `--gyors` módban fut (a lassú
    # `teszt_szintek.py` és `teszt_arculat.py` nélkül: a 17–22 perces kapu minden olvasós pushnál akadály lenne); a teljes tesztsor a
    # menet saját futása a draft PR előtt. Egy elbukott tesztfájl egyszer újrafut (ingadozás-védelem, N-F232c).
    # Nem része a részleges módnak (L_* lépés-azonosító): a saját feltétele a teljes alap..fej diff.
    olvaso_fajlok = olvaso_erintett(fajlok)
    if args.gyors and (olvaso_fajlok or fuggo_tesztek(fajlok)):
        print('KIHAGYVA olvasó-tesztek (gyors próba; az olvasó kódja vagy egy teszt bemenete változott: a teljes kapu futtatja)')
    elif olvaso_fajlok:
        print('push_elott: az olvasó kódja változott (%d fájl, pl. %s): az olvasó gyors tesztjei futnak a helyi pardes.db-n'
              % (len(olvaso_fajlok), olvaso_fajlok[0]))
        print('FIGYELEM: a lassú tesztek (teszt_szintek.py, teszt_arculat.py) a kapuban nem futnak; a teljes sor a menet saját futása '
              '(`python eszkozok/teszt_futtat.py`) a draft PR előtt (F232).')
        _, olv_ki, _ = olvaso_tesztek_futtatasa(fut, 'F232 olvasó-tesztek (teszt_futtat.py --gyors)',
                                                  [PY, 'eszkozok/teszt_futtat.py', '--gyors'])
        # A bekötés-összevetés: ami az alapon (merge-base) az olvasóban látszott (blokk, tábla, adatkészlet, nézetenként), az az ágon is látsszon.
        # Bukik (HIBA), ha valami eltűnt, feltételhez kötődött vagy másik fülre került; kivétel csak a `merce/bekotes_kivetel.tsv`-ben, indokkal.
        # Csak helyi (a CI-ben nincs adatbázis); a Windows-oldali Python futtatja, mert a git a munkafán itt olvasható.
        fut.lepes('olvasó bekötés-összevetés (bekotesi_leltar.py --osszevet)',
                  [PY, 'eszkozok/olvaso_szerver/bekotesi_leltar.py', '--osszevet', alap])
        for s in olv_ki.splitlines():
            if s.startswith('MÉRCE-ELTÉRÉS'):
                print('FIGYELEM ' + s)
        if any(s.startswith('MÉRCE-ELTÉRÉS') for s in olv_ki.splitlines()):
            print('FIGYELEM: az olvasói mérce eltér a mostani lapoktól: szándékos változásnál a mérce frissítése '
                  '(`teszt_olvasoi_merce.py --merce-frissit`) csak a felhasználó jóváhagyásával történhet, és a PR leírása hivatkozik rá '
                  '(jóváhagyás nélkül a mérce eltérése figyelmeztetés marad, a diffet a fenti MÉRCE-ELTÉRÉS sorok mutatják).')
    elif fuggo_tesztek(fajlok):
        # a lexikon-generátorra/lapra támaszkodó gyors teszt (pl. teszt_visszhang_kapu): csak ez fut (F232, ELLENOR_F232 1.)
        fuggo = fuggo_tesztek(fajlok)
        print('push_elott: az olvasó-tesztek közvetlen bemenete változott: %s' % ', '.join(fuggo))
        olvaso_tesztek_futtatasa(fut, 'F232 függő olvasó-tesztek (teszt_futtat.py --fajl)', [PY, 'eszkozok/teszt_futtat.py'] +
                                 [x for f in fuggo for x in ('--fajl', f[:-3])])
    if any(f.replace('\\', '/').startswith('eszkozok/olvaso_szerver/merce/') for f in fajlok):
        print('FIGYELEM: az olvasói mérce fájljai változtak (eszkozok/olvaso_szerver/merce/): a PR leírása hivatkozzon a felhasználó '
              'jóváhagyására (F232 2.2).')

    # 7. F251 (D48 2. kapu): a lapgen-tesztsorban nem lehet új bukás. Akkor fut, ha az ág a lapot érinti (a generátor kódja, tesztjei,
    # importált moduljai vagy a lap bemenete: `lap_erintes`), vagy a kapu maga változott (`lapgen_teszt_kell`); az alapvonal az
    # `adat/lapgen_ismert_bukasok.tsv`. A lapgen-futás (501 teszt, mérve kb. 18 perc, 3–4 GB) a gép sorában (a teljes kapuban már sorban
    # áll). Csak helyi: a CI-ben nincs lapgen-futás. A gyors próbában nem fut (a teljes kapu futtatja). A részleges módban is fut, zöld
    # jegyzés nélkül (a saját feltétele a teljes alap..fej diff), tehát ott is minden futáskor.
    # F276: a sablontábla puszta szövegváltozása nem kér tesztsort (`lapgen_teszt_kell`: a sablon-osztalykapu lépés fut helyette); a részleges
    # módban a sor csak az utolsó zöld tesztsor óta változott fájlokra fut (`f251_kell`, zöld jegyzés `F251`): egy dokumentum-commit nem indítja újra.
    f251 = f251_kell(fajlok, args, alap, fej, zold=zold)
    if args.gyors and lapgen_teszt_kell(fajlok, alap=alap, fej=fej):
        print('KIHAGYVA F251 lapgen-tesztsor (gyors próba; a lapot érintő diffnél a teljes kapu futtatja)')
    elif f251:
        with lap_sor('F251 lapgen-tesztsor', kizarolagos=True):
            rc_251, _ = fut.lepes('F251 lapgen-tesztsor: nincs új bukás (lapgen_teszt_kapu.py --futtat)',
                                  [PY, 'eszkozok/lapgen_teszt_kapu.py', '--futtat'])
        if not args.lepes:
            lepes_eredmeny[F251_KULCS] = rc_251 == 0
    elif args.reszleges and lapgen_teszt_kell(fajlok, alap=alap, fej=fej):
        print('KIHAGYVA F251 lapgen-tesztsor (részleges mód: az utolsó zöld tesztsor óta a lapot érintő fájl nem változott)')

    if nagy_ellenorzes(fut, lepes_eredmeny, tmp):
        zold[NAGY_KULCS] = fej
        if zold_ut:   # minden módban, nem tiszta fán is: ez csak szigorít
            try:
                zold_ment(zold_ut, zold)
            except OSError as exc:
                print('FIGYELEM: a zöld jegyzés nem menthető (%s): %s' % (zold_ut, exc))
    elif futo == set(LEPES_AZON):
        zold.pop(NAGY_KULCS, None)   # csak az alábbi feltételekkel mentődik (tiszta fa, nem --lepes, nem --gyors)

    # F223: a zöld jegyzés frissítése (csak tiszta fán, nem `--lepes` futás után): a rendben lefutott lépés a mostani fejen
    # zöld, a bukott lépés jegyzése törlődik, a kihagyotté marad
    if zold_ut and not args.lepes and not args.gyors and not nem_commitolt:
        zold_jegyez(zold, lepes_eredmeny, fej, git('rev-parse', 'HEAD'))
        try:
            zold_ment(zold_ut, zold)
        except OSError as exc:
            print('FIGYELEM: a zöld jegyzés nem menthető (%s): %s' % (zold_ut, exc))

    try:
        ideiglenes_hely.torol_sajat(tmp)
    except (OSError, ValueError) as exc:
        print('FIGYELEM ideiglenes hely: a futás könyvtára nem törölhető teljesen: %s (%s)' % (tmp, exc))
    print()
    if fut.hibas:
        print('HIBA: %d bukott lépés: %s' % (len(fut.hibas), '; '.join(n for n, _ in fut.hibas)))
        print('A push ne menjen, amíg nincs 0 HIBA.')
        return 1
    if args.lepes:
        print('0 HIBA a futtatott lépésekben (részleges futás: ez nem a push előtti kapu).')
        return 0
    if args.gyors:
        if gyors_ut and not nem_commitolt:
            import json
            try:
                with open(gyors_ut, 'w', encoding='utf-8') as f:
                    json.dump({'fej': fej}, f)
            except OSError as exc:
                print('FIGYELEM: a gyors pont nem menthető (%s): %s' % (gyors_ut, exc))
        if getattr(args, 'dok_pr', False):
            print('0 HIBA a gyors próbában: a csak dokumentumot érintő PR-hoz a push mehet (F276); a teljes kaput a CI adja, a merge zöld CI-hez kötött.')
        else:
            print('0 HIBA a gyors próbában. Ez NEM push előtti kapu: a PR előtt egyszer a teljes `python eszkozok/push_elott.py`.')
        return 0
    if args.reszleges and len(futo) < len(LEPES_AZON):
        print('0 HIBA: a push mehet (részleges mód: a kihagyott lépések zöldek az utolsó futásuk óta, a változás nem érinti őket).')
        return 0
    print('0 HIBA: a push mehet.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
