import sys; sys.path.insert(0,'/tmp/claude-0/s/987211542843/scratchpad/carrusel')
from slides import *
from PIL import ImageOps
CHOC=(90,66,50)
OUT=sys.argv[1]
def cut(path,h):
    im=Image.open(path).convert('RGBA'); im=im.crop(im.split()[3].getbbox())
    r=h/im.height; return im.resize((round(im.width*r),h),Image.LANCZOS)
def place(bg,c,x,y,shadow=True,dark=False):
    if shadow:
        sh=Image.new('RGBA',bg.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
        cx=x+c.width/2; by=y+c.height
        d.ellipse([cx-c.width*0.42,by-26,cx+c.width*0.42,by+22],fill=(30,20,10,110 if not dark else 160))
        sh=sh.filter(ImageFilter.GaussianBlur(18))
        bg=Image.alpha_composite(bg.convert('RGBA'),sh)
    bg=bg.convert('RGBA'); bg.alpha_composite(c,(int(x),int(y))); return bg.convert('RGB')
def T(d,x,y,lines,fill,size,align='left',lh=1.05):
    for i,runs in enumerate(lines):
        rr=[(t,fr(size,it)) if not isinstance(it,ImageFont.FreeTypeFont) else (t,it) for t,it in runs]
        draw_runs(d,x,y+i*size*lh,rr,fill=fill,align=align)
def P(d,x,y,lines,fill,size=36,w=600,align='left',lh=1.3):
    for i,l in enumerate(lines): draw_runs(d,x,y+i*size*lh,[(l,nu(size,w))],fill=fill,align=align)
def card(bg,img,x,y,w,h,r=36):
    img=ImageOps.fit(img,(w,h),Image.LANCZOS)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w-1,h-1],radius=r,fill=255)
    bg.paste(img,(x,y),m)
def check(d,x,y,col,s=30):
    d.line([(x,y+s*0.55),(x+s*0.38,y+s*0.9),(x+s,y+s*0.1)],fill=col,width=6,joint='curve')
SOLO='cut_solo.png'; DUO='cut_duo.png'
# 1 PORTADA — abeto
im=Image.new('RGB',(W,H),ABETO); d=ImageDraw.Draw(im)
T(d,90,120,[[('Así nace',False)],[('un cascanueces',False)],[('sin rojo',True)],[('ni dorado',True)]],PAPEL,108,lh=1.0)
c=cut(SOLO,900); im=place(im,c,W-c.width-40,H-c.height-80,dark=True); d=ImageDraw.Draw(im)
sticker(im,90,620,'HECHO EN NUESTRO TALLER',bg=ARENA,fg=NUEZ)
arrow_sticker(im,90+215,H-150-56,'DESLIZA',bg=PAPEL)
im.save(OUT+'/1-portada.jpg',quality=94)
# 2 PROCESO — nuez
im=Image.new('RGB',(W,H),NUEZ); d=ImageDraw.Draw(im)
T(d,90,110,[[('Capa a capa,',False)],[('en nuestra impresora',True)]],PAPEL,80)
steps=[('tl/f011.jpg','1','Primero, la base','y los pies'),('tl/f031.jpg','2','Le crecen soportes','como ramas de árbol'),('tl/f071.jpg','3','Y al final,','el sombrero')]
y=330
for path,n,a,b in steps:
    fimg=Image.open(path).convert('RGB').crop((200,60,1080,720))
    card(im,fimg,90,y,560,270,r=28)
    d.ellipse([90+18,y+18,90+18+64,y+18+64],fill=ARENA)
    f=fr(40); tw=d.textlength(n,font=f); d.text((90+50-tw/2,y+22),n,font=f,fill=NUEZ)
    P(d,690,y+80,[a,b],PAPEL,34,700)
    y+=300
im.save(OUT+'/2-proceso.jpg',quality=94)
# 3 DE CERCA — papel con anotaciones
im=Image.new('RGB',(W,H),PAPEL); d=ImageDraw.Draw(im)
T(d,90,110,[[('Míralo ',False),('de cerca',True)]],NUEZ,84)
c=cut(SOLO,1000); x0=(W-c.width)//2-20; y0=270
im=place(im,c,x0,y0); d=ImageDraw.Draw(im)
# cota de altura
lx=x0-70
d.line([(lx,y0),(lx,y0+c.height)],fill=NUEZ,width=3)
for yy in (y0,y0+c.height): d.line([(lx-16,yy),(lx+16,yy)],fill=NUEZ,width=3)
lab=Image.new('RGBA',(520,80),(0,0,0,0)); ld=ImageDraw.Draw(lab)
ld.text((0,6),'un palmo · unos 20 cm',font=nu(32,800),fill=NUEZ)
lab=lab.rotate(90,expand=True); im.paste(lab,(lx-70,y0+c.height//2-260),lab); d=ImageDraw.Draw(im)
def callout(px,py,tx,ty,lines,align='left'):
    d.ellipse([px-9,py-9,px+9,py+9],fill=ABETO)
    d.line([(px,py),(tx,ty)],fill=ABETO,width=3)
    P(d,tx+(12 if align=='left' else -12),ty-22,lines,NUEZ,30,700,align='left' if align=='left' else 'right')
# right side callouts
callout(x0+c.width*0.7,y0+150,W-360,y0+60,['Estrías una a una'])
callout(x0+c.width*0.78,y0+470,W-360,y0+430,['Acabado mate,','sin brillos'])
callout(x0+c.width*0.55,y0+c.height-50,W-360,y0+c.height-130,['Base firme:','no se vuelca'])
im.save(OUT+'/3-de-cerca.jpg',quality=94)
# 4 COLOR — crema + bloque salvia
im=Image.new('RGB',(W,H),CREMA); d=ImageDraw.Draw(im)
d.rounded_rectangle([90,440,W-90,H-260],radius=60,fill=SALVIA)
T(d,90,110,[[('Elige su color',False)],[('(el de su habitación)',True)]],NUEZ,84)
c=cut(DUO,700); im=place(im,c,(W-c.width)//2,H-260-c.height-30); d=ImageDraw.Draw(im)
sticker(im,W-90-30,470,'RENO · 5 €',bg=PAPEL,align='right')
sw=[(ARENA,'Arena'),(CHOC,'Chocolate'),(SALVIA,'Salvia'),(PAPEL,'Crudo')]
x=90; y=H-215
for col,name in sw:
    d.ellipse([x,y,x+56,y+56],fill=col,outline=NUEZ,width=2)
    d.text((x+68,y+10),name,font=nu(28,700),fill=NUEZ); x+=68+d.textlength(name,font=nu(28,700))+34
P(d,90,y+76,['…o el que tú quieras.'],NUEZ,30,600)
im.save(OUT+'/4-color.jpg',quality=94)
# 5 OFERTA — arena con etiqueta
im=Image.new('RGB',(W,H),ARENA); d=ImageDraw.Draw(im)
T(d,90,110,[[('¿Llega para ',False),('Reyes',True),('?',False)]],NUEZ,84)
P(d,90,215,['Sí. Te lo cuento todo:'],NUEZ,36,600)
# etiqueta
tx,ty,tw,th=90,330,900,420
d.rounded_rectangle([tx,ty,tx+tw,ty+th],radius=40,fill=PAPEL)
d.ellipse([tx+40,ty+th/2-22,tx+84,ty+th/2+22],fill=ARENA)
f=fr(200); d.text((tx+150,ty+50),'12 €',font=f,fill=NUEZ)
P(d,tx+160,ty+290,['Cascanueces estriado','unos 20 cm · en tu color'],NUEZ,32,700,lh=1.25)
c=cut(SOLO,470); im=place(im,c,tx+tw-c.width-40,ty+th-c.height+60,shadow=False); d=ImageDraw.Draw(im)
items=['Pídelo antes del 22 de diciembre','Envío a toda España','Lo hacemos en el color que elijas']
y=830
for it in items:
    d.ellipse([90,y,90+52,y+52],fill=ABETO); check(d,90+12,y+12,PAPEL,28)
    P(d,170,y+4,[it],NUEZ,36,700); y+=82
im.save(OUT+'/5-reyes.jpg',quality=94)
# 6 CTA — abeto con chat
im=Image.new('RGB',(W,H),ABETO); d=ImageDraw.Draw(im)
T(d,W/2,120,[[('¿Lo quieres?',False)]],PAPEL,100,align='center')
P(d,W/2,250,['Mándame esta palabra por DM:'],PAPEL,36,600,align='center')
# burbuja usuaria (derecha)
f=nu(46,900); bw=d.textlength('CASCANUECES',font=f)+90
d.rounded_rectangle([W-90-bw,360,W-90,360+110],radius=55,fill=PAPEL)
d.text((W-90-bw+45,382),'CASCANUECES',font=f,fill=NUEZ)
# respuesta (izquierda)
lines=['¡Hola! Te enseño los','colores que tengo ahora']
d.rounded_rectangle([90,510,90+640,510+150],radius=50,fill=ARENA)
P(d,130,535,lines,NUEZ,34,700,lh=1.25)
c=cut(DUO,500); im=place(im,c,(W-c.width)//2,H-c.height-175,dark=True); d=ImageDraw.Draw(im)
draw_runs(d,W/2,H-150+40,[('@pigmentia.color',nu(28,800))],fill=PAPEL,align='center')
im.save(OUT+'/6-dm.jpg',quality=94)
