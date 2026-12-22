# Quadros pequeninos (painéis de boias e pás, reduzidos) pendurados na oliveira como bolas de Natal, sobre o plano enterra.mp4 (câmara fixa)
import subprocess, math, numpy as np, sys
from PIL import Image, ImageDraw, ImageEnhance
H='/home/claude/natal2/'; bo=Image.open(H+'t/bo.png').convert('RGB')
CR=[(113,264,225,422),(238,261,332,394),(348,261,444,397),(503,227,589,349),(612,268,704,398),(113,340,225,498),(238,356,332,489)]
PW,PH=40,56
pl=[]
for c in CR:
    p=bo.crop(c).resize((PW,PH),Image.LANCZOS); p=ImageEnhance.Brightness(p).enhance(1.08)
    q=Image.new('RGBA',(PW+8,PH+26),(0,0,0,0)); d=ImageDraw.Draw(q)
    d.line([(PW//2+4,0),(PW//2+4,20)],fill=(40,150,140,255),width=2)
    d.rectangle([3,19,PW+4,PH+22],fill=(60,40,25,255)); q.paste(p,(4,20)); pl.append(q)
POS=[(118,205),(182,140),(246,228),(306,158),(368,236),(428,150),(232,82),(338,88),(446,84),(540,98),(600,112),(150,96)]
W,Hh=834,1112; src=H+'ia/enterra.mp4'
rd=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{Hh}','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',H+'ia/oliveira-enfeites.tmp.mp4'],stdin=subprocess.PIPE)
n=0
while True:
    b=rd.stdout.read(W*Hh*3)
    if len(b)<W*Hh*3: break
    im=Image.frombuffer('RGB',(W,Hh),b).copy(); t=n/24
    for k,(x,y) in enumerate(POS):
        q=pl[k%len(pl)]; a=3.5*math.sin(1.6*t+k*1.3)
        big=Image.new('RGBA',(q.width*2,q.height*2),(0,0,0,0)); big.paste(q,(q.width//2,q.height)); r=big.rotate(a,resample=Image.BICUBIC,center=(q.width,q.height))
        im.paste(r,(x-q.width,y-q.height),r)
    wr.stdin.write(im.tobytes()); n+=1
    if len(sys.argv)>1 and n==60: im.save(H+'t/enf.png')
wr.stdin.close(); wr.wait(); import os; os.replace(H+'ia/oliveira-enfeites.tmp.mp4',H+'ia/oliveira-enfeites.mp4'); print(n)
