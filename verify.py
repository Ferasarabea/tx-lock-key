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
   if k in ('href','src') and not v.startswith('https://'):
    path=file.parent/v
    if path.is_dir():path=path/'index.html'
    assert path.is_file(),path
    count+=1
for k,v in P.items():
 file=Path('docs')/k/'index.html'
 h=file.read_text()
 assert h.count('<h1>')==1 and 'locksmith near me' in h.lower() and 'tel:+12105506890' in v['body']
 assert '@ROOT@' not in h and '@ASSET@' not in h
 Check().feed(h)
print('38 pages passed',count,'links/assets')
