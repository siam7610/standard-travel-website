import base64
html=open('src/page.html').read()
for k in ('MARK','FULL'):
    html=html.replace('{{%s}}'%k,'data:image/png;base64,'+base64.b64encode(open('src/%s.png'%k.lower(),'rb').read()).decode())
open('index.html','w').write(html)
