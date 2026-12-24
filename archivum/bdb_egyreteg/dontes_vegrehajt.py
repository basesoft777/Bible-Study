#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV, egyszeri migráció (F241-KI23.9): a szerkesztő 2026-12-23-i döntése a már élő BDB-javításokról.

Marad: szórend, kötőjel, pe_mem, átírás, egyéb, csak mássalhangzós egyezés, valódi igehelycsere. Nyers (bf3ead404)
alakra áll, angolban és a magyar párjában: a) res_dalet / B78 / hivatkozas(_kezi), amelyet sem a Sefaria az adott
helyen, sem az idézett vers nem igazol; b) „[…]” beszúrás, ahol a Sefaria ugyanott nem mutat idegen írást;
c) ellentmondó hely, ahol a vers nem az új alakot igazolja; d) a vak minta rontott cseréi.

„Az adott helyen”: a cella és a Sefaria-cikk horgonysora (héber szavak mássalhangzói, kanonikus igehelyek); az új
alak a bal vagy a jobb szomszéd horgonnyal együtt, folytonosan áll a cikkben, a régi alak nem. Ha nincs horgony,
a hely gépileg nem köthető: nem igazolás.

`visszaallit` [--ir]: adattáblák, a napló csereisorai, nyitott_cserek.tsv, bdb_forras_jelolt.tsv.
`lezar` [--ir]: ATEMELT-tételek, indok, `szarmaztatott` sorok, összegző táblázat (a sefaria_tanu_meres.py után).
TSV: split / join.
"""
import collections
import hashlib
import os
import re
import subprocess
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
os.environ.setdefault('PARDES_TANU_BDB', os.path.expanduser('~/tanu_archivum/pardes_tanu/bdb/api'))
import vers_proba as V  # noqa: E402
import sefaria_tanu_meres as S  # noqa: E402
import visszaallit as R  # noqa: E402
from kotes_hatarjel import olvas, tabla  # noqa: E402

B = V.B
GY, MAPPA, EN, HU = V.GY, V.MAPPA, V.EN_UT, V.HU_UT
NAPLO, NYITOTT = MAPPA + 'naplo.tsv', MAPPA + 'nyitott_cserek.tsv'
JELOLT = 'adat/bdb_forras_jelolt.tsv'
ALAP = 'bf3ead404'
DONTES = 'a szerkesztő, 2026-12-23: a már élő BDB-javítás marad, ha a csoportja mintája legalább 98%-ban jó'
POT = '[…]'
NEZETT = (('H8034', '26:35', '26:25', '1Móz 26:25'), ('H4480', 'מֶּן', 'פֶּן', '1Móz 31:24'))
st_kulcs = V.strong_kulcs
TOKEN = re.compile('(?P<hiv>%s)|(?P<heb>[\u0591-\u05bd\u05bf\u05c1-\u05c7\u05d0-\u05ea\u05f3]+)' % V.HIV.pattern)
IDEGEN = ('\u0530-\u058f\u0600-\u08ff\u1200-\u139f\u2c80-\u2cff\ufb50-\ufdff\ufe70-\ufeff'
          '\U00010800-\U00010fff\U00012000-\U000123ff')
FOLYO = re.compile('(?P<f>[%s][%s\u0300-\u036f]*)|(?P<heb>[\u0591-\u05c7\u05d0-\u05ea\u05f3]+)|(?P<num>\\d+)|'
                   '(?P<w>[A-Za-z\u00c0-\u024f\u02b0-\u036f\u1e00-\u1eff]+)' % (IDEGEN, IDEGEN))
mh = lambda w: ''.join(c for c in w if 'א' <= c <= 'ת')


def git(p):
    return subprocess.run(['git', '-C', GY, 'show', ALAP + ':' + p], capture_output=True, check=True).stdout.decode('utf-8')


def irott(t):
    """Az idegen írás betűi, jelek nélkül."""
    return ''.join(c for c in unicodedata.normalize('NFKD', t) if unicodedata.category(c).startswith('L'))


def jelek(t):
    """[(fajta, érték)]: idegen írás, héber, szám, latin szó; az egymást követő idegen szavak egy jel."""
    ki = []
    for m in FOLYO.finditer(t):
        if m['f']:
            if ki and ki[-1][0] == 'f':
                ki[-1] = ('f', ki[-1][1] + irott(m['f']))
            else:
                ki.append(('f', irott(m['f'])))
        elif m['heb']:
            if mh(m['heb']):
                ki.append(('heb', mh(m['heb'])))
        elif m['num']:
            ki.append(('num', m['num']))
        else:
            ki.append(('w', m['w'].lower()))
    return ki


def illik(a, b):
    """A feloldott és a rövidített szó egyezik (Sabean ~ Sab.); az idegen írás részként is."""
    if a == b:
        return True
    if a[0] != b[0]:
        return False
    if a[0] == 'f':
        return bool(a[1] and b[1]) and (a[1] in b[1] or b[1] in a[1])
    return a[0] == 'w' and min(len(a[1]), len(b[1])) >= 2 and (
        a[1].startswith(b[1]) or b[1].startswith(a[1]) or a[1].endswith(b[1]))


def horgonyok(t, konyvek):
    """[(kezdet, vég, token)]: `R:könyv f:v` és `H:mássalhangzók`; a könyv a megelőző hivatkozásból öröklődik."""
    ki, konyv = [], None
    for m in TOKEN.finditer(t):
        if m['hiv']:
            h = V.HIV.match(m['hiv'])
            if h[1]:
                konyv = konyvek.get(h[1].replace(' ', ''), konyv if h[1] in ('Qr', 'Kt') else None)
            if konyv:
                ki.append((m.start(), m.end(), 'R:%s %d:%d' % (konyv, int(h[2]), int(h[3]))))
        elif mh(m['heb']):
            ki.append((m.start(), m.end(), 'H:' + mh(m['heb'])))
    return ki


def resz(cella, p, darab, utana_hossz, konyvek):
    """(bal szomszéd, a darab horgonyai, jobb szomszéd) a `cella[:p] + darab + utána` szövegben."""
    elozo = cella[max(p - 300, 0):p]
    t = elozo + darab + cella[p + utana_hossz:p + utana_hossz + 60]
    a, z = len(elozo), len(elozo) + len(darab)
    h = horgonyok(t, konyvek)
    n = [x[2] for x in h if x[0] < z and x[1] > a]
    bal = [x[2] for x in h if x[1] <= a and a - x[1] < 80]
    jobb = [x[2] for x in h if x[0] >= z and x[0] - z < 80]
    return (bal[-1:] or [None])[0], n, (jobb[:1] or [None])[0]


class Sefaria:
    def __init__(self, konyvek):
        self.ck = S.Cikkek(os.environ['PARDES_TANU_BDB'])
        self.konyvek, self.memo = konyvek, {}
        # a szócikk megkeresése (nem tanúság): a Strong-szám, a bdb_jp_sefaria rid-jei, és a szomszédos
        # Strong nélküli gyökcikkek (a mi szócikkünk szélén álló gyök-bekezdés a Sefariában külön bejegyzés)
        self.rid = {}
        for x in list(self.ck.cimszo.values()):
            self.rid.update(x)
        self.jp = collections.defaultdict(set)
        with open(os.path.join(GY, 'adat/bdb_jp_sefaria.tsv'), encoding='utf-8') as g:
            for x in g.read().split('\n'):
                m = x.split('\t')
                if len(m) > 3 and m[3].startswith('BDB'):
                    self.jp[m[0]].add(m[3])

    def cikkek(self, st):
        n = str(int(re.match(r'H0*(\d+)', st)[1]))
        c = dict(self.ck.strong.get(n, {}))
        if not c:
            for h in sorted(self.ck.fej.get(n, ())):
                c.update(self.ck.cimszo.get(h, {}))
        c.update({r: self.rid[r] for r in self.jp.get(st, ()) if r in self.rid})
        for r in list(c):
            m = re.match(r'([A-Z]+)(\d+)$', str(r))
            for irany in (-1, 1):
                for d in (1, 2):
                    e = m and '%s%0*d' % (m[1], len(m[2]), int(m[2]) + irany * d)
                    if e not in self.rid or self.rid[e][1].get('strong_numbers'):
                        break
                    c[e] = self.rid[e]
        return c

    def __call__(self, st):
        """(horgonysor '|a|b|' alakban, folyó tokenek [(fajta, érték)])."""
        if st not in self.memo:
            c = self.cikkek(st)
            sorok, folyo = [], []
            for _rid, (_fajl, e) in sorted(c.items(), key=lambda x: str(x[0])):
                for s in B._szovegertekek(e, {'headword', 'definition'}):
                    def jel(m):
                        r = re.match(r'(.+?) (\d+)[:.](\d+)', m[1])
                        k = r and self.konyvek.get(r[1].replace(' ', ''))
                        return ' ⟦%s %d:%d⟧ ' % (k, int(r[2]), int(r[3])) if k else ' ' + m[2] + ' '
                    t = re.sub(r'<a [^>]*?data-ref="([^"]+)"[^>]*>(.*?)</a>', jel, s)
                    t = B._CIMKE_RX.sub('', t)
                    for darab in re.split('(⟦[^⟧]*⟧)', t):
                        if darab.startswith('⟦'):
                            sorok.append('R:' + darab[1:-1])
                            folyo.append(('num', darab[:-1].rsplit(':', 1)[1]))
                            continue
                        for m in FOLYO.finditer(darab):
                            if m['f']:
                                if folyo and folyo[-1][0] == 'f':
                                    folyo[-1] = ('f', folyo[-1][1] + irott(m['f']))
                                else:
                                    folyo.append(('f', irott(m['f'])))
                            elif m['heb']:
                                if mh(m['heb']):
                                    sorok.append('H:' + mh(m['heb']))
                                    folyo.append(('heb', mh(m['heb'])))
                            elif m['num']:
                                folyo.append(('num', m['num']))
                            else:
                                folyo.append(('w', m['w'].lower()))
                sorok.append('#')
            self.memo[st] = ('|%s|' % '|'.join(sorok), folyo)
        return self.memo[st]

    def szavakkal(self, st, cella, p, regi, uj):
        """A beírt idegen írású vagy latin szó a szomszéd szavával együtt áll-e a cikkben (a régi környezet nem)."""
        folyo = self(st)[1]
        uj_j, regi_j = jelek(uj), jelek(regi)
        uj_szavak = [x for x in uj_j if x[0] in ('f', 'w') and x not in regi_j and x[1]]
        if not uj_szavak or not folyo:
            return False
        elozo, utana = jelek(cella[max(p - 80, 0):p])[-2:], jelek(cella[p + len(uj):p + len(uj) + 80])[:2]
        sor = elozo + uj_j + utana
        for x in uj_szavak:
            i = next(k for k in range(len(elozo), len(sor)) if sor[k] == x)
            bal, jobb = (sor[i - 1] if i else None), (sor[i + 1] if i + 1 < len(sor) else None)
            if not any(illik(y, x) and ((bal and any(illik(z, bal) for z in folyo[max(k - 2, 0):k]))
                                        or (jobb and jobb[0] != 'num' and any(illik(z, jobb)
                                                                               for z in folyo[k + 1:k + 3])))
                       for k, y in enumerate(folyo)):
                return False
        return True

    def helyen(self, st, cella, p, regi, uj):
        if self.szavakkal(st, cella, p, regi, uj):
            return True
        sor = self(st)[0]
        bal, n, jobb = resz(cella, p, uj, len(uj), self.konyvek)
        obal, o, ojobb = resz(cella, p, regi, len(uj), self.konyvek)
        if n == o:
            return False

        def all_e(b, kozep, j):
            alakok = []
            if b:
                alakok.append([b] + kozep)
            if j:
                alakok.append(kozep + [j])
            if len(kozep) >= 2:
                alakok.append(kozep)
            return any(len(x) >= 2 and '|%s|' % '|'.join(x) in sor for x in alakok)
        if not all_e(bal, n, jobb):
            return False
        return not (o and all_e(obal, o, ojobb))

    def idegen(self, st, cella, p, uj):
        """A `uj` minden „[…]” helyén idegen írás áll-e a cikkben, ugyanazzal a megelőző és követő szóval."""
        folyo = self(st)[1]
        jelek = lambda t: [('heb', mh(m['heb'])) if m['heb'] else ('num', m['num']) if m['num'] else
                           ('w', m['w'].lower()) if m['w'] else None for m in FOLYO.finditer(t)
                           if m['num'] or m['w'] or (m['heb'] and mh(m['heb']))]
        egesz = cella[max(p - 120, 0):p] + uj + cella[p + len(uj):p + len(uj) + 120]
        a = min(p, 120)
        helyek = [m.start() for m in re.finditer(re.escape(POT), egesz) if a - 2 <= m.start() <= a + len(uj)]
        if not helyek:
            return False
        for h in helyek:
            elotte = [x for x in jelek(egesz[:h].split(POT)[-1]) if x]
            utana = [x for x in jelek(egesz[h + len(POT):].split(POT)[0]) if x]
            if not elotte:
                return False
            p1, n1 = elotte[-1], (utana[0] if utana else None)
            sef_helyek = [i for i, x in enumerate(folyo) if i and x[0] == 'f' and illik(folyo[i - 1], p1)]
            if any(n1 is None or any(illik(y, n1) for y in folyo[i + 1:i + 7]) for i in sef_helyek):
                continue
            # a követő szó eltérhet (rövidítés, tagolás): egyértelmű, ha a szó utáni idegen írás a cikkben és a
            # szakaszban is pontosan egyszer áll
            itt = [x for x in re.findall(r'([A-Za-z]+)[ ]*\[…\]', cella[:p] + uj + cella[p + len(uj):])
                   if p1[0] == 'w' and x.lower() == p1[1]]
            if not (len(sef_helyek) == 1 and len(itt) == 1):
                return False
        return True


def osztalyok(r):
    return [] if r['ok'].startswith('azonositatlan') else r['ok'].split('+')


def mozgott(t):
    return collections.Counter(w for w in re.findall('[\u0591-\u05bd\u05bf\u05c1-\u05c7\u05d0-\u05ea]+|\\d+:\\d+', t)
                               if len(mh(w)) > 1 or ':' in w)


def csak_betuk(t, pot):
    """`t` a `pot` darab „[…]” beszúrás nélkül."""
    for _ in range(pot):
        for minta in (' ' + POT, POT + ' ', POT):
            if minta in t:
                i = t.rfind(minta)
                t = t[:i] + t[i + len(minta):]
                break
    return t


def naplo_olvas_nyers():
    s = olvas(NAPLO)
    ix = {c: i for i, c in enumerate(s[1].split('\t'))}
    return s, ix


def visszaallit(ir):
    if os.path.exists(os.path.join(GY, NYITOTT)):
        raise SystemExit('HIBA: már lefutott (%s megvan)' % NYITOTT)
    v = V.Versek()
    n = V.Naplo(v)
    sef = Sefaria(v.konyv)
    with open(os.path.join(GY, MAPPA, 'ellentmondas.tsv'), encoding='utf-8') as f:
        e = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    ellent = {x[0] for x in e[1:]}
    with open(os.path.join(GY, MAPPA, 'vak/rontott.tsv'), encoding='utf-8') as f:
        rontott = {x.split('\t')[1] for x in f.read().split('\n')[1:] if x and not x.startswith('#')
                   and x.split('\t')[1].startswith('bdb_pr-')}
    if len(rontott) != 31:
        raise SystemExit('HIBA: rontott.tsv: %d sor' % len(rontott))

    cserek = [r for _i, r in n.cserek()]
    info, stat_par = {}, collections.Counter()
    n0_, ns_ = tabla(git(EN).split('\n'))
    nyers_en_szakasz = {(m[n0_['strong']], m[n0_['sorszam']]): m[n0_['szoveg']] for _n, m in ns_}
    for r in cserek:
        st, sz = n.kulcs(r)
        p, cella = int(r['pozicio']), n.cella(r)
        o = osztalyok(r)
        res = 'res_dalet' in o or R.dalet_res(r['regi'], r['uj'])
        b78 = 'B78' in o
        hiv = any(x in ('hivatkozas', 'hivatkozas_kezi') for x in o)
        pot = max(r['uj'].count(POT) - r['regi'].count(POT), 0)
        a_kell = res or b78 or hiv
        ra = resz(cella, p, r['regi'], len(r['uj']), v.konyv)[1]
        ua = resz(cella, p, r['uj'], len(r['uj']), v.konyv)[1]
        if a_kell and pot and ra == ua and not res and not b78:
            a_kell = False                              # a hivatkozás-osztály puszta „[…]” sora: a b) pont dönt
        fordit = b78 and not re.search('[א-ת0-9]', r['regi'] + r['uj']) and not ra and not ua
        igazolt = False
        if a_kell and not fordit:
            igazolt = sef.helyen(st, cella, p, r['regi'], r['uj']) or n.proba(r)['eredmeny'] == 'uj'
        if a_kell and b78 and not fordit and not igazolt and ra == ua and r['tabla'] == HU:
            # a magyar B78 szövegcseréje az angol párjával (a nyers angol szakasszal) összevetve
            cimek = [sz[2:]] if sz.startswith('sz') else [c for s_, c in nyers_en_szakasz if s_ == st]
            uj_, regi_ = r['uj'].strip(), r['regi'].strip()
            igazolt = len(uj_) >= 4 and any(uj_ in nyers_en_szakasz.get((st, c), '')
                                            and regi_ not in nyers_en_szakasz.get((st, c), '') for c in cimek)
            stat_par[bool(igazolt)] += 1
        idegen = pot and sef.idegen(st, cella, p, r['uj'])
        sig = (tuple(ra), tuple(ua), re.sub(r'[\w\s\u0591-\u05f4]', '', r['regi']),
               re.sub(r'[\w\s\u0591-\u05f4]', '', r['uj']))
        info[r['azon']] = dict(r=r, st=st, sz=sz.replace('sz', '') if sz != 'teljes' else sz,
                               ny='en' if r['tabla'] == EN else 'hu', res=res, b78=b78, hiv=hiv, pot=pot,
                               a_kell=a_kell, fordit=fordit, igazolt=igazolt, idegen=idegen, sig=sig)
    vers_itelet = {}
    for a, i in info.items():
        if a not in ellent:
            continue
        r = i['r']
        vers_itelet[a] = n.proba(r)['eredmeny']
        hely = next((h for st, regi, uj, h in NEZETT if st == i['st'] and regi in r['regi'] and uj in r['uj']), None)
        if hely:                            # a megnevezett vers dönt (1Móz 26:25; 1Móz 31:24)
            szavai = [w[0] for w in v.vers[hely]]
            if st_kulcs(i['st']) == 4480:
                vers_itelet[a] = 'uj' if 'פנ' in szavai and 'מנ' not in szavai else 'egyik_sem'
            else:
                vers_itelet[a] = 'uj' if any(8034 in w[2] for w in v.vers[hely]) else 'egyik_sem'
            print('  nevezett hely:', a, hely, v.szoveg(hely), '->', vers_itelet[a])
    # a pár: (strong, szakasz, horgonyok); az angol sor ítélete a magyar párjáé is, a `teljes` sor a Strong szerint
    csoport, strong_sig = collections.defaultdict(list), collections.defaultdict(list)
    for a, i in info.items():
        if i['sz'] != 'teljes':
            csoport[(i['st'], i['sz'], i['sig'])].append(a)
            strong_sig[(i['st'], i['sig'])].append(a)
    for a, i in info.items():
        if i['sz'] == 'teljes':
            if (i['st'], i['sig']) not in strong_sig:
                csoport[(i['st'], 'teljes', i['sig'])].append(a)
    teljesek = collections.defaultdict(list)
    for a, i in info.items():
        if i['sz'] == 'teljes' and (i['st'], i['sig']) in strong_sig:
            teljesek[(i['st'], i['sig'])].append(a)

    def dont(sajat, vezeto):
        ki = []
        i = info[sajat]
        if i['fordit']:
            ki.append('a: fordítási, tanúval nem mérhető')
        elif i['a_kell'] and not any(info[x]['igazolt'] for x in vezeto):
            ki.append('a: sem a Sefaria az adott helyen, sem az idézett vers nem igazolja')
        if i['pot'] and not any(info[x]['idegen'] for x in vezeto):
            ki.append('b: a Sefaria ugyanott nem mutat idegen írást a „[…]” helyén')
        return ki

    okok = {}
    for kulcs, tagok in csoport.items():
        minden = list(dict.fromkeys(tagok + teljesek.get((kulcs[0], kulcs[2]), [])))
        angol = [a for a in tagok if info[a]['ny'] == 'en']
        kozos = []
        if any(vers_itelet.get(a, 'uj') != 'uj' for a in minden):
            kozos.append('c: ellentmondó hely, a vers nem az új alakot igazolja')
        if any(a in rontott for a in minden):
            kozos.append('d: a vak mintában rontott csere')
        for a in tagok:
            okok[a] = dont(a, angol or [a]) + kozos

    for kulcs, tagok in teljesek.items():
        angol = [a for a in strong_sig[kulcs] if info[a]['ny'] == 'en']
        minden = strong_sig[kulcs] + tagok
        kozos = []
        if any(vers_itelet.get(a, 'uj') != 'uj' for a in minden):
            kozos.append('c: ellentmondó hely, a vers nem az új alakot igazolja')
        if any(a in rontott for a in minden):
            kozos.append('d: a vak mintában rontott csere')
        for a in tagok:
            okok[a] = dont(a, angol or [a]) + kozos

    reszek = {}
    for a, ok in okok.items():
        if not ok:
            continue
        i = info[a]
        r, o = i['r'], osztalyok(i['r'])
        marado = [x for x in o if x not in ('res_dalet', 'B78', 'hivatkozas', 'hivatkozas_kezi')]
        t = None
        if all(x[0] in 'ab' for x in ok) and marado:
            if all(x[0] == 'a' for x in ok) and i['res'] and not i['b78'] and not i['hiv']:
                t = R.reszleges(r['regi'], r['uj'])
            elif all(x[0] == 'b' for x in ok):
                t = csak_betuk(r['uj'], i['pot'])
        if t and t not in (r['regi'], r['uj']):
            reszek[a] = t

    # az egyik cseréből a másikba átkerülő szó: a két csere együtt áll vissza
    cellankent = collections.defaultdict(list)
    for a, i in info.items():
        cellankent[(i['r']['tabla'], i['r']['kulcs'], i['r']['mezo'])].append(a)
    kapcsolt = 0
    for tagok in cellankent.values():
        tagok.sort(key=lambda a: int(info[a]['r']['pozicio']))
        ki_, be = {}, {}
        for a in tagok:
            x, y = mozgott(info[a]['r']['regi']), mozgott(info[a]['r']['uj'])
            ki_[a], be[a] = x - y, y - x
        valtozott = True
        while valtozott:
            valtozott = False
            for a in tagok:
                if not okok.get(a) or a in reszek:
                    continue
                pa = int(info[a]['r']['pozicio'])
                for b in tagok:
                    if not okok.get(b) and abs(int(info[b]['r']['pozicio']) - pa) < 200 \
                            and ((ki_[a] & be[b]) or (be[a] & ki_[b])):
                        okok[b] = ['kapcsolt: a szó a visszaállított %s cseréből került át' % a]
                        kapcsolt += 1
                        valtozott = True

    stat = collections.Counter()
    for a, ok in okok.items():
        stat[(info[a]['ny'], 'vissza' if ok and a not in reszek else 'részleges' if ok else 'marad')] += 1
        for x in ok:
            stat[('ok', info[a]['ny'], x.split(':')[0])] += 1
        if ok and info[a]['fordit']:
            stat[('fordítási', info[a]['ny'])] += 1
    stat['kapcsolt'] = kapcsolt
    stat['B78 szövegcsere az angol párral: igazolt'] = stat_par[True]
    for k, x in sorted(stat.items(), key=str):
        print(k, x)
    for a, i in info.items():
        if a in ellent and i['st'] in ('H8034', 'H4480') or (i['st'] in ('H1928', 'H1909') and i['res']):
            print('  nézett:', a, i['st'], i['sz'], i['ny'], i['r']['regi'][:30], '->', i['r']['uj'][:30],
                  'vers=%s' % n.proba(i['r'])['eredmeny'], okok[a] or 'marad')

    # a táblák
    en, hu = olvas(EN), olvas(HU)
    eredeti = {EN: list(en), HU: list(hu)}
    ei_, es = tabla(en)
    hi, hs = tabla(hu)
    soridx = {EN: {'strong=%s|sorszam=%s' % (m[ei_['strong']], m[ei_['sorszam']]): n_ for n_, m in es}, HU: {}}
    for n_, m in hs:
        soridx[HU]['|'.join('%s=%s' % (c, m[hi[c]]) for c in
                            ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo'))] = n_
    nyers_en, nyers_hu = git(EN).split('\n'), git(HU).split('\n')
    a0, as0 = tabla(nyers_en)
    alap_en = {(m[a0['strong']], m[a0['sorszam']]): m for _n, m in as0}
    b0, bs0 = tabla(nyers_hu)
    alap_hash = {n_: m[b0['forras_hash']] for n_, m in zip((n_ for n_, _ in hs), (m for _, m in bs0))}
    sha = lambda jel, t: hashlib.sha1(' '.join(x for x in (jel, t) if x).encode('utf-8')).hexdigest()
    regi_sha = {sha(m[ei_['jel']], m[ei_['szoveg']]): n_ for n_, m in es}

    nsor, ix = naplo_olvas_nyers()
    torolt, uj_alak, uj_poz, erintett = set(), {}, {}, {EN: set(), HU: set()}
    for (tab, kulcs, mezo), tagok in cellankent.items():
        n_ = soridx[tab][kulcs]
        t_ = en if tab == EN else hu
        col = (ei_ if tab == EN else hi)[mezo]
        m = t_[n_].split('\t')
        regi_cella = cella = m[col]
        eltolas, cserek_ = 0, []
        for a in tagok:                                          # balról jobbra
            r = info[a]['r']
            p = int(r['pozicio'])
            if regi_cella[p:p + len(r['uj'])] != r['uj']:
                raise SystemExit('HIBA: %s: a cella nem egyezik a naplóval' % a)
            cel = None if not okok[a] else reszek.get(a, r['regi'])
            uj_poz[a] = p + eltolas
            if cel is None:
                continue
            cserek_.append((p, len(r['uj']), cel))
            eltolas += len(cel) - len(r['uj'])
            if cel == r['regi']:
                torolt.add(a)
            else:
                uj_alak[a] = cel
        for p, h, cel in reversed(cserek_):
            cella = cella[:p] + cel + cella[p + h:]
        if cella != regi_cella:
            m[col] = cella
            t_[n_] = '\t'.join(m)
            erintett[tab].add(n_)
    # belso_fejek, eredet, forras_hash
    for n_ in sorted(erintett[EN]):
        m = en[n_].split('\t')
        k = (m[ei_['strong']], m[ei_['sorszam']])
        nyers = alap_en[k]
        t = m[ei_['szoveg']]
        if t == nyers[a0['szoveg']]:
            m[ei_['belso_fejek']], m[ei_['eredet']] = nyers[a0['belso_fejek']], 'nyers'
        else:
            if m[ei_['belso_fejek']]:
                m[ei_['belso_fejek']], _ = S.M.fej_igazit(t, m[ei_['belso_fejek']])
            marad = set()
            for a in cellankent.get((EN, 'strong=%s|sorszam=%s' % k, 'szoveg'), []):
                if a not in torolt:
                    marad |= set(osztalyok(info[a]['r'])) or {'egyeb'}
            if m[ei_['eredet']].startswith('javitott:'):
                volt = m[ei_['eredet']].split(':', 1)[1].split(',')
                m[ei_['eredet']] = 'javitott:' + ','.join([x for x in volt if x in marad] or volt)
        en[n_] = '\t'.join(m)
    uj_sha = {}
    for s_, n_ in regi_sha.items():
        m = en[n_].split('\t')
        k = (m[ei_['strong']], m[ei_['sorszam']])
        u = sha(m[ei_['jel']], m[ei_['szoveg']])
        if u != s_:
            uj_sha[s_] = (u, m[ei_['szoveg']] == alap_en[k][a0['szoveg']])
    for n_, _m in hs:
        m = hu[n_].split('\t')
        h = m[hi['forras_hash']]
        if m[hi['szotar']] == 'BDB' and h in uj_sha and h != alap_hash[n_]:
            u, nyersre = uj_sha[h]
            m[hi['forras_hash']] = alap_hash[n_] if nyersre else u
            hu[n_] = '\t'.join(m)
            erintett[HU].add(n_)
            stat['forras_hash követve'] += 1
    for tab, t_ in ((EN, en), (HU, hu)):
        mas = {k for k, (x, y) in enumerate(zip(eredeti[tab], t_)) if x != y}
        if len(t_) != len(eredeti[tab]) or mas != erintett[tab]:
            raise SystemExit('HIBA: %s: idegen sor változott' % tab)
        oszl = (ei_ if tab == EN else hi)
        engedett = {oszl[c] for c in (('szoveg', 'belso_fejek', 'eredet') if tab == EN
                                      else ('forditas_hu', 'forras_hash'))}
        for k in mas:
            x, y = eredeti[tab][k].split('\t'), t_[k].split('\t')
            if len(x) != len(y) or any(x[c] != y[c] for c in range(len(x)) if c not in engedett):
                raise SystemExit('HIBA: %s: idegen cella változott' % tab)
        print(tab, 'változott sor', len(mas), 'forras_hash követve', stat['forras_hash követve'])

    # a napló, a nyitott lista, a jelöltek
    uj_naplo = nsor[:2]
    for s in nsor[2:]:
        m = s.split('\t')
        if len(m) != len(ix):
            uj_naplo.append(s)
            continue
        if m[ix['fajta']] != 'csere':
            continue                                              # a származtatott sorokat a `lezar` állítja elő
        a = m[ix['azon']]
        if a in torolt:
            continue
        m[ix['pozicio']] = str(uj_poz[a])
        if a in uj_alak:
            m[ix['uj']] = uj_alak[a]
            m[ix['indok']] += ' | részleges visszaállítás (%s)' % '; '.join(okok[a])
        uj_naplo.append('\t'.join(m))
    nyitott, jelolt = [], []
    j = olvas(JELOLT)
    ji, js = tabla(j)
    megvan = {(m[ji['strong']], m[ji['sorszam']], m[ji['forras_alak']], m[ji['javitott_alak']]) for _n, m in js}
    bdbid = {(m[ei_['strong']], m[ei_['sorszam']]): m[ei_['bdb_id']] for _n, m in es}
    for a, ok in sorted(okok.items()):
        if not ok:
            continue
        i = info[a]
        r = i['r']
        mai = uj_alak.get(a, r['regi'])
        osz = r['ok']
        nyitott.append([i['ny'].replace('en', 'angol').replace('hu', 'magyar'), i['st'], i['sz'], mai, r['uj'], osz,
                        '; '.join(ok), a])
        if i['ny'] == 'en':
            k = (i['st'], i['sz'], r['regi'], r['uj'])
            if k not in megvan:
                megvan.add(k)
                sorr = {'strong': i['st'], 'sorszam': i['sz'], 'bdb_id': bdbid[(i['st'], i['sz'])], 'hiba': osz,
                        'szo_sorszam': '', 'elofordulas': '1', 'forras_alak': r['regi'], 'javitott_alak': r['uj'],
                        'allapot': 'jelolt_marad',
                        'indok': 'visszaállítva (a szerkesztő, 2026-12-23): ' + '; '.join(ok),
                        'proveniencia': 'scope=%s | forras=archivum/bdb_egyreteg/dontes_vegrehajt.py | ts=2026-12-23'
                        % i['st'], 'tanu': ''}
                jelolt.append('\t'.join(sorr[c] for c in j[[k_ for k_, s_ in enumerate(j)
                                                          if s_ and not s_.startswith('#')][0]].split('\t')))
    print('törölt naplósor', len(torolt), 'részleges', len(uj_alak), 'nyitott', len(nyitott), 'új jelölt', len(jelolt))
    if ir:
        for tab, t_ in ((EN, en), (HU, hu)):
            with open(os.path.join(GY, tab), 'w', encoding='utf-8', newline='') as f:
                f.write('\n'.join(t_))
        with open(os.path.join(GY, NAPLO), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(uj_naplo))
        j2 = j[:-1] + jelolt + [''] if j[-1] == '' else j + jelolt
        with open(os.path.join(GY, JELOLT), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(j2))
        V.tsv_ir('nyitott_cserek.tsv', 'A szerkesztő 2026-12-23-i döntése szerint nyers alakra állított, nyitott BDB-'
                 'cserék (F241-KI23.9). scope=naplo.tsv | forras=archivum/bdb_egyreteg/dontes_vegrehajt.py | '
                 'ts=2026-12-23', ['nyelv', 'strong', 'szakasz', 'mai_alak', 'elvetett_alak', 'osztaly', 'ok',
                                    'naplo_azon'], nyitott)
        print('írva')


def atemelt_osztaly(r, egyezes):
    o = osztalyok(r)
    if 'res_dalet' in o or R.dalet_res(r['regi'], r['uj']):
        return 'res_dalet'
    if 'B78' in o:
        return 'b78'
    if any(x in ('hivatkozas', 'hivatkozas_kezi') for x in o):
        return 'hivatkozas' if r['regi'].count(POT) != r['uj'].count(POT) else 'igehely'
    for nev, jel in (('igehely', ('igehely',)), ('pe_mem', ('pe_mem',)), ('atiras', ('atiras',))):
        if any(x in jel for x in o):
            return nev
    if egyezes == 'mássalhangzós':
        return 'massalhangzos'
    if any(x == 'maqqef' or x.startswith('sef_') or x.endswith('_szokoz') for x in o) or r['ok'].endswith('maqqef'):
        return 'kotojel'
    if 'heber_sorrend' in o or r['ok'].endswith('szorend'):
        return 'szorend'
    return 'egyeb'


def lezar(ir):
    nsor, ix = naplo_olvas_nyers()
    with open(os.path.join(GY, MAPPA, 'kategoriak.tsv'), encoding='utf-8') as f:
        kat = {x.split('\t')[0]: x.split('\t') for x in f.read().split('\n')[2:] if x}
    sorok = [dict(zip(ix, s.split('\t'))) for s in nsor[2:] if len(s.split('\t')) == len(ix)]
    cserek = [s for s in sorok if s['fajta'] == 'csere']
    stat = collections.Counter()
    for r in cserek:
        tanuk = [x for x in r['tanuk'].split(' ;; ') if x and not x.startswith('ATEMELT::')]
        osz = atemelt_osztaly(r, kat[r['azon']][6])
        ny = 'angol' if r['tabla'] == EN else 'magyar'
        ket = any(x.startswith('TAHOT::') for x in tanuk) and any(x.startswith('SEFARIA_BDB::') for x in tanuk)
        stat[('marad', osz, ny)] += 1
        r['indok'] = r['indok'].split(' | döntés: ')[0]
        if not ket:
            tanuk.append('ATEMELT::' + osz)
            r['indok'] += ' | döntés: ' + DONTES
            stat['ATEMELT'] += 1
        else:
            stat['két tanú'] += 1
        r['tanuk'] = ' ;; '.join(tanuk)

    alap_sha = subprocess.run(['git', '-C', GY, 'rev-parse', ALAP], capture_output=True, check=True,
                              text=True).stdout.strip()
    allapot = B.Allapot(B.Tablak(GY, B.git_olvaso(GY, alap_sha)))
    ma = B.Tablak(GY)
    ki, k, utolso = [], max(int(r['azon'].rsplit('-', 1)[1]) for r in cserek), {}
    for r in cserek:
        ki.append(r)
        ck = allapot.cellakulcs(r)
        utolso[ck] = r['azon']
        for d in allapot.lep(r):
            k += 1
            ki.append(B._szarmaztatott_sor(B.azonosito('bdb_pr', k), 'bdb_pr', d))
            stat['származtatott forras_hash (motor)'] += 1
    for tab, mezok, kulcsok in ((HU, ('forras_hash', 'megjegyzes'),
                                 ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo')),
                                (EN, ('belso_fejek',), ('strong', 'sorszam'))):
        a, m = allapot.tablak.tabla(tab), ma.tabla(tab)
        for i0, i in zip(a.adat_sorok(), m.adat_sorok()):
            for mezo in mezok:
                x, y = a.cella(i0, mezo), m.cella(i, mezo)
                if x == y:
                    continue
                k += 1
                kulcs = '|'.join('%s=%s' % (o, m.cella(i, o)) for o in kulcsok)
                szoveg_mezo = 'forditas_hu' if tab == HU else 'szoveg'
                ki.append({'azon': B.azonosito('bdb_pr', k), 'lanc': 'bdb_pr', 'fajta': 'szarmaztatott',
                           'tabla': tab, 'kulcs': kulcs, 'mezo': mezo, 'pozicio': '0', 'regi': x, 'uj': y,
                           'ok': 'szarmaztatott', 'tanuk': '',
                           'indok': 'a beolvasztás kísérő mezője (%s); döntés: %s' % (mezo, DONTES),
                           'proveniencia': 'scope=%s | forras=archivum/bdb_egyreteg/dontes_vegrehajt.py | '
                           'ts=2026-12-23' % m.cella(i, 'strong'),
                           'vonatkozik': utolso.get((tab, i, szoveg_mezo), '')})
                a.ir(i0, mezo, y)
                stat['származtatott %s (kiegészítő)' % mezo] += 1
    # bájtazonos újraépítés: az alap + a napló minden érintett mezője a mai
    for tab, mezok in ((EN, ('jel', 'szoveg', 'belso_fejek')), (HU, ('forditas_hu', 'forras_hash', 'megjegyzes'))):
        a, m = allapot.tablak.tabla(tab), ma.tabla(tab)
        for mezo in mezok:
            elter = sum(a.cella(i0, mezo) != m.cella(i, mezo) for i0, i in zip(a.adat_sorok(), m.adat_sorok()))
            if elter:
                raise SystemExit('HIBA: %s.%s: %d cella nem épül újra' % (tab, mezo, elter))
    for x, y in sorted(stat.items(), key=str):
        print(x, y)
    if ir:
        adat = nsor[:2] + ['\t'.join(' '.join(s[o].split('\t')) for o in B.NAPLO_OSZLOPOK) for s in ki]
        with open(os.path.join(GY, NAPLO), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(adat) + '\n')
        maradt = {r['azon'] for r in cserek}
        ut = os.path.join(GY, MAPPA, 'gazdatlan.tsv')
        with open(ut, encoding='utf-8') as f:
            g = f.read().split('\n')
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(g[:2] + [x for x in g[2:] if x.split('\t')[0] in maradt]) + '\n')
        osszegzo_tabla(stat)
        print('írva', os.path.getsize(os.path.join(GY, NAPLO)))


def osszegzo_tabla(stat):
    with open(os.path.join(GY, NYITOTT), encoding='utf-8') as f:
        ny = [x.split('\t') for x in f.read().split('\n')[2:] if x]
    vissza, reszl, fordit = collections.Counter(), collections.Counter(), collections.Counter()
    for x in ny:
        r = {'ok': x[5], 'regi': x[3], 'uj': x[4]}
        if x[3] != x[4] and x[6].startswith(('a:', 'b:', 'c:', 'd:', 'kapcsolt')):
            o = atemelt_osztaly(r, '')
            for jel in dict.fromkeys(y.strip().split(':')[0] for y in x[6].split(';')
                                     if y.strip().startswith(('a:', 'b:', 'c:', 'd:', 'kapcsolt'))):
                reszl[(o, x[0], jel)] += 1
            vissza[(o, x[0])] += 1
            fordit[x[0]] += 'fordítási' in x[6]
    osz = sorted({k[1] for k in stat if isinstance(k, tuple) and k[0] == 'marad'} | {k[0] for k in vissza})
    md = ['## A szerkesztő döntése utáni állapot (2026-12-23)', '',
          'scope=naplo.tsv és nyitott_cserek.tsv | forras=archivum/bdb_egyreteg/dontes_vegrehajt.py | ts=2026-12-23',
          '', 'Okok: a = sem a Sefaria az adott helyen, sem a vers; b = „[…]” idegen írás nélkül; c = ellentmondó, a '
          'vers nem az újat igazolja; d = a vak mintában rontott. Egy cserének több oka lehet. A magyar „fordítási, '
          'tanúval nem mérhető” B78-sor: %d.' % fordit['magyar'], '',
          'Az `igehely` osztály a `hivatkozas` címkéjű, „[…]”-számot nem változtató cserék: könyv- és versszám-csere, '
          'valamint a kiesett idegen írású szó beírása. A részlegesen visszaállított csere mindkét oszlopban számít. A '
          'B78-nál a visszaállítottak többsége írásjel-javítás egy kiesett (főleg szír) szó helyén: nincs horgony, amihez '
          'a tanú köthető volna.', '',
          '| osztály | nyelv | megmaradt | visszaállított | a | b | c | d | kapcsolt |', '|---|---|---|---|---|---|---|---|---|']
    ossz = collections.Counter()
    for o in osz:
        for n in ('angol', 'magyar'):
            v = [stat[('marad', o, n)], vissza[(o, n)]] + [reszl[(o, n, j)] for j in ('a', 'b', 'c', 'd', 'kapcsolt')]
            if not any(v):
                continue
            md.append('| %s | %s | %s |' % (o, n, ' | '.join(map(str, v))))
            for i, x in enumerate(v):
                ossz[(n, i)] += x
    for n in ('angol', 'magyar'):
        md.append('| **összes** | %s | %s |' % (n, ' | '.join('**%d**' % ossz[(n, i)] for i in range(7))))
    md += ['', 'Az alábbi szakaszok a korábbi mérések; a tanús tábla a megmaradt cserékre szól.', '']
    ut = os.path.join(GY, MAPPA, 'naplo_osszegzes.md')
    with open(ut, encoding='utf-8') as f:
        s = f.read()
    cim, _, tobbi = s.partition('\n')
    tobbi = tobbi[tobbi.index('\n## Sefaria BDB mint második tanú'):] if '## Sefaria BDB mint második tanú' in tobbi else ''
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(cim + '\n\n' + '\n'.join(md) + tobbi)


if __name__ == '__main__':
    {'visszaallit': visszaallit, 'lezar': lezar}[sys.argv[1]]('--ir' in sys.argv)
