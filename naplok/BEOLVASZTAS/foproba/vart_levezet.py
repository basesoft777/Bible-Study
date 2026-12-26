#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vart_levezet.py — a KI23.7 után elavult várt értékek új alakja a CSERELISTÁBÓL, nem a tesztek kimenetéből (F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/vart_levezet.py --elott <commit> [--gyoker .] [--ki VART_ERTEKEK.tsv]

`--elott`: a főpróba commitja a jellista beírása ELŐTT (a C, az átváltás, a kivételek és a H0423 után).
Menet tételenként: (1) a cella szövege az `--elott` commitból; a cseresor `cella_hash`-ének erre kell szólnia; (2) a régi várt alak
a cellában megvan; (3) a lista (`rovidites_jel.tsv`, a C listája és a „[…]” listája) e cellára szóló sorai a fájl sorrendjében, a
`k/n` előfordulással, a listaszövegből végrehajtva, a régi alak helye közben követve; (4) az új várt alak a követett hely szövege;
(5) a jellista végállapota a `rovidites_jel.tsv` utáni cellával egyezik-e: a naplót és a táblát ez a szkript nem olvassa, a mai
táblával való egyezést a teszt méri. A `cseresor` oszlop a helyet ténylegesen érintő listasorok fájlsora.
A H6307 a visszavont „[…]” jel (`csere/h6307_visszavonas.md`), a H3334 a `folt/cimke.patch` címkesora: ezek kézi sorok (`KEZI`)."""
import argparse
import hashlib
import importlib.util
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

B = 'naplok/BEOLVASZTAS/'
LISTA = B + 'bdb_jel/csere/rovidites_jel.tsv'
KIESES = B + 'bdb_jel/csere/kieses_jel.tsv'
RAFE = B + 'bdb_pr/nyitott_rafe.tsv'
SZ, FO, HU = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv', 'adat/bdb_szakasz_hu.tsv'
SEGED = 'eszkozok/teszt_bdb_nyitott_seged.py'
# (nyelv, strong, szakasz, a nyitott_cserek.tsv mai alakja)
NYITOTT = (('angol', 'H3963', '2'), ('magyar', 'H3963', '2'), ('angol', 'H6133', '2'), ('angol', 'H6285', '5'),
           ('magyar', 'H6285', 'teljes'), ('angol', 'H8089', '2'), ('magyar', 'H8089', '2'), ('angol', 'H8611', '2'),
           ('magyar', 'H8611', '2'), ('magyar', 'H3372', 'teljes'), ('magyar', 'H8312', '3'))
# (teszt, eset, tétel, strong, régi várt alak): a `teszt_bdb_zaras.py` rögzített szövegei (naplok/BDB_FORDITAS_*.py)
ZARAS = (('test_lista_alkalmazva', 'SZELLEM H5307 (Ez 11:5)', 'H5307', 'a ׳י Szelleme 11:5'),
         ('test_szellem_tabla_nagybetus_helyei; test_ir_ketszer_futtatva_nem_duplikal', 'SZELLEM_KOVETELT H5307', 'H5307',
          'a ׳י Szelleme 11:5'),
         ('test_szellem_tabla_nagybetus_helyei; test_ir_ketszer_futtatva_nem_duplikal', 'SZELLEM_KOVETELT H3847', 'H3847',
          'az ׳י Szelleme felöltözte Gedeont'),
         ('test_szellem_tabla_nagybetus_helyei; test_ir_ketszer_futtatva_nem_duplikal', 'SZELLEM_KOVETELT H5117', 'H5117',
          'az ׳י Szelleméről 4Móz 11:25-26'),
         ('test_rv_av_kezi_javitasok', 'RV_KEZI H8033', 'H8033',
          'RVm from there [from heaven], (from) the Shepherd (׳י), the Stone (Rock) of Israel,'))
# kézi tételek: nem listasorból, hanem visszavonásból, ill. címkesorból jönnek; a bizonyítékuk a fájl és a sor
KEZI = (
    ('teszt_bont.py: test_a_nyitott_cserek_a_mai_alakkal_allnak; a közös lista: ' + SEGED + ', KI237',
     'angol H6307 3: nyitott_cserek.tsv sora', 'Arabic […]', 'of Arabic geography), see (a nyitott listáról lekerül)',
     'bdb_jel/csere/h6307_visszavonas.md: bdb_pr-28193 visszavonva', '-',
     'hamis „[…]” jel, kiesés nem igazolt (kapitányi döntés, 2026-12-24): a visszavonás a jelet veszi ki, a mondat ép'),
    ('teszt_alaklista_glossza.py: test_nev_szerinti_kivetel_a_regi_kimenet', 'H3334 (BDB7254, Qal/-/-) szakaszcíme',
     'kódbeli kivétel (_PONTCIM_REGI_KIMENET_KIVETEL): szűkös, szorongatott, szorult helyzetben van',
     'ugyanaz a cím az adat/szotar_szakasz_cimke.tsv sorából; a kódbeli tábla üres',
     'bdb_jel/folt/cimke.patch: BDB, H3334, BDB7254, Qal/-/-', '-', 'integrátori döntés 2026-12-14, a kivétel adatba került (F241-KI23.7)'),
)
FEJ = ('teszt', 'tetel', 'regi_vart', 'uj_vart', 'cseresor', 'tanuk', 'indok')


class Allj(Exception):
    pass


def tsv(szoveg):
    ki, fej = [], None
    for i, x in enumerate(szoveg.split('\n'), 1):
        x = x.rstrip('\r')
        if not x or x.startswith('#'):
            continue
        m = x.split('\t')
        if fej is None:
            fej = m
            continue
        ki.append(dict(zip(fej, m), _sor=i))
    return ki


def helyek(t, minta):
    ki, i = [], t.find(minta)
    while i >= 0:
        ki.append(i)
        i = t.find(minta, i + 1)
    return ki


def vegrehajt(cella, sorok, kezd, veg):
    """A listasorok a cellán; a [kezd, veg) hely követve. -> (új cella, új kezd, új vég, [a helyet érintő sorok])."""
    erint = []
    for r in sorok:
        k, n = map(int, r['elofordulas'].split('/'))
        h = helyek(cella, r['regi'])
        if len(h) != n:
            raise Allj('%s:%d: a régi alak %d-szer áll, nem %d-szer' % (r['_lista'], r['_sor'], len(h), n))
        p, q = h[k - 1], h[k - 1] + len(r['regi'])
        d = len(r['uj']) - len(r['regi'])
        if p < veg and kezd < q:                    # átfed: a hely a csere teljes szövegét viszi, ha belül áll
            if not (kezd <= p and q <= veg):
                raise Allj('%s:%d: a csere túlnyúlik a várt alakon' % (r['_lista'], r['_sor']))
            erint.append(r)
            veg += d
        elif q <= kezd:
            kezd, veg = kezd + d, veg + d
        cella = cella[:p] + r['uj'] + cella[q:]
    return cella, kezd, veg, erint


class Fa:
    def __init__(self, gy, elott):
        self.gy, self.elott = gy, elott
        self.sorok = []
        for lista in (LISTA, KIESES):
            for r in tsv(self.fajl(lista)):
                r['_lista'] = lista.rsplit('/', 1)[1]
                self.sorok.append(r)
        self.cellak = {}
        for rel, mezo in ((SZ, 'szoveg'), (FO, 'forditas_hu')):
            for r in tsv(self.regi(rel)):
                if rel == SZ:
                    self.cellak['angol', r['strong'], r['sorszam']] = (r['jel'], r[mezo])
                elif r['szotar'] == 'BDB':
                    self.cellak['magyar', r['strong'], r['jelentes_szam'][2:] if r['jelentes_szam'].startswith('sz') else r['jelentes_szam']] = ('', r[mezo])

    def fajl(self, rel):
        with open(os.path.join(self.gy, *rel.split('/')), encoding='utf-8', newline='') as f:
            return f.read()

    def regi(self, rel):
        r = subprocess.run(['git', '-C', self.gy, 'show', '%s:%s' % (self.elott, rel)], capture_output=True)
        if r.returncode:
            raise Allj(r.stderr.decode('utf-8', 'replace'))
        return r.stdout.decode('utf-8')

    def lista(self, nyelv, strong, szakasz):
        ki = []
        for r in self.sorok:
            k = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
            if k['strong'] != strong:
                continue
            if nyelv == 'angol' and r['tabla'] == SZ and k['sorszam'] == szakasz and r['mezo'] == 'szoveg':
                ki.append(r)
            elif nyelv == 'magyar' and r['tabla'] == FO and k['jelentes_szam'] in (szakasz, 'sz' + szakasz):
                ki.append(r)
        return ki

    def levezet(self, nyelv, strong, szakasz, regi, hanyadik=None):
        """-> [(új alak, az érintő sorok)] a régi alak minden előfordulására (`hanyadik`: csak az egyik)."""
        _jel, cella = self.cellak[nyelv, strong, szakasz]
        sorok = self.lista(nyelv, strong, szakasz)
        elso = [r for r in sorok if r['_lista'] == 'rovidites_jel.tsv']
        h = hashlib.sha1(cella.encode('utf-8')).hexdigest()
        for r in elso:
            if r['cella_hash'] != h:
                raise Allj('%s %s/%s: a listasor cella_hash-e nem az --elott cellájáé' % (nyelv, strong, szakasz))
        ki = []
        hk = helyek(cella, regi)
        if not hk:
            raise Allj('%s %s/%s: a régi várt alak nem áll az --elott cellájában: %s' % (nyelv, strong, szakasz, regi))
        for p in hk if hanyadik is None else [hk[hanyadik]]:
            uj, a, b, er = vegrehajt(cella, sorok, p, p + len(regi))
            ki.append((uj[a:b], er))
        return ki


def forras(er):
    return '; '.join('%s:%d [%s | %s → %s]' % (r['_lista'], r['_sor'], r['kulcs'].replace('|', ', '), r['regi'], r['uj']) for r in er)


def egy(ered, mi):
    ujak = {u for u, _e in ered}
    if len(ujak) != 1:
        raise Allj('%s: több különböző új alak: %s' % (mi, sorted(ujak)))
    return ered[0]


RAFE_JEL = '\u05bf'
RAFE_RX = re.compile(r'\S*\u05bf\S*(?: \S+)?')      # a lista `mai_alak` oszlopának meghatározása (teszt_bdb_egyreteg.py)


def alak_a_helyen(t, i):
    """A rafe-hely alakja és kezdete: a meghatározás szerinti találat, amely az `i` helyen álló rafét fedi."""
    return next(((m.group(0), m.start()) for m in RAFE_RX.finditer(t) if m.start() <= i < m.end()), None)


def rafe_kovet(cella, sorok, i):
    """A `cella` `i` helyén álló rafe a listasorok végrehajtása után. -> (új cella, új hely, [a hely szavait érintő sorok]); az új
    hely None, ha egy listasor a rafét maqqéfre cserélte (a hely javítva)."""
    erint = []
    for r in sorok:
        k, n = map(int, r['elofordulas'].split('/'))
        h = helyek(cella, r['regi'])
        if len(h) != n:
            raise Allj('%s:%d: a régi alak %d-szer áll, nem %d-szer' % (r['_lista'], r['_sor'], len(h), n))
        p, q = h[k - 1], h[k - 1] + len(r['regi'])
        elotte = alak_a_helyen(cella, i)[0]
        if p <= i < q:
            db = r['uj'].count(RAFE_JEL)
            if r['regi'].count(RAFE_JEL) != 1 or db > 1 or not db and '\u05be' not in r['uj']:
                raise Allj('%s:%d: a rafe nem követhető' % (r['_lista'], r['_sor']))
            if not db:
                return None, None, erint + [r]
            i = p + r['uj'].index(RAFE_JEL)
        elif q <= i:
            i += len(r['uj']) - len(r['regi'])
        cella = cella[:p] + r['uj'] + cella[q:]
        if alak_a_helyen(cella, i)[0] != elotte:
            erint.append(r)
    return cella, i, erint


def rafe(fa):
    """A `nyitott_rafe.tsv` sorai a jellista végrehajtása után. A hely a rafe jele, azt követi; az új alak a lista saját
    meghatározása (`RAFE_RX`) szerint a követett helyen áll. A magyar szakasztábla (`…/szakasz_hu`) sora a fordítás ugyanazon
    helyéé. A `regi_megjelenites` az archivált szabály alakja az új `mai_alak`-ra."""
    ut = os.path.join(fa.gy, 'archivum', 'bdb_egyreteg', 'bdb_rovidites.py')
    spec = importlib.util.spec_from_file_location('arch_bdb_rovidites', ut)
    arch = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arch)
    ki = []
    for r in tsv(fa.fajl(RAFE)):
        nyelv, strong, cella, mai = r['nyelv'], r['strong'], r['cella'], r['mai_alak']
        sz = cella.split('/')[0]
        sz = sz[2:] if sz.startswith('sz') else sz
        if nyelv == 'magyar' and (nyelv, strong, sz) not in fa.cellak:
            sz = 'teljes'
        szoveg = fa.cellak[nyelv, strong, sz][1]
        sorok = fa.lista(nyelv, strong, sz)
        ujak, erint, talalt = {}, [], False       # {új alak: {a találat kezdete}}
        for i in [m.start() for m in re.finditer(RAFE_JEL, szoveg)]:
            if (alak_a_helyen(szoveg, i) or ('',))[0] != mai:
                continue
            talalt = True
            t, j, er = rafe_kovet(szoveg, sorok, i)
            erint += [x for x in er if x not in erint]
            if j is not None:
                uj, kezd = alak_a_helyen(t, j)
                if arch.maqqef_javit(uj) != uj:
                    ujak.setdefault(uj, set()).add(kezd)
        if not talalt:                  # a `jel` mezőben vagy annak határán álló hely: a jellista a `jel`-t nem írja
            if sorok:
                print('nem követett (a jel mező határán): %s %s %s: %s' % (nyelv, strong, cella, mai), file=sys.stderr)
            continue
        if list(ujak) != [mai]:
            ki.append((nyelv, strong, cella, mai, [(u, arch.maqqef_javit(u), len(h)) for u, h in ujak.items()], erint, r['_sor']))
    return ki


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--elott', required=True)
    ap.add_argument('--gyoker', default=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
    ap.add_argument('--ki')
    ap.add_argument('--rafe-ir', action='store_true', help='a nyitott_rafe.tsv érintett sorainak átírása')
    a = ap.parse_args(argv)
    fa = Fa(os.path.abspath(a.gyoker), a.elott)
    nyitott = {}
    for r in tsv(fa.fajl(B + 'bdb_pr/nyitott_cserek.tsv')):
        nyitott.setdefault((r['nyelv'], r['strong'], r['szakasz']), []).append(r)
    ki = []
    for k in NYITOTT:
        db = 0
        for r in nyitott[k]:
            if r['mai_alak'] not in fa.cellak[k][1]:
                continue
            uj, er = egy([x for x in fa.levezet(*k, r['mai_alak'])], ' '.join(k))
            if not er:
                continue
            db += 1
            ki.append(('teszt_bont.py: %s; a közös lista: %s, KI237' % ('test_a_nyitott_magyar_cserek_a_mai_alakkal_allnak' if k[0] == 'magyar'
                                                     else 'test_a_nyitott_cserek_a_mai_alakkal_allnak', SEGED),
                       '%s %s %s: nyitott_cserek.tsv %d. sora' % (k + (r['_sor'],)), r['mai_alak'], uj, forras(er),
                       er[0]['tanuk'], '; '.join(sorted({x['indok'] for x in er})) + ' | a hely nyitva marad, csak a jel helye más'))
        if db != 1:
            raise Allj('%s: %d érintett nyitott sor' % (' '.join(k), db))
    for eset, tetel, strong, regi in ZARAS:
        uj, er = egy(fa.levezet('magyar', strong, 'teljes', regi), tetel)
        ki.append(('teszt_bdb_zaras.py: ' + eset, tetel, regi, uj, forras(er), er[0]['tanuk'], '; '.join(sorted({x['indok'] for x in er}))))
    rl = rafe(fa)
    for nyelv, strong, cella, mai, ujak, er, sor in rl:
        uj = ' ¦ '.join(u for u, _r, _db in ujak) or '(a hely javítva, a nyitott listáról lekerül)'
        ki.append(('teszt_bdb_egyreteg.py: test_a_rafe_maqqef_a_szovegben_all', '%s %s %s: nyitott_rafe.tsv %d. sora' % (nyelv, strong, cella, sor),
                   mai, uj, forras(er), er[0]['tanuk'], '; '.join(sorted({x['indok'] for x in er})) + (' | a rafe-hely nyitva marad' if ujak else ' | a cseresor a rafét is maqqéfre írta')))
    h6307 = [t for (ny, st, sz), (_j, t) in fa.cellak.items() if (ny, st, sz) == ('angol', 'H6307', '3')]
    if len(h6307) != 1 or 'Arabic […]' in h6307[0] or 'of Arabic geography), see' not in h6307[0]:
        raise Allj('H6307 sz3: a visszavonás utáni szöveg nem a várt')
    ki += [tuple(x) for x in KEZI]
    szoveg = '\n'.join('\t'.join(x) for x in [FEJ] + ki) + '\n'
    if a.ki:
        with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write('# A KI23.7 után elavult várt értékek | GENERÁLT: naplok/BEOLVASZTAS/foproba/vart_levezet.py; az utolsó két tétel kézi '
                    '(KEZI)\n# proveniencia: scope=a jellista előtti cella, a cseresorok végrehajtásával | forras=%s@%s + %s@%s | ts=2026-12-26\n'
                    % (LISTA, hashlib.sha1(fa.fajl(LISTA).encode('utf-8')).hexdigest()[:12], KIESES,
                       hashlib.sha1(fa.fajl(KIESES).encode('utf-8')).hexdigest()[:12]) + szoveg)
    else:
        sys.stdout.write(szoveg)
    if a.rafe_ir:
        t = fa.fajl(RAFE).split('\n')
        for nyelv, strong, cella, mai, ujak, _er, sor in rl:
            m = t[sor - 1].split('\t')
            if m[:4] != [nyelv, strong, cella, mai]:
                raise Allj('nyitott_rafe %d. sora nem a várt' % sor)
            t[sor - 1] = '\n'.join('\t'.join([nyelv, strong, cella, u, regi, str(db)] + m[6:]) for u, regi, db in ujak) or None
        with open(os.path.join(a.gyoker, *RAFE.split('/')), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(x for x in t if x is not None))
    print('tétel: %d (nyitott csere %d, zárás %d, rafe %d, kézi %d)' % (len(ki), len(NYITOTT), len(ZARAS), len(rl), len(KEZI)), file=sys.stderr)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Allj as e:
        print('ÁLLJ: %s' % e, file=sys.stderr)
        sys.exit(1)
