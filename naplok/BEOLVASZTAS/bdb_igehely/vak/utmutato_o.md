# Olvasói útmutató
Egy héber–angol szótár (Brown–Driver–Briggs) digitalizált szövegében egyes héber szósorok sorrendje összekeveredhetett. A lapodon minden tételnél két sorrend áll (1 és 2); a hely környezetében a ⟦ ? ⟧ jelöli, hol áll a kérdéses szósor. A ׳ jel a szó végén rövidítést jelent (pl. „ב׳” = a címszó vagy egy ב-vel kezdődő szó).
Döntsd el tételenként, melyik sorrend állhatott a nyomtatott szótárban. Szempontok: a hivatkozott bibliai vers szórendje; ha a szótár kihagyással idéz, az idézett szavak sorrendje; ha nincs idézet, a héber szórend és szószerkezet (birtokos szerkezet, jelző a főnév után, elöljáró, tagadószó) és a szótár szokása (ige + tárgy, névmás). A két alak közül egyik sem jobb eleve: van köztük olyan is, ahol a váratlanabb a jó.
Az ⟦ ? ⟧ UTÁNI első hivatkozás tartozik rendszerint a szósorhoz. Ha a megadott vers nem a szósoré (más hely, „nincs ilyen vers”), keresd meg a valódit a héber szövegben.
Segítség: a héber Biblia szövege a `/home/biblialex/wt-f241-ki23-5-szal/konkordancia/TAHOT_kivonat.tsv` és a `Macula_heber_*.tsv` táblában kereshető (grep). MÁST NE nyiss meg: sem az `adat/`, sem a `naplok/` mappát, sem Sefaria-fájlt, sem a mappád többi lapját; az ítéletednek függetlennek kell lennie. Minden tételt egyenként olvass el, szkripttel ne ítélj.

Kimenet: TSV, UTF-8, fejléccel: `azon	valasz	biztos	masik_is_jo	indok`
- valasz: `1`, `2`, `egyik_sem` (egy harmadik sorrend a jó; írd az indokba), vagy `nem_dont`.
- biztos: `igen` csak akkor, ha a vers vagy a nyelvtan egyértelműen eldönti; különben `nem`.
- masik_is_jo: `igen`, ha a másik sorrend is elfogadható volna a nyomtatott szótárban; különben `nem`.
- indok: egy rövid magyar mondat, a döntő bizonyítékkal (igehely). Tabulátor és sortörés nem állhat benne.
Minden azonosító pontosan egyszer szerepeljen. A fájlt a Write eszközzel, legfeljebb két-három részletben írd (a második részletet hozzáfűzve), a végén számold meg a sorokat.
