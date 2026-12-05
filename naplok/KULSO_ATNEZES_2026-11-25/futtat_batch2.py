"""2. kör (a szerkesztő, 2026-11-25: „Igen, mehet”): kapuleltár, terv a 2. gyökérre; utána karcsúsítási diff
(a kapuleltár eredményére épül). GPT-6 Sol, OpenRouter Batch, nem tároló szolgáltató.

  python futtat_batch2.py bekuld kapuleltar|gyoker2|karcs_diff [--proba]
  python futtat_batch.py begyujt     # a közös batchek.tsv-ből gyűjt
"""
import glob
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import futtat_batch as fb  # noqa: E402

ITT = fb.ITT


def fajlok(utak):
    ki = []
    for ut in utak:
        lista = fb.subprocess.run(['git', '-C', fb.REPO, 'ls-tree', '-r', '--name-only', fb.MAIN, ut],
                                  capture_output=True, check=True).stdout.decode('utf-8').split()
        for f in lista:
            if f.endswith(('.py', '.yml')) and '/tesztek/' not in f:
                ki.append(f'\n=== FÁJL: {f} ===\n' + fb.git_show(f))
    return ''.join(ki)


def kapuleltar():
    szoveg = (fb.olvas('prompt_kapuleltar.md') + '\n\n# CLAUDE.md\n' + fb.git_show('CLAUDE.md')
              + '\n\n# ELLENŐRZŐ KÓD\n' + fajlok(['eszkozok/ellenorzes', 'eszkozok/ellenoriz.py', 'eszkozok/push_elott.py',
                                                 'eszkozok/feladatok.py', '.github/workflows']))
    return [fb.keres('kapuleltar_1', szoveg, 24000)]


def gyoker2():
    kod_ki = sorted(glob.glob(os.path.join(ITT, 'kod_kimenet_*.md')))[-1]
    szoveg = (fb.olvas('prompt_gyoker2.md') + '\n\n# A HELYLISTA (korábbi átnézés)\n' + open(kod_ki, encoding='utf-8').read()
              + '\n\n# A GENERÁTOR KÓDJA\n' + fajlok(['eszkozok/lapgen']))
    return [fb.keres('gyoker2_1', szoveg, 24000)]


def karcs_diff():
    lelt = sorted(glob.glob(os.path.join(ITT, 'kapuleltar_batch_*', 'kapuleltar_1.txt')))
    if not lelt:
        raise SystemExit('előbb a kapuleltár kell (begyujt)')
    javaslat = open(glob.glob(os.path.join(ITT, 'karcsusitas_batch_*', 'karcsusitas_1.txt'))[0], encoding='utf-8').read()
    szoveg = ('Magyarul dolgozz. A mellékelt karcsúsítási javaslatból készíts beépíthető diffet: (A) az új `CLAUDE.md` TELJES szövege; '
              '(B) minden áthelyezett szabályhoz a célfájl (MUNKAMENET.md / CSAPDAK.md / BRIEF_SABLON.md) pontos helye és a beszúrandó szöveg, '
              'ha ott még nem áll (ha már áll, írd ki: „már ott van”, idézettel); (C) a törölt szabályok listája a kapuleltár szerinti '
              'kapuval. SZABÁLY: szabályt csak akkor törölhetsz, ha a kapuleltár szerint ma működő kapuja van („igen”); különben ÁTHELYEZÉS. '
              'A szerkesztő négy kiegészítése kötelezően bekerül az új CLAUDE.md-be: (1) javaslatot kérdésként mindig lehet tenni, munkát csak '
              'a szerkesztő szavára; (2) a szerkesztő mondata a sessionökhöz szó szerint, idézőjelben jut el; (3) minden jelentés első sora a mért '
              'lelet, számmal (a kellemetlent is, nem „mellékesen”); (4) szöveges szabály csak működő kapu mellett törölhető. Az új CLAUDE.md '
              'legfeljebb 75 sor. Ne találj ki fájlt vagy kaput.'
              '\n\n# KARCSÚSÍTÁSI JAVASLAT\n' + javaslat + '\n\n# KAPULELTÁR\n' + open(lelt[-1], encoding='utf-8').read()
              + '\n\n# CLAUDE.md (jelenlegi)\n' + fb.git_show('CLAUDE.md') + '\n\n# MUNKAMENET.md\n' + fb.git_show('MUNKAMENET.md')
              + '\n\n# CSAPDAK.md\n' + fb.git_show('CSAPDAK.md') + '\n\n# BRIEF_SABLON.md\n' + fb.git_show('BRIEF_SABLON.md'))
    return [fb.keres('karcs_diff_1', szoveg, 32000)]


FELADAT = {'kapuleltar': kapuleltar, 'gyoker2': gyoker2, 'karcs_diff': karcs_diff}

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] != ['bekuld'] or len(a) < 2 or a[1] not in FELADAT:
        raise SystemExit(__doc__)
    req = FELADAT[a[1]]()
    be = sum(len(r['body']['messages'][0]['content']) for r in req) / 3.0
    kimax = sum(r['body']['max_tokens'] for r in req)
    print(f'{a[1]}: kb. {be / 1000:.0f} ezer bemeneti token; legfeljebb {be / 1e6 * fb.AR[0] + kimax / 1e6 * fb.AR[1]:.2f} USD (batch)')
    if '--proba' in a:
        sys.exit(0)
    v = fb.http('POST', '/batches', {'endpoint': '/v1/chat/completions', 'model': fb.MODELL, 'requests': req})
    with open(fb.BATCHEK, 'a', encoding='utf-8') as f:
        f.write('\t'.join([v['id'], a[1], fb.time.strftime('%Y-%m-%dT%H:%M:%S'), v.get('status', '')]) + '\n')
    print(f'beküldve: {v["id"]} ({v.get("status")})')
