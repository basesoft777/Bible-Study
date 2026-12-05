"""Második külső kérdés (a szerkesztő, 2026-12-05: „külső modellek szerint ez miért ilyen bonyolult ? a generátor
volt a részünkről egy rosszul megválasztott "technológia"?”). OpenRouter, GPT-6 Sol és Gemini, egy kör.

Használat:  python kerdes2.py --proba | --eles
Adatvédelem és kulcs: mint a futtat.py-ban (zdr, data_collection: deny, visszaesés nélkül; OPENROUTER_API_KEY).
"""
import os
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import futtat as f1  # noqa: E402

ITT = os.path.dirname(os.path.abspath(__file__))

KERDES = """Te egy szoftverarchitektúra- és szövegminőségi tanácsadó vagy. Független, őszinte szakvéleményt kérünk, magyarul, legfeljebb kb. 900 szóban. Jelöld, mi tény (a lenti adatokból) és mi a következtetésed. Ne udvariaskodj: ha a döntés rossz volt, mondd ki.

## A projekt
- Magyar nyelvű bibliai motívumlexikon. Alapelv: a kereszthivatkozás adat (TSV-táblák, kanonikus), a tanulmány és a lexikonlap ennek nézete. Az értelmező prózát ember (szerkesztő) és egy AI-modell írja kézi forrásfájlba; a lexikonlapot program generálja az adatból és a kézi forrásból, kézzel szerkeszteni tilos.
- Egy lexikonlap kb. 1 300 sor: táblák (igehelyek, szótári és fordítási adatok, kizárt helyek okokkal), és sok generált összekötő mondat a számokról („A vizsgált görög szócsaládok száma 2; közülük 1 esetében…”), jegyzetek, kolofon. Most három lapot akarunk kiadni; később sok motívum jön.
- Egy régi generátor (egy 10 153 soros Python-fájl) után 2026-11-13-án új generátor épült: 127 modul, a mondatai egy 1060 soros sablontáblából jönnek. Első célja az volt, hogy a régi jóváhagyott lapot betűre visszaadja (a sablonmondatok a régi lap szövegét adják vissza), és belső mezők ne szivároghassanak a lapra.
- Az egész munkát AI-kódoló sessionök végzik (egy ember szerkesztő mellett); egy session kb. 300 ezer token kontextusnál cserél, átadó jegyzettel; egy lap újragenerálása tesztekkel kb. 50 perc gép.

## Ami történt
- Az új generátor próbája (a TEREMT-001 lap) megbukott: 143 észrevett hibából 112 generátorhiba (sablonszöveg 53%, közös hely hiánya 30%, nyers bemenet 17%).
- Javítókörök után az újramérésen 112-ből 50 még élt. A legutóbbi javítókört egy nap alatt 9 egymást váltó session vitte; a 33 új sablonmondatból az átolvasás 12-t talált hibásnak a kész lapon (a mondatlistán nem látszott), és két régi hibafajta visszatért.
- Ma döntöttünk: a javítás mondatfajtánként megy (a generátor feljegyzi minden mondat forrását, teljes mondatfajta-leltár, egyszeri átolvasás a helyén, hibafajtánkénti gépi kapu), kb. 15–30 session-óra.

## Kérdések
1. Miért ilyen bonyolult ennek a generátornak a javítása? Mennyi ebből a feladat természete, és mennyi a mi választásunk?
2. A generátor rosszul megválasztott technológia volt-e? Válaszd szét: (a) maga az elv, hogy a lap adatból generálódik; (b) a megvalósítás módja: sok sablonmondat, amely a számokból folyó szöveget rak össze, és a régi lap betűre való visszaadása mint első cél. Mi lett volna jobb választás (pl. kevesebb generált mondat és több tábla; a generált tények mellett AI által írt, ellenőrzött összekötő próza; más sablonmotor)?
3. A mai döntés fényében: érdemes-e most irányt váltani, vagy a generátort javítani olcsóbb? Ha váltani, mire és mennyi munkával (session-óra)? Ha nem, mi az a pont, ahol mégis érdemes lenne?
Az első sor egy mondatos válasz a 2. kérdésre.
"""


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('--proba', '--eles'):
        raise SystemExit(__doc__)
    for nev, modell, ar in f1.MODELLEK:
        be = len(KERDES) / 3.0
        print(f'{nev}: {modell}; legfeljebb {be/1e6*ar[0] + f1.MAX_KI/1e6*ar[1]:.2f} USD')
    if sys.argv[1] == '--proba':
        return
    for nev, modell, ar in f1.MODELLEK:
        ts = time.strftime('%Y-%m-%dT%H-%M-%S')
        v = f1.hivas(modell, [{'role': 'user', 'content': KERDES}])
        ki = v['choices'][0]['message']['content']
        with open(os.path.join(ITT, f'{nev}_kerdes2.md'), 'w', encoding='utf-8') as f:
            f.write(f'<!-- proveniencia: scope=miért bonyolult, rossz technológia-e a generátor | forras=OpenRouter '
                    f'{v.get("model")} (kért: {modell}), provider={v.get("provider")} | ts={ts} -->\n')
            f.write('# Kérdés: miért ilyen bonyolult, és rossz választás volt-e a generátor\n\n' + ki + '\n')
        h = v.get('usage', {})
        with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
            f.write('\t'.join([ts, 'kerdes2', modell, str(v.get('model')), str(v.get('provider')),
                               str(h.get('prompt_tokens')), str(h.get('completion_tokens')),
                               str(h.get('cost'))]) + '\n')
        print(f'kész: {nev}_kerdes2.md; futott: {v.get("model")}; költség: {h.get("cost")} USD; '
              f'befejezés: {v["choices"][0].get("finish_reason")}')


if __name__ == '__main__':
    main()
