import json,math
d=json.load(open('trabalho/b.geojson'))
def rdp(p,e):
    st=[(0,len(p)-1)];k={0,len(p)-1}
    while st:
        a,b=st.pop();m=0;j=0
        x1,y1=p[a];x2,y2=p[b];L=math.hypot(x2-x1,y2-y1)
        for i in range(a+1,b):
            x,y=p[i];q=abs((x2-x1)*(y1-y)-(x1-x)*(y2-y1))/L if L else math.hypot(x-x1,y-y1)
            if q>m:m=q;j=i
        if m>e:k.add(j);st+=[(a,j),(j,b)]
    return [p[i] for i in sorted(k)]
def area(r):return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:])))/2
S=10
out={}
for f in d['features']:
    g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    u=f['properties']['sigla'];s=''
    big=max(area(p[0]) for p in ps)
    for p in ps:
        r=p[0]
        if area(r)<max(.01,big*.004):continue
        q=[((x+74.2)*S,(5.6-y)*S) for x,y in r if x>-74.5]
        q=rdp(q,.12 if u in('SP','RJ') else .5)
        if len(q)<4:continue
        s+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q[:-1])+'Z'
    out[u]=[f['properties']['name'],s]
json.dump(out,open('trabalho/map.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(json.dumps(out)));import re
for u in('SP','RJ',''):
    n=[tuple(map(float,m)) for k,v in out.items() if u in('',k) for m in re.findall(r'([\d.-]+) ([\d.-]+)',v[1])]
    print(u,min(a for a,b in n),max(a for a,b in n),min(b for a,b in n),max(b for a,b in n))
