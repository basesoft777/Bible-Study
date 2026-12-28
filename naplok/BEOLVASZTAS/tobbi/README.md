# KI23.3 száraz próba (LSJ, LXX, versmegfeleltetés, Károli-KH)

Az itt álló listák semmit nem írtak be; adat nem változott. A számok: `MERES.md`.

```
python naplok/BEOLVASZTAS/tobbi/szaraz_proba.py <lsj|lxx|versmegf|kh|mind> [--perseus MAPPA] [--ellenoriz]
```

Az `lsj` részhez a `--perseus` mappa a 27 Perseus-XML (`PerseusDL/lexica@1c34cdf756c63cf37db61bd366d733431dbd7aa0`); a szkript a
`naplok/LSJ_PERSEUS_OSSZEVETES_2026-11-24.md` SHA-256-listájával ellenőrzi. `--ellenoriz`: nem ír, a tárolt listákkal soronként
összevet (a KI23.9 beolvadása utáni újraméréshez).

| fájl | tartalom | beolvasztó-alak |
|---|---|---|
| `lsj_csere.tsv` | 292 cellacsere | igen |
| `lsj_kiserolap.tsv` | a 292 sor osztálya, módszere, szófaja, homográfjai, sablon, próba-eredmény | nem |
| `lsj_nincs_szocikk.tsv` | 732 nyitott sor | nem |
| `lsj_reprodukalas.tsv` | a `keszit` és a tábla eltérő cellái (ma a G1735 szövege) | nem |
| `lsj_javitosor_valtozas.tsv` | a javítótábla módosuló sorai (G1735); a `proba_beiras.py` írja be | nem |
| `regi_proba_meres.tsv`, `regi_proba_itelet.tsv` | a `regi_proba` mérési sorai és a 16 kézi ítélet (`regi_proba.py`) | nem |
| `lsj_kotojel.tsv`, `lsj_kotojel_kivetel.tsv` | a kötőjeles alakok és az átnézett kivételek (`lsj_kotojel.py`) | nem |
| `nyitott_negy_lap.tsv` | a négy lap szavaira eső nyitott helyek (`nyitott_negy_lap.py`) | nem |
| `lsj_meres.tsv`, `lsj_meres_osszegzes.tsv` | a Perseus mint tanú mérése az ép sorokon | nem |
| `lsj_ellentmondas.tsv` | a Perseus-lemma eltérései (Strong_szotar, TBESG, Macula_gorog) | nem |
| `lxx_csere.tsv` | 234 token (a nem írhatók is) | igen |
| `lxx_kiserolap.tsv` | tokenenként állapot, tanúcsalád, régi alak próbája | nem |
| `lxx_bridge_valtozas.tsv` | a híd módosuló, új, eltűnő sorai | nem |
| `lxx_fogyasztok.tsv` | a nyers oszlopot és a hidat olvasók | nem |
| `versmegf_elszamolas.tsv`, `versmegf_helyek.tsv` | a 436 sor elszámolása; rendezendő helyek | nem |
| `kh_valtozas.tsv` | kieső és bejövő sorok | nem |
| `lsj_vak_minta.py`, `lsj_vak_itelet.tsv` | a vak minta készítője és a 274 tétel ítélete | nem |
| `lsj_regi_alak.py`, `lsj_regi_alak.tsv` | a 84 nem sablonos régi cella próbája | nem |
| `lxx_os_tanu.py` | az LXX_OS mint lehetséges tanú mérése (csak kiír) | nem |

## A Perseus-tanú neve

Az `lsj_csere.tsv` `tanuk` mezőjében a tétel neve ideiglenesen `PERSEUS_XML`, a `hely` a Perseus-azonosító (`eng5#n38862`), az
idézet a szócikk eleje. Ez a név nincs a `tanuk.tsv`-ben (az egytanús kaput más ág készíti, a pontos név ott dől el). Megjegyzendő:
a beolvasztó a javított tábla családjával azonos családú tanút nem számolja, a `konkordancia/LSJ_*` családja pedig `perseus`.
