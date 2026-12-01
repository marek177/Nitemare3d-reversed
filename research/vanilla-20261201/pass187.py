import csv, collections, math,itertools
from pathlib import Path
exec(Path('/mnt/data/vec_count.py').read_text().split('rows=[];')[0])
rows=[]; totals=[0]*8; changes=[0]*3
for r in csv.DictReader(open('/mnt/data/PASS186_vec_attribution.csv')):
 e,l=int(r['episode']),int(r['level']); a=z.read(f'nite3d/dos/N3D-Dos/MAP.{e}'); b=z.read(f'nite3d/win/100MEDIA/n3w/game/MAP.{e}'); w=b[2:258]; o=b[258:514]; off=514+(l-1)*8192; src=a[off:off+8192]; dst=b[off:off+8192]; mx,my=int(r['mirror_x']),int(r['mirror_y']); t=bytes(v for y in range(64) for x in range(64) for v in src[2*((63-y if my else y)*64+(63-x if mx else x)):2*((63-y if my else y)*64+(63-x if mx else x))+2]); groups=[[],[],[]]
 for i,(u,v) in enumerate(zip(t,dst)):
  if u!=v: groups[2 if i%2 else 0 if w[u]==1 and w[v]==0x44 else 1].append((i,v))
 vals=[]
 for mask in range(8):
  m=bytearray(t)
  for j,g in enumerate(groups):
   if mask>>j&1:
    for i,v in g:m[i]=v
  vals.append(sum(count(m,w,o)))
 assert vals[0]==int(r['mirror_only_vec']) and vals[7]==int(r['modified_vec'])
 phi=[sum((vals[s|1<<j]-vals[s])*math.factorial(s.bit_count())*math.factorial(2-s.bit_count())/6 for s in range(8) if not s>>j&1) for j in range(3)]
 rows.append([e,l,*map(len,groups),*vals,*phi]); totals=[x+y for x,y in zip(totals,vals)];changes=[x+len(g) for x,g in zip(changes,groups)]
with open('/mnt/data/PASS187_factorial.csv','w') as f:
 wr=csv.writer(f);wr.writerow(['episode','level','A_changes','B_changes','C_changes','base','A','B','AB','C','AC','BC','ABC','shapley_A','shapley_B','shapley_C']);wr.writerows(rows)
print('totals',totals,'changes',changes,'shapley',[sum(r[-3+j] for r in rows) for j in range(3)])
print('overflows',[sum(r[5+i]>=1000 for r in rows) for i in range(8)])
for r in rows:
 if r[12]>=1000: print(r)
