# Written 2026-12-23 after the scoring: repeats the primary comparison from rows.jsonl with its own features, an
# accelerated gradient method instead of Newton, and an exact McNemar test in fractions.   py recompute.py
import json, math
from fractions import Fraction
import numpy as np
E='C:/workdir/warf/WaRF/.warf-experiments/'
tot={}
for proj,f in (('krita','2026-12-22_mos-krita/rows.jsonl'),('cataclysm','2026-12-22_mos-pooled/rows.jsonl')):
    R=[json.loads(l) for l in open(E+f,encoding='utf-8')]
    y=np.array([-1.0 if x['defective'] else 1.0 for x in R]); fold=np.array([x['fold'] for x in R]); tau=np.array([x['tau'] for x in R])
    r=np.array([[x['r'][s] for s in ('CHECKLIST','LOCATE','BOUNDARY')] for x in R])
    toks=sorted(R[0]['tok'])
    F=np.array([[math.log(1+x['added']),math.log(1+x['removed']),math.log(1+x['hunks']),float(x['ftype']=='header'),float(x['ftype']=='test')]
                +[math.log(1+x['tok'][k]) for k in toks] for x in R])
    rb=r.mean(1,keepdims=True)
    X={'LIN3':r,'MOS':np.hstack([r,F,rb*F[:,[0]],rb*F[:,[2]],rb*F[:,[3]],rb*F[:,[4]]])}
    ok={}
    for arm,Z in X.items():
        good=np.zeros(len(R),bool)
        for k in range(10):
            tr=fold!=k; mu,sd=Z[tr].mean(0),Z[tr].std(0); sd[sd==0]=1
            A=np.hstack([np.ones((tr.sum(),1)),(Z[tr]-mu)/sd]); w=np.zeros(A.shape[1]); v=w.copy(); pen=np.ones(A.shape[1]); pen[0]=0.0
            L=0.25*np.linalg.eigvalsh(A.T@A).max()+1
            for it in range(20000):
                g=A.T@(y[tr]/(1+np.exp(np.clip(y[tr]*(A@v),-500,500))))-pen*v
                wn=v+g/L; v=wn+0.95*(wn-w); d=np.abs(wn-w).max(); w=wn
                if d<1e-9: break
            npos=(y[tr]>0).sum(); base=math.log((npos+1)/(tr.sum()-npos+1))
            s=np.hstack([np.ones(((~tr).sum(),1)),(Z[~tr]-mu)/sd])@w
            good[~tr]=((s-base-tau[~tr])<0)==(y[~tr]<0)
        ok[arm]=good
    u=int((ok['MOS']&~ok['LIN3']).sum()); v_=int((ok['LIN3']&~ok['MOS']).sum())
    tot[proj]=(int(ok['LIN3'].sum()),int(ok['MOS'].sum()),u,v_); print(proj,tot[proj])
u=sum(t[2] for t in tot.values()); v=sum(t[3] for t in tot.values()); n=u+v
print('pooled',u,v,'p',float(min(1,2*Fraction(sum(math.comb(n,k) for k in range(min(u,v)+1)),2**n))))
