#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lista_keszit.py — a kiadás előtti adatjavítás Thayer-tételei (F241-KI18) a közös beolvasztó Csere-TSV alakjában.

Hét görög alak három szócikkben (G5351, G1311, G1941), cellánként egyszer: az angol szakasz (`adat/thayer_szakaszok.tsv` sz2) és a
magyar fordítás két cellája (`adat/forditasok.tsv` Thayer `sz2`, `teljes`). A mai alaknak a cellában pontosan egyszer kell állnia.
Futtatás a repó gyökeréből, a beírás előtti fán:  python naplok/BEOLVASZTAS/kiadas_elott/lista_keszit.py"""
import hashlib
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, 'eszkozok/beolvaszto')
import beolvaszt as B  # noqa: E402

KI = 'naplok/BEOLVASZTAS/kiadas_elott/csere/thayer.tsv'
TS = '2026-12-28'
# (Strong, régi, új, ok, tanúk, a megnézett helyek, indok)
TETELEK = (
    ('G5351', 'ἔθη', 'ἤθη', 'betucsere', 'TAGNT::1Kor 15:33::igazol::ἤθη ;; MACULA_GOROG::1Kor 15:33::igazol::ἤθη', '1Kor 15:33',
     'az 1Kor 15:33 szava ἤθη („erkölcsök”), nem ἔθη („szokások”); a G5543 szakasza is ἤθη χρηστά-t ír'),
    ('G5351', 'ἐφθειρα', 'ἔφθειρα', 'ekezet', 'LSJ::G5351::igazol::ἔφθειρα ;; LXX_OS::1Krón 20:1::igazol::ἔφθειραν', '1Krón 20:1',
     'hiányzó ékezet; az 1. aorisztosz ἔφθειρα'),
    ('G1311', 'διεφθειρα', 'διέφθειρα', 'ekezet', 'LSJ::G1311::igazol::διέφθειρα ;; LXX_OS::2Sám 11:1::igazol::διέφθειραν', '2Sám 11:1',
     'hiányzó ékezet; az 1. aorisztosz διέφθειρα'),
    ('G1311', 'διεφθαρμενος', 'διεφθαρμένος', 'ekezet', 'LSJ::G1311::igazol::διεφθαρμένος ;; TAGNT::1Tim 6:5::igazol::διεφθαρμένων', '1Tim 6:5',
     'hiányzó ékezet; a perfektum participium διεφθαρμένος'),
    ('G1311', 'διεφθαρην', 'διεφθάρην', 'ekezet', 'LSJ::G1311::igazol::διεφθάρησαν ;; TAGNT::Jel 8:9::igazol::διεφθάρησαν', 'Jel 8:9',
     'hiányzó ékezet; a tanúk ugyanennek a 2. aorisztosznak a többes 3. személyét hozzák'),
    ('G1941', 'ἐπεκαλεσα', 'ἐπεκάλεσα', 'ekezet', 'TAGNT::Mt 10:25::igazol::ἐπεκάλεσαν ;; MACULA_GOROG::Mt 10:25::igazol::ἐπεκάλεσαν', 'Mt 10:25',
     'hiányzó ékezet; az 1. aorisztosz ἐπεκάλεσα'),
    ('G1941', 'ἐπικεκλητο', 'ἐπικέκλητο', 'ekezet', 'TAGNT::ApCsel 26:32::igazol::ἐπεκέκλητο ;; MACULA_GOROG::ApCsel 26:32::igazol::ἐπεκέκλητο',
     'ApCsel 26:32', 'hiányzó ékezet; Thayer itt az augmentum nélküli alakot (Lachmann) közli, ezért a szó eleje marad: a tanúk az ékezet helyét '
     'igazolják, az ἐπι- kezdetet nem'),
)
KERES = 'nem_keresheto: nem héber szó változik: görög szó vagy ékezet'


def main():
    tablak = B.Tablak('.')
    allapot, ki = {}, []
    for strong, regi, uj, ok, tanuk, helyek, indok in TETELEK:
        fk = 'szotar=Thayer|strong=%s|entry_id=G%d|jelentes_szam=%%s|mezo=forditas_hu' % (strong, int(strong[1:]))
        for tabla, kulcs, mezo in (('adat/thayer_szakaszok.tsv', 'strong=%s|sorszam=2' % strong, 'szoveg'),
                                   (B.FORDITASOK, fk % 'sz2', 'forditas_hu'), (B.FORDITASOK, fk % 'teljes', 'forditas_hu')):
            t = tablak.tabla(tabla)
            cella = t.cella(t.keres(kulcs), mezo)
            mai = allapot.get((tabla, kulcs), cella)
            assert mai.count(regi) == 1, (tabla, kulcs, regi, mai.count(regi))
            allapot[tabla, kulcs] = mai.replace(regi, uj)
            ki.append((tabla, kulcs, mezo, '1/1', regi, uj, ok, tanuk, 'kiadás előtti adatjavítás (a szerkesztő, %s: „Igen, így mehet”): %s' % (TS, indok),
                       'scope=%s | forras=naplok/BEOLVASZTAS/kiadas_elott/lista_keszit.py, a KI18 célzott Thayer-keresése | ts=%s' % (strong, TS),
                       'hibas::%s::%s' % (helyek, KERES), hashlib.sha1(cella.encode('utf-8')).hexdigest()))
    with open(KI, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: naplok/BEOLVASZTAS/kiadas_elott/lista_keszit.py — kézzel nem szerkesztendő; lánc: kiadas_elott\n')
        f.write('\n'.join('\t'.join(s) for s in [B.CSERE_OSZLOPOK + ('regi_proba', 'cella_hash')] + ki) + '\n')
    print('%d csere, %d cella: %s' % (len(ki), len(allapot), KI))


if __name__ == '__main__':
    main()
