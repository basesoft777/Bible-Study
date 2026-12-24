"""bdb_rovidites.py — a BDB-szöveg egybetűs rövidítéseinek jelölése (N-F131x).

A lexikon-generátor (`lexikon_general.bdb_rovidites_jelol`) és az olvasó-szerver szó-lapja
(`olvaso_szerver/blokkok.py`) ugyanezt a függvényt hívja.

A felhasználó kérése (2026-10-29): „nem lehetne jelölni a szövegben /pl más szinű háttér , hogy a
szó rövidités?”, majd: „ezt a felismerést rakljuk el az olvasó felület számára is”.

A forrás (DictBDB.json) a rövidítő jelet (geres, ׳) a betű ELÉ írja (׳י); a helyes alak a betű utáni
(י׳). A `jelol` az önálló, egybetűs alakot jelöli (<abbr>, címmel), a forrás és a javított alakban is. A megjelenítés:
`izolal` (LRM a héber futam után, ha szám következik) → `jelol`. A szöveg javításai az adatban vannak
(`adat/bdb_szakaszok.tsv`, `eredet` oszlop; `adat/forditasok.tsv`), megjelenítéskor semmi nem illeszt javítást.

A cím: a י Jahve (ha a címszó is י-vel kezdődik, mindkét feloldás); a címszó kezdőbetűje a címszó;
más betű általános jelölés (a feloldást nem találjuk ki).
"""
import importlib.util
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

HEB_BETU = 'א-ת\ufb1d-\ufb4f'  # a prezentációs alakok (pl. U+FB2A) is; escape-pel, mert a korábbi „יִ” literál két karakter volt (U+05D9 U+05B4), és az osztály U+05B4–U+FB4F-et fogta (az LRM-et, a gondolatjelet is)
HEB_JEL = 'ְ-ׇ'
ROVIDITES_RE = re.compile(r'(?<![%s%s])׳([%s][%s]*)(?![%s%s])' % (HEB_BETU, HEB_JEL, HEB_BETU, HEB_JEL,
                                                                     HEB_BETU, HEB_JEL))
JAHVE_CIM = 'יְהוָה (Jahve), az Úr'   # F194: DT-F194c, heber_kiejtes R6
ALTALANOS = 'a BDB rövidítése; a feloldás a szócikk szövegéből derül ki'


def alapbetu(szo):
    """A szó első héber alapbetűje (a pontozás és a prezentációs alak nélkül), vagy ''."""
    return next((c for c in unicodedata.normalize('NFD', szo or '') if 'א' <= c <= 'ת'), '')


def cimszo_alak(lemma, kiejtes):
    """„lemma (kiejtés)”, vagy „lemma”, ha a kiejtés üres (kiejtés-szabály, ISTENTISZT-001 arany lap, 2026-10-29)."""
    return '%s (%s)' % (lemma, kiejtes) if kiejtes else (lemma or '')


_HEBER_KIEJTES = None


def heber_kiejtes(lemma, atiras):
    """A jóváhagyott héber lemma-kiejtés (`adat/kiejtes_kivetelek.tsv`, a `kiejtes.py` betöltőjével; kulcs: a lemma NFC
    alakja, majd a STEP-átírás, mint a `lexikon_general.heber_lemma_kiejtes`), vagy ''. Gépi héber kiejtés nincs
    (kiejtés-szabály). Az olvasó-szerver hívja; a kiejtes.py fájlútvonalról töltődik, a `sys.path` nem változik."""
    global _HEBER_KIEJTES
    if _HEBER_KIEJTES is None:
        try:
            spec = importlib.util.spec_from_file_location(
                'bdb_rovidites_kiejtes', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kiejtes.py'))
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            _HEBER_KIEJTES = m.kivetelek_betolt(nyelv='heber')
        except OSError:                 # a tábla nélkül: kiejtés nélkül (a lemma marad), nem generálunk
            _HEBER_KIEJTES = {}
    return _HEBER_KIEJTES.get(unicodedata.normalize('NFC', lemma or '')) or _HEBER_KIEJTES.get(atiras or '') or ''


def feloldas(betu, cimszo='', kezdo=''):
    """A rövidítés címe. `cimszo`: „lemma (kiejtés)”; `kezdo`: a címszó alapbetűje."""
    b = alapbetu(betu)
    if b == 'י':
        return JAHVE_CIM + ('; vagy a címszó: %s' % cimszo if kezdo == 'י' and cimszo else '')
    if b and b == kezdo and cimszo:
        return 'a címszó: %s' % cimszo
    return ALTALANOS


# A javított (helyes) alak: a geres a betű UTÁN (N-F131y, DT-F131z: „ק׳ בְּשֵׁם”).
ROVIDITES_UTAN_RE = re.compile(r'(?<![%s%s׳])([%s][%s]*)׳(?![%s%s])' % (HEB_BETU, HEB_JEL, HEB_BETU, HEB_JEL,
                                                                       HEB_BETU, HEB_JEL))
_EGYUTT_RE = re.compile('%s|%s' % (ROVIDITES_RE.pattern, ROVIDITES_UTAN_RE.pattern))


def jelol(szoveg, cimszo='', kezdo='', cim_esc=None, attr=''):
    """A szöveg egybetűs rövidítései: „׳י” (a forrás alakja) és „י׳” (a javított alak) →
    `<abbr class="rovidites" title="…">י׳</abbr>`.

    A jelölő csak héber betűt és geres jelet fog meg, a többi karakterhez nem nyúl: a `szoveg` lehet nyers
    (a lexikon Markdown-kimenete) vagy már escape-elt HTML-szöveg (az olvasó; címkén kívüli szövegrész).
    `cim_esc`: a cím escape-elője HTML-kimenethez (a címszó adatból jön); `attr`: további attribútumok
    (az olvasón `tabindex="0"`, hogy érintésre/fókuszra is megjelenjen a feloldás)."""
    esc = cim_esc or (lambda s: s)

    def csere(m):
        betu = m.group(1) or m.group(2)
        return '<abbr class="rovidites" title="%s"%s>%s׳</abbr>' % (esc(feloldas(betu, cimszo, kezdo)), attr, betu)
    return _EGYUTT_RE.sub(csere, szoveg or '')


# ---------------------------------------------------------------- izolálás (a jelentés 9. szakasza)
# A forrás minden héber futam után LRM-et (U+200E) tesz; a tisztítás (bont.py sima()) kiveszi. Bidi-megjelenítésben a futam
# utáni szám (igehely: „יִקְרָא 1Móz 2:19”) és a köztük álló semleges jelek a jobbról balra futamhoz tapadnak („1 יִקְרָאMóz”).
# A megjelenítés ezért a héber futam után — ha utána (semleges jelek és címkék után) szám áll — LRM-et tesz vissza.
LRM = '‎'
_IZOLAL_RE = re.compile(r'(?<=[%s%s׳״])(?=(?:[\s,;:()\[\].*_=–—-]|<[^>]*>)*\d)' % (HEB_BETU, HEB_JEL))


def izolal(szoveg):
    """LRM a héber futam után, ha utána szám következik (idempotens: a már ott álló LRM után nem tesz újat)."""
    return _IZOLAL_RE.sub(LRM, szoveg or '')
