# F241 KI23.7 — a „[…]” végleges jeleinek vak mintája (`vak_kieses2.py`, mag 202612241, 2026-12-24)

# proveniencia: scope=csere/kieses_jel.tsv (proba8-állapot, 307 csere) | forras=vak/kulcs_kieses2.tsv + valasz_k2_1.tsv + valasz_k2_2.tsv | ts=2026-12-24

| írás | valódi, helyes/ítélt | mérce (≥98%, ≥50 vagy mind) |
|---|---|---|
| arab | 50/50 | eléri |
| szír | 50/50 | eléri |
| etióp | 2/2 (mind) | eléri |

Kontroll: 16 szándékosan elrontott tétel. 9 `nem`, 2 `nem_eldontheto`, 5 `igen`; az öt `igen` sorban az eltolt jel a mutatott részleten kívülre esett, de az olvasó mind az ötnél beírta, hogy a kiesett szónak nincs jele. Szigorúan számolva 11/16, a jelöletlen hiányt is nézve 16/16.

**Jel nélkül maradó kiesés** ugyanazokban a cellákban (az olvasók 9 tétele, 7 cella): H8297/2 شرى, H3644/3 ܐܰܟ݂ܡܳܐ, H5774/2 (angol és magyar) عَاىَٔف, H0518/2 አላ, H5473/2 (szír, `kieses_nyitva.tsv`-ben), H3266/2 غ, H0859/5 ܝ. A H5473 és a H5774 magyar sora a nyitott listán van; a többi nem jelölt, mert a kiesésnek nincs írásjel-nyoma. Név szerint nyitva.

## Az öt elfogadott kontroll ismétlése (`vak_kieses3.py`; friss Opus-olvasó, széles részlet)
- 3. lap: 5 kontroll + 5 valódi; a kontrollokból 5 `nem`, a valódiakból 5 `igen`. A H8130 kontrollja érvénytelen volt: az eltolt jel egy másik valódi kiesés helyére esett, az elutasítás más jelre szólt.
- 4. lap: a H8130 új rontással + 5 valódi: a kontroll `nem`, az eltolt jel megnevezve; a valódiakból 5 `igen`.
- **Összesen mind a 16 kontrollt elutasította vagy megjelölte az olvasó; mind az 5 korábban elfogadott kontroll érvényes ismétlésben `nem`. A minta lezárva.** Valódi sor: 112/112.

**Mellékes lelet, nem a mi jelünk:** H8130 sz2: a korábban beírt etióp „[…]” a „hate is” előtt áll, a kiesett ጸልአ a Sefariában utána. Név szerint nyitva.

**A négy lap (D98):** a jel nélkül maradó kiesések hét Strong-száma (H0518, H0859, H3266, H3644, H5473, H5774, H8297) egyik lap szavai közt sincs (`lap_nyitott.py` `szavak()`: gerinc és lapon).
