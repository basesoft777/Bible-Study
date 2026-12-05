"""3. kör (a szerkesztő, 2026-11-25: „Igen, mind a négyet”): mérési lista a 112 hibához; terv a 3. gyökérre.
  python futtat_batch3.py bekuld meres|gyoker3 [--proba]
  python futtat_batch.py begyujt
"""
import glob
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import futtat_batch as fb  # noqa: E402
import futtat_batch2 as fb2  # noqa: E402

U5 = r'C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_911d4923-53b0-4b46-9fc5-ccdde3608420'


def meres():
    lap = open(os.path.join(U5, 'F239_U5_elonezet', 'lexikon', 'TEREMT-001_TUDOMANYOS.md'), encoding='utf-8').read()
    forras = open(os.path.join(U5, 'F239_forrasmeres_112.md'), encoding='utf-8').read()
    sorok = open(os.path.join(fb.JEGYZET, 'TEREMT001_generatorhibak_mechanizmus.tsv'), encoding='utf-8').read().splitlines()
    fej, tetelek = sorok[0], [s for s in sorok[1:] if s.strip()]
    kesz = set()
    for f in glob.glob(os.path.join(fb.ITT, 'meres_batch_*', '*.txt')):
        for s in open(f, encoding='utf-8'):
            m = s.split('\t')
            if len(m) >= 4 and len(m[2]) <= 300:
                kesz.add(m[0])
    tetelek = [t for t in tetelek if t.split('\t')[0] not in kesz]
    n = 4
    meret = (len(tetelek) + n - 1) // n
    ki = []
    for i in range(n):
        resz = tetelek[i * meret:(i + 1) * meret]
        if not resz:
            continue
        szoveg = (fb.olvas('prompt_meresi_lista.md')
                  + '\nFONTOS: egy minta legfeljebb 200 karakter; táblázatsort ne írj ki oszloponként, hanem egy jellemző részletre keress.'
                  + '\n\n# A TÉTELEK (%d)\n' % len(resz) + '\n'.join([fej] + resz)
                  + '\n\n# FORRÁSMÉRÉS (2026-11-23)\n' + forras + '\n\n# A RÉGI LAP: TEREMT-001_TUDOMANYOS.md\n' + lap)
        ki.append(fb.keres('meres_%d' % (i + 2), szoveg, 16000))
    return ki


def gyoker3():
    kod_ki = sorted(glob.glob(os.path.join(fb.ITT, 'kod_kimenet_*.md')))[-1]
    prompt = fb.olvas('prompt_gyoker2.md').replace('tíz helyet', 'négy helyet (a 3. gyökér: nyers bemenet a lapon)').replace(
        'mind a tíz helyre', 'a lista négy 3-as (nyers bemenet) helyére').replace(
        '- 2a: hol legyen', '- 3: hol és hogyan kerüljön a nyers mező elé javítótábla (`adat/*_forras_javitas.tsv` minta) vagy névtábla (`adat/olvasoi_nevtabla.tsv`), vagy ha a mező olvasói szövegként helyes, mondd ki, és indokold; (a 2-es helyeket hagyd figyelmen kívül)\n- 2a: hol legyen')
    szoveg = prompt + '\n\n# A HELYLISTA\n' + open(kod_ki, encoding='utf-8').read() + '\n\n# A GENERÁTOR KÓDJA\n' + fb2.fajlok(['eszkozok/lapgen'])
    return [fb.keres('gyoker3_1', szoveg, 16000)]


FELADAT = {'meres': meres, 'gyoker3': gyoker3}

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
