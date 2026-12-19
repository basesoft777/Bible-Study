#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
inditas_fugges_or.py -- gépi kapu: a gazdaindító prompt tartalmazza az indítás előtti függés-sort.

Claude Code PreToolUse-hook az `mcp__ccd_session__start_session` hívásra. Szabály (a szerkesztő, 2026-12-19, a „Elkészüljön az
indítás előtti függés-ellenőrzés (ügynök, sor a gazda-indítóban, kapu)?” kérdésre: „Igen, készüljön”; váz: `.claude/commands/gazda-indit.md`
5. pont; ügynök: `.claude/agents/inditas-tervezo.md`): ha a `prompt` első nem üres sora `alap:`-tal kezdődik (gazdaindítás), a promptban kell
egy `Függés:` kezdetű sor a három taggal: `main-en kell: <érték>`, `lapot generál: igen|nem`, `ütközik: <érték>`.
`proposal_id`-s hívás (kész javaslat indítása), az „Orkesztrátor…” című hívás (csere-utód; `MUNKAMENET.md` DT952 szerint ez is `alap:`-pal indul), nem gazdaindító prompt, `prompt` nélküli hívás és értelmezhetetlen bemenet átmegy.
Hibánál elutasít (JSON `permissionDecision: deny`, 0-s kilépés), magyar üzenettel.

Kézi próba:
    python eszkozok/inditas_fugges_or.py --proba "alap: a szerkesztő, 2026-12-19: „…”\nFüggés: main-en kell: semmi; lapot generál: nem; ütközik: nem."
"""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZ = 'mcp__ccd_session__start_session'
MINTA = 'Függés: main-en kell: <ág/PR vagy semmi>; lapot generál: igen/nem; ütközik: <ág vagy nem>.'
# a sor eleje: számozás, félkövér jel és az ügynök „<szál címe> — ” előtagja is megengedett
FUGGES_SOR = re.compile(r'^\s*(?:\d+[.)]\s*)?[*_]*(?:[^;:\n]{0,100}?[—–-]\s*)?[*_]*Függés\s*:', re.IGNORECASE)
TAGOK = (
    ('main-en kell:', re.compile(r'main-en\s+kell\s*:\s*[^;\s.<][^;<>]*', re.IGNORECASE)),
    ('lapot generál: igen/nem', re.compile(r'lapot\s+generál\s*:\s*(igen|nem)\b(?!\s*/)', re.IGNORECASE)),
    ('ütközik:', re.compile(r'ütközik\s*:\s*[^;\s.<][^;<>]*', re.IGNORECASE)),
)


CIM_KIVETEL = re.compile(r'^\s*orkesztrátor', re.IGNORECASE)  # csere-utód: nincs mit függés szerint sorrendezni


def gazdaindito(prompt):
    for sor in prompt.splitlines():
        if sor.strip():
            return sor.strip().lower().startswith('alap:')
    return False


def vizsgal(prompt):
    """None, ha rendben; egyébként a magyar elutasító üzenet."""
    if not gazdaindito(prompt):
        return None
    sorok = [s for s in prompt.splitlines() if FUGGES_SOR.match(s)]
    if not sorok:
        hiba = 'hiányzik a `Függés:` sor'
    else:
        hianyzo = [nev for nev, re_ in TAGOK if not any(re_.search(s) for s in sorok)]
        if not hianyzo:
            return None
        hiba = 'a `Függés:` sorból hiányzik vagy üres: %s' % ', '.join(hianyzo)
    return ('A gazdaindító prompt nem felel meg a szabálynak (.claude/commands/gazda-indit.md 5. pont): %s. '
            'Teendő: futtasd az `inditas-tervezo` ügynököt az induló szálakra (egy hívás), a sorrendet kérdezd meg a szerkesztőtől, '
            'ha main-függés vagy lapgenerálás áll; a prompt a 4. (Munkafa) pont után tartalmazza: „%s”; és hívd újra.' % (hiba, MINTA))


def feldolgoz(nyers):
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict) or bemenet.get('tool_name') != ESZKOZ:
            return None
        eszkoz = bemenet.get('tool_input')
        if not isinstance(eszkoz, dict) or eszkoz.get('proposal_id'):
            return None
        cim = eszkoz.get('title')
        if isinstance(cim, str) and CIM_KIVETEL.match(cim):
            return None
        prompt = eszkoz.get('prompt')
        if not isinstance(prompt, str):
            return None
        return vizsgal(prompt)
    except Exception:
        return None


def main(argv):
    if len(argv) >= 3 and argv[1] == '--proba':
        nyers = json.dumps({'tool_name': ESZKOZ, 'tool_input': {'prompt': argv[2].replace('\\n', '\n')}}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    uzenet = feldolgoz(nyers)
    if uzenet:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': uzenet}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
