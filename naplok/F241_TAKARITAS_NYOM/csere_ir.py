"""A két csere-lista (naplok/F241_TAKARITAS_NYOM/): `python csere_ir.py <kimeneti mappa>`; utána `beolvaszt.py hash`."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
F='tabla kulcs mezo elofordulas regi uj ok tanuk indok proveniencia regi_proba'.split()
S='adat/bdb_szakaszok.tsv'; H='adat/forditasok.tsv'; T='adat/thayer_szakaszok.tsv'
hk=lambda st:'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=teljes|mezo=forditas_hu'%(st,st)
def pr(st,sz): return 'scope=%s %s | forras=naplok/F241_TAKARITAS_NYOM/csere_ir.py; Sefaria-BDB, Macula | ts=2026-12-24'%(st,sz)
k1='SEFARIA_BDB::140a9f4e1dc1bc19aa1e4750fe225b1b.json::igazol::1 K 1:9, 26 ;; MACULA_HEBER::1Kir 1:9::igazol::יִּקְרָ֗א'
k2='SEFARIA_BDB::d9ce07e80fc14733907cc26bb6ab74de.json::igazol::Jb 13:23(×2) ;; MACULA_HEBER::Jób 13:23::igazol::חַטָּא֑וֹת'
i1='nem létező vers: két hivatkozás olvadt össze (1Kir 1:9 és 1:26); a szó mindkét versben áll'
i2='nem létező vers: a szótár „13:23, kétszer” jelölése torzult; a szó a versben kétszer áll'
bdb=[(S,'strong=H7121|sorszam=20','szoveg','1/1','1 Kings 19:26','1 Kings 1:9, 26','igehely',k1,i1,pr('H7121','20'),'hibas::1Kir 19:26::nem_keresheto: a vers nem létezik'),
(H,hk('H7121'),'forditas_hu','1/1','1Kir 19:26','1Kir 1:9, 26','igehely',k1,i1,pr('H7121','20'),'hibas::1Kir 19:26::nem_keresheto: a vers nem létezik'),
(S,'strong=H2403|sorszam=5','szoveg','1/1','Job 13:23; Job 14:23;','Job 13:23 (twice in verse);','igehely',k2,i2,pr('H2403','5'),'hibas::Jób 14:23::nem_keresheto: a vers nem létezik'),
(H,hk('H2403'),'forditas_hu','1/1','Jób 13:23; Jób 14:23;','Jób 13:23 (a versben kétszer);','igehely',k2,i2,pr('H2403','5'),'hibas::Jób 14:23::nem_keresheto: a vers nem létezik')]
kt='ATEMELT::kiesesjel ;; THAYER::G1941::nem_dont::(from Joe 2:32 ())'
it='a nyers Thayer-szövegben üres zárójel áll; a kiesett szövegre nincs tanú, ezért látható jel'
th=[(T,'strong=G1941|sorszam=7','szoveg','1/1','Joe 2:32 ()','Joe 2:32 ([…])','jel',kt,it,pr('G1941','sz7'),'-'),
(H,'szotar=Thayer|strong=G1941|entry_id=G1941|jelentes_szam=sz7|mezo=forditas_hu','forditas_hu','1/1','2:32-ből ()','2:32-ből ([…])','jel',kt,it,pr('G1941','sz7'),'-')]
def ir(ut,sorok):
    open(ut,'w',encoding='utf-8',newline='\n').write('\n'.join('\t'.join(r) for r in [F]+[list(x) for x in sorok])+'\n')
ir(sys.argv[1]+'/bdb_igehely.tsv',bdb); ir(sys.argv[1]+'/thayer_kiesesjel.tsv',th)
