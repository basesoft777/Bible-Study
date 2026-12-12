# Glosszajavítás (DT-F241tm10, tm11): mérés
*glosszajavito tag, 2026-12-12; modell: claude-sonnet-5-5 (a mintaítéletek: claude-opus-5-5)*

**Eredmény:** pontcim hiba 271 → 155 (jelöltek 837 → 694; 6 új, még besorolatlan üres sor a gondolatjel-kapu miatt); gondolatjel_nem_jelentes 12 → 0.

| csoport | előtte | utána | mód |
|---|---|---|---|
| C (alaklista, glossza igehely/lista után) | 112 | 46 | `szotari_glossza.alaklista_utani_glossza`, a `kartya_lap._szakasz_glossza` utolsó tartaléka |
| D (héber + igehely + jelentés) | 40 | 21 | `_igehely_elotag_nelkul` |
| E („= jelentés”) | 28 | 13 | az egyenlőségjel is előtag a héber levágása után |
| F (`_9`, vessző, kettőspont a héberben) | 26 | 20 | `_heber_elotag_bovitve` (csak ha a szokásos levágás üreset ad) |
| G (alakcímke + jelentés) | 39 | 27 | a C-szabály `cimke_kettospont` ága, szűk szólistákkal |
| H (zárójeles pontjel + leíró + „:” + jelentés) | 9 | 6 | `_jelentes_leiro_kettospont_utan` |
| A, B, I | 15, 1, 6 | változatlan | nem a glosszaút (A, I generátor-PR után; B B78) |

## A mérce négy száma
* Hiba: fent. A 0 nem érhető el a szűk, bizonyítékos szabállyal; a maradék sor üres marad (üres > téves).
* Változott meglévő glossza (teljes táblán: 16 120 BDB-szakasz, `elotte.json` → most): 26 sor, `valtozott_helyes_glossza.tsv`. Ebből 12 a gondolatjel-kapu (mind nem-jelentés: „szenvedő alakja”, „en honnête homme]”, „küzd” zárójelben stb.; 3 helyett jobb érték: H1443/3, H3803/5, H4428/11), 9 „stb”/„vö” puszta rövidítés → üres, 5 záró „, így” leesik (H0520/3 „könyök”, H1836/5, H2233/10, H2685/3, H9000/11). Helyes glossza elvesztése: 0.
* Minta (opus, 40 sor, seed 20261214, az újonnan glosszát kapott 750 sorból): tiszta 24/40, részben 9, téves 7. C-csoportsorok: 56/66 tiszta; D–H csoportsorok: 32/50 tiszta (`itelet_minta3.tsv`; az előző körök: `itelet_minta.tsv` 22/40, `itelet_minta2.tsv` 14/40, utána szűkítve).
* Teszt: `eszkozok/lapgen/tesztek/teszt_alaklista_glossza.py` (8 teszt), `eszkozok/teszt_hibaok_szamlalo.py` (+2).
