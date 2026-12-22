"""Service pages for distinct vehicle and repair questions."""
from jobs import image

chevy = 'chevy-traverse-key-replacement'
ford = 'ford-mustang-key-fob-replacement'
repair = 'car-key-repair'
topics = {
 chevy: ('Chevy Traverse key replacement', 'Chevrolet Traverse key fob replacement',
         '2020 Chevy Traverse no remote detected', 'lost Chevy Traverse key'),
 ford: ('Ford Mustang key fob replacement', 'Ford Mustang key programming',
        'Mustang spare key', 'lost Ford Mustang key fob'),
 repair: ('Car key repair', 'car key repair near me', 'broken car key repair',
          'key fob repair or replacement', 'car key buttons not working'),
}

def references(keys, links):
 return links('Help with your key', [(k,topics[k][0]) for k in keys])

def publish(page,answer,article,links):
 page(chevy,'Chevy Traverse Key Replacement & Fob Programming',
  'Chevy Traverse key replacement',
  'Lost your only Traverse key or seeing “No Remote Detected”? Call with the year, start type and location to check mobile key cutting and fob programming.',
  answer('Does “No Remote Detected” mean I need a new Traverse key?',
   'A weak fob battery can trigger that message. If a spare starts the vehicle, keep it available and bring both remotes to the appointment. If the dashboard is dark and neither remote works, mention the vehicle battery when you call. If the key is missing altogether, request a replacement that starts the engine.')+
  article('What happened on a 2020 Traverse call in Denton',
   'The driver still had the key, but it had stopped working. Our technician made a new key and jump-started the Traverse because the vehicle battery was also dead. A replacement remote alone would have left the driver with a second problem.</p><p>When you call for <a href="@ROOT@car-key-replacement-denton-tx/">car key replacement in Denton</a>, tell us whether the dashboard lights up, what the display says and whether another fob works. That helps us plan for both issues.')+
  article('Where is the backup pocket on a 2020 Traverse?',
   'Chevrolet places the transmitter pocket inside the center console storage area under the armrest. If you still have your paired remote, the <a href="https://www.chevrolet.com/ownercenter/content/dam/gmownercenter/gmna/dynamic/manuals/2020/chevrolet/traverse/2020-chevrolet-traverse-owners-manual.pdf#page=15">2020 Traverse owner’s manual, page 14</a> explains how to use it when the remote battery is weak. If that works, check the fob battery before buying another remote. For other years, check the manual that matches your vehicle.')+
  article('What affects the quote?',
   'A spare with a working fob and a replacement when every key is missing can require different work. Tell us if your remote operates a power liftgate or remote start. Confirm the cost of the visit, vehicle entry if locked, the matching remote, the cut emergency blade and programming. Have ID and proof you can authorize the work ready.')+
  links('More help for Traverse drivers',[('key-fob-programming','Key fob programming'),(repair,'Trouble with a damaged remote'),('car-key-replacement','Lost car keys in Texas')]),
  [('What if my Traverse uses a key that turns in the ignition?', 'Tell us whether the blade turns and whether a security light stays on. A worn blade, a broken head and a transponder that the vehicle cannot recognize call for different checks. Keep the original pieces if you have them.'),
   ('How can I check a new liftgate remote?', 'Keep your old fob away from the vehicle. With clearance around the liftgate, check each equipped function on the new remote, then confirm the vehicle recognizes it for starting and the mechanical blade fits the door.')],
  kind='Chevrolet Traverse key replacement')

 first=answer('Can I get a spare Mustang key if I only have one fob?',
  'Call while you still have the working key. Tell us the model year, whether the car has a start button and how many keys actually start it. We can check mobile programming support and the matching remote before you order a part. Bring every key you want to keep using.')
 first=first.replace('<div class="article">','<div class="with-photo"><div class="article">').replace('</section>',f'<figure>{image("mustang-fob")}<figcaption>Ford Mustang remote and programming tablet on a TX Lock &amp; Key service call.</figcaption></figure></div></section>')
 page(ford,'Ford Mustang Key Fob Replacement & Programming',
  'Ford Mustang key fob replacement',
  'Need a spare Mustang remote, a new key after losing the last one or a backup blade? Call to check the right part and mobile programming for your model year.',
  first+
  article('Bought a used Mustang with only one key?',
   'Check whether the car starts, whether the driver’s door unlocks with the removable blade and whether the display mentions MyKey. Those are three separate checks. An electronic remote can work even if the emergency blade is missing or was never cut for your door.</p><p>On a 2021 Mustang, the MyKey information screen can show how many administrator keys and MyKeys the vehicle recognizes. If the only key you received has restrictions, mention that before booking a spare. See Ford’s <a href="https://www.fordservicecontent.com/Ford_Content/Catalog/owner_information/2021-Ford-Mustang-Owners-Manual-version-1_om_EN-US_11_2020.pdf">2021 Mustang owner’s manual</a> under “Checking MyKey System Status.”')+
  article('When the last Mustang key is missing',
   'Tell dispatch if the vehicle is locked or if the remote was stolen. Ask whether a missing electronic key can be removed from the authorized set on your model. A previously cut blade may still open the door. Have photo ID and proof of ownership available, and confirm whether the car needs to go to a dealer before arranging a tow.')+
  article('What affects the quote?',
   'Specify coupe, convertible or Mustang Mach-E. Identify the ignition type and factory options, including remote start. Ask if the price includes the remote, blade, cutting, programming, travel and any required entry. If you already bought a remote, verify the part number and the fee if it cannot be paired.')+
  links('Mustang key services',[('key-fob-programming-dallas-tx','Key fob programming in Dallas'),('key-fob-programming-denton-tx','Key fob programming in Denton'),('key-fob-programming-el-paso-tx','Schedule programming in El Paso'),('key-fob-programming','Remote programming in Texas'),('car-key-cutting','Replacement key blades')]),
  [('Can I just get the emergency blade cut?', 'Ask for a blade-only quote if the remote already unlocks and starts the car. Check that the new blade fits the driver’s door before storing it inside the remote.'),
   ('Should I replace the fob if only the trunk button failed?', 'First compare a second remote in the same conditions. If both remotes fail only at the trunk, mention whether the interior release works. The problem could be on the vehicle side.')],
  kind='Ford Mustang key fob replacement')

 page(repair,'Car Key Repair or Replacement? Broken Keys & Remotes',
  'Car key repair or replacement?',
  'A cracked key, a stuck blade and a silent remote need different fixes. Call a mobile locksmith to check repair options before buying a complete replacement.',
  answer('Can a locksmith fix a broken car key?',
   'Sometimes. A damaged case may be replaceable if the original electronics still work. A blade snapped in the ignition may need extraction and a fresh cut. If the key is intact and the car no longer recognizes it, compare a spare before paying for another remote.')+
  article('The case cracked, but the car still starts',
   'Keep the shell, buttons, circuit board and any loose components together. Some keys have a small separate chip that the vehicle needs to start. Tell the locksmith whether you still have both halves. Ask if a compatible housing can take the original parts and whether the blade can be reused.</p><p>If you already swapped the case and now the car will not start, bring the old housing too. A missing component changes the work even if every button still responds.')+
  article('The blade snapped or the key won’t turn',
   'If part of the blade is still inside, avoid forcing another key into the opening. Ask for <a href="@ROOT@broken-key-extraction/">broken key extraction</a> and confirm whether a new blade can be cut during the same visit. If two intact keys catch in the same ignition, ask for an <a href="@ROOT@ignition-repair/">ignition assessment</a> before buying another copy.')+
  article('The buttons stopped responding',
   'Try the spare from the same spot. If a single button has failed on one remote, describe which one. If the range gradually became shorter, check the battery instructions for your model. If neither remote works and the vehicle has no interior lights, mention that before requesting programming.')+
  article('What affects the quote?',
   'Ask for separate totals for the least extensive repair that restores the failed function and for a complete replacement. Compare travel, extraction, cutting, parts and programming. Check whether the proposed repair keeps your original chip and what is due if a damaged board cannot be reused.')+
  links('Choose your next step',[('car-key-cutting','Replace a worn blade'),('key-fob-programming','Check a replacement remote'),('car-key-replacement','Replace a missing key'),(chevy,'Traverse remote warnings'),(ford,'Mustang key fob options')]),
  [('Should I bring a key that got wet?', 'Yes. Tell us about the exposure and which functions failed. Ask whether the technician can assess the remote or whether replacement is the practical option.'),
   ('What if I need help where my car is parked?', 'Give your city, vehicle year, make, model and ignition type. Ask dispatch to confirm coverage, parts and the trip charge. Have ID and proof of ownership ready.')],
  kind='Car key repair assessment')
