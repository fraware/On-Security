"""Local cross-reference, edition and preservation checks. Python 3.10+."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from hashlib import sha256
import re

root = Path(__file__).parent / 'docs'
original = '/editions/2026-12/'
edition = '/editions/2026-12-20/'
latest = '/editions/2026-12-22/'
hashes = {
    root.parent / 'manuscripts/2026-12-22/on-security.md': 'f4419eeb13383ef1e97d0f1c2533f3bcd7b407ae7ecfc80ad81a5c01ceb1fa87',
    root.parent / 'manuscripts/2026-12' / 'on-security.md': '9b01db9883391d38a29c61c6b7df307f9a2dd27f1661fe7a219e35a80b1d727c',
    root.parent / 'manuscripts/2026-12-20' / 'on-security.md': '66b0a7d9a8e30dd29ef1264f121a11c23515e3f5498d414aad456e607b338041',
    root.parent / 'archive/2026-12/on-security.pdf': 'efcc5dddc5e14f5ab4d22d3d5959855081cd3aecce2c417ca52482150feb075d',
}
for path, expected in hashes.items():
    assert sha256(path.read_bytes()).hexdigest() == expected, path

assert not list(root.rglob('*.pdf'))
assert not list(root.rglob('*.md'))
assert not (root/'assets/search.json').exists()

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.keys=set()
        self.urls=[]
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k=='id':
                assert v not in self.keys,v
                self.keys.add(v)
            assert (k,v) not in {('data-open','search'),('name','citation_pdf_url'),('type','search')}
            if k in ('href','src'):
                assert not (v.startswith(('./','../')) and '.pdf' in v.lower()), v
                self.urls.append(v)
docs={}
for file in root.rglob('index.html'):
    name='/'+str(file.relative_to(root)).removesuffix('index.html')
    docs[name]=Links()
    html = file.read_text(encoding='utf-8')
    footer = html.split('<footer>')[1].split('</footer>')[0]
    assert re.findall(r'href="([^"]+)"', footer) == ['#main'], name
    assert 'Markdown' not in html and 'on-security.md' not in html
    docs[name].feed(html)
    docs[name].close()
assert docs['/'].keys == docs[latest].keys
assert docs[edition].keys == docs[original].keys

def article(route):
    page = (root / route[1:] / 'index.html').read_text(encoding='utf-8')
    version = latest if route == '/' else route
    assert f'rel="canonical" href="https://fraware.github.io/On-Security{version}"' in page
    assert 'id="search"' not in page
    return page.split('<article id="text"', 1)[1].split('>', 1)[1].split('</article>', 1)[0]

current = article(edition)
previous = article(original)
for route in ('/', latest):
    source = (root.parent / 'manuscripts/2026-12-22/on-security.md').read_text(encoding='utf-8')
    prefix = './' if route == '/' else '../../'
    text = source.replace('../../docs/assets/', prefix + 'assets/')
    assert article(route) == text.split('\n\n', 4)[4]
    assert article(route).count('<a href="https://') == 167
    assert article(route).count(' title="') == 161
    assert article(route).count('class="equation"') == 7
    assert article(route).count('<img ') == 5
    assert all(f's{i}' in docs[route].keys for i in range(1, 23))
    assert all(f'principle-{i}' in docs[route].keys for i in range(1, 16))
    assert 'chatgpt' not in article(route).lower()
opening = re.compile(r'<p id="opening-p1" class="bodytext">.*?</p>')
assert current != previous and opening.sub('', current) == opening.sub('', previous)
assert len(re.findall(r'<(?:p|h2|h3) id=', current)) == 389
count=0
for name,page in docs.items():
    for href in page.urls:
        point=urlsplit(urljoin('https://local.invalid/On-Security'+name,href))
        if point.hostname!='local.invalid':continue
        count+=1
        assert point.path.startswith('/On-Security/'), (name,href)
        route=point.path.removeprefix('/On-Security')
        assert route in docs or (root/route[1:]).is_file(), href
        if point.fragment:assert point.fragment in docs[route].keys,href
for prefix,n in [('s',22),('principle-',15),('ref-',121)]:
    assert all(prefix+str(i) in docs[edition].keys for i in range(1,n+1))
print('Checked',count,'internal links. Verified both archives and the inline edition.')
