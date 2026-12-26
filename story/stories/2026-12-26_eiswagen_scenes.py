from kit import *
WHO.update(oma=dict(skin='EBC2A2',hair='F1F3F6',top='E0457B',glass=1,long=1),vik=dict(skin='E3B08C',hair='17120F',top='EFE6D2',tie='B3202C'),enk=dict(skin='D9A27E',hair='6B3F22',top='F08A24'),mayor=dict(skin='B87A55',hair='2A1A14',top='17877F',long=1),rent=dict(skin='EBC2A2',hair='F1F3F6',top='3F7D4E',old=1,glass=1))
MINT='7FD8C4'; PINK='F58FB0'; ROT='D8232F'
def tx(s,*it): return text(out(s),list(it))
def poly(c,h,*p,a=1): rgb(c,h,a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def day(top='4FB3F0',bot='CDEBFA',m=True,yb=900,g=True):
    s,c=base(top,bot); ell(c,860,330,150,150,'FFF6C8',.35); ell(c,860,330,100,100,'FFF0A0')
    if g: rgb(c,'8CC46A'); c.rectangle(0,yb,W,H-yb); c.fill()
    for x,y,k in((180,420,1),(640,520,.8),(960,600,.6)):
        for d,e in((-70,0),(0,-24),(70,0)): ell(c,x+d*k,y+e*k,80*k,42*k,'FFFFFF',.85)
    if m:
        poly(c,'7FA3C4',(0,yb),(0,yb-250),(230,yb-480),(420,yb-260),(700,yb-560),(900,yb-300),(1080,yb-430),(1080,yb))
        poly(c,'FFFFFF',(700,yb-560),(622,yb-478),(670,yb-450),(702,yb-480),(745,yb-440),(778,yb-455)); poly(c,'FFFFFF',(230,yb-480),(163,yb-412),(215,yb-400),(280,yb-420))
        poly(c,'5E9B5A',(0,yb+10),(0,yb-120),(300,yb-190),(620,yb-90),(1080,yb-210),(1080,yb+10))
    return s,c
def tree(c,x,y,s,h='2F7A45'):
    rgb(c,'6B4630'); c.rectangle(x-12*s,y-60*s,24*s,60*s); c.fill()
    for k in range(3): poly(c,h,(x-(110-24*k)*s,y-(50+80*k)*s),(x+(110-24*k)*s,y-(50+80*k)*s),(x,y-(210+80*k)*s))
def cone(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); poly(c,'E0A050',(-62,-150),(62,-150),(0,20))
    for k in range(3): line(c,[(-46+k*30,-140),(-8+k*14,-20-k*14)],5,'B87A32')
    ell(c,0,-165,80,40,PINK); ell(c,0,-215,66,62,'FFF1D0'); ell(c,0,-275,48,46,'8A5A34'); ell(c,0,-325,16,16,ROT); c.restore()
def wheel(c,x,y,r): ell(c,x,y,r,r,'15181F'); ell(c,x,y,r*.5,r*.5,'C9CED6'); ell(c,x,y,r*.15,r*.15,'4A4F5A')
def van(c,x,y,s,kegel=True,rot=0,smoke=False,flip=1,leute=True):
    """x,y = Boden Mitte; faehrt nach rechts; Breite ca. 560*s"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*flip,s); ell(c,0,0,300,18,'000000',.3)
    if kegel: cone(c,-90,-355,.85)
    rgb(c,'FFF6E6'); rr(c,-280,-360,430,310,30); c.fill(); poly(c,'FFF6E6',(140,-340),(215,-330),(262,-190),(285,-170),(285,-50),(140,-50))
    rgb(c,MINT); c.rectangle(-280,-150,565,60); c.fill(); poly(c,'2B4458',(150,-315),(203,-310),(240,-195),(150,-195)); 
    if leute: ell(c,196,-240,24,28,'EBC2A2'); ell(c,190,-268,26,15,'F1F3F6')
    rgb(c,'34506B'); c.rectangle(-230,-300,280,120); c.fill(); rgb(c,'FFF6E6'); c.rectangle(-230,-190,280,14); c.fill()
    for k in range(7): rgb(c,PINK if k%2 else 'FFFFFF'); c.rectangle(-240+k*43,-322,43,44); c.fill(); c.arc(-218+k*43,-278,21,0,pi); c.fill()
    ell(c,274,-120,14,20,'FFE27A'); wheel(c,-165,-42,46); wheel(c,175,-42,46)
    c.restore()
    if smoke:
        for k in range(7): ell(c,x+flip*(240*s+k*14),y-(280+k*70)*s,(44+k*14)*s,(38+k*11)*s,'5A5F6B',.65-.07*k)
def car(c,x,y,s,tuete=False,flip=1,rot=0,driver=True):
    ell(c,x,y,290*s,16*s,'000000',.3); c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*flip,s)
    if driver: ell(c,-10,-168,26,31,'E3B08C'); ell(c,-14,-192,29,17,'17120F'); poly(c,'EFE6D2',(-50,-110),(-34,-140),(14,-140),(30,-110))
    poly(c,'BFE3F5',(40,-118),(20,-178),(32,-180),(98,-118),a=.8)
    rgb(c,ROT); c.move_to(-280,-50); c.curve_to(-290,-130,-240,-140,-120,-126); c.line_to(60,-124); c.curve_to(170,-118,270,-100,288,-46); c.close_path(); c.fill()
    poly(c,'A3141F',(-285,-150),(-215,-150),(-225,-164),(-290,-164)); line(c,[(-250,-150),(-245,-125)],10,'A3141F')
    line(c,[(-200,-88),(200,-84)],6,'FFFFFF',.5); ell(c,250,-82,20,10,'FFF2B0'); wheel(c,-175,-40,44); wheel(c,180,-40,44)
    if tuete: cone(c,165,-108,.62,.25)
    c.restore()
def road(c,y=1130,h='4A4F5C'):
    rgb(c,h); c.rectangle(0,y,W,300); c.fill(); rgb(c,'6FAF55'); c.rectangle(0,y+290,W,900); c.fill(); rgb(c,'8CC46A'); c.rectangle(0,y-26,W,30); c.fill()
    for k in range(6): rgb(c,'FFFFFF'); c.rectangle(k*210-40,y+140,110,14); c.fill()
def speed(c,ys,h='FFFFFF'):
    r=R(5)
    for y in ys: x=r.uniform(0,300); line(c,[(x,y),(x+r.uniform(200,420),y)],7,h,.7)
def dust(c,x,y,n=9,s=1,h='D9C7A0'):
    r=R(8)
    for k in range(n): ell(c,x-k*48*s+r.uniform(-20,20),y-r.uniform(0,150)*s,(60+k*9)*s,(50+k*7)*s,h,.75)
def oma(c,x,y,s,mood='n',look=0): ell(c,x,y-128*s,52*s,42*s,'F1F3F6'); bust(c,x,y,s,'oma',mood,look); ell(c,x-s*2,y-88*s,86*s,26*s,'F1F3F6'); line(c,[(x-88*s,y-70*s),(x-40*s,y-88*s),(x+40*s,y-88*s),(x+88*s,y-70*s)],16*s,MINT)
def vik(c,x,y,s,mood='n',look=0): bust(c,x,y,s,'vik',mood,look); line(c,[(x-34*s,y+48*s),(x,y+40*s),(x+34*s,y+48*s)],11*s,'17120F')
def P1(f,mood,top,g,look=0,s=1.75,y=740):
    S,c=base(top,'1C2740'); glow(c,540,700,820,g,.5)
    f(c,540,y,s,mood,look) if callable(f) else bust(c,540,y,s,f,mood,look)
    return out(S)
E_=lambda c,x,y,s,m,l=0: bust(c,x,y,s,'enk',m,l)
ich_h=lambda:P1('enk','h','F2A93B','FFE9A0'); ich_o=lambda:P1('enk','o','2E8FB5','BFF0FF'); ich_s=lambda:P1('enk','s','4C6688','9AB8D8')
oma_h=lambda:P1(oma,'h','35A896','D8FFE9'); oma_a=lambda:P1(oma,'a','D9583B','FFD08A')
viktor_h=lambda:P1(vik,'h','C9414B','FFC070'); viktor_o=lambda:P1(vik,'o','6E7FA0','DDE8FF'); viktor_a=lambda:P1(vik,'a','8E1F2C','FF8A5A')
def viktor_tel():
    S,c=base('8E1F2C','1C1420'); glow(c,540,700,800,'FF8A5A',.45); vik(c,520,740,1.7,'a',1); line(c,[(900,1300),(860,1060),(730,850)],95,'EFE6D2'); ell(c,712,820,50,56,'E3B08C'); rgb(c,'111318'); rr(c,672,690,54,190,16); c.fill(); return out(S)
def startline():
    s,c=day(); road(c,1000); 
    for k in range(18): rgb(c,'FFFFFF' if k%2 else '15181F'); c.rectangle(940,1000+k*16,30,16); c.fill(); rgb(c,'15181F' if k%2 else 'FFFFFF'); c.rectangle(970,1000+k*16,30,16); c.fill()
    van(c,430,1090,1.05); car(c,620,1270,1.05); return out(s)
def van_hero():
    s,c=day('F59AB5','FFE3C9'); road(c,1080); van(c,540,1240,1.3); return out(s)
def hotel():
    s,c=day(yb=850); rgb(c,'F6E3B4'); c.rectangle(150,560,640,420); c.fill(); poly(c,'A33B3B',(120,570),(820,570),(740,470),(200,470))
    for i in range(6):
        for j in range(3): rgb(c,'3C6E91'); c.rectangle(190+i*100,610+j*120,58,74); c.fill(); rgb(c,'FFFFFF'); c.rectangle(184+i*100,688+j*120,70,10); c.fill()
    line(c,[(600,950),(1080,420)],7,'2A2D33'); rgb(c,ROT); rr(c,840,700,140,110,22); c.fill(); rgb(c,'CDEBFA'); rr(c,856,716,108,46,8); c.fill(); line(c,[(910,700),(910,612)],8,'2A2D33')
    lin(c,0,980,0,1920,(0,'3FA7D6',1),(1,'1C5E8C',1)); c.rectangle(0,980,W,940); c.fill()
    for k in range(12): line(c,[(60+k*83%960,1040+k*27),(160+k*83%960,1040+k*27)],6,'FFFFFF',.4)
    return tx(s,(470,520,'HOTEL VIKTOR',52,'Black','white','mm'))
def platz():
    s,c=day(yb=820); rgb(c,'3FA7D6'); c.rectangle(0,820,W,200); c.fill(); rgb(c,'E8D3A0'); c.rectangle(0,1010,W,910); c.fill(); van(c,480,1190,1.35)
    poly(c,'FFD84A',(740,850),(1060,850),(900,730)); line(c,[(900,850),(900,1220)],12,'8A5A34'); full(c,860,1270,1.1,'kind'); full(c,985,1290,1.25,'frau'); return out(s)
def karte(mark=None,bahn=False):
    s,c=base('EAD9B0','D8C08C'); r=R(3); poly(c,'A9CF8A',(60,1300),(1020,1300),(1020,900),(760,520),(620,440),(420,620),(60,950)); poly(c,'8FA9BC',(400,650),(620,430),(800,600),(700,640),(620,580),(520,680)); ell(c,230,1230,170,60,'5FB7E0')
    pts=[(250,1180),(820,1140),(860,1070),(280,1030),(260,960),(780,920),(800,850),(380,810),(380,740),(700,700),(690,620),(620,500)]; line(c,pts,34,'FFFFFF'); line(c,pts,20,'4A4F5C')
    if bahn: line(c,[(250,1180),(620,480)],10,ROT); rgb(c,ROT); rr(c,390,800,110,90,18); c.fill(); rgb(c,'FFFFFF'); rr(c,404,814,82,34,6); c.fill()
    for x,y,h in((250,1180,'2E9E5B'),(620,480,ROT)): ell(c,x,y,34,34,'FFFFFF'); ell(c,x,y,22,22,h)
    it=[(620,408,'PASS',58,'Black',DK,'mm'),(250,1258,'SEE',50,'Black',DK,'mm')]
    it+=[(790,1000,'AUTO: 10 MIN',52,'Black',DK,'mm'),(330,700,'BAHN: 20 MIN',52,'Black',(180,25,38),'mm')] if bahn else [(765,1240,'12 KM  ·  26 KURVEN',42,'Black',DK,'mm')]
    return tx(s,*it)
route=lambda:karte(); route2=lambda:karte(bahn=True)
def duell():
    s,c=day('F2A93B','FFE9C0',m=False,g=False); oma(c,290,800,1.25,'n',1); vik(c,800,760,1.3,'h',-1); return out(s)
def serviette():
    s,c=base('8A5A34','5A3820'); 
    for k in range(9): line(c,[(0,420+k*170),(W,400+k*170)],5,'3A2416',.5)
    c.save(); c.translate(540,840); c.rotate(-.05); rgb(c,'000000',.3); c.rectangle(-385,-365,790,770); c.fill(); rgb(c,'FBFAF5'); c.rectangle(-400,-385,800,770); c.fill()
    for k in range(20): ell(c,-385+k*40,-365,7,7,'DDE3EA'); ell(c,-385+k*40,365,7,7,'DDE3EA')
    c.restore(); ell(c,930,1240,110,110,'FFFFFF'); ell(c,930,1240,84,84,'5A3420'); line(c,[(250,1310),(560,1240)],22,'23304F')
    return tx(s,(540,620,'Nur eine Kugel Eis',68,'Bold',(35,48,79),'mm'),(540,720,'VOR MIR oben:',68,'Black',(179,32,44),'mm'),(540,820,'Der Platz gehört',68,'Bold',(35,48,79),'mm'),(540,910,'Rosa.',68,'Bold',(35,48,79),'mm'),(540,1060,'gez. Viktor',76,'Black',(35,48,79),'mm'))
def kuehlbox(c,x,y,s,auf=False):
    c.save(); c.translate(x,y); c.scale(s,s); rgb(c,'000000',.25); rr(c,-250,290,520,40,20); c.fill()
    if auf: rgb(c,'FFFFFF'); rr(c,-262,-210,524,60,20); c.fill()
    r=R(4)
    for k in range(26 if auf else 12): rgb(c,'BFE9FA' if k%2 else 'E8F8FF'); rr(c,-215+(k%9)*46+r.uniform(-6,6),-70+(k//9)*26-r.uniform(0,40),52,52,10); c.fill()
    rgb(c,'2F86C9'); rr(c,-250,0,500,310,30); c.fill(); rgb(c,'FFFFFF'); c.rectangle(-250,60,500,34); c.fill(); c.restore()
def flasche(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rgb(c,'1F5A38'); rr(c,-55,-190,110,300,34); c.fill(); rgb(c,'1F5A38'); c.rectangle(-22,-310,44,150); c.fill(); rgb(c,'E8C255'); rr(c,-28,-350,56,110,14); c.fill(); rgb(c,'F6EED8'); c.rectangle(-55,-90,110,110); c.fill(); c.restore()
def box():
    s,c=day('5EC4B4','E5FBF2',m=False,g=False); rgb(c,'E8D3A0'); c.rectangle(0,1130,W,800); c.fill(); flasche(c,330,820,1.2,-.2); flasche(c,760,820,1.2,.2); kuehlbox(c,540,820,1.35); return tx(s,(540,1100,'FÜR VIKTOR',84,'Black','white','mm'))
def box_auf():
    s,c=day('5EC4B4','E5FBF2',m=False,g=False); glow(c,540,760,420,'FFF27A',.8); kuehlbox(c,540,860,1.35,True); ell(c,540,770,105,100,'FFE640'); ell(c,508,735,30,20,'FFFBC8'); rgb(c,'2F86C9'); rr(c,203,860,674,418,40); c.fill(); rgb(c,'FFFFFF'); c.rectangle(203,940,674,46); c.fill(); return tx(s,(540,1100,'EINE KUGEL ZITRONE',58,'Black','white','mm'))
def cock(mo,me,bg='wald'):
    s,c=day(m=bg!='wald',yb=760)
    if bg=='wald':
        for k in range(7): tree(c,40+k*170,860,1.35 if k%2 else 1.05,'2F7A45' if k%2 else '3F9457')
    rgb(c,'FFF6E6'); c.set_line_width(70); rr(c,10,380,1060,1200,70); c.stroke(); oma(c,310,780,1.2,mo,1); bust(c,790,790,1.15,'enk',me,-1)
    rgb(c,'2F4A5C'); rr(c,-20,1150,1120,900,50); c.fill(); rgb(c,'15181F'); c.set_line_width(34); c.arc(310,1190,150,pi,2*pi); c.stroke(); rgb(c,MINT); c.rectangle(0,1180,W,20); c.fill(); return out(s)
cockpit_no=lambda:cock('n','o','x'); cockpit_oh=lambda:cock('h','o'); cockpit_on=lambda:cock('n','o')
def flagge():
    s,c=day(); line(c,[(300,1330),(420,480)],26,'8A5A34'); c.save(); c.translate(425,470); c.rotate(.12)
    for i in range(8):
        for j in range(6): rgb(c,'FFFFFF' if (i+j)%2 else '15181F'); c.rectangle(i*70,j*70+16*math.sin(i*.9),71,71); c.fill()
    c.restore(); return tx(s,(700,1120,'12:00',170,'Black','white','mm'))
def staub():
    s,c=day(yb=850); road(c,1000); 
    for x in(120,540,950): dust(c,x+240,1210,12,1.2)
    car(c,930,1010,.35); return out(s)
def van_road():
    s,c=day(); road(c,1040); speed(c,(760,900,1000)); tree(c,120,1040,1); tree(c,960,1040,1.2); van(c,540,1240,1.2); return out(s)
def kurven():
    s,c=day(yb=1000); poly(c,'6FAF55',(0,1920),(0,1100),(260,700),(620,520),(1080,820),(1080,1920)); pts=[(120,1350),(900,1230),(930,1130),(260,1040),(260,960),(800,880),(780,800),(420,740),(440,670),(640,600)]; line(c,pts,64,'E8E2D0'); line(c,pts,52,'4A4F5C'); car(c,600,875,.45,flip=1,rot=-.1); van(c,310,1330,.5); return out(s)
def wald():
    s,c=day('7CC8A0','E1F5C9',m=False)
    for k in range(8): tree(c,k*150,1000,1.7 if k%2 else 1.35,'2F7A45' if k%2 else '3F9457')
    rgb(c,'A67C4E'); c.rectangle(0,1000,W,920); c.fill(); dust(c,300,1220,7,1,'8A6238'); van(c,570,1230,1.3,rot=-.09); r=R(2)
    for k in range(26): ell(c,r.uniform(0,W),r.uniform(560,1250),16,8,'5FB74E' if k%2 else 'C9D94A')
    return out(s)
def waffeln():
    s,c=base('F7D9A8','C98E5A'); rgb(c,'FFF6E6'); c.rectangle(0,560,W,24); c.fill(); c.rectangle(0,1050,W,24); c.fill(); r=R(6)
    for k in range(15):
        c.save(); c.translate(120+(k%4)*280+r.uniform(-50,50),440+(k//4)*240+r.uniform(-40,40)); c.rotate(r.uniform(-2.5,2.5)); poly(c,'D98F3F',(-50,-80),(50,-80),(0,90)); 
        for q in(-26,0,26): line(c,[(q,-74),(q*.3,40)],5,'A8642A')
        c.restore()
    bust(c,540,1010,1.0,'enk','o'); return out(s)
def schlucht(c):
    poly(c,'8B6B50',(0,900),(250,900),(330,1920),(0,1920)); poly(c,'8B6B50',(1080,900),(830,900),(760,1920),(1080,1920)); poly(c,'6E523C',(250,900),(330,1920),(400,1920),(290,900)); poly(c,'6E523C',(830,900),(760,1920),(700,1920),(795,900)); rgb(c,'5FB7E0'); c.rectangle(385,1700,330,220); c.fill()
    for x in(0,830): rgb(c,'6FAF55'); c.rectangle(x,880,250,34); c.fill()
def bruecke_(v=None):
    s,c=day('8ED0EE','DDF3E4',yb=840,g=False); schlucht(c); tree(c,60,885,1.3); tree(c,1020,885,1.4)
    if v: van(c,v,905,.72,kegel=True)
    else: van(c,150,890,.55)
    rgb(c,'8A5A34'); c.rectangle(230,896,620,20); c.fill()
    for k in range(16): 
        if k!=9: rgb(c,'A87242' if k%2 else '94613A'); c.rectangle(232+k*39,892,34,30); c.fill()
    for k in range(5): line(c,[(240+k*150,892),(240+k*150,810)],12,'6B4630')
    line(c,[(240,815),(540,832),(840,815)],8,'C9A56B')
    for q in(-1,1): line(c,[(540+q*300,915),(540+q*210,1040)],14,'6B4630')
    return out(s)
bruecke=lambda:bruecke_(); bruecke_v=lambda:bruecke_(560)
def schild():
    s,c=day('8ED0EE','DDF3E4',m=False)
    for k in range(6): tree(c,k*210,1300,2)
    line(c,[(540,900),(540,1500)],40,'6B7280'); ell(c,540,760,300,300,ROT); ell(c,540,760,232,232,'FFFFFF'); return tx(s,(540,760,'2 t',260,'Black',DK,'mm'))
def klappe():
    s,c=day('7CC8A0','E1F5C9',m=False); rgb(c,'FFF6E6'); c.rectangle(0,480,W,1440); c.fill(); rgb(c,'34506B'); c.rectangle(110,600,860,560); c.fill(); oma(c,540,850,1.35,'o'); rgb(c,'FFF6E6'); c.rectangle(0,1160,W,760); c.fill(); rgb(c,MINT); c.rectangle(0,1170,W,60); c.fill()
    for k in range(8): rgb(c,PINK if k%2 else 'FFFFFF'); c.rectangle(k*135,480,135,110); c.fill(); c.arc(k*135+67,590,67,0,pi); c.fill()
    return tx(s,(540,1300,'EIS UMSONST!',120,'Black',(216,35,47),'mm'))
def busch():
    s,c=day('7CC8A0','E1F5C9',m=False)
    for k in range(6): tree(c,k*210,1020,2)
    r=R(9)
    for k in range(40): ell(c,r.uniform(0,W),r.uniform(1000,1500),120,95,'3F9457' if k%2 else '2F7A45')
    for x,y in((250,1020),(520,1090),(800,1000),(400,1220),(690,1250)):
        for q in(-1,1): ell(c,x+q*28,y,24,26,'FFFFFF'); ell(c,x+q*28+4,y+3,11,12,'15181F')
    return out(s)
def rentner():
    s,c=day('7CC8A0','E1F5C9',m=False)
    for k in range(6): tree(c,k*210,900,2)
    cols=['3F7D4E','C9414B','2F86C9','E3B93A','8E4A7E']
    for j,(y,sc,n) in enumerate(((800,.75,4),(980,.95,3),(1180,1.15,3))):
        for k in range(n):
            WHO['rent']['top']=cols[(k+j*2)%5]; x=(k+.5)*W/n+(-30 if j==1 else 0); bust(c,x,y,sc,'rent','h' if (k+j)%2 else 'o'); line(c,[(x+150*sc,y+380*sc),(x+150*sc,y-60*sc)],12,'6B7280'); cone(c,x-140*sc,y+150*sc,.42*sc+.1)
    return out(s)
def sorten():
    s,c=base('DDEBF2','9DB8C6'); it=[]
    for i,(n,h,l) in enumerate((('ERDBEERE',PINK,.25),('SCHOKO','7A4A2A',.2),('VANILLE','FFF1C4',.3),('ZITRONE','FFE640',0))):
        x=70+(i%2)*490; y=460+(i//2)*430; rgb(c,'8896A3'); rr(c,x,y,450,370,30); c.fill(); rgb(c,'4C5966'); rr(c,x+24,y+24,402,250,20); c.fill()
        if l: rgb(c,h); rr(c,x+24,y+274-250*l,402,250*l,16); c.fill(); ell(c,x+140,y+274-250*l,70,26,h)
        rgb(c,'FFFFFF'); rr(c,x+60,y+290,330,64,14); c.fill(); it.append((x+225,y+322,n,46,'Black',DK,'mm'))
        if not l: it.append((x+225,y+150,'LEER',90,'Black','white','mm'))
    return tx(s,*it)
def truhe():
    s,c=day('7CC8A0','E1F5C9',m=False)
    for k in range(6): tree(c,k*210,1000,1.8)
    rgb(c,'A67C4E'); c.rectangle(0,1000,W,920); c.fill(); full(c,250,1290,1.9,'rent',1); full(c,830,1290,1.9,'rent',-1); rgb(c,'FFFFFF'); rr(c,300,780,480,260,24); c.fill(); rgb(c,'B8C7D2'); c.rectangle(300,840,480,14); c.fill(); ell(c,740,1000,12,12,'2E9E5B'); return out(s)
def brett():
    s,c=base('BFE3F5','6FA7C4'); poly(c,'8B6B50',(0,380),(230,380),(420,1500),(330,1920),(0,1920)); poly(c,'8B6B50',(1080,380),(850,380),(660,1500),(750,1920),(1080,1920)); poly(c,'5FB7E0',(425,1500),(655,1500),(740,1920),(340,1920))
    for k in range(9):
        if k!=4: rgb(c,'A87242' if k%2 else '94613A'); c.rectangle(k*122,400,108,90); c.fill()
    c.save(); c.translate(540,880); c.rotate(.6); rgb(c,'A87242'); c.rectangle(-52,-150,104,300); c.fill(); line(c,[(-20,-140),(-14,140)],5,'6B4630'); c.restore()
    for y in(560,620,680): line(c,[(500,y),(500,y+36)],7,'FFFFFF',.8); line(c,[(590,y-10),(590,y+26)],7,'FFFFFF',.8)
    return out(s)
def persp(c,y0=760): poly(c,'6FAF55',(0,y0),(W,y0),(W,H),(0,H)); poly(c,'4A4F5C',(480,y0),(600,y0),(1180,H),(-100,H)); [poly(c,'FFFFFF',(540-w,y),(540+w,y),(540+w*1.5,y+w*9),(540-w*1.5,y+w*9)) for y,w in((800,4),(880,7),(1000,11),(1180,17),(1420,24))]
def leer():
    s,c=day(yb=780); persp(c)
    for x,q in((180,1.1),(920,1.2),(60,1.8),(1010,1.9)): tree(c,x,880+q*160,q)
    return out(s)
def spiegel():
    s,c=day(yb=560); rgb(c,'15181F'); rr(c,90,520,900,600,90); c.fill(); c.save(); rr(c,130,560,820,520,60); c.clip(); rgb(c,'9FD6F2'); c.rectangle(0,500,W,700); c.fill(); poly(c,'6FAF55',(0,780),(W,780),(W,1200),(0,1200)); poly(c,'4A4F5C',(500,780),(580,780),(900,1200),(180,1200))
    glow(c,540,850,240,'FF5A4A',.6); rgb(c,ROT); rr(c,440,830,200,90,34); c.fill(); poly(c,'BFE3F5',(475,835),(605,835),(580,785),(500,785)); ell(c,470,880,18,14,'FFF2B0'); ell(c,610,880,18,14,'FFF2B0'); ell(c,540,808,17,19,'E3B08C'); c.restore(); return out(s)
def jagd():
    s,c=day(); road(c,1040); speed(c,(620,700,940)); van(c,760,1230,1.0); car(c,230,1240,.72); return out(s)
def berg(c,loch=True):
    poly(c,'7D8794',(0,1130),(0,700),(260,430),(560,390),(900,470),(1080,640),(1080,1130)); poly(c,'93A0AE',(0,700),(260,430),(360,600),(200,900),(0,1000))
    rgb(c,'5C6672'); c.move_to(230,1130); c.line_to(230,860); c.curve_to(230,560,850,560,850,860); c.line_to(850,1130); c.fill(); rgb(c,'12151C'); c.move_to(280,1130); c.line_to(280,870); c.curve_to(280,620,800,620,800,870); c.line_to(800,1130); c.fill()
def tunnel_(v=0):
    s,c=day(m=False); berg(c); poly(c,'4A4F5C',(280,1130),(800,1130),(1150,1920),(-70,1920)); rgb(c,'6FAF55'); poly(c,'6FAF55',(0,1130),(280,1130),(-70,1920),(0,1920)); poly(c,'6FAF55',(1080,1130),(800,1130),(1080,1760))
    for k in range(9): rgb(c,ROT if k%2 else 'FFFFFF'); c.rectangle(210+k*74,850,74,38); c.fill()
    full(c,150,1200,1.25,'tuer',1); full(c,930,1200,1.25,'tuer',-1)
    if v: 
        # Eiswagen von hinten
        cone(c,540,960,.95); rgb(c,'FFF6E6'); rr(c,370,950,340,330,30); c.fill(); rgb(c,MINT); c.rectangle(370,1160,340,50); c.fill(); rgb(c,'34506B'); rr(c,410,985,260,130,14); c.fill()
        for q in(-1,1): ell(c,540+q*140,1245,18,18,ROT); rgb(c,'15181F'); c.rectangle(540+q*130-28,1280,56,50); c.fill()
    return tx(s,(540,510,'2,50 m',92,'Black',(255,206,90),'mm'))
tunnel=lambda:tunnel_(); tunnel_v=lambda:tunnel_(1)
def hebel():
    s,c=base('4E7D8C','1E3440'); rgb(c,'2F4A5C'); rr(c,240,440,600,860,50); c.fill(); rgb(c,'12151C'); rr(c,500,560,80,620,40); c.fill(); line(c,[(540,1080),(640,850)],44,'C9CED6'); ell(c,650,830,90,90,ROT); ell(c,625,800,26,20,'FF9AA0'); line(c,[(1080,980),(860,890),(740,845)],110,'F08A24'); ell(c,745,845,76,62,'D9A27E'); return tx(s,(540,510,'NICHT ZIEHEN',62,'Black',(255,206,90),'mm'))
def flug():
    s,c=day(yb=1000); road(c,1080); van(c,760,1270,.9,kegel=False); car(c,190,1280,.62); cone(c,430,860,1.4,-1.0); 
    for k in range(9): a=pi*(.1+k*.09); ell(c,560+math.cos(a)*330-60,1000-math.sin(a)*380,9,9,'FFFFFF',.9)
    return out(s)
def durch():
    s,c=day(m=False); berg(c); poly(c,'4A4F5C',(0,1130),(W,1130),(W,1420),(0,1420)); rgb(c,'6FAF55'); c.rectangle(0,1410,W,600); c.fill()
    van(c,540,1240,.98,kegel=False)
    for k in range(9): rgb(c,ROT if k%2 else 'FFFFFF'); c.rectangle(210+k*74,840,74,36); c.fill()
    return tx(s,(540,510,'PASST.',92,'Black','white','mm'))
def einhorn():
    s,c=day('F5B45A','FFE9C0'); road(c,1040); dust(c,260,1220,5); car(c,520,1240,1.5,True); return out(s)
def steil():
    s,c=day(); poly(c,'6FAF55',(0,1920),(0,1330),(1080,760),(1080,1920)); poly(c,'4A4F5C',(0,1330),(1080,760),(1080,900),(0,1480)); van(c,540,1125,1.05,kegel=False,rot=-.486); return tx(s,(850,1240,'15 %',130,'Black','white','mm'))
def rad():
    s,c=day(); road(c,1040); van(c,330,1180,.95,kegel=False); x,y=760,1340
    for q in(-1,1): rgb(c,'15181F'); c.set_line_width(12); c.arc(x+q*120,y-80,78,0,2*pi); c.stroke()
    line(c,[(x-120,y-80),(x-40,y-210),(x+90,y-210),(x+120,y-80)],12,'2F86C9'); line(c,[(x-40,y-210),(x,y-80),(x+90,y-210)],12,'2F86C9'); line(c,[(x-40,y-235),(x+30,y-160),(x,y-70)],30,'23304F'); line(c,[(x-40,y-240),(x+40,y-370)],62,'E3B93A'); line(c,[(x+40,y-360),(x+100,y-225)],22,'D9A27E'); line(c,[(x+30,y-370),(x-60,y-440),(x-50,y-520)],22,'D9A27E'); ell(c,x+70,y-440,44,50,'D9A27E'); ell(c,x+64,y-478,54,28,ROT); return out(s)
def nadel():
    s,c=base('3A4552','141A22'); ell(c,540,800,370,370,'0E1217'); ell(c,540,800,345,345,'F4F2EC'); 
    for k in range(9): a=pi*(1+k/8); line(c,[(540+math.cos(a)*300,820+math.sin(a)*300),(540+math.cos(a)*250,820+math.sin(a)*250)],16,ROT if k>5 else '15181F')
    line(c,[(540,820),(540+math.cos(-.2)*270,820+math.sin(-.2)*270)],20,ROT); ell(c,540,820,36,36,'15181F')
    for k in range(9): ell(c,100+k*120,1230-(k%3)*50,120,80,'9AA3AD',.4)
    return tx(s,(540,960,'HEISS',90,'Black',(216,35,47),'mm'))
def sirup():
    s,c=base('F7D9A8','C98E5A'); rgb(c,'8A5A34'); c.rectangle(0,1220,W,700); c.fill(); rgb(c,'D61F5B'); rr(c,310,560,460,680,60); c.fill(); rgb(c,'A3143F'); rr(c,450,470,180,100,24); c.fill(); rgb(c,'FFF6E6'); c.rectangle(310,800,460,230); c.fill(); rgb(c,'FFFFFF',.3); rr(c,345,600,40,180,20); c.fill(); return tx(s,(540,875,'HIMBEER',92,'Black',(163,20,63),'mm'),(540,970,'8 LITER',70,'Black',DK,'mm'))
def kuehler():
    s,c=day(m=False); rgb(c,'FFF6E6'); c.rectangle(0,900,W,1020); c.fill(); rgb(c,'2A2F38'); rr(c,140,920,800,420,40); c.fill(); 
    for k in range(10): line(c,[(190+k*78,970),(190+k*78,1290)],16,'6B7280')
    ell(c,540,950,110,40,'12151C'); c.save(); c.translate(760,560); c.rotate(-1.0); rgb(c,'D61F5B'); rr(c,-110,-160,220,320,40); c.fill(); rgb(c,'A3143F'); c.rectangle(-45,-210,90,60); c.fill(); c.restore(); line(c,[(585,455),(548,560),(540,940)],34,'D61F5B'); r=R(3)
    for k in range(22): ell(c,540+r.uniform(-300,300),900-r.uniform(0,300),r.uniform(12,42),r.uniform(12,42),'F9A8C4',.7)
    return out(s)
def pass_(c):
    for k in range(6): line(c,[(130+k*160,1050),(130+k*160,640)],12,'FFFFFF'); poly(c,[ROT,'FFD84A','2F86C9','2E9E5B',PINK,'F08A24'][k],(136+k*160,650),(256+k*160,695),(136+k*160,740))
def gipfel_fern():
    s,c=day(yb=1000); poly(c,'6FAF55',(0,1920),(0,1200),(620,620),(1080,980),(1080,1920)); pts=[(150,1500),(760,1220),(480,1000),(700,840),(620,640)]; line(c,pts,50,'4A4F5C'); [ (line(c,[(560+k*40,640),(560+k*40,520)],7,'FFFFFF'),poly(c,[ROT,'FFD84A','2F86C9','2E9E5B'][k],(562+k*40,520),(600+k*40,540),(562+k*40,560))) for k in range(4)]; van(c,300,1400,.6,kegel=False); return out(s)
def ueberholt():
    s,c=day(); road(c,1040); speed(c,(620,700,960)); van(c,290,1180,.85,kegel=False,smoke=True); car(c,740,1330,1.0,True); line(c,[(745,1180),(790,1090)],16,'E3B08C'); return out(s)
def plopp():
    s,c=day(yb=850); road(c,1040); van(c,540,1240,1.35,kegel=False,smoke=True); return tx(s,(330,600,'PLOPP.',150,'Black',DK,'mm'))
def rueck():
    s,c=day(); poly(c,'6FAF55',(0,1920),(0,1330),(1080,760),(1080,1920)); poly(c,'4A4F5C',(0,1330),(1080,760),(1080,900),(0,1480)); van(c,500,1145,1.05,kegel=False,rot=-.486); 
    for k in range(3): line(c,[(960-k*20,560+k*70),(800-k*20,645+k*70)],14,'FFFFFF'); poly(c,'FFFFFF',(780-k*20,655+k*70),(825-k*20,605+k*70),(845-k*20,650+k*70))
    return out(s)
def handbremse():
    s,c=base('E9785A','6B2A2A'); bust(c,540,640,1.5,'enk','o'); line(c,[(880,1330),(780,1130),(560,1040)],110,'F08A24'); ell(c,540,1035,72,66,'D9A27E'); line(c,[(300,1180),(760,900)],40,'2A2F38'); line(c,[(640,973),(790,882)],64,'15181F'); [line(c,[(300,1180),(255+k*22,1230+k*12)],7,'C9A23A') for k in range(4)]; return out(s)
def kurve_luft():
    s,c=day('59B7EE','E9F7FF',yb=1200,g=False); poly(c,'6FAF55',(0,1920),(0,860),(420,900),(700,1100),(760,1920)); c.set_line_cap(1); rgb(c,'4A4F5C'); c.set_line_width(150); c.move_to(80,900); c.curve_to(560,960,760,1180,240,1500); c.stroke()
    for x,y in((470,900),(580,985),(640,1090),(630,1200)): line(c,[(x,y+60),(x,y)],18,'FFFFFF'); ell(c,x,y,13,13,ROT)
    van(c,240,960,.55,kegel=False,flip=-1); return tx(s,(900,1290,'LUFT',90,'Black',DK,'mm'))
def heu():
    s,c=day('F5C35A','FFF0C9'); rgb(c,'8CC46A'); c.rectangle(0,1050,W,870); c.fill(); van(c,560,1130,1.2,kegel=False,rot=.12); r=R(7)
    for k in range(420): x=r.uniform(-20,760); y=1340-r.uniform(0,1)*(420-abs(x-330)*.7); a=r.uniform(-1,1); line(c,[(x,y),(x+80*math.cos(a),y+60*math.sin(a))],9,['E8C255','D9A93A','F5DC85'][k%3])
    return out(s)
uhr=lambda:clock('12:34')
def ziege(c,x,y,s):
    ell(c,x,y-120*s,120*s,64*s,'F4F2EC'); [line(c,[(x+q*s,y-80*s),(x+q*s,y)],16*s,'D9D4C6') for q in(-80,-40,50,85)]; ell(c,x+130*s,y-200*s,46*s,56*s,'F4F2EC'); line(c,[(x+115*s,y-245*s),(x+90*s,y-300*s)],12*s,'8A7A5A'); line(c,[(x+145*s,y-245*s),(x+140*s,y-305*s)],12*s,'8A7A5A'); ell(c,x+145*s,y-205*s,8*s,9*s,'15181F'); poly(c,'D9D4C6',(x+140*s,y-150*s),(x+165*s,y-155*s),(x+155*s,y-110*s))
def traktor():
    s,c=day(); road(c,1100,'8A7A5A'); rgb(c,'2E9E5B'); rr(c,720,850,320,190,24); c.fill(); c.set_line_width(20); rgb(c,'2E9E5B'); rr(c,710,650,170,230,16); c.stroke(); full(c,795,960,.85,'rent'); wheel(c,790,1090,120); wheel(c,1000,1140,70); line(c,[(650,1080),(720,1040)],16,'2A2F38')
    full(c,260,1010,1.35,'enk'); full(c,390,1010,1.3,'oma'); ziege(c,110,1010,.95); ziege(c,520,1010,.8); rgb(c,'8A5A34'); c.rectangle(30,1000,630,90); c.fill(); wheel(c,180,1140,66); wheel(c,500,1140,66); return out(s)
def feier():
    s,c=day('F5A05A','FFE9C0',yb=1000); pass_(c); road(c,1100); car(c,540,1300,1.35,True,driver=False); full(c,480,1135,1.7,'vik',1); r=R(1)
    for k in range(70): c.save(); c.translate(r.uniform(0,W),r.uniform(420,1300)); c.rotate(r.uniform(0,3)); rgb(c,[ROT,'FFD84A','2F86C9','2E9E5B',PINK][k%5]); c.rectangle(-12,-6,24,12); c.fill(); c.restore()
    return out(s)
def eis(c,x,y,s): poly(c,'D98F3F',(x-60*s,y),(x+60*s,y),(x,y+190*s)); ell(c,x,y-30*s,82*s,78*s,'FFE640'); ell(c,x-28*s,y-58*s,22*s,15*s,'FFFBC8')
def liege():
    s,c=day(yb=1000); rgb(c,'8CC46A'); c.rectangle(0,1000,W,920); c.fill(); pass_(c); poly(c,ROT,(200,1330),(330,640),(750,640),(880,1330)); [poly(c,'FFFFFF',(330+k*105,640),(382+k*105,640),(285+k*170+85,1330),(285+k*170,1330)) for k in range(4)]; bust(c,540,830,1.25,'mayor','h'); 
    for q in(-1,1): ell(c,540+q*48,826,42,32,'15181F')
    line(c,[(500,820),(580,820)],10,'15181F'); eis(c,800,1010,.9); ell(c,800,1130,44,40,'B87A55'); return out(s)
def zitrone():
    s,c=base('38B2D8','1D5E93'); glow(c,540,760,620,'FFF27A',.7); eis(c,540,800,2.5); return out(s)
def seilbahn():
    s,c=day(yb=1250); line(c,[(0,1000),(1080,480)],10,'2A2D33'); rgb(c,'2A2D33'); c.rectangle(500,730,20,120); c.fill(); rgb(c,ROT); rr(c,270,840,480,400,50); c.fill(); rgb(c,'DDF3FB'); rr(c,310,880,400,200,24); c.fill(); kuehlbox(c,450,985,.3); flasche(c,610,1025,.42); rgb(c,ROT); c.rectangle(290,1078,440,60); c.fill(); return tx(s,(510,1165,'HOTEL VIKTOR',50,'Black','white','mm'))
def tafel():
    s,c=day('F59AB5','FFE3C9',m=False,g=False); rgb(c,'8A5A34'); rr(c,150,420,780,880,30); c.fill(); rgb(c,'22342C'); c.rectangle(190,460,700,800); c.fill(); eis(c,540,860,1.25); return tx(s,(540,560,'NEUE SORTE',76,'Black','white','mm'),(540,680,'VIKTOR',130,'Black',(255,230,64),'mm'),(540,1180,'(sehr sauer)',66,'Bold','white','mm'))
