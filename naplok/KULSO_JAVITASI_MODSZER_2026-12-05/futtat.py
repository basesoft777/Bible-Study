"""Külső (nem Anthropic) második vélemény a generátor javítási módszeréről (a szerkesztő, 2026-12-05:
„külső modelt is kérdezzünk”). OpenRouteren, két gyártó: GPT-6 Sol (OpenAI) és Gemini (Google).

Két kör modellenként:
  vak     — csak a kérdés (naplok/FABLE_KERDES_JAVITASI_MODSZER_2026-12-05.md) + technikai tények; a Fable
            javaslatát nem látja (független vélemény)
  biral   — a vak válasz után: a Fable-javaslat (naplok/FABLE_VALASZ_JAVITASI_MODSZER_2026-12-05.md) bírálata

Használat:  python futtat.py --proba | --eles
Adatvédelem: provider `data_collection: deny`, `zdr: true`, visszaesés nélkül. A kulcs az OPENROUTER_API_KEY
környezeti változóból jön, soha nem íródik ki. A kimenet tanácsadói vélemény, adatba nem kerül.
"""
import json
import os
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
NAPLOK = os.path.dirname(ITT)
MODELLEK = [('sol', 'openai/gpt-6-sol', (2.00, 10.00)),
            ('gemini', 'google/gemini-4-hydrogen', (0.75, 3.75))]
MAX_KI = 12000

TECHNIKAI = """
## Technikai tények a generátorról (repóból igazolva)
- A generátor Python; a sablonmondatok egy TSV-táblából jönnek (1060 sablonkulcs), egy belépési ponton át: `s(kulcs, **paraméterek)`.
- A kiírt szöveg mellett egy „fajta-térkép” áll (szövegtartomány → fajta), de a sablonkulcsot és a paramétereket nem tárolja; a lapról nem olvasható vissza, melyik mondat melyik kulcsból jött.
- Kapuk ma: lapgen-tesztsor (584 teszt, ~25 perc); visszaesés-kapu (a régi laphoz mér, kategóriánként darabszámmal); olvasói kapu (névelő-minta, ismétlés-kapu; a Tartalomjegyzéket, a Jelmagyarázatot és a Kolofont nem nézi); független számlálók.
- Egy újragenerálás a három lapra ~25 perc; a gépen egyszerre egy ilyen futás.
- A javítókör mondatlistája a fején 154 mondat: 50 új, 104 módosított.
"""

VAK_UTASITAS = """Te egy szoftver- és szövegminőségi tanácsadó vagy. Egy magyar nyelvű bibliai motívumlexikon lapjait egy sablonos szöveggenerátor állítja elő. Az alábbi kérdésre adj független szakvéleményt, magyarul. A repót nem látod: a lenti tényekre támaszkodj, és jelöld, mi a tény és mi a következtetésed. Legfeljebb kb. 1 200 szó; az első sor egy mondatos ajánlás, utána egy rangsorolt tábla, aztán a kérdések sorrendjében. Az árat session-órában (egy AI-kódoló session egy órája) és újragenerálási körben add meg.

"""

BIRAL_UTASITAS = """Egy másik tanácsadó (más modell) az alábbi javaslatot adta ugyanerre a kérdésre. Bíráld magyarul, legfeljebb kb. 800 szóban: (1) mivel értesz egyet, (2) hol téved vagy hol gyenge, (3) mi hiányzik belőle, (4) ha a te javaslatod eltér, melyik a jobb és miért, (5) a végső ajánlásod egy mondatban. Jelöld, mi tény és mi következtetés.

"""


def olvas(nev):
    with open(os.path.join(NAPLOK, nev), encoding='utf-8') as f:
        return f.read()


def hivas(modell, uzenetek):
    kulcs = os.environ.get('OPENROUTER_API_KEY')
    if not kulcs:
        raise SystemExit('HIBA: nincs OPENROUTER_API_KEY')
    torzs = {'model': modell, 'max_tokens': MAX_KI, 'messages': uzenetek,
             'provider': {'data_collection': 'deny', 'zdr': True, 'allow_fallbacks': False},
             'usage': {'include': True}}
    if 'gemini' in modell:
        torzs['reasoning'] = {'max_tokens': 8000}
    kerdes = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',
                                    data=json.dumps(torzs).encode('utf-8'),
                                    headers={'Authorization': 'Bearer ' + kulcs, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(kerdes, timeout=1800) as v:
        return json.loads(v.read().decode('utf-8'))


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('--proba', '--eles'):
        raise SystemExit(__doc__)
    kerdes = olvas('FABLE_KERDES_JAVITASI_MODSZER_2026-12-05.md')
    # a Fable-nek szóló záró formai utasítást (fájl, commit) a külső modell nem kapja
    kerdes = kerdes.split('\nVálasz: legfeljebb')[0]
    fable = olvas('FABLE_VALASZ_JAVITASI_MODSZER_2026-12-05.md')
    vak = VAK_UTASITAS + kerdes + '\n' + TECHNIKAI
    osszes = 0.0
    for nev, modell, ar in MODELLEK:
        be = (len(vak) * 2 + len(fable)) / 3.0
        usd = be / 1e6 * ar[0] + 2 * MAX_KI / 1e6 * ar[1]
        osszes += usd
        print(f'{nev}: {modell}; kb. {be/1000:.0f} ezer bemeneti token; legfeljebb {usd:.2f} USD')
    print(f'összesen legfeljebb {osszes:.2f} USD')
    if sys.argv[1] == '--proba':
        return
    for nev, modell, ar in MODELLEK:
        ts = time.strftime('%Y-%m-%dT%H-%M-%S')
        uzenetek = [{'role': 'user', 'content': vak}]
        v1 = hivas(modell, uzenetek)
        ki1 = v1['choices'][0]['message']['content']
        uzenetek += [{'role': 'assistant', 'content': ki1},
                     {'role': 'user', 'content': BIRAL_UTASITAS + fable}]
        v2 = hivas(modell, uzenetek)
        ki2 = v2['choices'][0]['message']['content']
        with open(os.path.join(ITT, f'{nev}_kimenet.md'), 'w', encoding='utf-8') as f:
            f.write(f'<!-- proveniencia: scope=a generátor javítási módszere, vak + bírálat | forras=OpenRouter '
                    f'{v1.get("model")} (kért: {modell}), provider={v1.get("provider")} / {v2.get("provider")} | ts={ts} -->\n')
            f.write('# 1. Független vélemény (a Fable-javaslat nélkül)\n\n' + ki1 +
                    '\n\n# 2. A Fable-javaslat bírálata\n\n' + ki2 + '\n')
        for v, kor in ((v1, 'vak'), (v2, 'biral')):
            h = v.get('usage', {})
            with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
                f.write('\t'.join([ts, kor, modell, str(v.get('model')), str(v.get('provider')),
                                   str(h.get('prompt_tokens')), str(h.get('completion_tokens')),
                                   str(h.get('cost'))]) + '\n')
        print(f'kész: {nev}_kimenet.md; futott: {v1.get("model")}; költség: '
              f'{v1.get("usage", {}).get("cost")} + {v2.get("usage", {}).get("cost")} USD')


if __name__ == '__main__':
    main()
