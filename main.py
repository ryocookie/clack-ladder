from math import exp
import os
S="0213=YBtD{H(ATBZEJKS02134:)L3MVO#cJ#,.7>?JnbP021345+1D(E(FYJjQI$L&L@2L2ThdE0213456%|/}@BA~D}GvT(#04;.m7@<xEIY202134567#,F8NSP<S8Wc^Gcw)W?L+iBcG]R4[Mdp028146375CAD=G0HvL?MzQxSTTJDaE5,cJTQDVe]8cag@20153674898#DFHrLFM#OeRAV|]r`l34/$*/-+>2CbI8SK]Udj052719836a4BNE?FoH9IFJjL-McNDOIS*D7F~HEIoL8NFOwRWT]W5^o02514367b9a8Cu76FiH6ILJPL<M;O*PMQjTn8HEjGPIiKgM1OLQ&S>T}W,[2021b547869a3cCOEZFyHIIGJ~L-MdN~P0R%SOUN=vF+GDIXJtMANzQOS3TrVlXL]u0142653789abcdB+G-GnIHK$M,NtPcRUT2V&WiZ)`yBzH/H:J@L^NdPnRzU0W;YA[a_Cg$5103726b89d4caeF0D2E|H^IvK,LuN-OSP~RVT*ULV-XU:VH)AiH]L3N$P9QyT`V?XCZB]?^xb=01a3e5674f2bc8d9CbE4FDGhHyJ<KULdM~O9PWQkR{TBUQWhCnEQFqH?IcK0LWN;OLPwR@SiU4V`W}Zn"
def build(n):
 if n<4:
  r=list(range(1,n+1))
  return r,r[:],[-1]+[0]*(n-1)
 idx={chr(c):i for i,c in enumerate(c for c in range(33,127) if c not in(34,39,92))}
 off=5*((n-1)*n//2-6)
 block=S[off:off+5*n]
 a32="0123456789abcdefghijklmnopqrstuv"
 js=[a32.index(c) for c in block[:n]]
 order=[j%16+1 for j in js]
 sg=[1 if j>=16 else -1 for j in js]
 def decode(q):
  return [(91*idx[q[2*i]]+idx[q[2*i+1]])/100-30 for i in range(n)]
 lv=decode(block[n:3*n])
 lg=decode(block[3*n:])
 mx=max(lv)
 vel=[s*max(1,int(exp(x-mx)*1e17+0.5)) for s,x in zip(sg,lv)]
 gaps=[exp(x) for x in lg]
 total=sum(gaps)
 pos=[]
 cum=0.
 for x in gaps:
  cum+=x
  pos.append(int(cum/total*1e17+0.5))
 if pos[0]<1:
  shift=1-pos[0]
  pos=[p+shift for p in pos]
 for i in range(1,n):
  if pos[i]<=pos[i-1]:pos[i]=pos[i-1]+1
 return order,pos,vel

def main():
 in_dir=os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
 out_dir=os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
 name=sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))[0]
 with open(os.path.join(in_dir,name),encoding="utf-8-sig") as f:
  text=f.read()
 n=None
 for line in text.splitlines():
  line=line.strip()
  if line.startswith("n="):
   n=int(line[2:])
   break
 order,pos,vel=build(n)
 os.makedirs(out_dir,exist_ok=True)
 payload='{"order":['+",".join(map(str,order))+'],"pos":['+",".join(map(str,pos))+'],"vel":['+",".join(map(str,vel))+"]}"
 with open(os.path.join(out_dir,name[:-3]+".out"),"w",encoding="utf-8") as f:
  f.write(payload)
main()
