#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Független próba: a proba.tsv olyan javításokat rögzít, amelyekről a git-történetből (`bizonyitek` oszlop) tudható,
hogy az adatban vannak (és két kontrollt, amelyekről tudható, hogy nincsenek). A számlálónak látnia kell őket. A sorok
a javító commitok diffjéből vett véletlen minta (mag 11), nem a számláló eredményéből. Az adatállapot a rögzített
PROBA_ALLAPOT, így a későbbi javítás nem érinti a próbát."""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import elszamolas as E  # noqa: E402

PROBA_ALLAPOT = '035ef16e7'
RANG = {'bevitt/': 8, 'bevitt/' + E.ADATBAN: 7, 'hianyzo/reszben': 6, 'hianyzo/nem_merheto': 5,
        'hianyzo/d62_vak_minta': 4, 'hianyzo/mar_kezelt_nincs_bent': 3, 'hianyzo/nincs_bevive': 2}


def probasorok():
    return E.tsv_dict(os.path.join(ITT, 'proba.tsv'))


def kulcs_egyezik(s, p):
    norm = E.kulcs_norm
    if p['lanc'] != s.lanc:
        return False
    if s.lanc == 'karoli_lemma':
        return (s.ma, s.helyes) == (p['ma'], p['helyes'])
    if s.lanc == 'homonim':
        heber = s.cellak.get('heber_strong') or (re.findall(r'H\d+', s.cellak.get('sor', '')) or [''])[0]
        return (s.strong, heber) == (p['strong'], p['ma'])
    if s.lanc == 'glossza':
        return (s.strong, s.cellak.get('entry_id'), s.helyes) == (p['strong'], p['ma'], p['helyes'])
    if s.lanc == 'lsj':
        return s.strong == p['strong']
    return (s.strong, norm(s.ma), norm(s.helyes)) == (p['strong'], norm(p['ma']), norm(p['helyes']))


def merj(jegy, prof):
    """[(próbasor, a kulcs osztálya a PROBA_ALLAPOT adatán)]: a kulcs bevitelre való (bevitt / hiányzó) sorainak osztálya;
    ha eltérnek, mind felsorolva (a próba akkor bukik); ha mind kimaradt, a kimaradt okok."""
    import allapot
    probak = probasorok()
    sorok = E.beolvasas(E.REPO, jegy, prof)
    talalt = [[s for s in sorok if kulcs_egyezik(s, p)] for p in probak]
    valasztott = list({s.azon(): s for ss in talalt for s in ss}.values())
    ctx = E.Kornyezet(allapot.gyoker(PROBA_ALLAPOT))
    E.adat_merj(valasztott, ctx)
    E.javitoreteg_merj(valasztott, ctx)
    E.rangsorol(valasztott, E.negyreteg_meres(valasztott, allapot_nev=PROBA_ALLAPOT))
    ki = []
    for p, ss in zip(probak, talalt):
        osztalyok = {'%s/%s' % (s.osztaly, s.alfaj) for s in ss}
        bent = sorted((o for o in osztalyok if not o.startswith('kimaradt/')), key=lambda o: -RANG.get(o, 0))
        ki.append((p, ' + '.join(bent or sorted(osztalyok)) or 'nincs ítéletsor'))
    return ki


def jo(p, kapott):
    """A próbasor látszik-e: pontosan a várt osztály. A vártnál „jobb” sem jó."""
    return kapott == p['vart']


def ir(ut, eredmeny):
    E.ir_tsv(ut, [['lanc', 'strong', 'ma', 'helyes', 'jelleg', 'vart', 'elotte', 'utana', 'latszik_elotte',
                   'latszik_utana', 'bizonyitek']]
             + [[p['lanc'], p['strong'], p['ma'], p['helyes'], p['jelleg'], p['vart'], p['elotte'], k,
                 'igen' if jo(p, p['elotte']) else 'nem', 'igen' if jo(p, k) else 'nem', p['bizonyitek']]
                for p, k in eredmeny])
