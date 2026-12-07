import sys, json, hashlib, struct, pathlib, collections
sys.path.insert(0,'/mnt/data/files')
import verify_v040 as v
raw=v.read_exe(pathlib.Path('/mnt/data/files/all-nite3d.zip')); mem,_,_=v.unpack_mz_image(raw[512:]); _,rel=v.custom_relocations(raw[512:]); p2=json.load(open('/mnt/data/N3D-cert-pass2.json')); intervals=[(int(x['start'],16),int(x['end_exclusive'],16)) for x in p2['intervals']]; unknown={i:k for k,(a,b) in enumerate(intervals) for i in range(a,b)}
# Conservative raw opcode scan: every byte, including data; 16-bit relative encodings only. Segment may be any aligned base >=0, with instruction and target in same 64KiB window. No operand/address-size prefix semantics.
hits=[]; rejected=0; raw_count=0
for p,op in enumerate(mem):
 if op in (0xe8,0xe9): n=3; kind='CALL16' if op==0xe8 else 'JMP16'; fmt='<h'; off=1
 elif op==0xeb or 0x70<=op<=0x7f or 0xe0<=op<=0xe3: n=2; kind='JMP8' if op==0xeb else 'JCC8' if op<0x80 else 'LOOP8'; fmt='<b'; off=1
 elif op==0x0f and p+1<len(mem) and 0x80<=mem[p+1]<=0x8f: n=4; kind='JCC16'; fmt='<h'; off=2
 else: continue
 if p+n>len(mem): continue
 raw_count+=1; d=struct.unpack_from(fmt,mem,p+off)[0]
 for wrap in (-65536,0,65536):
  t=p+n+d+wrap
  if t not in unknown: continue
  lo=max(0,p+n-1-65535,t-65535); hi=min(p,t); base=(lo+15)&~15
  if base>hi: rejected+=1; continue
  hits.append(dict(source=hex(p),target=hex(t),kind=kind,wrap=wrap,possible_cs_min=hex(base//16),possible_cs_max=hex(hi//16),source_band='pre-CRT' if p<0x11ee7 else 'CRT/WORX' if p<0x1bda2 else 'data-band',interval=unknown[t]))
# Literal segment aliases, based on every relocation word (not necessarily segment load).
segs=sorted({struct.unpack_from('<H',mem,p)[0] for p in rel}); aliases=[]
for a,b in intervals:
 compatible=[s for s in segs if s*16<=a and b-1-s*16<=65535]
 aliases.append(dict(start=hex(a),end=hex(b),relocation_value_aliases=len(compatible),offset_examples=[dict(segment=hex(s),first=hex(a-16*s),last=hex(b-1-16*s)) for s in compatible[-3:]]))
result=dict(image_sha256=hashlib.sha256(mem).hexdigest(),raw_opcode_candidates=raw_count,segment_impossible_hits=rejected,hits=hits,aliases=aliases,limitations='Raw 16-bit opcode candidates, not decoded CFG; excludes 32-bit relative branches and prefixed semantics, segment wrap at 1MiB and instruction fetch crossing IP wrap. Segment values from relocation words are candidates only. No memory operand proof.')
json.dump(result,open('/mnt/data/N3D-cert-pass3.json','w'),indent=2)
print('raw',raw_count,'hits',len(hits),'rejected',rejected,'segments',len(segs));print(collections.Counter((h['interval'],h['source_band']) for h in hits));print('crt gap',[h for h in hits if h['interval']==0]);print('alias counts',[(a['start'],a['relocation_value_aliases']) for a in aliases]);print('kinds',collections.Counter(h['kind'] for h in hits))
