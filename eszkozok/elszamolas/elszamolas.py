#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI22.11 elszámolás: minden ítélettábla minden ítéletsora pontosan egy osztályba kerül (bevitt / hianyzo /
kimaradt), a KI22.2 mérőjével (eszkozok/azonossag) mért négy rétegen. A jegyzék: tablak.tsv, a megfeleltetés:
profilok.tsv, a korlátok és parancsok: README.md. Adatot nem ír, ítéletet nem bírál felül."""
import argparse
import collections
import functools
import hashlib
import os
import re
import subprocess
import sys
import time
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, os.path.join(REPO, 'eszkozok', 'azonossag'))
import elemzo  # noqa: E402
import itelet  # noqa: E402
import naplo as beolvasztasi_naplo  # noqa: E402
sys.path.append(os.path.join(REPO, 'eszkozok'))      # a végére: az azonosság-modulokat ne árnyékolja
# Név szerint megszűnt segédtábla: tábla -> az utódok útvonalai. Egy helyen áll, a folt-kapuban.
from folt_kapu import MEGSZUNT_TABLAK  # noqa: E402

KI_MAPPA = 'naplok/ELSZAMOLAS_meres'
# a LSJ-cellákat író láncok: a beírt cella régi (`ma`) alakja a naplójukból jön
LSJ_NAPLO_LANCOK = ('lsj', 'lsj_uritett')
RETEGEK = itelet.RETEGEK

OSZTALYOK = ('bevitt', 'hianyzo', 'kimaradt')
# `d62_vak_minta`: a D62 szerint írható, de még nincs bent; `mar_kezelt_nincs_bent`: „már kezelt”, a mérés szerint nincs bent
ALFAJOK = ('nincs_bevive', 'reszben', 'nem_merheto', 'd62_vak_minta', 'mar_kezelt_nincs_bent')
D62_FELTETEL = 'D62 vak minta'
ADATBAN = 'adatban_megjelenites_nem_mert'        # az adatban mérten bent, a cikk / olvasó nincs mérve
BEVITT_ALFAJOK = ('', ADATBAN)
OKKODOK = ('nem_hiba', 'eldontetlen', 'nem_igazolt', 'elvetett_javaslat', 'felulirta', 'ellentmondas',
           'befagyasztott', 'nem_adatjavitas')
# a profil ítéletérték-térképe ezekre képez le; `hiba`, `nem_igazolt`, `vak_mintara`, `mar_kezelt` mérendő, a többi okkód
FAJTAK = ('hiba', 'nem_igazolt', 'vak_mintara', 'nem_hiba', 'eldontetlen', 'elvetett_javaslat', 'ellentmondas',
          'befagyasztott', 'mar_kezelt', 'nem_adatjavitas')
NYITOTT_HIBA = ('hiba', 'nem_igazolt', 'vak_mintara')    # ezeket teheti egy magasabb rangú `ellentmondas` ellentmondássá
AZONOS_VIZSGALT = ('hiba', 'nem_igazolt', 'vak_mintara', 'mar_kezelt')  # ezeknél számít, ha a javaslat a régi érték
BDB_LANCOK = ('bdb_igehely', 'bdb_szorend', 'bdb_betu')
# profilok, ahol a `hiba` a javítás be nem írásának okából jön, nem ítéletből: ott a régi igehely maga dönt (`regi_hely_jo`)
REGI_HELY_VIZSGALT = ('bdb_kihagyott',)
# a Károli-ítéletek bevitele előtti állapot: az itt már az ítélt lemmán álló alak nem hiba és nem bevitt
KAROLI_ELOTTE = '6237b632c^'
KAROLI_TABLA = 'adat/szoto/karoli_szotari_alak.tsv'
DONTO = ('hiba', 'nem_hiba', 'elvetett_javaslat')     # csak döntő későbbi sor ír felül
BESOROLASOK = ('elszamolt', 'kizart', 'szulo', 'nem_gepi')

# --- jelölt fájlok (gépi szabály, README „Jelölt fájlok”) ---
GYOKEREK = ('adat', 'naplok', 'f172')
NEV_SZABALY = re.compile(r'(^|/)kulso_|itelet|ítélet|iteletek|dontes|döntés|kihagyott|(^|/)tanu_meres/|'
                         r'(^|/)kozvetett_tanu_meres/|(^|/)thayer_dontesek/|maradek|maradék', re.I)
OSZLOP_SZABALY = re.compile(r'^(itelet|ítélet|verdikt|dontes|döntés|besorolas|besorolás|helyes|'
                            r'(\w+_)?itelet(_(?!ref)\w+)?|javitas_hu|javasolt_(forras|karoli)_alak)$', re.I)
MD_FEJ = re.compile(r'\|\s*(\**\s*)(ítélet|itelet|verdikt)\b[^|]*\|', re.I)
MD_ELV = re.compile(r'^\s*\|[\s:|-]+\|\s*$')


def git_fajlok(gyoker):
    r = subprocess.run(['git', '-C', gyoker, 'ls-files', '-z', '--'] + list(GYOKEREK), capture_output=True, check=True)
    return sorted(x for x in r.stdout.decode('utf-8').split('\0') if x)


def olvas_szoveg(ut):
    with open(ut, encoding='utf-8-sig', errors='replace', newline='') as f:
        return f.read()


def jelolt(gyoker, rel):
    """Jelölt-e a fájl: név, TSV-nél fejlécoszlop, MD-nél táblafejléc alapján. A saját kimenet nem jelölt."""
    if rel.startswith(KI_MAPPA + '/'):
        return False
    if NEV_SZABALY.search(rel):
        return True
    if rel.endswith('.tsv'):
        for sor in olvas_szoveg(os.path.join(gyoker, rel)).split('\n'):
            sor = sor.rstrip('\r')
            if sor.strip() and not sor.startswith('#'):
                return any(OSZLOP_SZABALY.match(c.strip()) for c in sor.split('\t'))
        return False
    if rel.endswith('.md'):
        t = olvas_szoveg(os.path.join(gyoker, rel)).split('\n')
        return any(MD_FEJ.search(t[i]) and MD_ELV.match(t[i + 1].rstrip('\r')) and t[i + 2].lstrip().startswith('|')
                   for i in range(len(t) - 2))
    return False


def jelolt_fajlok(gyoker, fajlok=None):
    return [f for f in (git_fajlok(gyoker) if fajlok is None else fajlok) if jelolt(gyoker, f)]


# --- beolvasás ---
def tsv_tabla(ut):
    """(fejléc, [(sorszám a fájlban, cellák)]) a `#` és üres sorok nélkül."""
    fej, ki = None, []
    for n, x in enumerate(olvas_szoveg(ut).split('\n'), 1):
        x = x.rstrip('\r')
        if not x.strip() or x.startswith('#'):
            continue
        m = x.split('\t')
        if fej is None:
            fej = [c.strip() for c in m]
            continue
        ki.append((n, m))
    return fej or [], ki


def tsv_dict(ut):
    fej, sorok = tsv_tabla(ut)
    return [dict(zip(fej, m + [''] * (len(fej) - len(m)))) for _n, m in sorok]


def md_tablak(ut):
    """[(fejléc, [(sorszám, cellák)])] a Markdown-táblákra."""
    t = [x.rstrip('\r') for x in olvas_szoveg(ut).split('\n')]

    def cellak(s):
        return [c.strip() for c in re.split(r'(?<!\\)\|', s.strip().strip('|'))]
    ki, i = [], 0
    while i < len(t) - 1:
        if t[i].lstrip().startswith('|') and MD_ELV.match(t[i + 1]):
            fej, j, sorok = cellak(t[i]), i + 2, []
            while j < len(t) and t[j].lstrip().startswith('|'):
                sorok.append((j + 1, cellak(t[j])))
                j += 1
            ki.append((fej, sorok))
            i = j
        else:
            i += 1
    return ki


def jegyzek(ut):
    return tsv_dict(ut)


def profilok(ut):
    ki = {}
    for r in tsv_dict(ut):
        r['terkep'] = dict((p.split(' => ')[0], p.split(' => ')[1]) for p in r['terkep'].split(' || ') if p)
        rossz = sorted(set(r['terkep'].values()) - set(FAJTAK))
        if rossz:
            raise ValueError('profil %s: ismeretlen fajta: %s' % (r['profil'], rossz))
        ki[r['profil']] = r
    return ki


# --- kifejezések ---
def strong_alak(s):
    m = re.fullmatch(r'\s*([HG])0*(\d{1,5})([A-Za-z]?)\s*', s or '')
    return '%s%04d%s' % (m.group(1), int(m.group(2)), m.group(3)) if m else (s or '').strip()


# A segédtábla, amely jogosan állhat csak fejléccel (tábla -> miért). Általános engedmény nincs; 0 bájt itt is hiba.
CSAK_FEJLECES_LEHET = {
    'adat/sece_javitas.tsv': 'a KI23.2 (6b5603f63) a 107 SECE-javítást az adatba írta, a javítóréteg kiürült',
}


def kotelezo_tsv(gyoker, rel):
    """(fejléc, sorok) a kötelező segédtáblából. A hiányzó, az üres és a csak fejléces fájl hiba: a hiány nem nulla sor."""
    ut = os.path.join(gyoker, rel)
    if not os.path.isfile(ut):
        raise FileNotFoundError('hiányzó tábla: %s (%s); a hiány nem nulla sor. Csak a forrásadatba olvasztott tábla '
                                'hiányozhat, név szerint (MEGSZUNT_TABLAK)' % (rel, gyoker))
    fej, sorok = tsv_tabla(ut)
    if not fej:
        raise ValueError('üres tábla, fejléc sincs: %s (%s)' % (rel, gyoker))
    if not sorok and rel not in CSAK_FEJLECES_LEHET:
        raise ValueError('csak fejléces tábla, adatsor nélkül: %s (%s)' % (rel, gyoker))
    return fej, sorok


def kotelezo_dict(gyoker, rel):
    fej, sorok = kotelezo_tsv(gyoker, rel)
    return [dict(zip(fej, m + [''] * (len(fej) - len(m)))) for _n, m in sorok]


class Kornyezet:
    """A segédtáblák a `@` függvényekhez; lustán."""

    def __init__(self, gyoker):
        self.gy = gyoker
        self._m = {}

    def ut(self, rel):
        return os.path.join(self.gy, rel)

    def tabla(self, rel):
        """A tábla sorai (`kotelezo_tsv`). Csak a `MEGSZUNT_TABLAK` eleme hiányozhat, ha minden utódja adatsorral áll."""
        if rel not in self._m:
            if rel in MEGSZUNT_TABLAK and not os.path.isfile(self.ut(rel)):
                for utod in MEGSZUNT_TABLAK[rel]:
                    kotelezo_tsv(self.gy, utod)
                print('JELZÉS: %s megszűnt, 0 sorral számol; a tartalma beolvadt: %s [%s]'
                      % (rel, ', '.join(MEGSZUNT_TABLAK[rel]), self.gy), file=sys.stderr)
                self._m[rel] = []
            else:
                self._m[rel] = kotelezo_dict(self.gy, rel)
        return self._m[rel]

    def index(self, rel, oszlopok, ertek):
        k = (rel, oszlopok, ertek)
        if k not in self._m:
            self._m[k] = {tuple(r.get(o, '') for o in oszlopok): r.get(ertek, '') for r in self.tabla(rel)}
        return self._m[k]

    def karoli_regi(self):
        """{alak: szótári alak} a Károli-ítéletek bevitele előtt (git, KAROLI_ELOTTE)."""
        if 'karoli_regi' not in self._m:
            r = subprocess.run(['git', '-C', REPO, 'show', '%s:%s' % (KAROLI_ELOTTE, KAROLI_TABLA)],
                               capture_output=True, check=True)
            fej, d = None, {}
            for x in r.stdout.decode('utf-8').split('\n'):
                x = x.rstrip('\r')
                if not x.strip() or x.startswith('#'):
                    continue
                m = x.split('\t')
                if fej is None:
                    fej = (m.index('alak'), m.index('szotari_alak'))
                    continue
                d[m[fej[0]]] = m[fej[1]]
            if not d:
                raise ValueError('csak fejléces vagy üres tábla: %s@%s' % (KAROLI_TABLA, KAROLI_ELOTTE))
            self._m['karoli_regi'] = d
        return self._m['karoli_regi']

    def halmaz(self, spec):
        """`fájl#írható_oszlop=ítélet_oszlop,…`: (kulcshalmaz, a sor oszlopai). Az írhatósági listák (D62)."""
        if spec not in self._m:
            rel, parok = spec.split('#')
            parok = [x.split('=') for x in parok.split(',')]
            self._m[spec] = ({tuple(r.get(a, '') for a, _b in parok) for r in self.tabla(rel)},
                             [b for _a, b in parok])
        return self._m[spec]

    def szakaszszovegek(self, rel, strong):
        """{sorszám: szakaszszöveg} egy szócikkre, a `rel` szakasztábla számozásával (a nyers angol és a magyar
        szakaszolás egyes szócikkeknél eltér)."""
        k = ('szakasz', rel)
        if k not in self._m:
            d = collections.defaultdict(dict)
            for r in self.tabla(rel):
                d[strong_alak(r.get('strong', ''))][r.get('sorszam', '')] = r.get('szoveg') or r.get('szoveg_hu') or ''
            self._m[k] = d
        return self._m[k].get(strong, {})

    def sece_javitott(self, strong, ma):
        """A SECE-alak javított (pontozott) alakja: a második kéz, az első kéz, majd a javítótábla szerint."""
        if 'sece' not in self._m:
            d = {}
            for rel, so, mo, jo in (
                    ('adat/sece_javitas.tsv', 'strong', 'forras_alak', 'javitott_alak'),
                    ('naplok/KULSO_CODEX_SECE_itelet_2026-12-16.tsv', 'strong', 'sece_alak', 'javitott_alak'),
                    ('naplok/KULSO_CODEX_SECE_elso_kez_betucsere_itelet_2026-12-15.tsv', 'strong', 'sece_alak',
                     'javitott_alak'),
                    ('naplok/KULSO_SECE_betucsere_masodik_kez_2026-12-16.tsv', 'strong', 'sece_alak',
                     'javitott_alak')):
                for r in self.tabla(rel):
                    if r.get(jo):
                        d[(strong_alak(r[so]), elemzo.normalizal(r[mo]))] = r[jo]
            self._m['sece'] = d
        return self._m['sece'].get((strong, elemzo.normalizal(ma)))

    def _lsj_beiras_elott(self, nyers):
        """A KI23.3 beírása után a nyers cella már a javított: a `ma` alakot adó, beírás előtti cellát a két lánc
        naplójának visszaforgatásával állítja elő (`nyers`: {Strong: cella}, helyben). Napló nélkül nem változtat; a
        cellára nem illő naplósor hiba (a régi alak nem találgatható)."""
        for lanc in LSJ_NAPLO_LANCOK:
            ut = self.ut('naplok/BEOLVASZTAS/%s/naplo.tsv' % lanc)
            if not os.path.isfile(ut):
                continue
            for r in reversed(beolvasztasi_naplo.naplo_olvas(ut, lanc)[1]):
                if (r['tabla'], r['mezo']) != ('konkordancia/LSJ_teljes.tsv', 'Teljes_szocikk'):
                    continue
                st = beolvasztasi_naplo.kulcs_bont(r['kulcs']).get('Strong_padded')
                p, c = int(r['pozicio']), nyers.get(st)
                if c is None or c[p:p + len(r['uj'])] != r['uj'] or (lanc == 'lsj_uritett' and c != r['uj']):
                    raise ValueError('%s: a naplósor nem illik a mai LSJ-cellára: %s (%s)' % (r['azon'], st, self.gy))
                nyers[st] = c[:p] + r['regi'] + c[p + len(r['uj']):]

    def lsj(self, strong):
        """(ma, helyes) töredék az LSJ javítósorából: a régi és az új szöveg első eltérő szavai."""
        if 'lsj' not in self._m:
            fej, sorok = kotelezo_tsv(self.gy, 'konkordancia/LSJ_teljes.tsv')
            i, s = fej.index('Strong_padded'), fej.index('Teljes_szocikk')
            nyers = {}
            for _n, m in sorok:
                nyers.setdefault(m[i], m[s])
            self._lsj_beiras_elott(nyers)
            self._m['lsj'] = (nyers, {r['strong']: r for r in self.tabla('adat/lsj_forras_javitas.tsv')})
        nyers, jav = self._m['lsj']
        r, regi = jav.get(strong), nyers.get(strong)
        if r is None or regi is None:
            return None, None
        uj = (r['jelzes'] + ' ' if r['jelzes'] else '') + r['szoveg']
        a, b = elemzo.normalizal(regi).split(' '), elemzo.normalizal(uj).split(' ')
        p = 0
        while p < min(len(a), len(b)) and a[p] == b[p]:
            p += 1
        uj_n = ' '.join(b)
        ma = next((t for t in (' '.join(a[i:i + 6]).strip(' ,;:.') for i in range(p, len(a))) if t and t not in uj_n), '')
        return ma, ' '.join(b[p:p + 4]).strip(' ,;:.') if uj else ''


def kif(expr, sor, ctx, extra=None):
    """A profil kifejezése a sorra. `a | b`: az első nem üres; `a & b`: összefűzés `/`-rel; `oszlop~regex`: az első
    csoport; `oszlop?`: `van` / `nincs`; `=szöveg`: állandó; `@függvény`: segédfüggvény."""
    if not expr:
        return ''
    if ' & ' in expr:
        return '/'.join(kif(e, sor, ctx, extra) or '' for e in expr.split(' & '))
    if ' | ' in expr:
        for e in expr.split(' | '):
            v = kif(e, sor, ctx, extra)
            if v:
                return v
        return ''
    if expr.startswith('='):
        return expr[1:]
    if expr.startswith('@'):
        return fuggveny(expr[1:], sor, ctx, extra) or ''
    if '~' in expr:
        col, rx = expr.split('~', 1)
        m = re.search(rx, sor.get(col, ''))
        return (m.group(1) if m.groups() else m.group(0)).strip() if m else ''
    if expr.endswith('?'):
        return 'van' if sor.get(expr[:-1], '').strip() else 'nincs'
    return sor.get(expr, '').strip()


def fuggveny(nev, sor, ctx, extra):
    extra = extra or {}
    if nev.startswith('egy:'):                       # több javaslat: nincs egyetlen `helyes`
        v = sor.get(nev[4:], '').strip()
        return '' if ';' in v else v
    if nev == 'vers_eltolas':                        # a KJV-megfelelő a Károli-számmal azonos-e
        k, j = sor.get('igehely_karoli', '').rsplit(' ', 1)[-1], sor.get('itelet_kjv', '').strip()
        return 'nincs' if not j else 'azonos' if j == k else 'eltolt'
    if nev == 'ki223':                        # KI22.3: a kulcs összes olvasata együtt
        if sor.get('ok_id') != 'SECE-HEBER-BETUCSERE':
            return 'homonim'                  # a két homonim-sor egyike sem igazolt (JELOLT_ITELET/README.md)
        kezek = [r for r in ctx.tabla('naplok/JELOLT_ITELET/sece_itelet.tsv') if r['kulcs'] == sor['kulcs']]
        if any(r['itelet'] == 'nem_hiba' for r in kezek):
            return 'kez_nem_hiba'
        if any(r['itelet'] != 'hiba' for r in kezek):
            return 'nyitott'
        if len(kezek) < 2 or len({r['javaslat'] for r in kezek}) != 1:
            return 'nincs_egyezes'
        return 'ketszer_hiba'
    if nev == 'hiv_uj':                         # a közvetett hivatkozás-tábla javasolt helye
        return sor.get('csere_jelolt' if sor.get('dontes', '').startswith('gyanús') else 'sefaria_hely', '').strip()
    if nev == 'l12':                            # a betűcsere két tanúja: a vers és a Sefaria oszlopa
        v, f = sor.get('vers', '').strip(), sor.get('sefaria', '').strip()
        if v == 'másik' and f == 'másik':
            return 'ket_tanu'
        if (v, f) in (('másik', 'mai'), ('mai', 'másik')):
            return 'ellentmond'
        if f == 'másik':
            return 'csak_sefaria'
        if v == 'másik':
            return 'csak_vers'
        return 'mai' if 'mai' in (v, f) else 'nyitott'
    if nev == 'atnezes':                        # a glossza-átnézés `javitas_hu` cellája (glossza_forditas.py javit)
        v = sor.get('javitas_hu', '').strip()
        return 'ures' if not v else 'marad' if v in ('=', '=?') else 'javit'
    if nev == 'sece_helyes':
        v = ctx.sece_javitott(extra.get('strong', ''), extra.get('ma', ''))
        if v:
            return v
        for col in ('javitott_alak', 'macula_alak', 'macula', 'masik'):
            if sor.get(col, '').strip():
                return sor[col].split()[0].strip(';,')
        m = re.search(r'~\s*(\S+)', sor.get('sor', ''))
        return m.group(1) if m else ''
    if nev == 'elso_kez':
        d = ctx.index('naplok/KULSO_CODEX_SECE_elso_kez_betucsere_itelet_2026-12-15.tsv', ('strong', 'sece_alak'),
                      'javasolt_itelet')
        return d.get((sor.get('strong', ''), sor.get('sece_alak', '')), 'nincs')
    if nev in ('lsj_ma', 'lsj_helyes'):
        ma, helyes = ctx.lsj(extra.get('strong', ''))
        return (ma if nev == 'lsj_ma' else helyes) or ''
    raise ValueError('ismeretlen profilfüggvény: @%s' % nev)


class Sor:
    __slots__ = ('tabla', 'n', 'cellak', 'profil', 'lanc', 'rang', 'ertek', 'fajta', 'szotar', 'strong', 'ma', 'helyes',
                 'kulcs', 'meres', 'retegek', 'osztaly', 'alfaj', 'indok', 'adat', 'jav', 'elofajta', 'csoport',
                 'szakasz')

    def __init__(self, **kw):
        for k in self.__slots__:
            setattr(self, k, kw.get(k, ''))

    def azon(self):
        return '%s#%s' % (self.tabla, self.n)

    def sorkulcs(self):
        return 'L%s %s' % (self.n, '|'.join(map(str, self.kulcs)) if self.kulcs else '')


def kulcs_norm(v):
    """Igehely: „könyv f:v”; más szöveg normalizálva."""
    c = elemzo.cel_hivatkozas(v) if v else None
    return '%s %d:%d' % c[0] if c else elemzo.normalizal(v)


def kulcs_resz(expr, sor, ctx, extra):
    if expr.startswith('ref:'):
        return kulcs_norm(kif(expr[4:], sor, ctx, extra))
    if expr.startswith('st:'):
        return strong_alak(kif(expr[3:], sor, ctx, extra))
    return elemzo.normalizal(kif(expr, sor, ctx, extra))


def sorok_egy_tablabol(rel, prof, rang, ctx, gyoker):
    """A tábla ítéletsorai `Sor`-ként; hibás sor `maradek` fajtával."""
    ut = os.path.join(gyoker, rel)
    ki = []
    if rel.endswith('.md'):
        need = [c for c in prof['md_oszlopok'].split(',') if c]
        adat = []
        for fej, sorok in md_tablak(ut):
            tiszta = [c.strip('* ') for c in fej]
            if all(c in tiszta for c in need):
                adat += [(n, dict(zip(tiszta, m + [''] * (len(tiszta) - len(m)))), None) for n, m in sorok]
    else:
        fej, sorok = tsv_tabla(ut)
        adat = [(n, dict(zip(fej, m + [''] * (len(fej) - len(m)))),
                 'oszlopszám: %d a %d helyett' % (len(m), len(fej)) if len(m) > len(fej) else None)
                for n, m in sorok]
    join = {}
    if prof['join']:
        frel, par = prof['join'].split('#')
        helyi, tav = par.split('=')
        join = {r[tav]: r for r in ctx.tabla(frel)}
    for n, c, hiba in adat:
        if prof['join']:
            t = join.get(c.get(helyi, ''))
            if t is None:
                hiba = hiba or 'a kapcsolt sor nem található: %s=%r' % (helyi, c.get(helyi))
            else:
                c = dict(t, **c)
        s = Sor(tabla=rel, n=n, cellak=c, profil=prof['profil'], lanc=prof['lanc'], rang=rang,
                meres=prof['meres'], retegek=prof['retegek'] or 'H,H,H,H', csoport=c.get('csoport', ''))
        s.strong = strong_alak(kif(prof['strong'], c, ctx))
        extra = {'strong': s.strong}
        s.ma = kif(prof['ma'], c, ctx, extra)
        extra['ma'] = s.ma
        s.szotar = kif(prof['szotar'], c, ctx, extra)
        s.helyes = kif(prof['helyes'], c, ctx, extra)
        s.ertek = kif(prof['itelet'], c, ctx, extra)
        if hiba:
            s.fajta, s.indok = 'maradek', hiba
        elif prof['befagy'] and c.get(prof['befagy'], '').startswith('[BEFAGYASZTOTT]'):
            s.fajta = 'befagyasztott'
        else:
            t = prof['terkep']
            v = t.get(s.ertek)
            if v is None:
                s.fajta, s.indok = 'maradek', 'ismeretlen ítéletérték: %r' % s.ertek
            else:
                s.fajta = v
        if s.fajta == 'nem_igazolt' and prof.get('irhato'):
            kulcsok, oszlopok = ctx.halmaz(prof['irhato'])
            if tuple(c.get(o, '') for o in oszlopok) in kulcsok:
                s.fajta = 'vak_mintara'
        if s.fajta in AZONOS_VIZSGALT and azonos_a_regivel(s, ctx):
            s.fajta, s.indok = 'nem_hiba', 'a javaslat a javítás előtti érték: nincs mit javítani'
        if s.fajta == 'hiba' and s.profil in REGI_HELY_VIZSGALT and regi_hely_jo(s, ctx):
            s.fajta, s.indok = 'nem_hiba', 'a régi igehely a héber számozásban létezik, és a Strong-szó ott áll'
        if prof.get('szakasz'):
            n = c.get(prof['szakasz'], '').strip()
            s.szakasz = n if n.isdigit() else ''
        if prof['kulcs']:
            resz = [kulcs_resz(e, c, ctx, extra) for e in prof['kulcs'].split(' ; ')]
            s.kulcs = tuple(resz) if all(resz) else ()
        else:
            s.kulcs = ()
        s.elofajta = s.fajta
        ki.append(s)
    return ki


def regi_hely_jo(s, ctx):
    """A `ma` igehely verse a héber (Macula, MT) számozásban létezik, és ott a sor Strong-szava áll: a mai hivatkozás jó."""
    c = elemzo.cel_hivatkozas(s.ma)
    if not c:
        return False
    import bdb_konyv_javit as K
    if 'macula' not in ctx._m:
        ctx._m['macula'] = K.macula_betolt()[1]
    return K.strong_szam(s.strong) in ctx._m['macula'].get(c[0], ())


def azonos_a_regivel(s, ctx):
    """A javaslat a javítás előtti értékkel azonos-e (nem hiba, nem bevitt). A Károli-lemmánál a `ma` az alak, nem a régi
    érték: ott a bevitel előtti tábla a mérce; a `hibas` ítélet `helyes` mezője az elvetett javaslat, az nem számít."""
    if not s.helyes:
        return False
    if s.lanc == 'karoli_lemma':
        return s.ertek != 'hibas' and ctx.karoli_regi().get(s.ma) == s.helyes
    return bool(s.ma) and elemzo.normalizal(s.ma) == elemzo.normalizal(s.helyes)


def osszes_sor(gyoker, jegyzek_sorok, prof, ctx=None):
    ctx = ctx or Kornyezet(gyoker)
    ki = []
    for j in jegyzek_sorok:
        if j['besorolas'] != 'elszamolt':
            continue
        ki += sorok_egy_tablabol(j['fajl'], prof[j['profil']], int(j['rang'] or 0), ctx, gyoker)
    return ki


def ugyanaz_a_hely(s, t):
    """Szakasz és előfordulás szerint: ha mindkét sor megadja, egyeznie kell (a kulcs nem minden láncon tartalmazza)."""
    return all(not (a and b) or a == b for a, b in ((s.szakasz, t.szakasz), (elofordulas(s), elofordulas(t))))


def felulirasok(sorok):
    """Láncon, kulcson és helyen (szakasz, előfordulás) belül: a magasabb rangú döntő sor felülírja az alacsonyabbat; a
    magasabb rangú ellentmondás a nyitott hibát (hiba / nem_igazolt) ellentmondássá teszi."""
    idx = collections.defaultdict(list)
    for s in sorok:
        if s.kulcs and s.fajta != 'maradek':
            idx[(s.lanc, s.kulcs)].append(s)
    for csoport in idx.values():
        for s in csoport:
            magasabb = [t for t in csoport if t.rang > s.rang and ugyanaz_a_hely(s, t)]
            donto = [t for t in magasabb if t.elofajta in DONTO]
            if donto:
                t = max(donto, key=lambda x: (x.rang, x.tabla, -x.n))
                if s.elofajta == 'hiba' and t.elofajta != 'hiba':       # igazolt hibát cáfol: ütközés, nem felülírás
                    s.fajta, s.indok = 'ellentmondas', 'ellentmond: %s (%s)' % (t.azon(), t.elofajta)
                else:
                    s.fajta, s.indok = 'felulirta', 'felülírta: %s (%s)' % (t.azon(), t.elofajta)
                continue
            if s.elofajta in NYITOTT_HIBA:
                ell = [t for t in magasabb if t.elofajta == 'ellentmondas']
                if ell:
                    t = max(ell, key=lambda x: (x.rang, x.tabla, -x.n))
                    s.fajta, s.indok = 'ellentmondas', 'ellentmond: %s' % t.azon()


# --- adatellenőrzések (a mérőn kívüli táblák; csak a tárolt adatot nézik) ---
def adat_karoli_lemma(s, ctx):
    d = ctx.index('adat/szoto/karoli_szotari_alak.tsv', ('alak',), 'szotari_alak')
    van = d.get((s.ma,))
    if van is None:
        return 'H', 'az alak nincs a szótári-alak táblában', None
    if s.cellak.get('_hibas'):
        if van == s.helyes:
            return 'R', 'a hibásnak ítélt szótári alak van a táblában: %s' % van, None
        return 'H', 'a hibásnak ítélt javaslat nincs a táblában (%s)' % van, 'elvetett_javaslat'
    return ('J', 'a tábla szótári alakja: %s' % van, None) if van == s.helyes else \
        ('R', 'a tábla %r, az ítélet szerint %r' % (van, s.helyes), None)


def adat_b81(s, ctx):
    d = ctx.index('adat/sece_homonim_alsor.tsv', ('gorog_strong', 'heber_strong'), 'b15_entry_id')
    k = (s.strong, s.cellak.get('_heber', ''))
    van = d.get(k)
    if van is None:
        return 'R', 'a B81-ben nincs sor a párra', None
    if s.helyes and van != s.helyes:
        return 'R', 'a B81 alsora %s, az ítéleté %s' % (van, s.helyes), None
    return 'J', 'a B81 alsora %s' % van, None


def adat_glossza(s, ctx):
    d = ctx.index('adat/glosszak_heber_hu.tsv', ('strong', 'entry_id'), 'glossza_hu')
    van = d.get((s.strong, s.cellak.get('entry_id', '')))
    if van is None:
        return 'H', 'a glossza sora nincs a táblában', None
    if s.helyes and van == s.helyes:
        return 'J', 'a glossza a javasolt: %s' % van, None
    if van == s.ma:
        return 'R', 'a glossza a hibásnak ítélt: %s' % van, None
    return 'H', 'a glossza se a régi, se a javasolt: %s' % van, None


def lxx_os_parok(ctx):
    """{(lemma, Strong-szám)} a konkordancia/LXX_OS tábláiból."""
    if 'lxx' not in ctx._m:
        d, mappa = set(), ctx.ut('konkordancia/LXX_OS')
        for nev in sorted(os.listdir(mappa)) if os.path.isdir(mappa) else []:
            if nev.endswith('.tsv'):
                fej, sorok = tsv_tabla(os.path.join(mappa, nev))
                if 'lemma' not in fej or 'strong' not in fej:      # összesítő tábla a mappában
                    continue
                i_l, i_s = fej.index('lemma'), fej.index('strong')
                d.update((m[i_l], m[i_s]) for _n, m in sorok if len(m) > max(i_l, i_s))
        ctx._m['lxx'] = d
    return ctx._m['lxx']


def adat_lxx_strong(s, ctx):
    """`lxx_os_hiba`: az LXX_OS ad rossz Strong-számot (N249); a javítás az LXX_OS-ban látszik."""
    d = lxx_os_parok(ctx)
    lemma = s.cellak.get('lxx_os_lemma', '')
    if not d or not lemma:
        return 'H', 'az LXX_OS vagy a lemma nem olvasható', None
    rossz = (lemma, s.ma.lstrip('G').lstrip('0'))
    if rossz in d:
        return 'R', 'az LXX_OS-ban a %s lemma még %s' % (lemma, s.ma), None
    return 'J', 'az LXX_OS-ban a %s lemma már nem %s' % (lemma, s.ma), None


def adat_karoli_vers(s, ctx):
    d = ctx.index('konkordancia/Karoli_versmegfeleltetes.tsv', ('igehely_karoli',), 'igehely_kjv')
    van = d.get((s.ma,))
    if van is None:
        return 'H', 'a Károli-vers nincs a versmegfeleltetésben', None
    return ('J', 'igehely_kjv %s' % van, None) if van == s.helyes else \
        ('R', 'igehely_kjv %s, az ítélet %s' % (van, s.helyes), None)


def _step(ref, ctx):
    m = re.fullmatch(r'\s*(\S+)\s+(\d+):(\d+)(?:-(\d+))?\s*', ref)
    if not m:
        return None
    if 'konyv' not in ctx._m:
        ctx._m['konyv'] = {r['Magyar rövidítés']: r['STEPBible-rövidítés']
                           for r in ctx.tabla('konkordancia/Konyv_normalizalo_tabla.tsv')}
    k = ctx._m['konyv'].get(m.group(1))
    return '%s.%s.%s' % (k, m.group(2), m.group(3)) if k else None


def adat_karoli_xref(s, ctx):
    if 'xref' not in ctx._m:
        ctx._m['xref'] = {(r['igehely'], r['kapcsolodo'].split('-')[0])
                          for r in ctx.tabla('konkordancia/Karoli_KH_javitott.tsv')}
    a, b = _step(s.ma, ctx), _step(s.helyes, ctx)
    if not a or not b:
        return 'H', 'a vershivatkozás nem értelmezhető', None
    if (a, b) in ctx._m['xref']:
        return 'R', 'a hibásnak ítélt kereszthivatkozás a táblában van', None
    return 'J', 'a kereszthivatkozás nincs a táblában', None


def adat_dok(s, ctx):
    """Dokumentum-javítás: a régi mondat eltűnt-e, az új áll-e (`|` elválasztott idézeteknél a szöveg egyben)."""
    ut = ctx.ut(s.strong)          # itt a `strong` mező a fájl útja
    if not os.path.isfile(ut):
        return 'H', 'a dokumentum nincs meg', None
    t = elemzo.normalizal(olvas_szoveg(ut))
    regi, uj = elemzo.normalizal(s.ma), elemzo.normalizal(s.helyes)
    if regi and regi in t and not (uj and regi in uj and uj in t):
        return 'R', 'a régi szöveg még áll', None
    if uj and uj in t:
        return 'J', 'az új szöveg áll', None
    return 'H', 'a régi szöveg nem áll, de a javaslat sem (átírt szakasz)', None


ADAT = {'karoli_lemma': adat_karoli_lemma, 'b81': adat_b81, 'glossza': adat_glossza, 'lxx_strong': adat_lxx_strong,
        'karoli_vers': adat_karoli_vers, 'karoli_xref': adat_karoli_xref, 'dok': adat_dok}


def adat_merj(sorok, ctx):
    for s in sorok:
        if not s.meres.startswith('adat:') or s.fajta not in VIZSGALT:
            continue
        s.cellak = dict(s.cellak, _hibas=s.ertek == 'hibas', _heber=strong_alak(s.cellak.get('heber_strong', '')
                        or (re.findall(r'H\d+', s.cellak.get('sor', '')) or [''])[0]))
        v, ok, felulir = ADAT[s.meres[5:]](s, ctx)
        s.adat = v
        if felulir and s.fajta in NYITOTT_HIBA:
            s.fajta = felulir
        s.indok = s.indok or ('adat: ' + ok)


# --- javítóréteg: benne van-e a javítás a javítótáblában (adat-tény, nem megjelenítő mérés) ---
# ezeknél nézzük az adatot
VIZSGALT = ('hiba', 'nem_igazolt', 'vak_mintara', 'mar_kezelt', 'ellentmondas', 'eldontetlen')
MERT_FAJTA = ('hiba', 'nem_igazolt', 'vak_mintara', 'mar_kezelt')                    # ezeket méri a KI22.2 mérője
# (fájl, régi oszlop, új oszlop, szűrő, (szakaszszám-oszlop, a számozást adó szakasztábla)); None: a tábla nem ad
# összevethető szakaszszámot
_NYERS = ('sorszam', 'adat/bdb_szakaszok.tsv')
JAVITOTABLAK = {
    'BDB': (('adat/szotar_hu_javitas.tsv', 'hibas_alak', 'javitott_alak', ('szotar', 'BDB'), ('kulcs', 'adat/bdb_szakasz_hu.tsv')),
            ('adat/bdb_forras_javitas.tsv', 'forras_alak', 'javitott_alak', ('allapot', 'javitva'), _NYERS),
            ('adat/bdb_igehely_javitas.tsv', 'forras_hivatkozas', 'javitott_hivatkozas', ('allapot', 'javitva'), None)),
    # a Thayer javítórétegei a forrásszövegbe olvadtak (F241-KI23.4): l. `OLVADT_RETEG`
    'Thayer': (),
    'SECE': (('adat/sece_javitas.tsv', 'forras_alak', 'javitott_alak', None, None),),
}
# Javítóréteg, amely már nincs: a javításai a forrásszövegben állnak; a mérés ezt kiírja, nem néma nulla
OLVADT_RETEG = {'Thayer': ('adat/szotar_hu_javitas.tsv és adat/thayer_forras_javitas.tsv',
                           'naplok/BEOLVASZTAS/thayer/naplo.tsv')}
_HEBER = re.compile('[\u05d0-\u05ea]')


def heber_vaz(x):
    """Mássalhangzó-váz szóközökkel (a maqaf szóköz; pontozás, rafe, rövidítésjel nélkül)."""
    d = unicodedata.normalize('NFD', x.replace('\u05be', ' '))
    return ' %s ' % ' '.join(''.join(c for c in d if '\u05d0' <= c <= '\u05ea' or c == ' ').split())


def javitas_egyezik(ma, helyes, regi, uj):
    """A (`regi` -> `uj`) javítósor a `ma` -> `helyes` javítás-e. `helyes` üres: a `ma` eltűnése a javítósorban."""
    if not regi:
        return False
    szavak = elemzo.normalizal(ma).split(' ', 1)          # kettőzött könyvnév-előtag elhagyása („Dan Dan 3:28”)
    if len(szavak) == 2 and helyes and szavak[1] == elemzo.normalizal(helyes) and regi.split()[0] == szavak[0] \
            and uj in ('', szavak[1].split(' ')[0]):
        return True
    if not uj:
        return False
    cel = elemzo.cel_hivatkozas(ma)
    csupasz = re.match(r'^\s*(\d{1,3}):(\d{1,3})(?:\s|$)', ma)
    if cel or csupasz:
        mk, mf, mv = cel[0] if cel else (None, int(csupasz.group(1)), int(csupasz.group(2)))
        regiek = [(h.konyv or h.jelolt, h.fej, h.vers) for h in elemzo.hivatkozasok(regi)]
        ujak = [(h.konyv or h.jelolt, h.fej, h.vers) for h in elemzo.hivatkozasok(uj)]

        def van(lista, k, f, v):
            return any((a, b) == (f, v) and (k is None or x is None or x == k) for x, a, b in lista)
        if not van(regiek, mk, mf, mv) or van(ujak, mk, mf, mv):
            return False
        he = elemzo.cel_hivatkozas(helyes) if helyes else None
        return not helyes or bool(he) and any(van(ujak, *h) for h in he)
    if _HEBER.search(ma):
        a, b = heber_vaz(ma), heber_vaz(regi)
        c = heber_vaz(uj)
        if not a.strip() or a not in b or a in c:
            return False
        return not helyes or heber_vaz(helyes) in c
    a, b = elemzo.normalizal(regi), elemzo.normalizal(uj)
    m, h = elemzo.normalizal(ma), elemzo.normalizal(helyes) if helyes else ''
    if not m:
        return False
    if h and a in m and m.replace(a, b, 1) == h:
        return True
    return m in a and m not in b and (not h or h in b)


@functools.lru_cache(maxsize=100000)
def _vaz_gyors(x):
    return heber_vaz(x)


def szakaszban(ma, szoveg):
    """Áll-e a `ma` (igehely, héber futam vagy szöveg) a szakasz szövegében."""
    cel = elemzo.cel_hivatkozas(ma)
    if cel:
        konyv, fej, vers = cel[0]
        return any((h.fej, h.vers) == (fej, vers) and (h.konyv or h.jelolt) in (konyv, None)
                   for h in elemzo.hivatkozasok(szoveg))
    if _HEBER.search(ma):
        v = _vaz_gyors(ma).strip()
        return bool(v) and v in _vaz_gyors(szoveg)
    return elemzo.normalizal(ma) in elemzo.normalizal(szoveg)


def sor_szakaszai(s, ctx, rel):
    """Az ítéletsor szakasza(i) a `rel` szakasztábla számozásában. Az ítélettábla sorszáma, ha a `ma` ott áll; ha a `ma`
    csak más szakaszban áll (a két szakaszolás eltér), azok, és a sorszám is, ha ott már a `helyes` alak áll; ha a `ma`
    sehol nem áll, a sorszám."""
    szakaszok = ctx.szakaszszovegek(rel, s.strong) if s.szotar == 'BDB' else {}
    sajat = szakaszok.get(s.szakasz, '')
    if not szakaszok or szakaszban(s.ma, sajat):
        return {s.szakasz}
    ki = {n for n, x in szakaszok.items() if szakaszban(s.ma, x)}
    if not ki or (s.helyes and szakaszban(s.helyes, sajat)):
        ki.add(s.szakasz)
    return ki


ZARO_JEL = ' ,;.:!?)]\u05c3'                      # a futam végén álló írásjel: a javítósor ettől eltekintve azonos


def zaro_nelkul(x):
    return elemzo.normalizal(x).rstrip(ZARO_JEL)


def marad_helyek(ctx):
    """(nyitott, ketseges) a `bdb_forras_javitas`-ból. Nyitott: {(Strong, szakasz, alak, előfordulás)} azok a
    `jelolt_marad` helyek, amelyekre ugyanabban a szakaszban és előfordulásban nincs a záró írásjeltől eltekintve azonos
    alakú `javitva` sor. Ha a futam a szakaszban több előfordulásban is nyitott sort kap, és nem mindegyikhez van
    `javitva` pár, a megfeleltetés kétséges: nem döntjük el, a helyek nyitottak maradnak; `ketseges` azok, amelyeknek
    párjuk volna."""
    if 'marad' not in ctx._m:
        marad, kesz = collections.defaultdict(set), set()
        for r in ctx.tabla('adat/bdb_forras_javitas.tsv'):
            k = (strong_alak(r.get('strong', '')), r.get('sorszam', ''), zaro_nelkul(r.get('forras_alak', '')))
            if r.get('allapot') == 'jelolt_marad':
                marad[k].add((r.get('elofordulas', ''), elemzo.normalizal(r.get('forras_alak', ''))))
            elif r.get('allapot') == 'javitva':
                kesz.add(k + (r.get('elofordulas', ''),))
        nyitott, ketseges = set(), set()
        for k, helyek in marad.items():
            elok = {el for el, _alak in helyek}
            tobb = len(elok) > 1 and any(k + (el,) not in kesz for el in elok)
            for el, alak in helyek:
                par = k + (el,) in kesz
                if par and tobb:
                    ketseges.add(k[:2] + (alak, el))
                if tobb or not par:
                    nyitott.update((k[:2] + (alak, el), k[:2] + (alak, '')))
        ctx._m['marad'] = nyitott, ketseges
    return ctx._m['marad']


def elofordulas(s):
    return (s.cellak or {}).get('elofordulas', '').strip()


def nyitott_hely(s, szakasz, ctx):
    """A `bdb_forras_javitas` magát ezt a helyet (Strong, szakasz, alak, előfordulás) nyitottnak jelöli-e
    (`marad_helyek`): ekkor egy azonos alakú `javitva` sor más helyé. Előfordulás nélküli ítéletsor (betűcsere) a
    nyitott sorokból való."""
    return (s.strong, szakasz, elemzo.normalizal(s.ma), elofordulas(s)) in marad_helyek(ctx)[0]


def ketseges_sorok(sorok, ctx):
    """A javítóréteg nélkül maradt sorok, amelyeknél a megfeleltetés kétséges (a futam többször áll a szakaszban)."""
    ketseges = marad_helyek(ctx)[1]
    return [s for s in sorok if s.szotar == 'BDB' and not s.jav and s.fajta != 'felulirta'
            and (s.strong, s.szakasz, elemzo.normalizal(s.ma), elofordulas(s)) in ketseges]


def javitoreteg(s, ctx):
    """A javítótábla neve, amelyben a sor javítása áll; '' ha egyikben sem."""
    if not re.fullmatch(r'[HG]\d{4}', s.strong):
        return ''
    if s.szotar == 'LSJ':
        if 'lsj_jav' not in ctx._m:
            ctx._m['lsj_jav'] = {r['strong'] for r in ctx.tabla('adat/lsj_forras_javitas.tsv')}
        return 'lsj_forras_javitas' if s.strong in ctx._m['lsj_jav'] else ''
    if not s.ma:
        return ''
    if s.szotar in OLVADT_RETEG and ('olvadt', s.szotar) not in ctx._m:
        rel, napl = OLVADT_RETEG[s.szotar]
        print('JELZÉS: a %s %s sorai a forrásszövegbe olvadtak (napló: %s); ebből a rétegből nincs találat'
              % (rel, s.szotar, napl), file=sys.stderr)
        ctx._m[('olvadt', s.szotar)] = True
    megengedett = {}
    for rel, regi, uj, szuro, szakasz in JAVITOTABLAK.get(s.szotar, ()):
        k = ('javidx', rel, s.szotar)
        if k not in ctx._m:
            d = {}
            for r in ctx.tabla(rel):
                if szuro is None or r.get(szuro[0]) == szuro[1]:
                    d.setdefault(strong_alak(r.get('strong', '')), []).append(
                        (r.get(regi, ''), r.get(uj, ''), r.get(szakasz[0], '') if szakasz else ''))
            ctx._m[k] = d
        for a, b, sz in ctx._m[k].get(s.strong, ()):
            if not javitas_egyezik(s.ma, s.helyes, a, b):
                continue
            if s.szakasz and szakasz:                      # a javítósor ugyanarra a szakaszra szóljon
                if szakasz[1] not in megengedett:
                    megengedett[szakasz[1]] = sor_szakaszai(s, ctx, szakasz[1])
                if sz not in megengedett[szakasz[1]]:
                    continue
                if rel.endswith('bdb_forras_javitas.tsv') and nyitott_hely(s, sz, ctx):
                    continue
            return rel.split('/')[-1][:-4]
    return ''


def javitoreteg_merj(sorok, ctx):
    memoizal()
    for s in sorok:
        if s.fajta in VIZSGALT and s.meres == 'negyreteg':
            s.jav = javitoreteg(s, ctx)


# --- négyréteg-mérés (a KI22.2 mérője) ---
def memoizal():
    """A mérő elemzőjének tiszta függvényeit gyorsítótárazza (ugyanaz a függvény, ugyanaz az eredmény)."""
    if not getattr(elemzo, '_memo', False):
        elemzo.normalizal = functools.lru_cache(maxsize=20000)(elemzo.normalizal)
        elemzo.hivatkozasok = functools.lru_cache(maxsize=20000)(elemzo.hivatkozasok)
        elemzo._memo = True


def merheto(s):
    return s.meres == 'negyreteg' and s.fajta in MERT_FAJTA


def hely_vagy_ok(s):
    """(Hely, None) vagy (None, ok)."""
    if not re.fullmatch(r'[HG]\d{4}', s.strong):
        return None, 'nincs Strong-szám'
    if not s.ma:
        return None, 'a tábla nem ad `ma` alakot'
    helyes = s.helyes
    try:
        if elemzo.cel_hivatkozas(s.ma):
            if not helyes:
                return None, 'a tábla nem ad egyetlen `helyes` hivatkozást'
            return itelet.Hely(s.szotar, s.strong, s.ma, helyes), None
        if elemzo.cel_hivatkozas(helyes) and s.szotar == 'BDB' and re.match(r'\s*\d+:\d+', s.ma):
            return None, 'a `ma` nem teljes (könyv nélküli) hivatkozás'
        if not helyes and s.szotar != 'LSJ':
            return None, 'a tábla nem ad `helyes` alakot'
        return itelet.Hely(s.szotar, s.strong, s.ma, helyes), None
    except ValueError as e:
        return None, str(e)[:120]


def negyreteg_meres(sorok, allapot_nev='munkafa', adag=400, naplo=None, mert_gyoker=None):
    """{sor-azonosító: ([4 ítélet], indok)} a mérendő sorokra; a mérő a KI22.2 (teszt_azonossag.mero, itelet.ertekel)."""
    import allapot
    import teszt_azonossag as TA
    memoizal()
    helyek, ki = [], {}
    for s in sorok:
        if not merheto(s):
            continue
        h, ok = hely_vagy_ok(s)
        if h is None:
            ki[s.azon()] = (['H'] * 4, 'nem mérhető: ' + ok)
        else:
            helyek.append((s, h))
    strongok = sorted({(h.szotar, h.strong) for _s, h in helyek})
    alap_gy = allapot.gyoker(TA.ALAP_ALLAPOT)
    mert_gy = mert_gyoker or allapot.gyoker(allapot_nev)
    azonos = not mert_gyoker and allapot_nev != 'munkafa' \
        and allapot.teljes_sha(allapot_nev) == allapot.teljes_sha(TA.ALAP_ALLAPOT)
    for i in range(0, len(strongok), adag):
        t0 = time.time()
        resz = set(strongok[i:i + adag])
        ezek = [(s, h) for s, h in helyek if (h.szotar, h.strong) in resz]
        kert = collections.defaultdict(list)
        for _s, h in ezek:
            kert[(h.szotar, h.strong)] += h.hiv_kulcsok()
        feladat = {'helyek': [{'szotar': k[0], 'strong': k[1], 'hivek': v} for k, v in sorted(kert.items())]}
        alap = TA.mero(alap_gy, feladat)
        mert = alap if azonos else TA.mero(mert_gy, feladat)
        karoli_szo = collections.defaultdict(dict)
        for kulcs, szamok in mert['karoli'].items():
            a, b, c = kulcs.split('|')
            konyv, fv = c.rsplit(' ', 1)
            karoli_szo[(a, b)][(konyv,) + tuple(map(int, fv.split(':')))] = {tuple(map(int, x.split(':')))
                                                                             for x in szamok}
        for s, h in ezek:
            k = '%s|%s' % (h.szotar, h.strong)
            tanu = {}
            for c in h.hiv_kulcsok():
                e = mert['tanu'].get('%s|%s %d:%d' % ((k,) + tuple(c)))
                if e:
                    tanu[c] = e
            it = itelet.ertekel(h, alap['retegek'][k], mert['retegek'][k], tanu, karoli_szo[(h.szotar, h.strong)])
            okok = ['%s: %s' % (n, it[n][1]) for n in RETEGEK
                    if it[n][0] in ('R', 'H') and not (n == 'angol' and s.profil.startswith('thayer_dontes'))]
            okok += ['%s „-”: %s' % (n, it[n][1]) for n in RETEGEK if it[n][0] == '-']
            ki[s.azon()] = ([it[n][0] for n in RETEGEK], '; '.join(okok)[:200])
        if naplo:
            naplo('adag %d/%d (%d szó, %d sor): %.0f s' % (i // adag + 1, (len(strongok) + adag - 1) // adag, len(resz),
                                                          len(ezek), time.time() - t0))
    return ki


# --- osztályozás ---
def rétegből(v):
    """A négy réteg ítéletéből (osztály, alfaj). Sorrend: angol, magyar, cikk, olvasó."""
    lat = [x for x in v if x != '-']
    if not lat:
        return 'hianyzo', 'nem_merheto'
    if 'R' in lat:
        if 'J' in lat:
            return 'hianyzo', 'reszben'
        egyeb = [x for x in v[1:] if x != '-']
        if v[0] == 'R' and egyeb and all(x == 'H' for x in egyeb):      # csak a nyers angol mért: javítórétegben
            return 'hianyzo', 'nem_merheto'                             # bent lehet, de nem látható
        return 'hianyzo', 'nincs_bevive'
    if 'H' in lat:
        adatreteg = [x for x in v[:2] if x != '-']
        if adatreteg and all(x == 'J' for x in adatreteg):              # az adat mérten jó, a megjelenítés nincs mérve
            return 'bevitt', ADATBAN
        return 'hianyzo', 'nem_merheto'
    return 'bevitt', ''


def osztalyoz(fajta, meres, retegek, adat, jav=''):
    """(osztály, alfaj/okkód). Tiszta függvény: a mérés eredményéből és a sor fajtájából."""
    if fajta == 'maradek':
        return 'maradek', ''
    if fajta not in MERT_FAJTA:
        if fajta not in OKKODOK:
            return 'maradek', ''
        return 'kimaradt', fajta
    if meres == 'negyreteg':
        o = rétegből(retegek)
        if jav and o[0] == 'hianyzo' and o[1] != 'reszben':      # a javítás a javítórétegben bent, a nyers adat rossz
            o = 'hianyzo', 'reszben'
    elif meres.startswith('adat:'):
        if adat == 'R':
            o = 'hianyzo', 'nincs_bevive'
        elif adat == 'J':
            o = 'bevitt', '' if meres == 'adat:dok' else ADATBAN     # a dokumentumot egyik réteg sem jeleníti meg
        else:
            o = 'hianyzo', 'nem_merheto'
    else:
        o = 'hianyzo', 'nem_merheto'
    if fajta == 'hiba' or o[0] == 'bevitt' or o == ('hianyzo', 'reszben'):        # bent van: a mérés osztálya
        return o
    if fajta == 'vak_mintara':                       # D62 szerint írható, de nincs bent: bevitelre való
        return 'hianyzo', 'd62_vak_minta'
    if fajta == 'mar_kezelt':                        # „már kezelt”, de a mérés szerint nincs bent
        return 'hianyzo', 'mar_kezelt_nincs_bent'
    return 'kimaradt', fajta                          # nem igazolt, és az adatban sincs: nem hiányzó


def reteg_lista(s, mert):
    """A sor négy rétegértéke: a mérésből, különben a profil alapértékéből (`-` csak ott, ahol a réteg a kód szerint
    az adatot nem jeleníti meg)."""
    if s.fajta not in MERT_FAJTA:
        return ['', '', '', '']
    if s.meres == 'negyreteg':
        return mert[s.azon()][0] if s.azon() in mert else ['H'] * 4
    return s.retegek.split(',')


def rangsorol(sorok, mert):
    for s in sorok:
        v = reteg_lista(s, mert)
        if s.profil.startswith('thayer_dontes') and len(v) == 4 and v[0]:
            v = ['-'] + list(v[1:])            # magyar nyelvű javítás: az angol nyers réteg nem hordozza
            s.indok = '; '.join(x for x in (s.indok, 'angol „-”: magyar nyelvű javítás') if x)
        s.retegek = v
        s.osztaly, s.alfaj = osztalyoz(s.fajta, s.meres, v, s.adat, s.jav)
        if s.jav:
            s.indok = '; '.join(x for x in ('javítótáblában: ' + s.jav, s.indok) if x)
        if s.azon() in mert and mert[s.azon()][1]:
            s.indok = '; '.join(x for x in (s.indok, mert[s.azon()][1]) if x)
        elif s.osztaly == 'hianyzo' and s.meres == 'nincs' and not s.indok:
            s.indok = 'nincs mérő a táblára (nincs (strong, ma, helyes) pár vagy megjelenítő mérő)'


def szamol(gyoker, jegyzek_sorok, prof, mero=None, ctx=None):
    """A teljes elszámolás: beolvasás, felülírás, adatellenőrzés, mérés, osztályozás. `mero(sorok)` adja a
    négyréteg-eredményt; None: a KI22.2 mérője a mai fán."""
    ctx = ctx or Kornyezet(gyoker)
    sorok = osszes_sor(gyoker, jegyzek_sorok, prof, ctx)
    felulirasok(sorok)
    adat_merj(sorok, ctx)
    javitoreteg_merj(sorok, ctx)
    mert = (mero or negyreteg_meres)(sorok)
    rangsorol(sorok, mert)
    return sorok


# --- a gyűjtőág fáján (csak összevetés; a fő szám a mért fáé) ---
def gyujto_fa(ref):
    """A mérőnek kellő fájlok és a naplok/BEOLVASZTAS/ (ott a héber–Károli párosítás igazolt üres sorai) a `ref`
    commitból egy ideiglenes mappába."""
    import io
    import tarfile
    import tempfile
    import fnmatch
    import allapot
    sha = allapot.teljes_sha(ref)
    fajlok = subprocess.run(['git', '-C', REPO, '-c', 'core.quotepath=off', 'ls-tree', '-r', '--name-only', sha],
                            capture_output=True, check=True).stdout.decode('utf-8').split('\n')
    mintak = [m for m in list(allapot.MINTAK) + ['naplok/BEOLVASZTAS']
              if any(f == m or f.startswith(m + '/') or fnmatch.fnmatchcase(f, m) for f in fajlok)]
    d = tempfile.mkdtemp(prefix='elszamolas_gyujto_')
    tar = subprocess.run(['git', '-C', REPO, 'archive', '--format=tar', sha, '--'] + mintak, capture_output=True,
                         check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(tar)) as t:
        t.extractall(d, filter='data')
    return d, sha


def gyujto_meres(sorok, jegyzek_sorok, prof, ref, naplo=None):
    """A BDB-láncok mérendő sorai a `ref` fáján; (sha, [(sor, gyűjtőági osztály, alfaj, rétegek)])."""
    import shutil
    d, sha = gyujto_fa(ref)
    try:
        ctx = Kornyezet(REPO)
        uj = beolvasas(REPO, jegyzek_sorok, prof, ctx)
        uj = [s for s in uj if s.lanc in BDB_LANCOK and s.fajta in MERT_FAJTA]
        gctx = Kornyezet(d)
        javitoreteg_merj(uj, gctx)
        rangsorol(uj, negyreteg_meres(uj, naplo=naplo, mert_gyoker=d))
    finally:
        shutil.rmtree(d, ignore_errors=True)
    fo = {s.azon(): s for s in sorok}
    return sha, [(fo[s.azon()], s) for s in uj]


# --- jegyzék-ellenőrzés ---
def jegyzek_hibak(gyoker, jegyzek_sorok, prof, fajlok=None):
    """A teljesség és a jegyzék belső rendje; üres lista: rendben."""
    hibak = []
    jeloltek = set(jelolt_fajlok(gyoker, fajlok))
    db = collections.Counter(j['fajl'] for j in jegyzek_sorok)
    hibak += ['kétszer a jegyzékben: %s' % f for f, n in db.items() if n > 1]
    hibak += ['nincs besorolva (új jelölt fájl): %s' % f for f in sorted(jeloltek - set(db))]
    hibak += ['a jegyzékben van, de nem jelölt vagy nincs meg: %s' % f for f in sorted(set(db) - jeloltek)]
    elsz = {j['fajl'] for j in jegyzek_sorok if j['besorolas'] == 'elszamolt'}
    for j in jegyzek_sorok:
        f, b = j['fajl'], j['besorolas']
        if b not in BESOROLASOK:
            hibak.append('%s: ismeretlen besorolás: %r' % (f, b))
        elif b == 'elszamolt' and j['profil'] not in prof:
            hibak.append('%s: ismeretlen profil: %r' % (f, j['profil']))
        elif b == 'kizart' and not j['ok'].strip():
            hibak.append('%s: kizárás ok nélkül' % f)
        elif b == 'nem_gepi' and not (j['ok'].strip() and j['iteletsor'].isdigit()):
            hibak.append('%s: nem gépi sor ok és becsült sorszám nélkül' % f)
        elif b == 'szulo':
            cel, _, oszl = j['szulo'].partition('#')
            if cel not in elsz:
                hibak.append('%s: a szülő nem elszámolt tábla: %r' % (f, cel))
            elif oszl and f in jeloltek:
                hibak += szulo_hibak(gyoker, f, cel, oszl)
    return hibak


def szulo_hibak(gyoker, gyerek, szulo, oszlopok):
    """A `szulo` besorolású TSV minden kulcsa megvan-e a szülőben. `oszlopok`: `a,b` vagy `a=c,b` (gyerek=szülő)."""
    parok = [(x.partition('=')[0], x.partition('=')[2] or x.partition('=')[0]) for x in oszlopok.split(',')]
    sz = {tuple(r.get(b, '') for _a, b in parok) for r in tsv_dict(os.path.join(gyoker, szulo))}
    hiany = [r for r in tsv_dict(os.path.join(gyoker, gyerek)) if tuple(r.get(a, '') for a, _b in parok) not in sz]
    return ['%s: %d sora nincs meg a szülőben (%s)' % (gyerek, len(hiany), szulo)] if hiany else []


# --- a tárolt sorok visszaellenőrzése ---
def vesd_ossze(sorok, tarolt):
    """Az újraparszolt táblák (`sorok`: beolvasott, felülírt, `adat_merj` és `javitoreteg_merj` után, négyréteg-mérés
    nélkül) és a tárolt sorok.tsv (`tarolt`: dict-ek) összevetése; hibalista. Minden ítéletsorhoz pontosan egy tárolt sor,
    érvényes osztállyal, maradék 0; az ítélet, az adatérték és a javítóréteg az újraszámolttal, a tárolt osztály a tárolt
    rétegekből újraszámolva egyezzen."""
    hibak = []
    uj = {(s.tabla, cella(s.sorkulcs())): s for s in sorok}
    if len(uj) != len(sorok):
        hibak.append('az újraparszolásban ismétlődő sorkulcs')
    db = collections.Counter((r['tabla'], r['sorkulcs']) for r in tarolt)
    hibak += ['kétszer tárolva: %s %s' % k for k, n in db.items() if n > 1]
    hibak += ['nincs tárolt sor: %s %s' % k for k in sorted(set(uj) - set(db))]
    hibak += ['tárolt sor tábla nélkül: %s %s' % k for k in sorted(set(db) - set(uj))]
    for r in tarolt:
        s = uj.get((r['tabla'], r['sorkulcs']))
        if s is None:
            continue
        hol = '%s %s' % (r['tabla'], r['sorkulcs'])
        ervenyes = {'bevitt': BEVITT_ALFAJOK, 'hianyzo': ALFAJOK, 'kimaradt': OKKODOK}
        if r['ok'] not in ervenyes.get(r['osztaly'], ()):
            hibak.append('érvénytelen osztály: %s: %r %r' % (hol, r['osztaly'], r['ok']))
            continue
        if s.fajta == 'maradek':
            hibak.append('maradék: %s: %s' % (hol, s.indok))
            continue
        if (r['strong'], r['ma'], r['helyes']) != (s.strong, cella(s.ma, 200), cella(s.helyes, 200)):
            hibak.append('eltér a strong/ma/helyes: %s' % hol)
        for nev, vart_cella in (('itelet', cella(s.ertek, 80)), ('szotar', s.szotar), ('adat', s.adat),
                                ('javitoreteg', s.jav), ('feltetel', feltetel(s))):
            if r.get(nev, '') != vart_cella:
                hibak.append('eltér a %s: %s: tárolt %r, újraszámolva %r' % (nev, hol, r.get(nev, ''), vart_cella))
        vart = osztalyoz(s.fajta, s.meres, [r[n] for n in RETEGEK], r['adat'], r['javitoreteg'])
        if vart != (r['osztaly'], r['ok']):
            hibak.append('az osztály nem egyezik a tárolt rétegekkel: %s: %r, várt %r' % (hol, (r['osztaly'], r['ok']), vart))
    return hibak


def osszesito_hibak(sorok, jegyzek_sorok, tarolt, ossz):
    """Az osszesito.tsv (`ossz`: cellalisták, fejléccel) a tárolt sorokból teljesen újraszámolva egyezzen."""
    lanc = {(s.tabla, cella(s.sorkulcs())): s.lanc for s in sorok}
    t = [Sor(tabla=r['tabla'], lanc=lanc.get((r['tabla'], r['sorkulcs']), ''), osztaly=r['osztaly'], alfaj=r['ok'],
             retegek=[r[n] for n in RETEGEK], jav=r['javitoreteg'], adat=r['adat']) for r in tarolt]
    ismert = {j['fajl'] for j in jegyzek_sorok if j['besorolas'] == 'elszamolt'}
    vart = osszesito_sorok([s for s in t if s.tabla in ismert], jegyzek_sorok)
    if vart[0] != ossz[0]:
        return ['osszesito: eltérő fejléc']
    a, b = {r[0]: r for r in vart[1:]}, {r[0]: r for r in ossz[1:]}
    hibak = ['osszesito: hiányzó vagy fölös sor: %s' % x for x in sorted(set(a) ^ set(b))]
    for nev in sorted(set(a) & set(b)):
        elter = [ossz[0][i] for i, (x, y) in enumerate(zip(a[nev], b[nev])) if x != y]
        if elter:
            hibak.append('osszesito: %s eltér a sorok.tsv-től: %s' % (nev, ', '.join(elter[:6])))
    return hibak


def bevitt_ujramerese(sorok, tarolt, mero):
    """A négyrétegű mérővel `bevitt`-nek tárolt sorok rétegei újramérve (kevés sor; a hamis `bevitt` itt bukik)."""
    t = {(r['tabla'], r['sorkulcs']): r for r in tarolt}
    ezek = [s for s in sorok if s.meres == 'negyreteg' and merheto(s)
            and t.get((s.tabla, cella(s.sorkulcs())), {}).get('osztaly') == 'bevitt']
    mert = mero(ezek) if ezek else {}
    hibak = []
    for s in ezek:
        v = reteg_lista(s, mert)
        if s.profil.startswith('thayer_dontes') and v[0]:
            v = ['-'] + list(v[1:])
        r = t[(s.tabla, cella(s.sorkulcs()))]
        if list(v) != [r[n] for n in RETEGEK]:
            hibak.append('a `bevitt` sor rétegei újramérve eltérnek: %s %s: tárolt %s, mért %s'
                         % (s.tabla, cella(s.sorkulcs()), ''.join(r[n] for n in RETEGEK), ''.join(v)))
    return hibak


def visszaellenorzes(gyoker, jegyzek_sorok, prof, tarolt, ossz, mero=None):
    """A tárolt kimenet (sorok.tsv, osszesito.tsv) teljes visszaellenőrzése; (újraparszolt sorok, hibalista)."""
    ctx = Kornyezet(gyoker)
    sorok = beolvasas(gyoker, jegyzek_sorok, prof, ctx)
    adat_merj(sorok, ctx)
    javitoreteg_merj(sorok, ctx)
    hibak = vesd_ossze(sorok, tarolt)
    hibak += osszesito_hibak(sorok, jegyzek_sorok, tarolt, ossz)
    hibak += bevitt_ujramerese(sorok, tarolt, mero or negyreteg_meres)
    return sorok, hibak


def reszben_bontas(sorok):
    """(a `részben` sorok közül van J réteg: a javítóréteg elfedi a rossz nyers adatot; nincs J réteg: semelyik mért
    réteg nem jó)."""
    r = [s for s in sorok if s.osztaly == 'hianyzo' and s.alfaj == 'reszben']
    j = sum(1 for s in r if 'J' in s.retegek)
    return j, len(r) - j


def vers_keszlet(gyoker):
    """{(magyar rövidítés, fejezet, vers)}: a héber (Macula, TAHOT), a KJV és a Károli számozás versei együtt."""
    sys.path.insert(0, os.path.join(REPO, 'eszkozok'))
    import bdb_konyv_javit as K
    ki = set()
    for versek in (K.macula_betolt()[0], K.tahot_betolt()[1]):
        ki.update((konyv, c, v) for konyv, fej in versek.items() for c, vs in fej.items() for v in vs)
    for rel, rx in (('konkordancia/KJV_teljes_szoveg.tsv', r'^(\w+)\.(\d+)\.(\d+)\t'),
                    ('konkordancia/Karoli_1908.tsv', r'^(\S+) (\d+):(\d+)\t')):
        for m in re.finditer(rx, olvas_szoveg(os.path.join(gyoker, rel)), re.M):
            ki.add((elemzo.ALAKOK.get(m.group(1), m.group(1)), int(m.group(2)), int(m.group(3))))
    return ki


def nem_letezo_versek(sorok, versek):
    """{(Strong, igehely): sorok} minden lánc BDB-szótárú sorainak azon igehely-kulcsaira, amelyek verse egyik
    számozásban sincs meg."""
    ki = collections.defaultdict(list)
    for s in sorok:
        if s.szotar != 'BDB' or not s.ma:
            continue
        c = elemzo.cel_hivatkozas(s.ma)
        if c and c[0] not in versek:
            ki[(s.strong, '%s %d:%d' % c[0])].append(s)
    return ki


def feltetel(s):
    return D62_FELTETEL if s.fajta == 'vak_mintara' else ''


def beolvasas(gyoker, jegyzek_sorok, prof, ctx=None):
    """Az elszámolt táblák sorai felülírással, mérés nélkül (a teszt és a visszaellenőrzés bemenete)."""
    ctx = ctx or Kornyezet(gyoker)
    sorok = osszes_sor(gyoker, jegyzek_sorok, prof, ctx)
    felulirasok(sorok)
    return sorok


# --- összesítés ---
def kulcs_egyedi(s):
    if s.strong and s.ma and s.meres == 'negyreteg':
        c = elemzo.cel_hivatkozas(s.ma)
        ma = '%s %d:%d' % c[0] if c else elemzo.normalizal(s.ma)
        h = elemzo.cel_hivatkozas(s.helyes) if s.helyes else None
        return (s.szotar, s.strong, ma, '%s %d:%d' % h[0] if h else elemzo.normalizal(s.helyes))
    if s.kulcs:
        return (s.lanc,) + s.kulcs
    return (s.tabla, s.n)


SULY = {'nincs_bevive': 6, 'mar_kezelt_nincs_bent': 5, 'd62_vak_minta': 4, 'reszben': 3, 'nem_merheto': 2, ADATBAN: 1,
        '': 0}


def bent_de_kimaradt(s):
    """Kimaradt sor, amelynek a javítása mégis bent van (javítótáblában vagy az adatban)."""
    return s.osztaly == 'kimaradt' and bool(s.jav or s.adat == 'J')


def egyedi(sorok):
    """{kulcs: (osztály, alfaj, lánc)} a bevitt és hiányzó sorokból; kulcsonként a legrosszabb."""
    ki = {}
    for s in sorok:
        if s.osztaly not in ('bevitt', 'hianyzo'):
            continue
        k = kulcs_egyedi(s)
        if k not in ki or SULY[s.alfaj] > SULY[ki[k][1]]:
            ki[k] = (s.osztaly, s.alfaj, s.lanc)
    return ki


def osszesito_sorok(sorok, jegyzek_sorok):
    """[[cellák]] táblánként és egy ÖSSZESEN sor. `bevitelre` = bevitt + hiányzó (amit egyáltalán be kell vinni)."""
    fej = (['tabla', 'lanc', 'itelet', 'bevitelre', 'bevitt', 'bevitt_teljes', 'bevitt_' + ADATBAN, 'hianyzo']
           + ['hianyzo_' + a for a in ALFAJOK] + ['kimaradt'] + ['kimaradt_' + o for o in OKKODOK]
           + ['kimaradt_de_bent', 'maradek'] + ['%s_%s' % (r, v) for r in RETEGEK for v in ('J', 'R', 'H', 'nincs')])
    cs = collections.OrderedDict()
    for j in jegyzek_sorok:
        if j['besorolas'] == 'elszamolt':
            cs[j['fajl']] = []
    for s in sorok:
        cs[s.tabla].append(s)

    def sor(nev, lanc, ss):
        o = collections.Counter(s.osztaly for s in ss)
        a = collections.Counter((s.osztaly, s.alfaj) for s in ss)
        maradek = len(ss) - o['bevitt'] - o['hianyzo'] - o['kimaradt']
        v = [nev, lanc, len(ss), o['bevitt'] + o['hianyzo'], o['bevitt'], a[('bevitt', '')], a[('bevitt', ADATBAN)],
             o['hianyzo']] + [a[('hianyzo', x)] for x in ALFAJOK]
        v += [o['kimaradt']] + [a[('kimaradt', x)] for x in OKKODOK] + [sum(map(bent_de_kimaradt, ss)), maradek]
        for i in range(4):
            c = collections.Counter(s.retegek[i] for s in ss if s.osztaly in ('bevitt', 'hianyzo'))
            v += [c['J'], c['R'], c['H'], c['-']]
        return [str(x) for x in v]
    ki = [fej]
    for f, ss in cs.items():
        ki.append(sor(f, ss[0].lanc if ss else '', ss))
    ki.append(sor('ÖSSZESEN', '', sorok))
    return ki


SOR_FEJ = ['tabla', 'sorkulcs', 'itelet', 'szotar', 'strong', 'ma', 'helyes', 'osztaly', 'ok', 'angol', 'magyar',
           'cikk', 'olvaso', 'adat', 'javitoreteg', 'feltetel', 'indok']


def cella(x, max_=160):
    x = re.sub(r'[\t\r\n]+', ' ', str(x))
    return x if len(x) <= max_ else x[:max_] + '…'


def sorok_tabla(sorok):
    ki = [SOR_FEJ]
    for s in sorok:
        ki.append([s.tabla, cella(s.sorkulcs()), cella(s.ertek, 80), s.szotar, s.strong, cella(s.ma, 200),
                   cella(s.helyes, 200), s.osztaly, s.alfaj] + list(s.retegek)
                  + [s.adat, s.jav, feltetel(s), cella(s.indok, 220)])
    return ki


def ir_tsv(ut, sorok):
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join('\t'.join(r) + '\n' for r in sorok))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--gyoker', default=REPO)
    p.add_argument('--jegyzek', default=os.path.join(ITT, 'tablak.tsv'))
    p.add_argument('--profilok', default=os.path.join(ITT, 'profilok.tsv'))
    p.add_argument('--ki', help='kimeneti mappa (alap: %s)' % KI_MAPPA)
    p.add_argument('--helyi', metavar='MAPPA', help='a helyi, követetlen fájlok is (csak név és darab kerül a repóba)')
    p.add_argument('--gyujto', metavar='REF', help='a BDB-sorok összevetése egy másik ág fáján (külön kimenet)')
    a = p.parse_args(argv)
    jegy, prof = jegyzek(a.jegyzek), profilok(a.profilok)
    hibak = jegyzek_hibak(a.gyoker, jegy, prof)
    if hibak:
        print('BUKÁS: a jegyzék nem teljes vagy hibás:\n  ' + '\n  '.join(hibak))
        return 1
    ki = a.ki or os.path.join(a.gyoker, KI_MAPPA)
    os.makedirs(ki, exist_ok=True)
    t = time.time()
    ctx = Kornyezet(a.gyoker)
    sorok = szamol(a.gyoker, jegy, prof, mero=lambda ss: negyreteg_meres(ss, naplo=lambda m: print(m, flush=True)),
                   ctx=ctx)
    ir_tsv(os.path.join(ki, 'sorok.tsv'), sorok_tabla(sorok))
    ir_tsv(os.path.join(ki, 'osszesito.tsv'), osszesito_sorok(sorok, jegy))
    if a.helyi:
        import helyi
        helyi.futtat(a.helyi, a.gyoker, jegy, prof, ctx, ki)
    if a.gyujto:
        sha, parok = gyujto_meres(sorok, jegy, prof, a.gyujto, naplo=lambda m: print(m, flush=True))
        elter = [[f.tabla, cella(f.sorkulcs()), f.osztaly, f.alfaj] + list(f.retegek) + [g.osztaly, g.alfaj]
                 + list(g.retegek) for f, g in parok
                 if (f.osztaly, f.alfaj, list(f.retegek)) != (g.osztaly, g.alfaj, list(g.retegek))]
        osztaly = sum(1 for f, g in parok if (f.osztaly, f.alfaj) != (g.osztaly, g.alfaj))
        ir_tsv(os.path.join(ki, 'gyujto.tsv'), [
            ['# gyűjtőág: %s %s; mért sor: %d; eltérő osztályú: %d; eltérő osztályú vagy rétegű: %d'
             % (a.gyujto, sha[:9], len(parok), osztaly, len(elter))],
            ['tabla', 'sorkulcs', 'fo_osztaly', 'fo_ok', 'fo_angol', 'fo_magyar', 'fo_cikk', 'fo_olvaso',
             'gyujto_osztaly', 'gyujto_ok', 'gyujto_angol', 'gyujto_magyar', 'gyujto_cikk', 'gyujto_olvaso']] + elter)
    import proba
    proba.ir(os.path.join(ki, 'proba.tsv'), proba.merj(jegy, prof))
    import jelentes
    jelentes.ir(os.path.join(ki, 'JELENTES.md'), a.gyoker, sorok, jegy, ki)
    o = collections.Counter(s.osztaly for s in sorok)
    print('ítélet %d: bevitt %d, hianyzo %d, kimaradt %d, maradek %d (%.0f s)'
          % (len(sorok), o['bevitt'], o['hianyzo'], o['kimaradt'], o['maradek'], time.time() - t))
    return 1 if o['maradek'] else 0


if __name__ == '__main__':
    sys.path.insert(0, ITT)
    sys.exit(main())
