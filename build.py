import base64
css=""
for fam,pkg in (("AppAmiri","amiri"),("AppCairo","cairo")):
    for w in (400,):
        for sub,rng in (("arabic","U+0600-06FF,U+0750-077F,U+08A0-08FF,U+200C-200E,U+2010-2011,U+204F,U+2E41,U+FB50-FDFF,U+FE70-FEFC"),("latin","U+0000-00FF,U+2000-206F,U+2212")):
            d=base64.b64encode(open(f"node_modules/@fontsource/{pkg}/files/{pkg}-{sub}-{w}-normal.woff2","rb").read()).decode()
            css+=f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{d}) format('woff2');unicode-range:{rng}}}\n"
d=base64.b64encode(open("node_modules/@fontsource/noto-sans-coptic/files/noto-sans-coptic-coptic-400-normal.woff2","rb").read()).decode()
css+=f"@font-face{{font-family:AppCoptic;src:url(data:font/woff2;base64,{d}) format('woff2')}}\n"
for w in (400,700):
    for sub,rng in (("arabic","U+0600-06FF,U+0750-077F,U+08A0-08FF,U+200C-200E,U+2010-2011,U+FB50-FDFF,U+FE70-FEFC"),("latin","U+0000-00FF,U+2000-206F,U+2212")):
        d=base64.b64encode(open(f"node_modules/@fontsource/tajawal/files/tajawal-{sub}-{w}-normal.woff2","rb").read()).decode()
        css+=f"@font-face{{font-family:AppTajawal;font-weight:{w};src:url(data:font/woff2;base64,{d}) format('woff2');unicode-range:{rng}}}\n"
import glob,os
for f in glob.glob("fonts/*.ttf"):
    css+=f"@font-face{{font-family:{os.path.basename(f)[:-4]};src:url(data:font/ttf;base64,{base64.b64encode(open(f,'rb').read()).decode()}) format('truetype')}}\n"
js=open("node_modules/jszip/dist/jszip.min.js").read()
assert "</script" not in js
import json
lib="null"
if os.path.exists("library.json"):
    d=json.load(open("library.json",encoding="utf-8"))
    lib=json.dumps({k:d.get(k,[]) for k in ("books","folders","fonts")}|{"updated":d.get("updated",0)},ensure_ascii=False).replace("<","\\u003c")
open("church-slides.html","w").write(open("src.html").read().replace("/*FONTS*/",css).replace("/*JSZIP*/",js).replace("/*LIBRARY*/null",lib).replace("/*STR*/{}",json.dumps(json.load(open("strings.json",encoding="utf-8")),ensure_ascii=False).replace("</","<\\/")))
