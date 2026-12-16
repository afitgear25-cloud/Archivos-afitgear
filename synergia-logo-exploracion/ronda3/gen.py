import math
def svg(body,title,vb="0 0 256 256",w=256,h=256):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" role="img" aria-labelledby="t"><title id="t">{title}</title>{body}</svg>\n'

def sym1(b,s,head=None,tilt=0):
    head=head or s
    return (f'<defs><clipPath id="L"><path d="M-20 -20 H125 V300 H-20 Z"/></clipPath><clipPath id="R"><path d="M131 -20 H300 V300 H131 Z"/></clipPath></defs>'
            f'<g id="symbol" transform="rotate({tilt} 128 128)" fill="none" stroke-width="36">'
            f'<path clip-path="url(#L)" stroke="{b}" stroke-linejoin="miter" d="M62 66 L128 148 V216"/>'
            f'<path clip-path="url(#R)" stroke="{s}" stroke-linejoin="miter" d="M194 66 L128 148 V216"/>'
            f'<circle cx="128" cy="62" r="22" fill="{head}" stroke="none"/></g>')

def sym2(b,s):
    pts=[]
    # centros (128,90) y (128,166), r=38; arco superior de -40° a 270° (antihorario en pantalla), inferior de 270°(arriba) a 140°
    r=38
    def arc(cx,cy,a0,a1,n):
        return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)), cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    top=arc(128,90,-40,-270,9)   # pantalla: ángulos negativos = antihorario
    bot=arc(128,166,-90,140,9)
    allp=top[:-1]+bot
    n=len(allp); out=""
    for i,(x,y) in enumerate(allp):
        t=i/(n-1); rad=6+10*math.sin(math.pi*t)**0.8
        col=b if i<n/2 else s
        out+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.1f}" fill="{col}"/>'
    return f'<g id="symbol">{out}</g>'

def sym3(b,s):
    return (f'<g id="symbol" fill="none" stroke-width="30" stroke-linecap="round" stroke-linejoin="round">'
            f'<path stroke="{b}" d="M64 46 C64 112 128 96 128 156 V212"/>'
            f'<path stroke="{s}" d="M192 46 C192 112 128 96 128 156 V212" stroke-opacity="1"/></g>')

PAIRS={"P1":("#2B3FE8","#3CC4FF"),"P2":("#1A4DFF","#5CD0FF"),"P3":("#2338D1","#7FD6FF"),"P4":("#1E40FF","#28B5F5")}
if __name__=="__main__":
    b,s=PAIRS["P1"]
    open("s1.svg","w").write(svg(sym1(b,s),"Y meta"))
    open("s2.svg","w").write(svg(sym2(b,s),"Puntos"))
    open("s3.svg","w").write(svg(sym3(b,s),"Confluencia"))
    for k,(bb,ss) in PAIRS.items():
        open(f"pal_{k}.svg","w").write(svg(sym1(bb,ss),k))
