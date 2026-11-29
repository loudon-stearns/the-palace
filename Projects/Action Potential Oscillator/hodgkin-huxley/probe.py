import subprocess, numpy as np
SR=44100
def hh(secs,N,T,f0,spread,K):
    raw=subprocess.run(["/tmp/apo_hh",str(secs),str(SR),str(N),str(T),str(f0),str(spread),str(K)],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,np.float32).reshape(-1,N+1); return a[:,0],a[:,1:]
y,on=hh(0.5,1,6.3,110,0,0)
V=y*65-15
o=np.flatnonzero(on[:,0]); p=o[-3]; q=o[-2]
cyc=V[p-200:q+200]
print("period samples",q-p, SR/(q-p))
seg=V[p-100:q]
print("min %.1f max %.1f"%(seg.min(),seg.max()))
above=seg>-50; print("ms above -50mV",above.sum()/SR*1e3)
i0=np.argmax(seg); 
# rise from -55 to peak, fall from peak to -55
r=np.flatnonzero(seg[:i0]<-55)[-1]; f=i0+np.flatnonzero(seg[i0:]<-55)[0]
print("rise ms",(i0-r)/SR*1e3,"fall ms",(f-i0)/SR*1e3, "AHP min at ms after peak",(np.argmin(seg[i0:])) /SR*1e3)
np.save("/tmp/hhcyc.npy",V[p:q])
print(" ".join("%.0f"%v for v in V[p:q:20]))
