import math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
BLUE="#1A4DFF"; SKY="#5CD0FF"; NAVY="#0A1A55"; MIST="#EAF6FF"; WHITE="#FFFFFF"
FONT=TTFont("/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf")
GS=FONT.getGlyphSet(); CMAP=FONT.getBestCmap(); UPM=FONT["head"].unitsPerEm
CAP=FONT["OS/2"].sCapHeight
def svg(body,title,vb="0 0 256 256",w=None,h=None):
    a=vb.split(); w=w or a[2]; h=h or a[3]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" role="img" aria-labelledby="t"><title id="t">{title}</title>{body}</svg>\n'

# ---------- símbolos ----------
def atleta(b=BLUE,s=SKY,head=None,seam=4):
    head=head or s; hs=seam/2
    return (f'<defs><clipPath id="aL"><path d="M-20 -20 H{128-hs} V300 H-20 Z"/></clipPath><clipPath id="aR"><path d="M{128+hs} -20 H300 V300 H{128+hs} Z"/></clipPath></defs>'
            f'<g id="symbol" fill="none" stroke-width="44">'
            f'<path clip-path="url(#aL)" stroke="{b}" stroke-linejoin="miter" d="M52 84 L128 156 V222"/>'
            f'<path clip-path="url(#aR)" stroke="{s}" stroke-linejoin="miter" d="M204 84 L128 156 V222"/>'
            f'<circle cx="128" cy="64" r="27" fill="{head}"/></g>')
def conflu(b=BLUE,s=SKY,node=None,idp="n",stroke=34,nr=25):
    node=node or (b,s)
    return (f'<g id="symbol" fill="none" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path stroke="{b}" d="M64 50 C64 114 128 98 128 158 V208"/>'
            f'<path stroke="{s}" d="M192 50 C192 114 128 98 128 158 V208"/></g>'
            f'<circle cx="64" cy="50" r="{nr}" fill="{node[0]}"/><circle cx="192" cy="50" r="{nr}" fill="{node[1]}"/>')
# bbox aproximado (en el lienzo 256) para insertarlos como letra Y
Y_INFO={"atleta":dict(fn=atleta,top=60,bot=222,x0=24,x1=232),
        "conflu":dict(fn=lambda b,s:conflu(b,s,stroke=46,nr=31),top=19,bot=231,x0=33,x1=223)}

# ---------- palabra en curvas ----------
def glyph_path(ch,x,size,base):
    g=CMAP[ord(ch)]; k=size/UPM
    pen=SVGPathPen(GS); tp=TransformPen(pen,(k,0,0,-k,x,base)); GS[g].draw(tp)
    return pen.getCommands(), FONT["hmtx"][g][0]*k
def wordmark(kind,size=100,track=0.03,color=NAVY,b=BLUE,s=SKY,y_color=None):
    info=Y_INFO[kind]; cap=CAP/UPM*size; base=cap  # baseline en y=cap
    parts=[]; x=0; word="SYNERGIA"
    for ch in word:
        if ch=="Y":
            sc=cap*(1.3 if kind=="conflu" else 1.0)/(info["bot"]-info["top"])
            w=(info["x1"]-info["x0"])*sc
            x+=size*0.025; tx=x-info["x0"]*sc; ty=base-info["bot"]*sc
            parts.append(f'<g id="y" transform="translate({tx:.2f} {ty:.2f}) scale({sc:.4f})">{info["fn"](b,s)}</g>')
            x+=w+size*0.025+size*track*1.3
        else:
            d,adv=glyph_path(ch,x,size,base)
            parts.append(f'<path fill="{color}" d="{d}"/>'); x+=adv+size*track
    return "".join(parts),x-size*track,cap
def lockup_h(kind,b=BLUE,s=SKY,ink=NAVY,symbol=True,pad=0.0):
    # símbolo grande + palabra con la Y también integrada; se usa símbolo completo a la izquierda
    sym={"atleta":atleta,"conflu":conflu}[kind](b,s)
    word,ww,cap=wordmark(kind,100,0.03,ink,b,s)
    H=256; sc=1.0
    body=f'<g id="symbol-block">{sym}</g><g id="wordmark" transform="translate(290 {128-cap/2:.2f})">{word}</g>'
    return svg(body,f"Synergia {kind}",f"0 0 {290+ww+10:.0f} 256")
def lockup_word(kind,b=BLUE,s=SKY,ink=NAVY):
    word,ww,cap=wordmark(kind,100,0.03,ink,b,s)
    return svg(f'<g id="wordmark" transform="translate(10 {30+ (28 if kind=="atleta" else 0)})">{word}</g>',f"Synergia {kind} wordmark",f"0 0 {ww+20:.0f} {cap+60+(28 if kind=='atleta' else 0):.0f}")

if __name__=="__main__":
    for k,f in (("atleta",atleta),("conflu",conflu)):
        open(f"{k}-symbol.svg","w").write(svg(f(),k))
        open(f"{k}-lockup.svg","w").write(lockup_h(k))
        open(f"{k}-word.svg","w").write(lockup_word(k))
    print("ok")
