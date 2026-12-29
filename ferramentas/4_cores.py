import json,re,sys
import numpy as np
from PIL import Image
src=open('ferramentas/3_distribuicao.py').read()
i=src.index("CN=['preto'");j=src.index("lst=[];fid={}");code=src[i:j]
# função de cor por pixel, a mesma usada no corpo
code=code[:code.index("def colors(im):")]
exec(code)
def kind(x):
    mx=x.max(1);mn=x.min(1);d=mx-mn;S=np.where(mx>0,d/np.maximum(mx,1e-6),0);R,Gn,B=x.T
    h=np.where(mx==R,((Gn-B)/np.maximum(d,1e-6))%6,np.where(mx==Gn,(B-R)/np.maximum(d,1e-6)+2,(R-Gn)/np.maximum(d,1e-6)+4))*60
    k=np.full(len(x),2);k[(S<.16)&(mx>.8)]=1;c=S>=.16
    k[c&((h<14)|(h>=342))]=6;k[c&(h>=14)&(h<42)]=5;k[c&(h>=42)&(h<68)]=4;k[c&(h>=68)&(h<165)]=7;k[c&(h>=165)&(h<255)]=8;k[c&(h>=255)&(h<342)]=9
    w=c&((h<50)|(h>=342));k[w&((mx<.55)|(S<.45))]=3;k[w&(S<.28)&(mx>.82)]=1;k[c&(h>=50)&(h<75)&((S<.4)|(mx<.45))]=3;k[c&(S<.25)&(h>=75)&(h<342)]=2;k[mx<.27]=0
    return k
def cols(a,m,t):
    x=a[m][:,:3]/255
    if len(x)<6:return ''
    n=np.bincount(kind(x),minlength=10)/len(x);return ''.join(str(i) for i in np.argsort(-n) if n[i]>=t)
def er(m,n):
    for _ in range(n):
        q=m.copy();q[1:]&=m[:-1];q[:-1]&=m[1:];q[:,1:]&=m[:,:-1];q[:,:-1]&=m[:,1:];q[0]=q[-1]=False;q[:,0]=q[:,-1]=False;m=q
    return m
def clean(p):
    im=Image.open('fontes/huashu-bird-sticker/'+p).convert('RGBA');im=im.crop(im.getchannel('A').getbbox());im.thumbnail((420,420))
    a=np.asarray(im,float);M=a[...,3]>200;x=a[...,:3]/255;mx=x.max(2);mn=x.min(2);wh=(mx>.72)&((mx-mn)<.16)
    inner=er(M,7);M=M&~(wh&~inner)
    ys,xs=np.where(M);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    return a[y0:y1,x0:x1],M[y0:y1,x0:x1]
def whole(p):
    a,M=clean(p);x=a[M][:,:3]/255;return np.bincount(kind(x),minlength=10)/len(x)
def parts(p):
    a,M=clean(p);H,W=M.shape
    up=M.copy();up[int(H*.55):]=False
    xs=np.where(up.sum(0)>1)[0];x0=xs[0]
    # bico: colunas finas a partir da ponta esquerda, até a cabeça engrossar
    col=np.array([up[:,x].sum() for x in range(W)]);headh=col[x0:x0+int(W*.35)].max()
    e=x0
    while e<x0+W*.35 and col[e]<headh*.36:e+=1
    e=max(e,x0+4)
    if '/Ramphastidae/' in p:e=x0+int(W*.2)
    b=up.copy();b[:,:x0]=False;b[:,x0+max(3,int((e-x0)*.85)):]=False
    h=up.copy();h[:,:e]=False;h[:,min(W,int(e+W*.17)):]=False
    ys=np.where(M[:,int(W*.3):int(W*.5)].any(1))[0]
    body=np.array([M[y].sum() for y in range(H)]);thick=[y for y in range(H) if body[y]>body.max()*.45];y1=max(thick)
    v=M.copy();v[:int(y1-(y1-min(thick))*.45)]=False;v[y1:]=False;v[:,int(W*.55):]=False
    x=a[M][:,:3]/255;return cols(a,b,.16),cols(a,h,.16),cols(a,v,.2),round(float((x@[.3,.59,.11]).mean())*100)
if __name__=='__main__':
    sp=json.load(open('trabalho/sp.json'));d=json.load(open('./aves.json'))
    fig={}
    import collections
    lst=[];seen={}
    # reconstrói a ordem dos desenhos
    bg=collections.defaultdict(list);fs={}
    for s in sp:
        if s['stk']:bg[s['sci'].split()[0]].append(s['stk']);fs.setdefault(s['fam'],s['stk'])
    P={};WH={}
    for s,b in zip(sp,d['b']):
        q=s['stk'] or (bg[s['sci'].split()[0]] or [fs.get(s['fam'])])[0]
        if q not in P:P[q]=parts(q)
        b[10:]=list(P[q])
        if q not in WH:
            w=whole(q);T=[.05,.07,.2,.12,.025,.025,.01,.04,.03,.04];WH[q]=''.join(str(max(1,min(9,int(round(v*14))))) if v>=t else '0' for v,t in zip(w,T))
        b[6]=WH[q]
    for b in d['b']:  # ajustes manuais de peso
        if b[0].startswith('Himantopus'):b[4]=170;b[5]='g'
        if b[0].startswith('Megascops') and b[5]=='':b[4]=120
    json.dump(d,open('./aves.json','w'),ensure_ascii=False,separators=(',',':'))
    N=lambda s:[CN[int(c)] for c in s]
    for n in('bico-de-lacre','sabiá-laranjeira','sabiá-poca','trinca-ferro','gaturamo-verdadeiro','pintassilgo','coleirinho','tucanuçu','quero-quero','garça-branca-grande','garça-branca-pequena','cardeal','cardeal-do-nordeste','bem-te-vi','anu-branco','pássaro-preto','cambacica','fim-fim','galinha-d\'água','bandoleta','colhereiro','talha-mar','sanhaço-frade','tiê-preto','bico-de-pimenta','saíra-militar','ararajuba','tempera-viola','bicudo','azulão','curió','guaxe'):
        b=next((b for b in d['b'] if b[1]==n),None)
        print(n,{CN[i]:int(c) for i,c in enumerate(b[6]) if c!='0'},'| bico',N(b[10]),'| cabeça',N(b[11]),'| barriga',N(b[12]),'| luz',b[13]) if b else print(n,'?')
    print(np.percentile([b[13] for b in d['b']],[10,25,40,50,60,75,90]))
