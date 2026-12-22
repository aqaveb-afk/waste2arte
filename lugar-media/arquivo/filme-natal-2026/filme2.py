# Filme de Natal 2 — «Nas Casas da Ilha, vive-se e sente-se» (pedido do António, 22 dez 2026): largar os ecrãs e vir para o campo.
# Usa o motor do filme de fim de ano (/home/claude/natal/filme.py). Planos de IA (HeyGen) em ia/; imagens reais do arquivo.
import sys, os, subprocess
sys.path.insert(0,'/home/claude/natal')
import filme as F
from PIL import Image, ImageDraw
H=os.path.dirname(os.path.abspath(__file__))+'/'; O=H+'out/'; F.O=O
F.LOOK=F.LOOK.replace('saturation=1.3','saturation=1.12')
F.MUS=H+'musica-natal-heygen.mp3'
R=F.R; IA=H+'ia/'
S=[
 (IA+'treno3.mp4',0.7,5.0,['Na noite de Natal,','alguém passou pela ilha.'],{'nv':False,'abre':'limpo','cx':0.45}),
 (IA+'cidade.mp4',0.3,4.5,['Longe dali, há crianças que só','vivem o Natal através de um ecrã.'],{'nv':False,'magia':'out'}),
 (IA+'garca2.mp4',1.4,3.8,['E se, por magia,','o trocassem pelo campo?'],{'nv':False,'magia':'in'}),
 (IA+'vacas3.mp4',0.6,3.4,['As cegonhas, entre as vacas,','sem pressa nenhuma.'],{'nv':False,'g':1.1,'vz':0.18,'zx':0.3,'zy':0.45}),
 (IA+'passadico.mp4',0.2,3.8,['Um caminho até onde a terra acaba','e a ilha começa.'],{'nv':False}),
 (IA+'plogging.mp4',0.6,3.6,['Na praia, apanharam','o que o mar devolveu.'],{'nv':False}),
 (IA+'oficina-casas.mp4',3.7,3.9,['E do lixo fizeram arte.'],{'nv':False,'g':1.05,'quente':True}),
 (R+'2026-12-14-reel.mp4',5.25,3.2,['Ao cair da noite, a aldeia','acendeu-se como um presépio.'],{'inner':True,'ln':1.6}),
 (H+'base/aerea.png',0,3.4,['E o Pai Natal desceu','nas Casas da Ilha.'],{'foto':True,'nv':False,'quente':True,'g':0.88,'zoom':0.45,'cy':0.3}),
 (IA+'pn-rua.mp4',0.5,3.8,['Veio a pé, entre as casas.'],{'nv':False}),
 (IA+'oliveira-enfeites.mp4',0.2,5.8,['Ao pé da oliveira, enterrou os ecrãs.','Na árvore, ficou a arte deles.'],{'nv':False,'g':1.1}),
]
def fim(i,dur):
    im=Image.new('RGB',(1080,1920),F.BG); d=ImageDraw.Draw(im); CR=F.CR
    d.text((540,400),'Aqui, as crianças são felizes',font=F.jost(46),fill=(200,205,208),anchor='mm'); d.text((540,462),'sem ecrãs.',font=F.jost(46),fill=(200,205,208),anchor='mm'); d.text((540,650),'Nas Casas da Ilha,',font=F.jost(74),fill=CR,anchor='mm'); d.text((540,750),'vive-se e sente-se.',font=F.jost(74),fill=CR,anchor='mm')
    k=F.logo(150,placa=False); im.paste(k,(540-75,900),k)
    F.sp(d,'CASAS DA ILHA',1110,F.jost(44,400),12,CR)
    d.text((540,1174),'no Lugar de Porto Covo',font=F.jost(36),fill=(200,205,208),anchor='mm')
    F.sp(d,'FELIZ NATAL',1330,F.jost(34,400),10,(200,205,208))
    d.text((540,1440),'Porto Covo · Alentejo · Trilho dos Pescadores',font=F.jost(30),fill=(150,160,168),anchor='mm')
    from PIL import ImageFont
    F.sp(d,'@CASASDAILHA.PORTOCOVO',1700,ImageFont.truetype(F.INTER,20),5,(150,160,168)); im.save(O+'fim.png')
    out=O+f'c{i:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',O+'fim.png','-vf',f'format=yuv420p,loop=-1:1,trim=duration={dur},fade=t=in:d=0.8:c={F.BGX},fade=t=out:st={dur-0.8}:d=0.8:c={F.BGX}']+F.ENC+[out],check=True)
def magia():
    import random, numpy as np
    random.seed(7); W,Hh=1080,F.WH
    yy,xx=np.mgrid[0:Hh,0:W]; r=np.hypot((xx-W/2)/W,(yy-Hh*0.45)/Hh); t=np.clip(r/0.75,0,1)[...,None]
    a=np.zeros((1920,W,4),np.uint8); a[:Hh,:,:3]=(np.array([255,250,232])*(1-t)+np.array([247,222,160])*t).astype(np.uint8); a[:Hh,:,3]=255
    im=Image.fromarray(a,'RGBA'); d=ImageDraw.Draw(im)
    for _ in range(46):
        x=random.randint(30,W-30); y=random.randint(30,Hh-30); s=random.choice([8,10,14,18,26,36]); c=(255,255,255,255) if s>12 else (255,244,205,255)
        d.polygon([(x,y-s),(x+s*.16,y-s*.16),(x+s,y),(x+s*.16,y+s*.16),(x,y+s),(x-s*.16,y+s*.16),(x-s,y),(x-s*.16,y-s*.16)],fill=c)
        d.ellipse([x-s*.22,y-s*.22,x+s*.22,y+s*.22],fill=(255,255,255,255))
    im.save(O+'magia.png')
if __name__=='__main__':
    F.base(); magia(); so=[int(x) for x in sys.argv[1:]]; cs=[]
    for i,(src,ss,dur,fr,op) in enumerate(S,1):
        if not so or i in so: F.cena(i,src,ss,dur,fr,**op)
        cs.append(O+f'c{i:02d}.mp4')
    if not so or 99 in so: fim(len(S)+1,5.0)
    cs.append(O+f'c{len(S)+1:02d}.mp4')
    open(O+'l.txt','w').write(''.join(f"file '{c}'\n" for c in cs))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'l.txt','-c','copy',O+'mudo.mp4'],check=True)
    D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',O+'mudo.mp4'],capture_output=True,text=True).stdout)
    subprocess.run(['ffmpeg','-v','error','-y','-i',O+'mudo.mp4','-i',F.MUS,'-filter_complex',f'[1:a]atrim=start=0.0:duration={D:.3f},asetpts=PTS-STARTPTS,volume=-1dB,afade=t=in:d=0.8,afade=t=out:st={D-3:.3f}:d=3[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{D:.3f}',O+'filme-natal-vive-se-e-sente-se.mp4'],check=True)
    print(D)
