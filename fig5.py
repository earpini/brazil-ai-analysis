from common import *
import cairosvg
W,H=900,640
x0,x1=140,830; yt,yb=70,560
def X(i): return x0+(x1-x0)*i
def Y(p): return yb-(yb-yt)*p
xm=(x0+x1)/2; ym=(yt+yb)/2
def node(label,i,p,kind="norm"):
    cx,cy=X(i),Y(p); lines=label.split("\n")
    w=max(len(l) for l in lines)*6.6+22; h=14*len(lines)+14
    fill="white";stroke=STROKE;tcol=INK;dash="";pw=1.3;fw="normal"
    if kind=="client": fill=GREEN_FILL;stroke=GREEN;tcol=GREEN;pw=2.0;fw="bold"
    if kind=="ext": fill=BLUE_FILL;stroke=BLUE;dash='stroke-dasharray="5 3"'
    if kind=="sub": fill=OCHRE_FILL;stroke=OCHRE
    s=f'<rect x="{cx-w/2:.0f}" y="{cy-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="{pw}" {dash}/>'
    for k,l in enumerate(lines):
        ly=cy-h/2+16+k*14; l=l.replace("&","&amp;")
        s+=f'<text x="{cx:.0f}" y="{ly:.0f}" font-family="Helvetica,Arial" font-size="11.5" font-weight="{fw}" fill="{tcol}" text-anchor="middle">{l}</text>'
    return s
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica,Arial">']
svg.append(f'<rect width="{W}" height="{H}" fill="white"/>')
svg.append(f'<line x1="{xm}" y1="{yt-12}" x2="{xm}" y2="{yb+12}" stroke="#c4c9cf" stroke-width="1" stroke-dasharray="4 4"/>')
svg.append(f'<line x1="{x0-12}" y1="{ym}" x2="{x1+12}" y2="{ym}" stroke="#c4c9cf" stroke-width="1" stroke-dasharray="4 4"/>')
svg.append(f'<defs><marker id="ah" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="{INK}"/></marker></defs>')
svg.append(f'<line x1="{x0-12}" y1="{yb+12}" x2="{x1+24}" y2="{yb+12}" stroke="{INK}" stroke-width="1.4" marker-end="url(#ah)"/>')
svg.append(f'<line x1="{x0-12}" y1="{yb+12}" x2="{x0-12}" y2="{yt-24}" stroke="{INK}" stroke-width="1.4" marker-end="url(#ah)"/>')
svg.append(f'<text x="{xm}" y="{yb+40}" font-size="13" font-weight="bold" fill="{INK}" text-anchor="middle">Level of interest  \u2192</text>')
svg.append(f'<text x="{x0-34}" y="{ym}" font-size="13" font-weight="bold" fill="{INK}" text-anchor="middle" transform="rotate(-90 {x0-34} {ym})">Power  \u2192</text>')
cap=[("Crowd \u00b7 minimal effort",x0+14,yb-12,"start"),("Subjects \u00b7 keep informed",x1-14,yb-12,"end"),
     ("Context setters \u00b7 keep satisfied",x0+14,yt+18,"start"),("Key players \u00b7 manage closely",x1-14,yt+18,"end")]
for t,xx,yy,anc in cap:
    svg.append(f'<text x="{xx}" y="{yy}" font-size="12" font-style="italic" fill="#8a9099" text-anchor="{anc}">{t}</text>')
nodes=[("Federal gov.\n(client)",0.94,0.93,"client"),
 ("Great powers\n(US \u00b7 China)",0.57,0.96,"ext"),("Big Tech",0.95,0.77,"ext"),
 ("Judiciary\n(STF \u00b7 TSE)",0.75,0.88,"norm"),("Itamaraty",0.89,0.61,"norm"),
 ("Econ. bloc\n(MDIC \u00b7 BNDES)",0.55,0.79,"norm"),("MCTI",0.72,0.52,"norm"),
 ("Congress",0.40,0.86,"norm"),("ANPD",0.92,0.34,"sub"),
 ("Middle-power\npartners",0.60,0.25,"sub"),("Civil society\n& creators",0.88,0.20,"sub"),
 ("Environmental bloc\n(MMA \u00b7 Ibama)",0.59,0.62,"norm"),("Indigenous &\ncommunities",0.66,0.12,"sub")]
for n in nodes: svg.append(node(*n))
svg.append('</svg>')
open("fig/fig5_power_interest.svg","w").write("\n".join(svg))
cairosvg.svg2png(bytestring="\n".join(svg).encode(),write_to="fig/fig5_power_interest.png",output_width=900)
print("fig5 ok")
