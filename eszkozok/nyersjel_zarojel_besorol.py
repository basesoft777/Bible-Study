"""nyersjel_zarojel_besorol.py — a páratlan zárójeles BDB/Thayer-szakaszok szakasz-szintű besorolása (F0.81 D, N255).

A `nyersjel_meres.py` szócikk-szinten sorol (`forrasban_is` / `csak_forditasban`). Az „entry-szinten csak a fordításban páratlan” szócikkek
nagy része valójában a szakaszhatár műterméke: a zárójel a szakasz-szeleten átnyúlik, az angol szakasz maga is páratlan. Ez az eszköz
a hibás szakaszokat (szótár, Strong, kulcs) három osztályba teszi:

  szakaszhatar     az angol szakasz is páratlan, ugyanannyival ((nyitó, záró) párok egyeznek): a magyar a forrás állapotát követi
  eltero_a_forrastol  az angol szakasz is páratlan, de a magyar zárójelszáma más: a fordítás is vétett (a forrás hibája nem mentség)
  fordítási hiba   az angol szakasz páros, a magyar nem: a fordítás vesztett / gyártott zárójelet; az altípus: hianyzo_zaro,
                   hianyzo_nyito, folos_zaro, folos_nyito, vegyes
  igazolt          a fordítási hibák közül az, amelyiknél a DT995-szabály (`nyersjel_zarojel_igazolo.py`: a „)” előtti utolsó szó
                   nyelvfüggetlen, mindkét nyelven egyszer áll, és az angolban „)” követi) a hiányzó „)” helyét egyértelműen adja

A beszúrt „(” és a törlés a DT995 szerint gépileg nem igazolható; ezek csak kézzel (vagy igazoló nélküli, mintán mért Batch-gel)
javíthatók. Az eszköz nem ír a táblákba; --ki a besorolás TSV-je.

Használat:
    python eszkozok/nyersjel_zarojel_besorol.py [--ki naplok/F0.81_D_zarojel_besorolas.tsv]
"""
import argparse
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)

INV = re.compile(r'[\d֐-׿Ͱ-Ͽἀ-῿]')


def osztaly(hu, en):
    """(osztály, altípus, igazolt horgonyok) egy szakasz magyar és angol szövegére; páros magyar szakaszra None."""
    hn, hz, en_n, en_z = hu.count('('), hu.count(')'), en.count('('), en.count(')')
    if hn == hz:
        return None
    if (hn, hz) == (en_n, en_z):
        return 'szakaszhatar', '', []
    if en_n != en_z:
        return 'eltero_a_forrastol', 'angol_is_paratlan', []     # az angol is páratlan, de a magyar más számú: a fordítás is vétett
    dn, dz = hn - en_n, hz - en_z
    if dn == 0 and dz < 0:
        alt = 'hianyzo_zaro'
    elif dz == 0 and dn < 0:
        alt = 'hianyzo_nyito'
    elif dn == 0 and dz > 0:
        alt = 'folos_zaro'
    elif dz == 0 and dn > 0:
        alt = 'folos_nyito'
    else:
        alt = 'vegyes'
    horgonyok = []
    if alt == 'hianyzo_zaro' and dz == -1:
        for m in re.finditer(r'([^\s()]+)\)', en):
            elo = m.group(1).rstrip(',;:.')
            if len(elo) < 2 or not INV.search(elo):
                continue

            def szo(x, elo=elo):
                return len(re.findall(r'(?<!\w)' + re.escape(elo) + r'(?!\w)', x))
            if szo(en) == 1 and szo(hu) == 1 and (elo + ')') not in hu:
                horgonyok.append(elo)
    return 'fordítási hiba', alt, horgonyok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ki', help='a szakasz-szintű besorolás TSV-je')
    a = ap.parse_args()
    import nyersjel_meres as M
    import nyersjel_zarojel_ellenor as E
    m = M.meres()
    T, EN = E.texts_()
    szamlalo, sorok = collections.Counter(), []
    for szt in ('BDB', 'Thayer'):
        for strong, lista in sorted(m[szt]['hibas'].items()):
            if not any(x[0] == 'ZAROJEL' for x in lista):
                continue
            ent = m[szt]['zarojel_besorolas'].get(strong, '')
            kulcsok = sorted({x[1] for x in lista if x[0] == 'ZAROJEL'})
            for k in kulcsok:
                hu, en = T.get((szt, strong, k)), EN.get((szt, strong, k))
                if hu is None or en is None:
                    szamlalo[(szt, ent, 'nincs_szoveg')] += 1
                    sorok.append([szt, strong, k, ent, 'nincs_szoveg', '', ''])
                    continue
                o = osztaly(hu, en)
                if o is None:
                    continue
                cl, alt, hg = o
                if cl == 'fordítási hiba' and len(hg) == 1:
                    cl = 'igazolt'
                szamlalo[(szt, ent, cl)] += 1
                sorok.append([szt, strong, k, ent, cl, alt, ';'.join(hg)])
    for kulcs in sorted(szamlalo):
        print('%s | szócikk: %s | szakasz: %s | %d' % (kulcs + (szamlalo[kulcs],)))
    if a.ki:
        with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write('# GENERÁLT: eszkozok/nyersjel_zarojel_besorol.py (F0.81 D) — kézzel nem szerkesztendő; a kulcs a mérő (szakasz, '
                    'sorszám) kulcsa\n')
            f.write('\t'.join(['szotar', 'strong', 'kulcs', 'szocikk_besorolas', 'szakasz_osztaly', 'altipus', 'igazolt_horgony']) + '\n')
            for s in sorok:
                f.write('\t'.join(s) + '\n')
        print('kiírva: %s (%d szakasz)' % (a.ki, len(sorok)))


if __name__ == '__main__':
    main()
