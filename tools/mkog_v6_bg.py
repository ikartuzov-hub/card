import numpy as np, cv2
L=cv2.imread('left.png').astype(np.float32); B=cv2.imread('bg.png').astype(np.float32)
s=cv2.minMaxLoc; best=(0,)
g=lambda a:a.astype(np.uint8)
t=g(L)[380:560,60:680]
for sc in np.arange(.6,1.0,.002):
    q=cv2.resize(g(B),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
    if q.shape[0]<180 or q.shape[1]<620: continue
    _,v,_,l=s(cv2.matchTemplate(q,t,cv2.TM_CCOEFF_NORMED))
    if v>best[0]: best=(v,sc,60-l[0],380-l[1])
print(best); _,sc,ox,oy=best
Q=cv2.resize(B,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); h,w=Q.shape[:2]; print(w,h)
W=np.zeros((630,1200,3),np.float32); W[:,:746]=L
end=min(1200,ox+w-2)
H=int(oy+314*sc)
# справа: продолжение кадра, дальше зеркало
def col(x):
    c=x-ox
    if c>w-3: c=2*(w-3)-c
    return c
grad=L[:,700:746].mean(1)
for x in range(746,1200):
    c=int(col(x)); y0=max(0,oy); n=min(630-y0,h-(y0-oy))
    W[:,x]=grad; W[y0:y0+n,x]=Q[y0-oy:y0-oy+n,c]
if oy>0:
    for y in range(oy,oy+70):
        a=(y-oy)/70; W[y,746:]=W[y,746:]*a+grad[y]*(1-a)
S=np.zeros_like(W); S[:,:746]=L
for x in range(746,1200): S[:,x]=L[:,745-(x-746)]
S=cv2.GaussianBlur(S,(0,0),6)
for y in range(0,300):
    a=1-np.clip((y-200)/90,0,1); W[y,746:]=W[y,746:]*(1-a)+S[y,746:]*a
# вода справа: чистая полоса моря с левого края кадра
sw=int(220*sc); x0=1200-sw; strip=Q[:, :sw]
yb=H-1; n=min(630-yb,h-(yb-oy)); st=strip[yb-oy:yb-oy+n]
al=np.clip(np.arange(sw)/60,0,1)[None,:,None]
W[yb:yb+n,x0:]=W[yb:yb+n,x0:]*(1-al)+st*al
# мягкий стык на 746
for x in range(706,746):
    a=(x-706)/40; c=x-ox; y0=max(0,oy); n=min(630-y0,h-(y0-oy)); W[300:y0+n,x]=W[300:y0+n,x]*(1-a)+Q[300-oy:y0-oy+n,c]*a
W=np.clip(W,0,255)
cv2.imwrite('bg_wide.png',W)
# фигура
C=cv2.imread('hero_cut.png',cv2.IMREAD_UNCHANGED).astype(np.float32); a=C[:,:,3]/255; rgb=C[:,:,:3]
core=(cv2.erode((a>.95).astype(np.uint8),np.ones((9,9)))).astype(np.uint8)
# цвет кромки берём изнутри фигуры — убирает зелёный отсвет бамбука
fill=cv2.inpaint(np.clip(rgb,0,255).astype(np.uint8),((core==0)&(a>.01)).astype(np.uint8),5,cv2.INPAINT_TELEA).astype(np.float32)
k=cv2.GaussianBlur(core.astype(np.float32),(0,0),2)[:,:,None]; rgb=rgb*k+fill*(1-k)
a=cv2.erode(a,np.ones((3,3)),iterations=1); a=cv2.GaussianBlur(a,(0,0),1.0)
rgb=rgb*np.array([1.05,.95,.95])*.95
f=.69; rgb=cv2.resize(rgb,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)
X=746-71; a=a[18:18+630,:1200-X]; rgb=rgb[18:18+630,:1200-X]
a[:,:3]=a[:,3:4]; rgb[:,:3]=rgb[:,3:4]
P=90; hh,ww=a.shape; a2=np.zeros((hh,P),np.float32); r2=np.zeros((hh,P,3),np.float32)
for d in range(P):
    dy=int(1.0*d+d*d/45); a2[dy:,P-1-d]=a[:hh-dy,d]; r2[dy:,P-1-d]=rgb[:hh-dy,d]
a2=cv2.GaussianBlur(a2,(0,0),.8)
a=np.hstack([a2,a]); rgb=np.hstack([r2,rgb]); X-=P
r=W[:,X:X+a.shape[1]]; W[:,X:X+a.shape[1]]=r*(1-a[:,:,None])+np.clip(rgb,0,255)*a[:,:,None]
cv2.imwrite('full.png',np.clip(W,0,255))
