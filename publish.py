"""Build a production static site with an explicit canonical domain."""
import sys,json,shutil,re,html
from pathlib import Path
from urllib.parse import urlsplit
from content import MAP
base=sys.argv[1].rstrip('/')
assert re.fullmatch(r'https://[A-Za-z0-9.-]+',base) and not urlsplit(base).hostname.endswith('github.io')
T=Path('tx-lock-key')
P=json.loads((T/'pages.json').read_text())
out=Path('dist')
out.mkdir(exist_ok=True)
for f in ['style.css','van.svg']:shutil.copy(T/f,out/f)
biz={'@type':'Locksmith','@id':base+'/#business','name':'TX Lock & Key LLC','url':base+'/','telephone':'+12105506890','sameAs':[MAP],'areaServed':[p['area']+', TX' for p in P.values() if p['area']!='Texas']}
urls=[]
def url(k):return base+'/'+(k+'/' if k else '')
for k,p in P.items():
 target=url(k)
 urls.append(target)
 service=p['service']
 city=p['area']!='Texas'
 graph=[biz,{'@type':'WebPage','@id':target+'#page','url':target,'name':p['title'],'description':html.unescape(p['description']),'inLanguage':'en-US','publisher':{'@id':biz['@id']},'mainEntity':{'@id':target+'#service' if service or city else biz['@id']}}]
 if service or city:
  graph.append({'@type':'Service','@id':target+'#service','name':p['title'].split(' | ')[0],'serviceType':service or 'Mobile locksmith','areaServed':p['area']+(', TX' if city else ''),'provider':{'@id':biz['@id']},'url':target})
 if k:
  path=['']+(['services'] if service else ['service-areas'] if city else [])+[k]
  graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','name':P[x]['title'].split(' | ')[0] if x else 'Home','position':i,'item':url(x)} for i,x in enumerate(path,1)]})
 ld=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('</','<\\/')
 title=html.escape(p['title'])
 desc=html.escape(html.unescape(p['description']))
 body=((T/'top.html').read_text()+'<main>'+p['body']+'</main>'+(T/'bottom.html').read_text()).replace('@ROOT@','/').replace('@ASSET@','/')
 page=f'''<!doctype html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{target}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{target}"><meta property="og:type" content="website">
<link rel="stylesheet" href="/style.css"><script type="application/ld+json">{ld}</script></head><body>{body}</body></html>'''
 assert 'noindex' not in page and MAP in page and 'tel:+12105506890' in page and page.count('<h1>')==1
 assert json.loads(page.split('application/ld+json">')[1].split('</script>')[0])['@graph']==graph
 (out/k).mkdir(exist_ok=True)
 (out/k/'index.html').write_text(page)
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+u+'</loc></url>\n' for u in urls)+'</urlset>')
print('Verified',len(urls),'production pages with canonical URLs and structured data')
from urllib.robotparser import RobotFileParser
policy=RobotFileParser()
policy.parse((out/'robots.txt').read_text().splitlines())
for u in urls:
 for crawler in ('Googlebot','Bingbot','OAI-SearchBot'):
  assert policy.can_fetch(crawler,u)
 h=(out/u[len(base)+1:]/'index.html').read_text()
 objects=json.loads(h.split('application/ld+json">')[1].split('</script>')[0])['@graph']
 assert objects[1]['mainEntity']['@id'] in {o.get('@id') for o in objects}
 assert h.count('<section class="answer">')==1
print('All answer sections, entity references and search crawler rules passed.')

# Preserve incoming links from the previous WordPress service menu.
# GitHub Pages serves static files, so use zero-delay HTML redirects.
legacy_services = {
    'automotive-locksmith': 'automotive-locksmith',
    'car-key-replacement': 'car-key-replacement',
    'emergency-locksmith': 'emergency-locksmith',
    'lock-rekey': 'lock-rekeying',
    'commercial-locksmith': 'commercial-locksmith',
    'ignition-repair': 'ignition-repair',
}
for old, new in legacy_services.items():
    target = url(new)
    assert target in urls and (out/new/'index.html').is_file()
    legacy = 'locksmith_service/' + old
    assert legacy not in P and url(legacy) not in urls
    path = out/legacy
    path.mkdir(parents=True, exist_ok=True)
    label = html.escape(P[new]['title'].split(' | ')[0])
    (path/'index.html').write_text(f'''<!doctype html>
<html lang="en-US"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{label} | TX Lock &amp; Key</title>
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
</head><body><p>This service has moved. <a href="{target}">{label}</a></p></body></html>
''', encoding='utf-8')
print('Preserved', len(legacy_services), 'old service URLs outside the sitemap.')
