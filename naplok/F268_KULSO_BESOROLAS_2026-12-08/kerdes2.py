"""F268, 2. kör: a 29 olvasói lekérdezés és a 47 mockup-elem útbesorolása három külső modell vak második véleményével
(az integrátor kérése a szerkesztő „küldjük be külső modelleknek is a besorolást az utakra” kérésének folytatásaként).

Vak: a modell nem látja a mi osztályunkat, helyünket, útkérdésünket, a hordozott kártyát, a sorsot és a megjegyzést.
Kapja: a hat út és kérdéseik (mint az 1. körben), a 29 lekérdezés (pont, megnevezés, mit ad), a 47 mockup-elem
(FM, elem, eredet), a más szoftverek F1-F21 funkcióleírása (forráslink és besorolás nélkül).
Használat:  python kerdes2.py --proba | --eles
"""
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import kerdes as k  # noqa: E402

f1 = k.f1
REPO = os.path.dirname(os.path.dirname(ITT))
ADAT = os.path.join(REPO, 'ADATVAGYON_TERV.md')
FELULET = os.path.join(k.NAPLOK, 'OLVASO_FELULET_STATIKUSAN_2026-12-01.md')
MODELLEK = k.MODELLEK
MAX_KI = 16000
JELOL = re.compile(r'\s*\((?:D[1-4])\)')
PLUSZ_ADAT = {
    '12': 'csak lexikai kapcsolat, amit a hagyomány (TSK) nem jelez: a projekt saját lelete egy külön lapon',
    '17': 'a vers lapja: minden egy képernyőn (szöveg, szavak, motívumok, kapcsolatok)',
    '11b': 'a kereszthivatkozások szavazat szerinti sorrendje (OpenBible)',
    'ugras': 'igehely beírása, ugrás a helyre',
    'D3': 'a szókártya az adott vers szövegkörnyezetében: „Ebben a versben” (alak, Károli-szó, jelentés)',
    'D4': 'AI- vagy jelentésalapú keresés',
}


def mintakepek():
    ki = {}
    for sor in k.olvas(ADAT).split('\n'):
        if sor.startswith('| ') and sor.count('|') == 4:
            c = k.cellak(sor)
            if c[0].isdigit() and int(c[0]) <= 26 and c[0] not in ki:
                ki[c[0]] = (c[1], c[2].strip('`'))
    return ki


def lekerdezesek():
    """lista: (id, megnevezes, mit_ad, ours dict(hely, utak)); csak a 3b-ből és az ADATVAGYON 4. szakaszából."""
    t = k.olvas(k.TERV)
    a = t.index('## 3b.')
    b = t.index('## 4. A szerkesztő döntése')
    mk = mintakepek()
    ki = []
    for sor in t[a:b].split('\n'):
        if not sor.startswith('| '):
            continue
        c = k.cellak(sor)
        if len(c) != 7 or c[0] in ('Pont',) or c[0].startswith('---'):
            continue
        nev = JELOL.sub('', c[1])
        if c[0].isdigit():
            kid = c[0]
            mod = mk[kid][1] if kid in mk else ''
            mod = PLUSZ_ADAT.get(kid, mod).replace('`', '')
        elif c[0].startswith('11.'):
            kid, mod = '11b', PLUSZ_ADAT['11b']
        elif 'igehely-ugrás' in nev:
            kid, mod = 'ugras', PLUSZ_ADAT['ugras']
        elif 'Ebben a versben' in nev:
            kid, mod = 'D3', PLUSZ_ADAT['D3']
        elif 'AI-' in nev:
            kid, mod = 'D4', PLUSZ_ADAT['D4']
        else:
            raise SystemExit('ismeretlen lekérdezéssor: ' + sor[:60])
        h = c[3]
        hely = ('olvasó' if h.startswith('olvasó') else 'lexikonlap' if h.startswith('lexikonlap')
                else 'kizárandó' if h.startswith('kizárva') else 'kérdéses')
        ki.append((kid, nev, mod, dict(hely=hely, nyers=h, utak=c[4])))

    def kulcs(x):
        m = re.match(r'(\d+)', x[0])
        return (0, int(m.group(1)), x[0]) if m else (1, 0, x[0])
    return sorted(ki, key=kulcs)


def elemek():
    t = k.olvas(k.TERV)
    a = t.index('## 3. Formapárosítás')
    b = t.index('## 3b.')
    ki = []
    for sor in t[a:b].split('\n'):
        if sor.startswith('| ') and sor.count('|') == 8:
            c = k.cellak(sor)
            if c[0] in ('FM',) or c[0].startswith('---'):
                continue
            sors = {'marad': 'marad', 'nem kell': 'nem kell'}.get(c[5], 'kérdéses')
            ki.append(('FM' + c[0], c[1], c[2], dict(sors=sors, utak=c[4])))
    return ki


def f_lista():
    sorok = []
    for sor in k.olvas(FELULET).split('\n'):
        m = re.match(r'^\| (F(?:[1-9]|1\d|2[01])) \| (.*?) \| [A-Z] \|', sor)
        if m:
            sorok.append(f'{m.group(1)}: {m.group(2)}')
    if len(sorok) != 21:
        raise SystemExit(f'az F-sorok száma {len(sorok)}, nem 21')
    return '\n'.join(sorok)


def kerdes():
    lek = '\n'.join(f'P{kid} | {nev} | {mod}' for kid, nev, mod, _ in lekerdezesek())
    el = '\n'.join(f'{kid} | {nev} | {er}' for kid, nev, er, _ in elemek())
    return f"""Te egy tapasztalt információs-architektúra- és bibliatudományi digitális kiadás-tervező vagy. Független, őszinte szakvéleményt kérünk, magyarul. Ne udvariaskodj, ne tölts ki hiányt feltevéssel; ahol nem tudsz ítélni, írd „kérdéses”-nek.

## A helyzet
Egy magyar nyelvű bibliaolvasó felületet (Károli-szöveg, rá épített apparátus) tervezünk. Két külön termékrész van: az olvasó (a felület, ahol az olvasó a szöveget és az apparátust használja) és a lexikonlap (egy-egy motívum hosszú, kutatói cikke; ide az olvasó csak átlép). Már van egy lekérdezés-lista és egy interaktív mockup-elemlista; ezek besorolását mi elvégeztük, most Te végzed el vakon, a mi ítéletünk ismerete nélkül.
Az „utak” a hat olvasói út, kérdés-azonosítókkal (az 1.1, 1.2 stb.). A TSV-ben ezekre hivatkozz „1.5” alakban.

## A hat olvasói út és kérdéseik (a „Válaszoló kártya” és a „Megjegyzés” oszlopot kihagytuk)

{k.utak_szoveg()}

## 1. A 29 olvasói lekérdezés (azonosító | megnevezés | mit ad)
Ezek keresési és megjelenítési kérdések, amelyeket az adatainkra feltehetünk.

{lek}

## 2. A 47 mockup-elem (azonosító | elem | eredet)
A mockupok egy interaktív kísérleti felület elemei. Az „eredet” megmondja, hogy saját adatból, más szoftver mintájából (az F-sor a lenti listára utal), vagy navigációból / kezelőből való-e.

{el}

## 3. Más szoftverek felületi funkciói (az F-sorok az eredet oszlopra hivatkoznak)

{f_lista()}

## A kérés
1. Minden lekérdezésre (a fenti 29-re): hol felel meg? „olvasó” (az olvasó felületén), „lexikonlap” (a motívum cikkének része, az olvasó csak átlép) vagy „kizárandó”; melyik út melyik kérdésére felel (pl. 2.6); egy sor indok. Ha nem tudsz dönteni: „kérdéses”.
2. Minden mockup-elemre (a fenti 47-re): marad (az olvasóba kell) / nem kell / kérdéses; melyik út(ak)ra szolgál (kérdés-azonosítóval vagy úttal, pl. 2.7 vagy 5); egy sor indok.
3. Hiányzó elem vagy lekérdezés: milyen elemre vagy lekérdezésre volna szüksége egy útnak, amely a listákon nincs? Legfeljebb 8, mindegyik egy mondat, az út-kérdés azonosítójával.
4. A válasz végére, két külön kódblokkba, géppel feldolgozható TSV, tabulátorral elválasztva, fejléccel, a megadott azonosítókkal (P…, FM…), pontosan a 29, illetve 47 sorral:
lekerdezes<TAB>hely<TAB>utak<TAB>indok
elem<TAB>sors<TAB>utak<TAB>indok
A „hely” értéke: olvasó / lexikonlap / kizárandó / kérdéses; a „sors” értéke: marad / nem kell / kérdéses. Az „utak” pontosvesszős lista (üres, ha nincs). Az indok egy sor, tabulátor nélkül.
Az 1. és 2. pont tételes ítélete csak a TSV-ben szerepeljen; a 3. pont és egy rövid összefoglaló előtte legyen (összesen legfeljebb kb. 500 szó a TSV-n kívül).
"""


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('--proba', '--eles'):
        raise SystemExit(__doc__)
    szoveg = kerdes()
    with open(os.path.join(ITT, 'kerdes2_szoveg.md'), 'w', encoding='utf-8') as f:
        f.write(szoveg)
    be = len(szoveg) / 2.5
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
        except Exception as e:
            print(f'HIBA: {nev} ({modell}): {type(e).__name__}')
            continue
        ki = v['choices'][0]['message']['content']
        h = v.get('usage', {})
        with open(os.path.join(ITT, f'{nev}_valasz2.md'), 'w', encoding='utf-8') as f:
            f.write(f'<!-- proveniencia: scope=a 29 lekérdezés és a 47 mockup-elem útbesorolása, vak | forras=OpenRouter '
                    f'{v.get("model")} (kért: {modell}), provider={v.get("provider")} | költség={h.get("cost")} USD | '
                    f'tokenek={h.get("prompt_tokens")}+{h.get("completion_tokens")} | ts={ts} -->\n')
            f.write(ki + '\n')
        with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
            f.write('\t'.join([ts, 'besorolas2', modell, str(v.get('model')), str(v.get('provider')),
                               str(h.get('prompt_tokens')), str(h.get('completion_tokens')),
                               str(h.get('cost'))]) + '\n')
        print(f'kész: {nev}_valasz2.md; futott: {v.get("model")}; költség: {h.get("cost")} USD; '
              f'befejezés: {v["choices"][0].get("finish_reason")}')


if __name__ == '__main__':
    main()
