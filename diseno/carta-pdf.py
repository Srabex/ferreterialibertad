from playwright.sync_api import sync_playwright
import base64,os
logo=base64.b64encode(open('public/propuesta/img/logo-tinta.png','rb').read()).decode()
header=f'''<div style="width:100%;padding:0 22mm;-webkit-print-color-adjust:exact"><div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1.5pt solid #7CC5B0;padding-bottom:5pt"><img src="data:image/png;base64,{logo}" style="height:40pt"><span style="font:8pt Inter,sans-serif;color:#4A5E62">Carta de acuerdo y confidencialidad · Ferretería Libertad</span></div></div>'''
footer='''<div style="width:100%;padding:0 22mm;font:7.5pt Inter,sans-serif;color:#4A5E62;display:flex;justify-content:space-between"><span>Sebastián Abramowicz · Asesor Sebas · 614 235 5166 · hola@asesorsebas.com</span><span>Página <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>'''
out='/tmp/out/Carta de acuerdo y confidencialidad 8 Dic - Ferreteria Libertad (membretada).pdf'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    pg.goto('file://'+os.path.abspath('diseno/carta.html')); pg.wait_for_timeout(500)
    pg.pdf(path=out,format='Letter',print_background=True,display_header_footer=True,header_template=header,footer_template=footer,margin={'top':'34mm','bottom':'20mm','left':'22mm','right':'22mm'})
    b.close()
print(out)
