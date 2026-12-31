from kit import *
WHO.update(toni=dict(skin='E3B08C',hair='D9502E',top='2FA6A0',long=1),koch=dict(skin='EB9A80',hair='3A2A22',top='F2F4F8'),zander=dict(skin='EFC3A0',hair='15110F',top='F4F1E8',tie='D9A92E'),bo=dict(skin='8A5638',hair='17120F',top='E8842A'),dame=dict(skin='EFCDB4',hair='E9ECEF',top='8E4A9E',long=1,glass=1),kap=dict(skin='D9A27E',hair='5A3A24',top='1E2E5C',tie='101833',long=1),jung=dict(skin='B87A55',hair='22160F',top='3E6FC8',tie='C6FF3D'),w1=dict(skin='D9A27E',hair='2B1F1A',top='30384C',tie='101218'),w2=dict(skin='A86B48',hair='15110F',top='30384C',tie='101218'),bub=dict(skin='E6BC9C',hair='E0B050',top='E0383E'),mutti=dict(skin='E6BC9C',hair='7A3A1E',top='2F8A5A',long=1))
RO='E0383E'; GE='F6C445'; SW='1A2036'
def tx(s,*it): return text(out(s),list(it))
def T(x,y,t,sz=60,col='white',an='mm'): return (x,y,t,sz,'Black',col,an)
def poly(c,h,*p,a=1): rgb(c,h,a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def box(c,x,y,w,h,col,r=0,a=1): rgb(c,col,a); (rr(c,x,y,w,h,min(r,w/2,h/2)) if r else c.rectangle(x,y,w,h)); c.fill()
_b=bust
def bust(c,x,y,s,who,mood='n',look=0):
    box(c,x-250*s,y+690*s,500*s,H,'0A0D16'); _b(c,x,y,s,who,mood,look)
    if who=='koch': box(c,x-100*s,y-130*s,200*s,62*s,'FFFFFF',16*s); [ell(c,x+q*62*s,y-165*s,62*s,58*s,'FFFFFF') for q in(-1,0,1)]; line(c,[(x-40*s,y+50*s),(x,y+42*s),(x+40*s,y+50*s)],16*s,'3A2A22')
    if who=='toni': box(c,x-104*s,y-104*s,208*s,44*s,GE,18*s); poly(c,GE,(x+90*s,y-90*s),(x+150*s,y-140*s),(x+142*s,y-60*s))
    if who=='bo': box(c,x-108*s,y-132*s,216*s,58*s,'2A6FD0',26*s); [ell(c,x+a*s,y+b*s,18*s,9*s,'15110F',.75) for a,b in((-60,40),(52,24),(20,-50))]
    if who=='kap': box(c,x-116*s,y-150*s,232*s,76*s,'FFFFFF',34*s); box(c,x-118*s,y-92*s,236*s,28*s,'101833',10*s); ell(c,x,y-112*s,17*s,17*s,GE); [box(c,x+q*170*s-45*s,y+(185+k*22)*s,90*s,12*s,GE) for q in(-1,1) for k in range(4)]
    if who in('w1','w2'): box(c,x-110*s,y-138*s,220*s,62*s,'101833',26*s); box(c,x-120*s,y-84*s,240*s,18*s,'0A0D16',9*s)
    if who=='zander': line(c,[(x-90*s,y-70*s),(x-20*s,y-108*s),(x+60*s,y-96*s)],8*s,'FFFFFF',.35); box(c,x+80*s,y+250*s,62*s,42*s,RO,4*s)
def pin(c,x,y,s,mood='n',look=0,arm=False):
    "Toni im Pinguinkostuem; x,y = Gesichtsmitte"
    rgb(c,SW); rr(c,x-215*s,y-190*s,430*s,1000*s,200*s); c.fill(); ell(c,x,y+500*s,160*s,300*s,'F4F6FA')
    for q in(-1,1):
        if arm and q>0: line(c,[(x+180*s,y+260*s),(x+330*s,y+60*s)],80*s,SW)
        else: line(c,[(x+q*200*s,y+260*s),(x+q*265*s,y+520*s)],80*s,SW)
    c.save(); rgb(c,'000000'); ell(c,x,y+10*s,132*s,150*s,'0E1222'); c.new_path(); c.arc(x,y+10*s,128*s,0,2*pi); c.clip(); w=WHO['toni']
    WHO['_p']=dict(w,long=0); _b(c,x,y+6*s,s*1.02,'_p',mood,look); box(c,x-200*s,y+126*s,400*s,900*s,SW); c.restore()
    for q in(-1,1): ell(c,x+q*62*s,y-140*s,24*s,26*s,'FFFFFF'); ell(c,x+q*58*s,y-138*s,11*s,13*s,'101218')
    poly(c,'F59A23',(x-52*s,y-122*s),(x+52*s,y-122*s),(x,y-66*s))
def minipin(c,x,y,s,f='F59A23'):
    ell(c,x,y,60*s,8*s,'000000',.35)
    for q in(-1,1): ell(c,x+q*22*s,y-6*s,24*s,9*s,f)
    ell(c,x,y-95*s,58*s,92*s,SW); ell(c,x,y-78*s,38*s,66*s,'F4F6FA'); [line(c,[(x+q*50*s,y-120*s),(x+q*78*s,y-70*s)],18*s,SW) for q in(-1,1)]; ell(c,x,y-150*s,21*s,20*s,'E3B08C'); poly(c,'F59A23',(x-12*s,y-172*s),(x+12*s,y-172*s),(x,y-158*s))
def brot(c,x,y,s,r=0,flach=1):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s*flach); box(c,-230,20,460,80,'C98A4A',38); box(c,-215,28,430,30,'E8B878',14)
    box(c,-240,-14,480,42,'FFC72E',10); [poly(c,'FFC72E',(a,26),(a+60,26),(a+30,62)) for a in(-190,-40,120)]
    [ell(c,a,-20,54,16,'5FAE3E') or ell(c,a,-22,44,11,'B8E08A') for a in(-140,-20,100)]; box(c,-225,-110,450,90,'D9995A',44); box(c,-205,-104,410,28,'EBC08A',14,.8); c.restore()
def losz(c,x,y,s,r=0,g=False):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); box(c,-242,-132,500,280,'000000',18,.3); box(c,-250,-140,500,280,'B9BDC6' if g else GE,18); box(c,-232,-122,464,244,'D5D8DE' if g else 'FFF3C8',12); box(c,-232,-122,464,60,'8A8F9A' if g else RO,10)
    for k in range(6): ell(c,-250,-110+k*44,10,10,'5A4A40')
    c.select_font_face('Inter Display',0,1); rgb(c,'FFFFFF'); c.set_font_size(42); c.move_to(-c.text_extents('BORDLOTTERIE')[4]/2,-77); c.show_text('BORDLOTTERIE'); rgb(c,'5A5F6A' if g else 'B0202A'); c.set_font_size(190); c.move_to(-c.text_extents('77')[4]/2,95); c.show_text('77'); c.restore()
def bg(a,b,g=None,gx=540,gy=700,r=850,al=.45):
    s,c=base(a,b)
    if g: glow(c,gx,gy,r,g,al)
    return s,c
def kueche():
    s,c=base('5FC4C0','2A7F88')
    for y in range(0,1250,120):
        for x in range(-60,W,120): box(c,x+((y//120)%2)*60+4,y+4,112,112,'FFFFFF',8,.13)
    box(c,0,1250,W,700,'2A4A5C'); box(c,0,1225,W,40,'C9D6DE'); 
    for k in range(5): line(c,[(130+k*70,430),(130+k*70,530)],8,'5A6A78'); ell(c,130+k*70,560,28,34,['C9D6DE','E8842A'][k%2])
    line(c,[(90,430),(460,430)],14,'5A6A78'); return s,c
def saal():
    s,c=base('7A2348','2E0F2E'); 
    for k in range(5): box(c,60+k*220,420,110,700,'FFC070',55,.16)
    r=R(5)
    for k in range(40): glow(c,r.uniform(0,W),r.uniform(240,1000),r.uniform(20,60),['FFD27A','FF8FB0','C6FF3D'][k%3],.5)
    lin(c,0,1200,0,H,(0,'B06A3A',1),(1,'4A2418',1)); c.rectangle(0,1200,W,800); c.fill(); [line(c,[(540+(k-5)*90,1200),(540+(k-5)*330,1920)],4,'000000',.2) for k in range(11)]; return s,c
def deck():
    s,c=base('1B2E78','0C1440'); r=R(8)
    for k in range(70): ell(c,r.uniform(0,W),r.uniform(0,900),2.5,2.5,'FFFFFF',.8)
    box(c,0,960,W,260,'12408A'); [line(c,[(k*150,1000+(k%3)*50),(k*150+90,1000+(k%3)*50)],5,'6FB0FF',.6) for k in range(8)]; box(c,0,1190,W,800,'B0764A'); [line(c,[(0,1190+k*70),(W,1190+k*70)],4,'5A3420',.5) for k in range(11)]
    line(c,[(0,900),(W,900)],18,'F2F4F8'); [line(c,[(k*180+40,900),(k*180+40,1190)],12,'F2F4F8') for k in range(6)]; return s,c
def br():
    s,c=base('12285A','060C22'); lin(c,0,430,0,900,(0,'2A56A8',1),(1,'0E2050',1)); c.rectangle(0,430,W,470); c.fill(); [box(c,k*270-10,400,22,520,'0A1020') for k in range(5)]; box(c,0,1080,W,840,'0E1630'); r=R(4)
    for k in range(60): x,y=r.uniform(20,1060),r.uniform(1110,1370); glow(c,x,y,24,['C6FF3D','FF5A4A','6FB0FF','FFC070'][k%4],.8); ell(c,x,y,6,6,'FFFFFF')
    return s,c
# ---- Teil 1
def spuele():
    s,c=kueche(); bust(c,540,800,1.35,'toni','o'); 
    for k in range(9): ell(c,250,1345-k*30,150,24,'FFFFFF'); ell(c,250,1341-k*30,110,14,'D5E4EE')
    box(c,0,1290,W,300,'8FA6B4',30); r=R(2)
    for k in range(60): ell(c,r.uniform(60,1020),1290+r.uniform(-45,30),r.uniform(25,60),r.uniform(22,45),'FFFFFF' if k%2 else 'DFF3FF',.95)
    return out(s)
def schiff():
    s,c=base('2A3E9A','0A1238'); r=R(1)
    for k in range(80): ell(c,r.uniform(0,W),r.uniform(0,1000),3,3,'FFFFFF',.8)
    ell(c,850,430,80,80,'FFF3C8'); glow(c,850,430,300,'FFF3C8',.5); box(c,0,1120,W,900,'0E3A86'); [line(c,[(k*137%1000,1230+k*37),(k*137%1000+120,1230+k*37)],6,'6FB0FF',.5) for k in range(14)]
    poly(c,'F4F6FA',(90,960),(1010,960),(930,1170),(180,1170)); box(c,120,1085,860,22,RO)
    for j,(x,w) in enumerate(((200,680),(250,560),(300,430),(350,280))):
        box(c,x,870-j*90,w,92,'FFFFFF' if j%2 else 'E4EAF4',10); [box(c,x+20+k*48,895-j*90,28,34,'FFD27A',4) for k in range(int((w-30)/48))]
    box(c,560,430,100,180,RO,12); glow(c,540,900,600,'FFD27A',.3); return out(s)
def dame():
    s,c=bg('F2A25A','A04A3A','FFE9A0'); bust(c,540,760,1.7,'dame','h'); return out(s)
def los():
    s,c=bg('F2784A','8A2A4A','FFE9A0'); losz(c,540,800,1.65,-.07); return out(s)
def durchsage():
    s,c=bg('F6C445','E0622E','FFFFFF',al=.4); [poly(c,'FFFFFF',(540,820),(540+1500*math.cos(k*pi/8),820+1500*math.sin(k*pi/8)),(540+1500*math.cos(k*pi/8+.18),820+1500*math.sin(k*pi/8+.18)),a=.2) for k in range(16)]
    return tx(s,T(540,560,'HAUPTGEWINN',120,(140,20,40)),T(540,820,'77',420,(20,24,40)),T(540,1130,'2.000.000 €',150,(140,20,40)))
def koch_schreck():
    s,c=kueche(); bust(c,320,820,1.2,'koch','o',1); bust(c,790,800,1.2,'toni','h',-1); c.save(); c.translate(540,1230); c.rotate(.5); ell(c,0,0,120,44,'1A1D26'); line(c,[(100,0),(270,0)],28,'1A1D26'); c.restore(); return tx(s,T(790,500,'JAAAA!',112,(255,240,80)))
def regel():
    s,c=bg('2A56C8','14246A','9AB8FF'); paper(c,150,440,780,860,-.03); box(c,470,415,130,40,RO,8); return tx(s,T(540,560,'LOS ABGEBEN',92,(176,32,42)),T(540,720,'Schalter, Deck 12',74,DK),T(540,880,'bis 31. Dezember',80,DK),T(540,1000,'24:00 Uhr',130,(176,32,42)),T(540,1160,'Es gilt die Bordzeit.',62,DK))
def decks():
    s,c=bg('3E8FE0','14306A'); it=[]
    for k in range(13): y=1310-k*64; box(c,300,y-28,480,56,'FFFFFF' if k%2 else 'D5E4F6',8); [box(c,470+j*56,y-14,32,28,'FFC94A',4) for j in range(5)]; it.append(T(385,y,str(k),44,(176,32,42) if k in(0,12) else DK))
    ell(c,200,1310,46,46,'D9502E'); ell(c,880,542,46,46,GE); line(c,[(200,1240),(200,542),(270,542)],12,'C6FF3D'); return tx(s,*it,T(200,1310,'ICH',34),T(880,542,'ZIEL',30,DK))
def telefon():
    s,c=kueche(); box(c,340,560,400,600,'C2283A',50); box(c,430,760,220,300,'F4F1E8',24); [ell(c,480+(k%3)*60,810+(k//3)*66,20,20,'2A2D33') for k in range(12)]; box(c,250,500,580,130,'E0383E',60); [ell(c,x,580,95,80,'E0383E') for x in(280,800)]
    [line(c,[(540+q*(330+j*50),700-j*30),(540+q*(360+j*50),820),(540+q*(330+j*50),940+j*30)],14,'FFF3A0') for q in(-1,1) for j in(0,1)]; return out(s)
def brot_():
    s,c=kueche(); box(c,120,1090,840,90,'8A5A34',20); brot(c,540,970,1.6); glow(c,540,900,500,'FFE9A0',.25); return out(s)
globals()['brot_scene']=brot_
def plan():
    s,c=bg('4FB0AC','1F6670'); paper(c,130,430,820,880,.02); it=[T(540,520,'DIENSTPLAN',90,DK)]
    for k,(d,n) in enumerate((('30. Dezember','Frühschicht'),('31. Dezember','Spätschicht'),('1. Januar','Spätschicht'),('1. Januar','Spätschicht'),('2. Januar','frei'))):
        y=660+k*125; hot=k in(2,3); box(c,170,y-50,740,104,'FFE27A' if hot else 'E6EAF2',12); it+=[T(200,y,d,56,(176,32,42) if hot else DK,'lm'),T(880,y,n,42,(70,80,100),'rm')]
    return tx(s,*it)
def zander_tuer():
    s,c=kueche(); box(c,250,420,580,900,'FFE9B0'); glow(c,540,800,600,'FFE9B0',.5); bust(c,540,780,1.55,'zander','h'); return out(s)
def uebergabe():
    s,c=kueche(); bust(c,270,770,1.2,'toni','n',1); bust(c,810,770,1.2,'zander','h',-1); losz(c,540,1160,.62,-.1); return out(s)
def zander_los():
    s,c=bg('C23A5A','4A1238','FFD27A'); bust(c,420,820,1.6,'zander','h',1); line(c,[(740,1330),(810,900)],100,'F4F1E8'); losz(c,810,700,.72,.12); ell(c,810,830,52,44,'EFC3A0'); return out(s)
def bullauge():
    s,c=bg('9FB2BE','4A5C6A'); [ell(c,x,y,16,16,'6A7C8A') for x in(90,990) for y in range(450,1400,180)]; ell(c,540,800,400,400,'5A6C7A'); c.save(); c.arc(540,800,345,0,2*pi); c.clip(); box(c,0,0,W,H,'E8A04A'); bust(c,540,820,1.35,'zander','h'); c.restore(); line(c,[(330,640),(480,520)],20,'FFFFFF',.5); return out(s)
def koch_tuer():
    s,c=bg('9FB2BE','4A5C6A'); box(c,520,430,480,900,'7A8C9A',14); ell(c,760,680,130,130,'2A3A48'); box(c,560,900,40,170,'2A3A48',16); bust(c,300,800,1.35,'koch','s',1); return out(s)
def klappe():
    s,c=kueche(); box(c,290,560,500,520,'7A8C9A',18); box(c,320,590,440,460,'10141E',10); glow(c,540,820,260,'FFC070',.35); box(c,320,570,440,40,'C9D6DE',10); poly(c,GE,(540,420),(480,330),(600,330)); ell(c,860,820,38,38,'C6FF3D'); return tx(s,T(540,1140,'SPEISEAUFZUG',54,DK))
def im_aufzug():
    s,c=bg('4A3A5A','15101E','FFC070',540,560,700,.5); box(c,130,400,820,960,'6A5A7A',10,.5); box(c,180,450,720,900,'2A2238',10); glow(c,540,520,520,'FFC070',.45); bust(c,520,790,1.35,'toni','s'); brot(c,700,1230,.75,-.2); [line(c,[(x,1350),(x-60*q,1080),(x-150*q,1240)],70,'39597A') for x,q in((330,-1),)]; return out(s)
def schacht():
    s,c=bg('2A2A48','0A0A18'); box(c,330,240,420,1200,'12121F'); line(c,[(540,240),(540,860)],10,'9AA3B5'); box(c,370,860,340,330,'C98A2A',12); box(c,400,890,280,270,'3A2A1A',8); ell(c,490,1000,14,16,'FFFFFF'); ell(c,590,1000,14,16,'FFFFFF'); ell(c,492,1002,7,8,'000000'); ell(c,592,1002,7,8,'000000'); it=[]
    for k in range(7): y=460+k*150; line(c,[(330,y),(750,y)],6,'4A4A68'); it.append(T(230,y+60,str(9-k),80,(198,255,61) if 9-k==6 else (120,125,160)))
    return tx(s,*it)
def spalt():
    s,c=base('07080F','030308'); poly(c,'FFC070',(120,760),(960,760),(960,900),(120,900)); glow(c,540,830,600,'FFC070',.6); [ell(c,430+k*70,770,26,60,'6A3F28') for k in range(4)]; [ell(c,430+k*70,868,20,14,'2A1810',.6) for k in range(4)]; return out(s)
# ---- Teil 2
def bo():
    s,c=bg('E8A04A','7A3A1E','FFE9A0'); [line(c,[(x,240),(x,1400)],50,'B0622E') for x in(90,990)]; line(c,[(0,470),(W,470)],44,'C9762E'); bust(c,540,830,1.65,'bo','h'); return out(s)
def bo_toni():
    s,c=bg('E8A04A','7A3A1E','FFE9A0'); bust(c,280,790,1.2,'toni','a',1); bust(c,800,790,1.2,'bo','o',-1); 
    for k in range(9): x=140+k*100; box(c,x-32,1240,64,66,'FFFFFF',10); rgb(c,'FFFFFF'); c.set_line_width(9); c.arc(x+34,1270,16,-pi/2,pi/2); c.stroke()
    return out(s)
def safe(c,auf=False):
    box(c,190,480,700,780,'3A4658',30); box(c,235,525,610,690,'10141E' if auf else '5A6C86',18)
    if auf: line(c,[(235,870),(845,870)],16,'5A6C86'); box(c,40,490,170,760,'5A6C86',16); ell(c,125,870,46,46,GE)
    else: ell(c,540,860,120,120,'C9D6DE'); ell(c,540,860,84,84,'3A4658'); [line(c,[(540,860),(540+150*math.cos(a),860+150*math.sin(a))],22,'C9D6DE') for a in(0,2.09,4.19)]; box(c,680,570,110,140,'0E1A14',12); [c.save() or 0 for _ in range(0)]; rgb(c,'C6FF3D'); c.set_line_width(6); [c.new_path() or c.arc(735,650,r,pi,2*pi) or c.stroke() for r in(12,24,36)]
def safe_zu():
    s,c=bg('8E4A7E','2E1238','FFB0D0'); safe(c); return out(s)
def hebel():
    s,c=bg('F2A25A','8A3A1E','FFE9A0'); box(c,270,460,540,800,'5A6C7A',24); box(c,500,560,80,560,'1A2230',30); line(c,[(540,840),(760,640)],50,'C9D6DE'); ell(c,770,630,70,70,RO); ell(c,360,560,34,34,'C6FF3D'); return tx(s,T(540,1190,'HAUPTSTROM',62,(255,226,122)))
def kostueme():
    s,c=saal(); line(c,[(110,500),(970,500)],20,'E8C46A'); [line(c,[(x,500),(x,1300)],16,'E8C46A') for x in(110,970)]
    pin2(c,730,780,.8); ell(c,350,720,70,70,'E8E0F0'); poly(c,'3FC0B0',(270,800),(430,800),(400,1120),(350,1240),(300,1120)); poly(c,'2FA090',(350,1190),(220,1300),(480,1300)); [ell(c,350+q*42,840,38,34,'F08AC0') for q in(-1,1)]; [line(c,[(x,500),(x,580)],8,'C9CED6') for x in(350,730)]; return out(s)
def pin2(c,x,y,s):
    ell(c,x,y+90*s,215*s,380*s,SW); ell(c,x,y+170*s,140*s,270*s,'F4F6FA'); [ell(c,x+q*62*s,y-150*s,28*s,30*s,'FFFFFF') or ell(c,x+q*58*s,y-148*s,12*s,14*s,'101218') for q in(-1,1)]; poly(c,'F59A23',(x-52*s,y-110*s),(x+52*s,y-110*s),(x,y-40*s)); [ell(c,x+q*90*s,y+470*s,90*s,28*s,'F59A23') for q in(-1,1)]
def ballsaal():
    s,c=saal(); [full(c,x,y,1.5,w,a) for x,y,w,a in((130,1230,'mutti',0),(330,1200,'jung',1),(800,1210,'dame',0),(980,1240,'w2',0))]; minipin(c,560,1360,2.4); return out(s)
def junge():
    s,c=saal(); full(c,820,1360,3.0,'mutti'); full(c,400,1370,2.0,'bub',-1); return tx(s,T(350,620,'MAMA!',110,(255,226,122)))
def buehne():
    s,c=saal(); poly(c,'FFF3C8',(420,240),(660,240),(900,1300),(180,1300),a=.25); [poly(c,'C2283A',(x,240),(x+q*230,240),(x+q*150,1300),(x,1300)) for x,q in((0,1),(W,-1))]; bust(c,540,780,1.35,'zander','s'); line(c,[(540,1340),(540,960)],16,'2A2D33'); ell(c,540,930,42,54,'2A2D33'); return out(s)
def safe_pinguin():
    s,c=bg('8E4A7E','2E1238','FFB0D0'); c.save(); c.translate(330,120); c.scale(.8,.8); safe(c); c.restore(); pin(c,280,880,.95,'n',1); return out(s)
def dunkel():
    s,c=base('05060C','020308'); [ell(c,540+q*95,800,60,66,'FFFFFF') or ell(c,540+q*95+16,804,28,32,'0A0D16') for q in(-1,1)]; return tx(s,T(540,1060,'KLICK',130,(198,255,61)))
def safe_offen():
    s,c=bg('8E4A7E','2E1238','FFB0D0'); safe(c,True)
    for k in range(3): box(c,290+k*175,790,150,70,'5FAE6E',6); box(c,345+k*175,790,40,70,'F4F1E8')
    c.save(); c.translate(400,1070); [ell(c,q*50,0,62,24,'3A2A22') for q in(-1,1)]; c.restore(); line(c,[(560,1130),(800,1040)],22,'3FA0E0'); box(c,740,1000,80,50,'FFFFFF',8); return out(s)
def zander_klatscht():
    s,c=bg('C23A5A','4A1238','FFD27A'); bust(c,540,740,1.5,'zander','h'); [line(c,[(540+q*330,1330),(540+q*50,1180)],100,'F4F1E8') or ell(c,540+q*34,1160,46,80,'EFC3A0') for q in(-1,1)]; [line(c,[(540+math.sin(a)*130,1130-math.cos(a)*130),(540+math.sin(a)*190,1130-math.cos(a)*190)],12,GE) for a in(-1,-.5,0,.5,1)]; return out(s)
def zander_funk():
    s,c=bg('C23A5A','4A1238','FFD27A'); bust(c,470,810,1.55,'zander','a',1); line(c,[(850,1360),(780,1010)],100,'F4F1E8'); box(c,720,780,120,230,'1A1D26',16); line(c,[(745,780),(745,640)],16,'1A1D26'); ell(c,780,1000,60,46,'EFC3A0'); ell(c,810,810,12,12,RO); return out(s)
# ---- Teil 3
def wachen():
    s,c=bg('4A7AD0','1A2A5A','FFFFFF',al=.3); bust(c,250,760,1.15,'w1','a',1); c.save(); c.translate(790,720); c.scale(1.55,1); bust(c,0,0,1.25,'w2','a',-1); c.restore(); pin(c,500,1130,.55,'o'); return out(s)
def rutsch():
    s,c=saal(); [line(c,[(x,240),(x,1230)],150,'30384C') or box(c,x-100,1190,210,80,'0C0E15',30) for x in(130,400,720,980)]; [line(c,[(k*30,1100+k*40),(300+k*30,1100+k*40)],10,'FFFFFF',.5) for k in range(4)]
    c.save(); c.translate(560,1210); c.rotate(-.06); ell(c,0,0,300,110,SW); ell(c,20,46,260,64,'F4F6FA'); ell(c,300,-20,105,95,SW); ell(c,330,-5,62,58,'E3B08C'); ell(c,345,-15,9,11,'101218'); ell(c,365,18,12,16,'5A1F1C'); poly(c,'F59A23',(350,-75),(350,-40),(440,-60)); [ell(c,-320,q*36,60,24,'F59A23') for q in(-1,1)]; line(c,[(-20,-60),(-180,-150)],50,SW); c.restore(); return out(s)
def garnele():
    s,c=saal(); pin(c,540,800,1.35,'n'); rgb(c,'FF8A6A'); c.set_line_width(36); c.set_line_cap(1); c.arc(600,655,46,-pi*.6,pi*.6); c.stroke(); [line(c,[(585,610),(545+k*14,570)],5,'FF8A6A') for k in(-2,0)]; return out(s)
def _lift(m):
    s,c=deck(); box(c,300,400,480,880,'BFE4FF',20,.45); c.save(); c.rectangle(300,240,480,1010); c.clip(); bust(c,540,780,1.1,'zander',m); c.restore(); box(c,300,1240,480,170,'8A94A8',10); box(c,280,380,520,50,'8A94A8',12); [box(c,x,240,24,1180,'C9D6DE') for x in(280,776)]; line(c,[(350,480),(350,1150)],16,'FFFFFF',.5); return s,c
def glaslift(): s,c=_lift('h'); poly(c,'C6FF3D',(920,560),(860,680),(980,680)); return out(s)
def glaslift_stopp(): s,c=_lift('o'); [ell(c,540+q*190,960,44,50,'EFC3A0') for q in(-1,1)]; return tx(s,T(540,560,'STOPP',120,(224,56,62)))
def treppe():
    s,c=bg('3E8FE0','14306A','FFFFFF',al=.25)
    for k in range(9): box(c,k*130,1330-k*95,W,H,'F2F4F8' if k%2 else 'D5E4F6'); box(c,k*130,1330-k*95,W,14,RO)
    minipin(c,600,955,2.3); c.save(); c.translate(230,1190); c.rotate(-.5); ell(c,0,0,90,34,'F59A23'); [ell(c,60,q*20,28,14,'F59A23') for q in(-1,0,1)]; c.restore(); return out(s)
def winken(): s,c=deck(); pin(c,460,810,1.35,'h',1,True); return out(s)
def _sch(m,b='SCHALTER'):
    s,c=bg('F6C445','C2502E','FFFFFF',al=.3); box(c,120,420,840,130,RO,20); box(c,170,550,740,560,'FFF3C8'); c.save(); c.rectangle(170,240,740,850); c.clip(); bust(c,540,790,1.05,'jung',m); c.restore(); box(c,90,1110,900,260,'8A5A34',16); box(c,70,1080,940,50,'B0764A',14); return s,c,b
def schalter(): s,c,b=_sch('n'); box(c,740,1010,60,60,'5A3420',8); box(c,715,1050,110,36,'2A2D33',8); return tx(s,T(540,485,b,96))
def schalter_zu(): 
    s,c,b=_sch('n'); box(c,170,550,740,530,'8A94A8'); [line(c,[(170,550+k*48),(910,550+k*48)],8,'5A6478') for k in range(12)]; return tx(s,T(540,485,b,96),T(540,820,'GESCHLOSSEN',84,(255,240,230)))
def pinguin_oh(): s,c=deck(); pin(c,540,800,1.5,'s'); return out(s)
def sprung():
    s,c=deck(); bust(c,760,830,1.15,'zander','o',-1); c.save(); c.translate(330,820); c.rotate(.45); pin(c,0,0,.95,'a',1,True); c.restore(); losz(c,640,560,.45,.3); return out(s)
def hochgehoben():
    s,c=deck(); bust(c,170,680,1.0,'w1','a',1); bust(c,910,680,1.0,'w2','a',-1); pin(c,540,700,.95,'o'); [line(c,[(540+q*400,1000),(540+q*220,960)],80,'30384C') or ell(c,540+q*205,955,44,44,'D9A27E' if q<0 else 'A86B48') for q in(-1,1)]; [ell(c,540+q*70,1385,60,24,'E3B08C') for q in(-1,1)]; return out(s)
def flosse():
    s,c=bg('C23A5A','2E0F2E','FFD27A'); line(c,[(-60,1200),(420,860)],210,SW); ell(c,440,848,120,80,SW); box(c,800,760,400,600,'8A5A34',14); box(c,780,730,400,60,'B0764A',14); c.set_dash([24,22]); line(c,[(580,700),(770,700)],12,'FFFFFF'); c.set_dash([]); return tx(s,T(675,620,'1 METER',72,(255,226,122)))
def feuerwerk():
    s,c=deck(); r=R(6)
    for k,(x,y,q) in enumerate(((270,460,210),(800,420,190),(540,700,260),(160,820,140),(940,800,150))):
        col=['FFD27A','FF6A8A','C6FF3D','6FD0FF','FF9A4A'][k]; glow(c,x,y,q*1.7,col,.6); [line(c,[(x+math.cos(a*pi/9)*q*.3,y+math.sin(a*pi/9)*q*.3),(x+math.cos(a*pi/9)*q,y+math.sin(a*pi/9)*q)],9,col) for a in range(18)]
    [full(c,110+k*170,1380,1.3,w,1 if k%2 else -1) for k,w in enumerate(('mutti','jung','dame','koch','bub','bo'))]; return out(s)
def andenken():
    s,c=deck(); bust(c,280,760,1.2,'zander','h',1); pin(c,800,800,1.0,'s',-1); losz(c,550,1160,.6,.08); return out(s)
def los_grau(): s,c=bg('6A7690','2A3246','C9D6DE'); losz(c,540,820,1.6,.09,True); return out(s)
def hoerer():
    s,c,b=_sch('o'); line(c,[(720,1340),(740,1000)],80,'3E6FC8'); c.save(); c.translate(740,900); c.rotate(-.35); box(c,-34,-150,68,300,'1A1D26',30); [ell(c,-20,q*140,64,48,'1A1D26') for q in(-1,1)]; c.restore(); return tx(s,T(540,485,b,96))
# ---- Teil 4
def pinguin_tel():
    s,c=deck(); pin(c,520,800,1.45,'o'); c.save(); c.translate(720,860); c.rotate(.2); box(c,-34,-170,68,340,RO,30); [ell(c,-26,q*150,66,50,RO) for q in(-1,1)]; c.restore(); line(c,[(860,1330),(740,980)],120,SW); return out(s)
def brot_platt():
    s,c=bg('F4F6FA','9FB2CE'); line(c,[(-50,1330),(330,1080)],240,SW); line(c,[(1130,1330),(750,1080)],240,SW); brot(c,540,900,1.6,.05,.55); return out(s)
def zander_lacht():
    s,c=deck(); bust(c,540,790,1.65,'zander','h'); return tx(s,T(250,520,'HA',120,(255,226,122)),T(850,620,'HA!',150,(255,226,122)))
def rad(c,x,y,r):
    rgb(c,'C98A4A'); c.set_line_width(34); c.arc(x,y,r,0,2*pi); c.stroke(); [line(c,[(x,y),(x+math.cos(a*pi/4)*(r+60),y+math.sin(a*pi/4)*(r+60))],20,'C98A4A') for a in range(8)]; ell(c,x,y,46,46,GE)
def bruecke(): s,c=br(); full(c,540,1330,2.6,'kap'); box(c,488,570,104,34,'FFFFFF',14); rad(c,540,1240,150); return out(s)
def kapitaenin(): s,c=br(); glow(c,540,760,700,'6FB0FF',.4); bust(c,540,770,1.6,'kap','n'); return out(s)
def kap_brot(): s,c=br(); glow(c,540,760,700,'FFC070',.4); bust(c,540,750,1.5,'kap','h'); brot(c,560,1200,.95,-.12); poly(c,'0E1630',(720,1080),(830,1060),(800,1140)); return out(s)
def zander_regel():
    s,c=br(); bust(c,340,810,1.35,'zander','a',1); paper(c,600,560,400,540,.06); return tx(s,T(800,650,'REGELN',72,(176,32,42)),T(800,780,'31. Dez.',72,DK),T(800,880,'24:00',90,DK),T(800,990,'Bordzeit',62,DK))
def fuesse():
    s,c=bg('B0764A','5A3420','FFE9A0'); [line(c,[(0,300+k*150),(W,300+k*150)],5,'3A2010',.5) for k in range(9)]
    for q in(-1,1):
        x=540+q*170; line(c,[(x,1500),(x,1150)],190,SW); ell(c,x,980,95,190,'E3B08C'); [ell(c,x+(j-2)*40*q*-1,800-abs(j-1)*-14,24-j*2 if q else 20,30,'E3B08C') for j in range(5)]
    return out(s)
def kap_zander(): s,c=br(); glow(c,540,700,700,'6FB0FF',.35); bust(c,280,760,1.2,'kap','h',1); bust(c,800,760,1.2,'zander','o',-1); return out(s)
def karte():
    s,c=bg('3E9AD8','1F62A8'); box(c,50,430,980,880,'8FD0F0',20); [line(c,[(50,430+k*147),(1030,430+k*147)],3,'FFFFFF',.5) for k in range(1,6)]; [ell(c,x,y,rx,ry,'7FBF6A') for x,y,rx,ry in((130,640,80,150),(190,1020,130,90),(960,600,70,140),(975,1050,55,170),(330,1210,40,60))]
    c.set_dash([30,22]); line(c,[(560,440),(560,700),(620,800),(560,900),(560,1300)],16,RO); c.set_dash([]); line(c,[(300,1110),(780,960)],12,'FFFFFF'); poly(c,'FFFFFF',(820,948),(765,925),(785,1000)); poly(c,'FFFFFF',(440,1020),(600,1020),(570,1080),(470,1080)); box(c,480,975,80,45,RO); return tx(s,T(560,390,'DATUMSGRENZE',70,(255,226,122)),T(270,860,'1. Januar',62,(20,50,100)),T(800,800,'31. Dez.',62,(20,50,100)))
def kap_mikro(): s,c=br(); glow(c,540,760,700,'C6FF3D',.25); bust(c,540,760,1.55,'kap','h'); line(c,[(760,1360),(690,1090)],90,'1E2E5C'); box(c,630,930,110,170,'1A1D26',24); [line(c,[(650,960+k*24),(720,960+k*24)],6,'8A94A8') for k in range(4)]; line(c,[(690,1100),(860,1250),(1080,1200)],10,'1A1D26'); return out(s)
def kalender31(): return calendar('DEZEMBER','31')
def los_flosse():
    s,c=br(); glow(c,700,900,600,GE,.5); bust(c,270,740,1.15,'zander','o',1); pin(c,790,790,1.0,'h',-1); losz(c,680,1170,.7,-.1); return out(s)
def jagd():
    s,c=deck(); minipin(c,740,1360,2.7,'E3B08C'); full(c,270,1350,2.6,'zander',1); [line(c,[(k*20,700+k*110),(130+k*20,700+k*110)],10,'FFFFFF',.7) for k in range(5)]; return out(s)
def wand():
    s,c=bg('4A7AD0','1A2A5A','FFFFFF',al=.3)
    for x,w in((260,'w1'),(810,'w2')): c.save(); c.translate(x,720); c.scale(1.3,1); bust(c,0,0,1.25,w,'a'); c.restore()
    return out(s)
def prall():
    s,c=bg('F6C445','E0622E'); poly(c,'FFFFFF',*[(540+math.cos(k*pi/14)*(560 if k%2 else 380),820+math.sin(k*pi/14)*(560 if k%2 else 380)) for k in range(28)]); c.save(); c.translate(540,880); c.rotate(-.25); bust_kopf(c); c.restore(); return tx(s,T(540,500,'PLATSCH!',160,(176,32,42)))
def bust_kopf(c): c.save(); c.rectangle(-400,-400,800,760); c.clip(); _b(c,0,0,1.3,'zander','o'); c.restore()
def gueltig():
    s,c=bg('2FA06A','0E4A3A','C6FF3D'); losz(c,540,800,1.6,-.04); c.save(); c.translate(560,860); c.rotate(-.2); rgb(c,'1E8A4A'); c.set_line_width(18); rr(c,-340,-95,680,190,24); c.stroke(); rgb(c,'FFFFFF',.85); rr(c,-330,-85,660,170,18); c.fill(); c.select_font_face('Inter Display',0,1); c.set_font_size(140); rgb(c,'1E8A4A'); c.move_to(-c.text_extents('GÜLTIG')[4]/2,50); c.show_text('GÜLTIG'); c.restore(); return out(s)
def hafen():
    s,c=base('7FD0F6','F6D9A0'); ell(c,840,480,90,90,'FFF3A0'); box(c,0,900,W,300,'2F8AC8'); poly(c,'FFFFFF',(420,760),(1100,760),(1100,980),(500,980)); [box(c,560+k*90,640,60,90,'E4EAF4',6) for k in range(6)]; box(c,0,1180,W,800,'C9A86A'); full(c,420,1370,2.6,'zander'); [box(c,x,1200,150,170,h,16) or box(c,x+45,1175,60,30,'3A2A22',8) for x,h in((130,'8A3A2A'),(610,'2A5A8A'))]; return out(s)
def party():
    s,c=saal(); bust(c,290,790,1.2,'dame','h',1); bust(c,800,790,1.2,'toni','h',-1); r=R(9); [box(c,r.uniform(0,W),r.uniform(250,1300),18,28,[GE,'C6FF3D','FF6A8A','6FD0FF'][k%4],4) for k in range(60)]; return out(s)
def mama(): s,c=saal(); glow(c,540,700,700,'FFE9A0',.6); bust(c,290,790,1.2,'dame','h',1); bust(c,800,770,1.25,'kap','h',-1); return out(s)
def maschine():
    s,c=kueche(); box(c,130,430,820,900,'DDE6EE',30); box(c,130,430,820,130,'5A6C86',30); ell(c,540,900,290,290,'8A9AAC'); ell(c,540,900,240,240,'4FB8E8'); [ell(c,440+k*65,900+(k%2)*60,22,110,'FFFFFF') for k in range(4)]; r=R(3); [ell(c,540+r.uniform(-190,190),930+r.uniform(-120,150),18,18,'FFFFFF',.7) for _ in range(26)]; [ell(c,220+k*70,495,22,22,['C6FF3D',GE,RO][k]) for k in range(3)]; ell(c,880,430,90,60,RO); ell(c,760,430,90,60,RO); ell(c,820,430,34,34,'A8262C'); return out(s)
del globals()['brot_scene']; brot_bild=brot_
