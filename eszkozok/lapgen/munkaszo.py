"""lapgen.munkaszo — három kapu a kész lap gépi szövegén (F241.Z16, a javítókör zárása).

1. **Belső munkaszó** (BUKÁS). A generátor saját mondatában (a fajta-térkép `SABLON` tartományában; a kézi próza és
   az idézet nem mérődik) nem állhat a lexikon belső munkájának szava: a keresés belső neve (lánc), a munkafázis
   szava (lelet, ajánlás), a szó lapjának belső neve (szónézet), a belső döntés dátumos jelölése („szerkesztői
   döntés, 2026-…”), fájlnév (`….md`), a „nincs hozzárendelés” és a „grammatikai szavak” fordulat. A lista:
   `MUNKASZO`; a szókincs-kapu (`szokincs.SZAKSZO`) a forrásnál mér, ez a kész lapon, a sablonszövegen.
2. **Ismétlődő mondat a tábla oszlopában** (BUKÁS; az integrátor döntése, 2026-12-05, DT-F241zze). Egy tábla
   egy oszlopának legalább `konfig.TABLA_ISMETLES_CELLA` cellájában nem állhat ugyanaz a legalább
   `konfig.TABLA_ISMETLES_SZO` szavas mondat: a mondat egyszer, a tábla alatt áll, a cellában betűjel
   (`tabla_jegyzetek`, az O49 mintája). Az idézett szöveg nem számít. Olvasói okból szükséges ismétlés egy sor
   indokkal a `konfig.TABLA_ISMETLES_ELFOGADOTT` listán.
3. **Számjeggyel kezdődő mondat** (BUKÁS; az integrátor döntése, 2026-12-05, a 9. gazdának). A generátor mondata
   (a `SABLON` tartomány) nem kezdődhet számjeggyel („56 kapcsolat …”, „1 versben …”): a szám a mondat belsejébe
   kerül. Nem mondat: a cím (`#`) és a tábla sora (`|`); a sorszám („2.”) és a könyv rövidítése („1Móz”) nem szám;
   a szótári idézet (`IDEZET`) és a kézi próza nem mérődik.

A jelölés (HTML-címke, link célja) nem látható szöveg (`ismetles.jeloles_nelkul`).
"""
import re

from lapgen import konfig
from lapgen.ismetles import jeloles_nelkul
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.megjelenites.md.iro import JELOLES, KeszSor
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
SZO_RX = re.compile(r'[^\W_]+')
_MONDATHATAR_RX = re.compile(r'(?<=[.!?;])\s+')
MONDATVEG_RX = re.compile(r'(?<=[.!?])\s+')   # a pontosvessző utáni tagmondat nem új mondat
# pont után nem mondathatár: rövidítés (ill., pl., vö., l.) vagy kisbetűs folytatás (a sorszám is: „a 3. pont”)
_ROVIDITES = frozenset(('ill', 'pl', 'vö', 'l', 'kb', 'ún', 'uo', 'ld', 'sz', 'ford', 'kr', 'e', 'u'))
_PONT_ELOTT_RX = re.compile(r'([^\W_]+)\.$')
CELLAHATAR_RX = re.compile(r'(?<!\\)\|')
ELVALASZTO_RX = re.compile(r'^\s*\|?\s*:?-{3,}')


def maszk(sor, fajtak):
    """A sor szövege, amelyben csak a `fajtak` tartományai maradnak meg (a többi helyén szóköz), jelölés nélkül."""
    tiszta = jeloles_nelkul(sor.szoveg)
    ki = [' '] * len(tiszta)
    for kezdet, veg, fajta in sor.tartomanyok:
        if fajta in fajtak:
            ki[kezdet:veg] = tiszta[kezdet:veg]
    return ''.join(ki)


def mondat_reszek(darab, hatar=_MONDATHATAR_RX):
    """[(kezdet, vég)]: a szövegdarab mondatai (a határ `.!?;` és szóköz, ill. a `hatar` mintája); a pont után
    rövidítés vagy kisbetűs folytatás (a sorszám után is) nem határ."""
    ki, hol = [], 0
    for m in hatar.finditer(darab):
        if darab[m.start() - 1] == '.':
            elotte = _PONT_ELOTT_RX.search(darab, 0, m.start())
            utana = darab[m.end():m.end() + 1]
            if utana.islower() or (elotte and elotte.group(1).lower() in _ROVIDITES):
                continue
        ki.append((hol, m.start()))
        hol = m.end()
    ki.append((hol, len(darab)))
    return ki


def munkaszo_talalatok(sorok):  # ok: #1029
    """[(sorszám, talált alak, környezet)]: a belső munkaszavak a sablonszövegben."""
    ki = []
    for sorszam, sor in enumerate(sorok, start=1):
        szoveg = maszk(sor, (Fajta.SABLON,))
        for m in _MUNKASZO_RX.finditer(szoveg):
            kornyezet = ' '.join(szoveg[max(0, m.start() - 50):m.end() + 30].split())
            ki.append((sorszam, m.group(0), kornyezet))
    return ki


# a mondat eleje: jelölés vagy nyitó idézőjel után a szám; a sorszám („2.”) és a könyv rövidítése („1Móz”) nem szám;
# a zárójel nem mondatkezdet („5. – 7. (3 szakasz)”: a sorszám után álló zárójeles szám a sorszám folytatása)
SZAMKEZDET_RX = re.compile(r'[\s*_>„-]*(\d+)(?![\d.]|[^\W\d_])')


def szamkezdet_talalatok(sorok):
    """[(sorszám, a mondat eleje)]: a sablonszöveg számjeggyel kezdődő mondatai. A cím és a tábla sora nem mondat;
    a mondat első számjegye a `SABLON` tartományban kell álljon (az idézet és a kézi próza nem mérődik)."""
    ki = []
    for sorszam, sor in enumerate(sorok, start=1):
        if sor.szoveg.lstrip().startswith(('#', '|')):
            continue
        tiszta = jeloles_nelkul(sor.szoveg)
        sablon = maszk(sor, (Fajta.SABLON,))
        for k, v in mondat_reszek(tiszta, MONDATVEG_RX):
            m = SZAMKEZDET_RX.match(tiszta[:v], k)
            if m and not sablon[m.start(1)].isspace():
                ki.append((sorszam, ' '.join(tiszta[m.start(1):v].split())[:80]))
    return ki


def tabla_ismetlesek(sorok, szo=None, cella=None):  # ok: DT1059
    """[(a tábla első sora, oszlop, mondat, sorszámok)]: az oszlop legalább `cella` cellájában álló, legalább `szo`
    szavas azonos mondat. A tábla: egymást követő, `|`-vel kezdődő sorok; a fejléc és az elválasztó sor nem cella."""
    szo = konfig.TABLA_ISMETLES_SZO if szo is None else szo
    cella = konfig.TABLA_ISMETLES_CELLA if cella is None else cella
    ki, tabla, elso = [], {}, None

    def lezar():
        for (oszlop, _azon), (mondat, helyek) in tabla.items():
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
        if fejlec and ELVALASZTO_RX.match(sor.szoveg):
            fejlec = False
            continue
        for oszlop, k, v, kulcs, n, _c in _cella_mondatok(sor, maszk(sor, (Fajta.SABLON, Fajta.PROZA))):
            if n >= szo:
                # ugyanaz az azonosság, mint a javításé (`_tabla_javit`): a mondat teljes szövege, az idézettel
                # és a jelöléssel együtt; ami a javítás szerint két mondat, az a kapu szerint sem ismétlés
                tabla.setdefault((oszlop, _azonossag(sor.szoveg[k:v])), [kulcs, set()])[1].add(sorszam)
    if tabla:
        lezar()
    return ki


def _azonossag(mondat):
    """Két cellabeli mondat akkor azonos, ha a szövegük a záró írásjel nélkül azonos (a kapu és a javítás közös
    mércéje)."""
    return mondat.rstrip('.;,')


def kapu(sorok):
    """A három kapu: a belső munkaszó, a számjeggyel kezdődő mondat és a tábla-oszlopbeli mondatismétlés (KapuHiba
    minden talált hellyel). Az elfogadási listán (`konfig.TABLA_ISMETLES_ELFOGADOTT`, a mondat szavai kisbetűvel,
    szóközzel) álló ismétlés nem hiba."""
    hibak = ['%d. sor: „%s” (%s)' % t for t in munkaszo_talalatok(sorok)]
    if hibak:
        raise KapuHiba('belső munkaszó a lap gépi szövegében (%d hely): %s' % (len(hibak), '; '.join(hibak[:10])))
    hibak = ['%d. sor: „%s”' % t for t in szamkezdet_talalatok(sorok)]
    if hibak:
        raise KapuHiba('számjeggyel kezdődő mondat a lap gépi szövegében (%d hely; a szám a mondat belsejébe kerül): '
                       '%s' % (len(hibak), '; '.join(hibak[:10])))
    hibak = ['a %d. sorban kezdődő tábla %d. oszlopának %d cellájában (%s): „%s”' % (
        e, o + 1, len(h), ', '.join(map(str, h[:5])), m[:120])
        for e, o, m, h in tabla_ismetlesek(sorok) if m not in konfig.TABLA_ISMETLES_ELFOGADOTT]
    if hibak:
        raise KapuHiba('azonos mondat egy tábla oszlopában (%d eset; a mondat egyszer, a tábla alatt álljon): %s'
                       % (len(hibak), '; '.join(hibak[:10])))


# --- a tábla-oszlopbeli ismétlés javítása: a mondat egyszer, a tábla alatt ---------------------------------------
_JELOLES_PAROK = (('[', ']'), ('<', '>'))


def _betujel(n):
    """Az n. (1-től) jegyzet betűjele: (a) … (z), (aa) …; a felső indexes számjegy a BDB átírási jelkészletébe
    tartozik (olvasói kapu, BDB_JEL), a szám a lap lábjegyzetjeleivel keveredne."""
    betuk = ''
    while n:
        n, m = divmod(n - 1, 26)
        betuk = chr(ord('a') + m) + betuk
    return '(%s)' % betuk


_ESCAPE_RX = re.compile(r'\\.')


def _ep(szoveg):
    """A szövegdarab nem vág ketté jelölést: a zárójelpárok kiegyensúlyozottak, a `*` és a backtick páros számú. A
    visszaperjeles (escape-elt) karakter nem jelölés (pl. az idézet `\\*`-a)."""
    szoveg = _ESCAPE_RX.sub('', szoveg)
    return all(szoveg.count(a) == szoveg.count(b) for a, b in _JELOLES_PAROK) and \
        szoveg.count('*') % 2 == 0 and szoveg.count('`') % 2 == 0


def _cella_mondatok(sor, lathato):
    """[(oszlop, kezdet, vég, kulcs)]: a sor celláinak mondatai a kapu bontása szerint (`tabla_ismetlesek`); a
    (kezdet, vég) a mondat helye a sor szövegében, a szélső szóközök nélkül; a kulcs a látható szavak sora."""
    ki = []
    hatarok = [m.start() for m in CELLAHATAR_RX.finditer(sor.szoveg)]
    for oszlop, (a, b) in enumerate(zip(hatarok, hatarok[1:])):
        darab, eleje = lathato[a + 1:b], a + 1
        for k, v in mondat_reszek(darab):
            mondat = darab[k:v]
            bal = len(mondat) - len(mondat.lstrip())
            jobb = len(mondat.rstrip())
            if jobb <= bal:
                continue
            szavak = tuple(w.lower() for w in SZO_RX.findall(mondat))
            ki.append((oszlop, eleje + k + bal, eleje + k + jobb, ' '.join(szavak), len(szavak), a + 1))
    return ki


def _jelzo(jel, uj):
    """A forrásnyom jelének bővítése egy jelzővel (`athelyezett`, `vagott`; ebben a sorrendben, vesszővel)."""
    jelzok = set(j for j in jel.split(',') if j) | {uj}
    return ','.join(j for j in ('athelyezett', 'vagott') if j in jelzok)


def _csere(sor, kezdet, veg, uj, fajta):
    """A sor (kezdet, vég) szakasza helyén `uj` (egy `fajta` tartomány); a többi tartomány eltolva, a szakasszal
    átfedő tartomány a szakaszon kívüli részére vágva. A forrásnyom: a szakasz előtti marad, a utáni eltolódik, a
    szakaszon belüli kiesik (a mondat a jegyzetbe költözik), a szakaszt körülvevő (a határokat is fedő) a bővült hosszra
    nyúlik (`vagott`: benne van a betűjel), a részlegesen átfedő a szakaszon kívüli részére vágva (`vagott`)."""
    d = len(uj) - (veg - kezdet)
    nyom = []
    for x, y, h, jel in sor.nyom:
        if y <= kezdet:
            nyom.append((x, y, h, jel))
        elif x >= veg:
            nyom.append((x + d, y + d, h, jel))
        elif x >= kezdet and y <= veg:
            continue
        elif x <= kezdet and y >= veg:
            nyom.append((x, y + d, h, _jelzo(jel, 'vagott')))
        elif x < kezdet:
            nyom.append((x, kezdet, h, _jelzo(jel, 'vagott')))
        else:
            nyom.append((veg + d, y + d, h, _jelzo(jel, 'vagott')))
    tart = []
    for x, y, f in sor.tartomanyok:
        if y <= kezdet:
            tart.append((x, y, f))
        elif x >= veg:
            tart.append((x + d, y + d, f))
        else:
            if x < kezdet:
                tart.append((x, kezdet, f))
            if y > veg:
                tart.append((veg + d, y + d, f))
    if uj:
        tart.append((kezdet, kezdet + len(uj), fajta))
    return KeszSor(sor.szoveg[:kezdet] + uj + sor.szoveg[veg:], tuple(sorted(tart)),
                   tuple(sorted(nyom, key=lambda t: (t[0], -t[1]))))


def _resz(sor, kezdet, veg):  # ok: #1035
    """A sor (kezdet, vég) szakasza saját sorként, a fajta-térképével."""
    tart = tuple((max(x, kezdet) - kezdet, min(y, veg) - kezdet, f) for x, y, f in sor.tartomanyok
                 if x < veg and y > kezdet)
    nyom = tuple((max(x, kezdet) - kezdet, min(y, veg) - kezdet, h, _jelzo(jel, 'vagott') if x < kezdet or y > veg
                  else jel) for x, y, h, jel in sor.nyom if x < veg and y > kezdet)
    return KeszSor(sor.szoveg[kezdet:veg], tart, nyom)


def _jegyzet_sor(szam, mondat):
    """A tábla alatti jegyzet sora: betűjel, szóköz, a mondat a saját fajta-térképével; a cellabeli
    tagmondat nagy kezdőbetűvel, mondatzáró ponttal."""
    jel = _betujel(szam) + ' '
    szoveg, tart = mondat.szoveg, list(mondat.tartomanyok)
    if szoveg[:1].islower() and len(szoveg[0].upper()) == 1:
        szoveg = szoveg[0].upper() + szoveg[1:]
    if szoveg[-1:] in (';', ','):
        szoveg = szoveg[:-1] + '.'
    elif szoveg[-1:] not in ('.', '!', '?'):
        tart.append((len(szoveg), len(szoveg) + 1, JELOLES))
        szoveg += '.'
    nyom = tuple((x + len(jel), y + len(jel), h, _jelzo(j, 'athelyezett')) for x, y, h, j in mondat.nyom)
    return KeszSor(jel + szoveg, ((0, len(jel), JELOLES),) + tuple(
        (x + len(jel), y + len(jel), f) for x, y, f in sorted(tart)), nyom)


def _jel_elott_pont(sor, poz):
    """A betűjel (`poz`) előtt álló mondatközi elválasztó (`;`, `,`, `:`) helyén pont: a jegyzetbe áthelyezett mondat
    önálló, nagybetűs mondat (F241-KI23.26: „utal vissza; (b)”). Idézet jele nem változik; a hossz sem."""
    p = len(sor.szoveg[:poz].rstrip()) - 1
    if p < 0 or sor.szoveg[p] not in ';,:' or not any(k <= p < v and f in (Fajta.SABLON, Fajta.PROZA, JELOLES)
                                                       for k, v, f in sor.tartomanyok):
        return sor
    return KeszSor(sor.szoveg[:p] + '.' + sor.szoveg[p + 1:], sor.tartomanyok, sor.nyom)


def _tabla_javit(sorok, szo, cella):  # ok: DT1059
    """Egy tábla sorai (fejléc, elválasztó, cellasorok) → (az új sorok, a jegyzetsorok)."""
    adatsorok = [i for i in range(2, len(sorok))]
    mondatok, helyek = {}, {}
    for i in adatsorok:
        lathato = maszk(sorok[i], (Fajta.SABLON, Fajta.PROZA))
        mondatok[i] = []
        for oszlop, k, v, kulcs, n, cella_eleje in _cella_mondatok(sorok[i], lathato):
            eredeti = sorok[i].szoveg[k:v]
            if n < szo or not _ep(eredeti) or not _ep(sorok[i].szoveg[cella_eleje:k]):
                continue
            azon = (oszlop, _azonossag(eredeti))
            mondatok[i].append((k, v, azon))
            helyek.setdefault(azon, set()).add(i)
    szamok, jegyzetek = {}, []
    for i in adatsorok:
        for k, v, azon in mondatok[i]:
            if len(helyek[azon]) >= cella and azon[1] not in szamok:
                szamok[azon[1]] = len(szamok) + 1
                jegyzetek.append(_jegyzet_sor(szamok[azon[1]], _resz(sorok[i], k, v)))
    if not szamok:
        return sorok, ()
    uj = list(sorok)
    for i in adatsorok:
        for k, v, azon in sorted(mondatok[i], reverse=True):
            if len(helyek[azon]) >= cella:
                jel = _betujel(szamok[azon[1]])
                uj[i] = _csere(uj[i], k, v, jel, JELOLES)
                if sorok[i].szoveg[k:v].rstrip()[-1:] in (';', ',', '.'):
                    uj[i] = _utana_nagybetu(uj[i], k + len(jel))
                uj[i] = _jel_elott_pont(uj[i], k)
    return uj, jegyzetek


_JEL_UTAN_RX = re.compile(r'(?:\s*\([a-z]{1,2}\))*\s*')


def _utana_nagybetu(sor, poz):
    """A jegyzetbe áthelyezett tagmondat után a cellában folytatódó szöveg új mondat (a jegyzet ponttal zárul): az első
    betűje nagybetű (F241 D19, F286 H:2930–2955: „(e) szó szerint visszatér”). A hossz nem változik."""
    m = _JEL_UTAN_RX.match(sor.szoveg, poz)
    j = m.end()
    c = sor.szoveg[j:j + 1]
    if not c.islower() or len(c.upper()) != 1:
        return sor
    return KeszSor(sor.szoveg[:j] + c.upper() + sor.szoveg[j + 1:], sor.tartomanyok, sor.nyom)


def tabla_jegyzetek(sorok, szo=None, cella=None):  # ok: DT1059
    """A kész lap sorai, amelyekben a tábla oszlopának legalább `cella` cellájában álló, legalább `szo` szavas azonos
    mondat (a kapu mérése szerint, `tabla_ismetlesek`) egyszer, a tábla alatt áll: a cellában a helyén betűjel
    („(a)”), a tábla alatt (üres sor után) a jel és a mondat, jegyzetenként külön bekezdésben. A mondat szövege és
    fajta-térképe változatlan (a cellabeli tagmondat nagy kezdőbetűt és pontot kap). Jelölést kettévágó mondat nem
    mozdul (azt a kapu fogja)."""
    szo = konfig.TABLA_ISMETLES_SZO if szo is None else szo
    cella = konfig.TABLA_ISMETLES_CELLA if cella is None else cella
    ki, i, n = [], 0, len(sorok)
    while i < n:
        if not sorok[i].szoveg.lstrip().startswith('|') or i + 1 >= n or not ELVALASZTO_RX.match(sorok[i + 1].szoveg):
            ki.append(sorok[i])
            i += 1
            continue
        j = i + 2
        while j < n and sorok[j].szoveg.lstrip().startswith('|'):
            j += 1
        tabla, jegyzetek = _tabla_javit(list(sorok[i:j]), szo, cella)
        ki.extend(tabla)
        for jegyzet in jegyzetek:
            ki.append(KeszSor('', ()))
            ki.append(jegyzet)
        if jegyzetek and j < n and sorok[j].szoveg.strip():
            ki.append(KeszSor('', ()))
        i = j
    return tuple(ki)
