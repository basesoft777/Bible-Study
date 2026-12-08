"""F268, 2. kör: a három külső modell lekérdezés- és mockup-elem-besorolásának összevetése a miénkkel
(naplok/F268_OLVASO_TERV.md 3b és 3.). Kimenet: OSSZEVETES2.md.
Egyezés lekérdezésnél: azonos „hely” (olvasó / lexikonlap / kizárandó); a mi „olvasó + lexikonlap” sorunk bármelyiket
elfogadja; a mi „a mockupon dől el” sorunk (P10) a modell „kérdéses” értékével egyezik.
Egyezés elemnél: azonos „sors” (marad / nem kell / kérdéses); a mi „a mockupon” sorunk (FM31) = kérdéses.
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import kerdes as k  # noqa: E402
sys.path.insert(0, ITT)  # a régi módszer-mappa is tartalmaz kerdes2.py-t
import kerdes2 as k2  # noqa: E402

NEVEK = [('astra', 'GPT-6.2 Astra'), ('codex', 'GPT-5.3 Codex'), ('argon', 'Gemini 4 Argon')]
HELY = {'olvasó': 'olvasó', 'olvaso': 'olvasó', 'lexikonlap': 'lexikonlap', 'kizárandó': 'kizárandó',
        'kizarando': 'kizárandó', 'kizárva': 'kizárandó', 'kérdéses': 'kérdéses', 'kerdeses': 'kérdéses'}
SORS = {'marad': 'marad', 'nem kell': 'nem kell', 'kérdéses': 'kérdéses', 'kerdeses': 'kérdéses'}


def blokk(szoveg, azon, ertek):
    ki = {}
    for sor in szoveg.split('\n'):
        c = sor.rstrip('\r').split('\t')
        if len(c) < 3:
            continue
        kid = c[0].strip().strip('`| ')
        v = ertek.get(c[1].strip().lower())
        if v is not None and re.match(azon, kid):
            ki[kid] = (v, c[2].strip(), ' '.join(x.strip() for x in c[3:]).strip())
    return ki


def rovid(s, n=80):
    s = s.strip().replace('|', '/')
    return s if len(s) <= n else s[:n - 1] + '…'


def egyezik_lek(mi, modell):
    if mi['nyers'].startswith('olvasó + lexikonlap'):
        return modell in ('olvasó', 'lexikonlap')
    return modell == mi['hely']


def main():
    lek = k2.lekerdezesek()
    elem = k2.elemek()
    sz, lv, ev, fej = {}, {}, {}, {}
    for n, _ in NEVEK:
        ut = os.path.join(ITT, f'{n}_valasz2.md')
        if not os.path.exists(ut):
            continue
        sz[n] = k.olvas(ut)
        lv[n] = blokk(sz[n], r'^P\w+$', HELY)
        ev[n] = blokk(sz[n], r'^FM\d+[ab]?$', SORS)
        m = re.match(r'<!-- proveniencia: (.*) -->', sz[n])
        fej[n] = m.group(1) if m else ''
    nevek = [(n, c) for n, c in NEVEK if n in sz]
    out = []

    def kor(lista, valasz, egyez, elotag):
        mind3, eltero, per = [], [], {n: 0 for n, _ in nevek}
        for kid, nev, _x, mi in lista:
            el = {}
            for n, _ in nevek:
                v = valasz[n].get(elotag + kid)
                el[n] = v
                if v is not None and egyez(mi, v[0]):
                    per[n] += 1
            ok = [n for n, _ in nevek if el[n] is not None and egyez(mi, el[n][0])]
            if len(ok) == len(nevek):
                mind3.append(kid)
            if len(nevek) - len(ok) >= 2:
                eltero.append((kid, nev, mi, el))
        return mind3, eltero, per

    m_l, e_l, p_l = kor(lek, lv, egyezik_lek, 'P')
    m_e, e_e, p_e = kor(elem, ev, lambda mi, v: v == mi['sors'], '')
    out.append('# F268, 2. kör: a lekérdezések és a mockup-elemek útbesorolása, három külső modell és a mi besorolásunk\n')
    out.append(f'**Lelet:** a 29 lekérdezésből mindhárom modell **{len(m_l)}** soron ért egyet a 3b-vel ({100*len(m_l)/29:.0f}%), '
               f'legalább kettő eltér **{len(e_l)}** soron; a 47 mockup-elemből mindhárom **{len(m_e)}** elemen egyezik a 3. szakasszal '
               f'({100*len(m_e)/47:.0f}%), legalább kettő eltér **{len(e_e)}** elemen. Modellenként: lekérdezés '
               + ', '.join(f'{c} {p_l[n]}/29' for n, c in nevek) + '; elem ' + ', '.join(f'{c} {p_e[n]}/47' for n, c in nevek) + '.\n')
    out.append('Egyezés lekérdezésnél: azonos „hely” (olvasó / lexikonlap / kizárandó); a mi „olvasó + lexikonlap” soraink (P11, P13) bármelyiket '
               'elfogadják; a mi „a mockupon dől el” sorunk (P10) a „kérdéses”-sel egyezik; a mi „olvasó, részben” soraink (P20, P22) „olvasó”-nak számítanak. '
               'Elemnél: azonos „sors” (marad / nem kell / kérdéses; a mi „a mockupon” sorunk, FM31 = kérdéses). A hiányzó TSV-sor eltérés. '
               'Az útkérdések egyezését nem pontoztam; a sorokban látszanak. A modellek vakon kapták a kérdést (osztály, hely, hordozott kártya, sors és megjegyzés nélkül).\n')
    out.append('## Modellek\n')
    for n, c in nevek:
        out.append(f'- {c}: {fej[n].replace("|", "/")}; TSV-sor: lekérdezés {len(lv[n])}/29, elem {len(ev[n])}/47')
    out.append('\n## Lekérdezések, ahol legalább két modell eltér a 3b-től\n')
    out.append('| pont | lekérdezés | mi (hely; út) | ' + ' | '.join(c for _, c in nevek) + ' |\n|---|---|---|' + '---|' * len(nevek))
    for kid, nev, mi, el in e_l:
        cs = ['(nincs sor)' if el[n] is None else f'{el[n][0]}; {el[n][1] or "–"}: {rovid(el[n][2])}' for n, _ in nevek]
        out.append(f'| {kid} | {rovid(nev, 50)} | {mi["nyers"]}; {mi["utak"]} | ' + ' | '.join(cs) + ' |')
    out.append('\n## Mockup-elemek, ahol legalább két modell eltér a 3. szakasztól\n')
    out.append('| elem | megnevezés | mi (sors; út) | ' + ' | '.join(c for _, c in nevek) + ' |\n|---|---|---|' + '---|' * len(nevek))
    for kid, nev, mi, el in e_e:
        cs = ['(nincs sor)' if el[n] is None else f'{el[n][0]}; {el[n][1] or "–"}: {rovid(el[n][2])}' for n, _ in nevek]
        out.append(f'| {kid} | {rovid(nev, 50)} | {mi["sors"]}; {mi["utak"]} | ' + ' | '.join(cs) + ' |')
    out.append('\n## Hiányzó elem vagy lekérdezés, amire egy útnak szüksége volna (modellenként, a válasz szövege a TSV előtt)\n')
    for n, c in nevek:
        pre = re.split(r'(?m)^(?:```|lekerdezes\t|elem\t)', sz[n])[0]
        pre = re.sub(r'^<!--.*?-->\n', '', pre, flags=re.S).strip()
        out.append(f'### {c}\n\n{pre}\n')
    with open(os.path.join(ITT, 'OSSZEVETES2.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f'lekérdezés mind3 {len(m_l)}/29, elteres>=2 {len(e_l)}; elem mind3 {len(m_e)}/47, eltérés>=2 {len(e_e)}; '
          + ', '.join(f'{n} {p_l[n]}/{p_e[n]}' for n, _ in nevek))


if __name__ == '__main__':
    main()
