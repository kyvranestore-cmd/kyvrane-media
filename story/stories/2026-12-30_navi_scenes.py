from kit import *
WHO.update(ich=dict(skin='D9A27E',hair='4A2C1C',top='F07A2A'),ida=dict(skin='EFCDB4',hair='B58AE0',top='2A2430',long=1),rico=dict(skin='D9A27E',hair='17120F',top='2FA08A'),stramm=dict(skin='EB9A80',hair='5A4A40',top='5C6878',tie='2A7A4A'),cop=dict(skin='B87A55',hair='22345E',top='2A4480'),eier=dict(skin='E6BC9C',hair='C06A2A',top='4F8F4A'),sprecher=dict(skin='EFCDB4',hair='7A3A1E',top='C2405A',long=1))
RO='E0383E'; GE='F6C445'; GD='F2B52A'
def tx(s,*it): return text(out(s),list(it))
def T(x,y,t,sz=60,col='white',an='mm'): return (x,y,t,sz,'Black',col,an)
def poly(c,h,*p,a=1): rgb(c,h,a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def box(c,x,y,w,h,col,r=0,a=1): rgb(c,col,a); (rr(c,x,y,w,h,min(r,w/2,h/2)) if r else c.rectangle(x,y,w,h)); c.fill()
def word(c,x,y,t,sz,col):
    c.select_font_face('Inter Display',0,1); c.set_font_size(sz); rgb(c,col); w=c.text_extents(t)[4]; c.move_to(x-w/2,y); c.show_text(t)
_b=bust
def bust(c,x,y,s,who,mood='n',look=0):
    box(c,x-250*s,y+690*s,500*s,H,'0A0D16'); _b(c,x,y,s,who,mood,look)
    if who=='ida':
        [ell(c,x+q*100*s,y+46*s,11*s,11*s,GE) for q in(-1,1)]; [poly(c,'4A4056',(x+q*50*s,y+140*s),(x+q*130*s,y+175*s),(x+q*40*s,y+330*s)) for q in(-1,1)]; box(c,x-62*s,y+126*s,124*s,44*s,RO,20*s); line(c,[(x,y+190*s),(x,y+560*s)],7*s,'C9CED6'); [line(c,[(x+q*54*s,y+22*s),(x+q*68*s,y+28*s)],4*s,'000000',.25) for q in(-1,1)]
    if who=='stramm': line(c,[(x-34*s,y+50*s),(x,y+44*s),(x+34*s,y+50*s)],15*s,'5A4A40')
    if who=='cop': box(c,x-112*s,y-140*s,224*s,70*s,'22345E',30*s); box(c,x-120*s,y-82*s,240*s,20*s,'101A33',10*s); ell(c,x,y-106*s,16*s,16*s,GE)
    if who=='rico': box(c,x-104*s,y-128*s,208*s,60*s,RO,28*s); box(c,x+20*s,y-84*s,130*s,18*s,'A8262C',9*s)
    if who=='ich': line(c,[(x-90*s,y+170*s),(x-110*s,y+230*s)],6*s,'FFFFFF',.35); box(c,x+60*s,y+230*s,96*s,34*s,'FFFFFF',6*s); word(c,x+108*s,y+256*s,'LEHRER',20*s,'B04A10')
def strahl(top,bot,g):
    s,c=base(top,bot); [poly(c,'FFFFFF',(540,740),(540+1500*math.cos(a),740+1500*math.sin(a)),(540+1500*math.cos(a+.13),740+1500*math.sin(a+.13)),a=.08) for a in np.arange(0,6.28,.42)]; glow(c,540,640,820,g,.35); return s,c
def P1(who,mood,top,bot,g='FFFFFF',f=None,look=0,s=1.7,y=760):
    S,c=strahl(top,bot,g); bust(c,540,y,s,who,mood,look); f and f(c); return out(S)
# ---------- Fahrzeuge ----------
def rad(c,x,y,r): ell(c,x,y,r,r,'14161E'); ell(c,x,y,r*.58,r*.58,'C9CED6'); ell(c,x,y,r*.2,r*.2,'39435F')
def auto(c,x,y,s,q=1,wer=('ida','ich')):
    """Fahrschulauto von der Seite, x,y = Boden Mitte, q=1 faehrt nach rechts"""
    ell(c,x,y,330*s,18*s,'000000',.3); c.save(); c.translate(x,y); c.scale(s*q,s)
    c.move_to(-290,-50); c.line_to(-286,-130); c.curve_to(-280,-160,-230,-160,-205,-165); c.curve_to(-170,-270,-130,-285,-20,-285); c.curve_to(80,-285,110,-250,160,-165); c.curve_to(260,-155,300,-140,300,-60); c.line_to(296,-40); c.line_to(-286,-40); c.close_path(); rgb(c,'FFD23F'); c.fill()
    poly(c,'BFE6F5',(-172,-168),(-138,-250),(-36,-258),(-36,-168)); poly(c,'BFE6F5',(-18,-168),(-18,-258),(50,-250),(122,-168))
    for k,w in enumerate(wer):
        if w: xx=(40,-90)[k]; ell(c,xx,-196,26,32,WHO[w]['skin']); c.arc(xx,-206,28,pi*.95,pi*2.05); rgb(c,WHO[w]['hair']); c.fill(); ell(c,xx+12,-198,4,5,'1A1512')
    box(c,-284,-104,580,24,'2A2430'); box(c,-26,-160,5,110,'C99A1E'); box(c,-5,-150,40,9,'C99A1E',4); ell(c,286,-128,14,18,'FFFFFF'); box(c,-292,-134,16,34,RO,5); [rad(c,k,-44,52) for k in(-190,196)]
    c.restore(); c.save(); c.translate(x-20*s*q,y-285*s); c.scale(s,s); box(c,-118,-62,236,60,'2F6FE0',10); word(c,0,-20,'FAHRSCHULE',34,'FFFFFF'); c.restore()
def van(c,x,y,s,q=1,wer='stramm',tuer=False,col='22242E'):
    ell(c,x,y,340*s,18*s,'000000',.35); c.save(); c.translate(x,y); c.scale(s*q,s)
    c.move_to(-310,-44); c.line_to(-310,-350); c.curve_to(-308,-376,-290,-380,-270,-380); c.line_to(110,-380); c.curve_to(180,-380,210,-300,240,-200); c.curve_to(300,-190,320,-170,320,-110); c.line_to(320,-44); c.close_path(); rgb(c,col); c.fill()
    poly(c,'9AD4EA',(80,-340),(120,-340),(196,-206),(80,-206)); box(c,-310,-120,630,10,'4A4F60'); box(c,50,-350,5,300,'0E1016'); ell(c,308,-150,14,18,'FFF6D8')
    if wer: ell(c,116,-240,24,30,WHO[wer]['skin']); c.arc(116,-250,26,pi*.95,pi*2.05); rgb(c,WHO[wer]['hair']); c.fill()
    if tuer: box(c,56,-350,150,300,'FFE9A0',8); 
    [rad(c,k,-48,58) for k in(-200,205)]; c.restore()
def vanfront(c,x,y,s,licht=True):
    ell(c,x,y,300*s,24*s,'000000',.4); box(c,x-250*s,y-620*s,500*s,590*s,'1B1D26',50*s); box(c,x-210*s,y-570*s,420*s,230*s,'9AD4EA',26*s); poly(c,'FFFFFF',(x-150*s,y-345*s),(x-60*s,y-565*s),(x+10*s,y-565*s),(x-80*s,y-345*s),a=.35)
    ell(c,x-90*s,y-420*s,58*s,70*s,'0E1016'); box(c,x-170*s,y-360*s,160*s,30*s,'0E1016',12*s); ell(c,x-112*s,y-430*s,9*s,9*s,'FFFFFF'); ell(c,x-68*s,y-430*s,9*s,9*s,'FFFFFF'); box(c,x-120*s,y-260*s,240*s,90*s,'39435F',14*s); [box(c,x-104*s,y-246*s+k*26*s,208*s,10*s,'14161E') for k in range(3)]; box(c,x-250*s,y-120*s,500*s,60*s,'39435F',20*s)
    for q in(-1,1): ell(c,x+q*185*s,y-215*s,46*s,46*s,'FFF6D8'); licht and glow(c,x+q*185*s,y-215*s,300*s,'FFF1C0',.9); box(c,x+q*200*s-40*s,y-50*s,80*s,60*s,'0A0B10',14*s); box(c,x+q*285*s-26*s,y-480*s,52*s,90*s,'1B1D26',12*s)
def navi(l1,l2='',wut=0,pf=None):
    s,c=base('38C0C8' if not wut else 'E8503A','1C6E8E' if not wut else '7A1430'); box(c,0,1130,W,800,'2A2430'); box(c,0,1110,W,30,'463C52'); [box(c,90+k*330,1190,240,120,'16121C',20) for k in range(3)]; [line(c,[(120+k*330,1220+j*22),(300+k*330,1220+j*22)],8,'463C52') for k in range(3) for j in range(4)]
    box(c,460,950,160,180,'16121C',20); box(c,90,440,900,560,'0E1016',50); lin(c,0,470,0,970,(0,'DDF3C8',1),(1,'A8DC9A',1)) if not wut else rgb(c,'FFC9B0'); rr(c,122,472,836,496,26); c.fill()
    c.save(); rr(c,122,472,836,496,26); c.clip(); line(c,[(300,990),(300,820),(760,700),(1000,700)],60,'FFFFFF'); line(c,[(560,440),(560,990)],40,'FFFFFF',.8); line(c,[(300,990),(300,820),(700,716)],24,'2F6FE0' if not wut else RO); poly(c,'2F6FE0' if not wut else RO,(300,800),(262,890),(300,868),(338,890)); box(c,122,472,836,210,'17305A' if not wut else '6A0E1E'); c.restore()
    ell(c,920,1040-60,0.1,.1,'000000')
    return tx(s,(540,540 if l2 else 577,l1,74 if len(l1)<20 else 62,'Black','white','mm'),*([(540,625,l2,66 if len(l2)<22 else 56,'Black',(255,220,90),'mm')] if l2 else []))
navi_v=lambda:navi('Bitte nicht umdrehen.','Sie werden verfolgt.'); navi_ida=lambda:navi('Fahren Sie weiter,','HILDE.'); navi_w=lambda:navi('DAS WAR FALSCH!','RECHTS, sagte ich!',1); navi_f=lambda:navi('Finger weg, Fahrlehrer.','ICH SEHE EUCH.',1); navi_d=lambda:navi('Danke. Genau dafür','habe ich euch gebraucht.',1)
# ---------- Orte ----------
def himmel(c,abend=0): glow(c,860,470,300,'FFF6C0',.8); [ell(c,x+d,y+abs(d)*.15,70,34,'FFFFFF',.75) for x,y in((200,520),(720,600)) for d in(-60,0,60)]
def strasse(y=1080,top='6CC8F0',bot='D8F2F8',stadt=True,see=False):
    s,c=base(top,bot); himmel(c); r=R(6)
    if stadt:
        for k in range(8): h=int(r.integers(240,440)); x=k*140-10; col=['F2836B','F6C36B','7CC4A8','E58FB0','8FA8E8'][k%5]; box(c,x,y-h,132,h,col); poly(c,'8E4A3E',(x-6,y-h),(x+138,y-h),(x+66,y-h-70)); [box(c,x+18+a*54,y-h+30+b*84,38,50,'FFF3C8',5) for a in range(2) for b in range(h//90)]
    else:
        poly(c,'7CC46A',(0,y-60),(250,y-190),(560,y-70),(860,y-210),(W,y-90),(W,y),(0,y)); poly(c,'5FAE58',(0,y-20),(350,y-90),(700,y-20),(W,y-60),(W,y+4),(0,y+4))
    if see: box(c,0,y-90,W,94,'2F8FC8'); [box(c,k*150+20,y-60+(k%2)*24,80,6,'FFFFFF',3,.5) for k in range(8)]
    box(c,0,y,W,H,'8A93A5'); box(c,0,y+40,W,H,'4A5064'); [box(c,-40+k*230,y+230,130,16,'FFFFFF',6) for k in range(6)]; return s,c
def schnell(c,y0=700,y1=1250): r=R(2); [box(c,r.uniform(-50,900),r.uniform(y0,y1),r.uniform(120,320),5,'FFFFFF',2,.45) for _ in range(16)]
jagd2=lambda:jagd('stramm')
def jagd(w='tuer'):
    s,c=strasse(); van(c,250,1240,.72,1,w); w=='tuer' and ell(c,334,1064,25,30,'101218'); auto(c,790,1250,.8); schnell(c); return tx(s,T(330,520,'HUUUP!',110,(224,56,62)))
def van_v():
    s,c=base('6CC8F0','D8F2F8'); poly(c,'4A5064',(420,760),(660,760),(1300,H),(-220,H)); poly(c,'7CC46A',(0,760),(420,760),(-220,H),(0,H)); poly(c,'7CC46A',(W,760),(660,760),(1300,H)); vanfront(c,540,1330,1.3); return out(s)
def van_fest():
    s,c=strasse(); vanfront(c,540,1240,1.0)
    for x in(170,910): stand(c,x,1330,1.0,'KÄSE',GE)
    r=R(1); [ell(c,r.uniform(280,800),r.uniform(1240,1330),34,24,'F6D060') for _ in range(9)]; return out(s)
def stand(c,x,y,s,t,col):
    [box(c,x+q*150*s-8*s,y-420*s,16*s,420*s,'8E5A34') for q in(-1,1)]; box(c,x-170*s,y-190*s,340*s,190*s,'A8683A',8)
    for k in range(6): box(c,x-186*s+k*62*s,y-450*s,62*s,90*s,'FFFFFF' if k%2 else col,14*s)
    [ell(c,x-120*s+k*60*s,y-206*s,30*s,24*s,col) for k in range(5)]; word(c,x,y-80*s,t,64*s,'FFFFFF')
def markt():
    s,c=strasse(1000); stand(c,190,1200,1.0,'KÄSE',GE); stand(c,890,1200,1.0,'BLUMEN','F06AA0'); full(c,540,1210,1.35,'eier'); eierp(c,540,1000,.7); box(c,0,1330,W,600,'FFD23F',60); box(c,0,1300,W,40,'C99A1E',20); return out(s)
def eierp(c,x,y,s): box(c,x-190*s,y,380*s,90*s,'B8A48A',14*s); [ell(c,x-150*s+k*60*s,y-6*s-(j*36*s),27*s,34*s,'FFF1DC' if (k+j)%2 else 'F0CFA8') for j in range(3) for k in range(6-j)]
def eier():
    s,c=strahl('8ED8A0','3E9A78','FFFFFF'); bust(c,540,620,1.25,'eier','o'); eierp(c,540,1060,1.7); return out(s)
def kreuz_l():
    s,c=base('8FD07A','5FAE58'); box(c,420,230,240,1700,'4A5064'); box(c,0,800,W,240,'4A5064'); [box(c,532,250+k*120,16,60,'FFFFFF') for k in range(13) if not 780<250+k*120<1040]; [box(c,30+k*120,912,60,16,'FFFFFF') for k in range(9) if not 400<30+k*120<670]
    for x,y,k in((60,520,'F2836B'),(760,480,'F6C36B'),(800,1110,'E58FB0'),(70,1120,'8FA8E8')): box(c,x,y,250,220,k,14); box(c,x+20,y+20,210,80,'FFFFFF',8,.35)
    c.save(); c.translate(300,920); c.rotate(-pi/2+.12); box(c,-62,-120,124,240,'FFD23F',34); box(c,-48,-60,96,60,'BFE6F5',12); box(c,-48,56,96,36,'BFE6F5',10); box(c,-50,4,100,40,'2F6FE0',8); c.restore()
    line(c,[(700,960),(900,960)],30,GE); poly(c,GE,(880,890),(1000,960),(880,1030)); line(c,[(540,1240),(540,960),(440,920)],16,RO,.8); return tx(s,T(835,1080,'NAVI: RECHTS',42),T(235,740,'HILDE: LINKS',44))
def schild_lr():
    s,c=strahl('6CC8F0','3A7AC8','FFFFFF'); box(c,524,760,32,620,'8A93A5'); poly(c,'2F6FE0',(140,440),(900,440),(980,530),(900,620),(140,620)); poly(c,RO,(940,670),(180,670),(100,760),(180,850),(940,850)); return tx(s,T(530,530,'LINKS',120),T(560,760,'RECHTS',120),T(540,980,'?',240,(255,230,120)))
def uebung():
    s,c=strasse(1000,stadt=False); [poly(c,'FF7A2A',(x-34,y),(x+34,y),(x,y-100)) or box(c,x-24,y-44,48,14,'FFFFFF') for x,y in((420,1130),(640,1100),(960,1130))]; auto(c,730,1290,.78,wer=('ida',None)); full(c,190,1290,1.7,'ich',1); box(c,372,890,50,96,'16121C',8); line(c,[(410,890),(410,820)],8,'16121C'); [(c.set_line_width(9),rgb(c,GE),c.arc(420,850,60+k*44,-.6,.6),c.stroke()) for k in range(3)]; return out(s)
def innen(m1,m2,l1=1,l2=-1,mid=None,heck=False):
    s,c=base('6CC8F0','D8F2F8'); himmel(c); box(c,0,0,W,380,'2A2430'); box(c,0,380,W,1000,'BFE6F5'); box(c,120,470,840,330,'E8F6FA',40)
    if mid=='van': vanfront(c,540,800,.5)
    for x in(110,610): box(c,x,700,360,700,'463C52',70); box(c,x+90,560,180,160,'463C52',50)
    bust(c,290,740,1.25,'ida',m1,l1); bust(c,790,740,1.25,'ich',m2,l2); box(c,0,1240,W,700,'2A2430',40); c.set_line_width(38); rgb(c,'0E1016'); c.arc(290,1350,190,pi,2*pi); c.stroke(); box(c,480,1170,150,100,'0E1016',14); box(c,492,1182,126,76,'38C0C8',8)
    return out(s)
innen_o=lambda:innen('o','o'); innen_n=lambda:innen('n','o',-1,1)
ich_n=lambda:P1('ich','n','FFB45A','E8703A'); ich_um=lambda:innen('n','o',0,-1,'van'); ich_o=lambda:P1('ich','o','FF6A5A','8E1E3E',f=lambda c:word(c,540,470,'RECHTS!!!',150,'FFFFFF'),y=850)
def lenk(c): c.set_line_width(46); rgb(c,'0E1016'); c.arc(540,1500,300,pi*1.02,pi*1.98); c.stroke()
ida_h=lambda:P1('ida','h','FF8FB8','C0407A',f=lenk); ida_o=lambda:P1('ida','o','4A5AB8','241E5A','9AB8FF'); ida_n=lambda:P1('ida','n','38C0A8','146A6A'); ida_h2=lambda:P1('ida','h','FFD060','F08A3A',look=1)
def fg(c,x,y,s): box(c,x-60*s,y-130*s,120*s,260*s,'16121C',20*s); box(c,x+20*s,y-260*s,22*s,140*s,'16121C',10*s); box(c,x-42*s,y-108*s,84*s,54*s,'C6FF3D',8*s); [box(c,x-40*s,y-30*s+k*30*s,80*s,14*s,'463C52',6*s) for k in range(4)]; ell(c,x+60*s,y-20*s,12*s,26*s,RO)
def ida_funk(): return P1('ida','h','8A6AF0','3A2A9A',f=lambda c:(fg(c,790,1010,1.35),ell(c,800,1120,80,54,'EFCDB4')))
def ida_funk2(): return P1('ida','o','F0A03A','B0402A',f=lambda c:(fg(c,790,1090,1.35),ell(c,800,1200,80,54,'EFCDB4')),y=800)
def funk():
    s,c=strahl('F07A2A','B04A10','FFE27A'); box(c,0,1050,W,130,'3A2A22'); box(c,410,1030,260,170,GE,20); box(c,440,1060,200,110,'3A2A22',10); box(c,0,1180,W,800,'22345E'); fg(c,790,900,1.9); glow(c,790,900,420,'C6FF3D',.35); return out(s)
def werkzeug(c): [line(c,[(90+k*100,330),(90+k*100,470)],22,'C9CED6') for k in range(10)]; [ell(c,90+k*100,330,26,26,'C9CED6') for k in range(10)]
def rico_w():
    s,c=base('F6C36B','D8823A'); box(c,40,280,1000,230,'8E5A34',16); werkzeug(c); bust(c,400,780,1.4,'rico','h',1); box(c,640,930,360,250,'0E1016',26); box(c,662,952,316,206,'38C0C8',14); ell(c,660,1130,50,44,'D9A27E'); poly(c,RO,(700,860),(960,830),(975,910),(715,940)); return tx(s,T(838,886,'GRATIS',56),T(820,1055,'NAVI',84))
rico_h=lambda:P1('rico','h','2FA08A','0E4A4A',f=lambda c:word(c,540,480,'DAS PERFEKTE TAXI',86,'FFE27A'),y=830,s=1.55)
def rico_auto():
    s,c=base('6CC8F0','D8F2F8'); box(c,0,0,W,380,'2A2430'); box(c,90,460,900,360,'E8F6FA',40); box(c,320,640,440,760,'463C52',80); bust(c,540,740,1.4,'rico','n',1); box(c,0,1230,W,700,'2A2430',40); c.set_line_width(44); rgb(c,'0E1016'); c.arc(500,1400,240,pi,2*pi); c.stroke(); box(c,790,1000,250,180,'0E1016',18); box(c,806,1016,218,148,'38C0C8',10); [(c.set_line_width(10),rgb(c,GE),c.arc(910,1090,20+k*28,-pi*.8,-pi*.2),c.stroke()) for k in range(3)]; return out(s)
def studio():
    s,c=base('B04A7A','5A1E4E'); [poly(c,'8E3260',(k*135,230),(k*135+67,300),(k*135,370),(k*135-67,300)) for k in range(9)]; [box(c,k*180+10,400,160,160,'8E3260',10) for k in range(6)]; bust(c,460,760,1.45,'sprecher','h',1); c.set_line_width(26); rgb(c,'16121C'); c.arc(460,740,190,pi*1.08,pi*1.92); c.stroke(); [box(c,460+q*180-32,680,64,130,'16121C',26) for q in(-1,1)]
    line(c,[(1080,1160),(860,1000),(820,900)],22,'16121C'); box(c,760,690,110,220,'C9CED6',50); [line(c,[(770,730+k*36),(860,730+k*36)],6,'8A93A5') for k in range(4)]; box(c,360,410,360,90,RO,20); return tx(s,T(540,455,'AUFNAHME',58))
def tipper():
    s,c=base('1E2A6A','0E1238'); glow(c,540,1000,700,'38C0C8',.6); ell(c,540,650,140,165,'0A0B1A'); poly(c,'0A0B1A',(300,1000),(380,830),(700,830),(780,1000),(840,1300),(240,1300)); box(c,250,900,580,330,'39435F',22); ell(c,540,1065,34,34,'8A93A5'); box(c,170,1230,740,44,'5C6878',12); [ell(c,x,1226,64,34,'D9A27E') for x in(350,730)]; box(c,170,400,740,130,'C6FF3D',30); return tx(s,T(540,465,'Sie werden verfolgt|',62,(16,20,28)))
def kamera():
    s,c=base('5C6878','2A2430'); box(c,500,230,80,240,'16121C'); box(c,140,460,800,270,'16121C',90); box(c,175,490,730,210,'BFE6F5',70); ell(c,400,600,44,56,'EFCDB4'); ell(c,680,600,44,56,'D9A27E'); box(c,380,800,320,200,'0E1016',40); ell(c,540,900,72,72,'39435F'); ell(c,540,900,44,44,'0A0B10'); ell(c,522,882,12,12,'FFFFFF'); ell(c,650,840,16,16,'FF3A3A'); glow(c,650,840,280,'FF3A3A',.95); return out(s)
def polauto(c,x,y,s): van(c,x,y,s,-1,'cop',col='F4F6FA'); c.save(); c.translate(x,y); c.scale(s,s); box(c,-310,-190,620,70,'2F6FE0'); word(c,60,-136,'POLIZEI',54,'FFFFFF'); box(c,-40,-416,120,40,'2F6FE0',14); c.restore(); glow(c,x+20*s,y-400*s,280*s,'4A8AFF',.9)
def sperre():
    s,c=strasse(stadt=False); polauto(c,290,1170,.72); polauto(c,840,1130,.6); box(c,60,1180,960,70,'FFFFFF',10)
    for k in range(8): poly(c,RO,(80+k*120,1180),(140+k*120,1180),(110+k*120,1250),(60+k*120,1250))
    [box(c,x,1250,24,90,'8A93A5') for x in(150,910)]; box(c,420,1000,240,150,RO,20); return tx(s,T(540,1075,'HALT',90))
def horn(c,x,y,s,r=-.12):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.move_to(-240,-26); c.line_to(60,-44); c.curve_to(150,-60,190,-110,230,-170); c.line_to(230,170); c.curve_to(190,110,150,60,60,44); c.line_to(-240,26); c.close_path(); lin(c,0,-150,0,150,(0,'FFE98A',1),(.5,GD,1),(1,'B87A14',1)); c.fill(); ell(c,230,0,46,172,'FFE98A'); ell(c,234,0,34,144,'8E5A10'); [box(c,k,-52,22,104,'FFF3B0',8) for k in(-160,-40)]; box(c,-280,-40,48,80,'B87A14',12); box(c,-120,50,30,90,'B87A14',8); box(c,-140,130,70,24,'B87A14',8); c.restore(); [poly(c,'FFFFFF',(a,b-34),(a+9,b-9),(a+34,b),(a+9,b+9),(a,b+34),(a-9,b+9),(a-34,b),(a-9,b-9)) for a,b in((x-150*s,y-110*s),(x+130*s,y-200*s),(x+60*s,y+130*s))]
def _mus(da):
    s,c=base('4A7AB8','223A6A'); [box(c,x,230,90,1000,'FFFFFF',a=.13) for x in(60,930)]; box(c,0,1230,W,700,'8A4A3A'); poly(c,'FFFFFF',(440,230),(640,230),(860,1000),(220,1000),a=.13); box(c,330,1000,420,250,'F4EFE2',10); box(c,300,970,480,40,'D8CFB8',8)
    if da: glow(c,540,790,460,'FFE27A',.7); horn(c,540,800,.95)
    else: c.set_dash([24,18]); c.set_line_width(8); rgb(c,'FFFFFF',.9); rr(c,310,640,460,300,30); c.stroke(); c.set_dash([])
    return tx(s,T(540,1100,'NEBELHORN',58,(60,50,40)),T(540,1170,'2 Mio. €',54,(176,74,16)),*([T(540,790,'WEG!',130,(255,220,90))] if not da else [T(540,520,'+20.000 €',120,(198,255,61))]))
museum=lambda:_mus(0); museum2=lambda:_mus(1)
cop_n=lambda:P1('cop','n','8FB8E8','4A6AA8',s=1.6)
def cop_h():
    s,c=strasse(stadt=False); auto(c,700,1290,.95); full(c,190,1290,1.9,'cop',1); return tx(s,T(290,560,'WEITER!',90,(40,70,140)))
def linksran():
    s,c=base('8FD07A','5FAE58'); poly(c,'4A5064',(330,230),(750,230),(830,H),(250,H)); [box(c,530,260+k*130,20,70,'FFFFFF') for k in range(13)]; c.save(); c.translate(225,900); c.rotate(-.35); box(c,-100,-200,200,400,'FFD23F',50); box(c,-78,-100,156,90,'BFE6F5',16); box(c,-76,96,152,60,'BFE6F5',14); box(c,-84,10,168,66,'2F6FE0',10); c.restore(); line(c,[(880,1050),(880,760)],0.1,'FFFFFF'); return tx(s,T(895,800,'RECHTS',50),T(895,870,'wäre hier',42),T(225,620,'HILDE',62))
def kof(gross=False):
    s,c=base('FFD23F','E8A81E'); box(c,70,430,940,800,'C99A1E',60); box(c,110,470,860,720,'2A2430',50); return s,c
def koffer():
    s,c=kof(); glow(c,600,900,560,'FFD860',.8); horn(c,560,920,1.25); c.save(); c.translate(290,600); rad(c,0,0,190); c.restore(); ell(c,130,700,50,60,'D9A27E'); ell(c,440,470,50,46,'D9A27E'); return out(s)
def horn_nah():
    s,c=strahl('E0508A','6A1E6A','FFE27A'); glow(c,540,780,600,'FFD860',.7); horn(c,530,780,1.65); return tx(s,T(540,1200,'2.000.000 €',120,(255,225,100)))
def van_tuer():
    s,c=strasse(1000,'FF9A6A','FFE0A0',False); van(c,500,1300,1.35,1,None,True); glow(c,690,1040,320,'FFE27A',.6); poly(c,'101218',(600,1300),(760,1300),(700,1200),(650,1200),a=.4); c.save(); c.translate(678,1290); c.scale(1.35,1.35); ell(c,0,-250,28,34,'101218'); box(c,-44,-216,88,130,'101218',24); [box(c,q*22-12,-100,24,96,'101218',8) for q in(-1,1)]; c.restore(); return out(s)
def uhr_(c,x,y,s,kaputt=False):
    c.save(); c.translate(x,y); kaputt and c.scale(1.25,.45); c.scale(s,s); box(c,-22,-150,44,50,'8A93A5',8); ell(c,0,0,110,110,'8A93A5'); ell(c,0,0,90,90,'FFFFFF'); line(c,[(0,0),(0,-66)],9,RO); line(c,[(0,0),(40,20)],9,'16121C')
    if kaputt: line(c,[(-80,-30),(-20,10),(-10,-40),(40,50),(80,30)],7,'16121C')
    c.restore()
stramm_v=lambda:P1('stramm','n','FFC46A','E8823A',f=lambda c:(uhr_(c,820,1080,1.1),ell(c,850,1210,64,48,'EB9A80')),s=1.55)
def stramm_a():
    WHO['stramm']['skin']='E85A44'; r=P1('stramm','a','F6D24A','F0902A',f=lambda c:word(c,540,450,'FRAU QUAST!',130,'B01E2E'),y=820); WHO['stramm']['skin']='EB9A80'; return r
def uhr():
    s,c=base('7CC4A8','3E8A78'); [(box(c,x,430,440,560,'000000',30,.2),box(c,x-10,415,440,560,'F4F2EC',30),box(c,x-10,415,440,130,RO,30)) for x in(80,580)]; line(c,[(100,600),(480,930)],24,RO); line(c,[(480,600),(100,930)],24,RO); line(c,[(720,1080),(780,1140),(890,1010)],30,'2FA84F'); return tx(s,T(290,480,'MEIN PLAN',56),T(790,480,'ECHT',56),T(290,760,'17:00',130,(40,44,60)),T(790,760,'16:00',130,(40,44,60)))
def horn_str():
    s,c=strahl('8FA8E8','4A5AB8','FFFFFF'); bust(c,330,760,1.3,'stramm','n',1); horn(c,790,980,.85); ell(c,700,1090,56,48,'D9A27E'); box(c,600,430,420,170,'FFFFFF',40); poly(c,'FFFFFF',(620,590),(720,590),(560,660)); return tx(s,T(810,480,'Gehört nicht',52,(40,44,60)),T(810,545,'zur Prüfung.',52,(40,44,60)))
def motorrad():
    s,c=strasse(1000,'FF9A6A','FFE0A0',False); x,y=540,1290; [ell(c,x-400+k*50,y-20-k%3*20,60,40,'E8D9B8',.6) for k in range(5)]; rad(c,x-190,y-90,90); rad(c,x+210,y-90,90); line(c,[(x-190,y-90),(x-40,y-190),(x+120,y-190),(x+210,y-90)],36,'2A2430'); line(c,[(x+210,y-90),(x+140,y-330)],20,'8A93A5'); box(c,x-10,y-270,170,90,RO,40); box(c,x-190,y-260,190,40,'16121C',18); line(c,[(x-60,y-270),(x+60,y-210),(x+30,y-70)],44,'2FA08A'); poly(c,'2FA08A',(x-120,y-270),(x-20,y-270),(x+10,y-500),(x-90,y-500)); line(c,[(x-20,y-470),(x+60,y-400),(x+130,y-340)],38,'2FA08A'); bust_k(c,x-40,y-580); ell(c,x-230,y-420,74,78,RO); box(c,x-250,y-450,90,50,'16121C',14); line(c,[(x-80,y-470),(x-170,y-400)],36,'2FA08A'); return out(s)
def bust_k(c,x,y): c.save(); c.translate(x,y); c.scale(.72,.72); ell(c,0,0,98,118,'D9A27E'); c.arc(0,-20,104,pi*.98,pi*2.02); rgb(c,'17120F'); c.fill(); [ell(c,20+q*36,0,13,14,'FFFFFF') for q in(-1,1)]; [ell(c,24+q*36,0,7,9,'1A1512') for q in(-1,1)]; rgb(c,'FFFFFF'); c.arc(24,48,34,0,pi); c.fill(); c.restore()
def weg():
    s,c=strasse(1000,'FF9A6A','FFE0A0',False); auto(c,720,1200,.85,1,('rico',None)); [ell(c,330-k*46,1180-(k%3)*26,64,46,'E8D9B8',.75) for k in range(7)]; horn(c,560,990,.001); [full(c,120+k*130,1340,1.15,w,1) for k,w in enumerate(('ich','ida','stramm'))]; return out(s)
def schiff(c,x,y,s,rampe=False,ban=False,wer=False):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-300,-330,560,130,'FFFFFF',20); box(c,-220,-430,380,110,'FFFFFF',20); [ell(c,-250+k*80,-265,22,22,'38A0D8') for k in range(7)]; [box(c,-190+k*84,-400,56,50,'38A0D8',8) for k in range(4)]; box(c,-60,-540,100,120,RO,10); box(c,-60,-510,100,26,'FFFFFF'); poly(c,'F4F6FA',(-430,-210),(430,-210),(350,0),(-370,0)); poly(c,'2F6FE0',(-398,-60),(372,-60),(350,0),(-370,0))
    if rampe: box(c,-428,-190,150,130,'16121C',10); poly(c,'8A93A5',(-428,-70),(-290,-70),(-560,50),(-640,50))
    if ban: box(c,-250,-190,570,110,GE,10)
    c.restore()
def meer(top='6CC8F0',bot='D8F2F8',y=1000): s,c=base(top,bot); himmel(c); box(c,0,y,W,H,'2F8FC8'); r=R(8); [box(c,r.uniform(-40,W),r.uniform(y+20,1900),r.uniform(60,160),7,'FFFFFF',3,.45) for _ in range(40)]; return s,c
def faehre():
    s,c=meer(); schiff(c,560,1140,.95,True); box(c,0,1190,300,740,'8A93A5'); return tx(s,T(560,540,'ABFAHRT 17:00',90,(30,60,120)))
def rampe():
    s,c=meer(); schiff(c,680,1130,.95,True); box(c,0,1175,W,760,'8A93A5'); box(c,0,1175,W,16,GE); auto(c,170,1330,.5,1,('rico',None)); schnell(c,1190,1330); return out(s)
def schiff_weg():
    s,c=meer('FFB45A','FFE9B0'); schiff(c,520,1090,1.0); [ell(c,560-k*60,500-k*26,50+k*12,36+k*8,'FFFFFF',.7) for k in range(5)]; box(c,0,1300,W,630,'8A93A5'); box(c,0,1300,W,16,GE); return tx(s,T(790,640,'TUUUT!',110,(224,56,62)))
def banner():
    s,c=meer(); c.save(); c.translate(540,1330); c.scale(1.9,1.9); box(c,-300,-420,600,240,'FFFFFF',20); [ell(c,-240+k*96,-350,30,30,'38A0D8') for k in range(6)]; [ell(c,-240+k*96,-438,20,24,['E6BC9C','B87A55'][k%2]) for k in range(6)]; [box(c,-262+k*96,-470,44,20,'22345E',8) for k in range(6)]; box(c,-300,-210,600,170,'F4F6FA'); box(c,-300,-60,600,40,'2F6FE0'); box(c,-272,-268,544,176,GE,12); c.restore(); return tx(s,T(540,890,'BETRIEBSAUSFLUG',86,(40,34,20)),T(540,1010,'DER POLIZEI',120,(176,30,46)),T(540,1100,'200 Gäste',62,(40,34,20)))
def kuchen(c,x,y,s): poly(c,'F2C98A',(x-50*s,y),(x+50*s,y-20*s),(x+50*s,y+40*s),(x-50*s,y+40*s)); box(c,x-54*s,y-22*s,108*s,20*s,'FF7FB5',8*s)
def deck():
    s,c=meer(y=760); box(c,0,1150,W,800,'C98B5A'); [box(c,0,1150+k*60,W,5,'8E5A34') for k in range(12)]; [line(c,[(0,y),(W,y)],14,'FFFFFF') for y in(900,1010)]
    [bust(c,x,y,.62,'cop','h' if k%3 else 'n',1 if x<540 else -1) for k,(x,y) in enumerate(((110,620),(330,560),(750,560),(970,620)))]; bust(c,540,800,1.1,'rico','o'); [bust(c,x,960,.8,'cop','h',l) for x,l in((150,1),(930,-1))]; kuchen(c,290,1190,1.1); kuchen(c,790,1190,1.1); [(c.set_line_width(14),rgb(c,'C9CED6'),c.arc(500+k*80,1260,36,0,2*pi),c.stroke()) for k in range(2)]; return out(s)
def hinter():
    s,c=base('6CC8F0','D8F2F8'); himmel(c); box(c,0,820,W,900,'8FD07A'); poly(c,'4A5064',(505,820),(575,820),(1000,H),(80,H)); [poly(c,'FFFFFF',(540-a*.012,820+a),(540+a*.012,820+a),(540+a*.016,820+a*1.25),(540-a*.016,820+a*1.25)) for a in(60,120,220,380)]
    x,y,q=540,960,1.1; box(c,x-70*q,y-84*q,140*q,74*q,'FFD23F',18*q); box(c,x-52*q,y-120*q,104*q,50*q,'BFE6F5',12*q); box(c,x-50*q,y-150*q,100*q,28*q,'2F6FE0',6); [box(c,x+k*50*q-14*q,y-60*q,28*q,18*q,RO,5) for k in(-1,1)]; [box(c,x+k*50*q-12*q,y-14*q,24*q,18*q,'14161E',5) for k in(-1,1)]
    box(c,0,1240,W,700,'22242E',60); c.set_line_width(44); rgb(c,'0A0B10'); c.arc(330,1420,230,pi,2*pi); c.stroke(); [ell(c,330+k*215,1330,46,40,'EFCDB4') for k in(-1,1)]; poly(c,'22242E',(0,380),(60,380),(0,1240)); poly(c,'22242E',(W,380),(1020,380),(W,1240)); return out(s)
def sprung():
    s,c=base('6CC8F0','D8F2F8'); himmel(c); poly(c,'8FD07A',(0,1050),(330,960),(700,1240),(W,1300),(W,H),(0,H)); poly(c,'4A5064',(0,1080),(330,990),(700,1270),(W,1330),(W,1400),(0,1400)); c.save(); c.translate(610,960); c.rotate(-.2); c.translate(-610,-960); van(c,610,960,.95,1,'ida'); c.restore(); schnell(c,560,1000); return out(s)
def mais():
    s,c=base('6CC8F0','D8F2F8'); himmel(c); box(c,0,1000,W,900,'C9A23A'); r=R(3)
    def halm(x,y,k): line(c,[(x,y),(x,y-260*k)],12*k,'4F8F3A'); [line(c,[(x,y-j*60*k),(x+q*50*k,y-j*60*k-50*k)],10*k,'5FAE48') for j in(1,2,3) for q in(-1,1)]; ell(c,x+12*k,y-170*k,14*k,36*k,GE)
    [halm(20+k*54,1090,.9) for k in range(21)]; van(c,520,1230,1.0,1,'ida'); [halm(10+k*70,1400+r.uniform(-20,20),1.0) for k in range(17) if k%5!=2]; [ell(c,r.uniform(100,950),r.uniform(640,900),14,30,GE) for _ in range(14)]; return out(s)
def schluessel():
    s,c=strahl('F0508A','7A1E6A','FFE27A'); bust(c,270,830,1.15,'stramm','n',1); bust(c,830,830,1.15,'ida','h',-1); c.save(); c.translate(550,560); c.rotate(.5); c.set_line_width(26); rgb(c,GE); c.arc(0,0,52,0,2*pi); c.stroke(); box(c,50,-14,170,28,GE,8); box(c,150,10,22,44,GE); box(c,190,10,22,34,GE); c.restore(); return tx(s,T(540,440,'DIE PRÜFUNG LÄUFT',84))
def plan():
    s,c=base('8FD07A','5FAE58'); box(c,0,430,360,430,'2F8FC8'); box(c,430,760,220,1170,'4A5064'); box(c,0,760,W,220,'4A5064'); [box(c,532,1000+k*110,16,56,'FFFFFF') for k in range(8)]; box(c,730,470,310,270,'F4F6FA',16); box(c,730,470,310,90,'2F6FE0',16); [box(c,760+k*92,600,60,60,'9AD4EA',6) for k in range(3)]; schiff(c,190,720,.38); line(c,[(540,1290),(540,870),(860,870)],34,GE); poly(c,GE,(840,800),(960,870),(840,940)); return tx(s,T(885,516,'POLIZEI',62),T(180,920,'KAI',70),T(810,1040,'DA SOLL ER REIN',40))
def boden():
    s,c=meer(); schiff(c,760,1010,.45); box(c,0,1130,W,800,'8A93A5'); box(c,0,1130,W,16,GE); bust(c,300,830,1.05,'ich','s',1); bust(c,790,800,1.05,'stramm','n',-1); paper(c,560,960,250,300,-.08,0); return tx(s,T(720,1040,'L',90,(47,111,224)),T(720,1150,'R',90,(224,56,62)),T(620,1040,'?',80,(40,44,60)))
def talk_():
    s,c=strahl('FFB45A','E0508A','FFFFFF'); bust(c,280,780,1.25,'ich','o',1); bust(c,800,780,1.25,'ida','h',-1); return out(s)
def neun():
    s,c=base('F6D24A','F0902A'); r=R(5)
    for k in range(9): x=90+(k%3)*310; y=440+(k//3)*250; paper(c,x,y,270,215,r.uniform(-.08,.08),0); line(c,[(x+60,y+60),(x+210,y+160)],22,RO); line(c,[(x+210,y+60),(x+60,y+160)],22,RO)
    c.save(); c.translate(540,1230); c.rotate(-.05); box(c,-330,-70,660,130,RO,20); c.restore(); return tx(s,T(540,1225,'9 x ABSICHT',96))
def hand():
    s,c=strahl('8ED8F0','3A8AC8','FFFFFF'); bust(c,270,760,1.2,'stramm','h',1); bust(c,810,760,1.2,'ida','o',-1); line(c,[(300,1240),(500,1120)],80,'5C6878'); line(c,[(790,1240),(590,1120)],80,'2A2430'); ell(c,545,1112,76,52,'EB9A80'); ell(c,575,1100,44,34,'EFCDB4'); box(c,250,420,580,120,'2FA84F',24); return tx(s,T(540,480,'BESTANDEN!',88))
def platt():
    s,c=strasse(900); c.save(); van(c,640,1150,1.5,1,'ida'); c.restore(); uhr_(c,230,1190,1.0); [line(c,[(230+math.cos(a)*150,1160+math.sin(a)*150),(230+math.cos(a)*200,1160+math.sin(a)*200)],12,RO) for a in np.arange(pi,2*pi+.1,pi/6)]; return tx(s,T(420,390,'O NEIN!',110,(176,30,46)))
def schluss():
    s,c=strahl('FF8FB8','8A4AE0','FFE27A'); bust(c,290,760,1.25,'ida','h',1); bust(c,810,760,1.25,'ich','h',-1); box(c,150,400,780,130,RO,24); uhr_(c,540,1240,1.0,True); return tx(s,T(540,465,'DURCHGEFALLEN',88))
