# Builds a single self-contained HTML (fonts + images inlined) for sharing: python3 build.py out.html
import base64, re, sys
h = open('index.html', encoding='utf-8').read()
def uri(f):
    mt = 'font/ttf' if f.endswith('.ttf') else 'image/webp'
    return f'data:{mt};base64,' + base64.b64encode(open(f, 'rb').read()).decode()
h = re.sub(r'((?:fonts|img)/[\w-]+\.(?:ttf|webp))', lambda m: uri(m.group(1)), h)
open(sys.argv[1], 'w', encoding='utf-8').write(h)
