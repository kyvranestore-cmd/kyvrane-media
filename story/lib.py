"""Zeichen-Bibliothek (cairo): Hintergruende, Figuren, UI-Karten."""
import cairocffi as cairo, numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30; pi=math.pi
F=lambda s,w='Bold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',s)
GR=(198,255,61); DK=(16,20,28)
def surf(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); return s,cairo.Context(s)
def arr(s):
    s.flush(); a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(s.get_height(),s.get_width(),4); return a[...,[2,1,0,3]].copy()
def pil(s):
    a=arr(s).astype(np.float32); al=np.maximum(a[...,3:],1); a[...,:3]=np.minimum(255,a[...,:3]*255/al); return Image.fromarray(a.astype(np.uint8),'RGBA')
def spr(im):
    a=np.asarray(im).astype(np.float32); al=a[...,3:]; return (a[...,:3]*al/255).astype(np.uint8),np.repeat(al,3,2).astype(np.uint8)
def blend(f,s,x,y,o=1.,sc=1.):
    if o<=.01: return
    c,a=s
    if abs(sc-1)>.003:
        h,w=c.shape[:2]; n=(max(1,int(w*sc)),max(1,int(h*sc))); x+=(w-n[0])/2; y+=(h-n[1])/2
        c,a=cv2.resize(c,n,interpolation=cv2.INTER_AREA if sc<1 else 1),cv2.resize(a,n,interpolation=cv2.INTER_AREA if sc<1 else 1)
    x,y=int(round(x)),int(round(y)); h,w=c.shape[:2]; x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    c=c[y0-y:y1-y,x0-x:x1-x]; a=a[y0-y:y1-y,x0-x:x1-x]
    if o<1: c=cv2.convertScaleAbs(c,alpha=o); a=cv2.convertScaleAbs(a,alpha=o)
    r=f[y0:y1,x0:x1]; r[:]=cv2.add(cv2.multiply(r,cv2.bitwise_not(a),scale=1/255),c)
def rr(c,x,y,w,h,r):
    c.new_sub_path()
    for cx,cy,a in((x+w-r,y+r,-pi/2),(x+w-r,y+h-r,0),(x+r,y+h-r,pi/2),(x+r,y+r,pi)): c.arc(cx,cy,r,a,a+pi/2)
    c.close_path()
def rgb(c,h,a=1): c.set_source_rgba(*[int(h[i:i+2],16)/255 for i in(0,2,4)],a)
def glow(c,x,y,r,h,a=1,add=True):
    g=cairo.RadialGradient(x,y,0,x,y,r); k=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    for p,q in((0,1),(.25,.5),(.55,.15),(1,0)): g.add_color_stop_rgba(p,*k,a*q)
    c.save(); c.set_operator(cairo.OPERATOR_ADD if add else cairo.OPERATOR_OVER); c.set_source(g); c.arc(x,y,r,0,2*pi); c.fill(); c.restore()
def lin(c,x0,y0,x1,y1,*st):
    g=cairo.LinearGradient(x0,y0,x1,y1)
    for p,h,a in st: g.add_color_stop_rgba(p,*[int(h[i:i+2],16)/255 for i in(0,2,4)],a)
    c.set_source(g)
ease=lambda x:1-(1-min(max(x,0),1))**3
def back(x): x=min(max(x,0),1)-1; return 1+2.2*x**3+1.2*x*x
# ---------- Figur ----------
def person(c,x,y,s,hoodie,arm=0,shade=1.0,rim='FFC27A'):
    """Fusspunkt x,y ; Hoehe ca. 300*s"""
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_join(1); c.set_line_cap(1)
    top='6E747C' if hoodie else 'C9CED6'
    rgb(c,'1B2233'); c.set_line_width(27)
    for a,b in((-15,-19),(15,19)): c.move_to(a,-135); c.line_to(b,-12); c.stroke()
    rgb(c,'E8E8E4'); 
    for a in(-24,18): rr(c,a-9,-14,32,14,6); c.fill()
    rgb(c,top)
    c.move_to(-36,-232); c.curve_to(-20,-246,20,-246,36,-232); c.line_to(36,-122); c.curve_to(20,-114,-20,-114,-36,-122); c.close_path(); c.fill()
    c.set_line_width(23)
    if hoodie: c.move_to(-35,-222); c.line_to(-46,-165); c.line_to(-22,-140); c.stroke(); c.move_to(35,-222)
    else: c.move_to(-35,-222); c.line_to(-40,-190); c.stroke(); c.move_to(35,-222)
    if arm: c.line_to(62,-262); c.line_to(58,-312); c.stroke()
    elif hoodie: c.line_to(46,-165); c.line_to(22,-140); c.stroke()
    else: c.line_to(40,-190); c.stroke()
    rgb(c,'D9A27E')
    if not hoodie:
        c.set_line_width(16); c.move_to(-40,-182); c.line_to(-20,-160); c.line_to(18,-172); c.stroke(); c.move_to(40,-182); c.line_to(20,-160); c.line_to(-16,-170); c.stroke()
    if arm: c.arc(57,-326,11,0,2*pi); c.fill()
    if hoodie:
        rgb(c,'5A6068'); c.move_to(-34,-236); c.curve_to(-42,-318,42,-318,34,-236); c.close_path(); c.fill()
        rgb(c,'2A2D33'); c.save(); c.translate(0,-268); c.scale(1,1.2); c.arc(0,0,22,0,2*pi); c.fill(); c.restore()
        rgb(c,'D9A27E'); c.save(); c.translate(0,-265); c.scale(1,1.15); c.arc(0,0,18,0,2*pi); c.fill(); c.restore()
        rgb(c,'C6FF3D'); c.set_line_width(4)
        for a in(-9,9): c.move_to(a,-236); c.line_to(a*1.15,-196); c.stroke()
        rgb(c,'565C64'); c.move_to(-22,-168); c.line_to(22,-168); c.line_to(28,-134); c.line_to(-28,-134); c.close_path(); c.fill()
    else:
        c.rectangle(-8,-250,16,16); c.fill(); c.save(); c.translate(0,-272); c.scale(1,1.18); c.arc(0,0,22,0,2*pi); c.fill(); c.restore()
        rgb(c,'2B1F1A'); c.arc(0,-280,24,pi*.98,pi*2.02); c.curve_to(14,-290,-8,-286,-24,-276); c.fill()
    c.restore()
def base(top,bot):
    s,c=surf(W,H); lin(c,0,0,0,H,(0,top,1),(1,bot,1)); c.paint(); return s,c
# ---------- Tankstelle ----------
def station(second):
    s,c=base('060A1A','141C33')
    r=np.random.default_rng(5)
    for i in range(9):
        x=i*130-20; h=int(r.integers(140,380)); rgb(c,'0C1224'); c.rectangle(x,1050-h,124,h); c.fill()
        for a in range(4):
            for b in range(h//44):
                if r.random()<.22: rgb(c,'FFCF7D',.55); c.rectangle(x+14+a*27,1062-h+b*44,13,20); c.fill()
    lin(c,0,1040,0,H,(0,'1A2238',1),(1,'080B16',1)); c.rectangle(0,1040,W,H); c.fill()
    # Shop
    rgb(c,'222B42'); c.rectangle(560,760,520,300); c.fill(); lin(c,0,810,0,1040,(0,'FFE9B8',1),(1,'E9A95A',1)); c.rectangle(590,810,460,230); c.fill()
    rgb(c,'7A4E2A',.55)
    for i in range(3):
        c.rectangle(600,862+i*60,440,6); c.fill()
        for k in range(13): c.rectangle(608+k*33,862+i*60-int(r.integers(18,40)),20,40); c.fill()
    rgb(c,'222B42'); 
    for x in(740,895): c.rectangle(x,810,10,230); c.fill()
    # Dach
    for x in(150,860): lin(c,x,0,x+46,0,(0,'3C4763',1),(1,'232B42',1)); c.rectangle(x,560,46,520); c.fill()
    lin(c,0,430,0,570,(0,'3A4668',1),(1,'242D47',1)); c.rectangle(-10,430,1000,130); c.fill()
    rgb(c,'C6FF3D'); c.rectangle(-10,470,1000,16); c.fill(); rgb(c,'FFFDF0')
    for x in(120,420,720): c.rectangle(x,556,170,14); c.fill()
    for x in(205,505,805):
        c.save(); c.set_operator(cairo.OPERATOR_ADD); lin(c,0,565,0,1200,(0,'FFF1C4',.30),(1,'FFF1C4',0)); c.move_to(x-80,568); c.line_to(x+80,568); c.line_to(x+260,1200); c.line_to(x-260,1200); c.close_path(); c.fill(); c.restore()
    # Zapfsaeule
    rgb(c,'11172A'); rr(c,255,800,190,285,16); c.fill(); lin(c,265,0,435,0,(0,'E8ECF2',1),(1,'AEB6C6',1)); rr(c,265,810,170,265,12); c.fill()
    rgb(c,'0E1424'); rr(c,285,835,130,74,8); c.fill(); rgb(c,'C6FF3D'); 
    for k in(0,1): c.rectangle(300,850+k*24,[84,58][k],12); c.fill()
    rgb(c,'11172A'); c.set_line_width(10); c.move_to(435,900); c.curve_to(500,940,480,1050,432,1020); c.stroke()
    glow(c,820,930,420,'FFB85A',.45); glow(c,505,560,700,'FFF1C4',.25)
    # Reflexe
    lin(c,0,1060,0,1500,(0,'FFC46B',.35),(1,'FFC46B',0)); c.move_to(600,1060); c.line_to(1050,1060); c.line_to(1130,1500); c.line_to(470,1500); c.close_path(); c.fill()
    rgb(c,'000000',.35)
    if second: c.save(); c.translate(640,1262); c.scale(1,.16); c.arc(0,0,130,0,2*pi); c.restore(); c.fill(); person(c,640,1262,1.75,False)
    return arr(s)[...,:3]
def hoodie(c,x,y,sc):
    c.save(); c.translate(x,y); c.scale(sc,sc); c.set_line_join(1); c.set_line_cap(1)
    lin(c,-150,0,150,0,(0,'5C626B',1),(.5,'858C96',1),(1,'565C65',1))
    c.move_to(-95,-130); c.curve_to(-150,-115,-170,-80,-180,-20); c.line_to(-212,190); c.line_to(-150,204); c.line_to(-124,30); c.line_to(-124,230); c.line_to(124,230); c.line_to(124,30); c.line_to(150,204); c.line_to(212,190); c.line_to(180,-20); c.curve_to(170,-80,150,-115,95,-130); c.close_path(); c.fill()
    rgb(c,'4A5059')
    c.rectangle(-124,206,248,26); c.fill()
    for q in(-1,1): c.move_to(q*212,190); c.line_to(q*150,204); c.line_to(q*146,182); c.line_to(q*208,168); c.close_path(); c.fill()
    lin(c,-90,0,90,0,(0,'6B717B',1),(.5,'929AA5',1),(1,'646A74',1)); c.move_to(-100,-118); c.curve_to(-120,-260,120,-260,100,-118); c.curve_to(50,-80,-50,-80,-100,-118); c.fill()
    rgb(c,'23262C'); c.move_to(-58,-128); c.curve_to(-66,-218,66,-218,58,-128); c.curve_to(30,-100,-30,-100,-58,-128); c.fill()
    rgb(c,'C6FF3D'); c.set_line_width(7)
    for q in(-1,1): c.move_to(q*34,-104); c.curve_to(q*38,-60,q*30,-40,q*34,-5); c.stroke()
    rgb(c,'5A6069'); c.move_to(-62,100); c.line_to(62,100); c.line_to(88,190); c.line_to(-88,190); c.close_path(); c.fill()
    c.restore()
def flatlay():
    s,c=base('10172B','070A14'); glow(c,540,820,760,'FFC070',.45); rgb(c,'000000',.4); c.save(); c.translate(540,1175); c.scale(1,.12); c.arc(0,0,315,0,2*pi); c.restore(); c.fill(); hoodie(c,540,800,1.5); return arr(s)[...,:3]
def note():
    s,c=surf(460,250); lin(c,0,0,460,250,(0,'5E8FD0',1),(1,'9CC3F0',1)); rr(c,5,5,450,240,12); c.fill(); rgb(c,'FFFFFF',.35); rr(c,22,22,416,206,8); c.set_line_width(4); c.stroke(); rgb(c,'FFFFFF',.2); c.arc(340,125,80,0,2*pi); c.fill()
    im=pil(s); ImageDraw.Draw(im).text((48,125),'20 €',font=F(118,'Black'),fill='white',anchor='lm'); return spr(im.rotate(-9,expand=True,resample=Image.BICUBIC))
def street(on):
    s,c=base('0A1022','05070F')
    lin(c,0,250,0,1500,(0,'1B2338',1),(1,'121829',1)); c.rectangle(0,0,W,H); c.fill()
    # Haus gegenueber
    rgb(c,'0D1322'); c.rectangle(0,0,W,620); c.fill(); r=np.random.default_rng(9)
    for i in range(7):
        for k in range(4):
            lit=r.random()<.12; rgb(c,'FFC873' if lit else '182039',.9); c.rectangle(50+i*148,60+k*140,84,96); c.fill()
    rgb(c,'2A3350'); c.rectangle(0,620,W,120); c.fill(); rgb(c,'3A4568'); c.rectangle(0,734,W,10); c.fill()
    rgb(c,'141A2B'); c.rectangle(0,744,W,620); c.fill(); rgb(c,'59627F',.7)
    for i in range(6): c.rectangle(-40+i*210,1235,120,12); c.fill()
    # Laterne
    rgb(c,'39435F'); c.rectangle(196,300,16,440); c.fill(); c.rectangle(196,300,120,12); c.fill(); rgb(c,'FFF3CF'); rr(c,276,308,70,16,8); c.fill()
    c.save(); c.set_operator(cairo.OPERATOR_ADD); lin(c,0,320,0,1150,(0,'FFD48A',.38),(1,'FFD48A',.03)); c.move_to(280,322); c.line_to(342,322); c.line_to(700,1120); c.line_to(-60,1120); c.close_path(); c.fill(); c.restore(); glow(c,311,318,240,'FFD48A',.7)
    # Auto (Seite)
    c.save(); c.translate(640,1060); c.scale(1.15,1.15); rgb(c,'000000',.5); c.save(); c.scale(1,.1); c.arc(0,60,330,0,2*pi); c.restore(); c.fill()
    lin(c,0,-170,0,0,(0,'3D4867',1),(.5,'1B2238',1),(1,'0C101D',1))
    c.move_to(-300,-20); c.curve_to(-312,-80,-290,-96,-215,-104); c.curve_to(-150,-168,-110,-178,-10,-178); c.curve_to(90,-178,130,-150,190,-104); c.curve_to(270,-98,300,-84,302,-20); c.close_path(); c.fill()
    rgb(c,'8FA3D8',.45); c.move_to(-180,-106); c.curve_to(-130,-154,-105,-162,-20,-162); c.line_to(-20,-106); c.close_path(); c.fill(); c.move_to(-4,-162); c.curve_to(80,-162,110,-142,155,-106); c.line_to(-4,-106); c.close_path(); c.fill()
    rgb(c,'AFC0EE',.5); c.set_line_width(4); c.move_to(-290,-74); c.curve_to(-100,-90,150,-90,292,-74); c.stroke()
    for x in(-195,190): rgb(c,'05070D'); c.arc(x,-16,56,0,2*pi); c.fill(); rgb(c,'8088A0'); c.arc(x,-16,34,0,2*pi); c.fill(); rgb(c,'20263A'); c.arc(x,-16,24,0,2*pi); c.fill()
    rgb(c,'FF3B3B'); rr(c,280,-86,22,20,5); c.fill(); rgb(c,'FFF6D8'); rr(c,-304,-82,30,22,6); c.fill()
    if on:
        glow(c,-292,-72,170,'FFF1C0',1); glow(c,292,-76,110,'FF4040',.8); c.save(); c.set_operator(cairo.OPERATOR_ADD); lin(c,-300,0,-760,0,(0,'FFF1C0',.5),(1,'FFF1C0',0)); c.move_to(-296,-80); c.line_to(-760,-170); c.line_to(-760,60); c.line_to(-296,-62); c.close_path(); c.fill(); c.restore()
    c.restore()
    return s,c
def street_img(arm):
    s,c=street(True); rgb(c,'000000',.45); c.save(); c.translate(330,1160); c.scale(1,.15); c.arc(0,0,100,0,2*pi); c.restore(); c.fill(); person(c,330,1160,1.45,True,arm); return arr(s)[...,:3]
def winframe():
    s,c=surf(W,H); rgb(c,'0A0C14'); c.rectangle(0,0,W,H); c.fill(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(70,170,452,1130); c.fill(); c.rectangle(558,170,452,1130); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    lin(c,0,1300,0,1420,(0,'2C3044',1),(1,'10131F',1)); c.rectangle(0,1300,W,70); c.fill(); rgb(c,'3A4060',.8); c.set_line_width(4)
    for x in(70,558): c.rectangle(x,170,452,1130); c.stroke()
    return spr(pil(s))
# ---------- UI ----------
def card(w,h,col='171B26',a=.96,r=44):
    s,c=surf(w+80,h+80)
    for i in range(14): rgb(c,'000000',.035); rr(c,40-i*2,48-i*2,w+i*4,h+i*4,r+i*2); c.fill()
    rgb(c,col,a); rr(c,40,40,w,h,r); c.fill(); rgb(c,'FFFFFF',.14); rr(c,41,41,w-2,h-2,r); c.set_line_width(2); c.stroke(); return s,c
def notif(app='Meine Bank',title='Zahlungseingang',big='+50.000,00 €',time='03:07'):
    s,c=card(920,230); rgb(c,'C6FF3D'); rr(c,76,96,118,118,30); c.fill()
    im=pil(s); d=ImageDraw.Draw(im); d.text((135,156),app[0].upper(),font=F(76,'Black'),fill=DK,anchor='mm'); d.text((226,82),app,font=F(34,'SemiBold'),fill=(170,178,196)); d.text((922,82),time,font=F(34,'Medium'),fill=(170,178,196),anchor='ra'); d.text((226,132),title,font=F(40,'SemiBold'),fill='white'); d.text((226,184),big,font=fit(big,58,690),fill=GR); return spr(im)
def fit(t,sz,w,wt='Black'):
    while F(sz,wt).getlength(t)>w and sz>20: sz-=2
    return F(sz,wt)
def receipt(title,big,row,label,value,full):
    s,c=card(900,680); rgb(c,'FFFFFF',.12)
    for y in(300,440): c.rectangle(90,y,800,2); c.fill()
    if full: rgb(c,'C6FF3D',.16); rr(c,74,470,832,196,26); c.fill(); rgb(c,'C6FF3D'); rr(c,74,470,832,196,26); c.set_line_width(4); c.stroke()
    im=pil(s); d=ImageDraw.Draw(im); g=(150,158,178)
    d.text((90,92),title,font=F(38,'SemiBold'),fill=g); d.text((90,146),big,font=fit(big,100,800),fill=GR); d.text((90,346),row[0],font=F(40,'Medium'),fill=g); d.text((890,346),row[1],font=fit(row[1],44,600,'Bold'),fill='white',anchor='ra')
    d.text((106,494),label,font=F(38,'Medium'),fill=g)
    if full: d.text((106,558),value,font=fit(value,70,770),fill='white')
    return spr(im)
def call(name,status,result=None):
    s,c=card(760,800); rgb(c,'C6FF3D' if result else '2B3346'); c.arc(420,270,120,0,2*pi); c.fill()
    if not result: rgb(c,'FF4D4D'); c.arc(420,700,62,0,2*pi); c.fill(); rgb(c,'FFFFFF'); rr(c,384,688,72,24,12); c.fill()
    else: rgb(c,'C6FF3D',.16); rr(c,110,620,620,150,30); c.fill()
    im=pil(s); d=ImageDraw.Draw(im); d.text((420,270),name[0].upper(),font=F(130,'Black'),fill=DK if result else 'white',anchor='mm'); d.text((420,470),name,font=fit(name,66,680),fill='white',anchor='mm'); d.text((420,545),status,font=F(42,'Medium'),fill=(170,178,196),anchor='mm')
    if result: d.text((420,695),result,font=fit(result,62,560),fill=GR,anchor='mm')
    return spr(im)
def bubble(txt,hot=False):
    col,fg=('C6FF3D',DK) if hot else ('2A3042','white'); f=F(58,'Bold'); ls=['']
    for wd in txt.split():
        if f.getlength(ls[-1]+' '+wd)>760: ls.append(wd)
        else: ls[-1]=(ls[-1]+' '+wd).strip()
    w=int(max(f.getlength(l) for l in ls))+90; h=len(ls)*76+64; s,c=surf(w+40,h+20); rgb(c,col); rr(c,30,4,w,h,46); c.fill(); c.move_to(34,h-60); c.curve_to(34,h-10,20,h+2,4,h+6); c.curve_to(40,h+10,70,h,90,h-20); c.fill(); im=pil(s); d=ImageDraw.Draw(im)
    for i,l in enumerate(ls): d.text((72,34+i*76),l,font=f,fill=fg)
    return spr(im)
def chathead(name='Unbekannte Nummer'):
    s,c=card(940,150); rgb(c,'4A536C'); c.arc(122,115,46,0,2*pi); c.fill(); rgb(c,'AEB7CE'); c.arc(122,102,16,0,2*pi); c.fill(); c.arc(122,148,28,pi,2*pi); c.fill(); im=pil(s); d=ImageDraw.Draw(im); d.text((196,74),name,font=F(48,'Bold'),fill='white'); d.text((196,130),'online',font=F(34,'Medium'),fill=GR); return spr(im)
def dots(k):
    s,c=surf(220,120); rgb(c,'2A3042'); rr(c,20,4,180,104,46); c.fill()
    for i in range(3): rgb(c,'FFFFFF',.35+.65*(i==k)); c.arc(66+i*44,56-(8 if i==k else 0),13,0,2*pi); c.fill()
    return spr(pil(s))
def tag(t,sz=64,fg=(16,20,28),bg='C6FF3D'):
    f=F(sz,'Black'); w=int(f.getlength(t)); s,c=surf(w+90,sz+60); rgb(c,bg); rr(c,4,4,w+82,sz+52,24); c.fill(); im=pil(s); ImageDraw.Draw(im).text((45+w/2,30+sz/2),t,font=f,fill=fg,anchor='mm'); return spr(im)
