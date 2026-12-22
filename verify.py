import re,json,xml.etree.ElementTree as ET
from vehicle_guides import topics
from markets import cases
from pathlib import Path
from html.parser import HTMLParser
ET.parse('tx-lock-key/van.svg')
P=json.load(open('tx-lock-key/pages.json'))
assert len(P)==len(set(v['title'] for v in P.values()))==len(set(v['description'] for v in P.values()))==38+len(topics)+sum(map(len,cases.values()))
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
print(len(P),'pages passed',count,'links/assets')
from content import MAP,local,guides
assert len(local)==7 and len(guides)==26
for k,p in P.items():
 h=(Path('docs')/k/'index.html').read_text()
 assert 'texaslockkey.com' not in h and 'noindex' not in h.lower()
 assert ('aria-label="Breadcrumb"' in h)==bool(k)
 assert len(p['description'])<=165 and len(p['title'])<=72,(k,len(p['description']),len(p['title']))
 assert p['area']=='Texas' or h.count('<details>')>=2
 assert h.count('href="tel:+12105506890"')==4 and h.count('Call (210) 550-6890')>=4
 assert 'class="btn mobile" href="tel:+12105506890"' in h
 assert h.count(MAP)==int(not k) and h.count('<blockquote>')==(0 if k else 3)
 if not k: assert h.index('Common questions') < h.index('Google reviews') < h.index(MAP) < h.index('<footer>')
 assert not p['service'] or 'What affects the quote?' in h
 print('',end='')
print('City, service, metadata, Maps links and review checks passed')
from markets import plans, markets, destination
from jobs import photos
assert all('@ASSET@'+key+'.jpg' in P['']['body'] for key in photos)
assert set(markets)==set(local)==set(cases)
assert all(len(s)>=4 for s in cases.values())
for city in markets:
 hub='locksmith-'+city.lower().replace(' ','-')+'-tx'
 for n in cases[city]:
  path=destination(n,city)
  parent=n.lower().replace(' ','-')
  row=P[path]
  assert row['area']==city and row['service']==n
  assert row['body'].count('type="checkbox"')>=3
  for key in [hub,parent]:
   assert '@ROOT@'+path+'/' in P[key]['body']
   assert '@ROOT@'+key+'/' in row['body']
print('Local guides, checklists, photos and two-way navigation checks passed')
from csv import DictReader
with open('TX-Keywords.csv') as handle:
 targets={row['Query']:row['Target path'] for row in DictReader(handle)}
for path,terms in topics.items():
 assert all(targets[t.lower()]=='/'+path+'/' for t in terms)
 assert sum('@ROOT@'+path+'/' in p['body'] for p in P.values())>=3
 assert P[path]['service'] and P[path]['area']=='Texas'
assert '@ROOT@locksmith-denton-tx/' in P['']['body'].split('<div class="band">')[0]
print('Vehicle keyword mapping and internal links passed')
