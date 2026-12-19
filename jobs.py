"""TX Lock & Key LLC's own Maps gallery photos, checked December 19, 2026."""
photos = {
 'mustang-fob': (270, 'Ford Mustang remote and programming tablet', 'Key fob programming'),
 'gmc-remotes': (271, 'Pair of GMC remotes at the steering wheel', 'Car key replacement'),
 'keypad-deadbolt': (269, 'Keypad deadbolt with a backup key cylinder', 'Residential locksmith'),
 'ford-smart-key': (253, 'Smart key beside a Ford SUV', 'Automotive locksmith'),
}

def image(key):
 height,alt,_=photos[key]
 return f'<img width="203" height="{height}" loading="lazy" decoding="async" src="@ASSET@{key}.jpg" alt="{alt}">'
