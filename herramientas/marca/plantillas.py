"""Plantillas de Instagram de Pigmentia (marca Tila, 18/12/2026).
Letra A (Shantell Sans) en titulares, letra C (Playpen Sans) en texto.
Regla de color: crema + chocolate + burdeos; Navidad suma dorado, Reyes suma azul."""
from PIL import Image, ImageDraw, ImageFont, ImageOps
import textwrap, os
D=os.path.dirname(os.path.abspath(__file__))
hx=lambda h:tuple(int(h[i:i+2],16) for i in (1,3,5))
CREMA,MADERA,CHOC,BURDEOS,DORADO,AZUL,ROSA=[hx(h) for h in ['#F7F0E5','#DDBF94','#5E4335','#8C2232','#C49A45','#6F93B8','#E8A9AE']]
def A(s,w=750): f=ImageFont.truetype(D+'/fuentes/shantell.ttf',s); f.set_variation_by_axes([w,60,0,0]); return f
def C(s,w=500): f=ImageFont.truetype(D+'/fuentes/playpen.ttf',s); f.set_variation_by_axes([w]); return f
LOGO=Image.open(D+'/logo-color-transparente.png'); LOGO_S=Image.open(D+'/logo-silueta-transparente.png')
def tila():
    return Image.open(D+'/tila-silueta.png')
def foto(path,w,h,radio=36,centro=(0.5,0.35)):
    f=ImageOps.fit(Image.open(path).convert('RGB'),(w,h),centering=centro); m=Image.new('L',(w,h),0)
    ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radio,fill=255); return f,m
def titular(d,x,y,l1,l2,acento=BURDEOS,size=84,ancho=None):
    f=A(size); d.text((x,y),l1,font=f,fill=CHOC); y2=y+int(size*1.15)
    d.text((x,y2),l2,font=f,fill=acento); w=d.textlength(l2,font=f)
    d.arc((x-6,y2+int(size*0.75),x+w+10,y2+int(size*1.35)),20,160,fill=BURDEOS,width=max(6,size//12))
    return y2+int(size*1.45)
def parrafo(d,x,y,txt,size=40,ancho=40,col=CHOC):
    for l in textwrap.wrap(txt,ancho): d.text((x,y),l,font=C(size),fill=col); y+=int(size*1.3)
    return y
def boton(d,x,y,txt,size=40):
    w=d.textlength(txt,font=C(size,700))+size*1.6
    d.rounded_rectangle((x,y,x+w,y+size*1.9),size,fill=BURDEOS); d.text((x+size*0.8,y+size*0.38),txt,font=C(size,700),fill=CREMA)
def logo(im,cx,y,ancho=300,silueta=False):
    L=(LOGO_S if silueta else LOGO); r=ancho/L.width; L=L.resize((ancho,int(L.height*r)),Image.LANCZOS); im.paste(L,(int(cx-ancho/2),y),L)
def estrellas(d,pts):
    for x,y,r in pts: d.regular_polygon((x,y,r),5,fill=DORADO)
def correo(d,W,H,s=28):
    for i in range(-s,W+s,2*s):
        c=BURDEOS if (i//(2*s))%2 else AZUL
        for yb in (0,H-22): d.polygon([(i,yb),(i+s,yb),(i+s+10,yb+22),(i+10,yb+22)],fill=c)
def contador(im,d,W,n,total):
    t=tila(); t=t.resize((64,int(64*t.height/t.width))); im.paste(t,(W-200,70),t)
    d.text((W-118,70),f'{n}/{total}',font=C(34,700),fill=CHOC)

def post(foto_path,l1,l2,texto,cta='Pídelo por mensaje',fondo=CREMA,acento=BURDEOS,temporada=None):
    W,H=1080,1350; im=Image.new('RGB',(W,H),fondo); d=ImageDraw.Draw(im)
    if temporada=='reyes': correo(d,W,H)
    y=titular(d,80,90,l1,l2,acento)
    f,m=foto(foto_path,W-160,700); im.paste(f,(80,y),m); y+=740
    y=parrafo(d,80,y,texto,ancho=44); boton(d,80,H-170,cta)
    logo(im,W-210,H-150,240)
    if temporada=='navidad': estrellas(d,[(930,110,22),(985,190,14),(880,185,12)])
    return im

def carrusel_portada(foto_path,l1,l2,gancho,fondo=CREMA,temporada=None):
    W,H=1080,1350; im=Image.new('RGB',(W,H),fondo); d=ImageDraw.Draw(im)
    if temporada=='reyes': correo(d,W,H)
    f,m=foto(foto_path,W-160,820); im.paste(f,(80,80),m)
    y=titular(d,80,940,l1,l2,size=92)
    d.text((80,H-95),gancho,font=C(36,600),fill=CHOC)
    ax,ay=W-150,H-72; d.line((ax,ay,ax+60,ay),fill=BURDEOS,width=8); d.polygon([(ax+76,ay),(ax+50,ay-20),(ax+50,ay+20)],fill=BURDEOS)
    logo(im,W-230,960,220)
    return im

def carrusel_interior(foto_path,titulo,texto,n,total,fondo=CREMA):
    W,H=1080,1350; im=Image.new('RGB',(W,H),fondo); d=ImageDraw.Draw(im)
    contador(im,d,W,n,total)
    d.text((80,70),titulo,font=A(70),fill=CHOC)
    f,m=foto(foto_path,W-160,860); im.paste(f,(80,190),m)
    parrafo(d,80,1090,texto,size=42,ancho=42)
    return im

def carrusel_cierre(pregunta,texto,cta='Pídelo por mensaje',fondo=MADERA):
    W,H=1080,1350; im=Image.new('RGB',(W,H),fondo); d=ImageDraw.Draw(im)
    t=tila(); t=t.resize((220,int(220*t.height/t.width))); im.paste(t,((W-220)//2,240),t)
    y=520
    for l in textwrap.wrap(pregunta,20):
        w=d.textlength(l,font=A(84)); d.text(((W-w)/2,y),l,font=A(84),fill=CHOC); y+=100
    y+=30
    for l in textwrap.wrap(texto,34):
        w=d.textlength(l,font=C(40)); d.text(((W-w)/2,y),l,font=C(40),fill=CHOC); y+=54
    bw=d.textlength(cta,font=C(44,700))+70; boton(d,(W-bw)/2,y+60,cta,44)
    logo(im,W/2,H-190,300)
    return im

def historia(foto_path,l1,l2,texto,cta,fondo=CREMA,temporada=None):
    W,H=1080,1920; im=Image.new('RGB',(W,H),fondo); d=ImageDraw.Draw(im)
    if temporada=='reyes': correo(d,W,H)
    y=titular(d,90,200,l1,l2,AZUL if temporada=='reyes' else BURDEOS,size=96)
    f,m=foto(foto_path,W-180,820); im.paste(f,(90,y+10),m); y+=870
    y=parrafo(d,90,y,texto,size=46,ancho=36)
    bw=d.textlength(cta,font=C(46,700))+74; boton(d,(W-bw)/2,y+50,cta,46)
    logo(im,W/2,H-260,280)
    return im
