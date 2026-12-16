import math, sys
BLUE="#1F4FE0"; CYAN="#14A6E6"; INK="#12141A"
SK=math.tan(math.radians(10))
def skew(pts):  # italic baked into coordinates, centred on y=128
    return [(round(x+(128-y)*SK,2),y) for x,y in pts]
def poly(pts): return "M"+" L".join(f"{x} {y}" for x,y in pts)+" Z"
def svg(body,title,vb="0 0 256 256",w=256,h=256):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" role="img" aria-labelledby="t"><title id="t">{title}</title>{body}</svg>\n'

# ---- A: espina diagonal

def spine_poly():
    k=92/144
    cx=lambda y:82+k*(y-56)
    return [(43,36),(208,36),(208,76),(round(cx(76)+26,1),76),(round(cx(216)+26,1),216),(48,216),(48,176),(round(cx(176)-26,1),176)]
SP=spine_poly()
def A(c1=BLUE,c2=CYAN):
    p=poly(skew(SP))
    return (f'<defs><clipPath id="at"><path d="M-20 -20 H300 V124 H-20 Z"/></clipPath>'
            f'<clipPath id="ab"><path d="M-20 132 H300 V300 H-20 Z"/></clipPath></defs>'
            f'<g id="symbol"><path clip-path="url(#at)" fill="{c1}" d="{p}"/><path clip-path="url(#ab)" fill="{c2}" d="{p}"/></g>')

# ---- C: dos ganchos redondeados, recortados por la misma ranura
def C(c1=BLUE,c2=CYAN,idp="c"):
    return (f'<defs><clipPath id="{idp}t"><path d="M-20 -20 L270 -20 L-20 270 Z"/></clipPath>'
            f'<clipPath id="{idp}b"><path d="M282 -20 L282 282 L-20 282 Z"/></clipPath></defs>'
            f'<g id="symbol" transform="translate({round(128*SK,2)} 0) skewX(-10)" fill="none" stroke-width="36">'
            f'<path clip-path="url(#{idp}t)" stroke="{c1}" d="M206 54 H95 A37 37 0 0 0 95 128 H170"/>'
            f'<path clip-path="url(#{idp}b)" stroke="{c2}" d="M50 202 H161 A37 37 0 0 0 161 128 H86"/></g>')

# ---- B: dos arcos tangentes + pelota
def Bc(c1=BLUE,c2=CYAN,dot=None):
    return (f'<g id="symbol" fill="none" stroke-linecap="round" stroke-width="28">'
            f'<path stroke="{c1}" d="M159.1 68.2 A38 38 0 1 0 128 128"/>'
            f'<path stroke="{c2}" d="M128 128 A38 38 0 1 1 96.9 187.8"/></g>')

files={
 "a-symbol.svg":svg(A(),"Synergia símbolo A"),
 "b-symbol.svg":svg(Bc(),"Synergia símbolo B"),
 "c-symbol.svg":svg(C(),"Synergia símbolo C"),
}
# lockups exploratorios (<text> marcado como exploración; se convierte a curvas en el kit)
def lock(sym,name):
    word=(f'<g id="wordmark" font-family="Inter Display, Inter, sans-serif" font-weight="800" font-style="italic" '
          f'font-size="118" letter-spacing="6" fill="{INK}"><text x="330" y="170">SYNERGIA</text></g>')
    return svg(f'<g>{sym}</g>{word}',name,"0 0 1240 256",1240,256)
files["a-lockup.svg"]=lock(A(),"Synergia A")
files["b-lockup.svg"]=lock(Bc(),"Synergia B")
files["c-lockup.svg"]=lock(C(),"Synergia C")
for k,v in files.items(): open(k,"w").write(v)
print("ok",list(files))
