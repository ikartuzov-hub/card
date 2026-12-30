import numpy as np, cv2
f32=np.float32
B=cv2.imread('bg.png').astype(f32); L=cv2.imread('left.png').astype(f32)
sc=.70; Q=cv2.resize(B,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); h,w=Q.shape[:2]
ox=20-int(228*sc); oy=373-int(314*sc); HZ=373
W=np.zeros((630,1200,3),f32)
for x in range(1200):
    c=x-ox
    if c>w-3: c=2*(w-3)-c
    n=min(630-oy,h); W[oy:oy+n,x]=Q[:n,c]
# верх неба — плавный градиент из прежней картинки
g=cv2.GaussianBlur(L.mean(1,keepdims=True),(1,31),0)[:,0]
for y in range(0,oy+110):
    a=np.clip((y-oy)/110,0,1); W[y]=W[y]*a+g[y]*(1-a)
# вода справа: чистая полоса, строка за строкой подогнанная по тону к воде у острова
sw=int(222*sc); y0=HZ-1; n=min(630,oy+h)-y0
st=cv2.resize(Q[y0-oy:y0-oy+n,:sw],(230,n),interpolation=cv2.INTER_CUBIC); sw=230
ref=np.concatenate([W[y0:y0+n,655:745]],1).mean(1); cur=st.mean(1)
k=cv2.GaussianBlur(((ref+1)/(cur+1)).astype(f32)[:,None],(1,41),0)
st=st*k; x0=1200-sw
al=np.clip(np.arange(sw)/50,0,1)[None,:,None]
W[y0:y0+n,x0:]=W[y0:y0+n,x0:]*(1-al)+st*al
W=np.clip(W,0,255); cv2.imwrite('bg_wide.png',W.astype(np.uint8))
def clean(p,er=1):
    C=cv2.imread(p,-1).astype(f32); a=C[:,:,3]/255; rgb=C[:,:,:3]
    core=cv2.erode((a>.95).astype(np.uint8),np.ones((11,11)))
    fill=cv2.inpaint(rgb.astype(np.uint8),((core==0)&(a>.01)).astype(np.uint8),5,cv2.INPAINT_TELEA).astype(f32)
    kk=cv2.GaussianBlur(core.astype(f32),(0,0),2)[:,:,None]; rgb=rgb*kk+fill*(1-kk)
    a=cv2.erode(a,np.ones((3,3)),iterations=er); return rgb,cv2.GaussianBlur(a,(0,0),1.1)
H,ha=clean('orig_cut.png',2); C,ca=clean('cup_cut.png',2)
F=.69*760/960; X,Y=675,-18
# граница капюшона (родные пиксели оригинала)
edge=np.array([(200,83),(225,86),(262,112),(300,160),(328,210),(348,310),(372,400),(395,455),(440,540),(480,620),(505,685),(524,716),(500,765),(455,850),(405,920)],f32)/2+[0,820]
poly=np.vstack([[(100,700),],edge,[(960,1280),(960,0),(0,0),(0,700)]]).astype(np.int32)
keep=np.zeros(ha.shape,np.uint8); cv2.fillPoly(keep,[poly],255); keep=cv2.GaussianBlur(keep.astype(f32)/255,(0,0),1.2)
th=np.deg2rad(TH:=14); s=1.45*F; cs,sn=np.cos(th)*s,np.sin(th)*s
cx,cy=195,538                       # точка плеча у капюшона, кадр со стаканом
tx,ty=X+108*F,Y+866*F               # та же точка на нашей картинке
M=np.array([[cs,-sn,tx-cs*cx+sn*cy],[sn,cs,ty-sn*cx-cs*cy]],f32)
sl=cv2.warpAffine(C,M,(1200,630),flags=cv2.INTER_AREA); sa=cv2.warpAffine(ca,M,(1200,630),flags=cv2.INTER_LINEAR)
Mh=np.array([[F,0,X],[0,F,Y]],f32)
hb=cv2.GaussianBlur(H,(0,0),.6)
hr=cv2.warpAffine(hb,Mh,(1200,630),flags=cv2.INTER_LINEAR); hm=cv2.warpAffine(ha*keep,Mh,(1200,630))
# цвет рукава под цвет куртки
m1=(sa>.9)&(np.indices(sa.shape)[1]<800)&(np.indices(sa.shape)[0]>470)&(np.indices(sa.shape)[1]>620)
j=H[900:1250,20:150].reshape(-1,3); t=j.mean(0); c=sl[m1].mean(0); print('тон',t,c)
sl=(sl-c)*(j.std()/sl[m1].std())+t
xx=np.indices(sa.shape)[1]; sa=sa*(xx<930)
yy=np.indices(sa.shape)[0]; sa=np.where((yy<ty+3+(740-xx)*.25)&(xx>690),0,sa).astype(f32)
sh=cv2.GaussianBlur(cv2.warpAffine((keep*ha),Mh,(1200,630)),(0,0),7); sl=sl*(1-.45*sh[:,:,None])
tint=np.array([1.05,.95,.95])*.95
def put(W,r,a): return W*(1-a[:,:,None])+np.clip(r*tint,0,255)*a[:,:,None]
W=put(W,sl,sa); W=put(W,hr,hm)
cv2.imwrite('full.png',np.clip(W,0,255).astype(np.uint8))
