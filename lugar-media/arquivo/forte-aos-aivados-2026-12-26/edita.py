# «retira os cabos elétricos e coloca a relva na rua que está por trás» (António, 26 dez 2026)
import cv2, numpy as np, random
a=cv2.imread('o.png'); h,w=a.shape[:2]; random.seed(3); np.random.seed(3)
b=a.copy()
# 1a) postes: cada linha é refeita com a textura dos dois lados (espelhada), com passagem suave ao meio
def poste(x0,x1,y0,y1):
    n=x1-x0; L=b[y0:y1,x0-n:x0][:,::-1].astype(np.float32); R=b[y0:y1,x1:x1+n][:,::-1].astype(np.float32)
    t=np.clip((np.arange(n)-n*0.25)/(n*0.5),0,1)[None,:,None]; b[y0:y1,x0:x1]=(L*(1-t)+R*t).astype(np.uint8)
poste(318,366,1378,2008); poste(1236,1282,1280,1838)
m=np.zeros((h,w),np.uint8)
cv2.rectangle(m,(1204,1294),(1302,1318),255,-1); cv2.rectangle(m,(312,1376),(372,1434),255,-1)
g0=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32); loc=g0-cv2.medianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),21).astype(np.float32)
def pl(p,r=3,win=9):
    for (xa,ya),(xb,yb) in zip(p[:-1],p[1:]):
        n=int(max(abs(xb-xa),abs(yb-ya)))
        for i in range(n+1):
            x=int(round(xa+(xb-xa)*i/n)); y=int(round(ya+(yb-ya)*i/n))
            if not (0<=x<w): continue
            col=loc[max(0,y-win):y+win+1,x]; yy=max(0,y-win)+int(col.argmin())
            cv2.circle(m,(x,yy),r,255,-1)
pl([(0,1395),(160,1400),(318,1406)]); pl([(366,1404),(600,1409),(850,1404),(1100,1388),(1236,1373)],4,7); pl([(1282,1368),(1450,1338),(1635,1306)],4,7)
pl([(366,1408),(600,1418),(850,1418),(1100,1400),(1236,1384)],4,7); pl([(1282,1378),(1450,1350),(1635,1318)],4,7)
pl([(368,1414),(500,1470),(640,1527),(800,1565),(978,1606)]); pl([(1635,1398),(1500,1512),(1380,1612),(1284,1690)]); pl([(1214,1305),(1225,1380),(1236,1440)],3,6)
g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY); bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
ceu=np.zeros((h,w),bool); ceu[1270:1512]=True
m=m|((bh>12)&ceu).astype(np.uint8)*255; m=cv2.dilate(m,np.ones((3,3),np.uint8))
b=cv2.inpaint(b,m,3,cv2.INPAINT_TELEA)
# 2) rua -> relva (retalhos de relva da própria foto)
hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); B,G,R=[b[...,i].astype(int) for i in range(3)]
reg=np.zeros((h,w),bool); reg[1915:h,0:1150]=True
asf=(reg&(B>G+3)&(R<32)).astype(np.uint8)*255
asf=cv2.morphologyEx(asf,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); asf=cv2.morphologyEx(asf,cv2.MORPH_CLOSE,np.ones((61,61),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(asf); keep=np.zeros_like(asf)
for i in range(1,n):
    if st[i,cv2.CC_STAT_AREA]>6000: keep[lab==i]=255
perto=cv2.dilate(keep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(151,151)))>0
lancil=(perto&(hsv[...,2]>105)&(hsv[...,1]<95)).astype(np.uint8)*255; lancil=cv2.morphologyEx(lancil,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
rua=cv2.dilate(keep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)))|cv2.dilate(lancil,np.ones((17,17),np.uint8)); rua[:1905]=0; cv2.imwrite('m_rua.png',rua)
verde=(G>B+8)&(G>R+12)&(hsv[...,2]>38)&(rua==0); verde[:2000]=False
ps=64; srcs=[(y,x) for y in range(2000,h-ps,10) for x in range(0,w-ps,10) if verde[y:y+ps,x:x+ps].mean()>0.84]
print(len(srcs),'retalhos de relva; rua px',int((rua>0).sum()))
ys,xs=np.where(rua>0); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
T=np.zeros((y1-y0+ps,x1-x0+ps,3),np.float32); Wt=np.full(T.shape[:2],1e-4,np.float32)
r=np.minimum(np.arange(ps)+1,ps-np.arange(ps)).astype(np.float32); r=np.clip(r/14,0,1); k=np.outer(r,r)
st_=int(ps*0.62)
for yy in range(0,T.shape[0]-ps+1,st_):
    for xx in range(0,T.shape[1]-ps+1,st_):
        sy,sx=random.choice(srcs); p=b[sy:sy+ps,sx:sx+ps].astype(np.float32)
        if random.random()<.5: p=p[:,::-1]
        T[yy:yy+ps,xx:xx+ps]+=p*k[...,None]; Wt[yy:yy+ps,xx:xx+ps]+=k
T=(T/Wt[...,None]).clip(0,255).astype(np.uint8)[:y1-y0,:x1-x0]
c=b.copy(); soft=cv2.GaussianBlur(rua[y0:y1,x0:x1],(0,0),7).astype(np.float32)[...,None]/255
c[y0:y1,x0:x1]=(T*soft+c[y0:y1,x0:x1]*(1-soft)).astype(np.uint8)
cv2.imwrite('final.png',c); cv2.imwrite('a-ilha-sem-cabos-com-relva.jpg',c,[cv2.IMWRITE_JPEG_QUALITY,95])
cv2.imwrite('v.jpg',c[1250:,:],[cv2.IMWRITE_JPEG_QUALITY,90])
