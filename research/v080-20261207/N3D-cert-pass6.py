import sys, pathlib, hashlib, json, subprocess, tempfile, re, collections
sys.path.insert(0,'/mnt/data/files');import verify_v040 as v
raw=v.read_exe(pathlib.Path('/mnt/data/files/all-nite3d.zip'));m,_,_=v.unpack_mz_image(raw[512:]);assert hashlib.sha256(m).hexdigest()==v.EXPECTED_IMAGE_SHA256
bands=[('game_mixed',0,0x11ee7),('gap',0x11ee7,0x11ef8),('crt_mixed',0x11ef8,0x15bf7),('worx_mixed',0x15bf7,0x1bda2),('data_mixed',0x1bda2,len(m))]
def rawkind(i):
 b=m[i]; n=m[i+1] if i+1<len(m) else 0xff
 if b==0xff and n<0xc0 and (n>>3)&7 in (3,5):return 'far_call_indirect' if (n>>3)&7==3 else 'far_jmp_indirect'
 return {0xcb:'retf',0xca:'retf_imm',0xcf:'iret',0xcd:'int_imm',0xcc:'int3',0xce:'into'}.get(b)
def kind(s):
 # objdump intel uses call/jmp with FAR PTR or DWORD/FWORD PTR; distinguish direct with colon
 s=s.lower(); toks=s.split();
 if not toks:return None
 a=toks[0]
 if a in ('retf','retfw','retfd','lret','lretw','lretl'):return 'retf_imm' if len(toks)>1 else 'retf'
 if a in ('iret','iretw','iretd'):return 'iret'
 if a in ('int','int3','into'):return 'int_imm' if a=='int' else a
 if a in ('call','jmp','lcall','ljmp') and '[' in s and ('far' in s or a.startswith('l')):return 'far_call_indirect' if 'call' in a else 'far_jmp_indirect'
 return None
result={'image_sha256':hashlib.sha256(m).hexdigest(),'bands':{},'limitations':['all-offset opcode census includes operands and data','linear decoding reset at band starts, not CFG; embedded data can desynchronize','prefixes not independently resolved in raw census; no global reachability or stack provenance','interrupt handlers and computed far targets not resolved']}
with tempfile.NamedTemporaryFile() as f:
 f.write(m);f.flush()
 for name,a,b in bands:
  rawhits=[{'img':hex(i),'kind':k} for i in range(a,b) if (k:=rawkind(i))]
  asm=subprocess.check_output(['objdump','-D','-b','binary','-m','i8086','-M','intel','--insn-width=16',f'--start-address={a}',f'--stop-address={b}',f.name],text=True)
  hits=[]
  for line in asm.splitlines():
   p=line.split('\t'); match=re.match(r'^\s*([0-9a-f]+):',p[0]);
   if not match or len(p)<3:continue
   addr=int(match[1],16); bs=bytes.fromhex(p[1]); s=p[2].strip(); k=kind(s)
   # classify from opcode after ordinary prefixes, avoiding objdump mnemonic ambiguity
   j=0
   while j<len(bs) and bs[j] in (0x26,0x2e,0x36,0x3e,0x64,0x65,0x66,0x67,0xf0,0xf2,0xf3):j+=1
   if j<len(bs) and not s.startswith(('.byte','(bad)')):
    k=rawkind(addr+j)
    if k:hits.append({'img':hex(addr),'kind':k,'asm':s,'bytes':bs.hex()})
  result['bands'][name]={'range':[hex(a),hex(b)],'raw_counts':dict(collections.Counter(x['kind'] for x in rawhits)),'linear_counts':dict(collections.Counter(x['kind'] for x in hits)),'linear_candidates':hits,'raw_candidates':rawhits}
pathlib.Path('/mnt/data/N3D-cert-pass6.json').write_text(json.dumps(result,indent=2));
for n,d in result['bands'].items():print(n,d['raw_counts'],d['linear_counts']);print([x for x in d['linear_candidates'] if x['kind'].startswith('far_')][:25])
