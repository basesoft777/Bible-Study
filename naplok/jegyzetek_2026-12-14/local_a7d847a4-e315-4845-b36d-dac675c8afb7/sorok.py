"""F283: a B76-sorok vázlata (a mintaív M1–M4 szerint). Kimenet: TSV-sorok a stdout-ra."""
import sys, re
sys.stdout.reconfigure(encoding='utf-8')
d, repo = sys.argv[1], sys.argv[2]
sys.path.insert(0, repo + '/eszkozok')
from lapgen.bemenet import olvasoi_indok as oi
TS = '2026-12-09'
REF_M = sys.argv[3] if len(sys.argv) > 3 else 'DT-F283d'
# a vers szerinti rövid magyar jelentés (kézzel, a glosszatábla és a vers alapján)
GL = {
 'G0331': 'átok, átkozott', 'G0862': 'romolhatatlan', 'G3639': 'romlás, pusztulás', 'H7045': 'átok',
 'G4647': 'tövis', 'H8395': 'romlás, vereség', 'H2336': 'bogáncs, tövis', 'H0006': 'elveszni',
 'G2692': 'romlás, pusztulás', 'H4893': 'romlottság', 'H0423': 'eskü, átok', 'H6895': 'megátkoz',
 'H6796': 'tövis', 'H8045': 'elpusztít', 'G2647': 'lerombol', 'H3905': 'elnyom, sanyargat',
 'H2255': 'elpusztít', 'H6530': 'erőszakos', 'H5544': 'tüske', 'H2554': 'erőszakot tesz',
 'H5518': 'tövis', 'H7057': 'csalán', 'H8047': 'pusztaság', 'H4835': 'elnyomás', 'H3238': 'elnyom',
 'H7703': 'pusztít, dúl', 'H7701': 'pusztítás', 'G0174': 'tövisből való', 'H6217': 'elnyomás',
 'G0942': 'csipkebokor', 'G4485': 'összeomlás', 'H2723': 'rom, pusztaság', 'H2312': 'tövisbokor',
 'G0332': 'átkozódik', 'G0971': 'erőszakkal tör', 'G2653': 'átkozódik', 'H6563': 'rablás',
 'H6231': 'elnyom', 'H4288': 'romlás', 'H2254': 'megromlik', 'H7667': 'összetörés, romlás',
 'H4072': 'bukás', 'G0685': 'átok', 'G4938': 'összetörés, romlás', 'H7612': 'pusztulás',
 'H2738': 'csalán', 'H7722': 'pusztulás', 'H0329': 'tövisbokor', 'H4384': 'romhalmaz',
 'H5285': 'tövisbokor', 'H7898': 'tövis, gaz', 'H8068': 'tövis', 'H6234': 'elnyomatás',
 'H5636': 'csalán', 'H7621': 'eskü'}
MGH = set('aáeéiíoóöőuúüű')
def nevelo(kiejt):
    return 'az' if kiejt[0].lower() in MGH else 'a'
def tiszta(lemma):
    return ''.join(c for c in lemma if not ('֑' <= c <= '֯' or c == 'ֽ'))
lem = {}
for s in open(d + '/lemmak.tsv', encoding='utf-8'):
    p = s.rstrip('\n').split('\t'); lem[p[0]] = (tiszta(p[1]), p[2])
def prov(minta, mit):
    return 'scope=manual | forras=naplok/F283_MINTAIV.md %s: a jeloltek.tsv indoklásának olvasói alakja (%s) | ts=%s' % (minta, mit, TS)
ki = []
for s in open(d + '/hamart_egyedi.tsv', encoding='utf-8'):
    h, jel, b76, db, hely, n, t = s.rstrip('\n').split('\t')
    egy = all(x in ('None', '1') for x in n.split(','))
    m = re.search(r'^a Károli „([^”]*)”-csoport szava \([^)]*\) ezekben a versekben a ([HG]\d{4}) szót fordítja; '
                  r'a motívum saját szava a versekben nem áll\. A kritérium szava nélkül a versek nem tartoznak a '
                  r'motívumba\.( Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel\.)?$', t)
    if m:
        cs, st, zaro = m.group(1), m.group(2), m.group(3)
        lemma, kj = lem[st]
        szo = '%s %s (%s, „%s”)' % (nevelo(kj), lemma, kj, GL[st])
        if egy:
            uj = ('a Károli „%s” szócsaládjába tartozó szó ebben a versben %s szót fordítja; a motívum saját szava nem '
                  'áll a versben. A kritérium szava nélkül a vers nem tartozik a motívumba.' % (cs, szo))
        else:
            uj = ('a Károli „%s” szócsaládjába tartozó szó ezekben a versekben %s szót fordítja; a motívum saját szava '
                  'a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.' % (cs, szo))
        if zaro:
            uj += ' Ez a vers egy másik Károli-szó keresésében is előkerül.'
        ki.append((h, uj, prov('M1', 'Strong-szám → szótári alak, kiejtés, jelentés; egy vers / csoport szerinti szám'),
                   REF_M if b76 == '-' else 'DT1055 · ' + REF_M + ' · DT-F283c', b76))
        continue
    if 'bölcsességirodalmi toposza' in t:
        uj = t.replace('a rokon H6089 עֶצֶב (ecev) szót, de nem a H6093 iccávón-t',
                       'a rokon עֶצֶב (ecev, „fáradság”) szót, de nem az עִצָּבוֹן (iccávón) szót')
        assert uj != t
        ki.append((h, uj, prov('M2', 'a két Strong-szám → szótári alak'), REF_M, b76)); continue
    m = re.search(r'^a Károli „([^”]*)”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó '
                  r'jelentéskörébe eső héber/görög szót\. A versekben a kritérium egyik szava sem áll, ezért nem '
                  r'tartoznak a motívumba\.$', t)
    if m:
        cs = m.group(1)
        if egy:
            uj = ('a Károli „%s” szócsaládjába tartozó szó áll a versben, de nem a motívum héber szavát fordítja: a '
                  'versben a kritérium egyik szava sem áll, ezért nem tartozik a motívumba.' % cs)
        else:
            uj = ('a Károli „%s” szócsaládjába tartozó szó áll bennük, de nem a motívum héber vagy görög szavát '
                  'fordítja: a versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.' % cs)
        ki.append((h, uj, prov('M3', 'a belső „gépi glossza-illesztés” helyett olvasói mondat; egy vers / csoport szerinti szám'),
                   REF_M if egy else REF_M + ' · DT-F283a', b76)); continue
    if 'lexémalist' in t:
        uj = ('a קָלַל (qalal, megátkoz, könnyűvé tesz) szava áll bennük, de a lánc egyik szava sem: ez az átok-szó nem '
              'tartozik a lánc szavai közé.')
        ki.append((h, uj, prov('M4', 'az önismétlő „lexémalista”-fordulat helyett a DT1111 mintája'), REF_M, b76)); continue
for h, uj, p, ref, b76 in ki:
    print('\t'.join(['HAMART-001', h, uj, p, ref, b76]))
print(len(ki), file=sys.stderr)
