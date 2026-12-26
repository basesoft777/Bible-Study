"""csonk.py — a könyvnév-csonk kapuja (F241 KI23.5 javítókör): a cserék utáni szövegben egyetlen beírt könyvnév előtt sem
állhat könyvnév-csonk („MI Micah 1:11”, „Jer Jer 8:2”). A `javit` a csonkot a csere `regi`-jébe veszi, a `maradek` a kész
szövegen ellenőriz. Tiszta függvények, fájlt nem olvas, nem ír."""
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from magyar_par import PAR_KONYV

# a `PAR_KONYV`-ben nem álló teljes angol és további rövid alakok
TOVABBI = {'Genesis': '1Móz', 'Exodus': '2Móz', 'Leviticus': '3Móz', 'Numbers': '4Móz', 'Deuteronomy': '5Móz',
           'Joshua': 'Józs', 'Judges': 'Bír', 'Psalm': 'Zsolt', 'Psalms': 'Zsolt', 'Isaiah': 'Ézs', 'Ezekiel': 'Ez',
           'Esther': 'Eszt', 'Proverbs': 'Péld', 'Jeremiah': 'Jer', 'Zechariah': 'Zak', 'Ecclesiastes': 'Préd',
           'Daniel': 'Dán', 'Micah': 'Mik', 'Nehemiah': 'Neh', 'Malachi': 'Mal', 'Nahum': 'Náh', 'Canticles': 'Én',
           'Cant': 'Én', '1Samuel': '1Sám', '2Samuel': '2Sám', '1Kings': '1Kir', '2Kings': '2Kir', '1Ki': '1Kir',
           '2Ki': '2Kir', '1Chron': '1Krón', '2Chron': '2Krón', '1Chronicles': '1Krón', '2Chronicles': '2Krón'}
KONYV = dict(TOVABBI)
KONYV.update(PAR_KONYV)
# a beírt könyvnév (utána szám): hosszabb alak elöl, a számozott név szóközzel is
_NEV = re.compile(r'(?<![A-Za-z\u00c0-\u024f])(%s)\.? ?(?=\d)' % '|'.join(
    sorted((re.sub(r'^([1-5])', r'\1 ?', k) for k in KONYV), key=len, reverse=True)))
# a könyvnév előtt álló utolsó szó (elé írt sorszámmal), a kettő között legfeljebb pont és szóköz
_ELOTTE = re.compile(r'(?<![A-Za-z\u00c0-\u024f])((?:(?<![\d:])[1-5] ?)?)([A-Za-z\u00c0-\u024f]+)\.? ?$')


# kisbetűs köznapi angol és magyar szavak, amelyek egy könyv rövid alakjával egybeesnek
SZAVAK = ('is', 'am', 'ez')


def _sorszam(nev):
    return nev[0] if nev[0] in '12345' else ''


def _resz(szo, teljes):
    """Igaz, ha `szo` betűi ebben a sorrendben megvannak a `teljes` névben."""
    betuk = iter(teljes)
    return all(c in betuk for c in szo)


def csonk(elotte, nev):
    """A `nev` könyvnév előtt álló könyvnév-csonk kezdete az `elotte` szövegben, vagy None. Csonk: ugyanannak a könyvnek
    bármely alakja (a teljes név kettőzve is), a rövid alakjának eleje (kis- és nagybetűtől függetlenül), számozott könyvnél
    a sorszám a név bármely betűjével („2 h” a „2Chr” előtt)."""
    m = _ELOTTE.search(elotte)
    if not m:
        return None
    if m.group(2) in SZAVAK:
        return None
    szam, szo = m.group(1).strip(), m.group(2).lower()
    konyv = KONYV[nev.replace(' ', '')]
    alakok = [k for k, v in KONYV.items() if v == konyv]
    torzsek = [k.lstrip('12345').lower() for k in alakok]
    if szam:
        if szam == _sorszam(konyv) and any(_resz(szo, t) for t in torzsek):
            return m.start()
        return None
    if _sorszam(konyv):         # sorszám nélküli szó számozott könyv előtt nem csonk
        return None
    if len(szo) >= 2 and any(t.startswith(szo) for t in torzsek):
        return m.start()
    return None


def _alkalmaz(t, L):
    for p, r, u in sorted(((x[0], x[1], x[2]) for x in L), reverse=True):
        assert t.startswith(r, p), (p, r)
        t = t[:p] + u + t[p + len(r):]
    return t


def maradek(cellak):
    """[(cella, a csonk környezete)] a cserék utáni szövegben, a beírt szövegekben álló könyvnevek előtt. `cellak`:
    {(tábla, kulcs): (eredeti szöveg, [(hely, régi, új, …)])}."""
    ki = []
    for ck, (szoveg, L) in cellak.items():
        t, eltolas, tartomany = _alkalmaz(szoveg, L), 0, []
        for x in sorted(L, key=lambda x: x[0]):
            p, r, u = x[0], x[1], x[2]
            tartomany.append((p + eltolas, p + eltolas + len(u)))
            eltolas += len(u) - len(r)
        for a, b in tartomany:
            for m in _NEV.finditer(t, a):
                if m.start() >= b:
                    break
                q = csonk(t[:m.start()], m.group(1))
                if q is not None:
                    ki.append((ck, t[max(0, q - 10):m.end() + 6]))
    return ki


def javit(cellak):
    """A csere elején álló könyvnév előtti, a cella eredeti szövegében lévő csonk a `regi`-be kerül (az `uj`-ból nem).
    Ha a csonk az előző versszámhoz tapadt („15:15Jer”), az `uj` elé szóköz kerül. A `cellak` listáit helyben módosítja."""
    db = 0
    for szoveg, L in cellak.values():
        for i, x in enumerate(L):
            p, r, u = x[0], x[1], x[2]
            m = _NEV.match(u.lstrip(' '))
            if not m or u[:1] == ' ':
                continue
            q = csonk(szoveg[:p], m.group(1))
            if q is None:
                continue
            assert not any(j != i and y[0] < p and q < y[0] + len(y[1]) for j, y in enumerate(L)), ('átfedő csere', r, u)
            koz = ' ' if q and szoveg[q - 1].isdigit() else ''
            L[i] = (q, szoveg[q:p] + r, koz + u) + tuple(x[3:])
            db += 1
    return db
