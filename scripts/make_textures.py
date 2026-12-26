from PIL import Image,ImageDraw,ImageFilter
import random,json,sys,os
random.seed(5)
def rgb(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
def face(n,mood,iris):
    im=Image.new('RGBA',(512,512),(0,0,0,0));d=ImageDraw.Draw(im)
    ink=(40,22,18,255)
    for sx,cx in ((-1,168),(1,344)):
        ey=238
        if mood=='joy':
            d.arc((cx-52,ey-30,cx+52,ey+60),200,340,fill=ink,width=18)
        else:
            d.ellipse((cx-54,ey-62,cx+54,ey+62),fill='white',outline=ink,width=9)
            r=30 if mood=='scared' else 42
            d.ellipse((cx-r,ey-r+10,cx+r,ey+r+10),fill=rgb(iris))
            d.ellipse((cx-r//2,ey-r//2+10,cx+r//2,ey+r//2+10),fill=ink)
            d.ellipse((cx-24,ey-22,cx,ey+2),fill='white');d.ellipse((cx+10,ey+22,cx+22,ey+34),fill='white')
            d.arc((cx-58,ey-68,cx+58,ey+55),195,345,fill=ink,width=18)
        inner,outer={'happy':(150,150),'joy':(145,150),'sad':(128,162),'angry':(182,135),'scared':(120,150),'smug':(165,135)}[mood]
        d.line((cx-sx*52,inner,cx+sx*55,outer),fill=ink,width=22)
        if mood in ('joy','happy','sad'): d.ellipse((cx+sx*48-34,305,cx+sx*48+34,338),fill=(235,110,100,110))
        if mood=='sad': d.polygon([(cx+sx*20,296),(cx+sx*2,345),(cx+sx*38,345)],fill=(90,185,255,235));d.ellipse((cx+sx*20-19,328,cx+sx*20+19,368),fill=(90,185,255,235))
    d.arc((236,285,276,318),20,160,fill=(170,100,70,255),width=7)
    if mood in('happy','joy'):
        d.chord((190,300,322,420),0,180,fill=(110,25,30,255),outline=ink,width=8);d.rectangle((208,362,304,378),fill='white');d.ellipse((225,392,287,418),fill=(230,100,105,255))
    elif mood=='smug': d.arc((200,320,330,392),10,130,fill=ink,width=14)
    elif mood=='scared': d.ellipse((222,348,290,425),fill=(110,25,30,255),outline=ink,width=8);d.rectangle((236,356,276,366),fill='white')
    elif mood=='angry': d.rounded_rectangle((198,362,314,408),14,fill='white',outline=ink,width=10);d.line((198,385,314,385),fill=ink,width=6)
    else: d.arc((210,368,302,430),200,340,fill=ink,width=14)
    im.save(n)
def cloth(n,kind,base):
    b=rgb(base);im=Image.new('RGB',(512,512),b);p=im.load()
    for y in range(512):
        for x in range(512):
            k=random.randint(-9,9)+(5 if (x//3+y//3)%2 else -5)-int((y/512)*22)
            p[x,y]=tuple(max(0,min(255,c+k)) for c in b)
    d=ImageDraw.Draw(im);dk=tuple(int(c*.6) for c in b);lt=tuple(min(255,int(c*1.3)+20) for c in b);gold=(242,190,55)
    for o in (10,): d.rectangle((o,o,511-o,511-o),outline=dk,width=5)
    if kind=='hoodie':
        d.polygon([(130,0),(256,135),(382,0),(340,0),(256,85),(172,0)],fill=dk)
        for x in (215,297): d.line((x,100,x,250),fill=(245,245,245),width=10);d.ellipse((x-10,245,x+10,270),fill=(200,200,205))
        d.line([(105,470),(140,330),(372,330),(407,470)],fill=dk,width=11,joint='curve');d.rectangle((0,462,512,512),fill=dk)
        for x in range(8,512,18): d.line((x,466,x,510),fill=b,width=5)
        d.rounded_rectangle((318,190,404,240),8,fill=(255,200,60));d.line((330,215,392,215),fill=dk,width=8)
    if kind=='royal':
        d.rectangle((226,0,286,512),fill=gold)
        for y in range(40,500,75): d.ellipse((238,y,274,y+36),fill=(255,235,150),outline=(150,100,20),width=4)
        d.polygon([(0,0),(70,0),(512,400),(512,470),(440,470)],fill=(30,45,120));d.line((30,0,490,440),fill=gold,width=8)
        d.rectangle((0,440,512,490),fill=(70,40,30));d.rectangle((225,432,290,498),fill=gold,outline=(120,80,10),width=8)
        for x in (90,420): d.ellipse((x-45,70,x+45,160),fill=gold,outline=(130,90,15),width=8);d.ellipse((x-18,97,x+18,133),fill=(190,20,50))
    if kind=='apron':
        d.line((150,0,185,150),fill=(250,245,235),width=22);d.line((362,0,327,150),fill=(250,245,235),width=22)
        d.rounded_rectangle((110,135,402,512),30,fill=(250,245,235),outline=(200,120,130),width=12)
        for i in range(34):
            x,y=random.randint(135,375),random.randint(165,490)
            for dx,dy in ((10,0),(-10,0),(0,10),(0,-10)): d.ellipse((x+dx-8,y+dy-8,x+dx+8,y+dy+8),fill=(232,110,140))
            d.ellipse((x-6,y-6,x+6,y+6),fill=(255,210,60))
    if kind=='armor':
        d.polygon([(60,30),(452,30),(420,370),(256,450),(92,370)],fill=(95,105,125),outline=(190,200,215),width=14)
        d.line((256,45,256,440),fill=(190,200,215),width=10);d.ellipse((200,140,312,252),fill=gold,outline=(90,60,10),width=10)
        for x,y in ((100,70),(412,70),(120,340),(392,340)): d.ellipse((x-14,y-14,x+14,y+14),fill=(220,225,235))
        d.rectangle((0,455,512,500),fill=(60,35,25))
    if kind=='jacket':
        d.polygon([(180,0),(332,0),(300,512),(212,512)],fill=(238,238,232))
        d.line((180,0,215,512),fill=dk,width=14);d.line((332,0,297,512),fill=dk,width=14)
        for x in (60,340): d.rectangle((x,320,x+110,345),fill=dk)
    if kind=='stripes':
        for y in range(70,512,110): d.rectangle((0,y,512,y+45),fill=(245,240,225))
    im.save(n)
C=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
for m in ('happy','joy','sad','angry','scared','smug'):
    for who,iris in C['eyes'].items(): face(f'{out}/{who}_{m}.png',m,iris)
for n,(kind,col) in C['cloth'].items(): cloth(f'{out}/{n}.png',kind,col)
