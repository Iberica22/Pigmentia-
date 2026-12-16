import sys; sys.path.insert(0,'.')
from slides import *
P='/home/user/pigmentia-/productos/cascanueces/'
OUT=sys.argv[1]
# 1 portada
im=cover('outpaint.png',(160,120,1660,1995))
im=grad(im,h=430,alpha=120)
d=ImageDraw.Draw(im)
f1=fr(74); f1i=fr(74,True)
draw_runs(d,W/2,118,[('El cascanueces de siempre,',f1)],align='center')
draw_runs(d,W/2,118+80,[('sin rojo ni dorado',f1i)],align='center')
f2=nu(36,600); draw_runs(d,W/2,118+80+112,[('Para su habitación (y para tu salón)',f2)],align='center')
arrow_sticker(im,W-90,H-150-56,'DESLIZA')
im.save(OUT+'/1-portada.jpg',quality=94)
# 2 textura y tamaño
im=cover(P+'foto-real-cerca.jpg',(60,0,1080,1275))
im=band(im,1010,H)
d=ImageDraw.Draw(im)
sticker(im,90,110,'FOTO REAL')
y=1040
draw_runs(d,90,y,[('Textura estriada, ',f1),('mate',f1i)])
draw_runs(d,90,y+96,[('Mide un palmo (unos 20 cm).',f2)])
draw_runs(d,90,y+96+46,[('Impreso en nuestro taller, pieza a pieza.',f2)])
im.save(OUT+'/2-textura.jpg',quality=94)
# 3 color
im=cover('out3.png',(66,280,1566,2155))
d=ImageDraw.Draw(im)
draw_runs(d,90,110,[('Elige el color: ',f1)])
draw_runs(d,90,110+80,[('el de su habitación',f1i)])
draw_runs(d,90,110+80+108,[('Arena, chocolate… tú decides.',f2)])
sticker(im,90,H-150-56,'RENO ESTRIADO · 5 €',bg=PAPEL)
im.save(OUT+'/3-color.jpg',quality=94)
# 4 reyes y precio
im=cover('out4.png',(220,300,1620,2050))
im=band(im,1030,H,fade=60)
d=ImageDraw.Draw(im)
y=1045
draw_runs(d,90,y,[('¿Llega antes de ',f1),('Reyes',f1i),('?',f1)])
draw_runs(d,90,y+96,[('Sí, si lo pides antes del 22 de diciembre.',f2)])
draw_runs(d,90,y+96+46,[('Envío a toda España.',f2)])
price(im,W-90-90,830,'12 €')
im.save(OUT+'/4-reyes.jpg',quality=94)
# 5 cierre
im=Image.new('RGB',(W,H),CREMA)
ph=Image.open('out3.png').convert('RGB').crop((380,700,1340,1900)).resize((560,700),Image.LANCZOS)
m=Image.new('L',ph.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,559,699],radius=280,fill=255)
im.paste(ph,((W-560)//2,110),m)
d=ImageDraw.Draw(im)
y=110+700+60
draw_runs(d,W/2,y,[('¿Lo quieres?',f1)],align='center')
draw_runs(d,W/2,y+92,[('Escríbeme ',f2),('CASCANUECES',nu(36,800)),(' por DM',f2)],align='center')
draw_runs(d,W/2,y+92+46,[('y te enseño los colores.',f2)],align='center')
draw_runs(d,W/2,H-150-30,[('@pigmentia.color',nu(26,700))],align='center')
im.save(OUT+'/5-cierre.jpg',quality=94)
