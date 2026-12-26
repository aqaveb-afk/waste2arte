# «são mais fotos para o Instagram» (António, 26 dez 2026): 2 fotos novas do Bar da Eira (paelheira, carne na tábua); as outras 16 e o vídeo eram repetidos do lote de 23 dez.
import pg as P, os
from PIL import Image
P.N = '/home/claude/lugar/l23/'; P.O = P.N + 'out/'; O = P.O; T = 'BAR DA EIRA'
P.post('pael', 'eira-paelheira.jpg', .45, .42, 'Na paelheira, o almoço faz-se devagar.', T)
P.post('carne', 'eira-carne.jpg', .5, .5, 'Cortada à mão, pronta para o lume.', T)
S=Image.new('RGB',(360*3,450),'white')
for k,f in enumerate(['brasas','pael','carne']): S.paste(Image.open(O+f'post-{f}.jpg').resize((360,450)),(360*k,0))
S.save(O+'folha-l26.jpg',quality=85)
