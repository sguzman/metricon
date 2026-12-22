"""Two original animated pixel environments for the living broadcast."""
import math
import random
from PIL import Image, ImageDraw

W,H=320,180

def sky(d,top,bottom,limit):
    for y in range(limit):
        f=y/max(1,limit-1)
        d.line((0,y,W,y),fill=tuple(round(a+(b-a)*f) for a,b in zip(top,bottom)))

def clouds(d,t,colors):
    for i in range(6):
        x=int((i*79+t*(3.0+i*.23))%430)-70;y=10+i*8
        d.rectangle((x,y,x+55,y+4),fill=colors[0])
        d.rectangle((x+9,y-4,x+43,y+2),fill=colors[0])
        d.line((x+5,y+5,x+48,y+5),fill=colors[1])

class Coast:
    def __init__(self,seed=318):
        r=random.Random(seed)
        self.houses=[]
        for i in range(25):
            x=i*14-16;w=r.randint(10,15);h=r.randint(9,27)
            self.houses.append((x,w,h,r.randrange(4)))
        self.ripples=[(r.randrange(W),r.randrange(110,177),r.randrange(3,13),r.random()*6.28) for _ in range(220)]
    def draw(self,t):
        im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im)
        sky(d,(47,52,96),(244,162,113),112)
        d.ellipse((246,28,279,61),fill=(255,219,157))
        clouds(d,t,((114,102,135),(202,145,145)))
        # Distant coastal mountains and layered terraced harbor.
        for i in range(3):
            pts=[(-20,110)]+[(x,round(87-i*8+8*math.sin(x*.039+i)+5*math.sin(x*.083+i*2))) for x in range(-20,341,6)]+[(340,114)]
            d.polygon(pts,fill=((129,112,138),(109,100,132),(82,87,119))[i])
        d.rectangle((0,98,W,113),fill=(80,79,100))
        for x,w,h,c in self.houses:
            xx=x;y=103-h
            d.rectangle((xx,y,xx+w,103),fill=((195,132,113),(211,157,124),(160,125,132),(217,172,136))[c])
            d.polygon([(xx-2,y),(xx+w//2,y-5),(xx+w+2,y)],fill=(102,73,91))
            for k in range(3):
                d.rectangle((xx+2+k*4,y+5,xx+3+k*4,y+7),fill=(255,211,133))
            d.line((xx+w, y,xx+w,103),fill=(116,89,104))
        # Piers and industrial harbor silhouettes.
        d.rectangle((0,107,320,112),fill=(65,63,83))
        for x in (19,111,287):
            d.line((x,110,x,77),fill=(66,68,88),width=2)
            d.line((x,77,x+24,77),fill=(66,68,88),width=2)
            d.line((x,77,x+16,92),fill=(89,79,97))
            d.line((x+23,78,x+23,100+int(3*math.sin(t*.4+x))),fill=(67,69,89))
        for y in range(113,H):
            f=(y-113)/67
            d.line((0,y,W,y),fill=(round(94-60*f),round(95-30*f),round(129-35*f)))
        for x,y,n,phase in self.ripples:
            xx=int((x+math.sin(t*1.8+phase)*6+t*2.8)%W)
            col=(167,121,134) if (xx>230 and y<151) else (80+int(13*math.sin(t+phase)),112,139)
            d.line((xx,y,min(W-1,xx+n),y),fill=col)
        # Long ferry, small sailboat and trailing wakes move independently.
        x=int((t*6.1+115)%390)-55;y=139
        d.polygon([(x,y),(x+45,y),(x+39,y+6),(x+7,y+6)],fill=(48,62,87))
        d.rectangle((x+6,y-10,x+34,y),fill=(218,197,167))
        d.rectangle((x+13,y-14,x+27,y-10),fill=(109,113,137))
        for j in range(6):d.rectangle((x+8+4*j,y-8,x+10+4*j,y-5),fill=(255,219,147))
        d.line((x-22,y+6,x+5,y+6),fill=(143,153,173))
        x=int((275-t*2.4)%365)-20;y=159
        d.line((x-10,y+3,x+11,y+3),fill=(154,157,177))
        d.polygon([(x-8,y),(x+11,y),(x+5,y+4),(x-5,y+4)],fill=(66,66,91))
        d.polygon([(x,y-22),(x,y-2),(x+11,y-2)],fill=(244,224,191))
        d.line((x,y-23,x,y),fill=(100,97,110))
        # Near quay rail and subtle passing gulls.
        for i in range(5):
            x=int((i*65-t*9)%380)-30;y=37+i%3*8
            wing=1+int(2*abs(math.sin(t*4+i)))
            d.line((x-3,y-wing,x,y,x+3,y-wing),fill=(249,220,189))
        d.rectangle((0,176,W,H),fill=(42,49,67))
        for i in range(8):
            x=i*49;d.rectangle((x,171,x+3,H),fill=(49,56,73))
        d.line((0,172,W,172),fill=(87,84,97))
        return im

def cyclist(d, x, ground, t):
    """Original right-facing bicycle and rider, drawn at street pixel scale."""
    def pt(a, b):
        return (x+a, ground+b)
    def line(points, color, width=1):
        d.line([pt(a,b) for a,b in points], fill=color, width=width)
    tire=(40,60,73)
    frame=(239,178,88)
    for cx in (4,17):
        d.ellipse((x+cx-3,ground-6,x+cx+3,ground), outline=tire)
        d.point(pt(cx,-3), fill=(209,220,215))
        spoke=1 if int(t*8)%2 else -1
        line([(cx-1,-3-spoke),(cx+1,-3+spoke)],(143,169,175))
    line([(4,-3),(9,-9),(12,-3),(4,-3),(9,-9),(15,-9),(17,-3)],frame)
    line([(15,-9),(15,-12),(18,-12)],tire)
    line([(7,-10),(10,-10)],tire)
    # Torso, helmet, hands and alternating pedal positions.
    line([(10,-15),(8,-11),(11,-9)],(64,100,150),2)
    line([(10,-14),(13,-12),(16,-12)],(64,100,150))
    d.ellipse((x+9,ground-19,x+12,ground-16), fill=(177,125,93))
    line([(9,-18),(12,-18)],(234,217,159))
    pedal=1 if int(t*5)%2 else -1
    line([(10,-10),(12+pedal,-7),(11-pedal,-4)],(55,70,92),2)
    line([(11-pedal,-4),(13-pedal,-4)],tire)


class Morning:
    def __init__(self,seed=629):
        r=random.Random(seed);self.blocks=[]
        for depth in range(2):
            x=-25;group=[]
            while x<380:
                w=r.randint(19,38);h=r.randint(25,76) if depth else r.randint(20,49)
                group.append((x,w,h,r.randrange(4)))
                x+=w+r.randint(3,8)
            self.blocks.append(group)
    def draw(self,t):
        im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im)
        sky(d,(111,174,208),(217,229,213),128)
        d.ellipse((35,19,54,38),fill=(255,240,185))
        clouds(d,t,((239,245,233),(187,213,222)))
        for depth,group in enumerate(self.blocks):
            base=112+depth*22
            palette=((138,177,193),(151,183,194),(163,185,191),(131,163,185)) if not depth else ((229,191,149),(190,202,194),(217,174,153),(172,194,203))
            for x,w,h,k in group:
                y=base-h
                d.rectangle((x,y,x+w,base),fill=palette[k])
                d.rectangle((x+w-4,y+2,x+w,base),fill=(133,157,166) if depth else (114,154,176))
                d.line((x,y,x+w-4,y),fill=(247,225,191) if depth else (188,211,218))
                for yy in range(y+7,base-6,8):
                    for xx in range(x+4,x+w-4,7):
                        d.rectangle((xx,yy,xx+3,yy+4),fill=(82,129,154) if depth else (113,154,177))
                        d.line((xx,yy,xx+3,yy),fill=(198,222,218))
                if depth:
                    d.rectangle((x+2,base-11,x+w-6,base-2),fill=(86,120,127))
                    d.rectangle((x+2,base-12,x+w-6,base-10),fill=(184,109,89))
        # Animated awnings and small flags along the occupied street frontage.
        # Their independent wind phases keep the midground alive between vehicles.
        for i in range(14):
            x=i*24;y=105+i%3*5
            d.line((x,y-9,x,y+9),fill=(92,114,124))
            phase=math.sin(t*2.6+i*.8)
            tip=int(8+3*phase)
            d.polygon([(x+1,y-9),(x+tip,y-7),(x+tip-1,y-2),(x+1,y-3)],
                      fill=((210,143,102),(93,158,157),(194,168,119))[i%3])
        # Tree-lined walkway and tramway.
        d.rectangle((0,132,W,143),fill=(203,195,170))
        for i in range(12):
            x=i*29
            d.rectangle((x,124,x+2,143),fill=(116,115,94))
            for dx,dy,r in ((0,0,7),(-4,3,5),(4,4,5)):
                d.ellipse((x+dx-r,123+dy-r,x+dx+r,123+dy+r),fill=(89+int(9*math.sin(t*1.8+i)),148+int(8*math.sin(t*1.8+i)),120))
        d.rectangle((0,144,W,168),fill=(113,133,141))
        d.line((0,149,W,149),fill=(77,101,115))
        d.line((0,155,W,155),fill=(77,101,115))
        d.line((0,143,W,143),fill=(237,225,193))
        for x in range(0,W,22):d.line((x,164,x+10,164),fill=(224,219,190))
        # Distinct articulated tram plus road traffic.
        x=int((t*13+120)%440)-90
        for i in range(3):
            xx=x+i*28
            d.rounded_rectangle((xx,141,xx+27,154),radius=2,fill=(231,225,188))
            d.rectangle((xx,150,xx+27,153),fill=(56,139,140))
            for j in range(3):d.rectangle((xx+3+j*7,144,xx+7+j*7,149),fill=(84,130,151))
        d.line((x+15,140,x+22,134,x+30,140),fill=(71,93,109))
        d.line((0,134,W,134),fill=(111,139,143))
        for i in range(5):
            x=int((i*73-t*(10+i%2*3))%360)-15;y=159
            d.rectangle((x,y,x+12,y+5),fill=((212,131,107),(78,132,166),(227,202,139))[i%3])
            d.rectangle((x+3,y-2,x+9,y),fill=(177,207,216))
            d.point((x+2,y+5),fill=(55,78,96));d.point((x+10,y+5),fill=(55,78,96))
        # Riders remain above the promenade layer and travel independently.
        for i in range(3):
            x=int((i*121+t*16+35)%380)-35
            cyclist(d,x,166,t+i*.3)
        # Walking figures: alternating legs, continuous position on promenade.
        d.rectangle((0,169,W,H),fill=(201,195,176))
        for i in range(10):
            x=int((i*36+(-1 if i%2 else 1)*t*(3+i%3))%W);y=173+i%3*2
            d.point((x,y-5),fill=(129,99,79))
            d.rectangle((x-1,y-4,x+1,y-1),fill=((76,119,152),(178,106,94),(83,139,120))[i%3])
            step=int(t*5+i)%2
            d.line((x,y-1,x-1-step,y+2),fill=(71,91,108))
            d.line((x,y-1,x+1+step,y+2),fill=(71,91,108))
        for i in range(4):
            x=int((i*93+t*7)%390)-35;y=19+i%2*9
            q=int(2*abs(math.sin(t*5+i)))
            d.line((x-3,y-q,x,y,x+3,y-q),fill=(96,137,160))
        return im
