# H6307 sz3 — a hamis „[…]” jel visszavonása (`bdb_pr` napló)

- **Visszavont sor:** `bdb_pr-28193` (`adat/bdb_szakaszok.tsv`, `strong=H6307|sorszam=3`, „Arabic” → „Arabic […]”).
- **Új naplósorok:** `bdb_pr-72658` (visszavonás), `bdb_pr-72659` (származtatott: a magyar sor `forras_hash`-e követi a szakaszt).
- **Indok (a naplóban):** „H6307 sz3: hamis „[…]” jel, kiesés nem igazolt (kapitányi döntés, 2026-12-24, KI23_5_dontesek.md); a fordítássor hash-e követi a szakaszt”.
- **Parancs** (a repó gyökeréből, a KI23.18 kódággal; a `bdb_jel/h6307.sh <munkamásolat>` ezt futtatja):
  `python eszkozok/beolvaszto/beolvaszt.py visszavon naplok/BEOLVASZTAS/bdb_pr/naplo.tsv bdb_pr-28193 --indok "<indok>" --gyoker .` (próba), majd ugyanez `--ir`-rel.
- **Próba és beírás:** visszavonás 1, származtatott 1, változott cella 2, elutasított 0.
- **Utómérés** (`bdb_pr`, `bdb_igehely`, `ki23_7`, `ki23_7h` együtt, archívummal és `--archivum-nelkul`): RENDBEN; visszajátszás: EGYEZIK.
- **Nyitva:** a magyar H6307 sz3 cellában „az arab […] földrajz” ma is áll. Ezt nem a `bdb_pr-28193` írta, és a visszavonás nem érinti.

*Proveniencia: scope=H6307 sz3 | forras=proba8 (96ff448cd, c2d0a6feb) | ts=2026-12-24*
