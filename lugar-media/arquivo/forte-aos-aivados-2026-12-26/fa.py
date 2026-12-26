# «estas fotos foram tiradas entre o forte do pessegueiro e o princípio dos aivados» (António, 26 dez 2026): 5 fotos + 3 vídeos ao fim da tarde.
# Posição aproximada (o pin do Apple Maps não se conseguiu ler): 37.8205,-8.7958. Fotos quase iguais: ficou uma de cada par (regra de 12 dez).
import pg as P, mapa as M, os
from PIL import Image
P.N = '/home/claude/lugar/fa/'; P.O = P.N + 'out/'; os.makedirs(P.O, exist_ok=True)
K='/home/claude/lalia-jornal/pipoca/kit/musica/'
N, O = P.N, P.O; T = 'DO FORTE AOS AIVADOS'
P.MUS = K+'01-travel-piano-leberch.mp3'
P.post('fa-1', 'ilha-do-pessegueiro.jpg', .45, .5, 'A ilha, vista do lado sul, ao fim da tarde.', T)
P.post('fa-2', 'costa-dourada.jpg', .5, .72, 'A costa acende-se em dourado.', T)
P.post('fa-3', 'sol-sobre-o-mar.jpg', .52, .42, 'E o sol desenha um caminho no mar.', T)
M.cartao('forteaivados', T, (37.8300, -8.7900), 13, [M.LUG['vila'], M.LUG['forte'], M.LUG['aivados'], M.LUG['forteaivados'][:3]+(True,)], 'Onde fica: entre o Forte do Pessegueiro e a Praia dos Aivados.')
P.story(O + 'post-fa-1.jpg', O + 'story-fa.jpg', 'NOVO NO FEED · DESLIZA')
d = [4.4, 4.6, 4.6, 2.6]
c = [P.cena_video(1, N + 'v7174.mov', 0.3, d[0], 330, 'A Ilha do Pessegueiro, vista do lado sul.', T),
     P.cena_video(2, N + 'v7174.mov', 3.4, 4.4, 330, 'Chorão vermelho, rocha e mar.', T),
     P.cena_video(3, N + 'v7178.mov', 1.0, d[2], 330, 'Daqui até aos Aivados, é sempre assim.', T),
     P.cena_fecho(4, d[3])]
print(P.juntar(c, [4.4,4.4,4.6,2.6], P.MUS, O + 'reel-fa-ilha.mp4', mss=0.3))
P.MUS = K+'05-uplifting-piano-paulyudin-2.mp3'
d = [4.8, 4.4, 4.2, 2.6]
c = [P.cena_video(5, N + 'v7178.mov', 12.5, d[0], 330, 'O último sol do dia.', T),
     P.cena_video(6, N + 'v7181.mov', 0.3, d[1], 330, 'Um caminho de luz sobre o mar.', T),
     P.cena_video(7, N + 'v7181.mov', 4.6, d[2], 330, 'No Trilho dos Pescadores, o dia acaba assim.', T),
     P.cena_fecho(8, d[3])]
print(P.juntar(c, d, P.MUS, O + 'reel-fa-sol.mp4', mss=0.3))
S=Image.new('RGB',(360*4,450),'white')
for k,f in enumerate(['post-fa-1','post-fa-2','post-fa-3','post-mapa-forteaivados']): S.paste(Image.open(O+f+'.jpg').resize((360,450)),(360*k,0))
S.save(O+'folha-fa.jpg',quality=85)
