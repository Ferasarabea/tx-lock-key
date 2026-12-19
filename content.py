from pathlib import Path
MAP='https://maps.app.goo.gl/rCT24MXNNtsQ9Aq46?g_st=ic'
reviews=f'''<section class="ratings"><div class="eyebrow">Google reviews</div><h2>4.9 out of 5 from 66 reviews</h2>
<div class="quotes">
<blockquote>“They were so fast, extremely professional”<cite>Andrea Acosta</cite></blockquote>
<blockquote>“What really impressed me was how carefully they handled the car”<cite>Alaaldien</cite></blockquote>
<blockquote>“Super professional and nice.”<cite>KIMYJAWMS ‘</cite></blockquote>
</div><p>Selected excerpts from Google Maps · Rating checked December 19, 2026</p>
<a class="textlink" href="{MAP}">Read reviews on Google Maps ↗</a></section>'''
local={x[0]:x[1:] for x in [l.split('|') for l in Path('local.txt').read_text().splitlines()]}
guides=[l.split('|') for l in Path('guidance.txt').read_text().splitlines()]
def crumb(k,title,area,kind):
 if not k:return ''
 parent='<a href="@ROOT@services/">Services</a> / ' if kind else ('<a href="@ROOT@service-areas/">Service areas</a> / ' if area!='Texas' else '')
 if kind and area!='Texas':
  parent='<a href="@ROOT@locksmith-'+area.lower().replace(' ','-')+'-tx/">'+area+'</a> / '
 return '<nav class="crumb" aria-label="Breadcrumb"><a href="@ROOT@">Home</a> / '+parent+'<span aria-current="page">'+title.split(' | ')[0]+'</span></nav>'
