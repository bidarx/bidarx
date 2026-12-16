"""Render a procedural 360-degree green point-cloud bust as a GitHub README GIF.

Reproducible, code-generated, no external image sources.
Requires: Pillow.
"""
from __future__ import annotations

import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

random.seed(26)
SIZE = 360
FRAMES = 36
OUT = Path("assets/portrait-360.gif")
pts = []

def add(x, y, z, group=0):
    pts.append((x, y, z, group))

def ellipsoid(cx, cy, cz, rx, ry, rz, n, group, accept=lambda x,y,z: True):
    for _ in range(n):
        theta = random.random() * math.tau
        y = random.uniform(-1, 1)
        radius = math.sqrt(1-y*y)
        x, z = radius*math.cos(theta), radius*math.sin(theta)
        if accept(x,y,z):
            add(cx+x*rx, cy+y*ry, cz+z*rz, group)

# Coordinates: positive Y goes down, positive Z faces viewer.
ellipsoid(0, -.30, 0, .66, .90, .64, 3400, 0)
ellipsoid(0, .20, .04, .59, .54, .58, 950, 0)
ellipsoid(0, -.23, .65, .14, .21, .22, 400, 1, lambda x,y,z:z>0)
for side in (-1, 1):
    ellipsoid(side*.67, -.24, 0, .12, .23, .13, 190, 0)
ellipsoid(0, .82, 0, .30, .42, .32, 500, 0)
ellipsoid(0, 1.38, -.08, 1.20, .65, .48, 2600, 2, lambda x,y,z:y<.55)
ellipsoid(0, 1.00, -.27, .73, .52, .50, 900, 2, lambda x,y,z:z<.55)
# Irregular curls form the crown, fringe and back of the head.
for _ in range(160):
    az = random.random()*math.tau
    polar = random.random()*1.5
    rr = .52 + .17*math.sin(polar)
    cx = math.cos(az)*rr
    cz = math.sin(az)*rr
    cy = -1.02 - .33*math.cos(polar)
    ellipsoid(cx,cy,cz,.09+random.random()*.08,.09+random.random()*.08,.09+random.random()*.08,24,3)
for _ in range(65):
    az=random.random()*math.tau
    ellipsoid(.64*math.cos(az),-.65+random.random()*.70,.60*math.sin(az),.10,.10,.10,18,3)
# Eyes, brows and lips, only on the front (+Z).
for side in (-1,1):
    for _ in range(115):
        add(side*(.21+random.random()*.16),-.34+(random.random()-.5)*.032,.635,4)
    for _ in range(90):
        add(side*(.19+random.random()*.20),-.48+(random.random()-.5)*.03,.62,3)
for _ in range(130):
    x=(random.random()-.5)*.36
    add(x,.14+math.sin((x/.36+.5)*math.pi)*.02+(random.random()-.5)*.025,.61,4)

colors=[(65,223,126),(104,255,164),(32,123,73),(34,176,91),(145,255,175)]
frames=[]
for frame in range(FRAMES):
    a=math.tau*frame/FRAMES
    ca,sa=math.cos(a),math.sin(a)
    im=Image.new("RGB",(SIZE,SIZE),(4,9,7))
    draw=ImageDraw.Draw(im)
    # Faint ring behind and in front of the head, also rotates.
    visible=[]
    for x,y,z,g in pts:
        xx=x*ca-z*sa
        zz=x*sa+z*ca
        p=3.8/(3.8-zz)
        sx=SIZE*.5+xx*112*p
        sy=SIZE*.47+y*109*p
        if not (-2<sx<SIZE+2 and -2<sy<SIZE+2):
            continue
        visible.append((zz,sx,sy,g,p))
    visible.sort(key=lambda t:t[0])
    for zz,sx,sy,g,p in visible:
        base=colors[g]
        shade=max(.20,min(1.0,.43+(zz+1)*.26))
        color=tuple(round(c*shade) for c in base)
        radius=max(.6,1.05*p)
        draw.ellipse((sx-radius,sy-radius,sx+radius,sy+radius),fill=color)
    # 3D orbital scan: projected elliptical orbit around the shoulders.
    orbit=[]
    for i in range(240):
        t=i/240*math.tau
        x,z=1.17*math.cos(t),.95*math.sin(t)
        xx=x*ca-z*sa
        zz=x*sa+z*ca
        p=3.8/(3.8-zz)
        orbit.append((zz,SIZE*.5+xx*112*p,SIZE*.47+.46*109*p,i))
    orbit.sort(key=lambda t:t[0])
    for zz,x,y,i in orbit:
        if i%2==0:
            shade=max(.20,min(1,.5+zz*.35))
            color=(round(60*shade),round(255*shade),round(130*shade))
            r=1.2 if i%20 else 2.4
            draw.ellipse((x-r,y-r,x+r,y+r),fill=color)
    draw.text((12,12),"BIDARX / 360",fill=(91,214,129))
    draw.text((12,SIZE-23),"PROCEDURAL POINT CLOUD",fill=(47,116,76))
    frames.append(im.quantize(colors=128,method=Image.Quantize.FASTOCTREE))
OUT.parent.mkdir(parents=True,exist_ok=True)
frames[0].save(OUT,save_all=True,append_images=frames[1:],duration=90,loop=0,optimize=True,disposal=2)
print(f"Rendered {len(frames)} frames: {OUT}, {OUT.stat().st_size} bytes")
