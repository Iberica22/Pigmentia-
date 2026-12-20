from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
R='/home/user/pigmentia-/'; F=R+'branding/fondos-navidad/'; Rc=R+'productos/fotos-2026-12-20/recortes/'
W,H=1080,1350
def comp(bgn,prod,h,base_y,out,warm=1.0):
    bg=Image.open(F+bgn).convert('RGBA').resize((W,H),Image.LANCZOS)
    p=Image.open(Rc+prod).convert('RGBA'); p=p.crop(p.getbbox()); p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
    x=(W-p.width)//2; y=base_y-p.height
    m=p.split()[3]
    # sombra ambiente amplia y suave
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
    d.ellipse((x+10,base_y-60,x+p.width+40,base_y+6),fill=(35,18,8,110)); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)))
    # sombra de contacto: elipse oscura justo bajo la base, tapada en parte por el producto
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
    d.ellipse((x+int(p.width*0.22),base_y-22,x+int(p.width*0.82),base_y+3),fill=(22,10,4,235)); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    # oclusión: oscurece un poco la parte baja del producto
    g=Image.linear_gradient('L').resize((p.width,p.height)).point(lambda v:max(0,(v-200)*2))
    dk=Image.new('RGBA',p.size,(20,10,5,255)); dk.putalpha(Image.composite(g,Image.new('L',p.size,0),m).point(lambda v:v*90//255))
    p=p.copy(); p.alpha_composite(dk)
    if warm!=1.0:
        r,g,b,al=p.split(); r=r.point(lambda v:min(255,int(v*warm))); b=b.point(lambda v:int(v/warm)); p=Image.merge('RGBA',(r,g,b,al))
    bg.alpha_composite(p,(x,y)); bg.convert('RGB').save(F+out,quality=95); return bg
a=comp('1-madera-luces.png','arbol-rojo.png',760,1180,'post-1-madera-luces.jpg',1.02)
b=comp('2-nordico.png','arbol-rojo.png',760,1200,'post-2-nordico.jpg')
c=comp('3-burdeos.png','arbol-beige.png',760,1180,'post-3-burdeos.jpg',1.03)
s=Image.new('RGB',(3*540+40,695),(255,255,255))
for i,im in enumerate([a,b,c]): s.paste(im.convert('RGB').resize((540,675)),(10+i*550,10))
s.save('/tmp/claude-0/s/987211542843/scratchpad/brand/comp.jpg')
