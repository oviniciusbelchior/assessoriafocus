# Gera index.html a partir de src/template.html: python3 src/build.py
import base64,sys
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R=os.path.join(ROOT,'assets')+'/'
b=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(R+p,'rb').read()).decode()
t=open(os.path.join(ROOT,'src','template.html')).read()
S=lambda d,w=22,sw=1.8:f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
rep={
'{{GLASS}}':'/assets/icone.jpg','{{LOGO}}':'/assets/logo.png','{{PHOTO}}':'/assets/vinicius.webp','{{FAVICON}}':'/assets/icone.jpg',
'{{ARR}}':S('<path d="M5 12h14M12 5l7 7-7 7"/>',20,2.2).replace('currentColor','#fff'),
'{{AR}}':'<svg class="ar" viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="square"/></svg>',
'{{ARS}}':'<svg viewBox="0 0 24 24" width="12" height="12" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="square"/></svg>',
'{{PLUS}}':S('<path d="M12 5v14M5 12h14"/>',14,2.4),
'{{Y}}':'<svg class="yes" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="currentColor"/><path d="m7 12.5 3.2 3.2L17 8.8" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
'{{N}}':'<svg class="no" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="m8.5 8.5 7 7m0-7-7 7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
'{{I1}}':S('<path d="M3 4h18l-7 8v6l-4 2v-8z"/>'),
'{{I2}}':S('<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01"/>'),
'{{I3}}':S('<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="m9.5 9.5 5 5m0-5-5 5"/>'),
'{{I4}}':S('<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-6 6-6 1.3 0 2.5.4 3.4 1.1M16 15l5 5m0-5-5 5"/>'),
'{{I5}}':S('<path d="M3 17h6l3-6 3 3h6"/><path d="M3 7h18" stroke-dasharray="2 3"/>'),
'{{I6}}':S('<path d="m3 17 6-6 4 4 8-8"/><path d="M15 7h6v6"/>'),
'{{IS}}':S('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',20),
'{{IU}}':S('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>',20),
'{{ID}}':S('<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',20),
}
for k,v in rep.items(): t=t.replace(k,v)
assert '{{' not in t, [x for x in rep if x in t]
open(os.path.join(ROOT,'index.html'),'w').write(t); print(len(t))
