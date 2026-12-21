# Remistura a agenda: nunca dois temas iguais/parecidos seguidos (regra de 20/12/2026). Temas em arquivo/roteiro/temas.json (por nome de ficheiro).
import json, random, copy, sys
R='/home/claude/waste2arte/lugar-media/'; P=R+'calendario.json'; DESDE=sys.argv[1]; FIXO=sys.argv[2]   # remistura de DESDE em diante; até FIXO (inclusive) não mexe
T={k:tuple(v) for k,v in json.load(open(R+'arquivo/roteiro/temas.json')).items()}
c=json.load(open(P)); D={e['data']:e for e in c}
F={'P1':['post1_url','post1_carrossel','story1_url','legenda_post1'],'REEL':['reel_url','titulo_reel','legenda_reel'],'P2':['post2_url','story2_url','legenda_post2']}
ORD=['P1','LAB','REEL','P2','CM']; KEY={'P1':'post1_url','LAB':'lab_url','REEL':'reel_url','P2':'post2_url','CM':'cm_url'}
slots=[(e['data'],t) for e in sorted(c,key=lambda e:e['data']) if e['data']>=DESDE for t in ORD if e.get(KEY[t])]
def lab(s):
    if s[1]=='LAB': return ('lab','lab')
    if s[1]=='CM': return ('cm','cm')
    return T[D[s[0]][KEY[s[1]]].split('/')[-1]]
L={s:lab(s) for s in slots}; mov=[s for s in slots if s[1] in F]; FIX={s for s in mov if s[0]<=FIXO or L[s][0]=='casas'}
PRIM={'aguia':'2027-01-29-post1.jpg','sam':'2027-02-02-post1.jpg'}  # entrada/mapa primeiro
def nome(s): return D[s[0]][KEY[s[1]]].split('/')[-1]
def cost(a):
    q=[('x','x')]+[L[a[s]] if s in a else L[s] for s in slots]; k=0
    for i in range(1,len(q)):
        (c1,p1),(c0,p0)=q[i],q[i-1]
        if c1==c0: k+=40
        if {c1,c0}=={'praia','mar'}: k+=3
        for d in (1,2,3,4):
            if i-d>=0 and q[i-d][1]==p1 and p1!='x': k+=[0,60,25,10,4][d]
        if i>=2 and q[i-2][0]==c1 and c1 in('receita','farol','lab','casas'): k+=6
        if i>=2 and c1=='praia' and q[i-1][0] in('praia','mar') and q[i-2][0] in('praia','mar'): k+=10
    inv={v:slots.index(s) for s,v in a.items()}
    for pl,f in PRIM.items():
        e=[inv[s] for s in mov if nome(s)==f]
        if e and any(inv[s]<e[0] for s in mov if L[s][1]==pl): k+=200
    for s in mov:
        if s[1]=='REEL' and L[s][0]=='praia':
            ps=[inv[j] for j in mov if j[1]=='P1' and L[j]==L[s]]
            if ps and inv[s]<min(ps): k+=15
    return k
random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 11); best=None
for rs in range(3):
    a={s:s for s in mov}; cur=cost(a); Tm=8.0
    for it in range(60000):
        t=random.choice(['P1','REEL','P2']); ss=[s for s in mov if s[1]==t and s not in FIX]
        if len(ss)<2: continue
        x,y=random.sample(ss,2); a[x],a[y]=a[y],a[x]; n=cost(a)
        if n<=cur or random.random()<2.718**((cur-n)/Tm): cur=n
        else: a[x],a[y]=a[y],a[x]
        Tm=max(0.05,Tm*0.9999)
    if best is None or cur<best[0]: best=(cur,dict(a))
k,a=best; print('antes',cost({s:s for s in mov}),'depois',k)
old=copy.deepcopy(D)
for s in mov:
    for f in F[s[1]]: D[s[0]].pop(f,None)
for s,it in a.items():
    for f in F[s[1]]:
        if f in old[it[0]]: D[s[0]][f]=old[it[0]][f]
json.dump(sorted(D.values(),key=lambda e:e['data']),open(P,'w'),ensure_ascii=False,indent=1)
print(' | '.join(f"{s[0][5:]} {s[1]} {(L[a[s]] if s in a else L[s])[0]}/{(L[a[s]] if s in a else L[s])[1]}" for s in slots))
