# Instagram-Story (4 Frames, 1080x1920) - Esche in den Container, Wochenabschluss
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
B=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(B,'fotos')
W,H=1080,1920; GREEN=(40,68,45); BEIGE=(240,231,211)
FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FS='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
cont=Image.open(f'{F}/1_container.jpg').convert('RGB')
wald=Image.open(f'{F}/2_beladen_wald.jpg').convert('RGB')
# Containernummer unkenntlich machen (Rückschluss auf Sendung/Partner vermeiden)
box=(150,120,600,330); cont.paste(cont.crop(box).filter(ImageFilter.GaussianBlur(28)),box[:2])
def crop(im,cx,cy,w):
    h=w*16/9; s=w/W; return im.transform((W,H),Image.AFFINE,(s,0,cx-w/2,0,s,cy-h/2),resample=Image.BICUBIC)
def letterbox(im,y):
    bg=crop(im,im.width/2,im.height/2,im.height*9/16).filter(ImageFilter.GaussianBlur(40))
    bg=ImageEnhance.Brightness(bg).enhance(0.55)
    fg=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS); bg.paste(fg,(0,y)); return bg
def card(fr,lines,size,y,font=FB):
    f=ImageFont.truetype(font,size); d=ImageDraw.Draw(fr,'RGBA')
    bbs=[d.textbbox((0,0),l,font=f) for l in lines]; lw=max(b[2]-b[0] for b in bbs)
    px,py,gap=48,34,16; cw=lw+2*px; ch=len(lines)*size+(len(lines)-1)*gap+2*py+8; x=(W-cw)//2
    d.rounded_rectangle((x,y,x+cw,y+ch),24,fill=GREEN+(235,)); d.rectangle((x,y+24,x+8,y+ch-24),fill=BEIGE)
    yy=y+py
    for l,b in zip(lines,bbs): d.text(((W-(b[2]-b[0]))/2-b[0],yy-b[1]+4),l,font=f,fill=BEIGE); yy+=size+gap
    return y+ch
out=[]
# 1 Öffner: beladener Lkw im Wald
f1=letterbox(wald,700); card(f1,['Freitag im Wald.','Was liegt heute','auf dem Lkw?'],76,300); out.append(f1)
# 2 Quiz: Rinde + Stirnflächen nah, Platz für Quiz-Sticker ab y~1050
f2=crop(wald,1060,820,560); card(f2,['Erkennst du die','Holzart an der Rinde?'],70,290); out.append(f2)
# 3 Auflösung: Container
f3=letterbox(cont,760); e=card(f3,['Auflösung: Esche.'],80,300); card(f3,['Nächster Halt:','der Container.'],64,e+30,FS); out.append(f3)
# 4 Abschluss: Wochenende
f4=crop(wald,1560,752,840); f4=ImageEnhance.Brightness(f4).enhance(0.9)
e=card(f4,['Danke ans Team','für diese Woche.'],72,330); card(f4,['Schönes Wochenende!'],64,e+30,FS)
g=Image.new('L',(1,H)); [g.putpixel((0,y),int(max(0,(y-1250)/670)*190)) for y in range(H)]
f4=Image.composite(Image.new('RGB',(W,H),(15,25,17)),f4,g.resize((W,H)))
d=ImageDraw.Draw(f4); fn=ImageFont.truetype(FB,64); t='N A T U R A'; b=d.textbbox((0,0),t,font=fn)
d.text(((W-b[2])/2,1420),t,font=fn,fill=BEIGE); fs=ImageFont.truetype(FS,34); t='WALDSERVICE GmbH'; b=d.textbbox((0,0),t,font=fs); d.text(((W-b[2])/2,1505),t,font=fs,fill=BEIGE)
out.append(f4)
for i,f in enumerate(out,1): f.save(os.path.join(B,f'story_{i}.jpg'),quality=92)
