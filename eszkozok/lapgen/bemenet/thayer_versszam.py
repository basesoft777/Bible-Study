"""lapgen.bemenet.thayer_versszam — a Thayer magyar szövegének hivatkozásai a Károli számozásával (241 KI23.4).

Az `adat/thayer_versszam_atvaltas.tsv` (B85, SEMA 2.NN) `cikk_alak` mezője szerint a szakasz szövegében a Thayer száma
(„Zsolt 33:13”) a „Zsolt 34:13 (Septuaginta-számozás: 33:13)” alakra cserélődik; a B minta helyein a teljes mondatrész
(`mondatresz_ma` → `mondatresz_uj`). Tartománynál a vég is átváltódik; a Károli-számot megismétlő zárójel a csere után
törlődik. Ami nem illeszthető egyértelműen, az érintetlen marad, és az `atir` névsorban adja vissza. A szótár szövege
(az adattábla) nem változik, csak a lapra kerülő szöveg.
"""
import re

HIANYJEL = '[…]'   # a beolvasztott Thayer-szövegben egy kiesett igehely jele (241 KI23.4)
_OSZLOPOK = ('strong', 'sorszam', 'szakasz', 'thayer_szam', 'karoli_vers', 'cikk_alak', 'mondatresz_ma', 'mondatresz_uj')
_NAGY = 'A-ZÁÉÍÓÖŐÚÜŰ'
_KONYV = r'(?:[1-5] ?)?[%s][^\W\d_]*' % _NAGY
_FEJ = re.compile(r'(?<![\w.])(?P<k>%s)\.? (?P<f>\d{1,3}):(?P<v>\d{1,3})(?!\d)' % _KONYV)
# folytatás: „, 15”, „, 27:43”, „; 88:4”; nem folytatás, ha a szám után könyvnév + szám jön („, 2 Kor 3:4”)
_FOLYT = re.compile(r'\s*(?P<jel>[,;])\s*(?:(?P<f>\d{1,3}):)?(?P<v>\d{1,3})(?![\d:])(?!\s*[%s][^\W\d_]*\.?\s*\d)' % _NAGY)
_TART = re.compile(r'\s*[-–]\s*(?:(?P<f>\d{1,3}):)?(?P<v>\d{1,3})(?![\d:])')
_ALAK = re.compile(r'^(?P<k>\S+) (?P<f>\d+):(?P<v>\d+) \((?P<cimke>[^:()]+): (?P<rf>\d+):(?P<rv>\d+)\)$')
_UTOTAG = re.compile(r'(?:kk|ff|k|f)(?![^\W\d_])')   # a „7k” betűje a számhoz tartozik
_ZAROJEL = re.compile(r'\s*\((?P<b>[^()]*?)>?\)')


def _tokenek(szoveg):
    """A szöveg igehely-hivatkozásai sorrendben: könyv, fejezet, vers, a cserélendő szakasz (eleje, vége), a tartomány vége,
    a lánc száma, és hogy folytatás-e fejezet nélkül."""
    ki = []
    for lanc, m in enumerate(_FEJ.finditer(szoveg)):
        k, f = m.group('k').replace(' ', ''), int(m.group('f'))
        akt, eleje, fnelkul = m, m.start(), False
        v = int(m.group('v'))
        while True:
            t = _TART.match(szoveg, akt.end())
            vege = t.end() if t else akt.end()
            tart = (int(t.group('f') or f), int(t.group('v'))) if t else None
            ki.append({'k': k, 'f': f, 'v': v, 'eleje': eleje, 'vege': vege, 'tart': tart, 'lanc': lanc,
                       'fnelkul': fnelkul})
            n = _FOLYT.match(szoveg, vege)
            if not n or (n.group('jel') == ';' and not n.group('f')):
                break
            akt = n
            fnelkul = not n.group('f')
            f = int(n.group('f') or f)
            v = int(n.group('v'))
            eleje = n.start('f') if n.group('f') else n.start('v')
    return ki


def _hely(t):
    return '%s %d:%d' % (t['k'], t['f'], t['v'])


def _uj_alak(r, t):
    """A csere szövege; tartománynál a vég a kezdet eltolásával váltódik. None: nem képezhető."""
    alak = r['cikk_alak']
    if t['tart'] is None:
        return alak
    m = _ALAK.match(alak)
    if not m:
        return None
    f, v, rf, rv = (int(m.group(x)) for x in ('f', 'v', 'rf', 'rv'))
    vf, vv = t['tart']
    uf, uv = vf + (f - rf), vv + (v - rv)
    if uv < 1 or uf < 1:
        return None
    uj = '%d' % uv if uf == f else '%d:%d' % (uf, uv)
    regi = '%d' % vv if vf == rf else '%d:%d' % (vf, vv)
    return '%s %d:%d-%s (%s: %d:%d-%s)' % (m.group('k'), f, v, uj, m.group('cimke'), rf, rv, regi)


def atir(szoveg, sorok):  # ok: D84
    """(új szöveg, [(sorszám, thayer_szam, ok)]) egy szakaszra. `sorok`: a szakasz táblasorai (dict)."""
    nevsor, cserek, foglalt, mondat_kesz = [], [], [], set()
    # B minta: a teljes mondatrész; a `>` törlése előtti és utáni alakot is keressük
    for r in sorted((r for r in sorok if r['mondatresz_ma']), key=lambda r: int(r['sorszam'])):
        ma, uj = r['mondatresz_ma'], r['mondatresz_uj']
        if (ma, uj) in mondat_kesz:
            continue
        for alak in (ma, ma.replace('>', '')):
            if szoveg.count(alak) == 1:
                i = szoveg.index(alak)
                foglalt.append((i, i + len(alak)))
                cserek.append((i, i + len(alak), uj))
                mondat_kesz.add((ma, uj))
                break
        else:
            nevsor.append((r['sorszam'], r['thayer_szam'], 'a mondatrész nem egyszer áll a szövegben'))
    tok = [t for t in _tokenek(szoveg) if not any(a <= t['eleje'] < b for a, b in foglalt)]
    csoport = {}
    for r in sorted((r for r in sorok if not r['mondatresz_ma']), key=lambda r: int(r['sorszam'])):
        csoport.setdefault(r['thayer_szam'], []).append(r)
    terv = []  # (token, sor, új szöveg)
    for szam, rk in csoport.items():
        if all(r['cikk_alak'] == r['thayer_szam'] for r in rk):
            continue  # nincs mit cserélni (nincs_link)
        konyv = szam.replace(' ', '')
        illo = [t for t in tok if _hely(t).replace(' ', '') == konyv]
        ok = None
        if any(r['cikk_alak'].startswith('(') for r in rk):
            ok = 'a cikk_alak nem írható ki (a pár másik tagja tartalmazza)'
        elif len(illo) != len(rk):
            ok = 'a szövegben %d ilyen hivatkozás, a táblában %d sor' % (len(illo), len(rk))
        if not ok:
            par = []
            for t, r in zip(illo, rk):
                if r['cikk_alak'] == r['thayer_szam']:
                    continue
                uj = _uj_alak(r, t)
                if uj is None:
                    ok = 'a tartomány vége nem váltható át'
                    break
                par.append((t, r, uj))
        if ok:
            nevsor.extend((r['sorszam'], r['thayer_szam'], ok) for r in rk)
        else:
            terv.extend(par)
    # lánc-kétértelműség: a fejezet nélküli, cserével nem érintett folytatás nem örökölhet más fejezetet
    cserelt = {id(t): r for t, r, _u in terv}
    rossz = set()
    utolso = {}
    for t in tok:
        r = cserelt.get(id(t))
        if r is not None:
            utolso[t['lanc']] = int(r['karoli_vers'].rsplit(' ', 1)[1].split(':')[0])
        elif t['fnelkul'] and utolso.get(t['lanc'], t['f']) != t['f']:
            rossz.add(t['lanc'])
    for t, r, uj in terv:
        if t['lanc'] in rossz:
            nevsor.append((r['sorszam'], r['thayer_szam'], 'a lánc nem cserélt folytatása más fejezetet örökölne'))
        else:
            vege = t['vege']
            u = _UTOTAG.match(szoveg, vege)
            if u:
                uj, vege = uj.replace(' (', u.group(0) + ' (', 1), u.end()
            cserek.append((t['eleje'], vege, uj))
    cserek.sort()
    karoli = {r['karoli_vers'].replace(' ', '') for t, r, _u in terv if t['lanc'] not in rossz}
    torlendo = []
    for t, _r, _u in terv:
        z = _ZAROJEL.match(szoveg, t['vege'])
        if t['lanc'] in rossz or not z:
            continue
        belso = z.group('b')
        bt = _tokenek(belso)
        if bt and bt[-1]['vege'] == len(belso) and bt[0]['eleje'] == 0 and len({x['lanc'] for x in bt}) == 1 \
                and all(_hely(x).replace(' ', '') in karoli and not x['tart'] for x in bt):
            torlendo.append((z.start(), z.end(), ''))
    for a, b, uj in sorted(set(cserek + torlendo), reverse=True):
        szoveg = szoveg[:a] + uj + szoveg[b:]
    return szoveg, nevsor


def van_hianyjel(szakaszok):
    """Igaz, ha a szócikk szakaszainak (`thayer_fa` sorai, a harmadik tag a magyar szöveg) valamelyikében hiányjel áll."""
    return any(HIANYJEL in (s[2] or '').replace('(%s)' % HIANYJEL, '') for s in szakaszok if s)     # a „([…])” nem igehely


def b85_thayer_versszam(b):
    """B85 — a versszám-átváltás táblája: {(strong, szakasz): [sor]}, a `cikk_alak` nélküli sorok kihagyva."""
    def betolt():
        ki = {}
        for r in b._tabla('B85', oszlopok=_OSZLOPOK).szotarak():
            if r['cikk_alak']:
                ki.setdefault((r['strong'], r['szakasz']), []).append(r)
        return ki
    b._tabla('B85', oszlopok=('strong',))  # az olvasás naplózása minden hívásnál
    return b.egyszer('B85', betolt)


def alkalmaz(b, strong, szakasz, szoveg):
    """A `thayer_fa` hívása: a magyar szakaszszöveg a Károli-számozással; üres szöveg és érintetlen szakasz változatlan.
    A normalizáló `NormalizaltSzoveg`-e (ha van `nyers`) a nyers alakkal együtt marad (a glossza abból nyerődik)."""
    sorok = b85_thayer_versszam(b).get((strong, str(szakasz))) if szoveg else None
    if not sorok:
        return szoveg
    uj = atir(str(szoveg), sorok)[0]
    if uj == szoveg:
        return szoveg
    return type(szoveg)(uj, szoveg.nyers) if hasattr(szoveg, 'nyers') else uj
