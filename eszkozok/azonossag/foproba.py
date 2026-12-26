#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A lánc-mód főpróbája valódi adaton, ideiglenes git-klónon (a repót nem írja).

A klónba beírja egy javítótábla sorait, a sorokat kiveszi a táblából, naplót készít, és a teljes `--negy-szam` utat
futtatja: a négy számot a valódi megjelenítőkkel és a minőségőrt (KI22.14). A vak minta ítéletei itt gépi „jo”-k:
a főpróba a bekötést próbálja, a tartalmat nem ítéli meg.

    python eszkozok/azonossag/foproba.py sece                 mind a 107 SECE-javítás (várt: kód 0)
    python eszkozok/azonossag/foproba.py sece --kihagy 40     a 40. sor nincs beírva (várt: kód 1, a hely megnevezve)
    python eszkozok/azonossag/foproba.py sece --minta-nelkul  nincs vak minta (várt: kód 1, a minőségőr bukik)
    python eszkozok/azonossag/foproba.py sece --beolvaszto    a KI23.1 beolvasztója írja az adatot és a naplót; csak a
                                                              két tanúval igazolható sorok (várt: kód 0)
    python eszkozok/azonossag/foproba.py thayer [--strong G0012,G2671]   a Thayer javítósorai, minőségőr nélkül
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import allapot  # noqa: E402
import elemzo  # noqa: E402
import naplo  # noqa: E402
import teszt_azonossag as T  # noqa: E402

FORDITASOK = 'adat/forditasok.tsv'
SECE_JAVITAS = 'adat/sece_javitas.tsv'
HU_JAVITAS = 'adat/szotar_hu_javitas.tsv'


class Masolat:
    def __init__(self, gyoker, lanc, kihagy):
        self.gy, self.lanc, self.kihagy, self.naplosorok = gyoker, lanc, kihagy, []
        self._tablak = {}

    def olvas(self, rel):
        with open(os.path.join(self.gy, rel), encoding='utf-8', newline='') as f:
            return f.read().split('\n')

    def ir(self, rel, sorok):
        with open(os.path.join(self.gy, rel), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(sorok))

    def tabla(self, rel):
        sorok = [x.rstrip('\r').split('\t') for x in self.olvas(rel) if x.strip() and not x.startswith('#')]
        return [dict(zip(sorok[0], r)) for r in sorok[1:]]

    def tabla_gyors(self, rel):
        if rel not in self._tablak:
            self._tablak[rel] = self.tabla(rel)
        return self._tablak[rel]

    def csere(self, rel, kulcs, mezo, cella, p, regi, uj):
        """Naplósor, és a cella új szövege (a kihagyott sornál a régi)."""
        n = len(self.naplosorok) + 1
        self.naplosorok.append(['x-%05d' % n, self.lanc, 'csere', rel, kulcs, mezo, str(p), regi, uj, 'ok', '', 'főpróba',
                                'manual', ''])
        return cella if n == self.kihagy else cella[:p] + uj + cella[p + len(regi):]


def sece(m):
    tablak = {}
    for r in m.tabla(SECE_JAVITAS):
        rel = 'konkordancia/SECE_%s_teljes.tsv' % r['strong'][0]
        sorok = tablak.setdefault(rel, m.olvas(rel))
        i = next(i for i, x in enumerate(sorok) if x.startswith(r['strong'] + '\t'))
        mezok = sorok[i].split('\t')
        k = re.search(r'(?:Hebrew|Greek):', mezok[2]).end()
        t = re.search(r'(?<=[ ,])%s(?=\s*,|\s+Derivation)' % re.escape(r['forras_alak']), mezok[2][k:])
        mezok[2] = m.csere(rel, 'Strong_padded=' + r['strong'], 'Teljes_szocikk', mezok[2], k + t.start(),
                           r['forras_alak'], r['javitott_alak'])
        sorok[i] = '\t'.join(mezok)
    for rel, sorok in tablak.items():
        m.ir(rel, sorok)
    m.ir(SECE_JAVITAS, [x for x in m.olvas(SECE_JAVITAS) if x.startswith(('#', 'strong\t'))] + [''])


def thayer(m, strongok):
    sorok = m.olvas(FORDITASOK)
    fej = next(x for x in sorok if not x.startswith('#')).rstrip('\r').split('\t')
    c = fej.index('forditas_hu')
    index = {}
    for i, x in enumerate(sorok):
        mezok = x.split('\t')
        if mezok[0] == 'Thayer':
            index.setdefault((mezok[1], mezok[3]), i)
    if not any(r['szotar'] == 'Thayer' and r['tetel'] not in ('F241-T5', 'F241-D20') for r in m.tabla(HU_JAVITAS)):
        raise SystemExit('a B78 Thayer-sorai a forrásszövegbe olvadtak (napló: naplok/BEOLVASZTAS/thayer/naplo.tsv); '
                         'a thayer ág nem fut')
    kesz = set()
    for r in m.tabla(HU_JAVITAS):
        if r['szotar'] != 'Thayer' or (strongok and r['strong'] not in strongok):
            continue
        i = index[(r['strong'], r['kulcs'])]
        mezok = sorok[i].rstrip('\r').split('\t')
        p = mezok[c].find(r['hibas_alak'])
        if p < 0:
            print('a hibás alak már nem áll a cellában, kimarad: %s %s' % (r['strong'], r['kulcs']))
            continue
        kulcs = 'szotar=Thayer|strong=%s|jelentes_szam=%s|mezo=forditas_hu' % (r['strong'], r['kulcs'])
        mezok[c] = m.csere(FORDITASOK, kulcs, 'forditas_hu', mezok[c], p, r['hibas_alak'], r['javitott_alak'])
        sorok[i] = '\t'.join(mezok)
        kesz.add((r['strong'], r['kulcs'], r['hibas_alak']))
    m.ir(FORDITASOK, sorok)
    m.ir(HU_JAVITAS, [x for x in m.olvas(HU_JAVITAS) if tuple(x.split('\t')[1:4]) not in kesz])


KLON = ('adat', 'konkordancia', 'eszkozok', 'naplok/MINOSEG_meres', 'naplok/BEOLVASZTAS')
GEPI_ITELO = 'foproba-gepi-itelo'


def klon(cel):
    """A HEAD ritkított, megosztott klónja; a munkafa mérő-kódját a hívó a REPO-ból futtatja."""
    def git(*a, cwd=None):
        subprocess.run(['git', '-c', 'core.longpaths=true'] + list(a), cwd=cwd, check=True, capture_output=True)
    git('clone', '-q', '--shared', '--no-checkout', '-c', 'core.autocrlf=true', allapot.REPO, cel)
    git('sparse-checkout', 'set', *KLON, cwd=cel)
    git('checkout', '-q', '--detach', allapot.teljes_sha('HEAD'), cwd=cel)


def futtat(m, *a):
    r = subprocess.run([sys.executable] + list(a), capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    ki = (r.stdout + r.stderr).decode('utf-8', 'replace').rstrip()
    print(ki[-1500:])
    return r.returncode


def eszkoz(*nev):
    return os.path.join(allapot.REPO, 'eszkozok', *nev)


def beolvasztoval(m, sha):
    """A SECE-javítások a KI23.1 beolvasztóján át: tanú a Macula és a TAHOT ugyanazon verse. Visszaad: a beírt sorok."""
    macula, tahot = {}, {}
    # a Macula görög Strongja csak a javítósegéden át olvasható (`ellenoriz.py` 44. szabály)
    sys.path.insert(0, eszkoz())
    import lxx_strong_javitas as LXJ
    for r, gorog, _javitva in LXJ.macula_tokenek(os.path.join(m.gy, 'konkordancia'), LXJ.javitasok(m.gy)):
        if gorog and r.get('karoli'):
            macula.setdefault((gorog.lstrip('G').zfill(4), elemzo.normalizal(r['lemma'])), []).append(r['karoli'])
    for r in m.tabla('konkordancia/TAHOT_kivonat.tsv'):
        tahot.setdefault(r['Igehely'], set()).add(elemzo.normalizal(r['Szótő']))
    ki, sorok = [], []
    for r in m.tabla(SECE_JAVITAS):
        alak = elemzo.normalizal(r['javitott_alak'])
        vers = next((v for v in macula.get((r['strong'][1:], alak), ()) if alak in tahot.get(v, ())), None)
        if not r['strong'].startswith('G') or not vers:
            continue
        rel = 'konkordancia/SECE_G_teljes.tsv'
        cella = next(x['Teljes_szocikk'] for x in m.tabla_gyors(rel) if x['Strong_padded'] == r['strong'])
        k = re.search(r'(?:Hebrew|Greek):', cella).end()
        t = re.search(r'(?<=[ ,])%s(?=\s*,|\s+Derivation)' % re.escape(r['forras_alak']), cella[k:])
        helyek = [x.start() for x in re.finditer('(?=%s)' % re.escape(r['forras_alak']), cella)]
        tanuk = ' ;; '.join('%s::%s::igazol::%s' % (n, vers, r['javitott_alak']) for n in ('MACULA_HEBER', 'TAHOT'))
        sorok.append([rel, 'Strong_padded=' + r['strong'], 'Teljes_szocikk',
                      '%d/%d' % (helyek.index(k + t.start()) + 1, len(helyek)), r['forras_alak'], r['javitott_alak'],
                      'SECE-HEBER-BETUCSERE', tanuk, 'főpróba', 'manual'])
        ki.append((r['strong'], r['forras_alak']))
    ut = os.path.join(m.gy, '..', 'csere.tsv')
    with open(ut, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join('\t'.join(x) for x in [['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk',
                                                  'indok', 'proveniencia']] + sorok) + '\n')
    kod = futtat(m, eszkoz('beolvaszto', 'beolvaszt.py'), 'beolvaszt', ut, '--lanc', m.lanc, '--alap', sha, '--ir',
                 '--gyoker', m.gy)
    if kod:
        raise SystemExit('a beolvasztó kódja: %d' % kod)
    m.ir(SECE_JAVITAS, [x for x in m.olvas(SECE_JAVITAS) if tuple(x.split('\t')[:2]) not in set(ki)])
    return ki


def kiegeszito(m, kivett):
    """A minőségőrnek: a javítótáblából kivett sorok a lánc kiegészítő naplójában."""
    with open(os.path.join(m.gy, naplo.NAPLO_MAPPA, m.lanc, 'kiegeszito.tsv'), 'w', encoding='utf-8', newline='') as f:
        f.write('fajl\tkulcs\tindok\tiro\n')
        f.write(''.join('%s\t%s|%s\ta javítás az adatba került\tfoproba\n' % ((SECE_JAVITAS,) + x) for x in kivett))


def vak_minta(m):
    futtat(m, eszkoz('minoseg', 'minoseg.py'), 'minta', '--lanc', m.lanc, '--iro', 'foproba', '--gyoker', m.gy)
    rel = 'naplok/MINOSEG_meres/vak_%s.tsv' % m.lanc
    sorok = m.olvas(rel)
    fej = sorok[0].split('\t')
    for i, x in enumerate(sorok[1:], 1):
        if x:
            mezok = x.split('\t')
            mezok[fej.index('itelet')], mezok[fej.index('itelo')] = 'jo', GEPI_ITELO
            sorok[i] = '\t'.join(mezok)
    m.ir(rel, sorok)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('lanc', choices=('sece', 'thayer'))
    p.add_argument('--kihagy', type=int, default=0, metavar='N')
    p.add_argument('--strong', default='', metavar='LISTA')
    p.add_argument('--minta-nelkul', action='store_true')
    p.add_argument('--beolvaszto', action='store_true')
    a = p.parse_args()
    sha = allapot.teljes_sha(T.ALAP_ALLAPOT)
    with tempfile.TemporaryDirectory(prefix='azonossag_foproba_', ignore_cleanup_errors=True) as d:
        gyoker = os.path.join(d, 'fa')
        klon(gyoker)
        m = Masolat(gyoker, a.lanc, a.kihagy)
        mappa = os.path.join(gyoker, naplo.NAPLO_MAPPA, a.lanc)
        os.makedirs(mappa, exist_ok=True)
        kivett = [(r['strong'], r['forras_alak']) for r in m.tabla(SECE_JAVITAS)]
        if a.lanc == 'thayer':
            thayer(m, set(filter(None, a.strong.split(','))))
        elif a.beolvaszto:
            kivett = beolvasztoval(m, sha)
        else:
            sece(m)
        if not a.beolvaszto:
            with open(os.path.join(mappa, 'naplo.tsv'), 'w', encoding='utf-8', newline='') as f:
                f.write('%s | lanc=%s | alap=%s\n%s\n' % (naplo.NAPLO_CIM, a.lanc, sha,
                                                          '\t'.join(naplo.NAPLO_OSZLOPOK)))
                f.write(''.join('\t'.join(s) + '\n' for s in m.naplosorok))
        print('%s: %d csere, kihagyva: %s' % (a.lanc, len(kivett) if a.beolvaszto else len(m.naplosorok),
                                              a.kihagy or '-'))
        minoseg = None
        if a.lanc == 'sece':
            kiegeszito(m, kivett)
            if not a.minta_nelkul:
                vak_minta(m)
        else:
            minoseg = lambda _l: (True, 'minőségőr: a Thayer-főpróbában nem fut')  # noqa: E731
        kod = T.negy_szam(a.lanc, None, gyoker, None, minoseg)
        print('kód: %d' % kod)
    return kod


if __name__ == '__main__':
    sys.exit(main())
