"""Parallel composer: python3 ../eng/auto.py [scene numbers]   (inside the project)
Cuts every scene into small frame ranges and draws them on several CPU processes while the GPU still makes the next 3D pictures.
Resumable: finished ranges (seg/c*.mp4) and scenes (seg/NN.mp4) are kept. TS_WORKERS=n changes the number of processes."""
import sys,os,time,subprocess,glob
import multiprocessing as mp
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
CH=30
def workers():
    if os.environ.get('TS_WORKERS'):return max(1,int(os.environ['TS_WORKERS']))
    try:gb=os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')/2**30
    except Exception:gb=8
    return max(1,min((os.cpu_count() or 4)-2,int((gb-5)/1.7)))   # leave cores and memory for Blender and macOS
def draw(j):
    import comp
    i,a,b,o=j;t=o[:-4]+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{comp.OW}x{comp.OH}','-r','30','-i','-','-c:v','libx264','-preset','fast','-threads','2','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',t],stdin=subprocess.PIPE)
    for f in range(a,b):p.stdin.write(comp.final(f).tobytes())
    p.stdin.close()
    if p.wait():raise RuntimeError('ffmpeg failed: '+t)
    os.replace(t,o);return j
def main():
    import comp                      # once here: compiles the numba cache and reports stage.py mistakes before the pool starts
    from shots import SH,keys
    os.makedirs('seg',exist_ok=True)
    for f in glob.glob('seg/c*.tmp.mp4'):os.remove(f)
    todo=[int(x) for x in sys.argv[1:]] or list(range(len(SH)))
    def need(s,a=None,b=None):
        ks=keys(s)
        if a is not None:ks=ks[max([0]+[n for n,k in enumerate(ks) if k<=a]):min([n for n,k in enumerate(ks) if k>=b-1]+[len(ks)-1])+1]
        return [f'keys/{s.id}{c}_{k:05d}.exr' for k in ks for c in(('','c') if s.cut else ('',))]
    J={}
    for i in todo:
        if os.path.exists(f'seg/{i:02d}.mp4'):continue
        s=SH[i];J[i]=[(i,a,min(a+CH,s.f1),f'seg/c{i:02d}_{a:05d}.mp4') for a in range(s.f0,s.f1,CH)]
    W=[]
    for i in J:
        for j in J[i]:
            if os.path.exists(j[3]):continue
            n=need(SH[i],j[1],j[2])
            if SH[i].id in comp.FADE and i and j[1]-SH[i].f0<5:n+=need(SH[i-1])
            W.append((j,n))
    def join():
        for i in list(J):
            if all(os.path.exists(j[3]) for j in J[i]):
                l=f'seg/c{i:02d}.txt';open(l,'w').write(''.join(f"file '{os.path.basename(j[3])}'\n" for j in J[i]));t=f'seg/t{i:02d}.mp4'
                subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-c','copy',t],check=True);os.replace(t,f'seg/{i:02d}.mp4')
                for j in J.pop(i):os.remove(j[3])
                os.remove(l);print('SEG',i,SH[i].id,time.strftime('%H:%M'),flush=True)
    n=workers();print('composer processes',n,flush=True);join()
    if W:                            # one frame here first: fills the numba cache once, so the processes do not all compile
        while not any(all(map(os.path.exists,w[1])) for w in W):time.sleep(.2)
        comp.final(next(w[0][1] for w in W if all(map(os.path.exists,w[1]))))
    with mp.get_context('spawn').Pool(n) as P:
        run=[]
        while W or run:
            for w in list(W):
                if len(run)>=n:break
                if all(map(os.path.exists,w[1])):W.remove(w);run.append(P.apply_async(draw,(w[0],)))
            for r in list(run):
                if r.ready():run.remove(r);r.get()
            join();time.sleep(.1)
    join();print('ALLSEG')
if __name__=='__main__':main()
