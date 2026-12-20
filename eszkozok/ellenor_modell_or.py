#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ellenor_modell_or.py -- gépi kapu: az ellenőr subagent mindig Opus; minden más agent a definíciója modellcsaládján.

Claude Code PreToolUse-hook az `Agent` (régi nevén `Task`) eszközre. Két szabály, mindkettő deny (JSON `permissionDecision: deny`,
0-s kilépés, magyar üzenettel), ha a hívás `model` mezője meg van adva:
1. Ellenőr-szerepű `subagent_type` (OPUS_ELLENOROK): a `model` csak `opus` lehet (a szerkesztő, 2026-12-13: „az ellenőr mindig opus”).
   Kivétel (D44, a szerkesztő, 2026-12-20): a `fuggetlen-ellenor` `model: sonnet`-tel is indulhat, de csak ha az alágens promptja
   tartalmaz egy `kockázat: adat-minta` sort (a PR kockázati osztálya; `.claude/commands/pr-kor.md` 3. lépés); az `allitas-ellenor` marad Opus.
   Csak ennél: ha az ügynök-definíció `model` mezője nem `opus`, a stderr-re figyelmeztet (nem blokkol).
2. Minden más agent: ha van `.claude/agents/<név>.md` `model:` mezővel, a hívás `model` családja (haiku/sonnet/opus/fable) ugyanaz kell legyen.
Modell nélkül átenged (a definíció érvényes). Értelmezhetetlen bemenetnél átenged. A szabály helye: `CSAPDAK.md` „Hol áll egy szabály”,
az alágens-modell sora (a szerkesztő, 2026-12-14).

Kézi próba:
    python eszkozok/ellenor_modell_or.py --proba fuggetlen-ellenor sonnet "kockázat: adat-minta"   (a 4. argumentum a prompt)
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = ('Agent', 'Task')
OPUS_ELLENOROK = ('fuggetlen-ellenor', 'allitas-ellenor')  # a definíciójuk `model: opus` (DT879)
SONNET_ENGEDELYES = 'fuggetlen-ellenor'   # D44: adat-PR mintavételes ellenőre Sonnet is lehet
KOCKAZAT_SOR = re.compile(r'^[ \t]*kockázat:[ \t]*adat-minta[ \t]*$', re.MULTILINE)
UGYNOK_MAPPA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.claude', 'agents')


def definicio_modellje(nev, mappa=UGYNOK_MAPPA):
    """Az ügynök-definíció `model` mezője, vagy None, ha nem olvasható."""
    try:
        with open(os.path.join(mappa, nev + '.md'), encoding='utf-8-sig') as f:
            szoveg = f.read()
        fm = re.match(r'\A\s*---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)', szoveg, re.DOTALL)
        m = re.search(r'^model:[ \t]*(\S+)', fm.group(1), re.MULTILINE) if fm else None
        if not m:
            m = re.search(r'^model:[ \t]*(\S+)', szoveg, re.MULTILINE)  # tartalék: nincs záró `---` vagy nincs benne `model:`
        return m.group(1).strip('"\'').lower() if m else None
    except Exception:
        return None


def opus_e(modell):
    """Igaz, ha a (idézőjel nélküli, kisbetűs) érték `opus`, `opus[…]` vagy `claude-opus-…` (pl. `claude-opus-5-5`, `opus[1m]`)."""
    m = modell.strip().strip('"\'').strip().lower()
    return re.fullmatch(r'(?:claude-)?opus(?:-[0-9][0-9a-z.-]*)?(?:\[[0-9a-z]+\])?', m) is not None


def csalad(modell):
    """A modellcsalád (`haiku`/`sonnet`/`opus`/`fable`) a `opus_e` mintája szerint (`sonnet`, `claude-sonnet-5-5`, `sonnet[1m]`); különben None."""
    m = str(modell).strip().strip('"\'').strip().lower()
    r = re.fullmatch(r'(?:claude-)?(haiku|sonnet|opus|fable)(?:-[0-9][0-9a-z.-]*)?(?:\[[0-9a-z]+\])?', m)
    return r.group(1) if r else None


def definicio_eltereset(tipus, modell, mappa=UGYNOK_MAPPA):
    """Elutasító üzenet, ha a megadott `model` családja eltér az ügynök-definíció `model:` családjától (F241); különben None."""
    if not isinstance(tipus, str) or not tipus or not isinstance(modell, str) or not modell.strip().strip('"\'').strip():
        return None
    dm = definicio_modellje(tipus, mappa)
    df, hf = csalad(dm) if dm else None, csalad(modell)
    if df is None or hf is None or df == hf:
        return None
    return ('A `%s` ügynök-definíciója `model: %s`, a hívás `model` mezője „%s” (CSAPDAK.md „Hol áll egy szabály”, '
            'az alágens-modell sora: az alágens modellje az agent-definícióé). Teendő: hagyd el a `model` mezőt, vagy add meg: `%s`; és hívd újra.'
            % (tipus, dm, modell, df))


def vizsgal(tipus, modell, mappa=UGYNOK_MAPPA, prompt=None):
    """(elutasító üzenet vagy None, figyelmeztetés vagy None). `prompt`: az alágens promptja (a D44 sonnet-kivételhez)."""
    if tipus not in OPUS_ELLENOROK:
        return definicio_eltereset(tipus, modell, mappa), None
    figy = None
    dm = definicio_modellje(tipus, mappa)
    if dm is not None and dm != 'opus':
        figy = 'FIGYELEM: a `%s` ügynök-definíciója `model: %s`, a szabály szerint `opus` kell (a szerkesztő, 2026-12-13).' % (tipus, dm)
    if isinstance(modell, str) and modell.strip().strip('"\'').strip() and not opus_e(modell):
        if (tipus == SONNET_ENGEDELYES and csalad(modell) == 'sonnet' and isinstance(prompt, str)
                and KOCKAZAT_SOR.search(prompt)):
            return None, figy   # D44: `kockázat: adat-minta` a promptban -> Sonnet-ellenőr
        return ('A `%s` ügynök mindig Opus (a szerkesztő, 2026-12-13: „az ellenőr mindig opus”; MUNKAMENET.md '
                '„Modell-ellenőrzés szerepenként”): a hívás `model` mezője „%s”. Teendő: hagyd el a `model` mezőt '
                '(a definíció `model: opus`), vagy add meg: `opus`; és hívd újra. (Kivétel, D44: a `fuggetlen-ellenor` `sonnet`-tel csak akkor, '
                'ha a prompt tartalmaz egy `kockázat: adat-minta` sort.)' % (tipus, modell)), figy
    return None, figy


def feldolgoz(nyers):
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict) or bemenet.get('tool_name') not in ESZKOZOK:
            return None, None
        eszkoz = bemenet.get('tool_input')
        if not isinstance(eszkoz, dict):
            return None, None
        return vizsgal(eszkoz.get('subagent_type'), eszkoz.get('model'), prompt=eszkoz.get('prompt'))
    except Exception:
        return None, None


def main(argv):
    if len(argv) >= 3 and argv[1] == '--proba':
        mezok = {'subagent_type': argv[2]}
        if len(argv) >= 4:
            mezok['model'] = argv[3]
        if len(argv) >= 5:
            mezok['prompt'] = argv[4]
        nyers = json.dumps({'tool_name': 'Agent', 'tool_input': mezok}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    uzenet, figy = feldolgoz(nyers)
    if figy:
        sys.stderr.write(figy + '\n')
    if uzenet:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': uzenet}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
