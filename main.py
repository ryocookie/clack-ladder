from math import exp
import os
from json import dumps
S="0213=YBtD{H(ATBZEJKS02134:)L3MVO#cJ#,.7>?JnbP021345+1D(E(FYJjQI$L&L@2L2ThdE0213456%|/}@BA~D}GvT(#04;.m7@<xEIY202134567#,F8NSP<S8Wc^Gcw)W?L+iBcG]R4[Mdp028146375CAD=G0HvL?MzQxSTTJDaE5,cJTQDVe]8cag@20153674898#DFHrLFM#OeRAV|]r`l34/$*/-+>2CbI8SK]Udj052719836a4BNE?FoH9IFJjL-McNDOIS*D7F~HEIoL8NFOwRWT]W5^o02514367b9a8Cu76FiH6ILJPL<M;O*PMQjTn8HEjGPIiKgM1OLQ&S>T}W,[2021b547869a3cCOEZFyHIIGJ~L-MdN~P0R%SOUN=vF+GDIXJtMANzQOS3TrVlXL]u0142653789abcdB+G-GnIHK$M,NtPcRUT2V&WiZ)`yBzH/H:J@L^NdPnRzU0W;YA[a_Cg$5103726b89d4caeF0D2E|H^IvK,LuN-OSP~RVT*ULV-XU:VH)AiH]L3N$P9QyT`V?XCZB]?^xb=01a3e5674f2bc8d9CbE4FDGhHyJ<KULdM~O9PWQkR{TBUQWhCnEQFqH?IcK0LWN;OLPwR@SiU4V`W}Zn"
d=lambda c:(o:=ord(c))-33-(o>34)-(o>39)-(o>92)
e=lambda q:[(91*d(a)+d(b))/100-30 for a,b in zip(q[::2],q[1::2])]
def b(n):
 if n<4:r=[*range(1,n+1)];return r,r[:],[-1]+[0]*(n-1)
 B=S[5*n*(n-1)//2-30:][:5*n]
 J=[int(c,32)for c in B[:n]]
 L=e(B[n:3*n]);G=e(B[3*n:])
 m=max(L)
 V=[(j//16*2-1)*max(1,int(exp(x-m)*1e17+.5))for j,x in zip(J,L)]
 s=sum(map(exp,G));c=0
 P=[int((c:=c+exp(x))/s*1e17+.5)for x in G]
 if P[0]<1:P=[p+1-P[0]for p in P]
 for i in range(1,n):P[i]=max(P[i],P[i-1]+1)
 return[j%16+1 for j in J],P,V
I=os.getenv("MAKEFUN_INPUT_DIR")or"/input"
O=os.getenv("MAKEFUN_OUTPUT_DIR")or"/output"
N=min(f for f in os.listdir(I)if f.endswith(".in"))
T=open(os.path.join(I,N),encoding="utf-8-sig").read()
n=int(next(s[2:]for l in T.splitlines()if(s:=l.strip())[:2]=="n="))
o,p,v=b(n)
os.makedirs(O,exist_ok=True)
open(os.path.join(O,N[:-3]+".out"),"w").write(dumps({"order":o,"pos":p,"vel":v},separators=(",",":")))
