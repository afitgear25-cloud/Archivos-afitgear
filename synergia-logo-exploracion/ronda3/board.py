import re
def rd(f): 
    s=open("assets/"+f).read(); return re.sub(r'<svg ([^>]*?) width="[^"]*" height="[^"]*"',r'<svg \1',s).strip()
def lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b):
    x,y=sorted([lum(a),lum(b)],reverse=True); return round((x+.05)/(y+.05),1)
BLUE,SKY,NAVY,MIST="#1A4DFF","#5CD0FF","#0A1A55","#EAF6FF"
sym=rd("synergia-simbolo-color.svg"); symW=rd("synergia-simbolo-blanco.svg"); symN=rd("synergia-simbolo-noche.svg"); symB=rd("synergia-simbolo-azul.svg")
hor=rd("synergia-horizontal-color.svg"); horW=rd("synergia-horizontal-blanco.svg")
ver=rd("synergia-vertical-color.svg"); wy=rd("synergia-palabra-Y-color.svg"); wyW=rd("synergia-palabra-Y-blanco.svg")
atl=rd("synergia-atleta-color.svg")
def inl(svg,cls=""): return svg.replace("<svg ",f'<svg class="{cls}" ',1)
def tile(inner,bg,cap,cls="",title=""):
    return f'<figure class="card"><div class="tile {cls}" style="background:{bg}">{inner}</div><figcaption><b>{title}</b>{cap}</figcaption></figure>'
rows=[("Azul Synergia",BLUE,"Color principal. Símbolo, botones, fondos de energía."),
      ("Celeste",SKY,"Su pareja. Segunda mitad del símbolo y detalles."),
      ("Noche",NAVY,"Texto, la palabra Synergia y fondos oscuros."),
      ("Niebla",MIST,"Fondos claros y aire entre bloques.")]
pal="".join(f'<div class="sw"><div class="chip" style="background:{c}"></div><b>{n}</b><code>{c}</code><span>{d}</span></div>' for n,c,d in rows)
ct=[("Noche sobre blanco",NAVY,"#FFFFFF"),("Azul sobre blanco",BLUE,"#FFFFFF"),("Blanco sobre azul","#FFFFFF",BLUE),("Celeste sobre noche",SKY,NAVY),("Noche sobre celeste",NAVY,SKY)]
ctr="".join(f'<li><span style="background:{b};color:{a}">Aa</span>{n}<b>{cr(a,b)}:1</b></li>' for n,a,b in ct)

tee=f'''<svg viewBox="0 0 300 300" class="mock"><path d="M92 38 L58 50 L14 98 L50 130 L78 108 V272 H222 V108 L250 130 L286 98 L242 50 L208 38 C198 66 102 66 92 38 Z" fill="{NAVY}"/><g transform="translate(112 96) scale(.30)">{symW.replace('<svg ','<svg width="256" height="256" ',1)}</g><text x="150" y="196" text-anchor="middle" font-family="Inter Tight,Inter,sans-serif" font-weight="800" font-size="15" letter-spacing="3" fill="#fff">SYNERGIA</text></svg>'''
sticker=f'''<svg viewBox="0 0 300 300" class="mock"><defs><path id="ring" d="M150 150 m-118 0 a118 118 0 1 1 236 0 a118 118 0 1 1 -236 0"/></defs><circle cx="150" cy="150" r="146" fill="{BLUE}"/><circle cx="150" cy="150" r="102" fill="none" stroke="{SKY}" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/><text font-family="Inter Tight,Inter,sans-serif" font-weight="800" font-size="19" letter-spacing="5" fill="#fff"><textPath href="#ring" startOffset="0">COMUNIDAD DEPORTIVA · SALIDAS AL AIRE LIBRE · </textPath></text><g transform="translate(95 92) scale(.43)">{symW.replace('<svg ','<svg width="256" height="256" ',1)}</g></svg>'''
post=f'''<div class="post"><div class="ptop">{inl(horW,"h")}</div><div class="pbody"><small>SALIDA 01</small><h4>Sábado.<br>5K y después,<br>lo que quieras.</h4><p>Entrada en calor · caminata · 5 km · mesa saludable · fútbol, tenis y calistenia</p></div><div class="pfoot"><span>Más fuertes juntos.</span></div></div>'''
phone=f'''<div class="phone"><div class="pn"><small>TUS PUNTOS</small><strong>1.240</strong><div class="bar"><i style="width:62%"></i></div><em>260 para tu próximo canje</em></div><ul><li><span>Semana gratis<small>Gimnasio aliado</small></span><b>800</b></li><li><span>Clase de prueba<small>Boxeo</small></span><b>500</b></li><li><span>Mes de Pilates<small>Estudio aliado</small></span><b>1.500</b></li><li><span>Prueba semanal<small>Hockey, rugby y más</small></span><b>600</b></li></ul></div>'''
pat=f'''<svg class="pat" viewBox="0 0 600 200" preserveAspectRatio="xMidYMid slice"><defs><pattern id="p" width="120" height="120" patternUnits="userSpaceOnUse"><g transform="translate(18 18) scale(.34)" opacity=".95">{symW.replace('<svg ','<svg width="256" height="256" ',1)}</g><g transform="translate(78 78) scale(.18)" opacity=".5">{symW.replace('<svg ','<svg width="256" height="256" ',1)}</g></pattern></defs><rect width="600" height="200" fill="{BLUE}"/><rect width="600" height="200" fill="url(#p)"/></svg>'''

html=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Identidad Synergia</title>
<meta name="claude:search" content="Sistema de identidad visual de Synergia, una comunidad deportiva. Muestra el logo, el símbolo de dos caminos que se unen en una Y, la paleta azul y celeste, tipografía, versiones, ícono de app y aplicaciones como remera, sticker, post y pantalla de puntos.">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{--blue:{BLUE};--sky:{SKY};--navy:{NAVY};--mist:{MIST};--ink:#0A1A55;--display:'Inter Tight','Inter',system-ui,sans-serif;--body:'Inter',system-ui,sans-serif;color-scheme:light}}
*{{box-sizing:border-box}}html,body{{margin:0;background:#fff;color:var(--ink);font-family:var(--body)}}
.wrap{{max-width:1120px;margin:0 auto;padding:0 20px}}
.hero{{background:var(--navy);color:#fff;padding:56px 0 64px}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:40px;align-items:center}}
.hero svg.big{{width:100%;max-width:340px;height:auto;justify-self:center}}
.hero h1{{font:800 clamp(34px,6vw,64px)/1 var(--display);margin:0 0 14px;letter-spacing:-.02em;text-wrap:balance}}
.hero p{{color:#cfe6ff;max-width:46ch;line-height:1.55;margin:0}}
.hero .tag{{display:inline-block;margin-top:22px;padding:8px 14px;border-radius:99px;background:var(--sky);color:var(--navy);font:800 14px var(--display);letter-spacing:.04em}}
section{{padding:56px 0 8px}}
h2{{font:800 28px/1.1 var(--display);margin:0 0 8px;letter-spacing:-.01em}}
.lead{{max-width:64ch;line-height:1.6;color:#33406e;margin:0 0 24px}}
.idea{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}
.idea div{{background:var(--mist);border-radius:16px;padding:20px}}
.idea b{{font:800 17px var(--display);display:block;margin-bottom:6px}}.idea span{{line-height:1.5;color:#33406e;font-size:15px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}}.grid4{{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:16px}}
.card{{margin:0;border:1px solid #dbe6f5;border-radius:16px;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.tile{{display:grid;place-items:center;padding:34px;min-height:220px}}
.tile svg{{max-width:100%;height:auto;display:block}}
.tile svg.s{{width:120px}}.tile svg.h{{width:100%;max-width:330px}}.tile svg.v{{width:200px}}.tile svg.w{{width:100%;max-width:340px}}
figcaption{{padding:12px 14px 16px;font-size:14px;line-height:1.45;color:#33406e}}figcaption b{{display:block;color:var(--ink);font:800 15px var(--display);margin-bottom:2px}}
.pal{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}}
.sw{{display:flex;flex-direction:column;gap:4px;font-size:14px;color:#33406e}}.sw .chip{{height:96px;border-radius:14px;border:1px solid #0001}}.sw b{{color:var(--ink);font:800 16px var(--display);margin-top:6px}}.sw code{{font-family:ui-monospace,monospace;font-size:13px}}
.ratio{{display:flex;height:34px;border-radius:10px;overflow:hidden;margin:22px 0 6px}}
ul.ct{{list-style:none;padding:0;margin:18px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}}
ul.ct li{{display:flex;align-items:center;gap:12px;font-size:14px;color:#33406e}}ul.ct li span{{display:grid;place-items:center;width:44px;height:36px;border-radius:8px;font:800 15px var(--display);border:1px solid #0001}}ul.ct li b{{margin-left:auto;color:var(--ink)}}
.type{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}
.type div{{border:1px solid #dbe6f5;border-radius:16px;padding:22px}}.type .a{{font:800 44px/1 var(--display);letter-spacing:-.02em}}.type .b{{font:400 17px/1.55 var(--body);color:#33406e}}.type small{{display:block;margin-top:12px;color:#5b6a94}}
.icons{{display:flex;gap:18px;align-items:flex-end;flex-wrap:wrap}}.icons svg{{display:block}}
.apps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:16px;align-items:start}}
.mock{{width:100%;height:auto;display:block;background:var(--mist);border-radius:16px}}
.post{{background:var(--navy);color:#fff;border-radius:16px;padding:22px;display:flex;flex-direction:column;gap:22px;min-height:360px}}.post .h{{width:150px;height:auto}}.post small{{font:800 12px var(--display);letter-spacing:.2em;color:var(--sky)}}.post h4{{font:800 30px/1.05 var(--display);margin:8px 0 12px;letter-spacing:-.01em}}.post p{{margin:0;color:#cfe6ff;font-size:14px;line-height:1.5}}.post .pfoot{{margin-top:auto;font:800 14px var(--display);color:var(--sky)}}
.phone{{background:#fff;border:6px solid var(--navy);border-radius:32px;padding:18px;max-width:300px;margin:0 auto}}
.pn{{background:var(--blue);color:#fff;border-radius:18px;padding:18px}}.pn small{{font:800 11px var(--display);letter-spacing:.2em;color:var(--sky)}}.pn strong{{display:block;font:800 44px/1.1 var(--display)}}.pn em{{font-size:12px;color:#d8ecff;font-style:normal}}.bar{{height:8px;border-radius:9px;background:#ffffff33;margin:10px 0 8px;overflow:hidden}}.bar i{{display:block;height:100%;background:var(--sky)}}
.phone ul{{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:8px}}.phone li{{display:flex;justify-content:space-between;align-items:center;background:var(--mist);border-radius:12px;padding:10px 12px;font:800 14px var(--display)}}.phone li small{{display:block;font:400 12px var(--body);color:#5b6a94}}.phone li b{{color:var(--blue)}}
.pat{{width:100%;height:200px;border-radius:16px;display:block}}
.next{{background:var(--mist);border-radius:16px;padding:22px;margin:40px 0 64px;line-height:1.6;color:#33406e}}.next b{{color:var(--ink)}}
@media (max-width:720px){{.hero .wrap{{grid-template-columns:1fr}}}}
</style></head><body>
<header class="hero"><div class="wrap">
  {inl(sym,"big")}
  <div><h1>Synergia</h1><p>Una comunidad deportiva que une disciplinas bajo un mismo nombre. Salidas al aire libre, entrenamientos, eventos y una app donde participar suma puntos.</p><span class="tag">MÁS FUERTES JUNTOS</span></div>
</div></header>

<main class="wrap">
<section><h2>La idea</h2><p class="lead">El símbolo es la Y de Synergia. Si lo mirás una vez ya no se olvida, porque ninguna marca deportiva usa esa letra.</p>
<div class="idea">
<div><b>Dos caminos, uno solo</b><span>Dos recorridos distintos, el azul y el celeste, se funden en un único tramo. Son las disciplinas que se unen bajo Synergia.</span></div>
<div><b>Dos personas que llegan juntas</b><span>Los dos puntos de arriba son cabezas. Cada una viene por su lado y se encuentra con la otra. Eso es la comunidad.</span></div>
<div><b>Los puntos de la app</b><span>Cada punto del recorrido es un punto que se suma. En la palabra, la Y sobresale de la línea como quien levanta la cabeza al llegar.</span></div>
</div></section>

<section><h2>Logo</h2><p class="lead">Cuatro formas de usarlo. La palabra con la Y símbolo es la más memorable y la más propia.</p>
<div class="grid4">
{tile(inl(wy,"w"),"#fff","La palabra con la Y símbolo. Para portadas, banners y cartelería.","","Palabra con la Y")}
{tile(inl(hor,"h"),"#fff","Símbolo y palabra lado a lado. Para encabezados y firmas.","","Horizontal")}
{tile(inl(ver,"v"),"#fff","Para remeras, parches y avatares grandes.","","Vertical")}
{tile(inl(sym,"s"),MIST,"Solo el símbolo. Para ícono de app, perfil y sellos.","","Símbolo")}
</div></section>

<section><h2>Versiones</h2><p class="lead">Funciona en todos los fondos y en una sola tinta.</p>
<div class="grid4">
{tile(inl(wyW,"w"),BLUE,"Blanco y celeste sobre azul.","","Sobre azul")}
{tile(inl(wyW,"w"),NAVY,"Blanco y celeste sobre noche.","","Sobre noche")}
{tile(inl(symN,"s"),SKY,"Una sola tinta, para sellos y bordado.","","Una tinta")}
{tile(inl(symW,"s"),NAVY,"Una sola tinta en blanco.","","Blanco")}
</div></section>

<section><h2>Color</h2><p class="lead">Un azul eléctrico con su celeste. Se miran bien juntos porque comparten el mismo matiz y cambian solo la luz.</p>
<div class="pal">{pal}</div>
<div class="ratio"><div style="flex:50;background:#fff;border:1px solid #dbe6f5"></div><div style="flex:20;background:{BLUE}"></div><div style="flex:14;background:{NAVY}"></div><div style="flex:10;background:{SKY}"></div><div style="flex:6;background:{MIST}"></div></div>
<p class="lead" style="margin:0">Proporción sugerida: mucho blanco y azul, noche para texto y celeste como acento.</p>
<ul class="ct">{ctr}</ul></section>

<section><h2>Tipografía</h2><p class="lead">Una sola familia, para que todo se vea ordenado. Los títulos van en peso extra fuerte y el texto en regular.</p>
<div class="type"><div><div class="a">Salí, sumate, movete.</div><small>Inter Tight ExtraBold, para títulos</small></div><div><div class="b">Entrada en calor con un movimiento divertido, caminata, cinco kilómetros y después una mesa compartida con comida saludable.</div><small>Inter Regular, para texto</small></div></div></section>

<section><h2>Ícono de la app</h2><p class="lead">Se lee claro hasta en tamaño chico.</p>
<div class="icons">
<svg width="120" height="120" viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="{BLUE}"/><g transform="translate(22 22) scale(.30)">{symW.replace('<svg ','<svg width="256" height="256" ',1)}</g></svg>
<svg width="120" height="120" viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="{NAVY}"/><g transform="translate(22 22) scale(.30)">{sym.replace('<svg ','<svg width="256" height="256" ',1)}</g></svg>
<svg width="120" height="120" viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="#fff" stroke="#dbe6f5"/><g transform="translate(22 22) scale(.30)">{sym.replace('<svg ','<svg width="256" height="256" ',1)}</g></svg>
<svg width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="60" r="60" fill="{BLUE}"/><g transform="translate(24 24) scale(.28)">{symW.replace('<svg ','<svg width="256" height="256" ',1)}</g></svg>
<svg width="64" height="64" viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="{BLUE}"/><g transform="translate(22 22) scale(.30)">{symW.replace('<svg ','<svg width="256" height="256" ',1)}</g></svg>
<svg width="32" height="32" viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="{BLUE}"/><g transform="translate(22 22) scale(.30)">{symW.replace('<svg ','<svg width="256" height="256" ',1)}</g></svg>
<svg width="16" height="16" viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="{BLUE}"/><g transform="translate(22 22) scale(.30)">{symW.replace('<svg ','<svg width="256" height="256" ',1)}</g></svg>
</div></section>

<section><h2>En uso</h2><p class="lead">Cómo se vería en lo que vas a hacer. Los textos son de ejemplo.</p>
<div class="apps">{tee}{sticker}{post}{phone}</div></section>

<section><h2>Patrón y símbolo secundario</h2><p class="lead">Para fondos, packaging y redes. Y una figura festejando con los brazos arriba, para stickers de logros y las fotos de cada salida.</p>
<div class="grid" style="grid-template-columns:2fr 1fr">{pat}{tile(inl(atl,"s"),MIST,"Solo para momentos de celebración. No reemplaza al logo.","","Atleta")}</div></section>

<div class="next"><b>Para que sepas.</b> El símbolo está hecho con trazos y las letras de la palabra con la tipografía Inter convertida a curvas. Antes de imprimir o registrar la marca hay que expandir los trazos y buscar en el registro de marcas que no haya otra igual, algo que no puedo garantizar desde acá. El tablero lo armé siguiendo el proceso del skill logo-design de los videos.</div>
</main></body></html>'''
open("index.html","w").write(html); print(len(html))
