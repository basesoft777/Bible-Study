#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""koordinacios_meres.py -- átadásos és átadás nélküli feladatmenetek leíró összevetése (F296).

A `adat/koordinacios_menetek.tsv` kézi mérési adatait validálja, Claude Code átiratokból a felsorolt sessionök
nyers tokenhasználatát deduplikálva összesíti, és csak az érvényes párokat veti össze. Nem állít oksági hatást.
TSV-olvasás: split('\t'); a `csv` modul nem használható (CLAUDE.md).

Használat: python eszkozok/koordinacios_meres.py [--gyokerek <átiratgyökér> ...]
          python eszkozok/koordinacios_meres.py --gyoker <repó> --gyokerek <átiratgyökér> ...
"""

import argparse
import os
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from statistics import median
import keret_meres as KM

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FEJLEC = ('menet_id', 'par_id', 'feladat', 'munka', 'meret_ora', 'atadas', 'session_ids', 'kezdet', 'munkaido_perc',
          'varakozas_perc', 'elso_hasznos_perc', 'elfogadas', 'ellenor_leletek', 'javitokorok', 'kapufutasok',
          'proveniencia', 'megjegyzes')
MUNKAFAJTAK = ('adat', 'ertelmezo', 'folyamat')
ELFOGADAS = ('igen', 'reszben', 'nem', 'nyitott')
MERENDO = ('munkaido_perc', 'varakozas_perc', 'elso_hasznos_perc', 'ellenor_leletek', 'javitokorok', 'kapufutasok')


def tabla_olvas(gyoker):
    ut = os.path.join(gyoker, 'adat', 'koordinacios_menetek.tsv')
    try:
        with open(ut, encoding='utf-8-sig', newline='') as f:
            sorok = [s.rstrip('\r\n') for s in f]
    except OSError as e:
        return [], ['nem olvasható: %s (%s)' % (ut, e)]
    if not sorok or tuple(sorok[0].split('\t')) != FEJLEC:
        return [], ['hibás fejléc; várt: %s' % '\t'.join(FEJLEC)]
    adatok, hibak = [], []
    for n, sor in enumerate(sorok[1:], 2):
        if not sor.strip():
            continue
        mezok = sor.split('\t')
        if len(mezok) != len(FEJLEC):
            hibak.append('%d. sor: %d mező, %d helyett' % (n, len(mezok), len(FEJLEC)))
            continue
        adat = dict(zip(FEJLEC, mezok))
        adat['_sor'] = n
        adatok.append(adat)
    hibak.extend(adat_hibak(adatok))
    return adatok, hibak


def adat_hibak(adatok):
    hibak = []
    menet_idk = set()
    session_azonositok = set()
    parok = defaultdict(list)
    for a in adatok:
        sor = a['_sor']
        if not a['menet_id'] or a['menet_id'] in menet_idk:
            hibak.append('%d. sor: a menet_id üres vagy ismétlődik' % sor)
        menet_idk.add(a['menet_id'])
        if not a['par_id']:
            hibak.append('%d. sor: hiányzik a par_id' % sor)
        else:
            parok[a['par_id']].append(a)
        if not re.match(r'^\d+$', a['feladat']):
            hibak.append('%d. sor: feladat egész szám kell' % sor)
        if a['munka'] not in MUNKAFAJTAK:
            hibak.append('%d. sor: munka: %s' % (sor, ' | '.join(MUNKAFAJTAK)))
        try:
            if float(a['meret_ora']) <= 0:
                hibak.append('%d. sor: meret_ora pozitív szám kell' % sor)
        except ValueError:
            hibak.append('%d. sor: meret_ora pozitív szám kell' % sor)
        if a['atadas'] not in ('igen', 'nem'):
            hibak.append('%d. sor: atadas: igen | nem' % sor)
        if a['elfogadas'] not in ELFOGADAS:
            hibak.append('%d. sor: elfogadas: %s' % (sor, ' | '.join(ELFOGADAS)))
        try:
            datetime.strptime(a['kezdet'], '%Y-%m-%d')
        except ValueError:
            hibak.append('%d. sor: kezdet: ÉÉÉÉ-HH-NN kell' % sor)
        sids = [x.strip() for x in a['session_ids'].split('|') if x.strip()]
        if not sids:
            hibak.append('%d. sor: legalább egy session_id kell' % sor)
        for sid in sids:
            if sid in session_azonositok:
                hibak.append('%d. sor: session_id több menetben szerepel: %s' % (sor, sid))
            session_azonositok.add(sid)
        for mező in MERENDO:
            ertek = a[mező]
            if ertek and (not re.match(r'^\d+(?:\.\d+)?$', ertek) or float(ertek) < 0):
                hibak.append('%d. sor: %s nemnegatív szám vagy üres kell' % (sor, mező))
            if mező in ('ellenor_leletek', 'javitokorok', 'kapufutasok') and ertek and not re.match(r'^\d+$', ertek):
                hibak.append('%d. sor: %s egész nemnegatív szám kell' % (sor, mező))
        if not a['proveniencia'].strip():
            hibak.append('%d. sor: hiányzik a proveniencia' % sor)
    for par_id, par in sorted(parok.items()):
        if len(par) != 2:
            hibak.append('%s: két sor kell a párhoz (kapott: %d)' % (par_id, len(par)))
            continue
        if par[0]['munka'] != par[1]['munka']:
            hibak.append('%s: a két menet munka-fajtája eltér' % par_id)
        if par[0]['feladat'] == par[1]['feladat']:
            hibak.append('%s: két külön feladat kell a párhoz' % par_id)
        try:
            meret = [float(a['meret_ora']) for a in par]
            if max(meret) / min(meret) > 1.5:
                hibak.append('%s: a brief becsült órái több mint 1,5-szeresen eltérnek' % par_id)
        except (ValueError, ZeroDivisionError):
            pass
        if sorted(a['atadas'] for a in par) != ['igen', 'nem']:
            hibak.append('%s: pontosan egy átadásos és egy átadás nélküli menet kell' % par_id)
    return hibak


def het_eleje(kezdetek):
    """A legkorábbi kezdődátumot tartalmazó szombat, a keret-merő átirat-szűréséhez."""
    d = min(datetime.strptime(k, '%Y-%m-%d').date() for k in kezdetek)
    return d - timedelta(days=(d.weekday() + 2) % 7)


def token_osszesit(adatok, gyokerek):
    kezdet = het_eleje([a['kezdet'] for a in adatok])
    fajlok = KM.atiratok(gyokerek, kezdet)
    uzenetek, _meta = KM.beolvas(fajlok, kezdet)
    sessionek = defaultdict(lambda: defaultdict(int))
    for u in uzenetek.values():
        sid = u['session']
        bontas = KM.tokenek(u['usage'])
        for nev, db in bontas.items():
            sessionek[sid][nev] += db
        sessionek[sid]['uzenet'] += 1
    menetek = {}
    for a in adatok:
        resz = defaultdict(int)
        hi = []
        for sid in (x.strip() for x in a['session_ids'].split('|') if x.strip()):
            if sid not in sessionek:
                hi.append(sid)
                continue
            for nev, db in sessionek[sid].items():
                resz[nev] += db
        teljes = sum(resz[k] for k in ('input', 'cache_5m', 'cache_1h', 'cache_olvasas', 'output'))
        bemenet = sum(resz[k] for k in ('input', 'cache_5m', 'cache_1h', 'cache_olvasas'))
        menetek[a['menet_id']] = {'sid_hiany': hi, 'bontas': dict(resz), 'bemenet': bemenet,
                                  'output': resz['output'], 'token': teljes}
    return menetek, len(fajlok), kezdet


def parositasok(adatok, tokenek):
    parok = defaultdict(list)
    for a in adatok:
        parok[a['par_id']].append(a)
    kimenet = []
    for par_id, par in sorted(parok.items()):
        if len(par) != 2 or any(tokenek[a['menet_id']]['sid_hiany'] for a in par):
            continue
        if any(not a['munkaido_perc'] or not a['varakozas_perc'] for a in par):
            continue
        igen = next(a for a in par if a['atadas'] == 'igen')
        nem = next(a for a in par if a['atadas'] == 'nem')
        t_igen, t_nem = tokenek[igen['menet_id']], tokenek[nem['menet_id']]
        kimenet.append({'par_id': par_id, 'munka': igen['munka'], 'atadas_token': t_igen['token'],
                        'folytatas_token': t_nem['token'], 'token_valtozas': t_igen['token'] - t_nem['token'],
                        'atadas_perc': float(igen['munkaido_perc']) + float(igen['varakozas_perc']),
                        'folytatas_perc': float(nem['munkaido_perc']) + float(nem['varakozas_perc']),
                        'perc_valtozas': (float(igen['munkaido_perc']) + float(igen['varakozas_perc'])
                                          - float(nem['munkaido_perc']) - float(nem['varakozas_perc'])),
                        'atadas_elfogadas': igen['elfogadas'], 'folytatas_elfogadas': nem['elfogadas'],
                        'atadas_leletek': int(igen['ellenor_leletek'] or 0),
                        'folytatas_leletek': int(nem['ellenor_leletek'] or 0),
                        'atadas_javitokor': int(igen['javitokorok'] or 0),
                        'folytatas_javitokor': int(nem['javitokorok'] or 0),
                        'atadas_elso_hasznos': igen['elso_hasznos_perc'] or '—',
                        'folytatas_elso_hasznos': nem['elso_hasznos_perc'] or '—',
                        'atadas_kapufutas': int(igen['kapufutasok'] or 0),
                        'folytatas_kapufutas': int(nem['kapufutasok'] or 0)})
    return kimenet


def riport(adatok, tokenek, fajl_db, het):
    sorok = ['# Koordinációs menetek mérése', '',
             '`scope=adat/koordinacios_menetek.tsv; atiratkezdet=%s; atiratfajlok=%d | forras=Claude Code JSONL usage + kézi menetnapló | ts=%s`' %
             (het.isoformat(), fajl_db, datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%MZ')), '',
             '| menet | pár | feladat | átadás | bemenet-token | output-token | összes-token | első hasznos perc | elfogadás |',
             '|---|---|---:|:---:|---:|---:|---:|---:|---|']
    for a in adatok:
        t = tokenek[a['menet_id']]
        allapot = 'NINCS_ATIRAT: %s' % ', '.join(t['sid_hiany']) if t['sid_hiany'] else a['elfogadas']
        tok = ('%d | %d | %d' % (t['bemenet'], t['output'], t['token'])) if not t['sid_hiany'] else '— | — | —'
        elso = a['elso_hasznos_perc'] or '—'
        sorok.append('| %s | %s | #%s | %s | %s | %s | %s | %s | %s |' %
                     (a['menet_id'], a['par_id'], a['feladat'], a['atadas'], *tok.split(' | '), elso, allapot))
    parok = parositasok(adatok, tokenek)
    sorok += ['', '## Páros összevetés', '']
    if not parok:
        sorok.append('NINCS ELÉG ADAT: nincs teljes, provenienciás átadásos/átadás nélküli pár.')
    else:
        sorok += ['| pár | munka | átadás token | folytatás token | tokenkülönbség | átadás perc | folytatás perc | perc-különbség | első hasznos perc (átadás/folytatás) | elfogadás (átadás/folytatás) | leletek (átadás/folytatás) | javítókör (átadás/folytatás) | kapufutás (átadás/folytatás) |',
                  '|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|']
        for p in parok:
            sorok.append('| %s | %s | %d | %d | %+d | %.1f | %.1f | %+0.1f | %s/%s | %s/%s | %d/%d | %d/%d | %d/%d |' %
                         (p['par_id'], p['munka'], p['atadas_token'], p['folytatas_token'], p['token_valtozas'],
                          p['atadas_perc'], p['folytatas_perc'], p['perc_valtozas'], p['atadas_elso_hasznos'],
                          p['folytatas_elso_hasznos'], p['atadas_elfogadas'], p['folytatas_elfogadas'],
                          p['atadas_leletek'], p['folytatas_leletek'], p['atadas_javitokor'],
                          p['folytatas_javitokor'], p['atadas_kapufutas'], p['folytatas_kapufutas']))
        sorok += ['', 'Teljes párok: %d; tokenkülönbség mediánja (átadás − folytatás): %.0f; időkülönbség mediánja: %.1f perc.' %
                  (len(parok), median(p['token_valtozas'] for p in parok), median(p['perc_valtozas'] for p in parok))]
        if len(parok) < 3:
            sorok.append('NINCS ELÉG ADAT: legalább 3 teljes pár kell még a leíró irányjelzéshez.')
        else:
            sorok.append('Leíró irányjelzés; a párosítás önmagában nem bizonyít oksági hatást. Külön ellenőrizd az elfogadást, leleteket és javítóköröket.')
    sorok += ['', '**Korlát:** az összesített token az input, cache-olvasás/írás és output összege; a cache-olvasás külön is inputköltség. '
              'A sessiont taskhoz csak a kézi `session_ids` kötés rendeli. Ha egy session több feladatot vitt, a sor nem használható; '
              'a keretmerő deduplikálja az azonos üzenetazonosítókat, a nyers átiratot nem írja ki.']
    return '\n'.join(sorok)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Átadásos és átadás nélküli menetek mérése, a Claude Code átiratok nyers tokenadataival.')
    ap.add_argument('--gyoker', default=REPO, help='a repó gyökere (alap: aktuális repó)')
    ap.add_argument('--gyokerek', nargs='*', help='Claude Code átiratgyökerek (alap: ~/.claude/projects)')
    a = ap.parse_args(argv)
    adatok, hibak = tabla_olvas(a.gyoker)
    if hibak:
        for h in hibak:
            print('HIBA: %s' % h, file=sys.stderr)
        return 2
    if not adatok:
        print('NINCS ADAT: a koordinacios_menetek.tsv még nem tartalmaz lezárt pilotmenetet.')
        return 0
    gyokerek = a.gyokerek or [os.path.join(os.path.expanduser('~'), '.claude', 'projects')]
    tokenek, fajl_db, het = token_osszesit(adatok, gyokerek)
    print(riport(adatok, tokenek, fajl_db, het))
    return 0


if __name__ == '__main__':
    sys.exit(main())
