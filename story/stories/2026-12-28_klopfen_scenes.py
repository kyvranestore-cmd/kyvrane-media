from kit import *
WHO.update(ich=dict(skin='E3B08C',hair='3A2A22',top='F08A24'),vega=dict(skin='B87A55',hair='17120F',top='3557A8',long=1),lund=dict(skin='EBC4A6',hair='E9ECEF',top='E8EDF2',glass=1,old=1),falk=dict(skin='E6BC9C',hair='8A5A34',top='2A2140',tie='F6C445'),bauer=dict(skin='E0A98A',hair='9A7A55',top='3E7A46'))
OR='F08A24'; GN='3DBB5E'; RO='E0383E'; GE='F6C445'; ST='C9D3DE'
def tx(s,*it): return text(out(s),list(it))
def T(x,y,t,sz=60,col='white',an='mm'): return (x,y,t,sz,'Black',col,an)
def poly(c,h,*p,a=1): rgb(c,h,a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def box(c,x,y,w,h,col,r=0,a=1): rgb(c,col,a); (rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h)); c.fill()
_bust=bust
def bust(c,x,y,s,who,mood='n',look=0,tear=False):
    box(c,x-250*s,y+690*s,500*s,H,'0A0D16'); _bust(c,x,y,s,who,mood,look,tear)
    if who=='ich': box(c,x-104*s,y-108*s,208*s,44*s,'2B6CB0',18*s); box(c,x-60*s,y+240*s,120*s,60*s,'FFFFFF',8*s); line(c,[(x-34*s,y+270*s),(x+34*s,y+270*s)],12*s,'2B6CB0')
    if who=='vega': [ell(c,x+q*150*s,y+215*s,20*s,20*s,GE) for q in(-1,1)]
    if who=='bauer': ell(c,x,y-88*s,170*s,24*s,'C99A3E'); box(c,x-86*s,y-170*s,172*s,90*s,'DDB052',34*s)
# ---------- Gegenstaende ----------
def sterne(c,n=170,seed=3,y1=H):
    r=R(seed)
    for _ in range(n): q=r.uniform(1.5,5); ell(c,r.uniform(0,W),r.uniform(0,y1),q,q,'FFFFFF',r.uniform(.4,1))
def erde(c,x,y,r):
    glow(c,x,y,r*1.35,'6FC3FF',.7); c.save(); c.arc(x,y,r,0,2*pi); c.clip(); lin(c,x-r,y-r,x+r,y+r,(0,'4FB6F2',1),(1,'123E8C',1)); c.paint()
    for a,b,u,v in((-.45,-.35,.36,.22),(-.2,.05,.2,.3),(.4,-.2,.3,.25),(.35,.35,.2,.15),(-.6,.5,.2,.12)): ell(c,x+a*r,y+b*r,u*r,v*r,'4FAE5B')
    for a,b,u in((-.3,-.6,.4),(.2,.1,.45),(-.5,.25,.35),(.5,-.5,.25)): ell(c,x+a*r,y+b*r,u*r,.05*r,'FFFFFF',.75)
    c.restore()
def schr(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-18,-60,36,190,'AEB8C6'); poly(c,'AEB8C6',(-18,130),(18,130),(0,160))
    for k in range(6): line(c,[(-22,-20+k*26),(22,-32+k*26)],8,'6E7A8C')
    box(c,-54,-104,108,50,'DDE4EC',10); line(c,[(-24,-79),(24,-79)],10,'5C6878'); c.restore()
def zng(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-32,-60,64,440,RO,28); box(c,-32,-150,64,110,'8D99A8',8); poly(c,'8D99A8',(-32,-140),(-32,-250),(90,-250),(90,-205),(20,-195),(32,-140)); poly(c,'6E7A8C',(-60,-110),(100,-110),(100,-155),(40,-165),(-60,-150)); box(c,-50,-75,100,40,'5C6878',10); c.restore()
def rolle(c,x,y,s): ell(c,x,y+100*s,110*s,34*s,'DDE2EA'); box(c,x-110*s,y-90*s,220*s,190*s,'FFFFFF'); ell(c,x,y-90*s,110*s,34*s,'EEF1F6'); ell(c,x,y-90*s,42*s,14*s,'A8886A'); box(c,x+62*s,y-60*s,90*s,300*s,'F4F6FA')
def salat(c,x,y,s,tot=False):
    poly(c,'C8683A',(x-80*s,y),(x+80*s,y),(x+58*s,y+120*s),(x-58*s,y+120*s)); box(c,x-92*s,y-14*s,184*s,34*s,'DE7E4C',8)
    for a in(-1.1,-.6,-.1,.4,.9):
        c.save(); c.translate(x,y-10*s); c.rotate(a*(1.75 if tot else 1)); ell(c,0,-85*s,34*s,82*s,'5CC46A' if a>-.2 else '49AE58'); line(c,[(0,-10*s),(0,-140*s)],5*s,'A9E8A6'); c.restore()
def kabine(top='DCE9F2',bot='8FB0C8',pan='C3D6E3',rot=False):
    if rot: top,bot,pan='F07A7A','8E1F30','D95560'
    s,c=base(top,bot)
    for k in range(3):
        for j in range(4): box(c,30+k*350,250+j*280,320,255,pan,34); [ell(c,30+k*350+a,250+j*280+b,7,7,'000000',.22) for a in(28,292) for b in(28,227)]
    box(c,0,1360,W,560,'5E7488' if not rot else '4A1420'); box(c,0,1360,W,24,'FFFFFF',a=.5); [box(c,0,226+k*0,W,18,OR) for k in(0,)]; return s,c
def P1(who,mood,top,bot,g,f=None,look=0,s=1.7,x=540,y=740):
    S,c=base(top,bot); [poly(c,'FFFFFF',(540,740),(540+1500*math.cos(a),740+1500*math.sin(a)),(540+1500*math.cos(a+.13),740+1500*math.sin(a+.13)),a=.07) for a in np.arange(0,6.28,.42)]; glow(c,540,640,820,g,.4); bust(c,x,y,s,who,mood,look); f and f(c); return out(S)
ich_h=lambda:P1('ich','h','3FB8C9','12536B','CFFBFF'); ich_n=lambda:P1('ich','n','5B8FE0','1E3A78','CFE2FF',look=1); ich_o=lambda:P1('ich','o','9A6BD0','3E2266','E8CFFF'); ich_a=lambda:P1('ich','a','F2A93B','A03A1E','FFE9A0',s=2.0)
vega_a=lambda:P1('vega','a','F2705A','7A1F3E','FFD0A0'); vega_n=lambda:P1('vega','n','4F9BC4','1C3A6E','CFEAFF',look=-1); vega_h=lambda:P1('vega','h','F6C445','B8621E','FFF6D0')
lund_n=lambda:P1('lund','n','6CC4A0','1F5A54','E0FFF0'); lund_o=lambda:P1('lund','o','E88A6A','6E2A4A','FFE0C0',s=1.85); lund_s=lambda:P1('lund','s','6E86B8','28345E','CFDDFF')
bauer_n=lambda:P1('bauer','h','8FD0F5','5AA04A','FFF6C0'); bauer_o=lambda:P1('bauer','o','8FD0F5','5AA04A','FFF6C0',s=1.95)
def _salat(m,tot):
    s,c=kabine('CFF0D8','6FB48A','AEDDBD'); bust(c,390,740,1.35,'lund',m,1); box(c,620,1170,420,40,'8A6A4A',8); salat(c,740,1050,1.0,tot); salat(c,930,1050,.9,tot); glow(c,830,820,300,'F7A8FF',.35); return out(s)
lund_salat=lambda:_salat('h',False); lund_salat2=lambda:_salat('n',True)
def bild(m,k=1.0,top='3E4A78',bot='171C3A'):
    s,c=kabine(); box(c,90,430,900,860,'232A3C',50); c.save(); rr(c,130,470,820,780,24); c.clip(); lin(c,0,470,0,1250,(0,top,1),(1,bot,1)); c.paint(); glow(c,540,700,600,'8FB0FF',.4); _bust(c,540,790,1.35*k,'falk',m)
    for y in range(470,1250,12): box(c,130,y,820,3,'000000',a=.12)
    c.restore(); ell(c,180,520,14,14,RO); return tx(s,T(210,520,'ERDE',44,an='lm'))
falk_h=lambda:bild('h'); falk_n=lambda:bild('n'); falk_a=lambda:bild('a',1.1,'8A3048','2A1024'); falk_a2=lambda:bild('a',1.5,'A8303A','2A1024')
def halle(c):
    lin(c,0,0,0,1300,(0,'5B2A9A',1),(1,'C0398A',1)); c.rectangle(0,0,W,1300); c.fill(); box(c,0,1240,W,700,'2A1846'); box(c,0,1240,W,20,GE)
    for x,a in((120,'FFE27A'),(540,'FFFFFF'),(960,'7AE0FF')): c.save(); c.set_operator(cairo.OPERATOR_ADD); poly(c,a,(x-25,230),(x+25,230),(540+(x-540)*.1+230,1250),(540+(x-540)*.1-230,1250),a=.2); c.restore()
def koepfe(c,y,n=7):
    for k in range(n): x=k*W/(n-1); ell(c,x,y,62,72,'120A22'); box(c,x-95,y+55,190,500,'120A22',70)
def falk_o():
    s,c=base('5B2A9A','2A1846'); halle(c); bust(c,540,740,1.6,'falk','o'); line(c,[(650,800),(720,900)],16,'20242E'); ell(c,642,790,16,16,'20242E'); return out(s)
def buehne():
    s,c=base('5B2A9A','2A1846'); halle(c); box(c,200,440,680,300,'0B1030',20); c.save(); rr(c,200,440,680,300,20); c.clip(); sterne(c,300,4); erde(c,540,900,280); c.restore(); full(c,540,1270,1.7,'falk',1); koepfe(c,1340); return tx(s,T(540,490,'LIVE AUS DEM ALL',54,(255,220,90)))
def flucht():
    s,c=base('3A4A8A','1A2050'); box(c,0,1280,W,700,'39435F'); door(c,90,640,330,640,'B03A48'); box(c,130,560,250,60,GN,8); c.save(); c.translate(470,1290); c.rotate(.14); full(c,0,0,1.8,'falk',1); c.restore()
    for x in(760,930): full(c,x,1290,1.8,'tuer',-1 if x<800 else 0); ell(c,x,1290-1.8*296,48,18,'2B5CC0'); box(c,x-36,1290-1.8*318,72,34,'2B5CC0',8)
    glow(c,900,560,340,'3F8CFF',.8); glow(c,700,520,300,'FF4A4A',.6); return tx(s,T(255,590,'AUSGANG',42))
def zelle():
    s,c=base('B8C4D0','6E7F92'); [line(c,[(0,y),(W,y)],3,'000000',.12) for y in range(260,1300,90)]; box(c,0,1290,W,640,'5C6878'); box(c,610,440,330,300,'8FD8FF',6); glow(c,860,520,160,'FFF6B0',.9); [line(c,[(x,430),(x,750)],20,'39435F') for x in(660,775,890)]; box(c,80,1090,560,60,'8A6A4A',10); bust(c,350,760,1.15,'falk','s',1); box(c,60,1190,600,900,'4B5A78',20); return out(s)
# ---------- Weltall ----------
def station_(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    for q in(-1,1):
        box(c,q*330-150,-85,300,170,'2B5CC0',8); [line(c,[(q*330-150+k*50,-85),(q*330-150+k*50,85)],5,'9AC4FF') for k in range(7)]; line(c,[(q*330-150,0),(q*330+150,0)],5,'9AC4FF')
    line(c,[(-200,0),(200,0)],26,'8D99A8'); lin(c,0,-230,0,230,(0,'FFFFFF',1),(1,'9FB0C2',1)); rr(c,-110,-250,220,500,90); c.fill(); box(c,-110,-130,220,34,OR); box(c,-110,110,220,34,OR)
    for k in(-60,0,60): ell(c,k,20,22,22,'FFE48A'); 
    c.restore()
def station():
    s,c=base('0F1C52','2A1A5E'); sterne(c); glow(c,800,500,500,'B05CFF',.35); erde(c,540,1720,720); station_(c,540,720,1.05,-.22); return out(s)
def bellen():
    s,c=base('0F1C52','3A1A6E'); sterne(c); glow(c,540,760,620,'FFB02E',.45); r=R(2)
    station_(c,250,1120,.55,.3); erde(c,1000,1700,500)
    for k in range(3): c.set_line_width(20-4*k); rgb(c,GE,1-.25*k); c.arc(270,900,190+k*95,-1.15,-.1); c.stroke()
    return tx(s,T(560,560,'WUFF!',250,(255,214,64)),T(700,1000,'WUFF!',130,(255,255,255)))
def _dreh(kr):
    s,c=base('14235E','3A1A6E'); sterne(c,90); rgb(c,ST); c.set_line_width(80); c.arc(540,800,330,0,2*pi); c.stroke(); rgb(c,OR); c.set_line_width(14); c.arc(540,800,290,0,2*pi); c.stroke(); [line(c,[(540,800),(540+290*math.cos(a),800+290*math.sin(a))],22,'8D99A8') for a in(0,pi*.5+(.6 if kr else 0),pi,1.5*pi)] ; ell(c,540,800,80,80,'FFFFFF')
    rgb(c,GE); c.set_line_width(20); c.arc(540,800,440,-2.3,-.7); c.stroke(); a=-.7; x,y=540+440*math.cos(a),800+440*math.sin(a); poly(c,GE,(x+38,y+48),(x+45,y-35),(x-50,y+22))
    if kr:
        schr(c,430,930,.55); [ell(c,430-k*k*2.2,1000+k*18,7,7,GE) for k in range(1,6)]; line(c,[(350,1075),(400,1125)],14,RO); line(c,[(400,1075),(350,1125)],14,RO); line(c,[(430,1010),(430,1075)],8,'FFFFFF',.6)
        return tx(s,T(540,1290,'SCHRAUBE LANDET DANEBEN',56,(255,214,64)))
    full(c,540,1105,.75,'ich'); return tx(s,T(540,1300,'DREHUNG = SCHWERKRAFT',58,(255,214,64)))
dreh=lambda:_dreh(False); dreh2=lambda:_dreh(True)
def rahmen(c,x,y,r,f):
    ell(c,x,y,r+60,r+60,'8D99A8'); ell(c,x,y,r+24,r+24,'5C6878'); [ell(c,x+(r+42)*math.cos(a),y+(r+42)*math.sin(a),13,13,'DDE4EC') for a in np.arange(0,6.2,pi/3)]; c.save(); c.arc(x,y,r,0,2*pi); c.clip(); f(c); c.restore()
def all_(c): rgb(c,'0B1240'); c.paint(); sterne(c,300,6)
def fenster():
    s,c=kabine(); rahmen(c,540,760,350,lambda c:(all_(c),erde(c,640,1000,300))); return out(s)
def fenster_ab():
    s,c=kabine('FFE0B0','C98A4A','F0C88A'); ell(c,540,700,330,330,'39435F'); [line(c,[(400+k*60,520),(380+k*90,900)],12,[RO,GN,GE,'3FA7F0','FFFFFF'][k]) for k in range(5)]
    c.save(); c.translate(500,900); c.rotate(-.12); box(c,-330,-260,660,520,'20242E',30); c.save(); c.rectangle(-300,-230,600,460); c.clip(); rgb(c,'0B1240'); c.paint(); [ell(c,x,y,4,4,'FFFFFF') for x,y in R(1).uniform(-300,300,(70,2))]; erde(c,90,150,210); c.restore(); c.restore()
    for q in(-1,1): line(c,[(500+q*330,1330),(500+q*330,900)],90,OR); ell(c,500+q*330,880,52,60,'E3B08C')
    return out(s)
def stecker():
    s,c=base('F6C445','D9622E'); glow(c,540,760,700,'FFF6D0',.6); box(c,90,560,330,420,'F4F6FA',40); ell(c,255,770,115,115,'D5DCE4'); [ell(c,255,770+q*46,17,17,'39435F') for q in(-1,1)]
    [box(c,480,770+q*46-13,90,26,'8D99A8',8) for q in(-1,1)]; box(c,560,670,200,200,'20242E',50); c.set_source_rgb(.12,.14,.18); c.set_line_width(44); c.move_to(750,770); c.curve_to(950,770,900,1100,1100,1150); c.stroke(); line(c,[(1000,1400),(760,960)],110,OR); ell(c,690,890,90,64,'E3B08C'); [line(c,[(620+k*48,880),(612+k*48,800)],38,'E3B08C') for k in range(4)]
    return tx(s,T(560,470,'NICHT ZIEHEN',90,(120,30,20)))
def erde_aus():
    s,c=kabine('AEB9CC','4A5674','8E9BB4'); rahmen(c,540,760,350,lambda c:(rgb(c,'05060C'),c.paint(),line(c,[(260,760),(820,760)],8,'FFFFFF'),glow(c,540,760,240,'BFE0FF',.7))); return tx(s,T(540,880,'KEIN SIGNAL',66,(150,165,190)))
# ---------- Schleuse ----------
def _tuer(c,x,y,r,red=False,off=False):
    ell(c,x,y,r+70,r+70,'5C6878'); ell(c,x,y,r,r,'E6ECF2'); ell(c,x,y,r*.84,r*.84,'C3CEDA'); [ell(c,x+(r+35)*math.cos(a),y+(r+35)*math.sin(a),15,15,'DDE4EC') for a in np.arange(0,6.2,pi/4)]
    rgb(c,OR); c.set_line_width(r*.11); c.arc(x,y,r*.5,0,2*pi); c.stroke(); [line(c,[(x-r*.5*math.cos(a),y-r*.5*math.sin(a)),(x+r*.5*math.cos(a),y+r*.5*math.sin(a))],r*.09,OR) for a in(.3,.3+pi/3,.3+2*pi/3)]; ell(c,x,y,r*.13,r*.13,'39435F')
def lampe(c,h): box(c,440,262,200,56,'20242E',28); [ell(c,490+k*50,290,18,18,h) for k in range(3)]; glow(c,540,290,260,h,.8)
def schleuse():
    s,c=kabine(); _tuer(c,540,790,330); lampe(c,GE); 
    for k in range(3): c.set_line_width(16); rgb(c,GE,1-.25*k); c.arc(540,790,430+k*45,-.5,.5); c.stroke(); c.arc(540,790,430+k*45,pi-.5,pi+.5); c.stroke()
    return tx(s,T(540,1290,'SCHLEUSE 1',64,(57,67,95)))
def schleuse_nah():
    s,c=kabine('FFD9A0','C9743A','F0B878'); _tuer(c,540,900,430); return tx(s,T(230,400,'TOCK',96,(160,40,30)),T(540,340,'TOCK',110,(160,40,30)),T(850,400,'TOCK',96,(160,40,30)))
def schleuse_rot(): s,c=kabine(rot=True); _tuer(c,540,790,330); lampe(c,'FF3A3A'); return tx(s,T(540,1290,'NICHT ÖFFNEN',80))
def hand_rad():
    s,c=base('DCE9F2','7F9FB8'); _tuer(c,540,760,620); line(c,[(1000,1500),(800,1080)],150,OR); ell(c,760,1000,120,100,'E3B08C'); [line(c,[(690+k*52,960),(670+k*52,850)],48,'E3B08C') for k in range(4)]; return out(s)
def ohr():
    s,c=kabine('BFE0F5','4F7FB0','9FC8E4'); _tuer(c,860,780,430); c.save(); c.translate(400,820); c.rotate(.18); bust(c,0,0,1.4,'ich','o',1); c.restore(); return out(s)
def tuer_auf():
    s,c=kabine('AEB9CC','4A5674','8E9BB4'); ell(c,560,790,400,400,'5C6878'); ell(c,560,790,330,330,'060814'); glow(c,560,900,330,'2A4A8A',.7); ell(c,150,790,110,330,'E6ECF2'); ell(c,140,790,70,250,'C3CEDA'); rgb(c,OR); c.set_line_width(26); c.save(); c.translate(140,790); c.scale(.3,1); c.arc(0,0,150,0,2*pi); c.restore(); c.stroke(); lampe(c,GN)
    for k in range(4): line(c,[(330+k*120,1120),(280+k*140,1300)],24,'FFFFFF',.35)
    return out(s)
def augen():
    s,c=base('0A1030','05060F'); 
    for q in(-1,1): 
        ell(c,540+q*200,760,120,130,'FFF3B0'); glow(c,540+q*200,760,280,GE,.6); ell(c,540+q*185,775,72,88,'15110F'); ell(c,540+q*165,740,24,28,'FFFFFF')
        rgb(c,'D8CDB4'); c.move_to(540+q*150,560); c.curve_to(540+q*330,540,540+q*400,420,540+q*360,290); c.curve_to(540+q*480,440,540+q*400,640,540+q*230,640); c.close_path(); c.fill()
        ell(c,540+q*80,1130,36,48,'2A1A24'); glow(c,540+q*190,1260,230,'CFE2FF',.5)
    return out(s)
# ---------- Kuh / Bauernhof ----------
def kuhkopf(c,x,y,s,kau=False):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-1,1):
        rgb(c,'E8DCC0'); c.move_to(q*50,-170); c.curve_to(q*110,-180,q*150,-220,q*130,-290); c.curve_to(q*195,-230,q*160,-130,q*90,-120); c.close_path(); c.fill()
        c.save(); c.translate(q*165,-80); c.rotate(q*.35); ell(c,0,0,75,36,'3A2A26'); ell(c,0,4,48,20,'F0A8A8'); c.restore()
    rgb(c,'FFFFFF'); rr(c,-120,-180,240,360,100); c.fill(); c.save(); rr(c,-120,-180,240,360,100); c.clip(); ell(c,-90,-70,90,130,'3A2A26'); ell(c,110,-160,60,70,'3A2A26'); c.restore()
    ell(c,0,140,135,92,'F5B5B0'); [ell(c,q*52,125,18,24,'9A5A58') for q in(-1,1)]; line(c,[(-50,185),(0,196),(50,185)],9,'9A5A58')
    for q in(-1,1): ell(c,q*62,-50,30,34,'FFFFFF'); ell(c,q*58,-46,20,25,'15110F'); ell(c,q*52,-56,7,8,'FFFFFF')
    if kau: [ell(c,q,175-abs(q)*.2,40,22,'5CC46A') for q in(-60,0,60)]
    c.restore()
def kuhk(c,x,y,s,r=1):
    c.save(); c.translate(x,y); c.scale(s*r,s); [box(c,a,-20,34,150,'EDEDED') for a in(-170,-110,90,140)]; [box(c,a,115,34,22,'3A2A26') for a in(-170,-110,90,140)]; box(c,-200,-140,400,180,'FFFFFF',70); ell(c,-90,-80,70,48,'3A2A26'); ell(c,60,-40,60,45,'3A2A26'); line(c,[(-195,-90),(-240,20)],12,'EDEDED'); ell(c,-242,30,16,26,'3A2A26'); ell(c,60,45,46,24,'F5B5B0'); kuhkopf(c,235,-130,.55); c.restore()
def nacht(c,y=1000):
    lin(c,0,0,0,y,(0,'2A3FA0',1),(1,'E08AB0',1)); c.rectangle(0,0,W,y); c.fill(); sterne(c,60,8,600); ell(c,860,400,70,70,'FFF3C0'); glow(c,860,400,240,'FFF3C0',.5); box(c,0,y,W,H-y,'5E8A3E')
    for k in range(9): poly(c,'4A6E30',(k*150-60,y),(k*150-40,y),((k-4)*420+540,H),((k-4)*420+420,H))
def kuh(): s,c=base('2A3FA0','5E8A3E'); nacht(c); rgb(c,'5C6878'); c.set_line_width(90); c.arc(540,800,520,0,2*pi); c.stroke(); box(c,350,1000,380,900,'FFFFFF',140); kuhkopf(c,540,820,1.75); box(c,440,1230,200,30,RO); ell(c,540,1300,50,54,GE); return out(s)
def hund(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,60,80,110,'C98A4B'); ell(c,0,-80,72,66,'C98A4B'); [ell(c,q*68,-80,24,56,'7A4A24') for q in(-1,1)]; ell(c,0,-55,36,28,'F4E4CC'); ell(c,0,-68,14,10,'15110F'); [ell(c,q*28,-95,9,11,'15110F') for q in(-1,1)]; ell(c,0,-32,11,16,'E8707A'); [ell(c,q*42,160,30,16,'F4E4CC') for q in(-1,1)]; box(c,-50,-22,100,16,RO,8); c.restore()
def _bau(m):
    s,c=base('2A3FA0','5E8A3E'); nacht(c); glow(c,760,900,420,'FFF3B0',.8); bust(c,420,760,1.4,'bauer',m,1); box(c,690,960,170,70,'39435F',16); poly(c,'20242E',(860,940),(930,910),(930,1080),(860,1050)); glow(c,930,995,400,'FFFFFF',.8); hund(c,850,1190,.9); return out(s)
bauer_hund=lambda:_bau('n'); bauer_a=lambda:_bau('a')
def scheune():
    s,c=base('2A3FA0','5E8A3E'); nacht(c,1080); poly(c,'8E2A2A',(100,650),(540,430),(980,650),(980,1160),(100,1160)); poly(c,'5A1A1A',(60,670),(540,415),(1020,670),(1020,620),(540,365),(60,620)); box(c,250,700,580,460,'FFE2A0'); glow(c,540,900,420,'FFE2A0',.5); station_(c,540,935,.7); [line(c,[(250+q*580,700),(250+q*580+(1 if q else -1)*130,1190)],16,'F4E4CC') for q in(0,1)]
    for k in range(12): ell(c,70+k*88,1240+(k%3)*36,30,22,'C99A5A')
    return tx(s,T(540,590,'KARTOFFELN',64,(255,236,200)))
def autos():
    s,c=base('2A3FA0','5E8A3E'); nacht(c)
    for x,y,k in((310,1010,.9),(740,1130,1.15)): box(c,x-170*k,y-60*k,340*k,130*k,'20242E',30); box(c,x-120*k,y-140*k,240*k,110*k,'39435F',36); [box(c,x+q*110*k-34*k,y+50*k,68*k,50*k,'0A0D16',12) for q in(-1,1)]; [(ell(c,x+q*115*k,y,34*k,28*k,'FFF9D8'),glow(c,x+q*115*k,y,260*k,'FFF3B0',.8)) for q in(-1,1)]
    return out(s)
def kuehe():
    s,c=base('2A3FA0','5E8A3E'); nacht(c,820)
    for j in range(3): [kuhk(c,120+k*400-j*130,860+j*190,.62+.14*j,1 if (k+j)%2 else -1) for k in range(4)]
    return tx(s,T(540,560,'MUH.',170,(255,255,255)))
# ---------- Rohre ----------
def _rohre(zu=False):
    s,c=kabine('FFE8C0','D08A50','F2CE98')
    def R_(p,h,w=64): line(c,p,w+14,'39435F',.5); line(c,p,w,h); line(c,[(a-w*.2,b-w*.2) for a,b in p],w*.16,'FFFFFF',.5)
    R_([(120,240),(120,1360)],'3FA7F0'); R_([(0,480),(460,480),(460,1000),(1080,1000)],RO); R_([(270,1360),(270,760),(1080,760)],ST); R_([(860,240),(860,620),(640,620),(640,1360)],GE); R_([(0,1200),(940,1200),(940,240)],GN,84)
    for x,y in((120,700),(460,740),(640,860)): ell(c,x,y,62,62,'20242E'); rgb(c,'FFFFFF'); c.set_line_width(12); c.arc(x,y,42,0,2*pi); c.stroke(); line(c,[(x-40,y),(x+40,y)],12,'FFFFFF')
    return s,c
rohre=lambda:out(_rohre()[0])
def gruen():
    s,c=kabine(); line(c,[(0,820),(700,820)],220,'39435F',.4); line(c,[(0,820),(700,820)],200,GN); line(c,[(0,760),(700,760)],28,'FFFFFF',.5); ell(c,740,820,60,170,'20242E'); box(c,760,260,360,1100,'0F1C52'); 
    for k in range(12): ell(c,790+k*24,300+(k*197)%1000,5,5,'FFFFFF')
    [poly(c,'FFFFFF',(180+k*170,790),(240+k*170,820),(180+k*170,850)) for k in range(3)]; return tx(s,T(920,820,'?',380,(255,214,64)))
def _ventil(n,z):
    s,c=base('F6B04A','B8482E') if n=='1' else base('5BC0B0','1F5A6E'); glow(c,540,760,700,'FFF6D0',.5); line(c,[(0,900),(W,900)],180,ST); line(c,[(0,850),(W,850)],24,'FFFFFF',.7); box(c,440,740,200,330,'8D99A8',20); ell(c,540,740,230,230,RO); ell(c,540,740,165,165,'F6B04A' if n=='1' else '5BC0B0'); [line(c,[(540-190*math.cos(a),740-190*math.sin(a)),(540+190*math.cos(a),740+190*math.sin(a))],44,RO) for a in(.4,.4+pi/2)]; ell(c,540,740,48,48,'39435F')
    if z: zng(c,800,1010,1.35,-.75)
    else: line(c,[(1000,1420),(800,900)],110,OR); ell(c,750,810,90,80,'E3B08C')
    return tx(s,T(540,478,'VENTIL '+n,64))
ventil=lambda:_ventil('1',False); ventil2=lambda:_ventil('2',True)
def rohr_schlag(): s,c=_rohre(); zng(c,560,940,1.5,-.6); [line(c,[(440+130*math.cos(a),720+130*math.sin(a)),(440+230*math.cos(a),720+230*math.sin(a))],22,'FFFFFF') for a in np.arange(0,6.2,.7)]; return tx(s,T(560,420,'TOCK! TOCK! TOCK!',80,(160,40,30)))
def gas():
    s,c=kabine('E3D4F5','7A5AA8','C8B2E6'); box(c,200,430,680,280,'39435F',30); [box(c,240,465+k*56,600,26,'14171F',12) for k in range(4)]; r=R(5)
    for k in range(46): y=r.uniform(720,1340); q=(y-600)/700; ell(c,540+r.uniform(-460,460)*q,y,70+70*q,50+50*q,'F4ECFF',.33)
    return tx(s,T(540,960,'PSSSSSSSS',120,(90,50,140)))
# ---------- Kleinkram ----------
def boden(c,y=1180): box(c,0,y,W,H-y,'5E7488'); box(c,0,y,W,20,'FFFFFF',a=.6)
def schuhe(c,y,x=540):
    for q in(-1,1): box(c,x+q*170-75,y-560,150,420,OR); box(c,x+q*170-100,y-160,200,150,'5A3A24',50); box(c,x+q*170-(150 if q<0 else 90),y-90,240,90,'5A3A24',40); box(c,x+q*170-(160 if q<0 else 100),y-18,260,26,'20242E',8)
def schraube(): s,c=base('FFD66A','E8803A'); boden(c); schuhe(c,1190); schr(c,300,860,1.2,.1); [line(c,[(270+k*35,470),(270+k*35,650)],10,'FFFFFF',.8) for k in range(3)]; [line(c,[(300+150*math.cos(a),1040+110*math.sin(a)),(300+210*math.cos(a),1040+160*math.sin(a))],14,RO) for a in(-2.9,-.25,2.6,.5)]; return tx(s,T(800,520,'AUA!',150,(160,40,30)))
def schraube3():
    s,c=base('8FE0E8','2A7A9A'); boden(c); [line(c,[(540,460),(540,1150)],8,'FFFFFF',.7)]; schr(c,540,560,.9); schr(c,540,790,.9); schr(c,540,1020,.9); [ell(c,540,1230,150-k*45,30-k*9,RO if k%2==0 else 'FFFFFF') for k in range(3)]; return tx(s,*[T(760,580+k*230,f'{k+1}.',110,(20,60,90)) for k in range(3)],T(280,820,'GERADE!',84,(20,60,90)))
def fuesse(): s,c=base('B8A0E8','5A3E9A'); boden(c); schuhe(c,1190,300); 
def fuesse():
    s,c=base('B8A0E8','5A3E9A'); boden(c); schuhe(c,1190,280)
    for x in(690,900): box(c,x-65,640,130,420,'E8EDF2'); box(c,x-80,1050,190,140,'20242E',44)
    return tx(s,T(540,520,'0 cm',150))
def _luft(p):
    s,c=kabine(rot=True); box(c,150,440,780,820,'20242E',60); rgb(c,'39435F'); c.set_line_width(80); c.arc(540,860,280,pi*.8,pi*2.2); c.stroke(); rgb(c,'FF4A4A'); c.arc(540,860,280,pi*.8,pi*(.8+1.4*p/100)); c.stroke(); glow(c,540,860,420,'FF3A3A',.4); return tx(s,T(540,860,f'{p}%',190),T(540,1130,'SAUERSTOFF',80,(255,150,150)))
luft60=lambda:_luft(60); luft40=lambda:_luft(40)
uhr=lambda:clock('3:20',True)
def papier():
    s,c=base('7AD0F0','2A6AA8'); glow(c,540,760,700,'FFFFFF',.5); rolle(c,500,760,2.1); line(c,[(200,1500),(260,1150)],140,OR); ell(c,280,1050,100,90,'E3B08C'); return out(s)
def _naht(n):
    s,c=kabine('CFF0E8','5AA89A','A8DCD0'); line(c,[(540,240),(540,1360)],26,'2F5A54'); [ell(c,540+q*50,300+k*120,13,13,'2F5A54') for k in range(9) for q in(-1,1)]; box(c,500,640,80,360,'FFFFFF',6); [line(c,[(506,700+k*70),(574,700+k*70)],3,'B8C4D0') for k in range(5)]; line(c,[(900,1420),(690,760)],110,OR); ell(c,620,650,88,66,'E3B08C'); return tx(s,*([T(270,560,n,86,(20,90,70))] if n else []))
naht=lambda:_naht(None); naht2=lambda:_naht('NICHTS')
def _kab(k):
    s,c=kabine('F0D8A8','A8743A','DDB878'); q=k; box(c,540-300*q,760-240*q,600*q,520*q,'20242E',20); c.set_line_width(40*q); rgb(c,RO); c.move_to(540,760-200*q); c.curve_to(540+240*q,760,540-240*q,860,540,760+280*q); c.stroke(); box(c,540-46*q,760-20*q,92*q,70*q,GE,8)
    return s,c
def kabel_wand(): s,c=_kab(.8); c.save(); c.translate(250,1120); c.rotate(-.3); box(c,-170,-150,340,300,'20242E',40); ell(c,0,0,110,110,'7A1F2E'); c.restore(); return tx(s,T(250,1120,'40%',86))
def kabel_nah(): s,c=_kab(1.35); return tx(s,T(540,490,'KEIN SENSOR',84,(255,120,110)),T(540,1010,'FERNGESTEUERT',76))
def _zange(m,k=1.0,bg=('F2705A','7A1F3E')):
    s,c=base(*bg); glow(c,540,640,820,'FFE0B0',.4); bust(c,430,740,1.55*k,'vega',m,1); zng(c,840,800,1.5*k,.12); line(c,[(690,1420),(830,1130)],110*k,'3557A8'); ell(c,845,1080,75*k,64*k,'B87A55'); return out(s)
zange=lambda:_zange('n'); zange_nah=lambda:_zange('a',1.2,('C0303A','3A0F24')); zange_h=lambda:_zange('h',1,('F6C445','B8621E'))
def duell(): s,c=kabine('FFD9A0','C9743A','F0B878'); bust(c,270,800,1.2,'ich','o',1); bust(c,800,760,1.25,'vega','a',-1); rolle(c,300,1130,.75); zng(c,620,640,.9,-.4); return tx(s,T(330,500,'VS',130,(160,40,30)))
def kamera():
    s,c=base('F6C445','D9502E'); [poly(c,'FFFFFF',(540,760),(540+1300*math.cos(a),760+1300*math.sin(a)),(540+1300*math.cos(a+.2),760+1300*math.sin(a+.2)),a=.35) for a in np.arange(0,6.2,.5)]
    c.save(); c.translate(500,800); c.rotate(.3); box(c,-210,-110,360,220,'39435F',24); box(c,150,-75,80,150,'20242E',10); ell(c,236,0,26,66,'8FD8FF'); line(c,[(236,-60),(222,0),(244,20),(230,60)],8,'FFFFFF'); c.restore(); zng(c,760,560,1.2,-.9); [schr(c,x,y,.35,a) for x,y,a in((250,1130,1),(620,1180,2),(860,1060,.5))]; return tx(s,T(280,460,'KRACH!',100,(120,20,20)))
def crew():
    s,c=kabine(); [bust(c,x,y,.95,w,m,l) for x,y,w,m,l in((210,760,'vega','a',1),(870,760,'lund','o',-1),(540,860,'ich','o',0))]; return tx(s,T(540,480,'3 VON 3 AN BORD',84,(57,67,95)))
def betten():
    s,c=kabine('BFD0F5','4F5FA0','9FB2E4')
    for k,w in enumerate(('vega','lund','ich')): y=460+k*300; box(c,90,y,900,240,'39435F',60); box(c,120,y+30,840,180,'8FB0E8',50); ell(c,270,y+115,64,58,WHO[w]['skin']); ell(c,232,y+95,48,60,WHO[w]['hair']); box(c,350,y+60,590,150,WHO[w]['top'],50); [line(c,[(275,y+100+0),(300,y+106)],7,'1A1512')]
    return tx(s,T(800,440,'Zzz',120))
def geld():
    s,c=base('5CC48A','1F6A54'); glow(c,540,800,700,'FFF6C0',.4)
    for k in range(9): box(c,130,1230-k*78,380,66,'2E9E5B' if k%2 else '3DBB5E',8); box(c,280,1230-k*78,80,66,'FFFFFF',a=.7)
    box(c,600,1230,380,66,'3DBB5E',8); box(c,750,1230,80,66,'FFFFFF',a=.7); return tx(s,T(320,500,'ECHT',90),T(790,1010,'FALSCH',84),T(790,1130,'4 Mio.',80,(255,226,110)),T(330,410,'900 Mio.',86,(255,226,110)))
def show():
    s,c=base('5B2A9A','2A1846'); halle(c); box(c,130,450,820,520,'0B1030',24); c.save(); rr(c,130,450,820,520,24); c.clip(); sterne(c,300,4); erde(c,540,1100,360); c.restore(); koepfe(c,1230); return tx(s,T(540,540,'DIE LANDUNG',96,(255,220,90)),T(540,640,'4:00 UHR · LIVE',62))
def kapsel():
    s,c=base('8FD0F5','F2B06A'); poly(c,OR,(230,560),(850,560),(690,760),(390,760)); rgb(c,'FFFFFF'); c.move_to(230,560); c.curve_to(300,300,780,300,850,560); c.close_path(); c.fill(); rgb(c,RO); c.move_to(430,560); c.curve_to(450,340,630,340,650,560); c.close_path(); c.fill(); poly(c,'E6ECF2',(400,780),(680,780),(840,1220),(240,1220)); box(c,240,1200,600,60,'5C6878',20); ell(c,540,1010,110,110,'39435F'); ell(c,540,1010,84,84,'BFE6FF'); full(c,540,1215,.85,'ich',1) if 0 else None; ell(c,540,1020,42,48,'E3B08C'); box(c,498,970,84,24,'2B6CB0',8); return out(s)
def koffer(): s,c=base('F6C445','B8621E'); glow(c,540,760,760,'FFFBD8',.7); box(c,170,480,740,340,'5A3A24',30); box(c,200,510,680,290,'8A5A34',20); box(c,170,840,740,380,'5A3A24',30); [box(c,210+k*170,790+j*0,150,150-j*20,GN if (k+j)%2 else '2E9E5B',8) for k in range(4) for j in range(1)]; [box(c,265+k*170,790,40,150,'FFFFFF',a=.75) for k in range(4)]; return tx(s,T(540,650,'3 x 10 Mio.',110,(255,236,170)))
def klo(): s,c=kabine('BFEFF5','4F9FB0','9FDCE4'); box(c,350,480,380,300,'FFFFFF',30); box(c,500,440,80,40,'8D99A8',12); ell(c,540,900,250,110,'FFFFFF'); ell(c,540,890,190,72,'BFE6FF'); poly(c,'EEF1F6',(330,940),(750,940),(660,1330),(420,1330)); [(c.save(),c.translate(430+k*110,1130),c.rotate(.5 if k%2 else -.4),box(c,-60,-17,120,34,'E8C49A',16),c.restore()) for k in range(3)]; line(c,[(730,560),(960,560),(960,1360)],36,ST); return tx(s,T(540,630,'11x',130,(224,56,62)))
def pc(c,x,y,w,h,col): box(c,x-14,y-14,w+28,h+28,'20242E',16); box(c,x,y,w,h,col,8); box(c,x+w/2-24,y+h+14,48,60,'20242E')
def _regie(schl):
    s,c=base('4A5AA8','232A5E') ; r=R(7)
    for k in range(3): pc(c,60+k*345,440,270,190,['3FA7F0','F6C445','3DBB5E'][k])
    box(c,0,1150,W,H,'B57840'); box(c,0,1150,W,24,'D99A58'); line(c,[(0,320),(W,320)],70,GN); box(c,480,320,120,60,'2E8A48',10)
    for k,(h,t) in enumerate((('8A5A34','E0383E'),('17120F','3FA7F0'),('A8542E','F6C445'))):
        x=190+k*350
        if schl: box(c,x-120,1040,250,150,t,60); ell(c,x,1060,72,62,'E0A98A'); ell(c,x-14,1030,76,50,h); ell(c,x+34,1078,8,4,'1A1512')
        else: box(c,x-105,920,210,300,t,60); ell(c,x,840,72,82,'E0A98A'); ell(c,x,800,78,56,h); rgb(c,'20242E'); c.set_line_width(14); c.arc(x,830,84,pi,2*pi); c.stroke(); [box(c,x+q*84-14,820,28,54,'20242E',10) for q in(-1,1)]; [ell(c,x+q*26,850,7,8,'1A1512') for q in(-1,1)]
    return s,c
regie=lambda:tx(_regie(False)[0],T(540,1250,'REGIE',90)); schnarch=lambda:tx(_regie(True)[0],T(210,900,'Zzz',110),T(560,820,'Zzz',140),T(900,920,'Zzz',110))
def taste(): s,c=base('5B8FE0','1E3A78'); box(c,80,900,920,400,'39435F',30); [box(c,120+k*108,940+j*112,92,92,'DDE4EC',14) for k in range(8) for j in range(3)]; box(c,552,1052,200,92,GN,14); glow(c,650,1100,320,GN,.7); c.save(); c.translate(560,760); c.rotate(1.2); ell(c,0,0,190,220,'E0A98A'); ell(c,-20,-110,200,140,'8A5A34'); c.restore(); line(c,[(600,800),(650,815)],12,'1A1512'); return tx(s,T(655,1098,'TÜR AUF',44),T(350,480,'KLACK!',120,(255,226,110)))
def tube():
    s,c=base('FFB86A','C0503A'); 
    for x,t,h,r in((280,'BRATEN',RO,-.12),(560,'NUDELN',GE,.05),(830,'KUCHEN','B05CC0',.14)): c.save(); c.translate(x,820); c.rotate(r); poly(c,'F4F6FA',(-115,-300),(115,-300),(80,250),(-80,250)); poly(c,h,(-106,-160),(106,-160),(92,60),(-92,60)); box(c,-40,250,80,80,h,10); c.restore()
    return tx(s,T(280,780,'BRATEN',40),T(560,780,'NUDELN',40,DK),T(828,780,'KUCHEN',40))
def film(): s,c=base('3E4A78','171C3A'); box(c,100,520,880,620,'20242E',30); c.save(); rr(c,140,560,800,540,14); c.clip(); lin(c,0,560,0,1100,(0,'0F1C52',1),(1,'5B2A9A',1)); c.paint(); sterne(c,200,9); erde(c,800,1000,200); [full(c,x,1080,1.25,w,1) for x,w in((280,'vega'),(480,'ich'),(660,'lund'))]; c.restore(); return tx(s,T(540,450,'FERTIGER FILM',84,(255,220,90)),T(540,1210,'ALLES GELOGEN',76,(255,120,110)))
def kabelsalat():
    s,c=base('2F7A8A','143A4E'); r=R(12); hs=[GN,GE,'B05CC0','FFFFFF','8D99A8',OR]
    for k in range(34): c.set_line_width(20); rgb(c,hs[k%6]); x=r.uniform(-50,W); c.move_to(x,240); c.curve_to(r.uniform(0,W),600,r.uniform(0,W),900,r.uniform(0,W),1400); c.stroke()
    box(c,240,620,600,470,'20242E',30); [ell(c,390+q*300,900,80,80,'5C6878') for q in(0,1)]; [ell(c,390+q*300,900,46,46,'0A0D16') for q in(0,1)]; line(c,[(390,1330),(330,1130)],50,RO); box(c,280,1020,90,130,RO,16); line(c,[(690,1400),(690,960)],54,'3F7CF0'); box(c,640,850,100,150,'3F7CF0',16); return tx(s,T(390,740,'FILM',70),T(690,740,'LIVE',70,(120,240,150)))
def _live(f=None):
    s,c=kabine(); rahmen(c,540,520,150,lambda c:(all_(c),erde(c,600,640,150))); f and f(c,0); [bust(c,x,y,.85,w,m) for x,y,w,m in((200,900,'vega','h'),(880,900,'lund','h' if not f else 'o'),(540,960,'ich','h'))]; f and f(c,1)
    box(c,60,262,230,84,RO,14); return tx(s,T(175,304,'LIVE',60))
live=lambda:_live()
live_kuh=lambda:_live(lambda c,k:(kuhk(c,480,740,1.15) if k==0 else (salat(c,800,1210,.9),)))
live_bauer=lambda:_live(lambda c,k:(bust(c,760,600,.7,'bauer','o',-1),kuhk(c,240,740,.8,-1)) if k==0 else None)
