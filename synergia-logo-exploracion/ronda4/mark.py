import math
K=0.5
N=math.sqrt(1+K*K)
def build(T=36.0,xv=40.0,yv=109.0,xe=116.0,xa=214.0,r=18.0):
    H=T/2*N
    up_l=lambda x: yv-H-K*(x-xv); lo_l=lambda x: yv+H-K*(x-xv)
    up_s=lambda x: yv-H+K*(x-xv); lo_s=lambda x: yv+H+K*(x-xv)
    ox=xv-H/K; oy=yv                     # esquina exterior (pico)
    s=r/math.tan(math.atan(K))
    ux,uy=1/N,K/N
    t1=(ox+s*ux, oy-s*uy); t2=(ox+s*ux, oy+s*uy)
    ix,iy=xv+H/K,yv
    pts=[(xa,up_l(xa)),t1,t2,(xe,lo_s(xe)),(xe,up_s(xe)),(ix,iy),(xa,lo_l(xa))]
    f=lambda v: f"{v:.2f}".rstrip('0').rstrip('.')
    d=(f"M{f(pts[0][0])} {f(pts[0][1])} L{f(t1[0])} {f(t1[1])} A{f(r)} {f(r)} 0 0 0 {f(t2[0])} {f(t2[1])} "
       f"L{f(xe)} {f(lo_s(xe))} L{f(xe)} {f(up_s(xe))} L{f(ix)} {f(iy)} L{f(xa)} {f(lo_l(xa))} Z")
    return d,pts,(t1,t2,r)
def shape(pts,t1,t2,r,n=24):
    # polígono con el arco aproximado (para medir distancias)
    cx=t1[0]-0; 
    # centro del arco: a distancia r de ambas tangentes, sobre y=yv
    cy=(t1[1]+t2[1])/2; cxx=t1[0]-math.sqrt(max(r*r-((t1[1]-t2[1])/2)**2,0))*0 + 0
    ang=math.atan2(t1[1]-cy,t1[0]-cxx)
    return pts
D,PTS,ARC=build()
def mark_body(top,bot,grad=False,idp="m"):
    if grad:
        defs=(f'<defs><linearGradient id="{idp}a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{top[0]}"/><stop offset="1" stop-color="{top[1]}"/></linearGradient>'
              f'<linearGradient id="{idp}b" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{bot[0]}"/><stop offset="1" stop-color="{bot[1]}"/></linearGradient></defs>')
        ft,fb=f"url(#{idp}a)",f"url(#{idp}b)"
    else: defs="";ft,fb=top,bot
    return f'{defs}<g id="symbol"><path fill="{ft}" d="{D}"/><path fill="{fb}" transform="rotate(180 128 128)" d="{D}"/></g>'
if __name__=="__main__":
    from shapely.geometry import Polygon
    from shapely import affinity
    d,pts,(t1,t2,r)=build()
    # polígono con arco aproximado por muestreo
    # centro del arco: intersección de las normales; está a distancia r de la esquina a lo largo de la bisectriz (y=yv, +x)
    ox=40.0-(36/2*N)/K; cx=ox+r/math.sin(math.atan(K)); cy=109.0
    import numpy as np
    a0=math.atan2(t1[1]-cy,t1[0]-cx); a1=math.atan2(t2[1]-cy,t2[0]-cx)
    if a1<a0: a1+=2*math.pi
    # el arco pasa por el lado izquierdo (ángulo π)
    arc=[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in np.linspace(a0 if a0>0 else a0+2*math.pi, a1 if a1>0 else a1+2*math.pi,20)]
    if a0<0: a0+=2*math.pi
    arc=[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in np.linspace(math.atan2(t1[1]-cy,t1[0]-cx)%(2*math.pi),math.atan2(t2[1]-cy,t2[0]-cx)%(2*math.pi),20)]
    poly=Polygon([pts[0]]+arc+pts[3:])
    other=affinity.rotate(poly,180,origin=(128,128))
    print("valido",poly.is_valid,"distancia mínima entre piezas:",round(poly.distance(other),2))
    mnx,mny,mxx,mxy=poly.union(other).bounds
    print("bbox",[round(v,1) for v in (mnx,mny,mxx,mxy)],"ancho",round(mxx-mnx,1),"alto",round(mxy-mny,1))
