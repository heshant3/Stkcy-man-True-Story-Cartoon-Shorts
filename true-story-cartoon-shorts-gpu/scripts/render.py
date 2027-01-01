"""python3 scripts/render.py PROJECT OUT.mp4     (run inside the studio folder, in the background)
Renders missing 3D pictures set by set, composes each scene as soon as its pictures exist, adds mix.wav, checks the file.
Resumable: run the same line again after any stop, finished work is kept. --status prints progress and leaves."""
import sys,os,subprocess as sp,time,glob,threading
ST=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));P=os.path.join(ST,sys.argv[1]);os.chdir(P);sys.path[:0]=[P,ST+'/eng']
from shots import SH,keys,NF
F=[(s,f'keys/{s.id}_{k:05d}.exr') for s in SH for k in keys(s)];seg=lambda:len(glob.glob('seg/[0-9][0-9].mp4'));have=lambda:sum(os.path.exists(f) for _,f in F)
if '--status' in sys.argv:print(f'3D pictures {have()}/{len(F)}, scenes {seg()}/{len(SH)}, finished {os.path.exists("FIN")}');sys.exit()
O=os.path.abspath(os.path.join(ST,sys.argv[2]));os.makedirs(os.path.dirname(O),exist_ok=True)
[os.remove(f) for f in glob.glob('keys/*.tmp.exr')+glob.glob('seg/*.lock')+glob.glob('seg/t*.mp4')+glob.glob('FIN')]
for d in('keys','seg'):os.makedirs(d,exist_ok=True)
if not os.path.exists('mix.wav'):sys.exit('no mix.wav yet: run python3 mix.py in the project first')
open('l.txt','w').write(''.join(f"file 'seg/{i:02d}.mp4'\n" for i in range(len(SH))))
def page(msg='Rendering',done=0):
    k,g=have(),seg();c=sum(s.f1-s.f0 for i,s in enumerate(SH) if os.path.exists(f'seg/{i:02d}.mp4'))+30*len([f for f in glob.glob('seg/c*_*.mp4') if '.tmp' not in f]);p=100 if done else min(99,round(50*k/max(1,len(F))+47*min(1,c/NF)))
    m=round(time.time()-t0);open('progress.tmp','w').write(f'''<!doctype html><meta charset=utf-8>{'' if done or msg!='Rendering' else '<meta http-equiv=refresh content=2>'}<title>Render progress</title><body style="margin:0;height:100vh;display:grid;place-items:center;background:#14213d;color:#fff;font:18px system-ui"><div style="width:min(520px,86vw)"><h1>{sys.argv[1]}</h1><p>{msg} &middot; {m//60}:{m%60:02d}</p><div style="background:#ffffff22;border-radius:12px"><div style="width:{p}%;height:24px;border-radius:12px;background:#fca311"></div></div><p>{p}% &middot; 3D pictures {k}/{len(F)} &middot; scenes {g}/{len(SH)}</p></div>''');os.replace('progress.tmp','progress.html')
def stop(m):page('Stopped with an error');sys.exit(m)
def render():
    for st in dict.fromkeys(s.set for s in SH):
        if all(os.path.exists(f) for s,f in F if s.set==st):continue
        sp.run([sys.executable,'world.py',st,'full'],stdout=open('r.log','a'),stderr=sp.STDOUT)
T=threading.Thread(target=render,daemon=True);t0=time.time();h0=have();T.start();page();bad=0;last=0;p=None
while seg()<len(SH):
    if p is None or p.poll() is not None:
        if p is not None:
            bad+=1
            if bad>2:stop('compositor stops with an error, see the end of a.log')
        [os.remove(f) for f in glob.glob('seg/*.lock')];p=sp.Popen([sys.executable,ST+'/eng/auto.py'],stdout=open('a.log','a'),stderr=sp.STDOUT)
    time.sleep(1);page()
    if not T.is_alive() and have()<len(F):p.terminate();stop(f'STOPPED: only {have()} of {len(F)} 3D pictures were made, see the end of r.log')
    if time.time()-last>300:last=time.time();print(time.strftime('%H:%M'),f'3D {have()}/{len(F)} scenes {seg()}/{len(SH)}',flush=True)
sp.run([sys.executable,ST+'/eng/enc.py',O]);sp.run([sys.executable,ST+'/eng/jump.py',O])
r=sp.run(['ffmpeg','-hide_banner','-i',O,'-vf','blackdetect=d=0.05','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print('\n'.join([l.strip() for l in r.splitlines() if 'black_start' in l or ' I:' in l and 'Parsed' not in l or 'Peak:' in l][-6:]))
sp.run(['ffmpeg','-v','error','-y','-i',O,'-vf','fps=1,scale=216:-1,tile=9x5','sheet%d.jpg']);open('FIN','w').close();page('Finished',1);print('FIN',O,round((time.time()-t0)/60,1),'min; look at',P+'/sheet1.jpg (and sheet2.jpg)')
