"""F268: a kártyák olvasói-út besorolása három külső modell vak második véleményével (a szerkesztő, 2026-12-08:
„küldjük be külső modelleknek is a besorolást az utakra”).

Vak: a modell nem látja a mi besorolásunkat (kell/nem kell, indok, ★, a „Válaszoló kártya” és a „Megjegyzés” oszlop).
Kapja: a hat út kérdéseit (naplok/F268_OLVASO_TERV.md 2.1-2.7), a 134 kártyát (azonosító, típus, mit kap az olvasó).
Modellek: mint a ../KULSO_JAVITASI_MODSZER_2026-12-05/kerdes4.py MODELLEK listája; a hívás a futtat.py-é (nem másolat).

Használat:  python kerdes.py --proba | --eles
Adatvédelem és kulcs: mint a futtat.py-ban (zdr, data_collection: deny, visszaesés nélkül; OPENROUTER_API_KEY).
"""
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
NAPLOK = os.path.dirname(ITT)
sys.path.insert(0, os.path.join(NAPLOK, 'KULSO_JAVITASI_MODSZER_2026-12-05'))
import futtat as f1  # noqa: E402

TERV = os.path.join(NAPLOK, 'F268_OLVASO_TERV.md')
MERCEK = os.path.join(NAPLOK, 'plusz_adatblokk_2026-12-06', 'kartya_mercek.md')
MODELLEK = [('astra', 'openai/gpt-6.2-astra', (8.00, 40.00)),
            ('codex', 'openai/gpt-5.3-codex', (1.75, 14.00)),
            ('argon', 'google/gemini-4-argon', (4.00, 20.00))]
MAX_KI = 20000
TIPUS_NEV = {'biblia': 'bibliaválasztó', 'blokk': 'blokk', 'szakasz': 'lexikon-szakasz',
             'nem_bekotott': 'be nem kötött tábla'}
ID = re.compile(r'^`([^`]+)`')


def olvas(ut):
    with open(ut, encoding='utf-8') as f:
        return f.read().replace('\r\n', '\n')


def cellak(sor):
    return [c.strip() for c in sor.strip().strip('|').split('|')]


def terv_adatok():
    """azonosító -> dict(tipus, kell, utak): a mi besorolásunk (csak az összevetéshez; a modellnek nem megy)."""
    t = olvas(TERV)
    i = t.index('**A kell-kártyák útonként**')
    j = t.index('### 2.9 A „nem kell” lista')
    k = t.index('### 2.10')
    l = t.index('### 2.11')
    ki = {}
    for sor in t[i:j].split('\n'):
        m = ID.match(sor.lstrip('| ').strip()) if sor.startswith('| `') else None
        if m:
            c = cellak(sor)
            tip = c[1].split(',')[0].strip()
            ki[m.group(1)] = dict(tipus=TIPUS_NEV[tip], kell='igen', utak=c[3].replace(' ', ''))
    nk = 0
    for sor in t[j:k].split('\n'):
        if sor.startswith('| `'):
            c = cellak(sor)
            ki[ID.match(c[0]).group(1)] = dict(tipus=TIPUS_NEV[c[1].split(',')[0].strip()], kell='nem', utak='')
            nk += 1
    for sor in t[k:l].split('\n'):
        if sor.startswith('| `'):
            c = cellak(sor)
            ki[ID.match(c[0]).group(1)] = dict(tipus='blokk', kell='kérdéses', utak='')
    return ki


def mercek_leiras():
    """azonosító -> a kartya_mercek.md 1. oszlopa („Mit kap az olvasó”)."""
    ki = {}
    for sor in olvas(MERCEK).split('\n'):
        if sor.startswith('| `'):
            c = cellak(sor)
            ki[ID.match(c[0]).group(1)] = c[1]
    return ki


# ahol a kartya_mercek.md-ben nincs sor: a tervezőtábla (F268_OLVASO_TERV.md 2.8-2.10) leírásából
POTLAS = {
    'lex.kivonat': 'a motívum kivonata: a neve és az első mondata, a lexikonlapról',
    'lex.4_10': 'a lexikonlap 4_10 alszakasza: a szó magyaros kiejtésének adata',
    'lex.miert_fontos': 'a lexikonlap „Miért fontos ez a lelet” szakasza',
    'lex.egyszeru_kolofon': 'a lexikonlap egyszerű kolofonja (a lap készítésének adatai)',
    'lex.tartalom': 'a lexikonlap tartalomjegyzéke',
    'lex.jelmagyarazat': 'a lexikonlap jelmagyarázata és rövidítései',
    'lex.kolofon': 'a lexikonlap kolofonja',
    'vers.bsb': 'angol szó szavanként (BSB); ÓSZ 21 422 vers; CC0',
    'vers.nave': 'témák a vershez (Nave): 156 214 sor; a témanevek angolok (magyar 0,5%)',
    'szo.nyelvtani': 'a szó-panel szűrője: a nyelvtani szavak (névelő, tárgyjelölő, kötőszó) elkülönítése; 126 Strong',
    'vers.lxx_par': 'a héber és a görög szó együttes előfordulása a versben (statisztika, csak a motívumok 26 héber szavára)',
    'szo.sece_h': 'a Strong rövid angol szócikke (héber)',
    'szo.sece_g': 'a Strong rövid angol szócikke (görög)',
    'szo.tw_h': 'translationWords fogalom-szócikk (angol fordítói segédlet)',
    'szo.tw_g': 'translationWords fogalom-szócikk (angol fordítói segédlet)',
}
LEX_ALT = 'a motívum lexikonlapjának `{}` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)'


def leiras(kid, merc):
    if kid in POTLAS:
        return POTLAS[kid]
    if kid in merc:
        s = merc[kid]
        s = re.sub(r'^\(belső\)\s*', '', s)
        return s
    if kid.startswith('lex.'):
        return LEX_ALT.format(kid[4:])
    raise SystemExit('nincs leírás: ' + kid)


def utak_szoveg():
    t = olvas(TERV)
    i = t.index('### 2.1 Hogyan olvasd')
    j = t.index('### 2.8 A kártya-lefedés')
    ki = []
    for sor in t[i:j].split('\n'):
        if sor.startswith('|'):
            c = cellak(sor)
            if len(c) == 8:  # út-tábla: # | kérdés | válaszoló kártya | mélység | réteg | alapállás | koppintás | megjegyzés
                ki.append('| ' + ' | '.join(c[k] for k in (0, 1, 3, 4, 6)) + ' |')
                continue
            raise SystemExit('váratlan táblasor: ' + sor[:80])
        ki.append(sor)
    s = '\n'.join(ki)
    # a fejléc/elválasztó sorok oszlopszáma is csökkent: a szétválasztó sort pótoljuk
    s = re.sub(r'\|[-| ]*\n(?=\| 1\.1|\| 2\.1|\| 3\.1|\| 4\.1|\| 5\.1|\| 6\.1)', '', s)
    s = re.sub(r'(\| # \| Az olvasó kérdése \| Mélység \| Réteg \| Koppintás \|\n)',
               r'\1|---|---|---|---|---|\n', s)
    return s


def kartya_lista():
    ter = terv_adatok()
    merc = mercek_leiras()
    if len(ter) != 134:
        raise SystemExit(f'a kártyák száma {len(ter)}, nem 134')
    sorok = ['azonosító | típus | mit kap az olvasó']
    for kid in sorted(ter):
        sorok.append(f'`{kid}` | {ter[kid]["tipus"]} | {leiras(kid, merc)}')
    return '\n'.join(sorok)


def kerdes():
    return f"""Te egy tapasztalt információs-architektúra- és bibliatudományi digitális kiadás-tervező vagy. Független, őszinte szakvéleményt kérünk, magyarul. Ne udvariaskodj, ne tölts ki hiányt feltevéssel; ahol nem tudsz ítélni, írd „kérdéses”-nek.

## A helyzet
Egy magyar nyelvű bibliaolvasó felület (Károli-szöveg, rá épített apparátus) kártyákból áll: egy kártya egy adat- vagy tartalomblokk, amelyet az olvasó látni kaphat (egy szó panelján, egy vers nézetén, a keresőben stb.). Összesen 134 kártyánk van. Nem mindegyik kell az olvasónak: van, ami munkaadat, van, ami a motívum-lexikonlapé, van, ami máshol ingyen és jobban megvan. A kártyák besorolását az olvasói utakra mi már elvégeztük; most Te végzed el vakon, a mi ítéletünk ismerete nélkül, hogy összevethessük.
Megjegyzés: a görög Strong-szótári glossza ma 100%-ban magyar (nem 4,9%); ha egy leírás ennek ellentmondana, ez az irányadó.

## A hat olvasói út és kérdéseik (a terv 2.1-2.7 szakasza; a „Válaszoló kártya” és a „Megjegyzés” oszlopot kihagytuk)
Az 1.1, 1.2 stb. a kérdés azonosítója; az utak a TSV-ben „1.5” alakban hivatkozzanak a kérdésekre.

{utak_szoveg()}

## A 134 kártya (azonosító | típus | mit kap az olvasó)
Típusok: blokk (kész tartalomblokk), lexikon-szakasz (a motívum lexikonlapjának egy szakasza), be nem kötött tábla (adat, amely még nincs blokkba kötve), bibliaválasztó (a fejezetlap szövegváltozata).

{kartya_lista()}

## A kérés
1. Minden kártyára, mind a 134-re: kell-e az olvasónak (igen / nem / kérdéses); melyik út(ak) melyik kérdésére felel (pl. 2.1, 3.3); egy sor indok. „Kell” az, ha legalább egy kérdésre válaszol, és az olvasó nem kap rá jobb magyar vagy ingyenes forrást más kártyától. Ahol egy kártya csak adatként kell egy másik mögött, az is „igen”, az indokban jelezd.
2. Hiányzó út vagy útkérdés: melyik valódi olvasói kérdésre (vagy útra) nincs kártya? Legfeljebb 8, mindegyik egy mondat.
3. A 10 kártya, amitől a felület a leggazdagabb lenne (azonosítók, egy-egy mondat indokkal).
4. A válasz végére, egyetlen kódblokkba, géppel feldolgozható TSV, tabulátorral elválasztva, fejléccel, pontosan 134 sorral (a leírásbeli azonosítókkal, visszaidézőjel nélkül):
kartya<TAB>kell<TAB>utak<TAB>indok
Az „utak” a kérdés-azonosítók pontosvesszős listája (üres, ha nem kell), a „kell” értéke: igen / nem / kérdéses. Az indok egy sor, tabulátor nélkül.
A TSV-blokk legyen a válasz utolsó eleme; az 1-3. pont előtte, tömören (összesen legfeljebb kb. 700 szó a TSV-n kívül).
"""


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('--proba', '--eles'):
        raise SystemExit(__doc__)
    szoveg = kerdes()
    with open(os.path.join(ITT, 'kerdes_szoveg.md'), 'w', encoding='utf-8') as f:
        f.write(szoveg)
    be = len(szoveg) / 2.5  # magyar szöveg, tokenbecslés óvatosan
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
        except Exception as e:  # egy modell hibája ne állítsa meg a többit (a kulcs nem kerül a hibaüzenetbe)
            print(f'HIBA: {nev} ({modell}): {type(e).__name__}')
            continue
        ki = v['choices'][0]['message']['content']
        h = v.get('usage', {})
        with open(os.path.join(ITT, f'{nev}_valasz.md'), 'w', encoding='utf-8') as f:
            f.write(f'<!-- proveniencia: scope=a 134 kártya olvasói-út besorolása, vak | forras=OpenRouter '
                    f'{v.get("model")} (kért: {modell}), provider={v.get("provider")} | költség={h.get("cost")} USD | '
                    f'tokenek={h.get("prompt_tokens")}+{h.get("completion_tokens")} | ts={ts} -->\n')
            f.write(ki + '\n')
        with open(os.path.join(ITT, 'naplo.tsv'), 'a', encoding='utf-8') as f:
            f.write('\t'.join([ts, 'besorolas', modell, str(v.get('model')), str(v.get('provider')),
                               str(h.get('prompt_tokens')), str(h.get('completion_tokens')),
                               str(h.get('cost'))]) + '\n')
        print(f'kész: {nev}_valasz.md; futott: {v.get("model")}; költség: {h.get("cost")} USD; '
              f'befejezés: {v["choices"][0].get("finish_reason")}')


if __name__ == '__main__':
    main()
