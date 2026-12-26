"""A nevsor_kezi.tsv bővítése az egyenként megnézett, két tanús helyekkel; előtte ellenőriz mindent. --ir nélkül próba."""
import os, sys
M = os.path.expanduser('~/wt-f241-ki23-5-szal') + '/naplok/BEOLVASZTAS/bdb_igehely'
sys.path.insert(0, M)
from kozos import *
sys.stdout.reconfigure(encoding='utf-8')
F = dict(H0269='edaeeaaa29a0c6b8eccbb59a65c74302', H1431='280432c7872eafd7a539e6e3181381a5', H6440='577dcdf130f0b97decaf9e7ed74f8a6d',
         H8127='207f56fe19203fa38f7ac11637ba6ca7', H0423='89ced26b67e355abbaf3b149652a0261', H1290='d9a5850564f7515eecdc4c13b00ec59e',
         H0413='0b1bdebc62432c5c723ac628884726f5', H5704='65e6b133ff0b9736879af5c029a7b48c', H5750='65e6b133ff0b9736879af5c029a7b48c',
         H7704='0168f3913060946353471bd49aa43afb', H2094='65c23102f2bd615cd93294214059e216', H0834='36346ba16f93ffc3df0f0978f5cc01e1',
         H2091='d219d16fabe8966b772848b60aaee741', H2574='9bf7dae4b17a9d187fe1b45e82638e9c', H5456='eb5498d685ba547ac8ae6d53136d968f',
         H6622='7e95f8e09bf493821e24f98293910039')
L = [
 ('H0269', '4', '12; 5:12 (4', '12; 5:1, 2 (4', '12; 5:12 (4', '12; 5:1, 2 (4', 'Én 5:1|Én 5:2', 'összetapadt két versszám: „5:1, 2”'),
 ('H1431', '17', 'Song 5:15', 'Song 5:13', 'Én 5:15', 'Én 5:13', 'Én 5:13', 'a kiírt מְגַדְּלוֺת az Én 5:13 מִגְדְּלוֹת szavának olvasata'),
 ('H6440', '5', 'Lev 13:14; Dan', 'Lev 13:41; Dan', '3Móz 13:14; Dán', '3Móz 13:41; Dán', '3Móz 13:41', 'felcserélt számjegyek'),
 ('H6440', '5', 'Exod 35:29-30, 35', 'Exod 34:29-30, 35', '2Móz 35:29-30, 35', '2Móz 34:29-30, 35', '2Móz 34:29|2Móz 34:30|2Móz 34:35', 'Mózes arcának bőre: a 34. fejezet'),
 ('H8127', '9', 'Song 5:15; 7:5', 'Song 5:14; 7:5', 'Én 5:15; 7:5', 'Én 5:14; 7:5', 'Én 5:14', 'a שֵׁן az Én 5:14-ben áll'),
 ('H0423', '3', 'Prov 29:23', 'Prov 29:24', 'Péld 29:23', 'Péld 29:24', 'Péld 29:24', 'az אָלָה a 29:24-ben áll'),
 ('H1290', '2', 'Judg 16:10', 'Judg 16:19', 'Bír 16:10', 'Bír 16:19', 'Bír 16:19', 'a ברך a 16:19-ben áll'),
 ('H0413', '2', '1 Samuel 3:22; 1 Samuel 5:26; 1Sam 15:22; 1 Samuel 29:19', 'Job 3:22; Job 5:26; Job 15:22; Job 29:19',
  '1Sám 15:22; Jób 29:19', 'Jób 15:22; Jób 29:19', 'Jób 3:22|Jób 5:26|Jób 15:22|Jób 29:19', '„only in Job”: mind a négy hely Jób könyvében, az אֱלֵי alakkal'),
 ('H5704', '11', 'Ezek 19:14', 'Ezra 9:14', 'Ez 19:14', 'Ezsd 9:14', 'Ezsd 9:14', 'a kiírt עַד כַּלֵּה az Ezsd 9:14-ben áll'),
 ('H5750', '4', 'Isaiah 4:18; Est', 'Exod 4:18; Est', 'Ézs 4:18; Eszt', '2Móz 4:18; Eszt', '2Móz 4:18', 'az Ézs 4:18 nem létezik; a עוֹדָם a 2Móz 4:18-ban áll'),
 ('H7704', '19', 'Micah 2:2; 5:4', 'Micah 2:2; 2:4', 'Mik 2:2; 5:4', 'Mik 2:2; 2:4', 'Mik 2:4', 'a mű „Mi 2:2, 4”-et ír'),
 ('H2094', '8', 'Eccl 12:2 and', 'Eccl 12:12 and', 'Préd 12:2 és', 'Préd 12:12 és', 'Préd 12:12', 'kiesett számjegy'),
 ('H0834', '24', 'Ruth 9:1', 'Eccl 9:1', 'Ruth 9:1', 'Préd 9:1', 'Préd 9:1', 'a Préd-sor tagja (7:18, 22, 29; 8:12, 14; 9:1); a Ruth 9:1 nem létezik'),
 ('H2091', '8', '1 Chronicles 28:29 (David', '1 Chronicles 28, 29 (David', '1Krón 28:29 (Dávid', '1Krón 28; 29 (Dávid', '1Krón 28:14|1Krón 29:2', 'két fejezet, nem vers'),
 ('H2574', '2', 'Ezekiel 47:48:', 'Ezekiel 47, 48:', 'Ez 47:48 is:', 'Ez 47; 48 is:', 'Ez 47:17|Ez 48:1', 'két fejezet, nem vers'),
 ('H5456', '2', 'only Isaiah 44:46)', 'only Isaiah 44, 46)', 'csak Ézs 44:46)', 'csak Ézs 44; 46)', 'Ézs 44:15|Ézs 46:6', 'két fejezet, nem vers'),
 ('H6622', '2', 'only Genesis 40:41 (', 'only Genesis 40, 41 (', 'csak 1Móz 40:41 (', 'csak 1Móz 40; 41 (', '1Móz 40:8|1Móz 41:8', 'két fejezet, nem vers'),
]
IG = {(d['strong'], d['sorszam']): [] for d in itt('igehely_osszes.tsv')}
for d in itt('igehely_osszes.tsv'): IG[d['strong'], d['sorszam']].append(d)
sorok, baj = [], 0
for s, n, r, u, hr, hu, cv, ind in L:
    t = szakaszok()[s][n]['szoveg']; k = len(helyek(t, r))
    X = [x for x in magyar()[s] if x[1] == 'sz' + n] or [x for x in magyar()[s] if x[1] == 'teljes']
    q = len(helyek(X[0][2], hr)); van = [d for d in IG.get((s, n), []) if d['uj'] and d['regi'] in r]
    nincs = [v for v in cv.split('|') if pv(v) not in macula()]
    print('OK ' if (k, q) == (1, 1) and not nincs else 'BAJ', s, n, r, '| en', k, 'hu', q, nincs, '| listában:', [(d['regi'], d['uj'], d['csoport']) for d in van])
    baj += (k, q) != (1, 1) or bool(nincs)
    f = F[s] + '.json'
    tn = 'SEFARIA_BDB::%s::igazol::(ugyanazon a ponton)' % f + ''.join(' ;; MACULA_HEBER::%s::igazol::(a szócikk szava a versben)' % v for v in cv.split('|'))
    sorok.append(['KEZI', s, n, '1', r, u, hr, hu, cv, tn, 'két tanú: ' + ind])
for s, n, e, h in (('H5656', '7', '4Móz|Num|2 ?Chr', ''), ('H5262', '3', 'Numbers', '')):
    t = szakaszok()[s][n]['szoveg']; i = t.find('31:4' if s == 'H5656' else '29:18'); print(s, 'EN', t[max(0, i-60):i + 200])
    X = [x for x in magyar()[s] if x[1] in ('sz' + n, 'teljes')]
    for x in X: i = x[2].find('4Móz 4:31' if s == 'H5656' else '29:18;'); print(s, 'HU', x[1], x[2][max(0, i - 90):i + 150])
if baj: raise SystemExit('BAJ: %d' % baj)
if '--ir' in sys.argv:
    p = M + '/nevsor_kezi.tsv'; regi = open(p, encoding='utf-8').read()
    ki = [x for x in sorok if '\t'.join(x[1:5]) not in regi]
    regi = regi.replace('\t2:22; Ruth 2:29\tEccl 7:22; Eccl 7:29\t2:22; Préd 7:29\t', '\t2:22; Ruth 2:29\tEccl 7:22; Eccl 7:29\t2:22; Ruth 2:29\t')
    open(p, 'w', encoding='utf-8', newline='\n').write(regi.rstrip('\n') + '\n' + ''.join('\t'.join(x) + '\n' for x in ki)); print('beírva', len(ki))
# a két elavult kézi sor (H5656, H5262) a KI23.9 utáni szöveghez igazítva
if '--ir' in sys.argv:
    p = M + '/nevsor_kezi.tsv'; S = open(p, encoding='utf-8').read().split('\n')
    UJ = {'H5656': ('31:4; 2 Chronicles 31:23; Num 4:31; Num 4:33; 2 Chronicles 31:35;', 'Num 4:4; Num 4:23; Num 4:31; Num 4:33; Num 4:35;',
                    '31:4; 2Krón 31:23; 4Móz 4:31; 4Móz 4:33; 2Krón 31:35;', '4Móz 4:4; 4Móz 4:23; 4Móz 4:31; 4Móz 4:33; 4Móz 4:35;'),
          'H5262': ('29:18; 28:21; 28:24; 28:27; 28:30; Numbers 29:33; Numbers 28:37', '29:18; 29:21; 29:24; 29:27; 29:30; Numbers 29:33; Numbers 29:37',
                    '29:18; 28:21; 28:24; 28:27; 28:30; 4Móz 29:33; 4Móz 28:37', '29:18; 29:21; 29:24; 29:27; 29:30; 4Móz 29:33; 4Móz 29:37')}
    for i, s in enumerate(S):
        m = s.split('\t')
        if len(m) > 5 and m[1] in UJ:
            a = UJ[m[1]]; t = szakaszok()[m[1]][m[2]]['szoveg']; X = [x for x in magyar()[m[1]] if x[1] in ('sz' + m[2], 'teljes')]
            assert len(helyek(t, a[0])) == 1 and len(helyek(X[0][2], a[2])) == 1, m[1]
            m[4:8] = a; S[i] = '\t'.join(m); print('igazítva', m[1])
    open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(S))
