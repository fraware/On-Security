"""Generate the static reading edition from its preserved Markdown source. Python 3.10+."""
from pathlib import Path
from html import escape as esc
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
        body = re.sub(r'(href|src)="/(?!/)', lambda m: m[1]+'="'+prefix, body)
    path.write_text(body, encoding='utf-8')

icons = {
 'search':'<circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5 5"/>',
 'book':'<path d="M12 6Q8 3 2 5v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14"/>',
 'download':'<path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/>',
 'cite':'<path d="M4 17c0-7 1-10 6-12M4 17h6v-6H5m9 6c0-7 1-10 6-12m-6 12h6v-6h-5"/>',
 'menu':'<path d="M4 6h16M4 12h16M4 18h16"/>',
 'close':'<path d="M6 6l12 12M6 18 18 6"/>',
 'link':'<path d="M9 8l3-3a5 5 0 0 1 7 7l-3 3M8 9l-3 3a5 5 0 0 0 7 7l3-3M8 16l8-8"/>',
 'bookmark':'<path d="M6 3h12v18l-6-4-6 4z"/>'
}
def icon(name):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icons[name]}</svg>'

def cover(second=False):
    """Engraved mathematical ornaments distinguish works independently of colour."""
    if second:
        lines = ''.join(f'<ellipse rx="101" ry="39" transform="rotate({5*i})"/>' for i in range(36))
        title = '<text y="117">Formalizing</text><text y="169">the Frontier</text>'
        color,light,offset = '#612236','#823849',335
    else:
        lines = ''.join(f'<ellipse cx="46" rx="60" ry="34" transform="rotate({6*i})"/>' for i in range(60))
        title = '<text y="139">On Security</text>'
        color,light,offset = '#122e53','#26466b',313
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 590">
    <defs>
      <linearGradient id="cloth" x2="95%" y2="100%"><stop stop-color="{light}"/><stop offset="1" stop-color="{color}"/></linearGradient>
      <linearGradient id="spine"><stop stop-opacity=".4"/><stop offset=".18" stop-color="white" stop-opacity=".12"/><stop offset=".57" stop-opacity=".22"/><stop offset=".69" stop-opacity=".39"/><stop offset=".8" stop-color="white" stop-opacity=".14"/><stop offset="1" stop-opacity="0"/></linearGradient>
      <pattern id="weave" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 0h4m-2 0v4" stroke="#fff" opacity=".075"/><path d="M0 2h4M0 0v4" opacity=".16" stroke="#000"/></pattern>
      <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".67" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
    </defs>
    <rect width="420" height="590" fill="url(#cloth)"/><rect width="420" height="590" fill="url(#weave)"/>
    <rect width="420" height="590" filter="url(#grain)" opacity=".18"/>
    <rect width="38" height="590" fill="url(#spine)"/>
    <g stroke="#efcf91" fill="none" transform="translate(222 {offset})" stroke-width="1.05">{lines}</g>
    <g fill="#f3d9a8" font-family="Georgia,Times New Roman,serif" text-anchor="middle" transform="translate(222 0)" font-size="54" letter-spacing="-1">{title}
    <text y="521" font-size="22" letter-spacing="3.3">MATEO PETEL</text></g></svg>'''

write('assets/security.svg', cover())
write('assets/frontier.svg', cover(True))
def page(title,desc,body,kind=''):
    name = 'Mateo Petel'
    metadata = ''
    if kind == 'reader':
        metadata = f'''<meta name="citation_title" content="On Security. {SUB}">
<meta name="citation_author" content="Petel, Mateo">
<meta name="citation_publication_date" content="2026/12">
<meta name="citation_pdf_url" content="https://fraware.github.io/On-Security{PDF}">''' 
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · {name}</title><meta name="description" content="{esc(desc)}">
<meta name="author" content="{name}">{metadata}
<link rel="icon" href="/assets/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css">
<script defer src="/assets/site.js"></script></head>
<body class="{kind}"><a class="skip" href="#main">Skip to text</a>
<header><nav class="wrap bar" aria-label="Main"><a class="brand" href="/"><img src="/assets/mark.svg" alt="" width="39" height="39">Mateo Petel</a>
<a class="navlink {'active' if kind!='about' else ''}" href="/">Works</a><a class="navlink {'active' if kind=='about' else ''}" href="/about/">About</a>
<button class="searchbutton" aria-label="Search the collection" data-open="search">{icon('search')}<span>Search</span></button></nav></header>
{body}
<footer class="wrap"><a class="brand" href="/"><img src="/assets/mark.svg" alt="" width="30" height="30">Mateo Petel</a><a href="/about/">About the collection</a><a href="https://mateopetel.substack.com/">Critical Systems</a></footer>
<dialog id="search" aria-labelledby="st"><div class="topline"><h2 id="st">Search the collection</h2><button aria-label="Close" data-close>{icon('close')}</button></div>
<input id="query" type="search" aria-label="Search titles, text and sources" placeholder="Search titles, text and sources" autocomplete="off" autofocus>
<p class="small" role="status" id="status"></p><div id="results"></div></dialog>
<dialog id="citation" aria-labelledby="ct"><div class="topline"><h2 id="ct">Cite this manuscript</h2><button aria-label="Close" data-close>{icon('close')}</button></div>
<p id="cite-text"></p><div class="actions"><button class="btn primary" id="copy-cite">Copy citation</button><button class="btn" id="copy-link">{icon('link')} Copy link</button></div><p role="status" id="copied"></p></dialog>
<dialog id="source" aria-labelledby="rt"><div class="topline"><h2 id="rt">Source</h2><button aria-label="Close" data-close>{icon('close')}</button></div><div id="source-body"></div></dialog>
<div id="feedback" role="status"></div>
</body></html>'''

def cite():
    return f'<button data-cite class="plain">{icon("cite")} Cite</button>'
def actions():
    return f'''<div class="actions"><a class="btn primary" href="{ED}">{icon('book')} Read online</a>
    <a class="btn" href="{PDF}" download>{icon('download')} Download PDF</a>{cite()}</div><div class="resume"></div>'''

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
entry('formalizing-the-frontier','Formalizing the Frontier','Formal methods for scientific discovery. In preparation.','/')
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
def jacket(which):
    return f'<img class="jacket" src="/assets/{which}.svg" width="204" height="287" alt="">'
def description():
    return 'How do we establish which decisions still bind a system as its software and the institutions responsible for it change?'
home=f'''<main class="wrap" id="main">
<section class="hero"><img class="alps" src="/assets/range.webp" alt="" fetchpriority="high">
<div><h1>Collected Works</h1><p>Studies of intelligent machines and the institutions that shape their use.</p></div></section>
<article class="shelf" id="on-security">
<a href="{ED}" class="cover" aria-label="Read On Security">{jacket('security')}</a>
<div class="details"><div class="meta">Manuscript <i></i> December 2026</div>
<h2><a href="{ED}">On Security</a></h2><p class="subtitle">{SUB}</p>
<p class="summary">{description()}</p>{actions()}
<details><summary>Table of contents</summary>{contents(ED)}<a class="edition" href="{WORK}">Edition details and source files</a></details></div>
</article>
<article class="shelf" id="formalizing-the-frontier"><div class="cover">{jacket('frontier')}</div>
<div class="details"><div class="meta">In preparation</div><h2>Formalizing the Frontier</h2>
<p class="subtitle">Formal methods for scientific discovery</p>
<p class="summary">If artificial intelligence accelerates the search for an answer, what accelerates the work of establishing it?</p>
<details><summary>About this work</summary><p>How does a scientific agent decide which experiment to run next? This study examines how a proof narrows a search and how a counterexample changes the design of a measurement. It asks which records let a later investigator judge whether an earlier result still applies.</p></details>
</div></article></main>'''
write('index.html',page('Collected Works','Long-form works by Mateo Petel on intelligent machines and the institutions that shape their use.',home,'home'))
record=f'''<main class="wrap record" id="main"><article class="shelf"><a href="{ED}" class="cover" aria-label="Read the manuscript">{jacket('security')}</a>
<div class="details"><div class="meta">Mateo Petel</div><h1>On Security</h1><p class="subtitle">{SUB}</p>
<p class="summary">{description()}</p>{actions()}
<h2>Editions</h2><p><a href="{ED}">December 2026 manuscript</a> · 38 pages</p>
<p>The date identifies the text that a reader consulted. Every numbered section and principle has a direct link within this manuscript.</p>
<p><a href="{MD}" download>Download the Markdown source</a></p><h2>Contents</h2>{contents(ED)}</div></article></main>'''
write(WORK+'index.html',page('On Security',SUB,record,'recordpage'))
about=f'''<main class="wrap abouttext" id="main"><h1>About the collection</h1>
<p>What passes from one generation of machines to the next? In <a href="{WORK}">On Security</a> the question concerns the authority of decisions already taken. In <a href="/#formalizing-the-frontier">Formalizing the Frontier</a> it concerns the grounds for believing a scientific result.</p>
<p>I am Mateo Petel. My research concerns the mathematical foundations of reliable autonomous systems. I write here about questions that follow from entrusting machines with a greater share of human judgement.</p>
<h2>Reading and citation</h2>
<p>Each completed text has a record for the work as a whole. Within that record, a dated manuscript preserves the wording of a particular version. To cite a passage, select the link beside its paragraph and use the date of the manuscript you consulted.</p>
<p>The PDF preserves the pagination of the manuscript. The Markdown file preserves its text in a form suitable for study and comparison.</p>
<h2>Elsewhere</h2><p>My shorter writing appears in <a href="https://mateopetel.substack.com/">Critical Systems</a>. Further information about my research is available on <a href="https://mateopetel.xyz/">my personal website</a>.</p></main>'''
write('about/index.html',page('About the collection','About Mateo Petel and the reading editions of his works.',about,'about'))
reader=f'''<div class="tools"><nav class="wrap" aria-label="Reading tools"><button class="contents-trigger" data-open="contents">{icon('menu')} Contents</button><a href="{WORK}" class="worktitle">On Security</a>
<div class="texttools"><button aria-label="Decrease text size" data-size="-1">A−</button><button aria-label="Increase text size" data-size="1">A+</button></div>
<button id="mark" aria-label="Save my place on this device" title="Save my place on this device">{icon('bookmark')}</button>
{cite()}<a aria-label="Download PDF" title="Download PDF" href="{PDF}" download>{icon("download")} <span>PDF</span></a></nav><div id="progress"></div></div>
<main id="main" class="wrap reading"><aside><div class="meta">Contents</div>{contents('')}</aside>
<article id="text"><div class="meta">December 2026 <i></i> Manuscript</div><h1>On Security</h1><p class="subtitle">{SUB}</p>
<p class="byline">Mateo Petel</p><div class="resume"></div>
<div class="jump"><a href="#principles">Fifteen principles</a><a href="#formal">Formal foundations</a><a href="#sources">Sources</a></div>
{''.join(paragraphs)}<div class="jump"><a href="#main">Return to title</a><a href="{WORK}">Edition details</a><a href="{MD}" download>Markdown</a></div></article></main>
<dialog id="contents" aria-labelledby="tt"><div class="topline"><h2 id="tt">Contents</h2><button aria-label="Close" data-close>{icon('close')}</button></div>{contents('')}</dialog>'''
write(ED+'index.html',page('On Security · December 2026 manuscript',SUB,reader,'reader'))
