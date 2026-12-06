# F265 jelentés — `gepsor.py leszed`

**A szerkesztő szava:** „Igen, most” (2026-12-05, chat az integrátoron át; a három gépi javítás indítására) — a mért eredmény: a `teszt_gepsor.py` 57 tesztje zöld (ebből 8 új), a `leszed` a saját repó várakozó jegyét leveszi, az idegen repó jegyéhez, a más gép jegyéhez és a saját folyamat jegyéhez nem nyúl; a mai helyi sor üres, ezért élő levétel nem volt mérhető (száraz futás: „nincs jegye”).

## Mérce
A teszt hamis `folyamat_fn`-nel és `megol`-lal fut, a valódi folyamatot nem állít le. Nem méri, hogy a gazda átadás előtt valóban hívja-e (a lépés a `CSAPDAK.md` „Az átadó önálló” szakaszban és a `MUNKAMENET.md` hivatkozásában áll, gépi kapu nincs rá), és azt sem, hogy a Windows `taskkill /T` és a POSIX csoportleállítás valódi gyerekfolyamatot leállít (nem próbáltuk).

## A menet
- `eszkozok/gepsor.py`: `leszed [--futo] [--szaraz]`; a várakozó jegyet törli (a váró folyamat a következő újranézéskor hibával kilép), a futót csak `--futo`-val, pid- és indulásiidő-egyezéskor állítja le; a levételt a várakozási napló `vege` sora rögzíti.
- Szabályszöveg: `CSAPDAK.md` „Az átadó önálló”; hivatkozás a `MUNKAMENET.md`-ben (lásd F264).

## A független ellenőr leletei és a javítókör
- Javítva: a fő klónból futtatva az alatta lévő idegen worktree (`.git` van) jegyét már nem érinti; ismeretlen indulási időnél `--futo` nem állít le; POSIX-on a gyerekfolyamatokat is leállítja (`pkill -P`, nem próbálva); a `PARDES_SOR_TARTVA`-val tartott jegy kimarad; törlés előtt újraolvassa, hogy a jegy még vár-e; sikertelen leállításnál nem 0 a kilépési kód.
- Nem javítva: a „saját” a munkakönyvtár, nem a session (két session ugyanabban a worktree-ben közös: ez a leírt hatókör).
