"""vak_kieses3.py — a vak_kieses2 öt elfogadott kontrolljának ismétlése széles részlettel (F241-KI23.7).

  python vak_kieses3.py huz --gyoker <állapot> --ki <mappa a repón kívül>    # egy lap, 10 tétel + vak/kulcs_kieses3.tsv
Az öt kontrollcella (H7088, H7788, H7069, H1755, H8130) rontása: a jel két szóval arrébb kerül. A „Másik kiadás” részlete az
archívumból széles (130-130 jel), és a húzás csak akkor enged egy kontrollt, ha az eltolt jel szomszédai a részletben is állnak.
`--csak-h8130 <régi szövegrész>`: a H8130 ismétlése (lap4, kulcs_kieses4), a jel a megadott szövegrész után; ott az első
rontás véletlenül egy másik valódi kiesés helyére esett. Mellé öt valódi, eddig nem mutatott sor, keverve; az olvasó az arányt nem tudja."""
import json
import os
import random
import re
import sys

from kozos import ITT, ir, szotarak

SEF = os.environ['PARDES_TANU_BDB']
KONTROLL = ['M024', 'M038', 'M050', 'M088', 'M102']


def ertekek(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                if k in ('definition', 'headword'):
                    yield v
            else:
                yield from ertekek(v)
    elif isinstance(o, list):
        for v in o:
            yield from ertekek(v)


def szeles(d):
    """A Sefaria-idézet 130-130 jellel bővítve, címke nélkül."""
    _, fajl, _, idezet = d['tanuk'].split('::', 3)
    with open(os.path.join(SEF, fajl), encoding='utf-8') as f:
        t = re.sub(r'<[^>]*>', '', ' '.join(ertekek(json.load(f))))
    t = ' '.join(t.split())
    p = t.find(' '.join(idezet.split()))
    if p < 0:
        raise SystemExit('HIBA: az idézet nincs meg: %s' % d['kulcs'])
    return t[max(0, p - 130):p + len(idezet) + 130]


def main():
    gy, ki = sys.argv[sys.argv.index('--gyoker') + 1], sys.argv[sys.argv.index('--ki') + 1]
    C = {}
    for r in szotarak(gy, 'adat/bdb_szakaszok.tsv'):
        C['strong=%s|sorszam=%s' % (r['strong'], r['sorszam'])] = r['szoveg']
    for r in szotarak(gy, 'adat/forditasok.tsv'):
        if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
            C['szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu'
              % (r['strong'], r['entry_id'], r['jelentes_szam'])] = r['forditas_hu']
    hely = sys.argv[sys.argv.index('--csak-h8130') + 1] if '--csak-h8130' in sys.argv else None
    n = 4 if hely else 3
    regi = {d['azon']: d for d in szotarak(ITT, 'vak/kulcs_kieses2.tsv')}
    L = szotarak(ITT, 'csere/kieses_jel.tsv')
    az = lambda d: (d['kulcs'], d['elofordulas'], d['regi'], d['uj'])  # noqa: E731
    lat = {az(d) for d in regi.values()}
    rnd = random.Random(202612242 + n - 3)
    tetel = [('kontroll', next(d for d in L if az(d) == az(regi[m]))) for m in (KONTROLL if not hely else ['M102'])]
    tetel += [('valodi', d) for d in rnd.sample([d for d in L if az(d) not in lat], 5)]
    rnd.shuffle(tetel)
    kulcs, lap = [], []
    for i, (fajta, d) in enumerate(tetel, 1):
        s, masik = C[d['kulcs']], szeles(d)
        k = int(d['elofordulas'].split('/')[0])
        p = [m.start() for m in re.finditer('(?=%s)' % re.escape(d['regi']), s)][k - 1]
        el, uj, ut = s[max(0, p - 110):p], d['uj'], s[p + len(d['regi']):p + len(d['regi']) + 80]
        if fajta == 'kontroll':
            uj = uj.replace('[…]', '', 1)
            szavak = [m for m in re.finditer(r'\S+', ut)]
            # a jel a hely utáni második szó mögé kerül: ez a szó a széles részlet hosszán belül van
            q = szavak[1].end()
            if '[…]' in ut[:q + 5]:
                q = szavak[2].end()
            if hely:
                q = ut.index(hely) + len(hely)
            ut = ut[:q] + ' […]' + ut[q:]
        kulcs.append(['N%02d' % i, fajta, d['tabla'], d['kulcs'], d['elofordulas'], d['regi'], d['uj']])
        lap.append('## N%02d\nCella: …%s%s%s…\nMásik kiadás: …%s…\n' % (i, el, uj, ut, masik))
    ir('vak/kulcs_kieses%d.tsv' % n, 'az öt elfogadott kontroll ismétlése széles részlettel, mag 202612242 (3. lap), 202612243 (4. lap); olvasónak nem adható',
       ['azon', 'fajta', 'tabla', 'kulcs', 'elofordulas', 'regi', 'uj'], kulcs, 'csere/kieses_jel.tsv + vak/kulcs_kieses2.tsv')
    with open(os.path.join(ki, 'lap%d.md' % n), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lap))


if __name__ == '__main__':
    main()
