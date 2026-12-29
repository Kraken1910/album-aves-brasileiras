import json,csv,glob,sys,re,colorsys,collections,os,math,subprocess
import numpy as np
from PIL import Image
sys.path.insert(0,'ferramentas');import geo
O='./';os.makedirs(O+'fig',exist_ok=True);os.makedirs(O+'uf',exist_ok=True)
sp=json.load(open('trabalho/sp.json'));ST='fontes/huashu-bird-sticker/'
bygen=collections.defaultdict(list)
for s in sp:
    if s['stk']:bygen[s['sci'].split()[0]].append(s['stk'])
famstk={}
for s in sp:
    if s['stk']:famstk.setdefault(s['fam'],s['stk'])
for s in sp:
    s['near']=0
    if not s['stk']:s['near']=1;l=bygen[s['sci'].split()[0]];s['stk']=l[0] if l else famstk.get(s['fam'])
AL={'Troglodytes musculus':'Troglodytes aedon','Tyto furcata':'Tyto alba','Anthus chii':'Anthus lutescens','Urubitinga coronata':'Buteogallus coronatus','Trogon chrysochloros':'Trogon rufus','Saucerottia viridigaster':'Amazilia viridigaster','Elliotomyia chionogaster':'Amazilia chionogaster','Hydropsalis heterura':'Setopagis heterura'}
MR={k.strip():v.split(',') for k,v in (l.split('=') for l in '''Myiodynastes maculatus=Myiodynastes solitarius
Tityra cayana=Tityra braziliensis
Xenops rutilans=Xenops rutilus
Xenops minutus=Xenops genibarbis
Nengetus cinereus=Xolmis cinereus
Basileuterus culicivorus=Basileuterus auricapilla,Basileuterus hypoleucus
Loriotus cristatus=Islerothraupis cristata
Loriotus luctuosus=Islerothraupis luctuosa
Hirundinea ferruginea=Hirundinea bellicosa
Diopsittaca nobilis=Diopsittaca cumanensis
Stilpnia cayana=Tangara flava,Tangara cayana
Ramphastos vitellinus=Ramphastos culminatus,Ramphastos ariel
Ramphastos tucanus=Ramphastos cuvieri
Myiopagis caniceps=Myiopagis cinerea
Celeus torquatus=Celeus occidentalis,Celeus tinnunculus
Psarocolius bifasciatus=Psarocolius yuracares
Deconychura longicauda=Deconychura pallida
Himantopus melanurus=Himantopus himantopus
Urubitinga coronata=Buteogallus coronatus
Herpsilochmus frater=Herpsilochmus scapularis
Dendroma erythroptera=Philydor erythropterum
Dendroma rufa=Philydor rufum
Elaenia obscura=Elaenia sordida
Guyramemua affine=Guyramemua affinis
Hylophilus muscicapinus=Hylophilus griseiventris
Lophornis chalybeus=Lophornis verreauxii
Epinecrophylla ornata=Epinecrophylla hoffmannsi
Pteroglossus bitorquatus=Pteroglossus sturmii
Pteroglossus inscriptus=Pteroglossus humboldti
Rhynchocyclus olivaceus=Rhynchocyclus aequinoctialis
Sakesphoroides cristatus=Sakesphorus cristatus
Phylloscartes eximius=Pogonotriccus eximius
Tolmomyias flaviventris=Tolmomyias viridiceps
Granatellus pelzelni=Granatellus paraensis
Selenidera reinwardtii=Selenidera langsdorffii
Tunchiornis ochraceiceps=Tunchiornis luteifrons
Eubucco richardsoni=Eubucco aurantiicollis
Laterallus fasciatus=Porzana fasciata
Conopophaga aurita=Conopophaga snethlageae
Stigmatura napensis=Stigmatura bahiae
Clibanornis obscurus=Clibanornis rubiginosus
Willisornis vidua=Willisornis nigrigula
Willisornis poecilinotus=Willisornis nigrigula
Caracara plancus=Caracara cheriway
Pionites leucogaster=Pionites xanthurus,Pionites xanthomerius
Trogon surrucura=Trogon aurantius
Thraupis ornata=Tangara ornata
Aburria cumanensis=Pipile grayi
Knipolegus orenocensis=Knipolegus sclateri
Chionomesa lactea=Amazilia bartletti
Crax fasciolata=Crax pinima
Stilpnia peruviana=Tangara peruviana
Myrmotherula axillaris=Myrmotherula luctuosa
Colaptes campestris=Colaptes campestroides
Contopus cinereus=Contopus bogotensis
Contopus bogotensis=Contopus bogotensis
Cichlocolaptes leucophrus=Cichlocolaptes holti
Pachyramphus polychopterus=Pachyramphus griseigularis
Pachyramphus viridis=Pachyramphus griseigularis
Saltator coerulescens=Saltator olivascens
Picumnus limae=Picumnus fulvescens
Galbula albirostris=Galbula chalcocephala
Limnoctites sulphuriferus=Cranioleuca sulphurifera
Amazona autumnalis=Amazona diadema
Piranga flava=Piranga hepatica'''.split('\n'))}
NE='BA PE PB CE RN PI MG SE AL'
EX={'Columba livia':'AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO','Estrilda astrild':'AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO','Urubitinga coronata':'RS SC PR SP MG GO DF MT MS BA TO MA PI','Laterallus flaviventer':'PA AP MA CE PE AM RR MT','Laterallus fasciatus':'AC AM','Hydropsalis heterura':'RR AM','Elliotomyia chionogaster':'MT MS','Saucerottia viridigaster':'RR','Crypturellus zabele':NE,'Ortalis remota':'SP','Ortalis ruficeps':'PA MA TO','Neomorphus squamiger':'PA','Phaethornis maranhaoensis':'MA PI TO','Phaethornis margarettae':'BA ES PE AL','Campylopterus calcirupicola':'MG BA GO TO','Campylopterus diamantinensis':'MG','Campylopterus obscurus':'PA MA TO','Chrysuronia rondoniae':'RO AM','Psophia interjecta':'PA','Psophia napensis':'AM','Laterallus spilopterus':'RS','Anous stolidus':'PE RN','Anous minutus':'PE RN','Gygis alba':'PE ES','Phaethon lepturus':'PE BA','Elaenia ridleyana':'PE','Fregata minor':'ES','Fregata trinitatis':'ES','Pterodroma arminjoniana':'ES','Circus cinereus':'RS','Megascops usta':'AM AC','Megascops stangiae':'PA','Megascops ater':'PA MA','Megascops alagoensis':'AL PE','Trogon muriciensis':'AL','Nystalus striatipectus':'MS MT','Nystalus torridus':'PA MA','Pteroglossus flavirostris':'AM','Pteroglossus mariae':'AM AC RO','Picumnus undulatus':'RR','Picumnus buffonii':'AP PA','Picumnus pernambucensis':'PE AL PB','Piculus paraensis':'PA MA','Piculus polyzonus':'ES BA RJ MG','Piculus capistratus':'AM RR PA','Piculus laemostictus':'AM AC RO MT PA','Pyrrhura anerythra':'PA','Pyrrhura pallescens':'AM MT PA','Epinecrophylla pyrrhonota':'AM','Epinecrophylla dentei':'AM MT RO','Myrmotherula oreni':'AC','Myrmotherula heteroptera':'AC AM','Myrmotherula fluminensis':'RJ','Formicivora littoralis':'RJ','Sakesphoroides cristatus':NE,'Thamnophilus capistratus':NE,'Myrmoborus berlepschi':'AM','Myrmoborus stictopterus':'AM','Pyriglena similis':'PA','Pyriglena pernambucensis':'PE AL','Percnostola subcristata':'AM RR PA','Sciaphylax pallens':'RO MT PA','Melanopareia bitorquata':'MT','Hylopezus dilutus':'AM','Sclerurus peruvianus':'AC AM RO','Dendrocincla atrirostris':'AC RO MT AM','Dendrocincla taunayi':'PE AL','Dendrexetastes devillei':'AC AM RO','Dendrexetastes paraensis':'PA MA','Dendrocolaptes radiolatus':'AM','Dendrocolaptes juruanus':'AM AC RO','Dendrocolaptes concolor':'AM RO MT PA','Dendrocolaptes ridgwayi':'PA MT','Dendrocolaptes retentus':'PA','Dendrocolaptes medius':'PA MA','Dendrocolaptes transfasciatus':'PA','Xiphocolaptes carajaensis':'PA','Campylorhamphus sanus':'AM RR','Campylorhamphus gyldenstolpei':'AM','Lepidocolaptes wagleri':'MG BA PI','Lepidocolaptes layardi':'PA MA','Cinclodes espinhacensis':'MG','Clibanornis obscurus':'AM PA MT MA','Clibanornis watkinsorum':'AC','Automolus cervicalis':'RR AP AM PA','Chiroxiphia regina':'AM PA','Schiffornis amazonum':'AC AM RO','Mionectes amazonus':'AC','Phylloscartes chapmani':'RR','Tolmomyias sucunduri':'AM','Poecilotriccus albifacies':'AC','Phyllomyias weedeni':'AC','Tyrannus monachus':'RR AP PA AM','Guyramemua affine':'MT GO DF MG MS TO BA MA PI','Cyphorhinus transfluvialis':'AM','Cyphorhinus modulator':'AC AM RO','Cyphorhinus interpositus':'MT PA','Cyphorhinus griseolateralis':'PA','Polioptila innotata':'RR','Polioptila atricapilla':NE+' MA','Polioptila parvirostris':'AC','Polioptila paraensis':'PA MT RO','Polioptila attenboroughi':'RO AM','Polioptila facilis':'AM RR','Catharus aurantiirostris':'RR','Turdus murinus':'RR','Sturnus vulgaris':'RS','Carduelis carduelis':'RS','Arremon polionotus':'MS MT GO','Caryothraustes brasiliensis':'RJ ES BA MG PE AL','Sporophila iberaensis':'MS MT RS','Paroaria xinguensis':'PA MT','Paroaria cervicalis':'MT RO','Elaenia obscura':'SP RJ MG ES PR SC RS','Patagioenas fasciata':'RR','Lophornis cf. delattrei':'AC'}
# ---- traits AVONET
A={r['Species1']:(i,r) for i,r in enumerate(csv.DictReader(open('fontes/r_AVONET_Explorer_ivan-horoshko/data/AVONET1_BirdLife.csv')))}
D='fontes/r_AVONET_Explorer_ivan-horoshko/public/data/'
J=json.load(open(D+'species.json'));names=J['columns']['name'];ix={n:i for i,n in enumerate(names)};off=J['rangeOffsets']
rng=np.fromfile(D+'ranges.bin','<u2');G=json.load(open(D+'cells.json'))
stem=lambda e:re.sub(r'(us|a|um|is|e|er|ra|os|on|i|ii)$','',e)
byfe=collections.defaultdict(list)
for n in names:byfe[J['columns']['family'][ix[n]],stem(n.split()[1])].append(n)
L=geo.L;li={n:i for i,n in enumerate(L)};lg=collections.defaultdict(list)
for n in L:
    p=n.split()
    if len(p)==2:lg[stem(p[1])].append(n)
allgen={s['sci'].split()[0] for s in sp}
for s in sp:
    n=s['sci'];c=[x for x in(n,s['asci'],AL.get(n)) if x]
    a=next((x for x in c if x in ix),None)
    if not a:
        l=byfe[s['fam'],stem(n.split()[-1])];a=l[0] if len(l)==1 else None
    s['av']=a or (MR.get(n) or [None])[0]
    g=next((x for x in c if x in li),None)
    s['geo']=li[g] if g else None
print('sem AVONET',sum(not s['av'] for s in sp),'sem geo',sum(s['geo'] is None for s in sp),'sem ambos',sum(not s['av'] and s['geo'] is None for s in sp))
# ---- estados e municípios
UF={11:'RO',12:'AC',13:'AM',14:'RR',15:'PA',16:'AP',17:'TO',21:'MA',22:'PI',23:'CE',24:'RN',25:'PB',26:'PE',27:'AL',28:'SE',29:'BA',31:'MG',32:'ES',33:'RJ',35:'SP',41:'PR',42:'SC',43:'RS',50:'MS',51:'MT',52:'GO',53:'DF'}
US=sorted(UF.values())
W,So,No=map(np.array,(G['west'],G['south'],G['north']))
def cell(la,lo):
    k=np.where((W<=lo)&(lo<W+1)&(So<=la)&(la<No))[0];return int(k[0])
mun=[(r['nome'],UF[int(r['codigo_uf'])],float(r['latitude']),float(r['longitude']),r['capital']) for r in csv.DictReader(open(glob.glob('fontes/kelvins*')[0],encoding='utf-8-sig'))]
geoj=json.load(open('trabalho/b.geojson'));polys={f['properties']['sigla']:([p[0] for p in f['geometry']['coordinates']] if f['geometry']['type']=='MultiPolygon' else [f['geometry']['coordinates'][0]]) for f in geoj['features']}
def inside(la,lo,r):
    r=np.asarray(r);x,y=r[:,0],r[:,1];x2,y2=np.roll(x,-1),np.roll(y,-1);m=(y>la)!=(y2>la)
    with np.errstate(all='ignore'):return bool((m&(lo<(x2-x)*(la-y)/(y2-y)+x)).sum()%2)
ucell={u:collections.Counter() for u in US}
for u in US:
    big=[r for r in polys[u] if len(r)>8];P=np.concatenate([np.asarray(r) for r in big])
    for la in np.arange(P[:,1].min(),P[:,1].max(),.2):
        for lo in np.arange(P[:,0].min(),min(P[:,0].max(),-34),.2):
            if any(inside(la,lo,r) for r in big):ucell[u][cell(la,lo)]+=1
mc={}
for m in mun:mc.setdefault(m[1],set()).add(cell(m[2],m[3]))
allc=sorted(set().union(*mc.values(),*[set(c) for c in ucell.values()]));print('células',len(allc))
gi=[s['geo'] if s['geo'] is not None else -1 for s in sp]
pts=collections.defaultdict(list)
for m in mun:pts[cell(m[2],m[3])].append((m[2],m[3]))
Pg={}
for c in allc:
    q=[((So[c]+No[c])/2,W[c]+.5)]
    if pts[c]:q=[tuple(np.mean(pts[c],0))]
    v=np.max([geo.P(a,b,w) for a,b in q for w in range(1,49,4)],0);Pg[c]=np.where(np.array(gi)>=0,v[np.array(gi)],-1)
inr={c:np.zeros(len(sp),bool) for c in allc};hasr=np.zeros(len(sp),bool)
for k,s in enumerate(sp):
    if s['av']:
        r=np.concatenate([rng[off[ix[x]]:off[ix[x]+1]] for x in {s['av'],*MR.get(s['sci'],[])}]);hasr[k]=len(r)>0
        for c in r:
            if int(c) in inr:inr[int(c)][k]=True
sc={}  # 0 = não esperada, 1..9
split=np.array([s['near']==1 for s in sp])
for c in allc:
    p=Pg[c];r=inr[c];v=np.zeros(len(sp),int)
    for k in range(len(sp)):
        if hasr[k]:
            ok=r[k] or p[k]>=.6
        else:ok=p[k]>=.1
        if ok:v[k]=1+min(8,int(max(p[k],0)*8.99)) if p[k]>=0 else 2
    sc[c]=v
near=set()
for k,s in enumerate(sp):
    if s['sci'] in EX:
        for u in EX[s['sci']].split():
            for c in set(ucell[u])|mc[u]:sc[c][k]=max(sc[c][k],2)
# Baixada Santista: registros do GBIF (contagem por espécie)
import html
txt=open('ferramentas/dados/gbif.txt').read();c0=cell(-24.18,-46.79)
hit={}
for m in re.finditer(r'([A-Z][a-z]+ [a-z]+)[^:;]*?: (\d+)',txt):hit[m[1]]=max(hit.get(m[1],0),int(m[2]))
nm=0
for k,s in enumerate(sp):
    n=max([hit.get(x,0) for x in(s['sci'],s['asci'],AL.get(s['sci'])) if x] or [0])
    if n:nm+=1;sc[c0][k]=min(9,3+int(6*(n/8000)**.5))
    elif sc[c0][k]>2:sc[c0][k]=2
print('MR fora da lista',[k for k in MR if k not in {s['sci'] for s in sp}]);print('GBIF casados',nm,'de',len(hit))
bits=[0]*len(sp)
for j,u in enumerate(US):
    cs=[c for c in allc if ucell[u][c]>=6 or c in mc[u] and ucell[u][c]>=3 or (ucell[u][c]>0 or c in mc[u]) and ucell[u][c]==max(ucell[x][c] for x in US)] or list(mc[u])
    m=np.max([sc[c] for c in cs],0)
    for k in np.where(m>0)[0]:bits[k]|=1<<j
    for k,s in enumerate(sp):
        if s['sci'] in EX:bits[k]=bits[k]|1<<j if u in EX[s['sci']].split() else bits[k]&~(1<<j)
    cc=sorted(set(cs)|mc[u]);json.dump({'m':[[n,round(a,2),round(o,2),cc.index(cell(a,o))] for n,x,a,o,_ in sorted(mun) if x==u],'o':[''.join(map(str,sc[c])) for c in cc]},open(O+f'uf/{u}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(u,sum(b>>j&1 for b in bits),end='; ')
print('\nsem estado',sum(b==0 for b in bits),[s['pt'] for s,b in zip(sp,bits) if b==0 and s['occ']=='BR'][:40])
# ---- cores e folhas de figurinhas
CN=['preto','branco','cinza','marrom','amarelo','laranja','vermelho','verde','azul','roxo']
def colors(im):
    a=np.asarray(im.convert('RGBA').resize((90,90)),float);m=a[...,3]>200;x=a[m][:,:3]/255
    mx=x.max(1);mn=x.min(1);d=mx-mn;S=np.where(mx>0,d/np.maximum(mx,1e-6),0);R,Gn,B=x.T
    h=np.where(mx==R,((Gn-B)/np.maximum(d,1e-6))%6,np.where(mx==Gn,(B-R)/np.maximum(d,1e-6)+2,(R-Gn)/np.maximum(d,1e-6)+4))*60
    k=np.full(len(x),2)
    k[(S<.16)&(mx>.82)]=1;k[(S<.16)&(mx<=.82)]=2;c=S>=.16
    k[c&(h<14)|c&(h>=342)]=6;k[c&(h>=14)&(h<42)]=5;k[c&(h>=42)&(h<68)]=4;k[c&(h>=68)&(h<165)]=7;k[c&(h>=165)&(h<255)]=8;k[c&(h>=255)&(h<342)]=9
    warm=c&((h<50)|(h>=342));k[warm&((mx<.62)|(S<.52))]=3;k[warm&(S<.3)&(mx>.85)]=1;k[c&(h>=50)&(h<75)&((S<.45)|(mx<.5))]=3
    k[c&(S<.25)&(h>=75)&(h<342)]=2
    n=np.bincount(k[mx>=.25],minlength=10).astype(float);dk=mx<.25;n[0]=dk.sum();n[8]+=(dk&(S>.35)&(h>200)&(h<255)).sum()*.35
    dkb=(mx>=.25)&(mx<.45)&(h>=200)&(h<260)&c;n[0]+=dkb.sum()*.7
    return n/len(x)
TH=[.05,.05,.16,.1,.025,.03,.02,.04,.03,.04]
lst=[];fid={};N=6;Z=240
def trim(p):
    im=Image.open(ST+p).convert('RGBA');b=im.getchannel('A').getbbox();return im.crop(b) if b else im
shots=[];cols={}
for s in sp:
    if s['stk'] not in fid:fid[s['stk']]=len(lst);lst.append(s['stk'])
print('desenhos',len(lst),Image.open(ST+lst[0]).size,Image.open(ST+lst[0]).mode)
for q in range(0,len(lst),N*N):
    sh=Image.new('RGBA',(N*Z,N*Z))
    for i,p in enumerate(lst[q:q+N*N]):
        im=trim(p);cols[p]=colors(im);im.thumbnail((Z-12,Z-12),Image.LANCZOS);sh.paste(im,(i%N*Z+(Z-im.width)//2,i//N*Z+(Z-im.height)//2))
    sh.save(O+f'fig/{q//(N*N)}.webp',quality=74,method=5)
hab={'Forest':'m','Woodland':'m','Shrubland':'a','Grassland':'a','Human Modified':'c','Wetland':'g','Riverine':'g','Coastal':'p','Marine':'p','Desert':'a','Rock':'a'}
mass=collections.defaultdict(list)
for s in sp:
    if s['av']:mass[s['fam']].append(float(A[s['av']][1]['Mass']))
B=[]
for k,s in enumerate(sp):
    r=A[s['av']][1] if s['av'] else None;g=float(r['Mass']) if r else float(np.median(mass[s['fam']] or [40]))
    c=cols[s['stk']];cs=''.join(str(min(9,int(round(x*20)))) if x>=TH[i] and round(x*20)>0 else ('1' if x>=TH[i] else '0') for i,x in enumerate(c))
    B.append([s['sci'],s['pt'],s['fam'],s['occ'][:2]+('x' if s['ext'] else 'e' if s['end'] else ''),round(g),hab.get(r['Habitat'],'m') if r else '',cs,format(bits[k],'x'),fid[s['stk']],s['near']])
json.dump({'uf':US,'b':B},open(O+'aves.json','w'),ensure_ascii=False,separators=(',',':'))
for n in('Euphonia violacea','Euphonia chlorotica','Pitangus sulphuratus','Coereba flaveola','Spinus magellanicus','Todirostrum cinereum','Turdus rufiventris','Ramphocelus bresilia','Fregata magnificens','Cariama cristata','Columbina talpacoti','Eudocimus ruber'):
    k=next((i for i,s in enumerate(sp) if s['sci']==n),None)
    if k is not None:c=cell(-24.18,-46.79);print(n,B[k][4:7],{CN[i]:x for i,x in enumerate(B[k][6]) if x!='0'},'Itanhaém',sc[c][k])
