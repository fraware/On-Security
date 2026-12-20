"""Local cross-reference, preservation, and search checks. Python 3.10+."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from hashlib import sha256
import json

root = Path(__file__).parent / 'docs'
edition = '/editions/2026-12/'
hashes = {
    'md':'9b01db9883391d38a29c61c6b7df307f9a2dd27f1661fe7a219e35a80b1d727c',
    'pdf':'efcc5dddc5e14f5ab4d22d3d5959855081cd3aecce2c417ca52482150feb075d',
}
for ext,expected in hashes.items():
    path=root/edition[1:]/('on-security.'+ext)
    assert sha256(path.read_bytes()).hexdigest()==expected, path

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
            if k in ('href','src','data-index'):
                self.urls.append(v)
docs={}
for file in root.rglob('index.html'):
    name='/'+str(file.relative_to(root)).removesuffix('index.html')
    docs[name]=Links()
    docs[name].feed(file.read_text(encoding='utf-8'))
    docs[name].close()
index=json.loads((root/'assets/search.json').read_text(encoding='utf-8'))
assert len(set(e['url'] for e in index))==len(index)
assert docs['/'].keys == docs[edition].keys, 'Reader anchors differ'
assert len(index) == 390, 'Check the title and all 389 manuscript entries'
docs['/'].urls.extend(e['url'] for e in index)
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
print('Checked',count,'internal links and',len(index),'search entries. Both preserved files match.')
