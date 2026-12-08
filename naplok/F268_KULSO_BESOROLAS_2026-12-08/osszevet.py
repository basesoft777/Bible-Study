"""F268: a három külső modell besorolásának összevetése a miénkkel (naplok/F268_OLVASO_TERV.md 2.8-2.10).
Kimenet: OSSZEVETES.md. Egyetértés = azonos kell-érték (igen / nem); a „kérdéses” és a hiányzó sor eltérés.
A mi „kérdéses” kártyáink (vers.bsb, vers.nave, a szerkesztő dönt) külön sor, az egyetértés számába nem tartoznak.
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import kerdes as k  # noqa: E402

NEVEK = [('astra', 'GPT-6.2 Astra'), ('codex', 'GPT-5.3 Codex'), ('argon', 'Gemini 4 Argon')]
ERT = {'igen': 'igen', 'nem': 'nem', 'kérdéses': 'kérdéses', 'kerdeses': 'kérdéses'}


def tsv_blokk(szoveg):
    """kartya -> (kell, utak, indok); az első érvényes fejléc utáni, tabulátoros sorok."""
    ki = {}
    for sor in szoveg.split('\n'):
        c = sor.rstrip('\r').split('\t')
        if len(c) < 3:
            continue
        kid = c[0].strip().strip('`| ')
        kell = ERT.get(c[1].strip().lower())
        if kell is None or not re.match(r'^[a-z]+\.[\w@.]+$', kid):
            continue
        ki[kid] = (kell, c[2].strip(), ' '.join(x.strip() for x in c[3:]).strip())
    return ki


def szakasz(szoveg, kezdo):
    """a válasz szöveges (nem TSV) részéből egy számozott pont: 2. (hiány) vagy 3. (a 10 kártya)"""
    m = re.search(kezdo, szoveg)
    return m


def rovid(s, n=90):
    s = s.strip().replace('|', '/')
    return s if len(s) <= n else s[:n - 1] + '…'


def main():
    ter = k.terv_adatok()
    valasz, fejlec = {}, {}
    for nev, _ in NEVEK:
        ut = os.path.join(ITT, f'{nev}_valasz.md')
        if not os.path.exists(ut):
            continue
        sz = k.olvas(ut)
        valasz[nev] = tsv_blokk(sz)
        m = re.match(r'<!-- proveniencia: (.*) -->', sz)
        fejlec[nev] = m.group(1) if m else ''
        valasz[nev + '_szoveg'] = sz
    nevek = [(n, c) for n, c in NEVEK if n in valasz]
    kartyak = sorted(ter)
    dontendo = [x for x in kartyak if ter[x]['kell'] == 'kérdéses']
    ertekelt = [x for x in kartyak if x not in dontendo]
    sor = []
    mind3, legalabb2_elter = [], []
    egyen = {n: 0 for n, _ in nevek}
    hianyzik = {n: 0 for n, _ in nevek}
    for x in ertekelt:
        mi = ter[x]['kell']
        itelet = {}
        for n, _ in nevek:
            v = valasz[n].get(x)
            if v is None:
                hianyzik[n] += 1
            itelet[n] = v
            if v is not None and v[0] == mi:
                egyen[n] += 1
        if all(itelet[n] is not None and itelet[n][0] == mi for n, _ in nevek):
            mind3.append(x)
        elter = [n for n, _ in nevek if itelet[n] is None or itelet[n][0] != mi]
        if len(elter) >= 2:
            legalabb2_elter.append((x, mi, itelet, elter))
    out = []
    out.append(f'# F268: a kártyák útbesorolása, három külső modell és a mi besorolásunk összevetése\n')
    out.append(f'**Lelet:** a {len(ertekelt)} eldöntött kártyából mindhárom modell **{len(mind3)}** kártyán ért egyet velünk '
               f'({100*len(mind3)/len(ertekelt):.1f}%); legalább kettő eltér tőlünk **{len(legalabb2_elter)}** kártyán. '
               f'Modellenként az egyetértés: ' + ', '.join(f'{c} {egyen[n]}/{len(ertekelt)}' for n, c in nevek) +
               f'. A szerkesztőre váró {len(dontendo)} kártya (' + ', '.join(f'`{x}`' for x in dontendo) +
               ') külön sor, nem számít bele.\n')
    out.append('Egyetértés = azonos „kell” érték (igen / nem). A modell „kérdéses” értéke és a hiányzó TSV-sor eltérésnek számít. '
               'A mi oldalunk: `naplok/F268_OLVASO_TERV.md` 2.8–2.10. A modellek vakon kapták a kérdést '
               '(a „Válaszoló kártya”, a „Megjegyzés”, a ★ és az indok nélkül); a szövegük: `<név>_valasz.md`.\n')
    out.append('## Modellek\n')
    out.append('| rövid név | proveniencia |\n|---|---|')
    for n, c in nevek:
        out.append(f'| {c} | {fejlec[n].replace("|", "/")} |')
    out.append('\nTSV-sorok modellenként: ' + ', '.join(f'{c} {sum(1 for x in kartyak if x in valasz[n])}/134 (hiányzik az eldöntöttek közül: {hianyzik[n]})' for n, c in nevek) + '\n')
    out.append('## Kártyák, ahol legalább két modell eltér tőlünk\n')
    out.append('| kártya | mi | ' + ' | '.join(c for _, c in nevek) + ' |\n|---|---|' + '---|' * len(nevek))
    for x, mi, itelet, elter in legalabb2_elter:
        cellak = []
        for n, _ in nevek:
            v = itelet[n]
            cellak.append('(nincs sor)' if v is None else f'{v[0]}; {v[1] or "–"}: {rovid(v[2])}')
        out.append(f'| `{x}` | {mi}' + (f' ({ter[x]["utak"]})' if mi == 'igen' else '') + ' | ' + ' | '.join(cellak) + ' |')
    out.append('\n## A szerkesztőre váró kártyák (a modellek ítélete)\n')
    for x in dontendo:
        out.append(f'- `{x}`: ' + '; '.join(f'{c}: {valasz[n][x][0] if x in valasz[n] else "nincs sor"}' for n, c in nevek))
    out.append('\n## Hiányzó út vagy útkérdés, amire a modell szerint nincs kártya (modellenként, a válasz 2. pontja)\n')
    for n, c in nevek:
        sz = valasz[n + '_szoveg']
        m = re.search(r'(?ms)^(?:#+\s*|\*\*)\s*2[.)].*?(?=^(?:#+\s*|\*\*)\s*3[.)])', sz)
        out.append(f'### {c}\n')
        out.append((m.group(0).strip() if m else '(a 2. pont nem azonosítható a válaszban; l. a `' + n + '_valasz.md`-t)') + '\n')
    out.append('## A modellek 10-10 „leggazdagabb” kártyája (a válasz 3. pontja)\n')
    for n, c in nevek:
        sz = valasz[n + '_szoveg']
        m = re.search(r'(?ms)^(?:#+\s*|\*\*)\s*3[.)].*?(?=^(?:kartya\t|```|#+\s*4)|\Z)', sz)
        out.append(f'### {c}\n')
        out.append((m.group(0).strip() if m else '(a 3. pont nem azonosítható; l. a `' + n + '_valasz.md`-t)') + '\n')
    with open(os.path.join(ITT, 'OSSZEVETES.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f'mind3: {len(mind3)}/{len(ertekelt)}; legalább 2 eltér: {len(legalabb2_elter)}; ' +
          ', '.join(f'{n} {egyen[n]}' for n, _ in nevek))


if __name__ == '__main__':
    main()
