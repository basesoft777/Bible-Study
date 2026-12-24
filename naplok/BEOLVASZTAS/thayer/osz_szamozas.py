#!/usr/bin/env python
"""A Thayer ószövetségi idézeteinek versszámozása (F241 KI23.4 előkészítés; CSAK MÉRÉS, adatot nem ír).

Alaphalmaz: `adat/thayer_vers_jelentes.tsv` ószövetségi sorai. A négy rend versenként: Károli és KJV/MT a
`Karoli_versmegfeleltetes.tsv`-ből (üres `igehely_mt`: a Károli-szám, ha a `versszam/ures_igazolt.tsv` igazolja),
LXX a `konkordancia/LXX_OS/` elsődleges kiadásaiból. A rendet a szócikk görög szava (Strong vagy szótő) az
LXX-versben, és a szöveg zárójeles második száma dönti el. Az olvasó viselkedését a valódi `blokkok._ThayerJelolo`
méri; a cikkét a `lexikon_general.karoli_szamozas` (üres térképpel: görög Strongnak nincs BDB-sora).

Módok: (alap) írás · --ellenoriz (nem ír, bájtra összevet; eltérés: 1) · --minta (30 vitás hely a kézi olvasáshoz).
"""
import argparse
import collections
import os
import random
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
sys.path.insert(0, os.path.join(GY, 'eszkozok', 'olvaso_szerver'))

KI = os.path.join(ITT, 'osz_szamozas.tsv')
KI_O = os.path.join(ITT, 'osz_szamozas_osszesito.tsv')
KI_K = os.path.join(ITT, 'osz_szamozas_kezi30.tsv')
MAG = 20261223
REND = ('heber', 'lxx', 'angol', 'karoli')

# Kézi olvasás (30 véletlen vitás hely, mag 20261223): {(strong, sorszam): (egyezik|hibas|nem_eldontheto, megjegyzés)}
EXTRA = {}          # (strong, sorszam) -> a sor belső adatai a kiegészítő mérésekhez (B2)
MODELL = [None]
KEZI = {
    ('G4050', '6'): ('egyezik', 'a Károli Préd 10:7 szövege a περισσεία-hely (eltér minden más rendtől)'),
    ('G3431', '10'): ('egyezik', '5Móz 5:18 házasságtörés-tilalom'),
    ('G3051', '5'): ('egyezik', '„szájam mondásai”: Károli Zsolt 19:15'),
    ('G4036', '9'): ('egyezik', 'a második (héber) szám sora; „miért csüggedsz el”'),
    ('G3498', '17'): ('egyezik', 'Jer 9:22 holttest'),
    ('G4433', '5'): ('egyezik', 'oroszlánok szűkölködnek: Zsolt 34:11'),
    ('G4750', '40'): ('egyezik', 'szájának lehelete: Zsolt 33:6'),
    ('G0932', '132'): ('egyezik', 'Dán 6:26 birodalom'),
    ('G1031', '4'): ('egyezik', 'fogát csikorgatja: Zsolt 37:12'),
    ('G1344', '1'): ('egyezik', 'tisztán szívemet: Zsolt 73:13'),
    ('G3466', '32'): ('egyezik', 'titok: Dán 4:6'),
    ('G1906', '1'): ('egyezik', 'szentek parancsolata: Dán 4:14'),
    ('G3086', '4'): ('egyezik', 'megváltóm: Zsolt 19:15'),
    ('G4317', '8'): ('egyezik', 'Jer 26 (LXX) = Jer 46'),
    ('G2250', '179'): ('egyezik', 'Jóel 2:31 az Úr napja'),
    ('G2016', '2'): ('egyezik', 'Jóel 2:31'),
    ('G3053', '5'): ('egyezik', 'népek gondolatai: Zsolt 33:10'),
    ('G0332', '4'): ('egyezik', '5Móz 13:15'),
    ('G5297', '5'): ('egyezik', 'gyalázatot viselek: Zsolt 69:8'),
    ('G5613', '368'): ('egyezik', 'nem mennek be nyugalmamba: Zsolt 95:11'),
    ('G3168', '1'): ('egyezik', 'Jer 40:9 (LXX) = Jer 33:9'),
    ('G5394', '2'): ('egyezik', 'tűz jár előtte: Zsolt 97:3'),
    ('G0603', '1'): ('nyitott_helyes', 'a görög szó Aquila fordításában áll; kézzel: LXX-szám (Zsolt 37:7)'),
    ('G0932', '130'): ('nyitott_helyes', 'a „Psa 104:11-13” a Thayerben tartalmilag bizonytalan (valószínűleg LXX 144:11–13 hibás alakja)'),
    ('G3961', '8'): ('nyitott_helyes', 'az LXX-ben összetett ige áll; kézzel: LXX-szám (Zsolt 91:13)'),
    ('G0214', '5'): ('nyitott_helyes', 'kézzel: LXX-szám (Jer 25:34), a szó egyeztetése nem talál'),
    ('G0387', '2'): ('nyitott_helyes', 'Graecus Venetus, nem LXX'),
    ('G3942', '2'): ('nyitott_helyes', 'alexandriai kézirat, nem a mért LXX-szöveg'),
    ('G0646', '7'): ('nyitott_helyes', 'Complutensis-olvasat; kézzel: LXX-szám'),
    ('G2982', '3'): ('nyitott_helyes', 'héber szó átírása, az LXX-ben nincs; kézzel: MT 22:2 / LXX 21:2'),
}


def rows(p):
    with open(os.path.join(GY, p), encoding='utf-8', newline='') as f:
        for s in f.read().split('\n'):
            s = s.rstrip('\r')
            if s and not s.startswith('#'):
                yield s.split('\t')


def tabla(p):
    it = rows(p)
    h = next(it)
    return [dict(zip(h, r + [''] * (len(h) - len(r)))) for r in it]


def norm(s):
    t = unicodedata.normalize('NFD', s or '')
    return ''.join(c for c in t if not unicodedata.combining(c)).lower().replace('ς', 'σ')


def cv(s):
    m = re.match(r'^(\d+):(\d+)', s or '')
    return (int(m.group(1)), int(m.group(2))) if m else None


def szam(x):
    return '%d:%d' % x if x else ''


# ---------------------------------------------------------------- versmodell
KONYVEK = None
OSZ = None


def konyvek_be():
    global KONYVEK, OSZ
    t = tabla('konkordancia/Konyv_normalizalo_tabla.tsv')
    KONYVEK = [r['Magyar rövidítés'] for r in t]
    OSZ = set(KONYVEK[:39])


def kk(konyv):
    return 'Sir' if konyv == 'JSir' else konyv      # a Károli-szöveg kulcsa


class Modell:
    def __init__(self):
        igazolt = {r[0] for r in list(rows('naplok/BEOLVASZTAS/versszam/ures_igazolt.tsv'))[1:]}
        self.K = {}                                  # (könyv, f, v) Károli -> {'angol', 'heber', 'heber_biztos'}
        for r in tabla('konkordancia/Karoli_versmegfeleltetes.tsv'):
            m = re.match(r'^(.+?) (\d+):(\d+)$', r['igehely_karoli'])
            if not m:
                continue
            k = (m.group(1), int(m.group(2)), int(m.group(3)))
            mt = cv(r['igehely_mt'])
            self.K[k] = {'angol': cv(r['igehely_kjv']), 'heber': mt or k[1:],
                         'biztos': bool(mt) or r['igehely_karoli'] in igazolt}
        self.szavak = collections.defaultdict(set)   # (könyv, f, v) LXX -> {G-szám, L:szótő}
        self.lxx_of = collections.defaultdict(set)   # Károli-kulcs -> {(könyv, f, v) LXX}
        self.kar_of = collections.defaultdict(set)   # (könyv, f, v) LXX -> {Károli-kulcs}
        self._lxx()
        self.index = {s: collections.defaultdict(set) for s in ('heber', 'angol')}
        for k, d in self.K.items():
            for s in ('heber', 'angol'):
                if d[s]:
                    self.index[s][(k[0],) + d[s]].add(k)

    def _lxx(self):
        from lxx_os_import import ELSODLEGES_SLUG  # noqa
        mappa = os.path.join(GY, 'konkordancia', 'LXX_OS')
        elsodleges = set(ELSODLEGES_SLUG.values()) if isinstance(ELSODLEGES_SLUG, dict) else set()
        kizart = {'joshua', 'judges-vaticanus-b', 'daniel', 'tobit', 'susanna', 'susanna-theodotion',
                  'bel-and-the-dragon', 'bel-and-the-dragon-theodotion'} - elsodleges
        cimek = {}
        nyers = []
        for fn in sorted(os.listdir(mappa)):
            slug = fn[:-4]
            if not fn.endswith('.tsv') or fn.startswith('karoli_') or slug in kizart:
                continue
            sorok = tabla('konkordancia/LXX_OS/' + fn)
            db = collections.Counter(r['igehely_karoli'].rsplit(' ', 1)[0] for r in sorok if r['igehely_karoli'])
            if not db:
                continue
            fo = db.most_common(1)[0][0]
            nyers.append((slug, fo, sorok))
        for slug, fo, sorok in nyers:
            for r in sorok:
                m = re.search(r'(\d+):(\d+)', r['igehely_lxx'])
                if not m:
                    continue
                f, v = int(m.group(1)), int(m.group(2))
                konyv = fo
                if slug == '2-esdras':
                    konyv, f = ('Ezsd', f) if f <= 10 else ('Neh', f - 10)
                if konyv not in OSZ and konyv != 'Sir':
                    continue
                lk = (konyv, f, v)
                sz = self.szavak[lk]
                if r['strong']:
                    sz.add('G%d' % int(re.match(r'\d+', r['strong']).group(0)))
                sz.add('L:' + norm(r['lemma']))
                kv = re.match(r'^(.+?) (\d+):(\d+)$', r['igehely_karoli'])
                if kv:
                    k = (kv.group(1), int(kv.group(2)), int(kv.group(3)))
                    self.lxx_of[k].add(lk)
                    self.kar_of[lk].add(k)
                else:
                    cimek[lk] = (konyv, r['igehely_kjv'])
        # tartalék: Károli-kulcs nélküli LXX-vers a KJV-száma szerint
        kjv = collections.defaultdict(set)
        for k, d in self.K.items():
            if d['angol']:
                kjv[(k[0],) + d['angol']].add(k)
        for lk, (konyv, s) in cimek.items():
            c = cv(s)
            if c and lk not in self.kar_of:
                for k in kjv.get((konyv,) + c, ()):
                    if not self.lxx_of.get(k):
                        self.lxx_of[k].add(lk)
                        self.kar_of[lk].add(k)

    def szamok(self, k):
        """A Károli-vers négy száma: {rend: halmaz} (üres halmaz: ismeretlen; None: a rendben nincs száma)."""
        d = self.K[k]
        return {'karoli': {k[1:]}, 'heber': {d['heber']}, 'angol': {d['angol']} if d['angol'] else None,
                'lxx': {x[1:] for x in self.lxx_of.get(k, ())}}

    def elter(self, k):
        s = self.szamok(k)
        return (s['angol'] is None or s['angol'] != s['karoli'] or s['heber'] != s['karoli']
                or bool(s['lxx']) and k[1:] not in s['lxx'])

    def jeloltek(self, konyv, n):
        """{rend: (Károli-versek, LXX-egység)} azokra a rendekre, amelyekben van n számú vers."""
        ki = {}
        kulcs = (konyv,) + n
        for s in REND:
            if s == 'lxx':
                egys = {kulcs} if kulcs in self.szavak else set()
                versek = set(self.kar_of.get(kulcs, ()))
            else:
                if s == 'karoli':
                    versek = {kulcs} if kulcs in self.K else set()
                else:
                    versek = set(self.index[s].get(kulcs, ()))
                egys = set().union(*[self.lxx_of.get(k, set()) for k in versek]) if versek else set()
            if egys or versek:
                ki[s] = (versek, egys)
        return ki

    def vitas(self, konyv, n, J):
        if not J:
            return None
        versek = set().union(*[v for v, _ in J.values()])
        if any(self.elter(k) for k in versek):
            return True
        return len(versek) > 1


# ---------------------------------------------------------------- szöveg-hivatkozások
TH_REF = None
TH_FOLYT = None


KONYVSORSZAM = re.compile(r'\s?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]')


def tokenek(s, olvaso=False):
    """[(f, v, kezd, veg)] a szöveg hivatkozásai az olvasó mintái szerint. `olvaso=True`: bitre az olvasó bejárása; különben a
    könyvsorszám („, 3Móz”) nem folytatás (az olvasó ezt folytatásnak veszi, és a következő hivatkozást elnyeli)."""
    ki, poz = [], 0
    for m in TH_REF.finditer(s or ''):
        if m.start() < poz:
            continue
        ki.append((int(m.group(1)), int(m.group(2)), m.start(), m.end()))
        poz = m.end()
        while True:
            f = TH_FOLYT.match(s, poz)
            if not f or (not olvaso and int(f.group(1)) <= 5 and KONYVSORSZAM.match(s, f.end(1))):
                break
            ki.append((int(m.group(1)), int(f.group(1)), f.start(1), f.end(1)))
            poz = f.end()
    return ki


PAR_TELJES = re.compile(r'\s*\(\s*(?:from\s+|a\s+)?(?:Ps(?:a|alm|alms)?\.?|Zsolt\.?)\s*(\d+):\s*(\d+)')
PAR_FEJ = re.compile(r'\s*\(\s*(?:Ps(?:a|alm)?\.?|Zsolt\.?)\s*(\d+)\s*>?\s*\)')
PAR_KONYV = re.compile(r'\s*\(\s*(?:[1-5]\s?)?[A-ZÁÉ][a-záéíóöőúüű]{1,6}\.?\s+(\d+):\s*(\d+)\s*>?\s*\)')
PAR_VERS = re.compile(r'\s*\(\s*(\d+)\s*>?\s*\)')
PAR_FEJEZET_ELOL = re.compile(r'(\d+)\s*\((\d+)\)\s*:\s*$')


def masodik(s, f, v, veg):
    """A szövegbeli második szám: (f, v) a hivatkozás mögött álló zárójelből; None."""
    for rx in (PAR_TELJES, PAR_KONYV):
        m = rx.match(s, veg)
        if m:
            return (int(m.group(1)), int(m.group(2)))
    m = PAR_FEJ.match(s, veg)
    if m:
        return (int(m.group(1)), v)
    m = PAR_VERS.match(s, veg)
    if m:
        return (f, int(m.group(1)))
    return None


def fejezet_elol(s, kezd, f, v):
    """„Ps. 108 (109):8” alak: a hivatkozás tokenje (108/109) hiányos, a zárójeles fejezet a második szám."""
    m = re.search(r'(\d+)\s*\((\d+)\)\s*:\s*%d\b' % v, s)
    if m and int(m.group(1)) == f:
        return (int(m.group(2)), v)
    return None


# ---------------------------------------------------------------- mérés
def szotok():
    ki = {}
    for r in tabla('adat/thayer_szakaszok.tsv'):
        if r['utvonal'] == 'cim':
            t = r['szoveg'].split('—', 1)[-1].split(',')[0].strip()
            ki[r['strong']] = 'L:' + norm(t)
    return ki


def meres():
    global TH_REF, TH_FOLYT
    konyvek_be()
    import blokkok
    import lexikon_general as LG
    TH_REF, TH_FOLYT = blokkok._TH_REF, blokkok._TH_FOLYT
    M = Modell()
    MODELL[0] = M
    EXTRA.clear()
    szoto = szotok()
    en = {(r['strong'], r['sorszam']): r['szoveg'] for r in tabla('adat/thayer_szakaszok.tsv')}
    hu = {}
    for r in tabla('adat/forditasok.tsv'):
        if (r['szotar'] == 'Thayer' and r['forditas_hu'] and r.get('allapot') != 'elavult'
                and re.match(r'^sz\d+$', r['jelentes_szam'])):
            hu[(r['strong'], r['jelentes_szam'][2:])] = r['forditas_hu']
    V = tabla('adat/thayer_vers_jelentes.tsv')
    szocikk = collections.defaultdict(list)
    for r in V:
        szocikk[r['strong']].append(r)
    karoli_v = LG.karoli_versek()
    slug = {b: b for b in karoli_v['konyvek']}

    class Figyelo(blokkok._ThayerJelolo):
        naplo = None

        def _link(self, szakasz, fej, vers, szoveg):
            out = super()._link(szakasz, fej, vers, szoveg)
            m = re.search(r'href="/([^/]+)/(\d+)/(\d+)"', str(out))
            self.naplo.append((szakasz, int(fej), int(vers), '%s %s:%s' % m.groups() if m else ''))
            return out

    # az olvasó valódi linkelése szócikkenként (az olvasó szövege: magyar, ha van, különben angol), szövegbeli pozíció szerint
    olvaso, hamis = {}, collections.Counter()
    for strong, sorok in szocikk.items():
        if not any(r['konyv'] in OSZ for r in sorok):
            continue
        tj = Figyelo([(r['szakasz'], r['fejezet'], r['vers'], r['karoli_vers']) for r in sorok], None, slug)
        tj.naplo = []
        for sz in sorted({r['szakasz'] for r in sorok}, key=int):
            s = hu.get((strong, sz)) or en.get((strong, sz), '')
            eleje = len(tj.naplo)
            tj.szoveg(s, sz)
            hivas = tj.naplo[eleje:]
            otk = tokenek(s, olvaso=True)
            assert len(otk) == len(hivas) and all(t[:2] == h[1:3] for t, h in zip(otk, hivas)), (strong, sz)
            jo_veg = {t[3] for t in tokenek(s)}
            for t, h in zip(otk, hivas):
                olvaso[(strong, sz, t[3])] = h[3]
                if t[3] not in jo_veg and h[3]:
                    hamis[strong] += 1

    # hivatkozás -> szövegbeli hely (angol és magyar), sorrendben
    hely = {}
    for nyelv, forr in (('en', en), ('hu', hu)):
        csop = collections.defaultdict(list)
        for r in V:                                # ÚSZ-sorok is: a sorrend-számláló az olvasó sorfogyasztását követi
            csop[(r['strong'], r['szakasz'])].append(r)
        for (strong, sz), sorok in csop.items():
            s = forr.get((strong, sz))
            if s is None:
                continue
            tk = tokenek(s)
            haszn = set()
            for r in sorok:
                f, v = int(r['fejezet']), int(r['vers'])
                i = next((i for i, t in enumerate(tk) if i not in haszn and t[:2] == (f, v)), None)
                k = (strong, r['sorszam'])
                if i is None:
                    alt = fejezet_elol(s, 0, f, v)
                    hely[(nyelv,) + k] = (None, alt, None)
                else:
                    haszn.add(i)
                    t = tk[i]
                    m2 = masodik(s, f, v, t[3]) or fejezet_elol(s, t[2], f, v)
                    hely[(nyelv,) + k] = (i, m2, t[3])

    ki, stat = [], collections.Counter()
    konyv_stat = collections.defaultdict(collections.Counter)
    for r in V:
        konyv = r['konyv']
        if konyv not in OSZ:
            stat['usz_sor'] += 1
            continue
        strong, sz = r['strong'], r['szakasz']
        n = (int(r['fejezet']), int(r['vers']))
        kb = kk(konyv)
        ks = konyv_stat[konyv]
        ks['osz'] += 1
        stat['osz'] += 1
        if 'nem_bibliai' in r['proveniencia']:
            stat['nem_bibliai'] += 1
            ks['nem_bibliai'] += 1
            continue
        J = M.jeloltek(kb, n)
        v_ = M.vitas(kb, n, J)
        hu_h = hely.get(('hu', strong, r['sorszam']), (None, None, 0))
        en_h = hely.get(('en', strong, r['sorszam']), (None, None, 0))
        m2 = en_h[1] or hu_h[1]
        kulcs = {strong[0] + str(int(strong[1:])), szoto.get(strong, '-')}

        def van(egys):
            return {x for x in egys if M.szavak.get(x, set()) & kulcs}

        if v_ is None:
            vit = 'nincs_vers'
        elif v_:
            vit = 'vitas'
        else:
            vit = 'egyforma'
        stat['szam_' + vit] += 1
        ks[vit] += 1
        if vit == 'egyforma':
            egys = J.get('lxx', (set(), set()))[1] or J.get('karoli', (set(), set()))[1]
            if egys:
                stat['alap_merheto'] += 1
                stat['alap_talalt'] += bool(van(egys))
            else:
                stat['alap_nincs_lxx'] += 1
            if any(len(v) == 1 and not M.K[next(iter(v))]['biztos'] for v, _ in [J.get('karoli', (set(), set()))]):
                stat['egyforma_mt_igazolatlan'] += 1

        # --- eltolás-jelzők
        jel_elt = []
        osszes = set().union(*[v for v, _ in J.values()]) if J else set()
        if konyv == 'Zsolt' and any(x[1] != k[1] for k in osszes for x in M.lxx_of.get(k, ())):
            jel_elt.append('zsoltar_lxx_fejezet')
        if any(M.K[k]['angol'] and M.K[k]['heber'][0] == M.K[k]['angol'][0]
               and M.K[k]['heber'][1] - M.K[k]['angol'][1] in (1, 2) and konyv == 'Zsolt' for k in osszes):
            jel_elt.append('felirat_vers')

        # --- melyik rend
        rend, biz, bizt, cel = '', '', 'ketes', set()
        if J:
            talal = {s: van(e) for s, (vv, e) in J.items()}
            nyertes = [s for s in REND if talal.get(s)]
            csop = []
            for s in nyertes:
                c = next((c for c in csop if c[1] & talal[s]), None)
                if c:
                    c[0].append(s)
                    c[1] |= talal[s]
                else:
                    csop.append([[s], set(talal[s])])
            szo_rend = '=' .join(csop[0][0]) if len(csop) == 1 else ''
            # szövegpár: melyik rend szerint az első, melyik szerint a második
            par = set()
            if m2 and m2 != n:
                J2 = M.jeloltek(kb, m2)
                for s, (vv, e) in J.items():
                    for s2, (vv2, e2) in J2.items():
                        if s != s2 and ((vv & vv2) or (e & e2)) and ('lxx' in (s, s2)):
                            par.add((s, s2))
            par_elso = [s for s in REND if any(p[0] == s for p in par)]
            if par:
                stat['zarojeles_par'] += 1
                lxx_elso = any(p[0] == 'lxx' for p in par)
                masik_lxx = any(p[1] == 'lxx' for p in par)
                if lxx_elso and not masik_lxx:
                    stat['par_lxx_elso'] += 1
                elif masik_lxx and not lxx_elso:
                    stat['par_lxx_masodik'] += 1
                else:
                    stat['par_ketiranyu'] += 1
                if szo_rend:
                    stat['par_es_szo'] += 1
                    stat['par_es_szo_egyezik'] += bool(set(szo_rend.split('=')) & set(par_elso))
            if szo_rend:
                rend = szo_rend
                cel_s = szo_rend.split('=')
                biz = 'szo_az_lxx_versben:' + ';'.join(sorted('%s %d:%d' % x for x in csop[0][1]))
                bizt = 'biztos'
                if par and not set(cel_s) & set(par_elso):
                    bizt = 'ketes'
                    biz += ' | a zárójeles pár ellentmond (%s)' % '='.join(par_elso)
                cel = set().union(*[J[s][0] for s in cel_s])
            elif par and (len(par_elso) == 1 or all(J[s][0] == J[par_elso[0]][0] for s in par_elso)):
                rend = '='.join(par_elso)
                biz = 'zarojeles_par:%s' % szam(m2)
                bizt = 'biztos'
                cel = set().union(*[J[s][0] for s in par_elso])
            else:
                rend = 'nem_eldontheto'
                biz = ('a szó több eltérő versben is áll' if len(csop) > 1 else 'a szó egyik jelölt LXX-versben sem áll')
        else:
            rend, biz = 'nem_eldontheto', 'egyik rendben sincs ilyen számú vers'
        # egyforma helyen a rend nem kérdés
        if vit == 'egyforma':
            rend, bizt, cel = 'mind_egyforma', 'biztos', set().union(*[v for v, _ in J.values()])

        # --- Károli-helyes
        if len(cel) == 1:
            kh = next(iter(cel))
        elif cel and (kb,) + n in cel:
            kh = (kb,) + n
        else:
            kh = None
        if cel and not kh:
            biz += ' | több Károli-vers: ' + ';'.join(sorted('%s %d:%d' % x for x in cel))
        if not cel and bizt == 'biztos':
            bizt = 'ketes'
            biz += ' | a meghatározott rendhez nincs Károli-vers'
        if kh:
            elteres = kh[1:] != n
        else:
            jk = set().union(*[v for v, _ in J.values()]) if J else set()
            jk = cel or jk
            elteres = None if not jk else any(k[1:] != n for k in jk)
        if elteres:
            oszt = 'biztos' if kh and bizt == 'biztos' else 'ketes'
            stat['elter_' + oszt] += 1
            ks['elter_' + oszt] += 1
        jelolt = {}
        for ny, h in (('hu', hu_h), ('en', en_h)):
            if (ny, strong, r['sorszam']) not in hely:
                jelolt[ny] = '-'
                continue
            celk = [kh[1:]] if kh else []
            jelolt[ny] = 'igen' if h[1] and h[1] in celk else 'nem'
        if elteres:
            for ny in ('hu', 'en'):
                if jelolt[ny] == 'nem':
                    stat['jeloletlen_%s_%s' % (ny, oszt)] += 1
                    ks['jeloletlen_%s' % ny] += 1
                elif jelolt[ny] == '-':
                    stat['jeloletlen_nincs_szoveg_%s' % ny] += 1

        # --- olvasó
        h = hu_h if (strong, sz) in hu else en_h
        link = olvaso.get((strong, sz, h[2])) if h[2] is not None else None
        if h[2] is None:
            stat['olvaso_nincs_a_szovegben'] += 1
        elif not link and r['karoli_vers']:
            stat['olvaso_elnyelt_hivatkozas'] += 1
        cel_link = None
        if link:
            m = re.match(r'^(.+?) (\d+):(\d+)$', link)
            cel_link = (m.group(1), int(m.group(2)), int(m.group(3)))
        if not cel_link:
            ol = 'nincs_link'
        elif kh:
            ol = 'jo' if cel_link == kh else 'teves_cel'
        elif cel:
            ol = 'jo' if cel_link in cel else 'teves_cel'
        else:
            ol = 'nyitott'
        if cel_link and cel_link[0] != kb:
            stat['olvaso_mas_konyv'] += 1
        ob = ol if ol != 'jo' and ol != 'teves_cel' else '%s_%s' % (ol, bizt)
        stat['olvaso_' + ob] += 1
        stat['olvaso_' + vit + '_' + ol] += 1
        ks['olvaso_' + ol] += 1

        # --- cikk (lapgen): üres térkép, csak a „nincs ilyen Károli-vers” jel
        if (strong, sz) in hu:
            kesz = '%s %d:%d' % (kb, n[0], n[1])
            if kesz not in karoli_v['versek']:
                stat['cikk_nincs_karoli_jel'] += 1
            elif elteres:
                stat['cikk_szam_valtozatlan_de_elter'] += 1
            else:
                stat['cikk_szam_valtozatlan_jo'] += 1
        else:
            stat['cikk_nincs_magyar_szoveg'] += 1
        # példahely-válogatás a lapon: a karoli_vers alapján (thayer_vers_sorok)
        if r['karoli_vers'] and kh and r['karoli_vers'] != '%s %d:%d' % kh:
            stat['lapgen_peldahely_mas_vers'] += 1

        if vit == 'vitas':
            stat['rend|' + rend] += 1
            ks['rend|' + rend] += 1
            stat['vitas_%s' % bizt] += 1
            for j in jel_elt:
                stat['eltolas|%s|%s' % (j, rend)] += 1
                stat['eltolas|%s|osszes' % j] += 1
        EXTRA[(strong, r['sorszam'])] = {'n': n, 'kb': kb, 'J': J, 'elter': bool(elteres), 'bizt': bizt, 'cel': cel,
                                         'kh': '%s %d:%d' % kh if kh else '', 'mai': r['karoli_vers'], 'vit': vit,
                                         'rend': rend, 'biz': biz, 'm2': m2, 'ol': ol, 'sz': sz,
                                         'konyv': konyv, 'link': cel_link}
        if vit == 'vitas' or elteres:
            sz_ = {s: set() for s in REND}
            jk = cel or (set().union(*[v for v, _ in J.values()]) if J else set())
            for k in jk:
                for s, h in M.szamok(k).items():
                    sz_[s] |= h or set()
            f_ = lambda s: ';'.join(szam(x) for x in sorted(sz_[s]))
            ki.append([strong, sz, r['sorszam'], '%s %d:%d' % ((konyv,) + n), szam(m2), f_('heber'), f_('lxx'), f_('angol'),
                       '%s %d:%d' % kh if kh else '', r['karoli_vers'], rend, biz, jelolt['hu'], jelolt['en'], ol, bizt,
                       ','.join(jel_elt), vit])
    # deuterokanonikus hivatkozások (sima szöveg, a tábla nem hordozza)
    deu = re.compile(r'\b(?:Sir(?:ach)?|Wis(?:d)?|[1-4] Macc|[1-4] Esdr|Tob|Judith|Jdth?|Bar|Sus|Bel)\.?\s+\d+:\d+')
    for r in tabla('adat/thayer_szakaszok.tsv'):
        stat['deuterokanonikus_hivatkozas_en'] += len(deu.findall(r['szoveg']))
    stat['olvaso_hamis_folytatas_link'] = sum(hamis.values())
    return ki, stat, konyv_stat


FEJ = ['strong', 'szakasz', 'sorszam', 'thayer_szam', 'masodik_szam_a_szovegben', 'mt', 'lxx', 'kjv', 'karoli_helyes',
       'mai_karoli_vers', 'rend', 'bizonyitek', 'jelolt_hu', 'jelolt_en', 'olvaso_ma', 'biztos_ketes', 'eltolas', 'vitas']


def szoveg(fej, sorok):
    elo = ['# GENERÁLT: naplok/BEOLVASZTAS/thayer/osz_szamozas.py — kézzel nem szerkesztendő',
           '# scope=adat/thayer_vers_jelentes.tsv ÓSZ-sorai | forras=Karoli_versmegfeleltetes.tsv, ures_igazolt.tsv, '
           'LXX_OS, thayer_szakaszok.tsv, forditasok.tsv | ts=2026-12-23', '\t'.join(fej)]
    return '\n'.join(elo + ['\t'.join(str(x).replace('\t', ' ').replace('\n', ' ') for x in s) for s in sorok]) + '\n'


# ---------------------------------------------------------------- B2: lapok, átváltás-próba, nem-zsoltár minta
KI_L = os.path.join(ITT, 'osz_szamozas_lapok.tsv')
KI_A = os.path.join(ITT, 'osz_szamozas_atvaltas.tsv')
KI_M = os.path.join(ITT, 'osz_szamozas_minta_nemzsolt.tsv')
MAG2 = 20261224
# csak a sorszámos könyvnév („3Móz”, „1Kor”) tiltja a folytatást; a pont nélküli felsorolás („2:13, 15 Judit”) marad
FOLYT_UJ = (r'\s*,\s*(\d{1,3})(?![\d:])(?!\s?(?:Móz|Sám|Kir|Krón|Kor|Thessz?|Tim|Pét|Ján|Makk|Macc|Sa|Ki|Ch|Co|Th|Ti|Pe|Jo)'
            r'(?![a-záéíóöőúüű]))(?:\s*[-–]\s*\d{1,3})?')
# kézi olvasás a nem-zsoltár mintához: {(strong, sorszam): (jo|hibas|nem_eldontheto, indok)}
MINTA = {
    ('G1988', '5'): ('jo', 'felügyelők (LXX Jer 36 = Károli 29)'),
    ('G4471', '2'): ('jo', 'Rámában sírás (Mt 2:18 idézete)'),
    ('G5537', '13'): ('jo', 'az Úr parancsa a prófétának'),
    ('G5578', '15'): ('jo', 'próféták elleni eljárás (26:16)'),
    ('G3722', '4'): ('jo', 'jó reggel küldém'),
    ('G0753', '2'): ('jo', 'ügyes mester a felsoroltak közt'),
    ('G3886', '9'): ('jo', 'kezét adta (Babilon ellen)'),
    ('G3749', '5'): ('jo', 'cserépedény'),
    ('G5537', '14'): ('jo', 'nem parancsoltam nékik (29:23)'),
    ('G2555', '5'): ('jo', 'megszégyenítő asszony'),
    ('G0026', '2'): ('jo', 'szeretet is, gyűlölet is'),
    ('G4750', '58'): ('jo', 'fegyver élére (a görög számozás verse)'),
    ('G1705', '4'): ('jo', 'megelégítem a papok lelkét'),
    ('G1096', '142'): ('jo', 'Isten őrizzen (mé genoito)'),
    ('G4876', '6'): ('jo', 'ugyanazon egy végök'),
    ('G5587', '3'): ('jo', 'kígyó varázslása'),
    ('G4160', '276'): ('jo', 'cselekedjék a törvényt'),
    ('G4087', '5'): ('jo', 'megharaguvának Jeremiásra'),
    ('G2386', '4'): ('jo', 'orvosság'),
    ('G5106', '2'): ('jo', 'mondjátok az igaznak (toinün)'),
    ('G2364', '12'): ('jo', 'Égyiptom leánya'),
    ('G3598', '76'): ('jo', 'az Úrnak útai'),
    ('G4556', '2'): ('jo', 'szárdiusz'),
    ('G5485', '3'): ('jo', 'kedves beszéd'),
    ('G3893', '4'): ('jo', 'felingereljenek'),
    ('G3831', '3'): ('jo', 'ünnep megszüntetése'),
    ('G5578', '14'): ('jo', 'halálra méltó próféta'),
    ('G5421', '3'): ('jo', 'a holtak az árokba'),
    ('G4317', '8'): ('jo', 'harcra induljatok'),
    ('G1510', '484'): ('jo', 'Istene leszek (2Kor 6:18)'),
    ('G2936', '9'): ('jo', 'Teremtődről'),
    ('G2476', '54'): ('jo', 'kifizettem (megmértem) a pénzt'),
    ('G1487', '255'): ('jo', 'eskü-forma a hegyek isteneinél'),
    ('G3961', '5'): ('jo', 'nem sajtolnak (taposás)'),
    ('G4618', '4'): ('jo', 'hízlalt borjúk'),
    ('G3142', '22'): ('jo', 'gyülekezet sátora'),
    ('G3860', '62'): ('jo', 'ne adják a nép kezébe'),
    ('G3608', '5'): ('jo', 'lenemet'),
    ('G3844', '79'): ('jo', 'a háza mellett'),
    ('G0613', '9'): ('jo', 'semmi sincs lehetetlen (elrejtve)'),
}


def kv3(s):
    m = re.match(r'^(.+?) (\d+):(\d+)', s or '')
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else None


def k_szoveg(k):
    return '%s %d:%d' % k


def motivum_versek(idk):
    ki = collections.defaultdict(set)
    for r in tabla('adat/elofordulasok.tsv'):
        if r['id'] not in idk:
            continue
        for m in re.finditer(r'((?:[1-5])?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]+) (\d+):(\d+)(?:\s*[-–]\s*(\d+)(?![\d:]))?', r['igehely']):
            a = int(m.group(3))
            b = int(m.group(4) or a)
            for v in range(a, max(a, b) + 1):
                ki[r['id']].add((m.group(1), int(m.group(2)), v))
    return ki


def lapok(extra, LG):
    idk = [r['id'] for r in tabla('adat/lap_kuszob.tsv') if r['elerte_kuszobot'] == 'igen']
    motiv = motivum_versek(set(idk))
    szamra = collections.defaultdict(list)
    strongra = collections.defaultdict(list)
    for (strong, sorsz), x in extra.items():
        szamra[(strong, x['kb'], x['n'])].append(x)
        strongra[strong].append((sorsz, x))
    ki, stat = [], collections.Counter()
    for lap in idk:
        with open(os.path.join(GY, 'lexikon', lap + '_TUDOMANYOS.md'), encoding='utf-8') as f:
            t = f.read()
        blokkok_ = collections.defaultdict(list)
        for m in re.finditer(r'^#{3,6} (G\d{4})\b[^\n]*Thayer[^\n]*\n', t, re.M):
            veg = re.compile(r'^#{1,6} ', re.M).search(t, m.end())
            blokkok_[m.group(1)].append(t[m.end():veg.start() if veg else len(t)])
        stat[(lap, 'thayer_strong')] = len(blokkok_)
        for strong in sorted(blokkok_):
            # (a) a lapon látszó Thayer-szövegben álló ÓSZ-hivatkozások
            for blokk in blokkok_[strong]:
                for m, konyv, fej, vers in LG.szotari_hivatkozasok(blokk):
                    if konyv not in OSZ and konyv != 'Sir':
                        continue
                    stat[(lap, 'lathato_osz')] += 1
                    xs = szamra.get((strong, kk(konyv), (int(fej), int(vers))), [])
                    x = next((x for x in xs if x['elter']), None)
                    if not x:
                        stat[(lap, 'lathato_nincs_sor' if not xs else 'lathato_nem_elter')] += 1
                        continue
                    oszt = 'biztos' if x['bizt'] == 'biztos' and x['kh'] else 'ketes'
                    mell = masodik(blokk, int(fej), int(vers), m.end())
                    kh = kv3(x['kh'])
                    jel = 'igen' if mell and kh and mell == kh[1:] else 'nem'
                    stat[(lap, 'lathato_elter_' + oszt)] += 1
                    stat[(lap, 'lathato_elter_jeloletlen')] += jel == 'nem'
                    ki.append([lap, strong, 'lathato_szam', '%s %s:%s' % (konyv, fej, vers), x['kh'], x['mai'], oszt, jel,
                               blokk[max(0, m.start() - 60):m.end() + 30].replace('\n', ' ')])
            # (b) példahely / versbesorolás a rossz karoli_vers miatt, és a felső korlát
            mv = motiv.get(lap, set())
            db = collections.Counter()
            for sorsz, x in sorted(strongra.get(strong, []), key=lambda y: int(y[0])):
                mai, kh = kv3(x['mai']), kv3(x['kh'])
                oszt = 'biztos' if x['bizt'] == 'biztos' and x['kh'] else 'ketes'
                if x['elter']:
                    db['elter_' + oszt] += 1
                if kh and x['mai'] != x['kh']:
                    db['karoli_vers_mas'] += 1
                    if mai in mv or kh in mv:
                        fajta = 'peldahely_teves_kotes' if mai in mv else 'peldahely_hianyzo'
                        lat = 'a blokkban kiemelve' if any('**%s**' % x['mai'] in b for b in blokkok_[strong]) else ''
                        stat[(lap, fajta)] += 1
                        ki.append([lap, strong, fajta, k_szoveg((x['kb'],) + x['n']), x['kh'], x['mai'], oszt, '-',
                                   'sorszam=%s %s' % (sorsz, lat)])
                elif not kh and x['vit'] == 'vitas' and mai in mv:
                    stat[(lap, 'peldahely_nyitott_motivumvers')] += 1
                    ki.append([lap, strong, 'peldahely_nyitott', k_szoveg((x['kb'],) + x['n']), '', x['mai'], 'ketes', '-',
                               'sorszam=%s' % sorsz])
            for k_, v_ in db.items():
                stat[(lap, 'korlat_' + k_)] += v_
            ki.append([lap, strong, 'felso_korlat', '', '', '', '', '',
                       'elter_biztos=%d elter_ketes=%d karoli_vers_mas=%d' % (
                           db['elter_biztos'], db['elter_ketes'], db['karoli_vers_mas'])])
    o = [['lap:' + a, b, v] for (a, b), v in sorted(stat.items())]
    return ki, o


def csoportok(x):
    n = x['n'][0]
    ki = [x['kb']]
    if x['kb'] == 'Zsolt' and 10 <= n <= 146:
        ki.append('Zsolt_10-146')
    if x['kb'] == 'Jer' and 25 <= n <= 51:
        ki.append('Jer_25-51')
    return ki


def szabalyok(extra):
    """{csoport: {rend: (egyező, megkülönböztető biztos sor)}} a biztos vitás sorokon."""
    ki = collections.defaultdict(lambda: {s: [0, 0] for s in ('lxx', 'heber', 'angol')})
    for x in extra.values():
        if x['vit'] != 'vitas' or x['bizt'] != 'biztos':
            continue
        nyertes = x['rend'].split('=')
        for s in ('lxx', 'heber', 'angol'):
            J = x['J']
            if s not in J or not any(o != s and (J[o][0] != J[s][0]) for o in J if o != 'karoli'):
                continue                                  # nem megkülönböztető: a többi rend ugyanoda mutat
            for g in csoportok(x):
                ki[g][s][1] += 1
                ki[g][s][0] += s in nyertes
    return ki


PAR = re.compile(r'(?:Psa?(?:lm)?s?\.?|\d:\d+)[\s\d,:]*\(\s*(?:from\s+)?(?:Ps[a-z]*\.?\s*)?(\d[\d:, ;]*(?:Ps[a-z]*\.?\s*\d[\d:, ]*)*)>?\s*\)')


def zarojeles(extra):
    """A zsoltárhelyek zárójeles „második szám” sorai és a (zárójel előtti, zárójeles) párok az angol szövegben."""
    en = {(r['strong'], r['sorszam']): r['szoveg'] for r in tabla('adat/thayer_szakaszok.tsv')}
    cs = collections.defaultdict(list)
    for k, x in extra.items():
        cs[(k[0], x['sz'])].append((int(k[1]), k, x))
    masod, parok = set(), []
    for (strong, szk), lista in cs.items():
        if not any(x['kb'] == 'Zsolt' for _, _, x in lista):
            continue
        t = en.get((strong, szk), '')
        tk = tokenek(t)
        spans = [m.span(1) for m in PAR.finditer(t)]
        hasz = {}                                       # token-index -> sorkulcs
        for _, k, x in sorted(lista):
            i = next((i for i, u in enumerate(tk) if i not in hasz and u[:2] == x['n']), None)
            if i is None:
                continue
            hasz[i] = k
            if x['kb'] == 'Zsolt' and any(a <= tk[i][3] <= b for a, b in spans):
                masod.add(k)
        for a, b in spans:
            benn = [i for i, u in enumerate(tk) if a <= u[3] <= b]
            fej = re.match(r'\s*(\d+)\s*>?\s*$', t[a:b])
            elott = [i for i, u in enumerate(tk) if u[3] < a]
            m2s = [tk[i][:2] for i in benn]
            if fej and elott:
                m2s = [(int(fej.group(1)), tk[elott[-1]][1])]
            if not m2s or len(elott) < len(m2s):
                continue
            for i, m2 in zip(elott[-len(m2s):], m2s):
                k = hasz.get(i)
                if k and extra[k]['kb'] == 'Zsolt':
                    parok.append((k, extra[k]['n'], m2))
    return masod, parok


KETES_KEZI = {
    ('G0932', '130'): 'a „Psa 104:11-13” tartalmilag bizonytalan (valószínűleg hibás alak), a könyvszabály nem igazolja',
    ('G2982', '3'): 'héber szó átírása, az LXX-versben nem áll; a könyvszabály a címverset adná (Zsolt 22:1), a tartalom a 22:2',
}
ALLAPOT = {'zsoltar': 'irhato (szerkesztői döntés 2026-12-23: Igen, javítsuk)',
           'egyeb_konyv': 'irhato (szerkesztői döntés 2026-12-23: Mehet)'}
NYITOTT = 'nyitott (eltérő ítélet; a mai szám és link nem változik)'
ITELET = os.path.join(ITT, 'vak', 'versszam_itelet.tsv')     # a kétféle olvasat összevetése: vak_versszam_ertekel.py
NEM_BIZONYITEK = ('konyv_szabaly', 'egyetlen_karoli_jelolt')  # önmagában egyik sem ad „biztos”-t: egyező vak olvasat kell


def itelet_tabla():
    with open(ITELET, encoding='utf-8', newline='') as f:
        s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    return {tuple(r[0].split(':')): dict(zip(s[0], r)) for r in s[1:]}


def itelettel(M, extra, res, stat):
    """A kétféle olvasat ítélete a gépi válasz helyére lép; amit nem olvasott vak olvasó, ott a gyenge szabály nem marad."""
    itel = itelet_tabla()
    for k, i in itel.items():
        x, r = extra[k], res[k]
        gepi = r['alap']
        r.update(sor=True, itelet=i['vegso'], uj=i['vegso_vers'], oszt='biztos' if i['vegso_vers'] else 'ketes')
        stat['itelet|' + i['vegso']] += 1
        if i['vegso'] == 'nyitott':
            r['alap'] = 'eltérő_ítélet(%s:%s | vak:%s%s)' % (
                i['elso_olvaso'], i['elso_vers'] or i['elso_itelet'], i['vak_vers'] or i['vak_itelet'],
                ' | vak2:' + (i['vak2_vers'] or i['vak2_itelet']) if i['vak2_itelet'] else '')
            continue
        r['alap'] = 'ket_itelet(vak+vak2)' if i['vak2_itelet'] else 'ket_itelet(%s+vak)%s' % (
            i['elso_olvaso'], '; ' + gepi if i['elso_olvaso'] == 'gep' else '')
        if i['vegso_vers']:
            kh = kv3(i['vegso_vers'])
            rend = [s for s in REND if s in x['J'] and kh in x['J'][s][0]]
            r['rend'] = '='.join(rend) or 'egyik_sem'
    gyenge = [k for k, r in res.items() if k not in itel and r['alap'].startswith(NEM_BIZONYITEK) and r['sor']]
    assert not gyenge, gyenge
    return itel


def egy_jelolt(x):
    """Az egyetlen Károli-vers halmaza, ha minden jelölt számozás ugyanarra az egy versre visz; különben None."""
    J = x['J']
    if not J or not all(v for v, _ in J.values()):
        return None
    u = set().union(*[v for v, _ in J.values()])
    return u if len(u) == 1 else None


def harom_azonos(M, kh, n):
    """A vers héber, görög és angol száma egyaránt `n`: csak a Károlié más."""
    z = M.szamok(kh)
    return all(z[s] and n in z[s] for s in ('heber', 'lxx', 'angol'))


def cikk_alak(M, x, kh, rend):
    """A biztos hely cikkbeli alakja: Károli-szám, mellette zárójelben a Thayer eltérő száma a rendje nevével."""
    n, alak, r = x['n'], k_szoveg(kh), rend.split('=')
    if kh[0] != x['kb'] or kh[1:] != n and r == ['egyik_sem']:     # a Thayer száma egyik ismert számozásban sem ez a vers
        return '%s (a Thayernél: %s)' % (alak, szam(n) if kh[0] == x['kb'] else k_szoveg((x['konyv'],) + n))
    if kh[1:] != n and harom_azonos(M, kh, n):      # a szám nem csak a Septuagintáé (szerkesztői döntés)
        return '%s (a Thayernél: %s)' % (alak, szam(n))
    if kh[1:] != n:
        nev = 'Septuaginta' if 'lxx' in r else 'héber' if 'heber' in r else 'angol' if 'angol' in r else None
        assert nev, (x['kb'], n, kh, rend)
        return '%s (%s-számozás: %s)' % (alak, nev, szam(n))
    m2 = x['m2']                                        # „Psa 115:5 (Ps. 113:13)”: az első szám a Károlié
    if m2 and m2 != n:
        J2 = M.jeloltek(x['kb'], m2)
        if kh in J2.get('lxx', (set(), set()))[0] and kh not in J2.get('heber', (set(), set()))[0]:
            return '%s (Septuaginta-számozás: %s)' % (alak, szam(m2))
    return alak


def atvaltas(extra):
    masod, parok = zarojeles(extra)
    sz = szabalyok({k: x for k, x in extra.items() if k not in masod})     # a szabály a fő (nem zárójeles) számra áll
    o, ervenyes = [], {}
    for g, d in sorted(szabalyok(extra).items()):
        if g.startswith(('Zsolt', 'Jer')):
            o.append(['szabaly_zarojelesekkel_egyutt:' + g, 'lxx egyezik/megkulonbozteto', '%d/%d' % tuple(d['lxx'])])
    for g in sorted(sz):
        for s in ('lxx', 'heber', 'angol'):
            e, n = sz[g][s]
            if not n:
                continue
            o.append(['szabaly:' + g, '%s egyezik/megkulonbozteto' % s, '%d/%d' % (e, n)])
            if n >= 20 and e / n >= 0.98 and g not in ervenyes:
                ervenyes[g] = s
    M = MODELL[0]
    res, stat = {}, collections.Counter()
    for (strong, sorsz), x in extra.items():
        uj, alap, oszt, rend, tabla_sor = '', '', 'ketes', x['rend'], True
        if x['bizt'] == 'biztos' and x['kh']:
            uj, oszt = x['kh'], 'biztos'
            alap = 'zarojeles_par' if x['biz'].startswith('zarojeles') else 'szo_az_lxx_versben'
            tabla_sor = x['kh'] != x['mai'] or kv3(x['kh'])[1:] != x['n']
        elif x['vit'] == 'vitas':
            stat['ketes_vitas'] += 1
            g = next((g for g in reversed(csoportok(x)) if g in ervenyes), None)
            if (strong, sorsz) in masod:
                g = None
                stat['ketes_zarojeles_masodik_szam'] += 1
            s_ = ervenyes.get(g)
            versek = x['J'].get(s_, (set(), set()))[0] if s_ else set()
            if len(versek) == 1:
                uj, oszt, alap, rend = k_szoveg(next(iter(versek))), 'biztos', 'konyv_szabaly(%s:%s)' % (g, s_), s_
                stat['ketes_szaballyal_eldontve'] += 1
                if uj != x['mai']:
                    stat['ketes_szaballyal_valtozik'] += 1
            else:
                alap = 'szabaly van, de a Károli-vers nem egyértelmű' if s_ else 'nincs 98%-os szabály'
                if x['ol'] == 'nyitott' and s_:
                    stat['ketes_marad_szabalyos_csoportban'] += 1
            if x['ol'] == 'nyitott':
                stat['olvaso_nyitott192_' + ('eldontve' if uj else 'marad')] += 1
        else:
            alap = 'egyik számozási rendben sincs eldönthető Károli-vers'
        res[(strong, sorsz)] = {'uj': uj, 'alap': alap, 'oszt': oszt, 'rend': rend, 'sor': tabla_sor}

    # kézi olvasás: a szabály eredménye a szöveg tartalmával nem igazolható -> kétes
    for k, indok in KETES_KEZI.items():
        if k in res:
            res[k].update(uj='', oszt='ketes', alap='kezi_olvasas: ' + indok, sor=True)
            stat['kezi_olvasas_miatt_ketes'] += 1

    # ha minden jelölt számozás ugyanarra az egy Károli-versre visz, a hely nem kétes
    for k, r in res.items():
        x = extra[k]
        if r['oszt'] != 'ketes' or k in KETES_KEZI or not egy_jelolt(x):
            continue
        v = next(iter(egy_jelolt(x)))
        r.update(uj=k_szoveg(v), oszt='biztos', alap='egyetlen_karoli_jelolt', rend='='.join(s_ for s_ in REND if s_ in x['J']))
        r['sor'] = r['sor'] or k_szoveg(v) != x['mai'] or v[1:] != x['n']
        stat['egyetlen_jelolt_miatt_biztos'] += 1

    itel = itelettel(M, extra, res, stat)

    # kettős szám, mindkét tag külön sor: a két tag ugyanarra a Károli-versre mutat
    csop = collections.defaultdict(list)
    for k, x in extra.items():
        csop[(k[0], x['sz'])].append(k)
    masodik_tag = {}                                    # második tag sorkulcsa -> első tag sorkulcsa
    for k, n, m2 in parok:
        x = extra[k]
        for a in csop[(k[0], x['sz'])]:
            if a == k or a not in masod or extra[a]['n'] != m2:
                continue
            masodik_tag[a] = k
            e, m = res[k], res[a]
            for biz, ket in ((e, a), (m, k)):
                jk = set().union(*[v for v, _ in extra[ket]['J'].values()]) if extra[ket]['J'] else set()
                if biz['oszt'] == 'biztos' and res[ket]['oszt'] == 'ketes' and ket not in KETES_KEZI and ket not in itel and kv3(biz['uj']) in jk:
                    res[ket].update(uj=biz['uj'], oszt='biztos', alap='zarojeles_par_masik_tagja', sor=True)
                    stat['par_tag_a_masikbol'] += 1
            stat['par_ket_sor'] += 1
            if e['oszt'] != m['oszt'] or e['uj'] != m['uj']:
                stat['par_ket_tag_eltero'] += 1
    for a, k in masodik_tag.items():
        res[a]['sor'] = res[a]['sor'] or res[k]['sor']
        res[k]['sor'] = res[k]['sor'] or res[a]['sor']

    parm = {k: m2 for k, n, m2 in parok}
    for k in parm:
        res[k]['sor'] = True                            # kettős szám: a cikkbeli alak akkor is kell, ha a vers nem változik
    ki, teves = [], collections.Counter()
    for (strong, sorsz), r in res.items():
        x = extra[(strong, sorsz)]
        uj, oszt, link = r['uj'], r['oszt'], x['link']
        hibas = oszt == 'biztos' and link and k_szoveg(link) != uj
        if not (r['sor'] or oszt == 'ketes' or hibas):
            continue
        csoport = 'zsoltar' if x['konyv'] == 'Zsolt' else 'egyeb_konyv'
        thayer = '%s %s' % (x['konyv'], szam(x['n']))
        megj = []
        if r.get('itelet') == 'nyitott':
            teendo, alak = 'nyitott', thayer
            megj.append('javaslat (vak olvasó, %s): %s; %s' % (itel[(strong, sorsz)]['vak_biztossag'], itel[(strong, sorsz)][
                'vak_vers'] or itel[(strong, sorsz)]['vak_itelet'], itel[(strong, sorsz)]['vak_indok']))
        elif oszt == 'ketes':
            teendo, alak = 'nincs_link', thayer
            teves[(csoport, 'ketes_link_kiesik')] += bool(link)
            if link:
                teves[(csoport, 'ketes_link_kiesik|olvaso_' + x['ol'])] += 1
        else:
            kh = kv3(uj)
            valt = uj != x['mai'] or kh[1:] != x['n'] or bool(hibas) and r.get('itelet') != 'marad'
            teendo = 'atvaltas' if valt else 'valtozatlan'
            alak = cikk_alak(M, x, kh, r['rend'])
            teves[(csoport, 'teves_link_megszunik')] += bool(hibas)
            teves[(csoport, 'ma_nem_linkel_de_fog')] += not link
            m2 = x['m2']
            if m2 and m2 != x['n']:
                # egyezés: a szám maga, a felsorolás pozíció szerinti párja, vagy (csak versszámként) a cél fejezetében
                probak = [m2, parm.get((strong, sorsz)), (kh[1], m2[1])]
                if any(kh in v for p in probak if p for v, _ in M.jeloltek(x['kb'], p).values()):
                    megj.append('a zárójeles második szám nem ismétlődik az alakban')
                else:
                    megj.append('nyitott: a zárójeles második szám (%s) nem vezet a %s vershez' % (szam(m2), uj))
                    stat['zarojeles_szam_nem_egyezik'] += 1
        k1 = masodik_tag.get((strong, sorsz))
        if k1 and oszt == 'biztos' and res[k1]['uj'] == uj:
            alak = '(nem ismétlődik; az első tag, %s:%s alakja tartalmazza)' % k1
        ki.append([strong + ':' + sorsz, x['mai'], uj, r['rend'], r['alap'], oszt, strong, x['sz'], thayer, csoport, teendo,
                   NYITOTT if teendo == 'nyitott' else ALLAPOT[csoport], alak, '; '.join(megj)])
        if uj and uj != x['mai']:
            stat['valtozik_osszes'] += 1
            stat['valtozik_rend|' + r['rend']] += 1
            stat['valtozik_mai_ures'] += not x['mai']
    ki.sort(key=lambda s_: (s_[6], int(s_[0].split(':')[1])))
    stat['ketes_marad'] = sum(s_[5] == 'ketes' for s_ in ki)
    stat['ketes_marad_egyetlen_jelolttel'] = sum(
        1 for s_ in ki if s_[10] == 'nincs_link' and egy_jelolt(extra[tuple(s_[0].split(':'))]))
    db = collections.Counter((s_[9], s_[10]) for s_ in ki)
    for cs in ('zsoltar', 'egyeb_konyv'):
        for t in ('atvaltas', 'nincs_link', 'valtozatlan', 'nyitott'):
            o.append(['csoport_teendo:' + cs, t, db[(cs, t)]])
    for (cs, m), v in sorted(teves.items()):
        o.append(['link:' + cs, m, v])
    for c in collections.Counter(s_[12].split(' (')[1].split(':')[0] for s_ in ki if ' (' in s_[12] and 'számozás' in s_[12]).items():
        o.append(['cikk_alak_cimke', c[0], c[1]])
    for lap, strong in (('HAMART-001', 'G5356'), ('ISTENTISZT-001', 'G1941')):
        for s_ in ki:
            if s_[6] == strong:
                o.append(['cikk:' + lap, '%s %s' % (s_[0], s_[8]), '%s | %s' % (s_[10], s_[12])])
    for g, s_ in ervenyes.items():
        o.append(['szabaly:' + g, 'elfogadva', s_])
    # kettős szám: „Psa 39:7 (Psa 40:7)” első és második tagja
    for k, n, m2 in parok:
        J = M.jeloltek('Zsolt', n)
        if m2 == n or 'lxx' not in J or not J['lxx'][0]:
            continue
        J2 = M.jeloltek('Zsolt', m2)
        egy = [s_ for s_ in ('heber', 'angol') if s_ in J2 and J2[s_][0] & J['lxx'][0]]
        stat['kettos_zsolt_par'] += 1
        stat['kettos_masodik_egyezik|' + ('='.join(egy) or 'egyik_sem')] += 1
    stat['zarojeles_masodik_szam_sor'] = len(masod)
    o += [['atvaltas', k, stat[k]] for k in sorted(stat)]
    return ki, o


def folyt_proba(extra_uj_stat, regi_stat):
    """A `_TH_FOLYT` egysoros javítása: tokenszintű mérés a teljes magyar Thayer-szövegen és az ÓSZ-sorokon."""
    import blokkok
    global TH_FOLYT
    hu = [r['forditas_hu'] for r in tabla('adat/forditasok.tsv') if r['szotar'] == 'Thayer' and r['forditas_hu']
          and r.get('allapot') != 'elavult' and re.match(r'^sz\d+$', r['jelentes_szam'])]
    regi, uj = blokkok._TH_FOLYT, re.compile(FOLYT_UJ)
    st = collections.Counter()
    for t in hu:
        TH_FOLYT = regi
        jo = {x[3] for x in tokenek(t)}
        a = {x[3] for x in tokenek(t, olvaso=True)}
        TH_FOLYT = uj
        b = {x[3] for x in tokenek(t, olvaso=True)}
        st['elnyelt_ma'] += len(jo - a)
        st['elnyelt_javitva'] += len((jo - a) & b)
        st['valodi_elveszik'] += len((jo & a) - b)
        st['hamis_token_ma'] += len(a - jo)
        st['hamis_token_javitas_utan'] += len(b - jo)
    TH_FOLYT = regi
    o = [['th_folyt:teljes_hu', k, st[k]] for k in sorted(st)]
    for k in ('olvaso_elnyelt_hivatkozas', 'olvaso_nincs_link', 'olvaso_hamis_folytatas_link', 'olvaso_jo_biztos',
              'olvaso_teves_cel_biztos'):
        o.append(['th_folyt:osz', k, '%d -> %d' % (regi_stat[k], extra_uj_stat[k])])
    return o


def b2(regi_stat):
    import blokkok
    import lexikon_general as LG
    extra = dict(EXTRA)
    lap_s, lap_o = lapok(extra, LG)
    at_s, at_o = atvaltas(extra)
    # minta a nem-zsoltár biztos téves helyekből
    teves = [(k, x) for k, x in extra.items() if x['ol'] == 'teves_cel' and x['bizt'] == 'biztos' and x['kb'] != 'Zsolt']
    minta_k = random.Random(MAG2).sample(teves, min(40, len(teves)))
    mi = [[k[0], k[1], k_szoveg((x['kb'],) + x['n']), x['mai'], x['kh'], x['rend'],
           MINTA.get(k, ('nincs_olvasva', ''))[0], MINTA.get(k, ('', ''))[1]] for k, x in minta_k]
    mc = collections.Counter(r[6] for r in mi)
    mi_o = [['minta_nemzsolt', 'alaphalmaz_biztos_teves', len(teves)]] + [['minta_nemzsolt', k, mc[k]] for k in sorted(mc)]
    # _TH_FOLYT próba (a mérés újrafut a javított mintával, utána az eredeti áll vissza)
    eredeti = blokkok._TH_FOLYT
    blokkok._TH_FOLYT = re.compile(FOLYT_UJ)
    try:
        _k, uj_stat, _s = meres()
    finally:
        blokkok._TH_FOLYT = eredeti
    f_o = folyt_proba(uj_stat, regi_stat)
    kim = {KI_L: szoveg(['id', 'strong', 'fajta', 'hely', 'karoli_helyes', 'mai_karoli_vers', 'biztos_ketes',
                         'mellette_karoli_szam', 'megjegyzes'], lap_s),
           KI_A: szoveg(['sorkulcs', 'mai', 'uj', 'rend', 'alap', 'biztos_ketes', 'strong', 'szakasz', 'thayer_szam', 'csoport',
                       'teendo', 'allapot', 'cikk_alak', 'megjegyzes'], at_s),
           KI_M: szoveg(['strong', 'sorszam', 'thayer_szam', 'mai_karoli_vers', 'uj_karoli_vers', 'rend', 'eredmeny',
                         'indok'], mi)}
    return kim, lap_o + at_o + mi_o + f_o, minta_k


def kimenetek():
    ki, stat, ks = meres()
    stat = collections.Counter(stat)
    kim2, o2, MK = b2(stat)
    o = [['osszes', k, stat[k]] for k in sorted(stat)]
    for i, b in enumerate(KONYVEK[:39]):
        if b in ks:
            o += [['konyv:' + b, k, ks[b][k]] for k in sorted(ks[b])]
    kz = []
    for s in ki:
        k = (s[0], s[2])
        if k in KEZI:
            kz.append([s[0], s[2], s[3], s[10], s[8], KEZI[k][0], KEZI[k][1]])
    kd = collections.Counter(v[5] for v in kz)
    o += [['kezi30', k, kd[k]] for k in sorted(kd)]
    o += o2
    KIM_MINTA[:] = MK
    kim = {KI: szoveg(FEJ, ki), KI_O: szoveg(['hatokor', 'mero', 'ertek'], o),
            KI_K: szoveg(['strong', 'sorszam', 'thayer_szam', 'rend', 'karoli_helyes', 'kezi', 'megjegyzes'], kz)}
    kim.update(kim2)
    return kim, ki


KIM_MINTA = []


def minta2():
    kar = {r[0]: r[1] for r in rows('konkordancia/Karoli_1908.tsv') if len(r) > 1}
    en = {(r['strong'], r['sorszam']): r['szoveg'] for r in tabla('adat/thayer_szakaszok.tsv')}
    for (strong, sorsz), x in KIM_MINTA:
        t = en.get((strong, x['sz']), '')
        f, v = x['n']
        m = re.search(r'(?<!\d)%d:%d(?!\d)' % (f, v), t) or re.search(r'(?<!\d)%d(?!\d)' % v, t)
        i = m.start() if m else 0
        print('\n== %s:%s | %s rend=%s' % (strong, sorsz, k_szoveg((x['kb'], f, v)), x['rend']))
        print('  cím:', en.get((strong, '1'), '')[:40], '| EN:', t[max(0, i - 170):i + 50])
        print('  MAI %s: %s' % (x['mai'], kar.get(x['mai'], '')[:170]))
        print('  UJ  %s: %s' % (x['kh'], kar.get(x['kh'], '')[:170]))


def minta(ki):
    vit = [s for s in ki if s[17] == 'vitas']
    kar = {r[0]: r[1] for r in rows('konkordancia/Karoli_1908.tsv') if len(r) > 1}
    en = {(r['strong'], r['sorszam']): r['szoveg'] for r in tabla('adat/thayer_szakaszok.tsv')}
    for s in random.Random(MAG).sample(vit, 30):
        t = en.get((s[0], s[1]), '')
        f, v = s[3].rsplit(' ', 1)[1].split(':')
        m = re.search(r'(?<!\d)%s:%s(?!\d)' % (f, v), t) or re.search(r'(?<!\d)%s(?!\d)' % v, t)
        i = m.start() if m else 0
        print('\n== %s sorsz=%s | %s 2.=%s | rend=%s (%s) | karoli_helyes=%s | olvaso=%s' % (
            s[0], s[2], s[3], s[4], s[10], s[15], s[8], s[14]))
        print('   cím:', en.get((s[0], '1'), '')[:50], '| EN:', t[max(0, i - 160):i + 60])
        cel = s[8] or s[3]
        print('   K[%s]: %s' % (cel, kar.get(cel.replace('JSir', 'Sir'), '')[:230]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ellenoriz', action='store_true')
    ap.add_argument('--minta', action='store_true')
    ap.add_argument('--minta2', action='store_true')
    a = ap.parse_args()
    kim, ki = kimenetek()
    if a.minta2:
        minta2()
        return 0
    if a.minta:
        minta(ki)
        return 0
    if a.ellenoriz:
        rossz = 0
        for ut, s in kim.items():
            try:
                with open(ut, 'rb') as f:
                    azonos = f.read() == s.encode('utf-8')
            except OSError:
                azonos = False
            print('%s: %s' % ('azonos' if azonos else 'ELTÉR', os.path.basename(ut)))
            rossz |= not azonos
        return int(rossz)
    for ut, s in kim.items():
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(s)
    for s in kim[KI_O].split('\n'):
        if s.startswith('osszes'):
            print(s)
    print('sorok:', len(ki))
    return 0


if __name__ == '__main__':
    sys.exit(main())
