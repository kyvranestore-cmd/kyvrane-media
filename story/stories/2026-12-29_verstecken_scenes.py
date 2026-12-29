from kit import *
WHO.update(ich=dict(skin='EBC4A6',hair='7A5A3C',top='C9A66B',glass=1,tie='4E7A5A'),prall=dict(skin='E8B08E',hair='15110F',top='F4EFE4',tie='E3B23A'),kolb=dict(skin='D9A27E',hair='B4BCC6',top='1F5C57',long=1),adele=dict(skin='EFCDB4',hair='F2F2EE',top='D02A3A'),gast=dict(skin='B87A55',hair='1E1614',top='6A4FC0'),gast2=dict(skin='E6BC9C',hair='C06A2A',top='2E9BD6'),cop=dict(skin='E0A98A',hair='22345E',top='2A4480'))
RO='E0383E'; GE='F6C445'; PK='FF7FB5'; TL='1FA59A'; HO='A8683A'
def tx(s,*it): return text(out(s),list(it))
def T(x,y,t,sz=60,col='white',an='mm'): return (x,y,t,sz,'Black',col,an)
def poly(c,h,*p,a=1): rgb(c,h,a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def box(c,x,y,w,h,col,r=0,a=1): rgb(c,col,a); (rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h)); c.fill()
_bust=bust
def bust(c,x,y,s,who,mood='n',look=0,weste=False,nr=False):
    box(c,x-250*s,y+690*s,500*s,H,'0A0D16')
    if who=='adele': ell(c,x,y-135*s,58*s,52*s,'F2F2EE'); ell(c,x,y-20*s,122*s,118*s,'E4E4DE')
    _bust(c,x,y,s,who,mood,look)
    if who=='prall': line(c,[(x-34*s,y+50*s),(x,y+42*s),(x+34*s,y+50*s)],13*s,'15110F')
    if who=='kolb': [ell(c,x+q*100*s,y+46*s,10*s,10*s,GE) for q in(-1,1)]
    if who=='adele':
        [ell(c,x+q*98*s,y+42*s,11*s,11*s,GE) for q in(-1,1)]; [ell(c,x,y+(230+k*80)*s,14*s,14*s,GE) for k in range(3)]; [line(c,[(x+q*52*s,y+20*s),(x+q*66*s,y+26*s)],4*s,'000000',.2) for q in(-1,1)]
    if weste:
        for q in(-1,1): poly(c,'E6F03A',(x+q*62*s,y+150*s),(x+q*150*s,y+178*s),(x+q*205*s,y+560*s),(x+q*40*s,y+560*s)); poly(c,'F4F6FA',(x+q*52*s,y+360*s),(x+q*184*s,y+360*s),(x+q*190*s,y+405*s),(x+q*49*s,y+405*s))
    if nr: schild(c,x+118*s,y+270*s,s*.9)
def schild(c,x,y,s): box(c,x-62*s,y-44*s,124*s,88*s,'FFFFFF',14*s); box(c,x-62*s,y-44*s,124*s,24*s,RO,10*s); c.select_font_face('Inter Display',0,1); c.set_font_size(58*s); rgb(c,'10141C'); c.move_to(x-36*s,y+38*s); c.show_text('23')
def P1(who,mood,top,bot,g,f=None,look=0,s=1.7,x=540,y=740,**k):
    S,c=base(top,bot); [poly(c,'FFFFFF',(540,740),(540+1500*math.cos(a),740+1500*math.sin(a)),(540+1500*math.cos(a+.13),740+1500*math.sin(a+.13)),a=.07) for a in np.arange(0,6.28,.42)]; glow(c,540,640,820,g,.4); bust(c,x,y,s,who,mood,look,**k); f and f(c); return out(S)
# ---------- Kulissen ----------
def raum(top='F2C98A',bot='E08F5A',fl='8A4E3A',dark=False):
    if dark: top,bot,fl='33408A','1C2458','141A40'
    s,c=base(top,bot)
    for x in(60,440,820): box(c,x,230,200,1000,'FFFFFF',a=.09); box(c,x-20,230,240,40,'FFFFFF',a=.14)
    box(c,0,1230,W,700,fl); [poly(c,'FFFFFF',(k*220-120,1230),(k*220-10,1230),(540+(k*220-10-540)*2.4,H),(540+(k*220-120-540)*2.4,H),a=.06) for k in range(6)]; box(c,0,1222,W,14,'000000',a=.25); return s,c
def bett(c,x,y,s,col='E86A5A',an=False):
    box(c,x-150*s,y-150*s,26*s,200*s,HO,8); box(c,x+130*s,y-80*s,20*s,130*s,HO,8); box(c,x-130*s,y-40*s,270*s,50*s,'F4EFE2',10); box(c,x-60*s,y-62*s,200*s,64*s,col,18*s); box(c,x-122*s,y-74*s,66*s,42*s,'FFFFFF',14*s)
    if an: glow(c,x+20*s,y-40*s,190*s,'FF8A3A',.75)
def cam_(c,x,y,s,on=True): box(c,x-70*s,y-50*s,140*s,100*s,'20242E',16*s); box(c,x-20*s,y+45*s,40*s,90*s,'20242E',10*s); box(c,x-54*s,y-36*s,108*s,72*s,'FF7A2A' if on else '0A0D16',8*s); on and (ell(c,x,y,24*s,28*s,'FFE94A'),glow(c,x,y,120*s,'FF7A2A',.5))
def rohr_(c,x,offen=1000):
    box(c,x-60,0,120,offen,'C98B3A'); box(c,x-40,0,24,offen,'F3C77A'); [box(c,x-76,y,152,34,'8F5E22',8) for y in(420,700,offen-60)]; ell(c,x,offen,64,26,'2A1A0C')
def kapsel(c,x,y,s,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-50,-110,100,220,'CFE8F2',40,.9); box(c,-56,-126,112,44,RO,16); box(c,-56,84,112,44,RO,16); box(c,-24,-66,48,136,'FFF6DC',6); c.restore()
def buch_(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-150,-190,310,390,'000000',14,.3); box(c,-150,-200,300,390,'17151C',14); box(c,-150,-200,44,390,'2E2A38',14); box(c,132,-186,14,362,'EFE3C4'); rgb(c,GE); c.set_line_width(6); rr(c,-84,-170,200,330,8); c.stroke(); box(c,-40,-90,112,8,GE); box(c,-20,-60,72,8,GE); c.restore()
def brett(c,x,y,s,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-150,-200,300,400,HO,16); box(c,-126,-160,252,340,'FFFFFF'); [box(c,-70,-120+k*46,160,12,'8A93A5') for k in range(6)]; [line(c,[(-106,-116+k*46),(-96,-104+k*46),(-80,-130+k*46)],8,'2FA84F') for k in range(5)]; box(c,-50,-222,100,46,'9AA5B4',10); c.restore()
def kasse(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); box(c,-130,-20,260,130,'8F5E22',12); box(c,-110,-130,220,120,'C98B3A',20); box(c,-80,-190,160,64,'2A1A0C',10); [ell(c,-75+a*50,-95+b*42,15,15,'FFF6DC') for a in range(4) for b in range(2)]; box(c,-110,40,220,44,'C98B3A',6); ell(c,0,62,12,12,GE); c.restore()
def tuer_(auf=0,nacht=False,ueber=None):
    s,c=base('BFE6F5' if not nacht else '27346F','7FBBD6' if not nacht else '141B45'); box(c,0,1230,W,700,'D9CDB8' if not nacht else '222A58'); box(c,90,330,900,910,'5C6878'); box(c,120,360,840,870,'FFF3C8' if not nacht else '0F1638')
    if auf: glow(c,540,800,520,'FFE27A',.7)
    for q in(-1,1): x=(130 if q<0 else 537)+q*auf*290; box(c,x,440,405,790,'9AD4EA' if not nacht else '4A66B0',6,.78); line(c,[(x+60,1050),(x+300,560)],26,'FFFFFF',.3); box(c,x+(370 if q<0 else 12),900,22,150,'39435F',8)
    box(c,0,1240,60,700,'000000',a=0); box(c,120,360,840,80,'39435F'); ell(c,540,400,20,20,'3DDC6A' if auf else RO); glow(c,540,400,90,'3DDC6A' if auf else RO,.7); return s,c
def haus_(c,y=1230,dark=True):
    box(c,130,360,820,y-360,'B8485A'); poly(c,'8E3248',(100,360),(980,360),(900,290),(180,290))
    r=R(4)
    for j in range(5):
        for k in range(6): on=r.random()<.45; box(c,170+k*126,480+j*112,86,76,'FFE27A' if on else '4A2848',6); on and r.random()<.7 and (ell(c,213+k*126,528+j*112,16,18,'2A1A30'),box(c,193+k*126,540+j*112,40,16,'2A1A30'))
    box(c,170,1050,740,180,'FFE9A0'); box(c,170,1036,740,26,GE)
def haus():
    s,c=base('3A48B0','E8709A'); [ell(c,R(k).uniform(0,W),R(k+50).uniform(240,900),3,3,'FFFFFF') for k in range(60)]; glow(c,880,340,240,'FFF3C0',.8); haus_(c); box(c,0,1230,W,700,'3A2A5E')
    for k in range(9): full(c,70+k*118,1340+(k%2)*30,.62,['gast','gast2','ich','kolb'][k%4],0)
    return tx(s,T(540,425,'MORGENROT',74,(255,230,150)))
def bg_(weg):
    s,c=base('FFB36A','FFE3A0'); glow(c,200,460,500,'FFF6C0',.8); c.save(); c.translate(60 if not weg else 330,360); c.scale(.62,.72); haus_(c); c.restore(); box(c,0,1240,W,700,'9A6A4A'); c.save(); c.translate(700 if not weg else 330,1210)
    c.scale(-1,1)
    c.scale(1.05,1.05); X=-150; box(c,X-60,-10,330,70,'2A2D33',34); [ell(c,X-20+k*62,26,24,24,'5C6878') for k in range(5)]; box(c,X-40,-150,230,140,GE,14); box(c,X-20,-270,130,130,GE,12); box(c,X-2,-252,94,84,'BFE6F5',8); line(c,[(X+170,-110),(X+290,-330),(X+400,-170)],36,'E0A020'); poly(c,'5C6878',(X+350,-180),(X+450,-180),(X+430,-70),(X+340,-90)); c.restore()
    return tx(s,T(540,500,'7:00 UHR' if not weg else 'GERETTET',84,(90,40,40)))
bagger=lambda:bg_(False); bagger2=lambda:bg_(True)
tuer_zu=lambda:_tz(False,False,'n'); tuer_nacht=lambda:_tz(True,False,'n'); tuer_auf=lambda:_tz(False,True,'n')
def _tz(n,auf,m):
    s,c=tuer_(1 if auf else 0,n); full(c,540,1330,1.75,'ich',1 if not auf else 0)
    if auf: [line(c,[(540+math.cos(a)*330,820+math.sin(a)*330),(540+math.cos(a)*390,820+math.sin(a)*390)],14,GE) for a in np.arange(pi,2*pi+.1,pi/7)]
    return out(s)
def torte():
    s,c=raum('BFE3D0','7FC0A8','5A8A7A'); bust(c,540,640,1.25,'ich','n'); box(c,0,1130,W,60,'C98B5A'); box(c,330,960,420,170,'FFF3E0',20); box(c,330,960,420,50,PK,20); [ell(c,360+k*60,1012,20,24,PK) for k in range(7)]; [(box(c,420+k*80,890,14,74,'7AC0F0'),ell(c,427+k*80,874,10,18,GE)) for k in range(4)]; return tx(s,T(540,1075,'TSCHÜSS!',66,(200,50,90)))
def puppe(c,x,y,s,auf=False):
    c.save(); c.translate(x,y); c.scale(s,s)
    if auf: full(c,0,0,1.55,'adele',0); [line(c,[(q*50,-340),(q*110,-440),(q*90,-540)],34,'D02A3A') for q in(-1,1)]; [ell(c,q*90,-552,17,17,'EFCDB4') for q in(-1,1)]; ell(c,0,-466,26,22,'F2F2EE'); poly(c,'D02A3A',(-56,-350),(56,-350),(90,-90),(-90,-90))
    else:
        box(c,-90,-150,180,24,HO,6); [line(c,[(q*70,-130),(q*76,0)],16,HO) for q in(-1,1)]; box(c,-90,-330,18,190,HO,6); [line(c,[(q*24,-160),(60+q*24,-150),(64+q*24,-14)],28,'1B2233') for q in(-1,1)]
        poly(c,'D02A3A',(-50,-350),(50,-350),(96,-130),(-70,-130)); line(c,[(-40,-330),(-10,-230),(60,-190)],30,'B01E2E'); ell(c,64,-188,14,14,'EFCDB4'); box(c,-12,-374,24,30,'EFCDB4'); ell(c,0,-404,36,42,'EFCDB4'); ell(c,0,-466,26,22,'F2F2EE'); c.arc(0,-412,40,pi*.95,pi*2.05); rgb(c,'F2F2EE'); c.fill(); [ell(c,q*13,-402,4,5,'1A1512') for q in(-1,1)]; line(c,[(-9,-382),(9,-382)],4,'B01E2E')
    c.restore()
def fen(auf=False,z=False):
    s,c=base('7A3A8E','3A1E5E'); box(c,60,330,960,960,GE,20); box(c,90,360,900,900,'FFE9C0'); glow(c,540,560,560,'FFFFFF',.35); [poly(c,'C23A5A',(90+q*900,360),(90+q*900-q*2*0+(170 if q==0 else -170),360),(90+q*900+(50 if q==0 else -50),1260),(90+q*900,1260)) for q in(0,1)]; box(c,90,1130,900,130,'B07040'); box(c,800,360,56,560,'C98B3A'); box(c,812,360,12,560,'F3C77A'); ell(c,828,920,34,14,'2A1A0C')
    puppe(c,390,1190,1.35 if not auf else 1.1,auf); box(c,640,1100,300,50,HO,6); kasse(c,780,1010,.95 if not z else 1.0); [line(c,[(150+k*70,1250),(300+k*70,900)],10,'FFFFFF',.12) for k in range(8)]; return out(s)
fenster=lambda:fen(); fenster_nah=lambda:fen(False,True); puppe_auf=lambda:fen(True)
def bue(who2=False):
    s,c=base('5B2A9A','C0398A'); 
    for x,a in((160,'FFE27A'),(540,'FFFFFF'),(920,'7AE0FF')): poly(c,a,(x-25,230),(x+25,230),(x+260,1230),(x-260,1230),a=.18)
    box(c,650 if not who2 else 730,420,330 if not who2 else 270,400,GE,12); box(c,665 if not who2 else 742,435,300 if not who2 else 246,370,'FFE9C0'); puppe(c,815 if not who2 else 855,800,.72 if not who2 else .62); box(c,0,1230,W,700,'2A1846'); box(c,0,1230,W,20,GE)
    if who2: bust(c,280,740,1.15,'prall','h',1); bust(c,680,790,1.1,'ich','n',-1,weste=True); box(c,60,1180,960,300,'7A3A8E',10); buch_(c,620,1150,.62,.06); brett(c,630,1125,.55,-.04)
    else: full(c,400,1330,2.6,'prall',0); line(c,[(500,1040),(460,740)],14,GE); ell(c,458,722,26,30,GE)
    return out(s)
buehne=lambda:bue(); buehne2=lambda:bue(True)
mik=lambda c:(line(c,[(760,1300),(690,960)],34,GE),ell(c,684,930,52,58,'FFE27A'),glow(c,684,930,130,GE,.5))
prall_h=lambda:P1('prall','h','F0508A','7A1F6E','FFD0E0',mik); prall_n=lambda:P1('prall','n','3FB8C9','12536B','CFFBFF',look=-1); prall_a=lambda:P1('prall','a','F2602E','7A1420','FFD98A',s=2.0); prall_o=lambda:P1('prall','o','8A7AE0','2A1E6E','E8E0FF',s=1.9)
habicht_n=lambda:P1('kolb','n','F6B73C','B8501E','FFF6D0'); habicht_a=lambda:P1('kolb','n','E8506A','5A1240','FFC0C0',lambda c:cam_(c,800,1080,1.7),s=1.8,x=480); habicht_cam=lambda:P1('kolb','n','2FA59A','0E4A56','CFFFF0',lambda c:cam_(c,780,1050,1.6),x=480); habicht_s=lambda:P1('kolb','s','5B8FE0','1E3A78','CFE2FF')
habicht_aus=lambda:P1('kolb','h','5CC47A','1B6A4A','E8FFD0',lambda c:cam_(c,800,1080,1.6,False),x=480)
ich_h=lambda:P1('ich','h','3FB8C9','12536B','CFFBFF',nr=True); ich_n=lambda:P1('ich','n','F28AA8','8E2E5A','FFE0EC',look=1,nr=True); ich_o=lambda:P1('ich','o','9A6BD0','3E2266','E8CFFF',s=1.9); ich_a=lambda:P1('ich','a','F2A93B','A03A1E','FFE9A0',s=1.95)
weste_ich=lambda:P1('ich','n','4F9BE0','1C3A7E','CFEAFF',lambda c:(buch_(c,560,1230,.95,.05),brett(c,540,1200,.9,-.06)),y=680,s=1.6,weste=True); weste_h=lambda:P1('ich','h','F27A5A','8E1F4A','FFE0B0',weste=True,s=1.8)
adele_h=lambda:P1('adele','h','4FC0D0','1A5A8A','E0FFFF'); adele_h2=lambda:P1('adele','h','F6C445','D0601E','FFF6D0',s=2.0); adele_n=lambda:P1('adele','n','7AC48A','1F6A5A','F0FFD0',look=-1)
def lauf(c,y0,wh,n=8,s=.9):
    for k in range(n):
        x=60+(k%4)*270+(k//4)*110; y=y0+(k//4)*170; w=WHO[wh[k%len(wh)]]; line(c,[(x,y-120*s),(x-50*s,y-60*s),(x-90*s,y-40*s)],26*s,'1B2233'); line(c,[(x,y-120*s),(x+50*s,y-90*s),(x+40*s,y)],26*s,'1B2233'); line(c,[(x,y-130*s),(x+24*s,y-215*s)],62*s,w['top']); line(c,[(x+20*s,y-215*s),(x+70*s,y-170*s),(x+105*s,y-205*s)],20*s,w['top']); line(c,[(x+20*s,y-215*s),(x-40*s,y-180*s),(x-60*s,y-140*s)],20*s,w['top']); ell(c,x+38*s,y-272*s,26*s,30*s,w['skin']); ell(c,x+34*s,y-288*s,28*s,20*s,w['hair'])
def start():
    s,c=raum(dark=True); [poly(c,'FFF3C0',(x,430),(x+20,430),(x+200,1240),(x-180,1240),a=.13) for x in(200,560,900)]; lauf(c,1130,['gast','gast2','cop','adele'],8,1.15); return out(s)
def start2():
    s,c=raum('F78A6A','C0398A','5A1E5A'); lauf(c,1130,['cop','cop'],8,1.15); return out(s)
def verstecke():
    s,c=raum('8FD8D0','4FA8B8','2E6A80'); box(c,50,1000,320,230,'F4F6FA',16); box(c,50,985,320,40,'9AD4EA',10); ell(c,210,955,44,50,'EBC4A6'); ell(c,210,915,46,26,'C06A2A'); [ell(c,195+q*30,955,5,6,'1A1512') for q in(0,1)]
    poly(c,'20242E',(420,960),(760,960),(760,1080),(420,1080)); poly(c,'2E3340',(420,960),(760,820),(790,850),(760,960)); [line(c,[(x,1080),(x,1230)],18,'20242E') for x in(440,740)]; box(c,430,1050,320,24,'FFFFFF'); line(c,[(640,960),(700,880)],34,'6A4FC0'); ell(c,712,866,18,12,'1B2233')
    full(c,920,1240,1.35,'gast2'); poly(c,GE,(850,900),(990,900),(960,780),(880,780)); glow(c,920,880,170,GE,.6); return out(s)
def betten():
    s,c=raum('A8C8F8','6A8AE0','3E4A9A'); [bett(c,220+(k%3)*330,900+(k//3)*190,.95,['E86A5A',GE,'5CC47A',PK,'F4EFE2','8A6AD0'][k%6]) for k in range(6)]; full(c,560,1360,1.1,'ich'); return tx(s,T(540,470,'4. STOCK',96))
def lampe():
    s,c=raum('F6A85A','E0604A','8E2E3E'); full(c,430,1290,2.2,'gast2'); poly(c,GE,(310,760),(550,760),(500,560),(360,560)); glow(c,430,740,280,'FFF3A0',.7); full(c,810,1290,2.2,'kolb',-1); return out(s)
def beine(c,x,y,s,col,sh):
    for q in(-1,1): box(c,x+q*62*s-34*s,y-1400*s,68*s,1390*s,col); box(c,x+q*62*s-44*s,y-40*s,120*s,56*s,sh,26*s); box(c,x+q*62*s-44*s,y+6*s,120*s,12*s,'10141C')
def schritte():
    s,c=raum('5B6FD8','3A3A9A','2A2468'); poly(c,'FFF3C0',(540,1180),(100,1330),(980,1330),a=.4); beine(c,540,1290,1.35,'1F5C57','3A2A22'); return out(s)
def unterbett():
    s,c=base('4A3A8E','241A56'); box(c,0,230,W,430,'E86A5A'); box(c,0,640,W,60,HO); [line(c,[(x,700),(x+30,730),(x+60,700)],10,'B4BCC6') for x in range(20,1060,90)]; box(c,0,1290,W,700,'6A4A8E'); [box(c,x,700,50,600,HO) for x in(20,1010)]; c.save(); c.translate(400,1060); c.rotate(-pi/2+.0); _bust(c,0,0,1.15,'ich','o'); c.restore(); beine(c,880,1290,.75,'1F5C57','3A2A22'); box(c,760,230,250,430,'E86A5A'); box(c,760,640,250,60,HO); return out(s)
def rohr():
    s,c=base('5FB8A8','1F6A78'); [box(c,k*180+(j%2)*90-90,250+j*110,170,100,'FFFFFF',8,.07) for k in range(8) for j in range(15)]; rohr_(c,540,880); kapsel(c,540,1060,1.3,.15); [line(c,[(540+q*120,960+k*70),(540+q*190,940+k*90)],12,GE) for q in(-1,1) for k in range(3)]; return tx(s,T(270,640,'PLOPP!',96,(255,230,110)))
def rohr_b():
    s,c=base('C0398A','5B2A9A'); rohr_(c,300,820); kapsel(c,300,990,1.1,-.12); bust(c,760,800,1.35,'prall','o',-1); line(c,[(560,1230),(480,1130),(400,1060)],70,'F4EFE4'); ell(c,392,1050,40,34,'E8B08E'); return tx(s,T(660,470,'PLOPP!',96,(255,230,110)))
def zet(*z,bg=('F2A93B','C0502E')):
    s,c=base(*bg); glow(c,540,760,700,'FFF6C0',.5); paper(c,150,500,780,640,-.03); [ell(c,540+q*430,1090,50,80,'EBC4A6') for q in(-1,1)]; return tx(s,*[T(540,820+(k-(len(z)-1)/2)*130,t,min(108,int(1230/len(t))),(180,30,50) if k==len(z)-1 else (30,40,80)) for k,t in enumerate(z)])
zettel1=lambda:zet('NUMMER 23:','STECKER RECHTS.','JETZT!'); zettel2=lambda:zet('3. STOCK','UNTER DAS','KARUSSELL!',bg=('5CC4B0','1F6A7A')); zettel3=lambda:zet('WARM, PRALL.','GANZ WARM.',bg=('E8506A','5B2A9A'))
schreiben=lambda:zet('WER SIND','SIE?',bg=('8A9AF0','3A3A9A'))
def stecker():
    s,c=base('8A6AD0','3A2470'); box(c,620,560,340,420,'F4EFE2',30); ell(c,790,770,120,120,'DDD3BE'); [ell(c,790+q*50,770,17,17,'20242E') for q in(-1,1)]; line(c,[(0,1250),(120,1180),(180,900),(300,780)],50,'20242E'); box(c,280,690,190,160,'20242E',30); [box(c,460,730+k*56,90,20,'C9D3DE',6) for k in range(2)]; ell(c,330,800,120,80,'EBC4A6'); [line(c,[(330,740+k*36),(440,740+k*36)],32,'EBC4A6') for k in range(4)]; return tx(s,T(540,470,'30 x HEIZDECKE',84,(255,226,120)))
def decken():
    s,c=raum(dark=True); [bett(c,190+(k%3)*350,560+(k//3)*230,.98,['E86A5A',GE,'5CC47A',PK][k%4],True) for k in range(12) if k<9]; [bett(c,190+k*350,1290,1.0,'E86A5A',True) for k in range(3)]; return tx(s,T(540,320,'KLICK!',90,(255,226,120)))
def waerme():
    s,c=base('20242E','10141C'); box(c,70,440,940,860,'39435F',50); box(c,110,480,860,780,'2A1A8E',20)
    for k in range(20): x=200+(k%5)*170; y=570+(k//5)*185; ell(c,x,y,72,48,'C02AA0'); ell(c,x,y,56,36,'FF6A2A'); ell(c,x,y,32,20,'FFE94A')
    return tx(s,T(540,350,'WO IST ER?',90,(255,226,120)))
def habicht_bett():
    s,c=raum('F2A0B8','C05A90','6A2A60'); full(c,300,1200,2.0,'kolb',1); bett(c,650,1190,1.7,'5CC47A'); bett(c,180,1340,.1); poly(c,'8FE0A0',(560,1050),(660,860),(800,900),(760,1090)); return tx(s,T(800,470,'BETT 2',90))
def schrank():
    s,c=raum('F6C445','E08A3A','8E4A2A'); box(c,250,470,580,780,'8A4E2A',12); box(c,280,500,520,720,'3A1E12'); [line(c,[(330+k*70,540),(330+k*70,900)],46,['5CC47A','2E9BD6',PK][k%3]) for k in range(7)]; full(c,540,1220,1.7,'gast'); poly(c,'A8683A',(250,470),(80,430),(80,1300),(250,1250)); return tx(s,T(790,420,'HATSCHI!',100,(160,30,50)))
def kriechen():
    s,c=raum(dark=True); c.save(); c.translate(0,130)
    line(c,[(330,1080),(560,1040)],110,'C9A66B'); line(c,[(330,1080),(300,1210),(180,1215)],54,'1B2233'); line(c,[(560,1050),(640,1200)],44,'C9A66B'); ell(c,645,1212,26,20,'EBC4A6'); ell(c,680,985,62,72,'EBC4A6'); ell(c,662,932,66,38,'7A5A3C'); rgb(c,'20242E'); c.set_line_width(7); c.arc(712,980,20,0,2*pi); c.stroke(); ell(c,714,981,6,7,'1A1512'); line(c,[(704,1024),(728,1022)],6,'7A2E2A'); c.restore(); bett(c,200,960,1.1,'E86A5A',True); bett(c,880,960,1.1,GE,True); return out(s)
def rohrplan():
    s,c=base('F2E3C0','E0BE86'); 
    for j in range(6): y=430+j*140; box(c,130,y,820,126,['F29A7A','8FD0C0','F6D070','A8B8F0','F2A8C8','B8E08A'][j]); 
    line(c,[(230,470),(230,780),(560,780),(560,500),(820,500),(820,1200),(330,1200),(330,1060)],34,'C98B3A'); line(c,[(230,470),(230,780),(560,780),(560,500),(820,500),(820,1200),(330,1200),(330,1060)],8,'FFE9B0'); kapsel(c,560,640,.6); kapsel(c,820,900,.6); [poly(c,RO,(690+0,470),(740,500),(690,530)),poly(c,RO,(200,560),(260,560),(230,610))]; return tx(s,T(540,350,'ROHRPOST',100,(110,60,20)))
def karussell():
    s,c=raum('9AE0F5','6AB0F0','4A5AB0'); glow(c,540,800,520,PK,.4); poly(c,PK,(130,640),(950,640),(540,390)); [poly(c,'FFFFFF',(130+k*205,640),(232+k*205,640),(540,390),a=.6) for k in range(4)]; box(c,120,630,840,50,GE,20); box(c,140,1130,800,110,PK,20); box(c,430,1150,220,80,'B0487A',8); ell(c,630,1190,8,8,GE)
    for x in(250,540,830): line(c,[(x,680),(x,1130)],16,GE); ell(c,x,930,84,46,'FFFFFF'); line(c,[(x+60,920),(x+90,840)],38,'FFFFFF'); ell(c,x+112,838,40,20,'FFFFFF'); [line(c,[(x+q*52,950),(x+q*62,1040)],18,'FFFFFF') for q in(-1,1)]; box(c,x-32,880,58,34,RO,10); ell(c,x+106,832,5,5,'1A1512')
    r=R(2); [ell(c,r.uniform(80,1000),r.uniform(420,1220),6,6,'FFFFFF',.9) for _ in range(50)]; return out(s)
def _kl(f):
    s,c=base('B0487A','4A1A4A'); [box(c,x,230,26,H,'000000',a=.15) for x in range(0,1080,150)]; r=R(2); [ell(c,r.uniform(0,W),r.uniform(420,1300),5,5,'FFD0E8') for _ in range(50)]; f(c); return out(s)
def lieg(c): buch_(c,300,1040,1.0,pi/2); c.save(); c.translate(400,850); c.rotate(-pi/2+.12); _bust(c,0,0,1.25,'ich','n'); c.restore()
klappe=lambda:_kl(lieg); buch_kissen=lambda:_kl(lambda c:(glow(c,540,900,520,GE,.6),buch_(c,540,860,1.75,.1)))
def buch():
    s,c=base('F6A83C','B83A5A'); glow(c,540,820,700,'FFF3B0',.6); buch_(c,540,820,1.9,-.08); return out(s)
def schuhe():
    s,c=base('2A1030','2A1030'); box(c,0,560,W,640,'FFD98A'); box(c,0,1090,W,110,'C98B5A'); c.save(); c.rectangle(0,560,W,640); c.clip(); beine(c,330,1130,1.3,'F4EFE4','FFFFFF'); beine(c,790,1130,1.3,'1F5C57','3A2A22'); c.restore(); [ell(c,290+q*165,1085,24,9,'9AD4EA',.6) for q in(0,1)]; return out(s)
def talk2(a,ma,b,mb,t,bo,wb=False):
    s,c=base(t,bo); glow(c,540,640,820,'FFFFFF',.25); bust(c,290,760,1.3,a,ma,1); bust(c,800,760,1.3,b,mb,-1,weste=wb); return out(s)
fluester=lambda:talk2('prall','n','kolb','n','F27AA0','6A2A8E'); prall_zwei=lambda:talk2('prall','h','ich','n','4FC0A0','1A5A7A',True)
def seite_(f,items=()):
    s,c=base('4F8AD0','1E2E6E'); glow(c,540,760,720,'FFF6D0',.5); poly(c,'17151C',(60,480),(1020,480),(1040,1260),(40,1260)); poly(c,'FFF6E0',(90,500),(535,520),(535,1230),(70,1230)); poly(c,'FFF9EA',(545,520),(990,500),(1010,1230),(545,1230)); f(c); return tx(s,*items)
def zahlen(c):
    r=R(8)
    for k in range(9): box(c,120,590+k*66,150+r.uniform(0,60),12,'8A93A5'); box(c,400,590+k*66,90,12,'39435F'); box(c,600,590+k*66,140+r.uniform(0,60),12,'8A93A5'); box(c,870,590+k*66,90,12,RO)
lesen=lambda:_kl(lambda c:(bust(c,540,650,1.45,'ich','o'),poly(c,'17151C',(170,960),(540,1010),(910,960),(930,1340),(540,1370),(150,1340)),poly(c,'2E2A38',(530,1005),(550,1005),(550,1370),(530,1370)),[ell(c,540+q*380,1200,40,60,'EBC4A6') for q in(-1,1)]))
def sig(c,x,y,s,h='1E3AA0'): 
    rgb(c,h); c.set_line_width(9*s); c.set_line_cap(1); c.move_to(x-130*s,y+50*s); c.curve_to(x-150*s,y-160*s,x+10*s,y-120*s,x-120*s,y-10*s); c.curve_to(x-60*s,y+60*s,x-50*s,y-40*s,x-20*s,y+10*s); c.curve_to(x+10*s,y+60*s,x+20*s,y-60*s,x+45*s,y+15*s); c.curve_to(x+60*s,y+40*s,x+70*s,y-130*s,x+80*s,y+10*s); c.curve_to(x+95*s,y+40*s,x+100*s,y-130*s,x+150*s,y+30*s); c.stroke()
def seite():
    return seite_(lambda c:([box(c,120,600+k*150,360,10,'8A93A5') for k in range(4)],[sig(c,770,600+k*170,1.0) for k in range(4)]),[T(300,560+k*150,t,50,(40,50,80)) for k,t in enumerate(['80.000 €','120.000 €','95.000 €','200.000 €'])])
seite_kolb=lambda:seite_(lambda c:(zahlen(c),box(c,150,800,780,190,'FFE27A',10),ell(c,900,1070,44,80,'D9A27E'),line(c,[(890,1010),(870,960)],40,'D9A27E')),[T(540,860,'KOLB, ERIKA',92,(30,40,80)),T(540,942,'VERKÄUFERIN, 2. STOCK',46,(90,60,30))])
def kasse_v():
    s,c=raum('F8D080','F09A6A','A0506A'); [full(c,130+k*165,1010+(k%2)*24,1.25,['kolb','gast','adele','gast2','anw','frau'][k]) for k in range(6)]; box(c,170,1060,740,240,'1F8A5A',24); return tx(s,T(540,1130,'RENTENKASSE',74),T(540,1230,'4.000.000 €',100,(255,226,110)))
def adele_meer():
    s,c=base('6AD0F0','BFF0F0'); glow(c,840,400,300,'FFF6A0',.9); ell(c,840,400,80,80,'FFE94A'); box(c,0,880,W,190,'1FA5C0'); [line(c,[(k*150,930+(k%3)*40),(k*150+70,930+(k%3)*40)],8,'FFFFFF',.6) for k in range(8)]; box(c,0,1060,W,900,'F6DDA0'); bust(c,470,760,1.35,'adele','h'); box(c,390,730,70,44,'20242E',16); box(c,480,730,70,44,'20242E',16); box(c,455,742,30,10,'20242E'); box(c,780,1130,200,150,'8A4E2A',18); return tx(s,T(880,1205,'€ € €',60,(255,226,110)),T(300,430,'ANGEBLICH',84,(20,70,110)))
def bri(alt):
    s,c=base('5CC47A' if alt else '6A8AE0','1B6A5A' if alt else '2A2E7E'); glow(c,540,760,700,'FFF6C0',.5); paper(c,170,470,740,800,.03 if alt else -.02)
    if alt: box(c,170,1130,740,300,'D02A3A',40); [ell(c,540+q*250,1130,60,50,'EFCDB4') for q in(-1,1)]
    else: [box(c,250,960+k*50,580 if k<4 else 300,12,'8A93A5') for k in range(5)]
    return tx(s,T(540,600,'ACHTUNG!',100,(200,40,50)),T(540,740,'HIER FEHLEN',72,(30,40,80)),T(540,840,'4 MILLIONEN €',84,(30,40,80)),*([T(540,960,'VOR 9 JAHREN',52,(130,110,80))] if alt else []))
brief=lambda:bri(False); brief_alt=lambda:bri(True)
def treppe():
    s,c=raum(dark=True); [box(c,k*110,560+k*90,1080,100,'5A6AD0' if k%2 else '6A7AE0') for k in range(9)]; [box(c,k*110,560+k*90,1080,12,'9AB0FF') for k in range(9)]; full(c,560,1010,1.35,'ich'); buch_(c,625,850,.3,.1); return tx(s,T(300,1240,'ERDGESCHOSS',60))
def lichter():
    s,c=base('2A3A7E','141B45'); box(c,0,1100,W,900,'3A2A6E')
    for k,(x,y,q) in enumerate(((120,520,1.6),(400,470,1.2),(640,440,.9),(820,420,.7))): glow(c,x,y+80,330*q,'FFE27A',.6 if k>0 else .25); poly(c,'FFF3C0',(x-30*q,y),(x+30*q,y),(x+160*q,1100+90*q),(x-160*q,1100+90*q),a=.22 if k else .06); box(c,x-60*q,y-20*q,120*q,30*q,GE if k else '5C6878',8)
    full(c,730,1130,.95,'prall',-1); bust(c,260,1010,1.1,'ich','o',1); return tx(s,T(690,640,'HALT!',120))
def prall_licht():
    s,c=raum('F6D070','E8905A','7A3A4A'); full(c,730,1180,1.9,'prall',-1); w=WHO['ich']; box(c,40,1010,460,900,w['top'],110); box(c,225,930,90,110,w['skin']); ell(c,270,840,112,132,w['skin']); ell(c,270,815,122,126,w['hair']); buch_(c,440,1230,.62,.12); return out(s)
def weste():
    s,c=raum('8AD0B0','3FA08A','1F5A5A'); [ell(c,x,470,16,16,'C9D3DE') for x in(350,780)]; poly(c,'E6F03A',(210,520),(310,480),(350,600),(390,480),(490,520),(510,1080),(190,1080)); line(c,[(350,600),(350,1080)],8,'A0A820'); [box(c,192,y,316,46,'F4F6FA') for y in(760,900)]; brett(c,780,760,1.2); return out(s)
def fund(who,f,nr,m='h'):
    s,c=raum('F29AB0','C05AA0','5A2A6E'); f(c); full(c,870,1260,1.9,'kolb',-1); return tx(s,T(300,500,'NR. '+nr,110),T(300,610,'GEFUNDEN',62,(255,226,110)))
def _kv(c): poly(c,'2E3340',(90,900),(640,700),(680,740),(640,900)); full(c,400,1190,1.5,'gast'); box(c,90,900,550,170,'20242E',12); box(c,100,1040,530,34,'FFFFFF'); [box(c,120+k*52,1040,18,20,'10141C') for k in range(10)]; [line(c,[(x,1070),(x,1250)],26,'20242E') for x in(130,600)]
def _tr(c): bust(c,360,860,.95,'gast2','n'); [line(c,[(360+q*36-18,856),(360+q*36+18,856)],10,'6A3A1E') for q in(-1,1)]; box(c,60,1235,620,700,'2C4A8A'); box(c,100,980,540,270,'F4F6FA',20); box(c,100,960,540,46,'9AD4EA',12); box(c,150,1060,440,120,'BFE6F5',10)
klavier=lambda:fund('gast',_kv,'40')
def truhe():
    s,c=raum('9AD8F0','5A98D8','2E4A8E'); _tr(c); full(c,870,1260,1.9,'kolb',-1); return tx(s,T(300,500,'NR. 12',110),T(300,610,'SCHLÄFT',62,(255,240,150)),T(570,760,'Z z z',70))
def liste():
    s,c=base('5BC0A8','1A5A6E'); glow(c,540,800,700,'FFF6D0',.4); box(c,190,460,700,840,HO,24); box(c,230,520,620,740,'FFFFFF'); box(c,420,430,240,80,'9AA5B4',16); it=[]
    for k,(n,o) in enumerate((('12',0),('17',0),('23',1),('40',0),('50',1))): y=610+k*135; it+=[T(330,y,n,86,(30,40,80)),T(790,y,'OFFEN' if o else 'GEFUNDEN',58,(210,40,50) if o else (47,150,80),'rm')]
    return tx(s,*it)
def glitzer():
    s,c=base('F2B0C8','A04A9A'); box(c,0,1130,W,800,'5A2A6E'); beine(c,540,1230,2.6,'39435F','5A3A28'); r=R(5); [ell(c,r.uniform(290,860),r.uniform(1080,1250),r.uniform(4,11),r.uniform(4,11),[PK,'FFFFFF','FF4FA0'][int(r.integers(0,3))]) for _ in range(90)]; return out(s)
def adele_bild():
    s,c=raum('E8A06A','A8485A','4A1E3E'); box(c,230,430,620,800,GE,16); box(c,265,465,550,730,'3E7A8E'); c.save(); c.rectangle(265,465,550,730); c.clip(); _b=bust(c,540,800,1.25,'adele','n'); c.restore(); box(c,230,1195,620,60,GE); return tx(s,T(540,1222,'SEIT 9 JAHREN VERMISST',42,(90,40,20)))
weste_buch=lambda:P1('ich','a','F2765A','6A1E5A','FFE0A0',lambda c:(poly(c,'17151C',(170,1060),(540,1100),(910,1060),(930,1360),(150,1360)),poly(c,'FFF6E0',(190,1040),(535,1085),(535,1360),(175,1360)),poly(c,'FFF9EA',(545,1085),(890,1040),(905,1360),(545,1360)),[box(c,230+q*360,1140+k*50,240,12,'8A93A5') for q in(0,1) for k in range(4)]),y=640,s=1.5,weste=True)
uhr=lambda:clock('6:00')
def sch(c,x,y,s,si=True): box(c,x-400*s,y-170*s,800*s,340*s,'E8F6D8',14*s); rgb(c,'2FA84F'); c.set_line_width(8*s); rr(c,x-380*s,y-150*s,760*s,300*s,10*s); c.stroke(); si and sig(c,x+190*s,y+80*s,.9*s)
def scheck():
    s,c=base('4FC0A0','1A5A7A'); glow(c,540,800,700,'FFF6D0',.45); buch_(c,540,830,2.15,pi/2); sch(c,540,790,.92); line(c,[(800,1010),(960,1230)],30,GE); ell(c,980,1230,80,60,'E8B08E'); return tx(s,T(210,720,'100.000 €',84,(30,90,50),'lm'))
nummer=lambda:P1('ich','h','F6C445','E0602E','FFF6D0',lambda c:schild(c,540,1130,3.0),y=640,s=1.6)
def beweis():
    s,c=base('E8506A','5B2A9A'); box(c,40,440,1000,860,'20242E',40); box(c,70,470,940,800,'BFE6F5',20); poly(c,'17151C',(110,560),(530,560),(530,1130),(110,1130)); box(c,130,580,380,530,'FFF6E0'); sig(c,320,860,1.1); sch(c,770,850,.55,False); sig(c,770,870,1.1); [ell(c,x,860,190,130,'000000',0) for x in(320,)]; rgb(c,RO); c.set_line_width(12)
    for x in(320,770): c.save(); c.translate(x,850); c.scale(1.25,.95); c.arc(0,0,155,0,2*pi); c.restore(); c.stroke()
    ell(c,110,515,16,16,RO); return tx(s,T(140,515,'LIVE',46,(200,30,50),'lm'),T(990,515,'400.000 ZUSCHAUER',42,(30,40,80),'rm'),T(540,1190,'GLEICHE UNTERSCHRIFT',66,(200,30,50)))
def flucht():
    s,c=tuer_(1); [glow(c,x,620,240,h,.9) for x,h in((400,'4A7AFF'),(690,'FF4A5A'))]; [full(c,x,1230,1.5,'cop') for x in(400,690)]; w=WHO['prall']; box(c,370,1080,340,900,w['top'],100); box(c,500,1010,80,100,w['skin']); ell(c,540,930,92,108,w['skin']); ell(c,540,910,100,102,w['hair']); return out(s)
def teilen():
    s,c=base('6AC0F0','2A5AB0'); glow(c,540,700,760,'FFF6D0',.5); bust(c,290,800,1.25,'ich','h',1); bust(c,790,800,1.25,'adele','h',-1); return tx(s,T(540,450,'100.000 : 2',110),T(290,1290,'50.000 €',84,(255,226,110)),T(790,1290,'50.000 €',84,(255,255,255)))
