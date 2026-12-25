#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3 (241 A szál): a Perseus-LSJ `orth extent="suff"` alakjainak hibás előtagja (kapitányi döntés, 2026-12-24,
DT-F241kac).

A lista `fajta` oszlopa: `elotag` (hibás előtag) vagy `szokoz` (összetapadt névelő és rövidített alak, KI23.3); a
`tagnt_strong` oszlop a TAGNT-tanú Strongja, ha eltér a sorétól. Ugyanitt a `lsj_szocikk_potlas.tsv` olvasója: a
TBESG-ben összetett lemmájú szavak megadott alakja.

A rögzített Perseus-LSJ (PerseusDL/lexica@1c34cdf756c63cf37db61bd366d733431dbd7aa0) néhány kötőjeles alakja a szomszéd
szócikk vagy szó előtagját kapta (pl. `ἐπιγενν-γίνομαι`), miközben a `key` és a teljes `orth` jó: forráshiba, nem az
átírásé. Javítás csak az előtag (a kötőjel utáni rész változatlan), két tanúval: a TAGNT lemmája és a szócikk saját
címszava. Ami két tanúval nem igazolható, a lista `nyitott` állapotú sora, és nem írható be. Az alakokat a
`naplok/BEOLVASZTAS/tobbi/lsj_elotag.tsv` bemeneti lista hordozza; a javítás a beírással a forrásadatba kerül,
futáskor semmi nem olvassa javítórétegként.

Fogyasztói: `lsj_forras_javit.py --keszit` (a javítótábla újraírása), a `naplok/BEOLVASZTAS/tobbi/` listakészítői
(`szaraz_proba.py`, `lsj_zaras.py`) és a beírás vezérszkriptje (`proba_beiras.py`, a javítótábla sorai).
"""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

JEL = 'KI23.3, kapitányi döntés, 2026-12-24'      # a beírt szövegbe döntésszám nem kerül (E32)
LISTA = 'naplok/BEOLVASZTAS/tobbi/lsj_elotag.tsv'
POTLAS = 'naplok/BEOLVASZTAS/tobbi/lsj_szocikk_potlas.tsv'
SZOKOZ_JEL = 'KI23.3, kapitányi döntés, 2026-12-25'

def _lista(lista=LISTA):
    """A bemeneti lista sorai; az adat a listában áll, a kódban nem (folt-kapu, E49)."""
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), *lista.split('/')),
              encoding='utf-8-sig') as f:
        sorok = [s.rstrip('\r') for s in f.read().split('\n') if s.strip()]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]


def potlasok():
    """{strong: sor} a `POTLAS` listából (`lemma`, `tagnt_hely`, `tagnt_idezet`, `indok`)."""
    return {r['strong']: r for r in _lista(POTLAS)}


def fajta(strong):
    """A javítandó sor fajtája (`elotag` | `szokoz`), vagy None."""
    return {r['strong']: r['fajta'] for r in _lista() if r['allapot'] == 'javitando'}.get(strong)


def javitasok():
    """{strong: (hibás alak, javított alak, a TAGNT helye, a TAGNT lemmája, a szócikk címszava)}."""
    return {r['strong']: (r['hibas'], r['javitott'], r['tagnt_hely'], r['lemma'], r['cimszo'])
            for r in _lista() if r['allapot'] == 'javitando'}


def nyitott():
    """{strong: ok}: a hibafajta megvan, de két tanúval nem javítható, a sor nem írható be."""
    return {r['strong']: r['indok'] for r in _lista() if r['allapot'] == 'nyitott'}


class ElotagHiba(Exception):
    pass


def javit(strong, szoveg):
    """A `strong` szócikkének szövege a javított előtaggal; a többi Strong szövege változatlan. A javítás egyszer
    alkalmazható (már javított szövegen nem változtat); ha a hibás alak nem pontosan egyszer áll, és a javított sem,
    a forrás megváltozott: ElotagHiba."""
    j = javitasok().get(strong)
    if j is None:
        return szoveg
    hibas, jo = j[0], j[1]
    if szoveg.count(hibas) == 1:
        return szoveg.replace(hibas, jo)
    if hibas not in szoveg and szoveg.count(jo) == 1:
        return szoveg
    raise ElotagHiba('%s: a(z) %r alak %d-szor áll a szövegben (várt: 1)' % (strong, hibas, szoveg.count(hibas)))


def nyers(strong, szoveg):
    """A nyers Perseus-szöveg: a `javit` fordítottja (a beírás utáni javítótábla már javított szöveget hordoz; a Perseus
    tanúszövege és az idézet mindkét állapotban ugyanaz)."""
    j = javitasok().get(strong)
    if j is None or j[0] in szoveg or szoveg.count(j[1]) != 1:
        return szoveg
    return szoveg.replace(j[1], j[0])


def idezet(strong, szoveg):
    """A tanúidézet a Perseus-szövegből: a `szoveg` eleje legfeljebb a hibás alakig (az idézet a nyers Perseus-szövegben
    és a beírt cellában is szó szerint áll)."""
    j = javitasok().get(strong)
    if j is None or j[0] not in szoveg:
        return szoveg
    return szoveg[:szoveg.index(j[0])].rstrip()


def tanu(strong):
    """A második tanú tétele a lista `tanuk` mezőjébe (a TAGNT lemmája), vagy None."""
    j = javitasok().get(strong)
    return None if j is None else 'TAGNT::%s::igazol::%s' % (j[2], j[3])


def indoklas(strong, szoveg):
    """A `szoveg` (a lista `indok`, ill. a javítótábla `indoklas` mezője) a javítás megjegyzésével; már megjegyzett
    szövegen nem változtat."""
    j = javitasok().get(strong)
    if j is None:
        return szoveg
    if fajta(strong) == 'szokoz':
        toldas = (' Hiányzó szóköz pótolva (%s): %s → %s; a Perseus-XML-ben a névelő és a rövidített alak összetapadt '
                  '(tou=-i/zontos); a szót a TAGNT lemmája (%s, %s) igazolja.' % (SZOKOZ_JEL, j[0], j[1], j[3], j[2]))
    else:
        toldas = (' Előtag javítva (%s): %s → %s; két tanú: a TAGNT lemmája (%s, %s) és a szócikk címszava (%s).'
                  % (JEL, j[0], j[1], j[3], j[2], j[4]))
    return szoveg if szoveg.endswith(toldas) else szoveg + toldas
