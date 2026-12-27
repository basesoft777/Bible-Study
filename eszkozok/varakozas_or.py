#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
varakozas_or.py -- gépi kapu az alágensek 5 percnél hosszabb várakozása ellen (F241; CSAPDAK.md „Shell”).

Mért kár (48 óra alatt): 140 teljes kontextus-újratöltés, az összfogyasztás kb. 24%-a; az alágens prompt-gyorsítótára
5 perc után lejár. Az alágensek 3 perc alatti sleep-eket fűztek egymás után, ezért az ÖSSZES várakozás mérendő.

Claude Code hook a Bash és PowerShell hívásra: PreToolUse (kezdet feljegyzése, elutasítás), PostToolUse és
PostToolUseFailure (az eltelt idő hozzáadása). Csak alágensnél hat (`agent_id` van a bemenetben); a fő session mindig
átmegy. Várakozó parancs: `sleep N[s|m|h]`, `Start-Sleep` (ssh, `bash -c` belsejében is), `tail -f`, `wait`. Az 5 mp
alatti, ciklus nélküli sleep nem várakozás. Heredoc-törzs, here-string és idézett szöveg (commit-üzenet) nem számít.
`run_in_background` hívás nem számít és nem tiltott.

Folytatás (PreToolUse, `SendMessage`, bármely hívótól): elutasít, ha a `to` ennek a sessionnek az alágense (van
`<átirat>/subagents/agent-<to>.jsonl`), BEFEJEZTE a futását, az utolsó üzenete 5 percnél régebbi ÉS a kontextusa (bemenet + gyorsítótár-olvasás
és -írás) 150 ezer token fölött van: a folytatás az egészet újratöltené, friss alágens a jegyzetfájllal olcsóbb. Másik
session (`local_…`), név, hiányzó átirat, bármely hiba: átenged. Szándékos kivétel: az üzenet első sora
`folytatás szándékos: <ok>`. Befejezett: az alágens átiratának utolsó `user`/`assistant` sora (a) `assistant`,
`end_turn` vagy `stop_sequence`, eszközhívás nélkül, (b) a `SubagentHandback` sikeres válasza, vagy (c) megszakítás
(`[Request interrupted by user`). Minden más (függő eszközhívás, bármely más eszközválasz, új üzenet, `thinking`)
futónak vagy eldönthetetlennek számít: átenged. Akkor sem befejezett, ha a TELJES átiratban van olyan háttérfutás
(háttérbe indított vagy tett parancs, `Monitor`, háttér-alágens, újraindított alágens), amelynek a lezáró jele nem
szerepel utána: `<task-notification>` `<status>`-szal vagy `[Monitor expired` eseménnyel, ill. sikeres `TaskStop`.
A korlát: a befejezés után, lezáró sor nélkül elhalt alágens, és az örökre futó háttérfolyamatot (pl. helyi
szerver) hagyó alágens futónak látszik (átengedve); a háttérfutás szövegét a harness adja, ha megváltozik, a
hook nem ismeri fel.

Elutasít (JSON `permissionDecision: deny`, 0 kilépési kód), ha a várakozó parancs előtt (a) az alágens összes
várakozása elérte a 600 mp-et, vagy (b) egy cikluson kívüli sleep hosszabb 240 mp-nél.
Küszöbök: `PARDES_VARAKOZAS_OSSZES_MP`, `PARDES_VARAKOZAS_EGY_MP`. Állapot: `<temp>/pardes_varakozas/` (alágensenként
egy json; `PARDES_VARAKOZAS_MAPPA` felülírja). Olvashatatlan állapot vagy bármely hiba: átenged.

A mérés korlátja: a sleep nélküli hosszú futást (pl. előtérben futó tesztsor) nem fogja; a szkriptfájlba vagy
változóba rejtett várakozást sem látja; a még futó hívás nincs benne az összegben; egy várakozó parancsnak a
teljes futásideje számít; párhuzamos hívásnál egy-egy frissítés elveszhet. Ismert téves tiltás: a `&`-tel háttérbe tett
csoport vagy `bash -c "sleep 300 …" &`, és az ssh-val fájlba írt (`cat > x.sh <<E`) törzs `sleep`-je várakozásnak számít
(48 óra kb. 4030 valódi hívásán egyszer sem fordult elő); ilyenkor `run_in_background` vagy a Write eszköz kell.

Kézi próba:
    python eszkozok/varakozas_or.py --proba "sleep 300"
"""
import datetime
import json
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

OSSZES_ALAP, EGY_ALAP, ROVID = 600.0, 240.0, 5.0
ELOSZURO = re.compile(r'sleep|tail|wait', re.IGNORECASE)
HEREDOC = re.compile(r"<<-?\s*([\"']?)([A-Za-z_]\w*)\1[^\n]*\n.*?^\s*\2\s*$", re.DOTALL | re.MULTILINE)
HERESTRING = re.compile(r"@([\"'])[ \t]*\r?\n.*?\r?\n\1@", re.DOTALL)
SHELL_ELOTTE = re.compile(r'(?<![\w.-])(?:ssh|(?:ba|z|da|k)?sh)(?![\w.-])')
ELOTAGOK = {'then', 'else', 'elif', 'if', '!', 'time', 'nohup', 'sudo', 'env', 'stdbuf', 'nice', 'setsid',
            'command', 'builtin', 'exec'}
SSH_ARGUMENTUMOS = set('BbcDEeFIiJLlmOopQRSWw')
IDOTARTAM = re.compile(r'^(\d+(?:\.\d*)?|\.\d+)([smhd]?)$')
SZORZO = {'': 1, 's': 1, 'm': 60, 'h': 3600, 'd': 86400}
FOLYTATAS_KOR_MP, FOLYTATAS_TOKEN = 300, 150000
ALAGENS_ID = re.compile(r'(?!local_)[A-Za-z0-9_-]+\Z')
HATTER_ELOSZURO = re.compile(r'background|Monitor started|task-notification|stopped task|Async agent|resumedAgentId')
HATTER_INDUL = (re.compile(r'\ACommand (?:running in background with ID: |was manually backgrounded by user with ID: |'
                           r'(?:was moved|did not complete)[^\n]*?\(ID: )(\w+)'),
                re.compile(r'\AMonitor started \(task (\w+)'),
                re.compile(r'\AAsync agent launched successfully.*?agentId: (\w+)', re.DOTALL),
                re.compile(r'"resumedAgentId":\s*"(\w+)"'))
HATTER_LEALLITVA = re.compile(r'Successfully stopped task: (\w+)')
ERTESITES = re.compile(r'<task-notification>.*?</task-notification>', re.DOTALL)
SZANDEKOS = re.compile(r'\s*folytatás szándékos:[ \t]*\S', re.IGNORECASE)


def kuszob(nev, alap):
    try:
        return float(os.environ.get(nev) or alap)
    except ValueError:
        return alap


def adat_nelkul(parancs):
    """A here-document és here-string törzse adat; kivéve, ha shell vagy ssh kapja."""
    def kiesik(m):
        elotte = parancs_[parancs_.rfind('\n', 0, m.start()) + 1:m.start()]
        if SHELL_ELOTTE.search(elotte):
            return m.group(0)
        return ' \n'
    for minta in (HERESTRING, HEREDOC):
        parancs_ = parancs
        parancs = minta.sub(kiesik, parancs_)
    return parancs


def darabol(szoveg, ps):
    """Egyszerű shell-lexer: (szavak, lezáró jel) szakaszok. Az idézett rész egy szó része marad."""
    escape = '`' if ps else '\\'
    jelek = ';\n|&(){}' + ('' if ps else '`')
    szavak, szo, van = [], [], False
    i, n = 0, len(szoveg)
    while i < n:
        c = szoveg[i]
        if c == escape and i + 1 < n:
            if szoveg[i + 1] not in '\r\n':
                szo.append(szoveg[i + 1])
                van = True
            i += 2
            continue
        if c in '"\'':
            i += 1
            while i < n and szoveg[i] != c:
                if c == '"' and szoveg[i] == escape and i + 1 < n and szoveg[i + 1] in '"\\$`':
                    i += 1
                szo.append(szoveg[i])
                i += 1
            van = True
            i += 1
            continue
        if c == '&' and ((szo and szo[-1] == '>') or szoveg[i + 1:i + 2] == '>'):
            szo.append(c)
            van = True
            i += 1
            continue
        if c.isspace() or c in jelek:
            if van:
                szavak.append(''.join(szo))
                szo, van = [], False
            if c in jelek:
                jel = c
                if c in '&|' and szoveg[i + 1:i + 2] == c:
                    jel = c + c
                    i += 1
                yield szavak, jel
                szavak = []
            i += 1
            continue
        if c == '#' and not van:
            while i < n and szoveg[i] != '\n':
                i += 1
            continue
        szo.append(c)
        van = True
        i += 1
    if van:
        szavak.append(''.join(szo))
    yield szavak, ''


def masodperc(args, ps):
    """A sleep argumentumainak összege mp-ben; None, ha szövegből nem eldönthető."""
    osszeg, szorzo, talalt = 0.0, 1.0, False
    for a in args:
        kis = a.lower()
        if ps and kis.startswith('-'):
            kis = kis.lstrip('-')
            szorzo = 0.001 if kis == 'ms' or kis.startswith('mi') else 1.0
            continue
        if a.startswith(('>', '2>', '1>', '&>')):
            break
        m = IDOTARTAM.match(kis)
        if not m:
            return None
        osszeg += float(m.group(1)) * SZORZO[m.group(2)] * szorzo
        talalt = True
    return osszeg if talalt else None


def varakozasok(parancs, ps=False, ciklusban=False, melyseg=0):
    """A várakozások listája: (fajta, mp vagy None, ciklusban-e)."""
    talalt = []
    if melyseg > 4:
        return talalt
    do_melyseg, kapcsosok, ciklus_jon = 0, [], False
    for szavak, jel in darabol(adat_nelkul(parancs), ps):
        szavak = list(szavak)
        while szavak:
            elso = szavak[0].lower() if ps else szavak[0]
            if elso in ('while', 'until', 'for', 'foreach', 'foreach-object', '%') or (ps and elso == 'do'):
                ciklus_jon = True
                if not ps:
                    do_melyseg += 1
                    if elso == 'for':
                        szavak = []
                        break
                szavak.pop(0)
            elif elso == 'done':
                do_melyseg = max(0, do_melyseg - 1)
                szavak.pop(0)
            elif elso == 'do' or elso in ELOTAGOK or re.match(r'^[A-Za-z_]\w*=', elso):
                szavak.pop(0)
            elif elso == 'timeout':
                szavak.pop(0)
                while szavak and szavak[0].startswith('-'):
                    if szavak.pop(0) in ('-k', '-s') and szavak:
                        szavak.pop(0)
                if szavak:
                    szavak.pop(0)
            else:
                break
        bent = ciklusban or do_melyseg > 0 or any(kapcsosok)
        if szavak:
            nev = szavak[0].replace('\\', '/').rsplit('/', 1)[-1].lower()
            if nev.endswith('.exe'):
                nev = nev[:-4]
            args = szavak[1:]
            hatterben = jel == '&' and not ps
            if nev in ('sleep', 'start-sleep'):
                if not hatterben:
                    talalt.append(('sleep', masodperc(args, ps or nev == 'start-sleep'), bent))
            elif nev == 'tail':
                if any(a.startswith('--follow') or re.match(r'^-[A-Za-z0-9]*[fF]', a) for a in args) and not hatterben:
                    talalt.append(('tail', None, bent))
            elif nev == 'wait' and not ps:
                talalt.append(('wait', None, bent))
            elif nev == 'ssh':
                i = 0
                while i < len(args) and args[i].startswith('-'):
                    i += 2 if len(args[i]) == 2 and args[i][1] in SSH_ARGUMENTUMOS else 1
                if args[i + 1:]:
                    talalt += varakozasok(' '.join(args[i + 1:]), False, bent, melyseg + 1)
            elif nev in ('bash', 'sh', 'zsh', 'dash', 'powershell', 'pwsh', 'wsl', 'eval'):
                belso_ps = nev in ('powershell', 'pwsh')
                if nev == 'eval':
                    talalt += varakozasok(' '.join(args), ps, bent, melyseg + 1)
                elif nev == 'wsl':
                    i = 0
                    while i < len(args) and args[i].startswith('-'):
                        i += 2 if args[i] in ('-d', '-u', '--distribution', '--user', '--cd') else 1
                    talalt += varakozasok(' '.join(args[i:]), False, bent, melyseg + 1)
                else:
                    for i, a in enumerate(args):
                        kis = a.lower()
                        if (kis in ('-c', '-command') if belso_ps else re.match(r'^-[a-z]*c$', kis)):
                            belso = ' '.join(args[i + 1:]) if belso_ps else ''.join(args[i + 1:i + 2])
                            talalt += varakozasok(belso, belso_ps, bent, melyseg + 1)
                            break
        if ps and jel == '{':
            kapcsosok.append(ciklus_jon)
            ciklus_jon = False
        elif ps and jel == '}' and kapcsosok:
            kapcsosok.pop()
    return talalt


def szamit(talalt):
    """Azok a várakozások, amelyek számítanak (az 5 mp alatti, cikluson kívüli sleep nem)."""
    return [t for t in talalt if t[0] != 'sleep' or t[2] or t[1] is None or t[1] >= ROVID]


def allapot_ut(bemenet, mappa):
    if not mappa:
        mappa = os.environ.get('PARDES_VARAKOZAS_MAPPA')
    if not mappa:
        import tempfile
        mappa = os.path.join(tempfile.gettempdir(), 'pardes_varakozas')
    nev = re.sub(r'[^A-Za-z0-9_-]', '_', '%s__%s' % (bemenet.get('session_id', ''), bemenet['agent_id']))
    return os.path.join(mappa, nev[:150] + '.json')


def olvas(ut):
    """Az állapot; hiányzó fájlnál üres, sérültnél kivétel."""
    try:
        with open(ut, encoding='utf-8') as f:
            a = json.load(f)
    except FileNotFoundError:
        return {'osszes': 0.0, 'fut': {}}
    return {'osszes': float(a['osszes']), 'fut': dict(a['fut'])}


def ir(ut, allapot):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    ideiglenes = '%s.%d' % (ut, os.getpid())
    with open(ideiglenes, 'w', encoding='utf-8') as f:
        json.dump(allapot, f)
    os.replace(ideiglenes, ut)


def elutasitas(ok):
    teendo = ('Teendő: a futás a háttérben menjen (`run_in_background`); írd fájlba, mit kell a végén megnézni, a naplót '
              'és a vége jelét, és fejezd be a munkádat. A várakozás a hívó háttérparancsa (`eszkozok/gepsor_var.py`), az '
              'eredményt friss alágens értékeli. (F241, eszkozok/varakozas_or.py)')
    return tilt('%s %s' % (ok, teendo))


def tilt(ok):
    return {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                   'permissionDecisionReason': ok}}


def utolso_valasz_ideje(atirat, farok):
    """Az átirat végén az utolsó `assistant` sor ideje (epoch mp) vagy None."""
    with open(atirat, 'rb') as f:
        f.seek(max(0, os.path.getsize(atirat) - farok))
        sorok = f.read().decode('utf-8', errors='replace').split('\n')
    for sor in reversed(sorok):
        try:
            adat = json.loads(sor)
            if adat['type'] == 'assistant':
                return datetime.datetime.fromisoformat(adat['timestamp'].replace('Z', '+00:00')).timestamp()
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
    return None


def _blokkok(sor):
    c = (sor.get('message') or {}).get('content')
    if isinstance(c, str):
        return [{'type': 'text', 'text': c}]
    return [b for b in c if isinstance(b, dict)] if isinstance(c, list) else []


def _szoveg(c):
    """Szöveg vagy tartalomblokk-lista `text` blokkjai összefűzve."""
    if isinstance(c, str):
        return c
    return '\n'.join(str(b.get('text', '')) for b in c if isinstance(b, dict)) if isinstance(c, list) else ''


def fuggo_hatterfutas(atirat):
    """A teljes átiratban elindult, lezáró jel nélkül maradt háttérfutások azonosítói."""
    fuggo = set()
    with open(atirat, encoding='utf-8', errors='replace') as f:
        for sor in f:
            if not HATTER_ELOSZURO.search(sor):
                continue
            try:
                adat = json.loads(sor)
                tipus = adat['type']
                if tipus == 'user':
                    tartalom = adat['message']['content']
                elif tipus == 'attachment' and adat['attachment'].get('type') == 'queued_command':
                    tartalom = adat['attachment'].get('prompt')
                else:
                    continue
            except (ValueError, KeyError, TypeError, AttributeError):
                continue
            for e in ERTESITES.findall(_szoveg(tartalom)):
                if '<status>' in e or '<event>[Monitor expired' in e:
                    fuggo -= set(re.findall(r'<task-id>(\w+)</task-id>', e))
            for b in tartalom if tipus == 'user' and isinstance(tartalom, list) else ():
                if not isinstance(b, dict) or b.get('type') != 'tool_result':
                    continue
                valasz = _szoveg(b.get('content')).lstrip()
                for minta in HATTER_INDUL:
                    m = minta.search(valasz[:600])
                    if m:
                        fuggo.add(m.group(1))
                if valasz.startswith('{'):
                    fuggo -= set(HATTER_LEALLITVA.findall(valasz[:300]))
    return fuggo


def befejezett(atirat, farok):
    """True csak akkor, ha az átirat bizonyítja, hogy az alágens futása lezárult (l. a docstring „Befejezett” szakasza)."""
    return lezarult(atirat, farok) and not fuggo_hatterfutas(atirat)


def lezarult(atirat, farok):
    """True, ha az átirat utolsó `user`/`assistant` sora körzárás, sikeres átadás vagy megszakítás."""
    with open(atirat, 'rb') as f:
        f.seek(max(0, os.path.getsize(atirat) - farok))
        sorok = f.read().decode('utf-8', errors='replace').split('\n')
    utolso, atadasok = None, None
    for sor in reversed(sorok):
        try:
            adat = json.loads(sor)
            if adat['type'] not in ('user', 'assistant'):
                continue
        except (ValueError, KeyError, TypeError):
            continue
        if utolso is None:
            utolso = adat
            blokkok = _blokkok(adat)
            if adat['type'] == 'assistant':
                return ((adat.get('message') or {}).get('stop_reason') in ('end_turn', 'stop_sequence')
                        and not any(b.get('type') == 'tool_use' for b in blokkok))
            if any(str(b.get('text', '')).startswith('[Request interrupted by user') for b in blokkok):
                return True
            atadasok = {b.get('tool_use_id') for b in blokkok if b.get('type') == 'tool_result' and not b.get('is_error')}
            if not atadasok:
                return False
        elif any(b.get('type') == 'tool_use' and b.get('name') == 'SubagentHandback' and b.get('id') in atadasok
                 for b in _blokkok(adat)):
            return True
    return False


def folytatas(bemenet, most):
    """`SendMessage` egy befejezett, 5 percnél régebben hallgató, nagy kontextusú alágensnek: elutasítás, különben None."""
    be, atirat = bemenet.get('tool_input'), bemenet.get('transcript_path')
    if not isinstance(be, dict) or not atirat:
        return None
    cel = be.get('to')
    if not isinstance(cel, str) or not ALAGENS_ID.match(cel) or SZANDEKOS.match(str(be.get('message') or '')):
        return None
    ut = os.path.join(os.path.splitext(atirat)[0], 'subagents', 'agent-%s.jsonl' % cel)
    if not os.path.isfile(ut):
        return None
    import kontextus_figyelo as kf
    tokenek = kf.utolso_adatok(ut, True)[0]
    ido = utolso_valasz_ideje(ut, kf.OLVASOTT_FAROK)
    if not tokenek or ido is None or tokenek <= FOLYTATAS_TOKEN or most - ido <= FOLYTATAS_KOR_MP:
        return None
    if not befejezett(ut, kf.OLVASOTT_FAROK):
        return None
    return tilt('Ez az alágens befejezte a futását, %d perce hallgat, %d ezer tokennel: a folytatás a teljes kontextusát újratölti. Indíts friss '
                'alágenst a jegyzetfájllal. Szándékos kivételnél az üzenet első sora: `folytatás szándékos: <ok>`. (F241, '
                'eszkozok/varakozas_or.py)' % ((most - ido) // 60, tokenek // 1000))


def feldolgoz(nyers, most=None, mappa=None):
    """A hook-bemenet (bájtok) feldolgozása; a kimenet szótár (elutasítás) vagy None (átenged)."""
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict):
            return None
        eszkoz_nev = bemenet.get('tool_name')
        if eszkoz_nev == 'SendMessage' and bemenet.get('hook_event_name', 'PreToolUse') == 'PreToolUse':
            return folytatas(bemenet, time.time() if most is None else most)
        if not bemenet.get('agent_id'):
            return None
        if eszkoz_nev not in ('Bash', 'PowerShell'):
            return None
        eszkoz = bemenet.get('tool_input')
        if not isinstance(eszkoz, dict) or eszkoz.get('run_in_background'):
            return None
        parancs = eszkoz.get('command')
        if not isinstance(parancs, str) or not ELOSZURO.search(parancs):
            return None
        kulcs = str(bemenet.get('tool_use_id') or parancs[:200])
        ido = time.time() if most is None else most
        ut = allapot_ut(bemenet, mappa)
        if str(bemenet.get('hook_event_name', 'PreToolUse')).startswith('PostToolUse'):
            allapot = olvas(ut)
            kezdet = allapot['fut'].pop(kulcs, None)
            if kezdet is not None:
                allapot['osszes'] += max(0.0, ido - float(kezdet))
                ir(ut, allapot)
            return None
        talalt = szamit(varakozasok(parancs, eszkoz_nev == 'PowerShell'))
        if not talalt:
            return None
        egy = kuszob('PARDES_VARAKOZAS_EGY_MP', EGY_ALAP)
        for fajta, mp, bent in talalt:
            if fajta == 'sleep' and not bent and mp is not None and mp > egy:
                return elutasitas('Egyetlen %d mp-es sleep: a határ %d mp.' % (mp, egy))
        allapot = olvas(ut)
        hatar = kuszob('PARDES_VARAKOZAS_OSSZES_MP', OSSZES_ALAP)
        if allapot['osszes'] >= hatar:
            return elutasitas('Az alágens eddig %d mp-et várt, a keret %d mp.' % (allapot['osszes'], hatar))
        allapot['fut'][kulcs] = ido
        ir(ut, allapot)
        return None
    except Exception:  # a kapu soha nem akasztja meg a munkát a saját hibája miatt
        return None


def main(argv):
    if len(argv) >= 3 and argv[1] == '--proba':
        nyers = json.dumps({'tool_name': 'Bash', 'agent_id': 'proba', 'tool_input': {'command': argv[2]}}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    kimenet = feldolgoz(nyers)
    if kimenet:
        sys.stdout.write(json.dumps(kimenet, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
