#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a Perseus-előtag javítása (DT-F241kac): a két tanú, a függvény viselkedése és a tárolt csere-lista.

    python naplok/BEOLVASZTAS/tobbi/teszt_lsj_elotag.py

Csak olvas. TSV-olvasás split('\\t') (a csv modul nélkül).
"""
import os
import re
import sys
import unicodedata
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path.insert(0, os.path.join(ROOT, 'eszkozok'))
import lsj_elotag as EL  # noqa: E402

GOROG = r'[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]'
SZO = re.compile(r'%s+(?:-%s+)*' % (GOROG, GOROG))
KOTOJELES = re.compile(r'(?<!%s)(%s+(?:-%s+)*)-(%s+)' % (GOROG, GOROG, GOROG, GOROG))

# A címszóétól eltérő előtagú, de HELYES kötőjeles alakok a csere-listában (kézi átnézés, claude-sonnet-5-6, 2026-12-24):
# igekötős összetétel, a ταῦτα morfémahatára, ill. etimológiai tő.
HELYES = {('G0138', 'ἀν-αιλῆθαι'), ('G0573', 'δι-πλόος'), ('G1097', 'ἀνα-γνώοντι'), ('G2908', 'κρέτ-ψων'),
          ('G2908', 'κάρτ-ψων'), ('G2909', 'κρέτ-ψων'), ('G2909', 'κάρτ-ψων'), ('G3778', 'τα-υ-τα'),
          ('G4072', 'δι-έπτατο'), ('G4072', 'ἐκ-πτόμενος'), ('G4072', 'κατ-έπτατο'), ('G4072', 'ἀν-επτάμαν'),
          ('G4072', 'προσ-έπτατο')}


def alap(s):
    """Ékezet- és hosszúságjel nélkül, kisbetűvel."""
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().replace('ς', 'σ')


def sorok(ut):
    with open(ut, encoding='utf-8-sig') as f:
        adat = [s.rstrip('\r') for s in f.read().split('\n') if s and not s.startswith('#')]
    fej = adat[0].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in adat[1:]]


class KetTanu(unittest.TestCase):
    def test_tagnt_lemma_a_megnevezett_helyen(self):
        tagnt = {(r['Igehely'], r['Strong-szám'], unicodedata.normalize('NFC', r['Szótő']))
                 for r in sorok(os.path.join(ROOT, 'konkordancia', 'TAGNT_kivonat.tsv'))}
        strongja = {r['strong']: r['tagnt_strong'] or r['strong'] for r in sorok(os.path.join(ITT, 'lsj_elotag.tsv'))}
        for s, (_h, _j, hely, lemma, _c) in EL.javitasok().items():
            self.assertIn((hely, strongja[s], unicodedata.normalize('NFC', lemma)), tagnt, s)

    def test_a_javitott_elotag_a_cimszo_es_a_lemma_elotagja(self):
        for s, (hibas, jo, _hely, lemma, cimszo) in EL.javitasok().items():
            if EL.fajta(s) == 'szokoz':
                self.assertEqual(jo.replace(' ', ''), hibas, '%s: a két alak csak szóközben tér el' % s)
                self.assertIn(' ', jo, s)
                continue
            elotag, utan = jo.split('-', 1)
            self.assertEqual(hibas.rsplit('-', 1)[1], utan, '%s: a kötőjel utáni rész változatlan' % s)
            self.assertTrue(alap(cimszo).startswith(alap(elotag)), (s, cimszo, elotag))
            self.assertTrue(alap(lemma).startswith(alap(elotag)), (s, lemma, elotag))


class Javit(unittest.TestCase):
    def test_egyszer_javit_masodszor_nem_valtoztat(self):
        for s, (hibas, jo, *_t) in EL.javitasok().items():
            uj = EL.javit(s, 'a, %s b' % hibas)
            self.assertEqual(uj, 'a, %s b' % jo)
            self.assertEqual(EL.javit(s, uj), uj)
            self.assertEqual(EL.nyers(s, uj), 'a, %s b' % hibas)
            self.assertEqual(EL.nyers(s, 'a, %s b' % hibas), 'a, %s b' % hibas)
            megj = EL.indoklas(s, 'ok.')
            self.assertEqual(EL.indoklas(s, megj), megj)

    def test_megvaltozott_forrasnal_megall(self):
        for rossz in ('más szöveg', 'ἐπιγενν-γίνομαι és ἐπιγενν-γίνομαι'):
            with self.assertRaises(EL.ElotagHiba):
                EL.javit('G1920', rossz)

    def test_mas_strong_valtozatlan(self):
        self.assertEqual(EL.javit('G0026', 'ἐπιγενν-γίνομαι'), 'ἐπιγενν-γίνομαι')
        self.assertIsNone(EL.tanu('G0026'))


class CsereLista(unittest.TestCase):
    def test_nincs_javitatlan_es_nyitott_sor(self):
        lista = {r['kulcs'].partition('=')[2]: r for r in sorok(os.path.join(ITT, 'lsj_csere_irhato.tsv'))}
        self.assertFalse(set(EL.nyitott()) & set(lista), 'a nyitott sor nem írható be')
        for s, (hibas, jo, hely, lemma, _c) in EL.javitasok().items():
            r = lista[s]
            self.assertNotIn(hibas, r['uj'], s)
            self.assertIn(jo, r['uj'], s)
            self.assertIn('TAGNT::%s::igazol::%s' % (hely, lemma), r['tanuk'], s)

    def test_a_cimszotol_eltero_elotagu_alakok_mind_nevvel_allnak(self):
        talalt = set()
        for r in sorok(os.path.join(ITT, 'lsj_csere_irhato.tsv')):
            s, t = r['kulcs'].partition('=')[2], r['uj']
            cimszo = alap(SZO.search(t[t.index('tárgyalja.') + 10 if t.startswith('Az LSJ-ben') else 0:]).group(0)
                          .replace('-', ''))
            for m in KOTOJELES.finditer(t):
                if not cimszo.startswith(alap(m.group(1).replace('-', ''))):
                    talalt.add((s, m.group(0)))
        self.assertEqual(talalt, HELYES)


if __name__ == '__main__':
    unittest.main()
