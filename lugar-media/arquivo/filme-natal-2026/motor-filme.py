# Filme de Natal / fim de ano — Casas da Ilha no Lugar de Porto Covo (pedido do António, 21 dez 2026)
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__))+'/'; O=H+'out/'
R='/home/claude/waste2arte/lugar-media/'; A=R+'arquivo/'
BG=(16,24,32); BGX='0x101820'; CR=(243,238,228)
INTER='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
MUS=H+'musica-original-heygen.mp3'
ENC=['-r','30','-c:v','libx264','-crf','23','-preset','veryfast','-pix_fmt','yuv420p','-an']
LOOK="curves=all='0/0.015 0.5/0.515 1/0.985',eq=saturation=1.3:contrast=1.03,unsharp=5:5:0.45,vignette=PI/5.5,noise=alls=5:allf=t"
import numpy as np
def niveis(pil):
    a=np.asarray(pil.convert('L').resize((270,360))).ravel(); lo,hi=np.percentile(a,1.0)/255,np.percentile(a,99.5)/255
    lo=min(lo*0.75,0.12); hi=max(1-(1-hi)*0.75,0.80)
    pts=['0/0']+([f'{lo:.3f}/0'] if lo>0.01 else [])+([f'{hi:.3f}/1'] if hi<0.99 else [])+['1/1']
    return "curves=all='"+' '.join(pts)+"'"
def logo(sz,cor=CR,placa=True):
    L=Image.open(H+'logo-alpha.png'); w=int(sz*0.62); L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    k=Image.new('RGBA',(sz*4,sz*4),(0,0,0,0)); d=ImageDraw.Draw(k)
    if placa:
        d.ellipse([0,0,sz*4-1,sz*4-1],fill=BG+(120,)); d.ellipse([6,6,sz*4-7,sz*4-7],outline=cor+(230,),width=7)
    k=k.resize((sz,sz),Image.LANCZOS); t=Image.new('RGBA',L.size,cor+(0,)); t.putalpha(L)
    k.alpha_composite(t,((sz-L.width)//2,(sz-L.height)//2)); return k
WY=0; WH=1440
def jost(sz,w=300):
    f=ImageFont.truetype(H+'Jost.ttf',sz); f.set_variation_by_axes([w]); return f
def sp(d,t,y,f,gap,fill):
    w=sum(d.textlength(ch,font=f) for ch in t)+gap*(len(t)-1); x=(1080-w)/2
    for ch in t: d.text((x,y),ch,font=f,fill=fill,anchor='lm'); x+=d.textlength(ch,font=f)+gap
def texto(i,linhas):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); f=jost(60)
    y=1680-(len(linhas)-1)*40
    for l in linhas: d.text((540,y),l,font=f,fill=CR+(255,),anchor='mm'); y+=80
    p=O+f't{i}.png'; im.save(p); return p
def base():
    im=Image.new('RGB',(1080,1920),BG); d=ImageDraw.Draw(im)
    im.save(O+'base.png'); k=Image.new('RGBA',(1080,1920),(0,0,0,0)); k.alpha_composite(logo(96),(1080-96-34,720-48)); k.save(O+'knob.png')
def cena(i,src,ss,dur,frase,inner=False,cy=.5,cx=.5,foto=False,cru=False,g=1.0,ln=None,abre=False,larga=False,nv=True,quente=False,zoom=0.07,vz=0,zx=.5,zy=.5,nofade=False,magia=None):
    out=O+f'c{i:02d}.mp4'; t=texto(i,frase); n=int(round(dur*30))
    if larga:   # obra panorâmica: inteira, à largura, sobre preto (como numa parede)
        w0=Image.open(src).convert('RGB'); c=Image.new('RGB',(2160,2880),(0,0,0)); w0=w0.resize((2160,int(w0.height*2160/w0.width)),Image.LANCZOS); c.paste(w0,(0,(2880-w0.height)//2)); src=O+f'larga{i}.jpg'; c.save(src,quality=95)
    if foto: am=Image.open(src)
    else:
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss+(ln or dur)/2),'-i',src,'-frames:v','1']+(['-vf','crop=947:1152:66:213'] if inner else [])+[O+'am.png'],check=True); am=Image.open(O+'am.png')
    GR=niveis(am)+','+LOOK
    if not nv: GR=LOOK
    if quente: GR='colorbalance=rm=0.06:bm=-0.06:rh=0.03:bh=-0.04,'+GR.replace('saturation=1.3','saturation=1.1')
    if g!=1.0: GR=f'eq=gamma={g},'+GR
    if cru: GR='vignette=PI/5.5,noise=alls=5:allf=t'
    if foto:
        v=f"[0:v]scale=2160:2700:force_original_aspect_ratio=increase,crop=2160:2700:(iw-2160)*{cx}:(ih-2700)*{cy},zoompan=z='1+{zoom}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x{WH}:fps=30,{GR}[v]"
        ins=['-i',src]
    else:
        pre='crop=947:1152:66:213,' if inner else ''
        if ln: pre=f'trim=duration={ln},setpts={dur/ln:.4f}*(PTS-STARTPTS),minterpolate=fps=30:mi_mode=blend,'+pre
        v=f"[0:v]{pre}scale=1080:{WH}:force_original_aspect_ratio=increase,crop=1080:{WH}:(iw-1080)*{cx}:(ih-{WH})*{cy},fps=30,{GR}[v]"
        ins=['-ss',str(ss)]+([] if ln else ['-t',str(dur+0.2)])+['-i',src]
        if vz:   # zoom lento sobre vídeo, apontado a (zx,zy)
            v=v.replace(f"scale=1080:{WH}:force_original_aspect_ratio=increase,crop=1080:{WH}:(iw-1080)*{cx}:(ih-{WH})*{cy},fps=30,",
                        f"fps=30,scale=2160:{2*WH}:force_original_aspect_ratio=increase,crop=2160:{2*WH}:(iw-2160)*{cx}:(ih-{2*WH})*{cy},zoompan=z='1+{vz}*min(1,on/{n})':x='(iw-iw/zoom)*{zx}':y='(ih-ih/zoom)*{zy}':d=1:s=1080x{WH}:fps=30,")
    fc=(v+f";[1:v]loop=-1:1,fps=30[b];[b][v]overlay=0:{WY}:shortest=1[w];[2:v]loop=-1:1,fps=30,format=rgba,fade=t=in:st=0.35:d=0.6:alpha=1[t];"
        f"[w][t]overlay=0:0:shortest=1[wt];[3:v]loop=-1:1,fps=30,format=rgba[k];[wt][k]overlay=0:0:shortest=1,trim=duration={dur},fade=t=in:d=0.45:c={BGX},fade=t=out:st={dur-0.45}:d=0.45:c={BGX},format=yuv420p[o]")
    if abre:   # primeiro frame: imagem até baixo, logo + voto a 60 %; a barra escura sobe quando chega o texto
        ab=Image.new('RGBA',(1080,1920),(0,0,0,0)); k=logo(230,placa=False); ab.alpha_composite(k,(540-115,740)); d=ImageDraw.Draw(ab)
        d.text((540,1030),'Tudo de bom para 2027.',font=jost(66),fill=CR+(255,),anchor='mm'); ab.putalpha(ab.getchannel('A').point(lambda v:int(v*0.6))); 
        if abre=='limpo': ab=Image.new('RGBA',(1080,1920),(0,0,0,0))
        ab.save(O+'abre.png')
        Image.new('RGB',(1080,1920-WH),BG).save(O+'barra.png')
        v=f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{cx}:(ih-1920)*{cy},fps=30,{GR}[v]"
        fc=(v+f";[1:v]loop=-1:1,fps=30[b];[b][v]overlay=0:0:shortest=1[w0];[5:v]loop=-1:1,fps=30[br];[w0][br]overlay=x=0:y='1920-{1920-WH}*min(1,max(0,(t-2.0)/0.7))*(2-min(1,max(0,(t-2.0)/0.7)))':shortest=1[w];"
            f"[2:v]loop=-1:1,fps=30,format=rgba,fade=t=in:st=2.6:d=0.7:alpha=1[t];[w][t]overlay=0:0:shortest=1[wt];[3:v]loop=-1:1,fps=30,format=rgba,fade=t=in:st=2.6:d=0.7:alpha=1[k];"
            f"[wt][k]overlay=0:0:shortest=1[wk];[4:v]loop=-1:1,fps=30,format=rgba,fade=t=out:st=1.6:d=0.6:alpha=1[ab];[wk][ab]overlay=0:0:shortest=1,trim=duration={dur},fade=t=out:st={dur-0.45}:d=0.45:c={BGX},format=yuv420p[o]")
    extra=['-i',O+'abre.png','-i',O+'barra.png'] if abre else []
    if nofade: fc=fc.replace(f',fade=t=in:d=0.45:c={BGX}','')
    if magia:   # clarão dourado com estrelas sobre a janela da imagem, em vez do fundido a escuro
        if magia=='out': fc=fc.replace(f',fade=t=out:st={dur-0.45}:d=0.45:c={BGX}',''); fa=f'fade=t=in:st={dur-0.9}:d=0.85:alpha=1'
        else: fc=fc.replace(f',fade=t=in:d=0.45:c={BGX}',''); fa='fade=t=out:st=0.1:d=1.1:alpha=1'
        fc=fc.replace(',format=yuv420p[o]',f'[pm];[4:v]loop=-1:1,fps=30,format=rgba,{fa}[mg];[pm][mg]overlay=0:0:shortest=1,trim=duration={dur},format=yuv420p[o]')
        extra=['-i',O+'magia.png']
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-i',O+'base.png','-i',t,'-i',O+'knob.png']+extra+['-filter_complex',fc,'-map','[o]','-t',str(dur)]+ENC+[out+'.tmp.mp4'],check=True)
    os.replace(out+'.tmp.mp4',out); return out
def fim(i,dur):
    im=Image.new('RGB',(1080,1920),BG); d=ImageDraw.Draw(im)
    y=560
    for l in ['Obrigado por este ano.','','Que o próximo vos traga','o que por aqui não falta:','tempo, mar e vida.']:
        if l: d.text((540,y),l,font=jost(62),fill=CR,anchor='mm')
        y+=84 if l else 40
    k=logo(150,placa=False); im.paste(k,(540-75,1040),k)
    sp(d,'CASAS DA ILHA',1250,jost(44,400),12,CR)
    d.text((540,1314),'no Lugar de Porto Covo',font=jost(36),fill=(200,205,208),anchor='mm')
    d.text((540,1420),'Porto Covo · Alentejo · Trilho dos Pescadores',font=jost(30),fill=(150,160,168),anchor='mm')
    sp(d,'@CASASDAILHA.PORTOCOVO',1700,ImageFont.truetype(INTER,20),5,(150,160,168)); im.save(O+'fim.png')
    out=O+f'c{i:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',O+'fim.png','-vf',f'format=yuv420p,loop=-1:1,trim=duration={dur},fade=t=in:d=0.8:c={BGX},fade=t=out:st={dur-0.8}:d=0.8:c={BGX}']+ENC+[out+'.tmp.mp4'],check=True)
    os.replace(out+'.tmp.mp4',out); return out
N=A+'casas-da-ilha-noite-2026-12-17/'
S=[ # (src, ss, dur, frase, opções)
 (A+'praia-de-almograve-2026-12-21/almograve-video-2.mp4',3.0,4.8,['Há lugares','que não se procuram.'],{'abre':True}),
 (O+'mapa.mp4',0,5.0,['No Alentejo,','onde a terra acaba no mar.'],{'cru':True}),
 (A+'trilho-passadico-sul-2026-12-11/trilho-video-1.mp4',3.0,2.75,['Encontram-se pelo caminho.'],{'cy':.8}),
 (A+'praia-da-samoqueira-2026-12-12/samoqueira-video-1.mp4',23.0,2.75,['Primeiro, o mar.'],{}),
 (A+'farol-de-porto-covo-2026-12-11/farol-video-2.mp4',9.0,2.75,['Uma luz que não sai do sítio.'],{'cy':.45}),
 (R+'2026-12-14-reel.mp4',5.25,2.75,['Uma vila pequena,','que se acende devagar.'],{'inner':True,'ln':1.5}),
 (R+'2026-12-15-reel.mp4',3.25,2.75,['Do outro lado, o campo.'],{'inner':True,'g':1.1,'ln':1.5}),
 (R+'2026-12-07-reel.mp4',0.2,2.75,['Vizinhos sem pressa.'],{'inner':True,'ln':2.5}),
 (H+'limpo/A.mp4',0,2.75,['E, no meio de tudo,','um pequeno lugar.'],{'ln':1.25,'nv':False,'quente':True,'g':0.88}),
 (R+'2026-12-05-reel.mp4',5.25,2.75,['Um lago que guarda o céu.'],{'inner':True,'ln':1.5}),
 (N+'noite-02-oliveira-tabuas.jpg',0,2.75,['À volta de uma oliveira antiga.'],{'foto':True,'cy':.35,'g':1.22,'nv':False,'quente':True}),
 (H+'limpo/B.mp4',0,2.75,['Quando as casas se acendem,'],{'ln':2.2,'nv':False,'quente':True}),
 (R+'2026-12-01-reel.mp4',0.2,2.75,['quem veio de visita'],{'inner':True,'ln':2.5}),
 (N+'noite-01-rua-entre-casas.jpg',0,2.75,['ficou a fazer parte.'],{'foto':True,'cy':.6}),
 ('/home/claude/waste2arte/img/materia.jpg',0,2.75,['O mar devolve','o que lhe damos.'],{'foto':True,'cy':.6}),
 ('/home/claude/waste2arte/img/obra-17.jpg',0,2.75,['Alguém olhou duas vezes.'],{'foto':True,'larga':True,'nv':False}),
 ('/home/claude/waste2arte/img/obra-14.jpg',0,3.3,['Do lixo fez-se arte.','Waste 2 Arte, a nossa causa para 2027.'],{'foto':True,'larga':True,'nv':False}),
 (A+'praia-dos-aivados-2026-12-13/aivados-video-1.mp4',28.5,3.0,['O ano acaba como os dias aqui:','devagar.'],{'cy':.42}),
]
if __name__=='__main__':
    base(); so=[int(x) for x in sys.argv[1:]]
    cs=[]
    for i,(src,ss,dur,fr,op) in enumerate(S,1):
        if not so or i in so: cena(i,src,ss,dur,fr,**op)
        cs.append(O+f'c{i:02d}.mp4')
    if not so or 99 in so: fim(len(S)+1,4.3)
    cs.append(O+f'c{len(S)+1:02d}.mp4')
    open(O+'l.txt','w').write(''.join(f"file '{c}'\n" for c in cs))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'l.txt','-c','copy',O+'mudo.mp4'],check=True)
    D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',O+'mudo.mp4'],capture_output=True,text=True).stdout)
    subprocess.run(['ffmpeg','-v','error','-y','-i',O+'mudo.mp4','-i',MUS,'-filter_complex',f'[1:a]atrim=start=0.0:duration={D:.3f},asetpts=PTS-STARTPTS,volume=-1dB,afade=t=in:d=1.0,afade=t=out:st={D-3:.3f}:d=3[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{D:.3f}',O+'filme-natal-casas-da-ilha.mp4'],check=True)
    print(D)
