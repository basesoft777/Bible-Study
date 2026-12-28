#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241_KI23_26_sece_elem.py — a SECE héber kötetének görög megfelelő-listájában álló hét, tanú nélküli elem számlálója.

Az ok: a SECE (konkordancia/SECE_H_teljes.tsv) `Greek:` listája olyan görög szót is felsorol, amelyet a Septuaginta az adott
héber szó egyetlen versében sem hoz, vagy hoz, de nem a szó fordításaként. A lista rögzített (`lista` hatókör): hat elem a két
lap (HAMART-001, ISTENTISZT-001) olvasásán derült ki, a hetedik (H7451 ἐχθρός) a számláló független mérésén (DT-F241dnn). Versenként méri, hány versben áll együtt a héber Strong-szám (TAHOT) és a
görög szó (LXX_OS), és hány elem marad a listán az adat/sece_javitas.tsv üres `javitott_alak`-ú sorai után.

Futtatás: python naplok/F241_KI23_26_sece_elem.py [--elott]   (az utolsó kiírt egész szám a listán maradt hibás elemek száma;
`--elott`: a javítótábla nélkül)."""
import glob
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# (héber Strong, görög elem, a megengedett együttállás: az itt megnyitott versekben az elem nem az ige fordítása)
ELEMEK = (('H0056', 'ἰδού', 2), ('H0056', 'πλήν', 0), ('H0779', 'γυμνός', 0), ('H0779', 'πτωχός', 0),
          ('H0779', 'ταπεινός', 0), ('H7451', 'ἀρκέω', 0),
          ('H7451', 'ἐχθρός', 17))


def nfc(s):
    return unicodedata.normalize('NFC', s)


def sorok(*ut):
    with open(os.path.join(GY, *ut), encoding='utf-8') as f:
        return [s.rstrip('\n').split('\t') for s in f if s.strip() and not s.startswith('#')]


def main():
    heber = {}
    for m in sorok('konkordancia', 'TAHOT_kivonat.tsv'):
        heber.setdefault(m[1][:5], set()).add(m[0])
    gorog = {}
    for ut in glob.glob(os.path.join(GY, 'konkordancia', 'LXX_OS', '*.tsv')):
        for m in sorok(ut):
            if len(m) > 7:
                gorog.setdefault(nfc(m[7]), set()).add(m[2])
    javitas = {} if '--elott' in sys.argv else {(m[0], nfc(m[1])): m[2] for m in sorok('adat', 'sece_javitas.tsv')[1:]}
    lista = {m[0]: m[2] for m in sorok('konkordancia', 'SECE_H_teljes.tsv')}
    maradt = 0
    for strong, elem, megengedett in ELEMEK:
        mezo = re.search(r'Greek: (.*?) Derivation:', lista[strong])
        benne = mezo is not None and nfc(elem) in [nfc(x.strip()) for x in mezo.group(1).split(',')]
        egyutt = sorted(heber[strong] & gorog.get(nfc(elem), set()))
        if len(egyutt) != megengedett:
            sys.exit('MEGÁLL: %s %s együttállása %d, várt %d' % (strong, elem, len(egyutt), megengedett))
        el = benne and javitas.get((strong, nfc(elem)), elem) != ''
        maradt += el
        print('%s %s | vers: %d | együtt: %d %s | a listán: %s' % (strong, elem, len(heber[strong]), len(egyutt), ', '.join(egyutt), 'igen' if el else 'nem'))
    print('a listán maradt hibás elem: %d' % maradt)


if __name__ == '__main__':
    main()
