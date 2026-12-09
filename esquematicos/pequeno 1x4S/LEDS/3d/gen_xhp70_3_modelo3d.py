# Modelo 3D (VRML, unidades KiCad = 0,1") do Cree XLamp XHP70.3 High Density, cotas do CLD-DS266 rev 11A p.38
# Substrato 7,00 x 7,00 x 0,56 mm; cúpula esférica R3,76 cortada pelo quadrado; altura total 4,49 mm.
# Cátodo à esquerda (pad 1, x<0), ânodo à direita (pad 2), como no footprint LED_Cree-XHP70_6V.
# Correr: python gen_xhp70_3_modelo3d.py LED_Cree-XHP70.3_HD.wrl   (precisa de numpy, scipy, shapely, trimesh)
import sys, numpy as np
from scipy.spatial import Delaunay
from shapely.geometry import Point, box
import trimesh
OUT=sys.argv[1]; A=3.5; T=0.56; R=3.76; H=4.49; ZC=H-R
parts=[]
def ext(poly,z0,h,col,tr=0.0):
    m=trimesh.creation.extrude_polygon(poly,h); m.apply_translation([0,0,z0]); parts.append((m.vertices,m.faces,col,tr))
ext(box(-A,-A,A,A),0,T,(0.93,0.93,0.90))                    # substrato cerâmico
ext(box(-A+0.25,-A+0.25,A-0.25,A-0.25),T,0.01,(0.98,0.80,0.25))   # fósforo
ext(box(-3.3,-3.3,-2.8,-2.8),T,0.03,(0.35,0.35,0.35))       # marca de cátodo (quadrado)
for (x0,y0,x1,y1) in [(2.85,-3.15,3.35,-2.95),(3.0,-3.3,3.2,-2.8)]:   # "+" do ânodo
    ext(box(x0,y0,x1,y1),T,0.03,(0.35,0.35,0.35))
for x in (-3.0,3.0):                                          # pads de baixo (6 V: 2 laterais + central)
    ext(box(x-0.35,-3.38,x+0.35,3.38),-0.02,0.02,(0.85,0.80,0.60))
ext(box(-1.95,-3.38,1.95,3.38),-0.02,0.02,(0.85,0.80,0.60))
# cúpula: região = círculo r0 (onde a esfera corta z=T) ∩ quadrado; superfície em altura + paredes nos cortes
r0=np.sqrt(R**2-(T-ZC)**2); reg=Point(0,0).buffer(r0,256).intersection(box(-A,-A,A,A))
g=np.linspace(-A,A,71); pts=[(x,y) for x in g for y in g if reg.contains(Point(x,y))]
bnd=np.array(reg.exterior.coords)[:-1]; pts=np.vstack([pts,bnd])
tri=Delaunay(pts).simplices; tri=np.array([t for t in tri if reg.buffer(1e-6).contains(Point(pts[t].mean(0)))])
z=ZC+np.sqrt(np.clip(R**2-(pts**2).sum(1),0,None)); z=np.maximum(z,T)
V=np.column_stack([pts,z]); F=[list(t) for t in tri]
nb=len(bnd); off=len(pts)-nb; base=len(V)
V=np.vstack([V,np.column_stack([bnd,np.full(nb,T)])])
for i in range(nb):
    a,b=off+i,off+(i+1)%nb; c,d=base+i,base+(i+1)%nb
    F+= [[a,c,d],[a,d,b]]
parts.append((V,np.array(F),(1.0,0.86,0.35),0.35))
k=1/2.54
with open(OUT,'w') as f:
    f.write("#VRML V2.0 utf8\n# Cree XLamp XHP70.3 HD (7x7 mm), gerado a partir do datasheet CLD-DS266 p.38\n")
    for v,fc,c,tr in parts:
        f.write("Shape {\n appearance Appearance { material Material { diffuseColor %.3f %.3f %.3f specularColor 0.4 0.4 0.4 shininess 0.5 transparency %.2f } }\n"%(c+(tr,)))
        f.write(" geometry IndexedFaceSet { solid FALSE creaseAngle 1.2\n  coord Coordinate { point [\n")
        f.write(",\n".join("%.5f %.5f %.5f"%tuple(p) for p in np.asarray(v)*k)); f.write("]}\n  coordIndex [\n")
        f.write(",\n".join("%d,%d,%d,-1"%tuple(t) for t in fc)); f.write("]}\n}\n")
print("ok", sum(len(fc) for *_ ,fc,c,tr in [(None,p[1],p[2],p[3]) for p in parts]), "triângulos")
