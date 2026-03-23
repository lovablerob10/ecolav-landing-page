import os
import re

sections_dir = 'sections'
files = ['01-hero.html', '02-servicos.html', '03-vantagens.html', '04-setores.html', '05-sobre.html', '06-contato.html']

all_html = []
all_css = []
all_js = []

for f in files:
    path = os.path.join(sections_dir, f)
    with open(path, 'r', encoding='utf-8') as file:
        content = file.read()
        
        # Extract CSS
        css_match = re.search(r'<style>(.*?)</style>', content, re.DOTALL)
        if css_match:
            all_css.append(f'/* ---- From {f} ---- */\n' + css_match.group(1))
            
        # Extract JS
        js_match = re.search(r'<script>(.*?)</script>', content, re.DOTALL)
        if js_match:
            all_js.append(f'// ---- From {f} ----\n' + js_match.group(1))
            
        # Extract Body content
        body_match = re.search(r'<body>(.*?)</body>', content, re.DOTALL)
        if body_match:
            body_content = body_match.group(1)
            # Remove scripts from body if any
            body_content = re.sub(r'<script.*?>.*?</script>', '', body_content, flags=re.DOTALL)
            all_html.append(f'\n\n<!-- ==== {f} ==== -->\n' + body_content.strip())

final_html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ecolav Uniformes | Higienização de Uniformes e EPIs em Campinas</title>
    <meta name="description" content="Serviço profissional de higienização de uniformes, EPIs e toalhas para empresas em Campinas. Coleta e entrega programada. 11 anos de experiência. Solicite uma cotação!">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@400;600;700;800;900&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="style-v2.css">
</head>
<body>
{''.join(all_html)}

    <!-- ========== WHATSAPP FAB ========== -->
    <a href="https://wa.me/5519971577506?text=Olá! Gostaria de solicitar uma cotação para higienização." class="whatsapp-fab" target="_blank" rel="noopener" aria-label="Fale conosco no WhatsApp" style="position:fixed;bottom:30px;right:30px;background:#25D366;color:#FFF;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 20px rgba(37,211,102,0.3);z-index:9999;transition:0.3s;">
        <svg viewBox="0 0 32 32" width="35" height="35" fill="#fff"><path d="M16.004 0h-.008C7.174 0 0 7.176 0 16.004c0 3.502 1.128 6.744 3.046 9.378L1.054 31.29l6.118-1.958A15.924 15.924 0 0016.004 32C24.826 32 32 24.826 32 16.004S24.826 0 16.004 0zm9.35 22.616c-.394 1.108-1.948 2.03-3.19 2.298-.852.18-1.964.324-5.706-1.226-4.788-1.984-7.862-6.844-8.1-7.162-.228-.318-1.912-2.546-1.912-4.858s1.208-3.448 1.638-3.922c.394-.432 1.04-.648 1.66-.648.2 0 .38.02.54.036.43.018.646.044 .93.72l1.128 2.754c.196.466.328.87.072 1.366-.246.502-.37.816-.728 1.242-.318.368-.668.822-.228 1.254.636 1.098 2.822 4.438 6.064 5.702.86.336 1.53.268 2.092-.162.71-.542 1.556-1.468 2.42-2.382.612-.648 1.38-.73 1.882-.54.508.178 3.228 1.522 3.782 1.8.554.276.922.414 1.058.642.134.228.134 1.336-.26 2.444z"/></svg>
    </a>

    <script src="script-v2.js"></script>
</body>
</html>'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(final_html)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write('\n'.join(all_css))

with open('script.js', 'w', encoding='utf-8') as f:
    f.write('\n'.join(all_js))

print('Merged files into index.html, style.css, script.js')
