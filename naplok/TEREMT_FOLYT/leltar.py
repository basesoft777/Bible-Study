"""F239-TE1: a 2026-12-02-i TEREMT-001 műtermék szakaszleltára két, egymástól független számolással.

Használat: python leltar.py <letoltott_index.html> <Konyv_normalizalo_tabla.tsv>
A kimenet a szakaszonkénti markdown-tábla és az egyeztetés eredménye; a HTML-t nem menti.
A látható szövegben a blokkszintű elemek határa egy szóköz.
A szakasz egy címsortól (h1–h6) a következő címsorig tart (nem egymásba ágyazva), a 0. sor a fejrész.
"""
import hashlib
import html
import re
import sys
from html.parser import HTMLParser

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')


BLOKK = ('address', 'article', 'aside', 'blockquote', 'br', 'dd', 'details', 'div', 'dl', 'dt', 'footer', 'h1', 'h2', 'h3',
         'h4', 'h5', 'h6', 'header', 'hr', 'li', 'main', 'nav', 'ol', 'p', 'pre', 'section', 'summary', 'table',
         'tbody', 'td', 'tfoot', 'th', 'thead', 'tr', 'ul')


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def szovegge(resz):
    resz = re.sub(r'<!--.*?-->', '', resz, flags=re.S)
    resz = re.sub(r'<(script|style)\b.*?</\1>', '', resz, flags=re.S)
    resz = re.sub(r'</?(?:%s)\b[^>]*>' % '|'.join(BLOKK), ' ', resz)
    resz = re.sub(r'<[^>]*>', '', resz)
    return ' '.join(html.unescape(resz).split())


def konyvek(ut):
    with open(ut, encoding='utf-8') as f:
        sorok = [s.rstrip('\r\n').split('\t') for s in f]
    return sorted({s[1] for s in sorok[1:] if len(s) > 1 and s[1]}, key=len, reverse=True)


def szakaszok(doc):
    eleje = doc.index('<body')
    vege = doc.index('</body>')
    test = doc[eleje:vege]
    maszk = re.sub(r'<!--.*?-->', lambda m: ' ' * len(m.group()), test, flags=re.S)
    fejek = list(re.finditer(r'<h([1-6])\b[^>]*>(.*?)</h\1>', maszk, flags=re.S))
    hatarok = [0] + [m.start() for m in fejek] + [len(test)]
    nevek = [(0, '(fejrész a főcím előtt)')] + [(int(m.group(1)), szovegge(m.group(2))) for m in fejek]
    return [(sz, cim, test[hatarok[i]:hatarok[i + 1]]) for i, (sz, cim) in enumerate(nevek)]


class Masodik(HTMLParser):
    """Második, a fenti regex-útvonaltól független számolás (szintaktikai elemző, token-alapú igehely)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.testben = False
        self.kihagy = 0
        self.szak = [{'t': [], 'tabla': 0, 'sor': 0}]

    def _hatar(self, tag):
        if self.testben and not self.kihagy and tag in BLOKK:
            self.szak[-1]['t'].append(' ')

    def handle_starttag(self, tag, attrs):
        if not re.fullmatch(r'h[1-6]', tag):
            self._hatar(tag)
        if tag == 'body':
            self.testben = True
        elif not self.testben:
            return
        elif tag in ('script', 'style'):
            self.kihagy += 1
        elif re.fullmatch(r'h[1-6]', tag):
            self.szak.append({'t': [' '], 'tabla': 0, 'sor': 0})
        elif tag == 'table':
            self.szak[-1]['tabla'] += 1
        elif tag == 'tr':
            self.szak[-1]['sor'] += 1

    def handle_endtag(self, tag):
        self._hatar(tag)
        if tag == 'body':
            self.testben = False
        elif tag in ('script', 'style') and self.testben:
            self.kihagy -= 1

    def handle_data(self, data):
        if self.testben and not self.kihagy:
            self.szak[-1]['t'].append(data)


def token_igehelyek(szoveg, keszlet):
    tok = szoveg.split()
    talalat = []
    for a, b in zip(tok, tok[1:]):
        konyv = re.sub(r'^\W+', '', a)
        m = re.match(r'(\d{1,3}):(\d{1,3})(?!\d)', b)
        if konyv in keszlet and m:
            talalat.append((konyv, int(m.group(1)), int(m.group(2))))
    return talalat


def main():
    with open(sys.argv[1], 'rb') as f:
        nyers = f.read()
    doc = nyers.decode('utf-8')
    lista = konyvek(sys.argv[2])
    minta = re.compile(r'(?<![\w])(%s)\s(\d{1,3}):(\d{1,3})(?!\d)' % '|'.join(map(re.escape, lista)))
    print('meret=%d sha256=%s' % (len(nyers), hashlib.sha256(nyers).hexdigest()))
    sorok = []
    for sz, cim, resz in szakaszok(doc):
        t = szovegge(resz)
        hely = [(m.group(1), int(m.group(2)), int(m.group(3))) for m in minta.finditer(t)]
        trk = re.findall(r'<tr\b.*?</tr>', resz, flags=re.S)
        sorok.append(dict(sz=sz, cim=cim, kar=len(t), tabla=len(re.findall(r'<table\b', resz)),
                          sor=len(re.findall(r'<tr\b', resz)),
                          adat=sum('<td' in r for r in trk),
                          hely=len(hely), kul=len(set(hely)), sh=sha(resz), st=sha(t), halmaz=set(hely)))

    p = Masodik()
    p.feed(doc)
    assert len(p.szak) == len(sorok), (len(p.szak), len(sorok))
    elteres = []
    ossz2 = 0
    for i, (a, b) in enumerate(zip(sorok, p.szak)):
        t = ' '.join(''.join(b['t']).split())
        h = token_igehelyek(t, set(lista))
        ossz2 += len(h)
        for nev, x, y in (('karakter', a['kar'], len(t)), ('tabla', a['tabla'], b['tabla']),
                          ('sor', a['sor'], b['sor']), ('igehely', a['hely'], len(h))):
            if x != y:
                elteres.append((i, nev, x, y))

    print('| # | szint | szakaszcím | karakter | tábla | sor (ebből adatsor) | igehely-említés (különböző) | '
          'sha256 (HTML-szelet) | sha256 (látható szöveg) |')
    print('|---|---|---|---:|---:|---:|---:|---|---|')
    for i, a in enumerate(sorok):
        print('| %d | %s | %s | %d | %d | %d (%d) | %d (%d) | `%s` | `%s` |' % (
            i, 'h%d' % a['sz'] if a['sz'] else '—', a['cim'].replace('|', '\\|'), a['kar'], a['tabla'],
            a['sor'], a['adat'], a['hely'], a['kul'], a['sh'], a['st']))
    kul = set().union(*[a['halmaz'] for a in sorok])
    print('osszesen: szakasz=%d karakter=%d tabla=%d sor=%d adatsor=%d igehely=%d kulonbozo=%d' % (
        len(sorok), sum(a['kar'] for a in sorok), sum(a['tabla'] for a in sorok), sum(a['sor'] for a in sorok),
        sum(a['adat'] for a in sorok), sum(a['hely'] for a in sorok), len(kul)))

    print('\n| fő szakasz (h2, alszakaszokkal) | karakter | tábla | sor | igehely-említés |')
    print('|---|---:|---:|---:|---:|')
    csop = []
    for a in sorok:
        if a['sz'] in (0, 1, 2) or not csop:
            csop.append([a['cim'], 0, 0, 0, 0])
        for j, k in enumerate(('kar', 'tabla', 'sor', 'hely'), 1):
            csop[-1][j] += a[k]
    for c in csop:
        print('| %s | %d | %d | %d | %d |' % tuple(c))

    print('\nmasodik_szamolas: igehely_ossz=%d elteres=%d' % (ossz2, len(elteres)))
    for e in elteres:
        print('  ', e)


if __name__ == '__main__':
    main()
