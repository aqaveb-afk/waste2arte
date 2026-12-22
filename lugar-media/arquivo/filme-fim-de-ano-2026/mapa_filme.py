# Cena do mapa: do Alentejo até Porto Covo, Ilha do Pessegueiro e Casas da Ilha (zoom contínuo). Mosaicos CARTO dark_nolabels (dados © OpenStreetMap).
import math, os, subprocess, time, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__))+'/'; T=H+'tiles/'
W,HH=1080,1440; ALVO=(37.8405,-8.7860); Z0,Z1=7.4,14.2
def xyf(lat,lon,L): n=2**L; return (lon+180)/360*n*256, (1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n*256
def tile(z,x,y):
    f=T+f'{z}_{x}_{y}.png'
    if not os.path.exists(f) or os.path.getsize(f)<100:
        subprocess.run(['curl','-s','-m','30','-A','LabAICasasDaIlha/1.0 (amazingportocovo@gmail.com)','-o',f,f'https://tile.openstreetmap.org/{z}/{x}/{y}.png'],check=True); time.sleep(.25)
    return cv2.imread(f)
MOS={}
def mosaico(L):   # máscara terra/mar do nível L (par), 2*W x 2*HH*... à volta do alvo
    if L in MOS: return MOS[L]
    cx,cy=xyf(*ALVO,L)
    x0,y0=cx-W/2-8,cy-HH/2-8; x1,y1=cx+W/2+8,cy+HH/2+8
    tx0,ty0,tx1,ty1=int(x0//256),int(y0//256),int(x1//256),int(y1//256); n=2**L
    M=np.zeros(((ty1-ty0+1)*256,(tx1-tx0+1)*256,3),np.uint8); M[:]=(223,211,170)
    for ty in range(ty0,ty1+1):
        for tx in range(tx0,tx1+1):
            if 0<=ty<n:
                t=tile(L,tx%n,ty)
                if t is not None: M[(ty-ty0)*256:(ty-ty0+1)*256,(tx-tx0)*256:(tx-tx0+1)*256]=t
    d=np.abs(M.astype(np.int16)-np.array((223,211,170))).sum(2)   # água OSM #aad3df (BGR)
    terra=(d>40).astype(np.uint8)*255
    terra=cv2.morphologyEx(terra,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); terra=cv2.morphologyEx(terra,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    MOS[L]=(terra,tx0*256,ty0*256); return MOS[L]
def nivel(z): return min(14,int(math.ceil(z)))
def frame(z):   # máscara terra (0..255) em 1080x1440; por dentro trabalha a metade (zoom z-1)
    zi=z-1; L=nivel(zi); s=2**(zi-L); M,ox,oy=mosaico(L); cx,cy=xyf(*ALVO,L); w,h=W//2,HH//2
    A=np.float32([[s,0,w/2-(cx-ox)*s],[0,s,h/2-(cy-oy)*s]])
    m=cv2.warpAffine(M,A,(w,h),flags=cv2.INTER_AREA if s<0.99 else cv2.INTER_LINEAR,borderValue=0)
    m=cv2.GaussianBlur(cv2.resize(m,(W,HH),interpolation=cv2.INTER_CUBIC),(0,0),2.2)
    return np.clip((m.astype(np.float32)-110)*6+128,0,255).astype(np.uint8)

SEA=np.array((34,26,17),np.float32); LAND=np.array((86,72,56),np.float32); CR=(243,238,228)   # BGR
def jost(sz,w=300):
    f=ImageFont.truetype(H+'Jost.ttf',sz); f.set_variation_by_axes([w]); return f
def rotulo(txt,sz,gap=0,w=300,cor=CR):
    f=jost(sz,w); d0=ImageDraw.Draw(Image.new('RGBA',(4,4))); tw=int(sum(d0.textlength(c,font=f) for c in txt)+gap*(len(txt)-1))+8
    im=Image.new('RGBA',(tw,int(sz*1.5)),(0,0,0,0)); d=ImageDraw.Draw(im); x=4
    for c in txt: d.text((x,im.height/2),c,font=f,fill=cor+(255,),anchor='lm'); x+=d.textlength(c,font=f)+gap
    return np.asarray(im).astype(np.float32)
def ponto(r):
    im=Image.new('RGBA',(r*8,r*8),(0,0,0,0)); ImageDraw.Draw(im).ellipse([0,0,r*8-1,r*8-1],fill=CR+(255,)); return np.asarray(im.resize((r*2,r*2),Image.LANCZOS)).astype(np.float32)
def cola(fr,sp,x,y,a):   # sprite RGBA (float) com canto em (x,y), opacidade a
    if a<=0.01: return
    x,y=int(round(x)),int(round(y)); h,w=sp.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(HH,y+h)
    if x1<=x0 or y1<=y0: return
    s=sp[y0-y:y1-y,x0-x:x1-x]; al=s[:,:,3:4]/255*a; fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-al)+s[:,:,2::-1]*al
def ramp(z,a,b,c=99,d=100):
    up=min(1,max(0,(z-a)/(b-a))); dn=min(1,max(0,(d-z)/(d-c))); return up*dn
def render(out,dur=5.6,logo=None):
    import filme
    knob=np.asarray(filme.logo(84)).astype(np.float32)
    L=[ # txt, lat, lon, sprite, lado, visibilidade(z), ponto?
     ('ALENTEJO',38.30,-7.95,rotulo('ALENTEJO',50,16),'c',(7.0,7.2,8.8,9.8),0),
     ('Sines',37.956,-8.869,rotulo('Sines',34),'r',(9.6,10.3,12.0,12.8),5),
     ('Vila Nova de Milfontes',37.724,-8.783,rotulo('Vila Nova de Milfontes',34),'r',(9.6,10.3,12.0,12.8),5),
     ('Porto Covo',37.8517,-8.7918,rotulo('Porto Covo',38),'r',(10.6,11.4,99,100),6),
     ('Ilha do Pessegueiro',37.8338,-8.7985,rotulo('Ilha do Pessegueiro',34),'l',(12.4,13.2,99,100),0),
     ('Casas da Ilha',37.8375,-8.7765,rotulo('Casas da Ilha',40,0,400),'r',(12.6,13.4,99,100),-1)]
    n=int(dur*30); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{HH}','-r','30','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    yy=np.linspace(0,1,HH,dtype=np.float32)[:,None,None]
    for i in range(n):
        t=i/30; u=min(1,max(0,(t-0.4)/3.6)); u=u*u*(3-2*u); z=Z0+(Z1-Z0)*u
        m=frame(z).astype(np.float32)[:,:,None]/255
        fr=SEA*(1-m)+LAND*(1+0.10*(0.5-yy))*m
        e=cv2.morphologyEx((m[:,:,0]*255).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype(np.float32)[:,:,None]/255
        fr=fr*(1-0.45*e)+np.array(CR[::-1],np.float32)*0.45*e
        cx,cy=xyf(*ALVO,z)
        for txt,la,lo,spr,lado,v,pt in L:
            a=ramp(z,*v); x,y=xyf(la,lo,z); x=W/2+x-cx; y=HH/2+y-cy; h,w=spr.shape[:2]
            if pt>0: cola(fr,ponto(pt),x-pt,y-pt,a)
            if pt<0: cola(fr,knob,x-42,y-42,a)
            off=56 if pt<0 else 18
            if lado=='r': cola(fr,spr,x+off,y-h/2,a)
            elif lado=='l': cola(fr,spr,x-w-22,y-h/2,a)
            else: cola(fr,spr,x-w/2,y-h/2,a)
        p.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    for L in range(6,15): m=mosaico(L); print(L,m[0].shape,flush=True)
    render(H+'out/mapa.mp4')
    for k,t in enumerate((0.2,1.6,2.6,3.4,5.2)): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',H+'out/mapa.mp4','-frames:v','1','-vf','scale=324:-1',H+f'out/m{k}.png'],check=True)
    S=Image.new('RGB',(5*326,432)); [S.paste(Image.open(H+f'out/m{k}.png'),(k*326,0)) for k in range(5)]; S.save(H+'out/mapa-folha.jpg',quality=88)
