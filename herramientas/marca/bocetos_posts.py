import sys; sys.path.insert(0,'/home/user/pigmentia-/herramientas/marca')
import plantillas as P
from PIL import Image, ImageDraw, ImageOps, ImageFilter
R='/home/user/pigmentia-/'; Rc=R+'productos/fotos-2026-12-20/recortes/'; O=R+'branding/bocetos-posts/'
W,H=1080,1350
def cut(name,h):
    im=Image.open(Rc+name).convert('RGBA'); im=im.crop(im.getbbox()); r=h/im.height; return im.resize((int(im.width*r),h),Image.LANCZOS)
def shadow(im,base,x,y,blur=30,op=90):
    sh=Image.new('RGBA',base.size,(0,0,0,0)); a=im.split()[3].point(lambda v:v*op//255)
    s=Image.new('RGBA',im.size,(40,20,15,255)); s.putalpha(a); sh.paste(s,(x+18,y+24),s)
    sh=sh.filter(ImageFilter.GaussianBlur(blur)); base.alpha_composite(sh); base.alpha_composite(im,(x,y))
TP=R+'branding/tila-poses/'
def pose(n,w):
    t=Image.open(TP+n+'-transparente.png'); return t.resize((w,int(w*t.height/t.width)),Image.LANCZOS)
def ctext(d,y,txt,f,col):
    w=d.textlength(txt,font=f); d.text(((W-w)/2,y),txt,font=f,fill=col)
# A: color a sangre
im=Image.new('RGBA',(W,H),P.BURDEOS+(255,)); d=ImageDraw.Draw(im)
ctext(d,70,'Árboles que no',P.A(92,800),P.CREMA); ctext(d,190,'pierden ni una hoja',P.A(92,800),P.CREMA)
t=cut('arbol-beige.png',880); shadow(t,im,(W-t.width)//2+90,320)
t=None
tl=pose('senalando',300); im.alpha_composite(tl,(10,H-tl.height-120))
d=ImageDraw.Draw(im); ctext(d,H-90,'impresos en 3D en mi taller',P.C(38,600),P.CREMA)
im.convert('RGB').save(O+'A-color-a-sangre.png')
# B: duelo
im=Image.new('RGBA',(W,H),P.CREMA+(255,)); d=ImageDraw.Draw(im)
d.rectangle((0,0,W//2,H),fill=P.BURDEOS); d.rectangle((W//2,0,W,H),fill=P.MADERA)
t1=cut('arbol-beige.png',860); t2=cut('arbol-rojo.png',860)
shadow(t1,im,W//4-t1.width//2,330); shadow(t2,im,3*W//4-t2.width//2,330)
d=ImageDraw.Draw(im)
f=P.A(78,800)
d.text((W//4-d.textlength('¿Bolitas',font=f)/2,70),'¿Bolitas',font=f,fill=P.CREMA)
d.text((3*W//4-d.textlength('¿o láminas?',font=f)/2,70),'¿o láminas?',font=f,fill=P.CHOC)
for x,txt,col in [(W//4,'A',P.CREMA),(3*W//4,'B',P.CHOC)]:
    d.ellipse((x-55,1215-55,x+55,1215+55),outline=col,width=7); d.text((x-d.textlength(txt,font=P.A(70))/2,1170),txt,font=P.A(70),fill=col)
tl=pose('sorpresa',190); im.alpha_composite(tl,(W//2-95,H-tl.height-40))
im.convert('RGB').save(O+'B-duelo.png')
# C: foto real a sangre
ph=ImageOps.fit(ImageOps.exif_transpose(Image.open(R+'productos/fotos-2026-12-20/08.jpg')).convert('RGB'),(W,H),centering=(0.5,0.6)).convert('RGBA')
grad=Image.new('L',(1,H)); 
for y in range(H): grad.putpixel((0,y),int(max(0,(y-H*0.55)/(H*0.45))*215))
g=grad.resize((W,H)); dark=Image.new('RGBA',(W,H),(40,25,18,255)); dark.putalpha(g); ph.alpha_composite(dark)
top=Image.new('L',(1,H))
for y in range(H): top.putpixel((0,y),0)
dk2=Image.new('RGBA',(W,H),(40,25,18,255)); dk2.putalpha(top.resize((W,H))); ph.alpha_composite(dk2)
d=ImageDraw.Draw(ph)
d.text((70,H-380),'La familia reno',font=P.A(96,800),fill=P.CREMA)
d.text((70,H-270),'ya está completa',font=P.A(96,800),fill=P.CREMA)
d.text((70,H-140),'¿Cuál es el tuyo: el pequeñito o el grandote?',font=P.C(38,600),fill=P.CREMA)
tl=pose('asomada',240); ph.alpha_composite(tl,(W-tl.width-30,H-tl.height+12))
ph.convert('RGB').save(O+'C-foto-a-sangre.png')
from PIL import Image as I
s=I.new('RGB',(3*540+40,695),(255,255,255))
for i,n in enumerate(['A-color-a-sangre','B-duelo','C-foto-a-sangre']): s.paste(I.open(O+n+'.png').resize((540,675)),(10+i*550,10))
s.save('/tmp/claude-0/s/987211542843/scratchpad/brand/bold.jpg')
