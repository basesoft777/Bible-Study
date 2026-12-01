# 218c 3. gyökér, PR3 — jóváhagyási lista (kézi adatszövegek: O22, O23, O97, O106)

*Író: `claude-opus-5-5` (kért: Opus), a 218c generátor-gazda 4. utódja. 2026-11-30.*

**Előkérdés (hova kerül):** mind a négy tétel forrássora a **#820** (F239, TEREMT-001 cikk, nyitott) ágán él, a main-en nincs meg: `adat/elutasitasi_okok.tsv` 99–102. sor, `adat/olvasoi_nevtabla.tsv` `ok_leiras_cella` 298–299. sor, `adat/jeloltek.tsv` (Jób 42:8), `adat/motivum_kapcsolatok.tsv` (Ez 31:15), `adat/visszhang_tanuk.tsv` (a TEREMT-001 két Jeromos-sora). Lehetőségek: (a) a PR3 a #820 merge-e után, a friss main-ről; (b) a PR3 a #820 ágára épül (egymásra rakott PR); (c) a szövegek a #820-ba mennek, annak gazdájától. Javaslatom: (a), mert a #820-nak saját gazdája és két nyitott tétele van (B46, B19), és a két ág ugyanazokat a sorokat írná.

**Mechanizmus:** a döntésnapló (`jeloltek.tsv`) indoklása olvasói célból nem íródik át (D13 (b)); ahol a lapra kerül, a B76 olvasói alakja áll (`olvasoi_indoklasok.tsv`, hash-kulcs). A többi kézi adatmező (okszöveg, kapcsolat-indoklás, műcím) közvetlenül javul.

| # | tétel | hol | régi (a lapon) | javasolt | út |
|---|---|---|---|---|---|
| P1 | O22 | 3. szakasz, az ok megjegyzése (a 99. és a 102. ok, és a cellakezdő alakja) | a görög fordítás ἄβυσσος-t hoz, a héber versben viszont más szó áll, vagy a görög szöveg a héberen túl ismétel | a görög fordítás ἄβυσσος-t ír, a héber versben viszont más szó áll, vagy a görög szöveg többször hozza a szót, mint a héber | `elutasitasi_okok.tsv` + `olvasoi_nevtabla.tsv` |
| P2 | O23 | 3. szakasz, a 100. ok megjegyzése (és a cellakezdő alakja) | a szótár egy másik könyv azonos számú versét idézi; a feldolgozás a könyv nevét elhagyta, a versben a motívum szava nem áll | a szótár valójában egy másik könyv azonos számú versét idézi (a hivatkozásból a könyv neve kimaradt); ebben a versben a motívum szava nem áll | `elutasitasi_okok.tsv` + `olvasoi_nevtabla.tsv` |
| P3 | O23 | 3. szakasz, Jób 42:8 indoka | adathiba: a szótár a tehóm szócikkében a Zsolt 42:8-at idézi, a feldolgozás a könyv nevét elhagyta, és a hivatkozás a Jób 42:8-ra került. A Jób 42:8-ban a tehóm nem áll; a Zsolt 42:8 a motívum helye. | A szótár a tehóm szócikkében a Zsolt 42:8-at idézi; a hivatkozásból a könyv neve kimaradt, ezért került ide a Jób 42:8. A Jób 42:8-ban a tehóm nem áll; a Zsolt 42:8 a motívum helye. | B76 olvasói alak (a döntésnapló változatlan) |
| P4 | O97 | 8. szakasz, Ez 31:15 indoklása | Mért: közös vers, mindkét motívum szava áll benne (a tehóm és a seól); mindkét vers előfordulás a saját motívumában. A két szó funkciója más (a mélység és a holtak helye), ezért két motívum; a vers az érintkezésük helye. *(Döntés: DT-F239a … — ez a #820 B46-tétele)* | Közös vers: mindkét motívum szava áll benne (a tehóm és a seól), és a vers mindkét motívumban előfordulás. A két szó funkciója más (a mélység és a holtak helye), ezért ez két motívum; a vers az érintkezésük helye. | `motivum_kapcsolatok.tsv` (`indoklas`) |
| P5 | O106 | 9. szakasz, Ókori értelmezők (2 sor) | Szent Jeromos, *Homily 10, on Psalm 76* | Szent Jeromos, *Homíliák a zsoltárokról, 10. homília (a 76. zsoltárról; a héber számozásban a 77.)* | `visszhang_tanuk.tsv` (`mu`) |

Megjegyzés a P3-hoz: a PR1 (D41 C2) után a 4.2 BDB-kártyán a Zsolt 42:8 már a helyén áll; a Jób 42:8 kizárása a szótár-tábla (`bdb_vers_jelentes.tsv`, `ketes`) sorából ered, az marad.
Megjegyzés az O97 fejlécéhez: az „Itt | Ott” fejléc az 1. gyökérrel már megszűnt (a lapon: „Az itt tárgyalt motívum igehelye | A másik motívum igehelye”).
