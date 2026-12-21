"""lapgen.megjelenites.md.eleje — a lap kerete, első rész (S8a): a lap eleje, a Kivonat, a Tartalomjegyzék és a
Jelmagyarázat.

Minden látható mondat a sablontáblából jön (`fej.*`, `kivonat.*`, `tartalom.*`, `jm.*`); a Kivonat a kézi forrás
rése, változatlanul. Minden szakaszszám, szakaszcím és belső horgony a szakaszrendből jön (GK-10): a
Tartalomjegyzék a szakaszrend nézetének minden szakaszát sorolja (a még el nem készülteket is, mert a lap szerkezete
a szakaszrend), a Jelmagyarázat két szakaszhivatkozása (a szótári pontok, a Hatástörténet) a sorszámot kéri le.
"""
from lapgen import konfig
from lapgen.megjelenites.md import keret as K
from lapgen.megjelenites.md.iro import horgony_jel
from lapgen.szamitas.szocikkek import TARTALOM_NELKULI
from lapgen.szakaszok import KRITERIUM_HORGONY, MEGHATAROZAS_HORGONY, TAGABB_HORGONY
from lapgen.szoveg import cim_horgony, mondatkezdo, mondatzaro, prov

FEJ, KIVONAT, TARTALOM, JELMAGYARAZAT = 'fej', 'kivonat', 'tartalom', 'jelmagyarazat'
SZOCIKKEK, HATASTORTENET = 'szocikkek', 'hatastortenet'
NEM_LISTAZOTT = (FEJ, TARTALOM)   # a Tartalomjegyzék önmagát és a lap elejét nem sorolja
SZOTARI_PONTOK = 'jm.szotari_pontok'
HATAS_KULCSOK = ('jm.t10',)       # a Hatástörténet sorszámát kérő sor(ok)
SZOTAR_KULCSOK = ('jm.t15',)      # a szótárak nevét a névtáblából (`irod_szotar`) kérő sor(ok) (O12)

# A Jelmagyarázat törzsének sorai a sablontábla kulcsaival, sorrendben; az üres karakterlánc üres sor.
TORZS = (
    'jm.t01',
    'jm.t02',
    'jm.t03',
    'jm.t04',
    'jm.t05',
    '',
    'jm.t06',
    'jm.t07',
    'jm.t08',
    'jm.t09',
    'jm.t10',
    'jm.t11',
    '',
    'jm.t12',
    'jm.t13',
    'jm.t14',
    '',
    'jm.t15',
    'jm.t16',
    'jm.t17',
    'jm.t18',
    'jm.t19',
    'jm.t20',
    'jm.t21',
    'jm.t22',
    '',
    'jm.t23',
    'jm.t24',
    'jm.t25',
    '',
    'jm.szotari_pontok',
    '',
    'jm.t26',
    'jm.t27',
    '',
    'jm.t28',
    'jm.t29',
    'jm.t30',
    '',
    'jm.t31',
    'jm.t32',
    'jm.t33',
    'jm.t34',
    '',
    'jm.t35',
    'jm.t36',
)


def megjelenit_fej(iro, m, keret, forrasok):
    ny = keret.ny
    iro.sor(prov('GENERÁLT: {} | rések: {}', konfig.GENERATOR_JELOLO, m.forras_study))
    iro.ures()
    iro.cimsor(1, ny.s('fej.cim', cim=m.cim))
    iro.ures()
    if m.meghatarozas is not None and m.azonossag is not None:
        motivum = ny.s('fej.motivum', megh=m.meghatarozas, azon=ny.nev('azonossag', m.azonossag))
    elif m.meghatarozas is not None:
        motivum = ny.s('fej.motivum.megh', megh=m.meghatarozas)
    elif m.azonossag is not None:
        motivum = ny.s('fej.motivum.azon', azon=ny.nev('azonossag', m.azonossag))
    else:
        motivum = ny.s('fej.motivum.cim', cim=m.cim)
    iro.sor(horgony_jel(MEGHATAROZAS_HORGONY), motivum)
    iro.ures()
    # a kritérium egyetlen teljes helye a lap eleje; a horgonyára hivatkozik az 1.1 és a többi szakasz (DT872)
    kriterium = mondatzaro(mondatkezdo(m.kriterium))   # önálló mondat a cím után (F241.Z16, O3)
    iro.sor(horgony_jel(KRITERIUM_HORGONY), ny.s('fej.hatar', cim=ny.s('fej.hatar.cim'), kriterium=kriterium))
    iro.ures()
    iro.sor(horgony_jel(TAGABB_HORGONY), ny.s('fej.tagabb', fol=mondatkezdo(m.folerendelt)))
    iro.ures()
    iro.sor(ny.s('fej.kolofon', horgony=cim_horgony(ny.s('cim.kolofon'))))
    iro.ures()


def megjelenit_kivonat(iro, m, keret, forrasok):
    ny = keret.ny
    iro.cimsor(2, ny.s('cim.kivonat'))
    iro.ures()
    K.olvasoi_bekezdes(iro, ny.s('kivonat.olvasoi'))
    for sor in m.sorok:
        if sor is None:
            iro.ures()
        else:
            iro.sor(sor)
    iro.ures()


def _cim(keret, leiro):
    if leiro.szamozott:
        return K.szamozott_cim(keret, leiro.azonosito)
    return keret.ny.s(keret.rend.cim_kulcs(leiro.azonosito))


def tartalom_elemek(keret):
    """A Tartalomjegyzék szakaszai a szakaszrendből: (cím, horgony) párok."""
    ki = []
    for leiro in keret.rend.mind():
        if leiro.nezet != konfig.NEZET_TUDOMANYOS or leiro.azonosito in NEM_LISTAZOTT or leiro.alresz:
            continue
        cim = _cim(keret, leiro)
        ki.append((cim, cim_horgony(cim)))
    return ki


def megjelenit_tartalom(iro, m, keret, forrasok):
    ny = keret.ny
    iro.cimsor(2, ny.s('cim.tartalom'))
    iro.ures()
    K.blokk_nyit(iro, keret, TARTALOM, forrasok)
    K.olvasoi_bekezdes(iro, ny.s('tartalom.olvasoi'))
    elemek = tartalom_elemek(keret)
    iro.sor(ny.s('tartalom.hatokor', n=len(elemek)))
    iro.ures()
    for cim, horgony in elemek:
        iro.sor(ny.s('tartalom.elem', cim=cim, horgony=horgony))
    iro.ures()
    K.blokk_zar(iro, keret, TARTALOM)


def _szotari_pontok(keret):
    """A 4. szakasz pontrendszerének magyarázata számok nélkül: a szavankénti és a motívum egészére vonatkozó pontok
    neve. A lapon csak a tartalommal bíró pont áll, a számozás ehhez igazodik (Z13 O70, D55 10.). A pontszám betűjelét
    (G görög, H héber, K közös; F241-KI16-SZ1) a sablon mondata a szakaszszám nélkül magyarázza."""
    ny = keret.ny
    lathato = [n for n in range(konfig.PONT_ALAPJELENTES, konfig.PONT_PARHUZAM + 1) if n not in TARTALOM_NELKULI]
    nev = lambda n: ny.nev('szotari_pont_mondatkozi', str(n))   # noqa: E731
    return ny.s(SZOTARI_PONTOK, cim=K.szamozott_cim(keret, SZOCIKKEK),
                szavankenti=[nev(n) for n in lathato if n <= konfig.PONT_KIEJTES],
                kozos=[nev(n) for n in lathato if n > konfig.PONT_KIEJTES])


def megjelenit_jelmagyarazat(iro, m, keret, forrasok):
    ny = keret.ny
    iro.cimsor(2, ny.s('cim.jelmagyarazat'))
    iro.ures()
    K.blokk_nyit(iro, keret, JELMAGYARAZAT, forrasok)
    K.olvasoi_bekezdes(iro, ny.s('jm.olvasoi'))
    iro.sor(ny.s('jm.hatokor'))
    iro.ures()
    for kulcs in TORZS:
        if not kulcs:
            iro.ures()
        elif kulcs == SZOTARI_PONTOK:
            iro.sor(_szotari_pontok(keret))
        elif kulcs in HATAS_KULCSOK:
            iro.sor(ny.s(kulcs, hatas=keret.rend.sorszam(HATASTORTENET)))
        elif kulcs in SZOTAR_KULCSOK:
            iro.sor(ny.s(kulcs, szotarak=[ny.nev('irod_szotar', k) for k in konfig.JM_SZOTARAK]))
        else:
            iro.sor(ny.s(kulcs))
    iro.ures()
    K.blokk_zar(iro, keret, JELMAGYARAZAT)
