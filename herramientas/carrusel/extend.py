import sys, numpy as np
from PIL import Image, ImageFilter
def extend(path, left, right, top, bottom=0, seed=0):
    im=np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    h,w,_=im.shape
    rng=np.random.default_rng(seed)
    # horizontal: per-row edge median, smoothed vertically
    def edge(cols):
        e=np.median(im[:,cols,:],axis=1)  # h x 3
        k=31; pad=np.pad(e,((k,k),(0,0)),mode='edge')
        ker=np.ones(k)/k
        return np.stack([np.convolve(pad[:,c],ker,mode='same')[k:-k] for c in range(3)],1)
    L=edge(slice(0,12)); R=edge(slice(w-12,w))
    W=w+left+right
    out=np.zeros((h,W,3),np.float32)
    out[:,left:left+w]=im
    out[:,:left]=L[:,None,:]; out[:,left+w:]=R[:,None,:]
    # feather seam
    f=24
    for i in range(f):
        a=i/f
        out[:,left+i]=a*im[:,i]+(1-a)*L
        out[:,left+w-1-i]=a*im[:,w-1-i]+(1-a)*R
    # vertical top: replicate top rows median
    T=np.median(out[0:12],axis=0)  # W x 3
    kk=41; T=np.stack([np.convolve(np.pad(T[:,c],(kk,kk),mode='edge'),np.ones(kk)/kk,mode='same')[kk:-kk] for c in range(3)],1)
    top_block=np.repeat(T[None],top,0)
    seam=top_block.copy()
    full=np.concatenate([top_block,out],0)
    for i in range(f):
        a=i/f; full[top+i]=a*out[i]+(1-a)*T
    if bottom:
        B=np.median(full[-12:],axis=0)
        full=np.concatenate([full,np.repeat(B[None],bottom,0)],0)
    full+=rng.normal(0,1.6,full.shape)
    return Image.fromarray(np.clip(full,0,255).astype(np.uint8))
if __name__=='__main__':
    src,dst,l,r,t,b,ow,oh=sys.argv[1:9]
    img=extend(src,int(l),int(r),int(t),int(b))
    img=img.resize((int(ow),int(oh)),Image.LANCZOS)
    img.save(dst,quality=93)
