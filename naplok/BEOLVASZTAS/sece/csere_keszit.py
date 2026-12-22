#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Csere-TSV az `adat/sece_javitas.tsv` soraiból a közös beolvasztónak (`eszkozok/beolvaszto/beolvaszt.py`).

Soronként a SECE görög szócikk `Hebrew: … Derivation:` mezőjének a `forras_alak`-kal azonos listaelemét cseréli (ha az
elem kétszer áll, mindkettőt), és ugyanarra a héber szóra Macula + TAHOT tanút ad, a Macula görög Strongját (a
javítósegéden át) és – ha ugyanabban a versben megvan – az LXX_PAROK görög Strongját. Ha egy sorhoz nincs meg a két
tanúcsalád, megáll, megnevezi a sorokat, és nem ír semmit. Adatot nem ír; csak a `--ki` fájlt.

    python naplok/BEOLVASZTAS/sece/csere_keszit.py --ki UT.tsv [--kihagy FAJL] [--ts ISO] [--jelentes UT.tsv]

`--kihagy`: soronként `strong<TAB>forras_alak`, ezek kimaradnak. `--ki` a `naplok/BEOLVASZTAS/sece/` alá nem mutathat
(a minőségőr ott minden TSV-t naplónak olvas). `--jelentes`: soronként a választott tanúhely és az egyezés módja
(`pontos`: a javított alak a TAHOT Szótővel az `elemzo.normalizal` szerint egyezik; különben `kezi`). Csak mássalhangzóban
egyező tanúszóval a sor megáll, hacsak nincs a `MASSALHANGZOS` listán.

A futás alapja a 8ff35640a (ott a javítótábla teli). A végső adat ettől eltér: 10 csere vissza van vonva, a G0093 `אַוָּה`
eleme külön, `עַוָּה` alakkal ment be (naplo.tsv, vak_itelet.tsv, masodik_kez.md). A tanúkapu és ez a szkript azt nem nézi,
hogy a RÉGI alak valódi megfelelő-e: azt a két független kéz ítélte meg.
"""
import argparse
import datetime
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'azonossag'))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'beolvaszto'))
import beolvaszt as B  # noqa: E402
import elemzo  # noqa: E402
import lxx_strong_javitas as LXJ  # noqa: E402

JAVITAS = 'adat/sece_javitas.tsv'
SECE = 'konkordancia/SECE_G_teljes.tsv'
TAHOT = 'konkordancia/TAHOT_kivonat.tsv'
LXX = 'konkordancia/LXX_versszintu_parok.tsv'
OSZLOPOK = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'cella_hash']
# Eltérő versszámozás: a Macula `karoli` verse → a TAHOT verse ugyanarra a szóra.
VERS_ELTERES = {('G0455', 'Ézs 63:19'): 'Ézs 64:1'}
# Csak mássalhangzóban egyező tanúszó (2. szint) név szerint fogadható el: a מֹוט és a מוֹט csak a holam helyében más.
MASSALHANGZOS = {'G2827'}


def tsv(rel):
    """[dict] split('\\t')-tel; a '#' kezdetű és üres sorok kimaradnak; normalizálás nincs."""
    fej, ki = None, []
    with open(os.path.join(GYOKER, rel), encoding='utf-8-sig', newline='') as f:
        for sor in f.read().split('\n'):
            sor = sor.rstrip('\r')
            if not sor or sor.startswith('#'):
                continue
            if fej is None:
                fej = sor.split('\t')
            else:
                ki.append(dict(zip(fej, sor.split('\t'))))
    return ki


def kulcsok(szo):
    """Az összevetés három szintje: 0 pontos; 1 kantilláció (hangsúlyjel) és írásjel nélkül; 2 csak mássalhangzók."""
    a = elemzo.normalizal(szo)
    b = ''.join(c for c in a if not ('\u0591' <= c <= '\u05af' or c in '\u05bd\u05be\u05c0\u05c3/\\'))
    c = ''.join(x for x in unicodedata.normalize('NFD', b) if unicodedata.category(x).startswith('L'))
    return a, b, c


def alap_alak(szo):
    """A szó betűi, pontozása és hangsúlyjelei, szóhatár- és írásjel nélkül."""
    return ''.join(c for c in unicodedata.normalize('NFD', szo) if '\u0591' <= c <= '\u05ea' and c not in '\u05be\u05c0\u05c3')


def szint(javitott, szoto, alak):
    """(szint, 0=szótő / 1=ragozott alak, idézet) az idézethez választott alakra; nincs egyezés: None."""
    j = kulcsok(javitott)
    talalat = [(n, i, x) for i, x in enumerate((szoto, alak)) if x
               for n in range(3) if kulcsok(x)[n] == j[n]]
    # a szótő az elsőbbség, ha legfeljebb hangsúlyjelben tér el; a ragozott alak csak különben
    return min(talalat, key=lambda t: (t[0] > 1, t[1], t[0])) if talalat else None


def jeloltek(sorok):
    """{(strong, forras_alak): legjobb tanúpár}."""
    gorogok = {r['strong'] for r in sorok}
    tahot, rend = {}, {}
    for i, r in enumerate(tsv(TAHOT)):
        tahot.setdefault((r['Igehely'], r['Strong-szám']), []).append(r)
        rend.setdefault(r['Igehely'], i)
    lxx = {}
    for r in tsv(LXX):
        lxx[(r['heber_strong'], r['igehely'], r['gorog_strong'])] = r['gorog_strong']
    macula = {}
    konk = os.path.join(GYOKER, 'konkordancia')
    for r, g, javitva in LXJ.macula_tokenek(konk, LXJ.javitasok(GYOKER)):
        # a javított görög Strong nem tanúság (a beolvasztó sem fogadja el)
        if javitva or not r.get('karoli'):
            continue
        for tag in g.split('+'):
            if tag in gorogok:
                macula.setdefault(tag, []).append(r)
    ki = {}
    for r in sorok:
        g, uj = r['strong'], r['javitott_alak']
        legjobb = None
        for m in macula.get(g, ()):
            mt = szint(uj, m['lemma'], m['szo'])
            if not mt:
                continue
            for vers in m['karoli'].split(';'):
                tvers = VERS_ELTERES.get((g, vers), vers)
                for t in tahot.get((tvers, m['strong']), ()):
                    tt = szint(uj, t['Szótő'], t['Ragozott alak'])
                    if not tt:
                        continue
                    pontos = elemzo.normalizal(uj) == elemzo.normalizal(t['Szótő'])
                    van_lxx = lxx.get((m['strong'], tvers, g))
                    # a két forrás felszíni alakjának mássalhangzós eltérése (pl. Jób 10:22 héjjel/nélkül) nem kizáró,
                    # csak hátrébb sorol: a szót a héber Strong és a javított alak azonosítja
                    mas_alak = kulcsok(t['Ragozott alak'])[2] != kulcsok(m['szo'])[2]
                    # ha a szó a versben többször áll, a Macula-token hangsúlyjelre azonos előfordulása az idézendő
                    mas_elofordulas = alap_alak(t['Ragozott alak']) != alap_alak(m['szo'])
                    kulcs = (not pontos, tt[0], mt[0], mas_alak, not van_lxx, rend[tvers], m['ref'], mas_elofordulas)
                    if legjobb is None or kulcs < legjobb['kulcs']:
                        legjobb = {'kulcs': kulcs, 'm': m, 't': t, 'mvers': vers, 'tvers': tvers, 'midezet': mt[2],
                                   'tidezet': tt[2], 'lxx': van_lxx, 'mod': 'pontos' if pontos else 'kezi', 'mas_alak': mas_alak,
                                   'szintek': (tt[0], mt[0])}
        if legjobb:
            ki[(g, r['forras_alak'])] = legjobb
    return ki


def elem_pozicio(cella, regi):
    """A `Hebrew: … Derivation:` mező `regi`-vel azonos, vesszővel határolt elemeinek kezdőpozíciói."""
    m = re.search(r'Hebrew:(.*?)Derivation:', cella)
    if not m:
        return []
    ki, p = [], m.start(1)
    for elem in m.group(1).split(','):
        if elem.strip() == regi:
            ki.append(p + elem.index(regi))
        p += len(elem) + 1
    return ki


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ki', required=True)
    ap.add_argument('--kihagy')
    ap.add_argument('--ts', default=datetime.datetime.now().astimezone().isoformat(timespec='seconds'))
    ap.add_argument('--jelentes')
    a = ap.parse_args()
    tiltott = os.path.join(GYOKER, 'naplok', 'BEOLVASZTAS', 'sece') + os.sep
    for ut in (a.ki, a.jelentes):
        if ut and os.path.realpath(ut).startswith(os.path.realpath(tiltott) + os.sep):
            raise SystemExit('HIBA: a %s alá nem írható TSV: %s' % (tiltott, ut))

    sorok = tsv(JAVITAS)
    if a.kihagy:
        kihagy = set()
        with open(a.kihagy, encoding='utf-8-sig', newline='') as f:
            for x in f.read().split('\n'):
                x = x.rstrip('\r')
                if x and not x.startswith('#'):
                    kihagy.add(tuple(x.split('\t')[:2]))
        ismeretlen = kihagy - {(r['strong'], r['forras_alak']) for r in sorok}
        if ismeretlen:
            raise SystemExit('HIBA: a --kihagy sora nincs a %s-ban: %s' % (JAVITAS, sorted(ismeretlen)))
        sorok = [r for r in sorok if (r['strong'], r['forras_alak']) not in kihagy]

    par = jeloltek(sorok)
    hiany = ['%s %s -> %s' % (r['strong'], r['forras_alak'], r['javitott_alak'])
             for r in sorok if (r['strong'], r['forras_alak']) not in par]
    eredeti = {x['Strong_padded']: x['Teljes_szocikk'] for x in tsv(SECE)}
    mai, ki, jel = {}, [], []
    for r in sorok:
        g, regi, uj = r['strong'], r['forras_alak'], r['javitott_alak']
        p = par.get((g, regi))
        if not p:
            continue
        cella = mai.get(g, eredeti[g])
        darab = len(elem_pozicio(cella, regi))
        if not darab:
            hiany.append('%s %s: nincs ilyen listaelem a Hebrew: mezőben' % (g, regi))
            continue
        m, t = p['m'], p['t']
        if max(p['szintek']) == 2 and g not in MASSALHANGZOS:
            hiany.append('%s %s -> %s: a tanú csak mássalhangzóban egyezik' % (g, regi, uj))
            continue
        tanuk = [('MACULA_HEBER', p['mvers'], p['midezet']), ('TAHOT', p['tvers'], p['tidezet']),
                 ('MACULA_HEBER', p['mvers'], g)]
        if p['lxx']:
            tanuk.append(('LXX_PAROK', p['tvers'], p['lxx']))
        indok = 'Macula %s: %s %s; TAHOT %s: %s; a %s görög szónál álló %s elem helyett %s.' % (
            m['ref'], m['strong'], m['szo'], p['tvers'], t['Ragozott alak'], g, regi, uj)
        prov = 'scope=%s %s | forras=konkordancia/%s × %s | ts=%s' % (
            g, p['tvers'], 'Macula_heber_*.tsv (%s)' % m['ref'], TAHOT, a.ts)
        for _ in range(darab):
            hely = elem_pozicio(cella, regi)[0]
            elof = B.elofordulasok(cella, regi)
            ki.append([SECE, 'Strong_padded=' + g, 'Teljes_szocikk', '%d/%d' % (elof.index(hely) + 1, len(elof)), regi,
                       uj, 'SECE-HEBER-BETUCSERE',
                       ' ;; '.join('%s::%s::igazol::%s' % x for x in tanuk), indok, prov, B.cella_hash(eredeti[g])])
            cella = cella[:hely] + uj + cella[hely + len(regi):]
        mai[g] = cella
        jel.append([g, regi, uj, str(darab), p['mod'], '%d/%d' % p['szintek'], m['ref'], m['strong'], p['mvers'],
                    p['midezet'], p['tvers'], p['tidezet'], 'igen' if p['lxx'] else 'nem', 'igen' if p['mas_alak'] else 'nem'])

    if hiany:
        print('HIBA: %d sorhoz nincs meg a két tanúcsalád vagy a listaelem; semmi nem íródott:' % len(hiany),
              file=sys.stderr)
        for x in hiany:
            print('  ' + x, file=sys.stderr)
        raise SystemExit(2)

    def ir(ut, fej, adat):
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(''.join('\t'.join(x) + '\n' for x in [fej] + adat))

    ir(a.ki, OSZLOPOK, ki)
    if a.jelentes:
        ir(a.jelentes, ['strong', 'forras_alak', 'javitott_alak', 'csere_db', 'mod', 'szint_tahot/macula', 'macula_ref',
                        'heber_strong', 'macula_vers', 'macula_idezet', 'tahot_vers', 'tahot_idezet', 'lxx_parok', 'felszin_elter'], jel)
    print('javítósor: %d; csere-sor: %d; LXX_PAROK tétellel: %d; pontos: %d; kezi: %d' % (
        len(jel), len(ki), sum(x[12] == 'igen' for x in jel), sum(x[4] == 'pontos' for x in jel),
        sum(x[4] == 'kezi' for x in jel)))


if __name__ == '__main__':
    main()
