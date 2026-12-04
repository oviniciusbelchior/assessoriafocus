# Gera a página /consultoria: python3 src/consultoria/build.py
#  - consultoria/index.html          -> versão do site (assets em /assets, envia para /api/lead)
#  - consultoria/previa.html (opcional, com --previa) -> prévia autocontida, formulário simulado
# Depoimentos: só voltam quando houver avaliações reais (DEPOIMENTOS = True).
import base64,os,re,sys
DEPOIMENTOS=False
D=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(os.path.dirname(D))
A=os.path.join(ROOT,'assets')+'/';OUT=os.path.join(ROOT,'consultoria');os.makedirs(OUT,exist_ok=True)
b64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(A+p,'rb').read()).decode()
base=open(os.path.join(ROOT,'src','template.html')).read()
css=re.search(r'<style>\n(.*?)</style>',base,re.S).group(1)
S=lambda d,w=22,sw=1.8:f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
icons={
'{{ARR}}':S('<path d="M5 12h14M12 5l7 7-7 7"/>',20,2.2).replace('currentColor','#fff'),
'{{AR}}':'<svg class="ar" viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="square"/></svg>',
'{{PLUS}}':S('<path d="M12 5v14M5 12h14"/>',14,2.4),
'{{Y}}':'<svg class="yes" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="currentColor"/><path d="m7 12.5 3.2 3.2L17 8.8" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
'{{I2}}':S('<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01"/>'),
'{{I3}}':S('<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="m9.5 9.5 5 5m0-5-5 5"/>'),
'{{I5}}':S('<path d="M3 17h6l3-6 3 3h6"/><path d="M3 7h18" stroke-dasharray="2 3"/>'),
'{{I6}}':S('<path d="M12 3v4M12 17v4M3 12h4M17 12h4"/><circle cx="12" cy="12" r="4"/>'),
'{{IPIN}}':S('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
'{{ICLK}}':S('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
'{{NOTE}}':'','{{EX}}':'',
}
def build(preview):
    t=open(os.path.join(D,'tpl.html')).read().replace('{{BASECSS}}',css)
    if not DEPOIMENTOS:
        t,n=re.subn(r'\n<section class="light" id="depoimentos">.*?</section>\n','\n',t,flags=re.S);assert n==1
        t=t.replace('<a class="btn ghost" href="#depoimentos">Ver depoimentos','<a class="btn ghost" href="#como">Ver como funciona')
    rep=dict(icons)
    if preview: rep.update({'{{GLASS}}':b64('icone.jpg','image/jpeg'),'{{LOGO}}':b64('logo.png','image/png'),'{{PHOTO}}':b64('vinicius.webp','image/webp'),'{{FAVICON}}':b64('icone.jpg','image/jpeg'),'{{PREVIEW}}':'true','{{ROBOTS}}':'noindex'})
    else: rep.update({'{{GLASS}}':'/assets/icone.jpg','{{LOGO}}':'/assets/logo.png','{{PHOTO}}':'/assets/vinicius.webp','{{FAVICON}}':'/assets/icone.jpg','{{PREVIEW}}':'false','{{ROBOTS}}':'index, follow, max-image-preview:large'})
    for k,v in rep.items(): t=t.replace(k,v)
    assert '{{' not in t, re.findall(r'\{\{\w+\}\}',t)
    return t
open(os.path.join(OUT,'index.html'),'w').write(build(False))
if '--previa' in sys.argv: open(os.path.join(OUT,'previa.html'),'w').write(build(True))
print('ok')
