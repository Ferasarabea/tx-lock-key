import re,json,xml.etree.ElementTree as ET
from pathlib import Path
from html.parser import HTMLParser
ET.parse('tx-lock-key/van.svg')
P=json.load(open('tx-lock-key/pages.json'))
assert len(P)==len(set(v['title'] for v in P.values()))==len(set(v['description'] for v in P.values()))==38
count=0
class Check(HTMLParser):
 def handle_starttag(self,t,a):
  global count
  for k,v in a:
   if k in ('href','src') and not v.startswith(('https://','tel:')):
    path=file.parent/v
    if path.is_dir():path=path/'index.html'
    assert path.is_file(),path
    count+=1
for k,v in P.items():
 file=Path('docs')/k/'index.html'
 h=file.read_text()
 assert h.count('<section class="answer">')==1
 assert h.count('<h1>')==1 and 'locksmith near me' in h.lower() and 'tel:+12105506890' in v['body']
 assert '@ROOT@' not in h and '@ASSET@' not in h
 Check().feed(h)
print('38 pages passed',count,'links/assets')
from content import MAP,local,guides
assert len(local)==7 and len(guides)==26
for k,p in P.items():
 h=(Path('docs')/k/'index.html').read_text()
 assert 'texaslockkey.com' not in h and 'noindex' not in h.lower()
 assert ('aria-label="Breadcrumb"' in h)==bool(k)
 assert len(p['description'])<=165 and len(p['title'])<=72
 assert p['area']=='Texas' or h.count('<details>')>=2
 assert h.count('href="tel:+12105506890"')==4 and h.count('Call (210) 550-6890')>=4
 assert 'class="btn mobile" href="tel:+12105506890"' in h
 assert h.count(MAP)==int(not k) and h.count('<blockquote>')==(0 if k else 3)
 if not k: assert h.index('Common questions') < h.index('Google reviews') < h.index(MAP) < h.index('<footer>')
 assert not p['service'] or 'What affects the quote?' in h
 print('',end='')
print('City, service, metadata, Maps links and review checks passed')
