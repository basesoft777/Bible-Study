#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
inditas_fugges_or.py -- gépi kapu: a gazdaindító prompt tartalmazza az indítás előtti függés-sort.

Claude Code PreToolUse-hook az `mcp__ccd_session__start_session` hívásra. Szabály (a szerkesztő, 2026-12-19, a „Elkészüljön az
indítás előtti függés-ellenőrzés (ügynök, sor a gazda-indítóban, kapu)?” kérdésre: „Igen, készüljön”; váz: `.claude/commands/gazda-indit.md`
5. pont; ügynök: `.claude/agents/inditas-tervezo.md`): ha a `prompt` első nem üres sora `alap:`-tal kezdődik (gazdaindítás), a promptban kell
egy `Függés:` kezdetű sor a három taggal: `main-en kell: <érték>`, `lapot generál: igen|nem`, `ütközik: <érték>`.
`proposal_id`-s hívás (kész javaslat indítása), az „Orkesztrátor…” című hívás (csere-utód; `MUNKAMENET.md` DT952 szerint ez is `alap:`-pal indul), nem gazdaindító prompt, `prompt` nélküli hívás és értelmezhetetlen bemenet átmegy.
Tervlépésnél (a forrás: a brief 3. pontja és az orkesztrátor terv 3.21: „a `Függés:` sor a `241 KI<n>` lépésre hivatkozzon, és a hook a
táblából ellenőrizzen”) a sor a lépésre hivatkozik a `Függés:` jelző előtt (`241 KI3 — Függés: main-en kell: …`; minta: a `eszkozok/feladatok.py`
`JAVASLAT_TERVSOR`-ja), és a hook az `adat/terv_lepesek.tsv`-t olvassa (split('\\t'), gh nélkül, gyors): elutasít, ha a lépés nem létezik, `kesz` /
`elvetve` (kész lépést nem indítunk), vagy a táblai `fugg`-jában nem-`kesz` lépés áll, amely a `main-en kell:` részben nem „<lépés> kész”-ként
szerepel (az élő PR-állapotot a `eszkozok/terv_futtat.py` adja: a „KIx kész (élő …)” alakot elfogadja). Készenléti indításnál (a prompt
tartalmaz „Várj a kapitány jelére” sort) a függés teljesülését nem vizsgálja, a lépés létezését és nem-kész voltát igen. Hivatkozás nélküli
`Függés:` sor a fenti szabály szerint marad (a tervlépés nem kötelező).
Menet-sor tervlépésnél (F241 D54, a KU12 terve `naplok/F241_KU12_TERV_2026-12-21.md` 4. pont KU12.2; mért kár: #1351–#1353, 3 fölösleges
újraellenőrzés): ha a prompt `Függés:` sora tervlépésre hivatkozik, kell egy `Menet:` kezdetű sor is, amely a terv saját ellenőrzési rendjére
hivatkozik (`naplok/…md` tervútvonal; F241 D46 4.), és az általános `/elteres` K-sora (`a körkorlát az /elteres K-szabálya`, `/elteres K=2`)
nincs benne; a tagadó említés („K-sora itt nem áll”, „K-sora nélkül”, „nem érvényes”) nem számít K-sornak. Hivatkozás nélküli `Függés:` sornál nem fut (ott a gazda-indit.md 7. pont (b) esete érvényes); a táblaolvasás előtt fut, tábla nélkül is.
Hibánál elutasít (JSON `permissionDecision: deny`, 0-s kilépés), magyar üzenettel.

Hosszkorlát (F241-NEGY-KAPU, a szerkesztő, 2026-12-20: „ebből legyen szabály”): a `prompt` 1500 karakter fölött elutasítva
(`proposal_id`-s hívás kivétel): a brief a közös mappába kerül fájlba, a prompt csak az `alap:` sort, a `Függés:` sort és a brief útját hordozza.

Kézi próba:
    python eszkozok/inditas_fugges_or.py --proba "alap: a szerkesztő, 2026-12-19: „…”\nFüggés: main-en kell: semmi; lapot generál: nem; ütközik: nem."
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZ = 'mcp__ccd_session__start_session'
TERVSOR = re.compile(r'(?<![\w])#?(\d{2,4})\s+([A-Z]{1,3}\d+[a-z]?)(?![\w])')   # mint a feladatok.py JAVASLAT_TERVSOR-ja
TABLA = ('adat', 'terv_lepesek.tsv')
KESZENLET = 'Várj a kapitány jelére'
PROMPT_MAX = 1500   # karakter; fölötte a brief fájlba való (a szerkesztő, 2026-12-20)
HOSSZ_UZENET = ('A `start_session` prompt %d karakter, a határ %d: a briefet a közös mappába írd, és az útját add át. '
                'A prompt csak az `alap:` sort, a `Függés:` sort és a brief útját hordozza (a szerkesztő, 2026-12-20: „ebből legyen szabály”).')
GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MINTA = 'Függés: main-en kell: <ág/PR vagy semmi>; lapot generál: igen/nem; ütközik: <ág vagy nem>.'
# a `Függés:` jelzőtől a sor végéig tart a tartalom; a sor előtagja (számozás, felsorolásjel, backtick, „<szál> — ”) tetszőleges
# csak az a sor számít `Függés:` sornak, ahol a jelzőt (nagy F-fel) rögtön a `main-en kell` tag követi; a prózában említett „Függés:” szó nem
FUGGES_JELZO = re.compile(r'Függés\s*:(?=[\s*_`]*main-en\s+kell)')
JELOLO = '`*_„"”“\'’ \t'  # az érték körüli jelölők, a vizsgálat előtt levágva
TAGOK = (
    ('main-en kell:', re.compile(r'main-en\s+kell\s*:\**\s*([^;]*)', re.IGNORECASE)),
    ('lapot generál: igen/nem', re.compile(r'lapot\s+generál\s*:\**\s*([^;]*)', re.IGNORECASE)),
    ('ütközik:', re.compile(r'ütközik\s*:\**\s*([^;]*)', re.IGNORECASE)),
)


def tag_rendben(nev, ertek):
    ertek = ertek.strip().strip(JELOLO).rstrip('.').strip(JELOLO)
    if not ertek or ertek.startswith(('<', '…', '...')):
        return False
    if nev.startswith('lapot'):
        return re.match(r'(igen|nem)\b(?!\s*/)', ertek, re.IGNORECASE) is not None
    return True


def sor_hianyzo(tartalom):
    """A hiányzó vagy kitöltetlen tagok nevei egy `Függés:` sor tartalmából."""
    hianyzo = []
    for nev, re_ in TAGOK:
        m = re_.search(tartalom)
        if not (m and tag_rendben(nev, m.group(1))):
            hianyzo.append(nev)
    return hianyzo


CIM_KIVETEL = re.compile(r'^\s*orkesztrátor', re.IGNORECASE)  # csere-utód: nincs mit függés szerint sorrendezni


def tabla_sorok(gyoker):
    """{(szal, lepes): {oszlop: érték}} az adat/terv_lepesek.tsv-ből (split('\\t'), fejléc szerint); None, ha nincs olvasható tábla."""
    ut = os.path.join(gyoker, *TABLA)
    try:
        with open(ut, encoding='utf-8', newline='') as f:
            sorok = [x for x in f.read().replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
    except OSError:
        return None
    if not sorok:
        return None
    fej = sorok[0].split('\t')
    if 'szal' not in fej or 'lepes' not in fej or 'allapot' not in fej:
        return None
    ki = {}
    for x in sorok[1:]:
        m = x.split('\t')
        m += [''] * (len(fej) - len(m))
        d = {k: v.strip() for k, v in zip(fej, m)}
        ki[(d['szal'], d['lepes'])] = d
    return ki


def terv_hiba(elotag, tartalom, tabla, keszenlet):
    """A tervlépésre hivatkozó `Függés:` sor táblai vizsgálata: a hiba szövege vagy None."""
    ms = TERVSOR.findall(elotag)
    if not ms:
        return None
    szal, lepes = ms[-1]
    sor = tabla.get((szal, lepes))
    if sor is None:
        return 'a `Függés:` sor által hivatkozott lépés (%s %s) nem létezik az adat/terv_lepesek.tsv-ben' % (szal, lepes)
    if sor['allapot'] in ('kesz', 'elvetve'):
        return 'a hivatkozott lépés (%s %s) a táblában `%s`: kész vagy elvetett lépést nem indítunk' % (szal, lepes, sor['allapot'])
    if keszenlet:
        return None
    m = TAGOK[0][1].search(tartalom)
    ertek = m.group(1) if m else ''
    hianyzo = []
    for f in [x.strip() for x in sor.get('fugg', '').split(',') if x.strip()]:
        t = tabla.get((szal, f))
        if t is not None and t['allapot'] == 'kesz':
            continue
        if not re.search(r'(?<![\w])%s\s+kész\b' % re.escape(f), ertek):
            hianyzo.append(f)
    if hianyzo:
        return ('a hivatkozott lépés (%s %s) táblai függése nem teljesült: %s (a `main-en kell:` részben „<lépés> kész” kell; '
                'élő állapot: python eszkozok/terv_futtat.py szabad)' % (szal, lepes, ', '.join(hianyzo)))
    return None


MENET_SOR = re.compile(r'^[\s\d.)*\-`>]*Menet\s*:')
MENET_UT = re.compile(r'naplok/[^\s`\'"”;,()]+\.md')
MENET_K = re.compile(r'/elteres`?\s+K(?:\s*=\s*\d*|-\w*|\b)')
# a közvetlenül az említés után álló tagadás / kizárás: ez nem K-sor („az /elteres K-sora itt nem áll”, „… K-sora nélkül”)
MENET_K_TAGADAS = re.compile(r'(?:\s+itt)?\s+(?:nem\s+(?:áll|érvényes)|nélkül)\b')
MENET_UZENET = ('A gazdaindító prompt nem felel meg a szabálynak (.claude/commands/gazda-indit.md 7. pont, tervlépés): %s. '
                'Tervlépésnél a Menet-sor a terv saját ellenőrzési rendjére hivatkozik (naplok/…md tervútvonal; F241 D46 4.), '
                'az /elteres K-sora nem áll benne.')


def menet_hiba(prompt):
    """Tervlépés-hivatkozású `Függés:` sornál a `Menet:` sor vizsgálata: None vagy a hibaszöveg."""
    talalatok = [s[:m.start()] for s in prompt.splitlines() for m in [FUGGES_JELZO.search(s)] if m]
    if not any(TERVSOR.search(e) for e in talalatok):
        return None
    menetek = [s for s in prompt.splitlines() if MENET_SOR.match(s)]
    if not menetek:
        ok = 'hiányzik a Menet: sor'
    elif not any(MENET_UT.search(s) for s in menetek):
        ok = 'a Menet: sorban nincs naplok/…md tervútvonal'
    elif any(not MENET_K_TAGADAS.match(s, m.end()) for s in menetek for m in MENET_K.finditer(s)):
        ok = 'a Menet: sorban az /elteres K-sora áll'
    else:
        return None
    return MENET_UZENET % ok


def gazdaindito(prompt):
    for sor in prompt.splitlines():
        if sor.strip():
            return sor.strip().lower().startswith('alap:')
    return False


def vizsgal(prompt, gyoker=None):
    """None, ha rendben; egyébként a magyar elutasító üzenet."""
    if not gazdaindito(prompt):
        return None
    talalatok = [(s[:m.start()], s[m.end():]) for s in prompt.splitlines() for m in [FUGGES_JELZO.search(s)] if m]
    sorok = [t for _, t in talalatok]
    if not sorok:
        hiba = 'hiányzik a `Függés:` sor'
    else:
        # minden `Függés:` sornak teljesnek kell lennie: egy kitöltetlen sor nem fedhető egy kitöltött mellett
        hianyzo = []
        for t in sorok:
            hianyzo += [n for n in sor_hianyzo(t) if n not in hianyzo]
        if not hianyzo:
            mh = menet_hiba(prompt)
            if mh:
                return mh
            tabla = None
            if any(TERVSOR.search(e) for e, _ in talalatok):
                tabla = tabla_sorok(gyoker or GYOKER)
            if tabla is None:
                return None
            for e, t in talalatok:
                th = terv_hiba(e, t, tabla, KESZENLET in prompt)
                if th:
                    return 'A gazdaindító prompt nem felel meg a szabálynak (eszkozok/inditas_fugges_or.py, terv-ellenőrzés): %s.' % th
            return None
        hiba = 'a `Függés:` sorból hiányzik vagy kitöltetlen: %s' % ', '.join(hianyzo)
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
        prompt = eszkoz.get('prompt')
        if isinstance(prompt, str) and len(prompt) > PROMPT_MAX:
            return HOSSZ_UZENET % (len(prompt), PROMPT_MAX)   # a csere-utód címe sem kivétel
        cim = eszkoz.get('title')
        if isinstance(cim, str) and CIM_KIVETEL.match(cim):
            return None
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
