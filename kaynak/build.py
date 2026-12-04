"""kaynak/ içindeki dosyalardan sitenin tek dosyalık sürümünü (../index.html) üretir.

Kullanım:  python kaynak/build.py
- index.html : sayfa şablonu (HTML + CSS + JavaScript)
- akis.svg   : "Nasıl çalışır?" penceresindeki para/veri akışı şeması
- data.json  : uydu ölçümleri (Colab not defterinin çıktısı)
"""
from pathlib import Path

here = Path(__file__).resolve().parent
page = (here / 'index.html').read_text(encoding='utf-8')
page = page.replace('{{FLOW_SVG}}', (here / 'akis.svg').read_text(encoding='utf-8'))

# Veriyi sayfanın içine göm: tek dosya, sunucu gerekmez (GitHub Pages için)
fetch_line = "D = await fetch('data.json').then(r => r.json());"
assert fetch_line in page
page = page.replace(fetch_line, "D = JSON.parse(document.getElementById('ss-data').textContent);")
data = (here / 'data.json').read_text(encoding='utf-8').replace('</', '<\\/')
assert page.count('<script>\n') == 1
page = page.replace('<script>\n', '<script type="application/json" id="ss-data">' + data + '</script>\n<script>\n', 1)

out = here.parent / 'index.html'
out.write_text(page, encoding='utf-8')
print(f'{out} yazıldı ({out.stat().st_size / 1e6:.1f} MB)')
