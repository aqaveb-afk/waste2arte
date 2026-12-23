# «reel» (António, 23 dez 2026, 19:04): vídeo do Bar da Eira à noite — lume, duas pessoas a aquecer as mãos, e a lua por cima das casas.
import pg as P, os, subprocess
P.N = '/home/claude/lugar/eira/'; P.O = P.N + 'out/'; os.makedirs(P.O, exist_ok=True)
P.GRADE = "curves=all='0/0.02 0.25/0.33 0.5/0.6 0.8/0.86 1/1'," + P.GRADE
P.MUS = '/home/claude/lalia-jornal/pipoca/kit/musica/06-piano-uplift-leberch.mp3'
N, O = P.N, P.O; T = 'BAR DA EIRA'; V = N + 'eira-lume-lua.mp4'
d = [4.6, 4.6, 4.4, 2.6]
c = [P.cena_video(1, V, 0.4, d[0], 330, 'Na eira, a noite começa à volta do lume.', T),
     P.cena_video(2, V, 5.6, d[1], 330, 'Conversa devagar, mãos ao calor.', T),
     P.cena_video(3, V, 14.0, d[2], 330, 'E, por cima das casas, a lua.', T),
     P.cena_fecho(4, d[3])]
print(P.juntar(c, d, P.MUS, O + 'reel-eira-lume.mp4', mss=0.3))
