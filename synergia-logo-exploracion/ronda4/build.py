import re,sys
from mark import D, mark_body
from gen2 import glyph_path, CAP, UPM, MIST, NAVY
PALS=[("Eléctrico","#1A4DFF","#6FD3FF","Vivo y deportivo. Mi recomendación."),
      ("Rey","#0F2FD0","#8BDCFF","Más profundo, más serio."),
      ("Profundo","#0A2A9B","#9BE3FF","Mucho contraste, estilo premium."),
      ("Océano","#0B4DD6","#5ED1F5","Azul con un toque verdoso, fresco."),
      ("Ultramar","#2D2FE6","#7FD6FF","Azul con matiz violeta, más tech."),
      ("Zafiro","#123FBF","#B3E8FF","El celeste más suave y clarito.")]
BLUE,SKY=PALS[0][1],PALS[0][2]
VB="12 -8 232 272"   # símbolo, centrado en (128,128)
def sv(body,vb,title): 
    a=vb.split()
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{a[2]}" height="{a[3]}" role="img" aria-labelledby="t"><title id="t">{title}</title>{body}</svg>\n'
def sym(top,bot,grad=False): return mark_body(top,bot,grad)
# ---- palabra en curvas
def word(txt,size,color,track=.02,x0=0):
    base=CAP/UPM*size; x=x0; out=[]
    for ch in txt:
        d,adv=glyph_path(ch,x,size,base); out.append(f'<path fill="{color}" d="{d}"/>'); x+=adv+size*track
    return "".join(out),x-size*track-x0,base
SC=None
def word_s(size,ink,top,bot):
    """SYNERGIA con el símbolo en lugar de la S"""
    cap=CAP/UPM*size; sc=cap/252.2*1.32
    mw=212*sc
    mk=f'<g transform="translate({-22*sc:.2f} {cap/2-128*sc:.2f}) scale({sc:.4f})">{sym(top,bot)}</g>'
    gap=size*.05
    rest,w,_=word("YNERGIA",size,ink,.02,mw+gap)
    return mk+rest, mw+gap+w, cap
def horizontal(ink,top,bot):
    t,w,cap=word("SYNERGIA",100,ink,.03); 
    body=f'<g transform="translate(0 0)">{sym(top,bot)}</g><g transform="translate(250 {128-cap/2:.1f})">{t}</g>'
    return body,f"0 -8 {250+w+16:.0f} 272"
def vertical(ink,top,bot):
    t,w,cap=word("SYNERGIA",64,ink,.05)
    W=max(w,232)
    body=f'<g transform="translate({(W-232)/2-12+0:.1f} 0)">{sym(top,bot)}</g><g transform="translate({(W-w)/2:.1f} 288)">{t}</g>'
    return body,f"0 -8 {W:.0f} {288+cap+16:.0f}"
def wordS(ink,top,bot):
    b,w,cap=word_s(100,ink,top,bot); return f'<g transform="translate(8 {cap*.2+8:.1f})">{b}</g>',f"0 0 {w+16:.0f} {cap*1.4+16:.0f}"
def icon(bg,top,bot,r=0.225,grad=False):
    s=.30
    return (f'<rect width="120" height="120" rx="{120*r:.0f}" fill="{bg}"/>'
            f'<g transform="translate({60-128*.34:.2f} {60-128*.34:.2f}) scale(.34)">{sym(top,bot)}</g>')
W="#FFFFFF"
files={}
def put(name,body,vb,title): files[name]=sv(body,vb,title)
for n,a,b,_ in PALS:
    put(f"synergia-simbolo-{n.lower().replace('é','e')}.svg",sym(a,b),VB,f"Synergia símbolo {n}")
put("synergia-simbolo-degradado.svg",sym((BLUE,"#3F8BFF"),("#6FD3FF","#B8ECFF"),True),VB,"Synergia símbolo degradado")
put("synergia-simbolo-blanco.svg",sym(W,"#CFEFFF"),VB,"Synergia símbolo blanco")
put("synergia-simbolo-una-tinta-azul.svg",sym(BLUE,BLUE),VB,"Synergia símbolo una tinta azul")
put("synergia-simbolo-una-tinta-noche.svg",sym(NAVY,NAVY),VB,"Synergia símbolo una tinta noche")
put("synergia-simbolo-una-tinta-blanco.svg",sym(W,W),VB,"Synergia símbolo una tinta blanco")
for nm,fn in (("horizontal",horizontal),("vertical",vertical),("palabra-S",wordS)):
    b,vb=fn(NAVY,BLUE,SKY); put(f"synergia-{nm}-color.svg",b,vb,f"Synergia {nm}")
    b,vb=fn(W,W,"#CFEFFF"); put(f"synergia-{nm}-blanco.svg",b,vb,f"Synergia {nm} blanco")
put("synergia-app-icono.svg",icon(BLUE,W,"#CFEFFF"),"0 0 120 120","Synergia ícono de app")
put("synergia-app-icono-noche.svg",icon(NAVY,BLUE,SKY),"0 0 120 120","Synergia ícono de app noche")
for k,v in files.items(): open("assets/"+k,"w").write(v)
print(len(files),"archivos")
