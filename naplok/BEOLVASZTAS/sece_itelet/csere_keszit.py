#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Csere-TSV a KI22.3 kétszer igazolt SECE-HEBER-BETUCSERE ítéleteiből a közös beolvasztónak (F241 KI23.11).

Bemenet: `naplok/JELOLT_ITELET/sece_itelet.tsv` azon kulcsai, ahol minden kéz sora `hiba`, és a `javaslat` azonos.
Az új alak írásmódját a tanú-token héber Strongjának SECE_H címszava adja; ha az a javaslattal nem egyezik, a sor
kimarad, és a jelentés mindkét alakot megnevezi. Tanúhiányos és kétszer álló elem is kimarad, név szerint.
Adatot nem ír; csak a `--ki` és a `--jelentes` fájlt. A segédfüggvények a `../sece/csere_keszit.py`-ból jönnek.

    python naplok/BEOLVASZTAS/sece_itelet/csere_keszit.py --ki UT.tsv [--jelentes UT.tsv] [--ts ISO]
        [--tovabbi FAJL] [--csak-tovabbi] [--sin]

`--tovabbi`: soronként `strong<TAB>forras_alak<TAB>javitott_alak`. `--sin`: a KI23.2-ben bontott sin/shin-pontos
betűvel bevitt elemek egybeírt kódpontra igazítása, a `sece` napló élő sorainak tanúival.
"""
import argparse
import datetime
import importlib.util
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('sece_csere', os.path.join(ITT, os.pardir, 'sece', 'csere_keszit.py'))
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)
B, LXJ, GYOKER = S.B, S.LXJ, S.GYOKER
KONK = os.path.join(GYOKER, 'konkordancia')

ITELET = 'naplok/JELOLT_ITELET/sece_itelet.tsv'
NAPLO = 'naplok/BEOLVASZTAS/sece/naplo.tsv'
SECE_H = 'konkordancia/SECE_H_teljes.tsv'
OK_ID = 'SECE-HEBER-BETUCSERE'
VART = 40
SIN_STRONGOK = 'G0161 G0163 G0447 G0994 G1282 G2062 G2380 G2896 G2933 G2983 G3727 G4907'.split()
OSZLOPOK = S.OSZLOPOK[:-1] + ['regi_proba', S.OSZLOPOK[-1]]
JEL_OSZLOPOK = ['strong', 'forras_alak', 'javitott_alak', 'uj_alak', 'allapot', 'megjegyzes', 'tanuhely', 'itelet_token',
                'kettozes', 'kozos_versek']


def beolvas_itelet():
    """[{strong, forras_alak, javitott_alak, xml}] a minden kéz szerint egyezően hibás kulcsokra."""
    d = {}
    for r in S.tsv(ITELET):
        if r['ok_id'] == OK_ID:
            d.setdefault((r['kulcs'], r['forras_alak']), []).append(r)
    ki = []
    for (kulcs, forras), v in d.items():
        if all(x['itelet'] == 'hiba' for x in v) and len({x['javaslat'] for x in v}) == 1:
            ki.append({'strong': kulcs.split()[0], 'forras_alak': forras, 'javitott_alak': v[0]['javaslat'],
                       'xml': {x['tanu_hely'] for x in v if x['tanu_hely']}})
    if len(ki) != VART:
        raise SystemExit('HIBA: %d kétszer igazolt kulcs a várt %d helyett' % (len(ki), VART))
    return ki


def beolvas_tovabbi(ut):
    ki = []
    with open(ut, encoding='utf-8-sig', newline='') as f:
        for x in f.read().split('\n'):
            x = x.rstrip('\r')
            if x and not x.startswith('#'):
                m = x.split('\t')
                if len(m) != 3 or not all(m):
                    raise SystemExit('HIBA: a --tovabbi sora nem strong<TAB>forras_alak<TAB>javitott_alak: %r' % x)
                ki.append({'strong': m[0], 'forras_alak': m[1], 'javitott_alak': m[2], 'xml': set()})
    return ki


def elemek(cella):
    m = re.search(r'Hebrew:(.*?)Derivation:', cella)
    return [x.strip() for x in m.group(1).split(',')] if m else []


def cimszo(sece_h, strong):
    """A SECE_H címszava(i) a `[Heb]`/`[Arc]`/`[pn]` jelölő után, vagy ''."""
    m = re.search(r'\[(?:Heb|Arc|pn)\]\s+(.+?)\s+(?:ETCBC|OSHL|TWOT|GK|Greek|Derivation|Strong|KJV)\b', sece_h.get(strong, ''))
    return m.group(1).strip() if m else ''


def mas_strongu(sorok, tokenek):
    """Az ítélet `tanu_hely` tokenjei, ahol a TAHOT ugyanazt a szót (betű és pontozás) más Strong alatt hozza: a token
    a TAHOT Strongjával, a Macula sajátja a `macula_strong` mezőben."""
    ids = set().union(*(r['xml'] for r in sorok))
    jel = [x for x in tokenek if x[0]['xml_id'] in ids and x[0].get('karoli')]
    versek = {v for x in jel for v in x[0]['karoli'].split(';')}
    tahot = {}
    for t in S.tsv(S.TAHOT):
        if t['Igehely'] in versek:
            tahot.setdefault(t['Igehely'], []).append(t)
    ki = []
    for r, g, javitva in jel:
        for v in r['karoli'].split(';'):
            for t in tahot.get(v, ()):
                if t['Strong-szám'] != r['strong'] and S.alap_alak(t['Ragozott alak']) == S.alap_alak(r['szo']):
                    ki.append((dict(r, strong=t['Strong-szám'], macula_strong=r['strong'] or '-'), g, javitva))
    return ki


def parositas(sorok, tokenek):
    """A minta `jeloltek`-je: először az ítélet `tanu_hely` tokenjeivel, a maradékra az összes tokennel."""
    eredeti = LXJ.macula_tokenek
    ids = set().union(*(r['xml'] for r in sorok))
    try:
        LXJ.macula_tokenek = lambda konk, jt: (x for x in tokenek if x[0]['xml_id'] in ids)
        par = S.jeloltek(sorok)
        jo = {k: v for k, v in par.items() if max(v['szintek']) < 2}
        LXJ.macula_tokenek = lambda konk, jt: iter(tokenek)
        maradek = [r for r in sorok if (r['strong'], r['forras_alak']) not in jo]
        if maradek:
            jo.update(S.jeloltek(maradek))
        maradek = [r for r in sorok if (r['strong'], r['forras_alak']) not in jo]
        if maradek:
            mas = mas_strongu(maradek, tokenek)
            LXJ.macula_tokenek = lambda konk, jt: iter(mas)
            jo.update(S.jeloltek(maradek))
    finally:
        LXJ.macula_tokenek = eredeti
    return jo


class Kozos:
    """Azok a versek, ahol a görög szó és a régi héber alak (Macula vagy TAHOT) is áll."""

    def __init__(self, tokenek):
        self.jegyzek = B.Jegyzek.betolt(GYOKER)
        self.lxx = LXJ.lxx_os_index(KONK)[0]
        self.tokenek = tokenek

    def versek(self, g, regi, sajat):
        gs = 'G%04d' % int(g[1:])
        parok = {}
        for r, gg, _j in self.tokenek:
            if gs in gg.split('+'):
                for v in r['karoli'].split(';'):
                    if v:
                        parok.setdefault(v, []).append('%s %s (%s)' % (r['szo'], r['strong'] or '-', r['ref']))
        helyek = set(parok) | {v for v, a in self.lxx.items() if any(s == gs for c in a.values() for s, _l in c)}
        ki = []
        for v in sorted(helyek - set(sajat)):
            t = B.regi_alak_helyen(regi, v, self.jegyzek)
            if t and t[0]:
                ki.append((v, ' + '.join(parok.get(v, [])) or 'nincs Macula-pár'))
        return ki


def ir(ut, fej, adat):
    with open(ut, 'w', encoding='utf-8', newline='') as f:
        f.write(''.join('\t'.join(x) + '\n' for x in [fej] + adat))


def csere_sor(g, elof, regi, uj, tanuk, indok, prov, proba, hash_):
    return [S.SECE, 'Strong_padded=' + g, 'Teljes_szocikk', elof, regi, uj, OK_ID, tanuk, indok, prov, proba, hash_]


def itelet_mod(sorok, ts):
    jt = LXJ.javitasok(GYOKER)
    tokenek = list(LXJ.macula_tokenek(KONK, jt))
    cache, eredeti_tsv = {}, S.tsv
    S.tsv = lambda rel: cache[rel] if rel in cache else cache.setdefault(rel, eredeti_tsv(rel))
    par = parositas(sorok, tokenek)
    cellak = {x['Strong_padded']: x['Teljes_szocikk'] for x in S.tsv(S.SECE)}
    sece_h = {x['Strong_padded']: x['Teljes_szocikk'] for x in S.tsv(SECE_H)}
    token_id = {x[0]['xml_id']: x for x in tokenek}
    kozos = Kozos(tokenek)
    mai, ki, jel = {}, [], []
    for r in sorok:
        g, regi, jav = r['strong'], r['forras_alak'], r['javitott_alak']
        tok = ['%s %s %s gorog=%s' % (i, token_id[i][0]['strong'] or '-', token_id[i][0]['szo'], token_id[i][1] or '-')
               for i in sorted(r['xml']) if i in token_id]
        sor = dict.fromkeys(JEL_OSZLOPOK, '')
        sor.update(strong=g, forras_alak=regi, javitott_alak=jav, itelet_token=' | '.join(tok), allapot='csere')
        jel.append(sor)
        cella = mai.get(g, cellak[g])
        darab = len(S.elem_pozicio(cella, regi))
        if darab != 1:
            sor.update(allapot='ketszer_allo' if darab else 'nincs_elem', megjegyzes='%d listaelem' % darab)
            continue
        p = par.get((g, regi))
        if not p:
            sor['allapot'] = 'nincs_ket_tanu'
            continue
        m, t = p['m'], p['t']
        mstrong = m.get('macula_strong', m['strong'])
        if 'macula_strong' in m:
            sor['megjegyzes'] = 'Macula %s, TAHOT %s ugyanarra a szóra' % (mstrong, m['strong'])
        sor['tanuhely'] = '%s %s %s; TAHOT %s %s' % (m['ref'], mstrong, m['szo'], p['tvers'], t['Ragozott alak'])
        if max(p['szintek']) == 2 and g not in S.MASSALHANGZOS:
            sor.update(allapot='nincs_ket_tanu', megjegyzes='a tanúszó csak mássalhangzóban egyezik')
            continue
        h = m['strong'] if m['strong'].startswith('H') else 'H' + m['strong']
        h = 'H%04d' % int(re.sub(r'\D', '', h))
        cim = cimszo(sece_h, h)
        cim = next((c.strip() for c in cim.split(',') if B._heber_szavak(c) == B._heber_szavak(jav)), None) or cim
        if not cim or B._heber_szavak(cim) != B._heber_szavak(jav):
            sor.update(allapot='irasmod_elter', megjegyzes='javaslat %s / SECE_H %s címszó: %s' % (jav, h, cim or '-'))
            continue
        uj = sor['uj_alak'] = cim
        kettoz = [e for e in elemek(cella) if B._heber_szavak(e) == B._heber_szavak(uj)]
        if kettoz:
            sor['kettozes'] = 'az új alak már áll a listán: ' + ', '.join(kettoz)
        hely = S.elem_pozicio(cella, regi)[0]
        elof = B.elofordulasok(cella, regi)
        tanuk = [('MACULA_HEBER', p['mvers'], p['midezet']), ('TAHOT', p['tvers'], p['tidezet']),
                 ('MACULA_HEBER', p['mvers'], g)]
        if p['lxx']:
            tanuk.append(('LXX_PAROK', p['tvers'], p['lxx']))
        sajat = [p['mvers'], p['tvers']]
        k = kozos.versek(g, regi, sajat)
        sor['kozos_versek'] = '; '.join('%s: %s' % x for x in k)
        proba = 'hibas::%s::gepi' % '; '.join([v for v, _ in k] or [p['tvers']])
        indok = 'KI22.3 két kéz: hiba. Macula %s: %s %s; TAHOT %s: %s; a %s görög szónál álló %s elem helyett %s.' % (
            m['ref'], mstrong, m['szo'], p['tvers'], t['Ragozott alak'], g, regi, uj)
        if 'macula_strong' in m:
            indok += ' A TAHOT a szót %s alatt hozza.' % m['strong']
        prov = 'scope=%s %s | forras=konkordancia/Macula_heber_*.tsv (%s) × %s | ts=%s' % (g, p['tvers'], m['ref'],
                                                                                           S.TAHOT, ts)
        ki.append(csere_sor(g, '%d/%d' % (elof.index(hely) + 1, len(elof)), regi, uj,
                            ' ;; '.join('%s::%s::igazol::%s' % x for x in tanuk), indok, prov, proba,
                            B.cella_hash(cellak[g])))
        mai[g] = cella[:hely] + uj + cella[hely + len(regi):]
    return ki, jel


def egybeirt(szo):
    """ש + jelek, köztük U+05C1/U+05C2 -> U+FB2A/U+FB2B + a többi jel."""
    def csere(m):
        jelek = m.group(1)
        for pont, betu in (('\u05c1', '\ufb2a'), ('\u05c2', '\ufb2b')):
            if pont in jelek:
                return betu + jelek.replace(pont, '')
        return m.group(0)
    return re.sub('\u05e9([\u0591-\u05c7]*)', csere, szo)


def sin_mod(ts):
    cellak = {x['Strong_padded']: x['Teljes_szocikk'] for x in S.tsv(S.SECE)}
    naplo = S.tsv(NAPLO)
    vissza = {r['vonatkozik'] for r in naplo if r['fajta'] == 'visszavonas'}
    mai, ki, jel = {}, [], []
    for r in naplo:
        g = r['kulcs'].split('=')[1]
        regi = r['uj']
        uj = egybeirt(regi)
        if r['fajta'] != 'csere' or r['azon'] in vissza or g not in SIN_STRONGOK or uj == regi:
            continue
        cella = mai.get(g, cellak[g])
        helyek = S.elem_pozicio(cella, regi)
        sor = dict.fromkeys(JEL_OSZLOPOK, '')
        sor.update(strong=g, forras_alak=regi, javitott_alak=uj, uj_alak=uj, allapot='csere', megjegyzes=r['azon'])
        jel.append(sor)
        if len(helyek) != 1:
            sor.update(allapot='ketszer_allo' if helyek else 'nincs_elem')
            continue
        tanu = B.tanu_bont(r['tanuk'])
        sajat = list(dict.fromkeys(h for _n, h, _i, _q in tanu))
        sor['tanuhely'] = '; '.join(sajat)
        elof = B.elofordulasok(cella, regi)
        indok = 'Írásmód (KI23.11): a %s elem sin/shin-pontos betűje egybeírt kódpontra, a SECE_G szokása szerint.' % regi
        prov = 'scope=%s | forras=%s (%s) | ts=%s' % (g, NAPLO, r['azon'], ts)
        ki.append(csere_sor(g, '%d/%d' % (elof.index(helyek[0]) + 1, len(elof)), regi, uj, r['tanuk'], indok, prov,
                            'hibas::%s::gepi' % '; '.join(sajat), B.cella_hash(cellak[g])))
        mai[g] = cella[:helyek[0]] + uj + cella[helyek[0] + len(regi):]
    return ki, jel


def meres():
    """A SECE_G Hebrew: listaelemeinek írásmódja (elemszám)."""
    mintak = {'egybeirt sin/shin': '[\ufb2a-\ufb2d]', 'bontott sin/shin': '\u05e9[\u0591-\u05c0]*[\u05c1\u05c2]',
              'holam a vav elott': '\u05b9\u05d5', 'vav utan holam': '\u05d5\u05bc?\u05b9'}
    osszes = [e for x in S.tsv(S.SECE) for e in elemek(x['Teljes_szocikk'])]
    return 'SECE_G elemek: %d; %s' % (len(osszes), '; '.join(
        '%s: %d' % (n, sum(bool(re.search(m, e)) for e in osszes)) for n, m in mintak.items()))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ki', required=True)
    ap.add_argument('--jelentes')
    ap.add_argument('--ts', default=datetime.datetime.now().astimezone().isoformat(timespec='seconds'))
    ap.add_argument('--tovabbi')
    ap.add_argument('--csak-tovabbi', action='store_true')
    ap.add_argument('--sin', action='store_true')
    a = ap.parse_args()
    tiltott = os.path.realpath(os.path.join(GYOKER, 'naplok', 'BEOLVASZTAS')) + os.sep
    for ut in (a.ki, a.jelentes):
        if ut and os.path.realpath(ut).startswith(tiltott):
            raise SystemExit('HIBA: a %s alá nem írható TSV: %s' % (tiltott, ut))
    if a.csak_tovabbi and not a.tovabbi:
        raise SystemExit('HIBA: --csak-tovabbi mellé --tovabbi kell')
    if a.sin:
        ki, jel = sin_mod(a.ts)
    else:
        sorok = [] if a.csak_tovabbi else beolvas_itelet()
        if a.tovabbi:
            sorok += beolvas_tovabbi(a.tovabbi)
        ki, jel = itelet_mod(sorok, a.ts)
    ir(a.ki, OSZLOPOK, ki)
    if a.jelentes:
        ir(a.jelentes, JEL_OSZLOPOK, [[x[o] for o in JEL_OSZLOPOK] for x in jel])
    print('csere-sor: %d / %d elem' % (len(ki), len(jel)))
    print(meres())
    for x in jel:
        if x['allapot'] != 'csere' or x['kettozes'] or x['kozos_versek'] or x['megjegyzes'] and x['javitott_alak'] != x['uj_alak']:
            print('  %s %s -> %s | %s | %s %s | tanúhely: %s | token: %s | közös: %s' % (
                x['strong'], x['forras_alak'], x['javitott_alak'], x['allapot'], x['megjegyzes'], x['kettozes'],
                x['tanuhely'], x['itelet_token'] if x['allapot'] != 'csere' else '-', x['kozos_versek']))


if __name__ == '__main__':
    main()
