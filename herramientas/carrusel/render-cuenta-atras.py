import sys; sys.path.insert(0,'/tmp/claude-0/s/987211542843/scratchpad/carrusel')
from slides import *
from PIL import ImageOps
OUT=sys.argv[1]
LAM=Image.open('lamina.png').convert('RGB')
def T(d,x,y,lines,fill,size,align='left',lh=1.05):
    for i,runs in enumerate(lines):
        draw_runs(d,x,y+i*size*lh,[(t,fr(size,it)) for t,it in runs],fill=fill,align=align)
def P(d,x,y,lines,fill,size=36,w=600,align='left',lh=1.3):
    for i,l in enumerate(lines): draw_runs(d,x,y+i*size*lh,[(l,nu(size,w))],fill=fill,align=align)
def paper(bg,img,cx,cy,w,angle=0):
    h=round(img.height*w/img.width); im=img.resize((w,h),Image.LANCZOS).convert('RGBA')
    sh=Image.new('RGBA',(w+120,h+120),(0,0,0,0)); ImageDraw.Draw(sh).rectangle([60,72,60+w,72+h],fill=(40,28,15,120))
    sh=sh.filter(ImageFilter.GaussianBlur(22)).rotate(angle,expand=True,resample=Image.BICUBIC)
    im=im.rotate(angle,expand=True,resample=Image.BICUBIC)
    bg=bg.convert('RGBA'); bg.alpha_composite(sh,(int(cx-sh.width/2),int(cy-sh.height/2))); bg.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
    return bg.convert('RGB')
def circle(d,cx,cy,r,col,text,tcol,size=40):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col); f=nu(size,900)
    tw=tracked_w(d,text,f,0.05); bb=f.getbbox('G'); tracked(d,cx-tw/2,cy-(bb[3]+bb[1])/2,text,f,tcol,0.05)
# 1 portada
im=Image.new('RGB',(W,H),CREMA); d=ImageDraw.Draw(im)
T(d,90,120,[[('«Mamá, ¿cuánto',False)],[('falta para ',False),('Reyes',True),('?»',False)]],NUEZ,96)
P(d,90,345,['Esta lámina se lo cuenta por ti.'],NUEZ,40,600)
im=paper(im,LAM,W/2,800,900,angle=-4); d=ImageDraw.Draw(im)
circle(d,W-160,330,95,ABETO,'GRATIS',PAPEL,36)
arrow_sticker(im,W-90,H-150-56,'DESLIZA',bg=PAPEL)
im.save(OUT+'/1-portada.jpg',quality=94)
# 2 cómo funciona
im=Image.new('RGB',(W,H),ABETO); d=ImageDraw.Draw(im)
T(d,90,120,[[('Así ',False),('funciona',True)]],PAPEL,96)
steps=[('1',['Imprímela en casa,','en un folio A4.']),('2',['Desde el 26 de diciembre,','colorea una estrella cada día.']),('3',['Cuando acaba la última…','¡llegan los Reyes!'])]
y=320
for n,ls in steps:
    d.ellipse([90,y,90+120,y+120],fill=ARENA); f=fr(72); tw=d.textlength(n,font=f); bb=f.getbbox(n)
    d.text((150-tw/2,y+60-(bb[1]+bb[3])/2),n,font=f,fill=NUEZ)
    P(d,250,y+10,ls,PAPEL,42,700,lh=1.25); y+=250
P(d,90,H-150-90,['11 estrellas, del 26 de diciembre al 5 de enero.','El 6, ya están aquí.'],CREMA,30,600)
im.save(OUT+'/2-como-funciona.jpg',quality=94)
# 3 de cerca
im=Image.new('RGB',(W,H),PAPEL); d=ImageDraw.Draw(im)
T(d,90,120,[[('Una estrella',False)],[('cada mañana',True)]],NUEZ,96)
z=LAM.crop((int(LAM.width*0.3),int(LAM.height*0.30),int(LAM.width*0.995),int(LAM.height*0.97))).resize((900,640),Image.LANCZOS)
m=Image.new('L',z.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,899,639],radius=40,fill=255)
im.paste(z,(90,360),m)
P(d,90,1040,['Así ven con sus propios ojos cuánto falta,','y se entretienen coloreando mientras llegan.'],NUEZ,36,600)
im.save(OUT+'/3-de-cerca.jpg',quality=94)
# 4 pídela
im=Image.new('RGB',(W,H),ARENA); d=ImageDraw.Draw(im)
T(d,W/2,120,[[('¿La quieres?',False)],[('Es gratis',True)]],NUEZ,100,align='center')
# comentario tipo Instagram
bx,by,bw,bh=140,390,800,150
d.rounded_rectangle([bx,by,bx+bw,by+bh],radius=40,fill=PAPEL)
d.ellipse([bx+30,by+35,bx+110,by+115],fill=SALVIA)
d.text((bx+140,by+30),'tú',font=nu(28,800),fill=NUEZ)
d.text((bx+140,by+66),'REYES',font=nu(52,900),fill=NUEZ)
# corazón simple

P(d,W/2,600,['Comenta REYES y te la mando','en PDF, lista para imprimir.'],NUEZ,40,700,align='center')
im=paper(im,LAM,W/2,980,620,angle=3); d=ImageDraw.Draw(im)
draw_runs(d,W/2,H-150+40,[('@pigmentia.color',nu(28,800))],fill=NUEZ,align='center')
im.save(OUT+'/4-pidela.jpg',quality=94)
