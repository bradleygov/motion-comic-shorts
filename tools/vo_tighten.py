#!/usr/bin/env python3
"""vo_tighten.py raw.mp3 starts_raw.json out.mp3 starts.json [target_seconds]
Trims each vidIQ line to its speech, caps pauses inside lines at 0.11 s, joins lines with 0.09 s gaps,
then applies atempo only if still longer than target (default 60.2). Prints the tempo used (keep it <= ~1.13)."""
import sys,json,subprocess,numpy as np
raw,starts_raw,out,starts_out=sys.argv[1:5]; target=float(sys.argv[5]) if len(sys.argv)>5 else 60.2
SR=48000
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',raw,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32)
st=json.load(open(starts_raw)); N=len(a)/SR
bounds=[(st[i], st[i+1] if i+1<len(st) else N) for i in range(len(st))]
win=int(0.01*SR); thr=10**(-36/20)
segs=[]
for s,e in bounds:
    x=a[int(s*SR):int(e*SR)]
    env=np.sqrt(np.convolve(x**2,np.ones(win)/win,'same'))
    idx=np.where(env>thr)[0]
    if len(idx)==0: segs.append(x); continue
    i0=max(0,idx[0]-int(0.04*SR)); i1=min(len(x),idx[-1]+int(0.10*SR))
    x=x[i0:i1]; env=env[i0:i1]
    quiet=env<thr*1.5; pc=[]; j=0; n=len(x); maxq=int(0.11*SR)
    while j<n:
        if quiet[j]:
            k=j
            while k<n and quiet[k]: k+=1
            pc.append(x[j:j+min(k-j,maxq)]); j=k
        else:
            k=j
            while k<n and not quiet[k]: k+=1
            pc.append(x[j:k]); j=k
    segs.append(np.concatenate(pc))
gap=np.zeros(int(0.09*SR),np.float32)
out_a=[];ns=[];t=0
for g in segs:
    ns.append(t/SR); out_a+= [g,gap]; t+=len(g)+len(gap)
y=np.concatenate(out_a); dur=len(y)/SR
tempo=max(1.0,dur/target)
open('tmp.f32','wb').write(y.tobytes())
subprocess.check_call(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','tmp.f32','-af',f'atempo={tempo:.4f}','-b:a','192k',out])
json.dump([round(v/tempo,3) for v in ns],open(starts_out,'w'))
print('tight',round(dur,2),'tempo',round(tempo,4),'final',round(dur/tempo,2))
