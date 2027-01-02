from kit import *
ANIM=True
WHO.update(nele=dict(skin='EDBE98',hair='E8B84A',top='E0383E',long=1),fiete=dict(skin='E6B08C',hair='F2F4F6',top='2F8FC4',old=1),kessel=dict(skin='EBA77E',hair='1E1614',top='F7F4EC',tie='C23AA0'),wach=dict(skin='8A5638',hair='17120F',top='24406E'),schr=dict(skin='F0D0B4',hair='8A5A34',top='5C6B4A',tie='2A2D33',glass=1),rosa=dict(skin='EFCDB4',hair='E9ECEF',top='2E8A5E',long=1),aukt=dict(skin='B87A55',hair='1E1410',top='4A2A6E',long=1,glass=1))
RO='E0383E'; GE='F6C445'; BL='2FA8DC'; GR2='4FA84A'
def poly(c,h,*p,a=1): rgb(c,h,a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def box(c,x,y,w,h,col,r=0,a=1): rgb(c,col,a); (rr(c,x,y,w,h,min(r,w/2,h/2)) if r else c.rectangle(x,y,w,h)); c.fill()
def T(x,y,t,sz=60,col='white',an='mm'): return (x,y,t,sz,'Black',col,an)
def tx(s,*it): return text(out(s),list(it))
_b=bust
def bust(c,x,y,s,who,mood='n',look=0):
    y+=wob(.45,7*s,len(who)); x+=wob(.23,5*s,len(who))
    box(c,x-250*s,y+690*s,500*s,H,'0A0D16'); _b(c,x,y,s,who,mood,look)
    if who=='nele': line(c,[(x-40*s,y+150*s),(x,y+300*s),(x+40*s,y+150*s)],7*s,'FFFFFF'); box(c,x-26*s,y+290*s,56*s,34*s,GE,14*s); box(c,x-112*s,y-140*s,224*s,60*s,'FFFFFF',28*s); box(c,x-120*s,y-88*s,240*s,18*s,RO,9*s)
    if who=='fiete': box(c,x-106*s,y-136*s,212*s,92*s,'1E6FB8',46*s); box(c,x-106*s,y-74*s,212*s,16*s,'FFFFFF',8*s); [line(c,[(x+q*44*s,y+36*s),(x+q*8*s,y+44*s)],20*s,'F2F4F6') for q in(-1,1)]
    if who=='kessel': line(c,[(x-30*s,y+48*s),(x+30*s,y+48*s)],10*s,'1E1614'); [line(c,[(x-70*s+k*35*s,y-112*s+abs(k-2)*8*s),(x-50*s+k*35*s,y-88*s)],7*s,'5A4A44') for k in range(5)]; box(c,x+104*s,y+230*s,66*s,40*s,'C23AA0',5*s)
    if who=='wach': box(c,x-112*s,y-142*s,224*s,66*s,'14233F',28*s); box(c,x-122*s,y-86*s,244*s,20*s,'0A1222',9*s); ell(c,x,y-112*s,17*s,17*s,'D5DAE0'); box(c,x+66*s,y+240*s,84*s,40*s,GE,6*s)
    if who=='rosa': ell(c,x,y-84*s,190*s,34*s,RO); box(c,x-104*s,y-200*s,208*s,120*s,RO,50*s); box(c,x-106*s,y-116*s,212*s,24*s,'8E1E28'); ell(c,x+84*s,y-130*s,28*s,28*s,GE); [ell(c,x+k*30*s,y+(150+10*(2-abs(k)))*s,13*s,13*s,'FFFFFF') for k in(-2,-1,0,1,2)]
def por(who,m,bg,g='FFF0B0',arm=0,look=0,hand=None):
    s,c=base(bg,'1A1030'); glow(c,540,650,900,g,.5); bust(c,540,720,1.65,who,m,look)
    if arm: col=WHO[who]['top']; c.save(); c.translate(0,620*(1-kl(.05,.4,back))+wob(2.2,6)); line(c,[(905,1500+700),(880,960)],130,col); ell(c,875,870,74,80,WHO[who]['skin']); [line(c,[(830+k*30,850),(818+k*38,740)],27,WHO[who]['skin']) for k in range(4)]; c.restore()
    return s,c
P=lambda *a,**k:(lambda:out(por(*a,**k)[0]))
kessel_h=P('kessel','h','D9822B'); kessel_a=P('kessel','a','C8283A',arm=1); fiete_a=P('fiete','a','2FA8A0'); fiete_h=P('fiete','h','3EA85A'); fiete_o=P('fiete','o','6A4AA8'); nele_h=P('nele','h','2F8FC4'); nele_o=P('nele','o','3A4FA0'); wach_n=P('wach','n','5A7FB8'); wach_a=P('wach','a','B8622A'); wach_h=P('wach','h','3EA85A'); rosa=P('rosa','h','4A5FC0',arm=1); rosa_h=P('rosa','h','E87A9A'); auktion=P('aukt','n','D9922B')
def wach_funk():
    s,c=por('wach','n','B8622A'); line(c,[(930,1500),(760,1010)],120,'24406E'); box(c,690,820,90,190,'14171F',16); box(c,706,720,16,110,'14171F'); ell(c,745,960,62,56,'8A5638'); return out(s)
def sky(c,y=1000): lin(c,0,0,0,y,(0,'3FA8EC',1),(1,'CDEEFF',1)); c.rectangle(0,0,W,y); c.fill(); ell(c,860,330,80,80,'FFE87A'); [ell(c,(X+a*50+Z.t*26)%1300-60,Y+abs(a)*12,62,40,'FFFFFF',.9) for X,Y in((240,340),(620,480)) for a in(-1,0,1)]
def _pool(c):
    sky(c,800); [ell(c,k*150,780,110,130,'3E8E44') for k in range(9)]; box(c,0,800,W,1200,'8ED070'); poly(c,'EFE7D2',(90,920),(990,920),(1180,1420),(-100,1420)); poly(c,BL,(150,950),(930,950),(1090,1380),(-10,1380)); [line(c,[(540+(k-2)*150,955),(540+(k-2)*215,1375)],6,'FFFFFF',.6) for k in range(1,4)]; [line(c,[(150+(k*211+j*90)%760+wob(.5,26,k+j)+q_*24,1000+j*62+(q_%2)*9) for q_ in range(4)],6,'FFFFFF',.55) for j in range(6) for k in range(3)]
    line(c,[(800,930),(800,520)],26,'D5DAE0'); line(c,[(880,930),(880,520)],26,'D5DAE0'); [line(c,[(800,560+k*60),(880,560+k*60)],12,'D5DAE0') for k in range(6)]; box(c,600,505,300,26,RO,8)
def pool():
    V[0]=0
    s,c=base('3FA8EC','8ED070'); _pool(c); box(c,90,560,440,140,'1E6FB8',16); [box(c,X,690,18,190,'5A3420') for X in(150,450)]; return tx(s,T(310,632,'FREIBAD',86))
def coin(c,x,y,r=26,col='E8B030'): ell(c,x,y,r,r,'A8761A'); ell(c,x-2,y-3,r*.84,r*.84,col); line(c,[(x-r*.2,y-r*.35),(x-r*.2,y+r*.35)],r*.2,'A8761A')
def pig(c,x,y,s,col='F29AB0'):
    [box(c,x+a*s-14*s,y+50*s,30*s,50*s,'D97A94',8*s) for a in(-60,-20,30,64)]; ell(c,x,y,110*s,78*s,col); ell(c,x+92*s,y-8*s,50*s,46*s,col); poly(c,'D97A94',(x+70*s,y-44*s),(x+96*s,y-84*s),(x+108*s,y-38*s)); ell(c,x+128*s,y+4*s,20*s,24*s,'D97A94'); ell(c,x+98*s,y-14*s,8*s,9*s,'1A1512'); box(c,x-34*s,y-76*s,60*s,12*s,'5A2430',5*s)
def safe():
    s,c=base('E8A23C','A85A2E'); [box(c,k*216,0,108,1400,'F0B85A') for k in range(5)]; box(c,0,1300,W,700,'7A4A2E'); box(c,250,430,640,820,'4A5568',24); box(c,300,480,540,720,'14171F',10); box(c,300,820,540,18,'4A5568'); poly(c,'6A7890',(250,430),(60,330),(60,1350),(250,1250)); ell(c,140,820,56,76,'D5DAE0'); ell(c,140,820,24,34,'4A5568'); coin(c,620,1180,30); return tx(s,T(570,660,'LEER!',130,(255,90,74)))
def pigs():
    s,c=base('3EB0A0','1E6A70'); glow(c,540,700,800,'FFF0B0',.5); box(c,0,1120,W,900,'8A5432'); r=R(3); [pig(c,X,Y-abs(wob(1.3,34,X)),q,k) for X,Y,q,k in((250,820,1.3,'F29AB0'),(760,800,1.5,'F6C445'),(480,1000,1.5,'8AC8F0'),(860,1040,1.1,'F29AB0'))]; [coin(c,r.uniform(60,1020),r.uniform(1100,1220),30) for _ in range(20)]; return tx(s,T(540,480,'41.000 €',170,(255,232,120)))
def kessel_zaun():
    V[0]=0
    s,c=base('3FA8EC','8ED070'); _pool(c); bust(c,540,760,1.4,'kessel','h'); [line(c,[(k*120-20,620),(k*120-20,1500)],16,'C9D2DC') for k in range(10) if k not in(4,5)]; line(c,[(0,1180),(W,1180)],16,'C9D2DC'); return out(s)
def spur():
    s,c=base('6FC05A','3E8E44'); r=R(5); [line(c,[(x,y),(x+6,y-34)],7,'4FA040') for x,y in zip(r.uniform(0,1080,200),r.uniform(250,1900,200))]; [coin(c,540+300*math.sin(k*.75)*(.3+k/12),400+k*105,(20+k*5)*max(.01,back((Z.t-.18*(8-k))/.25))) for k in range(9) if Z.t>.18*(8-k)]; return out(s)
V=[0]
def road(c,y=900):
    sky(c,y); box(c,0,y-60,W,80,'4FA84A'); box(c,0,y,W,1100,'5A6270'); [poly(c,'FFFFFF',(k*260-60-o,y+230),(k*260+90-o,y+230),(k*260+80-o,y+258),(k*260-80-o,y+258)) for o in [(Z.t*V[0])%260] for k in range(7)]; [ell(c,(k*190-Z.t*V[0]*.3)%1330-120,y-70,70,60,'3E8E44') for k in range(7)]
def wheel(c,x,y,r=80):
    ell(c,x,y,r,r,'1A1E26'); ell(c,x,y,r*.5,r*.5,'D5DAE0'); a=Z.t*V[0]/60; line(c,[(x-math.cos(a)*r*.4,y-math.sin(a)*r*.4),(x+math.cos(a)*r*.4,y+math.sin(a)*r*.4)],r*.14,'6A7078')
def lkw(c,x,y,s,pigs_=True):
    c.save(); c.translate(x,y+(wob(3.3,5*s) if V[0] else 0)); c.scale(s,s); box(c,-330,-60,470,70,'8A2A3A',8); [pig(c,X,-110,.62,k) for X,k in((-250,'F29AB0'),(-120,GE),(10,'8AC8F0'))] if pigs_ else 0; box(c,-330,-90,470,60,'B83A4A',6); poly(c,'B83A4A',(140,20),(140,-280),(290,-280),(370,-130),(390,20)); poly(c,'BFE6FF',(170,-250),(275,-250),(338,-130),(170,-130)); wheel(c,-210,20,62); wheel(c,260,20,62); c.restore()
def van():
    V[0]=700
    s,c=base('3FA8EC','5A6270'); road(c); lkw(c,300+kl(0,2.5)*330,1080,1.15); [ell(c,90-k*30,1080-k*26,50+k*14,36+k*10,'FFFFFF',.5) for k in range(3)]; return out(s)
def maeher():
    V[0]=520
    s,c=base('3FA8EC','5A6270'); road(c); lkw(c,860+wob(.3,70),850,.42); box(c,210,980,400,120,GR2,24); box(c,470,880,150,110,GR2,20); box(c,250,920,130,70,'14171F',14); line(c,[(470,900),(420,830)],14,'14171F'); ell(c,412,826,36,20,'14171F'); full(c,330,1010+wob(6,4),1.25,'nele',1); wheel(c,290,1110,82); wheel(c,560,1120,64); [line(c,[(20,820+k*80),(150,820+k*80)],10,'FFFFFF',.8) for k in range(4)]; return out(s)
def schranke():
    V[0]=0
    s,c=base('3FA8EC','5A6270'); road(c,860); box(c,0,1000,W,26,'C9A070'); [box(c,k*130,990,40,70,'6B4430') for k in range(9)]; box(c,0,1040,W,16,'AEB6C2'); lkw(c,120+kl(0,1.5)*330,1240,.95); box(c,960,760,60,420,'D5DAE0'); [ell(c,990,720+k*80,32,32,RO if k==0 else '5A1F1C') for k in(0,1)]; glow(c,990,720,150,'FF5A4A',.9)
    c.save(); c.translate(980,960); c.rotate(-.12+1.35*(1-kl(.1,1.6))); [box(c,-130*(k+1),-20,130,40,RO if k%2 else 'FFFFFF') for k in range(7)]; c.restore(); return out(s)
def hang():
    V[0]=0
    s,c=base('3FA8EC','5A6270'); road(c,820); box(c,170,470,740,720,'B83A4A',18); box(c,210,510,320,600,'8A2A3A',8); box(c,550,510,320,600,'8A2A3A',8); box(c,500,760,30,150,'D5DAE0',10); box(c,552,760,30,150,'D5DAE0',10); [ell(c,X,1130,34,24,'FF5A4A') for X in(220,860)]; wheel(c,270,1230,76); wheel(c,810,1230,76)
    [line(c,[(540+(k%2*2-1)*(60+p*640),830+p*700),(540+(k%2*2-1)*(80+p*760),880+p*860)],6+p*12,'FFFFFF',.7) for k in range(8) for p in [((k/8+Z.t*1.6)%1)**2]]; c.save(); c.translate(560+wob(.9,46),1400+wob(4,7)); c.rotate(.28+wob(.9,.16)); full(c,-20,20,1.9,'nele',1); c.restore(); [line(c,[(30+k*20,1000+k*70),(20+k*20,1180+k*70)],9,'FFFFFF',.8) for k in range(3)]; [line(c,[(1040-k*20,1000+k*70),(1050-k*20,1180+k*70)],9,'FFFFFF',.8) for k in range(3)]; return out(s)
def spiegel():
    V[0]=0
    s,c=base('BFE6FF','5A6270'); c.save(); c.translate(540,900); c.rotate(wob(.8,.11)); c.scale(1.25,1.25); c.translate(-540,-900); road(c,1100); c.restore(); box(c,0,0,W,330,'2A2D33'); box(c,500,330,80,140,'14171F'); box(c,120,450,840,340,'14171F',90); box(c,145,475,790,290,'9AD4F0',70); c.save(); rr(c,145,475,790,290,70); c.clip(); _b(c,540,640,1.15,'nele','o'); box(c,412,480,256,66,'FFFFFF',28); c.restore(); box(c,0,1180,W,800,'2A2D33'); c.save(); rgb(c,'14171F'); c.set_line_width(50); c.arc(540,1560,360,0,2*pi); c.stroke(); c.translate(540,1560); c.rotate(wob(.8,.9)); line(c,[(-340,0),(340,0)],50,'14171F'); line(c,[(0,0),(0,340)],50,'14171F'); c.restore(); return out(s)
def latsche():
    s,c=base('F6C445','E0703A'); [poly(c,'FFE08A',(540,800),(540+1500*math.cos(a),800+1500*math.sin(a)),(540+1500*math.cos(a+.12),800+1500*math.sin(a+.12))) for a in np.arange(0,6.2,.3)]; c.save(); z_=1.3-.9*kl(0,1.8); c.translate(540+260*kl(0,1.8),900-330*kl(0,1.8)); c.rotate(-.5+Z.t*7); c.scale(z_,z_); ell(c,0,20,150,300,'1E6FB8'); ell(c,0,0,140,285,BL); line(c,[(-110,20),(0,-120),(110,20)],44,RO); c.restore(); [line(c,[(160+k*50,1120+k*40),(260+k*50,1000+k*40)],16,'FFFFFF') for k in range(3)]; return out(s)
def platz():
    s,c=base('5A6270','3A4250'); [poly(c,'FFFFFF',(k*260,1180),(k*260+150,1180),(k*260+130,1230),(k*260-20,1230)) for k in range(5)]; glow(c,540,720,700,'FFE08A',.8); r=R(8)
    for k in range(46): a=r.uniform(0,6.28); d=r.uniform(120,560)*(.15+.95*kl(0,.9))+Z.t*22; coin(c,540+d*math.cos(a),740+d*.85*math.sin(a),r.uniform(18,40))
    for k in range(9): a=k*.7; d=.3+kl(0,.8)*(.8+.06*Z.t); x,y=540+230*d*math.cos(a),730+210*d*math.sin(a); poly(c,'F29AB0',(x-50,y-30),(x+40,y-46),(x+54,y+30),(x-20,y+50))
    c.save(); c.translate(540,730); c.rotate(-.3+Z.t*2); z_=max(.01,1.1-kl(0,.5)*1.09); pig(c,0,0,z_); c.restore(); return tx(s,T(540,380,'KLIRR!',150,(246,196,69)))
def auto(c,x,y,s,col): c.save(); c.translate(x,y); c.scale(s,s); box(c,-170,-90,340,100,col,26); poly(c,col,(-110,-80),(-70,-170),(80,-170),(130,-80)); poly(c,'BFE6FF',(-85,-90),(-55,-155),(0,-155),(0,-90)); poly(c,'BFE6FF',(12,-90),(12,-155),(68,-155),(100,-90)); wheel(c,-100,14,40); wheel(c,100,14,40); c.restore()
def stau():
    V[0]=0
    s,c=base('3FA8EC','5A6270'); road(c,760); box(c,90,560,640,330,GE,30); [box(c,120+k*118,610,100,120,'BFE6FF',10) for k in range(5)]; wheel(c,220,900,60); wheel(c,600,900,60); auto(c,860,930,1,RO); auto(c,240,1160,1.15,'3EA85A'); auto(c,720,1190,1.2,'8E4A9E'); r=R(6); [coin(c,r.uniform(20,1060),r.uniform(1210,1360),24) for _ in range(26)]; return tx(s,T(410,800,'BUS',80,DK))
def kiste():
    s,c=base('8E4A9E','3A1E5A'); glow(c,540,640,760,'FFF0B0',.6); poly(c,'8A5432',(140,760),(940,760),(880,1300),(200,1300)); r=R(2)
    for k in range(12): x,y=210+(k%4)*215+r.uniform(-20,20),560+(k//4)*95; c.save(); c.translate(x,y); c.rotate(r.uniform(-.6,.6)); box(c,-90,-58,180,116,['F08A3C',GE,'F0603C'][k%3],50); ell(c,0,0,34,26,'3A1E5A',.6); c.restore()
    poly(c,'B8743E',(120,830),(960,830),(890,1310),(190,1310)); return tx(s,T(540,1070,'41.000 €?',120,(255,232,120)))
def _eim(c,x,y,s): c.save(); rgb(c,'D5DAE0'); c.set_line_width(12*s); c.arc(x,y,190*s,pi,2*pi); c.stroke(); c.restore(); poly(c,'3E8FE0',(x-200*s,y),(x+200*s,y),(x+150*s,y+360*s),(x-150*s,y+360*s)); ell(c,x,y,200*s,46*s,'1E5FA8'); r=R(7); [coin(c,x+r.uniform(-150,150)*s,y+r.uniform(-50,20)*s,30*s) for _ in range(24)]
def eimer():
    s,c=base('3EB0A0','1E6A70'); glow(c,540,700,800,'FFF0B0',.5); [coin(c,400+(k*97)%290,300+((Z.t*.9+k*.17)%1)**2*430,28) for k in range(7)]; _eim(c,540,760,1.25); return tx(s,T(540,1010,'812 €',150))
def fiete_tel():
    s,c=por('fiete','o','6A4AA8'); line(c,[(930,1500),(800,930)],130,'2F8FC4'); box(c,720,640,76,210,'14171F',18); ell(c,775,800,66,62,'E6B08C'); return out(s)
def umschlag():
    s,c=base('D9822B','6A2A3E'); glow(c,540,760,700,'FFF0B0',.5); c.translate(0,wob(.7,8)); line(c,[(-60,1080),(330,830)],170,'F7F4EC'); ell(c,350,820,84,76,'EBA77E'); line(c,[(1140,1080),(760,830)],170,'5C6B4A'); ell(c,735,820,80,74,'F0D0B4'); box(c,340,650,400,250,'FBF5E6',10); line(c,[(345,655),(540,790),(735,655)],8,'B8A888'); box(c,430,590,220,90,'6FC08A',6); line(c,[(345,655),(540,790),(735,655)],8,'B8A888'); return tx(s,T(540,630,'€ € €',60,(30,90,50)))
def rathaus():
    s,c=base('3FA8EC','C9B89A'); sky(c,1100); box(c,90,560,900,700,'F0DCB8'); poly(c,'B8503A',(50,560),(1030,560),(540,330)); ell(c,540,470,54,54,'FFFFFF'); line(c,[(540,470),(540,436)],8,DKH); line(c,[(540,470),(566,480)],8,DKH); [box(c,X,680,120,190,'7ABCE0',8) for X in(160,320,640,800)]; box(c,440,880,200,380,'7A4A2E',8); line(c,[(540,880),(540,1260)],6,'4A2C1C'); box(c,0,1250,W,700,'C9B89A'); box(c,330,690,0,0,'FFFFFF'); return tx(s,T(540,625,'RATHAUS',76,(122,74,46)))
DKH='14171F'
def kessel_wink():
    s,c=base('F0DCB8','A88A5A'); box(c,120,300,840,1000,'7A4A2E',10); box(c,160,340,760,920,'9AD4F0',4); c.save(); c.rectangle(160,340,760,920); c.clip(); _b(c,500,720,1.5,'kessel','h'); line(c,[(455,792),(545,792)],15,'1E1614'); c.translate(wob(1.6,38),0); line(c,[(890,1300),(840,960)],110,'F7F4EC'); ell(c,835,880,66,70,'EBA77E'); [line(c,[(795+k*27,860),(782+k*36,760)],24,'EBA77E') for k in range(4)]; c.translate(-wob(1.6,38),0); poly(c,'FFFFFF',(160,1000),(700,340),(800,340),(160,1120),a=.25); c.restore(); return out(s)
def fenster():
    s,c=base('E8C08A','A87A4A'); [box(c,(k%7)*170-(k//7%2)*80,230+(k//7)*84,160,76,'D9A868',6) for k in range(140)]; box(c,300,420,480,330,'FFFFFF',10); box(c,325,445,430,280,'14233F',6); a_,b_=wob(1.6,60),wob(1.6,60,2); line(c,[(470,560),(430+a_,900)],80,'1B2233'); line(c,[(610,560),(680+b_,880)],80,'1B2233'); box(c,400,470,290,200,RO,60); ell(c,425+a_,940,44,64,'EDBE98'); ell(c,692+b_,920,60,40,'EDBE98'); [line(c,[(760+k*50,860-k*30),(800+k*50,960-k*30)],12,'FFFFFF') for k in range(3)]; return tx(s,T(540,360,'WC',90,(122,74,46)))
def tiles(c,a='BFE8E4',b='A8DAD6'): box(c,0,0,W,H,a); [box(c,(k%9)*120+4,(k//9)*120+4,112,112,b,6) for k in range(150)]
def waschraum():
    s,c=base('BFE8E4','7ABCB8'); tiles(c); box(c,330,330,420,360,'FFFFFF',20); box(c,352,352,376,316,'D8F2FF',12); box(c,200,960,680,80,'FFFFFF',40); poly(c,'F4F7FA',(240,1030),(840,1030),(720,1270),(360,1270)); c.save(); c.translate(540,990-500*(1-kl(0,.45,lambda x:min(1,max(0,x))**2))+(wob(3,8) if Z.t<1.2 else 0)); c.rotate(-1.15); full(c,0,110,1.7,'nele',1); c.restore(); full(c,950,1400,1.9,'fiete',-1); [ell(c,X,Y,10,18,'5FC4F0') for X,Y in((250,880),(330,820),(760,860),(840,900))]; return out(s)
def flur(): return _talk('kessel','h','schr','n','5A3A6E')
def _talk(a,ma,b,mb,bg):
    s,c=base(bg,'1A1030'); glow(c,540,600,800,'FFE0A0',.45); bust(c,290,760,1.25,a,ma,1); bust(c,800,760,1.25,b,mb,-1); return out(s)
duo=lambda:_talk('nele','o','fiete','n','2F9A94')
rosa_fiete=lambda:_talk('rosa','h','fiete','h','E8788A')
def outhouse(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-170,-520,340,520,'A8703E',6); [line(c,[(-170+k*57,-520),(-170+k*57,0)],5,'7A4A2E') for k in range(1,6)]; poly(c,'5A3420',(-210,-510),(210,-510),(160,-620),(-160,-620)); box(c,-100,-410,200,400,'C98A4A',4); c.save(); rgb(c,'5A3420'); c.arc(0,-330,40,-pi/2,pi/2); c.arc_negative(-18,-330,44,pi/2.6,-pi/2.6); c.fill(); c.restore(); ell(c,76,-200,12,12,GE); c.restore()
def klo():
    s,c=base('9AC8A0','6A8A4A'); sky(c,900); box(c,0,880,W,1100,'8AA84A'); [ell(c,X,900,150,60,'6A7890') or ell(c,X,886,130,46,'8A9A5A') for X in(150,930)]; outhouse(c,540,1290,1.35); [line(c,[(X,Y),(X+16,Y-40),(X,Y-80),(X+16,Y-120)],9,'8AA84A') for X,Y in((260,860),(820,840),(300,640))]; r=R(4); [ell(c,r.uniform(200,880)+wob(1.1+k*.2,50,k),r.uniform(400,900)+wob(1.7,36,k*2),9,8,'1A1512') for k in range(9)]; return out(s)
def _liste(mark=0):
    s,c=base('3E6FA8','1E2E5C'); paper(c,110,300,860,1000,-.01); it=[T(540,400,'VERSTEIGERUNG',78,(194,58,66)),T(200,620,'7',150,DK),T(200,960,'8',150,DK)]
    if mark: it+=[T(320,620,'Freibad',88,(30,110,180),'lm'),T(320,960,'Klohäuschen',76,(130,80,40),'lm')]; line(c,[(880,640),(930,790),(880,930)],20,RO); poly(c,RO,(850,640),(900,590),(915,660)); poly(c,RO,(850,930),(915,910),(895,985)); it.append(T(540,1180,'GETAUSCHT!',100,(224,56,62)))
    else: it+=[T(320,620,'Freibad',88,(30,110,180),'lm'),T(320,960,'Klohäuschen',76,(130,80,40),'lm'),T(320,1040,'am Klärwerk',50,(110,110,120),'lm')]; c.save(); rgb(c,RO); c.set_line_width(12); rr(c,130,850,800,240,30); c.stroke(); c.restore()
    return tx(s,*it)
liste=lambda:_liste(0)
tausch=lambda:_liste(1)
def _tuer(k):
    s,c=base('BFE8E4','7ABCB8'); tiles(c); 
    if k==2: box(c,300,330,480,900,'FFE8B0'); glow(c,540,760,600,'FFF0B0',.6); f_=kl(0,.45,lambda x:min(1,max(0,x))**2); y_=330+830*f_; poly(c,'8A5432',(300-120*f_,1230+150*f_),(780+120*f_,1230+150*f_),(780+20*f_,y_),(300-20*f_,y_)); [ell(c,X,1390,120,34,'FFFFFF',.7) for X in(160,540,920)]; return tx(s,T(540,1000,'RUMMS!',140,(224,56,62)))
    door(c,280,330,520,1000,'9A6230'); box(c,690,780,76,150,'D5DAE0',10); ell(c,728,830,22,22,'4A5568')
    if k==1: bust(c,330+max(0,wob(1.4,80)),900,1.0,'nele','a',1); [line(c,[(560+j*20,700+j*70),(640+j*20,670+j*70)],12,RO) for j in range(3)]
    return s,c
def tuer_zu():
    s,c=_tuer(0); c.save(); c.translate(728,850); c.rotate(1.5*kl(.3,.7)); box(c,-12,0,24,130,GE); rgb(c,GE); c.set_line_width(16); c.arc(0,160,40,0,2*pi); c.stroke(); c.restore(); return tx(s,T(540,600,'KLICK',130,(255,232,120)))
tuer_innen=lambda:out(_tuer(1)[0])
tuer_um=lambda:_tuer(2)
def fenster_wach():
    s,c=base('BFE8E4','7ABCB8'); tiles(c); box(c,180,400,720,760,'FFFFFF',14); box(c,215,435,650,690,'9AD4F0',6); c.save(); c.rectangle(215,435,650,690); c.clip(); _b(c,540,790,1.35,'wach','a'); box(c,389,598,302,90,'14233F',36); box(c,375,674,330,26,'0A1222',12); c.restore(); line(c,[(540,435),(540,520)],14,'FFFFFF'); return out(s)
def _ham(y,rot,hit):
    s,c=base('D9922B','8A3A2E'); glow(c,540,800,800,'FFF0B0',.5); box(c,160,1130,760,110,'6B3E26',16); box(c,240,1080,600,60,'8A5432',20); c.save(); c.translate(560,y-(0 if not hit else 330*abs(1-min(1,Z.t/.16)) if Z.t<.3 else 0)-(0 if hit else wob(1,14))); c.rotate(rot+(0 if not hit else .7*(1-min(1,Z.t/.16)))); box(c,-30,0,60,520,'8A5432',20) if not hit else box(c,0,-30,520,60,'8A5432',20); box(c,-170,-110,340,200,'5A3420',26) if not hit else box(c,-120,-160,220,330,'5A3420',26); c.restore()
    if hit and (not Z.t or Z.t>.15): [line(c,[(540+math.cos(a)*300,1000+math.sin(a)*300),(540+math.cos(a)*420,1000+math.sin(a)*420)],20,GE) for a in np.arange(3.3,6.2,.36)]
    return s,c
hammer=lambda:out(_ham(920,-.1,1)[0])
hammer_hoch=lambda:out(_ham(480,.35,0)[0])
def muenze():
    s,c=base('3E8FC8','1E3E6A'); box(c,0,0,W,H,'9A6230'); [line(c,[(0,k*190),(W,k*190)],5,'7A4A2E') for k in range(11)]; box(c,240,380,420,860,'C9D2DC',24); [ell(c,450,Y,56,56,'8A929E') or line(c,[(420,Y-20),(480,Y+20)],14,'3A4250') for Y in(480,1140)]; ell(c,450,800,70,70,'8A929E'); line(c,[(1120,1280),(760,960)],170,'2F8FC4'); c.save(); c.translate(520,790); c.rotate(wob(.8,.9)); coin(c,0,0,110); c.restore(); line(c,[(740,930),(590,790)],70,'E6B08C'); line(c,[(760,1000),(570,880)],64,'E6B08C'); c.save(); rgb(c,GE); c.set_line_width(16); c.arc(480,800,210,2.4,4.6); c.stroke(); c.restore(); return tx(s,T(520,800,'50',100,(122,80,20)))
def _schild(k):
    s,c=base('5A4A9A','241A4A'); glow(c,540,700,800,'FFE8B0',.5); box(c,120,1060,840,60,'8A929E',14); wheel(c,240,1180,54); wheel(c,840,1180,54); a,b=(('7','8') if 1 else 0); n1,n2=(('Freibad','Klo') if not k else ('Klo','Freibad'))
    w_=kl(.3,1.3) if k else 1; A_,B_=770-460*w_,310+460*w_
    for X,n in((A_,n1),(B_,n2)): box(c,X-190,520,380,530,'FBF5E6',16); box(c,X-190,520,380,90,RO if n=='Klo' else '1E6FB8',16)
    for X,n in((A_,n1),(B_,n2)):
        if n=='Klo': outhouse(c,X,1030,.34)
        else: box(c,X-140,870,280,140,BL,14); [line(c,[(X-120+q*60,930),(X-90+q*60,915),(X-60+q*60,930)],8,'FFFFFF') for q in range(4)]
    it=[T(A_,565,n1,62),T(B_,565,n2,62),T(310,725,'7',190,DK),T(770,725,'8',190,DK)]
    if k: it.append(T(540,420,'WIEDER RICHTIG',84,(198,255,61)))
    else: it.append(T(540,420,'GETAUSCHT',90,(255,110,90)))
    return tx(s,*it)
schilder=lambda:_schild(0)
schilder2=lambda:_schild(1)
def ente():
    s,c=base('5FC4F0','2A8AC8'); [line(c,[(k*140-40+(j%2)*70,800+j*90),(k*140+30+(j%2)*70,780+j*90),(k*140+100+(j%2)*70,800+j*90)],9,'FFFFFF',.5) for k in range(9) for j in range(7)]; glow(c,540,620,700,'FFF8D0',.5); c.translate(540,900); c.rotate(wob(.6,.1)); c.translate(-540+wob(.3,50),-900+wob(.6,22)); ell(c,540,900,260,160,'FFD83A'); poly(c,'FFD83A',(300,880),(230,740),(430,800)); ell(c,690,660,140,135,'FFD83A'); poly(c,'F0803C',(810,640),(930,690),(805,725)); ell(c,730,630,20,24,'1A1512'); ell(c,520,890,120,70,'F0BE20'); return out(s)
def _saal(n,lab):
    s,c=base('B8562E','5A2A3A'); [box(c,k*135,0,68,1100,'C8683A') for k in range(8)]; box(c,0,1060,W,900,'5A3420'); box(c,330,760,420,330,'6B3E26',14); full(c,540,960+wob(.8,5),1.9,'aukt',1); box(c,330,790,420,300,'7A4A2E',14); box(c,60,330,270,360,'FBF5E6',14)
    for X,col in((120,'3A4250'),(330,'4A6A3A'),(750,'6A3A5A'),(960,'2A4A6A')): ell(c,X,1190,62,70,'2A1E1A'); box(c,X-110,1250,220,300,col,60)
    return tx(s,T(195,500,str(n),230,(224,56,62)),T(540,900,lab,54,(246,196,69)))
saal=lambda:_saal(7,'NUMMER 7')
saal8=lambda:_saal(8,'NUMMER 8')
def kessel_hand(): s,c=por('kessel','a','C8283A',arm=1); return out(s)
def neunhundert():
    s,c=por('kessel','a','D9662B',arm=1); im=out(s); S,c2=surf(W,H); box(c2,70,1090,940,210,'14171F',30); a=arr(S); m=a[...,3:]/255.; im=(im*(1-m)+a[...,:3]*m).astype('uint8'); return text(im,[T(540,1195,'900.000 €',170,(246,196,69))])
def kessel_liste():
    s,c=base('3A4FA0','1A1E4A'); glow(c,540,560,800,'FFE0A0',.45); bust(c,540,620,1.4,'kessel','o'); paper(c,250,960,580,420,.03); [ell(c,X,1180,54,60,'EBA77E') for X in(250,830)]; return tx(s,T(540,1050,'NUMMER 7:',64,DK),T(540,1150,'KLOHÄUSCHEN',62,(224,56,62)))
def eimer_um():
    s,c=base('B8562E','5A3420'); box(c,0,820,W,1100,'8A5432'); glow(c,540,800,800,'FFF0B0',.5); c.save(); c.translate(300,720); c.rotate(1.25*kl(0,.35,back)); _eim(c,0,0,.95); c.restore(); r=R(12); [coin(c,340+(x-340)*f_,760+(y-760)*f_-abs(math.sin(f_*9))*60*(1-f_),q_) for _ in range(60) for x,y,q_,d in [(r.uniform(380,1060),r.uniform(620,1340),r.uniform(20,42),r.uniform(0,.5))] for f_ in [kl(.15+d,1.2+d)]]; return tx(s,T(680,420,'KLIMPER!',130,(246,196,69)))
def schreiber():
    s,c=por('schr','o','3EA08A'); line(c,[(960,1500),(840,1010)],120,'5C6B4A'); ell(c,835,960,62,58,'F0D0B4'); line(c,[(850,940),(1010,880)],34,'F0D0B4'); return out(s)
def koffer():
    s,c=base('5A6270','2A303C'); glow(c,540,700,800,'FFE8A0',.6); box(c,100,520,880,120,'F7F4EC',40); box(c,140,300,800,240,'F7F4EC',60); box(c,190,340,700,180,'14171F',30); box(c,80,640,920,440,'F7F4EC',50); box(c,150,620,780,260,'14171F',20); r=R(3); [box(c,180+(k%6)*122,690-(k//6)*40+r.uniform(-8,8),112,60,'6FC08A',6) or box(c,222+(k%6)*122,690-(k//6)*40,28,60,'F4EFE2') for k in range(12)]; box(c,150,770,780,120,'E4DED0'); [ell(c,X,970,60,40,RO) for X in(180,900)]; box(c,390,940,300,80,'FFFFFF',8); return tx(s,T(540,980,'KESSEL 1',52,DK),T(540,1210,'41.000 €',140,(246,196,69)))
def schluessel():
    s,c=base('3FA8EC','8ED070'); _pool(c); glow(c,540,760,500,'FFF8D0',.8); c.translate(0,wob(.5,10)); line(c,[(-40,1180),(330,900)],150,'2E8A5E'); ell(c,370,870,78,70,'EFCDB4'); line(c,[(1120,1240),(750,960)],150,'2F8FC4'); ell(c,715,940,80,66,'E6B08C'); c.save(); rgb(c,GE); c.set_line_width(26); c.arc(440,760,62,0,2*pi); c.stroke(); c.restore(); line(c,[(500,780),(700,840)],28,GE); line(c,[(650,830),(640,880)],24,GE); line(c,[(695,842),(685,892)],24,GE); return out(s)
def putzen():
    s,c=base('3FA8EC','8AA84A'); sky(c,900); box(c,0,880,W,1100,'8ABF5A'); outhouse(c,350,1330,1.4); full(c,800,1360,2.2,'kessel',-1); m_=wob(1.2,70); line(c,[(560,1010),(660+m_,1350)],18,'8A5432'); ell(c,672+m_,1350,60,26,'D5DAE0'); box(c,640,440,390,210,'FFFFFF',14); [ell(c,X,1370,20,14,'FFFFFF',.9) for X in(620,660,760,800)]; return tx(s,T(835,500,'EINTRITT',60,DK),T(835,585,'50 CENT',72,(224,56,62)))
