"""Original deterministic pixel-art waterfront world, no external assets."""
import math
import random
from PIL import Image, ImageDraw

W,H=320,180
def pmod(x,m): return x % m

class City:
    def __init__(self,seed=162):
        r=random.Random(seed)
        self.far=[]; self.near=[]; self.rain=[]; self.stars=[]
        for depth,group in ((0,self.far),(1,self.near)):
            x=-25
            while x<410:
                w=r.randint(12,29) if depth==0 else r.randint(19,42)
                h=r.randint(20,61) if depth==0 else r.randint(35,83)
                roof=r.choice(("flat","antenna","step","tank"))
                windows=[]
                for yy in range(9,h-5,6 if depth else 5):
                    for xx in range(4,w-3,6 if depth else 5):
                        if r.random()<.58:
                            windows.append((xx,yy,r.randrange(4),r.random()*6.28))
                group.append((x,w,h,roof,r.randrange(3),windows))
                x+=w+r.randint(2,7)
        for _ in range(105):
            self.rain.append((r.randrange(W),r.randrange(H),r.uniform(29,68),r.randrange(2,6)))
        for _ in range(24): self.stars.append((r.randrange(W),r.randrange(8,58)))
    def camera(self,t):
        return 6*math.sin(t/19)+.22*t
    def draw(self,t):
        im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im)
        drift=self.camera(t)
        # Deep indigo twilight with an illuminated horizon.
        for y in range(116):
            f=y/115
            d.line((0,y,W,y),fill=(int(9+29*f),int(16+22*f),int(37+35*f)))
        d.ellipse((253,14,269,30),fill=(161,185,201))
        d.ellipse((250,11,265,26),fill=(16,25,49))
        for x,y in self.stars: d.point((x,y),fill=(85,111,139))
        # Layered, irregular cloud banks, independently drifting.
        for i in range(5):
            x=int((i*91+t*(1.1+i*.09)-drift*.12)%430)-70
            y=17+i*7
            d.rectangle((x,y,x+56,y+4),fill=(23,32,56))
            d.rectangle((x+9,y-3,x+39,y+6),fill=(23,32,56))
            d.rectangle((x+25,y-6,x+47,y+2),fill=(23,32,56))
        for depth,group,base,colors in (
            (0,self.far,111,((32,43,68),(39,49,73),(43,49,76))),
            (1,self.near,132,((20,31,47),(25,37,53),(34,43,61)))):
            for x,w,h,roof,c,windows in group:
                x=int(x-drift*(.32 if depth==0 else .72)); y=base-h
                d.rectangle((x,y,x+w,base),fill=colors[c])
                d.rectangle((x+w-3,y+3,x+w,base),fill=(16,24,39))
                d.line((x,y,x+w-3,y),fill=(55,68,89))
                if roof=="antenna":
                    d.line((x+w//2,y-9,x+w//2,y),fill=(70,83,108))
                    if math.sin(t*2+x)>0: d.point((x+w//2,y-9),fill=(236,111,128))
                elif roof=="step": d.rectangle((x+4,y-5,x+w-6,y),fill=colors[c])
                elif roof=="tank":
                    d.rectangle((x+5,y-5,x+12,y),fill=(49,60,77))
                    d.line((x+5,y-6,x+12,y-6),fill=(77,90,106))
                for xx,yy,k,phase in windows:
                    lit=(math.sin(t*.35+phase)>-.92)
                    col=((229,171,102),(108,184,186),(154,151,204),(84,119,149))[k]
                    if not lit: col=(31,43,62)
                    elif not depth: col=tuple(int(v*.65) for v in col)
                    d.rectangle((x+xx,y+yy,x+xx+2,y+yy+2),fill=col)
                if depth and w>27:
                    d.rectangle((x+4,base-13,x+18,base-9),fill=(28,59,72))
                    d.line((x+4,base-13,x+18,base-13),fill=(75,186,192))
                    d.line((x+6,base-11,x+14,base-11),fill=(144,202,204))
        # Waterfront promenade, viaduct, moving train with carriage details.
        d.rectangle((0,126,W,133),fill=(39,47,65))
        d.line((0,126,W,126),fill=(101,112,134))
        for x in range(-10,340,33):
            xx=x-int(drift)%33
            d.rectangle((xx,133,xx+4,149),fill=(30,40,54))
        train=int((t*18+78)%500)-125
        for i in range(4):
            x=train+i*29
            d.rounded_rectangle((x,116,x+27,125),radius=2,fill=(121,137,153))
            d.rectangle((x,122,x+27,124),fill=(63,119,137))
            for j in range(3): d.rectangle((x+3+j*7,118,x+7+j*7,121),fill=(213,205,153))
            d.rectangle((x+5,125,x+9,126),fill=(14,22,33))
        d.point((train+114,120),fill=(250,233,175))
        # Wet street with lane markings, streetlamps and moving vehicles.
        d.rectangle((0,136,W,152),fill=(22,32,45))
        d.line((0,136,W,136),fill=(61,79,93))
        for x in range(-10,340,19): d.line((x,144,x+8,144),fill=(66,76,87))
        for x in range(3,320,34):
            d.line((x,127,x,139),fill=(66,83,99))
            d.line((x,127,x+4,127),fill=(66,83,99))
            d.point((x+4,128),fill=(249,207,141))
            d.line((x+1,147,x+5,147),fill=(92,75,63))
        for i in range(7):
            x=int(((i*51+t*(9+i%3*3)) if i%2==0 else (i*47-t*12))%350)-15
            y=139 if i%2==0 else 147
            d.rectangle((x,y,x+11,y+3),fill=((71,110,135),(111,70,100),(89,111,119))[i%3])
            d.rectangle((x+3,y-2,x+8,y),fill=(83,116,142))
            d.line((x+1,y+3,x+10,y+3),fill=(26,33,46))
            d.point((x+11 if i%2==0 else x,y+1),fill=(250,231,175))
            d.point((x if i%2==0 else x+11,y+1),fill=(219,89,104))
        # Harbor water, pixel reflections and a ferry.
        for y in range(153,H):
            d.line((0,y,W,y),fill=(12+(y-153)//5,30+(y-153)//3,48+(y-153)//4))
        for i in range(90):
            y=154+(i*7)%25
            x=int((i*43+7*math.sin(t*1.1+i)+t*(.5+i%3*.4))%W)
            col=((30,67,84),(55,77,101),(95,72,98),(101,94,77))[i%4]
            d.line((x,y,min(W-1,x+2+i%7),y),fill=col)
        ferry=int((t*5.7+190)%370)-45
        d.polygon([(ferry,165),(ferry+30,165),(ferry+26,169),(ferry+5,169)],fill=(85,111,128))
        d.rectangle((ferry+6,160,ferry+23,165),fill=(135,156,170))
        d.rectangle((ferry+12,157,ferry+19,160),fill=(83,110,132))
        for j in range(4): d.rectangle((ferry+7+j*4,161,ferry+9+j*4,163),fill=(239,202,137))
        d.line((ferry-13,169,ferry+4,169),fill=(74,121,140))
        # Sparse rain, soft contrast. No random flicker per frame.
        for x,y,speed,n in self.rain:
            xx=int((x-t*speed*.26)%W); yy=int((y+t*speed)%H)
            d.line((xx,yy,xx-1,yy+n),fill=(68,93,116) if n<4 else (91,119,139))
        # Foreground rail and nearby plant silhouettes anchor depth.
        d.line((0,176,W,176),fill=(24,37,51),width=2)
        for i in range(4):
            x=int(13+i*97-drift*1.25)
            d.rectangle((x,174,x+3,H),fill=(22,31,43))
        return im
