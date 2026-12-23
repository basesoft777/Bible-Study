#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Közös besoroló a teljesség-mérés Károli-szó hálójának találataira (F241 KU23.1; D73, D74). Minden cikkre ugyanaz.

A réteg háttér, nem motívum-igazolás. Az eszköz csak adatot ad: mondatot nem ír, döntést nem hoz, adattáblát nem ír.
Pozitív cél: kimaradt-e hely a motívumból (ezt a rokon jelentésű lexémák listája szolgálja, csak ez megy olvasásra).
Negatív cél: ugyanaz a magyar szó áll a versben, de más lexéma van mögötte.

Egység: a találat = a Károli-háló egy verse. Minden találat pontosan egy csoportba kerül, ebben a sorrendben:
    nem_a_szo       a háló szóalakja kötőjeles összetétel olyan tagja, amely önálló szóként sehol nem áll a Károliban;
    motivumszo      a motívum Strongja a versben áll (az 1. háló is adja), vagy a szó párja maga a motívum lexémája;
    rokon           a szó párja a motívum valamelyik lexémájával közös szemantikai doménben áll (SDBH/SDGNT);
    mas_lexema      a szó minden előfordulásának lexémája megnevezhető;
    lexema_nelkul   minden más.

Lexémát csak akkor nevez meg, ha a szó MINDEN előfordulásához (a szólista szavai igekötővel és összetételben is) a
Károli–Strong párosítás (adat/karoli_strong/parok_*.tsv, modell-kimenet) pontosan egy tartalmi szót ad, és
    (a) ugyanaz a magyar szó (szótári alak) legalább két MÁSIK versben is ehhez a lexémához van párosítva, vagy
    (b) a lexéma magyar szótári jelentésében szerepel a szó (adat/glosszak_heber_hu.tsv; adat/forditasok.tsv TBESG).
Különben a `lexema` mező értéke „lexéma nélkül”. Az (a) a párosítás következetességét méri, nem független tanú; a
téves megnevezés mérése: f172_meres.py. A `parositott_strong` mező nem megnevezés, csak a párosítás nyers kimenete.

Kimenet (--ki ELŐTAG): ELŐTAG_besorolas.tsv (találatonként egy sor), ELŐTAG_rokon.tsv (olvasásra),
ELŐTAG_hianyzo_szavak.tsv (a szólistából hiányzó fordítások), ELŐTAG_nem_fogott.tsv (ismert hely, amelyet egyik háló
sem ad). A `teljesseg_meres.py` a mérés végén magától meghívja.

Használat:
    python eszkozok/karoli_halo/besorolo.py ID --meres naplok/F123_teljesseg_ID.tsv [--ki ELŐTAG]
    python eszkozok/karoli_halo/besorolo.py --ellenoriz ELŐTAG_besorolas.tsv --meres MERES.tsv
"""
import argparse
import collections
import glob
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
import kiejtes_szoveg as KSZ  # noqa: E402
import teljesseg_meres as TM  # noqa: E402

CSOPORTOK = ('nem_a_szo', 'motivumszo', 'rokon', 'mas_lexema', 'lexema_nelkul')
NELKUL = 'lexéma nélkül'
FEJ = ['id', 'igehely', 'allapot', 'csoport', 'karoli_szavak', 'lexema', 'lexema_nev', 'feltetel', 'bizonyitek',
       'parositott_strong', 'rokon_ezzel', 'motivum_szavai', 'motivum_szavai_alap', 'ok']
FEJ_ROKON = ['id', 'lexema', 'lexema_nev', 'domen', 'domen_lexemaszam', 'rokon_ezzel', 'versszam', 'ebbol_megnevezett', 'versek']
FEJ_HIANYZO = ['id', 'strong', 'lexema_nev', 'karoli_szotari_alak', 'igazolas', 'versszam', 'halon_kivul',
               'peldaversek']
FEJ_NEM_FOGOTT = ['id', 'igehely', 'allapot']

IGEKOTO = r'(?:meg|el|ki|be|fel|le|össze|szét|vissza|által|rá|oda|ide|alá|elő)?'
KOTOJELES = re.compile(r'[^\W\d_]+(?:-[^\W\d_]+)*')


class BesorolasHiba(Exception):
    """Ismeretlen vagy be nem sorolt találat, illetve nem egyező összeg."""


def tisztit(szo):
    return ''.join(c for c in szo if c.isalpha()).lower()


def oszlopok(ut, *nevek):
    """A TSV megadott oszlopai soronként (split('\\t'); a csv modul ezeken a táblákon adatot ront)."""
    with open(ut, encoding='utf-8') as f:
        idx = None
        for s in f:
            if s.startswith('#') or not s.strip():
                continue
            c = s.rstrip('\r\n').split('\t')
            if idx is None:
                idx = [c.index(n) for n in nevek]
                continue
            yield tuple(c[i] if i < len(c) else '' for i in idx)


def strong_kulcs(s):
    return re.sub(r'(?<=\d)[A-Za-z]+$', '', s)


class Adat:
    """A besoroláshoz kellő repó-adat, csak olvasva."""

    def __init__(self, gyoker=GYOKER):
        u = lambda *r: os.path.join(gyoker, *r)  # noqa: E731
        self.karoli = dict(oszlopok(u('konkordancia', 'Karoli_1908.tsv'), 'Igehely', 'Károli-szöveg (teljes vers)'))
        self.szoto = TM.szotari_tabla(u('adat', 'szoto', 'karoli_szotari_alak.tsv'))
        self._to = {}
        self.onallo = {t.lower() for sz in self.karoli.values() for t in KOTOJELES.findall(sz) if '-' not in t}
        self.tok, self.lemma = collections.defaultdict(set), {}
        for nev in ('TAHOT_kivonat.tsv', 'TAGNT_kivonat.tsv'):
            for v, s, l in oszlopok(u('konkordancia', nev), 'Igehely', 'Strong-szám', 'Szótő'):
                self.tok[v].add(s)
                self.lemma.setdefault(s, l)
        self.gramm = {s for s, in oszlopok(u('adat', 'grammatikai_strongok.tsv'), 'strong')}
        # {vers: {hu_sorszam: (hu_szo, tartalmi Strongok)}}
        self.parok = collections.defaultdict(dict)
        for ut in sorted(glob.glob(u('adat', 'karoli_strong', 'parok_*.tsv'))):
            for v, n, hu, s in oszlopok(ut, 'vers', 'hu_sorszam', 'hu_szo', 'strong'):
                p = self.parok[v].setdefault(n, (hu, set()))
                if s not in self.gramm:
                    p[1].add(s)
        # (szótári alak, Strong) → versek, ahol a szó egyetlen tartalmi párja ez a Strong
        self.parindex = collections.defaultdict(set)
        for v, d in self.parok.items():
            for hu, ss in d.values():
                if len(ss) == 1:
                    self.parindex[(self.to(hu), next(iter(ss)))].add(v)
        self.glossza = collections.defaultdict(list)
        for s, fo, g in oszlopok(u('adat', 'glosszak_heber_hu.tsv'), 'strong', 'fo', 'glossza_hu'):
            if fo == 'igen':
                self.glossza[s].append((g, 'glosszak_heber_hu.tsv'))
        for s, szotar, mezo, sz, f in oszlopok(u('adat', 'forditasok.tsv'), 'strong', 'szotar', 'mezo',
                                               'jelentes_szam', 'forditas_hu'):
            if szotar == 'TBESG' and mezo == 'glosszak_hu' and sz == 'rovid':
                self.glossza[s].append((f, 'forditasok.tsv TBESG'))
        self.domen = collections.defaultdict(dict)
        for nev in ('SDBH_domenek.tsv', 'SDGNT_domenek.tsv'):
            for s, k, d in oszlopok(u('konkordancia', nev), 'strong', 'domen_kod', 'domen'):
                if k and not d.startswith('Names of '):  # a közös névfajta nem rokon jelentés
                    self.domen[strong_kulcs(s)][k] = d
        self.domen_meret = collections.Counter(k for d in self.domen.values() for k in d)

    def to(self, szo):
        """A magyar szó szótári alakja kisbetűvel; ha a tábla nem ismeri, maga a szó."""
        if szo not in self._to:
            t = ''.join(c for c in szo if c.isalpha())
            self._to[szo] = (TM.szotari_alak(t, self.szoto) or t).lower()
        return self._to[szo]

    def feltetel_a(self, vers, szo, strong):
        return sorted(self.parindex.get((self.to(szo), strong), set()) - {vers}, key=TM.kulcs)

    def feltetel_b(self, szo, strong):
        to = self.to(szo)
        for gl, forras in self.glossza.get(strong, ()):
            if any(w.lower() == to or self.to(w) == to for w in TM.SZO.findall(gl)):
                return gl, forras
        return None

    def tamogatas(self, vers, szo, strong):
        """('a'|'b', bizonyíték) vagy None."""
        a = self.feltetel_a(vers, szo, strong)
        if len(a) >= 2:
            return 'a', '„%s” → %s még %d versben (%s)' % (self.to(szo), strong, len(a), ', '.join(a[:2]))
        b = self.feltetel_b(szo, strong)
        return ('b', '%s magyar jelentése: „%s” (%s)' % ((strong,) + b)) if b else None

    def nev(self, s):
        """lemma (gépi átírás) Strong-szám"""
        l = self.lemma.get(s, '')
        return '%s (%s) %s' % (l, KSZ.kiejtes(l), s) if l else s

    def nevek(self, strongok):
        """Halmaz: Strong-szám szerint rendezve; lista: a kapott sorrendben."""
        return '; '.join(self.nev(s) for s in (strongok if isinstance(strongok, list) else sorted(strongok)))


def tovek(lemma):
    """A szótári alak és a belőle szabállyal képzett tövek: az -ás/-és képző nélkül (romlás → roml-) és a hangzóhiányos
    tő (romol → roml-, átok → átk-)."""
    x = lemma.lower()
    ki = {x}
    if len(x) > 5 and x.endswith(('ás', 'és')):
        ki.add(x[:-2])
    m = re.match(r'^(.*[aáeéiíoóöőuúüű].*[^aáeéiíoóöőuúüű])[aeoö]([klrzmgn])$', x)
    if m:
        ki.add(m.group(1) + m.group(2))
    return ki


def szo_minta(lemmak):
    """A szólista szavainak tövével (igekötővel is) kezdődő szóalak."""
    t = set().union(*[tovek(x) for x in lemmak])
    return re.compile('^%s(?:%s)' % (IGEKOTO, '|'.join(re.escape(x) for x in sorted(t, key=len, reverse=True))))


def elofordulasok(szoveg, alakok, lemmak, ad):
    """([(szóalak, összetett_e)], [önállóan nem álló összetételi tag]) — a szó minden előfordulása a versben: a háló
    szóalakjai, a szólista szótári alakjai és az ezekkel kezdődő szavak."""
    felsorolt, kis, minta = {a.lower() for a in alakok}, {x.lower() for x in lemmak}, szo_minta(lemmak)
    ki, kotott = [], []
    for t in KOTOJELES.findall(szoveg):
        for tag in t.split('-'):
            if tag.lower() not in felsorolt and ad.to(tag) not in kis and not minta.search(tag.lower()):
                continue
            if '-' in t and tag.lower() not in ad.onallo:
                kotott.append(tag)
            else:
                ki.append((tag, '-' in t))
    return ki, kotott


def lexema_vers(vers, elof, ad):
    """(megnevezett Strongok vagy üres halmaz, párosított Strongok, bizonyítékok, ok)."""
    kell = collections.Counter(tisztit(a) for a, _ in elof)
    par = [(hu, ss) for hu, ss in ad.parok.get(vers, {}).values() if tisztit(hu) in kell]
    jelolt = set().union(*[ss for _, ss in par]) & ad.tok.get(vers, set()) if par else set()
    van = collections.Counter(tisztit(hu) for hu, _ in par)
    if any(o for _, o in elof):
        return set(), jelolt, [], 'kötőjeles összetétel'
    if any(van[h] < n for h, n in kell.items()):
        return set(), jelolt, [], 'nem minden előforduláshoz van párosítás'
    lex, biz = set(), []
    for hu, ss in par:
        if len(ss) != 1:
            return set(), jelolt, [], 'a pár nem pontosan egy tartalmi szó: „%s” %s' % (hu, '+'.join(sorted(ss)) or '—')
        s = next(iter(ss))
        if s not in ad.tok.get(vers, ()):
            return set(), jelolt, [], 'a párosított %s nem áll a versben' % s
        t = ad.tamogatas(vers, hu, s)
        if t is None:
            return set(), jelolt, [], '„%s” → %s: sem két másik vers, sem szótári jelentés nem igazolja' % (hu, s)
        lex.add(s)
        biz.append(t)
    return lex, jelolt, biz, ''


class Motivum:
    """A motívum lexémái és a hozzájuk tartozó magyar szavak (a párosítás szerint)."""

    def __init__(self, ad, strongok, lemmak):
        self.ad, self.strongok, self.lemmak = ad, set(strongok), set(lemmak)
        kis, minta = {x.lower() for x in lemmak}, szo_minta(lemmak)
        self.szo_strong = collections.defaultdict(set)
        for (to, s), versek in ad.parindex.items():
            if s in self.strongok and len(versek) >= 2 and (to in kis or minta.search(to)):
                self.szo_strong[to].add(s)
        self.forditott = set().union(*self.szo_strong.values()) if self.szo_strong else set()

    def idetartozo(self, vers, elof, rokon=()):
        """(Strongok, alap): a motívum idetartozó szavai. Elöl a versben ténylegesen álló motívumszavak, utánuk a vers
        nyelvén azok, amelyeket a Károli ugyanezzel a szóval ad vissza. Ha a versben egy sem áll: az azonos szóval
        fordítottak; ha ilyen a vers nyelvén nincs, a rokon jelentésűek, majd a szólista többi szavával fordítottak;
        végül a másik nyelvé."""
        nyelv = 'G' if any(s.startswith('G') for s in self.ad.tok.get(vers, ())) else 'H'
        azonos = set().union(*[self.szo_strong.get(self.ad.to(a), set()) for a, _ in elof]) if elof else set()
        itt = self.strongok & set(self.ad.tok.get(vers, ()))
        if itt:
            tobbi = {s for s in azonos - itt if s.startswith(nyelv)}
            return sorted(itt) + sorted(tobbi), 'a_versben' + ('+azonos_szo' if tobbi else '')
        for halmaz, alap in ((azonos, 'azonos_szo'), (rokon, 'rokon'), (self.forditott, 'szolista')):
            x = {s for s in halmaz if s.startswith(nyelv)}
            if x:
                return x, alap
        for halmaz, alap in ((azonos, 'azonos_szo_masik_nyelv'), (self.forditott, 'szolista_masik_nyelv')):
            if halmaz:
                return set(halmaz), alap
        return set(), 'nincs'

    def rokonok(self, jelolt):
        """{jelölt Strong: ({motívum-Strong}, {domén})}: közös domén a motívumnak a szólistával fordított lexémájával."""
        ki = {}
        for s in jelolt - self.strongok:
            d = set(self.ad.domen.get(strong_kulcs(s), ()))
            kozos = {m: d & set(self.ad.domen.get(strong_kulcs(m), ())) for m in self.forditott if m[0] == s[0]}
            kozos = {m: x for m, x in kozos.items() if x}
            if kozos:
                ki[s] = (set(kozos), set().union(*kozos.values()))
        return ki


def besorol_vers(ad, mot, mid, vers, alakok, allapot, gerinc):
    """Egy találat sora (dict a FEJ mezőivel). gerinc: a motívum Strongja (szópár-módban a pár) a versben áll."""
    if vers not in ad.karoli:
        raise BesorolasHiba('ismeretlen találat: %s nincs a Karoli_1908.tsv-ben' % vers)
    elof, kotott = elofordulasok(ad.karoli[vers], alakok, mot.lemmak, ad)
    megvan = {a.lower() for a, _ in elof} | {a.lower() for a in kotott}
    hianyzik = [a for a in alakok if a.lower() not in megvan]
    if hianyzik or not alakok:
        raise BesorolasHiba('ismeretlen találat: %s, a szóalak nem áll a versben: %s' % (vers, hianyzik or '(üres)'))
    lex, jelolt, biz, ok = lexema_vers(vers, elof, ad) if elof else (
        set(), set(), [], 'összetétel önállóan nem álló tagja: %s' % ', '.join(kotott))
    rokon = mot.rokonok(jelolt)
    ide, alap = mot.idetartozo(vers, elof, set().union(*[m for m, _ in rokon.values()]) if rokon else ())
    if not elof:
        csoport = 'nem_a_szo'
    elif gerinc or jelolt & mot.strongok:
        csoport = 'motivumszo'
    elif rokon:
        csoport = 'rokon'
    elif lex:
        csoport = 'mas_lexema'
    else:
        csoport = 'lexema_nelkul'
    return {'id': mid, 'igehely': vers, 'allapot': allapot, 'csoport': csoport,
            'karoli_szavak': '; '.join(a for a, _ in elof) or '; '.join(kotott),
            'lexema': '+'.join(sorted(lex)) or NELKUL, 'lexema_nev': ad.nevek(lex),
            'feltetel': '+'.join(sorted({f for f, _ in biz})),
            'bizonyitek': '; '.join(collections.OrderedDict.fromkeys(b for _, b in biz)),
            'parositott_strong': '+'.join(sorted(jelolt)),
            'rokon_ezzel': '; '.join('%s: %s [%s]' % (s, '+'.join(sorted(m)), ', '.join(sorted(d)))
                                     for s, (m, d) in sorted(rokon.items())) if csoport == 'rokon' else '',
            'motivum_szavai': ad.nevek(ide), 'motivum_szavai_alap': alap, 'ok': ok}


def ellenoriz(sorok, talalatok):
    """Hibalista: minden találat pontosan egyszer, ismert csoportban; az összeg egyezik; megnevezés csak igazolással."""
    hibak, db = [], collections.Counter(r['igehely'] for r in sorok)
    hibak += ['be nem sorolt találat: %s' % v for v in talalatok if v not in db]
    hibak += ['ismeretlen találat: %s' % v for v in db if v not in talalatok]
    hibak += ['több csoportban: %s (%d)' % x for x in db.items() if x[1] > 1]
    for r in sorok:
        if r['csoport'] not in CSOPORTOK:
            hibak.append('ismeretlen csoport: %s „%s”' % (r['igehely'], r['csoport']))
        nevezett = r['lexema'] != NELKUL
        if nevezett and not (re.match(r'^[HG]\d{4}[A-Za-z]?(\+[HG]\d{4}[A-Za-z]?)*$', r['lexema'])
                             and r['feltetel'] in ('a', 'b', 'a+b') and r['bizonyitek']):
            hibak.append('megnevezés igazolás nélkül: %s „%s”' % (r['igehely'], r['lexema']))
        if (r['csoport'] == 'mas_lexema' and not nevezett) or (
                r['csoport'] in ('lexema_nelkul', 'nem_a_szo') and nevezett):
            hibak.append('a csoport és a lexéma nem fér össze: %s' % r['igehely'])
    ossz = sum(collections.Counter(r['csoport'] for r in sorok).get(c, 0) for c in CSOPORTOK)
    if ossz != len(talalatok):
        hibak.append('az összeg nem egyezik: %d besorolt, %d találat' % (ossz, len(talalatok)))
    return hibak


def ujraszamolt_elteresek(sorok, frissek):
    """Hibalista: a kész sorok minden mezője egyezik-e a szabály mostani, a mérésből újraszámolt eredményével."""
    friss = {r['igehely']: r for r in frissek}
    return ['eltér az újraszámolttól: %s, %s: „%s” helyett „%s”' % (r['igehely'], k, r.get(k), friss[r['igehely']][k])
            for r in sorok if r['igehely'] in friss for k in FEJ if r.get(k) != friss[r['igehely']][k]]


def ellenoriz_fajl(ut, meres, ad=None):
    """Kész besorolás-TSV ellenőrzése: elszámolás, majd a szabály teljes újraszámolása a mérésből."""
    with open(ut, encoding='utf-8') as f:
        fej = next((s.rstrip('\r\n').split('\t') for s in f if not s.startswith('#')), [])
    if fej != FEJ:
        return ['a fájl fejléce nem a besorolóé: %s' % ut]
    sorok = TM.olvas(ut)
    hibak = ellenoriz(sorok, meres_beolvas(meres)[2])
    azonositok = sorted({r['id'] for r in sorok})
    if len(azonositok) != 1:
        return hibak + ['nem egy motívum sorai: %s' % (azonositok or '(üres)')]
    return hibak + ujraszamolt_elteresek(sorok, meresbol(azonositok[0], meres, ad)[0]['besorolas'])


def rokon_lista(ad, mid, sorok):
    """Az olvasásra menő lista, lexémánként; elöl a szűk közös domén (domen_lexemaszam: hány lexéma áll benne)."""
    def szuk(x):
        return min(ad.domen_meret[k] for k in x['d'])

    d = collections.OrderedDict()
    for r in sorok:
        if r['csoport'] != 'rokon':
            continue
        for resz in r['rokon_ezzel'].split('; '):
            s, m, k = re.match(r'(\S+): (\S+) \[(.*)\]$', resz).groups()
            x = d.setdefault(s, {'m': set(), 'd': set(), 'v': [], 'n': 0})
            x['m'] |= set(m.split('+'))
            x['d'] |= set(k.split(', '))
            x['v'].append('%s (%s)' % (r['igehely'], r['allapot']))
            x['n'] += s in r['lexema'].split('+')
    return [dict(zip(FEJ_ROKON, (
        mid, s, ad.nev(s), ', '.join('%s %s' % (k, ad.domen[strong_kulcs(s)][k]) for k in sorted(x['d'])),
        str(szuk(x)), ad.nevek(x['m']), str(len(x['v'])), str(x['n']), '; '.join(x['v']))))
        for s, x in sorted(d.items(), key=lambda t: (szuk(t[1]), -len(t[1]['v']), t[0]))]


def hianyzo_szavak(ad, mid, mot, talalatok):
    """A szólistából hiányzó fordítások: a motívum lexémájának egyetlen tartalmi szavú magyar párja, amelyet a
    Károli-háló nem fog. igazolas: a = legalább három versben ugyanaz a pár, b = szótári jelentés, üres = egyik sem;
    halon_kivul: ebből hány vers nem áll a Károli-hálóban."""
    minta, kis = szo_minta(mot.lemmak), {x.lower() for x in mot.lemmak}
    d = collections.defaultdict(set)
    for (to, s), versek in ad.parindex.items():
        if s in mot.strongok and to not in kis and not minta.search(to):
            d[(s, to)] |= versek
    ki = []
    for (s, to), v in sorted(d.items(), key=lambda t: (t[0][0], -len(t[1]), t[0][1])):
        igazolas = 'a' if len(v) >= 3 else 'b' if ad.feltetel_b(to, s) else ''
        ki.append(dict(zip(FEJ_HIANYZO, (mid, s, ad.nev(s), to, igazolas, str(len(v)), str(len(v - set(talalatok))),
                                         ', '.join(sorted(v, key=TM.kulcs)[:3])))))
    return ki


def nem_fogott(mid, ismert, halok_versei):
    """Az ismert (előfordulás-sorban álló vagy beépített) helyek, amelyeket egyik háló sem ad."""
    return [dict(zip(FEJ_NEM_FOGOTT, (mid, v, a))) for v, a in sorted(ismert.items(), key=lambda t: TM.kulcs(t[0]))
            if v not in halok_versei]


def ismert_helyek(e_versek, j_versek):
    ki = {v: 'J:' + d for v, d in j_versek.items() if d == 'beépítve'}
    ki.update({v: 'E' for v in e_versek})
    return ki


def szolista_ellenoriz(lemmak):
    """BesorolasHiba, ha a szólista üres vagy nem egyszerű szavakból áll."""
    osszetett = sorted(x for x in lemmak if '∧' in x)
    if osszetett:
        raise BesorolasHiba('összetett feltételű Károli-háló („%s”): a találat feltétele két szó együttállása (A∧B), a '
                            'besoroló csak egyszavas szólistát kezel' % '”, „'.join(osszetett))
    rossz = sorted(x for x in lemmak if not re.match(r'^[^\W\d_]+$', x))
    if rossz or not lemmak:
        raise BesorolasHiba('a szólista üres vagy nem egyszerű szavakból áll: %s' % (rossz or '(üres)'))


def besorol(mid, strongok, lemmak, talalatok, halok_versei, ismert, ad=None):
    """talalatok: {vers: (szóalakok, állapot, gerinc_a_versben)}. → a négy lista (dict); hibánál BesorolasHiba."""
    szolista_ellenoriz(lemmak)
    ad = ad or Adat()
    mot = Motivum(ad, strongok, lemmak)
    sorok = [besorol_vers(ad, mot, mid, v, *talalatok[v]) for v in sorted(talalatok, key=TM.kulcs)]
    hibak = ellenoriz(sorok, talalatok)
    if hibak:
        raise BesorolasHiba('; '.join(hibak[:10]))
    return {'besorolas': sorok, 'rokon': rokon_lista(ad, mid, sorok),
            'hianyzo_szavak': hianyzo_szavak(ad, mid, mot, talalatok),
            'nem_fogott': nem_fogott(mid, ismert, halok_versei)}


FEJEK = {'besorolas': FEJ, 'rokon': FEJ_ROKON, 'hianyzo_szavak': FEJ_HIANYZO, 'nem_fogott': FEJ_NEM_FOGOTT}


def ir(eredmeny, elotag, mid, strongok, lemmak, most):
    for nev, sorok in eredmeny.items():
        with open('%s_%s.tsv' % (elotag, nev), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# GENERÁLT: eszkozok/karoli_halo/besorolo.py %s — kézzel nem szerkesztendő; háttérréteg, nem '
                    'motívum-igazolás (D74)\n' % mid)
            f.write('# scope=%s Károli-szó háló: %s | forras=Karoli_1908.tsv, TAHOT/TAGNT_kivonat.tsv, '
                    'adat/karoli_strong/parok_*.tsv (modell-kimenet), adat/szoto/karoli_szotari_alak.tsv, '
                    'glosszak_heber_hu.tsv, forditasok.tsv, SDBH/SDGNT_domenek.tsv (CC BY-SA 4.0, © United Bible '
                    'Societies; konkordancia/SDBH_SDGNT_README.md) | strong=%s | n=%d | ts=%s\n' % (
                        mid, '+'.join(sorted(lemmak)), '+'.join(sorted(strongok)), len(sorok), most))
            f.write('\t'.join(FEJEK[nev]) + '\n')
            for r in sorok:
                f.write('\t'.join(r[k] for k in FEJEK[nev]) + '\n')


def osszegzes(eredmeny):
    s = eredmeny['besorolas']
    c = collections.Counter(r['csoport'] for r in s)
    f = collections.Counter(r['feltetel'] for r in s if r['lexema'] != NELKUL)
    return ('besorolás: %d találat = %s | megnevezett %d (%s) | rokon lexéma %d (%d vers, ebből saját adatsor nélkül %d) | '
            'szólistából hiányzó fordítás %d (igazolt: %d) | egyik háló által sem fogott ismert hely %d' % (
                len(s), ' + '.join('%s %d' % (k, c[k]) for k in CSOPORTOK), sum(f.values()),
                ', '.join('%s: %d' % x for x in sorted(f.items())), len(eredmeny['rokon']), c['rokon'],
                sum(r['csoport'] == 'rokon' and r['allapot'] == 'ELTÉRÉS' for r in s),
                len(eredmeny['hianyzo_szavak']), sum(bool(r['igazolas']) for r in eredmeny['hianyzo_szavak']), len(eredmeny['nem_fogott'])))


def meres_beolvas(ut):
    """A teljesseg_meres.py TSV-je → (strongok, lemmak, talalatok, minden háló versei). BesorolasHiba, ha a mérés
    Károli-hálója összetett feltételű, vagy a tábla nem a közös mérő alakja."""
    sorok = TM.olvas(ut)
    pk = next((r['proveniencia'] for r in sorok if r['halo'] == 'karoli'), '')
    ps = next((r['proveniencia'] for r in sorok if r['halo'] == 'strong'), '')
    m, k = re.search(r'\bstrong=([^ |]+)', ps), re.search(r'szotari_alak=([^|]+?) \|', pk)
    strongok = set(m.group(1).split('+')) if m else set()
    lemmak = set(k.group(1).split('+')) if k else set()
    szolista_ellenoriz(lemmak)
    hianyzik = [o for o in ('igehely', 'allapot', 'gerinc_a_versben', 'reszlet') if o not in sorok[0]]
    if hianyzik:
        raise BesorolasHiba('a mérés nem a teljesseg_meres.py táblája, hiányzó oszlop: %s (%s)' % (
            ', '.join(hianyzik), ut))
    talalatok = {}
    for r in sorok:
        if r['halo'] == 'karoli':
            alakok = [x.strip() for x in re.split(r'[;,]', r['reszlet'].split(' [')[0]) if x.strip()]
            talalatok[r['igehely']] = (alakok, r['allapot'], r['gerinc_a_versben'] == 'igen')
    return strongok, lemmak, talalatok, {r['igehely'] for r in sorok}


def meresbol(mid, ut, ad=None):
    strongok, lemmak, talalatok, versek = meres_beolvas(ut)
    if not strongok:  # régi szópár-módú mérés: a Strong-lista nem áll a forrássorban
        strongok = TM.motivum_adat(mid, os.path.join(GYOKER, 'adat', 'elofordulasok.tsv'),
                                   os.path.join(GYOKER, 'adat', 'jeloltek.tsv'))[0]
    _, e, j, _ = TM.motivum_adat(mid, os.path.join(GYOKER, 'adat', 'elofordulasok.tsv'),
                                 os.path.join(GYOKER, 'adat', 'jeloltek.tsv'))
    return besorol(mid, strongok, lemmak, talalatok, versek, ismert_helyek(e, j), ad), strongok, lemmak


def main():
    ap = argparse.ArgumentParser(description='Közös Károli-besoroló (F241 KU23.1).')
    ap.add_argument('id', nargs='?')
    ap.add_argument('--meres', required=True, help='a teljesseg_meres.py TSV-kimenete')
    ap.add_argument('--ki', default='', help='kimeneti előtag; nélküle csak összegzés')
    ap.add_argument('--ellenoriz', default='', help='kész besorolás-TSV ellenőrzése: elszámolás és a szabály újraszámolása a mérésből')
    a = ap.parse_args()
    if a.ellenoriz:
        try:
            hibak = ellenoriz_fajl(a.ellenoriz, a.meres)
        except BesorolasHiba as h:
            sys.exit('BUKÁS: %s' % h)
        print('\n'.join(hibak) or 'rendben')
        sys.exit(1 if hibak else 0)
    if not a.id:
        ap.error('az ID kötelező')
    try:
        eredmeny, strongok, lemmak = meresbol(a.id, a.meres)
    except BesorolasHiba as h:
        sys.exit('BUKÁS: %s' % h)
    print(osszegzes(eredmeny))
    if a.ki:
        ir(eredmeny, a.ki, a.id, strongok, lemmak, TM.ts())


if __name__ == '__main__':
    main()
