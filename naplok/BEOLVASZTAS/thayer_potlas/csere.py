"""A DT-F241dmi pótlásának cserelistája (név szerinti engedély): a nyers Thayer.lexicon „<” jele mögött kiesett szöveg 12 szakaszban, és a
G4404, G4406 címszóneve. Kimenet: eszkozok/beolvaszto/nev_engedely/thayer_potlas.tsv. Futtatás a repó gyökeréből, a beírás előtti fán:
  python naplok/BEOLVASZTAS/thayer_potlas/csere.py
"""
import hashlib
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, 'eszkozok/beolvaszto')
import beolvaszt as B  # noqa: E402

MODELL = 'claude-opus-5-6'
KI = 'eszkozok/beolvaszto/nev_engedely/thayer_potlas.tsv'
# (Strong, szakasz): [(angol régi, angol új, magyar régi, magyar új)]
SOROK = {
    ('G0575', 13): [('ἀπό πρωι Act 28:23', 'ἀπό πρωι, Act 28:23', 'ἀπό πρωι ApCsel 28:23', 'ἀπό πρωι, ApCsel 28:23')],
    ('G0846', 23): [('ἐν τῷ αὐτῷ νοι 1Co 12:4', 'ἐν τῷ αὐτῷ νοι); 1Co 12:4', 'ἐν τῷ αὐτῷ νοι 1Kor 12:4', 'ἐν τῷ αὐτῷ νοι); 1Kor 12:4')],
    ('G1100', 4): [('critical editions τῷ νοι λαλεῖν', 'critical editions τῷ νοι) λαλεῖν',
                    'a kritikai kiadások τῷ νοι λαλεῖν', 'a kritikai kiadások τῷ νοι) λαλεῖν')],
    ('G3536', 2): [('(Νινευι Νινιος in', '(Νινευι, which see), equivalent to Νινιος in', '(Νινευι Νινιος Hérodotosznál',
                    '(Νινευι, l. ott), = Νινιος Hérodotosznál')],
    ('G3563', 4): [('dative νοι νου, νώ', 'dative νοι (so in later Greek for the earlier forms νου, νώ', 'részes eset νοι νου, νώ',
                    'részes eset νοι (így a későbbi görögben a korábbi alakok helyett: νου, νώ')],
    ('G4151', 6): [('opposed to τῷ νοι 1Co 14:15', 'opposed to τῷ νοι, 1Co 14:15', 'a τῷ νοι szóval 1Kor 14:15', 'a τῷ νοι szóval, 1Kor 14:15')],
    ('G4404', 2): [
        ('(WH πρωι πρώ (cf.', '(WH πρωι (cf. Iota, at the end)) (Attic πρώ (cf.', '(WH πρωι πρώ (vö.', '(WH πρωι (vö. Iota, a végén)) (attikai πρώ (vö.'),
        ('(πρωι σκοτίας', '(πρωι, σκοτίας', '(πρωι σκοτίας', '(πρωι, σκοτίας'),
        ("λίαν πρωι β'. ii.", "λίαν πρωι, followed (in R G) by a genitive of the day (cf. Kühner, § 414, 5 c. β'. ii.", "λίαν πρωι β'. ii.",
         "λίαν πρωι, utána (R G-ben) a napot megnevező birtokos eset áll (vö. Kühner, § 414, 5 c. β'. ii."),
        ('ἅμα πρωι Mat 20:1', 'ἅμα πρωι, Mat 20:1', 'ἅμα πρωι Mt 20:1', 'ἅμα πρωι, Mt 20:1'),
        ('ἐπί τό πρωι Mar 15:1', 'ἐπί τό πρωι, Mar 15:1', 'ἐπί τό πρωι Mk 15:1', 'ἐπί τό πρωι, Mk 15:1'),
        ('B. D. under the word )), Mar 13:35', 'B. D. under the word Watches of the Night)), Mar 13:35', 'B. D. a címszónál )), Mk 13:35',
         'B. D. a Watches of the Night címszónál)), Mk 13:35')],
    ('G4405', 4): [('(πρωι early, pertaining', '(πρωι), early, pertaining', '(πρωι korai, a reggelre', '(πρωι), korai, a reggelre')],
    ('G4406', 4): [('(πρωι early: ὑετός', '(πρωι), early: ὑετός', '(πρωι korai: ὑετός', '(πρωι), korai: ὑετός'),
                   ('B. D. under the word )), Jam 5:7', 'B. D. under the word Rain)), Jam 5:7', 'B. D. a címszónál )), Jak 5:7',
                    'B. D. a Rain címszónál)), Jak 5:7')],
    ('G4407', 2): [('(πρωι ὁ ἀστήρ', '(πρωι), pertaining to the morning: ὁ ἀστήρ', '(πρωι ὁ ἀστήρ', '(πρωι), a reggelre vonatkozó: ὁ ἀστήρ')],
    ('G5132', 5): [('Additions to παρατιθέναι', 'Additions to ): παρατιθέναι', 'kiegészítéseiről: παρατιθέναι', 'kiegészítéseiről): παρατιθέναι')],
    ('G5567', 4): [
        ('τῷ νοι 1Co 14:15.', "τῷ νοι, 'I will sing God's praises indeed with my whole soul stirred and borne away by the Holy Spirit, but I will "
         "also follow reason as my guide, so that what I sing may be understood alike by myself and by the listeners', 1Co 14:15.",
         'τῷ νοι 1Kor 14:15.', 'τῷ νοι, „Isten dicséretét ugyan egész, a Szent Szellemtől megindított és magával ragadott lelkemmel éneklem, de '
         'az értelmet is vezetőmül követem, hogy amit énekelek, azt magam is, a hallgatók is egyaránt értsék”, 1Kor 14:15.')],
}
# ahol szó is került a magyarba (a csak írásjelet kapó cella modellje nem változik)
FORDITOTT = (('G3536', 2), ('G3563', 4), ('G4404', 2), ('G4406', 4), ('G4407', 2), ('G5567', 4))


def main():
    tablak = B.Tablak('.')
    sz, f = tablak.tabla('adat/thayer_szakaszok.tsv'), tablak.tabla(B.FORDITASOK)
    angol, magyar, modell = [], [], []

    def sor(tabla, kulcs, mezo, cella, regi, uj, strong, idezet, par=''):
        assert cella.count(regi) == 1, (kulcs, mezo, regi, cella.count(regi))
        h = hashlib.sha1(cella.encode('utf-8')).hexdigest()
        return '\t'.join((tabla, kulcs, mezo, '1/1', regi, uj, 'potlas', '%s::%s::igazol::%s' % (B.LEXIKON_TANU, strong, idezet),
                          'a nyers lexikon „<” jele mögött, ill. címszó-hivatkozásában kiesett szöveg pótlása (DT-F241dmi, a kapitány döntése)'
                          + ('; angol_par=„%s”' % par if par else ''),
                          'scope=%s sz%s | forras=konkordancia/lexikonok_nyers/Thayer.lexicon | elofordulas=1/1 | cella_sha1=%s | ts=2026-12-28'
                          % (strong, kulcs.split('sorszam=')[-1] if 'sorszam=' in kulcs else kulcs.split('jelentes_szam=sz')[1].split('|')[0], h),
                          '-', h))
    for (st, n), cserek in SOROK.items():
        ke = 'strong=%s|sorszam=%d' % (st, n)
        en = sz.cella(sz.keres(ke), 'szoveg')
        kh = 'szotar=Thayer|strong=%s|entry_id=G%d|jelentes_szam=sz%d|mezo=forditas_hu' % (st, int(st[1:]), n)
        i = f.keres(kh)
        for er, eu, mr, mu in cserek:
            angol.append(sor('adat/thayer_szakaszok.tsv', ke, 'szoveg', en, er, eu, st, eu))
            magyar.append(sor(B.FORDITASOK, kh, 'forditas_hu', f.cella(i, 'forditas_hu'), mr, mu, st, eu, eu))
        if (st, n) in FORDITOTT:
            m = f.cella(i, 'modell')
            modell.append(sor(B.FORDITASOK, kh, 'modell', m, m, '%s; %s (kiegészítés)' % (m, MODELL), st, cserek[0][1], cserek[0][1]))
    with open(KI, 'w', encoding='utf-8', newline='\n') as ki:
        ki.write('# Név szerinti engedély (DT-F241dmi): a Thayer-szakaszból kiesett szöveg pótlása; egyben a beírandó Csere-TSV. A lenyomatát a '
                 'beolvaszt.py ENGEDELY_LISTAK rögzíti. Írta: naplok/BEOLVASZTAS/thayer_potlas/csere.py.\n')
        ki.write('\t'.join(B.CSERE_OSZLOPOK + ('regi_proba', 'cella_hash')) + '\n' + '\n'.join(angol + magyar + modell) + '\n')
    with open(KI, 'rb') as x:
        print('%d angol, %d magyar, %d modell sor; lenyomat: %s' % (len(angol), len(magyar), len(modell), B.engedely_lenyomat(x.read())))


if __name__ == '__main__':
    main()
