#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""keszit.py -- F241-KI16.8 előkészítés (D83): az állításlista, a javasolt mondatok és a hash-bemenet készítése.

Bemenet: a két motívumfájl és a `kapcsolodas` mező mondatai (`egysegek.py`), a kézi ítéletek (`iteletek.txt`), a
szótári láncok előkészített listái a saját águkról, rögzített commitról (`git show`). Kimenet ebbe a mappába:

- `allitasok.tsv`: állításonként hely, forrássor (tábla és kulcs), ítélet, indok, `fugg` (melyik lista írja a
  forrássort);
- `alap_hash.tsv`: a mai forrássorok ujjlenyomata, csak összevetésre (a `zaras.py` olvassa);
- `javasolt_mondatok.tsv`: régi és új mondat, állapottal;
- `proza_forras_bemenet.tsv`: a `proza_allitas.py --frissesseg-ir` bemenete (csak a motívumfájl mondatai).

A motívumfájlt és az adat/ mappát nem írja.    python naplok/KI16_8_ELOKESZITES/keszit.py
"""
import collections
import hashlib
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import egysegek as EG  # noqa: E402

GY, P = EG.GY, EG.P
AGAK = {'KI23.5': '639ac83c5', 'KI23.7': '639ac83c5', 'KI23.4': 'ffed6c030', 'KI23.3': '8f7d92b36', 'KI16.7': 'f1c63bac6'}
LISTAK = {'KI23.5': ['naplok/BEOLVASZTAS/bdb_igehely/csere/ki23_5.tsv'],
          'KI23.7': ['naplok/BEOLVASZTAS/bdb_jel/jel_valtozasok.tsv', 'naplok/BEOLVASZTAS/bdb_jel/csere/ki23_7_kivetelek.tsv'],
          'KI23.4': ['naplok/BEOLVASZTAS/thayer/valtozaslista.tsv']}
HS = 'G1311 G1944 G2671 G5351 G5356 H0056 H0127 H0423 H0779 H2403 H2555 H6093 H6975 H7451 H7843'.split()
# a megjelenített alakra (a lap táblájára, számára) hivatkozó mondatok: a KI23.6 közös megjelenítője érinti
MEGJELENITES = {'HM035', 'IM032', 'IM042', 'IM095'}
APPROVED = 'jóváhagyva (D115 7. pont, a szerkesztő, 2026-12-26: „Elfogadom a 7 javaslatot”)'
VAR = 'szerkesztői jóváhagyásra vár'
KARMEL = ('Az 1Kir 18:24-et a más isten nevének segítségül hívására szóló felszólításért idézi („hívjátok segítségül a ti '
          'istenteknek nevét”), nem Illés ugyanott álló mondatáért, amelyben az Úr nevét hívja. A szótár tagolása így ugyanott '
          'húzza meg a határt, mint a motívum: a név után álló szónál (az Úr neve vagy egy másik isten neve). Az egyik '
          'különbség az, hogy a motívum a Baál nevével álló 1Kir 18:25-26-ot ellenpontként, kimondott kivételként benne tartja; a '
          'másik az, hogy a névmási raggal álló helyeket („nevedet”) nem veszi fel.')
# azonosító -> (régi rész | None = az egész mondat, új rész, állapot)
JAVASLAT = {
    'HM117': ('az az 573, illetve 71 vers, amelyben csak ezek állnak, csoportosan kizárva szerepel',
              'csoportosan kizárva 571, illetve 71 olyan vers szerepel, amelyben csak ezek állnak', APPROVED),
    'IM027': (None, KARMEL, APPROVED),
    'HM110': ('577-ben', '575-ben', VAR),
    'HM072': (None, 'Ezékielnél az erőszak szava mellett a megtelés igéje három tárggyal áll: a föld, amelyet Júda háza betölt '
              'erőszakkal (Ez 8:17), a város, amely tele van erőszakkal (Ez 7:23), és Tírus királyának belseje, amely '
              'kereskedése bősége miatt telt meg erőszakkal (Ez 28:16); az Ez 12:19-ben az ige tövéből képzett főnév áll, és a '
              'föld a lakói erőszaka miatt üresedik ki teljességéből.', VAR),
    'HM025': ('két verse egy mondat:', 'két verse egy ítéletet mond ki:', VAR),
    'HK026': ('amit az ember a földdel tett, azt teszi Isten az emberrel, és a büntetés a bűn formáját követi',
              'minden test megrontotta az útját a földön, és Isten ugyanezzel az igével mondja ki a vesztét; a büntetés a bűn '
              'formáját követi', VAR),
    'HK036': ('A szivárvány-szövetség jeleként Isten megemlékezik, és',
              'A szövetség jele az ív (1Móz 9:13); Isten megemlékezik a szövetségről, és', VAR),
    'HK041': ('Ezékiel láncot készíttet,', 'Isten láncot készíttet Ezékiellel,', VAR),
    'HK060': ('a „hallatszik” ige a Genezis láncában nem áll,', 'a hallás igéje a Genezisben nem áll az erőszak mellett,', VAR),
    'HM103': ('három keresés ellenőrzi.', 'három keresés ellenőrzi; a számok a 2026. november 12-i mérésé.', VAR),
    'IM078': ('három keresés ellenőrzi.', 'három keresés ellenőrzi; a számok a 2026. november 12-i mérésé.', VAR),
    'HM130': ('címzettjei nem zsidók (', 'címzettjei pogány hátterűek (', VAR),
    'HK037': (' nemzetségei, amelyek az átok terhét hordozták, áldást', ' nemzetségei áldást', VAR),
    'HK025': ('a romlás így az egész emberiség tette', 'a romlás így minden test tette', VAR),
    'HK049': ('Mikeás Jeruzsálem gazdagjairól', 'Mikeás a város gazdagjairól', VAR),
    'IM010': ('kiáltásként, kihirdetésként adja', 'kiáltásként adja', VAR),
    'IM033': ('a Baál prófétáinak hívását a kiáltás', 'a másik isten nevének hívását a kiáltás', VAR),
    'IM054': ('szólítja fel a Baál prófétáit, amellyel ő maga az Úr nevét hívja, és a vers maga kimondja a mércét:',
              'szólítja fel a Baál prófétáit (1Kir 18:25), amellyel ő maga az Úr nevét hívja, és a jelenet kimondja a mércét:', VAR),
}
MEGOLD = {'HM103': 'a HM105 és a HM106 számát keltezi (a lap 1.2 táblája ugyanez a mérés); más út: a három keresés újramérése '
                   'az utolsó adatírás után, bővített szólistával, az új versek döntésével',
          'IM078': 'az IM081 számát keltezi, a HM103 mintájára'}


def git_sorok(commit, ut):
    r = subprocess.run(['git', '-C', GY, 'show', '%s:%s' % (commit, ut)], capture_output=True)
    if r.returncode:
        sys.exit('nem olvasható: %s:%s' % (commit, ut))
    return [x for x in r.stdout.decode('utf-8').split('\n') if x.strip() and not x.startswith('#')]


def erintett():
    """{lista: {('B'|'Y', strong, sorszám)}}: mely szótári sorokat írja az előkészített lista."""
    ki = collections.defaultdict(set)
    for lista, utak in LISTAK.items():
        for ut in utak:
            for sor in git_sorok(AGAK[lista], ut)[1:]:
                m = re.search(r'strong=([HG]\d{4})', sor)
                s = re.search(r'sorszam=(\d+)|jelentes_szam=sz(\d+)', sor)
                if m and s:
                    ki[lista].add(('Y' if m[1][0] == 'G' else 'B', m[1], s[1] or s[2]))
    return ki


def konyvek():
    return sorted({v.rsplit(' ', 1)[0] for v in KAR}, key=len, reverse=True)


KAR = {r[0] for r in (x.split('\t') for x in open(os.path.join(GY, 'konkordancia', 'Karoli_1908.tsv'), encoding='utf-8-sig'))}
OSZ_KONYV = {x.split('\t', 1)[0].rsplit(' ', 1)[0]
             for x in open(os.path.join(GY, 'konkordancia', 'TAHOT_kivonat.tsv'), encoding='utf-8-sig')}
KONYV_RX = '|'.join(re.escape(k) for k in konyvek())
HELY_RX = re.compile(r'(?:(%s) )?(?<![\d:])(\d+):(\d+)(?:[-–](\d+)(?::(\d+))?)?' % KONYV_RX)
FOLYT_RX = re.compile(r'\s*,\s*(\d+)(?![\d:])')


def versek(mondat, sajat=None):
    ki, konyv = [], sajat.rsplit(' ', 1)[0] if sajat else None

    def fel(k, f, v):
        x = '%s %s:%s' % (k, f, v)
        if x in KAR and x not in ki and x != 'Jóel 3:5':      # a héber számozás megnevezése, nem Károli-hely
            ki.append(x)
    if sajat:
        m = HELY_RX.match(sajat)
        for v in range(int(m[3]), int(m[4] or m[3]) + 1):
            fel(m[1], m[2], v)
    for m in HELY_RX.finditer(mondat):
        konyv = m[1] or konyv
        if not konyv:
            continue
        a, b = int(m[3]), int(m[4]) if m[4] and not m[5] else int(m[3])
        for v in range(a, b + 1 if b - a < 13 else a + 1):
            fel(konyv, m[2], v)
        veg = m.end()
        while (f := FOLYT_RX.match(mondat, veg)):
            if '%s %s:%s' % (konyv, m[2], f[1]) not in KAR or re.match(r'\s*(vers|hely)', mondat[f.end():]):
                break
            fel(konyv, m[2], f[1])
            veg = f.end()
    return ki


def forrasok(jel, mid, igehelyek, sajat):
    """A külön forrásjel -> [(fájl, kulcs, függés-jel | None)]"""
    fej, _, mut = jel.partition(':')
    sz = lambda v: 'konkordancia/%s_kivonat.tsv' % ('TAHOT' if v.rsplit(' ', 1)[0] in OSZ_KONYV else 'TAGNT')
    if jel == 'TV':
        return [(sz(v), 'Igehely=' + v, None) for v in igehelyek]
    if fej == 'TVM':
        return [(sz(mut), 'Igehely=' + mut, None)]
    if fej == 'KV':
        return [('konkordancia/Karoli_1908.tsv', 'Igehely=' + mut, None)]
    if fej in 'TG' and mut:
        return [('konkordancia/%s_kivonat.tsv' % ('TAHOT' if fej == 'T' else 'TAGNT'), 'Strong-szám=' + mut, None)]
    if jel == 'E':
        return [('adat/elofordulasok.tsv', 'id=' + mid, None)]
    if jel == 'J*':
        return [('adat/jeloltek.tsv', 'id=' + mid, ('J', mid, '*'))]
    if fej == 'J':
        return [('adat/jeloltek.tsv', 'id=%s & igehely=%s' % (mid, mut), ('J', mid, mut))]
    if jel == 'C':
        return [('adat/kapcsolatok.tsv', 'id=' + mid, None)]
    if jel == 'MK':
        return [('adat/motivumok.tsv', 'id=' + mid, None)]
    if fej in 'BY' and mut:
        s, n = mut.split(':')
        return [('adat/%s_szakaszok.tsv' % ('bdb' if fej == 'B' else 'thayer'), 'strong=%s & sorszam=%s' % (s, n), (fej, s, n))]
    if fej in ('BV', 'YV'):
        return [('adat/%s_vers_jelentes.tsv' % ('bdb' if fej == 'BV' else 'thayer'), 'strong=' + mut, (fej, mut, '*'))]
    if jel in ('BVH', 'YVH'):
        return [x for s in HS if (s[0] == 'H') == (jel == 'BVH') for x in forrasok('%s:%s' % (jel[:2], s), mid, [], None)]
    if fej == 'L':
        f, v = mut.split(':', 1)
        return [('konkordancia/LXX_OS/%s.tsv' % f, 'igehely_karoli=' + v, ('L', v, ''))]
    if fej == 'V':
        return [('adat/visszhang_megfelelok.tsv', 'motivum=%s & forras=%s' % (mid, mut), None)]
    if jel == 'SE':
        return [('adat/lexikon_hivatkozasok.tsv', 'strong=H7121 & szotar=SECE_H', None)]
    if fej == 'GNT':
        return [('konkordancia/SBLGNT_apparatus.tsv', 'igehely=' + mut, None)]
    if fej == 'VU':
        return [('konkordancia/Vulgata_Clementina.tsv', 'igehely=' + mut, None)]
    allando = {'SAB': 'sablonok/PaRDeS_gyorsreferencia.md', 'N': 'naplok/F123_teljesseg_HAMART-001.tsv',
               'NI': 'naplok/F194_teljesseg_ISTENTISZT-001.tsv', 'BL': 'naplok/F123_teljesseg_HAMART-001_blokkok.tsv',
               'HT': 'naplok/F123_teljesseg_HAMART-001.md', 'HH': 'naplok/HATAR_HAMART-001.md',
               'HI': 'naplok/HATAR_ISTENTISZT-001.md', 'A': 'adat/szoto/karoli_szotari_alak.tsv'}
    if jel in allando:
        return [(allando[jel], '*', ('BL', '', '') if jel == 'BL' else None)]
    sys.exit('ismeretlen forrásjel: %r' % jel)


def fuggesek(jelek, er, ki167, versm, azon):
    """[(lista, hatás)] egy állítás forrássoraira."""
    ki = {}
    for j in jelek:
        if j is None:
            continue
        f, s, n = j
        if f in ('B', 'Y'):
            for lista in ('KI23.4', 'KI23.5', 'KI23.7'):
                if (f, s, n) in er[lista]:
                    ki[lista] = 'a forrássor szövege változik; a tervezett csere az idézett részt tartalmilag nem érinti'
            ki['KI24.2'] = 'a lista még nincs kész; a szó a két cikk szava'
        elif f in ('BV', 'YV'):
            for lista in ('KI23.4', 'KI23.5', 'KI23.7'):
                if any(x[1] == s for x in er[lista]):
                    ki[lista] = 'a versenkénti tábla a szakaszokból újraszámolódik'
            ki['KI24.2'] = 'a lista még nincs kész; a szó a két cikk szava'
        elif f == 'J' and (s, n) in ki167:
            ki['KI16.7'] = 'a döntés indoka változik, a döntés és a szám nem'
        elif f == 'J' and n == '*' or f == 'BL':
            if f == 'BL' or any(x[0] == s for x in ki167):
                ki['KI16.7'] = 'a Károli-háló összesítő sorai cserélődnek; az állítás számát nem érinti'
        elif f == 'L' and s in versm:
            ki['KI23.3'] = 'a vers megfeleltetése az előkészített listában áll'
    if azon in MEGJELENITES:
        ki['KI23.6'] = 'a lapon megjelenített számra vagy táblára hivatkozik'
    return ki


class Gyors(P.Frissesseg):
    """A `proza_allitas.py` hash-e gyorsítva: a kulcs első feltétele szerinti sorcsoporton számol (a nagy táblákon a
    soronkénti teljes átnézés percekig tart). A képlet a szülőé; az egyezést a `--proba` méri."""

    def __init__(self, *a):
        super().__init__(*a)
        self._csoport, self._kesz = {}, {}

    def hash(self, rel, kulcs):
        if (rel, kulcs) not in self._kesz:
            self._kesz[rel, kulcs] = super().hash(rel, kulcs) if kulcs == '*' else self._csoportbol(rel, kulcs)
        return self._kesz[rel, kulcs]

    def _csoportbol(self, rel, kulcs):
        fej, oszlopok, sorok, mezok = self._forras(rel)
        felt = [(oszlopok.index(o), v) for o, _, v in (t.partition('=') for t in kulcs.split(' & '))]
        i = felt[0][0]
        if (rel, i) not in self._csoport:
            cs = self._csoport[rel, i] = collections.defaultdict(list)
            for s, m in zip(sorok, mezok):
                cs[m[i] if i < len(m) else ''].append((s, m))
        jo = [s for s, m in self._csoport[rel, i][felt[0][1]] if all((m[j] if j < len(m) else '') == v for j, v in felt)]
        if not jo:
            raise P.FrissHiba('a forrássor eltűnt (0 talált sor): újra egyeztetendő')
        return hashlib.sha256('\n'.join([fej] + sorted(jo)).encode('utf-8')).hexdigest()


def betolt():
    """[(azonosító, motívum, szakasz, hely, mondat, típus, ítélet, [forrás], indok)]; hiányos vagy fölös ítéletnél megáll."""
    it = {}
    for sor in open(os.path.join(ITT, 'iteletek.txt'), encoding='utf-8'):
        if sor.strip() and not sor.startswith('#'):
            a, t, i, f, indok = sor.rstrip('\n').split('|', 4)
            if a in it:
                sys.exit('ismételt ítélet: ' + a)
            it[a] = (t, i, [x for x in f.split(';') if x], indok)
    egys = EG.mind()
    if {x[0] for x in egys} != set(it):
        sys.exit('az ítéletek és a mondatok nem fedik egymást: %s' % sorted({x[0] for x in egys} ^ set(it)))
    ki = []
    for a, mid, res, hely, mo in egys:
        t, i, jelek, indok = it[a]
        sajat = hely if res == 'kapcsolodas' else None
        vs = versek(mo, sajat)
        forr = [('konkordancia/Karoli_1908.tsv', 'Igehely=' + v, None) for v in vs] if t == 't' else []
        if sajat:
            forr.insert(0, ('adat/elofordulasok.tsv', 'id=%s & igehely=%s' % (mid, sajat), None))
        for j in jelek:
            forr += [x for x in forrasok(j, mid, vs, sajat) if x not in forr]
        ki.append((a, mid, res, hely, mo, t, i, forr, indok))
    return ki


def ir(nev, sorok):
    for s in sorok:
        if any('\t' in x or '\n' in x for x in s) or len(s) != len(sorok[0]):
            sys.exit('%s: hibás sor: %r' % (nev, s))
    with open(os.path.join(ITT, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join('\t'.join(s) for s in sorok) + '\n')


def main():
    er = erintett()
    csere = [x.split('\t') for x in git_sorok(AGAK['KI16.7'], 'naplok/KI16_7_ELOKESZITES/csere.tsv')[1:]]
    ki167 = {(x[1], x[2]) for x in csere} | {('HAMART-001', '1Kir 14:15-16'), ('HAMART-001', '2Kir 17:22-23'),
                                             ('ISTENTISZT-001', '1Móz 41:52')}   # az utóbbi három: pr1355_atvitel.tsv
    versm = {x.split('\t')[0] for x in git_sorok(AGAK['KI23.3'], 'naplok/BEOLVASZTAS/tobbi/versmegf_zar.tsv')[1:]}
    fr = Gyors(GY, os.path.join(GY, 'motivumok'))
    lista = [['azonosito', 'motivum', 'hely', 'sor_vagy_igehely', 'allitas', 'tipus', 'itelet', 'indok', 'forrassor', 'fugg',
              'fugg_hatas']]
    jav = [['azonosito', 'motivum', 'fajl', 'sor_vagy_igehely', 'itelet', 'regi_mondat', 'uj_mondat', 'ok', 'allapot']]
    bem = [['id', 'allitas', 'forrasfajl', 'kulcs']]
    nincs_forras = []
    adatok = betolt()
    if '--proba' in sys.argv[1:]:                    # a gyorsított és az eredeti hash egyezése, minden 40. forrássoron
        eredeti, mind = P.Frissesseg(GY, os.path.join(GY, 'motivumok')), sorted({x[:2] for r in adatok for x in r[7]})
        elter = [x for x in mind[::40] if eredeti.hash(*x) != fr.hash(*x)]
        print('hash-próba: %d forrássorból %d, eltérés: %d' % (len(mind), len(mind[::40]), len(elter)))
    for a, mid, res, hely, mo, t, i, forr, indok in adatok:
        for f, k, _ in forr:
            try:
                fr.hash(f, k)
            except P.FrissHiba as h:
                sys.exit('%s: %s | %s: %s' % (a, f, k, h))
        fu = fuggesek([x[2] for x in forr], er, ki167, versm, a)
        lista.append([a, mid, res, hely, mo, {'t': 'tény', 'k': 'közlés', 'o': 'olvasat'}[t], i, indok,
                      '; '.join('%s [%s]' % (f, k) for f, k, _ in forr) or '–', '; '.join(sorted(fu)) or '–',
                      '; '.join('%s: %s' % x for x in sorted(fu.items())) or '–'])
        if t == 't' and not forr:
            nincs_forras.append(a)
        if res != 'kapcsolodas':
            bem += [[mid, mo, f, k] for f, k, _ in forr]
        if a in JAVASLAT:
            r, u, all_ = JAVASLAT[a]
            if r is not None and mo.count(r) != 1:
                sys.exit('%s: a régi rész nem egyértelmű' % a)
            jav.append([a, mid, 'adat/elofordulasok.tsv (kapcsolodas)' if res == 'kapcsolodas' else 'motivumok/%s.md' % mid, hely,
                        i, mo, u if r is None else mo.replace(r, u), MEGOLD.get(a, indok), all_])
    ir('allitasok.tsv', lista)
    ir('javasolt_mondatok.tsv', jav)
    ir('proza_forras_bemenet.tsv', bem)
    ir('alap_hash.tsv', [['forrasfajl', 'kulcs', 'hash']] + [[f, k, fr.hash(f, k)] for f, k in sorted({x[:2] for r in adatok for x in r[7]})])
    sz = collections.Counter((x[1], x[6]) for x in lista[1:])
    for k in sorted(sz):
        print(k, sz[k])
    print('ítéletenként:', dict(collections.Counter(x[6] for x in lista[1:])), 'összesen', len(lista) - 1)
    print('tény / közlés / olvasat:', dict(collections.Counter(x[5] for x in lista[1:])))
    szotari = [x for x in lista[1:] if re.search(r'KI23|KI24', x[9])]
    print('függ a szótári listától:', len(szotari), '· bármelyik listától:', sum(x[9] != '–' for x in lista[1:]))
    print('listánként:', dict(collections.Counter(y for x in lista[1:] if x[9] != '–' for y in x[9].split('; '))))
    print('javaslat:', dict(collections.Counter((x[4], x[8][:12]) for x in jav[1:])), '· bemenetsor:', len(bem) - 1)
    print('tény forrássor nélkül:', nincs_forras)


if __name__ == '__main__':
    main()
