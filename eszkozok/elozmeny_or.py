#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
elozmeny_or.py -- gépi kapu: új felmérést, leltárt, kutatást kérő indítás előtt kötelező az `Előzmény:` sor.

Claude Code PreToolUse-hook a `start_session` és az `Agent` (régi nevén `Task`) hívásra. A szabály (a szerkesztő, 2027-01-02: „ismét olyan ami
már elvégeztünk”; a kapura: „Igen, készüljön”) helye: `.claude/commands/gazda-indit.md` 6. pont. A sor a promptban, a `background`-ban vagy
a briefben áll:
    Előzmény: keresve: <szavak>; kész: <fájl vagy „nincs”>; hiányzik: <mi hiányzik pontosan>
Elutasít, ha a sor hiányzik vagy kitöltetlen; ha a `kész` fájlja nem létezik; és ha a sor „nincs”-et mond, de a hook saját keresése
(`eszkozok/elozmeny.py`, a feladat saját briefje nélkül) talál valamit: ilyenkor a találat fájlja kerül a `kész` mezőbe, a `hiányzik`-ba az, ami abból hiányzik. „Nincs” csak
legalább két megnevezéssel írható: a kész adatfelmérést az „adatkínálat” szó nem találja meg, az „adatblokk” igen.

Mikor kér a hívás felmérést (a szavak a 2026-12-25 utáni 707 hívás átiratán kimérve; 18 fogás, 1 téves; a részletek a döntéstételben):
  * `Agent`: a leírás (description) mondja (felmérés, leltár, feltérképezés, kutatás), vagy a prompt első fele ezt kéri („Csak olvasó felmérés”, „Mérd fel …”);
  * `start_session`: a cím, a prompt, a `background` vagy a megnevezett brief szövege; itt a „gyűjtsd ki”, „összegyűjteni”, „tárd fel”, „leltár” is.
Nem kér (átmegy): ellenőr-, kódoló- és kereső-szerepű alágens; javítás, ellenőrzés, ítélet, újramérés, takarítás, a gép vagy a VPS állapota, már kész anyag
előkeresése; kapitány-utód; idézetben, tagadva („új felmérés nem kell”) vagy múlt időben említett felmérés. A puszta „mérd”, „mérés”
nem kiváltó szó: a meglévő mérő újrafuttatását jelenti. `proposal_id`-s, prompt nélküli és értelmezhetetlen hívás átmegy.
Hookhiba soha nem állít meg munkát: átenged, és figyelmeztet.

Kézi próba:
    python eszkozok/elozmeny_or.py --proba "<leírás>" "<prompt>"      (Agent-hívásként)
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

INDITAS = 'mcp__ccd_session__start_session'
ALAGENS = ('Agent', 'Task')
GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MINTA = 'Előzmény: keresve: <szavak>; kész: <fájl vagy „nincs”>; hiányzik: <mi hiányzik pontosan>'
PARANCS = 'python eszkozok/elozmeny.py keres <szavak>, <más néven>'

# szerep szerint soha nem új felmérés
SZEREP_KIVETEL = ('fuggetlen-ellenor', 'allitas-ellenor', 'szamlalo-ellenor', 'hatar-ellenor', 'atirat-ellenor', 'biralo', 'lektor', 'inditas-tervezo',
                  'allapot-felmero', 'hibaok-kereso', 'lexikai-scan', 'kodolo-sonnet', 'web-fetch', 'claude-code-guide', 'statusline-setup')
# a cím vagy a leírás szerint nem új felmérés
CIM_KIVETEL = re.compile(r'kapitány|orkesztrátor|ellenőr|javít|javítókör|bírál|ítélet|lektor|újramér|utómér|takarít|törölhető|meghajtó|tárhely|\bVPS\b|\bCI\b|'
                         r'szivárgás|feldagadt|előkeres|megkeres|kimentés|előzmény|haladás|beírás|lezárás', re.I)
CIM_JEL = re.compile(r'(?<!állapot)felmérés(?!ek|i\b)|leltár(?!hoz|ból|ba\b)|feltérképez|kutatás(?!ok)', re.I)
# egyértelmű felkérés a szövegben (mindkét eszköznél)
KERES_JEL = re.compile(r'csak olvasó felmérés(?!\s*\(20)|webes (?:felmérés|kutatás)|mérd f[eö]l|(?<!ne )térképezd f[eö]l|készíts[^.\n]{0,40}(?:leltárt|felmérést)', re.I)
# a gazdaindítás szövegében ez is felkérés
GAZDA_JEL = re.compile(r'(?<![\w-])felmérés\b(?!\s*\(20| szerint)|tárd fel|gyűjtsd (?:ki|össze)|összegyűjteni|kigyűjtés|(?<![\w-])leltár\W{0,4}[:(]|leltárt|kutasd', re.I)
TAGADAS = re.compile(r'(?:\b(?:ne|se|sem|nincs|nem|ne csak|egy)\s+(?:új\s+|csak olvasó\s+)?(?:felmérés|leltár|kutatás)\w*)|'
                     r'(?:felmérés|leltár|kutatás)\w*\s+(?:nem|nincs|nélkül|tilos|kész)\b|'
                     r'felmérés,? [^.\n]{0,40}alágensben', re.I)   # az utolsó: a „Menet” munkamód-mondata
IDEZET = re.compile(r'„[^„”]{0,400}”')
MD_UT = re.compile(r'(?:[A-Za-z]:[\\/]|[\w.~/-])[^\s`\'"”„;,()<>|]*\.md')
BRIEF_MAX = 60000   # karakter

SOR = re.compile(r'Előzmény\s*:[\s*_`]*keresve\s*:\s*(.+?)\s*;\s*kész\s*:\s*(.+?)\s*;\s*hiányzik\s*:\s*(\S.*)', re.I)
JELOLO = '`*_„"”“\'’ \t'


def briefek(szoveg):
    """A szövegben megnevezett, olvasható helyi briefek teljes útja (a fájlnév vagy a sor mondja, hogy brief vagy feladat)."""
    ki = []
    for sor in szoveg.splitlines():
        for m in MD_UT.finditer(sor):
            if os.path.basename(m.group(0)) in ('FELADATOK.md', 'NYITOTT_FELADATOK.md') or not re.search(r'brief|feladat|kiírás', os.path.basename(m.group(0)) + ' ' + sor[:m.start()], re.I):
                continue
            ut = os.path.join(GYOKER, m.group(0))   # abszolút útnál a GYOKER kiesik
            if os.path.isfile(ut) and ut not in ki:
                ki.append(ut)
    return ki


def felmerest_ker(eszkoz, be, szoveg):
    """A kiváltó szó, ha a hívás új felmérést kér; különben None. `szoveg`: prompt + background + a briefek szövege."""
    cim = str(be.get('title') or be.get('description') or '')
    if be.get('subagent_type') in SZEREP_KIVETEL or CIM_KIVETEL.search(cim):
        return None
    m = CIM_JEL.search(cim)
    if m:
        return m.group(0)
    tiszta = TAGADAS.sub(' ', IDEZET.sub(' ', szoveg))
    if eszkoz in ALAGENS:
        m = KERES_JEL.search(tiszta[:max(400, len(tiszta) // 2)])
    else:
        m = KERES_JEL.search(tiszta) or GAZDA_JEL.search(tiszta)
    return m.group(0) if m else None


def letezik(ertek):
    """A `kész` mező fájlja létezik-e: a mező egésze vagy az első szava, a repó, a tudástár gyökeréhez képest vagy abszolút úton."""
    import elozmeny
    ertek = ertek.strip(JELOLO)
    for jelolt in (ertek, (ertek.split() or [''])[0].strip(JELOLO + ',.')):
        if jelolt and any(os.path.isfile(os.path.join(g, jelolt)) for g in (GYOKER, elozmeny.TUDASTAR)):
            return True
    return False


def sor_hiba(szoveg, sajat_briefek):
    """None, ha van jó `Előzmény:` sor; különben a hiba."""
    import elozmeny
    hiba = 'hiányzik az `Előzmény:` sor'
    for szavak, kesz, hianyzik in SOR.findall(szoveg):
        if any(x.strip(JELOLO).startswith(('<', '…', '...')) for x in (szavak, kesz, hianyzik)):
            hiba = 'az `Előzmény:` sor kitöltetlen'
        elif not elozmeny.tovek(szavak):
            hiba = 'a `keresve` mezőben nincs témaszó (a „felmérés”, „leltár” önmagában nem téma)'
        elif re.match(r'nincs\b', kesz.strip(JELOLO), re.I):
            if len(elozmeny.csoportok(szavak)) < 2:
                hiba = '„nincs” csak legalább két, vesszővel elválasztott megnevezésre írható (a mai téma más néven is állhat: „adatkínálat, adatblokk”)'
                continue
            talalat = elozmeny.keres(szavak, kihagy=sajat_briefek)
            if not talalat:
                return None
            hiba = ('a sor szerint „nincs” előzmény, de a keresés („%s”) ezt találta:\n%s\nNézd meg, és ha egyik sem fedi le a feladatot, a legközelebbit írd '
                    'a `kész` mezőbe, a `hiányzik`-ba pedig, ami abból hiányzik' % (szavak, elozmeny.sorok(talalat)))
        elif not letezik(kesz):
            hiba = 'a `kész` mező fájlja nem létezik: %s (a repó gyökeréhez képest vagy teljes úttal add meg; több fájlnál a legfontosabb az első)' % kesz
        else:
            return None
    return hiba


def vizsgal(eszkoz, be):
    """None, ha rendben; egyébként a magyar elutasító üzenet."""
    if not isinstance(be.get('prompt'), str) or be.get('proposal_id'):
        return None
    szoveg = be['prompt'] + '\n' + str(be.get('background') or '')
    sajat = briefek(szoveg)
    for ut in sajat:
        with open(ut, encoding='utf-8', errors='replace') as f:
            szoveg += '\n' + f.read(BRIEF_MAX)
    jel = felmerest_ker(eszkoz, be, szoveg)
    if not jel:
        return None
    hiba = sor_hiba(szoveg, sajat)
    if not hiba:
        return None
    return ('Új felmérés indul („%s”), de %s. Előbb nézd meg, mi van kész: `%s`. Utána a promptba vagy a briefbe egy sor: „%s”. '
            '(eszkozok/elozmeny_or.py; a szabály: .claude/commands/gazda-indit.md 6. pont.)' % (jel, hiba, PARANCS, MINTA))


def feldolgoz(nyers):
    """(elutasító üzenet vagy None, figyelmeztetés vagy None)."""
    try:
        bemenet = json.loads(nyers or b'{}')
        eszkoz = bemenet.get('tool_name')
        if eszkoz != INDITAS and eszkoz not in ALAGENS:
            return None, None
        return vizsgal(eszkoz, bemenet.get('tool_input') or {}), None
    except Exception as e:
        return None, 'Az előzmény-kapu (eszkozok/elozmeny_or.py) hibára futott, a hívást átengedte: %s: %s' % (type(e).__name__, e)


def main(argv):
    if len(argv) >= 4 and argv[1] == '--proba':
        nyers = json.dumps({'tool_name': 'Agent', 'tool_input': {'description': argv[2], 'prompt': argv[3].replace('\\n', '\n')}}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    tilt, figy = feldolgoz(nyers)
    if tilt:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': tilt}}, ensure_ascii=False))
    elif figy:
        print(figy, file=sys.stderr)
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'additionalContext': figy}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
