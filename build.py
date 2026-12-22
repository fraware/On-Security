"""Generate the static reading edition from its preserved Markdown source. Python 3.10+."""
from pathlib import Path
from html import escape as esc
from hashlib import sha256
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent / 'docs'
WORK = '/editions/'
ORIGINAL = WORK + '2026-12/'
PREVIOUS = WORK + '2026-12-20/'
CURRENT = WORK + '2026-12-22/'
EDITIONS = {ORIGINAL: 'December 2026 manuscript', PREVIOUS: '20 December 2026 revision',
            CURRENT: '22 December 2026 revision'}
SUB = 'Foundations of security in the age of artificial intelligence'
def write(name, body):
    path = ROOT / name.lstrip('/')
    path.parent.mkdir(parents=True, exist_ok=True)
    # Use document-relative paths. Bare fragments stay within the current page.
    if path.suffix == '.html':
        prefix = '../' * len(path.parent.relative_to(ROOT).parts) or './'
        body = re.sub(r'(href|src)="/(?!/)', lambda m: m[1]+'="'+prefix, body)
    path.write_text(body, encoding='utf-8')

def asset_url(name):
    """Refresh cached assets independently of permanent edition links."""
    digest = sha256((ROOT / "assets" / name).read_bytes()).hexdigest()[:12]
    return f"/assets/{name}?v={digest}"


COLOPHON = """<section id="about" aria-labelledby="colophon-title">
<h2 id="colophon-title">Colophon</h2>
<p>On Security is a treatise in five parts by <a href="https://mateopetel.xyz/" rel="author">Mateo Petel</a>, first published in December 2026.</p>
</section>"""


def page(title,desc,body,edition=CURRENT,kind=''):
    name = 'Mateo Petel'
    about_url = '#about' if kind == 'reader' else '/#about'
    metadata = canonical = trigger = ''
    if kind == 'reader':
        canonical = f'<link rel="canonical" href="https://fraware.github.io/On-Security{edition}">'
        trigger = 'data-open="contents"'
        metadata = f'''<meta name="citation_title" content="On Security. {SUB}">
<meta name="citation_author" content="Petel, Mateo">
<meta name="citation_publication_date" content="{edition.strip('/').split('/')[-1].replace('-', '/')}">'''
    contents_url = WORK + '#contents-list' if edition != ORIGINAL else WORK + 'contents/'
    if edition == CURRENT and kind == 'reader':
        metadata += f'\n<link rel="stylesheet" href="{asset_url("essays.css")}">'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · {name}</title><meta name="description" content="{esc(desc)}">
<meta name="author" content="{name}">{metadata}
{canonical}
<link rel="stylesheet" href="{asset_url('style.css')}">
<script defer src="{asset_url('site.js')}"></script></head>
<body class="{kind}"><a class="skip" href="#main">Skip to text</a>
<header><nav class="bar" aria-label="Main"><a class="brand" href="/">On Security</a>
<a href="{contents_url}" {trigger}>Contents</a><a href="{about_url}">About</a>
</nav></header>
{body}
<footer><div class="credits"><span>© 2026 Mateo Petel</span><a href="#main">Back to top ↑</a></div></footer>
<dialog id="citation" aria-labelledby="ct"><div class="topline"><h2 id="ct">Cite this manuscript</h2><button data-close>Close</button></div>
<p id="cite-text"></p><div class="actions"><button id="copy-cite">Copy citation</button><button id="copy-link">Copy link</button></div><p role="status" id="copied"></p></dialog>
<dialog id="source" aria-labelledby="rt"><div class="topline"><h2 id="rt">Source</h2><button data-close>Close</button></div><div id="source-body"></div></dialog>
<div id="feedback" role="status"></div>
</body></html>'''

# Stable identifiers belong to one dated text and do not depend on a heading's spelling.
heads = ['opening','part-1','part-2','part-3','part-4','part-5','principles','continuity','formal','sources']
def essays():
    """Preserve the inline edition's HTML blocks and derive navigation from its headings."""
    path = ROOT.parent / 'manuscripts' / Path(CURRENT).name / 'on-security.md'
    text = path.read_text(encoding='utf-8')
    toc = []
    for node in ET.fromstring('<article>' + text + '</article>'):
        if node.tag in ('h2', 'h3'):
            key, label = node.attrib['id'], node.text
            if node.tag == 'h2' or not toc:
                toc.append([key, label, []])
            else:
                toc[-1][2].append((key, label))
    assert [t[0] for t in toc[1:]] == [f'part-{i}' for i in range(1, 6)]
    return toc, text.replace('src="../../docs/assets/', 'src="/assets/')


def manuscript(edition):
    """Render one version with independent citation and section checks."""
    if edition == CURRENT:
        return essays()
    toc, paragraphs, sources, citations = [], [], {}, set()
    md = (ROOT.parent / 'manuscripts' / Path(edition).name / 'on-security.md').read_text(encoding='utf-8')
    md = md[:md.index('## Contents')] + md[md.index('## I   The object'):]
    def reference(match):
        nums = match[1].split(', ')
        citations.update(nums)
        return '<sup>' + ', '.join(f'<a href="#ref-{n}" aria-label="Source {n}" data-ref="{n}">{n}</a>' for n in nums) + '</sup>'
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
        elif (m:=re.fullmatch(r'\*\*(\d+)   (.*?)\*\*  (.*)',s)):
            id_ = 'principle-'+m[1]
            html=f'<strong><a href="#{id_}">{m[1]} &nbsp;{esc(m[2])}</a></strong> {esc(m[3])}'
            cls='principle'
        elif s.startswith('**'):
            cls='statement' if part=='opening' else 'equation'
            html=esc(s[2:-2])
        else:
            html=re.sub(r'\[([0-9, ]+)\]',reference,esc(s))
            cls='bodytext'

        paragraphs.append(f'<p id="{id_}" class="{cls}">{html}</p>')
    assert len(toc)==10 and len(sources)==121 and set(sources)==citations
    assert len([t for t in paragraphs if 'class="principle"' in t])==15
    assert sum(len(t[2]) for t in toc[1:6])==22

    return toc, ''.join(paragraphs)

def contents(toc, prefix):
    links=''
    for key,label,chapters in toc:
        links+=f'<a class="part" href="{prefix}#{key}">{esc(label)}</a>'
        for k,t in chapters:
            links+=f'<a class="sub" href="{prefix}#{k}">{esc(t)}</a>'
    return '<nav class="toc" aria-label="Book contents">'+links+'</nav>'

def reader(edition, toc, body):
    parts = ''.join(
        f'<a href="#{key}" aria-label="{esc(label)}" title="{esc(label)}">{label.split()[0]}</a>'
        for key, label, _ in toc[1:6]
    )
    if edition == CURRENT:
        *front, body = body.split('\n\n', 4)
        mast = '\n'.join(front)
        register = ''
    else:
        mast = f'''<h1>On Security</h1><p class="subtitle">{SUB}</p>
<p class="author">Mateo Petel <span>·</span> {EDITIONS[edition].removesuffix(" manuscript").removesuffix(" revision")}</p>'''
        register = f'<nav class="register" aria-label="Five parts"><span>The text</span>{parts}</nav>\n'
    return f'''<main id="main">
<div class="mast" id="on-security">
{mast}
<div class="resume"></div></div>
{register}<article id="text" data-citation="Petel, Mateo. On Security. {SUB}. {EDITIONS[edition]}.">{body}</article>
{COLOPHON}
</main>
<dialog id="contents" aria-labelledby="tt">
<div class="topline"><h2 id="tt">Contents</h2><button data-close>Close</button></div>
<div class="actions">
<button id="mark">Save place</button><button data-cite>Cite</button>
<button aria-label="Decrease text size" data-size="-1">A−</button>
<button aria-label="Increase text size" data-size="1">A+</button>
</div>
{contents(toc, '')}
<a class="record" href="{WORK}">Edition and citation</a>
</dialog>'''

for edition in EDITIONS:
    toc, body = manuscript(edition)
    document = page('On Security', SUB, reader(edition, toc, body), edition, 'reader')
    write(edition + 'index.html', document)
    if edition == ORIGINAL:
        original_contents = f'<main id="main" class="panel"><h1>December 2026 manuscript</h1>{contents(toc, ORIGINAL)}</main>'
        write(WORK+'contents/index.html', page('On Security · Contents', SUB, original_contents, ORIGINAL))
    if edition == CURRENT:
        write('index.html', document)
        current_toc = toc

record = f'''<main id="main" class="panel">
<h1>Edition and citation</h1>
<p>Petel, Mateo. On Security. {SUB}. {EDITIONS[CURRENT]}.</p>
<p><a href="{CURRENT}">Read the dated edition</a></p>
<p>The <a href="{PREVIOUS}">revision of 20 December</a> changes the opening paragraph. The <a href="{ORIGINAL}">original December manuscript</a> retains its own citation links.</p>
<h2 id="contents-list">Contents</h2>{contents(current_toc, CURRENT)}</main>'''
write(WORK+'index.html', page('On Security · Edition and citation', SUB, record))

# Retain the former About address for readers with bookmarks.
about = f'<main id="main" class="panel"><h1>On Security</h1>{COLOPHON}</main>'
write('about/index.html', page('About On Security', SUB, about))
