#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kuszob.py -- F8.4: a B1 kuszobfigyelo onallo eszkoze (F8_BRIEF.md G5).

A fo elofordulas-szamlalast a general.py adja (fo_elofordulas_csoportok);
ez a szkript CSAK a kuszob-osszevetest es a kilepesi kodot teszi hozza --
a general.py naploblokkja (render_naplo_kuszob) nem valtozik.

Atlepes = fo elofordulas >= 3 ES ures `forras_study`. A `forras_study` azt
meri, amit a B1 kerdez (van-e mar tematikus study) -- egy motivumnak lehet
harom vagy tobb fo elofordulasa ugy is, hogy mar van study-ja: az nem
atlepes, csak egy mar feldolgozott motivum.

CLI:
    python eszkozok/kuszob.py [--adat DIR] [--md FILE]

Kilepesi kod: 0 = nincs atlepes, 1 = van atlepes, 2 = hiba. (--ellenoriz: 0 egyezik, 1 elter.)

DT-F241rs (a szerkeszto, 2026-12-04): az `adat/lap_kuszob.tsv` minden lexikonlapos motivumhoz gepi sorban mondja ki, hogy
elerte-e a 3+ kuszobot (`fo_elofordulas >= 3`; a `forras_study` itt nem szamit -- az az `atlepes` mutatoja). Az E47 kapu
(`ellenorzes/szabalyok.py`) bukik, ha a tabla elter a maiadatbol szamolttol. Sema: `adat/SEMA.md` 2.85.

CLI (tovabbi kapcsolok):
    python eszkozok/kuszob.py --ir [--adat DIR]         # az adat/lap_kuszob.tsv ujrairasa
    python eszkozok/kuszob.py --ellenoriz [--adat DIR]  # a tabla egyezik-e a maiadatbol szamolttal
"""

import argparse
import datetime
import io
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import general as G

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALAPERTELMEZETT_ADAT = os.path.join(ROOT, 'adat')


def kuszob_sorok(adat_dir):
    """[{id, cim, n_fo, forras_study_kitoltott, atlepes}] -- id szerint rendezve."""
    _, motivumok = G.tsv_beolvas(os.path.join(adat_dir, 'motivumok.tsv'))
    _, elofordulasok = G.tsv_beolvas(os.path.join(adat_dir, 'elofordulasok.tsv'))
    elof_id_szerint = G.elofordulasok_id_szerint(elofordulasok)

    sorok = []
    for m in sorted(motivumok, key=lambda r: r['id']):
        sorai = elof_id_szerint.get(m['id'], [])
        n_fo = len(G.fo_elofordulas_csoportok(sorai))
        forras_study = (m.get('forras_study') or '').strip()
        kitoltott = bool(forras_study)
        atlepes = n_fo >= 3 and not kitoltott
        sorok.append({
            'id': m['id'],
            'cim': m.get('cim') or '',
            'n_fo': n_fo,
            'forras_study_kitoltott': kitoltott,
            'atlepes': atlepes,
        })
    return sorok


LAP_KUSZOB_TABLA = os.path.join('adat', 'lap_kuszob.tsv')
LAP_KUSZOB_OSZLOPOK = ('id', 'fo_elofordulas', 'elerte_kuszobot', 'proveniencia')
KUSZOB_MIN = 3
LAP_KUSZOB_FEJSOR = ('# GENERÁLT: python eszkozok/kuszob.py --ir — kézzel szerkeszteni tilos (szerkesztői döntés, 2026-12-04; '
                     'séma: adat/SEMA.md 2.85). Az `elerte_kuszobot` = a fő előfordulás legalább %d.' % KUSZOB_MIN)
PROV_MINTA = re.compile(r'^scope=.+ \| forras=eszkozok/kuszob\.py \| ts=\d{4}-\d\d-\d\dT\d\d:\d\dZ$')
KUSZOB_SZABALY = ('küszöb alatti motívumért nem készül munka (szerkesztői döntés, 2026-12-04; a lexikonstátuszuk a szerkesztőé, DT938)')


def lexikon_idk(root):
    """A lexikonlappal rendelkezo motivum-ID-k: lexikon/<ID>_TUDOMANYOS.md."""
    mappa = os.path.join(root, 'lexikon')
    if not os.path.isdir(mappa):
        return []
    return sorted(n[:-len('_TUDOMANYOS.md')] for n in os.listdir(mappa) if n.endswith('_TUDOMANYOS.md'))


def lap_kuszob_szamol(root):
    """[{id, fo_elofordulas, elerte_kuszobot}] a maiadatbol, a lexikonlapos ID-kre (id szerint)."""
    adat_dir = os.path.join(root, 'adat')
    lapos = set(lexikon_idk(root))
    ki = []
    motivum_idk = set()
    for s in kuszob_sorok(adat_dir):
        motivum_idk.add(s['id'])
        if s['id'] in lapos:
            ki.append({'id': s['id'], 'fo_elofordulas': str(s['n_fo']),
                       'elerte_kuszobot': 'igen' if s['n_fo'] >= KUSZOB_MIN else 'nem'})
    for i in sorted(lapos - motivum_idk):
        ki.append({'id': i, 'fo_elofordulas': '?', 'elerte_kuszobot': 'nincs motívum-sora'})
    return ki


def lap_kuszob_beolvas(root):
    """(fejlec, [dict]) vagy None, ha a tabla nincs; a #-sorokat kihagyja, split('\\t')."""
    ut = os.path.join(root, LAP_KUSZOB_TABLA)
    if not os.path.isfile(ut):
        return None
    fejlec, sorok = None, []
    with io.open(ut, encoding='utf-8', newline='') as f:
        for nyers in f.read().splitlines():
            if not nyers.strip() or nyers.startswith('#'):
                continue
            mezok = nyers.split('\t')
            if fejlec is None:
                fejlec = mezok
                continue
            sorok.append(dict(zip(fejlec, mezok + [''] * (len(fejlec) - len(mezok)))))
    return fejlec, sorok


def lap_kuszob_elteresek(root):
    """[uzenet] -- a tabla es a maiadatbol szamolt kulonbsegei (ures lista = egyezik). A proveniencia ts-e nem szamit."""
    van = lap_kuszob_beolvas(root)
    if van is None:
        return ['hiányzik az %s; létrehozás: python eszkozok/kuszob.py --ir' % LAP_KUSZOB_TABLA.replace(os.sep, '/')]
    fejlec, sorok = van
    ki = []
    if tuple(fejlec or ()) != LAP_KUSZOB_OSZLOPOK:
        return ['a fejléc eltér a várttól: %s' % ', '.join(LAP_KUSZOB_OSZLOPOK)]
    mai = {s['id']: s for s in lap_kuszob_szamol(root)}
    tablaban = {}
    for s in sorok:
        if s['id'] in tablaban:
            ki.append('%s: kétszer áll' % s['id'])
        tablaban[s['id']] = s
    with io.open(os.path.join(root, LAP_KUSZOB_TABLA), encoding='utf-8') as f:
        if f.readline().strip() != LAP_KUSZOB_FEJSOR:
            ki.append('a „# GENERÁLT” fejsor hiányzik vagy átírt (a tábla generált, kézzel nem szerkeszthető)')
    for i in sorted(mai):
        if mai[i]['fo_elofordulas'] == '?':
            ki.append('%s: lexikonlapja van, de nincs motívum-sora az adat/motivumok.tsv-ben' % i)
            continue
        if i not in tablaban:
            ki.append('%s: lexikonlapja van, de nincs sora' % i)
            continue
        t, m = tablaban[i], mai[i]
        for oszlop in ('fo_elofordulas', 'elerte_kuszobot'):
            if t[oszlop] != m[oszlop]:
                ki.append('%s: %s a táblában %r, a mai adatból %r' % (i, oszlop, t[oszlop], m[oszlop]))
        if not PROV_MINTA.match(t['proveniencia']):
            ki.append('%s: a proveniencia nem `scope=… | forras=eszkozok/kuszob.py | ts=…` alakú' % i)
    for i in sorted(tablaban):
        if i not in mai:
            ki.append('%s: a táblában áll, de nincs lexikonlapja (vagy nincs motívum-sora)' % i)
    return ki


def lap_kuszob_ir(root):
    """Ujrairja a tablat a maiadatbol. Ha az adat-oszlopok nem valtoznak, nem nyul a fajlhoz (a ts stabil).
    Iras elott osszeveti a regi sorokat; nem ertelmezheto regi sorral megall. Visszaad: (irt, [valtozasok])."""
    mai = lap_kuszob_szamol(root)
    arvak = [s['id'] for s in mai if s['fo_elofordulas'] == '?']
    if arvak:
        raise ValueError('lexikonlapja van, de nincs motívum-sora: %s' % ', '.join(arvak))
    ut = os.path.join(root, LAP_KUSZOB_TABLA)
    van = lap_kuszob_beolvas(root)
    regi = {}
    if van is not None:
        if tuple(van[0] or ()) != LAP_KUSZOB_OSZLOPOK:
            raise ValueError('a meglévő tábla fejléce eltér a várttól; kézi átnézés kell')
        regi = {s['id']: s for s in van[1]}
    valt = []
    for s in mai:
        r = regi.get(s['id'])
        if r is None:
            valt.append('+ %s (fő előfordulás %s, %s)' % (s['id'], s['fo_elofordulas'], s['elerte_kuszobot']))
        elif (r['fo_elofordulas'], r['elerte_kuszobot']) != (s['fo_elofordulas'], s['elerte_kuszobot']):
            valt.append('~ %s: %s/%s -> %s/%s' % (s['id'], r['fo_elofordulas'], r['elerte_kuszobot'],
                                                 s['fo_elofordulas'], s['elerte_kuszobot']))
    for i in sorted(set(regi) - {s['id'] for s in mai}):
        valt.append('- %s' % i)
    fejsor_ugyanaz = False
    if van is not None:
        with io.open(ut, encoding='utf-8') as f:
            fejsor_ugyanaz = f.readline().strip() == LAP_KUSZOB_FEJSOR
    if van is not None and not valt and fejsor_ugyanaz and not lap_kuszob_elteresek(root):
        return False, []
    ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M') + 'Z'
    prov = 'scope=lexikonlapos motívumok (lexikon/<ID>_TUDOMANYOS.md), fő előfordulás ≥ %d | ' \
           'forras=eszkozok/kuszob.py | ts=%s' % (KUSZOB_MIN, ts)
    sorok = [LAP_KUSZOB_FEJSOR, '\t'.join(LAP_KUSZOB_OSZLOPOK)]
    for s in mai:
        sorok.append('\t'.join([s['id'], s['fo_elofordulas'], s['elerte_kuszobot'], prov]))
    with io.open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(sorok) + '\n')
    # visszaolvasas: pontosan a kiirt adat jon-e vissza
    olvas = lap_kuszob_beolvas(root)[1]
    if [(o['id'], o['fo_elofordulas'], o['elerte_kuszobot']) for o in olvas] != \
            [(s['id'], s['fo_elofordulas'], s['elerte_kuszobot']) for s in mai]:
        raise ValueError('a visszaolvasott tábla eltér a kiírttól')
    return True, valt


def jelentes_szoveg(sorok):
    n_atlepes = sum(1 for s in sorok if s['atlepes'])
    sorlista = ['# Kuszobfigyelo (B1) -- eszkozok/kuszob.py', '',
                'Atlepes = fo elofordulas >= 3 ES ures `forras_study`.', '',
                '| Motivum-ID | Cim | Fo elofordulas | forras_study | Atlepes |',
                '|---|---|---|---|---|']
    for s in sorok:
        sorlista.append('| %s | %s | %d | %s | %s |' % (
            s['id'], s['cim'], s['n_fo'],
            'kitöltött' if s['forras_study_kitoltott'] else 'üres',
            'igen' if s['atlepes'] else 'nem'))
    sorlista.append('')
    sorlista.append('Összesen %d ID; %d átlépés.' % (len(sorok), n_atlepes))
    return '\n'.join(sorlista) + '\n'


def main():
    parser = argparse.ArgumentParser(description='F8.4 -- B1 kuszobfigyelo')
    parser.add_argument('--adat', default=ALAPERTELMEZETT_ADAT,
                         help='az adat/ konyvtar (alapertelmezes: a repo adat/-ja)')
    parser.add_argument('--md', default=None, help='a jelentes Markdown fajlba is')
    parser.add_argument('--ir', action='store_true', help='az adat/lap_kuszob.tsv ujrairasa')
    parser.add_argument('--ellenoriz', action='store_true',
                        help='az adat/lap_kuszob.tsv egyezese a maiadatbol szamolttal (kilepesi kod 1 = elter)')
    args = parser.parse_args()

    if args.ir or args.ellenoriz:
        gyoker = os.path.dirname(os.path.abspath(args.adat))
        try:
            if args.ir:
                irt, valt = lap_kuszob_ir(gyoker)
                print('%s: %s' % (LAP_KUSZOB_TABLA.replace(os.sep, '/'), 'újraírva' if irt else 'már naprakész'))
                for v in valt:
                    print('  ' + v)
                sys.exit(0)
            elt = lap_kuszob_elteresek(gyoker)
        except Exception as exc:
            print('HIBA: %s' % exc, file=sys.stderr)
            sys.exit(2)
        for e in elt:
            print('ELTÉRÉS: ' + e)
        if elt:
            print('A szabály: %s. Javítás: python eszkozok/kuszob.py --ir' % KUSZOB_SZABALY)
        sys.exit(1 if elt else 0)

    try:
        sorok = kuszob_sorok(args.adat)
    except Exception as exc:
        print('HIBA: %s' % exc, file=sys.stderr)
        sys.exit(2)

    szoveg = jelentes_szoveg(sorok)
    print(szoveg)

    if args.md:
        with open(args.md, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
        print('  megírva: %s' % args.md, file=sys.stderr)

    sys.exit(1 if any(s['atlepes'] for s in sorok) else 0)


if __name__ == '__main__':
    main()
