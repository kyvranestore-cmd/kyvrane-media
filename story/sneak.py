"""Sneak Peek fuer die Instagram-Story (ca. 10 s).  python3 sneak.py stories/<id>.json "18 UHR"  -> stories/<id>_teil0_sneak.mp4
Anfang von Part 1 mit Schild SNEAK PEEK, danach Endkarte HEUTE AB ... UHR. Braucht den fertigen Part 1 (mp4 und plan.json)."""
import sys,json,subprocess,os
from lib import *
b=sys.argv[1][:-5]; zeit=sys.argv[2] if len(sys.argv)>2 else '18 UHR'; p=json.load(open(b+'_1.plan.json')); v=b+'_teil1.mp4'
ends=[s['words'][-1][2] for s in p['seg']]; t=max([e for e in ends if e<=9] or [ends[0]])+.25; tmp=b+'_sneak'
def karte(ende):
    i=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(i)
    def schild(y,txt,sz,fg,bg,r=26,px=44,py=24):
        f=F(sz,'Black'); w=f.getlength(txt); d.rounded_rectangle((W/2-w/2-px,y-sz*.5-py,W/2+w/2+px,y+sz*.5+py),r,fill=bg); d.text((W/2,y),txt,font=f,fill=fg,anchor='mm')
    if not ende: schild(215,'SNEAK PEEK',64,(16,20,28),GR+(255,))
    else:
        d.rectangle((0,0,W,H),fill=(8,10,20,150)); schild(640,'NEUE STORY',78,'white',(23,27,38,255)); schild(850,'HEUTE',170,(16,20,28),GR+(255,)); schild(1085,'AB '+zeit,128,(16,20,28),(246,196,69,255)); d.text((W/2,1270),'Alle Teile auf dem Profil',font=F(52,'Bold'),fill='white',anchor='mm')
    i.save(f'{tmp}_{int(ende)}.png')
karte(0); karte(1); E=3.0
f=(f"[0:v]trim=0:{t},setpts=PTS-STARTPTS[a0];[a0][1:v]overlay[a];[0:v]trim={t-.05}:{t},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={E},boxblur=22:2[b0];[b0][2:v]overlay[b];[a][b]concat=n=2:v=1,fps=30,format=yuv420p[v];"
   f"[0:a]atrim=0:{t},asetpts=PTS-STARTPTS,afade=t=out:st={t-.3}:d=0.3,apad=pad_dur={E}[s]")
subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',tmp+'_0.png','-i',tmp+'_1.png','-filter_complex',f,'-map','[v]','-map','[s]','-t',str(t+E),'-c:v','libx264','-preset','veryfast','-crf','22','-c:a','aac','-b:a','160k','-movflags','+faststart',b+'_teil0_sneak.mp4'],check=True)
[os.remove(f'{tmp}_{k}.png') for k in(0,1)]; print(b+'_teil0_sneak.mp4',round(t+E,1),'s')
