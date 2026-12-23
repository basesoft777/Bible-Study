#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kemeny_csere_or.py -- gépi kényszer: 500 ezer tokennél kötelező a session-csere, készenléti utóddal (IDEIGLENES).

A szerkesztő, 2026-12-23: „500 K-ra tegyünk hard limitet , ekkor mindenképpen cserész”; „ekkor kell egy hook”; „kevés a jelzés. ki kell
váltani ezt a cserét akár visszajelzek akár nem”; az automatikus tömörítés helyett: „Ne, új munkamenet kell”; „ez csak átmeneti mivel
csökkent a felügyeletem a gépnél”. KAPCSOLÓ: `adat/kapu_modok.tsv` `kemeny_csere` sora: `bukik` = a kényszer él; `figyelmeztet` vagy hiányzó
sor = ez a hook semmit nem tesz, a tartós szabály él (`MUNKAMENET.md` „Lépéshatári átadás”, a 850 ezres jelzéssel). Visszavétel: a sor és az
`IRANY.md` jelölője (E44), a szerkesztő szavára.

Miért készenléti utód: hook nem tud sessiont indítani, a `start_session`-t pedig az app távoli vezérlésnél és automatikus körben elutasítja.
Ezt nem kerüljük meg. Az utód előre indul (300 ezernél), és a cserénél elég egy `SendMessage`.

Szerep: a session címéből (`session_szerep_kozos.py`): kapitány/orkesztrátor/integrátor kezdetű, ill. a „gazda” szót hordozó cím. Ha az utolsó
címnek nincs szerepe, ugyanennek a sessionnek a korábbi, szerepes címe számít (átnevezéssel nem lehet kilépni). Más cím: nincs kényszer.
Alágens hívása (`agent_id`) soha nem blokkolt. Olvashatatlan átirat, ismeretlen szerep, bármely hiba: átenged. Küszöb: `kontextus_figyelo.py`
(300 ezer), ill. 500 ezer, felülírható: `PARDES_KEMENY_CSERE_KUSZOB`. Tömörítés (`compact_boundary`) után a régi usage nem számít.

A kapcsolót a hook a közös git-könyvtár fő munkafájának `adat/kapu_modok.tsv`-jéből olvassa, ha ott van `kemeny_csere` sor, különben a
saját munkafájáéból: egy átállítás a fő munkafán minden helyi worktree-re hat. MÁSIK GÉPEN (VPS) az ottani fő munkafát is frissíteni kell
(`git pull`), különben ott a régi érték él.

PreToolUse:
- 500 ezertől a kapitány csak ezt teheti: átadó olvasása és írása (`side-session-notes` mappa, `naplok/*atado*.md`), `SendMessage`, EGY készenléti
  utód indítása, `TaskStop`, `CronDelete`, `wrap_up`, `update_plan`, az utód feljegyzése (lent), és `ToolSearch` (e nélkül a halasztott eszközök,
  a `SendMessage` is, nem hívhatók). A gazda ugyanezt, indítás nélkül, de a mentéssel: `git add|commit|push|status|log|diff` a saját `claude/…`
  ágán (az idegen ágra pusholást a `push_or.py` is tiltja), és commit-üzenet a scratchpadben. Mindkét szerepnek, a jel előtt és után is:
  `list_sessions`, `detach_session` (a leválasztás a csere része); `archive_session` és `delete_session` tiltott.
- A jel után (kapitány: `ÁTVÉTEL` kezdetű üzenet az utódnak, azonosítóval, névvel vagy a pontos címével; gazda: `CSERE KELL` a kapitánynak)
  `SendMessage`, `wrap_up` és `TaskStop` marad; a kapitány üzenete az utódnak szól, vagy az utód azonosítóját adja tovább. A gazda átadója a
  jel után is írható, a mentése (`git add|commit|push`) az utód átvételéig megy. Átvétel után (az utód feloldása jelzőt ír az előd
  azonosítójára, a címbeli „(<id> után)” alapján) az előd gazda semmilyen kontextusnál nem ír gitet. Ha az előd a saját azonosítóját
  (`CLAUDE_CODE_HOST_SESSION_ID`) nem ismeri, a mentés addig megy, amíg a munkafa nem tiszta vagy van fel nem töltött commit.
- Szerepenként egyszerre egy utód: a második készenléti kapitány-indítás, és ugyanannak a gazdának (`(<előd id> után)` a címben) a második utódja
  elutasítva, bármely kontextusnál, a `proposal_id`-vel indított kártya is, ha a javaslatát a hook készenlétinek látta. Kapitány-utód 300 ezer
  előtt nem indul. Gazda készenléti utódot nem indít: `UTÓD KELL (<lépés>)` a kapitánynak. A `terv_futtat.py --keszenlet` gazdája (a promptban
  „…; addig csak olvasol”) is készenléti utód (feljegyzi, írástilalom alatt áll), de darabszám-korlát nélkül.
- A készenléti utód (az első üzenetében a KESZENLETI_MONDAT vagy a `terv_futtat` készenléti sora áll) az átvételig nem ír fájlt, nem commitol,
  nem indít; tiltott a `git add|commit|push|pull|stash|merge|rebase|reset|checkout|switch|restore|…`, a `git worktree remove` és a módosító
  `gh` (pl. `gh pr merge`, `gh api -X POST`); az olvasó git és gh megy. Az átvétel egy `ÁTVÉTEL` vagy „vedd át” kezdetű üzenet, csak az elődtől
  (a címbeli „(<id> után)” vagy az indító, akit a PostToolUse az utód azonosítójához jegyzett; gazda-utódnál vagy cím nélküli előd-jelölésnél
  a kapitány címe is elég) vagy a szerkesztőtől begépelve; alágens-jelentés,
  task-notification, eszközkimenet nem. A Bash-ból írt fájlt ez nem ismeri fel: csak a szerkesztőeszközöket és a git/gh írást tiltja.
Automatikus átvétel (a szerkesztő, 2026-12-23: „Nem mehet teljesen automatikusan?”, „Igen”): az utód „ÁTVÉTEL” nélkül is átveheti az írást,
ha mind egyszerre áll: (a) az elődje ismert (a címbeli „(<id> után)”; kapitány-utódnál cím híján a feljegyzett indító); (b) az előd átirata,
alágens-átiratai és ideiglenes mappája (háttérfeladat-kimenetek) legalább LEALLAS_PERC perce nem változott; (c) az előd utolsó mért
kontextusa eléri a kemény határt, vagy az utolsó köre API-hibával, keretkimerüléssel szakadt meg. Ha bármelyik nem mérhető (más gép, az előd
hookja nem jegyezte fel az átiratát, hiányzó átirat, ismeretlen saját azonosító), nincs automatikus átvétel. A jelző (`atvett_<előd>`)
atomi, egyszer foglalható; az automatikusan leváltott előd (alágense is) a jegyzetmappán és a scratchpaden kívül nem ír fájlt, gitet, gh-t,
akkor sem, ha újraéled (a jelző az ideiglenes mappában áll; a szerkesztő törlésével oldható). A készenléti utód háttérparancsként indítja:
    python eszkozok/kemeny_csere_or.py --var-atvetel
amely kilép, amikor átvette az írást (vagy más vette át, ill. nem mérhető).

PostToolUse: a sikeres `start_session` válaszából feljegyzi az utódot (kártyánál a javaslatot), az elküldött jelet; archiváláskor/törléskor
kiveszi az utódot, a kapitány-utóddal együtt a jelet is. A hook csak a saját session hívásait látja: kézzel archivált utódnál `--utod-torles`.
UserPromptSubmit: 300 ezer fölött, amíg a kapitánynak nincs feljegyzett utódja, minden üzenetnél kéri; 500 ezertől a beilleszthető szöveget adja.

Kézzel nyitott vagy kártyáról indult utód feljegyzése (a hook a Bash/PowerShell hívásból olvassa ki, ezért pontosan így, önálló parancsként):
    python eszkozok/kemeny_csere_or.py --utod <session-id> [--gazda <előd-id>]
    python eszkozok/kemeny_csere_or.py --utod-torles [--gazda <előd-id>]
Kézi próba (csak számot és döntést ír ki, tartalmat nem):
    python eszkozok/kemeny_csere_or.py --proba <átirat.jsonl> [eszköznév]
"""
import contextlib
import glob
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kontextus_figyelo as kf  # noqa: E402
import push_or  # noqa: E402
import session_szerep_kozos as sz  # noqa: E402

INDITAS = 'mcp__ccd_session__start_session'
UZENOK = ('SendMessage', 'mcp__ccd_session_mgmt__send_message')
LEZAROK = ('mcp__ccd_session_mgmt__archive_session', 'mcp__ccd_session_mgmt__delete_session')
HEJAK = ('Bash', 'PowerShell')
FAJLOSOK = ('Read', 'Write', 'Edit')
IROK = ('Write', 'Edit', 'MultiEdit', 'NotebookEdit')
MINDIG = ('TaskStop', 'CronDelete', 'mcp__ccd_turn__wrap_up', 'mcp__ccd_turn__update_plan', 'ToolSearch')
LEVALASZTOK = ('mcp__ccd_session_mgmt__list_sessions', 'mcp__ccd_session_mgmt__detach_session')   # a csere része, a jel után is
JEL_UTAN = ('TaskStop', 'mcp__ccd_turn__wrap_up') + LEVALASZTOK
KESZENLET = 'Várj a kapitány jelére'   # az inditas_fugges_or.py is ezt ismeri
KESZENLETI_MONDAT = 'Várj a kapitány jelére; az átvételig csak olvasol: a jel az „ÁTVÉTEL” kezdetű üzenet.'
KESZENLETI_SOR = re.compile(r'^\W*Várj a kapitány jelére; (?:az átvételig|addig) csak olvasol', re.MULTILINE)
TERV_SOR = re.compile(r'^\W*Várj a kapitány jelére; addig csak olvasol', re.MULTILINE)   # terv_futtat.py KESZENLET_SOR
ATVETEL = re.compile(r'\W*(?:ÁTVÉTEL|vedd\s+át)\b', re.IGNORECASE)
UZENET_FEJ = re.compile(r'\s*(?:Another Claude session sent a message:\s*)?<cross-session-message\s+from="([^"]*)"(?:\s+from-name="([^"]*)")?[^>]*>')
KARTYA = re.compile(r'task_id\\*"?:\s*\\*"?(task_[0-9A-Za-z]+)')
JEL_KAPITANY = re.compile(r'^\W*ÁTVÉTEL\b')
JEL_GAZDA = re.compile(r'^\W*CSERE KELL\b')
ELOD = re.compile(r'\(\s*(?:local_)?([0-9A-Za-z_-]{6,})\s+után\s*\)')
INDULT = re.compile(r'Started session .*\(session_id: ([\w-]+)(?:, name: ([\w.-]+))?\)', re.DOTALL)
VALASZ_CIM = re.compile(r'Started session \\*"(.*?)\\*" \(session_id: ', re.DOTALL)
UTOD_PARANCS = re.compile(r'^\s*python3?\s+(?:"([^"]+)"|([^\s"]+))\s+(?:--utod\s+([\w-]{6,80})|--utod-torles)(?:\s+--gazda\s+([\w-]{6,80}))?\s*$')
GIT_SAJAT = ('add', 'commit', 'push', 'status', 'log', 'diff')
GIT_IRO = re.compile(r'\bgit\s+(?:(?:-C|-c)\s+(?:"[^"]*"|\S+)\s+|--no-pager\s+)*(?:(?:add|commit|push|pull|merge|rebase|reset|checkout|switch|'
                     r'restore|cherry-pick|rm|mv|clean|revert|am|apply)\b|stash\b(?!\s+(?:list|show)\b)|worktree\s+(?:remove|add|move|prune)\b)|'
                     r'\bgh\s+(?:(?:pr|issue)\s+(?:create|merge|edit|close|reopen|ready|comment|review)|release\s+(?:create|delete|edit|upload)|'
                     r'run\s+(?:rerun|cancel|delete)|workflow\s+(?:run|enable|disable))\b')
GH_API = re.compile(r'\bgh\s+api\b[^;&|\n]*')
GH_MODSZER = re.compile(r'(?:^|\s)(?:-X\s*|--method(?:\s+|=))["\']?([A-Za-z]+)')
GH_MEZO = re.compile(r'(?:^|\s)(?:-[fF](?=\s|[^\s=]*=)|--(?:field|raw-field|input)\b)')
MINTA_PROMPT = ('alap: a szerkesztő, 2026-12-23: „500 K-ra tegyünk hard limitet , ekkor mindenképpen cserész”\n'
                'Szerep: kapitány, kért modell claude-opus-5-6 — első lépés a CLAUDE.md modell-ellenőrzése.\n'
                'Függés: main-en kell: semmi; lapot generál: nem; ütközik: nem.\n'
                'Átadó: <az átadó fájl teljes útja>\n' + KESZENLETI_MONDAT + '\n'
                'Első teendő háttérparancsként, önállóan: python eszkozok/kemeny_csere_or.py --var-atvetel')
VAR_PARANCS = re.compile(r'^\s*python3?\s+(?:"([^"]+)"|([^\s"]+))\s+--var-atvetel\s*$')
LEALLAS_PERC = 20       # ennyi percnyi mozdulatlanság után számít az előd leálltnak
VARAKOZAS_MP = 60       # a --var-atvetel mérési időköze
AUTO = 'auto:'          # az automatikus átvétel jelzőjének előtagja
TEMP_GYOKER = os.path.join(tempfile.gettempdir(), 'claude')   # <mappa>/<session>/tasks: a háttérfeladatok kimenete


# ---- állapot ----------------------------------------------------------------------------------------------------------------------

def allapot_fajl(sid):
    return os.path.join(kf.ALLAPOT_MAPPA, 'kemeny_csere_%s.json' % kf._tiszta(sid))


def allapot(sid):
    a = kf._json(allapot_fajl(sid))
    if not isinstance(a.get('utodok'), dict):
        a['utodok'] = {}
    return a


def ment(sid, a):
    """Atomi írás: ideiglenes fájl + os.replace (Windowson egy párhuzamos olvasás miatt rövid újrapróbálással)."""
    ut = allapot_fajl(sid)
    ideiglenes = '%s.%d.tmp' % (ut, os.getpid())
    with open(ideiglenes, 'w', encoding='utf-8') as f:
        json.dump(a, f, ensure_ascii=False)
    for i in range(5):
        try:
            os.replace(ideiglenes, ut)
            return
        except PermissionError:
            if i == 4:
                raise
            time.sleep(0.05)


@contextlib.contextmanager
def zar(sid, varakozas=1.0):
    """Rövid zárolás az olvasás–írás köré (kizárólagos fájl). Ha nem szerezhető meg, zár nélkül megy tovább (nyitva marad)."""
    ut, fd = allapot_fajl(sid) + '.lock', None
    vege = time.time() + varakozas
    while fd is None:
        try:
            fd = os.open(ut, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except OSError:
            try:
                if time.time() - os.path.getmtime(ut) > 10:   # elakadt zár
                    os.remove(ut)
                    continue
            except OSError:
                pass
            if time.time() >= vege:
                break
            time.sleep(0.02)
    try:
        yield fd is not None
    finally:
        if fd is not None:
            os.close(fd)
            try:
                os.remove(ut)
            except OSError:
                pass


# ---- szerep, átirat ---------------------------------------------------------------------------------------------------------------

def _cim_szerep(c):
    return 'kapitany' if sz.kapitany_e(c) else 'gazda' if sz.gazda_e(c) else None


def szerep(atirat):
    """'kapitany' | 'gazda' | None: az utolsó cím szerepe; ha annak nincs, ugyanennek a sessionnek a legutóbbi szerepes címe."""
    cimek = []
    with open(atirat, 'rb') as f:
        for nyers in f:
            if b'"custom-title"' not in nyers:
                continue
            try:
                d = json.loads(nyers.decode('utf-8', errors='replace'))
            except ValueError:
                continue
            if isinstance(d, dict) and d.get('type') == 'custom-title' and isinstance(d.get('customTitle'), str):
                cimek.append((d.get('sessionId'), d['customTitle']))
    for s, c in reversed(cimek):
        if s == cimek[-1][0] and _cim_szerep(c):
            return _cim_szerep(c)
    return None


def _bejovo(d):
    """(egy átirat-sor bejövő, nem eszközválasz szövege vagy None, az `origin` mező szótára)."""
    if d.get('type') == 'attachment':
        m = d.get('attachment') or {}
        p = m.get('prompt') if m.get('type') == 'queued_command' else None
        o = m.get('origin')
        return (p if isinstance(p, str) else None), o if isinstance(o, dict) else {}
    if d.get('type') != 'user' or d.get('isSidechain'):
        return None, {}
    c = (d.get('message') or {}).get('content')
    if isinstance(c, list):
        c = '\n'.join(b.get('text') or '' for b in c if isinstance(b, dict) and b.get('type') == 'text') or None
    o = d.get('origin')
    return (c if isinstance(c, str) else None), o if isinstance(o, dict) else {}


def sajat_id():
    """A session saját app-azonosítójának rövid alakja, vagy None."""
    s = os.environ.get('CLAUDE_CODE_HOST_SESSION_ID')
    return rovid(s) if s else None


def jelzo_fajl(fajta, id8):
    """Sessionök közti jelző: `indito_<utód>` (ki indította), `atvett_<előd>` (az utód átvette az írást)."""
    return os.path.join(kf.ALLAPOT_MAPPA, 'kemeny_csere_%s_%s.flag' % (fajta, kf._tiszta(id8)))


def jelzo_ir(fajta, id8, tartalom=''):
    try:
        with open(jelzo_fajl(fajta, id8), 'w', encoding='utf-8') as f:
            f.write(tartalom)
    except OSError:
        pass


def jelzo_olvas(fajta, id8):
    try:
        with open(jelzo_fajl(fajta, id8), encoding='utf-8') as f:
            return f.read().strip()
    except OSError:
        return None


def elodok(cim):
    """Az utód elődjének ismert rövid azonosítói: a címbeli „(<id> után)” és a feljegyzett indító."""
    e = ELOD.search(cim or '')
    sajat = sajat_id()
    indito = jelzo_olvas('indito', sajat) if sajat else None
    return {x for x in (rovid(e.group(1)) if e else None, indito) if x}


def atvettek_tolem():
    """True/False: az utódom átvette-e az írást; None, ha a saját azonosítóm nem ismert."""
    sajat = sajat_id()
    return None if not sajat else jelzo_olvas('atvett', sajat) is not None


# ---- automatikus átvétel ----------------------------------------------------------------------------------------------------------

def atirat_bejegyzes(b):
    """A session átiratának útját a saját app-azonosítója alá jegyzi, hogy az utódja mérhesse."""
    sajat, atirat = sajat_id(), b.get('transcript_path')
    if sajat and isinstance(atirat, str) and atirat and jelzo_olvas('atirat', sajat) != atirat:
        jelzo_ir('atirat', sajat, atirat)


def elod_auto(cim):
    """Az automatikus átvétel elődje: a címbeli azonosító; kapitány-utódnál cím híján az indító; különben None. (Gazda-utódot a kapitány
    indít, az indító ott nem előd.)"""
    e = ELOD.search(cim or '')
    sajat = sajat_id()
    if e:
        elod = rovid(e.group(1))
    else:
        elod = jelzo_olvas('indito', sajat) if sajat and sz.kapitany_e(cim) else None
    return elod if elod and elod != sajat else None


def utolso_iras(atirat):
    """Az átirat, az alágens-átiratok és a háttérfeladat-kimenetek legutóbbi módosítása; None, ha az átirat nem mérhető."""
    try:
        utolso = os.path.getmtime(atirat)
    except OSError:
        return None
    sajat_mappa = os.path.splitext(atirat)[0]
    mappak = [sajat_mappa] + glob.glob(os.path.join(glob.escape(TEMP_GYOKER), '*', glob.escape(os.path.basename(sajat_mappa))))
    for mappa in mappak:
        for gyoker, _, fajlok in os.walk(mappa):
            for nev in fajlok:
                try:
                    utolso = max(utolso, os.path.getmtime(os.path.join(gyoker, nev)))
                except OSError:
                    return time.time()   # éppen változik: nem leállt
    return utolso


def hibaval_szakadt(atirat):
    """True, ha a fő szál utolsó üzenete API-hiba (keretkimerülés, hitelesítés stb.)."""
    try:
        with open(atirat, 'rb') as f:
            f.seek(max(0, os.path.getsize(atirat) - kf.OLVASOTT_FAROK))
            farok = f.read().decode('utf-8', errors='replace')
    except OSError:
        return False
    for sor in reversed(farok.split('\n')):
        try:
            d = json.loads(sor)
        except ValueError:
            continue
        if isinstance(d, dict) and d.get('type') in ('user', 'assistant') and not d.get('isSidechain') and not d.get('isMeta'):
            return bool(d.get('isApiErrorMessage'))
    return False


def leallt(elod):
    """True: az előd leállt; False: nem; None: nem mérhető."""
    atirat = jelzo_olvas('atirat', elod)
    utolso = utolso_iras(atirat) if atirat else None
    if utolso is None:
        return None
    if time.time() - utolso < LEALLAS_PERC * 60:
        return False
    tokenek = kf.utolso_adatok(atirat, True)[0]
    return bool(tokenek and tokenek >= kemeny_kuszob()) or hibaval_szakadt(atirat)


def foglal(elod, sajat):
    """Az átvétel-jelző atomi, egyszeri lefoglalása (kész tartalmú fájl hivatkozása); True, ha az enyém."""
    cel = jelzo_fajl('atvett', elod)
    ideiglenes = '%s.%d.tmp' % (cel, os.getpid())
    try:
        with open(ideiglenes, 'w', encoding='utf-8') as f:
            f.write(AUTO + sajat)
        os.link(ideiglenes, cel)   # létező célnál hibázik: csak egy nyerhet
    except OSError:
        pass
    finally:
        with contextlib.suppress(OSError):
            os.remove(ideiglenes)
    return jelzo_olvas('atvett', elod) == AUTO + sajat


def auto_atvetel(cim):
    """True, ha ez az utód automatikusan átvette (most vagy korábban)."""
    sajat, elod = sajat_id(), elod_auto(cim)
    if not sajat or not elod:
        return False
    if jelzo_olvas('atvett', elod) is not None:
        return jelzo_olvas('atvett', elod) == AUTO + sajat
    return leallt(elod) is True and foglal(elod, sajat)


def var_atvetel():
    """A készenléti utód háttérparancsa: kilép, amikor átvette az írást, más vette át, vagy az átvétel nem mérhető."""
    marad = 'Automatikus átvétel nincs; marad az „ÁTVÉTEL” üzenet vagy a szerkesztő „vedd át” szava.'
    sajat = sajat_id()
    elod = jelzo_olvas('varo', sajat) if sajat else None
    while kf.kemeny_csere_el():
        if not elod:
            print('Az előd nem ismert (a parancsot a hook csak készenléti utódnál, önálló parancsként jegyzi fel). ' + marad)
            return 0
        gazda = jelzo_olvas('atvett', elod)
        if gazda is None:
            allas = leallt(elod)
            if allas is None:
                print('Az előd (%s) állapota nem mérhető. %s' % (elod, marad))
                return 0
            if allas and foglal(elod, sajat):
                print('ÁTVÉVE: az előd (%s) leállt; az írást te vetted át. Olvasd el az átadót, és dolgozz tovább.' % elod)
                return 0
        else:
            print('Az írást %s (előd: %s).' % ('te vetted át' if gazda.endswith(sajat) else 'más utód vette át, te csak olvasol', elod))
            return 0
        time.sleep(VARAKOZAS_MP)
    print('A kapcsoló (kemeny_csere) nem él. ' + marad)
    return 0


def elod_tiltas(b):
    """Az automatikusan leváltott előd írásának elutasítása (alágense hívásánál is) vagy None."""
    eszkoz, be = b.get('tool_name'), b.get('tool_input')
    sajat = sajat_id()
    gazda = jelzo_olvas('atvett', sajat) if sajat else None
    if not gazda or not gazda.startswith(AUTO) or not isinstance(be, dict):
        return None
    if eszkoz in HEJAK:
        if not iro_parancs(be.get('command')):
            return None
    elif eszkoz in IROK:
        ut = be.get('file_path') or be.get('notebook_path')
        if isinstance(ut, str) and ut:
            reszek = os.path.realpath(push_or._ut(ut, b.get('cwd'))).replace('\\', '/').lower().split('/')[:-1]
            if 'side-session-notes' in reszek or 'scratchpad' in reszek:
                return None
    else:
        return None
    return ('Leálltnak számítottál, és az utód (%s) átvette az írást: a közös munkafába már nem írsz és nem commitolsz; `SendMessage` az '
            'utódnak (%s).' % (gazda[len(AUTO):], SZABALY))


def atvetel_e(t, origin, cim):
    """True, ha a bejövő üzenet az átvétel jele: az elődtől (kapitány) jövő session-üzenet vagy a szerkesztő begépelt sora."""
    fajta = origin.get('kind')
    if fajta not in (None, 'peer', 'human'):   # task-notification, automatikus folytatás stb.
        return False
    s = re.sub(r'\A(?:\s*<system-reminder>.*?</system-reminder>)+', '', t, flags=re.DOTALL).lstrip()
    m = UZENET_FEJ.match(s)
    if m and fajta != 'human':
        kuldo = origin.get('from') or m.group(1)
        nev = origin.get('name') or m.group(2)
        cimbeli = ELOD.search(cim or '')
        if not (rovid(str(kuldo)) in elodok(cim) or ((not cimbeli or not sz.kapitany_e(cim)) and sz.kapitany_e(nev))):
            return False
        return bool(ATVETEL.match(s[m.end():]))
    return fajta != 'peer' and not s.startswith('<') and bool(ATVETEL.match(s))


def keszenletben(atirat, sid, automata=True):
    """True, ha a session készenléti utód, és az átvétel még nem jött meg (`automata`: a leállt elődtől itt átveheti)."""
    a = allapot(sid)
    if a.get('atvett'):
        return False
    elso = True
    cim = kf.session_cim(atirat)
    with open(atirat, encoding='utf-8', errors='replace') as f:
        for sor in f:
            if '"type":"user"' not in sor.replace('": "', '":"') and 'queued_command' not in sor:
                continue
            try:
                t, origin = _bejovo(json.loads(sor))
            except (ValueError, AttributeError):
                continue
            if not t:
                continue
            if elso:
                if not KESZENLETI_SOR.search(t):
                    return False
                elso = False
            elif atvetel_e(t, origin, cim):
                with zar(sid):
                    a = allapot(sid)
                    a['atvett'] = True
                    ment(sid, a)
                e = ELOD.search(cim or '')
                if e and not str(jelzo_olvas('atvett', rovid(e.group(1)))).startswith(AUTO):
                    jelzo_ir('atvett', rovid(e.group(1)), sajat_id() or '')   # az előd innentől nem ír gitet
                return False
    if elso:
        return False
    if automata and auto_atvetel(cim):
        with zar(sid):
            a = allapot(sid)
            a['atvett'] = True
            ment(sid, a)
        return False
    return True


def kemeny_kuszob():
    return kf.token_szam(os.environ.get(kf.KENYSZER_VALTOZO, '')) or kf.KENYSZER_KUSZOB


# ---- engedett műveletek -----------------------------------------------------------------------------------------------------------

def atado_ut(ut, cwd, gazda=False):
    if not isinstance(ut, str) or not ut:
        return False
    reszek = os.path.realpath(push_or._ut(ut, cwd)).replace('\\', '/').lower().split('/')
    nev = reszek[-1]
    if 'side-session-notes' in reszek[:-1]:
        return True
    if gazda and 'scratchpad' in reszek[:-1] and nev.endswith(('.txt', '.md')):
        return True   # a commit-üzenet fájlja
    return len(reszek) > 1 and reszek[-2] == 'naplok' and 'atado' in nev and nev.endswith('.md')


def iro_parancs(parancs):
    """True, ha a héjparancs git- vagy gh-írás (a készenléti utódnak tiltott)."""
    p = re.sub(r'[\\`]\r?\n', ' ', str(parancs or ''))
    if GIT_IRO.search(p):
        return True
    for m in GH_API.finditer(p):
        mod = GH_MODSZER.search(m.group(0))
        if (mod and mod.group(1).upper() != 'GET') or (not mod and GH_MEZO.search(m.group(0))):
            return True
    return False


def van_mentendo(wd):
    """True, ha a munkafa nem tiszta, van fel nem töltött commit, vagy ez nem mérhető; False csak a mérten tiszta, feltöltött munkafára."""
    for args, ures in ((['status', '--porcelain'], ''), (['rev-list', '--count', 'HEAD', '--not', '--remotes'], '0')):
        try:
            r = subprocess.run(['git'] + args, cwd=wd or None, capture_output=True, timeout=10)
        except (OSError, subprocess.SubprocessError):
            return True
        if r.returncode != 0 or r.stdout.decode('utf-8', errors='replace').strip() != ures:
            return True
    return False


def _nincs_hook(arg):
    """True, ha a `git commit` rövid kapcsolói között ott a `-n` (--no-verify)."""
    for x in arg:
        if x.startswith('-') and not x.startswith('--'):
            for c in x[1:]:
                if c == 'n':
                    return True
                if c in 'mFCctSu':   # a többi már a kapcsoló értéke
                    break
    return False


def git_mentes(parancs, cwd, powershell=False, mappak=None):
    """True, ha a parancs csak a saját ág mentése (`git add|commit|push|status|log|diff`, `cd`), más művelet nélkül. A `mappak`
    listába a git-hívások munkakönyvtára kerül."""
    if not isinstance(parancs, str):
        return False
    p = parancs.replace('2>&1', ' ')
    if powershell or sys.platform == 'win32':
        p = p.replace('\\', '/')
    if re.search(r'[`$|<>()]', p) or '&' in p.replace('&&', ''):
        return False
    wd, volt = cwd, False
    for resz in re.split(r'&&|;|\n', p):
        try:
            sz_ = shlex.split(resz)
        except ValueError:
            return False
        if not sz_:
            continue
        if sz_[0] == 'cd' and len(sz_) == 2:
            wd = push_or._ut(sz_[1], wd)
            continue
        if sz_[0] != 'git':
            return False
        i, gwd = 1, wd
        while i < len(sz_) and sz_[i].startswith('-'):
            if sz_[i] == '-C' and i + 1 < len(sz_):
                gwd, i = push_or._ut(sz_[i + 1], gwd), i + 2
            elif sz_[i] == '-c' and i + 1 < len(sz_) and sz_[i + 1].lower().startswith('i18n.commitencoding='):
                i += 2
            elif sz_[i] == '--no-pager':
                i += 1
            else:
                return False
        if i >= len(sz_) or sz_[i] not in GIT_SAJAT:
            return False
        parancsnev, arg = sz_[i], sz_[i + 1:]
        if any(x.startswith(('--ou', '--ext', '--no-i', '--no-v', '--rec', '--exe')) for x in arg):
            return False
        if parancsnev == 'commit' and _nincs_hook(arg):
            return False
        if mappak is not None:
            mappak.append(gwd)
        if parancsnev in ('add', 'commit', 'push'):
            ag = push_or.aktualis_ag(gwd)
            if ag and not ag.startswith('claude/'):
                return False
        volt = True
    return volt


def var_parancs(be, cwd):
    """True, ha a parancs az önálló `--var-atvetel` hívás."""
    m = VAR_PARANCS.match(str(be.get('command') or ''))
    if not m:
        return False
    return os.path.realpath(push_or._ut(m.group(1) or m.group(2), cwd)).replace('\\', '/').endswith('/eszkozok/kemeny_csere_or.py')


def utod_parancs(eszkoz, be, cwd):
    """(kulcs, id vagy None) az utódot feljegyző/törlő önálló parancsból; más parancsnál None."""
    if eszkoz not in HEJAK or not isinstance(be.get('command'), str):
        return None
    m = UTOD_PARANCS.match(be['command'])
    if not m:
        return None
    ut = os.path.realpath(push_or._ut(m.group(1) or m.group(2), cwd)).replace('\\', '/')
    if not ut.endswith('/eszkozok/kemeny_csere_or.py'):
        return None
    return ('gazda:' + rovid(m.group(4)) if m.group(4) else 'kapitany'), m.group(3)


def rovid(sid):
    return re.sub(r'^local_', '', sid)[:8].lower()


def utod_kulcs(cim, prompt):
    """A készenléti utód kulcsa ('kapitany' | 'gazda:<előd>' | 'terv': a tervlépés készenléti gazdája) vagy None (nem utód)."""
    if not isinstance(prompt, str) or KESZENLET not in prompt or not isinstance(cim, str):
        return None
    if sz.kapitany_e(cim):
        return 'kapitany'
    if not sz.gazda_e(cim):
        return None
    m = ELOD.search(cim)
    if m:
        return 'gazda:' + rovid(m.group(1))
    return 'terv' if TERV_SOR.search(prompt) else None


def utod_szoveg(u):
    return '%s%s' % (u.get('id'), ' (%s)' % u['cim'] if u.get('cim') else '')


# ---- üzenetek ---------------------------------------------------------------------------------------------------------------------

SZABALY = 'eszkozok/kemeny_csere_or.py; a szerkesztő, 2026-12-23: „500 K-ra tegyünk hard limitet , ekkor mindenképpen cserész”'


def feljegyzes_modja():
    return 'kézzel vagy kártyáról nyitott utódnál önálló parancsként: `python "%s" --utod <session-id>`' % os.path.abspath(__file__).replace('\\', '/')


def inditas_modja():
    return ('`start_session`, „Kapitány … · indult ÉÉÉÉ-HH-NN ÓÓ:PP” cím, készenléti prompt ezzel a sorral: „%s” (minta: `.claude/commands/csere.md` '
            '„Készenléti utód”); automatikus körben kártyával (`initiation: own_initiative`). Ha az app elutasítja, egy sorban mondd meg a '
            'szerkesztőnek, és kérd, hogy az asztali alkalmazásból írjon' % KESZENLETI_MONDAT)


def kapitany_teendo(a):
    u = a['utodok'].get('kapitany')
    if u and a.get('jel'):
        return ('Az átadás megtörtént, a kapitány már %s. Neked csak a továbbítás maradt: `SendMessage` az utódnak, vagy az új cím közlése '
                'azzal, aki neked írt.' % utod_szoveg(u))
    if u:
        return ('A készenléti utód: %s. Következő lépés: (1) az átadó kész legyen a jegyzetmappában; (2) `SendMessage` neki, első szava '
                '„ÁTVÉTEL”, benne az átadó teljes útja; (3) zárd le a kört.' % utod_szoveg(u))
    return ('Nincs feljegyzett utód. Következő lépés: írd meg az átadót a jegyzetmappába, és indíts EGY készenléti utódot: %s. Ha nem indul el, '
            'állj meg; az egyetlen kérésed a szerkesztőhöz: nyisson új munkamenetet ezzel a szöveggel:\n%s\n(%s)'
            % (inditas_modja(), a.get('prompt') or MINTA_PROMPT, feljegyzes_modja()))


GAZDA_TEENDO = ('Következő lépés: (1) mentsd a munkát: `git add`, `git commit -F <fájl>`, `git push` a saját ágadon, külön parancsban, cső és '
                'átirányítás nélkül; (2) írd meg az átadót (`naplok/<tétel>_atado_<dátum>.md` vagy a jegyzetmappa); (3) `SendMessage` a '
                'kapitánynak, első szavai: „CSERE KELL (<lépés>)”, benne az átadó útja (VPS-ről a záró üzenet elején); (4) állj meg. Utódot a '
                'kapitány indít.')
GAZDA_JEL_UTAN = ('A `CSERE KELL` jelzés elment. Az átadó írható, a mentés (`git add|commit|push`) az utód átvételéig megy; utána a munkafát az '
                  'utód írja: `SendMessage`, `wrap_up`, `TaskStop` maradt.')


def elutasito(tokenek, sz_, a):
    teendo = kapitany_teendo(a) if sz_ == 'kapitany' else GAZDA_JEL_UTAN if a.get('jel') else GAZDA_TEENDO
    return ('KEMÉNY CSERE: %d ezer token, a határ %d ezer; ez a művelet itt már nem engedett (%s). %s'
            % (tokenek // 1000, kemeny_kuszob() // 1000, SZABALY, teendo))


# ---- PreToolUse -------------------------------------------------------------------------------------------------------------------

def inditas_hiba(be, a, sz_, tokenek, ablak, modell):
    """A készenléti utód indításának szabályai, bármely kontextusnál: hibaszöveg vagy None."""
    cim, prompt = be.get('title'), be.get('prompt')
    kartya = a.get('kartyak', {}).get(str(be.get('proposal_id'))) if be.get('proposal_id') else None
    if kartya and sz_:
        kulcs = kartya.get('kulcs')
    elif not isinstance(prompt, str) or KESZENLET not in prompt or not sz_:
        return None
    else:
        kulcs = utod_kulcs(cim, prompt)
    if sz_ == 'gazda':
        return ('Gazda nem indít készenléti utódot: `SendMessage` a kapitánynak, első szavai „UTÓD KELL (<lépés>)”; ő indítja (%s).' % SZABALY)
    if not kulcs or kulcs == 'terv':
        return None
    if kulcs in a['utodok']:
        return ('Már van feljegyzett készenléti utód: %s. Szerepenként egyszerre egy lehet. Ha az az utód már nem él: '
                '`python "%s" --utod-torles%s` önálló parancsként, utána indíthatsz újat (%s).'
                % (utod_szoveg(a['utodok'][kulcs]), os.path.abspath(__file__).replace('\\', '/'),
                   ' --gazda ' + kulcs[6:] if kulcs != 'kapitany' else '', SZABALY))
    if kulcs == 'kapitany' and tokenek and tokenek < kf.ablak_kuszob(ablak, modell)[0]:
        return ('Készenléti kapitány-utód %d ezer tokennél indul, nem előbb (most: %d ezer; %s).'
                % (kf.ablak_kuszob(ablak, modell)[0] // 1000, tokenek // 1000, SZABALY))
    if not kartya and not KESZENLETI_SOR.search(prompt):
        return ('A készenléti utód promptjában önálló sorként ez áll: „%s” Ez tartja az utódot az átvételig olvasó módban (%s).'
                % (KESZENLETI_MONDAT, SZABALY))
    return None


def engedett(eszkoz, be, sz_, a, cwd):
    """True, ha a határ fölött ez a hívás még szabad."""
    if eszkoz == 'ToolSearch':
        return True
    if eszkoz in LEVALASZTOK:
        return True
    if a.get('jel'):
        if eszkoz in JEL_UTAN:
            return True
        if sz_ == 'gazda' and eszkoz not in UZENOK:
            mappak = []
            if eszkoz in FAJLOSOK:
                return atado_ut(be.get('file_path'), cwd, True)
            if eszkoz in HEJAK and git_mentes(be.get('command'), cwd, eszkoz == 'PowerShell', mappak):
                atvett = atvettek_tolem()
                if atvett is None:
                    return any(van_mentendo(m) for m in mappak)
                return not atvett or not iro_parancs(be.get('command'))
            return False
        if eszkoz not in UZENOK:
            return False
        u = a['utodok'].get('kapitany')
        if sz_ != 'kapitany' or not u:
            return True
        return cimzett_e(be, u, a) or u['id'] in str(be.get('message'))
    if eszkoz in MINDIG or eszkoz in UZENOK:
        return True
    if eszkoz in FAJLOSOK:
        return atado_ut(be.get('file_path'), cwd, sz_ == 'gazda')
    if eszkoz == INDITAS and sz_ == 'kapitany':
        if be.get('proposal_id'):
            return 'kapitany' not in a['utodok']
        return utod_kulcs(be.get('title'), be.get('prompt')) == 'kapitany'
    if eszkoz in HEJAK and sz_ == 'gazda':
        return git_mentes(be.get('command'), cwd, eszkoz == 'PowerShell')
    return False


def cimzett_e(be, u, a):
    """A címzett a feljegyzett utód: azonosító, név vagy a pontos, a feljegyzett utódok között egyértelmű cím."""
    cel = str(be.get('to') or be.get('session_id') or '').strip()
    if not cel:
        return False
    if cel == u.get('id') or (u.get('nev') and cel.split(' [', 1)[0] == u['nev']):
        return True
    return cel == u.get('cim') and sum(x.get('cim') == cel for x in a['utodok'].values()) == 1


def pre(b):
    """Az elutasítás szövege vagy None."""
    eszkoz, be = b.get('tool_name'), b.get('tool_input')
    atirat, sid, cwd = b.get('transcript_path'), b.get('session_id'), b.get('cwd')
    if not isinstance(be, dict) or not atirat or not sid or not eszkoz:
        return None
    if eszkoz in HEJAK and var_parancs(be, cwd) and sajat_id() and keszenletben(atirat, sid, False):
        elod = elod_auto(kf.session_cim(atirat))
        if elod:
            jelzo_ir('varo', sajat_id(), elod)   # a --var-atvetel folyamat ebből tudja, kire várjon
    if eszkoz in IROK + HEJAK + (INDITAS,) and keszenletben(atirat, sid):
        if eszkoz not in HEJAK or iro_parancs(be.get('command')):
            return ('Készenléti utód vagy: az átvételig csak olvasol, nem írsz fájlt, nem commitolsz, nem indítasz. A jel az „ÁTVÉTEL” kezdetű '
                    'üzenet az elődtől. Ha a jel megjött és mégsem old fel (a feladó neve hiányzik, és az azonosítója sem ismert elődé), a kiút: '
                    'a szerkesztő írja ide, hogy „vedd át” (%s).' % SZABALY)
    if eszkoz in HEJAK and atvettek_tolem() and iro_parancs(be.get('command')) and szerep(atirat) == 'gazda':
        kie = jelzo_olvas('atvett', sajat_id())
        return ('Az utód%s átvette a munkát: a közös munkafába már nem commitolsz; `SendMessage` az utódnak vagy a kapitánynak (%s).'
                % (' (%s)' % kie if kie else '', SZABALY))
    tokenek, modell = kf.utolso_adatok(atirat, True)
    jegyzes = utod_parancs(eszkoz, be, cwd)
    hatar = kemeny_kuszob()
    if not jegyzes and eszkoz != INDITAS and (not tokenek or tokenek < hatar):
        return None   # a gyors út: minden közönséges hívás itt kilép
    sz_ = szerep(atirat)
    if not sz_:
        return None
    with zar(sid):
        return _pre_allapottal(eszkoz, be, sid, cwd, sz_, tokenek, modell, jegyzes, hatar)


def _pre_allapottal(eszkoz, be, sid, cwd, sz_, tokenek, modell, jegyzes, hatar):
    a = allapot(sid)
    if jegyzes:
        kulcs, uid = jegyzes
        if sz_ != 'kapitany':
            return 'Az utódot a kapitány jegyzi fel (%s).' % SZABALY
        if uid is None:
            a['utodok'].pop(kulcs, None)
            if kulcs == 'kapitany':
                a.pop('jel', None)
        elif kulcs in a['utodok'] and a['utodok'][kulcs].get('id') != uid:
            return ('Már van feljegyzett utód: %s; előbb `--utod-torles` (%s).' % (utod_szoveg(a['utodok'][kulcs]), SZABALY))
        else:
            a['utodok'].setdefault(kulcs, {'id': uid, 'ido': int(time.time())})
            if sajat_id():
                jelzo_ir('indito', rovid(uid), sajat_id())
        ment(sid, a)
        return None
    if eszkoz == INDITAS:
        hiba = inditas_hiba(be, a, sz_, tokenek, kf.ablak_meret(modell, cwd)[0], modell)
        if hiba:
            return hiba
        if sz_ == 'kapitany' and utod_kulcs(be.get('title'), be.get('prompt')) == 'kapitany':
            a['prompt'], a['prompt_cim'] = be['prompt'], be['title']   # ha az app elutasítja, ezt kapja a szerkesztő
            ment(sid, a)
    if not tokenek or tokenek < hatar or engedett(eszkoz, be, sz_, a, cwd):
        return None
    return elutasito(tokenek, sz_, a)


# ---- PostToolUse, UserPromptSubmit ------------------------------------------------------------------------------------------------

def post(b):
    """Feljegyzések; kimenete nincs."""
    eszkoz, be, sid = b.get('tool_name'), b.get('tool_input'), b.get('session_id')
    if not isinstance(be, dict) or not sid:
        return
    v = b.get('tool_response')
    v = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    with zar(sid):
        _post_allapottal(b, eszkoz, be, sid, v)


def _post_allapottal(b, eszkoz, be, sid, v):
    a = allapot(sid)
    if eszkoz == INDITAS:
        m = INDULT.search(v)
        kartya = a.get('kartyak', {}).get(str(be.get('proposal_id'))) if be.get('proposal_id') else None
        if not m:
            k, kulcs = KARTYA.search(v), utod_kulcs(be.get('title'), be.get('prompt'))
            if not (k and kulcs):
                return
            a.setdefault('kartyak', {})[k.group(1)] = {'kulcs': kulcs, 'cim': be.get('title')}
            ment(sid, a)
            return
        c = VALASZ_CIM.search(v)
        cim = be.get('title') or (c.group(1) if c else None) or (kartya or {}).get('cim')
        prompt = be.get('prompt') or (a.get('prompt') if cim and cim == a.get('prompt_cim') else None)
        kulcs = kartya['kulcs'] if kartya else utod_kulcs(cim, prompt)
        if not kulcs:
            return
        if kulcs == 'terv':
            kulcs = 'terv:' + m.group(1)
        a['utodok'][kulcs] = {'id': m.group(1), 'nev': m.group(2), 'cim': cim, 'ido': int(time.time())}
        if sajat_id():
            jelzo_ir('indito', rovid(m.group(1)), sajat_id())
        if kulcs == 'kapitany':
            a.pop('jel', None)
    elif eszkoz in UZENOK:
        szoveg = str(be.get('message') or '')
        u = a['utodok'].get('kapitany')
        if not re.search(r'"success\\*":\s*true|Message (?:delivered|queued)', v):
            return
        if not (u and JEL_KAPITANY.match(szoveg) and cimzett_e(be, u, a)) and not (
                JEL_GAZDA.match(szoveg) and szerep(b['transcript_path']) == 'gazda'):
            return
        a['jel'] = int(time.time())
    elif eszkoz in LEZAROK:
        idk = [be.get('session_id')] + list(be.get('session_ids') or [])
        kulcsok = [k for k, u in a['utodok'].items() if u.get('id') in idk]
        if not kulcsok or re.search(r'not archived|not deleted|skipped|denied|error', v, re.IGNORECASE):
            return
        for k in kulcsok:
            del a['utodok'][k]
        if 'kapitany' in kulcsok:
            a.pop('jel', None)   # az átadás címzettje megszűnt: új utód indítható
    else:
        return
    ment(sid, a)


def prompt_jelzes(b):
    """UserPromptSubmit: a kapitány emlékeztetője, amíg nincs utódja, ill. a határ fölött a következő lépés; vagy None."""
    atirat, sid = b.get('transcript_path'), b.get('session_id')
    if not atirat or not sid:
        return None
    tokenek, modell = kf.utolso_adatok(atirat, True)
    if not tokenek or tokenek < kf.ablak_kuszob(kf.ablak_meret(modell, b.get('cwd'))[0], modell)[0] or szerep(atirat) != 'kapitany':
        return None
    a = allapot(sid)
    if tokenek >= kemeny_kuszob():
        return 'KEMÉNY CSERE: %d ezer token (%s). %s' % (tokenek // 1000, SZABALY, kapitany_teendo(a))
    if 'kapitany' in a['utodok']:
        return None
    return ('NINCS KÉSZENLÉTI UTÓD (%d ezer token; %d ezernél a hook mindent megállít az átadáson kívül). Írd meg az átadót, és még ebben a körben '
            'indíts EGY készenléti utódot: %s; %s.' % (tokenek // 1000, kemeny_kuszob() // 1000, inditas_modja(), feljegyzes_modja()))


def feldolgoz(nyers):
    """A hook kimenete (JSON-szöveg) vagy None; bármely hibánál None (átenged)."""
    try:
        b = json.loads(nyers or b'{}')
        if not isinstance(b, dict) or not kf.kemeny_csere_el():
            return None
        esemeny = b.get('hook_event_name')
        tiltas = elod_tiltas(b) if esemeny == 'PreToolUse' else None
        if not tiltas:
            if b.get('agent_id'):
                return None
            atirat_bejegyzes(b)
        if esemeny == 'PreToolUse':
            ok = tiltas or pre(b)
            ki = {'permissionDecision': 'deny', 'permissionDecisionReason': ok} if ok else None
        elif esemeny == 'PostToolUse':
            post(b)
            ki = None
        elif esemeny == 'UserPromptSubmit':
            ok = prompt_jelzes(b)
            ki = {'additionalContext': ok} if ok else None
        else:
            ki = None
        return json.dumps({'hookSpecificOutput': dict({'hookEventName': esemeny}, **ki)}, ensure_ascii=False) if ki else None
    except Exception:  # a kapu saját hibája soha nem zár ki
        return None


def main(argv):
    if len(argv) == 2 and argv[1] == '--var-atvetel':
        return var_atvetel()
    if len(argv) >= 3 and argv[1] == '--proba':
        t, modell = kf.utolso_adatok(argv[2], True)
        b = {'hook_event_name': 'PreToolUse', 'tool_name': argv[3] if len(argv) > 3 else 'Bash', 'tool_input': {'command': 'ls'},
             'transcript_path': argv[2], 'session_id': 'proba-%d' % os.getpid(), 'cwd': os.getcwd()}
        print('kapcsoló él: %s; kontextus: %s; modell: %s; szerep: %s; készenlétben: %s; határ: %d; %s: %s'
              % (kf.kemeny_csere_el(), t, modell, szerep(argv[2]), keszenletben(argv[2], b['session_id'], False), kemeny_kuszob(), b['tool_name'],
                 'ELUTASÍTVA' if feldolgoz(json.dumps(b)) else 'átengedve'))
        return 0
    if len(argv) >= 2 and argv[1] in ('--utod', '--utod-torles'):
        print('A feljegyzést a PreToolUse-hook végzi, ha a kapcsoló él (adat/kapu_modok.tsv: kemeny_csere = %s).'
              % ('bukik' if kf.kemeny_csere_el() else 'nem bukik, most nem jegyez fel'))
        return 0
    ki = feldolgoz(sys.stdin.buffer.read())
    if ki:
        sys.stdout.write(ki)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
