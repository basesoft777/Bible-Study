"""BDB héber szórend: a `jelolt_marad` tételek közül hány jelenik meg generált lapon (DT445 B, 2. lépés (a)).

Proveniencia: scope=adat/bdb_forras_javitas.tsv heber_sorrend jelolt_marad × lexikon/*.md + generalt_proba/**/*.md
| forras=eszkozok/bdb_heber_jelolt_lapon_meres.py | ts=<a futás napja>

Kimenet: naplok/BDB_HEBER_JELOLT_LAPON_2026-12-10.tsv. Csak héber futamot számol (legalább 2 szó, 4 héber betű): a sziglumsorok
(„ᵑ6 ᵐ5”) nem héber szöveg. A találat az NFD-s forrásalak szó szerinti előfordulása a lap szövegében.
"""
import sys
import glob
import re
import unicodedata
import datetime
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

HEB = re.compile('[א-ת]')
KIMENET = 'naplok/BDB_HEBER_JELOLT_LAPON_2026-12-10.tsv'


def nfd(s):
    return unicodedata.normalize('NFD', s)


def lapok():
    return sorted(set(glob.glob('lexikon/*.md') + glob.glob('generalt_proba/**/*.md', recursive=True)))


def main():
    szovegek = {}
    for p in lapok():
        szovegek[p] = nfd(open(p, encoding='utf-8').read())
    sorok = []
    with open('adat/bdb_forras_javitas.tsv', encoding='utf-8') as f:
        for l in f:
            if l.startswith('#') or l.startswith('strong\t') or not l.strip():
                continue
            p = l.rstrip('\n').split('\t')
            if len(p) > 9 and p[3] == 'heber_sorrend' and p[8] == 'jelolt_marad':
                sorok.append(p)
    talalt = []
    heber = 0
    for p in sorok:
        alak = nfd(p[6]).strip()
        if len(HEB.findall(alak)) < 4 or len(alak.split()) < 2:
            continue
        heber += 1
        lp = [k for k, v in szovegek.items() if alak in v]
        if lp:
            talalt.append((p, lp))
    ts = datetime.date.today().isoformat()
    with open(KIMENET, 'w', encoding='utf-8', newline='') as ki:
        ki.write('strong\tsorszam\tbdb_id\tszo_sorszam\telofordulas\tforras_alak\tjavasolt_alak\tlapok\tproveniencia\n')
        for p, lp in talalt:
            jav = p[9].split('a szabály javaslata: ')[-1] if 'a szabály javaslata: ' in p[9] else ''
            ki.write('\t'.join([p[0], p[1], p[2], p[4], p[5], p[6], jav, ';'.join(lp),
                                'scope=%s | forras=eszkozok/bdb_heber_jelolt_lapon_meres.py | ts=%s' % (p[0], ts)]) + '\n')
    print('jelolt_marad összesen:', len(sorok), '| ebből héber futam:', heber, '| lapon megjelenő:', len(talalt),
          '| érintett Strong:', len({p[0] for p, _ in talalt}), '| lapok:', len(szovegek))


main()
