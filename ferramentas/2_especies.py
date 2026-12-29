import csv,json,collections,re
C=list(csv.DictReader(open('fontes/cbro.csv',encoding='utf-8-sig')))
S=list(csv.DictReader(open('fontes/hs_species.csv',encoding='utf-8-sig')))
print(collections.Counter((c['extinct'],c['introduced'],c['occurrence']) for c in C).most_common(15))
print([k for k,v in collections.Counter(c['status_raw'] for c in C).most_common(30)])
bys={s['scientific_name']:s for s in S};bye={s['ebird']:s for s in S if s['ebird']}
byp={}
for s in S:
    for p in re.split(r'[;|,]',s['previous_ioc_ids']):
        if p.strip():byp[p.strip().replace('_',' ')]=s
stem=lambda e:re.sub(r'(us|a|um|is|e|er|ra|os|on|i|ii)$','',e)
byfe=collections.defaultdict(list)
for s in S:byfe[s['family'],stem(s['scientific_name'].split()[1])].append(s)
byE={s['name_en'].lower().replace('grey','gray'):s for s in S}
out=[];miss=[];how=collections.Counter()
for c in C:
    n=c['scientific_name'];s=None
    for h,f in(('sci',lambda:bys.get(n)),('ebird',lambda:bye.get(c['ebird_species_code'])),('prev',lambda:byp.get(n)),('en',lambda:byE.get((c['english_name_avilist'] or c['english_name_cbro']).lower().replace('grey','gray'))),('fam',lambda:(lambda l:l[0] if len(l)==1 else None)(byfe[c['family'],stem(c['species_epithet'])])),('en2',lambda:byE.get(c['english_name_cbro'].lower().replace('grey','gray')))):
        s=f()
        if s:how[h]+=1;break
    if not s:miss.append((n,c['portuguese_name'],c['english_name_cbro'],c['extinct']))
    out.append(dict(sci=n,pt=c['portuguese_name'],fam=c['family'],en=c['english_name_cbro'],st=c['status_raw'],ext=c['extinct']=='True',end=c['endemic_brazil']=='True',occ=c['occurrence'],stk=s and s['sticker_file'],asci=s and s['scientific_name'],q=s and s['review_score'],iucn=s and s['iucn']))
json.dump(out,open('trabalho/sp.json','w'),ensure_ascii=False)
print(len(out),how,len(miss));print(miss[:70])
open('trabalho/paths','w').write('\n'.join(sorted({o['stk'] for o in out if o['stk']})))
