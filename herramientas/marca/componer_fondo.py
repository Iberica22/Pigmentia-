from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
R='/home/user/pigmentia-/'; F=R+'branding/fondos-navidad/'; Rc=R+'productos/fotos-2026-12-20/recortes/'
W,H=1080,1350
def comp(bgn,prod,h,base_y,out,warm=1.0):
    bg=Image.open(F+bgn).convert('RGBA').resize((W,H),Image.LANCZOS)
    p=Image.open(Rc+prod).convert('RGBA'); p=p.crop(p.getbbox()); p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
    x=(W-p.width)//2; y=base_y-p.height
    # sombra de contacto
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
    d.ellipse((x+20,base_y-22,x+p.width-20+60,base_y+26),fill=(30,15,8,170)); sh=sh.filter(ImageFilter.GaussianBlur(18)); bg.alpha_composite(sh)
    # sombra proyectada suave hacia la derecha
    a=p.split()[3].point(lambda v:v*60//255); s=Image.new('RGBA',p.size,(40,22,12,255)); s.putalpha(a)
    sh2=Image.new('RGBA',(W,H),(0,0,0,0)); sh2.paste(s,(x+35,y+10),s); bg.alpha_composite(sh2.filter(ImageFilter.GaussianBlur(28)))
    if warm!=1.0:
        r,g,b,al=p.split(); r=r.point(lambda v:min(255,int(v*warm))); b=b.point(lambda v:int(v/warm)); p=Image.merge('RGBA',(r,g,b,al))
    bg.alpha_composite(p,(x,y)); bg.convert('RGB').save(F+out,quality=95); return bg
a=comp('1-madera-luces.png','arbol-rojo.png',760,1180,'post-1-madera-luces.jpg',1.02)
b=comp('2-nordico.png','arbol-rojo.png',760,1200,'post-2-nordico.jpg')
c=comp('3-burdeos.png','arbol-beige.png',760,1180,'post-3-burdeos.jpg',1.03)
s=Image.new('RGB',(3*540+40,695),(255,255,255))
for i,im in enumerate([a,b,c]): s.paste(im.convert('RGB').resize((540,675)),(10+i*550,10))
s.save('/tmp/claude-0/s/987211542843/scratchpad/brand/comp.jpg')
