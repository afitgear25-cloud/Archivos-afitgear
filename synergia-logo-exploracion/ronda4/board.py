import re
from build import PALS,sym,icon,NAVY,MIST
BLUE,SKY=PALS[0][1],PALS[0][2]
def rd(f):
    s=open("assets/"+f).read(); return re.sub(r'<svg ([^>]*?) width="[^"]*" height="[^"]*"',r'<svg \1',s).strip()
def inl(svg,cls=""): return svg.replace("<svg ",f'<svg class="{cls}" ',1)
def lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b):
    x,y=sorted([lum(a),lum(b)],reverse=True); return round((x+.05)/(y+.05),1)
def symsvg(top,bot,cls="s"): return f'<svg class="{cls}" viewBox="12 -8 232 272">{sym(top,bot)}</svg>'
def emb(top,bot,x,y,w): return f'<svg x="{x}" y="{y}" width="{w}" height="{w*272/232:.1f}" viewBox="12 -8 232 272">{sym(top,bot)}</svg>'
def tile(inner,bg,cap,title,cls=""):
    return f'<figure class="card"><div class="tile {cls}" style="background:{bg}">{inner}</div><figcaption><b>{title}</b>{cap}</figcaption></figure>'
orig=f'<svg class="s" viewBox="12 -8 232 272">{sym("#aeb2ba","#1b8fc4")}</svg>'
neww=symsvg(BLUE,SKY)
# paletas
pcards=""
for n,a,b,d in PALS:
    rec=' rec' if n=="Eléctrico" else ''
    pcards+=f'<figure class="card{rec}"><div class="tile" style="background:#fff">{symsvg(a,b)}</div><div class="pdots"><i style="background:{a}"></i><i style="background:{b}"></i></div><figcaption><b>{n}{" · recomendada" if rec else ""}</b>{d}<code>{a} + {b}</code></figcaption></figure>'
# colores
rows=[("Azul Synergia",BLUE,"Pieza de arriba. Botones, fondos de energía."),("Celeste",SKY,"Pieza de abajo. Su pareja, mismo matiz con más luz."),("Noche",NAVY,"Texto, la palabra Synergia y fondos oscuros."),("Niebla",MIST,"Fondos claros y aire entre bloques.")]
pal="".join(f'<div class="sw"><div class="chip" style="background:{c}"></div><b>{n}</b><code>{c}</code><span>{d}</span></div>' for n,c,d in rows)
ct=[("Noche sobre blanco",NAVY,"#FFFFFF"),("Azul sobre blanco",BLUE,"#FFFFFF"),("Blanco sobre azul","#FFFFFF",BLUE),("Celeste sobre noche",SKY,NAVY),("Noche sobre celeste",NAVY,SKY),("Celeste sobre blanco",SKY,"#FFFFFF")]
ctr="".join(f'<li><span style="background:{b};color:{a}">Aa</span>{n}<b>{cr(a,b)}:1</b></li>' for n,a,b in ct)
SW=sym("#fff","#CFEFFF")
def svgw(x,y,w): return emb("#fff","#CFEFFF",x,y,w)
tee=f'''<svg viewBox="0 0 300 300" class="mock"><path d="M92 38 L58 50 L14 98 L50 130 L78 108 V272 H222 V108 L250 130 L286 98 L242 50 L208 38 C198 66 102 66 92 38 Z" fill="{NAVY}"/>{svgw(122,92,56)}<text x="150" y="196" text-anchor="middle" font-family="Inter Tight,Inter,sans-serif" font-weight="800" font-size="15" letter-spacing="3" fill="#fff">SYNERGIA</text></svg>'''
sticker=f'''<svg viewBox="0 0 300 300" class="mock"><defs><path id="ring" d="M150 150 m-118 0 a118 118 0 1 1 236 0 a118 118 0 1 1 -236 0"/></defs><circle cx="150" cy="150" r="146" fill="{BLUE}"/><circle cx="150" cy="150" r="102" fill="none" stroke="{SKY}" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/><text font-family="Inter Tight,Inter,sans-serif" font-weight="800" font-size="19" letter-spacing="5" fill="#fff"><textPath href="#ring">COMUNIDAD DEPORTIVA · SALIDAS AL AIRE LIBRE · </textPath></text>{svgw(106,82,88)}</svg>'''
horW=rd("synergia-horizontal-blanco.svg")
post=f'''<div class="post"><div class="ptop">{inl(horW,"h")}</div><div class="pbody"><small>SALIDA 01</small><h4>Sábado.<br>5K y después,<br>lo que quieras.</h4><p>Entrada en calor · caminata · 5 km · mesa saludable · fútbol, tenis y calistenia</p></div><div class="pfoot"><span>Dos fuerzas. Una sola.</span></div></div>'''
phone=f'''<div class="phone"><div class="pn"><small>TUS PUNTOS</small><strong>1.240</strong><div class="bar"><i style="width:62%"></i></div><em>260 para tu próximo canje</em></div><ul><li><span>Semana gratis<small>Gimnasio aliado</small></span><b>800</b></li><li><span>Clase de prueba<small>Boxeo</small></span><b>500</b></li><li><span>Mes de Pilates<small>Estudio aliado</small></span><b>1.500</b></li><li><span>Prueba semanal<small>Hockey, rugby y más</small></span><b>600</b></li></ul></div>'''
pat=f'''<svg class="pat" viewBox="0 0 1080 200" preserveAspectRatio="xMidYMid slice"><defs><pattern id="p" width="120" height="100" patternUnits="userSpaceOnUse"><g>{svgw(10,10,48)}</g><g opacity=".45">{emb("#fff","#fff",72,50,30)}</g></pattern></defs><rect width="1080" height="200" fill="{BLUE}"/><rect width="1080" height="200" fill="url(#p)"/></svg>'''
def ic(bg,t,b,s): return f'<svg width="{s}" height="{s}" viewBox="0 0 120 120">{icon(bg,t,b)}</svg>'
icons="".join([ic(BLUE,"#fff","#CFEFFF",120),ic(NAVY,BLUE,SKY,120),
  f'<svg width="120" height="120" viewBox="0 0 120 120"><rect x=".5" y=".5" width="119" height="119" rx="27" fill="#fff" stroke="#dbe6f5"/><g transform="translate({60-128*.34:.2f} {60-128*.34:.2f}) scale(.34)">{sym(BLUE,SKY)}</g></svg>',
  f'<svg width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="60" r="60" fill="{BLUE}"/><g transform="translate({60-128*.30:.2f} {60-128*.30:.2f}) scale(.30)">{SW}</g></svg>',
  ic(BLUE,"#fff","#CFEFFF",64),ic(BLUE,"#fff","#CFEFFF",32),ic(BLUE,"#fff","#CFEFFF",16)])
sym_c=rd("synergia-simbolo-electrico.svg"); wS=rd("synergia-palabra-S-color.svg"); wSW=rd("synergia-palabra-S-blanco.svg")
hor=rd("synergia-horizontal-color.svg"); ver=rd("synergia-vertical-color.svg"); horW2=horW
grad=rd("synergia-simbolo-degradado.svg"); uB=rd("synergia-simbolo-una-tinta-azul.svg"); uN=rd("synergia-simbolo-una-tinta-noche.svg"); uW=rd("synergia-simbolo-una-tinta-blanco.svg"); symW=rd("synergia-simbolo-blanco.svg")
rot=f'<svg class="s" viewBox="12 -8 232 272" style="transform:rotate(180deg)">{sym(BLUE,SKY)}</svg>'
html=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Identidad Synergia · La S de dos fuerzas</title>
<meta name="claude:search" content="Identidad visual de Synergia basada en el símbolo de dos fuerzas que forman una S: pieza azul fuerte arriba y celeste abajo. Incluye el símbolo pulido, seis variantes de paleta, logos, versiones, tipografía, ícono de app y aplicaciones.">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{--blue:{BLUE};--sky:{SKY};--navy:{NAVY};--mist:{MIST};--ink:#0A1A55;--display:'Inter Tight','Inter',system-ui,sans-serif;--body:'Inter',system-ui,sans-serif;color-scheme:light}}
*{{box-sizing:border-box}}html,body{{margin:0;background:#fff;color:var(--ink);font-family:var(--body)}}
.wrap{{max-width:1120px;margin:0 auto;padding:0 20px}}
.hero{{background:var(--navy);color:#fff;padding:56px 0 64px}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:40px;align-items:center}}
.hero svg.big{{width:100%;max-width:300px;height:auto;justify-self:center}}
.hero h1{{font:800 clamp(34px,6vw,64px)/1 var(--display);margin:0 0 14px;letter-spacing:-.02em;text-wrap:balance}}
.hero p{{color:#cfe6ff;max-width:46ch;line-height:1.55;margin:0}}
.hero .tag{{display:inline-block;margin-top:22px;padding:8px 14px;border-radius:99px;background:var(--sky);color:var(--navy);font:800 14px var(--display);letter-spacing:.04em}}
section{{padding:56px 0 8px}}
h2{{font:800 28px/1.1 var(--display);margin:0 0 8px;letter-spacing:-.01em}}
.lead{{max-width:64ch;line-height:1.6;color:#33406e;margin:0 0 24px}}
.idea{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}
.idea div{{background:var(--mist);border-radius:16px;padding:20px}}
.idea b{{font:800 17px var(--display);display:block;margin-bottom:6px}}.idea span{{line-height:1.5;color:#33406e;font-size:15px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}}.grid4{{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px}}
.card{{margin:0;border:1px solid #dbe6f5;border-radius:16px;overflow:hidden;background:#fff;display:flex;flex-direction:column}}.card.rec{{border:2px solid var(--blue)}}
.tile{{flex:1;display:grid;place-items:center;padding:34px;min-height:220px}}
.tile svg{{max-width:100%;height:auto;display:block}}
.tile svg.s{{width:110px}}.tile svg.h{{width:100%;max-width:330px}}.tile svg.v{{width:170px}}.tile svg.w{{width:100%;max-width:340px}}
figcaption{{padding:12px 14px 16px;font-size:14px;line-height:1.45;color:#33406e}}figcaption b{{display:block;color:var(--ink);font:800 15px var(--display);margin-bottom:2px}}figcaption code{{display:block;margin-top:6px;font-size:12px;color:#5b6a94}}
.pdots{{display:flex;height:10px}}.pdots i{{flex:1}}
.cmp{{display:grid;grid-template-columns:1fr 60px 1fr;align-items:center;gap:10px;margin-bottom:22px}}.cmp .arrow{{font:800 30px var(--display);text-align:center;color:var(--blue)}}
.fix{{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;margin:0;padding:0;list-style:none}}.fix li{{background:var(--mist);border-radius:14px;padding:14px 16px;line-height:1.45;font-size:15px;color:#33406e}}.fix b{{color:var(--ink);display:block;font:800 15px var(--display)}}
.pal{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}}
.sw{{display:flex;flex-direction:column;gap:4px;font-size:14px;color:#33406e}}.sw .chip{{height:96px;border-radius:14px;border:1px solid #0001}}.sw b{{color:var(--ink);font:800 16px var(--display);margin-top:6px}}.sw code{{font-family:ui-monospace,monospace;font-size:13px}}
.ratio{{display:flex;height:34px;border-radius:10px;overflow:hidden;margin:22px 0 6px}}
ul.ct{{list-style:none;padding:0;margin:18px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}}
ul.ct li{{display:flex;align-items:center;gap:12px;font-size:14px;color:#33406e}}ul.ct li span{{display:grid;place-items:center;width:44px;height:36px;border-radius:8px;font:800 15px var(--display);border:1px solid #0001}}ul.ct li b{{margin-left:auto;color:var(--ink)}}
.type{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}
.type>div{{border:1px solid #dbe6f5;border-radius:16px;padding:22px}}.type .a{{font:800 44px/1 var(--display);letter-spacing:-.02em}}.type .b{{font:400 17px/1.55 var(--body);color:#33406e}}.type small{{display:block;margin-top:12px;color:#5b6a94}}
.icons{{display:flex;gap:18px;align-items:flex-end;flex-wrap:wrap}}.icons svg{{display:block}}
.apps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:16px;align-items:start}}
.mock{{width:100%;height:auto;display:block;background:var(--mist);border-radius:16px}}
.post{{background:var(--navy);color:#fff;border-radius:16px;padding:22px;display:flex;flex-direction:column;gap:22px;min-height:360px}}.post .h{{width:170px;height:auto}}.post small{{font:800 12px var(--display);letter-spacing:.2em;color:var(--sky)}}.post h4{{font:800 30px/1.05 var(--display);margin:8px 0 12px;letter-spacing:-.01em}}.post p{{margin:0;color:#cfe6ff;font-size:14px;line-height:1.5}}.post .pfoot{{margin-top:auto;font:800 14px var(--display);color:var(--sky)}}
.phone{{background:#fff;border:6px solid var(--navy);border-radius:32px;padding:18px;max-width:100%;margin:0 auto}}
.pn{{background:var(--blue);color:#fff;border-radius:18px;padding:18px}}.pn small{{font:800 11px var(--display);letter-spacing:.2em;color:var(--sky)}}.pn strong{{display:block;font:800 44px/1.1 var(--display)}}.pn em{{font-size:12px;color:#d8ecff;font-style:normal}}.bar{{height:8px;border-radius:9px;background:#ffffff33;margin:10px 0 8px;overflow:hidden}}.bar i{{display:block;height:100%;background:var(--sky)}}
.phone ul{{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:8px}}.phone li{{display:flex;justify-content:space-between;align-items:center;background:var(--mist);border-radius:12px;padding:10px 12px;font:800 14px var(--display)}}.phone li small{{display:block;font:400 12px var(--body);color:#5b6a94}}.phone li b{{color:var(--blue)}}
.pat{{width:100%;height:200px;border-radius:16px;display:block}}
.next{{background:var(--mist);border-radius:16px;padding:22px;margin:40px 0 64px;line-height:1.6;color:#33406e}}.next b{{color:var(--ink)}}
@media (max-width:720px){{.hero .wrap{{grid-template-columns:1fr}}.cmp{{grid-template-columns:1fr}}.cmp .arrow{{transform:rotate(90deg)}}}}
</style></head><body>
<header class="hero"><div class="wrap">
  {inl(sym_c,"big")}
  <div><h1>Synergia</h1><p>Una comunidad deportiva que une disciplinas bajo un mismo nombre. Dos fuerzas que se encuentran y forman una S.</p><span class="tag">DOS FUERZAS. UNA SOLA.</span></div>
</div></header>

<main class="wrap">
<section><h2>Tu idea, perfeccionada</h2><p class="lead">Partí de tu logo: dos fuerzas que se acompañan y que juntas dibujan una S. Es una idea muy buena, y no la toqué. Lo que hice fue construirla con medidas exactas para que se vea profesional.</p>
<div class="cmp"><figure class="card"><div class="tile" style="background:#fff">{orig}</div><figcaption><b>La idea, rearmada</b>Mismas formas, con las medidas exactas.</figcaption></figure><div class="arrow">→</div><figure class="card rec"><div class="tile" style="background:#fff">{neww}</div><figcaption><b>Con color y paleta</b>Azul fuerte arriba, celeste claro abajo.</figcaption></figure></div>
<ul class="fix">
<li><b>Una sola pieza, girada</b>La pieza celeste es la azul girada media vuelta. Son idénticas, entonces se sienten parejas: ninguna manda sobre la otra.</li>
<li><b>Ángulos iguales</b>Todos los brazos largos van paralelos y todos los cortos también. El ojo lo siente como orden aunque no sepa por qué.</li>
<li><b>Una ranura pareja</b>Entre las dos piezas queda un espacio del mismo ancho en todo el recorrido. Ahí se ve que son dos fuerzas que se encuentran sin pisarse.</li>
<li><b>Un solo vértice redondeado</b>Cada pieza tiene un único borde redondo, justo donde empuja hacia adentro. El resto es filo y velocidad.</li>
</ul></section>

<section><h2>Variantes de color</h2><p class="lead">Seis combinaciones con el azul fuerte arriba y el celeste más claro abajo. Elegí la que sientas más tuya. Mi recomendación es la primera, porque se ve bien en pantalla, en remeras y a tamaño chico.</p>
<div class="grid4">{pcards}</div></section>

<section><h2>Logo</h2><p class="lead">Cuatro formas de usarlo. Las letras están convertidas a curvas, tipografía Inter Display ExtraBold, así que no dependen de que nadie tenga la fuente.</p>
<div class="grid4">
{tile(inl(wS,"w"),"#fff","El símbolo toma el lugar de la S. Es la versión más propia de la marca.","Palabra con la S símbolo")}
{tile(inl(hor,"h"),"#fff","Símbolo y palabra lado a lado. Para encabezados y firmas.","Horizontal")}
{tile(inl(ver,"v"),"#fff","Para remeras, parches y avatares grandes.","Vertical")}
{tile(inl(sym_c,"s"),MIST,"Solo el símbolo. Para ícono de app, perfil y sellos.","Símbolo")}
</div></section>

<section><h2>Versiones</h2><p class="lead">Funciona sobre cualquier fondo y en una sola tinta. Y sigue siendo una S si la girás, porque es simétrica.</p>
<div class="grid4">
{tile(inl(wSW,"w"),BLUE,"Blanco sobre azul.","Sobre azul")}
{tile(inl(wSW,"w"),NAVY,"Blanco sobre noche.","Sobre noche")}
{tile(inl(grad,"s"),"#fff","Con degradado, para pantallas y piezas grandes.","Degradado")}
{tile(inl(uN,"s"),SKY,"Una sola tinta, para sellos y bordado.","Una tinta")}
{tile(inl(uB,"s"),"#fff","Una tinta azul.","Azul plano")}
{tile(inl(uW,"s"),NAVY,"Una tinta blanca sobre fondo oscuro.","Blanco")}
{tile(inl(symW,"s"),BLUE,"Blanco y celeste claro sobre azul.","Sobre azul, dos tonos")}
{tile(rot,MIST,"Girado 180°, se ve igual. Sirve para el patrón.","Prueba de giro")}
</div></section>

<section><h2>Color</h2><p class="lead">Un azul eléctrico con su celeste. Comparten el mismo matiz y cambia solo la luz.</p>
<div class="pal">{pal}</div>
<div class="ratio"><div style="flex:50;background:#fff;border:1px solid #dbe6f5"></div><div style="flex:20;background:{BLUE}"></div><div style="flex:14;background:{NAVY}"></div><div style="flex:10;background:{SKY}"></div><div style="flex:6;background:{MIST}"></div></div>
<p class="lead" style="margin:0">Proporción sugerida: mucho blanco y azul, noche para texto y celeste como acento. El celeste sobre blanco queda flojo para texto: usalo solo para figuras grandes.</p>
<ul class="ct">{ctr}</ul></section>

<section><h2>Tipografía</h2><p class="lead">Una sola familia, para que todo se vea ordenado. Los títulos van en peso extra fuerte y el texto en regular.</p>
<div class="type"><div><div class="a">Salí, sumate, movete.</div><small>Inter Tight ExtraBold, para títulos</small></div><div><div class="b">Entrada en calor con un movimiento divertido, caminata, cinco kilómetros y después una mesa compartida con comida saludable.</div><small>Inter Regular, para texto</small></div></div></section>

<section><h2>Ícono de la app</h2><p class="lead">Se lee claro hasta en tamaño chico. Abajo están 64, 32 y 16 píxeles.</p>
<div class="icons">{icons}</div></section>

<section><h2>En uso</h2><p class="lead">Cómo se vería en lo que vas a hacer. Los textos son de ejemplo.</p>
<div class="apps">{tee}{sticker}{post}{phone}</div></section>

<section><h2>Patrón</h2><p class="lead">Para fondos, packaging y redes. Como la pieza se ve igual girada, el patrón repite sin cortes raros.</p>
{pat}</section>

<div class="next"><b>Para que sepas.</b> Todo está hecho con formas planas, sin trazos, y las letras con Inter convertida a curvas. Pasó la revisión técnica del skill logo-design (sin problemas, entre 90 y 100 sobre 100). No pude buscar en el registro de marcas si ya existe algo parecido, así que antes de registrarla conviene hacerlo. Tampoco la probé en un celular real ni en otros navegadores.</div>
</main></body></html>'''
open("index.html","w").write(html); print(len(html))
