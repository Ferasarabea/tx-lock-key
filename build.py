from markets import plans, markets, cases, destination, render
from jobs import photos, image
import vehicle_guides as vehicles
from content import reviews, local, guides, crumb
from pathlib import Path
import json,csv,html
T=Path('tx-lock-key')
D=Path('docs')
S=[s.split('|') for s in Path('services').read_text().splitlines()]
C=[s.split('|') for s in Path('data').read_text().splitlines()]
slug=lambda s:s.lower().replace(' ','-')
city=lambda c:'locksmith-'+slug(c)+'-tx'
answers={n:(q,a) for n,q,a in (l.split('|') for l in Path('answers.txt').read_text().splitlines())}
assert set(answers)=={x[0] for x in S}
P={}
phone='(210) 550-6890'
icon='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 3h4l2 5-3 2q2 5 7 7l2-3 5 2v4C12 24 0 12 4 3Z"/></svg>'
call='<a class="btn" href="tel:+12105506890">'+icon+'Call '+phone+'</a>'
nav=''.join(f'<a href="@ROOT@{k}/">{v}</a>' for k,v in [('services','Services'),('service-areas','Service areas'),('about-us','About us'),('contact-us','Contact')])
header=(T/'header.html').read_text().replace('@NAV@',nav).replace('@CALL@',call)
footer=(T/'footer.html').read_text().replace('@PHONE@',call).replace('</footer>',call.replace('class="btn"','class="btn mobile"')+'</footer>')
(T/'top.html').write_text(header)
(T/'bottom.html').write_text(footer)
def links(title,L):
 return '<section><h2>'+title+'</h2><div class="links">'+''.join(f'<a href="@ROOT@{k}/">{v}<b>↗</b></a>' for k,v in L)+'</div></section>'
areas=links('Find a locksmith by city',[(city(c),c+', TX') for c,*_ in C])
groups=[(0,8,'Automotive','Unlock a car, cut a spare or replace a lost fob.','M4 13l4-9h16l4 9M3 13h26v12H3zM7 18h4m10 0h4M6 25v4m20-4v4'),(8,16,'Residential','Get back inside or change who has a key.','M2 15L16 3l14 12M6 12v17h20V12M13 29V18h6v11'),(16,23,'Commercial','Manage access to offices and storefronts.','M4 29V4h17v25M21 12h7v17M2 29h28M9 10h2m4 0h2m-8 6h2m4 0h2m-6 13v-6h4v6'),(23,26,'Emergency','Call for urgent entry or a damaged lock.','M3 27h26M6 24v-7a10 10 0 0 1 20 0v7ZM16 1v2M3 5l3 3m20 0 3-3M11 18q0-5 5-6')]
cards='<section><div class="eyebrow">Our services</div><div class="top"><h2>What do you need?</h2><a class="textlink" href="@ROOT@services/">All services ↗</a></div><div class="grid">'
for i,j,n,d,path in groups:
 cards+=f'<a href="@ROOT@{slug(S[i][0])}/"><b>↗</b><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round"><circle cx="16" cy="16" r="13" fill="#ffbd59" stroke="none"/><path d="{path}"/></svg><h3>{n}</h3><p>{d}</p></a>'
cards+='</div></section>'
def article(h,p):
 return f'<section><div class="article"><h2>{h}</h2><p>{p}</p></div></section>'
def answer(q,a):
 return f'<section class="answer"><div class="article"><h2>{q}</h2><p>{a}</p></div></section>'
coverage='TX Lock &amp; Key LLC provides mobile locksmith service in Dallas, Fort Worth, Denton, Aubrey and San Antonio. For El Paso and Tyler, call ahead to confirm regional scheduling. The phone line is open 24/7. Arrival times depend on technician availability and your location.'
basics={
 '':('Where does TX Lock &amp; Key provide mobile service?',coverage),
 'service-areas':('Can a locksmith come to my ZIP code?',coverage+' Give dispatch your ZIP code and a nearby intersection to confirm the trip fee.'),
 'services':('Which locksmith service do I need?', 'If your keys are inside a locked car, request a <a href="@ROOT@car-lockout/">car unlock</a>. If you lost your only key, ask about <a href="@ROOT@car-key-replacement/">car key replacement</a>. If you moved into a home and want old keys to stop working, ask about <a href="@ROOT@lock-rekeying/">rekeying</a>.'),
 'about-us':('Who is TX Lock &amp; Key LLC?', 'TX Lock &amp; Key LLC is a mobile locksmith company serving Texas drivers, households and businesses. Our Texas license number is B31262601. Call (210) 550-6890 to confirm your <a href="@ROOT@service-areas/">service area</a>.'),
 'contact-us':('How do I get a locksmith quote by phone?', 'Call (210) 550-6890 with your location and the problem. Ask for the travel charge, labor, parts and any after-hours fee. For a lost car key, confirm whether the estimate includes both cutting and programming.')
}
def page(k,title,h,intro,body,faq=[],area='Texas',kind=''):
 label='24/7 dispatch · Texas' if area=='Texas' else area+', TX · Mobile service'
 other='<a class="textlink" href="@ROOT@services/">Our services ↓</a>' if k!='services' else '<a class="textlink" href="@ROOT@service-areas/">Find your city ↗</a>'
 if kind and area!='Texas':
  other=f'<a class="textlink" href="@ROOT@{city(area)}/">All {area} services ↗</a>'
 if area=='Tyler' or (area=='El Paso' and kind):
  label=area+', TX · Call ahead'
 if k in basics:
  block=answer(*basics[k])
  body=body.replace(areas,block+areas) if not k else block+body
 content=f'<div class="hero {"inside" if k else ""}"><div><div class="tag">{label}</div><h1>{h}</h1><p>{intro}</p><div class="buttons">{call}{other}</div></div><img src="@ASSET@van.svg" width="720" height="510" fetchpriority="high" style="height:auto" alt="Illustration of a TX Lock &amp; Key mobile locksmith van against the Texas skyline"></div></main><div class="band"><div class="wrap row"><span>Texas licensed</span><span>24/7 phone line</span><span>Mobile service</span><span>On-site key cutting</span></div></div><div class="wrap">'+body
 faq=faq+[(f'How do I find a locksmith near me in {area}?','Call '+phone+' with your ZIP code and nearest cross street. Ask dispatch to confirm coverage, arrival time and the service call fee before you book.')]
 content+='<section><div class="article"><h2>Common questions</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)+'</div></section>'+(reviews if not k else '')+'</div>'
 content='<div class="wrap">'+crumb(k,title,area,kind)+content.replace('</main>','</div>')
 description=intro
 if kind and area=='Texas' and k not in vehicles.topics and k!='car-key-replacement':
  description=f'{kind} in Texas from TX Lock & Key. {S[idx][1]}. Call {phone} for mobile service, pricing and availability.'
 P[k]=dict(title=title+' | TX Lock & Key',description=description,body=content,area=area,service=kind)
gallery='<section><div class="eyebrow">From our team</div><h2>Our locksmith work</h2><div class="work">'+''.join(f'<a href="@ROOT@{slug(n)}/">{image(key)}{n} ↗</a>' for key,(_,_,n) in photos.items())+'</div></section>'
quick=links('Popular local services',[(destination(n,c),n+' in '+c) for c,n in [('Denton','Car key replacement'),('Dallas','Car lockout'),('El Paso','Key fob programming')]])
page('','Texas Mobile Locksmith | Car Keys, Lockouts & Rekeying','Texas locksmiths.<br><em>We come to you.</em>','Locked out or lost your keys? We come to your car, home or business in Denton, Dallas and other Texas cities. Call 24/7 to check availability and get a quote.',cards+areas+quick+gallery,[('How much will my visit cost?','Location, time of day, labor and parts affect the total. Ask for the travel fee and a breakdown of the work before approving it.'),('What should I have ready?','For vehicle work, have your ID and proof of ownership available. For a home or business, be ready to show your authority to enter.')])
P['']['body']=P['']['body'].replace('in Denton, Dallas and other Texas cities.', 'in <a class="textlink" href="@ROOT@locksmith-denton-tx/">Denton</a>, <a class="textlink" href="@ROOT@locksmith-dallas-tx/">Dallas</a> and <a class="textlink" href="@ROOT@service-areas/">other Texas cities</a>.')
page('services','Texas Locksmith Services','Locksmith services','Choose the problem that fits your situation. Call to check equipment, parts and appointment availability in your area.',''.join(links(n,[(slug(x[0]),x[0]) for x in S[i:j]]) for i,j,n,*_ in groups)+vehicles.references(vehicles.topics,links)+areas)
page('service-areas','Locksmith Service Areas in Texas','Where do you need help?','Choose your Texas city for local dispatch instructions. Our technicians travel to your location. Call to confirm coverage outside these areas.',areas+cards)
page('about-us','About Our Texas Mobile Locksmith Team','TX Lock &amp; Key LLC','We’re a Texas mobile locksmith company. Our work ranges from replacing a lost car key in a parking lot to rekeying an office after a move.',article('How a visit works','First we identify your location and the lock or vehicle involved. Ask about travel charges, labor and parts when you call. At the appointment, show your authorization and review the work. Before the technician leaves, test each new key and remote together.')+cards)
page('contact-us','Contact a Texas Locksmith | 24/7 Dispatch','Call a locksmith','Reach TX Lock &amp; Key at (210) 550-6890 for urgent lockouts or to arrange a scheduled visit. Call to confirm timing and the cost of a visit.',article('What to tell dispatch','Start with your city, ZIP code and a nearby landmark. For a car, include the year, make and model. For a building, describe the door, whether it closes, and whether a working key is available. Never share alarm codes or passwords.')+areas)
def service_link(i):
 n=S[int(i)][0]
 return slug(n),n
for c,p,a,s in C:
 focus,q1,a1,q2,a2,ids=local[c]
 details=article('Where to meet in '+c,p+'</p><p>'+a)
 choices=links('Locksmith services in '+c,[service_link(i) for i in ids.split(',')])
 intro='TX Lock &amp; Key LLC offers '+focus[0].lower()+focus[1:]+'. Call to confirm '+('regional scheduling' if c in ['El Paso','Tyler'] else 'availability')+' and the cost of a visit to your ZIP code.'
 if c in markets:
  local_links=[(destination(n,c),n) for n in cases[c]]
  extra=[service_link(i) for i in ids.split(',') if S[int(i)][0] not in cases[c]]
  choices=links('Locksmith services in '+c,local_links+extra)
 title='Locksmith in '+c+', TX | Mobile Service'
 first=answer(q1,a1)
 faq=[(q2,a2)]
 if c=='Tyler':
  title='Locksmith in Tyler, TX | Car Keys, Rekeying & Lockouts'
  intro='Call ahead for a mobile locksmith in Tyler, TX. Confirm East Texas scheduling and the trip fee for car keys, lockouts, home rekeying or storefront repairs.'
  first=answer('Can a locksmith come to my location in Tyler today?',
   'Call with your ZIP code, a nearby intersection and the time you can meet us. The phone line is open 24/7, but East Texas visits depend on the regional schedule. Confirm a time and travel charge before waiting at a vehicle or asking a tenant to meet you.</p><p>Parked along South Broadway? Check whether you can see your working key inside the car. If so, ask for a <a href="@ROOT@car-lockout-tyler-tx/">car unlock</a>. If you have no working key, check <a href="@ROOT@car-key-replacement-tyler-tx/">replacement key and fob availability</a> before booking entry alone.')
  details+=article('Moving into a Tyler rental or taking over a shop?',
   'For a <a href="@ROOT@lock-rekeying-tyler-tx/">rental rekey</a>, arrange permission with the owner or manager. Walk from the driveway to the back entrance and count each keyed lock, including the garage entry and any workshop. Ask for the price per cylinder and the number of copies included.</p><p>For a <a href="@ROOT@storefront-door-locks-tyler-tx/">storefront on Loop 323</a>, check whether the key turns with the door open. If it binds only when closed, describe where the door rubs. Ask whether the estimate covers adjusting the door or just changing the lock, and what a second trip for parts would cost.')
  faq.insert(0,(q1,a1))
 if c=='San Antonio':
  title='Locksmith in San Antonio, TX | Lockouts, Keys & Rekeys'
  intro='Locked out in San Antonio? Call a mobile locksmith for car or house entry, lost key replacement or rekeying. Ask for the arrival window and total trip cost.'
  first=answer('Can’t find your keys after using valet parking in San Antonio?',
   'At a River Walk hotel, start with the valet desk. Ask where the car is parked and whether the attendant still has your key. If the working key is locked inside, request a <a href="@ROOT@car-lockout-san-antonio-tx/">car unlock</a> and give the garage entrance, floor and space number.</p><p>If nobody has a working key, ask for a <a href="@ROOT@car-key-replacement-san-antonio-tx/">San Antonio car key replacement</a>. Give the year, make, model and ignition type. Confirm whether the price includes access to the vehicle, the new key and any programming needed to start it.')
  details+=article('Locked out of your car on the UTSA campus?',
   '<a href="https://www.utsa.edu/publicsafety/community-resources/community-services/motorist-assistance.html">UTSA Motorist Assistance</a> offers students, faculty and staff free help with some vehicle unlocks and battery jumps. Check eligibility with campus staff first. If your key is missing, check whether someone can bring a spare to your lot before ordering a new one.')
  details+=article('What if the house key was on the same ring?',
   'For a <a href="@ROOT@house-lockout-san-antonio-tx/">house or apartment lockout</a>, arrange for an authorized resident to meet the technician and ask what proof is needed if your ID is inside. If you rent, check the property manager’s lockout procedure.</p><p>For a home with a detached casita, decide whether the gate, main house and guest entrance should share a key. Ask for a separate <a href="@ROOT@lock-rekeying-san-antonio-tx/">rekey quote</a> for each lock the missing key opened.')
  faq.insert(0,(q1,a1))
 if c=='Dallas':
  title='Locksmith in Dallas, TX | Car Keys, Lockouts & Rekeying'
  intro='Need a mobile locksmith in Dallas? Call for a car or apartment lockout, a replacement key or an office rekey. Ask for the trip fee and arrival window.'
  first=answer('Locked out in Dallas? Which key is missing?',
   'If the car key is on the seat, ask for a <a href="@ROOT@car-lockout-dallas-tx/">car unlock</a>. If you lost the only key that starts the car, ask for <a href="@ROOT@car-key-replacement-dallas-tx/">a replacement key or fob</a>. Give the year, make, model and start type so we can check parts before the trip.</p><p>At an apartment, tell us which door is keeping you out. A missing garage pass or lobby fob is usually a question for management. If you can reach your unit but the front door is locked, ask about <a href="@ROOT@house-lockout/">apartment entry</a> and what you can show if your ID is inside.')
  details+=article('Lost your keys at Dallas Love Field?',
   'For keys left in the terminal or at the security checkpoint, check <a href="https://www.dallas-lovefield.com/passenger-services/lost-and-found">Love Field Lost and Found</a>. For a key left on the plane or jet bridge, contact the airline.</p><p>If you need help at the car, note the garage letter, level and row. Garages A and B have less clearance upstairs than on the ground floor. Tell dispatch the posted height at the ramp to your level so we can check vehicle access before you book.')
  details+=article('What should a Dallas locksmith quote include?',
   'Ask for the trip fee, any parking or after-hours charge and the labor for the specific door. For a new car key, check whether entry, cutting and <a href="@ROOT@key-fob-programming-dallas-tx/">fob programming</a> are included. If a spare starts the car, mention it before requesting an all-keys-lost price.</p><p>For a <a href="@ROOT@lock-rekeying-dallas-tx/">home rekey</a>, count the keyholes on each door. For an <a href="@ROOT@commercial-locksmith-dallas-tx/">office move or staff change</a>, check which locks the building manages before paying for a visit.')
  faq.insert(0,(q1,a1))
 if c=='Fort Worth':
  title='Locksmith in Fort Worth, TX | Keys, Lockouts & Rekeys'
  intro='Call a mobile locksmith in Fort Worth for a car or house lockout, a lost key or a move-in rekey. Check the trip fee and arrival window for your address.'
  first=answer('What if my car and house keys were on the same ring?',
   'Start with where you’re stranded. If you can get a spare car key but still can’t enter your home, ask for a <a href="@ROOT@house-lockout/">house lockout</a>. If no spare starts the car, ask about <a href="@ROOT@car-key-replacement-fort-worth-tx/">mobile car key replacement</a> at the vehicle. Give both locations if the car is away from home and ask whether a second trip fee applies.</p><p>Getting inside won’t stop the missing house key from working. If you’re concerned about who might have it, ask about <a href="@ROOT@lock-rekeying-fort-worth-tx/">rekeying your Fort Worth home</a>. For a rental, check with the property manager before changing the locks.')
  details+=article('How do I compare two locksmith quotes?',
   'For a <a href="@ROOT@car-lockout-fort-worth-tx/">car lockout in the Stockyards</a>, ask whether the price includes travel, entry and any parking charge. If the key is in the trunk, mention it before booking.</p><p>For a <a href="@ROOT@commercial-rekeying-fort-worth-tx/">storefront or office rekey</a> near Sundance Square, count the keyed cylinders and copies needed for each shift. Check with management about keeping the building’s master key working. Compare estimates for the same door list, visit time and number of keys.')
  faq.insert(0,(q1,a1))
 if c=='El Paso':
  title='Locksmith in El Paso, TX | Mobile Car Keys & Lockouts'
  intro='Need a mobile locksmith in El Paso, TX? Call ahead for regional scheduling, a Mountain Time appointment and a quote for lost car keys, lockouts or rekeying.'
  first=answer('Can a mobile locksmith come to my location in El Paso?',
   'Call with your ZIP code and the nearest cross street to check the next available visit. Our phone line is open 24/7. Before you wait by the car or arrange building access, confirm when a technician can reach you.</p><p>If your working key is inside the car, ask for a <a href="@ROOT@car-lockout-el-paso-tx/">car unlock</a>. If you lost the only key, request <a href="@ROOT@car-key-replacement-el-paso-tx/">a replacement that starts the car</a>. Tell us if the doors are locked too. Ask for a quote that covers both entry and a working key.')
  details=article('Lost your car keys at El Paso International Airport?',
   'Where you last had them matters. For keys left at the gate or on the plane, contact your airline. For the security checkpoint, contact TSA. For a shuttle or another airport location, use the main number in the <a href="https://elpasointernationalairport.com/contact/faqs">El Paso airport lost-item instructions</a>.</p><p>If the keys are still missing, check whether someone can bring a spare. For a rental, contact the rental company before authorizing work. For your own car, have your ID and proof of ownership ready and confirm where a service vehicle can enter the lot.')+details
  details+=article('How much will the mobile visit cost?',
   'Ask for the trip fee to your part of El Paso and any after-hours charge. For a car key, give the year, make, model and ignition type. Ask whether the quote includes unlocking the car, cutting the blade and <a href="@ROOT@key-fob-programming-el-paso-tx/">programming the fob</a>. If you still have a working key, say so before requesting a price.</p><p>For a home, tell us whether you need <a href="@ROOT@residential-locksmith-el-paso-tx/">help getting inside</a> or want old keys to stop working. For a <a href="@ROOT@lock-rekeying-el-paso-tx/">rekey after a move</a>, count each keyed lock, including separate deadbolts, and say how many new keys you need.')
  faq=[('My car has no power at UTEP. Do I need a new fob?',
        'A dark dashboard and unresponsive power locks can point to a dead vehicle battery. <a href="https://www.utep.edu/police/police-services/motor-vehicle-assistance.html">UTEP Police Motor Vehicle Assistance</a> lists jump-start help. If the dash lights up but shows “Key not detected,” tell us the exact message and whether a spare starts the car before ordering a fob.'),(q1,a1),(q2,a2)]
 if c=='Aubrey':
  title='Locksmith in Aubrey, TX | Car Keys, Lockouts & Rekeying'
  intro='Mobile locksmith in Aubrey, TX for house and car lockouts, lost car keys and home rekeys. Call to confirm the arrival window and total cost for your visit.'
  first=answer('Locked out in Aubrey? Here’s what to ask for',
   'If you can see your working key on the seat, ask for a <a href="@ROOT@car-lockout-aubrey-tx/">car unlock</a>. If the key is gone and you have no spare, request <a href="@ROOT@car-key-replacement-aubrey-tx/">a replacement key that starts the car</a>. Tell us if the car also needs to be opened so we can check parts and equipment before the trip.</p><p>For a <a href="@ROOT@house-lockout/">house or apartment lockout</a>, tell us whether the door has a keyed knob, a separate deadbolt or a keypad. If your ID is inside, ask how to verify permission to enter when you call.')
  details=article('Which entrance should the technician use?',
   'Near US 377 and FM 428, give the closest cross street and tell us where the vehicle or door actually is. For a home under construction, a map pin may lead to the sales office. Give the subdivision name and the nearest signed street. For a shop behind a house, specify the driveway and arrange for someone to meet us at the gate.')+article('What goes into an Aubrey locksmith quote?',
   'Start with the trip fee for your location and ask about after-hours charges. For a lost car key, give the year, make, model and ignition type. Confirm whether the total includes cutting, programming and a backup blade.</p><p>For a home, count keyed cylinders. A front door with a keyed knob and deadbolt plus one keyed garage entry can mean three cylinders across two doors. Ask for the price to <a href="@ROOT@lock-rekeying-aubrey-tx/">rekey those locks</a> and make the copies you need. If a builder keypad is also changing hands, ask about <a href="@ROOT@smart-lock-installation-aubrey-tx/">keypad fit and account transfer</a> separately.')
  details+=article('When does a sticking door need a lock repair?',
   'With the door safely open, check whether the key and thumbturn move smoothly. If they work with the door open but bind when it closes, describe where it rubs or whether you have to lift or pull the door to latch it. If the latch sticks even with the door open, tell us which handle or thumbpiece causes it. Ask for a <a href="@ROOT@lock-repair/">lock and door assessment</a> before ordering hardware.</p><p>If you’re rekeying a rental with a sticking door, point out that door when you ask for an estimate. A rekey changes which key works. Ask for a separate price to address the sticking latch before handing over the unit.')
  details+=article('Planning an Aubrey rental key handoff?',
   'Have the owner or manager confirm when they can authorize the work. List the keys the new resident needs and any separate keys for a detached shop or maintenance entrance. Schedule the rekey after the final trade visit or arrange authorized access for work still in progress.</p><p>Before handing over keys, test each lock from both sides where applicable and account for every new copy. For an existing keypad, ask the manager to confirm who controls the account and remove old access alongside the mechanical <a href="@ROOT@lock-rekeying-aubrey-tx/">Aubrey rekey</a>.')
  faq=[(q1,a1),('My remote unlocks the car but it won’t start. Do I need a new key?', 'Tell us what the dashboard shows and whether a spare starts the vehicle. A remote button, a damaged blade and an unrecognized chip can cause different problems. Review <a href="@ROOT@car-key-repair/">car key repair options</a> before ordering another remote.'),(q2,a2)]
 if c=='Denton':
  title='Denton Locksmith | Car Keys, Lockouts & Rekeying'
  intro='Need a mobile locksmith in Denton, TX? Call for lost car keys, car or apartment lockouts and home rekeying near UNT, TWU or the Square.'
  first=answer('Locked out in Denton or missing the key?', 'If you can see the key inside the car, ask for a <a href="@ROOT@car-lockout-denton-tx/">car unlock</a>. If you lost your only key, ask for <a href="@ROOT@car-key-replacement-denton-tx/">car key replacement</a> and mention whether the vehicle also needs to be opened. For a locked apartment, check with the leasing office about authorized entry before booking a <a href="@ROOT@house-lockout/">house or apartment lockout</a>.')
  faq.insert(0,(q1,a1))
  details+=article('When a key problem looks like a dead battery', 'On a Denton call, our technician made a replacement key for a 2020 Chevrolet Traverse and jump-started its dead battery. If the dashboard lights up but the car cannot detect the fob, see the <a href="@ROOT@chevy-traverse-key-replacement/">Traverse remote checks</a>.</p><p>Parked at UNT with a dead vehicle battery? The university lists jump-starts through its <a href="https://transportation.unt.edu/guests.html">Motorist Assistance program</a> when staff are available. For a lost key, tell us the lot number, nearest vehicle entrance and whether you have a working spare.')
 page(city(c),title,'Locksmith in '+c+', TX',intro,first+choices+details+cards,faq,area=c)
for idx,(n,d,p,q,a,w) in enumerate(S):
 i,j,g,*_=next(x for x in groups if x[0]<=idx<x[1])
 issue,advice,price,target=guides[idx]
 path,name=service_link(target)
 related=links('More '+g.lower()+' services',[service_link(x) for x in range(i,j) if x!=idx and x!=int(target)])
 guide=answer(*answers[n])+article(issue,advice+f' <a href="@ROOT@{path}/">{name} details ↗</a>')
 guide+=article('What affects the quote?',price+' <a href="@ROOT@contact-us/">Contact dispatch ↗</a>')
 locations=areas
 if n in plans:
  locations=links(n+' by city',[(destination(n,c) if n in cases.get(c,{}) else city(c),c+', TX') for c,*_ in C])
 related_keys={
  'automotive-locksmith':[vehicles.repair,vehicles.chevy,vehicles.ford],
  'car-key-replacement':[vehicles.chevy,vehicles.ford,vehicles.repair],
  'key-fob-programming':[vehicles.ford,vehicles.chevy,vehicles.repair],
  'broken-key-extraction':[vehicles.repair],
  'car-key-cutting':[vehicles.repair],
 }.get(slug(n))
 if n=='Car key replacement':
  intro='Lost your only car key or need a spare? Call for mobile car key replacement, chip keys and smart fobs. Check vehicle support and costs before arranging a tow.'
  options=article('Which replacement should I ask for?',
   '<strong>No working key.</strong> Tell us if the vehicle is locked and whether it uses a metal key or a start button. Ask for a price to get inside and drive away. Have ID and proof of ownership ready.</p><p><strong>One working key.</strong> Ask for a spare while you can still start the car. Bring the working key so the technician can check it against the new one. Ask whether <a href="@ROOT@car-key-cutting/">cutting the blade</a> and programming the chip are both included.</p><p><strong>Broken remote, car still starts.</strong> If only the case or buttons failed, check <a href="@ROOT@car-key-repair/">repair options</a> before paying for another fob. If neither key works, tell us what the dashboard shows.')
  quote=article('What affects the quote?',
   '<strong>Comparing a mobile locksmith with a dealer?</strong> Ask both providers for the same result. For a push-button car, that might mean one remote that locks, unlocks and starts the vehicle, plus a cut emergency blade. Check whether the dealer needs the car on site and whether you would pay for towing. For mobile service, include travel, entry and any after-hours fee.</p><p>Ask what you would owe if a remote you supply cannot be programmed. If a key was stolen, ask separately about removing its electronic access and whether its blade could still open the door.')
  region=article('Where should I book the visit?',
   'Choose the city where the car is parked. Call ahead for regional scheduling in Tyler and El Paso. If a relative is arranging the visit, confirm who can authorize the work and meet the technician with the vehicle.')
  page(slug(n),'Car key replacement in Texas | Lost keys & smart fobs','Mobile car key replacement',intro,
       answer(*answers[n])+options+quote+region+locations+vehicles.references(related_keys,links)+related,
       [('How do I check the new key before the technician leaves?', 'Test each key separately with the other remotes out of range. Check the door, engine start, remote buttons and emergency blade if supplied. Try your old spare again before leaving.')],kind=n)
  continue
 if related_keys: guide+=vehicles.references(related_keys,links)
 page(slug(n),n+' in Texas',n,p,guide+related+locations,[(q,a)],kind=n)
for c in markets:
 assert set(cases[c])<=set(plans)
 for n in cases[c]:
  intro,body,faq=render(c,n,answer,links,article,slug,city)
  title=n+' in '+c+', TX'
  heading=title
  if c=='Tyler' and n=='Car key replacement':
   title='Car Key Replacement in Tyler, TX | Lost Keys & Fobs'
   body=body.replace('<section class="visit">',article('Do I need a car key battery or a replacement fob?',
    '<strong>One fob only works close to the car.</strong> Try the spare from the same spot. If the spare works normally or the dash shows a low key-battery warning, check your owner’s manual for the correct battery and installation instructions before ordering a new remote. If the car starts and you only need a battery, a local parts counter may be simpler than booking a mobile visit. Ask whether it can check your specific fob.</p><p>'
    '<strong>Both remotes fail and the dash stays dark.</strong> Tell us before booking. Weak or absent vehicle power may need attention before a replacement key can be tested. If the dash lights up but the car won’t recognize either key, note the exact warning and ask what needs checking before buying parts.</p><p>'
    '<strong>The fob is missing or damaged.</strong> For a broken case or button, check <a href="@ROOT@car-key-repair/">car key repair options</a>. If no working key remains, call ahead with the vehicle year, make, model and location in Tyler. Ask whether a replacement and any programming can be done in the same visit.')+'<section class="visit">')
   faq.insert(0,('Can I arrange service for a family member’s vehicle?',
    'Yes, you can place the call. If the registered owner cannot be there, ask which documents and authorization are needed before booking an East Texas visit. Confirm who will meet the technician and test the new key.'))
  if c=='Dallas' and n=='Commercial locksmith':
   title='Commercial Locksmith Dallas | Office & Storefront Locks'
   intro='Need a business locksmith in Dallas, TX? Call about office lockouts, tenant rekeys or storefront lock repair. Ask for a quote by door and an arrival window.'
   body+=article('Can the business reopen while a door repair needs a part?',
    'Tell dispatch whether the door locks from outside, latches on its own and opens freely from inside. Give your opening or closing deadline and identify who can approve the work on site. For a street-facing storefront, say if a separate staffed entrance is available and ask what can be repaired during the first visit.</p><p>Ask for the first visit, any temporary securing work, and any return trip for parts to be listed separately on the quote. If an exit sticks or fails to release, flag it to the building manager immediately and request a <a href="@ROOT@panic-bar-repair/">panic bar assessment</a>.</p><p>Before reopening, have the manager and technician test the affected doors together. Check the keys employees will use on the next shift and any building master key management has authorized. Record which doors still need work so the next shift knows what to expect.')
   faq.insert(0,('Will rekeying fix a storefront door that won’t latch?',
    'Rekeying changes which key operates the lock. If the bolt turns with the door open but binds when closed, ask for a <a href="@ROOT@storefront-door-locks/">storefront door assessment</a>. If the exit bar sticks or fails to release, mention that first and request <a href="@ROOT@panic-bar-repair/">panic bar service</a>.'))
  if c=='Fort Worth' and n=='Car key replacement':
   title='Car Key Replacement in Fort Worth, TX | Lost Keys & Fobs'
   body+=article('Left your car keys on a Trinity Metro bus or train?',
    'Check the <a href="https://ridetrinitymetro.org/wp-content/uploads/2026/10/Rider-Guidelines-October-2026.pdf">Trinity Metro lost and found instructions (PDF)</a>. The agency says recovered items are usually available the next business day. Ask about your keys before making a trip to collect them.</p><p>If you need to drive sooner, give us the station and parking entrance where the car is parked, even if you’re calling from a different stop. Check when you can meet the technician with ID and proof of ownership. If a spare is on its way, ask whether it makes sense to wait for it.')
   faq.insert(0,('Does the replacement price include a key that starts the engine?',
    'Ask for the total for a tested, working key. A cut blade may open the door while the car still needs a programmed <a href="@ROOT@transponder-keys/">transponder chip</a>. For a push-button start, ask whether the price covers the remote, <a href="@ROOT@key-fob-programming/">pairing it with the car</a> and cutting the emergency blade.'))
  if c=='Denton' and n=='Car key replacement':
   title='Car Key Replacement in Denton, TX | Lost Keys & Fobs'
   intro='Lost your car key in Denton, TX? Get a mobile quote for vehicle entry, a cut key or replacement fob, and programming. Check availability before towing.'
   body=body.replace('A new key alone can leave you stranded.', 'A new key alone can leave you stranded. <a href="@ROOT@chevy-traverse-key-replacement/">See how to check a Traverse remote warning.</a>')
   choices=article('Which car key service should I ask for?',
    '<strong>Every key is missing.</strong> Tell us whether the car is locked and give us the year, make, model and ignition type. Ask if the quote includes entry, cutting an emergency blade if needed, programming and testing the key so you can drive away.</p><p>'
    '<strong>The car still starts with a spare.</strong> If the damaged key has a broken case or buttons, check <a href="@ROOT@car-key-repair/">repair options</a>. If you have a replacement remote, check <a href="@ROOT@key-fob-programming-denton-tx/">Denton fob compatibility and programming</a> before buying another one.')
   transit=article('Left your car keys on a DCTA bus or A-train?',
    'Check <a href="https://www.dcta.net/passenger-resources/lost-and-found">DCTA Lost and Found</a> before ordering a key. Have a description of the key and keychain ready. If you need a replacement before the keys turn up, tell us where the car is actually parked and whether someone can meet the technician there with ID and proof of ownership.')
   body=body.replace('<section class="visit">',choices+transit+'<section class="visit">')
   faq.append(('What if I find the missing key after getting a replacement?',
    'Ask during the visit whether the old key can still start the car. If it was removed from the vehicle’s registered keys, it may need to be programmed again. A matching metal blade may still open a mechanical door lock.'))
  if c=='Denton' and n=='Key fob programming':
   title='Key Fob Programming in Denton, TX | Spare & Replacement'
   intro='Need a replacement key fob in Denton, TX? Call with your vehicle and remote details to check compatibility, on-site programming and what the quote covers.'
   body=body.replace('<section class="visit">', article('Does my fob need programming, repair or replacement?',
    '<strong>The spare works and the main fob does not.</strong> Describe exactly what fails. A cracked case or damaged buttons may be a <a href="@ROOT@car-key-repair/">repair</a>. If a replacement fob is already in hand, ask us to check it against the vehicle before booking.</p><p>'
    '<strong>The buttons work but the car will not start.</strong> Tell us what the dash says and whether the spare starts the engine. Ask for a diagnosis before ordering a remote.</p><p>'
    '<strong>No working key remains.</strong> Ask about <a href="@ROOT@car-key-replacement-denton-tx/">lost car key replacement in Denton</a>. Say whether you also need the car opened or a backup blade cut.')+'<section class="visit">')
   faq.append(('Can I keep using my other remotes after the appointment?',
    'Bring the keys and remotes you want to keep using. Ask which must be present for your vehicle, then test each one separately for door buttons and engine start before the appointment ends.'))
  if c=='El Paso' and n=='Key fob programming':
   title='Key fob programming in El Paso, TX | Replacement Fobs'
   intro='Need key fob programming in El Paso, TX? Call ahead for a spare or replacement fob. Confirm vehicle compatibility, the full quote and a Mountain Time visit.'
   quote=article('What should a replacement fob quote include?',
    'Ask for a total that lists the visit, the remote, programming and cutting the backup blade if your fob has one. If you already bought a remote, have its part number, whether it is new or used, and your vehicle’s year, make, model and ignition type ready. Ask what the visit would cost if the remote turns out to be incompatible, and keep the seller’s return policy handy.</p><p>'
    'If the vehicle still starts with a spare and the old fob has a cracked case or worn buttons, check <a href="@ROOT@car-key-repair/">key fob repair</a>. If every key is missing, ask for <a href="@ROOT@car-key-replacement-el-paso-tx/">lost car key replacement in El Paso</a> and say whether the vehicle also needs to be opened.')
   airport=article('Is your vehicle parked at El Paso International Airport?',
    'For a missing fob, check the airport’s <a href="https://www.elpasointernationalairport.com/contact/contact-information">Lost and Found contact</a>. If you need a replacement, confirm where the car is parked using the <a href="https://www.elpasointernationalairport.com/parking-and-transportation/parking/parking-overview">airport parking guide</a>. Give dispatch the lot name and row and check with parking staff about technician access before booking a regional visit.')
   body=body.replace('<section class="visit">',quote+airport+'<section class="visit">')
  if n=='Key fob programming':
   body+=vehicles.references([vehicles.ford,vehicles.chevy],links)
  if n=='Automotive locksmith':
   body+=vehicles.references([vehicles.repair],links)
  page(destination(n,c),title,heading,intro,body,faq,area=c,kind=n)
vehicles.publish(page,answer,article,links)
(T/'pages.json').write_text(json.dumps(P,ensure_ascii=False,indent=1))
for k,v in P.items():
 root='../' if k else './'
 folder=D/k
 folder.mkdir(exist_ok=True,parents=True)
 body=(header+'<main>'+v['body']+'</main>'+footer).replace('@ROOT@',root).replace('@ASSET@',root)
 (folder/'index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(v['title'])}</title><meta name="description" content="{html.escape(html.unescape(v['description']),quote=True)}"><link rel="stylesheet" href="{root}style.css"></head><body>{body}</body></html>''')
for name in ['style.css','van.svg']+[key+'.jpg' for key in photos]:(D/name).write_bytes((T/name).read_bytes())
(D/'.nojekyll').touch()
with open('TX-Keywords.csv','w') as f:
 out=csv.writer(f);out.writerow(['Query','Target path','Basis'])
 seen=set()
 for term,k in [('locksmith',''),('mobile locksmith',''),('locksmith near me',''),('mobile locksmith near me',''),('car locksmith near me','automotive-locksmith'),('car key replacement near me','car-key-replacement'),('key duplication near me','key-duplication'),('locked out of house','house-lockout'),('locked out of car','car-lockout'),('key fob replacement','key-fob-programming'),('rekey locks','lock-rekeying')]:
  out.writerow([term,'/'+k,'Published seed' if term not in ['locksmith','mobile locksmith'] else 'Core term']);seen.add(term)
 def add(t,k):
  if t.lower() not in seen:out.writerow([t.lower(),'/'+k+'/','Suggested variation']);seen.add(t.lower())
 for c,*_ in C:
  for t in ['locksmith '+c,c+' locksmith','locksmith in '+c+' TX','mobile locksmith '+c,'local locksmith '+c,'locksmith near me '+c]:add(t,city(c))
 for n,*_,w in S:
  for t in [n]+w.split(','):
   for suffix in ['',' near me',' Texas']:add(t+suffix,slug(n))
   for c,*_ in C:add(t+' '+c+' TX',destination(n,c) if n in cases.get(c,{}) else slug(n))
 for k,terms in vehicles.topics.items():
  for term in terms:add(term,k)
print(len(P),len(seen))
