from kit import *
ANIM=True
WHO.update(mil=dict(skin='D9A27E',hair='2B1F1A',top='E8792B'),mama=dict(skin='D9A27E',hair='3A221A',top='2E9A7A',long=1),brack=dict(skin='F0C4A4',hair='E8D08A',top='1E2F5E',tie='E8B030'),wanda=dict(skin='EBC4A6',hair='C9CED6',top='F2C230',long=1),bk=dict(skin='EFC8A8',hair='8A5A34',top='F4F7FA'),v1=dict(skin='8A5638',hair='17120F',top='C23A6A',long=1),v2=dict(skin='E6BC9C',hair='E9ECEF',top='5A7FD8',old=1),v3=dict(skin='D9A27E',hair='A8542E',top='7A4AA8'),helf=dict(skin='D9A27E',hair='15110F',top='2A2D33',tie='2A2D33'))
RO='E0383E'; GE='F6C445'; DKH='14171F'; MUD='8A6444'
def poly(c,h,*p,a=1): rgb(c,h,a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def box(c,x,y,w,h,col,r=0,a=1): rgb(c,col,a); (rr(c,x,y,w,h,min(r,w/2,h/2)) if r else c.rectangle(x,y,w,h)); c.fill()
def T(x,y,t,sz=60,col='white',an='mm'): return (x,y,t,sz,'Black',col,an)
def tx(s,*it): return text(out(s),list(it))
LN=lambda x:min(1,max(0,x))
# ---------- Figuren
def key(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rgb(c,'9A6A1E'); c.set_line_width(34); c.arc(0,-150,62,0,2*pi); c.stroke(); box(c,-17,-90,34,300,'9A6A1E'); box(c,0,110,90,30,'9A6A1E'); box(c,0,165,70,30,'9A6A1E'); rgb(c,'F0C04A'); c.set_line_width(18); c.arc(-3,-153,62,0,2*pi); c.stroke(); box(c,-12,-90,17,290,'F0C04A'); c.restore()
def cap(c,x,y,s,col=RO):
    box(c,x-108*s,y-146*s,216*s,86*s,col,44*s); box(c,x-20*s,y-84*s,170*s,24*s,col,12*s); ell(c,x,y-108*s,26*s,26*s,'FFFFFF'); ell(c,x,y-108*s,17*s,17*s,GE)
_b=bust
def bust(c,x,y,s,who,mood='n',look=0):
    y+=wob(.45,7*s,len(who)); x+=wob(.23,5*s,len(who)); box(c,x-250*s,y+690*s,500*s,H,'0A0D16'); _b(c,x,y,s,who,mood,look)
    if who=='mil': cap(c,x,y,s)
    if who=='mama': box(c,x-110*s,y-96*s,220*s,34*s,RO,15*s); box(c,x-90*s,y+240*s,180*s,500*s,'FBF5E6',24*s); line(c,[(x-80*s,y+250*s),(x-60*s,y+145*s)],16*s,'FBF5E6'); line(c,[(x+80*s,y+250*s),(x+60*s,y+145*s)],16*s,'FBF5E6')
    if who=='brack': box(c,x-112*s,y-150*s,224*s,70*s,'FFFFFF',34*s); box(c,x-118*s,y-92*s,236*s,26*s,'14233F',12*s); ell(c,x,y-112*s,20*s,18*s,GE); line(c,[(x-34*s,y+118*s),(x,y+126*s),(x+34*s,y+118*s)],6*s,'B8875E')
    if who=='wanda': line(c,[(x-70*s,y+150*s),(x,y+300*s),(x+70*s,y+150*s)],10*s,'7A4A2E'); key(c,x,y+400*s,.62*s); [line(c,[(x+q*56*s,y+30*s),(x+q*72*s,y+24*s)],4*s,'B8875E') for q in(-1,1)]
def por(who,m,bg,g='FFF0B0',look=0,s=1.65,y=720):
    S,c=base(bg,'1A1030'); glow(c,540,650,900,g,.5); bust(c,540,y,s,who,m,look); return S,c
P=lambda *a,**k:(lambda:out(por(*a,**k)[0]))
def arm(c,who,x0,y0,x1,y1,w=120): line(c,[(x0,y0),(x1,y1)],w,WHO[who]['top']); a=math.atan2(y1-y0,x1-x0); ell(c,x1+math.cos(a)*w*.5,y1+math.sin(a)*w*.5,w*.52,w*.52,WHO[who]['skin'])
def fl(c,x,y,s,who,a=0):
    full(c,x,y,s,who,a)
    if who=='mil': c.save(); c.translate(x,y-272*s); c.scale(.24*s,.24*s); cap(c,0,0,1); c.restore()
    if who=='mama': box(c,x-24*s,y-205*s,48*s,95*s,'FBF5E6',8*s); box(c,x-25*s,y-296*s,50*s,10*s,RO,4*s)
    if who=='brack': box(c,x-26*s,y-308*s,52*s,18*s,'FFFFFF',8*s); box(c,x-28*s,y-294*s,56*s,7*s,'14233F',3*s)
    if who=='wanda': [box(c,x+q-12*s,y-70*s,26*s,70*s,'2E8A4A',7*s) for q in(-18*s,16*s)]; key(c,x,y-170*s,.16*s)
# ---------- Gegenstaende
def pz(c,x,y,r,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); ell(c,0,0,r,r,'C9803A'); ell(c,0,0,r*.86,r*.86,'E0503A'); ell(c,0,0,r*.8,r*.8,'F8D060'); [ell(c,math.cos(k*1.26)*r*.48,math.sin(k*1.26)*r*.48,r*.15,r*.15,'C23A32') for k in range(5)]; [ell(c,math.cos(k*1.26+.6)*r*.3,math.sin(k*1.26+.6)*r*.3,r*.07,r*.07,'3E7A3A') for k in range(5)]; c.restore()
def pb(c,x,y,w,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); h=w*.17; box(c,-w/2,-h/2,w,h,'FBF5E6',w*.02); box(c,-w/2,-h/2,w,h*.34,RO,w*.02); box(c,-w/2,h*.38,w,h*.12,'D8CBB0'); c.restore()
def stapel(c,x,y,w,n): [pb(c,x+((k*37)%7-3)*w*.008,y-k*w*.17,w) for k in range(n)]
def rad(c,x,y,r): ell(c,x,y,r,r,'1A1E26'); ell(c,x,y,r*.5,r*.5,'D5DAE0'); a=Z.t*V[0]/60; line(c,[(x-math.cos(a)*r*.4,y-math.sin(a)*r*.4),(x+math.cos(a)*r*.4,y+math.sin(a)*r*.4)],r*.14,'6A7078')
V=[0]
def moped(c,x,y,s,n=3):
    c.save(); c.translate(x,y); c.scale(s,s); fl(c,-10,-20,1.0,'mil',1); rad(c,-130,0,52); rad(c,140,0,52); box(c,-170,-110,190,76,RO,30); poly(c,RO,(0,-50),(110,-50),(130,-20),(-20,-20)); line(c,[(140,0),(100,-190)],18,'5A6270'); line(c,[(74,-196),(118,-186)],16,DKH); ell(c,122,-150,20,20,'FFF0B0'); box(c,-200,-225,150,112,'C22A32',10); pz(c,-125,-168,36); c.restore()
def schwan(c,x,y,s,rider=True,n=5,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if rider: fl(c,-10,40,1.15,'mil',1)
    ell(c,0,10,230,92,'DCE6F0'); ell(c,-4,0,226,86,'FFFFFF'); poly(c,'FFFFFF',(-180,-20),(-290,-120),(-130,-60)); rgb(c,'FFFFFF'); c.set_line_width(54); c.set_line_cap(1); c.move_to(180,0); c.curve_to(300,-60,130,-200,196,-290); c.stroke(); ell(c,214,-306,50,42,'FFFFFF'); poly(c,'F0803C',(252,-322),(330,-296),(250,-284)); ell(c,226,-314,8,9,DKH); line(c,[(244,-330),(256,-300)],8,DKH); ell(c,-40,10,120,46,'E8EEF6'); stapel(c,-145,-70,110,n); c.restore()
def jac(c,x,y,s,brack=True,rot=0,mood=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); line(c,[(40,-250),(40,-640)],14,'8A929E'); poly(c,'C23AA0',(40,-640),(150+wob(2,10),-600),(40,-560)); box(c,-190,-260,330,150,'F4F7FA',24); [box(c,-165+k*100,-225,80,62,'2A4A7A',12) for k in range(3)]
    if brack: fl(c,230,-95,1.0,'brack',mood)
    poly(c,'FFFFFF',(-360,-115),(430,-115),(300,70),(-300,70)); poly(c,'1E2F5E',(-330,10),(345,10),(300,70),(-300,70)); line(c,[(-355,-100),(425,-100)],10,GE); c.restore()
def sky(c,y=1000,o=0): lin(c,0,0,0,y,(0,'3FA8EC',1),(1,'D8F2FF',1)); c.rectangle(0,0,W,y); c.fill(); ell(c,860,330,70,70,'FFE87A'); [ell(c,(X+a*50+Z.t*26)%1300-60,Y+abs(a)*12,62,36,'FFFFFF',.9) for X,Y in((240,330),(620,500)) for a in(-1,0,1)]
def huegel(c,y): [ell(c,k*210-40-(Z.t*V[0]*.15)%210,y+20,170,120,'5FB05A') for k in range(8)]; [ell(c,k*260+60-(Z.t*V[0]*.15)%260,y+30,120,80,'4A9A4E') for k in range(7)]
def wasser(c,y,col='2FA0DC',h=1400):
    lin(c,0,y,0,y+800,(0,col,1),(1,'14508A',1)); c.rectangle(0,y,W,h); c.fill()
    for j in range(8):
        for k in range(-1,6): X=k*240+(j%2)*120+(Z.t*(30+V[0]*.4)*-1)%240; Y=y+36+j*72+wob(.6,5,j+k); line(c,[(X,Y),(X+30,Y-12),(X+64,Y)],8,'FFFFFF',.45)
def fluss(col='2FA0DC',y=880): s,c=base('3FA8EC','14508A'); sky(c,y); huegel(c,y); wasser(c,y,col); return s,c
def pizzeria(c,x,y,s,t=True):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-170,-330,340,330,'F0C88A'); poly(c,'B8402E',(-200,-325),(200,-325),(130,-430),(-130,-430)); [box(c,X,-290,80,70,'7ABCE0',6) for X in(-130,50)]; [poly(c,RO if k%2 else 'FFFFFF',(-170+k*49,-195),(-121+k*49,-195),(-121+k*49,-150),(-170+k*49,-150)) for k in range(7)]; box(c,-40,-140,80,140,'6B3E26',6); [box(c,X,-125,80,70,'FFE8A0',6) for X in(-145,65)]; pz(c,0,-375,40,Z.t*.5); c.restore()
def markt(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-40,-420,110,420,'E8DCC8'); poly(c,'3E6A8A',(-55,-420),(85,-420),(15,-560)); ell(c,15,-350,32,32,'FFFFFF'); line(c,[(15,-350),(15,-374)],5,DKH); line(c,[(15,-350),(-4,-362)],5,DKH); box(c,70,-240,150,240,'E0A0A0'); poly(c,'A84A3E',(60,-240),(230,-240),(145,-320)); box(c,-190,-200,150,200,'A8C8E0'); poly(c,'A84A3E',(-200,-200),(-30,-200),(-115,-280)); [ell(c,-150+k*70,-215-abs(k-2.5)*6+30,13,13,[RO,GE,'4FA84A'][k%3]) for k in range(6)]; c.restore()
def leute_(c,x,y,s,n,j=0): 
    for k in range(n): w=('v1','bk','v2','v3')[k%4]; fl(c,x+k*78*s,y-(abs(wob(1.5,j,k*1.3)) if j else 0),s,w,(1 if k%2 else -1) if j else 0)
def quer(c,leer=0):
    """Seitenblick: links Pizzeria, rechts Markt, dazwischen der Fluss"""
    sky(c,1000); huegel(c,960)
    if leer: poly(c,MUD,(200,1040),(880,1040),(820,1260),(260,1260)); box(c,0,1250,W,800,'6B4A30'); ell(c,540,1252,170,14,'5FB0DC')
    else: wasser(c,1060)
    poly(c,'6FBF5A',(0,960),(250,960),(300,1300),(330,H),(0,H)); poly(c,'6FBF5A',(W,960),(830,960),(780,1300),(750,H),(W,H)); pizzeria(c,120,965,.78); markt(c,950,965,.78)
def bett(c,y=880):
    sky(c,y); huegel(c,y); lin(c,0,y,0,H,(0,'A87C54',1),(1,'5A3C26',1)); c.rectangle(0,y,W,H); c.fill(); r=R(4); [ell(c,r.uniform(0,W),y+30+r.uniform(0,480),r.uniform(20,60),r.uniform(8,18),'7A5638') for _ in range(40)]; [ell(c,X,Y,q,q*.16,'6FC0E8') for X,Y,q in((250,1010,150),(800,1130,190),(300,1290,210))]; [line(c,[(X-20,Y),(X+14,Y-12),(X+40,Y)],6,'FFFFFF',.6) for X,Y in((250,1008),(800,1128))]
# ---------- TEIL 1
def bruecke_(frei):
    s,c=fluss(); V[0]=500 if frei else 200; poly(c,'8A929E',(0,880),(W,880),(W,960),(0,960)); [box(c,X,960,90,420,'7A828E') for X in(150,800)]; [box(c,k*120,800,14,90,'5A6270') for k in range(10)]; box(c,0,796,W,16,'5A6270')
    mx=270+(0 if not frei else wob(.25,60)) - (0 if frei else 330*(1-kl(0,.9))); V[0]=500 if frei or Z.t<.9 else 0; moped(c,mx,1130 if 0 else 880-10,1.05); box(c,700,640,46,240,'D5DAE0'); a=-.02-1.2*(kl(.1,.7) if frei else (1-kl(.5,1.1)))
    c.save(); c.translate(722,690); c.rotate(-a if 0 else (-a)); [box(c,-90*(k+1),-16,90,32,RO if k%2 else 'FFFFFF') for k in range(5)] if not frei else [box(c,-90*(k+1),-16,90,32,'4FC84A' if k%2 else 'FFFFFF') for k in range(5)]; c.restore()
    box(c,770,500,280,180,'FFFFFF',18); box(c,780,510,260,160,'2E9A4A' if frei else RO,14); box(c,900,680,20,200,'D5DAE0'); return tx(s,T(910,590,'0 €' if frei else '50 €',96))
bruecke=lambda:bruecke_(0)
def bruecke_frei(): 
    im=bruecke_(1).copy(); cv2.rectangle(im,(60,320),(1020,480),(20,23,31),-1); return text(im,[T(540,400,'FREI. FÜR IMMER.',100,(198,255,61))])
brack_h=P('brack','h','2E8AA8'); ich_wette=P('mil','h','8E4AA8'); mama_idee=P('mama','h','E8A23C',look=1); nass_=0; ich_o=P('mil','o','3A4FA0'); wanda_h=P('wanda','h','3EA88A')
def hotel():
    s,c=base('3FA8EC','6FBF5A'); sky(c,1150); box(c,0,1140,W,900,'6FBF5A'); pizzeria(c,540,1290,1.25); y=-620*(1-kl(.1,.7,LN)**2)+wob(.8,10); c.translate(0,y-60); line(c,[(540,-600),(540,300)],12,'5A6270'); box(c,250,360,580,520,'DDE4EE',12); [box(c,285+k%5*108,480+k//5*92,76,58,'5A7FB8',6) for k in range(20)]; box(c,250,360,580,90,'1E2F5E',12); return tx(s,T(540,405+y-60,'HOTEL BRACK',66,(246,196,69)))
def mama_stift():
    s,c=por('mama','s','C8503A'); box(c,0,1230,W,800,'7A4A2E'); paper(c,300,1120,480,200,-.04,lines=4); x=wob(1.6,14); arm(c,'mama',980,1560,800+x,1130,110); line(c,[(770+x,1060),(700+x,1180)],22,'1E4FA8'); return out(s)
def plan():
    s,c=base('8ED070','5FA850'); c.save(); c.move_to(430,200); c.curve_to(520,600,380,900,500,1400); c.line_to(480,H); c.line_to(740,H); c.line_to(700,1400); c.curve_to(590,900,720,600,640,200); c.close_path(); rgb(c,'2FA0DC'); c.fill(); c.restore(); [line(c,[(540+(j%2)*50,330+j*110+(Z.t*60)%110),(565+(j%2)*50,345+j*110+(Z.t*60)%110)],8,'FFFFFF',.6) for j in range(10)]
    pizzeria(c,200,1060,.95); markt(c,880,1060,.85); box(c,330,1210,440,70,'8A929E'); q=kl(.5,.8,back); [line(c,[(550-e*90*q,1155),(550+e*90*q,1335)],30,RO) for e in(-1,1)]; u=(Z.t*.5)%1; [pb(c,330+((u+k/3)%1)*430,920-math.sin(((u+k/3)%1)*pi)*150,110,.1) for k in range(3)]
    return tx(s,T(540,400,'100 PIZZEN',130,DK),T(540,520,'BIS 20 UHR',90,(190,30,40)),T(200,1115,'WIR',56,DK),T(880,1115,'MARKT',56,DK))
def waage():
    s,c=base('5A4AA8','2A1E5A'); glow(c,540,700,800,'FFF0B0',.45); a=wob(.45,.16); box(c,520,520,40,720,'D5A83A',10); box(c,380,1220,320,50,'D5A83A',14); c.save(); c.translate(540,540); c.rotate(a); box(c,-340,-14,680,28,'F0C04A',12); c.restore()
    for q in(-1,1): x=540+q*330*math.cos(a); y=540+q*330*math.sin(a); line(c,[(x,y),(x-130,y+360)],7,'F0C04A'); line(c,[(x,y),(x+130,y+360)],7,'F0C04A'); ell(c,x,y+370,160,34,'F0C04A'); (pizzeria(c,x,y+362,.55) if q>0 else (box(c,x-125,y+285,250,34,'8A929E',6),[box(c,x+k-14,y+310,28,54,'7A828E') for k in(-85,85)]))
    return tx(s,T(210,1130,'GEWONNEN:',46,(198,255,61)),T(210,1190,'Brücke frei',46),T(870,1130,'VERLOREN:',46,(255,110,90)),T(870,1190,'Pizzeria weg',46))
def karton():
    s,c=base('D9722B','7A2A2E'); c.save(); c.translate(540,790); c.rotate(-.05); box(c,-380,-360,760,760,'000000',20,.3); box(c,-395,-380,760,760,'FBF5E6',20); rgb(c,RO); c.set_line_width(16); rr(c,-365,-350,700,700,16); c.stroke(); c.translate(-15,-170); pz(c,0,0,130); c.restore()
    p=[(300+k*9,1000+math.sin(k*.9)*42*(1-k/70)-k*.6) for k in range(52)]; n=max(2,int(52*kl(.3,1.7,LN))); line(c,p[:n],13,'1E3EA8'); x,y=p[n-1]; line(c,[(x,y),(x+60,y-130)],26,DKH); ell(c,x+90,y-120,62,52,WHO['brack']['skin']); line(c,[(x+120,y-100),(1250,y+120)],120,WHO['brack']['top']); return tx(s,T(520,870,'WETTE: 100 PIZZEN',62,DK),T(470,1100,'Armin Brack',42,(120,120,130)))
def boot(c,x,y,col): poly(c,col,(x-120,y-40),(x+120,y-40),(x+80,y+30),(x-80,y+30)); box(c,x-128,y-52,256,18,'FFFFFF',8); box(c,x-20,y-74,60,26,'7A4A2E',6)
def boote():
    V[0]=0; s,c=fluss(); d=Z.t*110; jac(c,760+d*.8,900,.55,mood=1); line(c,[(560+d*.8,900),(150+d*.8,1230)],6,'FBF5E6'); [boot(c,560-k*130+d*.8,960+k*90+wob(.7,8,k),q) for k,q in enumerate((RO,'4FA84A',GE,'8E4AA8'))]; return out(s)
def schwan_ufer():
    V[0]=0; s,c=fluss(); poly(c,'6FBF5A',(0,1180),(W,1290),(W,H),(0,H)); box(c,30,1130,500,40,'8A5432',6); [box(c,X,1150,30,150,'6B3E26') for X in(80,440)]; glow(c,600,800,600,'FFFFFF',.35); schwan(c,500,1010+wob(.6,12),1.45,False,0,wob(.5,.04)); return out(s)
def wanda():
    s,c=por('wanda','n','3E8FB8'); y=150*(1-kl(0,.5)); arm(c,'wanda',1000,1500,880,1090+y,110); box(c,690,780+y,250,290,'F0702C',50); box(c,770,760+y,90,150,'3E8FB8',30); [box(c,690,Y+y,250,20,DKH) for Y in(900,1000)]; box(c,690,950+y,250,24,'FFFFFF'); [box(c,790,Y-8+y,50,36,'D5DAE0',6) for Y in(900,1000)]; return out(s)
def schwan_f():
    V[0]=420; s,c=fluss(); markt(c,1000-Z.t*12,880,.5); schwan(c,480+Z.t*25,1080+wob(1.2,14),1.25,True,6,wob(1.2,.05)); [ell(c,150-k*55-Z.t*8%40,1150+wob(3,10,k),44-k*6,24,'FFFFFF',.8) for k in range(3)]; return out(s)
def jacht():
    V[0]=900; s,c=fluss(y=800); z_=.6+.75*kl(0,2.6,LN); jac(c,430+Z.t*50,1130+wob(2,10),z_,mood=1,rot=-.07+wob(2,.02)); [ell(c,430+Z.t*50+340*z_+k*34,1160-k*22+wob(5,14,k),60,34,'FFFFFF',.85) for k in range(-3,4)]; [line(c,[(0,960+k*90),(220,960+k*90)],10,'FFFFFF',.6) for k in range(4)]; return out(s)
def wand(c,x,h):
    rgb(c,'1E78BE'); c.move_to(x-900,H); c.line_to(x-900,1250-h); c.curve_to(x-400,1200-h*1.2,x+60,1150-h*1.3,x+230,1240-h*.55); c.curve_to(x+90,1230-h*.75,x+30,1260-h*.2,x+190,1330); c.line_to(x+190,H); c.fill(); [line(c,[(x+230-k*52,1236-h*.55-math.sin(k*.36)*h*.33),(x+200-k*52,1210-h*.55-math.sin(k*.36)*h*.33)],46,'FFFFFF',.9) for k in range(8)]; [line(c,[(x-60-k*100,1300-h*.5),(x-20-k*100,1350-h*.1)],12,'7AC8F0',.7) for k in range(5)]
def welle(): V[0]=0; s,c=fluss(); schwan(c,760,1180+wob(1.5,10),.95,True,6,-.12); wand(c,60+Z.t*85,260+kl(0,2,LN)*420); return out(s)
# ---------- TEIL 2
def platsch():
    V[0]=0; s,c=fluss(); wand(c,350,440); schwan(c,640,1100-120*math.sin(min(1,Z.t/1.4)*pi),1.1,True,0,-.3-.35*math.sin(min(1,Z.t/1.2)*pi)); r=R(9)
    for k in range(13):
        u=min(1.25,Z.t/1.5+.25); a=r.uniform(-1.3,1.3); X=560+a*u*420; Y=1050-math.sin(u*2.4)*r.uniform(300,560)
        (pz(c,X,Y,62,Z.t*4+k) if k%2 else pb(c,X,Y,150,Z.t*3+k))
    [ell(c,r.uniform(200,1000),r.uniform(700,1150)-60*Z.t,r.uniform(8,20),r.uniform(8,20),'FFFFFF',.9) for _ in range(40)]; return out(s)
def schwan_sinkt():
    V[0]=0; s,c=fluss(); schwan(c,500,1120+150*kl(0,3,LN),1.35,False,0,-.28); lin(c,0,1130,0,1900,(0,'2A94D0',1),(1,'14508A',1)); c.rectangle(0,1130,W,900); c.fill(); [line(c,[(500-q,1135),(500+q,1135)],8,'FFFFFF',.6) for q in(300+wob(.8,20),)]; [ell(c,420+k*45,1120-((Z.t*130+k*70)%260),12+k%3*6,12+k%3*6,'FFFFFF',.7) for k in range(5)]; [pz(c,X,Y+wob(.7,9,X),54,.3) for X,Y in((160,1210),(880,1190),(760,1300))]; fl_=0; return out(s)
def brack_glas():
    s,c=por('brack','h','2FA0DC'); box(c,0,1290,W,40,GE); [box(c,k*180+40,1290,22,300,'D5DAE0') for k in range(6)]; y=180*(1-kl(0,.5,back))+wob(.9,8); arm(c,'brack',1010,1500,880,1000+y,115); poly(c,'D8F2FF',(810,660+y),(960,660+y),(905,850+y),(865,850+y)); poly(c,'F6C445',(822,710+y),(948,710+y),(905,850+y),(865,850+y)); line(c,[(885,850+y),(885,950+y)],12,'D8F2FF'); [ell(c,860+k*22,820+y-(Z.t*70+k*30)%90,6,6,'FFFFFF') for k in range(3)]; return out(s)
def nass():
    s,c=por('mil','s','3A6A9A','BFE6FF',y=780,s=1.5); [ell(c,X,(Y+Z.t*420)%760+560,8,16,'9AD8FF') for X,Y in((380,0),(450,300),(560,120),(640,420),(700,220),(330,500),(760,620))]; pz(c,800,620,80,.4+wob(1,.06)); return out(s)
def wanda_geht():
    V[0]=0; s,c=base('3FA8EC','6FBF5A'); sky(c,900); huegel(c,900); wasser(c,920,h=200); box(c,0,1080,W,1000,'7AC860'); poly(c,'D8B888',(420,1900),(820,1900),(930,1080),(860,1080)); z_=2.6-1.1*kl(.2,4.5,LN); x=560+250*kl(.2,4.5,LN); y=1380-190*kl(.2,4.5,LN)-abs(wob(1.3,12))
    c.save(); c.translate(x,y); c.scale(z_,z_); [box(c,q-15,-90+max(0,wob(1.3,16,q)),30,90,'2E8A4A',8) for q in(-18,18)]; rr(c,-50,-250,100,170,30); rgb(c,'F2C230'); c.fill(); line(c,[(-46,-225),(-62,-140)],22,'F2C230'); line(c,[(46,-225),(62,-140)],22,'F2C230'); ell(c,0,-275,28,32,'C9CED6'); key(c,70,-90,.28,.3); c.restore(); return out(s)
def leine():
    s,c=base('3FA8EC','F0C88A'); sky(c,1400); pizzeria(c,60,1500,1.9); line(c,[(0,520),(540,600),(W,500)],9,'FBF5E6'); [(box(c,X-90,Y,180,230+wob(.8,14,X),q,10),box(c,X-60,Y-16,14,40,'8A5432'),box(c,X+46,Y-16,14,40,'8A5432')) for X,Y,q in((420,580,RO),(680,585,'FFFFFF'),(930,535,'2E9A7A'))]; bust(c,560,1060,1.0,'mama','o',1); return out(s)
def draht(c,x): return 655+ (x-120)*.16+40*math.sin((x-120)/830*pi)   # Hoehe des Seils
def seil_(c,e=1): p=[(x,draht(c,x)) for x in np.arange(120,120+(830)*e+1,20)]; line(c,p,10,'FBF5E6')
def haken(c,x,w=120,r=0): y=draht(c,x); ell(c,x,y,12,12,DKH); line(c,[(x,y),(x-w*.4,y+60)],5,DKH); line(c,[(x,y),(x+w*.4,y+60)],5,DKH); pb(c,x,y+70,w,r)
def qb(leer=0): V[0]=0; s,c=base('3FA8EC','14508A'); quer(c,leer); box(c,112,640,16,70,'7A4A2E'); box(c,942,760,16,206,'7A4A2E'); return s,c
def seil():
    s,c=qb(); e=max(.03,kl(.2,1.8)); seil_(c,e); x=120+830*e; ell(c,x,draht(c,x),22,22,GE); fl(c,170,960,.6,'mil',1); return out(s)
def pizza_seil():
    s,c=qb(); seil_(c); leute_(c,790,970,.55,4,6); x=140+770*LN(Z.t/1.5)**1.4; haken(c,x,130,wob(2,.15)); [line(c,[(x-90-k*40,draht(c,x)+50+k*18),(x-160-k*40,draht(c,x)+44+k*18)],7,'FFFFFF',.8) for k in range(3)]; return out(s)
def jub(): 
    V[0]=0; s,c=base('3FA8EC','C9B89A'); sky(c,1000); markt(c,300,1010,1.1); markt(c,850,1010,.9); box(c,0,1000,W,1000,'D8C49A'); r=R(5); leute_(c,90,1180,1.35,9,40); leute_(c,150,1340,1.6,7,50); [box(c,(r.uniform(0,W)+wob(.5,30,k)),(r.uniform(0,1100)+Z.t*260)%1100+240,18,26,[RO,GE,'4FA84A','2FA0DC','FFFFFF'][k%5],3) for k in range(50)]; return s,c
def jubel(): s,c=jub(); pb(c,540,700-60*kl(0,.4,back)+wob(1.5,12),340,wob(1,.05)); return out(s)
def jubel100(): s,c=jub(); box(c,90,400,900,200,DKH,40); pb(c,540,740+wob(1.5,12),400,wob(1,.05)); return tx(s,T(540,500,'100 / 100',170+int(20*kl(0,.3,back)),(198,255,61)))
def klemmt():
    s,c=qb(); seil_(c); leute_(c,790,970,.55,4); [haken(c,X,120,wob(3,.12,X)) for X in(540,440,340)]; y=draht(c,540); [line(c,[(540+math.cos(a)*40,y+math.sin(a)*40),(540+math.cos(a)*(70+wob(3,12)),y+math.sin(a)*(70+wob(3,12)))],9,RO) for a in(-2.4,-1.9,-1.2,-.7)]; return out(s)
def haengt(c,x,y,s,who='mil',r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); w=WHO[who]; h=wob(1.1,18); line(c,[(-30,110),(-40-h,0)],24,w['top']); line(c,[(30,110),(40-h,0)],24,w['top']); [ell(c,q-h,-2,14,15,w['skin']) for q in(-40,40)]; line(c,[(-14,215),(-24+h,320)],28,'1B2233'); line(c,[(14,215),(30+h*.5,315)],28,'1B2233'); box(c,-40,95,80,130,w['top'],20); ell(c,0,66,32,38,w['skin']); c.save(); c.translate(0,64); c.scale(.32,.32); cap(c,0,0,1); c.restore(); [ell(c,q,64,6,7,'FFFFFF') or ell(c,q,65,3,4,DKH) for q in(-11,11)]; ell(c,0,85,7,9,'5A1F1C'); c.restore()
def klettern():
    V[0]=0; s,c=fluss(y=760); markt(c,930,760,.45); wasser(c,760); line(c,[(0,500),(W,540)],14,'FBF5E6'); haken_=lambda X:(line(c,[(X,530),(X-50,620)],6,DKH),line(c,[(X,530),(X+50,620)],6,DKH),pb(c,X,635,220,wob(1,.06))); haken_(900); haengt(c,330+kl(0,4,LN)*200,515,1.9); ell(c,400+kl(0,4,LN)*200,1290,150,24,'0E3A6A',.5); return out(s)
def mast():
    V[0]=700; s,c=fluss(y=900); line(c,[(0,470),(W,500)],12,'FBF5E6'); haengt(c,830,495,1.15); x=-60+Z.t*130; jac(c,x,1190+wob(2,8),1.1,mood=1,rot=-.03); [ell(c,x+430+k*30,1230-k*16+wob(5,10,k),50,28,'FFFFFF',.85) for k in range(-3,3)]; return out(s)
def mama_schrei(): s,c=por('mama','o','C8402E',look=1); [arm(c,'mama',540+q*430,1500,540+q*330,860+wob(3,18,q),110) for q in(-1,1)]; return out(s)
def fallen():
    V[0]=0; s,c=base('3FA8EC','14508A'); sky(c,1400); q=kl(0,1.6,LN); wasser(c,1400-260*q); [line(c,[(X,(Y-Z.t*900)%1400+200),(X,(Y-Z.t*900)%1400+360)],9,'FFFFFF',.7) for X,Y in((120,0),(260,500),(820,200),(960,900),(700,1100),(400,800))]; p=[(200+k*40,330+math.sin(k*.9+Z.t*9)*40+k*6) for k in range(10)]; line(c,p,14,'FBF5E6'); haengt(c,540,620+60*q,2.0,r=Z.t*.9); pb(c,850,560+Z.t*120,200,Z.t*4); pz(c,200,800+Z.t*80,80,Z.t*5); return out(s)
# ---------- TEIL 3
def fluss_weg():
    V[0]=0; s,c=base('3FA8EC','5A3C26'); bett(c,800); u=LN(Z.t/.55)**2; y=560+560*u
    if u<1: haengt(c,540,y-200,1.7,r=.4)
    else:
        fl(c,540,1310,2.2,'mil',-1); ell(c,540,1310,190,34,'6FC0E8'); [ell(c,540+math.cos(a)*(150+330*LN(Z.t-.5)),1230+math.sin(a)*(90+260*LN(Z.t-.5))+500*max(0,Z.t-.6)**2,24,20,'6B4A30') for a in np.arange(3.2,6.3,.3) if Z.t<1.7]
    fish=(230,1120+wob(3,16)); ell(c,*fish,60,26,'F0803C'); poly(c,'F0803C',(180,fish[1]),(130,fish[1]-30),(130,fish[1]+30)); ell(c,262,fish[1]-6,6,7,DKH); return out(s)
def knie():
    V[0]=0; s,c=base('3FA8EC','5A3C26'); bett(c,800); [ (rgb(c,'3A4250'),c.set_line_width(12),c.arc(X,1030,62,0,2*pi),c.stroke()) for X in(130,290)]; line(c,[(130,1030),(200,950),(270,950),(290,1030)],12,'3A4250'); fl(c,620,1330,2.5,'mil',1 if Z.t%1<.5 else -1); w_=230-70*kl(0,2,LN); ell(c,620,1290,w_*1.3,44,'5FB0DC'); ell(c,620,1284,w_,28,'8AD0F0'); return out(s)
def jacht_fest():
    V[0]=0; s,c=base('3FA8EC','5A3C26'); bett(c,860); r=.2*kl(.1,.6,back)+(wob(7,.012) if Z.t<1 else 0); jac(c,500,1120,1.12,True,r,-1); ell(c,480,1225,470,60,'7A5638'); ell(c,480,1240,430,40,'6B4A30'); return out(s)
def wanda_key():
    s,c=por('wanda','h','3EA88A'); y=260*(1-kl(0,.5,back)); arm(c,'wanda',1010,1500,880,930+y,115); key(c,890,690+y,1.05,wob(.9,.1)); return out(s)
def wehr():
    V[0]=0; s,c=base('3FA8EC','5A3C26'); sky(c,800); huegel(c,640); wasser(c,640,h=300); box(c,0,760,W,420,'9AA2AE'); [box(c,X,640,90,560,'7A828E',8) for X in(0,330,660,990)]; q=kl(0,1.5,LN); [box(c,X,740-160*(1-q),240,430,'B8743E',6) for X in(90,420,750)]; [[box(c,X,760+k*80-160*(1-q),240,10,'7A4A2E') for k in range(5)] for X in(90,420,750)]; h=420*(1-q); [box(c,X,1010+ (160*q),240,max(0,h-100),'5FC0F0') for X in(90,420,750)]; box(c,0,1180,W,800,MUD); [ell(c,X,1260,160*(1-.5*q),24,'6FC0E8') for X in(210,540,870)]; fl(c,540,650,1.1,'wanda',1); return out(s)
def moped_schlamm():
    V[0]=1400; s,c=base('3FA8EC','5A3C26'); bett(c,860); q=kl(.3,1.2); moped(c,470+wob(8,5),1180+60*q,1.5); ell(c,300,1262,190,60,'6B4A30'); ell(c,690,1268,190,56,'6B4A30'); [ell(c,270-((Z.t*500+k*53)%330),1180-math.sin(((Z.t*500+k*53)%330)/330*pi)*(160+k%3*60),20,16,'5A3C26') for k in range(9)]; return out(s)
def brack_tel():
    s,c=por('brack','a','C8402E'); arm(c,'brack',1000,1500,800,800,115); box(c,690+wob(6,4),610,74,230,DKH,20); return out(s)
def leute():
    V[0]=0; s,c=base('3FA8EC','6FBF5A'); sky(c,900); huegel(c,900); box(c,0,900,W,1100,'7AC860'); poly(c,'D8B888',(0,1180),(W,1100),(W,1300),(0,1390)); x=(Z.t*330)
    for k in range(3):
        X=60+k*250+x*.7; Y=1290-k*26-abs(wob(3,26,k)); c.save(); c.translate(X,Y); c.rotate(.14); w=1.5; ell(c,0,30,80,10,'000000',.25); [line(c,[(0,-135*w),(q*wob(3,60,k),-10)],36,'1B2233') for q in(-1,1)]; box(c,-52,-360,104,180,'2A2D33',24); [line(c,[(q*44,-330),(q*44+q*wob(3,50,k),-230)],30,'2A2D33') for q in(-1,1)]; ell(c,0,-410,36,42,'D9A27E'); box(c,-40,-456,80,34,DKH,14); [ell(c,q+8,-408,5,6,DKH) for q in(-12,12)]; c.restore()
    [line(c,[(20,980+k*90),(150,975+k*90)],9,'FFFFFF',.7) for k in range(3)]; return out(s)
def schuh(c,x,y,col,r=0): c.save(); c.translate(x,y); c.rotate(r); box(c,-80,0,190,64,col,30); box(c,-80,-50,90,90,col,20); box(c,-84,52,200,18,DKH,8); c.restore()
def schuhe():
    V[0]=0; s,c=base('A87C54','5A3C26'); box(c,0,0,W,700,'7AC860'); lin(c,0,700,0,1500,(0,'A87C54',1),(1,'6B4A30',1)); c.rectangle(0,700,W,1300); c.fill(); cols=[RO,'2A4A7A','8E4AA8','3A2A22']
    for k in range(4):
        x=170+k*250; st=LN((Z.t-k*.55)/.5); w=['mama','bk','v1','v2'][k]
        for q in(-45,45): y=1000+200*st if q<0 else 1000+200*LN((Z.t-k*.55-.3)/.5); line(c,[(x+q,-60),(x+q,y-60)],66,WHO[w]['skin']); box(c,x+q-46,-60,92,560,['2E9A7A','F4F7FA','C23A6A','3A4A6A'][k]); ell(c,x+q+14,y-16,56,28,WHO[w]['skin'])
        if st>0: u=LN((Z.t-k*.55)/.7); schuh(c,x+40*u,760-math.sin(u*pi)*260+u*20,cols[k],u*6.28*1)
    return out(s)
def kette_(n):
    V[0]=0; s,c=base('3FA8EC','5A3C26'); bett(c,800); pizzeria(c,70,860,.7); markt(c,1000,860,.6); W8=['mama','bk','v1','v2','v3','mil','v1','bk']
    Yk=lambda x:1010+150*math.sin(x/W*pi)
    for k in range(8): x=70+k*135; fl(c,x,Yk(x)+170+wob(1.4,6,k),1.05,W8[k],1)
    for k in range(7): x=((k*160+Z.t*n)%1120)-20; pb(c,x,Yk(x)-50-abs(math.sin(x/135*pi))*34,112)
    return s,c
kette=lambda:out(kette_(190)[0])
def kette2():
    V[0]=0; s,c=base('3FA8EC','5A3C26'); bett(c,800); leute_(c,60,1130,.8,16)
    for k,w in enumerate(('mama','mil','wanda')): fl(c,190+k*350,1340+wob(2,8,k),2.2,w,1)
    for k in range(5): x=((k*250+Z.t*520)%1300)-100; pb(c,x,900-abs(math.sin(x/350*pi))*90,230,wob(2,.1,k))
    return out(s)
def mond(c): lin(c,0,0,0,900,(0,'1A2250',1),(1,'5A4A8A',1)); c.rectangle(0,0,W,900); c.fill(); ell(c,820,390,80,80,'FFF4C8'); r=R(2); [ell(c,r.uniform(0,W),r.uniform(240,760),4,4,'FFFFFF',.5+.5*math.sin(Z.t*3+k)) for k in range(40)]
def jacht_nacht():
    V[0]=0; s,c=base('1A2250','2A1E1A'); mond(c); lin(c,0,860,0,H,(0,'5A4434',1),(1,'241812',1)); c.rectangle(0,860,W,H); c.fill(); glow(c,820,390,420,'FFF4C8',.5); jac(c,500,1130,1.15,True,.2,-1); ell(c,480,1240,470,58,'3A281C'); box(c,770,560,230,170,'FFFFFF',60); poly(c,'FFFFFF',(800,710),(870,710),(790,780)); pz(c,885+wob(.8,5),645,62,wob(.5,.3)); return out(s)
def bon():
    s,c=base('E8A23C','B8402E'); glow(c,540,700,800,'FFF0B0',.5); y=-700*(1-kl(0,.5)); c.translate(0,y); paper(c,210,330,660,960,-.02); k=Z.t>1.9 or not Z.t; line(c,[(280,1010),(800,1000)],6,'39435F'); it=[T(540,430+y,'PIZZERIA',84,(190,40,40)),T(270,610+y,'1 x Pizza',58,DK,'lm'),T(810,610+y,'8 €',70,DK,'rm'),T(270,750+y,'Lieferung in',46,DK,'lm'),T(270,815+y,'den Schlamm',46,DK,'lm')]
    if Z.t>2.2: it+=[T(810,785+y,'50 €',int(84+20*(1-kl(2.2,2.5))),(224,56,62),'rm'),T(540,1120+y,'58 €',150,(30,110,60))]
    return tx(s,*it)
