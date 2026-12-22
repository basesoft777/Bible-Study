# 241 KI22.3: a SECE be nem vitt ítéleteinek második olvasata

**Lelet: 56 sorból 40 kétszer igazolt hiba (mind héber betűcsere), 16 nem vihető a KI23.11-be; a két homonim sor (G1386, G1404) egyike sem igazolt.**

Hatókör: a 171-es SECE-lista be nem vitt 54 „valódi” sora (48 szó; `naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv`) és a G1386, G1404 homonim-alsor.

## A tábla (`sece_itelet.tsv`, 115 adatsor)

| kéz | sorok | ki |
|---|---|---|
| `elso` | 56 | betűcsere: a 171-es tábla (`claude-sonnet-5-5`); homonim: külső Codex első kéz (`gpt-6.3-astra`) |
| `masodik` | 56 | KI22.3 Workflow, két vak `claude-sonnet-5-6` olvasó; az átirataik eszközhívásai között nincs `naplok/`-olvasás, sem az első kéz táblája |
| `ellenor` | 3 | Opus-kör (`claude-opus-5-6`): csak a kifogásolt, egyébként egyező sorok, hogy a gépi kapu ne engedje tovább őket |

A `hiba` sor `javaslat` mezője a tanú-token Macula-lemmája (homonimnál a TBESH alsor azonosítója).

Ellenőrzés: `python eszkozok/adatmero/teszt_adatmero.py --itelet naplok/JELOLT_ITELET` → 115 sor, 56 kulcs, 40 kétszer igazolt, 16 ellentmondó, 0 hiba.

## Tovább vihető a KI23.11-be (40)

G0101, G0114, G0308, G0654, G0683 (גָּאַל és נָתַשׁ), G0700, G0746, G0863, G0868, G0948, G1157, G1330 (עוּר és רָמַס), G1459, G1529, G1578, G1614 (חָיָה és נָתַשׁ), G1632, G1765, G1806, G1863, G1911, G1943, G2073, G2400, G2476, G2513, G2597 (csak יָצָא), G2902, G3182, G3306, G3568, G3708, G4088, G4160, G4360, G4531, G4863.

A gépi lista a táblából áll elő: azok a kulcsok, ahol minden kéz `hiba`, azonos `javaslat`-tal.

Gyengébb alapúak az Opus-kör szerint (szabad fordítás vagy eltérő LXX-olvasat, de a SECE-alaknak nincs saját helye): G0654, G1330 עוּר, G1614 חָיָה.

## Nem vihető tovább (16)

| ok | sorok |
|---|---|
| Opus-kifogás (3) | G2478 עָצָב (a javasolt עָצַם téves; valószínű SECE-forrás H6088, Dn 6:21), G3860 עָנָה (Ézs 25:5 miatt a mai alak nem zárható ki), G4169 מָן (Dn 3:15 alapján a mai alak védhető) |
| második kéz: `nyitott` (7) | G0444 אֵיד, G1994 חָשַׁב, G2064 יָאַשׁ, G2347 מְגוּרָה, G2597 נָדַד, G2992 זֵר, G3936 שָׁקַל |
| második kéz: `nem_hiba` (5) | G2064 עָוָה, G2597 רָדַף, G2729 אָזַר, G2799 בָרַךְ, G1386 רְמִיָּה |
| más javaslat (1) | G1404 תַּנִּין (első kéz H8577N, második H8577M) |

## Nyitott pont a hatókörön kívül

- A 171-es tábla `G0402 עָלַע ~ עלה` és `G2192 עָמַד ~ עמה` sora „valódi”, nincs beírva, és a terv 54 soros hatóköre kihagyta (a két szónak egy **másik** párja van beírva az `adat/sece_javitas.tsv`-ben). Második olvasatot nem kaptak.
- G2478: a H6088 (עֲצַב) új jelölt, második olvasat nélkül.

## A futás mérése (`keret_meres.py --taskok`)

Workflow `wf_845f68fe-943`: 2 lépés, 3 alágens, 23,8 perc; második futás nem volt.

| alágens | modell | összes token | ár-egyenérték (USD, listaáron) |
|---|---|---|---|
| olvasó (1.) | claude-sonnet-5-6 | 2 313 819 | 1,34 |
| olvasó (2.) | claude-sonnet-5-6 | 4 361 153 | 1,87 |
| Opus-kör | claude-opus-5-6 | 1 020 969 | 1,92 |
| **együtt** | | **7 695 941** (korlát: 10M) | **5,13** (tervezett: kb. 4,3) |

Az `adat/keret_sulyok.tsv`-ben a `claude-sonnet-5-6` és a `claude-opus-5-6` nem szerepel, ezért az USD-érték a család tartalék-súlyán áll: közelítés.

Jelentések: `olvaso_a.md`, `olvaso_b.md`, `ellenor.md` (az Opus-kör: ELTÉRÉS: 3 tétel; a három tételt a fenti `ellenor` sorok zárják ki).

scope=naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv × konkordancia/{SECE_G,SECE_H,Macula_heber_*,LXX_OS,TBESH} | forras=KI22.3 Workflow wf_845f68fe-943, main 46148146e | ts=2026-12-22
