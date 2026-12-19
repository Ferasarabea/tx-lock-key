"""Build a production static site with an explicit canonical domain."""
import sys,json,shutil,re,html,hashlib
from pathlib import Path
from urllib.parse import urlsplit
from content import MAP
from jobs import photos
base=sys.argv[1].rstrip('/')
assert re.fullmatch(r'https://[A-Za-z0-9.-]+',base) and not urlsplit(base).hostname.endswith('github.io')
T=Path('tx-lock-key')
P=json.loads((T/'pages.json').read_text())
out=Path('dist')
out.mkdir(exist_ok=True)
for f in ['style.css','van.svg']+[key+'.jpg' for key in photos]:shutil.copy(T/f,out/f)
style_hash=hashlib.sha256((T/"style.css").read_bytes()).hexdigest()[:12]
style_url=f"/style-{style_hash}.css"
shutil.copy(T/"style.css",out/style_url[1:])
biz={'@type':'Locksmith','@id':base+'/#business','name':'TX Lock & Key LLC','url':base+'/','telephone':'+12105506890','sameAs':[MAP],'areaServed':[p['area']+', TX' for p in P.values() if p['area']!='Texas' and not p['service']]}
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
  path=['']+(['locksmith-'+p['area'].lower().replace(' ','-')+'-tx'] if city and service else ['services'] if service else ['service-areas'] if city else [])+[k]
  graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','name':P[x]['title'].split(' | ')[0] if x else 'Home','position':i,'item':url(x)} for i,x in enumerate(path,1)]})
 ld=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('</','<\\/')
 title=html.escape(p['title'])
 desc=html.escape(html.unescape(p['description']))
 body=((T/'top.html').read_text()+'<main>'+p['body']+'</main>'+(T/'bottom.html').read_text()).replace('@ROOT@','/').replace('@ASSET@','/')
 if not k:
  body=body.replace('<section class="ratings">','<section class="ratings" id="reviews">')
  assert body.count('id="reviews"')==1
 page=f'''<!doctype html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{target}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{target}"><meta property="og:type" content="website">
<link rel="stylesheet" href="{style_url}"><script type="application/ld+json">{ld}</script></head><body>{body}</body></html>'''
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

# Search Console URL examples and the former WordPress service menu.
# Only preserve URLs with equivalent content. Unmatched locations, tags,
# and removed material should continue to return genuine 404 responses.
# GitHub Pages supports static files, so use immediate HTML redirects.
aliases = {
    'services': ['locksmith_service', 'category/locksmith-services', 'category/locksmith', 'category/services'],
    'service-areas': ['service_area', 'category/service-area', 'category/service-areas', 'category/local-services'],
    'locksmith-dallas-tx': ['service_area/dallas-service-area', 'dallas-locksmith-services-247-mobile', 'tag/dallas-locksmith'],
    'locksmith-fort-worth-tx': ['service_area/fort-worth-service-area', 'locksmith-fort-worth-tx-professional-service', 'tag/fort-worth'],
    'locksmith-denton-tx': ['service_area/locksmith-services-denton-tx', 'locksmith-services-in-denton-tx-fast-residential-rekeying-dealership-alternatives', 'tag/denton-locksmith'],
    'automotive-locksmith': [
        'locksmith_service/automotive-locksmith', 'category/automotive-locksmith', 'category/automotive',
        'why-choose-metro-dispatch-for-automotive-locksmith-services-in-texas', 'tag/automotive-locksmith'],
    'commercial-locksmith': [
        'locksmith_service/commercial-locksmith', 'category/commercial', 'commercial-locksmith-services-for-texas-businesses',
        'tag/business-locksmith', 'tag/commercial-locksmith', 'tag/commercial-hardware', 'tag/commercial-access'],
    'residential-locksmith': [
        'locksmith_service/residential-locksmith', 'category/residential', 'tag/residential-locksmith',
        'residential-locksmith-services-protect-your-home-and-family'],
    'emergency-locksmith': [
        'locksmith_service/emergency-locksmith', 'locksmith_service/emergency-locksmith-service',
        'emergency-locksmith-services-247-rapid-response', 'category/emergency', 'category/emergency-services',
        'tag/emergency-lockout', 'tag/247-emergency'],
    'broken-key-extraction': ['locksmith_service/broken-key-extraction', 'broken-key-extraction-safe-removal-without-damage', 'tag/broken-key', 'tag/broken-key-extraction'],
    'car-key-replacement': [
        'locksmith_service/car-key-replacement', 'locksmith_service/ignition-key-replacement',
        'car-key-replacement-in-texas-fast-affordable-on-site-service', 'ignition-key-replacement-fast-onsite-service-for-texas-drivers',
        'tag/car-key', 'tag/car-key-replacement', 'tag/car-key-service', 'tag/ignition-key-replacement'],
    'car-lockout': ['locksmith_service/car-lockout', 'fast-damagefree-car-lockout-service-in-texas', 'tag/automotive-lockout', 'tag/car-lockout'],
    'house-lockout': ['locksmith_service/house-lockout', 'how-to-get-fast-nondestructive-house-lockout-help-in-texas', 'tag/house-lockout', 'tag/home-lockout', 'tag/residential-lockout'],
    'ignition-repair': ['locksmith_service/ignition-repair', 'ignition-repair-texas-fast-onsite-fixes-for-your-car', 'tag/ignition-repair'],
    'key-fob-programming': [
        'locksmith_service/key-fob-programming', 'key-fob-programming-fast-and-reliable-in-texas', 'tag/key-fob-programming',
        'tag/push-to-start', 'locksmith_service/car-key-programming', 'car-key-programming-texas-fast-on-site-service',
        'tag/car-key-programming', 'tag/key-programming'],
    'transponder-keys': ['tag/transponder-key', 'tag/transponder-keys', 'tag/transponder-programming'],
    'lock-rekeying': [
        'locksmith_service/lock-rekey', 'why-rekeying-your-home-locks-is-the-smart-choice', 'tag/house-rekey', 'tag/lock-rekey',
        'tag/rekey-service', 'tag/rekey', 'tag/rekeying', 'tag/residential-rekey', 'tag/residential-rekeying'],
    'commercial-rekeying': ['tag/commercial-rekey'],
    'lock-replacement': ['locksmith_service/lock-replacement', 'lock-replacement-services-for-texas-homes', 'tag/lock-replacement'],
    'smart-lock-installation': [
        'locksmith_service/smart-lock-installation', 'smart-lock-installation-keyless-entry-and-smart-home-integration',
        'tag/smart-lock', 'tag/smart-locks', 'tag/smart-lock-upgrade', 'tag/smart-lock-installation'],
    'deadbolt-installation': ['tag/deadbolt-installation'],
    'high-security-locks': ['tag/high-security-locks'],
    'master-key-systems': ['tag/master-key', 'tag/master-key-system'],
    'key-duplication': ['tag/spare-key-creation'],
    'car-key-cutting': ['tag/onsite-key-cutting'],
    'panic-bar-repair': ['tag/panic-hardware'],
    '': ['reviews'],
}
seen = set()
for new, old_paths in aliases.items():
    canonical = url(new)
    assert canonical in urls and (out/new/'index.html').is_file()
    target = canonical if new else canonical + '#reviews'
    label = html.escape(P[new]['title'].split(' | ')[0]) if new else 'Google reviews'
    for legacy in old_paths:
        assert legacy not in seen and legacy not in P and url(legacy) not in urls
        assert re.fullmatch(r'[a-z0-9_-]+(?:/[a-z0-9_-]+)*', legacy)
        seen.add(legacy)
        path = out/legacy
        path.mkdir(parents=True, exist_ok=True)
        (path/'index.html').write_text(f'''<!doctype html>
<html lang="en-US"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{label} | TX Lock &amp; Key</title>
<link rel="canonical" href="{canonical}">
<meta http-equiv="refresh" content="0; url={target}">
</head><body><p>This page has moved. <a href="{target}">{label}</a></p></body></html>
''', encoding='utf-8')
print('Preserved', len(seen), 'old URLs outside the sitemap.')
