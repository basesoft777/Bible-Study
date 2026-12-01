"""MÉRŐÉPÍTÉS, HELYI KERÜLŐ (D28) — nem commitolandó, nem a javítás része.
A kizart.py arány-ága (vizsgált/hely <= 10): a ValueError helyett helyi helyőrző sablonsor (k3.kov.szorzo),
a régi generátor (olvasoi_kovetkeztetes.kizart_uj) mondatának harmadik személyű alakjával. A szöveg javaslat,
nem jóváhagyott."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
gy = sys.argv[1]
CRLF, LF = chr(13) + chr(10), chr(10)

kod = gy + '/eszkozok/lapgen/megjelenites/md/kizart.py'
t = open(kod, encoding='utf-8', newline='').read().replace(CRLF, LF)
regi = """        if round(arany) <= konfig.KIZART_ATLAG_HATAR:
            raise ValueError('a 3. szakasz arány-mondata (legfeljebb %d-szeres arány) nincs leképezve'
                             % konfig.KIZART_ATLAG_HATAR)
        kov.append(ny.s('k3.kov.atlag', x=round(arany), v=vizsgalt, n=m.helyek))"""
uj = """        if round(arany) <= konfig.KIZART_ATLAG_HATAR:  # HELYI KERÜLŐ (D28), nem commitolandó
            from olvasoi_kovetkeztetes import _szorzo
            kov.append(ny.s('k3.kov.szorzo', szorzo=_szorzo(arany), v=vizsgalt, n=m.helyek))
        else:
            kov.append(ny.s('k3.kov.atlag', x=round(arany), v=vizsgalt, n=m.helyek))"""
assert t.count(regi) == 1
open(kod, 'w', encoding='utf-8', newline='').write(t.replace(regi, uj).replace(LF, CRLF))

tab = gy + '/adat/lapgen_sablonok.tsv'
sorok = open(tab, encoding='utf-8', newline='').read().split(LF)
i = next(k for k, s in enumerate(sorok) if s.startswith('k3.kov.atlag\t'))
minta = sorok[i].split('\t')
uj_sor = '\t'.join(['k3.kov.szorzo', '{szorzo} vers került vizsgálat alá, mint ahány hely a motívumhoz tartozik '
                    '({v}, illetve {n})', 'szorzo:lathato, v:szam, n:szam'] + minta[3:5] + ['-'])
assert len(uj_sor.split('\t')) == len(minta)
sorok.insert(i + 1, uj_sor)
open(tab, 'w', encoding='utf-8', newline='').write(LF.join(sorok))
print('kizart kerülő: kód + 1 sablonsor;', uj_sor)
