import urllib.request
import urllib.parse
import os
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

icons = ['layout-dashboard', 'heart-pulse', 'apple', 'book-open', 'brain-circuit', 'history', 'bar-chart-3', 'settings', 'help-circle', 'info', 'user', 'log-out']
css = ''

for i, icon in enumerate(icons):
    url = f'https://unpkg.com/lucide-static@0.330.0/icons/{icon}.svg'
    try:
        response = urllib.request.urlopen(url, context=ctx)
        svg = response.read().decode('utf-8')
    except Exception as e:
        print(f"Failed to fetch {icon}: {e}")
        continue
    
    svg = svg.replace('\n', '').replace('\r', '').replace('width="24"', 'width="22"').replace('height="24"', 'height="22"')
    
    svg_normal = svg.replace('stroke="currentColor"', 'stroke="%23D6E4FF"')
    svg_hover = svg.replace('stroke="currentColor"', 'stroke="%23FFFFFF"')
    svg_active = svg.replace('stroke="currentColor"', 'stroke="%2322D3EE"')
    
    css += f"[data-testid=\"stRadio\"] div[role=\"radiogroup\"] > div:nth-child({i+1}) label::before {{ background-image: url('data:image/svg+xml;utf8,{urllib.parse.quote(svg_normal)}') !important; }}\n"
    css += f"[data-testid=\"stRadio\"] div[role=\"radiogroup\"] > div:nth-child({i+1}) label:hover::before {{ background-image: url('data:image/svg+xml;utf8,{urllib.parse.quote(svg_hover)}') !important; }}\n"
    css += f"[data-testid=\"stRadio\"] div[role=\"radiogroup\"] > div:nth-child({i+1}) label:has(input:checked)::before {{ background-image: url('data:image/svg+xml;utf8,{urllib.parse.quote(svg_active)}') !important; }}\n"

with open('d:/AI_BISMILLAH_FIX/AnatomyVisionAI/styles/icons_base64.css', 'w', encoding='utf8') as f:
    f.write(css)
print("CSS generated!")
