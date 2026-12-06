"""Harmadik külső kérdés: a két gyártó kódolásra szánt csúcsmodellje, a generátor kódjával (a szerkesztő, 2026-12-05:
„kérdezzük meg a problémáról a google és az opeai kódolásra szánt "zászlóshajó" modeljeit”).

Modellek (OpenRouter /models, 2026-12-05): openai/gpt-6.2-astra (az OpenAI zászlóshajója, „a legnehezebb
projektekre”), openai/gpt-5.3-codex (az OpenAI kódolásra szánt modellcsaládjának legújabbja),
google/gemini-4-argon (a Google zászlóshajója „összetett szoftverfejlesztésre”).
Melléklet: a modultérkép, a szövegkiíró és a sablonhívó modul, a sablontábla eleje, a Z15 mérés és a Z16 átolvasás.

Használat:  python kerdes3.py --proba | --eles
Adatvédelem és kulcs: mint a futtat.py-ban (zdr, data_collection: deny, visszaesés nélkül; OPENROUTER_API_KEY).
"""
import os
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import futtat as f1  # noqa: E402

ITT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(ITT))
Z16 = 'origin/claude/f241-z16-teremt001-javitokor'
MODELLEK = [('astra', 'openai/gpt-6.2-astra', (8.00, 40.00)),
            ('codex', 'openai/gpt-5.3-codex', (1.75, 14.00)),
            ('argon', 'google/gemini-4-argon', (4.00, 20.00))]
MAX_KI = 32000

KERDES = """Te egy tapasztalt szoftverarchitekt és kódminőségi tanácsadó vagy. Független, őszinte szakvéleményt kérünk, magyarul, legfeljebb kb. 1 800 szóban. A mellékletben a generátor valódi kódjának és mérési naplóinak részlete áll: hivatkozz rájuk (fájl és sor vagy szakasz), és jelöld, mi tény a mellékletből ([T]) és mi a következtetésed ([K]). Ne udvariaskodj.

## A projekt
- Magyar nyelvű bibliai motívumlexikon. Alapelv: a kereszthivatkozás adat (TSV-táblák, kanonikus), a lexikonlap ennek nézete. Az értelmező prózát ember és AI írja kézi forrásfájlba; a lexikonlapot a generátor állítja elő az adatból és a kézi forrásból, kézzel szerkeszteni tilos.
- Egy lap kb. 1 300 sor Markdown: táblák (igehelyek, szótári és fordítási adatok, kizárt helyek okokkal), sok generált összekötő mondat a számokról, jegyzetek, kolofon. Most három lapot akarunk kiadni (TEREMT-001, HAMART-001, ISTENTISZT-001); később sok motívum jön.
- Egy régi, 10 153 soros generátor után 2026-11-13-tól új generátor épült (`eszkozok/lapgen/`, 91 nem-teszt modul, kb. 1 MB): a mondatai egy 1060 kulcsos sablontáblából (`adat/lapgen_sablonok.tsv`) jönnek, egy belépési ponton (`s(kulcs, **p)`). Első célja a régi jóváhagyott lap betű szerinti visszaadása volt, és hogy belső mezők ne szivároghassanak a lapra.
- Minden munkát AI-kódoló sessionök végeznek egy emberi szerkesztő mellett; egy session kb. 300 ezer token kontextusnál átadó jegyzettel cserél; egy újragenerálás a tesztsorral kb. 50 perc gép, egyszerre egy.

## Ami történt
- A próba (TEREMT-001) megbukott: 143 észrevett hibából 112 generátorhiba. Újramérés (melléklet: Z15) után 112-ből 50 élt. A legutóbbi javítókörben (melléklet: Z16 átolvasás) a 33 új sablonmondatból 12 a kész lapon hibás volt, és két régi hibafajta visszatért.
- **Ma eldöntött módszer:** a generátor minden kiírt mondat forrását (sablonkulcs, értékek, hely a végső szövegben) mellékfájlba jegyzi; ebből teljes mondatfajta-leltár; egy friss olvasó egyszer a helyén végigolvassa, súlyosság szerint sorolja; javítás hibafajtánként, a kész lapot néző gépi kapuval (generálás nélkül is futtatható); a jóváhagyás a mondat vagy környezete változásáig érvényes; a végén teljes lapolvasás. Becslés: 15–30 session-óra.
- **Nyitott javaslatok:** (a) az ismétlődően hibás, csak számokat felmondó mondatfajta táblára vagy rövid ténycímkére cserélése; (b) megállási pont: kb. 20 session-óránál vagy a második lapnál mérés, és ha a hibák nem fogynak, irányváltás egy táblás, kevés mondatos generátorra (becslések: 40–100 session-óra).

## Kérdések
1. A kód alapján: miért ilyen nehéz ezt a generátort javítani? Mi a szerkezeti oka (a kódban megmutatva)?
2. Rossz technológiai választás volt-e? Válaszd szét az elvet (a lap adatból generálódik) és a megvalósítást (sablontábla, sok számokból összerakott mondat, betű szerinti visszaadás mint első cél, a modulszerkezet).
3. A ma eldöntött módszer: jó-e, és hogyan valósítanád meg konkrétan ebben a kódban (hol a forrásnyom, hogyan kötöd a végső szöveghez, milyen kapuk, milyen gyors próba az 50 perces kör helyett)? Mi hiányzik belőle?
4. A két nyitott javaslat: igen vagy nem, és miért?
5. Ha te lennél a felelős fejlesztő, mit csinálnál a következő 30 session-órában, sorrendben, és mikor lát a szerkesztő kiadható lapot?
Az első sor egy mondatos ajánlás.
"""


def olvas_ut(ut):
    with open(os.path.join(REPO, ut), encoding='utf-8') as f:
        return f.read()


def git_show(ref_ut):
    return subprocess.run(['git', '-C', REPO, 'show', ref_ut], capture_output=True, check=True).stdout.decode('utf-8')


def melleklet():
    sab = olvas_ut('adat/lapgen_sablonok.tsv').split('\n')
    reszek = [
        ('eszkozok/lapgen/TERKEP.md (a generált modultérkép)', olvas_ut('eszkozok/lapgen/TERKEP.md')),
        ('eszkozok/lapgen/szoveg.py', olvas_ut('eszkozok/lapgen/szoveg.py')),
        ('eszkozok/lapgen/bemenet/nyelv.py', olvas_ut('eszkozok/lapgen/bemenet/nyelv.py')),
        ('adat/lapgen_sablonok.tsv (az első 150 sor a 1 0xx-ből)', '\n'.join(sab[:150])),
        ('naplok/F241_Z15_TEREMT001_meres.md (az újramérés)', olvas_ut('naplok/F241_Z15_TEREMT001_meres.md')),
        ('naplok/F241_Z16_atolvasas.md (a legutóbbi átolvasás, a javítókör ágáról)',
         git_show(Z16 + ':naplok/F241_Z16_atolvasas.md')),
    ]
    return ''.join(f'\n\n=== MELLÉKLET: {nev} ===\n{szoveg}' for nev, szoveg in reszek)


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('--proba', '--eles'):
        raise SystemExit(__doc__)
    szoveg = KERDES + '\n# MELLÉKLETEK' + melleklet()
    be = len(szoveg) / 3.0
    ossz = 0.0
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
        with open(os.path.join(ITT, f'{nev}_kerdes3.md'), 'w', encoding='utf-8') as f:
            f.write(f'<!-- proveniencia: scope=a generátor javítása, a kóddal | forras=OpenRouter '
                    f'{v.get("model")} (kért: {modell}), provider={v.get("provider")} | ts={ts} -->\n')
            f.write('# Kérdés a kódolásra szánt csúcsmodellnek: a generátor javítása, a kóddal\n\n' + ki + '\n')
        h = v.get('usage', {})
        with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
            f.write('\t'.join([ts, 'kerdes3', modell, str(v.get('model')), str(v.get('provider')),
                               str(h.get('prompt_tokens')), str(h.get('completion_tokens')),
                               str(h.get('cost'))]) + '\n')
        print(f'kész: {nev}_kerdes3.md; futott: {v.get("model")}; költség: {h.get("cost")} USD; '
              f'befejezés: {v["choices"][0].get("finish_reason")}')


if __name__ == '__main__':
    main()
