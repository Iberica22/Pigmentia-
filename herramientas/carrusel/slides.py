from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD='/tmp/claude-0/s/987211542843/scratchpad/fonts/'
CREMA=(243,225,208); PAPEL=(251,246,239); ARENA=(216,173,138); NUEZ=(74,59,47); ABETO=(104,97,64); SALVIA=(163,172,146)
W,H=1080,1350
def fr(size,italic=False,wght=600):
    f=ImageFont.truetype(FD+('fraunces-it.ttf' if italic else 'fraunces.ttf'),size)
    f.set_variation_by_axes([min(144,size),wght,100,0]); return f
def nu(size,wght=600):
    f=ImageFont.truetype(FD+'nunito.ttf',size)
    f.set_variation_by_axes([wght,100,12,500]); return f
def runs_width(d,runs):
    return sum(d.textlength(t,font=f) for t,f in runs)
def draw_runs(d,x,y,runs,fill=NUEZ,align='left'):
    w=runs_width(d,runs)
    if align=='center': x=x-w/2
    for t,f in runs:
        d.text((x,y),t,font=f,fill=fill); x+=d.textlength(t,font=f)
    return w
def tracked(d,x,y,text,font,fill,track=0.06):
    for ch in text:
        d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+font.size*track
    return x
def tracked_w(d,text,font,track=0.06):
    return sum(d.textlength(c,font=font)+font.size*track for c in text)-font.size*track
def sticker(img,x,y,text,bg=PAPEL,fg=NUEZ,size=25,align='left'):
    d=ImageDraw.Draw(img); f=nu(size,800)
    tw=tracked_w(d,text,f); bw=tw+52; bh=size+30
    if align=='center': x=x-bw/2
    if align=='right': x=x-bw
    d.rounded_rectangle([x,y,x+bw,y+bh],radius=bh/2,fill=bg)
    asc=f.getbbox('A')[1]; capH=f.getbbox('A')[3]-asc
    tracked(d,x+26,y+(bh-capH)/2-asc,text,f,fg)
    return bw,bh
def price(img,cx,cy,text,sub=None,r=90):
    d=ImageDraw.Draw(img)
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=ABETO)
    f=fr(64,wght=600); w=d.textlength(text,font=f)
    bb=f.getbbox(text); hh=bb[3]-bb[1]
    oy=-14 if sub else 0
    d.text((cx-w/2,cy-hh/2-bb[1]+oy),text,font=f,fill=PAPEL)
    if sub:
        fs=nu(22,800); sw=tracked_w(d,sub,fs,0.06); tracked(d,cx-sw/2,cy+30,sub,fs,PAPEL,0.06)
def cover(path,box=None):
    im=Image.open(path).convert('RGB')
    if box: im=im.crop(box)
    r=max(W/im.width,H/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2
    return im.crop((x,y,x+W,y+H))
def grad(img,top=True,h=520,color=PAPEL,alpha=235,bottom=False):
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); px=ov.load()
    for i in range(h):
        a=int(alpha*(1-i/h)**1.6)
        yy=i if not bottom else H-1-i
        for xx in range(W): px[xx,yy]=color+(a,)
    return Image.alpha_composite(img.convert('RGBA'),ov).convert('RGB')
def band(img,y0,y1,color=CREMA,fade=90,top_fade=True):
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.rectangle([0,y0,W,y1],fill=color+(255,))
    for i in range(fade):
        a=int(255*(i/fade)**1.3)
        yy=(y0-fade+i) if top_fade else (y1+fade-i)
        d.line([(0,yy),(W,yy)],fill=color+(a,))
    return Image.alpha_composite(img.convert('RGBA'),ov).convert('RGB')
def arrow_sticker(img,xr,y,text,bg=CREMA,fg=NUEZ,size=25):
    d=ImageDraw.Draw(img); f=nu(size,800)
    tw=tracked_w(d,text,f); aw=34; bw=tw+52+aw+14; bh=size+30; x=xr-bw
    d.rounded_rectangle([x,y,x+bw,y+bh],radius=bh/2,fill=bg)
    asc=f.getbbox('A')[1]; capH=f.getbbox('A')[3]-asc
    tracked(d,x+26,y+(bh-capH)/2-asc,text,f,fg)
    ax=x+26+tw+14; cy=y+bh/2
    d.line([(ax,cy),(ax+aw,cy)],fill=fg,width=4)
    d.line([(ax+aw-11,cy-10),(ax+aw,cy)],fill=fg,width=4); d.line([(ax+aw-11,cy+10),(ax+aw,cy)],fill=fg,width=4)
