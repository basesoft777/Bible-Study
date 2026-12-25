#!/usr/bin/env python
"""241 KI23.4, D98: a négy lap (HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001) görög szavaira eső nyitott Thayer-helyek
névsora. A szólista a lapgenerátoré (gerinc és perem, `ellenoriz.lap_strongok` módszere), a helyek: `nyitott_nev_szerint.tsv`
(szöveg), az `osz_szamozas_atvaltas.tsv` `nyitott` sorai, a két hamis versszám (G2007, G2409), a cikkben ki nem írható helyek
és az `ures_zarojel_nyitott.tsv` 346 üres zárójele.
A `szint`: `szolista` (a lap saját szava) vagy `emlites` (a szám a kész lap más helyén áll).
Kimenet: nyitott_negy_lap.tsv."""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
# a cikk kiírásában név szerint nyitott helyek (a kódoló mérése a beírt szövegen, 2026-12-24)
KIIRAS = (('G1096', 'sz15', 'Zsolt 68:23 (két sor)', 'a pár másik tagja tartalmazza, a szám kiírása marad'),
          ('G2620', '', 'Jer 50:11', 'kettőzött hivatkozás marad'), ('G3863', '', 'Zsolt 37:1, 7', 'kettőzött hivatkozás marad'),
          ('G3886', '', 'Jer 27:43', 'kettőzött hivatkozás marad'))


def tabla(nev):
    with open(os.path.join(ITT, nev), encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip('\r') and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def main():
    import ellenoriz as E
    import general as G
    import lexikon_general as LG
    _, sorok = G.tsv_beolvas(os.path.join(GY, 'adat', 'elofordulasok.tsv'))
    idk = G.elofordulasok_id_szerint(sorok)
    lapja = collections.defaultdict(set)
    for m in LAPOK:
        tok = LG.motivum_strong_tokenek(idk.get(m, []))
        for t in list(tok) + list(LG.rokon_szavak_strongok(idk.get(m, []), tok)):
            lapja[E._strong_padded(t)].add(m)
    emlit = collections.defaultdict(set)
    for m in LAPOK:
        with open(os.path.join(GY, 'lexikon', m + '_TUDOMANYOS.md'), encoding='utf-8') as f:
            for n in re.findall(r'\bG(\d{1,4})\b', f.read()):
                emlit['G%04d' % int(n)].add(m)
    for m in LAPOK:
        g = sorted(k for k, v in lapja.items() if m in v and str(k).startswith('G'))
        print('%s: %d görög szó' % (m, len(g)))
        if not any(m in v for v in lapja.values()):
            sys.exit('HIBA: üres szólista: ' + m)
    helyek = [(r['strong'], r['szakasz'], r['osztaly'], r['regi'] or '-', r['ok'], r['nyelv']) for r in tabla('nyitott_nev_szerint.tsv')]
    helyek += [(r['strong'], 'sz' + r['szakasz'], 'versszam', r['thayer_szam'], r['megjegyzes'] or 'két ítélet nem egyezik', 'link')
               for r in tabla('osz_szamozas_atvaltas.tsv') if r['teendo'] == 'nyitott']
    helyek += [(s, '', 'hamis_versszam', '-', 'kapitányi döntés 8.: nyitva marad', 'hu+en') for s in ('G2007', 'G2409')]
    helyek += [(s, sz, 'kiiras', h, ok, 'cikk') for s, sz, h, ok in KIIRAS]
    helyek += [(r['strong'], r['szakasz'], 'ures_zarojel', r['kornyezet'], 'a nyers forrásban is üres zárójel; nyitva a kiadás utánra', 'hu+en')
               for r in tabla('ures_zarojel_nyitott.tsv')]
    ki = [(szint, ';'.join(m for m in LAPOK if m in hol[h[0]])) + h
          for szint, hol in (('szolista', lapja), ('emlites', emlit)) for h in helyek
          if h[0] in hol and not (szint == 'emlites' and h[0] in lapja)]
    with open(os.path.join(ITT, 'nyitott_negy_lap.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: naplok/BEOLVASZTAS/thayer/nyitott_negy_lap.py — kézzel nem szerkesztendő (D98)\n')
        for s in [('szint', 'lap', 'strong', 'szakasz', 'osztaly', 'regi', 'ok', 'nyelv')] + ki:
            f.write('\t'.join(s) + '\n')
    print('nyitott hely összesen: %d; a négy lap saját szavain: %d, a lapokon említett szavakon: %d'
          % (len(helyek), sum(x[0] == 'szolista' for x in ki), sum(x[0] == 'emlites' for x in ki)))
    for s in ki:
        print(*s[:6], sep=' | ')


if __name__ == '__main__':
    main()
