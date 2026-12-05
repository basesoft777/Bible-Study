"""Olvasói architektúra: három külső modell javaslata (a szerkesztő, 2026-11-26), batch módban.
  python futtat_olvaso.py [--proba]      # beküld 3 batchet (modellenként egyet)
  python futtat_batch.py begyujt         # begyűjtés
"""
import os, sys
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import futtat_batch as fb

MODELLEK = [('olvaso_sol', 'openai/gpt-6-sol', (1.00, 5.00)),
            ('olvaso_gemini', 'google/gemini-4-hydrogen', (0.75, 3.75)),
            ('olvaso_grok', 'x-ai/grok-4.7', (1.60, 4.80))]
szoveg = fb.olvas('prompt_olvaso_architektura.md')
for nev, modell, ar in MODELLEK:
    req = [fb.keres(nev + '_1', szoveg, 24000)]
    if 'gemini' in modell:
        req[0]['body']['reasoning'] = {'max_tokens': 10000}
    be = len(szoveg) / 3.0
    print(f'{nev}: {modell}; legfeljebb {be/1e6*ar[0] + 24000/1e6*ar[1]:.2f} USD')
    if '--proba' in sys.argv:
        continue
    v = fb.http('POST', '/batches', {'endpoint': '/v1/chat/completions', 'model': modell, 'requests': req})
    with open(fb.BATCHEK, 'a', encoding='utf-8') as f:
        f.write('\t'.join([v['id'], nev, fb.time.strftime('%Y-%m-%dT%H:%M:%S'), v.get('status', '')]) + '\n')
    print('  beküldve:', v['id'], v.get('status'))
