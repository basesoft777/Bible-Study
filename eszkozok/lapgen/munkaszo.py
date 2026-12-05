"""lapgen.munkaszo — két kapu a kész lap gépi szövegén (F241.Z16, a javítókör zárása).

1. **Belső munkaszó** (BUKÁS). A generátor saját mondatában (a fajta-térkép `SABLON` tartományában; a kézi próza és
   az idézet nem mérődik) nem állhat a lexikon belső munkájának szava: a keresés belső neve (lánc), a munkafázis
   szava (lelet, ajánlás), a szó lapjának belső neve (szónézet), a belső döntés dátumos jelölése („szerkesztői
   döntés, 2026-…”), fájlnév (`….md`), a „nincs hozzárendelés” és a „grammatikai szavak” fordulat. A lista:
   `MUNKASZO`; a szókincs-kapu (`szokincs.SZAKSZO`) a forrásnál mér, ez a kész lapon, a sablonszövegen.
2. **Ismétlődő mondat a tábla oszlopában** (BUKÁS). Egy tábla egy oszlopának legalább `konfig.TABLA_ISMETLES_CELLA`
   cellájában nem állhat ugyanaz a legalább `konfig.TABLA_ISMETLES_SZO` szavas mondat: a minden sorra érvényes
   mondat egyszer, a tábla alatt áll (O49). Az idézett szöveg nem számít.

A jelölés (HTML-címke, link célja) nem látható szöveg (`ismetles._jeloles_nelkul`).
"""
import re

from lapgen import konfig
from lapgen.ismetles import _jeloles_nelkul
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import Fajta

MUNKASZO = (
    r'lánc(?!ol)\w*',            # a keresés belső neve (lánc-keresés, a láncban)
    r'szónézet\w*',              # a szó lapjának belső neve
    r'lelet\w*',                 # munkafázis szava
    r'ajánlás\w*',               # munkafázis szava (a TSK-ra: kereszthivatkozás)
    r'nincs hozzárendelés\w*',
    r'grammatikai szavak',
    r'szerkesztői döntés, \d{4}',
    r'[\w-]+\.md\b',             # fájlnév a látható szövegben
)
_MUNKASZO_RX = re.compile(r'(?<!\w)(?:%s)' % '|'.join(MUNKASZO), re.I)
_SZO_RX = re.compile(r'[^\W_]+')
_MONDATHATAR_RX = re.compile(r'(?<=[.!?;])\s+')
_CELLAHATAR_RX = re.compile(r'(?<!\\)\|')
_ELVALASZTO_RX = re.compile(r'^\s*\|?\s*:?-{3,}')


def _maszk(sor, fajtak):
    """A sor szövege, amelyben csak a `fajtak` tartományai maradnak meg (a többi helyén szóköz), jelölés nélkül."""
    tiszta = _jeloles_nelkul(sor.szoveg)
    ki = [' '] * len(tiszta)
    for kezdet, veg, fajta in sor.tartomanyok:
        if fajta in fajtak:
            ki[kezdet:veg] = tiszta[kezdet:veg]
    return ''.join(ki)


def munkaszo_talalatok(sorok):
    """[(sorszám, talált alak, környezet)]: a belső munkaszavak a sablonszövegben."""
    ki = []
    for sorszam, sor in enumerate(sorok, start=1):
        szoveg = _maszk(sor, (Fajta.SABLON,))
        for m in _MUNKASZO_RX.finditer(szoveg):
            kornyezet = ' '.join(szoveg[max(0, m.start() - 50):m.end() + 30].split())
            ki.append((sorszam, m.group(0), kornyezet))
    return ki


def tabla_ismetlesek(sorok, szo=None, cella=None):
    """[(a tábla első sora, oszlop, mondat, sorszámok)]: az oszlop legalább `cella` cellájában álló, legalább `szo`
    szavas azonos mondat. A tábla: egymást követő, `|`-vel kezdődő sorok; a fejléc és az elválasztó sor nem cella."""
    szo = konfig.TABLA_ISMETLES_SZO if szo is None else szo
    cella = konfig.TABLA_ISMETLES_CELLA if cella is None else cella
    ki, tabla, elso = [], {}, None

    def lezar():
        for (oszlop, mondat), helyek in tabla.items():
            if len(helyek) >= cella:
                ki.append((elso, oszlop, mondat, tuple(sorted(helyek))))

    fejlec = False
    for sorszam, sor in enumerate(sorok, start=1):
        if not sor.szoveg.lstrip().startswith('|'):
            if tabla or elso is not None:
                lezar()
            tabla, elso = {}, None
            continue
        if elso is None:
            elso, fejlec = sorszam, True
            continue                       # a fejléc sora
        if fejlec and _ELVALASZTO_RX.match(sor.szoveg):
            fejlec = False
            continue
        lathato = _maszk(sor, (Fajta.SABLON, Fajta.PROZA))
        hatarok = [m.start() for m in _CELLAHATAR_RX.finditer(sor.szoveg)]
        for oszlop, (a, b) in enumerate(zip(hatarok, hatarok[1:])):
            for mondat in _MONDATHATAR_RX.split(lathato[a + 1:b]):
                szavak = tuple(w.lower() for w in _SZO_RX.findall(mondat))
                if len(szavak) >= szo:
                    tabla.setdefault((oszlop, ' '.join(szavak)), set()).add(sorszam)
    if tabla:
        lezar()
    return ki


def kapu(sorok):
    """A két kapu a kész lap soraira; KapuHiba az első bukásnál, minden talált hellyel."""
    hibak = ['%d. sor: „%s” (%s)' % t for t in munkaszo_talalatok(sorok)]
    if hibak:
        raise KapuHiba('belső munkaszó a lap gépi szövegében (%d hely): %s' % (len(hibak), '; '.join(hibak[:10])))
    ism = tabla_ismetlesek(sorok)
    if ism:
        raise KapuHiba('azonos mondat egy tábla oszlopának legalább %d cellájában (%d eset): %s' % (
            konfig.TABLA_ISMETLES_CELLA, len(ism), '; '.join(
                'a %d. sorban kezdődő tábla %d. oszlopa, %d cella (%s): „%s”' % (
                    e, o + 1, len(h), ', '.join(map(str, h[:5])), m[:120]) for e, o, m, h in ism[:5])))
