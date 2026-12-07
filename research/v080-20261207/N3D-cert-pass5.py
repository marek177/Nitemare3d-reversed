import sys, pathlib,struct,hashlib,json,subprocess,tempfile
sys.path.insert(0,'/mnt/data/files');import verify_v040 as v
r=v.read_exe(pathlib.Path('/mnt/data/files/all-nite3d.zip'));m,_,_=v.unpack_mz_image(r[512:]);_,rs=v.custom_relocations(r[512:]);w=lambda p:struct.unpack_from('<H',m,p)[0]
a,b=0xd096,0xd12b
refs=[{'site':hex(p-3),'relocation':hex(p),'segment':hex(w(p)),'offset':hex(w(p-2)),'target':hex(w(p)*16+w(p-2)),'opcode':hex(m[p-3])} for p in rs if p>=3 and a<=w(p)*16+w(p-2)<b]
assert refs==[{'site':'0x4c7e','relocation':'0x4c81','segment':'0xc7d','offset':'0x8c6','target':'0xd096','opcode':'0x9a'}]
assert m[0xd0fa:0xd0fc]==bytes.fromhex('7ced')
d=struct.unpack_from('<b',m,0xd0fb)[0]
cs=0xc7d;ip=0xd0fa-cs*16;dst=(ip+2+d)&65535
aliases=[s for s in range(0xd0fa//16+1) if 0<=0xd0fa-s*16<=65535 and ((0xd0fa-s*16+2+d)&65535)+s*16==0x1d0e9]
with tempfile.NamedTemporaryFile() as f:
 f.write(m);f.flush(); asm=subprocess.check_output(['objdump','-D','-b','binary','-m','i8086','-M','intel','--start-address=0xd096','--stop-address=0xd12b',f.name],text=True)
lines=[l.strip() for l in asm.splitlines() if '\t' in l]
# In this linear decode, all transfers inside the function are local relative branches or RETF.
transfers=[l for l in lines if l.split('\t')[-1].strip().split()[0].startswith(('j','call','ret','int','iret','loop'))]
assert dst+cs*16==0xd0e9 and aliases==[0xd0f]
result={'image_sha256':hashlib.sha256(m).hexdigest(),'function':[hex(a),hex(b)],'relocation_pair_hits':refs,'instruction_count_linear':len(lines),'control_transfers':transfers,'known_entry':{'cs_relative':hex(cs),'ip_at_branch':hex(ip),'next_ip':hex(ip+2),'displacement':d,'target_ip':hex(dst),'target_img':hex(dst+cs*16)},'alias_required_for_false_target':[hex(s) for s in aliases],'alias_relocation_count':sum(w(p)==0xd0f for p in rs),'status':'known direct FAR entry path disproves wrap; alternate computed entry remains unresolved','limitations':'linear local decode; no exhaustive global indirect CFG, runtime stack integrity, 20-bit physical wrap or interrupt proof; no registry changes'}
pathlib.Path('/mnt/data/N3D-cert-pass5.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
