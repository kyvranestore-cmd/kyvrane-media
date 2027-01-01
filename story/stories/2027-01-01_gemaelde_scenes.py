from kit import *
WHO.update(juri=dict(skin='DDA583',hair='4A2C1C',top='2C6E8F'),mira=dict(skin='B87A55',hair='1E1410',top='F08A3C',long=1),sander=dict(skin='EFC7A8',hair='D5DAE0',top='6B1F3A',tie='E8C14A',old=1),kom=dict(skin='E6BC9C',hair='7A3A1E',top='3A4250',long=1))
RO='E0383E'; GE='F6C445'; WA='1F7A78'; WD='134E55'; BO='8A5432'
def poly(c,h,*p,a=1): rgb(c,h,a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def box(c,x,y,w,h,col,r=0,a=1): rgb(c,col,a); (rr(c,x,y,w,h,min(r,w/2,h/2)) if r else c.rectangle(x,y,w,h)); c.fill()
def T(x,y,t,sz=60,col='white',an='mm'): return (x,y,t,sz,'Black',col,an)
def tx(s,*it): return text(out(s),list(it))
_b=bust
def bust(c,x,y,s,who,mood='n',look=0):
    box(c,x-250*s,y+690*s,500*s,H,'0A0D16'); _b(c,x,y,s,who,mood,look)
    if who=='juri': box(c,x-112*s,y-142*s,224*s,66*s,'17324F',28*s); box(c,x-122*s,y-86*s,244*s,20*s,'0D1E33',9*s); ell(c,x,y-112*s,18*s,18*s,GE); box(c,x+66*s,y+240*s,84*s,40*s,GE,6*s)
    if who=='mira': box(c,x-110*s,y-136*s,220*s,62*s,'F4D03F',28*s); [ell(c,x+a*s,y-106*s,9*s,9*s,RO) for a in(-70,-25,25,70)]; ell(c,x-116*s,y+4*s,22*s,36*s,'2FC4B2'); ell(c,x+116*s,y+4*s,22*s,36*s,'2FC4B2')
    if who=='sander': line(c,[(x-34*s,y+50*s),(x-10*s,y+44*s),(x+10*s,y+44*s),(x+34*s,y+50*s)],11*s,'D5DAE0')
    if who=='kom': box(c,x-34*s,y+300*s,68*s,80*s,GE,14*s); ell(c,x,y+338*s,18*s,18*s,'B8862A')
def wall(c,col=WA,col2=WD):
    lin(c,0,0,0,1400,(0,col2,1),(.5,col,1),(1,col2,1)); c.rectangle(0,0,W,1400); c.fill()
    box(c,0,1380,W,540,'7A4A2E'); [line(c,[(540+(k-5)*120,1400),(540+(k-5)*330,1920)],5,'4E2E1C') for k in range(11)]; box(c,0,1350,W,34,'E9DFC8')
def talk(a,ma,b,mb,bg='10172B',g='FFC070'):
    s,c=base(bg,'070A14'); glow(c,540,600,800,g,.35); bust(c,290,760,1.25,a,ma,1); bust(c,800,760,1.25,b,mb,-1); return out(s)
# ---------- Das Gemaelde ----------
def man(c,x,y,s,arm=None):
    "kleiner Mann, Fuss x,y, Hoehe 300*s"
    ell(c,x+20*s,y,70*s,10*s,'5B6E93',.5)
    for q in(-1,1): line(c,[(x+q*15*s,y-120*s),(x+q*20*s,y-8*s)],26*s,'20263A')
    poly(c,'2F3B5C',(x-38*s,y-235*s),(x+38*s,y-235*s),(x+56*s,y-95*s),(x-56*s,y-95*s)); line(c,[(x-38*s,y-222*s),(x-56*s,y-140*s)],22*s,'2F3B5C')
    line(c,[(x+36*s,y-222*s)]+([(x+56*s,y-140*s)] if arm is None else [(x+120*s,y-240*s)] if arm=='p' else [(x+80*s,y-250*s),(x+74*s,y-325*s)]),22*s,'2F3B5C')
    if arm=='p': ell(c,x+134*s,y-242*s,13*s,13*s,'D9A27E')
    ell(c,x,y-270*s,24*s,28*s,'D9A27E'); c.save(); rgb(c,'20263A'); c.arc(x,y-278*s,27*s,pi,2*pi); c.fill(); c.restore(); box(c,x-36*s,y-284*s,72*s,9*s,'20263A')
    box(c,x-32*s,y-246*s,64*s,24*s,RO,10*s); poly(c,RO,(x-24*s,y-230*s),(x-4*s,y-230*s),(x-14*s,y-130*s),(x-36*s,y-136*s))
def art(c,x,y,w,h,pos=None):
    "Motiv auf 800x1000 skaliert"
    c.save(); c.rectangle(x,y,w,h); c.clip(); c.translate(x,y); c.scale(w/800,h/1000)
    lin(c,0,0,0,420,(0,'3E5FA8',1),(.6,'E89A78',1),(1,'FBD9A0',1)); c.rectangle(0,0,800,430); c.fill(); ell(c,600,300,52,52,'FFF0C0')
    for a,b in((0,300),(230,250),(480,310),(700,260)): poly(c,'7C8CC0',(a-180,430),(a,b),(a+200,430))
    box(c,0,410,800,600,'E6EDF8'); r=R(5)
    for k in range(22):
        X=(k*41+r.uniform(-10,10))%800; 
        if 330<X<450: continue
        q=r.uniform(.7,1.2); [poly(c,'24504F',(X-34*q,440-j*40*q),(X,350-j*40*q),(X+34*q,440-j*40*q)) for j in range(3)]
    poly(c,'C3CFE6',(370,430),(410,430),(470,640),(700,1000),(120,1000),(330,640)); poly(c,'5C86C9',(0,600),(800,640),(800,715),(0,680))
    poly(c,BO,(318,612),(482,620),(500,712),(300,702)); [line(c,[(310-k*2,625+k*26),(490+k*3,632+k*26)],5,'5A3420') for k in range(4)]
    for X,Y in((306,600),(492,608),(288,690),(514,700)): box(c,X-7,Y-50,14,64,'5A3420')
    line(c,[(306,556),(288,645)],8,'5A3420'); line(c,[(492,562),(514,655)],8,'5A3420')
    for X,Q in((70,1.7),(740,1.9)): box(c,X-14,800,28,90,'4A2C1C'); [poly(c,'1B403F',(X-90*Q,810-j*80*Q),(X,640-j*80*Q),(X+90*Q,810-j*80*Q)) for j in range(3)]; [poly(c,'F4F8FF',(X-28*Q,690-j*80*Q),(X,640-j*80*Q),(X+28*Q,690-j*80*Q)) for j in range(3)]
    if pos==0: man(c,392,520,.34)
    if pos==1: man(c,395,680,.55)
    if pos==2: man(c,400,890,1.05,'p')
    if pos in(3,4):
        c.restore(); c.save(); c.rectangle(x,y,w,h); c.clip(); s=w/800*1.9; X,Y=x+w*.47,y+h*.44
        if pos==4: line(c,[(X+150*s,Y+330*s),(X+180*s,Y+170*s),(X+160*s,Y+20*s)],58*s,'2F3B5C'); ell(c,X+158*s,Y-20*s,34*s,38*s,'DDA583'); [line(c,[(X+(158+a)*s,Y-30*s),(X+(158+a*1.6)*s,Y-84*s)],15*s,'DDA583') for a in(-22,-7,8,23)]
        _w=dict(WHO['juri']); WHO['_m']=dict(_w,top='2F3B5C'); _b(c,X,Y,s,'_m','h' if pos==4 else 'n'); box(c,X-125*s,Y-96*s,250*s,24*s,'20263A',8*s); box(c,X-96*s,Y-160*s,192*s,76*s,'20263A',30*s); box(c,X-84*s,Y+112*s,168*s,58*s,RO,24*s); poly(c,RO,(X-70*s,Y+150*s),(X-10*s,Y+150*s),(X-30*s,Y+330*s),(X-96*s,Y+320*s))
        if pos==3: line(c,[(X+190*s,Y+280*s),(X+225*s,Y+190*s)],50*s,'2F3B5C'); ell(c,X+228*s,Y+176*s,26*s,26*s,'DDA583')
    c.restore()
def frame(c,x,y,w,h,pos=None,t=36):
    box(c,x-t+12,y-t+16,w+2*t,h+2*t,'000000',6,.35); box(c,x-t,y-t,w+2*t,h+2*t,'C9962F',8); box(c,x-t*.7,y-t*.7,w+1.4*t,h+1.4*t,'F0CE6B',6); box(c,x-t*.3,y-t*.3,w+.6*t,h+.6*t,'9A6C1E'); art(c,x,y,w,h,pos)
def pic(pos,day=False):
    s,c=base('1F7A78','134E55'); wall(c,*(('3FA79F','2C8580') if day else (WA,WD))); frame(c,150,300,780,975,pos,44); glow(c,540,420,800,'FFE2A0',.22 if not day else .3); return out(s)
pic0=lambda:pic(0)
pic1=lambda:pic(1)
pic2=lambda:pic(2)
pic3=lambda:pic(3)
pic_wave=lambda:pic(4)
pic_empty=lambda:pic(None,True)
def hall():
    s,c=base(WA,WD); wall(c); frame(c,350,450,380,475,1,26)
    for X in(-120,930): box(c,X,480,270,360,'C9962F',6); box(c,X+20,500,230,320,'B5507A' if X<0 else '4E6FC0'); ell(c,X+135,640,60,80,'F4D9A0')
    poly(c,'FFF0B0',(600,1130),(350,450),(740,450),a=.25); ell(c,540,690,330,300,'FFF0B0',.10)
    for X in(300,790): line(c,[(X,1180),(X,1420)],16,GE); ell(c,X,1170,20,20,GE)
    line(c,[(300,1200),(420,1260),(670,1260),(790,1200)],14,RO); full(c,540,1540,1.5,'juri',1); glow(c,720,1245,110,'FFF6C0',.8); return out(s)
def juri_torch():
    s,c=base('1E4E7A','0C1E3C'); glow(c,540,700,900,'FFD88A',.6); bust(c,540,720,1.7,'juri','o'); box(c,800,1040,90,230,'2A2D33',16); box(c,780,980,130,80,GE,14); glow(c,845,970,330,'FFF3B0',.9); ell(c,845,1130,62,50,'DDA583'); return out(s)
def juri_back():
    s,c=base(WA,WD); wall(c); ell(c,540,760,360,360,'FFF0B0',.35); ell(c,540,760,270,270,'FFF0B0',.35); line(c,[(700,520),(700,1040)],3,'0E3B40',.5); bust(c,300,980,1.15,'juri','o',1); return out(s)
def juri_h():
    s,c=base('D98A2B','7A3A1E'); glow(c,540,700,900,'FFE08A',.5); bust(c,540,720,1.7,'juri','h',1); return out(s)
def monitors():
    s,c=base('22304F','0E1526'); its=[]
    for k in range(6):
        X=80+(k%2)*475; Y=270+(k//2)*345; box(c,X,Y,445,310,'0A0D14',18); box(c,X+18,Y+18,409,274,'2F8F7F'); box(c,X+18,Y+215,409,77,'7A4A2E'); frame(c,X+170,Y+70,90,112,None,8); box(c,X+30,Y+30,110,36,'000000',6,.5); its.append(T(X+85,Y+48,f'KAM {k+1}',24)); its.append(T(X+410,Y+270,'03:07',30,(198,255,61),'rm'))
    return tx(s,*its)
def keys():
    s,c=base('6A4A8A','2C1E48'); hall_=0; door(c,250,300,580,1080,'9A4A3A'); ell(c,770,860,34,34,'3A2414'); glow(c,420,900,420,'FFE08A',.4)
    c.save(); rgb(c,GE); c.set_line_width(20); c.arc(400,760,90,0,2*pi); c.stroke(); c.restore()
    line(c,[(400,850),(400,1180)],36,'F0CE6B'); box(c,400,1090,90,34,'F0CE6B'); box(c,400,1150,70,34,'F0CE6B'); ell(c,400,880,62,62,'F0CE6B'); ell(c,400,880,26,26,'9A4A3A'); return out(s)
def bucket(c,x,y,s,col='3E8FE0'):
    c.save(); rgb(c,'D5DAE0'); c.set_line_width(10*s); c.arc(x,y,120*s,pi,2*pi); c.stroke(); c.restore(); poly(c,col,(x-125*s,y),(x+125*s,y),(x+95*s,y+210*s),(x-95*s,y+210*s)); ell(c,x,y,125*s,26*s,'BFE6FF')
def swamm(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-110,-60,220,120,GE,26); [ell(c,a,b,11,8,'C9962F') for a,b in((-70,-20),(-30,25),(20,-25),(65,15),(-60,30),(50,-35))]; c.restore()
def mira():
    s,c=base('3FA79F','1B5E66'); wall(c,'57BDB0','2C8580'); bust(c,470,690,1.5,'mira','h'); bucket(c,830,1100,1.1); swamm(c,820,1060,.9,-.3); return out(s)
def mira_h():
    s,c=base('E8684A','7A2A3E'); glow(c,540,700,900,'FFD88A',.5); bust(c,540,720,1.7,'mira','h'); return out(s)
def mira_run():
    s,c=base(WA,WD); wall(c); bust(c,540,720,1.6,'mira','o'); bucket(c,220,1120,1); [ell(c,R(k).uniform(80,1000),R(k+50).uniform(320,1300),9,20,'9AD4FF') for k in range(40)]; return out(s)
def mira_red():
    s,c=base('E8A23C','8A4A2E'); glow(c,540,600,900,'FFE8B0',.5); bust(c,540,660,1.5,'mira','o')
    for q in(-1,1):
        X=540+q*300; line(c,[(540+q*330,1480),(X,1180)],100,'F08A3C'); box(c,X-70,1030,140,150,'B87A55',46); [line(c,[(X-52+k*35,1050),(X-62+k*41,930)],32,'B87A55') for k in range(4)]; ell(c,X,1100,58,55,RO); [ell(c,X-60+k*40,960,16,28,RO) for k in range(4)]
    return out(s)
def hamster(c,x,y,s):
    ell(c,x,y,110*s,95*s,'D9924A'); [ell(c,x+q*70*s,y-80*s,28*s,28*s,'D9924A') for q in(-1,1)]; [ell(c,x+q*50*s,y+30*s,46*s,38*s,'F8E6C8') for q in(-1,1)]; [ell(c,x+q*38*s,y-20*s,12*s,14*s,'1A1512') for q in(-1,1)]; ell(c,x,y+10*s,12*s,9*s,'E0788A'); box(c,x-10*s,y+36*s,20*s,22*s,'FFFFFF',4*s); poly(c,RO,(x-50*s,y-95*s),(x+50*s,y-95*s),(x+20*s,y-170*s)); ell(c,x+20*s,y-172*s,14*s,14*s,'FFFFFF')
def _coffee(k):
    s,c=base('F0B04A','B8642E'); box(c,0,1130,W,800,'6B3E26'); box(c,0,1110,W,40,'8A5432')
    its=[]
    if k: glow(c,540,600,620,'FFF3C0',.9); frame(c,350,290,380,475,None,26); ell(c,655,750,40,30,'5A3420',.75); ell(c,655,750,28,20,'C9962F',.8)
    else: box(c,352,262,400,540,'000000',14,.25); box(c,340,250,400,540,'FFFFFF',14); box(c,340,250,400,84,RO,14); hamster(c,540,530,1.05); its.append(T(540,292,'DEZEMBER',56)); [box(c,372+(i%7)*49,670+(i//7)*36,36,24,'C9D2E0',4) for i in range(21)]
    box(c,360,860,360,260,'2A2D33',24); box(c,400,890,280,60,'4A505C',12); ell(c,440,920,14,14,'FF5A4A'); ell(c,490,920,14,14,'C6FF3D'); box(c,470,1030,130,90,'FFFFFF',14); box(c,520,960,30,60,'6B3E26'); return tx(s,*its)
coffee=lambda:_coffee(0)
coffee2=lambda:_coffee(1)
def hair():
    s,c=base(WA,WD); wall(c); t=150; box(c,-20,330,700,1100,'C9962F'); box(c,-20,370,660,1100,'F0CE6B'); box(c,-20,440,590,1100,'9A6C1E'); art(c,-620,460,1170,1460,None); glow(c,720,740,420,'FFF3C0',.6)
    rgb(c,'2A1408'); c.set_line_width(9); c.move_to(560,800); c.curve_to(680,690,740,830,900,720); c.stroke(); tape(c,570,800,.3); tape(c,890,724,-.3); return out(s)
def magic():
    s,c=base('7A2A6E','2C0E3A'); [poly(c,'C23A52' if k%2 else 'A02A44',(k*108,0),(k*108+108,0),(k*108+108,1250),(k*108,1250)) for k in range(10)]; box(c,0,1250,W,700,'6B3E26'); ell(c,540,1000,620,420,'FFF0B0',.18)
    for X in(210,600): box(c,X,820,270,290,'2F6FD0',10); box(c,X+16,836,238,258,'4A8FF0',8); ell(c,X+135,965,46,46,GE); box(c,X+20,1110,26,150,'3A2414'); box(c,X+220,1110,26,150,'3A2414')
    c.save(); c.translate(150,930); c.rotate(-pi/2); c.scale(.8,.8); ell(c,0,0,98,118,'DDA583'); rgb(c,'4A2C1C'); c.arc(0,-20,104,pi,2*pi); c.fill(); [ell(c,q*36,8,11,13,'1A1512') for q in(-1,1)]; line(c,[(-26,62),(26,62)],8,'7A2E2A'); c.restore()
    for Y in(900,1000): box(c,870,Y-28,70,52,'20263A'); box(c,930,Y-62,44,90,'101218',14)
    box(c,500,640,80,70,'8A5432',12); poly(c,'D5DAE0',(505,710),(575,710),(560,1190),(520,1190)); [poly(c,'D5DAE0',(575-k*.3,710+k*24),(592,722+k*24),(574-k*.3,734+k*24)) for k in range(19)]
    return out(s)
def talk_s(): return talk('juri','o','sander','h','3E5FA8','FFD88A')
def talk_m(): return talk('juri','o','mira','h','B8642E','FFE08A')
def duo():
    s,c=base('E8684A','7A2A3E'); glow(c,540,600,900,'FFE08A',.45); bust(c,290,760,1.25,'juri','n',1); bust(c,800,760,1.25,'mira','n',-1); return out(s)
def _sa(m,bg,g='FFE08A'):
    s,c=base(bg,'1A1030'); glow(c,540,650,900,g,.5); bust(c,540,720,1.7,'sander',m); return s,c
sander_h=lambda:out(_sa('h','3E6FA8')[0])
sander_o=lambda:out(_sa('o','D9822B')[0])
def sander_a():
    s,c=_sa('a','B83A3E'); line(c,[(900,1500),(820,1180)],120,'6B1F3A'); ell(c,800,1100,76,70,'EFC7A8'); line(c,[(790,1090),(770,960)],38,'EFC7A8'); return out(s)
def sander_scream():
    s,c=_sa('o','E0383E','FFF0A0'); ell(c,540,850,62,86,'5A1F1C'); ell(c,540,900,36,26,'E0788A')
    for q in(-1,1): line(c,[(540+q*420,1500),(540+q*360,1000)],110,'6B1F3A'); ell(c,540+q*355,940,66,74,'EFC7A8'); [line(c,[(540+q*355-45+k*30,920),(540+q*355-60+k*40,810)],28,'EFC7A8') for k in range(4)]
    return out(s)
def katalog():
    s,c=base('E8A23C','A85A2E'); box(c,60,420,960,880,'7A2A3E',16); box(c,80,400,460,870,'FBF5E6',10); box(c,540,400,460,870,'F4ECD8',10); line(c,[(540,400),(540,1270)],6,'B8A888'); frame(c,130,480,360,450,None,14); [box(c,600,620+k*52,340 if k%3 else 250,16,'39435F',0,.6) for k in range(11)]
    return tx(s,T(770,500,'WINTERWEG',58,DK),T(770,565,'Ohne Figur',40,(194,58,66)),T(310,1010,'Tafel 1',40,DK))
def report():
    s,c=base('3FA79F','1B5E66'); box(c,0,1200,W,800,'8A5432'); paper(c,160,300,760,940,-.03); line(c,[(600,1080),(880,830)],30,'2F6FD0'); line(c,[(600,1080),(628,1054)],30,GE); ell(c,860,870,70,62,'DDA583'); rgb(c,'1E3FA8'); c.set_line_width(8); c.move_to(300,1090); c.curve_to(350,980,380,1170,430,1060); c.curve_to(470,1010,500,1140,590,1080); c.stroke()
    return tx(s,T(530,400,'BERICHT',80,DK),T(530,530,'Der Mann',62,(40,60,120)),T(530,620,'im Bild',62,(40,60,120)),T(530,710,'bewegt sich.',62,(40,60,120)),T(380,980,'Juri',44,(90,90,100)))
def shoe():
    s,c=base('F08A5C','8E3A5A'); glow(c,540,800,800,'FFE8B0',.5); box(c,420,430,210,520,'20263A',24); box(c,438,450,174,480,'5FC4F0',14); ell(c,525,500,14,14,'20263A')
    c.save(); rgb(c,'2A2D33'); c.move_to(230,760); c.curve_to(260,880,640,860,660,760); c.curve_to(700,960,960,980,980,1130); c.line_to(980,1180); c.line_to(200,1180); c.curve_to(200,1000,240,900,230,760); c.fill(); c.restore(); box(c,190,1170,800,62,'F4F1E8',24); [line(c,[(640+k*50,880+k*34),(720+k*46,850+k*38)],14,'FFFFFF') for k in range(4)]
    return tx(s,T(340,1060,'47',110,(246,196,69)))
def knock():
    s,c=base(WA,WD); wall(c); line(c,[(640,340),(640,1350)],5,'0E3B40'); box(c,0,300,W,26,'E9DFC8'); line(c,[(300,1500),(560,930)],150,'2C6E8F'); box(c,500,760,210,190,'DDA583',60); [line(c,[(530+k*50,800),(540+k*50,870)],40,'C98E6C') for k in range(4)]
    c.save(); rgb(c,GE); c.set_line_width(14)
    for r_ in(190,260,330): c.arc(620,780,r_,-1.2,.2); c.stroke()
    c.restore(); return tx(s,T(350,560,'TOCK',120,(246,196,69)),T(240,720,'TOCK',80,(255,255,255)))
def secret():
    s,c=base(WA,WD); wall(c); box(c,380,330,460,1050,'0E0A10'); glow(c,610,900,520,'FFB04A',1); poly(c,'2C9490',(840,330),(1010,250),(1010,1480),(840,1380)); line(c,[(1010,250),(1010,1480)],10,'0E3B40'); [box(c,410+k*18,1220-k*70,400-k*36,40,'8A5432') for k in range(5)]; full(c,250,1540,1.6,'juri',1); return out(s)
def stairs():
    s,c=base('5A3A6E','1E1230'); glow(c,540,1150,800,'FFB04A',.8)
    for k in range(9): w=1000-k*80; box(c,540-w/2,330+k*105,w,105,['8A5432','7A4A2E'][k%2]); box(c,540-w/2,330+k*105,w,16,'C98A52')
    box(c,360,1275,360,120,'FFD88A'); [line(c,[(60+q,300),(330+q*.3,1380)],18,'3A2414') for q in(0,)]; line(c,[(1020,300),(750,1380)],18,'3A2414'); return out(s)
def _shop(c): box(c,0,0,W,H,'D9923C'); [line(c,[(0,k*130),(W,k*130)],6,'B8742A') for k in range(11)]; box(c,0,1330,W,600,'7A4A2E'); glow(c,540,420,700,'FFF0B0',.5)
def workshop():
    s,c=base('D9923C','7A4A2E'); _shop(c); line(c,[(200,1330),(330,330),(460,1330)],20,'5A3420'); frame(c,170,430,340,425,2,10); box(c,560,1040,500,40,'5A3420'); box(c,590,1080,30,270,'5A3420'); box(c,990,1080,30,270,'5A3420')
    for k,q in enumerate((RO,'3E8FE0',GE)): box(c,600+k*110,940,84,100,'E9ECEF',8); ell(c,642+k*110,940,42,14,q)
    box(c,940,900,80,140,'5FC4F0',8); [line(c,[(980+a,920),(980+a*2.2,780)],12,'8A5432') for a in(-14,0,14)]
    box(c,620,460,340,390,'FFFFFF',6); c.save(); c.rectangle(645,485,290,290); c.clip(); box(c,645,485,290,290,'9AD4FF'); _bb(c,790,620,.75,'juri','h'); c.restore(); tape(c,790,460,.05); return tx(s,T(790,812,'JURI',50,DK))
def _bb(c,x,y,s,w,m): _b(c,x,y,s,w,m); box(c,x-112*s,y-142*s,224*s,66*s,'17324F',28*s); box(c,x-122*s,y-86*s,244*s,20*s,'0D1E33',9*s)
def form():
    s,c=base('E8684A','7A2A3E'); paper(c,110,270,860,1060,.015); box(c,170,890,740,210,'FFE08A',12)
    L=lambda y,a,b,col=DK:[T(180,y,a,38,(110,110,120),'lm'),T(180,y+62,b,62,col,'lm')]
    return tx(s,T(540,365,'VERSICHERUNG',76,(194,58,66)),*L(470,'Schaden','8.000.000 EURO'),*L(630,'Was','Gemälde gestohlen'),*L(780,'Täter','Der Nachtwächter')[0:1],T(400,780,'Nachtwächter',62,DK,'lm'),*L(940,'Wann','MORGEN, 3:07 UHR',(194,58,66)),T(180,1190,'Unterschrift: Sander',46,(30,63,168),'lm'))
def kiste(c,x,y,w,h,lid=0):
    box(c,x,y,w,h,'C98A4A',6); n=max(3,int(h//90)); [box(c,x+8,y+8+k*(h-8)/n,w-16,(h-8)/n-10,'DDA060' if k%2 else 'D2964F',4) for k in range(n)]
    for X in(x,x+w-50): box(c,X,y,50,h,'9A6230',4)
    [ell(c,X,Y,8,8,'3A2414') for X in(x+25,x+w-25) for Y in(y+30,y+h-30)]
def crate():
    s,c=base('D9923C','7A4A2E'); _shop(c); [box(c,700+k*60,1000-k*130,420,340,'8A5432') for k in range(5)]; kiste(c,130,900,720,440); poly(c,'B8803E',(110,890),(870,700),(880,740),(120,930)); box(c,250,850,420,50,'1A0F0A'); return out(s)
def spalt():
    s,c=base('D9923C','7A4A2E'); _shop(c); bust(c,540,720,1.35,'sander','h',1); box(c,690,660,64,170,'14171F',14); line(c,[(880,1400),(820,1000),(735,800)],90,'6B1F3A'); ell(c,730,770,52,48,'EFC7A8')
    box(c,0,0,W,430,'3A2414'); box(c,0,1040,W,900,'3A2414'); [box(c,0,y,W,8,'24140A') for y in(130,290,1180,1340,1500,1660,1820)]; box(c,0,400,W,34,'6B4428'); box(c,0,1034,W,34,'6B4428'); return out(s)
def inside(n=0):
    s,c=base('5A3420','24140A'); [box(c,0,240+k*170,W,160,'7A4A2E' if k%2 else '6B3E26') for k in range(7)]; glow(c,540,760,620,'FFB04A',.5); _bb(c,540,800,1.5,'juri','o' if n else 'n'); box(c,166,1780,750,300,'0A0D16'); box(c,0,430,W,70,'3A2414') if not n else None
    if n:
        box(c,0,430,W,90,'3A2414')
        for k,X in enumerate((150,400,680,930)): poly(c,'D5DAE0',(X-13,520),(X+13,520),(X,640)); glow(c,X,600,110,'FFF0B0',.6)
    return out(s)
inside_n=lambda:inside(1)
def label():
    s,c=base('3E8FE0','1E4E9A'); ell(c,830,420,90,90,'FFE08A'); box(c,0,1000,W,300,'2F6FC0'); poly(c,RO,(560,830),(1120,830),(1120,1010),(640,1010)); box(c,800,650,200,180,'FFFFFF'); [ell(c,840+k*60,740,18,18,'3E8FE0') for k in range(3)]; box(c,0,1190,W,800,'6A7080'); kiste(c,120,640,700,600); c.save(); c.translate(470,930); c.rotate(-.05); box(c,-270,-120,540,240,'FFFFFF',8); c.restore()
    return tx(s,T(470,880,'NACH',56,DK),T(470,965,'BRASILIEN',88,(194,58,66)))
def stapler():
    s,c=base('5FB4E8','2A6AA0'); box(c,0,1260,W,700,'6A7080'); box(c,620,820,380,330,GE,30); box(c,660,560,280,280,'F6C445',20); box(c,690,590,220,210,'BFE6FF',10); box(c,560,430,44,780,'3A4250'); [ell(c,X,1200,88,88,'20263A') or ell(c,X,1200,38,38,'D5DAE0') for X in(700,930)]; box(c,90,1000,500,30,'3A4250'); c.save(); c.translate(320,830); c.rotate(-.07); kiste(c,-220,-170,440,330); c.restore()
    [line(c,[(60+k*30,560+k*36),(20+k*30,620+k*36)],10,'FFFFFF') for k in range(3)]; _b(c,800,720,.5,'mira','n'); box(c,650,830,300,120,GE); return out(s)
def burst():
    s,c=base('F6C445','D9662B'); [poly(c,'FFF0A0',(540,760),(540+1400*math.cos(a),760+1400*math.sin(a)),(540+1400*math.cos(a+.13),760+1400*math.sin(a+.13))) for a in np.arange(0,6.2,.35)]; kiste(c,210,430,660,300); _bb(c,540,940,1.1,'juri','o'); box(c,266,1690,548,300,'0A0D16'); r=R(9)
    for k in range(9): c.save(); a=k*.7+.4; c.translate(540+430*math.cos(a),880+330*math.sin(a)); c.rotate(a*2); box(c,-90,-20,180,40,'C98A4A',4); c.restore()
    return tx(s,T(540,1310,'KRACH!',130,(224,56,62)))
def mira_paint():
    s,c=base('D9923C','7A4A2E'); _shop(c); frame(c,90,360,500,625,2,20); bust(c,820,720,1.15,'mira','n',-1); line(c,[(760,1180),(520,850)],70,'F08A3C'); ell(c,505,835,40,38,'B87A55'); line(c,[(540,860),(400,740)],14,'5A3420'); ell(c,395,736,16,16,RO); return out(s)
def _spg(x,y,k,who=True,drip=False):
    s,c=base(WA,WD); wall(c,'57BDB0','2C8580'); frame(c,90,300,640,800,2,36); 
    if k: c.save(); rgb(c,'E6EDF8',.92); c.set_line_width(150); c.set_line_cap(1); c.rectangle(90,300,640,800); c.clip(); c.move_to(230,960); c.curve_to(300,860,480,1000,x,y); c.stroke(); c.restore()
    line(c,[(1050,1420),(x+70,y+40)],120,'F08A3C'); ell(c,x+40,y+20,74,66,'B87A55'); swamm(c,x-20,y,1.05,-.2); [ell(c,x-60+j*45,y+110+j%2*50,9,17,'9AD4FF') for j in range(4)]; return s,c
sponge=lambda:out(_spg(560,800,1)[0])
wiped=sponge
sponge_near=lambda:out(_spg(800,800,0)[0])
def sponge_go():
    s,c=base('3E6FA8','1E2E5C'); glow(c,540,700,900,'FFE08A',.4); bust(c,440,720,1.5,'mira','h',1); line(c,[(640,1500),(840,1000)],120,'F08A3C'); ell(c,850,960,72,66,'B87A55'); swamm(c,850,870,1.1,.15); [ell(c,790+j*45,990+j%2*60,9,18,'9AD4FF') for j in range(4)]; return out(s)
def phone():
    s,c=base('7A5AB0','2E1E5A'); glow(c,540,780,700,'FFC0E0',.4); c.save(); c.translate(540,790); c.rotate(.2); box(c,-220,-420,440,840,'14171F',50); box(c,-195,-390,390,780,'3A4250',30); r=R(4)
    for k in range(13): a=k*.5; line(c,[(0,0),(130*math.cos(a),130*math.sin(a)),(190*math.cos(a+.2),300*math.sin(a+.2))],5,'DDE6F4',.8)
    c.restore(); return out(s)
def hands():
    s,c=base('7A2A6E','2C0E3A'); glow(c,300,620,520,'FFE08A',.7)
    for X,Y,q in((300,720,0),(790,1010,1)): line(c,[(X+(-60 if not q else 60),Y+560),(X,Y+120)],130,'20263A'); box(c,X-80,Y+70,160,50,'FFFFFF',10); box(c,X-95,Y-90,190,180,'FFFFFF',60); [line(c,[(X-68+k*45,Y-50),(X-90+k*60,Y-(190 if not q else 80))],42,'FFFFFF') for k in range(4)]
    for k in range(7): a=-2.6+k*.35; line(c,[(300+260*math.cos(a),640+260*math.sin(a)),(300+320*math.cos(a),640+320*math.sin(a))],12,GE)
    ell(c,790,905,52,52,RO); return tx(s,T(300,1210,'Alle schauen hier',44,(246,196,69)) if 0 else T(800,760,'?',150,(246,196,69)))
def police():
    s,c=base('2A3E8A','101A48'); wall(c,'3E5FC0','22306E'); box(c,230,330,620,1050,'BFD8FF'); glow(c,120,560,560,'3E8FFF',.9); glow(c,980,560,560,'FF4A5A',.7); bust(c,760,700,1.15,'sander','a',-1); bust(c,360,800,1.3,'kom','n'); return out(s)
def _cf(a,b,bg):
    s,c=base(bg,'14203C'); glow(c,540,800,800,'FFE8B0',.5); line(c,[(-60,1180),(270,880)],170,a[0]); line(c,[(1140,1180),(810,880)],170,b[0])
    for X,k in((330,a[1]),(750,b[1])): box(c,X-95,720,190,190,k,70); [line(c,[(X-60+j*40,760),(X-60+j*40,650)],36,k) for j in range(4)]
    c.save(); c.set_line_width(34); rgb(c,'D5DAE0')
    for X in(285,795): c.save(); c.translate(X,905); c.scale(1,.55); c.arc(0,0,125,0,2*pi); c.restore(); c.stroke()
    c.restore(); [ell(c,425+k*46,935+18*math.sin(k*pi/5)*1.5,28,17,'AEB6C2') for k in range(6)]; return out(s)
cuffs=lambda:_cf(('2C6E8F','DDA583'),('3A4250','E6BC9C'),'3E8FC8')
cuff_s=lambda:_cf(('6B1F3A','EFC7A8'),('3A4250','E6BC9C'),'D9822B')
def dark():
    s,c=base('05060C','020308')
    for X,Y in((260,640),(740,560),(520,960)): [ell(c,X+q*42,Y,30,24,'FFFFFF') or ell(c,X+q*42+6,Y,13,15,'05060C') for q in(-1,1)]
    return tx(s,T(540,1240,'03:07',110,(255,90,74)))
def nail():
    s,c=base(WA,WD); wall(c); glow(c,540,700,760,'FFE2A0',.35); box(c,190,320,700,880,'5FC4B8',0,.35); ell(c,540,480,20,20,'D5DAE0'); line(c,[(540,480),(560,500)],12,'8A929E'); box(c,800,1230,170,90,'F4F1E8',6); return tx(s,T(885,1275,'8 MIO.',40,DK))
def remote():
    s,c=base('B83A6E','4A1230'); box(c,0,300,W,1700,'6B1F3A'); [line(c,[(k*120,300),(k*120-200,1920)],4,'541629') for k in range(12)]; line(c,[(1000,420),(740,640)],200,'541629'); line(c,[(1000,420),(740,640)],184,'84284A'); box(c,380,560,300,420,'2A2D33',36); ell(c,530,690,70,70,RO); glow(c,530,690,200,'FF6A5A',.7); [ell(c,470+k*60,830,20,20,'8A929E') for k in range(3)]; box(c,520,560,230,170,'EFC7A8',60); ell(c,540,690,40,60,'EFC7A8'); box(c,200,900,680,500,'7E2848',30); line(c,[(200,930),(880,930)],14,GE); return out(s)
def slot():
    s,c=base(WA,WD); box(c,0,0,W,820,'3FA79F'); box(c,0,820,W,60,'E9DFC8'); box(c,0,880,W,1100,'5A4636'); [box(c,(k%6)*190-60*(k//6%2),890+(k//6)*80,176,68,'6E5644',6) for k in range(42)]; box(c,300,800,480,620,'1E1410'); c.save(); c.translate(540,800); c.rotate(.06); frame(c,-170,-260,340,425,None,18); c.restore(); box(c,0,830,300,50,'E9DFC8'); box(c,780,830,300,50,'E9DFC8')
    for X in(230,850): line(c,[(X,500),(X,690)],22,GE); poly(c,GE,(X-44,680),(X+44,680),(X,760))
    return tx(s,T(160,1290,'KELLER',60))
def house():
    s,c=base('3E5FA8','F0A070'); ell(c,860,380,70,70,'FFF0C0'); box(c,0,1250,W,700,'4E8A4A'); box(c,70,560,940,700,'F0DCB8'); poly(c,'B8503A',(30,560),(1050,560),(900,410),(180,410))
    for i in range(7):
        for j in range(5):
            if j==4 and i==3: continue
            box(c,115+i*125,600+j*128,84,90,'FFD86A' if (i*3+j)%4 else '3E6FA8',6)
    box(c,480,1090,120,170,'7A4A2E',8); return tx(s,T(540,800,'?',420,(224,56,62)))
def chase():
    s,c=base('E8684A','7A2A3E'); wall(c,'F08A5C','B8503A'); [box(c,60+k*350,480,240,300,'C9962F',6) or box(c,80+k*350,500,200,260,['3E8FE0','57BDB0','B5507A'][k]) for k in range(3)]
    for x,w,a in((860,'sander',1),(480,'kom',1),(300,'juri',1),(130,'mira',1)): c.save(); c.translate(x,1340); c.rotate(.13); full(c,0,0,1.7 if w!='sander' else 1.9,w,a); c.restore()
    [line(c,[(620,900+k*90),(740,900+k*90)],10,'FFFFFF',.8) for k in range(4)]; return out(s)
def office(k=0):
    s,c=base('5A3A8A','2E1A50'); box(c,0,0,W,1400,'6A4AA0'); [box(c,k_*120,0,50,1400,'7A5AB0') for k_ in range(10)]; box(c,0,1400,W,600,'3A2414')
    if k: glow(c,540,660,700,'FFF0B0',.6); frame(c,250,300,580,725,2,36); c.save(); c.translate(900,1290); c.rotate(.4); box(c,-170,-120,340,300,'C9962F',6); box(c,-145,-95,290,250,'E8A23C'); c.restore()
    else: box(c,214,264,652,797,'C9962F',8); box(c,250,300,580,725,'E8A23C'); c.save(); c.rectangle(250,300,580,725); c.clip(); _b(c,540,590,1.25,'sander','h'); line(c,[(498,652),(530,645),(550,645),(582,652)],13,'D5DAE0'); c.restore()
    box(c,120,1180,840,60,'8A5432',8); box(c,160,1240,760,240,'6B3E26'); return out(s)
office2=lambda:office(1)
def expo():
    s,c=base('FBF0DC','E8C89A'); box(c,0,0,W,1380,'FBE8C8'); box(c,0,1380,W,600,'C98A52'); frame(c,310,430,460,575,2,28); glow(c,540,500,500,'FFFFFF',.3); full(c,200,1400,1.55,'mira',1); full(c,850,1400,1.5,'juri'); full(c,990,1390,1.35,'kom'); [line(c,[(k*120,250),(k*120+60,310+k%2*20),(k*120+120,250)],6,RO) for k in range(9)]
    return tx(s,T(540,360,'MIRA: WINTERWEG',60,(194,58,66)))
