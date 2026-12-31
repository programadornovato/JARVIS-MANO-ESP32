# Exporta o revisa las escenas. Uso, dentro de animacion:
#   python exportar.py --revisar [1 2 intro]   un cuadro por segundo en hojas PNG (rapido)
#   python exportar.py [1 2 intro]             videos 1920x1080 a 60 fps con efectos; sin lista = todos
import argparse,concurrent.futures as cf,hashlib,os,pathlib,re,shutil,subprocess as sp,sys
sys.stdout.reconfigure(encoding='utf-8');D=pathlib.Path(__file__).resolve().parent;os.chdir(D);sys.path.insert(0,str(D));sys.dont_write_bytecode=True
import sonidos
a=argparse.ArgumentParser();a.add_argument('escenas',nargs='*');a.add_argument('--revisar',action='store_true');o=a.parse_args()
todas=re.findall(r'^(\d+|intro):\s*\(\)\s*=>',(D/'escenas.js').read_text(encoding='utf-8'),re.M);L=o.escenas or todas
if not L: sys.exit('ERROR: escenas.js no tiene escenas')
for n in L:
    if n not in todas: sys.exit(f'ERROR: no existe la escena {n}')
    if not hasattr(sonidos,'e'+n): sys.exit(f'ERROR: falta def e{n}(s) en sonidos.py')
G=D.parent/'guion.txt';faltan=[]
if G.exists():
    N=sum(bool(l.strip()) for l in G.read_text(encoding='utf-8-sig').splitlines());faltan=[x for x in [str(i) for i in range(1,N+1)]+['intro'] if x not in todas]
T=pathlib.Path(os.environ.get('LOCALAPPDATA','.'))/'Temp'/'videos-guion'/hashlib.md5(str(D).encode()).hexdigest()[:8];T.mkdir(parents=True,exist_ok=True)
dur=lambda n:sonidos.DUR.get(n,8);nom=lambda n:'INTRO' if n=='intro' else f'{int(n):02d}'
def corre(c,**k):
    r=sp.run([str(x) for x in c],capture_output=True,text=True,encoding='utf-8',errors='replace',**k)
    if r.returncode: raise RuntimeError(f'{c[0]}: {(r.stderr or r.stdout)[-800:]}')
    return r.stdout
def cuadros(n,fps):
    b=T/('rev' if o.revisar else 'vid')/nom(n);shutil.rmtree(b,ignore_errors=True)
    corre(['node','video.mjs',b,fps,dur(n),n],env={**os.environ,'TABS':'2'});return b/n.rjust(2,'0')
def revisar(n):
    from PIL import Image
    q=cuadros(n,1);F=sorted(q.glob('c*.jpg'));m=Image.new('RGB',(1920,270*((len(F)+3)//4)))
    for i,f in enumerate(F): m.paste(Image.open(f).resize((480,270)),(i%4*480,i//4*270))
    p=T/f'hoja_{nom(n)}.png';m.save(p);return f'HOJA {p}'
def video(n):
    q=cuadros(n,60);wv=T/f'{nom(n)}.wav';sonidos.guardar(str(wv),getattr(sonidos,'e'+n),dur(n),99 if n=='intro' else int(n));(D/'videos').mkdir(exist_ok=True)
    tmp=T/f'{nom(n)}.mp4';fin=D/'videos'/f'{nom(n)}.mp4'
    corre(['ffmpeg','-y','-v','error','-framerate','60','-i',q/'c%04d.jpg','-i',wv,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','17','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-t',dur(n),'-movflags','+faststart',tmp])
    i=corre(['ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_read_packets','-of','csv=p=0',tmp])
    if f'h264,1920,1080,60/1,{dur(n)*60}' not in i or 'aac' not in i: raise RuntimeError('video incorrecto: '+i)
    corre(['ffmpeg','-v','error','-xerror','-i',tmp,'-f','null','-']);shutil.move(tmp,fin);shutil.rmtree(q.parent,ignore_errors=True);return f'VIDEO {fin}  {dur(n)} s, 1080p60, con audio, sin errores'
mal=0
with cf.ThreadPoolExecutor(2) as ex:
    F={ex.submit(revisar if o.revisar else video,n):n for n in L}
    for f in cf.as_completed(F):
        try: print(f.result(),flush=True)
        except Exception as e: mal=1;print(f'ERROR escena {F[f]}: {e}',flush=True)
if faltan: print('AVISO: faltan escenas:',', '.join(faltan))
sys.exit(mal)
