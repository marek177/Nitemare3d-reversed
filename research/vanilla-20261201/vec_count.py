import zipfile,struct,hashlib,collections,csv
z=zipfile.ZipFile('/mnt/data/files/all-nite3d.zip')
def count(m,w,o):
 p=[(7 if 1<=c<=48 else 11 if 49<=c<=64 else 64 if c in (71,72) else 0)|(16 if c in (46,47) else 0) for c in w]; result=[]
 for d in range(4):
  prev=False; lw=lo=lp=ln=0; n=0
  for outer in range(64):
   for inner in range(64):
    x,y=(inner,outer) if d<2 else (outer,inner); xx=x+(d==2)-(d==3); yy=y+(d==1)-(d==0)
    if not(0<=xx<64 and 0<=yy<64):continue
    a,b=2*(y*64+x),2*(yy*64+xx); wall,side=m[a],m[b]; prop,sp=p[wall],p[side]; co=o[m[a+1]]==3; no=o[m[b+1]]==3 and not(co and wall==side); p10=bool(prop&16); ns=bool(sp&16) and not(p10 and wall==side); changed=bool((p[ln]^sp)&8)
    if prop&4:
     if sp&4 and not no and not ns:prev=False
     else:
      if not(prev and lw==wall and not changed and lo==co and lp==p10):n+=1
      prev=True
    elif 49<=w[wall]<=64 and ((d>=2)==bool(w[wall]&1)):n+=1
    else:prev=False
    lw,lo,lp,ln=wall,co,p10,side
  result.append(n)
 return result
rows=[]; seen={}
for name in z.namelist():
 if not name.upper().endswith(('/MAP.1','/MAP.2','/MAP.3')):continue
 b=z.read(name); n=int.from_bytes(b[:2],'little'); h=hashlib.sha256(b).hexdigest()
 if len(b)!=514+n*8192:continue
 if h not in seen:seen[h]=[count(b[514+i*8192:514+(i+1)*8192],b[2:258],b[258:514]) for i in range(n)]
 for i,c in enumerate(seen[h]):rows.append([name,h,i+1,*c,sum(c),max(c)>333,sum(c)>=1000])
with open('/mnt/data/PASS184_vec_capacity.csv','w') as f:
 w=csv.writer(f);w.writerow(['source','sha256','level','o0','o1','o2','o3','total','bucket_overflow','pool_limit']);w.writerows(rows)
print('sources',len(set(r[0] for r in rows)),'unique',len(seen),'unique levels',sum(map(len,seen.values())))
for r in rows:
 if '/N3D-Dos/' in r[0] or '/N3D-Win/' in r[0]: print(r[0].split('/')[-2:],r[2:])
print('max bucket',max(max(r[3:7]) for r in rows),'max total',max(r[7] for r in rows),'overflow',sum(r[8] for r in rows), 'pool',sum(r[9] for r in rows))
