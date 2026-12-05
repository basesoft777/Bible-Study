"""Negyedik külső kérdés: hogyan ne essen szét a koordináció a javítás alatt (a szerkesztő, 2026-12-05:
„arra javaslat hogy mindeközben ne essen szét a koordináció”, pontosítva: „a külső modelektől”).

Modellek (mint a kerdes3.py-ban, az OpenRouter /models szerint): openai/gpt-6.2-astra, openai/gpt-5.3-codex,
google/gemini-4-argon.
Melléklet: az irány-lap, az integrátor munkarendje, a két gép csapdái, a tervlépés-tábla 241-es szála, egy
integrátor- és egy gazda-átadó, a gazdáknak szóló döntésfájl eleje és utolsó szakasza.

Használat:  python kerdes4.py --proba | --eles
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
JEGYZET = r'C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes'
INT_ATADO = os.path.join(JEGYZET, 'local_3c838c71-6759-4644-bd83-4eeb56afb9b6',
                         'INTEGRATOR_ATADO_c5bcb922_2026-12-05.md')
DONTESFAJL = os.path.join(JEGYZET, 'local_d1d3a081-c224-49ec-bccd-8daac6efb3d4', 'INTEGRATOR_DONTESEK_218c.md')
MODELLEK = [('astra', 'openai/gpt-6.2-astra', (8.00, 40.00)),
            ('codex', 'openai/gpt-5.3-codex', (1.75, 14.00)),
            ('argon', 'google/gemini-4-argon', (4.00, 20.00))]
MAX_KI = 24000

KERDES = """Te egy tapasztalt szoftverprojekt-vezető és folyamattervező vagy, aki AI-ügynökökkel dolgozó csapatokat koordinált. Független, őszinte szakvéleményt kérünk, magyarul, legfeljebb kb. 1 500 szóban. A mellékletekre hivatkozz (fájl és szakasz), és jelöld, mi tény a mellékletből ([T]) és mi a következtetésed ([K]). Ne udvariaskodj.

## A helyzet
- Magyar nyelvű bibliai motívumlexikon; egy emberi szerkesztő dönt, minden munkát AI-kódoló sessionök végeznek. Szerepek: az integrátor (egy session, koordinál, nem hajt végre, a szerkesztő felhatalmazásával dönt), munkasessionök (a generátor „gazdája”, folyamatjavító, felmérő). Egy session kb. 300 ezer token kontextusnál átadó jegyzettel cserél. Egyszerre legfeljebb 2 munkaszál.
- Két gép: a helyi Windows-gép (az integrátor itt fut) és egy VPS (a lapgenerálás és a teljes kapu itt fut; egy újragenerálás a tesztsorral kb. 50 perc, a lapgen-osztályú futásból egyszerre egy).
- A generátor javítása most új módszerre vált (ma eldöntve): forrásnyom minden kiírt mondathoz → mondatfajta-leltár három lapról → egy friss olvasó egyszeri átolvasása súlyosság szerint → javítás hibafajtánként, a kész lapot néző gépi kapuval → záró lapolvasás és mérés. Becslés 15–30 session-óra, 4–5 újragenerálás. Nyitott: (a) ismétlődően hibás, számokat felmondó mondatfajta táblára cserélése; (b) megállási pont kb. 20 session-óránál előre rögzített mércével.

## Mért tények a mai menetből
- A mostani javítókör (Z16) eddig 9 gazda-sessiont és 8 gazda-átadót fogyasztott (naplok/F241_Z16_ATADO_1–8.md); a teljes átállás (2026-11-23 óta) 20+ gazdát.
- Az integrátor ma háromszor cserélt (15:4x, 21:1x, 22:1x); a döntésfájl 3. sora szerint az átállás alatt 23 integrátor-session váltotta egymást.
- A gazdáknak szóló döntések egy repón kívüli jegyzetfájlban élnek (62 KB, 26 szakasz), amelyet minden változás után scp-vel kell a VPS-re másolni és md5-tel visszaellenőrizni; a fájl 3. sora mondja meg, ki az integrátor és melyik szakasz érvényes.
- A VPS-session üzenetét az alkalmazás a helyi integrátornál visszatartja; ezért a VPS-session a kérdését a köre záró üzenetének első 400 karakterébe írja, a teljes szöveget az ágára.
- Az irány-lap (IRANY.md, legfeljebb 40 sor) egyetlen „futó szálak” bekezdése kb. 5 000 bájt, nyolc „kivétellel”.
- A tervlépés-tábla (adat/terv_lepesek.tsv, CI-kapuval védve: lépés nem törölhető, csak indokolt elvetéssel) a 241-es szálon a Z15-nél áll meg: a Z16 és a ma eldöntött módszer lépései nincsenek benne.
- Esemény-indította fordulóban (üzenetre ébredve) az alkalmazás nem enged új sessiont indítani, csak javaslatkártyát; ezért a következő gazdát a szerkesztő fordulójában, készenlétben kell elindítani.

## Az előző integrátor négy javaslata (bírálatra)
1. Az új módszer lépései (forrásnyom + gyors próba, kapuk, átolvasás, hibafajtánkénti javítás, záró mérés, megállási pont a mércéjével) sorként a tervlépés-táblába, állapottal és PR-ral; a gazda és az integrátor innen indul, nem átadóból.
2. A gazdáknak szóló döntések a repón kívüli jegyzet és az scp helyett az ágon, a dontesek/uj/ és a naplok/ alatt.
3. Egyszerre egy generátor-író; a következő gazda készenlétben a mostani kör beolvasztásáig.
4. Minden PR első sora (Mérce · Állapot · Következő · Akadály) és naponta egy irány-lap-sor az állapotról.

## A szerkesztő kérése
„arra javaslat hogy mindeközben ne essen szét a koordináció” — a külső modellek javaslatát kéri.

## Kérdések
1. Mi a koordináció szétesésének legnagyobb kockázata a következő 15–30 session-órában, a tények alapján? Rangsorolj.
2. A négy javaslat: mindegyikre igen / nem / módosítva, egy-két mondat indokkal.
3. Mi hiányzik? Csak olyan mechanizmust javasolj, amely nem egy session emlékezetén vagy jóindulatán múlik (lehetőleg gépi kapu vagy egyetlen kanonikus hely), és mondd meg, mit hagynál el a mostani rendből (mi felesleges, mi duplikál).
4. Legfeljebb 5 lépés, sorrendben, mindegyik ára session-órában, és mit nyer vele a szerkesztő.
Az első sor egy mondatos ajánlás.
"""


def olvas(ut):
    with open(ut, encoding='utf-8') as f:
        return f.read()


def olvas_ut(ut):
    return olvas(os.path.join(REPO, ut))


def git_show(ref_ut):
    return subprocess.run(['git', '-C', REPO, 'show', ref_ut], capture_output=True, check=True).stdout.decode('utf-8')


def szakasz(szoveg, cim, kov='\n## '):
    i = szoveg.index(cim)
    j = szoveg.find(kov, i + len(cim))
    return szoveg[i:j if j > 0 else None]


def melleklet():
    mm = olvas_ut('MUNKAMENET.md')
    i = mm.index('### Futó és következő szálak')
    j = mm.index('## Kontextus-őrzés')
    terv = [s for s in olvas_ut('adat/terv_lepesek.tsv').split('\n') if s.startswith(('szal\t', '241\t'))]
    df = olvas(DONTESFAJL).replace('\r\n', '\n')
    df_reszek = df.split('\n## ')
    df_kivonat = '\n'.join(df.split('\n')[:3]) + '\n\n[…]\n\n## ' + df_reszek[-1]
    reszek = [
        ('IRANY.md (az irány-lap, teljes)', olvas_ut('IRANY.md')),
        ('MUNKAMENET.md „Futó és következő szálak” és „Az integrátor munkarendje”', mm[i:j]),
        ('CSAPDAK.md „Két gép”', szakasz(olvas_ut('CSAPDAK.md'), '## Két gép')),
        ('adat/terv_lepesek.tsv (a 241-es szál sorai)', '\n'.join(terv)),
        ('Integrátor-átadó (2026-12-05 22:2x, repón kívül)', olvas(INT_ATADO)),
        ('Gazda-átadó: naplok/F241_Z16_ATADO_8.md (a javítókör ágáról)',
         git_show(Z16 + ':naplok/F241_Z16_ATADO_8.md')),
        ('A gazdáknak szóló döntésfájl (repón kívül): az első 3 sor és az utolsó szakasz', df_kivonat),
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
        with open(os.path.join(ITT, f'{nev}_kerdes4.md'), 'w', encoding='utf-8') as f:
            f.write(f'<!-- proveniencia: scope=a koordináció megtartása a javítás alatt | forras=OpenRouter '
                    f'{v.get("model")} (kért: {modell}), provider={v.get("provider")} | ts={ts} -->\n')
            f.write('# Kérdés a kódolásra szánt csúcsmodellnek: a koordináció megtartása\n\n' + ki + '\n')
        h = v.get('usage', {})
        with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
            f.write('\t'.join([ts, 'kerdes4', modell, str(v.get('model')), str(v.get('provider')),
                               str(h.get('prompt_tokens')), str(h.get('completion_tokens')),
                               str(h.get('cost'))]) + '\n')
        print(f'kész: {nev}_kerdes4.md; futott: {v.get("model")}; költség: {h.get("cost")} USD; '
              f'befejezés: {v["choices"][0].get("finish_reason")}')


if __name__ == '__main__':
    main()
