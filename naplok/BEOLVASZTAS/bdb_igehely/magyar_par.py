"""magyar_par.py — a `_HU` mért tanú angol párjának összevetése (F241 KI23.5; a gazda 2. döntése, 2026-12-24).

Tiszta függvények, fájlt nem olvas, nem ír. A `folt_ir.py` a `KOD` jelölő utáni részt SZÓ SZERINT beemeli a `beolvaszt.py`-ba
(a kapu), a `csere_ir.py` pedig innen importálja a pár jelének előállításához: a kettő ugyanazt számolja.

A két nyelv cellája a héber szavakban, a számokban és a könyvnevekben vethető össze; a fordított szöveg kimarad. Pár: ugyanaz a
Strong, szakasz, ugyanaz a változás ezekben a jelekben, és ugyanaz a hely (az érintett jelsor ugyanannyiadik előfordulása)."""
import hashlib
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

# --- KOD
_PAR_KONYV_KULCS = (
    '1Móz 2Móz 3Móz 4Móz 5Móz Józs Bír Ruth 1Sám 2Sám 1Kir 2Kir 1Krón 2Krón Ezsd Neh Eszt Jób Zsolt Péld Préd Én Ézs Jer Sir '
    'Ez Dán Hós Jóel Ám Abd Jón Mik Náh Hab Sof Hag Zak Mal').split()
PAR_KONYV = {k: k for k in _PAR_KONYV_KULCS}
for _en in (       # a `_PAR_KONYV_KULCS` sorrendjében: hosszú angol alakok és a BDB rövidítései
        'Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kin 2Kin 1Chr 2Chr Ezra Neh Esth Job Psa Prov Eccl Song Isa Jer Lam Ezek '
        'Dan Hosea Joel Amos Obad Jonah Mic Nahum Hab Zeph Hag Zech Mal',
        'Gn Ex Lv Nu Dt Jos Ju Ru 1S 2S 1K 2K 1Ch 2Ch Ezr Ne Est Jb ψ Pr Ec Ct Is Je La Ez Dn Ho Jo Am Ob Jon Mi Na Hb Zp Hg Zc '
        'Mal'):
    for _a, _k in zip(_en.split(), _PAR_KONYV_KULCS):
        PAR_KONYV.setdefault(_a, _k)
# számozott könyvnév szóközzel is („2 Ch”); előtte nem állhat latin betű (héber betű állhat: „׳מִדְבַּר2Chr”)
_PAR_JEL_RX = re.compile(r'(?<![A-Za-z\u00c0-\u024f])(%s)(?![^\W\d_])|([\u0591-\u05f4\ufb1d-\ufb4f]+)|(\d+(?::\d+)?)' % '|'.join(
    sorted((re.sub(r'^([1-5])', r'\1 ?', k) for k in PAR_KONYV), key=len, reverse=True)))
PAR_RX = re.compile(r'par=(strong=[HG]\d+[a-z]?\|sorszam=\d+)#(\d+/\d+)#([0-9a-f]{12})')


def par_jelek(s):
    """A szöveg összevethető jelei: könyvnév (Károli-alakban), héber szó (NFD), szám vagy fejezet:vers."""
    return [PAR_KONYV[m.group(1).replace(' ', '')] if m.group(1) else unicodedata.normalize('NFD', m.group(0))
            for m in _PAR_JEL_RX.finditer(s)]


def par_darab(jelek, horgony):
    n = len(horgony)
    return sum(jelek[i:i + n] == horgony for i in range(len(jelek) - n + 1)) if n else 0


def par_valtozas(szoveg, p, regi, uj):
    """(eltűnő jelek, megjelenő jelek, a hely horgonya, ennyi horgony áll előtte): a csere a `szoveg` `p` helyén."""
    a, b = par_jelek(szoveg), par_jelek(szoveg[:p] + uj + szoveg[p + len(regi):])
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]:
        j += 1
    el, meg = a[i:len(a) - j], b[i:len(b) - j]
    horgony = el or a[i:i + 2]
    return el, meg, horgony, par_darab(a[:i + len(horgony) - 1], horgony) if horgony else 0


def par_szakasz_illik(jelentes, sorszam, utvonal):
    """A magyar sor `jelentes_szam` értéke az angol szakaszra illik-e: `teljes` bármelyik, `szN` a sorszám, más címke
    („2.c”) a szakasz útvonalának vége."""
    if jelentes == 'teljes':
        return True
    if re.fullmatch('sz[0-9]+', jelentes):
        return jelentes[2:] == sorszam
    return utvonal.split('/')[1:] == jelentes.split('.')


def par_hash(regi, uj):
    return hashlib.sha1((regi + '\t' + uj).encode('utf-8')).hexdigest()[:12]
