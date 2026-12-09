"""Külső modellek kérdezése az F280 enyhe kör módszerkérdéséről (a szerkesztő kérése, 2026-12-09).

A kérdés szövege: kerdes.md (teljes). Modellek, árak, hívás: mint a ../KULSO_JAVITASI_MODSZER_2026-12-05/kerdes4.py-ban.
Melléklet: F280_ENYHE_KOR_BRIEF.md, naplok/F280_MINTAIV.md „## 11.”, naplok/F280_jelentes.md (a bemenet
300 ezer karakter fölött: a jelentésből az első 40 000 karakter), IRANY.md, MUNKAMENET.md „### Az integrátor munkarendje”.

Használat:  python kerdes.py --proba | --eles
Adatvédelem és kulcs: mint a futtat.py-ban (zdr, data_collection: deny; OPENROUTER_API_KEY, soha nem íródik ki).
"""
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(ITT), 'KULSO_JAVITASI_MODSZER_2026-12-05'))
import futtat as f1  # noqa: E402

REPO = os.path.dirname(os.path.dirname(ITT))
MODELLEK = [('astra', 'openai/gpt-6.2-astra', (8.00, 40.00)),
            ('codex', 'openai/gpt-5.3-codex', (1.75, 14.00)),
            ('argon', 'google/gemini-4-argon', (4.00, 20.00))]
MAX_KI = 24000
LIMIT = 300000
JELENTES_LIMIT = 40000


def olvas(ut):
    with open(ut, encoding='utf-8') as f:
        return f.read().replace('\r\n', '\n')


def olvas_ut(ut):
    return olvas(os.path.join(REPO, ut))


def szakasz(szoveg, cim):
    """A `cim` sortól a következő ugyanilyen vagy magasabb szintű címsorig."""
    szint = len(cim) - len(cim.lstrip('#'))
    i = szoveg.index(cim)
    m = re.search(r'\n#{1,%d} ' % szint, szoveg[i + len(cim):])
    return szoveg[i:i + len(cim) + m.start()] if m else szoveg[i:]


def melleklet(jelentes_vag):
    jel = olvas_ut('naplok/F280_jelentes.md')
    if jelentes_vag:
        jel = jel[:JELENTES_LIMIT]
    reszek = [
        ('F280_ENYHE_KOR_BRIEF.md (teljes)', olvas_ut('F280_ENYHE_KOR_BRIEF.md')),
        ('naplok/F280_MINTAIV.md „## 11.” szakasz', szakasz(olvas_ut('naplok/F280_MINTAIV.md'), '## 11.')),
        ('naplok/F280_jelentes.md' + (' (az első 40 000 karakter)' if jelentes_vag else ' (teljes)'), jel),
        ('IRANY.md (teljes)', olvas_ut('IRANY.md')),
        ('MUNKAMENET.md „Az integrátor munkarendje”',
         szakasz(olvas_ut('MUNKAMENET.md'), '### Az integrátor munkarendje')),
    ]
    return ''.join(f'\n\n=== MELLÉKLET: {nev} ===\n{sz}' for nev, sz in reszek)


def osszeallit():
    kerdes = olvas(os.path.join(ITT, 'kerdes.md'))
    szoveg = kerdes + '\n\n# MELLÉKLETEK' + melleklet(False)
    if len(szoveg) > LIMIT:
        szoveg = kerdes + '\n\n# MELLÉKLETEK' + melleklet(True)
    return szoveg


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('--proba', '--eles'):
        raise SystemExit(__doc__)
    szoveg = osszeallit()
    be = len(szoveg) / 3.0
    ossz = 0.0
    print(f'bemenet: {len(szoveg)} karakter')
    for nev, modell, ar in MODELLEK:
        usd = be / 1e6 * ar[0] + MAX_KI / 1e6 * ar[1]
        ossz += usd
        print(f'{nev}: {modell}; kb. {be/1000:.0f} ezer bemeneti token; legfeljebb {usd:.2f} USD')
    print(f'összesen legfeljebb {ossz:.2f} USD')
    if sys.argv[1] == '--proba':
        return
    f1.MAX_KI = MAX_KI
    for nev, modell, ar in MODELLEK:
        ts = time.strftime('%Y-%m-%dT%H-%M-%S')
        try:
            v = f1.hivas(modell, [{'role': 'user', 'content': szoveg}])
        except Exception as e:  # egy modell hibája ne állítsa meg a többit
            print(f'HIBA: {nev} ({modell}): {e}')
            continue
        ki = v['choices'][0]['message']['content']
        with open(os.path.join(ITT, f'{nev}_valasz.md'), 'w', encoding='utf-8') as f:
            f.write(f'<!-- proveniencia: scope=F280 enyhe kör módszerkérdés | forras=OpenRouter '
                    f'{v.get("model")} (kért: {modell}), provider={v.get("provider")} | ts={ts} -->\n')
            f.write('# Külső modell válasza: az F280 enyhe kör módszerkérdése\n\n' + ki + '\n')
        h = v.get('usage', {})
        with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
            f.write('\t'.join([ts, 'kerdes', modell, str(v.get('model')), str(v.get('provider')),
                               str(h.get('prompt_tokens')), str(h.get('completion_tokens')),
                               str(h.get('cost'))]) + '\n')
        print(f'kész: {nev}_valasz.md; futott: {v.get("model")}; költség: {h.get("cost")} USD; '
              f'befejezés: {v["choices"][0].get("finish_reason")}')


if __name__ == '__main__':
    main()
