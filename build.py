"""Generate the static reading edition from its preserved Markdown source. Python 3.10+."""
from pathlib import Path
from html import escape as esc
from hashlib import sha256
import json
import re

ROOT = Path(__file__).parent / 'docs'
WORK = '/editions/'
ED = WORK + '2026-12/'
PDF = ED + 'on-security.pdf'
MD = ED + 'on-security.md'
SUB = 'Foundations of security in the age of artificial intelligence'
def write(name, body):
    path = ROOT / name.lstrip('/')
    path.parent.mkdir(parents=True, exist_ok=True)
    # Use document-relative paths. Bare fragments stay within the current page.
    if path.suffix == '.html':
        prefix = '../' * len(path.parent.relative_to(ROOT).parts) or './'
        body = re.sub(r'(href|src|data-index)="/(?!/)', lambda m: m[1]+'="'+prefix, body)
    path.write_text(body, encoding='utf-8')

def asset_url(name):
    """Refresh cached assets independently of permanent edition links."""
    digest = sha256((ROOT / "assets" / name).read_bytes()).hexdigest()[:12]
    return f"/assets/{name}?v={digest}"


def page(title,desc,body,kind=''):
    name = 'Mateo Petel'
    metadata = canonical = trigger = ''
    if kind == 'reader':
        canonical = f'<link rel="canonical" href="https://fraware.github.io/On-Security{ED}">'
        trigger = 'data-open="contents"'
        metadata = f'''<meta name="citation_title" content="On Security. {SUB}">
<meta name="citation_author" content="Petel, Mateo">
<meta name="citation_publication_date" content="2026/12">
<meta name="citation_pdf_url" content="https://fraware.github.io/On-Security{PDF}">''' 
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · {name}</title><meta name="description" content="{esc(desc)}">
<meta name="author" content="{name}">{metadata}
{canonical}
<link rel="stylesheet" href="{asset_url('style.css')}">
<script defer src="{asset_url('site.js')}" data-index="{asset_url('search.json')}"></script></head>
<body class="{kind}"><a class="skip" href="#main">Skip to text</a>
<header><nav class="bar" aria-label="Main"><a class="brand" href="/">On Security</a>
<a href="{WORK}#contents-list" {trigger}>Contents</a>
<button class="searchbutton" data-open="search" hidden>Search</button>
<a href="{PDF}">PDF</a></nav></header>
{body}
<footer><nav aria-label="Further reading"><a href="#main">Back to top</a>
<a href="{ED}#principles">Fifteen principles</a><a href="{ED}#sources">Sources</a>
<a href="{WORK}">Edition</a><a href="/about/">About</a></nav></footer>
<dialog id="search" aria-labelledby="st"><div class="topline"><h2 id="st">Search On Security</h2><button data-close>Close</button></div>
<input id="query" type="search" aria-label="Search the text and sources" placeholder="Search the text and sources" autocomplete="off" autofocus>
<p class="small" role="status" id="status"></p><div id="results"></div></dialog>
<dialog id="citation" aria-labelledby="ct"><div class="topline"><h2 id="ct">Cite this manuscript</h2><button data-close>Close</button></div>
<p id="cite-text"></p><div class="actions"><button id="copy-cite">Copy citation</button><button id="copy-link">Copy link</button></div><p role="status" id="copied"></p></dialog>
<dialog id="source" aria-labelledby="rt"><div class="topline"><h2 id="rt">Source</h2><button data-close>Close</button></div><div id="source-body"></div></dialog>
<div id="feedback" role="status"></div>
</body></html>'''

# Stable identifiers belong to one dated text and do not depend on a heading's spelling.
heads = ['opening','part-1','part-2','part-3','part-4','part-5','principles','continuity','formal','sources']
toc, paragraphs, index, sources, citations = [], [], [], {}, set()
md = (ROOT / MD[1:]).read_text(encoding='utf-8')
md = md[:md.index('## Contents')] + md[md.index('## I   The object'):]
def reference(match):
    nums = match[1].split(', ')
    citations.update(nums)
    return '<sup>' + ', '.join(f'<a href="#ref-{n}" aria-label="Source {n}" data-ref="{n}">{n}</a>' for n in nums) + '</sup>'
def entry(id_,title,txt,url=ED):
    index.append({'url':url.lstrip('/')+'#'+id_, 'label':title, 'text':txt})

entry('on-security','On Security',SUB,'/')
for s in md[md.index('## The central problem'):].strip().split('\n\n'):
    s=s.strip()
    if not s: continue
    if s.startswith('##'):
        is_part = s.startswith('## ')
        label = ' '.join(s.lstrip('# ').split())
        if is_part:
            part = heads[len(toc)]
            key = part
            toc.append([part,label,[]])
        else:
            key = ('s'+label.split()[0] if part.startswith('part-') else f'{part}-{len(toc[-1][2])+1}')
            toc[-1][2].append((key,label))
        tag='h2' if is_part else 'h3'
        paragraphs.append(f'<{tag} id="{key}"><a href="#{key}">{esc(label)}</a></{tag}>')
        entry(key,label,'')
        seq=0
        continue
    ref = re.fullmatch(r'(\d+)\. (.+?) · \[(.+)\]\(<(https?://.+)>\)',s)
    seq+=1
    id_ = f'{key}-p{seq}'
    if ref:
        n,who,title,link=ref.groups()
        id_='ref-'+n
        sources[n]=link
        html=f'<span class="refnum">{n}</span>{esc(who)} · <a href="{esc(link)}">{esc(title)}</a>'
        cls='reference'
        plain=who+' '+title
    elif (m:=re.fullmatch(r'\*\*(\d+)   (.*?)\*\*  (.*)',s)):
        id_ = 'principle-'+m[1]
        html=f'<strong><a href="#{id_}">{m[1]} &nbsp;{esc(m[2])}</a></strong> {esc(m[3])}'
        cls='principle'
        plain=' '.join(m.groups())
    elif s.startswith('**'):
        plain=s[2:-2]
        cls='statement' if part=='opening' else 'equation'
        html=esc(plain)
    else:
        html=re.sub(r'\[([0-9, ]+)\]',reference,esc(s))
        plain=s
        cls='bodytext'
    entry(id_,label,plain)
    paragraphs.append(f'<p id="{id_}" class="{cls}">{html}</p>')
assert len(toc)==10 and len(sources)==121 and set(sources)==citations
assert len([t for t in paragraphs if 'class="principle"' in t])==15
assert sum(len(t[2]) for t in toc[1:6])==22
write('assets/search.json', json.dumps(index, ensure_ascii=False))
def contents(prefix):
    links=''
    for key,label,chapters in toc:
        links+=f'<a class="part" href="{prefix}#{key}">{esc(label)}</a>'
        for k,t in chapters:
            links+=f'<a class="sub" href="{prefix}#{k}">{esc(t)}</a>'
    return '<nav class="toc" aria-label="Book contents">'+links+'</nav>'

parts = ''.join(
    f'<a href="#{key}" aria-label="{esc(label)}" title="{esc(label)}">{label.split()[0]}</a>'
    for key, label, _ in toc[1:6]
)
reader = f'''<main id="main">
<div class="mast" id="on-security">
<h1>On Security</h1><p class="subtitle">{SUB}</p>
<p class="author">Mateo Petel <span>·</span> December 2026</p>
<div class="resume"></div></div>
<nav class="register" aria-label="Five parts"><span>The text</span>{parts}</nav>
<article id="text">{''.join(paragraphs)}</article>
</main>
<dialog id="contents" aria-labelledby="tt">
<div class="topline"><h2 id="tt">Contents</h2><button data-close>Close</button></div>
<div class="actions">
<button id="mark">Save place</button><button data-cite>Cite</button>
<button aria-label="Decrease text size" data-size="-1">A−</button>
<button aria-label="Increase text size" data-size="1">A+</button>
</div>
{contents('')}
<a class="record" href="{WORK}">Edition and citation</a>
</dialog>'''

for location in ('/', ED):
    write(location + 'index.html', page('On Security', SUB, reader, 'reader'))

record = f'''<main id="main" class="panel">
<h1>Edition and citation</h1>
<p>Petel, Mateo. On Security. {SUB}. December 2026 manuscript.</p>
<p><a href="{ED}">Read the dated edition</a> · <a href="{PDF}">PDF</a> · <a href="{MD}" download>Markdown</a></p>
<h2 id="contents-list">Contents</h2>{contents(ED)}</main>'''
write(WORK+'index.html', page('On Security · Edition and citation', SUB, record))

about = f'''<main id="main" class="panel"><h1>About On Security</h1>
<p>How do we establish which decisions still bind a system as its software and the institutions responsible for it change?</p>
<p>I am Mateo Petel. My research concerns the mathematical foundations of reliable autonomous systems.</p>
<h2>Reading and citation</h2>
<p>The <a href="{ED}">December 2026 edition</a> identifies the manuscript consulted. For a direct link to a passage, select the paragraph mark beside the text.</p>
<p>The <a href="{PDF}">PDF</a> preserves the pagination of the manuscript. The <a href="{MD}">Markdown file</a> preserves its text in a form suitable for study and comparison.</p>
<p>My shorter writing appears in <a href="https://mateopetel.substack.com/">Critical Systems</a>. Further information about my research is available on <a href="https://mateopetel.xyz/">my personal website</a>.</p></main>'''
write('about/index.html', page('About On Security', SUB, about))
