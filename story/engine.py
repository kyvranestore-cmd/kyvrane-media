"""Story-Reel-Engine.  python3 engine.py stories/<id>.json [audio|sheet|render] [part]
JSON: {"id","voice":"M3","seed":int,"parts":[{"speed":1.1,"end":"TEIL 2","lines":[{"say":"...","scene":{...},"pause":.2,"boom":false,"mute":false}]}]}
Szenentypen (scene.type):
 card     gezeichneter Hintergrund + [notif|receipt|call|chat] als Overlay (Stadtvideos gibt es nicht mehr)
 image    name = Funktion aus lib.py oder stories/<id>_scenes.py -> RGB-Array 1080x1920 ; zoom, cx, cy, rain, swap(name ab Satz 'at')
Overlays:  notif{app,title,big,time}  receipt{title,big,row,label,value}  call{name,status,result}
           chat{name,old:[..],new:"..",hot,typing}  tag "TEXT"  sprite{name,x,y} (Funktion -> spr)   at = Satzindex, ab dem das Neue erscheint
"""
import sys,os,json,math,subprocess,importlib.util,numpy as np,cv2,wave
from PIL import Image,ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import lib; from lib import *
from scipy.signal import butter,sosfilt,fftconvolve
FOOT=os.environ.get('FOOTAGE',os.path.join(HERE,'..','footage')); SR=44100
ease=lambda x:1-(1-min(max(x,0),1))**3
_tts=_asr=None
def _norm(x):
    import re; from num2words import num2words as n2
    x=re.sub(r'(\d)\.(\d{3})(?!\d)',r'\1\2',x.lower()).replace('20er','zwanziger'); x=re.sub(r'(\d+)[.:](\d+) uhr',r'\1 uhr \2',x)
    f=lambda m:n2(int(m[1]),lang='de',to='year' if 1100<=int(m[1])<2000 else 'cardinal'); x=re.sub(r'(\d+)',f,x)
    return re.sub(r'[^\wäöüß]','',x).replace('ersten','').replace('sten','')
def stimme():
    """Liam (ElevenLabs), sobald der Schluessel in der Umgebung liegt. STIMME=M4 erzwingt die Ersatzstimme aus der Datei VOICE."""
    return 'liam' if os.environ.get('ELEVENLABS_API_KEY') and not os.environ.get('STIMME') else os.environ.get('STIMME') or open(os.path.join(HERE,'VOICE')).read().strip()
def liam(text,speed,k=0):
    """Ein Satz von ElevenLabs. Zwischenspeicher, damit kein Satz doppelt bezahlt wird."""
    import hashlib,time,urllib.request,urllib.error
    d=os.path.expanduser('~/.cache/liam'); os.makedirs(d,exist_ok=True); f=os.path.join(d,hashlib.sha1(f'{text}|{speed}|{k}'.encode()).hexdigest()+'.mp3')
    for n in range(4):
        if os.path.exists(f): break
        q=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ?output_format=mp3_44100_128',json.dumps(dict(text=text,model_id='eleven_flash_v2_5',language_code='de',seed=7+k,voice_settings=dict(stability=.5,similarity_boost=.8,style=0,speed=speed))).encode(),{'xi-api-key':os.environ['ELEVENLABS_API_KEY'].strip(),'Content-Type':'application/json'})
        try: b=urllib.request.urlopen(q,timeout=60).read(); open(f+'.neu','wb').write(b); os.replace(f+'.neu',f)
        except urllib.error.HTTPError as e:
            if e.code!=429 and e.code<500 or n==3: raise SystemExit(f'ELEVENLABS FEHLER {e.code}: {e.read()[:300]}')
            time.sleep(3*(n+1))
        except OSError:
            if n==3: raise SystemExit('ELEVENLABS nicht erreichbar')
            time.sleep(3*(n+1))
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def tts(text,voice,speed,takes=3):
    """Mehrere Takes, der verstaendlichste (Whisper-Vergleich) gewinnt."""
    global _tts,_asr
    import difflib; from faster_whisper import WhisperModel; from scipy.signal import resample_poly
    if _asr is None:
        if voice!='liam': from supertonic import TTS; _tts=TTS()
        _asr=WhisperModel('base',compute_type='int8',cpu_threads=2)
    best=(-1,None,'')
    for k in range(2 if voice=='liam' else takes):
        if voice=='liam': w=liam(text,1.05,k)
        else: w,_=_tts.synthesize(text,voice_style=_tts.get_voice_style(voice),lang='de',total_steps=8,speed=speed-.03*(k>1)); w=np.squeeze(w).astype(float)
        h=' '.join(x.text for x in _asr.transcribe(resample_poly(w,160,441).astype(np.float32),language='de',beam_size=1)[0]); r=difflib.SequenceMatcher(None,_norm(text),_norm(h)).ratio()
        if r>best[0]: best=(r,w,h)
        if r>(.75 if voice=='liam' else .94): break
    print(f'  {best[0]:.2f} {text}'+('' if best[0]>.95 else f'   <- gehoert: {best[2]}'),flush=True); w=best[1]
    i=np.where(np.abs(w)>.012*max(1,np.abs(w).max()))[0]; return w[max(0,i[0]-400):i[-1]+1800]
def split(l):
    out=[]; cur=''
    for ch in l:
        cur+=ch
        if ch in '.?!': out.append(cur.strip()); cur=''
    return out+([cur.strip()] if cur.strip() else [])
def audio(st,pi_,wav):
    for l in st['parts'][pi_]['lines']: assert l['scene']['type']=='image' or any(k in l['scene'] for k in('notif','receipt','call','chat')),'Kein Stadtvideo: gezeichnetes Bild (type image) verwenden: '+l['say']
    part=st['parts'][pi_]; rng=np.random.default_rng(st['seed']+pi_); t=0; starts=[]; seg=[]; placed=[]
    for i,l in enumerate(part['lines']):
        t+=l.get('pause',.25 if i==0 else .16); starts.append(t); sents=split(l['say'])
        full=None
        for k,p in enumerate(sents):
            a=tts(p,stimme(),part.get('speed',1.12)); d=len(a)/SR
            if k: t+=.16
            placed.append((t,a)); ws=p.split(); w=np.array([len(x)+1.5+(2 if x[-1] in ',:' else 0) for x in ws],float)
            e=t+np.concatenate([[0],np.cumsum(w)/w.sum()])*(d-.04); seg.append(dict(line=i,sent=k,words=[[ws[j],float(e[j]),float(e[j+1])] for j in range(len(ws))])); t+=d
    T=t+1.7; N=int(T*SR); vo=np.zeros(N)
    for s,a in placed: i=int(s*SR); vo[i:i+len(a)]+=a[:N-i]
    sos=lambda k,f:butter(2,f,k,fs=SR,output='sos'); vo=sosfilt(sos('highpass',70),vo)
    for f0,g,q in() if stimme()=='liam' else((150,3.5,.9),(400,-2,1),(3200,3,1)):  # naher, kraeftiger Erzaehlklang: mehr Bass und Klarheit
        A=10**(g/40); w0=2*np.pi*f0/SR; al=np.sin(w0)/2/q; c0=-2*np.cos(w0); vo=sosfilt([[(1+al*A)/(1+al/A),c0/(1+al/A),(1-al*A)/(1+al/A),1,c0/(1+al/A),(1-al/A)/(1+al/A)]],vo)
    vo=np.tanh(vo/np.abs(vo).max()*2.3)*.8
    mu=np.zeros((N,2)); hz=lambda m:440*2**((m-69)/12); bpm=int(rng.integers(86,100)); b=60/bpm; tr=int(rng.integers(-3,4))
    TT=lambda d:np.arange(int(d*SR))/SR
    def put(x,s,g,p=0):
        i=max(0,int(s*SR))
        if i<N: x=x[:N-i]; mu[i:i+len(x),0]+=x*g*(1-max(p,0)); mu[i:i+len(x),1]+=x*g*(1+min(p,0))
    prog=[[[45,52,57,60],[41,48,57,60],[48,55,60,64],[43,50,59,62]],[[45,52,57,60],[43,50,59,62],[41,48,57,60],[40,47,56,59]],[[45,52,60,64],[48,55,60,67],[43,50,59,62],[41,48,57,60]]][int(rng.integers(0,3))]
    pat=[[1,2,3,2,4,3,2,1],[3,2,1,2,3,4,3,2],[1,3,2,4,1,3,2,4]][int(rng.integers(0,3))]; bar=0
    while bar*4*b<T:
        s=bar*4*b; C=[m+tr for m in prog[bar%4]]; C5=C+[C[1]+19-7]; q=TT(4*b+.8); env=np.minimum(1,q/.6)*np.minimum(1,(q[-1]-q)/.8)
        for m in C:
            for d in(-.06,.06): put(sum(np.sin(2*np.pi*hz(m+12+d)*k*q)/k**1.8 for k in(1,2,3))*env,s,.018,d*6)
        if bar: q=TT(4*b); put(np.tanh(1.6*np.sin(2*np.pi*hz(C[0]-12)*q))*np.exp(-q*.9)*np.minimum(1,q/.01),s,.11)
        for k in range(8): q=TT(.9); f=hz(C5[pat[k]]+12); put((np.sin(2*np.pi*f*q)+.35*np.sin(4*np.pi*f*q))*np.exp(-q*6),s+k*b/2,.05,(-1)**k*.4)
        if bar:
            for k in(0,2.5): q=TT(.35); put(np.sin(2*np.pi*np.cumsum(46+110*np.exp(-q*38))/SR)*np.exp(-q*9),s+k*b,.3)
            for k in(1,3): q=TT(.2); put(sosfilt(sos('bandpass',[1500,7000]),rng.standard_normal(len(q)))*np.exp(-q*26),s+k*b,.09)
            for k in range(8): q=TT(.05); put(sosfilt(sos('highpass',8000),rng.standard_normal(len(q)))*np.exp(-q*90),s+k*b/2,.045,.3)
        bar+=1
    tt=np.arange(N)/SR; g=np.ones(N)
    for i,l in enumerate(part['lines']):
        if l.get('mute'): g[(tt>starts[i]-.1)&(tt<(starts[i+1]-.05 if i+1<len(starts) else T))]=0
    mu*=np.convolve(g,np.ones(2000)/2000,'same')[:,None]; env=np.convolve(np.abs(vo),np.ones(6000)/6000,'same'); mu*=(1-.45*np.clip(env/.12,0,1))[:,None]
    ir=rng.standard_normal(int(1.2*SR))*np.exp(-TT(1.2)*5); wet=np.stack([fftconvolve(mu[:,j],ir)[:N] for j in(0,1)],1); mu+=wet/np.abs(wet).max()*.06
    def sent(i,k): return [s for s in seg if s['line']==i and s['sent']==k][0]['words'][0][1]
    def ding(s):
        for f,o in((1175,0),(1760,.09)): q=TT(.7); put(np.sin(2*np.pi*f*q)*np.exp(-q*7),s+o,.2)
    for i,l in enumerate(part['lines']):
        sc=l['scene']; at=sent(i,sc.get('at',0))-.08
        if 'notif' in sc or ('chat' in sc and sc['chat'].get('new')): ding(at)
        elif i and (sc['type']=='image' or 'receipt' in sc): q=TT(.4); put(sosfilt(sos('bandpass',[500,4000]),rng.standard_normal(len(q)))*np.sin(np.pi*q/.4)**2,starts[i]-.3,.12)
        if 'call' in sc and not sc['call'].get('result'):
            for o in(.1,1.3): q=TT(.8); put(np.sin(2*np.pi*425*q)*np.minimum(1,np.minimum(q,.8-q)/.02),starts[i]+o,.045)
        if l.get('boom'): q=TT(1.6); put(np.sin(2*np.pi*np.cumsum(36+60*np.exp(-q*9))/SR)*np.exp(-q*2.6),at,.75)
        if sc.get('rain'):
            a0=max(0,int((starts[i]-.1)*SR)); a1=int((starts[i+1]-.1 if i+1<len(starts) else T)*SR); r=sosfilt(sos('bandpass',[700,7000]),rng.standard_normal(a1-a0)); n=np.arange(len(r)); r*=np.minimum(1,np.minimum(n,n[::-1])/3000)*.045; m=min(len(r),N-a0); mu[a0:a0+m]+=r[:m,None]
    o=vo[:,None]*.95+mu; o*=np.minimum(1,(T-tt)/.5)[:,None]; o=np.tanh(o*1.05); o=o/np.abs(o).max()*.95
    with wave.open(wav,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype('<i2').tobytes())
    return dict(starts=starts,seg=seg,T=T)
def hud(h):
    S,c=surf(760,170); st=float(h.get('stand',1)); rgb(c,'000000',.55); rr(c,0,0,760,150 if h.get('text') else 108,20); c.fill(); rgb(c,'FFFFFF',.25); rr(c,24,78,712,16,8); c.fill(); rgb(c,'C6FF3D' if st>.35 else 'FF5A4A'); rr(c,24,78,max(16,712*st),16,8); c.fill()
    im=pil(S); d=ImageDraw.Draw(im); d.text((24,14),h['titel'],font=fit(h['titel'],50,712),fill='white')
    if h.get('text'): d.text((24,102),h['text'],font=F(34,'Bold'),fill=(255,206,90))
    return spr(im)
def cam(im,z,cx,cy): return cv2.warpAffine(im,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
class Part:
    def __init__(s,st,i,plan,mod):
        s.st,s.part,s.P,s.mod=st,st['parts'][i],plan,mod; s.L=s.part['lines']; s.cut=[0]+[x-.09 for x in plan['starts'][1:]]+[plan['T']+1]; s.c={}; s.clips={}
        r=np.random.default_rng(3); s.drops=[(r.uniform(-100,W+100),r.uniform(0,H),r.uniform(1700,2600),r.uniform(24,60)) for _ in range(230)]
        y,x=np.mgrid[0:H,0:W].astype(np.float32); s.VG=np.repeat((np.clip(1.08-.55*(((x-540)/760)**2+((y-900)/1250)**2),.35,1)*255).astype(np.uint8)[...,None],3,2)
        s.CF=F(84,'Black'); s.ch=[]
        for g in plan['seg']:
            cur=[]
            for w in g['words']:
                if cur and (len(cur)>=3 or s.CF.getlength(' '.join(x[0] for x in cur)+' '+w[0])>880 or cur[-1][0][-1] in ',:'): s.ch.append(cur); cur=[]
                cur.append(w)
            s.ch.append(cur)
        s.end=tag(s.part['end'],110 if len(s.part['end'])<9 else 72); s.no=tag(f"TEIL {i+1}/{len(st['parts'])}",40,'white','171B26')
    def m(s,key,f):
        if key not in s.c:
            if key[0]=='c':  # alte Untertitel verwerfen, sonst laeuft bei langen Parts der Speicher voll
                for k in [k for k in s.c if k[0]=='c' and k[1]<key[1]-1]: del s.c[k]
            s.c[key]=f()
        return s.c[key]
    def fn(s,n,t=None):
        if t is not None and getattr(s.mod,'ANIM',0) and hasattr(s.mod,n):
            q=int(max(0,t)*15)+1
            if s.c.get('aq')!=(n,q): s.mod.Z.t=q/15; s.c['ab']=getattr(s.mod,n)(); s.c['aq']=(n,q)
            return s.c['ab']
        im=[k for k in s.c if k[0]=='fn']
        if ('fn',n) not in s.c and len(im)>6: del s.c[im[0]]
        return s.m(('fn',n),getattr(s.mod,n,None) or getattr(lib,n))
    def foot(s,n,t,dim,blur,z):
        """Gezeichneter Hintergrund hinter Handy-Karten (keine Stadtvideos mehr, Wunsch von Marcel)."""
        def mk():
            S,c=base('141B33','070A14'); glow(c,250,420,620,'3E6FA8',.55); glow(c,860,1250,680,'8E4A7E',.45); r=np.random.default_rng(4)
            for _ in range(16): glow(c,r.uniform(0,W),r.uniform(0,H),r.uniform(50,130),['FFC070','9AB8FF','C6FF3D'][int(r.integers(0,3))],.16)
            return arr(S)[...,:3]
        return cam(s.m(('bg',),mk),1.06+.03*math.sin(t*.5),540+60*math.sin(t*.3),960)
    def rain(s,f,t):
        o=np.zeros((H//2,W//2),np.uint8)
        for x,y,v,l in s.drops: yy=(y+v*t)%(H+100)-50; xx=x-yy*.1; cv2.line(o,(int(xx*4),int(yy*4)),(int((xx-l*.1)*4),int((yy+l)*4)),130,1,cv2.LINE_AA,3)
        cv2.add(f,cv2.cvtColor(cv2.resize(cv2.convertScaleAbs(o,alpha=.55),(W,H)),cv2.COLOR_GRAY2RGB),f)
    def frame(s,t):
        i=max(j for j in range(len(s.L)) if s.cut[j]<=t); u=t-s.cut[i]; sc=s.L[i]['scene']; js=json.dumps(sc,sort_keys=True)
        at=[g for g in s.P['seg'] if g['line']==i and g['sent']==sc.get('at',0)][0]['words'][0][1]-.08; v=t-at if 'at' in sc else u; v0=v+(.12 if i==0 and 'at' not in sc else 0)
        ui=any(k in sc for k in('receipt','call','chat'))
        if sc['type'] in('footage','card'): f=s.foot(None,t if ui else u+sc.get('off',0),sc.get('dim',.42 if ui else .9),sc.get('blur',6 if ui else 0),1.08 if ui else 1.04+.03*u)
        else:
            n=sc['name']; tt=u
            if 'swap' in sc and v>=0: n=sc['swap']; tt=v
            f=cam(s.fn(n,tt),1.02+sc.get('zoom',.035)*u,sc.get('cx',540),sc.get('cy',900))
            if sc.get('rain'): s.rain(f,t)
            if 'swap' in sc and 0<=v<.12: f=cv2.convertScaleAbs(f,alpha=1,beta=int(60*(1-v/.12)))
        if 'notif' in sc: blend(f,s.m(js,lambda:notif(**sc['notif'])),40,560-(1-back(v0/.45))*500,1 if v0>0 else 0,1+.03*math.sin(min(1,max(0,(u-2.0)/.5))*pi))
        if 'receipt' in sc: r=sc['receipt']; k=v>=0 and 'at' in sc or 'at' not in sc and u>1.5; blend(f,s.m((js,k),lambda:receipt(**r,full=k)),50,480+(1-ease(u/.35))*300,ease(u/.2),1+(.04*ease(v/.5) if k and 'at' in sc else 0))
        if 'call' in sc:
            r=sc['call']; blend(f,s.m(js,lambda:call(**r)),120,420+(1-ease(u/.35))*(0 if r.get('result') else 300),ease(u/.2),.94+.06*back(u/.35))
            if not r.get('result'):
                for q in(0,.5): p=((u+q)%1); cv2.circle(f,(540,690),int(124+p*34),tuple(int(x*(1-p)*.8+30*p) for x in GR),5,cv2.LINE_AA)
        if 'chat' in sc:
            r=sc['chat']; blend(f,s.m(('hd',r['name']),lambda:chathead(r['name'])),30,330); y=560
            for o in r.get('old',[]): b=s.m(('b',o),lambda:bubble(o)); blend(f,b,60,y); y+=b[0].shape[0]+22
            if r.get('new') and v>=0: b=s.m(('n',r['new'],r.get('hot')),lambda:bubble(r['new'],r.get('hot',False))); blend(f,b,60,y+(1-back(v/.35))*60,ease(v0/.12))
            elif r.get('typing') or r.get('new'): blend(f,s.m(('d',int(u*5)%3),lambda:dots(int(u*5)%3)),60,y,ease(u/.2))
        if 'sprite' in sc:
            r=sc['sprite']
            if v>0: blend(f,s.fn(r['name']),r['x'],r['y']-(1-back(v/.4))*500,ease(v/.12))
        if 'tag' in sc: g=s.m(('t',sc['tag']),lambda:tag(sc['tag'])); blend(f,g,540-g[0].shape[1]/2,270,ease(u/.2),.7+.3*back(u/.35))
        f=cv2.multiply(f,s.VG,scale=1/255)
        h=s.L[i].get('hud')
        if h: blend(f,s.m(('hud',json.dumps(h,sort_keys=True)),lambda:hud(h)),160,262,ease(u/.15))
        if i and u<.1 and sc['type']=='image': f=cv2.convertScaleAbs(f,alpha=1,beta=int(60*(1-u/.1)))
        blend(f,s.no,540-s.no[0].shape[1]/2,150,.9)
        LE=s.P['seg'][-1]['words'][-1][2]+.2
        if t>LE: blend(f,s.end,540-s.end[0].shape[1]/2,1370,ease((t-LE)/.15),.7+.3*back((t-LE)/.35))
        for n,c in enumerate(s.ch):
            en=c[-1][2]+.12; en=min(en,s.ch[n+1][0][1]-.02) if n+1<len(s.ch) else en
            if c[0][1]-.02<=t<en: k=max([j for j,w in enumerate(c) if w[1]<=t+.02] or [0]); blend(f,s.m(('c',n,k),lambda:s.cap(c,k)),0,1385,1,.88+.12*back((t-c[0][1]+.05)/.16))
        return f
    def cap(s,c,k):
        ws=[w[0] for w in c]; f=s.CF; tot=f.getlength(' '.join(ws))
        if tot>940: f=F(int(84*940/tot),'Black'); tot=f.getlength(' '.join(ws))
        im=Image.new('RGBA',(W,170),(0,0,0,0)); d=ImageDraw.Draw(im); x=(W-tot)/2
        for j,w in enumerate(ws): d.text((x,85),w,font=f,fill=GR if j==k else 'white',anchor='lm',stroke_width=9,stroke_fill=(5,7,12)); x+=f.getlength(w+' ')
        return spr(im)
def main():
    path,mode=sys.argv[1],sys.argv[2]; st=json.load(open(path)); base=path[:-5]; mod=None
    if os.path.exists(base+'_scenes.py'): sp=importlib.util.spec_from_file_location('sc',base+'_scenes.py'); mod=importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    for i in range(len(st['parts'])):
        if len(sys.argv)>3 and int(sys.argv[3])!=i+1: continue
        wav=f'{base}_{i+1}.wav'; pj=f'{base}_{i+1}.plan.json'
        if not os.path.exists(pj): plan=audio(st,i,wav); json.dump(plan,open(pj,'w'))
        plan=json.load(open(pj)); p=Part(st,i,plan,mod); T=plan['T']; 
        print('Teil',i+1,round(T,1),'s, davon Erzaehlung',round(plan['seg'][-1]['words'][-1][2]-plan['starts'][0],1),'s',flush=True)
        if mode=='audio': continue
        if mode=='sheet':
            im=[cv2.resize(p.frame(a+(min(b,T)-a)*.82),(324,576),interpolation=cv2.INTER_AREA) for a,b in zip(p.cut,p.cut[1:])]+[cv2.resize(p.frame(T-.4),(324,576),interpolation=cv2.INTER_AREA)]
            while len(im)%7: im.append(im[0]*0)
            Image.fromarray(np.vstack([np.hstack(im[k:k+7]) for k in range(0,len(im),7)])).save(f'{base}_{i+1}_sheet.png')
        else:
            x=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i pipe:0 -i {wav} -c:v libx264 -preset veryfast -crf 23 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -ar 44100 -shortest -movflags +faststart {base}_teil{i+1}.mp4',shell=True,stdin=subprocess.PIPE)
            for n in range(int(T*FPS)): x.stdin.write(p.frame(n/FPS).tobytes())
            x.stdin.close(); assert x.wait()==0
main()
