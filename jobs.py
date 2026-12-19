"""Selected TX Lock & Key uploads from the business's own public Maps gallery."""
from pathlib import Path
from urllib.request import urlopen
from os import getenv

photos = {
 'mustang-fob': ('ALf8eb4Xg0qHAKstZuvYvnI7VMD0dzGWwGH3nVFsqejKNqtUXC-K9TDuUX931RSMeedrlvpVZVvVLQIjS--SbJOzpsCQI01Hpog8qa0ruwoZ8wy6tBUdRbWWfLFXOHyLJHYyyB068xtLQcRHfTLm',270,'Ford Mustang remote and programming tablet','Key fob programming'),
 'gmc-remotes': ('ALf8eb6G8NtGGccjc7K-xTNbUNENRus-Z72VCnNxpaY_CC4wdqrBS9-3CCtPbxw93sBrqQ2ewQ1WCAzJSF9dbwtQvAfClWHM-mscmN6fe91PQRmqQe7qZWJ5MXH4IJWH_AEj4vr8wU9xfVM8wB5w',271,'Pair of GMC remotes at the steering wheel','Car key replacement'),
 'keypad-deadbolt': ('ALf8eb75G9Q_ej0-UVmf5mpM05zixEz1Z7AHOAW7PyACi_Eho5O0t_c0NEZ_izvmitJ0vBcesI2dLrkbZNjyajglBdewnl3f-i1Dj4sX7ZcnR-8plwsA9O8ECNANx_Pl8ZY2TWLMPsRozcNx0qYH',269,'Keypad deadbolt with a backup key cylinder','Residential locksmith'),
 'ford-smart-key': ('ALf8eb4SHOWT0hV96RMYM4ulpHlDp26_MUiJQlKxU-YFCp_j5boWFb3sLgsW0OnTqKbfsUPVyupRxU-VCbQSAjHcUUb5qtnfyCYxTIvlekMeSwv5kk6KCoWTCvXY5hZt9gfjIvl0R7kuF8dj6krf',253,'Smart key beside a Ford SUV','Automotive locksmith'),
}
def source(key):
 token,height,*_=photos[key]
 return f'https://lh3.googleusercontent.com/gps-cs-s/{token}=w203-h{height}-k-no'

def image(key):
 _,height,alt,_=photos[key]
 return f'<img width="203" height="{height}" loading="lazy" decoding="async" referrerpolicy="no-referrer" src="{source(key)}" alt="{alt}">'

def production_photos(out):
 # Serve first-party copies. A gallery outage must not prevent a site release.
 replacements={}
 for key in photos:
  file=Path('tx-lock-key')/(key+'.jpg')
  if file.exists():
   data=file.read_bytes()
  elif getenv('GITHUB_ACTIONS')=='true':
   try:
    with urlopen(source(key),timeout=6) as resp:
     data=resp.read(500001)
     if not data.startswith(b'\xff\xd8\xff') or len(data)>500000:
      raise ValueError('Unexpected image format')
   except (OSError,ValueError) as exc:
    print('Using original gallery link for',key,exc)
    continue
  else:
   continue
  (out/file.name).write_bytes(data)
  replacements[source(key)]='/'+file.name
 return replacements
