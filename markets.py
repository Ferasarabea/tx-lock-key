"""Editorial content for local services. Each record is a distinct customer question."""
from html import escape

from local_services import specialties, briefs
markets = ('Denton', 'Dallas', 'El Paso', *briefs)
# Keys refer to service names in the main service catalog.
plans = {
 'Car key replacement': (
  'Lost keys', 'Your year, make, model and ignition type', 'Any working spare, or confirmation that every key is missing',
  'ID and proof of ownership or authorization',
  'Ask for a total covering the trip, entry if needed, the key or remote, cutting and programming. A spare and an all-keys-lost job can require different equipment.',
  'Try the new key in the door and start the vehicle. Test every remote you plan to keep, including the old spare.',
  ('Key fob programming','Car lockout')),
 'Car lockout': (
  'Car unlock', 'The parking spot, vehicle color, make and model', 'Whether the keys are in the cabin, trunk or missing',
  'Your ID and where you keep your registration',
  'Confirm the trip fee, entry charge and any after-hours or garage costs. Ask whether the estimate covers the trunk if the cabin release is disabled.',
  'Locate the key before closing the door. Try the handles, key and remote while you still have a way back in.',
  ('Car key replacement','Emergency locksmith')),
 'Automotive locksmith': (
  'Car locksmith', 'Year, make, model and turn-key or push-button start', 'Dash messages and which keys still work',
  'Proof you can authorize work on the car',
  'Separate the diagnosis from the repair. Ask what you would owe for the visit if the issue turns out to need a mechanic or dealer.',
  'With the vehicle safely parked, check the functions that failed. Try your spare too. Ask which parts were replaced and keep the receipt.',
  ('Car key replacement','Key fob programming','Car lockout')),
 'Key fob programming': (
  'Remote pairing', 'Vehicle year, make, model and trim', 'All remotes you want to keep working',
  'ID, proof of ownership and any replacement part number',
  'Ask for separate prices for the remote, pairing, emergency blade and travel. Confirm the charge for an incompatible customer-supplied fob before scheduling.',
  'Test each remote separately with the others away from the car. Check lock, unlock, starting and any equipped trunk or liftgate button.',
  ('Car key replacement','Automotive locksmith')),
 'Emergency locksmith': (
  'Urgent help', 'A safe meeting point and callback number', 'What is locked, damaged or missing',
  'Who has authority to approve entry or repairs',
  'Ask for the earliest available arrival window, trip charge, after-hours rate and entry cost. Get a new total before authorizing replacement hardware.',
  'If the lock was damaged, confirm the door closes, latches and opens from inside. Ask what still needs repair before relying on it.',
  ('Car lockout','Residential locksmith','Commercial locksmith')),
 'Residential locksmith': (
  'Home locks', 'House, apartment or rental and which entrance', 'Whether the door opens, closes and locks',
  'ID and owner or management approval as needed',
  'Describe each lock separately. Ask for the trip charge, labor, parts and copies. A door alignment issue may call for a different repair than a damaged cylinder.',
  'Try locking with the door open first and then closed. Make sure everyone who needs access has a working key or their own approved code.',
  ('Lock rekeying','Emergency locksmith')),
 'Commercial locksmith': (
  'Business access', 'The approving manager and on-site contact', 'Door locations, hardware types and affected shifts',
  'Building access rules and any existing master key restrictions',
  'Request line items for travel, labor by opening, cylinders, hardware, key copies and work outside operating hours. Ask which building systems are excluded.',
  'Walk each affected opening with the manager. Test authorized keys, verify latching and exit operation, then record who received the copies.',
  ('Lock rekeying','Emergency locksmith')),
 'Lock rekeying': (
  'Change keys', 'Number of keyed cylinders, including side doors', 'Which keys should open which doors',
  'Permission to make changes and the number of new copies',
  'Count keyholes, not just doors. A keyed knob plus a keyed deadbolt can mean two cylinders. Ask for the trip fee, cost per cylinder, copies and any incompatible parts.',
  'With an alternate way in, test each new key at every assigned lock. If you have an old key, confirm that it no longer operates the changed cylinders.',
  ('Residential locksmith','Commercial locksmith')),
}

# Intro, direct answer, local scenario, follow-up. Named field notes represent actual jobs.
cases = {
'Denton': {
'Car key replacement': (
 'Lost your only car key in Denton? Call to check mobile cutting, chip programming and replacement fobs at your vehicle.',
 'Can you make a new car key without the original?',
 'For many vehicles, yes. We first check the model year, ignition and available key stock. If the car is locked, request entry and replacement together. A blade may unlock the door while a programmed chip is still needed to start the engine.',
 'A Denton call • 2020 Chevrolet Traverse',
 'A driver’s key stopped working. We made a replacement key and also had to jump-start the vehicle because its battery was dead. If the dash stays dark or the lights are weak, tell us when you call. A new key alone can leave you stranded.',
 'What if I lost my keys between UNT and the Square?',
 'Start with the location of the parked vehicle. Give the lot number or nearest business and check whether a roommate can bring a spare. If so, ask for a spare-key quote instead of an all-keys-lost visit.'),
'Car lockout': (
 'Keys locked in a car near UNT, TWU or the Denton Square? Call with the lot and vehicle details to check mobile car unlock availability.',
 'How do I request an unlock if the keys are in the trunk?',
 'Tell us whether the back seats fold from the cabin and if the trunk release normally works without the key. On some cars, opening the driver’s door alone leaves the trunk locked. We can check the vehicle before quoting the work.',
 'Finding your car on campus',
 'A university street address can point to the administration building. Use the lot sign, nearest driveway and a visible landmark. For a game or graduation, mention any closed entrance so the technician can plan a permitted approach.',
 'My student ID and wallet are in the car. Can I still call?',
 'Yes. Explain which documents are inside and ask what alternate verification is acceptable. If the car belongs to a parent, have them available by phone.'),
'Automotive locksmith': (
 'Car key stuck, broken or no longer turning in Denton? Get help deciding whether to request key cutting, extraction or ignition service.',
 'My key opens the door but will not turn in the ignition. What should I book?',
 'Ask for an ignition and key assessment. A worn blade and a binding ignition can feel alike. Stop if the key starts bending. Tell us whether a spare worked recently and whether a piece broke off inside.',
 'A broken key near the Square',
 'If you are parked off Hickory or Oak, give the nearest intersection and side of the street. Keep both pieces for inspection. Ask whether the technician can both remove the fragment and cut a working replacement during the visit.',
 'Can I get a spare before driving home for the semester?',
 'Call while the working key and vehicle are together in Denton. Tell us whether the spare needs to start the engine, operate remote buttons or simply unlock the door.'),
'Key fob programming': (
 'Need a spare remote in Denton or getting a key-not-detected warning? Check fob compatibility and mobile programming before buying a replacement.',
 'Will a fob I bought online work with my car?',
 'Matching buttons are a poor test of compatibility. Compare the part number or FCC ID with the working remote where available. A used remote may be locked to another vehicle. Ask us to check the details before opening a nonreturnable package.',
 'Two drivers sharing a car at TWU',
 'If one driver takes the working fob to class, the appointment may have to wait. Arrange a time when the car and both drivers’ remotes can be in the same lot. Mention if either remote starts the car but fails to unlock it.',
 'Does replacing a fob battery mean it needs programming?',
 'Often the remote keeps its pairing. If only one fob stopped responding, mention any battery change and whether the spare still works so we can narrow down the problem.'),
'Emergency locksmith': (
 'Locked out or unable to secure a door in Denton? Our phone line is open 24/7. Call for current technician availability and after-hours charges.',
 'Who should I call first during a lockout?',
 'If anyone is in immediate danger, including a child trapped in a vehicle, call 911 first. For a routine lockout, move somewhere safe. If you live in campus housing, contact the residence desk about authorized entry.',
 'Keys gone after an evening on the Square',
 'Separate the immediate problem from lost access. If you can get a ride home but your keys and ID disappeared together, ask about securing the home first. If your vehicle also needs a key, give its location separately.',
 'Can you help after an attempted break-in?',
 'Wait until it is safe and police have released the scene. Describe whether the door shuts and if the frame is split. A locksmith may be able to secure the lock while frame damage needs a separate contractor.'),
'Residential locksmith': (
 'Locked out of a Denton apartment or dealing with a sticky front door? Call about authorized entry, deadbolt repair or new home locks.',
 'My thumb latch sticks even when the door is open. Do I need a new lock?',
 'If the inside handle retracts the latch normally but the outside thumbpiece sticks, describe that difference. It helps the technician check the handle mechanism and latch before you pay for a complete entry set.',
 'Moving into a rental near UNT',
 'For a shared house, distinguish the exterior door from individual bedroom locks. Ask the landlord which hardware must stay in place and whether maintenance has a master key. Arrange written approval before scheduling changes.',
 'Can I keep the same key after a handle repair?',
 'Possibly. Ask whether the existing cylinder is sound and fits the replacement hardware. If a previous tenant still has a copy, request a separate rekey estimate.'),
'Commercial locksmith': (
 'Denton storefront or office door will not lock? Plan entry, hardware repairs and key changes around staff access and opening hours.',
 'Can you help when the front door locks only if we lift it?',
 'Describe the dragging door before requesting a new cylinder. A sagging door or misaligned strike can keep the bolt from seating. Ask for an assessment of the whole opening, including whether a door specialist is needed.',
 'Opening a shop on the Denton Square',
 'Identify the customer entrance by storefront name and arrange access to any rear delivery door with the landlord. A neighboring suite may share that entrance. List which doors your lease permits you to change before ordering a matching set.',
 'Can my opening manager approve the visit?',
 'Confirm who can authorize labor, the spending limit and who may receive new keys. If the lease reserves the cylinders to the landlord, arrange their approval first.'),
'Lock rekeying': (
 'Moving into a Denton home or turning over a rental? Keep compatible locks, retire old keys and plan copies for the next occupants.',
 'How many locks should I count for a rental turnover?',
 'Walk the exterior, including the garage-to-house door. Count each keyed lock and mark any shared entry separately. Three doors with a keyed knob and deadbolt on each could mean six cylinders even if one key opens them all.',
 'Staggered move-outs near campus',
 'When roommates leave on different dates, agree on the handover time with management and the remaining occupants. Prepare a copy list before service so an authorized resident returning from class still has access.',
 'Will one key work for the whole house?',
 'Only if the cylinders accept compatible keys and the access plan allows it. A different brand on a later addition may require a cylinder change. Ask for that cost separately.'),
},
'Dallas': {
'Car key replacement': (
 'Lost your key in a Dallas garage or need a spare for a work truck? Check on-site car key replacement, cutting and programming before arranging a tow.',
 'Can you replace my key in a downtown Dallas parking garage?',
 'It depends on vehicle support and garage access. Tell us whether you have a turn-key ignition or a start button, and whether any key still starts the car. We can check parts and discuss access before you pay for a tow.',
 'When the van cannot reach your floor',
 'Look for the posted height clearance and the street name over the entrance. Ask the attendant whether a technician may carry equipment to the car. Confirm that the planned work can be done there before booking, especially below ground with limited cell service.',
 'Do all Ford F-150 keys cost the same?',
 'No. A basic blade, a chip key with buttons and a proximity remote require different parts. Give the year, start type and whether you need a second working key for another driver.'),
'Car lockout': (
 'Locked your keys in the car in Dallas? Call for mobile vehicle entry in a garage, at work or in a parking lot. Check the arrival window and fee.',
 'Do I need a new key if I can see mine on the seat?',
 'Usually an unlock is enough if your working key is in the cabin. Mention a running engine, broken door handle or a pet inside right away. Call 911 first if anyone is in immediate danger.',
 'Finding a car in Deep Ellum after dark',
 'Several lots can face the same block. Give the lot operator or sign number, closest cross street and vehicle color. If a gate requires a ticket, check with the attendant about entry and exit fees. Wait somewhere safe where you can answer a call.',
 'Can you unlock a rental at Dallas Love Field?',
 'Contact the rental company first. It may have roadside coverage or require its own vendor. Confirm authorization, the exact parking area and whether outside service is permitted there.'),
'Automotive locksmith': (
 'Dallas car locksmith help for lost keys, broken blades, ignition trouble and remotes. Describe what still works so we can match the visit to your car.',
 'Should I call an auto locksmith or a mechanic for a no-start?',
 'If a spare starts the engine or the display says the key is missing, ask about a key assessment. If both keys fail and the dashboard is dark, tell us about the power loss first. A vehicle electrical issue may require roadside or mechanic service.',
 'When a Dallas fleet van is off the road',
 'Use the fleet unit number to identify the exact van at the yard. Check whether someone has a spare at the office and arrange for a supervisor to authorize the work. If a tool compartment has its own key, flag that as a separate lock.',
 'Can you copy the key if the blade is badly worn?',
 'A direct copy can repeat the wear. Ask whether an original-specification cut is available for your vehicle and which ownership documents the technician needs.'),
'Key fob programming': (
 'Dallas key fob programming for spare remotes, push-button starts and lost smart keys. Check the part number and what is included in your quote.',
 'Can you stop a missing smart key from starting my vehicle?',
 'On supported vehicles, a technician may be able to remove a missing remote from the authorized set. Ask specifically about erasure when booking. Adding a spare alone may leave the missing fob active, and its metal blade may still fit the door.',
 'When a valet key goes missing in Uptown',
 'Find out whether the entire fob, just the removable blade or a valet key is missing. Check for a spare at home. Bring every remaining remote to a permitted parking spot so the technician can account for the keys you want to keep.',
 'Can you program a fob with extra remote-start buttons?',
 'A button on the shell does not add equipment to the vehicle. Ask about factory features and tell us if a separate aftermarket remote starter is fitted.'),
'Emergency locksmith': (
 'Need urgent lock service in Dallas? Call our 24/7 line about a lockout, stolen keys or a door that will not secure. Confirm dispatch before waiting.',
 'Can you get me in and secure the door on the same visit?',
 'Often these are two separate tasks. Describe the damage and whether the door still lines up with the frame. Ask what can be secured now and which replacement parts might require a return visit. Call 911 first for an active threat.',
 'After-hours entry at a Dallas high-rise',
 'Ask the concierge or security desk about approved vendors and freight elevator hours. Give dispatch the visitor entrance and a number that works in the lobby. A unit lockout and a disabled building credential may require different people.',
 'What if the key broke inside the lock?',
 'Keep the remaining piece and avoid pushing the fragment farther in. Mention whether there is a separate locked deadbolt and if you have a spare for use after extraction.'),
'Residential locksmith': (
 'Need a Dallas home locksmith for a lockout, new deadbolt or keypad upgrade? Check door fit, building approval and backup key options.',
 'Can I replace a deadbolt with a keypad and keep the handle?',
 'Often you can if the deadbolt is separate and the new unit has enough clearance. Check for a one-piece handle set, trim close to the bolt and a tight storm door. Those details can change which keypad fits.',
 'Planning a keypad for an Uptown condo',
 'Confirm the association’s exterior finish rules and whether management requires a key override. Check how the door locks today. If you need to pull it toward you to turn the bolt, ask about alignment before installing a motorized lock.',
 'Can I give a dog walker temporary access?',
 'Some models support scheduled codes. Ask whether the feature works locally or needs a connected hub. Set the code yourself and test how to revoke it. Keep your administrator code private.'),
'Commercial locksmith': (
 'Need a commercial locksmith in Dallas? Call for office lockouts, suite rekeying or storefront lock repair. Get a quote by door before a tenant handover.',
 'Do we need to rekey the whole office when a key goes missing?',
 'Start with the doors the missing key can open. A suite key may affect just one cylinder. A master key can affect multiple tenants or floors. Have the building manager confirm the scope before requesting work.',
 'Handing over a North Dallas office suite',
 'For a <a href="@ROOT@commercial-rekeying/">tenant rekey</a>, walk the suite with the person approving the work. Mark each door as tenant-controlled or building-controlled. Ask which keys should stop working, who needs new copies and whether a <a href="@ROOT@master-key-systems/">building master key</a> must still open the door.</p><p>Report missing badges to the building separately. If a team is simply locked out and all keys are accounted for, ask about <a href="@ROOT@office-lockout/">office entry</a> before ordering a lock change.',
 'Can we keep the landlord’s master key working?',
 'Ask the system owner to identify the authorized provider and keying requirements. Restricted systems may need documentation or an approved supplier. Do not send key codes in an open message.'),
'Lock rekeying': (
 'Want old keys to stop working in Dallas? Get a rekey estimate for entry doors, rental properties or offices and check which locks can share one key.',
 'Should I rekey or replace my existing locks?',
 'Rekey if the hardware works smoothly and the concern is who holds a key. Replacement may make sense for a cracked housing, failing latch or an upgrade. A door that binds only when shut may need an alignment repair instead.',
 'Closing day in Oak Cliff',
 'Schedule the visit after possession transfers. Check side entries, detached garage doors and any keyed patio door. Keep the seller’s keys available for testing. Treat garage remotes, gate access and keypad codes as a separate handover list.',
 'Will a rekey reset the code on my keypad?',
 'No. Rekeying changes the mechanical cylinder. Remove prior user codes and transfer app ownership separately using the manufacturer’s instructions.'),
},
'El Paso': {
'Car key replacement': (
 'Need a replacement car key in El Paso before a trip? Call ahead for regional availability, key stock and a Mountain Time appointment.',
 'Can I arrange a replacement before my next drive out of El Paso?',
 'Call while the vehicle is still available for testing. Give the model year, ignition type and departure deadline. Ask whether the correct blank or smart key can be ready in time and whether you need to bring a working spare.',
 'A missed key at an East Side hotel',
 'Check whether a spare can be brought to you before booking an all-keys-lost service. Confirm that the hotel permits work in its lot and tell dispatch which entrance faces the car. If checkout comes first, arrange permission to leave the car there.',
 'What if the vehicle was purchased outside the US?',
 'Mention its original market before ordering parts. Remotes can look identical while using different electronics. Confirm support for the exact vehicle and the ownership documents needed.'),
'Car lockout': (
 'Keys locked inside a vehicle in El Paso? Call first to check regional availability, the car unlock fee and a realistic local arrival window.',
 'Can you reach a car inside a controlled parking area?',
 'Only where access is authorized. At Fort Bliss or another restricted site, ask your point of contact about visitor rules and approved providers. Confirm those requirements and technician availability before arranging a visit.',
 'An airport lot with more than one entrance',
 'At El Paso International Airport, note whether you used a terminal lot, an off-site operator or a rental return. Give the row and shuttle stop if posted. Ask parking staff about local lockout assistance and outside service access.',
 'What if a child is locked in the vehicle?',
 'Call 911 immediately and follow the dispatcher’s instructions. Do not wait for a regional appointment.'),
'Automotive locksmith': (
 'Plan mobile automotive locksmith service in El Paso for a worn key, lost remote or ignition problem. Call to check equipment and regional scheduling.',
 'The remote works but the metal key will not open my door. Which service fits?',
 'Ask for a blade and door-cylinder check. A remote can unlock electronically even if its backup blade was never cut for the car. Mention any previous door or ignition replacement so the technician can check for different keys.',
 'Before a long drive from the West Side',
 'Check the backup key while you still have the working remote. If you depend on a single smart key, ask about a complete spare including the blade. Give your nearest Mesa intersection and leave time for testing before departure.',
 'Can you help if the key snapped in a truck toolbox?',
 'Describe the toolbox brand and lock separately from the truck. Compartments often take a different key. Ask whether extraction and replacement are available for that hardware.'),
'Key fob programming': (
 'Book key fob programming in El Paso for a spare or replacement remote. Call ahead to confirm compatibility and a time before your travel date.',
 'Can you program a second push-to-start fob while I still have one?',
 'Many vehicles support a spare, but the number of working keys can change the procedure. Tell us if the car starts normally, the exact button layout and whether the emergency blade is already cut. Ask us to confirm the part before buying it.',
 'Coordinating two drivers across El Paso',
 'If one driver has the car on the East Side and the spare is on the West Side, arrange a single meeting point with both remotes present. Confirm the appointment in Mountain Time, especially when another person books from Central Texas.',
 'How do I tell pairing trouble from a dead remote?',
 'Compare the spare and note whether the doors, start button or both fail. If the dashboard shows a warning, write down its exact wording. That helps distinguish a remote problem from a vehicle issue.'),
'Emergency locksmith': (
 'Locked out in El Paso or unable to secure a damaged door? Call the 24/7 line to check regional coverage and the earliest available appointment.',
 'Is an El Paso technician available right now?',
 'Call with your ZIP code and nearest major intersection for a live availability check. Regional visits require confirmation. If there is immediate danger, call 911. If you cannot wait safely, seek available local help right away.',
 'A Lower Valley door that will not latch',
 'Let dispatch know whether you can enter and whether the property can be secured. If the door or frame is visibly damaged, explain which part is loose. Ask if temporary securing is possible and who can handle any frame repair.',
 'Can someone else meet the technician for me?',
 'Arrange authorization in advance. Give the name and role of the person meeting the technician and confirm which documents are acceptable before anyone travels.'),
'Residential locksmith': (
 'Arrange home lock service in El Paso for a sticking deadbolt, new hardware or a house lockout. Call ahead for regional scheduling and a quote.',
 'Why does the deadbolt stick only when the door is closed?',
 'If the bolt moves easily with the door open, it may be rubbing against the strike or frame. Mention whether lifting or pulling the door changes the symptom. Ask for a fit check before replacing a working cylinder.',
 'Two locks at a Northeast El Paso entrance',
 'A metal security door in front of the main door can leave little room for new handles. Describe both locks, the gap between the doors and which one is causing trouble. If only the outer door is locked, say so when arranging entry.',
 'Can both doors use the same key?',
 'It depends on the cylinders and available hardware. Ask if they accept the same key type and whether either door has special exit requirements before buying matching locks.'),
'Commercial locksmith': (
 'Plan commercial locksmith work in El Paso for storefronts, warehouses and office suites. Call ahead about site access, hardware and shift changes.',
 'How do we change contractor access without interrupting a shift?',
 'List which exterior, stockroom and office doors each contractor can open. Ask your manager to choose a handover window and an authorized key recipient for each shift. Coordinate electronic badge changes with the system administrator.',
 'Coordinating a warehouse near the I-10 corridor',
 'Use the visitor gate address rather than the freight entrance. Check vendor sign-in and escort requirements. If a dock office and the main building have separate key systems, request separate estimates so one approval does not delay the other.',
 'Can we schedule with a head office in another time zone?',
 'Yes. Confirm regional availability first, then write the El Paso date and Mountain Time on the work order. Include a local person who can authorize scope changes during the visit.'),
'Lock rekeying': (
 'Schedule lock rekeying in El Paso after a move or tenant change. Call ahead with your door count and how many sets of keys you need.',
 'Can I arrange a rekey from out of town?',
 'Ask which documents establish your authority and who must be present with ID. Confirm how the technician will enter, who will test the work and who can accept keys. Schedule only after you have possession or approval.',
 'An El Paso handover with a property manager',
 'For a West Side rental, separate the gate, security door and main deadbolt on your list. Mark any lock shared with another unit. Agree on the Mountain Time handover and have the manager account for every new copy before the next arrival.',
 'What if a previous occupant took every key?',
 'Tell us whether the property is accessible through another authorized entrance. Entry and working on a cylinder without its current key may change the estimate.'),
}}

plans.update(specialties)
cases.update(briefs)

def destination(name,city):
 return (name+' '+city+' TX').lower().replace(' ','-')

def render(city,name,answer,links,article,slug,city_slug):
 from jobs import image,photos
 intro,q,a,heading,note,q2,a2=cases[city][name]
 label,*items,price,test,related=plans[name]
 direct=answer(q,a)
 job=next((key for key,photo in photos.items() if photo[-1]==name),None)
 if name=='Lock rekeying': job='keypad-deadbolt'
 if job:
  direct=direct.replace('<div class="article">','<div class="with-photo"><div class="article">').replace('</section>',f'<figure>{image(job)}<figcaption>TX Lock &amp; Key · {photos[job][1]}</figcaption></figure></div></section>')
 if city=='Tyler':
  items.append('A confirmed East Texas appointment and travel fee')
  if name=='Car key replacement':
   items.append('Part number for a remote you bought, plus all working keys')
   price='Ask for the East Texas trip fee and a total for one key that starts the car. Check whether entry, a cut backup blade and programming are included. If you supply the fob, ask what you would owe if it cannot be paired.'
   test='Keep the original spare away from the car while you test the new fob. Check the door buttons and engine start, then repeat with the spare. Test the backup blade separately if supplied.'
 if city=='El Paso':
  items.append('A confirmed regional appointment in Mountain Time')
 if city=='Dallas' and name=='Commercial locksmith':
  items=['Property manager approval and vendor check-in instructions',
         'Suite doors, interior rooms and shared entrances listed separately',
         'Keys to retire, copies to issue and any master key requirements',
         'Handover time and the person who will test and sign for the keys']
  note+=('</p><h3>How should a corporate real estate team request a locksmith quote?</h3><p>'
         'Use one line per door. Record its location, what happens when you use it, the change you want and who should have access afterward. For a multi-site request, group the doors by address and ask for a trip charge per site. Keep key codes and badge numbers out of the request.</p><p>'
         '<strong>Work order template</strong><br>Site and suite ___ · Door ___<br>Current problem ___ · Requested work ___<br>Who needs access ___ · Copies needed ___<br>Approved work window ___ · On-site contact ___</p><p>'
         'For a downtown Dallas tower, confirm the vendor entrance, service elevator hours and whether management requires its own locksmith. A suite number alone may get the technician to the lobby without permission to reach your floor.</p><h3>Changing showroom keys at Dallas Market Center?</h3><p>'
         'Start with the <a href="https://www.dallasmarketcenter.com/become-an-exhibitor/onsite-resources/">Dallas Market Center exhibitor work order</a>. The center handles requests for showroom lock and key changes through that system. Check with Operations before arranging an outside visit.')
 checklist=''.join(f'<label><input type="checkbox"> <span>{escape(item)}</span></label>' for item in items)
 prep=f'''<section class="visit"><div><div class="eyebrow">{label} · {city}</div><h2>What affects the quote?</h2><p>{price}</p>
 <h3>Before the visit ends</h3><p>{test}</p></div>
 <fieldset><legend>Call checklist</legend>{checklist}<small>Check items as you go. Nothing is sent.</small></fieldset></section>'''
 related_links=[(destination(n,city),n+' in '+city) if n in cases[city] else (slug(n),n) for n in related]
 related_links.extend([(slug(name),name+' across Texas'),(city_slug(city),'All '+city+' locksmith services')])
 if name=='Commercial locksmith': related_links+= [('commercial-rekeying','Commercial rekeying'),('storefront-door-locks','Storefront door locks')]
 if name=='Emergency locksmith': related_links+=[('after-break-in-lock-repair','After break-in lock repair')]
 return intro,direct+article(heading,note)+prep+links('Related services',related_links),[(q2,a2)]
