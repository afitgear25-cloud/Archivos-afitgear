from mark import mark_body
PALS=[("Eléctrico","#1A4DFF","#6FD3FF"),("Rey","#0F2FD0","#8BDCFF"),("Profundo","#0A2A9B","#9BE3FF"),
      ("Océano","#0B4DD6","#5ED1F5"),("Ultramar","#2D2FE6","#7FD6FF"),("Zafiro","#123FBF","#B3E8FF")]
def svg(body,vb="0 0 256 256",w=256,h=256): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -10 276 276" width="256" height="256">{body}</svg>\n'
if __name__=="__main__":
    for n,a,b in PALS: open(f"p_{n}.svg","w").write(svg(mark_body(a,b)))
    open("p_orig.svg","w").write(svg(mark_body("#aeb2ba","#1b8fc4")))
