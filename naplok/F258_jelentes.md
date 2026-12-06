# F258 jelentés — a két gép akadály-szemléje

**A szerkesztő szava:** „Kell megoldás hogy javaslat , feladat ne essen ki” / „Igen, most” (2026-12-05, chat az integrátoron át; az első mondat 2026-12-03-i) — a mért eredmény: az `akadaly_szemle.py` a mai (1 napos) ablakban a helyi gépen 17 jegyet (41,8 perc várakozás), a VPS-en 64 jegyet (167,5 perc várakozás) lát külön sorban; az átadókat 20-at számolja a main-en (2 az ablakban, a nagybetűs `*ATADO*` nevűeket is), a nyitott ágakon 8 még nem a main-en lévő átadót (a Z16 1–8. átadóját).

## Mérce
A teszt (16, ebből 8 új) kézzel adott `ssh`-kimenettel és `git`-kimenettel fut: VPS-hiba, értelmezhetetlen zóna, nyitott-ág-hiba esetén a jelentés ép marad („nem mért” és az ok). A mért számok élő futásból valók. Nem méri a két gép egyidejű terhelését (a két napló egymás mellett áll, nem idő szerint összevetve), és a VPS naplójának zónáját csak az ablak szélére veszi figyelembe (a jegyek közti időkülönbség a VPS idejében áll); a nyitott ágak az utolsó `git fetch` állapotát mutatják.

## A menet
- `eszkozok/akadaly_szemle.py`: `--nincs-vps`, `--vps-host`; a VPS-napló `ssh biblialex-vps`-en át (`date +%z; cat ~/.pardes/gepsor_naplo.tsv`, 45 mp időkorlát); a JSON-ban `gepsor_vps`; `:(icase)naplok/*atado*` útvonal; nyitott ágak: `origin/*` ágak, amelyek az ablakban módosultak, `origin/main..<ág>` különbség.
- Teszt: `eszkozok/teszt_akadaly_szemle.py` (`VpsSzakaszTeszt`, `AtadoSzakaszTeszt`).

## A független ellenőr leletei és a javítókör
- Javítva: a proveniencia a `--vps-host` értékét írja; az átadók `origin/main`-en számolódnak (nem HEAD-en); a nyitott ágak fájljai dátumra szűrve és fájlonként egyszer; a nem UTF-8 napló nem dönti el a jelentést.
