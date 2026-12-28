"""KI23.3 — a szerkesztő döntése (2026-12-23: „Igen, törölhető”, a 656 A1–A4 helykitöltő sorra) szerinti kiürítési lista: lsj_potszoveg.tsv.

A 656 régi szöveg átnézése: a szó görög alakja(i) után csak a modul mondata állhat (név-helyőrző, „no Definition found”, Strong-féle
származtatás vagy nyelvtani megjegyzés). Amelyikben ezen túl jelentés, idézet, forráshely vagy LSJ-utaló áll, nyitva marad:
  * gép: maradék latin szó a MONDAT mintán kívül, vagy a megjegyzés után görög alak;
  * a gazda átnézése (manual): KEZI.
A kiürítés a cella szövegét törli, a Strong-sor marad. A `lsj_potszoveg_csere.tsv` a közös beolvasztó oszlopaival áll (üres `uj`).
"""
import collections, os, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ITT)
from lsj_vak_minta import tabla  # noqa: E402
from sornaplo import alap_commit  # noqa: E402
# a megjelölt, de átnézés után helykitöltőnek bizonyult sor: G3801 (a kifejezés maga hat görög szó, utána csak „no Definition found”)
ATNEZVE = {'G3801'}
KEZI = {'G4555': 'jelentés is áll benne („sardine”)', 'G0095': 'LSJ-szerű utaló („see …”)', 'G0147': 'LSJ-szerű utaló, határozói alakkal („see … Adv.”)',
        'G0274': 'LSJ-szerű utaló, határozói alakkal („see … Adv.”)',
        'G1672': 'van Perseus-szócikke (Ἕλλην, eng5#n33819), de az összetett TBESG-lemma (Ἕλλην=Ἕλλην) miatt a gép nem találta, és így nincs a jóváhagyott 292 szó között; ezen kívül a Perseus egymagában nem tanú, a TAGNT-vel csak egy számító tanú van',
        'G1673': 'van Perseus-szócikke (Ἑλληνικός, eng5#n33822), de az összetett TBESG-lemma (Ἑλληνικός=Ἑλληνικός) miatt a gép nem találta, és így nincs a jóváhagyott 292 szó között; ezen kívül a Perseus egymagában nem tanú, a TAGNT-vel csak egy számító tanú van',
        'G1674': 'van Perseus-szócikke (Ἑλληνίς, eng5#n33824), de az összetett TBESG-lemma (Ἑλληνίς=Ἑλληνίς) miatt a gép nem találta, és így nincs a jóváhagyott 292 szó között; ezen kívül a Perseus egymagában nem tanú, a TAGNT-vel csak egy számító tanú van',
        'G2203': 'van Perseus-szócikke (Ζεύς, eng7#n46195), de az összetett TBESG-lemma (Ζεύς, Δίς) miatt a gép nem találta, és így nincs a jóváhagyott 292 szó között; ezen kívül a Perseus egymagában nem tanú, a TAGNT-vel csak egy számító tanú van',
        'G2972': 'van Perseus-szócikke (Κῶς, a sziget; eng11#n61401), de a TBESG-lemma ékezete (Κώς) eltér: a pontos kulcs nem találja, ékezet nélkül három szócikk adódik (Κῶς, κῶς A, κῶς B); a kézi kiválasztáshoz vak ítélet kell, az nincs',
        'G4218': 'a Perseus-LSJ a simuló ποτέ-t a πότε (G4219) szócikkében tárgyalja (eng17#n85971: „indef. ποτε … enclit. Particle”); önálló szócikke nincs, a szülőszócikk jelzéssel való beírása szerkesztői döntés és vak ítélet nélkül nem mehet',
        'G4894': 'a Perseus-LSJ tárgyalja (σύνοιδα, eng21#n100771; a TAGNT lemmája „συνείδω, σύνοιδα”; az ApCsel 12:12 és 14:6 a συνοράω alakja, a szócikk kiválasztása nem gépi), a gép csak a pontos kulcsot nézte; a „nincs szócikk” okkal nem üríthető (kapitányi döntés, 2026-12-25)',
        'G0508': 'a Perseus-LSJ tárgyalja (ἀνώγαιον vagy ἀνώγεον, eng1#n10925), a gép csak a pontos kulcsot nézte; a „nincs szócikk” okkal nem üríthető (kapitányi döntés, 2026-12-25)',
        'G1101': 'a Perseus-LSJ tárgyalja (γλωσσοκομεῖον, eng3#n22442), a gép csak a pontos kulcsot nézte; a „nincs szócikk” okkal nem üríthető (kapitányi döntés, 2026-12-25)',
        'G1383': 'a Perseus-LSJ tárgyalja (δοκιμεῖον, eng4#n27868), a gép csak a pontos kulcsot nézte; a „nincs szócikk” okkal nem üríthető (kapitányi döntés, 2026-12-25)',
        'G2823': 'a Perseus-LSJ tárgyalja (κρίβανος, „Att. for κλίβανος”, eng11#n59937), a gép csak a pontos kulcsot nézte; a „nincs szócikk” okkal nem üríthető (kapitányi döntés, 2026-12-25)'}
# a teljes kiürítés kimarad a kiadásból (kapitányi döntés, 2026-12-27, DT-F241dla): a vak minta új soraiban is volt hibás; üres érték: a kiürítés megy
KIMARAD = 'a kiürítés kimarad a kiadásból (kapitányi döntés, 2026-12-27); kiadás után külön tétel'
SZAVAK = set('''this entry is a name title city people river land or tribe and not defined by lsj note there are some exceptions they will have
definitions found no definition from the of same as base compound derivative derivation presumed adverb adveb frm to with and that see neuter feminine masculine
plural singular genitive dative accusative case comparative superlative irregular continued diminutive prolonged form alternate contraction for intensive
negative particle first frist second third person parson present past future tense indicative imperative infinitive participle active middle voice reflexive used
impersonally in at stage provincial noun adjective article without properly concrete respectively compare latter part being implied another
perhaps through apparently an its it'''.split())


def main():
    ki, csere = [], []
    for r in tabla('lsj_nincs_szocikk.tsv'):
        s, o, t = r['strong'], r['osztaly'], r['regi']
        if not re.match('A[1-4]_', o):
            ki.append((s, o, 'nyitott', 'a döntés nem erre az osztályra szól', r['cella_hash'], t)); continue
        test = re.sub(r'\bG\d+\b', ' ', t)
        latin = [w for w in re.findall(r'[A-Za-z]+', unicodedata.normalize('NFD', test)) if w.lower() not in SZAVAK and w not in ('i', 'I')]
        fej = re.match(r'[^A-Za-z]*', t).group(0)
        vege = re.findall(r'[Ͱ-Ͽἀ-῿]{2,}', t[len(fej):]) if re.search('[A-Za-z]{2}', t) else []
        szo = re.findall(r'[Ͱ-Ͽἀ-῿̀-ͯ]+', fej)
        gond = KEZI.get(s) or ('ismeretlen szó: %s' % ' '.join(latin) if latin else '') or ('görög alak a megjegyzés után: %s' % ' '.join(vege) if vege else '') \
            or ('sok görög alak: %s' % fej.strip() if len(szo) > 6 and s not in ATNEZVE else '') or KIMARAD
        ki.append((s, o, 'nyitott' if gond else 'uritheto', gond or 'csak helykitöltő', r['cella_hash'], t))
        if not gond:
            csere.append(('konkordancia/LSJ_teljes.tsv', 'Strong_padded=' + s, 'Teljes_szocikk', '1/1', t, '', 'lsj_potszoveg_torles', '-',
                          'a modul helykitöltő szövege, nem LSJ (%s); a szerkesztő, 2026-12-23: „Igen, törölhető”' % o,
                          'scope=lsj_nincs_szocikk A1–A4 | forras=lsj_potszoveg.py | ts=2026-12-23', '-', r['cella_hash']))
    fejsor = '# GENERÁLT: naplok/BEOLVASZTAS/tobbi/lsj_potszoveg.py | scope=%d nincs_szocikk sor | forras=lsj_nincs_szocikk.tsv + manual átnézés (claude-opus-5-6) | alap=%s | ts=2026-12-23' % (len(ki), alap_commit('konkordancia/LSJ_teljes.tsv'))
    for nev, fej, sorok in (('lsj_potszoveg.tsv', 'strong osztaly allapot ok cella_hash regi', ki),
                            ('lsj_potszoveg_csere.tsv', 'tabla kulcs mezo elofordulas regi uj ok tanuk indok proveniencia regi_proba cella_hash', csere)):
        szoveg = fejsor + '\n' + '\n'.join('\t'.join(x) for x in [tuple(fej.split())] + sorok) + '\n'
        with open(os.path.join(ITT, nev), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
    for k, n in sorted(collections.Counter((x[1], x[2]) for x in ki).items()):
        print(n, *k)
    for x in ki:
        if x[2] == 'nyitott' and x[1][:2] in ('A1', 'A2', 'A3', 'A4'):
            print(x[0], x[1][:2], x[3], '|', x[5][:200])


if __name__ == '__main__':
    main()
