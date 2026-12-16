import os, math
import gen2 as g
from gen2 import *
os.makedirs("assets",exist_ok=True)

# --- conflu con apertura configurable para la Y de la palabra
def conflu_w(b=BLUE,s=SKY,sp=76,stroke=46,nr=31):
    L,R=128-sp,128+sp
    return (f'<g fill="none" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path stroke="{b}" d="M{L} 50 C{L} 114 128 98 128 158 V208"/>'
            f'<path stroke="{s}" d="M{R} 50 C{R} 114 128 98 128 158 V208"/></g>'
            f'<circle cx="{L}" cy="50" r="{nr}" fill="{b}"/><circle cx="{R}" cy="50" r="{nr}" fill="{s}"/>')
g.Y_INFO["conflu"]=dict(fn=lambda b,s:conflu_w(b,s),top=19,bot=231,x0=128-76-31,x1=128+76+31)

def word_plain(size=100,color=NAVY,track=0.03):
    cap=CAP/UPM*size; x=0; parts=[]
    for ch in "SYNERGIA":
        d,adv=glyph_path(ch,x,size,cap); parts.append(f'<path fill="{color}" d="{d}"/>'); x+=adv+size*track
    return "".join(parts),x-size*track,cap
def sym_only(b=BLUE,s=SKY,kind="conflu"): return svg(g.conflu(b,s) if kind=="conflu" else g.atleta(b,s),"Synergia símbolo")
def horizontal(b=BLUE,s=SKY,ink=NAVY):
    word,ww,cap=word_plain(100,ink)
    return svg(f'<g id="symbol">{g.conflu(b,s)}</g><g id="wordmark" transform="translate(262 {128-cap/2:.2f})">{word}</g>',"Synergia logo horizontal",f"0 0 {262+ww+8:.0f} 256")
def stacked(b=BLUE,s=SKY,ink=NAVY):
    word,ww,cap=word_plain(100,ink)
    W=ww+40
    return svg(f'<g transform="translate({W/2-128:.1f} 0)">{g.conflu(b,s)}</g><g transform="translate(20 300)">{word}</g>',"Synergia logo vertical",f"0 0 {W:.0f} 400")
def wordY(b=BLUE,s=SKY,ink=NAVY):
    word,ww,cap=wordmark("conflu",100,0.03,ink,b,s)
    return svg(f'<g transform="translate(8 8)">{word}</g>',"Synergia palabra con Y",f"0 0 {ww+16:.0f} {cap+16:.0f}")

files={
 "synergia-simbolo-color.svg":sym_only(),
 "synergia-simbolo-azul.svg":sym_only(BLUE,BLUE),
 "synergia-simbolo-noche.svg":sym_only(NAVY,NAVY),
 "synergia-simbolo-blanco.svg":sym_only(WHITE,WHITE),
 "synergia-atleta-color.svg":sym_only(kind="atleta"),
 "synergia-horizontal-color.svg":horizontal(),
 "synergia-horizontal-blanco.svg":horizontal(WHITE,SKY,WHITE),
 "synergia-vertical-color.svg":stacked(),
 "synergia-palabra-Y-color.svg":wordY(),
 "synergia-palabra-Y-blanco.svg":wordY(WHITE,SKY,WHITE),
}
for k,v in files.items(): open("assets/"+k,"w").write(v)
print(len(files),"assets")
