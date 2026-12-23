# «usa estas fotos para fazer vários post» (António, 23 dez 2026): 18 fotos (6 repetidas, 3 quase iguais da janela -> fica uma).
import pg as P, os
from PIL import Image
P.N = '/home/claude/lugar/l23/'; P.O = P.N + 'out/'; os.makedirs(P.O, exist_ok=True)
P.MUS = '/home/claude/lalia-jornal/pipoca/kit/musica/04-uplifting-piano-paulyudin.mp3'
O = P.O
T = 'PORTO COVO'
P.post('pel-1', 'pelicula-gaivota.jpg', .5, .47, 'Ao fim da tarde, até as gaivotas param para ver.', T)
P.post('pel-2', 'pelicula-farol.jpg', .5, .62, 'O farol às riscas, na ponta da falésia.', T)
P.post('pel-3', 'pelicula-caminho-mar.jpg', .5, .55, 'Um caminho de pedra que desce até ao mar.', T)
P.post('pel-4', 'pelicula-perfil-ilha.jpg', .5, .5, 'E a ilha, sempre lá ao fundo.', T)
P.story(O + 'post-pel-1.jpg', O + 'story-pel.jpg', 'NOVO NO FEED · DESLIZA')
T = 'CASAS DA ILHA'
P.post('lago-1', 'lago-celeiro.jpg', .32, .5, 'O dia acaba cor-de-rosa sobre o lago.', T)
P.post('lago-2', 'lago-ceu.jpg', .5, .72, 'O céu inteiro, dobrado na água.', T)
P.post('lago-3', 'lago-janela.jpg', .45, .62, 'Da mesa da cozinha, a mesma vista.', T)
P.post('lago-4', 'lago-fotografo.jpg', .5, .78, 'Há sempre quem pare para guardar o momento.', T)
P.story(O + 'post-lago-1.jpg', O + 'story-lago.jpg', 'NOVO NO FEED · DESLIZA')
T = 'BAR DA EIRA'
P.post('cao', 'eira-cao.jpg', .5, .42, 'Na eira, há sempre um lugar ao sol.', T)
P.story(O + 'post-cao.jpg', O + 'story-cao.jpg', 'NOVO NO FEED')
P.post('brasas', 'eira-brasas.jpg', .5, .6, 'Brasas acesas e o campo a perder de vista.', T)
P.story(O + 'post-brasas.jpg', O + 'story-brasas.jpg', 'NOVO NO FEED')
n=['pel-1','pel-2','pel-3','pel-4','lago-1','lago-2','lago-3','lago-4','cao','brasas']
S=Image.new('RGB',(360*5,450*2),'white')
for k,f in enumerate(n): S.paste(Image.open(O+f'post-{f}.jpg').resize((360,450)),(360*(k%5),450*(k//5)))
S.save(O+'folha-l23.jpg',quality=85)
